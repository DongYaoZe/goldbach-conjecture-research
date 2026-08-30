# G520 RESULT — sparse target-divisor averaging does not close the large-determinant reflected H4 bulk

Date: 2026-08-31 local / durable child `goldbach-g520-260830`  
Status: **FAIL as a closure mechanism; sharp weighted sparse-family no-go certificate. Goldbach OPEN.**

## Verdict

Starting from G500's invariant Route212 formulation, I tested whether four current resources can be combined:

1. Guo 2026 growing-shift / moment theorems;
2. Tao--Teräväinen common exceptional sets;
3. Mangerel's pointwise reflected Liouville theorem;
4. the actual averaging available over `d|C`.

**They do not yield cancellation for the exact fixed-target H4 component. No new unconditional beyond-joint-root deletion is obtained.**

The main new quantitative reason is that the divisor-selected family is not merely sparse; it is also **strongly nonuniformly weighted**.

For the Route212 bulk

\[
Ek+Bun=C,
\qquad E\asymp Q,
\qquad k\asymp K:=C/Q,
\qquad BXY\asymp C,
\]

put

\[
d=(Bu,k),\qquad a=Bu/d,\qquad b=k/d,\qquad C'=C/d.
\]

Solvability forces `d|C`, and the two Möbius forms have exact determinant

\[
\boxed{C'=C/d\gg\max\{Y,Q\}.}
\tag{1}
\]

For a fixed divisor layer,

\[
\#\{(u,k):(Bu,k)=d\}
\ll
\left(X\frac{(B,d)}d+1\right)
\left(\frac Kd+1\right),
\tag{2}
\]

while the natural bulk parameter length is

\[
T_{u,k}\asymp d\frac Q{BX}.
\tag{3}
\]

Hence the leading absolute mass of the `d`-component is

\[
\boxed{
\mathfrak M_d^{\rm abs}
\asymp
XY\frac{(B,d)}d
}
\tag{4}
\]

at macroscopic scale, up to dyadic/logarithmic factors and boundary terms.

Thus the `d`-family is **not** an average of `tau(C)` comparably sized components. Small `d` can carry essentially the whole natural mass.

In particular, whenever populated, the `d=1` layer has positive Euler density

\[
\boxed{
\frac1{\zeta(2)}
\prod_{p\mid B}\frac1{1+1/p}
}
\tag{5}
\]

among dyadic `(u,k)` pairs. This may lose only an inverse-loglog type factor for very composite `B`; it is nowhere near an arbitrary power of `log N`.

Therefore an exceptional-set theorem that leaves one heavy small-`d` layer uncontrolled is insufficient, even if almost every ambient shift is good.

---

## 1. Why `tau(C)` does not provide an averaging resource

The determinant targets are

\[
\mathcal D_C=\{C/d:d\mid C,\ d\text{ admissible}\},
\]

so

\[
|\mathcal D_C|\le\tau(C)=C^{o(1)}.
\tag{6}
\]

But this is only an **upper** bound. For divisor-poor adversarial `C`, the family may have only `O(1)` elements.

Consequently a statement such as

\[
|\mathcal E\cap[1,H]|\ll H(\log H)^{-A}
\]

does not imply that even one selected `C/d` is nonexceptional. In polynomial-size windows the permitted bad set can be vastly larger than `tau(C)`.

Even if cardinality happened to force some good selected targets for a special `C`, it would not control the relevant weighted bad mass because of (4).

The theorem actually needed would have to show something like

\[
\sum_{\substack{d\mid C\\C/d\in\mathcal E}}
\frac{(B,d)}d
\ll(\log N)^{-A},
\tag{7}
\]

or directly estimate the signed H4 family. None of the audited results supplies (7).

---

## 2. Tao--Teräväinen v2: a common exceptional set still gives no information on the sparse family

Primary source: Tao--Teräväinen, arXiv:2512.01739v2.

Their quantitative correlation theorem supplies one common measurable exceptional set

\[
\mathcal E\subset[\sqrt X,X]
\]

with normalized logarithmic measure

\[
\frac1{\log X}\int_{\mathcal E}\frac{dt}{t}
\ll\mathcal L^{-c}.
\tag{8}
\]

This is powerful for continuum/log-density statements, but a finite divisor-generated set has logarithmic measure zero. Therefore (8) is logically compatible with **every selected H4 scale lying in the exceptional set**.

So the fact that the exceptional set is common over the small parameter family does not help the fixed sparse `C/d` family.

There is also an independent theorem-interface failure: the clean Liouville affine specialization requires all affine coefficients/intercepts to be polylogarithmic, while Route212 has the large determinant (1) and reflected squarefree/AP structure.

**TT verdict: FAIL for G520.**

---

## 3. Guo v3: stronger integer exceptional sets and moments, still no fixed sparse-family theorem

Primary source: Guo, arXiv:2608.23500v3 (26 Aug 2026).

### Integer exceptional cardinality

For every fixed `0<eta<1` and every fixed `A>0`, Guo gives a set

\[
\mathcal E_{x,\eta}
\subset[1,\exp((\log x)^\eta)]\cap\mathbb Z
\]

with

\[
\boxed{
|\mathcal E_{x,\eta}|
\ll
\exp((\log x)^\eta)(\log x)^{-A}.
}
\tag{9}
\]

Outside it, a logarithmically weighted Liouville shift correlation receives a fixed power-log saving.

This is much more arithmetic than the TT scale exceptional set, but (9) still does not imply transversality with `\mathcal D_C`: the ambient bad-set budget may be much larger than `tau(C)`, and even a small bad subset may contain the heavy low-`d` layers.

### One exceptional conductor

Guo further identifies the exceptional shifts through at most one Landau--Page conductor `q_0`:

\[
\boxed{
\mathcal E_R
=
\left\{h:\frac{q_0}{(q_0,h)}\le R^2\right\}.
}
\tag{10}
\]

This looks promising for a divisor family, but it does not yield a uniform fixed-target theorem. In any attempted application for which the selected `d=1` target `h=C` lies inside Guo's permitted shift window, if the possible conductor satisfies

\[
q_0\mid C,
\]

then

\[
\frac{q_0}{(q_0,C)}=1,
\]

so that heavy target is exceptional by (10). If `C` lies outside the permitted shift window, the theorem does not attach in the first place. The fixed adversarial Goldbach target cannot be assumed coprime to `q_0`.

Guo's small-radical and bounded-prime-support corollaries therefore give useful *conditional arithmetic diagnostics*, but no uniform H4 deletion.

### Shift moments

Guo also proves strong logarithmic shift-window moments, including arbitrary 1-bounded second sequences. This can encode reflection in an **ambient averaged family** by taking, schematically,

\[
b(m)=\lambda(T-m).
\]

But the H4 targets `C/d` are a sparse selected family, not a contiguous shift window. Applying Hölder/Markov on the ambient window pays its length, not the actual weighted divisor family.

There are further independent mismatches:

- Guo's correlations have harmonic weight `1/n`;
- H4 needs an unweighted physical component with arbitrary-log saving;
- the first H4 factor is Möbius with squarefree/AP restrictions;
- the pointwise polylog-shift theorem is same-direction and cannot be converted into the reflected large-fixed-sum geometry by a harmless translation.

A harmonic bound of size `O(1)` or `(log x)^epsilon` only gives an `O(x)`-scale unweighted estimate after partial summation; it does not produce `x(log x)^{-A}`.

**Guo verdict: FAIL for the exact G520 component, despite being the sharpest current near-miss.**

---

## 4. Mangerel: right reflected geometry, insufficient quantitative/component strength

Primary source: A. P. Mangerel, arXiv:2404.12117.

For every sufficiently large integer `M`, Mangerel proves

\[
\boxed{
\left|
\sum_{1\le m<M}\lambda(m)\lambda(M-m)
\right|<M-1.
}
\tag{11}
\]

This is pointwise in the reflected target, so it matches the global fixed-sum geometry better than the shift theorems.

But it gives only strict non-extremality, not `o(M)`, a fixed proportion saving, or `M(log M)^{-A}`. More importantly it controls the **whole reflected convolution**, whereas H4 needs a squarefree/AP-selected component with the outer signed `u,k` family restored.

Applying (11) separately to all `C/d` cannot assign cancellation to those selected components.

**Mangerel verdict: FAIL for G520.**

---

## 5. Exact sparse-family no-go

The four ingredients therefore do not complement each other's gaps:

| Resource | Exact failure on G520 |
|---|---|
| TT common exceptional set | logarithmic-measure control can contain all finitely many selected scales for free |
| Guo exceptional cardinality | ambient bad budget need not be smaller than `tau(C)`; no weighted transversality |
| Guo one-conductor structure | adversarial `q_0|C` can make heavy `d=1` exceptional |
| Guo shift moments | contiguous ambient shift average + harmonic weight + reflection/component mismatch |
| Mangerel reflected theorem | only strict non-extremality of the whole reflected sum |
| averaging over `d|C` | at most `tau(C)` points, possibly very few; weights roughly `(B,d)/d` |

The central new certificate is therefore

\[
\boxed{
\text{ambient density-one cancellation cannot be transferred to the H4 divisor family without a weighted arithmetic transversality theorem.}
}
\tag{12}
\]

A cardinality comparison alone is insufficient, and the exact weights show why.

---

## 6. Sharp missing theorem

A theorem that actually crosses the G500 frontier must directly estimate the selected family. One exact form is

\[
\boxed{
\begin{aligned}
&\sum_{d\mid C}
\sum_{\substack{u\asymp X,\ k\asymp C/Q\\(Bu,k)=d}}
\mu(u)(\log k)
\sum_{t\in I_{u,k}}
\mu\!\left(n_0+\frac{k}{d}t\right)
\mu\!\left(E_0-\frac{Bu}{d}t\right)
W_{d,u,k}(t)\\
&\hspace{4cm}\ll_A XY(\log N)^{-A},
\end{aligned}}
\tag{13}
\]

uniformly for every fixed adversarial target and the large-determinant condition

\[
C/d\gg\max\{Y,Q\}.
\]

Equivalently, one needs a **divisor-restricted reflected squarefree Möbius/Liouville theorem** whose exceptional-set control is weighted on the actual targets `C/d`, not on an ambient interval.

No theorem audited here supplies this interface.

---

## 7. Computational / provenance ledger

`outputs/G520/checker.py` passed all assertions. It verified:

- divisor-quotient family cardinality;
- 2,592 exact `(Bu,k)=d` pair layers against (2);
- the component-weight algebra leading to `(B,d)/d`;
- the `d=1` Euler density numerically on large finite dyadic boxes;
- the exact one-conductor worst case `q_0|C`;
- the lack of a cardinality-only transversality implication.

Primary archives stored under `outputs/G520/sources/`:

- Guo v3 tar SHA-256: `9dbf542383507343814acda2b4dccb19d81cf6ea77f58c54a5767e807f843eb3`;
- Tao--Teräväinen v2 tar SHA-256: `d626f155f9ba59f7db84ce44380270f8f4bba8437c5a355fe7cbb0e5906337f7`;
- Mangerel tar SHA-256: `0b04a2e4252b46c5332eecafede8a7b0e9111af2002c8b99241a351fd69fe667`.

## Classification

- exact divisor-layer count and weight ledger: **proved lemma**;
- `d=1` heavy-layer density: **proved Euler-density lemma**;
- TT exceptional-set transfer to selected `C/d`: **FAIL**;
- Guo exceptional cardinality / one-conductor transfer: **FAIL uniformly**;
- Guo moment transfer to exact reflected squarefree H4 component: **FAIL**;
- Mangerel component cancellation: **FAIL**;
- new unconditional beyond-joint-root H4 deletion: **NONE**;
- missing interface: (13), or an equivalent weighted divisor-target reflected theorem;
- Goldbach conjecture: **OPEN**.

**Goldbach remains OPEN.**
