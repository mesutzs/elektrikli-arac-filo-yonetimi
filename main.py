
from vehicle.implementations import ElektrikliOtomobil
from vehicle.implementations import ElektrikliMinibus
from vehicle.implementations import ElektrikliKamyonet
from vehicle.service import AracServisi
from vehicle.demo import demo_calistir
from vehicle.demo import ornek_araclari_olustur
from vehicle.storage import AracDosyaYoneticisi
class FiloUygulamasi:
    def __init__(self):
        self.servis = AracServisi()
        self.dosya_yoneticisi = AracDosyaYoneticisi()
        self.calisiyor = True
        self.kayit_guvenli = True
        self.kayitlari_yukle()
    @staticmethod
    def baslik_yaz(baslik):
        print("=" * 45)
        print(baslik)
        print("=" * 45)
    @staticmethod
    def bekle():
        input("\nDevam etmek için Enter tuşuna basınız...")
    def menu_goster(self):
        self.baslik_yaz("ELEKTRİKLİ ARAÇ FİLO YÖNETİM SİSTEMİ")
        print("1. Araç ekle")
        print("2. Araçları listele")
        print("3. Araç ara")
        print("4. Araç sil")
        print("5. Şarj güncelle")
        print("6. Menzil hesapla")
        print("7. Düşük şarjlı araçlar")
        print("8. Tam şarjlı araçlar")
        print("9. Markaya göre filtrele")
        print("10. Türe göre filtrele")
        print("11. Yıla göre filtrele")
        print("12. En uzun menzilli araç")
        print("13. En düşük şarjlı araç")
        print("14. Mesafeye uygun araçlar")
        print("15. Filo raporu")
        print("16. Araç türü istatistikleri")
        print("17. Şarj durumları")
        print("18. Örnek araçları yükle")
        print("19. Demo çalıştır")
        print("20. Araçları dosyaya kaydet")
        print("21. Dosya bilgilerini göster")
        print("22. Yedek oluştur")
        print("23. Yedekten yükle")
        print("0. Çıkış")
        print("=" * 45)
    def arac_bilgisi_yazdir(self, arac):
        print("-" * 35)
        print(arac.bilgileri_goster())
        print("Araç türü:", arac.arac_tipi_getir())
        print("Kalan menzil:", round(arac.menzil_hesapla(), 2), "km")
        durum = self.servis.sarj_durumu(arac.sarj_yuzdesi)
        print("Şarj durumu:", durum)
        print("-" * 35)
    def liste_yazdir(self, araclar):
        if len(araclar) == 0:
            print("Araç bulunamadı.")
            return
        for arac in araclar:
            self.arac_bilgisi_yazdir(arac)
        print("Toplam bulunan araç:", len(araclar))
    def arac_ekle(self):
        self.baslik_yaz("YENİ ARAÇ EKLEME")
        print("1. Elektrikli Otomobil")
        print("2. Elektrikli Minibüs")
        print("3. Elektrikli Kamyonet")
        tur = input("Araç türünü seçiniz: ").strip()
        if tur not in ["1", "2", "3"]:
            print("Geçersiz araç türü.")
            return
        plaka = input("Plaka: ").strip().upper()
        if self.servis.arac_var_mi(plaka):
            print("Bu plaka zaten kayıtlı.")
            return
        marka = input("Marka: ")
        model = input("Model: ")
        yil = int(input("Üretim yılı: "))
        batarya = float(input("Batarya kapasitesi (kWh): "))
        sarj = float(input("Şarj yüzdesi: "))
        if tur == "1":
            arac = ElektrikliOtomobil(
                plaka, marka, model, yil, batarya, sarj
            )
        elif tur == "2":
            arac = ElektrikliMinibus(
                plaka, marka, model, yil, batarya, sarj
            )
        else:
            arac = ElektrikliKamyonet(
                plaka, marka, model, yil, batarya, sarj
            )
        self.servis.arac_ekle(arac)
        print("Araç başarıyla filoya eklendi.")
        self.arac_bilgisi_yazdir(arac)
    def araclari_listele(self):
        self.baslik_yaz("FİLODAKİ ARAÇLAR")
        araclar = self.servis.araclari_listele()
        self.liste_yazdir(araclar)
    def arac_ara(self):
        self.baslik_yaz("ARAÇ ARAMA")
        plaka = input("Aranacak plaka: ").strip()
        arac = self.servis.arac_bul(plaka)
        if arac is None:
            print("Araç bulunamadı.")
        else:
            self.arac_bilgisi_yazdir(arac)
    def arac_sil(self):
        self.baslik_yaz("ARAÇ SİLME")
        plaka = input("Silinecek plaka: ").strip()
        arac = self.servis.arac_bul(plaka)
        if arac is None:
            print("Araç bulunamadı.")
            return
        self.arac_bilgisi_yazdir(arac)
        onay = input("Silmek istediğinizden emin misiniz? (E/H): ")
        if onay.strip().upper() == "E":
            self.servis.arac_sil(plaka)
            print("Araç başarıyla silindi.")
        else:
            print("Silme işlemi iptal edildi.")
    def sarj_guncelle(self):
        self.baslik_yaz("ŞARJ GÜNCELLEME")
        plaka = input("Araç plakası: ").strip()
        arac = self.servis.arac_bul(plaka)
        if arac is None:
            print("Araç bulunamadı.")
            return
        print("Mevcut şarj:", arac.sarj_yuzdesi, "%")
        yeni_sarj = float(input("Yeni şarj yüzdesi: "))
        self.servis.sarj_guncelle(plaka, yeni_sarj)
        print("Şarj başarıyla güncellendi.")
        print("Yeni şarj:", arac.sarj_yuzdesi, "%")
        print("Yeni menzil:", self.servis.menzil_bilgisi(plaka), "km")
    def menzil_hesapla(self):
        self.baslik_yaz("MENZİL HESAPLAMA")
        plaka = input("Araç plakası: ").strip()
        menzil = self.servis.menzil_bilgisi(plaka)
        if menzil is None:
            print("Araç bulunamadı.")
        else:
            print("Aracın kalan menzili:", menzil, "km")
    def dusuk_sarjli_araclar(self):
        self.baslik_yaz("DÜŞÜK ŞARJLI ARAÇLAR")
        sinir = float(input("Şarj sınırını giriniz: "))
        if not 0 <= sinir <= 100:
            print("Şarj sınırı 0 ile 100 arasında olmalıdır.")
            return
        araclar = self.servis.dusuk_sarjli_araclar(sinir)
        self.liste_yazdir(araclar)
    def tam_sarjli_araclar(self):
        self.baslik_yaz("TAM ŞARJLI ARAÇLAR")
        araclar = self.servis.tam_sarjli_araclar()
        self.liste_yazdir(araclar)
    def markaya_gore_filtrele(self):
        self.baslik_yaz("MARKAYA GÖRE FİLTRELEME")
        marka = input("Araç markası: ").strip()
        araclar = self.servis.markaya_gore_ara(marka)
        self.liste_yazdir(araclar)
    def ture_gore_filtrele(self):
        self.baslik_yaz("TÜRE GÖRE FİLTRELEME")
        print("1. Elektrikli Otomobil")
        print("2. Elektrikli Minibüs")
        print("3. Elektrikli Kamyonet")
        secim = input("Araç türü: ").strip()
        if secim == "1":
            tur = "Elektrikli Otomobil"
        elif secim == "2":
            tur = "Elektrikli Minibüs"
        elif secim == "3":
            tur = "Elektrikli Kamyonet"
        else:
            print("Geçersiz seçim.")
            return
        araclar = self.servis.ture_gore_ara(tur)
        self.liste_yazdir(araclar)
    def yila_gore_filtrele(self):
        self.baslik_yaz("YILA GÖRE FİLTRELEME")
        yil = int(input("Üretim yılı: "))
        araclar = self.servis.yila_gore_ara(yil)
        self.liste_yazdir(araclar)
    def en_uzun_menzilli_arac(self):
        self.baslik_yaz("EN UZUN MENZİLLİ ARAÇ")
        arac = self.servis.en_uzun_menzilli_arac()
        if arac is None:
            print("Filoda araç bulunmuyor.")
        else:
            self.arac_bilgisi_yazdir(arac)
    def en_dusuk_sarjli_arac(self):
        self.baslik_yaz("EN DÜŞÜK ŞARJLI ARAÇ")
        arac = self.servis.en_dusuk_sarjli_arac()
        if arac is None:
            print("Filoda araç bulunmuyor.")
        else:
            self.arac_bilgisi_yazdir(arac)
    def mesafeye_uygun_araclar(self):
        self.baslik_yaz("MESAFEYE UYGUN ARAÇLAR")
        mesafe = float(input("Gidilecek mesafe (km): "))
        araclar = self.servis.uygun_araclari_bul(mesafe)
        self.liste_yazdir(araclar)
    def filo_raporu(self):
        self.baslik_yaz("GENEL FİLO RAPORU")
        rapor = self.servis.filo_raporu()
        print("Toplam araç:", rapor["Toplam araç"])
        print("Ortalama şarj:", rapor["Ortalama şarj"], "%")
        print("Toplam menzil:", rapor["Toplam menzil"], "km")
        print("Toplam batarya:", rapor["Toplam batarya"], "kWh")
        print("Düşük şarjlı araç:", rapor["Düşük şarjlı araç"])
        print("Tam şarjlı araç:", rapor["Tam şarjlı araç"])
    def arac_turu_istatistikleri(self):
        self.baslik_yaz("ARAÇ TÜRÜ İSTATİSTİKLERİ")
        sayilar = self.servis.arac_turu_sayilari()
        if len(sayilar) == 0:
            print("Filoda araç bulunmuyor.")
            return
        toplam = self.servis.toplam_arac_sayisi()
        for tur, sayi in sayilar.items():
            oran = round(sayi / toplam * 100, 2)
            print(tur, ":", sayi, "adet -", oran, "%")
    def sarj_durumlari(self):
        self.baslik_yaz("ARAÇLARIN ŞARJ DURUMLARI")
        araclar = self.servis.araclari_listele()
        if len(araclar) == 0:
            print("Filoda araç bulunmuyor.")
            return
        for arac in araclar:
            durum = self.servis.sarj_durumu(arac.sarj_yuzdesi)
            print(arac.plaka, "-", arac.sarj_yuzdesi, "%", "-", durum)
    def ornek_araclari_yukle(self):
        self.baslik_yaz("ÖRNEK ARAÇLARI YÜKLEME")
        araclar = ornek_araclari_olustur()
        eklenen = 0
        atlanan = 0
        for arac in araclar:
            if self.servis.arac_var_mi(arac.plaka):
                print(arac.plaka, "zaten kayıtlı.")
                atlanan += 1
            else:
                self.servis.arac_ekle(arac)
                print(arac.plaka, "eklendi.")
                eklenen += 1
        print("Eklenen araç sayısı:", eklenen)
        print("Atlanan araç sayısı:", atlanan)
        def kayitlari_yukle(self):
            try:
                sayi = self.dosya_yoneticisi.filoyu_yukle(self.servis)
                print(sayi, "araç dosyadan yüklendi.")
            except (OSError, ValueError, KeyError, TypeError) as hata:
                self.kayit_guvenli = False
                print("Dosya yükleme hatası:", hata)
                print("Mevcut dosyanın üzerine yazılmayacak.")
    def kayitlari_kaydet(self):
        if not self.kayit_guvenli:
            print("Dosya güvenliği nedeniyle kayıt yapılamadı.")
            return False
        try:
            sayi = self.dosya_yoneticisi.filoyu_kaydet(self.servis)
            print(sayi, "araç dosyaya kaydedildi.")
            return True
        except (OSError, ValueError, TypeError) as hata:
            print("Dosya kayıt hatası:", hata)
            return False
    def dosya_bilgilerini_goster(self):
        self.baslik_yaz("DOSYA BİLGİLERİ")
        try:
            bilgiler = self.dosya_yoneticisi.dosya_bilgileri()
            for anahtar, deger in bilgiler.items():
                print(anahtar, ":", deger)
        except (OSError, ValueError, KeyError, TypeError) as hata:
            print("Dosya okuma hatası:", hata)
    def yedek_olustur(self):
        self.baslik_yaz("YEDEK OLUŞTURMA")
        if not self.kayitlari_kaydet():
            return
        try:
            sonuc = self.dosya_yoneticisi.yedek_olustur()
            if sonuc:
                print("Yedek başarıyla oluşturuldu.")
            else:
                print("Kayıt dosyası bulunamadı.")
        except (OSError, ValueError, KeyError, TypeError) as hata:
            print("Yedekleme hatası:", hata)
    def yedekten_yukle(self):
        self.baslik_yaz("YEDEKTEN YÜKLEME")
        onay = input("Mevcut kayıtlar değiştirilsin mi? (E/H): ")
        if onay.strip().upper() != "E":
            print("İşlem iptal edildi.")
            return
        try:
            yedek = AracDosyaYoneticisi("araclar_yedek.json")
            if not yedek.dosya_var_mi():
                print("Yedek dosya bulunamadı.")
                return
            yeni_servis = AracServisi()
            sayi = yedek.filoyu_yukle(yeni_servis)
            self.dosya_yoneticisi.filoyu_kaydet(yeni_servis)
            self.servis = yeni_servis
            self.kayit_guvenli = True
            print(sayi, "araç yedekten geri yüklendi.")
        except (OSError, ValueError, KeyError, TypeError) as hata:
            print("Yedek yükleme hatası:", hata)
    def cikis_yap(self):
        onay = input("Çıkmak istediğinizden emin misiniz? (E/H): ")
        if onay.strip().upper() == "E":
            self.calisiyor = False
            print("Program kapatılıyor.")
            print("İyi günler.")
        else:
            print("Çıkış işlemi iptal edildi.")
    def secimi_isle(self, secim):
        if secim == "1":
            self.arac_ekle()
        elif secim == "2":
            self.araclari_listele()
        elif secim == "3":
            self.arac_ara()
        elif secim == "4":
            self.arac_sil()
        elif secim == "5":
            self.sarj_guncelle()
        elif secim == "6":
            self.menzil_hesapla()
        elif secim == "7":
            self.dusuk_sarjli_araclar()
        elif secim == "8":
            self.tam_sarjli_araclar()
        elif secim == "9":
            self.markaya_gore_filtrele()
        elif secim == "10":
            self.ture_gore_filtrele()
        elif secim == "11":
            self.yila_gore_filtrele()
        elif secim == "12":
            self.en_uzun_menzilli_arac()
        elif secim == "13":
            self.en_dusuk_sarjli_arac()
        elif secim == "14":
            self.mesafeye_uygun_araclar()
        elif secim == "15":
            self.filo_raporu()
        elif secim == "16":
            self.arac_turu_istatistikleri()
        elif secim == "17":
            self.sarj_durumlari()
        elif secim == "18":
            self.ornek_araclari_yukle()
        elif secim == "19":
            demo_calistir()
        elif secim == "20":
            self.kayitlari_kaydet()
        elif secim == "21":
            self.dosya_bilgilerini_goster()
        elif secim == "22":
            self.yedek_olustur()
        elif secim == "23":
            self.yedekten_yukle()
        elif secim == "0":
            self.cikis_yap()
        else:
            print("Geçersiz seçim. Tekrar deneyiniz.")
    def baslat(self):
        while self.calisiyor:
            self.menu_goster()
            try:
                secim = input("Seçiminiz: ").strip()
                self.secimi_isle(secim)
                if secim in ["1", "4", "5", "18"]:
                    self.kayitlari_kaydet()
            except ValueError as hata:
                print("Değer hatası:", hata)
            except TypeError as hata:
                print("Tür hatası:", hata)
            except (KeyboardInterrupt, EOFError):
                print("\nProgram kapatılıyor.")
                self.calisiyor = False
            if self.calisiyor:
                try:
                    self.bekle()
                except (KeyboardInterrupt, EOFError):
                    print("\nProgram kapatılıyor.")
                    self.calisiyor = False
        self.kayitlari_kaydet()
if __name__ == "__main__":
    uygulama = FiloUygulamasi()
    uygulama.baslat()

