# Astrophysics of Cosmic Rays

LaTeX transcription of the 1990 book by V. S. Berezinskii, S. V. Bulanov,
V. A. Dogiel, V. L. Ginzburg, and V. S. Ptuskin; edited by V. L. Ginzburg
and translated by L. J. Reinders.

<a href="docs/first-page.png"><img src="docs/first-page.png" alt="First page of the compiled LaTeX edition of Astrophysics of Cosmic Rays" width="420"></a>

*First page of the compiled LaTeX edition. Click to enlarge.*

## Build the book

Requires `make`, `latexmk`, and a TeX Live installation with pdfLaTeX,
Latin Modern fonts, and the packages listed in the
[main document](astrophysics_of_cosmic_rays.tex).

```sh
make
```

The result is [astrophysics_of_cosmic_rays.pdf](astrophysics_of_cosmic_rays.pdf)
at the repository root. The compiled PDF is tracked in Git so it can be downloaded
directly from the repository. No source scan, OCR service, or Python dependency is
needed to build it. Run `make clean` to remove build intermediates while retaining
the PDF.

## Sources and review

- [astrophysics_of_cosmic_rays.tex](astrophysics_of_cosmic_rays.tex): document
  settings and manuscript inputs.
- [manuscript/](manuscript/): front matter, ten chapters, and references.
- [manuscript/references/](manuscript/references/): chapter-specific bibliography
  lists, preserving the book's citation numbers.
- [figures/](figures/): required figure crops from the original scan.
- [REVIEW.md](REVIEW.md): restoration scope, corrections, verification evidence,
  and remaining issues in the printed source.
- [Electron diffusion errata](docs/electron_diffusion_errata.md): derivation and
  numerical checks for the reconstructed equations 5.20–5.23.

The transcription includes substantial restoration and targeted scientific
corrections. Historical observations and interpretations are retained; it is not
a modernization of the book. Some printed-source ambiguities remain, and the
original index has not been reconstructed for the new pagination.

An optional [numerical check](tools/check_gamma_tables.py) reproduces the corrected
gamma-ray absorption tables. It requires NumPy and SciPy:

```sh
python3 tools/check_gamma_tables.py
```

Build intermediates, the local source scan, and the recovery archive are ignored
by Git. The compiled PDF and the small first-page preview are included alongside
the documentation.
