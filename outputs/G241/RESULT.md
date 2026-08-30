# G241 RESULT — hostile audit of G236 beta-sieve/Möbius-BV centered nonboundary closure

Date: 2026-08-30  
Durable child: `goldbach-g241-260830`  
Logical session: `s_3fb57cd4bb1c2ec05cce858e`

## Verdict

**PASS WITH ONE REQUIRED REGROUPING REPAIR.** The two substantive G236 estimates survive hostile audit:

1. the complete one-small-prime nonboundary class is, for every fixed `A>0`,
   \[
   \boxed{
   \sum_{\substack{x+y=N\\x=\ell_0^e u,\ \ell_0\le R,\ P^-(u)>R,\ u>1}}
   Q_R(x)\nu_R(y)
   \ll_A N(\log N)^{-A};
   }
   \tag{G241.1}
   \]
2. the rough logarithmic packet is likewise arbitrary-logarithmically negligible:
   \[
   \boxed{
   \sum_{x+y=N}\rho_R(x)(\log x)\nu_R(y)
   \ll_A N(\log N)^{-A}.
   }
   \tag{G241.2}
   \]

Here
\[
L=\log N,\qquad \ell=\log\log(3N),\qquad R=e^{\ell^3},
\]
\[
\rho_R(n)=1_{P^-(n)>R},\qquad
\nu_R(n)=\mu(n)1_{s_R(n)\le R}.
\]
On the one-small-prime class, Route108/G233 gives exactly `Q_R(\ell_0^e u)=-\log\ell_0` for `u>1`.

The beta-sieve source transfer that looked most dangerous is in fact valid, after spelling out its normalization and the exact treatment of the primes `2,3`. The Murty--Vatwani theorem really is maximal in the endpoint and over **all** residue classes, so nonprimitive progressions are legal. The parameter corridor also survives for each actual inner length.

The one genuine proof defect is in G236.32--G236.34: the quantity called `c_A(t)` groups all `(q,d)` with the same actual modulus `A=qd/(qd,t)`, but different values of `g=(qd,t)` have different physical endpoints. Thus those terms are not literally one Möbius progression multiplied by one coefficient `c_A(t)`. This is repaired by grouping by `(A,g)` instead. The same prime-power/squarefree enumeration proves
\[
\sum_{g\mid t}|c_{A,g}(t)|\ll L\tau(t),
\]
so the Murty--Vatwani aggregation and every final logarithmic budget are unchanged. An independent finite checker under `outputs/G241/` confirms the endpoint variation, the overlap case where the prime-power base also lies in `d`, and exact direct equality after `(A,g)` regrouping.

Consequently Route116 may safely promote the estimates (116.1) and (116.2), but should phrase the modulus grouping with this repair. The surviving rough class is still
\[
(\Lambda\oplus\nu_R)(N)+O_A(NL^{-A}),
\]
and **nothing in G241 estimates `(\Lambda\oplus\nu_R)(N)` itself**. Goldbach remains **OPEN**.

---

## 1. Exact primary beta-sieve statement and source-faithful transfer

The exact primary source used by G236 is Lasse Grimmelt--Joni Teräväinen, *The exceptional set in Goldbach's problem with two Chen primes*, cached as

`outputs/G155/sources/gt2026/main.tex`

with SHA-256

`0571022706107A8FAD40FF890E9B6F9315FB17530FB522F07EB7523157684C81`.

Its Definition of the pre-sieves (lines 362--368 in the cached source) fixes beta `\beta=200`, handles `2,3` directly, and for the primes `5\le p<P` uses
\[
\lambda^{\pm}(d)=\mu(d)
1_{d\mid\prod_{5\le p<P}p}
1_{d\in\mathcal D^{\pm}}.
\]
The same source explicitly treats these as bounded coefficients supported on `P`-smooth integers at the stated sieve level `d\le D` (see also its line 1151).

Its fundamental-lemma Lemma (cached lines 1553--1578) states, with
\[
s=\frac{\log D}{\log P}>\beta+2,
\]
that for either normalized lower or upper pre-sieve `f`,
\[
|f(n)-r_P(n)|
\le
\prod_{p<P}(1-p^{-1})^{-1}\tau(n)^2
\sum_{r>(s-\beta-1)/2}4^{-r}1_{(n,\mathcal P_r)=1}.
\tag{1.1}
\]
This is an **absolute pointwise defect**, not merely an upper/lower average fundamental lemma.

To match `\rho_R`, choose a real cutoff `P=P_R` so that the primes `<P` are exactly the primes `\le R`. For large `R` one may take `P` between `R` and the next prime; in any case `\log P\asymp\log R`. Multiplying (1.1) by the normalizing Mertens product gives
\[
\left|
1_{(n,6)=1}\sum_{d\mid n}\lambda^{\pm}(d)
-1_{P^-(n)>R}
\right|
\le
\tau(n)^2
\sum_{r>(s-\beta-1)/2}4^{-r}.
\tag{1.2}
\]
Hence
\[
\boxed{
|W(n)-\rho_R(n)|
\ll_\beta \tau(n)^2 e^{-c_\beta s}
=\tau(n)^2\exp\!\left(-c\frac{\log D}{\log R}\right).
}
\tag{1.3}
\]

The factor `1_{(n,6)=1}` can itself be written as
\[
1_{(n,6)=1}=\sum_{a\mid 6,\ a\mid n}\mu(a).
\]
Since the beta-sieve divisors use only primes `\ge5`, this absorbs `2,3` into one divisor sum with unique factorization `e=ad`, coefficients still of modulus at most `1`, squarefree support on primes `\le R`, and `e\le 6D`. Thus the G236 form
\[
W_D(n)=\sum_{e\mid n}\widetilde\lambda_e,
\qquad |\widetilde\lambda_e|\le1,
\qquad e\ll D,
\tag{1.4}
\]
is source-faithful. The fixed factor `6` is harmless and must simply be included when choosing the constant in the level.

At the G236 parameters,
\[
\frac{\log D}{\log R}
=\left(\frac38+o(1)\right)\frac{L}{\ell^3}\to\infty,
\tag{1.5}
\]
so `s>202` for sufficiently large `N` and the geometric tail in (1.3) is
\[
E_\beta:=\exp(-cL/\ell^3),
\tag{1.6}
\]
which beats every fixed power of `L^{-1}` even after all subpower losses below.

**Conclusion:** the pointwise approximation challenged in G241 is valid after the exact normalization/support statement above. It is not a heuristic use of the ordinary linear-sieve main functions `f(s),F(s)` and is not at the parity endpoint `s=2`.

---

## 2. Murty--Vatwani Proposition 3: exact hypotheses

The cached primary PDF

`literature/murty_vatwani_chowla.pdf`

has SHA-256

`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

Journal p.115 / PDF p.5 states Proposition 3 (Siebert--Wolke): for every fixed `C>0` there exists `B=B(C)>0` such that
\[
\boxed{
\sum_{q\le X^{1/2}/(\log X)^B}
\max_{a\bmod q}\max_{Y\le X}
\left|
\sum_{\substack{m\le Y\\m\equiv a\pmod q}}\mu(m)
\right|
\ll_C \frac{X}{(\log X)^C}.
}
\tag{2.1}
\]
The source has both maxima that G236 needs:

- `a` ranges over **all** residue classes modulo `q`, so `(a,q)>1` is allowed;
- `Y` is maximized up to `X`, so the varying physical endpoints arising after the gcd reduction are legal.

No reduction to primitive residues is used anywhere in the repaired proof.

---

## 3. Parameter corridor for every actual inner length

Let
\[
H=N^{1/8},\qquad Q=N^{1/16}.
\]
After fixing the desired final exponent `A`, choose a large Murty--Vatwani saving exponent `C=C(A)` and its corresponding `B(C)`. Choose
\[
D_0=c_0\frac{N^{3/8}}{R^{1/2}L^{B_*}},
\qquad B_*>B(C),
\tag{3.1}
\]
with a sufficiently small fixed `c_0` to absorb the factor `6` from the exact treatment of `2,3`. The effective divisor support is `d\le 6D_0\asymp D_0`; this is the precise meaning of G236's `D=N^{3/8}/(R^{1/2}L^B)` “up to a fixed factor”.

For fixed
\[
s\le R,\qquad h\le H,
\]
put
\[
t=sh,\qquad X_t=\frac Nt.
\]
Then
\[
X_t\ge \frac{N^{7/8}}R,
\qquad
X_t^{1/2}\ge \frac{N^{7/16}}{R^{1/2}}.
\tag{3.2}
\]

### One-small-prime class

After the beta expansion the equation is
\[
qd\,k+t\,m=N,
\qquad q=\ell_0^e\le Q.
\tag{3.3}
\]
Set
\[
g=(qd,t),\qquad A=\frac{qd}{g}.
\]
The actual Möbius modulus is exactly `A`, and
\[
A\le qd\le 6QD_0
\ll \frac{N^{7/16}}{R^{1/2}L^{B_*}}
\le \frac{X_t^{1/2}}{(\log X_t)^{B(C)}}
\tag{3.4}
\]
for sufficiently large `N`. Here `\log X_t\asymp L` uniformly because `t\le RH=N^{1/8+o(1)}`.

After dividing by `g`,
\[
A k+\frac tg m=\frac Ng,
\qquad (A,t/g)=1.
\tag{3.5}
\]
If `g\nmid N` there are no solutions. Otherwise `m` lies in one (possibly nonprimitive) residue class modulo `A`, with endpoint at most `X_t`. Hence (2.1) applies at the **correct inner scale `X_t`**, not merely at the global scale `N`.

### Rough logarithmic packet

The equation is
\[
dk+t m=N,
\tag{3.6}
\]
so the actual modulus is
\[
A=\frac d{(d,t)}\le 6D_0,
\tag{3.7}
\]
which has even more room inside the same `X_t`-dependent BV range.

Thus the corridor challenged in G241 survives for every actual modulus and its own inner length.

---

## 4. Prime-power/squarefree multiplicities and the required grouping repair

This is the only place where G236 needs a genuine proof repair.

For the one-small-prime main term fix `t=sh`. For a pair `(q,d)` write
\[
z=qd,\qquad g=(z,t),\qquad A=z/g.
\]
G236 defined one coefficient `c_A(t)` by summing over all pairs with the same `A`. That is too coarse because the endpoint
\[
Y_{A,g}=\frac{N-Ag}{t}
\tag{4.1}
\]
depends on `g`. Therefore terms with the same `A` but different `g` are not literally one progression sum multiplied by one coefficient.

The correct grouping is
\[
\boxed{
c_{A,g}(t):=
\sum_{\substack{q=\ell^e,\ d\\qd=Ag\\(Ag,t)=g}}
(\log\ell)\widetilde\lambda_d.
}
\tag{4.2}
\]
For fixed `(A,g)`, the product `z=Ag` is fixed, so the residue and endpoint are the same for every decomposition `z=qd`.

Now enumerate the decompositions exactly. Let `q=p^e`, and recall that `d` is squarefree.

- For each prime `r\ne p`, `v_r(z)=v_r(d)` must be `0` or `1`.
- If `a=v_p(z)`, then `v_p(d)` is `0` or `1`, hence
  \[
  e=a\quad\text{or}\quad e=a-1.
  \]
  Thus there are at most **two** choices of `e` for each possible base prime `p\mid z`.
- The second choice is exactly the overlap case `p\mid d`; it is not omitted.

Therefore, using `|\widetilde\lambda_d|\le1`,
\[
|c_{A,g}(t)|
\le 2\sum_{p\mid Ag}\log p
\le 2\log(Ag)
\ll L.
\tag{4.3}
\]
Summing over the possible gcds gives the stronger total-variation bound
\[
\boxed{
\sum_{g\mid t}|c_{A,g}(t)|\ll L\tau(t).
}
\tag{4.4}
\]
This is exactly the quantity needed before applying the maximal theorem. Hence, with
\[
E(A;X_t):=
\max_{a\bmod A}\max_{Y\le X_t}
\left|\sum_{m\le Y,\ m\equiv a(A)}\mu(m)\right|,
\]
we have
\[
\sum_A\sum_{g\mid t}|c_{A,g}(t)|E(A;X_t)
\ll L\tau(t)\sum_A E(A;X_t)
\ll L\tau(t)\frac{X_t}{L^C}.
\tag{4.5}
\]

The independent checker `outputs/G241/audit_check.py` found an explicit same-`A` endpoint-variation witness at `t=6,A=5`: products `z=5,10,15,30` give `g=1,2,3,6` and distinct endpoints. It also verifies the overlap `z=12`, base `p=2`, with both decompositions `(q,d)=(2,6)` and `(4,3)`, and compares the direct toy main sum with the repaired `(A,g)` regrouping exactly.

Thus the original symbol `c_A(t)` should not be used as if it multiplies one common endpoint sum. The repaired estimate is quantitatively identical.

---

## 5. Complete ledger for the one-small-prime class

Write
\[
\mathcal C_1(N)
=-\sum_{\ell_0\le R}\log\ell_0
\sum_{e\ge1}\sum_{u>1}
\rho_R(u)\nu_R(N-\ell_0^e u).
\tag{5.1}
\]

### 5.1 Large prime powers `q>Q`

Using `|\nu_R|\le1` and `u\le N/q`,
\[
|\mathcal C_1(q>Q)|
\le N\sum_{p\le R}(\log p)
\sum_{e:p^e>Q}p^{-e}.
\]
The geometric tail is `\ll Q^{-1}`, hence
\[
\boxed{
\mathcal C_1(q>Q)
\ll \frac{NR\log R}{Q}
=N^{15/16+o(1)}
=O_A(NL^{-A}).
}
\tag{5.2}
\]

### 5.2 Smooth-divisor truncation in `\nu_R`

From Route082/G153,
\[
a_R=h_R*\mu,
\]
and restricting the smooth divisor to `h\le H` gives
\[
\sum_{h>H,\ P^+(h)\le R}\frac1h
\ll \log R\,e^{-cL/\ell^3}.
\tag{5.3}
\]
Convolution with `b_R(s)=\mu(s)1_{s\le R}` costs `\sum_{s\le R}s^{-1}\ll\log R`, so
\[
\boxed{
\|\nu_R-\nu_{R,H}\|_{\ell^1([1,N])}
\ll N(\log R)^2E_\beta.
}
\tag{5.4}
\]
The total weight of the small prime powers is
\[
\sum_{\substack{q=p^e\le Q\\p\le R}}\log p
\le \pi(R)\log Q
\ll RL=N^{o(1)}.
\tag{5.5}
\]
Thus the total truncation error remains `O_A(NL^{-A})`.

### 5.3 Beta-sieve replacement

The truncated partner has the pointwise divisor bound
\[
|\nu_{R,H}(n)|\le\tau(n)^2.
\tag{5.6}
\]
Using (1.3), for each fixed `q`, the beta replacement error is bounded by
\[
E_\beta
\sum_u\tau(u)^2\tau(N-qu)^2.
\]
Cauchy and a fixed fourth-divisor moment give, crudely,
\[
\sum_u\tau(u)^2\tau(N-qu)^2
\ll N L^{C_\tau}.
\tag{5.7}
\]
After the prime-power weight (5.5), this is
\[
N L^{C_\tau}N^{o(1)}e^{-cL/\ell^3}
=O_A(NL^{-A}).
\tag{5.8}
\]
No bound `|\nu_{R,H}|\le1` is used.

### 5.4 The endpoint `u=1`

The exact Route108 coefficient is zero at `u=1`, whereas the beta-expanded main term would otherwise include it. Its removal costs at most the weight (5.5), namely `N^{o(1)}`, hence is harmless.

### 5.5 BV main term and reciprocal aggregation

For each `t=sh`, the repaired grouping and (2.1) give
\[
\ll L\tau(t)\frac{N/t}{L^C}.
\tag{5.9}
\]
Now
\[
\sum_{s\le R}\frac{|\mu(s)|\tau(s)}s
\le\prod_{p\le R}(1+2/p)
\ll(\log R)^2,
\tag{5.10}
\]
while
\[
\sum_{P^+(h)\le R}\frac{\tau(h)}h
=\prod_{p\le R}(1-p^{-1})^{-2}
\ll(\log R)^2.
\tag{5.11}
\]
Therefore the complete main term is
\[
\boxed{
\ll N\frac{(\log R)^4}{L^{C-1}}
=N\frac{\ell^{12}}{L^{C-1}}.
}
\tag{5.12}
\]
Choosing `C` with fixed spare powers relative to the requested `A` proves (G241.1).

No hidden factor `R`, `Q`, number of smooth divisors, or number of prime powers survives the main-term aggregation.

---

## 6. Rough logarithmic completion

Set
\[
\mathcal J_R(N)=
\sum_{x+y=N}\rho_R(x)(\log x)\nu_R(y).
\tag{6.1}
\]
The same partner truncation costs an extra factor at most `L`:
\[
\ll NL(\log R)^2E_\beta=O_A(NL^{-A}).
\tag{6.2}
\]
The same beta replacement similarly gains only one factor `L` over (5.8), still swallowed by `E_\beta`.

The main term is
\[
\sum_{s,h,d}\mu(s)\widetilde\lambda_d
\sum_{dk+shm=N}\mu(m)\log(dk).
\tag{6.3}
\]
Fix `t=sh`, put `g=(d,t)`, `A=d/g`. For fixed `(A,g)`, `d=Ag` is unique; hence there is no prime-power multiplicity here. Different `g` again produce different endpoints, so one should keep `(A,g)` until after applying the endpoint maximum. There are at most `\tau(t)` possible `g`.

On the progression,
\[
\log(dk)=\log(N-tm).
\]
Its supremum plus total variation over the physical interval is `O(L)`. Abel summation therefore bounds each weighted Möbius progression by `O(L)E(A;X_t)`. Hence the fixed-`t` contribution is
\[
\ll L\tau(t)\frac{N/t}{L^C},
\tag{6.4}
\]
and the same Euler products (5.10)--(5.11) give
\[
\boxed{
\mathcal J_R(N)
\ll N\frac{(\log R)^4}{L^{C-1}}
+O_A(NL^{-A})
=O_A(NL^{-A}).
}
\tag{6.5}
\]
Thus G236's rough logarithmic completion survives the hostile audit.

---

## 7. Replacing `\rho_R\Lambda` by `\Lambda` and proper prime powers

Because `\Lambda` is supported on prime powers,
\[
\rho_R(n)\Lambda(n)\ne\Lambda(n)
\]
only when `n=p^k` with base prime `p\le R`. Their total von-Mangoldt mass through `N` is bounded by
\[
\sum_{p\le R}\sum_{k:p^k\le N}\log p
\le \sum_{p\le R}L
\ll RL=N^{o(1)}.
\tag{7.1}
\]
Since `|\nu_R|\le1`, this is also the correlation error. In particular, for every fixed `A`,
\[
RL=O_A(NL^{-A}).
\tag{7.2}
\]
Therefore
\[
\sum_{x+y=N}\rho_R(x)\Lambda(x)\nu_R(y)
=(\Lambda\oplus\nu_R)(N)+O_A(NL^{-A}).
\tag{7.3}
\]
Combining with Section 6,
\[
\boxed{
\sum_{x+y=N}\rho_R(x)(\Lambda(x)-\log x)\nu_R(y)
=(\Lambda\oplus\nu_R)(N)+O_A(NL^{-A}).
}
\tag{7.4}
\]

To pass from `\Lambda` to genuine primes, the proper prime powers `p^k`, `k\ge2`, contribute at most the crude bound
\[
O(N^{1/2}L^2)=o(N/L).
\tag{7.5}
\]
Thus, at the theorem-facing `N/L` scale, the surviving face is
\[
\sum_{p<N}(\log p)\nu_R(N-p).
\tag{7.6}
\]
No prime power has been silently discarded.

---

## 8. What remains open

Nothing in the beta-sieve/Möbius-BV argument estimates
\[
(\Lambda\oplus\nu_R)(N)
=\sum_{x+y=N}\Lambda(x)\nu_R(y).
\tag{8.1}
\]
After the harmless `h\le H` truncation of the partner, this contains the reflected affine sums
\[
\sum_m\mu(m)\Lambda(N-qm),
\qquad q=sh\le RH=N^{1/8+o(1)}.
\tag{8.2}
\]
Murty--Vatwani controls unweighted Möbius sums in a residue class; ordinary prime BV controls primes in progressions. Neither theorem supplies a fixed-target estimate for (8.2).

A sufficient missing theorem remains, for example,
\[
\sum_m\mu(m)\Lambda(N-qm)
\ll_A \frac{N}{qL^A}
\tag{8.3}
\]
uniformly in the required `q` family, or directly
\[
(\Lambda\oplus\nu_R)(N)=o(N/L).
\tag{8.4}
\]
G241 does not assume either statement.

---

## 9. Final classification

| item | G241 hostile verdict |
|---|---|
| Grimmelt--Teräväinen pointwise beta-sieve defect | **VALID**, after exact normalization and `2,3` treatment |
| divisor coefficients bounded and supported at level `O(D)` | **VALID**, effective support `\le6D` after absorbing `2,3` |
| beta depth at current `R,D` | **VALID**, `s\asymp L/\ell^3\to\infty` |
| use as absolute approximation against signed partner | **VALID** |
| Murty--Vatwani includes nonprimitive residues | **YES, source has max over all `a mod q`** |
| Murty--Vatwani includes maximal endpoint | **YES** |
| every actual modulus lies in BV range for its own `X=N/(sh)` | **YES**, with fixed prefactor/spare `L` powers in `D` |
| G236's literal grouping by `c_A(t)` alone | **NOT LITERALLY VALID** because endpoints vary with `g=(qd,t)` |
| repaired `(A,g)` grouping | **VALID** with same `L\tau(t)` budget |
| overlap of prime-power base with squarefree `d` | **HANDLED**, gives the second possible exponent choice |
| large prime powers `q>Q` | **ARBITRARY-LOG NEGLIGIBLE** |
| `u=1` | **EXPLICITLY NEGLIGIBLE / coefficient endpoint respected** |
| smooth `h>H` tail | **ARBITRARY-LOG NEGLIGIBLE** |
| divisor moments in beta error | **SUFFICIENT**, fixed fourth moment plus exponential beta defect |
| one-small-prime nonboundary class | **PROVED after repair**, `O_A(NL^{-A})` |
| rough logarithmic packet | **PROVED after repair**, `O_A(NL^{-A})` |
| `\rho_R\Lambda\to\Lambda` | **VALID**, small-base prime powers cost `RL=N^{o(1)}` |
| proper prime powers in the surviving `\Lambda` face | **`o(N/L)`** |
| `(\Lambda\oplus\nu_R)(N)` | **OPEN / NOT ESTIMATED** |
| Goldbach conjecture | **OPEN** |

## Parent-safe theorem statement

> Let `R=exp((loglog(3N))^3)`, `\nu_R(n)=\mu(n)1_{s_R(n)\le R}` and `\rho_R(n)=1_{P^-(n)>R}`. For every fixed `A>0` and sufficiently large `N`, the entire Route108 nonboundary class with exactly one distinct small prime satisfies
> \[
> \sum_{x+y=N,\ x=\ell^e u,\ \ell\le R,\ P^-(u)>R,\ u>1}Q_R(x)\nu_R(y)
> \ll_A N(\log N)^{-A},
> \]
> and the rough logarithmic packet satisfies
> \[
> \sum_{x+y=N}\rho_R(x)(\log x)\nu_R(y)
> \ll_A N(\log N)^{-A}.
> \]
> A source-faithful proof uses the Grimmelt--Teräväinen beta-sieve pointwise fundamental lemma with beta `200`, after undoing its normalization and handling `2,3` exactly, followed by the all-residue/maximal-endpoint Möbius Bombieri--Vinogradov theorem of Siebert--Wolke as quoted in Murty--Vatwani Proposition 3. The correct main-term regrouping is by the actual modulus **and gcd**, `(A,g)` with `A=qd/g`, `g=(qd,sh)`; for fixed `A`, the total coefficient variation over `g` is `O(L\tau(sh))`. Reciprocal aggregation over `s,h` costs `O((\log R)^4)`, while all truncation, beta-defect, large-prime-power, and endpoint errors are arbitrary-log negligible. Consequently the rough `Q_R` class equals `(\Lambda\oplus\nu_R)(N)+O_A(NL^{-A})`; the latter fixed-target prime--Möbius selector correlation remains open.

No Lean/lake command was used. No push was performed. All persistent G241 writes are under `outputs/G241/`.
