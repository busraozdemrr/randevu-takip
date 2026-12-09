import json
import os
from datetime import datetime
import numpy
import pandas

DOSYA_YOLU = os.path.join(os.path.dirname(os.path.abspath(__file__)), "randevular.json")

HIZMETLER = {
    "1": ("Masaj", 800, 300),
    "2": ("Hamam ve Sauna", 600, 200),
    "3": ("Cilt Bakımı", 1000, 400),
    "4": ("Termal Havuz", 500, 150),
    "5": ("Beslenme Danışmanlığı", 700, 200),
}


class Randevu:
    """Temel randevu bilgilerini tutan üst sınıf."""

    def __init__(self, numara, musteri_adi, tarih, saat, durum="Aktif"):
        self.numara = numara
        self.musteri_adi = musteri_adi
        self.tarih = tarih
        self.saat = saat
        self.durum = durum

    def __str__(self):
        return f"[{self.numara}] {self.musteri_adi} | {self.tarih} {self.saat} | {self.durum}"


class HizmetRandevusu(Randevu):
    """Hizmet, ücret ve maliyet bilgilerini ekleyen alt sınıf (kalıtım)."""

    def __init__(self, numara, musteri_adi, tarih, saat, hizmet, ucret, maliyet, durum="Aktif"):
        super().__init__(numara, musteri_adi, tarih, saat, durum)
        self.hizmet = hizmet
        self.ucret = ucret
        self.maliyet = maliyet

    def kar_hesapla(self):
        return self.ucret - self.maliyet

    def sozluge_cevir(self):
        return {
            "numara": self.numara,
            "musteri_adi": self.musteri_adi,
            "tarih": self.tarih,
            "saat": self.saat,
            "hizmet": self.hizmet,
            "ucret": self.ucret,
            "maliyet": self.maliyet,
            "durum": self.durum,
        }

    def __str__(self):
        return f"{super().__str__()} | {self.hizmet} ({self.ucret} TL)"


def verileri_yukle():
    if not os.path.exists(DOSYA_YOLU):
        return []
    try:
        with open(DOSYA_YOLU, "r", encoding="utf-8") as dosya:
            ham_veriler = json.load(dosya)
        return [HizmetRandevusu(**kayit) for kayit in ham_veriler]
    except (OSError, json.JSONDecodeError, TypeError, KeyError):
        print("Uyarı: Kayıt dosyası okunamadı, boş liste ile devam ediliyor.")
        return []


def verileri_kaydet(randevular):
    try:
        with open(DOSYA_YOLU, "w", encoding="utf-8") as dosya:
            json.dump([r.sozluge_cevir() for r in randevular], dosya, ensure_ascii=False, indent=2)
    except OSError as hata:
        print(f"Kayıt hatası: {hata}")


def programi_calistir():
    randevular = verileri_yukle()
    print(f"{len(randevular)} kayıt yüklendi.")


if __name__ == "__main__":
    programi_calistir()
