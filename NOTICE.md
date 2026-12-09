# Notices

## Third-party code

`fom-cite-common.def` and `fom-cite-chicago.def` adapt the biblatex settings of
[andygrunwald/FOM-LaTeX-Template](https://github.com/andygrunwald/FOM-LaTeX-Template)
(`skripte/modsBiblatex2018.tex`), published under the MIT License; several English strings of
`fom-strings.def` follow its English variant (`skripte/textcommands.tex`, `kapitel/titelseite.tex`):

> MIT License
>
> Copyright (c) 2020 Andreas Grunwald & contributers
>
> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and
> associated documentation files (the "Software"), to deal in the Software without restriction,
> including without limitation the rights to use, copy, modify, merge, publish, distribute,
> sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is
> furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all copies or
> substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT
> NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
> NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
> DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT
> OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

The citation style was also compared with the CSL style
[FinnRiedel/fom-chigaco-citation](https://github.com/FinnRiedel/fom-chigaco-citation); no code was
taken from it.

## Trademark

The FOM logo (`assets/fom-logo.pdf`, also part of `docs/logo.png`) is a trademark of FOM
Hochschule für Oekonomie & Management. It is **not** covered by the MIT License of this repository.
It marks which university the template is for; the template itself is **not an official template
of FOM Hochschule** and is not endorsed by it. `\logo{}` removes the logo from the title page.
The example PDFs of the releases show the mark "LaTeX-Vorlage inoffiziell" below the logo (class
option `unofficial`, set only by the release build); a paper written with the template shows the
logo alone, as the title page models of the guides do.

## Fonts

The template uses Times New Roman if it is installed, otherwise Tinos (Apache License 2.0) and TeX
Gyre Termes Math (GUST Font License), both part of TeX Live. With the option `font` (ADR-17): Arial
if installed, otherwise Arimo (Apache License 2.0); Calibri if installed, otherwise Carlito (SIL Open
Font License 1.1); Source Sans 3 (SIL Open Font License 1.1); formulas with these in Fira Math (SIL
Open Font License 1.1); all four part of TeX Live. The fonts are not part of this repository.
