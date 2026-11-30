# Aturan penulisan

- Jangan pernah menggunakan em-dash (—) di konten yang dihasilkan. Gunakan
  koma, titik dua, tanda kurung, atau dua kalimat terpisah.
- **Tulis dengan bahasa Indonesia instruksional yang formal, bukan
  terjemahan kaku dan bukan pula gaya santai/gaul.** Narasi jobsheet/slide
  memakai bahasa baku, selayaknya dosen menulis handout resmi, tapi tidak
  boleh terbaca seperti terjemahan mekanis kata per kata dari bahasa
  Inggris. Dua kegagalan yang harus dihindari sekaligus: (1) prosa kaku
  hasil terjemahan textbook, dengan frasa transisi yang janggal
  ("Perhatikan bahwa...", "Ini juga jadi contoh sederhana bagaimana...");
  (2) gaya santai/gaul (kontraksi seperti "nggak", "kayak", "gimana",
  "kepikiran"; sapaan basa-basi seperti "Nah,", "Yuk,"; kata pengisi
  seperti "banget", "kok", "sih"). Hindari juga huruf kapital semua untuk
  penekanan di tengah kalimat (mis. "TAPI JUGA", "HANYA"); pakai pilihan
  kata atau penekanan markdown. Sapaan "kamu"/"mahasiswa" tetap dipakai
  dan itu bukan berarti gaya santai. Bacakan ulang tiap kalimat dan
  tanyakan dua hal: apakah ini terdengar seperti tulisan instruksional
  formal profesional (bukan terjemahan mekanis), dan apakah ini terdengar
  seperti handout kuliah (bukan pesan chat)? Berlaku juga untuk versi
  Inggris: bahasa akademik formal, sapaan langsung "you" tetap boleh,
  tapi hindari kontraksi berat ("it's", "you're", "here's", "let's") dan
  selingan yang kesannya mengobrol santai.
- Bahasa Indonesia adalah bahasa utama (`id/`); versi Inggris (`en/`) adalah
  cermin struktural, bukan terjemahan bebas: bagian, urutan, gambar, dan
  contoh kode harus identik, hanya narasi yang diterjemahkan.
- Istilah teknis bahasa Inggris TETAP dalam bahasa Inggris di materi
  berbahasa Indonesia, untuk menghindari makna ganda/salah: dependency
  injection, constructor injection, interface, refactoring, code smell,
  override, exception, getter/setter, repository, signature, dst. Narasi di
  sekitarnya tetap bahasa Indonesia. Khusus **signature**: JANGAN
  diterjemahkan jadi "tanda tangan" (arti harfiahnya beda total, hanya
  berarti tanda tangan tulisan tangan dalam bahasa Indonesia sehari-hari,
  membingungkan di konteks method).
- Aturan di atas berlaku untuk **semua** istilah teknis, bukan hanya daftar
  contoh itu ("don't translate technical terms, keep it on english to avoid
  misintepretation"). Pakai: command, file, library, connection, table, row,
  column, List, placeholder, concatenate, resource, database engine, default
  port, object, class, value, return value, throw/handle (di-handle),
  reload, input, user, window, button, field, memory, storage, persistence,
  authentication, authorization, credential, error message, project,
  pattern. Bukan: perintah, berkas, pustaka, koneksi, tabel, baris (data),
  kolom, daftar (List), objek, kelas, nilai (value), jendela, tombol,
  penyimpanan, autentikasi, kredensial. Kata kerja biasa (menyimpan,
  membaca, mengubah, menghapus) dan kata dalam analogi (formulir, papan
  tulis, lemari arsip) tetap bahasa Indonesia. Nama resmi mata kuliah tidak
  diubah. Baru diterapkan pada materi Pertemuan 15; materi lain masih memakai
  istilah lama sampai ada permintaan untuk menyeragamkannya.
- Pakai istilah yang lazim di kalangan programmer Indonesia: **"error"** (bukan
  "galat") dan **"output"** (bukan "keluaran"). Dek Pertemuan 6 sudah memakai
  "error"/"output"; dek dan jobsheet lain masih memakai "galat" sampai ada
  permintaan eksplisit untuk penyeragaman se-repo.
- Sebutan dosen memakai **"Dosen"** saja, tidak ada "asisten/Asisten".
- **Tidak ada git di jobsheet.** OOP adalah fokus mata kuliah ini, bukan
  version control. Jangan tambahkan langkah `git init`/branch/commit ke
  jobsheet mana pun.
- Semua kode Java memakai package `id.ac.polinema` (domain institusi
  dibalik: "polinema.ac.id" -> `id.ac.polinema`).
- Kode Java di slide dan jobsheet memakai identifier DAN string literal
  bahasa Inggris (`Rectangle`, `OrderProcessor`, `"REGULAR"`, `"Invalid
  order."`, dst.) di KEDUA bahasa materi, supaya kode di `id/` dan `en/`
  betul-betul identik dan hanya narasi yang diterjemahkan. Ini juga
  berlaku untuk teks yang di-`System.out.println(...)`, termasuk pesan
  "hello world" pertama di Pertemuan 1 dan output method seperti
  `printInfo()` (mis. `"balance"`, bukan `"saldo"`; `"Welcome to Bank
  Mini!"`, bukan versi Indonesia). Ini pernah lolos tanpa disadari: tiga
  pertemuan pertama sempat memakai literal Indonesia di dalam kode
  sebelum ditemukan dan diperbaiki, termasuk checkpoint di jobsheet yang
  mengutip output tsb persis (harus ikut diperbaiki juga). Setelah
  menulis kode baru, grep `System.out.println` di `code-src/` yang baru
  ditambahkan untuk memastikan tidak ada kata bahasa Indonesia yang
  lolos.

## Gaya penyampaian untuk mahasiswa pemula

Mahasiswa mata kuliah ini masih pemula; materi yang lengkap tetapi padat
pernah ditolak pengguna ("the students are lower grades, ensure the
explaination and delivery method understandable"). Berlaku untuk slide dan
jobsheet baru atau yang direvisi (contoh acuan: Pertemuan 7):

- **Satu gagasan per slide**: satu term-box, ATAU satu gambar, ATAU satu
  blok kode, ditambah paling banyak dua kalimat pendek.
- **Analogi dulu, istilah kemudian**: buka konsep baru dengan gambaran
  sehari-hari (resep keluarga untuk overriding, kata "bayar" di kasir untuk
  overloading), baru sebutkan istilah Java-nya.
- **Irama tetap per konsep**: masalah, analogi, definisi singkat,
  gambar/diagram, contoh kode kecil, telusuri output, latihan.
- **Slide "Telusuri"** setelah contoh kode: langkah bernomor yang berakhir
  dengan output yang tercetak, sebelum mahasiswa diminta menebak sendiri.
- **Kalimat pendek, kata umum**: sekitar 20 kata per kalimat; satu istilah
  dipakai konsisten dengan kata yang sama.
- **Kode kecil**: 6-7 baris per blok, satu hal baru per blok, komentar
  menandai baris yang perlu diperhatikan.
- **Latihan tertutup** di dalam Bagian (tebak output, benar/salah, pilih
  versi, isi titik-titik); pertanyaan penalaran terbuka hanya di slide
  Tugas penutup.
- **Buang detail lanjutan** yang tidak dibutuhkan pemula (mis. covariant
  return type, `static` hiding, aturan type promotion).
- **Rangkuman** paling banyak tiga butir; perbandingan dua konsep memakai
  tabel.
- **Jobsheet**: tiap Langkah berurutan "Tujuan langkah ini", aksi bernomor,
  gambar kode, "Output yang diharapkan" sebagai blok teks, "Mengapa
  demikian?", lalu Checkpoint dan "Jika gagal".
