# Jobsheet Praktikum: Pertemuan 14
## GUI dengan NetBeans Matisse (Bagian 2)

| | |
|---|---|
| **Mata Kuliah** | Praktikum Pemrograman Berbasis Objek (RTI253008) |
| **Pertemuan** | 14 (Minggu 14) |
| **Durasi** | 1 &times; 4 &times; 50' praktikum; 1 &times; 1 &times; 50' tugas/laporan mandiri |

## A. Capaian Praktikum

Setelah menyelesaikan jobsheet ini, mahasiswa mampu:

1. Melengkapi layar studi kasusnya sendiri dengan komponen pilihan, tabel atau daftar, dan dialog.
2. Menambahkan `JCheckBox`, `JRadioButton` dengan `ButtonGroup`, `JComboBox`, `JTable`, `JList`, dan `JDialog`, lalu membaca pilihan pengguna dari kode.
3. Mengaktifkan tombol aksi hanya saat sebuah baris dipilih, dan memvalidasi input dengan `JOptionPane` sebelum dipakai.
4. Membandingkan menata tampilan lewat NetBeans Matisse dengan menatanya lewat kode.

## B. Persiapan dan Prasyarat

- **Alat**: JDK 17 atau lebih baru, NetBeans.
- **Proyek**: lanjutkan dua proyek dari Pertemuan 13, yaitu `bank-mini` (contoh terpandu, dengan `BankMiniFrame` dan `CustomerPracticeForm`) dan proyek studi kasusmu.
- **Belum menyelesaikan Bank Mini?** Unduh starter Pertemuan 14 dari situs materi mata kuliah, lalu buka lewat **File > Open Project**.
- **Kartu studi kasus**: tambahkan baris berikut pada kartu dari Pertemuan 13.

| Isian | Contoh (Bank Mini) | Studi kasusmu |
|-----------------------|-----------------------------|---------------------------------|
| Pilihan terbatas | jenis rekening, notifikasi SMS | |
| Data banyak | daftar rekening, riwayat | |
| Aksi pada data terpilih | setor, tarik | |
| Isian yang harus divalidasi | pemilik, saldo awal | |

> **Tanpa NetBeans?** Langkah desain form dan dialog (memakai GUI Builder) membutuhkan NetBeans. Gunakan komputer laboratorium bila NetBeans belum terpasang. Contoh terpandu Bank Mini juga dapat dijalankan dari berkas `BankMiniFrame.java` dan `AddAccountDialog.java` hasil jadi dengan `mvn -q compile exec:java`.

## C. Langkah Kerja

Setiap langkah berisi **contoh terpandu** pada Bank Mini, lalu **giliranmu** pada studi kasus sendiri. Contoh terpandu cukup sampai berjalan; sebagian besar waktu dipakai untuk layarmu sendiri.

| Langkah | Materi slide Pertemuan 14 | Komponen utama | Waktu |
|---|---|---|---|
| 1. Pilihan dan dialog | Bagian 1 | `JComboBox`, `JCheckBox`, `JRadioButton`, `JDialog` | 70' |
| 2. Tabel dan daftar | Bagian 2 | `JTable`, `JList`, baris terpilih | 70' |
| 3. Tata letak | Bagian 3 | Matisse dan layout lewat kode | 25' |
| 4. Dialog dan validasi | Bagian 4 | `JOptionPane`, `try`/`catch` | 35' |

### Langkah 1: Komponen Pilihan dan Dialog Tambah Rekening

**Konsep dari slide:** Pertemuan 14, Bagian 1 (komponen pilihan) dan Bagian 4 (`JDialog`).

**Tujuan langkah ini:** menyediakan pilihan yang sah bagi pengguna dan membaca pilihan itu dari kode.

> **Konsep Singkat: `JDialog`, Jendela Modal.** `JFrame` cocok untuk jendela utama, tetapi kurang tepat untuk form sekali pakai seperti "tambah rekening": setelah selesai atau dibatalkan, jendelanya harus tertutup dan kendali kembali ke jendela pemanggil. `JDialog` dibuat untuk kebutuhan itu. Dialog modal (`true`) memblokir interaksi dengan jendela pemanggil selama dialog masih terbuka.

**Contoh terpandu A: dialog tambah rekening**

1. Klik kanan paket `id.ac.polinema.ui` > **New > Other... > Swing GUI Forms > JDialog Form**. Beri nama `AddAccountDialog`.
2. Dari **Swing Containers**, seret **Panel** ke form, beri nama `formPanel`, lalu **Set Layout > Grid Layout** dengan rows = 5, columns = 2, hgap dan vgap = 6.
3. Seret ke dalam `formPanel` secara berurutan: Label "Account Number:" dan Label `accountNumberValueLabel` (bukan Text Field, sebab nilainya dibangkitkan otomatis); Label "Owner:" dan Text Field `ownerField`; Label "Phone:" dan Text Field `phoneField`; Label "Type:" dan Combo Box `accountTypeCombo`; Label "Initial Balance:" dan Text Field `initialBalanceField`.
4. Pada **Properties** `accountTypeCombo`, buka editor properti **model** dan isi dua nilai: `Savings` dan `Checking`.
5. Seret **Panel** kedua di bawahnya, beri nama `buttonsPanel`, Grid Layout rows = 1, columns = 2, berisi tombol **Save** (`saveButton`) dan **Cancel** (`cancelButton`).
6. Klik ganda **Save** dan **Cancel** untuk membuat handlernya.

| Komponen | Properti | Nilai |
|---|---|---|
| accountNumberValueLabel | text | `A001` (nilai awal, diganti lewat kode) |
| accountTypeCombo | model | `Savings`, `Checking` |
| saveButton, cancelButton | text | `Save`, `Cancel` |

> ✅ **Checkpoint (desain):** tab **Design** menampilkan lima pasang label dan input, lalu tombol Save dan Cancel di bawahnya.

Di tab **Source**, ubah constructor agar menerima `Bank` dan selalu modal, lalu isi handlernya:

![AddAccountDialog.java, constructor](../assets/code/pertemuan-14/p14-01-addaccountdialog-constructor.png){width=68%}

![AddAccountDialog.java, saveButtonActionPerformed memvalidasi isian](../assets/code/pertemuan-14/p14-01-addaccountdialog-validate.png){width=72%}

![AddAccountDialog.java, saveButtonActionPerformed membuat dan menyimpan Account](../assets/code/pertemuan-14/p14-01-addaccountdialog-build.png){width=72%}

Nomor rekening selalu berasal dari `Bank.nextAccountNumber()` dan ditampilkan pada `JLabel`, sehingga pengguna tidak bisa mengetik nomor yang bentrok: error itu dicegah lewat desain.

Sambungkan dialog ke `BankMiniFrame`:

1. Di tab **Design** `BankMiniFrame`, seret **Panel** di bawah `accountScrollPane`, beri nama `buttonsPanel`, Grid Layout rows = 1, columns = 2.
2. Isi panel itu dengan tombol baru **Add Account...** (`addAccountButton`) dan pindahkan tombol **Refresh** ke dalamnya.
3. Klik ganda **Add Account...**, lalu isi method di tab **Source**:

![BankMiniFrame.java, field bank dan constructor](../assets/code/pertemuan-14/p14-01-bankminiframe-constructor.png){width=60%}

![BankMiniFrame.java, method seedSampleAccounts dan loadAccounts](../assets/code/pertemuan-14/p14-01-bankminiframe-seedload.png){width=68%}

![BankMiniFrame.java, addAccountButtonActionPerformed](../assets/code/pertemuan-14/p14-01-bankminiframe-addaccounthandler.png){width=60%}

<!-- TODO(screenshot): mock-up SVG, bukan tangkapan layar asli (sandbox penulisan tidak punya X server/Xvfb). Ganti dengan screenshot AddAccountDialog sungguhan begitu ada akses ke display; lihat conventions/bank-mini.md bagian "Verifikasi visual GUI tanpa NetBeans/X server". -->
![Mock-up dialog Add Account dengan nomor rekening A003 terisi otomatis](../assets/uml/p14-add-account-dialog.png){width=55%}

> ✅ **Checkpoint:** **Run Project** (F6), klik **Add Account...**. Dialog terbuka dengan nomor rekening terisi otomatis. Isi pemilik dan saldo awal, pilih jenis rekening, klik **Save**: dialog tertutup dan baris baru muncul di tabel.

> ⚠️ **Jika gagal:** dialog "Invalid input" padahal isian tampak benar berarti saldo awal berisi titik ribuan atau simbol mata uang. Nomor rekening kosong berarti `accountNumberValueLabel.setText(...)` tidak dipanggil setelah `initComponents()`.

**Contoh terpandu B: kotak centang dan tombol pilihan**

Buka `CustomerPracticeForm` dari Pertemuan 13 (atau buat JFrame Form baru). Seret dua **Radio Button** (`savingsRadio` dengan text `Savings`, `checkingRadio` dengan text `Checking`), satu **Button Group** (beri nama `typeGroup`), satu **Check Box** `smsCheck` dengan text `SMS notification`, dan satu **Button** `showButton` dengan text `Show`. Isi constructor dan handlernya:

![Contoh ButtonGroup, JRadioButton, dan JCheckBox beserta handlernya](../assets/code/pertemuan-14/p14-contoh-choices.png){width=76%}

> ✅ **Checkpoint:** jalankan form (Shift+F6). **Savings** terpilih sejak awal. Pilih **Checking**, centang **SMS notification**, klik **Show**: dialog menampilkan `Checking, SMS: true`. Memilih satu radio melepaskan radio lainnya.

**Giliranmu**

1. Pilih data pada kartumu yang jawabannya terbatas, lalu tambahkan komponen pilihannya ke layarmu: minimal satu `JComboBox`, dan satu `JRadioButton` (dalam `ButtonGroup`) atau `JCheckBox`.
2. Isi daftar pilihan lewat properti **model**, dan tetapkan pilihan awal.
3. Baca semua pilihan di handler tombol, lalu tampilkan hasilnya.
4. Bila layarmu memiliki form "tambah data", buat sebagai `JDialog` modal.

**Daftar periksa:**

- [ ] Komponen pilihan sesuai jenis data (satu pilihan atau banyak pilihan).
- [ ] Tombol pilihan berada dalam satu `ButtonGroup`.
- [ ] Ada pilihan awal yang masuk akal.
- [ ] Hasil pilihan terbaca dan tampil setelah tombol ditekan.

### Langkah 2: Tabel, Daftar, dan Baris Terpilih

**Konsep dari slide:** Pertemuan 14, Bagian 2 (daftar dan tabel).

**Tujuan langkah ini:** menampilkan banyak data dan menjalankan aksi hanya pada data yang dipilih.

> **Konsep Singkat: Baris Terpilih pada `JTable`.** `getSelectedRow()` mengembalikan indeks baris yang disorot, atau `-1` bila belum ada yang dipilih, dan `getValueAt(baris, kolom)` mengambil isi sel. Daripada memeriksa `-1` di setiap tombol lalu menampilkan peringatan, status pilihan dipantau lewat `ListSelectionListener` untuk mengaktifkan atau menonaktifkan tombolnya, sehingga error tersebut dicegah lewat desain.

**Contoh terpandu A: setor dan tarik saldo**

1. Pada `BankMiniFrame` (Design), ubah `buttonsPanel` menjadi rows = 1, columns = 4.
2. Seret dua tombol baru di antara **Add Account...** dan **Refresh**: **Deposit...** (`depositButton`) dan **Withdraw...** (`withdrawButton`).
3. Pada **Properties** kedua tombol itu, hilangkan centang **enabled**, lalu klik ganda masing-masing untuk membuat handlernya.

| Komponen | Properti | Nilai |
|---|---|---|
| depositButton, withdrawButton | text | `Deposit...`, `Withdraw...` |
| depositButton, withdrawButton | enabled | tidak dicentang |

**Lihat kodenya:** di blok Generated Code ada `depositButton.setEnabled(false);`. Nilai awal ini diatur lewat panel karena sudah pasti saat mendesain, sedangkan perubahannya mengikuti pilihan pengguna ditulis lewat kode di `configureSelectionListener()`.

![BankMiniFrame.java, configureSelectionListener](../assets/code/pertemuan-14/p14-02-selectionlistener.png){width=62%}

![BankMiniFrame.java, getSelectedAccount](../assets/code/pertemuan-14/p14-02-getselectedaccount.png){width=60%}

![BankMiniFrame.java, depositButtonActionPerformed](../assets/code/pertemuan-14/p14-02-deposithandler.png){width=72%}

![BankMiniFrame.java, withdrawButtonActionPerformed memvalidasi isian](../assets/code/pertemuan-14/p14-02-withdrawhandler-validate.png){width=72%}

![BankMiniFrame.java, withdrawButtonActionPerformed memanggil withdraw](../assets/code/pertemuan-14/p14-02-withdrawhandler-call.png){width=60%}

Panggil `configureSelectionListener()` di constructor, setelah `loadAccounts()`.

<!-- TODO(screenshot): mock-up SVG, bukan tangkapan layar asli. Ganti dengan screenshot BankMiniFrame sungguhan begitu ada akses ke display; lihat conventions/bank-mini.md bagian "Verifikasi visual GUI tanpa NetBeans/X server". -->
![Mock-up jendela BankMiniFrame dengan satu baris terpilih, tombol Deposit dan Withdraw aktif](../assets/uml/p14-window-selected.png){width=62%}

> ✅ **Checkpoint:** **Run Project** (F6). **Deposit...** dan **Withdraw...** nonaktif sampai sebuah baris dipilih. **Deposit...** menambah saldo, dan **Withdraw...** yang melebihi batas menampilkan dialog error.

> ⚠️ **Jika gagal:** tombol tetap aktif tanpa pilihan berarti properti **enabled** belum dihilangkan centangnya atau `configureSelectionListener()` belum dipanggil.

**Contoh terpandu B: `JList`**

Pada form latihan, seret **List** (NetBeans membungkusnya dengan Scroll Pane), beri nama `historyList`, dan panggil method berikut di constructor setelah `initComponents()`:

![Contoh mengisi JList lewat DefaultListModel](../assets/code/pertemuan-14/p14-contoh-list.png){width=62%}

> ✅ **Checkpoint:** daftar menampilkan dua item, `DEPOSIT 100000` dan `WITHDRAW 50000`, dan satu item dapat dipilih.

**Giliranmu**

1. Tambahkan layar yang menampilkan data banyak sesuai kartumu dengan `JTable` (atau `JList` bila datanya satu kolom).
2. Atur kolom lewat **Table Contents**, lalu isi baris lewat `DefaultTableModel` di kode.
3. Tambahkan tombol yang bekerja pada data terpilih (misalnya Deactivate atau Detail), nonaktif di awal, dan hanya aktif saat sebuah baris dipilih:

![Contoh mengaktifkan tombol hanya saat sebuah baris dipilih](../assets/code/pertemuan-14/p14-contoh-selection.png){width=72%}

**Daftar periksa:**

- [ ] Tabel atau daftar berada di dalam Scroll Pane dengan judul kolom yang sesuai.
- [ ] Data ditambahkan lewat model, bukan diketik di Design.
- [ ] Tombol aksi nonaktif tanpa pilihan dan aktif setelah dipilih.
- [ ] Aksi bekerja pada baris yang benar.

### Langkah 3: Tata Letak, Matisse atau Kode

**Konsep dari slide:** Pertemuan 14, Bagian 3.

**Tujuan langkah ini:** merasakan perbedaan menata lewat Matisse dan lewat kode pada tampilan yang sama.

**Contoh terpandu: panel lewat kode**

`formPanel` pada Langkah 1 disusun lewat Matisse. Sekarang buat tampilan serupa lewat kode: **New > Java Class** (bukan JFrame Form) bernama `LayoutByCodeExample`, deklarasikan `public class LayoutByCodeExample extends JFrame`, isi constructor dan `main` berikut, lalu tambahkan import dengan **Ctrl+Shift+I**:

![Contoh menyusun panel dengan GridLayout lewat kode](../assets/code/pertemuan-14/p14-contoh-layout.png){width=76%}

> ✅ **Checkpoint:** jalankan lewat **Run File** (Shift+F6). Jendela menampilkan panel berjudul `Customer` berisi dua pasang label dan kolom isian.

| Aspek | Matisse | Kode |
|---|---|---|
| Melihat hasil | langsung di tab Design | setelah program dijalankan |
| Mengubah susunan | menyeret komponen | mengedit baris kode |

**Giliranmu**

1. Susun satu panel kecil pada studi kasusmu lewat kode (kelas baru seperti contoh).
2. Susun panel yang sama lewat Matisse.
3. Tulis satu kalimat: cara mana yang kamu pilih untuk layar itu, dan mengapa.

**Daftar periksa:**

- [ ] Kedua versi panel berjalan.
- [ ] Alasan pemilihan cara menata sudah ditulis.

### Langkah 4: Dialog dan Validasi

**Konsep dari slide:** Pertemuan 14, Bagian 4.

**Tujuan langkah ini:** memastikan data yang salah ditolak dengan pesan yang jelas.

**Contoh terpandu: validasi pada Bank Mini**

Jalankan `BankMiniFrame`, lalu picu setiap kondisi berikut dan amati hasilnya:

| Kondisi | Hasil |
|---|---|
| Pemilik dikosongkan di dialog tambah | dialog "Owner name is required." |
| Saldo awal diisi huruf | dialog "Initial balance must be a number." |
| Dialog jumlah ditutup lewat Cancel | tidak terjadi apa pun (`input == null`) |
| Jumlah setor diisi huruf | dialog "Amount must be a number." |
| Penarikan melebihi batas | dialog "Withdrawal failed" |

**Mengapa demikian?** Setiap pemeriksaan yang gagal diakhiri `return`, sehingga baris di bawahnya tidak berjalan dengan data yang tidak sah.

**Giliranmu**

1. Tulis minimal tiga aturan validasi pada kartumu (isian wajib, angka, rentang nilai).
2. Terapkan di handler: tampilkan pesan lewat `JOptionPane` dan akhiri dengan `return`. Contoh pemeriksaan angka, yang menangkap `NumberFormatException`:

![Contoh validasi angka dengan try, catch, dialog, dan return](../assets/code/pertemuan-14/p14-contoh-validation.png){width=76%}

3. Tambahkan dialog konfirmasi (`showConfirmDialog`) sebelum menghapus atau menyimpan data penting.

**Daftar periksa:**

- [ ] Tiga aturan validasi diterapkan, masing-masing dengan pesan yang menjelaskan perbaikannya.
- [ ] Tidak ada program berhenti paksa saat isian salah atau dialog dibatalkan.
- [ ] Ada minimal satu dialog konfirmasi.

## D. Tugas dan Hasil Kerja

Kumpulkan hal berikut sesuai format yang diminta Dosen:

- Screenshot contoh terpandu: `BankMiniFrame` (termasuk satu percobaan Withdraw yang gagal), `CustomerPracticeForm`, dan `LayoutByCodeExample`.
- Proyek studi kasusmu (zip), beserta screenshot setiap layar dan satu screenshot dialog validasi.
- Kartu Studi Kasus yang sudah terisi dan seluruh daftar periksa yang tercentang.
- **Penjelasan singkat** (2 sampai 3 kalimat per pertanyaan):
  1. Mengapa kamu memilih komponen pilihan dan tabel atau daftar itu?
  2. Properti mana yang kamu atur lewat panel dan mana lewat kode (misalnya `enabled`), dan mengapa?
  3. Sebutkan satu aturan validasimu dan apa yang terjadi bila dilanggar.

Hasil jobsheet ini dapat langsung dipakai sebagai layar milikmu pada tugas kelompok prototipe Swing untuk produk PBL.

**Tantangan tambahan (tidak dinilai):** tambahkan tombol **Process Month End** pada `BankMiniFrame` (columns = 5) yang memanggil `bank.processMonthEnd()` lalu menampilkan dialog "Month-end processing complete.". Diagram berikut hanya sketsa:

![Sketsa BankMiniFrame.processMonthEndButtonActionPerformed, memanggil Bank.processMonthEnd](../assets/uml/p14-tugas-processmonthend.png){width=55%}

Perlu diketahui: `BankMiniFrame` masih bisa dibuka tanpa login. Topik Persistensi dengan JDBC dan Mekanisme Autentikasi menambahkan login dan penyimpanan database.

## E. Kriteria Penilaian

| Komponen | Bobot | Kriteria Lengkap (100%) | Kriteria Minimum |
|---|---:|---|---|
| Contoh terpandu Bank Mini | 25% | Seluruh checkpoint contoh tercapai | Dialog tambah dan tombol setor atau tarik berjalan |
| Layar studi kasus sendiri | 60% | Semua daftar periksa Langkah 1 sampai 4 terpenuhi | Layar berjalan, sebagian daftar periksa terpenuhi |
| Penjelasan singkat | 15% | Ketiga jawaban tepat dan sesuai layar sendiri | Jawaban ada meski belum lengkap |
