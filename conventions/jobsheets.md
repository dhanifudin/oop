# Gaya jobsheet

Ikuti `jobsheets/TEMPLATE.md`: tabel metadata (tanpa baris git), bagian
A Capaian Praktikum, B Persiapan dan Prasyarat (NetBeans-first, dengan kotak
kutipan "Tanpa NetBeans?" berisi alternatif baris perintah), C Langkah Kerja
(narasi singkat -> gambar kode -> `> ✅ Checkpoint:` -> `> ⚠️ Jika gagal:`
bila relevan), D Tugas dan Deliverable, E Kriteria Penilaian (tabel bobot
40/35/25: Langkah kerja / Checkpoint / Tugas mandiri, tanpa baris commit).
Sapaan "kamu" dengan nada formal instruksional (lihat [[writing]]).

**Cuplikan kode di jobsheet adalah gambar** (bukan blok kode teks),
dirender dari `jobsheets/assets/code-src/` lewat `scripts/render-code.py`;
baris kode yang baru/berubah pada suatu langkah disorot hijau otomatis
(dihitung dari diff terhadap langkah sebelumnya, termasuk lintas pertemuan,
di `scripts/gen-manifest.py`). Diagram UML memakai gambar PlantUML, bukan
ASCII art. Seluruh checkpoint `code/bank-mini/pertemuan-NN/` adalah
proyek Maven, dijalankan dengan `mvn -q compile exec:java` atau Run Project
di NetBeans (teks jobsheet Pertemuan 1-11 sendiri masih menuliskan perintah
`javac` polos dan baru menyebut Maven di Pertemuan 13; itu sengaja belum
diubah atas permintaan pengguna).

**Jobsheet sepenuhnya Bank-Mini-only**, tidak mengetik toy generik apa pun
ke dalam proyek; lihat [[bank-mini]] untuk pola "konsep dulu, baru studi
kasus" dan cakupan kelas. Pengecualian: Pertemuan 13 dan 14 (di bawah).

## Pengecualian Pertemuan 13 dan 14: contoh Bank Mini lalu studi kasus sendiri

Atas permintaan pengguna ("the goals not to student that could create the
bankmini but create their UI based on their case study", lalu "keep Bank
Mini, but encourage them to be able create their own"), kedua jobsheet GUI
memakai pola **contoh terpandu Bank Mini, lalu "Giliranmu"** pada studi kasus
mahasiswa sendiri (disarankan layar miliknya pada produk PBL, sama dengan
tugas kelompok di slide). Struktur wajib: Kartu Studi Kasus di bagian B,
tabel pemetaan langkah ke Bagian slide di awal C, lalu per langkah: "Konsep
dari slide", "Contoh terpandu", "Giliranmu", dan "Daftar periksa" (kotak
centang yang bisa diverifikasi untuk domain apa pun). Kriteria penilaian
**25% contoh Bank Mini, 60% layar studi kasus sendiri, 15% penjelasan
singkat** (bukan 40/35/25). Kode `code-src` dan checkpoint Bank Mini tidak
berubah supaya Pertemuan 15 aman; Pertemuan 14 dan 15 mengarahkan mahasiswa
yang tertinggal ke starter zip di situs materi. Cuplikan contoh untuk bagian
"Giliranmu" berada di `code-src/pertemuan-13|14/tugas-contoh/` (diabaikan
checkpoint karena awalan `tugas-`) dan tetap dirender sebagai gambar.
Sub-judul di dalam langkah ditulis sebagai baris tebal, bukan `####`, sebab
`####` tercetak menyambung dengan paragraf berikutnya.

## Aturan urutan: konsep vs praktikum tidak selalu selaras minggu

Jobsheet boleh mengasumsikan semua yang SUDAH dibahas kelas konsep sampai
minggu kalender yang sama. Di titik-titik praktikum mendahului konsep,
langkah jobsheet yang pertama kali butuh ide tsb membuka dengan kotak
kutipan pendek "Konsep Singkat" (maksimal setengah halaman, narasi plus
opsional satu gambar, tanpa kode baru) yang mandiri menjelaskan
secukupnya. **Jangan taruh gambar DI DALAM blockquote "Konsep Singkat"**:
`jobsheets/assets/header.tex` mendefinisikan ulang `quote` memakai
environment `leftbar` (paket `framed`), dan LaTeX menolak float `figure`
(yang otomatis dibuat pandoc dari gambar Markdown ber-alt-text) di dalam
environment semacam ini dengan galat "Not in outer par mode". Taruh gambar
sebagai paragraf biasa segera SETELAH blockquote, bukan di dalamnya. Slide
konsep sebaliknya HANYA boleh merujuk kelas Bank Mini yang sudah dibangun
praktikum sampai minggu itu.

## Hindari token kode panjang digabung slash di prosa/tabel sempit

Mis. `` `SavingsAccount`/`CheckingAccount` `` atau
`` `dailyWithdrawalLimit` `` sendirian di sel tabel Kriteria Penilaian yang
sempit: pernah menyebabkan teks benar-benar menempel/terklip di render PDF
akhir (ditemukan lewat pemeriksaan per-halaman, bukan dari membaca
markdown-nya). Tulis ulang jadi prosa dengan spasi/koma alami, atau di
tabel sempit ganti istilah kode dengan frasa deskriptif singkat.

## Kelanjutan proyek tanpa git

Checkpoint `code/bank-mini/pertemuan-<N-1>/` (snapshot lengkap yang bisa
langsung dijalankan/dibuka NetBeans, bukan version control) dihasilkan
otomatis oleh `scripts/build-checkpoints.py` (lihat [[pipeline]]), jangan
diedit manual. **Path internal ini TIDAK LAGI disebut di teks jobsheet
mana pun** (bukan cuma tidak disebut dari awal): tabel metadata jobsheet
sebelumnya punya baris "Kode Awal"/"Kode Akhir" yang menyebut path ini
secara eksplisit, plus kotak "Tanpa NetBeans?" yang menyuruh mahasiswa `cd
bank-mini` untuk melanjutkan folder pertemuan sebelumnya; keduanya dihapus
dari seluruh jobsheet (dan dari `jobsheets/TEMPLATE.md`) karena path
repo-internal ini tidak berarti apa pun bagi mahasiswa yang membaca PDF,
starter code untuk mahasiswa yang tertinggal kini diunduh langsung dari
situs GitHub Pages (lihat starter zip di [[pipeline]]).

Narasi "melanjutkan proyek `bank-mini` dari Pertemuan N-1" (tanpa menyebut
path checkpoint) tetap dipertahankan di setiap jobsheet; hanya path
repo-internal-nya yang dihapus. Jobsheet 1 masih memakai `cd bank-mini` di
kotak "Tanpa NetBeans?"-nya karena baris itu untuk MEMBUAT folder proyek
baru dari nol (`mkdir -p bank-mini/...`), bukan melanjutkan checkpoint
pertemuan sebelumnya, jadi sengaja dibiarkan.

## Verifikasi cepat hanya untuk alat baru

Bullet "Verifikasi cepat" (`java -version`/`javac -version`, atau
`mvn -version`) di bagian B hanya muncul pada jobsheet yang memperkenalkan
alat itu untuk PERTAMA KALINYA: Pertemuan 1 (JDK) dan Pertemuan 13 (Maven).
Jobsheet lanjutan yang memakai alat yang sama tidak mengulang bullet ini,
supaya section B tidak terasa berulang tiap minggu.

## Tidak boleh ada konten bertumpuk atau keluar margin

`jobsheets/build.sh` menjalankan `scripts/check-pdf-layout.py` setelah build
dan **gagal** bila ada teks atau gambar yang keluar margin, teks menimpa teks,
teks menimpa gambar, atau gambar menimpa gambar (permintaan eksplisit
pengguna: "ensure no overlap content when generate the PDF jobsheets").
Butuh `pymupdf` (`scripts/setup.sh`; tanpa itu dipakai `uv`, dan di CI
ketiadaannya dianggap error). Aturan tata letak khusus jobsheet ada di
`jobsheets/assets/layout.tex`, bukan `header.tex` (header dipakai juga oleh
dokumen lain):

- **Teks isi rata kiri** (`\raggedright`). Identifier monospace panjang
  seperti `InMemoryAccountRepository` tidak bisa dipenggal: pada teks rata
  kanan-kiri ia menembus margin kanan bahkan keluar halaman (12 kasus nyata
  di 7 jobsheet), dan `\emergencystretch` besar menghilangkan tumpahan tetapi
  meregangkan jarak antarkata sampai sangat lebar. Jangan kembalikan ke rata
  kanan-kiri.
- **Blok kode tanpa bahasa** (mis. "Output yang diharapkan") dibungkus lewat
  `Verbatim` fvextra; `verbatim` bawaan tidak pernah memotong baris.
- **Tabel pendek tidak dipecah** di dasar halaman (`needspace` sebelum
  `longtable`); tanpa ini halaman berikutnya hanya menampilkan ulang judul
  kolom tanpa baris.

## Gambar tetap di tempatnya (tidak melayang)

`jobsheets/assets/header.tex` memuat `\usepackage{float}` dan
`\floatplacement{figure}{H}`, sehingga setiap gambar dicetak persis di
posisi ia dirujuk. Tanpa ini LaTeX memindahkan gambar ke atas halaman
berikutnya: langkah bernomor ("3. Perbarui Main.java:") tertinggal di satu
halaman, sementara gambar kodenya dan blok "Output yang diharapkan" muncul
tidak berurutan di halaman berikutnya (bug nyata yang baru terlihat lewat
render per halaman jobsheet Pertemuan 9). Konsekuensinya: gambar yang tidak
muat di sisa halaman meninggalkan ruang kosong di bawah halaman tsb; itu
disengaja, urutan baca lebih penting daripada kerapatan halaman. Jangan
hapus kedua baris ini.

