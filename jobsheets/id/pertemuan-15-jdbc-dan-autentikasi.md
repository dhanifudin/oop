# Jobsheet Praktikum: Pertemuan 15
## Persistence dengan JDBC dan Mekanisme Authentication

| | |
|---|---|
| **Mata Kuliah** | Praktikum Pemrograman Berbasis Objek (RTI253008) |
| **Pertemuan** | 15 (Minggu 15) |
| **Durasi** | 1 &times; 4 &times; 50' praktikum; 1 &times; 1 &times; 50' tugas/laporan mandiri |

## A. Capaian Praktikum

Setelah menyelesaikan jobsheet ini, mahasiswa mampu:

1. Mengganti implementasi `AccountRepository` dari storage in-memory menjadi storage JDBC/SQLite, dengan perubahan kecil pada `Bank` dan `BankMiniFrame` yang memakainya (satu constructor dan satu method penyimpan).
2. Menjelaskan mengapa method yang mengubah data (`deposit()`, `withdraw()`, `processMonthEnd()`) harus memanggil ulang storage secara eksplisit pada storage berbasis database, berbeda dengan storage in-memory.
3. Membangun mekanisme login sederhana (username dan password ter-hash) yang membatasi akses ke `BankMiniFrame` hanya untuk user yang credential-nya tersimpan di database.

## B. Persiapan dan Prasyarat

- **Alat**: JDK 17 atau lebih baru, NetBeans.
- **Project**: pertemuan ini melanjutkan project Maven `bank-mini` dari topik GUI dengan NetBeans Matisse (Bagian 2). Tambahkan dua dependency pada `pom.xml` (klik kanan project > **Properties > Libraries > Add Dependency**): SQLite JDBC Driver (`org.xerial:sqlite-jdbc:3.45.1.0`) dan Apache Commons DbUtils (`commons-dbutils:commons-dbutils:1.8.1`), yang menyederhanakan penulisan kode JDBC pada Langkah 1 dan 2.
- **Belum menyelesaikan Bank Mini?** Unduh starter Pertemuan 15 dari situs materi mata kuliah, lalu buka lewat **File > Open Project** sebelum menambah dependency.

> **Tanpa NetBeans?** Tambahkan kedua dependency berikut secara manual ke `pom.xml`, di dalam elemen `<dependencies>`:
> ```xml
> <dependency>
>   <groupId>org.xerial</groupId>
>   <artifactId>sqlite-jdbc</artifactId>
>   <version>3.45.1.0</version>
> </dependency>
> <dependency>
>   <groupId>commons-dbutils</groupId>
>   <artifactId>commons-dbutils</artifactId>
>   <version>1.8.1</version>
> </dependency>
> ```
> Seluruh langkah kerja jobsheet ini bisa diikuti tanpa NetBeans dengan `mvn -q compile exec:java`. Di NetBeans, `LoginFrame` dibuat sebagai **JFrame Form** baru. Tanpa NetBeans, ketik `LoginFrame` sebagai class biasa dari kode pada gambar.

## C. Langkah Kerja

### Langkah 1: JdbcAccountRepository, Rekening Tersimpan di Database

> **Konsep Singkat: JDBC.** JDBC (Java Database Connectivity) adalah built-in API Java untuk berkomunikasi dengan database relasional lewat SQL command biasa. Elemen utamanya ada tiga. `Connection` adalah connection ke satu file atau server database. `Statement`/`PreparedStatement` membawa SQL command; `PreparedStatement` memakai tanda tanya `?` sebagai placeholder value supaya aman dari SQL injection. `ResultSet` berisi row hasil query yang dibaca satu per satu lewat `next()`. SQLite menyimpan seluruh database dalam satu file biasa di disk (`bankmini.db`) dan tidak membutuhkan server database terpisah, sehingga cocok untuk latihan.

> **Konsep Singkat: Apache Commons DbUtils.** Jika kode `Connection`, `PreparedStatement`, dan `ResultSet` ditulis manual di setiap method, kodenya berulang dan mudah lupa ditutup. `QueryRunner` dari Apache Commons DbUtils membungkus pattern ini: `run.update(sql, params...)` untuk `INSERT`/`UPDATE`/`CREATE TABLE`, `run.query(sql, handler, params...)` untuk `SELECT`. `QueryRunner` dibuat sekali dari `SQLiteDataSource` (bukan langsung dari `Connection`), sehingga setiap pemanggilan `run.update(...)`/`run.query(...)` mengambil dan menutup connection-nya sendiri. Risiko lupa memanggil `close()` pun hilang.

Sejak topik SOLID Principle dan Collections, `Bank` sudah bergantung pada interface `AccountRepository`, bukan pada implementasi konkretnya secara langsung (Dependency Inversion Principle). Karena itu, storage in-memory bisa diganti dengan storage JDBC cukup dengan menulis implementasi baru. Cara `Bank` mencari dan membaca rekening tidak berubah, hanya ada satu method tambahan yang dijelaskan di bawah. `InMemoryAccountRepository` tetap dipertahankan di project untuk keperluan testing:

![JdbcAccountRepository.java, field dan constructor](../assets/code/pertemuan-15/p15-01-jdbcaccountrepository-construct.png){width=72%}

![JdbcAccountRepository.java, createTableIfNotExists](../assets/code/pertemuan-15/p15-01-jdbcaccountrepository-createtable.png){width=72%}

![JdbcAccountRepository.java, save](../assets/code/pertemuan-15/p15-01-jdbcaccountrepository-save.png){width=72%}

![JdbcAccountRepository.java, findByNumber dan findAll](../assets/code/pertemuan-15/p15-01-jdbcaccountrepository-find.png){width=72%}

![JdbcAccountRepository.java, mapRow](../assets/code/pertemuan-15/p15-01-jdbcaccountrepository-maprow.png){width=72%}

![JdbcAccountRepository.java, ResultSetHandler untuk satu row dan banyak row](../assets/code/pertemuan-15/p15-01-jdbcaccountrepository-handlers.png){width=72%}

Constructor memanggil `createTableIfNotExists()`, yang membuat table `accounts` otomatis saat database pertama kali diakses. Jadi, checkpoint ini tidak membutuhkan langkah setup database terpisah. Column `account_type` menyimpan `"SAVINGS"` atau `"CHECKING"` supaya `mapRow()` tahu subclass `Account` mana yang harus dibuat ulang saat membaca row.

Perbarui `BankMiniFrame` supaya memakai `JdbcAccountRepository`, bukan lagi `InMemoryAccountRepository`:

![BankMiniFrame.java, constructor memakai JdbcAccountRepository](../assets/code/pertemuan-15/p15-01-bankminiframe-constructor.png){width=72%}

![BankMiniFrame.java, seedSampleAccountsIfEmpty](../assets/code/pertemuan-15/p15-01-bankminiframe-seedifempty.png){width=72%}

Method `seedSampleAccountsIfEmpty()` hanya menambahkan dua rekening contoh jika table `accounts` masih kosong. Tanpa pengecekan ini, kedua rekening contoh ditulis ulang dengan saldo awalnya setiap kali aplikasi dijalankan. Perubahan saldo dari sesi sebelumnya akan tertimpa, padahal persistence bertujuan mempertahankannya.

Pada storage in-memory, perubahan "tersimpan" secara otomatis karena object `Account` yang diubah adalah object yang sama dengan yang ada di map. Pada storage JDBC, mengubah object `Account` di memory tidak menulis ulang row-nya di database. Karena itu, `Bank` mendapat method baru:

![Bank.java, method saveAccount](../assets/code/pertemuan-15/p15-01-bank-saveaccount.png){width=68%}

![Bank.java, processMonthEnd memanggil repository.save setelah bunga diterapkan](../assets/code/pertemuan-15/p15-01-bank-processmonthend.png){width=68%}

`BankMiniFrame` memanggil `bank.saveAccount(account)` setelah setiap transaksi berhasil:

![BankMiniFrame.java, depositButtonActionPerformed memanggil saveAccount](../assets/code/pertemuan-15/p15-01-bankminiframe-deposithandler.png){width=72%}

![BankMiniFrame.java, withdrawButtonActionPerformed, validasi input](../assets/code/pertemuan-15/p15-01-bankminiframe-withdrawhandler-validate.png){width=72%}

![BankMiniFrame.java, withdrawButtonActionPerformed memanggil withdraw lalu saveAccount](../assets/code/pertemuan-15/p15-01-bankminiframe-withdrawhandler-call.png){width=72%}

> **Catatan:** hanya row `accounts` yang disimpan. Setiap `findAccount()` membangun object `Account` baru dari row, sehingga `getHistory()` selalu kosong. Menyimpan riwayat transaksi membutuhkan table `transactions` tersendiri dan tidak dibahas pada jobsheet ini.

> ✅ **Checkpoint:** jalankan **Run Project** (F6), pilih salah satu rekening di table, klik **Deposit...**, lalu isi dialog input jumlahnya. Setelah saldo bertambah, **tutup aplikasi sepenuhnya** dan jalankan ulang. Saldo yang baru diubah tetap tampil dan tidak kembali ke value awal. Ini membuktikan bahwa data tersimpan di file `bankmini.db`, bukan hanya di memory selama aplikasi berjalan. File `bankmini.db` dibuat di folder project (working directory saat **Run Project**). Menghapus file itu saat aplikasi tertutup mengembalikan rekening contoh dan user ke kondisi awal.

> ⚠️ **Jika gagal:** apabila saldo kembali ke value awal setiap kali aplikasi dijalankan ulang, periksa dua kemungkinan: (1) `bank.saveAccount(account)` benar-benar dipanggil setelah `account.deposit(amount)`/`account.withdraw(amount)`, bukan hanya `loadAccounts()`; (2) `seedSampleAccountsIfEmpty()` memeriksa `bank.getAllAccounts().isEmpty()` sebelum menambah rekening contoh, bukan menambahkannya tanpa syarat.

### Langkah 2: Login Sederhana dengan Password Ter-hash

> **Konsep Singkat: Hashing Password.** Menyimpan password apa adanya (plain text) di database sangat berisiko, sebab siapa pun yang mengakses file database bisa membaca seluruh password user. Hashing mengubah password menjadi string yang tampak acak (hash) lewat one-way function, sehingga password asli tidak bisa diperoleh kembali dari hash tersebut. Saat login, password yang diketik user di-hash dengan function yang sama, lalu hasilnya dibandingkan dengan hash tersimpan. Password asli tidak pernah disimpan maupun dibandingkan langsung.

Bank Mini memakai SHA-256 (tersedia langsung lewat `java.security.MessageDigest`, tanpa dependency tambahan) untuk latihan ini:

![PasswordHasher.java](../assets/code/pertemuan-15/p15-02-passwordhasher.png){width=68%}

> ⚠️ **Bukan untuk produksi.** SHA-256 polos (tanpa salt, satu kali hash) mudah diserang lewat rainbow table pada sistem produksi sungguhan. Aplikasi nyata memakai algoritma yang secara khusus dirancang untuk password, seperti bcrypt, Argon2, atau PBKDF2, yang menambahkan salt acak dan sengaja dibuat lambat dihitung. `PasswordHasher` di jobsheet ini disederhanakan untuk latihan dan belum layak dipakai di aplikasi nyata.

Credential user memakai struktur yang sama dengan `AccountRepository` pada topik SOLID Principle dan Collections, yaitu interface dan implementasi in-memory sebagai preview, lalu versi JDBC:

![InMemoryUserRepository.java](../assets/code/pertemuan-15/p15-02-inmemoryuserrepository.png){width=68%}

`InMemoryUserRepository` di atas menunjukkan bahwa untuk testing, `UserRepository` cukup diimplementasikan dengan `HashMap`. Namun karena credential harus tetap ada meski aplikasi ditutup, checkpoint ini memakai versi JDBC:

![JdbcUserRepository.java, field, constructor, dan createTableIfNotExists](../assets/code/pertemuan-15/p15-02-jdbcuserrepository-setup.png){width=72%}

![JdbcUserRepository.java, seedDefaultUsers dan addUserIfMissing](../assets/code/pertemuan-15/p15-02-jdbcuserrepository-seed.png){width=72%}

`addUserIfMissing()` memeriksa satu username, bukan seluruh table. Dengan begitu user baru tetap bisa ditambahkan pada database yang sudah berisi user lama.

![JdbcUserRepository.java, save dan findByUsername](../assets/code/pertemuan-15/p15-02-jdbcuserrepository-find.png){width=72%}

![JdbcUserRepository.java, ResultSetHandler untuk satu row User](../assets/code/pertemuan-15/p15-02-jdbcuserrepository-handler.png){width=72%}

Buat class `LoginFrame` (JFrame biasa, form login: `Username` sebagai `JTextField`, `Password` sebagai **`JPasswordField`**, bukan `JTextField` biasa, sehingga karakter yang diketik tersembunyi sebagai titik) dengan satu button **Login**. Isi handler button-nya:

![LoginFrame.java, loginButtonActionPerformed](../assets/code/pertemuan-15/p15-02-loginhandler.png){width=75%}

> **Konsep Singkat: Berpindah ke Window Lain.** Pada dua baris terakhir untuk login yang berhasil, `dispose()` menutup dan melepas resource window `LoginFrame` yang sedang aktif, lalu `new BankMiniFrame().setVisible(true)` membuat dan menampilkan window baru. `dispose()` yang diikuti `new NamaFrame().setVisible(true)` adalah cara standar Swing untuk berpindah window. Konsep ini sudah dikenalkan pada topik GUI dengan NetBeans Matisse (Bagian 1), dan baru dipraktikkan pada `LoginFrame` ini. Sebelumnya, kedua bagian topik GUI hanya membuka satu window (`BankMiniFrame`) langsung dari `Main.java`.

![Window LoginFrame kosong sebelum diisi](../assets/screenshots/pertemuan-15/p15-login-screen.png){width=55%}

![Dialog error setelah mencoba login dengan password salah](../assets/screenshots/pertemuan-15/p15-login-failed.png){width=55%}

Terakhir, `Main.java` menjalankan `LoginFrame` lebih dulu, bukan langsung membuka `BankMiniFrame`:

![Main.java menjalankan LoginFrame](../assets/code/pertemuan-15/p15-02-main.png){width=68%}

<!-- TODO(screenshot): mock-up SVG, bukan tangkapan layar asli. Ganti dengan screenshot BankMiniFrame sungguhan begitu ada akses ke display; lihat conventions/bank-mini.md bagian "Verifikasi visual GUI tanpa NetBeans/X server". -->
![Mock-up window BankMiniFrame setelah login berhasil](../assets/uml/p15-window-selected.png){width=60%}

Diagram berikut merangkum alur aplikasi Bank Mini sejauh ini, dari `Main.java` sampai transaksi di `BankMiniFrame`:

![Alur aplikasi Bank Mini: Main.java, LoginFrame, dan BankMiniFrame](../assets/uml/p15-application-flow.png){width=75%}

> ✅ **Checkpoint:** jalankan **Run Project** (F6). Window `LoginFrame` muncul lebih dulu. Coba login dengan username `teller1` dan password yang salah, dialog error "Invalid username or password." muncul dan login window tetap terbuka. Login ulang dengan password yang benar, `teller123`, login window tertutup dan `BankMiniFrame` terbuka menampilkan daftar rekening seperti biasa.

> ⚠️ **Jika gagal:** apabila login dengan credential yang benar tetap ditolak, periksa apakah password yang diketik di-hash dulu lewat `PasswordHasher.hash()` sebelum dibandingkan, bukan dibandingkan langsung dengan `user.getPasswordHash()` (hash tidak akan pernah sama dengan plain text).

## D. Tugas dan Hasil Kerja

Kumpulkan hal berikut sesuai format yang diminta Dosen:

- Screenshot window `LoginFrame`, dialog error percobaan login yang gagal, dan `BankMiniFrame` setelah login berhasil.
- **Tugas mandiri:**
  1. Ubah constructor `BankMiniFrame` supaya menerima parameter `username`, lalu tampilkan `"Bank Mini - Logged in as: <username>"` sebagai judul window. Sesuaikan `LoginFrame` supaya meneruskan username yang berhasil login ke constructor tersebut (bagian `new BankMiniFrame()` di handler button Login). Diagram berikut hanya sketsa constructor yang perlu diubah, bukan kode jadi. Isinya kamu tentukan sendiri:

     ![Sketsa constructor BankMiniFrame yang menerima username](../assets/uml/p15-tugas-bankminiframe-constructor.png){width=45%}

  2. Tambahkan satu user kedua pada `seedDefaultUsers()` (mis. `teller2` dengan password `teller456`) dengan satu baris `addUserIfMissing(...)` seperti user pertama. Karena pengecekan dilakukan per username, user baru ini ikut ditambahkan meskipun `bankmini.db` sudah berisi `teller1`. Hasil yang diharapkan setelah login sebagai user kedua:

     <!-- TODO(screenshot): mock-up SVG, bukan tangkapan layar asli. Ganti dengan screenshot BankMiniFrame sungguhan begitu ada akses ke display; lihat conventions/bank-mini.md bagian "Verifikasi visual GUI tanpa NetBeans/X server". -->
     ![Mock-up window BankMiniFrame menampilkan username pada judul setelah login sebagai teller2](../assets/uml/p15-window-logged-in.png){width=60%}

  3. Jawab secara singkat (2-3 kalimat untuk masing-masing pertanyaan):
     - (a) mengapa `seedSampleAccountsIfEmpty()` memeriksa apakah table kosong, sedangkan `addUserIfMissing()` memeriksa username satu per satu? Apa yang terjadi pada masing-masing bila pengecekan itu dihapus?
     - (b) `UserRepository` dan `AccountRepository` adalah dua interface yang berbeda, tetapi keduanya mengikuti design pattern yang sama. Sebutkan pattern tersebut, dan jelaskan satu keuntungan konkret dari mengikutinya di sini.

## E. Kriteria Penilaian

| Komponen | Bobot | Kriteria Lengkap (100%) | Kriteria Minimum |
|---|---:|---|---|
| Langkah kerja tuntas | 40% | Seluruh langkah dijalankan dan berfungsi | Sebagian besar langkah selesai, hasil akhir berjalan |
| Checkpoint terverifikasi | 35% | Semua checkpoint tercapai dan dibuktikan (screenshot) | Sebagian checkpoint terbukti |
| Tugas mandiri | 25% | Judul window dan user kedua benar, jawaban konsep tepat | Sebagian tugas selesai meski jawaban belum lengkap |
