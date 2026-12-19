#!/bin/sh
set -eu
mkdir -p tmp
xmllint --html --xpath '//article//text()' raw/api.html 2>tmp/api.log > tmp/api.txt
sed -n '/^Albania$/,/^Zimbabwe$/p' tmp/api.txt > tmp/lista.txt
pdftoppm -f 10 -l 10 -scale-to 6800 -x 2250 -y 3930 -W 1570 -H 1800 -singlefile -png raw/microsoft.pdf tmp/ms_euro 2>tmp/zoom.log
pdfimages -f 15 -l 16 -png raw/rand.pdf tmp/rand
pdftoppm -f 10 -l 10 -scale-to 1700 -singlefile -png raw/microsoft.pdf tmp/ms 2>tmp/ms.log
pdftotext -layout -f 14 -l 16 raw/rand.pdf tmp/rand.txt
pdftotext -layout raw/microsoft.pdf tmp/ms.txt 2>>tmp/ms.log
pdftoppm -f 15 -l 15 -scale-to 1450 -singlefile -png raw/rand.pdf tmp/rand_mapa
pdftoppm -f 10 -l 10 -scale-to 5100 -x 0 -y 2790 -W 3940 -H 1840 -singlefile -png raw/microsoft.pdf tmp/ms_zoom 2>>tmp/ms.log
