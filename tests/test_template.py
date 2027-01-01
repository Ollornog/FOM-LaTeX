"""Build the examples and check layout and citations against the FOM guides.

Every value checked here has a source in the class comments: the guide of
January 2024 ("LF"), the guide of the faculties IT Management and Engineering
("ITM") or the Word template "Formatvorlage Seminararbeiten" ("Word"). Word
points are PostScript points; pdftotext reports bp as well. Each build runs in
a fresh temporary directory, so the suite is repeatable.
"""
from __future__ import annotations

import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _kit.report import Report  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = Path(__file__).resolve().parent / "fixtures"
r = Report("Template — build, layout and citations")

TEMPLATE_FILES = ["fom-latex.cls", "fom-cite-common.def", "fom-cite-chicago.def", "fom-cite-chicago-short.def",
                  "fom-cite-harvard.def", "fom-cite-ieee.def", "fom-cite-legal.def", "fom-formulas.def",
                  "fom-lists.def", "fom-strings.def", "glossary.tex",
                  "thesis.tex",
                  "seminar.tex", "expose.tex", "group.tex", "metadata.tex", "abbreviations.tex", "symbols.tex", "references.bib",
                  "latexmkrc"]
TEMPLATE_DIRS = ["chapters", "seminar", "expose", "group", "appendix", "assets", "scripts"]

CM = 72 / 2.54  # bp per cm
PAGE_W, PAGE_H = 595.28, 841.89
LEFT, RIGHT, TOP = 4 * CM, PAGE_W - 2 * CM, 4 * CM
# Calibrated with tests/fixtures/calibrate.tex: pdftotext reports the top of a
# word in Times New Roman/Tinos 12 bp this far above its baseline.
ASCENT_BOX_12 = 8.328


def copy_template(dest: Path) -> None:
    for f in TEMPLATE_FILES:
        shutil.copy2(ROOT / f, dest / f)
    for d in TEMPLATE_DIRS:
        shutil.copytree(ROOT / d, dest / d)


# The option the release passes for its example PDFs (B-3): mark "LaTeX-Vorlage inoffiziell" below the logo.
UNOFFICIAL = "-usepretex=\\PassOptionsToClass{unofficial}{fom-latex}"


def build(workdir: Path, *files: str, unofficial: bool = False) -> subprocess.CompletedProcess:
    args = [UNOFFICIAL] if unofficial else []
    return subprocess.run(["latexmk", *args, *files], cwd=workdir, capture_output=True, text=True)


def words(pdf: Path, page: int) -> list[tuple[float, float, float, float, str]]:
    out = subprocess.run(["pdftotext", "-f", str(page), "-l", str(page), "-bbox", str(pdf), "-"],
                         capture_output=True, text=True, check=True).stdout
    found = re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">'
                       r'([^<]*)</word>', out)
    return [(float(a), float(b), float(c), float(d), w.replace("&amp;", "&").replace("&lt;", "<")
             .replace("&gt;", ">").replace("&quot;", '"')) for a, b, c, d, w in found]


def page_text(pdf: Path, page: int) -> str:
    return subprocess.run(["pdftotext", "-f", str(page), "-l", str(page), str(pdf), "-"],
                          capture_output=True, text=True, check=True).stdout


def flat(text: str) -> str:
    """Text without line breaks and hyphenation at line ends, single spaces."""
    text = re.sub(r"-\n(?=[a-zäöü])", "", text)
    return re.sub(r"\s+", " ", text)


def pdf_flat(pdf: Path) -> str:
    """The whole PDF as flat text."""
    return flat(subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True).stdout)


def page_count(pdf: Path) -> int:
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"^Pages:\s+(\d+)", out, re.M).group(1))


def find_page(pdf: Path, needle: str, start: int = 1) -> int:
    for p in range(start, page_count(pdf) + 1):
        if needle in flat(page_text(pdf, p)):
            return p
    return 0


def header(pdf: Path, page: int) -> list[tuple[float, float, float, float, str]]:
    return [w for w in words(pdf, page) if w[1] < TOP - 20]


def line_of(pdf: Path, page: int, word: str) -> str:
    """The words on the line of the first occurrence of <word>, left to right. Dot leaders without
    gaps (ADR-9) may join the last word of an entry, "(Java)......", when no space is left."""
    ws = words(pdf, page)
    hit = next((w for w in ws if w[4] == word or w[4].startswith(word + "..")), None)
    if hit is None:
        return ""
    return " ".join(w[4] for w in sorted((w for w in ws if abs(w[3] - hit[3]) < 1.5), key=lambda w: w[0]))


def near(a: float, b: float, tol: float = 0.6) -> bool:
    return abs(a - b) <= tol


def warnings_of(log: str) -> list[str]:
    return re.findall(r"^(?:LaTeX|Package|Class) \S* ?Warning: .*$|^LaTeX Warning: .*$|^Overfull .*$",
                      log, re.M)


def variant(work: Path, name: str, **subs: str) -> Path:
    """A copy of the template with replacements in thesis.tex and metadata.tex."""
    d = work / name
    d.mkdir()
    copy_template(d)
    for f in ("thesis.tex", "metadata.tex"):
        p = d / f
        t = p.read_text(encoding="utf-8")
        for old, new in subs.items():
            t = t.replace(old, new)
        p.write_text(t, encoding="utf-8")
    return d


def build_with(workdir: Path, options: str, *files: str) -> subprocess.CompletedProcess:
    """Build with class options passed before the document (as the release passes unofficial)."""
    return subprocess.run(["latexmk", f"-usepretex=\\PassOptionsToClass{{{options}}}{{fom-latex}}", *files],
                          cwd=workdir, capture_output=True, text=True)


# Font presets (ADR-17): the values of the guides and of the measurement in ADR-17, kept here apart
# from the table in the class. names: the PostScript names pdffonts shows for the font or its
# substitute; file: the font file in TeX Live whose metrics give Word's line height; size: text size
# per guide (LF 1.2 (2a): Arial 11.5 pt, ITM 5.2.2: Arial 11 pt); footnote: footnote size (LF 1.2
# (2c), ITM 5.2.2: 9.5 pt Arial); math: the formula font.
FONT_PRESETS = {
    "times": {"names": ("TimesNewRoman", "Tinos"), "file": "Tinos-Regular.ttf",
              "size": {"general": 12, "itm": 12}, "footnote": 10, "math": "TeXGyreTermesMath"},
    "arial": {"names": ("Arial", "Arimo"), "file": "Arimo-Regular.ttf",
              "size": {"general": 11.5, "itm": 11}, "footnote": 9.5, "math": "FiraMath"},
    "calibri": {"names": ("Calibri", "Carlito"), "file": "Carlito-Regular.ttf",
                "size": {"general": 12, "itm": 12}, "footnote": 10, "math": "FiraMath"},
    "sourcesans": {"names": ("SourceSans3",), "file": "SourceSans3-Regular.otf",
                   "size": {"general": 11.5, "itm": 11.5}, "footnote": 10, "math": "FiraMath"},
}
FONT_RUNS = [("times", "general"), ("arial", "general"), ("arial", "itm"), ("calibri", "general"),
             ("sourcesans", "general")]
# ITM 5.2.2: "ungefähr 37 Zeilen mit je ungefähr 60 Zeichen bzw. 2.200 Zeichen pro Seite".
ITM_CHARS_PAGE = 2200


def word_metrics(font_file: str) -> tuple[float, float]:
    """Word's vertical metrics of a font file in TeX Live, per unit of size: the single line
    (usWinAscent + usWinDescent + the hhea line gap beyond them) and ascent + that line gap."""
    path = subprocess.run(["kpsewhich", font_file], capture_output=True, text=True).stdout.strip()
    data = Path(path).read_bytes()
    tables = {}
    for i in range(struct.unpack(">H", data[4:6])[0]):
        tag, _, off, _ = struct.unpack(">4sIII", data[12 + 16 * i:28 + 16 * i])
        tables[tag] = off
    upm = struct.unpack(">H", data[tables[b"head"] + 18:tables[b"head"] + 20])[0]
    asc, desc, gap = struct.unpack(">hhh", data[tables[b"hhea"] + 4:tables[b"hhea"] + 10])
    win_asc, win_desc = struct.unpack(">HH", data[tables[b"OS/2"] + 74:tables[b"OS/2"] + 78])
    extra = max(0, gap - ((win_asc + win_desc) - (asc - desc)))
    return (win_asc + win_desc + extra) / upm, (win_asc + extra) / upm


def density(pdf: Path) -> dict[str, float]:
    """Lines and characters per page of tests/fixtures/density.tex: the full pages of the text (the
    last one is not full) and the full lines of the block in the size of the footnotes after it.
    A line's characters: its words and the spaces between them."""
    rows_per_page = []
    for p in range(1, page_count(pdf) + 1):
        rows: dict[float, list] = {}
        for w in words(pdf, p):
            if w[1] > TOP - 10:
                rows.setdefault(round(w[3], 1), []).append(w)
        rows_per_page.append([(y, len(" ".join(x[4] for x in sorted(ws, key=lambda x: x[0]))),
                               max(x[2] for x in ws)) for y, ws in sorted(rows.items())])

    def pitch(rows: list) -> float:
        gaps = sorted(round(b[0] - a[0], 2) for a, b in zip(rows, rows[1:]))
        return max(set(gaps), key=gaps.count) if gaps else 0.0

    text = [rows for rows in rows_per_page if pitch(rows) > 17]
    small = [rows for rows in rows_per_page if 0 < pitch(rows) <= 17]
    full = text[:-1]
    full_lines = [row[1] for rows in full for row in rows if row[2] > RIGHT - 1]
    small_lines = [row[1] for rows in small for row in rows if row[2] > RIGHT - 1]
    return {"pages": len(full),
            "lines": sum(len(rows) for rows in full) / max(len(full), 1),
            "chars": sum(row[1] for rows in full for row in rows) / max(len(full), 1),
            "line chars": sum(full_lines) / max(len(full_lines), 1),
            "small line chars": sum(small_lines) / max(len(small_lines), 1),
            "pitch": pitch(full[0]) if full else 0.0,
            "small pitch": pitch(small[0]) if small else 0.0}


def font_checks(work: Path, thesis: Path) -> None:
    """Every preset: builds, its font and no second text font, embedded; Word's line heights from the
    font's metrics; the first baseline and the caption distance; lines and characters per page
    against Times New Roman 12 pt and the 2,200 characters of ITM 5.2.2."""
    t_k, t_asc = word_metrics(FONT_PRESETS["times"]["file"])
    dirs = {}
    for key, guide in FONT_RUNS:
        d = work / f"font-{key}-{guide}"
        d.mkdir()
        copy_template(d)
        for f in ("density.tex", "calibrate.tex", "floats.tex"):
            shutil.copy2(FIXTURES / f, d / f)
        dirs[key, guide] = d

    def run(item):
        (key, guide), d = item
        opts = f"font={key},guide={guide}"
        return [build_with(d, opts, f) for f in ("thesis.tex", "density.tex", "calibrate.tex", "floats.tex")]

    with ThreadPoolExecutor(max_workers=3) as pool:
        results = dict(zip(dirs, pool.map(run, dirs.items())))
    measured = {}
    for (key, guide), d in dirs.items():
        preset = FONT_PRESETS[key]
        size, fn = preset["size"][guide], preset["footnote"]
        k, asc = word_metrics(preset["file"])
        single, onehalf, fnline = round(k * size, 2), round(1.5 * k * size, 2), round(k * fn, 2)
        label = f"font={key}, guide={guide}"
        res_thesis, res_density, res_cal, res_floats = results[key, guide]
        log = (d / "thesis.log").read_text(encoding="utf-8", errors="replace") if res_thesis.returncode == 0 else ""
        r.check(f"{label}: the example thesis builds without warnings and missing glyphs",
                res_thesis.returncode == 0 and not warnings_of(log) and "Missing character" not in log,
                res_thesis.stdout[-300:] + " | ".join(warnings_of(log)[:3]))
        fonts = subprocess.run(["pdffonts", str(d / "thesis.pdf")], capture_output=True,
                               text=True).stdout.splitlines()[2:] if res_thesis.returncode == 0 else []
        names = [ln.split()[0].split("+")[-1] for ln in fonts]
        text_fonts = [n for n in names if preset["math"] not in n and "Mono" not in n]
        family = [n for n in text_fonts if n.startswith(preset["names"])]
        r.check(f"{label}: the text in {' or '.join(preset['names'])} only, regular, bold and italic; no "
                f"second text font (ITM 5.2.2: one font throughout)",
                bool(text_fonts) and family == text_fonts and len(family) >= 3, f"{names}")
        r.check(f"{label}: formulas in {preset['math']}, every font embedded (ITM 5.1)",
                any(preset["math"] in n for n in names) and bool(fonts)
                and all(ln.split()[-5] == "yes" for ln in fonts), " | ".join(fonts))
        if key == "times":
            def body(pdf: Path) -> str:
                """Every word and its box; without the head, which holds the build time."""
                out = subprocess.run(["pdftotext", "-bbox", str(pdf), "-"], capture_output=True, text=True).stdout
                return out[out.find("<body>"):]
            r.check("font=times sets the example thesis exactly as the default (every word at the same place)",
                    res_thesis.returncode == 0 and "<word" in body(thesis)
                    and body(d / "thesis.pdf") == body(thesis))
        # First baseline: the 11.34 bp of Word with Times New Roman 12 pt (ADR-9), scaled by the size and
        # by ascent and line gap of the font (ADR-17).
        cal = words(d / "calibrate.pdf", 1) if res_cal.returncode == 0 else []
        mark = next((w for w in cal if w[4] == "X"), None)
        bold = next((w for w in cal if w[4] == "B"), None)
        first = next((w for w in cal if w[4] == "Text."), None)
        box, box_bold = (100 - mark[1] if mark else 0.0), (100 - bold[1] if bold else 0.0)
        topskip = round(11.34 * size / 12 * asc / t_asc, 2)
        r.check(f"{label}: first baseline {topskip} bp below the top margin (11.34 bp scaled, ADR-9, ADR-17)",
                first is not None and near(first[1] + box, TOP + topskip, 0.3), f"{first} {box}")
        dens = density(d / "density.pdf") if res_density.returncode == 0 else {}
        measured[key, guide] = dens
        r.check(f"{label}: text {size} pt at 1.5 lines of Word, {onehalf} bp apart (single line {single} bp "
                f"from the font's metrics)", bool(dens) and near(dens["pitch"], onehalf, 0.05), f"{dens}")
        r.check(f"{label}: footnote size {fn} pt, single line {fnline} bp (LF 1.2 (2c), ITM 5.2.2)",
                bool(dens) and near(dens["small pitch"], fnline, 0.05), f"{dens}")
        fw = words(d / "floats.pdf", find_page(d / "floats.pdf", "Unterlängen")) if res_floats.returncode == 0 else []
        pre = [w for w in fw if w[4] == "Textzeile"]
        caps = [w for w in fw if w[4] == "Tabelle"]
        gap = caps[0][1] + box_bold - (pre[1][1] + box) if len(pre) > 1 and caps else 0.0
        r.check(f"{label}: caption {round(onehalf + 12, 2)} bp below the text line, 1.5 lines + 12 pt "
                f"(LF 1.2 (2b), ITM 5.2.2)", near(gap, onehalf + 12, 0.1), f"{gap:.2f}")
    # Amount of text: each page against Times New Roman 12 pt measured in the same run, and against
    # the 2,200 characters of ITM 5.2.2. The 37 lines of 60 characters are not reached by any font on
    # the page of the guides (4 + 2 cm margins, 1.5 lines): Times New Roman 12 pt gives about 31 lines
    # of 85 characters, about the same 2,200 characters (ADR-17).
    ref = measured.get(("times", "general"), {})
    for (key, guide), dens in measured.items():
        label = f"font={key}, guide={guide}"
        ok = bool(dens and ref) and dens["pages"] >= 5
        detail = (f"{dens.get('lines', 0):.1f} lines, {dens.get('line chars', 0):.1f} characters a line, "
                  f"{dens.get('chars', 0):.0f} a page; Times New Roman 12 pt: {ref.get('lines', 0):.1f}, "
                  f"{ref.get('line chars', 0):.1f}, {ref.get('chars', 0):.0f}")
        r.check(f"{label}: characters a line and a page within 10 % of Times New Roman 12 pt (ITM 5.2.2)",
                ok and abs(dens["line chars"] / ref["line chars"] - 1) <= 0.10
                and abs(dens["chars"] / ref["chars"] - 1) <= 0.10, detail)
        r.check(f"{label}: about 2,200 characters a page, within 20 % (ITM 5.2.2)",
                ok and abs(dens["chars"] / ITM_CHARS_PAGE - 1) <= 0.20, detail)
        r.check(f"{label}: footnote lines within 6 % of Times New Roman 10 pt (LF 1.2 (2c), ITM 5.2.2)",
                ok and abs(dens["small line chars"] / ref["small line chars"] - 1) <= 0.06,
                f"{dens.get('small line chars', 0):.1f} against {ref.get('small line chars', 0):.1f}")
    # A preset whose font and substitute are both missing ends the build with a clear message; an
    # unknown preset is an error, too.
    md = work / "font-missing"
    md.mkdir()
    copy_template(md)
    cls = (md / "fom-latex.cls").read_text(encoding="utf-8")
    (md / "fom-latex.cls").write_text(cls.replace("font=Arial, substitute=Arimo",
                                                  "font=No Such Sans, substitute=NoSuchSans"), encoding="utf-8")
    res = build_with(md, "font=arial", "thesis.tex")
    # TeX wraps the lines of the log at 79 characters
    mlog = (md / "thesis.log").read_text(encoding="utf-8", errors="replace").replace("\n", "") \
        if (md / "thesis.log").exists() else ""
    r.check("font missing with its substitute: the build fails and says which TeX Live package to install",
            cls.count("font=Arial, substitute=Arimo") == 1 and res.returncode != 0
            and "Font `No Such Sans' not found, nor its substitute `NoSuchSans'" in mlog
            and "Install the TeX Live package `arimo'" in mlog, mlog[-600:])
    ud = work / "font-unknown"
    ud.mkdir()
    copy_template(ud)
    res = build_with(ud, "font=comicsans", "thesis.tex")
    mlog = (ud / "thesis.log").read_text(encoding="utf-8", errors="replace").replace("\n", "") \
        if (ud / "thesis.log").exists() else ""
    r.check("unknown font preset: an error that lists the presets",
            res.returncode != 0 and "Unknown value `comicsans' for option font" in mlog, mlog[-400:])


def layout_lines(pdf: Path, page: int) -> list[str]:
    """The lines of a page as pdftotext -layout sets them, spaces collapsed, empty lines dropped."""
    out = subprocess.run(["pdftotext", "-layout", "-f", str(page), "-l", str(page), str(pdf), "-"],
                         capture_output=True, text=True).stdout
    return [re.sub(r"\s+", " ", ln).strip() for ln in out.splitlines() if ln.strip()]


def in_order(lines: list[str], wanted: list[str]) -> tuple[bool, str]:
    """Each wanted text on a line below the line of the text before it."""
    at = 0
    for w in wanted:
        i = next((k for k in range(at, len(lines)) if w in lines[k]), -1)
        if i < 0:
            return False, f"'{w}' not found below line {at}: " + " | ".join(lines[:40])
        at = i + 1
    return True, ""


def pdf_info(pdf: Path, field: str) -> str:
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    m = re.search(rf"^{field}:\s+(.*)$", out, re.M)
    return m.group(1).strip() if m else ""


GROUP = ["Alex Muster", "Bea Beispiel", "Chris Probe", "Dana Test", "Eli Platzhalter", "Fabi Vorlage"]


def wordcount(aux: Path) -> int:
    """The word count the class wrote into the .aux file (-1 if none)."""
    found = re.findall(r"\\fom@wordcount\{(\d+)\}", aux.read_text(encoding="utf-8")) if aux.exists() else []
    return int(found[-1]) if found else -1


def columns(pdf: Path, names: list[str]) -> dict[str, tuple[float, float]]:
    """Centre (x) and baseline of each name on page 1, the name taken within its half of the text."""
    ws = words(pdf, 1)
    mid = (LEFT + RIGHT) / 2
    out = {}
    for n in names:
        w0 = next((w for w in ws if w[4] == n.split()[0]), None)
        if w0 is None:
            out[n] = (0.0, 0.0)
            continue
        whole = [w for w in ws if near(w[3], w0[3], 1)]
        same = whole if len(whole) == len(n.split()) else [w for w in whole if (w[0] < mid) == (w0[0] < mid)]
        out[n] = ((min(w[0] for w in same) + max(w[2] for w in same)) / 2, w0[3])
    return out


def titlepage_checks(work: Path) -> None:
    """One title page for every kind of work (ADR-19): the page of a thesis (LF Anhang 4) with the module of a
    seminar or group paper, up to six authors in two columns, the table with the label of the type, the
    semester and the word count with its target; every empty field drops its line; a seventh author, the
    removed option titlepage and the removed keys address and email stop with an error."""
    group, seminar = work / "group.pdf", work / "seminar.pdf"
    mid = (LEFT + RIGHT) / 2
    # ---- group.tex: six authors in two columns, everything on one page
    gwc = wordcount(work / "group.aux")
    gl = layout_lines(group, 1)
    ok, why = in_order(gl, ["FOM Hochschule für Oekonomie & Management", "Selbstreflexion zur Ausarbeitung",
                            "im Studiengang Wirtschaftsinformatik", "im Modul", "Wissenschaftliches Arbeiten",
                            "über das Thema", "Titel der Ausarbeitung", "Untertitel der Ausarbeitung", "von",
                            "Alex Muster", "Matrikelnummer 100001", "Chris Probe", "Matrikelnummer 100003",
                            "Eli Platzhalter", "Matrikelnummer 100005", "Betreuer/-in Prof. Dr. Vorname Nachname",
                            "Semester Wintersemester 2026/27", "Abgabedatum 1. März 2027",
                            f"Anzahl Wörter {gwc} (Vorgabe 2.000)"])
    r.check("group title page: the thesis page with 'im Modul' for the degree, six authors, the table with "
            "'Betreuer/-in', semester, date and 'Anzahl Wörter n (Vorgabe 2.000)' (ADR-19)", ok, why)
    pairs = [("Alex Muster", "Bea Beispiel"), ("Matrikelnummer 100001", "Matrikelnummer 100002"),
             ("Chris Probe", "Dana Test"), ("Matrikelnummer 100003", "Matrikelnummer 100004"),
             ("Eli Platzhalter", "Fabi Vorlage"), ("Matrikelnummer 100005", "Matrikelnummer 100006")]
    r.check("group title page: two authors side by side on each line of a row",
            all(any(a in ln and b in ln for ln in gl) for a, b in pairs),
            " | ".join(ln for ln in gl if "Matrikel" in ln or "Muster" in ln))
    c = columns(group, GROUP)
    (a, b), (cc, d), (e, f) = [(c[GROUP[i]], c[GROUP[i + 1]]) for i in (0, 2, 4)]
    r.check("group title page: two columns symmetric about the centre of the text, the rows one below the other",
            all(p[1] > 0 and near(p[1], q[1], 0.5) and p[0] < mid < q[0] and near((p[0] + q[0]) / 2, mid, 1.0)
                and near(p[0], a[0], 1.0) and near(q[0], b[0], 1.0) for p, q in ((a, b), (cc, d), (e, f)))
            and a[1] < cc[1] < e[1], f"{c}")
    r.check("group title page: no student ID row, no degree lines, no 'Erstgutachter/-in'",
            not any(ln.startswith("Matrikelnummer 1") and len(ln.split()) == 2 for ln in gl)
            and "zur Erlangung" not in " ".join(gl) and "Erstgutachter" not in " ".join(gl), " | ".join(gl[-6:]))
    r.check("group title page with six authors on one page, the contents on page II",
            flat(page_text(group, 2)).strip().startswith("II Inhalts"), flat(page_text(group, 2))[:80])
    r.check("group title page without page number", not header(group, 1), f"{header(group, 1)}")
    r.check("PDF metadata: every author, the title with its subtitle",
            pdf_info(group, "Author") == ", ".join(GROUP)
            and pdf_info(group, "Title") == "Titel der Ausarbeitung: Untertitel der Ausarbeitung",
            f"{pdf_info(group, 'Author')} | {pdf_info(group, 'Title')}")
    gtoc = flat(page_text(group, 2))
    r.check("group contents: one chapter per person",
            all(re.search(rf"{i + 2} Selbstreflexion {n} ?\.", gtoc) for i, n in enumerate(GROUP)), gtoc[:300])
    last = page_count(group)
    dl = layout_lines(group, last)
    signs = [ln for ln in dl if ln.startswith("Musterstadt, 1. März 2027")]
    r.check("declaration of a group: the wording of the guides in the plural (LF Anhang 8, ITM 7.2)",
            "Hiermit versichern wir, dass wir die angemeldete Prüfungsleistung" in flat(page_text(group, last))
            and "versichere ich" not in flat(page_text(group, last)))
    r.check("declaration of a group: six signature lines on its page (place, date, name), labels once below",
            [s.removeprefix("Musterstadt, 1. März 2027").strip() for s in signs] == GROUP
            and dl[-1] == "Ort, Datum Unterschrift Name" and not header(group, last), " | ".join(dl[-8:]))

    # ---- seminar.tex: one author, the same page
    swc = wordcount(work / "seminar.aux")
    sl = layout_lines(seminar, 1)
    ok, why = in_order(sl, ["FOM Hochschule für Oekonomie & Management", "Hochschulzentrum Musterstadt",
                            "Seminararbeit", "im Studiengang Wirtschaftsinformatik", "im Modul",
                            "Wissenschaftliches Arbeiten", "über das Thema", "Titel der Seminararbeit", "von",
                            "Vorname Nachname", "Betreuer/-in Prof. Dr. Vorname Nachname", "Matrikelnummer 123456",
                            "Semester Wintersemester 2026/27", "Abgabedatum 1. März 2027",
                            f"Anzahl Wörter {swc} (Vorgabe 4.000)"])
    r.check("seminar title page: the thesis page with 'im Modul', the name below 'von', the table with "
            "'Betreuer/-in', student ID, semester, date and word count (ADR-19)", ok, why)
    sw = words(seminar, 1)
    kind = next((w for w in sw if w[4] == "Seminararbeit"), None)
    r.check("seminar title page centred like a thesis (LF Anhang 4)",
            kind is not None and near((kind[0] + kind[2]) / 2, mid, 1.0), f"{kind}")
    r.check("seminar title page: no degree lines and no 'Erstgutachter/-in' with type=seminar",
            "zur Erlangung" not in " ".join(sl) and "Erstgutachter" not in " ".join(sl), " | ".join(sl))

    # ---- Variants built together: the fullest page, five authors, empty fields, a word count above the
    #      target, a thesis of three authors; and what stops with an error
    tp = work / "titlepages"
    tp.mkdir()
    copy_template(tp)
    grp = (ROOT / "group.tex").read_text(encoding="utf-8")
    sem = (ROOT / "seminar.tex").read_text(encoding="utf-8")
    six = "\\addauthor[studentid=100006]{Fabi Vorlage}\n"
    # Everything at once: study centre, a title of two lines, degree and module, second examiner, a target
    # of five digits; six authors must still leave the table on page 1.
    full = grp.replace("\\title{Titel der Ausarbeitung}", "\\title{Ein langer Titel der Ausarbeitung, der auf dem "
                       "Titelblatt zwei Zeilen braucht, um ganz zu passen}").replace(
        "\\programme{", "\\studycentre{Hochschulzentrum Musterstadt}\n\\degree{Bachelor of Science (B.Sc.)}\n"
        "\\secondsupervisor{Prof. Dr. Zweit Gutachter}\n\\programme{").replace(
        "\\wordtarget{2000}", "\\wordtarget{12000}")
    empty = grp
    for line in ("\\subtitle{", "\\module{", "\\semester{", "\\supervisor{", "\\wordsontitle"):
        empty = re.sub(rf"^{re.escape(line)}.*\n", "", empty, flags=re.M)
    empty = empty.replace("\\date{1. März 2027}", "\\date{}").replace(
        "\\thesiskind{Selbstreflexion zur Ausarbeitung}", "\\thesiskind{}").replace("\\makedeclaration", "")
    files = {
        "full.tex": full,
        "five.tex": grp.replace(six, "").replace("\\supervisor{", "\\supervisor[Dozent/-in]{"),
        "empty.tex": empty,
        "over.tex": sem.replace("\\wordtarget{4000}", "\\wordtarget[tolerance=10]{20}"),
        # Above the target but within its tolerance (40 + 100 % = 80): no warning.
        "within.tex": sem.replace("\\wordtarget{4000}", "\\wordtarget[tolerance=100]{40}"),
    }
    failing = {
        "seven.tex": grp.replace(six, six + "\\addauthor[studentid=100007]{Gabi Grenze}\n"),
        "oldoption.tex": sem.replace("type=seminar,", "type=seminar, titlepage=exam,"),
        "email.tex": sem.replace("\\studentid{123456}\n", "\\studentid{123456}\n"
                                 "\\addauthor[studentid=100002, email=bea@example.org]{Bea Beispiel}\n"),
    }
    for name, text in {**files, **failing}.items():
        (tp / name).write_text(text, encoding="utf-8")
    # A thesis of three authors in English with the confidentiality clause and the declaration.
    meta = (tp / "metadata.tex").read_text(encoding="utf-8").replace(
        "\\studentid{123456}\n", "\\studentid{123456}\n\\addauthor[studentid=100002]{Bea Beispiel}\n"
        "\\addauthor{Chris Probe}\n\\degree{}\n").replace("% \\confidential", "\\confidential").replace(
        "% \\company", "\\company")
    (tp / "metadata.tex").write_text(meta, encoding="utf-8")
    (tp / "thesis.tex").write_text((tp / "thesis.tex").read_text(encoding="utf-8").replace(
        "type=bachelor,", "type=bachelor, language=english,").replace("% \\makedeclaration", "\\makedeclaration"),
        encoding="utf-8")
    mains = [*files, "thesis.tex"]
    with ThreadPoolExecutor(max_workers=3) as pool:
        res = dict(zip(mains, pool.map(lambda m: build(tp, m), mains)))
    for m in mains:
        log = (tp / m.replace(".tex", ".log")).read_text(encoding="utf-8", errors="replace") \
            if (tp / m.replace(".tex", ".log")).exists() else ""
        w = warnings_of(log)
        if m == "over.tex":
            # The only warning: the word count above the frame of \wordtarget (ADR-19).
            over = wordcount(tp / "over.aux")
            r.check("\\wordtarget: the build warns above the frame (target 20 + 10 %), no other warning",
                    res[m].returncode == 0 and len(w) == 1
                    and f"Class fom-latex Warning: {over} words of text, above the target" in w[0], " | ".join(w))
            continue
        if m == "within.tex":
            r.check("\\wordtarget: above the target but within the tolerance, the case holds (40 < n <= 80)",
                    40 < wordcount(tp / "within.aux") <= 80, f"{wordcount(tp / 'within.aux')}")
        r.check(f"title page variant {m} builds without warnings", res[m].returncode == 0 and not w,
                res[m].stdout[-300:] + " | ".join(w[:3]))
    for m, want in (("seven.tex", "7 authors, at most 6 fit on the title page"),
                    ("oldoption.tex", "Option titlepage=exam was removed in FOM-LaTeX 0.5.0"),
                    ("email.tex", "\\addauthor: key email was removed in FOM-LaTeX 0.5.0")):
        fr = subprocess.run(["lualatex", "-interaction=nonstopmode", m], cwd=tp, capture_output=True, text=True)
        flog = (tp / m.replace(".tex", ".log")).read_text(encoding="utf-8", errors="replace") \
            if (tp / m.replace(".tex", ".log")).exists() else ""
        r.check(f"{m}: stops with the error '{want}'", fr.returncode != 0 and f"! Class fom-latex Error: {want}"
                in flog, flog[-400:])

    # The fullest page: six authors, study centre, a title of two lines, degree and module, two examiners,
    # semester, date and word count on page 1; the gaps shrink, the order stays.
    fp = tp / "full.pdf"
    fl = layout_lines(fp, 1)
    ok, why = in_order(fl, ["Hochschulzentrum Musterstadt", "Selbstreflexion zur Ausarbeitung",
                            "zur Erlangung des Grades eines", "Bachelor of Science (B.Sc.)", "im Modul",
                            "Wissenschaftliches Arbeiten", "über das Thema", "Ein langer Titel", "braucht, um ganz zu passen",
                            "Untertitel der Ausarbeitung", "Eli Platzhalter",
                            "Betreuer/-in Prof. Dr. Vorname Nachname",
                            "Zweitgutachter/-in Prof. Dr. Zweit Gutachter", "Semester", "Abgabedatum",
                            f"Anzahl Wörter {wordcount(tp / 'full.aux')} (Vorgabe 12.000)"])
    r.check("title page with every field and six authors on one page, the contents on page II; "
            "the target with the thousands separator '12.000'",
            ok and flat(page_text(fp, 2)).strip().startswith("II Inhalts"), why + flat(page_text(fp, 2))[:60])
    fw = words(fp, 1)
    last_name = max((w[3] for w in fw if w[4] in ("Eli", "Fabi")), default=0.0)
    table_top = min((w[1] for w in fw if w[4] == "Betreuer/-in"), default=0.0)
    r.check("fullest title page: at least 0.5 cm between the last author and the table",
            last_name > 0 and table_top - last_name >= 0.5 * CM - 1, f"{last_name} {table_top}")

    # Five authors: the odd fifth one centred below the others; a free label of the supervisor.
    c5 = columns(tp / "five.pdf", GROUP[:5])
    r.check("five authors: two columns, the odd fifth one centred below",
            c5["Eli Platzhalter"][1] > c5["Chris Probe"][1] and near(c5["Eli Platzhalter"][0], mid, 1.0)
            and c5["Alex Muster"][0] < mid < c5["Bea Beispiel"][0], f"{c5}")
    l5 = layout_lines(tp / "five.pdf", 1)
    r.check("\\supervisor[Dozent/-in]{…}: the label replaces 'Betreuer/-in'",
            "Dozent/-in Prof. Dr. Vorname Nachname" in l5 and "Betreuer/-in" not in " ".join(l5), " | ".join(l5[-5:]))

    # Empty fields drop their lines (ADR-18, ADR-19), the table included.
    el = " ".join(layout_lines(tp / "empty.pdf", 1))
    gone = [s for s in ("Untertitel", "Selbstreflexion", "im Modul", "Wissenschaftliches Arbeiten", "Semester",
                        "Abgabedatum", "1. März 2027", "Betreuer", "Prof. Dr.", "Anzahl Wörter") if s in el]
    kept = [s for s in ("Titel der Ausarbeitung", "Fabi Vorlage", "im Studiengang Wirtschaftsinformatik",
                        "FOM Hochschule für Oekonomie & Management", "über das Thema") if s not in el]
    r.check("title page: no subtitle, kind, module, semester, date, supervisor or word count, no line for them",
            not gone and not kept, f"shown: {gone}, missing: {kept}")

    # A thesis (LF Anhang 4) in English, three authors, empty degree: two columns as well.
    tpdf = tp / "thesis.pdf"
    tl = layout_lines(tpdf, 1)
    ok, why = in_order(tl, ["Bachelor Thesis", "on the subject", "Titel der Arbeit: Untertitel der Arbeit", "by",
                            "Vorname Nachname", "Matriculation number 123456", "Chris Probe", "First examiner"])
    c3 = columns(tpdf, ["Chris Probe"])
    r.check("thesis title page, three authors: below 'by' two columns, the third centred, then the table",
            ok and any("Vorname Nachname" in ln and "Bea Beispiel" in ln for ln in tl)
            and near(c3["Chris Probe"][0], mid, 1.0), f"{why} {c3}")
    r.check("thesis title page: no student ID row in the table, no degree lines with an empty \\degree",
            not any(ln == "Matriculation number 123456" for ln in tl)
            and "to obtain the degree" not in " ".join(tl), " | ".join(tl[-6:]))
    pc = find_page(tpdf, "Confidentiality Clause The following")
    cl = layout_lines(tpdf, pc) if pc else []
    csigns = [ln.removeprefix("Musterstadt, 1. März 2027").strip() for ln in cl
              if ln.startswith("Musterstadt, 1. März 2027")]
    r.check("confidentiality clause of a group: one signature line per person, labels once (LF 1.3)",
            csigns == ["Vorname Nachname", "Bea Beispiel", "Chris Probe"]
            and "(Location, date) (genuine signature) (name)" in cl, " | ".join(cl[-6:]))
    tlast = page_count(tpdf)
    tdl = layout_lines(tpdf, tlast)
    r.check("declaration of three authors: plural, three signature lines, last page without number",
            "Hiermit versichern wir" in flat(page_text(tpdf, tlast))
            and sum(ln.startswith("Musterstadt, 1. März 2027") for ln in tdl) == 3
            and tdl[-1] == "Ort, Datum Unterschrift Name" and not header(tpdf, tlast), " | ".join(tdl[-6:]))
    r.check("PDF metadata of the thesis: the three authors",
            pdf_info(tpdf, "Author") == "Vorname Nachname, Bea Beispiel, Chris Probe", pdf_info(tpdf, "Author"))

    # ---- \wordtarget without \wordsontitle changes nothing in the PDF: the thesis byte for byte the same
    #      with and without it (fixed date, the same folder; against 0.4.0 compared in the same way, ADR-19).
    sd = work / "wordtarget-same"
    sd.mkdir()
    copy_template(sd)
    env = {**os.environ, "SOURCE_DATE_EPOCH": "1765000000", "FORCE_SOURCE_DATE": "1"}
    pdf = sd / "thesis.pdf"
    subprocess.run(["latexmk", "thesis.tex"], cwd=sd, env=env, capture_output=True)
    plain = pdf.read_bytes() if pdf.exists() else b""
    subprocess.run(["latexmk", "-C", "thesis.tex"], cwd=sd, capture_output=True)
    meta = sd / "metadata.tex"
    meta.write_text(meta.read_text(encoding="utf-8") + "\\wordtarget[tolerance=10, margin=3]{12000}\n",
                    encoding="utf-8")
    subprocess.run(["latexmk", "thesis.tex"], cwd=sd, env=env, capture_output=True)
    r.check("\\wordtarget without \\wordsontitle: the thesis byte-identical without it",
            bool(plain) and pdf.exists() and pdf.read_bytes() == plain)

    # ---- check-thesis.sh: \wordtarget is a frame, target ± tolerance (ADR-19). The word count of the
    #      seminar example stays; only the frame in the source changes (the script reads the last build).
    sw_ = wordcount(work / "seminar.aux")

    def zone(name: str, line: str) -> subprocess.CompletedProcess:
        (work / f"{name}.tex").write_text((work / "seminar.tex").read_text(encoding="utf-8").replace(
            "\\wordtarget{4000}", line), encoding="utf-8")
        for ext in ("aux", "log", "bbl"):
            shutil.copy2(work / f"seminar.{ext}", work / f"{name}.{ext}")
        return subprocess.run(["bash", "scripts/check-thesis.sh", f"{name}.tex"], cwd=work, capture_output=True,
                              text=True)

    def scope(out: str) -> list[str]:
        return [ln for ln in out.splitlines() if "Umfang:" in ln]

    def others_fail(out: str) -> list[str]:
        return [ln for ln in out.splitlines() if ln.startswith("❌") and "Umfang:" not in ln]

    w = sw_

    def frame(target: int, tol: int, margin: int) -> tuple[int, int, int]:
        """Lower and upper edge and warning zone in whole words, as the script computes them."""
        return target * (100 - tol) // 100, target * (100 + tol) // 100, target * margin // 100

    def find(want) -> tuple[int, int]:
        """A target and tolerance (margin 10) whose frame puts the count where <want> says."""
        for tol in range(0, 100):
            for target in range(max(w // 4, 1), 4 * w):
                if want(*frame(target, tol, 10)):
                    return target, tol
        return 0, 0

    lo_t, lo_tol = find(lambda lo, hi, nz: 0 < w - lo < nz and hi - w >= nz)   # near the lower edge
    up_t, up_tol = find(lambda lo, hi, nz: 0 < hi - w < nz and w - lo >= nz)   # near the upper edge
    # Exactly the warning zone away from an edge: inside, no warning ("less than margin %").
    lz_t, lz_tol = find(lambda lo, hi, nz: nz > 0 and w - lo == nz and hi - w > nz)
    uz_t, uz_tol = find(lambda lo, hi, nz: nz > 0 and hi - w == nz and w - lo > nz)
    in_t, in_tol = w, 50
    in_lo, in_hi, _ = frame(in_t, in_tol, 2)
    cases = [  # name, \wordtarget line, mark, text, exit code
        ("zone-below", f"\\wordtarget{{{w + 100}}}", "❌",
         f"Vorgabe {w + 100} (±0 %: {w + 100}–{w + 100}): 100 unter der Spanne", 1),
        # The edges: one word outside is an error, the edge itself is inside (near it, a warning).
        ("zone-below-edge", f"\\wordtarget{{{w + 1}}}", "❌", "1 unter der Spanne", 1),
        ("zone-above-edge", f"\\wordtarget{{{w - 1}}}", "❌", "1 über der Spanne", 1),
        ("zone-on-edge", f"\\wordtarget{{{w}}}", "⚠️",
         f"Vorgabe {w} (±0 %: {w}–{w}): nah am unteren Rand, Abstand 0 (Warnbereich 2 %)", 0),
        ("zone-lower-limit", f"\\wordtarget[tolerance={lz_tol}, margin=10]{{{lz_t}}}", "✅",
         f"im Rahmen, Abstand zum nächsten Rand {frame(lz_t, lz_tol, 10)[2]}", 0),
        ("zone-upper-limit", f"\\wordtarget[tolerance={uz_tol}, margin=10]{{{uz_t}}}", "✅",
         f"im Rahmen, Abstand zum nächsten Rand {frame(uz_t, uz_tol, 10)[2]}", 0),
        ("zone-above", f"\\wordtarget[tolerance=10]{{{w - 20}}}", "❌",
         f"(±10 %: {frame(w - 20, 10, 2)[0]}–{frame(w - 20, 10, 2)[1]}): {w - frame(w - 20, 10, 2)[1]} über der "
         "Spanne", 1),
        ("zone-inside", f"\\wordtarget[tolerance={in_tol}]{{{in_t}}}", "✅",
         f"(±{in_tol} %: {in_lo}–{in_hi}): im Rahmen, Abstand zum nächsten Rand {min(w - in_lo, in_hi - w)}", 0),
        ("zone-lower", f"\\wordtarget[tolerance={lo_tol}, margin=10]{{{lo_t}}}", "⚠️",
         f"nah am unteren Rand, Abstand {w - frame(lo_t, lo_tol, 10)[0]} (Warnbereich 10 %)", 0),
        ("zone-upper", f"\\wordtarget[tolerance={up_tol}, margin=10]{{{up_t}}}", "⚠️",
         f"nah am oberen Rand, Abstand {frame(up_t, up_tol, 10)[1] - w} (Warnbereich 10 %)", 0),
    ]
    # The default warning zone of 2 %: the lower edge one word below the count, a target of 100 words or more.
    dflt = next(((t, tol) for tol in range(1, 100) for t in range(100, 100 * w)
                 if frame(t, tol, 2)[0] == w - 1 and frame(t, tol, 2)[2] >= 2 and frame(t, tol, 2)[1] - w >= 2), None)
    r.check("check-thesis.sh: targets for every zone found",
            lo_t > 0 and up_t > 0 and lz_t > 0 and uz_t > 0 and dflt is not None,
            f"{lo_t} {up_t} {lz_t} {uz_t} {dflt}")
    if dflt:
        cases.append(("zone-default", f"\\wordtarget[tolerance={dflt[1]}]{{{dflt[0]}}}", "⚠️",
                      "nah am unteren Rand, Abstand 1 (Warnbereich 2 %)", 0))
    posix_env = {**os.environ, "PATH": f"{work / 'posix-bin'}:{os.environ['PATH']}"}
    # Check 9 counts every class citation command, each [page]{key} pair of \\citecfs once, \\citelaw, and
    # the biblatex commands with their postnote (B-5): 15 citations, 9 with a page (tests/fixtures/citecount*)
    for f in ("citecount.tex", "citecount-text.tex"):
        shutil.copy2(FIXTURES / f, work / f)
    for ext in ("aux", "log", "bbl"):
        shutil.copy2(work / f"seminar.{ext}", work / f"citecount.{ext}")
    cc_out = [subprocess.run(["bash", "scripts/check-thesis.sh", "citecount.tex"], cwd=work, capture_output=True,
                             text=True, **kw) for kw in ({}, {"env": posix_env})]
    r.check("check-thesis.sh check 9: all class citation commands and multi-source pairs counted (B-5)",
            "Zitate mit Seitenangabe: 9 von 15 " in cc_out[0].stdout, cc_out[0].stdout[-400:])
    r.check("check-thesis.sh check 9: same count with BusyBox tools (B-5, T-9)",
            cc_out[1].stdout == cc_out[0].stdout and not cc_out[1].stderr, (cc_out[1].stderr or cc_out[1].stdout)[-300:])
    for name, line, mark, text, rc in cases:
        out = zone(name, line)
        px = subprocess.run(["bash", "scripts/check-thesis.sh", f"{name}.tex"], cwd=work, capture_output=True,
                            text=True, env=posix_env)
        r.check(f"check-thesis.sh {line}: same report with BusyBox tools (macOS, T-9)",
                (work / "posix-bin").is_dir() and px.returncode == out.returncode and px.stdout == out.stdout
                and not px.stderr, (px.stderr or px.stdout)[-300:])
        sc = scope(out.stdout)
        r.check(f"check-thesis.sh {line}: {mark} '{text}' (exit code {rc})",
                out.returncode == rc and len(sc) == 1 and text in sc[0]
                and re.match(rf"{mark}\s+Umfang: {w} Wörter Text, Vorgabe ", sc[0]) is not None
                and not others_fail(out.stdout),
                f"rc={out.returncode} {sc} {others_fail(out.stdout)}")
    out = zone("zone-hint", "\\wordtarget{4000}")
    r.check("check-thesis.sh without tolerance: a hint that the guides name none (default 0 %)",
            "ℹ️  Die Leitfäden nennen keinen Puffer (Vorgabe 0 %)" in out.stdout, out.stdout[:400])


with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp) / "t"
    work.mkdir()
    copy_template(work)
    res = build(work)
    r.check("examples build (latexmk, LuaLaTeX + biber)", res.returncode == 0, res.stdout[-400:])
    # B-12: the first run asks biber for every list the class may print, so biber runs once.
    runs = res.stdout + res.stderr
    r.check("examples: one biber run each from a clean folder (B-12)",
            all(f"Run number 1 of rule 'biber {n}'" in runs and f"Run number 2 of rule 'biber {n}'" not in runs
                for n in ("thesis", "seminar", "expose", "group")),
            " | ".join(re.findall(r"Run number \d+ of rule 'biber \w+'", runs)))
    thesis, seminar, expose = work / "thesis.pdf", work / "seminar.pdf", work / "expose.pdf"
    for name in ("thesis", "seminar", "expose", "group"):
        log = (work / f"{name}.log").read_text(encoding="utf-8", errors="replace")
        w = warnings_of(log)
        r.check(f"{name}: no warnings in the log", not w, " | ".join(w[:3]))
        r.check(f"{name}: no missing glyphs", "Missing character" not in log)

    fonts = subprocess.run(["pdffonts", str(thesis)], capture_output=True, text=True).stdout
    body = [ln for ln in fonts.splitlines() if re.search(r"TimesNewRoman|Tinos", ln)]
    r.check("body font Times New Roman or the metric-identical Tinos (LF 1.2 (2a))", bool(body))
    not_embedded = [ln for ln in fonts.splitlines()[2:] if ln.split()[-5] != "yes"]
    r.check("all fonts embedded (ITM 5.1)", not not_embedded, " | ".join(not_embedded[:2]))

    # ---- Page and text area
    info = subprocess.run(["pdfinfo", str(thesis)], capture_output=True, text=True).stdout
    m = re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", info)
    r.check("A4 portrait (LF 1.2 (1))", m and near(float(m.group(1)), PAGE_W, 0.5)
            and near(float(m.group(2)), PAGE_H, 0.5))
    p_intro = find_page(thesis, "Platzhaltertext: Die Einleitung")
    pw = words(thesis, p_intro)
    body_words = [w for w in pw if w[1] > TOP - 10]
    lefts = sorted({round(w[0], 2) for w in body_words})
    r.check("text starts 4 cm from the left edge (LF 1.2 (9))", bool(lefts) and near(lefts[0], LEFT, 0.5),
            f"{lefts[:1]}")
    rights = [w[2] for w in body_words if w[1] < 600]
    r.check("justified text ends 2 cm from the right edge (LF 1.2 (3), (9))",
            bool(rights) and near(max(rights), RIGHT, 0.5), f"{max(rights) if rights else None}")
    # line pitch: 1.5 lines of Times New Roman 12 pt in Word = 20.7 bp
    pg = find_page(thesis, "Platzhaltertext. Ein längeres wörtliches Zitat")
    pgw = words(thesis, pg)
    y0 = next((w[1] for w in pgw if w[4] == "längeres"), 0)  # first line of a two-line paragraph
    ys = sorted({round(w[1], 2) for w in pgw if y0 - 1 < w[1] < y0 + 30})
    r.check("body line pitch 20.7 bp = 1.5 lines at 12 pt (LF 1.2 (2a), Word)",
            len(ys) >= 2 and near(ys[1] - ys[0], 20.7, 0.05), f"{ys[:3]}")

    # ---- Page numbers
    hd = header(thesis, p_intro)
    r.check("text starts on Arabic page 1 (LF 1.2 (10))", [w[4] for w in hd] == ["1"], f"{hd}")
    if hd:
        x = (hd[0][0] + hd[0][2]) / 2
        r.check("page number centred over the text (Word: header, centred)",
                near(x, (LEFT + RIGHT) / 2, 0.5), f"{x:.2f}")
        r.check("page number baseline 2 cm + 11.34 bp from the top edge, as in Word (ADR-9)",
                near(hd[0][1] + ASCENT_BOX_12, 2 * CM + 11.34, 0.3), f"{hd[0][1]:.2f}")
    r.check("title page counts as I but shows no number (LF 1.2 (10))", not header(thesis, 1))
    r.check("table of contents on page II (LF 1.2 (10))", [w[4] for w in header(thesis, 2)] == ["II"]
            and "Inhaltsverzeichnis" in page_text(thesis, 2))
    p_lit = find_page(thesis, "Literaturverzeichnis Autor", p_intro)
    r.check("bibliography continues the Arabic numbers (Word)",
            p_lit and [w[4] for w in header(thesis, p_lit)] == [str(p_lit - p_intro + 1)])

    # ---- Headings: 12 pt bold, number at the margin, text at 1.5 cm (Word)
    num = [w for w in pw if w[4] == "1.1"]
    title = [w for w in pw if w[4] == "Problemstellung" and num and near(w[1], num[0][1], 0.5)]
    r.check("heading number at the margin, heading text at 1.5 cm (Word: hanging 851 twips)",
            bool(num and title) and near(num[0][0], LEFT, 0.5) and near(title[0][0], LEFT + 1.5 * CM, 0.5))

    # ---- Order of the parts (LF 1.1)
    toc = flat(page_text(thesis, 2) + page_text(thesis, 3))
    order = ["Abbildungsverzeichnis", "Tabellenverzeichnis", "Abkürzungsverzeichnis",
             "Formel- und Symbolverzeichnis", "1 Einleitung", "Anhang", "Literaturverzeichnis",
             "Rechtsprechungsverzeichnis", "Quellenverzeichnis", "KI-Hilfsmittelverzeichnis"]
    pos = [toc.find(s) for s in order]
    r.check("order: lists (formulas and symbols after abbreviations), text, appendix, bibliography, "
            "court decisions, other sources, AI tools list (LF 1.1)",
            all(p >= 0 for p in pos) and pos == sorted(pos), f"{list(zip(order, pos))}")
    r.check("contents list the appendix parts 'Anhang I: …' (LF 2.8)",
            "Anhang I: Fragebogen" in toc and "Anhang II: Interviewleitfaden" in toc)
    r.check("Internet sources are not in the contents (LF 2.6, footnote 45)", "Internetquellen" not in toc)
    tw = words(thesis, 2) + words(thesis, 3)
    # "Anhang" itself at the margin; its parts "Anhang I: …" are indented one level.
    back = [w for w in tw if w[4] in ("Literaturverzeichnis", "KI-Hilfsmittelverzeichnis")]
    back += sorted((w for w in tw if w[4].startswith("Anhang")), key=lambda w: w[0])[:1]
    r.check("parts after the text unnumbered in the contents of a thesis (LF 1.1)",
            len(back) == 3 and all(near(w[0], LEFT, 0.5) for w in back), f"{back}")
    r.check("dot leaders without gaps, full stops 3 bp apart as in Word (LF, Muster Seminararbeit, ADR-9)",
            re.search(r"\.{20,}", page_text(thesis, 2)) is not None, page_text(thesis, 2)[:120])
    r.check("general example without the ITM parts: no glossary, algorithms or source code lists",
            not any(s in toc for s in ("Glossar", "Algorithmenverzeichnis", "Quelltextverzeichnis")))
    lof = flat(page_text(thesis, find_page(thesis, "Abbildungsverzeichnis Abbildung 1")))
    r.check("list of figures 'Abbildung 1: Title … page' (LF 2.3)",
            re.search(r"Abbildung 1: Beispielhafter Geschäftsprozess ?\.{3,} ?\d", lof) is not None, lof[:120])
    abbr = flat(page_text(thesis, find_page(thesis, "Abkürzungsverzeichnis ERP")))
    r.check("list of abbreviations in two columns, alphabetical (LF 2.4)",
            "ERP Enterprise Resource Planning KI künstliche Intelligenz KMU" in abbr, abbr[:120])

    # ---- Citations, Chicago style: wording of the guide (LF 3.2, 2.6)
    allt = flat(subprocess.run(["pdftotext", str(thesis), "-"], capture_output=True, text=True).stdout)
    r.check("footnote 'Vgl. Theisen, M. R., Wissenschaftliches Arbeiten, 2021, S. 179–193.' (LF 3.2)",
            "Vgl. Theisen, M. R., Wissenschaftliches Arbeiten, 2021, S. 179–193." in allt)
    r.check("direct quotation without 'Vgl.' (LF 3.2)",
            re.search(r"(?<!Vgl\. )Theisen, M\. R\., Wissenschaftliches Arbeiten, 2021, S\. 187\.", allt)
            is not None)
    r.check("'S. dazu' and 'ff.' (LF 3.2)", "S. dazu Mustermann, D., Finanzinvestitionen, 2019, S. 438 ff." in allt)
    r.check("three authors: 'Beispiel, A. et al.' and 'f.' (LF 3.2)",
            "Vgl. Beispiel, A. et al., Geschäftsprozesse, 2020, S. 45 f." in allt)
    r.check("several sources separated by ';' (LF 3.2)",
            "Vgl. Autor, B., Bewertung, 2012, S. 280; Probe, C., Prozessmodelle, 2018, S. 105." in allt)
    r.check("Internet source without a year: 'o. J.' (LF 3.2)", "Vgl. Beispielverein e. V., Fragen, o. J." in allt)
    r.check("source below a figure 'Quelle: In Anlehnung an …' (LF 2.3)",
            "Quelle: In Anlehnung an Probe, C., Prozessmodelle, 2018, S. 105" in allt)
    r.check("AI tool in a footnote 'ChatGPT, Version 3.5, Zugriff am 01.11.2023.' (LF 1.6)",
            "ChatGPT, Version 3.5, Zugriff am 01.11.2023." in allt)
    # Court decisions, laws and other sources (LF 2.7)
    r.check("court decision in the footnote 'Vgl. BVerfG, Beschl. v. 01.03.1979, 1 BvR 532/77, BVerfGE 50, "
            "290–381 = DB 32 (1979), S. 593–605.' (LF 2.7)",
            "Vgl. BVerfG, Beschl. v. 01.03.1979, 1 BvR 532/77, BVerfGE 50, 290–381 = DB 32 (1979), S. 593–605."
            in allt)
    r.check("law cited in the text, not in a footnote: 'regelt § 16 UrhG.' (LF 2.7)",
            "Das Vervielfältigungsrecht regelt § 16 UrhG. Normen" in allt and "Vgl. UrhG" not in allt)
    r.check("standard in the footnote 'Vgl. DIN 16511, Korrekturzeichen, 1966.' (LF 2.7)",
            "Vgl. DIN 16511, Korrekturzeichen, 1966." in allt)
    r.check("interview 'Vgl. Zünd, A., Konzern, 2012, im Anhang Nr. 2, S. 67.' (LF 2.6)",
            "Vgl. Zünd, A., Konzern, 2012, im Anhang Nr. 2, S. 67." in allt)
    p_jur = find_page(thesis, "Rechtsprechungsverzeichnis BVerfG", p_intro)
    jur = flat(page_text(thesis, p_jur)) if p_jur else ""
    r.check("register of court decisions, entry without full stop (LF 2.7)",
            "Rechtsprechungsverzeichnis BVerfG, Beschl. v. 01.03.1979, 1 BvR 532/77, BVerfGE 50, 290–381 = DB 32 "
            "(1979), S. 593–605 " in jur + " ", jur[:200])
    p_src = find_page(thesis, "Quellenverzeichnis DIN", p_intro)
    srcs = flat(page_text(thesis, p_src)) if p_src else ""
    expected_sources = [
        "DIN 16511 (Korrekturzeichen, 1966): Korrekturzeichen, Ausgabe 1966-01",
        "Gesetz über Urheberrechte und verwandte Schutzrechte – Urheberrechtsgesetz (UrhG) vom 09.09.1965 "
        "(BGBl I, 1273) zuletzt geändert durch Gesetz vom 22.12.2011 (BGBl I, S. 3044)",
        "Zentralarchiv Köln (Bergbau, 1700): Bergbausachen, Grossheim, Nr. 20, 1700–1750",
        "Zünd, André (Konzern, 2012): Konzerne heute, Interview vom 03. März 2012 in Zürich [Manuskript, 55 S.]"]
    r.check("Quellenverzeichnis: standard, law, archive, interview in the wording of LF 2.7, alphabetical, "
            "without full stop, place or year at the end",
            srcs.strip().endswith("Quellenverzeichnis " + " ".join(expected_sources)), srcs[:500])
    jfonts = subprocess.run(["pdffonts", "-f", str(p_jur), "-l", str(p_jur), str(thesis)],
                            capture_output=True, text=True).stdout if p_jur else ""
    r.check("court and law names in italics, like authors (LF 2.7 examples)",
            re.search(r"(TimesNewRomanPS-ItalicMT|Tinos-Italic)", jfonts) is not None)
    litpages = flat(" ".join(page_text(thesis, p) for p in range(p_lit, p_jur))) if p_jur else ""
    r.check("court decisions and other sources are not in the bibliography (LF 2.6, 2.7)",
            bool(litpages) and not any(s in litpages for s in ("BVerfG", "Korrekturzeichen", "Zünd", "UrhG")),
            litpages[-200:])

    lit = flat(page_text(thesis, p_lit) + page_text(thesis, p_lit + 1))
    r.check("book: 'Theisen, Manuel René (Wissenschaftliches Arbeiten, 2021): …, 18. Aufl., München: "
            "Vahlen, 2021' without full stop (LF 2.6)",
            "Theisen, Manuel René (Wissenschaftliches Arbeiten, 2021): Wissenschaftliches Arbeiten – "
            "Erfolgreich bei Bachelor- und Masterarbeiten, 18. Aufl., München: Vahlen, 2021 " in lit + " ",
            lit[-400:])
    r.check("contribution: 'in: Herausgeber, Heinz, Zweit, Friedrich (Hrsg.), Investment Banking, 2012, "
            "S. 277–294' (LF 2.6)",
            "in: Herausgeber, Heinz, Zweit, Friedrich (Hrsg.), Investment Banking, 2012, S. 277–294" in lit)
    r.check("the edited volume is listed, too (LF 2.6)",
            "Herausgeber, Heinz, Zweit, Friedrich (Hrsg.) (Investment Banking, 2012)" in lit)
    r.check("article: 'in: Zeitschrift …, 70 (2018), Nr. 4, S. 101–118' (LF 2.6)",
            "in: Zeitschrift für Beispielforschung, 70 (2018), Nr. 4, S. 101–118" in lit)
    r.check("Internet sources listed separately at the end (LF 2.6)",
            lit.find("Internetquellen") > lit.find("Theisen"))
    r.check("Internet source 'https://… (2015-09-30) [Zugriff 2021-03-17]' (LF 2.6, B-10)",
            "Muster, Erika (Zitierweise, 2015): Beispielseite zur Zitierweise, https://example.org/zitierweise "
            "(2015-09-30) [Zugriff 2021-03-17]" in lit)
    r.check("Internet source without a date '(Fragen, o. J.) … (keine Datumsangabe)' (LF 2.6)",
            "Beispielverein e. V. (Fragen, o. J.): Häufige Fragen, https://example.org/faq "
            "(keine Datumsangabe) [Zugriff 2024-01-15]" in lit)
    # The guide's "<URL>" is a placeholder: no angle bracket around an address (B-10).
    brackets = re.findall(r"<\s*https?:|https?://\S*>", lit)
    r.check("bibliography: no '<' before and no '>' after a URL (LF 2.6 placeholder, B-10)",
            "https://example.org/zitierweise" in lit and not brackets, f"{brackets[:3]}")
    lw = words(thesis, find_page(thesis, "Theisen, Manuel René", p_lit))
    name = [w for w in lw if w[4] == "Theisen,"]
    cont = [w for w in lw if w[4] == "Erfolgreich"]
    line2 = [w[0] for w in lw if cont and near(w[1], cont[0][1], 0.5)]
    r.check("bibliography: hanging indent 1 cm (LF 2.6)",
            bool(name and line2) and near(name[0][0], LEFT, 0.5) and near(min(line2), LEFT + CM, 0.5),
            f"{line2[:2]}")
    lines = sorted({round(w[1], 2) for w in lw if w[4] in ("Theisen,", "Erfolgreich")})
    r.check("bibliography: single line spacing, 13.8 bp (LF 2.6)",
            len(lines) == 2 and near(lines[1] - lines[0], 13.8, 0.05), f"{lines}")
    # Distances measured in LF Anhang 12 (Word): the first entry 20.7 + 6 bp below the heading's baseline,
    # 13.8 + 6 + 26.7 bp from the last line of A to the first line of B (ADR-9).
    bw = words(thesis, p_lit)
    first_entry = min((w for w in bw if w[1] > TOP and w[0] < LEFT + 1 and w[4] != "Literaturverzeichnis"),
                      key=lambda w: w[1], default=None)
    r.check("bibliography: first entry 26.7 bp below the heading, as in Word (LF Anhang 12, ADR-9)",
            first_entry is not None and near(first_entry[1] + ASCENT_BOX_12, TOP + 11.34 + 26.7, 0.3),
            f"{first_entry}")
    b_word = next((w for w in bw if w[4] == "Beispiel," and near(w[0], LEFT, 0.5)), None)
    above = max((w[1] for w in bw if b_word and w[1] < b_word[1] - 1 and w[1] > TOP), default=None)
    r.check("bibliography: 6 + 26.7 bp more where the initial letter changes (LF 2.6, Anhang 12, ADR-9)",
            b_word is not None and above is not None and near(b_word[1] - above, 13.8 + 32.7, 0.3),
            f"{b_word} {above}")
    p_net = find_page(thesis, "Internetquellen Beispielverein", p_lit)
    nw = words(thesis, p_net) if p_net else []
    n_head = next((w for w in nw if w[4] == "Internetquellen"), None)
    n_first = next((w for w in nw if w[4] == "Beispielverein" and near(w[0], LEFT, 0.5)), None)
    r.check("Internet sources: first entry 26.7 bp below their heading, no letter gap (LF Anhang 12, ADR-9)",
            n_head is not None and n_first is not None and near(n_first[1] - n_head[1], 26.7, 0.6),
            f"{n_head} {n_first}")
    p_ai = find_page(thesis, "KI-Hilfsmittelverzeichnis ChatGPT", p_lit)
    ai_first = next((w for w in words(thesis, p_ai) if w[4] == "ChatGPT,"), None) if p_ai else None
    r.check("AI tools list: first entry 26.7 bp below the heading (ADR-9)",
            ai_first is not None and near(ai_first[1] + ASCENT_BOX_12, TOP + 11.34 + 26.7, 0.3), f"{ai_first}")

    # ---- Figure: caption above, source below (LF 2.3)
    pf = find_page(thesis, "Abbildung 1: Beispielhafter", p_intro)
    fw = words(thesis, pf)
    cap = [w for w in fw if w[4] == "Beispielhafter"]
    src = [w for w in fw if w[4] == "Quelle:"]
    r.check("figure caption above the figure, source below (LF 2.3)",
            bool(cap and src) and cap[0][1] < src[0][1])
    lab = [w for w in fw if w[4] == "Abbildung" and cap and near(w[1], cap[0][1], 0.5)]
    r.check("caption left-aligned at the margin (LF 1.2 (8))", bool(lab) and near(lab[0][0], LEFT, 0.5))
    capfonts = subprocess.run(["pdffonts", "-f", str(pf), "-l", str(pf), str(thesis)],
                              capture_output=True, text=True).stdout
    r.check("caption bold (LF 1.2 (8))", re.search(r"(TimesNewRomanPS-BoldMT|Tinos-Bold)", capfonts) is not None)

    # ---- Formulas in the example (LF 2.5)
    pfo = find_page(thesis, "Formel 1: Kapitalwert einer Investition", p_intro)
    fot = flat(page_text(thesis, pfo))
    r.check("formula caption 'Formel 1: Title' with a source below (LF 2.5)",
            pfo > 0 and re.search(r"Formel 1: Kapitalwert einer Investition .*\(1\) .*\(1a\) .*"
                                  r"Quelle: In Anlehnung an Mustermann, D\., Finanzinvestitionen, 2019, S\. 440",
                                  fot) is not None, fot[:300])
    r.check("a transformation gets the number with a letter, '(1a)' (LF 2.5)", "hier (1a)." in fot)
    p_f2 = find_page(thesis, "Formel 2: Zinsfaktor", pfo) if pfo else 0
    f2t = flat(page_text(thesis, p_f2)) if p_f2 else ""
    r.check("formulas numbered through the work: the next formula is 'Formel 2' with '(2)' (LF 2.5)",
            re.search(r"Formel 2: Zinsfaktor .*\(2\) .*Quelle: Eigene Darstellung", f2t) is not None, f2t[:300])
    p_fl = find_page(thesis, "Formel- und Symbolverzeichnis Formel 1")
    fl = flat(page_text(thesis, p_fl)) if p_fl else ""
    entry = line_of(thesis, p_fl, "Kapitalwert") if p_fl else ""
    r.check("list of formulas 'Formel 1: Title … page' (LF 2.5)",
            re.fullmatch(rf"Formel 1: Kapitalwert einer Investition ?\.{{3,}} ?{pfo - p_intro + 1}", entry) is not None,
            entry)
    r.check("list of symbols: symbol and explanation (LF 2.5)", "Kapitalwert" in fl
            and "Einzahlungsüberschuss im Jahr" in fl and re.search(r"[IVX]+", " ".join(
                w[4] for w in header(thesis, p_fl))) is not None, fl[:300])

    # ---- Footnotes: 10 pt, single line spacing (LF 1.2 (2c))
    fn = [w for w in words(thesis, p_intro) if w[4] == "Vgl."]
    r.check("footnote text 10 pt (LF 1.2 (2c))", bool(fn) and near(fn[0][3] - fn[0][1], 10.92 * 10 / 12, 0.15),
            f"{fn[:1]}")
    fpage = find_page(thesis, "Vgl. Autor, B., Bewertung")
    fys = sorted({round(w[1], 2) for w in words(thesis, fpage) if w[1] > 650 and w[4] == "Vgl."})
    r.check("footnotes single-spaced 11.5 bp, numbered through (LF 1.2 (2c), (7))",
            len(fys) >= 2 and min(b - a for a, b in zip(fys, fys[1:])) >= 11.4, f"{fys}")
    marks = [w[4] for w in words(thesis, p_intro) if w[1] > 650 and near(w[0], LEFT, 0.5) and w[4].isdigit()]
    r.check("footnote numbers run through the chapters, marks at the margin (LF 1.2 (7))",
            marks == [str(i) for i in range(1, len(marks) + 1)] and len(marks) >= 5, f"{marks}")

    # ---- Title pages
    t1 = flat(page_text(thesis, 1))
    r.check("thesis title page: FOM, kind, degree, title (LF Anhang 4)",
            all(s in t1 for s in ("FOM Hochschule für Oekonomie & Management", "Bachelor-Thesis",
                                  "zur Erlangung des Grades eines", "Bachelor of Science (B.Sc.)",
                                  "über das Thema", "Erstgutachter/-in", "Matrikelnummer", "Abgabedatum")))
    r.check("logo without the mark 'LaTeX-Vorlage inoffiziell' in a student's paper (B-3)",
            "Vorlage" not in t1 and "inoffiziell" not in t1, t1[:200])
    tlog = (work / "thesis.log").read_text(encoding="utf-8", errors="replace")
    r.check("the FOM logo stays on the title page without the mark", "fom-logo.pdf" in tlog)
    # One design (ADR-19): seminar and thesis put the logo, the university, the study centre and the kind
    # of work at the same height.
    def tops(pdf: Path, ws: tuple[str, ...]) -> list[float | None]:
        pw_ = words(pdf, 1)
        return [next((w[1] for w in pw_ if w[4] == x), None) for x in ws]
    st = tops(seminar, ("FOM", "Hochschulzentrum", "Seminararbeit"))
    tt = tops(thesis, ("FOM", "Hochschulzentrum", "Bachelor-Thesis"))
    r.check("seminar and thesis title page: university, study centre and kind of work at the same height",
            None not in st + tt and all(near(a, b, 0.1) for a, b in zip(st, tt)), f"{st} {tt}")

    # ---- Exposé (module "Exposé", ADR-11)
    e1 = flat(page_text(expose, 1))
    for text in ("Titel der Bachelor-Thesis: Untertitel", "Matrikelnummer: 123456",
                 "Exposé zur Bachelor-Thesis als Prüfungsleistung im Rahmen des Moduls Exposé",
                 "zur Erlangung des akademischen Grades Bachelor of Science (B.Sc.)",
                 "im Studiengang Wirtschaftsinformatik", "der FOM Hochschule für Oekonomie & Management",
                 "vorgelegt bei Prof. Dr. Vorname Nachname"):
        r.check(f"exposé title page: '{text}'", text in e1, e1[:300])
    r.check("exposé title page without page number (LF 1.2 (10))", not header(expose, 1),
            f"{header(expose, 1)}")
    etoc = flat(page_text(expose, 2))
    eorder = ["Tabellenverzeichnis", "1 Problemstellung, Forschungsfrage und Zielsetzung",
              "2 Theoretischer Hintergrund und Forschungsstand", "3 Methodisches Vorgehen",
              "4 Vorläufige Gliederung der Thesis", "5 Zeitplan", "6 Literaturverzeichnis",
              "7 Internetquellen", "8 KI-Hilfsmittelverzeichnis", "9 Eigenständigkeitserklärung"]
    epos = [m.start() if (m := re.search(re.escape(s) + r" ?\.", etoc)) else -1 for s in eorder]
    r.check("exposé contents: lists, chapters 1-5, then bibliography, Internet sources, AI tools list "
            "and declaration as chapters 6-9 (ADR-11)",
            all(p >= 0 for p in epos) and epos == sorted(epos), f"{list(zip(eorder, epos))} {etoc[:400]}")
    elot = flat(page_text(expose, find_page(expose, "Tabellenverzeichnis Tabelle 1")))
    r.check("exposé: list of tables with the schedule 'Tabelle 1: Zeitplan der Bachelor-Thesis'",
            re.search(r"Tabelle 1: Zeitplan der Bachelor-Thesis ?\.{3,} ?\d", elot) is not None, elot[:200])
    p_zp = find_page(expose, "5 Zeitplan", 3)
    zp = flat(page_text(expose, p_zp)) if p_zp else ""
    r.check("exposé: schedule as a table with caption above and source below (LF 2.3)",
            "Tabelle 1: Zeitplan der Bachelor-Thesis" in zp and "Quelle: Eigene Darstellung" in zp
            and zp.find("Tabelle 1:") < zp.find("Literaturrecherche") < zp.find("Quelle:"), zp[:300])
    p_net = find_page(expose, "7 Internetquellen", 3)
    r.check("exposé: Internet sources on their own as chapter 7 (ADR-11)",
            p_net > 0 and "Muster" in flat(page_text(expose, p_net)), f"{p_net}")
    p_decl = find_page(expose, "9 Eigenständigkeitserklärung", 3)
    r.check("exposé: declaration last, numbered, with page number (ADR-11)",
            p_decl == page_count(expose) and bool(header(expose, p_decl)), f"{p_decl} {page_count(expose)}")

    # ---- check-thesis.sh on the examples
    chk = subprocess.run(["bash", "scripts/check-thesis.sh"], cwd=work, capture_output=True, text=True)
    r.check("check-thesis.sh fails on the placeholder thesis (scope)", chk.returncode == 1
            and "❌ Umfang: " in chk.stdout, chk.stdout[-300:])
    for line in ("✅ Jede Quelle hat ein Stichwort", "✅ Nach jeder Überschrift", "✅ Keine Abbildung",
                 "✅ Jede unterteilte", "✅ Jede Abbildung, Tabelle und Formel hat eine Quellenzeile",
                 "✅ Jede abgesetzte Formel steht im Formelblock", "✅ KI-Hilfsmittel"):
        r.check(f"check-thesis.sh on the example: {line}", line in chk.stdout, chk.stdout[-500:])
    # The placeholder texts of seminar, exposé and group paper are far below their targets: the scope
    # fails (ADR-19), every other check passes.
    def only_scope_fails(out: str) -> bool:
        failed = [ln for ln in out.splitlines() if ln.startswith("❌")]
        return len(failed) == 1 and failed[0].startswith("❌ Umfang: ")

    chk = subprocess.run(["bash", "scripts/check-thesis.sh", "seminar.tex"], cwd=work,
                         capture_output=True, text=True)
    r.check("check-thesis.sh on the seminar example: only the scope fails, words and target "
            "'Vorgabe 4000 (±0 %: 4000–4000)'",
            chk.returncode == 1 and only_scope_fails(chk.stdout)
            and re.search(r"❌ Umfang: \d+ Wörter Text, Vorgabe 4000 \(±0 %: 4000–4000\): \d+ unter der Spanne",
                          chk.stdout) is not None, chk.stdout[-500:])
    chk = subprocess.run(["bash", "scripts/check-thesis.sh", "expose.tex"], cwd=work,
                         capture_output=True, text=True)
    r.check("check-thesis.sh on the exposé example: only the scope fails, the frame ±15 % of the module "
            "(ADR-11) as the default of type=expose",
            chk.returncode == 1 and only_scope_fails(chk.stdout) and "type=expose" in chk.stdout
            and re.search(r"Umfang: \d+ Wörter Text, Vorgabe 1500 \(±15 %: 1275–1725\)", chk.stdout) is not None
            and "nennen keinen Puffer" not in chk.stdout, chk.stdout[:400])
    chk = subprocess.run(["bash", "scripts/check-thesis.sh", "group.tex"], cwd=work,
                         capture_output=True, text=True)
    r.check("check-thesis.sh on the group example: reads its seven text files, only the scope fails (ADR-19)",
            chk.returncode == 1 and only_scope_fails(chk.stdout) and "7 Textdatei(en)" in chk.stdout,
            chk.stdout[-500:])

    # ---- check-thesis.sh with POSIX tools only (macOS, T-9): BusyBox grep, sed, awk and paste know
    # neither grep -P nor GNU options; every example must give the same report as with GNU tools.
    posix_bin = work / "posix-bin"
    posix_bin.mkdir()
    busybox = shutil.which("busybox")
    for tool in ("grep", "sed", "awk", "paste", "cut", "sort", "uniq", "tail", "cat", "basename", "dirname"):
        os.symlink(busybox, posix_bin / tool)
    posix_env = {**os.environ, "PATH": f"{posix_bin}:{os.environ['PATH']}"}
    for main in ("thesis.tex", "seminar.tex", "expose.tex", "group.tex"):
        gnu = subprocess.run(["bash", "scripts/check-thesis.sh", main], cwd=work, capture_output=True, text=True)
        posix = subprocess.run(["bash", "scripts/check-thesis.sh", main], cwd=work, capture_output=True,
                               text=True, env=posix_env)
        r.check(f"check-thesis.sh {main}: same report with BusyBox tools as with GNU tools (macOS, T-9)",
                posix.returncode == gnu.returncode and posix.stdout == gnu.stdout and not posix.stderr,
                (posix.stderr or posix.stdout)[-400:])

    # A main file without text files (no \input after \mainmatter): the checks read nothing, not
    # standard input; bash 3.2 also stops at an empty array under set -u (T-9).
    inline = re.sub(r"\\input\{seminar/[^}]+\}\n", "", (work / "seminar.tex").read_text(encoding="utf-8"))
    (work / "inline.tex").write_text(inline, encoding="utf-8")
    for ext in ("aux", "log", "bbl"):
        shutil.copy2(work / f"seminar.{ext}", work / f"inline.{ext}")
    chk = subprocess.run(["bash", "scripts/check-thesis.sh", "inline.tex"], cwd=work, capture_output=True,
                         text=True, input="\\chapter{A}\n\\section{B}\n", timeout=120)
    r.check("check-thesis.sh without text files reads no standard input (T-9)",
            only_scope_fails(chk.stdout) and "0 Textdatei(en)" in chk.stdout, chk.stdout[-300:])

    # ---- check-thesis.sh finds what the guide forbids (one fixture per rule)
    bad = work / "bad"
    bad.mkdir()
    copy_template(bad)
    shutil.copy2(FIXTURES / "check-faults.tex", bad / "faults.tex")
    shutil.copy2(FIXTURES / "check-faults-chapter.tex", bad / "faultchapter.tex")
    with open(bad / "references.bib", "a", encoding="utf-8") as f:
        f.write("\n@book{ohne_stichwort,\n  author = {Ohne, Otto},\n  title = {Ein Buch ohne Kurztitel},\n"
                "  location = {Essen},\n  publisher = {Beispielverlag},\n  date = {2022},\n}\n")
    res = build(bad, "faults.tex")
    chk = subprocess.run(["bash", "scripts/check-thesis.sh", "faults.tex"], cwd=bad,
                         capture_output=True, text=True)
    r.check("fault fixture builds", res.returncode == 0, res.stdout[-300:])
    posix = subprocess.run(["bash", "scripts/check-thesis.sh", "faults.tex"], cwd=bad, capture_output=True,
                           text=True, env=posix_env)
    r.check("check-thesis.sh on the fault fixture: same report with BusyBox tools (macOS, T-9)",
            posix.returncode == chk.returncode and posix.stdout == chk.stdout and not posix.stderr,
            (posix.stderr or posix.stdout)[-400:])
    for line, why in (("❌ Quellen ohne Stichwort", "missing keyword (LF 2.6)"),
                      ("❌ Überschrift direkt gefolgt", "heading followed by a subheading (LF 2.2)"),
                      ("❌ Abbildung oder Tabelle direkt nach einer Überschrift", "float starts a section (LF 2.3)"),
                      ("❌ Einzelner Unterpunkt", "a single subpoint (LF 2.2)"),
                      ("❌ Ohne Quellenzeile", "figure without source (LF 2.3)"),
                      ("❌ KI im Text belegt", "AI citation without list entry (LF 2.9)")):
        r.check(f"check-thesis.sh reports: {why}", line in chk.stdout, chk.stdout[-700:])
    r.check("check-thesis.sh names the faulty sections", "Einzelner Unterpunkt" in chk.stdout
            and "Allein" in chk.stdout and "ohne_stichwort" in chk.stdout)
    r.check("check-thesis.sh reports a captioned formula without source (LF 2.5)",
            re.search(r"❌ Ohne Quellenzeile .*f:ohne", chk.stdout) is not None, chk.stdout[-700:])
    r.check("check-thesis.sh sees a landscape table: without source, directly after a heading (LF 2.3, B-7)",
            re.search(r"❌ Ohne Quellenzeile .*tab:querohne", chk.stdout) is not None
            and re.search(r"❌ Abbildung oder Tabelle direkt nach einer Überschrift.*faultchapter\.tex:30",
                          chk.stdout) is not None, chk.stdout[-700:])
    bare = re.search(r"❌ Abgesetzte Formel ohne Beschriftung.*", chk.stdout)
    r.check("check-thesis.sh reports displayed formulas outside a formula block, equation and \\[ (LF 2.5, T-15)",
            bare is not None and bare.group(0).endswith(": faultchapter.tex:19 faultchapter.tex:21"),
            chk.stdout[-700:])
    # guide=itm: information only (ITM 5.8 shows numbered equations without caption); the class options
    # come from the main file, the build files are the same.
    (bad / "faultsitm.tex").write_text((bad / "faults.tex").read_text(encoding="utf-8").replace(
        "\\documentclass{fom-latex}", "\\documentclass[guide=itm]{fom-latex}"), encoding="utf-8")
    for ext in ("aux", "log", "bbl"):
        shutil.copy2(bad / f"faults.{ext}", bad / f"faultsitm.{ext}")
    ichk = subprocess.run(["bash", "scripts/check-thesis.sh", "faultsitm.tex"], cwd=bad, capture_output=True,
                          text=True)
    r.check("check-thesis.sh with guide=itm: a displayed formula without caption is information (ITM 5.8, T-15)",
            "guide=itm" in ichk.stdout and "❌ Abgesetzte Formel" not in ichk.stdout
            and re.search(r"ℹ️ +Abgesetzte Formel ohne Beschriftung.*: faultchapter\.tex:19 faultchapter\.tex:21$",
                          ichk.stdout, re.M) is not None, ichk.stdout[-700:])

    # ---- Variants: Harvard, IEEE, guide=itm with confidentiality and declaration
    hv = variant(work, "harvard", **{"citestyle=chicago": "citestyle=harvard"})
    res = build(hv, "thesis.tex")
    ht = flat(subprocess.run(["pdftotext", str(hv / "thesis.pdf"), "-"], capture_output=True, text=True).stdout)
    r.check("harvard builds", res.returncode == 0, res.stdout[-300:])
    r.check("harvard: '(vgl. Theisen, 2021, S. 179–193)' in the text (LF 3.2)",
            "(vgl. Theisen, 2021, S. 179–193)" in ht)
    r.check("harvard: bibliography without keyword 'Theisen, Manuel René (2021): …' (LF 2.6, footnote 55)",
            "Theisen, Manuel René (2021): Wissenschaftliches Arbeiten" in ht)
    r.check("harvard: AI tool in brackets (LF 1.6)", "(ChatGPT, Version 3.5, Zugriff am 01.11.2023)" in ht)
    r.check("harvard: court decision '(vgl. BVerfG, Beschl. v. 01.03.1979, 1 BvR 532/77)' (LF 2.7)",
            "(vgl. BVerfG, Beschl. v. 01.03.1979, 1 BvR 532/77)" in ht)
    r.check("harvard: interview '(vgl. Zünd, 2012, im Anhang Nr. 2, S. 67)' (LF 2.6)",
            "(vgl. Zünd, 2012, im Anhang Nr. 2, S. 67)" in ht)
    r.check("harvard: separate lists, 'Zünd, André (2012): Konzerne heute, …' in the Quellenverzeichnis (LF 2.7)",
            re.search(r"Rechtsprechungsverzeichnis BVerfG, Beschl\. v\. 01\.03\.1979.*Quellenverzeichnis DIN 16511 "
                      r"\(1966\): Korrekturzeichen.*Zünd, André \(2012\): Konzerne heute, Interview", ht) is not None)

    # chicago-short (ITM 6.2.1, ADR-10): author, year and page in the footnote, names separated by a slash,
    # from four authors "et al." (ITM 6.2.3). Two, three and four authors are made up in the copy.
    cs = variant(work, "chicagoshort", **{"citestyle=chicago": "citestyle=chicago-short"})
    bib = (cs / "references.bib").read_text(encoding="utf-8")
    for old_a, new_a in (("{Mustermann, Daniel}", "{Mustermann, Daniel and Zweitautor, Eva}"),
                         ("{Probe, Clara}", "{Probe, Clara and Quer, Ida and Rand, Jan}"),
                         ("{Beispiel, Anna and Muster, Bernd and Probe, Clara}",
                          "{Beispiel, Anna and Muster, Bernd and Probe, Clara and Vierte, Dora}")):
        bib = bib.replace(f"author     = {old_a}", f"author     = {new_a}").replace(
            f"author       = {old_a}", f"author       = {new_a}")
    (cs / "references.bib").write_text(bib, encoding="utf-8")
    res = build(cs, "thesis.tex")
    ct = flat(subprocess.run(["pdftotext", str(cs / "thesis.pdf"), "-"], capture_output=True, text=True).stdout)
    cslog = (cs / "thesis.log").read_text(encoding="utf-8", errors="replace") if (cs / "thesis.log").exists() else ""
    r.check("chicago-short builds without warnings", res.returncode == 0 and not warnings_of(cslog),
            res.stdout[-300:] + " | ".join(warnings_of(cslog)[:3]))
    for want, why in (("Vgl. Theisen, 2021, S. 179–193.", "one author, year, page (ITM 6.2.1)"),
                      ("S. dazu Mustermann/Zweitautor, 2019, S. 438 ff.", "two names with a slash"),
                      ("Vgl. Autor, 2012, S. 280; Probe/Quer/Rand, 2018, S. 105.", "three names, ';' between sources"),
                      ("Vgl. Beispiel et al., 2020, S. 45 f.", "from four authors 'et al.' (ITM 6.2.3)"),
                      ("Vgl. Beispielverein e. V., o. J.", "no year 'o. J.' (LF 3.2)"),
                      ("Quelle: In Anlehnung an Mustermann/Zweitautor, 2019, S. 440", "source line"),
                      ("Theisen, Manuel René (2021): Wissenschaftliches Arbeiten", "bibliography without keyword")):
        r.check(f"chicago-short: '{want}' ({why})", want in ct, ct[:200])
    r.check("chicago-short: no keyword in the footnotes", "Theisen, M. R., Wissenschaftliches Arbeiten" not in ct)
    bib2 = (cs / "references.bib").read_text(encoding="utf-8").replace(
        "shorttitle = {Finanzinvestitionen},\n", "")
    (cs / "references.bib").write_text(bib2, encoding="utf-8")
    build(cs, "thesis.tex")
    cchk = subprocess.run(["bash", "scripts/check-thesis.sh", "thesis.tex"], cwd=cs, capture_output=True, text=True)
    r.check("check-thesis.sh reads citestyle=chicago-short and asks for no keyword (ITM 6.2.1)",
            "citestyle=chicago-short" in cchk.stdout and "Stichwort" not in cchk.stdout, cchk.stdout[:400])

    # chicago-short with yearparens (T-26, ADR-10): "Vgl. Name (Jahr), S. …" as in ITM 6.2.1 (Abbildung 7),
    # "Ebd." with ibid unchanged; guide=itm with legalsources=separate (T-27, ADR-13): court decisions and
    # laws in lists of their own, as ITM 6.3 allows for legal papers.
    yp = variant(work, "yearparens", **{"citestyle=chicago": "citestyle=chicago-short, yearparens, ibid"})
    with (yp / "chapters" / "04-fazit.tex").open("a", encoding="utf-8") as fh:
        fh.write("\nErst.\\citecf[S.~5]{theisen_2021} Dann.\\citeq[S.~6]{theisen_2021}\n")
    il = variant(work, "itm-legal", **{"citestyle=chicago": "citestyle=chicago, guide=itm, legalsources=separate"})
    yw = variant(work, "yearparens-chicago", **{"citestyle=chicago": "citestyle=chicago, yearparens"})
    with ThreadPoolExecutor(max_workers=3) as pool:
        yp_res, il_res, yw_res = pool.map(lambda d: build(d, "thesis.tex"), (yp, il, yw))
    ypt = pdf_flat(yp / "thesis.pdf") if yp_res.returncode == 0 else ""
    yplog = (yp / "thesis.log").read_text(encoding="utf-8", errors="replace") if yp_res.returncode == 0 else ""
    r.check("yearparens builds without warnings", yp_res.returncode == 0 and not warnings_of(yplog),
            yp_res.stdout[-300:] + " | ".join(warnings_of(yplog)[:3]))
    for want, why in (("Vgl. Theisen (2021), S. 179–193.", "year in brackets (ITM 6.2.1, Abbildung 7)"),
                      ("S. dazu Mustermann (2019), S. 438 ff.", "'S. dazu'"),
                      ("Vgl. Beispielverein e. V. (o. J.)", "no year '(o. J.)'"),
                      ("Quelle: In Anlehnung an Mustermann (2019), S. 440", "source line"),
                      ("Vgl. Theisen (2021), S. 5. ", "first citation on the page"),
                      ("Ebd., S. 6.", "'Ebd.' unchanged"),
                      ("Theisen, Manuel René (2021): Wissenschaftliches Arbeiten", "bibliography unchanged")):
        r.check(f"chicago-short, yearparens: '{want.strip()}' ({why}, T-26)", want in ypt,
                " | ".join(re.findall(r".{20}(?:Theisen|Mustermann|Beispielverein).{40}", ypt)[:4]))
    r.check("chicago-short, yearparens: no 'Name, Jahr' form left", "Theisen, 2021" not in ypt
            and "Mustermann, 2019" not in ypt)
    ywlog = (yw / "thesis.log").read_text(encoding="utf-8", errors="replace") if yw_res.returncode == 0 else ""
    r.check("yearparens with citestyle=chicago: a warning, the footnote unchanged",
            "yearparens has an effect with citestyle=chicago-short" in ywlog
            and "Vgl. Theisen, M. R., Wissenschaftliches Arbeiten, 2021, S. 179–193." in pdf_flat(yw / "thesis.pdf"),
            " | ".join(warnings_of(ywlog)[:3]))
    ilpdf = il / "thesis.pdf"
    illog = (il / "thesis.log").read_text(encoding="utf-8", errors="replace") if il_res.returncode == 0 else ""
    iltoc = flat(page_text(ilpdf, 2) + page_text(ilpdf, 3)) if il_res.returncode == 0 else ""
    pll = find_page(ilpdf, "Literaturverzeichnis Autor") if il_res.returncode == 0 else 0
    plr = find_page(ilpdf, "Rechtsprechungsverzeichnis BVerfG", pll) if pll else 0
    plg = find_page(ilpdf, "Gesetzesverzeichnis Gesetz über", plr) if plr else 0
    illit = flat(" ".join(page_text(ilpdf, p) for p in range(pll, plr))) if pll and plr else ""
    r.check("guide=itm, legalsources=separate: builds without warnings, 'Rechtsprechungsverzeichnis' and "
            "'Gesetzesverzeichnis' after the bibliography and in the contents (ITM 6.3, T-27)",
            il_res.returncode == 0 and not warnings_of(illog) and 0 < pll < plr < plg
            and re.search(r"Literaturverzeichnis.*Rechtsprechungsverzeichnis.*Gesetzesverzeichnis", iltoc) is not None,
            il_res.stdout[-300:] + " | ".join(warnings_of(illog)[:3]) + f" {pll} {plr} {plg} {iltoc[-300:]}")
    r.check("guide=itm, legalsources=separate: the bibliography keeps literature, standard, interview and archive, "
            "not the court decision and the law",
            all(s in illit for s in ("Theisen, Manuel René", "DIN 16511", "Zünd, André", "Zentralarchiv Köln"))
            and "BVerfG" not in illit and "Urheberrecht" not in illit and "Quellenverzeichnis" not in iltoc,
            illit[:300])

    # backmatter=continuous (T-30, ADR-16): the lists after the bibliography run on below the one before;
    # the first list after the text, the appendix and the declaration start a new page; the default keeps a
    # page per list. A heading is never left alone at the foot: each heading is found with its first entry.
    def text_pages(d: Path) -> str:
        aux = d / "thesis.aux"
        found = re.findall(r"fom@textpages\{(\d+)\}", aux.read_text(encoding="utf-8")) if aux.exists() else []
        return found[-1] if found else ""

    def toc_words(pdf: Path) -> str:
        return re.sub(r"[\d.]+", "", flat(page_text(pdf, 2) + page_text(pdf, 3)))

    bc = variant(work, "backmatter", **{"citestyle=chicago": "citestyle=chicago, backmatter=continuous",
                                         "% \\makedeclaration": "\\makedeclaration"})
    bi = variant(work, "backmatter-itm", **{
        "citestyle=chicago": "citestyle=chicago, guide=itm, legalsources=separate, backmatter=continuous"})
    with ThreadPoolExecutor(max_workers=2) as pool:
        bc_res, bi_res = pool.map(lambda d: build(d, "thesis.tex"), (bc, bi))
    bcpdf, bipdf = bc / "thesis.pdf", bi / "thesis.pdf"
    bclog = (bc / "thesis.log").read_text(encoding="utf-8", errors="replace") if bc_res.returncode == 0 else ""
    r.check("backmatter=continuous builds without warnings", bc_res.returncode == 0 and not warnings_of(bclog),
            bc_res.stdout[-300:] + " | ".join(warnings_of(bclog)[:3]))
    d_lit = find_page(thesis, "Literaturverzeichnis Autor", p_intro)
    d_jur = find_page(thesis, "Rechtsprechungsverzeichnis BVerfG", d_lit)
    d_src = find_page(thesis, "Quellenverzeichnis DIN", d_lit)
    d_ai = find_page(thesis, "KI-Hilfsmittelverzeichnis ChatGPT", d_lit)
    r.check("default backmatter=newpage: bibliography, court decisions, other sources and AI tools list each "
            "on a new page, as up to 0.3.3 (ADR-16)", 0 < d_lit < d_jur < d_src < d_ai, f"{d_lit} {d_jur} {d_src} {d_ai}")
    b_intro = find_page(bcpdf, "Platzhaltertext: Die Einleitung") if bc_res.returncode == 0 else 0
    b_app = find_page(bcpdf, "Anhang I: Fragebogen", b_intro) if b_intro else 0
    b_lit = find_page(bcpdf, "Literaturverzeichnis Autor", b_intro) if b_intro else 0
    b_jur = find_page(bcpdf, "Rechtsprechungsverzeichnis BVerfG", b_lit) if b_lit else 0
    b_src = find_page(bcpdf, "Quellenverzeichnis DIN", b_lit) if b_lit else 0
    b_ai = find_page(bcpdf, "KI-Hilfsmittelverzeichnis ChatGPT", b_lit) if b_lit else 0
    b_decl = find_page(bcpdf, "Eigenständigkeitserklärung Hiermit", b_lit) if b_lit else 0
    r.check("backmatter=continuous: court decisions on the page of the bibliography, the AI tools list on the "
            "page of the other sources, each heading with its first entry (ADR-16)",
            b_lit > 0 and b_jur == b_lit and b_src >= b_jur and b_ai == b_src, f"{b_lit} {b_jur} {b_src} {b_ai}")
    r.check("backmatter=continuous: the text ends on the same page and the bibliography starts a new page as "
            "with the default (scope check, \\fom@textpages)",
            text_pages(bc) != "" and text_pages(bc) == text_pages(work) and b_lit - b_intro == d_lit - p_intro
            and 0 < b_app < b_lit and "Anhang" not in flat(page_text(bcpdf, b_lit)),
            f"text pages {text_pages(bc)} vs {text_pages(work)}, bibliography {b_lit - b_intro} vs {d_lit - p_intro}")
    def gap(pdf: Path, page: int, head: str, entry: str) -> float:
        ws = words(pdf, page) if page else []
        h = next((w for w in ws if w[4] == head), None)
        e = next((w for w in ws if w[4] == entry and h and w[1] > h[1]), None)
        return round(e[1] - h[1], 2) if h and e else -1.0

    r.check("backmatter=continuous: a list running on keeps the gap of 26.7 bp between heading and first entry "
            "(ADR-9), as on a page of its own",
            gap(bcpdf, b_ai, "KI-Hilfsmittelverzeichnis", "ChatGPT,") == gap(thesis, d_ai, "KI-Hilfsmittelverzeichnis",
                                                                            "ChatGPT,") > 0
            and gap(bcpdf, b_jur, "Rechtsprechungsverzeichnis", "BVerfG,")
            == gap(thesis, d_jur, "Rechtsprechungsverzeichnis", "BVerfG,") > 0,
            f"{gap(bcpdf, b_ai, 'KI-Hilfsmittelverzeichnis', 'ChatGPT,')} "
            f"{gap(thesis, d_ai, 'KI-Hilfsmittelverzeichnis', 'ChatGPT,')}")
    parts = ("Anhang I: Fragebogen", "Anhang II: Interviewleitfaden")
    d_parts = [find_page(thesis, s, p_intro) for s in parts]
    b_parts = [find_page(bcpdf, s, b_intro) if b_intro else 0 for s in parts]
    r.check("backmatter=continuous: the appendix and each of its parts on the same pages as with the default "
            "(the option does not touch the appendix)",
            all(d_parts) and b_parts == d_parts and b_parts[0] == b_app,
            f"{b_parts} vs {d_parts}")
    r.check("backmatter=continuous: the declaration starts a new page; contents unchanged but for page numbers",
            b_decl == page_count(bcpdf) and b_decl > b_ai and "KI-Hilfsmittelverzeichnis" not in page_text(bcpdf, b_decl)
            and toc_words(bcpdf) == toc_words(thesis), f"{b_decl} {b_ai} {page_count(bcpdf)}")
    bilog = (bi / "thesis.log").read_text(encoding="utf-8", errors="replace") if bi_res.returncode == 0 else ""
    i_lit = find_page(bipdf, "Literaturverzeichnis Autor") if bi_res.returncode == 0 else 0
    i_jur = find_page(bipdf, "Rechtsprechungsverzeichnis BVerfG", i_lit) if i_lit else 0
    i_law = find_page(bipdf, "Gesetzesverzeichnis Gesetz über", i_lit) if i_lit else 0
    i_ai = find_page(bipdf, "KI-Verzeichnis ChatGPT", i_lit) if i_lit else 0
    i_app = find_page(bipdf, "Anhang I: Fragebogen", i_lit) if i_lit else 0
    r.check("guide=itm, legalsources=separate, backmatter=continuous: bibliography, court decisions, laws and "
            "KI-Verzeichnis run on, the appendix after them starts a new page (ITM 2.1, ADR-16)",
            bi_res.returncode == 0 and not warnings_of(bilog) and 0 < i_lit <= i_jur <= i_law <= i_ai < i_app
            and i_ai - i_lit < 2 and "KI-Verzeichnis" not in page_text(bipdf, i_app)
            and re.match(r"\s*\d+\s+Anhang\s", page_text(bipdf, i_app)) is not None,
            bi_res.stdout[-300:] + " | ".join(warnings_of(bilog)[:3]) + f" {i_lit} {i_jur} {i_law} {i_ai} {i_app}")

    ie = variant(work, "ieee", **{"citestyle=chicago": "citestyle=ieee"})
    res = build(ie, "thesis.tex")
    it = flat(subprocess.run(["pdftotext", str(ie / "thesis.pdf"), "-"], capture_output=True, text=True).stdout)
    r.check("ieee builds", res.returncode == 0, res.stdout[-300:])
    r.check("ieee: numbered citation with page '[2, S. 187]' (ITM 6.2)", "[2, S. 187]" in it)
    r.check("ieee: numbered bibliography '[1] A. Beispiel' (ITM 6.2)", "[1] A. Beispiel" in it)
    ietoc = flat(page_text(ie / "thesis.pdf", 2) + page_text(ie / "thesis.pdf", 3))
    r.check("ieee: court decision and law in the one numbered list, no separate registers (ADR in README)",
            re.search(r"\[\d+\] BVerfG, Beschl\. v\. 01\.03\.1979, 1 BvR 532/77, BVerfGE 50, 290–381", it) is not None
            and re.search(r"\[\d+\] Gesetz über Urheberrechte", it) is not None
            and "Rechtsprechungsverzeichnis" not in ietoc and "Quellenverzeichnis" not in ietoc
            and "regelt § 16 UrhG." in it, ietoc[:300])
    ielog = (ie / "thesis.log").read_text(encoding="utf-8", errors="replace")
    r.check("ieee: no warnings (drivers for court decisions and laws)", not warnings_of(ielog),
            " | ".join(warnings_of(ielog)[:3]))

    im = variant(work, "itm", **{"citestyle=chicago": "citestyle=chicago, guide=itm",
                                 "% \\confidential": "\\confidential",
                                 "% \\company{": "\\company{",
                                 "% \\makedeclaration": "\\makedeclaration"})
    res = build(im, "thesis.tex")
    ipdf = im / "thesis.pdf"
    r.check("guide=itm builds", res.returncode == 0, res.stdout[-300:])
    r.check("itm: confidentiality clause right after the title page, without page number (ITM 7.2)",
            "Sperrvermerk" in page_text(ipdf, 2) and not header(ipdf, 2))
    r.check("itm: contents on page II, the clause is not counted (ITM 7.2)",
            [w[4] for w in header(ipdf, 3)] == ["II"])
    itoc = flat(page_text(ipdf, 3))
    r.check("itm: clause and declaration not in the contents (ITM 7.2)",
            "Sperrvermerk" not in itoc and "Eigenständigkeitserklärung" not in itoc)
    r.check("itm: one list of sources (ITM 6.3), court decisions in it",
            "Rechtsprechungsverzeichnis" not in itoc and "Quellenverzeichnis" not in itoc
            and "BVerfG, Beschl. v. 01.03.1979" in flat(subprocess.run(["pdftotext", str(ipdf), "-"],
                                                                     capture_output=True, text=True).stdout))
    # ITM parts (ITM 2.1, 5.1, 5.9): lists of algorithms and source code after the list of tables,
    # glossary after the appendix
    iorder = ["Abbildungsverzeichnis", "Tabellenverzeichnis", "Algorithmenverzeichnis", "Quelltextverzeichnis",
              "Abkürzungsverzeichnis", "1 Einleitung", "Anhang", "Glossar"]
    ipos = [itoc.find(s) for s in iorder]
    r.check("itm: lists of algorithms and source code after the list of tables, glossary after the appendix "
            "(ITM 2.1, 5.1)", all(p >= 0 for p in ipos) and ipos == sorted(ipos), f"{list(zip(iorder, ipos))}")
    p_ia = find_page(ipdf, "Algorithmenverzeichnis Algorithmus 1")
    p_iq = find_page(ipdf, "Quelltextverzeichnis Quelltext 1")
    p_alg = find_page(ipdf, "Algorithmus 1: Euklidischer", p_iq + 1 if p_iq else 1)
    alg_no = str(p_alg - find_page(ipdf, "Platzhaltertext: Die Einleitung") + 1)
    r.check("itm: list of algorithms 'Algorithmus 1: Title … page' (ITM 5.9.1)", p_ia > 0 and re.fullmatch(
        rf"Algorithmus 1: Euklidischer Algorithmus \(Pseudocode\) ?\.{{3,}} ?{alg_no}",
        line_of(ipdf, p_ia, "(Pseudocode)")) is not None, line_of(ipdf, p_ia, "(Pseudocode)") if p_ia else "")
    r.check("itm: list of source code 'Quelltext 1: Title … page' (ITM 5.9.2)", p_iq > 0 and re.fullmatch(
        rf"Quelltext 1: Euklidischer Algorithmus \(Java\) ?\.{{3,}} ?{alg_no}",
        line_of(ipdf, p_iq, "(Java)")) is not None, line_of(ipdf, p_iq, "(Java)") if p_iq else "")
    aw = words(ipdf, p_alg) if p_alg else []
    acap = [w for w in aw if w[4] == "Algorithmus" and aw.index(w) + 1 < len(aw) and aw[aw.index(w) + 1][4] == "1:"]
    r.check("itm: algorithm caption above, left at the margin (ITM 5.9.1 example)",
            bool(acap) and near(acap[0][0], LEFT, 0.5))
    nums = [w[4] for w in aw if acap and acap[0][1] < w[1] < acap[0][1] + 110 and w[0] < LEFT + 0.9 * CM]
    r.check("itm: lines of the algorithm numbered 1-6 (ITM 5.9.1)", nums == [str(i) for i in range(1, 7)],
            f"{nums}")
    afonts = subprocess.run(["pdffonts", "-f", str(p_alg), "-l", str(p_alg), str(ipdf)],
                            capture_output=True, text=True).stdout if p_alg else ""
    r.check("itm: source code in a fixed-width font (ITM 5.9.2)", re.search(r"Mono", afonts) is not None, afonts)
    p_gl = find_page(ipdf, "Glossar Änderungsmanagement")
    gl = flat(page_text(ipdf, p_gl)) if p_gl else ""
    r.check("itm: glossary, alphabetical (an umlaut as its base letter, T-18), term: explanation (ITM 5.1)",
            re.search(r"Glossar Änderungsmanagement: Geregelter Umgang .* Cloud-Computing: Bereitstellung .* "
                      r"Pseudocode: Darstellung", gl) is not None, gl[:300])
    # Sorted as in a German dictionary (DIN 5007-1, variant 1): Ä as A, ß as ss, case ignored, at the
    # same letters the term without umlaut first; a sort key in brackets wins (T-18)
    gsd = work / "glossary-sort"
    gsd.mkdir()
    copy_template(gsd)
    shutil.copy2(FIXTURES / "glossary-sort.tex", gsd / "glossary-sort.tex")
    res = build(gsd, "glossary-sort.tex")
    gs_pdf = gsd / "glossary-sort.pdf"
    p_gs = find_page(gs_pdf, "Glossar") if res.returncode == 0 else 0
    gs_terms = [t for t in re.findall(r"(\S+): ", flat(page_text(gs_pdf, p_gs)))] if p_gs else []
    r.check("glossary sorted as in a German dictionary: ä as a, ö as o, ü as u, ß as ss, case, own key (T-18)",
            gs_terms == ["Zuletzt", "Ablauf", "Arger", "Ärger", "Böden", "Boot", "Käse", "Kasten", "Maßband", "Masse",
                         "Öffnung", "Ozon", "übersicht", "Übung", "Uhr", "Zeitreihe"], f"{res.returncode} {gs_terms}")
    # Corporate authors with "XX-" at the start are sorted as printed (B-2): biber's default nosort rule
    # for names dropped two letters and a hyphen (IT-Planungsrat under P, QX-Connect under C)
    nsd = work / "nosort"
    nsd.mkdir()
    copy_template(nsd)
    for f in ("nosort.tex", "nosort.bib"):
        shutil.copy2(FIXTURES / f, nsd / f)
    res = build(nsd, "nosort.tex")
    ns_text = pdf_flat(nsd / "nosort.pdf") if res.returncode == 0 else ""
    ns_order = re.findall(r"(Alpha AG|Bundesamt Test|EU-Kommission|IT-Planungsrat|QX-Connect Example GmbH|Zeta GmbH) \(", ns_text)
    r.check("corporate authors starting with two letters and a hyphen sort under the printed letter (B-2)",
            ns_order == ["Alpha AG", "Bundesamt Test", "EU-Kommission", "IT-Planungsrat", "QX-Connect Example GmbH",
                         "Zeta GmbH"], f"{res.returncode} {ns_order}")
    # The lists of figures and tables keep a gap before the page number even when an entry nearly fills
    # the line (B-8): the number is a word of its own at the right margin, 3 bp after the
    # text; if the entry does not fit with the gap, the number goes to the next line
    lgd = work / "listgap"
    lgd.mkdir()
    copy_template(lgd)
    shutil.copy2(FIXTURES / "listgap.tex", lgd / "listgap.tex")
    res = build(lgd, "listgap.tex")
    lg_pdf = lgd / "listgap.pdf"
    lg_bad: list[str] = []
    lg_rows = 0
    if res.returncode == 0:
        for pg in range(1, (find_page(lg_pdf, "Eigene Darstellung") or 1)):
            rows: dict[float, list] = {}
            for w in words(lg_pdf, pg):
                if w[1] > TOP - 10:
                    rows.setdefault(round(w[3], 0), []).append(w)
            for ws in rows.values():
                ws = sorted((w for w in ws if not re.fullmatch(r"[.\s]+", w[4])), key=lambda w: w[0])
                if ws[-1][2] < RIGHT - 1 or not re.search(r"Wort|x", " ".join(w[4] for w in ws)):
                    continue
                lg_rows += 1
                dots = len(ws[-2][4]) - len(ws[-2][4].rstrip(".")) if len(ws) > 1 else 0   # a dot of the leader
                if not re.fullmatch(r"\d+", ws[-1][4]) or (len(ws) > 1 and ws[-1][0] - ws[-2][2] + 3 * dots < 2.5):
                    lg_bad.append(" ".join(w[4] for w in ws)[-30:])
    r.check("lists of figures and tables: the page number keeps a gap to the entry text (B-8)",
            res.returncode == 0 and lg_rows >= 40 and not lg_bad, f"{res.returncode} rows={lg_rows} bad={lg_bad[:4]}")
    # The source line of a longtable never stands alone on a page (B-9): the fixture has longtables of
    # every length around a full page; with a \\source after \\end{longtable} some end with the source
    # alone (proof that the sweep hits the case), with \\longtablesource none does
    ltd = work / "longtable-source"
    ltd.mkdir()
    copy_template(ltd)
    lt_src = (FIXTURES / "longtable-source.tex").read_text(encoding="utf-8")
    (ltd / "longtable-source.tex").write_text(lt_src, encoding="utf-8")
    naive = re.sub(r" \\\\\*\n  \\longtablesource\{([^}]*)\}\n\\end\{longtable\}",
                   lambda m: " \\\\\n  \\hline\n\\end{longtable}\n\\source{" + m.group(1) + "}", lt_src)
    (ltd / "longtable-naive.tex").write_text(naive, encoding="utf-8")
    lt_pool = {n: build(ltd, f"{n}.tex") for n in ("longtable-source", "longtable-naive")}

    def lone_sources(name: str) -> tuple[int, int]:
        pdf = ltd / f"{name}.pdf"
        if lt_pool[name].returncode != 0:
            return -1, -1
        pages = [page_text(pdf, p) for p in range(1, page_count(pdf) + 1)]
        with_src = [t for t in pages if "Quelle: Eigene Darstellung" in t]
        return len(with_src), sum(1 for t in with_src if not re.search(r"Zeile \d+", t))

    lt_ok, lt_naive = lone_sources("longtable-source"), lone_sources("longtable-naive")
    r.check("longtable source line stays with the last row: \\longtablesource, 18 tables, none alone (B-9)",
            lt_ok == (18, 0), f"{lt_pool['longtable-source'].returncode} {lt_ok}")
    r.check("longtable fixture sweep hits the case: a plain \\source ends alone on a page at least once (B-9)",
            lt_naive[1] >= 1, f"{lt_naive}")
    r.check("itm: glossary terms are not in the list of abbreviations",
            "Cloud-Computing" not in flat(page_text(ipdf, find_page(ipdf, "Abkürzungsverzeichnis ERP"))))
    order = ["Literaturverzeichnis", "KI-Verzeichnis", "Anhang"]
    pos = [m.start() if (m := re.search(re.escape(s) + r"[ .]", itoc)) else -1 for s in order]
    r.check("itm: bibliography, AI list, appendix (ITM 2.1)", all(p >= 0 for p in pos) and pos == sorted(pos),
            f"{list(zip(order, pos))}")
    last = page_count(ipdf)
    r.check("itm: declaration last, without page number (ITM 7.2)",
            "Eigenständigkeitserklärung" in page_text(ipdf, last) and not header(ipdf, last))
    r.check("declaration in the wording of the guide (LF Anhang 8)",
            "Hiermit versichere ich, dass ich die angemeldete Prüfungsleistung in allen Teilen eigenständig"
            in flat(page_text(ipdf, last)))
    pi = find_page(ipdf, "Platzhalter für eine Abbildung")
    iw = words(ipdf, pi)
    icap = [w for w in iw if w[4] == "Geschäftsprozess"]
    ilab = [w for w in iw if w[4] == "Abbildung" and icap and near(w[1], icap[0][1], 0.5)]
    r.check("itm: captions centred (ITM 5.7)", bool(ilab and icap)
            and near((ilab[0][0] + icap[0][2]) / 2, (LEFT + RIGHT) / 2, 1.0))
    # Formulas centred with the number at the right margin, as in every example of ITM 5.8 (T-16, ADR-6)
    p_iz = find_page(ipdf, "Formel 2: Zinsfaktor", find_page(ipdf, "Platzhaltertext: Die Einleitung") or 1)
    izw = words(ipdf, p_iz) if p_iz else []
    inum = [w for w in izw if w[4] == "(2)"]
    ieq = [w for w in izw if inum and abs(w[3] - inum[0][3]) < 3 and w[2] < RIGHT - 30]
    r.check("itm: formula centred, number at the right margin (ITM 5.8, T-16)",
            bool(ieq) and near((min(w[0] for w in ieq) + max(w[2] for w in ieq)) / 2, (LEFT + RIGHT) / 2, 0.6)
            and near(inum[0][2], RIGHT, 0.6), f"{[(w[4], w[0], w[2]) for w in ieq]} {inum}")

    gc = variant(work, "general-confidential", **{"% \\confidential": "\\confidential"})
    res = build(gc, "thesis.tex")
    gpdf = gc / "thesis.pdf"
    p_conf = find_page(gpdf, "Sperrvermerk Die vorliegende")
    r.check("general: confidentiality clause after the lists, Roman number, in the contents (LF 1.3)",
            res.returncode == 0 and p_conf > find_page(gpdf, "Abkürzungsverzeichnis ERP")
            and re.fullmatch(r"[IVX]+", " ".join(w[4] for w in header(gpdf, p_conf))) is not None
            and "Sperrvermerk" in flat(page_text(gpdf, 2)))
    r.check("general: confidentiality clause in the wording of LF 1.3",
            p_conf > 0 and "Sperrvermerk Die vorliegende Abschlussarbeit enthält unternehmensinterne Daten des in der "
            "Arbeit genannten Unternehmens. Aus diesem Grund ist die Veröffentlichung der Arbeit nicht erlaubt. Die "
            "Arbeit darf außerhalb der Hochschule nur mit der ausdrücklichen Genehmigung des Unternehmens veröffentlicht "
            "werden." in flat(page_text(gpdf, p_conf))
            and "(Ort, Datum) (Eigenhändige Unterschrift)" in flat(page_text(gpdf, p_conf)),
            flat(page_text(gpdf, p_conf))[:400] if p_conf else "")

    kw = variant(work, "keywords")
    bib = (kw / "references.bib").read_text(encoding="utf-8")
    bib = bib.replace("  shorttitle   = {Bergbau},", "  shorttitle   = {Bergbau},\n  keywords     = {literature},")
    bib = bib.replace("  shorttitle = {Geschäftsprozesse},", "  shorttitle = {Geschäftsprozesse},\n  keywords = {source},")
    (kw / "references.bib").write_text(bib, encoding="utf-8")
    res = build(kw, "thesis.tex")
    kpdf = kw / "thesis.pdf"
    kq = find_page(kpdf, "Quellenverzeichnis Beispiel, Anna") if res.returncode == 0 else 0
    kl = find_page(kpdf, "Literaturverzeichnis Autor") if res.returncode == 0 else 0
    kqt = flat(page_text(kpdf, kq)) if kq else ""
    klt = flat(" ".join(page_text(kpdf, p) for p in range(kl, kq))) if kl and kq else ""
    r.check("keywords = {literature} keeps a source in the bibliography, {source} moves literature to the "
            "Quellenverzeichnis", res.returncode == 0 and "Zentralarchiv Köln (Bergbau" in klt
            and "Zentralarchiv" not in kqt and "Beispiel, Anna" in kqt and "Beispiel, Anna" not in klt,
            f"{kqt[:200]} || {klt[:200]}")

    # Court decisions and laws in the bibliography (legalsources=bibliography, T-14, ADR-13): sorted with the
    # literature by court or title, no Rechtsprechungsverzeichnis; standards, interviews and archives stay in
    # the Quellenverzeichnis. The default (separate lists, ADR-7) is checked above.
    lb_dirs = {n: variant(work, f"legalbib-{n}", **{"citestyle=chicago": f"citestyle={n}, legalsources=bibliography"})
               for n in ("chicago", "harvard")}
    with ThreadPoolExecutor(max_workers=2) as pool:
        lb_res = dict(zip(lb_dirs, pool.map(lambda d: build(d, "thesis.tex"), lb_dirs.values())))
    for n, d in lb_dirs.items():
        lpdf = d / "thesis.pdf"
        ok = lb_res[n].returncode == 0
        llog = (d / "thesis.log").read_text(encoding="utf-8", errors="replace") if ok else ""
        ltoc = flat(page_text(lpdf, 2) + page_text(lpdf, 3)) if ok else ""
        pl = find_page(lpdf, "Literaturverzeichnis Autor") if ok else 0
        pq = find_page(lpdf, "Quellenverzeichnis DIN", pl) if pl else 0
        lbib = flat(" ".join(page_text(lpdf, p) for p in range(pl, pq))) if pl and pq else ""
        lsrc = flat(page_text(lpdf, pq)) if pq else ""
        r.check(f"legalsources=bibliography {n}: builds without warnings, no Rechtsprechungsverzeichnis, "
                "Quellenverzeichnis stays", ok and not warnings_of(llog) and "Rechtsprechungsverzeichnis" not in ltoc
                and "Quellenverzeichnis" in ltoc, lb_res[n].stdout[-300:] + " | ".join(warnings_of(llog)[:3]))
        r.check(f"legalsources=bibliography {n}: court decision and law in the bibliography, alphabetical "
                "(Beispiel, BVerfG, Gesetz, Herausgeber)",
                re.search(r"Beispiel, Anna.*BVerfG, Beschl\. v\. 01\.03\.1979, 1 BvR 532/77, BVerfGE 50, 290–381 = "
                          r"DB 32 \(1979\), S\. 593–605 Gesetz über Urheberrechte .*\(UrhG\) vom 09\.09\.1965 .* "
                          r"Herausgeber, Heinz", lbib) is not None, lbib[:600])
        r.check(f"legalsources=bibliography {n}: the law is not in the Quellenverzeichnis, the standard, archive "
                "and interview are", "UrhG" not in lsrc and all(s in lsrc for s in ("DIN 16511", "Zentralarchiv", "Zünd")),
                lsrc[:300])

    # Zotero export (T-13): a court decision, a law and an interview in the form Better BibTeX writes them
    # (tests/fixtures/bbt-export.bib names the source); every field LF 2.7 asks for is printed.
    # A book with a URL (T-24: literature prints none) and the court decision with other pages (T-23).
    bbt_dirs = {}
    for n in ("chicago", "harvard", "chicago-short"):
        d = variant(work, f"bbt-{n}", **{"citestyle=chicago": f"citestyle={n}"})
        with (d / "references.bib").open("a", encoding="utf-8") as f:
            f.write("\n" + (FIXTURES / "bbt-export.bib").read_text(encoding="utf-8"))
            f.write("\n@book{buch_url,\n  author = {Netz, Nora},\n  title = {Ein Buch mit Adresse},\n"
                    "  shorttitle = {Adresse},\n  location = {Essen},\n  publisher = {Beispielverlag},\n"
                    "  date = {2024},\n  url = {https://example.org/buch-mit-adresse},\n  urldate = {2026-05-11},\n}\n")
        with (d / "chapters" / "02-grundlagen.tex").open("a", encoding="utf-8") as f:
            f.write("\n\\section{Zotero}\nUrteil.\\citecf[S.~43]{bverfg_1983} Das regelt \\citelaw[§~26 Abs.~1]{bdsg_2017}. "
                    "Interview.\\citecf{experte_2026} Erneut.\\citecf[p.~45\\psq]{bverfg_1983} "
                    "Ohne Seite.\\citecf{bverfg_1983} Buch.\\citecf[S.~3]{buch_url}\n")
        bbt_dirs[n] = d
    with ThreadPoolExecutor(max_workers=3) as pool:
        bbt_res = dict(zip(bbt_dirs, pool.map(lambda d: build(d, "thesis.tex"), bbt_dirs.values())))
    bbt_text = {n: pdf_flat(d / "thesis.pdf") if bbt_res[n].returncode == 0 else "" for n, d in bbt_dirs.items()}
    bbt_log = {n: (d / "thesis.log").read_text(encoding="utf-8", errors="replace") if bbt_res[n].returncode == 0
               else "" for n, d in bbt_dirs.items()}
    for n in bbt_dirs:
        r.check(f"Better BibTeX export, {n}: builds without warnings (langid, keywords and the Extra fields)",
                bbt_res[n].returncode == 0 and not warnings_of(bbt_log[n]),
                bbt_res[n].stdout[-200:] + " | ".join(warnings_of(bbt_log[n])[:3]))
    bt, bh = bbt_text["chicago"], bbt_text["harvard"]
    court = "BVerfG, Urt. v. 15.12.1983, 1 BvR 209/83, BVerfGE 65, 1–71 = NJW 1984, 419"
    law = ("Bundesdatenschutzgesetz (BDSG) vom 30.06.2017 (BGBl. I, 2097) zuletzt geändert durch Gesetz vom "
           "23.06.2021 (BGBl. I, S. 1858)")
    interview = ("Experte, Erik (Digitalisierung, 2026): Digitalisierung im Mittelstand, Interview vom 04. Mai 2026 in "
                 "Essen [Transkript im Anhang]")
    pinned = "Vgl. BVerfG, Urt. v. 15.12.1983, 1 BvR 209/83, BVerfGE 65, 1 (43) = NJW 1984, 419."
    for want, why in ((pinned, "Case: court, Extra type, date, docket number, reporter, volume, first page, the page "
                               "in brackets (T-23), Extra addendum in the footnote"),
                      ("Vgl. BVerfG, Urt. v. 15.12.1983, 1 BvR 209/83, BVerfGE 65, 1 (45 f.) = NJW 1984, 419.",
                       "Case: 'p.' dropped, 'f.' kept (T-23)"),
                      (f"Vgl. {court}.", "Case without a page: the pages of the decision"),
                      (", https://example.org/interview2026 [Zugriff 2026-05-10]", "Interview: URL and access "
                       "date of a source that is only online, without '<>' (T-24, B-10)"),
                      ("Das regelt § 26 Abs. 1 BDSG.", "Statute: \\citelaw prints the short title"),
                      ("Vgl. Experte, E., Digitalisierung, 2026.", "Interview: interviewee, short title, year"),
                      (f"{court} ", "Case in the Rechtsprechungsverzeichnis"),
                      (law, "Statute: name of act, short title, date enacted, code, code number, pages, Extra addendum "
                            "in the Quellenverzeichnis"),
                      (interview, "Interview: Extra howpublished in the Quellenverzeichnis")):
        r.check(f"Better BibTeX export, chicago: '{want.strip()}' ({why}, LF 2.6, 2.7)", want in bt + " ",
                " | ".join(re.findall(r".{30}(?:1983|BDSG|Experte).{60}", bt)[:4]))
    r.check("Better BibTeX export: a book prints no URL (LF 2.6, T-24)",
            all(bbt_text[n] and "Netz, Nora" in bbt_text[n] and "buch-mit-adresse" not in bbt_text[n]
                for n in bbt_dirs), " | ".join(re.findall(r"Netz, Nora.{80}", bt)))
    r.check("Better BibTeX export, chicago-short: the page of a court decision in brackets (T-23)",
            pinned in bbt_text["chicago-short"] and "Vgl. Experte, 2026." in bbt_text["chicago-short"],
            " | ".join(re.findall(r".{30}(?:1983|Experte).{60}", bbt_text["chicago-short"])[:4]))
    r.check("Better BibTeX export, harvard: '(vgl. BVerfG, Urt. v. 15.12.1983, 1 BvR 209/83, S. 43)', '§ 26 Abs. 1 "
            "BDSG', '(vgl. Experte, 2026)', the law and the interview in the Quellenverzeichnis",
            all(s in bh for s in ("(vgl. BVerfG, Urt. v. 15.12.1983, 1 BvR 209/83, S. 43)", "§ 26 Abs. 1 BDSG",
                                  "(vgl. Experte, 2026)", law, "(vgl. Netz, 2024, S. 3)",
                                  "(vgl. BVerfG, Urt. v. 15.12.1983, 1 BvR 209/83, p. 45 f.)",
                                  "Experte, Erik (2026): Digitalisierung im Mittelstand, Interview vom 04. Mai 2026")),
            " | ".join(re.findall(r".{30}(?:1983|BDSG|Experte).{60}", bh)[:4]))

    # Title page PDF from the Online-Campus (LF 2.1): a one-page PDF built here stands in for it
    tp = variant(work, "titlepdf", **{"% \\titlepagepdf{titelblatt.pdf}": "\\titlepagepdf{titelblatt.pdf}"})
    (tp / "titelblatt.tex").write_text("\\documentclass{article}\\pagestyle{empty}\\begin{document}"
                                       "TITELBLATT AUS DEM ONLINE-CAMPUS\\end{document}\n", encoding="utf-8")
    subprocess.run(["lualatex", "-interaction=nonstopmode", "titelblatt.tex"], cwd=tp, capture_output=True)
    res = build(tp, "thesis.tex")
    tpdf = tp / "thesis.pdf"
    r.check("\\titlepagepdf: the PDF replaces the set title page, page I without number, contents on II",
            res.returncode == 0
            and [w[4] for w in words(tpdf, 1)] == ["TITELBLATT", "AUS", "DEM", "ONLINE-CAMPUS"]
            and [w[4] for w in header(tpdf, 2)] == ["II"] and "Inhaltsverzeichnis" in page_text(tpdf, 2),
            res.stdout[-300:])
    tlog = (tp / "thesis.log").read_text(encoding="utf-8", errors="replace") if res.returncode == 0 else ""
    r.check("\\titlepagepdf: no warnings", res.returncode == 0 and not warnings_of(tlog),
            " | ".join(warnings_of(tlog)[:3]))

    nl = variant(work, "nologo", **{"% \\logo{}": "\\logo{}"})
    res = build(nl, "thesis.tex", unofficial=True)
    nlog = (nl / "thesis.log").read_text(encoding="utf-8", errors="replace") if res.returncode == 0 else ""
    r.check("\\logo{} removes logo and mark, also with the option unofficial", res.returncode == 0
            and "LaTeX-Vorlage" not in page_text(nl / "thesis.pdf", 1) and "fom-logo.pdf" not in nlog)

    # ---- Compiler: pdfLaTeX selected (Overleaf's default) still uses LuaLaTeX
    pd = work / "pdf"
    pd.mkdir()
    copy_template(pd)
    res = subprocess.run(["latexmk", "-pdf", "thesis.tex"], cwd=pd, capture_output=True, text=True)
    r.check("latexmk -pdf builds with LuaLaTeX (latexmkrc)", res.returncode == 0 and (pd / "thesis.pdf").exists())
    res = subprocess.run(["pdflatex", "-interaction=nonstopmode", "thesis.tex"], cwd=pd,
                         capture_output=True, text=True)
    r.check("plain pdfLaTeX stops with a message naming the compiler setting",
            res.returncode != 0 and "Compiler must be LuaLaTeX" in res.stdout)

    bo = variant(work, "badoption", **{"citestyle=chicago": "citestyle=apa"})
    res = subprocess.run(["lualatex", "-interaction=nonstopmode", "thesis.tex"], cwd=bo,
                         capture_output=True, text=True)
    log = (bo / "thesis.log").read_text(encoding="utf-8", errors="replace")
    r.check("an unknown option value stops with an error", res.returncode != 0
            and "Unknown value `apa' for option citestyle" in log, log[-300:])

    # ---- English variant (language=english, T-5, ADR-12): the strings of the class in English,
    #      everything else (layout, order, citation rules) as in German
    en = variant(work, "english", **{"citestyle=chicago": "citestyle=chicago, language=english",
                                     "% \\confidential": "\\confidential", "% \\company{": "\\company{",
                                     "% \\makedeclaration": "\\makedeclaration"})
    for f in ("seminar.tex", "expose.tex"):
        p = en / f
        p.write_text(p.read_text(encoding="utf-8").replace("citestyle=chicago]", "citestyle=chicago, language=english]"),
                     encoding="utf-8")

    def add_anonymous(d: Path) -> None:
        """A book without author and place, cited once (LF 2.6: "o. V.", "o. O.")."""
        with open(d / "references.bib", "a", encoding="utf-8") as fh:
            fh.write("\n@book{anon_2020,\n  title      = {Anonymes Handbuch},\n  shorttitle = {Handbuch},\n"
                     "  date       = {2020},\n  publisher  = {Beispielverlag},\n}\n")
        with open(d / "chapters/04-fazit.tex", "a", encoding="utf-8") as fh:
            fh.write("\nOhne Verfasser und Ort.\\citecf[S.~3]{anon_2020}\n")

    add_anonymous(en)
    res = build(en, unofficial=True)
    r.check("english: the three examples build", res.returncode == 0, res.stdout[-300:])
    for name in ("thesis", "seminar", "expose"):
        enlog = (en / f"{name}.log").read_text(encoding="utf-8", errors="replace") if (en / f"{name}.log").exists() else ""
        r.check(f"english: {name} without warnings", bool(enlog) and not warnings_of(enlog),
                " | ".join(warnings_of(enlog)[:3]))
    ept = en / "thesis.pdf"
    et = pdf_flat(ept)
    etitle = flat(page_text(ept, 1))
    r.check("english: thesis title page 'FOM University of Applied Sciences for Economics and Management … Bachelor "
            "Thesis in the degree programme … to obtain the degree of … on the subject … by'",
            re.search(r"FOM University of Applied Sciences for Economics and Management Hochschulzentrum Musterstadt "
                      r"Bachelor Thesis in the degree programme Wirtschaftsinformatik to obtain the degree of Bachelor "
                      r"of Science \(B\.Sc\.\) on the subject Titel der Arbeit: Untertitel der Arbeit by Vorname "
                      r"Nachname", etitle) is not None, etitle[:400])
    r.check("english: details 'First examiner', 'Matriculation number', 'Submission date'",
            all(s in etitle for s in ("First examiner Prof. Dr. Vorname Nachname", "Matriculation number 123456",
                                      "Submission date")), etitle[-200:])
    r.check("english, option unofficial (release examples): logo mark 'LaTeX template unofficial'",
            "LaTeX template unofficial" in etitle)
    etoc = flat(page_text(ept, 2) + page_text(ept, 3))
    eorder = ["Contents", "List of Figures", "List of Tables", "List of Abbreviations",
              "List of Formulas and Symbols", "Confidentiality Clause", "1 Einleitung", "Appendix", "Bibliography", "Table of Cases",
              "List of Sources", "List of AI Tools"]
    epos = [etoc.find(s) for s in eorder]
    r.check("english: contents in the order of LF 1.1 with English names",
            all(p >= 0 for p in epos) and epos == sorted(epos), f"{list(zip(eorder, epos))}")
    r.check("english: appendix parts 'Appendix I: …', Internet sources not in the contents",
            "Appendix I: Fragebogen" in etoc and "Appendix II: Interviewleitfaden" in etoc
            and "Internet Sources" not in etoc, etoc[-300:])
    elof = flat(page_text(ept, find_page(ept, "List of Figures Figure 1")))
    r.check("english: list of figures 'Figure 1: Title … page'",
            re.search(r"Figure 1: Beispielhafter Geschäftsprozess ?\.{3,} ?\d", elof) is not None, elof[:120])
    eflf = line_of(ept, find_page(ept, "List of Formulas and Symbols Formula 1"), "Kapitalwert")
    r.check("english: list of formulas 'Formula 1: Title … page'",
            re.fullmatch(r"Formula 1: Kapitalwert einer Investition ?\.{3,} ?[IVX\d]+", eflf) is not None, eflf)
    for want, why in (("Cf. Theisen, M. R., Wissenschaftliches Arbeiten, 2021, S. 179–193.", "'Cf.' for 'Vgl.'"),
                      ("See Mustermann, D., Finanzinvestitionen, 2019, S. 438 ff.", "'See' for 'S. dazu', 'ff.'"),
                      ("Cf. Beispiel, A. et al., Geschäftsprozesse, 2020, S. 45 f.", "'et al.' and 'f.'"),
                      ("Cf. Beispielverein e. V., Fragen, n. d.", "'n. d.' for 'o. J.'"),
                      ("Source: In Anlehnung an Probe, C., Prozessmodelle, 2018, S. 105", "'Source:' below a figure"),
                      ("Table 1: Vergleich der Varianten", "'Table 1:' caption"),
                      ("Cf. DeepL Write, Zugriff am 01.11.2023.", "revised AI content 'Cf.'"),
                      ("Theisen, Manuel René (Wissenschaftliches Arbeiten, 2021): Wissenschaftliches Arbeiten – "
                       "Erfolgreich bei Bachelor- und Masterarbeiten, 18th ed., München: Vahlen, 2021", "'18th ed.'"),
                      ("in: Herausgeber, Heinz, Zweit, Friedrich (eds.), Investment Banking, 2012, pp. 277–294",
                       "'(eds.)', 'pp.'"),
                      ("in: Zeitschrift für Beispielforschung, 70 (2018), no. 4, pp. 101–118", "'no.' for 'Nr.'"),
                      (", https://example.org/faq (no date) [accessed 2024-01-15]", "'no date', 'accessed'"),
                      ("Cf. Anon., Handbuch, 2020, S. 3.", "'Anon.' for 'o. V.'"),
                      ("Anon. (Handbuch, 2020): Anonymes Handbuch, n. p.: Beispielverlag, 2020", "'n. p.' for 'o. O.'"),
                      ("Confidentiality Clause The following assignment contains confidential data relating to "
                       "internal company matters of the company named in the assignment (Muster GmbH). Therefore, the "
                       "publication of the thesis is not permitted. Outside the university, the thesis may only be "
                       "published with the prior written consent of the company.", "confidentiality clause in the "
                       "English wording of LF 1.3 and ITM 7.2 (T-11, ADR-14)"),
                      ("(Location, date) (genuine signature)", "signature line of the English clause"),
                      ("Eigenständigkeitserklärung Hiermit versichere ich", "declaration of authorship stays German "
                       "(LF 2.10: template in German only; T-11, ADR-14)")):
        r.check(f"english: '{want}' ({why})", want in et, "")
    # The example text is German and names some lists ("im Quellenverzeichnis"): list names are looked for
    # in the contents, the other strings of the class in the whole thesis.
    german_left = [s for s in ("Inhaltsverzeichnis", "Abbildungsverzeichnis", "Tabellenverzeichnis",
                               "Abkürzungsverzeichnis", "Formel- und Symbolverzeichnis", "Anhang",
                               "Literaturverzeichnis", "Rechtsprechungsverzeichnis", "Quellenverzeichnis",
                               "KI-Hilfsmittelverzeichnis", "Sperrvermerk") if s in etoc]
    german_left += [s for s in ("Quelle:", "Vgl. ", "Abbildung 1:", "Tabelle 1:", "Formel 1:", "Anhang I",
                                "Internetquellen Beispielverein", "[Zugriff", ", o. J.", "Aufl.", "(Hrsg.)",
                                "Nr. 4", "Matrikelnummer", "Abgabedatum", "Erstgutachter", "LaTeX-Vorlage",
                                "Sperrvermerk", "(Ort, Datum)", "Eigenhändige Unterschrift")
                    if s in et]
    r.check("english: no German string of the class left in the thesis", not german_left, " | ".join(german_left))
    est = flat(page_text(en / "seminar.pdf", 1))
    ewc = wordcount(en / "seminar.aux")
    r.check("english: seminar title page 'Seminar Paper … in the module …', 'Supervisor', 'Semester', "
            "'Number of words n (target 4,000)' with the English thousands separator (ADR-19)",
            all(s in est for s in ("FOM University of Applied Sciences for Economics and Management",
                                   "Seminar Paper in the degree programme Wirtschaftsinformatik in the module "
                                   "Wissenschaftliches Arbeiten on the subject Titel der Seminararbeit by Vorname "
                                   "Nachname", "Supervisor Matriculation number Semester Submission date Number of "
                                   "words Prof. Dr. Vorname Nachname 123456 Wintersemester 2026/27 1. März 2027 "
                                   f"{ewc} (target 4,000)"))
            and "Betreuer" not in est, est)
    ext = flat(page_text(en / "expose.pdf", 1))
    r.check("english: exposé title page 'Exposé for the Bachelor Thesis as an examination in the module …'",
            "Exposé for the Bachelor Thesis as an examination in the module Exposé to obtain the academic degree "
            "Bachelor of Science (B.Sc.) in the degree programme Wirtschaftsinformatik at FOM University of Applied "
            "Sciences for Economics and Management" in ext and "submitted to Prof. Dr. Vorname Nachname" in ext, ext)
    extoc = flat(page_text(en / "expose.pdf", 2))
    r.check("english: exposé back matter as numbered chapters '6 Bibliography', '7 Internet Sources', "
            "'8 List of AI Tools' (ADR-11)",
            re.search(r"6 Bibliography ?\.+ ?\d+ 7 Internet Sources ?\.+ ?\d+ 8 List of AI Tools", extoc) is not None,
            extoc[:400])

    # check-thesis.sh reports in the language of the paper (T-12): the same checks, English messages; the
    # BusyBox tools give the same report (T-9).
    for main, wants in (("thesis.tex", ("thesis.tex: type=bachelor, citestyle=chicago, guide=general, ", " text file(s)",
                                        "❌ Scope: ", "✅ Font: all characters present",
                                        "✅ All references and citations resolved",
                                        "✅ Every source has a keyword (field shorttitle, Zotero \"Short Title\")",
                                        "✅ Every heading is followed by text before the next subheading",
                                        "✅ No figure or table at the start of a section",
                                        "✅ Every divided level of the outline has at least two points",
                                        "✅ Every figure, table and formula has a source line",
                                        "✅ Every displayed formula is in a formula block with a caption (formula)",
                                        "✅ AI tools: ", "ℹ️  Citations with a page: ")),
                        ("seminar.tex", ("Scope: ", "words of text, target 4000")),
                        ("expose.tex", ("words of text, target 1500 (±15 %: 1275–1725)",))):
        echk = subprocess.run(["bash", "scripts/check-thesis.sh", main], cwd=en, capture_output=True, text=True)
        eposix = subprocess.run(["bash", "scripts/check-thesis.sh", main], cwd=en, capture_output=True, text=True,
                                env=posix_env)
        missing_en = [w for w in wants if w not in echk.stdout]
        german_msg = [w for w in ("Umfang", "Wörter", "Schrift:", "Stichwort", "Überschrift", "Quellenzeile",
                                  "KI-Hilfsmittel:", "Zitate mit", "Textdatei") if w in echk.stdout]
        r.check(f"check-thesis.sh {main} with language=english: English messages, no German one (T-12)",
                not missing_en and not german_msg and not echk.stderr,
                f"missing {missing_en} german {german_msg} {echk.stderr[-200:]} {echk.stdout[:300]}")
        r.check(f"check-thesis.sh {main} with language=english: same report with BusyBox tools (macOS, T-9, T-12)",
                eposix.returncode == echk.returncode and eposix.stdout == echk.stdout and not eposix.stderr,
                (eposix.stderr or eposix.stdout)[-300:])

    # The same source in German: "o. V." is one name, not given name "o." and family name "V."
    nav = variant(work, "noauthor")
    add_anonymous(nav)
    res = build(nav, "thesis.tex")
    navt = pdf_flat(nav / "thesis.pdf") if res.returncode == 0 else ""
    r.check("no author and no place: 'Vgl. o. V., Handbuch, 2020, S. 3.' and 'o. V. (Handbuch, 2020): Anonymes "
            "Handbuch, o. O.: Beispielverlag, 2020' (LF 2.6)",
            "Vgl. o. V., Handbuch, 2020, S. 3." in navt
            and "o. V. (Handbuch, 2020): Anonymes Handbuch, o. O.: Beispielverlag, 2020" in navt,
            " | ".join(re.findall(r".{40}Handbuch.{60}", navt)[:2]))

    ehv = variant(work, "english-harvard", **{"citestyle=chicago": "citestyle=harvard, language=english"})
    res = build(ehv, "thesis.tex")
    eht = pdf_flat(ehv / "thesis.pdf") if res.returncode == 0 else ""
    r.check("english harvard: '(cf. Theisen, 2021, S. 179–193)', '(see Mustermann, 2019, S. 438 ff.)', "
            "'(cf. DeepL Write, …)'",
            res.returncode == 0 and "(cf. Theisen, 2021, S. 179–193)" in eht
            and "(see Mustermann, 2019, S. 438 ff.)" in eht and "(cf. DeepL Write, Zugriff am 01.11.2023)" in eht,
            res.stdout[-300:])
    eie = variant(work, "english-ieee", **{"citestyle=chicago": "citestyle=ieee, language=english"})
    res = build(eie, "thesis.tex")
    eit = pdf_flat(eie / "thesis.pdf") if res.returncode == 0 else ""
    eielog = (eie / "thesis.log").read_text(encoding="utf-8", errors="replace") if res.returncode == 0 else ""
    r.check("english ieee: '[cf. 2, S. 179–193]', '[see 3, S. 438 ff.]', 'cf. [4, S. 280], [5, S. 105]', "
            "heading 'Bibliography', no warnings",
            res.returncode == 0 and "[cf. 2, S. 179–193]" in eit and "[see 3, S. 438 ff.]" in eit
            and "cf. [4, S. 280], [5, S. 105]" in eit and "Bibliography [1]" in eit and not warnings_of(eielog),
            res.stdout[-300:] + " | ".join(warnings_of(eielog)[:3]))
    eim = variant(work, "english-itm", **{"citestyle=chicago": "citestyle=chicago-short, guide=itm, language=english"})
    res = build(eim, "thesis.tex")
    eimt = pdf_flat(eim / "thesis.pdf") if res.returncode == 0 else ""
    eimtoc = flat(page_text(eim / "thesis.pdf", 2) + page_text(eim / "thesis.pdf", 3)) if res.returncode == 0 else ""
    r.check("english itm: 'List of Algorithms', 'List of Listings', 'List of AI Tools', 'Glossary' in the contents",
            all(s in eimtoc for s in ("List of Algorithms", "List of Listings", "List of AI Tools", "Glossary")),
            eimtoc[:400])
    r.check("english itm: 'Algorithm 1: …' and 'Listing 1: …' in the caption and in the list, chicago-short "
            "footnote 'Cf. Theisen, 2021, S. 179–193.'",
            eimt.count("Algorithm 1: Euklidischer Algorithmus (Pseudocode)") == 2
            and eimt.count("Listing 1: Euklidischer Algorithmus (Java)") == 2
            and "Algorithmus 1:" not in eimt and "Quelltext 1:" not in eimt
            and "Cf. Theisen, 2021, S. 179–193." in eimt,
            " | ".join(re.findall(r".{20}(?:Algorithm|Listing|Algorithmus|Quelltext) 1:.{30}", eimt)))
    blang = variant(work, "badlanguage", **{"citestyle=chicago": "citestyle=chicago, language=french"})
    res = subprocess.run(["lualatex", "-interaction=nonstopmode", "thesis.tex"], cwd=blang,
                         capture_output=True, text=True)
    blog = (blang / "thesis.log").read_text(encoding="utf-8", errors="replace")
    r.check("an unknown language stops with an error", res.returncode != 0
            and "Unknown value `french' for option language" in blog, blog[-300:])

    # ---- Internet sources by URL only (onlinestyle=url, LF 2.6 variant and Anhang 12, T-10): "Vgl. URL,
    #      Zugriff am TT.MM.JJJJ." in the citation, the same without full stop under "Internetquellen". The
    #      addresses of the copy sort differently by name, by the raw URL and by the URL without "www.":
    #      only the URL without scheme and "www." puts a.example first.
    def url_variant(name: str, opts: str, keyword: bool = True) -> Path:
        d = variant(work, name, **{"citestyle=chicago": opts})
        b = (d / "references.bib").read_text(encoding="utf-8")
        b = b.replace("https://example.org/zitierweise", "https://www.a.example/zitierweise").replace(
            "https://example.org/faq", "http://b.example/faq")
        if not keyword:
            b = b.replace("  shorttitle = {Zitierweise},\n", "").replace("  shorttitle = {Fragen},\n", "")
        (d / "references.bib").write_text(b, encoding="utf-8")
        ch = d / "chapters" / "02-grundlagen.tex"
        ch.write_text(ch.read_text(encoding="utf-8").replace(
            "\\citecf{verein_oj}", "\\citecf{verein_oj} Wörtlich.\\citeq[S.~2]{verein_oj}"), encoding="utf-8")
        return d

    url_cases = [("url-chicago", "citestyle=chicago, onlinestyle=url", False),
                 ("url-chicago-short", "citestyle=chicago-short, onlinestyle=url, ibid", True),
                 ("url-harvard-en", "citestyle=harvard, onlinestyle=url, language=english", True),
                 ("url-ieee", "citestyle=ieee, onlinestyle=url", True)]
    url_dirs = {n: url_variant(n, o, k) for n, o, k in url_cases}
    with ThreadPoolExecutor(max_workers=4) as pool:
        url_res = dict(zip(url_dirs, pool.map(lambda d: build(d, "thesis.tex"), url_dirs.values())))
    url_text = {n: pdf_flat(d / "thesis.pdf") if url_res[n].returncode == 0 else "" for n, d in url_dirs.items()}
    url_log = {n: (d / "thesis.log").read_text(encoding="utf-8", errors="replace")
               if (d / "thesis.log").exists() else "" for n, d in url_dirs.items()}
    for n in url_dirs:
        r.check(f"onlinestyle=url: {n} builds", url_res[n].returncode == 0, url_res[n].stdout[-300:])
    ut = url_text["url-chicago"]
    for want, why in (("Vgl. https://www.a.example/zitierweise, Zugriff am 17.03.2021.", "footnote 'Vgl. URL, Zugriff am …'"),
                      ("Vgl. http://b.example/faq, Zugriff am 15.01.2024.", "an entry without date as well"),
                      ("Internetquellen https://www.a.example/zitierweise, Zugriff am 17.03.2021 "
                       "http://b.example/faq, Zugriff am 15.01.2024 ", "list without full stop, sorted by the address "
                                                                       "without 'https://' and 'www.'")):
        r.check(f"onlinestyle=url chicago: '{want}' ({why}, LF 2.6, Anhang 12)", want in ut + " ",
                " | ".join(re.findall(r".{30}(?:a\.example|b\.example).{40}", ut)[:4]))
    r.check("onlinestyle=url chicago: direct quotation 'http://b.example/faq, Zugriff am 15.01.2024, S. 2.' "
            "without 'Vgl.' (LF 2.6)",
            re.search(r"(?<!Vgl\. )http://b\.example/faq, Zugriff am 15\.01\.2024, S\. 2\.", ut) is not None)
    r.check("onlinestyle=url chicago: no keyword, title or '[Zugriff' of the full entry, no warnings",
            ut != "" and not any(s in ut for s in ("Beispielseite", "Häufige Fragen", "[Zugriff", "<http"))
            and not warnings_of(url_log["url-chicago"]), " | ".join(warnings_of(url_log["url-chicago"])[:3]))
    uchk = subprocess.run(["bash", "scripts/check-thesis.sh", "thesis.tex"], cwd=url_dirs["url-chicago"],
                          capture_output=True, text=True)
    r.check("check-thesis.sh asks for no keyword of an Internet source with onlinestyle=url",
            "Jede Quelle hat ein Stichwort" in uchk.stdout, uchk.stdout[:600])
    ust = url_text["url-chicago-short"]
    r.check("onlinestyle=url chicago-short: 'Vgl. https://…, Zugriff am …', then 'Ebd., S. 2.' with ibid",
            "Vgl. http://b.example/faq, Zugriff am 15.01.2024. Ebd., S. 2." in ust,
            " | ".join(re.findall(r".{30}b\.example.{40}", ust)[:3]))
    uht = url_text["url-harvard-en"]
    nows = lambda s: "".join(s.split())  # noqa: E731 - a URL in the text may break at any letter
    r.check("onlinestyle=url harvard, english: '(cf. https://…, accessed 2021-03-17)', list "
            "'Internet Sources https://…, accessed …'",
            all(nows(s) in nows(uht) for s in (
                "(cf. https://www.a.example/zitierweise, accessed 2021-03-17)",
                "Wörtlich. (http://b.example/faq, accessed 2024-01-15, S. 2)",
                "Internet Sources https://www.a.example/zitierweise, accessed 2021-03-17 http://b.example/faq, "
                "accessed 2024-01-15")),
            " | ".join(re.findall(r".{30}(?:a\.example|b\.example).{40}", uht)[:4]))
    r.check("onlinestyle=url harvard: a URL in the justified text is not letter-spaced",
            uht != "" and re.search(r"[ab] \. example|http s? ?: //", uht) is None,
            " | ".join(re.findall(r".{20}example.{20}", uht)[:3]))
    uit = url_text["url-ieee"]
    r.check("onlinestyle=url ieee: a warning, IEEE's own format stays",
            "onlinestyle=url has no effect with citestyle=ieee" in url_log["url-ieee"]
            and "„Beispielseite zur Zitierweise,“ besucht am 2021-03-17" in uit and "Zugriff am" not in uit
            .replace("Zugriff am 01.11.2023", ""), " | ".join(re.findall(r".{40}a\.example.{20}", uit)[:2]))

    # ---- A bibliography from \nocite only (T-19): every list appears, with guide=itm the one list
    nc_dirs = {}
    for n, opts in (("nocite", ""), ("nocite-itm", "[guide=itm]")):
        d = work / n
        d.mkdir()
        copy_template(d)
        (d / "nocite.tex").write_text((FIXTURES / "nocite.tex").read_text(encoding="utf-8").replace(
            "\\documentclass{fom-latex}", f"\\documentclass{opts}{{fom-latex}}"), encoding="utf-8")
        nc_dirs[n] = d
    with ThreadPoolExecutor(max_workers=2) as pool:
        nc_res = dict(zip(nc_dirs, pool.map(lambda d: build(d, "nocite.tex"), nc_dirs.values())))
    nct = {n: pdf_flat(d / "nocite.pdf") if nc_res[n].returncode == 0 else "" for n, d in nc_dirs.items()}
    r.check("\\nocite only: bibliography, Internet sources, Rechtsprechungs- and Quellenverzeichnis appear",
            all(s in nct["nocite"] for s in ("Literaturverzeichnis Theisen, Manuel René", "Internetquellen Muster, Erika",
                                             "Rechtsprechungsverzeichnis BVerfG", "Quellenverzeichnis Gesetz über")),
            nc_res["nocite"].stdout[-200:] + nct["nocite"][-400:])
    r.check("\\nocite only, guide=itm: the one list with all four entries (ITM 6.3)",
            re.search(r"Literaturverzeichnis .*BVerfG.*Gesetz über.*Muster, Erika.*Theisen", nct["nocite-itm"])
            is not None, nct["nocite-itm"][-400:])

    # ---- B-12: a contents page that the heading of the list of court decisions moves onto a second
    # page. Up to 0.3.5 biber ran twice, that heading reached the contents one run later, and latexmk
    # stopped at its limit of 5 LuaLaTeX runs ("Maximum runs of lualatex reached").
    ce = work / "contents-edge"
    ce.mkdir()
    copy_template(ce)
    shutil.copy2(FIXTURES / "contents-edge.tex", ce / "contents-edge.tex")
    ce_res = build(ce, "contents-edge.tex")
    ce_out = ce_res.stdout + ce_res.stderr
    ce_pdf = ce / "contents-edge.pdf"
    ce_p2 = page_text(ce_pdf, 2) if ce_pdf.exists() else ""
    r.check("contents-edge fixture: the second contents page holds only the Rechtsprechungsverzeichnis",
            "Rechtsprechungsverzeichnis" in ce_p2 and "Literaturverzeichnis" not in ce_p2
            and "Abkürzungsverzeichnis" not in ce_p2, flat(ce_p2)[:120])
    r.check("contents onto a second page by the lists: latexmk settles, one biber run (B-12)",
            ce_res.returncode == 0 and "Maximum runs" not in ce_out
            and len(re.findall(r"Run number \d+ of rule 'biber", ce_out)) == 1,
            " | ".join(re.findall(r"Maximum runs[^\n]*|Run number \d+ of rule '[^']+'", ce_out)))

    # ---- T-33: latexmkrc allows up to 8 LuaLaTeX runs; the fixture settles in the 7th (latexmk's
    # default of 5 stops it with "Maximum runs of lualatex reached").
    rn = work / "runs"
    rn.mkdir()
    copy_template(rn)
    shutil.copy2(FIXTURES / "runs.tex", rn / "runs.tex")
    rn_res = build(rn, "runs.tex")
    rn_out = rn_res.stdout + rn_res.stderr
    rn_runs = len(re.findall(r"Run number \d+ of rule 'lualatex'", rn_out))
    r.check("latexmkrc: a document that settles in the 7th LuaLaTeX run builds (up to 8 runs, T-33)",
            rn_res.returncode == 0 and "Maximum runs" not in rn_out and rn_runs == 7,
            f"exit {rn_res.returncode}, {rn_runs} runs; " + " | ".join(re.findall(r"Maximum runs[^\n]*", rn_out)))

    # ---- Word count: the fixture has exactly 12 words of text (LF 1.2 (10))
    wd = work / "wc"
    wd.mkdir()
    copy_template(wd)
    shutil.copy2(FIXTURES / "wordcount.tex", wd / "wordcount.tex")
    res = build(wd, "wordcount.tex")
    aux = (wd / "wordcount.aux").read_text(encoding="utf-8") if (wd / "wordcount.aux").exists() else ""
    wc = re.findall(r"\\fom@wordcount\{(\d+)\}", aux)
    r.check("word count: text only, without headings, captions, tables, footnotes (LF 1.2 (10))",
            res.returncode == 0 and wc[-1:] == ["12"], f"{wc}")

    # ---- Calibration of the vertical measurements above
    cd = work / "cal"
    cd.mkdir()
    copy_template(cd)
    shutil.copy2(FIXTURES / "calibrate.tex", cd / "calibrate.tex")
    res = subprocess.run(["lualatex", "-interaction=nonstopmode", "calibrate.tex"], cwd=cd,
                         capture_output=True, text=True)
    mark = [w for w in words(cd / "calibrate.pdf", 1) if w[4] == "X"] if res.returncode == 0 else []
    r.check("calibration: a 12 bp word at baseline 100 bp has its box top at 100 - 8.328 bp",
            bool(mark) and near(mark[0][1], 100 - ASCENT_BOX_12, 0.02), f"{mark}")
    # The bold face differs: Times New Roman Bold 7.944 bp, Tinos Bold 8.328 bp (measured).
    bold = [w for w in words(cd / "calibrate.pdf", 1) if w[4] == "B"] if res.returncode == 0 else []
    r.check("calibration: the bold face (captions) measured, between 7.9 and 8.4 bp",
            bool(bold) and 7.9 <= 100 - bold[0][1] <= 8.4, f"{bold}")
    ascent_bold = 100 - bold[0][1] if bold else ASCENT_BOX_12
    # Word puts the first baseline 11.34 bp below the top margin (ascent and line gap of Times New
    # Roman 12 pt), measured in the guide's own PDF (LF Anhang 12) and the Muster Seminararbeit (ADR-9).
    # Measured on the calibration page, which starts with body text in the regular face; the page
    # breaks of the example decide nothing.
    first = next((w for w in words(cd / "calibrate.pdf", 1) if w[4] == "Text."), None) if res.returncode == 0 else None
    r.check("first baseline of a page 4 cm + 11.34 bp from the top edge, as in Word (LF 1.2 (9), ADR-9)",
            first is not None and near(first[1] + ASCENT_BOX_12, TOP + 11.34, 0.3), f"{first}")

    # ---- Formulas measured (LF 2.5, ADR-6): a double line of 27.6 bp per formula line, 27.6 + 6 bp
    #      from the text line before and after, indent 1 cm, number at the right margin
    fd = work / "formulas"
    fd.mkdir()
    copy_template(fd)
    shutil.copy2(FIXTURES / "formulas.tex", fd / "formulas.tex")
    res = build(fd, "formulas.tex")
    fpdf = fd / "formulas.pdf"
    r.check("formula fixture builds", res.returncode == 0, res.stdout[-300:])
    flog = (fd / "formulas.log").read_text(encoding="utf-8", errors="replace") if res.returncode == 0 else ""
    r.check("formula fixture: no warnings", res.returncode == 0 and not warnings_of(flog),
            " | ".join(warnings_of(flog)[:3]))
    pf1 = find_page(fpdf, "Textzeile vor der beschrifteten") if res.returncode == 0 else 0
    fw = words(fpdf, pf1) if pf1 else []

    def base(word: str, nth: int = 0, ascent: float = ASCENT_BOX_12) -> float | None:
        """Baseline of a word in the body font (box top + calibrated ascent)."""
        hits = [w for w in fw if w[4] == word]
        return hits[nth][1] + ascent if len(hits) > nth else None

    def gap(a: float | None, b: float | None, want: float) -> bool:
        return a is not None and b is not None and near(b - a, want, 0.1)

    cap_y, n1, n1a, src_y = base("binomische", ascent=ascent_bold), base("(1)"), base("(1a)"), base("Quelle:")
    pre_y = base("beschrifteten")
    r.check("formula: text line to the caption 32.7 bp as in Word (LF example p. 15, LF 1.2 (2b), T-17)",
            gap(pre_y, cap_y, 32.7), f"{pre_y} {cap_y}")
    r.check("formula: caption line to the first formula line 6 + 27.6 = 33.6 bp (LF 1.2 (2b), 2.5)",
            gap(cap_y, n1, 33.6), f"{cap_y} {n1}")
    r.check("formula: lines of a formula 27.6 bp apart, a double line (LF 2.5 '2facher Zeilenabstand')",
            gap(n1, n1a, 27.6), f"{n1} {n1a}")
    r.check("formula: last formula line to the source line 33.6 bp (LF 2.5)", gap(n1a, src_y, 33.6),
            f"{n1a} {src_y}")
    before, n2, after = base("Gleichung:"), base("(2)"), base("nach")
    r.check("equation in the text: 33.6 bp from the text line before (LF 2.5, ADR-6)",
            gap(before, n2, 33.6), f"{before} {n2}")
    r.check("equation in the text: 33.6 bp to the text line after (LF 2.5, ADR-6)",
            gap(n2, after, 33.6), f"{n2} {after}")
    first_glyph = min((w[0] for w in fw if n1 is not None and near(w[1] + ASCENT_BOX_12, n1, 4)
                       and w[4] not in ("(1)",)), default=None)
    r.check("formula indented by 1 cm (LF 2.5)", first_glyph is not None and near(first_glyph, LEFT + CM, 0.6),
            f"{first_glyph}")
    num = [w for w in fw if w[4] in ("(1)", "(1a)", "(2)") and w[0] > (LEFT + RIGHT) / 2]
    r.check("number in round brackets at the right margin (LF 2.5)",
            len(num) == 3 and all(near(w[2], RIGHT, 0.6) for w in num), f"{[(w[4], w[2]) for w in num]}")
    flab = [w for w in fw if w[4] == "Formel" and cap_y is not None
            and near(w[1] + ascent_bold, cap_y, 0.5)]
    r.check("formula caption left at the margin (LF 1.2 (8))", bool(flab) and near(flab[0][0], LEFT, 0.5))
    ft = flat(page_text(fpdf, pf1)) if pf1 else ""
    r.check("references: Formel~\\ref gives 1, \\eqref the line '(1)', '(1a)', next equation '(2)'",
            "Verweis auf Formel 1, die Gleichung (1) und die Umformung (1a)." in ft
            and "(Gleichung (2))" in ft, ft[-300:])
    p_ffl = find_page(fpdf, "Formel- und Symbolverzeichnis Formel 1") if pf1 else 0
    fl = flat(page_text(fpdf, p_ffl)) if p_ffl else ""
    r.check("fixture: list of formulas and symbols, the symbols in two columns (LF 2.5)",
            re.fullmatch(r"Formel 1: Erste binomische Formel ?\.{3,} ?1", line_of(fpdf, p_ffl, "binomische")) is not None
            and "Erster Summand" in fl and "Zweiter Summand" in fl
            and [round(w[0], 1) for w in words(fpdf, p_ffl) if w[4] in ("Erster", "Zweiter")]
            == [round(LEFT + 2.5 * CM, 1)] * 2, fl[:300])

    # ---- Captions above figures, tables and formulas: 32.7 bp below the text line before them, with
    #      or without descenders in that line (LF p. 15, T-17, T-25, ADR-9); guide=itm: tables only
    #      (figure captions below, ITM 5.7)
    for guide in ("general", "itm"):
        cd2 = work / f"floats-{guide}"
        cd2.mkdir()
        copy_template(cd2)
        (cd2 / "floats.tex").write_text((FIXTURES / "floats.tex").read_text(encoding="utf-8").replace(
            "\\documentclass{fom-latex}", f"\\documentclass[guide={guide}]{{fom-latex}}"), encoding="utf-8")
        res = build(cd2, "floats.tex")
        flpdf = cd2 / "floats.pdf"
        flog = (cd2 / "floats.log").read_text(encoding="utf-8", errors="replace") if res.returncode == 0 else ""
        r.check(f"float fixture, guide={guide}: builds without warnings", res.returncode == 0 and not warnings_of(flog),
                res.stdout[-300:] + " | ".join(warnings_of(flog)[:3]))
        pfl = find_page(flpdf, "Textzeile mit Unterlängen vor der Abbildung") if res.returncode == 0 else 0
        flw = words(flpdf, pfl) if pfl else []

        def bl(word: str, nth: int = 0, ascent: float = ASCENT_BOX_12) -> float | None:
            hits = [w for w in flw if w[4] == word]
            return hits[nth][1] + ascent if len(hits) > nth else None

        pairs = [("table after a line without descenders", bl("Textzeile", 1), bl("Tabelle", ascent=ascent_bold)),
                 ("formula after a line with descenders", bl("Textzeile", 3), bl("Formel", ascent=ascent_bold))]
        if guide == "general":
            pairs += [("figure after a line with descenders", bl("Textzeile", 0), bl("Abbildung", 0, ascent_bold)),
                      ("figure after a line without descenders", bl("Textzeile", 2), bl("Abbildung", 1, ascent_bold))]
        for what, a, b in pairs:
            r.check(f"guide={guide}: caption 32.7 bp below the text line, {what} (LF p. 15, T-25)",
                    a is not None and b is not None and near(b - a, 32.7, 0.1), f"{a} {b}")

    # ---- Landscape figure and table (B-7): a page of their own shown in landscape (/Rotate 90), the
    #      text runs on to the end of its page, the page number upright in the header of the page read in
    #      landscape (LF 1.2 (10)), captions in the lists. pdftotext reports a turned page in the
    #      coordinates of the page as shown: 841.89 bp wide, the text 2 cm from the left (the bottom
    #      margin), 4 cm from the top (the binding).
    lsd = work / "landscape"
    lsd.mkdir()
    copy_template(lsd)
    shutil.copy2(FIXTURES / "landscape.tex", lsd / "landscape.tex")
    res = build(lsd, "landscape.tex")
    lpdf = lsd / "landscape.pdf"
    llog = (lsd / "landscape.log").read_text(encoding="utf-8", errors="replace") if res.returncode == 0 else ""
    r.check("landscape fixture builds without warnings", res.returncode == 0 and not warnings_of(llog),
            res.stdout[-300:] + " | ".join(warnings_of(llog)[:3]))
    rot = {}
    if res.returncode == 0:
        info = subprocess.run(["pdfinfo", "-f", "1", "-l", str(page_count(lpdf)), str(lpdf)],
                              capture_output=True, text=True, check=True).stdout
        rot = {int(p): int(a) for p, a in re.findall(r"^Page +(\d+) rot: +(-?\d+)", info, re.M)}
    p_fig = find_page(lpdf, "Abbildung 1: Querabbildung Quelle") if rot else 0
    p_tab = find_page(lpdf, "Tabelle 1: Quertabelle Alpha") if rot else 0
    r.check("landscape: /Rotate 90 on the pages of the landscape figure and table only",
            p_fig > 0 and p_tab > 0 and {p for p, a in rot.items() if a == 90} == {p_fig, p_tab}
            and all(a == 0 for p, a in rot.items() if p not in (p_fig, p_tab)), f"{rot} {p_fig} {p_tab}")
    p_text = find_page(lpdf, "Textzeile vor der Querabbildung") if rot else 0
    r.check("landscape: no page break before the floats, the text after them stays on the same page",
            p_text > 0 and find_page(lpdf, "Textzeile nach der Quertabelle") == p_text
            and p_fig == p_text + 1 and p_tab == p_text + 2, f"{p_text} {p_fig} {p_tab}")
    text_h = PAGE_H - TOP - 2 * CM
    for what, pg in (("figure", p_fig), ("table", p_tab)):
        lw = words(lpdf, pg) if pg else []
        head = [w for w in lw if w[1] < TOP - 20]
        num = str(pg - p_text + 1) if pg else ""
        r.check(f"landscape {what}: page number {num or '?'} alone in the header, centred over the text of the "
                f"page read in landscape, its baseline 2 cm + 11.34 bp from the binding edge (LF 1.2 (10))",
                len(head) == 1 and head[0][4] == num
                and near((head[0][0] + head[0][2]) / 2, 2 * CM + text_h / 2, 0.6)
                and near(head[0][1] + ASCENT_BOX_12, 2 * CM + 11.34, 0.3), f"{head}")
        r.check(f"landscape {what}: the page number is upright (taller than wide)",
                len(head) == 1 and head[0][3] - head[0][1] > head[0][2] - head[0][0], f"{head}")
        cap = [w for w in lw if w[4] in ("Abbildung", "Tabelle")]
        src = [w for w in lw if w[4] == "Quelle:"]
        r.check(f"landscape {what}: caption at the top of the text at the binding, the source below it",
                bool(cap) and bool(src) and near(cap[0][0], 2 * CM, 0.6) and TOP < cap[0][1] < TOP + 20
                and src[0][1] > cap[0][1], f"{cap[:1]} {src[:1]}")
    p_after = find_page(lpdf, "Textzeile auf der Seite nach den Querseiten") if rot else 0
    ah = header(lpdf, p_after) if p_after else []
    r.check("landscape: the page after the turned pages is upright with its page number at the top",
            p_after == p_tab + 1 and rot.get(p_after) == 0 and len(ah) == 1
            and near((ah[0][0] + ah[0][2]) / 2, (LEFT + RIGHT) / 2, 0.6), f"{p_after} {ah}")
    llf = pdf_flat(lpdf) if rot else ""
    r.check("landscape: figure and table in their lists with the page of the turned page (LF 2.3)",
            re.search(rf"Abbildung 1: Querabbildung ?\.{{3,}} ?{p_fig - p_text + 1}\b", llf) is not None
            and re.search(rf"Tabelle 1: Quertabelle ?\.{{3,}} ?{p_tab - p_text + 1}\b", llf) is not None, llf[:400])
    tinfo = subprocess.run(["pdfinfo", "-f", "1", "-l", str(page_count(thesis)), str(thesis)],
                           capture_output=True, text=True).stdout
    trot = [int(p) for p, a in re.findall(r"^Page +(\d+) rot: +(-?\d+)", tinfo, re.M) if a == "90"]
    r.check("example thesis: one landscape page, the figure 'Zeitstrahl des Projekts (Querformat)' (B-7)",
            len(trot) == 1 and "Abbildung 2: Zeitstrahl des Projekts" in flat(page_text(thesis, trot[0])), f"{trot}")
    lchk = subprocess.run(["bash", "scripts/check-thesis.sh", "landscape.tex"], cwd=lsd, capture_output=True,
                          text=True) if rot else None
    r.check("check-thesis.sh: landscape figure and table have their source lines",
            lchk is not None and "✅ Jede Abbildung, Tabelle und Formel hat eine Quellenzeile" in lchk.stdout,
            lchk.stdout[-500:] if lchk else "")

    # ---- URLs in the bibliography (LF 2.6, B-6): font of the text, no break inside or directly after
    #      "https://". The entry below put "<https:" at the end of a line up to 0.3.1; no "<>" since 0.3.3 (B-10).
    ud = work / "urls"
    ud.mkdir()
    copy_template(ud)
    with open(ud / "references.bib", "a", encoding="utf-8") as f:
        f.write("\n@online{lange_url,\n  author = {Netz, Nora and Scheufele, Marc and Engler, Barbara},\n"
                "  shorttitle = {Index},\n  title = {Digitalisierung der Wirtschaft in Deutschland – "
                "Digitalisierungsindex 2024 (Langfassung)},\n  date = {2024-12},\n  url = {https://www.example.org/"
                "fileadmin/user_upload/Studien/Gutachten/PDF/2024/Ergebnisbericht_Digitalisierungsindex_2024_"
                "Langfassung.pdf},\n  urldate = {2026-12-08},\n}\n")
        # B-11: URLs whose last part ends at every position of a line, so that for some of them
        # "(2024-12)" still fits behind the end of the URL but "[Zugriff 2026-12-08]" does not.
        for n in range(30, 102, 3):
            f.write(f"\n@online{{blk{n:03d},\n  author = {{Block, Bernd}},\n  shorttitle = {{Block{n:03d}}},\n"
                    f"  title = {{Blockprobe}},\n  date = {{2024-12}},\n  url = {{https://example.org/{'a' * n}}},\n"
                    "  urldate = {2026-12-08},\n}\n")
    blk_keys = [f"blk{n:03d}" for n in range(30, 102, 3)]
    (ud / "urls.tex").write_text("\\documentclass{fom-latex}\n\\addbibresource{references.bib}\n\\begin{document}\n"
                                 "\\mainmatter\n\\chapter{Adressen}\nText.\\citecf{lange_url} Text.\\citecf{muster_2015}\n"
                                 + "".join(f"Text.\\citecf{{{k}}}\n" for k in blk_keys)
                                 + "\\makebackmatter\n\\end{document}\n", encoding="utf-8")
    res = build(ud, "urls.tex")
    upd = ud / "urls.pdf"
    r.check("URL fixture builds", res.returncode == 0, res.stdout[-300:])
    p_url = find_page(upd, "Literaturverzeichnis") if res.returncode == 0 else 0
    lines = subprocess.run(["pdftotext", "-layout", "-f", str(p_url), str(upd), "-"],
                           capture_output=True, text=True).stdout.splitlines() if p_url else []
    ends = [ln.rstrip() for ln in lines if re.search(r"https?:/{0,2}$", ln.rstrip())]
    r.check("URL: no line ends with 'https:', 'https:/' or 'https://' (B-6)",
            any("example.org/fileadmin" in ln for ln in lines) and not ends, " | ".join(ends or lines[-12:]))
    ujoin = "".join(pdf_flat(upd).split()) if p_url else ""
    r.check("URL: the whole address in the text, without '<>' ('2024),https://www.example.org/…pdf(…)[Zugriff')",
            "),https://www.example.org/fileadmin/user_upload/Studien/Gutachten/PDF/2024/Ergebnisbericht_"
            "Digitalisierungsindex_2024_Langfassung.pdf(" in ujoin, ujoin[-300:])
    links = subprocess.run(["pdfinfo", "-url", str(upd)], capture_output=True, text=True).stdout if p_url else ""
    r.check("URL: the link of the entry points to the whole address",
            "https://www.example.org/fileadmin/user_upload/Studien/Gutachten/PDF/2024/Ergebnisbericht_"
            "Digitalisierungsindex_2024_Langfassung.pdf" in links, links[-300:])
    # B-11, ADR-15: the URL begins a line of its own in the entry; "(Datum) [Zugriff …]" is never split.
    blines = [re.sub(r"\s+", " ", ln).strip() for ln in subprocess.run(
        ["pdftotext", "-layout", "-f", str(p_url), str(upd), "-"], capture_output=True,
        text=True).stdout.splitlines()] if p_url else []
    with_url = [ln for ln in blines if "https://" in ln]
    mid = [ln for ln in with_url if not ln.startswith("https://")]
    r.check("URL: every URL in the bibliography starts a line of its own (B-11)",
            len(with_url) >= len(blk_keys) + 2 and not mid, " | ".join(mid[:3] or with_url[:3]))
    block = "(2024-12) [Zugriff 2026-12-08]"
    whole = sum(block in ln for ln in blines)
    torn = [ln for ln in blines if re.search(r"\(2024-12\)$|^\[?Zugriff|\[Zugriff$|Zugriff 2026-?$|^\d\d(-\d\d)?\]", ln)]
    r.check("URL: '(2024-12) [Zugriff 2026-12-08]' never split over two lines (B-11)",
            whole == len(blk_keys) + 1 and not torn, f"{whole} of {len(blk_keys) + 1}: {' | '.join(torn[:4])}")
    r.check("URL: '(keine Datumsangabe) [Zugriff 2024-01-15]' on one line (B-11)",
            any("https://example.org/faq (keine Datumsangabe) [Zugriff 2024-01-15]" in ln
                for ln in [re.sub(r"\s+", " ", x) for x in subprocess.run(
                    ["pdftotext", "-layout", str(thesis), "-"], capture_output=True, text=True).stdout.splitlines()]))
    fonts = subprocess.run(["pdffonts", "-f", str(p_url), "-l", str(p_url), str(upd)], capture_output=True,
                           text=True).stdout if p_url else ""
    r.check("URL: in the font of the text, no typewriter font on the page (LF 2.6, Word)",
            bool(fonts) and ("TimesNewRoman" in fonts or "Tinos" in fonts)
            and not re.search(r"Mono|Courier", fonts), fonts)

    # ---- Font presets (ADR-17, T-31): one font for the whole paper (ITM 5.2.2), its size adapted so
    #      that a page holds about as much text as Times New Roman 12 pt (LF 1.2 (2a), ITM 5.2.2: about
    #      37 lines of about 60 characters, 2,200 characters a page). The expected values come from the
    #      guides and the measurement in ADR-17, the line heights from the font files themselves, not
    #      from the class.
    font_checks(work, thesis)

    # ---- Appendix (T-29): appendixbreak starts every part on a new page; \\fomappendixonly sets one part as a
    #      PDF of its own (pages from 1, nothing of the rest of the paper); without both the paper is unchanged.
    a_one = find_page(thesis, "Platzhaltertext für den ersten Anhang")
    a_two = find_page(thesis, "Platzhaltertext für den zweiten Anhang")
    r.check("appendix by default: the parts run on, 'Anhang II' on the page of 'Anhang I' (unchanged)",
            a_one > 0 and a_one == a_two, f"{a_one} {a_two}")
    ab = variant(work, "appendixbreak", **{"citestyle=chicago": "citestyle=chicago, appendixbreak"})
    ab_res = build(ab, "thesis.tex")
    ab_pdf = ab / "thesis.pdf"
    ab_one = find_page(ab_pdf, "Platzhaltertext für den ersten Anhang") if ab_res.returncode == 0 else 0
    ab_two = find_page(ab_pdf, "Platzhaltertext für den zweiten Anhang") if ab_res.returncode == 0 else 0
    r.check("appendixbreak: 'Anhang II' starts on a later page than 'Anhang I' (T-29)",
            ab_one > 0 and ab_two > ab_one, f"{ab_one} {ab_two} {ab_res.stdout[-300:]}")
    r.check("appendixbreak: the heading of each part stays with its text",
            ab_two > 0 and "Anhang II: Interviewleitfaden" in flat(page_text(ab_pdf, ab_two)))
    ao = variant(work, "appendixonly")
    ao_res = subprocess.run(["latexmk", "-jobname=only-two", "-usepretex=\\def\\fomappendixonly{II}", "thesis.tex"],
                            cwd=ao, capture_output=True, text=True)
    ao_pdf = ao / "only-two.pdf"
    ao_text = pdf_flat(ao_pdf) if ao_res.returncode == 0 else ""
    r.check("\\fomappendixonly{II}: a PDF of its own builds without warnings (T-29)",
            ao_res.returncode == 0 and not warnings_of((ao / "only-two.log").read_text(encoding="utf-8", errors="replace")),
            ao_res.stdout[-300:])
    r.check("\\fomappendixonly{II}: only 'Anhang II' with its text, nothing of the other part, the text, "
            "the lists or the bibliography",
            "Anhang II: Interviewleitfaden" in ao_text and "Platzhaltertext für den zweiten Anhang" in ao_text
            and not any(x in ao_text for x in ("Fragebogen", "Platzhaltertext: Die Einleitung", "Inhaltsverzeichnis",
                                               "Literaturverzeichnis", "KI-Hilfsmittelverzeichnis", "Eigenständigkeit")),
            ao_text[:300])
    r.check("\\fomappendixonly{II}: pages count from 1 with Arabic numbers, one page for this part",
            ao_res.returncode == 0 and page_count(ao_pdf) == 1 and "1" in page_text(ao_pdf, 1).split())
    r.check("\\fomappendixonly: the whole paper is not overwritten (own jobname)",
            not (ao / "thesis.pdf").exists() and not (ao / "thesis.aux").exists())
    an = variant(work, "appendixnumber")
    an_res = subprocess.run(["latexmk", "-jobname=only-one", "-usepretex=\\def\\fomappendixonly{1}", "thesis.tex"],
                            cwd=an, capture_output=True, text=True)
    an_text = pdf_flat(an / "only-one.pdf") if an_res.returncode == 0 else ""
    r.check("\\fomappendixonly{1}: the part by its number, 'Anhang I: Fragebogen' alone",
            "Anhang I: Fragebogen" in an_text and "Interviewleitfaden" not in an_text, an_res.stdout[-300:])
    ax = variant(work, "appendixnone")
    ax_res = subprocess.run(["latexmk", "-jobname=only-none", "-usepretex=\\def\\fomappendixonly{IX}", "thesis.tex"],
                            cwd=ax, capture_output=True, text=True)
    r.check("\\fomappendixonly{IX}: no such part is an error, not an empty PDF",
            ax_res.returncode != 0 and "No appendix part" in (ax / "only-none.log").read_text(encoding="utf-8",
                                                                                              errors="replace"))

    # ---- One title page (ADR-19, T-35): six authors in two columns, five, the fullest page, empty fields,
    #      a seventh author and the removed option and keys, signature lines, PDF metadata, the frame of
    #      \wordtarget in the build and in check-thesis.sh.
    titlepage_checks(work)


sys.exit(r.done())
