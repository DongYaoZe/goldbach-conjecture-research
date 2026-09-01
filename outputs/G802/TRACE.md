# G802 TRACE — Bado singular-series and normalization audit

## Scope and protocol

- Fixed one adversarial sufficiently large even `N` throughout.
- Task: compare Bado's bad-semiprime upper main with Runbo Li's `D_{1,2}` lower main at the exact count/constant level.
- No target averaging used positively.
- No Lean/lake. No push.
- Only `outputs/G802` written by this child.
- Finite/numerical computations below are diagnostics only.

## Source chronology

1. Read `00_RESEARCH_PROTOCOL.md` and `tasks/G802.md`.
2. Located frozen predecessor G771 and Route385 only to identify the candidate/source. G771 is hash-valid but explicitly leaves normalization unaudited; its conclusion was not assumed.
3. Read Runbo Li primary author PDF for *On Chen's theorem, Goldbach's conjecture and almost prime twins II* and checked the published Mathematical Reports record. Visually checked the PDF pages containing the definition/main theorem and theorem-proof material. Extracted:
   - `P_r`: at most `r` prime factors counted with multiplicity;
   - `D_{1,2}` definition;
   - exact `C(N)`;
   - final `4D_{1,2} >= 7.8912 C(N)N/log^2N`, hence `1.9728`.
4. Read Bado's author-uploaded ResearchGate full text (19 Aug 2026, DOI `10.13140/RG.2.2.17384.64003`) directly. Checked the definitions, equation (7), Lemmas 3.1–3.5, Lemma 4.2, Proposition 4.5, Lemma 5.1, Proposition 5.3, Proposition 5.4, Section 6 comparison, Appendix A, and Appendix B.
5. Targeted status searches on 2026-09-01 found Li's published article and no correction/retraction; Bado remained an author-uploaded fresh preprint with no correction/withdrawal found in the targeted search. Bado is treated only as the object of audit, not imported as verified literature.

## Independent derivations

### A. Local Euler factor

For odd `ell` not dividing `N`, among nonzero residues `(r,q) mod ell`, exactly `ell-1` of `(ell-1)^2` satisfy `rq=N mod ell`. Thus `g(ell)=1/(ell-1)`.

Derived exactly

`1-1/(ell-1) = (1-1/ell)(1-1/(ell-1)^2)`.

Mertens excluding `2` gives `2e^-gamma/log z`; omitting factors `ell|N` multiplies by `(ell-1)/(ell-2)`. Therefore

`V_N(z)=(2e^-gamma+o(1)) C(N)/log z`

with exactly Li's `C(N)`. Ordinary HL convention would be `2C(N)`, but neither compared Chen coefficient uses that convention.

### B. Count multiplicity

For each semiprime complement `m=N-p`, the nondecreasing factorization `m=rq`, `r<=q`, is unique, including `r=q`. Therefore Bado's bad triples are in bijection with a subset of the semiprime `p` values in Li's count. No ordered-pair factor 2.

Prime complements are outside `B_a` and automatically good with formal factor `r=1`.

Found the literal `Omega(1)` issue: Bado's `Omega(N-p)<=2` can include `N-p=1` under standard convention. This is at most one prime `p`; repair the definition with `N-p>=2` or an `O(1)` subtraction.

### C. Baseline local coefficient

At `z=N^(1/2)` and level `D=N^L`, `s=2L`. Since `F(s)=2e^gamma/s`,

`V_N(z) F(2L) ~ (4e^-gamma C/logN)(e^gamma/L) = 4C/(L logN)`.

Thus Bado's `4/L` normalization is correct.

### D. Prime-pair hyperbolic mass

Re-derived from PNT:

`dX_rho=(1+o(1)) N/logN * d rho/[rho(1-rho)]`.

On compact `rho<1/2`, the smaller factor is automatically the `r` variable for large N, so this is already the once-counted orientation relevant to `r<=q`.

### E. Global baseline coefficient

Derived

`K0(a)=4 integral_{(a-1)/a}^{1/2} d rho/[rho(1-rho)^2]`

and partial fractions give exactly

`K0(a)=4(2-a-log(a-1))`.

Diagnostic Python, not proof:
- `a=221/125=1.768`;
- `tau=96/221=0.434389140271493...`;
- `K0=1.983862183337859...`;
- `K0-1.9728=0.011062183337859...`.

A second diagnostic checked the local algebra on sample odd primes. No external numerical library was required for the final check.

### F. Endpoint ledger

- `rq<N/log^K N`: Bado gives `O(N loglogN/log^(K+1)N)=o(N/log^2N)`.
- lower rho shift `O(loglogN/logN)`: no fixed coefficient because the integrand is bounded near `tau=96/221`.
- diagonal `rho in (1/2-delta,1/2]`: separately `O(delta C(N)N/log^2N)+o(N/log^2N)`, then `delta->0` after `N->infinity`.
- physical squares `r=q` live here and remain once-counted.

## Prime-power de-weighting failure search

Read Appendix A closely. Its generic statement assumes only `|E(u,v;d)|<=1`, retains an outer weighted modulus sum `sum_d lambda_d`, but bounds the proper-prime-power remainder merely by counting proper prime powers:

`O((R^(1/2)Q+RQ^(1/2)) log^O(1)N)`.

This does not follow for an arbitrary bounded kernel: absolute bounding still sees `sum_d |lambda_d|`. Therefore Appendix A is over-general and its printed proof omits a modulus-weight ledger.

For the actual discrepancy kernel from Proposition 4.5,

`1_{uv=N mod m} - 1_{(uv,m)=1}/phi(m)`, `m=d` or `ell d`,

a repair is available in principle:
- for `uv-N != 0`, the first term forces `m | uv-N`, hence divisor-count multiplicity `N^o(1)`;
- the expected part uses reciprocal-phi sums with bounded/divisor-bounded sieve weights, hence polylogarithmic/N^o(1);
- `R,Q>=N^c` makes the proper-prime-power count power-negligible after such a factor;
- `uv=N` should be removed explicitly from the prime-complement sequence rather than passed through the generic divisor argument.

I did not silently promote this repair to a sourced theorem. It is recorded as a required repair and is the reason for the overall verdict `REPAIR` rather than `PASS`.

## Final comparison

After repairing Appendix A and the isolated `1` endpoint:

- Bado `B_a` and Li `D_{1,2}` are both raw, unweighted counts indexed once by `p`;
- both use the same exact `C(N)`;
- no factor `2` is missing from semiprime ordering or Hardy–Littlewood convention;
- no residual `log r log q` factor survives;
- endpoint truncations contribute only `o(1)`/`O(delta)` to the coefficient.

Thus comparing `K(a)` directly with `1.9728` is normalization-legitimate. This does not certify that Bado's analytic derivation of `K(a)` or numerical inequality is correct.

## Status

- Normalization/euler/multiplicity algebra: `proved_lemma` in G802.
- Runbo Li `1.9728`: `literature`.
- Bado full `(1+1.768)`: `candidate_breakthrough`.
- Appendix A prime-power removal: `REPAIR REQUIRED`.
- Goldbach: `open`.
