# Review of the LaTeX transcription

Reviewed 8 September 2026 against the local scan of the 1990 edition.

The original project compiled, but was not a complete or reliable transcription:
Chapter VII was abridged, several other passages and tables were absent, many
figures had no images, the bibliography omitted Chapters I–IV and merged the
remaining chapter lists, and equation numbering in Chapter IV had drifted. The
previous progress ledger substantially overstated completeness and was outdated.

## Restoration and presentation

- Restored missing Chapter III prose, the fragmentation matrix (Table 3.1),
  source-composition discussion, final printed page 100, and equation 3.152.
- Restored Chapter IV's opening material from printed pages 101–107 and Table 4.1.
- Replaced Chapter VII's summary with text covering all 44 printed pages, 276–319,
  including equations 7.1–7.70, 12 figures and five tables. The saved OCR had
  duplicated and misassigned pages; the missing pages were recovered from the scan.
- Restored the missing images. The book now contains all 135 numbered figures
  (136 image files, because Figure 6.6 has two panels), with captions typeset in
  LaTeX. Re-cropped existing figures to remove duplicated scanned captions and
  stray surrounding text. There are 42 numbered tables.
- Restored 404 bibliography entries for Chapters I–IV. All 1,399 entries are now
  grouped into their ten chapter-specific lists.
- Corrected the title-page overflow, front-matter pagination, running headers,
  blank versos, contents page-number spacing, displaced footnotes, and caption
  placement. Removed a stray Chapter VI `\footnotesize` declaration that shrank
  the rest of the book. Rejoined interrupted sentences and 198 OCR line-break
  hyphens, retaining genuine compound-word hyphens.
- Made Chapter IV's source equation numbers explicit. Checked the compiled
  numbers against their numeric equation, figure and table reference labels.

## Scientific corrections

Corrections include both transcription mistakes and errors visible in the printed
book. Comments beside substantial editorial corrections distinguish the latter.
Historical measurements, forecasts and astrophysical interpretations remain those
of the original edition; this is not a modernization of the book.

Representative corrections and supporting checks:

- Chapters I–II: gyrofrequency/harmonic notation, missing energy and Planck factors,
  photon-production measures, electron-loss estimates, the Compton–Getting sign,
  and Cygnus X-3's period. Checked dimensions, defining relations and consistency
  with the book's later discussion.
- Chapter III: finite-halo diffusion parentheses, age-distribution coefficients,
  table inequalities, and the delta-function Jacobian in reacceleration. The
  repaired diffusion solution satisfies interface and flux continuity and the
  absorbing halo boundary. Equation 3.55 agrees with independent integration of
  the spectral age distribution to better than 1e-11 at three disc/halo ratios.
- Chapter IV: cosmic-string dimensions, the field-emission energy relation,
  radiation and Stefan–Boltzmann constant units, and observatory coordinates.
- Chapter V: radiative-loss signs and constants, Gaussian kernel dimensions,
  spectral powers, table inequalities and asymmetric uncertainties. Equations
  5.20–5.23 were reconstructed consistently from the volume-source convention in
  5.19. The [derivation and numerical checks](docs/electron_diffusion_errata.md)
  document the normalization, boundary conditions and limiting cases.
- Chapter VI: photon-energy measures, synchrotron and Compton coefficients and
  limits, pion-decay kinematics, density units, viscosity sign, Fourier correlation
  factors, turbulent diffusion, and the supernova radius. Checks included the
  soft-photon limit, the exact Klein–Nishina asymptote, positive energy integrals,
  and conservation of the spatially uniform distribution.
- Chapter VII: shell boundaries, missing powers and factors of c, cross-section
  units, and absorption tables. [The numerical check](tools/check_gamma_tables.py)
  recomputes Tables 7.4 and 7.5 from their defining integrals. Doubling quadrature
  resolution from 400 to 800 nodes changes results by at most 1.96e-7 relatively.
- Chapters VIII–X: damaged derivatives and field components, luminosity units,
  the squared parallel wavenumber in the Alfvén dispersion relation, and the
  electron-loss coefficient 1e-21 required by the quoted acceleration limits.

Several printed bibliography errors were also corrected using external records:
Chapter III [45a] is in *Astrophysical Letters* 24, not *Astrophysical Journal*
([NASA record](https://ntrs.nasa.gov/citations/19850053927)); Chapter IV [34]
belongs to volume A240 ([publisher](https://www.sciencedirect.com/science/article/abs/pii/0168900285906588)),
[36] to A247 ([publisher](https://www.sciencedirect.com/science/article/abs/pii/0168900286913240)),
and [69] to the English JETP volume 18 (1964), page 239
([original paper](https://www.jetp.ras.ru/cgi-bin/dn/e_018_01_0239.pdf)).
The corrected 1988–1989 Whipple observing interval is supported by the
[observing report](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/87437/47_1.pdf).

## Verification and limits

A clean `make` after removal of all old build products and transcription helpers
produces the 453-page PDF. The final log has no LaTeX warnings, undefined
references, duplicate destinations, or overfull/underfull boxes. Numeric reference
labels agree with their printed numbers. Restored figure crops and table layouts
were visually inspected, with chapter proofs and final combined-book checks.

This was a substantial restoration and targeted scientific review, not a
line-by-line certification of every statement or bibliographic detail. These
printed-source problems remain unresolved and were deliberately retained:

- Equations 3.49–3.50: apparent eigenmode normalization and eigenvalue-condition
  inconsistencies; a complete derivation is needed beyond the repaired square root.
- Chapter VII: the magnetic-moment convention near 7.5 differs from the polar-field
  convention elsewhere; estimates 7.10–7.11 use the nuclear-loss time despite a
  shorter escape time in the stated model.
- Equations 10.127–10.129: a derivative inconsistent with the stated Laplace
  transformation, an anomalous prefactor, and a dimensional inconsistency in the
  square-root term require a fuller derivation.
- The original index is not reconstructed for the new pagination. Some printed
  bibliographic metadata may still be erroneous beyond the checked examples.

## Project cleanup

Active LaTeX is in `manuscript/`, chapter bibliographies in its `references/`
subdirectory, figures in `figures/`, and the local deliverable in `output/pdf/`.
Generated PDFs are excluded from Git to avoid storing a new large binary on each
build; `make` recreates the deliverable from the versioned sources and figures.
The original scan is preserved locally under `source/` and remains excluded from
Git. A roughly 520 KB local archive preserves 31 legacy inputs/helpers, including
OCR fragments, superseded drafts and the previous review ledger. Approximately
48.7 MiB of redundant chapter PDFs, page renders and old build debris were removed.
The archive and temporary build files are not part of the active build. All 136
figure assets are used. Lossless PNG optimization reduced their combined size
from 17.39 to 15.41 MiB (11.4%); decoded dimensions and pixels were verified
unchanged for every image.

The only retained utility is the small scientific table check; it requires NumPy
and SciPy and can be run with `python3 tools/check_gamma_tables.py`. The book itself
builds entirely with LaTeX through `make`.
