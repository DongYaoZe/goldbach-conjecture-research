# G308 TRACE — cross-share dispersion for the exact signed selector aggregate

Date: 2026-08-30
Durable child: `goldbach-g308-260830`
Logical session: `s_1c2abca77e277ed939f1c41a`
Role: research

## 0. Scope and discipline

- Read `tasks/G308.md` and `00_RESEARCH_PROTOCOL.md` first.
- Read parent Routes116–126 independently. No sibling RESULT/TRACE file was opened.
- Fixed even target `N` remains fixed throughout.
- No ordinary `q`/slope localization is used to manufacture an estimate.
- No Lean/lake command and no push is used.
- All project writes are confined to `outputs/G308`.

Write `L=log N` and

\[
R=\exp((\log\log(3N))^3),\qquad
\nu_R(n)=\mu(n)1_{s_R(n)\le R}.
\]

Route118 gives the exact selector compression

\[
\nu_R=c_R*\mu,
\qquad
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\ s\le R}\mu(s),
\tag{0.1}
\]

and Route116 reduces the reflected centered face to

\[
\mathcal P_R(N)=\sum_{y<N}\nu_R(y)\Lambda(N-y).
\tag{0.2}
\]

Equivalently,

\[
\mathcal P_R(N)=\sum_q c_R(q)
\sum_{qm<N}\mu(m)\Lambda(N-qm).
\tag{0.3}
\]

The purpose of G308 is to test whether the signs `c_R(q)` survive a cross-share squaring/differencing step in a way that creates a genuinely new averaging family.

## 1. Exact signed pushforward lemma

The first calculation is completely general.

### Lemma 1 (quadratic convolution pushforward)

Let `c,u` be finitely supported sequences and put `v=c*u`. For any finite kernel `K(y,z)`,

\[
\boxed{
\sum_{q,m}\sum_{r,n}
 c(q)u(m)\overline{c(r)u(n)}K(qm,rn)
=
\sum_{y,z}v(y)\overline{v(z)}K(y,z).
}
\tag{1.1}
\]

Proof: group the left side first by `y=qm` and `z=rn`; its coefficient is

\[
\left(\sum_{q\mid y}c(q)u(y/q)\right)
\overline{\left(\sum_{r\mid z}c(r)u(z/r)\right)}=v(y)\overline{v(z)}.
\]

For `c=c_R`, `u=mu`, `v=nu_R`, this becomes

\[
\boxed{
\sum_{q\mid y}\sum_{r\mid z}
 c_R(q)c_R(r)\mu(y/q)\mu(z/r)
=\nu_R(y)\nu_R(z).
}
\tag{1.2}
\]

Thus **any** TT*/dispersion transformation which preserves all selector signs but whose final kernel depends only on the physical additive shares `y=qm`, `z=rn` has no remaining selector-`q` degree of freedom. The `q,r` signs have already done exactly one job: they reconstruct `nu_R`.

This is stronger than merely observing the `q=1` support gap. It identifies the precise point at which a signed cross-`q` quadratic form ceases to be a new family.

### Shift specialization

Taking `z=y+h` gives

\[
\boxed{
\sum_{q\mid y}\sum_{r\mid y+h}
 c_R(q)c_R(r)\mu(y/q)\mu((y+h)/r)
=
u_R(y)\nu_R(y+h).
}
\tag{1.3}
\]

On a retained-retained pair, `s_R(y),s_R(y+h)<=R`, Route121 implies that every nonzero correction divisor `q>1` or `r>1` is absent. Consequently the left side of (1.3) is literally its `q=r=1` term there.

This does not rule out cancellation between retained and excluded shares globally. It does show that a share-only cross-`q` kernel cannot attribute any new same-pair cancellation to the correction band.

## 2. Finite exact checker

`outputs/G308/checker.py` independently checks for `R=3,5,7,10` that

1. `sum_{q|y} c_R(q) mu(y/q)=nu_R(y)` for `y<=100`;
2. on retained shares all nonzero `q>1` divisor coefficients vanish;
3. the quadratic identity (1.2) holds for all `y,z<=30`.

Execution returned

`PASS: linear selector, retained atom, and quadratic pushforward checks`.

This finite check is evidence only; Lemma 1 is proved algebraically for all finite supports.

## 3. Restoring the Type-I piece before squaring

Route118's theorem-facing survivor contains a `q`-dependent indicator

\[
1_{d/(d,q)>\sqrt{N/q}/L^B},
\]
so the survivor alone is not a share-only kernel and (1.1) cannot be applied literally to it.

This is not a useful escape hatch. For every requested logarithmic order, Route118 already proves that the removed actual-modulus Type-I piece and high-`q` tail are `O(NL^{-A})` in the **full signed aggregate**. Before a quadratic argument one may restore them with spare logarithmic order. Indeed, if

\[
S=S_{\rm surv}+E,\qquad |E|\ll NL^{-A},
\]
while trivially `|S|+|S_surv| << N L^C`, then

\[
|S|^2-|S_{\rm surv}|^2
=O(N^2L^{C-A})+O(N^2L^{-2A}).
\tag{3.1}
\]

Choosing `A` after the desired final logarithmic saving makes (3.1) negligible. Therefore a successful G308 mechanism cannot count the already-paid Type-I cutoff itself as its new `q`-oscillation resource. The honest object to square is the restored full signed selector aggregate, for which (1.1) applies.

## 4. Differencing before q-resolution

Set

\[
a_N(y):=\nu_R(y)\Lambda(N-y)1_{1\le y<N}.
\tag{4.1}
\]

Then `P_R(N)=sum_y a_N(y)`. Additive-share differencing gives the correlation

\[
C_h(N):=
\sum_y
\nu_R(y)\nu_R(y+h)
\Lambda(N-y)\Lambda(N-y-h).
\tag{4.2}
\]

If `nu_R` is left unresolved until after differencing, the same correlation is

\[
\boxed{
C_h(N)=\sum_y\Lambda(N-y)\Lambda(N-y-h)
\sum_{q\mid y,r\mid y+h}
 c_R(q)c_R(r)\mu(y/q)\mu((y+h)/r).
}
\tag{4.3}
\]

Equation (1.3) proves that differencing has not created a hidden `q`-average. It has created a **genuine new averaging variable `h`**, but the selector variables push forward exactly to the physical-share correlation (4.2).

After putting `n=N-y-h`, the inner geometry is

\[
C_h(N)=\sum_n
\Lambda(n)\Lambda(n+h)
\nu_R(N-n-h)\nu_R(N-n).
\tag{4.4}
\]

Thus the same running shift `h` simultaneously moves the prime pair and the reflected selector/Mobius pair. This matched-moving-shift geometry is the exact new theorem interface.

## 5. Exact van der Corput sufficient scale

For any sequence supported on an interval of length at most `N`, the elementary Fejer/van der Corput identity and Cauchy give, for `1<=H<=N`,

\[
\left|\sum_y a_y\right|^2
\le \frac{N+H}{H}
\left(
\sum_y|a_y|^2
+2\sum_{1\le h<H}\left(1-\frac hH\right)
\left|\sum_y a_{y+h}\overline{a_y}\right|
\right).
\tag{5.1}
\]

For (4.1), `|Lambda|<=L`, hence

\[
\sum_y|a_N(y)|^2\le NL^2.
\tag{5.2}
\]

Therefore the following fixed-target theorem would suffice.

### Sufficient theorem S308

There exist fixed `delta>0` and `K>=4+2delta` such that, with `H=L^K`, uniformly for every sufficiently large even fixed `N`,

\[
\boxed{
\sum_{1\le h<H}|C_h(N)|
\ll \frac{NH}{L^{2+2\delta}}.
}
\tag{5.3}
\]

Equivalently one may write every `C_h` using the full signed double selector sum (4.3); no `q` localization is allowed or needed.

Substituting (5.2)–(5.3) into (5.1) yields

\[
|\mathcal P_R(N)|^2
\ll \frac{N^2L^2}{H}+rac{N^2}{L^{2+2\delta}}
\ll \frac{N^2}{L^{2+2\delta}},
\]
so

\[
\boxed{\mathcal P_R(N)\ll N/L^{1+\delta}=o(N/L).}
\tag{5.4}
\]

A weaker signed Fejer average, rather than the absolute sum in (5.3), would also suffice if it gives the same bracket bound. The absolute formulation is recorded because it is a clean theorem interface.

Crucially, (5.3) keeps `N` fixed. The only new averaging variable is the additive-share difference `h`; `q,r` remain signed auxiliary representations inside each `C_h`.

## 6. Why positive d-L2 is quantitatively blacklisted, not just stylistically bad

Expand `Lambda=mu*log` in (0.2):

\[
\mathcal P_R(N)=
\sum_{dk+y=N}\mu(d)\nu_R(y)\log k.
\tag{6.1}
\]

Define

\[
T_d:=\sum_{k\ge2,\ dk<N}(\log k)\nu_R(N-dk).
\tag{6.2}
\]

Then `P_R(N)=sum_d mu(d)T_d`. On the interval

\[
I=(N/3,N/2),
\]
there is **exactly one possible `k`**, namely `k=2`. Hence

\[
\boxed{T_d=(\log2)\nu_R(N-2d)\qquad(d\in I).}
\tag{6.3}
\]

For every prime `p` with `R<p<N/6`, take `d=N/2-p`. Then `d in I`, `N-2d=2p`, and

\[
s_R(2p)=2\le R,\qquad \nu_R(2p)=\mu(2p)=1.
\]

Therefore

\[
\sum_{d\in I}|T_d|^2
\ge (\log2)^2(\pi(N/6)-\pi(R))
\gg N/L.
\tag{6.4}
\]

The final lower bound needs only the elementary Chebyshev estimate `pi(x)>>x/log x`. One self-contained proof is: `binom(2n,n)>=4^n/(2n+1)`, while Legendre's formula gives `v_p binom(2n,n)<=log(2n)/log p`; hence `log binom(2n,n)<=pi(2n)log(2n)` and the claim follows. Since `R=N^{o(1)}`, `pi(R)<=R=o(N/L)`.

Also the number of squarefree integers in `I` is `>>N`: the nonsquarefree count is at most

\[
\sum_{p\le\sqrt N}(N/(6p^2)+1)
\le (N/6)\sum_{n\ge2}n^{-2}+o(N)<N/9+o(N),
\]
whereas `|I|=N/6+O(1)`. Thus

\[
\sum_{d\in I}|\mu(d)|^2\gg N.
\tag{6.5}
\]

If one applies ordinary Cauchy in `d`, its right-hand side on this wedge is

\[
\left(\sum_{d\in I}|\mu(d)|^2\right)^{1/2}
\left(\sum_{d\in I}|T_d|^2\right)^{1/2}
\gg N/\sqrt L.
\tag{6.6}
\]

This is larger than the required `o(N/L)` by a factor of order `sqrt L`. In fact, to prove the target by this Cauchy step one would need the positive energy to be `o(N/L^2)`, while (6.4) shows its actual value is already `>>N/L`.

This is a rigorous **methodological no-go** for positive `d`-L2/BDH closure. It is not a lower bound for the original signed `d`-sum: cancellation in `mu(d)` may still occur, but a positive energy theorem has discarded exactly that sign.

The same observation applies to a coefficient-blind signed-operator proposal if its norm estimate first replaces the `d` coefficient by an L2 norm. Any successful operator theorem must keep the `mu(d)` sign inside the theorem-facing bilinear form. On the `k=2` wedge this is precisely the fixed-target two-sign correlation

\[
(\log2)\sum_{N/3<d<N/2}\mu(d)\nu_R(N-2d),
\tag{6.7}
\]
so the hard atom has merely been renamed.

## 7. Reciprocity test

In the four-variable equation

\[
dk+qm=N,
\tag{7.1}
\]
`q` is a dilation, not a modulus. Solving for `m` after `d,q` are fixed produces the actual progression modulus `d/(d,q)`, exactly the Route118 geometry. Thus ordinary reciprocity does not turn the selector index itself into an independent long modulus family.

Poisson in `k` is obstructed by the rough coefficient `mu(m)` after solving (7.1); Poisson in `m` is obstructed symmetrically unless one first introduces a smooth factor. The logarithmic lift of a Mobius factor does create such a smooth variable, but this is the Route125/Bettin--Chandee architecture. Its theorem-facing L2 norms are coefficient-blind with respect to the special `c_R` signs and it supplies the already-known Route125 off-zero polygon, not a new H3 cross-share mechanism.

More abstractly: if a reciprocity/Poisson transformation is exact and, after summing all zero/off-zero modes, its kernel is a function only of the physical shares, Lemma 1 forces complete recombination to `nu_R(y)nu_R(z)`. A genuine improvement would therefore have to prove a nontrivial estimate for a transformed component before recombination while controlling its complementary modes separately. No such new component was found in G308.

## 8. Primary-source audit: Fouvry--Radziwill dispersion

Primary source inspected directly:

E. Fouvry and M. Radziwill, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672, local TeX `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`.

- Main introductory dispersion statement: Corollary 1.1 (`cor:Main` in source). It sums **absolute** progression errors over moduli `q~Q`; `alpha,beta` are divisor bounded and one sequence is Siegel--Walfisz. The strongest unbalanced range reaches `Q<=x^{1/2+1/66-epsilon}` under the displayed short-factor condition. The residue parameter `a` is fixed and constrained, in the first two cases, by `1<=|a|<=x/12`.
- Exact sign/squaring mechanism: Section `Preparation of the dispersion`, equation labelled `(Cauchy)`. For each modulus `q`, the paper chooses a unit complex number `c_q` so `c_q E_q=|E_q|`, then applies Cauchy in the long convolution variable and obtains the positive quadratic form `W(Q)-2 Re V(Q)+U(Q)`. In particular, their `W(Q)` retains cross-modulus phases `c_{q_1}\bar c_{q_2}` through the square.

This source is important conceptually because it confirms that “keeping `q` signs through squaring” is legal and standard when `q` is genuinely the AP modulus. It does **not** map to G308:

1. Route118's selector `q` is a dilation in `qm`, not the AP modulus; the actual modulus after solving is `d/(d,q)`.
2. Trying instead to view `nu_R=c_R*mu` as the convolution sequence puts the hard residue at `N (mod d)`. Fouvry--Radziwill's theorem assumes a fixed small representative `a` (and `(a,d)=1` in its modulus sum), whereas the adversarial Goldbach target is `a=N`; replacing it by `N mod d` makes the representative modulus-dependent.
3. Hard `d` ranges can be of order `N`, outside the theorem's distribution range relative to the physical share.
4. The selector factor `c_R` has not been proved to satisfy the required Siegel--Walfisz condition in the needed orientation.
5. Most decisively, a final ordinary Cauchy in the `d` coefficient encounters the exact energy obstruction (6.4).

Thus Fouvry--Radziwill is a theorem near-miss, not an input to a positive G308 estimate.

## 9. Primary-source audit: averaged shift theorems

Two primary sources were checked because (4.4) suggests averaging in the new shift `h`.

### Lichtman

Jared Duker Lichtman, *Averages of the Möbius Function on Shifted Primes*, Quarterly Journal of Mathematics 73 (2022), 729--757, DOI 10.1093/qmath/haab054; arXiv:2009.08969.

- Theorem 1.1 averages `|sum_{p<=X} mu(p+h)|` over `h<=H`; qualitative cancellation holds when `log H/loglog X -> infinity`, and a quantitative logarithmic saving is given for `H=X^theta`.
- Theorem 1.3 assumes a **fixed** prime-offset tuple `A={a_1,...,a_k}` and averages Möbius shifts `h_1,...,h_m<=H` in
  `sum_n prod_j mu(n+h_j) prod_i Lambda(n+a_i)`.
- Theorem 6.2 is the technical form: for `(log X)^{40A}<H<X`, a function `G(n)` with the stated L2 growth is held fixed while the Möbius shifts are averaged.

The G308 correlation (4.4) is outside these interfaces: the same running `h` occurs in both `Lambda(n)Lambda(n+h)` and the reflected two-selector/Mobius pair. Taking Lichtman's `G(n)` to include `Lambda(n)Lambda(n+h)` would make `G` depend on the averaged shift, contrary to Theorem 6.2; Theorem 1.3 allows fixed prime shifts, not this matched moving diagonal.

### Matomaki--Radziwill--Tao

Kaisa Matomaki, Maksym Radziwill and Terence Tao, *Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges*, arXiv:1707.01315.

Theorem 1.3 (`Averaged correlations`) proves the expected prime-pair/divisor correlations for almost all shifts in intervals of length

\[
H\ge X^{8/33+\varepsilon},
\]
with arbitrary logarithmic exceptional-set saving, and its Goldbach part is an almost-all-`N` statement in an interval `[X,X+H]`.

This theorem can average the moving prime pair `Lambda(n)Lambda(n+h)`, but it supplies no simultaneous matched Mobius/selector pair at the **same** `h`. Its Goldbach alternative averages the target `N`, which is forbidden here. It therefore does not imply (5.3).

The two audited shift theories control different halves of (4.4); neither controls their diagonal coupling at every fixed target.

## 10. Classification and first exact obstruction

- Lemma 1 / equations (1.1)--(1.3): **proved_lemma**.
- Restoration before quadraticization, equation (3.1): **proved_lemma**, conditional only on the already-certified Route118 arbitrary-log error bounds.
- Differenced matched-shift formula (4.2)--(4.4): **proved_lemma**.
- Sufficient theorem S308 and implication (5.4): **proved implication / open theorem premise**.
- Positive `d`-L2 obstruction (6.3)--(6.6): **proved_lemma / negative method certificate**.
- Fouvry--Radziwill mapping: **literature theorem near-miss**.
- Lichtman and Matomaki--Radziwill--Tao mapping: **literature theorem near-misses**.
- A theorem of the strength (5.3): **open**.
- Goldbach: **OPEN**.

The first exact obstruction to the requested “signed cross-q dispersion” is therefore:

\[
\boxed{
\text{once the squared kernel is a function of physical shares, the entire signed }(q,r)
\text{ family pushes forward exactly to }\nu_R(y)\nu_R(z).
}
\]

The only genuinely new averaging source exposed by differencing is `h`, and current audited theorems do not handle the matched-moving-shift fixed-`N` correlation (4.4) at the sufficient scale (5.3).
