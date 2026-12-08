
import json
import os
from .base import Arac
from .implementations import ElektrikliOtomobil
from .implementations import ElektrikliMinibus
from .implementations import ElektrikliKamyonet
class AracDosyaYoneticisi:
    varsayilan_dosya = "araclar.json"
    def __init__(self, dosya_adi=None):
        if dosya_adi is None:
            self.dosya_adi = self.varsayilan_dosya
        else:
            self.dosya_adi = dosya_adi
    @classmethod
    def varsayilan_dosya_degistir(cls, yeni_ad):
        if not isinstance(yeni_ad, str):
            raise TypeError("Dosya adı metin olmalıdır.")
        if not yeni_ad.strip():
            raise ValueError("Dosya adı boş olamaz.")
        if not yeni_ad.endswith(".json"):
            raise ValueError("Dosya uzantısı JSON olmalıdır.")
        cls.varsayilan_dosya = yeni_ad
    @staticmethod
    def araci_sozluge_cevir(arac):
        if not isinstance(arac, Arac):
            raise TypeError("Geçersiz araç nesnesi.")
        bilgiler = {
            "plaka": arac.plaka,
            "marka": arac.marka,
            "model": arac.model,
            "yil": arac.yil,
            "batarya_kapasitesi": arac.batarya_kapasitesi,
            "sarj_yuzdesi": arac.sarj_yuzdesi,
            "arac_tipi": arac.arac_tipi_getir()
        }
        return bilgiler
    @staticmethod
    def sozlukten_arac_olustur(bilgiler):
        plaka = bilgiler["plaka"]
        marka = bilgiler["marka"]
        model = bilgiler["model"]
        yil = bilgiler["yil"]
        batarya = bilgiler["batarya_kapasitesi"]
        sarj = bilgiler["sarj_yuzdesi"]
        tur = bilgiler["arac_tipi"]
        if tur == "Elektrikli Otomobil":
            return ElektrikliOtomobil(
                plaka, marka, model, yil, batarya, sarj
            )
        elif tur == "Elektrikli Minibüs":
            return ElektrikliMinibus(
                plaka, marka, model, yil, batarya, sarj
            )
        elif tur == "Elektrikli Kamyonet":
            return ElektrikliKamyonet(
                plaka, marka, model, yil, batarya, sarj
            )
        else:
            raise ValueError("Bilinmeyen araç türü.")
    def dosya_var_mi(self):
        return os.path.isfile(self.dosya_adi)
    def araclari_kaydet(self, araclar):
        kayitlar = []
        for arac in araclar:
            bilgiler = self.araci_sozluge_cevir(arac)
            kayitlar.append(bilgiler)
        with open(self.dosya_adi, "w", encoding="utf-8") as dosya:
            json.dump(
                kayitlar,
                dosya,
                ensure_ascii=False,
                indent=4
            )
        return len(kayitlar)
    def araclari_yukle(self):
        if not self.dosya_var_mi():
            return []
        with open(self.dosya_adi, "r", encoding="utf-8") as dosya:
            kayitlar = json.load(dosya)
        if not isinstance(kayitlar, list):
            raise ValueError("Dosya içeriği liste olmalıdır.")
        araclar = []
        plakalar = set()
        for bilgiler in kayitlar:
            arac = self.sozlukten_arac_olustur(bilgiler)
            if arac.plaka in plakalar:
                raise ValueError("Dosyada tekrar eden plaka var.")
            plakalar.add(arac.plaka)
            araclar.append(arac)
        return araclar
    def filoyu_kaydet(self, servis):
        araclar = servis.araclari_listele()
        return self.araclari_kaydet(araclar)
    def filoyu_yukle(self, servis):
        araclar = self.araclari_yukle()
        eklenen = 0
        for arac in araclar:
            if not servis.arac_var_mi(arac.plaka):
                servis.arac_ekle(arac)
                eklenen += 1
        return eklenen
    def kayitli_arac_sayisi(self):
        araclar = self.araclari_yukle()
        return len(araclar)
    def dosya_boyutu(self):
        if not self.dosya_var_mi():
            return 0
        return os.path.getsize(self.dosya_adi)
    def dosya_bilgileri(self):
        bilgiler = {
            "Dosya adı": self.dosya_adi,
            "Dosya mevcut": self.dosya_var_mi(),
            "Kayıtlı araç sayısı": self.kayitli_arac_sayisi(),
            "Dosya boyutu": self.dosya_boyutu()
        }
        return bilgiler
    def yedek_olustur(self, yedek_adi="araclar_yedek.json"):
        if not self.dosya_var_mi():
            return False
        if os.path.abspath(yedek_adi) == os.path.abspath(self.dosya_adi):
            raise ValueError("Yedek dosya adı farklı olmalıdır.")
        araclar = self.araclari_yukle()
        yedek = AracDosyaYoneticisi(yedek_adi)
        yedek.araclari_kaydet(araclar)
        return True
    def yedekten_yukle(self, yedek_adi="araclar_yedek.json"):
        yedek = AracDosyaYoneticisi(yedek_adi)
        if not yedek.dosya_var_mi():
            raise FileNotFoundError("Yedek dosya bulunamadı.")
        araclar = yedek.araclari_yukle()
        self.araclari_kaydet(araclar)
        return len(araclar)
    def dosyayi_temizle(self):
        return self.araclari_kaydet([])

