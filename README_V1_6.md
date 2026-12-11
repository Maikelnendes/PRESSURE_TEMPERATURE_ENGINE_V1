# PRESSURE AND TEMPERATURE SAFETY ANALYSIS — V1.6 Add-on

## Tujuan
V1.6 menyediakan orchestrator terpadu untuk menjalankan kalkulasi tekanan, kalkulasi termal, screening kondisi proses (V1.4), dan benchmark (V1.5) dalam satu alur.

## Struktur
- `v1_6/integrated_engine.py`: orchestrator dan kontrak adapter.
- `v1_6/demo_adapters.py`: adapter demonstrasi dengan persamaan eksplisit.
- `tests_v1_6/`: 8 integration/unit tests.
- `examples_v1_6/integrated_process_example.py`: contoh integrasi V1.4 dan V1.5.

## Instalasi
Ekstrak isi ZIP ke root proyek `PRESSURE_TEMPERATURE_ENGINE_V1`. Jangan menimpa versi sebelumnya. V1.6 membutuhkan folder `v1_4` dan `v1_5` yang sudah terpasang.

## Pengujian
```powershell
python -m unittest discover -s tests_v1_6 -v
```

## Contoh
```powershell
python -m examples_v1_6.integrated_process_example
```

## Kontrak integrasi
Karena API fungsi internal V1.0-V1.3 tidak boleh diasumsikan tanpa memeriksa source aktual, V1.6 menerima dua adapter:
- `pressure_calculator(payload) -> CalculationOutput`
- `temperature_calculator(payload) -> CalculationOutput`

Setiap adapter mengembalikan nilai, satuan, dan calculation trace. Contoh adapter yang disertakan adalah demonstrasi persamaan gas ideal dan sensible heat, bukan klaim bahwa fungsi lama sudah dipanggil langsung. Setelah source V1.0-V1.3 diperiksa, adapter dapat diarahkan ke fungsi aslinya tanpa mengubah orchestrator.

## Satuan dan screening
V1.6 tidak melakukan konversi satuan otomatis untuk output adapter. Unit output dipertahankan sebagaimana dideklarasikan. Input screening diteruskan ke API V1.4, sehingga satuan dan pressure basis harus mengikuti kontrak V1.4 (MPa dan K; basis absolute/gauge).

## Batasan engineering
- Integrasi ini menyatukan alur data, bukan model fisik proses baru.
- Demo pressure dan heat calculations adalah contoh terpisah; jangan menganggap tekanan gas demo dan kondisi screening sebagai satu state fisik yang sama.
- Benchmark demo memverifikasi nilai contoh terhadap referensi yang ditentukan, bukan validasi menyeluruh terhadap engine lama.
- Status NORMAL dari V1.4 hanya berarti berada di dalam batas input.
- Bukan sistem keselamatan industri tersertifikasi atau pengganti engineering review, code compliance, relief sizing, HAZOP/LOPA, atau SIL assessment.
