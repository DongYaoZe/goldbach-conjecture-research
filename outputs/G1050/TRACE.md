# G1050 TRACE

## Assignment

Task: `tasks/G1050.md`, SHA-256 `327703a40f0e001abe620e2dd5f1129144a28d7ccbec25ed5d33911efadede27`.
Protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
Scope: write only under `outputs/G1050`; fixed adversarial even `N`; no target averaging; no Lean/lake; no push.

## Frozen dependency gate

Positive inputs rehashed and sidecar/read-only checked:

- G994 `783e936ae429ceeb8bb10c8819b1532579c010d58e9c1391612f436864212a46`;
- G995 `9f34fe4618a5d7c56cd799dcb37a4f9f7e8357145f12a0a705e5f3eaffa0452b`;
- G933 `4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4`;
- G867 `352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0`;
- G936 `c7aca191228a46b89a22679532afc7750b96410a6326fdfdaf7423fc4422d5c3`.

Maintained M2 frontier Route421 SHA-256: `64ee20057addd359bcb675ed451af612b954afecf43119d591d205b01260a32c`.

No external theorem was used positively in the new G1050 proof. G936 was used only as frozen literature context/no-match evidence.

## Research path

1. Reconstructed the G933/G994 partial Fourier matrix with row size `n~P/L`, column size `m~HP/L`, `P=d^beta`, `H=P^2/d`.
2. Rechecked G994's spectral implication and derived the generalized excess-moment condition
   `theta < 2r-(3r+1)beta`.
3. Specialized to `r=3`: allowed excess is `theta<6-10beta`, with worst full-strip allowance `1/6`.
4. Replayed G995's scalar mixed sixth-moment ledger and verified it yields only `P^2/L` at diagonal strength; its no-go concerns a different moment object.
5. Expanded the matrix cubic trace exactly as a six-cycle and then by row-equality pattern:
   `C6 = n m^3 + 3m E2 + C6_dist`.
6. Applied complete Parseval only as a stress test to `E2`; the resulting semidiagonal contribution has threshold ratio `d^(7 beta-4)L^3`, reproducing the fourth-moment wall.
7. Tested whether a hypothetical diagonal S4 plus the universal full-Fourier cap `lambda_max<=d` could imply the needed S6. It produces the same `7 beta-4` failure.
8. Derived the weakest direct cubic threshold `tr(R^3)<=d^3/L^6` and the more natural sufficient near-diagonal theorem `tr(R^3)<=nm^3 d^(1/6-eps)L^C`.
9. Finite toy matrices were used only diagnostically to verify identities and to see that the actual six-cycle ratio can be `O(1)` despite the crude S4 proxy. No finite computation is promoted to an asymptotic theorem.

## Chronology/sign audit

G1050 begins after G867's one-sided positive Cauchy step in `p_2`. The matrix theorem is coefficient-uniform on the surviving physical row/column supports. No Möbius/kappa/root-number/Buchstab sign erased before that step is reintroduced. The six-cycle copies are spectral copies produced by `TT*`, not extra physical one-count prime variables and are never credited as additional physical prime density.

## Final classification

- G994/G995 reconciliation: proved.
- General Schatten moment/excess criterion: proved.
- `d^(1/6-eps)` excess S6 sufficiency: proved.
- Exact six-cycle and row-coincidence decomposition: proved.
- Complete-Parseval semidiagonal no-go and S4+cap no-go: proved.
- Correct six-cycle theorem itself: open.
- M2: open.
- Binary Goldbach: open.
