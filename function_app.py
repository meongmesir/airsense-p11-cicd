"""Azure Functions Python v2 HTTP endpoint untuk klasifikasi PM2.5."""

from __future__ import annotations

import json
import math
import azure.functions as func

from kategori_logic import kategori_pm25

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)


@app.route(route="kategori", methods=["GET"])
def kategori(req: func.HttpRequest) -> func.HttpResponse:
    raw = req.params.get("pm25")
    if raw is None or raw.strip() == "":
        return func.HttpResponse(
            json.dumps({"error": "Parameter query ?pm25=<angka> wajib diisi."}),
            status_code=400,
            mimetype="application/json",
        )
    try:
        nilai = float(raw)
    except ValueError:
        return func.HttpResponse(
            json.dumps({"error": f"Nilai pm25 tidak valid: '{raw}'."}),
            status_code=400,
            mimetype="application/json",
        )
    if not math.isfinite(nilai) or nilai < 0:
        return func.HttpResponse(
            json.dumps({"error": "Nilai pm25 harus angka >= 0."}),
            status_code=400,
            mimetype="application/json",
        )

    hasil = kategori_pm25(nilai)
    return func.HttpResponse(
        json.dumps(hasil, ensure_ascii=False),
        status_code=200,
        mimetype="application/json",
    )
