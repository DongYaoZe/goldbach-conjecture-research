# G662 TRACE — direct M1 signed determinant-fibre covariance attack

## Scope

Task `tasks/G662.md`; durable child `goldbach-g662-260831`; logical session `s_36bc3f66a9812863fd5ad60c`. Fixed adversarial even `N`; only `outputs/G662`; no Lean/lake; no push.

## Inputs read

- `00_RESEARCH_PROTOCOL.md`.
- hostile-certified Routes289 and 304.
- G615/G622/G623 for large-separation, cross-unit and no-shared-prime cleanup.
- G631/G640/G641 for determinant fibre/common-u selector.
- G531 to confirm low induced conductor is no longer the live M1 obstruction.
- G563/G585 for scalar-profile centering and Möbius-BDH comparison.
- Bettin--Chandee primary TeX directly for determinant-corollary slot audit.

No blind fence applies.

## Exact algebra developed

On the live packet:
`D=q2*b1-q1*b2=N0*Delta`, own/cross unit, no shared physical prime.

If a prime divides `D` and `b1`, determinant plus own unit forces it into `b2`, contradiction. Hence `(D,b1*b2)=1`.

Primitive affine state gives `(N0,q1*q2)=1` and `g=(q1,Delta)=(q2,Delta)`. Therefore `(D,rad(q1*q2))=rad(g)`, equal to `g` on squarefree physical Möbius support.

For `F_i(k)=B_i+q_i*k`, exact local root count at a prime `ell`:
- zero roots for a form whose slope is 0 mod ell, by own unit;
- one root otherwise;
- when both slopes are units, roots coincide iff `ell|D`.

Normalized local factor:
- 1 for `ell|q1*q2`;
- `ell/(ell-1)` for determinant primes away from slopes;
- `1-1/(ell-1)^2` otherwise.

For common-u, `u=gk`; if `(ell,g)=1`, scaling is a residue bijection; if `ell|g`, physical selector forces `u=0` and unit residues remain nonzero. Thus local anatomy is invariant under the selector.

The truncated admissible local product is order-one/subpower; this is a support diagnostic only, not an asserted weighted covariance asymptotic.

## Attack ledger

- Determinant dispersion: Bettin--Chandee Corollary 1 has two arbitrary coefficient slots and two smooth slots; exact M1 has four arithmetic structures plus common-u selector. No literal attachment.
- Two-variable Selberg: exact local factors show only density/log-scale support information; no fixed K power.
- Kuznetsov/projector: Route304 nonzero modes have near-full semiprime conductor; no audited theorem has all variable/weight slots.
- Additive incidence: all high-incidence components were already deleted; residual local exclusions are the explicit root ledger and are subpower collectively.
- Exterior Möbius: fixed `(a0,Delta)` gives a short two-Möbius correlation along a growing-step AP. Scalarization returns G563's fixed-depth Möbius-BDH gate, still only log-strength from audited sources.

## Broad finite diagnostics before final checker

- final-core affine examples: 157,492;
- determinant coprimality: 157,492;
- local root/factor checks: 1,259,936;
- common-u local checks: 1,259,936;
- radical determinant/modulus examples: 232,531.

All passed. Finite checks are diagnostic only.

## Provenance hashes

- Route289 `683f001cf79be543ff2f04912c63247ab7587741451c252f67404718f71ea7e0`.
- Route304 `259ae83e07899314348ece0758307275c51669242186b0e4c7f0b03a61bf80c8`.
- G623 RESULT `69baab4badfb397505fef847c1f6ca8ac50b700b7bab03f5f78a9904e75c130e`.
- G641 RESULT `7acf10d1549dcf4644e5a775cd2c72dd40841138831fca9128907ecbeb352506`.
- G563 RESULT `584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36`.
- Bettin--Chandee primary TeX `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.

## Parent-facing conclusion

The new exact prime separation and local factor remove ambiguity about the final fibre's local arithmetic but do not produce cancellation. The correct next theorem is global and signed: determinant-relative centered E2 covariance with common-u selector and exterior `mu(q1)mu(q2)`, gaining any fixed `K^-delta` over `ARK^2`. A pointwise fibre theorem is unnecessarily strong.

Goldbach remains OPEN.

## Freeze checkpoint

RESULT.md frozen after final validation. SHA-256: 87c6640101bd66a72f2cf08bedb1e993a8ba0e3e1b5d351f9c05d6d050dfffc9. Sidecar: RESULT.sha256. RESULT will not be modified after this point.

