# ArabaNLP – Doğal Dil İşleme Tabanlı Akıllı Araç Arama ve Fiyat Tahmin Sistemi

Kullanıcıların günlük Türkçe ile yazdığı serbest metin sorgularını (ör. *"800 bine 150 bin km altı hasarsız 2018 Renault"*) analiz ederek yapılandırılmış arama kriterlerine dönüştüren, **Random Forest** modeliyle piyasa fiyatı tahmin eden ve **SQLite** veritabanındaki ilanları puanlayarak sıralayan uçtan uca bir web uygulamasıdır.

## Özellikler

- **Türkçe Doğal Dil İşleme (`ai_engine/nlp_processor.py`):** Regex ve kural tabanlı varlık çıkarımı ile metin içinden **marka**, **kilometre**, **hasar/tramer durumu**, **maksimum bütçe** ve **model yılı** bilgilerini ayrıştırır.
- **Makine Öğrenmesi ile Fiyat Tahmini (`ai_engine/ml_model.py`):** 949 araç ilanından oluşan veri seti üzerinde `LabelEncoder` ve `RandomForestRegressor` (100 karar ağacı) eğiterek piyasa değeri tahmini üretir.
- **Dinamik Veritabanı Sorgulama ve Puanlama (`app/main.py`):** FastAPI tabanlı REST API üzerinden parametreli SQLite sorguları çalıştırır; eşleşen ilanları yaş, kilometre ve hasar durumuna göre 0–100 arasında puanlayıp sıralar.
- **Web Arayüzü (`frontend/index.html`):** Doğal dille arama yapmayı, ayrıştırılan kriterleri, tahmini piyasa fiyatını ve önerilen ilanları anlık olarak listeler.

## Kurulum ve Çalıştırma

1. Depoyu klonlayın ve klasöre geçin:
   ```bash
  git clone https://github.com/bugrahmt/ArabaNLP-Smart-Car-Search.git
   cd ArabaNLP-Smart-Car-Search
   ```

2. Sanal ortam oluşturup bağımlılıkları yükleyin:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. FastAPI sunucusunu proje ana dizininden başlatın:
   ```bash
   uvicorn app.main:app --reload
   ```

4. Tarayıcıdan `http://127.0.0.1:8000` adresini açın.

## Kullanılan Teknolojiler

- **Dil:** Python
- **NLP & ML:** Regex, Scikit-learn (`RandomForestRegressor`, `LabelEncoder`), Pandas
- **Backend & Veritabanı:** FastAPI, Uvicorn, Pydantic, SQLite
- **Veri Toplama:** Selenium, BeautifulSoup4
- **Frontend:** HTML5, CSS3, JavaScript (Fetch API)