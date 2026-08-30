# G235 RESULT — hostile independent audit of Route107

Date: 2026-08-30  
Durable child: `goldbach-g235-260830`  
Logical session: `s_b50e1dba571207bb82a86501`

## Verdict

**PASS, with a scope qualification.** Route107's signs, strict endpoints, and analytic dependencies survive independent audit. Its no-free-lunch statement is exact for **full short-divisor completion/recombination**; it does not rule out a genuinely new estimate applied before completion. Goldbach remains **OPEN**.

Put
\[
L=\log N,\quad \ell=\log\log(3N),\quad R=e^{\ell^3},\quad \mathfrak S=\mathfrak S(N),
\]
and `(f\oplus g)(N)=sum_{x+y=N,x,y>=1}f(x)g(y)`. Here `small` means `O_A(NL^{-A})` for every fixed `A`, with spare logarithms when later multiplied by `mathfrak S`.

The certified identities are
\[
A_R=\mu_{\le R}*\log=M_R*\Lambda,\qquad Q_R=\Lambda-A_R,
\]
\[
\mathcal H_R^{(0)}=r_\Lambda-2\Lambda\oplus A_R+A_R\oplus A_R
=r_\Lambda-\mathfrak S N+\mathrm{small},
\]
\[
\mathcal E_R=\sum_{x+y=N,\ y>R}Q_R(x)\mu(y)=C_\mu+\mathrm{small},
\]
and
\[
\mathcal H_R=T_N-\mathfrak S N+\mathrm{small},\qquad
T_N=r_\Lambda+\mathfrak S C_\mu.
\]

The centered sign is important: G228's auxiliary `(A_R-Lambda)\oplus mu` is `-C_mu+small`, while Route102/107 use the opposite coefficient `Q_R=Lambda-A_R`, hence `E_R=+C_mu+small`.

## 1. Exact algebra and endpoints

With `M_R=mu_{<=R}*1` and `log=1*Lambda`, finite Dirichlet convolution gives
\[
M_R*\Lambda=(\mu_{\le R}*1)*\Lambda=\mu_{\le R}*\log=A_R.
\]
Also `mu_{>R}=mu-mu_{<=R}` and `mu*log=Lambda`, so
\[
Q_R=\mu_{>R}*\log=\Lambda-A_R.
\]
The integer divisors are partitioned exactly by `d<=R` and `d>R`, even for noninteger `R`; there is no half-weight endpoint.

Route102 gives `H_R^(0)=Q_R\oplus Q_R`, hence
\[
H_R^{(0)}=r_\Lambda-(\Lambda\oplus A_R)-(A_R\oplus\Lambda)+A_R\oplus A_R.
\]
Additive convolution is commutative, proving the displayed `-2,+1` signs exactly.

## 2. The two Route100 completed ordinary packets

Expanding `A_R`,
\[
(\Lambda\oplus A_R)(N)
=\sum_{c\le R}\mu(c)\sum_{cd<N}\log d\,\Lambda(N-cd).
\]
This is coefficient-for-coefficient the ordinary Route100 low-`c` packet. Its `d=1` logarithmic term is zero. Route100's centered version adds exactly
\[
B_c=\mathfrak S\sum_{c\le R}\mu(c)\Lambda(N-c),
\]
with `|B_c| << mathfrak S R L = small` because `R=N^{o(1)}`. Therefore Route100/G219 implies
\[
\boxed{\Lambda\oplus A_R=\mathfrak S N+\mathrm{small}.}
\]

No proper prime power is silently removed: the progression weight is the literal von Mangoldt function. Prime powers are included in the primitive Bombieri--Vinogradov input; in nonprimitive classes Route100 separately keeps and bounds the possible prime-power support.

Similarly,
\[
(A_R\oplus A_R)(N)
=\sum_{a,c\le R}\mu(a)\mu(c)\sum_{ab+cd=N}\log b\log d,
\]
which is exactly the ordinary Route100 low-low packet. The centered `d=1` face is
\[
B_{ac}=\mathfrak S\sum_{a,c\le R,\ ab+c=N}\mu(a)\mu(c)\log b,
\]
so `|B_ac| << mathfrak S R^2 L = small`. G219's repaired low-low audit (lcm density, target Euler product, mixed sharp Perron kernels, integer endpoints, lattice discrepancy and additive collars) therefore gives
\[
\boxed{A_R\oplus A_R=\mathfrak S N+\mathrm{small}.}
\]

Substitution yields
\[
\boxed{H_R^{(0)}=r_\Lambda-\mathfrak S N+\mathrm{small}.}
\]
Thus a target-scale bound for the fully completed ordinary high-high packet is already a target-scale pointwise binary von-Mangoldt Goldbach asymptotic.

## 3. `A_R oplus mu` and the Murty--Vatwani input

Exactly
\[
(A_R\oplus\mu)(N)
=\sum_{d\le R}\mu(d)\sum_{dt+y=N}\log t\,\mu(y).
\]
This is Route100's low-`a` Möbius progression packet. There is one short modulus `d`; no additional divisor multiplicity occurs.

I independently checked the cached primary source Murty--Vatwani, *A remark on a conjecture of Chowla* (2018), Proposition 3, SHA-256

`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

It gives, for every fixed `A`, some `B(A)` such that
\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{z\le x}
\left|\sum_{n\le z,\ n\equiv a\ (q)}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\]
The maximum is over all residue classes; no coprimality hypothesis is present.

For fixed `d`, Abel summation with `t=(N-y)/d` gives
\[
\left|\sum_{dt+y=N}\log t\,\mu(y)\right|
\le \log(N/d)\max_{z\le N}\left|\sum_{y\le z,\ y\equiv N\ (d)}\mu(y)\right|.
\]
There is no factor `d`. Summing over all `d<=R` invokes the averaged theorem once, rather than multiplying a pointwise estimate by `R`. Since `R<<N^{1/2}L^{-B}` for every fixed `B`, spare logarithms give
\[
\boxed{A_R\oplus\mu=\mathrm{small}.}
\]

## 4. Literal `y>R` centered endpoint

Route102 uses
\[
E_R=\sum_{x+y=N,\ y>R}Q_R(x)\mu(y).
\]
The omitted collar is
\[
C_R=\sum_{x+y=N,\ 1\le y\le R}Q_R(x)\mu(y).
\]
From the divisor definition,
\[
|Q_R(n)|\le\tau(n)L.
\]
Hence
\[
|C_R|\le R L\max_{n\le N}\tau(n)=N^{o(1)}=O_A(NL^{-A}).
\]
This includes `y=1`; the strict sets `y<=R` and `y>R` partition the integer range exactly.

Therefore
\[
E_R=(Q_R\oplus\mu)+\mathrm{small}
=(\Lambda-A_R)\oplus\mu+\mathrm{small}
=C_\mu+\mathrm{small}.
\]
Using Route102's exact `H_R=H_R^(0)+mathfrak S E_R` and taking spare logarithms to absorb `mathfrak S`,
\[
\boxed{H_R=T_N-\mathfrak S N+\mathrm{small}.}
\]

## 5. Exact missing face and dyadic no-escape

Because `M_R(1)=1`,
\[
A_R(n)=\Lambda(n)+\sum_{m\mid n,\ m>1}M_R(m)\Lambda(n/m),
\]
so the Route102 restriction `m>1` is exactly `A_R-Lambda=-Q_R`. The missing term is literally the `m=1` von-Mangoldt face.

Expanding `M_R(m)=sum_{d|m,d<=R}mu(d)` and writing `m=dk`, the target permits every `k>=1` when `d>1`, but at `d=1` it forces `k>=2`. Thus
\[
\boxed{\sum_{kr=t,\ k\ge2}\Lambda(r)=\log t-\Lambda(t).}
\]
For any disjoint dyadic partition `{I_j}` of `k>=2`,
\[
\sum_j\sum_{k\mid t,\ k\in I_j}\Lambda(t/k)=\log t-\Lambda(t)
\]
identically. Adding `k=1` produces the smooth `log` completion but changes the target by exactly `Lambda(t)`; omitting additional dyadic boxes omits part of the target and requires a new estimate to recover it. Rearrangement alone cannot erase the face.

This proves Route107's no-free-lunch statement for **full completion**. It does not exclude a new theorem acting on an incomplete/pre-Cauchy boundary packet before this identity is recombined.

## 6. Independent checker

`outputs/G235/independent_check.py` was written from scratch and does not import the parent checker. Logs are represented exactly as integer vectors in the formal basis `{log p}`, and log-log products as exact quadratic monomials. It checks integer and half-integer cutoffs.

It verifies coefficientwise `A_R=M_R*Lambda`, `Q_R=Lambda-A_R`, all signs in `H_R^(0)`, the direct Route100 low-`c`, low-low and low-`a` packet identifications, the literal `y>R` split, the centered sign, the direct four-variable Route086 high-high ordinary/centered sums, and the dyadic `log-Lambda` identity.

Preserved run:

`G235 independent exact-formal checker: PASS (382 even-N/cutoff cases; t<= 90)`.

Finite checking is corroboration only; the proofs are the exact identities and estimates above.

## Final classification

- `A_R=mu_{<=R}*log=M_R*Lambda`: **EXACT / PROVED**.
- `Q_R=Lambda-A_R`: **EXACT / PROVED**, strict endpoint audited.
- `H_R^(0)` four-term expansion: **EXACT / PROVED**.
- `Lambda oplus A_R=S(N)N+small`: **CERTIFIED**, centered atom negligible, proper prime powers retained.
- `A_R oplus A_R=S(N)N+small`: **CERTIFIED**, centered atom negligible.
- `H_R^(0)=r_Lambda-S(N)N+small`: **PROVED consequence**.
- `A_R oplus mu=small`: **CERTIFIED from primary Möbius-BV + Abel**, no illicit `R` factor.
- low-`y` collar: **PROVED arbitrary-log negligible**.
- `E_R=C_mu+small`: **PROVED**, positive sign.
- `H_R=T_N-S(N)N+small`: **PROVED consequence**.
- dyadic/full completion evades the `m=1` face by bookkeeping alone: **REFUTED**.
- incomplete/pre-Cauchy boundary theorem: **OPEN possibility**.
- Goldbach conjecture: **OPEN**.
