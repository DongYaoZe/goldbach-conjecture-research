# G425 TRACE — blind hostile end-to-end audit of size-biased first-high collapse

Date: 2026-08-30
Durable child: `goldbach-g425-260830`
Logical session: `s_5f517b6da7b84a5b78f229c8`

## 0. Blind/source discipline

Task fence: before freezing `PROVISIONAL.md`, do **not** read `outputs/G413/*` or any synthesis derived from G413. This fence was obeyed in the independent phase. The only project mathematics read before provisional freeze was exactly the task-permitted material:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G425.md`;
- Routes 102, 106, 107, 111, 166;
- `outputs/G410/RESULT.md`, `outputs/G412/RESULT.md`;
- Murty–Vatwani / Siebert–Wolke primary Möbius-BV statement;
- Bettin–Chandee primary theorem source copy.

No Lean/lake command and no push/reset/clean operation was used.

Blind-phase hashes:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- task G425: `1ca7e2a6c56b1741b9188e177516c31dd18ef798011379b46fe9945b2bd48036`;
- Route102: `912c325a9e33186f21c328a507fd771755e53af23ededa3a20fcbb2112002aab`;
- Route106: `81c3a9c53f595003f64712d7792d07bfa390f88c3c745a328d43629e51a3c8b0`;
- Route107: `babd84228c18aa7a5074b7babb2145b232e8f5dedc939b159db82fc4763909aa`;
- Route111: `fd13a3e30755e0222c2b477323a76a60b358bceda04ff275ae018334fa1e85ea`;
- Route166: `a80f4758c6315be6c2cbfad2c2ec60d64f3fb0275656c61ff6290330f995e778`;
- G410 RESULT: `bfd4ea48fba8a08663f5e66ce05b83e420e09bb79fdb8d16b6ab02adcda8c305`;
- G412 RESULT: `56a166bafb0052b78d3067df6315a0cd82825068967ac5b5ab7c31343e6b6756`;
- Murty–Vatwani PDF: `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`;
- Siebert–Wolke p.328 image: `b49dd4a63e6d3764572109f08b8b9a9bcc95459f09fe4d7e5b5ed06642d9c134`;
- Bettin–Chandee primary TeX copy: `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.

Pre-write baseline: `outputs/G425` was absent and scope-restricted Git status was empty.

## 1. Plain Möbius recursion and the exact first-high collapse

On squarefree `z>1`, the prime-divisor identity is

\[
\mu(z)=-\sum_{q\mid z\atop q\text{ prime}}
\frac{\log q}{\log z}\mu(z/q),
\tag{T1}
\]

because `sum_{q|z} log q=log z` and `mu(z/q)=-mu(z)`.

The coefficients `log q/log z` are transition probabilities. If the recursion is iterated, an ordered path is a size-biased ordering of the prime divisors, with weight equal to the product of the successive transition probabilities.

Fix `R` and split the prime divisors of squarefree `y` into low primes `q<=R` and high primes `s>R`. Define

\[
H_R(y):=\prod_{p\mid y,\ p>R}p,
\qquad H_R(y)=1\text{ if there is no high prime}.
\tag{T2}
\]

For a fixed high divisor `s|y`, let `F(L,H;s)` be the total path weight of all recursion paths whose primes before `s` are low and whose first selected high prime is `s`. If

\[
W_L=\sum_{q\in L}\log q,
\qquad W_H=\sum_{h\in H}\log h,
\qquad W=W_L+W_H,
\]

then the recursion gives

\[
F(L,H;s)=\frac{\log s}{W}
+\sum_{q\in L}\frac{\log q}{W}F(L\setminus\{q\},H;s).
\]

Inductively inserting `F=log s/W_H` on the smaller low set gives

\[
\boxed{F(L,H;s)=\frac{\log s}{W_H}
=\frac{\log s}{\log H_R(y)}.}
\tag{T3}
\]

Thus **every ordered low prefix cancels from the theorem-facing coefficient**. Equivalently, for squarefree `y` with at least one high prime,

\[
\boxed{
\mu(y)=-\sum_{s\mid y\atop s>R,\ s\text{ prime}}
\frac{\log s}{\log H_R(y)}\mu(y/s).
}
\tag{T4}
\]

Indeed each `mu(y/s)=-mu(y)` and the weights sum to one.

An exact all-integer version, safe on nonsquarefree `y`, is

\[
\boxed{
\mu(y)=\mu(y)1_{H_R(y)=1}
-\mu^2(y)1_{H_R(y)>1}
\sum_{s\mid y\atop s>R,\ s\text{ prime}}
\frac{\log s}{\log H_R(y)}\mu(y/s).
}
\tag{T5}
\]

The first term is the **true all-low remainder**: squarefree `R`-smooth integers (including `y=1`). There is no finite-depth artifact and no omitted early terminal.

Finite diagnostic: for `R in {3,5,7,10,17}` and squarefree `2<=y<2000`, 5,950 high-containing cases were checked. Direct (T4) and the explicit ordered-recursion path sum agreed to floating error below `2.3e-16`. Strict `p<=R` versus `p>R` partition was also checked for integer and noninteger cutoffs.

## 2. Route166 local sign after collapse

Route166 starts on a post-root cell with

\[
x=pt,\quad p>\sqrt N,\quad t=db,
\]

and exact

\[
Q_R(pt)=-\sum_{d\mid t,\ d\le R}\mu(d)\log(pb).
\tag{T6}
\]

On the high-containing reflected squarefree share, put `y=s\ell`, `s>R`. Multiplying the two minus signs from (T6) and (T4) gives the local equation

\[
\boxed{dpb+s\ell=N}
\tag{T7}
\]

with coefficient

\[
\boxed{
\mu(d)\mu(\ell)\log(pb)
\frac{\log s}{\log(sH_R(\ell))},
}
\tag{T8}
\]

subject to `ell` squarefree and `s\nmid ell`. The sign agrees with the Route166 prime-peel coefficient. Crucially, no low-prefix product `c` remains.

## 3. Scalar integral separation and the u-family

For `s>R`,

\[
\boxed{
\frac{\log s}{\log(sH_R(\ell))}
=\int_0^\infty (\log s)s^{-u}H_R(\ell)^{-u}\,du.
}
\tag{T9}
\]

Define

\[
\boxed{b_u(n):=\mu(n)H_R(n)^{-u}.}
\tag{T10}
\]

Then the high component is an exact integral of Route166-shaped fixed-`u` sums with prime coefficient `(log s)s^{-u}` and residual coefficient `b_u(ell)`.

There is no continuum-family loss. On a dyadic `s~S`,

\[
s^{-u}\le S^{-u},
\qquad
\int_0^\infty S^{-u}\,du=\frac1{\log S}.
\tag{T11}
\]

Even if a smooth partial-summation step costs a fixed polynomial `(1+u)^C`,

\[
\int_0^\infty (1+u)^CS^{-u}\,du\ll_C(\log S)^{-1}
\tag{T12}
\]

for `S>=R` and large `N`. Thus the `u` integral is smaller than one dyadic logarithmic factor, not a hidden mass.

## 4. Weighted Möbius AP theorem derived from plain Möbius-BV

This is the main theorem-interface check. It is **not assumed**.

Let

\[
a_u(n):=\mu(n)n^{-u}.
\]

For every progression, partial summation gives

\[
\left|\sum_{n\le Y\atop n\equiv r(q)}a_u(n)\right|
\le
\max_{T\le Y}
\left|\sum_{n\le T\atop n\equiv r(q)}\mu(n)\right|,
\tag{T13}
\]

uniformly for every `u>=0`, since

\[
Y^{-u}+u\int_1^Yt^{-u-1}dt=1.
\]

Now factor

\[
\boxed{b_u=c_u*a_u,}
\tag{T14}
\]

where `c_u` is multiplicative, supported on `R`-smooth numbers, and for `p<=R`

\[
c_u(1)=1,
\qquad
\boxed{c_u(p^k)=-(1-p^{-u})p^{-(k-1)u}\quad(k\ge1),}
\tag{T15}
\]

while `c_u(p^k)=0` for `p>R`, `k>=1`. This follows locally from

\[
\frac{1-z}{1-p^{-u}z}
=1-\sum_{k\ge1}(1-p^{-u})p^{-(k-1)u}z^k.
\]

Finite diagnostics checked (T14) for `n<1000`, `R in {3,7,17}`, and `u in {0,.01,.1,1,3}` to error below `4e-16`.

Uniform Euler bounds are

\[
\sum_d\frac{|c_u(d)|\tau(d)}d\ll (\log R)^{C_1},
\tag{T16}
\]

and, with `eta=1/(2 log R)`,

\[
\sum_d\frac{|c_u(d)|d^\eta}d\ll(\log R)^{C_2},
\tag{T17}
\]

because each local factor is `1+O(1/p)` uniformly in `u>=0`.

Let `X>=N^kappa` for fixed `kappa>0` and let `Q_0<=R^C`. For a convolution term `n=dm` in one residue class modulo `q`, put `g=(d,q)`. If `g` does not divide the target residue there is no solution. Otherwise `m` lies in one (possibly nonprimitive) residue modulo

\[
q'=q/g.
\]

For `d<=X^(1/2)`, `Q_0=N^{o(1)}` lies well inside the Murty–Vatwani/Siebert–Wolke range for the scale `X/d`. Parameterizing `q=gq'` and dropping coprimality only enlarges the family by at most `tau(d)`. Proposition 3 / Siebert–Wolke Corollary 1 plus (T13) gives, for any requested `K`,

\[
\sum_{q\le Q_0}\max_r\max_{Y\le X}
|\text{the fixed-d inner sum}|
\ll_K
\tau(d)\frac{X/d}{(\log X)^K}.
\tag{T18}
\]

Summing `d<=X^(1/2)` using (T16) costs only a power of `log R`.

For `d>X^(1/2)`, trivial counting and Rankin with (T17) give

\[
Q_0X\sum_{d>X^{1/2}}\frac{|c_u(d)|}{d}
\ll
XQ_0(\log R)^{C_2}
\exp\!\left(-\frac{\log X}{4\log R}\right),
\tag{T19}
\]

which is arbitrary-logarithmically small because `log R=(loglog(3N))^3` and `X` has fixed positive power length.

Therefore, uniformly for every `u>=0`, every fixed `A,C,kappa>0`,

\[
\boxed{
\sum_{q\le R^C}
\max_{r\pmod q}\max_{Y\le X}
\left|\sum_{n\le Y\atop n\equiv r(q)}b_u(n)\right|
\ll_{A,C,\kappa}\frac{X}{(\log N)^A}.
}
\tag{T20}
\]

This is precisely the weighted Möbius AP input needed below. It is proved from **plain Möbius-BV**, not imported as a new theorem.

Primary theorem audit:

- Siebert–Wolke, Corollary 1, original p.328: arbitrary log saving, modulus average through `x^(1/2)/(log x)^B`, max over **all** residue classes and endpoints;
- Murty–Vatwani, Proposition 3, journal p.115 / PDF p.5, restates the same all-residue maximal Möbius theorem.

Thus nonprimitive reduced residues in (T18) are legal.

## 5. True all-low remainder

The remainder in (T5) consists of `R`-smooth reflected integers. Let `Psi(N,R)` count integers `<=N` with all prime factors `<=R`. Rankin with

\[
\sigma=1-1/\log R
\]

gives

\[
\Psi(N,R)
\le N^\sigma\prod_{p\le R}(1-p^{-\sigma})^{-1}
\ll
N\exp\!\left(-\frac{\log N}{\log R}\right)(\log R)^C.
\tag{T21}
\]

For fixed `(d,y)`, `d<=R`, the integer `(N-y)/d<N` has at most one prime divisor `p>sqrt N`; then `b` is forced. Therefore the entire all-low Route166 component is bounded absolutely by

\[
\boxed{
\ll RL\,\Psi(N,R)
=O_A(NL^{-A})
}
\tag{T22}
\]

for every fixed `A`. This includes `y=1`. No finite recursion depth and no Bettin–Chandee theorem is needed.

## 6. Replay of Route166 at fixed u

Fix a dyadic prime block `s~S`, `S>R`, and `u>=0`. Compared with Route166:

- prime coefficient `log s` becomes `(log s)s^{-u}`;
- long residual coefficient `mu(ell)` becomes `b_u(ell)`;
- support lengths, Poisson frequency length, CRT equations and phases are unchanged;
- `|b_u(ell)|<=1`, and the prime coefficient has an extra factor `<=S^{-u}`.

Hence every positive norm in the Route166 proof is no larger than before, except the principal AP step, which is supplied by the derived theorem (T20).

### Principal term

Because `s>R` and `d<=R`, `(s,d)=1`. The congruence

\[
s\ell\equiv N\pmod d
\]

puts `ell` in one possibly nonprimitive residue class modulo `d`. The complete `d<=R` family is killed **before Cauchy** by (T20), with arbitrary logarithmic saving and no restored factor `R`. The bound is uniform in `u` and has the extra `S^{-u}` from the prime coefficient.

### Long-variable Cauchy and diagonal

Keep the complete `d<=R` family inside Cauchy exactly as Route166 does. Since `|b_u|<=1`, its `L2` norm is no worse than the original Möbius coefficient norm. After squaring, the prime coefficients contribute `S^{-2u}`, so after the square root the complete fixed-`u` estimate retains `S^{-u}`.

On `s_1=s_2`, the long variable lies in one class modulo `[d_1,d_2]` and

\[
\sum_{d_1,d_2\le R}\frac1{[d_1,d_2]}\ll(\log R)^3.
\]

Thus the Route166 endpoint diagonal bound remains

\[
\boxed{
D_{=}(u)
\ll S^{-u}\left(
NS^{-1/2}L^C(\log R)^{3/2}
+R\sqrt N L^C
\right).
}
\tag{T23}
\]

Integrating in `u` only inserts `1/log S`.

### Unequal-prime CRT and zero frequency

For `s_1!=s_2`, put

\[
g=(d_1,d_2),\qquad d_i=g\delta_i,
\qquad W=[d_1,d_2]p_1p_2.
\]

The exact compatibility is unchanged:

\[
\boxed{g\mid N(s_1-s_2).}
\tag{T24}
\]

The CRT phase is the Route166 phase

\[
\boxed{
\frac\rho W
\equiv
\frac{N}{Ws_1}
+\frac{N(s_1-s_2)}g
\frac{\overline{\delta_1p_1s_2}}
{s_1\delta_2p_2}
\pmod1.
}
\tag{T25}
\]

There is no low-prefix modulus anymore. Nonprimitive target gcds are not silently removed: (T24) is kept literally. Bettin–Chandee Theorem 1 requires only the reciprocal variables to be coprime and permits every nonzero real phase parameter `vartheta`; it does **not** impose a primitive numerator condition. The first term in (T25) is exactly the allowed flat perturbation covered by Bettin–Chandee Remark 1.

The four zero-frequency densities are unchanged and cancel algebraically as `1-1-1+1`; multiplying the common arithmetic coefficient by `b_u` does not disturb this cancellation.

### Bettin–Chandee off-zero term

Primary statement checked: Bettin–Chandee, *Trilinear forms with Kloosterman fractions*, Theorem 1 (`thm:boundTri`, source lines 200–206; printed pp.2–3). For arbitrary dyadic coefficient sequences,

\[
\mathcal B(M,N,A)
\ll \|\alpha\|\|\beta\|\|\nu\|
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\left((AMN)^{7/20+\varepsilon}(M+N)^{1/4}
 +(AMN)^{3/8+\varepsilon}(AN+AM)^{1/8}\right).
\tag{T26}
\]

Remark 1 allows the flat perturbation with the stated derivative bounds. Since the new coefficients are arbitrary theorem-facing arrays with smaller `L2` norms, the Route166 off-zero power calculation is unchanged and acquires at worst `S^{-u}`.

Therefore the fixed-positive-power region remains exactly

\[
\boxed{33\alpha+36\nu<17,
\qquad \alpha+\nu<\frac8{15}}
\tag{T27}
\]

with fixed positive margin. No exponent is worsened by `b_u` or the scalar integral.

### Squarefree repair

The first-high identity is applied only on squarefree `y`, so after `y=s\ell` one must retain `s\nmid\ell`. If that condition is temporarily removed, the spurious terms have `ell=sm` with `(s,m)=1` and

\[
\boxed{b_u(sm)=-s^{-u}b_u(m).}
\tag{T28}
\]

Hence the Route166 two-level repair remains exact: an `s^2` secondary component plus the `O(NR/S^2)` remainder. The secondary component gains an extra factor `s^{-u}` and the absolute remainder is no larger than before. At `S~R`, `NR/S^2\ll N/R` is arbitrary-logarithmically small.

### Frequency normalization

Poisson prefactors and material frequency lengths depend only on the support geometry. Neither `H_R(ell)^(-u)` nor `s^{-u}` changes them. Thus the Route166 prefactor/frequency normalization is literally unchanged. Any fixed number of smooth partial summations can introduce only `(1+u)^C`, absorbed by (T12).

## 7. Literal endpoint and theorem scope

The first-high decomposition is a strict partition:

- all-low: every prime divisor `<=R`;
- high: first high prime `s>R`.

There is no `s=R` ambiguity. On compact post-root cells

\[
\frac12+\delta_\alpha\le\alpha\le\frac{17}{33}-\delta_1,
\]

Route166's subpower theorem applies to every smooth block supported pointwise on `s>R`. The fixed-`u` replay is no worse and integration costs `1/log S`. Therefore the **literal first block**

\[
\boxed{R<s\le2R}
\]

remains arbitrary-log negligible, with no `S/R->infinity` requirement.

Together with (T22), the genuine low end is now exhausted: the exact all-low remainder is negligible and every subpower high block pointwise above `R` is negligible in the inherited compact `alpha` range.

For fixed positive-power `s=N^{nu}`, only cells inside (T27) are certified. Positive-power cells outside that polygon remain open. No statement here closes Route107's fully completed Goldbach/prime–Möbius scalar, Route119-type exterior regions, or Goldbach.

## 8. Blind provisional classification

Independent verdict before any G413 material is read:

- ordered low-prime recursion collapses exactly to first-high weight `log s/log H_R(y)`: **PASS / proved lemma**;
- scalar integral separation and `b_u`: **PASS / exact**;
- hidden continuum `u` mass: **NO**;
- true all-low remainder: **PASS / arbitrary-log negligible by Rankin + giant-prime uniqueness**;
- weighted Möbius AP input: **PASS, derived from plain Möbius-BV**;
- nonprimitive AP residues: **safe by all-residue Siebert–Wolke/Murty–Vatwani**;
- Route166 principal/Cauchy/diagonal/zero/off-zero BC replay: **PASS**;
- squarefree repair: **PASS, same two-level repair or better**;
- frequency normalization: **unchanged**;
- literal `s>R` endpoint including `(R,2R]`: **PASS**;
- fixed-power polygon: **unchanged, (T27)**;
- whole Route166 reflected component at arbitrary fixed-power `s`: **NOT proved**;
- Goldbach: **OPEN**.

Provisional overall classification: **PASS**, with the precise scope above.

## T14. Post-provisional unblinding and hostile comparison

`PROVISIONAL.md` was frozen read-only at SHA-256 `7a0428870df27de20f164c3dd61c94ca93427b7e50e6f098bb5386026fa8ab71` before this phase. Only afterward were G413 and its derived parent syntheses read.

Post-unblind sources:

- `outputs/G413/RESULT.md` — `3737248e515a84e57799d4a66cef816d84b438615f9810455da1875b7e0b7734`;
- `outputs/G413/TRACE.md` — `eb44551cd2aee8fa32c4823c05aa3d47d6433e347dba3d23d2e42dc3aac285c0`;
- Route176 — `2152659aeebc81c47bf69df9056dc476e0c36ae5f2711c9c84506c08fdf63063`;
- Route177 — `a95383668118bc5c7cdbaf3b0a01306e63d9433b664ce72dcc2ecd90a1d36377`.

Comparison result: the blind G425 derivation agrees with G413 on the exact log-size-biased first-high collapse, disappearance of `c|L`, the scalar `u` separation, the exact low-prime convolution for `b_u`, proof of the weighted AP theorem from plain Möbius-BV, the Rankin-negligible true all-low branch, and all Route166 principal/Cauchy/diagonal/zero/off-zero/squarefree/frequency interfaces. The literal `s>R` endpoint and fixed-power polygon also agree.

G425 independently proves a slightly more flexible weighted AP statement for `q<=R^C`; G413 only needs `q<=R`.

One G425-provisional bookkeeping phrase is tightened in the final RESULT: `int S^{-u}du=1/log S` concerns only the damping factor. Once the actual prime coefficient `log s` is restored, the safe dyadic continuous-family mass is

`int_0^infinity log(2S) S^{-u} du = log(2S)/log S = O(1)`.

Thus there is no hidden `u` mass, but no extra universal `1/log S` gain is claimed. This does not change any power inequality or the PASS verdict.

No mathematical discrepancy with G413 was found.

## T15. Finalization evidence

- Blind PROVISIONAL.md remains frozen/read-only at SHA-256 7a0428870df27de20f164c3dd61c94ca93427b7e50e6f098bb5386026fa8ab71.
- Final RESULT.md frozen/read-only at SHA-256 $rh.
- Final hostile classification: **PASS**. The only post-unblind change relative to provisional wording is the exponent-neutral clarification that the full prime-weighted u family has O(1) dyadic mass.
- outputs/G425 contains exactly three required files: TRACE.md, PROVISIONAL.md, RESULT.md.
- Scope-restricted Git status reports only outputs/G425/.
- No Goldbach-workspace file outside outputs/G425 was written by this child.
- No Lean/lake and no push were run.
