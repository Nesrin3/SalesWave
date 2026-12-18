# SalesWave - Sales Prediction System

## TR Proje Hakkinda
SalesWave, Walmart satış verilerini kullanarak mağaza ve departman bazında haftalık satış tahmini yapan bir web uygulamasıdır

## Kullanılan Teknolojiler
- Python: Veri işleme ve makine öğrenmesi.
- Flask: Backend geliştirme ve API işlemleri.
- PostgreSQL: Veritabanı yönetimi.
- HTML: Web sayfasının yapısını oluşturma.
- CSS: Weeb sayfasının tasarımını ve görünümünü düzenleme.
- JavaScript: Kullanıcı setkıleşimlerini ve frontend işlemlerini yönetme.
- Pandas: Veri analizi ve işleme.
- NumPy: Sayısal işlemler.
- Scikit-learn: Makine öğrenmesi ve Random Forest modeli.
- Chart.js: Grafiklerle veri görselleştirme.
- Docker: PostgreSQL veritabanını çalıştırma.
- pg8000: Python ile PostgreSQL bağlantısı.
- Joblib: Eğitilmiş makine öğrenmesi modelini kaydetme ve yükleme.
- Flask-CORS: Fontend ve backend arasındaki bağlantıyı destekleme.

## Proje Özellikleri
- Satış tahmini yapma.
- Mağaza ve departman bilgilerine göre tahmin oluşturma.
- Tahmin geçmişini görüntüleme.
- Mağaza bilgilerini listeleme.
- Model performansını görüntüleme (MAE, RMSE ve R²).
- Satış grafiklerini inceleme.
- Lıght Mode ve Dark Mode arasında geçiş yapma.

## Proje Yapısı
- backend/: Falsk uygulamasının bulunduğu klasör.
- frontend/: HTML, CSS ve JavaScript dosyalarının bulunduğu klasör.
- machine_learning/: Veri işleme ve tahmin kodlarının bulunduğu klasör.
- models/: Eğitilmiş makine öğrenmesi modelinin bulunduğu klasör.
- dataset/: Projede kullanılan veri dosyalarının bulunduğu klasör.
- .env: Veritabanı bağlantı bilgilerinin bulunduğu dosya.
- requirements.txt: Projede kullanılan Python kütüphanelerini içerir.
- .gitignore: Projede paylaşılmaması gereken dosyaları belirtir.

## Kurulum ve Çalıştırma
**1. Proje klasörüne girin:**
```bash
cd "Sales Prediction System Project"
```

**2. Sanal ortamı etkinleştirin**
```bash
.venv\Scripts\activate
```
**3. Gerekli kütüphaneleri yükleyin**
```bash 
pip install -r requirements.txt
```
**4. Backend uygulamasını başlatın**
```bash
python backend/app.py
```

## Veri Seti
Projede Walmart satış veri seti kullanılmıştır.
Veri seti, mağaza ve departmanlara ait geçmiş haftalık satış bilgilerini içerir.

Veriler 2010-02-05 ile 2013-07-26 tarihleri arasındaki kayıtları kapsamaktadır.
Bu nedenle sistem, yalnızca veri setinde bulunan tarihler için tahmin yapabilir.