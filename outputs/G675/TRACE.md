# G675 TRACE — prescribed-window J=7 literal-diagonal compensation

Date: 2026-08-31  
Durable child: `goldbach-g675-260831`  
Logical session: `s_9a3fc3dc171429215e864a41`

## Protocol / scope

Task: `tasks/G675.md`, SHA-256 `00e38f6325974df0e77dd29c618b66bc0b4328e58cd9a6b89c5178e5faf9eba8`.

Protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

The logical session was newly created for G675 and bound successfully with

`python -m lws child-bind-session goldbach-g675-260831 --session-id s_9a3fc3dc171429215e864a41`.

The Local Shell `plan_manage` endpoint exposed a schema/backend mismatch during this run (the backend demanded a session-id field not exposed by the current callable schema), so an explicit Goal plan could not be persisted through that endpoint. The durable logical session and child binding remained active and were used for the work. This infrastructure issue did not alter the mathematical workspace.

No target averaging. No Lean/lake. No push. All writes are confined to `outputs/G675`.

## Project sources read

Core hostile-certified sources:

- `synthesis/PARENT_ROUTE_301_hostile_certified_U1_equality_Beq6_ledger.md`, SHA-256 `a4ab7bbfc7d9932fccb6975177ac4d176247ec023b1a7c6227792cc0123ebf38`.
  - `B_eq=6` conservative energy restoration budget.
  - literal-compensation threshold rule `J>6+E_diag`.
- `synthesis/PARENT_ROUTE_315_hostile_certified_U1_prescribed_J8_positivity_deletion.md`, SHA-256 `73d4847ae3a323cfbe8817df592141ecb0aaa50471918bb4343cd3adf4ba9141`.
  - no-compensation positive bound `N L^{(5-J)/2+o(1)}`; J=7 boundary, J=8 strict.
- `synthesis/PARENT_ROUTE_291_hostile_certified_U1_equality_density_ratio_hierarchy.md`, SHA-256 `d6eba859159655b9aef5df38c9c175a18a751f3367aa1fc9422dc906f17a18e2`.
  - prescribed-window one-count `R L^{-J}`;
  - nonzero raw `P L^{-2J-2}`;
  - zero face `P L^{-J-|D|-1}`;
  - literal vs nonliteral proportional distinction.
- `synthesis/PARENT_ROUTE_314_hostile_certified_U1_proportional_Gram_PSD_nogo.md`, SHA-256 `cb41895dd3be4549c0ee1acc1ebdf2ff5c67e368bb0fa39675f8b4d8b4478729`.
  - full proportional Gram `sum_rho |A_n(rho)|^2`;
  - positive full-proportional projector no-go.
- `synthesis/PARENT_ROUTE_253_hostile_certified_U1_equality_centered_incidence_interface.md`, SHA-256 `43e2a30fb44228aff8979aff6e4cc87e8f4a06928d5aa394546b524bb478c089`.
  - exact equality incidence and proportional parameterization.

Supporting ancestry inspected directly:

- `outputs/G575/RESULT.md`, SHA-256 `9b6fdc073149784138ba6c4bd7b173e239b06dba3daa07d27285d1ddbc524b43`: exact joint coefficient character identity and principal-free kernel.
- `outputs/G645/RESULT.md`, SHA-256 `4801a3a8012214ab959b5f4b016ceaac49e4a4db9dd71fe2dd814e4017047395`: exact proportional Gram and full-projector no-go.
- `outputs/G650/RESULT.md`, SHA-256 `0eaa71e271cb0baa856c67413408f8bb2cb3202f77c0777036f4c6db41095f27`: strict-blind duplicate of the Gram/no-go.
- `outputs/G651/RESULT.md`, SHA-256 `9aa973414919d341a48699f92ff1ac49f3bd0125a8a9a2d32fc828a1ff42a13e`: hostile end-to-end J=8 positive ledger.
- `outputs/G656/RESULT.md`, SHA-256 `063f38d0f47fe9827224055675f7f4ba24ccc1135036d751887d1d4490412b86`: exact full-proportional indefinite dispersion and exact Gauss/root one-slope obstruction.
- `outputs/G658/RESULT.md`, SHA-256 `7d04d9e1b0cb1ccc6042cdb63691427e1b94f5f3939d9e4df8212000ae683744`: independent complete prescribed-window J=8 positivity proof and exact face counts.
- `outputs/G605/RESULT.md`: inspected specifically to determine whether an exact literal/zero-shift compensation had already been constructed. It had not; the audit treats it as a missing prerequisite/conditional grant.
- `outputs/G550/RESULT.md`, `outputs/G562/RESULT.md`: inspected to trace the Gauss/root-number factor back to the original pre-Cauchy hard-prime character reconstruction.
- `outputs/G657/RESULT.md`, SHA-256 `7b5ad5210b4d9c8cc8e47c76fdf445d574d9cd75e7e39a1ac26e2c2071ed2892`: sign/root-number audit used as a guardrail against inventing an automatic opposite physical sign.

## Primary source read directly

Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve*, 13 January 2025.

- PDF: `outputs/G597/sources/vaughan_selberg_sieve.pdf`
  - SHA-256 `8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.
- extracted text: `outputs/G597/sources/vaughan_selberg_sieve.txt`
  - SHA-256 `b418ecb3c0908e2cd0f69e096177b7dab2af75403fcf0a03fe9cd72bdfae87cd`.

The source was inspected at the Selberg-sieve and primes-in-AP/twin-prime/prime-k-tuples sections. It supplies the external upper-sieve density scales already hostile-certified upstream. No new external theorem is needed for G675's literal-diagonal algebra or PSD lower bound.

## Derivation trace

### 1. Keep literal physical tuples

Let `x` denote a literal tuple `(h,r,p; deterministic representation labels)` and retain every physical coefficient in `alpha_n(x)`. Define exact rational slope `rho(x)=h/(rp)`.

The exact character polynomial is

`T_n(chi)=sum_x alpha_n(x) chi(rho(x))`.

### 2. Principal-free energy

For `M=n-1`, exact character orthogonality gives

`E_n^circ = sum_{x,y} alpha_x conj(alpha_y) (1_{rho_x == rho_y mod n} - 1/M)`.

A literal pair `x=y` has coefficient `c_n=1-1/M`.

Define literal mass `L_n=sum_x |alpha_x|^2`.

### 3. Exact literal subtraction

Construct

`F_n^lit = E_n^circ - c_n L_n`.

This exactly removes only `x=y`. It retains:

- `x!=y` with equal rational slope: nonliteral proportional zero shift;
- `x!=y` with different rational slopes but congruent modulo n: nonzero shift;
- exact off-diagonal uniform principal-background term.

No one-count or ratio face is changed. Algebraic cost is zero.

### 4. Signed remainder size

Using Route291:

- largest nonliteral proportional face: `P L^{-J-2+o(1)}`;
- bounded nonzero shifts: `P L^{-2J-2+o(1)}`.

One-copy absolute tuple mass is `P L^{-J-1+o(1)}` because `HRG=P`; dividing its square by `n-1~P` gives the same smaller `P L^{-2J-2+o(1)}` scale for the uniform off-diagonal background.

Therefore

`|F_n^lit| << P L^{-J-2+o(1)}`.

At J=7 this is the ideal formal post-diagonal scale.

### 5. One-tuple root-number obstruction

Exact finite Gauss/character orthogonality gives

`1/(n-1) sum_{chi!=chi0} tau(conj chi) chi(z) = e_n(z)+1/(n-1)`.

Hence the principal-free root coefficient has modulus at least `1-1/(n-1)`.

For a one-literal-tuple coefficient packet:

- `F_n^lit=0` exactly;
- original physical root linear functional is nonzero.

Therefore no finite-log coefficient-uniform inequality can use `|F_n^lit|` as the Cauchy energy.

### 6. Linear compensator test

Any linear compensator whose residual linear functional is coefficient-uniformly controlled by `F_n^lit` must agree with the entire root linear functional on every coordinate basis vector, because `F_n^lit=0` there. By linearity it cancels the full packet, not merely a diagonal obstruction.

No maintained ancestry term was found with the required exact opposite literal contribution. G605 explicitly leaves that compensation unproved.

### 7. Positive regularization lower bound

Let `L_n^circ=c_n L_n` and consider

`Q_lambda=F_n^lit+lambda L_n^circ`.

On two distinct physical tuples in one legal same-slope fibre, the kernel is

`c_n [[lambda,1],[1,lambda]]`.

Its eigenvalues are `c_n(lambda+1)` and `c_n(lambda-1)`. Positivity requires `lambda>=1`.

Thus a generic coefficient-uniform operation retaining all legal ratio faces must restore the entire literal diagonal.

### 8. E_diag ledger

Three costs:

- exact signed algebra: `E_diag_alg=0`;
- direct positive domination by the signed remainder: no finite cost / impossible coefficient-uniformly;
- cheapest positive/Cauchy regularization: full literal diagonal restored.

The post-literal face is `P L^{-J-2}` while literal is `P L^{-J-1}`. Therefore the actionable positive cost is exactly

`E_diag_plus=1`.

It is a lower bound from the `2x2` same-slope fibre and an upper bound because keeping the literal diagonal positively attains it.

### 9. J=7 decision

With Route301 `B_eq=6`, post-literal physical exponent is

`(4+E_diag-J)/2`.

- formal E=0, J=7: `-3/2`, strict;
- actionable E=1, J=7: `-1`, boundary only;
- actionable E=1, J=8: `-3/2`, strict.

Hence generic prescribed-window J=7 is not made actionable in the current positive character architecture. J=8 remains the first strict integer.

## Diagnostic

Created `outputs/G675/checker.py`, SHA-256 `447fda2ae41eea0549d2aaa205fd1d7e1821b848cf266ed4dbb1ccae0e4fddeb`.

Run output:

```text
literal subtraction algebraic cost E_diag_alg = 0
positive/Cauchy regularization minimum E_diag_plus = 1 on a populated nonliteral slope fibre
J=7: formal E=0 exponent -1.5 ; actionable E=1 exponent -1.0
J=8 with E=1 exponent -1.5
CHECK=PASS
```

Finite diagnostic only.

## Final research classification

- exact literal-diagonal quadratic subtraction: **proved**;
- signed remainder scale `P L^{-J-2+o(1)}`: **proved from hostile-certified inputs**;
- zero algebraic log cost: **proved**;
- direct Cauchy actionability: **refuted coefficient-uniformly**;
- positive regularization full-diagonal lower bound: **proved on generic all-face architecture**;
- actionable positive energy cost: **E_diag=1**;
- generic J=7 little-oh: **NO; boundary**;
- J=8: **strict, already consistent with Route315**;
- signed linear theorem / new opposite physical term: **open**;
- U1 equality: **open**;
- Goldbach: **open**.
