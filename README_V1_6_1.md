# V1.6.1 – Engineering Formula & Calculation Trace Addon

## Tujuan
Menambahkan katalog rumus dan format Calculation Trace terstruktur sebagai fondasi GUI V1.7. Addon ini **tidak mengubah** file V1.0–V1.6.

## Isi
- `v1_6_1/formula_catalog.py`: metadata rumus yang ditranskripsi dari source V1.0–V1.6.
- `v1_6_1/calculation_trace.py`: struktur trace, ekspor dictionary/teks; tidak menjalankan ulang rumus.
- `v1_6_1/variable_definitions.py`: definisi variabel untuk label/help GUI.
- `v1_6_1/engineering_references.py`: asumsi dan batas penerapan metode.
- `examples_v1_6_1/formula_trace_example.py`: contoh trace dari hasil fungsi asli V1.0 `core.pressure_engine.ideal_gas_pressure`.

## Instalasi
Ekstrak isi ZIP ke root proyek `PRESSURE_TEMPERATURE_ENGINE_V1`, sehingga folder `v1_6_1`, `tests_v1_6_1`, dan `examples_v1_6_1` sejajar dengan folder `core`, `v1_1`, dan seterusnya. Jangan menimpa file lama.

## Perintah pengujian (PowerShell)
```powershell
python -m unittest tests_v1_6_1 -v
```

## Jalankan contoh
```powershell
python -m examples_v1_6_1.formula_trace_example
```
Contoh mengambil hasil tekanan dari fungsi asli V1.0, kemudian membungkus hasil aktual itu dalam trace.

## Catatan integrasi
1. Katalog berisi formula metadata, bukan mesin hitung kedua.
2. Adapter GUI/engine wajib mengirim input dan output aktual dari fungsi perhitungan. Jangan menghitung ulang menggunakan formula display string.
3. Belum semua fungsi V1.0–V1.6 dihubungkan otomatis ke trace. Itu pekerjaan V1.6.2; jangan menampilkan trace CALCULATED untuk fungsi yang belum dieksekusi.
4. Beberapa formula memiliki batasan: constant Z, asumsi lumped thermal, Hazen-Williams untuk air pada pipa penuh, Darcy-Weisbach untuk aliran satu fase incompressible, serta process screening yang bukan sertifikasi keselamatan.
5. Benchmark PASS bukan validasi plant atau sertifikasi industri. Verifikasi engineering independen tetap diperlukan.
