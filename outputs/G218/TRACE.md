# G218 TRACE — hostile full proof audit of Route100

Date: 2026-08-30  
Durable child: `goldbach-g218-260830`  
Logical session: `s_09214acb78c0775f12b88941`  
Session run: `r_efc0d5b5bc8eebc279ac4867`  
Goal plan: `0564f10cbeec4b149a884487a16482de`

## Scope and constraints

Task: independently audit Route100 from the exact Route086 physical identity and either certify or refute all three low-boundary asymptotics at

`R=exp((loglog(3N))^3)`,

with special hostility toward BV endpoints/quantifiers, nonprimitive layers, the centered atom, low-low lattice geometry, mixed Perron kernels, target-dependent contours, additive endpoints, inclusion-exclusion, proper prime powers, and the Route010 sign transfer.

Constraints obeyed:

- Local Shell MCP used throughout.
- New durable logical session started before substantive work.
- Goal mode activated and durable child bound with the required `child-bind-session` command.
- No workspace writes before finalization except under `outputs/G218/`.
- No Lean/lake command.
- No push/reset/clean/rebase/destructive repository operation.
- Finite computations used only as corroboration, never as infinite proof.

## Durable bootstrap

Created logical session:

- session id: `s_09214acb78c0775f12b88941`
- active run: `r_efc0d5b5bc8eebc279ac4867`

Started Goal plan:

- plan id: `0564f10cbeec4b149a884487a16482de`

Bound LWS durable child in `D:\Documents\tools\localshell-web-supervisor` using:

`$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g218-260830 --session-id s_09214acb78c0775f12b88941`

LWS confirmed:

`goldbach-g218-260830 session=s_09214acb78c0775f12b88941`.

## Source set and frozen SHA-256

- `00_RESEARCH_PROTOCOL.md`  
  `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G218.md`  
  `85CEFB802271A3AC323EFFEB5D35A1F27B977C2DD9C0AB12A56F7BBC19165DA4`
- Route010  
  `FD1E9952719CC89FB19BC0EE4A96EABDD0A4D03C1BE894FA53AA74E762D8C980`
- Route085  
  `741E96F37A5A77C9107F5BE92B237B24F8BF23E248013ADA9E54F3C25057C55F`
- Route086  
  `0D94E1659F8DAC15FF571454916A800C0B46FCCC340C921F2C9D831CAA29D864`
- Route091  
  `ADEAFB35242AF37116D584A7799712590AA0A5A36F1784100329161DBF7FDE5F`
- Route093  
  `128CAF4A9645969DD7A3D75DA0D3C511C21621F76D4BDF28B82A23435D2419E1`
- Route094  
  `C32AA431FFD82800B717D2DA38CDB952567312C65AE9A05930904ECF9C703327`
- Route100  
  `D2EB9A04454501D315555A54562C05694A5C9F70F838322CF7AA2684EF8F9ED0`
- G106 RESULT  
  `A41B5230F9DFEB10E6A68FA40718DBA8665FF5A2B5C8C2CB2F54FFC9A14D877D`
- G116 RESULT  
  `A896D2242C81DB707D03A055236E315BEE6E5FF19DC2E75E597E4FCEDD95CB1C`
- G151 RESULT  
  `3DAD7C354E4C93763E7A47A166184FB0490B2243A0F9EF0C41EE5267F3F680E9`
- G170 RESULT  
  `34860E4F45C67F87C301E340034A9D559CDC0AAA72EB68273791D571BBEF1CD5`
- G171 RESULT  
  `2C953714856A02F3FF146205D523694B1DA01592B903D945F2E63A3FF183EBB4`
- Murty--Vatwani cached PDF  
  `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`

The corresponding G106/G116/G151/G170/G171 TRACE files were also read in full for hidden caveats and source-provenance qualifications.

## Primary/literature audit

### Murty--Vatwani

Read `literature/murty_vatwani_chowla.pdf`, physical PDF page 5, directly with PyMuPDF after verifying the hash above.

The extracted page explicitly states Proposition 3 as a Bombieri--Vinogradov type theorem for the Möbius function and attributes it to Corollary 1 of Siebert--Wolke. The theorem has:

- sum over `q<=x^(1/2)/(log x)^B`;
- `max_{a (mod q)}` with no coprimality condition;
- `max_{y<=x}`;
- arbitrary requested logarithmic saving after choosing `B=B(A)`.

This resolves the most important Route100 theorem-quantifier risk: the centered progression residue `N mod a` is allowed even when `(a,N)>1`.

### Siebert--Wolke

No local project copy was found. Web bibliographic search located the 1971 Math. Z. record and DOI `10.1007/BF01110168`. EUDML advertised full-text access but the fetch returned HTTP 403, so the original Corollary 1 was not directly read. RESULT states this limitation explicitly rather than fabricating primary access.

## Independent derivation log

### A. Exact physical identity

Re-derived `mu*G_N=Lambda+S mu`, hence the exact `ab+cd=N` physical formula. Verified `b=1` is zero and `d=1` is the centered `S C_mu` atom.

### B. Low-a prime side

Reparameterized `n=N-ab`; derived the exact logarithmic weight and its derivative. Abel summation gives the AP main integral

`I_a=N log(N/a)-N+a`

and error `E_a^* L` plus harmless endpoint envelope. Checked `R` lies far inside classical maximal BV for every fixed log saving.

Inserted G106/G116 coefficient lemmas and re-expanded the main in terms of `S1(R)` and `S0(R)`. The leftover `sum mu(a)a/phi(a)` is subpower.

### C. Nonprimitive low-a side

On squarefree `a`, showed directly that a von-Mangoldt-supported residue in a nonprimitive progression can exist only if `(a,N)` has one prime base `p`, and then the residue is a `p`-power. Bound `O(L^2)` per `a`; total `O(RL^2)`.

### D. Möbius progression

Derived the Abel inequality with `max_y B_a(y)`. Checked Murty--Vatwani's exact theorem statement supplies both the unrestricted residue maximum and the `y` maximum. This avoids the illegal `R`-fold summation of pointwise Davenport estimates.

### E. Low-c

Recombined the first convolution to `Lambda(N-cd)`. The ordinary `d=1` logarithmic term is zero, so the `d>1` packet is literally the same low-modulus prime calculation. Restored the centered atom and bounded it by `S R L`.

### F. Low-low congruence and density

For `g=(a,c)`, divided to `a0 b+c0 d=N/g`. On Möbius support, `g,a0,c0` are pairwise coprime. Derived the unique `d mod a0` class and density `1/a0=g/a`. Under `y=cd`, this becomes `1/[a,c]`.

### G. Unimodality/lattice discrepancy

For

`f(d)=log((N-cd)/a) log d`,

derived the derivative numerator

`Q(d)=(N-cd)log((N-cd)/a)-cd log d`

and exact derivative

`Q'(d)=-c(log((N-cd)/a)+log d+2)<0`.

Thus the weight is unimodal and has variation `O(L^2)`. A one-residue-class Riemann-sum discrepancy is consequently `O(L^2)` uniformly in the spacing. Summing `R^2` pairs is still arbitrary-log negligible.

### H. Mixed Perron kernels

This was the main hostile target not fully expanded in Route100.

Defined `K_ij` for powers of the two logarithmic cutoffs. Reused only the exact G170/G171 Euler product, then independently tracked poles for kernels:

- `1/(s^2t^2)`: two residues -> `S(N)`;
- `1/(s^2t)`: first residue, then none;
- `1/(st^2)`: reflected first residue, then none;
- `1/(st)`: no residues.

Checked the shrinking-contour uniformity condition `(delta_s+delta_t)ell=O(1)`, not a fixed negative strip. At `R=exp(ell^3)` it has slack `O(ell^-1/2)`.

For sharp simple Perron endpoints, bounded the possible equality line by `R^{-1+o(1)}log^{O(1)}R`, hence below every `L^-A`.

Conclusion: `K10,K01,K00=O_A(L^-A)` is valid but should be promoted as an explicit lemma rather than a citation shorthand.

### I. Additive endpoint collars

Noted a small notation defect: outside the central interval, positivity forces `a<=N-y` or `c<=y`; one must use the actual truncated kernel. The absolute lcm sum is `O(L^3)`, two logs give `O(L^5)`, and collar length `R` makes the total negligible.

### J. Proper powers/sign transfer

Checked that proper prime powers are already inside the exact Route086 von-Mangoldt identity. Only the Route085 squarefree-to-von-Mangoldt bridge contributes the known global `O(sqrt(N)L^2)` correction.

Combined Route010's counterexample witness with G151's `E_triangle=R_cent,m+small`; arbitrary-log errors are `o(N/L)`, so no sign or constant changes. Then used the newly certified low-boundary union to transfer the witness to the raw strict-high-high physical sum.

### K. One-sided parity

Verified `log b>=0`, `G_N(d)>0`, and on nonzero Möbius support sign equals `mu(a)mu(c)`. Therefore positive/same-parity cells can be ignored only for a lower bound. Retained Route100's Route101 warning that the resulting negative absolute mass is `gg N`, so the deletion is not a viable closure by itself.

## Finite corroboration

All finite checks were in-memory and made no project files.

1. Exact partition check: enumerated the full physical sum and the four low/high pieces for `N=20,30,42,60,84`, `R=2,3,4,5`. Maximum residual was floating roundoff around `3e-13`.
2. Lattice discrepancy check: for `N=200,500` and squarefree `a,c<=15`, compared the exact residue-class lattice sum with density times a numerical integral. Worst observed discrepancy divided by `L^2` was about `0.0783`.
3. Mixed-kernel diagnostic: directly computed `K00,K10,K01,K11` for several targets and `R=50,...,800`. `K00,K10,K01` decreased toward zero while `K11` moved toward the corresponding singular-series value. This was only a missing-residue diagnostic, not a proof.

The first finite-check script attempted to import `sympy`, which is absent from the Local Shell Python environment; it failed before producing any workspace output. A self-contained rerun succeeded.

## Final hostile disposition

No requested estimate fails. No term of scale `N/log N` or larger was uncovered in any low packet.

Proof-level repairs required in parent synthesis:

1. state the mixed `K10/K01/K00` sharp-Perron lemma explicitly, including the shrinking `N`-dependent Euler-product contour and sharp endpoint correction;
2. use the actual positivity-truncated kernel in additive endpoint collars.

With those repairs, Route100's low-boundary union and raw strict-high-high identity are certified. Same-parity deletion is certified only as a one-sided lower-bound maneuver and is quantitatively inadequate by itself.

Goldbach remains open.

## Finalization record

`RESULT.md` is frozen before hashing. The final SHA-256 and durable-child completion reference will be appended below after verification; `RESULT.md` will not be modified afterward.

## Frozen RESULT hash

- `RESULT.md` SHA-256: `84509386F82F276E8D2D77BDE5D195121C694A321F6DBD8433986D893BD8F42F`.
- `RESULT.md` will not be modified after this hash.


## Durable spawn reconciliation and completion

The first `child-complete` call was correctly blocked by historical spawn `spawn_2d029aad8b94459e`, which was still `WINDOW_BOUND` and had `conversation_url=null`, `worker_id=null`. Read-only `child-spawn-reconcile` classified it `RECONCILE_REQUIRED` and explicitly fenced replay.

Inspection showed that the historical attempt had never reached `PROMPT_SUBMITTED`; the current conversation itself was manually delivered and had already bound the required G218 durable LSM session. Following the same manual-supersede pattern recorded for neighboring G220, the stale attempt was terminalized through LWS's own allowed state-transition API:

`RECONCILE_REQUIRED -> WINDOW_BOUND -> FAILED`,

with `manual_superseded=true`, `do_not_replay=true`, the frozen RESULT hash, and an explicit reason that no browser open/send should be replayed. No browser mutation or prompt replay was performed.

The second normal `child-complete` call succeeded:

- durable task status: `completed`;
- legacy task state: `COMPLETED`;
- completion ref: `sha256:84509386F82F276E8D2D77BDE5D195121C694A321F6DBD8433986D893BD8F42F`;
- generation: `0`;
- protocol revision: `1`.
