# Kunci Jawaban dan Rubrik Kuis 2
## Pemrograman Berbasis Objek (RTI253007), Versi C

**Rahasia: hanya untuk Dosen dan pemeriksa.** Jangan diperlihatkan kepada peserta kuis.

Kunci ini hanya memuat pertanyaan dan jawaban. Simpan lembar soal Versi C di samping kunci ini, karena nomor baris dan kode merujuk ke lembar soal.

## Petunjuk untuk pemeriksa

1. **Nilai gagasannya, bukan kata-katanya.** Jawaban dengan kalimat berbeda tetap benar bila maknanya sama. Salah ketik, huruf besar dan kecil, serta campuran istilah Indonesia dan Inggris tidak mengurangi nilai.
2. **Beri nilai bilangan bulat**, butir demi butir. Kesalahan yang sama tidak dikurangi dua kali.
3. Kolom **Juga diterima** berisi kata-kata lain yang tetap mendapat poin penuh. Bagian **Tidak diterima** berisi jawaban yang mendapat 0 untuk butir itu.
4. **Bila ragu, beri nilai yang lebih tinggi**, lalu tandai dengan tanda tanya (?) pada lembar skor. Dosen akan memeriksa ulang semua tanda tanya.
5. Penjelasan yang benar tetapi tidak ditanyakan tidak mendapat poin tambahan dan tidak dikurangi.
6. Jawaban ditulis di kertas terpisah. Cocokkan versi (C) dan nomor soal sebelum menilai.

Singkatan: SRP = Single Responsibility, OCP = Open/Closed, LSP = Liskov Substitution, ISP = Interface Segregation, DIP = Dependency Inversion.

| Soal | Bagian | Poin |
|---|---|---:|
| 1 | (a) output, (b) abstract class dan interface, (c) polimorfisme dan `instanceof`, (d) exception, (e) `Map` | 12 + 7 + 7 + 7 + 7 = 40 |
| 2 | SRP, OCP, LSP, ISP, DIP, masing-masing 12 | 60 |
| | **Total** | **100** |

## Soal 1: Sistem Pemesanan (40 poin)

Gambaran kode pada lembar soal: kelas abstrak `Booking` (punya `guest`, method abstrak `confirm()` yang `throws InvalidNightsException`, dan `describe()`), interface `Cancellable` (satu method `freeCancelDays()`), `HotelBooking` (`Cancellable`, melempar exception bila jumlah malam 0 atau kurang, meng-override `describe()`), dan `FlightBooking` (bukan `Cancellable`). `main` mengisi daftar dengan hotel Citra (0 malam), penerbangan Budi, dan hotel Ayu (3 malam), lalu memproses daftar itu dalam looping.

### (a) Output program (12 poin)

**Pertanyaan:** Tuliskan persis output program saat `Main` dijalankan, baris demi baris.

**Jawaban inti:**

```text
Failed: Bad nights: 0
Flight booked for Budi
Hotel booked for Ayu
Free cancel: 2 days
Hotel Guest Ayu
```

| Baris | Poin | Juga diterima | Bila hampir benar |
|------------------|-----|------------------------|------------------------|
| `Failed: Bad nights: 0` | 3 | `failed: bad nights: 0` | hanya salah satu bagian (tanpa `Failed:` atau tanpa `Bad nights: 0`): 1 |
| `Flight booked for Budi` | 2 | spasi atau huruf besar berbeda | nama salah: 0 |
| `Hotel booked for Ayu` | 2 | spasi atau huruf besar berbeda | nama salah: 0 |
| `Free cancel: 2 days` | 2 | `Free cancel : 2 days` | angka bukan 2: 0 |
| `Hotel Guest Ayu` | 3 | huruf besar berbeda | `Guest Ayu` saja (lupa override): 1 |

Aturan tambahan:

- Baris tambahan yang tidak ada pada output: kurangi 2 poin, satu kali saja. Nilai tidak boleh di bawah 0.
- Urutan baris tertukar: kurangi 2 poin, satu kali saja.
- Baris dinilai menurut isinya, bukan menurut posisinya.

**Tidak diterima (salah umum):**

- `Free cancel: 2 days` ditulis juga setelah `Flight booked for Budi`. Penyebab: mengira `FlightBooking` adalah `Cancellable`.
- Baris pertama ditulis `Hotel booked for Citra`. Penyebab: melewatkan pengecekan `nights <= 0`. Hotel Citra memiliki 0 malam, sehingga exception dilempar.
- `Free cancel: 2 days` ditulis setelah baris `Failed:`. Exception menghentikan elemen itu sebelum pengecekan `instanceof`.
- `Guest Ayu` pada baris terakhir. Penyebab: lupa bahwa `HotelBooking` meng-override `describe()`.

**Contoh jawaban:**

- **Penuh (12):** kelima baris persis seperti jawaban inti.
- **Sebagian (9):** `Failed: Bad nights: 0` / `Flight booked for Budi` / `Hotel booked for Ayu` / `Free cancel: 2 days`. Baris terakhir tidak ditulis. Nilai 3 + 2 + 2 + 2 = 9.
- **Rendah (4):** `Hotel booked for Citra` / `Flight booked for Budi` / `Hotel booked for Ayu` / `Free cancel: 2 days` / `Free cancel: 2 days` / `Guest Ayu`. Baris yang cocok dengan jawaban inti dihitung, baris yang tidak cocok bernilai 0, dan ada baris tambahan (minus 2).

### (b) Abstract class dan interface (7 poin)

**Pertanyaan:** Jelaskan mengapa `Booking` dirancang sebagai abstract class, sedangkan `Cancellable` sebagai interface.

**Jawaban inti:** `Booking` adalah induk bagi satu keluarga kelas (hotel dan penerbangan) yang berbagi atribut `guest` dan method `describe()` yang sudah berisi kode, dan tiap subclass wajib mengisi method abstraknya. Objek `Booking` umum tidak masuk akal. `Cancellable` adalah kemampuan tambahan yang tidak dimiliki semua kelas (hanya `HotelBooking`, `FlightBooking` tidak), dan interface cocok untuk kemampuan yang bisa dimiliki kelas apa pun.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Alasan abstract class. Dua alasan benar: 3. Satu alasan: 2. Hanya "karena ada method abstract": 1. | 3 | satu keluarga atau "jenis dari"; berbagi atribut atau method berisi kode; memaksa subclass mengisi `confirm()`; objek `Booking` umum tidak boleh dibuat |
| Alasan interface. Dua alasan benar: 3. Satu alasan: 2. Hanya "interface isinya method tanpa isi": 1. | 3 | kemampuan tambahan; tidak semua kelas dapat dibatalkan gratis (`FlightBooking` tidak); bisa dimiliki kelas yang tidak berkerabat; seperti kontrak atau janji |
| Satu kelas hanya boleh `extends` satu superclass tetapi boleh `implements` banyak interface. | 1 | atau: abstract class boleh punya atribut dan method berisi, interface tidak |

**Tidak diterima:** "abstract class lebih cepat atau lebih aman", "interface karena tidak punya method" (padahal `Cancellable` punya `freeCancelDays()`), "karena diperintahkan soal".

**Contoh jawaban:**

- **Penuh (7):** "Booking dibuat abstract class karena HotelBooking dan FlightBooking satu keluarga dan sama-sama punya guest dan describe(), dan semua wajib mengisi confirm(). Cancellable dibuat interface karena itu kemampuan tambahan yang hanya dimiliki HotelBooking, FlightBooking tidak. Selain itu satu kelas hanya boleh extends satu kelas tetapi boleh implements banyak interface." (3 + 3 + 1)
- **Sebagian (4):** "Booking abstract class karena induk dari HotelBooking dan FlightBooking. Cancellable interface karena kemampuan tambahan." (2 + 2 + 0)
- **Rendah (1):** "Karena interface hanya berisi method tanpa isi." (0 + 1 + 0)

### (c) Polimorfisme dan `instanceof` (7 poin)

**Pertanyaan:** Pemanggilan `b.confirm()` dilakukan pada variabel bertipe `Booking`, tetapi hasilnya berbeda untuk tiap objek. Sebutkan nama konsep ini dan jelaskan cara kerjanya. Lalu jelaskan mengapa program memeriksa `b instanceof Cancellable`, bukan `b instanceof HotelBooking`.

**Jawaban inti:** konsepnya polimorfisme. Versi `confirm()` yang dijalankan ditentukan oleh objek sebenarnya yang dipegang variabel, bukan oleh tipe variabelnya, dan dipilih saat program berjalan. `instanceof Cancellable` memeriksa kemampuan, bukan nama kelas, sehingga kelas lain yang juga `Cancellable` ikut diproses tanpa mengubah looping.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Nama konsep | 1 | polimorfisme, polymorphism, dynamic binding, dynamic dispatch |
| Cara kerja. Objek sebenarnya yang menentukan dan dipilih saat program berjalan: 3. Hanya salah satunya: 2. Hanya "otomatis memilih yang cocok": 1. | 3 | "tergantung objeknya, bukan tipe variabelnya", "saat runtime", "versi milik objek yang menerima" |
| Alasan `instanceof Cancellable`. Memeriksa kemampuan atau interface, dan kelas baru yang `Cancellable` ikut tanpa mengubah looping: 3. Hanya salah satunya: 2. Hanya "karena FlightBooking bukan Cancellable": 1. | 3 | "yang diperiksa kemampuannya, bukan kelasnya", "kalau ada kelas baru yang `Cancellable`, tidak perlu diubah" |

**Tidak diterima:** nama konsep "overloading" atau "inheritance saja" (0 untuk butir nama). Bila nama konsepnya hanya "overriding", butir nama 0, tetapi butir cara kerja tetap dinilai. Alasan "supaya lebih cepat" untuk `instanceof`: 0.

**Contoh jawaban:**

- **Penuh (7):** "Konsepnya polimorfisme. confirm() yang dijalankan mengikuti objek aslinya (HotelBooking atau FlightBooking) walau variabelnya Booking, dan dipilih saat program berjalan. Yang diperiksa Cancellable karena itu kemampuan, jadi kalau ada kelas lain yang Cancellable otomatis ikut tanpa mengubah looping." (1 + 3 + 3)
- **Sebagian (4):** "Polimorfisme, karena confirm() berbeda tiap objek. Dipakai Cancellable karena FlightBooking bukan Cancellable." (1 + 2 + 1)
- **Rendah (1):** "Itu overriding, jadi hasilnya beda." (0 + 1 + 0)

### (d) Exception (7 poin)

**Pertanyaan:** Seorang mahasiswa menghapus blok `try`/`catch` pada `main`, sehingga di dalam looping hanya tersisa `System.out.println(b.confirm());`. Apa yang terjadi saat program dikompilasi? Jelaskan alasannya, termasuk mengapa hal itu terjadi walau `FlightBooking.confirm()` tidak memakai `throws`.

**Jawaban inti:** error kompilasi (`unreported exception InvalidNightsException; must be caught or declared to be thrown`). `Booking.confirm()` dideklarasikan `throws InvalidNightsException`, dan exception yang `extends Exception` wajib ditangani dengan `try`/`catch` atau diteruskan dengan `throws`. Compiler memeriksa berdasarkan tipe variabel (`Booking`), bukan objek sebenarnya, jadi `FlightBooking` yang tanpa `throws` tidak membantu.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Hasil: error saat kompilasi (program tidak bisa dijalankan) | 2 | "compile error", "tidak bisa di-compile", "unreported exception" |
| Alasan: `confirm()` pada `Booking` ber-`throws` exception yang wajib ditangani | 3 | "checked exception harus di-try/catch atau di-throws", "karena exception buatan sendiri extends Exception" |
| Poin halus: yang diperiksa tipe variabel `Booking`, bukan objeknya, sehingga `FlightBooking` tidak menolong | 2 | "karena b bertipe Booking", "compiler tidak tahu isinya HotelBooking atau FlightBooking" |

**Tidak diterima:** `NullPointerException`, "program berjalan tetapi berhenti di elemen yang salah", "tidak terjadi apa-apa". Ini salah karena error muncul saat kompilasi, bukan saat program berjalan.

**Contoh jawaban:**

- **Penuh (7):** "Error saat compile, unreported exception. Karena confirm() di Booking pakai throws InvalidNightsException jadi harus di-try/catch atau di-throws. Compiler melihat tipe variabel b yaitu Booking, jadi walau FlightBooking tidak throws tetap error." (2 + 3 + 2)
- **Sebagian (5):** "Compile error karena exception harus ditangani." (2 + 3 + 0)
- **Rendah (0):** "Programnya jalan tetapi error di data yang salah." (0 + 0 + 0)

### (e) `Map` dan `null` (7 poin)

**Pertanyaan:** Jelaskan mengapa `byId` memakai `Map` dan bukan `ArrayList`. Lalu, apa yang terjadi bila baris `byId.get("B9").describe()` dijalankan? Jelaskan penyebabnya dan cara mencegahnya.

**Jawaban inti:** `Map` mencari lewat kunci (`"B1"`) langsung tanpa memeriksa elemen satu per satu, sedangkan `ArrayList` perlu looping. Pada `byId.get("B9")` kuncinya tidak ada, sehingga `get(...)` mengembalikan `null`, lalu `describe()` dipanggil pada `null` dan melempar `NullPointerException`. Pencegahannya: periksa `null` sebelum dipakai atau pakai `containsKey("B9")`.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Alasan `Map`: pencarian langsung lewat kunci | 3 | "tidak perlu looping", "lebih cepat untuk data banyak", "kunci unik dan mudah dicari" |
| Hasil dan penyebab: `NullPointerException` karena `get("B9")` mengembalikan `null` (kunci tidak ada) | 2 | "error NPE", "null pointer", "objeknya tidak ada" |
| Pencegahan: cek `!= null` atau `containsKey` sebelum dipakai | 2 | `if (byId.get("B9") != null)`, `byId.containsKey("B9")`. Menangkap `NullPointerException` dengan `try`/`catch`: 1 poin |

**Tidak diterima:** "tidak terjadi apa-apa", "mencetak teks kosong", "ArrayList lebih lambat karena memorinya besar".

**Contoh jawaban:**

- **Penuh (7):** "Map dipakai supaya bisa mencari langsung pakai kunci B1 tanpa looping. byId.get("B9") hasilnya null karena tidak ada kunci B9, lalu describe() dipanggil di null jadi NullPointerException. Dicegah dengan cek if (... != null) atau containsKey dulu." (3 + 2 + 2)
- **Sebagian (5):** "Map lebih cepat mencari. Hasilnya error NullPointerException karena tidak ada B9." (3 + 2 + 0)
- **Rendah (2):** "Map dipakai karena bisa menyimpan dua data. B9 tidak ketemu jadi NullPointerException." (0 + 2 + 0)

## Soal 2: Platform Kursus Daring (60 poin)

**Pertanyaan (ditulis sekali untuk kelima prinsip):** kode sengaja melanggar kelima prinsip SOLID, masing-masing satu kali. Untuk setiap prinsip, mahasiswa harus: (1) menuliskan prinsip yang dilanggar dan nomor baris yang melanggarnya (4 poin), (2) menjelaskan mengapa kode itu melanggar prinsip tersebut (4 poin), (3) menjelaskan masalah nyata yang muncul ketika sistem berkembang (4 poin). Mahasiswa tidak diminta menulis perbaikan. Ringkasan definisi SOLID tersedia di lembar soal.

**Peta pelanggaran** (nomor baris merujuk ke lembar soal):

| Prinsip | Baris | Penanda pada lembar soal |
|----------------|-----------|------------------------------|
| SRP | 59 sampai 63 | method `enroll()` pada `EnrollmentService`: mencatat pendaftaran, mencetak invoice, dan mengirim email selamat datang |
| OCP | 43 sampai 50 | method `discountFor()` dengan `if`/`else if` per jenis anggota |
| LSP | 27 sampai 30 (inti: 29) | `SelfPacedCourse.getInstructor()` melempar `UnsupportedOperationException` |
| ISP | 3 sampai 8, dan 13 sampai 14 | interface `LearningPlatform` empat method, `BasicPlatform` mengisi `openChat()` dengan badan kosong dan `exportCertificate()` dengan `return null` |
| DIP | 58 (kelas pada 53 sampai 55) | `new SmtpMailer()` di dalam `EnrollmentService` |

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

**Jawaban inti:** `enroll()` menangani tiga hal sekaligus: mencatat pendaftaran siswa, mencetak invoice, dan mengirim email selamat datang. Ketiganya adalah tiga alasan untuk berubah, padahal satu kelas sebaiknya hanya punya satu.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 59 sampai 63, atau nama method |
| **Alasan melanggar.** Menyebut tiga tugas (catat pendaftaran, invoice, email) dan bahwa itu lebih dari satu tanggung jawab: 4. Dua tugas: 3. Hanya "terlalu banyak tugas": 2. Hanya "method terlalu panjang": 1. | 4 | "satu method mengerjakan tiga hal", "tiga alasan untuk berubah", "EnrollmentService mengurus pendaftaran, invoice, dan email" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | mengubah format invoice atau isi email berisiko merusak pencatatan pendaftaran; sulit diuji karena semuanya tercampur; rawan bentrok antar anggota tim karena satu berkas; sulit dipakai ulang |

**Tidak diterima sebagai dampak:** "kodenya jadi panjang" saja, "bikin pusing", "program jadi lambat".

**Contoh jawaban penuh (12):** "SRP, baris 59 sampai 63 (enroll). Method ini mencatat pendaftaran, mencetak invoice, dan mengirim email sekaligus, jadi punya tiga alasan untuk berubah. Kalau format invoice diubah, pencatatan pendaftaran bisa ikut rusak, dan sulit diuji karena semuanya tercampur."

### Open/Closed (12 poin)

**Jawaban inti:** `discountFor()` memakai `if`/`else if` untuk tiap jenis anggota. Menambah jenis baru, misalnya staf, berarti mengubah method yang sama, bukan menambah kelas baru.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 43 sampai 50, atau nama method |
| **Alasan melanggar.** Cabang `if` per jenis anggota, dan jenis baru memaksa mengubah kode lama: 4. Hanya salah satunya: 3. Hanya "if else panjang": 2. | 4 | "tidak terbuka untuk perluasan", "tiap ada jenis anggota baru harus edit discountFor", "kode lama diubah tiap ada fitur baru" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | kode lama yang sudah teruji berisiko rusak; method makin panjang dan sulit dibaca; salah ketik pada string seperti `"STUDENT"` tidak ditolak compiler; jenis anggota yang tidak dikenal diam-diam tidak mendapat diskon |

**Tidak diterima sebagai alasan:** "karena memakai String", tanpa menyebut bahwa jenis baru mengubah kode lama.

**Contoh jawaban penuh (12):** "OCP, baris 43 sampai 50 (discountFor). Tiap jenis anggota punya if sendiri, jadi menambah jenis staf berarti mengedit method ini, padahal seharusnya cukup tambah kelas baru. Kode lama bisa ikut rusak, dan jenis yang salah ketik diam-diam tidak mendapat diskon."

### Liskov Substitution (12 poin)

**Jawaban inti:** `SelfPacedCourse` mengaku sebagai `Course` yang punya `getInstructor()`, tetapi melempar `UnsupportedOperationException`. Ia menolak janji superclass-nya, sehingga tidak bisa menggantikan `Course`.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 27 sampai 30, atau `SelfPacedCourse`, atau `getInstructor()` pada `SelfPacedCourse`. Bila hanya menyebut tempat kegagalannya (`printInstructors()` baris 35 sampai 39) tetapi menjelaskan `SelfPacedCourse`: baris 2 poin |
| **Alasan melanggar.** `SelfPacedCourse` seharusnya bisa menggantikan `Course` tetapi melempar exception pada `getInstructor()`: 4. Hanya "kursus mandiri tidak punya pengajar": 2. | 4 | "kursus mandiri dipaksa punya pengajar padahal tidak", "subclass tidak memenuhi kontrak superclass", "tidak bisa menggantikan Course" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | `printInstructors()` gagal saat berjalan begitu ada `SelfPacedCourse` di katalog; compiler tidak menolaknya; sumber masalah sulit dilacak; pemanggil terpaksa memeriksa jenis kursus satu per satu |

**Tidak diterima sebagai alasan:** "karena subclass tidak punya nama kelas yang sama", "karena exception itu buruk".

**Contoh jawaban penuh (12):** "LSP, baris 27 sampai 30 (SelfPacedCourse). SelfPacedCourse extends Course tetapi getInstructor()-nya melempar exception, jadi tidak bisa menggantikan Course. Saat ada kursus mandiri di katalog, printInstructors() akan error ketika program berjalan, dan compiler tidak memberi peringatan."

### Interface Segregation (12 poin)

**Jawaban inti:** `LearningPlatform` memuat empat kemampuan sekaligus. `BasicPlatform` dipaksa menulis `openChat()` dan `exportCertificate()` yang tidak masuk akal baginya, lalu diisi badan kosong dan `return null`.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 3 sampai 8, atau 13 sampai 14, atau nama interface atau kelas yang memakainya |
| **Alasan melanggar.** Interface terlalu gemuk, dan `BasicPlatform` dipaksa mengisi method yang tidak relevan: 4. Hanya salah satunya: 3. Hanya "banyak method": 2. | 4 | "interface tidak kecil dan fokus", "platform dasar tidak punya chat atau sertifikat tetapi dipaksa menulisnya" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | pemanggil mengira method berfungsi padahal `exportCertificate()` mengembalikan `null` (bisa memicu `NullPointerException`) atau `openChat()` tidak melakukan apa-apa tanpa kabar; tiap perubahan interface memaksa semua kelas pengimplementasi ikut berubah; sulit tahu kemampuan sebenarnya kelas |

**Tidak diterima sebagai alasan:** "karena method-nya kosong" tanpa menyebut bahwa kelas dipaksa mengimplementasikan method yang tidak relevan.

**Contoh jawaban penuh (12):** "ISP, baris 3 sampai 8 dan 13 sampai 14. LearningPlatform punya empat method, jadi BasicPlatform dipaksa menulis openChat dan exportCertificate yang tidak dipakai, lalu diisi kosong dan null. Pemanggil mengira method itu berfungsi, padahal sertifikatnya null (bisa NullPointerException) dan chat tidak pernah terbuka."

### Dependency Inversion (12 poin)

**Jawaban inti:** `EnrollmentService` (kelas yang mengatur alur) membuat sendiri `SmtpMailer` yang konkret lewat `new`, bukan bergantung pada interface.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 58, atau `new` pada kelas konkret itu, atau kelas konkretnya (baris 53 sampai 55) |
| **Alasan melanggar.** `EnrollmentService` membuat objek konkret SMTP sendiri dan bergantung langsung padanya, bukan pada interface: 4. Hanya "bergantung pada SMTP" tanpa menyebut `new` atau interface: 3. Hanya "ada new": 2. | 4 | "terikat langsung ke implementasi", "tidak bergantung pada abstraksi", "tight coupling", "ketergantungan erat dengan SMTP" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | mengganti layanan email mengharuskan mengubah `EnrollmentService`; tidak bisa diuji dengan pengirim tiruan (harus memakai server email sungguhan); sulit dipakai ulang di lingkungan lain |

**Tidak diterima sebagai alasan:** "karena `new` itu buruk" tanpa menyebut bahwa kelasnya terikat ke implementasi.

**Contoh jawaban:**

- **Penuh (12):** "DIP, baris 58. EnrollmentService membuat sendiri SmtpMailer dengan new, jadi bergantung langsung ke kelas SMTP, bukan ke interface. Kalau layanan email diganti, EnrollmentService harus diubah, dan saat testing harus pakai server email asli karena tidak bisa diganti tiruan." (4 + 4 + 4)
- **Sebagian (9):** "DIP baris 58. EnrollmentService pakai new SmtpMailer. Salahnya karena tergantung ke SMTP. Susah diganti." (4 + 3 + 2)
- **Rendah (3):** "SRP, baris 58. EnrollmentService punya banyak objek. Jadi kodenya rumit." (prinsip tertukar: 0, baris 3; alasan dan dampak tidak sesuai kode: 0)

## Kasus perbatasan (untuk Dosen)

- **ISP atau LSP.** `return null` dan badan kosong pada `BasicPlatform` adalah gejala ISP, sedangkan `throw` pada `SelfPacedCourse` adalah gejala LSP. Bila mahasiswa menyebut ISP untuk interface gemuk dan menambahkan bahwa ini juga berdampak pada Liskov, tetap beri poin penuh.
- **`new SmtpMailer()` disebut SRP.** Salah label. Poin baris 3, poin prinsip 0, alasan dan dampak paling banyak 4. Slot SRP kelas yang sama ada di `enroll()`, jangan campur.
- **`enroll()` disebut DIP karena memanggil `mailer.send(...)`.** Salah label. Poin baris 3 bila menyebut `enroll()`, poin prinsip 0, alasan dan dampak paling banyak 4.
- **`printInstructors()` dipakai untuk slot LSP tanpa menyebut `SelfPacedCourse`.** Poin parsial pada alasan dan dampak sesuai tabel salah label. Poin identifikasi baris LSP 2 (menyebut tempat kegagalan).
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
