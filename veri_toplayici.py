import pandas as pd
import time
import random
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup

def veri_topla():
    print("🕵️ Bot gizlilik modunda başlatılıyor (Anti-Ban Aktif)...")
    
    ayarlar = Options()
    ayarlar.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    ayarlar.add_argument("--disable-blink-features=AutomationControlled")
    
    driver = webdriver.Chrome(options=ayarlar)
    arabalar = []
    kac_sayfa_kazinsin = 50 
    
    try:
        for sayfa in range(1, kac_sayfa_kazinsin + 1):
            print(f"📄 Sayfa {sayfa} taranıyor...")
            driver.get(f"https://www.arabam.com/ikinci-el/otomobil?page={sayfa}")
            
            time.sleep(random.uniform(3.5, 6.5))
            
            soup = BeautifulSoup(driver.page_source, "html.parser")
            ilanlar = soup.find_all("tr", class_="listing-list-item")
            
            for ilan in ilanlar:
                try:
                    tdler = ilan.find_all("td")
                    arabalar.append({
                        "Marka": tdler[1].text.strip(),
                        "Model_Detay": tdler[2].text.strip(),
                        "Yil": int(tdler[3].text.strip()),
                        "Kilometre": int(tdler[4].text.strip().replace(".", "").replace(" km", "")),
                        "Fiyat": int(tdler[6].text.strip().replace(".", "").replace(" TL", ""))
                    })
                except Exception:
                    continue 
                    
    except Exception as e:
        print(f"Hata oluştu veya bot yakalandı: {e}")
    finally:
        driver.quit()
        
    df = pd.DataFrame(arabalar)
    df.to_csv("gercek_arac_verileri.csv", index=False)
    print(f"✅ Toplam {len(df)} araç başarıyla kaydedildi.")

if __name__ == "__main__":
    veri_topla()