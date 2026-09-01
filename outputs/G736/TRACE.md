# G736 TRACE — simultaneous two-delta M1 transform

Date: 2026-09-01
Durable child: `goldbach-g736-260831`
Logical session: `s_43f1c095b9ac363ca721187c`
Write boundary: `outputs/G736/` only.

No Lean/lake. No push. Fixed adversarial even Goldbach target throughout. No target average used as a positive input.

## T00 — task/session setup

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G736.md`;
- `tasks/G736_PROMPT.txt`.

The task is not STRICT BLIND. Nevertheless no unfinished sibling RESULT/TRACE was used. Frozen project outputs were read as certified/frozen inputs; candidate Route364 was treated only as a candidate interface.

Started a new Local Shell logical session in Goal mode and bound

`goldbach-g736-260831 -> s_43f1c095b9ac363ca721187c`.

Goal: keep both physical delta constraints uncollapsed, retain `mu(q1),mu(q2),beta_K^circ(b1),conj(beta_K^circ(b2)` plus the common physical quotient/common-u structure, and test a genuine simultaneous circle/spectral transform for any fixed `K^-delta` gain on the low-excess M1 core.

## T01 — maintained M1 inputs

Read:

- hostile-certified Route289;
- hostile-certified Route304;
- hostile-certified Route343;
- candidate Route364;
- frozen G710 RESULT/TRACE;
- frozen G678 RESULT;
- frozen G694 RESULT;
- G563 strict-M1 scale/factor-size result.

Hashes recorded in RESULT provenance.

Maintained strict-M1 scales:

```text
Q=N^(1/2),
A=Q/K,
R=Q K^(-o(1)),
trivial centered scale = A R K^2 N^o(1).
```

The hostile-certified survivor retains large row separation, squarefree `q_i`, low shared gcd/huge lcm, own/cross unit conditions, no shared physical semiprime prime, both true centered semiprime coefficients, exterior `mu(q1)mu(q2)`, exact common-u/common-k one-count structure, and low excess

`g h_{q1}(Delta) <= K^(eta+o(1))`.

G563 supplies exact strict-M1 scale identities and bounds, in particular

```text
PT1 = QK,
P/K^2 >= N^(1/6+eta_P),
T1/K^2 >= N^(1/12+eta_T)
```

on compact strict cells.

## T02 — physical two-equation coordinate

On one reduced affine fibre write

```text
q_j=q0+a0 j,
B_j=B0+c0 j,
b_{j,k}=B_j+q_j k,
a0 B0-q0 c0=N0.
```

Introduce the common physical quotient

```text
r0=c0+a0 k.
```

Then the two original physical equations for two rows are exactly

```text
E_i = a0 b_i - q_i r0 - N0 = 0,  i=1,2.
```

Eliminating `r0` recovers the familiar determinant, but G736 deliberately does not eliminate it before the analytic transform.

`CHECKER.py` verifies thousands of finite instances of the two physical equations and the determinant recovery. This is diagnostic only.

## T03 — exact product of two Heath-Brown delta symbols

Read D. R. Heath-Brown, *A New Form of the Circle Method, and its Application to Quadratic Forms*, primary PDF/text directly.

Theorem 1 gives an exact one-dimensional delta-symbol identity

```text
delta(n)=c_C C^-2 sum_c sum_{h mod c}^* e_c(h n) H(c/C,n/C^2).
```

G736 uses two independent copies, one for `E1` and one for `E2`, with conjugation on the second exponential. This is an exact product identity; no claim is made that the source states a native two-dimensional theorem.

Before any positive norm, the transformed phase is

```text
a0(h1 b1/c1 - h2 b2/c2)
-r0(h1 q1/c1 - h2 q2/c2)
-N0(h1/c1-h2/c2),
```

so all four physical arithmetic structures remain live.

Status: literature-dependent exact identity + proved application.

## T04 — common-r0 Poisson creates a pre-determinant resonance surface

For fixed remaining variables, absorb all legal smooth factors in the `r0` variable into `W(r0/R)` and put

```text
theta = h1 q1/c1 - h2 q2/c2.
```

Poisson gives

```text
sum_r W(r/R)e(-r theta)
 = R sum_m hat W(R(m+theta)).
```

Smooth Fourier decay confines material modes to

```text
|m+theta| <= (log N)^B/R.
```

Clearing denominators gives the integer dual resonance coordinate

```text
nu = h1 q1 c2 - h2 q2 c1 + m c1 c2
```

and therefore

```text
|nu| << c1 c2 R^-1 (log N)^B.
```

At natural circle scales `c1,c2~Q` and `R~Q`, this is `|nu|<<Q K^o(1) log^B N`, although raw numerator expressions have size about `Q^2`.

This is a genuine codimension-one dual surface before determinant flatness.

Status: proved lemma from Poisson and smooth decay.

## T05 — favorable-coprime numerator counting

On the subpacket

```text
(q1 c2,c1)=1,
(q2 c1,c2)=1,
```

count primitive numerator pairs satisfying

```text
|h1 q1/c1-h2 q2/c2+m| <= H/R.
```

Fixing `h1` and the relevant nearest integer `m`, multiplication by `q2` permutes residues modulo `c2`, leaving `O(c2 H/R+1)` possible `h2` values. Hence

```text
Z(H) << c1 c2 H/R + c1+c2.
```

At `c1,c2,R~Q`, this is `O(QH)` instead of raw `O(Q^2)`.

`CHECKER.py` exhaustively/sampled 10,000 small favorable instances and found the normalized count below the proved envelope. Diagnostic only.

## T06 — exact off-shell reciprocal kernel

The resonance relation modulo the circle moduli gives

```text
h1 = nu inverse(q1 c2) mod c1,
h2 = -nu inverse(q2 c1) mod c2.
```

Set

```text
X_i = a0 b_i - N0.
```

The surviving non-r0 phase is therefore exactly

```text
e_{c1}(nu X1 inverse(q1 c2))
 e_{c2}(nu X2 inverse(q2 c1)).
```

This is the sharp G736 coordinate: two moving circle moduli, a short common resonance `nu`, two different physical numerators, and `q1,q2` inside inverses, while `mu(q1),mu(q2)` and both centered-semiprime weights are still present.

It is essential that this is an off-shell identity. Substituting `E_i=0` first returns to G710/Route364 detector flatness and is analytically too late.

Status: proved exact kernel identification.

## T07 — primary-source spectral interface audit

### Heath-Brown delta method

Positive use only for the exact delta-symbol identity. The source itself explicitly notes the difficulty of genuinely two-dimensional generating-function circle problems; it does not supply the four-structure M1 estimate.

### Bettin--Chandee

Directly read the primary TeX for *Trilinear forms with Kloosterman fractions*. Corollary 1 treats

```text
m1 n2 - m2 n1 = Delta
```

with arbitrary sequences in two variables and smooth derivative-controlled weights in the other two determinant slots. It is post-determinant and has two arithmetic slots too few for literal M1.

No positive use.

### Duke--Friedlander--Iwaniec 1997

Read primary PDF/text for *Bilinear forms with Kloosterman fractions*. Theorem H treats a two-array Hermitian reciprocal form with one common numerator pattern. G736's off-shell kernel has two independently moving circle moduli and two distinct numerator factors containing `q_i` reciprocally. No exact two-array reduction preserving all four structures was found.

No positive use.

### Blomer--Pascadi 2026

Read primary TeX for *Bilinear forms with Kloosterman sums via quadratic characters*. The balanced theorem treats one fixed modulus with two arbitrary coefficient arrays and gives a `c^-1/32+o(1)` saving at square-root length. The live G736 packet has two moving circle moduli, common short `nu`, and four arithmetic coefficient families. No source-legal direct attachment.

No positive use.

### Voronoi attempt

Opening the literal centered semiprime coefficient exposes a prime-times-prime polynomial. Neither that literal coefficient nor `mu(q)` is a GL(2) automorphic coefficient admitting the usual Voronoi formula. Vaughan/Heath-Brown decompositions can create Type-I/II arrays but do not by themselves provide a joint transform that keeps the remaining physical signs before a positive norm. No positive theorem claimed.

## T08 — exact critical scaling obstruction for separable L2 methods

Let

```text
B0=QK=PT1,
R=Q K^-o(1),
so B0=RK K^o(1).
```

Grant, optimistically:

1. square-root cancellation separately in each centered-semiprime `b` slot: combined relative `B0^-1`;
2. square-root cancellation separately in the two `q`/row sums of length `K`: combined relative `K^-1`;
3. the full codimension-one support saving from common-r0 Poisson: `R^-1`.

The product is

```text
B0^-1 K^-1 R^-1 = B0^-2 K^o(1).
```

But `B0^-2` is exactly the two-delta density in the independently unfolded `(b1,b2)` box. Thus this architecture only reconstructs the maintained physical trivial scale

```text
A R K^2 N^o(1),
```

with no extra `K^-delta`.

This is a scale identity for the stated separable architecture, not a lower bound for the true signed covariance and not a no-go theorem against genuinely joint spectral cancellation.

`CHECKER.py` verifies the exponent identities on six rational sample exponent states. Diagnostic only.

## T09 — theorem target after G736

The sharp successor theorem is the full low-excess dual packet after product delta expansion and common-r0 Poisson, with material range

```text
c1,c2~Q,
|nu|<<Q K^o(1),
```

and reciprocal phase

```text
e_{c1}(nu X1 inverse(q1 c2))
e_{c2}(nu X2 inverse(q2 c1)).
```

Need an aggregate estimate

```text
<< A R K^(2-delta) N^o(1)
```

for some fixed `delta>0`, before taking a positive norm in either Möbius or centered-semiprime family.

The needed theorem must beat the product of independent square-root estimates; equivalently it must exploit genuinely joint covariance across the two circle moduli/resonance and the four physical arithmetic slots, or find a further fixed-power support deletion.

No current audited primary theorem supplies this.

Verdict: exact structural sharpening and criticality certificate; no complete fixed-power M1 gain. M1 OPEN. Goldbach OPEN.

## T10 — diagnostic artifact

Created under owned scope only:

- `CHECKER.py`;
- `checker.txt`.

Current checker output:

```text
ALL G736 DIAGNOSTIC CHECKS PASSED
physical_two_delta_checks 4725
two_circle_phase_checks 5000
dual_congruence_checks 1706
near_resonance_count_cases 10000 max_ratio 0.946237
scale_exponent_checks 6
```

Finite checks are not asymptotic proofs.

## T11 — first-turn interruption / continuation

The first web turn completed the mathematical analysis, primary-source audit, `CHECKER.py`, and self-contained `RESULT.md`, but ended before the final repository protocol. It explicitly reported that durable completion had not yet occurred.

On user `continue`, this same logical session was resumed and the finalization steps below were performed. The mathematical verdict was already fixed before continuation: no complete `K^-delta` gain; new exact two-delta resonance/kernel coordinate; M1 and Goldbach open.

## T12 — provenance before freeze

Principal project hashes are recorded in RESULT Section 12. Primary-source copies preserved under `outputs/G736/sources/` include:

```text
1183E4E349E80E8E3C7E0A99DC13D4C234AB609C9FCF1B85A00F4DA8519D6814  heath_brown_circle.pdf
9B919E2D452BD3A4CD22DE57F5E630CF4A9BF139856DD57AB096A795A732DF38  heath_brown_circle.txt
6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E  bettin_chandee_1502.00769.tex
B56987587A54034EE441BB22FD95BE8EECEAADB6E67F299B2589447C5242EB32  duke_friedlander_iwaniec_1997.pdf
48B907B639471169D6142A3CA84E90B82A9EB18A5C961AB4F73C768F6B228BCC  duke_friedlander_iwaniec_1997.txt
77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400  blomer_pascadi_2607.24311_main.tex
```

No withdrawn/corrected theorem is used positively. Positive external input is limited to Heath-Brown's exact delta-symbol identity.

Final freeze/hash/scope/secret/durable-completion evidence follows after execution.

## T13 — freeze and pre-completion validation

Final pre-completion checks passed:

- `CHECKER.py`: PASS with the frozen diagnostic counts recorded above;
- RESULT/TRACE/checker text: UTF-8, zero replacement characters, zero trailing whitespace;
- scoped `git diff --check -- outputs/G736`: clean;
- scoped status: only the owned new `outputs/G736/` tree;
- secret scan over `outputs/G736/**`: zero findings;
- no Lean/lake; no push/reset/rebase/clean.

`RESULT.md` was then frozen read-only. Final SHA-256:

`c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8`

`RESULT.sha256` contains the same digest. RESULT is not modified after this checkpoint.

## T14 — durable completion

LWS durable completion succeeded for `goldbach-g736-260831` using completion reference

`sha256:c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8`.

Registry response: durable status `completed`, legacy state `COMPLETED`, generation `0`, protocol revision `1`. The frozen RESULT was not modified. M1 remains OPEN. Goldbach remains OPEN.
