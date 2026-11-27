# Sağlıklı Yaşam Kompleksi - Randevu Takip Sistemi

Bu proje, bir sağlıklı yaşam kompleksi için geliştirilmiş terminal tabanlı bir randevu ve gelir takip programıdır. Müşterilerin randevu kayıtlarını tutar, durumlarını günceller ve finansal analizler sunar.

## Özellikler

- **Randevu Ekle:** Müşteri adı, tarih, saat ve hizmet türü seçilerek yeni randevu oluşturulur. Aynı gün ve aynı saatte çakışan aktif randevu eklenmesine izin verilmez.
- **Randevuları Listele:** Sistemdeki tüm randevuları tablo formatında ekrana getirir.
- **Randevu Ara:** Müşteri ad veya soyadına göre filtreleme ve arama yapar.
- **Randevu İptal Et:** İstenilen randevunun durumunu "İptal Edildi" olarak günceller.
- **Randevu Tamamla:** Gerçekleşen randevunun durumunu "Tamamlandı" olarak işaretler.
- **Gelir ve Kâr Analizi:** 
  - **NumPy** kullanılarak tamamlanan randevuların ortalama ücreti, toplam geliri, maliyeti ve kâr yüzdesi hesaplanır.
  - **Pandas** kullanılarak hizmet türlerine göre kaç randevu tamamlandığı, elde edilen gelir ve kâr tablosu özetlenir.
- **Kalıcı Veri:** Tüm randevular `randevular.json` dosyasına kaydedilir ve program her açıldığında buradan okunur.

## Kullanılan Konular ve Teknolojiler

- **Python 3**
- **Nesne Yönelimli Programlama (OOP) ve Kalıtım:** `temelRandevu` üst sınıfı ve ondan türetilen `saglikRandevusu` sınıfı.
- **JSON:** Verilerin kalıcı olarak saklanması ve yüklenmesi.
- **Hata Kontrolü:** `try-except` blokları ve giriş doğrulamaları sayesinde geçersiz veri girişlerinde program kapanmaz.
- **NumPy:** Ortalama ücret ve finansal toplam hesaplamaları.
- **Pandas:** Hizmet bazında gruplandırma ve raporlama.

## Kurulum ve Çalıştırma

1. Gerekli kütüphaneleri yükleyin:
```bash
pip install numpy pandas
```

2. Programı çalıştırın:
```bash
python main.py
```

## Veri Dosyası

Proje içerisinde en az 20 adet örnek randevu kaydı içeren `randevular.json` dosyası hazır olarak bulunmaktadır.
