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

Pertemuan 15: **Persistence dengan JDBC dan Mekanisme Authentication**

Menyimpan data form pendaftaran ke database, lalu melindunginya dengan login

---

## Yang Akan Kamu Pelajari

- Mengapa data form hilang saat aplikasi ditutup, dan bagaimana database menyimpannya
- SQL command dasar dan cara menjalankannya dari Java lewat JDBC
- Menyimpan, membaca, mengubah, dan menonaktifkan data dengan `PreparedStatement` dan `ResultSet`
- Menampilkan data database pada `JTable`, serta menyederhanakan kode dengan Apache Commons DbUtils
- Menghubungkan kode yang sama ke database server: MySQL dan PostgreSQL
- Login sederhana dengan password yang di-hash

<div class="tip-box">
Latihan pemrograman untuk materi hari ini tersedia di jobsheet Praktikum Pemrograman Berbasis Objek (RTI253008), Pertemuan 15.
</div>

---

## Peta Sesi Hari Ini

- **Sesi 1 (50')**: Persistence, SQL, dan connection
- **Sesi 2 (50')**: Menyimpan dan membaca data
- **Sesi 3 (50')**: Mengubah, menonaktifkan, dan menampilkan data
- **Sesi 4 (50')**: Login dengan password ter-hash

---

<!-- _class: divider -->

# Bagian 1
## Persistence, SQL, dan Connection

Sesi 1 dari 4

---

## Data Form Hilang Saat Aplikasi Ditutup

Form pendaftaran dari Pertemuan 14 menyimpan row di table model, yang berada di memory (RAM). Memory seperti papan tulis di ruang kuliah: tulisannya dihapus begitu kuliah usai.

<div class="warn-box">
Setelah aplikasi ditutup dan dibuka lagi, semua mahasiswa yang sudah didaftarkan tidak ada lagi.
</div>

---

## Mengapa Ini Penting?

![h:360 Storage di memory hilang saat aplikasi di-restart, sedangkan database tetap utuh](../assets/illustrations/persistence-restart.svg)

<div class="term-box">
Hampir semua aplikasi harus tetap memiliki datanya setelah ditutup. Persistence berarti data bertahan lebih lama daripada program, biasanya karena disimpan di database pada disk.
</div>

---

## Database, Table, Row, dan Column

Database seperti lemari arsip. Table adalah satu laci, row adalah satu formulir, dan column adalah satu isian pada formulir.

| nim | name | year | program | gender | status |
|---|---|---|---|---|---|
| 254107020001 | Nadia | 2025 | Informatics Engineering | Female | Active |
| 254107020002 | Budi | 2025 | Digital Business | Male | Active |

<div class="term-box">
Column <code>nim</code> adalah <i>primary key</i>: value-nya harus unik, sehingga tiap mahasiswa dapat dikenali.
</div>

---

## Membuat Table students

```sql
CREATE TABLE IF NOT EXISTS students (
    nim     VARCHAR(20) PRIMARY KEY,
    name    VARCHAR(100) NOT NULL,
    year    INTEGER,
    program VARCHAR(100),
    gender  VARCHAR(10),
    status  VARCHAR(10) DEFAULT 'Active'
)
```

Berkat `IF NOT EXISTS`, command ini aman dijalankan berulang kali. Karena memakai tipe `VARCHAR`, command yang sama juga diterima MySQL dan PostgreSQL.

---

## Empat SQL Command Dasar

| Command | Kegunaan | Contoh |
|---|---|---|
| `INSERT` | menambah row | `INSERT INTO students VALUES (...)` |
| `SELECT` | membaca row | `SELECT * FROM students` |
| `UPDATE` | mengubah row | `UPDATE students SET name = ... WHERE nim = ...` |
| `DELETE` | menghapus row | `DELETE FROM drafts WHERE id = ...` |

<div class="tip-box">
Clause <code>WHERE</code> menentukan row mana yang dikenai command. Data mahasiswa tidak pernah dihapus, jadi table <code>students</code> tidak memakai <code>DELETE</code>.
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

SQLite menyimpan database dalam satu file dan tidak memerlukan server. Library JDBC untuk SQLite tidak disertakan dalam Java, jadi tambahkan lewat Maven (di NetBeans: **Properties > Libraries > Add Dependency**).

---

## JDBC Chain

![h:380 Aplikasi Java membuka Connection, menyiapkan PreparedStatement, mengirimnya ke database, lalu menerima ResultSet atau jumlah row](../assets/illustrations/jdbc-chain.svg)

JDBC adalah built-in API Java untuk berkomunikasi dengan database menggunakan SQL command.

---

## Contoh Kode: Membuka Connection

```java
String url = "jdbc:sqlite:students.db";
try (Connection conn = DriverManager.getConnection(url)) {
    System.out.println("Connected: " + !conn.isClosed());
}
```

Telusuri: `url` menunjuk file `students.db`, yang dibuat jika belum ada. Setelah connection terbuka, program mencetak `Connected: true`, lalu connection ditutup otomatis di akhir blok.

---

## Kesalahan Umum: Lupa Menutup Connection

<div class="warn-box">
<b>Salah:</b> membuka <code>Connection</code> tanpa <code>try</code>-with-resources dan tanpa <code>close()</code>.
</div>

**Benar:** connection, statement, dan result set memakai system resource. Deklarasikan ketiganya di dalam kurung `try (...)` agar ditutup otomatis, juga saat terjadi error.

---

## Latihan

Sebuah method membuka `Connection`, menjalankan query, lalu selesai tanpa menutupnya. Method itu dipanggil ribuan kali selama aplikasi berjalan.

Apa risikonya, dan bagaimana memperbaikinya?

---

## Jawaban Latihan

**Resource leak.** Connection yang tidak ditutup terus menumpuk sampai aplikasi melambat atau tidak bisa membuka connection baru. Untuk memperbaikinya, buka `Connection` di dalam `try (...)` supaya selalu ditutup otomatis.

---

## Rangkuman Bagian 1

- Data di memory hilang saat aplikasi ditutup; database menyimpannya di disk.
- Table berisi row dan column; `nim` menjadi primary key; empat command dasarnya `INSERT`, `SELECT`, `UPDATE`, `DELETE`.
- JDBC membuka `Connection` ke database, dan connection ditutup dengan `try`-with-resources.

Selanjutnya: Bagian 2 menyimpan data mahasiswa dari form dan membacanya kembali.

---

<!-- _class: divider -->

# Bagian 2
## Menyimpan dan Membaca Data

Sesi 2 dari 4

---

## PreparedStatement: Command dengan Placeholder

Bayangkan formulir yang isiannya masih kosong. Command-nya ditulis lebih dulu, lalu value-nya diisi kemudian.

<div class="term-box">
Setiap tanda <code>?</code> adalah satu placeholder, dinomori mulai dari 1. Isi value-nya dengan <code>setString</code> atau <code>setInt</code>, jangan di-concatenate ke string command.
</div>

---

## Contoh Kode: Menyiapkan INSERT

```java
String sql = "INSERT INTO students (nim, name, year, program, gender) "
        + "VALUES (?, ?, ?, ?, ?)";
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

`s` adalah object `Student` yang dibuat dari input form. Column `status` otomatis berisi `Active`.

---

## Telusuri: Menyimpan Nadia

1. Nomor 1 sampai 5 diisi: `254107020001`, `Nadia`, `2025`, `Informatics Engineering`, `Female`.
2. `executeUpdate()` menambah satu row dengan return value `1`.
3. Jika NIM yang sama disimpan lagi, terjadi `SQLException` dengan message `A PRIMARY KEY constraint failed`.

---

## Kesalahan Umum: SQL String Concatenation

```java
String sql = "SELECT * FROM students WHERE name = '"
        + name + "'";
```

<div class="warn-box">
<b>Salah:</b> input user di-concatenate langsung ke SQL command. Jika input itu berisi potongan SQL, database ikut menjalankannya.
</div>

---

## Mengapa Ini Penting? SQL Injection

Bila `name` diisi `' OR '1'='1`, command-nya menjadi:

```sql
SELECT * FROM students WHERE name = '' OR '1'='1'
```

Pada percobaan dengan dua row data, command ini menghasilkan keduanya, artinya seluruh data bisa dibaca. Jika memakai `PreparedStatement`, input yang sama diperlakukan sebagai value biasa.

---

## Contoh Kode: Membaca Hasil dengan ResultSet

```java
try (ResultSet rs = stmt.executeQuery()) {
    while (rs.next()) {
        students.add(toStudent(rs));
    }
}
```

`ResultSet` bekerja seperti pointer yang bergerak row demi row. `rs.next()` pindah ke row berikutnya, dan bernilai `false` jika row sudah habis.

---

## Contoh Kode: Satu Row Menjadi Satu Student

```java
return new Student(rs.getString("nim"), rs.getString("name"),
        rs.getInt("year"), rs.getString("program"),
        rs.getString("gender"), rs.getString("status"));
```

Setiap column dibaca berdasarkan namanya. Setelah dua kali simpan, hasilnya `254107020001 - Nadia` lalu `254107020002 - Budi`.

---

## Satu Interface untuk Storage

<div class="cols wide">
<div>

![RegistrationFrame memakai interface StudentRepository yang diimplementasikan JdbcStudentRepository dan DbUtilsStudentRepository](../assets/uml/p15-student-repository.png)

</div>
<div>

Form hanya mengenal `StudentRepository` (Dependency Inversion, Pertemuan 11).

<div class="term-box">
Implementasi storage bisa diganti, misalnya dengan DbUtils, tanpa mengubah kode form.
</div>

<div class="tip-box">
Tidak ada method delete: data mahasiswa tidak pernah dihapus, hanya dinonaktifkan.
</div>

</div>
</div>

---

## Latihan

Table `students` berisi tiga row, lalu `findAll()` dijalankan.

Berapa kali isi looping `while (rs.next())` dijalankan? Apa return value `findAll()` bila table kosong?

---

## Jawaban Latihan

Isi looping dijalankan **tiga kali**, sekali untuk tiap row, dan return value `findAll()` adalah `List` berisi tiga `Student`. Jika table kosong, `rs.next()` langsung bernilai `false`, sehingga looping tidak dijalankan dan hasilnya `List` kosong (bukan `null`).

---

## Rangkuman Bagian 2

- `PreparedStatement` mengisi tanda `?` dengan value, sehingga input user tidak dapat mengubah command.
- `executeUpdate()` dipakai untuk menambah data; `executeQuery()` menghasilkan `ResultSet` yang dibaca dengan `while (rs.next())`.
- `StudentRepository` memisahkan form dari implementasi storage.

Selanjutnya: Bagian 3 mengubah dan menonaktifkan data, lalu menampilkannya di `JTable`.

---

<!-- _class: divider -->

# Bagian 3
## Mengubah, Menonaktifkan, dan Menampilkan

Sesi 3 dari 4

---

## Mengapa Ini Penting?

Data pendaftaran masih bisa berubah setelah disimpan. Nama yang salah ketik perlu diperbaiki, mahasiswa yang berhenti perlu dinonaktifkan, dan layar harus mengikuti perubahan itu.

<div class="term-box">
Jika table di layar berbeda dari isi database, user mengambil keputusan berdasarkan data lama.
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

`executeUpdate()` mengubah row yang cocok dengan `WHERE`. NIM tidak ikut diubah karena menjadi penanda row.

---

## Menonaktifkan, Bukan Menghapus

```java
String sql = "UPDATE students SET status = 'Inactive' WHERE nim = ?";
try (Connection conn = connect();
        PreparedStatement stmt = conn.prepareStatement(sql)) {
    stmt.setString(1, nim);
    return stmt.executeUpdate();
}
```

Seperti arsip akademik, data mahasiswa tetap disimpan. Hanya status yang berubah menjadi `Inactive`, sehingga riwayatnya tidak hilang (*soft delete*).

---

## Return Value executeUpdate: Jumlah Row

| Method | NIM | Hasil |
|---|---|---|
| `update` | `254107020001` (ada) | `1` |
| `update` | `999` (tidak ada) | `0` |
| `deactivate` | `254107020002` (ada) | `1` |

<div class="term-box">
Value <code>0</code> berarti tidak ada row yang cocok, dan Java tidak menganggapnya error. Periksa value ini jika user perlu diberi tahu.
</div>

---

## Kesalahan Umum: Lupa WHERE

<div class="warn-box">
<b>Salah:</b> menulis <code>UPDATE students SET status = 'Inactive'</code> tanpa <code>WHERE</code>.
</div>

Tanpa `WHERE`, command mengenai semua row, sehingga semua mahasiswa menjadi `Inactive` sekaligus. Pastikan `WHERE nim = ?` sudah ditulis sebelum menjalankan `UPDATE`.

---

## Menampilkan Data pada JTable

```java
DefaultTableModel model = (DefaultTableModel) studentTable.getModel();
model.setRowCount(0);
for (Student s : repository.findAll()) {
    model.addRow(new Object[]{s.getNim(), s.getName(),
        s.getYear(), s.getProgram(), s.getGender(), s.getStatus()});
}
```

![w:880 Table pendaftaran menampilkan dua mahasiswa dari database](../assets/screenshots/pertemuan-15/p15-reg-table.png)

`loadStudents()` mengosongkan table, lalu mengisinya dari database (Pertemuan 14). Table model mendapat column **Status**.

---

## Contoh Kode: Button Save

```java
try {
    repository.insert(student);
    loadStudents();
} catch (SQLException e) {
    showError(e);
}
```

Setelah data disimpan, table di-reload dari database. Dengan begitu, isi table selalu sama dengan isi database.

---

## Telusuri: Save, Tutup, Buka Lagi

1. User mengisi form dan menekan **Save**.
2. `insert` menambah row ke `students.db`.
3. `loadStudents()` menampilkan row baru di table.
4. Aplikasi ditutup lalu dibuka lagi. Constructor memanggil `loadStudents()`, dan row tadi masih ada.

---

## Menampilkan Error Database

```java
private void showError(SQLException e) {
    JOptionPane.showMessageDialog(this, e.getMessage(),
            "Database error", JOptionPane.ERROR_MESSAGE);
}
```

![w:1000 Dialog Database error saat NIM yang sama disimpan dua kali](../assets/screenshots/pertemuan-15/p15-reg-db-error.png)

`SQLException` wajib di-handle. Tampilkan message-nya agar user tahu apa yang gagal dan program tetap berjalan.

---

## Lebih Ringkas dengan DbUtils

```java
String sql = "INSERT INTO students (nim, name, year, program, gender) "
        + "VALUES (?, ?, ?, ?, ?)";
run.update(sql, s.getNim(), s.getName(), s.getYear(),
        s.getProgram(), s.getGender());
```

Dengan Apache Commons DbUtils (dependency `commons-dbutils` 1.8.1), satu pemanggilan `QueryRunner` sudah membuka connection, mengisi `?`, menjalankan command, dan menutup connection.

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

`run.query(sql, studentList)` menjalankan `SELECT`, lalu handler mengubah row hasilnya menjadi `List<Student>`.

---

## Database Engine Lain: MySQL dan PostgreSQL

| Hal | SQLite | MySQL (dan MariaDB) | PostgreSQL |
|---|---|---|---|
| Bentuk | satu file | server | server |
| Default port | tidak ada | `3306` | `5432` |
| Login | tidak ada | user dan password | user dan password |
| Umum dipakai | latihan, aplikasi satu komputer | aplikasi web banyak user | aplikasi web banyak user |

<div class="term-box">
Ketiganya dipakai dengan cara JDBC yang sama. Perbedaannya ada pada driver, URL, login, dan sebagian kecil SQL.
</div>

---

## Dependency untuk MySQL dan PostgreSQL

| Engine | groupId | artifactId | version |
|---|---|---|---|
| SQLite | `org.xerial` | `sqlite-jdbc` | `3.45.1.0` |
| MySQL, MariaDB | `com.mysql` | `mysql-connector-j` | `26.10.0` |
| PostgreSQL | `org.postgresql` | `postgresql` | `42.7.15` |

Isikan ketiga value ke dalam `<dependency>` seperti pada SQLite, cukup untuk driver server yang dipakai. Pada percobaan, driver MySQL juga bisa terhubung ke MariaDB, database yang disertakan di XAMPP.

---

## URL JDBC dan Login

| Engine | URL |
|---|---|
| SQLite | `jdbc:sqlite:students.db` |
| MySQL, MariaDB | `jdbc:mysql://localhost:3306/campus` |
| PostgreSQL | `jdbc:postgresql://localhost:5432/campus` |

URL server berisi jenis database engine, alamat server, port, dan nama database. Buat database-nya lebih dulu (`CREATE DATABASE campus;`), lalu buka connection dengan `DriverManager.getConnection(url, user, password)`.

---

## Contoh Kode: Repository yang Sama, Server Berbeda

```java
String url = "jdbc:postgresql://localhost:5432/campus";
String password = System.getenv("DB_PASSWORD");
StudentRepository repository =
        new JdbcStudentRepository(url, "app", password);
```

`JdbcStudentRepository` memiliki constructor kedua untuk URL, user, dan password. Method `insert`, `findAll`, `update`, dan `deactivate` tetap sama, dan sudah dicoba pada MySQL 8.4 serta PostgreSQL 17.

---

## SQL yang Berbeda

| Kebutuhan | SQLite | MySQL, MariaDB | PostgreSQL |
|---|---|---|---|
| Primary key bertipe `TEXT` | boleh | ditolak, pakai `VARCHAR(20)` | boleh |
| Simpan atau timpa | `INSERT OR REPLACE` | `ON DUPLICATE KEY UPDATE` atau `REPLACE INTO` | `ON CONFLICT (...) DO UPDATE` |

<div class="warn-box">
Di Bagian 4, user disimpan dengan <code>INSERT OR REPLACE</code>, yang hanya berlaku di SQLite. Di server, gunakan command milik database engine tersebut.
</div>

---

## Jika Gagal Terhubung

| Penyebab | Message MySQL | Message PostgreSQL |
|---|---|---|
| server mati atau port salah | `Communications link failure` | `Connection ... refused` |
| nama database salah | `Access denied ... to database` | `database "..." does not exist` |
| password salah | `Access denied for user` | `password authentication failed` |

<div class="tip-box">
Message <code>No suitable driver found</code> berarti dependency driver belum ditambahkan atau prefix URL salah.
</div>

---

## Kesalahan Umum: Menulis Password di Kode

<div class="warn-box">
<b>Salah:</b> <code>new JdbcStudentRepository(url, "app", "secret")</code>. Password ikut tersebar bersama kode dan file zip yang dikumpulkan.
</div>

**Benar:** baca password dari environment variable, misalnya `System.getenv("DB_PASSWORD")`, atau dari configuration file yang tidak ikut dibagikan. Buatkan aplikasi user database sendiri, jangan memakai `root` atau `postgres`.

---

## Latihan

```java
int row = studentTable.getSelectedRow();
String nim = (String) studentTable.getValueAt(row, 0);
repository.deactivate(nim);
```

Button **Deactivate** dari Pertemuan 14 hanya mengubah kolom Status di table. Sekarang button itu memanggil `repository.deactivate(nim)`, tetapi kodenya tidak memanggil `loadStudents()`. Apa yang terlihat di table, dan apa isi database?

---

## Jawaban Latihan

Di database, status row itu **sudah `Inactive`**, tetapi table masih menampilkan `Active` karena belum membaca database lagi. Tambahkan `loadStudents();` setelah `repository.deactivate(nim);`. Pastikan juga button hanya aktif saat ada row yang dipilih (Pertemuan 14).

---

## Rangkuman Bagian 3

- `UPDATE` memakai `WHERE`; data mahasiswa tidak dihapus, hanya dinonaktifkan.
- Setelah data berubah, table di-reload dengan `loadStudents()`; `SQLException` ditampilkan lewat `JOptionPane`.
- DbUtils menyingkat kode JDBC; untuk MySQL atau PostgreSQL, ganti driver, URL, dan login.

Selanjutnya: Bagian 4 membatasi form hanya untuk user yang sah.

---

<!-- _class: divider -->

# Bagian 4
## Login dengan Password Ter-hash

Sesi 4 dari 4

---

## Mengapa Ini Penting?

![h:360 Tanpa login siapa pun mendapat akses penuh, sedangkan login gate memeriksa username dan password lebih dulu](../assets/illustrations/login-gate.svg)

<div class="term-box">
<b>Authentication</b> memastikan siapa user-nya. <b>Authorization</b> menentukan apa yang boleh dilakukannya. Hari ini kita membangun authentication.
</div>

---

## Hashing: One-Way Function

Buah bisa diolah menjadi jus, tetapi jus tidak bisa dikembalikan menjadi buah. Hashing bekerja satu arah seperti itu.

<div class="term-box">
Database menyimpan <i>hash</i> password, yaitu string hasil one-way function. Saat login, password yang diketik di-hash dengan cara yang sama, lalu kedua hash dibandingkan.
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

## Telusuri: Menyimpan User admin

1. `users.save("admin", "secret123")` dipanggil.
2. `PasswordHasher.hash("secret123")` menghasilkan string yang diawali `fcf730b6d95236ec`.
3. Table `users` menyimpan `admin` beserta hash tersebut. String `secret123` tidak ikut tersimpan.
4. Password yang sama selalu menghasilkan hash yang sama.

---

## Contoh Kode: Mencari User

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

Command yang dijalankan adalah `SELECT * FROM users WHERE username = ?`. Jika username tidak ditemukan, return value method adalah `null`.

---

## LoginFrame

<div class="cols">
<div>

![Form login dengan username dan password yang disembunyikan](../assets/screenshots/pertemuan-15/p15-reg-login.png)

</div>
<div>

Password field memakai `JPasswordField` (Pertemuan 13), sehingga karakter yang diketik disembunyikan.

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

Username yang tidak terdaftar dan password yang salah di-handle dengan cara yang sama.

---

## Contoh Kode: Membuka Form Pendaftaran

```java
dispose();
new RegistrationFrame().setVisible(true);
```

Dua baris ini hanya dijalankan jika pemeriksaan sebelumnya lolos. Login window ditutup, lalu form pendaftaran dibuka.

<div class="term-box">
<code>dispose()</code> menutup window yang sedang aktif dan melepas resource-nya.
</div>

---

## Kesalahan Umum: Membandingkan Hash dengan Password Asli

<div class="warn-box">
<b>Salah:</b> <code>user.getPasswordHash().equals(password)</code> membandingkan hash dengan password yang diketik.
</div>

**Benar:** hash dulu password yang diketik, baru bandingkan dengan `user.getPasswordHash().equals(PasswordHasher.hash(password))`. Perbandingan yang salah tadi hampir selalu bernilai `false`, sekalipun passwordnya benar.

---

## Alur Aplikasi

![h:370 main membuka LoginFrame; bila cocok RegistrationFrame terbuka, bila tidak muncul dialog dan kembali ke login](../assets/illustrations/registration-login-flow.svg)

Username salah dan password salah menampilkan error message yang sama, agar orang lain tidak bisa menebak username mana yang terdaftar.

---

## Latihan

User `admin` terdaftar dengan password `secret123`. Seseorang mengetik username `admin` dan password `Secret123` (huruf S kapital).

Apa return value pemeriksaan login, dan message apa yang tampil?

---

## Jawaban Latihan

Login **ditolak**. `Secret123` berbeda dari `secret123`, sehingga hash-nya pun berbeda. Dialog **Invalid username or password.** tampil, password field dikosongkan, dan login window tetap terbuka.

---

## Rangkuman Bagian 4

- Login memeriksa identitas sebelum data dapat diakses.
- Database hanya menyimpan hash, dan login membandingkan hash dengan hash.
- Error message dibuat umum, dan SHA-256 di sini hanya untuk latihan.

---

## Rangkuman Pertemuan 15

- JDBC menyimpan data ke database lewat `Connection`, `PreparedStatement`, dan `ResultSet`, yang ditutup dengan `try`-with-resources.
- Form memanggil repository untuk simpan, ubah, nonaktifkan, dan reload table; DbUtils menyingkat kodenya.
- Login membandingkan hash password, sehingga password asli tidak perlu disimpan.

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

1. Setiap anggota menghubungkan layar miliknya ke satu table SQLite (boleh MySQL atau PostgreSQL bila produk PBL memakainya).
2. Layar itu dapat menambah data, menampilkannya di `JTable`, dan mengubah atau menonaktifkan satu row. Delete dibuat hanya jika logic aplikasinya memerlukan.
3. Semua value dari user dikirim lewat `PreparedStatement` (tanpa SQL string concatenation).
4. `SQLException` ditampilkan lewat `JOptionPane`.

---

## Tugas Tahap 3: Login, Pengumpulan, dan Penilaian

Kelompok juga menambahkan satu layar login yang tampil sebelum layar utama. Password disimpan dalam bentuk hash.

Kumpulkan project NetBeans yang bisa dijalankan (zip), file database atau command pembuat table, screenshot tiap layar, dan daftar pemilik layar. Demonstrasikan: tambah data, tutup aplikasi, buka lagi.

Kriteria: data bertahan setelah dibuka ulang, `PreparedStatement` dipakai, connection ditutup, error ditampilkan, password database tidak ditulis di kode, login benar, dan pembagian layar yang adil.
