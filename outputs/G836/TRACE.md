# G836 TRACE — ordinary C4 wildcard outside Salié/theta/reflection

Date: 2026-09-01
Task: `tasks/G836.md`
Logical session: `s_85419d22d6de56597681dd61`

## T01 — assignment and protocol

Read `tasks/G836.md` and `00_RESEARCH_PROTOCOL.md` before analysis. The task requests a genuinely different attack on the certified square-discriminant/two-Liouville H4 core and explicitly warns against merely repackaging the coherent theta/root mode.

Guardrails retained throughout:

- fixed adversarial even Goldbach target;
- no target averaging as a positive substitute;
- physical Möbius/kappa/root-number signs retained until a legal operation spends them;
- unfinished siblings are provisional only;
- no Lean/lake, no push;
- writes restricted to `outputs/G836`;
- finite computations diagnostic only;
- final RESULT freeze/hash/scope/secret/durable completion required.

## T02 — predecessor status

Checked the H4 genealogy and Batch 25 manifest. At assignment time G833/G834/G835 had no output directories, so none was used as certified input.

Frozen/hash-valid predecessors directly read:

- G647: exact physical tau-Plancherel four-Möbius packet and normalization;
- G685: C4 cross-gcd anatomy and primitive two-Liouville compression;
- G708: quadratic-root/square-discriminant factor switch;
- G715: hostile certification of that switch and split-form clarification;
- G729: reflection autocorrelation coordinate;
- G730: linked-AP/divisor-pair coordinate and reciprocal collapse;
- G731: current-literature no-attachment certificate;
- G780/G781: oriented theta and on-shell Salié square-class obstruction.

The explicit aim was to avoid relying analytically on G729/G780/G781 machinery.

## T03 — C4 algebra reopened before the discriminant switch

Start from G685's exact C4 anatomy

```text
E  = g p A
E' = g q B
n  = h q C
n' = h p D
```

with all inherited squarefree/coprimality masks, and define

```text
alpha = k g
beta  = a h
```

Frozen primitive support gives `gcd(alpha,beta)=1`.

Substitution into the two endpoint equations immediately yields

```text
alpha p A + beta q C = c2
alpha q B + beta p D = c2.
```

Subtracting gives

```text
alpha(qB-pA) + beta(pD-qC) = 0.
```

Coprimality forces

```text
s = (qB-pA)/beta = -(pD-qC)/alpha.
```

This reconstructs the physical increments and determinant exactly. The observation is elementary, but it changes the theorem interface: the hard packet is a pair of swapped coefficient representations of one fixed target.

## T04 — sign chronology

No positivity was taken. Expanding the physical four-Möbius sign through the C4 factors gives two copies of each of `g,h,p,q`, so those signs square out and leave

```text
mu(A) mu(C) * mu(B) mu(D).
```

This is exactly the G685 two-Liouville sign after using

```text
M          = p^2 A D
M + c2 s   = q^2 B C.
```

Thus the arithmetic coefficient tensorizes endpoint-by-endpoint without spending a sign.

## T05 — target-line sum/difference coordinate

Parameterize the primitive target line by one base solution

```text
X_v = X0 + beta v
Y_v = Y0 - alpha v.
```

For endpoints `v,v'`, direct substitution gives

```text
s = v' - v.
```

For the certified discriminant root

```text
z = alpha X_v - beta Y_v'
```

one gets

```text
z = z0 + alpha beta (v+v').
```

Therefore the G708 discriminant identity is just difference-of-squares on the two endpoint coordinates. The square condition is automatic on the physical image; no spectral square detector is needed for the parameterization.

This does not claim that the target-line parameter itself was unknown: G729 already exposed the common target line while building its reflection sequence. The new G836 content is the combination with C4 cross-gcd anatomy, swapped target representations, endpoint sign tensorization, and the explicit `(difference,sum)` identification of `(s,z)`.

## T06 — exact C4 residue classes

The first endpoint has `p|X_v`, `q|Y_v`; the second has `q|X_v'`, `p|Y_v'`. Since `p,q` are units against `alpha beta` and coprime to each other, CRT gives one residue class modulo `pq` for each endpoint:

```text
v  = v_pq + pq t
v' = v_qp + pq u.
```

Division gives

```text
A = A0 + beta q t
C = C0 - alpha p t
B = B0 + beta p u
D = D0 - alpha q u.
```

Hence

```text
s = sigma + pq(u-t)
z = zeta  + P pq(t+u),   P=alpha beta.
```

The linear map has nonzero determinant `-2P(pq)^2`; inherited congruence/parity selectors determine the legal sublattice. No divisor-function/root multiplicity appears.

## T07 — diagnostic checker

Created dependency-free `outputs/G836/checker.py`. It enumerates populated small squarefree packets with exact same-side and cross-gcd anatomy, and checks:

- both swapped target equations;
- integrality and equality of the two definitions of `s`;
- endpoint increments and determinant;
- C4 determinant formula;
- four-Möbius sign tensorization;
- primitive two-Liouville equality;
- target-line `s=difference`, `z=sum` formulas;
- discriminant identity;
- unique endpoint residue classes modulo `pq`;
- explicit affine formulas for `A,B,C,D` in `t,u`.

Run output:

```text
PASS C4 swapped-target factorization cases=35000
PASS sign tensorization cases=35000
PASS light-cone sum/difference coordinate cases=35000
PASS endpoint residue-class linearization cases=35000
ALL_G836_DIAGNOSTIC_CHECKS_PASSED
```

The checker is diagnostic only; the final RESULT contains direct proofs.

## T08 — first analytic test: additive Fourier / Davenport

For one endpoint target representation

```text
alpha p A + beta q C = c2
```

with `J` target-line steps, the ambient lengths are `U~beta q J`, `V~alpha p J`.

Pure Parseval gives `sqrt(UV)=J sqrt(Ppq)`, not a saving. Granting the inherited classical uniform one-variable Möbius exponential-sum estimate and using it on one factor while taking an L1/L2 norm on the other produces a factor of order `sqrt(J)` beyond the natural target-line count. Since the H4 line is macroscopic, fixed logarithmic savings cannot absorb this.

Conclusion: the new factorization does not reduce the problem to two independent applications of Davenport. The missing input remains a genuine fixed-target two-Möbius covariance theorem, preferably after averaging internal H4 states before positivity.

## T09 — second analytic test: recombine the physical divisor factor

The integrated H4 factorization contains the exact coefficient

```text
mu(E) log(k) F_m(log(k/E)),   m=kE.
```

If the ratio localizer is removed and all divisors `E|m` are summed, then exactly

```text
sum_{E|m} mu(E) log(m/E) = Lambda(m).
```

So a complete divisor recombination does not annihilate the Möbius factor; it reconstructs the original prime coefficient. In a strict H4 cell the ratio localizer truncates the divisor sum, so the identity cannot be used as a local cancellation theorem.

This is a useful guardrail against a false shortcut.

## T10 — final theorem interface

On each exact cleaned outer state define

```text
F_pq(t) = mu(A0+beta q t) mu(C0-alpha p t)
F_qp(u) = mu(B0+beta p u) mu(D0-alpha q u).
```

The complete arithmetic sign is `F_pq(t)F_qp(u)`. All exact gcd, target, one-count, root-number/kappa and Fourier/localizer coefficients remain in the physical kernel.

The sharp successor is an aggregate fixed-target swapped affine-Möbius cross-Gram estimate at scale

```text
Y^2/(d^2 e K) * log(N)^(-delta)
```

for some fixed `delta>0`, with target `N` fixed and cancellation allowed across internal outer states.

No theorem proving that estimate was found or promoted. G731/G164 are used only as inherited literature-comparison certificates.

## T11 — claim discipline

Promoted as exact/proved:

- C4 swapped target equations;
- automatic reconstruction of `s` and determinant;
- sign tensorization;
- target-line sum/difference formula for `s,z`;
- CRT residue classes and affine `t,u` formulas;
- normalization no-go for naive one-variable Fourier placement;
- complete divisor recombination returns `Lambda`.

Not promoted:

- any fixed-log H4 saving;
- any pointwise fixed-target Möbius correlation theorem;
- any spectral/theta/Salié estimate;
- any Goldbach closure.

Goldbach remains OPEN.

## T12 — provenance hashes

```text
96a07a8aa961424a5fcb8588c0745b688e83e8c88821cdd78935f8a74ecabfb5  tasks/G836.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b  outputs/G647/RESULT.md
b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963  outputs/G685/RESULT.md
d76b1e6d9966d6664f689048d2e0ff0d8448c9305d2b0b7df06528b2c2419994  outputs/G708/RESULT.md
4d88f10bf5e6268e0f63c38baa7d038935fbc772b26ad41493af535121ee1f9f  outputs/G715/RESULT.md
61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370  outputs/G729/RESULT.md
c6ad037cb7b321cbddc8bcbb208f5529c79c45968c5cf3e3912564135be35f33  outputs/G730/RESULT.md
1819d293b4e2eb86446c01cceb36429a42fc124daee7a5e60b3ac717c7d8d006  outputs/G731/RESULT.md
6f7591d3bc152e12a28cab769496471ab4d630b76e09652dcdf333bd0574de54  outputs/G780/RESULT.md
0e25f6c2862ab2b9732bf2bcc0d54576f2c0762915451630f471e3ca0e66eb41  outputs/G781/RESULT.md
```

Final freeze/hash/scope/secret-scan/durable-completion entries are appended after content validation. RESULT is not modified after its final freeze.

## T13 — pre-freeze validation

- diagnostic checker rerun: PASS on 35,000 populated exact packets;
- strict UTF-8 / NUL / trailing-whitespace scan: PASS after removing four Markdown line-break spaces;
- `git diff --check -- outputs/G836`: PASS;
- scoped `git status --short -- outputs/G836`: only `?? outputs/G836/`;
- native Local Shell secret scan over `outputs/G836/**/*`: zero findings.

RESULT content is now final. The next operation freezes `RESULT.md`, writes its SHA-256 sidecar, and verifies the frozen bytes.

## T14 — final freeze/hash checkpoint

Final RESULT bytes were frozen read-only without further mathematical edits.

```text
584933a5d4bffcf3143151f40d6cc53a30b77f2a960fcdd92b5d9338c6764e61  RESULT.md
```

`RESULT.sha256` was written with that digest and the sidecar was verified against the frozen bytes. The final checker had already passed on the same RESULT content. Post-freeze scope/secret checks and durable completion follow; RESULT.md is not modified after this checkpoint.

## T15 — durable completion

LWS durable child completion succeeded for `goldbach-g836-260901` with:

```text
durable_task_status=completed
completion_ref=sha256:584933a5d4bffcf3143151f40d6cc53a30b77f2a960fcdd92b5d9338c6764e61
generation=0
protocol_revision=1
legacy_task_state=COMPLETED
```

The completion reference is the frozen `RESULT.md` SHA-256. No Lean/lake command and no push were used. Goldbach remains OPEN.
