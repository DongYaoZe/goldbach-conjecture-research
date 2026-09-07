# G1010 TRACE

Date: 2026-09-01  
Durable child: `goldbach-g1010-260901`  
Logical session: `s_6b266727dc6e6028b7c33756`

## Scope

Task: compute the actual weighted `D_eff=W/omega` for the repaired I30 two-spectrum/orbital packet; seek `P^(1+2eta+epsilon)` effective support or return the sharp structural multiplicity obstruction and successor theorem.

Fixed adversarial even `N`; no target averaging. No Lean/lake. No push. Writes restricted to `outputs/G1010`.

## Dependency gate

1. Read `tasks/G1010.md` and `00_RESEARCH_PROTOCOL.md`.
2. Bound a new LWS Goal session `s_6b266727dc6e6028b7c33756` to `goldbach-g1010-260901`.
3. Read/hash-checked the relevant frozen I30 ancestry: G792, G837, G838, G886, G887, G888, G949, G951, G952, G953.
4. Read G950 as returned comparison evidence. At the gate it had no `RESULT.sha256`; it is not needed positively for the central new lemma.
5. Checked G1007/G1008/G1009: no `RESULT.md` returned at the G1010 gate, so none is assumed.
6. Read current Route423/Route425 synthesis to ensure G949's q-baseline calibration repair supersedes the older unconditional-Q^-1 wording.

## Key exact inputs

- G792: product pre-trace has two repaired spectral families on its spectral side and correlated `O x O` orbital kernels on its geometric side; exact common base `k` is one-count.
- G838: clean common-`k` transform yields a quadratic-discriminant kernel `chi_C(h^2-4AB)`.
- G886: after character/cusp repair, `Delta_{r,r',d;Lambda,Lambda'}=Delta_{d;Lambda,Lambda'}=4AB mod C`; `r,r'` do not move `Delta`; cusp numerators refine roots and must be recombined; no universal physical formula for every `(A,B,C)` is frozen because G792 leaves one-side test operators abstract.
- G953: correct weighted transverse parameter is `W/omega`; top fixed-C target for `C^-eta` is `D_eff >= P^(1+2eta)`; fixed-orbit `d` family has only `P^(1+o(1))` states.
- G949: q-coherence avoids a blind q-Cauchy tax but does not yet prove an absolute physical `Q^-1` relative to hostile `P^6` without a calibration theorem.

## New analysis

### A. Nuisance-label collapse

For a geometric state `g` with fixed discriminant `Delta_g`, allow arbitrary auxiliary labels `sigma` and nonnegative weights `w_{g,sigma}`. Define `tilde w_g=sum_sigma w_{g,sigma}`. Both total mass and every discriminant-fiber mass are unchanged by this collapse; hence `D_eff=W/omega` is exactly unchanged. This is the main new exact lemma.

Application: labels known not to move `Delta` cannot be credited as support. This includes `r,r'` on a fixed repaired orbit and coherently recombined cusp/source representation labels.

### B. Two-spectrum trace-side guardrail

The two automorphic spectra and the orbital discriminants are opposite decompositions of one pair trace. Existing ancestry supplies no labelwise joint measure on `(spectral pair, geometric orbit)`. Multiplying their cardinalities would double count two sides of the same trace. A future reciprocity theorem could create a new explicit transverse coordinate; the current trace identity does not.

### C. Actual state after collapse

On a fixed conductor, the only legitimate state for `D_eff` is the genuinely geometric state `(d,u)` where `u` is an orbital label that actually changes `(A,B)` and hence `Delta`. The exact weight is the sum of all squared repaired amplitudes over nuisance labels above that state.

The resulting formula is

`D_eff(C) = sum_{d,u} tilde_w[d,u] / max_delta sum_{d,u: Delta(d,u)=delta} tilde_w[d,u]`.

### D. Obstruction

For one fixed orbital `u`, there are only `P^(1+o(1))` physical `d`, so `D_eff <= P^(1+o(1))`. The target `P^(1+2eta+epsilon)` is strictly larger for fixed positive eta,epsilon. Moreover arbitrary nonnegative weights permit concentration, so no positive lower bound beyond `1` follows from cardinality alone.

Allowing all physical orbital labels might in principle enlarge the support, but the current frozen architecture does not derive their complete physical `(A,B,C)` map or weighted fiber multiplicity. Therefore no honest polynomial lower bound can be certified.

### E. Minimal successor

Equivalent fixed-C target:

`max_delta sum_{d,u:4A(d,u)B(d,u)=delta mod C} tilde_w[d,u] <= P^(-1-2eta-epsilon+o(1)) sum_{d,u} tilde_w[d,u]`.

Since d alone is at most `P`, any factorized interpretation needs at least `P^(2eta+epsilon)` additional weighted coherent entropy from genuine orbital labels. If those labels move C, fixed-C Bessel cannot pool them; use a G951-style common-integer-D block or a genuine cross-conductor weighted Gram/relative trace.

## Diagnostic

Created and ran `outputs/G1010/CHECKER.py` using exact rational arithmetic. It checks:

- nuisance-label collapse preserves `W`, `omega`, `D_eff` exactly;
- `D_eff` is at most the number of occupied discriminant fibers;
- `1+2eta+epsilon > 1` for fixed positive eta,epsilon, so d-only support is dimensionally insufficient.

Output:

```text
G1010 CHECKER PASS
fiber collapse W = 86/15 omega = 7/3 D_eff = 86/35
distinct discriminant fibers = 3 and D_eff <= fibers verified
top threshold exponent 1+2 eta+eps is strictly above d-only exponent 1
```

Finite diagnostics are not used as proof of any physical transversality claim.

## Result classification

New exact result: fiber-collapse invariance and trace-side no-double-count formulation.  
Negative result: current frozen packet does not certify `D_eff >= P^(1+2eta+epsilon)`.  
Sharp successor: weighted physical orbital maximum-fiber theorem, or a cross-conductor/two-spectrum replacement.  
Separate gate retained: G949 q-baseline calibration.

I30 remains OPEN. Goldbach remains OPEN.
