#!/usr/bin/env bash
# Checks the measurable rules of the FOM guide (LF = Leitfaden zur formalen
# Gestaltung von Seminar- und Abschlussarbeiten, January 2024; ITM = guide of
# the faculties IT Management and Engineering, version 1.4) against the last
# build. Run `latexmk` first.
# Usage: scripts/check-thesis.sh [thesis.tex|seminar.tex|expose.tex]   (default thesis.tex)
# Exit code 0 = all checks passed, 1 = at least one check failed.
# Portable: bash 3.2 (macOS) and POSIX grep, sed and awk; no grep -P, no mapfile,
# no GNU-only sed alternation (T-9).
# German quotation marks („…“) in the messages are intended text, not shell quotes.
# shellcheck disable=SC1111
set -euo pipefail

cd "$(dirname "$0")/.."
MAIN=${1:-thesis.tex}
NAME=$(basename "$MAIN" .tex)
[[ -f "$MAIN" ]] || { echo "❌ $MAIN not found"; exit 1; }
# Output directory: build/ in a clone of the repository, otherwise next to the .tex file.
BUILD=.
[[ -f "build/$NAME.aux" ]] && BUILD=build

fail=0
# Every message comes in German and English: ok "<German>" "<English>". The
# language is that of the paper (class option language, T-12); before the
# options are read, the messages are English.
lang=english
msg()  { if [[ $lang == english ]]; then printf '%s' "$2"; else printf '%s' "$1"; fi; }
ok()   { printf '✅ %s\n' "$(msg "$@")"; }
bad()  { printf '❌ %s\n' "$(msg "$@")"; fail=1; }
warn() { printf '⚠️  %s\n' "$(msg "$@")"; }
info() { printf 'ℹ️  %s\n' "$(msg "$@")"; }

for f in "$BUILD/$NAME.log" "$BUILD/$NAME.aux"; do
  [[ -f "$f" ]] || { echo "❌ $f missing, run latexmk first"; exit 1; }
done

# Class options and source files (the main file and every file it \input's).
opts=$(sed -n 's/^[[:space:]]*\\documentclass\[\([^]]*\).*/\1/p' "$MAIN")
opt() { sed -nE "s/^(.*,)?[[:space:]]*$1[[:space:]]*=[[:space:]]*([a-z-]+).*/\2/p" <<<"$opts"; }
type=$(opt type); type=${type:-bachelor}
style=$(opt citestyle); style=${style:-chicago}
guide=$(opt guide); guide=${guide:-general}
online=$(opt onlinestyle); online=${online:-full}
lang=$(opt language); lang=${lang:-german}
# Arrays filled line by line (mapfile needs bash 4; macOS ships bash 3.2).
inputs=()
while IFS= read -r f; do inputs+=("$f"); done < <(grep -v '^[[:space:]]*%' "$MAIN" \
  | grep -oE '\\(input|include)\{[^}]+' | sed -E 's/^\\(input|include)\{//; s/\.tex$//' \
  | while read -r f; do [[ -f "$f.tex" ]] && echo "$f.tex"; done)
# Text files: those inside \mainmatter ... \makebackmatter (chapters).
text=()
while IFS= read -r f; do text+=("$f"); done < <(awk '/^[[:space:]]*\\mainmatter/{on=1} /^[[:space:]]*\\makebackmatter/{on=0}
  on && !/^[[:space:]]*%/ { while (match($0, /\\(input|include)\{[^}]+\}/)) {
    f = substr($0, RSTART, RLENGTH); sub(/^\\(input|include)\{/, "", f); sub(/\}$/, "", f)
    sub(/\.tex$/, "", f); print f ".tex"; $0 = substr($0, RSTART + RLENGTH) } }' "$MAIN" \
  | while read -r f; do [[ -f "$f" ]] && echo "$f"; done)
src=$(cat "$MAIN" ${inputs[@]+"${inputs[@]}"} | sed -E 's/(^|[^\\])%.*$/\1/')
info "$MAIN: type=$type, citestyle=$style, guide=$guide, ${#text[@]} Textdatei(en)" \
    "$MAIN: type=$type, citestyle=$style, guide=$guide, ${#text[@]} text file(s)"
# No text file: the checks read an empty file, not standard input.
(( ${#text[@]} > 0 )) || text=(/dev/null)

# 1. Scope (LF 1.2 (10)): seminar papers as the module says (e.g. 4,000 words),
#    bachelor 40-60 pages, master 60-80 pages, without figures, tables,
#    formulas, appendix and lists. \wordtarget[tolerance=t, margin=m]{n}, for
#    any type, is a frame n ± t % (ADR-19): ✅ inside, ⚠️ less than m % of n
#    from an edge, ❌ below or above. Neither guide names a tolerance (LF
#    p. 5: agree on the scope with the supervisor; ITM 7.1: the examiner's
#    rules come first): default 0; exposé ±15 % (module "Exposé", ADR-11);
#    margin 2 %.
words=$(sed -n 's/.*\\fom@wordcount{\([0-9][0-9]*\)}.*/\1/p' "$BUILD/$NAME.aux" | tail -n1)
pages=$(sed -n 's/.*\\fom@textpages{\([0-9][0-9]*\)}.*/\1/p' "$BUILD/$NAME.aux" | tail -n1)
tline=$(sed -nE '/\\wordtarget(\[[^]]*\])?\{[0-9]+\}/p' <<<"$src" | tail -n1)
target="" wopts=""
if [[ -n "$tline" ]]; then
  target=$(sed -E 's/.*\\wordtarget(\[[^]]*\])?\{([0-9]+)\}.*/\2/' <<<"$tline")
  wopts=$(sed -nE 's/.*\\wordtarget\[([^]]*)\]\{.*/\1/p' <<<"$tline")
fi
wopt() { sed -nE "s/^(.*,)?[[:space:]]*$1[[:space:]]*=[[:space:]]*([0-9]+).*/\2/p" <<<"$wopts"; }
tol=$(wopt tolerance); margin=$(wopt margin)
if [[ -z "$tol" ]]; then tol=0; [[ $type == expose ]] && tol=15; fi
margin=${margin:-2}
if [[ $type == bachelor || $type == master ]]; then
  min=40 max=60
  [[ $type == master ]] && min=60 max=80
  if [[ -z "$pages" ]]; then
    bad "Umfang: keine Seitenzahl des Textteils in $BUILD/$NAME.aux (\\makebackmatter fehlt?)" \
        "Scope: no page count of the text in $BUILD/$NAME.aux (\\makebackmatter missing?)"
  elif (( pages >= min && pages <= max )); then
    ok "Umfang: $pages Seiten Textteil ($min–$max, LF 1.2 (10b))" \
        "Scope: $pages pages of text ($min–$max, LF 1.2 (10b))"
  else
    bad "Umfang: $pages Seiten Textteil, vorgesehen $min–$max (LF 1.2 (10b); Abbildungen und Tabellen zählen hier mit, mit der Betreuung klären)" \
        "Scope: $pages pages of text, expected $min–$max (LF 1.2 (10b); figures and tables count here, agree with the supervisor)"
  fi
  [[ -n "$words" && -z "$target" ]] && info "Wörter im Textteil: $words" "Words in the text: $words"
fi
if [[ -n "$target" && -z "$words" ]]; then
  bad "Umfang: keine Wortzahl in $BUILD/$NAME.aux (Klasse zu alt?)" \
      "Scope: no word count in $BUILD/$NAME.aux (class too old?)"
elif [[ -n "$target" ]]; then
  lo=$((target * (100 - tol) / 100)) hi=$((target * (100 + tol) / 100)) near=$((target * margin / 100))
  frame="$target (±$tol %: $lo–$hi)"
  if (( words < lo )); then
    bad "Umfang: $words Wörter Text, Vorgabe $frame: $((lo - words)) unter der Spanne (LF 1.2 (10a)); Abweichung mit der Betreuung klären" \
        "Scope: $words words of text, target $frame: $((lo - words)) below the range (LF 1.2 (10a)); agree on a deviation with the supervisor"
  elif (( words > hi )); then
    bad "Umfang: $words Wörter Text, Vorgabe $frame: $((words - hi)) über der Spanne (LF 1.2 (10a)); Abweichung mit der Betreuung klären" \
        "Scope: $words words of text, target $frame: $((words - hi)) above the range (LF 1.2 (10a)); agree on a deviation with the supervisor"
  elif (( words - lo < near )); then
    warn "Umfang: $words Wörter Text, Vorgabe $frame: nah am unteren Rand, Abstand $((words - lo)) (Warnbereich $margin %)" \
        "Scope: $words words of text, target $frame: close to the lower edge, distance $((words - lo)) (warning zone $margin %)"
  elif (( hi - words < near )); then
    warn "Umfang: $words Wörter Text, Vorgabe $frame: nah am oberen Rand, Abstand $((hi - words)) (Warnbereich $margin %)" \
        "Scope: $words words of text, target $frame: close to the upper edge, distance $((hi - words)) (warning zone $margin %)"
  else
    gap=$((words - lo)); (( hi - words < gap )) && gap=$((hi - words))
    ok "Umfang: $words Wörter Text, Vorgabe $frame: im Rahmen, Abstand zum nächsten Rand $gap (LF 1.2 (10a))" \
        "Scope: $words words of text, target $frame: within the range, distance to the nearest edge $gap (LF 1.2 (10a))"
  fi
  [[ -z "$(wopt tolerance)" && $tol == 0 ]] && \
    info "Die Leitfäden nennen keinen Puffer (Vorgabe 0 %); den der Modulbeschreibung mit \\wordtarget[tolerance=…]{$target} eintragen" \
        "The guides name no tolerance (default 0 %); enter the one of the module description with \\wordtarget[tolerance=…]{$target}"
elif [[ $type == seminar || $type == expose ]]; then
  if [[ -z "$words" ]]; then
    bad "Umfang: keine Wortzahl in $BUILD/$NAME.aux (Klasse zu alt?)" \
        "Scope: no word count in $BUILD/$NAME.aux (class too old?)"
  else
    info "Umfang: $words Wörter Text; Vorgabe der Modulbeschreibung mit \\wordtarget{…} eintragen (LF 1.2 (10a))" \
        "Scope: $words words of text; enter the target of the module description with \\wordtarget{…} (LF 1.2 (10a))"
  fi
fi

# 2. No glyphs missing from the font (would print as empty boxes)
missing=$(grep -c 'Missing character' "$BUILD/$NAME.log" || true)
if (( missing == 0 )); then
  ok "Schrift: alle Zeichen vorhanden" "Font: all characters present"
else
  bad "Schrift: $missing fehlende Zeichen, siehe 'Missing character' in $BUILD/$NAME.log" \
      "Font: $missing missing characters, see 'Missing character' in $BUILD/$NAME.log"
fi

# 3. Undefined references or citations
if grep -qE 'There were undefined (references|citations)|Citation .* undefined' "$BUILD/$NAME.log"; then
  bad "Undefinierte Verweise oder Zitate im Log" "Undefined references or citations in the log"
else
  ok "Alle Verweise und Zitate aufgelöst" "All references and citations resolved"
fi

# 4. Keyword of every source (LF 2.6, footnote 54: one keyword of one or two
#    words per source; Chicago style only, chicago-short, Harvard and IEEE do
#    without).
#    Court decisions are cited by court, date and file number (LF 2.7), Internet
#    sources with onlinestyle=url by their URL (LF 2.6 variant).
if [[ $style == chicago && -f "$BUILD/$NAME.bbl" ]]; then
  report=$(awk -v online="$online" '
    /^[[:space:]]*\\entry\{/ { key = $0; sub(/^[[:space:]]*\\entry\{/, "", key); type = key
      sub(/\}.*/, "", key); sub(/^[^}]*\}\{/, "", type); sub(/\}.*/, "", type); kw = "" }
    /\\field\{shorttitle\}/ { kw = $0; sub(/.*\\field\{shorttitle\}\{/, "", kw); sub(/\}[[:space:]]*$/, "", kw) }
    /^[[:space:]]*\\endentry/ {
      if (type == "jurisdiction") next
      if (type == "online" && online == "url") next
      if (kw == "") print "missing " key
      else if (split(kw, w, /[[:space:]]+/) > 2) print "long " key " (" kw ")"
    }' "$BUILD/$NAME.bbl")
  without=$(grep '^missing ' <<<"$report" | cut -d' ' -f2 | paste -sd' ' - || true)
  long=$(grep '^long ' <<<"$report" | cut -d' ' -f2- | paste -sd';' - || true)
  if [[ -z "$without" ]]; then
    ok "Jede Quelle hat ein Stichwort (Feld shorttitle, Zotero „Kurztitel“)" \
        "Every source has a keyword (field shorttitle, Zotero \"Short Title\")"
  else
    bad "Quellen ohne Stichwort (shorttitle, LF 2.6), die Vorlage setzt den vollen Titel ein: $without" \
        "Sources without keyword (shorttitle, LF 2.6), the template uses the full title: $without"
  fi
  [[ -n "$long" ]] && info "Stichwort länger als zwei Wörter (LF 2.6, Fußnote 54): $long" \
      "Keyword longer than two words (LF 2.6, footnote 54): $long"
fi

# 5. A heading is followed by text before the next lower heading (LF 2.2:
#    "zwischen 3. und 3.1 eine kurze Einführung"), and a figure or table never
#    starts a section (LF 2.3: "niemals zu Beginn eines Abschnitts").
structure=$(awk '
  FNR == 1 { last = -1; head = 0 }
  /^[[:space:]]*%/ || /^[[:space:]]*$/ { next }
  { line = $0; sub(/(^|[^\\])%.*/, "", line) }
  match(line, /^[[:space:]]*\\(chapter|section|subsection|subsubsection)\*?[\[{]/) {
    cmd = substr(line, RSTART, RLENGTH); gsub(/[^a-z]/, "", cmd)
    lvl = (cmd == "chapter") ? 0 : (cmd == "section") ? 1 : (cmd == "subsection") ? 2 : 3
    if (last >= 0 && lvl > last) print "heading " FILENAME ":" FNR
    last = lvl; head = 1; next
  }
  line ~ /^[[:space:]]*\\label\{[^}]*\}[[:space:]]*$/ { next }
  line ~ /^[[:space:]]*\\begin\{(figure|table|landscapefigure|landscapetable|longtable|formula)\}/ { if (head) print "float " FILENAME ":" FNR }
  { last = -1; head = 0 }
' "${text[@]}")
headings_bad=$(grep '^heading ' <<<"$structure" | cut -d' ' -f2 | paste -sd' ' - || true)
floats_bad=$(grep '^float ' <<<"$structure" | cut -d' ' -f2 | paste -sd' ' - || true)
if [[ -z "$headings_bad" ]]; then
  ok "Nach jeder Überschrift folgt Text vor der nächsten Unterüberschrift" \
      "Every heading is followed by text before the next subheading"
else
  bad "Überschrift direkt gefolgt von einer Unterüberschrift (einleitenden Absatz schreiben, LF 2.2): $headings_bad" \
      "Heading directly followed by a subheading (write an introductory paragraph, LF 2.2): $headings_bad"
fi
if [[ -z "$floats_bad" ]]; then
  ok "Keine Abbildung oder Tabelle am Beginn eines Abschnitts" "No figure or table at the start of a section"
else
  bad "Abbildung oder Tabelle direkt nach einer Überschrift (LF 2.3): $floats_bad" \
      "Figure or table directly after a heading (LF 2.3): $floats_bad"
fi

# 6. Every level of the outline that is divided has at least two points
#    (LF 2.2: "Wird also ein Kapitel 3.2.1 eingeführt, muss es auch ein
#    Kapitel 3.2.2 geben").
single=$(cat "${text[@]}" | sed -E 's/(^|[^\\])%.*$/\1/' | awk '
  function close_level(l,   k) { for (k = l; k <= 3; k++) { if (n[k] == 1) print name[k]; n[k] = 0 } }
  match($0, /^[[:space:]]*\\(chapter|section|subsection|subsubsection)\{[^}]*\}/) {
    cmd = substr($0, RSTART, RLENGTH); t = cmd
    sub(/^[[:space:]]*\\[a-z]+\{/, "", t); sub(/\}$/, "", t)
    sub(/^[[:space:]]*\\/, "", cmd); sub(/\{.*/, "", cmd)
    lvl = (cmd == "chapter") ? 0 : (cmd == "section") ? 1 : (cmd == "subsection") ? 2 : 3
    close_level(lvl + 1)
    n[lvl]++; if (n[lvl] == 1) name[lvl] = t
  }
  END { close_level(1) }' | paste -sd';' - || true)
if [[ -z "$single" ]]; then
  ok "Jede unterteilte Gliederungsebene hat mindestens zwei Punkte" \
      "Every divided level of the outline has at least two points"
else
  bad "Einzelner Unterpunkt ohne zweiten auf derselben Ebene (LF 2.2): $single" \
      "Single subpoint without a second one on the same level (LF 2.2): $single"
fi

# 7. A source line below every figure, table and captioned formula (LF 2.3:
#    "Quelle: …", also "Quelle: Eigene Darstellung"; LF 2.5: formulas "wie bei
#    den Abbildungen und Tabellen … mit einer Quelle zu belegen").
floats_nosource=$(cat "${text[@]}" | sed -E 's/(^|[^\\])%.*$/\1/' | awk -v nolabel="$(msg "(ohne Label)" "(no label)")" '
  /\\begin\{(figure|table|landscapefigure|landscapetable|formula)\}/ { inside = 1; src = 0; label = nolabel }
  inside && /\\label\{/ && label == nolabel { l = $0; sub(/.*\\label\{/, "", l); sub(/\}.*/, "", l); label = l }
  inside && /\\(source|sourcecite)[\[{]/ { src = 1 }
  /\\end\{(figure|table|landscapefigure|landscapetable|formula)\}/ { if (inside && !src) print label; inside = 0 }' | paste -sd' ' - || true)
if [[ -z "$floats_nosource" ]]; then
  ok "Jede Abbildung, Tabelle und Formel hat eine Quellenzeile" \
      "Every figure, table and formula has a source line"
else
  bad "Ohne Quellenzeile \\source{…} bzw. \\sourcecite{…} (LF 2.3, 2.5): $floats_nosource" \
      "Without source line \\source{…} or \\sourcecite{…} (LF 2.3, 2.5): $floats_nosource"
fi

# 7a. Every displayed formula has a caption and a source (LF 2.5: formulas are
#     numbered and sourced "wie bei den Abbildungen und Tabellen"; LF 1.2 (8)
#     caption "Formel 1: …"; T-15): a display outside \begin{formula}, i.e.
#     equation, align, gather, multline, flalign, alignat, eqnarray,
#     displaymath (also starred), \[ or $$, is reported. \\[2pt] is a line
#     break, not a display. guide=itm: information only, ITM 5.8 shows numbered
#     equations without caption ("Gleichung 1") and lets intermediate steps go
#     without a number.
formulas_bare=$(awk '
  FNR == 1 { depth = 0; dollars = 0 }
  { line = $0; sub(/(^|[^\\])%.*/, "", line) }
  { while (match(line, /\\begin\{formula\}|\\end\{formula\}|\\begin\{(equation|align|alignat|gather|multline|flalign|eqnarray|displaymath)\*?\}|\\\[|\$\$/)) {
      tok = substr(line, RSTART, RLENGTH)
      esc = RSTART > 1 && substr(line, RSTART - 1, 1) == "\\"
      line = substr(line, RSTART + RLENGTH)
      if (tok == "\\begin{formula}") depth++
      else if (tok == "\\end{formula}") { if (depth > 0) depth-- }
      else if (tok == "$$") { if (dollars++ % 2 == 0 && depth == 0) print FILENAME ":" FNR }
      else if (!esc && depth == 0) print FILENAME ":" FNR
    } }
' "${text[@]}" | paste -sd' ' - || true)
if [[ -z "$formulas_bare" ]]; then
  ok "Jede abgesetzte Formel steht im Formelblock mit Beschriftung (formula)" \
      "Every displayed formula is in a formula block with a caption (formula)"
elif [[ $guide == itm ]]; then
  info "Abgesetzte Formel ohne Beschriftung und Quelle (ITM 5.8 erlaubt sie, LF 2.5 nicht; mit der Betreuung klären): $formulas_bare" \
      "Displayed formula without caption and source (ITM 5.8 allows it, LF 2.5 does not; agree with the supervisor): $formulas_bare"
else
  bad "Abgesetzte Formel ohne Beschriftung und Quelle, \\begin{formula}{Titel} … \\source{…} \\end{formula} verwenden (LF 2.5): $formulas_bare" \
      "Displayed formula without caption and source, use \\begin{formula}{Title} … \\source{…} \\end{formula} (LF 2.5): $formulas_bare"
fi

# 8. AI tools: used in the text means listed (LF 1.6, 2.9; ITM 6.2.4)
ai_used=$(grep -cE '\\aicite(cf)?\{' <<<"$src" || true)
ai_listed=$(grep -cE '^[[:space:]]*\\aitool\{' <<<"$src" || true)
if (( ai_used > 0 && ai_listed == 0 )); then
  bad "KI im Text belegt (\\aicite), aber kein Eintrag \\aitool{…} für das KI-Hilfsmittelverzeichnis (LF 2.9)" \
      "AI cited in the text (\\aicite), but no entry \\aitool{…} for the list of AI tools (LF 2.9)"
else
  ok "KI-Hilfsmittel: $ai_used Beleg(e) im Text, $ai_listed Eintrag/Einträge im Verzeichnis" \
      "AI tools: $ai_used citation(s) in the text, $ai_listed entry/entries in the list"
fi

# 9. Page numbers in citations (LF 3.2; ITM 6.2: page numbers are required in
#    every style): citations without a page, information only (Internet
#    sources have none). Counted: every class command (\citecf, \citeq,
#    \citesee, \citelaw; \citecfs with one [page]{key} pair per source, each pair
#    once) and the biblatex commands a paper may call itself (\footcite,
#    \parencite, \autocite, \textcite, \cite: a page is the postnote, the last
#    bracket; \sourcecite: the second bracket). A macro of the paper that
#    wraps these commands is counted where it calls them, not where it is used.
text_flat=$(cat "${text[@]}" | sed -E 's/(^|[^\\])%.*$/\1/' | tr '\n' ' ')
cites_class=$(grep -oE '\\(cite(cf|q|see)s?|citelaw)((\[[^]]*\])*\{[^}]*\})+' <<<"$text_flat" \
  | grep -oE '(\[[^]]*\])*\{[^}]*\}' || true)
cites_bl=$(grep -oE '\\(foot|paren|auto|text)?cite(\[[^]]*\]){0,2}\{[^}]*\}' <<<"$text_flat" \
  | sed -E 's/^\\[a-z]*//; s/^\[[^]]*\]\[\]\{/{/' || true)
cites_src=$(grep -oE '\\sourcecite(\[[^]]*\]){0,2}\{[^}]*\}' <<<"$text_flat" \
  | sed -E 's/^\\sourcecite//; s/^\[[^]]*\]\{/{/' || true)
cites=$(printf '%s\n%s\n%s\n' "$cites_class" "$cites_bl" "$cites_src" | grep . || true)
cites_total=$(grep -c . <<<"$cites" || true)
cites_page=$(grep -c '^\[' <<<"$cites" || true)
info "Zitate mit Seitenangabe: $cites_page von $cites_total (ohne Seite nur bei Internetquellen, LF 3.2)" \
    "Citations with a page: $cites_page of $cites_total (without a page only for Internet sources, LF 3.2)"

# 10. Style (LF 1.5): first person and "man" phrases (in English papers "I think",
#     "one should" …), information only
style_hits=$(cat "${text[@]}" | sed -E 's/(^|[^\\])%.*$/\1/' \
  | grep -oiwE "$(msg 'ich finde|meiner Meinung nach|man sagt|man sollte' 'I think|in my opinion|I believe|one should')" \
  | sort | uniq -c \
  | awk '{c=$1; $1=""; printf "%s%s (%d×)", (n++ ? ", " : ""), substr($0,2), c}' || true)
[[ -n "$style_hits" ]] && info "Formulierungen, die der Leitfaden meidet (LF 1.5): $style_hits" \
    "Phrases the guide avoids (LF 1.5): $style_hits"

if [[ $guide == itm ]]; then
  info "guide=itm: Abbildungsbeschriftung unter die Abbildung schreiben (\\caption nach dem Inhalt, ITM 5.7)" \
      "guide=itm: write the figure caption below the figure (\\caption after the content, ITM 5.7)"
fi

exit $fail
