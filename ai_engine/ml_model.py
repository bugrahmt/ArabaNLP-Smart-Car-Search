import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder

class FiyatTahminci:
    def __init__(self):
        self.durum = "Aktif (Gerçek Veri ile Eğitilmiş ML Modeli)"
        # 100 karar ağacından oluşan güçlü bir orman kuruyoruz
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.marka_encoder = LabelEncoder()
        self.egitildi_mi = False

    def modeli_egit(self, veri_yolu="gercek_arac_verileri.csv"):
        """
        Web scraper ile topladığımız CSV dosyasını okuyup modeli eğitir.
        """
        print("\n⚙️ Gerçek veriler yükleniyor, yapay zeka eğitiliyor...")
        try:
            df = pd.read_csv(veri_yolu)
            
            # İçinde Fiyat veya Kilometre bilgisi eksik olan bozuk satırları temizle
            df = df.dropna(subset=['Fiyat', 'Kilometre', 'Yil', 'Marka'])
            
            # Yapay zeka metin (Renault, Fiat vb.) anlamaz, onları sayılara çeviriyoruz
            df['Marka_Kod'] = self.marka_encoder.fit_transform(df['Marka'])
            
            # Modelin çalışacağı özellikler (X) ve tahmin edeceği hedef (y)
            X = df[['Marka_Kod', 'Yil', 'Kilometre']]
            y = df['Fiyat']
            
            # Ve işte o sihirli an: Modeli eğitiyoruz!
            self.model.fit(X, y)
            self.egitildi_mi = True
            print("✅ Makine Öğrenmesi modeli BAŞARIYLA eğitildi!\n")
            
        except Exception as e:
            print(f"❌ Model eğitiminde bir hata oluştu: {e}")

    def fiyat_tahmin_et(self, arac_ozellikleri: dict) -> int:
        """
        NLP'den gelen sözlük yapısındaki parametreleri alıp, eğitilmiş
        gerçek Random Forest modeline sorarak fiyat tahminini döndürür.
        """
        if not self.egitildi_mi:
            print("Uyarı: Model henüz eğitilmedi, tahmini sonuç döndürülemiyor.")
            return 0
            
        try:
            # NLP'den gelen markayı, modelin anladığı koda çeviriyoruz
            marka = arac_ozellikleri.get("marka", "Bilinmiyor").capitalize()
            
            # Eğer kullanıcının girdiği marka veri setimizde varsa kodunu al, yoksa varsayılan 0 ver
            if marka in self.marka_encoder.classes_:
                marka_kod = self.marka_encoder.transform([marka])[0]
            else:
                marka_kod = 0 
            
            # Diğer özellikleri al (yoksa varsayılan ortalama değerler ata)
            yil = arac_ozellikleri.get("yil", 2015)
            km = arac_ozellikleri.get("kilometre", 150000)
            
            # Tahmin için pandas DataFrame oluşturuyoruz
            X_tahmin = pd.DataFrame([[marka_kod, yil, km]], columns=['Marka_Kod', 'Yil', 'Kilometre'])
            
            # Tahmini yap!
            tahmin = self.model.predict(X_tahmin)[0]
            return int(tahmin)
            
        except Exception as e:
            print(f"Tahmin sırasında hata: {e}")
            return 0

# --- TEST KISMI ---
if __name__ == "__main__":
    tahminci = FiyatTahminci()
    tahminci.modeli_egit("../../gercek_arac_verileri.csv") # Dosya yoluna göre ayarlandı
    
    # NLP'den gelmiş gibi davranan örnek bir test:
    test_araci = {'marka': 'Renault', 'yil': 2020, 'kilometre': 50000}
    fiyat = tahminci.fiyat_tahmin_et(test_araci)
    print(f"🎯 [TEST] {test_araci['marka']} {test_araci['yil']} model {test_araci['kilometre']} km aracın piyasa tahmini: {fiyat:,} TL")