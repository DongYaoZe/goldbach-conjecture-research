# G602 TRACE — blind hostile duplicate of G598 cheaper U1 transition normalization

## T00 — protocol and blindness

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G602.md` first. Bound durable child `goldbach-g602-260831` to logical session `s_d9fd80b7ca0792102df96166`. No Lean/lake and no push.

Strict fence used before provisional: did **not** open `outputs/G598`, Route266, Route274, or syntheses derived from them. Pre-provisional project inputs were Route271/216 plus Route125/242 and earlier certified source-interface audits; every positive analytic input was reopened in primary form.

## T01 — primary sources

1. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372, local primary TeX `outputs/G588/sources/irving-src/kloost_paper2.tex`, SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.
   - Type-II coefficients bounded by 1.
   - Lemma 3.2 proof begins with Cauchy, then uses the short Kloosterman estimate.
   - Summation by parts removes the smooth reciprocity factor.
   - General numerator support is restored by the exact `a=uvc` gcd decomposition.

2. Fouvry--Shparlinski (2011), *On a ternary quadratic form over primes*, local text `outputs/G588/sources/fouvry_shparlinski_2011.txt`, SHA-256 `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.
   - Lemma 2.1 literally retains `tau(q) tau((a,q)) log(2q) q^(1/2)` in the short Kloosterman term.
   - Therefore the explicit completion logarithm is inside Irving's pre-root square and contributes `L^(1/2)` after Cauchy.

3. Vaughan primary lecture notes (`outputs/G531/sources/vaughan_class571_06.txt`) for the exact Vaughan identity and the Type-II coefficient structure.

4. R. de la Bretèche, F. Dress, G. Tenenbaum, *Remarques sur une somme liée à la fonction de Möbius*, arXiv:1902.09956 / Mathematika 66 (2020), task-owned primary source `outputs/G602/sources/bdt_Sxz.tex`, SHA-256 `f64c5c1fc21ec9281dc7cdd38ab41e5b3cd40fb2bc33e2a119b311c77f0d4e3a`.
   - With `M(n,z)=sum_{d|n,d<=z} mu(d)`, the paper states uniformly `sum_{n<=x} M(n,z)^2 << x` for all `x,z>=1`.

## T02 — independent two-dyad reconstruction

The old explicit implementation paid four global dyadic families in the lifted variables `a,b,m,f`. Independently tested whether only the two arithmetic scales `a~A` and `m~M` are needed.

Route271 already isolates the tiny additive-share sectors at `O(N/L^3)`. The blind provisional initially described the complementary-variable removal as direct endpoint extension. After legal unblinding, G598 supplied a cleaner equivalent implementation which was then checked independently:

- put `u=ab/N`, so `1-u=mf/N`;
- choose a fixed `C^12` two-term partition `rho_b(u)+rho_f(u)=1`, with `rho_b` supported where `ab>N/3` and `rho_f` supported where `mf>N/3`;
- on the first branch Poisson in `b`, on the second in `f`.

Thus the Poisson variable always belongs to a fixed-positive additive share; its natural length is `N/A` or `N/M`, and in both orientations `H~AM/(gN)`. No polylog-short Poisson interval is introduced. Only `a,m` need multiplicative dyads, at most `4L^2` restored cells:

`B_dyad=2`.

The exact lift `log b log f/log(mf)` is retained. On the maintained central share `mf >= N/L^C` for fixed `C`, extract one `L`; the normalized quotient has bounded Stieltjes variation. The fixed `C^12` Poisson coefficients satisfy the same weighted moment as the older implementation,

`H^(-1) sum_h |c_h|(1+|h|/H)^3 << 1`,

so `B_sep=B_freq=0`. Transition `Z` dyads sum geometrically via `Z^(-1/4)`.

## T03 — independent grouped Vaughan B second moment

With `U=P^(2/5)`, `V=P^(5/8)`, the only difficult asymmetric Vaughan packet is

`B(n)=sum_{d ell k=n, d<=U, ell<=V} mu(d) Lambda(ell)`.

Group before any internal factor localization. Define

`M(r,U)=sum_{d|r,d<=U} mu(d)`.

Then exactly

`B(n)=sum_{ell|n,ell<=V} Lambda(ell) M(n/ell,U)`.

Weighted Cauchy and `sum_{ell|n} Lambda(ell)=log n` give, for `n~P`,

`|B(n)|^2 <= L sum_{ell|n,ell<=V} Lambda(ell) M(n/ell,U)^2`.

Summing and using BDT:

`sum_{n~P}|B(n)|^2 << P L sum_{ell<=V} Lambda(ell)/ell`.

The final harmonic Lambda sum needs no PNT. Since

`sum_{d<=x} Lambda(d) floor(x/d) = sum_{n<=x} log n <= x log x`

and `floor(x/d)>=x/(2d)`, one gets

`sum_{d<=x} Lambda(d)/d <= 2 log x`.

Therefore

`||B||_2 << P^(1/2) L`.

The theorem-facing complete coefficient is `eta_n=w_n B(n)` with `|w_n|<=C`: all representation-dependent smooth weights are transferred before grouping; no arbitrary weight is inserted inside the truncated Möbius sum. Irving's weighted outer Cauchy therefore pays exactly `+1` logarithm, replacing the old `+5/2`.

## T04 — source and restoration ledger

Binding critical branch only:

- Fouvry--Shparlinski completion log after Irving root: `+1/2`.
- unrestricted squarefree residual first moment `sum tau(r) << R L`: `+1`.
- grouped Vaughan `||eta||_2`: `+1`.
- two arithmetic dyads: `+2`.
- Route125 lift: `+1`.
- giant-prime pair density after same root: `-1`.
- direct Abel/material frequency: `0`.
- Route125 gcd: `0`, because weights `g^(-9/5)` or `g^(-15/8)` are absolutely summable even with the fixed divisor coefficient.
- Irving numerator gcd on the critical second branch: `0`, because transformed sizes carry `u^(-5/4)v^(-3/2)` and the full double sum converges.
- giant primes dividing the fixed material numerator: separate fixed-power-small exceptional sector.

Hence unrestricted exponent:

`1/2 + 1 + 1 + 2 + 1 - 1 = 9/2`.

For a deterministic exactly-J-prime prescribed residual, `tau(r)=2^J` is constant and the one-count prime-window family contributes the full density `L^(-J)` before Cauchy. Thus

`1/2 + 1 + 2 + 1 - 1 - J = 7/2 - J`.

At `J=5`, exponent `-3/2`; at `J=4`, exponent `-1/2`. Exact rational checker `outputs/G602/ledger_check.py` returned PASS.

For one fixed `(A,M)` arithmetic cell, remove the global `+2`: `C0_cell=5/2`; prescribed exponent `3/2-J`, so `J_min_cell=3`.

## T05 — blind freeze

Before opening G598/Route266/Route274, wrote and froze `outputs/G602/PROVISIONAL.md`.

SHA-256:

`8a8660d7a424caaaa6ff9c71a0d532325fd7e7e1bdb5c9cecde2c24030b172b7`

The provisional independently obtained `C0=9/2`, prescribed exponent `7/2-J`, and `J_min=5`.

## T06 — legal unblind comparison

After the freeze, opened G598, Route266, Route274.

Comparison:

- G598 `C0=9/2`: exact agreement.
- G598 `||B||_2 << P^(1/2)L`: exact agreement, same BDT primary source and same source hash.
- G598 two arithmetic dyads: exact numerical agreement. Its fixed two-term additive-share partition is cleaner than the provisional endpoint-extension wording and is adopted in the final proof.
- prescribed exponent `7/2-J`, `J_min=5`: exact agreement.
- fixed-cell `C0=5/2`, `J_min=3`: follows immediately and agrees.
- scope: central transition component only; exact equality/general squarefree residual and whole U1 remain open.

Classification: **HOSTILE PASS WITH A LOCAL PROOF-WORDING REPAIR, no numerical repair.** The unblinded share partition strengthens the two-dyad justification; it does not change any exponent.

## T07 — scope guardrails

Fixed adversarial even `N` throughout. No target averaging. Physical Möbius sign and deterministic one-count selector are preserved until the inherited positive Cauchy/norm step. No sign is reused after that step. `h=0` remains the separately inherited Route135 layer. Prescribed prime windows are a deterministic structured component, not all squarefree residuals. Fixed-power-smaller branches are not used to claim equality closure. Goldbach remains OPEN.

## T08 — final validation

- `ledger_check.py`: PASS (`C0=9/2`, prescribed base `7/2`, `J=5` first global integer giving exponent below `-1`).
- Frozen blind provisional hash rechecked unchanged and read-only.
- `git diff --no-index --check` on task-owned editable RESULT/TRACE/checker files: PASS (line-ending warnings only; no whitespace error).
- task-scoped secret scan over `outputs/G602/**/*`: zero findings.
- scoped `git status --short -- outputs/G602`: only the new G602 output directory.
- all project writes performed by this child are under `outputs/G602`.

Durable completion verified: `goldbach-g602-260831` returned `completed`, generation 0, with completion reference `outputs/G602/RESULT.md#sha256=8e757682aa638e4f68a2e18d10ab09f8bc462ee175ae9ac637459b64bb43fc58`.
