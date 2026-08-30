# G69 TRACE — hostile audit of Route050 binary Möbius kernel

Date: 2026-08-29  
Durable child: `goldbach-g69-260829`  
Logical session: `s_4a317a35743eff0a1d9a6647`  
Workspace scope: **only `outputs/G69` is writable for this child**.

## 0. Mandate and discipline

Task: attack the non-circular `K=5, Omega=4` Route050 endpoint directly, retaining the exact triangular boundary, the two prime-side Heath--Brown Möbius signs, the four-factor residual, and the complement-side centered/high-divisor Möbius kernel. Test Cauchy in every natural variable, Poisson/Kuznetsov after congruence opening, divisor switching, averaging in `A` or `R` before absolute values, additive-divisor technology, Kloosterman technology, and current Möbius-correlation technology. The requested terminal question is whether a currently published theorem closes any nontrivial relative-open part of the *remaining* endpoint, and if not, what minimal new binary theorem would suffice.

No Lean/lake command was used. No git push was performed. All substantive source files were read-only. The only writes made by this child are `outputs/G69/TRACE.md` and `outputs/G69/RESULT.md`.

## 1. Required project material read

- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G69.md`.
- Parent task/audit packets `G54`, `G58`, `G60` and their `RESULT.md`; relevant portions of their `TRACE.md` were cross-checked.
- Routes:
  - `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`;
  - `synthesis/PARENT_ROUTE_018_unique_divisor_shell_obstruction.md`;
  - `synthesis/PARENT_ROUTE_032_medium_prime_gap_partition.md`;
  - `synthesis/PARENT_ROUTE_033_weighted_large_residue_short_prime_typeII.md`;
  - `synthesis/PARENT_ROUTE_038_partial_cross_j_positive_m_slots.md`;
  - `synthesis/PARENT_ROUTE_050_Omega4_binary_Mobius_kernel.md`.

Exact local source hashes used in this audit:

- ABL source `literature/assing_blomer_li_2005.13915.tex`: SHA-256 `5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`.
- Bettin--Chandee source `literature/bettin_chandee_1502.00769_source`: SHA-256 `2755E3FDBF4F5E12E5EC1763FB3FCFFF2BFC5D5874657E8A105FCE8BC49CBB22`.
- Maynard source `literature/maynard_2006.08250_source.tar`: SHA-256 `C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`.
- Blomer--Pascadi 2026 source `literature/blomer_pascadi_2607.24311/main.tex`: SHA-256 `77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`.
- Route050: SHA-256 `EF742126F6F7F4A00E1B61EC7D64A680175BA0F95BE61F04D528B9005D34E9AD`.

Current-source checks also included Banks--Shparlinski, *Multiple sums with the Möbius function*, QJM 77 (2026), 109--127, DOI `10.1093/qmath/haaf049`, arXiv `2506.08787`; Jizhou Guo, arXiv `2608.23500` (2026); and Blomer--Pascadi arXiv `2607.24311` (2026). For fixed-reflection context I also checked Mangerel, *On a Goldbach-Type Problem for the Liouville Function*, IMRN 2024, DOI `10.1093/imrn/rnae149`.

## 2. Exact reconstruction: which variables carry which signs

Route006 gives, with

`alpha = sqrt(N)/(log N)^L`, `K ~ sqrt(N)(log N)^L`,

the exact centered triangular high-divisor aggregate

`E_triangle = sum_{k<K,(k,N)=1} mu(k) D_k(N)`

where

`D_k(N) = sum_{n<N-alpha*k, n=N (mod k)} Lambda(n) mu(N-n) log(k/(N-n))`

minus its `1/phi(k)` mean with the same reflected weight.

Route038/G60 then applies the order-5 Heath--Brown identity to the **prime-side** variable `n`. Fix two ordered nonunit Möbius slots `a1,a2`, set

`A=a1*a2`, `R=n/A`.

The cross-`j` finite difference is performed before labeled `n_i` localization. It kills `Omega(R)<=3`. On squarefree `Omega(R)=4`, the first survivor is exactly

`60 mu(a1) mu(a2) log R`.

Thus Route050's exact squarefree survivor is

`E_{2,4}(N) = 60 sum_{a1,a2} mu(a1)mu(a2) sum_{Omega(R)=4} beta_4(R) log R K_{N,alpha}(N-a1a2R)`

with all safe total-`R`, roughness, coprimality, and window predicates retained. Equivalently one may compress

`c_U(A)=sum_{a1a2=A, 1<a_i<=U} mu(a1)mu(a2)`

and write a binary `A,R` sum. For analytic work I generally **uncompress** `A`, because Cauchy on `A` can obscure which prime-side Möbius sign is being destroyed.

The complement kernel is

`K(m)=mu(m) sum_{k<m/alpha,(k,N)=1} mu(k) log(k/m) (1_{k|m}-1/phi(k))`.

For squarefree `m`, in the physical part write `m=kh`. Then

`mu(m)mu(k)=mu(h)`, `log(k/m)=-log h`,

so the physical summand is

`- sum_{h|m, h>alpha, (m/h,N)=1} mu(h) log h`.

The fixed-target physical equation is therefore

`a1*a2*R + k*h = N`.                                    (2.1)

**Crucial sign ledger.**

- `mu(a1),mu(a2)` live on the prime-side HB factorization of `n`.
- `mu(h)` lives on the complement-side high divisor of `N-n` after physical switching.
- The original `mu(k)` disappears from the physical term after the switch.
- G54's Wu/Chen pair `p,r` is a complement-side ordered divisor pair. It is **not** `(a1,a2)`. Identifying these pairs is invalid and would double-count/misassign factors across the reflection.

For the mean part define

`J_N(m)=sum_{k<m/alpha,(k,N)=1} mu(k)/phi(k) log(k/m)`.

Route006/Huang--Li gives `J_N(m)=-S(N)+O_A((log N)^-A)` away from the already-separated tiny-complement sector, hence schematically

`K(m)=H_{>alpha}(m)+S(N)mu(m)+superlog error`.

This confirms that the hard physical endpoint is a fixed-reflection Möbius/high-divisor problem, not another missing support-density estimate.

## 3. Endpoint scale and required saving

G60's hostile roughness audit gives the relevant four-effective-block benchmark. In the surviving rough all-gap cell, two positive HB blocks and two safely reconstructed residual blocks each contribute an absolute roughness-density logarithm. Before the two explicit derivative/logarithmic weights the support is

`T := O(N/(log N)^4)`.                                   (3.1)

The physical term carries `log R * log h ~ (log N)^2` in the root transition shell. Therefore the unsigned bound is exactly

`O(N/(log N)^2)`.                                        (3.2)

The Route006 target needs a strict `o(N/log^2 N)` (or an independently audited one-sided constant margin). Hence, in an individual critical dyadic/window cell, the **unlogged signed incidence** in (2.1) must be `o(T)`.

At the same support-counting level, the mean term of the approximation `S(N)mu(m)` carries `log R` but no `log h`; locally it is one explicit logarithm below the physical endpoint. I do not use this observation as a global theorem because all HB/window bookkeeping must still be summed exactly, but it identifies the physical high-divisor piece as the local log-critical object.

## 4. Cauchy in every natural variable

The purpose of this section is not to prove a bound by Cauchy; it is to locate exactly what Cauchy destroys and to quantify the diagonal.

### 4.1 Cauchy in `h`

In a root shell `h~H`, `H=N^{1/2+o(1)}`, define the unlogged signed prime-side incidence

`F_H(h) = sum_{a1,a2,R: h | N-a1a2R, k=(N-a1a2R)/h in K-window} mu(a1)mu(a2) beta_4(R) W(...)`.

The physical cell is, up to slowly varying logarithms,

`log R * sum_{h~H} mu(h) log h F_H(h)`.

If `sum_h |F_H(h)|` has benchmark size `T`, then after Cauchy

`|sum_h mu(h)E(h)| <= H^{1/2} (sum_h |E(h)|^2)^{1/2}`.

A sufficient variance threshold is therefore

`sum_h |E(h)|^2 = o(T^2/H)`.

With `T~N/log^4 N`, `H~N^{1/2}` this is

`o(N^{3/2}/log^8 N)`.                                    (4.1)

The literal diagonal incidence is only of order `T~N/log^4 N`, which is power-smaller than (4.1):

`T / (T^2/H) ~ H/T ~ N^{-1/2} log^4 N -> 0`.

So the diagonal is **not** the obstruction. The obstruction is the off-diagonal/main energy, whose natural size is `T^2/H`; after the outer `sqrt(H)` it restores the endpoint. One needs a little-`o` dispersion or a surviving Möbius cancellation in that main energy.

### 4.2 Cauchy in `a1` or `a2`

In the G58/G60 open box the two HB Möbius slots have lengths about `N^.17--N^.19`. Their diagonals are again power-smaller than the total benchmark. But Cauchy deletes one of the only two prime-side Möbius signs before the product congruence is completed. The resulting off-diagonal is a standard-looking dispersion object only after exactly the sign one hoped to exploit has been replaced by a second moment. No sourced theorem checked below supplies the required strict saving for the remaining complement Möbius-modulus weight.

### 4.3 Cauchy in compressed `A`

This is weaker conceptually. `c_U(A)` is a truncated `mu*mu`; on squarefree `A` its sign is essentially `mu(A)` times a nonnegative admissible-factor-pair multiplicity. Squaring it creates divisor-energy multiplicities and discards both slot labels. There is no extra internal oscillation generated by the compression.

### 4.4 Cauchy in `R`

`beta_4(R)` is structured rather than a single Möbius sign. Cauchy here preserves `mu(a1)mu(a2)mu(h)`, but the square duplicates a four-almost-prime residual and produces multiplicative-energy/off-diagonal constraints. Reopening `Omega(R)=4` gives several prime variables; however those are **prime indicators**, not the three smooth integer variables required by Maynard's `prpstn:Triple`. Applying another identity to manufacture smooth variables recreates the factor bookkeeping one just collapsed. No complete sourced reduction was found.

### 4.5 Cauchy in `k`

After physical switching, `k` carries no Möbius sign. Squaring in `k` couples two high divisors and produces relations between `mu(h1)` and `mu(h2)` at dilated/reflected arguments. This is closer to a two-point Möbius/Liouville correlation than to a classical Type-II sum. Current ordinary fixed-target two-point technology does not give the needed uniform little-`o` here.

**Cauchy conclusion:** every natural Cauchy route has harmless power-small diagonals but a main/off-diagonal term at the endpoint scale. The missing theorem is a dispersion theorem with the *right Möbius sign still present*, not a better treatment of the diagonal.

## 5. Opening the congruence: the ABL near-hit and the centering/sign tradeoff

This was the most important primary-source check.

ABL Proposition `TypeII` in `assing_blomer_li_2005.13915.tex` permits divisor-bounded arbitrary coefficients `alpha_m,beta_n`, `x=MN`,

`x^eta <= N_short <= x^(1/4+eta)`, `Q<=x^(1/2+delta)`,

small auxiliary `c,R,|a2|<=x^delta`, but critically

`|a1| <= x^(1+delta)`.

It proves an unweighted/smooth-modulus average of the centered high-conductor kernel

`sum_{q~Q} sum_{m,n} alpha_m beta_n u_R(mn * bar(a1)*a2 ; q)`

with a strong `R^-1` saving. The large bound for `a1` is precisely the Assing--Blomer--Li extension needed for a Goldbach-sized residue.

This means the **prime-side exponents are not the obstruction**: after uncompressing `c_U`, choose one HB Möbius slot (length `N^.17--N^.19`) as the short Type-II variable and collapse the other slot times the residual into the long divisor-bounded coefficient. Setting the fixed residue numerator to the Goldbach target is source-legal.

But the exact Route050 kernel cannot be inserted:

1. In the original `k`-modulus centered representation, the congruence `a1 a2 R == N (mod k)` has the correct natural center, but the summand also carries the **modulus weight `mu(k)`** and the nonseparable reflected factor `mu(N-a1a2R)` (plus the moving logarithmic/triangular weight). ABL's Type-II proposition does not state an arbitrary Möbius coefficient on the modulus sum.
2. After the physical divisor switch `N-a1a2R=kh`, the reflected product `mu(N-a1a2R)mu(k)` simplifies beautifully to `mu(h)`. But now the natural Route006 centering is a `k`-center, not an `h`-center. Treating `h` as the modulus gives the clean product congruence with the **Möbius sign on the modulus**, precisely where the ABL/DI proof uses smooth completion/dispersion.
3. Re-centering by hand in `h` introduces a new principal term whose `mu(h)`-weighted cancellation is itself part of the desired theorem. It is not supplied by ABL.

This is the central structural mismatch:

> Route050 lets us keep any two of (i) natural centered progression, (ii) complement Möbius sign, (iii) a smooth/ordinary modulus average for Poisson/Kuznetsov, but the obvious transformations do not keep all three simultaneously.

ABL is therefore a genuine near-hit, not a solution.

## 6. Poisson/Kuznetsov and Kloosterman technology

### 6.1 Deshouillers--Iwaniec / ABL generalized Kloosterman form

ABL's generalized DI estimate allows a substantial arbitrary coefficient block but retains smooth variables in the moduli/completion coordinates. In the Type-II proof, Cauchy and Poisson are used specifically to move unknown coefficients off variables which are then completed. An arbitrary `mu(h)log h` on the critical modulus coordinate is not among the theorem's stated hypotheses. Moving that sign into a coefficient by Cauchy produces the endpoint off-diagonal energy of Section 4.

### 6.2 Bettin--Chandee

Bettin--Chandee's primary theorem bounds trilinear Kloosterman fractions with arbitrary coefficient sequences through their `L^2` norms. This flexibility is real and was successfully exploited in Route033 after a genuinely short prime was extracted. But Bettin--Chandee starts **after** one has produced an inverse-fraction phase such as `e(theta a \bar m/n)`. It does not manufacture that phase while simultaneously retaining an arbitrary Möbius coefficient on the variable one must Poisson-complete.

Thus the Route033 mechanism does not transfer to the all-gap Route050 cell merely by renaming variables.

### 6.3 Blomer--Pascadi 2026

Blomer--Pascadi, arXiv `2607.24311`, proves a new fixed-modulus bilinear Kloosterman bound, including a `c^{-1/32}` saving when the summation length is the square root of the modulus. This improves a **downstream Kloosterman estimate**. It does not repair the upstream manufacture problem above.

Moreover, the most literal Route050 root-shell completion is not naturally in their symmetric critical window: residual blocks near `N^.31--N^.33` against `h~N^.5` become powers roughly `h^.62--h^.66`, while the corresponding dual completion is roughly `h^.34--h^.38`. I found no source-legal transformation retaining the exact Möbius signs and triangular conditions that places a nontrivial relative-open subset of the surviving cell into the Blomer--Pascadi theorem.

This is a negative applicability result, **not** a claim that their theorem can never enter a future reorganization.

## 7. Reopening `Omega(R)=4`: Maynard Type III does not directly close it

Cross-`j` cancellation leaves the *total* predicate `Omega(R)=4`, so after cancellation it is legal to canonically reopen squarefree `R` into four ordered prime factors. This is analytically stronger information than an arbitrary coefficient `beta_4(R)` and had to be retested independently.

Maynard's exact `prpstn:Triple` has

`QR=x^(1/2+delta)`, `N1*N2*N3*M~x`,

`M < min(R/(x^(4delta)log^C), Q^(1/2)/(x^(2delta)log^C))`,

one arbitrary divisor-bounded coefficient `alpha_m`, **three smooth interval variables** `psi_i(n_i/N_i)`, and a factorable modulus average `q*r`.

The reopened factors of `R` are prime indicators, not smooth integer weights. The exact complement high divisor `h` is also not guaranteed to possess the modulus factorization required by the proposition. Therefore the theorem does not directly apply. Manufacturing the three smooth slots through another HB/Buchstab decomposition reintroduces a nontrivial identity/cutoff problem and was not found to produce a closed sourced reduction.

So the post-cross-`j` `Omega=4` information is useful, but no direct Maynard Type-III escape was verified.

## 8. Divisor switching

The exact physical switch `k <-> h=(N-a1a2R)/k` is an involution. Its benefit is precise: `mu(N-a1a2R)mu(k)` collapses to `mu(h)`. Its cost is also precise: the original Route006 center is attached to the `k` progression and does not become an `h`-center for free.

Repeating the switch merely returns to Route006. Route018's unique-shell construction proves that one cannot hope for a local same-complement divisor pairing to generate the missing cancellation: there are genuine dyadic shells, including the root endpoint, with a unique divisor contribution of one sign. Thus any successful switch argument must average across **different reflected products**, not merely rearrange divisors of a fixed complement.

Wu/Chen switching does not repair this automatically, because the Wu pair is complement-side while `a1,a2` are prime-side HB variables. G54 already audited this separation.

## 9. Averaging over `A` or `R` before absolute values

### 9.1 Average `A` first, hold `R`

The object is a truncated `mu*mu` coefficient sampled by the reflected high-divisor kernel at `N-RA`. This is a fixed-step Möbius/reflection correlation. Standard Fourier bounds for a single Möbius exponential sum are not enough: a Fourier inversion incurs an `L^1/L^2` cost of the complementary kernel, and Route018's unique-shell examples show that this kernel does not have a pointwise small Fourier mass for free.

### 9.2 Average `R` first, hold `A`

One obtains distribution of an exact four-almost-prime coefficient in the classes `R == N * bar(A) (mod h)` with `mu(h)` on the modulus after physical switching. This is exactly where ABL is close but misses the modulus Möbius weight/center combination. Reopening `R` into primes creates more variables but not the smooth Type-III interface discussed above.

### 9.3 Average one HB Möbius slot first

Davenport-type cancellation in `sum mu(a)e(theta a)` can be made arbitrarily logarithmic for each fixed frequency, but the binary fixed-target constraint requires integrating against a complementary Fourier object whose norm costs back the gain at the endpoint. Banks--Shparlinski's extra additive variable is precisely what gives enough averaging in their multiple-Möbius theorem; their binary degeneration is stated to remain out of reach.

No pre-absolute-value `A` or `R` ordering checked here closed the endpoint.

## 10. Additive-divisor technology: same skeleton, wrong coefficients

Equation (2.1) has the classical “sum of two products equals a fixed target” skeleton. Estermann/Motohashi/Deshouillers--Iwaniec style additive-divisor theory exploits the automorphic/Voronoi/Kuznetsov structure of divisor or Fourier-coefficient weights and can evaluate corresponding diagonal/main terms spectrally.

Route050 has instead:

- a truncated `mu*mu` coefficient on one product;
- an exact `Omega=4` rough residual restriction;
- a complementary high-divisor derivative `mu(h)log h` on the other product;
- a moving triangular quotient cutoff and fixed Goldbach reflection.

I found no additive-divisor theorem whose hypotheses admit these coefficients while retaining the needed fixed-target little-`o`. The formal resemblance of the Diophantine equation is therefore not enough.

## 11. Current Möbius-correlation technology

Banks--Shparlinski 2026 treats a genuinely ternary additive setup with Möbius evaluated on several variables and explicitly says the binary versions remain out of reach. Route050's `AR+kh=N` becomes binary product-versus-product after either product is collapsed; freezing a factor to force their template removes the third long averaging direction.

Mangerel 2024 proves the strict nontrivial inequality

`|sum_{n<N} lambda(n)lambda(N-n)| < N-1`

for `N>=11`, but explicitly notes that the expected `o(N)` fixed-reflection bound remains far beyond that theorem and that recent small/fixed-shift correlation methods are unsuited to this large-reflection convolution. A merely strict saving over the trivial bound is far too weak for G69's missing logarithm.

Guo 2026 gives quantitative **logarithmically weighted** two-point Liouville correlation uniformly for fixed polylogarithmic growing shifts, and explicitly does not prove ordinary Cesàro two-point Chowla. Route050 is unweighted at the relevant incidence level, has a target-sized reflection, and adds a moving divisor/product constraint. Hence this does not close G69.

## 12. Weakest clean sufficient new theorem isolated by the audit

I do not claim logical minimality among every possible reformulation. The following is the weakest **clean analytic interface** I can isolate that directly addresses the actual obstruction rather than re-proving the whole Route050 statement.

Fix a critical admissible cell after cross-`j` cancellation and a root high-divisor shell `h~H`, `H=N^(1/2+o(1))`. Remove the two slowly varying logarithms and define

`F_H(h) = sum mu(a1)mu(a2) beta_4(R) W(a1,a2,R,h)`

over the exact inherited ranges, with

- `h | N-a1a2R`;
- `k=(N-a1a2R)/h` in the exact complementary/triangular window;
- Route006 coprimality and squarefree conditions;
- G60-safe total-`R` two-block window and source roughness;
- no labeled `n_i` localization reintroduced before the cross-`j` cancellation.

Let `T_H` be the corresponding unsigned incidence mass; at the critical benchmark `T_H` sums to `O(N/log^4 N)` over the root shells.

A sufficient **binary Möbius-kernel dispersion theorem** is a decomposition

`F_H(h)=M_H(h)+E_H(h)`

uniformly in every critical shell, such that

`sum_{h~H} |E_H(h)|^2 = o(T_H^2/H)`                     (12.1)

and

`sum_{h~H} mu(h) log h M_H(h) = o((log H) T_H)`.        (12.2)

Then Cauchy gives

`sum_{h~H} mu(h)log h E_H(h) = o((log H)T_H)`,

and after restoring `log R` the physical Route050 cell is `o(N/log^2 N)`.

This theorem is deliberately narrower than a general arbitrary-coefficient Bombieri--Vinogradov theorem: it only asks for the exact G69 `mu*mu x Omega4` source family and the root high-divisor shells. But it is stronger than ABL in exactly one direction that matters: it couples the dispersion to the **Möbius-modulus derivative** instead of smoothing/averaging that modulus without sign.

An even more direct but less explanatory sufficient statement is

`sum_{a1,a2,R,h,k: a1a2R+hk=N} mu(a1)mu(a2) beta_4(R) mu(h) log R log h W = o(N/log^2 N)`,

with all Route006/G60 conditions. The mean component of the original centered kernel must be carried simultaneously using the Route006 `J_N` approximation; it is not an independent source of a second `log h` at the local endpoint.

## 13. Hostile verdict

1. Exact Route050 reconstruction and sign ledger: **verified**.
2. `a1,a2` are not G54's Chen/Wu complement pair: **verified/refutes conflation**.
3. `Omega(R)=4` first survivor `60 mu(a1)mu(a2)log R` on squarefree support: inherited from G60 and cross-checked against Route038.
4. Endpoint unsigned scale `O(N/log^2 N)` after four roughness densities and two explicit logs: inherited from G60 and rechecked.
5. Cauchy diagonal as the obstruction: **refuted**; the root-shell diagonal is power-small relative to the required variance threshold. The off-diagonal/main energy is the obstruction.
6. ABL exponent/residue mismatch: **refuted as the main issue**. ABL's large-residue Type-II proposition actually fits a Goldbach-sized residue and a `.17--.19` HB short slot. The failure is coefficient/centering geometry, especially the Möbius-modulus sign.
7. Bettin--Chandee or Blomer--Pascadi 2026 directly closes Route050: **not found / theorem-interface mismatch**.
8. Reopening `Omega(R)=4` and applying Maynard Triple directly: **refuted by smooth-variable and modulus-factorization hypotheses**.
9. Divisor switching alone supplies cancellation: **refuted by exact centering tradeoff and Route018 unique-shell obstruction**.
10. Current binary Möbius-correlation literature supplies the required `o`: **no**; Banks--Shparlinski explicitly leave binary versions out of reach, and current two-point results are logarithmic/small-shift or far weaker fixed-reflection statements.
11. A presently published theorem closes a nontrivial relative-open subset of the *remaining G69 root-endpoint cell while retaining the exact kernel*: **none verified**. This does not deny that parent routes already dispatch other, easier geometries outside the remaining endpoint.
12. Goldbach conjecture: **open**.

The strongest positive outcome of G69 is therefore a **sharper obstruction certificate**: the exponents themselves are close to current Type-II technology; what is missing is a signed binary dispersion theorem across the complement high-divisor modulus, with a quantitative variance little-`o` such as (12.1)--(12.2).
