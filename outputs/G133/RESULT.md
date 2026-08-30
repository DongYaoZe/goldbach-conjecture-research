# G133 RESULT — hostile audit of generalized physical alpha-invariance

Date: 2026-08-29  
Durable child: `goldbach-g133-260829`  
Logical session: `s_81dfd0d3b7be1ab2cff0713b`

**Status: SURVIVES, with a uniformity qualification.** For every fixed pair

\[
0<\eta_1<\eta_2<\frac12,
\qquad \alpha_i=N^{\eta_i},
\]

the complete squarefree **physical** high-divisor scalar satisfies

\[
\boxed{
P(N^{\eta_2})-P(N^{\eta_1})
=O_{A,\eta_1,\eta_2}\!\left(\frac{N}{(\log N)^A}\right)
}
\tag{G133-0}
\]

for every fixed `A>0`, using only the annulus-specific low-`k` support estimate and the G44-repaired **whole physical** Route011 block theorem. The proof does **not** use the tautological low-side identity `P(alpha2)-P(alpha1)=-(S1(alpha2)-S1(alpha1))`.

If Route072's notation `O_A` is read with the exponents fixed once and for all in the ambient setup, it is harmless. If it is read as uniform over the entire open triangle `0<eta1<eta2<1/2`, that stronger uniformity is not supported by the cited coefficient estimates or by the low-`k` power saving. The strongest clean uniform statement certified by the audited inputs is: for every fixed `delta>0`, uniformly for

\[
\boxed{
\delta\le\eta_1<\eta_2\le\frac12-\delta,
}
\tag{G133-Urange}
\]

one has

\[
\boxed{
P(N^{\eta_2})-P(N^{\eta_1})
=O_{A,\delta}\!\left(\frac{N}{(\log N)^A}\right).
}
\tag{G133-U}
\]

No lower bound on `eta2-eta1` is needed. Goldbach remains open.

---

## 1. Exact physical annulus, sign, gcd conventions and endpoints

Write

\[
m=N-n.
\]

After the standard squarefree replacement used in Huang--Li / Route006, define the complete unrestricted physical high-divisor scalar

\[
P(\alpha)
:=
\sum_{n<N}\Lambda(n)\mu^2(m)
\sum_{\substack{d\mid m\\d>\alpha}}
\mu(d)\log(1/d).
\tag{1.1}
\]

Since `log(1/d)=-log d` and `m=dk`, this is exactly

\[
P(\alpha)
=-\sum_{d>\alpha}\mu(d)\log d
\sum_{\substack{k\ge1\\dk<N}}
\mu^2(dk)\Lambda(N-dk).
\tag{1.2}
\]

Let `alpha1<alpha2`. Increasing the cutoff removes precisely those high divisors with

\[
\alpha_1<d\le\alpha_2.
\]

Therefore

\[
\boxed{
\begin{aligned}
T_{12}
&:=P(\alpha_2)-P(\alpha_1)\\
&=
\sum_{\alpha_1<d\le\alpha_2}
\mu(d)\log d
\sum_{k<N/d}
\mu^2(dk)\Lambda(N-dk).
\end{aligned}}
\tag{1.3}
\]

The sign in (1.3) is **plus**. This is easy to reverse accidentally: the individual high-divisor coefficient in (1.2) is `-mu(d)log d`, and it disappears when the cutoff is raised, so the cutoff difference contributes `+mu(d)log d`.

The endpoint convention is also exact:

- `d=alpha1`, if integral, is already low at the first cutoff and is excluded;
- `d=alpha2`, if integral, is high at `alpha1` and low at `alpha2`, hence is included;
- the complementary condition is the strict inequality
  \[
  k<N/d,
  \]
  equivalently `dk<N`, so that `n=N-dk>0`.

There is no floor correction hiding in (1.3).

### Primitive versus complete physical scalar

Route006 often removes `(k,N)>1` before centering. If

\[
P^*(\alpha)
=-\sum_{d>\alpha}\mu(d)\log d
\sum_{\substack{k<N/d\\(k,N)=1}}
\mu^2(dk)\Lambda(N-dk),
\]

then the exact primitive cutoff difference is the same annulus with `(k,N)=1`. Writing `R_nc(alpha)=P(alpha)-P^*(alpha)`, one has exactly

\[
P(\alpha_2)-P(\alpha_1)
=
\bigl(P^*(\alpha_2)-P^*(\alpha_1)\bigr)
+igl(R_{nc}(\alpha_2)-R_{nc}(\alpha_1)\bigr).
\tag{1.4}
\]

G119/G120 show that the nonprimitive physical packet is globally arbitrary-logarithmically negligible. Indeed, if `k|m=N-n`, `(k,N)>1`, and `Lambda(n) != 0`, then `n` must be a prime power `p^j` with `p|N`; the resulting total is `N^{o(1)} polylog(N)`. G44 also removes the nonprimitive part blockwise before applying BV. Thus the unrestricted form (1.3) is the clean exact physical identity, while the primitive convention changes it only by audited negligible bookkeeping.

The proper-prime-power error from replacing the reflected `Lambda(m)` by `mu^2(m)Lambda(m)` is a common cutoff-independent term of size `O(N^{1/2}log^3 N)` in the underlying Goldbach decomposition; it does not alter the annulus algebra.

---

## 2. Low-`k` annulus: the fixed-power range is exactly enough

Fix the high-block threshold

\[
K_0=\sqrt N(\log N)^R,
\tag{2.1}
\]

where `R` will later be chosen with enough logarithmic slack for the repaired Route011 theorem.

Restrict (1.3) to `k<K0`. Since `d<=alpha2`, every incidence satisfies

\[
m=dk<\alpha_2K_0
=N^{1/2+\eta_2}(\log N)^R.
\tag{2.2}
\]

More importantly, one can count the original `(d,k)` incidences directly. Using

\[
|\mu(d)|\le1,
\qquad
\mu^2(dk)\le1,
\qquad
\log d\le\log N,
\qquad
\Lambda(N-dk)\le\log N,
\]

we obtain

\[
\begin{aligned}
|T_{12}^{k<K_0}|
&\le
\sum_{\alpha_1<d\le\alpha_2}
\log d
\sum_{\substack{k<K_0\\dk<N}}
\Lambda(N-dk)\\
&\ll
\alpha_2K_0(\log N)^2\\
&\ll
N^{1/2+\eta_2}(\log N)^{R+2}.
\end{aligned}
\tag{2.3}
\]

This restores the multiplicities honestly. There is **no missing divisor-function factor**: every divisor representation contributing to the physical scalar is already one distinct `(d,k)` incidence in the double sum. If one instead groups by `m=dk`, the apparent `tau(m)` multiplicity is merely the same collection of incidences viewed in a different order. Adding a harmless `N^{o(1)}` divisor bound would not change the conclusion, but it is unnecessary.

For fixed `eta2<1/2`, put

\[
c=\frac12-\eta_2>0.
\]

Then

\[
N^{1/2+\eta_2}(\log N)^{R+2}
=N^{1-c}(\log N)^{R+2}
=O_{A,\eta_2}\!\left(\frac N{(\log N)^A}\right)
\tag{2.4}
\]

for every fixed `A`. Thus

\[
\boxed{
T_{12}^{k<K_0}=O_{A,\eta_2}(N/\log^A N).
}
\tag{2.5}
\]

This is stronger and simpler than the general Route062 boundary support estimate `d<=alpha^2`: the cutoff annulus itself has `d<=alpha2`, so only `alpha2 K0`, not `alpha2^2 K0`, occurs.

The endpoint `eta2=1/2` is exactly where this support proof stops giving a power saving: (2.3) becomes `N(log N)^{R+2}`. This does not prove that physical invariance is false at that endpoint; it shows that the Route072 proof is correctly restricted to strict `eta2<1/2`.

---

## 3. What the repaired Route011 theorem actually controls

This was the most important source-level point in G133. A centered-block estimate alone would not be enough for Route072's physical argument. The repaired source does provide the stronger statement needed here.

For one dyadic complementary-modulus interval

\[
I_H=[H,2H)\cap[2,K),
\qquad K=(N-1)/\alpha,
\]

Route011 decomposes the whole original block into a mean block and a physical block. On squarefree support its physical block is

\[
P_H(\alpha)
=-\sum_{\alpha<d<N/H}\mu(d)\log d
\sum_{\substack{k\in I_H\\dk<N}}
\mu^2(dk)\Lambda(N-dk)
+\text{nonprimitive error}.
\tag{3.1}
\]

G44 hostilely audited this calculation and found a real defect in the first draft: after removing `(q,N)>1`, the AP main term had incorrectly dropped `(d,N)=1` and `(c,N)=1`. The repaired squarefree expansion is

\[
b=gc,
\qquad g=(b,d),
\qquad k=gc^2\ell,
\qquad q=dgc^2=[d,b^2],
\tag{3.2}
\]

and the exact prime interval is

\[
\max(0,N-2dH)<n\le N-dH,
\qquad n\equiv N\pmod q,
\tag{3.3}
\]

whose endpoints are independent of `g,c`.

After the coprimality repair, the AP main term contains

\[
V_N(R)
=\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)h(d)\log d}{d}
=-\mathfrak S(N)+O(e^{-c\sqrt{\log R}}),
\tag{3.4}
\]

not a quantity tending to zero. The physical interval saves the argument because the same `-mathfrak S(N)` constant occurs at both endpoints and cancels.

Crucially, G44 proves **separately** that

\[
\boxed{
P_H(\alpha)=O_A(N/\log^A N)
}
\tag{3.5}
\]

and that the whole block mean is small. It is not merely a proof that `P_H-M_H` is small.

G97 and G98 independently extend this repaired physical-block argument to every fixed

\[
0<\eta<\frac12,
\qquad \alpha=N^\eta.
\tag{3.6}
\]

For a prescribed saving exponent, choose `R` so that after the polylogarithmic `g,c` truncations

\[
q\le \frac NH(\log N)^{O_A(1)}
\le\frac{\sqrt N}{(\log N)^{B_{BV}}},
\tag{3.7}
\]

and then maximal Bombieri--Vinogradov controls the AP discrepancies. The lower coefficient endpoint is a fixed power `alpha=N^eta`, so Huang--Li's zero-free-region coefficient lemmas apply because `log N << log alpha` with a constant depending on `eta`.

### Partial top blocks are explicitly covered

The dangerous top range is when

\[
\alpha<D:=N/H<2\alpha.
\]

G44's corrected physical main is then exactly

\[
N\{V_N(D)-V_N(\alpha)\}
-H\{U_N(D)-U_N(\alpha)\},
\tag{3.8}
\]

rather than the `D>=2alpha` three-endpoint formula. The two `V_N` singular-series constants cancel in (3.8), and both coefficient cutoffs remain fixed powers for fixed `eta>0`. G44 checks the integer endpoint as well: at `d=D` the physical weight is zero, and at `d=D/2` the two piecewise formulas agree.

Thus a block that is only partially populated near `K=(N-1)/alpha` is a legal Route011 block. This is exactly the fact required to handle two different top cutoffs without leaving an uncontrolled transition slab.

---

## 4. High-`k` annulus: common blocks lose only logarithms

Partition the integer range `k>=K0` into one common dyadic family

\[
I_j=[H_j,2H_j),
\qquad H_j=2^jK_0,
\tag{4.1}
\]

and in each physical sum clip only at its natural top endpoint

\[
K_i=(N-1)/\alpha_i.
\]

For every common block, the exact annular contribution is

\[
\boxed{
T_{12,H}=P_H(\alpha_2)-P_H(\alpha_1).
}
\tag{4.2}
\]

No factor restriction has been inserted: each `P_H(alpha_i)` is the **whole physical Route011 block** for that cutoff.

Ask Route011 for the stronger per-block saving `A+3`. For fixed `eta1,eta2`, choose one `R` large enough for both cutoff applications. Then every nonempty block with `H>=K0` satisfies

\[
P_H(\alpha_i)
=O_{A,\eta_i}\!\left(\frac N{(\log N)^{A+3}}
ight).
\tag{4.3}
\]

There are at most

\[
O(\log K_1)=O(\log N)
\]

common blocks. Therefore

\[
\begin{aligned}
|T_{12}^{k\ge K_0}|
&\le
\sum_H |P_H(\alpha_2)|+\sum_H|P_H(\alpha_1)|\\
&=O_{A,\eta_1,\eta_2}\!\left(\frac N{(\log N)^{A+2}}
ight)\\
&=O_{A,\eta_1,\eta_2}\!\left(\frac N{(\log N)^A}
ight).
\end{aligned}
\tag{4.4}
\]

So summing common dyadic blocks costs only one logarithm. The extra two powers above are merely slack.

### No macroscopic top-range mismatch

Because `alpha2>alpha1`,

\[
K_2<K_1.
\]

For blocks lying wholly above `K2`, the `alpha2` physical block is empty. Equation (4.2) becomes simply

\[
T_{12,H}=-P_H(\alpha_1),
\]

which is still a legal **whole** Route011 physical block and hence satisfies (4.3). A block straddling `K2` is a partial top block for `alpha2`; Section 3 shows that this case was explicitly audited. The analogous final partial block at `K1` is also covered.

Therefore the interval `K2<=k<K1` does **not** leave a macroscopic unestimated piece. It is paid for by ordinary whole-block Route011 estimates, not by pretending the two top ranges coincide.

Combining (2.5) and (4.4) proves (G133-0).

---

## 5. Why this proof is genuinely independent of the low-side tautology

For squarefree composite `m`, completing all divisors gives the elementary identity

\[
W_{low,\alpha}(m)+W_{high,\alpha}(m)=0.
\]

Consequently one could obtain the cutoff difference by saying that the change of the high side is minus the change of the low side. Globally this is the forbidden shortcut

\[
P(\alpha_2)-P(\alpha_1)
=-(S_1(\alpha_2)-S_1(\alpha_1))
\]

up to the already tracked conventions.

G133 did not use this identity analytically. The proof instead estimates the physical annulus (1.3) directly by two mechanisms:

1. `k<K0`: its **support cardinality** is power-small because `d<=alpha2<N^{1/2}`;
2. `k>=K0`: each cutoff's **whole physical block** is independently BV-small after the G44 repair.

Thus Route072's physical invariance is not merely a disguised subtraction of two `S1` asymptotics.

---

## 6. What this theorem does not imply

The conclusion is global and unfiltered. It must not be promoted to a sectorwise estimate.

G118 proves that factor-restricted physical packets can have order `N` even when all their base moduli lie comfortably inside classical BV. G108 proves that Route011 is legal only for the complete unfiltered block; restricting by least prime, boundary type, semiprime status, or `Omega` layer changes the AP main and destroys the certified cancellation. G130 exhibits exactly this phenomenon in the `1/4^- -> 1/3` annulus: individual negative crossing cells survive although the sum of the entire physical annulus is arbitrary-logarithmically small.

Therefore (G133-0) certifies a large **cross-sector cancellation**, not smallness of each arithmetic sector. This is consistent with Route069's current conclusion that a future proof needs a signed coarse grouping preserving the whole mean and pre-Cauchy Möbius signs.

The centered cutoff difference also contains the off-divisor mean shell pointwise, as G119/G120/G130 emphasize. Physical annulus invariance does not make that exact centered difference a pointwise divisor identity. The whole fixed-power mean is separately invariant to arbitrary logarithmic accuracy, which is why the global centered scalar is also invariant.

---

## 7. Uniformity in the exponent parameters

The statement for each fixed interior pair is robust, but two margins enter the proof.

### Upper margin from `eta2<1/2`

The low-`k` estimate is

\[
N^{1/2+\eta_2}(\log N)^{O_A(1)}.
\]

To convert this to arbitrary logarithmic saving uniformly, one needs a fixed positive gap

\[
\frac12-\eta_2\ge\delta.
\]

### Lower margin from the coefficient lemmas

The repaired Route011 physical main uses Huang--Li / Goldston--Yildirim coefficient estimates at cutoffs at least `alpha=N^eta`. Their primary-source hypothesis is

\[
\log N\ll\log R.
\]

For `R>=N^eta`, the implied comparison constant is `1/eta`. Hence the prior fixed-power audits correctly state their estimates with constants depending on `eta`; uniformity as `eta->0^+` was never proved.

Combining the two margins gives the compact-uniform version (G133-U). More generally, for any fixed compact interval

\[
0<\eta_-\le\eta\le\eta_+<\frac12,
\]

the entire proof is uniform in all pairs `eta_-<=eta1<eta2<=eta_+`.

There is **no need** to assume `eta2-eta1>=delta`: the low-`k` bound only uses the upper annulus endpoint, and the high-`k` argument bounds the two whole physical blocks separately.

At `eta=0`, the fixed-power coefficient infrastructure itself degenerates (`alpha=1`, and G97 notes `S1(1)=0`). At `eta2=1/2`, the annulus support argument loses its power saving. These are method boundaries, not counterexamples to the physical scalar statement beyond the certified range.

---

## 8. Independent finite exact check

`outputs/G133/annulus_exact_check.py` represents every physical term exactly in a formal basis of products `log r * log p`, so no floating-point tolerance is involved. It checks:

1. `P(alpha2)-P(alpha1)` equals the annulus `(alpha1,alpha2]` with the **plus** sign;
2. the same identity after imposing `(k,N)=1`;
3. unrestricted physical difference = primitive annulus + change of the nonprimitive packet;
4. common dyadic block identity
   \[
   P_H(\alpha_2)-P_H(\alpha_1)=T_{12,H};
   \]
5. low block plus all common dyadic blocks reconstruct the complete annulus.

The corrected run reports

`PASS 2256 exact annulus / primitive-restoration / common-dyadic cases`.

The first run failed because Python's `Counter` subtraction silently discards negative coefficients; that was a checker-representation bug, not a mathematical failure. It was corrected by explicit signed subtraction and the successful run is preserved in `annulus_exact_check.txt`.

---

## 9. Classification

| Claim | G133 verdict |
|---|---|
| Exact unrestricted physical cutoff difference is the divisor annulus `(alpha1,alpha2]` | **proved exact** |
| Annulus sign in `P(alpha2)-P(alpha1)` is `+mu(d)log d` | **proved exact** |
| Lower endpoint `alpha1` excluded, upper endpoint `alpha2` included | **proved exact** |
| Primitive cutoff difference needs `(k,N)=1` | **proved exact** |
| Primitive/unrestricted difference can be ignored pointwise | **false**; only globally negligible after restoring `R_nc` |
| Low-`k` annulus for fixed `eta2<1/2` is arbitrary-log negligible | **proved by direct incidence count** |
| A hidden `tau(m)` factor destroys the low-`k` saving | **refuted**; incidences are already counted explicitly |
| Repaired Route011 controls only the centered block | **refuted** |
| Repaired Route011 controls the whole physical block separately | **verified from G44 + Route011** |
| Fixed-power extension works for every fixed `0<eta<1/2` | **verified from G97/G98 and source hypotheses** |
| `alpha<D<2alpha` partial top blocks are covered | **verified; exact corrected formula (3.8)** |
| Common dyadic summation costs more than polylogarithms | **refuted**; only `O(log N)` blocks |
| Range `K2<=k<K1` leaves a macroscopic mismatch | **refuted**; it consists of legal whole `alpha1` blocks |
| Physical invariance proof needs `S1(alpha2)-S1(alpha1)` | **no** |
| Route072 pairwise fixed-exponent physical invariance | **survives** |
| `O_A` uniform over the entire open eta triangle | **not certified**; write exponent dependence explicitly |
| Uniformity on compact eta subintervals | **proved from audited inputs** |
| Sectorwise/factor-restricted physical invariance | **not implied and generally incompatible with G118/G108 warnings** |
| Goldbach conjecture | **open** |

---

## Bottom line

Route072's central claim survives this independent hostile audit. The proof is structurally sound for every fixed pair below the square-root exponent: the exact annulus is power-small below `sqrt(N)polylog(N)`, while above that threshold it is the difference of two **separately** BV-small whole physical Route011 blocks. Partial top blocks and the unequal top cutoffs do not leave a residue; G44's repaired endpoint formulas handle them explicitly. The only correction worth making to Route072 is to expose the exponent dependence in the big-O notation, or to state compact-uniformity explicitly.

This result is a theorem about the complete signed physical packet. It does not authorize absolute values or factor/Omega restrictions inside that packet, and therefore it does not remove the parity obstruction or prove Goldbach.
