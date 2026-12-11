# PRESSURE AND TEMPERATURE SAFETY ANALYSIS — V1.5 Add-on

## Tujuan
V1.5 menyediakan alat benchmark untuk membandingkan nilai hasil kalkulasi dengan nilai referensi yang dihitung dari persamaan transparan. Evaluasi menggunakan toleransi absolut dan relatif.

## Struktur
- `v1_5/benchmark_engine.py`: evaluasi benchmark dan ringkasan PASS/FAIL.
- `v1_5/reference_models.py`: persamaan referensi sederhana dengan asumsi terbatas.
- `tests_v1_5/`: 13 pengujian.
- `examples_v1_5/benchmark_example.py`: contoh laporan benchmark.

## Instalasi
Ekstrak isi ZIP ke folder utama proyek. Folder `v1_5`, `tests_v1_5`, dan `examples_v1_5` harus sejajar dengan folder versi sebelumnya. Jangan menimpa baseline V1.0–V1.4.

## Pengujian
```powershell
python -m unittest discover -s tests_v1_5 -v
```

## Menjalankan contoh
```powershell
python -m examples_v1_5.benchmark_example
```

## Metode toleransi
Satu benchmark dinyatakan PASS jika:
`abs(calculated - reference) <= max(absolute_tolerance, relative_tolerance * abs(reference))`

Toleransi harus dipilih berdasarkan skala, akurasi model, dan kebutuhan engineering. Toleransi contoh pada paket ini hanya untuk demonstrasi.

## Batasan
- Benchmark pada contoh memeriksa persamaan dasar secara independen; bukan bukti bahwa seluruh engine V1.0–V1.4 telah tervalidasi terhadap implementasi internalnya.
- Darcy example menggunakan friction factor yang diberikan. Penentuan faktor gesek dan validitas rejim aliran perlu diuji terpisah.
- Model gas menggunakan Z konstan jika Z diberikan; bukan persamaan keadaan real-gas lengkap.
- Model transient memakai asumsi lumped-capacitance dan parameter konstan.
- PASS hanya berarti hasil memenuhi toleransi numerik terhadap referensi yang dipilih.
- Ini bukan sertifikasi keselamatan, validasi plant, pemeriksaan kepatuhan kode, atau pengganti review engineer.
