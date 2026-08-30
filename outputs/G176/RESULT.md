# G176 RESULT — Shao–Shparlinski–Wijaya versus Route089

Date: 2026-08-29  
Durable child: `goldbach-g176-260829`  
Logical session: `s_6cab27d630dd791ab2dca6a8`

## Verdict

**No complete post-BC Route089 exponent box is supplied by Shao–Shparlinski–Wijaya (SSW).** The tempting phrase “over square-free integers” refers to the **argument** of a Kloosterman/trace value at one fixed prime modulus; it is not a theorem averaging Kloosterman sums over squarefree moduli. Route089 has the opposite geometry: its reduced denominator `a0` is squarefree because of Möbius support and is itself the varying modulus.

There is, however, one genuine restricted advance after rerunning the **published smooth trace-function proof** for the exact reciprocal phase. For a fixed-share Route088 box, after `g=(a,c)` extraction, restrict one reduced Möbius variable, say `c0`, to be `y`-smooth with

`y=(C/g)^{o(1)}` and `log y / log log(C/g) -> infinity`.

Using the squarefree nature of the reduced modulus `a0`, the SSW smooth proof extends for the special trace

`c0 -> e_{a0}((N/g) h bar(c0))`

by CRT and the classical Weil bound for complete Kloosterman sums. The Möbius sign `mu(c0)` can be retained by the same smooth-factor decomposition because, on squarefree support, it separates multiplicatively before the proof's Cauchy step. After restoring the Route088 prefactor and all family sizes, the off-zero contribution satisfies

`E_{g, smooth-c} << A^(9/8) C^(3/4) g^(-15/8) N^o(1)`

(up to inherited logarithmic factors), plus a divisor-sparse effective-modulus-one contribution `<< (C/g) N^o(1)`. Summing `g|N` is harmless in any fixed power margin.

Thus on the symmetric line

`A=C=N^t`, `B=D=N^(1-t)`,

the restricted off-zero anatomy is

`<< N^(15t/8+o(1))`.

This gives a real **restricted post-BC anatomy collar**

`17/33 < t < 8/15`,

whose width is exactly `1/55`. For example at `t=13/25`, Route088's binding Bettin–Chandee term is `N^(126/125)`, while this SSW-derived smooth-Möbius reciprocal estimate is `N^(39/40+o(1))`.

This is **not** a full Route089 box and is **not currently deletable as a whole under Route093**, because `P(c0)<=y` is an arithmetic subsector rather than a complete two-Möbius shell. Its zero mode must remain in the global ledger unless a separate partial-subsector zero-mode theorem is proved. The complementary nonsmooth/rough squarefree states also remain.

Goldbach therefore remains open.

## 1. What the published SSW theorems actually say

Primary source: Xuancheng Shao, Igor E. Shparlinski, Laurence P. Wijaya, *Sums of Kloosterman sums over square-free and smooth integers*, Bull. Aust. Math. Soc. 113 (2026), 404–416, DOI `10.1017/S0004972725100609`; published online 20 November 2025. The published Cambridge version is the authority used here; the arXiv v1 numbering/content is slightly older.

### Published Theorem 2.1 — squarefree **arguments**, fixed prime modulus

For prime `p`, normalized `s`-dimensional Kloosterman `K_{s,p}`, even `ell`, and

`p^(1/2+2/ell) <= X <= p`,

SSW bound

`Q_{s,p}(X)=sum_{n<=X} |mu(n)| K_{s,p}(n)`

by

`X^(1/2) p^(1/4) (p^(1/2+2/ell)/X)^(1/(2(4ell-3))) p^o(1)`.

At `X=p`, `ell=8`, this is `p^(3/4-1/232+o(1))`.

The important words are: **fixed prime `p`**, **Kloosterman value**, and **`|mu(n)|` rather than `mu(n)`**.

### Published Theorem 2.2 — smooth arguments, general trace function, fixed prime modulus

For a nonexceptional bounded-conductor isotypic trace function `K` modulo prime `p`, `X>=p^(1/2)`, `y>=log X`,

`R_K(X,y)=sum_{n<=X, P(n)<=y} K(n)`

satisfies

`|R_K(X,y)| <= Psi(X,y) y^(1/2) p^beta X^(-gamma+o(1))`,

where, for the smooth-number saddle point `alpha=alpha(X,y)`,

`beta=1/(4(1+alpha))`,

`gamma=alpha^2/(2(1+alpha))`.

When `y=X^o(1)` and `log y/log log X -> infinity`, `alpha=1+o(1)` and the theorem has the scale

`Psi(X,y) p^(1/8) X^(-1/4+o(1))`.

### Lemmas 3.1–3.3

- Lemmas 3.1/3.2 are fixed-prime complete/incomplete trace correlation estimates with a bounded exceptional dilation set.
- Lemma 3.3 is a fixed-prime Kloosterman Type-I bound for `K_{s,p}(d^r n)` with arbitrary bounded outer weights `alpha_d`; it is explicitly not known in the paper for arbitrary trace functions.

None is a varying-squarefree-modulus theorem.

## 2. Why Theorem 2.1 does not attach to Route088/089

Route088's exact fixed-`g` off-zero phase is

`e((N/g) h bar(c0)/a0)`,

with `a0,c0` squarefree and coprime, and natural frequency

`H_g ~ AC/(gN)`.

There are three independent mismatches.

1. `a0` is the **modulus**, while SSW's squarefree variable is the **argument** `n` of `K_{s,p}(n)`.
2. `a0` is generally squarefree composite and varies over a dyadic family; SSW fixes one **prime** `p`.
3. the Route coefficient is the signed `mu(c0)`. SSW Theorem 2.1 uses the positive squarefree indicator `|mu(n)|`. One cannot replace `mu` by `|mu|` inside an oscillatory sum by monotonicity.

Even on a prime-denominator slice `a0=p`, the function of `c0` is the reciprocal exponential trace `e_p(k bar(c0))`, not a Kloosterman value `K_{s,p}(c0)`. SSW explicitly says the power improvement of Theorem 2.1 depends on Lemma 3.3 and is not known for arbitrary trace functions.

After finite Fourier completion at fixed prime `p`, the reciprocal phase becomes a Kloosterman transform, but the Kloosterman argument carries the Fourier coefficient of `mu(c0)w(c0)`. SSW Theorem 2.1 has no arbitrary coefficient in that argument. G168's Parseval calculation shows that this coefficient sequence has full `L^2` energy; it cannot be silently replaced by the squarefree indicator.

## 3. Legal use of squarefree support after Cauchy still loses post-root

If one legally Cauchy-squares the `c0`-sum, then `mu(c0)^2=|mu(c0)|` and squarefree support becomes available. For a fixed prime modulus (and, by the same completion argument, a fixed squarefree modulus) one gets the general-trace analogue of SSW's basic bound

`sum_{c<=C0} |mu(c)| e_q(k bar(c)) << C0^(1/2) q^(1/4+o(1))`

for `C0>=q^(1/2+epsilon)`.

This follows directly from

`|mu(c)| = sum_{d^2|c} mu(d)`

by splitting the `d`-sum and using incomplete reciprocal-exponential completion.

For one modulus the resulting Cauchy estimate has the shape

`|T_q| << C0 H_g^(1/2) + C0^(3/4) H_g q^(1/8+o(1))`.

After summing the modulus family and restoring the Route088 Poisson prefactor, the first term becomes, at `g=1`,

`N H^(1/2) = N (AC/N)^(1/2)`.

Hence as soon as `AC>N` by any fixed power, this theorem-facing Cauchy route is larger than `N` by a fixed power. At the root `H=1` it is only main-scale. The SSW squarefree technology gives no mechanism forcing cancellation of this Cauchy diagonal.

This is a robust obstruction: even a hypothetical improvement of the off-diagonal squarefree trace estimate would not remove that diagonal. Therefore the full squarefree support cannot be promoted into a post-root Route089 box by the legal Cauchy route.

## 4. Post-Cauchy/completion squarefree moduli are the wrong variable

G167's standard legal dispersion creates

`q=lcm(a1,a2)`

and, because `a1,a2` lie on Möbius support, `q` is squarefree. After completion the object is a classical Kloosterman sum with **modulus `q`**.

This fact does not meet SSW Theorem 2.1: SSW still fixes prime modulus `p` and averages a squarefree **argument**. CRT factorization of `S(m,n;q)` into prime-modulus factors does not manufacture a fixed prime trace family; the prime factors vary with `q`, and the remaining CRT factors are coupled coefficients. There is no SSW average over the Route089 product-modulus family.

Thus the family-size and outer-square-root losses found in G167/G168 remain unchanged. SSW does not repair Pascadi/Blomer–Pascadi normalization there.

## 5. Restricted positive result from the smooth trace proof

The useful theorem is unexpectedly the **smooth** theorem, not the squarefree theorem.

### 5.1 Exact reciprocal trace input

For squarefree modulus `q` and `(k,q)=1`, put

`K_q(x)=e_q(k bar(x))` on units.

For a dilation `d`, a complete correlation is a classical Kloosterman sum:

`sum_{x mod q} K_q(x) overline(K_q(dx)) e_q(rx)
 = S(r, k(1-d^(-1)); q)`

(up to the harmless restriction to units).

By CRT and prime Weil bounds,

`|S(r,B;q)| << q^(1/2+o(1)) (B,q)^(1/2)`.

In the smooth-proof off-diagonal, `B` is a unit times `bar(m1)-bar(m2)`, so

`(B,q)=(m1-m2,q)`.

Summing this gcd loss over `m1!=m2` in an interval of length `M` costs only `q^o(1)`:

`sum_{m1!=m2<=M} (m1-m2,q)^(1/2)
 <= M^2 sum_{d|q} d^(-1/2)
 = M^2 q^o(1)`.

Therefore the prime-modulus correlation input in SSW's smooth proof survives, for this special reciprocal trace, at a squarefree composite Route modulus with no positive-power loss.

### 5.2 Keeping the Möbius sign

For the restricted sum over `y`-smooth numbers, insert `mu(n)`. Since `mu(n)=0` off squarefree support, SSW's canonical factorization `n=ell*m` has `(ell,m)=1` on surviving terms and

`mu(n)=mu(ell)mu(m)`.

In the proof's Cauchy step the `mu(ell)` factor disappears as `|mu(ell)|^2<=1`; after expansion the factors `mu(m1)mu(m2)` are independent of the correlation variable and are discarded by absolute value. The squarefree restrictions only reduce the counting functions. Hence the same smooth-number upper bound is valid for this signed reciprocal trace, after replacing the prime trace-correlation lemma by the CRT estimate above.

This is an **internally derived corollary**, not a verbatim theorem of SSW.

### 5.3 Route088 normalization

Set

`A0=A/g`, `C0=C/g`, `H_g=AC/(gN)`.

In the regime `alpha(C0,y)=1+o(1)`, the derived signed smooth reciprocal sum has scale

`C0^(3/4+o(1)) a0^(1/8)`.

Route088 contributes the prefactor `gD/A`. Summing `a0~A0` and `h~H_g` by triangle gives

`(gD/A)(A/g)H_g (C/g)^(3/4)(A/g)^(1/8)
 = A^(9/8) C^(3/4) g^(-15/8)`.

If `(a0,(N/g)h)>1`, reduce the phase to its effective squarefree modulus. Grouping by that gcd only adds divisor sums with negative powers; the effective-modulus-one states are divisor-sparse and contribute `<<(C/g)N^o(1)`. No positive power is lost.

The opposite Poisson orientation gives the symmetric bound

`A^(3/4) C^(9/8) N^o(1)`

when the `a0` variable is the chosen smooth Möbius anatomy.

Thus the two restricted off-zero regions are respectively

`9 alpha/8 + 3 gamma/4 < 1`

and

`3 alpha/4 + 9 gamma/8 < 1`.

On `alpha=gamma=t`, both are `15t/8<1`, i.e. `t<8/15`.

## 6. Why this does not close Route089/090

The restricted theorem requires an arithmetic anatomy such as

`P(c0)<=y`, `y=C0^o(1)`.

It leaves the rough/nonsmooth complement untouched. It therefore does not prove the Route090 diagonal-order second moment for the full high-high box and does not remove the fixed-target four-Möbius parity residual isolated in G169.

Moreover Route093's certified shell deletion rule explicitly requires complete `a,c` shells with no arithmetic subsector restriction. The `y`-smooth anatomy violates that hypothesis. G176 only certifies its **off-zero** saving; its partial zero mode is not declared small here.

The `d=1` centered atom, fixed/small-`d` states, additive-share endpoints, and global singular-series recombination remain exactly as in Routes089/093.

## Final classification

- **Published SSW squarefree theorem -> full Route089 high-high:** `NO`.
- **Published SSW theorem as a squarefree-modulus average:** `NO` (wrong interpretation of the title).
- **Legal Cauchy use of squarefree support on the direct reciprocal phase:** `NO post-root`, because of the restored `N sqrt(H)` diagonal.
- **SSW after G167 product-modulus completion:** `NO`, because the squarefree variable is the modulus, not the theorem's argument.
- **Derived SSW-smooth reciprocal lemma on a `y`-smooth Möbius anatomy with squarefree reduced modulus:** `YES`, with fixed-g decay `g^(-15/8)` and symmetric exponent `15t/8`.
- **Complete post-BC exponent box:** `NO`.
- **Restricted post-BC anatomy collar:** `YES`, `17/33<t<8/15`, off-zero only under current Route093 bookkeeping.
- **Goldbach closure:** `NO`.
