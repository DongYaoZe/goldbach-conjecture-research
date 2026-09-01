# G731 literature compatibility matrix — H4 moving quadratic-discriminant / sparse Liouville covariance

Cutoff: 2026-08-31. Fixed adversarial target throughout. This matrix records literal theorem interfaces, not thematic similarity.

## Exact H4 literature-facing object

Route362/G708 gives

\[
(c_2-Ps)^2-4PM=z^2,
\]

and the physical Liouville sign can be written as

\[
\lambda(C_--z)\lambda(C_-+z)\lambda(C_+-z)\lambda(C_++z),
\qquad C_\pm=c_2\pm Ps.
\]

Using the frozen G729 reflection coordinate

\[
R_{2c_2}(x)=\lambda(x)\lambda(2c_2-x),
\qquad B(t)=R_{2c_2}(x_0-2Pt),
\]

the sign is exactly

\[
B(t)B(t+s)=\lambda(Q_{\omega,s}(t)),
\]
where

\[
Q_{\omega,s}(t)=
(x_0-2Pt)(2c_2-x_0+2Pt)
(x_0-2P(t+s))(2c_2-x_0+2P(t+s)).
\]

The polynomial is reducible of degree four, but its coefficients move with the fixed adversarial target and physical H4 state. The actual sum is weighted, sparse, and one-count; the root lattice has step `2P`.

## Compatibility matrix

| Source | Literal theorem/interface | Closest match to H4 | Fatal mismatch / quantitative loss | Verdict |
|---|---|---|---|---|
| J. Teräväinen, *On the Liouville function at polynomial arguments*, AJM 146 (2024), arXiv:2010.07924v4 | For a **fixed** polynomial factoring into linear factors over Q, Liouville/multiplicative values are non-extremal; the proof explicitly treats the linear coefficients/shifts as fixed and allows constants to depend on them. Corollary `cor_multiplicative` gives positive lower density of values different from any prescribed value. | Exact algebraic shape: `Q_{omega,s}(t)` is a product of four affine linear factors. | H4 supplies a sequence `Q_N` whose slope `2P`, target/intercepts `c2,x0`, and shift `s` grow with N. The source has no uniform coefficient-height dependence and its nontrivial constant may depend on the fixed polynomial. Positive lower density with an uncontrolled `delta(Q_N)` cannot be converted to `log^{-delta} N` uniformly over H4 states. | **No attach. Closest fixed-polynomial shape.** |
| S. Menon, *Improved bounds for multiplicative functions in almost all short intervals*, arXiv:2607.15574 (2026) | Averaged Chowla: summing absolute k-point Liouville correlations over the complete shift box `1<=h_2,...,h_k<=H` gives relative error `epsilon(H,X) ~ loglog H/log H + (loglog X)^2/log X`. | Quantitative 2026 shift-average cancellation. | H4 shifts lie on the sparse lattice `h=2Ps`. Restricting a positive complete-shift average to multiples of `2P` and renormalizing by the number of H4 shifts costs `~P`: `avg_{m<=H/(2P)} |C(2Pm)| <= O(P X epsilon)`. This is not a log saving for moving P except a tiny polylog regime, and it still lacks fixed-target reflection/kernel compatibility. | **No attach; explicit P-density loss.** |
| T. Tao & J. Teräväinen, *Quantitative correlations and some problems on prime factors of consecutive integers*, arXiv:2512.01739 (2025/26) | Quantitative two-point multiplicative correlation for affine forms with coefficients/shifts bounded by a small power of `log N`, outside a common exceptional set of scales. | Moving affine Liouville correlations with explicit logarithmic saving. | H4 has four linked affine factors; slope contains `2P` and intercepts contain macroscopic `c2`; these are not uniformly polylogarithmic. The physical N-scale is fixed adversarial, while the source permits exceptional scales. | **No attach.** |
| Y. Diao, *Liouville function, von Mangoldt function and norm forms at random binary forms*, arXiv:2506.18065 | For degree d binary forms with coefficients in a cube of side H and at least two free coefficient dimensions, all but `#C/(log H)^A` forms have arbitrary-log Liouville cancellation on a dense two-variable box. The proof second-moments over two coefficient variables. | Strong Liouville cancellation for polynomial/binary-form values. | Coefficient/form averaging is essential. H4 has one deterministic adversarial target/form per physical state, not two free coefficient dimensions, and a sparse 1D root lattice rather than a dense `(u,v)` box. An almost-all theorem cannot exclude the single adversarial H4 form. Restricting an H^2-scale coefficient average to an `N^{o(1)}` physical family loses polynomial coefficient density. | **No attach. Closest averaged binary-form theorem.** |
| N. Kravitz, K. Woo, M. W. Xu, *The distribution of prime values of random polynomials*, arXiv:2512.03292 | Polynomial Chowla/sign-pattern statements after averaging over random polynomial coefficients; technical inputs use affine systems with polylog coefficient size. | Random-polynomial Liouville/Chowla. | The random coefficient vector is the averaging variable. H4 coefficient vector is fixed by `c2,P,s,x0`; averaging it would average the fixed target/physical state. No fixed-adversarial-form conclusion follows. | **No attach.** |
| K. Matomäki & J. Teräväinen, *Linnik's problem for multiplicative functions*, arXiv:2605.27833 | In a reduced residue class mod q, find squarefree integers of both multiplicative signs by `q^{2+o(1)}` unless a real-character pretentious obstruction occurs; Liouville is a special case. | Moving AP / Liouville sign changes. | Existential two-sign information is vastly weaker than covariance cancellation. A length-T ±1 sequence with one exceptional sign already has both signs but correlation/mean `1-O(1/T)`. It gives no logarithmic deficit for the weighted H4 autocorrelation. | **No attach.** |
| K. Ford & M. Radziwiłł, *Sign changes of the Liouville function in arithmetic progressions*, arXiv:2605.03349 | For prime q, every reduced residue class contains both Liouville signs below `q^{5/2+epsilon}`. | AP sign change. | Same existential-vs-covariance failure as above, with a longer scale and prime-modulus restriction. | **No attach.** |
| A. P. Mangerel, *On a Goldbach-type problem for the Liouville function*, arXiv:2404.12117 / IMRN | For all sufficiently large N, `|sum_{n<N} lambda(n)lambda(N-n)| < N-1`. | Fixed-target reflection — the closest target geometry. | The theorem proves strict non-extremality only. The deficit may be one term; it supplies no `N log^{-delta}N` or even specified growing deficit. H4 additionally samples a sparse `2P` lattice and asks for an autocorrelation of the reflection sequence with a physical kernel. | **No attach. Closest fixed-target theorem.** |
| Matomäki–Radziwiłł–Shao–Tao–Teräväinen, *Higher uniformity ... almost all intervals II*, arXiv:2411.05770 | Strong uniformity for arithmetic functions on almost all interval starting points. | Could control complicated local phases after interval averaging. | H4 has a fixed adversarial physical scale/location; “almost all interval starts” does not permit discarding the prescribed one. | **No attach.** |
| Lam–Schindler–Xiao, binary quadratic-form work | Strong Möbius/Liouville cancellation in dense values of a fixed primitive positive-definite binary quadratic form, with small congruence moduli. | Quadratic-form multiplicative cancellation. | Route362’s form is moving/reducible/target-dependent and the physical family is a sparse 1D exact square-root lattice with a linked second reflection factor, not a dense positive-definite two-variable value set. | **No attach.** |

## Three quantitative no-go transfers

### 1. Sparse-shift restriction costs P

If a complete-shift theorem yields

\[
\sum_{1\le h\le H}|C(h)|\le HX\varepsilon,
\]
then positivity alone gives

\[
\frac{1}{\lfloor H/(2P)\rfloor}
\sum_{1\le m\le H/(2P)}|C(2Pm)|
\ll PX\varepsilon
\]
(up to an absolute factor away from the endpoint). Therefore a logarithmic free-shift saving is not preserved on a moving-P sparse lattice unless it beats the P-density loss.

### 2. Existential sign changes do not imply covariance

A sequence of length T containing both signs can have `T-1` entries `+1` and one entry `-1`; its mean is `1-2/T`. Thus Linnik-type existence of two signs can coexist with an essentially maximal positive correlation/mean. It cannot supply the required logarithmic deficit.

### 3. Sign-blind square detection cannot be spent twice

The square condition in Route362 is an exact one-count reparametrization of populated physical tuples. A square sieve or spectral detector applied after absolute values may show that squares are sparse in a larger ambient box, but it does not create saving relative to the exact physical image. Once a positive norm has erased the Liouville signs, those signs cannot later be reused. Any viable square-discriminant theorem must couple square-root detection and Liouville covariance **before positivity**.

## Exact missing-theorem interface

A faithful literature-facing sufficient theorem is a uniform moving-polynomial Chowla estimate for the H4 family:

\[
\sum_t \lambda(Q_{\omega,s}(t))W_{\omega,s}(t)
\ll T_{\omega,s}(\log N)^{-\delta}
\]

uniformly over the actual growing H4 coefficient heights and fixed adversarial target, with no exceptional N-scale, and with enough weighted norm control to restore the outer one-count families.

This pointwise theorem is stronger than necessary. The weakest natural target remains the aggregate G729 covariance:

\[
\sum_{\omega\in\Omega_{\rm H4}(d,e)}
\sum_{t,s\ne0}
B_\omega(t)B_\omega(t+s)\mathcal K_\omega(t,s)
\ll
\mathfrak S_{d,e}(\log N)^{-\delta}.
\]

No audited source through 2026-08-31 supplies this interface.
