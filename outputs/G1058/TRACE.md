# G1058 TRACE

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g1058-260901`
Logical session: `s_9bb48dfb2b62cdef379eefe6`

## Task

`tasks/G1058.md`: high-risk wildcard attack restricted to Route429 canonical branches S/R. Any claimed saving must pay the complete restoration ledger and no sign may be reused after positivity.

Task SHA-256 at read time:

```text
f537885185d22b5a23cf99ef2e43c16931656a5193bef7df173ef267fe5a395a  tasks/G1058.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
```

## Durable-session chronology

1. Started Local Shell logical session `s_9bb48dfb2b62cdef379eefe6` in Goal mode for G1058.
2. Started plan `8178138921744bd1a97afb9cc23006a7` with four steps: evidence gate; S/R attack; theorem/obstruction audit; write/validate/freeze.
3. Bound LWS durable child:

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g1058-260901 --session-id s_9bb48dfb2b62cdef379eefe6
goldbach-g1058-260901 session=s_9bb48dfb2b62cdef379eefe6
```

The Local Shell connector did not expose a separate active-run id after `session_manage`; calls therefore used the returned logical session id for plan state and `session_run_id=null` at the transport layer.

## Evidence gate

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G1058.md`;
- current maintained frontier `synthesis/PARENT_ROUTE_433_wave37_maintained_frontier.md`;
- historical `outputs/G429/RESULT.md` only to disambiguate old Route429 naming;
- frozen canonical integration `outputs/G998/RESULT.md`;
- frozen branch/results `G867`, `G868`, `G933`, `G988`, `G989`, `G991`, `G994`, `G995`, `G997`.

The following hashes were independently recomputed and matched their sidecars; every RESULT was read-only:

```text
352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0  G867
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  G868
4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4  G933
71ee1613382e21f6ed8d342ea3d8e34402b3bea0b084286adc79a6fbed18c537  G988
70012bf79d47e9884c82a76a104b039a2ebe963fc5f77b1c084bb1812aff21a9  G989
65d2bc0322b2183c2f1270d1f8ef530160fb28a55b24a57277213c174505df87  G991
783e936ae429ceeb8bb10c8819b1532579c010d58e9c1391612f436864212a46  G994
9f34fe4618a5d7c56cd799dcb37a4f9f7e8357145f12a0a705e5f3eaffa0452b  G995
7b3629fe37d7ad0a76563761ada3c984edf2a558e96ce7ddea845a529f34e6e7  G997
cac75cb25b500228f6503886922cbafc28f091dd9f37771cf8567312510919c0  G998
```

Contemporaneous sibling status was checked explicitly:

```text
G1049  missing
G1050  missing
G1051  missing
G1052  CHECKER.py only
G1053  missing
G1054  missing
G1055  fs_extract.txt only
G1056  missing
G1057  missing
```

No unfinished sibling mathematical conclusion was used.

## Exploration 1 — check whether the actual h-vector contains a free centering

Read the exact G867/G868 large-divisor packet around `a_h` and the collision proof. The frozen theorem treats `a_h` as an arbitrary normalized physical coefficient with inherited mask; no mean-zero property is certified. Therefore a factorable-vector R proof cannot legally claim a free `sum_h a_h=0` saving.

Status: negative structural check; no theorem promoted.

## Exploration 2 — off-diagonal nonzero-frame recentering

Starting from frozen G991:

- for distinct levels `D_1,D_2`, common-modulus pullback to `M=[D_1,D_2]` has exact complete cross-Parseval zero;
- the physical `p_2` sample consists of nonzero unit residues `x_p=bar p mod M`.

Inserted the exact decomposition of the weighted sample indicator into:

```text
uniform measure on all M-1 nonzero additive residues
+ zero-mass punctured centered sampler.
```

Because the complete cross sum is zero, the uniform nonzero-frame term equals exactly the negative zero-frequency product. This produced RESULT equation (1058.3).

Status: `proved_lemma` by finite-group algebra.

## Exploration 3 — restore the rank-one correction

Used frozen normalized physical norms:

```text
|W_12| <= ||b_2,D1||_2 ||b_2,D2||_2 << P/log P * L^O(1)
|A_D(0)| << H P/log P * L^O(1)
```

and proved elementarily on a dyadic box:

```text
sum_{D1,D2~X} 1/[D1,D2] << log X.
```

Proof used `1/[m,n]=(m,n)/(mn)` and

```text
(m,n) <= sum_{q|m,q|n} q,
# {n~X:q|n} <= 2X/q.
```

Hence total rank energy is

```text
<< H^2 P^3/(log P)^3 * L^O(1).
```

Compared with frozen G991 critical energy

```text
E_crit ~ X^3 H P/log P,
X=Q L^O(1), P^2=QH,
```

the ratio is

```text
H^2/Q^2 * L^O(1)=Q^(2 eta-2+o(1)), 1/7<eta<1/6.
```

After the global p2 Cauchy, the linear ratio is `H/Q * L^O(1)`.

Status: `proved_lemma` + proved fixed-power component deletion. All fixed logarithmic restoration is paid by the fixed Q-power margin.

## Exploration 4 — cross-frequency gcd localization

For `D_1=ga`, `D_2=gb`, `M=gab`, examined the exact G991 common-lcm frequency

```text
k = b h p_1^{-1} - a h' p_1'^{-1} (mod M).
```

Modulo `a`, the second term vanishes and the first is a unit by the inherited masks; hence `(k,a)=1`. Symmetrically `(k,b)=1`. Therefore

```text
(k,M) | g.
```

This shows any numerator-gcd modulus reduction can only use the shared level gcd, not the coprime level parts.

Status: `proved_lemma`; no direct logarithmic saving claimed.

## Exploration 5 — common S/R block coordinate

Compared the new off-diagonal punctured-frame identity to frozen G989's diagonal nonzero-frame decomposition. They are diagonal/off-diagonal blocks of the same natural centered sampling Gram construction.

Important limitation recorded: exact coordinate unification does not imply theorem equivalence. Diagonal and off-diagonal block bounds are algebraically independent absent new arithmetic input.

Status: exact conceptual reduction; no closure claimed.

## Exploration 6 — black-box endpoint combination

Used only frozen project endpoint scales as a no-go comparison:

- G988 scalar Korolev-first restoration: `Q^2 H L^{-2+o(1)}` after physical Route125;
- G868/G991 Parseval-first critical scale: `Q^2 L^O(1)`.

A geometric-mean/Hölder combination with positive scalar weight `theta` retains `H^theta=Q^(eta theta)`, which dominates every fixed logarithm. At `theta=0` there is no signed saving.

This is not a theorem that all possible interpolations fail; it is a rigorous no-go for arguments that only combine the two existing numerical endpoint bounds without a new joint arithmetic estimate.

Status: exact scale obstruction.

## External literature discipline

No new external theorem is used positively in the G1058 promoted proof. The new results use only frozen/hash-valid project theorems plus elementary algebra/summation.

Frozen G988's Korolev statement is referenced only as an already-certified endpoint in a negative/no-free-combination comparison. G1058 therefore performed no new literature import and made no new current-source theorem claim.

## Diagnostics

Wrote `outputs/G1058/CHECKER.py` and ran:

```text
python outputs/G1058/CHECKER.py
```

Recorded output:

```text
eta=1/7: rank/critical energy = Q^(-12/7), linear = Q^(-6/7)
eta=1/6: rank/critical energy = Q^(-5/3), linear = Q^(-5/6)
finite punctured-centering identity: PASS
cross-frequency gcd localization: PASS
reciprocal-lcm dyadic sanity: PASS
G1058_CHECKER_PASS
```

The finite common-lcm example uses `D_1=15`, `D_2=21`, `M=105` with unit material/prime samples. It checks complete cross-Parseval zero and the punctured-centering decomposition numerically. Diagnostics are not used as proof.

## Final mathematical classification

New proved content:

1. exact cross-level punctured-frame centering identity;
2. global reciprocal-lcm summation bound sufficient for restoration;
3. fixed-power deletion of the cross-level zero-mode/rank-one correction;
4. exact cross-frequency gcd localization `(k,M)|(D_1,D_2)`;
5. sharper S successor containing only pure punctured-centered hard covariance;
6. exact endpoint-only interpolation no-go.

Open:

- S punctured signed hard covariance theorem;
- R punctured fixed-level physical-vector restriction theorem;
- coefficient-uniform six-cycle theorem of frozen G994;
- M2 deletion;
- binary Goldbach.

No Lean/lake. No push. No target averaging. No sign reused after positivity.

## Pre-freeze validation

Final pre-freeze checks:

- `python outputs/G1058/CHECKER.py`: `G1058_CHECKER_PASS`;
- strict UTF-8 / no NUL / no replacement characters: pass;
- no trailing whitespace in `RESULT.md`, `TRACE.md`, `CHECKER.py`: pass;
- exact-line display-math delimiter count in RESULT: 40 open / 40 close;
- scoped `git status --short --untracked-files=all -- outputs/G1058`: only the three G1058-owned files;
- `git diff --check -- outputs/G1058`: clean;
- Local Shell `secret_scan` on `outputs/G1058/**`: zero findings;
- hostile reread of frozen G991 (991.20)--(991.23) confirmed the literal common-lcm phase and unit-mask hypotheses used in the new gcd-localization lemma.

The next action hashes and freezes `RESULT.md`; no RESULT edit is permitted afterward.

