
from abc import ABC, abstractmethod
class Arac(ABC):
    def __init__(self, plaka, marka, model, yil,
                 batarya_kapasitesi, sarj_yuzdesi=100):
        self.plaka = plaka
        self.marka = marka
        self.model = model
        self.yil = yil
        self.batarya_kapasitesi = batarya_kapasitesi
        self.sarj_yuzdesi = sarj_yuzdesi
    @property
    def plaka(self):
        return self.__plaka
    @plaka.setter
    def plaka(self, deger):
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Plaka boş olamaz.")
        self.__plaka = deger.strip().upper()
    @property
    def marka(self):
        return self.__marka
    @marka.setter
    def marka(self, deger):
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Marka boş olamaz.")
        self.__marka = deger.strip()
    @property
    def model(self):
        return self.__model
    @model.setter
    def model(self, deger):
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Model boş olamaz.")
        self.__model = deger.strip()
    @property
    def yil(self):
        return self.__yil
    @yil.setter
    def yil(self, deger):
        if not isinstance(deger, int) or deger < 1886:
            raise ValueError("Geçersiz üretim yılı.")
        self.__yil = deger
    @property
    def batarya_kapasitesi(self):
        return self.__batarya_kapasitesi
    @batarya_kapasitesi.setter
    def batarya_kapasitesi(self, deger):
        if not isinstance(deger, (int, float)) or deger <= 0:
            raise ValueError("Batarya kapasitesi pozitif olmalıdır.")
        self.__batarya_kapasitesi = deger
    @property
    def sarj_yuzdesi(self):
        return self.__sarj_yuzdesi
    @sarj_yuzdesi.setter
    def sarj_yuzdesi(self, deger):
        if not isinstance(deger, (int, float)) or not 0 <= deger <= 100:
            raise ValueError("Şarj oranı 0-100 arasında olmalıdır.")
        self.__sarj_yuzdesi = deger
    @abstractmethod
    def menzil_hesapla(self):
        pass
    @abstractmethod
    def arac_tipi_getir(self):
        pass
    def bilgileri_goster(self):
        return (
            f"Plaka: {self.plaka}\n"
            f"Marka: {self.marka}\n"
            f"Model: {self.model}\n"
            f"Yıl: {self.yil}\n"
            f"Batarya: {self.batarya_kapasitesi} kWh\n"
            f"Şarj: %{self.sarj_yuzdesi}"
        )

