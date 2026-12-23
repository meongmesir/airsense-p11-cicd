"""Logika klasifikasi kategori kualitas udara PM2.5 (PermenLHK P.14/2020)."""

from __future__ import annotations

KATEGORI_BATAS = [
    (15.5, "Baik"),
    (55.4, "Sedang"),
    (150.4, "Tidak Sehat"),
    (250.4, "Sangat Tidak Sehat"),
    (float("inf"), "Berbahaya"),
]

ISPU_BATAS_PM25 = [
    (0.0, 15.5, 0, 50),
    (15.5, 55.4, 50, 100),
    (55.4, 150.4, 100, 200),
    (150.4, 250.4, 200, 300),
    (250.4, 500.0, 300, 500),
]


def ispu_pm25(konsentrasi: float) -> int:
    """Konversi konsentrasi PM2.5 (ug/m^3) ke angka ISPU (0-500)."""
    x = max(0.0, float(konsentrasi))
    for xb, xa, ib, ia in ISPU_BATAS_PM25:
        if x <= xa:
            return int(round((ia - ib) / (xa - xb) * (x - xb) + ib))
    return 500


def kategori_pm25(konsentrasi: float) -> dict:
    """Mengembalikan kategori udara dan angka ISPU berdasarkan konsentrasi PM2.5."""
    x = float(konsentrasi)
    if x < 0:
        raise ValueError("Nilai pm25 tidak boleh negatif.")
    for batas, nama in KATEGORI_BATAS:
        if x <= batas:
            return {
                "pm25": x,
                "ispu": ispu_pm25(x),
                "kategori": nama,
                "standar": "PermenLHK P.14/2020",
            }
    return {
        "pm25": x,
        "ispu": 500,
        "kategori": "Berbahaya",
        "standar": "PermenLHK P.14/2020",
    }
