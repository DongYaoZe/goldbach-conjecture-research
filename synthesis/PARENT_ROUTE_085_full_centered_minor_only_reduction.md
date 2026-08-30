# Parent Route 085 — complete centered Route006 obstruction is a coupled minor-only object

Date: 2026-08-29

Status: **proved structural reduction after independent G151 audit; no Goldbach closure.** At the promoted subpower cutoff, after complete physical and centered recombination, every fixed-target local major main is arbitrary-logarithmically small. The exact unresolved scalar is the coupled binary-Goldbach/Möbius minor contribution. This is a localization theorem, not an estimate of that minor contribution.

## 1. Complete physical low/high identity

Include the squarefree selector in the physical coefficients. The exact divisor identity
\[
\Lambda(m)=-\sum_{d\mid m}\mu(d)\log d
\]
gives
\[
R_{\rm sf}(N)=S_1(\alpha)+\mathcal P(\alpha)
\tag{1.1}
\]
for every cutoff, where
\[
R_{\rm sf}(N)
=\sum_{m<N}\Lambda(N-m)\mu^2(m)\Lambda(m)
\]
and `P(alpha)` is the complete physical high-divisor scalar.

Proper prime powers distinguish `R_sf` from the ordinary von-Mangoldt Goldbach convolution only by
\[
O(N^{1/2}\log^2N),
\]
which is arbitrary-log negligible on the present scale.

At
\[
\alpha_0=\exp((\log\log(3N))^3),
\]
G116 gives
\[
S_1(\alpha_0)=\mathfrak S(N)N+O_A(N/\log^A N).
\tag{1.2}
\]

## 2. Ordinary Goldbach major arcs are already entirely on the low side

For a standard polylogarithmic circle decomposition,
\[
r_\Lambda(N)
=\mathfrak S(N)N+r_{\mathfrak m}(N)
+O_A(N/\log^A N).
\tag{2.1}
\]
Combining (1.1)--(2.1),
\[
\boxed{
\mathcal P(\alpha_0)
=r_{\mathfrak m}(N)+O_A(N/\log^A N).
}
\tag{2.2}
\]
Thus the complete physical high packet has no independent local major main. Every large positive/negative major contribution seen after semiprime, Omega, least-prime, or `c`-band localization must cancel with other physical sectors before (2.2) is reached.

This explains why G138's genuine negative semiprime main is compatible with the full result: it is a sector main, not the complete physical main.

## 3. The centered Möbius term has no major arc

Route064 gives
\[
\mathcal E_\triangle(N;\alpha_0)
=
\mathcal P(\alpha_0)
+\mathfrak S(N)C_\mu(N)
+O_A(N/\log^A N),
\tag{3.1}
\]
where
\[
C_\mu(N)=\sum_{m<N}\Lambda(N-m)\mu(m)
=\int_0^1S_\Lambda(\theta)S_\mu(\theta)e(-N\theta)d\theta.
\]

Davenport gives
\[
\sup_\theta|S_\mu(\theta)|\ll_B N/\log^B N.
\]
The polylogarithmic major arcs have measure `L^{O(1)}/N`, while `|S_Lambda|<=N`; therefore
\[
\boxed{
C_{\mu,\mathfrak M}(N)=O_A(N/\log^A N)
}
\tag{3.2}
\]
and multiplication by `S(N)` is harmless after asking for one spare log.

Consequently
\[
C_\mu(N)=C_{\mu,\mathfrak m}(N)+O_A(N/\log^A N).
\tag{3.3}
\]

## 4. Exact post-major obstruction

Substituting (2.2) and (3.3) into (3.1) gives
\[
\boxed{
\mathcal E_\triangle(N;\alpha_0)
=
\mathcal R_{\rm cent,\mathfrak m}(N)
+O_A(N/\log^A N),
}
\tag{4.1}
\]
where
\[
\boxed{
\mathcal R_{\rm cent,\mathfrak m}(N)
:=
r_{\mathfrak m}(N)
+\mathfrak S(N)C_{\mu,\mathfrak m}(N).
}
\tag{4.2}
\]
This is the narrowest current global scalar obstruction.

A strong sufficient theorem is
\[
\mathcal R_{\rm cent,\mathfrak m}(N)=o(N/\log N)
\tag{4.3}
\]
uniformly for every sufficiently large even `N`.

The weaker actual one-sided sufficient target from Route006/008 is, for some fixed `delta>0`,
\[
\mathcal R_{\rm cent,\mathfrak m}(N)
\ge
-(1-\delta)\mathfrak S(N)(1-\mathcal A(N))N
+o(N/\log N).
\tag{4.4}
\]
Neither is proved.

## 5. Why the two minor pieces must stay coupled

It is not enough to show separate absolute bounds for
\[
r_{\mathfrak m}(N)
\quad\text{and}\quad
\mathfrak S(N)C_{\mu,\mathfrak m}(N).
\]
Binary Goldbach itself is encoded in the first minor term, while fixed-shift Möbius-on-shifted-primes is encoded in the second. Current theorems do not give the required pointwise bounds separately.

The Route006 architecture only has a chance to improve the situation if the two pieces are kept in the **same pre-Cauchy/physical coordinate**, where the exact low/high divisor and least-prime identities can produce cancellation before absolute values erase it.

Thus Route085 does not convert Goldbach into two easier classical estimates; it proves that all theorem-design effort can be restricted to a coupled minor object.

## 6. Relation to Routes081--084

- Route081/G150: the fully hyperbolically recombined peeled rough-Möbius **major subcomponent** is arbitrary-log small. Route085 subsumes its role at full-centered level but Route081 remains useful theorem-facing structure.
- Route082: the subpower rough-Möbius selector has candidate/proved one-variable Davenport inheritance on macroscopic ranges. This is potentially useful only on the minor/pre-Cauchy side now.
- Route083: whole-hyperbola recombination must precede localization; this is essential because local major cells need not be small even though the full major is zero.
- Route084: an adaptive larger subpower cutoff may reduce the density/parity tax while preserving Route082. If G154 passes, it should be interpreted as a better coordinate for attacking (4.2), not as changing the scalar itself.
- Route080: different admissible cutoffs give the same whole obstruction up to arbitrary-log error; hence cutoff optimization is theorem-interface preconditioning only.

## 7. Strategic consequence

Major-arc research for the present architecture is finished unless a future minor method generates a new explicit diagonal/main that must be recombined. The active problem is now:

> Estimate the fixed-even-`N` coupled minor/pre-Cauchy scalar (4.2), or an exactly equivalent product-shell/least-prime representation of it, while retaining all signs and the whole physical cross-sector cancellation until after the decisive analytic estimate.

This is still parity-sensitive and still at least as hard as the unresolved fixed-target binary Goldbach minor problem unless the special coupling with the Möbius term is exploited.

Goldbach remains open.
