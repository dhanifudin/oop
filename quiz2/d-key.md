# Kunci Jawaban dan Rubrik Kuis 2
## Pemrograman Berbasis Objek (RTI253007), Versi D

**Rahasia: hanya untuk Dosen dan pemeriksa.** Jangan diperlihatkan kepada peserta kuis.

Kunci ini hanya memuat pertanyaan dan jawaban. Simpan lembar soal Versi D di samping kunci ini, karena nomor baris dan kode merujuk ke lembar soal.

## Petunjuk untuk pemeriksa

1. **Nilai gagasannya, bukan kata-katanya.** Jawaban dengan kalimat berbeda tetap benar bila maknanya sama. Salah ketik, huruf besar dan kecil, serta campuran istilah Indonesia dan Inggris tidak mengurangi nilai.
2. **Beri nilai bilangan bulat**, butir demi butir. Kesalahan yang sama tidak dikurangi dua kali.
3. Kolom **Juga diterima** berisi kata-kata lain yang tetap mendapat poin penuh. Bagian **Tidak diterima** berisi jawaban yang mendapat 0 untuk butir itu.
4. **Bila ragu, beri nilai yang lebih tinggi**, lalu tandai dengan tanda tanya (?) pada lembar skor. Dosen akan memeriksa ulang semua tanda tanya.
5. Penjelasan yang benar tetapi tidak ditanyakan tidak mendapat poin tambahan dan tidak dikurangi.
6. Jawaban ditulis di kertas terpisah. Cocokkan versi (D) dan nomor soal sebelum menilai.

Singkatan: SRP = Single Responsibility, OCP = Open/Closed, LSP = Liskov Substitution, ISP = Interface Segregation, DIP = Dependency Inversion.

| Soal | Bagian | Poin |
|---|---|---:|
| 1 | (a) output, (b) abstract class dan interface, (c) polimorfisme dan `instanceof`, (d) exception, (e) `Map` | 12 + 7 + 7 + 7 + 7 = 40 |
| 2 | SRP, OCP, LSP, ISP, DIP, masing-masing 12 | 60 |
| | **Total** | **100** |

## Soal 1: Sistem Pengiriman (40 poin)

Gambaran kode pada lembar soal: kelas abstrak `Delivery` (punya `customer`, method abstrak `dispatch()` yang `throws MissingAddressException`, dan `describe()`), interface `Trackable` (satu method `code()`), `CourierDelivery` (`Trackable`, melempar exception bila alamat kosong; kodenya `TRK-` diikuti panjang nama pelanggan), dan `PickupDelivery` (bukan `Trackable`, meng-override `describe()`). `main` mengisi daftar dengan ambil sendiri Gita, kurir Eko (alamat `Jl. Mawar 5`), dan kurir Fani (alamat kosong), lalu memproses daftar itu dalam looping.

### (a) Output program (12 poin)

**Pertanyaan:** Tuliskan persis output program saat `Main` dijalankan, baris demi baris.

**Jawaban inti:**

```text
Pickup ready for Gita
Courier sent to Jl. Mawar 5
Code: TRK-3
Failed: No address for Fani
Pickup For Gita
```

| Baris | Poin | Juga diterima | Bila hampir benar |
|------------------|-----|------------------------|------------------------|
| `Pickup ready for Gita` | 2 | spasi atau huruf besar berbeda | nama salah: 0 |
| `Courier sent to Jl. Mawar 5` | 2 | spasi atau huruf besar berbeda | alamat salah: 0 |
| `Code: TRK-3` | 2 | `Code : TRK-3` | angka bukan 3: 0 |
| `Failed: No address for Fani` | 3 | `failed: no address for fani` | hanya salah satu bagian (tanpa `Failed:` atau tanpa `No address for Fani`): 1 |
| `Pickup For Gita` | 3 | huruf besar berbeda | `For Gita` saja (lupa override): 1 |

Aturan tambahan:

- Baris tambahan yang tidak ada pada output: kurangi 2 poin, satu kali saja. Nilai tidak boleh di bawah 0.
- Urutan baris tertukar: kurangi 2 poin, satu kali saja.
- Baris dinilai menurut isinya, bukan menurut posisinya.

**Tidak diterima (salah umum):**

- `Code: TRK-4` atau kode lain. Penyebab: salah menghitung `customer.length()`. Nama `Eko` terdiri dari 3 huruf, jadi kodenya `TRK-3`.
- `Courier sent to` ditulis juga untuk `Fani`. Penyebab: melewatkan pengecekan alamat kosong (`address.isEmpty()`).
- `Code: ...` ditulis setelah `Pickup ready for Gita`. Penyebab: mengira `PickupDelivery` adalah `Trackable`.
- `For Gita` pada baris terakhir. Penyebab: lupa bahwa `PickupDelivery` meng-override `describe()`.

**Contoh jawaban:**

- **Penuh (12):** kelima baris persis seperti jawaban inti.
- **Sebagian (9):** `Pickup ready for Gita` / `Courier sent to Jl. Mawar 5` / `Code: TRK-3` / `Failed: No address for Fani`. Baris terakhir tidak ditulis. Nilai 2 + 2 + 2 + 3 = 9.
- **Rendah (4):** `Pickup ready for Gita` / `Courier sent to Jl. Mawar 5` / `Code: TRK-3` / `Code: TRK-3` / `Courier sent to ` / `For Gita`. Baris yang cocok dengan jawaban inti dihitung, baris yang tidak cocok bernilai 0, dan ada baris tambahan (minus 2).

### (b) Abstract class dan interface (7 poin)

**Pertanyaan:** Jelaskan mengapa `Delivery` dirancang sebagai abstract class, sedangkan `Trackable` sebagai interface.

**Jawaban inti:** `Delivery` adalah induk bagi satu keluarga kelas (kurir dan ambil sendiri) yang berbagi atribut `customer` dan method `describe()` yang sudah berisi kode, dan tiap subclass wajib mengisi method abstraknya. Objek `Delivery` umum tidak masuk akal. `Trackable` adalah kemampuan tambahan yang tidak dimiliki semua kelas (hanya `CourierDelivery`, `PickupDelivery` tidak), dan interface cocok untuk kemampuan yang bisa dimiliki kelas apa pun.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Alasan abstract class. Dua alasan benar: 3. Satu alasan: 2. Hanya "karena ada method abstract": 1. | 3 | satu keluarga atau "jenis dari"; berbagi atribut atau method berisi kode; memaksa subclass mengisi `dispatch()`; objek `Delivery` umum tidak boleh dibuat |
| Alasan interface. Dua alasan benar: 3. Satu alasan: 2. Hanya "interface isinya method tanpa isi": 1. | 3 | kemampuan tambahan; tidak semua kelas dapat dilacak (tracking) (`PickupDelivery` tidak); bisa dimiliki kelas yang tidak berkerabat; seperti kontrak atau janji |
| Satu kelas hanya boleh `extends` satu superclass tetapi boleh `implements` banyak interface. | 1 | atau: abstract class boleh punya atribut dan method berisi, interface tidak |

**Tidak diterima:** "abstract class lebih cepat atau lebih aman", "interface karena tidak punya method" (padahal `Trackable` punya `code()`), "karena diperintahkan soal".

**Contoh jawaban:**

- **Penuh (7):** "Delivery dibuat abstract class karena CourierDelivery dan PickupDelivery satu keluarga dan sama-sama punya customer dan describe(), dan semua wajib mengisi dispatch(). Trackable dibuat interface karena itu kemampuan tambahan yang hanya dimiliki CourierDelivery, PickupDelivery tidak. Selain itu satu kelas hanya boleh extends satu kelas tetapi boleh implements banyak interface." (3 + 3 + 1)
- **Sebagian (4):** "Delivery abstract class karena induk dari CourierDelivery dan PickupDelivery. Trackable interface karena kemampuan tambahan." (2 + 2 + 0)
- **Rendah (1):** "Karena interface hanya berisi method tanpa isi." (0 + 1 + 0)

### (c) Polimorfisme dan `instanceof` (7 poin)

**Pertanyaan:** Pemanggilan `d.dispatch()` dilakukan pada variabel bertipe `Delivery`, tetapi hasilnya berbeda untuk tiap objek. Sebutkan nama konsep ini dan jelaskan cara kerjanya. Lalu jelaskan mengapa program memeriksa `d instanceof Trackable`, bukan `d instanceof CourierDelivery`.

**Jawaban inti:** konsepnya polimorfisme. Versi `dispatch()` yang dijalankan ditentukan oleh objek sebenarnya yang dipegang variabel, bukan oleh tipe variabelnya, dan dipilih saat program berjalan. `instanceof Trackable` memeriksa kemampuan, bukan nama kelas, sehingga kelas lain yang juga `Trackable` ikut diproses tanpa mengubah looping.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Nama konsep | 1 | polimorfisme, polymorphism, dynamic binding, dynamic dispatch |
| Cara kerja. Objek sebenarnya yang menentukan dan dipilih saat program berjalan: 3. Hanya salah satunya: 2. Hanya "otomatis memilih yang cocok": 1. | 3 | "tergantung objeknya, bukan tipe variabelnya", "saat runtime", "versi milik objek yang menerima" |
| Alasan `instanceof Trackable`. Memeriksa kemampuan atau interface, dan kelas baru yang `Trackable` ikut tanpa mengubah looping: 3. Hanya salah satunya: 2. Hanya "karena PickupDelivery bukan Trackable": 1. | 3 | "yang diperiksa kemampuannya, bukan kelasnya", "kalau ada kelas baru yang `Trackable`, tidak perlu diubah" |

**Tidak diterima:** nama konsep "overloading" atau "inheritance saja" (0 untuk butir nama). Bila nama konsepnya hanya "overriding", butir nama 0, tetapi butir cara kerja tetap dinilai. Alasan "supaya lebih cepat" untuk `instanceof`: 0.

**Contoh jawaban:**

- **Penuh (7):** "Konsepnya polimorfisme. dispatch() yang dijalankan mengikuti objek aslinya (CourierDelivery atau PickupDelivery) walau variabelnya Delivery, dan dipilih saat program berjalan. Yang diperiksa Trackable karena itu kemampuan, jadi kalau ada kelas lain yang Trackable otomatis ikut tanpa mengubah looping." (1 + 3 + 3)
- **Sebagian (4):** "Polimorfisme, karena dispatch() berbeda tiap objek. Dipakai Trackable karena PickupDelivery bukan Trackable." (1 + 2 + 1)
- **Rendah (1):** "Itu overriding, jadi hasilnya beda." (0 + 1 + 0)

### (d) Exception (7 poin)

**Pertanyaan:** Seorang mahasiswa menghapus blok `try`/`catch` pada `main`, sehingga di dalam looping hanya tersisa `System.out.println(d.dispatch());`. Apa yang terjadi saat program dikompilasi? Jelaskan alasannya, termasuk mengapa hal itu terjadi walau `PickupDelivery.dispatch()` tidak memakai `throws`.

**Jawaban inti:** error kompilasi (`unreported exception MissingAddressException; must be caught or declared to be thrown`). `Delivery.dispatch()` dideklarasikan `throws MissingAddressException`, dan exception yang `extends Exception` wajib ditangani dengan `try`/`catch` atau diteruskan dengan `throws`. Compiler memeriksa berdasarkan tipe variabel (`Delivery`), bukan objek sebenarnya, jadi `PickupDelivery` yang tanpa `throws` tidak membantu.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Hasil: error saat kompilasi (program tidak bisa dijalankan) | 2 | "compile error", "tidak bisa di-compile", "unreported exception" |
| Alasan: `dispatch()` pada `Delivery` ber-`throws` exception yang wajib ditangani | 3 | "checked exception harus di-try/catch atau di-throws", "karena exception buatan sendiri extends Exception" |
| Poin halus: yang diperiksa tipe variabel `Delivery`, bukan objeknya, sehingga `PickupDelivery` tidak menolong | 2 | "karena d bertipe Delivery", "compiler tidak tahu isinya CourierDelivery atau PickupDelivery" |

**Tidak diterima:** `NullPointerException`, "program berjalan tetapi berhenti di elemen yang salah", "tidak terjadi apa-apa". Ini salah karena error muncul saat kompilasi, bukan saat program berjalan.

**Contoh jawaban:**

- **Penuh (7):** "Error saat compile, unreported exception. Karena dispatch() di Delivery pakai throws MissingAddressException jadi harus di-try/catch atau di-throws. Compiler melihat tipe variabel d yaitu Delivery, jadi walau PickupDelivery tidak throws tetap error." (2 + 3 + 2)
- **Sebagian (5):** "Compile error karena exception harus ditangani." (2 + 3 + 0)
- **Rendah (0):** "Programnya jalan tetapi error di data yang salah." (0 + 0 + 0)

### (e) `Map` dan `null` (7 poin)

**Pertanyaan:** Jelaskan mengapa `byId` memakai `Map` dan bukan `ArrayList`. Lalu, apa yang terjadi bila baris `byId.get("D9").describe()` dijalankan? Jelaskan penyebabnya dan cara mencegahnya.

**Jawaban inti:** `Map` mencari lewat kunci (`"D1"`) langsung tanpa memeriksa elemen satu per satu, sedangkan `ArrayList` perlu looping. Pada `byId.get("D9")` kuncinya tidak ada, sehingga `get(...)` mengembalikan `null`, lalu `describe()` dipanggil pada `null` dan melempar `NullPointerException`. Pencegahannya: periksa `null` sebelum dipakai atau pakai `containsKey("D9")`.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Alasan `Map`: pencarian langsung lewat kunci | 3 | "tidak perlu looping", "lebih cepat untuk data banyak", "kunci unik dan mudah dicari" |
| Hasil dan penyebab: `NullPointerException` karena `get("D9")` mengembalikan `null` (kunci tidak ada) | 2 | "error NPE", "null pointer", "objeknya tidak ada" |
| Pencegahan: cek `!= null` atau `containsKey` sebelum dipakai | 2 | `if (byId.get("D9") != null)`, `byId.containsKey("D9")`. Menangkap `NullPointerException` dengan `try`/`catch`: 1 poin |

**Tidak diterima:** "tidak terjadi apa-apa", "mencetak teks kosong", "ArrayList lebih lambat karena memorinya besar".

**Contoh jawaban:**

- **Penuh (7):** "Map dipakai supaya bisa mencari langsung pakai kunci D1 tanpa looping. byId.get("D9") hasilnya null karena tidak ada kunci D9, lalu describe() dipanggil di null jadi NullPointerException. Dicegah dengan cek if (... != null) atau containsKey dulu." (3 + 2 + 2)
- **Sebagian (5):** "Map lebih cepat mencari. Hasilnya error NullPointerException karena tidak ada D9." (3 + 2 + 0)
- **Rendah (2):** "Map dipakai karena bisa menyimpan dua data. D9 tidak ketemu jadi NullPointerException." (0 + 2 + 0)

## Soal 2: Sistem Tiket Konser (60 poin)

**Pertanyaan (ditulis sekali untuk kelima prinsip):** kode sengaja melanggar kelima prinsip SOLID, masing-masing satu kali. Untuk setiap prinsip, mahasiswa harus: (1) menuliskan prinsip yang dilanggar dan nomor baris yang melanggarnya (4 poin), (2) menjelaskan mengapa kode itu melanggar prinsip tersebut (4 poin), (3) menjelaskan masalah nyata yang muncul ketika sistem berkembang (4 poin). Mahasiswa tidak diminta menulis perbaikan. Ringkasan definisi SOLID tersedia di lembar soal.

**Peta pelanggaran** (nomor baris merujuk ke lembar soal):

| Prinsip | Baris | Penanda pada lembar soal |
|----------------|-----------|------------------------------|
| SRP | 49 sampai 53 | method `sell()` pada `BoxOffice`: menyimpan tiket, menagih pembayaran, dan mencetak tiket |
| OCP | 32 sampai 39 | method `priceFor()` dengan `if`/`else if` per kategori tiket |
| LSP | 26 sampai 29 (inti: 28) | `FreePass.price()` melempar `UnsupportedOperationException` |
| ISP | 3 sampai 8, dan 12 sampai 14 | interface `TicketMachine` empat method, `KioskMachine` mengisi `refundTicket()` dengan badan kosong, `printSeatMap()` dengan `return null`, dan `scanBarcode()` dengan `return true` |
| DIP | 48 (kelas pada 42 sampai 44) | `new PaypalGateway()` di dalam `BoxOffice` |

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

**Jawaban inti:** `sell()` menangani tiga hal sekaligus: menyimpan tiket ke daftar, menagih pembayaran lewat gateway, dan mencetak tiket. Ketiganya adalah tiga alasan untuk berubah, padahal satu kelas sebaiknya hanya punya satu.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 49 sampai 53, atau nama method |
| **Alasan melanggar.** Menyebut tiga tugas (simpan tiket, tagih pembayaran, cetak tiket) dan bahwa itu lebih dari satu tanggung jawab: 4. Dua tugas: 3. Hanya "terlalu banyak tugas": 2. Hanya "method terlalu panjang": 1. | 4 | "satu method mengerjakan tiga hal", "tiga alasan untuk berubah", "BoxOffice mengurus penyimpanan, pembayaran, dan pencetakan" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | mengubah format cetak tiket atau cara menagih berisiko merusak penyimpanan tiket; sulit diuji karena semuanya tercampur; rawan bentrok antar anggota tim karena satu berkas; sulit dipakai ulang |

**Tidak diterima sebagai dampak:** "kodenya jadi panjang" saja, "bikin pusing", "program jadi lambat".

**Contoh jawaban penuh (12):** "SRP, baris 49 sampai 53 (sell). Method ini menyimpan tiket, menagih pembayaran, dan mencetak tiket sekaligus, jadi punya tiga alasan untuk berubah. Kalau format cetak diubah, penyimpanan tiket bisa ikut rusak, dan sulit diuji karena semuanya tercampur."

### Open/Closed (12 poin)

**Jawaban inti:** `priceFor()` memakai `if`/`else if` untuk tiap kategori tiket. Menambah kategori baru, misalnya Gold, berarti mengubah method yang sama, bukan menambah kelas baru.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 32 sampai 39, atau nama method |
| **Alasan melanggar.** Cabang `if` per kategori, dan kategori baru memaksa mengubah kode lama: 4. Hanya salah satunya: 3. Hanya "if else panjang": 2. | 4 | "tidak terbuka untuk perluasan", "tiap ada kategori baru harus edit priceFor", "kode lama diubah tiap ada fitur baru" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | kode lama yang sudah teruji berisiko rusak; method makin panjang dan sulit dibaca; salah ketik pada string seperti `"VIP"` tidak ditolak compiler; kategori yang tidak dikenal diam-diam berharga 0 |

**Tidak diterima sebagai alasan:** "karena memakai String", tanpa menyebut bahwa jenis baru mengubah kode lama.

**Contoh jawaban penuh (12):** "OCP, baris 32 sampai 39 (priceFor). Tiap kategori punya if sendiri, jadi menambah kategori Gold berarti mengedit method ini, padahal seharusnya cukup tambah kelas baru. Kode lama bisa ikut rusak, dan kategori yang salah ketik diam-diam berharga 0."

### Liskov Substitution (12 poin)

**Jawaban inti:** `FreePass` mengaku sebagai `Ticket` yang punya `price()`, tetapi melempar `UnsupportedOperationException`. Ia menolak janji superclass-nya, sehingga tidak bisa menggantikan `Ticket`.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 26 sampai 29, atau `FreePass`, atau `price()` pada `FreePass`. Bila hanya menyebut tempat kegagalannya (`sell()`, baris 51) tetapi menjelaskan `FreePass`: baris 2 poin |
| **Alasan melanggar.** `FreePass` seharusnya bisa menggantikan `Ticket` tetapi melempar exception pada `price()`: 4. Hanya "tiket gratis tidak punya harga": 2. | 4 | "tiket gratis dipaksa punya harga padahal tidak", "subclass tidak memenuhi kontrak superclass", "tidak bisa menggantikan Ticket" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | `sell()` gagal saat berjalan begitu yang dijual adalah `FreePass`; compiler tidak menolaknya; sumber masalah sulit dilacak; pemanggil terpaksa memeriksa jenis tiket satu per satu |

**Tidak diterima sebagai alasan:** "karena subclass tidak punya nama kelas yang sama", "karena exception itu buruk".

**Contoh jawaban penuh (12):** "LSP, baris 26 sampai 29 (FreePass). FreePass extends Ticket tetapi price()-nya melempar exception, jadi tidak bisa menggantikan Ticket. Saat yang dijual FreePass, sell() akan error ketika program berjalan, dan compiler tidak memberi peringatan."

### Interface Segregation (12 poin)

**Jawaban inti:** `TicketMachine` memuat empat kemampuan sekaligus. `KioskMachine` dipaksa menulis `refundTicket()`, `printSeatMap()`, dan `scanBarcode()` yang tidak masuk akal baginya, lalu diisi badan kosong, `return null`, dan `return true`.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 3 sampai 8, atau 12 sampai 14, atau nama interface atau kelas yang memakainya |
| **Alasan melanggar.** Interface terlalu gemuk, dan `KioskMachine` dipaksa mengisi method yang tidak relevan: 4. Hanya salah satunya: 3. Hanya "banyak method": 2. | 4 | "interface tidak kecil dan fokus", "kios hanya menjual tiket tetapi dipaksa menulis refund dan scan" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | pemanggil mengira method berfungsi padahal `printSeatMap()` mengembalikan `null` (bisa memicu `NullPointerException`), `refundTicket()` tidak melakukan apa-apa tanpa kabar, dan `scanBarcode()` selalu menerima kode apa pun; tiap perubahan interface memaksa semua kelas pengimplementasi ikut berubah; sulit tahu kemampuan sebenarnya kelas |

**Tidak diterima sebagai alasan:** "karena method-nya kosong" tanpa menyebut bahwa kelas dipaksa mengimplementasikan method yang tidak relevan.

**Contoh jawaban penuh (12):** "ISP, baris 3 sampai 8 dan 12 sampai 14. TicketMachine punya empat method, jadi KioskMachine dipaksa menulis refundTicket, printSeatMap, dan scanBarcode yang tidak dipakai, lalu diisi kosong, null, dan true. Pemanggil mengira method itu berfungsi, padahal refund tidak pernah terjadi dan scanBarcode selalu menerima kode apa pun."

### Dependency Inversion (12 poin)

**Jawaban inti:** `BoxOffice` (kelas yang mengatur alur) membuat sendiri `PaypalGateway` yang konkret lewat `new`, bukan bergantung pada interface.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris 48, atau `new` pada kelas konkret itu, atau kelas konkretnya (baris 42 sampai 44) |
| **Alasan melanggar.** `BoxOffice` membuat objek konkret PayPal sendiri dan bergantung langsung padanya, bukan pada interface: 4. Hanya "bergantung pada PayPal" tanpa menyebut `new` atau interface: 3. Hanya "ada new": 2. | 4 | "terikat langsung ke implementasi", "tidak bergantung pada abstraksi", "tight coupling", "ketergantungan erat dengan PayPal" |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | mengganti penyedia pembayaran mengharuskan mengubah `BoxOffice`; tidak bisa diuji dengan gateway tiruan (harus memakai layanan pembayaran sungguhan); sulit dipakai ulang di lingkungan lain |

**Tidak diterima sebagai alasan:** "karena `new` itu buruk" tanpa menyebut bahwa kelasnya terikat ke implementasi.

**Contoh jawaban:**

- **Penuh (12):** "DIP, baris 48. BoxOffice membuat sendiri PaypalGateway dengan new, jadi bergantung langsung ke kelas PayPal, bukan ke interface. Kalau penyedia pembayaran diganti, BoxOffice harus diubah, dan saat testing harus pakai layanan PayPal asli karena tidak bisa diganti tiruan." (4 + 4 + 4)
- **Sebagian (9):** "DIP baris 48. BoxOffice pakai new PaypalGateway. Salahnya karena tergantung ke PayPal. Susah diganti." (4 + 3 + 2)
- **Rendah (3):** "SRP, baris 48. BoxOffice punya banyak objek. Jadi kodenya rumit." (prinsip tertukar: 0, baris 3; alasan dan dampak tidak sesuai kode: 0)

## Kasus perbatasan (untuk Dosen)

- **ISP atau LSP.** `return true`, `return null`, dan badan kosong pada `KioskMachine` adalah gejala ISP, sedangkan `throw` pada `FreePass` adalah gejala LSP. Bila mahasiswa menyebut ISP untuk interface gemuk dan menambahkan bahwa ini juga berdampak pada Liskov, tetap beri poin penuh.
- **`new PaypalGateway()` disebut SRP.** Salah label. Poin baris 3, poin prinsip 0, alasan dan dampak paling banyak 4. Slot SRP kelas yang sama ada di `sell()`, jangan campur.
- **`sell()` disebut LSP atau DIP.** Salah label. Poin baris 3 bila menyebut `sell()`, poin prinsip 0, alasan dan dampak paling banyak 4. Perhatikan: `sell()` memang memanggil `t.price()` dan `gateway.charge(...)`, jadi alasan yang menyebut kegagalan `FreePass` di `sell()` untuk slot LSP tetap diterima.
- **`priceFor()` disebut SRP.** Salah label, perlakuan sama.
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
