# 🚀 Proje Kurulum Kontrol Listesi

Bu dosya, projeyi çalıştırmak için hazırlamanız gereken tüm dosyaları ve adımları içerir.

## ✅ Gerekli Dosyalar

### 1. `.env` Dosyası (ZORUNLU)

**Konum:** Proje root dizini (`HR PROJECT/.env`)

**Nasıl Oluşturulur:**
```bash
# Yeni bir .env dosyası oluşturun
touch .env  # Windows'ta: type NUL > .env
```

**İçeriği:**
```bash
OPENAI_API_KEY=sk-your-actual-openai-api-key-here
GOOGLE_SHEET_ID=your-google-sheet-id-here  # Opsiyonel
```

**Nereden Alınır:**
- `OPENAI_API_KEY`: [OpenAI Platform](https://platform.openai.com/api-keys)
  - Hesap oluşturun
  - API Keys bölümüne gidin
  - "Create new secret key" ile yeni key oluşturun
  - Key'i kopyalayıp `.env` dosyasına yapıştırın

- `GOOGLE_SHEET_ID`: Google Sheets (Opsiyonel)
  - Google Sheets'te yeni bir sheet oluşturun
  - URL'den ID'yi alın: `https://docs.google.com/spreadsheets/d/[SHEET_ID]/edit`
  - `[SHEET_ID]` kısmını `.env` dosyasına ekleyin

---

### 2. `credentials.json` Dosyası (OPSİYONEL - Google Sheets için)

**Konum:** Proje root dizini (`HR PROJECT/credentials.json`)

**Nasıl İndirilir:**

1. [Google Cloud Console](https://console.cloud.google.com/)'a gidin
2. Yeni proje oluşturun veya mevcut projeyi seçin
3. **APIs & Services** > **Library**'ye gidin
4. "Google Sheets API" arayın ve **Enable** edin
5. **APIs & Services** > **Credentials**'e gidin
6. **Create Credentials** > **OAuth client ID** seçin
7. İlk kez ise **Configure Consent Screen** yapın:
   - User Type: External (veya Internal)
   - App name: HR Onboarding Chatbot
   - Email adreslerinizi girin
   - Save and Continue ile ilerleyin
8. Application type: **Desktop app** seçin
9. Name: "HR Chatbot Desktop Client"
10. **Create** butonuna tıklayın
11. Açılan pencerede **Download JSON** butonuna tıklayın
12. İndirilen dosyayı `credentials.json` olarak yeniden adlandırın
13. Proje root dizinine (`HR PROJECT/`) koyun

**Not:** Google Sheets kullanmayacaksanız bu dosyaya ihtiyacınız yok.

---

### 3. `token.json` Dosyası (OTOMATİK OLUŞTURULUR)

**Konum:** Proje root dizini (`HR PROJECT/token.json`)

**Nasıl Oluşturulur:**
- İlk çalıştırmada otomatik oluşturulur
- `credentials.json` dosyası varsa ve uygulama çalıştırıldığında:
  - Tarayıcı otomatik açılır
  - Google hesabınızla giriş yapın
  - İzin verin
  - `token.json` otomatik oluşturulur

**Manuel oluşturmanıza gerek yok!**

---

## 📋 Kurulum Adımları

### Adım 1: Bağımlılıkları Yükle

```bash
# Virtual environment oluştur (eğer yoksa)
python -m venv venv

# Aktifleştir
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Bağımlılıkları yükle
pip install -r requirements.txt
```

### Adım 2: Environment Dosyalarını Hazırla

- [ ] `.env` dosyası oluşturuldu
- [ ] `OPENAI_API_KEY` eklendi
- [ ] `GOOGLE_SHEET_ID` eklendi (opsiyonel)

### Adım 3: Google Sheets (Opsiyonel)

- [ ] Google Cloud Console'da proje oluşturuldu
- [ ] Google Sheets API etkinleştirildi
- [ ] OAuth 2.0 credentials oluşturuldu
- [ ] `credentials.json` indirildi ve proje root'una konuldu

### Adım 4: Dokümanları ChromaDB'ye Yükle

```bash
python scripts/ingest_documents.py
```

- [ ] Script başarıyla çalıştırıldı
- [ ] `chroma_db/` klasörü oluşturuldu
- [ ] Tüm koleksiyonlar oluşturuldu

### Adım 5: Uygulamayı Başlat

```bash
cd backend
python main.py
```

veya

```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

- [ ] Uygulama başarıyla başlatıldı
- [ ] API `http://localhost:8000` adresinde çalışıyor
- [ ] `token.json` oluşturuldu (Google Sheets kullanıyorsanız)

---

## 🎯 Hızlı Kontrol

Projeyi çalıştırmadan önce şunları kontrol edin:

```bash
# 1. .env dosyası var mı?
ls .env  # veya dir .env (Windows)

# 2. OPENAI_API_KEY dolu mu?
# .env dosyasını açıp kontrol edin

# 3. credentials.json var mı? (Opsiyonel)
ls credentials.json  # veya dir credentials.json (Windows)

# 4. chroma_db klasörü var mı?
ls chroma_db  # veya dir chroma_db (Windows)
```

---

## 📝 Dosya Yapısı (Kurulum Sonrası)

```
HR PROJECT/
├── .env                    ← SİZ OLUŞTURURSUNUZ
├── credentials.json        ← Google Cloud'dan indirin (opsiyonel)
├── token.json              ← Otomatik oluşturulur
├── chroma_db/              ← Otomatik oluşturulur (ingest sonrası)
├── backend/
├── data/
├── scripts/
└── ...
```

---

## ⚠️ Önemli Notlar

1. **`.env` dosyası git'e commit edilmemeli** (zaten `.gitignore`'da)
2. **`credentials.json` git'e commit edilmemeli** (zaten `.gitignore`'da)
3. **`token.json` git'e commit edilmemeli** (zaten `.gitignore`'da)
4. **`OPENAI_API_KEY` zorunlu** - Olmadan uygulama çalışmaz
5. **Google Sheets opsiyonel** - Olmadan da çalışır (sadece loglama çalışmaz)

---

## 🆘 Sorun Giderme

### "OPENAI_API_KEY not found" hatası
- `.env` dosyasını kontrol edin
- `OPENAI_API_KEY=sk-...` formatında olduğundan emin olun

### "credentials.json not found" hatası
- Google Sheets kullanmayacaksanız sorun değil
- Kullanacaksanız `credentials.json` dosyasını proje root'una koyun

### "Collection not found" hatası
- `python scripts/ingest_documents.py` çalıştırın

### ChromaDB hataları
- `chroma_db/` klasörünü silin
- `python scripts/ingest_documents.py` tekrar çalıştırın

---

## ✅ Kurulum Tamamlandı mı?

Tüm adımları tamamladıysanız:

1. ✅ `.env` dosyası hazır
2. ✅ `credentials.json` hazır (opsiyonel)
3. ✅ Dokümanlar ChromaDB'ye yüklendi
4. ✅ Uygulama çalışıyor

**Test edin:**
```bash
python test_api.py
```

veya

```bash
curl http://localhost:8000/api/health
```

