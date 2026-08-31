# G667 TRACE

Date: 2026-08-31
Durable child: `goldbach-g667-260831`
Logical session: `s_b18d9c3d1b46707a4a37d82d`

## Contract and blindness

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G667.md`.
- Bound durable child to this new Goal-mode logical session.
- Before the blind provisional freeze, did **not** read `outputs/G656`, Route320, Route328, or syntheses derived from them.
- Blind starting sources read: Routes291, 301, 314.
- Additional pre-forbidden normalization/background read: Routes253, 275, 125, 204, 306.
- No Lean/lake/lean command.
- No git push.
- Writes restricted to `outputs/G667`.

## Independent derivation before comparison

For fixed hard prime `n~P`, physical tuple coefficients are retained with all Möbius/kappa/root-number/target signs. With slope `rho=h/(rp)` and fibre amplitudes `A_n(rho)`, Route314 gives

`G_n = sum_rho |A_n(rho)|^2`.

Normalized nonprincipal-character orthogonality gives

`E_n^cent = G_n + B_n - |S_n|^2/(n-1)`,

where `B_n` is the complete signed `k!=0` incidence form and `S_n=sum_rho A_n(rho)`.

Thus the exact whole-proportional subtraction is

`D_n = E_n^cent-G_n = B_n-|S_n|^2/(n-1)`.

It has zero algebraic fixed-log cost but is indefinite. A single fibre gives `D_n=-|A|^2/(n-1)`. Two distinct rational slopes in one residue class with amplitudes `A,-A` give `E_n^cent=0`, `G_n=2|A|^2`, `D_n=-2|A|^2`.

For `Q_lambda=D+lambda G`, that same two-fibre vector gives `Q_lambda=2(lambda-1)|A|^2`; hence coefficient-independent PSD regularization needs `lambda>=1`, and `lambda=1` exactly restores the full centered character energy.

Route291 prescribed-window scales then give ideal off-zero energy `P L^{-2J-2+o(1)}` versus restored Gram scale `P L^{-J-1+o(1)}`, a relative energy-level loss `L^{J+1+o(1)}`. With Route301 `B_eq=6`, strict `o(N/L)` requires `J>7`, so `J_min=8`, with `J=7` boundary.

## Finite diagnostic

Used exact rational arithmetic on a toy residue-incidence matrix with `q=n-1=5`, three rational slopes, and the first two distinct slopes mapping to the same residue. For `v=(1,-1,0)`:

- `v E v = 0`
- `v G v = 2`
- `v D v = -2`
- `v (D+lambda G) v = 2(lambda-1)`

checked explicitly for `lambda=0,1/4,1/2,3/4,999/1000,1,5/4`. A single fibre gives exactly `D=-1/5` in this normalization. Diagnostic only; the proof is the exact orthogonality calculation.

## Blind provisional

`PROVISIONAL_BLIND.md` written before any forbidden comparison source was opened. Initial write SHA-256:

`980f227f6e1264d45c8db042b0f1dd4e8e37357266505a928aff1dab6d96f243`

The provisional was then frozen read-only and hashed in `PROVISIONAL_BLIND.sha256` before any comparison source was opened.

## Post-freeze comparison and correction

Only after the blind freeze, read:

- `outputs/G656/RESULT.md` — SHA-256 `063f38d0f47fe9827224055675f7f4ba24ccc1135036d751887d1d4490412b86`;
- Route320 candidate synthesis — SHA-256 `ac310628325c6dac1dc2b49a9b77c5f9fc4c6770f60f3569b63c5ec951e237ed`;
- Route328 maintained frontier — SHA-256 `5391dbd1cf5bf5180c34b6327fa654642dfe9c2f4aa3a0c1693f870630d14bd4`.

Comparison exposed one exact normalization defect in the blind provisional. The canonical principal-centered off-diagonal form is

`D_n = E_n^circ - (1-1/(n-1)) G_n`,

not `E_n^circ-G_n`. Equivalently,

`D_n = sum_{rho!=sigma} A(rho) conjugate(A(sigma)) (1_{rho=sigma mod n} - 1/(n-1))`.

Therefore a one-slope packet has **exactly `D_n=0`**, not `-|A|^2/(n-1)`. The frozen provisional was not modified; the correction is made explicitly in the final RESULT.

With the corrected `D_n`, the key no-go becomes stronger and matches the physical root-number packet directly. Finite Gauss-sum orthogonality gives

`(1/(n-1)) sum_{chi!=chi0} tau(conj chi) chi(z) = e_n(z)+1/(n-1)`,

whose modulus is unit size. Thus a one-slope coefficient packet has `D_n=0` but a nonzero principal-free hard-prime/root-number linear functional, ruling out every finite-log coefficient-uniform domination by `|D_n|`.

For positive regularization `K_lambda=D+lambda G`, pairwise-incongruent slopes give the PSD condition `lambda >= (m-1)/(n-1)` on an `m`-slope all-ones test. More decisively, on one slope `K_lambda=lambda|A|^2` while the root-number coefficient is unit size, so the dual/Cauchy constant is at least `lambda^{-1}`. Keeping `lambda G` at or below the ideal signed energy scale forces `lambda <= L^{-J-1+o(1)}`, hence a dual loss at least `L^{J+1-o(1)}`. If `lambda` is larger, the regularizer itself restores the missing density. Therefore the effective architecture cost is `E_prop>=J+1`.

Inserting into Route301 `J>3+E_prop/2` gives `J>7`; hence `J_min=8`, with `J=7` exactly at the `N/L` boundary.

## Independent corrected checker

Created and ran `outputs/G667/checker.py`. It independently checks:

- the exact corrected decomposition `E^circ=(1-1/M)G+D`;
- the principal-free Gauss/root-number identity for primes 5, 7, 11, 13 (worst numerical error about `3.23e-15`);
- one-slope `D=0` with nonzero root-number packet;
- the pairwise-incongruent PSD regularizer lower bound.

Checker output ended with `PASS`.

## Final comparison verdict

G667 independently reproduces the substance of G656/Route320 after the explicit normalization repair and therefore records a **blind hostile PASS** for the algebraic/no-go result. Route328 is consistent: positivity alone deletes prescribed-window `J=8`, while lower `J` still needs a genuinely signed linear theorem or exact pre-positive compensation. Goldbach remains OPEN.

## Finalization

- `RESULT.md` frozen read-only.
- `RESULT.md` SHA-256: `9b551b5f2285ccb0179d744bfce8dec0bd8f22652a417a938aa07317ea09d261`.
- `RESULT.sha256` written with that digest.
- `PROVISIONAL_BLIND.md` remains read-only with SHA-256 `980f227f6e1264d45c8db042b0f1dd4e8e37357266505a928aff1dab6d96f243`.
- Secret scan of `outputs/G667` found no findings.
- Scoped Git status shows only untracked `outputs/G667/`; scoped `git diff --check` returned clean.
- No write outside `outputs/G667` was performed by this child.
- Ready for durable completion with completion ref `sha256:9b551b5f2285ccb0179d744bfce8dec0bd8f22652a417a938aa07317ea09d261`.
