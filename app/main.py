import sqlite3
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from ai_engine.nlp_processor import ArabaNLP
from ai_engine.ml_model import FiyatTahminci

app = FastAPI(title="Akıllı Araç Arama API")

nlp_motoru = ArabaNLP()
ml_motoru = FiyatTahminci()

@app.on_event("startup")
def sunucu_baslarken():
    print("\n🚀 API Ayağa Kalkıyor...")
    ml_motoru.modeli_egit("gercek_arac_verileri.csv")

@app.get("/")
def ana_sayfayi_goster():
    return FileResponse("frontend/index.html")

class KullaniciSorgusu(BaseModel):
    metin: str

def veritabanindan_arac_getir(ozellikler):
    try:
        baglanti = sqlite3.connect("arac_veritabani.db")
        imlec = baglanti.cursor()
        
        sorgu = "SELECT Marka, Model_Detay, Yil, Kilometre, Fiyat, Hasar_Durumu, Hasar_Miktari FROM ilanlar WHERE 1=1"
        parametreler = []
        
        if "maks_butce" in ozellikler:
            sorgu += " AND Fiyat <= ?"
            parametreler.append(ozellikler["maks_butce"])
        
        if "marka" in ozellikler:
            sorgu += " AND Marka LIKE ?"
            parametreler.append(f"%{ozellikler['marka']}%")
            
        if "kilometre" in ozellikler:
            sorgu += " AND Kilometre <= ?"
            parametreler.append(ozellikler["kilometre"])

        if "hasarsiz_istiyor" in ozellikler and ozellikler["hasarsiz_istiyor"]:
            sorgu += " AND Hasar_Durumu = 'Hasarsız'"
        elif "maks_hasar" in ozellikler:
            sorgu += " AND Hasar_Miktari <= ?"
            parametreler.append(ozellikler["maks_hasar"])
            
        sorgu += " LIMIT 20" 
        
        imlec.execute(sorgu, parametreler)
        sonuclar = imlec.fetchall()
        baglanti.close()
        
        ilanlar = []
        for arac in sonuclar:
            yil = arac[2]
            km = arac[3]
            fiyat = arac[4]
            hasar_durumu = arac[5]
            
            puan = 100
            yas = 2026 - yil
            puan -= (yas * 1.5)
            puan -= (km / 10000)
            
            if hasar_durumu == "Hasar Kayıtlı":
                puan -= 15
            elif hasar_durumu == "Ağır Hasarlı":
                puan -= 40
                
            puan = max(0, min(100, round(puan, 1)))
            hasar_metni = "Hasarsız" if hasar_durumu == "Hasarsız" else f"{hasar_durumu} ({arac[6]:,} TL)"
            
            ilanlar.append({
                "metin": f"{arac[0]} {arac[1]} | {yil} Model | {km:,} km | 🛡️ {hasar_metni} | 💰 {fiyat:,} TL",
                "puan": puan
            })
            
        ilanlar = sorted(ilanlar, key=lambda x: x['puan'], reverse=True)
        return ilanlar
    except Exception as e:
        print(f"❌ SQL Hatası Yakalandı: {e}")
        return []

@app.post("/arac-ara")
def arac_ara_ve_tahmin_et(sorgu: KullaniciSorgusu):
    cikarilan_ozellikler = nlp_motoru.metni_analiz_et(sorgu.metin)
    hesaplanan_fiyat = ml_motoru.fiyat_tahmin_et(cikarilan_ozellikler)
    gercek_ilanlar = veritabanindan_arac_getir(cikarilan_ozellikler)
    
    if "maks_butce" in cikarilan_ozellikler and hesaplanan_fiyat > cikarilan_ozellikler["maks_butce"]:
        hesaplanan_fiyat = cikarilan_ozellikler["maks_butce"]
        
    return {
        "mesaj": "Başarılı",
        "anlasilan_ozellikler": cikarilan_ozellikler,
        "tahmini_piyasa_fiyati_TL": hesaplanan_fiyat,
        "gercek_ilanlar": gercek_ilanlar
    }