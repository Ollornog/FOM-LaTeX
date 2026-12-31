# Die Vorlage auf dem eigenen Rechner installieren

<a href="../docs/local-install.md">English</a> · <b>Deutsch</b>
<br /><br />

Diese Anleitung ist für das Schreiben auf dem eigenen Rechner statt in Overleaf: ohne Zeitlimit, und
`scripts/check-thesis.sh` prüft die Regeln des Leitfadens. Die Kurzfassung steht in der README
([Auf dem eigenen Rechner](README.de.md#auf-dem-eigenen-rechner)); hier stehen die Einzelheiten je
Betriebssystem, möglichst ohne Administratorrechte, und die typischen Fehler.

Ein KI-Assistent, der Befehle ausführen kann, kann die Installation mit dir erledigen: siehe
[Lokale Installation mit einem KI-Assistenten](README.de.md#lokale-installation-mit-einem-ki-assistenten)
und die [Hinweise für KI-Assistenten](#hinweise-für-ki-assistenten) am Ende dieser Seite.

## Was du brauchst

| Teil | Zweck | Empfehlung |
|---|---|---|
| TeX-Distribution | LuaLaTeX, biber und latexmk bauen das PDF | Windows: MiKTeX oder TeX Live · macOS: MacTeX · Linux: TeX Live |
| Editor | schreiben und bauen | TeXstudio, oder VS Code mit LaTeX Workshop |
| Schrift | Times New Roman wie im Leitfaden | Times New Roman, falls installiert, sonst Tinos (gleiche Laufweiten); andere Schriften: [Schrift](#3-schrift) |
| Literaturverwaltung | Quellen sammeln, `references.bib` exportieren | Zotero mit Better BibTeX |
| Bash (optional) | führt `scripts/check-thesis.sh` aus | unter Linux und macOS vorhanden; Windows: Git Bash |

Mit der Paketliste unten reichen etwa 1–2 GB Speicherplatz; die vollen Distributionen (MacTeX,
TeX Live „full“) brauchen 7–8 GB.

## 1. TeX-Distribution

### Windows

**MiKTeX** (einfachster Einstieg):

1. Das Installationsprogramm von [miktex.org/download](https://miktex.org/download) laden und starten.
2. **Set up a private (per-user) TeX installation** wählen: keine Administratorrechte nötig. Die
   Frage erscheint nur, wenn dein Konto Administratorrechte hat; sonst ist das die Vorgabe.
3. Fehlende Pakete: **Ask me first** oder **Always**. Die Vorlage braucht etwa 45 Pakete; MiKTeX
   lädt sie beim ersten Bauen nach.
4. Nach der Installation die **MiKTeX Console** öffnen und die Updates installieren.

MiKTeX bringt kein Perl mit, und `latexmk` ist ein Perl-Skript: ohne Perl bricht es mit „script
engine not found“ ab ([MiKTeX-Wissensdatenbank](https://miktex.org/kb/fix-script-engine-not-found)).
Bauen in TeXstudio mit LuaLaTeX und Biber geht ohne Perl. Für `latexmk` Perl installieren (z. B.
[Strawberry Perl](https://strawberryperl.com/)) oder gleich TeX Live nehmen.

**TeX Live** (enthält Perl, `latexmk` läuft sofort):

1. [install-tl-windows.exe](https://mirror.ctan.org/systems/texlive/tlnet/install-tl-windows.exe)
   laden und als normaler Benutzer starten (nicht „Als Administrator ausführen“); dann installiert es
   nur für dein Konto.
2. Der Installationspfad darf keine Umlaute oder anderen Nicht-ASCII-Zeichen enthalten. Hat dein
   Benutzerordner welche, in einen Ordner wie `C:\texlive\2026` installieren.
3. Unter **Advanced** spart ein kleineres Schema (z. B. „basic“ plus die Pakete der
   [Linux-Liste](#linux)) Zeit; das volle Schema installiert alles.

### macOS

**MacTeX**: `MacTeX.pkg` von [tug.org/mactex](https://www.tug.org/mactex/) laden und öffnen (etwa
6 GB). Das Installationsprogramm fragt nach dem Administratorpasswort und installiert nach
`/usr/local/texlive/2026`; TeXstudio und VS Code finden es dort.

**Ohne Administratorrechte:** das TeX-Live-Installationsprogramm für Unix im Benutzerordner nutzen,
genau wie unter [Linux](#linux) beschrieben. Der Programmordner heißt dann `bin/universal-darwin`
statt `bin/x86_64-linux`.

### Linux

**Empfohlen: TeX Live mit dem offiziellen Installationsprogramm im Benutzerordner.** Kein root nötig,
die aktuelle Version und dieselben Pakete, mit denen die Vorlage getestet wird. Braucht Perl (auf
fast jeder Distribution vorhanden).

```sh
cd /tmp
curl -L -o install-tl-unx.tar.gz https://mirror.ctan.org/systems/texlive/tlnet/install-tl-unx.tar.gz
zcat < install-tl-unx.tar.gz | tar xf -
cd install-tl-2*
perl ./install-tl --no-interaction --scheme=basic --no-doc-install --no-src-install \
  --texdir="$HOME/.local/texlive/2026"
```

Die Programme in den `PATH` aufnehmen (in `~/.profile` oder `~/.bashrc`, dann ein neues Terminal
öffnen; auf ARM heißt der Ordner `aarch64-linux`):

```sh
export PATH="$HOME/.local/texlive/2026/bin/x86_64-linux:$PATH"
```

Dann die Pakete der Vorlage installieren:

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

**Optional, für Diagramme:** Die Vorlage selbst braucht kein Zeichenpaket. Wer eine Abbildung mit TikZ oder
pgfplots zeichnet, installiert es zusätzlich: TeX Live `tlmgr install pgf pgfplots`; MiKTeX die Pakete `pgf`
und `pgfplots` (beim ersten Lauf die Installation erlauben). Mit den Paketen der Distribution: Debian
`texlive-latex-extra` zieht `texlive-pictures` (pgf und pgfplots) schon mit; Fedora `texlive-pgf
texlive-pgfplots`; Arch `texlive-pictures`.

Die Jahreszahl im Pfad ist die der aktuellen TeX-Live-Ausgabe; jedes Frühjahr erscheint eine neue.

**Alternative: Pakete der Distribution** (braucht Administratorrechte). Die Klasse braucht LaTeX vom
Juni 2024 oder neuer (TeX Live 2024). Ubuntu 24.04, Linux Mint 22 und Fedora 43 liefern TeX Live 2023,
dort also das offizielle Installationsprogramm oben nehmen; Debian 13 liefert TeX Live 2024, Fedora 44
und Arch TeX Live 2026. Bricht der Lauf mit einem undefinierten Befehl oder der Warnung „You have
requested release … of LaTeX“ ab, ist auch die Distribution zu alt.

| Distribution | Befehl |
|---|---|
| Debian 13 | `sudo apt install texlive-luatex texlive-latex-extra texlive-lang-german texlive-lang-english texlive-bibtex-extra texlive-fonts-recommended texlive-fonts-extra texlive-fonts-extra-links fonts-texgyre-math fonts-adobe-sourcesans3 biber latexmk` |
| Fedora 44 | `sudo dnf install texlive-collection-luatex texlive-collection-latexrecommended texlive-collection-latexextra texlive-collection-langgerman texlive-collection-langenglish texlive-collection-binextra texlive-biblatex texlive-biblatex-ext texlive-biblatex-ieee texlive-tinos texlive-tex-gyre-math texlive-arimo texlive-carlito texlive-sourcesans texlive-firamath biber latexmk` |
| Arch | `sudo pacman -S texlive-luatex texlive-latexextra texlive-langgerman texlive-langenglish texlive-bibtexextra texlive-fontsrecommended texlive-fontsextra texlive-binextra adobe-source-sans-fonts biber` |

`texlive-fonts-extra` (Debian) und `texlive-fontsextra` (Arch) sind groß; sie werden für die Schrift
Tinos gebraucht (siehe [Schrift](#3-schrift)). Hier liegen die Schriftdateien von Tinos, der Option
`font` (siehe [Schrift](#3-schrift)) und der Formelschriften:

- **Debian 13:** Tinos und Arimo in `texlive-fonts-extra-links` (Verweise auf die Dateien von
  `fonts-croscore`, das es mitzieht), Carlito und Fira Math in `texlive-fonts-extra`, Source Sans 3
  in `fonts-adobe-sourcesans3`, TeX Gyre Termes Math in `fonts-texgyre-math`.
- **Fedora 44:** ein Paket je Schrift: `texlive-tinos`, `texlive-arimo`, `texlive-carlito`,
  `texlive-sourcesans`, `texlive-firamath`, `texlive-tex-gyre-math`.
- **Arch:** Tinos, Arimo, Carlito und Fira Math in `texlive-fontsextra`, TeX Gyre Termes Math in
  `texlive-fontsrecommended`. Das `texlive-fontsextra` von Arch lässt Source Sans 3 aus; sie kommt
  mit `adobe-source-sans-fonts`, einer Schrift des Systems, die LuaTeX ebenfalls findet.

Die Paketnamen sind im Dezember 2026 gegen die Paketverzeichnisse geprüft
([packages.debian.org](https://packages.debian.org/trixie/), Dateisuche nach biblatex.sty,
ext-authoryear.bbx, ieee.bbx, tinos.sty, texgyretermes-math.otf, acro.sty, Arimo-Regular.ttf,
Carlito-Regular.ttf, SourceSans3-Regular.otf, FiraMath-Regular.otf;
[packages.fedoraproject.org](https://packages.fedoraproject.org/), Dateilisten der sechs
Schriftpakete für Fedora 44; [archlinux.org/packages](https://archlinux.org/packages/),
Dateilisten von `texlive-bibtexextra`, `texlive-fontsextra`, `texlive-fontsrecommended` und
`adobe-source-sans-fonts`, „Provides“ von `texlive-binextra`). `latexmk` ist unter Fedora ein
eigenes Paket, das `texlive-collection-binextra` mitzieht. In den offiziellen Container-Abbildern
(`debian:trixie`, `fedora:44`, `archlinux`) installieren die drei Befehle, LuaTeX findet jede oben
genannte Schriftdatei, und ein einseitiges Dokument baut mit jeder der vier Schriften. Nicht
getestet: die Beispiele, nur mit den Paketen der Distribution gebaut.

## 2. Editor

### TeXstudio

Von [texstudio.org](https://www.texstudio.org/) laden. **Optionen** → **TeXstudio konfigurieren** →
**Erzeugen**: Standard-Compiler **LuaLaTeX**, Standard-Literaturverzeichnisprogramm **Biber**. **F5**
baut und zeigt das PDF. Alternativ **Latexmk** als Standard-Compiler wählen: es liest die `latexmkrc`
der Vorlage und ruft LuaLaTeX und biber so oft wie nötig auf (braucht unter Windows mit MiKTeX Perl).

### VS Code mit LaTeX Workshop

1. [VS Code](https://code.visualstudio.com/) und die Erweiterung **LaTeX Workshop**
   (`James-Yu.latex-workshop`) installieren.
2. Den Ordner der Vorlage öffnen (**Datei → Ordner öffnen**) und darin `.vscode/settings.json`
   anlegen:

```json
{
  "latex-workshop.latex.recipe.default": "latexmk (latexmkrc)"
}
```

Dieses Rezept ruft schlicht `latexmk` auf, das LuaLaTeX und biber aus der `latexmkrc` der Vorlage
nimmt. Bauen mit **Strg+Alt+B**, PDF ansehen mit **Strg+Alt+V** (macOS: **Cmd+Option+B**,
**Cmd+Option+V**).

## 3. Schrift

Die Klasse nimmt Times New Roman, wenn sie installiert ist, sonst Tinos, eine freie Schrift mit
denselben Laufweiten: Zeilen- und Seitenumbrüche bleiben gleich. Formeln stehen in
TeX Gyre Termes Math, einer Times-ähnlichen Schrift aus TeX Live. Du musst nichts umstellen.

- **Windows und macOS** haben Times New Roman.
- **Linux:** Tinos kommt mit dem TeX-Live-Paket `tinos` (in der Liste oben). Times New Roman selbst:
  `sudo apt install ttf-mscorefonts-installer` (Debian/Ubuntu, braucht Administratorrechte). Nach dem
  Installieren einer Systemschrift einmal `luaotfload-tool --update` ausführen.
- Welche Schrift das PDF nutzt: die Dokumenteigenschaften im PDF-Betrachter, oder
  `pdffonts thesis.pdf`.

Eine andere Schrift für die ganze Arbeit (LF 1.2 (2a), ITM 5.2.2): die Option `font` in
`\documentclass` setzt die Schrift und den Schriftgrad, den die Leitfäden verlangen
([ADR-17](../backlog/ADR-17-font-presets.md)).

| Option | Schrift, Grad | Fehlt die Schrift | TeX-Live-Pakete |
|---|---|---|---|
| `font=times` (Vorgabe) | Times New Roman 12 pt | Tinos | `tinos`, `tex-gyre-math` |
| `font=arial` | Arial 11,5 pt (`guide=itm`: 11 pt) | Arimo | `arimo`, `firamath` |
| `font=calibri` | Calibri 12 pt | Carlito | `carlito`, `firamath` |
| `font=sourcesans` | Source Sans 3 11,5 pt | – (frei, in TeX Live) | `sourcesans`, `firamath` |

Windows und macOS haben Arial; Calibri bringen Windows und Microsoft Office mit. Die Ersatzschriften
haben dieselben Laufweiten, die Zeilenumbrüche bleiben also gleich. Formeln stehen mit den drei
serifenlosen Schriften in Fira Math.

## 4. Literatur

Die Vorlage liest die Literatur aus `references.bib` (biblatex, verarbeitet von biber) und nimmt das
Stichwort des Chicago-Stils aus dem Feld **Kurztitel**.

1. [Zotero](https://www.zotero.org/) und das Plugin
   [Better BibTeX](https://retorque.re/zotero-better-bibtex/) installieren; es gibt jeder Quelle einen
   festen Zitierschlüssel.
2. Rechtsklick auf die Sammlung → **Sammlung exportieren…** → Format **Better BibLaTeX**, **Auf dem
   Laufenden halten** anhaken, als `references.bib` im Ordner der Vorlage speichern (das Beispiel
   ersetzen). Zotero aktualisiert die Datei dann bei jeder neuen Quelle.
3. Für jede Quelle das Feld **Kurztitel** mit ein oder zwei Wörtern füllen; die
   [Zotero-Anleitung](zotero.de.md) nennt die Felder, die der FOM-Stil braucht, und die Eintragstypen
   für Gerichtsentscheidungen und Gesetze.

## 5. Erster Probelauf

Das [Vorlagen-ZIP](https://github.com/Ollornog/FOM-LaTeX/releases/latest/download/fom-latex.zip) in
einen Ordner ohne Umlaute im Pfad entpacken und dort ein Terminal öffnen:

```sh
latexmk thesis.tex
scripts/check-thesis.sh thesis.tex
```

`latexmk thesis.tex` schreibt `thesis.pdf` neben `thesis.tex` (in einem Klon des Repositorys: nach
`build/`); schlicht `latexmk` baut die drei Beispiele `thesis.tex`, `seminar.tex` und `expose.tex`.
Der erste Lauf dauert eine Minute; MiKTeX fragt eventuell nach fehlenden Paketen. Auf dem
Beispieltext meldet `scripts/check-thesis.sh` ❌ beim Umfang: das Beispiel ist kurz, das Werkzeug
funktioniert. Unter Windows in Git Bash ausführen ([git-scm.com](https://git-scm.com/)).

Ohne `latexmk` (MiKTeX ohne Perl) derselbe Lauf von Hand:

```sh
lualatex thesis
biber thesis
lualatex thesis
lualatex thesis
```

## 6. Typische Fehler

| Meldung | Ursache | Lösung |
|---|---|---|
| `lualatex: command not found`, `'latexmk' is not recognized` | TeX-Programme nicht im `PATH` | Linux/macOS: `PATH` wie oben setzen und ein neues Terminal öffnen; Windows: nach der Installation ab- und wieder anmelden |
| `MiKTeX could not find the script engine 'perl'` | `latexmk` braucht Perl | Perl installieren, oder in TeXstudio bauen (LuaLaTeX, Biber), oder TeX Live nehmen |
| `Compiler must be LuaLaTeX` | mit pdfLaTeX oder XeLaTeX gebaut | Compiler auf LuaLaTeX stellen, oder mit `latexmk` bauen |
| `File 'ext-authoryear.bbx' not found`, `File 'listings.sty' not found` | Paket fehlt | TeX Live: `tlmgr install biblatex-ext listings`; MiKTeX: die Installation erlauben, oder das Paket in der MiKTeX Console installieren |
| `File 'tikz.sty' not found`, `File 'pgfplots.sty' not found` | kein Zeichenpaket in der minimalen Installation | TeX Live: `tlmgr install pgf pgfplots`; MiKTeX: die Installation erlauben, oder `pgf` und `pgfplots` in der MiKTeX Console installieren; Linux-Pakete: siehe „Optional, für Diagramme“ oben |
| `Found biblatex control file version …, expected version …` | biber und biblatex passen nicht zusammen | beide aktualisieren: `tlmgr update --self --all` oder MiKTeX Console → Updates; Distributionspakete nicht mit TeX Live mischen |
| ``Font `Times New Roman' not found, nor its substitute `Tinos'`` (ebenso Arial und Arimo, Calibri und Carlito, Source Sans 3) | weder die Schrift noch ihr Ersatz installiert | das TeX-Live-Paket installieren, das die Meldung nennt, z. B. `tlmgr install tinos` (Linux-Pakete: siehe Tabelle oben), dann `luaotfload-tool --update` |
| ``Formula font `FiraMath-Regular.otf' not found`` | die Formelschrift der serifenlosen Schriften (`font=arial`, `calibri`, `sourcesans`) fehlt | `tlmgr install firamath` |
| `You have requested release '2024/06/01' of LaTeX`, danach ein undefinierter Befehl | TeX-Distribution älter als 2024 | aktualisieren, oder das aktuelle TeX Live wie oben installieren |
| Ein Zitat erscheint als fetter Schlüssel | biber lief nicht | mit `latexmk` bauen, oder im Editor Biber ausführen und zweimal neu bauen |
| `Permission denied` bei `scripts/check-thesis.sh` | die Datei hat ihr Ausführungsrecht verloren | `bash scripts/check-thesis.sh thesis.tex` |
| `tlmgr: Remote database … seems to be older than local` | der Spiegelserver ist noch nicht aktuell | einen Tag warten, oder mit `tlmgr option repository` einen anderen wählen |

Overleaf statt lokaler Installation: **Menu** → **Compiler** **LuaLaTeX** und die neueste
**TeX Live version**; die README beschreibt den
[Schnellstart](README.de.md#schnellstart-ohne-installation-overleaf).

## Hinweise für KI-Assistenten

Wenn dich jemand bittet, die Vorlage mit dieser Anleitung einzurichten:

- Zuerst das Betriebssystem feststellen und nur seinem Abschnitt folgen.
- Vor jedem Installationsschritt fragen und sagen, was er installiert und wie groß es ist.
- Installationen ohne Administratorrechte vorziehen (MiKTeX je Benutzer, TeX Live im
  Benutzerordner). `sudo` oder eine Administrator-Eingabeaufforderung nur nach Zustimmung.
- Die Dateien der Vorlage nicht ändern, damit der Lauf durchgeht; nie `fom-latex.cls` oder die
  Module `fom-*.def` ändern.
- Mit dem [ersten Probelauf](#5-erster-probelauf) abschließen und das Ergebnis berichten. Das ❌ beim
  Umfang auf dem Beispieltext ist erwartet.
- Für das Schreiben im Ordner der Vorlage [AGENTS.md](../AGENTS.md) lesen.

<br /><br />
<p align="right"><img src="../docs/logo.png" alt="FOM-LaTeX" width="60" height="60"></p>
