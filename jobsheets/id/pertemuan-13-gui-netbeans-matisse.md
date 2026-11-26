# Jobsheet Praktikum: Pertemuan 13
## GUI dengan NetBeans Matisse (Bagian 1)

| | |
|---|---|
| **Mata Kuliah** | Praktikum Pemrograman Berbasis Objek (RTI253008) |
| **Pertemuan** | 13 (Minggu 13) |
| **Durasi** | 1 &times; 4 &times; 50' praktikum; 1 &times; 1 &times; 50' tugas/laporan mandiri |

## A. Capaian Praktikum

Setelah menyelesaikan jobsheet ini, mahasiswa mampu:

1. Merancang dan membangun layar GUI untuk studi kasusnya sendiri memakai NetBeans Matisse.
2. Menambahkan `JLabel`, `JTextField`, `JTextArea`, `JPasswordField`, dan `JButton`, lalu mengatur propertinya lewat panel Properties dan lewat kode.
3. Menulis handler tombol yang membaca isian pengguna dan menampilkan hasilnya.
4. Menerapkan setiap teknik yang dicontohkan pada Bank Mini ke studi kasus sendiri.

## B. Persiapan dan Prasyarat

- **Alat**: JDK 17 atau lebih baru, NetBeans (editor utama, sudah menyertakan dukungan Maven dan GUI Builder/Matisse secara bawaan).
- **Dua proyek Maven**: `bank-mini` sebagai contoh terpandu (mulai pertemuan ini, Bank Mini beralih dari proyek `javac`/`java` polos menjadi proyek **Maven**), dan satu proyek milikmu sendiri untuk studi kasusmu. Buat keduanya lewat **File > New Project > Java with Maven > Java Application** dengan Group Id `id.ac.polinema`.
- **Kartu studi kasus**: isi sebelum praktikum. Studi kasus yang disarankan adalah layar yang menjadi bagianmu pada produk PBL kelompok (sama dengan tugas kelompok di akhir slide). Kasus nyata lain juga boleh.

| Isian | Contoh (Bank Mini) | Studi kasusmu |
|-----------------------|-----------------------------|---------------------------------|
| Produk | aplikasi rekening bank | |
| Layar yang dibuat | daftar rekening, data nasabah | |
| Data diisi atau ditampilkan | pemilik, PIN, catatan | |
| Aksi (tombol) | Refresh, Save | |

- **Verifikasi cepat** sebelum memulai:
  ```bash
  java -version
  mvn -version
  ```
  Apabila keduanya menampilkan nomor versi tanpa error, proses dapat dilanjutkan.

> **Tanpa NetBeans?** Langkah 1 (paket) tetap bisa diikuti dengan editor teks biasa dan Maven baris perintah:
> ```bash
> mvn -q compile exec:java
> ```
> Langkah 2 dan 3 memakai Matisse, fitur bawaan NetBeans yang tidak punya padanan baris perintah. Gunakan komputer laboratorium bila NetBeans belum terpasang.

## C. Langkah Kerja

Setiap langkah berisi **contoh terpandu** pada Bank Mini, lalu **giliranmu** pada studi kasus sendiri. Contoh terpandu cukup sampai berjalan; sebagian besar waktu dipakai untuk layarmu sendiri.

| Langkah | Materi slide Pertemuan 13 | Komponen utama | Waktu |
|---|---|---|---|
| 1. Paket | (pengantar proyek) | paket dan proyek Maven | 30' |
| 2. Jendela dan tombol | Bagian 1 dan 2 | `JFrame`, `JButton`, Properties | 70' |
| 3. Komponen input | Bagian 3 dan 4 | `JLabel`, `JTextField`, `JTextArea`, `JPasswordField` | 100' |

### Langkah 1: Paket model/repository/ui

**Tujuan langkah ini:** mengelompokkan kelas menurut perannya supaya proyek tetap tertata ketika kelas GUI mulai ditambahkan.

> **Konsep Singkat: Paket (`package`).** Paket mengelompokkan kelas menurut perannya, seperti folder mengelompokkan berkas, dan nama paket mengikuti struktur folder: kelas di `id.ac.polinema.model` berada di folder `id/ac/polinema/model`. Memindahkan sebuah kelas ke paket lain menuntut dua hal. Pertama, baris `package` di berkas itu harus diperbarui. Kedua, kelas lain dari paket yang berbeda yang memakainya harus diberi `import`. Bila salah satunya terlewat, compiler menampilkan error `package ... does not exist` atau `cannot find symbol`.

**Contoh terpandu: Bank Mini**

Sejauh ini, seluruh kelas Bank Mini berada langsung di paket `id.ac.polinema`. Kelas-kelas ini dikelompokkan menjadi `id.ac.polinema.model` untuk kelas data dan aturan bisnis inti (`Account` dan turunannya, `Customer`, `Transaction`, exception, interface), dan `id.ac.polinema.repository` untuk penyimpanan data (`AccountRepository`, `InMemoryAccountRepository`). `Bank` dan `Main` tetap di paket induk `id.ac.polinema`, sedangkan paket `id.ac.polinema.ui` disiapkan untuk kelas GUI.

Pindahkan setiap berkas ke paket barunya (klik kanan `src/main/java` > **New > Java Package**, lalu pindahkan berkas lewat drag-and-drop di jendela Projects), perbarui deklarasi `package` di baris pertama tiap berkas, dan tambahkan `import` untuk kelas yang kini berasal dari paket berbeda:

![Bank.java dengan import lintas paket model dan repository](../assets/code/pertemuan-13/p13-01-bank.png){width=68%}

![Account.java dengan package model](../assets/code/pertemuan-13/p13-01-account.png){width=55%}

`Bank` juga mendapat method baru, `getAllAccounts()`, yang mengembalikan seluruh rekening tanpa mencetaknya, sebab GUI pada Langkah 2 membutuhkan data mentahnya:

![Bank.java dengan method getAllAccounts](../assets/code/pertemuan-13/p13-01-bank-getall.png){width=60%}

> ✅ **Checkpoint:** jalankan **Run Project** (F6). Output tetap identik dengan sebelumnya, dari topik SOLID Principle dan Collections (baris `Withdrawal failed`, `Withdrawal succeeded`, `interest applied`, `monthly fee`, dan riwayat transaksi A003).

> ⚠️ **Jika gagal:** apabila muncul error `package id.ac.polinema does not exist` atau `cannot find symbol`, periksa apakah setiap berkas yang dipindah sudah diperbarui deklarasi `package`-nya, dan apakah kelas yang dipakai lintas paket sudah di-`import`.

**Giliranmu**

1. Buka proyek studi kasusmu.
2. Buat paket `id.ac.polinema.ui` untuk kelas layar. Bila sudah punya kelas data, letakkan di `id.ac.polinema.model`.
3. Tulis di Kartu Studi Kasus layar mana yang akan kamu buat hari ini.

**Daftar periksa:**

- [ ] Proyek studi kasus dibuat dengan Maven dan bisa dijalankan.
- [ ] Paket `ui` sudah ada di proyekmu.

### Langkah 2: Jendela, Tombol, dan Panel Properties

**Konsep dari slide:** Pertemuan 13, Bagian 1 (jendela dan event) dan Bagian 2 (Matisse dan panel Properties).

**Tujuan langkah ini:** menyusun satu jendela dengan Matisse dan berlatih resep untuk setiap komponen: tambahkan dari Palette, atur properti lewat panel Properties, baca baris yang ditulis NetBeans, lalu tulis perubahan yang sama lewat kode.

> **Konsep Singkat: Tabel Sebagai Pratinjau.** Contoh Bank Mini menampilkan daftar rekening dengan `JTable`. Komponen ini dibahas tuntas pada Pertemuan 14; hari ini cukup ikuti langkahnya. Tabel hanya menampilkan data dari modelnya, sehingga kode mengisi model itu baris demi baris.

**Contoh terpandu: BankMiniFrame**

Sketsa tampilannya: tabel `Account Number | Owner | Balance` di atas, satu tombol **Refresh** di bawah.

1. Klik kanan paket `id.ac.polinema.ui` > **New > Other... > Swing GUI Forms > JFrame Form**. Beri nama `BankMiniFrame`.
2. Dari **Palette** > **Swing Containers**, seret **Scroll Pane** ke form, lalu seret **Table** dari **Swing Controls** ke DALAM Scroll Pane itu.
3. Klik kanan tabel > **Table Contents...**. Hapus kolom bawaan, tambahkan tiga kolom bertipe `Object`: `Account Number`, `Owner`, `Balance`, dengan 0 baris.
4. Seret **Button** ke bawah Scroll Pane, lalu pada panel **Properties** ubah **text** menjadi `Refresh`.
5. Klik kanan tiap komponen > **Change Variable Name...**: `accountScrollPane`, `accountTable`, `refreshButton`.

| Komponen | Properti | Nilai |
|---|---|---|
| accountTable | model | tiga kolom, nol baris |
| refreshButton | text | `Refresh` |

**Lihat kodenya:** buka tab **Source** dan cari `initComponents()`. Pengaturanmu menjadi baris seperti `refreshButton.setText("Refresh");` di blok abu-abu. Cukup dibaca, jangan diedit.

**Tulis sendiri:** klik ganda tombol **Refresh** untuk membuat handler, lalu isi constructor, method pendukung, dan handler berikut (di luar blok abu-abu):

![BankMiniFrame.java, field bank dan constructor](../assets/code/pertemuan-13/p13-02-bankminiframe-constructor.png){width=60%}

![BankMiniFrame.java, method seedSampleAccounts dan loadAccounts](../assets/code/pertemuan-13/p13-02-bankminiframe-seedload.png){width=68%}

![BankMiniFrame.java, refreshButtonActionPerformed](../assets/code/pertemuan-13/p13-02-bankminiframe-handler.png){width=60%}

Perbarui `Main.java` supaya menjalankan `BankMiniFrame`:

![Main.java menjalankan BankMiniFrame](../assets/code/pertemuan-13/p13-02-main.png){width=68%}

Terakhir, atur properti jendela dan tombol lewat kode. Tambahkan baris berikut di constructor, SETELAH `initComponents()` (baris-baris lain tetap dipertahankan):

![Contoh pengaturan properti jendela dan tombol di constructor](../assets/code/pertemuan-13/p13-contoh-window.png){width=68%}

**Output yang diharapkan:**

```
Jendela berjudul "Bank Mini" muncul di tengah layar, tidak bisa diubah ukurannya,
berisi dua baris:
A001 | Nadia | 500000.0
A002 | Sari  | 200000.0
Kursor di atas tombol Refresh menampilkan "Reload the account list".
```

![Tampilan BankMiniFrame setelah dijalankan, menampilkan dua rekening contoh](../assets/screenshots/pertemuan-13/p13-account-list.png){width=50%}

> ✅ **Checkpoint:** **Run Project** (F6) menampilkan jendela sesuai output di atas, dan Alt+R memicu tombol **Refresh**.

> ⚠️ **Jika gagal:** tabel kosong berarti `loadAccounts()` belum dipanggil setelah `seedSampleAccounts()`, atau model tidak di-cast ke `DefaultTableModel`. Baris yang kamu tulis di dalam `initComponents()` akan hilang saat desain diubah, jadi pindahkan ke constructor.

**Giliranmu**

1. Klik kanan paket `ui` di proyekmu > **New > JFrame Form**, beri nama sesuai layarmu (misalnya `BookingFrame`).
2. Lewat panel Properties atur **title**, lalu lewat constructor atur `setResizable(false)` dan `setLocationRelativeTo(null)`.
3. Tambahkan satu **Button** yang sesuai aksi layarmu. Atur **text** dan **toolTipText** lewat panel, dan `setMnemonic(...)` lewat kode.
4. Klik ganda tombol itu, lalu tulis satu baris di handler yang mengubah teks sebuah `JLabel`.

**Daftar periksa:**

- [ ] Judul jendela sesuai studi kasus dan jendela muncul di tengah layar.
- [ ] Nama variabel jelas, bukan `jButton1`.
- [ ] Minimal satu properti diatur lewat panel dan satu lewat kode.
- [ ] Menekan tombol menghasilkan perubahan yang terlihat.

### Langkah 3: Komponen Input

**Konsep dari slide:** Pertemuan 13, Bagian 3 (label, kolom teks, tombol) dan Bagian 4 (membangun form).

**Tujuan langkah ini:** membuat layar pengisian data yang memakai `JLabel`, `JTextField`, `JTextArea`, dan `JPasswordField`, lalu membaca isiannya.

**Contoh terpandu: formulir latihan data nasabah**

1. Di paket `id.ac.polinema.ui` proyek `bank-mini`, buat **JFrame Form** bernama `CustomerPracticeForm`. Form ini hanya latihan dan tidak dipakai pertemuan berikutnya.
2. Seret dari Palette: tiga **Label**, satu **Text Field**, satu **Text Area** (NetBeans membungkusnya dengan Scroll Pane), satu **Password Field**, satu **Button**, dan satu **Label** untuk hasil.
3. Atur properti dan nama variabel:

| Komponen | Nama variabel | Properti |
|---|---|---|
| Label | (bebas) | text `Owner:`, `Note:`, `PIN:` |
| Text Field | `nameField` | columns `20` |
| Text Area | `noteArea` | rows `4`, columns `20` |
| Password Field | `pinField` | columns `10` |
| Button | `saveButton` | text `Save` |
| Label hasil | `resultLabel` | text (satu spasi) |

4. Atur properti sisanya lewat kode di constructor, setelah `initComponents()`:

![Contoh pengaturan properti komponen input di constructor](../assets/code/pertemuan-13/p13-contoh-inputs.png){width=62%}

5. Klik ganda **Save** dan isi handlernya:

![Contoh handler tombol Save yang membaca tiga komponen input](../assets/code/pertemuan-13/p13-contoh-save.png){width=80%}

**Mengapa demikian?** `getText().trim()` membuang spasi di kedua ujung, sehingga kolom yang hanya berisi spasi dianggap kosong. Isi `JPasswordField` diambil lewat `getPassword()` (berupa `char[]`), bukan `getText()`.

> ✅ **Checkpoint:** klik kanan `CustomerPracticeForm` > **Run File** (Shift+F6). Isi pemilik `Nadia` dan PIN `1234`, lalu klik **Save**: label menampilkan `Saved: Nadia (4 PIN digits)`. Kosongkan pemilik, klik **Save**: label menampilkan `Owner name is required.`

> ⚠️ **Jika gagal:** `NullPointerException` saat dijalankan berarti baris properti ditulis sebelum `initComponents()`. Karakter PIN yang terlihat jelas berarti komponen yang dipakai Text Field, bukan Password Field.

**Giliranmu**

1. Tambahkan komponen ke layarmu sesuai data pada Kartu Studi Kasus: minimal dua `JTextField`, satu `JTextArea`, dan satu `JPasswordField` bila ada data rahasia (bila tidak ada, buat satu layar login sederhana).
2. Beri setiap isian sebuah `JLabel` yang menjelaskannya, dan nama variabel yang jelas.
3. Atur `columns` lewat panel dan satu properti lain (misalnya `setToolTipText`) lewat kode.
4. Tulis handler yang membaca semua isian, menolak isian wajib yang kosong, dan menampilkan ringkasan di sebuah label.

**Daftar periksa:**

- [ ] Setiap isian punya label dan nama variabel yang jelas.
- [ ] Komponen yang dipakai sesuai jenis datanya.
- [ ] Minimal satu properti diatur lewat panel dan satu lewat kode, di luar blok abu-abu.
- [ ] Isian wajib yang kosong ditolak dengan pesan di label.
- [ ] Isian yang benar menampilkan ringkasan sesuai data yang diketik.

## D. Tugas dan Hasil Kerja

Kumpulkan hal berikut sesuai format yang diminta Dosen:

- Screenshot contoh terpandu: `BankMiniFrame` dan `CustomerPracticeForm` (hasil isian benar dan isian kosong).
- Proyek studi kasusmu (zip), beserta screenshot setiap layar.
- Kartu Studi Kasus yang sudah terisi dan seluruh daftar periksa yang tercentang.
- **Penjelasan singkat** (2 sampai 3 kalimat per pertanyaan):
  1. Mengapa kamu memilih komponen itu untuk tiap data pada layarmu?
  2. Sebutkan tiga properti yang kamu atur. Untuk masing-masing, mengapa lewat panel atau lewat kode?
  3. Isian mana yang wajib, dan apa yang terjadi bila dikosongkan?

Hasil jobsheet ini dapat langsung dipakai sebagai layar milikmu pada tugas kelompok prototipe Swing untuk produk PBL.

**Tantangan tambahan (tidak dinilai):** tambahkan kolom **Type** pada tabel `BankMiniFrame` yang menampilkan `"Savings"` atau `"Checking"` memakai `instanceof`.

## E. Kriteria Penilaian

| Komponen | Bobot | Kriteria Lengkap (100%) | Kriteria Minimum |
|---|---:|---|---|
| Contoh terpandu Bank Mini | 25% | Kedua jendela berjalan sesuai checkpoint | Satu jendela berjalan sesuai checkpoint |
| Layar studi kasus sendiri | 60% | Semua daftar periksa Langkah 2 dan 3 terpenuhi | Layar berjalan, sebagian daftar periksa terpenuhi |
| Penjelasan singkat | 15% | Ketiga jawaban tepat dan sesuai layar sendiri | Jawaban ada meski belum lengkap |
