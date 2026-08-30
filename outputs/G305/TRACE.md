# G305 TRACE — incomplete spectral/Kuznetsov attack without full completion

Date: 2026-08-30
Durable child: `goldbach-g305-260830`
Logical session: `s_6f93c8970cc1d666096ab43a`
Role: research / theorem-interface audit

## 0. Scope and discipline

- Read `tasks/G305.md` and `00_RESEARCH_PROTOCOL.md` first.
- Read current parent synthesis Routes116--126 as relevant, with Route125/G273 as the immediate input.
- No sibling-independent-duplicate restriction occurs in G305; nevertheless no unrelated sibling output was used.
- All project writes by this child are confined to `outputs/G305`.
- No Lean/lake command and no push was used.
- The even Goldbach target `N` remains fixed throughout.
- No positive Cauchy/BDH replacement of the signed outer `a`/modulus family is used as a purported solution. Whenever a positive norm is introduced only to test a published theorem, the resulting loss is explicitly charged.

## 1. Exact inherited Route125 family

Route125, checked against its primary child `outputs/G273/RESULT.md` and `TRACE.md`, starts from the exact logarithmic lift

\[
\mu(y)=-\frac{1}{\log y}\sum_{mf=y}\kappa(m)\log f,
\qquad \kappa:=\mu*\mu,
\tag{1.1}
\]

for `y>1`. A smooth dyadic component of the fixed-target centered core therefore has

\[
-\sum_{ab+mf=N}\mu(a)\kappa(m)
\frac{\log b\log f}{\log(mf)}W(a,b,m,f).
\tag{1.2}
\]

After the finite separation of the harmless logarithmic amplitude, put

\[
g=(a,m),\qquad a=gc,\quad m=gu,\quad N=g\theta,
\qquad (c,u)=1.
\tag{1.3}
\]

On a dyadic box

\[
c\asymp C:=A/g,\qquad u\asymp U:=M/g,\qquad f\asymp F,
\tag{1.4}
\]

the equation is

\[
cb+uf=\theta.
\tag{1.5}
\]

Poisson in the smooth variable `f` gives, for nonzero frequencies,

\[
e\!\left(\theta h\frac{\bar u}{c}\right),
\qquad
H\asymp \frac{c}{F}\asymp\frac{C}{F}
       \asymp\frac{CU}{\theta}
       \asymp\frac{AM}{gN}.
\tag{1.6}
\]

Up to separated smooth factors and powers of `log N`, a theorem-facing block is therefore

\[
\boxed{
\mathcal T_g
\asymp \frac{F}{C}
\sum_{c\asymp C}\alpha_c
\sum_{\substack{u\asymp U\\(u,c)=1}}\beta_u
\sum_{0<|h|\asymp H}\nu_h
e\!\left(\theta h\frac{\bar u}{c}\right),
}
\tag{1.7}
\]

where

\[
\alpha_c=\mu(gc)\times(\text{smooth factor}),
\qquad
\beta_u=\kappa(gu)\times(\text{smooth factor}),
\tag{1.8}
\]

and `|nu_h|` is bounded with `||nu||_2 << H^{1/2} log(N)^{O(1)}`. The `F/C` notation means the dyadic size of the exact Poisson factor `F/c`; the variation in `c/C` is absorbed into the smooth coefficient.

The coefficient norms inherited from G273 are

\[
\|\alpha\|_2\ll C^{1/2},
\qquad
\|\beta\|_2\ll U^{1/2}(\log N)^{O(1)}
\tag{1.9}
\]

(up to divisor factors from `g`, whose total over `g|N` is `N^{o(1)}`). The target appears only through the fixed phase parameter

\[
\theta=N/g.
\tag{1.10}
\]

If `H<N^{-eta}` by a fixed power, nonzero frequencies are already rapidly negligible. Thus G305 is relevant only in the genuine off-zero range

\[
H\gtrsim1,\qquad CU\gtrsim\theta,
\tag{1.11}
\]

which at power scale is `alpha+beta>=1` when `C=N^alpha`, `U=N^beta`, ignoring subpower gcd factors.

Bettin--Chandee Theorem 1 was independently re-read from the cached primary TeX `literature/bettin_chandee_1502.00769_source`, lines corresponding to theorem label `thm:boundTri`. It accepts arbitrary dyadic coefficient sequences and fixed nonzero phase parameter, and gives the exact trilinear reciprocal-fraction bound used in Route125. Their proof itself applies Cauchy internally; this is legal because it is already accounted for in the published theorem. Route125's power-saving region and its first failure at `A~N^{1/2}`, `M>=N^{10/19+o(1)}` are therefore retained as the baseline.

## 2. Exact completion identity and the modulus-dependent Fourier array

For a single separated block define, for every modulus `c`,

\[
B_c(r):=
\sum_{\substack{u\asymp U\\(u,c)=1}}
\beta_u e(-ru/c),
\qquad r\pmod c.
\tag{2.1}
\]

With

\[
S(r,k;c):=\sum_{x\bmod c}^{*}e((rx+k\bar x)/c),
\tag{2.2}
\]

finite Fourier orthogonality gives the exact identity

\[
\boxed{
\sum_{\substack{u\asymp U\\(u,c)=1}}
\beta_u e(k\bar u/c)
=\frac1c\sum_{r\bmod c}B_c(r)S(r,k;c).
}
\tag{2.3}
\]

Thus (1.7) becomes schematically

\[
\boxed{
\mathcal T_g
=F\sum_{c\asymp C}\frac{\alpha_c}{c^2}
\sum_{r\bmod c}B_c(r)
\sum_{h\asymp H}\nu_h S(r,\theta h;c),
}
\tag{2.4}
\]

up to the already-separated smooth/logarithmic factors and the two signs of `h`.

This is the exact theorem-facing completed family for G305. Two features are simultaneous:

1. the dual variable has the **full length `r mod c`**, hence length `asymp c`;
2. the coefficient vector `B_c(r)` is **different for every modulus `c`**.

The second point is not cosmetic. By the inverse orthogonality that proved (2.3), retaining the exact `c`-dependence and summing the `r` variable gives

\[
\frac1c\sum_{r\bmod c}B_c(r)S(r,k;c)
=\sum_u\beta_u e(k\bar u/c),
\tag{2.5}
\]

which is exactly the original incomplete reciprocal-fraction sum. Hence there is a sharp completion--uncompletion dichotomy:

- preserve the coherent family `B_c`: one has not gained a standard Kuznetsov coefficient geometry; summing it exactly returns (1.7);
- replace `B_c` by a modulus-independent positive majorant/energy estimate: the full dual length `c` is exposed and the Route125 gain is lost unless a genuinely stronger theorem compensates.

This is the first exact obstruction requested in G305.

## 3. Exact energy of the completed coefficients

Let

\[
b_c(x):=\sum_{\substack{u\asymp U\\u\equiv x\pmod c}}\beta_u,
\qquad x\pmod c.
\tag{3.1}
\]

Then `B_c` is the finite Fourier transform of `b_c`, so Parseval gives

\[
\sum_{r\bmod c}|B_c(r)|^2
=c\sum_{x\bmod c}|b_c(x)|^2.
\tag{3.2}
\]

Cauchy only inside each residue class yields the exact upper-energy ledger

\[
\sum_r|B_c(r)|^2
\ll c(1+U/c)\|\beta\|_2^2.
\tag{3.3}
\]

Since `||beta||_2^2 << U log(N)^{O(1)}`,

\[
\boxed{
\|B_c\|_2
\ll
\begin{cases}
(cU)^{1/2}(\log N)^{O(1)},&U\le c,\\
U(\log N)^{O(1)},&U\ge c.
\end{cases}}
\tag{3.4}
\]

At the central root `U~c`, this is exactly the full-dual `~c` norm observed in Route125/G273. In the previously-uncontrolled large-`M` sector, `U>c` can only worsen this completion energy.

## 4. Standard Kuznetsov does not accept (2.4) before this loss

A current primary-source formulation was checked in Blomer--Risager--Shparlinski, *Triple sums of Kloosterman sums and the discrepancy of modular inverses*, arXiv:2411.17823, Lemma `lem2a` (published as Lemma 4.3). It has the standard shape

\[
\sum_{c\ge1}\frac{1}{c}S(m,\pm n;c)
V(4\pi\sqrt{mn}/c)
=\int \rho_\varpi(m)\rho_\varpi(n)\widecheck V^\pm(\varpi)d\mu(\varpi),
\tag{4.1}
\]

with a spectral large sieve for a **single coefficient sequence in the Fourier index**. The arithmetic indices `(m,n)` on the Kloosterman side are independent of the modulus `c`.

In (2.4), by contrast, the `r`-sequence is `B_c(r)`, which depends on precisely the modulus over which Kuznetsov would sum. There is no legal substitution of `B_c` into (4.1) as a single fixed sequence. Expanding `B_c` in its defining `u`-sum and then performing the complete `r`-sum gives (2.5), i.e. undoes the completion. Applying Cauchy/absolute values first to break the `c`-dependence is exactly the full-dual positive loss the task asks not to hide.

Thus a "smooth incomplete Kuznetsov" is not obtained from the standard formula merely by keeping the original incomplete weight: the missing theorem would have to accept a **modulus-dependent Fourier family with coherent origin (2.1)**.

## 5. New 2025/2026 complete-Kloosterman theorems: full exponent ledger

The strongest recent complete-Kloosterman bilinear results were checked because they could in principle compensate for the full-dual length.

Write

\[
C=N^\alpha,\qquad U=N^\beta,\qquad
H=N^\eta,\qquad \eta=\alpha+\beta-1,
\tag{5.1}
\]

at power scale. The Route111/125 post-BV range has

\[
\alpha\ge 1/2-o(1).
\tag{5.2}
\]

The external completed factor is `F/c^2` for unnormalised Kloosterman sums, and

\[
FH\asymp C.
\tag{5.3}
\]

All `g|N`, dyadic, sign, logarithmic, and primitive-gcd decompositions cost only `N^{o(1)}`. For the following negative test I even grant the most favorable primitive/unit situation `(theta,c)=1`; nonprimitive strata cannot rescue a fixed-modulus theorem whose best-case restored exponent is already too large.

### 5.1 Pascadi 2026, Theorem 7.8 (`thm:MN-bilinear-forms-general`)

Primary source: Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, arXiv:2511.08445, published GAFA 2026. The full current source was archived in `outputs/G305/sources/pascadi/`.

Theorem 7.8(i) allows arbitrary complex coefficients and `M,N<=c`, with unit fixed multiplier, and gives

\[
\|a\|_2\|b\|_2 c^{o(1)}\sqrt{MNc}
\left[
\frac{c^{(11+53\delta)/64}}{(MN)^{3/16}}
+\frac{c^{(1-\delta)/6}}{\widetilde N^{1/3}}
+\frac{c^{(4-\delta)/12}}{\widetilde M^{1/6}\widetilde N^{1/2}}
+\frac{c^{11/24}}{(MN)^{1/2}}
\right],
\tag{5.4}
\]

for `0<=delta<=1/24`, `tilde M=max(M,N)`, `tilde N=min(M,N)`.

Map the complete dual length to theorem length `M_P=C`, the Poisson frequency to `N_P=H` (always `H<=C` because `F>=1`). The **third term** in (5.4) is already fatal after restoring all `C` moduli.

If `U<=C`, (3.4) gives `||B_c||_2 << (CU)^{1/2}`. Multiplying (5.4) by `F/c^2` and summing `c~C` by the only fixed-modulus theorem-facing bound gives the power exponent

\[
\boxed{
E_{P,3}^{U\le C}
=\frac76\alpha-\frac{\delta}{12}\alpha+\frac12.
}
\tag{5.5}
\]

If `U>=C`, use `||B_c||_2<<U`; the corresponding exponent is

\[
\boxed{
E_{P,3}^{U\ge C}
=\frac23\alpha+\frac12\beta+\frac12
-\frac{\delta}{12}\alpha.
}
\tag{5.6}
\]

Both are monotone in the relevant post-BV ranges. At the most favorable corner

\[
\alpha=\beta=\frac12,\qquad \delta=\frac1{24},
\]

both equal

\[
\boxed{623/576=1.081597\ldots>1.}
\tag{5.7}
\]

Thus even the 2026 arbitrary-modulus fixed-`c` theorem cannot deliver `o(N/log N)` after the outer modulus family is restored. The failure is not lack of a saving inside one modulus; it is the `C`-family count coupled to the full dual length.

Pascadi's modulus-average Corollary 7.9 (`cor:MN-bilinear-forms-avg-c`) was also checked. It permits coefficients depending on `c` only when dominated pointwise by fixed envelope sequences and averages absolute values over `c~C` divisible by a common `q`. For the Route125 family there is no common divisor to exploit, so the uniform specialization is `q=1`, `d=f=1`. With the full dual length `M=C` and `N=H`, its first displayed branch contains

\[
\left(H+1+1\right)^{1/6}\ge1,
\tag{5.8}
\]

so it gives no saving even before accounting for the envelope loss. Moreover, the natural information on `B_c` is the per-modulus energy (3.3), whereas a fixed pointwise envelope only gives

\[
|B_c(r)|\le \|\beta\|_1\ll U(\log N)^{O(1)},
\tag{5.9}
\]

whose envelope `l2` norm over a full `r` interval is `~U C^{1/2}`, much worse than (3.4) when `U<=C`.

### 5.2 Milićević--Qin--Wu 2025, Theorem 1.1

Primary source: Djordje Milićević, Xinhua Qin, Xiaosheng Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550. Current source archived in `outputs/G305/sources/mqw/`.

Theorem 1.1 (`thmmain`) treats the normalized kernel `K(*;q)=S(*,1;q)/sqrt(q)`, arbitrary complex sequences, a fixed unit multiplier, and a fixed arbitrary modulus `q`, under

\[
1\le M\le Nq^{1/4},\qquad M^{7/5}N<q^{3/2},
\qquad MN\le q^{5/4}.
\tag{5.10}
\]

Its first saving term is

\[
M^{-1/2}q^{1/6}.
\tag{5.11}
\]

In the applicable part of our geometry, take `M=H`, `N=C`, `q=C`. Restoring the `C` moduli and the completion energy gives the fatal exponents

\[
\boxed{
E_{MQW,1}^{U\le C}=\frac76\alpha+\frac12,
}
\tag{5.12}
\]

and

\[
\boxed{
E_{MQW,1}^{U\ge C}=\frac23\alpha+\frac12\beta+\frac12.
}
\tag{5.13}
\]

At the favorable root corner both equal

\[
\boxed{13/12=1.083333\ldots>1.}
\tag{5.14}
\]

The other terms can save power in isolation, but a sum of positive upper-bound terms is controlled by the largest/fatal one. MQW is a fixed-modulus theorem and supplies no signed outer-`c` cancellation.

The exact rational calculations (5.5)--(5.14) are checked by `outputs/G305/exponent_ledger.py`.

### 5.3 Dong--Robles--Zeindler 2026 status

The current arXiv record for arXiv:2601.00292 explicitly states that a missing factor `L^2` changes `L^5` to `L^7`; the remainder of the argument is valid but **does not yield the claimed improved bound**. Therefore its headline improvement over Bettin--Chandee is not a legal positive input for G305. No result from that claimed improvement is used here.

## 6. Reciprocity before completion

For `(u,c)=1`, elementary reciprocity gives

\[
\frac{\bar u}{c}+\frac{\bar c}{u}\equiv\frac1{cu}\pmod1,
\tag{6.1}
\]

hence

\[
\boxed{
 e\!\left(\theta h\frac{\bar u}{c}\right)
=e\!\left(-\theta h\frac{\bar c}{u}
          +\frac{\theta h}{cu}\right).
}
\tag{6.2}
\]

The second term is a smooth reciprocal perturbation; it does not create a new oscillatory family. The main inverse has merely moved from `u mod c` to `c mod u`.

If one now tries to create Kloosterman sums by completing the rough `c`-sum modulo `u`, define

\[
A_u(r)=\sum_{c\asymp C}\alpha_c e(-rc/u).
\tag{6.3}
\]

The dual variable has full length `r mod u`, and `A_u(r)` depends on the modulus `u`. Thus the same obstruction reappears with `C,U` interchanged. In the intended large-`U`/short-`F` sector this is worse, because the new full dual modulus is the larger variable.

This also agrees with Bettin--Chandee's own reciprocity step in their primary proof: their Theorem 1 is already symmetric enough to exploit this legal swap, and Route125's exponent boundary is not bypassed by applying reciprocity one more time.

## 7. Delta/circle method test

A delta-symbol insertion into the exact lifted equation

\[
cb+uf=\theta
\tag{7.1}
\]

introduces an artificial modulus `q` and a reduced residue `d mod q`, schematically

\[
\delta(cb+uf-\theta)
\leadsto
\sum_q w_q\sum_{d\bmod q}^{*}
 e(d(cb+uf-\theta)/q).
\tag{7.2}
\]

Poisson in the already-smooth `b,f` variables gives dual residues `r,s` satisfying, on primitive strata,

\[
r\equiv dc\pmod q,\qquad s\equiv du\pmod q.
\tag{7.3}
\]

If `(c,q)=1`, solving for `d` gives

\[
d\equiv r\bar c\pmod q,
\tag{7.4}
\]

so the fixed-target factor becomes

\[
 e(-\theta r\bar c/q),
\tag{7.5}
\]

and the two Poisson congruences leave

\[
sc\equiv ru\pmod q.
\tag{7.6}
\]

Thus the delta method has transferred the inverse denominator from the original `c` to the artificial modulus `q`, but the **rough Möbius coefficient remains on the inverted variable `c`**. To apply a standard Kuznetsov formula in `q`, one must complete the `c`-sum modulo `q`; this creates a full `r' mod q` Fourier array depending on `q`. If one declines to complete it, one again has an incomplete reciprocal sum rather than a Kuznetsov Kloosterman family. There is no Voronoi/Hecke transform available for the arbitrary `mu(gc)` or `kappa(gu)` coefficients that would replace this completion.

The `q`-family itself is an additional family count from the delta symbol, not target averaging. Hence the delta method does not remove the first obstruction; it relocates it.

No quantitative delta-method theorem is invoked for a positive estimate here, so no hidden choice of circle-method conductor is used to claim a saving.

## 8. Spectral reciprocity test

A current 2026 spectral-reciprocity source was checked independently: Liyang Yang, *Symmetric Spectral Reciprocity for GL(2) and Uniform Subconvexity*, arXiv:2607.04476, Theorem A (`thmA`). Its datum consists of compatible unitary Hecke characters and Schwartz--Bruhat test functions, and its two sides are explicit spectral fourth moments of `GL(2)` L-functions plus period-integral correction terms.

This is not an arbitrary-sequence reciprocity theorem. In particular:

- `mu(gc)` and `kappa(gu)` are not supplied as Hecke-eigenvalue sequences of the automorphic datum in Theorem A;
- the completed coefficient `B_c(r)` varies with the Kloosterman modulus `c` and is not a Fourier-coefficient sequence of one fixed automorphic representation;
- the theorem transforms structured automorphic fourth moments, not a general trilinear family (2.4).

Therefore there is no legal specialization of Yang's Theorem A that preserves both Route125 arithmetic signs and the `c,u` averaging. This is an interface mismatch before any exponent calculation.

## 9. Zero mode remains outside the spectral attempt

All of G305 concerns the `h!=0` Route125 family. The Poisson zero mode is

\[
Z=\sum_{g\mid N}\sum_{c,u}
\mu(gc)\kappa(gu)\frac1c\widehat\Phi_{c,u}(0)
\tag{9.1}
\]

(up to the separated logarithmic factors). It has no reciprocal phase. Kuznetsov, reciprocal completion, or spectral reciprocity of the nonzero-frequency family does not estimate it. Any global Route111 closure still needs an independent zero-mode argument.

## 10. Weakest genuinely new theorem interfaces

Two related missing interfaces emerge.

### 10.1 Direct incomplete reciprocal theorem

The most economical theorem would preserve (1.7) itself. In the large-`U`/short-`F` range not covered by Route125, uniformly for fixed

\[
\theta=N/g,\quad C=A/g,\quad U=M/g,\quad H\asymp CU/\theta,
\tag{10.1}
\]

one would need, for the **actual signed coefficients** `alpha_c=mu(gc)`, `beta_u=kappa(gu)` and the Route125 smooth frequency weights,

\[
\boxed{
\frac FC
\sum_{c\asymp C}\alpha_c
\sum_{\substack{u\asymp U\\(u,c)=1}}\beta_u
\sum_{h\asymp H}\nu_h e(\theta h\bar u/c)
\ll N^{1-\delta}
}
\tag{10.2}
\]

for some fixed `delta>0` on a region extending beyond the Bettin--Chandee boundary. It must be pointwise in the fixed target parameter; no average in `N` is available.

### 10.2 Fourier-coherent Kuznetsov theorem

A stronger spectral formulation would accept the completed family (2.4) while exploiting that

\[
B_c=\mathcal F_c(\beta|_{(\cdot,c)=1})
\tag{10.3}
\]

coherently across varying moduli. At minimum it would have to use the energy law (3.3) without replacing `B_c` by a fixed pointwise envelope and while retaining the signed `alpha_c` outer sum. Symbolically one wants

\[
\boxed{
F\sum_{c\asymp C}\frac{\alpha_c}{c^2}
\sum_{r\bmod c}B_c(r)
\sum_{h\asymp H}\nu_h S(r,\theta h;c)
\ll N^{1-\delta}.
}
\tag{10.4}
\]

Standard Kuznetsov and the current complete-Kloosterman bilinear theorems do not supply (10.4): the former wants modulus-independent Fourier indices/coefficient sequences, while the latter are fixed-modulus estimates whose savings are defeated by the restored `C` count. Pascadi's current modulus-average corollary does allow controlled `c`-dependence, but only through a common pointwise envelope and gives no saving in the full-dual `M=C`, `q=1` geometry.

This is the cleanest theorem target exposed by G305.

## 11. Primary-source ledger

### Bettin--Chandee
S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769.
- Primary source independently inspected from `literature/bettin_chandee_1502.00769_source`.
- Theorem 1, label `thm:boundTri`, source lines around 200--206.
- Arbitrary dyadic complex coefficient sequences, `(m,n)=1`, fixed nonzero `vartheta`; explicit dependence on `1+|vartheta|A/(MN)`.
- Remark following Theorem 1 permits smooth reciprocal perturbations under derivative control.
- This is the positive Route125 off-zero input, not a new G305 theorem.

### Blomer--Risager--Shparlinski
V. Blomer, M. S. Risager, I. E. Shparlinski, *Triple sums of Kloosterman sums and the discrepancy of modular inverses*, arXiv:2411.17823 / JLMS 112 (2025).
- Current source archived under `outputs/G305/sources/brs/`.
- Lemma `lem2a` (published Lemma 4.3): standard Kuznetsov formula plus spectral large sieve.
- Kloosterman indices are fixed independently of modulus; large-sieve coefficient sequence is one sequence independent of modulus.
- Used only to certify the standard Kuznetsov theorem interface.

### Milićević--Qin--Wu
D. Milićević, X. Qin, X. Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550.
- Source archive SHA-256 `FC8B7D99111A07E4A5137A517839805BCD5C4A3FB320643803F8699319AC5DEF`.
- TeX SHA-256 `223B12EAC4148B448B4D4F34C8CF8884A9743A2AA51D0489E538DDCB9C379E5F`.
- Theorem 1.1, label `thmmain`, source lines 112ff.
- Fixed arbitrary modulus `q`; arbitrary coefficient sequences; multiplier coprime to `q`; normalized Kloosterman kernel; range conditions (5.10).
- Used only for the negative fixed-modulus exponent test.

### Pascadi
A. Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, arXiv:2511.08445, GAFA (published 21 Aug 2026).
- Source archive SHA-256 `22386753C9E4F43DDAA49B2E43CC97E33DBC4F5BF923A63600CA545BC54EC503`.
- TeX SHA-256 `89BBB2E677D13D8F1F8A0B6E5F3C95BBAAF9152BB67BB6F628A3D5927330425B`.
- Theorem 7.8, label `thm:MN-bilinear-forms-general`: arbitrary sequences, fixed modulus, unit fixed multiplier, exact four-term bound (5.4).
- Corollary 7.9, label `cor:MN-bilinear-forms-avg-c`: modulus average with coefficient arrays depending on `c` only under fixed pointwise envelopes and a common divisor `q|c`.
- Both tested with all outer family counts restored.

### Yang
L. Yang, *Symmetric Spectral Reciprocity for GL(2) and Uniform Subconvexity*, arXiv:2607.04476.
- Source archive SHA-256 `6971449A5F7D72C6DA9EF92B04EE3359D9EC5A509D6E2470C7BC96836BCA3D6E`.
- TeX SHA-256 `3F722A2558E61E9D08F87DC192BD7B2D52772705839568653655D0FF5CA5E350`.
- Theorem A, label `thmA`, is a reciprocity identity for structured automorphic `GL(2)` fourth moments attached to Hecke-character/Schwartz data.
- Not applicable to the arbitrary Möbius/convolution coefficients or modulus-dependent completed array (2.1).

### Dong--Robles--Zeindler
A. Dong, N. Robles, D. Zeindler, *Bilinear forms with Kloosterman fractions and applications*, arXiv:2601.00292.
- Current arXiv record checked on 2026-08-30.
- Author e-print comment states a missing factor `L^2` changes `L^5` to `L^7`; the argument no longer yields the claimed improved bound.
- No claimed improved theorem from this paper is used.

## 12. Classification

- Route125 exact incomplete family (1.7): **proved / inherited and independently audited**.
- Completion identity (2.3)--(2.4): **proved lemma**.
- Modulus-dependent full-dual coefficient obstruction: **proved structural lemma**.
- Completion--uncompletion identity (2.5): **proved exact no-go mechanism for standard Kuznetsov interface**.
- Completed coefficient energy (3.3)--(3.4): **proved lemma**.
- Pascadi 2026 fixed-modulus exponent test: **literature-dependent negative certificate**, exact rational ledger checked.
- Pascadi modulus-average corollary closes the gap: **NO**; `q=1`, full-dual geometry has no saving and envelope condition is additionally lossy.
- MQW 2025 fixed-modulus theorem closes the gap: **NO**; fatal exponent `>=13/12` at the best post-BV corner.
- reciprocity-before-completion creates a better spectral geometry: **NO**; it swaps the same full-dual/modulus-dependent obstruction to the other variable.
- delta method creates a better spectral geometry: **NO direct closure**; after Poisson the rough Möbius variable is inverted modulo the artificial `q`, so completion recreates a full `q` dual array depending on `q`.
- Yang 2026 spectral reciprocity applies to the Route125 coefficients: **NO**, automorphic-data/interface mismatch.
- Route125 zero mode: **OPEN**.
- large-`M` / short-`F` off-zero sector beyond Bettin--Chandee: **OPEN**.
- Goldbach conjecture: **OPEN**.
