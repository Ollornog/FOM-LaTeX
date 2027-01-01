"""Documentation for students: the release ZIP, AGENTS.md and the local installation guide.

What the guides name must exist (a file, a script, a class option and its values, a command or
environment of the class, an error message of the class), the release ZIP must carry the files for
students, and links between the guides must resolve. Pure stdlib.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _kit.report import Report  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
r = Report("Docs — release ZIP, AGENTS.md, local installation")

TRACKED = set(subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True,
                             check=True).stdout.splitlines())


def exists(path: str) -> bool:
    """A tracked file, or a folder with tracked files."""
    path = path.rstrip("/")
    return path in TRACKED or any(f.startswith(path + "/") for f in TRACKED)


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def strip_tex_comments(text: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*", "", ln) for ln in text.splitlines())


CLASS_FILES = ["fom-latex.cls"] + sorted(f for f in TRACKED if re.fullmatch(r"fom-[a-z-]+\.def", f))
CLASS = "\n".join(strip_tex_comments(read(f)) for f in CLASS_FILES)

# ---- Release ZIP: the list in .github/release_files ------------------------------------------
RELEASE_LIST = ".github/release_files"
release = [ln.strip() for ln in read(RELEASE_LIST).splitlines()
           if ln.strip() and not ln.startswith("#")]
missing = [p for p in release if not exists(p)]
r.check(f"every path of {RELEASE_LIST} exists ({len(release)} entries)",
        bool(release) and not missing, " | ".join(missing))

FOR_STUDENTS = ["AGENTS.md", "CLAUDE.md", "docs/local-install.md", "i18n/local-install.de.md",
                "README.md", "i18n/README.de.md", "docs/logo.png", "thesis.tex", "latexmkrc",
                "scripts/check-thesis.sh"]
not_listed = [p for p in FOR_STUDENTS if p not in release]
r.check("the release ZIP contains AGENTS.md, CLAUDE.md and the installation guides",
        not not_listed, " | ".join(not_listed))

DEVELOPMENT = ("tests", "backlog", ".github", ".githooks", "scripts/check.sh", "scripts/_",
               "CONTRIBUTING.md", "CHANGELOG.md")
dev_in_zip = [p for p in release if p.startswith(DEVELOPMENT)]
r.check("no development files in the release ZIP", not dev_in_zip, " | ".join(dev_in_zip))

workflow = read(".github/workflows/release.yml")
r.check("release.yml builds the ZIP from .github/release_files and checks AGENTS.md in it",
        RELEASE_LIST in workflow and 'HEAD "${files[@]}"' in workflow
        and "grep -qx 'AGENTS.md' zip-content.txt" in workflow)


def zip_closure(path: str) -> bool:
    """Is the path inside the ZIP: listed, below a listed folder, or a folder with listed files?"""
    path = path.rstrip("/")
    return any(path == p or path.startswith(p + "/") or p.startswith(path + "/") for p in release)


r.check("CLAUDE.md only imports AGENTS.md", read("CLAUDE.md") == "@AGENTS.md\n")

# ---- Named files exist ---------------------------------------------------------------------------
# Paths in backticks that look like files of the folder. Outside names (files the build writes,
# editor settings, downloads, shell profiles) are listed with the reason.
NOT_IN_REPO = {
    "thesis.pdf": "written by latexmk", "thesis.log": "written by latexmk",
    "build/": "output folder in a clone", "titelblatt.pdf": "title page PDF of the student",
    ".vscode/settings.json": "created by the student for VS Code",
    "MacTeX.pkg": "download", "install-tl-unx.tar.gz": "download",
    "install-tl-windows.exe": "download", "~/.profile": "shell profile", "~/.bashrc": "shell profile",
    "bin/universal-darwin": "TeX Live folder", "bin/x86_64-linux": "TeX Live folder",
    "/usr/local/texlive/2026": "MacTeX folder", "C:\\texlive\\2026": "Windows folder",
    "ext-authoryear.bbx": "biblatex-ext file in an error message",
    "listings.sty": "package file in an error message",
}
PATH_RE = re.compile(r"`([\w.~/\\:-]+(?:\.(?:tex|bib|cls|def|sh|md|png|pdf|py|json|log|pkg|exe|gz|bbx|sty)"
                     r"|/))`")


def named_paths(text: str) -> set[str]:
    return {m.group(1) for m in PATH_RE.finditer(text)}


GUIDES = ["AGENTS.md", "docs/local-install.md", "i18n/local-install.de.md"]
for guide in GUIDES:
    text = read(guide)
    paths = named_paths(text)
    bad = sorted(p for p in paths if p not in NOT_IN_REPO and not exists(p))
    r.check(f"{guide}: every named file exists ({len(paths)} names)", bool(paths) and not bad,
            " | ".join(bad))

# AGENTS.md is read inside the unpacked ZIP: what it names must be in the ZIP.
agents = read("AGENTS.md")
outside_zip = sorted(p for p in named_paths(agents)
                     if p not in NOT_IN_REPO and exists(p) and not zip_closure(p))
r.check("AGENTS.md names only files that are in the release ZIP", not outside_zip,
        " | ".join(outside_zip))

# ---- Commands in the shell blocks: scripts exist and are executable, their files exist ----------
SH_BLOCK = re.compile(r"```sh\n(.*?)```", re.S)
for guide in GUIDES:
    text = read(guide)
    lines = [ln.split("#")[0].strip() for block in SH_BLOCK.findall(text) for ln in block.splitlines()]
    lines = [ln for ln in lines if ln]
    bad = []
    for ln in lines:
        words = ln.split()
        if words[0].startswith("scripts/") and not (exists(words[0]) and os.access(ROOT / words[0], os.X_OK)):
            bad.append(f"{words[0]} missing or not executable")
        if words[0] in ("latexmk", "lualatex", "biber") or words[0].startswith("scripts/"):
            for arg in words[1:]:
                tex = arg if arg.endswith(".tex") else arg + ".tex"
                if not arg.startswith("-") and not exists(tex):
                    bad.append(f"{ln}: {tex} missing")
    r.check(f"{guide}: commands name existing scripts and files ({len(lines)} shell lines)",
            bool(lines) and not bad, " | ".join(bad))

# ---- Class options and their values: the AGENTS.md table is the class --------------------------
class_options = {m.group(1): m.group(2).split(",") for m in re.finditer(
    r"\\fom@checkoption\{(\w+)\}\{\\fom@\w+\}\{([a-z,-]+)\}", CLASS)}
if_options = set(re.findall(r"\b(\w+)\.if\s*=", CLASS))
options_section = agents.partition("## Class options")[2].partition("\n## ")[0]
table = {}
for m in re.finditer(r"^\| `(\w+)` \| (.*?) \|$", options_section, re.M):
    table[m.group(1)] = re.findall(r"`([a-z-]+)`", m.group(2))
expected = {**class_options, **{o: [] for o in if_options}}
r.check(f"AGENTS.md: the option table lists exactly the options and values of the class "
        f"({', '.join(sorted(expected))})",
        bool(class_options) and table == expected, f"AGENTS.md {table} | class {expected}")

# ---- LaTeX commands and environments AGENTS.md tells the AI to use ------------------------------
# Defined by the class or its modules, or by LaTeX and the packages the class loads (listed).
FROM_PACKAGES = {
    "documentclass": "LaTeX", "input": "LaTeX", "caption": "LaTeX", "label": "LaTeX",
    "ref": "LaTeX", "vspace": "LaTeX (forbidden in AGENTS.md)",
    "newpage": "LaTeX (forbidden in AGENTS.md)", "enquote": "csquotes", "ac": "acro",
    "setmainfont": "fontspec (forbidden in AGENTS.md)",
    "def": "TeX (only in the -usepretex call)",
    "fomappendixonly": "set by the caller via -usepretex before the class loads; the class only reads it",
}
DEFINE = r"\\(?:NewDocumentCommand|newcommand\*?|renewcommand\*?|DeclareRobustCommand\*?|providecommand\*?)\s*\{?\\"
commands = set(re.findall(r"\\([A-Za-z]+)", agents))
undefined = sorted(c for c in commands
                   if c not in FROM_PACKAGES and not re.search(DEFINE + c + r"(?![A-Za-z])", CLASS))
r.check(f"AGENTS.md: every LaTeX command exists ({len(commands)} commands)",
        len(commands) > 20 and not undefined, " | ".join(undefined))

ENV_FROM_PACKAGES = {"figure": "LaTeX", "table": "LaTeX", "lstlisting": "listings (loaded by fom-lists.def)"}
environments = set(re.findall(r"the `(\w+)` environment|`(\w+)` environment|`(\w+)` or `(\w+)` with",
                              agents))
environments = {e for group in environments for e in group if e}
undefined_env = sorted(e for e in environments if e not in ENV_FROM_PACKAGES and not re.search(
    r"\\NewDocumentEnvironment\{" + e + r"\}|\\DeclareNewTOC\[[^]]*type=" + e + r"\b", CLASS))
r.check(f"AGENTS.md: every environment exists ({', '.join(sorted(environments))})",
        {"formula", "longquote", "algorithm"} <= environments and not undefined_env,
        " | ".join(undefined_env))
r.check("lstlisting comes from listings, which a module loads",
        bool(re.search(r"\\RequirePackage(\[[^]]*\])?\{listings\}", CLASS)))

# ---- Error messages and fonts the guides quote come from the class -----------------------------
CLAIMS = {
    "Compiler must be LuaLaTeX": r"Compiler must be LuaLaTeX",
    "release '2024/06/01' of LaTeX": r"\\NeedsTeXFormat\{LaTeX2e\}\[2024/06/01\]",
    "File 'ext-authoryear.bbx'": r"style=ext-authoryear\b|\\def\\fom@bibstyle\{ext-authoryear\}",
    "TeX Gyre Termes Math": r"texgyretermes-math\.otf",
    "Times New Roman": r"\\fom@fontpreset\{times\}\{font=Times New Roman,",
    # The font presets (ADR-17) and the message for a missing font and substitute.
    "Font `Times New Roman' not found, nor its substitute `Tinos'":
        r"font=Times New Roman, substitute=Tinos, package=tinos"
        r"(?s:.*)Font `\\fom@f@font' not found, nor its substitute `\\fom@f@sub'",
    "Formula font `FiraMath-Regular.otf' not found":
        r"math=FiraMath-Regular\.otf, mathpackage=firamath(?s:.*)Formula font `\\fom@f@math' not found",
    "`font=arial`": r"font=Arial, substitute=Arimo, package=arimo",
    "`font=calibri`": r"font=Calibri, substitute=Carlito, package=carlito",
    "`font=sourcesans`": r"font=Source Sans 3, substitute=SourceSans3, package=sourcesans",
}
for guide in ("docs/local-install.md", "i18n/local-install.de.md"):
    text = read(guide)
    wrong = [claim for claim, pattern in CLAIMS.items()
             if claim not in text or not re.search(pattern, CLASS)]
    r.check(f"{guide}: quoted messages and fonts come from the class ({len(CLAIMS)})", not wrong,
            " | ".join(wrong))

# ---- The tlmgr list in both guides is the CI package list --------------------------------------
ci_packages = [ln.split("#")[0].strip() for ln in read(".github/tl_packages").splitlines()]
ci_packages = [p for p in ci_packages if p and p != "scheme-basic"]
for guide in ("docs/local-install.md", "i18n/local-install.de.md"):
    m = re.search(r"<!-- tl-packages: start.*?```sh\n(.*?)```\n<!-- tl-packages: end -->",
                  read(guide), re.S)
    words = m.group(1).replace("\\\n", " ").split() if m else []
    listed = words[2:] if words[:2] == ["tlmgr", "install"] else []
    r.check(f"{guide}: tlmgr installs exactly .github/tl_packages ({len(ci_packages)})",
            bool(listed) and listed == ci_packages,
            f"only in the guide: {sorted(set(listed) - set(ci_packages))}, "
            f"missing: {sorted(set(ci_packages) - set(listed))}")

# ---- The AI prompt of the README points at the guide and the test run --------------------------
for readme, guide in (("README.md", "docs/local-install.md"), ("i18n/README.de.md", "docs/local-install.md")):
    m = re.search(r"```text\n(.*?)```", read(readme), re.S)
    prompt = m.group(1) if m else ""
    r.check(f"{readme}: the AI prompt names {guide} and thesis.tex",
            guide in prompt and "thesis.tex" in prompt and exists(guide))

# ---- Relative links and anchors resolve (GitHub's heading slugs) -------------------------------
def slug(heading: str) -> str:
    text = re.sub(r"`|\*|_(?=\w)|(?<=\w)_", "", heading.strip().lower())
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors(rel: str) -> set[str]:
    seen: dict[str, int] = {}
    out = set()
    in_code = False
    for ln in read(rel).splitlines():
        if ln.startswith("```"):
            in_code = not in_code
            continue
        m = re.match(r"#{1,6} (.+)", ln) if not in_code else None
        if m:
            s = slug(m.group(1))
            n = seen.get(s, 0)
            seen[s] = n + 1
            out.add(s if n == 0 else f"{s}-{n}")
    return out


LINKED = ["AGENTS.md", "README.md", "i18n/README.de.md", "docs/local-install.md",
          "i18n/local-install.de.md", "CONTRIBUTING.md", "i18n/CONTRIBUTING.de.md"]
LINK_RE = re.compile(r"\]\(([^)\s]+)\)|href=\"([^\"]+)\"|src=\"([^\"]+)\"")
for doc in LINKED:
    broken = []
    count = 0
    for m in LINK_RE.finditer(read(doc)):
        target = m.group(1) or m.group(2) or m.group(3)
        if re.match(r"[a-z]+:", target):
            continue
        count += 1
        path, _, anchor = target.partition("#")
        rel = os.path.normpath(os.path.join(os.path.dirname(doc), path)) if path else doc
        if not exists(rel):
            broken.append(target)
        elif anchor and rel.endswith(".md") and anchor not in anchors(rel):
            broken.append(target)
    r.check(f"{doc}: relative links and anchors resolve ({count} links)",
            count > 0 and not broken, " | ".join(broken))

sys.exit(r.done())
