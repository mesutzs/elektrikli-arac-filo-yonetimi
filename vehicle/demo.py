
from .implementations import ElektrikliOtomobil
from .implementations import ElektrikliMinibus
from .implementations import ElektrikliKamyonet
from .service import AracServisi
def baslik_yaz(baslik):
    print("-" * 50)
    print(baslik)
    print("-" * 50)
def araclari_yazdir(araclar):
    if len(araclar) == 0:
        print("Araç bulunamadı.")
        return
    for arac in araclar:
        print(arac.bilgileri_goster())
        print("Araç türü:", arac.arac_tipi_getir())
        print("Kalan menzil:", round(arac.menzil_hesapla(), 2), "km")
        print("-" * 30)
def ornek_araclari_olustur():
    araclar = []
    arac1 = ElektrikliOtomobil(
        "34 ABC 123", "Tesla", "Model 3", 2024, 75, 85
    )
    arac2 = ElektrikliOtomobil(
        "19 DEF 456", "Togg", "T10X", 2025, 88, 100
    )
    arac3 = ElektrikliMinibus(
        "06 GHI 789", "Mercedes", "eSprinter", 2023, 90, 15
    )
    arac4 = ElektrikliKamyonet(
        "35 JKL 321", "Ford", "E-Transit", 2024, 68, 45
    )
    arac5 = ElektrikliOtomobil(
        "34 MNO 654", "Renault", "Megane", 2023, 60, 10
    )
    arac6 = ElektrikliMinibus(
        "16 PRS 987", "Ford", "E-Transit", 2025, 89, 70
    )
    araclar.append(arac1)
    araclar.append(arac2)
    araclar.append(arac3)
    araclar.append(arac4)
    araclar.append(arac5)
    araclar.append(arac6)
    return araclar
def arac_ekleme_ornegi(servis):
    baslik_yaz("ARAÇ EKLEME İŞLEMLERİ")
    araclar = ornek_araclari_olustur()
    for arac in araclar:
        servis.arac_ekle(arac)
        print(arac.plaka, "filoya eklendi.")
    print("Toplam araç sayısı:", servis.toplam_arac_sayisi())
def listeleme_ornegi(servis):
    baslik_yaz("FİLODAKİ BÜTÜN ARAÇLAR")
    araclar = servis.araclari_listele()
    araclari_yazdir(araclar)
def arac_arama_ornegi(servis):
    baslik_yaz("PLAKAYA GÖRE ARAÇ ARAMA")
    plaka = "34 ABC 123"
    arac = servis.arac_bul(plaka)
    if arac is not None:
        print("Araç bulundu.")
        print(arac.bilgileri_goster())
    else:
        print("Araç bulunamadı.")
def arac_kontrol_ornegi(servis):
    baslik_yaz("ARAÇ KAYIT KONTROLÜ")
    plakalar = ["34 ABC 123", "19 DEF 456", "99 XYZ 999"]
    for plaka in plakalar:
        if servis.arac_var_mi(plaka):
            print(plaka, "sistemde kayıtlı.")
        else:
            print(plaka, "sistemde kayıtlı değil.")
def sarj_guncelleme_ornegi(servis):
    baslik_yaz("ŞARJ GÜNCELLEME")
    plaka = "06 GHI 789"
    arac = servis.arac_bul(plaka)
    if arac is not None:
        print("Eski şarj oranı:", arac.sarj_yuzdesi)
        servis.sarj_guncelle(plaka, 65)
        print("Yeni şarj oranı:", arac.sarj_yuzdesi)
    else:
        print("Araç bulunamadı.")
def menzil_hesaplama_ornegi(servis):
    baslik_yaz("ARAÇ MENZİL HESAPLAMALARI")
    for arac in servis.araclari_listele():
        menzil = servis.menzil_bilgisi(arac.plaka)
        print(arac.plaka, "-", menzil, "km")
def dusuk_sarj_ornegi(servis):
    baslik_yaz("DÜŞÜK ŞARJLI ARAÇLAR")
    araclar = servis.dusuk_sarjli_araclar(20)
    print("Düşük şarjlı araç sayısı:", len(araclar))
    araclari_yazdir(araclar)
def tam_sarj_ornegi(servis):
    baslik_yaz("TAM ŞARJLI ARAÇLAR")
    araclar = servis.tam_sarjli_araclar()
    araclari_yazdir(araclar)
def marka_filtreleme_ornegi(servis):
    baslik_yaz("MARKAYA GÖRE FİLTRELEME")
    marka = "Ford"
    araclar = servis.markaya_gore_ara(marka)
    print("Aranan marka:", marka)
    araclari_yazdir(araclar)
def tur_filtreleme_ornegi(servis):
    baslik_yaz("TÜRE GÖRE FİLTRELEME")
    tur = "Elektrikli Otomobil"
    araclar = servis.ture_gore_ara(tur)
    print("Aranan araç türü:", tur)
    araclari_yazdir(araclar)
def yil_filtreleme_ornegi(servis):
    baslik_yaz("ÜRETİM YILINA GÖRE FİLTRELEME")
    yil = 2024
    araclar = servis.yila_gore_ara(yil)
    print("Aranan üretim yılı:", yil)
    araclari_yazdir(araclar)
def en_uzun_menzil_ornegi(servis):
    baslik_yaz("EN UZUN MENZİLLİ ARAÇ")
    arac = servis.en_uzun_menzilli_arac()
    if arac is not None:
        print(arac.bilgileri_goster())
        print("Menzil:", round(arac.menzil_hesapla(), 2), "km")
    else:
        print("Filoda araç bulunmuyor.")
def en_dusuk_sarj_ornegi(servis):
    baslik_yaz("EN DÜŞÜK ŞARJLI ARAÇ")
    arac = servis.en_dusuk_sarjli_arac()
    if arac is not None:
        print(arac.bilgileri_goster())
    else:
        print("Filoda araç bulunmuyor.")
def mesafeye_uygun_arac_ornegi(servis):
    baslik_yaz("MESAFEYE UYGUN ARAÇLAR")
    mesafe = 250
    araclar = servis.uygun_araclari_bul(mesafe)
    print("Gidilecek mesafe:", mesafe, "km")
    print("Uygun araç sayısı:", len(araclar))
    araclari_yazdir(araclar)
def sarj_durumlari_ornegi(servis):
    baslik_yaz("ARAÇLARIN ŞARJ DURUMLARI")
    for arac in servis.araclari_listele():
        durum = AracServisi.sarj_durumu(arac.sarj_yuzdesi)
        print(arac.plaka, "-", arac.sarj_yuzdesi, "%", "-", durum)
def arac_turu_sayilari_ornegi(servis):
    baslik_yaz("ARAÇ TÜRÜ İSTATİSTİKLERİ")
    sayilar = servis.arac_turu_sayilari()
    for tur, sayi in sayilar.items():
        print(tur, ":", sayi)
def filo_raporu_ornegi(servis):
    baslik_yaz("GENEL FİLO RAPORU")
    rapor = servis.filo_raporu()
    for anahtar, deger in rapor.items():
        print(anahtar, ":", deger)
def tekrar_kayit_ornegi(servis):
    baslik_yaz("TEKRAR KAYIT KONTROLÜ")
    arac = ElektrikliOtomobil(
        "34 ABC 123", "Tesla", "Model 3", 2024, 75, 80
    )
    try:
        servis.arac_ekle(arac)
    except ValueError as hata:
        print("Hata:", hata)
def hatali_sarj_ornegi(servis):
    baslik_yaz("HATALI ŞARJ DEĞERİ KONTROLÜ")
    try:
        servis.sarj_guncelle("34 ABC 123", 150)
    except ValueError as hata:
        print("Hata:", hata)
def hatali_arac_ornegi(servis):
    baslik_yaz("HATALI ARAÇ NESNESİ KONTROLÜ")
    try:
        servis.arac_ekle("Geçersiz araç")
    except TypeError as hata:
        print("Hata:", hata)
def hatali_mesafe_ornegi(servis):
    baslik_yaz("HATALI MESAFE KONTROLÜ")
    try:
        servis.uygun_araclari_bul(-100)
    except ValueError as hata:
        print("Hata:", hata)
def arac_silme_ornegi(servis):
    baslik_yaz("ARAÇ SİLME İŞLEMİ")
    plaka = "35 JKL 321"
    print("Silme öncesi araç sayısı:", servis.toplam_arac_sayisi())
    if servis.arac_sil(plaka):
        print(plaka, "başarıyla silindi.")
    else:
        print("Araç bulunamadı.")
    print("Silme sonrası araç sayısı:", servis.toplam_arac_sayisi())
def demo_calistir():
    servis = AracServisi()
    baslik_yaz("ELEKTRİKLİ ARAÇ FİLO YÖNETİM SİSTEMİ")
    arac_ekleme_ornegi(servis)
    listeleme_ornegi(servis)
    arac_arama_ornegi(servis)
    arac_kontrol_ornegi(servis)
    sarj_guncelleme_ornegi(servis)
    menzil_hesaplama_ornegi(servis)
    dusuk_sarj_ornegi(servis)
    tam_sarj_ornegi(servis)
    marka_filtreleme_ornegi(servis)
    tur_filtreleme_ornegi(servis)
    yil_filtreleme_ornegi(servis)
    en_uzun_menzil_ornegi(servis)
    en_dusuk_sarj_ornegi(servis)
    mesafeye_uygun_arac_ornegi(servis)
    sarj_durumlari_ornegi(servis)
    arac_turu_sayilari_ornegi(servis)
    filo_raporu_ornegi(servis)
    tekrar_kayit_ornegi(servis)
    hatali_sarj_ornegi(servis)
    hatali_arac_ornegi(servis)
    hatali_mesafe_ornegi(servis)
    arac_silme_ornegi(servis)
    filo_raporu_ornegi(servis)
    baslik_yaz("DEMO TAMAMLANDI")
if __name__ == "__main__":
    demo_calistir()

