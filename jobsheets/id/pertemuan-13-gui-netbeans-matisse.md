# Jobsheet Praktikum: Pertemuan 13
## GUI dengan NetBeans Matisse (Bagian 1)

| | |
|---|---|
| **Mata Kuliah** | Praktikum Pemrograman Berbasis Objek (RTI253008) |
| **Pertemuan** | 13 (Minggu 13) |
| **Durasi** | 1 &times; 4 &times; 50' praktikum; 1 &times; 1 &times; 50' tugas/laporan mandiri |

## A. Capaian Praktikum

Setelah menyelesaikan jobsheet ini, mahasiswa mampu:

1. Mengorganisasikan kelas Bank Mini yang sudah ada ke dalam subpaket `model`, `repository`, dan `ui` di dalam proyek Maven.
2. Menambahkan komponen Swing (`JScrollPane`, `JTable`, `JButton`) dari Palette NetBeans Matisse dan mengatur propertinya lewat panel Properties.
3. Membaca baris kode yang ditulis NetBeans untuk sebuah properti, lalu menuliskan perubahan yang sama lewat kode di luar blok Generated Code.
4. Menghubungkan komponen GUI ke kelas bisnis (`Bank`, `AccountRepository`) yang sudah dibangun sejak pertemuan-pertemuan sebelumnya, tanpa mengubah satu baris pun logikanya.

## B. Persiapan dan Prasyarat

- **Alat**: JDK 17 atau lebih baru, NetBeans (editor utama, sudah menyertakan dukungan Maven dan GUI Builder/Matisse secara bawaan).
- **Proyek**: mulai pertemuan ini, Bank Mini beralih dari proyek `javac`/`java` polos menjadi proyek **Maven**. Buat proyek baru: **File > New Project > Java with Maven > Java Application**, beri nama `bank-mini`, Group Id `id.ac.polinema`.
- **Verifikasi cepat** sebelum memulai:
  ```bash
  java -version
  mvn -version
  ```
  Apabila keduanya menampilkan nomor versi tanpa galat, proses dapat dilanjutkan.

> **Tanpa NetBeans?** Langkah 1 (reorganisasi paket) tetap bisa diikuti dengan editor teks biasa dan Maven baris perintah:
> ```bash
> mvn -q compile exec:java
> ```
> Langkah 2 (desain GUI dengan Matisse) membutuhkan NetBeans, karena GUI Builder adalah fitur bawaan NetBeans yang tidak punya padanan baris perintah. Mahasiswa tanpa NetBeans dapat langsung memakai berkas `BankMiniFrame.java` hasil jadi dari checkpoint (lengkap tanpa `.form`) dan mengompilasinya dengan `mvn -q compile exec:java`; checkpoint dan tampilan GUI yang dihasilkan tetap sama persis.

## C. Langkah Kerja

### Langkah 1: Reorganisasi Paket model/repository/ui

**Tujuan langkah ini:** mengelompokkan kelas Bank Mini menurut perannya supaya proyek tetap tertata ketika kelas GUI mulai ditambahkan.

> **Konsep Singkat: Paket (`package`).** Paket mengelompokkan kelas menurut perannya, seperti folder mengelompokkan berkas, dan nama paket mengikuti struktur folder: kelas di `id.ac.polinema.model` berada di folder `id/ac/polinema/model`. Memindahkan sebuah kelas ke paket lain menuntut dua hal. Pertama, baris `package` di berkas itu harus diperbarui. Kedua, kelas lain dari paket yang berbeda yang memakainya harus diberi `import`. Bila salah satunya terlewat, compiler menampilkan error `package ... does not exist` atau `cannot find symbol`.

Sejauh ini, seluruh kelas Bank Mini berada langsung di paket `id.ac.polinema`. Seiring proyek bertambah besar dengan tambahan antarmuka GUI, kelas-kelas ini dikelompokkan menurut perannya: `id.ac.polinema.model` untuk kelas data dan aturan bisnis inti (`Account` dan turunannya, `Customer`, `Transaction`, exception, interface), `id.ac.polinema.repository` untuk kelas penyimpanan data (`AccountRepository`, `InMemoryAccountRepository`), sementara `Bank` dan `Main` tetap di paket induk `id.ac.polinema` sebagai penghubung antar lapisan. Paket `id.ac.polinema.ui` disiapkan untuk kelas antarmuka GUI yang akan dibangun pada Langkah 2.

Pindahkan setiap berkas ke paket barunya (klik kanan `src/main/java` > **New > Java Package**, lalu pindahkan berkas lewat drag-and-drop di jendela Projects), perbarui deklarasi `package` di baris pertama tiap berkas, dan tambahkan `import` untuk kelas yang kini berasal dari paket berbeda:

![Bank.java dengan import lintas paket model dan repository](../assets/code/pertemuan-13/p13-01-bank.png){width=68%}

![Account.java dengan package model](../assets/code/pertemuan-13/p13-01-account.png){width=55%}

`Bank` juga mendapat method baru, `getAllAccounts()`, mengembalikan seluruh rekening tanpa mencetaknya, sebab GUI pada Langkah 2 butuh data mentahnya, bukan teks tercetak di konsol:

![Bank.java dengan method getAllAccounts](../assets/code/pertemuan-13/p13-01-bank-getall.png){width=60%}

> ✅ **Checkpoint:** setelah seluruh berkas dipindah dan `import`-nya diperbaiki, jalankan **Run Project** (F6). Output tetap identik dengan sebelumnya, dari topik SOLID Principle dan Collections (baris `Withdrawal failed`, `Withdrawal succeeded`, `interest applied`, `monthly fee`, dan riwayat transaksi A003).

> ⚠️ **Jika gagal:** apabila muncul galat `package id.ac.polinema does not exist` atau `cannot find symbol`, periksa apakah setiap berkas yang dipindah sudah diperbarui deklarasi `package`-nya sesuai lokasi barunya, dan apakah kelas yang dipakai lintas paket sudah di-`import`.

### Langkah 2: BankMiniFrame, Daftar Rekening dengan Matisse

**Tujuan langkah ini:** menyusun jendela pertama Bank Mini dengan Matisse, sambil berlatih resep yang sama untuk setiap komponen: tambahkan dari Palette, atur properti lewat panel Properties, baca baris yang ditulis NetBeans, lalu tulis perubahan yang sama lewat kode.

> **Konsep Singkat: GUI Builder (Matisse) dan Panel Properties.** Menulis komponen dan tata letaknya lewat kode itu merepotkan untuk form yang besar. NetBeans menyediakan GUI Builder (Matisse): komponen ditambahkan dengan klik dari **Palette**, nilainya diatur di panel **Properties**, dan NetBeans menuliskan kode Java-nya di blok abu-abu **Generated Code** di dalam `initComponents()`. Setiap baris yang kamu ubah di panel menjadi satu pemanggilan setter, misalnya properti `text` menjadi `setText(...)`. Blok itu ditulis ulang setiap kali desain berubah, sehingga kode milikmu sendiri selalu ditulis di luar blok tersebut.

> **Konsep Singkat: Merencanakan Tampilan Sebelum Membangunnya.** Sebelum menyeret komponen, buat sketsa kasar: komponen apa saja yang dibutuhkan dan di mana letaknya. Untuk `BankMiniFrame` pada langkah ini, sketsanya sesederhana:
> ```
> [ Tabel: Account Number | Owner | Balance ]
>                                  [ Refresh ]
> ```
> Sketsa cukup menjawab dua hal: komponen apa (tabel untuk daftar data, tombol untuk aksi) dan di mana letaknya (tombol di bawah tabel).

**2.1 Form dan tabel**


1. Klik kanan paket `id.ac.polinema.ui` > **New > Other... > Swing GUI Forms > JFrame Form**. Beri nama kelas `BankMiniFrame`.
2. NetBeans membuka `BankMiniFrame` dalam mode **Design**. Dari panel **Palette**, kelompok **Swing Containers**, seret komponen **Scroll Pane** ke atas form.
3. Dari kelompok **Swing Controls**, seret komponen **Table** ke DALAM Scroll Pane yang baru ditambahkan.
4. Klik kanan tabel > **Table Contents...**. Hapus kolom bawaan, lalu tambahkan tiga kolom bertipe `Object`: `Account Number`, `Owner`, `Balance`. Kosongkan baris datanya (0 baris), sebab tabel akan diisi lewat kode.
5. Klik kanan Scroll Pane dan tabel masing-masing, pilih **Change Variable Name...**, lalu beri nama `accountScrollPane` dan `accountTable`.

Properti yang diatur pada langkah ini:

| Komponen | Properti | Nilai |
|---|---|---|
| accountTable | model | tiga kolom, nol baris |
| accountTable | nama variabel | `accountTable` |
| accountScrollPane | nama variabel | `accountScrollPane` |

**Lihat kodenya:** buka tab **Source** dan cari `initComponents()`. Kolom yang kamu atur lewat Table Contents kini menjadi satu baris `accountTable.setModel(new DefaultTableModel(...))` di blok abu-abu. Cukup dibaca, jangan diedit.

> ✅ **Checkpoint (desain):** tab **Design** menampilkan tabel kosong dengan tiga kolom.

**2.2 Tombol Refresh dan propertinya**


1. Dari kelompok **Swing Controls**, seret komponen **Button** ke bawah Scroll Pane.
2. Pada panel **Properties** tombol itu, ubah properti **text** menjadi `Refresh`.
3. Klik kanan tombol, pilih **Change Variable Name...**, lalu beri nama `refreshButton`.

| Komponen | Properti | Nilai |
|---|---|---|
| refreshButton | text | `Refresh` |
| refreshButton | nama variabel | `refreshButton` |

**Lihat kodenya:** di blok Generated Code ada baris `refreshButton.setText("Refresh");`. Panel Properties dan baris kode ini adalah dua jalan menuju hasil yang sama.

**Tulis sendiri (percobaan):** di constructor `BankMiniFrame`, SETELAH pemanggilan `initComponents()`, tambahkan dua baris berikut. Keduanya mengatur properti yang tidak diubah lewat panel:

```
refreshButton.setToolTipText("Reload the account list");
refreshButton.setMnemonic('R');
```

Kedua baris ini hanya percobaan dan tidak ikut dalam checkpoint; boleh dibiarkan atau dihapus. Pada Checkpoint nanti, arahkan kursor ke tombol dan tekan Alt+R untuk melihat efeknya.

> ✅ **Checkpoint (desain):** tab **Design** menampilkan tombol **Refresh** di bawah tabel.

**2.3 Method handler dan data**


Klik ganda tombol **Refresh** di Design view. NetBeans membuka tab **Source** dan membuatkan method kosong `refreshButtonActionPerformed`.

Isi method yang dibuatkan NetBeans, ditambah beberapa method dan field pendukung, semuanya di tab **Source** (di luar blok kode abu-abu yang dijaga NetBeans):

![BankMiniFrame.java, field bank dan constructor](../assets/code/pertemuan-13/p13-02-bankminiframe-constructor.png){width=60%}

![BankMiniFrame.java, method seedSampleAccounts dan loadAccounts](../assets/code/pertemuan-13/p13-02-bankminiframe-seedload.png){width=68%}

![BankMiniFrame.java, refreshButtonActionPerformed](../assets/code/pertemuan-13/p13-02-bankminiframe-handler.png){width=60%}

**Mengapa demikian?** `JTable` hanya menampilkan data dari modelnya (`DefaultTableModel`). Karena itu `loadAccounts()` mengosongkan model, lalu menambahkan satu baris untuk tiap rekening; tabel menggambar ulang dirinya dari model itu.

Perbarui `Main.java` supaya menjalankan `BankMiniFrame`, bukan lagi mencetak ke konsol:

![Main.java menjalankan BankMiniFrame](../assets/code/pertemuan-13/p13-02-main.png){width=68%}

**Output yang diharapkan:**

```
Jendela BankMiniFrame muncul dengan dua baris:
A001 | Nadia | 500000.0
A002 | Sari  | 200000.0
```

![Tampilan BankMiniFrame setelah dijalankan, menampilkan dua rekening contoh](../assets/screenshots/pertemuan-13/p13-account-list.png){width=60%}

> ✅ **Checkpoint:** jalankan **Run Project** (F6). Jendela `BankMiniFrame` muncul menampilkan tabel berisi dua rekening contoh (A001 - Nadia - 500000.0, A002 - Sari - 200000.0). Menekan tombol **Refresh** tidak mengubah apa pun untuk saat ini (belum ada cara menambah rekening baru lewat GUI), tetapi tidak menampilkan error.

> ⚠️ **Jika gagal:** apabila tabel tampil kosong, periksa apakah `loadAccounts()` benar-benar dipanggil di constructor SETELAH `seedSampleAccounts()`, dan apakah `accountTable.getModel()` di-cast ke `DefaultTableModel` (bukan `TableModel` biasa, yang tidak memiliki method `addRow`/`setRowCount`). Apabila baris yang kamu tambahkan di dalam blok `initComponents()` hilang setelah mengubah desain, pindahkan baris itu ke constructor.

## D. Tugas dan Hasil Kerja

Kumpulkan hal berikut sesuai format yang diminta Dosen:

- Screenshot jendela `BankMiniFrame` setelah Langkah 2 dijalankan.
- **Tugas mandiri:**
  1. Tambahkan satu kolom baru pada tabel, **Type**, menampilkan `"Savings"` atau `"Checking"` sesuai jenis rekening (gunakan `instanceof` seperti dipelajari pada topik Polimorfisme dan Exception Handling).
  2. Latihan properti: (a) atur properti `toolTipText` pada `refreshButton` lewat panel Properties, lalu temukan baris yang ditulis NetBeans di blok Generated Code; (b) lewat kode di constructor, ubah tinggi baris tabel menjadi 28 piksel dengan `accountTable.setRowHeight(28);`. Jelaskan mengapa baris pada (b) tidak ditulis di dalam `initComponents()`.
  3. Jawab secara singkat (2-3 kalimat untuk masing-masing pertanyaan):
     - (a) mengapa `Bank.getAllAccounts()` mengembalikan `Collection<Account>`, bukan langsung mencetaknya seperti `printAllAccounts()`?
     - (b) Apa yang akan terjadi pada kode `BankMiniFrame` apabila `InMemoryAccountRepository` suatu hari diganti implementasi lain (mis. tersambung ke database)? Kaitkan jawabanmu dengan Dependency Inversion Principle yang dipelajari pada topik SOLID Principle dan Collections.

## E. Kriteria Penilaian

| Komponen | Bobot | Kriteria Lengkap (100%) | Kriteria Minimum |
|---|---:|---|---|
| Langkah kerja tuntas | 40% | Seluruh langkah dijalankan dan berfungsi | Sebagian besar langkah selesai, hasil akhir berjalan |
| Checkpoint terverifikasi | 35% | Semua checkpoint tercapai dan dibuktikan (screenshot) | Sebagian checkpoint terbukti |
| Tugas mandiri | 25% | Kolom Type benar dan jawaban konsep tepat | Sebagian tugas selesai meski jawaban belum lengkap |
