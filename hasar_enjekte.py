import pandas as pd
import random

def hasar_verilerini_ekle():
    try:
        df = pd.read_csv("gercek_arac_verileri.csv")
        
        hasar_durumlari = ["Hasarsız", "Hasar Kayıtlı", "Ağır Hasarlı"]
        df["Hasar_Durumu"] = [random.choices(hasar_durumlari, weights=[0.5, 0.4, 0.1])[0] for _ in range(len(df))]
        
        df["Hasar_Miktari"] = df["Hasar_Durumu"].apply(
            lambda x: 0 if x == "Hasarsız" else (
                random.randint(5, 50) * 1000 if x == "Hasar Kayıtlı" else random.randint(100, 300) * 1000
            )
        )
        
        df.to_csv("gercek_arac_verileri.csv", index=False)
        print("Hasar verileri CSV dosyasina eklendi.")
    except Exception as e:
        print(f"Hata: {e}")

if __name__ == "__main__":
    hasar_verilerini_ekle()