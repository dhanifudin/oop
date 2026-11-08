# Kuis 2, Versi A
## Pemrograman Berbasis Objek (RTI253007), D-IV Teknik Informatika

| | |
|---|---|
| **Cakupan** | Pertemuan 9 sampai 11 |
| **Waktu** | 90 menit |
| **Bobot** | 100 poin (Soal 1: 40 poin, Soal 2: 60 poin) |

**Petunjuk**

- Jawab pada lembar jawaban terpisah. Tulis versi soal (A) dan nomor soal pada lembar jawaban.
- Nomor di sebelah kiri kode adalah nomor baris. Gunakan nomor itu untuk menunjuk bagian kode.
- Seluruh kode pada kedua soal dapat dikompilasi dan dijalankan.
- Anjuran waktu: Soal 1 sekitar 30 menit, Soal 2 sekitar 60 menit.

## Soal 1 (40 poin): Sistem Notifikasi

Perhatikan kode berikut.

<!--CODE:a/Notification.java-->

**(a)** (12 poin) Tuliskan persis output program saat `Main` dijalankan, baris demi baris.

**(b)** (7 poin) Jelaskan mengapa `Notification` dirancang sebagai abstract class, sedangkan `Retryable` sebagai interface.

**(c)** (7 poin) Pemanggilan `n.send()` dilakukan pada variabel bertipe `Notification`, tetapi hasilnya berbeda untuk tiap objek. Sebutkan nama konsep ini dan jelaskan cara kerjanya. Lalu jelaskan mengapa program memeriksa `n instanceof Retryable`, bukan `n instanceof EmailNotification`.

**(d)** (7 poin) Seorang mahasiswa menghapus blok `try`/`catch` pada `main`, sehingga di dalam looping hanya tersisa `System.out.println(n.send());`. Apa yang terjadi saat program dikompilasi? Jelaskan alasannya, termasuk mengapa hal itu terjadi walau `SmsNotification.send()` tidak memakai `throws`.

**(e)** (7 poin) Jelaskan mengapa `byId` memakai `Map` dan bukan `ArrayList`. Lalu, apa yang terjadi bila baris `byId.get("N9").describe()` dijalankan? Jelaskan penyebabnya dan cara mencegahnya.

### Ringkasan Prinsip SOLID (untuk Soal 2)

Gunakan ringkasan ini sebagai acuan. Anda tidak perlu menghafal definisinya.

**Single Responsibility.** Satu kelas sebaiknya punya satu tanggung jawab, yaitu satu alasan untuk berubah. *Tanyakan pada kode:* berapa alasan kelas ini harus diubah?

**Open/Closed.** Kelas terbuka untuk diperluas, tertutup untuk diubah. Fitur baru ditambah lewat kelas baru, bukan dengan mengubah kode lama. *Tanyakan pada kode:* bila muncul jenis baru, kode lama mana yang harus diubah?

**Liskov Substitution.** Subclass harus bisa menggantikan superclass-nya di mana pun tanpa membuat program salah. *Tanyakan pada kode:* adakah subclass yang menolak atau gagal memenuhi janji superclass-nya?

**Interface Segregation.** Interface sebaiknya kecil dan fokus, sehingga kelas tidak dipaksa mengisi method yang tidak relevan. *Tanyakan pada kode:* adakah kelas yang terpaksa menulis method yang tidak masuk akal baginya?

**Dependency Inversion.** Kelas yang mengatur alur (kelas tingkat tinggi) bergantung pada interface, bukan pada kelas konkret. *Tanyakan pada kode:* apakah kelas ini membuat sendiri objek konkret yang dipakainya?

```{=latex}
\newpage
```

## Soal 2 (60 poin): Sistem Parkir Kampus

Kode berikut adalah bagian dari sistem parkir kampus. Kode ini dapat dikompilasi dan dijalankan, tetapi sengaja dirancang buruk: **kelima prinsip SOLID dilanggar, masing-masing satu kali.**

<!--CODE:a/Parking.java-->

Untuk **setiap** prinsip SOLID pada ringkasan di halaman 2:

1. Tuliskan prinsip yang dilanggar dan nomor baris yang melanggarnya. (4 poin)
2. Jelaskan mengapa kode itu melanggar prinsip tersebut. (4 poin)
3. Jelaskan masalah nyata yang muncul ketika sistem berkembang, misalnya saat ada jenis baru, saat teknologi diganti, atau saat kode diuji. (4 poin)

Setiap prinsip bernilai 12 poin.
