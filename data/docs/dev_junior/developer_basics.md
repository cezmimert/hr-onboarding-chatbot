# Yazılım Geliştirme Temelleri - Junior Seviye

## Hoş Geldiniz IT Ekibine!

Yazılım geliştirme ekibine katıldığınız için tebrikler! Bu doküman, junior developer'lar için hazırlanmış temel bilgileri içermektedir.

## Junior Developer Görevleri

### Temel Sorumluluklar

1. **Kod Geliştirme**
   - Ticket'lara göre feature geliştirme
   - Bug fix'ler yapma
   - Code review sürecine katılma

2. **Test Yazma**
   - Unit test yazma
   - Integration test yazma
   - Test coverage'ı artırma

3. **Dokümantasyon**
   - Kod içi dokümantasyon (docstrings)
   - API dokümantasyonu güncelleme
   - README dosyaları yazma

4. **Öğrenme ve Gelişim**
   - Code review'lerden öğrenme
   - Mentor ile düzenli görüşmeler
   - Teknik blog okuma ve öğrenme

## Kullanılan Teknolojiler

### Backend

- **Python 3.11+**: Ana programlama dili
- **FastAPI**: Modern web framework
- **PostgreSQL 14+**: Ana ilişkisel veritabanı (sadece IT ekibi erişebilir)
- **MongoDB 6.0+**: NoSQL veritabanı (document store)
- **Redis 7.0+**: Caching ve session storage

**Not**: Veritabanı sistemleri ve IT altyapısı hakkında detaylı bilgi için senior developer dokümanlarına bakınız.

### Frontend (Full-stack ise)

- **React 18+**: UI framework
- **TypeScript**: Type-safe JavaScript
- **Tailwind CSS**: Styling

### Araçlar

- **Git**: Version control
- **Docker**: Containerization
- **Jira**: Task management
- **Slack**: İletişim

## İlk Haftalarınız

### Hafta 1: Ortama Alışma

1. Development environment kurulumu
2. Proje repository'lerini clone etme
3. İlk commit'inizi yapma
4. Code review sürecini öğrenme

### Hafta 2-4: İlk Görevler

1. Küçük bug fix'ler
2. Basit feature'lar
3. Test yazma pratiği
4. Code review yapma

### İlk 3 Ay

1. Proje mimarisini anlama
2. Takım içi iletişim kurma
3. Bağımsız olarak küçük feature'lar geliştirme
4. Best practice'leri öğrenme

## Git Workflow

### Branch Strategy

- **main**: Production branch (sadece merge)
- **develop**: Development branch
- **feature/**: Yeni feature'lar için
- **bugfix/**: Bug fix'ler için
- **hotfix/**: Acil production fix'leri için

### Commit Mesajları

```
feat: Yeni özellik eklendi
fix: Bug düzeltildi
docs: Dokümantasyon güncellendi
test: Test eklendi
refactor: Kod refactoring
```

## Code Review Süreci

1. **PR Oluşturma**
   - Feature branch'ten develop'a PR aç
   - Açıklayıcı PR description yaz
   - İlgili ticket'ı linkle

2. **Review Bekleme**
   - En az 2 reviewer'dan onay al
   - CI/CD pipeline'ın geçmesini bekle
   - Review comment'lerini düzelt

3. **Merge**
   - Tüm review'ler tamamlandıktan sonra merge et
   - Feature branch'i sil

## Test Yazma

### Unit Test

```python
import pytest

def test_calculate_total():
    assert calculate_total([1, 2, 3]) == 6
```

### Test Coverage

- Minimum %70 coverage hedefi
- Critical path'ler %100 coverage olmalı

## Debugging

### Debugging Teknikleri

1. **Logging**: Detaylı log mesajları ekle
2. **Breakpoints**: IDE debugger kullan
3. **Print Statements**: Hızlı debugging için
4. **Error Messages**: Anlamlı error mesajları

## Mentorluk

Her junior developer bir senior developer ile eşleştirilir:

- Haftalık 1-on-1 görüşmeler
- Code review feedback
- Teknik sorular için ilk başvuru noktası
- Kariyer rehberliği

## Öğrenme Kaynakları

### İç Kaynaklar

- Internal wiki
- Code review'ler
- Tech talks
- Pair programming sessions

### Dış Kaynaklar

- Python official documentation
- FastAPI documentation
- React documentation
- Stack Overflow

## Geliştirme Ortamı Kurulumu

### Gereksinimler

- **Python 3.11+**: Ana programlama dili
- **Node.js 18+**: Frontend geliştirme için
- **PostgreSQL 14+**: Veritabanı (yerel kurulum veya Docker)
- **Docker Desktop**: Containerization için
- **Git**: Version control

### Kurulum Adımları

1. **Repository'yi Clone Edin**
   ```bash
   git clone https://github.com/company/project.git
   cd project
   ```

2. **Virtual Environment Oluşturun**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # veya
   venv\Scripts\activate  # Windows
   ```

3. **Bağımlılıkları Yükleyin**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables Ayarlayın**
   ```bash
   touch .env  # veya yeni bir .env dosyası oluşturun
   ```
   ```bash
   OPENAI_API_KEY=your_openai_api_key_here
   GOOGLE_SHEET_ID=your_google_sheet_id_here  # opsiyonel
   ```

5. **Veritabanını Başlatın**
   ```bash
   docker-compose up -d
   ```

6. **Migration'ları Çalıştırın**
   ```bash
   alembic upgrade head
   ```

7. **Test Edin**
   ```bash
   pytest
   ```

## Kod Yazma Standartları

### Python Kod Stili

- **PEP 8**: Python kod stil rehberine uyun
- **Black**: Otomatik kod formatlama (pre-commit hook)
- **Flake8**: Linting için
- **Type Hints**: Tüm fonksiyonlarda type hint kullanın

**Örnek**:
```python
def calculate_total(items: List[float], discount: float = 0.0) -> float:
    """
    Calculate total price with optional discount.
    
    Args:
        items: List of item prices
        discount: Discount percentage (0.0 to 1.0)
    
    Returns:
        Total price after discount
    """
    subtotal = sum(items)
    return subtotal * (1 - discount)
```

### Dokümantasyon

- Tüm fonksiyonlar için docstring yazın
- API endpoint'leri için OpenAPI dokümantasyonu
- README dosyalarını güncel tutun

## Debugging ve Sorun Giderme

### Yaygın Sorunlar

1. **Import Hataları**
   - Virtual environment aktif mi kontrol edin
   - `pip install -r requirements.txt` çalıştırın

2. **Veritabanı Bağlantı Hataları**
   - Docker container çalışıyor mu kontrol edin
   - `.env` dosyasındaki connection string'i kontrol edin

3. **Test Hataları**
   - Test veritabanının güncel olduğundan emin olun
   - Migration'ları çalıştırın

### Debugging Araçları

- **Python Debugger (pdb)**: Breakpoint için
- **Logging**: Detaylı log mesajları
- **Postman/Insomnia**: API test için
- **Browser DevTools**: Frontend debugging için

## Sık Sorulan Sorular

**S: Hangi branch'ten çalışmalıyım?**
C: Yeni feature'lar için `develop` branch'inden yeni bir `feature/` branch'i oluşturun. Örnek: `feature/user-authentication`

**S: Test yazmadan kod yazabilir miyim?**
C: Hayır, tüm kod değişiklikleri test ile birlikte gelmelidir. Test coverage minimum %70 olmalıdır.

**S: Code review'de ne kadar beklemeliyim?**
C: Normal durumlarda 24 saat içinde review beklenir. Acil durumlarda Slack'te (#dev-support) ping atabilirsiniz.

**S: Bir bug buldum, nasıl rapor ederim?**
C: Jira'da bug ticket'ı oluşturun. Acil production bug'lar için `hotfix/` branch'i oluşturun ve hemen düzeltin.

**S: Veritabanına nasıl erişirim?**
C: PostgreSQL veritabanına sadece IT ekibi erişebilir. Geliştirme için Docker container kullanın. Production veritabanına erişim için IT departmanından izin alın.

**S: Yeni bir teknoloji öğrenmek istiyorum, nasıl başlayabilirim?**
C: LearningHub platformundan ilgili kursları alabilirsiniz. Ayrıca mentorunuzla konuşarak öneriler alabilirsiniz. Şirket içi tech talk'lara katılabilirsiniz.

