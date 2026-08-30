# G426 TRACE — independent weighted-Möbius BV audit

Date: 2026-08-30  
Durable child: `goldbach-g426-260830`  
Logical session: `s_630cb0d369882a62ef88eb94`  
Run: `r_7e1f60895f4ca17dc857eed8`

## Isolation / scope

Task packet SHA-256: `d7658b1788ff0dbdf7d04a92aaa0c144f8da340818978525cd5ecc6c5e7358db`.  
Protocol SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

G426 is explicitly an independent audit. I did **not** read G413's RESULT/TRACE and did **not** read sibling G425. I used only the task, shared parent synthesis, independently inspected primary/current literature, and my own derivation/checker.

Owned write scope: `outputs/G426/**` only. No Lean/lake. No push.

Shared project context independently read:

- `synthesis/PARENT_ROUTE_166_certified_postroot_QR_reflected_prime_endpoint_import.md`, SHA-256 `a80f4758c6315be6c2cbfad2c2ec60d64f3fb0275656c61ff6290330f995e778`;
- `synthesis/PARENT_ROUTE_176_size_biased_first_high_symmetrization_candidate.md`, SHA-256 `2152659aeebc81c47bf69df9056dc476e0c36ae5f2711c9c84506c08fdf63063`;
- `synthesis/PARENT_ROUTE_177_wave11_unified_live_obstruction_map.md`, SHA-256 `a95383668118bc5c7cdbaf3b0a01306e63d9433b664ce72dcc2ecd90a1d36377`.

Route176 supplies only the shared definition
\[
H_R(n)=\prod_{p\mid n,\ p>R}p,
\qquad b_u(n)=\mu(n)H_R(n)^{-u}.
\]
Route166 fixes the relevant project cutoff
\[
R=\exp((\log\log(3N))^3).
\]

## Primary-source audit

### Timofeev 1988

N. M. Timofeev, *Distribution in the mean of arithmetic functions in short intervals in progressions*, Math. USSR-Izv. 30:2 (1988), 315–335, DOI `10.1070/IM1988v030n02ABEH001013`.

I independently inspected the primary PDF. Its introduction/class definition explicitly includes `mu`; the proof section verifies `mu` belongs to the admissible class; Theorem 1 is a modulus-averaged mean-distribution theorem with maxima over the interval start/end variables. Its long-interval specialization supplies the maximal root-minus-log ordinary-Möbius BV input needed here. The theorem is a discrepancy from a coprime mean, so I separately audited/removes that mean below instead of silently treating it as zero.

### Granville–Shao 2018

Andrew Granville and Xuancheng Shao, *Bombieri–Vinogradov for multiplicative functions*, Compos. Math. 154 (2018), arXiv:1703.06865.

The primary paper states immediately after its classical root-minus-log formulation that the analogous result is known for `f=mu`. I used this only as an independent literature cross-check of the theorem interface, not as a substitute for the exact weighted reduction.

### Mertens input

Ethan S. Lee and Nicol Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141. Its unconditional bounds of the shape
\[
M(x)\ll x\exp(-c\sqrt{\log x})
\]
(and stronger Korobov–Vinogradov variants) are more than enough to remove the coprime mean in the tiny-modulus ranges used here.

## Derivation log

### 1. Exact convolution

Set
\[
a_u(n)=\mu(n)n^{-u}.
\]
Comparing Euler factors gives exactly
\[
b_u=a_u*h_u,
\]
where `h_u` is multiplicative and
\[
h_u(p^j)=-(1-p^{-u})p^{-u(j-1)}\quad(p\le R,j\ge1),
\]
while `h_u(p^j)=0` for `p>R`. Hence `h_u` is supported on `R`-smooth integers and `|h_u(n)|<=1`.

This is the key structural reduction. It preserves all prime powers; no squarefree truncation is hidden in it.

### 2. Ordinary Möbius: reduced to all residues

For one class `a mod q`, put
\[
k=(a,q),\quad q=kr,\quad a=kc,\quad(c,r)=1.
\]
If `k` is nonsquarefree the Möbius sum is zero. If `k` is squarefree and `n=km`, then
\[
\frac{\mu(km)}{\mu(k)}
=\sum_{d\mid m,\ p\mid d\Rightarrow p\mid k}\mu(m/d).
\]
The semigroup divisor `d` is automatically coprime to `r`, and after `m=dv` the final variable is in the reduced class `v=c d^{-1} (mod r)`.

The total reciprocal semigroup mass is
\[
\sum_{d\in\mathcal S(k)}d^{-1}=k/\phi(k),
\]
and after the outer `k` normalization the total `k<=R` cost is only
\[
\sum_{k\le R}1/\phi(k)\ll\log R.
\]
A Rankin split removes the large semigroup divisors with saving
\[
\exp(-c\log Z/\log R)(\log\log N)^{O(1)}.
\]
Therefore the reduced-residue ordinary-Möbius BV input extends to all residue classes `q<=R` without a positive-power loss.

### 3. Coprime mean in Timofeev

Use
\[
\mu(n)1_{(n,q)=1}=\mu*1_{\mathcal S(q)}.
\]
The Mertens bound on the long Möbius factor, multiplied by the reciprocal semigroup mass `q/phi(q)`, makes the coprime mean arbitrary-logarithmically small uniformly for `q<=R`. Thus the theorem-facing discrepancy may be converted to the absolute Möbius progression sum required in G426.

### 4. Abel in `u`

On `Z<n<=T<=2Z`, partial summation gives
\[
\sum \mu(n)n^{-u}
=T^{-u}M(T)+u\int_Z^T M(t)t^{-u-1}\,dt,
\]
so
\[
\max_T|\sum \mu(n)n^{-u}|
\le(1+u\log2)Z^{-u}\max_T|M(T)|.
\]
This is uniform in `u>=0`; no derivative of `H_R` is ever taken.

### 5. Gcd restoration after the low-prime convolution

For fixed convolution divisor `d`, the congruence `dm=a (mod q)` has `g=(d,q)`. If `g|a`, divide by `g`; then `d/g` is invertible modulo `q/g`. Summing over `q<=R` and grouping `g|d` costs at most `tau(d)`.

Consequently the exact arithmetic mass to control is
\[
S_u(D)=\sum_{d\le D}|h_u(d)|\tau(d)d^{u-1}.
\]
Keeping the factor `d^{u-1}` is essential for uniformity in `u`.

### 6. Euler/tau ledger

For `p<=R`,
\[
\sum_{j\ge1}(j+1)|h_u(p^j)|p^{j(u-1)}
=(p^u-1)\frac{2p-1}{(p-1)^2}.
\]
Two ranges suffice:

- `0<=u<=L^{-3}`: since `u log R=o(1)`, the unrestricted Euler product is `O(1)`;
- `u>=L^{-3}`: using `|h_u|<=1`,
  \[
  S_u(D)\ll D^u\log(2D)(1+1/u).
  \]

The apparent `D^u` is exactly canceled by the shorter inner scale in the next step.

### 7. Explicit inner-length threshold

Choose
\[
E_X=\exp\!\left(\frac{\log X}{20(\log\log X)^2}\right),
\qquad D=X/E_X.
\]
For macroscopic `X=N^{xi+o(1)}` and project `R=exp((loglog N)^3)`, every fixed requested logarithmic accuracy satisfies eventually
\[
R\le E_X^{1/4}(\log E_X)^{-B},
\]
with arbitrarily large fixed `B`. Thus all inner scales `Z=X/d>=E_X`, and the secondary square-root scales arising in the nonreduced reduction, stay far inside ordinary Möbius BV.

The main `d<=D` contribution is
\[
\ll (1+u)X^{1-u}L^{-C}S_u(D).
\]
For tiny `u` this is directly `O(XL^{-C})`. For `u>=L^{-3}`, it is
\[
\ll XL^{-C}\log D(1+u)(1+1/u)E_X^{-u}.
\]
Uniformly, the last factor costs at most a fixed power of `L`; asking the ordinary Möbius input for `C=A+10` leaves the desired `L^{-A}`.

### 8. Smooth-number tail

For `d>D`, use only `|h_u|<=1`, `|a_u|<=1`. The tail for one progression is at most
\[
E_X\Psi(2X,R).
\]
After the `q<=R` sum it is `R E_X Psi(2X,R)`.

Rankin with
\[
\sigma=1-\frac1{4(\log\log X)^2}
\]
gives
\[
\Psi(2X,R)\ll
X\exp\!\left(-c\frac{\log X}{(\log\log X)^2}\right).
\]
The Euler-product loss is only `exp(L^{1/4+o(1)})`, negligible against the displayed macroscopic exponential saving. Since `log R=(loglog N)^3`, both `R` and `E_X` are absorbed with arbitrary logarithmic room.

### 9. Endpoint scope

The primary maximal theorem and Abel step naturally prove
\[
\max_{X<Y\le C_0X}
\]
for fixed `C_0>1`. This is exactly the localized macroscopic form used by the parent route. A literal `Y` ranging all the way to `N` while retaining RHS `X L^{-A}` is not the same statement; long intervals must be dyadically subdivided and bounded at their own scales. RESULT records this explicitly.

## Finite checker

Created `outputs/G426/weighted_mobius_convolution_check.py`.

It checks:

1. the exact convolution numerically for `n<=500` and representative `u`;
2. the nonreduced semigroup identity;
3. the exact local `tau` Euler formula;
4. `|h_u(p^j)|<=1`.

Recorded run:

```text
max exact-convolution numerical error: 2.220446049250313e-16
nonreduced semigroup identity: passed
tau-weight Euler local identity: passed
|h_u| <= 1 local bound: passed
```

Checker SHA-256 at creation: `624e1d70c6cf9932ea2fdbd9fde0e413be3c2bbca4cfd87e43f6de6039722786`.

## Mathematical conclusion

For every fixed `A,xi_0>0` and fixed dilation `C_0>1`, uniformly in `u>=0` and macroscopic scales `X>=N^{xi_0-o(1)}`,
\[
\sum_{q\le R}\max_{a\bmod q}\max_{X<Y\le C_0X}
\left|\sum_{X<n\le Y\atop n\equiv a(q)}\mu(n)H_R(n)^{-u}\right|
\ll X(\log N)^{-A}.
\]

Thus the weighted-BV sublemma needed by Route176 is independently confirmed. This does not by itself certify the complete Route176 insertion; the separate hostile replay remains logically distinct. Goldbach remains OPEN.

## Finalization record

RESULT.md was frozen read-only before durable completion.

Frozen RESULT SHA-256:
`78a8d7d1cfe9eeab0bd1a0da8f2583cb9c752e53f543942edf7940f5ee67a0f7`

Checker SHA-256:
`624e1d70c6cf9932ea2fdbd9fde0e413be3c2bbca4cfd87e43f6de6039722786`

Pre-completion checker rerun passed all four checks. The owned directory contains only `RESULT.md`, `TRACE.md`, and `weighted_mobius_convolution_check.py`. RESULT will not be modified after this freeze. Spawn-fence check returned `[]` (no outstanding spawned children). Durable completion then returned status `completed` with completion reference `sha256:78a8d7d1cfe9eeab0bd1a0da8f2583cb9c752e53f543942edf7940f5ee67a0f7`, generation 0, protocol revision 1, legacy state `COMPLETED`.
