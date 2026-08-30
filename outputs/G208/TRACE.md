# G208 TRACE

Date: 2026-08-30
Durable child: `goldbach-g208-260830`
Logical LWS session: `s_a0157779c58ee3e775220e90`
Active run: `r_a9e0fed9db76cdb53617e61c`
Goal plan: `1898b09223964bf8bcff2d03585eb2dc`

## 1. Session / protocol setup

- Started a **new** durable logical Local Shell MCP session in Goal mode.
- Bound it from the LWS repo with the exact requested command:
  ```powershell
  $env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g208-260830 --session-id s_a0157779c58ee3e775220e90
  ```
- Binding returned:
  `goldbach-g208-260830 session=s_a0157779c58ee3e775220e90`.
- Read `00_RESEARCH_PROTOCOL.md` before substantive work.
- Enforced the task ownership rule: the only workspace writes made by this child are under `outputs/G208`.
- No Lean/lake commands were run.  No Git push was run.

## 2. Task packet

Read `tasks/G208.md` in full.  Target distilled as:

1. recombine the prime-prime residual via `x=pb`, `y=qd`, `x+y=N`;
2. define the restricted prime-times-dense coefficient `F_t`;
3. study `sum_x F_t(x)F_t(N-x)` and its correct centered/major-subtracted form;
4. test circle method, Vaughan, large sieve, bilinear reciprocal sums, and additive-convolution theorems;
5. determine whether any fixed `17/33<t<9/17` obtains a power/log minor-arc saving;
6. identify exactly which major term is allowed by Route093 bookkeeping.

## 3. Required predecessor reading

Read the following required project materials independently rather than relying on a prior summary:

### Route085
`synthesis/PARENT_ROUTE_085_full_centered_minor_only_reduction.md`

Key constraint recorded:

- the global centered obstruction is a coupled minor object;
- sectorwise “major already handled” deletions are unsafe;
- the high packet only becomes the ordinary Goldbach minor after the complete physical/global recombination.

### Route086
`synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`

Key coordinate recorded:

- `Lambda + S(N) mu = mu * G_N`;
- the symmetric equation is `ab+cd=N`;
- local fixed factor boxes can have genuine mains;
- analytic estimates must be inserted before destructive recombination/Cauchy if arithmetic signs matter.

### Route093
`synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`

Key bookkeeping rule recorded:

- the cumulative major is the Hardy-Littlewood `S(N)N` object;
- complete smooth high-high shell zero modes may cancel to arbitrary logarithmic order;
- **an arithmetic sector zero mode may not be deleted separately**;
- first control all nonzero frequencies for all anatomies in a complete shell, then recombine/delete the total shell zero mode.

### Route097
`synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`

Key theorem geometry recorded:

- factorable reduced squarefree moduli have a certified corridor beyond BC;
- on the symmetric line this reaches `t<9/17`;
- the complement includes prime / rough / inconveniently factorized moduli and is not sparse;
- therefore the corridor is only partial arithmetic-anatomy coverage.

### G196
Read:

- `tasks/G196.md`;
- `outputs/G196/TRACE.md`;
- `outputs/G196/RESULT.md`.

Critical G196 object recorded:

\[
\frac{D}{A}
\sum_{0<|h|\ll N^{2t-1}}\nu_h
\sum_{p\asymp N^t}
\sum_{q\asymp N^t}
 e\!\left(Nh\frac{\bar q}{p}\right),
\]
for the prime-prime arithmetic complement.  G208 was therefore tested specifically for whether additive recombination avoids this packet.

## 4. Exact additive recombination

Set, on one smooth fixed-share box,

\[
P,Q\asymp N^t,\qquad B,D\asymp N^{1-t}.
\]
Defined

\[
F_{P,B}(x)=
\sum_{p\ {
m prime}}W_P(p/P)
\sum_b W_B(b/B)\log b\,1_{pb=x}.
\]

Then verified algebraically:

\[
C_{pp}(N)=
\sum_xF_{P,B}(x)F_{Q,D}(N-x)
=
\sum_{pb+qd=N}W_PW_QW_BW_D\log b\log d.
\]

Also recorded the exact circle-method identity

\[
C_{pp}(N)
=
\int_0^1 S_{P,B}(\alpha)S_{Q,D}(\alpha)e(-N\alpha)\,d\alpha.
\]

This confirms that the requested circle-method coordinate is legitimate, but does not yet prove a minor-arc estimate.

## 5. Exact Poisson computation

For fixed distinct primes `p,q`, eliminated `b` and defined

\[
G_{p,q}(u)
=W_D(u/D)
 W_B((N-qu)/(pB))
 \log u\log((N-qu)/p).
\]

The equation gives

\[
d\equiv N\bar q\pmod p.
\]

Applied ordinary one-dimensional Poisson modulo `p`:

\[
\sum_{d\equiv N\bar q\,(p)}G_{p,q}(d)
=
\frac1p\sum_h\widehat G_{p,q}(h/p)
 e\!\left(hN\frac{\bar q}{p}\right).
\]

This produced the exact `h=0` and `h!=0` pieces.

### Zero mode

Obtained

\[
M_{pp}(N)
=
\sum_{p,q}\frac{W_PW_Q}{p}\int G_{p,q}(u)\,du.
\]

Then changed variable `x=N-qu` and checked the exact factorization

\[
M_{pp}(N)
=
\int m_{P,B}(x)m_{Q,D}(N-x)\,dx,
\]
with

\[
m_{P,B}(x)
=
\sum_{p\ {
m prime}}
\frac{W_P(p/P)}p
W_B(x/(pB))\log(x/p).
\]

Scale check: `sum_{p~P}1/p ~ 1/log P`, while `log B~log N`, so `m` is constant-scale on a fixed share and the convolution is naturally `N`-scale.  Conclusion: the isolated prime-prime main is real and cannot be declared negligible.

### Route093 match

Classified `M_pp` as an **arithmetic-sector shell zero mode**, not as the global singular-series major.  Because `mu(p)mu(q)=+1`, the prime-prime sector has no internal Möbius cancellation in its zero mode.  Route093 therefore requires retaining this term until all shell anatomies are recombined.

## 6. Nonzero frequency scale

From smooth Fourier decay at physical scale `D`, obtained

\[
H\asymp P/D\asymp N^{2t-1}.
\]

The Poisson amplitude has prefactor

\[
D/P=H^{-1}.
\]

After standard smooth separation/partial summation, the theorem-facing form is

\[
H^{-1}
\sum_{0<|h|\ll H}\nu_h
\sum_{p,q\asymp P\atop p,q\ {
m prime}}
\alpha_p\beta_q
 e\!\left(Nh\frac{\bar q}{p}\right).
\]

This exactly recovers the G196 prime-prime reciprocal packet.  Therefore additive recombination does not create an independent easier minor-arc problem once the correct local main is subtracted.

## 7. Primary literature audit

### Bettin–Chandee

Read primary TeX source:
`literature/bettin_chandee_1502.00769_source`.

Bibliography:
Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769.

Read theorem `thm:boundTri` directly.  For

\[
A=H=N^{2t-1},\quad M=N=P=N^t,\quad \vartheta=N,
\]
the conductor factor satisfies

\[
1+\frac{|\vartheta|A}{MN}
=1+O(1)
\]
because `NH/P^2~1`.

Using coefficient norms `~P H^(1/2)` up to logarithms and the external Poisson factor `H^-1`, computed:

First BC term:

\[
H^{-1}(PH^{1/2})(HP^2)^{7/20}P^{1/4}
=H^{-3/20}P^{39/20}.
\]

Substitution `H=N^{2t-1}`, `P=N^t` gives

\[
E_1(t)=\frac{33t+3}{20}.
\]

Second BC term:

\[
H^{-1}(PH^{1/2})(HP^2)^{3/8}(HP)^{1/8}
=P^{15/8},
\]
so

\[
E_2(t)=\frac{15t}{8}.
\]

Thresholds:

\[
E_1<1\iff t<17/33,
\qquad
E_2<1\iff t<8/15.
\]

Since `9/17<8/15`, the first term is binding throughout the requested corridor.

Exact arithmetic check performed with Python `fractions.Fraction`:

- `t=17/33`: `Hexp=1/33`, `E1=1`, `E2=85/88`;
- `t=13/25=0.52`: `Hexp=1/25`, `E1=126/125`, excess `1/125`, `E2=39/40`;
- `t=9/17`: `Hexp=1/17`, `E1=87/85`, excess `2/85`, `E2=135/136`.

Conclusion: BC has no fixed-power-saving subinterval strictly above `17/33`.  Prime density changes only logarithms, so it cannot repair the fixed power excess.

### DFI

Used the DFI bound as quoted in the BC primary source.  With fixed `h`, numerator `Nh<=NH~P^2`; two prime coefficient norms contribute `~P`; DFI gives `P^(95/48+o(1))`.  Restoring the `h`-sum and Poisson factor cancels the `H` count.  Threshold:

\[
t<48/95,
\]
strictly below BC's `17/33`.

### Fouvry–Radziwiłł

Read primary source:
`literature/fouvry_radziwill_1811.08672_source` (gzip/tar source unpacked in-memory only; no workspace extraction written).

Bibliography:
Étienne Fouvry and Maksym Radziwiłł, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672.

Read title/abstract and theorem setup directly.  Their packaged theorem concerns an arbitrary sequence convolved with a **tiny Siegel-Walfisz sequence** supported on only

\[
\exp((\log x)^\varepsilon)
\]
integers.  G208 has two fixed-power multiplicative factors `N^t` and `N^(1-t)`, so this published interface does not directly estimate `F_t*F_t` in the target corridor.  Their method itself uses BC/DFI reciprocal estimates, consistent with the recovered barrier.

### Assing–Blomer–Li

Read primary TeX:
`literature/assing_blomer_li_2005.13915.tex`.

Bibliography:
Edgar Assing, Valentin Blomer and Xiaoqing Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915; Adv. Math. 393 (2021), 108076.

Conclusion of interface audit: large reflected shift size is not itself the issue, but the stated Titchmarsh/prime-AP interfaces do not directly retain **both** outer long variables as the exact prime shells of `F_t*F_t`.  Relaxing one prime support changes the arithmetic sector/main and is not a proof of G208.

### Iwaniec prime-modulus large sieve

Read opening theorem statements from primary PDF:
`literature/iwaniec_2022_large_sieve_prime_moduli.pdf`.

Bibliography:
Henryk Iwaniec, *The large sieve with prime moduli* (2022).

Interface mismatch: standard prime-modulus large sieve uses a coefficient sequence fixed independently of the modulus.  Here the additive residue is `bar q mod p`, so the index map depends on the prime modulus `p`; the natural object is a Kloosterman fraction, precisely the setting of DFI/BC rather than ordinary large sieve.

## 8. Vaughan / circle-method assessment

- The exact circle integral is valid but `L^2`/Parseval is too coarse for a binary fixed-target coefficient.
- Applying Vaughan to a prime weight replaces it by Type-I/II pieces but leaves reciprocal phases such as `e(Nh overline(rs)/p)` unless a genuinely new pre-Cauchy argument exploits both prime structures.
- No audited published Type-I/II theorem was found that supplies the missing fixed power
  \[
  \Delta(t)=\frac{33t-17}{20}
  \]
  on the complete prime-prime packet.
- This is recorded as a **negative theorem-interface certificate**, not an impossibility theorem.

## 9. Relation to Route097

The Maynard Route097 corridor requires a nontrivial factorization of the long modulus with a divisor in the certified window.  A prime modulus `p~N^t` has no such divisor, so the prime-prime sector lies in the complementary anatomy, not the factorable one.  This explains why G208 must seek something genuinely prime-sensitive rather than reusing the Maynard factorable theorem.

## 10. New theorem target extracted

For a fixed corridor point `t`, a sufficient new prime-sensitive reciprocal theorem would improve the first BC contribution by `N^-eta` with

\[
\eta>\frac{33t-17}{20}.
\]

Concrete margins:

- `t=0.52`: need `eta>1/125`;
- `t=9/17`: need `eta>2/85`.

The theorem must average the whole `(h,p,q)` family or exploit both prime structures before a restoration loss; fixed-one-prime estimates are insufficient.

## 11. Output / completion notes

- Created `outputs/G208/` only after all source/theorem analysis was complete.
- Wrote `RESULT.md` and this `TRACE.md` only under that task-owned directory.
- RESULT classification deliberately says “published/audited theorem interface does not cover” rather than “no theorem can exist.”
- No shared `synthesis/`, `audit/`, task packet, literature, or source file was modified.
- Final RESULT SHA-256: `ca7d036389ceb814975b1246df6a5e550b67366bcf2388e2e6c0b62c63bf6205`.
- Durable completion reference: `sha256:ca7d036389ceb814975b1246df6a5e550b67366bcf2388e2e6c0b62c63bf6205`.
- `lws child-complete` was attempted only after this hash was fixed.

## 12. Durable completion / stale-spawn reconciliation

The first `child-complete` attempt was correctly blocked by an older unresolved initial spawn `spawn_123cd02538794c27`, which was then in `WINDOW_BOUND` with `last_error="prompt-textarea is not present"`.

I inspected the LWS source before changing control state.  In `execute_child_spawn_prompt`, a send attempt returns to `WINDOW_BOUND` exactly when `result.submitted` is false and `result.side_effect_possible` is false (the ambiguous branch instead becomes `RECONCILE_REQUIRED`).  Thus the old record contained positive pre-send evidence that no prompt side effect had occurred.  A subsequent **read-only** `child-spawn-reconcile` changed the old record to `RECONCILE_REQUIRED` solely because its stale bound HWND could no longer be positively identified; it did not discover a submitted conversation and explicitly forbade replay.

The current LWS CLI exposes no `child-spawn-cancel` / `child-spawn-abandon` command.  To avoid either replaying the prompt or fabricating a conversation URL, I used LWS's own typed `Registry.update_child_spawn_attempt` state machine (not raw SQLite) to terminally abandon this stale initial spawn, recording the provenance in spawn metadata.  The transition was `RECONCILE_REQUIRED -> WINDOW_BOUND -> FAILED`, restoring the previously proven pre-send-safe state only for terminal abandonment.  No browser mutation occurred and no prompt was resent.

After that terminalization, the exact completion command succeeded:

```powershell
$env:PYTHONPATH='src'; python -m lws child-complete goldbach-g208-260830 --completion-ref sha256:ca7d036389ceb814975b1246df6a5e550b67366bcf2388e2e6c0b62c63bf6205 --json
```

Returned durable state:

- `durable_task_status = completed`;
- `completion_ref = sha256:ca7d036389ceb814975b1246df6a5e550b67366bcf2388e2e6c0b62c63bf6205`;
- `legacy_task_state = COMPLETED`;
- protocol generation `0`, revision `1`.
