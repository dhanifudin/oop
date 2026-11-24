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

Pertemuan 13: **GUI dengan NetBeans Matisse (Bagian 1)**

Mengenal komponen Swing dan mengatur propertinya, selangkah demi selangkah

---

## Yang Akan Kamu Pelajari

- Cara kerja program GUI: menunggu aksi pengguna, bukan berjalan urut seperti program konsol
- Susunan sebuah jendela: `JFrame`, content pane, dan komponen di dalamnya
- Cara memakai NetBeans Matisse: menambah komponen dari Palette dan mengubah properti lewat panel Properties
- Cara mengatur properti komponen lewat panel dan lewat kode, lalu membaca nilainya kembali: `JLabel`, `JTextField`, `JTextArea`, `JPasswordField`, `JButton`
- Merangkai semuanya menjadi form pendaftaran mahasiswa yang pertama

<div class="tip-box">
Latihan pemrograman untuk materi hari ini tersedia di jobsheet Praktikum Pemrograman Berbasis Objek (RTI253008), Pertemuan 13.
</div>

---

## Peta Sesi Hari Ini

- **Sesi 1 (50')**: Dari konsol ke jendela
- **Sesi 2 (50')**: Matisse dan panel Properties
- **Sesi 3 (50')**: Label, kolom teks, dan tombol
- **Sesi 4 (50')**: Membangun form pendaftaran

---

<!-- _class: divider -->

# Bagian 1
## Dari Konsol ke Jendela

Sesi 1 dari 4

---

## Program Konsol Berjalan Urut, Program GUI Tidak

Program konsol seperti antrean di loket: pelanggan dilayani satu per satu menurut urutan. Program GUI seperti pelayan restoran: ia menunggu, lalu bereaksi ketika ada meja yang memanggil.

<div class="warn-box">
Tidak ada satu urutan tetap yang bisa ditulis untuk program GUI, sebab pengguna sendiri yang menentukan urutan aksinya.
</div>

---

## Mengapa Ini Penting?

Hampir semua aplikasi yang kamu pakai sehari-hari, di desktop, di ponsel, bahkan di halaman web, dibangun dengan pola yang sama: program menunggu, lalu bereaksi ketika sesuatu terjadi (tombol diklik, layar digeser, notifikasi masuk). Pola ini disebut pemrograman berbasis event.

<div class="term-box">
Programmer yang hanya terbiasa berpikir "urut dari atas ke bawah" akan bingung mengapa satu method GUI bisa terpanggil berkali-kali, atau tidak terpanggil sama sekali. Memahami pola event sejak awal jauh lebih murah daripada membongkar kebiasaan berpikir urut nanti.
</div>

---

## Event, Listener, dan Handler

![h:260 Satu klik pada tombol menghasilkan satu event yang menjalankan satu method handler](../assets/illustrations/event-callback-flow.svg)

<div class="term-box">
Saat pengguna mengklik tombol, tombol itu memancarkan sebuah <b>event</b>. <i>Listener</i> yang terpasang pada tombol menangkapnya, lalu menjalankan method <i>handler</i>. Hanya handler yang kamu tulis; kapan ia dipanggil ditentukan oleh pengguna.
</div>

---

## Semua Komponen Swing Bersaudara

<div class="cols wide">
<div>

![JLabel, JPanel, JTextField, JTextArea, JButton, JCheckBox, dan JRadioButton semuanya turunan JComponent](../assets/uml/p13-swing-family.png)

</div>
<div>

Komponen Swing diwariskan dari `JComponent` (inheritance, Pertemuan 6).

<div class="term-box">
Karena itu <code>setEnabled()</code> dan <code>setToolTipText()</code> ada di semua komponen. Pola properti yang kamu pelajari pada satu komponen berlaku untuk yang lain.
</div>

</div>
</div>

---

## Susunan Sebuah Jendela

![h:330 JFrame berisi content pane, content pane berisi JPanel, JPanel berisi komponen](../assets/illustrations/window-containment.svg)

<div class="term-box">
Sebuah <code>JFrame</code> tidak menampung komponen secara langsung, tetapi lewat <i>content pane</i> di dalamnya. Komponen dikelompokkan dalam <code>JPanel</code>, dan sebuah panel boleh berisi panel lain.
</div>

---

## Contoh Kode: Membuat Jendela Pertama

```java
JFrame frame = new JFrame("Registration");
frame.setSize(360, 240);
frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
frame.setLocationRelativeTo(null);
frame.setVisible(true);
```

Satu baris, satu properti jendela. Jendela baru muncul di layar ketika `setVisible(true)` dipanggil.

---

## Properti Jendela yang Sering Dipakai

| Properti | Pengaruh | Mengubah | Membaca |
|---|---|---|---|
| title | judul pada title bar | `setTitle("...")` | `getTitle()` |
| size | lebar dan tinggi | `setSize(w, h)` | `getSize()` |
| location | posisi di layar (`null` = tengah) | `setLocationRelativeTo(null)` | `getLocation()` |
| defaultCloseOperation | aksi saat tombol X ditekan | `setDefaultCloseOperation(...)` | `getDefaultCloseOperation()` |
| resizable | ukuran boleh diubah | `setResizable(false)` | `isResizable()` |
| visible | tampil atau tersembunyi | `setVisible(true)` | `isVisible()` |

<div class="tip-box">
Polanya sama untuk semua komponen: <code>setXxx(...)</code> mengubah properti, <code>getXxx()</code> (atau <code>isXxx()</code> untuk nilai benar/salah) membacanya.
</div>

---

## Kesalahan Umum: Jendela Tidak Muncul atau Program Tidak Berhenti

<div class="warn-box">
<b>Salah:</b> lupa memanggil <code>setVisible(true)</code>, atau lupa mengatur <code>setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE)</code>.
</div>

**Akibatnya:** tanpa `setVisible(true)` program berjalan tetapi tidak ada jendela di layar. Tanpa `EXIT_ON_CLOSE`, jendela tertutup saat tombol X ditekan, tetapi program tetap hidup di latar belakang. Kedua baris itu hampir selalu ada.

---

## Latihan

```java
JFrame frame = new JFrame("Hello");
frame.setSize(300, 200);
frame.setLocationRelativeTo(null);
```

Apa yang terlihat di layar setelah program ini dijalankan? Baris apa yang perlu ditambahkan agar jendela muncul dan program berhenti ketika jendela ditutup?

---

## Jawaban Latihan

**Tidak ada jendela yang terlihat**, sebab `setVisible(true)` tidak pernah dipanggil. Tambahkan `frame.setVisible(true);` agar jendela muncul, dan `frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);` agar program ikut berhenti ketika jendela ditutup.

---

## Rangkuman Bagian 1

- Program GUI tidak berjalan urut; ia menunggu dan bereaksi lewat event, listener, dan handler.
- Jendela (`JFrame`) berisi content pane, content pane berisi panel dan komponen; semua komponen Swing bersaudara lewat `JComponent`.
- Properti diubah dengan `setXxx(...)` dan dibaca dengan `getXxx()` atau `isXxx()`.

Selanjutnya: Bagian 2 memperkenalkan NetBeans Matisse, alat yang menambah komponen dan mengubah propertinya tanpa mengetik kode.

---

<!-- _class: divider -->

# Bagian 2
## Matisse dan Panel Properties

Sesi 2 dari 4

---

## Mengapa Ini Penting?

Menulis komponen dan propertinya lewat kode masih mudah untuk tiga komponen, tetapi cepat merepotkan untuk tiga puluh. Karena itu hampir semua platform punya alat visual: Android Studio punya Layout Editor, Xcode punya Interface Builder, banyak alat web punya page builder.

<div class="term-box">
NetBeans punya <b>Matisse</b>. Kamu menyusun tampilan secara visual, NetBeans menuliskan kodenya di balik layar. Gagasannya sama di semua alat: memisahkan "bagaimana bentuknya" (disusun visual) dari "bagaimana perilakunya" (ditulis sebagai kode).
</div>

---

## Ruang Kerja Matisse

![h:400 Empat area Matisse: Palette, Inspector, Design area, dan Properties](../assets/illustrations/matisse-workspace.svg)

Empat area ini dipakai sepanjang pertemuan: **Palette** (sumber komponen), **Inspector** (daftar komponen), **Design area** (tempat menyusun), dan **Properties** (nilai komponen terpilih).

---

## Langkah 1: Menambah Komponen

1. Klik kanan paket, pilih **New > JFrame Form**, lalu beri nama `RegistrationFrame`.
2. Buka tab **Design**.
3. Pilih komponen di **Palette**, misalnya **Button**.
4. Klik di area form untuk meletakkannya.
5. Klik kanan komponen, pilih **Change Variable Name...**, lalu ganti `jButton1` menjadi `saveButton`.

<div class="tip-box">
Nama variabel yang jelas (<code>saveButton</code>, <code>nameField</code>) membuat kodemu terbaca, dan nama handler yang dibuat NetBeans ikut jelas: <code>saveButtonActionPerformed</code>.
</div>

---

## Langkah 2: Mengubah Properti Lewat Panel

1. Klik komponen di form atau di Inspector.
2. Cari properti yang dituju di panel **Properties**, misalnya `text`.
3. Ketik nilai baru (`Save`), lalu tekan Enter.
4. Lihat hasilnya langsung di tab **Design**.

<div class="tip-box">
Tombol "..." di sisi kanan beberapa properti (misalnya <code>font</code>) membuka editor khusus untuk properti itu.
</div>

---

## Dari Panel ke Kode

![h:350 Tiga baris di panel Properties menjadi tiga pemanggilan setter di Generated Code](../assets/illustrations/panel-to-code.svg)

<div class="term-box">
Setiap baris yang kamu ubah di panel menjadi satu pemanggilan setter di blok <i>Generated Code</i>. Panel dan kode adalah dua jalan menuju hasil yang sama.
</div>

---

## Peta Properti yang Sering Dipakai

| Properti | Pengaruh | Mengubah |
|---|---|---|
| text | tulisan pada komponen | `setText("...")` |
| font | jenis dan ukuran huruf | `setFont(...)` |
| foreground | warna tulisan | `setForeground(...)` |
| background | warna latar | `setBackground(...)` |
| opaque | latar benar-benar digambar | `setOpaque(true)` |
| enabled | bisa dipakai, atau abu-abu | `setEnabled(false)` |
| visible | tampil atau tersembunyi | `setVisible(false)` |
| toolTipText | tulisan saat kursor diam di atas komponen | `setToolTipText("...")` |

<div class="warn-box">
<code>background</code> pada <code>JLabel</code> tidak terlihat sebelum <code>opaque</code> diatur <code>true</code>.
</div>

---

## Panel atau Kode? Lihat Kapan Nilainya Ditentukan

| Nilai | Lewat | Contoh |
|---|---|---|
| Sudah pasti saat mendesain | panel Properties | teks tombol, tooltip, ukuran font |
| Bergantung data atau aksi pengguna | kode di handler | isi label hasil, tombol menjadi abu-abu setelah diklik |

<div class="term-box">
Di balik layar keduanya sama: <b>satu panggilan setter</b>. Yang membedakan hanya kapan nilainya diketahui, saat kamu mendesain atau saat program berjalan.
</div>

---

## Kesalahan Umum: Mengedit Langsung Blok Generated Code

<div class="warn-box">
<b>Salah:</b> menambahkan baris sendiri (misalnya mengubah warna komponen) di dalam <code>initComponents()</code>, blok abu-abu yang dijaga NetBeans.
</div>

**Benar:** NetBeans menulis ULANG seluruh isi blok itu setiap kali desain di tab Design diubah, tanpa peringatan. Baris yang kamu tambahkan di dalamnya akan hilang. Tulis kode tambahan di luar blok, misalnya di constructor setelah `initComponents()`.

---

## Latihan

Seorang mahasiswa menambahkan `nameField.setBackground(Color.YELLOW);` di dalam `initComponents()`, lalu kembali ke tab Design dan menggeser posisi `saveButton` sedikit.

Apa yang terjadi pada baris yang baru ditambahkan itu? Di mana seharusnya baris itu ditulis?

---

## Jawaban Latihan

**Baris itu hilang.** Mengubah apa pun di tab Design membuat NetBeans menulis ulang isi `initComponents()` dari awal. Tempat yang benar adalah constructor, setelah pemanggilan `initComponents()`, di luar blok yang dijaga NetBeans.

---

## Rangkuman Bagian 2

- Matisse punya empat area: Palette, Inspector, Design area, dan Properties; komponen ditambah dengan klik, propertinya diubah di panel.
- Setiap baris di panel menjadi satu setter di Generated Code; nilai yang baru diketahui saat program berjalan ditulis sendiri lewat kode.
- Blok Generated Code ditimpa ulang, jadi kode sendiri ditulis di luar blok itu.

Selanjutnya: Bagian 3 memakai alat ini satu komponen demi satu komponen, dengan resep yang sama.

---

<!-- _class: divider -->

# Bagian 3
## Label, Kolom Teks, dan Tombol

Sesi 3 dari 4

---

## Resep yang Sama untuk Setiap Komponen

1. **Kenali:** untuk apa komponen ini dipakai.
2. **Tambahkan:** seret dari Palette ke form.
3. **Atur properti lewat panel:** ubah satu nilai di Properties.
4. **Lihat kodenya:** baca baris yang ditulis NetBeans di Generated Code.
5. **Tulis sendiri:** ubah dan baca nilai yang sama lewat kode (setter dan getter).
6. **Telusuri:** ikuti apa yang tampil di jendela.

<div class="tip-box">
Resep yang sama dipakai untuk semua komponen hari ini dan di Pertemuan 14.
</div>

---

## JLabel: Tulisan yang Tidak Diketik Pengguna

<div class="cols wide">
<div>

![Label dalam keadaan bawaan, huruf tebal besar, tulisan biru, latar kuning, dan tombol nonaktif](../assets/screenshots/pertemuan-13/p13-common-properties.png)

</div>
<div>

Label seperti papan petunjuk di samping kolom formulir: ia menjelaskan, pengguna tidak mengetik di dalamnya.

<div class="term-box">
Properti utama: <code>text</code>, <code>font</code>, <code>foreground</code>, <code>horizontalAlignment</code>, dan <code>opaque</code> bersama <code>background</code>. Isi label dibaca dengan <code>getText()</code>.
</div>

</div>
</div>

---

## JTextField: Kolom Isian Satu Baris

![h:130 Label Name, kolom isian, dan tombol Save](../assets/screenshots/pertemuan-13/p13-label-field-button.png)

Kolom isian seperti kolom pada formulir kertas: pengguna menulis satu baris. Dari kode, isinya dibaca dengan `getText()` dan diubah dengan `setText(...)`.

---

## Properti JTextField

<div class="cols">
<div>

| Properti | Mengubah |
|---|---|
| text | `setText("...")` |
| columns | `setColumns(16)` |
| editable | `setEditable(false)` |
| enabled | `setEnabled(false)` |
| horizontalAlignment | `setHorizontalAlignment(...)` |
| toolTipText | `setToolTipText("...")` |

</div>
<div>

![Kolom teks: bawaan, berisi teks, tidak bisa diedit, nonaktif, dan rata kanan](../assets/screenshots/pertemuan-13/p13-textfield-states.png)

</div>
</div>

---

## Contoh Kode: Membaca dan Mengubah Kolom Teks

```java
String name = nameField.getText().trim();
nameField.setText("");
nameField.setEditable(false);
nameField.requestFocus();
```

`getText()` membaca isi, `setText("")` mengosongkan, `setEditable(false)` mengunci isian, dan `requestFocus()` memindahkan kursor ke kolom itu.

---

## Telusuri: Membaca Kolom Teks

```java
String name = nameField.getText().trim();
summaryLabel.setText("Hello, " + name);
```

1. Pengguna mengetik `  Nadia ` (dengan spasi di awal dan akhir).
2. `getText()` mengembalikan `"  Nadia "`.
3. `trim()` membuang spasi di kedua ujung: `"Nadia"`.
4. Label menampilkan **Hello, Nadia**.

---

## JTextArea dan JPasswordField

<div class="cols">
<div>

![Teks banyak baris di dalam JScrollPane](../assets/screenshots/pertemuan-13/p13-textarea.png)

`JTextArea` untuk teks banyak baris. Letakkan di dalam `JScrollPane`; atur `rows`, `columns`, dan `lineWrap`.

</div>
<div>

![Kolom teks biasa dibandingkan kolom sandi](../assets/screenshots/pertemuan-13/p13-passwordfield.png)

`JPasswordField` menyamarkan ketikan. Bacalah dengan `getPassword()` (hasilnya `char[]`), bukan `getText()`.

</div>
</div>

---

## JButton: Tombol yang Memicu Event

<div class="cols">
<div>

Tombol seperti bel pintu: ditekan, lalu sesuatu terjadi.

| Properti | Mengubah |
|---|---|
| text | `setText("...")` |
| enabled | `setEnabled(false)` |
| mnemonic | `setMnemonic('S')` |
| toolTipText | `setToolTipText("...")` |
| font | `setFont(...)` |

</div>
<div>

![Tombol: bawaan, teks diganti, nonaktif, dengan mnemonic, dan huruf tebal](../assets/screenshots/pertemuan-13/p13-button-states.png)

</div>
</div>

---

## Telusuri: Klik Tombol, Handler Berjalan

```java
private void saveButtonActionPerformed(java.awt.event.ActionEvent evt) {
    summaryLabel.setText("Saved");
}
```

1. Pengguna mengklik `saveButton`.
2. Swing membuat sebuah `ActionEvent`.
3. Listener, yang dipasang NetBeans saat kamu klik ganda tombol, memanggil `saveButtonActionPerformed`.
4. Isi method berjalan: label menampilkan **Saved**. Klik lagi, handler berjalan lagi.

---

## Kesalahan Umum: Mengira Spasi Berarti Kosong

<div class="warn-box">
<b>Salah:</b> memeriksa isian dengan <code>nameField.getText().isEmpty()</code>, lalu menganggap kolom yang berisi hanya spasi sudah terisi.
</div>

**Benar:** `"   "` bukan string kosong, jadi `isEmpty()` bernilai `false`. Buang spasi dulu: `nameField.getText().trim().isEmpty()`.

---

## Latihan

```java
nameField.setEditable(false);
nameField.setText("A001");
```

Apakah pengguna bisa mengetik di kolom itu? Apakah kode masih bisa mengubah isinya lagi dengan `setText(...)`? Apa bedanya dengan `setEnabled(false)`?

---

## Jawaban Latihan

Pengguna **tidak bisa** mengetik, tetapi kode **masih bisa** mengubah isinya lewat `setText(...)`. Kolom tampil normal dan teksnya masih bisa dipilih dan disalin. Dengan `setEnabled(false)`, kolom tampil abu-abu dan tidak bisa dipakai sama sekali.

---

## Rangkuman Bagian 3

- Resep tiap komponen: kenali, tambahkan, ubah lewat panel, lihat kodenya, tulis sendiri, telusuri.
- `JLabel` menampilkan tulisan; `JTextField`, `JTextArea`, dan `JPasswordField` menerima isian dan dibaca lewat `getText()` atau `getPassword()`; `JButton` memicu handler.
- `editable` mengunci isian dari pengguna, `enabled` menonaktifkan seluruh komponen.

Selanjutnya: Bagian 4 menggabungkan semua komponen ini menjadi satu form pendaftaran.

---

<!-- _class: divider -->

# Bagian 4
## Membangun Form Pendaftaran

Sesi 4 dari 4

---

## Rencanakan Form di Kertas Dulu

```
Student Registration
Name:  [______________]
NIM:   [______________]
        [Save] [Clear]
Registered: ...
```

| Data | Komponen |
|---|---|
| teks penjelas | `JLabel` |
| nama dan NIM | `JTextField` |
| aksi | `JButton` |
| hasil | `JLabel` |

---

## Langkah A: Susun Komponen

<div class="cols wide">
<div>

![Form pendaftaran: kolom nama, kolom NIM, tombol Save dan Clear](../assets/screenshots/pertemuan-13/p13-registration-v1.png)

</div>
<div>

1. Dua `JLabel` dan dua `JTextField`.
2. Dua `JButton`: Save dan Clear.
3. Satu `JLabel` untuk hasil.
4. Beri nama variabel: `nameField`, `nimField`, `saveButton`, `clearButton`, `summaryLabel`.

</div>
</div>

---

## Langkah B: Atur Properti Satu per Satu

| Komponen | Properti | Nilai |
|---|---|---|
| nameLabel, nimLabel | text | `Name:`, `NIM:` |
| nameField, nimField | columns | `22` |
| saveButton | text | `Save` |
| clearButton | text | `Clear` |
| summaryLabel | text | (satu spasi) |

Semua nilai ini sudah pasti saat mendesain, jadi diatur lewat panel Properties.

---

## Contoh Kode: Tombol Save

```java
private void saveButtonActionPerformed(java.awt.event.ActionEvent evt) {
    String name = nameField.getText().trim();
    String nim = nimField.getText().trim();
    summaryLabel.setText("Registered: " + name + " (" + nim + ")");
}
```

Klik ganda **Save** di tab Design; NetBeans membuat kerangka method, kamu mengisi tiga baris di dalamnya.

---

## Telusuri: Mengisi Form lalu Klik Save

<div class="cols wide">
<div>

![Form setelah Save: label hasil menampilkan Registered: Nadia Putri (254107020001)](../assets/screenshots/pertemuan-13/p13-registration-v1-saved.png)

</div>
<div>

1. Pengguna mengisi Name dan NIM.
2. Klik **Save**.
3. Handler membaca kedua kolom lewat `getText().trim()`.
4. `summaryLabel.setText(...)` menampilkan hasilnya.

</div>
</div>

---

## Contoh Kode: Tombol Clear

```java
private void clearButtonActionPerformed(java.awt.event.ActionEvent evt) {
    nameField.setText("");
    nimField.setText("");
    summaryLabel.setText(" ");
    nameField.requestFocus();
}
```

Dua kolom dan label hasil dikosongkan, lalu kursor kembali ke kolom Name supaya pengguna bisa langsung mengetik lagi.

---

## Properti Lewat Kode: Constructor

```java
public RegistrationFrame() {
    initComponents();
    setLocationRelativeTo(null);
    nameField.setToolTipText("Full name");
    saveButton.setMnemonic('S');
}
```

<div class="warn-box">
<code>initComponents()</code> harus yang pertama: sebelum itu, <code>nameField</code> dan <code>saveButton</code> belum dibuat (<code>null</code>), sehingga baris di bawahnya melempar <code>NullPointerException</code>.
</div>

---

## EventQueue.invokeLater(): GUI di Thread yang Tepat

```java
public static void main(String[] args) {
    java.awt.EventQueue.invokeLater(() -> new RegistrationFrame().setVisible(true));
}
```

<div class="term-box">
Komponen Swing wajib dibuat dan diubah dari satu thread khusus, yaitu <i>Event Dispatch Thread</i>, tempat semua event diproses satu per satu. <code>invokeLater(...)</code> menjadwalkan pembuatan jendela di thread itu. NetBeans menuliskan pola ini otomatis di <code>main()</code>.
</div>

---

## Latihan

Pengguna mengisi Name dengan `  Budi ` dan NIM dengan `123`, lalu mengklik **Save**, kemudian **Clear**.

Apa isi `summaryLabel` setelah Save? Apa isi kedua kolom dan di mana kursor berada setelah Clear?

---

## Jawaban Latihan

Setelah Save: **Registered: Budi (123)** (spasi di sekitar nama sudah dibuang oleh `trim()`). Setelah Clear: kedua kolom kosong, `summaryLabel` berisi satu spasi, dan kursor berada di kolom Name berkat `nameField.requestFocus()`.

---

## Rangkuman Bagian 4

- Rencanakan form di kertas, lalu pilih komponen untuk tiap data.
- Nilai yang pasti saat mendesain diatur lewat panel; nilai yang bergantung aksi pengguna ditulis di handler.
- Constructor memanggil `initComponents()` lebih dulu, dan `main()` membuat jendela lewat `invokeLater(...)`.

---

## Rangkuman Pertemuan 13

- Program GUI berbasis event: handler menunggu dan bereaksi terhadap aksi pengguna.
- Properti komponen diubah lewat panel Properties atau lewat setter di kode; keduanya menghasilkan efek yang sama.
- `JLabel`, `JTextField`, `JTextArea`, `JPasswordField`, dan `JButton` dipakai dengan resep yang sama: kenali, tambahkan, atur, lihat kodenya, tulis sendiri, telusuri.

---

<!-- _class: lead -->

# Referensi

Deitel, *Java How to Program*, bab GUI Components dan Event Handling

Oracle Java Tutorials: ["Creating a GUI With Swing"](https://docs.oracle.com/javase/tutorial/uiswing/TOC.html), ["Using Swing Components"](https://docs.oracle.com/javase/tutorial/uiswing/components/index.html)

Apache NetBeans: ["Java GUI Applications Learning Trail"](https://netbeans.apache.org/tutorial/main/kb/docs/matisse/)

Latihan pemrograman untuk materi ini tersedia di jobsheet Praktikum Pemrograman Berbasis Objek (RTI253008), Pertemuan 13

---

## Tugas Kelompok: Prototipe Swing untuk Produk PBL

Kerjakan bersama kelompok PBL-mu, untuk produk PBL yang sama.

- Prototipe menampilkan layar-layar utama produk sebagai aplikasi desktop Swing, tanpa database dan tanpa logika bisnis.
- Dikerjakan dalam dua tahap: Pertemuan 13 (layar dasar) dan Pertemuan 14 (pilihan, tabel, dan validasi).
- Hasil akhir: satu proyek NetBeans yang bisa dijalankan, ditambah screenshot tiap layar.

<div class="tip-box">
Produk PBL-mu berbasis web, tetapi layar-layarnya (login, daftar data, form tambah, detail) tetap bisa dirancang dengan komponen Swing yang sama.
</div>

---

## Tahap 1 (Pertemuan 13): Layar Dasar

1. Kelompok menyepakati 4 sampai 6 layar utama produk (misalnya login, daftar, form tambah, detail). Setiap anggota memegang minimal satu layar.
2. Tiap anggota membuat layarnya sebagai `JFrame Form` di NetBeans, dengan nama kelas dan nama variabel yang jelas, memakai `JLabel`, `JTextField`, `JButton` (dan `JTextArea` atau `JPasswordField` bila perlu). Properti diatur lewat panel Properties.
3. Minimal satu properti per layar diatur lewat kode di constructor, setelah `initComponents()`.
4. Satu tombol (misalnya Save) menampilkan hasilnya di sebuah label, seperti pada form pendaftaran.

**Hasil Tahap 1:** layar milik setiap anggota bisa dijalankan.
