# G265 TRACE — large-sieve / BDH second-moment attack A

Date: 2026-08-30
Durable child: `goldbach-g265-260830`
Logical session: `s_694d153e6acee3462322b1d8`
Session run: `r_18f187be7683865f3c5aab74`

## Scope and independence

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G265.md`.
- Read the cited parent reductions around Routes 111/116/117/118/120/121/122 and older audited results needed to reconstruct the hard fixed-target object.
- **Did not read G266 RESULT/TRACE.** Searches that traversed the project explicitly excluded `outputs/G266` and `tasks/G266.md`.
- No Lean/lake command was run. No push was performed.
- All G265 writes are confined to `outputs/G265`.

## Parent object reconstructed

Route111 gives, after the already-certified maximal all-residue Möbius-BV collar,
\[
\mathcal R(N)=
\sum_{2\le b\le N^{1/2}L^{B_0}}(\log b)
\sum_{Q<a<(N-R)/b}\mu(a)\mu(N-ab),
\qquad
Q=N^{1/2}L^{-B_0},\quad L=\log N.
\]
Route117 gives a different transformed coordinate with one-sided Type-I deletion but confirms that highly unbalanced survivors remain. Route121 identifies the `q=1` selector atom with the same affine two-Möbius core and proves that on selector-retained shares no nonzero `q>1` correction occurs at that same share.

The task therefore really is fixed target `N`; there is no averaging over the Goldbach target available.

## Candidate averaging family 1: square over the original high divisor a

On a dyadic block define
\[
H_{A,B}(N)
=\sum_{a\asymp A}\mu(a)U_a(N),
\qquad
U_a(N)=\sum_{\substack{b\asymp B\\ab<N}}
\mu(N-ab)\log b.
\]
The exact Cauchy step is
\[
|H_{A,B}(N)|^2
\le \Big(\sum_{a\asymp A}\mu(a)^2\Big)
    \Big(\sum_{a\asymp A}|U_a(N)|^2\Big)
\le A\,\mathcal M_A(N),
\]
where
\[
\mathcal M_A(N):=\sum_{a\asymp A}|U_a(N)|^2.
\]
Hence the **weakest per-block second-moment scale supplied by this Cauchy route** that implies the desired
\[
H_{A,B}(N)=o(N/L)
\]
is
\[
\boxed{
\mathcal M_A(N)=o\!\left(\frac{N^2}{A L^2}\right).
}
\tag{T-A}
\]
There is no hidden target average in (T-A): `N` remains fixed throughout.

If `AB\asymp N`, the trivial estimate is
\[
\mathcal M_A(N)\ll A B^2(\log(2B))^2.
\]
The threshold (T-A) becomes
\[
\mathcal M_A(N)=o(A B^2/L^2).
\]
Thus relative to the trivial second moment one needs a factor
\[
o\big((L\log(2B))^{-2}\big).
\]
For a power-scale `B=N^{\beta+o(1)}`, this is a genuine `o(L^{-4})` saving.

Expanding the square gives
\[
\boxed{
\mathcal M_A(N)
=\sum_{b_1,b_2\asymp B}
(\log b_1)(\log b_2)
\sum_{a\asymp A}
\mu(N-ab_1)\mu(N-ab_2)
\,1_{ab_1,ab_2<N}.
}
\tag{E-A}
\]
So the putative second moment has not removed the fixed-target issue: its off-diagonal is a family of two-Möbius linear-form correlations with **common macroscopic intercept `N`** and varying slopes `b_1,b_2`. Existing common-shift polynomial-Möbius results do not provide an every-fixed-`N` theorem of this form with the needed quantitative uniformity.

### Exact unbalanced obstruction to localize-b-then-square-a

Route121's support-gap diagnostic allows ordinary theorem interfaces stable under `b` localization to isolate `b=2`. On that singleton,
\[
U_a(N)=(\log2)\mu(N-2a),
\]
so the `a`-second moment is
\[
\mathcal M_{a,2}(N)
=(\log2)^2\sum_a\mu^2(N-2a).
\]
Take even `N` and the central interval
\[
N/4\le a<3N/8.
\]
Then `N-2a=2m` with
\[
N/8<m\le N/4.
\]
Since `\mu^2(2m)=1` precisely when `m` is odd squarefree, elementary inclusion-exclusion gives
\[
\sum_{\substack{m\le X\\m\ \mathrm{odd}}}\mu^2(m)
=\frac4{\pi^2}X+O(\sqrt X).
\]
Proof:
\[
\sum_{m\le X,m\ odd}\mu^2(m)
=\sum_{d\le\sqrt X,d\ odd}\mu(d)
\#\{k\le X/d^2:k\ odd\}
\]
\[
=\frac X2\sum_{d\ odd}\frac{\mu(d)}{d^2}+O(\sqrt X)
=\frac X2\prod_{p\ odd}(1-p^{-2})+O(\sqrt X)
=\frac4{\pi^2}X+O(\sqrt X).
\]
Therefore
\[
\boxed{\mathcal M_{a,2}(N)\gg N.}
\tag{D2}
\]
Here `A\asymp N`, so (T-A) would require
\[
\mathcal M_{a,2}(N)=o(N/L^2),
\]
which contradicts (D2). Thus **any route that first isolates `b=2` and then tries to win by a positive second moment over `a` is structurally impossible**, independently of theorem technology.

This does not prove the original signed `b`-aggregate large; it only proves that this particular Cauchy/L2 localization destroys the cancellation one would need.

## Candidate averaging family 2: square over b

Write
\[
V_b(N)=\sum_{a\in I_b}\mu(a)\mu(N-ab),
\qquad
H(N)=\sum_b(\log b)V_b(N),
\]
where `I_b` is the exact surviving `a` interval. Cauchy gives
\[
|H(N)|^2
\le \mathcal C_B\mathcal M_B,
\quad
\mathcal C_B:=\sum_b(\log b)^2,
\quad
\mathcal M_B:=\sum_b|V_b(N)|^2.
\]
A sufficient second moment is therefore
\[
\boxed{
\mathcal M_B=o\!\left(\frac{N^2}{L^2\mathcal C_B}\right).
}
\tag{T-B}
\]
For one dyadic block, `\mathcal C_B\asymp B(\log B)^2`. If `AB\asymp N`, the trivial moment is `\ll BA^2`, so again a power-scale block needs roughly four logarithms beyond trivial.

Expansion yields
\[
\mathcal M_B
=\sum_{a_1,a_2}\mu(a_1)\mu(a_2)
\sum_b\mu(N-a_1b)\mu(N-a_2b)
\,1_{a_1,a_2\in I_b}.
\tag{E-B}
\]
Again the inner correlation has fixed common intercept `N`. This is not a standard BDH discrepancy.

There is also a positivity no-escape observation: if the `b` family contains `b=2`, then
\[
\mathcal M_B\ge |V_2(N)|^2.
\]
Thus any positive `b`-second-moment theorem as strong as (T-B) automatically supplies a strong fixed-`b=2` two-Möbius estimate. Averaging over `b` has not made the fixed-slope diagnostic disappear; it has put its square inside a positive energy.

## Candidate averaging family 3: square over selector q

Route118 writes the selector coefficient through `q=1` plus a correction band `q>R`, while Route121 proves `c_R(1)=1` and a support gap `2\le q\le R`.

Let a hypothetical exact post-Type-I decomposition be
\[
T=\sum_q c_qT_q,\qquad c_1=1,
\]
and put
\[
C_2=\sum_q|c_q|^2,\qquad E_q=\sum_q|T_q|^2.
\]
Unweighted Cauchy gives
\[
|T|^2\le C_2E_q.
\]
For this route to imply `T=o(N/L)`, it is sufficient to prove
\[
E_q=o\left(\frac{N^2}{L^2C_2}\right).
\tag{T-q}
\]
But positivity gives
\[
E_q\ge |T_1|^2.
\]
Consequently (T-q) itself implies
\[
|T_1|=o\left(\frac{N}{L\sqrt{C_2}}\right)=o(N/L).
\]
Thus a **positive q-second moment strong enough to close the exact aggregate necessarily proves the q=1 atom separately**. It cannot use signed cross-q cancellation; Cauchy has destroyed that cancellation.

This matches Route121's stronger coefficientwise fact: on every selector-retained additive share, there is no nonzero `q>1` correction at the same share. Hence no natural BDH square over `q` provides a new hard-support averaging family.

Weighted positive second moments obey the same argument after normalizing the `q=1` weight.

## Generic large-sieve calibration

For fixed `a`, the reflected variable `n=N-ab` lies in one prescribed residue class
\[
n\equiv N\pmod a.
\]
The parent maximal Möbius-BV theorem already controls these progressions up to
\[
a\le N^{1/2}L^{-B(A)}.
\]
The hard sector begins beyond that collar.

A generic additive large sieve controls energies over **all rational phases / all residue classes**, not the one prescribed residue `N (mod a)`. Projecting an arbitrary coefficient sequence of length `X` to progression classes costs the residue average. At the root scale `A\asymp\sqrt X`, the standard generic bound has the same scale as the trivial fixed-residue energy (up to logarithms); for `A\gg\sqrt X` it is worse by roughly `A^2/X`. Therefore the generic large sieve supplies no saving in the post-BV region. Arithmetic cancellation specific to Möbius would have to be inserted in a new theorem.

For the exact weighted hard block with `AB\asymp N`, the Cauchy threshold is (T-A). A generic coefficient bound of large-sieve scale cannot produce the `L^{-2}` relative saving in the weighted moment (and, on power-scale `B`, the `L^{-4}` saving relative to the trivial coefficient norm).

## Primary-source checks

### Murty--Vatwani, Proposition 3 (benchmark inherited by Route111)

Primary PDF: M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, printed p.115, Proposition 3 (citing Corollary 1 of Siebert--Wolke).

Exact source statement read from the PDF:
for every `A>0` there exists `B>0` depending on `A` such that
\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv a\pmod q}\mu(n)\right|
\ll \frac{x}{(\log x)^A}.
\]
It is maximal in `y`, maximal over **all** residues (not only primitive residues), averaged over `q`, and reaches only the classical root minus logarithms. `B` may depend on the desired fixed `A`, not on `x` otherwise. This is exactly why the parent Type-I collar is legal for fixed `N`, but it does not address the surviving large-`a` two-sign correlation.

### Motohashi 1976, Theorem 1 (benchmark)

Yoichi Motohashi, *An Induction Principle for the Generalization of Bombieri's Prime Number Theorem*, Proc. Japan Acad. 52 (1976), pp.273--275. On p.273 the equidistribution property `(C)` is a Bombieri--Vinogradov-type modulus average up to `x^{1/2}(log x)^{-B}` with maxima in `y` and reduced residue `l`; Theorem 1 states that if `f,g` have properties `(A),(B),(C)`, then `f*g` also has them. This is root-level first-moment/equidistribution architecture, not a fixed-target post-root second moment.

### Baier 2005, Theorem 1 (benchmark)

Stephan Baier, *The large sieve with sparse sets of moduli*, arXiv:math/0508417v1. Theorem 1, PDF p.4, assumes `0\le M\le Q`, `S\subset(M,M+Q]`, defines the short-AP concentration counts `A_t(u,k,l)`, and bounds
\[
\sum_{q\in S}\sum_{1\le a\le q\atop(a,q)=1}
|S(a/q)|^2
\]
by an explicit `c_1NZ` multiple of a distributional expression in those `A_t`; coefficients `a_n` are arbitrary complex numbers and `Z=\sum|a_n|^2`. The theorem averages **all reduced numerators** for every selected modulus. It has no fixed Goldbach target and no Möbius-specific cancellation. It therefore cannot be inserted as (T-A), (T-B), or (T-q) without a separate projection/cancellation argument.

### Nguyen, Theorem 3 (BDH benchmark)

David T. Nguyen, *Generalized divisor functions in arithmetic progressions: I*, J. Number Theory 227 (2021), 30--93; arXiv:2308.06839v1. Theorem 3, arXiv PDF p.7, equation (1.11): for `k\ge4`,
\[
\sum_{d\le D}\sum_{a=1\atop(a,d)=1}^{d}
\Delta(\tau_k;X,d,a)^2
\ll
(D+X^{1-1/(6(k+2))})X(\log X)^{k^2-1}.
\]
Nguyen explicitly calls it Barban--Davenport--Halberstam type. It averages both modulus `d` and **all reduced residue classes `a`**, and its arithmetic function is `\tau_k`, not Möbius. Hence it is an excellent model of the desired architecture but the wrong coefficient and wrong fiber for fixed `N mod d`.

No external theorem above is used to prove the G265 no-go lemmas; those use only exact algebra, Cauchy--Schwarz, positivity, and the elementary squarefree-count identity. The primary theorems are comparison benchmarks.

## Interim verdict

No legal BDH/large-sieve second moment closing the exact parent aggregate was found.

The sharpest reusable conclusions are:

1. the exact sufficient fixed-`N` `a`-moment threshold (T-A);
2. the exact sufficient `b`-moment threshold (T-B);
3. positive `q`-L2 strong enough for the aggregate automatically solves `q=1` and so gives no selector escape;
4. localize-`b=2` then square-`a` is rigorously impossible because its moment is `\gg N` while closure requires `o(N/L^2)` in the highly unbalanced `A\asymp N` block;
5. expanding either viable moment recreates fixed-intercept two-Möbius correlations, not a standard AP variance.

Goldbach remains open.
