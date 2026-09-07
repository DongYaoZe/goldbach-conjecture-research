# G1053 TRACE

Date: 2026-09-03 (+08:00)  
Durable child: `goldbach-g1053-260901`  
Logical session: `s_fc48c8f63709edf304baf390`

## Task

Objective from `tasks/G1053.md`: exploit G997's guaranteed

\[
P^+(d)\ge \exp(c\log N/\log\log N)
\]

and determine whether a reciprocal/large-sieve theorem can use this subpower designated prime while retaining a fixed logarithmic gain after the complete M2 restoration ledger.

Hard discipline observed: one fixed adversarial even `N`; exact one-count; no target averaging; no sign reuse after positivity; no Lean/lake; no push; writes confined to `outputs/G1053`.

## Dependency gate

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G1053.md`, SHA-256 `fe7c9faa275d951ad25bf5dec4092a285e019a76591683aacae9923f683f2b9c`.
- frozen `outputs/G997/RESULT.md`, SHA-256 `7b3629fe37d7ad0a76563761ada3c984edf2a558e96ce7ddea845a529f34e6e7`.
- frozen hostile audit `outputs/G1046/RESULT.md`, SHA-256 `81ecfca974ca90cfee4177e648a3f9be59da43582c44ce0ca51bc2f76dcd422d`.
- frozen controlling shell theorem `outputs/G868/RESULT.md`, SHA-256 `215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a`.
- frozen prescribed-factor comparison `outputs/G700/RESULT.md`, SHA-256 `d5e881a5a9b7bcdbacc7f4acebbacf38e8ca0b5b113a4012215d5feb1c8eaecc`.
- frozen `outputs/G1047/RESULT.md`, SHA-256 `fac37df855404d3a68233f9833ebab204f13620547442042bbdf3d72828e6f92`, context/cross-check only.
- frozen G1055 was inspected only as source-facing comparison for Fouvry--Shparlinski; no G1055-only positive deduction is used.

G1054 had `RESULT.md` but no sidecar at the gate and was not used positively.

Primary PDFs directly inspected / hash-checked:

- Henryk Iwaniec, *The large sieve with prime moduli*, 2022. Local PDF SHA-256 `86C22DD08687EFFB6E458E45C33EF4220F3F02860575EB488D87BE6DB29A568B`.
- Etienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, 2011. Local PDF SHA-256 `DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.

No new literature theorem is used positively to claim an M2 bound. These primary sources are used for literal negative/interface audits.

## Chronology of the mathematical exploration

### 1. Starting central survivor

From G997/G1046, after fixing the requested final accuracy and the corresponding finite restoration budget, the surviving large-divisor states satisfy

\[
d>C_*HP,\qquad v\le L^B,\qquad r=vd,\qquad (v,d)=1,\qquad \omega(d)<a\log L,
\]

and

\[
q=P^+(d)\ge Y:=\exp(cL/\log L),\qquad L=\log N.
\]

The first observation was that the subpower prime is much larger than the entire complementary `v` collar:

\[
Y\gg L^B\ge v.
\]

Therefore `q=P^+(r)` eventually. This turns the designated factor into a canonical largest-prime coordinate, not an arbitrary choice among the `O(log log N)` conductor factors.

### 2. Fixed designated-prime shell count

Write canonically

\[
r=qm,\qquad q=P^+(r),\qquad q\sim V.
\]

For one `r` shell `r\asymp R=Q/s`, `m` has `O(R/V)` possible integer values and the elementary binomial/Chebyshev estimate gives `O(V/log V)` possible primes `q`. Thus

\[
#\{r\asymp R:P^+(r)\sim V\}\ll R/\log V.
\]

This is exact one-count: the largest prime is unique. No divisor/factorial multiplicity is introduced.

Combined with frozen G868's one-`(r,s)` large-divisor envelope

\[
E_{r,s}^{large}\ll P\sqrt{Hr}/\log P,
\]

this gives

\[
\mathcal E_V^{clean}\ll Q^2/(\log P\log V).
\]

### 3. Positive scale restoration obstruction

The designated prime ranges from

\[
Y=\exp(cL/\log L)
\]

to at most polynomial size. Dyadic scales `V_j=2^j` therefore start at

\[
j_0\asymp L/\log L
\]

and run to `j_1\asymp L`. Summing only the support-density factor gives

\[
\sum_{j_0\le j\le j_1}1/j\asymp \log(j_1/j_0)=O(\log\log L).
\]

So canonical largest-prime sparsity alone cannot produce a fixed negative power of `L`. This recovered, in a precise subpower form, the scale-entropy warning behind the prescribed-factor results.

### 4. Derived the exact sufficient analytic gain

Suppose a new theorem acts on the complete pre-triangle physical packet on each `q\sim V` shell and gives an extra

\[
(\log V)^{-\kappa}
\]

relative to the positive one-count envelope. Then the full prime-scale restoration is

\[
\sum_{j\ge j_0}j^{-1-\kappa}\ll j_0^{-\kappa}\asymp(\log Y)^{-\kappa}.
\]

Since

\[
\log Y\asymp L/\log L,
\]

this is

\[
L^{-\kappa}(\log L)^\kappa.
\]

After Route125's `+L`, which cancels the pre-existing `1/log P`, and a remaining fixed `L^C` restoration budget, the final scale is

\[
Q^2 L^{C-\kappa}(\log L)^\kappa.
\]

Therefore any `kappa>C+delta` is sufficient for final `Q^2L^{-delta}`. This became the sharp successor interface.

### 5. Direct G700/Iwaniec attachment

On the character side, with canonical `r=qm`, exact CRT splits primitive characters into complementary `psi mod m` and designated-prime `xi mod q`. The legal same-orientation two-prime coefficient has length

\[
U=P^2=Q^{2\beta}=N^\beta.
\]

At the weakest guaranteed designated-prime scale

\[
V=\exp(cL/\log L)=N^{c/\log L},
\]

one has

\[
U/V^2=N^{\beta-o(1)}.
\]

The direct G700 mechanism therefore loses its essential fixed-power square-length margin.

The cached primary Iwaniec PDF was re-read. The arbitrary-coefficient Theorem 2 works only with `X<=V^2(log V)^-8`; its true-order denominator is `log D`, `D=V/sqrt X`. The physical `U` is far outside this range.

A generic long-range extension is impossible, not merely absent from the paper. Fix one `q_0\sim V`, one nonprincipal `xi_0 mod q_0`, and take coefficients conjugate to `xi_0`. One large-sieve term then has size `~U^2`, so any arbitrary-coefficient moment multiplier must be `Omega(U)`, ruling out `V^2/log^k V` when `U>>V^2`.

Conclusion: a successful theorem must exploit the literal factorable physical coefficient class; an arbitrary-coefficient prime-modulus large sieve cannot suffice.

### 6. Short-block attempt

Attempted repair: partition the long `U` coefficient into source-legal short blocks.

For Iwaniec Theorem 2, block length must satisfy `X<=V^2(log V)^-8`, so there are at least

\[
J\gg U(\log V)^8/V^2
\]

blocks. Cauchy over blocks costs `J`. At the largest source-legal block, `D>=log^4V`, so the theorem gains only `1/log D=O(1/log log V)`, while block restoration costs the displayed `J`. The resulting multiplier is worse than the ordinary long-sequence scale.

Iwaniec Theorem 4 reaches `X=V^2`, but with a printed global crop and coefficient-distribution hypothesis; it is not a printed theorem permitting arbitrary concatenation to `U>>V^2`. No unprinted shifted-block extension was assumed.

### 7. Fouvry--Shparlinski reciprocal-prime attempt

The cached primary source was inspected directly.

Theorem 3.2 is actually very strong if the designated subpower factor `q` appears by itself as reciprocal modulus and one physical prime of length `P` varies. With `q=N^{o(1)}` and `P=N^{beta/2}`, both printed terms are nontrivial.

However the actual phase has modulus `d=qm` and CRT yields

\[
e_d(A\bar p)=e_q(A\bar m\bar p)e_m(A\bar q\bar p).
\]

The complementary factor is a nonconstant `p`-dependent reciprocal twist. The theorem does not permit such an arbitrary complementary twist or complementary character. It cannot simply be discarded: an arbitrary unit-modulus multiplier can cancel the `q` phase completely.

Applying Theorem 3.2 to the full modulus `d\asymp Q` is not useful: the second term `d^{1/4}P^{4/5}` exceeds the trivial `P` by a fixed power on all M2 beta.

Reversing reciprocity and treating the designated `q` as the prime variable modulo `u=s p_1p_2\asymp Q^{2beta}` also fails the source interface: `q=N^{o(1)}` lies far below the `u^(3/4)` nontrivial threshold visible in the proof of Theorem 3.3.

Conclusion: the missing result is a joint complementary-factor / vector covariance theorem, not a better untwisted scalar reciprocal-prime bound.

### 8. Cross-check against frozen G1047

G1047 independently found that scalar reciprocal cancellation at fixed physical coordinates does not automatically survive the full Hilbert/vector restoration. This is consistent with G1053's conclusion: the designated-prime theorem must keep `h,p_1,p_2` and the signed conductor family coherent before positivity.

## Diagnostics

Created `check_g1053.py` and recorded `check_g1053.txt`.

The first finite diagnostic used `L=10^6` together with a deliberately large illustrative constant `c=5`, which is not yet asymptotic enough for the inequality `beta-2c/log L>0`. This caused one diagnostic assertion to fail. The diagnostic sample was corrected to an actually asymptotic `L`; the proof itself always states “for sufficiently large N” and was unchanged.

Final recorded diagnostic output:

```text
G1053_DIAGNOSTICS=PASS
dense_length_gap_log= 546056.6148205142
harmonic_no_gain_sum= 3.688981957445226
```

## Final mathematical status

Proved new structural facts:

- the G997 prime is canonical `P^+(r)` on the survivor;
- fixed designated-prime shells have exact one-count support density `1/log V`;
- support density alone is lost harmonically across subpower-to-power scales;
- an extra `(log V)^(-kappa)` analytic gain integrates to `(log Y)^(-kappa)=L^{-kappa+o(1)}`;
- `kappa>C+delta` is a clean sufficient final criterion;
- arbitrary-coefficient true-order prime large sieve is impossible in the hard dense-length regime.

No current theorem proves the required physical dense-length designated-prime covariance. M2 remains open. Binary Goldbach remains open.

No Lean/lake run. No push performed.
