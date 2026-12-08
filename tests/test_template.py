"""Build the examples and check layout and citations against the FOM guides.

Every value checked here has a source in the class comments: the guide of
January 2024 ("LF"), the guide of the faculties IT Management and Engineering
("ITM") or the Word template "Formatvorlage Seminararbeiten" ("Word"). Word
points are PostScript points; pdftotext reports bp as well. Each build runs in
a fresh temporary directory, so the suite is repeatable.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _kit.report import Report  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = Path(__file__).resolve().parent / "fixtures"
r = Report("Template — build, layout and citations")

TEMPLATE_FILES = ["fom-latex.cls", "fom-cite-common.def", "fom-cite-chicago.def",
                  "fom-cite-harvard.def", "fom-cite-ieee.def", "thesis.tex", "seminar.tex",
                  "metadata.tex", "abbreviations.tex", "references.bib", "latexmkrc"]
TEMPLATE_DIRS = ["chapters", "seminar", "appendix", "assets", "scripts"]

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


def build(workdir: Path, *files: str) -> subprocess.CompletedProcess:
    return subprocess.run(["latexmk", *files], cwd=workdir, capture_output=True, text=True)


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


with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp) / "t"
    work.mkdir()
    copy_template(work)
    res = build(work)
    r.check("examples build (latexmk, LuaLaTeX + biber)", res.returncode == 0, res.stdout[-400:])
    thesis, seminar = work / "thesis.pdf", work / "seminar.pdf"
    for name in ("thesis", "seminar"):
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
    first = min(body_words, key=lambda w: w[1])
    r.check("first line of a page at the top margin of 4 cm (LF 1.2 (9))",
            near(first[1] + ASCENT_BOX_12, TOP + 12.38, 1.0), f"{first[1]:.2f}")
    # line pitch: 1.5 lines of Times New Roman 12 pt in Word = 20.7 bp
    pg = find_page(thesis, "Platzhaltertext. Ein längeres wörtliches Zitat")
    ys = sorted({round(w[1], 2) for w in words(thesis, pg) if 140 < w[1] < 180})
    r.check("body line pitch 20.7 bp = 1.5 lines at 12 pt (LF 1.2 (2a), Word)",
            len(ys) >= 2 and near(ys[1] - ys[0], 20.7, 0.05), f"{ys[:3]}")

    # ---- Page numbers
    hd = header(thesis, p_intro)
    r.check("text starts on Arabic page 1 (LF 1.2 (10))", [w[4] for w in hd] == ["1"], f"{hd}")
    if hd:
        x = (hd[0][0] + hd[0][2]) / 2
        r.check("page number centred over the text (Word: header, centred)",
                near(x, (LEFT + RIGHT) / 2, 0.5), f"{x:.2f}")
        r.check("page number in the header 2 cm from the top edge (Word)",
                near(hd[0][1] + ASCENT_BOX_12, 2 * CM + 10.69, 0.3), f"{hd[0][1]:.2f}")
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
    order = ["Abbildungsverzeichnis", "Tabellenverzeichnis", "Abkürzungsverzeichnis", "1 Einleitung",
             "Anhang", "Literaturverzeichnis", "KI-Hilfsmittelverzeichnis"]
    pos = [toc.find(s) for s in order]
    r.check("order: lists, text, appendix, bibliography, AI tools list (LF 1.1)",
            all(p >= 0 for p in pos) and pos == sorted(pos), f"{list(zip(order, pos))}")
    r.check("contents list the appendix parts 'Anhang I: …' (LF 2.8)",
            "Anhang I: Fragebogen" in toc and "Anhang II: Interviewleitfaden" in toc)
    r.check("Internet sources are not in the contents (LF 2.6, footnote 45)", "Internetquellen" not in toc)
    lof = flat(page_text(thesis, find_page(thesis, "Abbildungsverzeichnis Abbildung 1")))
    r.check("list of figures 'Abbildung 1: Title … page' (LF 2.3)",
            re.search(r"Abbildung 1: Beispielhafter Geschäftsprozess( \.)+ \d", lof) is not None, lof[:120])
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
    r.check("Internet source '<URL> (2015-09-30) [Zugriff 2021-03-17]' (LF 2.6)",
            "Muster, Erika (Zitierweise, 2015): Beispielseite zur Zitierweise, <https://example.org/zitierweise> "
            "(2015-09-30) [Zugriff 2021-03-17]" in lit)
    r.check("Internet source without a date '(Fragen, o. J.) … (keine Datumsangabe)' (LF 2.6)",
            "Beispielverein e. V. (Fragen, o. J.): Häufige Fragen, <https://example.org/faq> "
            "(keine Datumsangabe) [Zugriff 2024-01-15]" in lit)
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
    r.check("logo marked 'LaTeX-Vorlage inoffiziell' (not an official template)",
            "LaTeX-Vorlage inoffiziell" in t1)
    s1 = flat(page_text(seminar, 1))
    r.check("seminar title page (LF Anhang 3)",
            all(s in s1 for s in ("Berufsbegleitender Studiengang zum", "2. Semester",
                                  "Seminararbeit in Wissenschaftliches Arbeiten", "Betreuer/-in:",
                                  "Autor/-in:", "Matrikelnummer:", "Abgabedatum:")))
    aux = (work / "seminar.aux").read_text(encoding="utf-8")
    wc = re.findall(r"\\fom@wordcount\{(\d+)\}", aux)
    r.check("seminar title page shows the word count of the text (Muster Seminararbeit)",
            bool(wc) and f"Anzahl Wörter: {wc[-1]}" in s1, f"{wc} {s1[-80:]}")
    sw = words(seminar, 1)
    fom = [w for w in sw if w[4] == "FOM"]
    r.check("seminar title page left-aligned (LF Anhang 3)", bool(fom) and near(fom[0][0], LEFT, 0.5))

    # ---- check-thesis.sh on the examples
    chk = subprocess.run(["bash", "scripts/check-thesis.sh"], cwd=work, capture_output=True, text=True)
    r.check("check-thesis.sh fails on the placeholder thesis (scope)", chk.returncode == 1
            and "❌ Umfang: " in chk.stdout, chk.stdout[-300:])
    for line in ("✅ Jede Quelle hat ein Stichwort", "✅ Nach jeder Überschrift", "✅ Keine Abbildung",
                 "✅ Jede unterteilte", "✅ Jede Abbildung und Tabelle hat eine Quellenzeile",
                 "✅ KI-Hilfsmittel"):
        r.check(f"check-thesis.sh on the example: {line}", line in chk.stdout, chk.stdout[-500:])
    chk = subprocess.run(["bash", "scripts/check-thesis.sh", "seminar.tex"], cwd=work,
                         capture_output=True, text=True)
    r.check("check-thesis.sh passes the seminar example", chk.returncode == 0, chk.stdout[-500:])
    r.check("check-thesis.sh reports words and target of a seminar paper",
            re.search(r"Umfang: \d+ Wörter Text, Vorgabe 4000", chk.stdout) is not None)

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
    for line, why in (("❌ Quellen ohne Stichwort", "missing keyword (LF 2.6)"),
                      ("❌ Überschrift direkt gefolgt", "heading followed by a subheading (LF 2.2)"),
                      ("❌ Abbildung oder Tabelle direkt nach einer Überschrift", "float starts a section (LF 2.3)"),
                      ("❌ Einzelner Unterpunkt", "a single subpoint (LF 2.2)"),
                      ("❌ Ohne Quellenzeile", "figure without source (LF 2.3)"),
                      ("❌ KI im Text belegt", "AI citation without list entry (LF 2.9)")):
        r.check(f"check-thesis.sh reports: {why}", line in chk.stdout, chk.stdout[-700:])
    r.check("check-thesis.sh names the faulty sections", "Einzelner Unterpunkt" in chk.stdout
            and "Allein" in chk.stdout and "ohne_stichwort" in chk.stdout)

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

    ie = variant(work, "ieee", **{"citestyle=chicago": "citestyle=ieee"})
    res = build(ie, "thesis.tex")
    it = flat(subprocess.run(["pdftotext", str(ie / "thesis.pdf"), "-"], capture_output=True, text=True).stdout)
    r.check("ieee builds", res.returncode == 0, res.stdout[-300:])
    r.check("ieee: numbered citation with page '[2, S. 187]' (ITM 6.2)", "[2, S. 187]" in it)
    r.check("ieee: numbered bibliography '[1] A. Beispiel' (ITM 6.2)", "[1] A. Beispiel" in it)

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
    order = ["Literaturverzeichnis", "KI-Verzeichnis", "Anhang"]
    pos = [itoc.find(s + " ") for s in order]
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

    gc = variant(work, "general-confidential", **{"% \\confidential": "\\confidential"})
    res = build(gc, "thesis.tex")
    gpdf = gc / "thesis.pdf"
    p_conf = find_page(gpdf, "Sperrvermerk Die vorliegende")
    r.check("general: confidentiality clause after the lists, Roman number, in the contents (LF 1.3)",
            res.returncode == 0 and p_conf > find_page(gpdf, "Abkürzungsverzeichnis ERP")
            and re.fullmatch(r"[IVX]+", " ".join(w[4] for w in header(gpdf, p_conf))) is not None
            and "Sperrvermerk" in flat(page_text(gpdf, 2)))

    nl = variant(work, "nologo", **{"% \\logo{}": "\\logo{}"})
    res = build(nl, "thesis.tex")
    r.check("\\logo{} removes logo and mark", res.returncode == 0
            and "LaTeX-Vorlage" not in page_text(nl / "thesis.pdf", 1))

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

sys.exit(r.done())
