# G184 RESULT — Route095 survives only after a real coprimality repair; root-line coverage survives, strict high-high does not move

Date: 2026-08-30  
Durable child: `goldbach-g184-260830`  
Logical session: `s_fb992b0a74b15480fdde1a23`

## Verdict

**PASS AFTER MANDATORY REPAIR / NO GOLDBACH CLOSURE.**

The raw Route095 Deng exponents are correct, and after an exact repair of the nonprimitive-numerator coprimality bookkeeping the same open exponent polygon survives. In particular, the repaired argument covers every fixed off-center point of the product root line; the Route088/Bettin–Chandee center supplies `(1/2,1/2)`. However, Deng still never adds a complete-shell point in the strict high-high residual `alpha,gamma>1/2`, so the strategic conclusion of G178 remains correct.

The hostile audit did find a genuine flaw in the written Route095 proof: the sentence saying that the extra `(c0,r)=1` condition can be handled by finite inclusion-exclusion over `e|r` and then Deng applied directly to `c0=en` is incomplete. After that substitution an extra `(n,e)=1` survives. Deng's printed theorem does not contain this extra coprimality condition.

That flaw is repairable using an exact `r`-smooth convolution identity. The repair introduces a third tail term, but it is power-saving everywhere in the advertised open Deng wedge and therefore does **not** destroy the root-line coverage.

Goldbach remains open.

---

## 1. Primary theorem checked exactly

Peiming Deng, *On Kloosterman Sums with Oscillating Coefficients*, Canadian Math. Bulletin 42 (1999), 285–290, DOI `10.4153/CMB-1999-034-8`, proves for positive integers `a,q`, `(a,q)=1`, and

\[
\boxed{1\le q\le X/\log^{3/4}X}
\]

that uniformly

\[
\boxed{
\sum_{n\le X,(n,q)=1}\mu(n)e_q(a\bar n)
\ll Xd(q)
\left(q^{-1/2}\log^{5/2}X
+q^{1/5}X^{-1/5}\log^{13/5}X\right).
}
\]

The modulus is arbitrary, not prime. The numerator must be primitive modulo `q`.

Differences of prefixes give sharp dyadic intervals. Abel/partial summation gives fixed smooth dyadic weights with no change in the `N` powers, provided the modulus inequality holds at the lower endpoint. This was checked against the primary PDF, not inferred from a later survey.

---

## 2. Exact smooth `d>1` Poisson box

On a complete smooth Route086 box, excluding the special `d=1` centered atom, write

\[
g=(a,c),\qquad a=ga_0,\quad c=gc_0,\quad N=gN_0.
\]

Nonzero Möbius support makes `g,a0,c0` pairwise coprime and squarefree in the required places. The equation becomes

\[
a_0b+c_0d=N_0,
\qquad
 d\equiv N_0\bar c_0\pmod{a_0}.
\]

For product shares

\[
AB\asymp\lambda N,\qquad CD\asymp\rho N,\qquad
P=\lambda\rho,
\]

with `lambda,rho>=log^{-K}N`, the simultaneous `b,d` support has

\[
L_{\rm eff}\asymp PN/C,
\qquad
H_g\asymp AC/(gPN),
\qquad
L_{\rm eff}/a_0\asymp H_g^{-1}.
\]

Poisson produces

\[
\frac1{a_0}\sum_h\widehat F(h/a_0)
 e_{a_0}(N_0h\bar c_0).
\]

The `h=0` mode is not an error and is left to Route093. For `h!=0`, smooth Fourier decay is

\[
\frac1{a_0}|\widehat F(h/a_0)|
\ll H_g^{-1}\log^{O_K(1)}N
\left(1+|h|/H_g\right)^{-J}.
\]

Thus the long-frequency normalization and the short-`H` repair are both explicit: if `H_g>=1`, the `H_g^{-1}` prefactor cancels the `H_g` frequency mass; if `H_g<1`, the complete nonzero frequency mass is `O(H_g^{J-1})` and is smaller.

---

## 3. Primitive numerator descent is exact

For fixed `g,h`, put

\[
k=N_0h,\qquad r=(k,a_0),\qquad a_0=rq,\qquad k=rk_1.
\]

Because `a0` is squarefree,

\[
(r,q)=1,\qquad (k_1,q)=1.
\]

Since the original reciprocal inverse requires `(c0,a0)=1`, one has both `(c0,q)=1` and `(c0,r)=1`. The phase reduces exactly to

\[
\boxed{
e_{a_0}(k\bar c_0)=e_q(k_1\bar c_0).
}
\]

So Deng sees the primitive modulus `q=a0/r`; there is no lost conductor factor in this descent.

---

## 4. The flaw: finite `e|r` inclusion-exclusion is not enough by itself

The written Route095 step

> impose `(c0,r)=1` by inclusion-exclusion over `e|r`, set `c0=en`, and apply Deng at length `C/(ge)`

is not literally valid. Indeed

\[
1_{(c_0,r)=1}=\sum_{e|(c_0,r)}\mu(e),
\]

but after `c0=en`, squarefree Möbius support gives

\[
\mu(e)\mu(en)=\mu(n)1_{(n,e)=1}.
\]

The extra `(n,e)=1` does not disappear. Deng's theorem only supplies `(n,q)=1`.

The often-quoted “worst `e=r` length condition” is geometrically correct **if** this extra restriction has already been transferred: `q~A/(gr)`, length `~C/(ge)`, and the ratio is worst at `e=r`. But the transfer itself is the missing proof step.

Therefore that paragraph of Route095 is `refuted as written`, although the route is not refuted.

---

## 5. Exact repair: r-smooth convolution

Let

\[
\mathcal D(r)=\{d\ge1:\operatorname{rad}(d)\mid r\}.
\]

The exact identity

\[
\boxed{
\mu(n)1_{(n,r)=1}
=\sum_{\substack{d|n\\d\in\mathcal D(r)}}\mu(n/d)
}
\]

follows prime-by-prime from `(1-x)(1+x+x^2+...)=1` at `p|r`.

Hence the `c0`-sum with `(c0,qr)=1` is exactly a sum over `d in D(r)` of ordinary Deng sums in `m`, with length `X/d`, where `X~C/g`, and reciprocal numerator `k1*bar(d)` modulo `q`. Because `(r,q)=1`, every such numerator remains primitive.

For every fixed `sigma>0`,

\[
\sum_{d\in\mathcal D(r)}d^{-\sigma}
=\prod_{p|r}(1-p^{-\sigma})^{-1}=N^{o(1)}
\]

uniformly for the present polynomial-size variables.

Choose fixed `B>3/4` and split at

\[
D_0=X/(q\log^B N).
\]

For `d<=D0`, the lower dyadic length `Y=X/d` satisfies Deng's exact range, so summing the theorem gives

\[
\ll N^{o(1)}
\left(Xq^{-1/2}+X^{4/5}q^{1/5}\right).
\]

For `d>D0`, trivial estimation plus Rankin gives, for any fixed `0<eta<1`,

\[
\ll N^{o(1)}X^\eta q^{1-\eta}.
\]

This is a complete theorem-interface repair using only Deng plus elementary multiplicative estimates.

---

## 6. Restoring all outer variables

For `a0=rq~A/g`, write

\[
Q\asymp A/(gr),\qquad X\asymp C/g.
\]

There are `O(Q)` possible `q` values in the shell. Summing the full `h` family with its exact Fourier weight costs `O(1)` (or less when `H_g<1`). Grouping by `r=(N0h,a0)` gives only divisor sums over `r|N0h`.

The first Deng term becomes

\[
Q\cdot XQ^{-1/2}
\asymp C A^{1/2}g^{-3/2}r^{-1/2}.
\]

The second becomes

\[
Q\cdot X^{4/5}Q^{1/5}
\asymp A^{6/5}C^{4/5}g^{-2}r^{-6/5}.
\]

The repair tail becomes

\[
Q\cdot X^\eta Q^{1-\eta}
\asymp A^{2-\eta}C^\eta g^{-2}r^{-(2-\eta)}.
\]

The factors `d(q)`, the `r`-smooth Euler products, and the divisor sums in `N0h` are all `N^{o(1)}` uniformly in the fixed even target. The `g|N` sum is harmless because the powers are `g^{-3/2}` or `g^{-2}`. No target-dependent exceptional set is introduced.

The Route092 product-share factor `P` cancels between the Poisson prefactor and frequency mass. Its only remaining effects are fixed polylogarithmic smoothness/partition losses. Thus shares `>=log^{-K}N` do not alter the `N`-power polygon.

---

## 7. The two Deng exponents and exact polygon

Take the orientation

\[
A=N^\alpha<C=N^\gamma.
\]

The two advertised exponents recompute to

\[
\boxed{E_{D,1}=\gamma+\frac\alpha2},
\qquad
\boxed{E_{D,2}=\frac{6\alpha}{5}+\frac{4\gamma}{5}}.
\]

Therefore the raw Deng power-saving wedge is exactly

\[
\boxed{
\alpha<\gamma,
\qquad \alpha+2\gamma<2,
\qquad 6\alpha+4\gamma<5.
}
\]

Its closure has vertices

\[
\boxed{(0,0),\ (0,1),\ (1/4,7/8),\ (1/2,1/2)}
\]

and maximum `alpha+gamma` equal to `9/8` at the intersection `(1/4,7/8)`. Reflect across `alpha=gamma` for the opposite wing.

The exact repair adds

\[
E_{\rm tail}(\eta)=2\alpha+\eta(\gamma-\alpha).
\]

This does **not** shrink the open wedge. The second Deng inequality together with `alpha<gamma` implies `alpha<1/2`. Hence for each point, and uniformly on each compact subset, choose fixed sufficiently small `eta>0` so that `E_tail(eta)<1`.

So the repaired theorem has the **same open Deng polygon** as Route095.

---

## 8. Root-line coverage survives

On

\[
\alpha+\gamma=1,\qquad 0<\alpha<1/2,
\]

one gets

\[
E_{D,1}=1-\alpha/2<1,
\]

\[
E_{D,2}=4/5+2\alpha/5<1.
\]

The repair tail is also `<1` for any fixed `eta<1`. Thus every fixed off-center root point on this side is covered. By reflection, every fixed point with `1/2<alpha<1` is covered. The center is already certified by Route088/BC with the `N^{39/40+o(1)}` off-zero error.

Therefore the feared missing coprimality factor **does not destroy root-line coverage**.

The phrase “entire fixed-power root line” must still exclude the literal endpoints `alpha=0,1`, where one Möbius shell is not a positive fixed power and Route093's high-shell hypothesis is not the same statement.

---

## 9. No new strict high-high frontier

The repaired Deng wedge never has both exponents above `1/2`. If `alpha<gamma`, the inequality

\[
6\alpha+4\gamma<5
\]

and `gamma>alpha` imply `10alpha<5`, hence

\[
\alpha<1/2.
\]

The reflected statement is identical. Thus Deng may enlarge the raw BC polygon in asymmetric low-high cells, reaching supremal sum exponent `9/8`, but it cannot add any complete-shell point with

\[
\alpha>1/2,\qquad\gamma>1/2.
\]

So Route095 does not move the post-BV strict-high-high obstruction identified after Route094/G178.

---

## 10. Route093 zero-mode/shell rule remains mandatory

Deng controls only `h!=0`. A complete smooth `d>1` shell may be removed from the residual centered minor only after Route093 supplies the shell zero-mode estimate, and only when:

- the whole smooth `a,c` shell is present, not a prime/arithmetic subsector;
- the divisor scales are above the promoted subpower cutoff;
- the additive shares stay in the Route092 legal range;
- the off-zero point lies in a compact fixed-power covered region;
- `d=1` is excluded and retained as the separate centered atom.

The unique singular-series major comes from cumulative low-boundary completion. It is never added to a shell zero mode.

The `g,r,d` decompositions in the repaired Deng proof are internal and fully resummed, so they do not violate the Route093 prohibition on arithmetic-subsector deletion.

---

## Final classification

- **Deng theorem statement/range:** `literature`, directly checked.
- **Smooth dyadic transfer:** `proved_lemma` from prefixes by partial summation.
- **`g` extraction and primitive `r` descent:** `proved_lemma`.
- **Route095 finite `e|r` direct-Deng argument:** `refuted as written`.
- **Repaired `(c0,r)=1` treatment by the r-smooth identity and good/tail split:** `proved_lemma` using Deng plus elementary bounds.
- **Two Route095 exponents and open reciprocal-wing polygon:** `proved_lemma` after repair, uniformly on compact subregions with the usual `N^{o(1)}` divisor losses.
- **Fixed-positive-power root-line union with the BC center:** survives.
- **Any new strict high-high/post-BV complete-shell coverage:** refuted; none is obtained.
- **Goldbach closure:** `open`.

So the correct promotion language is:

\[
\boxed{\text{ROUTE095 SURVIVES AFTER A NONTRIVIAL COPRIMALITY REPAIR, BUT DOES NOT MOVE THE STRICT HIGH-HIGH FRONTIER.}}
\]
