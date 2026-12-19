import sqlite3
import pandas as pd

def veritabanini_kur():
    print("⚙️ Veritabanı oluşturuluyor ve veriler aktarılıyor...")
    
    try:
        # 1. Aşama: CSV dosyamızı Pandas ile okuyoruz
        df = pd.read_csv("gercek_arac_verileri.csv")
    except FileNotFoundError:
        print("❌ Hata: 'gercek_arac_verileri.csv' dosyası bulunamadı. Lütfen ana dizinde olduğundan emin ol.")
        return

    # 2. Aşama: SQLite veritabanına bağlanıyoruz (Dosya yoksa otomatik yaratılır)
    baglanti = sqlite3.connect("arac_veritabani.db")
    
    # 3. Aşama: Pandas'ın gücünü kullanarak tek satırda tüm tabloyu SQL'e yazıyoruz
    # Tablomuzun adını "ilanlar" koyuyoruz.
    df.to_sql("ilanlar", baglanti, if_exists="replace", index=False)
    
    # İşlemi kaydedip bağlantıyı kapatıyoruz
    baglanti.commit()
    baglanti.close()
    
    print("✅ Harika! CSV verileri başarıyla SQLite veritabanına (arac_veritabani.db) aktarıldı.")
    print("Artık sistemimiz gerçek SQL sorgularına hazır!")

if __name__ == "__main__":
    veritabanini_kur()