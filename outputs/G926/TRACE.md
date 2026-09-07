# G926 TRACE

Date: 2026-09-01 (+08:00)  
Child: `goldbach-g926-260901`  
Logical session: `s_decbf694c9f8e771142883e6`

## 1. Task / protocol

Read and followed:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G926.md`, SHA-256 `4ae864f3a5f4c9034662967f216a62a752731917576aec68ec4578d0f4c04e50`.

Task objective: attack the literal M2 near-primitive `v=1` shell before positive level norms, retaining `mu(r)`, both physical primes, `h`, all masks/sign chronology, and either prove one negative logarithm or isolate the exact obstruction/successor theorem.

No STRICT BLIND fence was present.  No Lean/lake and no push were used.  Intended project writes were restricted to `outputs/G926`.

## 2. Durable setup

Started logical session `s_decbf694c9f8e771142883e6`, label `goldbach-g926-260901`, objective matching the task.  Created Goal plan `1b06618dce7648239bde2347d876caa7` with five steps: predecessor packet, cross-level algebra, source audit, write outputs, diagnostics/freeze/durable-complete.

The session was resumed across continuation turns.  The current connector's resume response did not expose an `active_run.run_id`; subsequent Local Shell calls were therefore issued with the required field present as `session_run_id:null`.  This is an infrastructure bookkeeping caveat, not a mathematical one.

## 3. Frozen dependency gate

Final positive project inputs were checked read-only:

```text
G867  352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0
G868  215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a
G869  408b5db7dee69b4ce8052cda5b201d367076011b3cae30938877b66db47de57b
G870  578f5c1f9eb2880c01ae3d06c134f4f5b951531396b9b9351856afedfe7ef4cf
G871  ae8f22996dfd319eecba0112e9af8375a708650240287583456b1856e283025b
G872  b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876
G679  db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3
G648  48570c25d10b5333496562a3b46b055abf9dc403449ee24ce8403d1361e576cd
G740  cec7c6ae13eb112132b0c478a5d8257e8e3d39a4704c77d885cc73cecf1d3a72
G936  c7aca191228a46b89a22679532afc7750b96410a6326fdfdaf7423fc4422d5c3
```

G925 was initially used as navigation in an earlier continuation, but at the final gate its RESULT had changed and was writable.  G926 therefore excluded G925 from every positive final inference.  The final RESULT is self-contained without it.

## 4. Exact starting geometry

From frozen G872: at top complementary divisor `v=1`, one has `d=r` and physical coefficient `mu(r)`.  On one legal pre-Poisson cell the packet is

`H^{-1} sum_s phi(s)^(-1) sum_{r~Q/s} mu(r) Xi_{r,s} sum_{h,p1,p2} W e_r(C h inverse(p1 p2))`,

with `P=Q^beta`, `H=Q^(2beta-1)`, `P^2=QH`, `4/7<beta<7/12`, and fixed adversarial even `N`.

From G868: levelwise Cauchy/Parseval gives

`|T_r| << P sqrt(Hr)/log P`.

After positive conductor restoration and the physical Route125 macroscopic `~log N` weight, the clean arithmetic core lands at `Q^2`: no spare logarithm.

From G872: if levels are first put in an orthogonal positive Hilbert direct sum, `mu(r)` is a unitary sign gauge.  Therefore no cross-level cancellation can be claimed after that positivity step.

## 5. Fixed-factor-count exploration and proof

A new possibility was tested: perhaps the hard conductor family is not uniform in arithmetic complexity.

For fixed `k`, ordered squarefree prime factors `p1<...<pk` satisfy largest prime `pk>=X^(1/k)`.  Fixing the product `a=p1...p_{k-1}`, Chebyshev's elementary upper bound `pi(y)<<y/log y` gives

`#{pk: a pk ~ X} <<_k X/(a log X)`.

Summing over the first `k-1` primes gives

`# {n~X squarefree: omega(n)=k} <<_k X/log X * (loglog X)^(k-1)`.

This was inserted into the exact G868 `v=1` top-level ledger with `X=Q/s`.  Relative to the full conductor count `O(X)`, it gives one genuine extra `1/log Q`, with only fixed powers of `loglog Q`.

After the same `H^-1`, `phi(s)^-1`, `sqrt(r)` and physical macroscopic log normalization as G868:

`B_{omega<=K}^{clean+physical} <<_K Q^2 (loglog Q)^(K-1)/log Q`.

Important sign audit: for squarefree `omega(r)=k`, `mu(r)=(-1)^k` is constant.  Therefore this gain is sparsity only.  No Möbius cancellation was credited.  This also prevents the invalid inference `omega=k => log^{-k}`: roaming internal factor scales recover all but one prime-density logarithm.

Scope caveat: G868's full tensor/Fourier/Mellin restoration is only known with a fixed positive polylogarithmic budget.  The new one-log core saving is real, but G926 does not assert it automatically pays an unspecified `L^C` with `C>=1`.

## 6. Additive reciprocity reduction

For `(r,u)=1`, exact additive reciprocity is

`inv(u,r)/r + inv(r,u)/u = 1/(ru) (mod 1)`, hence

`e_r(A inv(u)) = e(A/(ru)) e_u(-A inv(r))`.

Take `u=s p1 p2`.  The cross-level `r` variable becomes the argument of a reciprocal trace modulo the physical composite modulus `u`; the smooth Archimedean factor is harmless on fixed dyadic cells.

Scale calculation:

`u~P^2=Q^(2beta)`, so `Q=u^(1/(2beta))`.

At `beta=4/7`: exponent `7/8`.
At `beta=7/12`: exponent `6/7`.

Thus the source length is `u^(6/7..7/8)`, safely beyond a `u^(3/4)` benchmark.  The issue is not shortness.

## 7. Primary-source theorem interfaces

### Fouvry--Kowalski--Michel

Direct cached primary TeX:

`outputs/G632/sources/fkm_1211.6043/source.tex`
SHA-256 `71a2fe608e44a5313d07d4b3b7066a82b68cc237913df74af7caad9b7ea6ab1e`.

The Möbius/trace theorem is a prime finite-field modulus theorem.  G926's reciprocal modulus after exact reciprocity is `s p1 p2`, normally composite.  FKM was therefore used only as a negative interface comparison; no positive G926 conclusion depends on applying it.

### Bourgain--Garaev

Direct cached primary TeX:

`outputs/G451/sources/bourgain_garaev_residue_rings.tex`
SHA-256 `f357df07ff019761adbbe971a72851c8c6059eccf3f8b2967fb0bfa0273e0eac`.

Read the exact Lemma `lem:B2`: for every `gamma>0` there exist `epsilon(gamma),tau(gamma)>0` and theorem-prescribed integer `k(gamma)`; `k` independent large subsets of `Z_q`, each `>q^gamma` and anti-concentrated modulo every sufficiently large divisor quotient, yield a power saving for their product phase modulo arbitrary `q`.

G926 derived a necessary physical volume condition.  If the conductor mass `r~Q` is to produce `k` independent blocks each `>u^gamma`, then `u^(gamma k)<Q`.  Since `u=Q^(2beta+o(1))`, necessarily `2 beta gamma k<1`, and at `beta=7/12`, `gamma k<6/7`.

The printed lemma does not expose a quantitative relation `k(gamma)` versus `gamma` sufficient to verify this inequality.  In addition, high `omega(r)` alone does not imply that `r` splits one-count into the required number of positive-power blocks or that those blocks satisfy divisor anti-concentration.  Hence no BG black-box attachment was promoted.

## 8. Sharp obstruction

Combining the new fixed-omega sparsity with the reciprocal/source audit leaves:

- bounded factor count: one genuine arithmetic log below the clean top wall;
- high factor count: not automatically useful, because factor count is not factor entropy;
- exact signed coordinate: length-`Q` Möbius reciprocal sum modulo `s p1 p2`;
- FKM: wrong modulus class;
- Bourgain--Garaev: correct arbitrary-modulus architecture, but missing a proved physical factor-entropy / anti-concentration / one-count interface and a source-quantified `gamma,k` relation sufficient for M2.

Thus the sharp survivor is the high-factor-count but potentially low-factor-entropy near-primitive top conductor family.

## 9. Successor theorem

Two equivalent parent-safe targets were recorded in RESULT:

1. direct signed composite/semiprime-modulus Möbius reciprocal theorem for the exact `omega(r)>K` top packet, with enough `L^{-delta-C_rest}` to pay the known restoration budget;
2. a one-count factor-entropy decomposition of the high-omega family into an arbitrary-log small low-entropy exception plus a good family satisfying a current arbitrary-modulus multilinear theorem, including the actual theorem-selected `k(gamma)`, volume inequality and all quotient anti-concentration hypotheses.

No such theorem was proved.

## 10. Diagnostics

Created `outputs/G926/checker.py`.

Executed with workbuddy Python.  Output:

```text
PASS additive reciprocity exact identity
beta 4/7 X=U^ 7/8 margin over 3/4= 1/8
beta 7/12 X=U^ 6/7 margin over 3/4= 3/28
PASS reciprocity length is U^(6/7..7/8), safely above U^(3/4)
PASS BG necessary worst-strip condition gamma*k < 6/7
PASS fixed-omega squarefree Mobius sign is constant parity sign
G926 CHECK PASS
```

Finite computations are diagnostic only.

## 11. Final classification

New proved component:

- fixed `omega(r)<=K` conductor sparsity gives one extra `1/log Q` in the clean physical `v=1` top arithmetic ledger.

Exact obstruction:

- remaining genuine signed wall is high `omega(r)` with no proved usable factor entropy / anti-concentration decomposition;
- after reciprocity it is a semiprime/composite-modulus Möbius reciprocal problem;
- current primary interfaces inspected do not black-box solve it.

No target averaging was used.  No sign was reused after positivity.  No whole-M2 estimate was proved.

**M2 remains OPEN. Binary Goldbach remains OPEN.**

## 12. Completion protocol

Final `RESULT.md` SHA-256:

`38a68e2fd3161a88b6a3f11a679bcd53ec6da307a6470744bd7badddf8fc397f`

`RESULT.sha256` was written with that hash and `RESULT.md` was set read-only.  Rehash matched the sidecar after freezing.  `git diff --check -- outputs/G926` passed; `git status --short -- outputs/G926` showed only the new G926 output directory.  Pre-freeze secret scan returned zero findings.

LWS durable completion succeeded:

```text
child_task_id: goldbach-g926-260901
durable_task_status: completed
completion_ref: sha256:38a68e2fd3161a88b6a3f11a679bcd53ec6da307a6470744bd7badddf8fc397f
generation: 0
protocol_revision: 1
legacy_task_state: COMPLETED
```

A final post-completion secret scan and frozen-hash check are run after this append; `RESULT.md` itself is not modified.
