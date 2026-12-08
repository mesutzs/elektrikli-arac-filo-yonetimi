
import unittest
import tempfile
import os
import json
from vehicle.storage import AracDosyaYoneticisi
from vehicle.implementations import ElektrikliOtomobil
from vehicle.implementations import ElektrikliMinibus
from vehicle.implementations import ElektrikliKamyonet
from vehicle.service import AracServisi
class DosyaTestleri(unittest.TestCase):
    def setUp(self):
        self.gecici_klasor = tempfile.TemporaryDirectory()
        self.dosya_adi = os.path.join(
            self.gecici_klasor.name, "araclar.json"
        )
        self.yedek_adi = os.path.join(
            self.gecici_klasor.name, "yedek.json"
        )
        self.yonetici = AracDosyaYoneticisi(self.dosya_adi)
        self.otomobil = ElektrikliOtomobil(
            "34 ABC 123", "Tesla", "Model 3", 2024, 80, 75
        )
        self.minibus = ElektrikliMinibus(
            "19 DEF 456", "Mercedes", "eSprinter", 2023, 96, 50
        )
        self.kamyonet = ElektrikliKamyonet(
            "06 GHI 789", "Ford", "E-Transit", 2025, 90, 20
        )
        self.araclar = [
            self.otomobil, self.minibus, self.kamyonet
        ]
    def tearDown(self):
        self.gecici_klasor.cleanup()
    def test_dosya_baslangicta_yok(self):
        self.assertFalse(self.yonetici.dosya_var_mi())
    def test_dosya_olusturma(self):
        self.yonetici.araclari_kaydet(self.araclar)
        self.assertTrue(self.yonetici.dosya_var_mi())
    def test_arac_kaydetme(self):
        sayi = self.yonetici.araclari_kaydet(self.araclar)
        self.assertEqual(sayi, 3)
    def test_arac_yukleme(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(len(araclar), 3)
    def test_olmayan_dosyayi_yukleme(self):
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar, [])
    def test_bos_liste_kaydetme(self):
        sonuc = self.yonetici.araclari_kaydet([])
        self.assertEqual(sonuc, 0)
        self.assertEqual(self.yonetici.araclari_yukle(), [])
    def test_plaka_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar[0].plaka, "34 ABC 123")
    def test_marka_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar[0].marka, "Tesla")
    def test_model_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar[0].model, "Model 3")
    def test_yil_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar[0].yil, 2024)
    def test_batarya_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar[0].batarya_kapasitesi, 80)
    def test_sarj_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar[0].sarj_yuzdesi, 75)
    def test_otomobil_turu_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertIsInstance(araclar[0], ElektrikliOtomobil)
    def test_minibus_turu_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertIsInstance(araclar[1], ElektrikliMinibus)
    def test_kamyonet_turu_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertIsInstance(araclar[2], ElektrikliKamyonet)
    def test_menzil_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        for eski, yeni in zip(self.araclar, araclar):
            self.assertAlmostEqual(
                eski.menzil_hesapla(), yeni.menzil_hesapla()
            )
    def test_sozluge_cevirme(self):
        bilgiler = self.yonetici.araci_sozluge_cevir(
            self.otomobil
        )
        self.assertEqual(bilgiler["marka"], "Tesla")
        self.assertEqual(bilgiler["sarj_yuzdesi"], 75)
    def test_sozlukten_arac_olusturma(self):
        bilgiler = self.yonetici.araci_sozluge_cevir(
            self.otomobil
        )
        arac = self.yonetici.sozlukten_arac_olustur(bilgiler)
        self.assertIsInstance(arac, ElektrikliOtomobil)
        self.assertEqual(arac.plaka, self.otomobil.plaka)
    def test_hatali_nesne_donusturme(self):
        with self.assertRaises(TypeError):
            self.yonetici.araci_sozluge_cevir("Araba")
    def test_bilinmeyen_arac_turu(self):
        bilgiler = self.yonetici.araci_sozluge_cevir(
            self.otomobil
        )
        bilgiler["arac_tipi"] = "Bilinmeyen"
        with self.assertRaises(ValueError):
            self.yonetici.sozlukten_arac_olustur(bilgiler)
    def test_eksik_arac_bilgisi(self):
        bilgiler = {"plaka": "34 ABC 123"}
        with self.assertRaises(KeyError):
            self.yonetici.sozlukten_arac_olustur(bilgiler)
    def test_tekrar_eden_plaka(self):
        self.yonetici.araclari_kaydet(
            [self.otomobil, self.otomobil]
        )
        with self.assertRaises(ValueError):
            self.yonetici.araclari_yukle()
    def test_bozuk_json_dosyasi(self):
        with open(self.dosya_adi, "w", encoding="utf-8") as dosya:
            dosya.write("Geçersiz JSON içeriği")
        with self.assertRaises(json.JSONDecodeError):
            self.yonetici.araclari_yukle()
    def test_hatali_json_yapisi(self):
        with open(self.dosya_adi, "w", encoding="utf-8") as dosya:
            json.dump({"marka": "Tesla"}, dosya)
        with self.assertRaises(ValueError):
            self.yonetici.araclari_yukle()
    def test_dosya_boyutu(self):
        self.yonetici.araclari_kaydet(self.araclar)
        self.assertGreater(self.yonetici.dosya_boyutu(), 0)
    def test_olmayan_dosya_boyutu(self):
        self.assertEqual(self.yonetici.dosya_boyutu(), 0)
    def test_kayitli_arac_sayisi(self):
        self.yonetici.araclari_kaydet(self.araclar)
        self.assertEqual(self.yonetici.kayitli_arac_sayisi(), 3)
    def test_dosya_bilgileri(self):
        self.yonetici.araclari_kaydet(self.araclar)
        bilgiler = self.yonetici.dosya_bilgileri()
        self.assertTrue(bilgiler["Dosya mevcut"])
        self.assertEqual(bilgiler["Kayıtlı araç sayısı"], 3)
    def test_dosya_temizleme(self):
        self.yonetici.araclari_kaydet(self.araclar)
        self.yonetici.dosyayi_temizle()
        self.assertEqual(self.yonetici.kayitli_arac_sayisi(), 0)
    def test_yedek_olusturma(self):
        self.yonetici.araclari_kaydet(self.araclar)
        sonuc = self.yonetici.yedek_olustur(self.yedek_adi)
        self.assertTrue(sonuc)
        self.assertTrue(os.path.isfile(self.yedek_adi))
    def test_olmayan_dosyayi_yedekleme(self):
        sonuc = self.yonetici.yedek_olustur(self.yedek_adi)
        self.assertFalse(sonuc)
    def test_ayni_dosyaya_yedekleme(self):
        self.yonetici.araclari_kaydet(self.araclar)
        with self.assertRaises(ValueError):
            self.yonetici.yedek_olustur(self.dosya_adi)
    def test_yedekten_yukleme(self):
        self.yonetici.araclari_kaydet(self.araclar)
        self.yonetici.yedek_olustur(self.yedek_adi)
        self.yonetici.dosyayi_temizle()
        sayi = self.yonetici.yedekten_yukle(self.yedek_adi)
        self.assertEqual(sayi, 3)
        self.assertEqual(self.yonetici.kayitli_arac_sayisi(), 3)
    def test_olmayan_yedekten_yukleme(self):
        with self.assertRaises(FileNotFoundError):
            self.yonetici.yedekten_yukle(self.yedek_adi)
    def test_filoyu_kaydetme(self):
        servis = AracServisi()
        for arac in self.araclar:
            servis.arac_ekle(arac)
        sayi = self.yonetici.filoyu_kaydet(servis)
        self.assertEqual(sayi, 3)
    def test_filoyu_yukleme(self):
        self.yonetici.araclari_kaydet(self.araclar)
        servis = AracServisi()
        sayi = self.yonetici.filoyu_yukle(servis)
        self.assertEqual(sayi, 3)
        self.assertEqual(servis.toplam_arac_sayisi(), 3)
    def test_filoya_tekrar_yukleme(self):
        self.yonetici.araclari_kaydet(self.araclar)
        servis = AracServisi()
        self.yonetici.filoyu_yukle(servis)
        sayi = self.yonetici.filoyu_yukle(servis)
        self.assertEqual(sayi, 0)
        self.assertEqual(servis.toplam_arac_sayisi(), 3)
    def test_guncellenen_sarji_kaydetme(self):
        self.otomobil.sarj_yuzdesi = 90
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar[0].sarj_yuzdesi, 90)
    def test_turkce_karakterler(self):
        arac = ElektrikliOtomobil(
            "19 ABC 123", "Togg", "Özel Model", 2025, 88, 100
        )
        self.yonetici.araclari_kaydet([arac])
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar[0].model, "Özel Model")
class SinifMetoduTestleri(unittest.TestCase):
    def setUp(self):
        self.eski_dosya = AracDosyaYoneticisi.varsayilan_dosya
    def tearDown(self):
        AracDosyaYoneticisi.varsayilan_dosya = self.eski_dosya
    def test_varsayilan_dosya_degistirme(self):
        AracDosyaYoneticisi.varsayilan_dosya_degistir(
            "yeni_araclar.json"
        )
        yonetici = AracDosyaYoneticisi()
        self.assertEqual(yonetici.dosya_adi, "yeni_araclar.json")
    def test_hatali_dosya_uzantisi(self):
        with self.assertRaises(ValueError):
            AracDosyaYoneticisi.varsayilan_dosya_degistir(
                "araclar.txt"
            )
    def test_bos_dosya_adi(self):
        with self.assertRaises(ValueError):
            AracDosyaYoneticisi.varsayilan_dosya_degistir("")
    def test_hatali_dosya_adi_tipi(self):
        with self.assertRaises(TypeError):
            AracDosyaYoneticisi.varsayilan_dosya_degistir(123)
    def test_ozel_dosya_adi(self):
        yonetici = AracDosyaYoneticisi("ozel.json")
        self.assertEqual(yonetici.dosya_adi, "ozel.json")
if __name__ == "__main__":
    unittest.main()

import unittest
import tempfile
import os
import json
from vehicle.storage import AracDosyaYoneticisi
from vehicle.implementations import ElektrikliOtomobil
from vehicle.implementations import ElektrikliMinibus
from vehicle.implementations import ElektrikliKamyonet
from vehicle.service import AracServisi
class DosyaTestleri(unittest.TestCase):
    def setUp(self):
        self.gecici_klasor = tempfile.TemporaryDirectory()
        self.dosya_adi = os.path.join(
            self.gecici_klasor.name, "araclar.json"
        )
        self.yedek_adi = os.path.join(
            self.gecici_klasor.name, "yedek.json"
        )
        self.yonetici = AracDosyaYoneticisi(self.dosya_adi)
        self.otomobil = ElektrikliOtomobil(
            "34 ABC 123", "Tesla", "Model 3", 2024, 80, 75
        )
        self.minibus = ElektrikliMinibus(
            "19 DEF 456", "Mercedes", "eSprinter", 2023, 96, 50
        )
        self.kamyonet = ElektrikliKamyonet(
            "06 GHI 789", "Ford", "E-Transit", 2025, 90, 20
        )
        self.araclar = [
            self.otomobil, self.minibus, self.kamyonet
        ]
    def tearDown(self):
        self.gecici_klasor.cleanup()
    def test_dosya_baslangicta_yok(self):
        self.assertFalse(self.yonetici.dosya_var_mi())
    def test_dosya_olusturma(self):
        self.yonetici.araclari_kaydet(self.araclar)
        self.assertTrue(self.yonetici.dosya_var_mi())
    def test_arac_kaydetme(self):
        sayi = self.yonetici.araclari_kaydet(self.araclar)
        self.assertEqual(sayi, 3)
    def test_arac_yukleme(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(len(araclar), 3)
    def test_olmayan_dosyayi_yukleme(self):
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar, [])
    def test_bos_liste_kaydetme(self):
        sonuc = self.yonetici.araclari_kaydet([])
        self.assertEqual(sonuc, 0)
        self.assertEqual(self.yonetici.araclari_yukle(), [])
    def test_plaka_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar[0].plaka, "34 ABC 123")
    def test_marka_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar[0].marka, "Tesla")
    def test_model_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar[0].model, "Model 3")
    def test_yil_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar[0].yil, 2024)
    def test_batarya_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar[0].batarya_kapasitesi, 80)
    def test_sarj_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar[0].sarj_yuzdesi, 75)
    def test_otomobil_turu_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertIsInstance(araclar[0], ElektrikliOtomobil)
    def test_minibus_turu_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertIsInstance(araclar[1], ElektrikliMinibus)
    def test_kamyonet_turu_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertIsInstance(araclar[2], ElektrikliKamyonet)
    def test_menzil_korunuyor(self):
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        for eski, yeni in zip(self.araclar, araclar):
            self.assertAlmostEqual(
                eski.menzil_hesapla(), yeni.menzil_hesapla()
            )
    def test_sozluge_cevirme(self):
        bilgiler = self.yonetici.araci_sozluge_cevir(
            self.otomobil
        )
        self.assertEqual(bilgiler["marka"], "Tesla")
        self.assertEqual(bilgiler["sarj_yuzdesi"], 75)
    def test_sozlukten_arac_olusturma(self):
        bilgiler = self.yonetici.araci_sozluge_cevir(
            self.otomobil
        )
        arac = self.yonetici.sozlukten_arac_olustur(bilgiler)
        self.assertIsInstance(arac, ElektrikliOtomobil)
        self.assertEqual(arac.plaka, self.otomobil.plaka)
    def test_hatali_nesne_donusturme(self):
        with self.assertRaises(TypeError):
            self.yonetici.araci_sozluge_cevir("Araba")
    def test_bilinmeyen_arac_turu(self):
        bilgiler = self.yonetici.araci_sozluge_cevir(
            self.otomobil
        )
        bilgiler["arac_tipi"] = "Bilinmeyen"
        with self.assertRaises(ValueError):
            self.yonetici.sozlukten_arac_olustur(bilgiler)
    def test_eksik_arac_bilgisi(self):
        bilgiler = {"plaka": "34 ABC 123"}
        with self.assertRaises(KeyError):
            self.yonetici.sozlukten_arac_olustur(bilgiler)
    def test_tekrar_eden_plaka(self):
        self.yonetici.araclari_kaydet(
            [self.otomobil, self.otomobil]
        )
        with self.assertRaises(ValueError):
            self.yonetici.araclari_yukle()
    def test_bozuk_json_dosyasi(self):
        with open(self.dosya_adi, "w", encoding="utf-8") as dosya:
            dosya.write("Geçersiz JSON içeriği")
        with self.assertRaises(json.JSONDecodeError):
            self.yonetici.araclari_yukle()
    def test_hatali_json_yapisi(self):
        with open(self.dosya_adi, "w", encoding="utf-8") as dosya:
            json.dump({"marka": "Tesla"}, dosya)
        with self.assertRaises(ValueError):
            self.yonetici.araclari_yukle()
    def test_dosya_boyutu(self):
        self.yonetici.araclari_kaydet(self.araclar)
        self.assertGreater(self.yonetici.dosya_boyutu(), 0)
    def test_olmayan_dosya_boyutu(self):
        self.assertEqual(self.yonetici.dosya_boyutu(), 0)
    def test_kayitli_arac_sayisi(self):
        self.yonetici.araclari_kaydet(self.araclar)
        self.assertEqual(self.yonetici.kayitli_arac_sayisi(), 3)
    def test_dosya_bilgileri(self):
        self.yonetici.araclari_kaydet(self.araclar)
        bilgiler = self.yonetici.dosya_bilgileri()
        self.assertTrue(bilgiler["Dosya mevcut"])
        self.assertEqual(bilgiler["Kayıtlı araç sayısı"], 3)
    def test_dosya_temizleme(self):
        self.yonetici.araclari_kaydet(self.araclar)
        self.yonetici.dosyayi_temizle()
        self.assertEqual(self.yonetici.kayitli_arac_sayisi(), 0)
    def test_yedek_olusturma(self):
        self.yonetici.araclari_kaydet(self.araclar)
        sonuc = self.yonetici.yedek_olustur(self.yedek_adi)
        self.assertTrue(sonuc)
        self.assertTrue(os.path.isfile(self.yedek_adi))
    def test_olmayan_dosyayi_yedekleme(self):
        sonuc = self.yonetici.yedek_olustur(self.yedek_adi)
        self.assertFalse(sonuc)
    def test_ayni_dosyaya_yedekleme(self):
        self.yonetici.araclari_kaydet(self.araclar)
        with self.assertRaises(ValueError):
            self.yonetici.yedek_olustur(self.dosya_adi)
    def test_yedekten_yukleme(self):
        self.yonetici.araclari_kaydet(self.araclar)
        self.yonetici.yedek_olustur(self.yedek_adi)
        self.yonetici.dosyayi_temizle()
        sayi = self.yonetici.yedekten_yukle(self.yedek_adi)
        self.assertEqual(sayi, 3)
        self.assertEqual(self.yonetici.kayitli_arac_sayisi(), 3)
    def test_olmayan_yedekten_yukleme(self):
        with self.assertRaises(FileNotFoundError):
            self.yonetici.yedekten_yukle(self.yedek_adi)
    def test_filoyu_kaydetme(self):
        servis = AracServisi()
        for arac in self.araclar:
            servis.arac_ekle(arac)
        sayi = self.yonetici.filoyu_kaydet(servis)
        self.assertEqual(sayi, 3)
    def test_filoyu_yukleme(self):
        self.yonetici.araclari_kaydet(self.araclar)
        servis = AracServisi()
        sayi = self.yonetici.filoyu_yukle(servis)
        self.assertEqual(sayi, 3)
        self.assertEqual(servis.toplam_arac_sayisi(), 3)
    def test_filoya_tekrar_yukleme(self):
        self.yonetici.araclari_kaydet(self.araclar)
        servis = AracServisi()
        self.yonetici.filoyu_yukle(servis)
        sayi = self.yonetici.filoyu_yukle(servis)
        self.assertEqual(sayi, 0)
        self.assertEqual(servis.toplam_arac_sayisi(), 3)
    def test_guncellenen_sarji_kaydetme(self):
        self.otomobil.sarj_yuzdesi = 90
        self.yonetici.araclari_kaydet(self.araclar)
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar[0].sarj_yuzdesi, 90)
    def test_turkce_karakterler(self):
        arac = ElektrikliOtomobil(
            "19 ABC 123", "Togg", "Özel Model", 2025, 88, 100
        )
        self.yonetici.araclari_kaydet([arac])
        araclar = self.yonetici.araclari_yukle()
        self.assertEqual(araclar[0].model, "Özel Model")
class SinifMetoduTestleri(unittest.TestCase):
    def setUp(self):
        self.eski_dosya = AracDosyaYoneticisi.varsayilan_dosya
    def tearDown(self):
        AracDosyaYoneticisi.varsayilan_dosya = self.eski_dosya
    def test_varsayilan_dosya_degistirme(self):
        AracDosyaYoneticisi.varsayilan_dosya_degistir(
            "yeni_araclar.json"
        )
        yonetici = AracDosyaYoneticisi()
        self.assertEqual(yonetici.dosya_adi, "yeni_araclar.json")
    def test_hatali_dosya_uzantisi(self):
        with self.assertRaises(ValueError):
            AracDosyaYoneticisi.varsayilan_dosya_degistir(
                "araclar.txt"
            )
    def test_bos_dosya_adi(self):
        with self.assertRaises(ValueError):
            AracDosyaYoneticisi.varsayilan_dosya_degistir("")
    def test_hatali_dosya_adi_tipi(self):
        with self.assertRaises(TypeError):
            AracDosyaYoneticisi.varsayilan_dosya_degistir(123)
    def test_ozel_dosya_adi(self):
        yonetici = AracDosyaYoneticisi("ozel.json")
        self.assertEqual(yonetici.dosya_adi, "ozel.json")
if __name__ == "__main__":
    unittest.main()

