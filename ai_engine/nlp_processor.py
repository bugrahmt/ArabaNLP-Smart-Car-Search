import re

class ArabaNLP:
    def __init__(self):
        # Marka havuzu
        self.markalar = ["renault", "fiat", "volkswagen", "ford", "toyota", "hyundai", "peugeot", "honda", "nissan", "opel", "bmw", "mercedes", "audi", "skoda", "dacia", "citroen", "kia", "chevrolet", "seat"]

    def metni_analiz_et(self, metin: str) -> dict:
        metin = metin.lower()
        ozellikler = {}

        # 1. Marka Tespiti
        for marka in self.markalar:
            if marka in metin:
                ozellikler["marka"] = marka.capitalize()
                break

        # 2. Kilometre Tespiti
        km_sablon = re.search(r'(\d+[\d\.]*)\s*(bin|binde)?\s*(km|kilometre)', metin)
        if km_sablon:
            km_sayi = float(km_sablon.group(1).replace('.', ''))
            if km_sablon.group(2) in ['bin', 'binde']:
                ozellikler["kilometre"] = int(km_sayi * 1000)
            else:
                ozellikler["kilometre"] = int(km_sayi)
            # Kilometreyi metinden çıkarıyoruz ki bütçe ile karışmasın
            metin = metin.replace(km_sablon.group(0), "")

        # 3. Hasar / Tramer Tespiti
        if re.search(r'(hasarsız|tramersiz|boyasız|hatasız)', metin):
            ozellikler["hasarsiz_istiyor"] = True
        else:
            tramer_sablon = re.search(r'(\d+[\d\.]*)\s*(bin)?\s*(tramer|hasar)', metin)
            if tramer_sablon:
                tramer_sayi = float(tramer_sablon.group(1).replace('.', ''))
                if tramer_sablon.group(2) == 'bin':
                    ozellikler["maks_hasar"] = int(tramer_sayi * 1000)
                else:
                    ozellikler["maks_hasar"] = int(tramer_sayi)
                metin = metin.replace(tramer_sablon.group(0), "")

        # 4. Bütçe Tespiti
        butce_sablon = re.search(r'(\d+[\d\.]*)\s*(milyon|bin|bine)?\s*(tl|lira)?', metin)
        if butce_sablon:
            sayi = float(butce_sablon.group(1).replace('.', ''))
            carpan = butce_sablon.group(2)
            if carpan == 'milyon':
                ozellikler["maks_butce"] = int(sayi * 1000000)
            elif carpan in ['bin', 'bine']:
                ozellikler["maks_butce"] = int(sayi * 1000)
            elif sayi > 10000:
                ozellikler["maks_butce"] = int(sayi)

        # 5. Yıl Tespiti
        yil_sablon = re.search(r'(19|20)\d{2}', metin)
        if yil_sablon:
            ozellikler["yil"] = int(yil_sablon.group(0))

        return ozellikler