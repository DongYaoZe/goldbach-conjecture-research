# G329 TRACE — independent audit of matched-moving-shift H3 reduction

Date: 2026-08-30
Durable child: `goldbach-g329-260830`
Logical session: `s_505e776dabccd1aa06f8b0aa`

## Scope discipline

- Started a new Local Shell durable Goal-mode session and bound it to G329.
- Read `tasks/G329.md` and `00_RESEARCH_PROTOCOL.md` first.
- Did **not** read `outputs/G308/RESULT.md` or `TRACE.md` until the independent derivation was written, SHA-256 hashed, and filesystem-readonly.
- All project writes are confined to `outputs/G329`.
- No Lean/lake and no push.
- Fixed even `N` remains fixed/adversarial throughout.

## Sources read independently before unblinding

1. `synthesis/PARENT_ROUTE_126_wave1_live_obstruction_map.md`.
2. `synthesis/PARENT_ROUTE_131_matched_moving_shift_H3_target.md` (required by task; this parent summary itself states the G308 target, but the G308 child files remained blinded).
3. `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`.
4. `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`.
5. M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111–123. Primary PDF inspected locally; Proposition 3 is on p.115 and quotes Corollary 1 of Siebert–Wolke. The PDF text extraction is stored as `murty_vatwani_chowla.txt` under G329.

## Independent derivation

Write
\[
\nu_R=c_R*\mu,
\qquad
\mathcal P_R(N)=\sum_{y=1}^{N-2}\nu_R(y)\Lambda(N-y).
\]
The endpoint `y=N-1` is exactly zero because `Lambda(1)=0`.

Set `M=N-2` and
\[
a_y=\nu_R(y)\Lambda(N-y),\qquad 1\le y\le M.
\]
Zero-extend `a_y`. For `1<=H<=M`, define
\[
C_h=\sum_{y=1}^{M-h}a_{y+h}\overline{a_y},\qquad 0\le h<H.
\]
For
\[
B_t=\sum_{j=0}^{H-1}a_{t-j},\qquad 1\le t\le M+H-1,
\]
every `a_y` occurs exactly `H` times in `sum_t B_t`. Cauchy plus exact energy expansion gives
\[
\boxed{
|\mathcal P_R(N)|^2
\le {N+H-3\over H}
\left(C_0+2\Re\sum_{h=1}^{H-1}(1-h/H)C_h\right).
}
\tag{T1}
\]
There is no omitted endpoint term.

For the real reflected selector sequence,
\[
\boxed{
C_h(N)=\sum_{y=1}^{N-2-h}
\nu_R(y)\nu_R(y+h)
\Lambda(N-y)\Lambda(N-y-h).
}
\tag{T2}
\]
Expanding both selector coefficients without absolute values yields
\[
\boxed{
C_h(N)=
\sum_{\substack{q,m,r,n\ge1\\rn-qm=h\\qm\le N-2-h}}
c_R(q)c_R(r)\mu(m)\mu(n)
\Lambda(N-qm)\Lambda(N-rn).
}
\tag{T3}
\]
Thus the same internal shift `h` moves both the selector shares and the two reflected prime arguments. The `c_R(q)c_R(r)` signs survive exactly; after grouping by the physical shares they push forward to `nu_R(y)nu_R(y+h)`.

## Diagonal and weakest h-average

The exact diagonal is
\[
C_0(N)=\sum_{y=1}^{N-2}\nu_R(y)^2\Lambda(N-y)^2.
\]
Since `|nu_R|<=1`, `Lambda(n)^2<=(log N)Lambda(n)`, and Chebyshev gives `psi(N)<<N`,
\[
C_0(N)\ll N\log N.
\tag{T4}
\]
Hence for `L=log N`, if `H/L^3 -> infinity`, the diagonal in (T1) is `o(N^2/L^2)`.

The weakest natural theorem interface produced by this vdC step is therefore the one-sided **signed Fejer average**
\[
\sum_{h=1}^{H-1}(1-h/H)C_h(N)
\le \varepsilon_N {NH\over L^2},\qquad \varepsilon_N\to0,
\tag{T5}
\]
uniformly for every sufficiently large fixed even `N`. This implies `P_R(N)=o(N/L)`. An absolute average is stronger than necessary.

For a power-log gain `P_R(N)<<N/L^{1+delta}`, the sufficient absolute version is
\[
\sum_{h<H}|C_h(N)|\ll NH/L^{2+2\delta},
\]
with `H>>L^{3+2delta}`. Route131's `K>=4+2delta` is safe but one logarithm stronger than necessary because it uses the crude pointwise diagonal `C_0<=NL^2` rather than (T4).

## q-dependent Type-I restoration audit

Route118 deletes, for each selector `q`, the actual-modulus Type-I range
\[
{d\over(d,q)}\le (N/q)^{1/2}(\log(N/q))^{-B}.
\]
Writing `d=ga`, `q=gb`, `(a,b)=1`, the equation `dk+qm=N` becomes
\[
ak+bm=N/g.
\]
Thus `m` occupies one residue class modulo `a`; its length is at most `X_q=N/q`, and the `log k` weight has total variation `O(log N)`.

Murty–Vatwani Proposition 3 (p.115), citing Siebert–Wolke, supplies
\[
\sum_{a\le X_q^{1/2}/(\log X_q)^B}
\max_{r\pmod a}\max_{Y\le X_q}
\left|\sum_{m\le Y\atop m\equiv r\,(a)}\mu(m)\right|
\ll_A X_q(\log X_q)^{-A},
\]
with **all** residue classes allowed. The gcd split costs divisors of `q`, absorbed by Route118's `sum |c_R(q)|tau(q)/q` ledger. Consequently the removed Type-I aggregate plus high-q tail is pointwise `O_A(NL^{-A})` for each fixed `N`.

Therefore restoring those pieces **before** vdC/TT* is legal at the complete signed-aggregate level. If `T_R` is the q-dependent survivor and `P_R=T_R+E_A`, then `E_A=O_A(NL^{-A})`; since `|P_R|<=psi(N)<<N`, the target `o(N/L)` is equivalent for `P_R` and `T_R`, and even the total squared difference is negligible after requesting spare logarithms.

However the same theorem does **not** justify restoring Type-I pieces separately after expanding the quadratic correlations `C_h`: those paired cross terms would require a new h-uniform/two-system estimate. The restoration must happen before squaring.

## Exact finite checker

`vdC_selector_checker.py` checks, for several small `(R,N,H)`:

- `nu_R=c_R*mu` coefficientwise;
- equality of (T2) and the full signed q,r expansion (T3);
- exact Fejer energy `H C_0+2 sum (H-h) C_h`;
- the Cauchy inequality with factor `M+H-1`.

`CHECK_OUTPUT.txt` ends with `ALL EXACT CHECKS PASS`.

## Independent freeze and unblinding

Before reading G308, the independent derivation was stored as `INDEPENDENT_DERIVATION.md`, hashed, and made readonly.

Independent derivation SHA-256:
`e284639cb5d867a5897c62103694bd6db1990b6804a62c762bddf4efbaca3166`.

Only then were `outputs/G308/RESULT.md` and `TRACE.md` opened.

## Comparison with G308 after unblinding

Agreements:

1. Same exact convolution pushforward: signed q,r variables recombine to `nu_R(y)nu_R(z)` for share-only kernels.
2. Same genuine new variable `h=z-y`.
3. Same matched-moving-shift correlation.
4. Same conclusion that q-dependent Type-I pieces may be restored at whole-aggregate level before squaring.
5. Same fixed-N quantifier and same conclusion that no closure theorem is currently available.

G329 refinements:

1. G308 writes a convenient coarse factor `(N+H)/H`; G329 gives the exact zero-extension factor `(N+H-3)/H` with endpoint `1<=y<=N-2-h`.
2. G308 explicitly notes that a signed Fejer average would be weaker; G329 records the precise one-sided sufficient bound (T5).
3. G308 uses `C_0<=NL^2`, yielding `K>=4+2delta`. G329 uses the elementary sharper `C_0<<NL`, yielding `H>>L^{3+2delta}` for the same power-log target. Thus G308's threshold is valid but nonminimal.
4. No contradiction with G308 was found in the core reduction.

G308 additionally proves a positive `d`-energy no-go for Cauchy-first architectures; G329 did not need that lemma to establish the requested matched-shift reduction, and the unblinded statement is compatible with the G329 guardrail.

## Classification

- exact matched-moving-shift reduction: `proved_lemma`;
- exact Fejer/vdC normalization and endpoints: `proved_lemma`;
- signed q,r preservation through share-first TT*/vdC: `proved_lemma`;
- one-sided signed Fejer theorem (T5): `open theorem premise`, but rigorously sufficient;
- Route131 absolute h-average: sufficient, stronger than necessary;
- q-dependent Type-I restoration before squaring: legal at whole signed-aggregate level;
- termwise restoration after squaring: not justified by the cited first-moment Möbius-BV theorem;
- Goldbach: OPEN.
