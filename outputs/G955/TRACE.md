# G955 TRACE — strict-blind duplicate attempt, independent high-shell derivation, and procedural contamination record

Date: 2026-09-01
Logical session: `s_ef9ffe551788161977fc6ad0`

## T00 — task and protocol

Read:

- `tasks/G955.md`
- `00_RESEARCH_PROTOCOL.md`

Task objective: strict-blind duplicate of the pre-G842 favorable-coprime M1 high-shell relative-trace attempt.  Preserve fixed adversarial target `N`, common one-count chronology, both physical Möbius signs, both centered-semiprime structures, and any inherited sign/root-number/kappa data.  Do not use target averaging as a pointwise substitute.  No Lean/lake.  No push.  Write only `outputs/G955`.

A durable logical session and Goal plan were started before substantive work.

## T01 — blind-fence incident

An initial broad local grep searched for phrases such as `favorable-coprime`, `M1 packet`, `high-divisor-shell`, and `relative-trace` in `tasks`, `outputs`, and `synthesis`.

The command attempted filename exclusions for forbidden names, but those exclusions did not prevent matches in files named `RESULT.md` located *inside* forbidden output directories.  The returned search text visibly included snippets from prohibited material, including paths under `outputs/G842` and `outputs/G891`.

This happened **before** any provisional G955 file had been frozen.

Action taken immediately:

1. stopped using broad search output as mathematical evidence;
2. did not issue a `file_read` call on G842, G891, G892, Route415, or their derivatives for the proof;
3. restricted all positive derivation to permitted pre-G842 files;
4. recorded that literal STRICT BLIND certification is impossible for this worker run.

This is a procedural contamination even though the subsequent proof does not cite the forbidden snippets.  No claim of strict-blind PASS is made.

## T02 — permitted pre-G842 inputs read

Read the following permitted project files:

### G736

`outputs/G736/RESULT.md`
SHA-256: `c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8`

Used positively for:

- strict-M1 scales `c_1,c_2,R ~ Q`;
- common-quotient Poisson dual integer
  `nu=h_1q_1c_2-h_2q_2c_1+m c_1c_2`;
- favorable-coprime conditions
  `(q_1c_2,c_1)=(q_2c_1,c_2)=1`;
- inverse congruences for `h_1,h_2` in terms of `nu`;
- exact reciprocal kernel;
- fact that the four physical arithmetic structures remain live before positivity.

### G787

`outputs/G787/RESULT.md`
SHA-256: `96b7be3f8517327346416b2bf64b454f383365e78da99cd7e8782abcee6a932b`

Used only as a guardrail: an ordinary two-modulus Kloosterman/Fourier lift is norm-preserving and cannot itself be counted as a saving.

### G710

`outputs/G710/RESULT.md`
SHA-256: `9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b`

Used for chronology/context: the two physical equations and common quotient must remain coupled before either physical selector is flattened.

### G738 and G841

Read as permitted context.  Their arithmetic-main/Mertens-channel results are not needed in the proof of G955's high-shell theorem.

No target average was introduced.

## T03 — first independent algebraic observation: `nu` is primitive

Starting only from G736's permitted exact formulas, set

`C=c_1c_2`.

From the favorable conditions,

`(q_1c_2,c_1)=1` and `(q_2c_1,c_2)=1`.

These imply `(c_1,c_2)=1`.

Reduce

`nu=h_1q_1c_2-h_2q_2c_1+mC`

modulo `c_1`:

`nu == h_1q_1c_2 (mod c_1)`.

Since primitive `h_1`, `q_1`, and `c_2` are all units modulo `c_1`, `(nu,c_1)=1`.

Similarly

`nu == -h_2q_2c_1 (mod c_2)`

gives `(nu,c_2)=1`.

Because `c_1,c_2` are coprime,

`(nu,C)=1`.

Immediate consequence on material `C>1`: `nu=0` is impossible.

This conclusion was derived directly from G736's formulas rather than imported from any forbidden result.

## T04 — exact primitive-frequency bijection

Given a primitive integer `nu`, define

`h_1 == nu * inverse(q_1c_2) (mod c_1)`

and

`h_2 == -nu * inverse(q_2c_1) (mod c_2)`.

Because `(nu,C)=1`, these residues are primitive.

The difference

`nu-h_1q_1c_2+h_2q_2c_1`

is divisible by both `c_1` and `c_2`, hence by `C`; this determines the unique integer `m`.

Thus the complete favorable numerator packet is in exact bijection with all integers `nu` primitive modulo `C`.

This removes the need for a merely upper-bound numerator count at this step.

## T05 — CRT collapse of the two reciprocal phases

G736's reciprocal phase is

`e_{c_1}(nu X_1 inverse(q_1c_2)) e_{c_2}(nu X_2 inverse(q_2c_1))`,

where `X_i=a_0b_i-N_0`.

Define the unique `rho mod C` by

`rho == X_1 inverse(q_1) (mod c_1)`,

`rho == X_2 inverse(q_2) (mod c_2)`.

For coprime `c_1,c_2`,

`e_C(z)=e_{c_1}(z inverse(c_2)) e_{c_2}(z inverse(c_1))`.

Substitution gives exactly

`e_C(nu rho)`.

No sign or arithmetic coefficient is altered by this CRT step.

## T06 — exact primitive trace

After the G736 common-quotient Poisson transform and the bijection above, the complete favorable numerator trace becomes

`T_C(rho)=R sum_{(nu,C)=1} hatW(R nu/C) e_C(nu rho)`.

At this point the outer coefficient is still linear:

`mu(q_1) mu(q_2) beta_K^circ(b_1) conjugate(beta_K^circ(b_2)) Xi_X`,

where `Xi_X` contains only inherited one-count normalizations, masks, smooth weights, and any inherited kappa/root-number/sign data.  No cancellation from `Xi_X` is used.

## T07 — Möbius inversion in the new shell variable

Use the exact identity

`1_{(nu,C)=1}=sum_{d|C,d|nu} mu(d)`.

This `mu(d)` is a **new shell Möbius factor** arising solely from coprimality of the dual integer.  It is not either physical `mu(q_i)`.

Substitution gives

`T_C(rho)=R sum_{d|C} mu(d) sum_l hatW(R d l/C) e_{C/d}(l rho)`.

No physical sign has been spent.

## T08 — one-dimensional Poisson in the primitive trace

For `M=C/d`, with Fourier convention

`hatW(y)=int W(x)e(-xy) dx`,

ordinary Poisson gives

`R sum_l hatW(R l/M)e_M(l rho)
 = M sum_{r == rho (mod M)} W(r/R)`.

Therefore

`T_C(rho)=sum_{d|C} mu(d) (C/d)
          sum_{r == rho (mod C/d)} W(r/R)`.

This is an exact geometric divisor-shell formula.

No external theorem is invoked at this stage; it is elementary Poisson summation with normalization written explicitly.

## T09 — pointwise high-shell bound

Let `D>=1` and restrict to `d>D`.

For one shell, `M=C/d`.  A compact `R`-scale weight intersects one residue class modulo `M` in

`O(1+R/M)`

material integers.  Hence the absolute shell contribution is

`O(N^{o(1)}(M+R))`.

Summing over divisors gives

`T_{>D}(rho) << N^{o(1)} (C/D + R)`.

The divisor count `tau(C)` is absorbed in `N^{o(1)}`.

This bound is **pointwise in every outer physical state**.  Therefore it is legal to preserve the four physical structures until after the fixed-power trace saving has already been extracted.

## T10 — strict-M1 scale specialization

On the favorable strict-M1 scales,

`c_1,c_2 ~ Q`, `C~Q^2`, `R~QK^{-o(1)}`.

The primitive trace has trivial/natural absolute size `C N^{o(1)}`: its dual interval has length about `C/R`, and Poisson carries prefactor `R`.

Choose `D=K^eta`, fixed `eta>0` small enough for the compact exponent cell.

Then

`|T_{>K^eta}|/C << K^{-eta+o(1)} + R/C * N^{o(1)}`

and

`R/C ~ Q^{-1}K^{o(1)}`.

Thus the entire high divisor shell has a fixed `K`-power saving.

Status: proved component theorem.

## T11 — sign chronology audit

The actual order is:

1. keep physical `mu(q_1)mu(q_2)` and both centered semiprime coefficients linear;
2. combine circle phases by CRT;
3. identify primitive `nu` support;
4. introduce the new shell Möbius factor `mu(d)` via exact coprimality inversion;
5. apply one-dimensional Poisson;
6. bound only `d>K^eta` pointwise;
7. after that pointwise gain, outer coefficients may be bounded absolutely if desired.

Consequences:

- neither physical Möbius sign is used before the gain;
- neither centered-semiprime structure is squared or positively majorized before the gain;
- shell `mu(d)` is never exploited by cancellation, so it cannot hide sign reuse;
- inherited kappa/root-number/sign data are carried in `Xi_X` and not reused;
- common one-count data remain inside `W` throughout.

## T12 — exact low-shell obstruction

The high-shell theorem leaves `d<=K^eta`.

The `d=1` term is

`C sum_{r == rho (mod C)} W(r/R)`.

Because `R<<C`, an individual physical class may have one material representative, giving size comparable to `C`.

On the other hand, the complete primitive trace has exact uniform mean zero:

`sum_{rho mod C} T_C(rho)=0`,

because every material `nu` is nonzero modulo `C`.

The physical M1 measure on `rho` is not uniform.  It is generated by the affine variables and carries the four arithmetic structures.  Therefore uniform mean-zero does not by itself give a physical fixed-power estimate.

Sharp successor: a low-divisor-shell discrepancy/relative-trace theorem for the actual physical `rho` measure, before positivity.

## T13 — external-source status

No new external theorem is used positively in G955.

The only imported non-elementary material is G736's already-proved project dual packet.  From that point onward G955 uses:

- CRT;
- exact coprimality Möbius inversion;
- one-dimensional Poisson summation;
- divisor-count `N^{o(1)}`;
- elementary residue-class counting.

Therefore no new primary-source theorem attachment was required or claimed.

## T14 — finite diagnostics

Created `outputs/G955/CHECKER.py`.

Ran with the Local Shell workbuddy Python 3.11 environment.

Output:

```text
ALL G955 DIAGNOSTIC CHECKS PASSED
primitive_bijection_checks 10000
crt_phase_checks 10000
gaussian_primitive_poisson_checks 76
max_gaussian_identity_error 2.297e-14
```

The first 10,000 checks test primitive `nu` and inverse congruences.  The second 10,000 test the CRT character collapse.  The Gaussian tests numerically compare the primitive Fourier trace with the divisor-shell Poisson trace; Gaussian is self-Fourier under the chosen normalization.

Diagnostics are evidence only and are not used as proof of the infinite theorem.

## T15 — files written

Under the allowed child-owned directory only:

- `outputs/G955/RESULT.md`
- `outputs/G955/TRACE.md`
- `outputs/G955/CHECKER.py`

No shared synthesis file was edited.  No Lean/lake command was run.  No push was performed.

## T16 — final classification

Mathematical result:

- primitive-frequency lemma: **proved_lemma**;
- primitive numerator/dual-integer bijection: **proved_lemma**;
- CRT single-character collapse: **proved_lemma**;
- exact divisor-shell relative trace: **proved_lemma**;
- high shell `d>K^eta`: **proved fixed-power component theorem**;
- low shell: **OPEN**;
- full M1: **OPEN**;
- Goldbach: **OPEN**.

Procedural result:

- literal STRICT BLIND certification: **FAIL**, because forbidden search snippets were displayed before provisional freeze;
- mathematical derivation after that incident: uses only permitted pre-G842 inputs and independently proved elementary steps.
