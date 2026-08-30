# G354 RESULT — Baker 2012 audit of Route139 and the exact 13/24 boundary

## Verdict

**Positive component certification with one theorem-interface correction.**

The Route139 prime-peel Baker mechanism is valid for the corrected **Baker-accessible peeled-prime component**. Its power ledger is correct in the primitive phase layer, and at
\[
A\asymp N^{1/2}
\]
the binding component boundary is genuinely
\[
\boxed{M<N^{13/24-\varepsilon}}.
\]
The number `13/24` is **not a normalization artifact**: it survives an independent reconstruction of the Poisson prefactor, frequency family, prime/residual family counts, and Baker exponents.

However, the Baker prime window must be imposed **after** primitive phase descent. If
\[
d=\gcd((N/g)j,a_0),\qquad q=a_0/d,
\]
then Baker's true modulus is `q`, so the legal theorem range is
\[
\boxed{Q^{1/2}\le P\le 2Q},\qquad Q\asymp A/(gd),
\]
not a window defined solely using the original `a_0\asymp A/g`. Blocks that cease to satisfy this range after descent are not certified by Baker Theorem 2 and remain in the complement.

This correction does **not** worsen the `13/24` wall. The worst exponent occurs at primitive descent `d=1`; every positive descent power gives extra saving.

This is only a component result. It does not control the giant-prime peel, all-small-prime peel, or all post-descent inadmissible prime blocks, and hence does **not** prove a complete Route125/H5 box theorem beyond `10/19`.

Goldbach remains **OPEN**.

## 1. Primary theorem and exact interface

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351–372, defines
\[
S_q(a;x)=\sum_{x<p\le2x\atop(p,q)=1}e_q(a\bar p),
\qquad (a,q)=1.
\]

**Theorem 2, p.352** states
\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
\bigl(Q^{11/10}x^{4/5}+Qx^{11/12}\bigr)Q^\varepsilon
}
\tag{1.1}
\]
for
\[
\boxed{Q^{1/2}\le x\le2Q.}
\tag{1.2}
\]

The averaging variable is the modulus `q`. This is exactly compatible with the Route125/139 outer modulus sum; no averaging over the fixed even target `N` is introduced.

The theorem places a maximum over every primitive numerator inside the modulus sum. Therefore the numerator may depend arbitrarily on the modulus after all other Route139 variables have been fixed.

### Short/smooth interval form

On p.362 Baker introduces
\[
S_q(a;x,\beta)
=
\sum_{x<p\le(1+\beta)x}e_q(a\bar p),
\qquad 0<\beta\le1,
\]
and equation (3.1) is the same bound as (1.1). The proof on pp.362–364 works on the interval `K=(x,(1+\beta)x]` through Heath–Brown Type I/II sums.

Hence Abel summation gives the same power bound, up to fixed/polylogarithmic variation factors, for a smooth prime weight on `p\asymp P`. This legally absorbs the Route139 factors such as `log p/log(rp)` and the already-separated smooth amplitudes.

## 2. Exact peeled-prime phase

Start from the Route125 logarithmic lift
\[
\mathcal S
=-\sum_{ab+mf=N}\mu(a)\kappa(m)
\frac{\log b\,\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu.
\tag{2.1}
\]
Let
\[
g=(a,m),\qquad a=ga_0,\qquad m=gm_0,\qquad(a_0,m_0)=1.
\]
Because `a` is squarefree and `m` is cube-free on support, write
\[
g=hg_1,\qquad m_0=hm_1,\qquad m_1=uv^2,
\]
with `u,v` squarefree and the inherited pairwise coprimalities. Then
\[
m=g h u v^2,\qquad \kappa(m)=\kappa(g_1)\kappa(u).
\tag{2.2}
\]
For squarefree `u>1`,
\[
\boxed{
\kappa(u)=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p.
}
\tag{2.3}
\]
In one dyadic term write `u=rp` with `p` prime.

The inherited nonzero Poisson phase is
\[
e_{a_0}\!\left((N/g)j\overline{m_0}\right)
=
e_{a_0}\!\left((N/g)j\overline{h r v^2}\,\bar p\right).
\tag{2.4}
\]
Since `(a_0,m_0)=1`, the prime `p` and all of `h,r,v` are coprime to `a_0`.

## 3. Primitive descent is mandatory

The Baker numerator in (2.4) need not be coprime to `a_0`. Define
\[
d=\gcd((N/g)j,a_0),\qquad a_0=dq.
\tag{3.1}
\]
The inverse `\overline{h r v^2}` is a unit and does not alter this gcd. Writing the numerator as `dK_1`, one has `(K_1,q)=1`, and exactly
\[
\boxed{
e_{a_0}(dK_1\bar p)=e_q(K_1\bar p).
}
\tag{3.2}
\]
Thus the primitive Baker modulus is
\[
\boxed{q=a_0/d.}
\tag{3.3}
\]

For fixed `N,g,j`, the descent parameter satisfies
\[
d\mid (N/g)j,
\]
so the number of possible `d` is `N^{o(1)}`. For fixed `d`, `a_0=dq` maps injectively to the descended modulus. All squarefree/coprimality/fixed-target restrictions merely produce an arbitrary subset of `q\sim Q`, and Baker's nonnegative full modulus sum dominates such a subset.

Therefore the legal prime window is
\[
\boxed{Q^{1/2}\le P\le2Q,\qquad Q\asymp A/(gd).}
\tag{3.4}
\]
This post-descent formulation is the necessary correction to Route139.

## 4. Frequency normalization

Let `F` be the `f`-length. In the Route125 central box,
\[
MF\asymp N.
\]
Poisson summation modulo `a_0` contributes a factor
\[
F/a_0,
\]
while the number of material nonzero frequencies is
\[
J\asymp L^{O(1)}a_0/F
\asymp L^{O(1)}AM/(gN).
\tag{4.1}
\]
Thus
\[
\boxed{(F/a_0)J=L^{O(1)}.}
\tag{4.2}
\]
After descent `a_0=dq`, the same cancellation is `(F/(dq))(dq/F)`. Hence no polynomial frequency factor has been lost and no artificial polynomial gain has been introduced.

The zero mode is already closed by Route135 and is not reopened here.

## 5. Independent exponent ledger

Write
\[
A=N^\alpha,\quad M=N^\beta,\quad
 g=N^\delta,\quad h=N^\eta,\quad
 v=N^\nu,\quad r=N^\rho,\quad
 d=N^\sigma,\quad p=N^\tau.
\]
The physical factorization gives
\[
\boxed{\tau=\beta-\delta-\eta-2\nu-\rho.}
\tag{5.1}
\]
The descended modulus scale is
\[
\boxed{Q=N^{\alpha-\delta-\sigma}.}
\tag{5.2}
\]

After (4.2), Baker already accounts for the full modulus and prime families. The only polynomial outer restoration is
\[
V=N^\nu,\qquad
\sum_{r\sim R}|\kappa(r)|\ll R\log R=N^{\rho+o(1)}.
\]
The `g,h` divisor strata, the `d` split, dyadic families and smooth/Mellin modes cost only `N^{o(1)}`.

Applying (1.1) therefore yields
\[
VR\bigl(Q^{11/10}P^{4/5}+QP^{11/12}\bigr)N^{o(1)}.
\]
Substituting (5.1)–(5.2) gives
\[
\boxed{
E_{B,1}(\sigma)=
\frac{11}{10}\alpha+\frac45\beta
-\frac{19}{10}\delta-\frac45\eta-\frac35\nu
+\frac15\rho-\frac{11}{10}\sigma,
}
\tag{5.3}
\]
\[
\boxed{
E_{B,2}(\sigma)=
\alpha+\frac{11}{12}\beta
-\frac{23}{12}\delta-\frac{11}{12}\eta-\frac56\nu
+\frac1{12}\rho-\sigma.
}
\tag{5.4}
\]
For `sigma=0`, these are exactly the Route139 exponents.

## 6. Optimization

At the exponent level Baker requires
\[
\frac12(\alpha-\delta-\sigma)
\le\tau\le
\alpha-\delta-\sigma.
\tag{6.1}
\]
Both (5.3) and (5.4) increase with `rho`. Since `tau` decreases as `rho` increases, the optimal accessible block takes the largest legal prime,
\[
P\asymp Q,\qquad \tau=\alpha-\delta-\sigma.
\]
Then
\[
\rho=\beta-\alpha-\eta-2\nu+\sigma
\]
and
\[
\boxed{
E_{B,1}^{\rm opt}
=\beta+\frac9{10}\alpha
-\frac{19}{10}\delta-\eta-\nu-\frac9{10}\sigma,
}
\tag{6.2}
\]
\[
\boxed{
E_{B,2}^{\rm opt}
=\beta+\frac{11}{12}\alpha
-\frac{23}{12}\delta-\eta-\nu-\frac{11}{12}\sigma.
}
\tag{6.3}
\]
Every positive `delta,eta,nu,sigma` improves the estimate. Hence the worst layer is the primitive squarefree one
\[
\delta=\eta=\nu=\sigma=0.
\]
There
\[
E_{B,1}^{\rm opt}=\beta+\frac9{10}\alpha,\qquad
E_{B,2}^{\rm opt}=\beta+\frac{11}{12}\alpha.
\tag{6.4}
\]

## 7. Exact square-root boundary

At
\[
\alpha=1/2,
\]
the first Baker term requires
\[
\beta<1-\frac9{20}=\frac{11}{20},
\]
whereas the second requires
\[
\boxed{\beta<1-\frac{11}{24}=\frac{13}{24}.}
\tag{7.1}
\]
Since
\[
\frac{13}{24}<\frac{11}{20},
\]
the `QP^{11/12}` term is binding.

Therefore
\[
\boxed{13/24\text{ is a genuine Baker-component boundary.}}
\]
It is the balance between the residual `r`-family and Baker's second term after choosing the largest legal peeled-prime scale. It is not caused by the Poisson normalization.

Moreover, primitive descent is the worst case. From (6.2)–(6.3), positive `sigma` improves the optimized powers by `9sigma/10` and `11sigma/12`, respectively. Thus correcting the modulus from `a_0` to `a_0/d` preserves, rather than destroys, the primitive `13/24` wall.

## 8. Scope guardrail

This audit certifies only the arithmetic component satisfying the **post-descent** Baker window (3.4). It does not certify:

1. peeled primes larger than the descended Baker modulus scale;
2. all-small-prime peeled terms below the Baker lower range;
3. the giant-prime complement;
4. recombination of these pieces with the rest of Route139/Route138 into a complete exterior box.

Thus the valid conclusion is **not** “Route125 is solved up to `M<N^{13/24}`.” The valid conclusion is:

\[
\boxed{
\text{the corrected Baker-accessible prime-peel component has power saving for }
\beta<13/24-\varepsilon
\text{ at }\alpha=1/2.
}
\]

This component crosses the current complete Bettin–Chandee wall `10/19`, but H5 remains open.

## 9. Fixed-N and sign audit

The target `N` is fixed throughout. Baker averages only over the already-present outer modulus variable. No averaged-target theorem is substituted.

The Möbius/`kappa` signs are retained through the exact prime-peel identity. Absolute values are introduced only after isolating the Baker-accessible arithmetic component, at the point where Baker's cited `L^1` modulus theorem legally supplies the required cancellation in the prime variable.

No Cauchy-first positive shortcut is used.

## 10. Computational cross-check

`baker_ledger_check.py` and `baker_ledger_check.txt` provide an independent exact check of:

- 305 squarefree prime-peel coefficient cases;
- 107,070 finite exact phase-descent identities;
- the rational algebra of (5.3)–(5.4);
- the optimized formulas (6.2)–(6.3);
- the thresholds `11/20` and `13/24`.

These computations are finite checks only; the displayed lemmas have exact algebraic proofs above.

## 11. Primary-source ledger

Roger C. Baker, “Kloosterman sums with prime variable”, *Acta Arithmetica* 156.4 (2012), 351–372.

- p.351: definition of `S_q(a;x)` and coprimality hypotheses;
- p.352, Theorem 2: (1.1) with exact range (1.2);
- p.362: short-interval `S_q(a;x,beta)` and equation (3.1);
- pp.362–364: proof of Theorem 2 and the short-interval Type I/II bounds used for smooth partial summation.

No DRZ arXiv:2601.00292 v1 input is used.

## Reusable statement G354-A

**Baker prime-peel component lemma.** In a Route139 dyadic peeled-prime block, after the full gcd decomposition and primitive phase descent
\[
d=((N/g)j,a_0),\qquad q=a_0/d,
\]
if the peeled prime scale satisfies Baker's exact range
\[
Q^{1/2}\le P\le2Q,\qquad Q\asymp A/(gd),
\]
then the block is bounded by
\[
N^{E_{B,1}(\sigma)+o(1)}+N^{E_{B,2}(\sigma)+o(1)}
\]
with (5.3)–(5.4). Optimizing at `P\asymp Q` gives (6.2)–(6.3). At `A\asymp N^{1/2}`, the worst primitive layer is power-saving for
\[
M<N^{13/24-\varepsilon}.
\]
Nonprimitive descent only improves these exponents.

**Status:** `proved_lemma` conditional only on the cited Baker Theorem 2 and the already-certified Route125 Poisson setup; it is a component theorem, not a whole-box theorem.

Goldbach remains **OPEN**.
