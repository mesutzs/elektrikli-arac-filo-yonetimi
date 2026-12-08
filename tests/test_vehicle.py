
import unittest
from vehicle.base import Arac
from vehicle.implementations import ElektrikliOtomobil
from vehicle.implementations import ElektrikliMinibus
from vehicle.implementations import ElektrikliKamyonet
from vehicle.repository import AracRepository
from vehicle.service import AracServisi
class AracTestleri(unittest.TestCase):
    def setUp(self):
        self.otomobil = ElektrikliOtomobil(
            "34 ABC 123", "Tesla", "Model 3", 2024, 80, 100
        )
        self.minibus = ElektrikliMinibus(
            "19 DEF 456", "Mercedes", "eSprinter", 2023, 96, 50
        )
        self.kamyonet = ElektrikliKamyonet(
            "06 GHI 789", "Ford", "E-Transit", 2025, 90, 20
        )
    def test_plaka(self):
        self.assertEqual(self.otomobil.plaka, "34 ABC 123")
    def test_marka(self):
        self.assertEqual(self.otomobil.marka, "Tesla")
    def test_model(self):
        self.assertEqual(self.otomobil.model, "Model 3")
    def test_uretim_yili(self):
        self.assertEqual(self.otomobil.yil, 2024)
    def test_batarya_kapasitesi(self):
        self.assertEqual(self.otomobil.batarya_kapasitesi, 80)
    def test_sarj_yuzdesi(self):
        self.assertEqual(self.otomobil.sarj_yuzdesi, 100)
    def test_plaka_buyuk_harf(self):
        self.otomobil.plaka = "34 abc 123"
        self.assertEqual(self.otomobil.plaka, "34 ABC 123")
    def test_plaka_bosluk_temizleme(self):
        self.otomobil.plaka = " 34 ABC 123 "
        self.assertEqual(self.otomobil.plaka, "34 ABC 123")
    def test_bos_plaka(self):
        with self.assertRaises(ValueError):
            self.otomobil.plaka = ""
    def test_hatali_plaka_tipi(self):
        with self.assertRaises(ValueError):
            self.otomobil.plaka = 123
    def test_bos_marka(self):
        with self.assertRaises(ValueError):
            self.otomobil.marka = ""
    def test_bos_model(self):
        with self.assertRaises(ValueError):
            self.otomobil.model = ""
    def test_hatali_yil(self):
        with self.assertRaises(ValueError):
            self.otomobil.yil = 1500
    def test_hatali_yil_tipi(self):
        with self.assertRaises(ValueError):
            self.otomobil.yil = "2024"
    def test_negatif_batarya(self):
        with self.assertRaises(ValueError):
            self.otomobil.batarya_kapasitesi = -50
    def test_sifir_batarya(self):
        with self.assertRaises(ValueError):
            self.otomobil.batarya_kapasitesi = 0
    def test_negatif_sarj(self):
        with self.assertRaises(ValueError):
            self.otomobil.sarj_yuzdesi = -10
    def test_yuzden_buyuk_sarj(self):
        with self.assertRaises(ValueError):
            self.otomobil.sarj_yuzdesi = 150
    def test_sarj_alt_sinir(self):
        self.otomobil.sarj_yuzdesi = 0
        self.assertEqual(self.otomobil.sarj_yuzdesi, 0)
    def test_sarj_ust_sinir(self):
        self.otomobil.sarj_yuzdesi = 100
        self.assertEqual(self.otomobil.sarj_yuzdesi, 100)
    def test_otomobil_menzili(self):
        self.assertAlmostEqual(
            self.otomobil.menzil_hesapla(), 500
        )
    def test_minibus_menzili(self):
        self.assertAlmostEqual(
            self.minibus.menzil_hesapla(), 200
        )
    def test_kamyonet_menzili(self):
        self.assertAlmostEqual(
            self.kamyonet.menzil_hesapla(), 60
        )
    def test_bos_batarya_menzili(self):
        self.otomobil.sarj_yuzdesi = 0
        self.assertEqual(self.otomobil.menzil_hesapla(), 0)
    def test_yarim_sarj_menzili(self):
        self.otomobil.sarj_yuzdesi = 50
        self.assertAlmostEqual(
            self.otomobil.menzil_hesapla(), 250
        )
    def test_otomobil_tipi(self):
        self.assertEqual(
            self.otomobil.arac_tipi_getir(), "Elektrikli Otomobil"
        )
    def test_minibus_tipi(self):
        self.assertEqual(
            self.minibus.arac_tipi_getir(), "Elektrikli Minibüs"
        )
    def test_kamyonet_tipi(self):
        self.assertEqual(
            self.kamyonet.arac_tipi_getir(), "Elektrikli Kamyonet"
        )
    def test_kalitim(self):
        self.assertIsInstance(self.otomobil, Arac)
        self.assertIsInstance(self.minibus, Arac)
        self.assertIsInstance(self.kamyonet, Arac)
    def test_soyut_sinif(self):
        with self.assertRaises(TypeError):
            Arac("34 ABC 123", "Tesla", "Model 3", 2024, 80)
    def test_arac_bilgileri(self):
        bilgi = self.otomobil.bilgileri_goster()
        self.assertIn("Tesla", bilgi)
        self.assertIn("Model 3", bilgi)
        self.assertIn("34 ABC 123", bilgi)
    def test_cok_bicimlilik(self):
        araclar = [self.otomobil, self.minibus, self.kamyonet]
        menziller = []
        for arac in araclar:
            menziller.append(arac.menzil_hesapla())
        self.assertEqual(menziller, [500, 200, 60])
class RepositoryTestleri(unittest.TestCase):
    def setUp(self):
        self.depo = AracRepository()
        self.arac = ElektrikliOtomobil(
            "34 ABC 123", "Tesla", "Model 3", 2024, 80, 75
        )
    def test_bos_depo(self):
        self.assertEqual(self.depo.arac_sayisi(), 0)
    def test_arac_ekleme(self):
        sonuc = self.depo.arac_ekle(self.arac)
        self.assertTrue(sonuc)
        self.assertEqual(self.depo.arac_sayisi(), 1)
    def test_tekrar_arac_ekleme(self):
        self.depo.arac_ekle(self.arac)
        with self.assertRaises(ValueError):
            self.depo.arac_ekle(self.arac)
    def test_arac_bulma(self):
        self.depo.arac_ekle(self.arac)
        bulunan = self.depo.arac_bul("34 ABC 123")
        self.assertEqual(bulunan, self.arac)
    def test_kucuk_harfle_arama(self):
        self.depo.arac_ekle(self.arac)
        bulunan = self.depo.arac_bul("34 abc 123")
        self.assertEqual(bulunan, self.arac)
    def test_olmayan_araci_bulma(self):
        self.assertIsNone(
            self.depo.arac_bul("99 XYZ 999")
        )
    def test_arac_listeleme(self):
        self.depo.arac_ekle(self.arac)
        araclar = self.depo.araclari_listele()
        self.assertEqual(len(araclar), 1)
        self.assertIn(self.arac, araclar)
    def test_arac_silme(self):
        self.depo.arac_ekle(self.arac)
        sonuc = self.depo.arac_sil("34 ABC 123")
        self.assertTrue(sonuc)
        self.assertEqual(self.depo.arac_sayisi(), 0)
    def test_olmayan_araci_silme(self):
        sonuc = self.depo.arac_sil("99 XYZ 999")
        self.assertFalse(sonuc)
    def test_arac_var_mi(self):
        self.depo.arac_ekle(self.arac)
        self.assertTrue(
            self.depo.arac_var_mi("34 ABC 123")
        )
    def test_arac_yok_mu(self):
        self.assertFalse(
            self.depo.arac_var_mi("99 XYZ 999")
        )
    def test_arac_guncelleme(self):
        self.depo.arac_ekle(self.arac)
        sonuc = self.depo.arac_guncelle("34 ABC 123", 50)
        self.assertTrue(sonuc)
        self.assertEqual(self.arac.sarj_yuzdesi, 50)
    def test_olmayan_araci_guncelleme(self):
        sonuc = self.depo.arac_guncelle("99 XYZ 999", 50)
        self.assertFalse(sonuc)
    def test_hatali_sarj_guncelleme(self):
        self.depo.arac_ekle(self.arac)
        with self.assertRaises(ValueError):
            self.depo.arac_guncelle("34 ABC 123", 200)
    def test_tum_araclari_silme(self):
        self.depo.arac_ekle(self.arac)
        self.depo.tum_araclari_sil()
        self.assertEqual(self.depo.arac_sayisi(), 0)
class ServisTestleri(unittest.TestCase):
    def setUp(self):
        self.servis = AracServisi()
        self.otomobil = ElektrikliOtomobil(
            "34 ABC 123", "Tesla", "Model 3", 2024, 80, 100
        )
        self.minibus = ElektrikliMinibus(
            "19 DEF 456", "Mercedes", "eSprinter", 2023, 96, 50
        )
        self.kamyonet = ElektrikliKamyonet(
            "06 GHI 789", "Ford", "E-Transit", 2025, 90, 10
        )
        self.servis.arac_ekle(self.otomobil)
        self.servis.arac_ekle(self.minibus)
        self.servis.arac_ekle(self.kamyonet)
    def test_toplam_arac_sayisi(self):
        self.assertEqual(
            self.servis.toplam_arac_sayisi(), 3
        )
    def test_hatali_nesne_ekleme(self):
        with self.assertRaises(TypeError):
            self.servis.arac_ekle("Araba")
    def test_tekrar_kayit(self):
        with self.assertRaises(ValueError):
            self.servis.arac_ekle(self.otomobil)
    def test_arac_arama(self):
        arac = self.servis.arac_bul("34 ABC 123")
        self.assertEqual(arac, self.otomobil)
    def test_arac_listeleme(self):
        araclar = self.servis.araclari_listele()
        self.assertEqual(len(araclar), 3)
    def test_arac_silme(self):
        self.servis.arac_sil("34 ABC 123")
        self.assertEqual(
            self.servis.toplam_arac_sayisi(), 2
        )
    def test_arac_kontrolu(self):
        self.assertTrue(
            self.servis.arac_var_mi("34 ABC 123")
        )
    def test_sarj_guncelleme(self):
        self.servis.sarj_guncelle("34 ABC 123", 80)
        self.assertEqual(self.otomobil.sarj_yuzdesi, 80)
    def test_menzil_bilgisi(self):
        menzil = self.servis.menzil_bilgisi("34 ABC 123")
        self.assertAlmostEqual(menzil, 500)
    def test_olmayan_aracin_menzili(self):
        self.assertIsNone(
            self.servis.menzil_bilgisi("99 XYZ 999")
        )
    def test_dusuk_sarjli_araclar(self):
        araclar = self.servis.dusuk_sarjli_araclar()
        self.assertEqual(len(araclar), 1)
        self.assertIn(self.kamyonet, araclar)
    def test_ozel_sarj_siniri(self):
        araclar = self.servis.dusuk_sarjli_araclar(60)
        self.assertEqual(len(araclar), 2)
    def test_tam_sarjli_araclar(self):
        araclar = self.servis.tam_sarjli_araclar()
        self.assertEqual(len(araclar), 1)
        self.assertIn(self.otomobil, araclar)
    def test_marka_filtreleme(self):
        araclar = self.servis.markaya_gore_ara("Tesla")
        self.assertEqual(len(araclar), 1)
        self.assertIn(self.otomobil, araclar)
    def test_olmayan_marka(self):
        araclar = self.servis.markaya_gore_ara("BMW")
        self.assertEqual(len(araclar), 0)
    def test_tur_filtreleme(self):
        araclar = self.servis.ture_gore_ara(
            "Elektrikli Minibüs"
        )
        self.assertIn(self.minibus, araclar)
        self.assertEqual(len(araclar), 1)
    def test_yil_filtreleme(self):
        araclar = self.servis.yila_gore_ara(2025)
        self.assertIn(self.kamyonet, araclar)
        self.assertEqual(len(araclar), 1)
    def test_toplam_batarya(self):
        toplam = self.servis.toplam_batarya_kapasitesi()
        self.assertEqual(toplam, 266)
    def test_ortalama_sarj(self):
        ortalama = self.servis.ortalama_sarj()
        self.assertAlmostEqual(ortalama, 53.33)
    def test_toplam_menzil(self):
        toplam = self.servis.toplam_menzil()
        self.assertAlmostEqual(toplam, 730)
    def test_en_uzun_menzil(self):
        arac = self.servis.en_uzun_menzilli_arac()
        self.assertEqual(arac, self.otomobil)
    def test_en_dusuk_sarj(self):
        arac = self.servis.en_dusuk_sarjli_arac()
        self.assertEqual(arac, self.kamyonet)
    def test_mesafeye_uygun_araclar(self):
        araclar = self.servis.uygun_araclari_bul(250)
        self.assertEqual(len(araclar), 1)
        self.assertIn(self.otomobil, araclar)
    def test_yetersiz_menzil(self):
        araclar = self.servis.uygun_araclari_bul(1000)
        self.assertEqual(len(araclar), 0)
    def test_negatif_mesafe(self):
        with self.assertRaises(ValueError):
            self.servis.uygun_araclari_bul(-100)
    def test_sifir_mesafe(self):
        with self.assertRaises(ValueError):
            self.servis.uygun_araclari_bul(0)
    def test_arac_turu_sayilari(self):
        sayilar = self.servis.arac_turu_sayilari()
        self.assertEqual(sayilar["Elektrikli Otomobil"], 1)
        self.assertEqual(sayilar["Elektrikli Minibüs"], 1)
        self.assertEqual(sayilar["Elektrikli Kamyonet"], 1)
    def test_filo_raporu(self):
        rapor = self.servis.filo_raporu()
        self.assertEqual(rapor["Toplam araç"], 3)
        self.assertEqual(rapor["Toplam batarya"], 266)
        self.assertEqual(rapor["Ortalama şarj"], 53.33)
        self.assertEqual(rapor["Düşük şarjlı araç"], 1)
        self.assertEqual(rapor["Tam şarjlı araç"], 1)
    def test_kritik_sarj(self):
        self.assertEqual(
            AracServisi.sarj_durumu(5), "Kritik"
        )
    def test_dusuk_sarj(self):
        self.assertEqual(
            AracServisi.sarj_durumu(15), "Düşük"
        )
    def test_orta_sarj(self):
        self.assertEqual(
            AracServisi.sarj_durumu(40), "Orta"
        )
    def test_yuksek_sarj(self):
        self.assertEqual(
            AracServisi.sarj_durumu(80), "Yüksek"
        )
    def test_tam_sarj(self):
        self.assertEqual(
            AracServisi.sarj_durumu(100), "Tam dolu"
        )
    def test_gecersiz_sarj(self):
        with self.assertRaises(ValueError):
            AracServisi.sarj_durumu(150)
class BosFiloTestleri(unittest.TestCase):
    def setUp(self):
        self.servis = AracServisi()
    def test_bos_filo_arac_sayisi(self):
        self.assertEqual(
            self.servis.toplam_arac_sayisi(), 0
        )
    def test_bos_filo_ortalama_sarj(self):
        self.assertEqual(self.servis.ortalama_sarj(), 0)
    def test_bos_filo_toplam_menzil(self):
        self.assertEqual(self.servis.toplam_menzil(), 0)
    def test_bos_filo_batarya(self):
        self.assertEqual(
            self.servis.toplam_batarya_kapasitesi(), 0
        )
    def test_bos_filo_en_uzun_menzil(self):
        self.assertIsNone(
            self.servis.en_uzun_menzilli_arac()
        )
    def test_bos_filo_en_dusuk_sarj(self):
        self.assertIsNone(
            self.servis.en_dusuk_sarjli_arac()
        )
    def test_bos_filo_listeleme(self):
        self.assertEqual(
            self.servis.araclari_listele(), []
        )
    def test_bos_filo_tur_sayilari(self):
        self.assertEqual(
            self.servis.arac_turu_sayilari(), {}
        )
    def test_bos_filo_raporu(self):
        rapor = self.servis.filo_raporu()
        for deger in rapor.values():
            self.assertEqual(deger, 0)
if __name__ == "__main__":
    unittest.main()

