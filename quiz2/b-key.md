# Kunci Jawaban dan Rubrik Kuis 2
## Pemrograman Berbasis Objek (RTI253007), Versi B

**Rahasia: hanya untuk Dosen dan pemeriksa.** Jangan diperlihatkan kepada peserta kuis.

Kunci ini hanya memuat pertanyaan dan jawaban. Simpan lembar soal Versi B di samping kunci ini, karena nomor baris dan kode merujuk ke lembar soal.

## Petunjuk untuk pemeriksa

1. **Nilai gagasannya, bukan kata-katanya.** Jawaban dengan kalimat berbeda tetap benar bila maknanya sama. Salah ketik, huruf besar dan kecil, serta campuran istilah Indonesia dan Inggris tidak mengurangi nilai.
2. **Beri nilai bilangan bulat**, butir demi butir. Kesalahan yang sama tidak dikurangi dua kali.
3. Kolom **Juga diterima** berisi kata-kata lain yang tetap mendapat poin penuh. Bagian **Tidak diterima** berisi jawaban yang mendapat 0 untuk butir itu.
4. **Bila ragu, beri nilai yang lebih tinggi**, lalu tandai dengan tanda tanya (?) pada lembar skor. Dosen akan memeriksa ulang semua tanda tanya.
5. Penjelasan yang benar tetapi tidak ditanyakan tidak mendapat poin tambahan dan tidak dikurangi.
6. Jawaban ditulis di kertas terpisah. Cocokkan versi (B) dan nomor soal sebelum menilai.

Singkatan: SRP = Single Responsibility, OCP = Open/Closed, LSP = Liskov Substitution, ISP = Interface Segregation, DIP = Dependency Inversion.

| Soal | Bagian | Poin |
|---|---|---:|
| 1 | (a) output, (b) abstract class dan interface, (c) polimorfisme dan `instanceof`, (d) exception, (e) `Map` | 12 + 7 + 7 + 7 + 7 = 40 |
| 2 | SRP, OCP, LSP, ISP, DIP, masing-masing 12 | 60 |
| | **Total** | **100** |

## Soal 1: Sistem Pembayaran (40 poin)

Gambaran kode pada lembar soal: kelas abstrak `Payment` (punya `payer`, method abstrak `pay()` yang `throws InvalidAmountException`, dan `describe()`), interface `Refundable` (satu method `refundDays()`), `CardPayment` (`Refundable`, melempar exception bila jumlah 0 atau kurang), dan `CashPayment` (bukan `Refundable`, meng-override `describe()`). `main` mengisi daftar dengan kartu Rina (150000), kartu Dodi (jumlah 0), dan tunai Sita (20000), lalu memproses daftar itu dalam looping.

### (a) Output program (12 poin)

**Pertanyaan:** Tuliskan persis output program saat `Main` dijalankan, baris demi baris.

**Jawaban inti:**

```text
Card paid 150000
Refund days: 14
Failed: Bad amount: 0
Cash paid 20000
Cash Payer Sita
```

| Baris | Poin | Juga diterima | Bila hampir benar |
|------------------|-----|------------------------|------------------------|
| `Card paid 150000` | 2 | spasi atau huruf besar berbeda | angka salah: 0 |
| `Refund days: 14` | 2 | `Refund days : 14`, `Refund days:14` | angka bukan 14: 0 |
| `Failed: Bad amount: 0` | 3 | `failed: bad amount: 0` | hanya salah satu bagian (tanpa `Failed:` atau tanpa `Bad amount: 0`): 1 |
| `Cash paid 20000` | 2 | spasi atau huruf besar berbeda | angka salah: 0 |
| `Cash Payer Sita` | 3 | huruf besar berbeda | `Payer Sita` saja (lupa override): 1 |

Aturan tambahan:

- Baris tambahan yang tidak ada pada output: kurangi 2 poin, satu kali saja. Nilai tidak boleh di bawah 0.
- Urutan baris tertukar: kurangi 2 poin, satu kali saja.
- Baris dinilai menurut isinya, bukan menurut posisinya.

**Tidak diterima (salah umum):**

- `Refund days: 14` ditulis juga setelah `Cash paid 20000`. Penyebab: mengira `CashPayment` adalah `Refundable`.
- `Card paid 0` ditulis untuk kartu Dodi. Penyebab: melewatkan pengecekan `amount <= 0`, padahal exception dilempar sebelum `return`.
- `Refund days: 14` ditulis juga untuk kartu Dodi yang gagal. Penyebab: lupa bahwa exception melompati sisa blok `try`, termasuk pengecekan `instanceof`.
- `Payer Sita` pada baris terakhir. Penyebab: lupa bahwa `CashPayment` meng-override `describe()`.

**Contoh jawaban:**

- **Penuh (12):** kelima baris persis seperti jawaban inti.
- **Sebagian (9):** `Card paid 150000` / `Refund days: 14` / `Failed: Bad amount: 0` / `Cash paid 20000`. Baris terakhir tidak ditulis. Nilai 2 + 2 + 3 + 2 = 9.
- **Rendah (4):** `Card paid 150000` / `Refund days: 14` / `Card paid 0` / `Refund days: 14` / `Cash paid 20000` / `Payer Sita`. Baris yang cocok dengan jawaban inti dihitung, baris yang tidak cocok bernilai 0, dan ada baris tambahan (minus 2).

### (b) Abstract class dan interface (7 poin)

**Pertanyaan:** Jelaskan mengapa `Payment` dirancang sebagai abstract class, sedangkan `Refundable` sebagai interface.

**Jawaban inti:** `Payment` adalah induk bagi satu keluarga kelas (kartu dan tunai) yang berbagi atribut `payer` dan method `describe()` yang sudah berisi kode, dan tiap subclass wajib mengisi method abstraknya. Objek `Payment` umum tidak masuk akal. `Refundable` adalah kemampuan tambahan yang tidak dimiliki semua kelas (hanya `CardPayment`, `CashPayment` tidak), dan interface cocok untuk kemampuan yang bisa dimiliki kelas apa pun.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Alasan abstract class. Dua alasan benar: 3. Satu alasan: 2. Hanya "karena ada method abstract": 1. | 3 | satu keluarga atau "jenis dari"; berbagi atribut atau method berisi kode; memaksa subclass mengisi `pay()`; objek `Payment` umum tidak boleh dibuat |
| Alasan interface. Dua alasan benar: 3. Satu alasan: 2. Hanya "interface isinya method tanpa isi": 1. | 3 | kemampuan tambahan; tidak semua kelas dapat dikembalikan dananya (refund) (`CashPayment` tidak); bisa dimiliki kelas yang tidak berkerabat; seperti kontrak atau janji |
| Satu kelas hanya boleh `extends` satu superclass tetapi boleh `implements` banyak interface. | 1 | atau: abstract class boleh punya atribut dan method berisi, interface tidak |

**Tidak diterima:** "abstract class lebih cepat atau lebih aman", "interface karena tidak punya method" (padahal `Refundable` punya `refundDays()`), "karena diperintahkan soal".

**Contoh jawaban:**

- **Penuh (7):** "Payment dibuat abstract class karena CardPayment dan CashPayment satu keluarga dan sama-sama punya payer dan describe(), dan semua wajib mengisi pay(). Refundable dibuat interface karena itu kemampuan tambahan yang hanya dimiliki CardPayment, CashPayment tidak. Selain itu satu kelas hanya boleh extends satu kelas tetapi boleh implements banyak interface." (3 + 3 + 1)
- **Sebagian (4):** "Payment abstract class karena induk dari CardPayment dan CashPayment. Refundable interface karena kemampuan tambahan." (2 + 2 + 0)
- **Rendah (1):** "Karena interface hanya berisi method tanpa isi." (0 + 1 + 0)

### (c) Polimorfisme dan `instanceof` (7 poin)

**Pertanyaan:** Pemanggilan `p.pay()` dilakukan pada variabel bertipe `Payment`, tetapi hasilnya berbeda untuk tiap objek. Sebutkan nama konsep ini dan jelaskan cara kerjanya. Lalu jelaskan mengapa program memeriksa `p instanceof Refundable`, bukan `p instanceof CardPayment`.

**Jawaban inti:** konsepnya polimorfisme. Versi `pay()` yang dijalankan ditentukan oleh objek sebenarnya yang dipegang variabel, bukan oleh tipe variabelnya, dan dipilih saat program berjalan. `instanceof Refundable` memeriksa kemampuan, bukan nama kelas, sehingga kelas lain yang juga `Refundable` ikut diproses tanpa mengubah looping.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Nama konsep | 1 | polimorfisme, polymorphism, dynamic binding, dynamic dispatch |
| Cara kerja. Objek sebenarnya yang menentukan dan dipilih saat program berjalan: 3. Hanya salah satunya: 2. Hanya "otomatis memilih yang cocok": 1. | 3 | "tergantung objeknya, bukan tipe variabelnya", "saat runtime", "versi milik objek yang menerima" |
| Alasan `instanceof Refundable`. Memeriksa kemampuan atau interface, dan kelas baru yang `Refundable` ikut tanpa mengubah looping: 3. Hanya salah satunya: 2. Hanya "karena CashPayment bukan Refundable": 1. | 3 | "yang diperiksa kemampuannya, bukan kelasnya", "kalau ada kelas baru yang `Refundable`, tidak perlu diubah" |

**Tidak diterima:** nama konsep "overloading" atau "inheritance saja" (0 untuk butir nama). Bila nama konsepnya hanya "overriding", butir nama 0, tetapi butir cara kerja tetap dinilai. Alasan "supaya lebih cepat" untuk `instanceof`: 0.

**Contoh jawaban:**

- **Penuh (7):** "Konsepnya polimorfisme. pay() yang dijalankan mengikuti objek aslinya (CardPayment atau CashPayment) walau variabelnya Payment, dan dipilih saat program berjalan. Yang diperiksa Refundable karena itu kemampuan, jadi kalau ada kelas lain yang Refundable otomatis ikut tanpa mengubah looping." (1 + 3 + 3)
- **Sebagian (4):** "Polimorfisme, karena pay() berbeda tiap objek. Dipakai Refundable karena CashPayment bukan Refundable." (1 + 2 + 1)
- **Rendah (1):** "Itu overriding, jadi hasilnya beda." (0 + 1 + 0)

### (d) Exception (7 poin)

**Pertanyaan:** Seorang mahasiswa menghapus blok `try`/`catch` pada `main`, sehingga di dalam looping hanya tersisa `System.out.println(p.pay());`. Apa yang terjadi saat program dikompilasi? Jelaskan alasannya, termasuk mengapa hal itu terjadi walau `CashPayment.pay()` tidak memakai `throws`.

**Jawaban inti:** error kompilasi (`unreported exception InvalidAmountException; must be caught or declared to be thrown`). `Payment.pay()` dideklarasikan `throws InvalidAmountException`, dan exception yang `extends Exception` wajib ditangani dengan `try`/`catch` atau diteruskan dengan `throws`. Compiler memeriksa berdasarkan tipe variabel (`Payment`), bukan objek sebenarnya, jadi `CashPayment` yang tanpa `throws` tidak membantu.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Hasil: error saat kompilasi (program tidak bisa dijalankan) | 2 | "compile error", "tidak bisa di-compile", "unreported exception" |
| Alasan: `pay()` pada `Payment` ber-`throws` exception yang wajib ditangani | 3 | "checked exception harus di-try/catch atau di-throws", "karena exception buatan sendiri extends Exception" |
| Poin halus: yang diperiksa tipe variabel `Payment`, bukan objeknya, sehingga `CashPayment` tidak menolong | 2 | "karena p bertipe Payment", "compiler tidak tahu isinya CardPayment atau CashPayment" |

**Tidak diterima:** `NullPointerException`, "program berjalan tetapi berhenti di elemen yang salah", "tidak terjadi apa-apa". Ini salah karena error muncul saat kompilasi, bukan saat program berjalan.

**Contoh jawaban:**

- **Penuh (7):** "Error saat compile, unreported exception. Karena pay() di Payment pakai throws InvalidAmountException jadi harus di-try/catch atau di-throws. Compiler melihat tipe variabel p yaitu Payment, jadi walau CashPayment tidak throws tetap error." (2 + 3 + 2)
- **Sebagian (5):** "Compile error karena exception harus ditangani." (2 + 3 + 0)
- **Rendah (0):** "Programnya jalan tetapi error di data yang salah." (0 + 0 + 0)

### (e) `Map` dan `null` (7 poin)

**Pertanyaan:** Jelaskan mengapa `byId` memakai `Map` dan bukan `ArrayList`. Lalu, apa yang terjadi bila baris `byId.get("P9").describe()` dijalankan? Jelaskan penyebabnya dan cara mencegahnya.

**Jawaban inti:** `Map` mencari lewat kunci (`"P2"`) langsung tanpa memeriksa elemen satu per satu, sedangkan `ArrayList` perlu looping. Pada `byId.get("P9")` kuncinya tidak ada, sehingga `get(...)` mengembalikan `null`, lalu `describe()` dipanggil pada `null` dan melempar `NullPointerException`. Pencegahannya: periksa `null` sebelum dipakai atau pakai `containsKey("P9")`.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Alasan `Map`: pencarian langsung lewat kunci | 3 | "tidak perlu looping", "lebih cepat untuk data banyak", "kunci unik dan mudah dicari" |
| Hasil dan penyebab: `NullPointerException` karena `get("P9")` mengembalikan `null` (kunci tidak ada) | 2 | "error NPE", "null pointer", "objeknya tidak ada" |
| Pencegahan: cek `!= null` atau `containsKey` sebelum dipakai | 2 | `if (byId.get("P9") != null)`, `byId.containsKey("P9")`. Menangkap `NullPointerException` dengan `try`/`catch`: 1 poin |

**Tidak diterima:** "tidak terjadi apa-apa", "mencetak teks kosong", "ArrayList lebih lambat karena memorinya besar".

**Contoh jawaban:**

- **Penuh (7):** "Map dipakai supaya bisa mencari langsung pakai kunci P2 tanpa looping. byId.get("P9") hasilnya null karena tidak ada kunci P9, lalu describe() dipanggil di null jadi NullPointerException. Dicegah dengan cek if (... != null) atau containsKey dulu." (3 + 2 + 2)
- **Sebagian (5):** "Map lebih cepat mencari. Hasilnya error NullPointerException karena tidak ada P9." (3 + 2 + 0)
- **Rendah (2):** "Map dipakai karena bisa menyimpan dua data. P9 tidak ketemu jadi NullPointerException." (0 + 2 + 0)

## Soal 2: Sistem Klinik (60 poin)

**Pertanyaan (ditulis sekali untuk kelima prinsip):** kode sengaja melanggar kelima prinsip SOLID, masing-masing satu kali. Untuk setiap prinsip, mahasiswa harus: (1) menuliskan prinsip yang dilanggar dan nomor baris yang melanggarnya (4 poin), (2) menjelaskan mengapa kode itu melanggar prinsip tersebut (4 poin), (3) menjelaskan masalah nyata yang muncul ketika sistem berkembang (4 poin). Mahasiswa tidak diminta menulis perbaikan. Ringkasan definisi SOLID tersedia di lembar soal.

**Peta pelanggaran** (nomor baris merujuk ke lembar soal):

| Prinsip | Baris | Penanda pada lembar soal |
|----------------|-----------|------------------------------|
| SRP | 56 sampai 63 | method `closeDay()` pada `ReportService`: menghitung total tagihan, mengarsipkan, dan mengirim email ke pemilik |
| OCP | 36 sampai 43 | method `priceFor()` dengan `if`/`else if` per spesialisasi dokter |
| LSP | 23 sampai 25 (inti: 24) | `Nurse.prescribe()` melempar `UnsupportedOperationException` |
| ISP | 3 sampai 8, dan 13 sampai 14 | interface `ClinicTerminal` empat method, `FrontDesk` mengisi `scanInsuranceCard()` dengan `return false` dan `takeXray()` dengan badan kosong |
| DIP | 51 (kelas pada 46 sampai 48) | `new PostgresPatientStore()` di dalam `RegistrationService` |

**Cara menilai butir (1), prinsip dan baris (4 poin):** prinsip yang benar 1 poin. Baris 3 poin bila mahasiswa menyebut nomor baris, nama method, atau nama kelas yang tepat (nomor baris tidak wajib bila nama benar). Hanya menyebut seluruh kelas tanpa menunjuk bagiannya: 2 poin. Salah tempat: 0.

**Bila mahasiswa salah label atau memberi perlakuan lain:**

| Yang ditulis mahasiswa | Perlakuan |
|----------------------------|--------------------------------------------|
| Bagian kode benar, tetapi prinsipnya tertukar | Prinsip 0, baris 3. Alasan dan dampak dinilai dari isinya, paling banyak 4 dari 8 poin bila penjelasannya cocok dengan kodenya |
| Prinsip benar, baris salah atau tidak ditulis | Prinsip 1, baris 0 atau 1. Alasan dan dampak dinilai normal |
| Satu bagian kode dipakai untuk dua prinsip | Nilai pada slot prinsip yang sesuai. Satu bagian kode tidak dihitung dua kali |
| Menyebut pelanggaran lain di luar peta | Tidak ada poin tambahan dan tidak dikurangi |
| Menuliskan perbaikan (kode atau rancangan) | Tidak ada poin tambahan dan tidak dikurangi |

### Single Responsibility (12 poin)

**Jawaban inti:** `closeDay()` menangani tiga hal sekaligus: menghitung total tagihan, mengarsipkan, dan mengirim email ke pemilik. Ketiganya adalah tiga alasan untuk berubah, padahal satu kelas sebaiknya hanya punya satu.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 56 sampai 63, atau nama method |
| **Alasan melanggar.** Menyebut tiga tugas (hitung total, arsip, email) dan bahwa itu lebih dari satu tanggung jawab: 4. Dua tugas: 3. Hanya "terlalu banyak tugas": 2. Hanya "method terlalu panjang": 1. | 4 | "satu method mengerjakan tiga hal", "tiga alasan untuk berubah", "ReportService mengurus total, arsip, dan email" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | mengubah isi email atau cara mengarsipkan berisiko merusak perhitungan total; sulit diuji karena semuanya tercampur; rawan bentrok antar anggota tim karena satu berkas; sulit dipakai ulang |

**Tidak diterima sebagai dampak:** "kodenya jadi panjang" saja, "bikin pusing", "program jadi lambat".

**Contoh jawaban penuh (12):** "SRP, baris 56 sampai 63 (closeDay). Method ini menghitung total, mengarsipkan, dan mengirim email sekaligus, jadi punya tiga alasan untuk berubah. Kalau isi email diubah, kode hitung total bisa ikut rusak, dan sulit diuji karena semuanya tercampur."

### Open/Closed (12 poin)

**Jawaban inti:** `priceFor()` memakai `if`/`else if` untuk tiap spesialisasi. Menambah spesialisasi baru, misalnya mata, berarti mengubah method yang sama, bukan menambah kelas baru.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 36 sampai 43, atau nama method |
| **Alasan melanggar.** Cabang `if` per spesialisasi, dan spesialisasi baru memaksa mengubah kode lama: 4. Hanya salah satunya: 3. Hanya "if else panjang": 2. | 4 | "tidak terbuka untuk perluasan", "tiap ada spesialisasi baru harus edit priceFor", "kode lama diubah tiap ada fitur baru" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | kode lama yang sudah teruji berisiko rusak; method makin panjang dan sulit dibaca; salah ketik pada string seperti `"GENERAL"` tidak ditolak compiler; spesialisasi yang tidak dikenal diam-diam berbiaya 0 |

**Tidak diterima sebagai alasan:** "karena memakai String", tanpa menyebut bahwa jenis baru mengubah kode lama.

**Contoh jawaban penuh (12):** "OCP, baris 36 sampai 43 (priceFor). Tiap spesialisasi punya if sendiri, jadi menambah spesialisasi mata berarti mengedit method ini, padahal seharusnya cukup tambah kelas baru. Kode lama bisa ikut rusak, dan spesialisasi yang salah ketik diam-diam berbiaya 0."

### Liskov Substitution (12 poin)

**Jawaban inti:** `Nurse` mengaku sebagai `Staff` yang bisa `prescribe()`, tetapi melempar `UnsupportedOperationException`. Ia menolak janji superclass-nya, sehingga tidak bisa menggantikan `Staff`.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 23 sampai 25, atau `Nurse`, atau `prescribe()` pada `Nurse`. Bila hanya menyebut tempat kegagalannya (`morningRound()` baris 28 sampai 32) tetapi menjelaskan `Nurse`: baris 2 poin |
| **Alasan melanggar.** `Nurse` seharusnya bisa menggantikan `Staff` tetapi melempar exception pada `prescribe()`: 4. Hanya "perawat tidak boleh meresepkan obat": 2. | 4 | "perawat dipaksa punya prescribe padahal tidak boleh", "subclass tidak memenuhi kontrak superclass", "tidak bisa menggantikan Staff" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | ronde pagi (`morningRound()`) gagal saat berjalan begitu ada `Nurse` di daftar; compiler tidak menolaknya; sumber masalah sulit dilacak; pemanggil terpaksa memeriksa jenis staf satu per satu |

**Tidak diterima sebagai alasan:** "karena subclass tidak punya nama kelas yang sama", "karena exception itu buruk".

**Contoh jawaban penuh (12):** "LSP, baris 23 sampai 25 (Nurse). Nurse extends Staff tetapi prescribe()-nya melempar exception, jadi tidak bisa menggantikan Staff. Saat ada Nurse di daftar, morningRound() akan error ketika program berjalan, dan compiler tidak memberi peringatan."

### Interface Segregation (12 poin)

**Jawaban inti:** `ClinicTerminal` memuat empat kemampuan sekaligus. `FrontDesk` dipaksa menulis `scanInsuranceCard()` dan `takeXray()` yang tidak masuk akal baginya, lalu diisi `return false` dan badan kosong.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 3 sampai 8, atau 13 sampai 14, atau nama interface atau kelas yang memakainya |
| **Alasan melanggar.** Interface terlalu gemuk, dan `FrontDesk` dipaksa mengisi method yang tidak relevan: 4. Hanya salah satunya: 3. Hanya "banyak method": 2. | 4 | "interface tidak kecil dan fokus", "meja pendaftaran tidak bisa rontgen tetapi dipaksa menulis takeXray" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | pemanggil mengira method berfungsi padahal `scanInsuranceCard()` selalu `false` (pasien berasuransi dianggap tidak punya kartu) atau `takeXray()` tidak melakukan apa-apa tanpa kabar; tiap perubahan interface memaksa semua kelas pengimplementasi ikut berubah; sulit tahu kemampuan sebenarnya kelas |

**Tidak diterima sebagai alasan:** "karena method-nya kosong" tanpa menyebut bahwa kelas dipaksa mengimplementasikan method yang tidak relevan.

**Contoh jawaban penuh (12):** "ISP, baris 3 sampai 8 dan 13 sampai 14. ClinicTerminal punya empat method, jadi FrontDesk dipaksa menulis scanInsuranceCard dan takeXray yang tidak dipakai, lalu diisi false dan kosong. Pemanggil mengira method itu berfungsi, padahal pasien berasuransi selalu dianggap tidak punya kartu dan rontgen tidak pernah terjadi."

### Dependency Inversion (12 poin)

**Jawaban inti:** `RegistrationService` (kelas yang mengatur alur) membuat sendiri `PostgresPatientStore` yang konkret lewat `new`, bukan bergantung pada interface.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 51, atau `new` pada kelas konkret itu, atau kelas konkretnya (baris 46 sampai 48) |
| **Alasan melanggar.** `RegistrationService` membuat objek konkret Postgres sendiri dan bergantung langsung padanya, bukan pada interface: 4. Hanya "bergantung pada Postgres" tanpa menyebut `new` atau interface: 3. Hanya "ada new": 2. | 4 | "terikat langsung ke implementasi", "tidak bergantung pada abstraksi", "tight coupling", "ketergantungan erat dengan Postgres" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | mengganti database mengharuskan mengubah `RegistrationService`; tidak bisa diuji dengan penyimpanan tiruan (harus memakai database sungguhan); sulit dipakai ulang di lingkungan lain |

**Tidak diterima sebagai alasan:** "karena `new` itu buruk" tanpa menyebut bahwa kelasnya terikat ke implementasi.

**Contoh jawaban:**

- **Penuh (12):** "DIP, baris 51. RegistrationService membuat sendiri PostgresPatientStore dengan new, jadi bergantung langsung ke kelas Postgres, bukan ke interface. Kalau database diganti, RegistrationService harus diubah, dan saat testing harus pakai database Postgres asli karena tidak bisa diganti tiruan." (4 + 4 + 4)
- **Sebagian (9):** "DIP baris 51. RegistrationService pakai new PostgresPatientStore. Salahnya karena tergantung ke Postgres. Susah diganti." (4 + 3 + 2)
- **Rendah (3):** "SRP, baris 51. RegistrationService punya banyak objek. Jadi kodenya rumit." (prinsip tertukar: 0, baris 3; alasan dan dampak tidak sesuai kode: 0)

## Kasus perbatasan (untuk Dosen)

- **ISP atau LSP.** `return false` dan badan kosong pada `FrontDesk` adalah gejala ISP, sedangkan `throw` pada `Nurse` adalah gejala LSP. Bila mahasiswa menyebut ISP untuk interface gemuk dan menambahkan bahwa ini juga berdampak pada Liskov, tetap beri poin penuh.
- **`new PostgresPatientStore()` disebut SRP.** Salah label. Poin baris 3, poin prinsip 0, alasan dan dampak paling banyak 4.
- **`closeDay()` disebut OCP atau DIP.** Salah label, perlakuan sama.
- **`morningRound()` dipakai untuk slot LSP tanpa menyebut `Nurse`.** Poin parsial pada alasan dan dampak sesuai tabel salah label. Poin identifikasi baris LSP 2 (menyebut tempat kegagalan).
- **Lebih dari lima pelanggaran ditulis.** Nilai hanya lima slot prinsip. Tidak ada poin tambahan.
- **Jawaban memuat perbaikan.** Tidak ada poin tambahan dan tidak dikurangi.
- **Jawaban sangat singkat tetapi benar (misalnya satu kalimat yang mencakup alasan dan dampak).** Beri nilai sesuai butir yang terpenuhi, jangan potong karena singkat.

## Lembar skor (salin satu per peserta)

| Bagian | Maks | Nilai | Tanda (?) |
|---------------------|-----:|------:|-------:|
| Soal 1(a) | 12 | | |
| Soal 1(b) | 7 | | |
| Soal 1(c) | 7 | | |
| Soal 1(d) | 7 | | |
| Soal 1(e) | 7 | | |
| Soal 2: SRP | 12 | | |
| Soal 2: OCP | 12 | | |
| Soal 2: LSP | 12 | | |
| Soal 2: ISP | 12 | | |
| Soal 2: DIP | 12 | | |
| **Total** | **100** | | |
