# G303 TRACE

Date: 2026-08-30

## Session / scope

- Durable child: `goldbach-g303-260830`
- Fresh logical session: `s_beec0b7b2a22652bb5162dfb`
- Session run: `r_fea24424c9435315625a4de3`
- Goal mode used.
- Bound with `python -m lws child-bind-session goldbach-g303-260830 --session-id s_beec0b7b2a22652bb5162dfb`.
- No Lean/lake command run. No push.
- All intentional writes are confined to `outputs/G303`.
- No G301/G302 or other independent-duplicate sibling RESULT/TRACE was read.

## Sources read

1. `00_RESEARCH_PROTOCOL.md`.
2. `tasks/G303.md`.
3. Current parent synthesis Routes116--126.
4. Route125 primary child `outputs/G273/RESULT.md` and selected derivation lines from `outputs/G273/TRACE.md`, because Route125 is the exact parent object under attack.
5. Bettin--Chandee local primary source `literature/bettin_chandee_1502.00769_source`, decompressed in memory. Independently checked Theorem 1 / label `thm:boundTri`, theorem formula, arbitrary coefficient hypotheses, `(m,n)=1`, `vartheta!=0`, Remark 1, and the reciprocity step in the proof.
6. Wright local primary source `literature/wright_2604.25177_source`, decompressed in memory. Independently checked title/author, Section 2 theorem order, Theorem 2.1 / label `BCimprovement`, fixed-factor object, conditions `M<<N^2`, polynomial `R`, conductor and all five terms.
7. Current web metadata for Dong--Robles--Zeindler arXiv:2601.00292. The current author comment says an omitted `L^2` factor changes `L^5` to `L^7` and removes the claimed improved bound. This paper is not used positively.

## Exploration log

### 1. Exact reduced geometry

Starting from the Route125 lifted equation `ab+mf=N`, split `g=(a,m)`, `a=ga0`, `m=gm0`, `N=gN0`. Necessarily `g|N`, `(a0,m0)=1`, and

`a0*b + m0*f = N0`.

For one solution `(b*,f*)`, all solutions are

`b=b*+m0*t`, `f=f*-a0*t`.

Thus the support in `b~B` gives `T~B/m0`, while `f~F` gives `T~F/a0`. In a central block `B~N/A`, `F~N/M`, these are both `gN/(AM)`. This immediately predicts identical dual frequency lengths `H~AM/(gN)`.

### 2. Swap Poisson direction

Poisson in `f` has residue `f=N0*inv(m0) mod a0` and phase `e(N0*h*inv(m0)/a0)`.

Poisson in `b` has residue `b=N0*inv(a0) mod m0` and phase `e(N0*h*inv(a0)/m0)`.

The exact modular reciprocity identity

`inv(m0)/a0 + inv(a0)/m0 = 1/(a0*m0) mod 1`

shows that after `h -> -h` these differ only by the smooth phase `e(N0*h/(a0*m0))`.

Bettin--Chandee Remark 1 permits this type of smooth perturbation. Moreover the final theorem is symmetric in the reciprocal side lengths. Therefore the swapped direction cannot change the BC exponent polygon.

### 3. BC exponent recomputation

With `A=N^alpha`, `M=N^beta`, `H=N^(alpha+beta-1)` at `g=1`, both orientations produce

`E1 = 7/10(alpha+beta) + 1/4 max(alpha,beta) + 3/20`,

`E2 = 7/8(alpha+beta) + 1/8 max(alpha,beta)`.

At `alpha=1/2`, `beta>=1/2`, `E1=1/2+19 beta/20`, hence `E1=1` at `beta=10/19` exactly. `E2` is still below 1 there. No extension.

### 4. Wright asymmetric R=1 check

For b-Poisson map Wright variables as inverse length `M_W=A`, denominator residual `N_W=M`, frequency length `A_W=H`, fixed factor `R=1`. After the Poisson prefactor and all L2 norms, Wright's five terms yield

`W1=alpha+7 beta/8`,
`W2=3 alpha/4+9 beta/8`,
`W3=(21 alpha+16 beta+1)/20`,
`W4=beta+(13 alpha+3)/20`,
`W5=alpha/2+11 beta/8`.

At `alpha=1/2`, the five beta thresholds are `4/7, 5/9, 17/32, 21/40, 6/11`; binding is `21/40`, worse than `10/19`.

For comparison the original f-Poisson Wright orientation has binding `11/21`, also worse than BC.

### 5. Fixed-factor attempt using kappa=mu*mu

Expand `kappa(m)=sum_{rs=m}mu(r)mu(s)`. Put `r=N^rho`, `s=N^(beta-rho)`. Freeze one `r` and map it to Wright's fixed denominator factor `R=r`.

The theorem conductor is not constant anymore: because the residual denominator shrinks from `M` to `S=M/R`,

`1 + theta*H/(A*S) ~ R`.

Wright is a fixed-R theorem, so the outer dyadic r-family must be restored. Under honest positive aggregation this contributes `N^rho`. After both effects, the five total exponent increments over `rho=0` are

`5rho/8, rho/2, rho/2, 7rho/20, rho/8`.

All are positive. Thus `rho=0` is best. Where Wright's additional hypothesis `M_W << N_W^2` fails, there is no theorem, not an improvement.

No Cauchy over the signed r-family was used to manufacture a gain.

### 6. Two-stage transform check

Because `b` and `f` are affine coordinates of the same integer `t`, there is only one Fourier dimension. Poisson in one and then the other is a coordinate change/Fourier inversion, not a second independent average. Neither b nor f carries automorphic Fourier coefficients, so ordinary Voronoi terminology does not create an additional arithmetic dual sequence.

### 7. Current-paper check

A current search found Dong--Robles--Zeindler, arXiv:2601.00292, whose abstract still advertises a stronger arbitrary-coefficient Kloosterman-fraction result. Current arXiv/ADS metadata contains an author correction: a missing `L^2` factor changes `L^5` to `L^7`, so the argument no longer gives the claimed improved bound. It was therefore excluded from the positive theorem ledger.

## Exact checker

Created `outputs/G303/exponent_reciprocity_check.py`.

It checks with exact rational arithmetic:

- modular inverse reciprocity on several coprime pairs;
- rank-one difference parametrization on finite solution sets;
- `E1(1/2,10/19)=1` and the square-root exponents `39/40`, `15/16`;
- Wright swapped binding `21/40`;
- Wright original binding `11/21`;
- positivity of all five fixed-factor `rho` slopes.

Checker output before result freeze:

`G303 exact exponent/reciprocity checks: PASS`

## Final conclusion prepared for RESULT

The tested Route125 large-M/short-f remedies do not extend the off-zero region. Swapping b/f Poisson is exactly rank-one invariant; final BC still binds at beta=10/19. Wright's current asymmetric theorem is weaker at R=1, and opening kappa to make a fixed denominator factor worsens every exponent after restoring the external family. A genuinely new theorem must add arithmetic cancellation or a new independent averaging dimension. Goldbach remains OPEN.

## Finalization

- Final exact checker rerun: PASS.
- RESULT.md frozen read-only before hashing.
- SHA-256: `ad37bc5d03b2b58e5e5d343e7105b700867c20384c6e5672c69dd03c53c29e3e`.
- RESULT.sha256 written after freeze; RESULT.md was not modified afterward.
- Final write-scope and durable-child completion checks follow via LWS.
