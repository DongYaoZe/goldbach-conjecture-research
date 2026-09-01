# G757 TRACE — hostile audit of G738 M1 determinant-local Ramanujan Gram and tail deletion

Date: 2026-09-01
Durable child: `goldbach-g757-260901`
Logical session: `s_8eb216cec1a43d6838919c23`
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`

## 0. Protocol and scope

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G757.md` first. G757 is an adversarial audit of frozen G738. Only `outputs/G757` is writable. Fixed adversarial even `N` throughout; no target averaging. No Lean/lake. No push. Physical Möbius signs and one-count structure are retained and are not reused after a positive norm.

The G738 `RESULT.md` hash was independently checked against its frozen `RESULT.sha256`; both give

`21D599EC4CFD706E3FC5E9E79F8F9111F3F0A5C0AAF2AD074B4DE365C611B334`.

Read the following frozen/project evidence directly:

- G738 task, RESULT, TRACE, source manifest and checker;
- G662 for the exact unit-normalized local factors;
- G678 and Route343 for the valuation repair and separated determinant cofactor;
- Route304 for the exact common-`u`/common-`k` selector;
- G710 for the pre-determinant two-circle equations;
- G563/G607 where needed for the fixed-power M1 scale and `K=N^{kappa+o(1)}`, `kappa>0` on compact strict cells.

No external theorem is used positively in G757, so no new external primary-source theorem is promoted.

## 1. Local factor audit

Re-derived the local factor for two affine forms `F_i(k)=B_i+q_i k` under the certified unit conditions.

- If `p|q_1q_2`, the relevant slope-local one-form normalization makes the two-form correlation factor exactly `1`.
- If `p` divides neither slope and `p|D=q_2B_1-q_1B_2`, the two roots coincide, producing `p/(p-1)`.
- If `p` divides neither slope nor `D`, the roots are distinct, producing `1-1/(p-1)^2`.

Thus G738's local factor is correct.

For `p` away from the slopes, checked directly

`1+c_p(D)/(p-1)^2`

gives these two cases. Multiplicativity gives the squarefree Ramanujan expansion.

For the separated cofactor, `D/D_*` is supported only on slope primes. Since every Ramanujan modulus in the expansion is coprime to `q_1q_2`, multiplication by `D/D_*` is a unit modulo `r`; therefore `c_r(D)=c_r(D_*)`. This independently proves `S(D;q_1q_2)=S(D_*;q_1q_2)`.

## 2. Candidate main audit

G738 is careful to call

`lambda_1 conjugate(lambda_2)(S-1)`

a candidate/necessary local main rather than a proved physical covariance asymptotic.

The implication is valid under the stated hypothesis: if the uncentered two-point theorem has main `lambda_1 conjugate(lambda_2) S` and the scalar centering uses those same one-point profiles, the independent `r=1` contribution is removed and the remaining formal main is `lambda_1 conjugate(lambda_2)(S-1)`.

No additional physical asymptotic follows from local factors alone. Audit classification: conditional theorem-design main only.

## 3. All-mode Gram derivation

For squarefree `r>1`, put

`r0=(r,N0)`, `r1=r/r0`.

Because `r` is squarefree, `(r0,r1)=1`. Because `(q_j,N0)=1`, every prime in `r0` is automatically coprime to every `q_j`. Then

- `c_{r0}(N0(j2-j1))=phi(r0)`;
- `(r1,N0)=1`, hence `c_{r1}(N0(j2-j1))=c_{r1}(j2-j1)`;
- the coprimality mask factors as `1_(r1,q_j1)=1 1_(r1,q_j2)=1`.

Opening `c_{r1}` and summing the row pair produces

`1/[phi(r0)phi(r1)^2] * sum_h^* |sum_j A_j 1_(r1,q_j)=1 e_{r1}(-hj)|^2`.

This proves the full all-mode PSD identity.

Important hostile guardrail: it is a theorem on the full factorized row square. Large-separation, gcd/excess and overlap masks are pair masks and do not preserve PSD in general. Therefore they must be removed/restored only through their separately certified support bounds. G738 states this caveat; G757 keeps it explicit.

The `r1=1` case is a genuine untwisted positive target-divisor mode and is not a source of oscillation.

## 4. Independent finite Gram diagnostic

Ran an independent Python diagnostic, not G738's checker. It included `N0` with several small prime factors so that `r0>1` and `r1=1` modes actually occur.

Result:

- local prime/Ramanujan identity: PASS;
- 60 randomized truncated all-mode Gram cases: PASS;
- maximum floating discrepancy about `4.83e-13`;
- pre-determinant factorization: PASS.

These finite checks are diagnostics only; the proofs are algebraic.

## 5. Tail proof audit

G738's weighted moment is

`T_theta=sum r^theta |c_r(D)|/phi(r)^2`.

The Euler product split is correct. The generic-prime product converges for `theta<1`. At determinant primes, with `alpha=1-theta`,

`log T_theta << 1 + sum_{p|D} p^{-alpha}`.

The elementary split

`sum_{p|D} p^{-alpha} <= Y + Y^{-alpha} log(3|D|)/log 2`

is sufficient. Choosing `Y=(log(3|D|))^{1/(1+alpha)}` gives `o(log|D|)`, hence `T_theta=N^{o(1)}` for polynomial-size legal determinants.

Thus the pointwise tail after `L` is `L^{-theta}N^{o(1)}`.

Checked the scale conversion directly against G607: on compact strict M1 cells `K=N^{kappa+o(1)}` with fixed `kappa>0`, so `N^{o(1)}=K^{o(1)}`. Therefore `L=K^rho` gives a genuine fixed `K`-power in the **formal candidate-main tail**.

## 6. Hostile bookkeeping failure

This is the main new finding.

G738 has two different remainder conventions in its narrative:

1. the full-candidate convention from its earlier discussion,
   `R_det = physical - M_full`;
2. the later small-mode convention,
   `R_L = physical - C_L`.

Let

`M_full=C_L+T_L`,

where `T_L` is the large-`r` candidate tail.

Then

`R_L = physical-C_L = R_det+T_L`.

Therefore

`physical=C_L+R_L`

exactly. The expression

`C_L+T_L+R_L`

equals `physical+T_L`, not `physical`.

An exact rational diagnostic in `checker.py` chooses a nonzero truncated Ramanujan tail and verifies precisely this mismatch.

This does not falsify the tail bound. It falsifies only the claim that the tail is a third independent physical component while the remainder is still defined as `physical-C_L`.

Two legal repairs:

- Two-piece architecture: keep `R_L=physical-C_L`; then physical=`C_L+R_L` and no separate tail is needed.
- Three-piece architecture: define `R_full=physical-(C_L+T_L)`; then physical=`C_L+T_L+R_full`.

Quantitatively these architectures differ only by the already-small `T_L`, but the exact identity must be correct before any theorem is claimed.

## 7. Pre-determinant counterterm audit

Directly from the definition

`c_r(x)=sum_{h mod r}^* e_r(hx)`,

with `x=q_2b_1-q_1b_2`, one gets

`c_r(q_2b_1-q_1b_2)=sum_h^* e_r(hq_2b_1)e_r(-hq_1b_2)`.

This identity is exact before either physical equation is imposed. On the simultaneous physical support it reduces to `c_r(N0 Delta)`.

Thus the small-mode local bias can be represented before post-determinant flatness. This is an interface identity only; it creates no estimate by itself.

## 8. Correct successor theorem

Let `X` be the complete low-excess pre-determinant state and

`E_i(X)=a0 b_i-q_i r0-N0`.

For `L=K^rho`, define the exact aggregate remainder by summing

`mu(q1)mu(q2) W_X 1_{E1=0}1_{E2=0}`

times

`beta^circ(b1) conjugate(beta^circ(b2)) - C_L(q1,q2;b1,b2)`.

A new theorem must prove this complete aggregate is

`<< AR K^(2-delta_R) N^{o(1)}`

for some fixed `delta_R>0`, uniformly on compact strict M1 cells and fixed adversarial target `N`.

The complementary explicit small-mode counterterm aggregate must separately satisfy

`<< AR K^(2-delta_M) N^{o(1)}`.

These two bounds give the exact two-piece physical decomposition. A theorem may instead use the full candidate main plus `R_full`, in which case the large tail is legitimately a third small component.

Neither new theorem is proved here.

## 9. Final audit classification

PASS:
- determinant-local factors;
- separated `D_*` invariance;
- all-mode full-square PSD identity;
- weighted Ramanujan tail estimate;
- pre-determinant factorization.

PASS only conditionally:
- `lambda_1 conjugate(lambda_2)(S-1)` as the physical candidate main, conditional on a future compatible prime-product asymptotic.

FAIL / correction required:
- treating `small main + R_L + tail` as an exact three-piece decomposition when `R_L=physical-C_L`.

OPEN:
- small-mode affine Möbius Fourier/BDH main theorem;
- exact pre-determinant four-structure remainder theorem;
- low-excess M1 core;
- M1;
- binary Goldbach.
