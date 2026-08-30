# G167 TRACE — hostile 2026 Kloosterman audit of Route089 high-high

Date: 2026-08-29  
Durable child: `goldbach-g167-260829`  
Logical session: `s_eb970bfd1c54e5c1985b520b`  
Active run: `r_21b6f48d8c782f105e31f249`

## Protocol / isolation

- Started a **new** Local Shell MCP logical session in Goal mode.
- Bound it with
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g167-260829 --session-id s_eb970bfd1c54e5c1985b520b`.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G167.md` before substantive derivation.
- Workspace writes were confined to `outputs/G167/`.
- A temporary `outputs/G167/_tmp_sources/` directory was created while trying to retrieve the corrected DRZ arXiv source; both export-arXiv e-print requests returned 404. The temporary directory was deleted before finalization.
- No Lean/lake command was used.
- No git push/reset/rebase/clean was used.
- No sector main or Cauchy diagonal was deleted.

## Project inputs actually read

Required routes:

- Route070 — pre-Cauchy additive-product interface.
- Route082 — subpower rough Möbius/Davenport candidate.
- Route085 — full centered minor-only reduction.
- Route086 — symmetric two-Möbius coupled coordinate.
- Route088 — symmetric Poisson/Bettin–Chandee route.
- Route089 — BV + BC root bridge to strict high-high parity.

Required hostile context:

- `outputs/G152/{RESULT,TRACE}.md`
- `outputs/G161/{RESULT,TRACE}.md`
- `outputs/G162/{RESULT,TRACE}.md`
- `outputs/G165/{RESULT,TRACE}.md` once it became available concurrently.
- `outputs/G166/{RESULT,TRACE}.md` once it became available concurrently.

G165 and G166 independently certify the Route088 smooth fixed-share Poisson→Bettin–Chandee off-zero lemma after two repairs: explicit smooth amplitude separation and correct handling of sub-unit natural frequency `H`. Both retain the Poisson zero mode and reject a verbatim use of BC determinant Corollary c1 for the plus equation without the reflected proof variant. Their central exponent is `39/40`.

The parent Route088/089 files were modified concurrently during G167 after G165/G166 returned. I detected the hash change and **re-read their current versions** before writing G167. The current Route088 status is `proved local lemma after two independent hostile audits G165/G166`; current Route089 likewise treats the root bridge as certified and leaves high-high/endpoint/global-zero-mode work open.

## Local source hashes at final read

- `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`  `00_RESEARCH_PROTOCOL.md`
- `6844ccd5d10fc4cccf651d1caa76239cd4ace9137e419a512c5854f950ae1576`  `tasks/G167.md`
- `76b254d71c7012782d40cc8ecb8e776bae93cc77421c4c1999aeb94c40900968`  Route070
- `2217baad4f125e9146a816c48cda363e046691ebb2468a26f8a2936f4ee235e6`  Route082
- `741e96f37a5a77c9107f5be92b237b24f8bf23e248013ada9e54f3c25057c55f`  Route085
- `0d94e1659f8dac15ff571454916a800c0b46fccc340c921f2c9d831caa29d864`  Route086
- `1aad200d0eb6cd86139c06f3ca44b0bb3731e89cdb2b69de58c492b7bd4ee9f6`  current Route088
- `2362b63ac798318b0e6d64761c437e41111e69d5d93c9619b9f44b3e8bb05a9e`  current Route089
- `b6acd16cdfec614977427f9343d399354b513ef72424ea06f6d4018146c52981`  G152 RESULT
- `01cb66e1e2876865db06de14d687d1fe79d18b7452b4174ad65949c8283215ed`  G161 RESULT
- `40558bd359d09337c83da71816cfb6a5f3c5aa03b8841d5bb59d684a7718681d`  G162 RESULT
- `0e2fbb98d9d68c30717f7733e2b21c1abcbef8c1740048052b090d91a420f89b`  G165 RESULT
- `e184e4e9eb8daac6855a0fe6b82b9f124233b9b72ac03616fb971ce163249354`  G166 RESULT

Cached primary sources:

- `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`  `literature/blomer_pascadi_2607.24311/main.tex`
- `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`  `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`
- `2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`  `literature/bettin_chandee_1502.00769_source`

## Current primary literature verification

### Pascadi, published GAFA 2026

Verified current publication status and theorem text for Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, published in GAFA on 2026-08-21, arXiv:2511.08445.

Important theorem facts checked:

- fixed modulus `c`;
- arbitrary complex coefficient sequences;
- fixed multiplier `a in (Z/cZ)^x`;
- general all-moduli critical-length fallback saving around `c^{-1/700}` (and a bounded-one-coefficient variant);
- factor-sensitive Theorem 7.1 with
  `(d M^3 N/c^3 + f M^2/c^2 + f/d^2)^(1/6)`;
- balanced semiprime/factorable example saving `c^{-1/12}`.

For G167 I used the strongest factor-sensitive theorem, not the weaker generic headline saving.

### Blomer–Pascadi, arXiv:2607.24311

Read the cached primary TeX. Exact balanced theorem:

`sum alpha_m beta_n S(am,n;c)`

is bounded by

`||alpha||||beta|| c^(1+o(1)) [N^(1/8)c^(-3/32) + N^(5/16)c^(-3/16) + N^(2/3)c^(-7/18)]`

for intervals of length at most `N<=c`, with fixed unit multiplier. At `N=sqrt(c)` this saves `c^{-1/32}`.

Also checked the explicit asymmetric theorem and the exceptional-spectrum large sieve. The latter is a spectral large sieve at a **fixed level q**; it is not a modulus average over the Route089 family `q=lcm(a1,a2)`.

### Wright, arXiv:2604.25177

Read cached primary TeX for *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*.

The relevant theorem bounds

`B(M,N,A;R)=sum alpha_m beta_n nu_a e(theta a bar(m)/(nR))`

with `(m,nR)=1`, `M << N^2`, and a fixed denominator factor `R`. The source explicitly states that when `R=1`, the theorem is Bettin–Chandee (7.2).

I also checked a source inconsistency: the theorem statement's third bracket term uses an `A^{-1/20}` factor whereas the final proof display has `A^{-3/10}`. I did not exploit the stronger-looking proof display.

### Bettin–Chandee primary source

Independently decompressed/read the cached primary TeX and checked:

- Theorem `thm:boundTri` with exponents `7/20` and `3/8` and conductor `(1+|theta|A/(MN))^(1/2)`;
- perturbation Remark `ptrmk`;
- determinant Corollary `c1` with difference equation `m1 n2 - m2 n1 = Delta`.

This independently confirms the source basis of G165/G166 and the statement that Wright `R=1` is not a new generic input.

### Dong–Robles–Zeindler, arXiv:2601.00292

The current source ecosystem still exposes the stale original abstract claiming an improved balanced fraction bound, but the authors' current correction explicitly says:

- a factor `L^2` was missed in equation (2.53);
- `L^5` becomes `L^7`;
- the rest of the argument remains valid;
- it **does not lead to the improved bound as claimed**.

Therefore I treated the advertised improvement as withdrawn and did not use it.

## Exact hostile derivation

### A. Start after the certified Route088 Poisson step

For fixed `g=(a,c)`:

`a=g a0`, `c=g c0`, `N=g N0`, with `g,a0,c0` pairwise coprime on squarefree Möbius support.

The exact nonzero phase is

`e(N0 h inv(c0)/a0)`.

In a fixed-share macroscopic box:

- `a0 ~ A/g`;
- `c0 ~ C/g`;
- `D ~ N/C`;
- natural `h` length `H_g ~ A/(gD) ~ AC/(gN)`;
- Poisson prefactor `D/a0 ~ gD/A`.

The zero frequency is retained as the Route088 local lattice main.

For proving failure of the current theorem interface, it suffices to analyze the generic unavoidable `g=1` component. I therefore set

`H=AC/N`, `D=N/C`.

### B. Direct completion is illegal with Möbius still present

Before Cauchy the variable to be completed carries `mu(c)`. Completing modulo `a` would require nontrivial control of the Fourier transform of a Möbius-weighted short interval. None of the cited fixed-modulus Kloosterman theorems provides this. Assuming such a transform estimate would import an unproved Möbius cancellation input.

Hence I used the strongest standard legal dispersion route: Cauchy in `c`, expand, then complete the unweighted `c`-sum.

### C. Cauchy and exact modulus

Schematic off-zero box:

`E ~ (D/A) sum_{c~C} mu(c) sum_{a~A,h~H} alpha_{a,h} e(N h inv(c)/a)`.

Cauchy:

`|E|^2 <= (D/A)^2 C Q`,

`Q=sum_c |sum_{a,h} ...|^2`.

Expanded pair `(a1,a2)`:

- `r=(a1,a2)`;
- `q=lcm(a1,a2)=a1a2/r`;
- because `a_i` squarefree, `q` squarefree;
- phase `e(N K inv(c)/q)` with
  `K=h1(a2/r)-h2(a1/r)`.

Generic `r=1`:

- `q=a1a2 ~ A^2`;
- `K=h1 a2-h2 a1`.

Pascadi requires `(N,q)=1`. This is not automatic. I **granted** it for the negative exponent test; nonprimitive states are extra work.

### D. Completion lengths

Smooth completion in `c`:

`sum_c W(c/C)e(NK inv(c)/q)
 = (C/q) sum_k hat W(kC/q) S(k,NK;q)`.

Thus:

- modulus `q ~ A^2`;
- completion length `R=q/C ~ A^2/C`;
- original Route088 frequency `H=AC/N`;
- determinant-index span `L~A H=A^2 C/N`.

High-high has `C>sqrt(N)`, so `L/R=C^2/N>1`.

Coefficient norms:

- completion index `||alpha_k||_2 << R^(1/2) N^o(1)`;
- determinant-index sequence has only `O(H^2)` populated values for a generic pair and `H<A`, so `||beta_K||_2 << H N^o(1)`.

At root:

`q~N`, `R~L~sqrt(N)=sqrt(q)`, but `H~1`, hence only O(1) populated determinant-index coefficients per pair.

### E. Complete K=0 diagonal

Literal diagonal gives `Q_diag << A H C`.

For all `K=0` configurations, write `a1=ru`, `a2=rv`, `(u,v)=1`; then `h1v=h2u`, so `h1=ut`, `h2=vt`, requiring `r >= A/H`. For each `r`, number of configurations is crudely

`(A/r)^2 * (H r/A) ~ A H/r`.

Sum over `r>=A/H` gives `AH log A`.

Thus

`Q_{K=0} << A H C N^o(1)`

and restored contribution

`E_{K=0} << sqrt(N C) N^o(1)`.

This is power-small for `C<=N^(1-delta)` but becomes main-scale as `C->N`, consistent with fixed-small-`d` obstruction. It is retained.

### F. Pascadi Theorem 7.1 substitution

For generic squarefree `q`, grant the favorable factorization `q=de` (`d'=1`) so `f=d`.

Use Pascadi longer/shorter variables

`M=L=A^2 C/N`, `N_pas=R=A^2/C`, `q=A^2`.

The factor is

`G(d)=d L^3 R/q^3 + d L^2/q^2 + 1/d`.

The ratio first/second coefficient is

`LR/q=A^2/N>1`

in strict high-high. With `A=N^alpha`, `C=N^gamma`, `s=alpha+gamma`,

`G(d) >= d N^(2s-3)+1/d`.

For `1<s<3/2`, even allowing a non-arithmetic continuous `d`, optimum is

`d=N^(3/2-s)`, `G_min=N^(s-3/2)`.

This deliberately favors smooth/factor-rich moduli more than the theorem actually permits.

Per modulus pair:

`Q_pair << (C/q) sqrt(R) H q^(1+o(1)) G_min^(1/6)`.

There are `A^2 N^o(1)` generic ordered pairs; the theorem is fixed-modulus and gives no cancellation across those `q`. After summation and outer Cauchy:

`E << N^(1/2) A C^(1/4) G_min^(1/12) N^o(1)`.

Exponent for Cauchy in c:

`E_c=3/8 +(13/12)alpha +(1/3)gamma`.

Opposite Cauchy orientation:

`E_a=3/8 +(13/12)gamma +(1/3)alpha`.

Best:

`E_best=3/8 +(13/12)min(alpha,gamma)+(1/3)max(alpha,gamma)`.

For `alpha,gamma>=1/2`, minimum is exactly root `13/12`.

For `s>=3/2`, the optimized factor is no longer <1 and the base exponent

`min(1/2+alpha+gamma/4, 1/2+gamma+alpha/4)`

is already >1.

Conclusion: empty high-high phase for `o(N/log N)`.

### G. Root saving threshold

At root, before the fixed-q saving is inserted, restored exponent is `9/8`. A hypothetical fixed-modulus critical saving `q^{-delta}` is square-rooted by outer Cauchy, and `q~N`, hence

`E_whole = 9/8-delta/2`.

Need `delta>1/4` to get below 1.

Exact rational checks run through Local Shell Python:

- Pascadi `delta=1/12` -> `13/12`.
- Blomer–Pascadi `delta=1/32` -> `71/64`.
- Pascadi generic `delta=1/700` -> `787/700`.
- bounded-coefficient `delta=1/276` -> `155/138`.

All exceed 1.

### H. Blomer–Pascadi asymmetric theorem

For the same orientation the explicit general bound contains

`M^(1/15)/q^(1/15)=(C/N)^(1/15)`.

After outer Cauchy, this unavoidable summand alone has restored exponent

`1/2+alpha+gamma/4+(gamma-1)/30`.

Opposite orientation swaps `alpha,gamma`. The minimum on the high-high quadrant is root

`133/120 >1`.

I also separately substituted the balanced theorem's three factors. At root they are exponents `-1/32`, `-1/32`, `-1/18`; the dominant theorem factor is `q^-1/32`, hence whole exponent `71/64`.

A grid/exact-rational spot check confirmed this exponent grows above root; e.g. at `(alpha,gamma)=(11/20,11/20)` the balanced-theorem substituted exponent is `857/720>1`.

### I. Wright mapping

Exact Route088 phase:

`e((N/g) h inv(c0)/a0)`.

Wright:

`e(theta a_W inv(m)/(nR))`.

Natural map:

- `m=c0`;
- `n=a0`;
- `a_W=h`;
- `theta=N/g`;
- `R=1`.

Cannot take `R=g`: inverse modulo `ga0` is not defined because `(c,a)=g` before reduction. Wright says `R=1` is BC (7.2), hence no generic new region.

A nontrivial fixed `R` requires restricting to `R|a0` uniformly. Prime/near-prime `a0` states forbid a nontrivial common fixed factor; therefore this does not cover Route089 high-high as a whole.

### J. Corrected DRZ

Did not use the stale abstract improvement. Current correction says missing `L^2` turns `L^5` into `L^7` and the claimed improved bound does not follow. Therefore no new high-high theorem arises from arXiv:2601.00292 in its corrected status.

## Hostile conclusion

I could not falsify the certified Route088 local root bridge. I **could** falsify the proposed hope that current 2026 bilinear-Kloosterman technology automatically extends it into Route089 strict high-high.

The obstruction is the theorem interface:

1. pre-Cauchy Route088 is a reciprocal fraction with a long Möbius coefficient;
2. current Pascadi/Blomer–Pascadi theorems require fixed-modulus complete Kloosterman sums;
3. the first standard legal transformation that removes the Möbius coefficient is Cauchy;
4. Cauchy creates `q=lcm(a1,a2)~A^2`, an `A^2` product-modulus family, a sparse second Kloosterman index, and an outer square root;
5. after restoring these losses, even the favorable balanced-semiprime `q^-1/12` saving gives exponent `13/12` at the root calibration;
6. therefore the current theorem provides no `o(N/log N)` strict high-high region through this interface.

A genuinely useful next theorem must average over the product-modulus family, retain Möbius cancellation before Cauchy, or attack the affine/binary Möbius residual directly. All zero modes, `K=0` diagonals, small-`d` boundary states, and the `d=1` centered atom remain in the global ledger.

## Finalization record

- `outputs/G167/RESULT.md` was frozen and SHA-256 hashed as
  `08b85fdca345df4623a34fb1f8c5277822b6f23ce23b4a92d480b608c5e6bf74`.
- An initial `python -m lws child-complete --help` query was accidentally run from the Goldbach workspace and failed with `No module named lws`; no workspace file was changed by that failed command. The query was rerun from `D:\Documents\tools\localshell-web-supervisor` with `PYTHONPATH=src`, yielding the required `--completion-ref` syntax.
- Final durable completion reference: `sha256:08b85fdca345df4623a34fb1f8c5277822b6f23ce23b4a92d480b608c5e6bf74`.
- LWS `child-complete` returned `durable_task_status=completed`, `generation=1`, `protocol_revision=4`, and `legacy_task_state=COMPLETED`.
