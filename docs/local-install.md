# Installing the template on your own computer

<b>English</b> · <a href="../i18n/local-install.de.md">Deutsch</a>
<br /><br />

This guide is for writing on your own computer instead of Overleaf: no time limit, and
`scripts/check-thesis.sh` checks the rules of the guide. The short version is in the README
([On your own computer](../README.md#on-your-own-computer)); this page has the details per
operating system, avoids admin rights where possible and lists the typical errors.

An AI assistant that can run commands can do the installation with you: see
[Local installation with an AI assistant](../README.md#local-installation-with-an-ai-assistant)
and the [notes for AI assistants](#notes-for-ai-assistants) at the end of this page.

## What you need

| Part | Purpose | Recommendation |
|---|---|---|
| TeX distribution | LuaLaTeX, biber and latexmk build the PDF | Windows: MiKTeX or TeX Live · macOS: MacTeX · Linux: TeX Live |
| Editor | write and build | TeXstudio, or VS Code with LaTeX Workshop |
| Font | Times New Roman like the guide | Times New Roman if installed, otherwise Tinos (same metrics); other fonts: [Font](#3-font) |
| Reference manager | collect sources, export `references.bib` | Zotero with Better BibTeX |
| Bash (optional) | runs `scripts/check-thesis.sh` | built in on Linux and macOS; Windows: Git Bash |

About 1–2 GB of disk space is enough with the package list below; the full distributions (MacTeX,
TeX Live "full") need 7–8 GB.

## 1. TeX distribution

### Windows

**MiKTeX** (simplest start):

1. Download the installer from [miktex.org/download](https://miktex.org/download) and run it.
2. Choose **Set up a private (per-user) TeX installation**: no admin rights needed. The question
   only appears if your account has admin rights; otherwise this is the default.
3. Missing packages: **Ask me first** or **Always**. The template needs about 45 packages; MiKTeX
   fetches them during the first build.
4. After the installation open the **MiKTeX Console** and install the updates.

MiKTeX does not ship Perl, and `latexmk` is a Perl script: without Perl it stops with "script engine
not found" ([MiKTeX knowledge base](https://miktex.org/kb/fix-script-engine-not-found)). Building in
TeXstudio with LuaLaTeX and Biber works without Perl. For `latexmk` install Perl (e.g.
[Strawberry Perl](https://strawberryperl.com/)) or take TeX Live instead.

**TeX Live** (includes Perl, so `latexmk` works at once):

1. Download [install-tl-windows.exe](https://mirror.ctan.org/systems/texlive/tlnet/install-tl-windows.exe)
   and run it as a normal user (not "Run as administrator"); it then installs for your account only.
2. The installation path must not contain umlauts or other non-ASCII characters. If your user
   folder has some, install to a folder like `C:\texlive\2026`.
3. Under **Advanced** a smaller scheme (e.g. "basic" plus the packages of the
   [Linux list](#linux)) saves time; the full scheme installs everything.

### macOS

**MacTeX**: download `MacTeX.pkg` from [tug.org/mactex](https://www.tug.org/mactex/) and open it
(about 6 GB). The installer asks for an admin password and installs to `/usr/local/texlive/2026`;
TeXstudio and VS Code find it there.

**Without admin rights:** use the TeX Live installer for Unix in your home folder, exactly as
described for [Linux](#linux). The binary folder is then `bin/universal-darwin` instead of
`bin/x86_64-linux`.

### Linux

**Recommended: TeX Live from the official installer in your home folder.** No root needed, the
current version, and the same packages the template is tested with. Requires Perl (present on
almost every distribution).

```sh
cd /tmp
curl -L -o install-tl-unx.tar.gz https://mirror.ctan.org/systems/texlive/tlnet/install-tl-unx.tar.gz
zcat < install-tl-unx.tar.gz | tar xf -
cd install-tl-2*
perl ./install-tl --no-interaction --scheme=basic --no-doc-install --no-src-install \
  --texdir="$HOME/.local/texlive/2026"
```

Put the binaries on the `PATH` (in `~/.profile` or `~/.bashrc`, then open a new terminal; on ARM the
folder is `aarch64-linux`):

```sh
export PATH="$HOME/.local/texlive/2026/bin/x86_64-linux:$PATH"
```

Then install the packages of the template:

<!-- tl-packages: start (same list as .github/tl_packages without scheme-basic; checked by tests/test_docs.py) -->
```sh
tlmgr install collection-luatex collection-langgerman koma-script biblatex biblatex-ext \
  biblatex-ieee biber csquotes fontspec unicode-math tex-gyre-math tinos arimo carlito sourcesans \
  firamath microtype caption geometry tabularx booktabs xcolor hyperref latexmk enumitem etoolbox \
  float longtable tools graphics graphics-def amsmath acro translations l3packages l3kernel \
  hyphen-german babel-german babel-english hyphen-english selnolig newunicodechar needspace xpatch \
  xstring listings pdfpages eso-pic
```
<!-- tl-packages: end -->

**Optional, for diagrams:** the template itself needs no drawing package. If you draw a figure with TikZ
or pgfplots, install it as well: TeX Live `tlmgr install pgf pgfplots`; MiKTeX the packages `pgf` and
`pgfplots` (allow the installation on the first build). With the distribution's packages: Debian
`texlive-latex-extra` already pulls in `texlive-pictures` (pgf and pgfplots); Fedora `texlive-pgf
texlive-pgfplots`; Arch `texlive-pictures`.

The year in the path is that of the current TeX Live release; a new one comes out every spring.

**Alternative: packages of the distribution** (needs admin rights). The class needs LaTeX of
June 2024 or later (TeX Live 2024). Ubuntu 24.04, Linux Mint 22 and Fedora 43 ship TeX Live 2023,
so take the official installer above there; Debian 13 ships TeX Live 2024, Fedora 44 and Arch
TeX Live 2026. If the build fails with an undefined command or the warning "You have requested
release … of LaTeX", the distribution is too old as well.

| Distribution | Command |
|---|---|
| Debian 13 | `sudo apt install texlive-luatex texlive-latex-extra texlive-lang-german texlive-lang-english texlive-bibtex-extra texlive-fonts-recommended texlive-fonts-extra texlive-fonts-extra-links fonts-texgyre-math fonts-adobe-sourcesans3 biber latexmk` |
| Fedora 44 | `sudo dnf install texlive-collection-luatex texlive-collection-latexrecommended texlive-collection-latexextra texlive-collection-langgerman texlive-collection-langenglish texlive-collection-binextra texlive-biblatex texlive-biblatex-ext texlive-biblatex-ieee texlive-tinos texlive-tex-gyre-math texlive-arimo texlive-carlito texlive-sourcesans texlive-firamath biber latexmk` |
| Arch | `sudo pacman -S texlive-luatex texlive-latexextra texlive-langgerman texlive-langenglish texlive-bibtexextra texlive-fontsrecommended texlive-fontsextra texlive-binextra adobe-source-sans-fonts biber` |

`texlive-fonts-extra` (Debian) and `texlive-fontsextra` (Arch) are large; they are needed for the
font Tinos (see [Font](#3-font)). Where the font files of Tinos, of the option `font` (see
[Font](#3-font)) and of the formula fonts are:

- **Debian 13:** Tinos and Arimo in `texlive-fonts-extra-links` (links to the files of
  `fonts-croscore`, which it pulls in), Carlito and Fira Math in `texlive-fonts-extra`, Source Sans 3
  in `fonts-adobe-sourcesans3`, TeX Gyre Termes Math in `fonts-texgyre-math`.
- **Fedora 44:** one package per font: `texlive-tinos`, `texlive-arimo`, `texlive-carlito`,
  `texlive-sourcesans`, `texlive-firamath`, `texlive-tex-gyre-math`.
- **Arch:** Tinos, Arimo, Carlito and Fira Math in `texlive-fontsextra`, TeX Gyre Termes Math in
  `texlive-fontsrecommended`. Arch's `texlive-fontsextra` leaves out Source Sans 3; it comes with
  `adobe-source-sans-fonts`, a font of the system, which LuaTeX finds as well.

The package names were checked against the package indexes in December 2026
([packages.debian.org](https://packages.debian.org/trixie/), file search for biblatex.sty,
ext-authoryear.bbx, ieee.bbx, tinos.sty, texgyretermes-math.otf, acro.sty, Arimo-Regular.ttf,
Carlito-Regular.ttf, SourceSans3-Regular.otf, FiraMath-Regular.otf;
[packages.fedoraproject.org](https://packages.fedoraproject.org/), file lists of the six font
packages for Fedora 44; [archlinux.org/packages](https://archlinux.org/packages/), file lists of
`texlive-bibtexextra`, `texlive-fontsextra`, `texlive-fontsrecommended` and
`adobe-source-sans-fonts`, "Provides" of `texlive-binextra`). `latexmk` is a package of its own on
Fedora that `texlive-collection-binextra` pulls in. In the official container images
(`debian:trixie`, `fedora:44`, `archlinux`) the three commands install, LuaTeX finds every font
file named above, and a one-page document builds with each of the four fonts. Not tested: the
examples built with the distribution packages alone.

## 2. Editor

### TeXstudio

Download from [texstudio.org](https://www.texstudio.org/). **Options** → **Configure TeXstudio** →
**Build**: default compiler **LuaLaTeX**, default bibliography tool **Biber**. **F5** builds and shows
the PDF. Alternatively choose **Latexmk** as the default compiler: it reads the template's
`latexmkrc` and runs LuaLaTeX and biber as often as needed (needs Perl on Windows with MiKTeX).

### VS Code with LaTeX Workshop

1. Install [VS Code](https://code.visualstudio.com/) and the extension **LaTeX Workshop**
   (`James-Yu.latex-workshop`).
2. Open the folder of the template (**File → Open Folder**), create `.vscode/settings.json` in it:

```json
{
  "latex-workshop.latex.recipe.default": "latexmk (latexmkrc)"
}
```

This recipe runs plain `latexmk`, which takes LuaLaTeX and biber from the template's `latexmkrc`.
Build with **Ctrl+Alt+B**, view the PDF with **Ctrl+Alt+V** (macOS: **Cmd+Option+B**,
**Cmd+Option+V**).

## 3. Font

The class uses Times New Roman if it is installed and otherwise Tinos, a free font with the same
metrics: the line and page breaks stay the same. Formulas are set in TeX Gyre Termes Math, a
Times-like font of TeX Live. You do not need to change anything.

- **Windows and macOS** have Times New Roman.
- **Linux:** Tinos comes with the TeX Live package `tinos` (in the list above). Times New Roman
  itself: `sudo apt install ttf-mscorefonts-installer` (Debian/Ubuntu, needs admin rights). After
  installing a system font run `luaotfload-tool --update` once.
- Which font the PDF uses: the document properties of the PDF viewer, or `pdffonts thesis.pdf`.

Another font for the whole paper (LF 1.2 (2a), ITM 5.2.2): the option `font` in `\documentclass`
sets the font and the size the guides ask for
([ADR-17](../backlog/ADR-17-font-presets.md)).

| Option | Font, size | If the font is missing | TeX Live packages |
|---|---|---|---|
| `font=times` (default) | Times New Roman 12 pt | Tinos | `tinos`, `tex-gyre-math` |
| `font=arial` | Arial 11.5 pt (`guide=itm`: 11 pt) | Arimo | `arimo`, `firamath` |
| `font=calibri` | Calibri 12 pt | Carlito | `carlito`, `firamath` |
| `font=sourcesans` | Source Sans 3 11.5 pt | – (free, in TeX Live) | `sourcesans`, `firamath` |

Windows and macOS have Arial; Calibri comes with Windows and Microsoft Office. The substitutes have the same
widths, so the line breaks stay the same. Formulas with the three sans-serif fonts are set in Fira
Math.

## 4. References

The template reads the references from `references.bib` (biblatex, processed by biber) and takes
the keyword ("Stichwort") of the Chicago style from the field **Short Title**.

1. Install [Zotero](https://www.zotero.org/) and the plugin
   [Better BibTeX](https://retorque.re/zotero-better-bibtex/); it gives every source a stable
   citation key.
2. Right-click the collection → **Export Collection…** → format **Better BibLaTeX**, tick **Keep
   updated**, save as `references.bib` in the folder of the template (replace the example). Zotero
   then updates the file whenever you add a source.
3. Fill in the field **Short Title** with one or two words for every source; the
   [Zotero guide](zotero.md) lists the fields the FOM style needs and the entry types for court
   decisions and laws.

## 5. First test run

Unpack the [template ZIP](https://github.com/Ollornog/FOM-LaTeX/releases/latest/download/fom-latex.zip)
into a folder without umlauts in its path and open a terminal there:

```sh
latexmk thesis.tex
scripts/check-thesis.sh thesis.tex
```

`latexmk thesis.tex` writes `thesis.pdf` next to `thesis.tex` (in a clone of the repository: to
`build/`); plain `latexmk` builds the three examples `thesis.tex`, `seminar.tex` and `expose.tex`.
The first build takes a minute; MiKTeX may ask to install packages. On the example text
`scripts/check-thesis.sh` reports ❌ for the scope: the example is short, the tool works. On Windows
run it in Git Bash ([git-scm.com](https://git-scm.com/)).

Without `latexmk` (MiKTeX without Perl) the same build by hand:

```sh
lualatex thesis
biber thesis
lualatex thesis
lualatex thesis
```

## 6. Typical errors

| Message | Cause | Solution |
|---|---|---|
| `lualatex: command not found`, `'latexmk' is not recognized` | TeX binaries not on the `PATH` | Linux/macOS: set `PATH` as above and open a new terminal; Windows: sign out and in again after the installation |
| `MiKTeX could not find the script engine 'perl'` | `latexmk` needs Perl | install Perl, or build in TeXstudio (LuaLaTeX, Biber), or use TeX Live |
| `Compiler must be LuaLaTeX` | built with pdfLaTeX or XeLaTeX | set the compiler to LuaLaTeX, or build with `latexmk` |
| `File 'ext-authoryear.bbx' not found`, `File 'listings.sty' not found` | package missing | TeX Live: `tlmgr install biblatex-ext listings`; MiKTeX: allow the installation, or install the package in the MiKTeX Console |
| `File 'tikz.sty' not found`, `File 'pgfplots.sty' not found` | no drawing package in the minimal installation | TeX Live: `tlmgr install pgf pgfplots`; MiKTeX: allow the installation, or install `pgf` and `pgfplots` in the MiKTeX Console; Linux packages: see "Optional, for diagrams" above |
| `Found biblatex control file version …, expected version …` | biber and biblatex do not match | update both: `tlmgr update --self --all` or MiKTeX Console → Updates; do not mix distribution packages with TeX Live |
| ``Font `Times New Roman' not found, nor its substitute `Tinos'`` (likewise Arial and Arimo, Calibri and Carlito, Source Sans 3) | neither the font nor its substitute installed | install the TeX Live package the message names, e.g. `tlmgr install tinos` (Linux packages: see the table above), then `luaotfload-tool --update` |
| ``Formula font `FiraMath-Regular.otf' not found`` | the formula font of the sans-serif fonts (`font=arial`, `calibri`, `sourcesans`) missing | `tlmgr install firamath` |
| `You have requested release '2024/06/01' of LaTeX`, then an undefined command | TeX distribution older than 2024 | update it, or install the current TeX Live as above |
| A citation shows as a bold key | biber did not run | build with `latexmk`, or run Biber in the editor and build twice more |
| `Permission denied` for `scripts/check-thesis.sh` | the file lost its execute bit | `bash scripts/check-thesis.sh thesis.tex` |
| `tlmgr: Remote database … seems to be older than local` | the mirror is not yet up to date | wait a day, or choose another mirror with `tlmgr option repository` |

Overleaf instead of a local installation: **Menu** → **Compiler** **LuaLaTeX** and the newest
**TeX Live version**; the README describes the
[quick start](../README.md#quick-start-without-installing-anything-overleaf).

## Notes for AI assistants

When a student asks you to set up this template with this guide:

- Detect the operating system first and follow only its section.
- Ask before every installation step and say what it installs and how large it is.
- Prefer installations without admin rights (MiKTeX per user, TeX Live in the home folder). Use
  `sudo` or an admin prompt only after the student agreed.
- Do not change the template's files to make the build pass; never change `fom-latex.cls` or the
  `fom-*.def` modules.
- Finish with the [first test run](#5-first-test-run) and report the result. The ❌ for the scope
  on the example text is expected.
- For writing in the folder of the template read [AGENTS.md](../AGENTS.md).

<br /><br />
<p align="right"><img src="logo.png" alt="FOM-LaTeX" width="60" height="60"></p>
