# latexmk settings: LuaLaTeX and biber. `latexmk` builds the examples
# thesis.tex, seminar.tex and expose.tex; `latexmk thesis.tex` only the thesis.
# pdf_mode 4 = lualatex; $pdflatex is set too, so that editors which call
# latexmk -pdf still use LuaLaTeX.
$pdf_mode = 4;
@default_files = ('thesis.tex', 'seminar.tex', 'expose.tex');
$lualatex = 'lualatex -interaction=nonstopmode -file-line-error %O %S';
$pdflatex = 'lualatex -interaction=nonstopmode -file-line-error %O %S';
$bibtex_use = 2;
# In a clone of the repository the build goes to build/ (kept out of git);
# on Overleaf and in an unpacked ZIP next to the .tex files.
$out_dir = 'build' if -e '.git';
