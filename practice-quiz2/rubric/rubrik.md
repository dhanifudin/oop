---
title: "Rubrik Penilaian Kuis 2 Praktik (Pertemuan 9 sampai 11)"
subtitle: "Pemrograman Berbasis Objek (RTI253007/8), TI 2B, Politeknik Negeri Malang"
---

# 1. Tujuan dan cara membaca rubrik

Kuis 2 praktik dikerjakan di repositori `oop-quiz2-laundry` atau `oop-quiz2-ride`. Autograder hanya mengukur **apa yang bisa dibuat** mahasiswa. Mahasiswa yang lulus tes belum tentu mengerti alasannya, dan mahasiswa yang mengerti belum tentu sempat menyelesaikan kodenya. Karena itu nilai akhir dibagi dua:

| Bagian | Cara mengukur | Bobot |
|---|---|---:|
| **Implementasi** | Skor autograder (22 kelompok tes, 5 tahap) | 60 |
| **Penjelasan** | Penjelasan lisan atas kode sendiri setelah sesi (5 pertanyaan) | 40 |
| **Total** | | **100** |

Penilaian dikelompokkan menjadi **lima konsep**, satu konsep per tahap kuis. Setiap konsep dinilai dua kali: sebagai implementasi (indikator `I1` sampai `I5`) dan sebagai penjelasan (indikator `L1` sampai `L5`). Selisih keduanya menghasilkan **profil kemampuan** (bagian 4).

# 2. Rubrik implementasi (autograder)

Skor tiap konsep diambil dari jumlah poin tahap yang sesuai di tab **Actions**, lalu dikalikan 0,6. Tingkat ditentukan dari persentase poin tahap tersebut.

| Kode | Indikator | Bobot | Kriteria 3 (Baik) | Kriteria 2 (Cukup) | Kriteria 1 (Kurang) |
|--|---------|--:|-------------------|-------------------|-------------------|
| I1 | Class dan enkapsulasi (tahap 1, 15 poin) | 9 | Poin tahap 80% ke atas. Constructor, getter, dan field private bekerja benar. | Poin tahap 50% sampai 79%. Objek bisa dibuat dan dibaca, tetapi field belum sepenuhnya private. | Poin tahap di bawah 50%. Objek belum bisa dibuat atau dibaca dengan benar. |
| I2 | Kelas abstrak dan interface (tahap 2, 20 poin) | 12 | Poin tahap 80% ke atas. Kedua subclass mengisi method abstrak dengan tarif benar dan interface diimplementasikan oleh subclass yang tepat. | Poin tahap 50% sampai 79%. Sebagian subclass benar, atau interface belum dipasang pada kelas yang tepat. | Poin tahap di bawah 50%. Subclass belum dibuat atau method abstrak belum diisi. |
| I3 | Polimorfisme dan exception (tahap 3, 20 poin) | 12 | Poin tahap 80% ke atas. Perhitungan memakai tipe induk tanpa cabang per subclass, `instanceof` dipakai untuk kemampuan, exception dilempar dan ditangkap dengan benar. | Poin tahap 50% sampai 79%. Perhitungan benar tetapi validasi atau `try/catch` masih ada yang salah. | Poin tahap di bawah 50%. Perhitungan atau validasi belum berjalan. |
| I4 | Collections: List dan Map (tahap 4, 15 poin) | 9 | Poin tahap 80% ke atas. Data disimpan di `List` dan dicari lewat `Map`, urutan terjaga, data yang tidak ada mengembalikan `null`. | Poin tahap 50% sampai 79%. Tambah dan hitung benar, tetapi pencarian atau urutan masih salah. | Poin tahap di bawah 50%. Penyimpanan data belum berjalan atau memakai array. |
| I5 | Penerapan SOLID: SRP, OCP, LSP, DIP (tahap 5, 30 poin) | 18 | Poin tahap 80% ke atas. Dependensi diberikan lewat constructor dan bertipe interface, kelas tidak mencetak sendiri, jenis baru bekerja tanpa mengubah kode. | Poin tahap 50% sampai 79%. Sebagian prinsip terpenuhi, misalnya `checkout` bekerja tetapi masih membuat objek konkret sendiri. | Poin tahap di bawah 50%. `checkout` belum berjalan atau prinsipnya belum terpenuhi. |

Nilai implementasi per konsep = 0,6 x poin autograder tahap tersebut. Jumlah kelima konsep paling banyak 60.

# 3. Rubrik penjelasan (lisan atas kode sendiri)

Setiap mahasiswa menerima **lima pertanyaan, satu per konsep**, tentang kode yang ia tulis sendiri. Mahasiswa membuka kodenya, menunjuk bagian yang dimaksud, lalu menjelaskan. Penguji menambahkan satu pertanyaan lanjutan ("bagaimana jika ...") per konsep, lalu memberi **skor 1 sampai 5**. Skor lisan = bobot x skor / 5.

Bila tahapnya tidak sempat dikerjakan, mahasiswa menjelaskan **bagaimana ia akan mengerjakannya**. Dengan begitu pemahaman tanpa kode tetap terukur.

Skala skor yang sama dipakai untuk kelima konsep:

| Skor | Arti | Ciri jawaban |
|--|----------|------------------------------|
| 5 | Baik | Menunjuk kode yang benar, menjelaskan **mengapa** dengan istilah yang tepat, dan menjawab pertanyaan lanjutan. |
| 4 | Baik, ada kekurangan kecil | Seperti skor 5, tetapi ada satu istilah kurang tepat, atau pertanyaan lanjutan baru terjawab setelah satu petunjuk. |
| 3 | Cukup | Menunjuk kode dan menyebut **apa** yang dilakukannya, tetapi alasannya umum atau pertanyaan lanjutan belum terjawab. |
| 2 | Cukup lemah | Sebagian penjelasan benar, tetapi ada kekeliruan konsep yang jelas atau kodenya hanya bisa ditunjuk dengan bantuan. |
| 1 | Kurang | Tidak bisa menunjuk kodenya, penjelasannya keliru, atau tidak menjawab. |

Kolom Kriteria pada tabel indikator di bawah menjelaskan skor 5, 3, dan 1 untuk tiap konsep. Skor 4 dan 2 adalah nilai di antaranya.

| Kode | Indikator | Bobot | Skor 5 (Baik) | Skor 3 (Cukup) | Skor 1 (Kurang) |
|--|---------|--:|-------------------|-------------------|-------------------|
| L1 | Menjelaskan enkapsulasi | 6 | Menunjuk kode yang benar, menjelaskan **mengapa** field dibuat private dan diakses lewat method, memakai istilah yang tepat, dan menjawab pertanyaan lanjutan. | Menunjuk kode dan menyebut **apa** yang dilakukannya, tetapi alasannya umum ("supaya aman") atau pertanyaan lanjutan belum terjawab. | Tidak bisa menunjuk kodenya, atau penjelasannya keliru. |
| L2 | Menjelaskan kelas abstrak dan interface | 8 | Menjelaskan mengapa kelas induk abstrak dan mengapa kemampuan dibuat interface, serta **perbedaan keduanya** (hubungan "adalah" dan "bisa melakukan"), dengan contoh dari kodenya. | Menjelaskan salah satunya dengan benar, atau menyebut definisi tetapi belum bisa mengaitkannya dengan kodenya. | Menukar kedua konsep atau tidak bisa membedakannya. |
| L3 | Menjelaskan polimorfisme dan exception | 8 | Menjelaskan bagaimana satu pemanggilan menghasilkan perilaku berbeda menurut objek sebenarnya, mengapa tidak perlu cabang `if` per subclass, dan alur exception dari `throw` sampai `catch`. | Menjelaskan hasilnya ("tarifnya beda") tetapi belum menjelaskan mekanismenya, atau alur exception baru sebagian benar. | Tidak bisa menjelaskan mengapa tarif berbeda, atau mengira `catch` dijalankan tanpa `throw`. |
| L4 | Menjelaskan collections | 6 | Menjelaskan mengapa memakai `List` (urutan) dan `Map` (pencarian lewat kunci), apa yang dikembalikan bila kunci tidak ada, dan pengaruhnya pada kode. | Menyebut fungsi `List` dan `Map` tetapi belum bisa memilih mana yang tepat untuk suatu kebutuhan. | Menganggap `List` dan `Map` sama, atau tidak tahu mengapa keduanya dipakai. |
| L5 | Menjelaskan SOLID | 12 | Menjelaskan satu prinsip yang dilanggar bila kode diubah (misalnya `Desk` membuat objek konkret sendiri), **dampaknya** bagi perubahan atau pengujian, dan cara memperbaikinya. | Menyebut nama prinsip atau definisinya dengan benar, tetapi belum bisa menunjukkannya di kodenya atau menjelaskan dampaknya. | Tidak bisa menjelaskan, atau hanya menghafal singkatan tanpa makna. |

Pedoman: skor 5 atau 4 bila menjawab **mengapa** dan pertanyaan lanjutan, skor 3 bila hanya menjawab **apa**, skor 2 atau 1 bila ada kekeliruan atau tidak bisa menunjuk kode. Mahasiswa yang tidak menjawab sama sekali mendapat skor 1. Mahasiswa yang diam lama boleh diberi satu petunjuk; petunjuk yang dipakai menurunkan skor satu angka.

# 4. Profil kemampuan

Profil ditentukan **per konsep**, dari dua hal:

- **Implementasi kuat**: poin autograder tahap tersebut 70% ke atas.
- **Penjelasan kuat**: skor lisan 3, 4, atau 5.

| Implementasi | Penjelasan | Profil | Tindak lanjut yang disarankan |
|---|---|---|---|
| Kuat | Kuat | **Menguasai** | Tidak perlu tindak lanjut. Bisa diberi soal pengayaan. |
| Kuat | Lemah | **Menerapkan, belum menjelaskan** | Kode benar tetapi alasan belum dipahami. Bisa karena meniru atau coba-coba. Ulangi sesi lisan singkat dengan kode yang diubah di tempat. |
| Lemah | Kuat | **Memahami, belum menerapkan** | Konsepnya jelas tetapi sulit menuliskannya. Beri latihan kode tambahan dan sintaks Java, bukan penjelasan ulang. |
| Lemah | Lemah | **Belum menguasai** | Ulangi konsepnya dari dasar dengan contoh kecil, lalu latihan terbimbing. |

**Profil umum** adalah profil yang paling sering muncul di antara lima konsep. Bila jumlahnya sama, dipakai urutan pada tabel di atas. Lembar nilai juga mencatat konsep mana yang masuk ke tiap profil, misalnya "Menguasai: K1 K2 K4; Menerapkan, belum menjelaskan: K5". Rekap kelas menghitung jumlah mahasiswa pada tiap profil per konsep, sehingga terlihat konsep mana yang **paling sulit dijelaskan** oleh satu kelas.

# 5. Nilai akhir

Nilai akhir = jumlah nilai implementasi (paling banyak 60) + jumlah nilai lisan (paling banyak 40). Nilai lisan per konsep = bobot lisan x skor / 5.

| Konsep | Implementasi | Lisan | Total |
|---|---:|---:|---:|
| K1 Class dan enkapsulasi | 9 | 6 | 15 |
| K2 Kelas abstrak dan interface | 12 | 8 | 20 |
| K3 Polimorfisme dan exception | 12 | 8 | 20 |
| K4 Collections | 9 | 6 | 15 |
| K5 SOLID | 18 | 12 | 30 |
| **Jumlah** | **60** | **40** | **100** |

Dua contoh untuk membaca hasilnya:

| Mahasiswa | Autograder | Lisan (skor K1 sampai K5) | Nilai akhir | Gambaran |
|---|---:|---|---:|---|
| P | 100 | 1, 1, 1, 1, 1 | 68,0 | Semua tes lulus, tetapi tidak bisa menjelaskan. Profil: Menerapkan, belum menjelaskan. |
| Q | 55 | 5, 5, 5, 5, 5 | 73,0 | Tahap 1 sampai 3 lulus, tahap 4 dan 5 belum dikerjakan, tetapi bisa menjelaskan semuanya. Profil: Menguasai K1 sampai K3, Memahami K4 dan K5. |

Nilai akhir keduanya berdekatan, tetapi profilnya berbeda dan tindak lanjutnya juga berbeda. Itulah alasan profil dilaporkan di samping nilai.

# 6. Prosedur sesi penjelasan

1. Sesi lisan dilakukan setelah autograder selesai, di hari yang sama atau berikutnya. Kode mahasiswa tidak boleh diubah setelah waktu pengumpulan.
2. Satu rubrik ini berlaku untuk kedua versi kasus. **Nomor absen ganjil mengerjakan `oop-quiz2-laundry`, nomor absen genap mengerjakan `oop-quiz2-ride`.** Struktur kelas, poin, dan indikator kedua versi sama, hanya nama kelas dan angkanya yang berbeda. Mahasiswa membuka repositorinya sendiri di editor. **Varian pertanyaan** ditentukan dari nomor absen: sisa bagi 4 bernilai 1 atau 2 memakai varian A, sisa bagi 4 bernilai 3 atau 0 memakai varian B. Dalam satu versi, varian A dan B jadi bergantian, sehingga jawaban tidak bisa dihafal dari teman.
3. Waktu sekitar 5 menit per mahasiswa, atau sekitar 2,5 jam untuk 30 mahasiswa. Boleh dibagi dalam dua sesi.
4. Skor autograder disalin dari tab **Actions** ke sheet *Skor Tes* di `nilai-kuis2.xlsx`. Saat sesi lisan, penguji membuka sheet *Sesi Lisan*. Di sana tiap mahasiswa punya lima baris (K1 sampai K5) yang sudah memuat pertanyaan, pertanyaan lanjutan, dan ciri jawaban skor 5, 3, dan 1 sesuai versi dan varian mahasiswa itu. Penguji hanya memilih skor 1 sampai 5 dari dropdown, tanpa membuka rubrik lagi. Sheet *Nilai* menghitung semuanya otomatis.
5. Lembar nilai dan panduan penguji memuat kunci jawaban dan **tidak dibagikan** kepada mahasiswa.
