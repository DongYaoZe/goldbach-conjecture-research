# G443 RESULT — beyond-square-root H4 signed dispersion: exact no-go and conductor-lift theorem target

Date: 2026-08-30  
Durable child: `goldbach-g443-260830`  
Logical session: `s_2cbebaf13456c8066a327136`  
Session run: `r_fcdd7b5c03b916afab92e562`

## Verdict

**THEOREM NEAR-MISS / NEGATIVE CERTIFICATE, WITH A SHARP NEW SIGNED-ENERGY TARGET.**

I did not obtain an unconditional nonempty deletion beyond the hostile-certified Route183 frontier

\[
\boxed{
E>\max\left\{X,\,Y^{1/2}(\log N)^{-C_0}\right\},
\qquad
X\asymp\frac{V}{HJ},\quad
Y\asymp\frac{N}{gAV}.
}
\tag{443.1}
\]

The obstruction can nevertheless be sharpened substantially.

1. The exact normalized H4 packet is a **signed product-congruence family** retaining all three useful signs `mu(E)mu(u)mu(n)`.
2. Complementary divisor switching exposes a fixed-target **two-Möbius affine/product correlation** already at the first nonzero fixed slice `k=2`.
3. Dispersion in `E` has the unavoidable product-difference off-diagonal
   \[
   \boxed{u_1n_1-u_2n_2=hE,\qquad h\ne0.}
   \tag{443.2}
   \]
4. A primitive-character large-sieve benchmark suggests a plausible further collar up to the **joint square root** `E~sqrt(XY)`, but the exact composite-`E` family has imprimitive conductor repetitions. Controlling those repetitions without paying the E-family absolutely requires the retained `mu(E)` sign. Ordinary character energy alone does not supply that theorem.
5. The current Fouvry--Radziwiłł unbalanced-convolution theorem cannot be inserted directly: the exact fixed target residue is larger than the multiplicative product scale on every populated H4 cell. This fails a literal source hypothesis before any claimed beyond-root saving is available.

Accordingly the strongest reusable output is the signed conductor-lift theorem target in §8 below. Goldbach remains OPEN.

---

## 1. Exact normalized H4 state

Independently reconstruct the Route171 normalization. Begin with

\[
q=Av,\qquad A=p^eh,
\]

and

\[
g=(d,m),\qquad d=gD,\qquad m=gn.
\]

After the two exact gcd normalizations, put

\[
F=(D,A),\qquad D=FD_1,\qquad A=FA_0,
\]

\[
H=\gcd\left(D_1,\frac{N}{gF}\right),
\]

and make the forced divisions in `v` and `g`. The free variables then satisfy

\[
\boxed{Ek+A_0Jun=C},
\qquad
\boxed{C=\frac{N}{gFH}},
\tag{443.3}
\]

\[
\boxed{q=AHJu},
\qquad
\boxed{\frac d{(d,q)}=GE}.
\tag{443.4}
\]

The complete Möbius sign factors exactly as

\[
\boxed{
\mu(v)\mu(d)\mu(m)
=\mu(F)\mu(E)\mu(J)\mu(u)\mu(n).
}
\tag{443.5}
\]

On a dyadic physical block `v~V`, the two free scales are

\[
\boxed{
X\asymp\frac{V}{HJ},
\qquad
Y\asymp\frac{N}{gAV},
\qquad
XY\asymp\frac{N}{gAHJ}.
}
\tag{443.6}
\]

For fixed outer data and `u`, (443.3) gives one reduced residue class

\[
\boxed{
n\equiv C(A_0Ju)^{-1}\pmod E.
}
\tag{443.7}
\]

The extra finite-prime exclusion is `(n,gFH)=1`. Positive `k` imposes

\[
n\le\frac{C-E}{A_0Ju},
\tag{443.8}
\]

and

\[
\log k=\log\frac{C-A_0Jun}{E}.
\tag{443.9}
\]

The weight in (443.9) is monotone with `O(log N)` sup norm plus total variation. Thus Abel/dyadic smoothing costs logarithms but does not remove the main obstruction.

---

## 2. Exact signed product-congruence packet

Put

\[
B=A_0J,\qquad S_0=gFH.
\]

On `E~Q`, suppressing the fixed outer signs, the live packet is schematically

\[
\boxed{
\begin{aligned}
\mathcal H_Q
={}&\sum_{\substack{E\sim Q\\E\in\mathcal E_{H4}}}\mu(E)
\sum_{u\sim X}\mu(u)
\sum_{\substack{n\le(C-E)/(Bu)\\ Bun\equiv C\pmod E\\(n,S_0)=1}}
\mu(n)\log\frac{C-Bun}{E}.
\end{aligned}}
\tag{443.10}
\]

Here `mathcal E_H4` denotes the exact structural reduced-`E` selection, including the inherited Type-II lower gate and squarefree/gcd restrictions. None of those selectors may be replaced by an absolute count of the whole E-family.

The natural local mass is

\[
\boxed{XY\asymp N/(gAHJ),}
\tag{443.11}
\]

so the useful theorem scale is

\[
\mathcal H_Q\ll_A XY(\log N)^{-A}.
\tag{443.12}
\]

The certified outer reciprocal Euler/harmonic ledgers can absorb fixed logarithmic losses once (443.12) is available.

---

## 3. Complementary divisor switching: first fixed-target two-Möbius slice

Equation (443.3) gives the exact complementary switch

\[
\boxed{E=\frac{C-Bun}{k}.}
\tag{443.13}
\]

Thus (443.10) can be written as a signed family of the form

\[
\sum_{k\ge1}(\log k)
\sum_{u\sim X}\mu(u)
\sum_{\substack{n\\k\mid C-Bun\\(C-Bun)/k\sim Q}}
\mu(n)\mu\left(\frac{C-Bun}{k}\right)
\,W_{H4}(k,u,n),
\tag{443.14}
\]

where `W_H4` retains the exact normalized selectors.

The `k=1` term vanishes identically because `log1=0`. Therefore the **first possible nonzero fixed-k cell is `k=2`**:

\[
\boxed{
(\log2)
\sum_{u\sim X}\mu(u)
\sum_{\substack{n\\C-Bun\equiv0\pmod2\\(C-Bun)/2\sim Q}}
\mu(n)\mu\left(\frac{C-Bun}{2}\right)
W_{H4}(2,u,n).
}
\tag{443.15}
\]

This is a pointwise fixed-`C` two-Möbius correlation. No target average has appeared. Consequently complementary switching is an exact coordinate change, not a cancellation theorem.

This is the earliest obstruction if one switches `E` to `k` before Cauchy.

---

## 4. Dispersion in E: exact first off-diagonal family

For fixed `E`, square the inner `(u,n)` sum only after retaining its signs as long as possible. Two copies of the congruence in (443.10) satisfy

\[
Bu_1n_1\equiv C\pmod E,
\qquad
Bu_2n_2\equiv C\pmod E.
\]

Because a populated normalized state has `(B,E)=1`, subtraction yields

\[
\boxed{u_1n_1-u_2n_2=hE.}
\tag{443.16}
\]

The diagonal is `h=0`. The first genuine off-diagonal is `h!=0`, with sign

\[
\boxed{
\mu(u_1)\mu(n_1)\mu(u_2)\mu(n_2)
}
\tag{443.17}
\]

and one surviving fixed-target congruence.

Thus a dispersion proof must control a signed product-difference energy. Taking an `L^2` norm in E immediately erases `mu(E)`; if the resulting modulus/conductor family is then paid absolutely, the key resource requested by G443 has already been lost.

---

## 5. Character-energy benchmark: a real target, not a proved collar

Ignore for a moment imprimitive conductor repetition. For primitive characters modulo `E~Q`, orthogonality turns the product congruence into products of character sums over `u` and `n`. The classical multiplicative large sieve and Cauchy give the heuristic/benchmark scale

\[
\boxed{Q\sqrt{XY}\,(\log N)^{O(1)}}
\tag{443.18}
\]

in the beyond-one-dimensional-root range `Q^2>>X,Y`.

Relative to the natural mass `XY`, (443.18) suggests the **joint-square-root target**

\[
\boxed{
Q\le (XY)^{1/2}(\log N)^{-B_A}.
}
\tag{443.19}
\]

The exact putative collar obtained by combining Route183 with (443.19) is

\[
\boxed{
\max\{X,Y^{1/2}L^{-C_0}\}<Q
\le (XY)^{1/2}L^{-B_A}.
}
\tag{443.20}
\]

This interval is nonempty only if the joint-root upper endpoint clears **both** lower barriers. Up to dyadic constants, sufficient/necessary logarithmic comparisons are

\[
\boxed{Y>X L^{2B_A}},
\qquad
\boxed{X>L^{2(B_A-C_0)}}
\tag{443.21}
\]

when `B_A>C_0`, with the evident weaker second condition when `B_A<=C_0`.

This distinction is important in the actual H4 ancestry: `X<=R=N^{o(1)}` is normally subpower. Hence a possible extension past `sqrt(Y)` has multiplicative width only about `sqrt(X)` (after logarithmic losses); it is not generally a new fixed power of `N` and it may disappear in ultra-short-X states.

For power-scale calibration only, if

\[
X=N^{x+o(1)},\quad Y=N^{y+o(1)},\quad Q=N^{e+o(1)},
\]

then (443.20) becomes

\[
\max\{x,y/2\}<e<(x+y)/2,
\]

which is nonempty precisely when `0<x<y`. At the actual exponent-level case `x=0`, the two power exponents meet at `e=y/2`; any improvement is recorded only by the subpower/logarithmic width in (443.20)--(443.21).

### Why ordinary character energy does not prove (443.20)

For composite `E`, characters induced from a primitive character of conductor `r|E` repeat across lifts

\[
E=rs.
\]

On squarefree coprime support,

\[
\mu(E)=\mu(r)\mu(s).
\tag{443.22}
\]

The induced character also inserts coprimality with the lift quotient `s`. If the E-family is replaced by absolute values before exploiting (443.22), low conductors can be repeated across many lifts and the primitive benchmark (443.18) is no longer the correct exact ledger.

Therefore the missing theorem is specifically a **signed conductor-lift energy estimate**, not the ordinary large sieve alone.

At or beyond

\[
e\ge(x+y)/2,
\tag{443.23}
\]

even the primitive large-sieve benchmark saturates. Any further progress there needs a genuinely beyond-joint-square-root product-difference/Kloosterman mechanism.

---

## 6. Fouvry--Radziwiłł product-congruence theorem: exact source-level failure

The most tempting map is

\[
m=Bu,\qquad mn\equiv C\pmod E.
\tag{443.24}
\]

Fouvry--Radziwiłł's primary source defines exactly such a product-congruence discrepancy, with one fixed integer residue `a` across `q~Q`. Their Corollary `cor:Main` assumes divisor-bounded coefficient arrays, one Siegel--Walfisz sequence, and in its two large-residue cases

\[
\boxed{1\le|a|\le x/12,}
\tag{443.25}
\]

where the product is localized by `x<mn<=2x`; its third case allows an even smaller residue.

But every populated H4 state satisfies

\[
\boxed{(Bu)n=C-Ek<C.}
\tag{443.26}
\]

Hence every exact product slab has `x<C`, while the common Goldbach residue would have to be `a=C`. Condition (443.25) is impossible.

The more general theorem `Generalresult` likewise requires

\[
\boxed{1\le|a|\le MN/3,}
\tag{443.27}
\]

whereas the exact H4 product support satisfies `MN<C`. Again `a=C` is too large.

One cannot repair this by replacing `C` with a least positive representative separately modulo each `E`: the source theorem uses **one fixed integer `a` throughout the modulus sum**. A family `a_E=C mod E` is a different theorem.

Thus the first Fouvry--Radziwiłł failure is a literal **fixed-residue-size/interface failure**, before any issue of exponents or Kloosterman savings. Even granting the classical Siegel--Walfisz property of Möbius and divisor-bounded coefficients does not fix this map.

There is also a secondary centering issue: the cited theorem bounds a progression **discrepancy** after subtracting its coprime mean, whereas (443.10) is the signed raw normalized H4 packet. Even if the residue-size range were enlarged, a legal application would still have to show that the resulting mean terms recombine with the original H4 centering rather than silently introducing a new factor-restricted mean.

The source is therefore a theorem near-miss and a model for future technology, not a legal insertion into (443.10).

---

## 7. Spectral/Kloosterman and target-divisor audits

### Spectral/Kloosterman completion

The Fouvry--Radziwiłł proof reaches trilinear Kloosterman-fraction estimates after dispersion, so Kloosterman technology is plausibly relevant downstream. But no audited primary theorem was found that simultaneously permits:

- fixed large `C` with no target average;
- exact composite reduced moduli `E` and coefficient `mu(E)`;
- the two Möbius arrays in `u,n`;
- imprimitive conductor lifts;
- the exact H4 selector and moving `k` endpoint.

Accordingly no spectral result is claimed here.

### Target divisors

The normalization forces genuine target divisors `g,F,H`; Route171--183 already pays them with reciprocal Euler/harmonic weights. It does **not** force

\[
E\mid C.
\]

Instead

\[
E\mid C-Bun.
\tag{443.28}
\]

Thus there is no hidden legal average over Goldbach targets. Completing the E-sum to every divisor of the moving difference would reassemble Möbius/log divisor identities and return a reflected prime/two-Möbius object, not an error term.

---

## 8. Reusable statement: signed reduced-E conductor-lift target

The strongest useful theorem interface isolated by G443 is the following.

> **Signed H4 reduced-E conductor-lift theorem target.**  
> Fix a normalized H4 outer state and let `\mathcal H_Q` be the exact signed packet (443.10), including the exact structural E-selection, finite-prime exclusions, moving endpoint and logarithmic `k` weight. For every `A>0`, prove for some `B_A,C_A>0`, uniformly for every fixed even Goldbach target and every dyadic block satisfying
> \[
> \boxed{
> \max\{X,Y^{1/2}L^{-C_A}\}<Q
> \le (XY)^{1/2}L^{-B_A},
> }
> \tag{443.29}
> \]
> that
> \[
> \boxed{
> \mathcal H_Q\ll_A XYL^{-A}.
> }
> \tag{443.30}
> \]
> The theorem must retain or otherwise exploit the signed conductor-lift coefficient `mu(E)`; a proof that first replaces the E-family by absolute values is not sufficient.

The exact nonemptiness condition for (443.29) is

\[
\boxed{(XY)^{1/2}L^{-B_A}>\max\{X,Y^{1/2}L^{-C_A}\}.}
\tag{443.31}
\]

Equivalently, with fixed logarithmic margins it requires `Y` to dominate `X` sufficiently and `sqrt(X)` to exceed the net logarithmic loss. In the purely power-scale model it reduces to `0<x<y`; for the actual H4 subpower `X=N^{o(1)}`, a nonempty extension can still exist as a subpower-width collar when `X` beats the required fixed logarithmic power. A proof of (443.29)--(443.30) would then constitute a genuine extension past Route183. **G443 does not prove this theorem.**

The theorem's first off-diagonal family is (443.16). Equivalently, after complementary switching, it must dominate the fixed-target two-Möbius cells typified by (443.15).

Beyond `e>=(x+y)/2`, a stronger interface is required: a fixed-target signed product-difference/Kloosterman theorem that beats the primitive character-large-sieve barrier itself.

---

## 9. Quantitative / legality ledger

| Item | G443 audit |
|---|---|
| Existing hostile-certified deletion | `E<=X` or `E<=sqrt(Y)L^{-C}` |
| Assigned live frontier | `E>max{X,sqrt(Y)L^{-C}}` |
| Natural local mass | `XY=N/(gAHJ)` |
| Exact signs available | `mu(E)mu(u)mu(n)` (times fixed outer signs) |
| Complementary switch | `E=(C-Bun)/k` exact |
| First nonzero fixed-k hard slice | `k=2`, a fixed-target two-Möbius correlation |
| First E-dispersion off-diagonal | `u1 n1-u2 n2=hE`, `h!=0` |
| Primitive character benchmark | `Q sqrt(XY)` up to logs |
| Benchmark joint-root target | `Q<sqrt(XY)L^{-B}` |
| Joint-root candidate band | exact: `max{X,sqrt(Y)L^{-C}}<Q<=sqrt(XY)L^{-B}`; at fixed powers this is `max{x,y/2}<e<(x+y)/2` |
| Why benchmark is not a theorem | imprimitive conductor repetitions `E=rs`; must exploit `mu(s)` lift sign |
| Fouvry--Radziwiłł Cor. `cor:Main` | not directly applicable: common `a=C>x`, source needs `|a|<=x/12` or smaller |
| Fouvry--Radziwiłł `Generalresult` | not directly applicable: `C>MN`, source needs `|a|<=MN/3` |
| Replace `C` by `C mod E` | illegal for the cited theorem; residue becomes modulus-dependent |
| Spectral theorem presently matching exact packet | none verified |
| Target average | none created; fixed `N`/`C` preserved |
| Absolute E-family payment | forbidden / would lose the key sign resource |
| Goldbach | OPEN |

---

## 10. Primary-source ledger

### Fouvry--Radziwiłł

É. Fouvry and M. Radziwiłł, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672; local primary TeX `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`.

Source items actually checked:

- definition of a Siegel--Walfisz sequence, uniform in the auxiliary coprimality variable `r`;
- definition of `E(alpha,beta,M,N,q,a)` and `Delta` with a **single fixed integer `a`** across the modulus family;
- Corollary `cor:Main`: divisor-bounded arrays, beta Siegel--Walfisz, and the explicit residue bounds `|a|<=x/12` in cases (i),(ii), much smaller in (iii);
- Theorem `Generalresult`: `M>Q(MN)^eps`, `M>N>D^10`, divisor-bounded arrays, and `|a|<=MN/3`;
- character-large-sieve step in their prime-modulus no-Siegel--Walfisz variant.

No Fouvry--Radziwiłł result was applied outside its printed hypotheses.

### Classical character large sieve

The multiplicative character large sieve (Montgomery--Vaughan, *The large sieve*, Mathematika 20 (1973), 119--134) is used only to calibrate the primitive-character benchmark (443.18). Because the exact reduced-E family contains imprimitive conductor lifts, that benchmark is explicitly **not** promoted to a proved H4 estimate.

### Möbius BV ancestry

Murty--Vatwani, Proposition 3 (via Siebert--Wolke), is the already hostile-certified all-residue maximal Möbius BV input underlying Routes182/183. It is not extended past its one-dimensional square-root range in G443.

---

## Goldbach

**OPEN.** No proof or closure of the binary Goldbach conjecture is claimed.

## Bottom line

Beyond Route183, the reduced modulus is not merely “too large for BV.” The exact algebra retains a potentially useful third sign `mu(E)`, but every naive route that discards it hits a sharper obstruction. Complementary switching immediately reveals fixed-target two-Möbius correlations; E-dispersion reveals the product-difference energy `u1n1-u2n2=hE`; and ordinary character energy is obstructed by imprimitive conductor lifts.

There is a mathematically meaningful target band between the residual square root and the joint square root,

\[
\max\{X,\sqrt YL^{-C}\}<E\lesssim\sqrt{XY}L^{-B},
\]

but in the actual H4 geometry `X=N^{o(1)}` this is normally only a subpower-width band and may be empty in ultra-short `X` states. Closing every nonempty instance requires a new **signed conductor-lift product-congruence theorem**. The current Fouvry--Radziwiłł theorem is a near miss because its fixed residue is required to be smaller than the multiplicative product scale, while the exact H4 residue `C` is larger than every populated product. No audited theorem presently supplies the missing signed lift cancellation.
