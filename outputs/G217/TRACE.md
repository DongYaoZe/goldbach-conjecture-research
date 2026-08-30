# G217 TRACE — independent hostile one-sided high-high audit

Date: 2026-08-30  
Durable child: `goldbach-g217-260830`  
Logical session: `s_c8c384c5fb86f3bd8935be63`  
Session run: `r_3d4bdd62a13496efaf1229e3`  
Goal plan: `25f8b6118aa2437cb71c95b2e57d13e6`

## Protocol / isolation

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G217.md` before substantive work.
- Started a new Local Shell durable logical session, created a Goal plan, and bound it to `goldbach-g217-260830`.
- Project writes were confined to `outputs/G217/`.
- No Lean/lake command was run.
- No push, reset, clean, rebase, or other destructive git operation was run.
- No Route099 statement was accepted as a premise.

## Source provenance frozen before writing

SHA-256:

- `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`  `00_RESEARCH_PROTOCOL.md`
- `CA5800FC0B88CFC0233DEA480EDB5DBE9B11A433D6172ADAD4C4E6FAF8569328`  `tasks/G217.md`
- `FD1E9952719CC89FB19BC0EE4A96EABDD0A4D03C1BE894FA53AA74E762D8C980`  Route010 exact joint margin extremizer
- `741E96F37A5A77C9107F5BE92B237B24F8BF23E248013ADA9E54F3C25057C55F`  Route085
- `0D94E1659F8DAC15FF571454916A800C0B46FCCC340C921F2C9D831CAA29D864`  Route086
- `ADEAFB35242AF37116D584A7799712590AA0A5A36F1784100329161DBF7FDE5F`  Route091
- `B705308D293EC06F5C304E512433E8539A4736878B376C0A5336EFE24645724C`  Route099
- `D2EB9A04454501D315555A54562C05694A5C9F70F838322CF7AA2684EF8F9ED0`  Route100
- `8671CDA13FE9A4E5699E34244F534B19EFE2FE6E93F4725DF786E4D5CE332BDC`  Route101
- `A41B5230F9DFEB10E6A68FA40718DBA8665FF5A2B5C8C2CB2F54FFC9A14D877D`  G106 RESULT
- `A896D2242C81DB707D03A055236E315BEE6E5FF19DC2E75E597E4FCEDD95CB1C`  G116 RESULT
- `34860E4F45C67F87C301E340034A9D559CDC0AAA72EB68273791D571BBEF1CD5`  G170 RESULT
- `2C953714856A02F3FF146205D523694B1DA01592B903D945F2E63A3FF183EBB4`  G171 RESULT
- `E3013B29FA2E0FE2D7855051DB71C64854DED5D812760A9EFFE3DF7F88A9D198`  G219 RESULT, read only after the independent reconstruction as a sibling cross-check
- `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`  `literature/murty_vatwani_chowla.pdf`

## Primary-source check

Read `literature/murty_vatwani_chowla.pdf` directly with PyMuPDF text extraction, not OCR. Proposition 3 on PDF p.5 / journal p.115 states the Möbius Bombieri--Vinogradov estimate needed by the low-`a` centered progression:

- sum over `q <= x^(1/2)/(log x)^B`;
- maximum over every residue `a (mod q)`;
- maximum over `y<=x`;
- `x/(log x)^A` total bound;
- no reduced-residue hypothesis.

A first extraction attempt hit only a terminal GBK encoding problem when printing a `<<` Unicode character; the second ASCII-escaped extraction succeeded. This did not affect the source contents.

## Independent reconstruction sequence

### 1. Global ledger

Re-derived from Route085 and Route010:

`E_triangle = R_cent,m + O_A(N L^-A)` at `R=exp(ell^3)`, and a Goldbach counterexample forces

`R_cent,m <= -(e^gamma-o(1)) N/L`.

Then re-derived Route086 coefficientwise from

`Lambda = mu*log`, `Lambda+S mu = mu*G_N`,

so

`T_N = sum_{ab+cd=N} mu(a)mu(c) log b G_N(d) = S N + R_cent,m + small`.

### 2. Low-a packet

Recombined the whole `c,d` convolution before localization:

`L_a = P_R + S M_R`.

- `P_R`: prime maximal BV plus G106 `mu/phi` coefficient sums gives `S N+small`.
- Checked nonprimitive `a`: von-Mangoldt support forces a unique prime-power base; total `R polylog`.
- `M_R`: Abel in the progression variable gives only `log(N/a) max_y |B_a(y)|`, with no factor `a` or `R`; direct Murty--Vatwani Prop.3 then gives arbitrary-log smallness after summing moduli.

Conclusion `L_a=S N+small`.

### 3. Low-c packet

Recombined `a,b` to `Lambda`. The `d>1` part is the same prime progression; the centered `d=1` part with `c<=R` is absolutely `O(S R L)`. Conclusion `L_c=S N+small`.

### 4. Low-low overlap

For fixed `a,c`, checked progression density `g/a`, `g=(a,c)`, and after `y=cd`, exact density `dy/[a,c]`.

Checked physical weight unimodality; one progression differs from its density integral by `O(L^2)`. Total discretization `O(R^2L^2)`.

Re-expanded central cumulative kernel as

`J_R=K11+A_X K01+A_Y K10+A_XA_Y K00`.

- `K11` has the Route091 double residue `S(N)`.
- `K10,K01,K00` have no final residue.
- Retained G170/G171 growing-target restriction to actual shrinking contours.
- Independently identified that the sharp `1/s`, `1/t` kernels require finite Perron rather than absolute truncation.

After this independent derivation, read G219; it had independently supplied exactly that finite-Perron repair and reached the same low-low conclusion. Endpoint collars and the low-low centered atom are subpower/polylog small.

Conclusion `L_ac=S N+small`.

### 5. Inclusion-exclusion

Exact set identity:

`U_R=L_a+L_c-L_ac=S N+small`.

Subtracting from `T_N` gives the raw strict-high-high residual

`H_R=R_cent,m+small`.

No shell principal term remains.

### 6. Sign audit

On nonzero Möbius support, `a,c` squarefree and

`sign = mu(a)mu(c)=(-1)^(Omega(a)+Omega(c))`.

`log b>=0`; `b=1` is zero; `G_N(d)>0` including `d=1` because `S(N)>0`.

First negative total Omega is 3: `(1,2)` or `(2,1)`. Total 4 is positive. Total 5 is negative.

### 7. Hostile test of the proposed higher-Omega sieve hierarchy

Constructed independently:

- `M=N/2`, `P=N^(1/4)`;
- distinct primes `a,q in [P,2P]`, excluding 2,3,5 and target divisors;
- `c=30q`, so `Omega(a)+Omega(c)=1+4=5`, `mu(a)mu(c)=-1`;
- parity forces `b=2e`, equation `ae+15qd=M`;
- take `d in [M/(60q), M/(30q)]` and the unique residue `15qd=M mod a`;
- number of such `d` is `M/(60aq)+O(1) >> N^(1/2)`;
- `b,d~N^(3/4)`, hence each weight is `>>L^2`;
- summing prime reciprocal masses gives `N L^2*(1/L)^2 >> N`.

Therefore one fixed total-Omega=5 negative anatomy is N-scale. Generalized by replacing 30 with a fixed squarefree even coefficient carrying any desired odd number of fixed primes, yielding N-scale negative examples for every odd total Omega >=3.

This is a proof-level counterexample to the blanket `Omega>=5 => o(N/L)` expectation, not a numerical heuristic.

## Hostile corrections to Route099 interpretation

- Cumulative `S N` is one main, never an extra main to add to Route085.
- Same-parity cells are termwise favorable but cannot all be discarded if a sharp lower bound is sought.
- `H_R^-` can be N-scale, so `H_R>=-H_R^-` is useless at the target scale.
- Total Omega count alone does not measure sieve density when fixed small prime factors are allowed.
- Prime--semiprime is the first negative layer, but not the only large negative layer.

## Final status

- Structural raw high-high reduction: PASS with explicit contour/Perron repairs.
- Counterexample residual threshold: exact `e^gamma N/log N` scale imported from hostile-audited Route010.
- Total-Omega>=5 automatic negligibility: REFUTED by an explicit total-Omega=5 N-scale family.
- Goldbach: OPEN.

RESULT hash and durable completion are appended only after the RESULT file is frozen.

## Freeze record

- `RESULT.md` SHA-256: `E86F5EEBC5A2B8D1D01D3EDDE63CC031BD7C9E57037C209BC92B87FAB4B42539`
- `git diff --check -- outputs/G217`: clean at RESULT freeze time.
- RESULT was not modified after this hash.

## Durable completion / stale-spawn recovery

- Initial `child-complete` was blocked by pre-existing spawn `spawn_6c6bc7db20814b24` in state `ARMED`.
- `child-spawn-reconcile` could not legally move `ARMED -> RECONCILE_REQUIRED`; no browser mutation or prompt resend was performed.
- Read-only inspection confirmed the spawn had never acquired a window, conversation URL, or worker and therefore had never reached prompt submission.
- The exact current conversation URL could not be safely inferred from Chrome because the visible active tab had already rotated to another Goldbach child; no URL was guessed and `child-adopt` was not misused.
- Following the completed G220 no-replay precedent, the official `Registry.update_child_spawn_attempt` API applied the explicitly allowed `ARMED -> FAILED` transition with `manual_superseded=true`, `do_not_replay=true`, and the frozen RESULT hash.
- A second official `child-complete` then succeeded: durable task status `completed`, legacy state `COMPLETED`, completion ref `sha256:E86F5EEBC5A2B8D1D01D3EDDE63CC031BD7C9E57037C209BC92B87FAB4B42539`.
