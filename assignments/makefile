# Practice problems. Needs a LaTeX distribution with latexmk.
#
#   make            build all assignments
#   make view       build and open assignments-1 (or: make view A=assignments-2)
#   make clean      delete auxiliary files
#   make distclean  delete auxiliary files and PDFs

SOURCES := $(wildcard assignments-*.tex)
PDFS    := $(SOURCES:.tex=.pdf)
A       ?= assignments-1
LATEXMK := latexmk -pdf -interaction=nonstopmode -halt-on-error -quiet
OPEN    := $(if $(filter Darwin,$(shell uname)),open,xdg-open)

.PHONY: all view clean distclean FORCE

all: $(PDFS)

# latexmk tracks the \input files itself and only rebuilds if needed
%.pdf: %.tex FORCE
	$(LATEXMK) $<

view: $(A).pdf
	$(OPEN) $<

clean:
	rm -f *.aux *.log *.out *.toc *.fls *.fdb_latexmk *.synctex.gz

distclean: clean
	rm -f $(PDFS)
