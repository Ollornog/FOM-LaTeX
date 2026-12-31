"""Repository hygiene: what one forgets while tidying up, a machine checks better.

The general checks and block lists live in `tests/_kit/` (written by `repokit sync`).
What is here applies to this project only.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _kit import backlog, hygiene, manifest  # noqa: E402
from _kit.report import Report  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
r = Report("Hygiene — repository")

POLICY = hygiene.lade_policy()
PROJECTS = ["FOM-LaTeX", "fom-latex"]
FILES = hygiene.getrackte_dateien(str(ROOT))

# ---- The vendored test base is unchanged (every following check comes from it)
_kit_drift = manifest.pruefe(str(ROOT))
r.check(f"tests/_kit unchanged (kit {manifest.version(str(ROOT))}; otherwise: repokit sync .)",
        not _kit_drift, " | ".join(_kit_drift[:3]))

# ---- The file list is complete (an empty list would make every check green)
_list = hygiene.pruefe_dateiliste_plausibel(FILES, root=str(ROOT))
r.check(f"file list is complete ({len(FILES)} tracked files)", not _list, " | ".join(_list[:3]))

# ---- Required files
REQUIRED = [
    "README.md", "i18n/README.de.md", "LICENSE", "CHANGELOG.md",
    "CONTRIBUTING.md", "i18n/CONTRIBUTING.de.md", "SECURITY.md", "i18n/SECURITY.de.md",
    "CODE_OF_CONDUCT.md", "i18n/CODE_OF_CONDUCT.de.md",
    "NOTICE.md", "fom-latex.cls", "fom-cite-common.def", "fom-cite-chicago.def", "fom-cite-chicago-short.def",
    "fom-cite-harvard.def", "fom-cite-ieee.def", "fom-cite-legal.def", "fom-formulas.def", "symbols.tex",
    "fom-lists.def", "fom-strings.def", "glossary.tex",
    "thesis.tex",
    "seminar.tex", "expose.tex", "group.tex", "metadata.tex",
    "references.bib", "abbreviations.tex", "latexmkrc", "assets/fom-logo.pdf",
    "docs/zotero.md", "i18n/zotero.de.md",
    "scripts/check.sh", "scripts/check-thesis.sh", "scripts/_residue_check.sh", ".githooks/pre-push",
    ".github/workflows/ci.yml", ".github/workflows/release.yml", ".github/dependabot.yml",
    "tests/_kit/hygiene.py", "tests/_kit/backlog.py", "tests/_kit/manifest.py",
    "scripts/_backlog.py", "backlog/README-KONVENTION.md", "tests/run_all.py", "tests/test_repo.py",
    "docs/logo.png", "CHEATSHEET.md", "i18n/CHEATSHEET.de.md",
]
missing = hygiene.pruefe_pflichtdateien(str(ROOT), REQUIRED)
r.check(f"required files present ({len(REQUIRED)})", not missing, " | ".join(missing))

# ---- No private infrastructure
treffer = hygiene.pruefe_private_infrastruktur(str(ROOT), FILES, POLICY, PROJECTS)
r.check("no private infrastructure", not treffer, " | ".join(sorted(set(treffer))[:4]))

# ---- Only neutral example addresses (plus the standards the docs cite)
adressen = hygiene.pruefe_adressen(str(ROOT), FILES, POLICY, zusaetzliche_hosts=[
    r"keepachangelog\.com", r"semver\.org", r"(www\.)?contributor-covenant\.org",
    r"img\.shields\.io",
    # tools named in the quick start for students
    r"(www\.)?overleaf\.com",
    # Zotero add-on named in the Zotero guide
    r"retorque\.re",
    # local installation guide: official downloads and documentation
    r"miktex\.org", r"(www\.)?tug\.org", r"(www\.)?texstudio\.org", r"mirror\.ctan\.org",
    r"strawberryperl\.com", r"code\.visualstudio\.com", r"(www\.)?zotero\.org", r"git-scm\.com",
    # package indexes the distribution packages were checked against (T-21)
    r"packages\.debian\.org", r"packages\.fedoraproject\.org", r"archlinux\.org",
    # public pages of FOM searched for an English declaration of authorship (ADR-14)
    r"(www\.)?fom\.de", r"(www\.)?fom-international\.com",
    # placeholder addresses of the fictitious Internet sources in references.bib
    r"example\.org"])
r.check("only neutral example addresses", not adressen, " | ".join(sorted(set(adressen))[:4]))
blank = hygiene.pruefe_blanke_adressen(str(ROOT), FILES, POLICY,
                                       grundstock=["keepachangelog.com", "semver.org",
                                                   "contributor-covenant.org",
                                                   # named by the kit's Python matrix source
                                                   "python.org", "devguide.python.org",
                                                   # quick start: where students write the thesis
                                                   "overleaf.com",
                                                   # local installation guide: download pages
                                                   "tug.org", "texstudio.org", "miktex.org",
                                                   "git-scm.com"])
r.check("no foreign host names without scheme", not blank, " | ".join(sorted(set(blank))[:4]))

# ---- Version: the class and the CHANGELOG name the same SemVer version
cls = (ROOT / "fom-latex.cls").read_text(encoding="utf-8")
m = re.search(r"\\ProvidesClass\{fom-latex\}\[\d{4}/\d{2}/\d{2} v(\d+\.\d+\.\d+) ", cls)
version = m.group(1) if m else None
changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
r.check(f"version {version}: class and CHANGELOG agree",
        version is not None and f"## [{version}]" in changelog)

# ---- Every module and input file of the template is in the release ZIP (Overleaf gets nothing else).
# The ZIP list is .github/release_files (release.yml reads it); the example PDFs are named in release.yml.
_release_yml = (ROOT / ".github/workflows/release.yml").read_text(encoding="utf-8")
_release = "\n".join(ln for ln in (ROOT / ".github/release_files").read_text(encoding="utf-8").splitlines()
                     if not ln.startswith("#"))
_inputs = sorted({f for f in FILES if re.fullmatch(r"fom-[a-z-]+\.def", f)}
                 | {m + ".tex" for m in re.findall(r"\\input\{([a-z-]+)\}", (ROOT / "thesis.tex").read_text(
                     encoding="utf-8")) if (ROOT / f"{m}.tex").exists()})
_missing_zip = [f for f in _inputs if not re.search(rf"(?<![\w.-]){re.escape(f)}(?![\w.-])", _release)]
r.check(f"release ZIP contains every module and input file ({len(_inputs)})", bool(_inputs) and not _missing_zip,
        " | ".join(_missing_zip))

# ---- The three examples and their chapter folders are in the release ZIP and its example PDFs
_examples = ["thesis", "seminar", "expose", "group"]
_dirs = sorted({d for e in _examples for d in re.findall(r"\\input\{([a-z]+)/", (ROOT / f"{e}.tex").read_text(
    encoding="utf-8"))})
_zip_missing = [x for x in [f"{e}.tex" for e in _examples] + _dirs
                if not re.search(rf"(?<![\w./-]){re.escape(x)}(?![\w./-])", _release)]
_pdf_missing = [e for e in _examples if f"build/{e}.pdf" not in _release_yml]
r.check(f"release: examples {', '.join(_examples)} and folders {', '.join(_dirs)} in the ZIP, each as example PDF",
        not _zip_missing and not _pdf_missing and "expose" in _dirs, f"{_zip_missing} {_pdf_missing}")

# ---- The mark "LaTeX-Vorlage inoffiziell" belongs to the template's own example PDFs only (B-3): the release
# build passes the option, the start files that students copy never set it.
_flagged = [e for e in _examples if re.search(r"\\documentclass\[[^\]]*\bunofficial\b",
                                              (ROOT / f"{e}.tex").read_text(encoding="utf-8"))]
r.check("start files thesis.tex, seminar.tex, expose.tex, group.tex do not set the option unofficial", not _flagged,
        " | ".join(_flagged))
r.check("release builds the example PDFs with the option unofficial (mark below the logo)",
        re.search(r"latexmk -usepretex='\\PassOptionsToClass\{unofficial\}\{fom-latex\}'", _release_yml)
        is not None)

# ---- scripts/check-thesis.sh runs on macOS (T-9): bash 3.2 and BSD grep, sed and paste
_ct = [ln for ln in (ROOT / "scripts/check-thesis.sh").read_text(encoding="utf-8").splitlines()
       if not ln.lstrip().startswith("#")]
_gnu_only = {
    "grep -P": r"\bgrep\s+(-\w*\s+)*-\w*P",
    "mapfile/readarray (bash 4)": r"\b(mapfile|readarray)\b",
    "alternation \\| in a basic sed expression": r"\bsed\s+(-n\s+)?'[^']*\\\|",
    "\\s or \\K in grep or sed": r"\b(grep|sed)\b.*\\[sK](?![a-z])",
    "paste -s without the file -": r"\bpaste\s+-s\w*(\s*'[^']*')?(?=[\s)|]|$)(?!\s+-(\s|\)|$))",
}
_found = [f"{name}: {ln.strip()[:60]}" for name, rx in _gnu_only.items() for ln in _ct if re.search(rx, ln)]
r.check("check-thesis.sh without GNU-only constructs (macOS, T-9)", not _found, " | ".join(_found[:3]))

# ---- A plain `latexmk` works after the unused examples are deleted (B-1)
import tempfile  # noqa: E402

_rc = (ROOT / "latexmkrc").read_text(encoding="utf-8")
_line = next((ln for ln in _rc.splitlines() if ln.startswith("@default_files")), "")
with tempfile.TemporaryDirectory() as _d:
    (Path(_d) / "thesis.tex").write_text("", encoding="utf-8")
    _perl = subprocess.run(["perl", "-e", f'{_line} print join(",", @default_files);'], cwd=_d,
                           capture_output=True, text=True, check=False)
r.check("latexmkrc lists only the start files that exist (B-1)",
        bool(_line) and _perl.returncode == 0 and _perl.stdout == "thesis.tex",
        f"{_perl.stdout!r} {_perl.stderr.strip()[:60]}")

# ---- No artefacts, no secrets
artefakte = hygiene.pruefe_artefakte(FILES, POLICY)
r.check("no generated artefacts tracked", not artefakte, " | ".join(artefakte[:3]))
r.check("no build directory tracked", not [f for f in FILES if f.startswith("build/")])
lecks = hygiene.pruefe_geheimnisse(str(ROOT), FILES, POLICY)
r.check("no secrets in plain text", not lecks, " | ".join(lecks[:3]))

# ---- The FOM documents are private: only measurements and rules go into the repository,
#      never the guides, the Word template or a paper (the logo is the one exception).
_docs = [f for f in FILES if Path(f).suffix.lower() in (".pdf", ".docx", ".doc", ".dotx", ".odt")
         and f != "assets/fom-logo.pdf"]
r.check("no documents tracked except the logo (FOM guides and papers stay private)", not _docs,
        " | ".join(_docs[:3]))

# ---- Standards, enforced
ungepinnt = hygiene.pruefe_actions_sha_gepinnt(str(ROOT), FILES)
r.check("actions pinned by commit SHA", not ungepinnt, " | ".join(ungepinnt[:3]))
ohne_rechte = hygiene.pruefe_workflow_permissions(str(ROOT), FILES)
r.check("every workflow sets `permissions:`", not ohne_rechte, " | ".join(ohne_rechte[:3]))
selfhosted = hygiene.pruefe_kein_self_hosted_runner(str(ROOT), FILES)
r.check("no self-hosted runner (public repository)", not selfhosted, " | ".join(selfhosted[:3]))
kategorien = hygiene.pruefe_changelog_kategorien(str(ROOT), POLICY)
r.check("CHANGELOG uses valid categories", not kategorien, " | ".join(kategorien[:2]))
uebersetzung = hygiene.pruefe_uebersetzungs_struktur(str(ROOT), [("README.md", "i18n/README.de.md"),
                                                                 ("CHEATSHEET.md", "i18n/CHEATSHEET.de.md"),
                                                                 ("docs/zotero.md", "i18n/zotero.de.md")])
r.check("i18n/README.de.md follows the structure of README.md", not uebersetzung,
        " | ".join(uebersetzung[:2]))
_cip = hygiene.pruefe_kein_abbruch_auf_default_branch(str(ROOT), FILES)
r.check("no unconditional cancel-in-progress on main", not _cip, " | ".join(_cip[:3]))
_pc = hygiene.pruefe_persist_credentials(str(ROOT), FILES)
r.check("every actions/checkout sets persist-credentials: false", not _pc, " | ".join(_pc[:3]))
_vt = hygiene.pruefe_veroeffentlichen_am_tag(str(ROOT))
r.check("publishing in tag workflows depends on the tag", not _vt, " | ".join(_vt[:3]))
_pw = hygiene.pruefe_parallel_worker(str(ROOT), FILES)
r.check("parallel worker count from CI_KERNE", not _pw, " | ".join(_pw[:3]))
_fremd = hygiene.pruefe_keine_fremdressourcen(str(ROOT), FILES, POLICY)
r.check("nothing is loaded from third parties", not _fremd, " | ".join(_fremd[:3]))

# ---- Test runner and executables
r.check("run_all.py collects the suites automatically",
        not hygiene.pruefe_run_all_sammelt_automatisch(str(ROOT)))
_td = hygiene.pruefe_testdateien_gerufen(str(ROOT))
r.check("every test file is called by a runner", not _td, " | ".join(_td[:3]))
nicht_ausfuehrbar = hygiene.pruefe_ausfuehrbar(
    str(ROOT), ["scripts/check.sh", "scripts/check-thesis.sh", ".githooks/pre-push",
                "scripts/_residue_check.sh"])
r.check("scripts are executable", not nicht_ausfuehrbar, " | ".join(nicht_ausfuehrbar))

# ---- Text-only changes are recognised (fast pre-push path)
_nt = hygiene.pruefe_nur_text(str(ROOT))
r.check("text-only detection works", not _nt, " | ".join(_nt[:3]))

# ---- Texts (German and English) follow the shared writing rules
_texte = hygiene.pruefe_texte(str(ROOT), FILES)
r.check("texts follow the writing rules", not _texte, " | ".join(_texte[:3]))

# ---- Backlog: structure, references, generated index
for _v in backlog.alle_pruefungen(str(ROOT)):
    r.check(f"Backlog: {_v}", False)
r.check("backlog has entries", bool(backlog.lade(str(ROOT))))
_idx = subprocess.run([sys.executable, "scripts/_backlog.py", "index", "--dry-run"],
                      cwd=ROOT, capture_output=True, text=True)
r.check("backlog/README.md is current (otherwise: scripts/_backlog.py index)", _idx.returncode == 0)

# ---- The checks themselves are checked
_beleg = hygiene.pruefe_belegstellen_eng(str(ROOT), FILES, [])
r.check("evidence patterns hit no code", not _beleg, " | ".join(_beleg[:3]))
_tab = hygiene.pruefe_tabelle_vollstaendig()
r.check("every kit check is in exactly one list", not _tab, " | ".join(_tab[:3]))
_pk = hygiene.pruefe_policy_schluessel_gelesen(POLICY)
r.check("every policy key is read", not _pk, " | ".join(_pk[:3]))

_ng = hygiene.pruefe_kit_prueffunktionen_gerufen(str(ROOT), ausgenommen={
    "pruefe_versionsgleichstand": "no pyproject.toml; the version lives in \\ProvidesClass and is "
                                  "compared with the CHANGELOG above",
    "pruefe_python_matrix": "not a Python package; Python only runs the tests",
    "pruefe_requires_python": "not a Python package, no pyproject.toml",
    "pruefe_python_matrix_regel": "not a Python package; no Python matrix",
    "pruefe_extras_imports": "not a Python package, no extras",
    "pruefe_audit_workflow": "no dependencies to audit: the TeX packages come from TeX Live, "
                             "the tests use the Python standard library only",
    "pruefe_favicon": "no web pages in the repository",
})
r.check("every kit check is called or excluded with a reason", not _ng, " | ".join(_ng[:3]))

# Must run last: did every check above see at least one case?
_ns = hygiene.pruefe_etwas_gesehen()
r.check("every kit check saw something (none ran over an empty set)", not _ns, " | ".join(_ns[:3]))

sys.exit(r.done())
