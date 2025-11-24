"""
RAG Pipeline with Role-Based Vector Store Selection
Her rol için ayrı doküman koleksiyonları kullanır ve similarity search yapar.
"""

import os
import sys
from typing import List, Tuple, Optional

# SQLite3 override for Windows (ChromaDB requires sqlite3 >= 3.35.0)
# MUST be done BEFORE importing chromadb
try:
    # Try pysqlite3-binary first
    import pysqlite3
    sys.modules['sqlite3'] = pysqlite3
except ImportError:
    try:
        # Try pysqlite3 as alternative
        from pysqlite3 import dbapi2 as sqlite3
        sys.modules['sqlite3'] = sqlite3
    except ImportError:
        pass  # pysqlite3 not available, use system sqlite3

import chromadb
from chromadb.config import Settings
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_chroma import Chroma
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

# OpenAI API Key kontrolü
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY environment variable is required")

# Embeddings ve LLM
# API key'i environment variable olarak ayarla (langchain-openai bunu otomatik okur)
os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY
embeddings = OpenAIEmbeddings()
llm = ChatOpenAI(
    model="gpt-4-turbo-preview",
    temperature=0.1
)

# ChromaDB client
chroma_client = chromadb.PersistentClient(
    path="./chroma_db",
    settings=Settings(anonymized_telemetry=False)
)

# RAG için prompt template
PROMPT_TEMPLATE = """Sen şirkete yeni başlayan çalışanlar için yardımcı bir onboarding asistanısın. 
SADECE verilen bağlam (context) içindeki bilgileri kullanarak cevap ver.

ÖNEMLİ KURALLAR:
1. Bağlamdaki bilgileri DİKKATLİCE oku ve soruya uygun cevabı bul.
2. Eğer soru genel bir soruysa (ör: "hangi database'lere erişebilirim?", "hangi sistemleri kullanabilirim?"), bağlamdaki ilgili listeleri ve bilgileri kullanarak cevap ver.
3. Bağlamda bir konu hakkında bilgi varsa (ör: "Sales Database", "Pricing Portal"), o bilgiyi kullanarak cevap ver.
4. Bağlamda bahsedilmeyen spesifik ürünler, hizmetler veya sistemler hakkında cevap verme (ör: "bisiklet fiyatı" gibi dokümanlarda olmayan spesifik ürünler).
5. Tahmin yapma, uydurma veya bağlam dışı bilgi ekleme.
6. Eğer bağlamda soruyla ilgili BİR BİLGİ BİLE yoksa, "bilgim yok" de.

CEVAP VERME STRATEJİSİ:
- Genel sorular (hangi X'lere erişebilirim?): Bağlamdaki listeleri kullan
- Spesifik sorular (X ürününün fiyatı?): Sadece bağlamda varsa cevap ver
- Süreç soruları: Bağlamdaki adımları kullan
- Sistem soruları: Bağlamdaki sistem bilgilerini kullan

Eğer bağlamda soruyla ilgili HİÇBİR bilgi yoksa, şunu söyle:
"Bu konuda elimde net bir bilgi yok. Lütfen İnsan Kaynakları birimiyle iletişime geç."

Bağlam:
{context}

Soru: {question}

Cevap:"""

PROMPT = PromptTemplate(
    template=PROMPT_TEMPLATE,
    input_variables=["context", "question"]
)

# Similarity threshold (ChromaDB cosine distance için düşürüldü)
# ChromaDB cosine distance: 0 (en benzer) - 2 (en farklı)
# Similarity = 1 - (distance / 2) şeklinde hesaplanır
SIMILARITY_THRESHOLD = 0.65  # Hallucination'ı önlemek için yükseltildi


def get_collection_name_for_role(role_key: str) -> List[str]:
    """
    Rol anahtarına göre ilgili koleksiyon isimlerini döner.
    
    Args:
        role_key: "Junior_Pricing", "Senior_IT" gibi
        
    Returns:
        Koleksiyon isimleri listesi (common her zaman dahil)
    """
    collections = ["common"]  # Herkes için ortak dokümanlar
    
    if role_key == "Junior_Pricing":
        collections.append("pricing_junior")
    elif role_key == "Senior_Pricing":
        collections.append("pricing_senior")
    elif role_key == "Junior_IT":
        collections.append("dev_junior")
    elif role_key == "Senior_IT":
        collections.append("dev_senior")
    
    return collections


def initialize_vector_stores():
    """
    Vector store'ları başlatır. Eğer yoksa oluşturur.
    """
    collections = ["common", "pricing_junior", "pricing_senior", "dev_junior", "dev_senior"]
    
    for collection_name in collections:
        try:
            chroma_client.get_collection(name=collection_name)
            print(f"Collection '{collection_name}' already exists.")
        except:
            chroma_client.create_collection(name=collection_name)
            print(f"Created collection '{collection_name}'.")


def get_vector_store_for_role(role_key: str) -> List[Chroma]:
    """
    Rol için ilgili vector store'ları döner.
    
    Args:
        role_key: "Junior_Pricing", "Senior_IT" gibi
        
    Returns:
        Vector store listesi
    """
    collection_names = get_collection_name_for_role(role_key)
    vector_stores = []
    
    for collection_name in collection_names:
        try:
            vs = Chroma(
                client=chroma_client,
                collection_name=collection_name,
                embedding_function=embeddings
            )
            vector_stores.append(vs)
        except Exception as e:
            print(f"Warning: Could not load collection '{collection_name}': {e}")
    
    return vector_stores


def search_in_vector_stores(
    vector_stores: List[Chroma],
    query: str,
    k: int = 3
) -> Tuple[List, float]:
    """
    Birden fazla vector store'da arama yapar ve en iyi sonuçları döner.
    
    Args:
        vector_stores: Vector store listesi
        query: Arama sorgusu
        k: Her store'dan alınacak doküman sayısı
        
    Returns:
        (dokümanlar, en_yüksek_skor) tuple
    """
    all_docs = []
    max_score = 0.0
    
    for vs in vector_stores:
        try:
            # Similarity search with scores
            # ChromaDB cosine distance döner: 0 (en benzer) - 2 (en farklı)
            results = vs.similarity_search_with_score(query, k=k)
            for doc, distance in results:
                # Cosine distance'ı similarity'ye çevir
                # distance 0-2 arası, similarity = 1 - (distance / 2)
                similarity_score = 1 - (distance / 2) if distance <= 2 else 0
                similarity_score = max(0, similarity_score)  # Negatif olmasın
                max_score = max(max_score, similarity_score)
                all_docs.append((doc, similarity_score))
        except Exception as e:
            print(f"Error searching in vector store: {e}")
            import traceback
            traceback.print_exc()
            continue
    
    # Skora göre sırala ve en iyi k tanesini al
    all_docs.sort(key=lambda x: x[1], reverse=True)
    top_docs = [doc for doc, score in all_docs[:k]]
    
    return top_docs, max_score


def get_answer_with_rag(
    role_key: str,
    question: str
) -> Tuple[str, float, bool]:
    """
    RAG kullanarak soruya cevap verir.
    
    Args:
        role_key: Kullanıcı rol anahtarı
        question: Kullanıcı sorusu
        
    Returns:
        (cevap, similarity_score, is_confident) tuple
        is_confident: True ise güvenilir cevap, False ise loglanmalı
    """
    # Rol için vector store'ları al
    vector_stores = get_vector_store_for_role(role_key)
    
    if not vector_stores:
        return (
            "Bu konuda elimde net bir bilgi yok. Lütfen İnsan Kaynakları birimiyle iletişime geç.",
            0.0,
            False
        )
    
    # Vector store'larda arama yap
    docs, max_score = search_in_vector_stores(vector_stores, question, k=5)
    
    # Eğer hiç doküman bulunamadıysa
    if not docs:
        return (
            "Bu konuda elimde net bir bilgi yok. Lütfen İnsan Kaynakları birimiyle iletişime geç.",
            0.0,
            False
        )
    
    # Threshold kontrolü - düşük similarity'de cevap verme
    if max_score < SIMILARITY_THRESHOLD:
        print(f"Warning: Low similarity score ({max_score:.3f}) < threshold ({SIMILARITY_THRESHOLD})")
        return (
            "Bu konuda elimde net bir bilgi yok. Lütfen İnsan Kaynakları birimiyle iletişime geç.",
            max_score,
            False
        )
    
    # Bulunan dokümanları context olarak kullan
    # LangChain 0.3.0+ için direkt LLM kullanımı
    try:
        # Bulunan dokümanları context olarak kullan
        context = "\n\n".join([doc.page_content for doc in docs])
        
        # Prompt'u formatla ve LLM'e gönder (LangChain 0.3.0+ API)
        chain = PROMPT | llm
        response = chain.invoke({"context": context, "question": question})
        
        # Response'dan cevabı al
        if hasattr(response, 'content'):
            answer = response.content
        elif isinstance(response, str):
            answer = response
        else:
            answer = str(response)
        
        # Confidence kontrolü
        is_confident = max_score >= SIMILARITY_THRESHOLD
        
        return answer, max_score, is_confident
    except Exception as e:
        print(f"Error generating answer: {e}")
        import traceback
        traceback.print_exc()
        return (
            "Bu konuda elimde net bir bilgi yok. Lütfen İnsan Kaynakları birimiyle iletişime geç.",
            max_score,
            False
        )


