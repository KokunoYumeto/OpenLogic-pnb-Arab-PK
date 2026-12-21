# سیٹ، منطق، حساب
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: slc-screen-pnb.pdf slc-print-pnb.pdf slc-print-cover-pnb.pdf index.html

print: slc-print-pnb.pdf slc-print-cover-pnb.pdf

# the cover reads the number of pages of the print version
slc-print-cover-pnb.pdf: slc-print-pnb.pdf

%-pnb.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html slc-screen-pnb.pdf
	convert slc-screen-pnb.pdf[0] slc.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c slc-screen.tex slc-print.tex slc-print-cover.tex
