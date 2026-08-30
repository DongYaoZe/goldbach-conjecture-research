# G185 RESULT — Deng covers the open root line, but not genuine strict high-high

Date: 2026-08-30  
Durable child: `goldbach-g185-260830`  
Logical session: `s_1f8eecfa6fa3640ed2b8cad3`

## Executive verdict

**PARTIAL POSITIVE / ROUTE095 NEEDS A PROOF REPAIR / NO GOLDBACH CLOSURE.**

Starting from the exact Route088 Poisson normalization and independently checking Deng's 1999 primary theorem, I obtain the following complete fixed-power statement. Put

\[
m=\max(\alpha,\gamma),\qquad n=\min(\alpha,\gamma),
\]

for `A=N^alpha`, `C=N^gamma`. Direct Deng, using the smaller Möbius-divisor scale as modulus, gives a fixed power saving exactly in the open symmetric polygon

\[
\boxed{
n<m,\qquad 2m+n<2,\qquad 4m+6n<5.
}
\tag{D}
\]

The final `N`-power exponents asserted in Route095 are therefore correct. However, its nonprimitive-multiplier inclusion-exclusion is not complete as written. After descending the phase by

\[
r=((N/g)h,a_0),\qquad a_0=rq,
\]

one still has to impose `(c_0,r)=1`; the naive substitution `c_0=en` does not by itself preserve a pure Möbius coefficient. I give below an exact `r`-smooth convolution repair. It introduces an extra controllable tail but **does not shrink (D)**.

After restoring the whole modulus family, the whole Poisson-frequency family, and `g|N`, the two Deng contributions in the orientation `A<C` are

\[
\boxed{
E_{g,1}\ll C A^{1/2}g^{-3/2}N^{o(1)},
\qquad
E_{g,2}\ll A^{6/5}C^{4/5}g^{-2}N^{o(1)}.
}
\tag{1}
\]

Thus the `g` aggregation is harmless at `N`-power accuracy. The polylogarithmically small additive-product shares retained after Route092 change only logarithmic factors, not the exponent polygon.

The principal phase-diagram conclusions are:

1. **Root line:** Deng covers every fixed off-center point of
   \[
   \alpha+\gamma=1,\qquad 0<\alpha,\gamma<1,
   \]
   and certified Bettin--Chandee covers the center `(1/2,1/2)`. Hence Deng wings + BC genuinely cover the **entire open fixed-power root line**. The endpoints `(0,1)` and `(1,0)` are not covered.
2. **Strict high-high:** Deng never enters the sector
   \[
   \alpha>1/2,\qquad\gamma>1/2.
   \]
   Its post-root wing always has `n<1/2`. Route095's phrase that the Deng wings themselves enter “strict high-high” is therefore false under the standard meaning of high-high.
3. **What high-high is covered:** only the existing BC wedge survives:
   \[
   \boxed{
   \frac12<n<\frac{17}{33},\qquad
   n\le m<\frac{17-14n}{19},
   }
   \tag{2}
   \]
   together with the boundary slice `n=1/2`, `1/2<=m<10/19`. Every upper boundary is strict. In particular the diagonal point
   \[
   \boxed{m=n=17/33}
   \]
   is **not** covered, and neither is any diagonal point to its right.
4. **Zero mode:** an independent Mellin/Euler-product audit confirms Route093. A complete smooth `a,c` shell above the promoted subpower cutoff has
   \[
   M_{0,\mathrm{shell}}=O_B(N/\log^B N)
   \]
   for every fixed `B`. Therefore, when the **entire** off-zero shell is controlled by Deng or BC, the complete legal shell is genuinely deletable as a whole.
5. **Still excluded:** fixed/small `d>1` strips (for example `d=3`), the centered `d=1` atom, partial arithmetic subsectors, exponent-equality transition lines, and factor shells below the promoted subpower cutoff remain outside this deletion theorem.

This strengthens the bookkeeping around Route095 but does not move the genuine post-BV strict-high-high frontier. Goldbach remains open.

---

## 1. Primary Deng theorem actually used

I checked Peiming Deng, *On Kloosterman Sums with Oscillating Coefficients*, Canadian Mathematical Bulletin 42 (1999), 285--290, DOI `10.4153/CMB-1999-034-8`, directly from the primary Cambridge PDF.

For positive integers `a,q`, `(a,q)=1`, and

\[
1\le q\le \frac{X}{\log^{3/4}X},
\]

Deng proves

\[
\sum_{n\le X,(n,q)=1}\mu(n)e_q(a\bar n)
\ll
X d(q)
\left(
q^{-1/2}\log^{5/2}X
+q^{1/5}X^{-1/5}\log^{13/5}X
\right).
\tag{3}
\]

The modulus need not be prime. Smooth dyadic weights are obtained from prefix bounds by ordinary partial summation without changing any `N` exponent.

A child-owned copy of the primary PDF is preserved at `outputs/G185/sources/deng_1999.pdf`; its SHA-256 is

`190E399B5F840B1E2E17BF7FA0FBFDAFFF5AE8EEA1034C56E8A02F0AD0C4026B`.

---

## 2. Exact Route088 normalization, including polylog product shares

Use the `d mod a_0` Poisson orientation. On Möbius support write

\[
g=(a,c),\qquad a=ga_0,\quad c=gc_0,\quad N=gN_0.
\]

Then `g,a_0,c_0` are pairwise coprime and

\[
d\equiv N_0\bar c_0\pmod{a_0}.
\]

The nonzero phase is exactly

\[
\boxed{
e_{a_0}(N_0h\bar c_0).
}
\tag{4}
\]

Put

\[
Q=A/g,\qquad X=C/g.
\]

If the two additive-product shares are `lambda,rho` and `P=lambda rho`, the retained Route092 geometry has, at `N`-power accuracy,

\[
L_d\asymp \frac{PN}{C},
\qquad
H_g\asymp \frac{Q}{L_d}\asymp\frac{AC}{gPN}.
\tag{5}
\]

The Fourier transform contributes natural size `L_d`, while Poisson contributes `1/a_0~1/Q`. Restoring the `a_0` family and the `h` family gives

\[
\frac{L_d}{Q}\cdot Q\cdot H_g
=L_dH_g
\asymp Q.
\tag{6}
\]

So a pointwise reciprocal-sum estimate is multiplied by the **outer modulus scale** `Q=A/g`. This is the normalization that any apparent saving must survive.

Equation (6) also shows why Route092's retained product shares do not alter the `N`-power diagram: `P` cancels between `L_d` and `H_g`. If `P>=\log^{-O(1)}N`, only fixed powers of `log N` remain through frequency-block counts and derivative bounds.

The opposite Poisson orientation is exactly the same calculation with `A,C` interchanged.

---

## 3. Nonprimitive numerator: exact descent and the missing coprimality

For fixed `(g,h,a_0)` let

\[
k=N_0h,\qquad r=(k,a_0),\qquad a_0=rq.
\]

Because `a_0` is squarefree,

\[
(r,q)=1,\qquad (k/r,q)=1.
\]

For `(c_0,a_0)=1`, the phase descends exactly:

\[
\boxed{
e_{a_0}(k\bar c_0)=e_q((k/r)\bar c_0).
}
\tag{7}
\]

This produces a primitive Deng numerator modulo `q`. But it leaves both

\[
(c_0,q)=1,\qquad(c_0,r)=1.
\]

Deng supplies the first condition, not the second.

A clean exact repair is to define

\[
\mathcal D(r)=\{d\ge1:p\mid d\Rightarrow p\mid r\}.
\]

Then, prime-by-prime,

\[
\boxed{
\mu(n)1_{(n,r)=1}
=
\sum_{\substack{d\mid n\\d\in\mathcal D(r)}}\mu(n/d).
}
\tag{8}
\]

After `c_0=dn`, every `d in D(r)` is coprime to `q`, so

\[
\overline{c_0}\equiv\bar d\,\bar n\pmod q,
\]

and the inner sum is again a Deng sum, now of length `X/d`, with primitive numerator `(k/r)\bar d`.

Take

\[
Y=\frac{X}{q\log^2N}.
\]

For `d<=Y`, Deng's range holds with logarithmic slack. The semigroup sums satisfy

\[
\sum_{d\in\mathcal D(r)}d^{-1}=N^{o(1)},
\qquad
\sum_{d\in\mathcal D(r)}d^{-4/5}=N^{o(1)}.
\tag{9}
\]

For `d>Y`, a trivial inner estimate plus Rankin gives, for every fixed `0<theta<1`,

\[
\sum_{\substack{d>Y\\d\in\mathcal D(r)}}\frac1d
\ll
Y^{-\theta}N^{o(1)}.
\tag{10}
\]

Hence the extra coprimality-transfer tail has size

\[
\ll X^{1-\theta}q^\theta N^{o(1)}.
\tag{11}
\]

This is the proof repair missing from the short Route095 sketch.

---

## 4. Restoring the nonprimitive multiplier, modulus family, frequency family and `g|N`

Still assume the `A`-orientation, so `Q=A/g` is the modulus-family scale and `X=C/g` the Möbius summation length. Since `q=Q/r`, Deng's two terms at fixed `(a_0,h)` have sizes

\[
XQ^{-1/2}r^{1/2}N^{o(1)},
\qquad
X^{4/5}Q^{1/5}r^{-1/5}N^{o(1)}.
\tag{12}
\]

The first term has a potentially dangerous factor `r^{1/2}`. It is harmless only after averaging the whole modulus family. For fixed `h`,

\[
\sum_{a_0\asymp Q}(N_0h,a_0)^{1/2}
\ll
Q\sum_{d\mid N_0h}d^{-1/2}
\ll QN^{o(1)}.
\tag{13}
\]

The first inequality comes from expanding a square-root gcd by divisors and counting multiples of `d` in the dyadic `a_0` interval. The divisor sum is subpower uniformly for the relevant `h` range.

Now restore the Poisson factor and all `h`. Since `(L_d/Q)H_g~1`, (12)--(13) give exactly

\[
E_{g,1}\ll XQ^{1/2}N^{o(1)}
=CA^{1/2}g^{-3/2}N^{o(1)},
\tag{14}
\]

\[
E_{g,2}\ll Q^{6/5}X^{4/5}N^{o(1)}
=A^{6/5}C^{4/5}g^{-2}N^{o(1)}.
\tag{15}
\]

The transfer tail (11) similarly contributes

\[
E_{g,3}\ll Q^{1+\theta}X^{1-\theta}N^{o(1)}
=A^{1+\theta}C^{1-\theta}g^{-2}N^{o(1)}.
\tag{16}
\]

Thus summing `g|N` changes no `N` exponent. In layers with `H_g<1`, one uses the G165 smooth-Fourier-tail repair rather than a fictitious sub-unit frequency interval.

---

## 5. Direct Deng exponent polygon

Use the favorable orientation in which the modulus exponent is the smaller one:

\[
A=N^n,\qquad C=N^m,\qquad n<m.
\]

The fixed exponent gap gives Deng's range `q<=X/log^(3/4)X` automatically for large `N` after the subpower `g,r` bookkeeping above.

From (14)--(15), the two normalized exponents are

\[
\boxed{
E_{D,1}=m+\frac n2,
\qquad
E_{D,2}=\frac45m+\frac65n.
}
\tag{17}
\]

Therefore the exact fixed-power region is (D):

\[
n<m,\qquad 2m+n<2,\qquad 4m+6n<5.
\]

The tail (16) has exponent

\[
E_{\rm tail}(\theta)=m+n-\theta(m-n).
\tag{18}
\]

Inside (D), necessarily `n<1/2`. If `m+n<=1`, any sufficiently small positive `theta` works. If `m+n>1`, choose

\[
\frac{m+n-1}{m-n}<\theta<1;
\]

this interval is nonempty exactly because `2n<1`. Thus the coprimality repair introduces no smaller fixed-power polygon.

For fixed `n`, the Deng upper envelope is

\[
D(n)=
\begin{cases}
1-n/2,&0\le n\le1/4,\\[4pt]
5/4-3n/2,&1/4\le n<1/2.
\end{cases}
\tag{19}
\]

The two branches meet at `(n,m)=(1/4,7/8)`. Hence the closure of the Deng polygon reaches

\[
\sup(m+n)=9/8,
\]

but the equality boundary itself is not covered.

---

## 6. Exact union with certified BC

In the half-plane `m>=n`, the certified Route088 BC inequalities are

\[
19m+14n<17,
\qquad
8m+7n<8.
\tag{20}
\]

The first inequality is the binding one throughout this half-plane: if it holds, then the second follows because `16m-7n>0`. Thus

\[
B(n)=\frac{17-14n}{19}
\tag{21}
\]

is the BC upper boundary.

The Deng and BC upper envelopes cross exactly at

\[
\boxed{
(n,m)=\left(\frac{27}{58},\frac{16}{29}\right).
}
\tag{22}
\]

The BC polygon first reaches the root line at `n=2/5`, while its diagonal endpoint is

\[
\boxed{n=m=17/33.}
\tag{23}
\]

### Post-root union `m+n>=1`

For `m>=n`, the exact Deng+BC covered region at and above the root is:

\[
\boxed{
\begin{array}{ll}
0<n<1/4:& 1-n\le m<1-n/2,\\[3pt]
1/4\le n<27/58:& 1-n\le m<5/4-3n/2,\\[3pt]
27/58\le n<1/2:& 1-n\le m<(17-14n)/19,\\[3pt]
n=1/2:& 1/2\le m<10/19,\\[3pt]
1/2<n<17/33:& n\le m<(17-14n)/19.
\end{array}
}
\tag{24}
\]

There is no covered post-root point for `n>=17/33`. Reflect (24) across `alpha=gamma` for the other orientation. All upper inequalities are strict.

This is the requested explicit high-level phase diagram.

---

## 7. Root line: yes, modulo the two factor endpoints

Set `m=1-n`, `0<n<1/2`. Then direct Deng gives

\[
E_{D,1}=1-\frac n2<1,
\]

\[
E_{D,2}=\frac45+\frac25n<1.
\tag{25}
\]

So every fixed off-center root point has a genuine fixed power margin. Reflection handles the other half. At `n=m=1/2`, Deng has neither a strict orientation gap nor a second-term power margin, but BC supplies

\[
N^{39/40+\varepsilon}
\]

for the complete smooth center shell.

Therefore the relative interior of the root segment is completely covered:

\[
\boxed{
\alpha+\gamma=1,\qquad 0<\alpha,\gamma<1.
}
\tag{26}
\]

The factor endpoints are different. At `(0,1)` or `(1,0)`, one Deng exponent is exactly `1`, and the smooth-shell zero-mode theorem also requires both Möbius shell scales above the promoted subpower boundary. These endpoints are not part of the certified deletion.

The root-line result is mathematically real but strategically redundant with the low-factor/BV architecture: every off-center root point has one exponent below `1/2`.

---

## 8. Strict high-high wedge and gaps

Suppose

\[
\alpha>1/2,\qquad\gamma>1/2.
\]

Then `n>1/2`. Direct Deng is impossible, because its second inequality and `m+n>=1` imply

\[
4m+6n\ge4(1-n)+6n=4+2n>5.
\]

Thus **Deng contributes no strict-high-high cell at all**.

The only covered strict-high-high region is BC:

\[
\frac12<n<\frac{17}{33},\qquad
n\le m<\frac{17-14n}{19}.
\]

Consequently the uncovered strict-high-high set already begins in two ways:

- for `1/2<n<17/33`, every point with
  \[
  m\ge\frac{17-14n}{19}
  \]
  is outside Deng+BC;
- for `n>=17/33`, **every** post-root point is outside Deng+BC.

In particular the symmetric boundary `t=17/33` is a genuine survivor, not an equality that can be absorbed by logarithms. The BC theorem carries `N^epsilon`, and Deng is unavailable there, so boundary strictness matters.

---

## 9. Product-share endpoints and fixed-small-factor exclusions

Route092 removes the true product collars

\[
ab\le N/\log^K N
\quad\text{or}\quad
cd\le N/\log^K N
\]

only after exact full-side recombination. On the retained region, `lambda,rho>=log^{-K}N` for fixed `K`, and Section 2 shows that direct Deng's `N` powers are unchanged. Thus every compact interior subregion of (D), or of the BC polygon, remains valid up to the retained polylogarithmic product-share boundary.

This statement has three strict limitations:

1. `K` is fixed; no `K=K(N)->infinity` claim is made.
2. Equality lines such as `4m+6n=5` or `19m+14n=17` are not rescued by polylogarithmic endpoint control.
3. A small **factor** is not a small **product**. For example `d=3`, `c~N/3` has `cd~N`; it is not a Route092 endpoint and remains outside the macroscopic Route088/Deng shell theorem.

---

## 10. Independent audit of Route093 shell zero-mode deletion

The zero-mode arithmetic series is

\[
F_N(s,t)=
\sum_{(a,c)\mid N}
\frac{\mu(a)\mu(c)}{[a,c]a^sc^t}.
\tag{27}
\]

Its exact local factors are

\[
F_{N,p}(s,t)=1-p^{-1-s}-p^{-1-t}
\qquad(p\nmid N),
\]

\[
F_{N,p}(s,t)=1-p^{-1-s}-p^{-1-t}+p^{-1-s-t}
\qquad(p\mid N).
\tag{28}
\]

Hence

\[
F_N(s,t)=
\zeta(1+s)^{-1}\zeta(1+t)^{-1}H_N(s,t).
\tag{29}
\]

For the **cumulative** logarithmic kernel, the Mellin factors `1/s^2` and `1/t^2` turn the reciprocal-zeta zeros into poles and produce the unique Goldbach singular-series residue.

A **complete smooth shell** is different. Its Mellin transforms are entire and rapidly decreasing; there are no cumulative `1/s^2,1/t^2` factors. Polynomial logarithms differentiate analytic factors but do not introduce Perron denominators. Both contours may therefore be moved through the standard shrinking zero-free rectangles without crossing a residue. The target-prime Euler correction remains only poly-`loglog N` on those actual contours.

The coupled `b,d` amplitude in a Route088 box is a smooth function of the normalized `a,c` variables and product coordinate. The same compact tensor/Fourier--Mellin separation required by G165/G166 for the harder off-zero term applies at `h=0`, with only `log^{O_K}N` loss at Route092's retained shares. After integrating over an `O(N)` product interval,

\[
\boxed{
M_{0,\mathrm{shell}}=O_B(N/\log^B N)
}
\tag{30}
\]

for every fixed `B`, provided both shell scales are above the promoted subpower cutoff.

So Route093's deletion rule is correct: if a **complete** shell's entire off-zero contribution is controlled by Deng or BC, then zero + off-zero is negligible and the shell can be removed outright. The nonprimitive `r` decomposition used to prove the off-zero estimate must be reassembled first; one may not apply (30) to a primitive-only or other partial arithmetic subsector.

The cumulative `S(N)N` main is generated by low-boundary completion and is the same ordinary Goldbach main already present in Route085. It must not be added a second time.

---

## 11. Exact exclusions and claim status

The result proved/audited here applies only to complete smooth `d>1` Route088 shells in the retained additive-product range. It does **not** control:

- the centered `d=1` atom `S(N)C_mu(N)`;
- fixed/small `d>1` packets such as `d=3`;
- partial least-prime, fixed-`Omega`, prime-modulus-only, primitive-only, or similar arithmetic subsectors;
- shells with `A` or `C` below the promoted subpower scale;
- root endpoints `(0,1)` and `(1,0)`;
- any exponent equality boundary where the power margin vanishes;
- the strict-high-high gaps described in Section 8.

`b=1` is zero exactly because `log 1=0`.

### Classification

- **[proved from Route088 normalization + Deng literature input]** direct Deng polygon (D), including nonprimitive multiplier and `g/h` aggregation at `N`-power accuracy.
- **[repair]** Route095's final exponent formulas survive, but its nonprimitive coprimality argument needs the extra convolution/tail argument of Section 3.
- **[proved phase-diagram consequence]** Deng + BC cover the open root line; the two factor endpoints are excluded.
- **[refuted wording]** Deng itself enters strict high-high `alpha,gamma>1/2`.
- **[proved phase-diagram consequence]** strict high-high coverage remains only the BC wedge (2), with `t=17/33` and all farther diagonal points uncovered.
- **[independently re-audited proved lemma]** complete smooth shell zero mode is arbitrary-logarithmically small, so full off-zero control really deletes the legal box.
- **[open]** fixed/small-factor packets, `d=1`, transition boundaries and the remaining high-high region.

No Goldbach proof is obtained.
