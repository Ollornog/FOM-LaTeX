% fom-latex.cls
% Class for seminar papers and bachelor or master theses at FOM Hochschule
% für Oekonomie & Management.
%
% UNOFFICIAL. This is not a template of FOM Hochschule. It rebuilds
%   - the "Leitfaden zur formalen Gestaltung von Seminar- und Abschlussarbeiten",
%     version January 2024 (cited as "LF"), with its title page models
%     (LF Anhang 3 and 4) and the Word template "Formatvorlage
%     Seminararbeiten" of the module "Wissenschaftliches Arbeiten" (cited as
%     "Word"): page layout, paragraph, heading, caption and footnote styles;
%   - the "Leitfaden zur Gestaltung wissenschaftlicher Arbeiten" of the
%     faculties IT Management (Wirtschaftsinformatik) and Engineering,
%     version 1.4 of March 2024 (cited as "ITM"), selected with guide=itm.
% Both guides give the same page layout; they differ in the order of the
% parts and in the position of figure captions (see the options below).
%
% Engine: LuaLaTeX. Bibliography: biblatex + biber (fom-cite-*.def).
% License: MIT, see LICENSE.

\NeedsTeXFormat{LaTeX2e}[2024/06/01]
\ProvidesClass{fom-latex}[2026/12/09 v0.4.0 Seminar paper and thesis, FOM Hochschule (unofficial)]

\RequirePackage{iftex}
% LuaLaTeX is required. A clear message instead of the bare "Emergency stop" of
% \RequireLuaTeX, because the usual cause is the compiler setting on Overleaf.
\ifluatex\else
  \ClassError{fom-latex}{%
    Compiler must be LuaLaTeX. Overleaf: Menu > Compiler > LuaLaTeX.\MessageBreak
    Der Compiler muss LuaLaTeX sein. Overleaf: Menu > Compiler > LuaLaTeX}{%
    The template uses fontspec and LuaTeX features (word count, fonts).}%
  \expandafter\stop
\fi

% ---------------------------------------------------------------- options --
%   type      = seminar | bachelor (default) | master | expose
%                                                        title page and scope
%   citestyle = chicago (default) | chicago-short | harvard | ieee
%                                                        LF 3.2, ITM 6.2
%   guide     = general (default) | itm                  which guideline
%   ibid      = true | false (default)                   "Ebd." (LF 3.2)
%   language  = german (default) | english               strings, hyphenation
%                                                        (T-5, ADR-12)
%   onlinestyle = full (default) | url                   Internet sources by URL
%                                                        and access date (LF 2.6)
%   legalsources = separate (default) | bibliography     court decisions and laws
%                                                        in their own lists or in
%                                                        the bibliography (LF 2.7);
%                                                        with guide=itm one list
%                                                        unless set (ITM 6.3)
%   backmatter = newpage (default) | continuous          lists after the text each
%                                                        on a new page, or the
%                                                        second and later ones
%                                                        running on (ADR-16)
%   yearparens = true | false (default)                  chicago-short: "Vgl. Name
%                                                        (2018), S. 39" (ITM 6.2.1)
%   unofficial = true | false (default)                  "LaTeX-Vorlage inoffiziell"
%                                                        below the logo; only for
%                                                        the template's own example
%                                                        PDFs (ADR-5, B-3)
%   font      = times (default) | arial | calibri | sourcesans
%                                                        one font for the whole
%                                                        paper, sizes adapted
%                                                        (LF 1.2 (2), ITM 5.2.2;
%                                                        ADR-17)
%   titlepage = guide (default) | exam | header          title page of the guides,
%                                                        the centred page of an
%                                                        examination in a module,
%                                                        or a head above the text
%                                                        (ADR-18)
\newcommand*\fom@type{bachelor}
\newcommand*\fom@titlepage{guide}
\newcommand*\fom@citestyle{chicago}
\newcommand*\fom@guide{general}
\newcommand*\fom@language{german}
\newcommand*\fom@onlinestyle{full}
\newcommand*\fom@legalsources{}
\newcommand*\fom@backmatter{newpage}
\newcommand*\fom@fontkey{times}
\newif\iffom@ibid
\newif\iffom@yearparens
\newif\iffom@unofficial
\newif\iffom@itm
\DeclareKeys[fom]{
  type.store = \fom@type,
  type.usage = load,
  citestyle.store = \fom@citestyle,
  citestyle.usage = load,
  guide.store = \fom@guide,
  guide.usage = load,
  ibid.if = fom@ibid,
  ibid.usage = load,
  yearparens.if = fom@yearparens,
  yearparens.usage = load,
  unofficial.if = fom@unofficial,
  unofficial.usage = load,
  language.store = \fom@language,
  language.usage = load,
  onlinestyle.store = \fom@onlinestyle,
  onlinestyle.usage = load,
  legalsources.store = \fom@legalsources,
  legalsources.usage = load,
  backmatter.store = \fom@backmatter,
  backmatter.usage = load,
  font.store = \fom@fontkey,
  font.usage = load,
  titlepage.store = \fom@titlepage,
  titlepage.usage = load,
  unknown.code = \PassOptionsToClass{\CurrentOption}{scrreprt},
}
\ProcessKeyOptions[fom]

\LoadClass[
  fontsize=12bp,           % Word points are PostScript points (bp)
  DIV=12,                  % typearea is overridden by geometry below
  oneside,                 % LF 1.2 (1): one- or two-sided; one-sided by default
  parskip=false,
  numbers=noendperiod,     % "1", "1.1", "2.1.1" (LF Anhang 2, Word)
  chapterprefix=false,
  headings=normal,
  listof=totoc,
  bibliography=totoc,
  toc=chapterentrywithdots,
]{scrreprt}

% Check the option values (a typo would otherwise fall back silently).
% After the error the default is used, so that only one message appears.
\newcommand*\fom@checkoption[4]{%
  \def\fom@ok{0}%
  \@for\fom@v:=#3\do{\Ifstr{#2}{\fom@v}{\def\fom@ok{1}}{}}%
  \Ifstr{\fom@ok}{1}{}{\ClassError{fom-latex}{Unknown value `#2' for option #1}{%
    Allowed values: #3}\edef#2{#4}}}
\fom@checkoption{type}{\fom@type}{seminar,bachelor,master,expose}{bachelor}
\newif\iffom@expose
\Ifstr{\fom@type}{expose}{\fom@exposetrue}{}
% Title page (ADR-18): guide, the title pages of the guides for the type
% (LF Anhang 3, LF Anhang 4 and ITM Anhang I, the exposé page of ADR-11); exam,
% the centred page "als Prüfungsleistung im Rahmen des Moduls" for every type
% (seminar papers, term papers, group papers, self-reflections); header, no
% title page, a head of two lines above the text (transfer tasks).
\fom@checkoption{titlepage}{\fom@titlepage}{guide,exam,header}{guide}
\fom@checkoption{citestyle}{\fom@citestyle}{chicago,chicago-short,harvard,ieee}{chicago}
\fom@checkoption{guide}{\fom@guide}{general,itm}{general}
\Ifstr{\fom@guide}{itm}{\fom@itmtrue}{}
% \IfGuideITM{<itm>}{<general>}: for parts that only one guide asks for.
\newcommand\IfGuideITM[2]{\iffom@itm#1\else#2\fi}
\fom@checkoption{language}{\fom@language}{german,english}{german}
\newif\iffom@english
\Ifstr{\fom@language}{english}{\fom@englishtrue}{}
% Internet sources by their URL and access date only, the variant of LF 2.6
% (T-10): "Vgl. https://…, Zugriff am 05.07.2017." in the citation, the same
% without full stop in the list. A rule of the LF styles; IEEE keeps its own
% format for online sources.
\fom@checkoption{onlinestyle}{\fom@onlinestyle}{full,url}{full}
\newif\iffom@onlineurl
\Ifstr{\fom@onlinestyle}{url}{%
  \Ifstr{\fom@citestyle}{ieee}
    {\ClassWarningNoLine{fom-latex}{onlinestyle=url has no effect with citestyle=ieee}}
    {\fom@onlineurltrue}}{}
% Court decisions and laws in the Rechtsprechungs- and Quellenverzeichnis (LF
% 2.7, ADR-7) or, as some supervisors want, in the bibliography (T-14,
% ADR-13). IEEE has one list either way. guide=itm has one list unless
% legalsources=separate is set: then court decisions and laws get lists of
% their own, as ITM 6.3 allows for legal papers (T-27, ADR-13).
\newif\iffom@legalset
\Ifstr{\fom@legalsources}{}{\def\fom@legalsources{separate}}{\fom@legalsettrue}
\fom@checkoption{legalsources}{\fom@legalsources}{separate,bibliography}{separate}
\newif\iffom@legalbib
\Ifstr{\fom@legalsources}{bibliography}{\fom@legalbibtrue}{}
\newif\iffom@itmlegal
\iffom@itm\iffom@legalset\Ifstr{\fom@legalsources}{separate}{%
  \Ifstr{\fom@citestyle}{ieee}
    {\ClassWarningNoLine{fom-latex}{legalsources=separate has no effect with citestyle=ieee}}
    {\fom@itmlegaltrue}}{}\fi\fi
% Lists after the text (ADR-16): newpage, each list on a new page as up to
% 0.3.3, or continuous, as a user asked: the first list after the text (and
% after the appendix with guide=general) still starts a new page, the
% bibliography's further lists (court decisions, laws, other sources) and the
% AI tools list run on below the one before, with the space before a chapter
% heading. The template's notes on LF and ITM (ADR-9, ADR-16) record no rule
% for a page break there; the default keeps the page break for the users
% of the template. Appendix, glossary and
% declaration keep their new page. See \fom@backbreak.
\fom@checkoption{backmatter}{\fom@backmatter}{newpage,continuous}{newpage}
\newif\iffom@backcontinuous
\Ifstr{\fom@backmatter}{continuous}{\fom@backcontinuoustrue}{}
% Font presets: see "Font" in the layout part below (ADR-17).
\fom@checkoption{font}{\fom@fontkey}{times,arial,calibri,sourcesans}{times}
% chicago-short with the year in brackets, "Vgl. Name (2018), S. 39", the
% example of ITM 6.2.1 (T-26, ADR-10).
\iffom@yearparens\Ifstr{\fom@citestyle}{chicago-short}{}{%
  \ClassWarningNoLine{fom-latex}{yearparens has an effect with citestyle=chicago-short only}}\fi
% Strings in the language of the paper (ADR-12).
\input{fom-strings.def}

% --------------------------------------------------------------- packages --
\RequirePackage{fontspec}
\iffom@english
  \RequirePackage[ngerman,main=english]{babel}
\else
  \RequirePackage[english,main=ngerman]{babel}
\fi
\RequirePackage[autostyle=true]{csquotes}
\RequirePackage{geometry}
\RequirePackage{xcolor}
% Formulas indented by 1 cm (LF 2.5), centred with guide=itm (ITM 5.8
% examples, ADR-6).
\iffom@itm\RequirePackage{amsmath}\else\RequirePackage[fleqn]{amsmath}\fi
\RequirePackage{unicode-math}
\RequirePackage{graphicx}
\graphicspath{{assets/}}
\RequirePackage{booktabs}
\RequirePackage{tabularx}
\RequirePackage{longtable}
\RequirePackage{float}
\RequirePackage{needspace}
\RequirePackage{enumitem}
\RequirePackage{caption}
\RequirePackage[protrusion=false]{microtype}% no margin kerning: the margins are exact (LF 1.2 (9))
\RequirePackage[ngerman]{selnolig}
\RequirePackage{acro}
\RequirePackage{etoolbox}
\RequirePackage{newunicodechar}

% ----------------------------------------------------------------- Layout --

% Font (ADR-17): one font for the whole paper, "eine Schriftart ..., die
% durchgängig verwendet wird" (ITM 5.2.2). The reference is Times New Roman
% 12 pt (LF 1.2 (2a), ITM 5.2.2, Word); another font gets the size that holds
% about as much text on a page: "z. B. Arial in 11,5 pt" (LF 1.2 (2a)),
% "z. B. Arial in 11 pt ... ungefähr 37 Zeilen mit je ungefähr 60 Zeichen
% bzw. 2.200 Zeichen pro Seite" (ITM 5.2.2); footnotes 10 pt Times New Roman
% or 9.5 pt Arial (LF 1.2 (2c), ITM 5.2.2). Every size that is the size of
% the text in the Word template (headings, captions, lists, header) follows
% the size of the text. Each preset is one entry of the table below:
%   font          the font as installed (Windows and macOS have the first
%                 three); used if present
%   substitute    otherwise a free font of TeX Live with the same widths
%                 (same line breaks), files <substitute>-<face><extension>
%   package       the TeX Live package of the substitute
%   size, sizeitm text size in bp with guide=general and with guide=itm
%   footnote      footnote size in bp
%   upm, ascent, descent, linegap
%                 vertical metrics as Word uses them: usWinAscent,
%                 usWinDescent and the part of the hhea line gap beyond them,
%                 in units per em. A single line in Word is
%                 (ascent + descent + linegap) / upm x size, 13.8 bp for
%                 Times New Roman 12 pt; 1.5 lines are 1.5 times that
%                 (ADR-1, ADR-9).
%   math, mathpackage
%                 the formula font (OpenType math) and its TeX Live package
%   linespread    Times only: the value up to 0.3.4 (1.4374), so that a
%                 paper in Times is set exactly as before; computed for the
%                 others (below)
% Another font: a new entry, its key in the list of the option font (above),
% its packages in .github/tl_packages and docs/local-install.md.
\newcommand*\fom@fontpreset[2]{\@namedef{fom@fontpreset@#1}{\SetKeys[fom@font]{#2}}}
\DeclareKeys[fom@font]{
  font.store = \fom@f@font,         substitute.store = \fom@f@sub,
  package.store = \fom@f@package,   extension.store = \fom@f@ext,
  regular.store = \fom@f@regular,   bold.store = \fom@f@bold,
  italic.store = \fom@f@italic,     bolditalic.store = \fom@f@bolditalic,
  size.store = \fom@f@size,         sizeitm.store = \fom@f@sizeitm,
  footnote.store = \fom@f@footnote, upm.store = \fom@f@upm,
  ascent.store = \fom@f@ascent,     descent.store = \fom@f@descent,
  linegap.store = \fom@f@linegap,   math.store = \fom@f@math,
  mathpackage.store = \fom@f@mathpackage, linespread.store = \fom@f@linespread,
}
% Times New Roman, Tinos: metrics of both measured from the font files (the
% same values). TeX Gyre Termes Math: a Times-like formula font.
\fom@fontpreset{times}{font=Times New Roman, substitute=Tinos, package=tinos,
  extension=.ttf, size=12, sizeitm=12, footnote=10,
  upm=2048, ascent=1825, descent=443, linegap=87,
  math=texgyretermes-math.otf, mathpackage=tex-gyre-math, linespread=1.4374}
% Arial, Arimo: the sizes the guides name; LF 1.2 (2a) and ITM 5.2.2 differ.
% Fira Math: a sans-serif formula font for the sans-serif presets (ADR-17).
\fom@fontpreset{arial}{font=Arial, substitute=Arimo, package=arimo,
  extension=.ttf, size=11.5, sizeitm=11, footnote=9.5,
  upm=2048, ascent=1854, descent=434, linegap=67,
  math=FiraMath-Regular.otf, mathpackage=firamath}
% Calibri, Carlito: sizes measured against Times New Roman 12 pt (ADR-17).
\fom@fontpreset{calibri}{font=Calibri, substitute=Carlito, package=carlito,
  extension=.ttf, size=12, sizeitm=12, footnote=10,
  upm=2048, ascent=1950, descent=550, linegap=0,
  math=FiraMath-Regular.otf, mathpackage=firamath}
% Source Sans 3 (free, SIL Open Font License): the font itself is in TeX
% Live; sizes measured against Times New Roman 12 pt (ADR-17).
\fom@fontpreset{sourcesans}{font=Source Sans 3, substitute=SourceSans3, package=sourcesans,
  extension=.otf, italic=RegularIt, bolditalic=BoldIt, size=11.5, sizeitm=11.5, footnote=10,
  upm=1000, ascent=1000, descent=326, linegap=0,
  math=FiraMath-Regular.otf, mathpackage=firamath}
% Read the entry of the chosen preset.
\def\fom@f@regular{Regular}\def\fom@f@bold{Bold}
\def\fom@f@italic{Italic}\def\fom@f@bolditalic{BoldItalic}
\def\fom@f@linespread{}
\@nameuse{fom@fontpreset@\fom@fontkey}
% The sizes used throughout the class, in bp (numbers without unit):
%   \fom@sz       text            \fom@single    single line of the text
%   \fom@fnsz     footnotes       \fom@onehalf   1.5 lines of the text
%   \fom@fnline   single line of a footnote
%   \fom@halfline 1.5 lines minus a single line (Word puts it below a
%                 1.5-line paragraph; ADR-9)
% \fom@fontat{<size>}: that size with single line spacing (title pages).
\edef\fom@sz{\iffom@itm\fom@f@sizeitm\else\fom@f@size\fi}
\edef\fom@fnsz{\fom@f@footnote}
\edef\fom@k{\fpeval{(\fom@f@ascent+\fom@f@descent+\fom@f@linegap)/\fom@f@upm}}
\edef\fom@single{\fpeval{round(\fom@k*\fom@sz,2)}}
\edef\fom@onehalf{\fpeval{round(1.5*\fom@k*\fom@sz,2)}}
\edef\fom@halfline{\fpeval{\fom@onehalf-\fom@single}}
\edef\fom@fnline{\fpeval{round(\fom@k*\fom@fnsz,2)}}
\newcommand*\fom@fontat[1]{\fom@font{#1}{\fpeval{round(\fom@k*#1,2)}}}
% The size of the text for KOMA-Script (\normalsize and the sizes derived
% from it); 12 bp is set when the class is loaded. The space around a figure
% or table placed here (\intextsep) stays that of 12 bp: the guides give the
% space at captions in pt, whatever the font (LF 1.2 (2b), ITM 5.2.2).
\Ifstr{\fom@sz}{12}{}{%
  \edef\fom@intextsep{\the\intextsep}%
  \KOMAoptions{fontsize=\fom@sz bp}%
  \setlength{\intextsep}{\fom@intextsep}}
% \fom@iffontfile{<file>}{<true>}{<false>}: whether a font file is in TeX Live
% or known to luaotfload (fonts of the system), without loading it, so that a
% paper in Times New Roman keeps the fonts of 0.3.4 in the same order.
\newcommand*\fom@iffontfile[1]{%
  \ifnum\directlua{
    local f = "\luaescapestring{#1}"
    local found = kpse.find_file(f, "opentype fonts") or kpse.find_file(f, "truetype fonts")
    if not found and fonts and fonts.names and fonts.names.lookup_font_file then
      local _, _, ok = fonts.names.lookup_font_file(f)
      found = ok
    end
    tex.sprint(found and "1" or "0")}=1
    \expandafter\@firstoftwo\else\expandafter\@secondoftwo\fi}
\IfFontExistsTF{\fom@f@font}{%
  \setmainfont{\fom@f@font}%
}{%
  \fom@iffontfile{\fom@f@sub-\fom@f@regular\fom@f@ext}{%
    \setmainfont{\fom@f@sub}[Extension=\fom@f@ext, UprightFont=*-\fom@f@regular,
      BoldFont=*-\fom@f@bold, ItalicFont=*-\fom@f@italic,
      BoldItalicFont=*-\fom@f@bolditalic]%
  }{%
    \ClassError{fom-latex}{%
      Font `\fom@f@font' not found, nor its substitute `\fom@f@sub'.\MessageBreak
      Install the TeX Live package `\fom@f@package' (docs/local-install.md)}{%
      Option font=\fom@fontkey\space needs the font or the TeX Live package
      \fom@f@package.}%
  }%
}
\fom@iffontfile{\fom@f@math}{%
  \setmathfont{\fom@f@math}%
}{%
  \ClassError{fom-latex}{%
    Formula font `\fom@f@math' not found.\MessageBreak
    Install the TeX Live package `\fom@f@mathpackage' (docs/local-install.md)}{%
    Option font=\fom@fontkey\space needs the TeX Live package \fom@f@mathpackage.}%
}
% Characters missing in the font that reference managers such as
% Zotero often export: map them to available glyphs. Any other missing glyph
% is reported as "Missing character" (checked by scripts/check-thesis.sh).
\newunicodechar{^^^^2010}{-}% hyphen
\newunicodechar{^^^^2011}{\mbox{-}}% non-breaking hyphen
\newunicodechar{^^^^2009}{\,}% thin space
\newunicodechar{^^^^202f}{\,}% narrow no-break space
\tracinglostchars=2

% Font size with an exact line pitch, independent of \linespread.
% Word "single" = 1.15 x size (Times New Roman), "1.5 lines" = 1.725 x size;
% for the other fonts the factor of their metrics (\fom@single, \fom@onehalf).
% All sizes and distances of the Word template are in Word points, which are
% PostScript points: bp in TeX (1 bp = 1.00375 pt).
\newcommand*\fom@font[2]{\linespread{1}\fontsize{#1bp}{#2bp}\selectfont}
% Size and lines of the text, single and 1.5 lines.
\newcommand*\fom@textsingle{\fom@font{\fom@sz}{\fom@single}}
\newcommand*\fom@textonehalf{\fom@font{\fom@sz}{\fom@onehalf}}

% Body text (Word "Standard", LF 1.2 (2a), (3)): 12 pt, 1.5 lines (20.7 pt),
% justified, 0 pt before and 6 pt after a paragraph, no first-line indent.
% Times: 14.454 pt (KOMA, 12 bp) x 1.4374 = 20.776 pt = 20.7 bp; the other
% fonts: 1.5 lines over the \baselineskip of KOMA's \normalsize.
\ifx\fom@f@linespread\@empty
  \edef\fom@f@linespread{\fpeval{\fom@onehalf*1.00375/\strip@pt\baselineskip}}
\fi
\linespread{\fom@f@linespread}
\setlength{\parindent}{0pt}
\setlength{\parskip}{6bp plus 1bp}
% No single first or last line of a paragraph at a page break (ITM 5.3).
\clubpenalty=10000
\widowpenalty=10000
\displaywidowpenalty=10000

% Page (LF 1.2 (9), ITM 5.2.1, Word): A4, top 4 cm, bottom 2 cm, left 4 cm,
% right 2 cm; header 2 cm from the top edge (Word: the top of the header
% line), no footer. Word puts the first baseline of the header and of the text
% 11.34 bp below the edge of its area: the ascent (10.69 bp) and the line gap
% (0.51 bp) of Times New Roman 12 pt, measured in the guide's own PDF (LF
% Anhang 12) and in the Muster Seminararbeit (ADR-9). headsep and topskip
% reproduce it (tests/test_template.py). Another font: the 11.34 bp scaled by
% its size and by its ascent and line gap against those of Times New Roman
% (1825 + 87 units of 2048); no Word document in such a font was measured
% (ADR-17).
\edef\fom@topskip{\fpeval{round(11.34*\fom@sz/12
  *(\fom@f@ascent+\fom@f@linegap)/\fom@f@upm*2048/1912,2)}}
\edef\fom@headsep{\fpeval{45.36+11.34-\fom@topskip}}
\geometry{
  a4paper,
  left=4cm, right=2cm, top=4cm, bottom=2cm,
  headheight=21pt, headsep=\fom@headsep bp, footskip=28pt,
}
\setlength{\topskip}{\fom@topskip bp}
% The footer is empty; the bottom margin of 2 cm holds no text.

% Page numbers (LF 1.2 (10), ITM 5.1, Word): in the header, centred over the
% text; title page counted (I) but without number; front matter Roman,
% text Arabic from 1; appendix and bibliography continue Arabic (Word).
% A plain LaTeX page style: with scrlayer-scrpage the header moved down by
% 1.9 bp on some pages (measured, tests/test_template.py).
\def\ps@fom{%
  \def\@oddhead{\fom@iflandscapepage\fom@landscapehead
    {\hfil{\fom@nocounthere\fom@textsingle\thepage}\hfil}}%
  \let\@evenhead\@oddhead
  \def\@oddfoot{}\let\@evenfoot\@oddfoot}
\pagestyle{fom}
% Chapter pages keep the page number (KOMA would use "plain").
\renewcommand*{\chapterpagestyle}{fom}

% Headings (Word "Überschrift 1-4", LF 1.2 (2b), (8)): 12 pt bold, left at
% the margin, 12 pt before and 6 pt after (the 6 pt come from \parskip of the
% next paragraph), 1.5 lines. The number hangs, the text starts at 1.5 cm
% (Word: hanging indent 851 twips). Chapters do not start a new page (Word).
\setkomafont{disposition}{\normalfont\bfseries}
\newcommand*\fom@numberbox[1]{\makebox[1.5cm][l]{#1}}
\renewcommand*{\chapterformat}{\fom@numberbox{\thechapter}}
\renewcommand*{\sectionformat}{\fom@numberbox{\thesection}}
\renewcommand*{\subsectionformat}{\fom@numberbox{\thesubsection}}
\renewcommand*{\subsubsectionformat}{\fom@numberbox{\thesubsubsection}}
\RedeclareSectionCommand[
  style=section, level=0, indent=0pt,
  beforeskip=12bp, afterskip=1sp,
  font=\fom@nocounthere\fom@textonehalf\bfseries,
  tocindent=0pt, tocnumwidth=1cm,
]{chapter}
\RedeclareSectionCommand[
  beforeskip=12bp, afterskip=1sp,
  font=\fom@nocounthere\fom@textonehalf\bfseries,
  tocindent=0.42cm, tocnumwidth=1.2cm,
]{section}
\RedeclareSectionCommand[
  beforeskip=12bp, afterskip=1sp,
  font=\fom@nocounthere\fom@textonehalf\bfseries,
  tocindent=0.85cm, tocnumwidth=1.4cm,
]{subsection}
\RedeclareSectionCommand[
  beforeskip=12bp, afterskip=1sp,
  font=\fom@nocounthere\fom@textonehalf\bfseries,
  tocindent=1.27cm, tocnumwidth=1.6cm,
]{subsubsection}
% Numbering up to four levels (ITM 5.2.3: "Auf Nummerierung kann ab einer
% Gliederungstiefe größer vier verzichtet werden"); all four in the contents.
\setcounter{tocdepth}{\subsubsectiontocdepth}
\setcounter{secnumdepth}{\subsubsectionnumdepth}

% Table of contents (Word "Verzeichnis 1-4", LF 2.2): 12 pt, 1.5 lines,
% 5 pt between entries, indented by level (LF Anhang 2, "Abstufungsprinzip"),
% dot leaders, page numbers; no bold. The leader is a row of full stops
% without gaps (3 bp apart), as Word draws it (LF, Muster Seminararbeit).
% Page numbers in a box of their own width at the right margin, the leader up
% to the number like Word's tab: a fixed box of 1.55 em was too narrow for
% "VIII" (overfull line in a long ITM contents; T-28).
\renewcommand*\@dotsep{0}
\DeclareTOCStyleEntries[
  beforeskip=5bp,
  entryformat=\normalfont,
  pagenumberformat=\normalfont,
  pagenumberbox=\mbox,
  linefill=\TOCLineLeaderFill,
]{tocline}{chapter,section,subsection,subsubsection}

% Single-spaced lists after a heading (bibliography, AI tools, glossary): Word
% puts the extra space of a 1.5-line paragraph below its line, so the first
% single-spaced line starts 20.7 + 6 bp below the heading's baseline (LF Anhang
% 12, Muster Seminararbeit); TeX's \baselineskip of the list would give
% 13.8 + 6 bp. The difference, 6.9 bp, is added after the heading (ADR-9).
\newcommand*\fom@singleafterheading{\vspace{\fom@halfline bp}}

% Lists of figures and tables (Word "Abbildungsverzeichnis", LF 2.3):
% "Abbildung 1: Title ........ 8", 1.5 lines, no space between entries.
\DeclareCaptionListFormat{fomfigure}{\figurename~#2:}
\DeclareCaptionListFormat{fomtable}{\tablename~#2:}
\captionsetup[figure]{listformat=fomfigure}
\captionsetup[table]{listformat=fomtable}
\AtBeginDocument{%
  \sbox\z@{\figurename~\fom@totalfigures:\ }%
  \DeclareTOCStyleEntry[beforeskip=0pt, indent=0pt, numwidth=\the\wd\z@,
    linefill=\TOCLineLeaderFill, pagenumberbox=\mbox]{tocline}{figure}%
  \sbox\z@{\tablename~\fom@totaltables:\ }%
  \DeclareTOCStyleEntry[beforeskip=0pt, indent=0pt, numwidth=\the\wd\z@,
    linefill=\TOCLineLeaderFill, pagenumberbox=\mbox]{tocline}{table}%
}
\AfterTOCHead[lof]{\interlinepenalty=10000\relax\let\ac\acs\let\acp\acsp}
\AfterTOCHead[lot]{\interlinepenalty=10000\relax\let\ac\acs\let\acp\acsp}

% Lists (Word "Listenabsatz": indent 1.27 cm; ITM 5.5)
\setlist{itemsep=0pt, parsep=0pt, topsep=0pt, partopsep=0pt}
\setlist[itemize]{label=\textbullet, leftmargin=1.27cm}
\setlist[enumerate]{leftmargin=1.27cm}

% Figures and tables (LF 1.2 (7), (8), 2.3; ITM 5.6, 5.7; Word "Beschriftung"):
% numbered through the whole work; caption bold, 12 pt, single line spacing,
% 12 pt before and 6 pt after, "Abbildung 1: Title".
% guide=general: every caption above its figure or table, left-aligned
%   (LF 2.3: "Positionierung oberhalb", LF 1.2 (8): "linksbündig ... fett").
% guide=itm: figure captions below, table captions above, both centred
%   (ITM 2.3, 2.4, 5.7 and its examples).
% Placement: exactly here, between the paragraphs; an explicit placement such
% as [htbp] still lets a float move.
\floatplacement{figure}{H}
\floatplacement{table}{H}
\counterwithout{figure}{chapter}
\counterwithout{table}{chapter}
\counterwithout{footnote}{chapter}
\DeclareCaptionFont{fom}{\fom@nocounthere\fom@textsingle\bfseries}
\iffom@itm
  \captionsetup{font=fom, labelfont=bf, labelsep=colon, justification=centering,
    singlelinecheck=false, skip=6bp}
  \captionsetup[figure]{position=below}
  \captionsetup[table]{position=above}
\else
  \captionsetup{font=fom, labelfont=bf, labelsep=colon, justification=raggedright,
    singlelinecheck=false, skip=6bp}
  \captionsetup[figure]{position=above}
  \captionsetup[table]{position=above}
\fi
% A caption above its figure, table or formula: 32.7 bp from the baseline of
% the text line before it to the baseline of the caption, as Word sets the
% guide's example (LF p. 15: a 1.5 line and the 12 pt before a caption;
% T-17, T-25, ADR-9). TeX puts a float box \lineskip below the descenders of
% the line before it, so the distance changed with the text ("Abbildung" has
% a "g": 2.4 bp more); the kern takes the depth of that line out and adds the
% space still missing (#1). Like the space before a heading it vanishes at
% the top of a page. Another font (ADR-17): 1.5 lines of its size + 12 bp;
% the 1.65 bp of Times change by its 1.5 lines and by the strut of the caption
% line (0.7 of a single line) against those of Times (20.7 and 13.8 bp).
\newcommand*\fom@abovecaption[1]{%
  \par
  \ifdim\prevdepth>-1000\p@\kern\dimexpr#1-\prevdepth\relax\else\kern#1\relax\fi}
\edef\fom@captionkern{\fpeval{1.65+\fom@onehalf-20.7-0.7*(\fom@single-13.8)}}
\iffom@itm
  \AddToHook{env/table/before}{\fom@abovecaption{\fom@captionkern bp}}
\else
  \AddToHook{env/figure/before}{\fom@abovecaption{\fom@captionkern bp}}
  \AddToHook{env/table/before}{\fom@abovecaption{\fom@captionkern bp}}
\fi
% Inside floats: single line spacing, centred content (ITM 5.7).
\g@addto@macro\@floatboxreset{\centering\fom@textsingle\let\ac\acs\let\acp\acsp}
\AddToHook{env/longtable/begin}{\fom@textsingle}

% Landscape figures and tables (B-7): \begin{landscapefigure} ...
% \end{landscapefigure}, likewise landscapetable, with \caption, \label and
% \source as in figure and table. The float is turned by 90 degrees on a page
% of its own: its top lies at the left edge, the binding (LF 1.2 (9): wide
% margin left), the usual way for a one-sided print. It goes out at the start
% of the next page, so the text runs on to the end of the page instead of
% leaving it nearly empty, as a landscape environment with its page break does.
% The PDF shows that page in landscape (/Rotate 90, as pdflscape). The guides
% say nothing about landscape pages; the page number stays where it is on
% every page (LF 1.2 (10), ITM 5.1): upright in the header, centred over the
% text, now of the page read in landscape, i.e. 2 cm from the binding edge.
\newattribute\fom@landscapeattr
\directlua{
  fom = fom or {}
  local attr = luatexbase.registernumber("fom@landscapeattr")
  local hlist, vlist = node.id("hlist"), node.id("vlist")
  local function scan(head)
    for n in node.traverse(head) do
      if node.has_attribute(n, attr) then return true end
      if (n.id == hlist or n.id == vlist) and n.head and scan(n.head) then return true end
    end
    return false
  end
  function fom.landscapepage(box)
    local b = tex.box[box]
    tex.sprint(b and b.head and scan(b.head) and "1" or "0")
  end
}
% Called in the header, where \@outputbox holds the body of the page.
\newcommand*\fom@iflandscapepage{%
  \ifnum\directlua{fom.landscapepage(\number\@outputbox)}=1
    \expandafter\@firstoftwo\else\expandafter\@secondoftwo\fi}
% /Rotate 90 for the page being shipped out, removed after it.
\newif\iffom@rotated
\newtoks\fom@pageattr
\newcommand*\fom@rotatepage{%
  \IfPDFManagementActiveTF{\csname pdfmanagement_add:nnn\endcsname{ThisPage}{Rotate}{90}}{%
    \global\fom@rotatedtrue
    \global\fom@pageattr\expandafter{\the\pdfpageattr}%
    \global\pdfpageattr\expandafter{\the\pdfpageattr/Rotate 90}}}
\AddToHook{shipout/after}{%
  \iffom@rotated
    \global\pdfpageattr\expandafter{\the\fom@pageattr}\global\fom@rotatedfalse
  \fi}
% The page number of a landscape page: the header box starts at the left
% margin on the baseline of the header; the header of the turned page has its
% baseline \headsep left of the text (2 cm + 11.34 bp from the edge, as on
% every page) and its centre half the text height below the top of the text.
% Turned as the float, counter-clockwise.
\newcommand*\fom@landscapehead{%
  \fom@rotatepage
  \rlap{\kern-\headsep\lower\dimexpr\headsep+.5\textheight\relax\hbox{%
    \pdfextension save\relax
    \pdfextension setmatrix{0 1 -1 0}\relax
    \hbox to\z@{\hss\fom@nocounthere\fom@textsingle\thepage\hss}%
    \pdfextension restore\relax}}%
  \hfil}
\newsavebox\fom@landscapebox
\newcommand*\fom@landscape@begin[1]{%
  \@float{#1}[p]%
  \setattribute\fom@landscapeattr{1}%
  \begin{lrbox}\fom@landscapebox
  % The width of the text is the height of the turned page; the content
  % starts at its top like the content of a normal page.
  \begin{minipage}[c][\textwidth][t]{\textheight}%
  \@floatboxreset}
\newcommand*\fom@landscape@end{%
  \end{minipage}\end{lrbox}%
  \rotatebox{90}{\usebox\fom@landscapebox}%
  \end@float}
\NewDocumentEnvironment{landscapefigure}{}{\fom@landscape@begin{figure}}{\fom@landscape@end}
\NewDocumentEnvironment{landscapetable}{}{\fom@landscape@begin{table}}{\fom@landscape@end}

% Source below a figure or table (LF 2.3): "Quelle: In Anlehnung an
% Langguth, H., Wertmanagement, 2008, S. 8". \source{<text>} prints the line;
% \sourcecite[<prenote>][<page>]{<key>} formats the citation in the chosen
% citation style (defined in fom-cite-*.def). Font of the text, left-aligned.
\newcommand*\fom@beforesource{\vspace{4bp}}% other below a formula (fom-formulas.def)
\NewDocumentCommand\source{+m}{%
  \par\fom@beforesource
  {\fom@nocounthere\fom@textsingle\raggedright \fom@s{source}: #1\par}}

% Column type L{<width>}: fixed width, left-aligned (narrow cells look odd
% when justified).
\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}

% Quotations (LF 3.1, ITM 6.2): short quotes in the text with \enquote;
% a longer quotation (exception) single-spaced and indented:
% \begin{longquote} ... \end{longquote}
\NewDocumentEnvironment{longquote}{}{%
  \par\addvspace{6bp}%
  \begingroup
  \leftskip=1cm\relax
  \fom@textsingle\noindent\ignorespaces
}{%
  \par\endgroup
  \addvspace{6bp}%
}

% Footnotes (LF 1.2 (2c), (6), ITM 5.4, Word "Fußnotentext"): 10 pt, single
% line spacing, separated by a rule, numbered through, left-aligned
% (LF: "Empfehlung: Fußnote linksbündig formatieren").
\setkomafont{footnote}{\fom@nocounthere\fom@font{\fom@fnsz}{\fom@fnline}}
\deffootnote[0.45cm]{0.45cm}{0pt}{\makebox[0.45cm][l]{\textsuperscript{\thefootnotemark}}}
\let\fom@makefntext\@makefntext
% Left-aligned: ragged right without \raggedright, which would reset the
% indent KOMA sets with \leftskip.
\renewcommand\@makefntext[1]{\fom@makefntext{\rightskip=0pt plus 3em\relax#1}}
\setfootnoterule[0.4pt]{5cm}
\interfootnotelinepenalty=10000

% List of abbreviations (LF 2.4, ITM 2.5, Muster): alphabetical, short form
% and long form in two columns.
\newlength\abbreviationwidth
\setlength\abbreviationwidth{2.5cm}
\ExplSyntaxOn
\NewAcroTemplate[list]{fomcolumns}
  {
    \acroheading
    \acropreamble
    \par
    \interlinepenalty = 10000 \relax
    \acronymsmapF
      {
        \noindent \hangindent = \abbreviationwidth \relax
        \makebox [ \abbreviationwidth ] [ l ] { \acrowrite{short} }
        \acrowrite{list} \par
      }
      { \AcroRerun }
  }
\ExplSyntaxOff
\acsetup{
  make-links=true,
  list/template=fomcolumns,
  list/heading=addchap,
  list/name=\fom@s{abbreviations},
  % acro does not record uses inside floats, so "used only" would drop
  % abbreviations that occur only in tables: list every declared one.
  list/display=all,
  list/sort=true,
}

% Formulas (LF 2.5): indented by 1 cm, set off by a double line, numbered
% "(1)", "(1a)"; captioned "Formel 1:" with a source; list of formulas and
% symbols. See fom-formulas.def.
\input{fom-formulas.def}
% Glossary, algorithms and source code (ITM 2.1, 5.1, 5.9): fom-lists.def.
\input{fom-lists.def}

% ------------------------------------------------------------- citations --
% The citation style module: fom-cite-chicago.def (default), -chicago-short,
% -harvard, -ieee.
% It loads biblatex and defines \citecf, \citeq, \citesee and \sourcecite.
\input{fom-cite-\fom@citestyle.def}
% Laws are cited in the text, not in a footnote (LF 2.7): \citelaw[§~433
% Abs.~2]{bgb} gives "§ 433 Abs. 2 BGB" (the abbreviation from shorttitle,
% else the title) and lists the law in the Quellenverzeichnis. Same in
% every citation style.
\newbibmacro*{fom:law}{%
  \iffieldundef{shorttitle}{\printfield[citetitle]{title}}{\printfield{shorttitle}}}
\DeclareCiteCommand{\fom@citelaw}
  {\usebibmacro{prenote}}
  {\printtext[bibhyperref]{\usebibmacro{fom:law}}}
  {\multicitedelim}
  {\usebibmacro{postnote}}
\NewDocumentCommand\citelaw{o m}{\IfValueTF{#1}{\fom@citelaw[#1][]{#2}}{\fom@citelaw{#2}}}
% onlinestyle=url (LF 2.6 variant, T-10): an Internet source with a URL is
% cited by "URL, Zugriff am TT.MM.JJJJ" in every citation of the LF styles
% ("Ebd." stays); without a URL as usual. The list: fom-cite-common.def.
\iffom@onlineurl
  \letbibmacro{fom:cite:full}{cite}
  \renewbibmacro*{cite}{%
    \ifboolexpr{test {\ifentrytype{online}} and not test {\iffieldundef{url}}
                 and not (test {\ifciteibid} and not test {\iffirstonpage})}
      {\usebibmacro{fom:urlaccess}}
      {\usebibmacro{fom:cite:full}}}
\fi

% hyperref last: it patches commands of the packages above.
\RequirePackage{hyperref}
\hypersetup{hidelinks, pdfdisplaydoctitle=true, hypertexnames=false}

% --------------------------------------------------------------- metadata --
\newcommand*\fom@title{Titel der Arbeit}
\newcommand*\fom@author{Vorname Nachname}
\newcommand*\fom@studentid{}
\newcommand*\fom@supervisor{}
\newcommand*\fom@secondsupervisor{}
\newcommand*\fom@studycentre{}
\newcommand*\fom@programme{}
\newcommand*\fom@degree{}
\newcommand*\fom@semester{}
\newcommand*\fom@module{}
\newcommand*\fom@kind{}
\newcommand*\fom@company{}
\newcommand*\fom@date{\today}
\newcommand*\fom@place{}
\newcommand*\fom@signature{}
\newcommand*\fom@logo{fom-logo}
\newcommand*\fom@wordtarget{}
\newif\iffom@wordsontitle

\newcommand*\fom@subtitle{}
\newcommand*\fom@address{}
\newcommand*\fom@email{}
\newcommand*\fom@supervisorlabel{}
\newif\iffom@authorset

\renewcommand*\title[1]{\renewcommand*\fom@title{#1}}
% A subtitle on a line of its own below the title (ADR-18).
\renewcommand*\subtitle[1]{\renewcommand*\fom@subtitle{#1}}
\renewcommand*\author[1]{\global\fom@authorsettrue\renewcommand*\fom@author{#1}}
\newcommand*\studentid[1]{\renewcommand*\fom@studentid{#1}}
% \supervisor[<label>]{<name>}: the label replaces "Betreuer/-in",
% "Erstgutachter/-in" or "vorgelegt bei" of the title page (ADR-18).
\newcommand*\supervisor[2][]{\renewcommand*\fom@supervisorlabel{#1}%
  \renewcommand*\fom@supervisor{#2}}
\newcommand*\fom@svlabel[1]{%
  \ifx\fom@supervisorlabel\@empty\fom@s{#1}\else\fom@supervisorlabel\fi}
\newcommand*\secondsupervisor[1]{\renewcommand*\fom@secondsupervisor{#1}}
\newcommand*\studycentre[1]{\renewcommand*\fom@studycentre{#1}}
\newcommand*\programme[1]{\renewcommand*\fom@programme{#1}}
\newcommand*\degree[1]{\renewcommand*\fom@degree{#1}}
\newcommand*\semester[1]{\renewcommand*\fom@semester{#1}}
\newcommand*\module[1]{\renewcommand*\fom@module{#1}}
\newcommand*\thesiskind[1]{\renewcommand*\fom@kind{#1}}
\newcommand*\company[1]{\renewcommand*\fom@company{#1}}
\renewcommand*\date[1]{\renewcommand*\fom@date{#1}}
\newcommand*\place[1]{\renewcommand*\fom@place{#1}}
% Optional image of the signature for the PDF upload (LF 1.3, footnote 21).
\newcommand*\signature[1]{\renewcommand*\fom@signature{#1}}
% Logo on the title page; \logo{} removes it.
\newcommand*\logo[1]{\renewcommand*\fom@logo{#1}}
% Title page from the Online-Campus (LF 2.1: FOM provides the title page of a
% thesis): \titlepagepdf{titelblatt.pdf} puts the first page of that PDF in
% place of the title page set by the template; it counts as page I without
% a number (pdfpages default: page style empty). pdfpages is loaded only then.
\newcommand*\fom@titlepagepdf{}
\newcommand*\titlepagepdf[1]{\renewcommand*\fom@titlepagepdf{#1}}
\AtEndPreamble{\ifx\fom@titlepagepdf\@empty\else\RequirePackage{pdfpages}\fi}
% Seminar papers: number of words the module asks for (LF 1.2 (10a),
% e.g. 4,000), checked by scripts/check-thesis.sh; \wordsontitle prints the
% word count on the title page (Muster Seminararbeit: "Anzahl Wörter").
\newcommand*\wordtarget[1]{\renewcommand*\fom@wordtarget{#1}}
\newcommand*\wordsontitle{\fom@wordsontitletrue}

% Default kind of work and degree from the class option type.
\Ifstr{\fom@type}{seminar}{\renewcommand*\fom@kind{\fom@s{seminar}}}{}
\Ifstr{\fom@type}{bachelor}{\renewcommand*\fom@kind{\fom@s{bachelor}}%
  \renewcommand*\fom@degree{Bachelor of Science (B.Sc.)}}{}
\Ifstr{\fom@type}{master}{\renewcommand*\fom@kind{\fom@s{master}}%
  \renewcommand*\fom@degree{Master of Science (M.Sc.)}}{}
\Ifstr{\fom@type}{expose}{\renewcommand*\fom@kind{\fom@s{expose}}%
  \renewcommand*\fom@degree{Bachelor of Science (B.Sc.)}}{}
% Parts after the text: unnumbered (LF 1.1), numbered chapters in an exposé
% (ADR-11: the outline of the module counts them on, "6 Literaturverzeichnis").
\newcommand\fom@backchap[1]{\iffom@expose\chapter{#1}\else\addchap{#1}\fi}

% Several authors (group papers, ADR-18):
%   \addauthor[studentid=123456, address={Musterstraße 1, 12345 Musterstadt},
%     email=vorname.nachname@example.org, signature=<image>]{Vorname Nachname}
% adds one person; every key is optional. \author, \studentid and \signature
% are the first person, as before; without \author the first \addauthor is.
% Address and e-mail appear on the title page titlepage=exam only: ITM
% (footnote 11) advises against them, LF Anhang 3 and 4 show none.
\DeclareKeys[fom@person]{
  studentid.store = \fom@p@studentid,
  address.store = \fom@p@address,
  email.store = \fom@p@email,
  signature.store = \fom@p@signature,
}
\newcommand*\fom@authors{}
\NewDocumentCommand\addauthor{O{}m}{%
  \begingroup
  \def\fom@p@studentid{}\def\fom@p@address{}\def\fom@p@email{}\def\fom@p@signature{}%
  \SetKeys[fom@person]{#1}%
  \xdef\fom@authors{\unexpanded\expandafter{\fom@authors}%
    \noexpand\fom@person{\unexpanded{#2}}{\unexpanded\expandafter{\fom@p@studentid}}%
    {\unexpanded\expandafter{\fom@p@address}}{\unexpanded\expandafter{\fom@p@email}}%
    {\unexpanded\expandafter{\fom@p@signature}}}%
  \endgroup}
% At \begin{document}: the first \addauthor becomes the first person if
% \author is not set; \fom@allauthors lists every person as
% \fom@person{<name>}{<student ID>}{<address>}{<e-mail>}{<signature>}, the
% layouts define \fom@person and run it; \iffom@group: more than one person.
\newif\iffom@group
\newcount\fom@nauthors
\newcount\fom@i
\def\fom@popfirst\fom@person#1#2#3#4#5#6\@nil{%
  \renewcommand*\fom@author{#1}\renewcommand*\fom@studentid{#2}%
  \renewcommand*\fom@address{#3}\renewcommand*\fom@email{#4}%
  \renewcommand*\fom@signature{#5}\renewcommand*\fom@authors{#6}}
\newcommand\fom@setupauthors{%
  \iffom@authorset\else\ifx\fom@authors\@empty\else
    \expandafter\fom@popfirst\fom@authors\@nil
  \fi\fi
  \ifx\fom@authors\@empty\else\global\fom@grouptrue\fi
  \xdef\fom@allauthors{\noexpand\fom@person{\unexpanded\expandafter{\fom@author}}%
    {\unexpanded\expandafter{\fom@studentid}}{\unexpanded\expandafter{\fom@address}}%
    {\unexpanded\expandafter{\fom@email}}{\unexpanded\expandafter{\fom@signature}}%
    \unexpanded\expandafter{\fom@authors}}%
  \begingroup
  \gdef\fom@pdfauthors{}\global\fom@nauthors\z@
  \def\fom@person##1##2##3##4##5{\global\advance\fom@nauthors\@ne
    \ifnum\fom@nauthors>\@ne\g@addto@macro\fom@pdfauthors{, }\fi
    \g@addto@macro\fom@pdfauthors{##1}}%
  \fom@allauthors
  \endgroup}
% \fom@ifempty{<text>}{<empty>}{<else>}: for the fields of a person.
\newcommand\fom@ifempty[1]{\def\fom@tmp{#1}%
  \ifx\fom@tmp\@empty\expandafter\@firstoftwo\else\expandafter\@secondoftwo\fi}
% "Vorname Nachname, Matrikelnummer 123456" on the title pages of the guides.
\newcommand\fom@nameid[2]{#1\fom@ifempty{#2}{}{, \fom@s{studentid}~#2}}

% PDF metadata: title (with the subtitle) and every author.
\AtBeginDocument{%
  \fom@setupauthors
  \hypersetup{pdftitle={\fom@title}, pdfauthor={\fom@author}}%
  \ifx\fom@subtitle\@empty\else\hypersetup{pdftitle={\fom@title: \fom@subtitle}}\fi
  \iffom@group\hypersetup{pdfauthor={\fom@pdfauthors}}\fi
}

% ------------------------------------------------------------ title page --
% Front matter: Roman numbers, the title page counts as I but shows none
% (LF 1.2 (10)).
\AtBeginDocument{\pagenumbering{Roman}}

% The FOM logo. With the option unofficial the mark "LaTeX-Vorlage
% inoffiziell" stands below it: the example PDFs, screenshots and release
% previews of this template are not documents of FOM Hochschule (ADR-5). A
% student's paper shows the logo alone, as the title page models do (LF
% Anhang 3 and 4, ITM Anhang I; B-3).
\newcommand\fom@logoblock{%
  \ifx\fom@logo\@empty\else
    \begin{minipage}[t]{3cm}\centering
      \includegraphics[width=2.2cm]{\fom@logo}\par
      \iffom@unofficial\vspace{2pt}{\fom@font{7}{8}\fom@s{unofficial}\par}\fi
    \end{minipage}%
  \fi}

% Title page of a seminar paper (LF Anhang 3, Muster Seminararbeit):
% left-aligned, the lines naming the university, programme, semester, kind of
% work and title bold. The lines sit on the grid of empty Word paragraphs
% (1.5 lines + 6 pt = 26.7 bp) as in LF Anhang 3: the university in the first
% line of the text area, the study centre right below it (Muster), then one
% empty line, the programme, two empty lines, the semester, four, the kind of
% work, two, the title, two, the details line by line (ADR-9). The logo stands
% in the top margin, so that it does not move the grid.
\newcommand*\fom@titleemptylines[1]{\vspace{\dimexpr \fpeval{\fom@onehalf+6}bp*#1\relax}}
% A box of zero width at the start of the first line: the logo ends at the
% right margin whatever the length of the line (the English name of the
% university fills it, and the logo broke to a line of its own, B-3).
\newcommand\fom@logoinmargin{%
  \ifx\fom@logo\@empty\else
    \leavevmode\rlap{\hbox to\linewidth{\hfill
      \smash{\raisebox{\dimexpr\topskip+1.2cm\relax}{\fom@logoblock}}}}%
  \fi}
\newcommand\fom@seminartitle{%
  \begingroup
  \fom@nocounthere
  \fom@textonehalf\raggedright
  \fom@logoinmargin\textbf{\fom@s{university}}\par
  \ifx\fom@studycentre\@empty\else\textbf{\fom@studycentre}\par\fi
  \fom@titleemptylines{1}%
  \ifx\fom@programme\@empty\else
    \textbf{\fom@s{parttime} \fom@programme}\par\fi
  \fom@titleemptylines{2}%
  \ifx\fom@semester\@empty\else\textbf{\fom@semester}\par\fi
  \fom@titleemptylines{4}%
  \textbf{\fom@kind\ifx\fom@module\@empty\else\ \fom@s{kindin} \fom@module\fi}\par
  \fom@titleemptylines{2}%
  \ifx\fom@title\@empty\else\textbf{\fom@title}\par\fi
  \ifx\fom@subtitle\@empty\else\textbf{\fom@subtitle}\par\fi
  \fom@titleemptylines{2}%
  \vspace{6bp}\setlength{\parskip}{0pt}% details: lines without 6 pt between (LF Anhang 3)
  \ifx\fom@supervisor\@empty\else \fom@svlabel{supervisor}: \fom@supervisor\par\fi
  \iffom@group
    \fom@seminarauthors
  \else
    \ifx\fom@author\@empty\else\fom@s{author}: \fom@author\par\fi
    \ifx\fom@studentid\@empty\else \fom@s{studentid}: \fom@studentid\par\fi
  \fi
  \ifx\fom@date\@empty\else\fom@s{submission}: \fom@date\par\fi
  \iffom@wordsontitle \fom@s{words}: \fom@wordsonly\par\fi
  \endgroup}
% Several authors on the seminar title page: one line each below the label,
% "Vorname Nachname, Matrikelnummer 123456" (ADR-18).
\newcommand\fom@seminarauthors{%
  \begingroup
  \settowidth\dimen@{\fom@s{authors}:\ }%
  \leftskip\dimen@
  \noindent\llap{\fom@s{authors}:\ }%
  \def\fom@person##1##2##3##4##5{\fom@nameid{##1}{##2}\par}%
  \fom@allauthors
  \endgroup}

% Title page of a thesis (LF Anhang 4, ITM Anhang I): centred, the logo
% above the name of the university; details at the bottom in two columns.
\newcommand\fom@thesistitle{%
  \begingroup
  \fom@nocounthere
  \centering
  \ifx\fom@logo\@empty\else\fom@logoblock\par\vspace{0.6cm}\fi
  {\fom@fontat{16}\fom@s{university}\par}%
  \ifx\fom@studycentre\@empty\else
    \vspace{6pt}{\fom@textsingle\fom@studycentre\par}\fi
  \vspace{2cm}%
  \ifx\fom@kind\@empty\else{\fom@fontat{14}\bfseries\fom@kind\par}\fi
  \ifx\fom@programme\@empty\else
    \vspace{6pt}{\fom@textsingle\fom@s{programme} \fom@programme\par}\fi
  \ifx\fom@degree\@empty\else
    \vspace{1.2cm}%
    {\fom@textsingle\fom@s{degreeof}\par}%
    \vspace{6pt}{\fom@fontat{14}\fom@degree\par}%
  \fi
  \vspace{1.2cm}%
  {\fom@textsingle\fom@s{subject}\par}%
  \ifx\fom@title\@empty\else\vspace{6pt}{\fom@fontat{14}\bfseries\fom@title\par}\fi
  \ifx\fom@subtitle\@empty\else\vspace{6pt}{\fom@fontat{14}\fom@subtitle\par}\fi
  \vspace{1.5cm}%
  \iffom@group
    % Several authors (ADR-18): one line each, with the student ID.
    {\fom@textsingle\fom@s{by}\par
      \def\fom@person##1##2##3##4##5{\vspace{6pt}\fom@nameid{##1}{##2}\par}%
      \fom@allauthors}%
  \else
    \ifx\fom@author\@empty\else{\fom@textsingle\fom@s{by}\par\vspace{6pt}\fom@author\par}\fi
  \fi
  \vfill
  {\fom@font{\fom@sz}{\fpeval{1.25*\fom@single}}\raggedright
    \begin{tabular}{@{}ll@{}}
      \ifx\fom@supervisor\@empty\else \fom@svlabel{firstexaminer} & \fom@supervisor\\\fi
      \ifx\fom@secondsupervisor\@empty\else \fom@s{secondexaminer} & \fom@secondsupervisor\\\fi
      \iffom@group\else\ifx\fom@studentid\@empty\else \fom@s{studentid} & \fom@studentid\\\fi\fi
      \ifx\fom@date\@empty\else\fom@s{submission} & \fom@date\fi
    \end{tabular}\par}%
  \endgroup}

% Title page of an examination in a module (titlepage=exam, ADR-18; the
% exposé with titlepage=guide, ADR-11): centred like the title page of a
% thesis; title, subtitle, the authors with student ID (address and e-mail if
% given), then "<kind> als Prüfungsleistung im Rahmen des Moduls <module>",
% degree, programme, university, date and the supervisor at the bottom. Every
% empty field drops its line: no module, no "als Prüfungsleistung …"; an empty
% \degree{}, no "zur Erlangung des akademischen Grades …".
% \fom@gap: 6 pt before a line of a block, not before its first line.
\newcommand\fom@examtitle{%
  \begingroup
  \fom@nocounthere
  \centering
  \ifx\fom@logo\@empty\else\fom@logoblock\par\vspace{0.6cm}\fi
  \ifx\fom@title\@empty\else{\fom@fontat{14}\bfseries\fom@title\par}\fi
  \ifx\fom@subtitle\@empty\else\vspace{6pt}{\fom@fontat{14}\fom@subtitle\par}\fi
  \fom@examgap{1.5cm}{1cm}%
  \iffom@group
    \fom@examauthors
  \else
    {\fom@textsingle\def\fom@gap{}%
      \ifx\fom@author\@empty\else\fom@author\par\def\fom@gap{\vspace{6pt}}\fi
      \ifx\fom@studentid\@empty\else\fom@gap\fom@s{studentid}: \fom@studentid\par\fi
      \ifx\fom@address\@empty\else\vspace{6pt}\fom@address\par\fi
      \ifx\fom@email\@empty\else\vspace{6pt}\fom@email\par\fi}%
  \fi
  \fom@examgap{2cm}{1.2cm}%
  \ifx\fom@kind\@empty\else{\fom@fontat{14}\bfseries\fom@kind\par}\fi
  \ifx\fom@module\@empty\else
    \vspace{6pt}{\fom@textsingle\fom@s{examination}\par}%
    \vspace{6pt}{\fom@fontat{14}\fom@module\par}%
  \fi
  \fom@examgap{1.2cm}{0.8cm}%
  {\fom@textsingle\def\fom@gap{}%
    \ifx\fom@degree\@empty\else
      \fom@s{academicdegree} \fom@degree\par\def\fom@gap{\vspace{6pt}}\fi
    \ifx\fom@programme\@empty\else
      \fom@gap\fom@s{programme} \fom@programme\par\def\fom@gap{\vspace{6pt}}\fi
    \fom@gap\fom@s{ofuniversity}\par
    \ifx\fom@studycentre\@empty\else\vspace{6pt}\fom@studycentre\par\fi}%
  \ifx\fom@date\@empty\else
    \fom@examgap{1.2cm}{0.8cm}%
    {\fom@textsingle\fom@date\par}%
  \fi
  \vfill
  \ifx\fom@supervisor\@empty\else
    {\fom@textsingle\fom@svlabel{submittedto}\par\vspace{6pt}\fom@supervisor\par}\fi
  \endgroup}
% Several authors on the exam title page: two columns, each person centred
% in a column of 45 % of the text width (name, student ID, address, e-mail,
% single-spaced); an odd last person centred below; 12 pt between the rows.
% The gaps around them are smaller than with one author, so that five
% persons, the logo and every line fit on the page (ADR-18).
\newcommand\fom@examperson[4]{%
  \begin{minipage}[t]{0.45\linewidth}\centering
    #1\par
    \fom@ifempty{#2}{}{\fom@s{studentid}: #2\par}%
    \fom@ifempty{#3}{}{#3\par}%
    \fom@ifempty{#4}{}{#4\par}%
  \end{minipage}}
\newcommand*\fom@examgap[2]{\vspace{\iffom@group#2\else#1\fi}}
\newcommand\fom@examauthors{%
  \begingroup
  \fom@textsingle
  \fom@i\z@
  \def\fom@person##1##2##3##4##5{%
    \global\advance\fom@i\@ne
    \ifodd\fom@i
      \ifnum\fom@i=\fom@nauthors
        \par\fom@examperson{##1}{##2}{##3}{##4}\par
      \else
        \par\noindent\fom@examperson{##1}{##2}{##3}{##4}\hfill
      \fi
    \else
      \fom@examperson{##1}{##2}{##3}{##4}\par
      \ifnum\fom@i<\fom@nauthors\vspace{12pt}\fi
    \fi}%
  \fom@allauthors
  \endgroup}

% titlepage=header (ADR-18): no title page; above the text on its first page
% (Arabic 1, printed by \mainmatter) the module in bold, below it the
% semester and the supervisor, "Wintersemester 2026/27 | Prof. Dr. …", then
% the text after one empty line. An empty field drops its part. The names of
% the authors are in the PDF metadata.
\newif\iffom@headerpending
\newcommand\fom@headerblock{%
  \begingroup
  \fom@nocounthere
  \fom@textsingle\raggedright
  \ifx\fom@module\@empty\else{\bfseries\fom@module\par}\fi
  \ifx\fom@semester\@empty
    \ifx\fom@supervisor\@empty\else\fom@supervisor\par\fi
  \else
    \fom@semester\ifx\fom@supervisor\@empty\else\ \textbar\ \fom@supervisor\fi\par
  \fi
  \endgroup
  \vspace{\fom@onehalf bp}}

\newcommand\maketitlepage{%
  \clearpage
  \ifx\fom@titlepagepdf\@empty
    \Ifstr{\fom@titlepage}{header}{\global\fom@headerpendingtrue}{%
      \thispagestyle{empty}%
      \Ifstr{\fom@titlepage}{exam}{\fom@examtitle}{%
        \Ifstr{\fom@type}{seminar}{\fom@seminartitle}{%
          \iffom@expose\fom@examtitle\else\fom@thesistitle\fi}}%
      \clearpage}%
  \else
    \includepdf[pages=1]{\fom@titlepagepdf}%
  \fi
  \iffom@itm\iffom@confidential\fom@printconfidentiality\fi\fi
}

% ------------------------------------------------------ confidentiality --
% Sperrvermerk (LF 1.3, ITM 7.2), wording of both guides. An English paper
% gets the "Confidentiality Clause" both guides print for English papers
% (T-11, ADR-14); the strings are in fom-strings.def.
% guide=general: after the lists, before the text, Roman page number, listed
%   in the contents (LF 1.3).
% guide=itm: directly after the title page, without page number and not in
%   the contents (ITM 7.2). \confidential in metadata.tex switches it on.
\newif\iffom@confidential
\newcommand*\confidential{\fom@confidentialtrue}
% "<place>, <date>" below the text of the confidentiality clause and of the
% declaration; without a date only the place.
\newcommand*\fom@placedate{%
  \ifx\fom@place\@empty\else\fom@place\ifx\fom@date\@empty\else, \fi\fi\fom@date}
% Several authors (ADR-18): one signature line each, 1 cm apart: place and
% date, a line to sign on (with the image of \signature or of the key
% signature above it) and the name; the labels once below the last line.
% Five persons fit below the declaration on its page.
\newcommand\fom@groupsignatures[3]{%
  \vspace{2\baselineskip}%
  {\fom@textsingle\setlength{\parskip}{0pt}\raggedright
    \fom@i\z@
    \def\fom@person##1##2##3##4##5{%
      \global\advance\fom@i\@ne
      \noindent\makebox[5.2cm][l]{\fom@placedate}%
      \makebox[5.4cm][l]{\rlap{\fom@ifempty{##5}{}{\smash{%
        \includegraphics[height=0.9cm, width=5cm, keepaspectratio]{##5}}}}%
        \rule[-2pt]{5cm}{0.4pt}}%
      ##1\par
      \ifnum\fom@i<\fom@nauthors\vspace{\dimexpr1cm-\baselineskip\relax}\fi}%
    \fom@allauthors
    \noindent\makebox[5.2cm][l]{#1}\makebox[5.4cm][l]{#2}#3\par}}
\newcommand\fom@confidentialitysignature{%
  \iffom@group
    \fom@groupsignatures{\fom@s{confplacedate}}{\fom@s{confsignature}}{\fom@s{confname}}%
  \else\fom@confidentialitysignatureone\fi}
\newcommand\fom@confidentialitysignatureone{%
  \vspace{2\baselineskip}%
  {\fom@textsingle\noindent
    \makebox[7.5cm][l]{\fom@placedate}%
    \ifx\fom@signature\@empty\else
      \includegraphics[height=1.4cm, width=5cm, keepaspectratio]{\fom@signature}%
    \fi\par
    \noindent\makebox[7.5cm][l]{\fom@s{confplacedate}}\fom@s{confsignature}\par}}
\newcommand\fom@printconfidentiality{%
  \clearpage
  \iffom@itm
    \thispagestyle{empty}\addchap*{\fom@s{confidentiality}}%
  \else
    \addchap{\fom@s{confidentiality}}%
  \fi
  \fom@s{confstart}\ifx\fom@company\@empty\else\ (\fom@company)\fi.
  \fom@s{confend}\par
  \fom@confidentialitysignature
  \clearpage
  % ITM: the confidentiality clause does not count as a page of the work.
  \iffom@itm\addtocounter{page}{-1}\fi
}

% ----------------------------------------------------------- front matter --
% Headings of the lists: like a chapter, unnumbered, each on a new page,
% listed in the contents (LF 2.2, ITM 5.1).
\AddToHook{cmd/tableofcontents/before}{\clearpage}
\AddToHook{cmd/listoffigures/before}{\clearpage}
\AddToHook{cmd/listoftables/before}{\clearpage}

% \makefrontmatter: contents, lists of figures and tables (only if present),
% lists of algorithms and source code (only if present, ITM 5.9), list of
% abbreviations (only if abbreviations are declared), list of
% formulas and symbols (only if present, LF 1.1, 2.5), and with
% guide=general the confidentiality clause (LF 1.1, 1.3).
\newcommand*\fom@totalfigures{0}
\newcommand*\fom@totaltables{0}
\newif\iffom@hasabbreviations
\newcommand\makefrontmatter{%
  \tableofcontents
  \ifnum\fom@totalfigures>0 \listoffigures\fi
  \ifnum\fom@totaltables>0 \listoftables\fi
  \fom@printcodelists
  \iffom@hasabbreviations\clearpage\printacronyms[exclude=glossary]\fi
  \fom@printformulas
  \iffom@itm\else\iffom@confidential\fom@printconfidentiality\fi\fi
}
\let\fom@DeclareAcronym\DeclareAcronym
\renewcommand\DeclareAcronym{\global\fom@hasabbreviationstrue\fom@DeclareAcronym}

% ------------------------------------------------------------ main matter --
% Text from Arabic page 1 (LF 1.2 (10)); the word count runs from here.
\providecommand\mainmatter{}
\renewcommand\mainmatter{%
  \clearpage
  \pagenumbering{arabic}%
  \directlua{fom.counting = true}%
  \iffom@headerpending\global\fom@headerpendingfalse\fom@headerblock\fi
}

% ------------------------------------------------------------ appendix --
% \addappendix{<title>}{<file>} registers a part of the appendix; each part is
% named separately with a capital Roman numeral, "Anhang I: Fragebogen"
% (LF 2.8, ITM 5.1). Figures and tables in it are captioned as in the text.
\newcounter{fomappendix}
\renewcommand*\thefomappendix{\Roman{fomappendix}}
\newcommand*\fom@appendixlist{}
\newcommand\addappendix[2]{%
  \g@addto@macro\fom@appendixlist{\fom@appendixpart{#1}{#2}}}
\newcommand\fom@appendixpart[2]{%
  \refstepcounter{fomappendix}%
  \addsec{\fom@s{appendix} \thefomappendix: #1}%
  \input{#2}\par}
\newcommand\fom@printappendix{%
  \ifx\fom@appendixlist\@empty\else
    \clearpage
    \fom@backchap{\fom@s{appendix}}%
    \fom@appendixlist
  \fi}

% ---------------------------------------------------- AI tools list --
% KI-Hilfsmittelverzeichnis (LF 1.6, 2.9) or KI-Verzeichnis (ITM 6.2.4):
% every AI tool used for text, figures or tables; not spell checkers.
% \aitool{ChatGPT, Version 3.5} adds an entry (wording of the entry as the
% guide shows it). The local citation in the text: \aicite{...} (adopted
% unchanged) and \aicitecf{...} (revised, "Vgl."), defined in fom-cite-*.def.
\newcommand*\fom@aitools{}
\newcommand\aitool[1]{\g@addto@macro\fom@aitools{\fom@aitoolentry{#1}}}
\newcommand\fom@aitoolentry[1]{\noindent\hangindent=1cm #1\par}
% \fom@backbreak: before a list that follows another list after the text
% (ADR-16). newpage: a new page. continuous: the list runs on; its heading
% keeps the chapter's 12 bp before it (dropped at the top of a page) and goes
% to the next page unless the heading, the gap below it and about three
% lines of the first entry fit, so that it never stands alone at the foot.
\newcommand\fom@backbreak{%
  \iffom@backcontinuous\par\needspace{5\baselineskip}\else\clearpage\fi}
\newcommand\fom@printaitools{%
  \ifx\fom@aitools\@empty\else
    \fom@backbreak
    \iffom@itm\fom@backchap{\fom@s{aitoolsitm}}\else\fom@backchap{\fom@s{aitools}}\fi
    \fom@singleafterheading
    {\fom@textsingle\setlength{\parskip}{6bp}\fom@aitools}%
  \fi}

% ------------------------------------------------------------ back matter --
% \makebackmatter: order of the parts after the text.
% guide=general (LF 1.1): appendix, bibliography, AI tools list.
% guide=itm (ITM 2.1): bibliography, AI tools list, appendix.
% The glossary, if any, comes last (ITM 2.1: "gegebenenfalls Glossar" after
% the appendix; LF has no glossary).
% Page numbers continue Arabic (Word, Muster Seminararbeit). The number of
% the last page of the text goes to the .aux file for the scope check.
\newcommand*\fom@textpages[1]{}
\newcommand\makebackmatter{%
  \par
  \directlua{fom.counting = false}%
  \immediate\write\@auxout{\string\fom@textpages{\the\value{page}}}%
  \iffom@itm\else\fom@printappendix\fi
  \clearpage
  \fom@printbibliography
  \fom@printaitools
  \iffom@itm\fom@printappendix\fi
  \fom@printglossary
}

% ---------------------------------------------- declaration of authorship --
% Eigenständigkeitserklärung (LF 2.10 with LF Anhang 8; ITM 7.2), wording of
% both guides. German in an English paper as well: LF 2.10 offers the template
% "auf Deutsch" only, ITM 7.2 leaves the binding wording to the examination
% board, and FOM publishes no English one (T-11, ADR-14). It is confirmed at the
% registration in the Online-Campus and need not be attached (LF 2.10); if it
% is attached: last sheet, no page
% number, not in the contents (ITM 7.2). In an exposé it is the last numbered
% chapter, with page number and in the contents (outline of the module, ADR-11).
\newcommand\makedeclaration{%
  \clearpage
  \iffom@expose\else\thispagestyle{empty}\fi
  \begingroup
  \fom@nocounthere
  \iffom@expose\chapter{Eigenständigkeitserklärung}\else\addchap*{Eigenständigkeitserklärung}\fi
  \iffom@group
    \fom@groupdeclaration
  \else
  Hiermit versichere ich, dass ich die angemeldete Prüfungsleistung in allen
  Teilen eigenständig ohne Hilfe von Dritten anfertigen und keine anderen als
  die in der Prüfungsleistung angegebenen Quellen und zugelassenen Hilfsmittel
  verwenden werde. Sämtliche wörtlichen und sinngemäßen Übernahmen inklusive
  KI-generierter Inhalte werde ich kenntlich machen.\par
  Diese Prüfungsleistung hat zum Zeitpunkt der Abgabe weder in gleicher noch in
  ähnlicher Form, auch nicht auszugsweise, bereits einer Prüfungsbehörde zur
  Prüfung vorgelegen; hiervon ausgenommen sind Prüfungsleistungen, für die in
  der Modulbeschreibung ausdrücklich andere Regelungen festgelegt sind.\par
  Mir ist bekannt, dass die Zuwiderhandlung gegen den Inhalt dieser Erklärung
  einen Täuschungsversuch darstellt, der das Nichtbestehen der Prüfung zur Folge
  hat und daneben strafrechtlich gem. § 156 StGB verfolgt werden kann. Darüber
  hinaus ist mir bekannt, dass ich bei schwerwiegender Täuschung exmatrikuliert
  und mit einer Geldbuße bis zu 50.000 EUR nach der für mich gültigen
  Rahmenprüfungsordnung belegt werden kann.\par
  Ich erkläre mich damit einverstanden, dass diese Prüfungsleistung zwecks
  Plagiatsprüfung auf die Server externer Anbieter hochgeladen werden darf. Die
  Plagiatsprüfung stellt keine Zurverfügungstellung für die Öffentlichkeit
  dar.\par
  \vspace{2\baselineskip}%
  {\fom@textsingle\noindent
    \makebox[7.5cm][l]{\fom@placedate}%
    \ifx\fom@signature\@empty\else
      \includegraphics[height=1.4cm, width=5cm, keepaspectratio]{\fom@signature}%
    \fi\par
    \noindent\makebox[7.5cm][l]{Ort, Datum}Unterschrift\par}%
  \fi
  \endgroup
}
% The declaration of a group (ADR-18): neither guide gives a wording for
% several authors (LF 2.10, Anhang 8; ITM 7.2: the examination board may set
% it). The wording of the guides in the first person plural, then one
% signature line per person with the name below it.
\newcommand\fom@groupdeclaration{%
  Hiermit versichern wir, dass wir die angemeldete Prüfungsleistung in allen
  Teilen eigenständig ohne Hilfe von Dritten anfertigen und keine anderen als
  die in der Prüfungsleistung angegebenen Quellen und zugelassenen Hilfsmittel
  verwenden werden. Sämtliche wörtlichen und sinngemäßen Übernahmen inklusive
  KI-generierter Inhalte werden wir kenntlich machen.\par
  Diese Prüfungsleistung hat zum Zeitpunkt der Abgabe weder in gleicher noch in
  ähnlicher Form, auch nicht auszugsweise, bereits einer Prüfungsbehörde zur
  Prüfung vorgelegen; hiervon ausgenommen sind Prüfungsleistungen, für die in
  der Modulbeschreibung ausdrücklich andere Regelungen festgelegt sind.\par
  Uns ist bekannt, dass die Zuwiderhandlung gegen den Inhalt dieser Erklärung
  einen Täuschungsversuch darstellt, der das Nichtbestehen der Prüfung zur Folge
  hat und daneben strafrechtlich gem. § 156 StGB verfolgt werden kann. Darüber
  hinaus ist uns bekannt, dass wir bei schwerwiegender Täuschung exmatrikuliert
  und mit einer Geldbuße bis zu 50.000 EUR nach der für uns gültigen
  Rahmenprüfungsordnung belegt werden können.\par
  Wir erklären uns damit einverstanden, dass diese Prüfungsleistung zwecks
  Plagiatsprüfung auf die Server externer Anbieter hochgeladen werden darf. Die
  Plagiatsprüfung stellt keine Zurverfügungstellung für die Öffentlichkeit
  dar.\par
  \fom@groupsignatures{Ort, Datum}{Unterschrift}{Name}}

% ------------------------------------------------------------ word count --
% Words of the text (LF 1.2 (10a): seminar papers e.g. 4,000 words; the scope
% refers to the text without figures, tables, formulas, appendix and lists).
% Counted while typesetting, like Word counts the finished text: every
% paragraph of the main text from the first chapter to \makebackmatter;
% not counted: headings, captions, figures, tables, sources below them,
% footnotes and the page header. Result in the .aux file (\fom@wordcount)
% and the log, read by scripts/check-thesis.sh.
\newattribute\fom@nocount
\newcommand*\fom@nocounthere{\setattribute\fom@nocount{1}}
\newcommand*\fom@wordcount[1]{\gdef\fom@wordsonly{#1}}
\newcommand*\fom@wordsonly{0}
\directlua{
  fom = fom or {}
  fom.counting = false
  fom.words = 0
  local attr = luatexbase.attributes['fom@nocount']
  local GLYPH = node.id('glyph')
  local GLUE = node.id('glue')
  luatexbase.add_to_callback('pre_linebreak_filter', function(head)
    if not fom.counting then return true end
    local inword = false
    for n in node.traverse(head) do
      if n.id == GLYPH then
        if not inword and node.has_attribute(n, attr) == nil then
          fom.words = fom.words + 1
          inword = true
        end
      elseif n.id == GLUE then
        inword = false
      end
    end
    return true
  end, 'fom.wordcount')
}
\AtEndDocument{%
  \immediate\write\@auxout{\string\fom@wordcount{\directlua{tex.sprint(fom.words)}}}%
  \immediate\write\@auxout{%
    \string\gdef\string\fom@totalfigures{\the\value{figure}}^^J%
    \string\gdef\string\fom@totaltables{\the\value{table}}}%
  \typeout{fom-latex: \directlua{tex.sprint(fom.words)} words of text}}
\AddToHook{env/table/begin}{\fom@nocounthere}
\AddToHook{env/figure/begin}{\fom@nocounthere}
\AddToHook{env/longtable/begin}{\fom@nocounthere}

\endinput
