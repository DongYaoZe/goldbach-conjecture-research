# G911 TRACE — unrestricted Ω(r)=7 coherent beta=4/7 endpoint

Date: 2026-09-01  
Durable child: `goldbach-g911-260901`  
Logical session: `s_32505c22fd9e17d057085870`

## T00. Task and protocol

Read `tasks/G911.md` and `00_RESEARCH_PROTOCOL.md`.

Constraints enforced:

- one fixed adversarial sufficiently large even target `N`;
- no target averaging used positively;
- physical one-count and sign chronology retained;
- no sign reused after positivity;
- exact algebra separated from inherited/project results, source use, candidate reasoning and finite diagnostics;
- no Lean/lake;
- no push;
- writes restricted to `outputs/G911/`.

Task SHA-256: `481fff26c2984d7ad851a27650149815c40e46993d4d0da4325a15ad962c9638`.
Protocol SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

## T01. Durable session

Started logical session `s_32505c22fd9e17d057085870`, label `goldbach-g911-260901`, and bound the LWS durable child `goldbach-g911-260901` to it.

Goal objective: attack the unrestricted squarefree `Omega(r)=7` beta=4/7 endpoint without positive summation of the six residual-prime scale degrees.

## T02. Dependency search

Searched the workspace for:

- `Omega(r)=7`, `Omega=7`;
- `beta=4/7`, `4/7 endpoint`;
- prescribed-window versus unrestricted residual results.

The relevant chain was:

- G721 / Route370: prescribed J=7 Vaughan--Irving candidate below 4/7;
- G747: hostile source block on hard-modulus dependence;
- G815: equality-specific Abel/Stieltjes hard-modulus repair;
- G858: hostile promotion of that repair on compact interior;
- G775/G818/G860: unrestricted squarefree Omega=7 canonical scale partition and interior extension;
- G817/G859: prescribed-window endpoint candidate ledgers;
- G774: second-opening/prime-atom no-go;
- Route409: maintained promotion of compact strict interior and explicit statement that unrestricted 4/7 endpoint remains open.

Frozen/hash-valid dependencies rechecked directly included:

- G815 RESULT `1f1eefde0135d60fc54cc808a6537a4d8d8335046310532979dcaa3cb2b80099`;
- G817 RESULT `ef6da458cb8833a00fd5019f82699d3804a4ad25bbf486cd67b390dda513883a`;
- G858 RESULT `62572c7698d43f8f00a927d3c7c8678613ac815e6e888b05e32e0d714b25667f`;
- G859 RESULT `5b3aa09fd20b030e7bbe4c858fd45ceb2e562c91e8210393210e7bf5f847e5f6`;
- G860 RESULT `48af6d383691d85477691d881a611e46bf0042875b7d05f9fb4b23851e5e32e0`;
- G774 RESULT `c8aca139f76c3400af5e41d582e18142b144a7446abe66939f570e00d88c13e6`.

G909 was still incomplete during G911 work (checker files only, no final RESULT) and was not used positively. G910 output was absent at the dependency gate.

## T03. Primary source reread

Read directly the cached primary TeX:

`outputs/G483/sources/irving-src/kloost_paper2.tex`

SHA-256:

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Key source facts rechecked:

1. Irving defines
   `W_{a,q}=sum_{l~L,m~M} alpha_l beta_m e(a overline{lm}/q)`.
2. Type I is the case `beta_m=1`.
3. The direct Type-I proof starts by taking the absolute value separately for each outer `l` and applying the incomplete reciprocal/Weil estimate to the inner `m` sum.
4. Hence the source Type-I interface does not exploit cancellation across outer `l`.
5. Type II has a different Cauchy/modulus-average structure and requires the coefficient arrays to be independent of the running theorem modulus, as already audited in G747/G815/G858.

Read the cached Fouvry--Shparlinski 2011 text at its explicit Vaughan section, SHA-256

`ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

This was used to verify the source shapes of W1--W4 and to avoid overclaiming that every Vaughan short coefficient is literally `mu(d)`.

Current 2026-09-01 web status check:

- Irving arXiv:1301.6372 remains live;
- Fouvry--Shparlinski, Acta Arith. 150.3 (2011), remains live at IMPAN;
- no withdrawal/correction affecting the used statements surfaced.

## T04. First attempted mechanism: use residual Möbius sign across scale cells

For unrestricted squarefree `Omega(r)=7`, immediately

`mu(r)=(-1)^7=-1`.

Therefore there is no residual Möbius alternation between canonical scale cells at all.

This already blocks the most naive signed-cell recombination.

Stronger exact identity for literal squarefree Vaughan `mu(d)` subpieces:

`mu(r) mu(d) = lambda(rd)`.

This holds even with overlap `(r,d)>1`, because Liouville uses prime factors with multiplicity and `Omega(rd)=Omega(r)+Omega(d)`.

Conclusion: on these literal subpieces, after grouping `ell=rd`, the bare Möbius sign is decomposition-blind. Internal scale movement cannot generate cancellation at fixed `ell`.

Guardrail recorded: not every Vaughan coefficient is `mu(d)`; W2/W3/W4 have source-specific coefficients. The exact conclusion is only that residual `mu(r)` and literal `mu(d)` cannot be the missing mechanism.

## T05. Second attempted mechanism: recombine all scale cells before Irving

The canonical unrestricted partition is a disjoint identity

`1_R7(r)=sum_k 1_{C_k}(r)`.

A smooth Mellin partition is similarly only a partition of unity on the log-prime scale simplex. It introduces no new physical phase. The reciprocal oscillation depends on the same physical product `r p`, not on the label of the scale cell.

Question: if all cells are recombined before applying Irving, can their interference survive?

Primary Type-I answer: no in the current theorem. The proof begins with an outer triangle in `ell`, before the inner incomplete reciprocal estimate. Thus the theorem sees `|alpha_ell|` and discards cross-`ell` interference.

This identifies a stronger obstruction than the G860 bookkeeping statement `O(L^6)` scale entropy: the theorem interface itself erases the desired interference.

## T06. Third attempted mechanism: another Vaughan/Heath--Brown opening

Imported/rechecked G774 prime-atom lemma. Any finite exact multiplicative identity evaluated on prime support has terminal configurations with one nonunit factor; recombination returns the original `Lambda(p)` giant-prime packet.

At beta=4/7:

- residual exponent `lambda=1/7`;
- giant exponent `nu=5/14`.

For the terminal `r p`:

- a physical divisor not containing `p` divides `r`, hence exponent <=1/7;
- a physical divisor containing `p` has exponent >=5/14.

Thus no physical divisor has exponent in `(1/7,5/14)`.

This is exactly the interior factor range which ordinary Irving Type II would need. Repartitioning the seven residual primes cannot help because every residual subset still has exponent <=1/7.

Conclusion: another finite multiplicative opening can clean nonterminal corrections but cannot remove the terminal endpoint.

## T07. Endpoint logarithmic comparison

Used G859 only with its stated candidate status.

Prescribed-window asymmetric ledger:

`F(u,v)=max(u-4, v-3, -1-u/4, -2-v/4)`.

At `u=12/5`, `v=4/5`, `F=-8/5`.

The unrestricted positive residual ledger available in G860 replaces `R L^-7` by `R L^-1+o(1)`, a +6 shift. Therefore the same comparison becomes

`max(u+2, v+3, 5-u/4, 4-v/4)`

and equals `22/5` at the same optimizer.

To reach `o(N/L)`, exponent must be < -1, so relative to this normalization a new theorem needs a gain strictly larger than `27/5` logs on the binding branch.

This is a conditional successor benchmark, not a lower bound for all methods.

G817 symmetric comparison: `-7/5 + 6 = 23/5`, agreeing with G860's older endpoint ledger.

## T08. Mellin square-root entropy diagnostic

Tested the most optimistic generic scale-orthogonality idea: if a six-dimensional Mellin square function reduced an `L^6` number of scale cells to a square-root `L^3` cost while preserving the G859 prescribed-cell estimate, the endpoint exponent would be

`-8/5 + 3 = 7/5`.

This is still above the target `-1` by `12/5`.

Hence scale-label orthogonality alone is insufficient even in this optimistic comparison. A useful Mellin theorem must act on the reciprocal `r` oscillation itself and provide additional cancellation beyond root entropy.

Classification: candidate quantitative diagnostic, not a theorem about every square-function method.

## T09. Successor theorem isolated

The correct target is a pre-triangle terminal theorem retaining the unrestricted residual sum inside the oscillatory norm, schematically

`sum_{q~P} w_q | sum_{r in R7(R)} a_r sum_{p~G prime} b_p e_q(a overline{rp}) Psi_q(r,p) |`.

Requirements:

- exact unrestricted seven-prime one-count;
- fixed target `N`;
- exact hard-modulus-separated BV/local factors;
- numerator gcd and target exceptions retained;
- no positive outer triangle over `r`/`ell` before exploiting oscillation;
- no target averaging;
- after full restoration, any `N L^{-1-delta}` with fixed delta>0 closes this endpoint component.

Candidate theorem families: residual-averaged Type I, reciprocal large sieve in `(r,q)`, reciprocal-sensitive six-scale Mellin square function, or pre-triangle dispersion.

## T10. Diagnostic checker

Created `outputs/G911/checker.py` and ran it.

Output:

```text
G911_CHECK_PASS
sign_identity_cases= 1024
beta= 4/7 lambda= 1/7 nu= 5/14
terminal_divisor_gap=( 1/7 , 5/14 )
G859_prescribed_best= -8/5
G859_unrestricted_positive_ledger= 22/5
successor_log_gain_needed_strictly_more_than= 27/5
G817_symmetric_unrestricted= 23/5
```

The checker is diagnostic only.

## T11. Mathematical classification

Proved in G911:

- `mu(r)=-1` throughout unrestricted squarefree Omega=7;
- `mu(r)mu(d)=lambda(rd)` for squarefree literal `mu(d)` pieces;
- a scale/Mellin partition alone introduces no new physical phase;
- current Irving Type I has a pre-Weil outer triangle and therefore cannot use cross-`ell` scale interference;
- terminal prime atom has exponent divisor gap `(1/7,5/14)`;
- finite multiplicative reopening + current Type I does not close the unrestricted endpoint.

Comparison/candidate:

- G859-normalized unrestricted positive exponent `22/5`;
- conditional new-theorem benchmark `>27/5` logs;
- square-root `L^6 -> L^3` scale entropy alone still leaves `12/5` logs beyond target.

Open:

- a residual-averaged pre-triangle terminal theorem;
- unrestricted squarefree Omega=7 at beta=4/7;
- whole U1 equality;
- binary Goldbach.

Goldbach remains OPEN.

## T12. Final freeze / validation

Final authoritative validation:

- `RESULT.md` frozen read-only;
- final RESULT SHA-256: `e18ff922a54b989a5945c0d7b7a23128230bdb34071ba94603449026ad12f507`;
- `RESULT.sha256` matches exactly;
- final checker rerun: `G911_CHECK_PASS`;
- `git diff --check -- outputs/G911` clean;
- scoped Git status shows only the child-owned `outputs/G911/` directory for G911;
- initial Local Shell secret scan on `outputs/G911/**`: zero findings, with one final scan after this append;
- ordinary-file set: `checker.py`, `checker.txt`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`;
- no Lean/lake; no push; no reset/clean/rebase/commit.

Final classification:

`EXACT CROSS-SCALE SIGN NO-GO + PRIMARY TYPE-I OUTER-TRIANGLE BARRIER + TERMINAL DIVISOR-GAP OBSTRUCTION; NEW PRE-TRIANGLE RESIDUAL-AVERAGED TYPE-I / RECIPROCAL SQUARE-FUNCTION REQUIRED`.

Unrestricted squarefree `Omega(r)=7` at `beta=4/7` remains OPEN. Whole U1 remains OPEN. Goldbach remains OPEN.
