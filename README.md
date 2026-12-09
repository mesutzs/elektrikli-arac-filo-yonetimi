# elektrikli-arac-filo-yonetimi
NYP Elektrikli Araç Filo Yönetim Sistemi


# Elektrikli Araç Filo Yönetim Sistemi

## Projenin Amacı

Bu proje, elektrikli araçların bir filo içerisinde yönetilmesini sağlamak amacıyla Python programlama dili kullanılarak geliştirilmiştir.

Proje kapsamında araç ekleme, araç silme, araç arama, şarj güncelleme, menzil hesaplama, filtreleme ve filo raporlama işlemleri gerçekleştirilmektedir.

Proje, Nesne Yönelimli Programlama dersi kapsamında geliştirilmiştir.

## Kullanılan Teknolojiler

- Python 3.13.5
- GitHub
- JSON
- unittest
- abc
- os
- tempfile

## Araç Türleri

Sistem içerisinde üç farklı elektrikli araç türü bulunmaktadır.

- Elektrikli Otomobil
- Elektrikli Minibüs
- Elektrikli Kamyonet

Her araç türünün enerji tüketimi farklıdır. Araçların kalan menzilleri batarya kapasitelerine, şarj yüzdelerine ve enerji tüketimlerine göre hesaplanmaktadır.

## Projenin Özellikleri

- Filoya yeni araç ekleme
- Araçları listeleme
- Plakaya göre araç arama
- Araç silme
- Şarj yüzdesini güncelleme
- Kalan menzili hesaplama
- Düşük şarjlı araçları listeleme
- Tam şarjlı araçları listeleme
- Markaya göre filtreleme
- Araç türüne göre filtreleme
- Üretim yılına göre filtreleme
- En uzun menzilli aracı bulma
- En düşük şarjlı aracı bulma
- Belirli mesafeye uygun araçları bulma
- Filo istatistiklerini hesaplama
- Genel filo raporu oluşturma
- Araçları JSON dosyasına kaydetme
- Kayıtlı araçları otomatik yükleme
- Yedek dosya oluşturma
- Yedekten araç bilgilerini geri yükleme
- Hatalı veri girişlerini kontrol etme
- Örnek araçları yükleme
- Demo senaryolarını çalıştırma

## Nesne Yönelimli Programlama Kavramları

### Soyutlama (Abstraction)

Arac sınıfı ABC sınıfından türetilmiştir.

menzil_hesapla ve arac_tipi_getir metotları abstractmethod kullanılarak tanımlanmıştır.

Alt sınıfların bu metotları kendi özelliklerine göre gerçekleştirmesi gerekmektedir.

### Kalıtım (Inheritance)

ElektrikliOtomobil, ElektrikliMinibus ve ElektrikliKamyonet sınıfları Arac sınıfından türetilmiştir.

Ortak araç özellikleri temel sınıfta bulunmaktadır.

### Kapsülleme (Encapsulation)

Araç özellikleri private değişkenler kullanılarak saklanmaktadır.

Property ve setter metotları sayesinde araç bilgilerinin kontrollü şekilde değiştirilmesi sağlanmaktadır.

### Çok Biçimlilik (Polymorphism)

Farklı araç türleri menzil_hesapla metodunu kendi enerji tüketim değerlerine göre gerçekleştirmektedir.

Ayrıca arac_tipi_getir metodu her araç türü için farklı sonuç döndürmektedir.

### Instance Method

Nesnelere ait bilgileri kullanmak ve araç işlemlerini gerçekleştirmek için instance metotlar kullanılmıştır.

### Static Method

Nesneye ait verilere ihtiyaç duyulmayan işlemlerde staticmethod kullanılmıştır.

Şarj durumunun belirlenmesi ve araç bilgilerinin sözlüğe dönüştürülmesi bu kullanıma örnektir.

### Class Method

AracDosyaYoneticisi sınıfında varsayılan dosya adının değiştirilmesi için classmethod kullanılmıştır.

### Hata Yönetimi

Geçersiz kullanıcı girişlerini ve hatalı işlemleri kontrol etmek amacıyla try, except ve raise yapıları kullanılmıştır.

## Proje Dosyaları

### vehicle/base.py

Temel Arac sınıfını içerir.

Araçların ortak özellikleri, property ve setter metotları ile soyut metotlar bu dosyada bulunmaktadır.

### vehicle/implementations.py

Elektrikli otomobil, elektrikli minibüs ve elektrikli kamyonet sınıflarını içerir.

Araç türlerine göre menzil hesaplamaları yapılmaktadır.

### vehicle/repository.py

Araçların bellekte saklanmasını ve kayıt işlemlerinin gerçekleştirilmesini sağlar.

Araç ekleme, silme, arama ve güncelleme işlemlerini içerir.

### vehicle/service.py

Filo yönetimine ait iş kurallarını ve hesaplamaları içerir.

Araç filtreleme, menzil hesaplama, şarj kontrolü ve raporlama işlemleri bu dosyada gerçekleştirilmektedir.

### vehicle/demo.py

Projenin özelliklerini göstermek amacıyla örnek kullanım senaryolarını içerir.

### vehicle/storage.py

Araç bilgilerinin JSON dosyasına kaydedilmesini ve dosyadan yüklenmesini sağlar.

Yedekleme ve yedekten geri yükleme işlemlerini içerir.

### vehicle/__init__.py

Araç yönetimi paketindeki sınıflara erişimi kolaylaştırır.

### tests/test_vehicle.py

Araç sınıfları, repository ve service katmanları için birim testlerini içerir.

### tests/test_storage.py

Dosya kayıt, dosya yükleme ve yedekleme işlemlerinin birim testlerini içerir.

### main.py

Programın ana giriş noktasıdır.

Kullanıcının terminal üzerinden filo yönetimi işlemlerini gerçekleştirmesini sağlar.

## Projenin Çalıştırılması

Projenin çalışması için Python 3 kurulu olmalıdır.

Ekstra bir Python kütüphanesinin yüklenmesine gerek yoktur.

Ana proje klasöründe terminal açılarak aşağıdaki komut çalıştırılır:

    python main.py

## Demo Çalıştırma

Örnek kullanım senaryolarını çalıştırmak için:

    python -m vehicle.demo

## Testlerin Çalıştırılması

Bütün birim testlerini çalıştırmak için:

    python -m unittest discover -s tests -v

## Menzil Hesaplama

Araçların kalan menzili aşağıdaki formüle göre hesaplanmaktadır:

Menzil = (Batarya Kapasitesi / Enerji Tüketimi) x 100 x (Şarj Yüzdesi / 100)

Enerji tüketim değerleri:

| Araç Türü | Tüketim |
|---|---|
| Elektrikli Otomobil | 16 kWh/100 km |
| Elektrikli Minibüs | 24 kWh/100 km |
| Elektrikli Kamyonet | 30 kWh/100 km |

Bu değerler proje kapsamında örnek hesaplamalar için belirlenmiştir.

## Veri Saklama

Araç bilgileri araclar.json dosyasında saklanmaktadır.

Program tekrar açıldığında kayıtlı araçlar otomatik olarak yüklenmektedir.

Yedekleme işlemi sonucunda araclar_yedek.json dosyası oluşturulmaktadır.

## Geliştirici Bilgileri

- Ad Soyad: Mesut Zilan Saçan
- Öğrenci Numarası: 256010050
- Üniversite: Hitit Üniversitesi
- Bölüm: Bilgisayar Mühendisliği
- Ders: Nesne Yönelimli Programlama
- Proje: Elektrikli Araç Filo Yönetim Sistemi
- Modül: Araç Yönetimi (Vehicle)
- Eğitim Yılı: 2026-2027


## Ekip Bilgileri

- Ekip adı: Zirve
- Ekip numarası: 32
- Ekip üyesi: Mesut Zilan Saçan
- Öğrenci numarası: 256010050
- Sorumlu olunan modül: Araç Yönetimi (vehicle)
- Ekip yapısı: Tek kişilik ekip

## Görev Dağılımı ve Kod Sorumluluğu

### Mesut Zilan Saçan - Araç Yönetimi Modülü

Sorumlu olunan dosyalar ve sınıflar:

- vehicle/base.py
  - Arac sınıfı
- vehicle/implementations.py
  - ElektrikliOtomobil sınıfı
  - ElektrikliMinibus sınıfı
  - ElektrikliKamyonet sınıfı
- vehicle/repository.py
  - AracRepository sınıfı
- vehicle/service.py
  - AracServisi sınıfı
- vehicle/storage.py(Yapay zekadan yardım alındı)
  - AracDosyaYoneticisi sınıfı
- vehicle/demo.py
  - Örnek araçların oluşturulması
  - Demo senaryoları
- vehicle/__init__.py
  - Paket içerisindeki sınıfların dışa aktarılması
- tests/test_vehicle.py(Yapay zekadan yardım alındı)
  - AracTestleri
  - RepositoryTestleri
  - ServisTestleri
  - BosFiloTestleri
- tests/test_storage.py(Yapay zekadan yardım alındı)
  - DosyaTestleri
  - SinifMetoduTestleri
- main.py
  - FiloUygulamasi sınıfı
  - Kullanıcı menüsü
  - Araç yönetimi işlemleri
  - Otomatik dosya kayıt işlemleri
  - Yedekleme işlemleri

## Modül Kapsamı

Proje tek kişilik ekip kapsamında Araç Yönetimi
modülü üzerinden geliştirilmiştir.

Araç sınıfları, repository, service, dosya yönetimi
ve ana program birlikte çalışmaktadır.

Şarj, sefer ve bakım yönetimi modülleri bu çalışmanın
uygulama kapsamına dahil değildir.

## Kurulum ve Çalıştırma Adımları

1. Bilgisayara Python 3 kurulur.
2. GitHub üzerinden proje dosyaları indirilir.
3. Projenin ana klasörü açılır.
4. Ana klasörde terminal açılır.
5. python main.py komutu çalıştırılır.
6. Menüdeki seçenekler kullanılarak işlemler yapılır.

Demo senaryosunu çalıştırmak için ana programdaki
19 numaralı seçenek kullanılabilir.

Bütün testleri çalıştırmak için:

    python -m unittest discover -s tests -v

Proje Python'un standart kütüphanelerini kullanmaktadır.
Ekstra paket kurulumu gerekmemektedir.

## Yapay Zeka Kullanımı

Projenin geliştirilmesi sırasında ChatGPT aracından sınıf tasarımı, metotların açıklanması,
test senaryolarının hazırlanması, JSON dosya işlemleri ve README dosyasının
düzenlenmesi konularında yardım alınmıştır.


## Sonuç

Bu projede nesne yönelimli programlama kavramları kullanılarak elektrikli araçların yönetilebildiği bir filo yönetim sistemi geliştirilmiştir.

Proje kapsamında sınıflar, kalıtım, soyutlama, kapsülleme, çok biçimlilik, dosya işlemleri, hata yönetimi ve birim testleri kullanılmıştır.
