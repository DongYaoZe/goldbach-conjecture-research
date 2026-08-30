# G215 TRACE — hostile audit of giant-prime/cofactor recombination

Date: 2026-08-30
Durable task: `goldbach-g215-260830`
Logical session: `s_ca4799aea49dabfcbb54b8ad`

## 0. Scope and hard constraints

Task: independently attack the claim that, on the positive-density Route097 complement `a=pm` with `p=P^+(a)` giant and `m` a truncated squarefree cofactor, summing `mu(m) log b` can be replaced by `Lambda` after combining `m` with the dense factor `b`.

Only `outputs/G215/` was written. No Lean/lake command and no push was used.

Claim-status vocabulary follows `00_RESEARCH_PROTOCOL.md`.

## 1. Sources independently read

Project/protocol sources:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G215.md`, SHA-256 `8c5d191a3ba6c89d2dc425693b240e606775de6ef70be5fff108699524475b52`.
- `tasks/G214.md`, SHA-256 `f21b085087da7166d42b0cb791ba633ac0ef8470039dfc303bb69ba757818df4`.
- `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`, SHA-256 `0d94e1659f8dac15ff571454916a800c0b46fccc340c921f2c9d831caa29d864`.
- `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`, SHA-256 `128caf4a9645969dd7a3d75da0d3c511c21621f76d4bdf28b82a23435d2419e1`.
- `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`, SHA-256 `a5ee7904585a68e0ed23e218ef095a754c11f65c991b3f99cab04c56d359347d`.
- `synthesis/PARENT_ROUTE_098_balanced_semiprime_residual.md`, SHA-256 `5c4e3ef84c10df132aefbd7cae0467c055885d5e3500a0748383174062198b0d`.
- `outputs/G183/RESULT.md`, SHA-256 `0114ac8996edde23da74c91014ccfd6bb4e21cbdb8da1b393028bbb40373dd36`.
- `outputs/G196/RESULT.md`, SHA-256 `238c777b43b9c19784837495a8aff39838a6cdfbcd2c824a24793080e79a8f24`.
- `outputs/G197/RESULT.md`, SHA-256 `66751b5a18465cd92e6294d7a05f05ba31ab111425a7c022b6229299ae604c02`.

Primary sources independently inspected rather than importing theorem statements only from project summaries:

1. James Maynard, `outputs/G127/sources/maynard_III/Uniform.tex`, SHA-256 `e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`, especially Definition of the Siegel–Walfisz condition and Proposition `prpstn:Zhang`, lines 397–413. The proposition explicitly sums over both dyadic modulus-factor families `q_1~Q_1`, `q_2~Q_2` and assumes
   
   `Q_1 Q_2=x^(1/2+delta)`, `Q_1^7 Q_2^12<x^(4-10 epsilon)`, and
   `x^(2 delta+epsilon) Q_1 < N < x^(1-epsilon)/Q_1`.

2. Thomas Wright, `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, SHA-256 `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`, especially the definition of `B(M,N,A;R)` and Theorem `BCimprovement`, lines 114–126. The parameter `R` is fixed in the trilinear theorem; there is no theorem-level dyadic sum over a family of `R` values.

## 2. Starting geometry

The relevant Route086 coefficient before the second side is suppressed is

`sum_{ab=y} mu(a) log b = Lambda(y)`.

Inside the G197 non-Maynard family, write

`a=p m`,

where `p=P^+(a)` is the unique largest prime factor and `m` is squarefree with all prime factors `<p`. Since `a` is squarefree on the residual family,

`mu(a)=-mu(m)`.

On the symmetric first post-BC corridor, use

`A=X^t`, `B=X^(1-t)`, `17/33<t<9/17`.

For a cofactor exponent `m=X^(s+o(1))`, G197's giant-prime residual has

`0<s<2t-1`.

Then

`p=X^(t-s+o(1))`,
`z:=m b=X^(1-t+s+o(1))`,

and the additive product is `ab=pz`.

The naive proposal is to treat, schematically,

`sum_m mu(m) log(z/m)`

as `Lambda(z)`. The rest of this trace identifies every obstruction to doing that locally.

## 3. Exact fixed-p restricted convolution

Define `P^+(1)=1` and, for a prime `p`,

`F_p(z) := sum_{m b=z, P^+(m)<p} mu(m) log b`

`= sum_{m|z, P^+(m)<p} mu(m) log(z/m)`.

This is the correct completion if one holds the giant prime `p` fixed and preserves the condition that `p` remain the largest prime factor of the Möbius divisor `a=pm`.

Let

`S_p(z)={q prime: q|z, q<p}`

and `k=|S_p(z)|`. Since only squarefree `m` contribute, the allowed `m` are exactly products of subsets of `S_p(z)`. Therefore

`F_p(z)=log z * sum_{T subset S_p(z)} (-1)^|T|`
`        - sum_{q in S_p(z)} log q * sum_{T subset S_p(z), q in T} (-1)^|T|`.

Hence the exact closed form is

`F_p(z)=log z` if `k=0`,

`F_p(z)=log q` if `S_p(z)={q}`,

`F_p(z)=0` if `k>=2`.

**Status: proved_lemma.**

This is not the ordinary von Mangoldt function in general. For example:

- `p=5`, `z=77=7*11`: `F_p(z)=log 77`, while `Lambda(77)=0`.
- `p=7`, `z=22=2*11`: `F_p(z)=log 2`, while `Lambda(22)=0`.

The standard identity is recovered whenever the cutoff `P^+(m)<p` is inactive on all divisors of `z`, for example when

`p>P^+(z)`.

Then every divisor of `z` is permitted and `F_p(z)=mu*log(z)=Lambda(z)`.

It is not legitimate to infer `F_p=Lambda` merely from `p>P^+(m)` for the original cofactor: the dense factor `b` is part of `z=mb` and may contain primes larger than `p`.

## 4. Exact exponent threshold where the largest-prime condition becomes harmless

From the G197 geometry,

`log_X p = t-s`,
`log_X z = 1-t+s`.

Thus

`log_X(p/z)=2t-1-2s`.

Consequently:

- if `s<t-1/2`, then `p>z` by a fixed power, so certainly `p>P^+(z)` and the fully completed fixed-`p` convolution is exactly `Lambda(z)`;
- if `s=t-1/2`, `p` and `z` are comparable and no uniform cutoff removal is available;
- if `t-1/2<s<2t-1`, then `p<z` by a fixed power and the largest-prime cutoff is genuinely active on a possible positive-power part of `z`.

The G197 giant-prime cofactor interval `(0,2t-1)` is therefore split exactly in half at exponent level:

`(0,t-1/2)` — cutoff harmless after full divisor completion;

`(t-1/2,2t-1)` — cutoff itself blocks `mu*log=Lambda`.

**Status: proved_lemma.**

This already kills any uniform statement that the entire giant-prime residual collapses to `Lambda` merely by summing in `m`.

## 5. Dyadic localization gives only a short divisor interval, not a full convolution

Now keep the actual local constraints. With sharp supports, let the selected region require

- `m` in a prescribed residual cofactor band `I_m`;
- `A_0 <= p m < A_1` (the `a~A` shell);
- `B_0 <= z/m < B_1` (the `b~B` shell);
- `P^+(m)<p`.

For fixed `(p,z)`, the admissible divisors are therefore

`D_sel(p,z)={m|z: P^+(m)<p,`
`            m in I_m intersect [A_0/p,A_1/p) intersect (z/B_1,z/B_0]}`.

Define

`K_R(p,z)=sum_{m in D_sel(p,z)} mu(m) log(z/m)`.

The `a` and `b` dyadic conditions do not disappear after setting `z=mb`: they restrict `m` to the intersection of two constant-ratio intervals. Thus a single localized block sees only one short divisor-scale band.

Let

`E_dyad(p,z)=sum_{m|z, P^+(m)<p, m notin D_sel(p,z)} mu(m) log(z/m)`.

Then the exact identity is

`K_R(p,z)=F_p(z)-E_dyad(p,z)`.

If one also defines the threshold-completion term

`E_>=p(p,z)=sum_{m|z, P^+(m)>=p} mu(m) log(z/m)`, 

then, since the full divisor sum is `Lambda(z)`,

`Lambda(z)=F_p(z)+E_>=p(p,z)`

and therefore

`K_R(p,z)=Lambda(z)-E_>=p(p,z)-E_dyad(p,z)`.

This is the corrected exact local identity.

**Status: proved_lemma.**

For smooth dyadic cutoffs, replace the indicator of `D_sel` by the product of the smooth shell/cofactor weights. The same identity holds with `1-weight` in `E_dyad`. No smallness follows from smoothness.

## 6. The missing divisor ranges are explicit

There are two logically different missing pieces.

### 6.1 Threshold/largest-prime completion

`E_>=p` consists of divisors of `z` containing at least one prime `q>=p`. Adding them is necessary to turn the `p`-smooth restricted convolution `F_p` into ordinary `Lambda`.

But if such a divisor is moved into `a=pm`, then `p` is no longer necessarily `P^+(a)`. In a canonical largest-prime decomposition, the representation must be reassigned to the larger prime `q`. Thus `E_>=p` is not a harmless boundary error: it is neighboring largest-prime anatomy.

This obstruction is unavoidable throughout the upper half `s>t-1/2`.

### 6.2 Dyadic/cofactor completion

Even in the lower half `s<t-1/2`, where `F_p=Lambda`, the local block is

`K_R=Lambda-E_dyad`.

The omitted `p`-smooth divisors include exactly those failing at least one of:

- the allowed cofactor band;
- the `a~A` condition `m~A/p`;
- the `b~B` condition `m~z/B`.

The missing range always contains `m=1` whenever the residual cofactor band has positive exponent. Its contribution is

`log z`.

In the lower half, `p=X^(t-s)` has exponent `>1/2`, so the `m=1` completion term corresponds to the neighboring factorization

`a'=p`, `b'=z`,

with a prime modulus above square root. It is neither coefficientwise small nor Maynard-factorable.

More generally, completing all divisor scales for fixed `(p,z)` moves along the hyperbola

`a'=p m'`, `b'=z/m'`, `a'b'=pz`.

Thus it necessarily leaves the original `(A,B)` box and imports neighboring factorization boxes. The ordinary convolution appears only after those boxes are restored.

## 7. Global largest-prime decomposition: the exact endpoint is log - Lambda, not Lambda

There is an even cleaner exact identity showing what happens if every canonical largest-prime packet is restored.

Define

`C(y)=sum_{p m b=y, p prime, P^+(m)<p} mu(m) log b`.

Every squarefree divisor `a>1` of `y` has a unique decomposition

`a=p m`, `p=P^+(a)`, `P^+(m)<p`,

and on squarefree support `mu(m)=-mu(a)`. Therefore

`C(y)=-sum_{a|y, a>1} mu(a) log(y/a)`

`    = log y - Lambda(y)`.

Hence

`boxed: C(y)=log y-Lambda(y)`.

**Status: proved_lemma.**

So the complete canonical largest-prime/cofactor family itself does **not** collapse to `Lambda`; it reconstructs the complement of the `a=1` atom in the ordinary Möbius convolution, with the opposite sign.

Equivalently,

`Lambda(y)=log y-C(y)`.

This is exactly the original `mu*log=Lambda` identity rewritten by the largest prime factor of every nontrivial squarefree Möbius divisor.

For any selected region `R` of canonical `(p,m,b)` representations,

`C_R(y)=log y-Lambda(y)-C_{R^c}(y)`.

Therefore replacing a selected giant-prime residual by a von Mangoldt coefficient is legal only after adding the entire canonical complement. That operation simply restores the original full convolution.

## 8. Why the completion pieces are not small errors

Three independent no-small-error certificates were found.

### 8.1 Coefficient-size certificate

For lower-half giant-prime boxes, `m=1` is an omitted divisor with weight `log z ~ log X`. This is the same logarithmic size as the original terms. On a composite `z` with at least two distinct prime factors, the completed `Lambda(z)` can be zero, so the omitted divisor ranges must cancel the selected ranges at full coefficient scale.

A finite toy check with `p=11`, `z=30` illustrates this exactly. Restricting to `m in {2,3,5}` gives

`sum mu(m) log(30/m) = -6.8023947633...`,

while the omitted divisors `{1,6,10,15,30}` contribute `+6.8023947633...`; the full result is `Lambda(30)=0` to floating error.

The computation is only a sanity check; the exact identities above prove the phenomenon.

### 8.2 Arithmetic-anatomy certificate

The `m=1` completion in the lower half creates prime moduli `p>X^(1/2+c)`. In the upper half, `E_>=p` reassigns terms to a new larger prime factor. Thus both corrections land in prime/rough largest-prime families rather than in a sparse endpoint set.

### 8.3 Canonical-completion certificate

Summing all largest-prime packets gives `log-Lambda`. Therefore the aggregate complement is algebraically of the same order as the original Möbius convolution; it is not an error term generated by truncation. Any claimed saving must estimate the signed selected packet and its complement jointly before absolute values.

## 9. Primary-source theorem-interface audit

The algebraic no-go already prevents a local `p x Lambda` theorem from closing the selected residual by itself. Still, the two main factor-family interfaces were checked directly.

### 9.1 Maynard `prpstn:Zhang`

The primary proposition sums all `q_1~Q_1`, `q_2~Q_2` inside the theorem. Hence there is no hidden polynomial factor-family restoration **when an eligible factorization exists**.

On the symmetric Route097 line `a~X^t`, eliminating Maynard's conditions gives the safe small-divisor window

`X^(2t-1+epsilon) < r < X^((4-7t)/5-2epsilon)`.

For the G197 giant-prime family with `m=X^s`, `s<2t-1`, every divisor of `m` is below the lower endpoint. Any divisor containing the giant prime `p` is far above the small-divisor window. Hence the family deliberately has no Maynard factorization.

The recombination in Sections 3–7 does not create a divisor of the original modulus `a`; it changes factorization coordinates of the total product. Therefore it cannot silently invoke Maynard's factorable-modulus theorem on the original G197 cell.

The lower-half completion term `m=1` has prime modulus `p`; a prime has no nontrivial factorization into the two polynomial dyadic families required here.

### 9.2 Wright fixed-`R`

Wright's primary Theorem `BCimprovement` estimates

`B(M,N,A;R)`

with `R` as a parameter. There is no sum over a dyadic family of `R` in the theorem statement.

Therefore any use that fixes a polynomial cofactor `m~M` or a giant prime `p~P` must restore its entire family afterward unless a different theorem explicitly averages it:

- cofactor family: polynomially many `m` values (indeed G197's broad squarefree family has positive density in its scale);
- prime family: about `P/log P` values.

Triangle restoration costs the full family size; even an optimistic Cauchy restoration costs its square root, still a fixed power. A fixed-slice theorem cannot be promoted to the whole signed residual without displaying this restoration.

### 9.3 FR / Yang / circle-method style matching

No theorem match to a `p x Lambda` completion term can by itself prove a saving for `K_R`, because the exact formula is

`K_R=Lambda-E_>=p-E_dyad`.

The missing terms are not known negligible and are precisely the terms produced by leaving the local box or changing the canonical largest prime. Thus theorem matching is premature unless the theorem controls the completion and both correction families in one signed packet.

## 10. Finite sanity checks

A pure-Python exhaustive check (no external symbolic package) verified:

1. For primes `p<40` and `1<=z<160`, the closed formula for `F_p(z)` agreed with the divisor sum to maximum floating discrepancy `8.88e-16`.
2. For `2<=y<250`, the canonical identity
   `C(y)=log y-Lambda(y)`
   agreed to maximum floating discrepancy `1.78e-15`.
3. Explicit examples:
   - `(p,z)=(5,77)`: `F_p=log 77`, `Lambda=0`.
   - `(p,z)=(7,22)`: `F_p=log 2`, `Lambda=0`.
   - `(p,z)=(11,30)`: full restricted convolution is `0`, but a truncated divisor band has full-size nonzero mass canceled by the omitted divisors.

These are checks, not the proof.

## 11. Hostile verdict

The naive statement

> “sum `mu(m) log b` over the giant-prime cofactor family and replace it by `Lambda(mb)`”

is false as a local identity for three separate reasons:

1. `p=P^+(a)` restricts the Möbius divisors to `P^+(m)<p`; the resulting fixed-`p` convolution is `F_p`, not generally `Lambda`.
2. The cofactor and `(a,b)` dyadic constraints retain only a short divisor band, producing the exact correction `E_dyad`.
3. Summing all canonical largest-prime packets does not yield `Lambda` anyway; it yields `log-Lambda`, because it is just the nontrivial-divisor part of the original Möbius convolution rewritten by largest prime factor.

A legal corrected identity exists:

`K_R(p,z)=Lambda(z)-E_>=p(p,z)-E_dyad(p,z)`

and, globally,

`C(y)=log y-Lambda(y)`.

Neither correction is a certified error term. In the lower half of the G197 cofactor band, the largest-prime cutoff can be removed but dyadic completion immediately imports a prime-modulus-above-square-root packet (`m=1`). In the upper half, even the largest-prime cutoff itself remains active. Completing every missing factorization returns the full original `mu*log` problem.

**Final classification:** `proved_lemma / route_negative` for the naive giant-prime/cofactor `mu*log -> Lambda` collapse. A corrected exact identity is proved, but it gives no Goldbach closure and no certified saving for the residual.
