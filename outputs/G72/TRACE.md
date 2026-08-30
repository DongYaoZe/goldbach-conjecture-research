# G72 TRACE

Date: 2026-08-29
Durable child: `goldbach-g72-260829`
Logical session: `s_66041c143b867e208e4e2a42`
Run: `r_a3e77404bd34d58e18a62149`

## Constraints
- Hostile, independent audit of fine-cell localization versus the F4 `tau_2 x tau_2` pair-energy barrier.
- Only write under `outputs/G72`.
- No Lean/lake. No push.

## Sources read
- `00_RESEARCH_PROTOCOL.md` SHA256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G72.md` SHA256 `883495c93f46dac7e3bf60ac8f5c79a0311351fb2820b48ed67f51b57a461e9e`.
- Route026 `PARENT_ROUTE_026_semiprime_true_order_large_sieve_log_budget.md`.
- Route027 `PARENT_ROUTE_027_family_size_diagonal_barrier.md`.
- Both Route042 notes: root-minus-log primitive F4 BV and F4 one-sided bridge obstruction.
- Both Route043 notes: Iwaniec prime-modulus endpoint no-go and nonreduced low-divisor reduction.
- `outputs/G62/RESULT.md`, `outputs/G63/RESULT.md`.
- Parent probes `f4_pair_energy_probe.txt`, `f4_short_interval_energy_probe.txt`, and `route026_log_budget.txt`.

## Initial reduction
For an interval `I=[P,P+H)` and
`E(I)=#{(a,b,c,d) in I^4: ab=cd}`, write `a=gr`, `c=gs`, `(r,s)=1`; then `b=st`, `d=rt`.  Thus

`E(I)=sum_{(r,s)=1} L_I(r,s)^2`,

where `L_I(r,s)=#{k: kr,ks in I}`.  For `r<s=r+h`,

`L_I(r,r+h)` counts integers in `[P/r,(P+H)/(r+h))`, whose real length is

`ell(r,h)=(Hr-Ph)/(r(r+h))`, positive only for `h < (H/P)r`.

The permutation baseline is exactly `2H^2-H`; the genuine off-diagonal part is

`E(I)-(2H^2-H)=2 sum_{r<h+r,(r,h)=1} L(r,r+h)(L(r,r+h)-1)`.

This immediately shows that off-diagonal collisions require simultaneously `r > P/H` (room for a nonzero `h`) and roughly `r < H` (room for two distinct multipliers), hence the geometric window has logarithmic width `log(H^2/P)`.  The expected order in the polylog-fine regime is therefore `H^3/P * log(H^2/P)`, i.e. relative size `(H/P) log(H^2/P)` against the diagonal baseline.  In particular for `H=delta P` with polylogarithmic `delta`, the transition is `delta log P ~ 1`.

Further steps below verify the scale numerically, audit cell correlations under exact character orthogonality, and test dyadic/multiplicative/Mellin square-function summation.

## Energy theorem audit
- Exact identity: `E(I)=sum_(r,s)=1 L_I(r,s)^2`.
- Exact permutation baseline: `2H^2-H`.
- For `r<s=r+h`, the overlap interval has real length `ell=(Hr-Ph)/(r(r+h))`; genuine off-diagonal requires `L>=2`, hence `ell>1` and `r(H-r)>P`. Therefore `H<=2sqrt(P)` implies no genuine off-diagonal solutions.
- Universal upper bound from summing `ell^2+ell`: `E_off << H^3/P * (1+log_+(H^2/P))`.
- In the relevant regime `delta=H/P >= (log P)^(-C)`, visible-lattice-point counting in dyadic `r` blocks gives the matching lower bound `E_off >> H^3/P log(H^2/P)`. Hence `E=2H^2-H+Theta(H^3/P log(H^2/P))` and the relative transition is `delta log(P delta^2)`, i.e. `delta log P` for polylogarithmic localization.
- `energy_scaling.py` was saved and re-run. `energy_scaling.tsv` is reproducible from that script. At `P=100000`, `delta log P~1` gives off-diagonal `0.1572 H^2`; finite constants are not used as proof.

## Cross-cell / character audit
- Partitioning a coarse factor interval into `K~1/delta` cells reduces the **diagonal cell square function**, but the recombined coarse pair still has `||A||_2^2~P^2 log P`.
- Since the diagonal cell square sum is `<<P^2(1+delta log P)`, any synthesis inequality must pay squared-norm constant `C_delta >> log P/(1+delta log P)`. At `delta~1/log P`, this is a full `log P`.
- Exact nonprincipal character orthogonality was used rather than heuristic independence: `(1/phi(q)) sum_{chi!=chi0}|A(chi)|^2 = sum_{u=v mod q} A(u)A(v) - mass^2/phi(q)`. The equality subterm is `~P^2 log P`; the principal subtraction is only `~P^2`. Thus root-scale character averaging does not erase the cross-cell equality energy.
- `cell_correlation_probe.py` was saved and re-run. For `P=800,K=7`, 61.1% of coarse equality energy is cross-cell; anti-diagonal product bands recover 83.4% of coarse energy; for `q=809*811` the exact nonprincipal character average is 80.05% of coprime equality energy at this small scale.

## Partition variants tested
- Ordinary dyadic localization leaves the central quarter box pair energy unchanged.
- Multiplicative short intervals have the same reduced-ratio energy law after constant rescaling; correlations align along `i+j` product bands.
- Smooth partitions only add `delta^{-O(1)}` derivative losses; the no-go already holds in the ideal sharp/cost-free model.
- Mellin/DFT transform of cell indices moves the coherent sum into the zero-frequency mode. Parseval controls frequency average, not the required zero mode; the synthesis loss reappears there.
- Cotlar/Bessel almost-orthogonality with an `O(1)` constant is impossible because it would contradict the exact coarse/diagonal energy ratio.

## Log budget
Let `L=log P`, `P=x^(1/4)`, root modulus `q~P^2`.
- Balanced semiprime modulus/character sparsity supplies exactly `L^-2` in the ideal true-family-size quadratic constant.
- Coarse pair energies: unweighted `P^2 L`; pair with the distinguished HB log `P^2 L^3`.
- Post-Cauchy ideal family-size bound before the Route006 outer weight is therefore `x`; multiplying by `log q~L` gives `xL`.
- Even granting false perfect cell orthogonality at `delta<=1/L` would improve only to `x/L` before the outer weight, hence `x` after it, still far above `x/L^2`.
- Restoring the mandatory synthesis constant removes that fantasy gain entirely.
- Fine cells do not fix Iwaniec's endpoint crop: a balanced pair cell still has crop `Theta(1/L)` for a fixed multiplicative endpoint gap, or `O(delta/L)` if the theorem endpoint hugs the fine cell.

## Final classification
The fine-cell/square-function route is refuted as a source of the missing root-endpoint logarithm. The no-go applies to architectures that expose separate quadratic norms of the two `tau_2` halves, including vector-valued large sieve, Mellin/DFT, and bounded-overlap almost-orthogonality. A genuinely pre-Cauchy signed dispersion/Kloosterman/spectral estimate remains outside this certificate and is not ruled out.

Goldbach remains open.
