# Lapor Perundungan & Dampak Kesehatan

Aplikasi pencatatan laporan perundungan (bullying) di sekolah beserta dampak kesehatannya, berbasis terminal (Python).
PAS Project Based · Pemrograman Terstruktur · Kelas X RPL

## Identitas

| | |
|---|---|
| Nama | _(isi nama kamu)_ |
| Kelas / Absen | _(isi)_ |
| Repo | _(isi link repo)_ |

## 01. Masalah dan poin SDG

Perundungan adalah **kekerasan terhadap anak** sekaligus **ancaman bagi kesehatan** korbannya, jadi aplikasi ini menyentuh dua SDG:

| SDG | Target | Bagian aplikasi |
|---|---|---|
| **3 – Kehidupan Sehat dan Sejahtera** | **3.4**: meningkatkan kesehatan mental dan kesejahteraan | Field `dampak` (Fisik / Mental / Fisik dan mental) + rekap dampak, agar korban yang butuh pemulihan cepat terlihat |
| **16 – Perdamaian, Keadilan, dan Kelembagaan yang Tangguh** | **16.2**: menghentikan segala bentuk kekerasan terhadap anak; **16.6**: lembaga yang akuntabel dan transparan | Kanal lapor (boleh anonim) + status Antri → Proses → Selesai yang bisa dipantau |

Data masalah nyata:

- **PISA 2025** (OECD): **24% siswa Indonesia usia 15 tahun** mengalami perundungan beberapa kali sebulan atau lebih (rata-rata OECD 20%). Perundungan siber 7% (OECD 3%). ([OECD PISA 2025 Country Note: Indonesia](https://www.oecd.org/en/publications/pisa-2025-results-volume-i-country-notes_2d4ff9ea-en/indonesia_9c880f8a-en.html))
- **I-NAMHS** (survei kesehatan mental remaja nasional, dirilis Oktober 2022): **1 dari 3 remaja Indonesia** mengalami masalah kesehatan mental dalam 12 bulan terakhir. Perundungan termasuk faktor risiko yang diteliti. ([UGM](https://ugm.ac.id/id/berita/23086-hasil-survei-i-namhs-satu-dari-tiga-remaja-indonesia-memiliki-masalah-kesehatan-mental/))
- JPPI mencatat **641 kasus kekerasan di satuan pendidikan pada 2025**, naik dari 91 kasus pada 2020. Ini kasus *tercatat* dari pemantauan, bukan jumlah kejadian sebenarnya. ([detikEdu, 30 Des 2025](https://www.detik.com/edu/sekolah/d-8284613/miris-kasus-kekerasan-di-satuan-pendidikan-naik-600-dalam-6-tahun))
- **Permendikdasmen No. 6 Tahun 2026** tentang Budaya Sekolah Aman dan Nyaman mewajibkan sekolah punya **kanal pengaduan yang mudah diakses dan menjamin kerahasiaan pelapor** (Pasal 12 ayat 2 huruf e), dan menunjuk **guru BK sebagai koordinator layanan psikososial** di SMP/SMA/SMK (Pasal 18). Aturan ini mencabut Permendikbudristek 46/2023, sehingga TPPK sudah berakhir masa tugasnya (Pasal 43 dan 45). ([peraturan.go.id](https://peraturan.go.id/files/Permendikdasmen-no-6-tahun-2026.pdf), [JDIH BPK](https://peraturan.bpk.go.id/Details/345185/permendikdasmen-no-6-tahun-2026))

Aplikasi ini contoh sederhana kanal pengaduan tersebut: siswa bisa melapor tanpa nama, guru BK / wali kelas mencatat dampak kesehatan dan tindak lanjutnya.

## 02. Fitur

| Menu | Fungsi |
|---|---|
| 1. Buat laporan baru | **Create** – pelapor (kosong = Anonim), kelas, jenis, dampak kesehatan, kronologi; status otomatis `Antri` |
| 2. Lihat semua laporan | **Read** – tabel laporan beserta dampak dan kronologi |
| 3. Ubah status / dampak / tindak lanjut | **Update** – Antri → Proses → Selesai, dampak bisa diperbarui setelah dicek guru BK |
| 4. Hapus laporan | **Delete** – hanya laporan berstatus `Selesai`, dengan konfirmasi y/n |
| 5. Rekap status dan dampak | Jumlah laporan per status dan per dampak (loop + dictionary) |

Pilihan tetap: jenis (Fisik, Verbal, Sosial, Siber) dan dampak (Belum diketahui, Fisik, Mental, Fisik dan mental).

## 03. Cara menjalankan

Butuh Python 3 (tanpa library tambahan).

```
cd sdg3_16_lapor_perundungan
python main.py
```

Uji logika otomatis: `python logika.py` → harus tampil `Semua uji logika lulus.`

## 04. Alur data

```
 Pengguna (siswa / guru BK)
    │ ketik input
    ▼
 main.py ── menu, input, validasi, tampilan tabel
    │ panggil fungsi
    ▼
 logika.py ── tambah / ubah / hapus / rekap (mengubah list, return hasil)
    │ list of dictionary
    ▼
 db_manager.py ── muat_data() saat mulai, simpan_data() setiap ada perubahan
    │
    ▼
 data.json
```

Contoh satu data laporan:

```json
{"pelapor": "Anonim", "kelas": "X RPL 1", "jenis": "Verbal", "dampak": "Mental", "kronologi": "Diejek soal fisik setiap jam istirahat", "status": "Selesai", "tindak_lanjut": "Konseling guru BK dan mediasi dengan wali kelas", "waktu_lapor": "2026-12-01 09:15"}
```

## 05. Tiga keputusan desain

1. **Nama pelapor boleh kosong (otomatis "Anonim").** Banyak korban takut melapor, dan aturan sekolah aman mewajibkan kerahasiaan pelapor.
2. **Satu fungsi `rekap(data, kunci, daftar_nilai)` untuk dua rekap.** Rekap status (SDG 16) dan rekap dampak (SDG 3) memakai fungsi yang sama, cukup ganti kuncinya. Tidak ada kode yang ditulis dua kali.
3. **Laporan hanya bisa dihapus kalau statusnya Selesai, dan JSON rusak tidak ditimpa** (dipindah ke `data_rusak.json`). Laporan adalah bukti, jadi tidak boleh hilang.

## 06. Tabel uji

Semua skenario sudah dijalankan dan hasilnya sesuai.

| No | Skenario | Input | Hasil yang diharapkan | Hasil |
|---|---|---|---|---|
| 1 | Pelapor dikosongkan | nama pelapor Enter | Tersimpan sebagai `Anonim` | ✅ |
| 2 | Teks wajib kosong | kelas dikosongkan | Pesan "Tidak boleh kosong", diminta ulang | ✅ |
| 3 | Huruf di input angka | jenis `abc` | Pesan "Harus angka", diminta ulang | ✅ |
| 4 | Angka nol | jenis `0` | Pesan "harus lebih dari 0", diminta ulang | ✅ |
| 5 | Pilihan tidak ada | jenis `9`, dampak `5` | Pesan "Pilihan tidak ada", diminta ulang | ✅ |
| 6 | Menu tidak ada | `7` | Pesan "Menu tidak ada" | ✅ |
| 7 | Nomor laporan salah | ubah nomor `50` | Pesan "Nomor 50 tidak ada", kembali ke menu | ✅ |
| 8 | Hapus laporan belum selesai | hapus laporan `Antri` | Ditolak: "Hanya laporan berstatus Selesai..." | ✅ |
| 9 | Ubah lalu hapus | ubah ke `Selesai` + dampak `Mental`, lalu hapus | Laporan terhapus | ✅ |
| 10 | Data awet | ubah data, keluar, buka lagi | Data sama seperti sebelum keluar | ✅ |
| 11 | `data.json` dihapus | hapus file lalu jalankan | Pesan info, mulai kosong, tidak crash | ✅ |
| 12 | `data.json` rusak | isi file `{rusak` | File lama jadi `data_rusak.json`, mulai kosong | ✅ |
| 13 | Rekap | menu 5 | Jumlah per status, per dampak, dan total benar | ✅ |

## Batasan (jujur)

- Aplikasi ini mencatat, bukan mendiagnosis. Isian "dampak" adalah catatan awal; penilaian kesehatan tetap oleh guru BK atau tenaga kesehatan.
- Semua orang yang membuka program bisa melihat semua laporan, dan `data.json` tidak dienkripsi. Untuk dipakai sungguhan perlu login dan pembatasan akses, yang di luar materi kelas X.
- Data contoh di `data.json` adalah fiktif.

## 07. Link video presentasi

_(isi link Google Drive / YouTube)_

## Catatan bantuan AI

_(Wajib diisi dengan jujur sesuai aturan PAS.)_ Contoh: "Kerangka kode dan README awal dibuat dengan bantuan AI (Claude). Saya membaca, menjalankan, menguji, dan mengubah bagian ... sendiri."
