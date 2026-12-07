from .base import Arac
from .repository import AracRepository
class AracServisi:
    def __init__(self):
        self.depo = AracRepository()
    # Araç ekleme
    def arac_ekle(self, arac):
        if not isinstance(arac, Arac):
            raise TypeError("Geçersiz araç nesnesi.")
        return self.depo.arac_ekle(arac)
    # Araç silme
    def arac_sil(self, plaka):
        return self.depo.arac_sil(plaka)
    # Plakaya göre araç bulma
    def arac_bul(self, plaka):
        return self.depo.arac_bul(plaka)
    # Bütün araçları listeleme
    def araclari_listele(self):
        return self.depo.araclari_listele()
    # Toplam araç sayısı
    def toplam_arac_sayisi(self):
        return self.depo.arac_sayisi()
    # Araç kayıt kontrolü
    def arac_var_mi(self, plaka):
        return self.depo.arac_var_mi(plaka)
    # Şarj oranını güncelleme
    def sarj_guncelle(self, plaka, yeni_sarj):
        return self.depo.arac_guncelle(
            plaka, yeni_sarj
        )
    # Aracın kalan menzilini hesaplama
    def menzil_bilgisi(self, plaka):
        arac = self.arac_bul(plaka)
        if arac is None:
            return None
        return round(arac.menzil_hesapla(), 2)
    # Şarjı düşük araçları bulma
    def dusuk_sarjli_araclar(self, sinir=20):
        sonuc = []
        for arac in self.araclari_listele():
            if arac.sarj_yuzdesi < sinir:
                sonuc.append(arac)
        return sonuc
    # Tam şarjlı araçları bulma
    def tam_sarjli_araclar(self):
        sonuc = []
        for arac in self.araclari_listele():
            if arac.sarj_yuzdesi == 100:
                sonuc.append(arac)
        return sonuc
    # Markaya göre araç arama
    def markaya_gore_ara(self, marka):
        sonuc = []
        for arac in self.araclari_listele():
            if arac.marka.lower() == marka.lower():
                sonuc.append(arac)
        return sonuc
    # Araç türüne göre filtreleme
    def ture_gore_ara(self, arac_tipi):
        sonuc = []
        for arac in self.araclari_listele():
            if arac.arac_tipi_getir().lower() == arac_tipi.lower():
                sonuc.append(arac)
        return sonuc
    # Üretim yılına göre filtreleme
    def yila_gore_ara(self, yil):
        sonuc = []
        for arac in self.araclari_listele():
            if arac.yil == yil:
                sonuc.append(arac)
        return sonuc
    # Filonun toplam batarya kapasitesi
    def toplam_batarya_kapasitesi(self):
        toplam = 0
        for arac in self.araclari_listele():
            toplam += arac.batarya_kapasitesi
        return toplam
    # Filonun ortalama şarj oranı
    def ortalama_sarj(self):
        araclar = self.araclari_listele()
        if len(araclar) == 0:
            return 0
        toplam = 0
        for arac in araclar:
            toplam += arac.sarj_yuzdesi
        return round(toplam / len(araclar), 2)
    # Filonun toplam kalan menzili
    def toplam_menzil(self):
        toplam = 0
        for arac in self.araclari_listele():
            toplam += arac.menzil_hesapla()
        return round(toplam, 2)
    # En uzun menzile sahip araç
    def en_uzun_menzilli_arac(self):
        araclar = self.araclari_listele()
        if len(araclar) == 0:
            return None
        en_iyi_arac = araclar[0]
        for arac in araclar:
            if arac.menzil_hesapla() > en_iyi_arac.menzil_hesapla():
                en_iyi_arac = arac
        return en_iyi_arac
    # En düşük şarja sahip araç
    def en_dusuk_sarjli_arac(self):
        araclar = self.araclari_listele()
        if len(araclar) == 0:
            return None
        en_dusuk = araclar[0]
        for arac in araclar:
            if arac.sarj_yuzdesi < en_dusuk.sarj_yuzdesi:
                en_dusuk = arac
        return en_dusuk
    # Belirli mesafeyi gidebilecek araçlar
    def uygun_araclari_bul(self, mesafe):
        if mesafe <= 0:
            raise ValueError("Mesafe pozitif olmalıdır.")
        sonuc = []
        for arac in self.araclari_listele():
            if arac.menzil_hesapla() >= mesafe:
                sonuc.append(arac)
        return sonuc
    # Araç türlerinin sayılarını hesaplama
    def arac_turu_sayilari(self):
        sayilar = {}
        for arac in self.araclari_listele():
            tur = arac.arac_tipi_getir()
            if tur in sayilar:
                sayilar[tur] += 1
            else:
                sayilar[tur] = 1
        return sayilar
    # Genel filo raporu
    def filo_raporu(self):
        rapor = {
            "Toplam araç": self.toplam_arac_sayisi(),
            "Ortalama şarj": self.ortalama_sarj(),
            "Toplam menzil": self.toplam_menzil(),
            "Toplam batarya": self.toplam_batarya_kapasitesi(),
            "Düşük şarjlı araç": len(self.dusuk_sarjli_araclar()),
            "Tam şarjlı araç": len(self.tam_sarjli_araclar())
        }
        return rapor
    @staticmethod
    def sarj_durumu(yuzde):
        if not 0 <= yuzde <= 100:
            raise ValueError("Geçersiz şarj oranı.")
        if yuzde <= 10:
            return "Kritik"
        elif yuzde <= 20:
            return "Düşük"
        elif yuzde <= 50:
            return "Orta"
        elif yuzde < 100:
            return "Yüksek"
        else:
            return "Tam dolu"

