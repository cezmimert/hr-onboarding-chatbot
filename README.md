# HR Onboarding Chatbot - Role-Based RAG System

Bu proje, şirkete yeni başlayan çalışanlar için departman ve pozisyon seviyesine göre farklı davranan bir onboarding chatbot'udur. Proje, RAG (Retrieval-Augmented Generation) teknolojisi kullanarak role-based doküman erişimi sağlar ve MCP (Model Context Protocol) ile Google Sheets entegrasyonu yaparak cevaplanamayan soruları loglar.

## ⚠️ Önemli Not

**Bu proje demo/portfolio amaçlıdır.**

- Tüm şirket bilgileri, kullanıcı isimleri ve e-posta adresleri **tamamen hayali ve demo amaçlıdır**.
- Gerçek bir şirket veya kişiyle ilgisi yoktur.
- Authentication sistemi demo amaçlıdır ve production kullanımı için uygun değildir.
- Proje içindeki tüm veriler (dokümanlar, kullanıcı bilgileri, şirket bilgileri) örnek/test amaçlıdır.

## 🎯 Proje Özellikleri

- **Role-Based Access**: Her kullanıcı sadece kendi rolüne uygun dokümanlara erişebilir
- **RAG Pipeline**: ChromaDB ve OpenAI embeddings kullanarak semantic search
- **Confidence Scoring**: Düşük güvenli cevaplar otomatik olarak loglanır
- **MCP Integration**: Google Sheets'e otomatik loglama
- **Fake Authentication**: Demo amaçlı basit authentication sistemi

## 📚 Teknoloji Stack

- **Backend**: FastAPI
- **LLM**: OpenAI GPT-4 Turbo
- **Vector Database**: ChromaDB
- **Embeddings**: OpenAI Embeddings
- **MCP**: Google Sheets API
- **Language**: Python 3.11+

## 🚀 Kurulum

### 1. Repository'yi Klonlayın

```bash
git clone <repository-url>
cd "HR PROJECT"
```

### 2. Virtual Environment Oluşturun

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# veya
venv\Scripts\activate  # Windows
```

### 3. Bağımlılıkları Yükleyin

```bash
pip install -r requirements.txt
```

**Windows Kullanıcıları İçin Not:**

Windows'ta ChromaDB için `pysqlite3-binary` paketi otomatik yüklenecektir (requirements.txt'de tanımlı). Eğer sorun yaşarsanız manuel olarak yükleyebilirsiniz:

```bash
pip install pysqlite3-binary
```

### 4. Environment Variables Ayarlayın

Proje kök dizininde `.env` adlı bir dosya oluşturun ve aşağıdaki değişkenleri ekleyin:

```bash
OPENAI_API_KEY=your_openai_api_key_here
GOOGLE_SHEET_ID=your_google_sheet_id_here  # Opsiyonel, loglama için
```

- `OPENAI_API_KEY`: OpenAI Platform'dan oluşturduğunuz API anahtarı
- `GOOGLE_SHEET_ID`: Google Sheets loglamasını kullanacaksanız ilgili sheet ID'si (opsiyonel)

### 5. Google Sheets API Credentials (Opsiyonel)

Eğer Google Sheets loglama özelliğini kullanmak istiyorsanız:

1. [Google Cloud Console](https://console.cloud.google.com/)'a gidin
2. Yeni bir proje oluşturun veya mevcut projeyi seçin
3. Google Sheets API'yi etkinleştirin
4. OAuth 2.0 credentials oluşturun (Desktop app)
5. İndirdiğiniz `credentials.json` dosyasını proje root'una koyun
6. İlk çalıştırmada browser'da authentication yapılacak ve `token.json` oluşturulacak

### 6. Dokümanları Vector Database'e Yükleyin

```bash
python scripts/ingest_documents.py
```

Bu script, `data/docs/` klasöründeki tüm markdown dosyalarını ChromaDB'ye yükler.

### 7. Uygulamayı Başlatın

```bash
cd backend
python main.py
```

veya

```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

API `http://localhost:8000` adresinde çalışacaktır.

### 8. Frontend'i Başlatın

**ÖNEMLİ:** Frontend komutlarını `frontend/` klasörü içinde çalıştırmanız gerekir!

```bash
# Frontend klasörüne gidin
cd frontend

# Bağımlılıkları yükleyin (ilk kez çalıştırıyorsanız)
npm install

# Development server'ı başlatın
npm run dev
```

**Windows PowerShell için:**
```powershell
cd frontend
npm install
npm run dev
```

Frontend `http://localhost:5173` (veya Vite'ın gösterdiği port) adresinde çalışacaktır.

**Not:** 
- Frontend'in çalışması için backend'in (`http://localhost:8000`) çalışıyor olması gerekir.
- Eğer `package.json` bulunamadı hatası alırsanız, `frontend/` klasörüne girdiğinizden emin olun.

## 📖 API Kullanımı

### 1. Login

```bash
POST /api/login
Content-Type: application/json

{
  "email": "elif.kara@company.com",
  "password": "demo123"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Login successful",
  "user": {
    "email": "elif.kara@company.com",
    "department": "Pricing",
    "role": "Junior",
    "full_name": "Elif Kara",
    "role_key": "Junior_Pricing"
  },
  "session_token": "abc123..."
}
```

### 2. Chat

```bash
POST /api/chat
Content-Type: application/json

{
  "question": "Fiyatlandırma süreci nasıl işliyor?",
  "session_token": "abc123..."
}
```

**Response:**
```json
{
  "answer": "Fiyatlandırma süreci şu adımlardan oluşur...",
  "confidence_score": 0.85,
  "is_confident": true,
  "logged": false
}
```

## 👥 Demo Kullanıcılar

**Not:** Aşağıdaki kullanıcılar tamamen hayali ve demo amaçlıdır. Gerçek kişilerle ilgisi yoktur.

Proje içinde hazır demo kullanıcılar bulunmaktadır:

| Email | Password | Department | Role |
|-------|----------|------------|------|
| elif.kara@company.com | demo123 | Pricing | Junior |
| cem.yildiz@company.com | demo123 | IT | Senior |
| ayse.demir@company.com | demo123 | Pricing | Senior |
| mehmet.kaya@company.com | demo123 | IT | Junior |

## 📁 Proje Yapısı

```
HR PROJECT/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── auth.py              # Fake authentication
│   ├── rag.py               # RAG pipeline
│   └── mcp_tools.py         # Google Sheets integration
├── data/
│   └── docs/
│       ├── common/          # Herkes için ortak dokümanlar
│       ├── pricing_junior/  # Junior Pricing dokümanları
│       ├── pricing_senior/  # Senior Pricing dokümanları
│       ├── dev_junior/      # Junior Developer dokümanları
│       └── dev_senior/      # Senior Developer dokümanları
├── scripts/
│   └── ingest_documents.py  # Doküman ingestion script
├── chroma_db/              # ChromaDB data (auto-generated)
├── requirements.txt
├── .env                    # Environment variables (lokalde oluşturulur)
└── README.md
```

## 🔧 RAG Pipeline Detayları

1. **User Authentication**: Kullanıcı login olur, rolü belirlenir
2. **Role-Based Collection Selection**: Kullanıcı rolüne göre ilgili ChromaDB koleksiyonları seçilir
3. **Semantic Search**: Kullanıcı sorusu için similarity search yapılır
4. **Confidence Check**: En yüksek similarity score 0.75'in altındaysa güvenilir değil
5. **Response Generation**: GPT-4 ile context-aware cevap üretilir
6. **Logging**: Düşük güvenli cevaplar Google Sheets'e loglanır

## 📊 Google Sheets Log Formatı

| timestamp | user_email | user_role | question_text | retr_score | response_type |
|-----------|------------|-----------|---------------|------------|---------------|
| 2025-01-16 10:23:45 | elif.kara@company.com | Junior_Pricing | "Prim hesaplaması nasıl yapılır?" | 0.48 | no_context |



## 📝 Lisans

Bu proje [MIT License](LICENSE) altında lisanslanmıştır. Demo amaçlıdır ve CV portfolio için hazırlanmıştır.

## 🤝 Katkıda Bulunma

Bu bir portfolio projesidir, ancak önerileriniz için issue açabilirsiniz. Production kullanımı için ek güvenlik ve optimizasyon önlemleri alınmalıdır.

---





