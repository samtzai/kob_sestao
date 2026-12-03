# Entre barcos y acero · Sestao 1992 — compilación con XeLaTeX
# Uso:  make   |   make main   |   make jugadores   |   make fichas   |   make atrezzo   |   make clean
# Las portadas y páginas de parte usan «remember picture»: hacen falta 3 pasadas.
ENGINE ?= xelatex
FLAGS   = -interaction=nonstopmode -halt-on-error -file-line-error
DOCS    = main jugadores ficha_personaje ficha_alex_potenciado pregenerados
APT_PACKAGES = texlive-xetex texlive-latex-extra texlive-fonts-recommended texlive-lang-spanish

all: $(DOCS)

$(DOCS):
	$(ENGINE) $(FLAGS) $@.tex
	$(ENGINE) $(FLAGS) $@.tex
	$(ENGINE) $(FLAGS) $@.tex

fichas: ficha_personaje ficha_alex_potenciado pregenerados

atrezzo:
	cd atrezzo && python3 prepare_assets.py && python3 build_atrezzo.py

install:
	sudo apt-get update
	sudo apt-get install -y $(APT_PACKAGES)

clean:
	rm -f $(foreach d,$(DOCS),$(d).aux $(d).log $(d).out $(d).toc $(d).xdv $(d).fls $(d).fdb_latexmk $(d).synctex.gz $(d).build*.log)

.PHONY: all fichas atrezzo install clean $(DOCS)
