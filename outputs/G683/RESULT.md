# G683 RESULT — strict-blind duplicate confirms fixed-power deletion of large excess determinant valuations

Date: 2026-08-31
Durable child: `goldbach-g683-260831`
Logical session: `s_90225f8ff77a9944819965d0`

## Verdict

**PASS / INDEPENDENT DUPLICATE CONFIRMATION OF ROUTE334 COMPONENT DELETION.**

G683 independently reproduces the M1 excess determinant-valuation deletion from the hostile-certified Routes289/304/333 final fibre. Before freezing its provisional result, G683 did **not** read `outputs/G678`, Route334, Route341, or derivatives. The frozen strict-blind provisional is

`outputs/G683/PROVISIONAL.md`

with SHA-256

`97156b2bb9e97ceaa79cdbc6bdff7a1aa3309024a1380067808f028d6a43575a`.

After the freeze, comparison with G678/Route334/Route341 showed agreement on the component deletion and supplied one sharper presentation of the moment bound, which G683 then independently rechecked: the excess-factor moment is bounded by a constant depending only on the moment exponent and **not on the squarefree modulus**.

The final proved component statement is as follows. Let

\[
D=N_0\Delta,\qquad \Delta=j_2-j_1,\qquad g=(q_1,q_2)
\]

on the final M1 affine fibre, with squarefree physical moduli, own/cross units, no shared physical semiprime prime, and

\[
(N_0,q_1q_2)=1,
\qquad
(D,b_1b_2)=1,
\qquad
(D,\operatorname{rad}(q_1q_2))=g.
\]

Define for squarefree `q`

\[
\boxed{
h_q(n):=
\prod_{\substack{p\mid q\\p\mid n}}
 p^{\max(v_p(n)-1,0)}.
}
\tag{1}
\]

Since on the live affine packet

\[
g=(q_1,\Delta),
\]

the exact excess common-prime determinant valuation is

\[
\boxed{
E_g(\Delta)=h_{q_1}(\Delta)
=
\prod_{p\mid g}p^{v_p(\Delta)-1}.
}
\tag{2}
\]

The complete common-prime primary factor of the determinant is

\[
\boxed{g\,h_{q_1}(\Delta)=\prod_{p\mid g}p^{v_p(D)}.}
\tag{3}
\]

Consequently the strictly separated determinant cofactor

\[
\boxed{
D_*:=\frac{D}{g\,h_{q_1}(\Delta)}
}
\tag{4}
\]

satisfies

\[
\boxed{(D_*,q_1q_2b_1b_2)=1.}
\tag{5}
\]

Thus Route333's warning is resolved exactly: dividing by squarefree `g` once is insufficient, but stripping the entire common-prime primary factor yields complete prime separation.

For every fixed

\[
0<\theta<1,
\]

there is a constant `C_theta` independent of the squarefree modulus `q` such that

\[
\boxed{
\sum_{n\le X}h_q(n)^\theta\le C_\theta X.
}
\tag{6}
\]

Hence

\[
\boxed{
\#\{n\le X:h_q(n)>Y\}
\ll_\theta X Y^{-\theta}
}
\tag{7}
\]

uniformly in every squarefree `q`.

Returning to the exact high-R affine mean-square ledger,

\[
\mathcal M_R^{\rm triv}\ll ARK^2N^{o(1)},
\]

the whole large-excess component obeys

\[
\boxed{
\mathcal M_{h>Y}
\ll ARK^2Y^{-\theta}N^{o(1)}.
}
\tag{8}
\]

No exterior Möbius sign, centered-semiprime sign, root number, or any sign already erased by the positive square is reused in (8). Taking

\[
Y=K^\eta
\]

for fixed `eta>0` gives

\[
\boxed{
\mathcal M_{h>K^\eta}
\ll ARK^{2-\eta\theta}N^{o(1)}.
}
\tag{9}
\]

This is a genuine fixed-power component deletion. After deletion the remaining determinant/modulus primary overlap satisfies

\[
\boxed{
g\,h_{q_1}(\Delta)\le K^{\eta+o(1)},}
\tag{10}
\]

while `D_*` is completely coprime to both moduli and both physical semiprimes.

This does **not** close the low-excess signed determinant-relative centered semiprime covariance. Whole M1 remains **OPEN**, and Goldbach remains **OPEN**.

---

## 1. Strict-blind protocol and source fence

Before freezing `PROVISIONAL.md`, G683 did not read:

- `outputs/G678/*`;
- Route334;
- Route341;
- derivatives of those comparison objects.

The blind starting core was exactly the hostile-certified Route289/304/333 final M1 fibre. Pre-comparison ancestry Routes244/248/254/277 and G549/G560 were used only to decode the exact positive `ARK^2` mean-square normalization; G662/G670 supplied pre-334 determinant-prime-separation ancestry already encoded by Route333.

The strict-blind provisional independently derived:

- the full common-prime primary factor `gE_g(Delta)`;
- the strictly separated cofactor `D^sharp`;
- a uniform-in-live-`g` Rankin tail with fixed-power decay;
- the exact `ARK^2` support deletion;
- the no-sign-reuse guardrail;
- the fact that only the large-excess component is deleted.

It was frozen read-only before comparison.

---

## 2. Exact final M1 geometry

On the hostile-certified determinant-top survivor,

\[
q_j=q_0+a_0j,
\qquad
B_j=B_0+c_0j,
\qquad
b_{j,k}=B_j+q_jk,
\]

with

\[
a_0B_0-q_0c_0=N_0.
\]

For two distinct live rows write

\[
q_i=q_{j_i},
\qquad
b_i=b_{j_i,k},
\qquad
\Delta=j_2-j_1,
\qquad
g=(q_1,q_2).
\]

The determinant identity is

\[
\boxed{
D=q_2b_1-q_1b_2=N_0\Delta.
}
\tag{11}
\]

The final core retains:

- `|Delta|=K^{1-o(1)}`;
- squarefree physical `q_i` on Möbius support;
- low shared gcd / huge lcm, in particular `g=K^{o(1)}`;
- own units `(b_i,q_i)=1`;
- cross units `(b_1,q_2)=(b_2,q_1)=1`;
- no shared physical semiprime prime;
- both true centered semiprime coefficients;
- exterior `mu(q_1)mu(q_2)`;
- the exact Route304 common-`u` / physical common-`k` selector;
- the positive primitive-conductor partitions already absorbed in the maintained ledger.

Route333 supplies

\[
(D,b_1b_2)=1
\tag{12}
\]

and

\[
(D,\operatorname{rad}(q_1q_2))=g.
\tag{13}
\]

The primitive affine packet additionally has

\[
(N_0,q_1q_2)=1,
\qquad
(a_0,q_i)=1,
\]

and from

\[
q_2-q_1=a_0\Delta
\]

one gets

\[
\boxed{g=(q_1,\Delta)=(q_2,\Delta).}
\tag{14}
\]

---

## 3. Exact p-adic excess and fully separated cofactor

Take a common modulus prime `p|g`. Since `(N_0,q_1q_2)=1`,

\[
v_p(D)=v_p(\Delta).
\]

Because `g` is squarefree, `g` carries exactly one copy of `p`. Any remaining overlap after division by `g` is therefore precisely

\[
p^{v_p(\Delta)-1}.
\]

Multiplying over common primes gives (2).

Equivalently, the full determinant factor supported on common modulus primes is (3). Every exclusive modulus prime is already absent from `D` by (13), and every physical semiprime prime is absent from `D` by (12). Therefore after dividing out (3), no prime of `D_*` divides any of

\[
q_1,\ q_2,\ b_1,\ b_2.
\]

This proves (5).

The point is p-adic, not merely radical: the correct object is the determinant with the **entire** common-prime primary part removed.

---

## 4. Uniform squarefree-modulus moment lemma

Fix squarefree `q` and `0<theta<1`. Put

\[
f_q(n):=h_q(n)^\theta.
\]

For `p|q`,

\[
f_q(p^v)=
\begin{cases}
1,&v=0,1,\\
p^{\theta(v-1)},&v\ge2.
\end{cases}
\tag{15}
\]

Write

\[
f_q(n)=\sum_{d\mid n}a_q(d).
\]

The divisor-increment coefficients are multiplicative and nonnegative, with

\[
a_q(p)=0,
\]

and for `v>=2`,

\[
a_q(p^v)
=p^{\theta(v-1)}-p^{\theta(v-2)}.
\tag{16}
\]

Therefore

\[
\sum_{n\le X}f_q(n)
\le
X\prod_{p\mid q}
\left(1+\sum_{v\ge2}\frac{a_q(p^v)}{p^v}\right).
\tag{17}
\]

For each `p|q`,

\[
\begin{aligned}
\sum_{v\ge2}\frac{a_q(p^v)}{p^v}
&=
\frac{p^\theta-1}{p^2}
\sum_{w\ge0}p^{-(1-\theta)w}\\
&=
\frac{p^\theta-1}{p^2(1-p^{\theta-1})}\\
&\ll_\theta p^{-2+\theta}.
\end{aligned}
\tag{18}
\]

Since `theta<1`,

\[
\sum_p p^{-2+\theta}<\infty.
\]

Thus the product in (17) is bounded by a constant depending only on `theta`, uniformly in the set of prime divisors of squarefree `q`. This proves (6). Markov immediately proves (7).

This is the sharpened form of the blind provisional's fixed-`g` Rankin argument: treating the whole squarefree row modulus directly gains one full local prime power, turning the local Euler tail from a merely subpower product into an absolutely convergent product.

---

## 5. Exact `ARK^2` mean-square translation

Route244/G549/G560 provide the exact high-R affine mean square with trivial scale

\[
\boxed{
\mathcal M_R\ll ARK^2N^{o(1)}.
}
\tag{19}
\]

After opening the `j`-square, there are `K` choices of `j_1` and `K` choices of `j_2`. For each fixed first row `j_1`, the squarefree modulus `q_1` is fixed, while

\[
\Delta=j_2-j_1
\]

ranges in an interval of length `O(K)`. Applying (7) gives

\[
\#\{j_2:h_{q_1}(j_2-j_1)>Y\}
\ll_\theta K Y^{-\theta}.
\tag{20}
\]

Summing over first rows,

\[
\boxed{
\#\{(j_1,j_2):h_{q_1}(j_2-j_1)>Y\}
\ll_\theta K^2Y^{-\theta}.
}
\tag{21}
\]

The maintained trivial second moment is precisely obtained by summing these row-pair contributions with pointwise `N^{o(1)}` one-count/smooth weights over `AR` outer states. Therefore restricting to (21) yields (8).

Crucially, this is a **positive support deletion**. The argument does not claim cancellation from

\[
\mu(q_1)\mu(q_2),
\]

from either centered semiprime structure, or from any root-number/kappa sign. Those signs are simply discarded on the sparse component and never reused later.

Taking `Y=K^eta` proves (9). Since any fixed `theta` in `(0,1)` is legal, the exponent may be made arbitrarily close to `eta` by taking `theta` close to `1`; one does not need that sharpening for a fixed-power deletion.

---

## 6. Residual low-excess core

After deleting

\[
h_{q_1}(\Delta)>K^\eta,
\]

Route289's `g=K^{o(1)}` gives (10). Thus the entire determinant/modulus overlap is confined to an arbitrarily thin fixed-power collar.

Writing

\[
D=(g h_{q_1}(\Delta))D_*,
\]

the residual `D_*` is a unit relative to all four displayed physical arithmetic variables:

\[
(D_*,q_1q_2b_1b_2)=1.
\]

This is a useful theorem-facing normalization, but it is not itself oscillation. The surviving packet still contains the exact determinant relation, both centered semiprime coefficients, exterior Möbius signs and the Route304 selector. G683 proves no fixed-power bound for that complete signed covariance.

---

## 7. Post-freeze comparison

After the provisional freeze, G683 read:

- G678 RESULT;
- Route334;
- Route341.

The comparison is clean.

### Agreement

G683 independently reproduces G678/Route334 on:

1. the p-adic valuation warning to Route333;
2. the exact excess factor;
3. the fully separated determinant cofactor;
4. the uniform moment/tail mechanism;
5. the `ARK^2` fixed-power component deletion;
6. the no-sign-reuse bookkeeping;
7. the low-excess `K^{eta+o(1)}` overlap collar;
8. the fact that the complete low-excess M1 covariance remains open.

### Sharpening relative to blind provisional

The blind provisional fixed `g` first and obtained a tail with an additional `g^{o(1)}` factor. The post-freeze comparison exposed the cleaner direct fixed-row modulus `q_1` formulation. G683 re-proved the corresponding Euler product bound in Section 4, obtaining the exact uniform constant `C_theta` independent of squarefree `q`.

This changes no qualitative conclusion but gives the strongest source-ready statement.

### Promotion judgment

Route334 was marked candidate pending an independent duplicate. G683 is that strict-blind duplicate and returns **PASS** on the component deletion. Thus, mathematically, the Route334 component statement is independently corroborated and is suitable for parent hostile promotion, subject to the parent's normal integration policy.

Route341's maintained live-front statement remains correct:

> large excess determinant/modulus valuations are fixed-power deletable; the low-excess signed determinant-relative centered semiprime covariance remains open.

G678 contains additional Ramanujan-expansion and current-theorem interface audits. G683 does not rely on those extras for the assigned component deletion.

---

## 8. Diagnostics

Before comparison, a finite diagnostic checked 200 squarefree-`g` / range blocks and verified:

- the exact `gE_g(Delta)` full-primary factorization;
- the blind provisional moment identity at `s=1/2`;
- finite Rankin tail inequalities.

After comparison, a second finite diagnostic tested the sharpened direct `h_q` formulation for squarefree `q<=400`, `X=3000`, `theta=1/2`. It reported

`G683 uniform-h diagnostic PASS max_mean=1.737336 at_q=210`.

These are diagnostics only. The infinite statements are proved by Sections 3--5.

---

## 9. Claim classification

| Claim | G683 status |
|---|---|
| hostile-certified Route289/304/333 final fibre | **input** |
| `E_g(Delta)=h_{q1}(Delta)` | **proved_lemma** |
| full common-prime primary factor `g h_{q1}(Delta)` | **proved_lemma** |
| strict cofactor `(D_*,q1q2b1b2)=1` | **proved_lemma** |
| uniform `sum_{n<=X} h_q(n)^theta <<_theta X` for squarefree q | **proved_lemma** |
| uniform tail `#{h_q>Y} <<_theta X Y^{-theta}` | **proved_lemma** |
| high-excess mean square `<< ARK^2Y^{-theta}N^{o(1)}` | **proved component deletion** |
| `h>K^eta` gives fixed `K^{-eta theta}` gain | **proved component deletion** |
| low-excess overlap collar `g h<=K^{eta+o(1)}` | **proved reduction** |
| Route334 candidate | **strict-blind duplicate PASS / independently corroborated** |
| full low-excess signed covariance | **OPEN** |
| whole M1 | **OPEN** |
| binary Goldbach | **OPEN** |

No external analytic theorem is used positively by G683, so no new external theorem hypothesis is imported. All new positive estimates are elementary exact algebra/counting from hostile-certified project inputs.

---

## 10. Provenance

Blind/pre-comparison sources:

- `00_RESEARCH_PROTOCOL.md` — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G683.md` — `b41f564fa626d7c1f5da398694374d005a176a029bccc4a406ab5710a8b099d9`.
- Route289 — `683f001cf79be543ff2f04912c63247ab7587741451c252f67404718f71ea7e0`.
- Route304 — `259ae83e07899314348ece0758307275c51669242186b0e4c7f0b03a61bf80c8`.
- Route333 — `c76fe27add4e03389882cdc0560b883f1be89883bb17c9a01a0476dac6a943e7`.
- Route244 — `02bccfc0d6d082e06c55a4e7ad0debe6159d787e2c27cc91bc4f44001c4fe6d1`.
- Route248 — `fd55e48003aaf71cf09e69db3b1a6bf1e1fca1cf076762647fa4a9b7274d6989`.
- Route254 — `44161d08db262093e39bdc27fbdd59910abf0903a92fa84e224977eb3447e6c4`.
- Route277 — `414786ea68f74155bcb7e24ec88a52181aa80c62cf22a4fdf6df5146d669dc44`.
- G549 RESULT — `4f2038a59bc0c364cac8f5d8ac2af47ff9cc9d3b3f44a5e0b0d83ff6092a4db3`.
- G560 RESULT — `0328c4ce3030c1b6d6717d94553ca39a7745d7c96142e6fef66da15bb93194e9`.
- G662 RESULT — `87c6640101bd66a72f2cf08bedb1e993a8ba0e3e1b5d351f9c05d6d050dfffc9`.
- G670 RESULT — `41b196e257db21be32c00fab559075dfb9f136b4d581722dd38b0272c0a95be8`.
- frozen G683 PROVISIONAL — `97156b2bb9e97ceaa79cdbc6bdff7a1aa3309024a1380067808f028d6a43575a`.

Post-freeze comparison sources:

- G678 RESULT — `54976b7e58c124baf65da0c4bb326d084aebfbeec4d75a7fb3c2040ea1157022`.
- Route334 — `d238a255f4b51f64743b2b5234e9ee7af1fdccd5a74483b1636acb3f9f590bd9`.
- Route341 — `c5fb8a4fc1697f41b7e54d0473bb0163feda3cfa4ce90cb4a2d58aad3364da7d`.

No Lean/lake. No push.

\[
\boxed{\textbf{Whole M1 remains OPEN. Goldbach remains OPEN.}}
\]
