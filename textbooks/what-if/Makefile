# جے ایویں ہووے تاں؟
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: wi-screen-pnb.pdf wi-print-pnb.pdf wi-print-cover-pnb.pdf index.html

print: wi-print-pnb.pdf wi-print-cover-pnb.pdf

# the cover reads the number of pages of the print version
wi-print-cover-pnb.pdf: wi-print-pnb.pdf

%-pnb.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html wi-screen-pnb.pdf
	convert wi-screen-pnb.pdf[0] wi.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c wi-screen.tex wi-print.tex wi-print-cover.tex
