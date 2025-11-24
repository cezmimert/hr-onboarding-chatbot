"""
Dokümanları ChromaDB'ye yükleyen script
Her rol için ayrı koleksiyonlara dokümanları ekler.
"""

import os
import sys
from pathlib import Path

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

# Proje root'unu path'e ekle
sys.path.append(str(Path(__file__).parent.parent))

from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
import chromadb
from chromadb.config import Settings
from langchain_chroma import Chroma
from dotenv import load_dotenv

load_dotenv()

# OpenAI API Key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY environment variable is required")

# Embeddings
# API key'i environment variable olarak ayarla (langchain-openai bunu otomatik okur)
os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY
embeddings = OpenAIEmbeddings()

# ChromaDB client
chroma_client = chromadb.PersistentClient(
    path="./chroma_db",
    settings=Settings(anonymized_telemetry=False)
)

# Text splitter
# Dokümanlar kısa olduğu için chunk size düşürüldü (1000 -> 500)
# Bu sayede daha spesifik ve ilgili chunk'lar oluşur
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100,
    length_function=len,
)


def load_and_split_documents(directory: str):
    """
    Bir dizindeki tüm markdown dosyalarını yükler ve split eder.
    """
    loader = DirectoryLoader(
        directory,
        glob="**/*.md",
        loader_cls=TextLoader,
        loader_kwargs={"encoding": "utf-8"},  # UTF-8 encoding for Turkish characters
        show_progress=True
    )
    documents = loader.load()
    
    if not documents:
        print(f"No documents found in {directory}")
        return []
    
    # Split documents
    splits = text_splitter.split_documents(documents)
    print(f"Loaded {len(documents)} documents, split into {len(splits)} chunks from {directory}")
    
    return splits


def ingest_to_collection(collection_name: str, documents: list):
    """
    Dokümanları belirtilen koleksiyona ekler.
    """
    # Koleksiyonu oluştur veya al
    try:
        collection = chroma_client.get_collection(name=collection_name)
        print(f"Collection '{collection_name}' already exists. Adding documents...")
    except:
        collection = chroma_client.create_collection(name=collection_name)
        print(f"Created collection '{collection_name}'.")
    
    # Mevcut dokümanları kontrol et
    existing_count = collection.count()
    print(f"Existing documents in '{collection_name}': {existing_count}")
    
    # Vector store oluştur
    if documents:
        # Chroma vector store'a ekle
        vs = Chroma(
            client=chroma_client,
            collection_name=collection_name,
            embedding_function=embeddings
        )
        
        # Dokümanları ekle
        vs.add_documents(documents)
        print(f"Added {len(documents)} documents to '{collection_name}'")
        
        # Yeni count
        new_count = collection.count()
        print(f"Total documents in '{collection_name}': {new_count}")
    else:
        print(f"No documents to add to '{collection_name}'")


def main():
    """Ana ingestion fonksiyonu"""
    base_dir = Path(__file__).parent.parent / "data" / "docs"
    
    # Koleksiyonlar ve dizinler
    collections = {
        "common": base_dir / "common",
        "pricing_junior": base_dir / "pricing_junior",
        "pricing_senior": base_dir / "pricing_senior",
        "dev_junior": base_dir / "dev_junior",
        "dev_senior": base_dir / "dev_senior",
    }
    
    print("Starting document ingestion...")
    print("=" * 50)
    
    for collection_name, directory in collections.items():
        if not directory.exists():
            print(f"Warning: Directory {directory} does not exist. Skipping...")
            continue
        
        print(f"\nProcessing collection: {collection_name}")
        print(f"Directory: {directory}")
        
        # Dokümanları yükle ve split et
        documents = load_and_split_documents(str(directory))
        
        # Koleksiyona ekle
        if documents:
            ingest_to_collection(collection_name, documents)
        else:
            print(f"No documents found in {directory}")
    
    print("\n" + "=" * 50)
    print("Document ingestion completed!")


if __name__ == "__main__":
    main()


