# G343 TRACE — matched-shift prime-pair main versus selector signs

Date: 2026-08-30
Durable child: `goldbach-g343-260830`
Logical session: `s_ccdc83a3f6d1d500bd0e0647`
Active run: `r_35a6982928b6c657c2943991`

## Scope and discipline

Task G343 asks only for a main-term recombination audit inside Route137: open/approximate the prime pair while keeping selector/Möbius signs exact, and determine whether its Hardy--Littlewood/local main cancels after the signed outer summation.

Write restriction: only `outputs/G343/` is modified. No Lean/lake command is run. No push is performed. G343 contains no instruction naming a sibling as an independent duplicate; nevertheless the derivation was reconstructed from parent synthesis and primary sources rather than importing a sibling result.

## T01 — new durable Goal session and bind

Started fresh Local Shell MCP logical session

- session `s_ccdc83a3f6d1d500bd0e0647`;
- run `r_35a6982928b6c657c2943991`;
- Goal plan `accccba81b7c4a73a08d1dd59af44407`.

Binding command succeeded:

`$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g343-260830 --session-id s_ccdc83a3f6d1d500bd0e0647`.

## T02 — protocol and parent routes read independently

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G343.md`;
- `synthesis/PARENT_ROUTE_137_matched_shift_common_gcd_truncation.md`;
- `synthesis/PARENT_ROUTE_131_matched_moving_shift_H3_target.md`;
- `synthesis/PARENT_ROUTE_134_matched_shift_is_short_interval_energy_guardrail.md`;
- `synthesis/PARENT_ROUTE_136_wave3_live_obstruction_map.md`;
- `synthesis/PARENT_ROUTE_109_nonboundary_Mobius_selector.md`.

Recovered exact Route137 structure:

`C_h(N)=sum_y nu_R(y)nu_R(y+h)Lambda(N-y)Lambda(N-y-h)`;

`nu_R=b_R*a_R`, with `b_R(s)=mu(s)1_{s<=R}`, `a_R(u)=mu(u)1_{P^-(u)>R}`;

after differencing, `s=ga,t=gb,h=g ell`, `bv-au=ell`, and `mu(ga)mu(gb)=mu(a)mu(b)`.

Route137 already proves the large common-gcd family `g>log^{A+3}N` arbitrary-log negligible. G343 therefore works in the retained polylog g-family and does not reopen Route125 zero mode.

## T03 — primary literature checked

### MRT averaged Chowla

Primary cached source: `outputs/G112/sources/mrt_chowla/Chowla.tex`, Matomäki--Radziwiłł--Tao, *An averaged form of Chowla's conjecture*, arXiv:1503.05121.

Read Theorem 1.2 (source label `main`): for 10<=H<=X,

`sum_{h_1,...,h_k<=H}|sum_{n<=X} lambda(n+h_1)...lambda(n+h_k)|`

is bounded by

`k(loglog H/log H + log^{-1/3000}X) H^k X`, with the stronger fixed-first-shift form. Source states the same argument gives Möbius. Read Theorem 1.7 (source label `elliott-thm`): fixed affine coefficients are allowed, with an `A^2` coefficient-size loss and one required multiplicative factor.

### MRT long-shift prime pairs

Primary cached source: `outputs/G112/sources/mrt_hl/correlations-repaired.tex`, Matomäki--Radziwiłł--Tao, *Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges*, arXiv:1707.01315.

Read Theorem 1.3 (source label `unav-corr`). Item (i) gives the prime-pair Hardy--Littlewood asymptotic for all but `O(H log^{-A}X)` shifts only when `H>=X^{8/33+epsilon}`. Item (iv) gives Goldbach asymptotics only for most targets in a target interval. Neither gives an every-fixed-N polylog-shift theorem required by G343.

### Lichtman--Teräväinen HLC average

Primary cached source: `outputs/G112/sources/lichtman_teravainen/main.tex`, Jared Duker Lichtman and Joni Teräväinen, *On the Hardy--Littlewood--Chowla conjecture on average*, arXiv:2111.08912.

Read Theorem 1.2 (source label `thm_hybrid`) and Theorem 1.6 (source label `thm:multsums`). They reach `H>=(log X)^{ell+epsilon}` for common-orientation fixed affine shifts and give averaged relative saving `loglog H/log H`. The Route137 hard atom has a reflected prime pair versus a Möbius pair; after either orientation change one family has slope `-1` and growing intercept N, so the theorem cannot be inserted directly while retaining multiplicativity.

## T04 — derive the affine prime forms

For fixed pairwise-coprime `g,a,b` and `(ab,ell)=1`, choose `u0 mod b` by `a u0=-ell mod b`, then

`u=u0+b n`, `v=v0+a n`, `v0=(a u0+ell)/b`.

The prime arguments are

`L1=N-ga u0-gab n`, `L2=L1-g ell`.

Thus common slope is `gab` and gap is `g ell`.

## T05 — exact local residue count

For each prime p, directly counted roots of `L1 L2 mod p`.

- p not dividing gab: root count 1 if p|gell, otherwise 2.
- p|g: both forms equal N mod p; impossible if p|N, otherwise no roots.
- p|a: constants N and N-gell; impossible if p divides either, otherwise no roots.
- p|b: constants N+gell and N; impossible if p divides either, otherwise no roots.

For even N, admissibility forces gab odd and ell even.

Comparing the no-root local factors with the ordinary pair singular series gives on admissible cells

`S_cell = S(g ell) prod_{p|g} p/(p-1) prod_{p|ab} p/(p-2)`.

This was derived from scratch rather than inferred from a route summary.

## T06 — exact matched-shift mean of the local singular series

For the truncated ordinary pair series `S_z(g ell)`, averaging ell over the primorial period gives exactly

`mean_ell S_z(g ell) = prod_{p<=z,p|g} p/(p-1)`.

At p not dividing g, the local average is exactly 1; at p|g, the collision factor persists. Hence for g=1 the mean is exactly 1. The matched-shift average therefore has no zero-main mechanism.

A standard-library exact rational checker verified this for z=5,7,11 and g=1,3,5,15.

## T07 — exact selector recombination

Introduced the finite local prime model

`Lambda_z^loc(m)=prod_{p<=z} p/(p-1) 1_{p not|m}`.

Keeping selector signs exact and replacing only the prime pair by this model, the Route137 decomposition reassembles coefficientwise to

`sum_y nu_R(y)nu_R(y+h) Lambda_z^loc(N-y)Lambda_z^loc(N-y-h)`.

Therefore the prime main does not vanish after the a,b,u,v/selector sum. It becomes a local-weighted selector autocorrelation. Pulling out `S_z(h)` would require a separate selector-residue equidistribution theorem and is not an identity.

For the hard atom g=a=b=1 the residual is

`sum_u a_R(u)a_R(u+ell) L_z(N-u,ell)`.

If a future theorem allows scalar main extraction, it projects to

`S(ell) sum_u mu(u)mu(u+ell)1_{P^-(u(u+ell))>R} W(u)`.

This is the frozen residual main.

## T08 — finite exact noncancellation checks

Using exact `fractions.Fraction`, for N=102,R=5,h=2,z=11:

- full selector-weighted finite local main = `17787/256`;
- hard rough atom finite local main = `5929/64`.

Also verified the affine-cell local formula against direct residue enumeration; example `(g,a,b,ell,N,z)=(1,1,3,2,104,11)` gives `2079/512` both ways, and inadmissible examples give zero.

These checks refute a universal algebraic cancellation identity only; they are not an asymptotic experiment.

## T09 — theorem ledger / no-match conclusion

1. Prime-pair error: MRT 2019 needs H>=X^(8/33+eps), whereas Route137 H is polylog. No match.
2. Polylog HLC: Lichtman--Teräväinen reaches polylog H but not the reflected fixed-N orientation. No match.
3. After formally extracting the prime main, MRT averaged Chowla gives relative saving only about `loglog H/log H`. For H=log^K N this is ~`logloglog N/loglog N`, far above Route131's required inverse powers of log N. General growing a,b cells also incur coefficient/family losses not covered uniformly.

Conclusion: no exact prime-main cancellation and no current theorem closure. Goldbach remains open.

## Output artifacts

- `outputs/G343/RESULT.md`
- `outputs/G343/TRACE.md`
- `outputs/G343/local_main_checker.py`

Final hash/completion record is appended to this TRACE only after RESULT is frozen.

## T10 — RESULT freeze

`RESULT.md` was frozen after all mathematical/provenance edits and validation. SHA-256:

`b677c097eb42487d38be87cdb2732d122f97346d946fdafa438d4badd5b176c0`

No subsequent edit to `RESULT.md` is permitted. Durable-child completion uses completion ref `sha256:b677c097eb42487d38be87cdb2732d122f97346d946fdafa438d4badd5b176c0`.

## T11 — durable completion

LWS `child-complete` succeeded with:

- `durable_task_status=completed`;
- `legacy_task_state=COMPLETED`;
- completion ref exactly `sha256:b677c097eb42487d38be87cdb2732d122f97346d946fdafa438d4badd5b176c0`.

No browser replay/reconciliation mutation was needed for G343.
