# G685 TRACE — strict-blind duplicate of H4 cross-Liouville sparse-progression reduction

Date: 2026-08-31
Durable child: `goldbach-g685-260831`
Logical session: `s_8aa23e7358f0094f2cf87eae`

## 0. Protocol and blind fence

Read first:

- `tasks/G685.md`, SHA-256 `0f1b542549c404ac4ee91f7d953216e3f68b6fa1c739132f4dce84a3f149c0a8`.
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

The packet required STRICT BLIND before PROVISIONAL: do not read `outputs/G681`, Route340, Route341 or derivatives. This fence was obeyed. The blind provisional was written and frozen read-only before any comparison source was opened.

Durable child `goldbach-g685-260831` was confirmed open under parent `goldbach-wave30-260831` and bound to logical session `s_8aa23e7358f0094f2cf87eae`.

No Lean/lake. No push. All writes are under `outputs/G685`.

## 1. Blind project inputs

Read before provisional freeze:

```text
54c6534daf940c849172adc3a42b3b5d4203b1711e49b7832a56282bc640e37c  Route329
32e90abbd4508c430e4cb5ca6de556ed30f26d4e4e7fc44362c8bc4b5549e3ae  Route331
8ead1d883b3b8ddd7129231cf0c19282ce5e20d2ad7034127d469ce603852530  Route308
0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b  G647 RESULT
1d590c75a93787422b729dfaa9ad00300eaaf3a4b6b076cce6d5898d3e9ac966  G659 RESULT
b38c3d166c3a15a32529c789dda56621f4bb6dbcd64ead4bb66d91db984e2318  G668 RESULT
dccb9b6be0a7a388bc705dc5f7a994d015877acdf9842264e341b52304e6aab5  Route287
```

These reconstruct the exact tau-Plancherel packet and the hostile-certified same-side cleanup without using the forbidden sibling/candidate route.

## 2. Exact blind starting packet

For one fixed hard `(d,e)` state and descended `k`, one affine fibre is

\[
E_t=E_*+at,\qquad n_t=n_*-kt,\qquad kE_t+an_t=c_2,
\]

of length

\[
T\asymp Y/(dK).
\]

For a nonzero shift `r`, write

\[
E'=E+ar,\qquad n'=n-kr.
\]

Tau-Plancherel gives the exact sign

\[
\mu(E)\mu(E')\mu(n)\mu(n')
\]

with the actual Fourier-overlap/localizer kernel retained, and

\[
En'-E'n=-c_2r.
\]

Route331 allows exact same-side peeling

\[
g=(E,E'),\qquad h=(n,n'),\qquad(g,h)=1,\qquad r=ghs,
\]

\[
E=gX,\quad E'=gX',\quad n=hY,\quad n'=hY',
\]

\[
(X,X')=(Y,Y')=1,
\]

\[
XY'-X'Y=-c_2s.
\]

All four endpoint variables remain on squarefree support; target-sieve, target-coprime, one-count, support and Fourier/localizer selectors are retained.

## 3. Blind cross-gcd deletion

Define the opposite-endpoint cross gcds

\[
p=(E,n'),\qquad q=(E',n).
\]

Same-endpoint gcds are exactly one. For example, any divisor of `(E,n)` divides `c_2=kE+an`, while the populated selector has `(E,c_2)=1`. The shifted endpoint is identical.

Use independent endpoint coordinates `x=t`, `y=t+r`. Then

\[
p=(E_*+ax,n_*-ky).
\]

If the exact gcd is `D`, the populated selectors imply `(D,a)=(D,k)=1`, so `D|E_x` fixes one residue of `x mod D` and `D|n_y` fixes one residue of `y mod D`.

For `G<=D<=T`, exact-layer counting gives

\[
O((T/D+1)^2)
\]

pairs. Summing yields

\[
\ll T^2/G+T\log(2T)+T.
\]

For exact gcd `D>T`, fix `x`. Then `D` is a divisor of the fixed squarefree integer `E_x`, and because the `y` interval has length `<D`, each divisor contributes at most one `y`. Hence

\[
\#\{p>T\}\ll T\max_x\tau(E_x)=TN^{o(1)}.
\]

The maintained H4 cell is strict macroscopic, so the boundary terms are fixed-power smaller than `T^2`. After charging the fixed absolute tau/localizer budget `L^{C_*}`, choose `G=L^B` with `B=B(A,C_*)`. Then

\[
p>L^B
\]

is arbitrary-log negligible relative to `T^2`. The same proof applies to `q`.

After the physical `K/e` sum, both tails are arbitrary-log negligible relative to

\[
\mathfrak S_{d,e}=(K/e)T^2=Y^2/(d^2eK).
\]

No Möbius sign is spent.

Cross congruences were also derived:

\[
akr\equiv c_2\pmod p,\qquad akr\equiv-c_2\pmod q,
\]

so `(pq,akr c_2)=1` on populated support.

## 4. Blind C4 gcd anatomy

Because the only allowed pairwise overlaps among the four squarefree endpoint numbers are

\[
g=(E,E'),\quad h=(n,n'),\quad p=(E,n'),\quad q=(E',n),
\]

and same-endpoint gcds vanish, `g,h,p,q` are pairwise coprime and

\[
E=gpA,\qquad E'=gqB,\qquad n=hqC,\qquad n'=hpD
\]

for pairwise coprime squarefree `A,B,C,D`.

The determinant becomes

\[
p^2AD-q^2BC=-c_2s.
\]

All exact gcd factors appear twice in the four-Möbius sign and square out algebraically.

## 5. Blind cross-Liouville compression

The decisive identity does not require setting the remaining small cross gcds to one. Since `mu=lambda` on squarefree inputs and `lambda` is completely multiplicative,

\[
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(XY')\lambda(X'Y).
\]

Define the primitive cross product

\[
M:=XY'=\frac{En'}{gh}.
\]

The primitive determinant gives

\[
X'Y=M+c_2s=\frac{E'n}{gh}.
\]

Therefore

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2s).
}
\]

This is exact. No norm, absolute value or correlation theorem is used.

A further exact property follows from the four coprimalities

\[
(X,X')=(Y,Y')=(X,Y)=(X',Y')=1:
\]

\[
\boxed{(M,M+c_2s)=1.}
\]

Hence `(M,c_2s)=1`. In the C4 factorization

\[
M=p^2AD,\qquad M+c_2s=q^2BC,
\]

so the surviving cross gcds occur only as internal square factors and are invisible to Liouville.

## 6. Blind physical sparse progression

Fix the outer geometry `(d,e,g,h,E,E',r)` with `r=ghs`. The endpoint equation gives the unique residue

\[
k\equiv\kappa=c_2\bar E\pmod a.
\]

Write `k=\kappa+aj`. Exact `h=(n,n')` imposes one class `j=j_0+h\ell`, hence

\[
\boxed{k=k_0+ah\ell}.
\]

The natural `ell` length is

\[
J\asymp K/(aeh)
\]

up to the exact smooth endpoint support.

With

\[
M_\ell=\frac{En'_\ell}{gh},
\]

and `n'=(c_2-kE')/a`, increasing `ell` by one gives

\[
M_{\ell+1}-M_\ell=-EE'/g.
\]

Thus

\[
\boxed{
M_\ell=M_0-Q\ell,
\qquad Q=EE'/g=gXX',
}
\]

and the full sign is

\[
\boxed{
\lambda(M_0-Q\ell)\lambda(M_0-Q\ell+c_2s).
}
\]

The pullback coefficient `W_phys(ell)` retains the real physical products

\[
m_\ell=de\,k_\ell E,\qquad m'_\ell=de\,k_\ell E'
\]

and the actual punctured tau/Fourier-overlap/localizer kernel. The ratio-frequency difference is exactly `log(E'/E)`, independent of `ell`, but this does not itself provide cancellation.

This is the blind provisional frontier: a fixed-target two-Liouville correlation sampled on one varying macroscopic sparse progression, with primitive shift `c_2s`.

## 7. Blind current-literature audit

No external theorem is used positively in the structural lemmas.

Primary current sources checked before unblinding:

- Tao--Teravainen, arXiv:2512.01739v2. Their quantitative two-point correlation theorem has small/polylogarithmic progression data and an exceptional set of scales; it does not accept the macroscopic physical coefficient here at a fixed adversarial Goldbach scale.
- Guo, arXiv:2608.23500. The current result gives strong logarithmically/harmonically weighted two-point Liouville estimates over growing shifts, not this ordinary physical weight on one macroscopic sparse progression.
- Klurman--Mangerel--Teravainen, arXiv:1909.12280. Their AP variance is one-point and for almost all moduli; it cannot be substituted for a fixed two-point covariance in one prescribed physical progression.

Thus no source-legal attachment was found.

## 8. Blind diagnostic and provisional freeze

`outputs/G685/checker.py` was written before unblinding; SHA-256 at provisional freeze:

```text
3d805ffa15a7c35cebf1c068591423251b447560610aa99c195efad78bbe510c
```

It reports:

```text
G685 exact C4/Liouville cases: 40280
G685 sparse-progression step comparisons: 2738
G685 blind structural checker: PASS
```

The checker is diagnostic only.

The strict-blind provisional was then written and frozen read-only:

```text
4e2eed6ad32de4f9ac6af6ea11a48304faff90a2da75ae145ee536b0180f730b  PROVISIONAL.md
```

Only after this freeze were G681/Route340/341 opened.

## 9. Post-freeze comparison

Comparison sources:

```text
2403bf398d40d3713ae31e738cc6ab6f55ab36795d1a603735b65c7c58c44a4d  G681 RESULT
2bcca8b5f1ba00a3b042d2589a4b6724efca8defb9ec08156c220c709a9a21d6  Route340
c5fb8a4fc1697f41b7e54d0473bb0163feda3cfa4ce90cb4a2d58aad3364da7d  Route341
```

The blind result independently agrees with G681/Route340 on both principal claims:

1. logarithmically large cross gcds are incidence-negligible before signs are spent;
2. the four-Möbius packet compresses exactly to a standard-shift two-Liouville correlation on a macroscopic sparse progression.

Hence Route340 receives a strict-blind independent PASS.

### G685 strengthening relative to Route340

G681 uses the raw cross product `M_raw=En'`, raw shift `c_2r`, and the pre-`h` `j` progression `Eq_{E'}-EE'j`.

Combining the same independent cross-Liouville observation with hostile-certified Route331 gives a sharper exact primitive version:

\[
M=\frac{M_{raw}}{gh}=\frac{En'}{gh},
\]

\[
\boxed{\text{shift }c_2r\longrightarrow c_2s},
\qquad r=ghs,
\]

and, on the exact `h` layer,

\[
\boxed{\text{sparse step }EE'\text{ in }j\longrightarrow EE'/g\text{ in }\ell}.
\]

The two reduced Liouville arguments are coprime. This is an exact structural strengthening, not a new analytic estimate.

## 10. Menon 2026 post-freeze near-match

G681 pointed to Siddarth Menon, arXiv:2607.15574v1. The current primary source was checked directly after unblinding. Its Theorem 1.5 improves the Matomäki--Radziwill--Tao averaged Chowla estimate by averaging ordinary correlations over a complete shift window; the paper explicitly derives it from a Fourier identity and a short-interval exponential-sum estimate.

This is a genuine near-match in sign count and ordinary weighting, but it does not permit the G685 inner variable to be restricted to the `r`-dependent macroscopic progression

\[
M=M_0-(EE'/g)\ell
\]

with the exact physical Fourier/root-number/localizer coefficient. Extending the progression to all integers is not a valid domination of a signed correlation, while taking absolute values first destroys the Liouville cancellation.

No positive theorem attachment results.

## 11. Narrowest remaining theorem

Let `Omega_clean(d,e)` denote the exact hard H4 family after Route329/331 and the new cross-gcd deletion, with

\[
g,h,p,q\le L^{B(A)},\qquad |s|>T L^{-B(A)},
\]

plus every target-sieve, squarefree, localizer and one-count selector.

The weakest direct missing input is the aggregate estimate

\[
\boxed{
\sum_{\Omega_{clean}(d,e)}
\lambda(M_\ell)\lambda(M_\ell+c_2s)W_{phys}(\ell)
\ll_A
\frac{Y^2}{d^2eK}L^{-A-C},
}
\]

where

\[
M_\ell=M_0-(EE'/g)\ell,
\]

and `C` is one fixed spare logarithmic restoration budget.

This theorem may use cancellation across the full exact physical `(g,h,E,E',s,ell)` family. It is strictly weaker than pointwise Chowla for every individual progression.

## 12. Final classification

- Large cross gcd tails: `proved_lemma`, blind independent PASS of G681.
- C4 gcd anatomy: `proved_lemma`.
- Exact cross-Liouville compression: `proved_lemma`, blind independent PASS of G681/Route340.
- Primitive shift `c_2s`: `proved_lemma`, G685 strengthening.
- Exact same-side-layer progression step `EE'/g`: `proved_lemma`, G685 strengthening.
- Coprimality of reduced Liouville arguments: `proved_lemma`, G685 strengthening.
- TT/Guo/KMT/Menon closure: no legal attachment identified.
- Whole H4: OPEN.
- Binary Goldbach: OPEN.
