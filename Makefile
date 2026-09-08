.PHONY: all pdf clean

all: pdf

pdf: astrophysics_of_cosmic_rays.pdf

astrophysics_of_cosmic_rays.pdf: astrophysics_of_cosmic_rays.tex $(wildcard manuscript/*.tex manuscript/references/*.tex figures/*.png)
	mkdir -p build
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build astrophysics_of_cosmic_rays.tex
	cp build/astrophysics_of_cosmic_rays.pdf $@

clean:
	rm -rf build
