# G672 TRACE — end-to-end H4 target-sieved ratio deletion integration

Date: 2026-08-31  
Durable child: `goldbach-g672-260831`  
Logical session: `s_82af3cb8b45a04788ec49294`  
Goal plan: `8fdaca09526f494a8584dbccef1602dd`

## 0. Protocol / isolation

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G672.md` before substantive work.
- Started a new Local Shell durable logical session in Goal mode.
- Located the exact persisted LWS assignment in the registry rather than guessing the date suffix: `goldbach-g672-260831`, parent `goldbach-wave29-260831`, dispatch `dispatch_eed3fb350dfe417d`.
- Bound the durable child to this logical session with the official `child-bind-session` command.
- Write scope: `outputs/G672` only.
- No Lean/lake command.
- No push.
- No target averaging is used in the proof. Uniformity in the fixed adversarial target is used only to sum the deterministic physical outer one-count family after applying the theorem row by row.
- No sibling G672 output existed or was read. Neighboring G668--G674 **task packets only** were read to understand the wave interface; no neighboring RESULT/TRACE was imported as a conclusion.
- Exact finite computation was not needed for the proof; no finite experiment is used as infinite evidence.

## 1. Task interpretation

G672 is not asked to prove a new target-sieved Möbius BV theorem. Route326 is already hostile-certified after G644 + strict-blind G654, with G655 explaining why the naive finite Euler architecture does not independently reproduce it.

The task is the integration question:

> Does the Route326 statewise ratio deletion survive restoration of every `(d,e)` state, every legal H4 factor/localizer cell, the physical outer one-count family, and the punctured tau integral, with only fixed logarithmic losses and without `tau(c)` or `N^{o(1)}` at logarithmic precision?

A second required interface is Route302: quantify how its integrated `h_tau(1)` support deletion coexists with the physical `(d,e)` ratio survivor without silently identifying two different decompositions.

## 2. Project sources read directly

Controlling synthesis / hostile audit files:

- `synthesis/PARENT_ROUTE_261_hostile_certified_H4_all_tau_primitive_collapse_and_recentering.md`
- `synthesis/PARENT_ROUTE_278_hostile_certified_repaired_H4_punctured_tau.md`
- `synthesis/PARENT_ROUTE_287_hostile_certified_repaired_H4_target_gcd_descent.md`
- `synthesis/PARENT_ROUTE_302_hostile_certified_H4_integrated_h1_support_deletion.md`
- `synthesis/PARENT_ROUTE_326_hostile_certified_H4_target_sieved_Mobius_BV_ratio_deletion.md`
- `outputs/G609/RESULT.md`
- `outputs/G618/RESULT.md`
- `outputs/G619/RESULT.md`
- `outputs/G629/RESULT.md`
- `outputs/G636/RESULT.md`
- `outputs/G637/RESULT.md`
- `outputs/G647/RESULT.md`
- `outputs/G644/RESULT.md`
- `outputs/G654/RESULT.md`
- `outputs/G655/RESULT.md`

The long ancestry read had one shell-output truncation, but all theorem interfaces used in the final proof were then re-read from their controlling synthesis files or focused line ranges. No mathematical assertion in RESULT relies on an unseen truncated tail.

## 3. Direct primary-source audit

### 3.1 Granville--Shao 2018

Read the cached published primary file:

`outputs/G654/sources/granville_shao_2018.pdf`

SHA-256:

`C4A8EE0B92DD8E8071148369C4CD2B7223B0A43770DCCB951E03007CF0D57F58`.

Also read the extracted primary text around Theorem 2.1. Relevant direct checks:

- the paper explicitly says Theorem 1.1 is inconvenient for a function whose definition depends on the current `x` and that Section 2 gives uniform versions;
- Theorem 2.1 takes the current-scale `f in C`, sets `Q=x^(1/2)/(log x)^B` with `B>A+5`, and deduces the BV conclusion from its stated prime-supported BV and Siegel--Walfisz hypotheses on the displayed scale ranges.

This is the source interface Route326 uses for `f_c(n)=mu(n)1_(n,c)=1`.

G672 does not re-prove Granville--Shao or Route326; it verifies the uniform theorem shape needed for the end-to-end restoration.

### 3.2 Murty--Vatwani 2018

Read the cached primary file:

`outputs/G654/sources/murty_vatwani_chowla.pdf`

SHA-256:

`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

Directly checked Proposition 3 in the extracted text. It states the bare Möbius maximal BV theorem with

`q <= x^(1/2)/(log x)^B`,

maximum over all residue classes and maximum over all endpoints `y<=x`.

This is one of the inherited inputs inside Route326's proof. G672 does **not** commit G619's old error of applying this bare theorem directly to `mu(n)1_(n,c)=1`.

No withdrawn/corrected theorem is used positively.

## 4. Exact algebra rechecked for the integration

Start with

`k E + a n = c`, `(a,c)=1`, nonzero Möbius support.

Define

`d=(E,c)`, `e=(k,c/d)`.

Inherited exact identities:

- `E=d E1`;
- `k=e k2`;
- `n=de n2`;
- `c=de c2`;
- `k2 E1 + a n2 = c2`;
- `de=(kE,c)=(n,c)`.

Sign/phase:

`mu(E)mu(n)(k/E)^(itau) = mu(e)mu(E1)mu(n2)(e/d)^(itau)(k2/E1)^(itau)`.

Important chronology:

- `mu(d)^2=1` is an exact cancellation of two physical copies. `mu(d)` is not a later cancellation resource.
- `mu(e)` survives exactly once.
- outer physical signs, including `mu(u)`, primitive-collapse `mu(g)g^(-itau)`, and inherited kappa/orientation/root-number factors, remain syntactically attached. The ratio deletion does not claim a gain from them.

Selectors inherited from Route287/G619 include

- `(d,e)=1`;
- `(de,E1 n2)=1`;
- `(E1,c2)=(k2,c2)=(a,c2)=(a,k2)=1`;
- `(a,E1)=1`;
- `(E1,c)=1`;
- `(n2,c)=1`.

The last selector is decisive for the theorem interface; Route326, not bare Möbius BV, is required.

## 5. Localizer / physical-coordinate transport

Descended scales:

`K'=K/e`, `E'=E0/d`, `Y'=Y/(de)`, `c'=c/(de)`.

Balance remains `K'E' ~ aY' ~ c'`.

Physical product/ratio coordinates transform exactly as

`m=de m'`, `z=z'+log(e/d)`.

Consequences used:

1. product-cell transport is a constant dilation;
2. ratio-cell transport is a constant translation;
3. normalized mixed localizer seminorms are preserved under the descent itself;
4. multiplying by `exp(i tau z')` costs only a fixed `L^(D R)` factor for a fixed derivative order on `|tau|<=L^D`;
5. the state phase `(e/d)^(itau)` has modulus one;
6. `log(e k2)` costs one fixed logarithm.

No smoothing across gcd states is attempted.

## 6. Fixed polynomial-target exponent across all retained states

Let the large-target-gcd cutoff be `0<eta_g<1`.

On a strict macroscopic H4 cell,

`Y=N^(delta+o(1))` with fixed `delta>0`, and `a=N^o(1)`, `c~aY`.

For any fixed epsilon>0, eventually

`|c| << Y^(1+epsilon)`.

For `de<Y^eta_g`,

`x_{d,e}=Y/(de)>Y^(1-eta_g)`.

Therefore

`|c| << x_{d,e}^K_eta`,

with one fixed

`K_eta=(1+epsilon)/(1-eta_g)`.

This is uniform in `(d,e)` and in the physical outer row. On the fixed legal macroscopic cell family, take the maximum fixed polynomiality budget if needed.

The `N^o(1)` slope is used only for this polynomial comparison; it does not appear in a final logarithmic error.

Also

`log(Y/(de)) ~ log Y ~ log N`

uniformly on `de<Y^eta_g`.

## 7. Correct order of logarithmic choices

This was the main hostile integration issue.

For a desired final `A`:

1. choose `J(A),D(A)` from Route278/G609;
2. fix the legal mixed seminorm class;
3. collect G609's fixed outer restoration exponent `C_out`;
4. collect a fixed `C_BV(D)` for all inherited smooth/log/Mellin/Fourier variation in the theorem-facing `n2` weight;
5. reserve two logs for the complete `(d,e)` harmonic restoration;
6. if using a crude absolute tau integration, reserve `D` logs for the band length;
7. choose an internal source accuracy `A_*` larger than all of these costs;
8. only then choose one Route326 exponent `B=B(A_*,K_eta)`.

This `B` is fixed across all `(d,e)`, all legal cells, all rows, and all tau in the material band.

A state satisfying

`E0/d <= sqrt(Y/(de)) (log(Y/(de)))^(-B)`

then contributes at natural state scale

`<< Y/(de) L^(-A_*)`.

## 8. Why complete target-state restoration is only logarithmic

The legal states are a subset of squarefree disjoint prime assignments. Therefore

`sum_legal 1/(de) <= prod_{p|c}(1+2/p)`.

Then

`prod(1+2/p) <= (sum_{r|c}1/r)^2 <= (1+log|c|)^2 << L^2`.

This is the central end-to-end observation:

- do not restore statewise errors by the cardinality of the state set;
- retain their natural `1/(de)` scale;
- the entire state family then costs only two fixed logarithms.

No `tau(c)`, `tau(c)^2`, `3^omega(c)`, or generic `N^o(1)` is charged against Route326's arbitrary-log saving.

## 9. Outer H4 and tau restoration

G609 supplies:

- physical `u` one-count of length `~X`;
- `g=(Bu,C)` deterministic for each `u`, not a separate family;
- remaining tensor/localizer/kappa bookkeeping fixed-log;
- mixed seminorm uniformity for the actual `m`-dependent Fourier kernel.

The punctured band has length `O(L^D)`. Paying it absolutely is safe because `D` was reserved before choosing the internal Route326 accuracy.

Combining the state `L^2`, outer `L^C_out`, weight `L^C_BV(D)`, and tau `L^D` costs gives the final integrated ratio-good error

`O_A(XY L^(-A))`.

This is row-by-row use of a target-uniform theorem, not target averaging.

## 10. Exact physical survivor

Route287 independently deletes

`de >= Y^eta_g`

with fixed-power saving. On `Y=N^(delta+o(1))` this is

`XY N^(-delta eta_g+o(1))`.

This large-de argument may use an `N^o(1)` state count because it is paid against a fixed power. That is separate from the arbitrary-log ratio deletion.

The exact ratio-good condition is

`E0/d <= sqrt(Y/(de)) ell_de^(-B)`, `ell_de=log(Y/(de))`.

Its exact complementary state condition is

`de<Y^eta_g` and

`E0/d > sqrt(Y/(de)) ell_de^(-B)`.

Algebraically:

`d/e < (E0^2/Y) ell_de^(2B)`.

Every exact selector and sign from Sections 4--5 remains attached to the survivor.

## 11. Route302 compatibility audit

Route302 says the analytic convolution face `h_tau(1)=1` samples primitive residual coordinate `E'_prim=1`; after undoing Route261 it corresponds to original physical `E_phys=g=(Bu,C)`. The balanced hard primitive cell has `E'_prim~E0'->infinity`, so the full integrated face is zero and the punctured contribution is arbitrary-log small after central/tail restoration.

Crucial guardrail derived in G672:

**Do not rewrite Route302 as `E1 != 1` after the `(d,e)` descent.**

Reasons:

1. `h_tau(1)` is an analytic convolution face, not coefficientwise the literal primitive divisor-1 summand;
2. after target-gcd descent, a physical tuple can have `E1=E'/d=1` with `E'=d>1`, which does not make it the analytic h1 face.

Safe aggregate statements:

- physical `(d,e)` representation: full punctured H4 equals the ratio survivor plus certified errors;
- analytic `Lambda_tau*h_tau` representation: full punctured H4 equals the h1-removed aggregate plus certified error.

Their difference is small at the aggregate scale, but no new literal termwise intersection is asserted.

## 12. Final theorem classification

New G672 theorem-level statement:

- **proved_lemma from hostile-certified inputs:** the complete physical ratio-good H4 region restores with `O_A(XY L^-A)` and no target-divisor `N^o(1)` loss;
- **proved_lemma:** one fixed `B` suffices after the final H4 log budgets are fixed;
- **proved_lemma:** exact complementary survivor is `de<Y^eta_g` and `d/e<(E0^2/Y)(log(Y/de))^(2B)` with all selectors;
- **proved_lemma:** Route302 and Route326 are aggregate-compatible but not a literal shared-state intersection.

Still open:

- cancellation in the complementary fixed-target two-Möbius Type-II survivor;
- whole H4;
- binary Goldbach.

## 13. Provenance hashes

- `00_RESEARCH_PROTOCOL.md`: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G672.md`: `54F2BBED58177B5C7A0B19902DFB545590F88FD2C3CE6ED2E6586A82CD6D8874`
- Route261: `799DB30E92EC56584904115084E312BBE330A7183305C6D9EAE002D7911C8426`
- Route278: `38E4D89BEA102DA4ED496C7A4A9B89406EE570A193298C2A1EB09937998B312A`
- Route287: `DCCB9B6BE0A7A388BC705DC5F7A994D015877ACDF9842264E341B52304E6AAB5`
- Route302: `DE9160F8AB8FC9F9A622AFBBFA88154EC71FFA5AF5DAA20E6B7FF6095F89A17D`
- Route326: `C7A2AF0EEC1A258F5303C278F8F6F4DD34A7A4739999321E4502F260906922C9`
- G609 RESULT: `40232C092A174B94FC018A3848B92B1442FE3D556EB77235149D40474D817364`
- G619 RESULT: `3D4AC2FFF7A1A21E1FDBAC6501EE77A0703079526CA140E4E468207510D5AC67`
- G644 RESULT: `CB41B14C42060E5D262C3AC4B9760BBD047541CDE021C97C7E67A06BABF3CDFA`
- G654 RESULT: `454E3BA55ED2BF8CDCE1245051AA956742B4AFD9F3024581AC40D766F9C36704`
- G655 RESULT: `AE9987B772F1BAC704C15BC5F3AEA9A764C0DC4E8AF29B1B6564D0FACC806635`
- Granville--Shao primary PDF: `C4A8EE0B92DD8E8071148369C4CD2B7223B0A43770DCCB951E03007CF0D57F58`
- Murty--Vatwani primary PDF: `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`

## 14. Completion record

- Hostile freeze-read of `RESULT.md`: passed.
- `git diff --check -- outputs/G672`: clean.
- Scope validation: task-owned output set contains only `RESULT.md`, `TRACE.md`, and `RESULT.sha256`.
- Secret scan over `outputs/G672/**`: no findings.
- `RESULT.md` frozen read-only before final hashing.
- Frozen `RESULT.md` SHA-256:

  `60C98EF71EB59128AEBDC65D49AF0637412258085192D607BB4D9BC19C508966`

- `RESULT.sha256` written and rechecked against the frozen file.
- `child-spawn-status goldbach-g672-260831`: empty list; no unresolved spawn or replay risk.
- Durable completion succeeded with completion ref

  `sha256:60C98EF71EB59128AEBDC65D49AF0637412258085192D607BB4D9BC19C508966`.

- Durable task status: `completed`; legacy task state: `COMPLETED`.
- No Lean/lake. No push.
- Goldbach remains OPEN.
