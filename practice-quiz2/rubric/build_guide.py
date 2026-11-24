#!/usr/bin/env python3
"""Render panduan-penguji.md (examiner guide) for both versions.

Reads the questions in soal_data.py and ../versions/*.json and writes
rubric/panduan-penguji.md. The guide holds the expected answers, so
soal_data.py and the output are git-ignored.

Usage: python3 -I rubric/build_guide.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import soal_data  # noqa: E402

HEADER = """---
title: "Panduan Penguji: Sesi Penjelasan Kuis 2 Praktik"
subtitle: "RAHASIA. Berisi kunci jawaban, jangan dibagikan kepada mahasiswa."
---

Satu panduan untuk dua versi: nomor absen **ganjil** memakai bagian `laundry`, nomor absen **genap** memakai bagian `ride`. Setiap konsep punya dua varian pertanyaan (A dan B): nomor absen dengan sisa bagi 4 bernilai 1 atau 2 memakai varian A, bernilai 3 atau 0 memakai varian B. Setelah mahasiswa menjawab, ajukan pertanyaan lanjutan, lalu beri **skor 1 sampai 5**: 5 bila menjawab mengapa dan pertanyaan lanjutan, 4 bila hampir sama dengan 5 tetapi ada kekurangan kecil, 3 bila hanya menjawab apa, 2 bila ada kekeliruan konsep yang jelas, 1 bila tidak bisa menunjuk kode atau tidak menjawab. Skor yang sama tersedia di sheet *Sesi Lisan* pada `nilai-kuis2.xlsx`. Rubrik lengkapnya ada di `rubrik.pdf`.

"""

SECTION = {
    "laundry": "Versi Laundry Kiloan (`oop-quiz2-laundry`), nomor absen ganjil",
    "ride": "Versi Ojek Online (`oop-quiz2-ride`), nomor absen genap",
}


def main():
    parts = [HEADER]
    for slug in ("laundry", "ride"):
        cfg = soal_data.load_config(slug)
        parts.append(f"## {SECTION[slug]}\n\n")
        parts.append(
            f"Kelas: `{cfg['ENTITY']}`, `{cfg['BASE']}` (abstract), `{cfg['SUB1']}` ({cfg['RATE1_ID']}), "
            f"`{cfg['SUB2']}` ({cfg['RATE2_ID']}, mengimplementasikan `{cfg['ABILITY']}` dengan biaya "
            f"{cfg['ABILITY_FEE_ID']}), `{cfg['EXC']}`, `{cfg['CALC']}`, `{cfg['DESK']}`, `{cfg['PRINTER']}`.\n\n"
        )
        for n, (code, title) in enumerate(soal_data.CONCEPTS, 1):
            parts.append(f"### {code}. {title}\n\n")
            for variant in ("A", "B"):
                q = soal_data.question(slug, n, variant, cfg)
                parts.append(f"**Varian {variant}.** {q['q']}  \nLanjutan: {q['f']}\n\n")
                parts.append("| Skor | Jawaban yang diharapkan |\n|--|-------------------------|\n")
                parts.append(f"| 5 | {q['k5']} |\n| 3 | {q['k3']} |\n| 1 | {q['k1']} |\n\n")
    parts.append("Skor 4 adalah skor 5 dengan kekurangan kecil. Skor 2 adalah di antara 3 dan 1. Jangan menerima definisi hafalan sebagai skor 5: minta mahasiswa **menunjuk baris kodenya** dan menceritakan apa yang terjadi bila baris itu diubah.\n")
    out = HERE / "panduan-penguji.md"
    out.write_text("".join(parts), encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    sys.exit(main())
