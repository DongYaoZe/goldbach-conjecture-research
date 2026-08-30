# G171 TRACE — hostile zero-mode/global-major audit

Date: 2026-08-29  
Durable child: `goldbach-g171-260829`  
Logical session: `s_e6722c0f2e965b37ee4ee32f`  
Session run: `r_606e92f7703cb4caaa6ffe1a`  
Goal plan: `9e9090b663a34a0b8a7b81ef6ce3ed54`

## Protocol and isolation

- Used Local Shell MCP.
- Started a new durable logical session and bound it to `goldbach-g171-260829` with the requested LWS command.
- The first two detailed Goal-plan creation calls were rejected by the platform safety filter. A shorter equivalent plan was then accepted; Goal mode is active under the plan id above.
- All Goldbach-workspace writes by this child are restricted to `outputs/G171/`.
- No Lean/lake command was run.
- No push, reset, clean, rebase, or destructive repository operation was run.
- Finite scripts were used only for normalization corroboration, not as proof.

## Required sources read

Controlling files:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G171.md`

Parent routes read:

- Route006 exact triangular signed criterion
- Route064 full centered subpower kernel / alpha invariance
- Route080 mixed subpower / one-third bridge
- Route083 hyperbolic recombination-before-localization rule
- Route085 full centered minor-only reduction
- Route086 symmetric two-Möbius additive-product coordinate
- Route088 Poisson/Bettin--Chandee candidate
- Route089 BV/BC root bridge
- Route091 two-variable zero-mode Selberg kernel candidate

Prior audits/results read:

- G106 strengthened coefficient contour
- G116 full subpower infrastructure
- G151 complete centered major recombination
- G165 and G166 independent Route088 hostile audits
- G21 exact CRT/lcm diagnostic
- G28 Selberg/parity diagnostic

`outputs/G170/RESULT.md` was checked twice during this run and was still absent, so the constructive duplicate could not be used.

Primary local source read directly:

- Huang--Li v2 TeX, `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`, especially lines 193--368: Goldston--Yildirim Lemma 1, Huang--Li Lemma 2, the `1/zeta(1+s)` factorization, Perron truncation, zero-free shift, and singular-series residue.

## Frozen source hashes before G171 writes

- `00_RESEARCH_PROTOCOL.md`  
  `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G171.md`  
  `24E7C17CB3E2581B5387ED44D96548F2617FB12ED3FB3FC62AA797F11B911DF6`
- Route085  
  `741E96F37A5A77C9107F5BE92B237B24F8BF23E248013ADA9E54F3C25057C55F`
- Route088  
  `1AAD200D0EB6CD86139C06F3CA44B0BB3731E89CDB2B69DE58C492B7BD4EE9F6`
- Route091  
  `89226A7CB3F9A21A94D2DECF3F16EA31802A3D9AE9E4BE55121C7EF26EC16C0E`
- G106 RESULT  
  `A41B5230F9DFEB10E6A68FA40718DBA8665FF5A2B5C8C2CB2F54FFC9A14D877D`
- G116 RESULT  
  `A896D2242C81DB707D03A055236E315BEE6E5FF19DC2E75E597E4FCEDD95CB1C`
- G151 RESULT  
  `3DAD7C354E4C93763E7A47A166184FB0490B2243A0F9EF0C41EE5267F3F680E9`
- G165 RESULT  
  `0E2FBB98D9D68C30717F7733E2B21C1ABCBEF8C1740048052B090D91A420F89B`
- G166 RESULT  
  `E184E4E9EB8DAAC6855A0FE6B82B9F124233B9B72AC03616FB971CE163249354`
- Huang--Li primary TeX  
  `9B9A204484EA053EAC27ECA53FF515075FB6C48BF29F7550711CFB2983F8EE4F`

## Hostile derivation log

### 1. Gcd and both Poisson orientations

Set `g=(a,c)`, `a=ga0`, `c=gc0`. On Möbius support, squarefreeness makes `g,a0,c0` pairwise coprime and solutions require `g|N`. The reduced equation is

`a0 b + c0 d = N/g`.

The exact congruences are

- `d = (N/g) inv(c0) mod a0`, density `1/a0=g/a`;
- `b = (N/g) inv(a0) mod c0`, density `1/c0=g/c`.

Changing variables `y=cd` or `x=ab` gives in both cases the same product density

`g/(ac)=1/lcm(a,c)`.

G166's reflected determinant main was compared and has the same `g/a` density before `y=cd`.

No missing `phi`, `g`, sign, or Jacobian was found.

### 2. Exact Euler factors

Enumerated the squarefree local states by hand.

If `p` does not divide `N`, the double-divisible state is forbidden:

`F_p=1-p^(-1-s)-p^(-1-t)`.

If `p|N`, all four states occur and the double state is

`+p^(-1-s-t)`

because `[p,p]=p`.

After removing the two zeta factors, the origin factors are

- generic: `1-1/(p-1)^2`;
- target prime: `p/(p-1)`.

For even `N`, `p=2` contributes exactly `2`; odd target primes contribute the familiar relative factor `(p-1)/(p-2)`. The product is exactly the standard Goldbach singular series.

A finite exact-rational script corroborated the local values. The first attempt tried to print a Unicode non-divisibility symbol and failed under the local GBK stdout codec after printing the first value. It made no workspace write. The ASCII rerun succeeded and checked the listed factors plus sample gcd/Jacobian identities.

### 3. Uniformity defect in the casual Route091 wording

I tried to bound the target-prime Euler product on a fixed negative strip. This exposes the same issue G106 found in one variable: for a fixed negative displacement the finite `p|N` product need not be poly-`loglog N` uniformly.

The repair is to work on the actual zero-free contour. For the two-variable factor, with `x=p^(-1-s)`, `y=p^(-1-t)`,

- generic primes contribute `1-xy/((1-x)(1-y))`, hence `1+O(p^(-2+delta_s+delta_t))`;
- target primes contribute `1+(p-1)xy/((1-x)(1-y))`, hence `1+O(p^(-1+delta_s+delta_t))`.

The G106 product-constraint split then gives polynomial `ell=loglog(3N)` bounds for the product and every fixed mixed derivative whenever

`(delta_s+delta_t) ell=O(1)`.

At `X,Y>=alpha0=exp(ell^3)`, the zero-free shifts have `delta_j~ell^(-3/2)`, so this condition is automatic with room to spare.

### 4. Double Perron/truncation

The logarithmic cumulative kernel has an exact double Mellin representation with `1/s^2 t^2`. On the initial positive lines the Dirichlet series is absolutely convergent. The integrable squared denominators make truncation tails only polylogarithmic times `1/T_s+1/T_t`.

Shift `s` first. Because `1/zeta(1+s)=s+O(s^2)`, crossing zero produces a one-dimensional residue. Shift `t` next; its residue is exactly `H_N(0,0)=S(N)`. No mixed extra pole appears.

With `T_j=exp(c sqrt(log X_j))`, all other pieces are polylogarithmic times `exp(-c sqrt(log X_j))`. At the subpower endpoint this is `exp(-c ell^(3/2))`, which beats every `log^-A N`.

Thus the full cumulative kernel is uniform down to `alpha0`, not merely for `log X,log Y ~ log N`.

### 5. Archimedean factor

Used the exact product coordinate identity

`M0_full = int_0^N K_N(N-y,y) dy`.

On `[alpha0,N-alpha0]`, the kernel is `S(N)+log^-A`. The two omitted collars have length `alpha0` and the crude bound

`sum gcd(a,c)/(ac) << log^3 N`

gives `K<<log^5 N`, so their total is `alpha0 log^5 N=o_A(N/log^A N)`.

This proves `M0_full=S(N)N+O_A(N/log^A N)` and rules out an `N log^j N` or boundary-scale main.

I separately noted the fixed-epsilon warning: a fixed interior share alone has archimedean mass `(1-2epsilon)N`, so it is invalid to identify only those boxes with the full `N`.

### 6. Smooth partition and discrete atoms

Checked the partition before asymptotics. A genuine smooth partition of unity does not double-count overlaps; linearity makes the sum of local zero modes equal the full zero mode.

- `b=1` vanishes exactly by `log 1=0`.
- ordinary `d=1` likewise vanishes in the `log d` convolution.
- Route086's exceptional `d=1` atom is separately defined as `S(N) C_mu(N)` and is not part of the ordinary zero mode. Its circle-major is already arbitrary-log small by G151/Davenport.
- proper prime powers are part of exact `Lambda`; the squarefree-to-`Lambda` comparison is one global `O(sqrt(N)log^2N)` correction and must not be inserted twice.

### 7. Attempted falsification of local zero-mode deletion produced the opposite result

I then tested whether a complete root/high-high Route088 shell really carries a large portion of the global main. It does not.

For smooth `a~A,c~C` shells, Mellin transforms of the shell weights are entire; there are no cumulative `1/s^2,t^2` poles. The arithmetic series is `F_N` or finitely many derivatives of it, all analytic on the zero-free rectangle. Both contours shift left with no residue. For `A,C>=alpha0`, the shell coefficient is arbitrary-log small.

G165/G166 already supplied the compact-smooth tensor separation for the more difficult nonzero-frequency amplitude. At `h=0` the same separation is simpler and allows the shell estimate uniformly in fixed-share `y`. Multiplying by the archimedean length `N` still leaves `O_A(N/log^A N)` after asking for spare powers.

This is a stronger result than the parent Route091 formulation: the singular-series residue is a cumulative low-boundary phenomenon, not a high-high shell main.

### 8. Double-counting ledger

Compared Route085/G151 line by line with Route086/091:

- Route085 low `S1` carries `S(N)N`.
- Route085 complete physical high is `r_minor+small`.
- Route086 `d>1` recombines to `r_Lambda`.
- Route091's complete zero mode of that `d>1` object is again `S(N)N`.

Therefore these are two descriptions of one ordinary Goldbach major. Using Route091 is a replacement ledger, not an extra main. Adding both would double count exactly one `S(N)N`.

The centered `d=1` atom has no comparable Fourier major, so it is not a hidden second singular-series copy.

### 9. Strongest legal deletion

Combining the new shell-zero estimate with G165/G166:

- a complete smooth fixed-share Route088 box with `A,C>=alpha0` and a fixed BC exponent margin has small zero mode and small nonzero modes, hence is removable from the centered minor as a whole;
- arbitrary arithmetic subsectors of that box are not automatically removable;
- transition collars, additive endpoints, fixed/small `d`, uncovered high-high off-diagonals, and the centered `d=1` atom remain.

This is the final hostile classification.

## No circular appeal

The proof of the zero-mode constant did not invoke “the ordinary Goldbach major is known” as a substitute for the local calculation. The singular series was derived from the exact two-variable Euler factors, and the `N` archimedean factor from the exact product-coordinate integral plus explicit endpoint bounds. Route085/G151 was used only afterward to audit the bookkeeping/double-counting interpretation.

## Pending finalization

After writing RESULT/TRACE:

1. verify the output directory contains only the two required files;
2. run UTF-8/NUL and whitespace checks plus `git diff --check -- outputs/G171`;
3. hash the frozen `RESULT.md`;
4. append that hash and completion metadata to TRACE only;
5. mark the LWS child complete with the hash;
6. finish the Goal and durable logical session.

## Frozen RESULT hash

- Frozen `RESULT.md` SHA-256: `2C953714856A02F3FF146205D523694B1DA01592B903D945F2E63A3FF183EBB4`.
- `RESULT.md` will not be modified after this hash.

## Durable completion

- `child-complete` accepted by LWS.
- Durable task status: `completed`; legacy state: `COMPLETED`.
- Completion ref: `sha256:2C953714856A02F3FF146205D523694B1DA01592B903D945F2E63A3FF183EBB4`.
- Generation: `1`; protocol revision: `4`.
