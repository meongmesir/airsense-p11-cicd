"""Unit tests untuk endpoint kategori PM2.5 (6 kasus uji)."""

import json
import azure.functions as func

from function_app import kategori
from kategori_logic import kategori_pm25


def test_kategori_baik():
    res = kategori_pm25(10)
    assert res["kategori"] == "Baik"
    assert 0 <= res["ispu"] <= 50


def test_kategori_sedang():
    res = kategori_pm25(35)
    assert res["kategori"] == "Sedang"
    assert 50 <= res["ispu"] <= 100


def test_kategori_tidak_sehat_pm25_60():
    # Perbaikan sesuai standar PermenLHK P.14/2020 (55.4 < 60 <= 150.4 = Tidak Sehat)
    res = kategori_pm25(60)
    assert res["kategori"] == "Tidak Sehat"


def test_kategori_sangat_tidak_sehat():
    res = kategori_pm25(200)
    assert res["kategori"] == "Sangat Tidak Sehat"


def test_kategori_berbahaya():
    res = kategori_pm25(300)
    assert res["kategori"] == "Berbahaya"
    assert res["ispu"] > 300


def test_http_endpoint_missing_or_invalid_pm25():
    req_empty = func.HttpRequest(method="GET", url="http://localhost:7071/api/kategori", body=b"", params={})
    resp_empty = kategori(req_empty)
    assert resp_empty.status_code == 400

    req_bad = func.HttpRequest(method="GET", url="http://localhost:7071/api/kategori", body=b"", params={"pm25": "abc"})
    resp_bad = kategori(req_bad)
    assert resp_bad.status_code == 400
    assert "error" in json.loads(resp_bad.get_body().decode("utf-8"))
