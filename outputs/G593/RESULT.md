# G593 RESULT — hostile duplicate confirms repaired M1 factor-size/nonunit cleanup

Date: 2026-08-31
Durable child: `goldbach-g593-260831`

## Verdict

\[
\boxed{\textbf{PASS — Route254/G576 independently confirmed; no new whole-route closure}}
\]

G593 independently replayed the repaired M1 factor-size/nonunit-overlap cleanup before using G563 wording as a comparison. The Route254/G576 conclusions survive.

Two scope clarifications are worth keeping explicit:

1. the “4 vertices” diagnostic is the closed **high-R** M1 polytope with `kappa>=0`; the larger M1 closure without that occupancy condition has 6 vertices, but the two factor-size infima are unchanged;
2. the nonunit mean-square theorem is required and proved only on the hard small-`e` determinant-gcd fibres. Large `e` fibres are already deleted as whole physical components by Route244's `1/e` factor and should not be advertised as a separate uniform all-`e` mean-square theorem.

No external analytic theorem is used positively. The result is exact exponent/counting algebra on hostile-certified project geometry. M1 remains OPEN and Goldbach remains OPEN.

---

## 1. Full high-R M1 polytope and factor sizes

Write

\[
u=p t_1t_2,
\qquad
Q=N^{1/2},
\qquad
P=N^\tau,
\qquad
T_i=N^{\sigma_i},
\]
with

\[
\frac47<\beta<\frac7{12},
\]

\[
2-3\beta<\tau<4\beta-2,
\]

\[
0<\sigma_2\le\sigma_1<3\beta-\frac32,
\qquad
\tau+\sigma_1+\sigma_2=\beta.
\]

The high-R occupancy scale is

\[
K=\frac{PT_1}{Q}=N^\kappa,
\qquad
\kappa=\tau+\sigma_1-\frac12>0
\]
on a fixed-power hard cell.

Directly,

\[
\log_N(P/K^2)=1-\tau-2\sigma_1,
\]

\[
\log_N(T_1/K^2)=1-2\tau-\sigma_1.
\]

Put `m_+=4beta-2` and `a_*=3beta-3/2`. Then identically

\[
\boxed{
1-\tau-2\sigma_1
=\frac16
+10\left(\frac7{12}-\beta\right)
+(m_+-\tau)+2(a_*-\sigma_1),
}
\tag{593.1}
\]

\[
\boxed{
1-2\tau-\sigma_1
=\frac1{12}
+11\left(\frac7{12}-\beta\right)
+2(m_+-\tau)+(a_*-\sigma_1).
}
\tag{593.2}
\]

Thus the exact closure infima are

\[
\boxed{
\inf\log_N(P/K^2)=\frac16,
\qquad
\inf\log_N(T_1/K^2)=\frac1{12}.
}
\tag{593.3}
\]

They are simultaneously reached only at the hostile closure point

\[
\beta=\frac7{12},\quad
\tau=\frac13,\quad
\sigma_1=\frac14,\quad
\sigma_2=0,\quad
\kappa=\frac1{12}.
\]

Therefore every compact strict high-R cell has fixed margins

\[
\boxed{
P/K^2\ge N^{1/6+\eta_P},
\qquad
T_1/K^2\ge N^{1/12+\eta_T}.
}
\tag{593.4}
\]

This is a `proved_lemma` from the stated M1 polytope. It confirms the repaired G576 proof and does not rely on G563's special-face calculation.

A task-owned exact rational enumeration gives 4 vertices after `kappa>=0` is included. If the non-high-R `kappa<0` closure is also kept, there are 6 vertices; (593.3) is unchanged.

---

## 2. Determinant scale and semiprime factors

In the Route244 high-R determinant coordinate,

\[
ab-qr=N,
\]

\[
A:=Q/K,\qquad a\asymp A,\qquad b\asymp QK,\qquad q\asymp Q,\qquad |r|\asymp R\le Q.
\]

The physical coefficient remains

\[
\boxed{b=p t_1.}
\]

Since `K=PT_1/Q`, exactly

\[
\boxed{
A/P=T_1/K^2,
\qquad
A/T_1=P/K^2.
}
\tag{593.5}
\]

Thus either true prime factor is larger than the entire `K^2` short box by a fixed power and is also below `A` by a fixed power on compact strict cells. No compression of the two-prime coefficient is used in this cleanup.

---

## 3. Exact affine grid and row incidence

On the primitive face `(a,r)=1`, write

\[
q_j=q_0+aj,
\qquad
r_k=c+ak,
\qquad(c,a)=1,
\]
where `q_0c=-N (mod a)`. Then

\[
\boxed{
b_{j,k}=B_0+q_0k+cj+ajk
=B_j+q_jk
=C_k+r_kj.
}
\tag{593.6}
\]

The `j`-length is `K`; the `k`-length is

\[
K_R=RK/Q\le K.
\]

Let `ell` be one of the two physical primes `p,t_1`.

On the unit face `(q_j,b_{j,k})=1`, fixing a row `j` gives

\[
B_j+q_jk\equiv0\pmod\ell,
\]
with `ell\nmid q_j`. Since `ell>K^2N^d>K_R`, there is at most one physical `k`.

Hence the row one-incidence statement is a `proved_lemma`.

---

## 4. Column statement: exact target-forced exception

For a fixed column `k`,

\[
b_{j,k}=C_k+r_kj.
\]

If `ell\nmid r_k`, there is one residue class of `j mod ell` and therefore at most one physical `j` on the primitive `K`-box.

If instead

\[
ell\mid r_k,\qquad \ell\mid b_{j,k},
\]
then

\[
\boxed{\ell\mid N.}
\tag{593.7}
\]

and an entire column can carry `ell`.

G593 independently found the finite algebraic witness

\[
a=3,\ c=2,\ N=10,\ q_0=1,\ k=1,\ \ell=5,\ K=2.
\]

Then `r_k=5` and

\[
b_{j,1}=5+5j,\qquad q_j=1+3j,
\]
so two different `j` values have `5|b_{j,1}` even though `5>K^2` and `5\nmid q_j`.

Thus G563's unqualified one-`j` wording is refuted, exactly as repaired in G576.

The repair is sparse. On `(a,r)=1`, for a fixed target prime `ell`:

- `ell|a` forces `ell\nmid c`, hence no exceptional `r_k`;
- `ell\nmid a` makes `ell|r_k` one residue class of `k mod ell`, hence at most one physical `k`.

Therefore

\[
\boxed{\text{a multi-j column is target-forced and there is at most one exceptional }k\text{ per target prime.}}
\tag{593.8}
\]

This is a `proved_lemma`.

---

## 5. Nonunit `(q,b)>1` is target-forced

Suppose

\[
(q_j,b_{j,k})>1.
\]

Because `b=p t_1`, any common prime `ell` is one of the two physical prime factors. From `ab-qr=N`,

\[
\boxed{
ell\mid q_j,\ \ell\mid b_{j,k}\Longrightarrow \ell\mid N.}
\tag{593.9}
\]

This is pointwise for the fixed adversarial target. No target averaging is present.

On a compact fixed-power high-R cell every such `ell` is a fixed-positive-power prime, so `N` has only `O(1)` possible overlap primes.

The target-forced column exception (593.7) is separate: it may have `ell\nmid q_j` and therefore need not belong to the nonunit component.

---

## 6. Primitive nonunit mean square

The primitive outer family has size `asymp AR`, inner length `K`, and affine diagonal

\[
\boxed{D_1\asymp ARK.}
\tag{593.10}
\]

Fix one target prime `ell`.

If `ell\nmid a`, the q-progression has at most one overlap `j`, so

\[
\mathcal M_{1,\mathrm{nu}}^{(\ell\nmid a)}\ll AR N^{o(1)}.
\]

If `ell|a`, there are `O(A/ell+1)` such `a`. By (593.5), `A/ell` is a fixed positive power, so the `+1` is harmless. Paying the entire j-sum gives

\[
\mathcal M_{1,\mathrm{nu}}^{(\ell\mid a)}
\ll \frac{A}{\ell}RK^2N^{o(1)}.
\]

Using `ell>=K^2N^d`, this is `<<AR N^{-d+o(1)}`. Hence after the `O(1)` target primes,

\[
\boxed{
\mathcal M_{1,\mathrm{nu}}\ll AR N^{o(1)}.
}
\tag{593.11}
\]

Therefore

\[
\boxed{
\mathcal M_{1,\mathrm{nu}}/D_1\ll K^{-1}N^{o(1)}.
}
\tag{593.12}
\]

This is fixed-power negligible on a fixed-power high-R cell. On a subpower `K` collar it is still below diagonal by `1/K`, but G593 does not promote that to an `N^{-eta}` statement.

---

## 7. Gcd fibres and the reduced `a_0` step

Let

\[
e=(a,r),\qquad a=ea_0,\qquad r=er_0,\qquad N=eN_0,\qquad(a_0,r_0)=1.
\]

Then

\[
\boxed{a_0b-qr_0=N_0.}
\tag{593.13}
\]

The exact Route244/G560 rectangle is

\[
q=q_0+a_0j,\qquad r_0=c_0+a_0k,
\]

\[
\boxed{J_e\asymp Ke,\qquad K_{R,e}\asymp RK/Q,}
\tag{593.14}
\]

\[
\boxed{\#\mathrm{outer}\asymp AR/e^2.}
\tag{593.15}
\]

Therefore the correct layer diagonal and trivial second moment are

\[
\boxed{D_e\asymp ARK/e,}
\tag{593.16}
\]

\[
\boxed{T_e\asymp ARK^2.}
\tag{593.17}
\]

The q-progression step is `a_0`, not physical `a`. Thus the nonunit degeneracy split must be

\[
\boxed{\ell\mid a_0\quad\text{versus}\quad\ell\nmid a_0.}
\tag{593.18}
\]

This is essential: if `ell|e` but `ell\nmid a_0`, physical `ell|a` does not make the reduced q progression constant modulo `ell`.

---

## 8. Small hard gcd fibres

Choose fixed `d,g>0` on the compact cell so that

\[
\min(P,T_1)\ge K^2N^d,\qquad A/K\ge N^g.
\]

Choose

\[
0<\theta<\min(d/4,g/4).
\]

For `e<=N^theta`, one has `ell>Ke` for every physical overlap prime.

If `ell\nmid a_0`, there is at most one overlap j, so

\[
\mathcal M_{e,\mathrm{nu}}^{(\ell\nmid a_0)}
\ll \frac{AR}{e^2}N^{o(1)},
\]

and

\[
\boxed{
\frac{\mathcal M_{e,\mathrm{nu}}^{(\ell\nmid a_0)}}{D_e}
\ll\frac1{Ke}N^{o(1)}.
}
\tag{593.19}
\]

If `ell|a_0`, then the reduced `a_0` count is `O(A/(eell)+1)`. Restoring the `(c_0,k)` family and paying all `Ke` j-values gives the general `R<=Q` bound

\[
\boxed{
\mathcal M_{e,\mathrm{nu}}^{(\ell\mid a_0)}
\ll
\left(\frac{ARK^2}{\ell}+RK^2e\right)N^{o(1)}.
}
\tag{593.20}
\]

Relative to `D_e`, the two ratios are

\[
\boxed{eK/\ell}
\quad\text{and}\quad
\boxed{Ke^2/A=e^2/(A/K)}.
\tag{593.21}
\]

Hence

\[
eK/\ell\ll N^{\theta-d+o(1)},
\qquad
Ke^2/A\ll N^{2\theta-g+o(1)},
\]
which are fixed-power small.

Therefore the nonunit component is genuinely below the **correct layer diagonal** on every hard small-gcd fibre. This is a `proved_lemma` from the certified geometry.

---

## 9. Large gcd fibres

For

\[
e>N^\theta,
\]
Route244/G560 gives the entire physical e-layer an explicit `1/e` factor. Thus

\[
1/e\le N^{-\theta}
\]
and the whole layer is already fixed-power subcritical.

Accordingly G593 confirms the repaired Route254 logic but does **not** claim a separate all-e nonunit mean-square theorem. Large-e layers are removed before such a theorem is required.

---

## 10. Target-forced columns after descent

On a small hard e-layer,

\[
r_0=c_0+a_0k,\qquad(c_0,a_0)=1.
\]

If `ell\nmid r_0`, an ordinary column has at most one j because `ell>Ke`. If `ell|r_0` and `ell|b`, the reduced determinant forces target divisibility and globally `ell|N`.

Moreover:

- `ell|a_0` implies `ell\nmid c_0`, so no exceptional column;
- `ell\nmid a_0` makes `ell|r_0` one k-residue modulo ell, and `K_{R,e}<=K<ell` gives at most one physical k.

Thus the target-forced sparse-column repair survives every hard gcd fibre.

---

## 11. Guardrails

1. The physical Möbius/kappa signs are preserved; this component proof claims no sign cancellation after the positive square.
2. `b=p t_1` remains the genuine two-prime coefficient. No arbitrary-sequence compression is used.
3. Proper nonsquarefree q is absent on Möbius support.
4. The internal collision `p=t_1` is retained unless it also belongs to `(q,b)>1`.
5. The square diagonal remains part of the main affine mean square.
6. The target-forced `ell|r_k,b` column exception is separate from the nonunit `(q,b)>1` component.
7. Fixed adversarial `N` is never averaged.

---

## 12. Comparison with G563 and final classification

After the independent replay, G593 compared with G563. The two repairs in Route254/G576 are necessary and sufficient:

- G563's factor-size constants are right, but its special-face proof must be replaced by the full-polytope identities (593.1)-(593.2);
- G563's literal one-j column claim is false on `ell|r_k,N` columns;
- gcd descent must split by reduced `a_0`, not physical `a`;
- fixed-power nonunit deletion is a fixed-power hard-K/small-e statement; large e is deleted whole by `1/e`.

No further flaw in the repaired Route254/G576 cleanup was found.

| Claim | G593 classification |
|---|---|
| full high-R polytope infimum `P/K^2`: `1/6` | **proved_lemma / PASS** |
| full high-R polytope infimum `T1/K^2`: `1/12` | **proved_lemma / PASS** |
| unit row one-k incidence | **proved_lemma / PASS** |
| unqualified unit column one-j incidence | **refuted**; target-forced exception required |
| repaired target-forced column sparsity | **proved_lemma / PASS** |
| common prime of q and semiprime b divides N | **proved_lemma / exact** |
| primitive nonunit mean square | **proved_lemma / PASS** |
| small-e nonunit square below `D_e=ARK/e` | **proved_lemma / PASS** |
| reduced `a_0` degeneracy split | **proved_lemma / required repair** |
| large-e whole-layer deletion | **imported hostile-certified Route244/G560 consequence** |
| uniform all-e nonunit `N^{-eta}` mean-square theorem | **not claimed / unnecessary** |
| full high-R affine `ARK^(2-delta)` estimate | **open** |
| M1 | **open** |
| Goldbach | **open** |

## Parent-facing statement

> On every compact fixed-power strict-M1 high-R cell, both true prime factors of the physical semiprime coefficient exceed `K^2` by fixed powers, with exact closure margins `P/K^2 >= N^(1/6+o(1))` and `T1/K^2 >= N^(1/12+o(1))`. Unit rows and ordinary columns are one-incidence fibres. The only multi-j columns are explicitly target-forced `ell|r_k,N` columns and are sparse. The genuine nonunit component `(q,b)>1` is itself target-forced and lies below the correct affine diagonal on every hard small determinant-gcd fibre after descent by the reduced step `a_0`; large gcd fibres are already deleted whole by `1/e`. The remaining genuine unit centered affine mean square is not estimated here.

**M1 remains OPEN. Goldbach remains OPEN.**
