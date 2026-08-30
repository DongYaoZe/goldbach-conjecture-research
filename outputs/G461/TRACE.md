# G461 TRACE — constructive M1 nonresonant sqrt-K-gap attack

Date: 2026-08-30
Durable child: `goldbach-g461-260830`
Logical session: `s_544cbf028704793a481b0ce2`

## 0. Protocol / isolation

Task decoded from `tasks/G461.md` and followed literally:

- fixed adversarial even `N` throughout;
- Route197 used only as a target description;
- independently reconstructed the exact M1 root geometry from certified project routes;
- did not read `outputs/G454/RESULT.md`, `outputs/G454/TRACE.md`, `outputs/G460/RESULT.md`, or `outputs/G460/TRACE.md`;
- adjacent task packets were read only to delimit the active frontier;
- no Lean/lake;
- no push;
- deliberate project writes only under `outputs/G461`.

The task file contains an unusual UTF-8/BOM plus CR encoding and was decoded with a local byte read; its SHA-256 is recorded below.

## 1. Source snapshot

SHA-256 values at the start of drafting:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G461.md`: `6194f5ae860c11764c413a2731b5761198c22ab3332df3dd2475b20e582cb612`
- Route125: `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`
- Route156: `6063f27aadf8689e874076f247881931bfc2f5903516e69e480faec722eda0bb`
- Route162: `f59e827ce58928b8c8f1cd55132967beeeed5d185db73386baaccd4cc1757a5d`
- Route197: `67f8233bf0c0ea50c63ae5534d83f5f082e2b4664d3e9475a222ea4b7ea50ba2`
- Route199: `7af92dfb76684e5f24aa2352db5c2e5591d3771b65fdfe41ebc188d897ad6d06`
- Montgomery–Vaughan 1973 primary PDF: `720058876b871e8d1fef22acb285550a227ae9e3b1bedaa042f6d62f3299e8b9`
- extracted primary pp.1–4 text: `c758ee5695932a381b2ffc9b5c150289a1e5263a4bc723cf38ba58e954f94028`

A temporary rendering of the first primary page was visually inspected under `outputs/G461/_tmp` and removed before the final scope gate.

## 2. Independent geometry reconstruction

From Route162 M1:

\[
u=p t_1t_2,
\quad
4/7<\beta<7/12,
\quad
m_-=2-3\beta\le\tau\le m_+=4\beta-2.
\]

Write

\[
P=N^\tau,
\quad T_i=N^{\sigma_i},
\quad \sigma_1\ge\sigma_2,
\quad \sigma_1+\sigma_2=\beta-\tau.
\]

Tiny-prime cap:

\[
\sigma_i\le a=3\beta-3/2.
\]

From Route125 at the primitive squarefree root:

\[
q\asymp Q=N^{1/2},
\qquad
H=M/Q=N^{\beta-1/2},
\]

and the phase is

\[
e_q(Nh\overline{p t_1t_2}).
\]

Define

\[
K=H/T_2=PT_1/Q.
\]

Then

\[
\log_NK=\tau+\sigma_1-1/2
\le\tau-m_-+o(1).
\]

At `tau=m_+`,

\[
\log_NK\le7\beta-4<1/12.
\]

Thus `sqrt(K)<N^(1/24)` with fixed margin at the hostile top, independently recovering the Route197 target-scale statement.

Also

\[
HT_2<Q
\]

because

\[
\log_N(HT_2)
=\beta-1/2+\sigma_2
\le4\beta-2<1/2.
\]

## 3. Exact collision check

For one fixed `q`, if

\[
h_1\overline{t_{2,1}}
\equiv
h_2\overline{t_{2,2}}\pmod q,
\]

then

\[
q\mid h_1t_{2,2}-h_2t_{2,1}.
\]

The product-length condition `HT_2<q` with dyadic margin forces equality over the integers. Distinct prime `t_{2,1},t_{2,2}` then force each `t_2` to divide its paired `h`. After the prescribed resonance removal `t_2|h`, no cross-`t_2` collision remains. Same-`t_2` equality forces same `h`.

Conclusion:

\[
(h,t_2)\mapsto h\overline{t_2}\pmod q
\]

is injective on the exact nonresonant packet.

This was also finite-checked in a toy prime-modulus example `q=101`, `H={1,2,3}`, `t_2 in {5,7}`; all six nonresonant residues were distinct.

## 4. Centered product-residue derivation

Set

\[
X=PT_1=QK,
\qquad Y=HT_2.
\]

Define the product-residue count `A_q(a)` and its reduced-residue mean. The exact identity is

\[
A_q=\overline A_q+\Delta_q.
\]

Substitution into the reciprocal phase gives a Ramanujan principal plus a centered term.

For squarefree primitive `q`,

\[
c_q(Nh\overline{t_2})=\mu(q).
\]

Therefore the outer `mu(q)` does not cancel the principal; it squares it. But the principal is small:

\[
Q\cdot(X/Q)\cdot HT_2=QH^2.
\]

After the Route125 `H^{-1}` prefactor this is `QH=M=N^beta`, a fixed-power saving.

Hence only

\[
\mathcal D_{nr}
=\sum_q\mu(q)\sum_a\Delta_q(a)B_q(a)
\]

is live.

A direct toy computation at `q=101` verified the exact identity

`original = Ramanujan principal + centered part`

to floating precision (`~2e-15` discrepancy).

## 5. Product-residue energy

Character orthogonality gives

\[
\sum_a|\Delta_q(a)|^2
=\phi(q)^{-1}
\sum_{\chi\ne\chi_0}|C(\chi)|^2,
\]

where

\[
C(\chi)=\sum_{pt_1} \alpha_p\beta_{t_1}\chi(pt_1).
\]

The required large-sieve benchmark is the standard arithmetic/multiplicative form derived from Montgomery–Vaughan's large sieve. The primary 1973 paper was read from the cached PDF/text and Theorem 1, equation (1.4), was visually verified.

After conductor decomposition of all characters in the dyadic `q~Q` family,

\[
V_A
\ll (Q+X/Q)\|c\|_2^2N^{o(1)}.
\]

Since `X=QK`, `K<<Q`, and the product convolution coefficient has divisor-bounded multiplicity,

\[
V_A\ll QX N^{o(1)}.
\]

No sign of `mu(q)` is used here.

## 6. Frequency energy

For

\[
B_q(a)
=\sum_{h,t_2}^{nr}\gamma_{h,t_2}
 e_q(Nh\overline{a t_2}),
\]

inversion maps reduced residues to reduced residues. Enlarge the outer reduced-residue sum to all residues. By the nonresonant injection, the additive frequencies are distinct, hence exact additive orthogonality yields

\[
\sum_a|B_q(a)|^2\ll qY N^{o(1)}.
\]

Summing `q~Q` gives

\[
V_B\ll Q^2Y N^{o(1)}.
\]

This estimate is purely algebraic/orthogonality once collision rigidity is proved.

## 7. Critical centered Cauchy benchmark

Cauchy gives

\[
|\mathcal D_{nr}|
\ll (QX)^{1/2}(Q^2Y)^{1/2}N^{o(1)}.
\]

Using

\[
XY=(QK)(HT_2)=QH^2,
\]

one gets

\[
\boxed{\mathcal D_{nr}\ll Q^2H N^{o(1)}=QM N^{o(1)}.}
\]

On the actual live gap `K>=1`, this is exactly `sqrt(K)` better than the Route197 target-description benchmark `QM sqrt(K)`. If `K=N^{-delta}` with fixed `delta>0`, the Route197 benchmark is already power-saving after the Poisson prefactor and should be retained instead.

This is the main positive finding of G461.

But `H^{-1}Q^2H=Q^2=N`, so no fixed-power deletion follows. A power saving or sufficient arbitrary logarithmic saving beyond this critical covariance remains necessary.

## 8. Prime-density log check

On cells where `P,T_1,T_2` are all positive powers, the optimistic prime counts give three reciprocal logarithms before taking energies. Cauchy retains only their square root, about `L^{-3/2}`.

The Route125 lifted weight carries a macroscopic one-log factor. Thus the optimistic critical estimate still does not robustly become `o(N/L)` after complete restoration. Cells with a subpower tiny prime are weaker still.

No log-only deletion is promoted.

## 9. Signed-q route

The principal is signless after `mu(q)c_q=1`. The centered covariance retains the physical `mu(q)`.

Any route performing

\[
\sum_q\mu(q)(\cdots)
\to
\sum_q|\cdots|
\]

before improving the critical covariance loses the remaining signed structure.

Ordinary Mertens/zero-free-region cancellation does not directly apply because the reciprocal residue object itself changes with the modulus `q`.

Conclusion: a signed `q` theorem must be joint in modulus and residue incidence.

## 10. Additive reciprocity route

For `m=pt_1t_2`, exact reciprocity gives

\[
e_q(Nh\overline m)
=e_m(-Nh\overline q)e(Nh/(qm)).
\]

Since `N/(qm)~1/H`, the smooth factor only modifies the `h` weight.

The new modulus is `m~M` and the `q` interval has length `Q=M/H`. Generic completion modulo `m` therefore has dual length

\[
m/Q=H.
\]

Hence reciprocity recreates the material-frequency scale instead of shrinking it. It also turns the physical modulus Möbius sign into an incomplete Möbius inverse sum modulo the composite three-prime `m`.

No audited theorem used here supplies the required joint saving in that formulation.

## 11. Four-variable character route

Multiplicative Fourier inversion gives

\[
e_q(Nh\overline{pt_1t_2})
=\phi(q)^{-1}
\sum_\chi\tau(\chi)\overline\chi(Nh)\chi(pt_1t_2).
\]

The principal character is the already separated Ramanujan term.

The exact nonresonant condition couples `(h,t_2)`. For a benchmark one may add back the already removed resonant packet, whose treatment is separate, and examine the factorized full moment

\[
\mu(q)\phi(q)^{-1}\sum_{\chi\ne\chi_0}
\tau(\chi)\overline\chi(N)
H_{\bar\chi}P_\chi T_{1,\chi}T_{2,\chi}.
\]

For each physical length `L<Q`, the fourth moment may be viewed as a second moment of a convolution of length `L^2`; the standard large sieve gives

\[
\sum_{q,\chi}|F_L(\chi)|^4
\ll Q^2L^2N^{o(1)}.
\]

Hölder over the four factors, together with `|tau(chi)|<=Q^(1/2)N^o` and `phi(q)~Q`, gives exactly

\[
Q^2H=QM
\]

again.

Therefore separate character moments do not pass the critical wall. A useful character theorem must keep the Gauss phase and the signed `q`-average jointly.

## 12. Short quotient interpretation

Since `X=QK`, every product lift has

\[
pt_1=a+kq,
\qquad |k|\ll K.
\]

Thus `K` is the physical occupancy count of quotient slots above one modulus-sized residue window.

Centering removes the deterministic mean occupancy. The remaining theorem target is cancellation between the fluctuations of this short semiprime quotient family and the inverse-frequency test `B_q(a)`.

This explains why improving either positive energy separately is not the right next problem.

## 13. New theorem target

For fixed-power live cells with `K>1`, it is enough to prove

\[
\left|
\sum_{q\sim Q}\mu(q)
\sum_{a^*}\Delta_q(a)B_q(a)
\right|
\ll
Q^2H K^{-\eta}N^{o(1)}
\]

for any fixed `eta>0`.

For subpower/boundary `K`, an arbitrary-log version

\[
\ll_A Q^2H L^{-A}
\]

is the appropriate target.

Equivalent formulations:

- signed centered product-residue covariance;
- joint Gauss-character moment before Hölder;
- post-reciprocity signed Möbius inverse sum retaining the full `h` family.

## 14. Status classification

- M1 exponent/K ledger: proved algebraically from certified geometry;
- nonresonant injection: proved lemma;
- centered decomposition/principal deletion: proved lemma;
- `V_B` frequency energy: proved by injection + additive orthogonality;
- `V_A` product variance and fourth-moment benchmarks: literature-dependent on the standard large sieve, primary source independently inspected;
- critical `QM` centered bound: proved from those inputs;
- fixed-power M1 deletion: not obtained;
- centered covariance theorem with any beyond-critical saving: open;
- fixed `N`: preserved throughout;
- complete nonresonant `h` family: preserved throughout;
- Goldbach conjecture: OPEN.

## 15. Shared-source stability before freeze

A final hash recheck found no concurrent drift in the main shared inputs:

- Route125: `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`
- Route162: `f59e827ce58928b8c8f1cd55132967beeeed5d185db73386baaccd4cc1757a5d`
- Route197: `67f8233bf0c0ea50c63ae5534d83f5f082e2b4664d3e9475a222ea4b7ea50ba2`
- Route199: `7af92dfb76684e5f24aa2352db5c2e5591d3771b65fdfe41ebc188d897ad6d06`

## 16. Freeze record

The final `RESULT.md` was frozen read-only before durable completion.

- frozen RESULT SHA-256: `ee9eb02945c0b8d10572b4890ff6ec0cf2fd51e6a52158c5b4ff3a6346b89e56`
- frozen RESULT size: 17,383 bytes
- temporary `_tmp` primary-page render removed before the final scope gate
- final output directory intended to contain exactly `RESULT.md` and `TRACE.md`

Final mechanical gates before durable completion:

- output directory contains exactly `RESULT.md` and `TRACE.md`;
- `RESULT.md` remains read-only;
- zero trailing whitespace in both files;
- scoped `git status --porcelain -- outputs/G461` shows only the two child-owned untracked files;
- scoped `git diff --check -- outputs/G461` returned exit code 0;
- secret scan over `outputs/G461/*.md` returned zero findings;
- final TRACE SHA-256 after recording these gates: computed immediately after this write and stored in the durable session/plan state.
