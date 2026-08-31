# G573 RESULT — blind hostile duplicate of G568 H4 primitive-collapse lemma

Date: 2026-08-31
Durable child: `goldbach-g573-260831`

## Verdict

**PASS.** G573 independently reproduces G568's primitive-collapse lemma and exact remaining theorem target. No mathematical repair is required. Goldbach remains OPEN.

Strict blindness was respected: G568 was not read until `PROVISIONAL.md` had been frozen read-only and hashed. The blind provisional SHA-256 is

`269ae21024e5b584b559d04181bf676c07c1755b07d7ae28f9a66e02ce3f6569`.

The independent reduction is sharper in two harmless bookkeeping details:

1. if `g=(Bu,C)` is squarefree, every surviving nonprimitive divisor is exactly `r=g/p` for one prime `p|g`;
2. for general `g`, the number of nonprimitive divisors with `mu(r)!=0` and `g/r` a prime power is at most `2 omega(g)`.

These do not change G568's conclusion.

---

## 1. Exact primitive-collapse lemma

Start from G552's completed d=1 divisor correction. Put

\[
q=Bu,\qquad m=C-qn>0,\qquad g=(q,C)=(q,m).
\]

The divisor correction is

\[
\sum_{r\mid g}\mu(r)\Lambda(m/r),
\tag{573.1}
\]

with the separate exact endpoint atom

\[
\mathbf 1_{m\mid q}\mu(m)\log m.
\tag{573.2}
\]

Write

\[
q=gA,\qquad C=gC_0,\qquad (A,C_0)=1,\qquad G=g/r.
\]

Then

\[
\frac mr=G(C_0-An).
\tag{573.3}
\]

Assume `r<g`, `mu(r)!=0`, and

\[
\Lambda\bigl(G(C_0-An)\bigr)\ne0.
\]

Then

\[
G(C_0-An)=p^j
\]

for some prime `p` and `j>=1`. Since `G>1` divides the prime power `p^j`, necessarily

\[
\boxed{G=g/r=p^a}
\tag{573.4}
\]

for some `a>=1`. Moreover

\[
\boxed{C_0-An=p^b}
\tag{573.5}
\]

for some `b>=0`, with the same prime `p`.

Thus every nonprimitive `r<g` term is supported on one fixed prime-power orbit. If `g/r` is not a prime power, that divisor face is identically zero on the von Mangoldt support.

**Classification:** proved exact lemma.

---

## 2. Squarefree and nonsquarefree g

Because `mu(r)!=0`, `r` is squarefree. Write

\[
g=\prod_p p^{e_p}.
\]

If `g/r=q^a` is a prime power, then every prime `p!=q` dividing `g` must occur to exponent one in `g` and must divide `r`; for `q`, `r` may omit `q`, or may include it when `e_q>=2`.

Hence there are at most

\[
\boxed{2\omega(g)}
\tag{573.6}
\]

possible nonprimitive `r` with `mu(r)!=0` and `g/r` a prime power.

If `g` is squarefree, this sharpens to

\[
\boxed{r=g/p\quad(p\mid g),\qquad g/r=p.}
\tag{573.7}
\]

If `g` is not squarefree, then

\[
\mu(g)=0,
\]

so the primitive `r=g` face is absent entirely. All surviving correction terms are then among the sparse prime-power faces above.

**Classification:** proved exact bookkeeping lemma.

---

## 3. Nonprimitive mass is subpower

Fix `u` and one admissible nonprimitive `r`, and write `g/r=p^a`. By (573.5), nonzero terms require

\[
C_0-An=p^b,\qquad b\ge0.
\]

There is at most one `n` for each exponent `b`, and

\[
b\ll \frac{\log C_0}{\log p}.
\]

Each nonzero von Mangoldt weight equals `log p`, so the total absolute `Lambda` mass for this fixed `(u,r)` is

\[
\ll \log N.
\]

Using (573.6), the total nonprimitive correction for fixed `u` is

\[
\boxed{\ll \omega(g)\log N=N^{o(1)}}.
\tag{573.8}
\]

Summing `u~X` gives

\[
X N^{o(1)}.
\tag{573.9}
\]

In the heavy H4 ancestry, `X=N^{o(1)}` while `Y` is macroscopic, so (573.9) is fixed-power negligible relative to the physical `XY` scale.

**Classification:** proved component bound from exact support counting.

---

## 4. Unique macroscopic primitive face

The only divisor with residual gcd `G=1` is

\[
\boxed{r=g=(Bu,C).}
\tag{573.10}
\]

It survives exactly when `g` is squarefree. On a fixed gcd layer `(Bu,C)=g`, set

\[
a_u=Bu/g,\qquad c=C/g.
\]

Then

\[
(a_u,c)=1
\tag{573.11}
\]

and the primitive completed face is

\[
\boxed{
\mu(g)
\sum_{u\asymp X\atop(Bu,C)=g}\mu(u)
\sum_{n\asymp Y}\mu(n)
\Lambda(c-a_un)W_{u,n}.
}
\tag{573.12}
\]

For one frozen `u`, the inner sum is the fixed reflected Möbius-prime correlation

\[
\boxed{
\sum_n\mu(n)\Lambda(c-a n)W(n),\qquad (a,c)=1.
}
\tag{573.13}
\]

Equivalently, after `p=c-an`,

\[
\boxed{
\sum_{p\equiv c\pmod a}
(\log p)\,
\mu\!\left(\frac{c-p}{a}\right)\widetilde W(p).
}
\tag{573.14}
\]

This is the unique completed divisor face that can carry a macroscopic prime population. For the full outer `u`-family, the clean theorem formulation partitions by the fixed divisor layer `g|C`; then `c=C/g` is genuinely fixed on each layer.

**Classification:** proved exact reduction.

---

## 5. Higher prime powers are negligible

Inside the primitive `Lambda` weight, split off prime powers `p^k`, `k>=2`. Elementarily,

\[
\sum_{k\ge2}\sum_{p^k\le c}\log p
\ll c^{1/2}(\log c)^2.
\tag{573.15}
\]

For each such prime power there is at most one `n` solving `c-a n=p^k`. Hence the higher-prime-power contribution for each `u` is bounded by (573.15).

In the H4 heavy ancestry,

\[
c=C/g=Y N^{o(1)},
\]

so after restoring `u~X`, the total higher-prime-power mass is

\[
\boxed{X Y^{1/2}N^{o(1)}},
\tag{573.16}
\]

which is fixed-power negligible relative to `XY` on every macroscopic-`Y` cell.

Thus the remaining macroscopic theorem may be viewed as prime-supported without losing the exact completed bookkeeping.

**Classification:** proved elementary error estimate.

---

## 6. Endpoint atom

The exact projector contains the endpoint term (573.2). On the assigned macroscopic heavy bulk,

\[
m=kE\asymp C,
\]

while

\[
q=Bu\le BX=N^{o(1)}
\]

and `C` is macroscopic. Therefore `m>q` for all sufficiently large `N`, so

\[
\mathbf1_{m\mid q}=0
\]

throughout this bulk.

This is not a global deletion: the endpoint atom must remain in any boundary state where the size separation `m>q` is unavailable.

**Classification:** proved bulk support statement.

---

## 7. Good arithmetic propagates from C to C/g

Let `q0` be Guo/KMT's possible global Landau--Page primitive real conductor and `Omega` the major-denominator cap. Assume the good arithmetic branch

\[
\rho_C:=\frac{q_0}{(q_0,C)}>\Omega.
\tag{573.17}
\]

Since `g|C`,

\[
(q_0,C/g)\mid(q_0,C).
\]

Therefore

\[
\frac{q_0}{(q_0,C/g)}
\]

is a multiple of `rho_C`, and hence

\[
\boxed{
\frac{q_0}{(q_0,C/g)}>\Omega.
}
\tag{573.18}
\]

Thus every surviving primitive target `c=C/g` remains outside Guo's one-conductor exceptional set.

This removes the exceptional real-character main in the relevant Guo/KMT arithmetic sense. It does **not** prove cancellation in (573.13).

**Classification:** proved from the primary Guo/KMT exceptional-conductor structure and the exact divisor monotonicity.

---

## 8. Exact remaining theorem

After the primitive collapse, a sufficient completed good-branch theorem is:

> For every fixed `A>0`, uniformly over the legal H4 tensors and every fixed adversarial target `C`, after partitioning by squarefree gcd layers
> \[
> g=(Bu,C),\qquad a_u=Bu/g,\qquad c=C/g,\qquad(a_u,c)=1,
> \]
> prove
> \[
> \boxed{
> \sum_{u\asymp X\atop(Bu,C)=g}
> \mu(u)\mu(g)
> \sum_{n\asymp Y}
> \mu(n)\Lambda(c-a_un)W_{u,n}
> \ll_A XY(\log N)^{-A}.
> }
> \tag{573.19}
> \]
> No target average may be introduced.

The nonprimitive corrections and higher prime powers can then be restored at fixed-power-negligible cost by the proved lemmas above.

For the **original physical dyadic `(K,Q)` H4 cell**, (573.19) is still not sufficient by itself. G552's ratio-Mellin localization obstruction remains: one also needs uniform control of the corresponding ratio-twisted projectors to return from the completed zero-twist object to one physical factor cell.

**Classification:** exact open theorem target; not currently proved.

---

## 9. Primary-source theorem audit

### Guo v3

Primary source: Jizhou Guo, *Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*, arXiv:2608.23500v3.

The primary exceptional-modulus section proves that all relevant KMT calls are governed by one possible Landau--Page conductor and that the exceptional shift set has the exact arithmetic form

\[
\{h:q_0/(q_0,h)\le\Omega\}.
\]

This supports (573.18). Guo's correlation theorems are not pointwise fixed-target estimates for `mu(n)Lambda(c-an)`.

### Klurman--Mangerel--Teräväinen

Primary source: *Multiplicative functions in short arithmetic progressions*, arXiv:1909.12280 / Proc. LMS 127 (2023).

KMT's deviation/variance theorems retain the most-correlated character main and average over interval starts and/or residue classes. Their Möbius specialization explicitly excludes multiples of one possible exceptional modulus because a Siegel-zero character may bias Möbius in progressions.

This validates the exceptional-main bookkeeping. It does not give the fixed reflected Möbius-prime estimate (573.13).

### No silent closure theorem

No external theorem is used positively to estimate (573.13). Removing the exceptional KMT character is only arithmetic cleanup. The fixed reflected Möbius-prime correlation remains genuinely open at the required arbitrary-log level.

**Classification:** literature interface audited; no hidden positive theorem assumption.

---

## 10. Blind comparison with G568

Before reading G568, G573 froze the independent provisional analysis. After that freeze, `outputs/G568/RESULT.md` was read and compared.

G568 and the independent G573 derivation agree on all substantive points:

- `r<g` nonzero implies `g/r` is a prime power;
- nonprimitive terms are sparse and negligible;
- `r=g` is the unique primitive/macroscopic divisor face;
- it survives only for squarefree `g`;
- higher prime powers are negligible;
- the endpoint atom is absent on the macroscopic bulk;
- the good-arithmetic condition propagates from `C` to `C/g`;
- the remaining analytic object is a fixed reflected Möbius-prime correlation;
- Guo/KMT do not supply that cancellation theorem;
- the separate ratio-twist localization gate remains for the physical dyadic cell.

The two G573 sharpenings (573.6)--(573.7) improve bookkeeping only.

\[
\boxed{\text{G568 primitive-collapse component: PASS.}}
\]

---

## 11. Exact checker

`outputs/G573/check_primitive_collapse.py` independently verifies on finite ranges:

- the nonprimitive prime-power implication;
- the same-prime residual power condition;
- the exact squarefree `r=g/p` classification;
- the general `<=2 omega(g)` admissible-r count;
- the completed projector identity including the endpoint atom.

Final output:

```text
nonprimitive classified cases: 6041
eligible-r structure through g<500: PASS
completed projector endpoint identity: PASS
ALL G573 INDEPENDENT ALGEBRA CHECKS PASS
```

Finite computation is diagnostic only; the claims above are proved algebraically.

---

## Final classification

| Claim | G573 verdict |
|---|---|
| strict blind duplicate before G568 | **PASS / frozen and hashed** |
| `r<g`, `Lambda!=0` forces `g/r` prime power | **proved** |
| residual `C0-An` is same-prime power | **proved** |
| squarefree-g nonprimitive faces are exactly `r=g/p` | **proved sharpening** |
| general admissible nonprimitive r count `<=2 omega(g)` | **proved sharpening** |
| total nonprimitive mass is negligible | **proved on heavy macroscopic H4 scale** |
| nonsquarefree g has a primitive face | **NO; `mu(g)=0`** |
| squarefree `r=g` is the unique macroscopic primitive face | **proved** |
| higher prime powers are negligible | **proved** |
| endpoint atom survives on heavy bulk | **NO; absent by size** |
| good arithmetic propagates to `C/g` | **proved** |
| Guo/KMT good branch proves reflected Möbius-prime cancellation | **NO** |
| completed theorem (573.19) currently known | **OPEN** |
| physical dyadic H4 cell closed | **NO; ratio-twist gate remains** |
| G568 requires repair | **NO** |
| G568 hostile duplicate verdict | **PASS** |
| Goldbach conjecture | **OPEN** |

## Bottom line

G568 survives blind hostile duplication. The completed good-arithmetic H4 divisor correction really does collapse, up to fixed-power-negligible terms, to the squarefree primitive face

\[
\boxed{
\sum_n\mu(n)\Lambda(c-an),
\qquad(a,c)=1,\quad a=N^{o(1)},\quad c\text{ fixed adversarial on each gcd layer}.
}
\]

The exceptional-character issue is gone on the good branch, but the fixed reflected Möbius-prime cancellation theorem is still missing, and the physical component additionally retains G552's ratio-Mellin localization gate.

**Goldbach remains OPEN.**
