# G266 TRACE

## Session / scope
- Durable child: `goldbach-g266-260830`.
- LWS logical session: `s_04c28cf18ca92074f90faad8`; run `r_87b61a8cf3ecab61b99f83b7`.
- Goal mode enabled and child bound before substantive work.
- Write scope: only `outputs/G266`.
- Independent duplicate isolation: **did not read G265 RESULT/TRACE/task** beyond the prohibition in G266 itself.

## Sources read
- `tasks/G266.md`.
- `00_RESEARCH_PROTOCOL.md`.
- Parent synthesis Routes 111, 116, 117, 118, 120, 121, 122.
- Local primary-source tree `literature/baker_munsch_shparlinski_2103.12659_clean/main.tex`, especially lines 275--280 (Montgomery--Vaughan additive large sieve as equation `eq:classic`), 314--349 (coefficient norm / classical Farey specialization), and 1194--1217 (character families require coefficients zero on non-coprime arguments and reduction to primitive additive fractions).
- Local primary paper `literature/baier_sparse_large_sieve_0508417/sparse1.tex` inventoried as a possible sparse-modulus input; no specialized theorem from it has yet been invoked.
- Montgomery--Vaughan, *The large sieve*, Mathematika 20 (1973), 119--134: publisher/DeepBlue metadata and the primary PDF extract identify Theorem 1 as the spacing inequality `sum_r |S(x_r)|^2 <= (N+delta^{-1}) sum |a_n|^2` for arbitrary complex coefficients and points distinct mod 1 with spacing delta. (The direct PDF fetch through the web reader returned HTTP 403, so the exact statement was cross-checked against the locally stored BMS quotation, which explicitly cites MV Theorem 1.)

## Structural facts carried from parent
1. Route118 support: `c_R(1)=1`, `c_R(q)=0` for `2<=q<=R`, and every nonzero correction has `q>R` with `P^+(q)<=R`, `rad(q)>R`.
2. Route121: on a retained share `y=N-dk` with `s_R(y)<=R`, no nonzero `q>1` correction divides `y`; the same-share coefficient is exactly the `q=1` term.
3. The `q=1` post-BV survivor is the Route111/117 affine core
   `T_1(N)=sum_{dk+y=N, d>sqrt(N)L^{-B}} mu(d)mu(y)log k`
   up to already-negligible endpoint/collar changes.
4. A standard smooth multiplicative `q` localizer can equal 1 at `q=1` and vanish on `q>=R`, hence isolates `q=1` on the *actual* selector support.

## Current attack
Test dual additive large sieve / character large sieve / BDH-style second moments on the isolated `q=1` core and on the Route118 actual-modulus formulation. Key audits: (i) whether the family has a common coefficient sequence, (ii) what happens when the residue is nonprimitive, and (iii) whether Cauchy introduces a loss already larger than the target `o(N/log N)`.

## Exact nonprimitive audits

### A. Nonprimitive selector modulus `q` is negligible before expanding `Lambda`
For `S_q(N)=sum_{m<N/q} mu(m) Lambda(N-qm)`, put `g=(q,N)>1`. Every term has `g | (N-qm)`. If `Lambda(N-qm) != 0`, then `N-qm=p^j`; hence `g` must be a power of the single prime `p`. For fixed `q`, there are at most `O(log N)` possible exponents `j`, each contributes at most `log N`, so
`|S_q(N)| << (log N)^2` whenever `(q,N)>1` (and it is actually zero if `(q,N)` has two distinct prime factors).
Since `|c_R(q)| <= tau(q)` and `sum_{q<=Q} tau(q) <= Q(1+log Q)`, the whole nonprimitive-q band satisfies
`sum_{q<=Q_A,(q,N)>1} |c_R(q) S_q(N)| << L^2 Q_A(1+log Q_A)`.
Route118 has `log Q_A = O_A((log log N)^4)`, hence this is `exp(O_A((log log N)^4)) = o_A(N L^{-A0})` for every fixed `A0` after enlarging constants. Thus a q-level character attack may restrict to `(q,N)=1` at negligible cost.

### B. Nonprimitive *actual modulus* after `Lambda=mu*log` does not disappear
For `dk+qm=N`, let `g=(d,q)`. If `g\nmid N` there is no solution. Otherwise write
`d=g a`, `q=g b`, `N=g C`, `(a,b)=1`. Then
`m == C b^{-1} (mod a)`.
This residue need not be primitive. Put `h=(a,C)`, `a=h a0`, `C=h C0`. Every solution has `h|m`; write `m=h m0`. Then
`a0 k + b m0 = C0`, with `(a0,b)=1` and `(a0,C0)=1`, so `m0` is in a genuinely reduced residue class modulo `a0`.
Because the summand contains `mu(m)`, if `h` is not squarefree the term vanishes; if `h` is squarefree,
`mu(h m0)=mu(h) mu(m0) 1_{(m0,h)=1}`.
Thus multiplicative-character orthogonality is legal only after this exact gcd normalization and with an additional coprimality weight. This can reduce the conductor from `a=d/(d,q)` to `a0=a/(a,N/g)`, but the extra `1_{(m0,h)=1}` is not free and varies with `(q,d)`; no uniform gain is certified here. Additive large sieve avoids the reduced-residue requirement entirely.

## Dual-large-sieve calculation on the isolated q=1 core
Write the q=1 inner progression exactly as
`sum_k (log k) mu(N-dk) = P_d - (log d) M_d`,
where, on the common interval `R<n<N`,
`P_d = sum_{n == N (mod d)} mu(n) log(N-n)` and
`M_d = sum_{n == N (mod d)} mu(n)`.
(The `k=1` endpoint has total weight `log 1=0` in the difference.)

For a dyadic full-conductor block `D<d<=2D`, take the primitive additive-frequency projection
`P_d^* = d^{-1} sum_{h mod d,(h,d)=1} e(-hN/d) S_a(h/d)`,
`S_a(x)=sum_n a_n e(nx)`.
All reduced fractions `h/d` with `D<d<=2D` are `delta`-spaced with `delta >= (4D^2)^{-1}`. Montgomery--Vaughan Theorem 1 plus Hilbert-space duality gives
`sum_n |sum_{d~D} sum_{h*} b_{d,h} e(nh/d)|^2 <= (X+4D^2) sum_{d,h*}|b_{d,h}|^2`
for a sequence interval of length `X`.
Choose `b_{d,h}=mu(d)e(-hN/d)/d`. Then
`sum |b|^2 <= sum_{d~D} phi(d)/d^2 <= sum_{d~D} 1/d = O(1)`.
Therefore Cauchy in `n` yields
`|sum_{d~D} mu(d) P_d^*| <= ||a||_2 (X+4D^2)^{1/2}`.
For `a_n=mu(n)log(N-n)`, `X<=N`, `||a||_2 <= sqrt(N)L`, hence the MV dual large sieve gives `O(NL)` for `D<=sqrt N` and `O(D sqrt(N)L)` for `D>sqrt N`.
For the `M_d` piece, `||mu||_2<=sqrt N`, but the outer factor `log d` is `O(L)`, giving the same `O(NL)` scale.

This misses the required `o(N/L)` by a factor `L^2` already on the full-conductor primitive frequency block. For `D>sqrt N` it is worse than counting. Decomposing the full residue indicator into lower reduced denominators/conductors and applying positive second-moment bounds conductor-by-conductor cannot improve this full-conductor loss; it only adds divisor/log bookkeeping. A successful argument must therefore use cancellation that the large-sieve `l2` norm discards (outer `mu(d)`, cross-conductor cancellation, or a genuinely Möbius-specific dispersion estimate).

Equivalent second-moment ledger: for `A_d=sum_k (log k)mu(N-dk)`, Cauchy gives
`|sum_{d~D}mu(d)A_d| <= sqrt(D) E_D^{1/2}` with `E_D=sum_{d~D}|A_d|^2`.
To reach `o(N/L)` one needs
`E_D=o(N^2/(D L^2))`.
Near the Route111 cutoff `D=sqrt(N)L^{-B}`, this is `o(N^{3/2} L^{B-2})`. A coefficient-blind large-sieve treatment of the log-weighted sequence has scale `N^{3/2} L^{B+2}` instead: exactly four logarithmic powers too large in the second moment, corresponding to the `L^2` gap after the outer Cauchy step. The diagonal of the *actual* dispersion expansion is only `O(NL^2)`; the waste comes from bounding the off-diagonal family without using two-Mobius cancellation.

## q-family / BDH organization: support-gap and common-sequence barriers

### Positive-square large-sieve families are deletion/localization stable
The selector support after Route118 is `{1} union (R,Q_A]`. Let `w_R(q)` be any ordinary smooth multiplicative localizer satisfying `w_R(1)=1` and `w_R(q)=0` for `q>=R`. On the actual support, `w_R(q)c_R(q)=1_{q=1}` exactly.

Every classical additive large-sieve, sparse-large-sieve, character-large-sieve, or BDH variance step of the form
`sum_{q in S} positive_weight(q) * |E_q|^2 <= B(S)`
is monotone when moduli are deleted. Therefore, if the signed `q` aggregate is first put through Cauchy/duality into such a positive second moment and the resulting estimate is claimed uniformly for ordinary q-localizers, the same argument applies to `w_R` and must bound the singleton `q=1` term. In G266 that singleton is the Route121/111 fixed-target two-Mobius core. Hence a genuinely cross-q use of `c_R` must occur **before** any deletion-monotone squaring/absolute-value step and cannot be packaged as a localization-stable ordinary large-sieve theorem.

Baier's sparse-modulus formulation is still a positive sum of squares over a chosen set `S` of moduli (classical baseline (1), and Theorem 1 refines its constant using distribution of `S`). Sparsity of the correction band can reduce a square-sum constant but cannot remove the atom `q=1`; the atom survives every such deletion-stable estimate.

### Standard q-level large sieve lacks a common coefficient sequence
At the unexpanded level
`S_q(N)=sum_{m<N/q} mu(m)Lambda(N-qm)=sum_{n<N, n==N mod q} Lambda(n) mu((N-n)/q)`.
For `(q,N)=1` the residue class for the prime variable is reduced, but the coefficient attached to `n` is `Lambda(n) mu((N-n)/q)` and therefore depends essentially on `q` through the quotient. Classical additive/character large-sieve theorems require one coefficient sequence `a_n` shared by the sampled fractions/moduli. Treating `mu((N-n)/q)` as a q-independent bounded coefficient is impossible; replacing it by absolute value destroys the Möbius sign and gives only counting-size bounds. Expanding `Lambda=mu*log` creates a common Möbius sequence in the progression variable, but then Route118's actual-modulus Type-I BV already performs the legal one-sign cancellation and leaves the two-sign post-square-root core.

### Summing q before squaring reconstructs the selector
Fourier reorganization does not manufacture a new q-average. For every additive frequency alpha,
`sum_q c_R(q) sum_m mu(m)e(qm alpha) = sum_y (c_R*mu)(y)e(y alpha) = sum_y nu_R(y)e(y alpha)`.
Thus the most direct signed-q harmonic recombination is exactly the original selector. Pairing with `Lambda` returns `(Lambda oplus nu_R)(N)`. A coefficient-blind Parseval/Cauchy bound is at best
`||Lambda||_2 ||nu_R||_2 <= sqrt(N log N)*sqrt(N) = O(N sqrt(log N))`,
using `sum_{n<=N} Lambda(n)^2 << N log N`; this is far above `o(N/log N)`. The only possible gain is arithmetic cancellation in the same fixed signed aggregate, not generic Hilbert-space large sieve.

## Provisional verdict
- There is a useful **positive lemma** removing q-level nonprimitive selector moduli `(q,N)>1` at arbitrary-log scale.
- Standard dual/additive/character/sparse large-sieve or BDH organizations that become positive second moments do **not** cross the q=1 support gap. Their q-localized interface contains the isolated q=1 core, and the direct MV dual bound on that core is `O(N log N)`, not `o(N/log N)`.
- A surviving research possibility is a non-local theorem for the **one fixed signed selector aggregate** that exploits `c_R(q)` before squaring and is not stable under ordinary q-localization. No such theorem has been identified here.

## Finalization
- Finite dependency-free sanity checks were run for the q-level nonprimitive lemma and the exact gcd normalization; all tested cases passed. These checks are bug detection only, not proof inputs.
- `RESULT.md` was finalized and then made read-only before hashing.
- Frozen RESULT SHA-256: `c3ca8a707d294374174779c8cd67965b74dc9f20acab11c295d5a22ef08dbeb1`.
- Intended workspace write set for this child: exactly `outputs/G266/TRACE.md` and `outputs/G266/RESULT.md`.
- No Lean/lake command was run. No Git push/reset/clean/rebase was run. G265 was not read.
