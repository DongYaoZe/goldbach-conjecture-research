# G308 RESULT — signed q-dispersion pushes forward to a matched-shift fixed-N theorem

## Verdict

**Negative structural certificate plus a concrete sufficient cross-share theorem.**

Keeping the exact selector signs `c_R(q)` through a TT*/dispersion square is legal, but it does **not** by itself create a new selector-`q` averaging family. The precise obstruction is an exact convolution pushforward identity: whenever the post-squaring kernel depends only on the physical additive shares `y=qm` and `z=rn`, the full signed `(q,r)` sum recombines coefficientwise to `nu_R(y)nu_R(z)`.

Additive differencing before resolving `q` does create one genuine new variable, the share difference `h`. The resulting theorem-facing object is the matched-moving-shift correlation

\[
\boxed{
C_h(N)=\sum_y
\nu_R(y)\nu_R(y+h)
\Lambda(N-y)\Lambda(N-y-h).
}
\tag{1}
\]

No audited existing theorem controls the required average of (1) for every fixed even `N`. A precise sufficient theorem is stated below.

A second exact result quantifies why ordinary positive L2/BDH is blacklisted: after expanding `Lambda`, the interval `N/3<d<N/2` is the pure `k=2` wedge and its positive energy is already `>>N/log N`. Cauchy in `d` therefore has intrinsic scale `>>N/sqrt(log N)`, too large for the target `o(N/log N)`.

Goldbach remains open.

## Averaging source

The only genuinely new averaging variable produced by the tested architecture is

\[
\boxed{h=z-y,}
\]

the difference of two additive shares.

The selector indices `q,r` are retained with their exact signs throughout the square, but they are representation variables for the physical shares. They disappear by exact convolution pushforward once the kernel is expressed in `(y,z)`.

Start from Route116/118:

\[
\mathcal P_R(N)=\sum_{y<N}\nu_R(y)\Lambda(N-y),
\qquad
\nu_R=c_R*\mu.
\tag{2}
\]

For any finite kernel `K(y,z)`, one has the exact identity

\[
\boxed{
\sum_{q,m,r,n}
 c_R(q)\mu(m)c_R(r)\mu(n)K(qm,rn)
=
\sum_{y,z}\nu_R(y)\nu_R(z)K(y,z).
}
\tag{3}
\]

Indeed, after grouping by `y=qm`, the coefficient is

\[
\sum_{q\mid y}c_R(q)\mu(y/q)=\nu_R(y),
\]

and similarly for `z`.

For `z=y+h`, (3) gives

\[
\boxed{
\sum_{q\mid y,r\mid y+h}
 c_R(q)c_R(r)\mu(y/q)\mu((y+h)/r)
=
u_R(y)\nu_R(y+h).
}
\tag{4}
\]

Thus a signed cross-`q` TT* whose transformed kernel is share-only has not found extra cancellation; it has exactly reconstructed the selector on each share. On selector-retained pairs, Route121 makes this even sharper: all nonzero `q>1,r>1` correction divisors are absent, so the coefficient in (4) is literally the `q=r=1` atom.

`outputs/G308/checker.py` verifies (3)--(4), the linear selector convolution, and the retained-share atom property for several small exact ranges.

## Fixed-N audit

The target `N` is never averaged.

After differencing, put `n=N-y-h`. Then (1) becomes

\[
\boxed{
C_h(N)=\sum_n
\Lambda(n)\Lambda(n+h)
\nu_R(N-n-h)\nu_R(N-n).
}
\tag{5}
\]

The same running shift `h` moves both the prime pair and the reflected selector/Mobius pair. This is why ordinary averaged prime-pair theorems and ordinary averaged Chowla/shifted-prime theorems do not separately imply the needed estimate: the two moving systems are diagonally coupled at one fixed reflection point `N`.

Route118's `q`-dependent Type-I survivor cutoff does not evade (3). The deleted Type-I piece and high-`q` tail are already arbitrary-log negligible in the full signed aggregate. They may be restored before squaring with spare logarithmic order: if `S=S_surv+E`, `E<<N L^{-A}` and trivially `|S|+|S_surv|<<N L^C`, then

\[
|S|^2-|S_{\rm surv}|^2
=O(N^2L^{C-A})+O(N^2L^{-2A}).
\tag{6}
\]

So the already-paid cutoff cannot be counted as a new selector cancellation source.

## Quantitative ledger

Write `L=log N` and

\[
a_N(y)=\nu_R(y)\Lambda(N-y)1_{1\le y<N}.
\]

The elementary Fejer/van der Corput inequality gives, for `1<=H<=N`,

\[
\left|\sum_y a_N(y)\right|^2
\le \frac{N+H}{H}
\left(
\sum_y|a_N(y)|^2
+2\sum_{1\le h<H}\left(1-\frac hH\right)|C_h(N)|
\right).
\tag{7}
\]

Since `|Lambda(n)|<=L`,

\[
\sum_y|a_N(y)|^2\le NL^2.
\tag{8}
\]

### Concrete sufficient theorem S308

It would suffice to prove that for some fixed `delta>0` and some fixed

\[
K\ge4+2\delta,
\qquad H=L^K,
\]

uniformly for **every** sufficiently large even `N`,

\[
\boxed{
\sum_{1\le h<H}
\left|
\sum_y
\Lambda(N-y)\Lambda(N-y-h)
\sum_{q\mid y,r\mid y+h}
 c_R(q)c_R(r)\mu(y/q)\mu((y+h)/r)
\right|
\ll \frac{NH}{L^{2+2\delta}}.
}
\tag{9}
\]

By (4), this is equivalently the matched-shift estimate

\[
\sum_{h<H}|C_h(N)|\ll NH/L^{2+2\delta}.
\tag{10}
\]

Substituting (8),(10) into (7) yields

\[
|\mathcal P_R(N)|^2
\ll \frac{N^2L^2}{H}+\frac{N^2}{L^{2+2\delta}}
\ll \frac{N^2}{L^{2+2\delta}},
\]

hence

\[
\boxed{\mathcal P_R(N)\ll N/L^{1+\delta}=o(N/L).}
\tag{11}
\]

This theorem is deliberately **not** required to be stable under `q` localization. It estimates the one exact signed cross-share aggregate and therefore respects Route121/126's no-free-lunch rule.

A signed Fejer-weighted estimate for the sum of `C_h`, instead of the absolute average in (10), would be an even weaker sufficient premise if it gives the same bracket bound in (7).

### Exact positive-L2 obstruction

Expanding `Lambda=mu*log`,

\[
\mathcal P_R(N)=\sum_{dk+y=N}\mu(d)\nu_R(y)\log k.
\tag{12}
\]

Define

\[
T_d=\sum_{k\ge2,dk<N}(\log k)\nu_R(N-dk).
\]

On

\[
N/3<d<N/2,
\]
only `k=2` is possible, so exactly

\[
\boxed{T_d=(\log2)\nu_R(N-2d).}
\tag{13}
\]

For every prime `R<p<N/6`, take `d=N/2-p`. Then `N-2d=2p`, `s_R(2p)=2<=R`, and `nu_R(2p)=1`. The elementary Chebyshev lower bound `pi(x)>>x/log x` therefore gives

\[
\boxed{
\sum_{N/3<d<N/2}|T_d|^2\gg N/L.
}
\tag{14}
\]

There are also `>>N` squarefree `d` in this interval, hence

\[
\sum_{N/3<d<N/2}|\mu(d)|^2\gg N.
\tag{15}
\]

Consequently the ordinary Cauchy right-hand side on this wedge is itself

\[
\boxed{
\|\mu\|_2\|T\|_2\gg N/\sqrt L,
}
\tag{16}
\]

whereas the desired theorem scale is `o(N/L)`. Equivalently, a Cauchy-first proof would require the positive energy to be `o(N/L^2)`, contradicting the exact lower bound (14).

This is a no-go for **positive quadraticization**, not a lower bound for the signed original sum. The missing cancellation is precisely the `mu(d)` sign that Cauchy discarded.

## Primary-source ledger

No external theorem is used to prove identities (3)--(16); those are algebraic/elementary deductions from the parent selector identity. The following primary sources were audited as possible closures and are theorem near-misses.

### Fouvry--Radziwill

E. Fouvry and M. Radziwill, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672. Primary TeX inspected locally at `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`.

- **Corollary 1.1** (`cor:Main` in the TeX): divisor-bounded convolution coefficients, one Siegel--Walfisz sequence; average of absolute AP errors over genuine moduli `q~Q`. In the strongest unbalanced range it reaches `Q<=x^{1/2+1/66-epsilon}` subject to its displayed length condition. The fixed residue parameter satisfies, in the first two alternatives, `1<=|a|<=x/12` and the modulus sum is over `(q,a)=1`.
- **Section “Preparation of the dispersion”, equation `(Cauchy)`**: for each AP modulus the proof chooses a unit phase `c_q` with `c_qE_q=|E_q|`, then applies Cauchy in the long convolution variable. The resulting `W(Q)` genuinely retains cross-modulus phases through the square.

This does not apply to G308. Route118's `q` is a dilation, not the AP modulus; the actual modulus is `d/(d,q)`. Treating `nu_R=c_R*mu` as the input convolution instead would require residue `N mod d`, with an adversarial, modulus-dependent representative and possible nonprimitive gcd layers; the hard modulus range is also much longer than the theorem's distribution range, and no required Siegel--Walfisz property for the selector factor has been proved. A final ordinary Cauchy in `d` would additionally hit (14)--(16).

### Lichtman

J. D. Lichtman, *Averages of the Mobius Function on Shifted Primes*, Quarterly Journal of Mathematics **73** (2022), 729--757, DOI 10.1093/qmath/haab054; arXiv:2009.08969.

- **Theorem 1.1:** averages `|sum_{p<=X}mu(p+h)|` over shifts `h`; qualitative cancellation once `log H/loglog X -> infinity`, and a logarithmic quantitative saving for `H=X^theta`.
- **Theorem 1.3:** averages Mobius shifts `h_1,...,h_m`, while the von Mangoldt offsets `a_1,...,a_k` are a **fixed tuple**.
- **Theorem 6.2:** for `(log X)^{40A}<H<X`, averages products of shifted Mobius against a single function `G(n)` satisfying the stated L2 growth; `G` is fixed independently of the averaged shifts.

In (5), choosing `G` to contain `Lambda(n)Lambda(n+h)` would make `G` depend on the same averaged shift. Theorem 1.3 likewise does not permit the prime offset to move diagonally with the Mobius shift. Primitive/nonprimitive AP residues are not the issue here; the mismatch is the moving-shift quantifier.

### Matomaki--Radziwill--Tao

K. Matomaki, M. Radziwill and T. Tao, *Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges*, arXiv:1707.01315.

- **Theorem 1.3 (Averaged correlations):** with `sigma=8/33`, for `X^{sigma+epsilon}<=H<=X^{1-epsilon}`, proves the expected prime-pair/divisor correlations for all but `O(H log^{-A}X)` shifts in the stated interval; its Goldbach part is for all but that many targets `N` in `[X,X+H]`.

This theorem can average the moving pair `Lambda(n)Lambda(n+h)` but supplies no simultaneous reflected Mobius/selector pair at the same shift. Its Goldbach alternative averages the target itself and therefore cannot be specialized to every fixed adversarial `N`.

The audited literature therefore controls the two halves of (5) separately, not their matched diagonal coupling.

## Reusable statements

### Reusable no-go: selector-q pushforward

Let `nu=c*mu`. Any signed quadratic/TT* form in indices `(q,m)` and `(r,n)` whose kernel depends on those indices only through `qm` and `rn` is exactly the corresponding quadratic form in `nu` on the physical shares. In particular, for Route118, preserving `c_R(q)c_R(r)` through such a square does not provide an additional selector-modulus averaging dimension.

This statement is localization-free and exact.

### Reusable no-go: positive d-energy

For the reflected selector face, after `Lambda=mu*log`, the wedge `N/3<d<N/2` has exactly `k=2` and positive energy `>>N/log N`. Hence any route that loses the `mu(d)` sign by ordinary Cauchy/positive BDH before obtaining cancellation cannot reach `o(N/log N)`.

### Reusable sufficient theorem

A fixed-target matched-moving-shift theorem of the form (9), with `H=log^K N`, `K>=4+2delta`, immediately closes the reflected selector face by van der Corput. The theorem need only handle the **one exact signed aggregate**; it need not be uniform under `q`, `k`, or slope localizers.

This is the clean H3 continuation suggested by G308.

## Goldbach

**OPEN.** G308 identifies the precise collapse of share-only signed `q` dispersion, rules out positive `d`-L2 quantitatively, and reduces the viable cross-share strategy to the new fixed-`N` matched-moving-shift theorem (9). That theorem is not currently proved by the audited tools.
