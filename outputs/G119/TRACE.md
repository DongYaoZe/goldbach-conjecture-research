# G119 TRACE — independent full-centered-kernel audit

Date: 2026-08-29  
Durable child: `goldbach-g119-260829`  
Logical session: `s_2904bc64b7bd976733143101`  
Session run: `r_a4074c3fa26c4ce5b06bf8fb`

## Scope and hard constraints

Task: independently derive the Route064 full centered mean kernel and admissible-alpha invariance from the exact Route006 triangular discrepancy, using the G106-verified coefficient lemmas and audited squarefree/prime-power bookkeeping. Stress signs, strict endpoints, `(k,N)=1`, factor-restricted means, rough composites, and `m=pr`.

Constraints obeyed:

- wrote project files only under `outputs/G119`;
- no Lean/lake command;
- no push;
- no destructive git operation;
- whole Route006 mean retained; no factor-restricted replacement.

## Durable-session setup

A new Local Shell durable logical session was started and a Goal plan created. It was bound to the requested LWS child record with

`$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g119-260829 --session-id s_2904bc64b7bd976733143101`

Binding returned:

`goldbach-g119-260829 session=s_2904bc64b7bd976733143101`

## Exact input provenance

- `00_RESEARCH_PROTOCOL.md`  
  SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G119.md`  
  SHA-256 `6E8823B2C654A6C43F7CA253C75F5F63907C65978F87C7FF17DF6DA5F59A5571`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`  
  SHA-256 `6BCFFB24AF24B915D092C036DB7788AC6FBA077B092F6ED3F1B73EC0A5CCB63E`
- `synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md`  
  SHA-256 `A4373FB07F8B7B0AC1C55A90735ACBFF86681E69F16BDC300034B910F8831650`
- `synthesis/PARENT_ROUTE_061_subpower_hyperbola_zero_free_extension.md`  
  SHA-256 `0FE650E62B402D83CC8FD6995CACE5E5C150DB9184B5A9955A16F0279A2BA3D1`
- `synthesis/PARENT_ROUTE_063_centered_dilation_derivative_concentration.md`  
  SHA-256 `DF1F36E1B349B99D7214D58069554BA02D7FA426D405AAAF6006F4D104B98668`
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`  
  SHA-256 `35DCE3BB59C04ACFCBFDC0DBCBB33EBC5D635FE6A85E7610AAEF1D93DBF70786`
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`  
  SHA-256 `58AFDD84F0C20F246AD77D4863B75F860218813983EC88345C2CCABCBAB08278`
- `outputs/G106/RESULT.md`  
  SHA-256 `A41B5230F9DFEB10E6A68FA40718DBA8665FF5A2B5C8C2CB2F54FFC9A14D877D`
- `outputs/G91/RESULT.md`  
  SHA-256 `8C6458890139B63D85EE09C6C8951B86DAB07452F1D16E7C2DBA7FAF596741FD`
- `outputs/G97/RESULT.md`  
  SHA-256 `702C28FD6CF949F4A3E43F1959D7786BF42537517E1899591FF9FD661DF46FB1`
- `outputs/G98/RESULT.md`  
  SHA-256 `FF2B34D6AA17157CEC5D2B98153820C1047A6860FE554FC87FAC2FB3AFABAE8A`
- `outputs/G99/RESULT.md`  
  SHA-256 `D3CE7BC5C90B871090406C3F2C666BE08B9A4C0234306924BD32C526F29A5EAA`
- `outputs/G100/RESULT.md`  
  SHA-256 `06DCF76E4356E0DCA8CDD11CA0698BAA2BF183328D8A080571B778EF76ED5015`
- Huang--Li primary TeX `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`  
  SHA-256 `9B9A204484EA053EAC27ECA53FF515075FB6C48BF29F7550711CFB2983F8EE4F`

Also read `outputs/G106/TRACE.md` directly.

## Primary-source regions checked

Directly inspected in Huang--Li v2 TeX:

1. weighted Goldbach and singular-series definitions;
2. Goldston--Yildirim Lemma 1;
3. Huang--Li Lemma 2 and the Perron/zero-free-region proof;
4. `Lambda_alpha + tilde Lambda_alpha` decomposition;
5. squarefree replacement and proper-prime-power error;
6. exact high-divisor substitution `d=(N-n)/k` and strict `k<(N-n)/alpha`.

G106's strengthened coefficient lemmas were checked against both its RESULT/TRACE and the primary-source contour, not accepted merely from Route061 prose.

## Derivation checkpoint 1 — exact switch and endpoint

Starting from Route006 and setting `m=N-n`:

`n<N-alpha*k <=> m>alpha*k <=> k<m/alpha`.

For integer `k`, exactly

`x_m=ceil(m/alpha)-1`, and `k<m/alpha <=> k<=x_m`.

The equality case was tracked explicitly: if `m/alpha` is an integer, the endpoint is one less. No hidden boundary term exists.

The physical congruence becomes `k|m`. The mean does not acquire this condition.

Thus the complete mean kernel is

`J_N(m)=sum_{k<=x_m,(k,N)=1} mu(k)/phi(k) log(k/m)`.

This was the main factor-restriction trap in the task.

## Derivation checkpoint 2 — sign and coefficient sums

Defined

`A_N(R)=sum mu(k)/phi(k)` and

`L_N(R)=sum mu(k)/phi(k) log(R/k)`, both with `k<=R,(k,N)=1`.

Using

`log(k/m)=-log(x_m/k)+log(x_m/m)`

gives exactly

`J_N(m)=-L_N(x_m)+log(x_m/m) A_N(x_m)`.

The `A_N` sign is plus in this normalization.

G106 yields arbitrary-logarithmic errors uniformly for every `R>=alpha` when `alpha=exp((loglog(3N))^3)`, because `sqrt(log R)/loglog(3N)` is then at least `(loglog(3N))^(1/2)` and tends to infinity.

## Derivation checkpoint 3 — large and small m

For `m>=2alpha^2`, writing `t=m/alpha` gives

`t-1<=x_m<t`, hence `x_m>=alpha` and `m/x_m<=2alpha`.

Therefore

`|log(x_m/m)|<=log(2alpha)=O((loglog N)^3)`.

Taking extra logarithmic slack in the G106 estimates proves uniformly

`J_N(m)=-S(N)+O_A(log^-A N)`.

For `alpha<m<2alpha^2`, used

`sum_{k<=x}1/phi(k)<<log(2x)`

to get `J_N(m)<< (log alpha)^2`. The total weighted contribution is `N^{o(1)}`. The omitted singular-series main term is also `N^{o(1)}` using `S(N)<<log N`. Thus the small range is arbitrary-logarithmically negligible.

## Derivation checkpoint 4 — complete centered coefficient

For squarefree `m`, unrestricted physical high weight is

`W_high,alpha(m)=-sum_{d|m,d>alpha} mu(d)log d`

and, with `d=m/k`,

`W_high,alpha(m)=mu(m) sum_{k|m,k<m/alpha} mu(k)log(k/m)`.

Hostile check found one necessary precision point: Route006's displayed centered scalar has already removed `(k,N)>1`, so the literal primitive pointwise physical coefficient retains `(k,N)=1`. Unrestricted `W_high` agrees pointwise if `(m,N)=1`, or after the nonprimitive packet is restored globally.

A stronger cutoff-uniform bound for that packet was derived. Any nonzero nonprimitive term forces `n=p^a` with `p|N`; for each such `n`, `k` divides `N-p^a`. Hence

`P_np(alpha) << max_{u<N}tau(u) * log^4 N = N^{o(1)}`

uniformly in alpha, and so `P_np(alpha)=O_A(N/log^A N)` for every fixed `A`.

Consequently the full squarefree centered coefficient is, globally after restoration or pointwise on `(m,N)=1`,

`W_high,alpha(m)+S(N)mu(m)+O_A(log^-A N)`.

## Derivation checkpoint 5 — stress sectors

### Alpha-rough squarefree composite

Only low divisor is `1`; its logarithm is zero. Since the full Möbius-log divisor sum of a squarefree composite is zero,

`W_high=0`.

Complete centered coefficient is

`S(N)mu(m)+small`, not zero.

### One small prime

For squarefree `m=pr`, `p<=alpha<P^-(r)`, only low divisors are `1,p`, so

`W_low=log p`, `W_high=-log p`, `mu(m)=-mu(r)`.

Complete centered coefficient is

`-log p-S(N)mu(r)+small`.

No `log r` survives. This directly identifies Route063's `log r` as a divisor-supported centered diagnostic, not the complete Route006 mean.

## Derivation checkpoint 6 — alpha-invariance

Used the exact squarefree weighted sum

`R_sq=sum Lambda(n)mu^2(N-n)Lambda(N-n)`, which is cutoff-independent.

For every cutoff,

`R_sq = S1(alpha)+M_triangle(alpha)+E_triangle(alpha)+P_np(alpha)`.

Subtracting this identity at `alpha_1,alpha_2`, then inserting the stipulated arbitrary-logarithmic `S1` and mean asymptotics plus the cutoff-uniform `P_np` bound, gives

`E_triangle(alpha_1)-E_triangle(alpha_2)=O_A(N/log^A N)`.

The proper-prime-power correction is cutoff-independent if one begins from the original weighted Goldbach convolution, so it cancels as well.

No factor-restricted mean was used.

## Independent finite corroboration

A dependency-free Local Shell check verified:

`PASS primitive direct-vs-switched E for 12 cases`

`PASS J=-L+log(x/m)A endpoint/sign identity`

`PASS rough W_high=0 and unique-small-prime W_high=-log p`

A second check verified the exact squarefree decomposition including the nonprimitive packet and cutoff difference:

`PASS exact squarefree decomposition Rsq=S1+M+E+NP and cutoff-difference identity`

These finite checks are corroboration only; the arguments in RESULT.md are the proof-level derivations.

## Final mathematical status

- complete mean kernel: **proved exact**;
- pointwise large-`m` evaluation: **proved from G106**;
- small-`m` removal: **proved bound**;
- rough centered zero: **refuted**;
- unique-small-prime `log r` survivor in the full centered coefficient: **refuted**;
- alpha-invariance: **proved under the stated admissibility asymptotics**;
- unrestricted `W_high` as literal primitive pointwise coefficient for all `(m,N)>1`: **qualified/refuted as stated; global correction negligible**;
- Goldbach conjecture: **open**.

## Output hash

`RESULT.md` SHA-256: `739D9A4050D3E222F7ECAFA7F6D8F9FCDD61FC93386B2BFA4A33F230ECE3B238`
