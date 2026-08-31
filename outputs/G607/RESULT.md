# G607 RESULT — hostile duplicate certifies G599 high-shared-conductor deletion, with scope/terminology repairs and a sharper low-gcd core

Date: 2026-08-31  
Durable child: `goldbach-g607-260831`  
Logical session: `s_115eda20d0a6602e7efb268a`

## Executive verdict

\[
\boxed{\textbf{PASS WITH CLARIFICATIONS / Route267 may be promoted.}}
\]

G607 independently replayed the G599 conductor-state partition, affine gcd graph, diagonal, gcd-layer counting and all near-full collar restorations. The advertised high-shared-conductor gain is legal on the intended compact fixed-power strict-M1 setting:

\[
\boxed{
\left|\mathcal M_{\mathrm{share}\ge D}\right|
\ll
ARK^2D^{-1}N^{o(1)}+ARKN^{o(1)}.
}
\tag{607.1}
\]

For

\[
D=K^\gamma,\qquad 0<\gamma<1,
\]

and on every compact strict M1 cell where

\[
K=N^{\kappa+o(1)},\qquad \kappa\ge\kappa_0>0,
\]

this is exactly

\[
\boxed{
\left|\mathcal M_{\mathrm{share}\ge K^\gamma}\right|
\ll
ARK^{2-\gamma+o(1)}.
}
\tag{607.2}
\]

Thus G599 really does delete the high-overlap conductor-pair graph by a fixed `K^{-gamma}` factor. No hidden polynomial loss from conductor states, `S`, `e`, `R`, the `k` family, or the physical centered semiprime coefficient reappears.

Two wording/scope clarifications are required.

1. The selected high-gcd object is not an independently positive mean square. It is a **signed bilinear component of the expansion of the physical positive mean square**. The exact conductor pair partition is inserted before the final absolute bound, and G599 proves that this component has small absolute contribution. This is fully legal, but “mean-square component” should be read in that sense.
2. If `K` is allowed to become subpower in `N`, one must not silently rewrite every `N^{o(1)}` as `K^{o(1)}`. The universally safe statement is (607.1), or
   \[
   ARK^{2-\gamma}N^{o(1)}.
   \]
   The cleaner exponent notation (607.2) is certified on the fixed-power strict-M1 cells for which Route267 is intended.

G607 also sharpens the surviving low-gcd family. If

\[
q_i=d_iS_i,\qquad S_i=K^{o(1)},\qquad (d_1,d_2)<K^\gamma,
\]

then not only

\[
[d_1,d_2]\gg Q^2K^{-\gamma-o(1)},
\]

but also

\[
\boxed{
(q_1,q_2)<K^{\gamma+o(1)},
\qquad
[q_1,q_2]\gg Q^2K^{-\gamma-o(1)}.
}
\tag{607.3}
\]

Moreover the low-conductor-gcd component has **no `j_1=j_2` diagonal at all** for large `N`: two near-full conductor states inside one physical modulus necessarily share a conductor gcd of size `QK^{-o(1)}`.

Hence the genuinely live M1 successor is now a purely off-diagonal

\[
\boxed{
\text{low conductor-gcd + low physical-gcd + high-lcm cross-modulus centered semiprime covariance.}
}
\tag{607.4}
\]

The large lcm is only a structural scale. Because the two primitive characters are evaluated at different affine forms and are each exactly constant in the physical `k` direction, `[d_1,d_2]` must **not** be promoted to the primitive conductor of a single auxiliary product character. Naive CRT repackaging creates no `k`-oscillation.

The low-gcd covariance remains open. M1 remains open. Binary Goldbach remains open.

---

## 1. Certified starting packet

The hostile-certified Route248/254 determinant-top survivor has

\[
Q=N^{1/2},\qquad A=Q/K,
\]

and, on the only fixed-power-critical top collar,

\[
R=QK^{-o(1)},
\qquad
S=q/d=K^{o(1)},
\qquad
e=(a,r)=K^{o(1)}.
\tag{607.5}
\]

On a fixed `e` layer the exact affine row is

\[
q_j=q_0+a_0j,
\qquad
J_e\asymp Ke,
\tag{607.6}
\]

with

\[
\boxed{(a_0,q_j)=1.}
\tag{607.7}
\]

The complete outer `(a_0,c_0,k)` state count is

\[
\boxed{
\#\mathrm{outer}_e
\ll \frac{AR}{e^2}N^{o(1)}.
}
\tag{607.8}
\]

The `k` family is already included in (607.8); it must not be restored again after the graph estimate.

On the determinant top face the true primitive conductor `d|q` has exact nonnegative weight

\[
w_q(d)=\frac{d\phi^*(d)}{\phi(q)^2}.
\tag{607.9}
\]

The physical modulus is squarefree on the nonzero Möbius support.

---

## 2. Independent conductor partition audit

For squarefree `d`,

\[
\phi^*(d)=\prod_{p\mid d}(p-2),
\]

with `phi*(1)=1`. Therefore

\[
\begin{aligned}
\sum_{d\mid q}d\phi^*(d)
&=\prod_{p\mid q}\left(1+p(p-2)\right)\\
&=\prod_{p\mid q}(p-1)^2\\
&=\phi(q)^2.
\end{aligned}
\]

Thus

\[
\boxed{
w_q(d)\ge0,
\qquad
\sum_{d\mid q}w_q(d)=1.
}
\tag{607.10}
\]

This is an exact convex spectral partition of the physical top-face scalar mass. It is not literally a disjoint assignment of a physical tuple to one conductor, but it creates no multiplicity because the weights sum to one.

To make the `K^{o(1)}` collar precise, fix any function

\[
\varepsilon_N\to0
\]

and define

\[
\Omega_{\rm near}(q)
:=
\sum_{\substack{d\mid q\\q/d\le K^{\varepsilon_N}}}w_q(d).
\tag{607.11}
\]

Then

\[
0\le\Omega_{\rm near}(q)\le1.
\]

For a threshold `D`, define

\[
\Theta_{\ge D}(q_1,q_2)
:=
\sum_{\substack{d_i\mid q_i\\q_i/d_i\le K^{\varepsilon_N}\\(d_1,d_2)\ge D}}
w_{q_1}(d_1)w_{q_2}(d_2),
\tag{607.12}
\]

and `Theta_<D` by the complementary condition. Exactly

\[
\boxed{
\Theta_{\ge D}+\Theta_{<D}
=
\Omega_{\rm near}(q_1)\Omega_{\rm near}(q_2).
}
\tag{607.13}
\]

No conductor-family restoration is missing from this identity.

---

## 3. Shared conductor factor forces shared physical modulus factor

If

\[
\Theta_{\ge D}(q_1,q_2)>0,
\]

then for at least one conductor pair

\[
d_i\mid q_i,
\qquad
(d_1,d_2)\ge D.
\]

Therefore

\[
\boxed{
(q_1,q_2)\ge D.
}
\tag{607.14}
\]

Equivalently,

\[
\boxed{
\Theta_{\ge D}(q_1,q_2)
\le 1_{(q_1,q_2)\ge D}.
}
\tag{607.15}
\]

This is the exact bridge from the hidden spectral conductor states back to a sparse graph on physical affine moduli. It is the decisive reason the conductor partition does not introduce a divisor-family loss.

---

## 4. Exact affine gcd identity

Let

\[
j_2=j_1+\Delta.
\]

Then

\[
q_{j_2}-q_{j_1}=a_0\Delta.
\]

Using `(a_0,q_{j_1})=1`,

\[
\boxed{
(q_{j_1},q_{j_2})
=(q_{j_1},a_0\Delta)
=(q_{j_1},\Delta).
}
\tag{607.16}
\]

The identity is exact; no average or asymptotic is involved.

In particular every off-diagonal shared physical divisor divides the short internal difference `Delta`.

---

## 5. Sparse high-gcd graph

Fix `j_1` and write `q=q_{j_1}`. If

\[
(q,q_{j_2})\ge D,
\]

then, by (607.16),

\[
g:=(q,j_2-j_1)\ge D.
\]

For each divisor `g|q`, the number of nonzero differences of size `O(J_e)` divisible by `g` is `O(J_e/g)`. Hence

\[
\begin{aligned}
\deg_D(j_1)
&\ll
\sum_{\substack{g\mid q\\g\ge D}}
\frac{J_e}{g}\\
&\ll
\frac{J_e}{D}\tau(q).
\end{aligned}
\]

Since `q~N^(1/2)`,

\[
\tau(q)=N^{o(1)}.
\]

Thus

\[
\boxed{
\deg_D(j)\ll J_eD^{-1}N^{o(1)}.
}
\tag{607.17}
\]

By (607.15), the same degree bound controls every pair with `(d_1,d_2)>=D`.

---

## 6. The exact physical pair component

The hostile-certified near-full centered mean square has schematic form

\[
\mathcal M_{\rm near}
=
\sum_{\rm outer}
\sum_{j_1,j_2}
\mu(q_{j_1})\mu(q_{j_2})
C_{j_1}\overline{C_{j_2}}
\Omega_{\rm near}(q_{j_1})
\Omega_{\rm near}(q_{j_2}),
\tag{607.18}
\]

where the true centered two-prime coefficient plus localizers obey

\[
|C_j|\le N^{o(1)}.
\tag{607.19}
\]

Insert (607.13). Then

\[
\boxed{
\mathcal M_{\rm near}
=
\mathcal M_{\ge D}+
\mathcal M_{<D}.
}
\tag{607.20}
\]

This is the exact legality point requested by G607.

### Terminology guardrail

`M_near` is a positive mean square. The pair-restricted objects `M_>=D` and `M_<D` need not be positive: the condition on `(d_1,d_2)` is pair-dependent and need not arise from an amplitude-level projector.

Therefore the precise positive G599 theorem is

\[
\boxed{
|\mathcal M_{\ge D}|\text{ is small.}
}
\]

It is a legal physical contribution bound in the expansion of the mean square, not a claim that `M_>=D` itself is a positive quadratic form.

The physical Möbius factors `mu(q_1)mu(q_2)` remain in (607.18) until this component is selected. The final graph estimate then takes absolute values and claims no cancellation from those signs. No erased sign is reused.

---

## 7. Fixed-e off-diagonal and diagonal

For fixed `e`, combine (607.8), `J_e~Ke`, and (607.17):

\[
\begin{aligned}
|\mathcal M_{\ge D,e}^{\rm off}|
&\ll
\frac{AR}{e^2}
\cdot J_e
\cdot\frac{J_e}{D}N^{o(1)}\\
&\ll
\frac{AR}{e^2}
(Ke)^2D^{-1}N^{o(1)}\\
&=
\boxed{
ARK^2D^{-1}N^{o(1)}.
}
\end{aligned}
\tag{607.21}
\]

Every `e` cancels. This is exactly the feature G607 was asked to audit.

For the diagonal `j_1=j_2`, simply use `Theta_>=D<=1`:

\[
\begin{aligned}
|\mathcal M_{\ge D,e}^{\rm diag}|
&\ll
\frac{AR}{e^2}J_eN^{o(1)}\\
&=
\boxed{
\frac{ARK}{e}N^{o(1)}.
}
\end{aligned}
\tag{607.22}
\]

No hidden conductor-pair count appears on the diagonal either.

---

## 8. Restore the complete e-collar

The maintained hard gcd collar has

\[
e\mid N,
\qquad e=K^{o(1)}.
\]

Make it explicit as `e<=K^{epsilon_N}`.

For the off-diagonal, the fixed-e bound (607.21) is independent of e. The number of possible e values is bounded by

\[
\tau(N)=N^{o(1)}.
\]

Therefore

\[
\sum_e|\mathcal M_{\ge D,e}^{\rm off}|
\ll
ARK^2D^{-1}N^{o(1)}.
\tag{607.23}
\]

For the diagonal,

\[
\sum_{e|N}\frac1e
=\sigma_{-1}(N)=N^{o(1)},
\]

so

\[
\sum_e|\mathcal M_{\ge D,e}^{\rm diag}|
\ll
ARKN^{o(1)}.
\tag{607.24}
\]

Thus the whole hard `e=K^{o(1)}` family is restored source-legally. Fixed-power large-e layers were already deterministically deleted by Route248 and do not need to be added back here.

---

## 9. Restore the S-collar

The near-full conductor state is

\[
S=q/d=K^{o(1)}.
\]

The high-gcd proof does **not** sum conductor states by cardinality. They were already summed inside the normalized pair weight (607.12). Hence

\[
0\le\Theta_{\ge D}\le1
\]

pays the entire near-full S-family at once.

There is therefore no hidden `#S`, `tau(q)` or dyadic conductor-family factor after the graph count. The only divisor factor in (607.21) is the physical graph `tau(q)` from possible common divisors of the short affine difference.

This is a full PASS for the S-restoration requested by G607.

---

## 10. Restore the R-collar

The estimate is dyadically cellwise and proportional to R. On the maintained collar

\[
QK^{-\varepsilon_N}\le R\le Q,
\]

the dyadic R-values form a geometric progression. Hence

\[
\sum_RR\ll Q.
\]

Thus unioning the whole high-R collar does not cost a polynomial family factor. Cellwise (607.1) remains exact; on the full union replace `R` by the top scale `Q` up to harmless fixed/subpower bookkeeping.

---

## 11. Exact meaning of the K-power gain

Combining Sections 7--10 gives

\[
\boxed{
|\mathcal M_{\ge D}|
\ll
ARK^2D^{-1}N^{o(1)}+ARKN^{o(1)}.
}
\tag{607.25}
\]

Take

\[
D=K^\gamma,
\qquad0<\gamma<1.
\]

Then universally

\[
|\mathcal M_{\ge K^\gamma}|
\ll
ARK^{2-\gamma}N^{o(1)}+ARKN^{o(1)}.
\tag{607.26}
\]

On a compact strict M1 cell, `K=N^{kappa+o(1)}` with fixed `kappa>0`, so

\[
N^{o(1)}=K^{o(1)}.
\]

The diagonal is smaller for `gamma<1`, yielding

\[
\boxed{
|\mathcal M_{\ge K^\gamma}|
\ll
ARK^{2-\gamma+o(1)}.
}
\tag{607.27}
\]

This is a genuine fixed K-power gain and, on the fixed-power strict cell, a fixed N-power component deletion.

### Subpower-K scope

If one later moves K itself into a subpower collar, the conversion `N^o=K^o` is not automatic. G607 therefore certifies (607.27) only on the intended fixed-power M1 geometry. The safe general form is (607.26).

G599 itself already included essentially this scope guardrail; G607 recommends retaining it in the promoted parent route.

---

## 12. Sharper low-gcd complement

Now suppose

\[
(d_1,d_2)<D=K^\gamma,
\qquad
q_i=d_iS_i,
\qquad
S_i\le K^{\varepsilon_N}.
\tag{607.28}
\]

### 12.1 Near-maximal conductor lcm

Since `q_i~Q`,

\[
d_i\asymp Q/S_i.
\]

Thus

\[
\begin{aligned}
[d_1,d_2]
&=\frac{d_1d_2}{(d_1,d_2)}\\
&\gg
\frac{Q^2}{D S_1S_2}.
\end{aligned}
\]

Hence

\[
\boxed{
[d_1,d_2]
\gg Q^2K^{-\gamma-2\varepsilon_N}
=Q^2K^{-\gamma-o(1)}.
}
\tag{607.29}
\]

G599's lcm statement passes.

### 12.2 New strengthening: physical gcd is also small

Let

\[
h=(d_1,d_2),
\qquad
g=(q_1,q_2).
\]

Because the physical q_i are squarefree, every prime `p|g` has one of two forms:

- `p|d_1` and `p|d_2`, hence `p|h`; or
- on at least one side p is not in d_i, so p lies in the inducing cofactor S_i.

Therefore exactly

\[
\boxed{g\mid hS_1S_2.}
\tag{607.30}
\]

Consequently

\[
\boxed{
(q_1,q_2)
<DS_1S_2
\le K^{\gamma+2\varepsilon_N}
=K^{\gamma+o(1)}.
}
\tag{607.31}
\]

The low-conductor-gcd family is automatically a low-physical-gcd family.

Via (607.16),

\[
\boxed{
(q_{j_1},j_2-j_1)
\le K^{\gamma+o(1)}.
}
\tag{607.32}
\]

This gives an exact additional restriction on the surviving affine graph.

### 12.3 Physical lcm is also near maximal

From (607.31),

\[
[q_1,q_2]
=\frac{q_1q_2}{(q_1,q_2)}
\gg
\boxed{Q^2K^{-\gamma-o(1)}}.
\tag{607.33}
\]

So both the conductor pair and the physical modulus pair have almost-maximal lcm.

### 12.4 The low-gcd j-diagonal is empty

Suppose `j_1=j_2`, so `q_1=q_2=q`. For two near-full conductor states `d_i=q/S_i`, squarefreeness gives

\[
(d_1,d_2)
=\frac q{\operatorname{lcm}(S_1,S_2)}
\ge\frac q{S_1S_2}
\gg QK^{-2\varepsilon_N}.
\tag{607.34}
\]

Across strict M1,

\[
K\le N^{1/12+o(1)},
\qquad Q=N^{1/2},
\]

so for every fixed `gamma<1`,

\[
QK^{-2\varepsilon_N}\gg K^\gamma.
\]

Therefore

\[
\boxed{
(d_1,d_2)<K^\gamma
\Longrightarrow
j_1\ne j_2
}
\tag{607.35}
\]

for sufficiently large N.

The surviving low-gcd object is a **pure cross-modulus off-diagonal covariance**, with no ordinary square diagonal left inside it.

---

## 13. CRT guardrail

Equations (607.29) and (607.33) are rigorous lcm lower bounds. What they do not provide is a canonical one-variable primitive character.

The pair in the physical covariance is

\[
\psi_1(b_{j_1,k})
\overline{\psi_2(b_{j_2,k})},
\]

with two different affine arguments. Even if one stores the two residue systems in a product/CRT coordinate, `[d_1,d_2]` is not automatically the primitive conductor of a single auxiliary product character acting on a common variable.

This was already stated carefully by G599; G607 confirms the guardrail is essential.

Moreover G585 proves exactly

\[
b_{j,k}=B_j+q_jk,
\qquad d_j\mid q_j,
\]

so

\[
\psi_j(b_{j,k})=\psi_j(B_j)
\]

for every physical k. The inducing mask modulo `S_j` is also constant.

Thus

\[
\boxed{
\psi_1(b_{j_1,k})
\overline{\psi_2(b_{j_2,k})}
\text{ is constant in }k.
}
\tag{607.36}
\]

Naive CRT completion does not create K-length character oscillation.

The comparison

\[
[d_1,d_2]^{1/2}\gg QK^{-\gamma/2-o(1)}\gg K N^{c_\gamma-o(1)}
\]

is a useful scale calibration for naive individual completion, but it should not be promoted as an impossibility theorem for every spectral/cross-modulus method.

---

## 14. Exact successor theorem after hostile certification

Route267 may now be promoted from a one-child candidate to a hostile-certified component reduction.

For any fixed `0<gamma<1`, the high-shared-conductor contribution is deleted by (607.27). The remaining pair-state covariance may be restricted to

\[
\boxed{
\begin{gathered}
(d_{j_1},d_{j_2})<K^\gamma,\\
(q_{j_1},q_{j_2})<K^{\gamma+o(1)},\\
[d_{j_1},d_{j_2}]\gg Q^2K^{-\gamma-o(1)},\\
[q_{j_1},q_{j_2}]\gg Q^2K^{-\gamma-o(1)},\\
j_1\ne j_2.
\end{gathered}
}
\tag{607.37}
\]

The fixed adversarial determinant relation remains

\[
q_{j_1}b_{j_2,k}-q_{j_2}b_{j_1,k}
=(N/e)(j_1-j_2),
\tag{607.38}
\]

and the true centered two-prime coefficient, physical Möbius signs, near-full conductor weights, and inherited localizers must remain attached.

A sufficient new analytic theorem is still any fixed `delta>0` bound of scale

\[
\boxed{
|\mathcal M_{<K^\gamma}|
\ll ARK^{2-\delta}N^{o(1)},
}
\tag{607.39}
\]

uniformly on the above pair-restricted family.

Because (607.35) removes the j-diagonal from this object, (607.39) is genuinely an off-diagonal cross-modulus covariance theorem.

No such estimate is proved here.

---

## 15. Restoration ledger

The requested hidden-family audit is therefore:

- **conductor states:** exact normalized pair weights; no multiplicity loss;
- **S collar:** already inside `Theta`; no restoration factor;
- **e collar:** fixed-e off-diagonal independent of e; sum costs at most `tau(N)=N^o`; diagonal costs `sigma_-1(N)`;
- **R collar:** bound proportional to R; dyadic near-top sum is geometric;
- **k family:** already included in `AR/e^2` outer count;
- **j family:** both copies explicitly paid as `J_e^2/D`;
- **centered semiprime coefficient:** only pointwise divisor/log bound `N^o`, no cancellation assumed;
- **physical Möbius sign:** retained through pair selection, then discarded only for the high-gcd absolute estimate;
- **fixed target N:** never averaged;
- **large e / proper lower R / fixed-power S:** already deleted by hostile-certified Route248 before this theorem;
- **nonunit semiprime overlap:** already removed by Route254/G576 and is not silently reintroduced.

No polynomial family loss is missing.

---

## 16. Finite diagnostics

G607 ran an independent ephemeral checker, writing no task file. It verified:

```text
PASS conductor partition / pair split / shared-factor implication
PASS affine gcd identity / divisor-graph diagnostic
PASS low-gcd CRT square-root gap
```

The infinite statements certified above follow from exact algebra and divisor counting, not from finite computation.

---

## 17. Claim classification

| Claim | G607 verdict |
|---|---|
| top-face conductor partition `w_q(d)` | **PASS / independently rederived** |
| pair partition by `(d1,d2)>=D` | **PASS / exact** |
| shared conductor factor => shared physical modulus factor | **PASS / exact** |
| affine gcd identity | **PASS / exact** |
| graph degree `J_e D^-1 N^o` | **PASS** |
| fixed-e off-diagonal `ARK^2/D` | **PASS** |
| diagonal `ARK/e` | **PASS** |
| restoration over `e=K^o` | **PASS** |
| restoration over `S=K^o` | **PASS; no count needed** |
| restoration over `R=QK^-o` | **PASS** |
| `ARK^(2-gamma+o(1))` on compact fixed-power strict M1 | **PASS** |
| same notation on arbitrary subpower K | **REPAIR SCOPE: retain `N^o(1)`** |
| selected high-gcd object independently positive | **NO** |
| selected high-gcd absolute contribution is small | **PASS** |
| conductor lcm lower bound in low-gcd family | **PASS** |
| low-gcd physical gcd bound | **NEW PROVED STRENGTHENING** |
| low-gcd physical lcm bound | **NEW PROVED STRENGTHENING** |
| low-gcd j-diagonal survives | **NO; EMPTY** |
| `[d1,d2]` is a single auxiliary primitive conductor | **NOT JUSTIFIED / NOT NEEDED** |
| primitive characters generate k-oscillation after CRT | **REFUTED EXACTLY by k-constancy** |
| full low-gcd centered covariance | **OPEN** |
| M1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 18. Parent-facing promotion statement

A source-safe promoted Route267 statement is:

> **Hostile-certified M1 high-shared-conductor graph deletion.**  
> On every compact fixed-power strict-M1 determinant-top collar
> \[
> R=QK^{-o(1)},\qquad q/d=K^{o(1)},\qquad e=K^{o(1)},
> \]
> expand the exact positive top-face conductor weights on each pair of physical affine moduli. For every `D>=1`, the pair states with `(d_1,d_2)>=D` satisfy
> \[
> \left|\mathcal M_{\ge D}\right|
> \ll ARK^2D^{-1}N^{o(1)}+ARKN^{o(1)}.
> \]
> Hence for fixed `0<gamma<1`, `D=K^gamma` gives
> \[
> \left|\mathcal M_{\ge K^\gamma}\right|
> \ll ARK^{2-\gamma+o(1)}.
> \]
> The component is a signed pair-restricted term in the expanded physical mean square, not a separate positive quadratic form. The complementary pair family is purely off-diagonal and satisfies
> \[
> (d_1,d_2)<K^\gamma,
> \quad(q_1,q_2)<K^{\gamma+o(1)},
> \quad[d_1,d_2],[q_1,q_2]\gg Q^2K^{-\gamma-o(1)}.
> \]
> It remains a genuinely cross-modulus centered semiprime covariance problem; naive CRT does not manufacture k-oscillation.

This certifies the strategic G599 conclusion and sharpens the exact shape of the remaining M1 core.

\[
\boxed{\textbf{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 19. Provenance and protocol

Positive mathematics in G607 uses only exact internally rederived conductor-partition algebra, hostile-certified project geometry, and elementary gcd/divisor counting. No new external literature theorem is invoked positively.

No Lean/lake command was run. No push was performed. All task-owned writes are confined to `outputs/G607`.
