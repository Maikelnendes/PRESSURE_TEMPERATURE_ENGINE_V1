# PRESSURE AND TEMPERATURE SAFETY ANALYSIS — V1.4 Add-on

## Tujuan
V1.4 menambahkan lapisan integrasi analisis kondisi proses yang menggabungkan hasil pemeriksaan tekanan dan temperatur. Modul ini mengevaluasi nilai operasi terhadap batas minimum dan maksimum yang dimasukkan pengguna.

## Isi paket
- `v1_4/process_analysis.py`: integrasi analisis tekanan-temperatur.
- `tests_v1_4/`: 13 unit tests.
- `examples_v1_4/process_system_example.py`: contoh pemakaian.

## Instalasi
Ekstrak isi ZIP ke folder utama proyek `PRESSURE_TEMPERATURE_ENGINE_V1`.
Pastikan folder `v1_4`, `tests_v1_4`, dan `examples_v1_4` berada sejajar dengan folder versi sebelumnya (`v1_1`, `v1_2`, `v1_3`, `tests`, dan lainnya). Jangan menimpa folder baseline lama.

## Menjalankan pengujian
Dari folder utama proyek:
```powershell
python -m unittest discover -s tests_v1_4 -v
```

## Menjalankan contoh
```powershell
python -m examples_v1_4.process_system_example
```

## Input dan satuan
- Tekanan operasi dan batas tekanan: MPa.
- Temperatur operasi dan batas temperatur: K.
- `pressure_basis`: `absolute` atau `gauge`.
- Jika `gauge`, tekanan atmosfer dimasukkan melalui `atmospheric_pressure_pa` (default 101325 Pa).
- Semua nilai tekanan harus menggunakan basis yang sama. Batas tekanan dikonversi ke tekanan absolut dengan aturan yang sama.

## Logika status
- `NORMAL`: tekanan dan temperatur berada di dalam batas.
- `PRESSURE_LIMIT_EXCEEDED`: hanya tekanan di luar batas.
- `TEMPERATURE_LIMIT_EXCEEDED`: hanya temperatur di luar batas.
- `PRESSURE_AND_TEMPERATURE_LIMIT_EXCEEDED`: keduanya di luar batas.
- Status detail juga membedakan `PRESSURE_LOW`, `PRESSURE_HIGH`, `TEMPERATURE_LOW`, dan `TEMPERATURE_HIGH`.
Nilai tepat pada batas minimum atau maksimum dianggap masih berada di dalam batas.

## Batasan engineering
- Modul ini merupakan screening terhadap batas yang dimasukkan pengguna, bukan analisis termodinamika baru.
- Tidak menghitung pressure drop, transient, heat transfer, atau sifat fluida; gunakan modul V1.0–V1.3 untuk perhitungan terkait.
- Tidak melakukan validasi terhadap design code, MAWP, relief sizing, HAZOP/LOPA, SIL, atau instrument trip.
- Status `NORMAL` hanya berarti nilai input berada di dalam batas input. Itu bukan bukti bahwa sistem aman atau memenuhi kode.
- Verifikasi satuan, sumber data, design envelope, asumsi, dan hasil dengan perhitungan independen sebelum penggunaan engineering nyata.
- Bukan sistem keselamatan industri tersertifikasi dan tidak boleh menjadi satu-satunya dasar keputusan operasi.

## Integrasi berikutnya
Tahap selanjutnya dapat menghubungkan input dan hasil V1.0–V1.3 ke model proses terpadu, lalu menambahkan GUI PyQt5 setelah format data dan benchmark perhitungan disepakati.
