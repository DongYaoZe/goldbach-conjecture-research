# G147 RESULT — signed affine cutoff engineering does not break the frozen semiprime/parity obstruction

Date: 2026-08-29  
Durable child: `goldbach-g147-260829`  
Logical session: `s_ce580d30e2f4de7085098d7e`

## Verdict

**ROUTE074'S CENTRAL NO-GO SURVIVES HOSTILE AUDIT, with two endpoint/error-accounting refinements and one stronger subpower obstruction.**

Let

\[
\alpha_j=N^{\eta_j},\qquad \theta_j\in\mathbb R,
\qquad \sum_j\theta_j=1,
\]

where the chosen cutoff representations are all analytically admissible in the audited Route064/072 sense. Define the signed step kernel

\[
F(t)=\sum_j\theta_j\mathbf 1_{t\le\eta_j}.
\]

For every squarefree composite \(m\), the affine **physical** coefficient is exactly

\[
\boxed{
W_F(m)=
\sum_{d\mid m}\mu(d)\log d\,
F\!\left(\frac{\log d}{\log N}\right).
}
\tag{1}
\]

On a common Route064 bulk, after keeping the whole off-divisor mean until its audited evaluation and restoring the globally negligible nonprimitive packet,

\[
\boxed{
C_F(m)=W_F(m)+\mathfrak S(N)\mu(m)
+O(\|\theta\|_1\varepsilon_N),
}
\tag{2}
\]

where \(\|\theta\|_1=\sum_j|\theta_j|\) and \(\varepsilon_N\) is a uniform per-cutoff coefficient error. The coefficient of the parity term is still exactly one because \(\sum_j\theta_j=1\).

Negative weights do create arbitrary oscillatory heights on the **intermediate** cutoff bands. They do **not** change the two forced outer plateaux. If

\[
\eta_-:=\min_j\eta_j,\qquad
\eta_+:=\max_j\eta_j,
\]

then the exact endpoint statements are

\[
\boxed{F(t)=1\quad(t\le\eta_-),}
\tag{3}
\]

and

\[
\boxed{F(t)=0\quad(t>\eta_+).}
\tag{4}
\]

At \(t=\eta_+\), an endpoint atom may remain; at \(t=\eta_-\), no freedom remains at all. Equation (3) is slightly stronger than Route074's displayed strict version and follows from the primary Huang--Li convention \(d\le\alpha\) on the low side.

These plateaux imply two affine-invariant hostile cells:

\[
\boxed{
W_F(pq)=-\log p,\qquad
C_F(pq)=\mathfrak S(N)-\log p+\text{small}
}
\tag{5}
\]

whenever \(p\le\alpha_-\) while \(q,pq>\alpha_+\), and

\[
\boxed{
W_F(p_1p_2q)=0,\qquad
C_F(p_1p_2q)=-\mathfrak S(N)+\text{small}
}
\tag{6}
\]

whenever \(p_1p_2\le\alpha_-\) and \(q>\alpha_+\). Neither coefficient contains any \(\theta_j\).

Most importantly, at the currently audited complete subpower cutoff

\[
\alpha_0=\exp((\log\log(3N))^3),
\]

one can place the small semiprime factor in the **upper part of the frozen core**, e.g.

\[
\frac{\alpha_0}{2}<p<\alpha_0,
\qquad q\asymp N/p,
\qquad pq\asymp cN.
\]

Then for every analytically legal affine family whose cutoffs are all at least \(\alpha_0\),

\[
\boxed{
W_F(pq)=-(1+o(1))(\log\log N)^3,
}
\tag{7}
\]

and since \(\mathfrak S(N)\ll\log\log N\),

\[
\boxed{
C_F(pq)=-(1+o(1))(\log\log N)^3.
}
\tag{8}
\]

This strengthens the earlier \(p\asymp\sqrt{\alpha_0}\) stress test. The obstruction cannot be pushed below the certified subpower core by affine engineering: it can be placed arbitrarily close to that core's upper edge. A pure-parity \(\Omega=3\) cell also survives inside the same frozen core via \(p_1p_2\le\alpha_0\).

Thus **finite signed affine cutoff engineering is not a parity-breaking mechanism**. Its only plausible value is theorem-interface preconditioning on intermediate annuli. Goldbach remains open.

---

## 1. Error accounting: the missing norm is \(\|\theta\|_1\)

Suppose an audited cutoff representation satisfies

\[
E_j(N)=E_*(N)+R_j(N).
\]

Then, using only \(\sum_j\theta_j=1\),

\[
\sum_j\theta_jE_j-E_*
=
\sum_j\theta_jR_j,
\]

and therefore

\[
\boxed{
\left|\sum_j\theta_jR_j\right|
\le
\|\theta\|_1\max_j|R_j|.
}
\tag{9}
\]

There is no right to assume cancellation among unknown errors merely because the affine coefficients have signs.

This gives the exact hierarchy requested by G147.

### Fixed coefficients

For a fixed finite family and fixed real coefficients,

\[
\|\theta\|_1=O(1),
\]

so every arbitrary-logarithmic representation theorem survives unchanged after adjusting its implied constant.

### Polylogarithmically growing coefficients

If

\[
\|\theta(N)\|_1\ll(\log N)^K
\]

for a fixed \(K\), and the underlying cutoff error is **uniform over the selected family**, then asking the parent theorem for \(A+K+O(1)\) powers gives

\[
\sum_j\theta_jE_j
=E_*+O_A(N/\log^A N).
\]

If the number of cutoffs grows, a bound on each \(|\theta_j|\) is insufficient; the relevant quantity remains the total \(l^1\) norm.

### N-dependent cutoff families

Two independent requirements now appear:

1. \(\|\theta(N)\|_1\) must be absorbable by the available error rate;
2. the cutoff theorem itself must be uniform over all selected \(\eta_j(N)\).

G133/Route072 certify compact fixed-power uniformity away from \(0\) and \(1/2\). G116 certifies the specific full subpower scale \(\alpha_0=e^{(\log\log N)^3}\). The cited results do **not** supply a uniform theorem for an arbitrarily growing N-dependent cloud of cutoffs descending through the gap between those regimes.

Super-polylogarithmic affine total variation is likewise not licensed merely because every *fixed* logarithmic saving is available. A stronger quantitative uniform error theorem would be required.

So an attempted escape based on enormous coefficients is not a counterexample to the no-go: it leaves the proven affine representation regime before it changes the frozen algebra.

---

## 2. Exact coefficient before any mean asymptotic

The source-level convention is

\[
\Lambda_\alpha(m)=
\sum_{d\mid m,\,d\le\alpha}\mu(d)\log(1/d),
\]

\[
\widetilde\Lambda_\alpha(m)=
\sum_{d\mid m,\,d>\alpha}\mu(d)\log(1/d).
\]

For squarefree composite \(m\), the full Mobius-log divisor sum is zero, so the high-side physical coefficient may be written

\[
W_\alpha(m)
=
\sum_{d\mid m,\,d\le\alpha}\mu(d)\log d.
\]

Averaging with signed coefficients proves (1) exactly.

The exact **primitive centered** coefficient must still retain the whole Route006 mean:

\[
\boxed{
C_F^*(m)
=
\sum_j\theta_jP^*_{N,\alpha_j}(m)
-\mu(m)\sum_j\theta_jJ_{N,\alpha_j}(m),
}
\tag{10}
\]

with

\[
J_{N,\alpha}(m)
=
\sum_{\substack{k\le\lceil m/\alpha\rceil-1\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m}.
\]

Equation (2) is the audited **bulk simplification** of (10), not an exact pointwise identity in the tiny mean-exception range. This preserves the G119/G120 warning against a factor-restricted mean.

---

## 3. Signed weights give arbitrary intermediate plateaux — and nothing at the ends

Aggregate repeated cutoffs and write

\[
\eta_1<\eta_2<\cdots<\eta_r,
\qquad w_1+\cdots+w_r=1.
\]

Then

\[
F(t)=
\begin{cases}
1,&t\le\eta_1,\\
\sum_{k=i}^r w_k,&\eta_{i-1}<t\le\eta_i,\quad 2\le i\le r,\\
0,&t>\eta_r.
\end{cases}
\tag{11}
\]

Every intermediate height may be an arbitrary real number; it can be negative or much larger than one. Conversely, every finite real step profile satisfying the forced boundary conditions can be encoded by choosing its jumps as the \(w_i\).

This is the exact finite-dimensional power of signed affine engineering.

Repeated cutoffs do not evade (11): they merely replace several weights at one exponent by their sum.

Endpoint atoms do not evade it either:

- at the minimum endpoint, all indicators equal one, so \(F(\eta_-)=1\) exactly;
- at the maximum endpoint, \(F(\eta_+)\) equals the total weight attached to that maximum cutoff and may be nonzero;
- immediately above the maximum, \(F=0\).

The hostile cells below use only the first region and the strict upper region, so the maximum atom is irrelevant.

---

## 4. Exact frozen semiprime no-go

For \(m=pq\), write

\[
x=\frac{\log p}{\log N},
\qquad y=\frac{\log q}{\log N}.
\]

The exact physical formula is

\[
W_F(pq)
=-\log p\,F(x)
-\log q\,F(y)
+\log(pq)F(x+y).
\tag{12}
\]

If

\[
p\le\alpha_-,\qquad q>\alpha_+,\qquad pq>\alpha_+,
\]

then (3)--(4) turn (12) into the exact identity

\[
\boxed{W_F(pq)=-\log p.}
\]

On the common bulk,

\[
\boxed{C_F(pq)=\mathfrak S(N)-\log p+\text{controlled error}.}
\]

This is invariant under:

- negative affine weights;
- arbitrarily oscillatory intermediate heights;
- repeated cutoffs;
- minimum endpoint placement;
- arbitrary maximum endpoint atoms;
- N-dependent choices of all of the above.

The only algebraic escape is to lower the minimum cutoff below the chosen \(p\).

---

## 5. Exact pure-parity \(\Omega=3\) no-go

Let

\[
m=p_1p_2q,
\qquad a=p_1p_2\le\alpha_-,
\qquad q>\alpha_+.
\]

Every divisor of \(a\) sees \(F=1\), while every divisor containing \(q\) sees \(F=0\). Thus

\[
W_F(m)
=
\sum_{d\mid a}\mu(d)\log d
=0,
\]

because \(a\) is squarefree composite. Since \(\mu(m)=-1\),

\[
\boxed{C_F(m)=-\mathfrak S(N)+\text{controlled error}.}
\tag{13}
\]

The physical derivative vanishes, so this cell isolates the parity term itself. Signed cutoff weights cannot modify it as long as their total mass is one.

Equations (12)--(13) are coefficient obstructions, not lower bounds for the number of reflected primes in these cells. A theorem controlling the corresponding signed correlations is still the missing analytic input.

---

## 6. Strongest subpower stress test

Put

\[
\ell=\log\log(3N),
\qquad
\alpha_0=e^{\ell^3}.
\]

G106/G116 certify the complete infrastructure at \(\alpha_0\). If every cutoff in an affine family is at least \(\alpha_0\), then every divisor \(d\le\alpha_0\) lies in the common frozen plateau, even if the actual minimum cutoff is larger.

Choose a prime

\[
\frac{\alpha_0}{2}<p<\alpha_0
\]

away from the prime divisors of \(N\), and a large prime factor \(q\asymp N/p\) in a factor-geometry box with \(pq\asymp cN\). Then

\[
\log p=\ell^3+O(1),
\]

so (5) gives

\[
C_F(pq)
=\mathfrak S(N)-\ell^3+O(1)+\text{small}.
\]

Using \(\mathfrak S(N)\ll\ell\),

\[
\boxed{C_F(pq)=-(1+o(1))\ell^3.}
\tag{14}
\]

Thus the strongest elementary plateau stress test is of order \(\log\alpha_0\), not merely \(\tfrac12\log\alpha_0\).

For the pure-parity cell, take two small primes with

\[
p_1p_2\le\alpha_0
\]

and a large \(q\). Then (13) gives a negative \(-\mathfrak S(N)\) coefficient inside the same certified core.

Consequently:

\[
\boxed{
\text{signed affine engineering cannot move every hostile cell below }
\alpha_0=e^{(\log\log N)^3}.
}
\tag{15}
\]

To make the entire frozen derivative scale no larger than the worst singular-series scale would require roughly

\[
\log\alpha_{\min}=O(\log\log N),
\]

i.e. a polylogarithmic minimum cutoff. No cited full infrastructure theorem reaches that regime. This is a necessary-scale diagnosis, not a proof that a polylog cutoff would solve the remaining correlation.

---

## 7. Why huge N-dependent coefficients do not rescue the mean

One might try to keep the physical plateau fixed but exploit the fact that the exact mean kernels \(J_{N,\alpha_j}(m)\) are not literally identical, choosing huge positive and negative \(\theta_j(N)\) so their tiny differences become order one.

At the subpower cutoff, G106 gives pointwise coefficient errors of the schematic size

\[
\operatorname{poly}(\log\alpha_0,\ell)
\exp(-c\ell^{3/2}).
\]

To amplify such a difference to the order \(\ell^3\) needed to cancel (14) requires total variation of inverse-exponential size, much larger than every fixed power of \(\log N\).

But the **global** affine representation error is simultaneously multiplied by the same \(\|\theta\|_1\) in (9). Current Route064/072 statements only promise arbitrary *fixed* logarithmic savings; they do not support this inverse-exponential amplification.

Hence this maneuver is outside the certified representation regime. It is not a successful affine construction.

---

## 8. The strongest legal theorem-interface benefit

There is a useful exact telescoping interpretation. With the distinct cutoffs sorted as above, define

\[
h_i:=\sum_{k=i}^r w_k.
\]

Then

\[
\boxed{
\sum_{i=1}^r w_iE(\alpha_i)
=E(\alpha_1)
+
\sum_{i=2}^r h_i
\bigl(E(\alpha_i)-E(\alpha_{i-1})\bigr).
}
\tag{16}
\]

Thus signed affine engineering is exactly a signed linear combination of **consecutive whole cutoff differences**.

Route072 tells us what grouping is presently legal: whole physical annuli / whole cutoff differences may be controlled, but their semiprime-, least-prime-, \(\Omega\)-, or boundary-restricted subpackets may not be declared small. G130/G133 show that the whole annulus can be tiny precisely because of cancellation across hostile sectors.

Therefore the narrowest currently justified use of an oscillatory \(F\) is:

1. keep each consecutive annulus as a whole original Route006/Route072 packet, including its compatible mean bookkeeping; or
2. carry the induced signed step weight into Route070's pre-Cauchy special least-prime coefficient and seek a new estimate for the joint additive-product relation
   \[
   ab+pcd=N
   \]
   before Cauchy/absolute values erase the Mobius sign.

The second option is a genuine theorem-design direction, but the affine kernel does not itself supply the missing estimate. It does not make the Route070 coefficient well-factorable, remove the reflected prime quotient, or touch the frozen cells (5)--(6).

The primary Wu and Matomaki--Zuniga passages inspected in this audit reinforce the same warning: their useful switching certificates become one-sided by non-negativity / positive-part operations and therefore cannot simply be transported through an arbitrary signed centered coefficient.

---

## 9. Reproducible exact check

`outputs/G147/affine_cutoff_check.py` uses exact rational arithmetic. It verifies the kernel identity in 500 random signed/repeated-cutoff cases and a deliberately oscillatory example with aggregate weights

\[
(\eta,w)=(1/5,-1),(1/4,-4),(1/3,6).
\]

The run confirms

```text
F(eta_min)=1,
F(eta_max)=6,
F(t>eta_max)=0,
frozen semiprime W_F/logN=-1/10,
frozen Omega3 W_F/logN=0.
```

This computation is only corroboration; the divisor identities above are exact proofs.

---

## 10. Classification

| G147 claim | verdict |
|---|---|
| finite signed affine combination with fixed coefficients preserves arbitrary-log representation accuracy | **proved**, with constants depending on `||theta||_1` |
| polylog-growing affine coefficients are harmless | **proved conditionally on uniform cutoff estimates and polylog `l1` norm** |
| bounding each coefficient suffices for a growing family | **false**; total `l1` norm is the relevant quantity |
| arbitrary N-dependent cutoff cloud is already covered | **not certified**; uniformity is missing near the moving subpower endpoint |
| exact squarefree physical coefficient is the nonmonotone `F`-kernel (1) | **proved exact** |
| full centered bulk coefficient keeps `+S(N)mu(m)` | **proved from whole-mean evaluation and `sum theta=1`** |
| `F=1` only for `t<eta_min` | **sharpened**: actually `F=1` for `t<=eta_min` |
| `F=0` at `t=eta_max` | **false in general**; a maximum endpoint atom may remain |
| `F=0` for `t>eta_max` | **proved exact** |
| negative weights can make arbitrary intermediate finite step heights | **proved exact** |
| repeated cutoffs enlarge the design space | **refuted**; they only aggregate weights |
| signed affine weights alter the frozen semiprime coefficient | **refuted exactly** |
| signed affine weights alter the frozen pure-parity `Omega3` coefficient | **refuted exactly** |
| N-dependent weights/exponents remove the plateau algebra | **refuted exactly** |
| huge coefficients can legally amplify tiny mean differences under current error theorems | **not certified; they destroy the known affine error budget** |
| all hostile cells can be pushed below `alpha0=exp((loglog N)^3)` | **refuted** |
| strongest simple subpower semiprime stress is only `-(1/2)(loglog N)^3` | **improved** to `-(1+o(1))(loglog N)^3` by taking `p` just below `alpha0` |
| whole alpha-invariance implies sectorwise smallness | **refuted / explicitly forbidden** |
| affine engineering yields a new unconditional scalar bound | **no**; it is a gauge/preconditioning freedom on already-invariant whole annuli |
| plausible narrow theorem interface | **Route072 whole consecutive annuli, or Route070 pre-Cauchy signed `q=pc` grouping** |
| Goldbach conjecture | **open** |

---

## Bottom line

The signed extension buys exactly one thing: arbitrary finite oscillation of the divisor-cutoff kernel **between** its minimum and maximum cutoffs. It does not buy freedom at either end, and it does not reduce the coefficient-one centered parity term.

The strongest hostile theorem-level statement from this audit is:

> For every analytically legal finite signed affine family of audited cutoffs with total coefficient one, the common region below the minimum cutoff is frozen with weight one and the region strictly above the maximum cutoff is frozen with weight zero. Consequently one-small-factor semiprimes and two-small-factor/one-large-factor `Omega3` cells have affine-invariant coefficients `S(N)-log p` and `-S(N)` respectively. With the current minimum complete cutoff `alpha0=exp((loglog N)^3)`, the semiprime derivative can be as large as `-(1+o(1))(loglog N)^3` while remaining inside the frozen certified core.

Therefore Route074's affine cutoff engineering is useful only as a possible **theorem-interface preconditioner**. It is not a parity-breaker and does not close Goldbach. A new signed cross-cell/pre-Cauchy correlation theorem is still required.
