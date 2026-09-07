# G967 TRACE

Date: 2026-09-02
Task: `tasks/G967.md`
Owned write scope: `outputs/G967/` only.
Durable logical session used for this continuation: `s_b93208bed989ec10de7a193f` (`Goldbach G967`).
No Lean/lake. No push.

## 1. Protocol / task reads

Read directly:

- `00_RESEARCH_PROTOCOL.md`
  SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G967.md`
  SHA-256 `9a96f7675d8991fa631b6d68e9543c8f2928927efb349588aa61f58ccec3e584`

Task requirements enforced:

- one fixed adversarial sufficiently large even target;
- no target averaging as a substitute;
- preserve exact physical one-count and sign chronology;
- distinguish project inputs / primary literature / conditional reasoning / finite diagnostics;
- positive external theorem use checked from primary/current sources;
- if current theorem fails, return sharp obstruction plus minimal successor theorem;
- write only under `outputs/G967`;
- Goldbach remains open absent a complete independently audited proof.

## 2. Frozen project inputs read

- `outputs/G851/RESULT.md`
  SHA-256 `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`
- `outputs/G856/RESULT.md`
  SHA-256 `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`
- `outputs/G907/RESULT.md`
  SHA-256 `4eec61b45c942f45819fca1762a00ea59d02c594724f22823793bd3164940dfe`
- `outputs/G907/pascadi_uniform_diagnostic.py` was also read to reproduce the conditional coefficient computation; its previously recorded SHA-256 is `ceb562b6391ad0d596539c65c75a032fda33199739e98fd353420083f6a74d46`.

Important inherited facts used:

1. G851 supplies the repaired fixed-target physical correction architecture, including the exact `(ell,d)->ell*d` one-count, `(ell*d,N0)=1` support, signed lower linear-sieve coefficients, and source-legal coefficient reductions.
2. G856 supplies the repaired anatomy/coefficient setup and current project threshold `1.7510558011<a_*<1.7510558012`.
3. G907 isolates the hypothetical Pascadi anatomy `vartheta_P(s)=min((1+s)/2,(2-3s)/2)` and the numerical candidate `s<1/5`, but correctly treats the growing-residue theorem as missing.

## 3. Primary Pascadi 2505.00653 audit

Local primary TeX read:

`outputs/G304/sources/arxiv_2505.00653/main.tex`
SHA-256 `9a36dc3c73a7e9895e072bd0d9fb8873f865ab61a6f1a08530fc6bec2fd88309`.

Current arXiv abstract page checked in a Local Shell browser on 2026-09-02:

- `arXiv:2505.00653v2`;
- v1 submitted 2025-05-01;
- v2 revised 2025-06-29;
- comments: v2 corrected a few typos;
- no later version displayed.

Source interfaces read directly:

### 3.1 Fixed-residue prime theorem / large-residue remark

Main TeX around lines 64--78:

- theorem for primes to `x^(5/8-eps)` with triply-well-factorable weights;
- implied constant `<<_{eps,A,a}`;
- fixed nonzero integer residue `a`.

Main TeX lines 156--158:

- paper focuses on fixed/small residues;
- similar large-residue results `a << x^(1+eps)` are described as possible;
- large `a` replaces part of the Selberg dependence by non-Archimedean Ramanujan--Petersson dependence at primes dividing `a`;
- appropriate non-Archimedean analogues are said to *should* recover stronger ranges;
- full range is only suggested for well-factorable `a`.

This is prospective text, not a theorem.

### 3.2 Exact convolution proposition

Primary source proposition `prop:well-fact-convolution` was read directly. Its discrepancy kernel is

`1_{mn == a (mod q)} - 1_{(mn,q)=1}/phi(q)`

inside a three-factor modulus sum and a two-variable convolution. This directly corrects an overly coarse possible reading of G907: the missing interface is **not** that Pascadi only treats a single prime variable. The source convolution shape matches the theorem-facing G851 cell after the already-frozen coefficient/factorization reductions.

### 3.3 Linear-sieve anatomy

Primary source Theorem `thm:primes-ls-weights` was read directly. It treats both `+/-` modified linear-sieve weights but has implied constant `<<_{a,A,eps}`. The source defines

`vartheta(t)=min((1+t)/2,(2-3t)/2)`.

### 3.4 Exceptional large-sieve framework

Primary source assumption `ass:large-sieve` was read directly:

`X << max(1,q/N) * Y/(1+|xi|^2)`.

The text explicitly interprets `max(1,q/N)` as the Deshouillers--Iwaniec baseline and `Y` as the extra gain from sequence structure.

Primary source additive-convolution proposition was read directly:

`a_n = sum_{a(h1*l1-h2*l2)=n} ...`

and

`Y=max(1, N H / (|a|(H+L)L min T_H))`.

Its proof rescales by `a_n <- a_{n/|a|}`, `N <- N/|a|`, `a <- |a|`.

### 3.5 Exact growing-residue dilation in the primes proof

The primary proof of `lem:consequence-Kloosterman` was read directly. It sets

`n=|a ell|`, `r=s0*s1*s2`,

then writes for fixed `a`

`Ncal <<_a H S/S0`, `Rcal ~ S^2/S0`.

The literal growing-residue scale is therefore

`Ncal << |a| H S/S0`.

At the top dyadic length,

`Ncal/Rcal ~ |a| H/S`.

For physical Goldbach `|a|=N0~x`, `H>=1`, `S<=x^(5/8+o(1))`, this is at least `x^(3/8-o(1))`.

This is the sharp proof-level obstruction retained in RESULT.

## 4. Correction of an intermediate false lead

During scratch analysis, one tempting statement was: "the structured gain Y itself collapses by a factor |a|".

This was rejected before RESULT was frozen.

Reason: once the literal growing-residue dyadic length `Ncal ~ |a|HS/S0` is inserted into the source formula for `Y`, the displayed `|a|` can cancel. The real failure is that **the spectral coefficient length itself** has been dilated by `|a|`, destroying the `q/Ncal` baseline and all downstream length geometry.

RESULT explicitly records this correction so the false lead cannot be propagated by a successor child.

## 5. 2026 current-source audit

### 5.1 Pascadi 2511.08445

Local primary TeX read:

`outputs/G304/sources/arxiv_2511.08445/main.tex`
SHA-256 `89bbb2e677d13d8f1f8a0b6e5f3c95bbaaf9152bb67bb6f628a3d5927330425b`.

Current arXiv abstract page checked in a Local Shell browser on 2026-09-02:

- title: *Non-abelian amplification and bilinear forms with Kloosterman sums*;
- current version: `arXiv:2511.08445v2`;
- v1 2025-11-11;
- v2 2026-06-21;
- comments: revisions/minor corrections after referee comments.

Primary theorem `thm:large-sieve-comp-lvl` was read from the local current-source tree. It allows

`X << 1+q/N + min(q^2/(d^(1/3)N^(7/3)),...) + min(q^(7/4)/(d^(1/4)N^2),...)`.

For `N>=q`, choosing the first entry from each minimum yields at most `q^(-1/3)` and `q^(-1/4)` because `d>=1`, hence only `X=O(1)` in the overlong regime. This cannot repair the Goldbach dilation.

### 5.2 Blomer--Pascadi 2607.24311

Current arXiv abstract and HTML pages checked in a Local Shell browser on 2026-09-02:

- Valentin Blomer, Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*;
- current version displayed: `arXiv:2607.24311v1`;
- submitted 2026-07-27;
- no later version displayed.

The current theorem gives an arbitrary-level exceptional large-sieve improvement with terms including `q^(18/11)/N^(23/11)` and `q^2/N^3`. For `N>=q` these are at most `q^(-5/11)` and `q^(-1)`, respectively, and the paper notes that the constant `1` dominates in the overlong range. It therefore does not remove the common integer-index dilation.

The uniform multiplier in complete Kloosterman sums is not treated as equivalent to the needed theorem on Fourier coefficients at indices `a*n`.

## 6. Exact conditional successor formulated

RESULT gives three levels:

1. a physical G851-facing fixed-target discrepancy theorem for the exact signed `ell*d` correction cell;
2. a clean source-level growing-residue-uniform version of Pascadi `prop:well-fact-convolution`, uniform for `0<|a|<=x^(1+eps)` with constants independent of `a`;
3. an atomic non-Archimedean structured exceptional large sieve which controls the common multiplier without replacing effective sequence length `M` by `|a|M`.

The well-factorable-target-only prospective remark is insufficient because the adversarial even target may be `2` times a large prime.

## 7. Conditional geometry and finite diagnostic

Created:

`outputs/G967/conditional_transfer_check.py`
SHA-256 `cf16a79ced0b93e5ea9d3811d6038ada4f0c2324fea42c88a54391cb5e93394a`.

The checker verifies:

- `theta_P(s)>3s` cuts off exactly at `s=1/5` on the first branch;
- `theta_P(s)/s-1<=4` from the `s>=1/9` wall;
- the target geometry `1/1.751<3/5`, so `sigma(L)<1/5`;
- exponent arithmetic for the overlong `x^(3/8)` obstruction;
- the `N>=q` decay exponents in 2511.08445 and 2607.24311;
- a grid audit that the Buchstab `h` arguments stay within the used `[0,4]` domain;
- the deterministic Simpson reproduction of the G907 conditional coefficient.

Command run from `outputs/G967`:

`python .\conditional_transfer_check.py | Tee-Object -FilePath .\CHECKER.txt`

Output:

```
max theta_P(s)/s-1 on audited grid = 4.000000000000
max L/s-1 on audited grid = 3.999500000000
a=1.75095000 K_P=1.972896371124 E_P=0.168968458198 K_P-1.9728=+0.000096371124
a=1.75096000 K_P=1.972805105562 E_P=0.168966458252 K_P-1.9728=+0.000005105562
a=1.75097000 K_P=1.972713841043 E_P=0.168964457971 K_P-1.9728=-0.000086158957
a=1.75100000 K_P=1.972440055135 E_P=0.168958453737 K_P-1.9728=-0.000359944865
PASS: G967 algebra/geometry/finite conditional diagnostic checks
```

`CHECKER.txt` SHA-256 after UTF-8 normalization: `6cd0ab1e590f4d96269e8fc24c6873e667c45edbc2f2f85eba072e7d22103726`.

This computation is a finite check of an explicit integral only. It is not evidence that the missing analytic successor theorem is proved.

## 8. Result artifact before final freeze

`outputs/G967/RESULT.md` initial final-content SHA-256 before hygiene/freeze:

`caadac932bc360aa78c53db5bd9e11c8de7269a156e4fb1c022afca1e285f420`.

Final hash/freeze/scope-validation results are appended below after validation.

## 9. Validation before freeze

Validation executed on 2026-09-02 after normalizing repository text to UTF-8/LF and removing trailing whitespace.

- all files in `outputs/G967` decode as UTF-8;
- no NUL bytes;
- no trailing spaces/tabs;
- `RESULT.md` and `TRACE.md` have balanced displayed-math `\\[` / `\\]` delimiters;
- `git diff --check -- outputs/G967 tasks/G967.md`: PASS;
- scoped `git status --short -- outputs/G967 tasks/G967.md`: only `?? outputs/G967/`; task packet unchanged;
- secret scan over `outputs/G967/**`: no findings;
- legacy owned `checker.py`: PASS;
- final `conditional_transfer_check.py`: PASS.

Post-normalization hashes before freeze:

- `RESULT.md`: `5857badff6253b42a210023a18cf6e25611047ad2faba6ae255e0d1477ce758a`
- `conditional_transfer_check.py`: `cf16a79ced0b93e5ea9d3811d6038ada4f0c2324fea42c88a54391cb5e93394a`
- `CHECKER.txt`: `6cd0ab1e590f4d96269e8fc24c6873e667c45edbc2f2f85eba072e7d22103726`

Freeze/hash completion is recorded in the final footer below.

## 10. Final hash / freeze

First freeze command attempted to use PowerShell `Set-Content -Encoding utf8NoBOM`. This host's PowerShell does not support that enum value. The command therefore did **not** create `RESULT.sha256`, but the preceding `attrib +R RESULT.md` did succeed. Verification immediately showed:

- `RESULT.md` still SHA-256 `5857badff6253b42a210023a18cf6e25611047ad2faba6ae255e0d1477ce758a`;
- `RESULT.md` read-only flag `True`;
- `RESULT.sha256` absent.

No result content was changed. The hash file was then written with the Local Shell UTF-8 writer:

`5857badff6253b42a210023a18cf6e25611047ad2faba6ae255e0d1477ce758a  RESULT.md`

Final explicit verification:

- stored hash = `5857badff6253b42a210023a18cf6e25611047ad2faba6ae255e0d1477ce758a`;
- actual `RESULT.md` hash = same;
- `RESULT.md` read-only = `True`.

Thus the frozen acceptance hash is

`5857badff6253b42a210023a18cf6e25611047ad2faba6ae255e0d1477ce758a`.
