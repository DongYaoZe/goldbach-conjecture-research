# G871 TRACE

Date: 2026-09-01
Session: `s_ecc1db8a7540f9c02044a5df`
Durable child: `goldbach-g871-260901`

## T1 — assignment and protocol

Read `tasks/G871.md` and `00_RESEARCH_PROTOCOL.md`. Scope: only `outputs/G871`. No Lean/lake, no push, no destructive git operations. Fixed adversarial even target throughout. Goal: attack G828's exact fixed-modulus centered semiprime variance without replacing centering by premature positive moments.

## T2 — durable binding and dependency gate

Started Goal-mode durable session and bound `goldbach-g871-260901`.

Hash checks at the dependency gate:

- G828: `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9`, valid;
- G518: `afa23892a58a1f3564aba62e181463fb923769eb2c41f0492b62183188d572cd`, valid;
- G679: `db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3`, valid;
- G824, unfinished at dispatch, had become hash-valid by this gate: `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`; eligible only from this point;
- G830 still had no `RESULT.sha256`; not used positively.

G423 had no frozen RESULT hash and is not used as a dependency. Its cached primary-source text files were read directly as literature sources.

## T3 — exact G828 target

Frozen G828 gives

`V_d = sum_r^* |F_d(r)-T_d/phi(d)|^2`

and

`V_d = phi(d)^(-1) sum_{chi != chi0} |P1(chi)P2(chi)|^2`.

Hard M2 scale: `P^2=dH`, `P=d^(beta+o(1))`, `4/7<beta<7/12`, `H=d^(2beta-1+o(1))`.

## T4 — keep centering exact

Define integer semiprime coefficient

`c_n = sum_{p1 p2=n} b1(p1)b2(p2)`.

Then exactly

`E_d = sum_{n1 == n2 mod d} c_n1 conjugate(c_n2)`

and

`V_d = E_d - |T_d|^2/phi(d)`.

Since product length is `P^2=dH`, write

`E_d = C_0 + sum_{0<|k|<<H} C_k`,
`C_k=sum_n c_{n+kd} conjugate(c_n)`.

Important hostile correction: the literal `k=0` diagonal cannot be called a lower bound for `V_d`, because the centered subtraction is larger at power scale and the nonzero shifts reconstruct it.

## T5 — new exact cross-diagonal floor

For prime supports contained in an interval of diameter `<d`, let

`M_i=sum_p b_i(p)` and `S_12=sum_p b1(p) conjugate(b2(p))`.

Character orthogonality gives

`sum_{chi != chi0} P1(chi) conjugate(P2(chi)) = phi(d) S_12 - M_1 conjugate(M_2)`.

Cauchy across the nonprincipal characters gives

`V_d >= phi(d)/(phi(d)-1) * |S_12 - M_1 conjugate(M_2)/phi(d)|^2`.

No external theorem. Positivity is used only after exact nonprincipal centering.

For symmetric `b1=b2=b`, bounded nondegenerate smooth prime weights give `sum |b(p)|^2 ~ P/log P` while the principal correction is smaller by `P/d`. Hence `V_d >> P^2/log^2 P`.

Conclusion: for a uniform class containing symmetric overlapping cells, `B>2` is impossible. This is the precise diagonal saturation.

## T6 — principal/off-diagonal scale

For unit prime indicators:

`T_d ~ P^2/log^2 P`,
so `|T_d|^2/phi(d) ~ P^2 H/log^4 P`.

Frozen G679 supplies `C_0=sum |c_n|^2 << P^2/log^2 P` for normalized smooth prime weights.

Thus the nonzero shifts must reproduce a principal term polynomially larger than the literal diagonal. An error `P^2 L^-B` is relative precision `L^(4-B)/H` against that principal scale. Since `H=d^(1/7..1/6+o(1))`, this is fixed-power relative precision.

This explains why positive shiftwise bounds, an ambient fixed-modulus large sieve on the length `P^2=dH` semiprime sequence, or independent prime fourth moments do not solve the centered problem.

## T7 — one-character criterion

From the nonnegative character decomposition,

`V_d >= phi(d)^(-1)|P1(chi)P2(chi)|^2`

for each nonprincipal chi. If both prime sums were near full prime mass on one character, the variance would be `>= P^2 H/log^4 P`, violating any fixed logarithmic target. This is only a criterion; no existence of such a character is claimed.

## T8 — primary-source comparisons

### ACZ 1996

Current ScienceDirect record checked 2026-09-01:
A. Ayyad, T. Cochrane, Z. Zheng, JNT 59 (1996), 398–413, DOI `10.1006/jnth.1996.0105`.
Their fixed-prime-modulus interval theorem gives fourth nonprincipal character moment `<< B^2 log^2 p`, i.e. diagonal-scale multiplicative energy for dense intervals. It does not attach to prime-supported weights.

### Friedlander–Kurlberg–Shparlinski 2008

Primary cached text `outputs/G423/sources/products_residue2008.txt` and current International Press PDF checked. Theorem 1 states averaged variance bounds

`R(x,M) << x^4(log x)^(-A)+M x^2`

and, for prime moduli,

`R_pi(x,M) << (M^(-1)x^4+M x^2)(log x)^(-2)`.

This is strong prime-product evidence but averages moduli. It is comparison-only because G871 is fixed adversarial `d`.

### Shparlinski short products

Primary cached `outputs/G423/sources/shparlinski_short_products2019.txt`, Lemma 5.1: prime quadruple product congruence count is `<=x^(2+o(1))(x^2/m+1)`. At `x=P,m=d`, this is `P^(2+o(1))(H+1)`, exactly too large for the centered target if used unsigned.

No correction/withdrawal affecting the audited published sources was found in the current source check.

## T9 — G824 chronology comparison

Because G824 became hash-valid before the dependency gate, read its frozen result. It supplies a literal joint Bettin–Chandee insertion but the top shell remains power-supercritical. It does not prove the G871 fixed-level variance theorem. G830 remains excluded.

## T10 — finite diagnostic

Computed exact unweighted prime-cell variances for prime moduli near the lower M2 exponent. Samples:

- q=1009, P=53: `V/(P^2/log^2P)=1.26`;
- q=2003, P=80: `1.28`;
- q=5003, P=135: `1.55`;
- q=10007, P=202: `1.43`;
- q=20011, P=301: `1.59`;
- q=50021, P=511: `1.63`.

These are diagnostic only. They are consistent with, but do not prove, diagonal-scale `B=2` behavior.

## T11 — final mathematical classification before validation

Proved:
- exact centered energy and shift forms;
- exact cross-diagonal lower floor;
- symmetric `P^2/log^2 P` saturation under stated physical smooth-weight hypotheses;
- `B>2` impossibility for a uniform class containing those cells;
- fixed-power relative-precision requirement for the off-diagonal aggregate;
- single-character obstruction criterion.

Not proved:
- any uniform fixed-modulus `0<B<=2` upper bound for every hard squarefree `d`;
- existence of a bad character causing a counterexample;
- M2 closure.

Goldbach remains OPEN.

## T12 — validation/completion

Final hash, freeze, scope, secret-scan and durable completion evidence will be appended after validation. `RESULT.md` will not be modified after it is frozen.


## T12 — final freeze and pre-completion validation

Final frozen `RESULT.md` SHA-256:

`ae8f22996dfd319eecba0112e9af8375a708650240287583456b1856e283025b`

`RESULT.sha256` records the same digest and `RESULT.md` is read-only.

Pre-completion validation performed after the mathematical result was finalized:

- `python outputs/G871/CHECKER.py`: `ALL_G871_DIAGNOSTICS_PASSED`;
- UTF-8 hygiene: PASS for `RESULT.md`, `TRACE.md`, `CHECKER.py`;
- scoped `git diff --check -- outputs/G871 tasks/G871.md`: clean;
- child-owned writes remain under `outputs/G871`;
- secret scan on `outputs/G871/**`: no findings;
- no Lean/lake; no push/reset/rebase/clean.

The frozen `RESULT.md` is not modified after this point.


## T13 — durable completion

`lws child-complete goldbach-g871-260901` succeeded:

- durable task status: `completed`;
- completion ref: `sha256:ae8f22996dfd319eecba0112e9af8375a708650240287583456b1856e283025b`;
- generation: `0`;
- protocol revision: `1`;
- legacy task state: `COMPLETED`.

The frozen RESULT hash remained unchanged through durable completion.
