# latexmk settings: LuaLaTeX and biber. `latexmk` builds the examples
# thesis.tex, seminar.tex, expose.tex and group.tex; `latexmk thesis.tex` only
# the thesis.
# pdf_mode 4 = lualatex; $pdflatex is set too, so that editors which call
# latexmk -pdf still use LuaLaTeX.
$pdf_mode = 4;
# Only the files that exist: whoever deletes the unused examples still gets a plain `latexmk` without an error.
@default_files = grep { -e } ('thesis.tex', 'seminar.tex', 'expose.tex', 'group.tex');
$lualatex = 'lualatex -interaction=nonstopmode -file-line-error %O %S';
$pdflatex = 'lualatex -interaction=nonstopmode -file-line-error %O %S';
$bibtex_use = 2;
# Up to 8 LuaLaTeX runs (latexmk's default is 5): a long paper already needs 5
# when the contents, the lists and the pages of the abbreviations settle one
# after the other; one more page moved by them would end the build with
# "Maximum runs of lualatex reached" (T-33). A build that does not settle in
# 8 runs still stops.
$max_repeat = 8;
# In a clone of the repository the build goes to build/ (kept out of git);
# on Overleaf and in an unpacked ZIP next to the .tex files.
$out_dir = 'build' if -e '.git';
