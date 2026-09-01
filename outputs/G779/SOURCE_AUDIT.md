# G779 SOURCE AUDIT — Blomer–Pascadi 2026 interface

Date: 2026-09-01 (+08:00)

Primary source read directly:

- Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, project-cached primary TeX `literature/blomer_pascadi_2607.24311/main.tex`, SHA-256 `77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`.

The source is used only through printed fixed-modulus bilinear complete-Kloosterman inequalities. No theorem from the source is claimed to accept the full physical G779 coefficient without the interface reductions stated in RESULT.md.

## Theorem interfaces checked

### Balanced theorem (`thm:bilinear-forms-balanced-lengths`)

For intervals of lengths at most `X<=c`, arbitrary coefficient sequences and a unit `a mod c`, the source bounds

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\]

by

\[
\|\alpha\|\|\beta\|c^{1+o(1)}
\left(
\frac{X^{1/8}}{c^{3/32}}+
\frac{X^{5/16}}{c^{3/16}}+
\frac{X^{2/3}}{c^{7/18}}
\right),
\]

under the displayed gcd condition in the theorem. At `X=c^(1/2)` this gives the advertised `c^(-1/32)` saving.

### Prime/square-free fourth-moment theorem (`thm:bilinear-forms-4th-moment`)

For `c=c1*c2`, `c1` square-free and `c2` square-full, the source gives

\[
\|\alpha\|\|\beta\|c^{1+o(1)}F(M,N,c,c_2)^{1/4}.
\]

G779 specializes to the hard-prime modulus, hence `c2=1`. The exact printed `F` was used in `CHECKER.py` in both orientations of the two bilinear variables.

### Uniform general theorem (`thm:bilinear-forms-general`)

The exact printed factor `H(M,N,c)` was audited. In particular it contains

\[
\frac{M^{1/15}+N^{1/15}}{c^{1/15}},
\]

which alone is enough to prevent this general theorem from paying the full additive-Fourier block restoration cost in the G779 geometry.

### Unbalanced Pólya–Vinogradov-style theorem (`polyaV`)

The source proves

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\ll
\|\alpha\|\|\beta\|c^{1+o(1)}
\left(
\frac{(MN)^{1/2}}{c^{3/4}}
+
\frac{N^{1/2}}{c^{1/2}}
+
\frac{M^{1/2}}{c^{1/4}}
\right),
\]

with `(m,c)=1` as printed. For the highly unbalanced G779 block geometry this is the sharpest convenient source formula. After optimizing every block length, its best saving is exactly at most the Cauchy cost of restoring all Fourier blocks; equality occurs on a whole range of block exponents.

### Trivial/Fourier and large-interval complements

The source's trivial bound

\[
\|\alpha\|\|\beta\|c^{o(1)}\min(c,\sqrt{MNc})
\]

and Remark `largesize` were also checked. G779 has both theorem variables at most the hard-prime modulus, so the large-interval extension creates no additional gain.

## Source verdict

After the exact G779 transform, the local kernel is genuinely of the printed form `S(am,n;c)` at fixed hard-prime modulus, so the earlier G726 **kernel mismatch is repaired**.

However, the physical denominator coefficient has become a full additive-Fourier vector modulo that hard prime. No printed Blomer–Pascadi bound checked above both (i) acts coherently on the whole Fourier vector and (ii) yields a net negative power after the unavoidable block restoration. The source therefore provides a **literal local interface but not a completed physical attachment**.

No withdrawn/corrected theorem is used positively. No target averaging is introduced.
