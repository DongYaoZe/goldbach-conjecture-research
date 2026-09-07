# G994 TRACE

Date: 2026-09-01
Durable child: `goldbach-g994-260901`
Logical session: `s_816756a574056bc8af5d5c78`

## T00 — task / protocol / durable binding

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G994.md` before substantive work.
- Task is not STRICT BLIND.
- Exact durable id discovered from LWS registry: `goldbach-g994-260901`.
- First bind attempt appended unsupported `--json`; current LWS CLI rejected that option. No research file was modified.
- Re-ran the actual CLI form without `--json`; binding succeeded to `s_816756a574056bc8af5d5c78`.
- No Lean/lake and no push.

## T01 — frozen dependency gate

Read and hash-checked:

- G933 RESULT: `4C47A5B181067E17E8DE53CBEBBED2C3B3E620B4E98ED84ADF952902CF725AF4`;
- G935 RESULT: `36DC6B386A97D7F48AF3612BE56A996730C7E6A9F02EA40F7D989709311C14A2`;
- G878 RESULT: `4E578F8C328948D680F18EE08266AEF2AB5AE68C5F1651456721A4B5070704F1`;
- G867 RESULT: `352A1A01714FC57095709F2E1A99622FB0FD12BDDC85979795307ADB23582BA0`;
- Route421 maintained frontier.

Sibling G989 had no RESULT, only checker artifacts; not used.

No external theorem is used positively, so no primary-source theorem attachment is required in this child.

## T02 — exact inverse-prime energy floor

For `S={p^{-1} mod d}` with `n=|S|`, `P<d` gives injectivity. Difference counts satisfy

`r(0)=n`, `sum_{t!=0} r(t)=n^2-n`.

Cauchy:

`sum_{t!=0} r(t)^2 >= (n^2-n)^2/(d-1)`.

Thus `E_+(S)>=n^2+(n^2-n)^2/(d-1)`.

At `n~P/L`, `P^2=dH`, off/diagonal floor is `n^2/d~H/L^2`, polynomially large. Decision: inverse-prime set is not low-energy in a near-Sidon sense.

## T03 — weighted autocorrelation floor

For injective frequencies `u` and complex `c_u`, define

`C(k)=sum_{u-v=k} c_u conj(c_v)`, `E=C(0)`, `T=sum c_u`.

Exact sum over differences: `sum_k C(k)=|T|^2`.

Hence by Cauchy

`sum_{k!=0}|C(k)|^2 >= ||T|^2-E|^2/(d-1)`.

This identifies the only way actual physical coefficients can beat the set floor: real cancellation in their coherent total. Support thinness alone cannot.

## T04 — flat support versus G933.21

On full flat injective `U={h p^{-1}}`,

`m~HP/L`, `E=m`, `C=r_U`.

Universal floor: off energy `>=m^4/d` at scale.

G933 full-second-log sufficient target: `d m^2/(n L^4)`.

Ratio:

`m^2 n L^4/d^2 ~ H^2 P^3 L/d^2 = P^7 L/d^4 = d^(7 beta-4) L`.

Endpoint power exponents: `0`, `1/12`. So strict M2 is polynomially impossible for a coefficient-blind set-energy theorem.

## T05 — exact matrix coordinate

Rows `S={p2^{-1}}`, columns `U={C_d h p1^{-1}}`.

`K(s,u)=e_d(us)`.

For physical column vector `c_u=a_h b_1(p_1)`:

`M_d=||Kc||_2^2`, `E_d=||c||_2^2`.

Thus `||K||_op^2 << d/L^2` is sufficient for G933's full second sampled log.

Centered matrix `G=K^*K-nI` has off-diagonal `muhat(u-v)` and `D_d=c^*Gc`.

## T06 — moment-order barrier

Let `R=KK^*`, `n` rows, `m` columns. `tr R=nm`. For every integer `r>=1`, power-mean gives

`tr R^r >= n m^r`.

For r=2, even a diagonal-scale upper `tr R^2 << n m^2 L^C` yields only

`lambda_max <= m n^(1/2) L^(C/2)`.

Relative power to `d/L^2`: `(7/2) beta-2`, endpoint `0..1/24`. Therefore additive energy / Schatten-4 is moment-order insufficient.

## T07 — minimal sufficient moment

Assume `tr R^r << n m^r L^C`. Then

`lambda_max <= m n^(1/r)L^(C/r)`.

Power ratio to d: `d^((3+1/r) beta-2)`.

Condition `(3+1/r) beta<2`.

- r=2: only beta<4/7, fails strict M2.
- r=3: exponent `(10/3)beta-2`, endpoints `-2/21`, `-1/18`; succeeds with fixed-power room.

Therefore r=3 is the minimal integer moment sufficient uniformly on the full strict M2 strip.

## T08 — exact six-cycle target

With `F_U(t)=sum_u e_d(ut)`,

`tr R^3=sum_{s1,s2,s3 in S} F_U(s1-s2)F_U(s2-s3)F_U(s3-s1)`.

Expanded phase:

`s1(u1-u3)+s2(u2-u1)+s3(u3-u2)`.

This is the exact 3-row/3-column inverse-prime/material-prime six-cycle successor theorem.

Singular tail at threshold d/L^2 under the sixth-moment theorem has power `10 beta-6`, endpoints `-2/7,-1/6`, hence eventually zero large singular values.

## T09 — marginal inverse-prime large spectrum

Centered sampling Fourier:

`sum_{k!=0}|muhat(k)|^2=dn-n^2`.

Fourth moment:

`sum_{k!=0}|muhat(k)|^4=d E_+(S)-n^4`.

Cauchy floor:

`>= (dn-n^2)^2/(d-1) ~ d n^2`.

Thus even an optimal fourth-moment upper gives only `# {|muhat|>=T sqrt(n)} << d/T^4` up to logs, which is no sparsity at T=1. Decision: marginal additive large spectrum is the wrong object; joint matrix six-cycle is required.

## T10 — diagnostics

Created `outputs/G994/CHECKER.py` and ran it into `CHECKER.txt`.

Current headline:

`G994_CHECKER_PASS`.

Exact exponent checks:

- `7 beta-4`: `0 .. 1/12`;
- `(7/2) beta-2`: `0 .. 1/24`;
- `(10/3) beta-2`: `-2/21 .. -1/18`;
- `10 beta-6`: `-2/7 .. -1/6`.

Finite exact checks validate difference-energy floors, centered inverse-prime Parseval/L4 identities, and tiny matrix moment floors.

Separate exploratory pure-Python matrices (not used as proof):

- d=10007, P=199, H=3, n=33, m=99: actual top `KK*` eigenvalue approx 221.47 versus d/log(P)^2 approx 357.15; Schatten-4 proxy was above target.
- d=50021, P=531, H=5, n=79, m=395: actual top eigenvalue approx 792.44 versus target approx 1270.45; Schatten-4 proxy again above target.

These finite computations are diagnostic only.

## T11 — final classification

Promoted:

- inverse-prime energy floor: proved exact;
- weighted difference-energy floor: proved exact;
- coefficient-blind G933.21 support-energy route: refuted;
- exact partial Fourier matrix coordinate: proved exact;
- Schatten-4 moment-order insufficiency: proved exact scale obstruction;
- general moment criterion and minimal r=3: proved exact;
- sixth-moment theorem itself: OPEN;
- M2/Goldbach: OPEN.

Next terminal phase: write source manifest, run checker/whitespace/scope/secret checks, freeze RESULT read-only, write RESULT.sha256, durable-complete, close Goal/session. RESULT is not modified after freeze.


## T12 — terminal pre-freeze validation

- Re-ran `CHECKER.py`: `G994_CHECKER_PASS`.
- `SOURCE_MANIFEST.txt`: 7 entries, all live SHA-256 values matched.
- UTF-8/control validation passed after normalizing `CHECKER.txt`; an earlier PowerShell `Tee-Object` had written that diagnostic file as UTF-16LE. No mathematical file was affected.
- Scoped `git status --short --untracked-files=all -- outputs/G994` showed only G994-owned files.
- Full-status G994-labelled paths were likewise only under `outputs/G994`.
- `git diff --check -- outputs/G994`: clean.
- Secret scan over `outputs/G994/**`: zero findings.

The next action freezes `RESULT.md` read-only and writes `RESULT.sha256`. `RESULT.md` is not edited after that action.


## T13 — frozen result checkpoint

`RESULT.md` was frozen read-only after final validation.

- frozen SHA-256: `783E936AE429CEEB8BB10C8819B1532579C010D58E9C1391612F436864212A46`;
- `RESULT.sha256` records the same digest;
- immediate post-freeze rehash matched exactly;
- post-freeze checker: `G994_CHECKER_PASS`;
- post-freeze `git diff --check -- outputs/G994`: clean;
- post-freeze scope status contains only G994-owned files;
- post-freeze secret scan: zero findings.

No edit to `RESULT.md` occurred after freeze. Durable child completion follows.


## T14 — durable completion

Executed from the LWS repository:

`python -m lws child-complete goldbach-g994-260901 --completion-ref sha256:783E936AE429CEEB8BB10C8819B1532579C010D58E9C1391612F436864212A46:outputs/G994/RESULT.md --json`

Returned:

- `child_task_id`: `goldbach-g994-260901`;
- `durable_task_status`: `completed`;
- `legacy_task_state`: `COMPLETED`;
- `generation`: `0`;
- `protocol_revision`: `1`;
- completion ref matches the frozen RESULT SHA-256.

Goldbach remains OPEN.
