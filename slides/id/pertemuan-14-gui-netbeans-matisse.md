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

Pertemuan 14: **GUI dengan NetBeans Matisse (Bagian 2)**

Komponen pilihan, daftar, tabel, dan dialog

---

## Yang Akan Kamu Pelajari

- Komponen pilihan: `JCheckBox`, `JRadioButton` (dengan `ButtonGroup`), dan `JComboBox`, serta cara membaca pilihan pengguna
- Daftar dan tabel: `JList` dan `JTable` beserta model-nya, dan cara mengetahui baris yang sedang dipilih
- Perbandingan menata tampilan dengan kode dan dengan NetBeans Matisse
- Dialog (`JOptionPane` dan `JDialog`) dan validasi input sebelum dipakai
- Menyelesaikan form pendaftaran mahasiswa dari Pertemuan 13

<div class="tip-box">
Latihan pemrograman untuk materi hari ini tersedia di jobsheet Praktikum Pemrograman Berbasis Objek (RTI253008), Pertemuan 14.
</div>

---

## Peta Sesi Hari Ini

- **Sesi 1 (50')**: Komponen pilihan
- **Sesi 2 (50')**: Daftar dan tabel
- **Sesi 3 (50')**: Menata tampilan, dengan kode atau dengan NetBeans
- **Sesi 4 (50')**: Dialog dan validasi

---

<!-- _class: divider -->

# Bagian 1
## Komponen Pilihan

Sesi 1 dari 4

---

## Mengapa Ini Penting?

Kolom teks membiarkan pengguna mengetik apa saja: "Informatics Engineering", "Informatika", atau salah ketik. Komponen pilihan menyediakan jawaban yang sah, sehingga pengguna hanya bisa memilih, bukan menebak.

<div class="term-box">
Mencegah input yang salah sejak desain lebih murah daripada memeriksa dan menolaknya sesudah diketik. Karena itu aplikasi nyata memakai kotak centang, tombol pilihan, dan daftar pilihan di mana pun jawabannya terbatas.
</div>

---

## JCheckBox: Pilihan yang Boleh Banyak

<div class="cols wide">
<div>

![Tiga kotak centang, satu dicentang, dan dua tombol pilihan dengan satu terpilih](../assets/screenshots/pertemuan-14/p14-checkbox-radio.png)

</div>
<div>

Seperti daftar periksa: tiap kotak berdiri sendiri, boleh dicentang semua, sebagian, atau tidak sama sekali.

<div class="term-box">
Properti: <code>text</code>, <code>selected</code>, <code>enabled</code>.<br>
Mengubah: <code>setSelected(true)</code><br>
Membaca: <code>isSelected()</code>
</div>

</div>
</div>

---

## JRadioButton: Pilih Salah Satu

Tombol pilihan seperti tombol di radio lama: menekan satu membuat yang lain terlepas. Agar beberapa tombol saling meniadakan, mereka harus berada dalam satu `ButtonGroup`.

1. Di Matisse, seret **Button Group** dari Palette ke form (muncul di Inspector sebagai `buttonGroup1`).
2. Pilih tiap radio, atur properti `buttonGroup` ke `buttonGroup1`.
3. Atur `selected = true` pada satu radio sebagai pilihan awal.

```java
genderGroup.add(maleRadio);
genderGroup.add(femaleRadio);
```

---

## Kesalahan Umum: Tombol Pilihan Tanpa ButtonGroup

<div class="cols">
<div>

<div class="warn-box">
<b>Salah:</b> dua <code>JRadioButton</code> dibiarkan tanpa <code>ButtonGroup</code>.
</div>

**Akibatnya:** kedua tombol bisa terpilih bersamaan, sehingga `maleRadio.isSelected()` dan `femaleRadio.isSelected()` sama-sama `true`. Pilihan "salah satu" tidak lagi berlaku.

</div>
<div>

![Dua tombol pilihan Male dan Female terpilih bersamaan karena tidak ada ButtonGroup](../assets/screenshots/pertemuan-14/p14-radio-nogroup.png)

</div>
</div>

---

## JComboBox: Memilih dari Daftar Tertutup

<div class="cols">
<div>

Seperti menu makanan: daftarnya tersembunyi sampai dibuka, lalu satu item dipilih.

| Properti | Mengubah |
|---|---|
| model | daftar item (editor "...") |
| selectedIndex | `setSelectedIndex(1)` |
| editable | `setEditable(false)` |
| enabled | `setEnabled(false)` |

</div>
<div>

![Kotak pilihan: item kedua dipilih, versi nonaktif, dan tampilan terbuka](../assets/screenshots/pertemuan-14/p14-combo.png)

</div>
</div>

---

## Contoh Kode: Membaca Pilihan Pengguna

```java
boolean reading = readingCheck.isSelected();
String gender = maleRadio.isSelected() ? "Male" : "Female";
String program = (String) programCombo.getSelectedItem();
int index = programCombo.getSelectedIndex();
```

`isSelected()` membaca kotak centang dan tombol pilihan. `getSelectedItem()` mengembalikan `Object`, sehingga perlu di-cast ke `String`; `getSelectedIndex()` mengembalikan urutan item (mulai dari 0).

---

## Telusuri: Membaca Tiga Pilihan

1. Pengguna mencentang **Reading**.
2. Pengguna memilih tombol **Female**.
3. Pengguna membuka kotak pilihan dan memilih **Information Systems** (item kedua).
4. Hasilnya: `readingCheck.isSelected()` bernilai `true`, `maleRadio.isSelected()` bernilai `false`, `getSelectedItem()` mengembalikan `"Information Systems"`, `getSelectedIndex()` mengembalikan `1`.

---

## Latihan

Pengguna mencentang **Coding** dan **Music**, tidak mencentang **Reading**, lalu memilih tombol **Female**.

Berapa nilai `readingCheck.isSelected()`, `codingCheck.isSelected()`, `musicCheck.isSelected()`, dan `maleRadio.isSelected()`?

---

## Jawaban Latihan

`readingCheck.isSelected()` bernilai **false**, `codingCheck.isSelected()` **true**, `musicCheck.isSelected()` **true**, dan `maleRadio.isSelected()` **false**, sebab memilih **Female** otomatis melepaskan **Male** dalam `ButtonGroup` yang sama. Kotak centang tidak saling memengaruhi.

---

## Rangkuman Bagian 1

- `JCheckBox` berdiri sendiri; `JRadioButton` saling meniadakan hanya jika berada dalam satu `ButtonGroup`.
- `JComboBox` memilih dari daftar tertutup; isinya diatur lewat properti `model`.
- Pilihan dibaca dengan `isSelected()`, `getSelectedItem()`, dan `getSelectedIndex()`.

Selanjutnya: Bagian 2 membahas komponen yang menampilkan banyak data sekaligus: daftar dan tabel.

---

<!-- _class: divider -->

# Bagian 2
## Daftar dan Tabel

Sesi 2 dari 4

---

## Mengapa Ini Penting?

Hampir setiap aplikasi menampilkan kumpulan data: daftar kontak, pesan masuk, produk, atau mahasiswa yang sudah terdaftar. Pengguna lalu memilih satu baris dan menjalankan aksi padanya.

<div class="term-box">
Pola "tampilkan banyak data, pilih satu, lakukan aksi" ada di e-mail client, pengelola berkas, sampai aplikasi spreadsheet. Menguasainya sekali berarti kamu tahu cara kerja antarmuka berbasis daftar di mana pun.
</div>

---

## JList: Daftar yang Bisa Dipilih

Seperti daftar belanja: item tersusun ke bawah dan satu item bisa ditandai.

```java
DefaultListModel<String> model = new DefaultListModel<>();
model.addElement("OOP");
model.addElement("Database");
courseList.setModel(model);
```

Properti utama: `model` (isi daftar) dan `selectionMode` (satu atau banyak item).

---

## Tampilan dan Data Dipisah: Model

![Daftar mata kuliah di kiri dan tabel mahasiswa di kanan](../assets/screenshots/pertemuan-14/p14-list-table.png)

<div class="term-box">
<code>JList</code> dan <code>JTable</code> hanya <i>menampilkan</i> data; yang menyimpannya adalah <b>model</b> (<code>DefaultListModel</code>, <code>DefaultTableModel</code>). Mengubah model otomatis mengubah tampilan, seperti papan pengumuman yang mengikuti isi arsipnya.
</div>

---

## JTable: Tabel Baris dan Kolom

1. Seret **Table** dari Palette ke form; NetBeans otomatis membungkusnya dengan **Scroll Pane**.
2. Pilih tabel, buka properti `model`, klik "...", lalu atur kolom di **Table Contents** (misalnya `NIM`, `Name`, `Program`).
3. Kosongkan baris data: tabel akan diisi lewat kode.
4. Beri nama variabel `studentTable`.

<div class="tip-box">
Tabel selalu diletakkan di dalam <code>JScrollPane</code> supaya judul kolom tampil dan baris bisa digulir.
</div>

---

## Contoh Kode: Mengubah Isi Tabel

```java
DefaultTableModel model = (DefaultTableModel) studentTable.getModel();
model.addRow(new Object[]{"254107020001", "Nadia", "Informatics"});
model.removeRow(0);
model.setRowCount(0);
```

`addRow` menambah satu baris, `removeRow` menghapus baris tertentu, dan `setRowCount(0)` mengosongkan seluruh tabel.

---

## Telusuri: Menambah Baris ke Tabel

```java
model.addRow(new Object[]{"254107020001", "Nadia", "Informatics"});
model.addRow(new Object[]{"254107020002", "Sari", "Information Systems"});
```

1. Dua baris ditambahkan ke model, urut dari atas.
2. `JTable` menggambar ulang dirinya dari model.
3. Tampil dua baris: **Nadia** di baris 0 dan **Sari** di baris 1. Indeks baris dimulai dari 0.

---

## Baris Terpilih: getSelectedRow()

<div class="cols">
<div>

```java
int row = studentTable.getSelectedRow();
if (row < 0) {
    return;
}
Object nim = studentTable.getValueAt(row, 0);
```

`getSelectedRow()` mengembalikan indeks baris yang disorot, atau `-1` bila belum ada yang dipilih. `getValueAt(baris, kolom)` mengambil isi sel.

</div>
<div>

![Tabel dengan satu baris dipilih dan tombol Deactivate aktif](../assets/screenshots/pertemuan-14/p14-selection-row.png)

</div>
</div>

---

## Mencegah, Bukan Hanya Menangani: Tombol Mengikuti Pilihan

<div class="cols">
<div>

![Tanpa baris terpilih, tombol Deactivate nonaktif](../assets/screenshots/pertemuan-14/p14-selection-none.png)

</div>
<div>

```java
studentTable.getSelectionModel()
    .addListSelectionListener(evt -> {
        deactivateButton.setEnabled(
            studentTable.getSelectedRow() >= 0);
    });
```

Tombol Deactivate nonaktif sampai ada baris dipilih, sehingga error "belum memilih baris" dicegah lewat desain.

</div>
</div>

---

## Kesalahan Umum: Cast ke TableModel

<div class="warn-box">
<b>Salah:</b> menulis <code>TableModel model = studentTable.getModel();</code> lalu memanggil <code>model.addRow(...)</code>.
</div>

**Benar:** interface `TableModel` tidak punya `addRow()` atau `removeRow()`; hanya `DefaultTableModel` yang punya. Gunakan cast eksplisit: `(DefaultTableModel) studentTable.getModel()`.

---

## Latihan

Tabel belum memiliki baris yang dipilih. Kode berikut dijalankan:

```java
int row = studentTable.getSelectedRow();
String nim = (String) studentTable.getValueAt(row, 0);
```

Apa yang terjadi, dan bagaimana mencegahnya dengan dua cara?

---

## Jawaban Latihan

`getSelectedRow()` mengembalikan `-1`, lalu `getValueAt(-1, 0)` melempar `ArrayIndexOutOfBoundsException`. **Cara 1:** periksa `if (row < 0) { return; }` sebelum memakai indeks. **Cara 2:** nonaktifkan tombol aksi lewat `ListSelectionListener` sehingga kode ini tidak pernah terpanggil tanpa baris terpilih.

---

## Rangkuman Bagian 2

- `JList` dan `JTable` menampilkan data dari model; mengubah model mengubah tampilan.
- Baris tabel ditambah dengan `addRow`, dihapus dengan `removeRow`, dan dikosongkan dengan `setRowCount(0)` lewat `DefaultTableModel`.
- `getSelectedRow()` bernilai `-1` bila belum ada pilihan; `ListSelectionListener` dipakai untuk mengaktifkan tombol hanya saat baris dipilih.

Selanjutnya: Bagian 3 membandingkan dua cara menata tampilan form: lewat kode dan lewat NetBeans.

---

<!-- _class: divider -->

# Bagian 3
## Menata Tampilan: dengan Kode atau dengan NetBeans

Sesi 3 dari 4

---

## Mengapa Ini Penting?

Komponen yang hanya ditambahkan tanpa diatur akan menumpuk di satu tempat. Menata tampilan sering menjadi bagian yang paling memakan waktu saat membuat GUI.

<div class="term-box">
Karena itu penting tahu dua cara menatanya beserta kelebihannya masing-masing: lewat kode, atau lewat NetBeans Matisse. Memilih cara yang tepat menghemat waktu dan mengurangi bug tampilan.
</div>

---

## Siapa yang Menentukan Posisi? Layout Manager

Komponen tidak menentukan posisinya sendiri. Sebuah panel punya <i>layout manager</i>, objek yang mengatur di mana tiap komponen diletakkan, seperti petugas tata ruang yang menempatkan meja dan kursi.

<div class="term-box">
Panel memanggil layout manager setiap kali ukurannya berubah. Pilihan layout manager menentukan susunan: berderet, berpetak, atau mengisi tepi. Kita tidak mempelajari semua jenisnya; cukup tahu bahwa ada yang mengatur, dan bahwa kode maupun Matisse memakainya.
</div>

---

## Menata dengan Kode

```java
JPanel form = new JPanel(new GridLayout(2, 2, 6, 6));
form.add(new JLabel("NIM:"));
form.add(new JTextField(10));
form.add(new JLabel("Name:"));
form.add(new JTextField(10));
form.setBorder(BorderFactory.createTitledBorder("Student data"));
frame.add(form);
frame.pack();
```

Panel dibuat dengan layout petak 2 x 2, komponen ditambahkan berurutan, lalu `pack()` mengukur jendela mengikuti isinya.

---

## Menata dengan NetBeans Matisse

1. Seret komponen dari Palette ke form.
2. Garis bantu (snap guide) muncul saat komponen dekat tepi atau komponen lain; lepaskan di garis itu.
3. Tarik pegangan komponen untuk mengubah ukurannya.
4. NetBeans menuliskan kode `GroupLayout` di Generated Code:

```java
layout.setHorizontalGroup(
    layout.createParallelGroup(GroupLayout.Alignment.LEADING)
        .addGroup(layout.createSequentialGroup()
            .addContainerGap()
            .addComponent(nameLabel)
            .addComponent(nameField))
);
```

---

## Perbandingan: dengan Kode dan dengan NetBeans

| Aspek | Dengan kode | Dengan NetBeans Matisse |
|---|---|---|
| Cara kerja | ketik kode, jalankan untuk melihat hasil | seret di tab Design, hasil langsung terlihat |
| Kode tata letak | ditulis sendiri, pendek | ditulis otomatis, panjang |
| Mengubah posisi | edit kode, jalankan ulang | seret komponen lagi |
| Kontrol | penuh sampai detail | cukup untuk sebagian besar form |
| Yang perlu dijaga | perhitungan posisi dan ukuran | jangan mengedit blok Generated Code |
| Butuh NetBeans | tidak | ya |

---

## Kapan Memilih yang Mana?

<div class="cols">
<div>

<div class="term-box">
<b>Dengan kode</b> bila tampilan sederhana, komponennya dibuat saat program berjalan (misalnya jumlah tombol bergantung data), atau kamu tidak memakai NetBeans.
</div>

</div>
<div>

<div class="term-box">
<b>Dengan Matisse</b> bila form tetap dan berisi banyak komponen, atau tampilannya sering diubah.
</div>

</div>
</div>

<div class="tip-box">
Keduanya boleh digabung: kerangka form disusun di Matisse, sedangkan hal yang bergantung data atau aksi pengguna ditulis lewat kode, di luar blok Generated Code.
</div>

---

## Properti Tampilan: Border dan Ukuran

<div class="cols">
<div>

| Properti | Mengubah |
|---|---|
| border | `setBorder(...)` |
| preferredSize | `setPreferredSize(...)` |
| pack | `pack()` |
| location | `setLocationRelativeTo(null)` |
| resizable | `setResizable(false)` |

</div>
<div>

![Panel dengan border berjudul Student data berisi dua pasang label dan kolom isian](../assets/screenshots/pertemuan-14/p14-titledborder.png)

</div>
</div>

---

## Kesalahan Umum: Menata dengan Koordinat Tetap

<div class="warn-box">
<b>Salah:</b> memakai <code>setLayout(null)</code> lalu menetapkan posisi tiap komponen dengan <code>setBounds(x, y, lebar, tinggi)</code>.
</div>

**Akibatnya:** tampilan pas di layarmu, tetapi terpotong atau berantakan di layar dan ukuran huruf yang berbeda, dan jendela tidak menyesuaikan saat ukurannya diubah. Layout manager (termasuk `GroupLayout` buatan Matisse) menyesuaikan diri otomatis.

---

## Latihan

Seorang mahasiswa membuat form dengan `setLayout(null)` dan `setBounds(...)`. Di laptop temannya yang layarnya lebih kecil dan huruf sistemnya lebih besar, tombol Save terpotong.

Mengapa ini terjadi, dan cara menata mana yang lebih aman?

---

## Jawaban Latihan

Koordinat dan ukuran dituliskan dalam angka tetap, sehingga tidak ikut menyesuaikan ukuran huruf atau layar lain. Cara yang lebih aman adalah memakai layout manager, baik ditulis lewat kode (misalnya `GridLayout`) maupun disusun lewat Matisse (`GroupLayout`), karena posisi dan ukuran dihitung ulang mengikuti kondisi saat program berjalan.

---

## Rangkuman Bagian 3

- Layout manager yang menentukan posisi komponen; kode maupun Matisse memakainya.
- Dengan kode: pendek dan penuh kendali, tetapi hasilnya baru terlihat saat dijalankan. Dengan Matisse: visual dan cepat diubah, tetapi kodenya panjang dan tidak boleh diedit.
- Keduanya boleh digabung; hindari koordinat tetap.

Selanjutnya: Bagian 4 melengkapi form dengan dialog dan validasi input.

---

<!-- _class: divider -->

# Bagian 4
## Dialog dan Validasi

Sesi 4 dari 4

---

## Mengapa Ini Penting?

Sebagian besar bug yang dilaporkan pengguna aplikasi nyata berasal dari input tak terduga yang tidak pernah divalidasi: kolom dikosongkan, angka diisi huruf, format berbeda dari yang diharapkan.

<div class="term-box">
Memeriksa input di titik masuknya, lalu memberi tahu pengguna lewat dialog yang terbaca, mencegah program berhenti paksa sekaligus menutup celah keamanan yang berasal dari data yang dipercaya begitu saja.
</div>

---

## JOptionPane: Dialog Siap Pakai

<div class="cols">
<div>

```java
JOptionPane.showMessageDialog(this,
        "Name is required.",
        "Invalid input",
        JOptionPane.ERROR_MESSAGE);
```

Satu pemanggilan menampilkan dialog pesan. Parameter terakhir menentukan ikon: `ERROR_MESSAGE`, `WARNING_MESSAGE`, atau `INFORMATION_MESSAGE`.

</div>
<div>

![Dialog pesan error dengan judul Invalid input](../assets/screenshots/pertemuan-14/p14-dialog-error.png)

</div>
</div>

---

## Dialog Konfirmasi dan Dialog Input

<div class="cols">
<div>

![h:150 Dialog konfirmasi Save Nadia dengan tombol Yes dan No](../assets/screenshots/pertemuan-14/p14-dialog-confirm.png)

![h:150 Dialog input Entry year dengan kolom isian](../assets/screenshots/pertemuan-14/p14-dialog-input.png)

</div>
<div>

```java
int choice = JOptionPane.showConfirmDialog(
    this, "Save Nadia?", "Confirm",
    JOptionPane.YES_NO_OPTION);

String input = JOptionPane.showInputDialog(
    this, "Entry year:");
```

`showConfirmDialog` mengembalikan angka pilihan (`YES_OPTION`), `showInputDialog` mengembalikan isian sebagai `String`.

</div>
</div>

---

## JDialog: Jendela Dialog Buatan Sendiri

<div class="term-box">
<code>JOptionPane</code> cukup untuk pesan, konfirmasi, dan satu isian. Untuk form kecil sekali pakai, buat kelas turunan <code>JDialog</code> lewat Matisse (<b>New > JDialog Form</b>) dengan constructor <code>super(parent, true)</code>. Dialog yang <b>modal</b> memblokir interaksi dengan jendela pemanggilnya sampai ditutup.
</div>

Cara menyusun komponen di dalamnya sama seperti pada `JFrame`: Palette, panel Properties, lalu handler.

---

## Validasi dengan try dan catch

```java
int year;
try {
    year = Integer.parseInt(yearField.getText().trim());
} catch (NumberFormatException e) {
    // tampilkan dialog, lalu return
}
```

`Integer.parseInt(...)` melempar `NumberFormatException` bila isiannya bukan angka. Pola `try`/`catch` ini sama seperti exception handling di Pertemuan 10; bedanya, pesan kegagalan kini tampil sebagai dialog.

---

## Kesalahan Umum: Lupa return Setelah Dialog

<div class="warn-box">
<b>Salah:</b> menampilkan dialog error di dalam <code>catch</code>, tetapi tidak menulis <code>return;</code> sesudahnya.
</div>

**Benar:** dialog hanya menampilkan pesan, ia tidak menghentikan method. Tanpa `return;`, kode di bawahnya tetap berjalan memakai nilai yang tidak valid (atau tidak dikompilasi karena `year` belum terisi).

---

## Cancel Mengembalikan null

<div class="warn-box">
<b>Salah:</b> langsung memanggil <code>input.trim()</code> pada hasil <code>showInputDialog(...)</code>.
</div>

**Benar:** bila pengguna menekan Cancel, `showInputDialog` mengembalikan `null`, bukan string kosong. Memanggil `trim()` pada `null` melempar `NullPointerException`, bukan `NumberFormatException`. Periksa `if (input == null) { return; }` lebih dulu.

---

## Contoh Kode: Menyimpan ke Tabel

```java
String program = (String) programCombo.getSelectedItem();
String gender = maleRadio.isSelected() ? "Male" : "Female";
DefaultTableModel model = (DefaultTableModel) studentTable.getModel();
model.addRow(new Object[]{nim, name, year, program, gender});
```

Setelah semua isian lolos validasi dan pengguna menjawab **Yes**, data dibaca dari komponen pilihan lalu ditambahkan ke model tabel.

---

## Form Pendaftaran Versi Lengkap

<div class="cols wide">
<div>

![Form pendaftaran lengkap: tiga kolom isian, kotak pilihan program, tombol pilihan gender, tiga kotak centang hobi, tombol Save dan Deactivate, dan tabel](../assets/screenshots/pertemuan-14/p14-registration-v2-rows.png)

</div>
<div>

Komponen yang dipakai: `JTextField` x3, `JComboBox`, `JRadioButton` x2 dengan `ButtonGroup`, `JCheckBox` x3, `JButton` x2, `JTable`, `JOptionPane`.

</div>
</div>

---

## Telusuri: Menekan Save

1. Name kosong: dialog **Name is required.** tampil, method berhenti (`return`).
2. Entry year diisi `20x5`: `parseInt` melempar `NumberFormatException`, dialog **Entry year must be a number.** tampil, method berhenti.
3. Semua isian benar: dialog konfirmasi **Save Nadia?** tampil.
4. Pengguna menjawab **No**: method berhenti. Menjawab **Yes**: baris baru ditambahkan ke tabel.

---

## Latihan

```java
try {
    year = Integer.parseInt(yearField.getText().trim());
} catch (NumberFormatException e) {
    JOptionPane.showMessageDialog(this, "Year must be a number.");
}
model.addRow(new Object[]{nim, name, year});
```

Kode ini tidak menulis `return;` di dalam `catch`. Apa yang bisa salah, dan bagaimana memperbaikinya?

---

## Jawaban Latihan

Tanpa `return;`, `addRow` tetap dijalankan walau `year` tidak valid: compiler menolak karena `year` mungkin belum diisi, atau, bila `year` sudah punya nilai awal, baris dengan tahun yang salah ikut tersimpan. Tambahkan `return;` sebagai baris terakhir di dalam `catch`.

---

## Rangkuman Bagian 4

- `JOptionPane` menyediakan dialog pesan, konfirmasi, dan input siap pakai; `JDialog` untuk form kecil sendiri.
- Validasi memakai `try`/`catch` (`NumberFormatException`) dan wajib diakhiri `return;`; hasil `showInputDialog` bisa `null` bila Cancel.
- Form lengkap menggabungkan komponen teks, pilihan, tabel, dan dialog.

---

## Rangkuman Pertemuan 14

- Komponen pilihan (`JCheckBox`, `JRadioButton` + `ButtonGroup`, `JComboBox`) membatasi input pada jawaban yang sah dan dibaca lewat `isSelected()` atau `getSelectedItem()`.
- `JList` dan `JTable` menampilkan data dari model; baris terpilih dibaca lewat `getSelectedRow()` dan dipakai untuk menonaktifkan tombol sampai ada pilihan.
- Tampilan bisa ditata dengan kode atau dengan Matisse; dialog dan validasi melindungi program dari input tak terduga.

---

<!-- _class: lead -->

# Referensi

Deitel, *Java How to Program*, bab GUI Components, Exception Handling

Oracle Java Tutorials: ["How to Use Tables"](https://docs.oracle.com/javase/tutorial/uiswing/components/table.html), ["How to Make Dialogs"](https://docs.oracle.com/javase/tutorial/uiswing/components/dialog.html), ["How to Use Combo Boxes"](https://docs.oracle.com/javase/tutorial/uiswing/components/combobox.html)

Latihan pemrograman untuk materi ini tersedia di jobsheet Praktikum Pemrograman Berbasis Objek (RTI253008), Pertemuan 14

---

## Tahap 2 (Pertemuan 14): Pilihan, Tabel, dan Validasi

1. Tiap anggota menambahkan minimal satu komponen pilihan ke layarnya: `JCheckBox`, `JRadioButton` dengan `ButtonGroup`, atau `JComboBox`.
2. Minimal satu layar kelompok menampilkan data di `JTable`, dan tombol aksinya aktif hanya saat sebuah baris dipilih.
3. Setiap layar memvalidasi inputnya (`try`/`catch` atau pemeriksaan kosong), menampilkan pesan lewat `JOptionPane`, dan diakhiri `return;`.
4. Untuk tiap layar, tentukan apakah tata letaknya disusun di Matisse atau lewat kode, dan tulis satu kalimat alasannya.

---

## Pengumpulan dan Kriteria Penilaian

Kumpulkan satu proyek NetBeans (zip), satu screenshot per layar, dan daftar pemilik tiap layar. Ketua kelompok menggabungkan kelas-kelas layar ke satu proyek dengan menyalin berkasnya. Tiap kelompok mendemonstrasikan prototipenya sekitar lima menit.

Kriteria penilaian:

- Kesesuaian layar dengan produk PBL
- Ketepatan memilih komponen
- Properti diatur lewat panel dan lewat kode
- Validasi input dan pesan dialog
- Konsistensi antar layar dan pembagian layar yang adil
