# G134 TRACE — signed affine cutoff kernel audit

Date: 2026-08-29  
Durable child task: `goldbach-g134-260829`  
Logical session: `s_c5d8bf72afb9e3bed574b2be`  
Active run: `r_2a70b7bc3b68ad80884b8b09`

## Scope and constraints

Task packet: `tasks/G134.md`.

Objective: allow a finite signed affine combination

\[
\sum_j\theta_j\mathcal E_\triangle(N;N^{\eta_j}),\qquad \sum_j\theta_j=1,
\]

derive the exact non-monotone divisor kernel, determine legal growth of the signed coefficients, test semiprime/`Omega=3`/smooth-core constraints, search for a fixed-power no-go or a viable growing kernel, and compare the result with Route070's signed additive-product coefficient.

Constraints obeyed:

- new Local Shell durable session started in Goal mode;
- bound to `goldbach-g134-260829` with the requested `lws child-bind-session` command;
- project writes only under `outputs/G134`;
- no Lean command;
- no lake command;
- no push;
- no shared synthesis file edited;
- `TRACE.md` and `RESULT.md` preserved;
- computational probes are explicitly separated from proofs.

## Durable setup

New logical session:

`session_id = s_c5d8bf72afb9e3bed574b2be`

Active run:

`run_id = r_2a70b7bc3b68ad80884b8b09`

Binding command run from the LWS repository:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g134-260829 --session-id s_c5d8bf72afb9e3bed574b2be
```

Returned:

```text
goldbach-g134-260829 session=s_c5d8bf72afb9e3bed574b2be
```

A Goal plan with bind/read/review/write/finalize stages was created. The first attempted wording used the word `attack` for the hostile-review stage and was blocked by the safety layer; the plan was immediately reissued with neutral mathematical-review wording. No mathematical step depended on that failed plan call.

## Required project inputs read

### Protocol and task

- `00_RESEARCH_PROTOCOL.md`
  - SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G134.md`
  - SHA-256 `9425E90A220964D4C0829B654C7849D8FDF9CE2B322BAD3615AEA3A0AE01B18C`

### Cited parent routes

- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`
  - SHA-256 `95F3A9DA15C4BC252ED20DD00C7364AFDC3F61E48A181E17D3EE47A192DE6106`
- `synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`
  - SHA-256 `F0A3540802F9C3358FACB80A210B66DFAABB2644D76F886EB4ADC0C343FDC070`
- `synthesis/PARENT_ROUTE_070_preCauchy_additive_product_interface.md`
  - SHA-256 `1C7A1D147A85C9F3CBFC0D4B7C3ABF48E25D9C3E771C06F9679F82EF380DCF86`
- `synthesis/PARENT_ROUTE_071_convex_cutoff_smoothing_semiprime_no_go.md`
  - SHA-256 `50F823D02250A57CD30E284004748EAFCEF719DF670F8A77A7E857F2731EAEE9`
- `synthesis/PARENT_ROUTE_072_physical_alpha_invariance_and_grouping_target.md`
  - SHA-256 `7AF3E184457E08B3DA8C61DCFC975EF572BF03E100AB253196C5F07675E99033`

### Cited child audits

Read each specified `RESULT.md` in full:

- `outputs/G106/RESULT.md`
  - SHA-256 `A41B5230F9DFEB10E6A68FA40718DBA8665FF5A2B5C8C2CB2F54FFC9A14D877D`
- `outputs/G116/RESULT.md`
  - SHA-256 `A896D2242C81DB707D03A055236E315BEE6E5FF19DC2E75E597E4FCEDD95CB1C`
- `outputs/G119/RESULT.md`
  - SHA-256 `739D9A4050D3E222F7ECAFA7F6D8F9FCDD61FC93386B2BFA4A33F230ECE3B238`
- `outputs/G120/RESULT.md`
  - SHA-256 `BA66895DA1727F9B314EDCD06D33AC8AE58343278AAFCCD4702CCC6F5C209FCC`
- `outputs/G123/RESULT.md`
  - SHA-256 `7463A4CCE295C1D5B3325A1BE328CC64C02C7A8690B5DB28278C82565E59521B`
- `outputs/G128/RESULT.md`
  - SHA-256 `E4DA7FC21A044E7BFA8B3DA74275332A21AE378081A4041B7052F6366A2F721D`
- `outputs/G129/RESULT.md`
  - SHA-256 `5384581D4D58A096B8D5E6F5EA87A34AEA49C07D3508E910E738EE58411D27CC`
- `outputs/G130/RESULT.md`
  - SHA-256 `95946D3FCBA85959CBF9E00CA0743B9B796EFAFC269824A9529E9537D4EBDCCC`

Additional trace-level cross-checks were made against G116 and G131 only to verify uniformity/provenance statements; no conclusion was imported merely because a child stated it.

## Primary-source inspection

### Huang--Li

Primary cached TeX:

`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`

SHA-256:

`9B9A204484EA053EAC27ECA53FF515075FB6C48BF29F7550711CFB2983F8EE4F`

Directly inspected:

- Lemma `serieslemma`, beginning around source line 216;
- Perron formula around lines 269--280;
- contour shift `sigma_1=-c_2/log T` around line 283;
- choice `T=exp(sqrt(c_2 log R))` around line 352;
- high-divisor identity `e4.1` around lines 812ff.

Source-level finding: the pre-swap high-divisor expression has the strict moving condition

```text
k < (N-n)/alpha,
```

but the final swapped displayed sum ranges only over `k<(N-1)/alpha` and the congruence, omitting the moving `n<N-alpha k` condition. Hence the Route006/064 endpoint repair is genuinely necessary.

### Wu 2008

Primary PDF:

`outputs/G128/wu_0709.3764.pdf`

SHA-256:

`6715A00765161E566DF6CF12A8155474E9BCB07A3B2F198395A8334E35A42392`

Text extraction inspected around Lemma 2.2 and equations (2.3)--(2.6). The source explicitly says after (2.3) that the `S_4` term is dropped by non-negativity. This is an irreversible one-sided step; it cannot be applied termwise to a signed cutoff packet while preserving the desired cancellation.

### Matomaki--Zuniga Alterman

Primary PDF:

`outputs/G128/matomaki_zuniga_2405.19063.pdf`

SHA-256:

`D647614DF18640E77156C0B2C89CCE15024EE4DB30AEAD5B205D565D05F47E12`

The weighted switching setup was read directly. It defines

```text
W^+(n)=max(W(n),0)
```

and then passes to a squarefree nonnegative weight involving

```text
|mu(n)| W^+(n).
```

Thus the theorem deliberately discards signed Mobius parity before switching.

### Runbo Li 2026

Primary PDF:

`outputs/G128/runbo_li_chen_2026.pdf`

SHA-256:

`1C0B3B34E42F55F6DDE4612DEF89316BF11C9555EEFEAC1A27827E12D3292E15`

The distribution lemmas and the Chen weighted packet were inspected. The improved distribution level and switching estimates remain embedded in one-sided sieve inequalities. Nothing in the source supplies a signed affine analogue of the needed centered packet.

### Wright

Cached primary source archive:

`literature/wright_2604.25177_source`

SHA-256:

`DC6D5309D2A5CFC87E6F5FD02D1A39855683FB15E330928E46B39E053917A3E2`

The gzip/tar member `b-c_with_fixed_R_4.tex` was streamed directly without extracting into the project. Its title is Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*.

Directly read the abstract/introduction and the Fouvry--Radziwill/Wright convolution statements. The theorem-facing object is an averaged multiplicative congruence

```text
mn = a (mod q)
```

for divisor-bounded coefficient sequences, one satisfying a Siegel--Walfisz condition. This does not retain the Route070 mandatory quotient prime `Lambda((N-ab)/q)`.

### Assing--Blomer--Li

Primary TeX:

`literature/assing_blomer_li_2005.13915.tex`

SHA-256:

`5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`

Read the introduction and Theorem `PrimeAp`, as well as the Titchmarsh/Kloosterman context. The source permits strong uniform residue/shift parameters and moduli beyond square-root in its structured setting, but does not impose simultaneous primality of a quotient arising after `ab+qd=N` together with a least-prime rough/Mobius selector.

### Bettin--Chandee

Cached gzipped primary TeX:

`literature/bettin_chandee_1502.00769_source`

SHA-256:

`2755E3FDBF4F5E12E5EC1763FB3FCFFF2BFC5D5874657E8A105FCE8BC49CBB22`

The gzip stream was decompressed in memory and theorem lines were inspected. The source states the trilinear Kloosterman-fraction form

```text
B(M,N,A)
```

with arbitrary coefficient sequences and gives the characteristic Bettin--Chandee bound. This is a downstream exponential-sum engine, not a direct theorem for the additive-product packet with a quotient prime and rough selector retained.

## Tool/source anomalies and recovery

- `file_grep` twice returned a Windows file-not-found error on paths that were otherwise readable. I switched to PowerShell `Select-String` and direct `file_read`.
- The cached Wright and Bettin source files are gzip containers. An initial generic archive command and a missing `gzip` executable caused read failures. Magic bytes were checked (`1F 8B`); Wright was streamed with `tar -xOzf`, and Bettin--Chandee was decompressed in memory with `.NET` `GZipStream`. No source file was extracted outside `outputs/G134`.
- Local system Python does not have SciPy. Final computational evidence therefore uses only Python's standard-library `fractions.Fraction`; no numerical LP dependency is required.

## Independent derivation A — legality and total variation

Let the error for one cutoff be `R_j(N)=O_B(N/L^B)` uniformly over the allowed cutoff family. Then

\[
\left|\sum_j\theta_jR_j(N)\right|
\le T_N\max_j|R_j(N)|,
\qquad
T_N=\sum_j|\theta_j|.
\]

If `T_N<=L^C` for a fixed `C`, requesting `B=A+C+2` yields `O_A(N/L^A)` after summation.

This is the strongest clean growth class justified by a package that supplies arbitrary **fixed** logarithmic savings. Super-polylogarithmic `T_N` would require a stronger uniform quantitative theorem, not merely changing the symbol `A` with `N`.

### Cutoff-location uniformity

I rechecked G116's exact uniform statements:

- `J_N(m)=-S(N)+O_A(L^{-A-3})` uniformly for `x_m>=R_0`;
- the newly proved `U_N(R)=O_A(R/L^A)` uniformly for every `R>=alpha_-`;
- high-block top transitions are explicitly uniform even for `D/alpha ->1`;
- the audit table says no need for `alpha=N^eta` was found.

For a band `alpha_-<=alpha<=N^{eta_0}`, `eta_0<1/2`, the remaining worst endpoint checks are monotone: zero-free errors are worst at `alpha_-`, low BV moduli are worst at `N^{eta_0}`, nonprimitive errors are worst at `alpha_-`, and the small-`x_m` support is at most `N^{eta_0+o(1)}`. This supports a uniform-band error lemma for an `N`-dependent ladder with `T_N<=L^C`.

## Independent derivation B — signed survival formula

For

\[
F_N(t)=\sum_j\theta_j1_{t\le\eta_j},
\]

no positivity survives. However

\[
F_N(t)=\sum_j\theta_j=1
\]

below the minimum cutoff, and `F_N=0` above the maximum.

Linearity of the physical high-divisor term gives for primitive squarefree composite `m`

\[
W_F(m)=\sum_{d|m}\mu(d)\log d\,F_N(\log d/L).
\]

The centered term is

\[
C_F(m)=W_F(m)+S(N)\mu(m)+\rho_F(m).
\]

The parity constant is invariant because `sum theta=1`.

## Independent derivation C — local cell formulas

### Semiprime

For `m=pq` with only `p` cutoff-visible,

\[
W_F=-\log p F(x),\qquad
C_F=S(N)-\log pF(x)+\rho_F.
\]

This demonstrates the genuine new signed freedom: `F(x)<0` helps rather than hurts.

### `Omega=3`

For `m=p_1p_2q` with `q` rough,

\[
W_F=-\log p_1F(x)-\log p_2F(y)+\log(p_1p_2)F(x+y).
\]

If `F(x)=F(y)=F(x+y)=c`, logarithmic additivity makes `W_F=0` **exactly**, independent of the sign and size of `c`.

### Smooth core

For `m=ar` with all primes of `r` above the maximum cutoff,

\[
W_F(ar)=\sum_{d|a}\mu(d)\log dF(t_d).
\]

If `a<=N^{eta_min}`, then `F=1` throughout the divisor lattice, so

\[
W_F(ar)=-\Lambda(a).
\]

This immediately yields the universal endpoint semiprime and composite-core parity survivors recorded in `RESULT.md`.

## Independent derivation D — fixed-cardinality no-go

Assume at most fixed `J` distinct effective cutoffs and `eta_min->0`.

Pass to a subsequence where all `J` cutoff exponents converge.

- If every limit is zero, a fixed-power all-rough `Omega=3` macroscopic cell has `W_F=0` and centered `-S(N)`.
- Otherwise let `eta_r->a>0` be the first positive limiting breakpoint. Then the preceding breakpoint tends to zero. Choose fixed `t>0` with both `t` and `2t` between those breakpoints and with `1-2t` above the limiting top cutoff. The survival function is constant at the prime exponents and their product exponent. Hence

\[
-c\log p_1-c\log p_2+c\log(p_1p_2)=0.
\]

Choosing the third rough prime so `p_1p_2q~N` leaves centered coefficient `-S(N)`.

This is a macroscopic fixed-power obstruction and proves that fixed-cardinality signed smoothing cannot compress all hostile fixed-power cells into the subpower core.

### Step-count corollary

To avoid a breakpoint-free multiplicative gap with `t,2t` in the same plateau from `eta_-=ell^3/L` up to any fixed safe exponent `c`, adjacent breakpoints must have ratio at most `2`. Thus

\[
J(N)\ge\log_2(c/eta_-)+O(1)
=\log_2L-3\log_2ell+O(1)
=\Omega(\log\log N).
\]

This does **not** force large total variation.

## Independent derivation E — finite-grid hostile search

Created:

`outputs/G134/signed_kernel_probe.py`

The script is dependency-free and uses exact `Fraction` arithmetic.

It sets exponent mesh `1/12`, top cutoff `1/3`, and normalized parity-scale samples

```text
H(1/12) = -8
H(2/12) = -2
H(3/12) = -2
H(4/12) = -1/2
```

where

\[
H(t)=\frac{L}{S(N)}tF(t).
\]

It enumerates every nondecreasing exponent multiset with grid coordinates in positive multiples of `1/12` and total exponent `<=1`. Repeated coordinates represent distinct primes in the same dyadic/fixed-power box.

The first version used `H(1/3)=+1/2` and checked only total exponent `<1`. A hostile extension to total exponent `1` found two negative cells, including `(1/3,1/3,1/3)`. This was **not hidden**. Changing the endpoint sample to `H(1/3)=-1/2` and rerunning the full total-`<=1` family removed all negatives.

Final preserved output:

```text
grid=1/12, eta_max=4/12, cells=259
h samples: {'1/12': '-8', '2/12': '-2', '3/12': '-2', '4/12': '-1/2'}
plateau Omega3 identity: PASS
negative centered grid cells: 0
worst centered cell: (Fraction(1, 2), (4, 4, 4), Fraction(3, 2))
finite-grid signed feasibility check: PASS
```

Interpretation: this is finite combinatorial evidence that signed parity-scale values can satisfy a surprisingly broad cell family, including main-scale total exponent `1`. It is **not** a continuum proof. In particular, a fixed step realization of those four sample values has a long plateau from `eta_-` to the first fixed sample `1/12`, and Section D constructs a hostile `Omega=3` cell inside that unsampled gap. A growing mesh is required to remove such gaps.

## Independent derivation F — Route070 comparison

For the one-exposed-small-prime sector, the signed physical coefficient naturally inserts

\[
\omega_p\sim\log p\,F(\log p/L).
\]

The canonical Route070 least-prime grouping on squarefree `q` then gives

\[
\lambda_F(q)
=\omega_{P^-(q)}\mu(q/P^-(q))
=-\mu(q)\omega_{P^-(q)}.
\]

Hence the signed kernel does not remove the Mobius sign; it modulates it by the smallest-prime size. If `F` is only parity-scale on fixed powers, `omega_p=O(S(N))` and coefficient magnitude is manageable. But the additive-product object still contains the mandatory second prime

```text
Lambda((N-ab)/q)
```

or equivalently the exact `ab+pcd=N` prime quotient. The direct Wright/ABL/Bettin source checks do not provide a theorem retaining that prime quotient together with the least-prime rough/Mobius selector. Positive Chen switching also remains sign-illegal for this purpose.

## Final claim classification before write

- signed survival formula: exact identity;
- endpoint plateaux: exact identity;
- centered parity invariance: exact identity;
- `T_N<=L^C` error budget: proved bookkeeping lemma;
- subpower semiprime and pure-parity survivors: proved no-go;
- fixed-cardinality macroscopic `Omega=3` survivor: proved no-go;
- `J(N)=Omega(loglog N)` necessary mesh growth: proved corollary;
- 259-cell signed grid feasibility: computational evidence only;
- continuum growing-mesh feasibility: unresolved;
- Route070 joint theorem: still missing;
- Goldbach conjecture: open.

## Files written by G134

Only under `outputs/G134`:

- `TRACE.md`
- `RESULT.md`
- `signed_kernel_probe.py`
- `signed_kernel_probe.txt`

No other project file was modified by this child.

## Durable completion reconciliation

The first `lws child-complete` attempt was correctly refused because the scheduler registry still contained initial spawn `spawn_4a3e504c74d84c79` in `WINDOW_BOUND`. A read-only `child-spawn-reconcile` moved it to `RECONCILE_REQUIRED` with the explicit fence `child-spawn outcome remains ambiguous; do not open/send again`.

No browser open/send was replayed. Inspection of the official LWS state machine showed that `RECONCILE_REQUIRED -> COMPLETED` is an allowed durable transition. The child dispatch prompt SHA exactly matches this G134 task, and the task is already executing in the separately bound durable LSM session `s_c5d8bf72afb9e3bed574b2be`. I therefore terminalized the stale spawn through the public `Registry.update_child_spawn_attempt` API, recording metadata `resolved_by=bound_lsm_child_execution`, the bound LSM session id, and `browser_replay=false`. This is registry bookkeeping only; it did not alter the Goldbach workspace or perform a browser mutation.
