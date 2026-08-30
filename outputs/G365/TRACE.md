# G365 TRACE — hostile no-free-lunch for prime × kappa

Date: 2026-08-30  
Durable child task: `goldbach-g365-260830`  
Logical session: `s_039bf01cb03d8dd1e347fa28`  
Active run: `r_7544c0fcc52a73012411debe`  
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`  
Write boundary: **only `outputs/G365/`**.

## T00 — durable session, Goal plan, and registry repair

Started a new Local Shell MCP logical session and a Goal-mode five-step plan before substantive mathematical work.

The requested bind initially returned

```text
'unknown child dispatch: goldbach-g365-260830'
```

Read-only registry inspection found an unusual partial state: the legacy `tasks` table already contained `goldbach-g365-260830` as `QUEUED`, but there was no corresponding `child_dispatches` row and no `worker_protocol_tasks` row. Neighboring G35x/G36x children use parent `goldbach-main-260828` and child keys `g3xx`.

The exact persisted prompt was available as `tasks/G365_PROMPT.txt`. To restore the LWS invariant without opening any browser or replaying any prompt, inserted only the missing worker-protocol and child-dispatch rows using the typed registry schema, with:

```text
parent_task_id = goldbach-main-260828
child_key = g365
dispatch_id = dispatch_f96d95d3eaef44ca
prompt_sha256 = 7521fa6d4878d9a16b113669c351c8f79e0247b5d1438366f632cc2410f3780e
```

No browser spawn/send action was performed. The required bind then succeeded:

```text
goldbach-g365-260830 session=s_039bf01cb03d8dd1e347fa28
```

No Lean/lake command is used. No Git push is used.

## T01 — task and governing protocol

Read `tasks/G365.md` and `00_RESEARCH_PROTOCOL.md` in full.

G365 asks for a hostile test of natural lower-prime joint schemes:

- Cauchy + large sieve;
- characters;
- reciprocity + Möbius reciprocal estimates;
- q-dispersion;
- prime localization;
- opening `kappa(r)`;
- full restoration of p,r,q,h families;
- either a reusable no-go or a genuine fixed-power region.

Global guards followed:

- fixed even N is adversarial;
- signs retained until a legal norm/theorem step;
- theorem averaging variables and target uniformity checked;
- Route135 zero mode treated as closed;
- withdrawn DRZ arXiv:2601.00292 v1 not used;
- partial components never promoted to whole-box theorems.

The task does not designate G365 as an independent duplicate of a named sibling, but no G364/G366/G367 RESULT/TRACE was used.

## T02 — parent synthesis read independently

Read the relevant project chain:

- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`;
- `synthesis/PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md`;
- `synthesis/PARENT_ROUTE_136_wave3_live_obstruction_map.md`;
- `synthesis/PARENT_ROUTE_139_kappa_prime_peel_Baker_component_candidate.md`;
- `synthesis/PARENT_ROUTE_143_Fouvry_Shparlinski_giant_prime_peel_candidate.md`;
- `synthesis/PARENT_ROUTE_145_wave4_live_obstruction_map.md`;
- `synthesis/PARENT_ROUTE_146_joint_prime_kappa_residual_target.md`;
- `synthesis/PARENT_ROUTE_095_direct_Deng_Mobius_reciprocal_wings_candidate.md`.

Key fixed geometry reconstructed:

```text
Q = A ~ sqrt(N)
M = N^beta
P = N^tau < Q
R = N^rho, rho = beta-tau
M = R P
H ~ A M/N = M/Q
Poisson prefactor ~ 1/H
```

The live family is the nonzero reciprocal phase; Route135 already closes the zero frequency and complete strict-BC boxes. At `A~sqrt(N)` the complete-box wall is `beta=10/19`.

## T03 — Fouvry--Shparlinski primary theorem

Primary cached PDF independently inspected:

`outputs/G355/sources/fouvry_shparlinski_2011.pdf`

SHA-256:

```text
DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF
```

Bibliography/title page: É. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011).

Theorem 3.3, printed p.301, was extracted directly. It states for every epsilon>0

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6})Q^\epsilon,
\]
uniformly for `1<=x<=Q^(3/2)`.

The theorem averages q and maximizes the primitive numerator. It has no signed residual-r average. Thus fixing r is legal, but summing `|kappa(r)|` after the theorem produces the Route146 absolute-restoration exponents and no joint saving.

## T04 — Baker 2012 primary theorem

Primary extracted text independently inspected:

`outputs/G355/sources/baker_2012.txt`

SHA-256:

```text
A5A1B4B338A9645DC2B15BD02B1C9B914F7657FA737376D13BA3B0FB5FCBF8F6
```

R. C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012). Theorem 2, printed p.352, states

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
(Q^{11/10}x^{4/5}+Qx^{11/12})Q^\epsilon
\]
for
\[
Q^{1/2}\le x\le2Q.
\]

The proof begins on p.363. The text explicitly notes in Lemma 9 that a prime-q restriction in the cited Garaev argument is not needed there, so general moduli are part of Baker's theorem interface.

G365 uses this only to rederive the already-known corrected Route139 fixed-power component. It does not infer uniform coverage of every prime block between `Q^(1/2)` and Q after the residual family and primitive descent are restored.

## T05 — Deng 1999 primary theorem

Primary cached PDF independently inspected:

`outputs/G355/sources/deng_1999.pdf`

SHA-256:

```text
190E399B5F840B1E2E17BF7FA0FBFDAFFF5AE8EEA1034C56E8A02F0AD0C4026B
```

Peiming Deng, *On Kloosterman Sums with Oscillating Coefficients*, Canad. Math. Bull. 42(3) (1999), pp.285--290. The unconditional theorem on printed p.285 gives, for `(a,q)=1` and

\[
1\le q\le N/(\log N)^{3/4},
\]
a uniform Möbius-reciprocal estimate with terms of shape

\[
N\tau(q)\{q^{-1/2}\log^{5/2}N+q^{1/5}N^{-1/5}\log^{13/5}N\}.
\]

The exact length-versus-modulus hypothesis is decisive for T11 below.

## T06 — exact product-residue compression

On one primitive smooth block, defined

\[
B_q(s)=\sum_{rp\equiv s(q)}\kappa(r)(\log p)W_q(r,p),
\]

\[
F_q(h)=\sum_sB_q(s)e_q(K_qh\bar s).
\]

When `(K_q,q)=1`, `s -> K_q \bar s` permutes the unit residues. Therefore complete additive Parseval gives exactly

\[
\sum_{h\bmod q}|F_q(h)|^2=q\sum_s|B_q(s)|^2.
\]

Using the complete h-family only to dominate the actual nonzero `H` modes does not reintroduce the Route135 zero contribution into the original scalar; it is just a positive L2 majorant.

Cauchy over actual h and q gives the exact power ledger

\[
|T|\ll (Q/\sqrt H)\,E^{1/2},
\qquad E=\sum_{q\sim Q}\|B_q\|_2^2.
\]

## T07 — collision-energy bound and diagonal barrier

A residue class mod q contains `O(M/q+1)=O(H)` integers `n=rp` from the dyadic product interval. The divisor multiplicity of one n is `N^{o(1)}` and all log/divisor coefficient inflation is subpower. Hence

\[
\|B_q\|_2^2\ll HMN^{o(1)},
\quad E\ll QHMN^{o(1)}.
\]

This yields

\[
|T|\ll Q^{3/2}M^{1/2}N^{o(1)}.
\]

At Q=sqrt(N) the exponent is `3/4+beta/2`; at beta=10/19 this is exactly `77/76`.

Then deliberately granted a much stronger optimistic “diagonal” energy

\[
E\ll QMN^{o(1)}.
\]

Because `H=M/Q`, the normalized final bound simplifies exactly to

\[
|T|\ll Q^2N^{o(1)}=N^{1+o(1)}.
\]

Thus a conventional diagonal large-sieve result is still critical, not power-saving. To get `N^(1-delta)` one needs `E << QM N^(-2delta+o(1))`; to gain `R^-theta` one needs `E << QM R^(-2theta+o(1))`.

This is the main reusable G365 no-free-lunch lemma.

## T08 — finite sanity check of Parseval

A dependency-free in-memory Python diagnostic used toy data

```text
q=101, K=3, H=4
r=7..17
p primes in [19,48)
```

and formed the exact residue bins `B(s)`. It verified

```text
sum_{h mod q}|F(h)|^2 = q sum_s |B(s)|^2
relative error = 4.43e-16
```

and the incomplete-h Cauchy inequality. This is only a finite algebraic sanity check; T06 is the proof.

## T09 — character route

Multiplicative character orthogonality gives

\[
\|B_q\|_2^2
=\phi(q)^{-1}\sum_{\chi\bmod q}|R_q(\chi)P_q(\chi)|^2.
\]

Therefore characters are an exact reformulation of the same signed product-residue energy. Separating the factors by Hölder turns the problem into separate fourth moments; even ideal diagonal fourth moments return `||B_q||_2^2~M` and hence the N barrier.

A cruder per-(q,h) character Cauchy recovers `Q^(3/2)M^(1/2)`, not a gain. No character theorem audited here supplies the required sub-diagonal **mixed** moment for every fixed N.

## T10 — opening kappa and localization

Opened

\[
\kappa(r)=\sum_{uv=r}\mu(u)\mu(v).
\]

On every dyadic UV~R block,

```text
U V P = M
H = M/Q
```

is unchanged. Separate factor large sieves/Hölder therefore return the same diagonal energy; fixing one factor and restoring it absolutely is worse.

Similarly, splitting the p/r product interval into about H subblocks of product mass Q can reduce the per-block residue collision multiplicity from H to O(1), but triangle-restoring H blocks restores the total mass M. Prime localization is useful only if a theorem keeps signed cross-block cancellation.

## T11 — q-dispersion

The quantity

\[
E=\sum_{q\sim Q}\|B_q\|_2^2
\]
*is already* the natural q-dispersion/large-sieve target after h is handled without discarding the r,p signs. Standard diagonal dispersion gives E~QM and therefore only N. A power gain means proving E below diagonal scale, which is a new arithmetic theorem rather than a bookkeeping use of q averaging.

## T12 — reciprocity and Deng mismatch

Applied additive reciprocity schematically:

\[
e_q(Kh\overline{rp})
=e_{rp}(-Kh\bar q)e(Kh/(qrp)).
\]

The q-variable then becomes a Möbius reciprocal sum of length Q with modulus `rp~M`. But the exterior has

\[
M/Q=H=N^{\beta-1/2}>N^c
\]
on any fixed-margin beta>1/2 cell. Deng requires modulus at most summation length divided by a logarithmic factor. Hence the transformed geometry is in the wrong direction. Opening `kappa` after reciprocity keeps modulus `uvp~M` and does not repair the theorem hypothesis.

## T13 — prime-only theorem exponent ledger

Fouvry--Shparlinski plus absolute restoration of R gives exactly

\[
E_{FS,1}=\beta+13/20-(2/5)\tau,
\quad
E_{FS,2}=\beta+13/24-(1/6)\tau.
\]

Baker plus absolute restoration, whenever the actual descended prime length lies in the theorem range, gives

\[
E_{B,1}=\beta+11/20-\tau/5,
\quad
E_{B,2}=\beta+1/2-\tau/12.
\]

Solving `E_B1,E_B2<1` plus `tau>=1/4` gives

\[
\tau>\max\{1/4,5\beta-9/4,12\beta-6\}.
\]

Exact threshold checks:

```text
beta=10/19 -> tau>29/76
beta=8/15  -> tau>5/12
beta=15/28 -> tau>3/7
beta=13/24 -> tau>1/2 (no strict lower-prime interval)
```

At beta=10/19, tau=1/4:

```text
rho = 21/76
FS:     E1=409/380, E2=39/38
Baker:  E1=39/38,   E2=917/912
crude Cauchy exponent = 77/76
```

This confirms a real Baker-accessible component but no whole lower-prime box theorem.

## T14 — new theorem interface

The strongest reusable target identified is a sub-diagonal product-residue energy estimate

\[
\sum_{q\sim Q}\sum_{s(q)}^*
\left|
\sum_{r\sim R}\kappa(r)
\sum_{p\sim P,rp\equiv s(q)}(\log p)W_q(r,p)
\right|^2
\ll QRP\,R^{-2\eta}N^{o(1)}
\]
for some fixed eta>0 on a fixed-power region, uniformly for every fixed adversarial N and the inherited smooth/gcd coefficient class.

This would insert directly into T06 and yield the desired R^-eta final saving. An equivalent mixed-character formulation is possible, but separate prime/kappa moment estimates do not suffice.

## T15 — claim ledger before artifact freeze

Internally proved/rederived:

- exact residue-bin compression and complete-h Parseval on the primitive layer;
- full q,h Cauchy restoration formula;
- literal collision-energy majorant;
- diagonal-energy critical barrier;
- character equivalence to a mixed moment;
- invariant `UVP=M`, `H=M/Q` after opening kappa;
- prime-localization restoration no-free-lunch when blocks are triangle-summed;
- reciprocity length/modulus mismatch with Deng;
- Baker primitive-component exponent threshold.

Literature-dependent:

- Fouvry--Shparlinski Theorem 3.3;
- Baker Theorem 2;
- Deng 1999 theorem.

Open:

- any sub-diagonal signed prime×kappa energy theorem of the T14 form;
- a complete lower-prime H5 deletion;
- Goldbach.

No project file outside `outputs/G365/` has been written for mathematical output. The LWS registry repair in T00 changed only the supervisor registry needed to make the requested durable child bind possible.

## T16 — frozen RESULT hash and scope validation

`RESULT.md` was frozen before this TRACE append. Final SHA-256:

```text
1C525A873B651B779F674163D965674DA848B14349B1BD76387F720E01DECB9B
```

Validation completed:

- `outputs/G365/` contains only `RESULT.md` and `TRACE.md`;
- both files decode as strict UTF-8;
- `git diff --check -- outputs/G365` reports no whitespace error;
- scoped `git status --short -- outputs/G365` reports only the owned untracked directory;
- RESULT retains `Goldbach remains OPEN` and does not rely on withdrawn DRZ v1;
- no G364/G366/G367 RESULT/TRACE was used;
- no Lean/lake command was run;
- no Git push was performed.

`RESULT.md` will not be modified after this hash.

## T17 — durable child completion

The official LWS completion command succeeded without any unresolved spawn or browser reconciliation:

```text
child_task_id: goldbach-g365-260830
durable_task_status: completed
legacy_task_state: COMPLETED
completion_ref: outputs/G365/RESULT.md#sha256=1C525A873B651B779F674163D965674DA848B14349B1BD76387F720E01DECB9B
```

No browser window was opened and no prompt was replayed during completion. `RESULT.md` remained frozen.
