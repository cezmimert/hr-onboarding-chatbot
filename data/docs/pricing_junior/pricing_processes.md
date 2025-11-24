# Pricing Süreçleri - Junior Seviye

## Fiyatlandırma İş Akışı

### 1. Yeni Ürün Fiyatlandırması

1. Ürün yönetimi ekibinden ürün bilgilerini alın
2. Benzer ürünlerin fiyatlarını analiz edin
3. Pazar araştırması yapın
4. Ön fiyat önerisi hazırlayın
5. Pricing Manager'a sunun
6. Onay sonrası sisteme giriş yapın

### 2. Fiyat Güncelleme Süreci

Fiyat güncellemeleri, satış performansı, pazar koşulları veya müşteri talepleri nedeniyle gerekebilir.

**Adım Adım Süreç**:

1. **Güncelleme Talebini Alın**
   - Satış ekibinden, ürün yönetiminden veya müşteriden gelen talepleri toplayın
   - Talebin nedenini ve aciliyetini anlayın
   - Jira'da ticket oluşturun

2. **Mevcut Durumu Analiz Edin**
   - Mevcut fiyatı Pricing Portal'dan kontrol edin
   - Son 3-6 ayın satış verilerini analiz edin (Sales Analytics Dashboard)
   - Fiyat değişikliğinin margin ve revenue üzerindeki etkisini hesaplayın
   - Rakip fiyatlarını kontrol edin (Competitor Pricing Tool)

3. **Rapor Hazırlayın**
   - Excel'de detaylı analiz raporu hazırlayın
   - Tableau'da görselleştirme yapın
   - Önerilen yeni fiyatı ve gerekçesini belirtin
   - Alternatif senaryoları (farklı fiyat noktaları) gösterin

4. **Onay Süreci**
   - Raporu Pricing Manager'a gönderin
   - %20'den fazla değişiklikler için Satış Direktörü onayı da gereklidir
   - Onay süreci genellikle 2-3 iş günü sürer

5. **Sistem Güncellemesi**
   - Onay sonrası Pricing Portal'da fiyatı güncelleyin
   - Güncelleme tarihini ve onay bilgilerini kaydedin
   - Sistem otomatik olarak ilgili ekiplere bildirim gönderir

6. **İletişim ve Takip**
   - Satış ekibini bilgilendirin (Slack #pricing-updates kanalı)
   - Ürün yönetimi ekibine bildirin
   - İlk hafta satış performansını takip edin
   - Gerekirse düzenlemeler yapın

**Örnek Senaryo**: Bir ürünün fiyatı 1000 TL'den 950 TL'ye düşürülüyor. Analiz sonucu: Satış hacmi %15 artarsa, toplam gelir artacak. Rapor hazırlandı, onay alındı, sistem güncellendi.

### 3. İndirim Talepleri ve Onay Süreçleri

İndirim talepleri genellikle satış ekibi veya müşterilerden gelir. İndirim seviyesine göre farklı onay süreçleri vardır.

**İndirim Kategorileri**:

1. **Standart İndirimler (%0-10)**
   - Satış ekibi direkt uygulayabilir
   - Onay gerektirmez
   - Sistemde otomatik kaydedilir
   - **Örnek**: Küçük müşteriler için standart %5 indirim

2. **Orta İndirimler (%10-20)**
   - Pricing ekibi onayı gerekir
   - Junior pricing analisti ön değerlendirme yapar
   - Pricing Manager onaylar
   - Onay süresi: 1-2 iş günü
   - **Örnek**: Orta ölçekli müşteri için %15 indirim talebi

3. **Yüksek İndirimler (%20+)**
   - Pricing Manager ve Satış Direktörü onayı gerekir
   - Detaylı analiz raporu hazırlanmalıdır
   - Müşteri geçmişi ve potansiyeli değerlendirilir
   - Onay süresi: 3-5 iş günü
   - **Örnek**: Büyük müşteri için %25 indirim talebi

**İndirim Değerlendirme Kriterleri**:
- Müşteri geçmiş satış hacmi
- Müşteri sadakati ve potansiyeli
- Pazar koşulları
- Ürün karlılığı
- Stratejik önemi

**İndirim Onay Süreci**:
1. İndirim talebini alın (Jira ticket veya e-posta)
2. Müşteri bilgilerini analiz edin (Sales Database)
3. İndirim seviyesine göre onay sürecini başlatın
4. Rapor hazırlayın (gerekirse)
5. Onay alın
6. İndirimi uygulayın ve kaydedin

## Raporlama Takvimi

- **Günlük**: Satış verileri güncellemesi
- **Haftalık**: Fiyat performans raporu (Pazartesi)
- **Aylık**: Kapsamlı pricing analizi (Ayın ilk haftası)
- **Üç Aylık**: Stratejik pricing değerlendirmesi

## Pricing Departmanına Özel Veri Kaynakları ve Database Erişimi

Pricing ekibinin erişebildiği veritabanları ve veri kaynakları:

### Veritabanları

1. **Sales Analytics Database**: Satış verileri (Pricing ekibi için özel erişim)
   - Satış performans metrikleri
   - Müşteri satış geçmişi
   - Ürün satış trendleri
   - Fiyat-satış ilişki analizleri

2. **Product Pricing Database**: Ürün fiyat bilgileri
   - Mevcut ürün fiyatları
   - Fiyat değişiklik geçmişi
   - Fiyat stratejileri
   - Ürün karlılık analizleri

3. **Market Research Database**: Pazar verileri ve analiz araçları
   - Pazar trendleri
   - Sektör analizleri
   - Pazar payı verileri

4. **Sales Database**: Satış verilerine erişim (Pricing ekibi için özel erişim)
   - Müşteri sipariş detayları
   - Satış geçmişi
   - Müşteri segmentasyonu

### Veri Kaynakları ve Araçlar

- **Competitor Tracking System**: Rakip fiyat takip sistemi
- **Market Research Tools**: Pazar araştırması araçları
- **Sales Analytics Dashboard**: Görselleştirme ve dashboard'lar

**Erişim Bilgileri**:
- Veritabanlarına erişim için IT departmanından özel izin alınması gerekir
- İlk günlerinizde IT departmanı size erişim bilgilerini verecektir
- Veritabanı bağlantı bilgileri Pricing Portal içinde bulunur

**Not**: Bu veri kaynakları ve veritabanları Pricing departmanına özeldir. IT departmanı veya diğer departmanlar bu veritabanlarına erişemez.

## İletişim Protokolleri

### Satış Ekibi ile İletişim

- Acil fiyat soruları için Slack kanalı: #pricing-support
- Detaylı analiz talepleri için Jira ticket açın
- Haftalık toplantı: Her Çarşamba 14:00

### Ürün Yönetimi ile İletişim

- Yeni ürün fiyatlandırması için Jira ticket
- Ürün değişikliklerini takip edin
- Aylık sync toplantısı: Ayın son haftası

## Hata Yönetimi

Eğer bir fiyatlandırma hatası fark ederseniz:

1. Hemen Pricing Manager'a bildirin
2. Etki analizi yapın
3. Düzeltme planı oluşturun
4. Onay sonrası düzeltmeyi uygulayın

