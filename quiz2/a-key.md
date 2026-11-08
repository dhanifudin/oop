# Kunci Jawaban dan Rubrik Kuis 2
## Pemrograman Berbasis Objek (RTI253007), Versi A

**Rahasia: hanya untuk Dosen dan pemeriksa.** Jangan diperlihatkan kepada peserta kuis.

Kunci ini hanya memuat pertanyaan dan jawaban. Simpan lembar soal Versi A di samping kunci ini, karena nomor baris dan kode merujuk ke lembar soal.

## Petunjuk untuk pemeriksa

1. **Nilai gagasannya, bukan kata-katanya.** Jawaban dengan kalimat berbeda tetap benar bila maknanya sama. Salah ketik, huruf besar dan kecil, serta campuran istilah Indonesia dan Inggris tidak mengurangi nilai.
2. **Beri nilai bilangan bulat**, butir demi butir. Kesalahan yang sama tidak dikurangi dua kali.
3. Kolom **Juga diterima** berisi kata-kata lain yang tetap mendapat poin penuh. Bagian **Tidak diterima** berisi jawaban yang mendapat 0 untuk butir itu.
4. **Bila ragu, beri nilai yang lebih tinggi**, lalu tandai dengan tanda tanya (?) pada lembar skor. Dosen akan memeriksa ulang semua tanda tanya.
5. Penjelasan yang benar tetapi tidak ditanyakan tidak mendapat poin tambahan dan tidak dikurangi.
6. Jawaban ditulis di kertas terpisah. Cocokkan versi (A) dan nomor soal sebelum menilai.

Singkatan: SRP = Single Responsibility, OCP = Open/Closed, LSP = Liskov Substitution, ISP = Interface Segregation, DIP = Dependency Inversion.

| Soal | Bagian | Poin |
|---|---|---:|
| 1 | (a) output, (b) abstract class dan interface, (c) polimorfisme dan `instanceof`, (d) exception, (e) `Map` | 12 + 7 + 7 + 7 + 7 = 40 |
| 2 | SRP, OCP, LSP, ISP, DIP, masing-masing 12 | 60 |
| | **Total** | **100** |

## Soal 1: Sistem Notifikasi (40 poin)

Gambaran kode pada lembar soal: kelas abstrak `Notification` (punya `recipient`, method abstrak `send()` yang `throws InvalidRecipientException`, dan `describe()`), interface `Retryable` (satu method `maxRetries()`), `EmailNotification` (`Retryable`, melempar exception bila alamat tidak memuat `@`), dan `SmsNotification` (bukan `Retryable`, meng-override `describe()`). `main` mengisi daftar dengan email valid `nadia@mail.com`, SMS `0812-1111`, dan email `sari.mail.com` (tanpa `@`), lalu memproses daftar itu dalam looping.

### (a) Output program (12 poin)

**Pertanyaan:** Tuliskan persis output program saat `Main` dijalankan, baris demi baris.

**Jawaban inti:**

```text
Email sent to nadia@mail.com
Retries: 3
SMS sent to 0812-1111
Failed: Bad email: sari.mail.com
SMS To 0812-1111
```

| Baris | Poin | Juga diterima | Bila hampir benar |
|------------------|-----|------------------------|------------------------|
| `Email sent to nadia@mail.com` | 2 | spasi atau huruf besar berbeda | alamat salah: 0 |
| `Retries: 3` | 2 | `Retries : 3`, `Retries:3` | angka bukan 3: 0 |
| `SMS sent to 0812-1111` | 2 | spasi atau huruf besar berbeda | nomor salah: 0 |
| `Failed: Bad email: sari.mail.com` | 3 | `failed: bad email: sari.mail.com` | hanya salah satu bagian (tanpa `Failed:` atau tanpa `Bad email: ...`): 1 |
| `SMS To 0812-1111` | 3 | huruf besar berbeda | `To 0812-1111` saja (lupa override): 1 |

Aturan tambahan:

- Baris tambahan yang tidak ada pada output (misalnya `Retries: 3` kedua): kurangi 2 poin, satu kali saja. Nilai tidak boleh di bawah 0.
- Urutan baris tertukar: kurangi 2 poin, satu kali saja.

**Tidak diterima (salah umum):**

- `Retries: 3` muncul lagi setelah baris SMS. Penyebab: mengira `SmsNotification` adalah `Retryable`.
- `Email sent to sari.mail.com`. Penyebab: melewatkan pengecekan `@`, padahal alamat itu tidak punya `@`.
- Output berhenti setelah `Failed:`. Penyebab: mengira program berhenti saat exception, padahal `catch` ada di dalam looping dan baris terakhir tetap dicetak.

**Contoh jawaban:**

- **Penuh (12):** kelima baris persis seperti jawaban inti.
- **Sebagian (9):** baris 1 sampai 4 benar, baris kelima tidak ditulis. Nilai 2 + 2 + 2 + 3 = 9.
- **Rendah (4):** `Email sent to nadia@mail.com`, `Retries: 3`, `SMS sent to 0812-1111`, `Retries: 3`, `Email sent to sari.mail.com`. Baris 1, 2, 3 benar (6), baris 4 dan 5 salah (0), ada baris tambahan (minus 2). Nilai 6 - 2 = 4.

### (b) Abstract class dan interface (7 poin)

**Pertanyaan:** Jelaskan mengapa `Notification` dirancang sebagai abstract class, sedangkan `Retryable` sebagai interface.

**Jawaban inti:** `Notification` adalah induk bagi satu keluarga kelas (email, SMS) yang berbagi atribut `recipient` dan method `describe()` yang sudah berisi kode, dan tiap subclass wajib mengisi `send()`. Objek `Notification` umum tidak masuk akal. `Retryable` adalah kemampuan tambahan yang tidak dimiliki semua notifikasi (hanya email), dan interface cocok untuk kemampuan yang bisa dimiliki kelas apa pun.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Alasan abstract class. Dua alasan benar: 3. Satu alasan: 2. Hanya "karena ada method abstract": 1. | 3 | satu keluarga atau "jenis dari"; berbagi atribut atau method berisi kode; memaksa subclass mengisi `send()`; objek `Notification` umum tidak boleh dibuat |
| Alasan interface. Dua alasan benar: 3. Satu alasan: 2. Hanya "interface isinya method tanpa isi": 1. | 3 | kemampuan tambahan; tidak semua notifikasi bisa dicoba ulang (SMS tidak); bisa dimiliki kelas yang tidak berkerabat; seperti kontrak atau janji |
| Satu kelas hanya boleh `extends` satu superclass tetapi boleh `implements` banyak interface. | 1 | atau: abstract class boleh punya atribut dan method berisi, interface tidak |

**Tidak diterima:** "abstract class lebih cepat atau lebih aman", "interface karena tidak punya method" (padahal `Retryable` punya `maxRetries()`), "karena diperintahkan soal".

**Contoh jawaban:**

- **Penuh (7):** "Notification dibuat abstract class karena email dan SMS satu keluarga dan sama-sama punya recipient dan describe(), dan semua wajib mengisi send(). Retryable dibuat interface karena itu kemampuan tambahan yang hanya dimiliki email, SMS tidak. Selain itu satu kelas hanya boleh extends satu kelas tetapi boleh implements banyak interface." (3 + 3 + 1)
- **Sebagian (4):** "Notification abstract class karena induk dari Email dan SMS. Retryable interface karena kemampuan tambahan." (2 + 2 + 0)
- **Rendah (1):** "Karena interface hanya berisi method tanpa isi." (0 + 1 + 0)

### (c) Polimorfisme dan `instanceof` (7 poin)

**Pertanyaan:** Pemanggilan `n.send()` dilakukan pada variabel bertipe `Notification`, tetapi hasilnya berbeda untuk tiap objek. Sebutkan nama konsep ini dan jelaskan cara kerjanya. Lalu jelaskan mengapa program memeriksa `n instanceof Retryable`, bukan `n instanceof EmailNotification`.

**Jawaban inti:** konsepnya polimorfisme. Versi `send()` yang dijalankan ditentukan oleh objek sebenarnya yang dipegang variabel, bukan oleh tipe variabelnya, dan dipilih saat program berjalan. `instanceof Retryable` memeriksa kemampuan, bukan nama kelas, sehingga notifikasi lain yang juga `Retryable` ikut diproses tanpa mengubah looping.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Nama konsep | 1 | polimorfisme, polymorphism, dynamic binding, dynamic dispatch |
| Cara kerja. Objek sebenarnya yang menentukan dan dipilih saat program berjalan: 3. Hanya salah satunya: 2. Hanya "otomatis memilih yang cocok": 1. | 3 | "tergantung objeknya, bukan tipe variabelnya", "saat runtime", "versi milik objek yang menerima" |
| Alasan `instanceof Retryable`. Memeriksa kemampuan atau interface, dan kelas baru yang `Retryable` ikut tanpa mengubah looping: 3. Hanya salah satunya: 2. Hanya "karena SMS tidak Retryable": 1. | 3 | "yang diperiksa kemampuannya, bukan kelasnya", "kalau ada `PushNotification` yang `Retryable`, tidak perlu diubah" |

**Tidak diterima:** nama konsep "overloading" atau "inheritance saja" (0 untuk butir nama). Bila nama konsepnya hanya "overriding", butir nama 0, tetapi butir cara kerja tetap dinilai. Alasan "supaya lebih cepat" untuk `instanceof`: 0.

**Contoh jawaban:**

- **Penuh (7):** "Konsepnya polimorfisme. send() yang dijalankan mengikuti objek aslinya (Email atau SMS) walau variabelnya Notification, dan dipilih saat program berjalan. Yang diperiksa Retryable karena itu kemampuan, jadi kalau ada kelas lain yang Retryable otomatis ikut tanpa mengubah looping." (1 + 3 + 3)
- **Sebagian (4):** "Polimorfisme, karena send() berbeda tiap objek. Dipakai Retryable karena SMS tidak Retryable." (1 + 2 + 1)
- **Rendah (1):** "Itu overriding, jadi hasilnya beda." (0 + 1 + 0)

### (d) Exception (7 poin)

**Pertanyaan:** Seorang mahasiswa menghapus blok `try`/`catch` pada `main`, sehingga di dalam looping hanya tersisa `System.out.println(n.send());`. Apa yang terjadi saat program dikompilasi? Jelaskan alasannya, termasuk mengapa hal itu terjadi walau `SmsNotification.send()` tidak memakai `throws`.

**Jawaban inti:** error kompilasi (`unreported exception InvalidRecipientException; must be caught or declared to be thrown`). `Notification.send()` dideklarasikan `throws InvalidRecipientException`, dan exception yang `extends Exception` wajib ditangani dengan `try`/`catch` atau diteruskan dengan `throws`. Compiler memeriksa berdasarkan tipe variabel (`Notification`), bukan objek sebenarnya, jadi `SmsNotification` yang tanpa `throws` tidak membantu.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Hasil: error saat kompilasi (program tidak bisa dijalankan) | 2 | "compile error", "tidak bisa di-compile", "unreported exception" |
| Alasan: `send()` pada `Notification` ber-`throws` exception yang wajib ditangani | 3 | "checked exception harus di-try/catch atau di-throws", "karena exception buatan sendiri extends Exception" |
| Poin halus: yang diperiksa tipe variabel `Notification`, bukan objeknya, sehingga `SmsNotification` tidak menolong | 2 | "karena n bertipe Notification", "compiler tidak tahu isinya SMS atau email" |

**Tidak diterima:** `NullPointerException`, "program berjalan tetapi berhenti di email ketiga", "tidak terjadi apa-apa". Ini salah karena error muncul saat kompilasi, bukan saat program berjalan.

**Contoh jawaban:**

- **Penuh (7):** "Error saat compile, unreported exception. Karena send() di Notification pakai throws InvalidRecipientException jadi harus di-try/catch atau di-throws. Compiler melihat tipe variabel n yaitu Notification, jadi walau SmsNotification tidak throws tetap error." (2 + 3 + 2)
- **Sebagian (5):** "Compile error karena exception harus ditangani." (2 + 3 + 0)
- **Rendah (0):** "Programnya jalan tetapi error di email yang salah." (0 + 0 + 0)

### (e) `Map` dan `null` (7 poin)

**Pertanyaan:** Jelaskan mengapa `byId` memakai `Map` dan bukan `ArrayList`. Lalu, apa yang terjadi bila baris `byId.get("N9").describe()` dijalankan? Jelaskan penyebabnya dan cara mencegahnya.

**Jawaban inti:** `Map` mencari lewat kunci (`"N2"`) langsung tanpa memeriksa elemen satu per satu, sedangkan `ArrayList` perlu looping. Pada `byId.get("N9")` kuncinya tidak ada, sehingga `get(...)` mengembalikan `null`, lalu `describe()` dipanggil pada `null` dan melempar `NullPointerException`. Pencegahannya: periksa `null` sebelum dipakai atau pakai `containsKey("N9")`.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Alasan `Map`: pencarian langsung lewat kunci | 3 | "tidak perlu looping", "lebih cepat untuk data banyak", "kunci unik dan mudah dicari" |
| Hasil dan penyebab: `NullPointerException` karena `get("N9")` mengembalikan `null` (kunci tidak ada) | 2 | "error NPE", "null pointer", "objeknya tidak ada" |
| Pencegahan: cek `!= null` atau `containsKey` sebelum dipakai | 2 | `if (byId.get("N9") != null)`, `byId.containsKey("N9")`. Menangkap `NullPointerException` dengan `try`/`catch`: 1 poin |

**Tidak diterima:** "tidak terjadi apa-apa", "mencetak teks kosong", "ArrayList lebih lambat karena memorinya besar".

**Contoh jawaban:**

- **Penuh (7):** "Map dipakai supaya bisa mencari langsung pakai kunci N2 tanpa looping. byId.get("N9") hasilnya null karena tidak ada kunci N9, lalu describe() dipanggil di null jadi NullPointerException. Dicegah dengan cek if (... != null) atau containsKey dulu." (3 + 2 + 2)
- **Sebagian (5):** "Map lebih cepat mencari. Hasilnya error NullPointerException karena tidak ada N9." (3 + 2 + 0)
- **Rendah (2):** "Map dipakai karena bisa menyimpan dua data. N9 tidak ketemu jadi NullPointerException." (0 + 2 + 0)

## Soal 2: Sistem Parkir Kampus (60 poin)

**Pertanyaan (ditulis sekali untuk kelima prinsip):** kode sistem parkir sengaja melanggar kelima prinsip SOLID, masing-masing satu kali. Untuk setiap prinsip, mahasiswa harus: (1) menuliskan prinsip yang dilanggar dan nomor baris yang melanggarnya (4 poin), (2) menjelaskan mengapa kode itu melanggar prinsip tersebut (4 poin), (3) menjelaskan masalah nyata yang muncul ketika sistem berkembang (4 poin). Mahasiswa tidak diminta menulis perbaikan. Ringkasan definisi SOLID tersedia di lembar soal.

**Peta pelanggaran** (nomor baris merujuk ke lembar soal):

| Prinsip | Baris | Penanda pada lembar soal |
|----------------|-----------|------------------------------|
| SRP | 49 sampai 54 | method `checkOut()`: menghitung biaya, menyimpan, mencetak struk |
| OCP | 41 sampai 48 | method `calculateFee()` dengan `if`/`else if` per jenis kendaraan |
| LSP | 28 sampai 32 (inti: 31) | `Bicycle.getPlate()` melempar `UnsupportedOperationException` |
| ISP | 3 sampai 8, dan 13 sampai 14 | interface `ParkingDevice` empat method, `ManualGate` mengisi `scanPlate()` dengan `return null` dan `chargeEWallet()` dengan badan kosong |
| DIP | 39 (kelas pada 33 sampai 35) | `new MySqlTicketStore()` di dalam `ParkingService` |

**Cara menilai butir (1), prinsip dan baris (4 poin):** prinsip yang benar 1 poin. Baris 3 poin bila mahasiswa menyebut nomor baris, nama method, atau nama kelas yang tepat (nomor baris tidak wajib bila nama benar). Hanya menyebut seluruh kelas `ParkingService` tanpa menunjuk bagiannya: 2 poin. Salah tempat: 0.

**Bila mahasiswa salah label atau memberi perlakuan lain:**

| Yang ditulis mahasiswa | Perlakuan |
|----------------------------|--------------------------------------------|
| Bagian kode benar, tetapi prinsipnya tertukar (misalnya `checkOut()` disebut OCP) | Prinsip 0, baris 3. Alasan dan dampak dinilai dari isinya, paling banyak 4 dari 8 poin bila penjelasannya cocok dengan kodenya |
| Prinsip benar, baris salah atau tidak ditulis | Prinsip 1, baris 0 atau 1. Alasan dan dampak dinilai normal |
| Satu bagian kode dipakai untuk dua prinsip (misalnya `new MySqlTicketStore()` disebut SRP dan DIP) | Nilai pada slot prinsip yang sesuai. Satu bagian kode tidak dihitung dua kali |
| Menyebut pelanggaran lain di luar peta | Tidak ada poin tambahan dan tidak dikurangi |
| Menuliskan perbaikan (kode atau rancangan) | Tidak ada poin tambahan dan tidak dikurangi |

### Single Responsibility (12 poin)

**Jawaban inti:** `checkOut()` menangani tiga hal sekaligus: menghitung biaya, menyimpan ke database, dan mencetak struk. Ketiganya adalah tiga alasan untuk berubah, padahal satu kelas sebaiknya hanya punya satu.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | lihat aturan di atas |
| **Alasan melanggar.** Menyebut tiga tugas (hitung biaya, simpan, cetak struk) dan bahwa itu lebih dari satu tanggung jawab: 4. Dua tugas: 3. Hanya "terlalu banyak tugas": 2. Hanya "method terlalu panjang": 1. | 4 | "satu method mengerjakan tiga hal", "tiga alasan untuk berubah", "kelas tidak fokus", "ParkingService mengurus tarif, database, dan struk" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | mengubah format struk atau cara menyimpan berisiko merusak hitungan biaya; sulit diuji karena semuanya tercampur; rawan bentrok antar anggota tim karena satu berkas; sulit dipahami dan dipakai ulang |

**Tidak diterima sebagai dampak:** "kodenya jadi panjang" saja, "bikin pusing", "program jadi lambat".

**Contoh jawaban penuh (12):** "SRP, baris 49 sampai 54 (checkOut). Method ini menghitung biaya, menyimpan ke database, dan mencetak struk sekaligus, jadi punya tiga alasan untuk berubah. Kalau format struk diubah, kode hitung biaya bisa ikut rusak, dan sulit diuji karena semuanya tercampur."

### Open/Closed (12 poin)

**Jawaban inti:** `calculateFee()` memakai `if`/`else if` untuk tiap jenis kendaraan. Menambah jenis baru, misalnya Truck, berarti mengubah method yang sama, bukan menambah kelas baru.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | lihat aturan di atas; menyebut `calculateFee` saja sudah cukup |
| **Alasan melanggar.** Cabang `if` per jenis, dan jenis baru memaksa mengubah kode lama: 4. Hanya salah satunya: 3. Hanya "if else panjang": 2. | 4 | "tidak terbuka untuk perluasan", "tiap ada Truck harus edit calculateFee", "kode lama diubah tiap ada fitur baru" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | kode lama yang sudah teruji berisiko rusak; method makin panjang dan sulit dibaca; salah ketik pada string seperti `"CAR"` tidak ditolak compiler; sulit diuji per jenis |

**Tidak diterima sebagai alasan:** "karena memakai String", tanpa menyebut bahwa jenis baru mengubah kode lama.

**Contoh jawaban penuh (12):** "OCP, baris 41 sampai 48 (calculateFee). Tiap jenis kendaraan punya if sendiri, jadi menambah Truck berarti mengedit method ini, padahal seharusnya cukup tambah kelas baru. Kode lama yang sudah benar bisa ikut rusak dan method makin panjang."

### Liskov Substitution (12 poin)

**Jawaban inti:** `Bicycle` mengaku sebagai `Vehicle` yang punya `getPlate()`, tetapi melempar `UnsupportedOperationException`. Ia menolak janji superclass-nya, sehingga tidak bisa menggantikan `Vehicle`.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 28 sampai 32, atau `Bicycle`, atau `getPlate()` pada `Bicycle`. Bila hanya menyebut tempat kegagalannya (`printAllPlates()` baris 55 sampai 59 atau baris 51 sampai 52 pada `checkOut()`) tetapi menjelaskan `Bicycle`: baris 2 poin |
| **Alasan melanggar.** `Bicycle` seharusnya bisa menggantikan `Vehicle` tetapi melempar exception pada `getPlate()`: 4. Hanya "Bicycle tidak punya plat": 2. | 4 | "sepeda dipaksa punya plat padahal tidak", "subclass tidak memenuhi kontrak superclass", "tidak bisa menggantikan Vehicle" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | program gagal saat berjalan begitu `Bicycle` masuk daftar (`printAllPlates()`, `checkOut()`); compiler tidak menolaknya; sumber masalah sulit dilacak; pemanggil terpaksa memeriksa jenis kendaraan satu per satu |

**Tidak diterima sebagai alasan:** "karena Bicycle tidak punya nama kelas yang sama", "karena exception itu buruk".

**Contoh jawaban penuh (12):** "LSP, baris 28 sampai 32 (Bicycle). Bicycle extends Vehicle tetapi getPlate()-nya melempar exception, jadi tidak bisa menggantikan Vehicle. Saat ada Bicycle di daftar, printAllPlates() akan error ketika program berjalan, dan compiler tidak memberi peringatan."

### Interface Segregation (12 poin)

**Jawaban inti:** `ParkingDevice` memuat empat kemampuan sekaligus. `ManualGate` dipaksa menulis `scanPlate()` dan `chargeEWallet()` yang tidak masuk akal baginya, lalu diisi `return null` dan badan kosong.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 3 sampai 8, atau 10 sampai 15, atau 13 sampai 14, atau nama `ParkingDevice` atau `ManualGate` |
| **Alasan melanggar.** Interface terlalu gemuk, dan `ManualGate` dipaksa mengisi method yang tidak relevan: 4. Hanya salah satunya: 3. Hanya "banyak method": 2. | 4 | "interface tidak kecil dan fokus", "gerbang manual tidak bisa scan plat atau bayar e-wallet tetapi dipaksa menulisnya" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | pemanggil mengira method berfungsi padahal hasilnya `null` (bisa memicu `NullPointerException`) atau saldo tidak dipotong tanpa kabar; tiap perubahan interface memaksa semua kelas pengimplementasi ikut berubah; sulit tahu kemampuan sebenarnya kelas |

**Tidak diterima sebagai alasan:** "karena method-nya kosong" tanpa menyebut bahwa kelas dipaksa mengimplementasikan method yang tidak relevan.

**Contoh jawaban penuh (12):** "ISP, baris 3 sampai 8 dan 13 sampai 14. ParkingDevice punya empat method, jadi ManualGate dipaksa menulis scanPlate dan chargeEWallet yang tidak dipakai, lalu diisi null dan kosong. Pemanggil mengira method itu berfungsi, padahal scanPlate mengembalikan null (bisa NullPointerException) dan saldo tidak dipotong."

### Dependency Inversion (12 poin)

**Jawaban inti:** `ParkingService` (kelas yang mengatur alur) membuat sendiri `MySqlTicketStore` yang konkret lewat `new`, bukan bergantung pada interface.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 39, atau `new MySqlTicketStore()`, atau kelas `MySqlTicketStore` (baris 33 sampai 35) |
| **Alasan melanggar.** `ParkingService` membuat objek konkret MySQL sendiri dan bergantung langsung padanya, bukan pada interface: 4. Hanya "bergantung pada MySQL" tanpa menyebut `new` atau interface: 3. Hanya "ada new": 2. | 4 | "terikat langsung ke implementasi", "tidak bergantung pada abstraksi", "tight coupling", "ketergantungan erat dengan MySQL" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | mengganti database mengharuskan mengubah `ParkingService`; tidak bisa diuji dengan penyimpanan tiruan (harus memakai database sungguhan); sulit dipakai ulang di lingkungan lain |

**Tidak diterima sebagai alasan:** "karena `new` itu buruk" tanpa menyebut bahwa kelasnya terikat ke implementasi.

**Contoh jawaban:**

- **Penuh (12):** "DIP, baris 39. ParkingService membuat sendiri MySqlTicketStore dengan new, jadi bergantung langsung ke kelas MySQL, bukan ke interface. Kalau database diganti, ParkingService harus diubah, dan saat testing harus pakai database MySQL asli karena tidak bisa diganti tiruan." (4 + 4 + 4)
- **Sebagian (9):** "DIP baris 39. ParkingService pakai new MySqlTicketStore. Salahnya karena tergantung ke MySQL. Susah diganti." (4 + 3 + 2)
- **Rendah (3):** "SRP, baris 39. ParkingService punya banyak objek. Jadi kodenya rumit." (prinsip tertukar: 0, baris 3; alasan dan dampak tidak sesuai kode: 0)

## Kasus perbatasan (untuk Dosen)

- **ISP atau LSP.** Badan kosong dan `return null` pada `ManualGate` adalah gejala ISP, sedangkan `throw` pada `Bicycle` adalah gejala LSP. Bila mahasiswa menyebut ISP untuk `ParkingDevice` dan menambahkan bahwa ini juga berdampak pada Liskov, tetap beri poin penuh. Bila mahasiswa memakai `ManualGate` untuk slot LSP dan tidak menyebut `Bicycle` sama sekali, beri nilai parsial pada alasan dan dampak sesuai tabel salah label, tetapi poin prinsip LSP tidak diberikan.
- **`new MySqlTicketStore()` disebut SRP.** Salah label. Poin baris 3, poin prinsip 0, alasan dan dampak paling banyak 4.
- **`checkOut()` disebut OCP atau DIP.** Salah label, perlakuan sama.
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
