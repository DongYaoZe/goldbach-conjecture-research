# G685 PROVISIONAL — strict-blind H4 cross-Liouville sparse-progression reduction

Date: 2026-08-31
Durable child: `goldbach-g685-260831`
Blind fence: **before this file is frozen, do not read outputs/G681, Route340, Route341, or derivatives.**

## Verdict before unblinding

**NEW PROVED STRUCTURAL REDUCTION + CROSS-GCD INCIDENCE DELETION; NO WHOLE-H4 CLOSURE.**

Starting only from the hostile-certified Route329/331 frontier and the exact tau-Plancherel four-Mobius packet, the ordinary H4 off-diagonal admits a sharper exact reduction than the earlier growing-slope two-Mobius formulation:

1. both logarithmically large *cross* gcds are arbitrary-log incidence-negligible before any Möbius sign is spent;
2. the four physical Möbius signs compress **exactly** to a two-point Liouville correlation;
3. for fixed cleaned geometry, the two Liouville arguments are sampled on one exact sparse arithmetic progression with modulus/step
   \[
   \boxed{M_{\rm sp}=EE'/g=gXX'};
   \]
4. the Liouville shift is exactly the primitive determinant shift
   \[
   \boxed{c_2s}.
   \]

Thus the narrowest remaining theorem is not generic four-point Chowla. It is an arbitrary-log estimate for the **exact physical aggregate of two-point Liouville correlations on these macroscopic sparse progressions**, retaining the fixed adversarial target and the actual tau/Fourier-overlap kernel.

H4 remains OPEN. Binary Goldbach remains OPEN.

---

## 1. Blind inherited packet

For one fixed hard target-gcd state `(d,e)` and one descended `k`, the affine fibre is

\[
E_t=E_*+at,\qquad n_t=n_*-kt,\qquad kE_t+an_t=c_2,
\]

of length

\[
T\asymp Y/(dK).
\]

Tau-Plancherel gives, for `r\ne0`,

\[
E'=E+ar,\qquad n'=n-kr,
\]

and the exact physical sign

\[
\boxed{\mu(E)\mu(E')\mu(n)\mu(n')}.
\]

The determinant is

\[
\boxed{En'-E'n=-c_2r}.
\]

All statements below stay on the exact populated selector domain, including squarefree support, target coprimality, `(a,E)=(a,E')=1`, `(k,n)=(k,n')=1`, the target sieve, one-count conditions, smooth support, and the actual punctured tau/Fourier-overlap kernel.

Route331 permits the exact same-side gcd peel

\[
g=(E,E'),\qquad h=(n,n'),\qquad (g,h)=1,\qquad r=ghs,
\]

with

\[
E=gX,\quad E'=gX',\quad n=hY,\quad n'=hY',
\]

\[
(X,X')=(Y,Y')=1,
\]

and

\[
\boxed{XY'-X'Y=-c_2s}.
\]

The large same-side gcd tails and the logarithmically thin primitive determinant band are already deleted absolutely by Route331 before any sign is spent.

---

## 2. New cross-gcd incidence deletion

Define the two opposite-endpoint cross gcds

\[
\boxed{p=(E,n'),\qquad q=(E',n)}.
\]

The same-endpoint gcds are exactly one:

\[
(E,n)=(E',n')=1.
\]

Indeed any common divisor of `E,n` divides `c_2=kE+an`, while the inherited target-coprime selector gives `(E,c_2)=1`; the shifted endpoint is identical.

### 2.1 Exact two-dimensional incidence for `p`

Use endpoint coordinates

\[
x=t,\qquad y=t+r.
\]

Then

\[
p=(E_x,n_y),\qquad E_x=E_*+ax,\qquad n_y=n_*-ky.
\]

If the exact gcd equals `D`, then the populated selectors force `(D,a)=(D,k)=1`. Hence

\[
D\mid E_x
\]

selects at most one residue class of `x mod D`, and

\[
D\mid n_y
\]

selects at most one residue class of `y mod D`. For `G\le D\le T`, the number of endpoint pairs is therefore

\[
O\!\left(\left(\frac TD+1\right)^2\right).
\]

Summing exact gcd layers gives

\[
\#\{G\le p\le T\}
\ll
\frac{T^2}{G}+T\log(2T)+T.
\]

For `p>T`, fix `x`. Since `p` is then a divisor of the fixed squarefree integer `E_x` and `y` lies in an interval shorter than `p`, each divisor `p>T` permits at most one `y`. Thus

\[
\#\{p>T\}
\ll T\max_x\tau(E_x)
=T N^{o(1)}.
\]

On the inherited strict macroscopic H4 cell, `T` is a fixed positive power up to subpower factors, so `T N^{o(1)}` and `T\log T` are fixed-power smaller than `T^2`.

Therefore, after restoring the fixed legal tau/localizer absolute weight budget `L^{C_*}`, for every requested `A` one may choose fixed `B=B(A,C_*)` so that

\[
\boxed{p\ge L^B}
\]

is `O_A(T^2L^{-A})` per `k`. The identical argument applies to `q`.

After summing the `K/e` physical `k` values, both cross-gcd tails are arbitrary-log negligible relative to the natural mean-square scale

\[
\boxed{(K/e)T^2=Y^2/(d^2eK)}.
\]

No Möbius sign is used in this deletion; all physical selectors and kernels are only bounded absolutely.

**Classification:** `proved_lemma` on the maintained strict macroscopic H4 cell.

### 2.2 Cross congruences

The exact cross gcds also satisfy useful congruences. If `p=(E,n')`, then

\[
\boxed{akr\equiv c_2\pmod p},
\]

while for `q=(E',n)` one has

\[
\boxed{akr\equiv -c_2\pmod q}.
\]

Thus the exact target-coprime selectors force

\[
(pq,akr c_2)=1.
\]

These congruences are not needed for the tail deletion above, but record the exact cross-incidence geometry.

---

## 3. Exact C4 gcd anatomy

Because the four endpoint integers are squarefree, and because same-endpoint gcds are one, the six pairwise gcds consist exactly of the four allowed opposite/same-side edges

\[
g=(E,E'),\quad h=(n,n'),\quad p=(E,n'),\quad q=(E',n).
\]

They are pairwise coprime. Hence there are squarefree integers `A,B,C,D`, pairwise coprime, such that

\[
\boxed{
E=gpA,\qquad E'=gqB,\qquad n=hqC,\qquad n'=hpD.
}
\]

The determinant becomes

\[
\boxed{p^2AD-q^2BC=-c_2s}.
\]

Every gcd factor `g,h,p,q` occurs twice in the four-Möbius product, so it squares out algebraically:

\[
\mu(E)\mu(E')\mu(n)\mu(n')
=
\mu(A)\mu(B)\mu(C)\mu(D).
\]

This is exact factorization, not cancellation.

**Classification:** `proved_lemma`.

---

## 4. Exact two-point Liouville compression

The C4 peel is useful for anatomy, but complete multiplicativity yields an even cleaner identity that does **not** require setting the remaining small cross gcds to one.

On squarefree support, `mu(z)=lambda(z)`. Therefore

\[
\begin{aligned}
\mu(E)\mu(E')\mu(n)\mu(n')
&=\lambda(X)\lambda(X')\lambda(Y)\lambda(Y')\\
&=\lambda(X'Y)\lambda(XY').
\end{aligned}
\]

Define

\[
\boxed{Z:=X'Y=\frac{E'n}{gh}}.
\]

Since

\[
XY'-X'Y=-c_2s,
\]

one has

\[
\boxed{XY'=Z-c_2s}.
\]

Hence the full physical sign is exactly

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(Z)\lambda(Z-c_2s).
}
\]

Equivalently, using the exact cross gcds,

\[
Z=q^2BC,\qquad Z-c_2s=p^2AD,
\]

and the square factors disappear because `lambda(p^2)=lambda(q^2)=1`.

This is a genuine two-point completely multiplicative correlation with additive shift `c_2s`.

**Classification:** `proved_lemma`.

---

## 5. Exact physical sparse progression

Fix a surviving outer state `(d,e)`, exact same-side layer `(g,h)`, and a fixed endpoint pair `(E,E')` with

\[
E'=E+ar,\qquad r=ghs.
\]

The endpoint equation and `(a,E)=1` force

\[
k\equiv\kappa:=c_2\overline E\pmod a.
\]

Write

\[
k=\kappa+aj,
\qquad
q_E=\frac{c_2-\kappa E}{a},
\qquad
q_{E'}=\frac{c_2-\kappa E'}{a}.
\]

Then

\[
n=q_E-Ej,\qquad n'=q_{E'}-E'j.
\]

Imposing the exact same-side gcd `h=(n,n')` gives one class

\[
j\equiv j_0\pmod h,
\]

so

\[
\boxed{k=k_0+ah\ell}
\]

for integers `ell` in the exact physical interval, of natural length

\[
\boxed{J\asymp K/(aeh)}
\]

before harmless smooth endpoint trimming.

Now put

\[
Z_\ell:=\frac{E'n_\ell}{gh}.
\]

Since increasing `ell` by one increases `k` by `ah`, the endpoint formula `n=(c_2-kE)/a` gives

\[
\boxed{
Z_{\ell+1}-Z_\ell=-\frac{EE'}g=-gXX'.
}
\]

Thus for some exact starting residue `Z_0`, the Liouville arguments are

\[
\boxed{
Z_\ell=Z_0-M_{\rm sp}\ell,
\qquad
Z_\ell-c_2s,
\qquad
M_{\rm sp}:=\frac{EE'}g=gXX'.
}
\]

The physical four-sign packet therefore becomes exactly

\[
\boxed{
\sum_{\ell\in I_{\rm phys}}
\lambda(Z_0-M_{\rm sp}\ell)
\lambda(Z_0-M_{\rm sp}\ell-c_2s)
W_{\rm phys}(\ell),
}
\]

with all arithmetic selectors retained.

Here `W_phys` is not an arbitrary sequence: it is the pullback of the actual smooth/log factors and the punctured tau/Fourier-overlap kernel. In particular

\[
m_\ell=de\,k_\ell E,
\qquad
m'_\ell=de\,k_\ell E',
\]

while the ratio-frequency difference is

\[
\log(k_\ell/E)-\log(k_\ell/E')=\log(E'/E),
\]

independent of `ell`. This last identity is structural only; it does not by itself supply cancellation.

**Classification:** `proved_lemma`.

---

## 6. Current theorem interface checked blind

No external theorem is used positively in Sections 2--5.

Direct current-source checks show no black-box theorem matching the exact remaining object:

- Tao--Teravainen, arXiv:2512.01739v2, gives quantitative two-point multiplicative correlations with small/polylogarithmic progression data and an exceptional set of scales; the G685 common progression coefficient `M_sp=EE'/g` is macroscopic and the Goldbach target scale is fixed adversarially.
- Guo, arXiv:2608.23500, gives strong **logarithmically/harmonically weighted** Liouville two-point estimates uniformly over growing additive shifts, but not an ordinary-weight correlation restricted to one macroscopic sparse progression with coefficient `M_sp`.
- Klurman--Mangerel--Teravainen, arXiv:1909.12280, controls one-point multiplicative-function variance over residue classes for almost all moduli. It is not a two-point Liouville covariance theorem in one prescribed residue class, and its almost-all-modulus quantifier cannot be substituted for the fixed physical modulus.

Therefore no source-legal whole-H4 saving is obtained from these results.

**Classification:** literature-interface no-go only; no impossibility theorem is claimed.

---

## 7. Narrowest remaining theorem

Let `Omega_clean(d,e)` denote the exact off-diagonal H4 family after Route329/331 deletions and the new cross-gcd restriction

\[
p,q<L^{B(A)}.
\]

For each physical tuple use the exact sparse-progression coordinates above. A sufficient and parent-safe missing input is

\[
\boxed{
\sum_{\Omega_{\rm clean}(d,e)}
\lambda(Z_\ell)\lambda(Z_\ell-c_2s)
W_{\rm phys}(\ell)
\ll_A
\frac{Y^2}{d^2eK}L^{-A-C},
}
\]

for every requested `A`, with one fixed spare `C` for the already-certified `(d,e)`/tau/localizer restoration.

This theorem may exploit cancellation across the whole physical `(g,h,E,E',s,ell)` family. It is strictly weaker than requiring a pointwise Chowla estimate for every single sparse progression.

A stronger reusable but unnecessary pointwise target would be, for each cleaned fixed geometry,

\[
\sum_{\ell\in I_{\rm phys}}
\lambda(Z_0-M_{\rm sp}\ell)
\lambda(Z_0-M_{\rm sp}\ell-c_2s)
W_{\rm phys}(\ell)
\ll_A J L^{-A}.
\]

The aggregate theorem is the narrower honest target.

**Status:** OPEN.

---

## 8. Blind exact diagnostic

`outputs/G685/checker.py` checks the C4 gcd anatomy, primitive determinant, cross-square factors, exact Liouville compression, and sparse-progression step on finite populated squarefree configurations.

Current output:

```text
G685 exact C4/Liouville cases: 40280
G685 sparse-progression step comparisons: 2738
G685 blind structural checker: PASS
```

The computation is diagnostic only; Sections 2--5 are proved algebraically/counting-wise above.

---

## 9. Blind provenance

Read before provisional freeze:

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
3d805ffa15a7c35cebf1c068591423251b447560610aa99c195efad78bbe510c  outputs/G685/checker.py
```

Forbidden comparison sources have not been read as of this provisional write.

---

## Bottom line before unblinding

The strict-blind G685 replay finds a clean exact invariant:

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')
=
\lambda(Z)\lambda(Z-c_2s),
\qquad
Z=\frac{E'n}{gh}.
}
\]

Moreover the physical inner variable samples `Z` on the exact progression

\[
\boxed{Z=Z_0-(EE'/g)\ell}.
\]

Large cross gcds are separately incidence-negligible before signs are spent. The surviving analytic problem is therefore a fixed-target, weighted, macroscopic-modulus sparse-progression two-point Liouville correlation, aggregated over the exact H4 family.

No whole H4 closure is proved. Goldbach remains OPEN.
