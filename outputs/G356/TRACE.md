# G356 TRACE — all-small-prime complement of Route139

Date: 2026-08-30
Durable child: `goldbach-g356-260830`
Logical session: `s_fa406d53e39fd7d7870d3e9e`

## Scope and isolation

- Read `tasks/G356.md` and `00_RESEARCH_PROTOCOL.md` first.
- Read current parent Routes135--139 as relevant. At the first read there were two Route139 synthesis files; during the run the auxiliary dual-SW Route139 file disappeared from the shared synthesis tree, while the prime-peel Route139 file remained byte-stable. G356 does not depend on the disappeared file.
- Independently audited the primary Baker source from the cached publisher PDF/text under `outputs/G206/sources/`; did not read G206 RESULT/TRACE.
- Did **not** read G351--G355 RESULT/TRACE or any other sibling result.
- Fixed even `N` remained fixed throughout.
- No Lean/lake and no push.
- Deliberate project writes are only under `outputs/G356`.

Source hashes used before drafting:

- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G356.md`: `3e1ea78af43d7a8cae4e3b6e43520eca56ca8d9ddbc354cf85a594d4f3914776`
- Route135: `024cd34b8d0c0bffa2161c9d5b1d18cc1ae04ae22444fe38c212a4cfdd38c153`
- Route136: `0579f15ea07f8c6af1ba8fa8795e763c97baa0d95d02f37f04f6fffaf19a501c`
- Route137: `03ac4df8d366eacd6fed438c228ee7c620206e8e9bcfd3933b5592a24ab5d30d`
- Route138: `0afd56e22095f2274d68b44d7d546e59d872fb3376be4a3f341b595a2bea5b7c`
- prime-peel Route139: `ef25af870ec166fd422188aef7d99d2797c13c594e17c7bb62031d2745aa4785`
- Baker primary PDF: `2b1b0690e08489b077bb632fef2d6ea777ebe6684dc02efe5d6af9e67127cbda`
- Baker primary extracted text: `a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`

## 1. Starting Route139 geometry

On `kappa=mu*mu` support, Route139 writes

\[
g=(a,m),\qquad a=g a_0,\qquad m=g m_0,\qquad (a_0,m_0)=1.
\]

Because `a` is squarefree and `m` is cube-free, the route further writes

\[
g=h g_1,\qquad m=h^2 g_1 u v^2,
\]

with the inherited pairwise coprimalities and squarefree `u,v`. Then

\[
\kappa(m)=\kappa(g_1)\kappa(u)
\]

and a nonzero Poisson frequency has phase

\[
e_{a_0}\!\left((N/g)j\,\overline{h u v^2}\right).
\]

The reduced modulus scale is

\[
Q=A/g.
\]

G356 studies the exact sector

\[
P^+(u)<Q^{1/2}.
\tag{1.1}
\]

The endpoint `u=1` is not covered by the logarithmic prime-peel identity because `log u=0`; it is a separate unpeeled squarefull-core endpoint. The analysis below concerns `u>1`, exactly the prime-peel contribution requested by G356.

## 2. First exact observation: the all-small peel fully recombines

For squarefree `u>1`, Route139 uses

\[
\kappa(u)
=-\frac{2}{\log u}
\sum_{p\mid u}\kappa(u/p)\log p.
\tag{2.1}
\]

If (1.1) holds, **every** prime divisor occurring in (2.1) is in the all-small complement. Hence the sum of all small-prime peel terms is exactly

\[
\boxed{
\kappa(u)\,1_{P^+(u)<Q^{1/2}}.
}
\tag{2.2}
\]

There is no remaining factor such as `log p/log u` that is uniformly small. Thus prime peeling by itself gives no gain on this sector; it merely rewrites and then reconstructs the original `kappa(u)` coefficient.

This is the first exact obstruction to treating the all-small terms as an endpoint tail of the Baker component.

## 3. Baker primary-source audit

Primary source inspected directly:

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351--372.

The cached publisher PDF was visually inspected at printed p.352. Baker defines

\[
S_q(a;x)=\sum_{x<p\le 2x\atop (p,q)=1} e_q(a\bar p).
\]

### Theorem 2, printed p.352

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
\left(Q^{11/10}x^{4/5}+Qx^{11/12}\right)Q^\varepsilon,
\tag{3.1}
\]

for

\[
Q^{1/2}\le x\le 2Q.
\]

The proof begins on printed p.362 with the short interval form

\[
S_q(a;x,\beta)=\sum_{x<p\le(1+\beta)x}e_q(a\bar p)
\]

and equation (3.1) there has the same modulus-family bound, so fixed-shape smoothing/partial summation does not alter the square-root lower threshold.

The theorem has:

- prime coefficient/variable, not arbitrary composite coefficients;
- complete `q~Q` outer family with an absolute maximum over primitive phase numerators;
- no target `N` average;
- lower prime length `x>=Q^(1/2)`.

Therefore no prime in the strict all-small sector (1.1) can be inserted into Baker Theorem 2.

Baker Theorem 1 in the same primary source likewise has a lower prime length at least at a square-root-plus-margin scale (with its displayed squarefull factor), so it does not repair (1.1).

Conclusion: the Baker 2012 prime-variable inputs actually audited by G356 stop at the exact boundary used in Route139.

## 4. The all-small condition does force factorable anatomy

Although the peel weight gives no gain, the smoothness condition can force a balanced divisor.

### Lemma G356.A — balanced divisor of a fully small squarefree core

Let `u>1` and suppose

\[
P^+(u)<u^{1/2}.
\]

Then there is a deterministic proper divisor `d|u`, with `e=u/d`, such that

\[
\boxed{u^{1/3}\le d,e\le u^{2/3}.}
\tag{4.1}
\]

If `u` is squarefree, `(d,e)=1` and

\[
\kappa(u)=\kappa(d)\kappa(e).
\tag{4.2}
\]

Proof. If some prime divisor `p` lies in `[u^(1/3),u^(1/2))`, take the first such prime according to a fixed rule and put `d=p`. Then `e=u/p` lies in `(u^(1/2),u^(2/3)]`. Otherwise every prime divisor is `<u^(1/3)`. Multiply prime factors in a fixed order until the product first reaches `u^(1/3)`. The preceding product and the final prime are both `<u^(1/3)`, so the resulting `d<u^(2/3)`, and `e=u/d>u^(1/3)`. Squarefreeness gives coprimality and multiplicativity of `kappa`. QED.

### Application to the primitive H5 layer

Take the exact primitive layer

\[
g=h=v=1.
\]

Then `Q=A`, `u=m~M`. In the H5 exterior of interest `beta>alpha`; hence with fixed power margin `M>A`. The all-small condition gives

\[
P^+(u)<A^{1/2}<u^{1/2},
\]

so Lemma G356.A applies. Thus the primitive all-small core can be written canonically as

\[
u=de,\qquad M^{1/3+o(1)}\lesssim D,E\lesssim M^{2/3+o(1)}.
\tag{4.3}
\]

The reciprocal phase becomes

\[
\boxed{
e_a(K\bar d\bar e),
}
\tag{4.4}
\]

where `K=Nj` in the primitive layer. At `alpha=1/2`, `10/19<beta<13/24`, both `D,E<A` throughout (4.3).

So the all-small sector is genuinely **more factorable in anatomy** than an arbitrary `m` coefficient. The remaining question is whether that factorability is strong enough quantitatively.

## 5. Optimistic bilinear-orthogonality ledger still misses the H5 exterior

Give the factorization every favorable simplification:

- primitive phase numerator `(K,a)=1`;
- separated dyadic coefficients in `d,e` with divisor-bounded `L2` norms;
- ignore at zero cost the coupled selector needed to choose the canonical split;
- retain the complete Poisson normalization exactly.

For fixed `a,K`, inversion permutes reduced residues. Finite Fourier orthogonality therefore gives the standard bilinear bound

\[
\left|
\sum_{d\sim D}\alpha_d
\sum_{e\sim E}\beta_e
 e_a(K\bar d\bar e)
\right|
\le
 a^{1/2}\|\alpha\|_2\|\beta\|_2.
\tag{5.1}
\]

For divisor-bounded `kappa`-type coefficients and `DE~M`, this is

\[
\ll (aM)^{1/2}N^{o(1)}.
\tag{5.2}
\]

Route125/139 supplies Poisson prefactor and material frequency length

\[
P_0\asymp \frac{N}{AM},
\qquad
H\asymp \frac{AM}{N}
\]

in the primitive layer, so `P_0 H~1`. Summing (5.2) over the complete `a~A` family and all material `j` therefore gives the optimistic global scale

\[
\boxed{
A^{3/2}M^{1/2}N^{o(1)}.
}
\tag{5.3}
\]

Writing `A=N^alpha`, `M=N^beta`, power saving below `N` would require

\[
\boxed{\frac32\alpha+\frac12\beta<1}
\quad\Longleftrightarrow\quad
3\alpha+\beta<2.
\tag{5.4}
\]

At `alpha=1/2`, (5.4) is exactly `beta<1/2`. Hence it misses the entire post-Route135 H5 exterior.

At the two relevant endpoints,

\[
\beta=10/19:\qquad \frac32\alpha+\frac12\beta=\frac{77}{76},
\]

\[
\beta=13/24:\qquad \frac32\alpha+\frac12\beta=\frac{49}{48}.
\]

Thus even an **optimistic separated** two-factor reciprocal treatment loses by fixed powers `N^(1/76)` through `N^(1/48)` before the required logarithmic saving is considered.

This is not claimed as a bound for the exact canonical selector. The exact selector couples `d,e`, so (5.1) is a favorable hypothetical interface. Its failure shows that factorability plus fixed-modulus Fourier orthogonality alone cannot be the missing theorem.

## 6. Why the obvious exact regroupings recycle the hard sign

### 6.1 Opening `kappa=mu*mu`

The exact identity

\[
\kappa(u)=\sum_{rs=u}\mu(r)\mu(s)
\tag{6.1}
\]

produces separated Möbius factors. But any strategy that then bounds dyadic `(r,s)` cells separately contains the endpoint cell `r=1`, namely

\[
\mu(a)\mu(u)
1_{P^+(u)<A^{1/2}}
 e_a(K\bar u)
\tag{6.2}
\]

in the primitive layer, with the inherited smooth weights. This is a fixed-target **two-sign smooth-Möbius reciprocal atom**. Thus ordinary Type-II localization of the convolution does not exploit the global `kappa` cancellation; it exposes a localization-stable hard endpoint.

A global signed theorem could in principle use cancellation among all divisor splits of (6.1). G356 does not rule that out. It does rule out treating the all-small condition as permission to estimate the convolution cells independently.

### 6.2 Canonical divisor selection

The balanced split of Lemma G356.A avoids the `r=1` endpoint, but the deterministic selector is a coupled arithmetic condition on `(d,e)`. Removing that coupling by positive domination destroys exactly the information introduced by the canonical selection, and even the stronger separated fantasy bound (5.3) is too weak.

### 6.3 Reciprocity

For `(a,u)=1`, exact reciprocity gives

\[
\frac{\bar u}{a}+\frac{\bar a}{u}\equiv\frac1{au}\pmod1,
\]

hence

\[
 e_a(K\bar u)
 =e_u(-K\bar a)\,e\!\left(\frac{K}{au}\right).
\tag{6.3}
\]

If `d,e` are recombined to `u` before applying a two-variable Kloosterman-fraction theorem, (6.3) is simply the original all-small restricted `mu(a) kappa(u)` family with the inverse moved to `a`; no new averaging variable is created. To exploit `d,e` separately one needs a genuinely multilinear reciprocal theorem, not ordinary reciprocity plus a bilinear theorem.

## 7. Route138 interaction

G356 does **not** assume Route138 as an input theorem. Even granting its factorable reduced-modulus discrepancy statement for exploration, the all-small condition concerns the independent inverse-variable core `u`; it does not imply that the Möbius modulus `a` has a Maynard-legal factorization.

Therefore the intersection

`all-small u` + `Maynard-nonfactorable a`

remains. In particular the primitive all-small reciprocal anatomy above is not deleted merely by knowing that another `a`-subsector is factorable. A whole-box claim would still require completion of that modulus complement and recombination with the already-certified complete zero mode.

## 8. Exact finite checker

A dependency-free Python checker was run before drafting. It verified:

1. the squarefree prime-only identity (2.1) for every squarefree `2<=u<5000`;
2. Lemma G356.A for all squarefree `u<50000` satisfying `P^+(u)<sqrt(u)`; 4400 cases passed, including `(d,e)=1` and `kappa(u)=kappa(d)kappa(e)`;
3. Kloosterman reciprocity (6.3) at the rational level for all coprime `2<=a,u<120`;
4. the normalized optimistic exponents `77/76` at `beta=10/19` and `49/48` at `beta=13/24` when `alpha=1/2`.

Checker output:

` squarefree kappa prime-peel identity: PASS u<5000 `

` canonical balanced all-small split: PASS cases= 4400 `

` Kloosterman reciprocity identity: PASS a,u<120 `

` optimistic bilinear exponent at beta=10/19: 77/76 `

` optimistic bilinear exponent at beta=13/24: 49/48 `

These are algebra/exponent checks, not evidence for an asymptotic Goldbach theorem.

## 9. Classification

- all-small prime-peel recombination (2.2): **proved lemma**;
- Baker square-root theorem-interface cutoff: **primary-source literature audit**;
- balanced all-small divisor Lemma G356.A: **proved lemma**;
- normalized separated-bilinear barrier (5.3)--(5.4): **proved method-specific no-go**;
- endpoint `r=1` after localized `kappa=mu*mu`: **exact structural obstruction**;
- a new multilinear fixed-target reciprocal theorem exploiting the canonical selector globally: **open**;
- Route139 all-small complement completely deleted: **NO**;
- Goldbach conjecture: **OPEN**.

## 10. Final source-stability note

Immediately before freeze, Routes135--139 used by the argument were rehashed. Routes135, 136, 137, 138, and the prime-peel Route139 remained byte-identical to the hashes recorded above. The auxiliary dual-SW Route139 file seen during the initial read was no longer present; G356 did not use it in any proof step.

## 11. Freeze / validation evidence

`RESULT.md` was frozen read-only after the final draft. Authoritative SHA-256:

`2f38c9bbc01fc58f61364855346269407b81ca0ce31e4cbbb8db5b4229e8adcc`

No subsequent RESULT edit is permitted. Final scoped Git/diff/secret checks are recorded by the durable session before completion.

## 12. Intended parent takeaway

The all-small sector is not merely an unstructured copy of the original `m`-coefficient: in the primitive exterior it has a canonical balanced factorization. But every currently obvious way to cash that factorability either:

1. recombines exactly to the original restricted `kappa(u)` coefficient;
2. localizes `kappa=mu*mu` and exposes a fixed-target two-sign endpoint; or
3. yields, even under optimistic separation, the too-large scale `A^(3/2) M^(1/2)`.

So the robust residual is a **fixed-target multilinear reciprocal family with a globally coupled all-small factor selector**, not a completed H5 region. A genuinely new theorem would have to exploit that selector/multifactor structure before positive localization and beat the barrier (5.3). Goldbach remains OPEN.
