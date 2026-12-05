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

