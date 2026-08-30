# G320 RESULT — adversarial strength audit of Routes123–125 and H3

Date: 2026-08-30  
Durable child: `goldbach-g320-260830`  
Logical session: `s_a61a077f99f3f3ef04fa22cf`

## Verdict

**Proved theorem-interface guardrails / negative certificate against over-strengthened formulations.**

The post-wave proposals are not all equally dangerous.

1. **H3 is genuinely weaker only in its narrowest form:** one estimate for the one exact signed selector coefficient vector `c_R`, with no ordinary q-localizer uniformity and no positive q-energy replacement. As soon as a proposed H3 theorem is stable under an ordinary q cutoff, Route121's support gap isolates q=1. If it is also stable under k localization, k=2 gives the parity-restricted fixed-target two-Möbius atom.

2. **Route123 is genuinely weaker in a stronger algebraic sense.** Its positive log-moment q coefficients are
   \[
   c_R(q)(\log q)^j,\qquad j\ge1,
   \]
   and every one has coefficient zero at q=1. No linear combination of positive derivative moments can reproduce the zeroth selector vector, because `c_R(1)=1`. Thus the exact boundary target
   \[
   \mathcal B_1(N)=\sum_{dk<N}\mu(d)\log k\,D_R(N-dk)=o(N)
   \]
   does **not** secretly contain the q=1 atom via ordinary q localization. Any claimed derivative-only closure must identify an additional zeroth-order anchor/remainder carrying the missing q=1 mass.

3. **Route124's proved polygon is safely separated from the hard b=2 cell**, but a natural boxwise/localization-stable extension sufficient to cover all H1 boxes would necessarily estimate b=2 and hence a fixed-target additive two-Möbius correlation. The same full unlocalized H1 reassembly is exactly a fixed-target prime–Möbius convolution.

4. **Route125's proved h!=0 central region is likewise safe.** At b=2 its Bettin–Chandee exponents are already non-saving by a fixed power. But a full-mode, full-box, b-localization-stable completion of the log-lift would reassemble H1 and therefore contain the same prime–Möbius and b=2 two-Möbius hard objects.

5. **No direct implication to the weighted binary Goldbach asymptotic was found for the minimal coefficient-specific lemmas.** That implication would require an additional coefficient-uniform strengthening allowing the reflected Möbius weight to be replaced by `Lambda`, which is not needed by Routes123–125 or H3.

So the useful design rule is:

\[
\boxed{
\text{keep future H3/H4 statements exact and nonlocal; do not add localization uniformity “for convenience.”}
}
\]

Goldbach remains **OPEN**.

---

## Averaging source

Let

\[
L=\log N,
\qquad
R=\exp((\log\log(3N))^3).
\]

Route118 has

\[
\nu_R=c_R*\mu,
\qquad
c_R(q)=0\quad(2\le q\le R),
\]
with surviving support

\[
q=1
\quad\text{or}\quad
R<q\le Q_A,
\qquad
Q_A=\exp(O_A((\log\log N)^4))=N^{o(1)}.
\]

After the certified actual-modulus Type-I deletion, write

\[
K_q(N):=
\sum_{\substack{dk+qm=N\\
d/(d,q)>\sqrt{N/q}/(\log(N/q))^B}}
\mu(d)\mu(m)\log k.
\tag{320.1}
\]

The H3 proposal is the one exact signed aggregate

\[
\boxed{
\mathcal H_3(N)=\sum_q c_R(q)K_q(N).
}
\tag{320.2}
\]

The key distinction is whether the theorem sees only this coefficient vector or is promised uniformly after multiplying by q-localizers.

### Atom-span criterion

Let `a(q)` be any exact coefficient vector and suppose a theorem bounds

\[
\sum_q a(q)W(q)K_q
\]

uniformly for multipliers `W` in a class `mathcal W`. If the linear span of `aW`, `W in mathcal W`, contains the singleton vector `delta_1`, then the theorem already bounds `K_1` at the same scale.

For `a=c_R`, the support gap makes this immediate: a single ordinary smooth cutoff satisfying

\[
W(1)=1,
\qquad
W(q)=0\quad(q>R)
\]

selects only q=1 on `supp(c_R)`.

Hence

\[
\boxed{
\text{H3 + ordinary q-localizer uniformity}
\Longrightarrow
K_1(N)=o(N/L).
}
\tag{320.3}
\]

There is no hidden q-family-count loss: one cutoff does the extraction.

---

## Fixed-N audit

The target `N` remains fixed in every implication below.

### q=1 prime–Möbius face

Before expanding `Lambda`, the q=1 selector cell is

\[
S_1(N)=\sum_{m<N}\mu(m)\Lambda(N-m).
\tag{320.4}
\]

Thus a localization-uniform theorem isolating q=1 is already a fixed-target prime–Möbius theorem after restoring the certified Type-I collar.

### k=2 gives the fixed-target two-Möbius atom

If q=1 control is also stable under a k cutoff selecting only `k=2`, then for `N=2M`,

\[
(\log2)
\sum_{N^{1/2}L^{-B}<d<M}
\mu(d)\mu(2M-2d).
\]

Using

\[
\mu(2r)=-\mu(r)1_{r\text{ odd}},
\]

this is exactly

\[
\boxed{
-(\log2)
\sum_{N^{1/2}L^{-B}<d<M}
\mu(d)\mu(M-d)1_{M-d\text{ odd}}.
}
\tag{320.5}
\]

This is the parity-restricted fixed-target additive two-Möbius / Chowla-type diagnostic in Routes121/126. Its interval has macroscopic length; an `o(N/L)` estimate requires genuine cancellation.

The same atom appears in slope coordinates by a smooth b cutoff supported in `(3/2,5/2)`, which selects exactly the integer `b=2`.

---

## Route123 strength audit

Route123/G252 defines

\[
D_R(y)=\sum_{q\mid y}c_R(q)\mu(y/q)\log q
\]

and proves

\[
D_R(y)=0\quad(s_R(y)\le R),
\]

\[
D_R(y)\ne0\Longrightarrow R<s_R(y)\le R^2.
\tag{320.6}
\]

Its theorem-facing first derivative is

\[
\boxed{
\mathcal B_1(N)=
\sum_{dk<N}\mu(d)\log k\,D_R(N-dk)
=\sum_{x+y=N}\Lambda(x)D_R(y).
}
\tag{320.7}
\]

The natural requested scale is `B_1(N)=o(N)`, because the legal Mellin deformation gives it a prefactor `1/L`.

### Lemma G320-A — derivative hierarchy misses q=1 identically

For every `j>=1`, set

\[
a_j(q)=c_R(q)(\log q)^j.
\]

Then

\[
\boxed{a_j(1)=0.}
\tag{320.8}
\]

Therefore every linear combination of positive log-moment coefficient vectors has q=1 coefficient zero. It cannot equal the zeroth selector vector `c_R`, whose q=1 coefficient is 1.

This has three consequences.

- `B_1=o(N)` is genuinely weaker than a q=1 theorem under ordinary q localization.
- Even proving all finitely many `B_j`, `j>=1`, cannot algebraically reconstruct H3's zeroth-order coefficient.
- Any derivative-only smoothing argument that claims to close the zeroth aggregate must contain an additional zeroth-order anchor/remainder. If that extra statement is ordinary-q-localization stable, the hard atom returns by (320.3).

So Route123 is not merely "hard but smaller"; its first derivative is algebraically disjoint from the q=1 coefficient.

No exact reduction from the isolated boundary target (320.7) to (320.5) was found.

---

## Route124 strength audit

Route124 proves a complete fixed-N dyadic deletion when

\[
A=N^\alpha,
\qquad
Y=N^\gamma,
\qquad
\alpha\ge\frac12,
\]

\[
\boxed{11\alpha+2\gamma<6}
\tag{320.9}
\]

with fixed margin. The binding scale is

\[
N^{1/4}A^{11/8}Y^{1/4}N^{o(1)}.
\]

The b=2 cell has `B=O(1)` and `AB asy N`, hence

\[
\alpha=1+o(1).
\]

On a central b=2 slice, `Y asy N`, so `gamma=1+o(1)` and

\[
11\alpha+2\gamma=13+o(1).
\]

Even at a tiny reflected endpoint `gamma=0`, the left side is `11+o(1)>6`.

Thus the proved Route124 region is separated by a fixed exponent gap from the hard b=2 atom.

But suppose one strengthens Route124 into a theorem giving `o(N/L)` for **every remaining smooth H1 box**, uniformly under ordinary b localization. Then the b cutoff around 2 gives (320.5). Therefore

\[
\boxed{
\text{boxwise localization-stable Route124 closure}
\Longrightarrow
\text{fixed-target two-Möbius control}.}
\tag{320.10}
\]

Without b localization, full H1 recombines exactly:

\[
\begin{aligned}
\sum_{ab+y=N}\mu(a)\mu(y)\log b
&=\sum_{x+y=N}
\left(\sum_{a\mid x}\mu(a)\log(x/a)\right)\mu(y)\\
&=\boxed{\sum_{x+y=N}\Lambda(x)\mu(y).}
\end{aligned}
\tag{320.11}
\]

Hence a full global Route124-style deletion also controls the fixed-target prime–Möbius face.

The conclusion is not that the BC theorem cannot improve. It is that a **cellwise theorem advertised as covering the entire H1 domain** has crossed into the known hard fixed-target interface.

---

## Route125 strength audit

Route125 starts from the exact log-lift

\[
\mu(y)=-\frac1{\log y}
\sum_{mf=y}(\mu*\mu)(m)\log f
\qquad(y>1).
\tag{320.12}
\]

After gcd extraction and Poisson in f, the nonzero-frequency BC exponents are

\[
E_1=rac7{10}(\alpha+\beta)
+rac14\max(\alpha,\beta)+\frac3{20},
\]

\[
E_2=rac78(\alpha+\beta)
+rac18\max(\alpha,\beta),
\tag{320.13}
\]

where `A=N^alpha`, `M=N^beta`.

At `alpha=beta=1/2`, Route125 gives `N^{39/40+o(1)}` for h!=0. At `alpha=1/2`, its first large-M failure is `beta=10/19`.

For b=2, however, `A asy N`, so `alpha=1`. With a macroscopic reflected share `MF asy N` and `0<=beta<=1`,

\[
\boxed{E_1=\frac{11}{10}+\frac7{10}\beta>1,}
\]

\[
\boxed{E_2=1+\frac78\beta\ge1.}
\tag{320.14}
\]

Thus the current off-zero lemma does not secretly approach b=2; it fails there by a fixed exponent.

The exact identity (320.12) nevertheless implies that a future theorem controlling all M/F boxes, the h=0 mode, and all A/B boxes would reassemble H1. Consequently:

\[
\boxed{
\text{full Route125 reassembly}
\Longrightarrow
\text{fixed-target prime–Möbius control},
}
\tag{320.15}
\]

and if that theorem is also ordinary-b-localization stable,

\[
\boxed{
\text{full localized Route125 reassembly}
\Longrightarrow
\text{the b=2 two-Möbius atom}.}
\tag{320.16}
\]

By contrast, a theorem only for the current h!=0 projection, or only for its missing zero mode inside the already-central `alpha~1/2` region, does not itself imply (320.5).

---

## H3: genuinely weaker aggregate versus Goldbach-strength uniformity

The one exact statement

\[
\boxed{
\sum_q c_R(q)K_q(N)=o(N/L)
}
\tag{320.17}
\]

with fixed `N` and no multiplier promise is genuinely weaker than separate q=1 control. It is one signed linear functional, and Route121 leaves open cancellation between q=1 retained-share terms and q>R corrections on different excluded shares.

The following upgrades are not benign:

- uniformity under ordinary q smooth/dyadic cutoffs;
- positive q-L2 or BDH replacement;
- any multiplier class whose linear span contains the q=1 selector;
- after extracting q=1, ordinary k localization.

The first and third imply (320.3); positive q-energy contains `|K_1|^2`; the last yields (320.5).

Therefore the minimally honest H3 theorem statement should remain **one exact nonlocal signed coefficient vector**, with no default claim that the estimate survives q-cell extraction.

The same principle applies to the Route111 slope aggregate: one exact signed sum over b can be genuinely weaker, whereas b-localizer uniformity contains b=2.

---

## Binary Goldbach asymptotic audit

The minimal coefficient-specific targets above do not by themselves specialize to

\[
\sum_{x+y=N}\Lambda(x)\Lambda(y).
\tag{320.18}
\]

What the over-strengthened localized versions force is first:

- fixed-target prime–Möbius, via (320.11); and
- fixed-target additive two-Möbius, via (320.5).

A theorem additionally uniform under replacing the reflected Möbius coefficient by a class containing `Lambda` would contain (320.18) as a coefficient specialization. But that coefficient-uniform generalization is strictly stronger than what Routes123–125 or H3 require and should not be built into a minimal future lemma.

Thus G320 does **not** claim that every closure-strength post-wave lemma automatically proves the binary Goldbach asymptotic. The hidden-strength reductions established here are specifically to the prime–Möbius and two-Möbius fixed-target interfaces unless extra coefficient uniformity is assumed.

---

## Quantitative ledger

| interface | current safe range / coefficient | closure-strength trap |
|---|---|---|
| H3 q aggregate | one exact `c_R`; q=1 plus `R<q<=Q_A=N^{o(1)}` | ordinary q cutoff isolates q=1 with one multiplier |
| q=1 hard slice | `d>N^{1/2}L^{-B}` | k=2 leaves a macroscopic `Theta(N)` fixed-target μμ sum requiring `o(N/L)` |
| Route123 | `c_R(q)log q`; support `R<s_R(y)<=R^2`; target `B_1=o(N)` | positive log moments never carry q=1; danger appears only when zeroth mass/localizer uniformity is added |
| Route124 | `11alpha+2gamma<6` | b=2 has `alpha=1`; central b=2 gives LHS `13`, even gamma=0 gives `11` |
| Route125 h!=0 | central root `N^{39/40+o(1)}`; at alpha=1/2 reaches beta<10/19 | b=2 has alpha=1, giving `E1>1`, `E2>=1` for all beta>=0 |
| full H1 | polylog many dyadic boxes | exact recombination is prime–Möbius; b=2 localization is fixed-target μμ |

No adversarial implication above relies on summing absolute values over `Q_A` cells. In particular, the q=1 and b=2 traps are **single-cell** reductions, so a theorem cannot evade them by arguing that the problematic cell is only one member of a large family.

---

## Primary-source ledger

### Bettin–Chandee

S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769.

Independently inspected cached primary source.

- Theorem 1 (`thm:boundTri`, printed pp.2--3): arbitrary complex dyadic coefficient sequences `alpha_m`, `beta_n`, `nu_a`; sum restricted by `(m,n)=1`; nonzero phase `vartheta`; explicit two-term bound with conductor factor `(1+|vartheta|A/(MN))^{1/2}`.
- Remark 1: controlled smooth phase perturbation is allowed with the stated conductor change.
- Averaging variables: the trilinear variables themselves; there is no target average.
- AP primitivity: not an AP theorem; only the inverse condition `(m,n)=1` is relevant.

### Wright 2026

Thomas Wright, arXiv:2604.25177v2, primary TeX SHA-256 `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`.

- Theorem 2.1 / `BCimprovement`: arbitrary dyadic coefficient sequences; `(m,nR)=1`; `M<<N^2`; polynomially bounded fixed denominator factor `R`; nonzero phase; five-term asymmetric bound.
- The source explicitly states that `R=1` is Bettin–Chandee (7.2).
- No Goldbach-target averaging is present.

These primary theorems are used only to confirm the accepted Route124/125 positive-region interfaces. The new G320 atom-span, derivative-q=1, recombination, and b=2 implications are exact algebra and do not import an external theorem.

---

## Reusable statement

### Lemma G320-A — atom-span no-free-lunch

If an estimate for `sum_q a(q)W(q)K_q` is uniform over a multiplier class whose restricted coefficient vectors span `delta_1`, then it implies the q=1 estimate. For the Route118 vector `a=c_R`, one ordinary below-gap cutoff suffices because `c_R(q)=0` on `2<=q<=R`.

### Lemma G320-B — positive selector derivatives cannot absorb zeroth mass

For every `j>=1`, `c_R(1)(log1)^j=0`. Hence no linear combination of positive q-log derivative vectors can reproduce `c_R`, which has q=1 coefficient 1. A derivative-only Route123 closure must therefore hide an additional zeroth-order anchor/remainder.

### Lemma G320-C — localization-stable H1 closure contains the b=2 atom

Any `o(N/L)` theorem for every smooth H1 block, uniform under ordinary b localization and covering the full remaining H1 domain, implies the fixed-target parity-restricted two-Möbius estimate (320.5). Without b localization, reassembling all blocks gives the fixed-target prime–Möbius convolution (320.11).

These statements give a practical rule for future theorem formulation: **ask for the narrow signed aggregate actually needed, not a convenient uniform family that spans a forbidden atom.**

---

## Finite/exact checker

`strength_audit_check.py` was run successfully. It verifies on finite ranges:

- the q support gap and q=1-only below-gap localization;
- the q=1 zero of the Route123 derivative coefficient;
- `D_R(y)=0` on retained fibers and `D_R(y) != 0 => s_R(y)<=R^2`;
- exact H1-to-prime–Möbius recombination;
- exact b=2 parity specialization.

The checker is finite evidence; the RESULT statements above are proved algebraically.

---

## Goldbach

**OPEN.** G320 does not estimate H3, `B_1`, the missing Route125 zero mode, or the remaining H1 core. It identifies which proposed strengthenings remain genuinely aggregate and which formulations would silently demand the already-known hard fixed-target atom.
