#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Komşu Balkonuna Kaçan Mandal Krizi — Dışişleri Protokolü v1.0

Bu yazılım bir çamaşır mandalının komşu balkonuna geçmesini
uluslararası bir olay sayar. Çünkü saymazsak mandal kim bilir
nereye gider.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import random
import textwrap
from datetime import datetime
from dataclasses import dataclass

SURUM = "1.0.2026-KAYYUM"
KURUM = "T.C. Balkonlararası İlişkiler Genel Müdürlüğü"

# EK-17: Bu satır boş değildir. Boşluk da bir karardır.
GIZLI_EK = (
    "U8SxbsSxciDDp2l6bWVrIGtvbGF5LCBpbnNhbiDDp2l6bWVrIHpvcmR1ci4g"
    "S8O8w6fDvGsgZcWfeWEgYsO8ecO8ayBkZXZsZXRsZXJlIGTDtm7DvMWfw7xyLg=="
)

RENKLER = ["kırmızı", "mavi", "yeşil", "soluk pembe", "idari gri", "gece mavisi"]
MARKALAR = ["Anonim Mandal A.Ş.", "Kıskaç Holding", "Çamaşır-1", "Balkon Lojistik"]


@dataclass
class Mandal:
    ad: str
    renk: str
    marka: str
    seri: str
    kacis_yonu: str
    ruzgar_hizi: float

    @property
    def pasaport(self) -> str:
        ham = f"{self.ad}|{self.seri}|{self.renk}"
        return hashlib.sha256(ham.encode("utf-8")).hexdigest()[:16].upper()


def resmi_saat() -> str:
    return datetime.now().strftime("%d.%m.%Y %H:%M:%S")


def yeni_mandal(ad: str | None, yon: str) -> Mandal:
    ad = ad or random.choice(
        ["Hasan", "Emine", "Kıskaç Bey", "Mandaliye", "Cımbız", "Çamaşırcıoğlu"]
    )
    return Mandal(
        ad=ad,
        renk=random.choice(RENKLER),
        marka=random.choice(MARKALAR),
        seri=f"MDL-{random.randint(10000, 99999)}",
        kacis_yonu=yon,
        ruzgar_hizi=round(random.uniform(1.2, 18.4), 1),
    )


def egemenlik_endeksi(m: Mandal) -> int:
    """0-100 arası resmi uydurma endeks."""
    taban = 37
    taban += int(m.ruzgar_hizi)
    taban += len(m.ad)
    taban += (hash(m.seri) % 23)
    return max(0, min(100, taban))


def protesto_notasi(m: Mandal) -> str:
    endeks = egemenlik_endeksi(m)
    seviye = (
        "DÜŞÜK — çay ikramı önerilir"
        if endeks < 45
        else "ORTA — mandal iade protokolü"
        if endeks < 70
        else "YÜKSEK — balkonlara nota teati"
    )
    metin = f"""
================================================================================
{KURUM}
BİRİNCİ DAİRE / MANDAL KAÇIŞ ŞUBESİ
Protokol No : BKMK-{m.seri}
Tarih       : {resmi_saat()}
Sürüm       : {SURUM}
================================================================================

KONU: Komşu balkonuna izinsiz geçen çamaşır mandalı hk.

1) Kimlik
   Ad / Rütbe     : {m.ad} (çamaşır mandalı, fiilî elçi)
   Renk           : {m.renk}
   Menşe          : {m.marka}
   Seri           : {m.seri}
   Pasaport özeti : {m.pasaport}
   Kaçış yönü     : {m.kacis_yonu}
   Rüzgâr         : {m.ruzgar_hizi} m/s (resmi tahmin)

2) Olay
   Adı geçen mandal, kendi ipinden ayrılarak komşu balkonuna
   geçmiştir. Bu hareket, Balkonlararası İlişkiler Sözleşmesi'nin
   3. maddesine (“mandal önce kendi ipindedir”) aykırıdır.

3) Mandal Egemenlik Endeksi
   Hesap         : {endeks} / 100
   Kriz seviyesi : {seviye}

4) Talep
   a) Mandal 48 saat içinde iade edilsin.
   b) İade edilmezse çay-simit heyeti gönderilir.
   c) Heyet de iade etmezse mandal, “karşılıklı kültürel miras” sayılır.

5) Kapanış
   İşbu nota, balkon korkuluğuna asılmak üzere düzenlenmiştir.
   Tebligat, rüzgâr uygunsa geçerlidir.

                                                                                    Damga
                                                                                 [  BKMK  ]
================================================================================
"""
    return textwrap.dedent(metin).strip() + "\n"


def gizli_dipnot() -> str:
    try:
        return base64.b64decode(GIZLI_EK.encode("ascii")).decode("utf-8")
    except Exception:
        return "(dipnot okunamadı, ki bu da bir karardır)"


def main() -> int:
    p = argparse.ArgumentParser(
        description="Komşu balkonuna kaçan mandal için resmi kriz protokolü."
    )
    p.add_argument("--ad", help="Mandalın resmi adı")
    p.add_argument(
        "--yon",
        default="sağ komşu, üçüncü kat",
        help="Kaçış yönü (varsayılan: sağ komşu, üçüncü kat)",
    )
    p.add_argument(
        "--gizli", action="store_true", help="Sadece arşiv görevlileri için"
    )
    args = p.parse_args()

    m = yeni_mandal(args.ad, args.yon)
    print(protesto_notasi(m))
    if args.gizli:
        print("\n--- GİZLİ EK (arşiv) ---")
        print(gizli_dipnot())
        print("--- son ---")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
