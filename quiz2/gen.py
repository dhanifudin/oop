#!/usr/bin/env python3
"""Generate quiz2 question sheets (<v>.md) and answer keys (<v>-key.md) for
versions B, C, D from the Java snippets in quiz2/<v>/. Version A is
hand-written (a.md, a-key.md) and is not touched. Line numbers in the keys are
read from the snippet sources, never typed by hand.

Usage: python3 -I gen.py
"""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent


# ---------------------------------------------------------------- helpers
def read_lines(path):
    return (BASE / path).read_text(encoding="utf-8").split("\n")


def ln(src, pattern):
    for i, line in enumerate(src, 1):
        if re.search(pattern, line):
            return i
    raise ValueError(f"pattern not found: {pattern}")


def rng(src, pattern):
    start = ln(src, pattern)
    depth = 0
    seen = False
    for i in range(start - 1, len(src)):
        depth += src[i].count("{") - src[i].count("}")
        seen = seen or "{" in src[i]
        if seen and depth == 0:
            return start, i + 1
    raise ValueError(f"unbalanced braces for {pattern}")


def span(a, b):
    return f"{a} sampai {b}" if a != b else f"{a}"


def score_a(student, rows):
    """Score a student's output for part (a) by the key's own rule."""
    expected = {r["text"]: r["pts"] for r in rows}
    total = sum(expected[l] for l in set(student) if l in expected)
    extra = [l for l in student if l not in expected]
    if extra:
        total = max(0, total - 2)
    return total


def block(lines):
    return "\n".join(lines)


# ---------------------------------------------------------------- Soal 1
SOAL1 = {
    "B": dict(
        dir="b", file="Payment", base="Payment", iface="Refundable", imeth="refundDays()",
        exc="InvalidAmountException", c1="CardPayment", c2="CashPayment", op="pay()", v="p",
        attr="payer", family="kartu dan tunai", cap="dapat dikembalikan dananya (refund)",
        finalkey="P2", missing="P9", obj_missing="Payment", e1="Rina", e2="Dodi", e3="Sita",
    ),
    "C": dict(
        dir="c", file="Booking", base="Booking", iface="Cancellable", imeth="freeCancelDays()",
        exc="InvalidNightsException", c1="HotelBooking", c2="FlightBooking", op="confirm()", v="b",
        attr="guest", family="hotel dan penerbangan", cap="dapat dibatalkan gratis",
        finalkey="B1", missing="B9", obj_missing="Booking", e1="Citra", e2="Budi", e3="Ayu",
    ),
    "D": dict(
        dir="d", file="Delivery", base="Delivery", iface="Trackable", imeth="code()",
        exc="MissingAddressException", c1="CourierDelivery", c2="PickupDelivery", op="dispatch()", v="d",
        attr="customer", family="kurir dan ambil sendiri", cap="dapat dilacak (tracking)",
        finalkey="D1", missing="D9", obj_missing="Delivery", e1="Gita", e2="Eko", e3="Fani",
    ),
}

# Expected output lines per version: (text, points, accepted, almost)
OK = "spasi atau huruf besar berbeda"
LINES = {
    "B": [
        ("Card paid 150000", 2, OK, "angka salah: 0"),
        ("Refund days: 14", 2, "`Refund days : 14`, `Refund days:14`", "angka bukan 14: 0"),
        ("Failed: Bad amount: 0", 3, "`failed: bad amount: 0`",
         "hanya salah satu bagian (tanpa `Failed:` atau tanpa `Bad amount: 0`): 1"),
        ("Cash paid 20000", 2, OK, "angka salah: 0"),
        ("Cash Payer Sita", 3, "huruf besar berbeda", "`Payer Sita` saja (lupa override): 1"),
    ],
    "C": [
        ("Failed: Bad nights: 0", 3, "`failed: bad nights: 0`",
         "hanya salah satu bagian (tanpa `Failed:` atau tanpa `Bad nights: 0`): 1"),
        ("Flight booked for Budi", 2, OK, "nama salah: 0"),
        ("Hotel booked for Ayu", 2, OK, "nama salah: 0"),
        ("Free cancel: 2 days", 2, "`Free cancel : 2 days`", "angka bukan 2: 0"),
        ("Hotel Guest Ayu", 3, "huruf besar berbeda", "`Guest Ayu` saja (lupa override): 1"),
    ],
    "D": [
        ("Pickup ready for Gita", 2, OK, "nama salah: 0"),
        ("Courier sent to Jl. Mawar 5", 2, OK, "alamat salah: 0"),
        ("Code: TRK-3", 2, "`Code : TRK-3`", "angka bukan 3: 0"),
        ("Failed: No address for Fani", 3, "`failed: no address for fani`",
         "hanya salah satu bagian (tanpa `Failed:` atau tanpa `No address for Fani`): 1"),
        ("Pickup For Gita", 3, "huruf besar berbeda", "`For Gita` saja (lupa override): 1"),
    ],
}

# Part (a): common errors and sample outputs (scored automatically)
A_ERRORS = {
    "B": [
        "`Refund days: 14` ditulis juga setelah `Cash paid 20000`. Penyebab: mengira `CashPayment` adalah `Refundable`.",
        "`Card paid 0` ditulis untuk kartu Dodi. Penyebab: melewatkan pengecekan `amount <= 0`, padahal exception dilempar sebelum `return`.",
        "`Refund days: 14` ditulis juga untuk kartu Dodi yang gagal. Penyebab: lupa bahwa exception melompati sisa blok `try`, termasuk pengecekan `instanceof`.",
        "`Payer Sita` pada baris terakhir. Penyebab: lupa bahwa `CashPayment` meng-override `describe()`.",
    ],
    "C": [
        "`Free cancel: 2 days` ditulis juga setelah `Flight booked for Budi`. Penyebab: mengira `FlightBooking` adalah `Cancellable`.",
        "Baris pertama ditulis `Hotel booked for Citra`. Penyebab: melewatkan pengecekan `nights <= 0`. Hotel Citra memiliki 0 malam, sehingga exception dilempar.",
        "`Free cancel: 2 days` ditulis setelah baris `Failed:`. Exception menghentikan elemen itu sebelum pengecekan `instanceof`.",
        "`Guest Ayu` pada baris terakhir. Penyebab: lupa bahwa `HotelBooking` meng-override `describe()`.",
    ],
    "D": [
        "`Code: TRK-4` atau kode lain. Penyebab: salah menghitung `customer.length()`. Nama `Eko` terdiri dari 3 huruf, jadi kodenya `TRK-3`.",
        "`Courier sent to` ditulis juga untuk `Fani`. Penyebab: melewatkan pengecekan alamat kosong (`address.isEmpty()`).",
        "`Code: ...` ditulis setelah `Pickup ready for Gita`. Penyebab: mengira `PickupDelivery` adalah `Trackable`.",
        "`For Gita` pada baris terakhir. Penyebab: lupa bahwa `PickupDelivery` meng-override `describe()`.",
    ],
}
A_SAMPLES = {
    "B": {
        "sebagian": ["Card paid 150000", "Refund days: 14", "Failed: Bad amount: 0", "Cash paid 20000"],
        "rendah": ["Card paid 150000", "Refund days: 14", "Card paid 0", "Refund days: 14", "Cash paid 20000", "Payer Sita"],
    },
    "C": {
        "sebagian": ["Failed: Bad nights: 0", "Flight booked for Budi", "Hotel booked for Ayu", "Free cancel: 2 days"],
        "rendah": ["Hotel booked for Citra", "Flight booked for Budi", "Hotel booked for Ayu", "Free cancel: 2 days", "Free cancel: 2 days", "Guest Ayu"],
    },
    "D": {
        "sebagian": ["Pickup ready for Gita", "Courier sent to Jl. Mawar 5", "Code: TRK-3", "Failed: No address for Fani"],
        "rendah": ["Pickup ready for Gita", "Courier sent to Jl. Mawar 5", "Code: TRK-3", "Code: TRK-3", "Courier sent to ", "For Gita"],
    },
}


def sheet_soal1_questions(p):
    return f"""**(a)** (12 poin) Tuliskan persis output program saat `Main` dijalankan, baris demi baris.

**(b)** (7 poin) Jelaskan mengapa `{p['base']}` dirancang sebagai abstract class, sedangkan `{p['iface']}` sebagai interface.

**(c)** (7 poin) Pemanggilan `{p['v']}.{p['op']}` dilakukan pada variabel bertipe `{p['base']}`, tetapi hasilnya berbeda untuk tiap objek. Sebutkan nama konsep ini dan jelaskan cara kerjanya. Lalu jelaskan mengapa program memeriksa `{p['v']} instanceof {p['iface']}`, bukan `{p['v']} instanceof {p['c1']}`.

**(d)** (7 poin) Seorang mahasiswa menghapus blok `try`/`catch` pada `main`, sehingga di dalam looping hanya tersisa `System.out.println({p['v']}.{p['op']});`. Apa yang terjadi saat program dikompilasi? Jelaskan alasannya, termasuk mengapa hal itu terjadi walau `{p['c2']}.{p['op'].replace('()', '')}()` tidak memakai `throws`.

**(e)** (7 poin) Jelaskan mengapa `byId` memakai `Map` dan bukan `ArrayList`. Lalu, apa yang terjadi bila baris `byId.get("{p['missing']}").describe()` dijalankan? Jelaskan penyebabnya dan cara mencegahnya.
"""


SOLID_BOX = """### Ringkasan Prinsip SOLID (untuk Soal 2)

Gunakan ringkasan ini sebagai acuan. Anda tidak perlu menghafal definisinya.

**Single Responsibility.** Satu kelas sebaiknya punya satu tanggung jawab, yaitu satu alasan untuk berubah. *Tanyakan pada kode:* berapa alasan kelas ini harus diubah?

**Open/Closed.** Kelas terbuka untuk diperluas, tertutup untuk diubah. Fitur baru ditambah lewat kelas baru, bukan dengan mengubah kode lama. *Tanyakan pada kode:* bila muncul jenis baru, kode lama mana yang harus diubah?

**Liskov Substitution.** Subclass harus bisa menggantikan superclass-nya di mana pun tanpa membuat program salah. *Tanyakan pada kode:* adakah subclass yang menolak atau gagal memenuhi janji superclass-nya?

**Interface Segregation.** Interface sebaiknya kecil dan fokus, sehingga kelas tidak dipaksa mengisi method yang tidak relevan. *Tanyakan pada kode:* adakah kelas yang terpaksa menulis method yang tidak masuk akal baginya?

**Dependency Inversion.** Kelas yang mengatur alur (kelas tingkat tinggi) bergantung pada interface, bukan pada kelas konkret. *Tanyakan pada kode:* apakah kelas ini membuat sendiri objek konkret yang dipakainya?
"""

S2_TITLE = {"B": "Sistem Klinik", "C": "Platform Kursus Daring", "D": "Sistem Tiket Konser"}
S2_INTRO = {
    "B": "Kode berikut adalah bagian dari sistem sebuah klinik.",
    "C": "Kode berikut adalah bagian dari platform kursus daring.",
    "D": "Kode berikut adalah bagian dari sistem tiket konser.",
}
S1_TITLE = {"B": "Sistem Pembayaran", "C": "Sistem Pemesanan", "D": "Sistem Pengiriman"}
S2_FILE = {"B": "Clinic", "C": "Course", "D": "Ticket"}


def make_sheet(v):
    p = SOAL1[v]
    d = p["dir"]
    return f"""# Kuis 2, Versi {v}
## Pemrograman Berbasis Objek (RTI253007), D-IV Teknik Informatika

| | |
|---|---|
| **Cakupan** | Pertemuan 9 sampai 11 |
| **Waktu** | 90 menit |
| **Bobot** | 100 poin (Soal 1: 40 poin, Soal 2: 60 poin) |

**Petunjuk**

- Jawab pada lembar jawaban terpisah. Tulis versi soal ({v}) dan nomor soal pada lembar jawaban.
- Nomor di sebelah kiri kode adalah nomor baris. Gunakan nomor itu untuk menunjuk bagian kode.
- Seluruh kode pada kedua soal dapat dikompilasi dan dijalankan.
- Anjuran waktu: Soal 1 sekitar 30 menit, Soal 2 sekitar 60 menit.

## Soal 1 (40 poin): {S1_TITLE[v]}

Perhatikan kode berikut.

<!--CODE:{d}/{p['file']}.java-->

{sheet_soal1_questions(p)}
{SOLID_BOX}
```{{=latex}}
\\newpage
```

## Soal 2 (60 poin): {S2_TITLE[v]}

{S2_INTRO[v]} Kode ini dapat dikompilasi dan dijalankan, tetapi sengaja dirancang buruk: **kelima prinsip SOLID dilanggar, masing-masing satu kali.**

<!--CODE:{d}/{S2_FILE[v]}.java-->

Untuk **setiap** prinsip SOLID pada ringkasan di halaman 2:

1. Tuliskan prinsip yang dilanggar dan nomor baris yang melanggarnya. (4 poin)
2. Jelaskan mengapa kode itu melanggar prinsip tersebut. (4 poin)
3. Jelaskan masalah nyata yang muncul ketika sistem berkembang, misalnya saat ada jenis baru, saat teknologi diganti, atau saat kode diuji. (4 poin)

Setiap prinsip bernilai 12 poin.
"""


# ---------------------------------------------------------------- key, Soal 1
def desc_s1(v, p):
    """Short description of the code for graders (no listing)."""
    texts = {
        "B": f"kelas abstrak `Payment` (punya `payer`, method abstrak `pay()` yang `throws InvalidAmountException`, dan `describe()`), interface `Refundable` (satu method `refundDays()`), `CardPayment` (`Refundable`, melempar exception bila jumlah 0 atau kurang), dan `CashPayment` (bukan `Refundable`, meng-override `describe()`). `main` mengisi daftar dengan kartu Rina (150000), kartu Dodi (jumlah 0), dan tunai Sita (20000), lalu memproses daftar itu dalam looping.",
        "C": f"kelas abstrak `Booking` (punya `guest`, method abstrak `confirm()` yang `throws InvalidNightsException`, dan `describe()`), interface `Cancellable` (satu method `freeCancelDays()`), `HotelBooking` (`Cancellable`, melempar exception bila jumlah malam 0 atau kurang, meng-override `describe()`), dan `FlightBooking` (bukan `Cancellable`). `main` mengisi daftar dengan hotel Citra (0 malam), penerbangan Budi, dan hotel Ayu (3 malam), lalu memproses daftar itu dalam looping.",
        "D": f"kelas abstrak `Delivery` (punya `customer`, method abstrak `dispatch()` yang `throws MissingAddressException`, dan `describe()`), interface `Trackable` (satu method `code()`), `CourierDelivery` (`Trackable`, melempar exception bila alamat kosong; kodenya `TRK-` diikuti panjang nama pelanggan), dan `PickupDelivery` (bukan `Trackable`, meng-override `describe()`). `main` mengisi daftar dengan ambil sendiri Gita, kurir Eko (alamat `Jl. Mawar 5`), dan kurir Fani (alamat kosong), lalu memproses daftar itu dalam looping.",
    }
    return texts[v]


def b_answers(v, p):
    """Part (b) data per version."""
    base, iface, c1, c2 = p["base"], p["iface"], p["c1"], p["c2"]
    attr = p["attr"]
    return dict(
        inti=f"`{base}` adalah induk bagi satu keluarga kelas ({p['family']}) yang berbagi atribut `{attr}` dan method `describe()` yang sudah berisi kode, dan tiap subclass wajib mengisi method abstraknya. Objek `{base}` umum tidak masuk akal. `{iface}` adalah kemampuan tambahan yang tidak dimiliki semua kelas (hanya `{c1}`, `{c2}` tidak), dan interface cocok untuk kemampuan yang bisa dimiliki kelas apa pun.",
        abs_ok=f"satu keluarga atau \"jenis dari\"; berbagi atribut atau method berisi kode; memaksa subclass mengisi `{p['op']}`; objek `{base}` umum tidak boleh dibuat",
        if_ok=f"kemampuan tambahan; tidak semua kelas {p['cap']} (`{c2}` tidak); bisa dimiliki kelas yang tidak berkerabat; seperti kontrak atau janji",
        penuh=f"\"{base} dibuat abstract class karena {c1} dan {c2} satu keluarga dan sama-sama punya {attr} dan describe(), dan semua wajib mengisi {p['op']}. {iface} dibuat interface karena itu kemampuan tambahan yang hanya dimiliki {c1}, {c2} tidak. Selain itu satu kelas hanya boleh extends satu kelas tetapi boleh implements banyak interface.\" (3 + 3 + 1)",
        sebagian=f"\"{base} abstract class karena induk dari {c1} dan {c2}. {iface} interface karena kemampuan tambahan.\" (2 + 2 + 0)",
        rendah=f"\"Karena interface hanya berisi method tanpa isi.\" (0 + 1 + 0)",
    )


def key_soal1(v, p):
    rows = [dict(text=t, pts=pt, acc=ac, alm=al) for (t, pt, ac, al) in LINES[v]]
    base, iface, c1, c2, op, loop = p["base"], p["iface"], p["c1"], p["c2"], p["op"], p["v"]
    exc = p["exc"]
    opn = op.replace("()", "")
    bb = b_answers(v, p)
    expected = [r["text"] for r in rows]
    s_seb = A_SAMPLES[v]["sebagian"]
    s_ren = A_SAMPLES[v]["rendah"]
    sc_seb = score_a(s_seb, rows)
    sc_ren = score_a(s_ren, rows)
    assert sum(r["pts"] for r in rows) == 12
    out_block = "\n".join(expected)
    row_lines = "\n".join(
        f"| `{r['text']}` | {r['pts']} | {r['acc']} | {r['alm']} |" for r in rows
    )
    errors = "\n".join(f"- {e}" for e in A_ERRORS[v])
    seb_txt = " / ".join(f"`{x}`" for x in s_seb)
    ren_txt = " / ".join(f"`{x}`" for x in s_ren)
    parts_seb = " + ".join(str(next((r["pts"] for r in rows if r["text"] == l), 0)) for l in s_seb)
    # sample scores for (b)-(e) are fixed by the rubric (same as version A)
    return f"""## Soal 1: {S1_TITLE[v]} (40 poin)

Gambaran kode pada lembar soal: {desc_s1(v, p)}

### (a) Output program (12 poin)

**Pertanyaan:** Tuliskan persis output program saat `Main` dijalankan, baris demi baris.

**Jawaban inti:**

```text
{out_block}
```

| Baris | Poin | Juga diterima | Bila hampir benar |
|------------------|-----|------------------------|------------------------|
{row_lines}

Aturan tambahan:

- Baris tambahan yang tidak ada pada output: kurangi 2 poin, satu kali saja. Nilai tidak boleh di bawah 0.
- Urutan baris tertukar: kurangi 2 poin, satu kali saja.
- Baris dinilai menurut isinya, bukan menurut posisinya.

**Tidak diterima (salah umum):**

{errors}

**Contoh jawaban:**

- **Penuh (12):** kelima baris persis seperti jawaban inti.
- **Sebagian ({sc_seb}):** {seb_txt}. Baris terakhir tidak ditulis. Nilai {parts_seb} = {sc_seb}.
- **Rendah ({sc_ren}):** {ren_txt}. Baris yang cocok dengan jawaban inti dihitung, baris yang tidak cocok bernilai 0, dan ada baris tambahan (minus 2).

### (b) Abstract class dan interface (7 poin)

**Pertanyaan:** Jelaskan mengapa `{base}` dirancang sebagai abstract class, sedangkan `{iface}` sebagai interface.

**Jawaban inti:** {bb['inti']}

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Alasan abstract class. Dua alasan benar: 3. Satu alasan: 2. Hanya "karena ada method abstract": 1. | 3 | {bb['abs_ok']} |
| Alasan interface. Dua alasan benar: 3. Satu alasan: 2. Hanya "interface isinya method tanpa isi": 1. | 3 | {bb['if_ok']} |
| Satu kelas hanya boleh `extends` satu superclass tetapi boleh `implements` banyak interface. | 1 | atau: abstract class boleh punya atribut dan method berisi, interface tidak |

**Tidak diterima:** "abstract class lebih cepat atau lebih aman", "interface karena tidak punya method" (padahal `{iface}` punya `{p['imeth']}`), "karena diperintahkan soal".

**Contoh jawaban:**

- **Penuh (7):** {bb['penuh']}
- **Sebagian (4):** {bb['sebagian']}
- **Rendah (1):** {bb['rendah']}

### (c) Polimorfisme dan `instanceof` (7 poin)

**Pertanyaan:** Pemanggilan `{loop}.{op}` dilakukan pada variabel bertipe `{base}`, tetapi hasilnya berbeda untuk tiap objek. Sebutkan nama konsep ini dan jelaskan cara kerjanya. Lalu jelaskan mengapa program memeriksa `{loop} instanceof {iface}`, bukan `{loop} instanceof {c1}`.

**Jawaban inti:** konsepnya polimorfisme. Versi `{opn}()` yang dijalankan ditentukan oleh objek sebenarnya yang dipegang variabel, bukan oleh tipe variabelnya, dan dipilih saat program berjalan. `instanceof {iface}` memeriksa kemampuan, bukan nama kelas, sehingga kelas lain yang juga `{iface}` ikut diproses tanpa mengubah looping.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Nama konsep | 1 | polimorfisme, polymorphism, dynamic binding, dynamic dispatch |
| Cara kerja. Objek sebenarnya yang menentukan dan dipilih saat program berjalan: 3. Hanya salah satunya: 2. Hanya "otomatis memilih yang cocok": 1. | 3 | "tergantung objeknya, bukan tipe variabelnya", "saat runtime", "versi milik objek yang menerima" |
| Alasan `instanceof {iface}`. Memeriksa kemampuan atau interface, dan kelas baru yang `{iface}` ikut tanpa mengubah looping: 3. Hanya salah satunya: 2. Hanya "karena {c2} bukan {iface}": 1. | 3 | "yang diperiksa kemampuannya, bukan kelasnya", "kalau ada kelas baru yang `{iface}`, tidak perlu diubah" |

**Tidak diterima:** nama konsep "overloading" atau "inheritance saja" (0 untuk butir nama). Bila nama konsepnya hanya "overriding", butir nama 0, tetapi butir cara kerja tetap dinilai. Alasan "supaya lebih cepat" untuk `instanceof`: 0.

**Contoh jawaban:**

- **Penuh (7):** "Konsepnya polimorfisme. {opn}() yang dijalankan mengikuti objek aslinya ({c1} atau {c2}) walau variabelnya {base}, dan dipilih saat program berjalan. Yang diperiksa {iface} karena itu kemampuan, jadi kalau ada kelas lain yang {iface} otomatis ikut tanpa mengubah looping." (1 + 3 + 3)
- **Sebagian (4):** "Polimorfisme, karena {opn}() berbeda tiap objek. Dipakai {iface} karena {c2} bukan {iface}." (1 + 2 + 1)
- **Rendah (1):** "Itu overriding, jadi hasilnya beda." (0 + 1 + 0)

### (d) Exception (7 poin)

**Pertanyaan:** Seorang mahasiswa menghapus blok `try`/`catch` pada `main`, sehingga di dalam looping hanya tersisa `System.out.println({loop}.{op});`. Apa yang terjadi saat program dikompilasi? Jelaskan alasannya, termasuk mengapa hal itu terjadi walau `{c2}.{opn}()` tidak memakai `throws`.

**Jawaban inti:** error kompilasi (`unreported exception {exc}; must be caught or declared to be thrown`). `{base}.{opn}()` dideklarasikan `throws {exc}`, dan exception yang `extends Exception` wajib ditangani dengan `try`/`catch` atau diteruskan dengan `throws`. Compiler memeriksa berdasarkan tipe variabel (`{base}`), bukan objek sebenarnya, jadi `{c2}` yang tanpa `throws` tidak membantu.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Hasil: error saat kompilasi (program tidak bisa dijalankan) | 2 | "compile error", "tidak bisa di-compile", "unreported exception" |
| Alasan: `{opn}()` pada `{base}` ber-`throws` exception yang wajib ditangani | 3 | "checked exception harus di-try/catch atau di-throws", "karena exception buatan sendiri extends Exception" |
| Poin halus: yang diperiksa tipe variabel `{base}`, bukan objeknya, sehingga `{c2}` tidak menolong | 2 | "karena {loop} bertipe {base}", "compiler tidak tahu isinya {c1} atau {c2}" |

**Tidak diterima:** `NullPointerException`, "program berjalan tetapi berhenti di elemen yang salah", "tidak terjadi apa-apa". Ini salah karena error muncul saat kompilasi, bukan saat program berjalan.

**Contoh jawaban:**

- **Penuh (7):** "Error saat compile, unreported exception. Karena {opn}() di {base} pakai throws {exc} jadi harus di-try/catch atau di-throws. Compiler melihat tipe variabel {loop} yaitu {base}, jadi walau {c2} tidak throws tetap error." (2 + 3 + 2)
- **Sebagian (5):** "Compile error karena exception harus ditangani." (2 + 3 + 0)
- **Rendah (0):** "Programnya jalan tetapi error di data yang salah." (0 + 0 + 0)

### (e) `Map` dan `null` (7 poin)

**Pertanyaan:** Jelaskan mengapa `byId` memakai `Map` dan bukan `ArrayList`. Lalu, apa yang terjadi bila baris `byId.get("{p['missing']}").describe()` dijalankan? Jelaskan penyebabnya dan cara mencegahnya.

**Jawaban inti:** `Map` mencari lewat kunci (`"{p['finalkey']}"`) langsung tanpa memeriksa elemen satu per satu, sedangkan `ArrayList` perlu looping. Pada `byId.get("{p['missing']}")` kuncinya tidak ada, sehingga `get(...)` mengembalikan `null`, lalu `describe()` dipanggil pada `null` dan melempar `NullPointerException`. Pencegahannya: periksa `null` sebelum dipakai atau pakai `containsKey("{p['missing']}")`.

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Alasan `Map`: pencarian langsung lewat kunci | 3 | "tidak perlu looping", "lebih cepat untuk data banyak", "kunci unik dan mudah dicari" |
| Hasil dan penyebab: `NullPointerException` karena `get("{p['missing']}")` mengembalikan `null` (kunci tidak ada) | 2 | "error NPE", "null pointer", "objeknya tidak ada" |
| Pencegahan: cek `!= null` atau `containsKey` sebelum dipakai | 2 | `if (byId.get("{p['missing']}") != null)`, `byId.containsKey("{p['missing']}")`. Menangkap `NullPointerException` dengan `try`/`catch`: 1 poin |

**Tidak diterima:** "tidak terjadi apa-apa", "mencetak teks kosong", "ArrayList lebih lambat karena memorinya besar".

**Contoh jawaban:**

- **Penuh (7):** "Map dipakai supaya bisa mencari langsung pakai kunci {p['finalkey']} tanpa looping. byId.get("{p['missing']}") hasilnya null karena tidak ada kunci {p['missing']}, lalu describe() dipanggil di null jadi NullPointerException. Dicegah dengan cek if (... != null) atau containsKey dulu." (3 + 2 + 2)
- **Sebagian (5):** "Map lebih cepat mencari. Hasilnya error NullPointerException karena tidak ada {p['missing']}." (3 + 2 + 0)
- **Rendah (2):** "Map dipakai karena bisa menyimpan dua data. {p['missing']} tidak ketemu jadi NullPointerException." (0 + 2 + 0)
"""


# ---------------------------------------------------------------- Soal 2 data
def s2_data(v):
    f = BASE / v.lower() / f"{S2_FILE[v]}.java"
    src = f.read_text(encoding="utf-8").split("\n")
    d = {}
    if v == "B":
        d["srp"] = rng(src, r"void closeDay")
        d["ocp"] = rng(src, r"double priceFor")
        d["lsp"] = rng(src, r"class Nurse")
        d["lsp_core"] = ln(src, r"UnsupportedOperationException")
        d["lsp_use"] = rng(src, r"void morningRound")
        d["isp"] = rng(src, r"interface ClinicTerminal")
        d["isp_stubs"] = (ln(src, r"public boolean scanInsuranceCard"), ln(src, r"public void takeXray"))
        d["dip"] = ln(src, r"new PostgresPatientStore")
        d["dip_cls"] = rng(src, r"class PostgresPatientStore")
    elif v == "C":
        d["srp"] = rng(src, r"void enroll")
        d["ocp"] = rng(src, r"double discountFor")
        d["lsp"] = rng(src, r"class SelfPacedCourse")
        d["lsp_core"] = ln(src, r"UnsupportedOperationException")
        d["lsp_use"] = rng(src, r"void printInstructors")
        d["isp"] = rng(src, r"interface LearningPlatform")
        d["isp_stubs"] = (ln(src, r"public void openChat"), ln(src, r"public String exportCertificate"))
        d["dip"] = ln(src, r"new SmtpMailer")
        d["dip_cls"] = rng(src, r"class SmtpMailer")
    else:
        d["srp"] = rng(src, r"void sell\(Ticket")
        d["ocp"] = rng(src, r"double priceFor")
        d["lsp"] = rng(src, r"class FreePass")
        d["lsp_core"] = ln(src, r"UnsupportedOperationException")
        d["lsp_use"] = (ln(src, r"gateway.charge\(t.price\(\)\)"),) * 2
        d["isp"] = rng(src, r"interface TicketMachine")
        d["isp_stubs"] = (ln(src, r"public void refundTicket"), ln(src, r"public boolean scanBarcode"))
        d["dip"] = ln(src, r"new PaypalGateway")
        d["dip_cls"] = rng(src, r"class PaypalGateway")
    return d


def key_soal2(v):
    n = s2_data(v)
    isp_a, isp_b = n["isp_stubs"]
    srp_r, ocp_r, lsp_r, isp_r = span(*n["srp"]), span(*n["ocp"]), span(*n["lsp"]), span(*n["isp"])
    use_r = span(*n["lsp_use"])
    dipc = span(*n["dip_cls"])
    stub_r = f"{isp_a}" if isp_a == isp_b else f"{isp_a} sampai {isp_b}"

    if v == "B":
        D = dict(
            title="Sistem Klinik",
            srp_pen=f"method `closeDay()` pada `ReportService`: menghitung total tagihan, mengarsipkan, dan mengirim email ke pemilik",
            ocp_pen=f"method `priceFor()` dengan `if`/`else if` per spesialisasi dokter",
            lsp_pen=f"`Nurse.prescribe()` melempar `UnsupportedOperationException`",
            isp_pen=f"interface `ClinicTerminal` empat method, `FrontDesk` mengisi `scanInsuranceCard()` dengan `return false` dan `takeXray()` dengan badan kosong",
            dip_pen=f"`new PostgresPatientStore()` di dalam `RegistrationService`",
            srp_inti="`closeDay()` menangani tiga hal sekaligus: menghitung total tagihan, mengarsipkan, dan mengirim email ke pemilik. Ketiganya adalah tiga alasan untuk berubah, padahal satu kelas sebaiknya hanya punya satu.",
            srp_alasan="Menyebut tiga tugas (hitung total, arsip, email) dan bahwa itu lebih dari satu tanggung jawab: 4. Dua tugas: 3. Hanya \"terlalu banyak tugas\": 2. Hanya \"method terlalu panjang\": 1.",
            srp_alt="\"satu method mengerjakan tiga hal\", \"tiga alasan untuk berubah\", \"ReportService mengurus total, arsip, dan email\"",
            srp_dampak="mengubah isi email atau cara mengarsipkan berisiko merusak perhitungan total; sulit diuji karena semuanya tercampur; rawan bentrok antar anggota tim karena satu berkas; sulit dipakai ulang",
            srp_contoh=f"SRP, baris {srp_r} (closeDay). Method ini menghitung total, mengarsipkan, dan mengirim email sekaligus, jadi punya tiga alasan untuk berubah. Kalau isi email diubah, kode hitung total bisa ikut rusak, dan sulit diuji karena semuanya tercampur.",
            ocp_inti="`priceFor()` memakai `if`/`else if` untuk tiap spesialisasi. Menambah spesialisasi baru, misalnya mata, berarti mengubah method yang sama, bukan menambah kelas baru.",
            ocp_alasan="Cabang `if` per spesialisasi, dan spesialisasi baru memaksa mengubah kode lama: 4. Hanya salah satunya: 3. Hanya \"if else panjang\": 2.",
            ocp_alt="\"tidak terbuka untuk perluasan\", \"tiap ada spesialisasi baru harus edit priceFor\", \"kode lama diubah tiap ada fitur baru\"",
            ocp_dampak="kode lama yang sudah teruji berisiko rusak; method makin panjang dan sulit dibaca; salah ketik pada string seperti `\"GENERAL\"` tidak ditolak compiler; spesialisasi yang tidak dikenal diam-diam berbiaya 0",
            ocp_contoh=f"OCP, baris {ocp_r} (priceFor). Tiap spesialisasi punya if sendiri, jadi menambah spesialisasi mata berarti mengedit method ini, padahal seharusnya cukup tambah kelas baru. Kode lama bisa ikut rusak, dan spesialisasi yang salah ketik diam-diam berbiaya 0.",
            lsp_inti="`Nurse` mengaku sebagai `Staff` yang bisa `prescribe()`, tetapi melempar `UnsupportedOperationException`. Ia menolak janji superclass-nya, sehingga tidak bisa menggantikan `Staff`.",
            lsp_alasan="`Nurse` seharusnya bisa menggantikan `Staff` tetapi melempar exception pada `prescribe()`: 4. Hanya \"perawat tidak boleh meresepkan obat\": 2.",
            lsp_alt="\"perawat dipaksa punya prescribe padahal tidak boleh\", \"subclass tidak memenuhi kontrak superclass\", \"tidak bisa menggantikan Staff\"",
            lsp_dampak=f"ronde pagi (`morningRound()`) gagal saat berjalan begitu ada `Nurse` di daftar; compiler tidak menolaknya; sumber masalah sulit dilacak; pemanggil terpaksa memeriksa jenis staf satu per satu",
            lsp_baris=f"baris {lsp_r}, atau `Nurse`, atau `prescribe()` pada `Nurse`. Bila hanya menyebut tempat kegagalannya (`morningRound()` baris {use_r}) tetapi menjelaskan `Nurse`: baris 2 poin",
            lsp_contoh=f"LSP, baris {lsp_r} (Nurse). Nurse extends Staff tetapi prescribe()-nya melempar exception, jadi tidak bisa menggantikan Staff. Saat ada Nurse di daftar, morningRound() akan error ketika program berjalan, dan compiler tidak memberi peringatan.",
            isp_inti="`ClinicTerminal` memuat empat kemampuan sekaligus. `FrontDesk` dipaksa menulis `scanInsuranceCard()` dan `takeXray()` yang tidak masuk akal baginya, lalu diisi `return false` dan badan kosong.",
            isp_alasan="Interface terlalu gemuk, dan `FrontDesk` dipaksa mengisi method yang tidak relevan: 4. Hanya salah satunya: 3. Hanya \"banyak method\": 2.",
            isp_alt="\"interface tidak kecil dan fokus\", \"meja pendaftaran tidak bisa rontgen tetapi dipaksa menulis takeXray\"",
            isp_dampak="pemanggil mengira method berfungsi padahal `scanInsuranceCard()` selalu `false` (pasien berasuransi dianggap tidak punya kartu) atau `takeXray()` tidak melakukan apa-apa tanpa kabar; tiap perubahan interface memaksa semua kelas pengimplementasi ikut berubah; sulit tahu kemampuan sebenarnya kelas",
            isp_contoh=f"ISP, baris {isp_r} dan {stub_r}. ClinicTerminal punya empat method, jadi FrontDesk dipaksa menulis scanInsuranceCard dan takeXray yang tidak dipakai, lalu diisi false dan kosong. Pemanggil mengira method itu berfungsi, padahal pasien berasuransi selalu dianggap tidak punya kartu dan rontgen tidak pernah terjadi.",
            isp_note="`return false` dan badan kosong pada `FrontDesk` adalah gejala ISP, sedangkan `throw` pada `Nurse` adalah gejala LSP.",
            dip_inti="`RegistrationService` (kelas yang mengatur alur) membuat sendiri `PostgresPatientStore` yang konkret lewat `new`, bukan bergantung pada interface.",
            dip_alasan="`RegistrationService` membuat objek konkret Postgres sendiri dan bergantung langsung padanya, bukan pada interface: 4. Hanya \"bergantung pada Postgres\" tanpa menyebut `new` atau interface: 3. Hanya \"ada new\": 2.",
            dip_alt="\"terikat langsung ke implementasi\", \"tidak bergantung pada abstraksi\", \"tight coupling\", \"ketergantungan erat dengan Postgres\"",
            dip_dampak="mengganti database mengharuskan mengubah `RegistrationService`; tidak bisa diuji dengan penyimpanan tiruan (harus memakai database sungguhan); sulit dipakai ulang di lingkungan lain",
            dip_notacc="\"karena `new` itu buruk\" tanpa menyebut bahwa kelasnya terikat ke implementasi.",
            dip_penuh=f"DIP, baris {n['dip']}. RegistrationService membuat sendiri PostgresPatientStore dengan new, jadi bergantung langsung ke kelas Postgres, bukan ke interface. Kalau database diganti, RegistrationService harus diubah, dan saat testing harus pakai database Postgres asli karena tidak bisa diganti tiruan.",
            dip_seb=f"DIP baris {n['dip']}. RegistrationService pakai new PostgresPatientStore. Salahnya karena tergantung ke Postgres. Susah diganti.",
            dip_ren=f"SRP, baris {n['dip']}. RegistrationService punya banyak objek. Jadi kodenya rumit.",
            border=[
                ("`new PostgresPatientStore()` disebut SRP", "Salah label. Poin baris 3, poin prinsip 0, alasan dan dampak paling banyak 4."),
                ("`closeDay()` disebut OCP atau DIP", "Salah label, perlakuan sama."),
                ("`morningRound()` dipakai untuk slot LSP tanpa menyebut `Nurse`", "Poin parsial pada alasan dan dampak sesuai tabel salah label. Poin identifikasi baris LSP 2 (menyebut tempat kegagalan)."),
            ],
        )
    elif v == "C":
        D = dict(
            title="Platform Kursus Daring",
            srp_pen="method `enroll()` pada `EnrollmentService`: mencatat pendaftaran, mencetak invoice, dan mengirim email selamat datang",
            ocp_pen="method `discountFor()` dengan `if`/`else if` per jenis anggota",
            lsp_pen="`SelfPacedCourse.getInstructor()` melempar `UnsupportedOperationException`",
            isp_pen="interface `LearningPlatform` empat method, `BasicPlatform` mengisi `openChat()` dengan badan kosong dan `exportCertificate()` dengan `return null`",
            dip_pen="`new SmtpMailer()` di dalam `EnrollmentService`",
            srp_inti="`enroll()` menangani tiga hal sekaligus: mencatat pendaftaran siswa, mencetak invoice, dan mengirim email selamat datang. Ketiganya adalah tiga alasan untuk berubah, padahal satu kelas sebaiknya hanya punya satu.",
            srp_alasan="Menyebut tiga tugas (catat pendaftaran, invoice, email) dan bahwa itu lebih dari satu tanggung jawab: 4. Dua tugas: 3. Hanya \"terlalu banyak tugas\": 2. Hanya \"method terlalu panjang\": 1.",
            srp_alt="\"satu method mengerjakan tiga hal\", \"tiga alasan untuk berubah\", \"EnrollmentService mengurus pendaftaran, invoice, dan email\"",
            srp_dampak="mengubah format invoice atau isi email berisiko merusak pencatatan pendaftaran; sulit diuji karena semuanya tercampur; rawan bentrok antar anggota tim karena satu berkas; sulit dipakai ulang",
            srp_contoh=f"SRP, baris {srp_r} (enroll). Method ini mencatat pendaftaran, mencetak invoice, dan mengirim email sekaligus, jadi punya tiga alasan untuk berubah. Kalau format invoice diubah, pencatatan pendaftaran bisa ikut rusak, dan sulit diuji karena semuanya tercampur.",
            ocp_inti="`discountFor()` memakai `if`/`else if` untuk tiap jenis anggota. Menambah jenis baru, misalnya staf, berarti mengubah method yang sama, bukan menambah kelas baru.",
            ocp_alasan="Cabang `if` per jenis anggota, dan jenis baru memaksa mengubah kode lama: 4. Hanya salah satunya: 3. Hanya \"if else panjang\": 2.",
            ocp_alt="\"tidak terbuka untuk perluasan\", \"tiap ada jenis anggota baru harus edit discountFor\", \"kode lama diubah tiap ada fitur baru\"",
            ocp_dampak="kode lama yang sudah teruji berisiko rusak; method makin panjang dan sulit dibaca; salah ketik pada string seperti `\"STUDENT\"` tidak ditolak compiler; jenis anggota yang tidak dikenal diam-diam tidak mendapat diskon",
            ocp_contoh=f"OCP, baris {ocp_r} (discountFor). Tiap jenis anggota punya if sendiri, jadi menambah jenis staf berarti mengedit method ini, padahal seharusnya cukup tambah kelas baru. Kode lama bisa ikut rusak, dan jenis yang salah ketik diam-diam tidak mendapat diskon.",
            lsp_inti="`SelfPacedCourse` mengaku sebagai `Course` yang punya `getInstructor()`, tetapi melempar `UnsupportedOperationException`. Ia menolak janji superclass-nya, sehingga tidak bisa menggantikan `Course`.",
            lsp_alasan="`SelfPacedCourse` seharusnya bisa menggantikan `Course` tetapi melempar exception pada `getInstructor()`: 4. Hanya \"kursus mandiri tidak punya pengajar\": 2.",
            lsp_alt="\"kursus mandiri dipaksa punya pengajar padahal tidak\", \"subclass tidak memenuhi kontrak superclass\", \"tidak bisa menggantikan Course\"",
            lsp_dampak="`printInstructors()` gagal saat berjalan begitu ada `SelfPacedCourse` di katalog; compiler tidak menolaknya; sumber masalah sulit dilacak; pemanggil terpaksa memeriksa jenis kursus satu per satu",
            lsp_baris=f"baris {lsp_r}, atau `SelfPacedCourse`, atau `getInstructor()` pada `SelfPacedCourse`. Bila hanya menyebut tempat kegagalannya (`printInstructors()` baris {use_r}) tetapi menjelaskan `SelfPacedCourse`: baris 2 poin",
            lsp_contoh=f"LSP, baris {lsp_r} (SelfPacedCourse). SelfPacedCourse extends Course tetapi getInstructor()-nya melempar exception, jadi tidak bisa menggantikan Course. Saat ada kursus mandiri di katalog, printInstructors() akan error ketika program berjalan, dan compiler tidak memberi peringatan.",
            isp_inti="`LearningPlatform` memuat empat kemampuan sekaligus. `BasicPlatform` dipaksa menulis `openChat()` dan `exportCertificate()` yang tidak masuk akal baginya, lalu diisi badan kosong dan `return null`.",
            isp_alasan="Interface terlalu gemuk, dan `BasicPlatform` dipaksa mengisi method yang tidak relevan: 4. Hanya salah satunya: 3. Hanya \"banyak method\": 2.",
            isp_alt="\"interface tidak kecil dan fokus\", \"platform dasar tidak punya chat atau sertifikat tetapi dipaksa menulisnya\"",
            isp_dampak="pemanggil mengira method berfungsi padahal `exportCertificate()` mengembalikan `null` (bisa memicu `NullPointerException`) atau `openChat()` tidak melakukan apa-apa tanpa kabar; tiap perubahan interface memaksa semua kelas pengimplementasi ikut berubah; sulit tahu kemampuan sebenarnya kelas",
            isp_contoh=f"ISP, baris {isp_r} dan {stub_r}. LearningPlatform punya empat method, jadi BasicPlatform dipaksa menulis openChat dan exportCertificate yang tidak dipakai, lalu diisi kosong dan null. Pemanggil mengira method itu berfungsi, padahal sertifikatnya null (bisa NullPointerException) dan chat tidak pernah terbuka.",
            isp_note="`return null` dan badan kosong pada `BasicPlatform` adalah gejala ISP, sedangkan `throw` pada `SelfPacedCourse` adalah gejala LSP.",
            dip_inti="`EnrollmentService` (kelas yang mengatur alur) membuat sendiri `SmtpMailer` yang konkret lewat `new`, bukan bergantung pada interface.",
            dip_alasan="`EnrollmentService` membuat objek konkret SMTP sendiri dan bergantung langsung padanya, bukan pada interface: 4. Hanya \"bergantung pada SMTP\" tanpa menyebut `new` atau interface: 3. Hanya \"ada new\": 2.",
            dip_alt="\"terikat langsung ke implementasi\", \"tidak bergantung pada abstraksi\", \"tight coupling\", \"ketergantungan erat dengan SMTP\"",
            dip_dampak="mengganti layanan email mengharuskan mengubah `EnrollmentService`; tidak bisa diuji dengan pengirim tiruan (harus memakai server email sungguhan); sulit dipakai ulang di lingkungan lain",
            dip_notacc="\"karena `new` itu buruk\" tanpa menyebut bahwa kelasnya terikat ke implementasi.",
            dip_penuh=f"DIP, baris {n['dip']}. EnrollmentService membuat sendiri SmtpMailer dengan new, jadi bergantung langsung ke kelas SMTP, bukan ke interface. Kalau layanan email diganti, EnrollmentService harus diubah, dan saat testing harus pakai server email asli karena tidak bisa diganti tiruan.",
            dip_seb=f"DIP baris {n['dip']}. EnrollmentService pakai new SmtpMailer. Salahnya karena tergantung ke SMTP. Susah diganti.",
            dip_ren=f"SRP, baris {n['dip']}. EnrollmentService punya banyak objek. Jadi kodenya rumit.",
            border=[
                ("`new SmtpMailer()` disebut SRP", "Salah label. Poin baris 3, poin prinsip 0, alasan dan dampak paling banyak 4. Slot SRP kelas yang sama ada di `enroll()`, jangan campur."),
                ("`enroll()` disebut DIP karena memanggil `mailer.send(...)`", "Salah label. Poin baris 3 bila menyebut `enroll()`, poin prinsip 0, alasan dan dampak paling banyak 4."),
                ("`printInstructors()` dipakai untuk slot LSP tanpa menyebut `SelfPacedCourse`", "Poin parsial pada alasan dan dampak sesuai tabel salah label. Poin identifikasi baris LSP 2 (menyebut tempat kegagalan)."),
            ],
        )
    else:
        D = dict(
            title="Sistem Tiket Konser",
            srp_pen="method `sell()` pada `BoxOffice`: menyimpan tiket, menagih pembayaran, dan mencetak tiket",
            ocp_pen="method `priceFor()` dengan `if`/`else if` per kategori tiket",
            lsp_pen="`FreePass.price()` melempar `UnsupportedOperationException`",
            isp_pen="interface `TicketMachine` empat method, `KioskMachine` mengisi `refundTicket()` dengan badan kosong, `printSeatMap()` dengan `return null`, dan `scanBarcode()` dengan `return true`",
            dip_pen="`new PaypalGateway()` di dalam `BoxOffice`",
            srp_inti="`sell()` menangani tiga hal sekaligus: menyimpan tiket ke daftar, menagih pembayaran lewat gateway, dan mencetak tiket. Ketiganya adalah tiga alasan untuk berubah, padahal satu kelas sebaiknya hanya punya satu.",
            srp_alasan="Menyebut tiga tugas (simpan tiket, tagih pembayaran, cetak tiket) dan bahwa itu lebih dari satu tanggung jawab: 4. Dua tugas: 3. Hanya \"terlalu banyak tugas\": 2. Hanya \"method terlalu panjang\": 1.",
            srp_alt="\"satu method mengerjakan tiga hal\", \"tiga alasan untuk berubah\", \"BoxOffice mengurus penyimpanan, pembayaran, dan pencetakan\"",
            srp_dampak="mengubah format cetak tiket atau cara menagih berisiko merusak penyimpanan tiket; sulit diuji karena semuanya tercampur; rawan bentrok antar anggota tim karena satu berkas; sulit dipakai ulang",
            srp_contoh=f"SRP, baris {srp_r} (sell). Method ini menyimpan tiket, menagih pembayaran, dan mencetak tiket sekaligus, jadi punya tiga alasan untuk berubah. Kalau format cetak diubah, penyimpanan tiket bisa ikut rusak, dan sulit diuji karena semuanya tercampur.",
            ocp_inti="`priceFor()` memakai `if`/`else if` untuk tiap kategori tiket. Menambah kategori baru, misalnya Gold, berarti mengubah method yang sama, bukan menambah kelas baru.",
            ocp_alasan="Cabang `if` per kategori, dan kategori baru memaksa mengubah kode lama: 4. Hanya salah satunya: 3. Hanya \"if else panjang\": 2.",
            ocp_alt="\"tidak terbuka untuk perluasan\", \"tiap ada kategori baru harus edit priceFor\", \"kode lama diubah tiap ada fitur baru\"",
            ocp_dampak="kode lama yang sudah teruji berisiko rusak; method makin panjang dan sulit dibaca; salah ketik pada string seperti `\"VIP\"` tidak ditolak compiler; kategori yang tidak dikenal diam-diam berharga 0",
            ocp_contoh=f"OCP, baris {ocp_r} (priceFor). Tiap kategori punya if sendiri, jadi menambah kategori Gold berarti mengedit method ini, padahal seharusnya cukup tambah kelas baru. Kode lama bisa ikut rusak, dan kategori yang salah ketik diam-diam berharga 0.",
            lsp_inti="`FreePass` mengaku sebagai `Ticket` yang punya `price()`, tetapi melempar `UnsupportedOperationException`. Ia menolak janji superclass-nya, sehingga tidak bisa menggantikan `Ticket`.",
            lsp_alasan="`FreePass` seharusnya bisa menggantikan `Ticket` tetapi melempar exception pada `price()`: 4. Hanya \"tiket gratis tidak punya harga\": 2.",
            lsp_alt="\"tiket gratis dipaksa punya harga padahal tidak\", \"subclass tidak memenuhi kontrak superclass\", \"tidak bisa menggantikan Ticket\"",
            lsp_dampak="`sell()` gagal saat berjalan begitu yang dijual adalah `FreePass`; compiler tidak menolaknya; sumber masalah sulit dilacak; pemanggil terpaksa memeriksa jenis tiket satu per satu",
            lsp_baris=f"baris {lsp_r}, atau `FreePass`, atau `price()` pada `FreePass`. Bila hanya menyebut tempat kegagalannya (`sell()`, baris {use_r}) tetapi menjelaskan `FreePass`: baris 2 poin",
            lsp_contoh=f"LSP, baris {lsp_r} (FreePass). FreePass extends Ticket tetapi price()-nya melempar exception, jadi tidak bisa menggantikan Ticket. Saat yang dijual FreePass, sell() akan error ketika program berjalan, dan compiler tidak memberi peringatan.",
            isp_inti="`TicketMachine` memuat empat kemampuan sekaligus. `KioskMachine` dipaksa menulis `refundTicket()`, `printSeatMap()`, dan `scanBarcode()` yang tidak masuk akal baginya, lalu diisi badan kosong, `return null`, dan `return true`.",
            isp_alasan="Interface terlalu gemuk, dan `KioskMachine` dipaksa mengisi method yang tidak relevan: 4. Hanya salah satunya: 3. Hanya \"banyak method\": 2.",
            isp_alt="\"interface tidak kecil dan fokus\", \"kios hanya menjual tiket tetapi dipaksa menulis refund dan scan\"",
            isp_dampak="pemanggil mengira method berfungsi padahal `printSeatMap()` mengembalikan `null` (bisa memicu `NullPointerException`), `refundTicket()` tidak melakukan apa-apa tanpa kabar, dan `scanBarcode()` selalu menerima kode apa pun; tiap perubahan interface memaksa semua kelas pengimplementasi ikut berubah; sulit tahu kemampuan sebenarnya kelas",
            isp_contoh=f"ISP, baris {isp_r} dan {stub_r}. TicketMachine punya empat method, jadi KioskMachine dipaksa menulis refundTicket, printSeatMap, dan scanBarcode yang tidak dipakai, lalu diisi kosong, null, dan true. Pemanggil mengira method itu berfungsi, padahal refund tidak pernah terjadi dan scanBarcode selalu menerima kode apa pun.",
            isp_note="`return true`, `return null`, dan badan kosong pada `KioskMachine` adalah gejala ISP, sedangkan `throw` pada `FreePass` adalah gejala LSP.",
            dip_inti="`BoxOffice` (kelas yang mengatur alur) membuat sendiri `PaypalGateway` yang konkret lewat `new`, bukan bergantung pada interface.",
            dip_alasan="`BoxOffice` membuat objek konkret PayPal sendiri dan bergantung langsung padanya, bukan pada interface: 4. Hanya \"bergantung pada PayPal\" tanpa menyebut `new` atau interface: 3. Hanya \"ada new\": 2.",
            dip_alt="\"terikat langsung ke implementasi\", \"tidak bergantung pada abstraksi\", \"tight coupling\", \"ketergantungan erat dengan PayPal\"",
            dip_dampak="mengganti penyedia pembayaran mengharuskan mengubah `BoxOffice`; tidak bisa diuji dengan gateway tiruan (harus memakai layanan pembayaran sungguhan); sulit dipakai ulang di lingkungan lain",
            dip_notacc="\"karena `new` itu buruk\" tanpa menyebut bahwa kelasnya terikat ke implementasi.",
            dip_penuh=f"DIP, baris {n['dip']}. BoxOffice membuat sendiri PaypalGateway dengan new, jadi bergantung langsung ke kelas PayPal, bukan ke interface. Kalau penyedia pembayaran diganti, BoxOffice harus diubah, dan saat testing harus pakai layanan PayPal asli karena tidak bisa diganti tiruan.",
            dip_seb=f"DIP baris {n['dip']}. BoxOffice pakai new PaypalGateway. Salahnya karena tergantung ke PayPal. Susah diganti.",
            dip_ren=f"SRP, baris {n['dip']}. BoxOffice punya banyak objek. Jadi kodenya rumit.",
            border=[
                ("`new PaypalGateway()` disebut SRP", "Salah label. Poin baris 3, poin prinsip 0, alasan dan dampak paling banyak 4. Slot SRP kelas yang sama ada di `sell()`, jangan campur."),
                ("`sell()` disebut LSP atau DIP", "Salah label. Poin baris 3 bila menyebut `sell()`, poin prinsip 0, alasan dan dampak paling banyak 4. Perhatikan: `sell()` memang memanggil `t.price()` dan `gateway.charge(...)`, jadi alasan yang menyebut kegagalan `FreePass` di `sell()` untuk slot LSP tetap diterima."),
                ("`priceFor()` disebut SRP", "Salah label, perlakuan sama."),
            ],
        )

    def principle(title, key, line_cell, extra_note=""):
        return f"""### {title} (12 poin)

**Jawaban inti:** {D[key + '_inti']}

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | {line_cell} |
| **Alasan melanggar.** {D[key + '_alasan']} | 4 | {D[key + '_alt']} |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | {D[key + '_dampak']} |

{extra_note}**Contoh jawaban penuh (12):** "{D[key + '_contoh']}"
"""

    notacc = {
        "srp": "**Tidak diterima sebagai dampak:** \"kodenya jadi panjang\" saja, \"bikin pusing\", \"program jadi lambat\".",
        "ocp": "**Tidak diterima sebagai alasan:** \"karena memakai String\", tanpa menyebut bahwa jenis baru mengubah kode lama.",
        "lsp": "**Tidak diterima sebagai alasan:** \"karena subclass tidak punya nama kelas yang sama\", \"karena exception itu buruk\".",
        "isp": "**Tidak diterima sebagai alasan:** \"karena method-nya kosong\" tanpa menyebut bahwa kelas dipaksa mengimplementasikan method yang tidak relevan.",
    }
    srp_cell = f"baris {srp_r}, atau nama method"
    ocp_cell = f"baris {ocp_r}, atau nama method"
    isp_cell = f"baris {isp_r}, atau {stub_r}, atau nama interface atau kelas yang memakainya"
    lsp_cell = D["lsp_baris"]

    blocks = [
        principle("Single Responsibility", "srp", srp_cell, notacc["srp"] + "\n\n"),
        principle("Open/Closed", "ocp", ocp_cell, notacc["ocp"] + "\n\n"),
        principle("Liskov Substitution", "lsp", lsp_cell, notacc["lsp"] + "\n\n"),
        principle("Interface Segregation", "isp", isp_cell, notacc["isp"] + "\n\n"),
    ]
    dip_block = f"""### Dependency Inversion (12 poin)

**Jawaban inti:** {D['dip_inti']}

| Butir | Poin | Juga diterima |
|----------------------|-----|------------------------|
| Prinsip dan baris | 4 | baris {n['dip']}, atau `new` pada kelas konkret itu, atau kelas konkretnya (baris {dipc}) |
| **Alasan melanggar.** {D['dip_alasan']} | 4 | {D['dip_alt']} |
| **Dampak.** Dua dampak valid: 4. Satu dampak valid: 2. | 4 | {D['dip_dampak']} |

**Tidak diterima sebagai alasan:** {D['dip_notacc']}

**Contoh jawaban:**

- **Penuh (12):** "{D['dip_penuh']}" (4 + 4 + 4)
- **Sebagian (9):** "{D['dip_seb']}" (4 + 3 + 2)
- **Rendah (3):** "{D['dip_ren']}" (prinsip tertukar: 0, baris 3; alasan dan dampak tidak sesuai kode: 0)
"""
    border = "\n".join(f"- **{a}.** {b}" for a, b in D["border"])
    return f"""## Soal 2: {D['title']} (60 poin)

**Pertanyaan (ditulis sekali untuk kelima prinsip):** kode sengaja melanggar kelima prinsip SOLID, masing-masing satu kali. Untuk setiap prinsip, mahasiswa harus: (1) menuliskan prinsip yang dilanggar dan nomor baris yang melanggarnya (4 poin), (2) menjelaskan mengapa kode itu melanggar prinsip tersebut (4 poin), (3) menjelaskan masalah nyata yang muncul ketika sistem berkembang (4 poin). Mahasiswa tidak diminta menulis perbaikan. Ringkasan definisi SOLID tersedia di lembar soal.

**Peta pelanggaran** (nomor baris merujuk ke lembar soal):

| Prinsip | Baris | Penanda pada lembar soal |
|----------------|-----------|------------------------------|
| SRP | {srp_r} | {D['srp_pen']} |
| OCP | {ocp_r} | {D['ocp_pen']} |
| LSP | {lsp_r} (inti: {n['lsp_core']}) | {D['lsp_pen']} |
| ISP | {isp_r}, dan {stub_r} | {D['isp_pen']} |
| DIP | {n['dip']} (kelas pada {dipc}) | {D['dip_pen']} |

**Cara menilai butir (1), prinsip dan baris (4 poin):** prinsip yang benar 1 poin. Baris 3 poin bila mahasiswa menyebut nomor baris, nama method, atau nama kelas yang tepat (nomor baris tidak wajib bila nama benar). Hanya menyebut seluruh kelas tanpa menunjuk bagiannya: 2 poin. Salah tempat: 0.

**Bila mahasiswa salah label atau memberi perlakuan lain:**

| Yang ditulis mahasiswa | Perlakuan |
|----------------------------|--------------------------------------------|
| Bagian kode benar, tetapi prinsipnya tertukar | Prinsip 0, baris 3. Alasan dan dampak dinilai dari isinya, paling banyak 4 dari 8 poin bila penjelasannya cocok dengan kodenya |
| Prinsip benar, baris salah atau tidak ditulis | Prinsip 1, baris 0 atau 1. Alasan dan dampak dinilai normal |
| Satu bagian kode dipakai untuk dua prinsip | Nilai pada slot prinsip yang sesuai. Satu bagian kode tidak dihitung dua kali |
| Menyebut pelanggaran lain di luar peta | Tidak ada poin tambahan dan tidak dikurangi |
| Menuliskan perbaikan (kode atau rancangan) | Tidak ada poin tambahan dan tidak dikurangi |

{blocks[0]}
{blocks[1]}
{blocks[2]}
{blocks[3]}
{dip_block}
## Kasus perbatasan (untuk Dosen)

- **ISP atau LSP.** {D['isp_note']} Bila mahasiswa menyebut ISP untuk interface gemuk dan menambahkan bahwa ini juga berdampak pada Liskov, tetap beri poin penuh.
{border}
- **Lebih dari lima pelanggaran ditulis.** Nilai hanya lima slot prinsip. Tidak ada poin tambahan.
- **Jawaban memuat perbaikan.** Tidak ada poin tambahan dan tidak dikurangi.
- **Jawaban sangat singkat tetapi benar (misalnya satu kalimat yang mencakup alasan dan dampak).** Beri nilai sesuai butir yang terpenuhi, jangan potong karena singkat.
"""


KEY_HEAD = """# Kunci Jawaban dan Rubrik Kuis 2
## Pemrograman Berbasis Objek (RTI253007), Versi {v}

**Rahasia: hanya untuk Dosen dan pemeriksa.** Jangan diperlihatkan kepada peserta kuis.

Kunci ini hanya memuat pertanyaan dan jawaban. Simpan lembar soal Versi {v} di samping kunci ini, karena nomor baris dan kode merujuk ke lembar soal.

## Petunjuk untuk pemeriksa

1. **Nilai gagasannya, bukan kata-katanya.** Jawaban dengan kalimat berbeda tetap benar bila maknanya sama. Salah ketik, huruf besar dan kecil, serta campuran istilah Indonesia dan Inggris tidak mengurangi nilai.
2. **Beri nilai bilangan bulat**, butir demi butir. Kesalahan yang sama tidak dikurangi dua kali.
3. Kolom **Juga diterima** berisi kata-kata lain yang tetap mendapat poin penuh. Bagian **Tidak diterima** berisi jawaban yang mendapat 0 untuk butir itu.
4. **Bila ragu, beri nilai yang lebih tinggi**, lalu tandai dengan tanda tanya (?) pada lembar skor. Dosen akan memeriksa ulang semua tanda tanya.
5. Penjelasan yang benar tetapi tidak ditanyakan tidak mendapat poin tambahan dan tidak dikurangi.
6. Jawaban ditulis di kertas terpisah. Cocokkan versi ({v}) dan nomor soal sebelum menilai.

Singkatan: SRP = Single Responsibility, OCP = Open/Closed, LSP = Liskov Substitution, ISP = Interface Segregation, DIP = Dependency Inversion.

| Soal | Bagian | Poin |
|---|---|---:|
| 1 | (a) output, (b) abstract class dan interface, (c) polimorfisme dan `instanceof`, (d) exception, (e) `Map` | 12 + 7 + 7 + 7 + 7 = 40 |
| 2 | SRP, OCP, LSP, ISP, DIP, masing-masing 12 | 60 |
| | **Total** | **100** |

"""

KEY_TAIL = """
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
"""


def main():
    for v in ("B", "C", "D"):
        p = SOAL1[v]
        (BASE / f"{v.lower()}.md").write_text(make_sheet(v), encoding="utf-8")
        key = KEY_HEAD.format(v=v) + key_soal1(v, p) + "\n" + key_soal2(v) + KEY_TAIL
        (BASE / f"{v.lower()}-key.md").write_text(key, encoding="utf-8")
        print(f"wrote {v.lower()}.md and {v.lower()}-key.md")


if __name__ == "__main__":
    main()
