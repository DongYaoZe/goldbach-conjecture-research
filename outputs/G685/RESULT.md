# G685 RESULT — strict-blind certification and primitive strengthening of the H4 cross-Liouville sparse-progression reduction

Date: 2026-08-31  
Durable child: `goldbach-g685-260831`

## Verdict

\[
\boxed{\textbf{STRICT-BLIND INDEPENDENT PASS + STRICT STRUCTURAL STRENGTHENING}}
\]

G685 was executed under the required strict-blind fence. Before `PROVISIONAL.md` was frozen read-only, G685 did **not** read `outputs/G681`, Route340, Route341, or their derivatives. The blind provisional was frozen with SHA-256

```text
4e2eed6ad32de4f9ac6af6ea11a48304faff90a2da75ae145ee536b0180f730b  PROVISIONAL.md
```

The blind replay independently proves the two substantive Route340/G681 structural claims:

1. logarithmically large opposite-endpoint cross gcds
   \[
   (E,n'),\qquad (E',n)
   \]
   are arbitrary-log incidence-negligible before any Möbius sign is spent;
2. the complete four-endpoint Möbius sign compresses exactly to a two-point Liouville correlation sampled on a varying macroscopic sparse progression.

After the blind freeze, comparison with G681/Route340 found no contradiction and therefore supplies the requested independent certification. G685 also sharpens the coordinate by combining the cross-Liouville identity with hostile-certified Route331 same-side gcd peeling. If

\[
g=(E,E'),\qquad h=(n,n'),\qquad r=ghs,
\]

then the primitive cross product

\[
\boxed{M:=\frac{En'}{gh}}
\]

satisfies

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2s),
}
\]

and, on the exact `h` layer, the physical inner variable samples

\[
\boxed{M_\ell=M_0-\frac{EE'}g\,\ell.}
\]

Thus Route340's raw shift `c_2r` and raw pre-`h` progression step `EE'` can be replaced by the sharper primitive shift `c_2s` and exact same-side-layer step `EE'/g`. The two primitive Liouville arguments are coprime.

This is a genuine structural narrowing, not a correlation estimate. No current audited theorem yields the required arbitrary-log saving for the resulting fixed-target, ordinary-weight, macroscopic sparse-progression family with the exact physical Fourier/localizer kernel.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Strict-blind inherited packet

The blind proof starts only from the task-authorized hostile-certified frontier: Routes329/331 and the exact tau-Plancherel four-Möbius packet, reconstructed through Route308/G647 and the earlier certified incidence anatomy.

Fix one hard target-gcd state `(d,e)` and one descended `k`. One physical affine fibre is

\[
E_t=E_*+at,\qquad n_t=n_*-kt,\qquad kE_t+an_t=c_2,
\]

with length

\[
\boxed{T\asymp Y/(dK).}
\]

For a nonzero tau-Plancherel shift `r`, abbreviate

\[
E=E_t,\qquad E'=E_{t+r}=E+ar,
\]

\[
n=n_t,\qquad n'=n_{t+r}=n-kr.
\]

The exact physical arithmetic sign is

\[
\boxed{\mu(E)\mu(E')\mu(n)\mu(n')}
\]

with the true punctured-tau Fourier-overlap/localizer coefficient retained. The two endpoint equations give

\[
\boxed{En'-E'n=-c_2r.}
\]

The natural unsaved mean-square scale is

\[
\boxed{
\mathfrak S_{d,e}
=\frac Ke T^2
=\frac{Y^2}{d^2eK}.
}
\]

All statements below remain on the exact populated selector domain, including squarefree support, target coprimality, the target sieve, `(a,E)=(a,E')=1`, `(k,n)=(k,n')=1`, one-count conditions, smooth support and the actual physical Fourier/localizer kernel.

Route331 gives the exact same-side peel

\[
\boxed{
g=(E,E'),\qquad h=(n,n'),\qquad(g,h)=1,\qquad r=ghs,
}
\]

with

\[
E=gX,\qquad E'=gX',\qquad n=hY,\qquad n'=hY',
\]

\[
\boxed{(X,X')=(Y,Y')=1}
\]

and primitive determinant

\[
\boxed{XY'-X'Y=-c_2s.}
\]

Large same-side gcd layers and the logarithmically thin primitive-determinant band are already arbitrary-log negligible before any sign is spent.

**Classification:** hostile-certified / maintained structural input plus exact algebra.

---

## 2. New blind cross-gcd incidence deletion

Define the two opposite-endpoint cross gcds

\[
\boxed{p=(E,n'),\qquad q=(E',n).}
\]

The same-endpoint gcds are exactly one:

\[
\boxed{(E,n)=(E',n')=1.}
\]

For example, every common divisor of `E,n` divides `c_2=kE+an`, whereas the populated target-coprime selector has `(E,c_2)=1`; the shifted endpoint is identical.

### 2.1 Exact two-dimensional incidence count

Use independent endpoint coordinates

\[
x=t,\qquad y=t+r.
\]

Then

\[
p=(E_*+ax,\ n_*-ky).
\]

Suppose the exact cross gcd is `D`. On populated support `(D,a)=(D,k)=1`, hence

\[
D\mid E_*+ax
\]

selects at most one residue class of `x mod D`, while

\[
D\mid n_*-ky
\]

selects at most one residue class of `y mod D`.

For `G<=D<=T`, the exact layer therefore contains

\[
\boxed{O((T/D+1)^2)}
\]

endpoint pairs, and summation over exact gcd layers gives

\[
\boxed{
\#\{G\le p\le T\}
\ll \frac{T^2}{G}+T\log(2T)+T.
}
\]

For `p>T`, fix `x`. Then `p` is a divisor of the fixed squarefree integer `E_x`, and the `y` interval has length smaller than `p`, so each such divisor permits at most one `y`. Hence

\[
\boxed{
\#\{p>T\}
\ll T\max_x\tau(E_x)=TN^{o(1)}.
}
\]

The maintained ordinary-H4 fibre is strict macroscopic, so these `T`-scale boundary terms are fixed-power smaller than `T^2`. Once the fixed absolute tau/localizer budget `L^{C_*}` is known, choose `G=L^{B(A)}` sufficiently large. Then

\[
\boxed{p>L^{B(A)}}
\]

is arbitrary-log negligible relative to `T^2`. The same argument applies to `q`.

After the physical `K/e` summation,

\[
\boxed{
p>L^{B(A)}\ \text{or}\ q>L^{B(A)}
\quad\Longrightarrow\quad
O_A(\mathfrak S_{d,e}L^{-A}).
}
\]

No Möbius sign, root-number sign or other signed cancellation is used in this deletion.

### 2.2 Exact cross congruences

The endpoint equations also give

\[
kE+an'=c_2-akr,
\]

\[
kE'+an=c_2+akr.
\]

Consequently

\[
\boxed{akr\equiv c_2\pmod p,\qquad akr\equiv-c_2\pmod q,}
\]

and the exact target/unit selectors imply

\[
\boxed{(pq,akr c_2)=1.}
\]

These congruences are structural information only; the tail deletion above already follows from the two-dimensional incidence count.

**Classification:** `proved_lemma`; strict-blind independent PASS of G681's cross-gcd deletion.

---

## 3. Exact C4 gcd anatomy

Because all four endpoint numbers are squarefree and same-endpoint gcds are one, the only potentially nontrivial pairwise overlaps are

\[
g=(E,E'),\quad h=(n,n'),\quad p=(E,n'),\quad q=(E',n).
\]

These four gcds are pairwise coprime. Therefore there exist pairwise-coprime squarefree integers `A,B,C,D` with

\[
\boxed{
E=gpA,\qquad E'=gqB,\qquad n=hqC,\qquad n'=hpD.
}
\]

Dividing the determinant identity by `gh` gives

\[
\boxed{p^2AD-q^2BC=-c_2s.}
\]

Every gcd factor `g,h,p,q` occurs twice in the four-Möbius product, so it squares out algebraically. No analytic cancellation is invoked.

**Classification:** `proved_lemma`.

---

## 4. Primitive two-point Liouville compression

On squarefree support `mu=lambda`, and Liouville is completely multiplicative. After the Route331 same-side peel,

\[
\begin{aligned}
\mu(E)\mu(E')\mu(n)\mu(n')
&=\lambda(X)\lambda(X')\lambda(Y)\lambda(Y')\\
&=\lambda(XY')\lambda(X'Y).
\end{aligned}
\]

Define the primitive cross product

\[
\boxed{
M:=XY'=\frac{En'}{gh}.
}
\]

Since

\[
XY'-X'Y=-c_2s,
\]

one has

\[
\boxed{X'Y=M+c_2s=\frac{E'n}{gh}.}
\]

Thus the full physical sign is exactly

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2s).
}
\tag{685.1}
\]

This identity does not require the retained small cross gcds `p,q` to equal one. In the C4 factorization,

\[
\boxed{M=p^2AD,\qquad M+c_2s=q^2BC,}
\]

so cross-gcd factors enter only as squares and are invisible to Liouville.

The endpoint coprimalities imply

\[
(X,Y)=(X',Y')=1
\]

in addition to `(X,X')=(Y,Y')=1`. Hence

\[
\boxed{(M,M+c_2s)=1,}
\]

and therefore `(M,c_2s)=1`.

Compared with the raw G681/Route340 identity, which uses `M_raw=En'` and shift `c_2r`, (685.1) is the exact **primitive** version:

\[
\boxed{M=M_{raw}/(gh),\qquad c_2r\mapsto c_2s.}
\]

**Classification:** `proved_lemma`; independent PASS of the cross-Liouville idea and strict G685 strengthening.

---

## 5. Exact physical sparse progression after the same-side peel

Fix one surviving outer geometry `(d,e,g,h,E,E',r)` with `r=ghs`.

Since `(a,E)=1`, the endpoint equation forces one residue class

\[
\boxed{k\equiv\kappa:=c_2\overline E\pmod a.}
\]

Write

\[
k=\kappa+aj.
\]

The exact condition `h=(n,n')` imposes one residue class

\[
j\equiv j_0\pmod h.
\]

Therefore

\[
\boxed{j=j_0+h\ell,\qquad k=k_0+ah\ell.}
\]

The physical `ell` interval has natural length

\[
\boxed{J\asymp K/(aeh)}
\]

before harmless smooth endpoint trimming.

Now set

\[
M_\ell=\frac{En'_\ell}{gh}.
\]

Using

\[
n'=(c_2-kE')/a,
\]

one step `ell -> ell+1` changes `k` by `ah`, hence

\[
\boxed{
M_{\ell+1}-M_\ell=-\frac{EE'}g.
}
\]

Thus for some exact starting residue `M_0`,

\[
\boxed{
M_\ell=M_0-Q\ell,
\qquad
Q:=\frac{EE'}g=gXX'.
}
\tag{685.2}
\]

The complete physical four-sign packet is therefore

\[
\boxed{
\lambda(M_0-Q\ell)
\lambda(M_0-Q\ell+c_2s)
W_{\rm phys}(\ell),
}
\tag{685.3}
\]

where `W_phys` is the actual pullback of every smooth/log factor, target selector, root-number/kappa factor and punctured-tau Fourier-overlap kernel. It is not replaced by an arbitrary free bounded sequence.

The physical products appearing inside that coefficient are

\[
m_\ell=de\,k_\ell E,
\qquad
m'_\ell=de\,k_\ell E'.
\]

The ratio-frequency difference satisfies the exact identity

\[
\log(k_\ell/E)-\log(k_\ell/E')=\log(E'/E),
\]

independent of `ell`; this is structural but does not by itself give a saving.

Compared with Route340's pre-`h` `j` coordinate, G685 obtains the exact primitive progression refinement

\[
\boxed{EE'\mapsto EE'/g.}
\]

**Classification:** `proved_lemma`; strict structural strengthening.

---

## 6. Strict-blind finite diagnostic

`outputs/G685/checker.py` was written and run before the forbidden comparison sources were opened. It checks the C4 gcd decomposition, primitive determinant, cross-square factorization, exact Liouville compression and sparse-progression step on populated finite squarefree configurations.

Blind output:

```text
G685 exact C4/Liouville cases: 40280
G685 sparse-progression step comparisons: 2738
G685 blind structural checker: PASS
```

At provisional freeze its SHA-256 was

```text
3d805ffa15a7c35cebf1c068591423251b447560610aa99c195efad78bbe510c  checker.py
```

The computation is diagnostic only. Sections 2--5 have direct incidence/algebraic proofs.

---

## 7. Post-freeze comparison with G681 / Route340 / Route341

Only after the blind provisional was frozen were the forbidden comparison sources opened:

```text
2403bf398d40d3713ae31e738cc6ab6f55ab36795d1a603735b65c7c58c44a4d  G681 RESULT
2bcca8b5f1ba00a3b042d2589a4b6724efca8defb9ec08156c220c709a9a21d6  Route340
c5fb8a4fc1697f41b7e54d0473bb0163feda3cfa4ce90cb4a2d58aad3364da7d  Route341
```

The comparison gives a clean independent PASS:

- G681 independently obtains the same logarithmically large cross-gcd deletion.
- G681/Route340 independently obtain the exact raw cross-Liouville compression
  \[
  \mu(E)\mu(E')\mu(n)\mu(n')
  =\lambda(En')\lambda(E'n).
  \]
- They identify the same residual obstruction: the two-point Liouville correlation is sampled on a varying macroscopic sparse progression with the physical `r`-dependent kernel.

No contradiction with the blind G685 derivation was found.

G685 adds the Route331-compatible primitive sharpening:

\[
\boxed{
En'\mapsto En'/(gh),
\quad
c_2r\mapsto c_2s,
\quad
EE'\mapsto EE'/g,
}
\]

and records coprimality of the two reduced Liouville arguments.

Thus Route340 is independently certified at the structural level, with a narrower primitive theorem interface available for parent integration.

---

## 8. Current-theorem interface

No external theorem is used positively to prove Sections 2--5.

The current literature remains a near-match rather than a closure:

- Tao--Teravainen's current quantitative two-point natural-correlation results require small/polylogarithmic progression data and also have exceptional-scale quantifiers in the relevant natural-average statements. The physical modulus `Q=EE'/g` is macroscopic and the Goldbach target scale is fixed adversarially.
- Guo's current growing-shift Liouville results are logarithmically/harmonically weighted and do not provide the required ordinary physical correlation on one varying macroscopic sparse progression with the exact `s`-dependent kernel.
- Klurman--Mangerel--Teravainen give one-point multiplicative-function variance in arithmetic progressions for almost all moduli, not this fixed two-point Liouville covariance in one prescribed physical progression.
- Menon's 2026 ordinary averaged two-Liouville/Chowla improvement is a genuine near-match in sign count and weighting, but its averaging is over a complete shift window. It does not permit the inner variable to be restricted to the physical `s`-dependent macroscopic progression (685.2) with `W_phys`. Extending the progression to all integers is not a valid domination of a signed correlation, and taking absolute values first spends the Liouville cancellation.

Therefore no audited current theorem supplies an arbitrary-log estimate for the full cleaned H4 aggregate.

**Classification:** literature-interface no-go / near-match only; no impossibility theorem is claimed.

---

## 9. Narrowest remaining theorem

Let `Omega_clean(d,e)` denote the exact ordinary-H4 off-diagonal family after:

- Route329 target-gcd/ratio cleanup;
- Route331 same-side gcd and thin primitive-determinant cleanup;
- G685 cross-gcd cleanup;
- every inherited squarefree, target-sieve, target-coprime, support, one-count, kappa/root-number and Fourier/localizer selector.

For each requested final `A`, the clean family may impose

\[
\boxed{
g,h,p,q\le L^{B(A)},\qquad |s|>T L^{-B(A)}}
\]

with the exact layer relations retained.

The weakest direct successor theorem is the signed **aggregate** estimate

\[
\boxed{
\sum_{\Omega_{\rm clean}(d,e)}
\lambda(M_\ell)\lambda(M_\ell+c_2s)
W_{\rm phys}(\ell)
\ll_A
\frac{Y^2}{d^2eK}L^{-A-C},
}
\tag{685.4}
\]

where

\[
\boxed{M_\ell=M_0-(EE'/g)\ell}
\]

and `C` is one fixed spare logarithmic budget for the already-certified target-state/tau/localizer restoration.

The theorem is allowed to exploit cancellation across the complete physical `(g,h,E,E',s,ell)` family. It does **not** ask for a pointwise Chowla theorem on every individual sparse progression.

A stronger reusable but unnecessary black-box statement would give `J L^{-A}` pointwise for each fixed cleaned progression. G685 does not need that much.

**Status:** OPEN.

---

## 10. Claim classification

| Claim | G685 status |
|---|---|
| Route329 target-sieved ratio survivor | **hostile-certified input** |
| Route331 same-side gcd / primitive-determinant cleanup | **hostile-certified input** |
| exact tau-Plancherel four-Möbius packet | **maintained structural input, independently reconstructed** |
| logarithmically large `(E,n')` or `(E',n)` deletion | **proved_lemma / strict-blind independent PASS of G681** |
| cross congruences modulo `p,q` | **proved_lemma** |
| exact C4 gcd anatomy | **proved_lemma** |
| raw cross-Liouville compression | **proved_lemma / strict-blind independent PASS of G681/Route340** |
| primitive Liouville shift `c_2s` | **new proved_lemma / strengthening** |
| primitive sparse step `EE'/g` | **new proved_lemma / strengthening** |
| coprime primitive Liouville arguments | **new proved_lemma / strengthening** |
| current TT/Guo/KMT/Menon theorems close (685.4) | **NO legal attachment identified** |
| aggregate sparse-progression two-Liouville theorem (685.4) | **OPEN / narrowest remaining input** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 11. Provenance

Blind inputs and local artifacts:

```text
0f1b542549c404ac4ee91f7d953216e3f68b6fa1c739132f4dce84a3f149c0a8  tasks/G685.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
54c6534daf940c849172adc3a42b3b5d4203b1711e49b7832a56282bc640e37c  Route329
32e90abbd4508c430e4cb5ca6de556ed30f26d4e4e7fc44362c8bc4b5549e3ae  Route331
8ead1d883b3b8ddd7129231cf0c19282ce5e20d2ad7034127d469ce603852530  Route308
0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b  G647 RESULT
1d590c75a93787422b729dfaa9ad00300eaaf3a4b6b076cce6d5898d3e9ac966  G659 RESULT
b38c3d166c3a15a32529c789dda56621f4bb6dbcd64ead4bb66d91db984e2318  G668 RESULT
dccb9b6be0a7a388bc705dc5f7a994d015877acdf9842264e341b52304e6aab5  Route287
3d805ffa15a7c35cebf1c068591423251b447560610aa99c195efad78bbe510c  checker.py at blind freeze
4e2eed6ad32de4f9ac6af6ea11a48304faff90a2da75ae145ee536b0180f730b  PROVISIONAL.md
```

Post-freeze comparison:

```text
2403bf398d40d3713ae31e738cc6ab6f55ab36795d1a603735b65c7c58c44a4d  G681 RESULT
2bcca8b5f1ba00a3b042d2589a4b6724efca8defb9ec08156c220c709a9a21d6  Route340
c5fb8a4fc1697f41b7e54d0473bb0163feda3cfa4ce90cb4a2d58aad3364da7d  Route341
```

No withdrawn/corrected theorem is used positively. No target averaging is introduced. No external analytic theorem is used to prove the new structural lemmas.

---

## Bottom line

G685 supplies the requested strict-blind independent replay and **certifies Route340's structural reduction**. The hard four-Möbius packet is exactly a two-Liouville standard-shift packet; logarithmically large cross gcds are deletable before signs are spent.

The additional primitive normalization is

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda\!\left(\frac{En'}{gh}\right)
 \lambda\!\left(\frac{En'}{gh}+c_2s\right),
\qquad r=ghs,
}
\]

and the actual same-side-layer sampling is

\[
\boxed{
\frac{En'}{gh}=M_0-\frac{EE'}g\,\ell.
}
\]

So the remaining ordinary-H4 obstacle is now a very specific fixed-target, weighted, macroscopic sparse-progression **two-point Liouville covariance**, aggregated over the exact physical determinant family. No audited theorem currently supplies the needed arbitrary-log saving.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
