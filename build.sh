#!/bin/bash
# Compila un documento con XeLaTeX (3 pasadas: la 3.ª coloca las imágenes superpuestas de las portadillas).
# Uso: ./build.sh main | jugadores | ficha_personaje | ficha_alex_potenciado | pregenerados
set -e
F="-interaction=nonstopmode -halt-on-error -file-line-error"
for d in "$@"; do for i in 1 2 3; do xelatex $F "$d.tex" >"$d.build$i.log" 2>&1 || { tail -30 "$d.build$i.log"; exit 1; }; done; echo "$d: $(pdfinfo $d.pdf | grep Pages)"; done
