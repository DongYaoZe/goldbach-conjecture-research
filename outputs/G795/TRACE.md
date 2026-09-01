# G795 TRACE

Date: 2026-09-01
Durable child: `goldbach-g795-260901`
Logical session: `s_c423fd04b8b42aded09ece63`

## Scope

Task: `tasks/G795.md`, SHA-256 `85e2193167ee1bcb604a272593e073c5122f90d76a13dd921815e4128fbcdd25`.
Protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
Fixed adversarial even N; no target averaging; no Lean/lake; no push.

## Frozen project inputs

- G718 RESULT: `56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485`.
- G742 RESULT: `3ff988ffa98bf1aad33df3ae9681fd67f508c527c6bfdc4e32dcaac5d4b3461e`.
- G789 RESULT: `989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c`.
- G790 RESULT: `4ee11afaf8e32be75be4e90ef379b7c6d5e5e794e209e9534aae6189651ca252`.
- G791 RESULT: `f122fe5ec4fa21cbfa57915a46a20974c6ef50e68126e166c63e656264c3e453`.
- G794 RESULT: `b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45`.

## Primary source comparison

Direct local primary TeX:
`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`
SHA-256 `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`.
Author/title read directly: Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*. The theorem labeled `BCimprovement` is used only for an exponent/interface comparison.

## Exact derivation

Start from G790
`K_r(u)=mu(r) sum_{d|r} phi(r/d)^(-1) e_d(inv(r/d) inv(u))`,
with `u=s p1 p2 inv(Nh)`.
Set `v=r/d`. Since `(v,d)=1`, each phase is exactly
`e_d(Nh inv(s p1 p2 v))`,
which is G718's pre-Poisson primitive-projector state `r=vd`.

Keeping `(h,s)=1`, exact finite Fourier transform gives
`d * 1_{k=As mod d} * c_s(k)`, with `A=N inv(s p1 p2 v)`.
Hence
`d | N-vk p1p2`.
Set `j=vk`; then
`d | N-jp1p2` and `Hk/(ds)=Hj/q` because `q=svd`.

Let `g=(s,k)`, `w=s/g`. Then
`c_s(k)/phi(s)=mu(w)/phi(w)`,
`G=(q,j)=vg`, `R0=q/G=wd`, and the coefficient becomes exactly
`mu(r)c_s(k)/(s phi(s) phi(v)) = mu(R0)/G * mu(v)v/(w phi(v)phi(w))`,
which is G718 (718.18).
Thus G790 plus faithful masked h-Poisson returns exactly to the G718 state measure, not merely the same congruence.

## Wright exponent audit

Direct orientation uses the favorable scale model
`A=H=Q^(2beta-1)`, `M=P^2=Q^(2beta)`, `Nw=Q^(1-rho)`, `R=Q^rho`.
The third Wright bracket term, including the outer `R^(1/4)`, has relative exponent
`E3=rho/4+(beta-1)/10`.
Paying G794's missing H factor leaves
`D3=(21beta-11)/10+rho/4 >= 1/10`.

Under an optimistic additive-reciprocity swap use
`M=Q`, `Nw=P^2=Q^(2beta)`, `A=H`, `R=1`.
The five bracket exponents are
`-beta/4`, `beta/4-1/4`, `(3-8beta)/20`, `-1/20`, `3beta/4-1/2`.
Their maximum is exactly `-1/20` on `4/7<=beta<=7/12`, so after paying H the residual is at least `13/140`.
These are scoped no-go comparisons, not lower bounds for the signed packet.

## Checker

`outputs/G795/CHECKER.py` independently checks:
- G790 divisor phase = G718 v-state phase;
- exact masked Fourier identity;
- incidence and localizer scale;
- exact G718 state-weight recovery;
- Wright direct deficit >= Q^(1/10);
- Wright swapped deficit >= Q^(13/140);
- Ramanujan collapse.
Finite tests are diagnostic only.

## Stable classification

G790's local reciprocal theorem remains valid, but retaining h coherence sends the packet exactly back to G718/G789/G791. No new easier collar appears. Wright's current fixed-factor trilinear Kloosterman-fraction theorem genuinely matches a clean reciprocal kernel but has insufficient exponent. The nonredundant successor is a sign-preserving coherent transfer from the G791 hard collar to the strong all-modulus bilinear complete-Kloosterman endpoint before positive block/modulus splitting.

M2 remains OPEN. Binary Goldbach remains OPEN.

## Final freeze / validation evidence

Pre-freeze checker: `ALL_G795_DIAGNOSTICS_PASSED`.
Text hygiene: PASS for RESULT/TRACE/CHECKER.
Scoped `git diff --check`: PASS.
Secret scan on `outputs/G795/**`: no findings.
Frozen RESULT SHA-256:
`5083b371379eb495c50f812d4589d5f67a5e1673adb84d090c9aa593aa438c6c`.
RESULT read-only flag verified true. No RESULT edit occurred after freeze.
