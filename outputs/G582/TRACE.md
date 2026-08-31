# G582 TRACE — direct I30 far-difference double-Kloosterman attack

Date: 2026-08-31

## Task / scope

Read `tasks/G582.md` and `00_RESEARCH_PROTOCOL.md`. G582 is not blind. Route241 is accepted as certified; G569 is treated as candidate guidance only. The analytic completion is independently rederived. Fixed adversarial even target throughout. Only `outputs/G582` is written. No Lean/lake and no push.

Durable child: `goldbach-g582-260831`.

## T1 — starting geometry

Route241 certifies deletion for cross gcd `G>=P^(1/6+eps)`, leaving the small-cross-gcd wall. The assigned candidate G569 hard sector further has internal gcd at most `P^(1/8+o)` and far product difference greater than `P^(3/4-eta)`.

The transformed Type-II coefficient arrays are fixed in the physical transformed modulus, divisor bounded, and no physical Mobius/kappa sign survives the positive second moment.

## T2 — rederived reciprocity / Poisson

For `n1=ga`, `n2=gb`, `(a,b)=1`, `L=gab`, direct additive reciprocity gives

`e_C(A/n1bar) conj(e_C(A/n2bar)) = archimedean scalar * e_L(A(a-b) Cbar)`.

The scalar is smooth at power scale. Poisson on reduced residue classes modulo `L` gives the exact Fourier bridge

`sum_C Psi(C/P)e_L(B Cbar) = (P/L) sum_k Psihat(kP/L) S(B,k;L)`.

Thus `k` has length `L/P`. At primitive cross gcd `g=1`, `L=ab~P^2`, so `k~P`.

CRT gives

`S(A(a-b),k;ab)=S(-A,k*bbar;a)S(A,k*abar;b)`.

The G582 checker independently checks the CRT identity on small coprime moduli and checks the exponent normalization exactly.

## T3 — natural scale

Uncompressed quadruple family `(l1,m1,l2,m2)` has power count `P^2`; material `k` count is `P`; double Weil is `P`; Poisson prefactor `P/(ab)` is `P^-1`. Natural positive scale is therefore `P^3`.

Target is `P^(11/4-delta)`, so only `P^(1/4+delta)` cross-coupled gain is missing.

## T4 — current Pascadi source

Primary TeX:
`outputs/G305/sources/pascadi/main.tex`
SHA-256 `89bbb2e677d13d8f1f8a0b6e5f3c95bbaaf9152bb67bb6f628a3d5927330425b`.

Current publication status was independently checked on 2026-08-31: GAFA publication date 2026-08-21.

Theorem `thm:MN-bilinear-forms-composite` is read directly. For fixed `c=ab~P^2`, the actual completed family has one singleton `B=A(a-b)` and one interval `k~P`. Granting primitive numerator and optimal balanced factorization `d=f=P`, take `M=P,N=1,c=P^2`. The theorem factor is `P^-1/6`; coefficient norms are `P^1/2`; total is `P^(7/3)`, worse than the direct fixed-c Weil `P^2` by `P^(1/3)`.

This sharpens the previous balanced-model calibration: once the lcm is fixed, the theorem does not see a balanced `(P,P)` argument box.

## T5 — current Blomer--Pascadi source

Primary TeX:
`literature/blomer_pascadi_2607.24311/main.tex`
SHA-256 `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

Current arXiv date checked: 2026-07-27.

For `M=P,N=1,c=P^2`, direct substitution in `thm:bilinear-forms-general` gives H-term exponents

`-1/16, -1/8, -1/15, -5/18, -1/15`.

The binding exponent is `-1/16`; with norm `P^1/2` and `c=P^2`, result is `P^(39/16)`, worse than fixed-c direct Weil by `P^(7/16)`.

The auxiliary Pólya-type theorem is also non-saving in this extreme unbalanced geometry because its `M^(1/2)/c^(1/4)` term becomes 1.

## T6 — fixed-a Pascadi modulus-average near-match

This was checked more carefully than the coarse “moving common divisor” objection.

Fix `a~P`; then every lcm `c=ab~P^2` has a genuinely fixed common divisor `q=a`. Pascadi's `cor:MN-bilinear-forms-avg-c` also allows `c`-dependent arrays dominated by fixed envelopes. Therefore the common-divisor condition itself is legal.

The obstruction is the moving singleton `B(c)=A(a-b) mod c`. The theorem charges the fixed envelope covering all positions used as `b` varies.

Even gifting a short `P`-length envelope, with `M=N=P`, `C=P^2`, `q=d=f=P`, the source RHS is `P^(23/6)` before the Poisson prefactor and `P^(17/6)` after `P/c`; fixed-a direct Weil is only `P^2`. Thus the current average theorem is quantitatively worse even under this favorable support gift. Uniformly in the actual allowed `A`, no `P`-length envelope is certified anyway.

## T7 — BRS / Kuznetsov

Primary TeX:
`outputs/G561/sources/brs/Inverses.tex`
SHA-256 `5685a5fcd90f180e36f7270f23b3e79213e73a6b3812ab9c92d488b0193e59f1`.

Theorem `thm:Triple Sum`:

`sum_{m~M,n~N} |sum_{c<=X} S(m,n;c)| << MNX + (MN)^(2/3) X^(7/6)` up to subpowers.

The normalized second-moment proposition and Kuznetsov Lemma `lem2a` were read directly. Arbitrary coefficients enter the frequency-side spectral large sieve. The modulus side is a full/smooth scalar interval; the printed theorem does not accept an arbitrary sparse modulus selector.

Fixing `d=a-b` transforms the hard family to

`S(Ad,k; b(b+d))`.

This fixes the Kloosterman integer argument but forces the sparse quadratic level `c=b(b+d)`. Enlarging this oscillatory sparse level set to all `c~P^2` is not a legitimate positive upper-bound operation. Hence BRS is a structural near-match, not an attachment.

Assing--Blomer--Li `thm-dr` was also checked from local primary TeX. Its Kuznetsov/progression slots are independently organized and do not accept the same algebraically linked quadratic level/factorization array without a new transformation.

## T8 — Cauchy / reciprocity order tests

- Scaling `S(m,n;c)=S(mr,n rbar;c)` can move an opposite-factor inverse between the two Kloosterman arguments but cannot eliminate both cross inverses.
- Weil on one Kloosterman factor destroys the cross-coupling before a second theorem can use it.
- Positive Cauchy before any coupled gain restores complete Kloosterman energy and the `P^3` scale.
- Fourier completion in `k` reverses the Poisson bridge and returns the reciprocal phase; it is not a new independent family.

No claim of mathematical impossibility is made; these are exact interface failures of the tested routes.

## T9 — sharpened target

Set `d=a-b`, so `a=b+d` and `c=b(b+d)`. The full unnormalized `(d,b,k)` Weil scale is `P^4`; Poisson contributes `P^-1`, giving `P^3`.

A sufficient new theorem is an L1 `(d,k)` estimate for the uncompressed factorization sum with RHS `P^(15/4-delta)`. After the Poisson factor it gives `P^(11/4-delta)`.

Full square-root cancellation in the `b` direction would make each fixed `(d,k)` inner sum `P^(3/2+o)` instead of `P^(2+o)`, giving final `P^(5/2+o)`, which has `P^-1/4` room relative to `P^(11/4)`.

Thus only more than one quarter of a P-power gain in the sparse quadratic level/factorization direction is required.

## T10 — source/project hashes

- Route241 `c0d047075cf4aee4b0636087eeff1372b9d23a456d3ff62f4377d450e1799fa5`
- G569 RESULT `14c5077898b937a5e4cbc6d6aeae97803836c35382ff5975b5a32f8c72886ad4`
- G540 RESULT `aa1a95b687769acc90007365f3aacc940e1fbf61ad9a5e3aa519690a96b4a1f8`
- G541 RESULT `4f5fe009b95e990a4eabbf45b996125c73be4d52df1820d1131d4c267e32c510`
- Pascadi primary `89bbb2e677d13d8f1f8a0b6e5f3c95bbaaf9152bb67bb6f628a3d5927330425b`
- Blomer--Pascadi primary `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`
- BRS primary `5685a5fcd90f180e36f7270f23b3e79213e73a6b3812ab9c92d488b0193e59f1`
- Assing--Blomer--Li primary `5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`

## T11 — classification before freeze

- New far-core fixed-power deletion: none.
- Exact completion / CRT identities: proved algebra and finite diagnostic checks.
- Fixed-c theorem exponents: source-dependent exact substitutions.
- Sparse quadratic level theorem: open successor target.
- Goldbach: OPEN.

## Freeze checkpoint

RESULT.md frozen after validation. SHA-256: $hash. Sidecar: RESULT.sha256. RESULT will not be modified after this point.

