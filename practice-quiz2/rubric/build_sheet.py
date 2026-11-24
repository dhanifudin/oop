#!/usr/bin/env python3
"""Build nilai-kuis2.xlsx, the grading workbook for the Kuis 2 practice quiz.

Sheets:
  Petunjuk   how to fill the workbook
  Skor Tes   INPUT: NIM, Nama and the 22 autograder scores per student
  Sesi Lisan INPUT: five rows per student (K1..K5) that already show the
             question, follow-up and scoring guide for that student's version
             and variant. The examiner only picks a score 1-5 from a dropdown.
  Nilai      OUTPUT: implementation, oral, final score, profile per concept,
             overall profile and a suggested follow-up (formulas only)
  Rekap      class summary
  Rubrik     the rubric text (parsed from rubrik.md)

Column names and maxima come from ../blueprint/groups.json. Questions come from
soal_data.py (examiner data, git-ignored). Names come from --roster and must
stay out of the repo, so write the output under the git-ignored build/ folder.

Usage (openpyxl is not installed globally, so run it through uv):
    uv run --with openpyxl python3 -I rubric/build_sheet.py [--out FILE] [--roster FILE]

--roster reads No, NIM and Nama (columns A to C) from a class-list xlsx.
Without it the sheet has 30 empty student slots.
"""
import argparse
import json
import math
import re
import sys
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import soal_data  # noqa: E402

FIRST = 5  # first student row (Skor Tes and Nilai); Sesi Lisan starts here too
MAX_ROW = 3
HEAD_ROW = 4
DEFAULT_ROWS = 30

CONCEPTS = [
    ("K1", "Class dan enkapsulasi", 9, 6),
    ("K2", "Kelas abstrak dan interface", 12, 8),
    ("K3", "Polimorfisme dan exception", 12, 8),
    ("K4", "Collections", 9, 6),
    ("K5", "SOLID", 18, 12),
]
PROFILES = [
    "Menguasai",
    "Menerapkan, belum menjelaskan",
    "Memahami, belum menerapkan",
    "Belum menguasai",
]
SCORE_PROMPT = (
    "5 Baik: mengapa + lanjutan benar. 4 Baik, kekurangan kecil. 3 Cukup: tahu apa, "
    "alasan lemah. 2 Cukup lemah: ada kekeliruan jelas. 1 Kurang: salah atau tidak bisa menunjuk kode."
)

THIN = Side(style="thin", color="BBBBBB")
MEDIUM = Side(style="medium", color="1F3A5F")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
HEAD_FILL = PatternFill("solid", fgColor="1F3A5F")
HEAD_FONT = Font(bold=True, color="FFFFFF")
INPUT_FILL = PatternFill("solid", fgColor="FFF8DC")
CALC_FILL = PatternFill("solid", fgColor="F2F2F2")
MAX_FILL = PatternFill("solid", fgColor="DDE6F2")
BAND_FILL = PatternFill("solid", fgColor="F4F8FC")
WRAP = Alignment(wrap_text=True, vertical="top")
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFTC = Alignment(vertical="center", wrap_text=True)


def load_groups():
    raw = json.loads((HERE.parent / "blueprint" / "groups.json").read_text(encoding="utf-8"))
    groups = []
    for item in raw:
        name = item["class"]
        name = name.replace("{{ENTITY}}", "Entity").replace("{{SUB1}}", "Sub1").replace("{{SUB2}}", "Sub2")
        name = re.sub(r"Test$", "", name)
        groups.append({"stage": item["stage"], "label": name, "points": item["points"]})
    assert sum(g["points"] for g in groups) == 100
    return groups


def md_cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_rubric():
    """Parse rubrik.md: indicator rows, score-scale rows, profile rows."""
    indicators, scale, profiles = [], [], []
    for line in (HERE / "rubrik.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = md_cells(line)
        if re.match(r"^[IL]\d$", cells[0]) and len(cells) == 6:
            indicators.append(cells)
        elif re.match(r"^[1-5]$", cells[0]) and len(cells) == 3:
            scale.append(cells)
        elif cells[0] in ("Kuat", "Lemah") and len(cells) == 4:
            cells[2] = cells[2].replace("**", "")
            profiles.append(cells)
    assert len(indicators) == 10, f"expected 10 indicator rows, found {len(indicators)}"
    assert len(scale) == 5, f"expected 5 scale rows, found {len(scale)}"
    assert len(profiles) == 4, f"expected 4 profile rows, found {len(profiles)}"
    assert [p[2] for p in profiles] == PROFILES, "profile names in rubrik.md differ from PROFILES"
    return indicators, scale, profiles


def read_roster(path):
    ws = load_workbook(path, data_only=True).active
    roster = []
    for no, nim, nama in ws.iter_rows(min_col=1, max_col=3, values_only=True):
        if str(no).strip().isdigit() and nim and nama:
            roster.append((int(str(no).strip()), str(nim).strip(), str(nama).strip().title()))
    return roster


def style_head(cell):
    cell.fill = HEAD_FILL
    cell.font = HEAD_FONT
    cell.alignment = CENTER
    cell.border = BORDER


def plain(text):
    """Strip markdown backticks for spreadsheet cells."""
    return text.replace("`", "")


def row_height(texts_widths, line_pt=13.0, pad=8, minimum=30):
    """Estimate a row height for wrapped texts [(text, column width in chars)]."""
    most = 1
    for text, width in texts_widths:
        lines = sum(max(1, math.ceil(len(part) / (width * 1.05))) for part in text.split("\n"))
        most = max(most, lines)
    return max(minimum, most * line_pt + pad)


def build(out, roster=None):
    groups = load_groups()
    indicators, scale, profile_rows = parse_rubric()
    actions = {p[2]: p[3] for p in profile_rows}
    stage_pts = {n: sum(g["points"] for g in groups if g["stage"] == n) for n in range(1, 6)}
    rows = max((no for no, _, _ in roster), default=0) if roster else DEFAULT_ROWS
    assert rows >= 1
    last = FIRST + rows - 1

    wb = Workbook()

    # ============ Petunjuk ============
    ws0 = wb.active
    ws0.title = "Petunjuk"
    lines = [
        ("Lembar nilai Kuis 2 praktik (Pertemuan 9 sampai 11)", True),
        ("", False),
        ("Satu lembar untuk dua versi: nomor absen ganjil = laundry, nomor absen genap = ride. Versi dan varian pertanyaan lisan ditentukan otomatis dari nomor absen.", False),
        ("Sel kuning adalah input. Sel abu-abu dihitung otomatis. Rubrik sudah tertanam di sheet Sesi Lisan, jadi tidak perlu membukanya lagi saat menilai.", False),
        ("", False),
        ("Langkah mengisi:", True),
        ("1. Sheet Skor Tes: isi (atau cek) NIM dan Nama, lalu salin poin tiap kelompok tes dari tab Actions repositori mahasiswa ke 22 kolom. Nilai harus antara 0 dan maksimumnya (baris Maks).", False),
        ("2. Sheet Sesi Lisan: tiap mahasiswa punya lima baris (K1 sampai K5). Baca pertanyaan di kolom Pertanyaan, dengarkan jawaban mahasiswa, bandingkan dengan Pedoman skor di sebelahnya, lalu pilih skor 1 sampai 5 di kolom Skor (dropdown).", False),
        ("   5 = Baik (mengapa + lanjutan benar), 4 = Baik dengan kekurangan kecil, 3 = Cukup (tahu apa, alasan lemah), 2 = Cukup lemah (ada kekeliruan jelas), 1 = Kurang atau tidak menjawab. Biarkan kosong bila belum dinilai.", False),
        ("3. Sheet Nilai: tidak ada yang perlu diisi. Berisi nilai implementasi (maks 60), nilai lisan (maks 40), nilai akhir, profil tiap konsep, profil umum, dan saran tindak lanjut.", False),
        ("4. Sheet Rekap: jumlah mahasiswa pada tiap profil per konsep dan rata-rata kelas.", False),
        ("", False),
        ("Aturan hitung:", True),
        ("Nilai implementasi per konsep = 0,6 x poin autograder tahap tersebut. Nilai lisan per konsep = bobot lisan x skor / 5.", False),
        ("Implementasi kuat bila poin tahap 70% ke atas. Penjelasan kuat bila skor lisan 3, 4, atau 5.", False),
        ("Profil umum = profil yang paling sering muncul di K1 sampai K5. Bila sama banyak, dipakai urutan: Menguasai, Menerapkan belum menjelaskan, Memahami belum menerapkan, Belum menguasai.", False),
        ("Profil Belum lengkap berarti skor tes atau skor lisan konsep itu belum diisi.", False),
        ("", False),
        ("Berkas ini memuat kunci jawaban. Jangan dibagikan kepada mahasiswa.", True),
    ]
    for i, (text, bold) in enumerate(lines, 1):
        c = ws0.cell(row=i, column=1, value=text)
        c.font = Font(bold=bold, size=14 if i == 1 else 11)
        c.alignment = Alignment(wrap_text=True, vertical="top")
    ws0.column_dimensions["A"].width = 130

    # ============ Skor Tes ============
    st = wb.create_sheet("Skor Tes")
    st_test_cols = {}
    group_cols = []
    col = 6
    for g in groups:
        st_test_cols.setdefault(g["stage"], []).append(col)
        group_cols.append(col)
        col += 1
    st_stage = {}
    for n in range(1, 6):
        st_stage[n] = col
        col += 1
    ST_TOTAL = col

    st.cell(row=1, column=1, value="Skor Tes (autograder): salin poin tiap kelompok tes dari tab Actions").font = Font(bold=True, size=14)
    st.cell(row=2, column=1, value="Kuning = input. Abu-abu = rumus. Baris Maks menunjukkan nilai tertinggi tiap kolom.").font = Font(italic=True)
    for c, text in {1: "No", 2: "NIM", 3: "Nama", 4: "Versi", 5: "Varian lisan"}.items():
        style_head(st.cell(row=HEAD_ROW, column=c, value=text))
    st.cell(row=MAX_ROW, column=3, value="Maks").font = Font(bold=True)
    for g, c in zip(groups, group_cols):
        style_head(st.cell(row=HEAD_ROW, column=c, value=f"T{g['stage']} {g['label']}"))
        m = st.cell(row=MAX_ROW, column=c, value=g["points"])
        m.fill, m.alignment = MAX_FILL, CENTER
    for n in range(1, 6):
        style_head(st.cell(row=HEAD_ROW, column=st_stage[n], value=f"Poin tahap {n}"))
        m = st.cell(row=MAX_ROW, column=st_stage[n], value=stage_pts[n])
        m.fill, m.alignment = MAX_FILL, CENTER
    style_head(st.cell(row=HEAD_ROW, column=ST_TOTAL, value="Total autograder"))
    m = st.cell(row=MAX_ROW, column=ST_TOTAL, value=100)
    m.fill, m.alignment = MAX_FILL, CENTER
    st.row_dimensions[HEAD_ROW].height = 62

    s0, s1 = st_stage[1], st_stage[5]
    for r in range(FIRST, last + 1):
        st.cell(row=r, column=1, value=r - FIRST + 1)
        for c in (2, 3) + tuple(group_cols):
            st.cell(row=r, column=c).fill = INPUT_FILL
        st.cell(row=r, column=4, value=f'=IF(A{r}="","",IF(ISODD(A{r}),"laundry","ride"))')
        st.cell(row=r, column=5, value=f'=IF(A{r}="","",IF(OR(MOD(A{r},4)=1,MOD(A{r},4)=2),"A","B"))')
        for n in range(1, 6):
            rng = f"{L(st_test_cols[n][0])}{r}:{L(st_test_cols[n][-1])}{r}"
            st.cell(row=r, column=st_stage[n], value=f'=IF(COUNT({rng})=0,"",SUM({rng}))')
        st.cell(row=r, column=ST_TOTAL, value=f'=IF(COUNT({L(s0)}{r}:{L(s1)}{r})=0,"",SUM({L(s0)}{r}:{L(s1)}{r}))')
        for c in [4, 5, *st_stage.values(), ST_TOTAL]:
            st.cell(row=r, column=c).fill = CALC_FILL
        for c in range(1, ST_TOTAL + 1):
            cell = st.cell(row=r, column=c)
            cell.border = BORDER
            cell.alignment = LEFTC if c == 3 else Alignment(horizontal="center", vertical="center")
    for no, nim, nama in roster or []:
        assert 1 <= no <= rows, f"roster No {no} is outside 1..{rows}"
        st.cell(row=FIRST + no - 1, column=2, value=nim)
        st.cell(row=FIRST + no - 1, column=3, value=nama)
    for g, c in zip(groups, group_cols):
        dv = DataValidation(type="decimal", operator="between", formula1="0", formula2=str(g["points"]), allow_blank=True)
        dv.error, dv.errorTitle = f"Nilai harus antara 0 dan {g['points']}", "Skor tidak valid"
        st.add_data_validation(dv)
        dv.add(f"{L(c)}{FIRST}:{L(c)}{last}")
    for c, w in {1: 5, 2: 14, 3: 28, 4: 9, 5: 8}.items():
        st.column_dimensions[L(c)].width = w
    for c in group_cols:
        st.column_dimensions[L(c)].width = 13
    for n in range(1, 6):
        st.column_dimensions[L(st_stage[n])].width = 9
    st.column_dimensions[L(ST_TOTAL)].width = 12
    st.freeze_panes = st.cell(row=FIRST, column=6)

    # ============ Sesi Lisan ============
    sl = wb.create_sheet("Sesi Lisan")
    sl.cell(row=1, column=1, value="Sesi Lisan: pilih skor 1 sampai 5 untuk tiap konsep").font = Font(bold=True, size=14)
    sl.cell(row=2, column=1, value="5 Baik (mengapa + lanjutan benar) | 4 Baik, kekurangan kecil | 3 Cukup (tahu apa, alasan lemah) | 2 Cukup lemah (ada kekeliruan jelas) | 1 Kurang atau tidak menjawab").font = Font(italic=True)
    sl_heads = {1: "No", 2: "Nama", 3: "Versi dan varian", 4: "Konsep", 5: "Skor (1-5)", 6: "Pertanyaan dan pertanyaan lanjutan", 7: "Pedoman skor"}
    for c, text in sl_heads.items():
        style_head(sl.cell(row=HEAD_ROW, column=c, value=text))
    sl.row_dimensions[HEAD_ROW].height = 32
    widths = {1: 5, 2: 26, 3: 13, 4: 22, 5: 10, 6: 56, 7: 84}
    for c, w in widths.items():
        sl.column_dimensions[L(c)].width = w

    def sl_row(no, k):
        return FIRST + (no - 1) * 5 + (k - 1)

    for no in range(1, rows + 1):
        slug = soal_data.version_for(no)
        variant = soal_data.variant_for(no)
        cfg = soal_data.load_config(slug)
        for k in range(1, 6):
            r = sl_row(no, k)
            q = soal_data.question(slug, k, variant, cfg)
            code, title = soal_data.CONCEPTS[k - 1]
            question_text = plain(f"{q['q']}\n\nLanjutan: {q['f']}")
            guide_text = plain(
                f"5 (Baik): {q['k5']}\n3 (Cukup): {q['k3']}\n1 (Kurang): {q['k1']}\n(4 = skor 5 dengan kekurangan kecil, 2 = di antara 3 dan 1)"
            )
            sl.cell(row=r, column=1, value=no)
            sl.cell(row=r, column=2, value=f"='Skor Tes'!C{FIRST + no - 1}&\"\"")
            sl.cell(row=r, column=3, value=f"{slug} {variant}")
            sl.cell(row=r, column=4, value=f"{code} {title}")
            sl.cell(row=r, column=6, value=question_text)
            sl.cell(row=r, column=7, value=guide_text)
            sl.row_dimensions[r].height = row_height([(question_text, widths[6]), (guide_text, widths[7])], minimum=48)
            band = BAND_FILL if no % 2 == 0 else None
            for c in range(1, 8):
                cell = sl.cell(row=r, column=c)
                top = MEDIUM if k == 1 else THIN
                cell.border = Border(left=THIN, right=THIN, top=top, bottom=THIN)
                cell.alignment = WRAP if c in (6, 7) else Alignment(vertical="center", wrap_text=True)
                cell.font = Font(size=10)
                if band and c != 5:
                    cell.fill = band
            score = sl.cell(row=r, column=5)
            score.fill = INPUT_FILL
            score.alignment = CENTER
            score.font = Font(bold=True, size=14)
    dv = DataValidation(type="list", formula1='"1,2,3,4,5"', allow_blank=True)
    dv.showInputMessage = True
    dv.promptTitle = "Skor 1 sampai 5"
    dv.prompt = SCORE_PROMPT
    dv.error, dv.errorTitle = "Pilih angka 1 sampai 5", "Skor tidak valid"
    sl.add_data_validation(dv)
    sl_last = sl_row(rows, 5)
    dv.add(f"E{FIRST}:E{sl_last}")
    for value, color in {5: "C6EFCE", 4: "E2EFDA", 3: "FFEB9C", 2: "FCE4D6", 1: "F8CBAD"}.items():
        sl.conditional_formatting.add(
            f"E{FIRST}:E{sl_last}",
            FormulaRule(formula=[f"E{FIRST}={value}"], fill=PatternFill("solid", bgColor=color, fgColor=color)),
        )
    sl.freeze_panes = sl.cell(row=FIRST, column=6)
    sl.sheet_view.zoomScale = 90
    sl.page_setup.orientation = "landscape"
    sl.page_setup.fitToWidth = 1
    sl.page_setup.fitToHeight = 0
    sl.sheet_properties.pageSetUpPr.fitToPage = True
    sl.print_title_rows = f"{HEAD_ROW}:{HEAD_ROW}"

    # ============ Nilai (output) ============
    nl = wb.create_sheet("Nilai")
    C_NO, C_NIM, C_NAMA, C_VERSI, C_AUTO, C_IMPL, C_ORAL, C_FINAL = range(1, 9)
    oral_col = {n: 8 + n for n in range(1, 6)}  # I..M
    prof_col = {n: 13 + n for n in range(1, 6)}  # N..R
    C_OVERALL, C_NOTE, C_ACTION = 19, 20, 21
    count_cols = [22 + i for i in range(4)]
    list_cols = [26 + i for i in range(4)]

    nl.cell(row=1, column=1, value="Nilai Kuis 2 Praktik (otomatis, tidak ada yang perlu diisi)").font = Font(bold=True, size=14)
    nl.cell(row=2, column=1, value="Dihitung dari sheet Skor Tes dan Sesi Lisan.").font = Font(italic=True)
    heads = {
        C_NO: "No", C_NIM: "NIM", C_NAMA: "Nama", C_VERSI: "Versi", C_AUTO: "Skor autograder (100)",
        C_IMPL: "Implementasi (maks 60)", C_ORAL: "Lisan (maks 40)", C_FINAL: "Nilai akhir (100)",
        C_OVERALL: "Profil umum", C_NOTE: "Profil per konsep", C_ACTION: "Saran tindak lanjut",
    }
    for c, text in heads.items():
        style_head(nl.cell(row=HEAD_ROW, column=c, value=text))
    for n in range(1, 6):
        style_head(nl.cell(row=HEAD_ROW, column=oral_col[n], value=f"Skor lisan K{n} (1-5)"))
        m = nl.cell(row=MAX_ROW, column=oral_col[n], value=CONCEPTS[n - 1][3])
        m.fill, m.alignment = MAX_FILL, CENTER
        style_head(nl.cell(row=HEAD_ROW, column=prof_col[n], value=f"Profil K{n} {CONCEPTS[n - 1][1]}"))
    for c, mx in ((C_IMPL, 60), (C_ORAL, 40), (C_FINAL, 100)):
        m = nl.cell(row=MAX_ROW, column=c, value=mx)
        m.fill, m.alignment = MAX_FILL, CENTER
    nl.cell(row=MAX_ROW, column=C_NAMA, value="Maks / bobot lisan").font = Font(bold=True)
    for i, c in enumerate(count_cols):
        style_head(nl.cell(row=HEAD_ROW, column=c, value=f"jumlah {i + 1}"))
        nl.cell(row=MAX_ROW, column=c, value=PROFILES[i])
        nl.cell(row=2, column=c, value=actions[PROFILES[i]])
    for i, c in enumerate(list_cols):
        style_head(nl.cell(row=HEAD_ROW, column=c, value=f"daftar {i + 1}"))
        nl.cell(row=MAX_ROW, column=c, value=PROFILES[i])
    nl.row_dimensions[HEAD_ROW].height = 62

    cnt0, cnt1 = L(count_cols[0]), L(count_cols[-1])
    o0, o1 = L(oral_col[1]), L(oral_col[5])
    for no in range(1, rows + 1):
        r = FIRST + no - 1
        for c, src in ((C_NO, "A"), (C_NIM, "B"), (C_NAMA, "C"), (C_VERSI, "D")):
            nl.cell(row=r, column=c, value=f"='Skor Tes'!{src}{r}&\"\"" if c in (C_NIM, C_NAMA) else f"='Skor Tes'!{src}{r}")
        nl.cell(row=r, column=C_AUTO, value=f"='Skor Tes'!{L(ST_TOTAL)}{r}")
        nl.cell(row=r, column=C_IMPL, value=f'=IF({L(C_AUTO)}{r}="","",ROUND(0.6*{L(C_AUTO)}{r},1))')
        for k in range(1, 6):
            sr = sl_row(no, k)
            nl.cell(row=r, column=oral_col[k], value=f"=IF('Sesi Lisan'!E{sr}=\"\",\"\",'Sesi Lisan'!E{sr})")
        weighted = "+".join(f"N({L(oral_col[k])}{r})*{L(oral_col[k])}${MAX_ROW}" for k in range(1, 6))
        nl.cell(row=r, column=C_ORAL, value=f'=IF(COUNT({o0}{r}:{o1}{r})=0,"",ROUND(({weighted})/5,1))')
        nl.cell(
            row=r,
            column=C_FINAL,
            value=f'=IF(AND({L(C_IMPL)}{r}="",{L(C_ORAL)}{r}=""),"",ROUND(SUM({L(C_IMPL)}{r}:{L(C_ORAL)}{r}),1))',
        )
        for k in range(1, 6):
            s = f"'Skor Tes'!{L(st_stage[k])}{r}"
            smax = f"'Skor Tes'!{L(st_stage[k])}${MAX_ROW}"
            o = f"{L(oral_col[k])}{r}"
            nl.cell(
                row=r,
                column=prof_col[k],
                value=(
                    f'=IF(AND({s}="",{o}=""),"",IF(OR({s}="",{o}=""),"Belum lengkap",'
                    f'IF({s}/{smax}>=0.7,IF({o}>=3,"{PROFILES[0]}","{PROFILES[1]}"),'
                    f'IF({o}>=3,"{PROFILES[2]}","{PROFILES[3]}"))))'
                ),
            )
        prof_rng = f"{L(prof_col[1])}{r}:{L(prof_col[5])}{r}"
        for c in count_cols:
            nl.cell(row=r, column=c, value=f"=COUNTIF({prof_rng},{L(c)}${MAX_ROW})")
        for c in list_cols:
            parts = "&".join(f'IF({L(prof_col[k])}{r}={L(c)}${MAX_ROW},"K{k} ","")' for k in range(1, 6))
            nl.cell(row=r, column=c, value=f"=TRIM({parts})")
        nl.cell(
            row=r,
            column=C_OVERALL,
            value=(
                f'=IF(SUM({cnt0}{r}:{cnt1}{r})=0,"",INDEX({cnt0}${MAX_ROW}:{cnt1}${MAX_ROW},'
                f"MATCH(MAX({cnt0}{r}:{cnt1}{r}),{cnt0}{r}:{cnt1}{r},0)))"
            ),
        )
        note_parts = "&".join(
            f'IF({L(c)}{r}<>"",{L(c)}${MAX_ROW}&": "&{L(c)}{r}&CHAR(10),"")' for c in list_cols
        )
        nl.cell(row=r, column=C_NOTE, value=f"=TRIM({note_parts})")
        nl.cell(
            row=r,
            column=C_ACTION,
            value=f'=IF({L(C_OVERALL)}{r}="","",INDEX({cnt0}$2:{cnt1}$2,MATCH({L(C_OVERALL)}{r},{cnt0}${MAX_ROW}:{cnt1}${MAX_ROW},0)))',
        )
        nl.row_dimensions[r].height = 46
        for c in range(1, C_ACTION + 1):
            cell = nl.cell(row=r, column=c)
            cell.fill = CALC_FILL
            cell.border = BORDER
            cell.font = Font(size=10, bold=(c == C_FINAL))
            if c in (C_NAMA, C_OVERALL, C_NOTE, C_ACTION, *prof_col.values()):
                cell.alignment = Alignment(wrap_text=True, vertical="center")
            else:
                cell.alignment = Alignment(horizontal="center", vertical="center")

    colors = {PROFILES[0]: "C6EFCE", PROFILES[1]: "FFEB9C", PROFILES[2]: "DDEBF7", PROFILES[3]: "F8CBAD"}
    for rng in (f"{L(prof_col[1])}{FIRST}:{L(prof_col[5])}{last}", f"{L(C_OVERALL)}{FIRST}:{L(C_OVERALL)}{last}"):
        anchor = rng.split(":")[0]
        for name, color in colors.items():
            nl.conditional_formatting.add(
                rng, FormulaRule(formula=[f'{anchor}="{name}"'], fill=PatternFill("solid", bgColor=color, fgColor=color))
            )
    for c, w in {C_NO: 5, C_NIM: 14, C_NAMA: 28, C_VERSI: 9, C_AUTO: 11, C_IMPL: 12, C_ORAL: 11, C_FINAL: 11}.items():
        nl.column_dimensions[L(c)].width = w
    for n in range(1, 6):
        nl.column_dimensions[L(oral_col[n])].width = 9
        nl.column_dimensions[L(prof_col[n])].width = 19
    nl.column_dimensions[L(C_OVERALL)].width = 22
    nl.column_dimensions[L(C_NOTE)].width = 34
    nl.column_dimensions[L(C_ACTION)].width = 70
    for c in count_cols + list_cols:
        nl.column_dimensions[L(c)].hidden = True
    nl.freeze_panes = nl.cell(row=FIRST, column=C_VERSI + 1)

    # ============ Rekap ============
    wr = wb.create_sheet("Rekap")
    wr.cell(row=1, column=1, value="Rekap kelas").font = Font(bold=True, size=14)
    wr.cell(row=2, column=1, value="Dihitung otomatis dari sheet Skor Tes dan Nilai.").font = Font(italic=True)
    head = ["Konsep", "Rata-rata implementasi (% poin tahap)", "Rata-rata skor lisan (1-5)", *PROFILES, "Belum lengkap", "Lemah di penjelasan"]
    for i, h in enumerate(head, 1):
        style_head(wr.cell(row=4, column=i, value=h))
    wr.row_dimensions[4].height = 48
    for n, (code, name, *_rest) in enumerate(CONCEPTS, 1):
        r = 4 + n
        sc = L(st_stage[n])
        oc = L(oral_col[n])
        pc = L(prof_col[n])
        wr.cell(row=r, column=1, value=f"{code} {name}")
        wr.cell(row=r, column=2, value=f"=IFERROR(AVERAGE('Skor Tes'!{sc}{FIRST}:{sc}{last})/'Skor Tes'!{sc}{MAX_ROW},\"\")").number_format = "0%"
        wr.cell(row=r, column=3, value=f'=IFERROR(AVERAGE(Nilai!{oc}{FIRST}:{oc}{last}),"")').number_format = "0.0"
        for i in range(4):
            wr.cell(row=r, column=4 + i, value=f"=COUNTIF(Nilai!{pc}{FIRST}:{pc}{last},{L(4 + i)}$4)")
        wr.cell(row=r, column=8, value=f'=COUNTIF(Nilai!{pc}{FIRST}:{pc}{last},"Belum lengkap")')
        wr.cell(row=r, column=9, value=f"=E{r}+G{r}")
        for c in range(1, 10):
            wr.cell(row=r, column=c).border = BORDER
            if c > 1:
                wr.cell(row=r, column=c).alignment = Alignment(horizontal="center")
    wr.cell(row=11, column=1, value="Profil umum mahasiswa").font = Font(bold=True)
    for i, p in enumerate(PROFILES):
        r = 12 + i
        wr.cell(row=r, column=1, value=p).border = BORDER
        wr.cell(row=r, column=2, value=f"=COUNTIF(Nilai!{L(C_OVERALL)}{FIRST}:{L(C_OVERALL)}{last},A{r})").border = BORDER
    summary = [
        ("Jumlah mahasiswa dinilai", f"=COUNT(Nilai!{L(C_FINAL)}{FIRST}:{L(C_FINAL)}{last})", "0"),
        ("Rata-rata nilai akhir", f'=IFERROR(AVERAGE(Nilai!{L(C_FINAL)}{FIRST}:{L(C_FINAL)}{last}),"")', "0.0"),
        ("Rata-rata implementasi (dari 60)", f'=IFERROR(AVERAGE(Nilai!{L(C_IMPL)}{FIRST}:{L(C_IMPL)}{last}),"")', "0.0"),
        ("Rata-rata lisan (dari 40)", f'=IFERROR(AVERAGE(Nilai!{L(C_ORAL)}{FIRST}:{L(C_ORAL)}{last}),"")', "0.0"),
    ]
    for i, (label, formula, fmt) in enumerate(summary):
        r = 17 + i
        wr.cell(row=r, column=1, value=label).font = Font(bold=True)
        wr.cell(row=r, column=2, value=formula).number_format = fmt
    wr.cell(row=22, column=1, value="Lemah di penjelasan = Menerapkan belum menjelaskan + Belum menguasai. Konsep dengan angka terbesar paling sulit dijelaskan oleh kelas.").font = Font(italic=True)
    wr.column_dimensions["A"].width = 34
    for c in range(2, 10):
        wr.column_dimensions[L(c)].width = 20

    # ============ Rubrik ============
    wk = wb.create_sheet("Rubrik")
    r = 1
    wk.cell(row=r, column=1, value="Skala skor lisan (1 sampai 5)").font = Font(bold=True, size=12)
    r += 1
    for i, h in enumerate(["Skor", "Arti", "Ciri jawaban"], 1):
        style_head(wk.cell(row=r, column=i, value=h))
    for cells in scale:
        r += 1
        for c, text in enumerate(cells, 1):
            cell = wk.cell(row=r, column=c, value=int(text) if c == 1 else plain(text))
            cell.alignment, cell.border = WRAP, BORDER
    r += 2
    wk.cell(row=r, column=1, value="Indikator penilaian").font = Font(bold=True, size=12)
    r += 1
    for i, h in enumerate(["Kode", "Indikator", "Bobot", "Kriteria 3 / Skor 5 (Baik)", "Kriteria 2 / Skor 3 (Cukup)", "Kriteria 1 / Skor 1 (Kurang)"], 1):
        style_head(wk.cell(row=r, column=i, value=h))
    for cells in indicators:
        r += 1
        for c, text in enumerate(cells, 1):
            cell = wk.cell(row=r, column=c, value=int(text) if c == 3 else plain(text))
            cell.alignment, cell.border = WRAP, BORDER
        wk.row_dimensions[r].height = row_height([(cells[3], 52), (cells[4], 52), (cells[5], 40)], line_pt=12.5)
    r += 2
    wk.cell(row=r, column=1, value="Profil kemampuan").font = Font(bold=True, size=12)
    r += 1
    for i, h in enumerate(["Implementasi", "Penjelasan", "Profil", "Tindak lanjut yang disarankan"], 1):
        style_head(wk.cell(row=r, column=i, value=h))
    for cells in profile_rows:
        r += 1
        for c, text in enumerate(cells, 1):
            cell = wk.cell(row=r, column=c, value=plain(text))
            cell.alignment, cell.border = WRAP, BORDER
        wk.row_dimensions[r].height = row_height([(cells[3], 52)], line_pt=12.5)
    for c, w in zip("ABCDEF", (14, 30, 24, 52, 52, 40)):
        wk.column_dimensions[c].width = w

    wb.move_sheet("Nilai", offset=0)
    out.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)
    return out, rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=str(HERE / "build" / "nilai-kuis2.xlsx"))
    parser.add_argument("--roster", help="class list xlsx with No, NIM, Nama in columns A to C")
    args = parser.parse_args()
    roster = read_roster(args.roster) if args.roster else None
    out, rows = build(Path(args.out), roster)
    print("wrote", out, f"({rows} student slots, {len(roster) if roster else 0} from roster)")


if __name__ == "__main__":
    sys.exit(main())
