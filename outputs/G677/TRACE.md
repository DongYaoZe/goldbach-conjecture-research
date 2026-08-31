# G677 TRACE

Date: 2026-08-31
Durable child: `goldbach-g677-260831`
Logical session: `s_8482986602d0465e19f98838`

## Task and protocol

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G677.md`. Bound the new durable Goal session to `goldbach-g677-260831`. All writes are confined to `outputs/G677`. No Lean/lake command was run. No push was performed.

Task objective: control or sharpen the H4 exceptional short-`v` finite main while retaining the exact finite `v` sum, target-sharing state, repaired `r_g=1/2` branch, material `tau` kernel, endpoints and gcd masks. No continuous third `v` residue may be manufactured.

## Source hashes

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- G677 task: `3237ae21e1afc3685a7d42ba0900e57e2c5f5db1a97dd0b5d3797e95ec31c09b`
- Route261: `799db30e92ec56584904115084e312bbe330a7183305c6d9eae002d7911c8426`
- Route278: `38e4d89bea102da4ed496c7a4a9b89406ee570a193298c2a1eb09937998b312a`
- Route279: `6f1a88dfaf51df7e77e266726d46306a42236dd3f77ba430709cf36a7e1277dc`
- Route288: `cbaca321fa4f357f70b7760badd6e92d9220435c775ac978ef9b03caf30cda89`
- Route303: `10796c83044e52dfa91f70e966692242e80f1bd3a3306e3f4c3c44257bed0ec5`
- Route326: `c7a2af0eec1a258f5303c278f8f6f4dd34a7a4739999321e4502f260906922c9`
- Route328: `5391dbd1cf5bf5180c34b6327fa654642dfe9c2f4aa3a0c1693f870630d14bd4`
- Guo exceptional primary TeX: `698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`
- KMT linnik primary TeX: `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`
- KMT main-theorem primary TeX: `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`
- post-freeze G669 RESULT: `a677a78017743c07c16bbd397085483549c28b67a892d84366fccc980a806c80`
- earlier candidate G661 RESULT: `f82c49e3fe55e15ce3ab6bb332e4997102592e65e63a5f470787ba448822e216`

## Read/derivation chronology

1. Read protocol/task and Wave29 manifest.
2. Located current H4 exceptional frontier and read hostile-certified Routes261, 278, 279, 288, 303, 326 plus maintained Route328 and relevant hostile audits G596/G610/G630/G638/G639/G666.
3. Candidate G661 was read during context gathering before the independent provisional. Therefore G677 does not claim blindness relative to G661.
4. Directly read KMT/Guo primary TeX for the exceptional-character facts used in the inherited anatomy.
5. Independently derived the target-sharing gcd compression `t_h=(B,C/h)`, primitive slope `a_h=B/t_h`, and physical-sign identity `mu(hv)mu(g_h)=mu(v)mu(t_h)`.
6. Derived the natural `r_g=1/2` factor-transfer geometry and the parity obstruction to a same-character physical involution.
7. Derived the elementary affine divisor bound giving a sufficient deterministic few-state deletion criterion.
8. Froze `INDEPENDENT_PROVISIONAL.md`, SHA-256 `5e11a3e09cafc2227399f18e601f791164889ce1968b5ea7a2ad50da979992da`, before opening sibling G669.
9. Opened G669; its blind result agrees with the finite-entire short-`v` rule and no generic finite-Euler / `r_g` deletion. It does not contain the new G677 `t_h` sign compression.
10. Grouped the exact first-residue finite main by `w=vn`, retaining the split-dependent physical weight in a finite divisor coefficient.
11. Wrote and ran `check_g677.py`.

## Independent algebra notes

For squarefree `u=hv`, `h=(u,rad C)`, `(v,C)=1`,

`g=(Bhv,C)=(Bh,C)`.

Since `h|C` and `h|Bh`, `h|g`. On nonzero primitive support `g` is squarefree. Put `g=h t`; then `(h,t)=1` and

`t=(Bh,C)/h=(B,C/h)`.

Thus `a_h=Bh/g=B/t`, and

`mu(hv)mu(g)=mu(h)mu(v)mu(h)mu(t)=mu(v)mu(t)`.

This is coefficientwise exact and removes the apparent target-sharing Möbius sign.

For the natural even-conductor mixed row with `B` odd, `v2(C)=nu`, toggling `h -> 2h` gives `g -> 2g`, the same primitive slope, and `c -> c/2`. The product-preserving physical change requires the opposite long variable to change by a factor 2. This leaves the full-conductor unit layer, and the original two outer Möbius signs flip together, preserving their product.

## Deterministic bound derivation

Uniformly in real `tau`, `|P_1^(tau)(M)|<=tau(M) log M`. Also

`tau(m)<=2 sum_{d<=sqrt(m)} 1_{d|m}`.

For `M=c-an>0`, each congruence `an=c (mod d)` has at most `Y(a,d)/d+1` solutions. Using `(a,d)=sum_{e|a,e|d} phi(e)` gives

`sum_{d<=D}(a,d)/d <= (1+log D) tau(a)`.

Therefore

`sum_n tau(c-an) <= 2Y tau(a)(1+log c)+2sqrt(c)`.

This produces the sufficient few-state criterion recorded in RESULT. The full short branch lacks a hostile-certified fixed-log bound for the combined row count and `tau(a)` ledger, so no arbitrary-log whole-branch claim is made.

## Exact finite-main regrouping

After a legal first projector exceptional extraction, the affine residual for fixed `h` is

`M_h(v,n)=C/(h t_h) - (B/t_h) v n`.

Set `w=vn`. The character product, affine endpoint and gcd mask depend only on `w`; the split-dependent physical localizers do not. They are retained in

`D_sh(h,w)=sum_{v|w, v physical short} mu(v)mu(w/v) W(hv,w/v;h t_h)`.

This gives RESULT equation (5.7). It is a finite/localized divisor-coefficient theorem interface, not a completed `(mu*mu)` replacement and not a third pole.

## Diagnostics

`python outputs/G677/check_g677.py`:

```text
compression PASS 126258
2-adic transfer PASS 3618
divisor bound diagnostics PASS 5491
```

The checks are diagnostic only.

## Final classification

- finite short transform entire: proved elementary;
- exact `t_h` compression and sign cancellation: proved exact;
- direct few-state criterion: proved sufficient, not uniformly triggered;
- exact finite-main `w` compression: proved algebraic interface;
- physical `r_g=1/2` factor-transfer cancellation: refuted as a universal mechanism;
- arbitrary-log whole short branch: open;
- H4: open;
- Goldbach: open.
## Final artifact hash

- `RESULT.md` SHA-256: `a344f8271477abfb95e24c90709f5a4f8665db312e4592f2ad017f2057cda871`

