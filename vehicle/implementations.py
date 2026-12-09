
from .base import Arac
class ElektrikliOtomobil(Arac):
    def __init__(self, plaka, marka, model, yil,
                 batarya_kapasitesi, sarj_yuzdesi=100):
        super().__init__(
            plaka, marka, model, yil,
            batarya_kapasitesi, sarj_yuzdesi
        )
        self.tuketim = 16
    def menzil_hesapla(self):
        return (
            self.batarya_kapasitesi * 100 / self.tuketim
            * self.sarj_yuzdesi / 100
        )
    def arac_tipi_getir(self):
        return "Elektrikli Otomobil"
class ElektrikliMinibus(Arac):
    def __init__(self, plaka, marka, model, yil,
                 batarya_kapasitesi, sarj_yuzdesi=100):
        super().__init__(
            plaka, marka, model, yil,
            batarya_kapasitesi, sarj_yuzdesi
        )
        self.tuketim = 24
    def menzil_hesapla(self):
        return (
            self.batarya_kapasitesi * 100 / self.tuketim
            * self.sarj_yuzdesi / 100
        )
    def arac_tipi_getir(self):
        return "Elektrikli Minibüs"
class ElektrikliKamyonet(Arac):
    def __init__(self, plaka, marka, model, yil,
                 batarya_kapasitesi, sarj_yuzdesi=100):
        super().__init__(
            plaka, marka, model, yil,
            batarya_kapasitesi, sarj_yuzdesi
        )
        self.tuketim = 30
    def menzil_hesapla(self):
        return (
            self.batarya_kapasitesi * 100 / self.tuketim
            * self.sarj_yuzdesi / 100
        )
    def arac_tipi_getir(self):
        return "Elektrikli Kamyonet"

