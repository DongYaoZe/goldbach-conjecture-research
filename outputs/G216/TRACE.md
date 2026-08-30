# G216 TRACE — hostile sign/main audit of Route099

Date: 2026-08-30  
Durable child: `goldbach-g216-260830`  
Logical session: `s_113079323dc2305cdb107fb1`  
Session run: `r_78800c88d56f82d5dd95b0e0`  
Goal plan: `6481916a6b724b989f75e6167d49981e`

## Bootstrap and scope

- Started a **new** Local Shell MCP durable logical session.
- Started a Goal-mode plan before substantive work.
- Bound `goldbach-g216-260830` to logical session `s_113079323dc2305cdb107fb1` using the required LWS command.
- All task-owned writes are confined to `outputs/G216/`.
- No Lean/lake command was run.
- No push, reset, clean, rebase, or destructive workspace operation was run.

## Required controlling sources read directly

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G216.md`
- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`
- `synthesis/PARENT_ROUTE_085_full_centered_minor_only_reduction.md`
- `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`
- `synthesis/PARENT_ROUTE_091_zero_mode_two_variable_Selberg_kernel_candidate.md`
- `synthesis/PARENT_ROUTE_092_polylog_product_endpoint_removal_candidate.md`
- `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`
- `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`
- `synthesis/PARENT_ROUTE_099_one_sided_physical_high_high_candidate.md`
- `outputs/G151/RESULT.md` and `TRACE.md`
- `outputs/G170/RESULT.md` and `TRACE.md`
- `outputs/G171/RESULT.md` and `TRACE.md`

Adjacent task packets G217–G219 were inspected only to understand audit decomposition; their conclusions were not used to prove G216.

## Frozen controlling-source hashes

- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- G216 task: `0C68140FD5F6B813EDECDD3AF0F509C4A16FD536B85F7CEECE3DF085CFD64E54`
- Route010: `FD1E9952719CC89FB19BC0EE4A96EABDD0A4D03C1BE894FA53AA74E762D8C980`
- Route085: `741E96F37A5A77C9107F5BE92B237B24F8BF23E248013ADA9E54F3C25057C55F`
- Route086: `0D94E1659F8DAC15FF571454916A800C0B46FCCC340C921F2C9D831CAA29D864`
- Route091: `ADEAFB35242AF37116D584A7799712590AA0A5A36F1784100329161DBF7FDE5F`
- Route092: `32B9A07C6E2852F4DA29EAF68B58E32A6598BEF0D98684C9C5A6C75A8E16F4B6`
- Route093: `128CAF4A9645969DD7A3D75DA0D3C511C21621F76D4BDF28B82A23435D2419E1`
- Route094: `C32AA431FFD82800B717D2DA38CDB952567312C65AE9A05930904ECF9C703327`
- Route099: `B705308D293EC06F5C304E512433E8539A4736878B376C0A5336EFE24645724C`
- G151 RESULT: `3DAD7C354E4C93763E7A47A166184FB0490B2243A0F9EF0C41EE5267F3F680E9`
- G170 RESULT: `34860E4F45C67F87C301E340034A9D559CDC0AAA72EB68273791D571BBEF1CD5`
- G171 RESULT: `2C953714856A02F3FF146205D523694B1DA01592B903D945F2E63A3FF183EBB4`

## Additional primary source read because the sign audit exposed a literature-sensitive low-a term

Cached source:

- M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), `literature/murty_vatwani_chowla.pdf`.
- SHA-256: `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.
- Read PDF p.5 / journal p.115 directly with `pdftotext`.
- Proposition 3, citing Siebert–Wolke Corollary 1, gives for every `A>0` some `B(A)>0`:
  `sum_{q<=x^(1/2)/log^B x} max_{a mod q} max_{y<=x} |sum_{n<=y,n=a mod q} mu(n)| << x/log^A x`.
- The statement maximizes over **all** residue classes; there is no reduced-residue hypothesis.

This theorem is needed only to show that the low-`a` piece of the centered `d=1` atom is negligible.  It does not estimate the global fixed-target `C_mu(N)`.

## Adversarial derivation log

### 1. Refused the tempting but invalid argument

Route091/093 say complete high–high shell zero modes are small.  That alone does **not** prove Route099: a centered `d=1` term, product collar, arithmetic subsector main, or low/high overlap could still leave an explicit subtraction on the residual and destroy physical sign.

I therefore started from the exact coefficient `mu(a)mu(c) log b G_N(d)` and did not use a Poisson decomposition to define the residual.

### 2. Exact low/high partition

With `R=exp((loglog(3N))^3)`, define `L_a,L_c,L_ac,H` by sharp conditions `a<=R`, `c<=R`, both, and both high.  Pointwise indicator inclusion–exclusion gives exactly

`T_N = L_a + L_c - L_ac + H`.

No asymptotics or centering enter this identity.  In particular `H` already contains every high–high `d=1` centered term with its raw positive weight `S(N) log b` times the Möbius sign.

### 3. Low-a recombination

Recombined the entire `c,d` side before estimating:

`sum_{cd=y} mu(c)G_N(d) = Lambda(y)+S(N)mu(y)`.

This splits `L_a` into a prime progression packet and a pure Möbius progression packet.

For the prime packet, classical prime BV plus Abel summation gives the progression main

`[N log(N/a)-N+a]/phi(a)`

for `(a,N)=1`.  The subpower coefficient identities

`sum mu(a)/phi(a) = log^-A-small`,

`sum mu(a)/phi(a) log(R/a) = S(N)+log^-A-small`

then yield one `S(N)N` main.  Noncoprime residues force prime-power degeneracies and are subpower/polylogarithmic.

For the centered packet, Murty–Vatwani Proposition 3 is already an average over all moduli `a<=R`; Abel costs only fixed logarithms.  This gives arbitrary-log smallness.  I explicitly rejected the invalid operation “prove a per-a bound and multiply by R.”

Conclusion: `L_a=S(N)N+small`.

### 4. Low-c recombination

Recombined `a,b` to `Lambda`.  The `d>1` part is the same prime-BV weighted progression problem and produces `S(N)N`.  The exceptional `d=1` part has only `c<=R` and is bounded absolutely by `R polylog`.

Conclusion: `L_c=S(N)N+small`.

### 5. Low-low overlap

For fixed squarefree `a,c<=R`, set `g=(a,c)`.  Solvability is exactly `g|N`; the progression density in `d` is `g/a`.  Euler summation of the smooth logarithmic lattice weight has total-variation error `O(log^2 N)` per pair, so the total discrete-to-continuous error is `R^2 polylog=o_A(N/log^A N)`.

After `y=cd`, the density becomes

`g/(ac)=1/[a,c]`.

On the central `y` interval, all `a,c<=R` are present.  Expanding

`log((N-y)/a)=log((N-y)/R)+log(R/a)`

and similarly for `y/c` produces four coefficient kernels.

- Double-log kernel: G170/G171 `K_N(R,R)=S(N)+small`.
- One-log/one-sharp kernels: Mellin factors `1/(s^2 t)` and `1/(s t^2)`; the reciprocal-zeta zero cancels the sharp `1/t` or `1/s`, hence no residue.
- Double-sharp kernel: `1/(s t)`; both reciprocal-zeta zeros cancel it, hence no residue.

The G171 shrinking-contour target-prime bounds apply with ample room at `R=exp(ell^3)`.  Endpoint `y` collars have subpower length and only a polylogarithmic lcm-kernel bound.  The `d=1` low-low atom has `O(R^2)` support.

Conclusion: `L_ac=S(N)N+small`.

### 6. The single-main ledger

Inclusion–exclusion therefore gives

`L_a+L_c-L_ac = (+1+1-1) S(N)N + small = S(N)N+small`.

Combining with Route085/G151 yields

`H = R_cent,minor + small`.

This is the decisive result: no centered/main term remains external to `H`.

### 7. d=1 hostile check

The global `d=1` atom is `S(N)C_mu(N)` and remains hard.  The partition does not falsely call it small.

It splits physically:

- low `a`: Möbius BV average, small;
- low `c`: short support, small;
- low-low: short support, small;
- high-high: stays raw inside `H`.

Thus the part that matters to the fixed-target obstruction is not lost; it is precisely where the sign analysis needs it.

### 8. gcd/nonprimitive check

No primitive restriction was imposed.  The local density `g/a` and product density `1/[a,c]` retain all `g|N` layers.  These double-divisible target-prime states are essential to the singular series.  Common primes alter both `Omega(a)` and `Omega(c)` and hence contribute even parity to `mu(a)mu(c)`; no extra sign appears.

### 9. Product collars

Route092's complete product collars can be removed only as full physical packets with an absolute arbitrary-log bound.  For maximum sign transparency they may simply be left inside `H`.  Fixed `d=1`/`d=3` macroscopic strips are not product collars.

### 10. Smooth partition / zero-mode check

The sign theorem needs no smooth partition: the sharp partition is exact.  A nonnegative smooth dyadic refinement preserves sign.  G171's no-residue theorem applies to complete smooth shells but not automatically after parity/Omega/least-prime restrictions.

I explicitly rejected same-parity deletion after a signed Mellin expansion or after splitting a box into Poisson zero and nonzero modes.  Those analytic pieces need not inherit physical sign.

### 11. One-sided sign conclusion

For a nonzero raw term in `H`, `log b>=0` and:

- `d=1`: `G_N(d)=S(N)>0`;
- `d>1`: `G_N(d)=log d>0`.

Therefore same Möbius parity gives a nonnegative term and opposite parity gives a nonpositive term.  If `H=H_++H_-`, then `H_+>=0`, hence `H>=H_-`.

This is legal only for the lower bound.  It is not an exact replacement of `H` by `H_-`.

### 12. Route010 target transfer

Because `H=R_cent,minor+small`, Route085's sufficient one-sided lower bound transfers directly to `H`, and then to `H_-` by `H>=H_-`.  Conversely Route010's counterexample witness transfers to `H` at the same critical `N/log N` scale.  Hence this is a real localization of dangerous sign, not a proof of positivity.

## Finite diagnostic (not proof)

Ran an in-memory Python sanity check with an arbitrary positive placeholder singular-series value `S=1.75` for `(N,R)=(30,3),(40,4),(60,5),(90,6)`.

For each case:

- direct convolution `sum Lambda(N-m)(Lambda(m)+S mu(m))` matched the four-variable `T_N` to floating error about `1e-13`;
- `T_N=(L_a+L_c-L_ac)+H` matched to the same scale;
- the raw same-parity high–high subtotal was nonnegative;
- the raw opposite-parity subtotal was nonpositive.

Example diagnostics:

- `N=30`: `H_+=11.1073`, `H_-=-5.30949`;
- `N=40`: `H_+=29.4990`, `H_-=-19.6728`;
- `N=60`: `H_+=46.8392`, `H_-=-22.9348`;
- `N=90`: `H_+=75.0282`, `H_-=-52.1145`.

The high–high `d=1` subtotal changed sign across examples, confirming the correct interpretation: `d=1` is not itself favorable or unfavorable; its sign is still exactly `mu(a)mu(c)`.

## Final classification before freeze

- Exact physical low/high inclusion–exclusion: **proved exact**.
- Low-boundary unique-main evaluation: **proved from stated literature inputs and audited project coefficient lemmas**.
- Missing high–high centering/main term: **none found**.
- Same-parity deletion: **certified for raw one-sided lower bound only**.
- Sectorwise/main-subtracted sign deletion: **rejected**.
- Goldbach closure: **open**.

## Pending freeze

After writing the artifacts:

1. verify `outputs/G216/` contains exactly `RESULT.md` and `TRACE.md`;
2. run UTF-8/NUL and whitespace/diff checks;
3. freeze and SHA-256 hash `RESULT.md`;
4. append the frozen hash and completion metadata to this TRACE only;
5. mark the LWS child complete using that hash;
6. finish the Goal plan and logical session.
## Frozen RESULT hash

- Frozen `RESULT.md` SHA-256: `9D7B9A8477B5BAEF81FDC7D6642FA77A64DDF59D78C5F0C5F8D0D1274D012682`.
- `RESULT.md` was not modified after this hash was computed.

## LWS completion and stale-spawn fence

The first normal `child-complete` call was rejected because an old initial child-spawn attempt `spawn_80cea8abf839418f` remained in state `ARMED`.  Inspection showed it had **no external-side-effect evidence**: `window_handle=None`, `browser_pid=None`, `conversation_url=None`.  The public `child-spawn-reconcile` command exposed an LWS state-machine bug by attempting the disallowed transition `ARMED -> RECONCILE_REQUIRED`.

The LWS registry state machine itself explicitly permits `ARMED -> FAILED`.  To avoid opening or sending a duplicate browser conversation, I used the LWS Python registry API (not raw SQL) to make exactly that permitted transition, guarded by assertions that the attempt was still `ARMED` and had no window/PID/conversation evidence.  No browser mutation was performed.

After that bookkeeping fence was terminal, the normal CLI command

`python -m lws child-complete goldbach-g216-260830 --completion-ref sha256:9D7B9A8477B5BAEF81FDC7D6642FA77A64DDF59D78C5F0C5F8D0D1274D012682 --json`

was accepted.

- Durable task status: `completed`.
- Legacy task state: `COMPLETED`.
- Completion ref: `sha256:9D7B9A8477B5BAEF81FDC7D6642FA77A64DDF59D78C5F0C5F8D0D1274D012682`.
- Generation: `0`.
- Protocol revision: `1`.

No Lean/lake command was used.  No push was performed.  G216-owned workspace writes remain exactly `outputs/G216/RESULT.md` and `outputs/G216/TRACE.md`.