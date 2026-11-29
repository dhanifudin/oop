---
marp: true
theme: default
paginate: true
size: 16:9
style: |
  section {
    font-family: 'Helvetica Neue', Arial, sans-serif;
    padding: 56px 72px;
    justify-content: center;
  }
  section.lead {
    background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 55%, #2563eb 100%);
    color: #fff;
    justify-content: center;
  }
  section.lead h1, section.lead h2, section.lead p {
    color: #fff;
  }
  section.lead a {
    color: #bfdbfe;
  }
  section.divider {
    background: #1d4ed8;
    color: #fff;
  }
  section.divider h1 {
    color: #fff;
    font-size: 2.2em;
  }
  section.divider h2 {
    color: #bfdbfe;
  }
  section.divider p {
    color: #bfdbfe;
  }
  h1 {
    color: #1d4ed8;
    font-size: 1.6em;
  }
  h2 {
    color: #1d4ed8;
  }
  table {
    font-size: 0.72em;
    width: 100%;
  }
  code {
    background: #f1f5f9;
    color: #0f172a;
  }
  .term-box {
    border-left: 6px solid #1d4ed8;
    background: #eff6ff;
    padding: 10px 18px;
    margin: 10px 0;
    font-size: 0.82em;
  }
  .term-box b {
    color: #1d4ed8;
  }
  .tip-box {
    border-left: 6px solid #16a34a;
    background: #f0fdf4;
    padding: 10px 18px;
    margin: 10px 0;
    font-size: 0.8em;
  }
  .warn-box {
    border-left: 6px solid #dc2626;
    background: #fef2f2;
    padding: 10px 18px;
    margin: 10px 0;
    font-size: 0.8em;
  }
  .cols {
    display: flex;
    gap: 28px;
    align-items: center;
  }
  .cols > div {
    flex: 1;
  }
  .cols img {
    display: block;
    margin: 0 auto;
    max-width: 100%;
    max-height: 460px;
  }
  .cols.wide > div:first-child {
    flex: 2;
  }
  .cols.wide > div:last-child {
    flex: 1;
  }
  .cols.wide img {
    max-height: 480px;
  }
  .cols.wide .term-box {
    margin: 0;
  }
  .footnote {
    font-size: 0.55em;
    color: #64748b;
    margin-top: 8px;
  }
  img {
    display: block;
    margin: 0 auto 12px auto;
    max-width: 90%;
    max-height: 420px;
  }
---

<!-- _class: lead -->

# Pemrograman Berbasis Objek
## RTI253007 &nbsp;|&nbsp; D-IV Teknik Informatika

Pertemuan 15: **Persistensi dengan JDBC dan Mekanisme Autentikasi**

Menyimpan data form pendaftaran ke database, lalu melindunginya dengan login

---

## Yang Akan Kamu Pelajari

- Mengapa data form hilang saat aplikasi ditutup, dan bagaimana database menyimpannya
- Perintah SQL dasar dan cara menjalankannya dari Java lewat JDBC
- Menyimpan, membaca, mengubah, dan menghapus data dengan `PreparedStatement` dan `ResultSet`
- Menampilkan data database pada `JTable`, serta menyederhanakan kode dengan Apache Commons DbUtils
- Menghubungkan kode yang sama ke database server: MySQL dan PostgreSQL
- Login sederhana dengan password yang di-hash

<div class="tip-box">
Latihan pemrograman untuk materi hari ini tersedia di jobsheet Praktikum Pemrograman Berbasis Objek (RTI253008), Pertemuan 15.
</div>

---

## Peta Sesi Hari Ini

- **Sesi 1 (50')**: Persistensi, SQL, dan koneksi
- **Sesi 2 (50')**: Menyimpan dan membaca data
- **Sesi 3 (50')**: Mengubah, menghapus, dan menampilkan data
- **Sesi 4 (50')**: Login dengan password ter-hash

---

<!-- _class: divider -->

# Bagian 1
## Persistensi, SQL, dan Koneksi

Sesi 1 dari 4

---

## Form yang Lupa Segalanya

Form pendaftaran dari Pertemuan 14 menyimpan baris di model tabel, yaitu di memori (RAM). Seperti papan tulis, isinya hilang begitu ruangan dirapikan.

<div class="warn-box">
Menutup aplikasi lalu membukanya lagi membuat seluruh mahasiswa yang sudah didaftarkan hilang tanpa jejak.
</div>

---

## Mengapa Ini Penting?

![h:360 Penyimpanan di memori hilang saat aplikasi dimulai ulang, sedangkan database tetap utuh](../assets/illustrations/persistence-restart.svg)

<div class="term-box">
Hampir semua aplikasi nyata harus mengingat datanya lintas sesi. Persistensi berarti data bertahan melewati umur program, biasanya dengan menyimpannya di sebuah database pada disk.
</div>

---

## Database, Tabel, Baris, dan Kolom

Database seperti lemari arsip. Tabel adalah satu laci, baris adalah satu formulir, dan kolom adalah satu isian pada formulir.

| nim | name | year | program | gender |
|---|---|---|---|---|
| 254107020001 | Nadia | 2025 | Informatics Engineering | Female |
| 254107020002 | Budi | 2025 | Digital Business | Male |

<div class="term-box">
Kolom <code>nim</code> adalah <i>primary key</i>: nilainya harus unik, sehingga tiap mahasiswa dapat dikenali.
</div>

---

## Membuat Tabel students

```sql
CREATE TABLE IF NOT EXISTS students (
    nim     VARCHAR(20) PRIMARY KEY,
    name    VARCHAR(100) NOT NULL,
    year    INTEGER,
    program VARCHAR(100),
    gender  VARCHAR(10)
)
```

`IF NOT EXISTS` membuat perintah ini aman dijalankan berulang kali. Tipe `VARCHAR` membuat perintah yang sama juga diterima MySQL dan PostgreSQL.

---

## Empat Perintah SQL Dasar

| Perintah | Kegunaan | Contoh |
|---|---|---|
| `INSERT` | menambah baris | `INSERT INTO students VALUES (...)` |
| `SELECT` | membaca baris | `SELECT * FROM students` |
| `UPDATE` | mengubah baris | `UPDATE students SET name = ... WHERE nim = ...` |
| `DELETE` | menghapus baris | `DELETE FROM students WHERE nim = ...` |

<div class="tip-box">
Perintah <code>WHERE</code> memilih baris yang dikenai perintah.
</div>

---

## SQLite dan Dependency Maven

```xml
<dependency>
    <groupId>org.xerial</groupId>
    <artifactId>sqlite-jdbc</artifactId>
    <version>3.45.1.0</version>
</dependency>
```

SQLite menyimpan database dalam satu berkas, tanpa server. Pustaka JDBC-nya bukan bagian dari Java, sehingga ditambahkan lewat Maven (di NetBeans: **Properties > Libraries > Add Dependency**).

---

## Rantai JDBC

![h:380 Aplikasi Java membuka Connection, menyiapkan PreparedStatement, mengirimnya ke database, lalu menerima ResultSet atau jumlah baris](../assets/illustrations/jdbc-chain.svg)

JDBC adalah API bawaan Java untuk berbicara dengan database lewat perintah SQL.

---

## Contoh Kode: Membuka Koneksi

```java
String url = "jdbc:sqlite:students.db";
try (Connection conn = DriverManager.getConnection(url)) {
    System.out.println("Connected: " + !conn.isClosed());
}
```

Telusuri: alamat `url` menunjuk berkas `students.db` (dibuat bila belum ada), koneksi dibuka, tercetak **Connected: true**, lalu koneksi ditutup otomatis di akhir blok.

---

## Kesalahan Umum: Lupa Menutup Koneksi

<div class="warn-box">
<b>Salah:</b> membuka <code>Connection</code> tanpa <code>try</code>-with-resources dan tanpa <code>close()</code>.
</div>

**Benar:** koneksi, statement, dan result set memegang sumber daya sistem. Tuliskan ketiganya di dalam kurung `try (...)`, sehingga ditutup otomatis, termasuk saat terjadi error.

---

## Latihan

Sebuah method membuka `Connection`, menjalankan query, lalu selesai tanpa menutupnya. Method itu dipanggil ribuan kali selama aplikasi berjalan.

Apa risikonya, dan bagaimana memperbaikinya?

---

## Jawaban Latihan

**Kebocoran sumber daya (resource leak).** Koneksi yang tidak ditutup terus menumpuk sampai aplikasi melambat atau tidak bisa membuka koneksi baru. Perbaikannya: buka `Connection` di dalam `try (...)` supaya selalu ditutup otomatis.

---

## Rangkuman Bagian 1

- Data di memori hilang saat aplikasi ditutup; database menyimpannya di disk.
- Tabel berisi baris dan kolom; `nim` menjadi primary key; empat perintah dasarnya `INSERT`, `SELECT`, `UPDATE`, `DELETE`.
- JDBC membuka `Connection` ke database, dan koneksi ditutup dengan `try`-with-resources.

Selanjutnya: Bagian 2 menyimpan data mahasiswa dari form dan membacanya kembali.

---

<!-- _class: divider -->

# Bagian 2
## Menyimpan dan Membaca Data

Sesi 2 dari 4

---

## PreparedStatement: Perintah dengan Tempat Kosong

Seperti formulir dengan isian kosong: perintahnya ditulis dulu, nilainya diisi belakangan.

<div class="term-box">
Setiap tanda <code>?</code> adalah tempat kosong, bernomor mulai dari 1. Nilai diisi lewat <code>setString</code> atau <code>setInt</code>, bukan disambung ke teks perintah.
</div>

---

## Contoh Kode: Menyiapkan INSERT

```java
String sql = "INSERT INTO students VALUES (?, ?, ?, ?, ?)";
try (Connection conn = connect();
        PreparedStatement stmt = conn.prepareStatement(sql)) {
    // isi kelima tanda tanya, lalu jalankan
}
```

`connect()` adalah method kecil yang memanggil `DriverManager.getConnection(url)`.

---

## Contoh Kode: Mengisi dan Menjalankan

```java
stmt.setString(1, s.getNim());
stmt.setString(2, s.getName());
stmt.setInt(3, s.getYear());
stmt.setString(4, s.getProgram());
stmt.setString(5, s.getGender());
stmt.executeUpdate();
```

`s` adalah objek `Student` yang dibuat dari isian form.

---

## Telusuri: Menyimpan Nadia

1. Nomor 1 sampai 5 diisi: `254107020001`, `Nadia`, `2025`, `Informatics Engineering`, `Female`.
2. `executeUpdate()` menambah satu baris dan mengembalikan `1`.
3. Menyimpan NIM yang sama lagi gagal: **A PRIMARY KEY constraint failed**, dilempar sebagai `SQLException`.

---

## Kesalahan Umum: Menyambung String SQL

```java
String sql = "SELECT * FROM students WHERE name = '"
        + name + "'";
```

<div class="warn-box">
<b>Salah:</b> input pengguna menjadi bagian dari perintah, sehingga pengguna dapat mengubah arti perintahnya.
</div>

---

## Mengapa Ini Penting? SQL Injection

Bila `name` diisi `' OR '1'='1`, perintahnya menjadi:

```sql
SELECT * FROM students WHERE name = '' OR '1'='1'
```

Pada percobaan dengan dua baris data, perintah ini mengembalikan **dua baris**: seluruh data terbuka. Dengan `PreparedStatement`, input yang sama hanya diperlakukan sebagai nilai biasa.

---

## Contoh Kode: Membaca Hasil dengan ResultSet

```java
try (ResultSet rs = stmt.executeQuery()) {
    while (rs.next()) {
        students.add(toStudent(rs));
    }
}
```

`ResultSet` seperti penunjuk yang bergerak baris demi baris: `rs.next()` pindah ke baris berikutnya dan bernilai `false` bila habis.

---

## Contoh Kode: Satu Baris Menjadi Satu Student

```java
return new Student(rs.getString("nim"), rs.getString("name"),
        rs.getInt("year"), rs.getString("program"),
        rs.getString("gender"));
```

Setiap kolom dibaca dengan nama kolomnya. Hasil setelah dua kali simpan: `254107020001 - Nadia` lalu `254107020002 - Budi`.

---

## Satu Interface untuk Penyimpanan

<div class="cols wide">
<div>

![RegistrationFrame memakai interface StudentRepository yang diimplementasikan JdbcStudentRepository dan DbUtilsStudentRepository](../assets/uml/p15-student-repository.png)

</div>
<div>

Form hanya mengenal `StudentRepository` (Dependency Inversion, Pertemuan 11).

<div class="term-box">
Cara penyimpanan dapat diganti, misalnya ke DbUtils, tanpa mengubah form.
</div>

</div>
</div>

---

## Latihan

Tabel `students` berisi tiga baris, lalu `findAll()` dijalankan.

Berapa kali isi looping `while (rs.next())` dijalankan? Apa yang dikembalikan `findAll()` bila tabel kosong?

---

## Jawaban Latihan

Isi looping dijalankan **tiga kali**, satu kali per baris, dan `findAll()` mengembalikan daftar berisi tiga `Student`. Bila tabel kosong, `rs.next()` langsung bernilai `false`, looping tidak pernah dijalankan, dan hasilnya daftar kosong (bukan `null`).

---

## Rangkuman Bagian 2

- `PreparedStatement` mengisi tanda `?` dengan nilai, sehingga input pengguna tidak dapat mengubah perintah.
- `executeUpdate()` dipakai untuk menambah data; `executeQuery()` menghasilkan `ResultSet` yang dibaca dengan `while (rs.next())`.
- `StudentRepository` memisahkan form dari cara penyimpanan.

Selanjutnya: Bagian 3 mengubah dan menghapus data, lalu menampilkannya di `JTable`.

---

<!-- _class: divider -->

# Bagian 3
## Mengubah, Menghapus, dan Menampilkan

Sesi 3 dari 4

---

## Mengapa Ini Penting?

Data pendaftaran tidak berhenti pada penyimpanan pertama: nama yang salah ketik perlu diperbaiki, dan mahasiswa yang batal perlu dihapus. Layar juga harus menampilkan keadaan database yang sebenarnya.

<div class="term-box">
Tabel di layar yang berbeda dari isi database membuat pengguna mengambil keputusan dari data yang sudah usang.
</div>

---

## Contoh Kode: Mengubah Data

```java
String sql = "UPDATE students SET name = ?, year = ? WHERE nim = ?";
// ... prepareStatement(sql), lalu:
stmt.setString(1, s.getName());
stmt.setInt(2, s.getYear());
stmt.setString(3, s.getNim());
return stmt.executeUpdate();
```

`DELETE FROM students WHERE nim = ?` bekerja dengan cara yang sama, dengan satu tanda `?`.

---

## executeUpdate Mengembalikan Jumlah Baris

| Perintah | NIM | Hasil |
|---|---|---|
| `UPDATE` | `254107020001` (ada) | `1` |
| `UPDATE` | `999` (tidak ada) | `0` |
| `DELETE` | `254107020002` (ada) | `1` |

<div class="term-box">
Nilai <code>0</code> bukan error: tidak ada baris yang cocok. Periksa nilainya bila pengguna perlu diberi tahu.
</div>

---

## Kesalahan Umum: Lupa WHERE

<div class="warn-box">
<b>Salah:</b> menulis <code>DELETE FROM students</code> atau <code>UPDATE students SET year = 2025</code> tanpa <code>WHERE</code>.
</div>

**Akibatnya:** perintah mengenai **semua** baris: seluruh data terhapus atau berubah sekaligus. Tuliskan `WHERE nim = ?` sebelum menjalankan `UPDATE` atau `DELETE`.

---

## Menampilkan Data pada JTable

```java
DefaultTableModel model = (DefaultTableModel) studentTable.getModel();
model.setRowCount(0);
for (Student s : repository.findAll()) {
    model.addRow(new Object[]{s.getNim(), s.getName(),
        s.getYear(), s.getProgram(), s.getGender()});
}
```

![w:880 Tabel pendaftaran menampilkan dua mahasiswa dari database](../assets/screenshots/pertemuan-15/p15-reg-table.png)

`loadStudents()` mengosongkan tabel, lalu mengisinya dari database (Pertemuan 14).

---

## Contoh Kode: Tombol Save

```java
try {
    repository.insert(student);
    loadStudents();
} catch (SQLException e) {
    showError(e);
}
```

Simpan dulu, lalu muat ulang tabel dari database, sehingga yang tampil selalu isi database yang sebenarnya.

---

## Telusuri: Save, Tutup, Buka Lagi

1. Pengguna mengisi form dan menekan **Save**.
2. `insert` menambah baris ke `students.db`.
3. `loadStudents()` menampilkan baris baru di tabel.
4. Aplikasi ditutup, lalu dibuka lagi: constructor memanggil `loadStudents()`, dan baris itu **masih ada**.

---

## Menampilkan Error Database

```java
private void showError(SQLException e) {
    JOptionPane.showMessageDialog(this, e.getMessage(),
            "Database error", JOptionPane.ERROR_MESSAGE);
}
```

![w:1000 Dialog Database error saat NIM yang sama disimpan dua kali](../assets/screenshots/pertemuan-15/p15-reg-db-error.png)

`SQLException` wajib ditangani; tampilkan pesannya agar program tidak berhenti paksa.

---

## Lebih Ringkas dengan DbUtils

```java
run.update("INSERT INTO students VALUES (?, ?, ?, ?, ?)",
        s.getNim(), s.getName(), s.getYear(),
        s.getProgram(), s.getGender());
```

Apache Commons DbUtils (dependency `commons-dbutils` 1.8.1) membuka koneksi, mengisi `?`, menjalankan, dan menutupnya dalam satu pemanggilan `QueryRunner`.

---

## DbUtils: Membaca Data

```java
ResultSetHandler<List<Student>> studentList = rs -> {
    List<Student> students = new ArrayList<>();
    while (rs.next()) {
        students.add(JdbcStudentRepository.toStudent(rs));
    }
    return students;
};
```

Pemanggilan `run.query(sql, studentList)` menjalankan `SELECT`; handler mengubah baris menjadi daftar `Student`.

---

## Mesin Database Lain: MySQL dan PostgreSQL

| Hal | SQLite | MySQL (dan MariaDB) | PostgreSQL |
|---|---|---|---|
| Bentuk | satu berkas | server | server |
| Port bawaan | tidak ada | `3306` | `5432` |
| Login | tidak ada | user dan password | user dan password |
| Umum dipakai | latihan, aplikasi satu komputer | aplikasi web banyak pengguna | aplikasi web banyak pengguna |

<div class="term-box">
Cara kerja JDBC tetap sama: yang berganti adalah driver, URL, login, dan sebagian kecil SQL.
</div>

---

## Dependency untuk MySQL dan PostgreSQL

| Mesin | groupId | artifactId | version |
|---|---|---|---|
| SQLite | `org.xerial` | `sqlite-jdbc` | `3.45.1.0` |
| MySQL, MariaDB | `com.mysql` | `mysql-connector-j` | `26.10.0` |
| PostgreSQL | `org.postgresql` | `postgresql` | `42.7.15` |

Isikan ketiga nilai ke dalam `<dependency>` seperti pada SQLite. Tambahkan satu driver sesuai server yang dipakai. Driver MySQL pada percobaan ini juga tersambung ke MariaDB, mesin yang dibawa XAMPP.

---

## URL JDBC dan Login

| Mesin | URL |
|---|---|
| SQLite | `jdbc:sqlite:students.db` |
| MySQL, MariaDB | `jdbc:mysql://localhost:3306/campus` |
| PostgreSQL | `jdbc:postgresql://localhost:5432/campus` |

Bagian URL: jenis mesin, alamat server, port, lalu nama database. Untuk server, database dibuat lebih dulu (`CREATE DATABASE campus;`), dan koneksi dibuka dengan `DriverManager.getConnection(url, user, password)`.

---

## Contoh Kode: Repository yang Sama, Server Berbeda

```java
String url = "jdbc:postgresql://localhost:5432/campus";
String password = System.getenv("DB_PASSWORD");
StudentRepository repository =
        new JdbcStudentRepository(url, "app", password);
```

`JdbcStudentRepository` punya constructor kedua untuk URL, user, dan password. Method `insert`, `findAll`, `update`, dan `delete` tidak berubah: sudah dicoba pada MySQL 8.4 dan PostgreSQL 17.

---

## SQL yang Berbeda

| Kebutuhan | SQLite | MySQL, MariaDB | PostgreSQL |
|---|---|---|---|
| Primary key bertipe `TEXT` | boleh | ditolak, pakai `VARCHAR(20)` | boleh |
| Simpan atau timpa | `INSERT OR REPLACE` | `ON DUPLICATE KEY UPDATE` atau `REPLACE INTO` | `ON CONFLICT (...) DO UPDATE` |

<div class="warn-box">
<code>INSERT OR REPLACE</code> pada penyimpanan pengguna di Bagian 4 hanya berlaku di SQLite. Di server, gunakan bentuk milik mesin tersebut.
</div>

---

## Jika Gagal Terhubung

| Penyebab | Pesan MySQL | Pesan PostgreSQL |
|---|---|---|
| server mati atau port salah | `Communications link failure` | `Connection ... refused` |
| nama database salah | `Access denied ... to database` | `database "..." does not exist` |
| password salah | `Access denied for user` | `password authentication failed` |

<div class="tip-box">
Pesan <code>No suitable driver found</code> berarti dependency driver belum ditambahkan atau awalan URL salah.
</div>

---

## Kesalahan Umum: Menulis Password di Kode

<div class="warn-box">
<b>Salah:</b> <code>new JdbcStudentRepository(url, "app", "secret")</code>. Password ikut tersebar bersama kode dan berkas zip yang dikumpulkan.
</div>

**Benar:** baca password dari environment variable, misalnya `System.getenv("DB_PASSWORD")`, atau dari berkas konfigurasi yang tidak ikut dibagikan. Beri aplikasi user database sendiri, bukan `root` atau `postgres`.

---

## Latihan

```java
int row = studentTable.getSelectedRow();
String nim = (String) studentTable.getValueAt(row, 0);
repository.delete(nim);
```

Kode tombol **Remove** ini tidak memanggil `loadStudents()`. Apa yang terlihat di tabel, dan apa isi database?

---

## Jawaban Latihan

Baris **sudah terhapus dari database**, tetapi tabel masih menampilkannya, sebab tabel tidak membaca ulang database. Tambahkan `loadStudents();` setelah `repository.delete(nim);`. Pastikan juga tombol hanya aktif saat sebuah baris dipilih (Pertemuan 14).

---

## Rangkuman Bagian 3

- `UPDATE` dan `DELETE` memakai `WHERE`; `executeUpdate()` mengembalikan jumlah baris yang berubah.
- Setelah data berubah, tabel dimuat ulang dengan `loadStudents()`; `SQLException` ditampilkan lewat `JOptionPane`.
- DbUtils menyederhanakan kode JDBC lewat `QueryRunner` dan `ResultSetHandler`.
- Untuk MySQL atau PostgreSQL, ganti driver, URL, dan login; sebagian kecil SQL berbeda.

Selanjutnya: Bagian 4 memastikan hanya pengguna yang sah yang dapat membuka form.

---

<!-- _class: divider -->

# Bagian 4
## Login dengan Password Ter-hash

Sesi 4 dari 4

---

## Mengapa Ini Penting?

![h:360 Tanpa login siapa pun mendapat akses penuh, sedangkan gerbang login memeriksa username dan password lebih dulu](../assets/illustrations/login-gate.svg)

<div class="term-box">
<b>Autentikasi</b> memastikan siapa penggunanya. <b>Otorisasi</b> menentukan apa yang boleh dilakukannya. Hari ini kita membangun autentikasi.
</div>

---

## Hashing: Fungsi Satu Arah

Seperti membuat jus: buah dapat diubah menjadi jus, tetapi jus tidak dapat diubah kembali menjadi buah.

<div class="term-box">
Password tidak disimpan apa adanya. Yang disimpan adalah <i>hash</i>-nya: deretan karakter hasil fungsi satu arah. Saat login, password yang diketik di-hash lagi lalu dibandingkan.
</div>

---

## Contoh Kode: PasswordHasher

```java
MessageDigest digest = MessageDigest.getInstance("SHA-256");
byte[] bytes = digest.digest(password.getBytes(StandardCharsets.UTF_8));
StringBuilder hex = new StringBuilder();
for (byte b : bytes) {
    hex.append(String.format("%02x", b));
}
return hex.toString();
```

<div class="warn-box">
SHA-256 hanya untuk latihan. Aplikasi sungguhan memakai bcrypt, Argon2, atau PBKDF2 yang lambat dan memakai salt.
</div>

---

## Telusuri: Menyimpan Pengguna admin

1. `users.save("admin", "secret123")` dipanggil.
2. `PasswordHasher.hash("secret123")` menghasilkan teks yang diawali `fcf730b6d95236ec`.
3. Tabel `users` menyimpan `admin` dan hash itu, **bukan** `secret123`.
4. Password yang sama selalu menghasilkan hash yang sama.

---

## Contoh Kode: Mencari Pengguna

```java
stmt.setString(1, username);
try (ResultSet rs = stmt.executeQuery()) {
    if (rs.next()) {
        return new User(rs.getString("username"),
                rs.getString("password_hash"));
    }
    return null;
}
```

Perintahnya `SELECT * FROM users WHERE username = ?`. Bila username tidak ada, hasilnya `null`.

---

## LoginFrame

<div class="cols">
<div>

![Form login dengan username dan password yang tersamarkan](../assets/screenshots/pertemuan-15/p15-reg-login.png)

</div>
<div>

Password memakai `JPasswordField` (Pertemuan 13), sehingga ketikan tersamar.

```java
String password = new String(
        passwordField.getPassword());
```

</div>
</div>

---

## Contoh Kode: Memeriksa Login

```java
User user = users.findByUsername(username);
if (user == null
        || !user.getPasswordHash().equals(PasswordHasher.hash(password))) {
    JOptionPane.showMessageDialog(this, "Invalid username or password.",
            "Login failed", JOptionPane.ERROR_MESSAGE);
    passwordField.setText("");
    return;
}
```

Pengguna tidak ditemukan dan password salah ditangani sama.

---

## Contoh Kode: Membuka Form Pendaftaran

```java
dispose();
new RegistrationFrame().setVisible(true);
```

Baris ini hanya tercapai bila pemeriksaan sebelumnya lolos: jendela login ditutup, lalu form pendaftaran dibuka.

<div class="term-box">
<code>dispose()</code> menutup jendela yang sedang aktif dan melepas sumber dayanya.
</div>

---

## Kesalahan Umum: Membandingkan Password Polos

<div class="warn-box">
<b>Salah:</b> <code>user.getPasswordHash().equals(password)</code> membandingkan hash dengan password yang diketik.
</div>

**Benar:** hash dulu password yang diketik, baru bandingkan: `user.getPasswordHash().equals(PasswordHasher.hash(password))`. Perbandingan yang salah hampir selalu bernilai `false`, bahkan untuk password yang benar.

---

## Alur Aplikasi

![h:370 main membuka LoginFrame; bila cocok RegistrationFrame terbuka, bila tidak muncul dialog dan kembali ke login](../assets/illustrations/registration-login-flow.svg)

Pesan error dibuat sama untuk username salah dan password salah, agar tidak membocorkan username mana yang terdaftar.

---

## Latihan

Pengguna `admin` terdaftar dengan password `secret123`. Seseorang mengetik username `admin` dan password `Secret123` (huruf S kapital).

Apa yang dikembalikan pemeriksaan login, dan pesan apa yang tampil?

---

## Jawaban Latihan

Login **ditolak**. `Secret123` berbeda dari `secret123`, sehingga hash-nya pun berbeda. Dialog **Invalid username or password.** tampil, kolom password dikosongkan, dan jendela login tetap terbuka.

---

## Rangkuman Bagian 4

- Login memeriksa identitas sebelum data dapat diakses.
- Yang disimpan hanya hash; login membandingkan hash dengan hash.
- Pesan error dibuat umum, dan SHA-256 di sini hanya untuk latihan.

---

## Rangkuman Pertemuan 15

- Data disimpan di database lewat JDBC: `Connection`, `PreparedStatement`, `ResultSet`, ditutup dengan `try`-with-resources.
- Form memanggil repository untuk simpan, ubah, hapus, dan muat ulang tabel; DbUtils menyingkat kodenya.
- Login membandingkan hash password, tidak pernah menyimpan password asli.

---

<!-- _class: lead -->

# Referensi

Deitel, *Java How to Program*, bab JDBC dan Security

Oracle Java Tutorials: ["JDBC Basics"](https://docs.oracle.com/javase/tutorial/jdbc/basics/index.html), ["Using Prepared Statements"](https://docs.oracle.com/javase/tutorial/jdbc/basics/prepared.html)

Apache Commons: ["DbUtils"](https://commons.apache.org/proper/commons-dbutils/)

Latihan pemrograman untuk materi ini tersedia di jobsheet Praktikum Pemrograman Berbasis Objek (RTI253008), Pertemuan 15

---

## Tugas Kelompok Tahap 3: Layar Terhubung ke Database

Lanjutkan prototipe Swing kelompok PBL dari Pertemuan 13 dan 14.

1. Setiap anggota menghubungkan layar miliknya ke satu tabel SQLite (boleh MySQL atau PostgreSQL bila produk PBL memakainya).
2. Layar itu dapat menambah data, menampilkannya di `JTable`, dan mengubah atau menghapus satu baris.
3. Semua nilai dari pengguna dikirim lewat `PreparedStatement` (tanpa menyambung string SQL).
4. `SQLException` ditampilkan lewat `JOptionPane`.

---

## Tugas Tahap 3: Login, Pengumpulan, dan Penilaian

Kelompok menambahkan **satu layar login** dengan password yang di-hash sebelum layar utama terbuka.

Kumpulkan proyek NetBeans yang bisa dijalankan (zip), berkas database atau perintah pembuat tabel, screenshot tiap layar, dan daftar pemilik layar. Demonstrasikan: tambah data, tutup aplikasi, buka lagi.

Kriteria: data bertahan setelah dibuka ulang, `PreparedStatement` dipakai, koneksi ditutup, error ditampilkan, password database tidak ditulis di kode, login benar, dan pembagian layar yang adil.
