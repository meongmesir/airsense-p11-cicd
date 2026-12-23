# AirSense P11 — Azure Functions & CI/CD Demo

Praktikum Pertemuan 11 (Integrasi VS Code & CI/CD) — Kelompok / Maulana Naufal Habibie (`L0224051`).

## Endpoint
- `GET /api/kategori?pm25=60` — mengembalikan kategori kualitas udara PM2.5 dan angka ISPU berdasarkan **PermenLHK P.14/2020**.

## Menjalankan Uji Lokal
```bash
python -m pytest -v
func start
```
