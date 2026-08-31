# G626 TRACE — strict-blind duplicate of U1 equality residual-density / ratio hierarchy

Date: 2026-08-31  
Durable child: `goldbach-g626-260831`  
Logical session: `s_228a312506f1fd86d06924f7`  
Goal plan: `f6bc57cc7dc8425299cc0fb5d05f5376`

## 0. Protocol and isolation

Task: independently duplicate G617's U1 equality residual-density and proportional-ratio hierarchy under the explicit strict-blind condition.

Constraints followed:

- read `00_RESEARCH_PROTOCOL.md` and `tasks/G626.md` first;
- started a new durable logical session and Goal plan;
- resolved the durable child id as `goldbach-g626-260831` and bound it to the new session;
- before freezing the blind provisional, did **not** read `outputs/G617`, Route280, Route286, or syntheses derived from them;
- no target averaging: fixed adversarial even `N` throughout;
- no Lean/lake command;
- no git push;
- project writes confined to `outputs/G626/`;
- finite checks used only as diagnostics;
- Goldbach treated as OPEN throughout.

The first guessed durable id `goldbach-g626-260830` was not registered. A read-only LWS child-prompt probe found the actual id `goldbach-g626-260831`; binding then succeeded.

## 1. Blind source ledger

Before the blind provisional freeze, read only the required hostile-certified/repaired starting routes:

1. Route253 — `synthesis/PARENT_ROUTE_253_hostile_certified_U1_equality_centered_incidence_interface.md`
   SHA-256 `43e2a30fb44228aff8979aff6e4cc87e8f4a06928d5aa394546b524bb478c089`.
2. Route262 — `synthesis/PARENT_ROUTE_262_hostile_certified_U1_equality_nonzero_shift_two_prime_sieve.md`
   SHA-256 `2d568a8bd77426111b0bed8f6080c09d0d3f02fdf7bed5784b129677f67f723e`.
3. Route275 — `synthesis/PARENT_ROUTE_275_hostile_certified_U1_transition_cheaper_log_normalization.md`
   SHA-256 `61937d23f8ee1d476e26631e9219ce508c4d4244a2ae9bd0d2b0ee0f6caff0ce`.
4. Route276 — `synthesis/PARENT_ROUTE_276_repaired_U1_prime_residual_equality_borderline.md`
   SHA-256 `70686a3759e04bad942bb5b79d6fdf4cd44bde7d6d28fbf5e53316f622cd76b7`.

The relevant certified geometry extracted from those routes was:

\[
R=H^2,\qquad RG=Q_0,\qquad HRG=P,
\]

and the joint equality incidence

\[
h_2r_1p_1-h_1r_2p_2=kn,
\]

with `n~P` prime and bounded physical shift `k`.

For `k=0`, Route253 gives the exact proportional family

\[
p_1=p_2,
\quad
r_1=as,\ r_2=bs,
\quad
h_1=\sigma ad,\ h_2=\sigma bd,
\quad
(a,b)=1.
\]

For `k!=0`, Route262 gives

\[
g=(h_2r_1,h_1r_2)\mid k,
\]

and after division by `g` a pair of admissible coprime prime linear forms with a dimension-two Selberg upper-sieve factor.

Route276 was used only as a hostile-repaired consistency datum for the prime-residual `J=1` raw geometry; its failed physical deletion was not assumed.

## 2. Primary source audit during blind phase

The positive external theorem interface was checked directly rather than relying only on project summaries.

Primary source:

Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve*, 13 January 2025.

Local PDF:
`outputs/G584/sources/vaughan_selberg_sieve.pdf`

SHA-256:
`8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

Direct PDF-text inspection with PyMuPDF found:

- PDF p.101: general `Theorem 1 (Selberg)` for nonnegative sieve sequences `A_d=f(d)X+R_d`;
- PDF pp.128--151: the twin-prime/dimension-two calculation, where the Selberg denominator is of order `(log D)^2` and the final upper-bound scale is `x/(log x)^2`.

This supports exactly the two-log upper-sieve interface needed after the Route262 local root/admissibility reduction. G626 does not treat Vaughan's unit-slope Goldbach Example 5 as a standalone theorem for arbitrary slopes.

A helper source audit result `outputs/G591/RESULT.md` was also read during the blind phase solely to locate/confirm this source-interface repair; it was not one of the forbidden G617/Route280/Route286 materials.

## 3. Independent nonzero-shift derivation

Let `w_R(r)>=0` be the **actual one-count magnitude** for a deterministic residual family after duplicate representations have been removed, and define

\[
W_R=\sum_{r\asymp R}w_R(r).
\]

Physical Möbius / kappa / root-number signs are conceptually retained before positivity. Once a positive support norm is used, no later sign saving is claimed.

For fixed bounded `k!=0`, exact geometry has `g|k`. The Route262 linear-form parameter interval has length at most

\[
T_0\ll \frac{Gg}{R\max(|h_1|,|h_2|)}.
\]

After the dimension-two prime sieve this contributes

\[
\ll T_0 L^{-2+o(1)}.
\]

For an upper bound, residual divisibility/gcd restrictions can be dropped. Thus the two residual copies contribute at most `W_R^2`. The frequency sum obeys

\[
\sum_{h_1,h_2\asymp H}
\frac1{\max(|h_1|,|h_2|)}\ll H.
\]

Since `g` ranges over divisors of fixed bounded `k`,

\[
\begin{aligned}
\mathcal I_{n,k}^{\ne0}
&\ll_k
L^{-2+o(1)}\frac GR H W_R^2\\
&=P\left(\frac{W_R}{R}\right)^2L^{-2+o(1)},
\end{aligned}
\]

using `GHR=P`.

Therefore

\[
W_R\le R L^{-\delta+o(1)}
\quad\Longrightarrow\quad
\boxed{\mathcal I_{n,k}^{\ne0}\ll_k P L^{-2-2\delta+o(1)}}.
\]

This proof uses no target average and no residual sign cancellation after positivity.

### Scope audit

The statement is deliberately raw/local. If `k` is allowed to range over a whole polylogarithmic family, positivity would charge that cardinality unless a separate signed theorem is supplied. Likewise an enlarged material-frequency support must be charged through the inherited restoration ledger.

## 4. Prescribed-J prime-window density

Take a deterministic residual model

\[
r=\prod_{j=1}^Jq_j,
\qquad q_j\in I_j,
\]

where every `I_j` is a prescribed positive-power window of scale `X_j` and representations are one-count/bounded multiplicity.

The ordinary prime-window upper count gives

\[
\#\{q_j\in I_j:q_j\text{ prime}\}\ll X_j/L.
\]

Hence

\[
W_R\ll_J R L^{-J+o(1)}
\]

and the abstract transfer gives

\[
\boxed{\mathcal I_{n,k}^{J,\ne0}\ll_k P L^{-2J-2+o(1)}}.
\]

Hostile guardrail: this is not promoted to unrestricted `Omega(r)=J`. An unrestricted factor-count class does not come with fixed labeled windows and may recover logarithmic mass when factor scales are summed.

## 5. Independent zero-shift ratio-energy derivation

At `k=0`, write

\[
r_1=as,\qquad r_2=bs,
\qquad (a,b)=1.
\]

The proportional frequency relation forces

\[
h_1=\sigma ad,
\qquad
h_2=\sigma bd.
\]

Thus a nonliteral proportional face can only be physically present when

\[
\max(a,b)\ll H,
\]

up to fixed compact support constants.

For a general residual family define

\[
\mathcal C_R(a,b)
:=\sum_s w_R(as)w_R(bs)1_{as,bs\in\mathcal R_R}.
\]

The common giant prime contributes `G/L`; the common frequency parameter contributes at most `H/max(a,b)+1`. Therefore

\[
\mathcal I_{n,0}(a,b)
\ll
\frac G L
\left(\frac{H}{\max(a,b)}+1\right)
\mathcal C_R(a,b).
\]

This shows directly that one-count mass `W_R` alone does not control `k=0`: the relevant second datum is multiplicative ratio energy.

On squarefree support the common factor sign disappears:

\[
\mu(r_1)\mu(r_2)=\mu(a)\mu(b).
\]

For exact fixed-`J` prime residuals each copy has the same Möbius sign, so the product sign is `+1`. No hidden Möbius gain is available from the two copies.

## 6. Prescribed-window ratio hierarchy

Assume first labeled pairwise-disjoint windows, so a residual has a unique slot decomposition. For two residuals let

\[
D=\{j:q_{1,j}\ne q_{2,j}\}.
\]

Matched-window primes form the common gcd; after cancelling them,

\[
a=\prod_{j\in D}q_{1,j},
\qquad
b=\prod_{j\in D}q_{2,j}.
\]

Put

\[
X_D=\prod_{j\in D}X_j,
\qquad d=|D|.
\]

The reduced quotient size is `X_D`, so a nonempty face needs

\[
X_D\ll H.
\]

If `X_j=R^{\alpha_j+o(1)}` and `sum alpha_j=1`, this is the exponent condition

\[
\sum_{j\in D}\alpha_j\le1/2
\]

away from constant-factor endpoints.

For one fixed `D`, the residual-pair prime count is bounded by

\[
\frac{R X_D}{L^{J+d+o(1)}}.
\]

Reason: `J-d` matched windows contribute one prime variable each and `d` differing windows contribute two each. The proportional frequency parameter has length `H/X_D`, and the common giant prime has count `G/L`. Hence

\[
\boxed{
\mathcal I_{n,0,D}\ll P L^{-J-d-1+o(1)}.
}
\]

Important wording discipline: this is a coefficient-blind **support upper bound / scale**, not an unconditional asymptotic for the signed physical contribution.

Consequences:

- literal diagonal `D=empty`: support `P L^{-J-1+o(1)}`;
- one-window swap: `P L^{-J-2+o(1)}` if its window is below `H`;
- higher swaps survive iff their scale product is below `H`;
- the minimal surviving `|D|` dominates the logarithmic zero-shift floor.

For overlapping windows the slot-subset description can double-count. Safe procedure: enforce the deterministic one-count rule, compute `s=(r_1,r_2)`, then classify by the actual reduced coprime pair `(a,b)`.

## 7. Prime residual J=1

If `J=1`, `r~R=H^2` is prime. For two distinct residual primes, their gcd is `1`, so the reduced quotients are `a=r_1~R` and `b=r_2~R`. They cannot fit `h_i~H`.

Thus the only proportional zero-shift support is `r_1=r_2`, `a=b=1`: the literal diagonal.

This gives raw hierarchy

- diagonal `P L^{-2+o(1)}`;
- nonzero shifts `P L^{-4+o(1)}`.

For `J>=3`, some window exponent is at most `1/3`, hence that one-window ratio scale is strictly below `H=R^{1/2}`. For `J=2`, a strictly unbalanced window below `H` gives a one-swap face; exact balance is a constant-factor/localizer boundary case.

## 8. Centering audit

A full proportional projector/centering subtracts the entire `k=0` Gram, indexed by every admissible `(a,b)`. This includes literal diagonal and all swap/permutation ratio faces.

Literal-diagonal compensation subtracts only `(a,b)=(1,1)`.

If the smallest surviving mismatch has size `d_0`, the remaining raw zero-shift support begins at

\[
P L^{-1-J-d_0+o(1)}.
\]

A surviving one-window face is `P L^{-J-2}`, which is larger than the nonzero `P L^{-2J-2}` scale by `L^J`.

Thus “more prescribed prime factors only help” is false unless the entire proportional Gram is legally centered.

## 9. Blind finite checker

Created from scratch during the blind phase:

`outputs/G626/blind_ratio_check.py`

SHA-256 at creation:
`d906048c379dd04dd4c38279975a79480b42dced8e8ec308b336c45134137280`.

It checks:

- exact gcd/reduced-quotient parameterization;
- exact `h_1=a d`, `h_2=b d` relation on zero shift;
- existence of a one-window swap when that window is sufficiently small;
- impossibility of a swap in a much larger window;
- diagonal-only `J=1` prime-residual model;
- exact subset/gcd identity for three disjoint windows.

Run output:

```text
G626 blind ratio checker: PASS
general zero-shift solutions: 180
small-window one-swap solutions: 16
J=1 diagonal-only solutions: 33
subset-pair identities checked: 64
```

Finite diagnostics are not used as proof of the asymptotic statements.

## 10. Blind provisional freeze

Before opening any forbidden comparison source, wrote

`outputs/G626/BLIND_PROVISIONAL.md`

SHA-256:

`ec5d10ddb8e33c6360243f568380bbfbaf32797c4400ccf39f9cf0fe114d30b3`.

Also wrote

`outputs/G626/BLIND_PROVISIONAL.sha256`

and applied the Windows read-only attribute to the provisional file.

One first shell attempt to pipe `certutil` output through `findstr` failed because of command quoting. The content had already been hashed correctly by `certutil`; the hash-sidecar and read-only attribute were then written/applied with Python. No provisional content was changed during this repair.

This freeze occurred before reading G617/Route280/Route286.

## 11. Post-freeze comparison

After the blind freeze, read:

1. `outputs/G617/RESULT.md`
   SHA-256 `a061116e23e39b0c2f503a5c8eac560945c699330886778cfb87ba484731d2d8`.
2. `synthesis/PARENT_ROUTE_280_wave25_partial_direct_attack_map.md`
   SHA-256 `c9553e1a34870af5daa99cc1747d94a0f8d449e4483a37fb2e734819dfa3209b`.
3. `synthesis/PARENT_ROUTE_286_wave25_full_maintained_frontier.md`
   SHA-256 `7eb6ea1543173eba55b63534f50c895723dd402667707cf55f8997bf0d57ab2c`.

The blind derivation independently matched G617 on all requested substantive points:

- nonzero density transfer `delta -> 2+2delta`;
- prescribed-J nonzero exponent `2+2J`;
- zero shift requires ratio geometry;
- prime residual ratio-rigid;
- exact mismatch subset reduction;
- `D`-face scale `P L^{-1-J-|D|}`;
- generic one-window swap phenomenon;
- full proportional centering is stronger than literal diagonal;
- no unrestricted fixed-`Omega` density inference.

The main wording refinement retained in the final result is to call the ratio-face formula an **upper/support scale**, not an asymptotic.

G617 additionally records the complete physical equality restoration cost symbolically as `B_eq`. Adopting this notation only after comparison gives:

- with full proportional centering, symbolic ledger condition `2J>B_eq`;
- with smallest surviving face `d_0`, literal-only condition `J+d_0-1>B_eq`;
- generic `J>=3`, `d_0=1`, hence `J>B_eq`;
- no numerical minimum because `B_eq` is not frozen.

Route280/Route286 agree that this remains a structural/component hierarchy, not a U1 equality closure.

## 12. Final mathematical disposition

Blind duplicate: **PASS**.

Certified/derived locally:

- abstract weighted density transfer on nonzero shifts;
- prescribed-window J-prime specialization;
- ratio-energy formulation of zero shift;
- mismatch-subset support hierarchy;
- prime-residual J=1 ratio rigidity;
- precise distinction between full proportional centering and literal diagonal.

Not proved:

- a numerical fully-restored minimum J;
- unrestricted `Omega(r)=J` density exponent;
- arbitrary squarefree residual equality control;
- whole U1 equality nucleus;
- Goldbach.

Goldbach remains **OPEN**.

## 13. Freeze / completion record

- `RESULT.md` SHA-256: `6FCC9C12BB7EF734405E40097E0ABB3F3EDAEF0EFD7B4B7F7819C96F89BFC1A8`.
- `RESULT.sha256` written and `RESULT.md` made read-only before durable completion.
- `BLIND_PROVISIONAL.md` SHA-256: `EC5D10DDB8E33C6360243F568380BBFBAF32797C4400CCF39F9CF0FE114D30B3`; frozen before comparison.
- Final blind checker: PASS. Secret scan: clean. Scope validation: task-owned project files are confined to `outputs/G626/`.
- `child-complete goldbach-g626-260831` returned `durable_task_status=completed`, generation `0`, protocol revision `1`, legacy state `COMPLETED`.
- No Lean/lake. No push. Goldbach OPEN.
