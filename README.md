# İşe Aldır v6.0 — Yasal Uyumlu & Saatlik Otomatik Yayın Paketi

## Pakette Neler Var?
- `index.html` — İşe Aldır v6.0 (81 il haritası, KPSS'li/KPSS'siz filtre, ücretsiz kurumsal CV & A4 PDF, 4 sekmeli KVKK/Çerez/Kullanım/Künye merkezi ve onay çubuğu).
- `data.json` — Doğrulanmış güncel ilan ve haber veri dosyası.
- `scripts/fetch_feeds.py` — Süresi dolan ilanları temizleyen ve kamu RSS akışlarından haberleri çeken sıfır bağımlılıklı Python 3 betiği.
- `.github/workflows/hourly-update.yml` — **Her saat başı (`cron: '0 * * * *'`)** otomatik çalışan GitHub Actions iş akışı.
- `manifest.json` & `sw.js` — Mobil cihazlarda *Ana Ekrana Ekle* (PWA) desteği.
- `robots.txt` & `sitemap.xml` — SEO dosyaları (`ORNEK-ALAN-ADINIZ.com` adresini kendi alan adınızla değiştirin).

## 3 Dakikada Saatlik Otomatik Yayına Alma
1. Bu klasördeki tüm dosyaları (`.github` dahil) GitHub deponuza yükleyin.
2. GitHub'da **Settings → Pages → Source: GitHub Actions** ve **Settings → Actions → General → Workflow permissions: Read and write permissions** seçeneklerini açın.
3. **Actions → Saatlik Kamu Veri Güncelleme ve Yayın → Run workflow** ile ilk yayını başlatın; ardından sistem her saat başı otomatik güncellenip yayınlanacaktır.

> Not: Resmî Gazete, SBB ve ÖSYM'nin doğrudan API'si olmadığından yeni personel alım ilanları için mevcut günlük asistan görevinizden aldığınız güncel `data.json` dosyasını da aynı depoya yükleyerek tam doğrulukla birleştirebilirsiniz.
