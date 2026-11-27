import json
import os
import numpy as np
import pandas as pd

class temelRandevu:
    def __init__(self, randevuId, musteriAdi, randevuTarihi, randevuSaati):
        self.randevuId = randevuId
        self.musteriAdi = musteriAdi
        self.randevuTarihi = randevuTarihi
        self.randevuSaati = randevuSaati

class saglikRandevusu(temelRandevu):
    def __init__(self, randevuId, musteriAdi, randevuTarihi, randevuSaati, hizmetTuru, ucretMiktari, maliyetMiktari, randevuDurumu="Bekliyor"):
        super().__init__(randevuId, musteriAdi, randevuTarihi, randevuSaati)
        self.hizmetTuru = hizmetTuru
        self.ucretMiktari = ucretMiktari
        self.maliyetMiktari = maliyetMiktari
        self.randevuDurumu = randevuDurumu

def hizmetSecenekleriGoster():
    print("1 - Diyetisyen Danışmanlığı (800 TL)")
    print("2 - Masaj Terapisi (1200 TL)")
    print("3 - Kişisel Antrenör (700 TL)")
    print("4 - Fizyoterapi (1500 TL)")
    print("5 - Yoga Seansı (500 TL)")

def hizmetBilgisiGetir(secilenNo):
    if secilenNo == "1":
        return "Diyetisyen Danışmanlığı", 800, 300
    elif secilenNo == "2":
        return "Masaj Terapisi", 1200, 450
    elif secilenNo == "3":
        return "Kişisel Antrenör", 700, 250
    elif secilenNo == "4":
        return "Fizyoterapi", 1500, 600
    elif secilenNo == "5":
        return "Yoga Seansı", 500, 150
    else:
        return None, None, None

def tarihKontrol(tarihMetni):
    try:
        bolumler = tarihMetni.split(".")
        if len(bolumler) != 3:
            return False
        gun = int(bolumler[0])
        ay = int(bolumler[1])
        yil = int(bolumler[2])
        if gun < 1 or gun > 31:
            return False
        if ay < 1 or ay > 12:
            return False
        if yil < 2020 or yil > 2035:
            return False
        return True
    except:
        return False

def saatKontrol(saatMetni):
    try:
        bolumler = saatMetni.split(":")
        if len(bolumler) != 2:
            return False
        saat = int(bolumler[0])
        dakika = int(bolumler[1])
        if saat < 0 or saat > 23:
            return False
        if dakika < 0 or dakika > 59:
            return False
        return True
    except:
        return False

def saatCakismasiVarMi(randevuListesi, kontrolTarihi, kontrolSaati):
    for randevu in randevuListesi:
        if randevu.randevuTarihi == kontrolTarihi and randevu.randevuSaati == kontrolSaati:
            if randevu.randevuDurumu != "İptal Edildi":
                return True
    return False

def dosyadanYukle():
    randevuListesi = []
    if not os.path.exists("randevular.json"):
        return randevuListesi
    try:
        with open("randevular.json", "r", encoding="utf-8") as dosya:
            kayitVerisi = json.load(dosya)
            for k in kayitVerisi:
                randevuNesnesi = saglikRandevusu(
                    k["randevuId"],
                    k["musteriAdi"],
                    k["randevuTarihi"],
                    k["randevuSaati"],
                    k["hizmetTuru"],
                    k["ucretMiktari"],
                    k["maliyetMiktari"],
                    k["randevuDurumu"]
                )
                randevuListesi.append(randevuNesnesi)
    except:
        print("Uyarı: randevular.json dosyası okunurken hata oluştu!")
    return randevuListesi

def dosyayaKaydet(randevuListesi):
    try:
        kaydedilecekListe = []
        for r in randevuListesi:
            sozlukVeri = {
                "randevuId": r.randevuId,
                "musteriAdi": r.musteriAdi,
                "randevuTarihi": r.randevuTarihi,
                "randevuSaati": r.randevuSaati,
                "hizmetTuru": r.hizmetTuru,
                "ucretMiktari": r.ucretMiktari,
                "maliyetMiktari": r.maliyetMiktari,
                "randevuDurumu": r.randevuDurumu
            }
            kaydedilecekListe.append(sozlukVeri)
        with open("randevular.json", "w", encoding="utf-8") as dosya:
            json.dump(kaydedilecekListe, dosya, ensure_ascii=False, indent=4)
    except:
        print("Uyarı: Dosya kaydedilirken bir hata meydana geldi!")

def yeniIdBul(randevuListesi):
    if len(randevuListesi) == 0:
        return 1
    enYuksekId = 0
    for r in randevuListesi:
        if r.randevuId > enYuksekId:
            enYuksekId = r.randevuId
    return enYuksekId + 1

def randevuEkle(randevuListesi):
    print("\n--- YENİ RANDEVU EKLE ---")
    musteriAdi = input("Müşteri Adı Soyadı: ").strip()
    if len(musteriAdi) == 0:
        print("HATA: Müşteri adı boş bırakılamaz!")
        return

    randevuTarihi = input("Randevu Tarihi (GG.AA.YYYY): ").strip()
    if not tarihKontrol(randevuTarihi):
        print("HATA: Geçersiz tarih girdiniz! (Örnek: 15.12.2026)")
        return

    randevuSaati = input("Randevu Saati (SS:DD, Örnek: 14:00): ").strip()
    if not saatKontrol(randevuSaati):
        print("HATA: Geçersiz saat girdiniz! (Örnek: 14:00)")
        return

    if saatCakismasiVarMi(randevuListesi, randevuTarihi, randevuSaati):
        print("HATA: Belirtilen tarih ve saatte aktif bir randevu zaten bulunmaktadır!")
        return

    print("\nHizmet Seçenekleri:")
    hizmetSecenekleriGoster()
    secilenNo = input("Lütfen hizmet numarasını seçiniz (1-5): ").strip()
    hizmetAdi, ucret, maliyet = hizmetBilgisiGetir(secilenNo)
    if hizmetAdi is None:
        print("HATA: Geçersiz bir hizmet numarası seçtiniz!")
        return

    yeniId = yeniIdBul(randevuListesi)
    yeniRandevu = saglikRandevusu(yeniId, musteriAdi, randevuTarihi, randevuSaati, hizmetAdi, ucret, maliyet, "Bekliyor")
    randevuListesi.append(yeniRandevu)
    dosyayaKaydet(randevuListesi)
    print(f"\nRandevu başarıyla oluşturuldu! Randevu ID: {yeniId}")

def randevulariListele(randevuListesi):
    print("\n--- KAYITLI RANDEVULAR LİSTESİ ---")
    if len(randevuListesi) == 0:
        print("Sistemde henüz kayıtlı bir randevu bulunmamaktadır.")
        return

    print("=" * 95)
    print(f"{'ID':<4} | {'Müşteri Adı':<22} | {'Tarih':<10} | {'Saat':<6} | {'Hizmet Türü':<25} | {'Ücret':<8} | {'Durum':<12}")
    print("=" * 95)
    for r in randevuListesi:
        print(f"{r.randevuId:<4} | {r.musteriAdi:<22} | {r.randevuTarihi:<10} | {r.randevuSaati:<6} | {r.hizmetTuru:<25} | {r.ucretMiktari:<5} TL | {r.randevuDurumu:<12}")
    print("=" * 95)

def randevuAra(randevuListesi):
    print("\n--- RANDEVU ARAMA ---")
    arananAd = input("Aramak istediğiniz müşteri adını yazınız: ").strip().lower()
    if len(arananAd) == 0:
        print("HATA: Arama için isim girmelisiniz!")
        return

    bulunanlar = []
    for r in randevuListesi:
        if arananAd in r.musteriAdi.lower():
            bulunanlar.append(r)

    if len(bulunanlar) == 0:
        print("Aradığınız isimle eşleşen randevu bulunamadı.")
    else:
        print(f"\nToplam {len(bulunanlar)} adet eşleşen kayıt bulundu:")
        print("=" * 95)
        print(f"{'ID':<4} | {'Müşteri Adı':<22} | {'Tarih':<10} | {'Saat':<6} | {'Hizmet Türü':<25} | {'Ücret':<8} | {'Durum':<12}")
        print("=" * 95)
        for r in bulunanlar:
            print(f"{r.randevuId:<4} | {r.musteriAdi:<22} | {r.randevuTarihi:<10} | {r.randevuSaati:<6} | {r.hizmetTuru:<25} | {r.ucretMiktari:<5} TL | {r.randevuDurumu:<12}")
        print("=" * 95)

def randevuIptalEt(randevuListesi):
    print("\n--- RANDEVU İPTAL ETME ---")
    try:
        iptalId = int(input("İptal etmek istediğiniz randevunun ID numarasını giriniz: "))
    except:
        print("HATA: Lütfen geçerli bir sayısal ID giriniz!")
        return

    hedefRandevu = None
    for r in randevuListesi:
        if r.randevuId == iptalId:
            hedefRandevu = r
            break

    if hedefRandevu is None:
        print("HATA: Bu ID numarasına sahip bir randevu bulunamadı!")
        return

    if hedefRandevu.randevuDurumu == "İptal Edildi":
        print("Bilgi: Bu randevu zaten daha önce iptal edilmiştir.")
    elif hedefRandevu.randevuDurumu == "Tamamlandı":
        print("HATA: Tamamlanmış olan randevular iptal edilemez!")
    else:
        hedefRandevu.randevuDurumu = "İptal Edildi"
        dosyayaKaydet(randevuListesi)
        print(f"{iptalId} numaralı randevu başarıyla iptal edildi.")

def randevuTamamla(randevuListesi):
    print("\n--- RANDEVU TAMAMLAMA ---")
    try:
        tamamId = int(input("Tamamlandı olarak işaretlenecek randevu ID numarasını giriniz: "))
    except:
        print("HATA: Lütfen geçerli bir sayısal ID giriniz!")
        return

    hedefRandevu = None
    for r in randevuListesi:
        if r.randevuId == tamamId:
            hedefRandevu = r
            break

    if hedefRandevu is None:
        print("HATA: Bu ID numarasına sahip bir randevu bulunamadı!")
        return

    if hedefRandevu.randevuDurumu == "Tamamlandı":
        print("Bilgi: Bu randevu zaten tamamlanmış olarak görünüyor.")
    elif hedefRandevu.randevuDurumu == "İptal Edildi":
        print("HATA: İptal edilmiş bir randevu tamamlandı olarak işaretlenemez!")
    else:
        hedefRandevu.randevuDurumu = "Tamamlandı"
        dosyayaKaydet(randevuListesi)
        print(f"{tamamId} numaralı randevu başarıyla tamamlandı olarak işaretlendi.")

def gelirVeKarHesapla(randevuListesi):
    print("\n--- GELİR VE KÂR ANALİZ RAPORU ---")
    tamamlananlar = []
    for r in randevuListesi:
        if r.randevuDurumu == "Tamamlandı":
            tamamlananlar.append(r)

    if len(tamamlananlar) == 0:
        print("Analiz yapabilmek için henüz tamamlanmış bir randevu bulunmuyor.")
        return

    ucretListesi = []
    maliyetListesi = []
    tabloVerisi = []

    for r in tamamlananlar:
        ucretListesi.append(r.ucretMiktari)
        maliyetListesi.append(r.maliyetMiktari)
        tabloVerisi.append({
            "Hizmet": r.hizmetTuru,
            "Gelir": r.ucretMiktari,
            "Maliyet": r.maliyetMiktari,
            "Kar": r.ucretMiktari - r.maliyetMiktari
        })

    ucretlerDizisi = np.array(ucretListesi)
    maliyetlerDizisi = np.array(maliyetListesi)

    toplamGelir = float(np.sum(ucretlerDizisi))
    toplamMaliyet = float(np.sum(maliyetlerDizisi))
    toplamKar = toplamGelir - toplamMaliyet
    ortalamaUcret = float(np.mean(ucretlerDizisi))

    if toplamGelir > 0:
        karYuzdesi = (toplamKar / toplamGelir) * 100
    else:
        karYuzdesi = 0

    print("\n" + "=" * 50)
    print("      GENEL FİNANSAL RAPOR (NumPy İle)")
    print("=" * 50)
    print(f"Tamamlanan Hizmet Sayısı : {len(tamamlananlar)}")
    print(f"Toplam Kazanılan Gelir   : {toplamGelir:.2f} TL")
    print(f"Toplam Hizmet Maliyeti   : {toplamMaliyet:.2f} TL")
    print(f"Toplam Net Kâr           : {toplamKar:.2f} TL")
    print(f"Genel Kâr Yüzdesi        : %{karYuzdesi:.2f}")
    print(f"Hizmet Başı Ortalama Gelir: {ortalamaUcret:.2f} TL")
    print("=" * 50)

    print("\n" + "=" * 65)
    print("       HİZMETLERE GÖRE DETAYLI DAĞILIM (Pandas İle)")
    print("=" * 65)
    veriTablosu = pd.DataFrame(tabloVerisi)
    ozetTablo = veriTablosu.groupby("Hizmet").agg(
        Adet=("Gelir", "count"),
        Gelir=("Gelir", "sum"),
        Kar=("Kar", "sum")
    ).reset_index()

    ozetTablo.columns = ["Hizmet Türü", "Tamamlanan Adet", "Toplam Gelir (TL)", "Toplam Kâr (TL)"]
    print(ozetTablo.to_string(index=False))
    print("=" * 65)

def anaMenu():
    randevuListesi = dosyadanYukle()
    while True:
        print("\n" + "=" * 48)
        print("   SAĞLIKLI YAŞAM MERKEZİ RANDEVU SİSTEMİ")
        print("=" * 48)
        print("1 - Randevu Ekle")
        print("2 - Randevuları Listele")
        print("3 - Randevu Ara (Müşteri Adına Göre)")
        print("4 - Randevu İptal Et")
        print("5 - Randevu Tamamla")
        print("6 - Gelir ve Kâr Hesapla (NumPy & Pandas)")
        print("0 - Çıkış")
        print("=" * 48)
        secim = input("Lütfen bir işlem seçiniz (0-6): ").strip()

        if secim == "1":
            randevuEkle(randevuListesi)
        elif secim == "2":
            randevulariListele(randevuListesi)
        elif secim == "3":
            randevuAra(randevuListesi)
        elif secim == "4":
            randevuIptalEt(randevuListesi)
        elif secim == "5":
            randevuTamamla(randevuListesi)
        elif secim == "6":
            gelirVeKarHesapla(randevuListesi)
        elif secim == "0":
            print("\nProgram kapatılıyor. İyi günler dileriz!")
            break
        else:
            print("\nHATA: Geçersiz bir tuşlama yaptınız, lütfen 0-6 arasında bir numara giriniz.")

if __name__ == "__main__":
    anaMenu()
