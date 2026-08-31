# G598 TRACE — optimize explicit U1 log normalization and prescribed-J threshold

Date: 2026-08-31 local (+08:00)
Durable child: `goldbach-g598-260831`
Logical session: `s_00491016cdd27343c9111832`

## 0. Protocol / scope

Task packet: `tasks/G598.md`, SHA-256

`c0306833c873c1282c3978dddbade3c3ed72a46bd8a18a7d156d46ec0f0e94f6`.

Protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Required objective: start from G583 only as a candidate; seek a cheaper explicit Route125/216 implementation by reducing localization counts, using weighted material sums, sharpening the grouped `eta_n` L2 norm, and preventing duplicated source logs. Every binding exponent must be numerical. Only `outputs/G598` may be written. No Lean/lake. No push. RESULT must be frozen/read-only, hashed, scope-validated and used to durable-complete the child.

The durable child was bound by

`python -m lws child-bind-session goldbach-g598-260831 --session-id s_00491016cdd27343c9111832`.

## 1. Project inputs read

Main candidate/context files and frozen hashes:

- `outputs/G583/RESULT.md`: `6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b`;
- `outputs/G557/RESULT.md`: `609b082f485500efec97a84043afe0b09bbcb31d14c401f9174e3be84ba889c0`;
- `outputs/G527/RESULT.md`: `782b1549d5a37c38fe7fd8e9e8c186a3bc43cd4e6a8843bec8f2d9aa3159f0bd`;
- `outputs/G528/RESULT.md`: `a078c748d909975763d8f56591c95529bc509b263b61acb506e20e97b6d315af`;
- `outputs/G506/RESULT.md`: `c9aea4ef7f07d3e8c07307de78c21a8e83e3fe1454b932cfdd0061e05e8b7da8`;
- Route125 synthesis: `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`;
- Route216 synthesis: `ce567854620653a601a4de4d9ae4c29ce1d6c6e6d75131f5c4256b19bebb1794`.

Also read G484/G506 traces around grouping order and the exact Route125/G301 lift/Poisson derivation.

## 2. Primary-source ledger

### 2.1 Irving

Read local author TeX

`outputs/G506/sources/irving_kloost_paper2.tex`, SHA-256

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Relevant source segment: Lemma 3.2 (`typeiinomax`) and proof. Reconfirmed the Cauchy/reciprocity order and that the binding square-root completion is inherited from the Fouvry--Shparlinski short reciprocal sum. No attempt was made to assign a fixed log exponent to Irving's printed `(aQ)^epsilon`; the literal source factors are kept instead.

### 2.2 Fouvry--Shparlinski

Read local primary text

`outputs/G362/sources/fouvry_shparlinski_2011.txt`, SHA-256

`ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Lemma 2.1 contains the literal square-root branch

`tau(q) tau((a,q)) log(2q) q^(1/2)`.

After Irving's final square root this supplies one `L^(1/2)` and one residual `tau(r)` on the critical transition branch, exactly as audited in G557/G583.

### 2.3 New positive source: de la Bretèche--Dress--Tenenbaum

Searched for a source-level mean square of the exact truncated Möbius divisor sum. Located:

R. de la Bretèche, F. Dress, G. Tenenbaum, *Remarques sur une somme liée à la fonction de Möbius*, arXiv:1902.09956v6 (2019), published in Mathematika (2020).

Downloaded the original arXiv source into the child directory only:

`outputs/G598/sources/bdt_1902.09956.tar.gz`, SHA-256

`4d5beb55ca43bc3b2a283ccbffe08e11e4e9dee5470e3a53f4fc9a8059f74fa1`.

Extracted primary TeX:

`outputs/G598/sources/Sxz.tex`, SHA-256

`f64c5c1fc21ec9281dc7cdd38ab41e5b3cd40fb2bc33e2a119b311c77f0d4e3a`.

The source defines

`M(n,z)=sum_{d|n,d<=z} mu(d)` and `S(x,z)=sum_{n<=x} M(n,z)^2`.

At source line 79 / equation label `maj` it states explicitly

`S(x,z) << x  (x>=1,z>=1)`.

The stronger proposition immediately below gives a uniform asymptotic in a two-sided range, but G598 needs only the all-`x,z` bound `maj`.

This is the decisive new theorem input.

## 3. First optimization: long-share Poisson instead of four quotient dyads

G583 used one global dyadic family for each of `a,b,m,f`, hence `L^4` restoration.

The lifted constraint is exactly

`ab+mf=N`.

Set `u=ab/N`; then `mf/N=1-u`. Introduce one fixed `C^12` partition `rho_b(u)+rho_f(u)=1` with

- `rho_b` supported where `u>=1/3` and equal to 1 by `u>=2/3`;
- `rho_f=1-rho_b`, hence supported where `1-u>=1/3`.

On the `rho_b` branch use Poisson in `b`; on `rho_f` use Poisson in `f`. Thus the actual Poisson variable always belongs to an additive share of size at least `N/3`. Its physical length is `N/A` or `N/M` up to absolute constants, and both orientations give the same material scale

`H ~ AM/(gN)`.

This removes the source of the potentially small polylogarithmic Poisson support. All share-partition derivatives are fixed constants. The other quotient variable is retained through direct Abel and is never replaced by a constant.

Only the arithmetic variables `a,m` must be globally dyadically localized. With the exact G583 multiplicative partition, each has at most `2L` indices, so the complete count is at most `4L^2`.

Decision:

`B_dyad=2` rather than `4`.

The same weighted Poisson moment as G583 is retained; there is no `h`-cardinality restoration. Thus `B_freq=0`. Direct Abel has absolute Stieltjes mass, so `B_sep=0`.

Hostile limitation: G598 does **not** claim the two arithmetic scale families can also be summed for free. A further drop below `+2` globally would need a new multiscale theorem.

## 4. Second optimization: exact eta L2

On `n~P`, with `U=P^(2/5)`, `V=P^(5/8)`, the live asymmetric Vaughan coefficient is

`B(n)=sum_{d ell k=n, d<=U, ell<=V} mu(d)Lambda(ell)`.

Regroup the inner `d,k` product exactly:

`M(r,U)=sum_{d|r,d<=U}mu(d)`.

Then

`B(n)=sum_{ell|n,ell<=V} Lambda(ell) M(n/ell,U)`.

This equality was checked independently by direct finite enumeration for all `n<=5000` in `audit_check.py`. That is diagnostic only; the displayed divisor regrouping is the proof.

Since `Lambda>=0` and `sum_{ell|n}Lambda(ell)=log n`, weighted Cauchy gives

`|B(n)|^2 <= log(n) sum_{ell|n,ell<=V} Lambda(ell) M(n/ell,U)^2`.

Summing `n~P` and using the BDT uniform theorem:

`sum_{n~P}|B(n)|^2`
` << L sum_{ell<=V} Lambda(ell) S(2P/ell,U)`
` << P L sum_{ell<=V} Lambda(ell)/ell`.

The classical elementary Chebyshev bound `psi(x)<<x` and partial summation give

`sum_{ell<=V} Lambda(ell)/ell << log V << L`.

Therefore

`sum_{n~P}|B(n)|^2 << P L^2`

and

`||B||_2 << P^(1/2)L`.

This is the exact requested improvement over G583's `P^(1/2)L^(5/2)`.

### Complete eta / representation-blind implementation

A critical guardrail is that BDT controls the exact `M(n,z)`, not an arbitrary weighted Möbius divisor sum. G598 therefore chooses the grouping order explicitly:

1. apply the asymmetric Vaughan identity in the original grouped `n` variable;
2. group the whole `B` packet at fixed `n` before any internal `d,ell,k` localization;
3. move Route125 coupled share/lift/reciprocity weights to direct Abel;
4. keep the remaining theorem-facing multiplier as a bounded function of grouped `n`/external variables;
5. restore gcd layers outside the coefficient by the already-audited absolutely convergent sums.

G506 explicitly records that grouping commutes with numerator/gcd bookkeeping because the phase and coprimality see only `n,q`, not an internal representation.

Thus in this concrete implementation `eta_n=w_n B(n)` with `|w_n|<=C`, and

`||eta||_2 << P^(1/2)L`.

No claim is made for arbitrary representation-dependent bounded weights; that generalization would destroy the exact Möbius cancellation and is outside G598.

## 5. Source logs and no double counting

Critical branch only:

- literal Fouvry--Shparlinski completion log after Irving root: `+1/2`;
- unrestricted residual `sum tau(r)`: `+1`;
- new complete grouped `eta` L2: `+1`;
- restored arithmetic `a,m` scales: `+2`;
- Route125 lift: `+1`;
- giant-prime pair density after the same square root: `-1`;
- direct Abel, weighted material frequencies, outer gcd sums: `0`.

Thus unrestricted central restored exponent:

`1/2+1+1+2+1-1 = 9/2`.

For prescribed exactly-`J` prime residuals, `tau(r)=2^J` is fixed, so remove the unrestricted residual `+1` and insert residual prime density `-J`:

`1/2+1+2+1-1-J = 7/2-J`.

Threshold check:

- `J=4`: exponent `-1/2`, not enough for `o(N/L)`;
- `J=5`: exponent `-3/2`, enough.

For one fixed `(A,M)` cell delete the global `+2` restoration:

- unrestricted `C0_cell=5/2`;
- prescribed exponent `3/2-J`;
- `J=2` gives `-1/2`, not enough;
- `J=3` gives `-3/2`, enough.

An initial hand calculation mistakenly wrote the restored prescribed exponent as `5/2-J`. The exact rational checker rejected that arithmetic immediately. The ledger was corrected to `7/2-J` before RESULT was written. This failed intermediate check is preserved here rather than hidden.

## 6. Exact checker

Child artifact:

`outputs/G598/audit_check.py`.

It checks:

- unrestricted restored ledger `C0=9/2`;
- prescribed threshold transition `J=4 -> -1/2`, `J=5 -> -3/2`;
- fixed arithmetic-cell ledger `C0=5/2`;
- fixed-cell threshold `J=2 -> -1/2`, `J=3 -> -3/2`;
- exact equality between the original triple-convolution `B(n)` and the grouped `Lambda * M_U` formula for every `n<=5000`.

Final run: `G598 exact checks: PASS`.

Earlier finite experiments also measured the naked `B(n)` RMS and the truncated Möbius divisor sum; they suggested a much smaller norm than the divisor majorant but were not used as proof. The BDT primary theorem supplies the infinite uniform estimate.

## 7. Scope classification

Proved/literature-dependent central-transition improvements:

- long-additive-share Poisson partition reducing global Route125 dyadic cost `4 -> 2`: proved implementation lemma from the exact equation `ab+mf=N` and inherited Poisson symmetry;
- exact grouped identity for `B(n)`: proved algebraically;
- uniform `M(n,z)` mean square: literature input, BDT primary theorem;
- `||eta||_2 << P^(1/2)L` in the representation-blind grouped implementation: proved from BDT + weighted Cauchy + elementary Chebyshev;
- central restored `C0=9/2`: proved ledger from audited inputs;
- central direct prescribed threshold `J=5`: proved ledger;
- fixed `(A,M)` cell values `C0=5/2`, `J=3`: proved ledger.

Not proved / not claimed:

- removing the final two global arithmetic-scale log factors;
- applying the BDT estimate after arbitrary internal factorization-dependent weights;
- noncentral/equality additive shares;
- all other Route216/U1 survivor faces;
- whole-U1 or whole-Goldbach closure.

Goldbach remains OPEN.

## 8. Tool/process notes

- Local `file_grep` was unreliable on some Windows paths; PowerShell `Select-String` was used for source line inspection.
- New source material was downloaded only into `outputs/G598/sources`, respecting child write scope.
- No Lean/lake command was run.
- No push was performed.

## 9. Final freeze / validation / durable completion

Final mechanical validation:

- `audit_check.py`: PASS;
- final exact checker output saved as `audit_check.txt`;
- `secret_scan` on the complete child directory: no findings;
- write-scope audit: every file created or modified by this child is under `outputs/G598`; source downloads/extraction were also confined to `outputs/G598/sources`;
- `child-spawn-status goldbach-g598-260831 --json`: empty list, so no unresolved browser spawn remains;
- no Lean/lake command was run;
- no push was performed.

`RESULT.md` was frozen read-only. Final SHA-256:

`6f5f967c7e185266d62c4d80923eef21f36dfa8112f15e8a988645b925a8b143`.

`RESULT.sha256` was written with that digest. Other final reproducibility hashes before this TRACE append:

- `audit_check.py`: `4e137522cdbb4e16e7a4ee35f84baa783e7c54c2844bede3d6c6ab0b9c5efff0`;
- `audit_check.txt`: `55b08ba3d370526b1f5cdbcd41f53168a10952cf4f34a585c869c0e867c01375`;
- primary BDT `Sxz.tex`: `f64c5c1fc21ec9281dc7cdd38ab41e5b3cd40fb2bc33e2a119b311c77f0d4e3a`.

Durable completion command succeeded with:

- `durable_task_status=completed`;
- `legacy_task_state=COMPLETED`;
- `generation=0`;
- `protocol_revision=1`;
- `completion_ref=sha256:6f5f967c7e185266d62c4d80923eef21f36dfa8112f15e8a988645b925a8b143`.

G598 is complete. Goldbach remains OPEN.
