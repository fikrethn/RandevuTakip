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

def anaMenu():
    print("Randevu Takip Sistemi Hazirlaniyor")

if __name__ == "__main__":
    anaMenu()
