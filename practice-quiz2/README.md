# practice-quiz2: kuis praktik autograding untuk Kuis 2 (Pertemuan 9 sampai 11)

Panduan untuk Dosen. Folder ini **bukan** repositori mahasiswa. Dari sini dihasilkan dua repositori template (satu per versi kasus), dengan mekanisme yang sama seperti `../oop-quiz`: Maven + JUnit 5, satu langkah workflow per kelompok tes, GitHub Classroom `autograding-command-grader`.

## Isi folder

| Berkas | Fungsi |
|---|---|
| `blueprint/` | Cetakan bersama: kelas awal, tes, workflow, README (Indonesia dan Inggris), diagram kelas. Berisi penanda `{{NAMA}}`. |
| `blueprint/groups.json` | 22 kelompok tes, tahap, dan poinnya. Jumlahnya selalu 100. |
| `versions/<versi>.json` | Nama kelas, tarif, pesan exception, dan kata-kata untuk satu versi kasus. |
| `generate.py` | Membuat repositori mahasiswa di `../oop-quiz2-<versi>/` (menjalankan `git init`, tanpa commit). |
| `verify.py` | Menjalankan tes Maven sungguhan terhadap stub, solusi acuan, solusi alternatif, mutan, dan profil kemajuan. |
| `solutions/` | Solusi acuan dan mutan. **Diabaikan git** dan tidak boleh di-commit (repo publik). |
| `rubric/` | Rubrik penilaian satu untuk kedua versi (nomor absen ganjil = laundry, genap = ride): `rubrik.md`, panduan penguji (diabaikan git, berisi kunci), dan lembar nilai xlsx. Bangun dengan `rubric/build.sh`. |

## Versi yang ada

| Versi | Repositori yang dihasilkan | Status |
|---|---|---|
| `laundry` (A) | `../oop-quiz2-laundry` | selesai, terverifikasi |
| `ride` (B) | `../oop-quiz2-ride` | selesai, terverifikasi (profil skor identik dengan `laundry`) |

## Rancangan pedagogi (untuk mahasiswa dasar dan menengah)

- **Lima tahap, makin sulit**, mengikuti urutan kuliah: 15 / 20 / 20 / 15 / 30 poin.
- **Tahap saling bebas.** Tes tahap 3 sampai 5 memakai kelas buatan tes, bukan kelas buatan mahasiswa, sehingga macet di satu tahap tidak menggugurkan tahap lain.
- **22 kelompok kecil** (3 sampai 10 poin), jadi nilai parsial sering muncul.
- **Pesan gagal yang mengajar**: tiap tes menyebut aturan yang dilanggar dan pertemuan yang perlu dibaca ulang.
- **Contoh terpandu tanpa kode** (toko hewan) dan petunjuk per tahap di README, dalam kotak `<details>`.
- **Adil terhadap variasi**: `for` atau for-each, `HashMap` atau `LinkedHashMap`, nama field bebas.

Profil kemajuan yang diverifikasi (hasilnya identik untuk `laundry` dan `ride`):

| Profil | Skor |
|---|---|
| Hanya tahap 1 sampai 3 selesai | 55 |
| Tahap 1 sampai 4 selesai, `checkout` masih kosong | 75 |
| Melewati tahap 2 (tanpa subclass), tahap lain selesai | 80 |
| Solusi acuan | 100 |

## Cara memakai

```bash
cd practice-quiz2
python3 -I generate.py laundry          # membuat ../oop-quiz2-laundry
python3 -I verify.py laundry --work /tmp/pq2-work   # semua pemeriksaan
```

`verify.py` harus berakhir dengan `RESULT: all checks passed`. Pemeriksaannya:

1. Stub (kode awal mahasiswa): tidak ada kelompok yang lulus.
2. Solusi acuan dan solusi alternatif: tepat 100.
3. Mutan (kesalahan khas, misalnya `Desk` membuat `ConsoleReceiptPrinter` sendiri): kehilangan tepat kelompok yang tercantum di `expect.json` miliknya.
4. Profil kemajuan: skor sesuai `expect.json`.

Ubah tes atau poin hanya lewat `blueprint/`, lalu jalankan `generate.py` dan `verify.py` lagi. Jangan mengedit repositori hasil generate secara manual.

## Menyiapkan di GitHub (dikerjakan Dosen)

1. Buat repositori GitHub kosong bernama `oop-quiz2-laundry`, lalu dorong isi `../oop-quiz2-laundry/` ke sana (`git remote add origin ...`, `git add .`, commit, push).
2. Di **Settings**, centang **Template repository**.
3. Bagikan tautan template ke mahasiswa. Mahasiswa memakai **Use this template**, membuat repositori **Private**, dan melihat skor di tab **Actions**.
4. Bagikan versi A dan B secara bergantian (misalnya menurut urutan absen) supaya tetangga tidak mengerjakan soal yang sama.
5. Uji sekali dengan akun sendiri: buat repositori dari template, push solusi acuan, dan pastikan tab **Actions** menunjukkan 100 poin.

## Menambah versi baru

Salin `versions/laundry.json` menjadi `versions/<versi>.json`, ubah nama dan angkanya, tulis solusi acuan dan mutan di `solutions/<versi>/`, lalu jalankan `generate.py` dan `verify.py`. Struktur kelas dan poin tetap sama, sehingga kedua versi sama sulitnya.

## Hal yang sengaja tidak dilakukan

- Tidak ada tes tersembunyi: semua tes terlihat oleh mahasiswa, supaya adil dan bisa dipelajari.
- Tidak ada solusi di repositori mana pun yang dipublikasikan.
- Tidak ada commit atau push otomatis dari alat ini.
