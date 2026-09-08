# Electron diffusion: corrections to equations (5.20)–(5.23)

The scanned book (pp. 178–179) has a missing energy factor and incompatible source-volume factors in (5.20)–(5.23). The typescript now derives this family using the source convention explicitly stated in (5.19):

\[
Q(E,\rho,z)=K E^{-\gamma_0}\Theta(h_g-|z|)\Theta(R-\rho).
\]

Here **K is a source density coefficient**, not a total injection luminosity. This convention also agrees with the discussion of (5.24), the leaky-box source in (5.25), and the coordinate-dependent source following (5.31). Equation (5.9), in a separate source model, instead normalizes its Gaussian source to a total injection rate.

The reconstruction assumes a stationary, axisymmetric cylinder with constant diffusion coefficient D, losses \(dE/dt=-\beta E^2\), \(\gamma_0>1\), no convection or catastrophic losses, and absorbing boundaries at \(\rho=R\) and \(z=\pm h_h\).

For \(a_n=\pi(n+1/2)/h_h\), the vertical source coefficient is \(2\sin(a_n h_g)/(h_h a_n)\); the radial coefficient is \(2/[\nu_mJ_1(\nu_m)]\), with \(J_0(\nu_m)=0\). Their product supplies the factor \(4/\pi\) in (5.20). For \(k_{nm}^2=a_n^2+\nu_m^2/R^2\), the energy integral of each mode is

\[
\frac{1}{\beta E^2}\int_E^\infty E_0^{-\gamma_0}
\exp\!\left[-\frac{Dk_{nm}^2}{\beta}\left(\frac1E-\frac1{E_0}\right)\right]dE_0
=\frac{E^{-(\gamma_0+1)}}{\beta(\gamma_0-1)}
{}_1F_1\!\left(1,\gamma_0,-\frac{Dk_{nm}^2}{\beta E}\right).
\]

Thus the prefactor in (5.20) is \(4K E^{-(\gamma_0+1)}/[\pi\beta(\gamma_0-1)]\). An additional \(R^2h_g\) denominator would give the wrong density units.

The resulting limits at the observer inside the source disc are:

- **Low energy, (5.21):** use \({}_1F_1(1,\gamma_0,-x)\sim(\gamma_0-1)/x\). The diffusion-mode prefactor becomes \(4Kh_h^2 E^{-\gamma_0}/(\pi D)\); the radial sum uses index m.
- **Intermediate energy, (5.22):** for \(h_g\ll\lambda\ll h_h\), away from the radial edge, the source is an effectively infinite sheet of strength \(2h_g K E^{-\gamma_0}\). Integrating its normalized Gaussian kernel gives \(N=Kh_g\Gamma(\gamma_0-1)E^{-(\gamma_0+1/2)}/[\sqrt{\beta D}\,\Gamma(\gamma_0-1/2)]\). This also matches the thin-sheet limit quoted later in the convection section.
- **High energy, (5.23):** particles cool locally, so \(\beta E^2N=\int_E^\infty Q(E_0)dE_0\), giving \(N=K E^{-(\gamma_0+1)}/[\beta(\gamma_0-1)]\). No geometric normalization remains.

Verification used an independent integral of the absorbing-slab image kernel and the eigenfunction expansion for \(\gamma_0=2.5\), \(K=D=\beta=h_h=1\), and \(h_g=0.03\). At E = 0.01, 1, 30, 1000, and 100000, the relative discrepancies were below \(3.9\times10^{-6}\) with 3000 modes. The low-energy result approaches the independently obtained Poisson solution \(N(0,E)=Kh_g(h_h-h_g/2)E^{-\gamma_0}/D\). The thin-sheet and local-loss limits agree within 0.25% and 0.004%, respectively, in separated regimes. The radial expansion reconstructs a constant source to 0.03% at \(\rho/R=0.67\); its boundary residual is below \(8\times10^{-15}\).

These checks establish the reconstructed family's normalization and limits, not a complete scientific validation of every equation in Chapter V or of the book's historical astrophysical assumptions.
