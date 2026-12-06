class AracRepository:
    def __init__(self):
        self.araclar = {}
    # Sisteme yeni araç ekleme
    def arac_ekle(self, arac):
        if arac.plaka in self.araclar:
            raise ValueError("Bu plaka zaten kayıtlı.")
        self.araclar[arac.plaka] = arac
        return True
    # Plakaya göre araç bulma
    def arac_bul(self, plaka):
        return self.araclar.get(plaka.upper())
    # Sistemdeki bütün araçları listeleme
    def araclari_listele(self):
        return list(self.araclar.values())
       # Araç silme
    def arac_sil(self, plaka):

        plaka = plaka.upper()

        if plaka not in self.araclar:
            return False

        del self.araclar[plaka]
        return True

    # Araç sayısını öğrenme
    def arac_sayisi(self):

        return len(self.araclar)

    # Sistemde araç bulunup bulunmadığını kontrol etme
    def arac_var_mi(self, plaka):

        return plaka.upper() in self.araclar

    # Araç bilgilerini güncelleme
    def arac_guncelle(self, plaka, yeni_sarj):

        arac = self.arac_bul(plaka)

        if arac is None:
            return False

        arac.sarj_yuzdesi = yeni_sarj
        return True

    # Sistemdeki bütün araçları temizleme
    def tum_araclari_sil(self):

        self.araclar.clear()
 

