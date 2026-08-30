# G78 TRACE — exact constant audit of the canonical Omega=3 negative physical sector

Date: 2026-08-29
Durable child: `goldbach-g78-260829`
Logical session: `s_9f92a05e979a3113e9797cbf`
Active run: `r_e8b311f66ae437e0108e76d0`

Status: hostile audit complete. No Lean/lake. No push. Write scope restricted to `outputs/G78/`.

## 0. Protocol/session

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G78.md`. Started a NEW durable logical session in Goal mode and bound it with `python -m lws child-bind-session goldbach-g78-260829 --session-id s_9f92a05e979a3113e9797cbf`.

Mandatory parent inputs read: Routes006/010/014/035/053 and G43/G47/G54/G57/G70. Cross-checks: G71 (fresh 2024–2026 theorem hunt), G72/G73 (fine-cell no-go), G74 (reciprocal orientation), and the active G81 trace on the low-k remainder.

Primary sources checked: J. Wu 2008 (Lemma 2.2/U7); Runbo Li 2026 (definition of `C(N)` and `S11 <= 1.30656 C(N)N/log^2N`); J. Wu 2004 double sieve; J. D. Lichtman arXiv:2309.08522 (Hardy–Littlewood normalization and record upper-bound factors); R. C. Vaughan 2025 Selberg-sieve notes (two-linear-form Selberg normalization). PDF pages used in the audit were visually checked as required.

## 1. Exact physical coefficient and ordering

For squarefree canonical `m=p1 p2 p3`, `p1<p2<p3`, with `p1,p2~N^(1/4)`, `p3~N^(1/2)`, Route006 contributes `-mu(d) log d * Lambda(N-m)` for each high divisor `d|m`.

The relevant high divisors are `p3`, all three pair products, and `m`. Their coefficients are `+log p3`, `-2log m`, and `+log m`; hence the full fixed-m coefficient is exactly

`log p3 - log m = -log(p1p2)`.

There is no extra combinatorial factor: Wu/G54 U7 orders `p1,p2` as the two smallest prime factors, so a fixed squarefree triple has canonical multiplicity one.

Route053 redistributes but does not remove this derivative. Pairing the actual mutual-high terms `d=A=p1p2,k=p3` and `d=p3,k=A` gives `log(p3/A)`. The remaining complementary moduli `k=1,p1,p2` combine to `-log p3`. Their sum is again `-log A`.

Thus the positive mass with dangerous negative sign is

`W3(N)=sum log(p1p2) Lambda(N-p1p2p3)`

over the exact ordered canonical root triples; the physical contribution is `-W3(N)`. The low-k remainder alone is `W3,low=sum log p3 Lambda(N-m)`.

## 2. Singular normalization

Let `C0=prod_{ell>2}(1-1/(ell-1)^2)` and Li's `C(N)=C0 prod_{ell|N,ell>2}(ell-1)/(ell-2)`. Route010 uses `mathfrak S(N)=2 C(N)`.

For fixed `A=p1p2` with `(A,N)=1`, the forms `t` and `N-At` have local pair singular series

`mathfrak S_A(N)=mathfrak S(N) * prod_{j=1}^2 (p_j-1)/(p_j-2)`.

The extra factors are `1+o(1)` at quarter scale. If `(A,N)>1`, `Lambda(N-At)` forces a prime-power degeneration, power-negligible by the same logic audited in G57. Hence the displayed coprime singular factor is the main normalization.

## 3. Numeric constants: what they do and do not measure

Li's displayed constant has normalization

`S11 <= 1.30656 C(N) N/log^2 N`.

This is an **unweighted switched sieve count** over a broad U7/Buchstab region. The new primes introduced after Li's switch factor the prime-side switched variable, not the Route006 complement. Restoring the Route006 balanced Omega=3 physical weight costs

`log(p1p2) Lambda(N-m) <= (1/2+o(1))(log N)^2`.

Therefore the raw implication of Li's displayed bound is only

`W3(N) <= (0.65328+o(1)) C(N) N = (0.32664+o(1)) mathfrak S(N) N`,

two logarithms above the parent `N/log^2 N` scale. Thus the tempting comparison `1.30656 < 2.46909` is normalization-invalid.

Lichtman's 2023 theorem gives `G(a) <= 3.3907 Pi_a(a)` in the ordinary Goldbach equation and improves the historical factor 4. It does not directly transport to `p3, N-Ap3` uniformly over `A=p1p2~sqrt N`: after solving the sieve congruence, the prime residue is `N A^{-1} (mod d)`, which varies with both `A` and the sieve modulus. The factorable/fixed-common-residue beyond-root inputs behind the 3.3907 constant do not supply this moving-coefficient interface. G71's fresh 2024–2026 theorem hunt also found no current theorem that closes the required endpoint.

## 4. Best verified generic explicit pair-sieve constant that transports

For fixed `A` and a dyadic `p3` interval `I` of length `X~N^(1/2+o(1))`, classical Bombieri–Vinogradov is uniform in the reduced residue and therefore survives the modulus-dependent residue `N A^{-1} mod d`. Applying the standard prime-variable upper sieve gives the Bombieri–Davenport factor `4` relative to the Hardy–Littlewood two-form singular series:

`#{p3 in I prime : N-Ap3 prime} <= (4+o(1)) mathfrak S_A(N) X/(log X)^2`.

Since `log X=(1/2+o(1))log N`, in the balanced sector this is

`<= (16+o(1)) mathfrak S(N) X/log^2 N`.

This factor 4 is the strongest explicit generic constant justified by the checked standard interface while retaining the required arbitrary reduced-residue uniformity. Sharper modern Goldbach/twin constants use additional structure not verified for the moving coefficient `A=p1p2` here.

For ONE fixed triple of dyadic factor cells `p1~P1`, `p2~P2`, `p3~P3`, PNT gives quarter-scale counts

`#p1=(4+o(1))P1/log N`, `#p2=(4+o(1))P2/log N`.

Restoring `log(p1p2)~(1/2)log N` and `Lambda(N-m)<=log N`, the verified BV/sieve estimate yields

`W3(P1,P2,P3) <= (128*kappa_12+o(1)) mathfrak S(N) (P1P2P3/N) N/log^2 N`,

where `kappa_12=1` for a genuinely ordered disjoint pair of factor cells and `kappa_12=1/2+o(1)` when both quarter primes lie in the same symmetric cell and the exact order `p1<p2` halves the unordered pairs. More generally, for exponent cells `P1=N^(u+o(1))`, `P2=N^(v+o(1))`, `P3=N^(w+o(1))`, the coefficient before local factors is

`4*kappa_12*(u+v)/(u v w^2)`

for the full `log(p1p2)` weight, and `4*kappa_12/(u v w)` for the low remainder `log p3`; both equal `128*kappa_12` at `(u,v,w)=(1/4,1/4,1/2)`.

The exact local multiplier `prod_j (p_j-1)/(p_j-2)=1+o(1)` is retained before the last simplification. For a nonempty physical dyadic cell the lower endpoints satisfy `P1P2P3<N`, so a clean worst-cell envelope is

`W3(cell) <= (128+o(1)) mathfrak S(N) N/log^2 N`.

This is a **cell bound**, not a whole-sector bound. Factor-cell aggregation is not free. If the balanced quarter windows are polylogarithmically wide, scale aggregation contributes powers of `loglog N`; if one retains the full Wu U7 factor split `g<=log p1/logN<1/4`, there are `Theta(log N)` dyadic factor-split cells and the derivative-weighted unsigned sector returns to the familiar `N/log N` endpoint. Thus a generic absolute upper-sieve argument does not supply an N-independent `N/log^2N` constant for the total canonical negative physical sector.

## 5. Exact comparison to Route010/014

Route010/G43 proves that any sufficiently large counterexample forces **some centered dyadic k-block** to satisfy

`E_triangle,H <= -(2 e^gamma log2-o(1)) N/log^2 N`,

with `2 e^gamma log2 = 2.46909064980598...`.

Route014/G47 gives the stronger N-dependent least-missing-prime budget, but the universal worst case is still the Route010 primorial-like constant.

The full canonical coefficient `-log(p1p2)` is not one centered k-block: its five high-divisor occurrences lie in different complementary-modulus blocks. The mutual-high transpose pair lives at root `k=A,p3`; the transferred derivative lives at `k=1,p1,p2`. Therefore comparing the complete fixed-m physical coefficient to the Route010 root-block constant is category-invalid unless the corresponding centered mean and block allocation are reconstructed.

Even if this structural mismatch is ignored and the canonical mass is given the most favorable fixed-cell comparison, the verified coefficient is

`U_cell(N)=(128+o(1)) mathfrak S(N)`

versus `B=2e^gamma log2`.

For the primorial-like even targets that realize the Route010 worst case,

`mathfrak S(N)~e^gamma loglog N`,

so the gap between the **available upper bound** and the budget is

`U_cell(N)-B = 128 e^gamma loglog N - 2 e^gamma log2 + o(loglogN)`,

which tends to `+infinity`. Numerically `128 e^gamma = 227.977269502745...`; its ratio to the parent constant is `64/log 2 = 92.3324826169...` before the additional `loglog N` growth.

This does not claim the actual physical mass attains the upper bound; it proves that current positive upper-sieve control is nowhere near a uniform strict constant below the parent budget.

## 6. Interim hostile verdict

- exact fixed-m coefficient: `-log(p1p2)`;
- Route053 mutual-high first difference: exact, leaving low-k `-log p3`;
- canonical ordering multiplicity: one;
- main local pair factor: `mathfrak S_A(N)=mathfrak S(N)(p1-1)/(p1-2)(p2-1)/(p2-2)`;
- raw Li `1.30656` versus `2.46909`: invalid comparison;
- best checked generic residue-uniform fixed-A pair-sieve factor: 4 relative to the two-form Hardy–Littlewood singular series;
- one balanced factor-cell bound: `(128+o(1)) mathfrak S(N)N/log^2N` times the cell volume ratio;
- total canonical sector: no N-independent `N/log^2N` constant follows from generic absolute upper sieve after cell aggregation;
- therefore no uniform strict bound below Route010/014 is proved. Goldbach remains open.

## 7. Independent late cross-check: G80

After the calculations above were already obtained independently, `outputs/G80/RESULT.md` became available. It confirms the exact low-k coefficient `-log p3`, the same two-form singular factor, and the critical upper-sieve scale. It also proves a stronger obstruction not needed for the fixed-cell constant audit: by a PNT averaging construction over four independent prime intervals, there are infinitely many even `N` for which the isolated low-k physical remainder is `<=-cN/log^2N` for some absolute `c>0`. Therefore a uniform all-even-N little-o theorem for that isolated remainder is actually false.

This does **not** settle the sharp counterexample-specific constant comparison: G80's explicit convenient lower constant is tiny and unoptimized, and those averaged even targets are not asserted to be Goldbach counterexamples. It does, however, independently rule out the idea that the transferred derivative can simply be declared uniformly negligible.

## 8. Finite hostile checks

A dependency-free finite check over 35 ordered triples from `{3,5,7,11,13,17,19}` verified simultaneously

`C_full=-log(p1p2)`, `C_pair=log(p3/(p1p2))`, `C_low=-log p3`, and `C_pair+C_low=C_full`.

A second finite check verified the local root count of `t(N-At) mod ell`: for odd primes `ell`, exactly two roots when `ell` does not divide `AN`, and exactly one when `ell|AN`, on the tested coprime/degenerate cases. Both checks passed.

## 9. Completion

Final `RESULT.md` SHA-256 independently recomputed with `Get-FileHash`:

`31376A503C98EB0590864DFACB186871CDF39526120C365E25758A35D743BCC3`.

Final task-local files: `TRACE.md` and `RESULT.md` only.
