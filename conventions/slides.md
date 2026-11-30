# Gaya slide (Marp)

Ikuti pola dari `advance-web-programming/slides/id/bab01-arsitektur-web-modern.md`:
frontmatter `marp: true`, `size: 16:9`, `paginate: true`, palet biru, kelas
`lead` (judul), `divider` (pembatas bagian), dan util `.cols`, `.term-box`,
`.tip-box`, `.warn-box`, `.flow`, `.stack`, `.footnote`. **Slide fokus pada
konsep**: cuplikan kode di slide singkat (maksimal ~8 baris, teks biasa
dengan highlight native Marp), bukan gambar; listing lengkap ada di
jobsheet. Diagram struktur/UML di slide memakai gambar PlantUML dari
`slides/assets/uml/`.

Lihat [[bank-mini]] untuk pola "konsep dulu, baru studi kasus" (toy generik
di setiap Bagian sebelum "Menerapkan ke Bank Mini") dan wajibnya slide
"Mengapa Ini Penting?" per konsep; kedua aturan itu berlaku untuk struktur
di bawah.

## SOP dek: sesi konsep 4x50 menit

Satu pertemuan konsep berdurasi 4x50 menit (200 menit), seluruhnya berbasis
slide (praktikum ada di sesi/jobsheet terpisah). Untuk durasi ini, dek
menyasar **~48-55 slide isi** (di luar frontmatter), dengan asumsi kasar
~4 menit per slide termasuk waktu untuk latihan dan diskusi singkat di
tempat. Dek yang jauh lebih pendek dari ini (mis. 15-25 slide) tidak
mengisi 200 menit dan harus direvisi mengikuti SOP ini.

Struktur:

1. **Pembuka (3 slide)**: lead judul -> "Yang Akan Kamu Pelajari" -> slide
   peta sesi yang memetakan keempat Bagian ke blok 50 menit (mis. "Sesi 1
   (50'): ...", "Sesi 2 (50'): ...", dst.), supaya baik Dosen maupun
   mahasiswa punya patokan tempo.
2. **Empat Bagian, satu Bagian per blok 50 menit.** Slide divider tiap
   Bagian menyertakan penanda sesi di subjudul atau body (mis. "Sesi 2 dari
   4") supaya patokan tempo di slide peta sesi konsisten dengan isi.
   Setiap Bagian, sejauh relevan dengan materinya, diakhiri urutan elemen
   berikut (selain slide konsep inti seperti biasa):
   - **Kesalahan Umum** (opsional, dipakai kalau ada miskonsepsi yang
     benar-benar sering terjadi): satu slide `warn-box` yang menampilkan
     kesalahan mahasiswa yang lazim (mis. kode/pemahaman yang salah)
     berdampingan dengan versi yang benar, plus penjelasan singkat
     mengapa yang salah itu salah.
   - **Latihan**: satu slide berisi HANYA soal (klasifikasi, prediksi
     output, identifikasi pola, dst.), tanpa jawaban di slide yang sama.
   - **Jawaban Latihan**: slide terpisah segera setelahnya, berisi jawaban
     dan penjelasan singkat kenapa.
   - **Rangkuman dan Jembatan**: satu slide yang merangkum inti Bagian
     tsb dalam beberapa poin, ditutup satu kalimat yang menjembatani ke
     Bagian berikutnya (apa yang akan dibahas selanjutnya dan kenapa itu
     relevan setelah apa yang baru dipelajari). Bagian terakhir cukup
     rangkuman tanpa jembatan (sudah masuk penutup dek).
   - **Contoh Kode** (dipakai di titik yang butuh penguatan konkret,
     bukan di setiap Bagian): satu slide berjudul "Contoh Kode: ..."
     berisi cuplikan kode singkat (maksimal ~8 baris, sesuai aturan
     umum cuplikan kode di slide) yang mengonkretkan konsep yang baru
     dijelaskan, diikuti satu kalimat takeaway (tip-box). Tidak
     mengasumsikan Dosen mengetik ulang kode ini secara langsung; kalau
     Dosen ingin live-coding di kelas, cuplikan ini tetap jadi acuan
     yang aman untuk ditampilkan bila demo langsung gagal atau
     kehabisan waktu.
3. **Penutup (3 slide, tidak berubah dari pola lama)**: satu slide
   rangkuman akhir dek, lalu dua slide TERPISAH: lead "Referensi" (hanya
   sitasi + pointer jobsheet) lalu slide biasa "Diskusi" (satu pertanyaan
   diskusi yang konkret dan terjawab, dengan skenario/tugas spesifik,
   bukan pertanyaan terbuka tanpa jangkar). Jangan gabungkan keduanya jadi
   satu slide "Referensi dan Diskusi": pernah menyembunyikan tiga hal
   berbeda (sitasi, pointer jobsheet, pertanyaan diskusi) dalam satu blok
   tak terbedakan.

Kerangka kosong yang mengikuti SOP ini ada di `slides/TEMPLATE.md`; salin
dari situ saat membuat/merevisi dek, jangan menyusun struktur dari nol.

**Pengecualian sengaja di Pertemuan 3**: slide "Diskusi" penutup diganti
dengan "Tugas Mandiri: Mencari Encapsulation di Dunia Nyata", tugas luring
berdomain bebas (mahasiswa memilih sendiri sistem nyata apa pun di luar
Bank Mini untuk dianalisis), bukan pertanyaan diskusi tunggal yang
terjangkar seperti biasa. Ini permintaan eksplisit Dosen, bukan pola baku
untuk dek lain: jangan meniru pengecualian ini ke dek lain kecuali ada
permintaan eksplisit yang sama.

**Pengecualian sengaja di Pertemuan 11**: dek ini TIDAK punya Bagian
"Menerapkan ke Bank Mini" sama sekali, atas permintaan eksplisit pengguna
("don't mention any Bank Mini case, use general theory and concept").
Bagian 4 diisi studi kasus sintesis generik (sistem pemrosesan pesanan,
`Order`/`OrderProcessor`/`DiscountPolicy`/`Repository`, diadaptasi dari
`archive/pertemuan-11-solid/`) yang menunjukkan kelima prinsip SOLID
bekerja bersama, bukan penerapan ke Bank Mini. Jobsheet praktikum
Pertemuan 11 TETAP Bank-Mini-only seperti biasa, hanya slide konsepnya
yang murni generik. Ini pengecualian khusus untuk dek ini saja, bukan
pola baku: jangan hapus Bagian Bank Mini dek lain kecuali ada permintaan
eksplisit yang sama. Collections (`ArrayList`/`Map`) juga sengaja BUKAN Bagian
tersendiri di dek ini: hanya empat slide pengantar di akhir Bagian 3,
tepat setelah DIP (tempat `InMemoryRepository` pertama kali butuh daftar
yang bisa bertambah), atas permintaan eksplisit pengguna ("focus on
solid"). Keempat Bagian dek ini dengan demikian SRP+OCP, LSP+ISP,
DIP+Collections, studi kasus. Jobsheet tetap memakai `LinkedHashMap`
untuk refactor `Bank`. Slide "Diskusi" penutup dek ini diganti ENAM slide
"Tugas" (satu per prinsip SOLID plus Collections), tiap slide menampilkan
kode saat ini (6-8 baris, komentar menandai baris bermasalah) lalu dua
pertanyaan tambah/ubah, atas permintaan eksplisit pengguna ("update the
last slide Diskusi into assignment, breakdown into separate question
topic", lalu "the current assignment missing the current implementation");
dek ini 54 slide, dengan Kesalahan Umum hanya untuk OCP, LSP, dan studi
kasus. Kedelapan slide bergambar dek ini memakai
layout `.cols.wide` (gambar kiri 2/3 lebar, analogi + term-box kanan 1/3),
karena layout tumpuk (gambar di antara analogi dan term-box) memaksa SVG
lebar 900x460 dibatasi `h:270` dan terlihat kecil di proyektor.

**Pengecualian sengaja di Pertemuan 6**: sama seperti Pertemuan 11, dek ini
TIDAK punya Bagian "Menerapkan ke Bank Mini", atas permintaan eksplisit
pengguna ("avoid to mention on Bank Mini case study... the Bank Mini
implementation will be explained at jobsheet"). Bagian 4 diisi studi kasus
sintesis generik hierarki koleksi perpustakaan
(`LibraryItem`/`Book`/`Dvd`/`Magazine`, UML `p06-libraryitem-hierarchy`)
yang menggabungkan is-a, `extends`, `super(...)`, `protected`, dan teaser
"method warisan belum tentu cocok" (`loanDays()` 14 hari untuk DVD) tanpa
nama kelas Bank Mini. Jobsheet Pertemuan 6 TETAP Bank-Mini-only dan kini
membawa UML `p06-account-hierarchy` serta pelajaran umum yang sama lewat
`overdraftLimit`. Dek ini juga sengaja memuat checklist konsep inheritance
yang wajib ada (jangan dihapus saat revisi): notasi generalization UML,
sinonim parent/child dan base/derived, single inheritance (satu `extends`),
apa yang tidak diwariskan (constructor, akses langsung ke `private`),
warisan `toString()`/`equals()` dari `Object`, `final class`, upcasting
(otomatis) dan downcasting (eksplisit, `ClassCastException`, dijaga
`instanceof` klasik; pattern matching tetap di Pertemuan 10). Slide "Diskusi" penutup dek ini juga
diganti dua slide "Tugas" (hierarki perpustakaan `AudioBook`, lalu studi
kasus pilihan mahasiswa sendiri), mengikuti pola Pertemuan 4, atas
permintaan eksplisit pengguna. Pengecualian ini khusus dek ini saja: jangan
hapus Bagian Bank Mini dek lain kecuali ada permintaan eksplisit yang sama.

**Pengecualian sengaja di Pertemuan 7**: mengikuti Pertemuan 6, dek ini
juga TIDAK punya Bagian "Menerapkan ke Bank Mini" (permintaan eksplisit
pengguna: "using same format from previous published slides"). Bagian 1-3
memakai toy `Vehicle`/`Sedan`/`Truck`, Bagian 4 melanjutkan studi kasus
`LibraryItem` dari Pertemuan 6 (`Dvd` meng-override `loanDays()`,
`describe()` memakai `super`, overload `extendLoan`, UML
`p07-libraryitem-override`), dan penutupnya dua slide "Tugas" (perpustakaan,
lalu studi kasus mahasiswa sendiri). Bank Mini (`canWithdraw()`, overload
`deposit()`, tugas `BusinessAccount`) hanya ada di jobsheet, bersama UML
`p07-account-hierarchy`. Dek ini juga contoh pertama gaya penyampaian untuk
mahasiswa pemula (lihat [[writing]]): satu gagasan per slide, analogi dulu,
slide "Telusuri" setelah contoh kode, latihan tertutup. Checklist konsep
yang wajib ada: override di diagram kelas, `@Override`, objek menentukan
versi yang dijalankan, `super.method(...)`, tiga aturan override, `final`,
`toString()`, overloading method dan constructor (`this(...)`), tabel
perbandingan override vs overload, overload yang dikira override.

**Pengecualian sengaja di Pertemuan 9**: sama seperti Pertemuan 6 dan 7
(permintaan eksplisit pengguna: "do the same for pertemuan 9"), dek ini
generik tanpa Bagian Bank Mini dan memakai gaya penyampaian pemula. Bagian
1 kelas abstrak (`Shape`/`Circle`/`Square`), Bagian 2 interface
(`Chargeable`/`Phone`/`ElectricCar`), Bagian 3 cara memilih keduanya dan
memakainya bersama, Bagian 4 studi kasus `LibraryItem` yang menjadi abstrak
(`lateFeePerDay()`) plus interface `Playable` (UML
`p09-libraryitem-abstract`), ditutup dua slide "Tugas". Bank Mini (`Account`
abstrak, `monthlyFee()`, `InterestBearing`, tugas `Auditable`) hanya ada di
jobsheet, bersama UML `p09-account-monthlyfee` dan `p09-account-abstract`.
Fitur interface lanjutan (default method, konstanta) sengaja tidak dibahas.

**Pengecualian sengaja di Pertemuan 10**: sama seperti Pertemuan 6, 7, dan
9 (permintaan eksplisit pengguna: "do the same for pertemuan 10"), dek ini
generik tanpa Bagian Bank Mini dan memakai gaya penyampaian pemula. Bagian
1 polimorfisme dan `instanceof` (`Shape`), Bagian 2 exception bawaan dengan
`try`/`catch` (`ArrayIndexOutOfBoundsException`), Bagian 3 melempar
exception sendiri (`Grade`/`InvalidScoreException`, `throw`/`throws`),
Bagian 4 studi kasus `LibraryItem` (denda polimorfik, `instanceof Playable`,
`checkOut()` melempar `ItemNotAvailableException`, UML
`p10-libraryitem-exception`), ditutup dua slide "Tugas". Bank Mini
(`InsufficientBalanceException`, `processMonthEnd()`, tugas `printAuditLog`
dan `AccountNotFoundException`) hanya ada di jobsheet. Sengaja tidak
dibahas: `finally`, multi-catch, perbedaan checked/unchecked secara formal
(cukup "exception yang `extends Exception` wajib ditangani"). Angka contoh
di slide sudah dicek lewat Java sungguhan: lingkaran memakai radius 2
(12.56) karena radius 3 mencetak 28.259999999999998. Keempat slide bergambar dek
ini memakai layout `.cols.wide` (gambar kiri 2/3, teks kanan 1/3), sama
seperti Pertemuan 11, atas permintaan pengguna ("apply the same
side-by-side layout to pertemuan 10").

**Pengecualian sengaja di Pertemuan 13 dan 14**: kedua dek GUI direvisi total
atas permintaan eksplisit pengguna ("explain step by step regarding the Swing
component, how to manipulate the properties ... don't include the Bank Mini
case into the learning materials"). Dek ini generik tanpa Bagian Bank Mini;
studi kasusnya form pendaftaran mahasiswa (`RegistrationFrame`, kode sumber
terverifikasi di `assets/swing-src/registration-v1` dan `registration-v2`).
Jobsheet 13 dan 14 memakai Bank Mini sebagai contoh terpandu lalu meminta
mahasiswa membangun layar studi kasusnya sendiri (lihat [[jobsheets]]); kode
`code-src` dan checkpoint tidak berubah, supaya Pertemuan 15 aman.
**Resep per komponen** (dipakai berulang untuk setiap komponen, jangan
dihapus saat revisi): kenali, tambahkan dari Palette, atur properti lewat
panel Properties, lihat baris yang ditulis NetBeans, tulis sendiri lewat kode
(setter dan getter), telusuri. Setiap komponen punya tabel properti (properti,
cara mengubah, cara membaca). Pertemuan 13: jendela dan `JFrame`, ruang kerja
Matisse, panel Properties, `JLabel`, `JTextField`, `JTextArea`,
`JPasswordField`, `JButton`, form pendaftaran v1. Pertemuan 14: `JCheckBox`,
`JRadioButton` + `ButtonGroup`, `JComboBox`, `JList`, `JTable` +
`DefaultTableModel`, baris terpilih, `JOptionPane`, `JDialog`, validasi.
**Tata letak sengaja hanya perbandingan** (permintaan pengguna: "just compare
layouting with/without netbeans"): satu slide layout manager, satu slide
menata dengan kode, satu dengan Matisse, tabel perbandingan, dan kapan
memilih yang mana; jangan menambah tur `BorderLayout`/`FlowLayout`/
`GridLayout`. Gambar komponen adalah render Swing asli (bukan mock-up), dibuat
`scripts/render-swing.sh`. Dek ini 57 slide (di atas kisaran 48-55, sengaja,
karena tiap komponen punya slide sendiri); penutupnya BUKAN "Diskusi" dan BUKAN "Tugas" individual, melainkan **tugas
kelompok berkelanjutan: prototipe Swing untuk produk PBL kelompok** (permintaan
pengguna: "design the swing according the PBL project case in group"). Dua
slide per dek: Pertemuan 13 berisi ringkasan tugas dan Tahap 1 (layar dasar),
Pertemuan 14 berisi Tahap 2 (pilihan, tabel, validasi) dan Pengumpulan plus
kriteria. Hasil hanya prototipe NetBeans yang bisa dijalankan plus screenshot
(tanpa dokumen rancangan terpisah), tiap anggota memegang minimal satu layar,
tanpa menyebut git. Produk PBL TI Semester 3 berbasis web, jadi prototipe
Swing-nya hanya layar-layar utama tanpa database dan tanpa logika bisnis.

**Pengecualian sengaja di Pertemuan 15**: mengikuti Pertemuan 13 dan 14, dek
ini generik tanpa Bank Mini (keputusan pengguna): form pendaftaran mahasiswa
yang sama kini disimpan ke SQLite dan diberi login. Pembagian sesi **tiga
database, satu login**: (1) persistensi, SQL, koneksi; (2) `PreparedStatement`,
`ResultSet`, SQL injection, `StudentRepository`; (3) `UPDATE`/`DELETE`,
`JTable`, `SQLException`, lalu singkat versi Apache Commons DbUtils (dipakai
jobsheet); (4) hash password dan `LoginFrame`. **JDBC polos diajarkan lebih
dulu, DbUtils menyusul**; jangan hapus slide JDBC polos demi DbUtils.
Peringatan SHA-256 hanya untuk latihan (bcrypt/Argon2/PBKDF2) wajib ada.
Seluruh cuplikan berasal dari proyek Maven teruji `assets/jdbc-src/` (jalankan
`mvn -q compile exec:java` di sana setelah mengubah kode slide). Penutup:
tugas kelompok PBL tahap 3 (dua slide), bukan "Diskusi". Atas permintaan
pengguna ada tujuh slide **mesin database lain (MySQL/MariaDB dan
PostgreSQL)** di akhir Bagian 3 (dependency, URL, repository yang sama, SQL
yang berbeda, pesan gagal terhubung, password tidak di kode); karena itu dek
ini menjadi 68 slide. Tipe tabel memakai `VARCHAR` agar SQL yang sama jalan di ketiga
mesin. Versi driver, perbedaan SQL, dan pesan error sudah diuji lewat
`id.ac.polinema.EngineDemo` terhadap server sungguhan (container MySQL 8.4,
PostgreSQL 17, MariaDB 10.11); uji ulang bila versi diganti. Data
mahasiswa tidak pernah dihapus: `StudentRepository` memakai
`deactivate(nim)` yang mengubah column `status` menjadi `Inactive` (soft
delete, satu slide khusus), button-nya **Deactivate**, dan ilustrasi tidak
memuat delete. `DELETE` hanya dikenalkan sebagai SQL command dengan table
lain, dan tugas PBL mewajibkan update atau deactivate, bukan delete. Dek
ini 69 slide.

## Bahaya tersembunyi di kelas `divider`

Blok CSS `section.divider h1` mengatur warna putih, tapi aturan global
`h2 { color: #1d4ed8; }` (biru) tetap berlaku untuk subjudul `## ...` di
slide divider kecuali ditimpa eksplisit dengan `section.divider h2 {
color: #bfdbfe; }`. Tanpa override ini, subjudul jadi TIDAK TERLIHAT
karena warnanya sama persis dengan latar belakang biru slide divider (bug
nyata yang lolos dari verifikasi render-per-halaman sebelumnya, karena
teks yang hilang akibat warna sama dengan latar tidak terlihat seperti
kesalahan struktural saat sekilas dipindai). Pastikan blok CSS ini selalu
ikut disalin ke setiap deck baru.

## Bahaya tersembunyi sintaks ukuran gambar: Marp vs jobsheet berbeda

Marp mengatur ukuran gambar lewat prefix di dalam teks alt, `![h:300
keterangan](...)`, SEDANGKAN jobsheet (Pandoc) memakainya lewat suffix
setelah kurung, `![keterangan](...){width=70%}`. Menulis sintaks jobsheet
di file slide (mis. `![keterangan](...){h:300}`) tidak menghasilkan galat
apa pun, `{h:300}` hanya tercetak sebagai teks harfiah tepat di bawah
gambar (bug nyata yang lolos hingga verifikasi page-by-page). Selalu
double-check sintaks sesuai jenis file yang sedang diedit, terutama saat
menyalin satu gambar UML yang dipakai bersama slide dan jobsheet. Lihat
juga [[pipeline]] untuk gotcha ukuran gambar lainnya (rasio font-ke-viewBox,
overflow gambar penuh-lebar).

## Verifikasi

Setiap dek baru/revisi diverifikasi lewat render per-halaman sungguhan
(PDF -> gambar per halaman), bukan hanya membaca markdown-nya: berulang
kali bug (subjudul tak terlihat, sintaks ukuran gambar salah, gambar
meluber, teks terklip) baru ketahuan lewat pemeriksaan visual ini.
