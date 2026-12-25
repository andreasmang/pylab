# Slides for the Python workshop. Needs a LaTeX distribution with latexmk.
#
#   make              build all lectures
#   make lec01.pdf    build one lecture
#   make view L=lec01 build one lecture and open it
#   make figures      create the figures again (needs Python and ../requirements.txt)
#   make clean        delete auxiliary files
#   make distclean    delete auxiliary files and PDFs

LECTURES := $(sort $(wildcard lec[0-9][0-9].tex))
PDFS     := $(LECTURES:.tex=.pdf)
L        ?= lec01
PYTHON   ?= python3
LATEXMK  := latexmk -pdf -interaction=nonstopmode -halt-on-error -quiet
OPEN     := $(if $(filter Darwin,$(shell uname)),open,xdg-open)

.PHONY: all view figures clean distclean FORCE

all: $(PDFS)

# latexmk tracks the \input files and figures itself and only rebuilds if needed
%.pdf: %.tex FORCE
	$(LATEXMK) $<

view: $(L).pdf
	$(OPEN) $<

figures:
	$(PYTHON) figures.py

clean:
	rm -f *.aux *.log *.nav *.out *.snm *.toc *.vrb *.fls *.fdb_latexmk *.synctex.gz

distclean: clean
	rm -f $(PDFS)
