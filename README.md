# Astrophysics of Cosmic Rays

LaTeX transcription of the 1990 book by V. S. Berezinskii, S. V. Bulanov,
V. A. Dogiel, V. L. Ginzburg, and V. S. Ptuskin; edited by V. L. Ginzburg
and translated by L. J. Reinders.

Run `make` from this directory to produce
`output/pdf/astrophysics_of_cosmic_rays.pdf`. The build needs `latexmk` and
a standard TeX Live installation with pdfLaTeX (including `latex-extra`,
`latex-recommended`, and Latin Modern fonts). No OCR service or Python
dependency is needed to build the book. `make clean` removes the build
directory while retaining the deliverable PDF.

The project is arranged as follows:

- `astrophysics_of_cosmic_rays.tex`: document class, shared typography, and inputs.
- `manuscript/`: front matter, ten chapters, and the references entry point.
- `manuscript/references/`: one bibliography per chapter, preserving the book's
  chapter-local citation numbers.
- `figures/`: inspected crops from the original scan, without duplicate captions.
- `output/pdf/`: the compiled book, kept locally and excluded from Git.
- `source/`: the local original scan, excluded from Git.
- `archive/transcription-history.tar.gz`: local recovery copy of the old OCR
  fragments, superseded drafts, one-off scripts, and previous progress notes;
  excluded from Git and unused by the build.
- `build/`: disposable LaTeX intermediates, excluded from Git.
- `tools/check_gamma_tables.py`: optional numerical verification of the
  reconstructed absorption tables (NumPy and SciPy).

See [REVIEW.md](REVIEW.md) for the scope and evidence of the review, corrections
to printed-source errors, and remaining fidelity concerns. Original historical
observations and predictions have been retained. The original index has not
been reconstructed for the new pagination.
