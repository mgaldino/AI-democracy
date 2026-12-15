#!/bin/sh
# Executar a partir da raiz do projeto, com Pandoc, XeLaTeX e Poppler.
set -eu
export LC_ALL=en_US.UTF-8
mkdir -p output/pdf tmp/pdfs/rendas
dir=tmp/pdfs/rendas
cat > "$dir/estilo.tex" <<'TEX'
\definecolor{petroleo}{HTML}{12535D}
\definecolor{ardosia}{HTML}{233853}
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\sffamily\footnotesize\color{petroleo} ECONOMIA POLÍTICA DA IA}
\fancyhead[R]{\sffamily\footnotesize\color{ardosia} Renda nacional e liderança}
\fancyfoot[L]{\sffamily\footnotesize\color{ardosia} Nota de trabalho \quad 15 de dezembro de 2026}
\fancyfoot[R]{\sffamily\small\color{petroleo}\thepage}
\setlength{\headheight}{15pt}
\makeatletter
\renewcommand\section{\@startsection{section}{1}{0pt}{-2ex}{0.9ex}{\color{ardosia}\sffamily\bfseries\LARGE}}
\renewcommand\subsection{\@startsection{subsection}{2}{0pt}{-1.65ex}{0.8ex}{\color{petroleo}\sffamily\bfseries\large}}
\makeatother
\setlength{\parskip}{4pt plus 1pt minus 1pt}
\setlength{\emergencystretch}{2.5em}
\widowpenalty=10000
\clubpenalty=10000
\raggedbottom
TEX
awk '/^## [23456]\./ {print "\\newpage\n"} {print}' model/ia_china_rendas.md > "$dir/paginado.md"
pandoc "$dir/paginado.md" -s -H "$dir/estilo.tex" -V papersize=a4 -V geometry:margin=21mm -V fontsize=11pt -V colorlinks=true -V 'lang=pt-BR' -o "$dir/nota.tex"
# As sete frações arredondadas pelo Pandoc somam 1,0003 na tabela 3.
sed 's/real{0\.1429}/real{0.14285}/g' "$dir/nota.tex" > "$dir/ajustada.tex"
mv "$dir/ajustada.tex" "$dir/nota.tex"
xelatex -interaction=nonstopmode -halt-on-error -output-directory="$dir" "$dir/nota.tex" > "$dir/passo1.log" || { tail -30 "$dir/passo1.log"; exit 1; }
xelatex -interaction=nonstopmode -halt-on-error -output-directory="$dir" "$dir/nota.tex" > "$dir/passo2.log"
grep -E 'Overfull|Missing character|Warning' "$dir/passo2.log" || true
cp "$dir/nota.pdf" output/pdf/ia_china_rendas.pdf
pdftotext -layout "$dir/nota.pdf" "$dir/nota.txt"
pdftoppm -scale-to 1250 -png "$dir/nota.pdf" "$dir/pagina"
