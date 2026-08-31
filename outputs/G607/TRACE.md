# G607 TRACE — hostile source/restoration audit of G599 M1 conductor-gcd deletion

Date: 2026-08-31  
Durable child: `goldbach-g607-260831`  
Logical session: `s_115eda20d0a6602e7efb268a`

## 0. Task and scope

G607 audits the G599 claim that, on the hostile-certified near-full M1 determinant-top survivor, conductor-state pairs with shared primitive-conductor factor at least `D=K^gamma` form a sparse affine graph and contribute only

\[
ARK^2D^{-1}N^{o(1)}+ARKN^{o(1)}.
\]

The required checks are:

1. exact top-face conductor partition and pair partition;
2. implication `shared conductor factor => shared physical modulus factor`;
3. exact affine gcd identity;
4. divisor-graph degree count;
5. diagonal treatment;
6. fixed-`e` outer-state count and restoration over the true `e=K^{o(1)}` collar;
7. restoration over the near-full inducing cofactor `S=K^{o(1)}` and high quotient `R=QK^{-o(1)}`;
8. whether `ARK^{2-gamma+o(1)}` is a legal physical contribution bound, rather than an artifact of hidden spectral-state multiplicity;
9. exact structure of the low-gcd complement.

Hard constraints retained: fixed adversarial even `N`; no target averaging; no reuse of physical Möbius signs after a positive absolute bound; no Lean/lake; no push; writes only under `outputs/G607`.

## 1. Durable setup

Started a fresh Local Shell logical session in Goal mode:

` s_115eda20d0a6602e7efb268a `

and bound the exact durable child:

```text
goldbach-g607-260831 session=s_115eda20d0a6602e7efb268a
```

The task packet is `tasks/G607.md`.

## 2. Project sources read

The audit directly read the following frozen sources.

```text
00_RESEARCH_PROTOCOL.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3

tasks/G607.md
4d27136ef6035b1f3f00116b5d71390a556819e0970cb8d0cb349d8feef3fc1d

outputs/G599/RESULT.md
c82bcdd43ccffdfe3d6b2f8a0611e375beda7614e66a5afd582cf4c0f849f061

outputs/G599/TRACE.md
3068359aac39f5e1e0ac5ed1459b81a8b888a14c7cd776006e86e912806d5e3e

synthesis/PARENT_ROUTE_248_hostile_certified_M1_joint_conductor_determinant_top_face.md
fd55e48003aaf71cf09e69db3b1a6bf1e1fca1cf076762647fa4a9b7274d6989

synthesis/PARENT_ROUTE_254_hostile_certified_M1_factor_size_nonunit_overlap.md
44161d08db262093e39bdc27fbdd59910abf0903a92fa84e224977eb3447e6c4

outputs/G585/RESULT.md
d5665d91b1d41a0e74a533b1b2ad445d16563226f4e64f02f97fc08c02256e09

outputs/G576/RESULT.md
ab2546013a3b4fa0a6a23f3a67309aa2ad9bf42e67f0877b5590ed47f5cb4764

outputs/G563/RESULT.md
584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36

outputs/G560/RESULT.md
0328c4ce3030c1b6d6717d94553ca39a7745d7c96142e6fef66da15bb93194e9

outputs/G570/RESULT.md
e42a358536874adc9b2a914c094aaa730666c665b0aef7231d2d3f2ba3e18e10

outputs/G564/RESULT.md
8d28c64a94d0cac1706fcc5f007234a261d00749b9e266ed588964cafdccedab

synthesis/PARENT_ROUTE_267_candidate_M1_high_shared_conductor_graph_deletion.md
cbbce67b15bf80c032eb0ecf49fc499cc24546cfeebf42119b40feee90841be6

synthesis/PARENT_ROUTE_270_wave24_partial_maintained_frontier.md
0a7f29451a61ee79fdc2c7a8250d70f4cecfc86a172781ec7fcfde138e5db188

synthesis/PARENT_ROUTE_274_wave24_full_maintained_frontier.md
e3af2b4e85b44af08e161d70c5473b6041d1981b812741eb5aba79f58a01f4a5
```

No external theorem is needed positively for the G599 graph deletion. The conductor partition is rechecked algebraically below; the rest uses hostile-certified project geometry and elementary gcd/divisor counting. Therefore G607 does not import a new literature theorem whose primary source would need separate promotion.

## 3. Precise maintained collar

The notation

\[
R=QK^{-o(1)},\qquad S=K^{o(1)},\qquad e=K^{o(1)}
\]

must be made finite-N precise before restoration is audited.

Fix a compact strict M1 cell. Then

\[
K=N^{\kappa+o(1)}
\]

for some fixed `kappa>0`; on a compact family one may take `kappa>=kappa_0>0`.

Choose any collar function

\[
\varepsilon_N\to0.
\]

A convenient concrete maintained collar is

\[
QK^{-\varepsilon_N}\le R\le Q,
\qquad
S=q/d\le K^{\varepsilon_N},
\qquad
1\le e\le K^{\varepsilon_N},\quad e\mid N.
\]

All `o(1)` statements below can be read relative to such a collar. This removes any ambiguity about unioning infinitely many asymptotic descriptions.

## 4. Independent recheck of the top-face conductor partition

On the physical Möbius support `q` is squarefree. On the determinant top face the hostile-certified scalar conductor weights are

\[
w_q(d)=\frac{d\phi^*(d)}{\phi(q)^2},\qquad d\mid q.
\]

For squarefree `d`,

\[
\phi^*(d)=\prod_{p\mid d}(p-2),
\]

with `phi*(1)=1`. Hence, multiplicatively,

\[
\sum_{d\mid q}d\phi^*(d)
=
\prod_{p\mid q}\left(1+p(p-2)\right)
=
\prod_{p\mid q}(p-1)^2
=
\phi(q)^2.
\]

Thus exactly

\[
\boxed{w_q(d)\ge0,\qquad \sum_{d\mid q}w_q(d)=1.}
\]

This is a convex spectral partition of the determinant-top scalar mass. It is **not** literally a disjoint assignment of each physical tuple to one conductor state. That distinction matters only terminologically: the weights are positive and normalized, so pair-state expansion is exact and creates no multiplicity factor.

Define the maintained near-full weight

\[
\Omega_{\rm near}(q)
:=
\sum_{\substack{d\mid q\\q/d\le K^{\varepsilon_N}}}w_q(d),
\qquad 0\le\Omega_{\rm near}(q)\le1.
\]

For a threshold `D>=1`, define

\[
\Theta_{\ge D}(q_1,q_2)
:=
\sum_{\substack{d_i\mid q_i\\q_i/d_i\le K^{\varepsilon_N}\\(d_1,d_2)\ge D}}
 w_{q_1}(d_1)w_{q_2}(d_2),
\]

and similarly `Theta_<D`. Then the pair partition is exact:

\[
\boxed{
\Theta_{\ge D}(q_1,q_2)+\Theta_{<D}(q_1,q_2)
=
\Omega_{\rm near}(q_1)\Omega_{\rm near}(q_2).
}
\]

Also

\[
0\le\Theta_{\ge D},\Theta_{<D}\le1.
\]

An independent finite diagnostic checked the squarefree conductor partition, pair split, and the implication below on several composite squarefree moduli; all tests passed. The proof is the exact algebra above, not the computation.

## 5. Shared conductor factor implies shared physical modulus factor

This step is completely exact.

If

\[
\Theta_{\ge D}(q_1,q_2)>0,
\]

then some pair `d_i|q_i` satisfies

\[
(d_1,d_2)\ge D.
\]

Every common divisor of `d_1,d_2` also divides both physical moduli. Hence

\[
\boxed{
\Theta_{\ge D}(q_1,q_2)>0
\Longrightarrow
(q_1,q_2)\ge D.
}
\]

No conductor multiplicity is restored: after the implication is used one simply bounds

\[
\Theta_{\ge D}(q_1,q_2)
\le 1_{(q_1,q_2)\ge D}.
\]

This is the key legality point in the physical graph reduction.

## 6. Affine gcd identity

On a fixed determinant-gcd `e` layer the hostile-certified affine row is

\[
q_j=q_0+a_0j,
\qquad J_e\asymp Ke,
\]

with the exact unit relation

\[
(a_0,q_j)=1.
\]

For `j_2=j_1+Delta`,

\[
q_{j_2}-q_{j_1}=a_0\Delta.
\]

Therefore

\[
\begin{aligned}
(q_{j_1},q_{j_2})
&=(q_{j_1},a_0\Delta)\\
&=(q_{j_1},\Delta),
\end{aligned}
\]

so

\[
\boxed{
(q_{j_1},q_{j_2})=(q_{j_1},j_2-j_1).
}
\]

This was independently finite-checked on several affine rows; the proof is immediate from coprimality.

## 7. Divisor graph count

Fix `j_1` and write `q=q_{j_1}`. If an off-diagonal `j_2` satisfies

\[
(q,q_{j_2})\ge D,
\]

then, by the affine identity,

\[
(q,\Delta)\ge D,
\qquad \Delta=j_2-j_1\ne0.
\]

Put `g=(q,Delta)`. Then

\[
g\mid q,\qquad g\mid\Delta,\qquad g\ge D.
\]

Hence

\[
\begin{aligned}
\#\{j_2\ne j_1:(q,q_{j_2})\ge D\}
&\le
\sum_{\substack{g\mid q\\g\ge D}}
O(J_e/g)\\
&\ll
J_eD^{-1}\tau(q).
\end{aligned}
\]

Since `q~Q=N^(1/2)`,

\[
\tau(q)=N^{o(1)}.
\]

Thus

\[
\boxed{
\deg_D(j)\ll J_eD^{-1}N^{o(1)}.
}
\]

The bound remains valid if the graph is defined by the stronger hidden-state condition `(d_1,d_2)>=D` because that condition implies the physical gcd condition.

## 8. Exact pair-component legality

The near-full centered mean square is schematically

\[
\mathcal M_{\rm near}
=
\sum_{\rm outer}
\sum_{j_1,j_2}
\mu(q_{j_1})\mu(q_{j_2})
C_{j_1}\overline{C_{j_2}}
\Omega_{\rm near}(q_{j_1})\Omega_{\rm near}(q_{j_2}),
\]

where `C_j` contains the true centered semiprime coefficient and localizer and satisfies pointwise

\[
|C_j|\le N^{o(1)}.
\]

Insert the exact pair partition

\[
\Omega_1\Omega_2=\Theta_{\ge D}+\Theta_{<D}.
\]

This gives an exact algebraic decomposition

\[
\mathcal M_{\rm near}
=
\mathcal M_{\ge D}+\mathcal M_{<D}.
\]

Important terminology repair:

- `M_near` is a positive mean square;
- `M_>=D` and `M_<D` are generally **signed/complex bilinear components of its expansion**, not independently positive mean squares.

That does not invalidate deletion. For the high-gcd component one proves an absolute bound

\[
|\mathcal M_{\ge D}|\le \text{small}.
\]

The physical `mu(q_1)mu(q_2)` signs are retained through the conductor-state selection and then deliberately discarded by the final absolute count. No sign is reused afterward. The low-gcd component keeps the signs and becomes the successor covariance target.

Thus G599's phrase “mean-square component bound” is mathematically safe if understood in this expanded-component sense; it should not be read as a new positive quadratic form.

## 9. Fixed-e restoration

Hostile-certified G560/G576 geometry gives on a fixed gcd layer

\[
\#\{\text{outer }(a_0,c_0,k)\}_e
\ll \frac{AR}{e^2}N^{o(1)},
\qquad
J_e\asymp Ke.
\]

The `k` family is already inside the outer count; it must not be restored again.

For the off-diagonal high-gcd component,

\[
\begin{aligned}
|\mathcal M_{\ge D,e}^{\rm off}|
&\ll
\frac{AR}{e^2}
\cdot J_e
\cdot \frac{J_e}{D}
N^{o(1)}\\
&\ll
\frac{AR}{e^2}(Ke)^2D^{-1}N^{o(1)}\\
&=
\boxed{ARK^2D^{-1}N^{o(1)}}.
\end{aligned}
\]

There is no hidden `e` power.

For `j_1=j_2`, regardless of which conductor-state pairs pass the threshold,

\[
\Theta_{\ge D}(q_j,q_j)\le1,
\]

so

\[
|\mathcal M_{\ge D,e}^{\rm diag}|
\ll
\frac{AR}{e^2}J_eN^{o(1)}
=
\boxed{\frac{ARK}{e}N^{o(1)}}.
\]

This independently reproduces the G599 fixed-e ledger.

## 10. Restore all e-layers

On the maintained hard collar `e<=K^{epsilon_N}` with `e|N`.

For the off-diagonal bound the fixed-e estimate is independent of e. Therefore summing all admissible e costs at most the number of divisors of N:

\[
\#\{e:e\mid N\}\le\tau(N)=N^{o(1)}.
\]

Thus

\[
\sum_e|\mathcal M_{\ge D,e}^{\rm off}|
\ll
ARK^2D^{-1}N^{o(1)}.
\]

For the diagonal one may use the stronger reciprocal divisor sum

\[
\sum_{e|N}\frac1e=\sigma_{-1}(N)=N^{o(1)},
\]

so

\[
\sum_e|\mathcal M_{\ge D,e}^{\rm diag}|
\ll ARKN^{o(1)}.
\]

Hence G599's e-layer restoration is legal. Large fixed-power e-layers were already deleted before this theorem by Route248/254; summing them here would be unnecessary.

## 11. Restore the inducing-cofactor collar S

There is **no polynomial S-state restoration at all** in the high-gcd graph estimate.

The reason is that `Theta_>=D` already sums all allowed near-full conductor states with their exact normalized positive weights. Pointwise,

\[
0\le\Theta_{\ge D}(q_1,q_2)\le1.
\]

Thus one never pays the number of conductor divisors or the number of S dyads after the graph count. This is stronger than merely saying that those counts are `N^{o(1)}`.

For the low-gcd structural bounds below one uses only the uniform collar inequality

\[
S_i=q_i/d_i\le K^{\varepsilon_N}.
\]

## 12. Restore the high-R collar

The graph estimate is cellwise proportional to R:

\[
ARK^2D^{-1}N^{o(1)}.
\]

If the parent works one dyadic R-cell at a time, this is already the final statement.

If one unions the maintained dyadic collar

\[
QK^{-\varepsilon_N}\le R\le Q,
\]

then the dyadic R-scales form a geometric progression and

\[
\sum_R R\ll Q.
\]

Therefore the complete maintained high-R collar satisfies the same relative gain, with `R` replaced by its top scale `Q` and at most a harmless `N^{o(1)}` bookkeeping factor.

No fixed K-power is lost.

## 13. Correct scope of AR K^(2-gamma+o(1))

For

\[
D=K^\gamma,\qquad0<\gamma<1,
\]

the universally safe statement from the counting proof is

\[
\boxed{
|\mathcal M_{\ge K^\gamma}|
\ll
ARK^{2-\gamma}N^{o(1)}+ARKN^{o(1)}.
}
\]

On a compact strict M1 cell,

\[
K=N^{\kappa+o(1)},\qquad \kappa\ge\kappa_0>0,
\]

so

\[
N^{o(1)}=K^{o(1)}.
\]

Since `gamma<1`, the diagonal is smaller than the first term, and one may write

\[
\boxed{
|\mathcal M_{\ge K^\gamma}|
\ll
ARK^{2-\gamma+o(1)}.
}
\]

Thus G599's advertised `K^{-gamma}` gain is fully legal on the fixed-power strict-M1 setting in which Route267 is intended.

If K itself is allowed to become subpower in N, the notation `N^{o(1)}=K^{o(1)}` is no longer automatic. In that regime the safe bound is the mixed notation

\[
ARK^{2-\gamma}N^{o(1)},
\]

and G599 correctly refrains from claiming that the structural `K^{-gamma}` alone pays every inherited logarithmic/subpower restoration. This is a scope clarification, not a refutation.

## 14. Low-gcd complement: stronger exact structure

Let

\[
q_i=d_iS_i,
\qquad S_i\le K^{\varepsilon_N},
\]

with squarefree physical q_i, and suppose

\[
h:=(d_1,d_2)<D=K^\gamma.
\]

### 14.1 Conductor lcm

Since

\[
d_i=q_i/S_i\asymp Q/S_i,
\]

\[
[d_1,d_2]
=\frac{d_1d_2}{h}
\gg
\boxed{
Q^2K^{-\gamma-2\varepsilon_N}
}
=
Q^2K^{-\gamma-o(1)}.
\]

So G599's conductor-lcm lower bound is correct.

### 14.2 Physical gcd is also small

A stronger fact follows from squarefreeness.

Let

\[
g=(q_1,q_2).
\]

Every prime `p|g` either divides both conductors, hence `p|h`, or fails to lie in at least one conductor and therefore lies in the corresponding inducing cofactor `S_1` or `S_2`. Consequently

\[
\boxed{g\mid hS_1S_2.}
\]

Hence

\[
\boxed{
(q_1,q_2)
<DS_1S_2
\le K^{\gamma+2\varepsilon_N}
=K^{\gamma+o(1)}.
}
\]

By the exact affine identity,

\[
\boxed{
(q_{j_1},j_2-j_1)
=K^{\le\gamma+o(1)}
}
\]

on every low-conductor-gcd pair.

Thus the hard complement is not merely low conductor-gcd; it also has low physical modulus gcd.

### 14.3 Physical lcm

The previous inequality gives

\[
[q_1,q_2]
=\frac{q_1q_2}{(q_1,q_2)}
\gg
\boxed{Q^2K^{-\gamma-o(1)}}.
\]

So both the conductor lcm and physical modulus lcm are almost Q^2.

### 14.4 Low-gcd diagonal is empty

If `j_1=j_2`, then `q_1=q_2=q`. For two near-full conductor states

\[
d_i=q/S_i,
\]

squarefreeness gives

\[
(d_1,d_2)=\frac q{\operatorname{lcm}(S_1,S_2)}
\ge\frac q{S_1S_2}
\gg QK^{-2\varepsilon_N}.
\]

Across strict M1,

\[
Q\gg K^{\gamma+o(1)}
\]

for every fixed `gamma<1`. Hence for large N

\[
(d_1,d_2)>K^\gamma.
\]

Therefore

\[
\boxed{\text{the low-gcd conductor component has no j-diagonal at all.}}
\]

The surviving low-gcd object is a purely cross-modulus off-diagonal covariance.

This is a useful strengthening not stated explicitly in G599.

## 15. What “CRT family” may and may not mean

The lower bound

\[
[d_1,d_2]\gg Q^2K^{-\gamma-o(1)}
\]

is exact. But one must be careful with the phrase “CRT conductor”.

The two primitive characters are evaluated at different affine forms

\[
\psi_1(b_{j_1,k}),
\qquad
\psi_2(b_{j_2,k}).
\]

There is no canonical single product character modulo `[d_1,d_2]` acting on one common physical variable. A pair of residue systems can be stored in a product/CRT coordinate, but `[d_1,d_2]` is **not automatically the primitive conductor of a single auxiliary character**.

G599 explicitly included this guardrail, and G607 confirms it is necessary.

More decisively, hostile-certified G585 gives

\[
b_{j,k}=B_j+q_jk,
\qquad d_j\mid q_j,
\]

so

\[
\psi_j(b_{j,k})=\psi_j(B_j)
\]

exactly. The inducing masks are constant in k as well. Therefore a pair

\[
\psi_1(b_{j_1,k})\overline{\psi_2(b_{j_2,k})}
\]

is also exactly constant in k.

Hence a literal CRT repackaging does not manufacture a K-length character sum. The large lcm is a scale warning for naive simultaneous completion, not an impossibility theorem for all cross-modulus spectral methods.

The exact surviving object is better described as:

> a purely off-diagonal, low-conductor-gcd / low-physical-gcd / high-lcm cross-modulus centered semiprime covariance, with the fixed determinant relation and physical Möbius signs retained.

## 16. What is actually promoted

The hostile audit supports promotion of the G599/Route267 positive component theorem with two wording clarifications:

1. the selected high-gcd term is a signed bilinear component of the expanded physical mean square, whose **absolute contribution** is small; it is not an independently positive mean square;
2. `ARK^{2-gamma+o(1)}` is literal on compact fixed-power strict-M1 cells. Without a lower power bound on K, keep `ARK^{2-gamma}N^{o(1)}`.

No other correction is needed.

The low-gcd complement remains open. G607 does not claim that the large lcm itself supplies cancellation and does not promote a literature-wide impossibility theorem.

## 17. Independent diagnostics

An ephemeral Local Shell Python check, writing no project file, verified:

```text
PASS conductor partition / pair split / shared-factor implication
PASS affine gcd identity / divisor-graph diagnostic
PASS low-gcd CRT square-root gap
```

The exact proof is the algebra above; the finite check is diagnostic only.

## 18. Final classification

- top-face conductor convex partition: **proved_lemma / independently rechecked**;
- exact pair split by conductor gcd: **proved_lemma**;
- shared conductor factor implies shared physical modulus factor: **proved_lemma**;
- affine gcd identity: **proved_lemma**;
- divisor graph degree: **proved_lemma**;
- fixed-e high-gcd component bound: **proved_lemma**;
- e/S/R restoration on maintained collar: **PASS**;
- `ARK^(2-gamma+o(1))` on compact fixed-power strict M1: **PASS**;
- same notation on arbitrary subpower K: **scope repair; retain N^o(1)**;
- high-gcd selected object as positive mean square: **NO; it is a signed bilinear expansion component**;
- high-gcd absolute contribution deletion: **PASS**;
- low-gcd conductor lcm bound: **PASS**;
- low-gcd physical gcd bound: **new proved strengthening**;
- low-gcd physical lcm bound: **new proved strengthening**;
- low-gcd j-diagonal: **empty**;
- single auxiliary CRT/product-character conductor: **not justified / not needed**;
- k-oscillation from primitive characters: **absent exactly**;
- low-gcd cross-modulus centered covariance: **OPEN**;
- M1: **OPEN**;
- binary Goldbach: **OPEN**.

No Lean/lake was used. No push was performed.
