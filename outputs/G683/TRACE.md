# G683 TRACE — strict-blind duplicate of M1 excess determinant-valuation deletion

Date: 2026-08-31
Durable child: `goldbach-g683-260831`
Logical session: `s_90225f8ff77a9944819965d0`
Status: active

## 0. Protocol and blindness fence

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G683.md` in full. Before the provisional freeze I did **not** read:

- `outputs/G678/*`;
- Route334;
- Route341;
- derivatives of those comparison objects.

The independent basis before provisional consists of hostile-certified Routes289/304/333, plus pre-comparison ancestry needed to decode the exact `ARK^2` ledger (Routes244/248/254/277 and G549/G560) and the pre-334 determinant-prime-separation audits G662/G670.

Bound `goldbach-g683-260831` to logical session `s_90225f8ff77a9944819965d0`.

## 1. Exact live geometry used

On the final hostile-certified M1 fibre,

\[
q_j=q_0+a_0j,\qquad B_j=B_0+c_0j,\qquad b_{j,k}=B_j+q_jk,
\]

with primitive affine determinant

\[
a_0B_0-q_0c_0=N_0,
\]

and for distinct rows

\[
D:=q_2b_1-q_1b_2=N_0\Delta,\qquad \Delta=j_2-j_1,\qquad g=(q_1,q_2).
\]

The final packet has squarefree `q_1,q_2`, own/cross units, no shared physical semiprime prime, and

\[
(N_0,q_1q_2)=1,\qquad (D,b_1b_2)=1,
\]

\[
(D,\operatorname{rad}(q_1q_2))=g,
\qquad
g=(q_1,\Delta)=(q_2,\Delta).
\]

Route289/277 give the live shared modulus gcd `g=K^{o(1)}`. Route244/G549/G560 give the exact positive affine second-moment trivial ledger

\[
\mathcal M_R\ll ARK^2N^{o(1)},
\]

with `K` row values; the diagonal is `ARK N^{o(1)}` and any fixed `K^{-delta}` saving over `ARK^2` is sufficient.

## 2. Exact excess valuation factor

Because `(N_0,q_1q_2)=1`, for every common modulus prime `p|g`,

\[
v_p(D)=v_p(\Delta)\ge1.
\]

The squarefree `g` removes only the first copy of each such prime. Define the excess factor

\[
\boxed{
E_g(\Delta):=\prod_{p\mid g}p^{v_p(\Delta)-1}.
}
\tag{2.1}
\]

Equivalently, if `Delta=g m`,

\[
\boxed{
E_g(\Delta)=\prod_{p\mid g}p^{v_p(m)}.
}
\tag{2.2}
\]

Define the full common-prime primary factor

\[
G_g(D):=gE_g(\Delta)=\prod_{p\mid g}p^{v_p(D)}
\]

and the strictly separated determinant cofactor

\[
\boxed{
D^\sharp:=\frac{D}{G_g(D)}.
}
\tag{2.3}
\]

Then every common modulus prime has been removed to its **full** `p`-adic depth, not merely once.

Since determinant primes outside `g` are already disjoint from both moduli, and `(D,b_1b_2)=1`, one gets the exact strict separation

\[
\boxed{(D^\sharp,q_1q_2b_1b_2)=1.}
\tag{2.4}
\]

This is the correct replacement for the false inference `(D/g,q_1q_2)=1`.

## 3. Uniform Rankin moment for the excess factor

Fix squarefree `g`, put

\[
h_g(m):=\prod_{p\mid g}p^{v_p(m)}.
\]

For fixed `0<s<1`, write

\[
h_g(m)^s=\sum_{d\mid m}a_s(d),
\]

where `a_s` is multiplicative, supported on primes dividing `g`, and

\[
a_s(p^r)=p^{sr}-p^{s(r-1)}\qquad(r\ge1).
\]

Therefore, for `M>=1`,

\[
\begin{aligned}
\sum_{m\le M}h_g(m)^s
&\le
M\prod_{p\mid g}
\left(1+\sum_{r\ge1}\frac{p^{sr}-p^{s(r-1)}}{p^r}\right)\\
&=
M\prod_{p\mid g}\frac{1-p^{-1}}{1-p^{s-1}}.
\end{aligned}
\tag{3.1}
\]

Let `alpha=1-s`. The logarithm of the Euler factor product is

\[
O_s\left(1+\sum_{p\mid g}p^{-\alpha}\right).
\]

Split the primes at `Z=log(2g)`. The small-prime part is `O_s(Z^{1-alpha})=O_s((log 2g)^s)`, while the large-prime part is at most

\[
\omega(g)Z^{-\alpha}
\ll (\log 2g)Z^{-\alpha}
\ll (\log 2g)^s.
\]

Hence

\[
\boxed{
\prod_{p\mid g}\frac{1-p^{-1}}{1-p^{s-1}}
\le \exp\!\big(O_s((\log 2g)^s)\big)=g^{o(1)}.
}
\tag{3.2}
\]

uniformly in squarefree `g`.

By Markov/Rankin,

\[
\boxed{
\#\{1\le |m|\le M:h_g(m)\ge Y\}
\ll_s M Y^{-s}\exp\!\big(O_s((\log 2g)^s)\big).
}
\tag{3.3}
\]

On the hostile live packet `g=K^{o(1)}`, the exponential factor is `N^{o(1)}`.

Thus for every fixed `eta>0` and every fixed `0<s<1`,

\[
\boxed{
E_g(\Delta)\ge K^\eta
\quad\Longrightarrow\quad
\text{density }\ll K^{-\eta s+o(1)}
}
\tag{3.4}
\]

inside the admissible difference range. Since `s` may be chosen arbitrarily close to `1`, the tail is `K^{-eta+o_eta(1)}` up to an arbitrarily small fixed loss in exponent.

## 4. Translation into the exact `ARK^2` mean-square ledger

The affine square has `K` row values. For each fixed difference `Delta`, there are at most `K` ordered row pairs `(j_1,j_2)`. On a fixed squarefree-g partition, (3.3) with `M\ll K/g` gives

\[
\#\{(j_1,j_2):E_g(j_2-j_1)\ge Y\}
\ll K^2Y^{-s}N^{o(1)}.
\tag{4.1}
\]

The determinant-gcd / primitive-conductor / smooth localizer partitions are positive or already inside the maintained `N^{o(1)}` ledger. After opening the square, the trivial `ARK^2` bound uses only absolute bounded/divisor-bounded physical coefficients. Restricting to the support (4.1) therefore gives, **without using** exterior `mu(q_1)mu(q_2)`, centered-semiprime signs, root numbers, or any sign already erased by a positive norm,

\[
\boxed{
\mathcal M_{E\ge Y}
\ll ARK^2Y^{-s}N^{o(1)}.
}
\tag{4.2}
\]

In particular, for fixed `eta>0`,

\[
\boxed{
\mathcal M_{E\ge K^\eta}
\ll ARK^{2-\eta s}N^{o(1)}.
}
\tag{4.3}
\]

Taking for example `s=1/2` already gives the unconditional fixed-power deletion

\[
\mathcal M_{E\ge K^\eta}
\ll ARK^{2-\eta/2}N^{o(1)}.
\]

More sharply, for every fixed `epsilon>0`, choose `s=1-epsilon` to obtain

\[
\boxed{
\mathcal M_{E\ge K^\eta}
\ll ARK^{2-\eta(1-\epsilon)}N^{o(1)}.
}
\tag{4.4}
\]

One outer Cauchy would turn this component into a physical gain `K^{-eta(1-epsilon)/2}`. No whole-M1 closure follows because the complementary shallow layer `E_g(Delta)<K^eta` remains.

## 5. Finite diagnostic

A local Python diagnostic checked 200 squarefree-`g` / range blocks. It verified:

- `g E_g(Delta)` equals the full `g`-supported primary part of `Delta`;
- the exact moment inequality (3.1) for `s=1/2`;
- several finite Rankin tail inequalities.

Output: `G683 diagnostic PASS 200 g/M blocks`.

This finite check is diagnostic only; the proof is the exact argument above.

## 6. Blind provisional verdict

Before comparison, the independent result is:

1. the correct strictly separated cofactor is obtained by removing **all** `g`-supported prime powers from `D`, not by dividing once by squarefree `g`;
2. the excess valuation factor is exactly `E_g(Delta)=prod_{p|g}p^{v_p(Delta)-1}`;
3. large excess layers `E_g(Delta)>=K^eta` are uniformly fixed-power sparse in every squarefree `g=K^{o(1)}` partition;
4. the positive mean-square contribution of these layers is `ARK^{2-eta(1-epsilon)}N^{o(1)}` for every fixed `epsilon>0`;
5. no physical sign is reused;
6. the remaining shallow-excess determinant-relative centered semiprime covariance is still OPEN;
7. whole M1 and Goldbach remain OPEN.

No external analytic theorem is used positively in this provisional; all new positive claims are elementary exact algebra/counting from hostile-certified project inputs.

## 7. Post-provisional comparison with G678 / Route334 / Route341

Only after `PROVISIONAL.md` was frozen read-only (SHA-256 `97156b2bb9e97ceaa79cdbc6bdff7a1aa3309024a1380067808f028d6a43575a`) did I read `outputs/G678/RESULT.md`, Route334 and Route341.

The blind provisional independently agrees with the candidate component deletion:

- same full common-prime primary factor;
- same strict cofactor after stripping all repeated common-prime powers;
- same fixed-power tail mechanism;
- same `ARK^2` positive ledger;
- same no-sign-reuse restriction;
- same conclusion that only the large-excess component is deleted and low-excess M1 remains open.

G678 provides a sharper way to organize the moment that removes the provisional `g^{o(1)}` factor altogether. This strengthening is independently checked below.

For a squarefree integer `q`, define directly on all integers

\[
h_q(n):=\prod_{\substack{p\mid q\\p\mid n}}
p^{\max(v_p(n)-1,0)}.
\tag{7.1}
\]

On the live M1 pair, because `g=(q_1,Delta)`,

\[
h_{q_1}(\Delta)=E_g(\Delta).
\tag{7.2}
\]

Fix `0<theta<1` and put `f_q(n)=h_q(n)^theta`. Its divisor-increment coefficients are multiplicative and nonnegative, with

\[
a_q(p)=0,
\qquad
a_q(p^v)=p^{\theta(v-1)}-p^{\theta(v-2)}\quad(v\ge2)
\]
for `p|q`, and zero increments outside `q`. Hence

\[
\sum_{n\le X}f_q(n)
\le X\prod_{p\mid q}
\left(1+\sum_{v\ge2}\frac{a_q(p^v)}{p^v}\right).
\tag{7.3}
\]

The local tail is

\[
\sum_{v\ge2}\frac{a_q(p^v)}{p^v}
=
\frac{p^\theta-1}{p^2}
\frac1{1-p^{\theta-1}}
\ll_\theta p^{-2+\theta}.
\tag{7.4}
\]

Since `theta<1`,

\[
\sum_p p^{-2+\theta}<\infty.
\]

Therefore the Euler product is bounded by an absolute constant `C_theta` **independent of the squarefree modulus q**:

\[
\boxed{
\sum_{n\le X}h_q(n)^\theta\le C_\theta X.
}
\tag{7.5}
\]

Markov gives

\[
\boxed{
\#\{n\le X:h_q(n)>Y\}
\ll_\theta XY^{-\theta}
}
\tag{7.6}
\]

uniformly in every squarefree q, with no `q^{o(1)}` factor.

For fixed row `j_1`, the modulus `q_1` is fixed and `Delta=j_2-j_1` ranges over an interval of length `O(K)`. Thus there are `O(KY^{-theta})` bad `j_2`; summing the K possible first rows gives

\[
O(K^2Y^{-\theta})
\]
bad ordered pairs. Restoring the exact positive mean-square ledger yields

\[
\boxed{
\mathcal M_{h>Y}\ll ARK^2Y^{-\theta}N^{o(1)}.
}
\tag{7.7}
\]

This is stronger than the provisional formulation only in the uniform constant; the fixed-power conclusion is identical.

With `Y=K^eta`,

\[
\boxed{
\mathcal M_{h>K^\eta}
\ll ARK^{2-\eta\theta}N^{o(1)}.
}
\tag{7.8}
\]

After deletion, the remaining common determinant/modulus primary factor is

\[
gh_{q_1}(\Delta)\le K^{\eta+o(1)},
\]
while

\[
D_*=D/(g h_{q_1}(\Delta))
\]
is strictly coprime to `q_1q_2b_1b_2`.

### Comparison verdict

- G678 component deletion: **independently reproduced**.
- Route334 candidate algebra: **PASS** under strict-blind duplicate.
- G683 additionally confirms the sharper modulus-uniform constant in the moment bound by the convergent `p^{-2+theta}` Euler product.
- Route341's maintained statement that M1 remains the low-excess signed determinant-relative centered semiprime covariance is unchanged.
- G678 contains additional Ramanujan-expansion and current-theorem no-match work; G683 does not need those extras for the assigned component-deletion proof.
- Whole M1 and Goldbach remain OPEN.

## 8. Finalization evidence

- Strict-blind provisional SHA-256: 97156b2bb9e97ceaa79cdbc6bdff7a1aa3309024a1380067808f028d6a43575a and provisional remains read-only.
- Final RESULT SHA-256: $sha.
- RESULT was hashed after the last content edit and frozen read-only.
- RESULT.sha256 records the same digest.
- UTF-8/replacement/NUL/TODO/trailing-whitespace and git diff --check -- outputs/G683 checks passed; PENDING occurrences in RESULT are descriptive prose about candidate status, not placeholders.
- Secret scan over outputs/G683/** returned zero findings.
- All G683-owned writes are under outputs/G683/.
- No Lean/lake and no push/reset/rebase/clean were run.

## 9. Durable completion

`child-complete` succeeded directly for `goldbach-g683-260831`.

Verified completion payload:

- durable task status: `completed`;
- completion ref: `outputs/G683/RESULT.md#sha256=5f72b96ec28467e5fa8bffd342514daa4083c678c084a0bca0663e489d81262f`;
- generation: `0`;
- protocol revision: `1`;
- legacy task state: `COMPLETED`.
