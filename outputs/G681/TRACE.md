# G681 TRACE — direct cleaned H4 growing-affine aggregate attack

Date: 2026-08-31  
Durable child: `goldbach-g681-260831`  
Logical session: `s_ba6f9c96efc91c4e9bd979d1`

## 0. Task fence

G681 attacks only the cleaned H4 hard core after hostile-certified Route326. The target is a fixed negative power of `L=log N` relative to the natural H4 mean-square scale; no whole-H4 closure is assumed.

Hard constraints observed throughout:

- fixed adversarial even target `N`;
- no target averaging;
- retain all physical Möbius, kappa/root-number, one-count and Fourier-overlap structure;
- no sign is reused after a positive norm;
- only `outputs/G681` is written;
- no Lean/lake and no push.

Read project protocol and the following structural inputs:

- Route326, hostile-certified target-sieved Möbius BV ratio deletion;
- Route287, hostile-certified target-gcd descent;
- Route302, hostile-certified integrated `h_tau(1)` deletion;
- Route308, maintained linked four-Möbius H4 target;
- Route321 and G659, as comparison targets only after reconstructing the incidence geometry;
- G647 for the exact physical Fourier-overlap kernel.

## 1. Provenance hashes

Project inputs:

```text
c7a2af0eec1a258f5303c278f8f6f4dd34a7a4739999321e4502f260906922c9  Route326
dccb9b6be0a7a388bc705dc5f7a994d015877acdf9842264e341b52304e6aab5  Route287
de9160f8ab8fc9f9a622afbbfa88154ec71ffa5af5daa20e6b7ff6095f89a17d  Route302
8ead1d883b3b8ddd7129231cf0c19282ce5e20d2ad7034127d469ce603852530  Route308
4a56d15bdda2f08c20f0d47dc9be529c2a6b3a38c116e38ed0a0a17f781b3c94  Route321
0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b  G647 RESULT
1d590c75a93787422b729dfaa9ad00300eaaf3a4b6b076cce6d5898d3e9ac966  G659 RESULT
```

Primary/current source archives directly inspected:

```text
9dbf542383507343814acda2b4dccb19d81cf6ea77f58c54a5767e807f843eb3  Guo, arXiv:2608.23500v3 source
d626f155f9ba59f7db84ce44380270f8f4bba8437c5a355fe7cbb0e5906337f7  Tao--Teräväinen, arXiv:2512.01739v2 source
```

Menon, *Improved Bounds for Multiplicative Functions in Almost All Short Intervals*, arXiv:2607.15574v1, was also inspected at the current arXiv source/HTML theorem statement. No withdrawn/corrected theorem is used positively in G681.

## 2. Exact cleaned H4 packet

After Route287 descent, one hard state has

\[
kE+an=c_2,
\qquad (a,c_2)=1,
\]

with inherited nonzero Möbius support and primitive masks. Route326 has already deleted every state satisfying its target-sieved BV ratio gate; G681 works only on the complement.

For one fixed hard `(d,e)` state, write

\[
K_0:=K/e,
\qquad
E_t=E_*+at,
\qquad
n_t=n_*-kt,
\]

with

\[
k\asymp K_0,
\qquad
T\asymp Y/(dK).
\]

Every populated endpoint satisfies the exact equation

\[
kE_t+an_t=c_2.
\tag{2.1}
\]

On nonzero Möbius support the endpoint variables are squarefree. The inherited primitive masks give in particular

\[
(a,E_t)=1,\qquad (E_t,c_2)=1,\qquad (n_t,c_2)=1,\qquad (k,n_t)=1.
\tag{2.2}
\]

The last relation follows directly: a common prime of `k,n_t` would divide `c_2` by (2.1), contradicting `(n_t,c_2)=1`.

Tau-Plancherel produces the exact off-diagonal arithmetic sign

\[
\mu(E_t)\mu(E_{t+r})\mu(n_t)\mu(n_{t+r})
\tag{2.3}
\]

coupled to the physical kernel

\[
\mathcal K_{k,t,r}
=
W_t\overline{W_{t+r}}
\int_{I_\tau}
\widehat F_{m_t}(\tau)
\overline{\widehat F_{m_{t+r}}(\tau)}
 e^{i\tau(z_t-z_{t+r})}\,d\tau.
\tag{2.4}
\]

All kappa/root-number/localizer factors remain inside the actual physical endpoint weights and hence inside `W`/`K`; G681 never replaces them by a new free sign sequence.

The natural mean-square scale is

\[
\boxed{
\mathfrak S_{d,e}=K_0T^2=Y^2/(d^2eK).
}
\tag{2.5}
\]

## 3. Independent reconstruction of the Route321/G659 incidence cleaning

Put

\[
E=E_t,\quad E'=E_{t+r}=E+ar,
\]

\[
n=n_t,\quad n'=n_{t+r}=n-kr.
\]

Then

\[
\boxed{En'-E'n=-c_2r.}
\tag{3.1}
\]

This follows by substituting the two endpoint equations; no result from G659 is needed.

### 3.1 Small nonzero determinant / shift

For `0<R<=T`, the number of tuples `(k,t,r)` with `0<|r|<=R` is

\[
\ll K_0TR
\]

up to the already legal fixed logarithmic one-count/localizer budget. Relative to (2.5), the ratio is `R/T`. Therefore, for any requested `A`, taking a sufficiently large fixed `B=B(A)` gives

\[
0<|r|\le TL^{-B}
\quad\Longrightarrow\quad
O_A(\mathfrak S_{d,e}L^{-A}).
\tag{3.2}
\]

No Möbius sign is spent.

### 3.2 Same-side gcd `(E,E')`

Let `g=(E,E')`. Since `E'=E+ar`, one has `g|ar`; by `(a,E)=1`, also `(g,a)=1`, hence

\[
\boxed{(E,E')\mid r.}
\tag{3.3}
\]

For a fixed `g`, `r` occupies one residue `0 mod g`, while `E_*+at≡0 mod g` fixes one `t` residue because `a` is a unit modulo `g`. Thus the number of `(t,r)` with `g|(E,E')` is

\[
\ll (T/g+1)^2.
\]

Summing `g>=G` and restoring `k` gives

\[
\ll K_0\left(T^2/G+T\log(2T)ight).
\tag{3.4}
\]

The maintained H4 hard fibre `T` is macroscopic, so the second term is fixed-power below `K_0T^2`. Taking `G=L^B` deletes arbitrary logarithmic powers.

### 3.3 Same-side gcd `(n,n')`

Let `g=(n,n')`. Since `n'=n-kr`, `g|kr`; `(k,n)=1` implies `(g,k)=1`, hence

\[
\boxed{(n,n')\mid r.}
\tag{3.5}
\]

For fixed `k,g`, `n_*-kt≡0 mod g` fixes one `t` residue and `r≡0 mod g`. The same estimate (3.4) follows.

Thus, independently of G659, the cleaned hard core may impose

\[
|r|\ge TL^{-B},\qquad
(E,E'),(n,n')\le L^B.
\tag{3.6}
\]

Only after deriving (3.2)--(3.6) was the G659/Route321 statement used for comparison; the results agree.

## 4. New G681 deletion: logarithmically large cross gcds

The new point is that the two cross gcds also satisfy two simultaneous congruence conditions.

Define

\[
u=(E,n'),\qquad v=(E',n).
\tag{4.1}
\]

### 4.1 Cross congruence for `u`

Using `n'=n-kr`,

\[
kE+an'=c_2-akr.
\]

Therefore

\[
\boxed{u\mid c_2-akr.}
\tag{4.2}
\]

Because `u|E`, (2.2) gives `(u,a c_2)=1`. Also `(u,k)=1`: if a prime `p|u,k`, then `p|E`, `p|n'`, and `p|kr`; hence `p|n`; the endpoint equation would force `p|c_2`, contradicting `(E,c_2)=1`.

Consequently

\[
\boxed{(u,ak c_2)=1.}
\tag{4.3}
\]

For every divisor `g|u`, fixed `k,g` force simultaneously

\[
E_*+at\equiv0\pmod g,
\]

\[
akr\equiv c_2\pmod g,
\tag{4.4}
\]

and both residues are unique modulo `g`.

### 4.2 Cross congruence for `v`

Similarly

\[
kE'+an=c_2+akr,
\]

so

\[
\boxed{v\mid c_2+akr,\qquad (v,ak c_2)=1.}
\tag{4.5}
\]

Every `g|v` fixes one residue for `t` through `E'=E_*+a(t+r)≡0 mod g` and one residue for `r` through `akr≡-c_2 mod g`.

### 4.3 Arbitrary-log incidence bound

Fix a desired cross-gcd threshold `G=L^B`. Choose a second fixed polylog threshold `P=L^C`, with `C` large enough for the requested final saving.

Because both endpoints in a cross gcd are squarefree, the cross gcd is squarefree, although the following split only needs its prime divisors.

**Large-prime case.** If `u` or `v` contains a prime `p>P` with `p<=T`, (4.4)/(4.5) leave one `t` and one `r` residue modulo `p`. Summing over such primes gives

\[
\ll K_0\sum_{p>P}(T/p+1)^2
\]

\[
\ll K_0\left(T^2/P+T\log\log(3T)+T/\log(3T)ight).
\tag{4.6}
\]

If `p>T`, fix `(k,r)`. Then `p` divides the nonzero integer

\[
c_2\mp akr=kE+an'\quad\text{or}\quad kE'+an,
\]

which is of polynomial size in the fixed H4 cell. Since `T` is a fixed positive power of `N` on the maintained hard cell, such an integer has only `O(1)` prime divisors exceeding `T`. For each such prime, the `t` congruence has at most one solution in the fibre. This costs only

\[
O(K_0T),
\tag{4.7}
\]

a diagonal/fixed-power-small amount.

**Polylog-smooth case.** Suppose instead every prime divisor of the cross gcd is at most `P`, but the gcd is at least `G`. Multiply its prime factors until the partial product first reaches `G`. The resulting divisor `g` satisfies

\[
G\le g\le GP.
\]

Union over all such integers `g`, using the two unique residues, gives

\[
K_0\sum_{G\le g\le GP}(T/g+1)^2
\]

\[
\ll K_0\left(T^2/G+T\log P+GPight).
\tag{4.8}
\]

Because `T` is macroscopic while `G,P` are fixed powers of `L`, the last two terms in (4.8) are fixed-power negligible. Choosing `B,C` large enough yields, for every requested `A`,

\[
\boxed{
(E,n')>L^B\ \text{or}\ (E',n)>L^B
\Longrightarrow
O_A(\mathfrak S_{d,e}L^{-A}).
}
\tag{4.9}
\]

This deletion is purely incidence-theoretic and is taken before any positive norm. No surviving Möbius or root-number sign is spent.

Combining with (3.6), the G681 cleaned core may impose all four off-endpoint gcd bounds

\[
\boxed{
(E,E'),\ (n,n'),\ (E,n'),\ (E',n)\le L^B.
}
\tag{4.10}
\]

The endpoint gcds `(E,n)` and `(E',n')` are inherited primitive equalities (in particular coprime on the maintained packet).

## 5. New exact compression A: cross-pair Möbius compression

Set exact cross gcds as in (4.1). Write

\[
E=uE_1,\quad n'=un_1,\qquad (E_1,n_1)=1,
\]

\[
E'=vE_2,\quad n=vn_2,\qquad (E_2,n_2)=1.
\]

Define

\[
X=\frac{En'}{u^2}=E_1n_1,
\qquad
Y=\frac{E'n}{v^2}=E_2n_2.
\tag{5.1}
\]

All physical endpoints are squarefree, so `X,Y` are squarefree. Since the common cross factor appears twice,

\[
\mu(E)\mu(n')=\mu(X),
\qquad
\mu(E')\mu(n)=\mu(Y).
\]

Therefore

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')=\mu(X)\mu(Y).
}
\tag{5.2}
\]

The determinant becomes

\[
\boxed{
u^2X-v^2Y=-c_2r.}
\tag{5.3}
\]

After (4.10), the coefficients `u^2,v^2` are only fixed powers of `L`.

Moreover, if a prime divides `(X,Y)`, it cannot divide the endpoint pairs `(E,n)` or `(E',n')` by primitive coprimality. The only remaining placements force it into `(E,E')` or `(n,n')`. Hence

\[
\boxed{(X,Y)\mid (E,E')(n,n'),}
\tag{5.4}
\]

and thus `(X,Y)<=L^{2B}` on the cleaned core.

This is an exact structural improvement, but it is not yet the cleanest formulation.

## 6. New exact compression B: the four signs are a standard-shift two-Liouville pair

Let `lambda` denote the Liouville function. On squarefree integers,

\[
\mu(m)=\lambda(m).
\]

Because `lambda` is completely multiplicative, common cross prime factors are harmless. Thus, without even extracting `u,v`,

\[
\mu(E)\mu(n')
=\lambda(E)\lambda(n')
=\lambda(En'),
\]

and likewise

\[
\mu(E')\mu(n)=\lambda(E'n).
\]

Set

\[
M:=En'.
\tag{6.1}
\]

By (3.1),

\[
E'n=M+c_2r.
\]

Therefore the full physical four-Möbius sign is exactly

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2r).
}
\tag{6.2}
\]

This is a genuine algebraic reduction from linked four-Möbius geometry to a standard two-Liouville shift. It retains every sign: no triangle inequality or Cauchy step is used.

### 6.1 What happens in the exact `j` parameterization

Fix `E,r`; let `E'=E+ar`. As in Route308/G647, the endpoint equation gives one residue class

\[
k\equiv\kappa(E)=c_2\overline E\pmod a.
\]

Write

\[
k=\kappa+aj,
\]

\[
q_E=(c_2-\kappa E)/a,\qquad
q_{E'}=(c_2-\kappa E')/a.
\]

Then

\[
n=q_E-Ej,\qquad n'=q_{E'}-E'j.
\]

Consequently

\[
\boxed{
M_{E,r}(j)=E q_{E'}-EE'j.
}
\tag{6.3}
\]

Thus for each physical `(E,r)` the new Liouville variable lies in one arithmetic progression of exact step

\[
\boxed{Q_{E,r}=EE'.}
\tag{6.4}
\]

The shift in the second Liouville argument is the standard additive shift `c_2 r`.

The original growing slopes have therefore not disappeared; they have been transferred exactly into a **macroscopic sparse progression modulus**.

Since the maintained H4 hard cell has `E,E'` macroscopic (and only logarithmically small `(E,E')` after cleaning), `Q_{E,r}` is a fixed positive power-size quantity, not a polylogarithmic modulus.

The exact physical aggregate now has schematic form

\[
\sum_{E,r}
\sum_{j\in I_{E,r}}
\lambda(M_{E,r}(j))
\lambda(M_{E,r}(j)+c_2r)
V_{E,r}(j),
\tag{6.5}
\]

where `V` is the actual Fourier-overlap/localizer/root-number coefficient. It is not replaced by a generic free bounded weight.

## 7. Current primary theorem audit after the new compression

The cross-Liouville identity substantially improves the theorem target, so the current sources were re-audited from their primary statements rather than inheriting G659's earlier mismatch diagnosis.

### 7.1 Tao--Teräväinen 2026 natural correlation theorem

Direct primary source: arXiv:2512.01739v2, Theorem `thm:correlation`.

It proves a fixed power-log natural-average correlation outside a common small set of scales for two 1-bounded multiplicative functions, but the literal theorem requires

\[
W\le \mathcal L^c,\qquad
b,h_1,h_2=O(\mathcal L^c).
\]

Its displayed affine Liouville consequence likewise assumes all affine coefficients/intercepts at most a fixed small power of `log N`.

G681 after (6.3) has a prescribed progression modulus

\[
W=EE'=N^{\Omega(1)}
\]

on the macroscopic hard cell. Rescaling `M=M_0+EE'j` does not preserve multiplicativity in `j`. Hence the theorem cannot be applied literally.

Even disregarding the modulus issue, TT's natural conclusion is outside an exceptional set of scales; G681 has one fixed adversarial Goldbach scale and cannot assume it is nonexceptional.

**Verdict:** no legal attachment.

### 7.2 Guo 2026 v3 all-large-scale shift theorems

Direct source: arXiv:2608.23500v3.

The all-fixed-polylog theorem gives an all-scale fixed power-log bound for harmonic Liouville correlations with shifts up to `(log x)^A`. The polynomial/all-growing results average shifts but remain harmonic in the main correlation variable.

More relevant after (6.3), Guo's Section `Progression-of-starts Fourier uniformity` studies

\[
\mathcal F_{h,M}(\alpha;Z)
=
\sum_{Z<y\le2Z}
\left|
\sum_{t\le M}\lambda(y+ht)e(\alpha t)
\right|.
\]

However the literal local range has

\[
1\le h\le \exp(R^\rho),\qquad
\log Z\ge R^\gamma-R,\qquad \rho<\gamma,
\]

so the admissible progression step is subpower in the ambient scale. G681 needs `h=EE'`, a macroscopic fixed-power step. There is no overlap.

The published almost-all maximal Möbius Fourier input recorded by Guo permits a supremum over arithmetic progressions inside an interval, but its right side is the **ambient interval length** `K`, not the number of points in the selected progression. For the G681 progression the ambient `M`-interval has length about

\[
EE'\,|I_{E,r}|.
\]

Using that input therefore loses the polynomial factor `EE'`; no fixed logarithmic exponent can repair it.

Guo's uniform harmonic multiplier theorem permits an arbitrary 1-bounded second sequence `b`, but `b` must be fixed across the shift averaging. In (6.5), the prescribed sparse progression and physical kernel depend on the same `r`; encoding them into `b_r` is outside the theorem statement.

**Verdict:** the new compression is closer, but still outside the literal Guo interfaces.

### 7.3 Menon 2026 ordinary averaged Chowla

Menon, arXiv:2607.15574v1, Theorem 1.5 improves the ordinary averaged Chowla estimate. For `k=2`, in normalized form it gives a logarithmic saving when one averages

\[
\sum_{m\le X}\lambda(m)\lambda(m+h)
\]

over a complete shift window `1<=h<=H`.

G681 now has exactly the correct **two Liouville signs and additive shift**. The remaining mismatch is entirely geometric: for each `r`, `m` is restricted to the `r,E`-dependent sparse progression (6.3), and it carries the physical `V_{E,r}`. Menon's theorem does not allow an arbitrary `h`-dependent sparse selector or Fourier-overlap weight in the inner `m` sum.

Enlarging the physical progression to all `m` is not a legal upper bound for a signed correlation; cancellation in the added terms can have either sign. Taking absolute values before enlargement destroys the Liouville cancellation one is trying to use.

**Verdict:** a genuine near-match, but not a theorem for (6.5).

## 8. Why the obvious analytic continuations remain critical

### Determinant averaging

The new shift is `h=c_2r`, so averaging `r` is now visibly an averaged Chowla-type shift average. This is real progress. But the same `r` also changes `E'=E+ar`, hence the progression modulus `EE'`, its residue, interval and kernel. Thus the family is not Menon's fixed inner summation domain averaged over shifts.

### Ordinary-weight dispersion / Cauchy

If one first applies Cauchy or a positive dispersion norm to remove either Liouville sign, the remaining coefficient may contain the other Liouville factor and the `r`-dependent physical kernel. Generic Fourier/large-sieve control then returns the natural `K_0T^2` scale, just as in G647. The erased sign cannot legally be reused.

### Pretentious distance

Liouville is strongly nonpretentious, so lack of pretentiousness is no longer the conceptual issue. The obstruction is theorem geometry: current natural-average theorems have small progression/affine data, while the all-scale Guo theorem is harmonic and its progression-of-starts extension reaches only subpower steps.

### Fourier expansion of the progression selector

Writing the residue class `M mod EE'` by additive or multiplicative Fourier expansion introduces a conductor/modulus of size `EE'`. Current TT/Guo uniformity only pays polylog/subpower progression data in the relevant all-scale estimates. Summing the full `EE'` family loses a fixed power.

## 9. Exact finite checker

`outputs/G681/check_g681.py` is diagnostic only. It enumerates populated small squarefree endpoint configurations and verifies:

- endpoint and shifted endpoint equations;
- determinant (3.1);
- `(E,E')|r` and `(n,n')|r`;
- cross congruences (4.2)/(4.5);
- coprimality `(u,akc_2)=(v,akc_2)=1`;
- unique residue conditions for every divisor of a cross gcd;
- exact cross-Möbius compression (5.2)--(5.3);
- `(X,Y)|(E,E')(n,n')`;
- exact cross-Liouville compression (6.2);
- the macroscopic `j`-progression step when consecutive admissible cross-gcd packets permit the direct comparison.

Clean run:

```text
G681 exact affine/cross-gcd checks: PASS
populated squarefree endpoint cases: 35705
nontrivial cross-gcd cases: 12654
j-step compression checks: 4500
max sampled cross gcds u,v: 55 55
```

## 10. Status reached by G681

### Proved lemmas

1. independent reconstruction of G659's small-r and large same-side-gcd deletions;
2. new arbitrary-log deletion of logarithmically large cross gcds `(E,n')` and `(E',n)`;
3. exact cross-gcd Möbius compression to `mu(X)mu(Y)` with polylog coefficients in `u^2X-v^2Y=-c_2r`;
4. stronger exact cross-Liouville compression
   \[
   \mu(E)\mu(E')\mu(n)\mu(n')=\lambda(M)\lambda(M+c_2r);
   \]
5. exact identification of the transferred obstruction: `M` runs in a physical progression of macroscopic step `EE'`.

### Still open

No current audited theorem gives a fixed negative logarithmic power for the full physical aggregate (6.5) with its `r`-dependent macroscopic progression and Fourier-overlap kernel. Therefore G681 does **not** prove the requested whole cleaned aggregate theorem.

The shortest successor theorem is no longer a generic growing-slope affine Chowla estimate. It can be stated more sharply as an **ordinary-weight averaged two-Liouville theorem on the exact physical family of macroscopic progressions**:

\[
\boxed{
\sum_{(E,r)\in\Omega_{d,e}}
\sum_{j\in I_{E,r}}
\lambda(M_{E,r}(j))
\lambda(M_{E,r}(j)+c_2r)
V_{E,r}(j)
\ll_A
\mathfrak S_{d,e}L^{-A_0}
}
\]

for some fixed `A_0>0` sufficient for the H4 restoration ledger (or arbitrary `A` in a stronger reusable form), where

\[
M_{E,r}(j)=Eq_{E'}-EE'j,
\]

and all physical selectors are retained.

This target uses standard additive Liouville shifts; the novelty required is uniform cancellation on the prescribed **macroscopic, varying sparse progressions** with the physical determinant/kernel average.

**H4 remains OPEN. Goldbach remains OPEN.**
