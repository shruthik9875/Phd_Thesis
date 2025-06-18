all:
	pdflatex main.tex
	bibtex main.aux
	pdflatex main.tex
	pdflatex main.tex

clean:
	rm -f main.blg main.bbl main.out main.aux main.pdf main.log
