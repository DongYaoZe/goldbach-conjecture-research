# G681 RESULT — cleaned H4 growing-affine aggregate attack

Date: 2026-08-31  
Durable child: `goldbach-g681-260831`  
Logical session: `s_ba6f9c96efc91c4e9bd979d1`

## Verdict

\[
\boxed{
\textbf{PARTIAL POSITIVE STRUCTURAL ADVANCE; THE FULL CLEANED AGGREGATE REMAINS OPEN.}
}
\]

G681 does **not** prove a fixed logarithmic saving for the entire cleaned H4 aggregate. It does prove two new structural facts which materially sharpen the missing theorem.

First, after independently reconstructing G659/Route321's small-determinant and same-side-gcd incidence deletions, G681 shows that the two **cross gcds** are also arbitrary-log negligible when logarithmically large:

\[
\boxed{
(E,n')>L^B\ \text{or}\ (E',n)>L^B
\Longrightarrow
O_A(\mathfrak S_{d,e}L^{-A}),
}
\tag{1}
\]

for `B=B(A)` sufficiently large. Hence the cleaned hard core can impose

\[
\boxed{
(E,E'),\ (n,n'),\ (E,n'),\ (E',n)\le L^B,
}
\tag{2}
\]

without spending any Möbius sign.

Second, and more importantly, the entire physical four-Möbius sign has an exact **cross-Liouville compression**. Put

\[
E'=E+ar,\qquad n'=n-kr,\qquad kE+an=kE'+an'=c_2.
\]

Then

\[
En'-E'n=-c_2r.
\]

Because each endpoint lies on nonzero squarefree Möbius support and Liouville is completely multiplicative,

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(En')\lambda(E'n).
}
\]

Thus, with

\[
M:=En',
\]

one gets the exact standard-shift form

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2r).
}
\tag{3}
\]

No absolute value, Cauchy step or positive norm is used in (3); all four physical Möbius signs are retained algebraically.

However, in the exact Route308/G647 `j` parameterization,

\[
k=\kappa(E)+aj,
\]

\[
n'=q_{E'}-E'j,
\]

and hence

\[
\boxed{
M_{E,r}(j)=Eq_{E'}-EE'j.
}
\tag{4}
\]

Therefore the original growing slopes have been transferred into a **macroscopic sparse progression modulus `EE'`**. Current Tao--Teräväinen, Guo and Menon correlation inputs do not control the required ordinary-weight, fixed-adversarial-scale, `r`-dependent family of such macroscopic progressions with the exact Fourier-overlap kernel.

So G681 changes the frontier from

> growing-coefficient two-Möbius affine correlation

into the sharper target

> standard-shift two-Liouville correlation sampled on the exact physical family of varying macroscopic progressions.

Whole H4 remains **OPEN**. Goldbach remains **OPEN**.

---

## 1. Exact inherited scale and packet

Work after hostile-certified Route326, on one surviving hard target-gcd state `(d,e)`. Route287 gives the descended equation

\[
kE+an=c_2,\qquad (a,c_2)=1,
\tag{5}
\]

with squarefree/coprimality selectors retained. Write

\[
K_0=K/e,\qquad
E_t=E_*+at,\qquad
n_t=n_*-kt,
\]

with

\[
k\asymp K_0,\qquad T\asymp Y/(dK).
\]

The natural linked mean-square scale is

\[
\boxed{
\mathfrak S_{d,e}=K_0T^2=Y^2/(d^2eK).
}
\tag{6}
\]

Tau-Plancherel gives

\[
\sum_{k,t,r}
\mu(E_t)\mu(E_{t+r})
\mu(n_t)\mu(n_{t+r})
\mathcal K_{k,t,r},
\tag{7}
\]

where `mathcal K` is the actual inherited Fourier-overlap/localizer kernel. All physical kappa/root-number factors remain inside that kernel; G681 never replaces them with a free auxiliary sign sequence.

The endpoint equations imply

\[
E'=E+ar,\qquad n'=n-kr,
\]

and

\[
\boxed{En'-E'n=-c_2r.}
\tag{8}
\]

The inherited primitive masks imply in particular

\[
(a,E)=(E,c_2)=(n,c_2)=(k,n)=1,
\tag{9}
\]

and the same statements at the shifted endpoint where appropriate.

**Classification:** hostile-certified inherited packet + exact algebra.

---

## 2. Independent replay of the Route321/G659 incidence deletions

G681 did not use the G659 incidence conclusions as a black box.

### Small nonzero determinant

The number of tuples with `0<|r|<=R` is

\[
\ll K_0TR.
\]

Relative to (6), this is `R/T`. Thus

\[
0<|r|\le TL^{-B}
\]

is arbitrary-log negligible for sufficiently large fixed `B`.

### Large `(E,E')`

Since `E'=E+ar`,

\[
(E,E')\mid ar.
\]

Because `(a,E)=1`,

\[
\boxed{(E,E')\mid r.}
\tag{10}
\]

For fixed `g`, both `r` and `t` occupy one residue modulo `g`, giving

\[
\ll K_0(T/g+1)^2.
\]

Summing `g>=G` gives

\[
\ll K_0(T^2/G+T\log(2T)).
\tag{11}
\]

### Large `(n,n')`

Since `n'=n-kr` and `(k,n)=1`, exactly the same argument gives

\[
\boxed{(n,n')\mid r}
\tag{12}
\]

and the same bound (11).

Because `T` is macroscopic on the maintained hard cell, choosing `G=L^B` makes the `T log T` term fixed-power small and proves arbitrary-log deletion.

Thus G681 independently recovers

\[
|r|\ge TL^{-B},\qquad
(E,E'),(n,n')\le L^B.
\tag{13}
\]

**Classification:** `proved_lemma`; independent replay agrees with G659/Route321.

---

## 3. New cross-gcd incidence deletion

Define

\[
u=(E,n'),\qquad v=(E',n).
\tag{14}
\]

From the endpoint equations,

\[
kE+an'=c_2-akr,
\]

\[
kE'+an=c_2+akr.
\]

Therefore

\[
\boxed{u\mid c_2-akr,\qquad v\mid c_2+akr.}
\tag{15}
\]

The primitive endpoint masks imply

\[
\boxed{(u,akc_2)=(v,akc_2)=1.}
\tag{16}
\]

Indeed a prime common to `u` and `k` would divide `E,n',k`; since `n=n'+kr`, it would also divide `n`, hence `c_2`, contradicting `(E,c_2)=1`. The `v` case is identical.

Consequently, for every divisor `g|u`, fixed `k,g` impose one residue each:

\[
E_*+at\equiv0\pmod g,
\qquad
akr\equiv c_2\pmod g.
\tag{17}
\]

For `g|v`, the second congruence is `akr≡-c_2 mod g` and the shifted endpoint similarly fixes `t`.

To sum large cross gcds without an uncontrolled divisor-function loss, fix

\[
G=L^B,\qquad P=L^C.
\]

If a cross gcd has a prime factor `p>P` with `p<=T`, (17) gives

\[
\ll K_0(T/p+1)^2
\]

tuples for that prime. Summing gives

\[
\ll K_0\left(T^2/P+T\log\log(3T)+T/\log(3T)\right).
\tag{18}
\]

For `p>T`, fixed `(k,r)` forces `p` to divide the nonzero polynomial-size integer `c_2∓akr`; only `O(1)` such primes can exceed the macroscopic `T`, and each admits at most one `t`. This contributes only `O(K_0T)`.

If all prime factors are `<=P` but the cross gcd is `>=G`, choose a divisor `g` by multiplying prime factors until first crossing `G`. Then

\[
G\le g\le GP.
\]

Union over these `g` gives

\[
\ll K_0\left(T^2/G+T\log P+GP\right).
\tag{19}
\]

All terms except `K_0T^2/G` are fixed-power negligible. Hence, for any requested `A`, fixed `B,C` can be chosen so that

\[
\boxed{
(E,n')>L^B\ \text{or}\ (E',n)>L^B
\Longrightarrow
O_A(\mathfrak S_{d,e}L^{-A}).
}
\tag{20}
\]

No Möbius or root-number sign is spent in this argument.

**Classification:** `proved_lemma`.

---

## 4. Exact cross-Möbius compression

The cross-gcd deletion gives a useful primitive-like reformulation. Let `u,v` be the exact cross gcds and write

\[
E=uE_1,\quad n'=un_1,\quad
E'=vE_2,\quad n=vn_2.
\]

Define

\[
X=En'/u^2,\qquad Y=E'n/v^2.
\]

Then `X,Y` are squarefree and

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')=\mu(X)\mu(Y),
}
\tag{21}
\]

while

\[
\boxed{
u^2X-v^2Y=-c_2r.}
\tag{22}
\]

Furthermore

\[
\boxed{(X,Y)\mid (E,E')(n,n'),}
\tag{23}
\]

because a common prime of `X,Y` either lies in `E,E'` or in `n,n'`; the two cross placements would violate endpoint coprimality. Thus `(X,Y)<=L^{2B}` on (2).

Equation (22) has only polylogarithmic coefficients after (1), but the physical sampling of `X` remains sparse; this alone does not produce a current-theorem attachment.

**Classification:** `proved_lemma`.

---

## 5. Stronger exact cross-Liouville compression

The decisive simplification does not require cross-gcd extraction at all.

Every physical endpoint variable is squarefree, so `mu=lambda` on each endpoint. Complete multiplicativity of `lambda` gives

\[
\mu(E)\mu(n')=\lambda(En'),
\qquad
\mu(E')\mu(n)=\lambda(E'n).
\]

Using (8), with `M=En'`,

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2r).
}
\tag{24}
\]

This is an exact identity on the physical support, not a heuristic comparison.

Now fix `E,r` and write the unique residue

\[
k=\kappa(E)+aj.
\]

With

\[
q_{E'}=(c_2-\kappa E')/a,
\]

one has

\[
n'=q_{E'}-E'j
\]

and therefore

\[
\boxed{
M_{E,r}(j)=Eq_{E'}-EE'j.
}
\tag{25}
\]

So the exact physical aggregate is a weighted two-Liouville shift average on one prescribed arithmetic progression of step

\[
\boxed{EE'.}
\tag{26}
\]

Because `E,E'` are macroscopic on the hard H4 cell, (26) is polynomial-size, not polylogarithmic or subpower.

**Classification:** `proved_lemma`; this is G681's principal structural advance.

---

## 6. Direct current-theorem audit after compression

### Tao--Teräväinen 2026

Primary source: *Quantitative correlations and some problems on prime factors of consecutive integers*, arXiv:2512.01739v2, Theorem `thm:correlation`.

The theorem permits natural two-point multiplicative correlations with a fixed power-log saving outside an exceptional set of scales, but literally requires

\[
W\le\mathcal L^c,\qquad b,h_1,h_2=O(\mathcal L^c).
\]

Its stated affine Liouville corollary likewise has polylogarithmic affine data. The G681 progression modulus is `W=EE'=N^{Omega(1)}`. Rescaling to the `j` variable destroys multiplicativity. In addition, the fixed adversarial target scale cannot be assumed to avoid TT's exceptional scale set.

**No legal attachment.**

### Guo 2026 v3

Primary source: *Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*, arXiv:2608.23500v3.

Guo's all-large-scale fixed-polylog shift theorem is harmonic. Its progression-of-starts Fourier object

\[
\sum_{Z<y\le2Z}
\left|\sum_{t\le M}\lambda(y+ht)e(\alpha t)\right|
\]

allows only subpower progression steps in its literal parameter region: `h<=exp(R^rho)` while `log Z>=R^gamma-R` and `rho<gamma`. G681 needs the macroscopic `h=EE'`.

Guo also records an almost-all maximal Möbius Fourier theorem whose star includes arithmetic progressions. But the bound is proportional to the **ambient interval length**. Applied to a progression with step `EE'`, it loses the polynomial factor `EE'`, much larger than the desired fixed logarithmic saving.

The uniform harmonic multiplier theorem allows an arbitrary second sequence only when that sequence is fixed across the shift average; the G681 sparse selector and Fourier-overlap coefficient depend on the same `r` as the shift.

**No legal attachment.**

### Menon 2026

Primary current source: Siddarth Menon, *Improved Bounds for Multiplicative Functions in Almost All Short Intervals*, arXiv:2607.15574v1, Theorem 1.5.

For two Liouville factors it provides an ordinary averaged Chowla logarithmic saving over a complete shift window. After (24), G681 finally has exactly the correct two signs and additive shift `c_2r`.

The remaining obstruction is the inner domain: for each `(E,r)` the `M` variable is restricted to the `r`-dependent sparse progression (25), with the physical Fourier-overlap/root-number weight. The theorem does not allow this `r`-dependent selector/weight.

Extending the progression to every integer `M` is not a valid upper bound for a signed correlation; taking absolute values first destroys the Liouville cancellation.

**Near-match, but no legal attachment.**

No theorem above is used positively to prove (20)--(25); those claims are internal exact/incidence lemmas.

---

## 7. Sharp remaining theorem target

The G659/Route321 target can now be sharpened.

For the cleaned family `Omega_{d,e}` satisfying (2), let the actual physical coefficient be `V_{E,r}(j)`, including the Fourier-overlap kernel, localizers and all retained root-number/kappa factors. The exact missing aggregate is

\[
\boxed{
\mathcal A_{d,e}
=
\sum_{(E,r)\in\Omega_{d,e}}
\sum_{j\in I_{E,r}}
\lambda(M_{E,r}(j))
\lambda(M_{E,r}(j)+c_2r)
V_{E,r}(j),
}
\tag{27}
\]

where

\[
M_{E,r}(j)=Eq_{E'}-EE'j.
\]

A fixed negative power of `L` relative to `mathfrak S_{d,e}` is sufficient after reserving the already certified fixed-log restoration budget.

Thus the shortest honest successor is:

> **Averaged sparse-progression Chowla for the physical H4 family.** Prove a fixed power-log saving for the ordinary-weight two-Liouville correlations (27), averaged over the exact determinant family, uniformly for the varying macroscopic progression modulus `EE'`, with the physical `r`-dependent kernel retained.

This is strictly more specialized than generic four-point Chowla and cleaner than a theorem for arbitrary growing affine slopes.

---

## 8. Exact finite diagnostic

`outputs/G681/check_g681.py` verifies the algebra on 35,705 populated squarefree endpoint configurations.

Clean output:

```text
G681 exact affine/cross-gcd checks: PASS
populated squarefree endpoint cases: 35705
nontrivial cross-gcd cases: 12654
j-step compression checks: 4500
max sampled cross gcds u,v: 55 55
```

The checker verifies (8), (10), (12), (15)--(16), (21)--(24), and the relevant progression-step identities. It is diagnostic only; the displayed lemmas have direct arguments above.

---

## 9. Claim classification

| Claim | G681 status |
|---|---|
| Route326 ratio deletion | **hostile-certified input** |
| Route287/302/308 cleaned packet | **hostile-certified / maintained structural input** |
| small nonzero `r` deletion | **proved_lemma, independently rederived** |
| large same-side gcd deletion | **proved_lemma, independently rederived** |
| large cross-gcd deletion (20) | **proved_lemma, new in G681** |
| cross-Möbius compression (21)--(23) | **proved_lemma** |
| cross-Liouville compression (24) | **proved_lemma, principal new reduction** |
| exact macroscopic progression (25)--(26) | **proved_lemma** |
| TT 2026 closes (27) | **NO: macroscopic modulus + exceptional scales** |
| Guo v3 closes (27) | **NO: subpower progression/harmonic geometry** |
| Menon 2026 closes (27) | **NO: physical sparse selector/kernel missing** |
| fixed negative log saving for full cleaned aggregate | **OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

## Bottom line

G681 does not close H4, but it substantially simplifies its exact theorem interface. The linked four-Möbius factor is **not inherently a growing-slope four-point Chowla object**: after cross pairing it is exactly a standard additive two-Liouville shift. The residual difficulty is now localized to the macroscopic sparse progression and its physical varying kernel.

The next attack should target that sparse-progression averaged Chowla interface directly rather than another generic fixed-coefficient affine-correlation theorem.

\[
\boxed{\textbf{H4 remains OPEN. Goldbach remains OPEN.}}
\]
