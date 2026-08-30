# G410 TRACE — hostile duplicate of the I30 all-low absolute lemma

Date: 2026-08-30
Durable child: `goldbach-g410-260830`

## T00 — scope, protocol, and independence fence

Task: independently audit the finite-depth low-prime recursion attached to Route166, with emphasis on the terminal depth-`k` branch in which every peeled reflected prime is `<=R`. Required checks: grouped sign/coefficient, giant-prime uniqueness, congruence count modulo `d/(c,d)`, the gcd-weighted `d` sum, harmonic/plain elementary-symmetric low-prefix sums, logarithmic weights, the floor `+1` term, fixed-depth `k=k(A)`, and arbitrary-log saving without Bettin–Chandee.

Allowed proof base read before the provisional freeze:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G410.md`, SHA-256 `66c76e6e2a235b649ebf57c9a0896b1f0126ecbed70596f393cf0a59373b2e42`;
- Route102, SHA-256 `912c325a9e33186f21c328a507fd771755e53af23ededa3a20fcbb2112002aab`;
- Route106, SHA-256 `81c3a9c53f595003f64712d7792d07bfa390f88c3c745a328d43629e51a3c8b0`;
- Route107, SHA-256 `babd84228c18aa7a5074b7babb2145b232e8f5dedc939b159db82fc4763909aa`;
- Route111, SHA-256 `fd13a3e30755e0222c2b477323a76a60b358bceda04ff275ae018334fa1e85ea`;
- Route166, SHA-256 `a80f4758c6315be6c2cbfad2c2ec60d64f3fb0275656c61ff6290330f995e778`.

No Lean/lake was run. No push was performed.

### Procedural blind-fence contamination

Before `PROVISIONAL.md` was written, a `Select-String` command intended to locate neighboring post-root context unexpectedly printed a small number of matching lines from Route167 and Route168. The leaked lines included the task-supplied local equation `dpb+c ell=N`, the at-most-one-giant-prime observation, and a high-level statement that the all-low branch should be negligible. I did not open Route167 or I30 at that stage, and no detailed formula from them was used in the derivation, but the strict blackout was technically contaminated. This is recorded rather than hidden.

`PROVISIONAL.md` was then written and left unchanged. Its frozen SHA-256 is

`422047ACB23BE79CDCB3CF908AC2E1E758D544DDC3AD4C2A0078DCA48088933E`.

After that freeze, Route167 and external I30 were opened for comparison.

---

## T01 — exact finite-depth low-prime recursion from scratch

For squarefree `z>1`,
\[
\mu(z)=-\sum_{s\mid z\atop s\text{ prime}}
\mu(z/s)\frac{\log s}{\log z}.
\tag{T1}
\]
Fix depth `k` and split each next prime into low (`s<=R`) or high (`s>R`). On macroscopic support `y>R^k`, no branch can exhaust all prime factors before depth `k` while remaining all-low.

For a squarefree low product
\[
c=\prod_{q\in C}q,\qquad |C|=j,\qquad P^+(c)\le R,
\]
define the grouped ordered-prefix weight
\[
A_j(c;y)
=
\sum_{\pi\in S_j}
\prod_{i=1}^j
\frac{\log q_{\pi(i)}}
{\log\!\left(y/\prod_{h<i}q_{\pi(h)}\right)}.
\tag{T2}
\]
Then the exact grouped recursion is
\[
\begin{aligned}
\mu(y)
={}&\sum_{0\le j<k}
\sum_{\substack{c\mid y\\\omega(c)=j\\P^+(c)\le R}}
\sum_{\substack{s\mid y/c\\s>R\text{ prime}}}
(-1)^{j+1}A_j(c;y)
\frac{\log s}{\log(y/c)}
\mu(y/(cs))\\
&+\sum_{\substack{c\mid y\\\omega(c)=k\\P^+(c)\le R}}
(-1)^k A_k(c;y)\mu(y/c).
\end{aligned}
\tag{T3}
\]
The small support where all prime factors are exhausted before depth `k` is included in the separate small-`y` estimate below, so no false recursion through `mu(1)` is needed.

`outputs/G410/checker.py` independently verified (T3) on 3,087 nonexhausted squarefree samples.

---

## T02 — exact grouped terminal coefficient and sign

Route166 writes, on the full-`Q_R` post-root cell,
\[
Q_R(pt)=-\sum_{d\mid t\atop d\le R}\mu(d)\log(pt/d),
\qquad p>\sqrt N.
\tag{T4}
\]
Put `t=db`. On the depth-`k` all-low reflected branch write `y=c ell`. Combining the `-` in (T4) with the `(-1)^k` terminal recursion sign gives the exact grouped coefficient
\[
\boxed{
(-1)^{k+1}\mu(d)\mu(\ell)\log(pb)W_k(c,\ell),
}
\tag{T5}
\]
where
\[
W_k(c,\ell)
=
\sum_{\pi\in S_k}
\prod_{j=1}^k
\frac{\log s_{\pi(j)}}
{\log\!\left(\ell\prod_{m=j}^k s_{\pi(m)}\right)}.
\tag{T6}
\]
Here `c=prod s_i` is squarefree, `omega(c)=k`, `P^+(c)<=R`, and `(c,ell)=1`.

There is no exterior `k!` multiplicity after grouping; all orderings occur exactly once inside `W_k`.

A useful exact interpretation is probabilistic. At each squarefree residual `z`, the quantities `log q/log z` over prime `q|z` sum to one. Thus `W_k(c,ell)` is the probability that the first `k` sequential size-biased prime choices are exactly the set of primes dividing `c`. Therefore
\[
\boxed{0\le W_k(c,\ell)\le1.}
\tag{T7}
\]
The checker verified the grouped-probability identity on 3,360 samples.

---

## T03 — small reflected share is harmless without macroscopic denominators

Split at
\[
y=c\ell\le N^{1/4}.
\]
For fixed `y`, the total grouped all-low probability over all `c` is at most one by (T7). For fixed `(d,y)`, the equation
\[
dpb=N-y
\tag{T8}
\]
has at most one prime `p>sqrt N`: if `n=(N-y)/d` is a positive integer then `n<N`, so it cannot contain two prime factors both exceeding `sqrt N`; once `p` exists, `b=n/p` is determined.

Hence the complete small-`y` all-low contribution is
\[
\ll R N^{1/4}\log N=N^{1/4+o(1)},
\tag{T9}
\]
which is smaller than `N(log N)^(-A)` for every fixed `A`.

This separate collar removes any hidden assumption that every recursive denominator is automatically comparable to `log N`.

---

## T04 — macroscopic grouped weight

On `y>N^{1/4}`, fixed `k`, and `c<=R^k=N^{o(1)}`, every denominator in (T6) is at least `log(y/c)`. For sufficiently large `N`,
\[
\log(y/c)\ge \frac18\log N.
\]
Therefore
\[
\boxed{
W_k(c,\ell)
\le k!\left(\frac8{\log N}\right)^k
\prod_{q\mid c}\log q.
}
\tag{T10}
\]
The constant `8` is deliberately nonoptimized.

---

## T05 — giant-prime uniqueness and exact congruence count

The local equation is
\[
\boxed{dpb+c\ell=N},
\qquad d\le R,\quad p>\sqrt N.
\tag{T11}
\]
For fixed `(c,d,ell)`, put `n=(N-c\ell)/d`. If admissible, `0<n<N`; hence there is at most one giant prime `p>sqrt N` dividing `n`, and then `b=n/p` is forced.

Thus after the grouped coefficient is formed the `(p,b)` family may be estimated absolutely with cost at most `log N`.

For fixed `(c,d)`, let `g=(c,d)`. The necessary congruence is
\[
c\ell\equiv N\pmod d.
\tag{T12}
\]
There are no solutions unless `g|N`. If `g|N`, division gives one reduced residue class modulo
\[
\boxed{d/g=d/(c,d).}
\tag{T13}
\]
Let `r_{c,d}` be the least positive representative and `X=(N-1)/c`. The exact positive-`ell` count before imposing squarefree/coprime restrictions is
\[
\max\left(0,1+\left\lfloor\frac{X-r_{c,d}}{d/g}\right\rfloor\right).
\tag{T14}
\]
Consequently
\[
\boxed{
\#\ell\le \left\lfloor\frac{N(c,d)}{cd}\right\rfloor+1.
}
\tag{T15}
\]
The checker verified the exact count on 22,800 triples.

---

## T06 — exact gcd-harmonic `d` sum

Because `c` is squarefree and only squarefree `d` contribute to `mu(d)`, write `d=ge` with `g=(c,d)`. Then `(e,c)=1`, and exactly
\[
\boxed{
D_R(c):=\sum_{d\le R}\mu(d)^2\frac{(c,d)}d
=
\sum_{g\mid c\atop g\le R}
\sum_{e\le R/g\atop(e,c)=1}
\frac{\mu(e)^2}{e}.
}
\tag{T16}
\]
Since `omega(c)=k`,
\[
\boxed{D_R(c)\le2^k(1+\log R).}
\tag{T17}
\]
This proves directly that the main congruence term carries only a logarithmic low-divisor cost, not `R`, `R^k`, or any polynomial family restoration.

The checker verified (T16) and (T17) on 2,196 deterministic samples.

---

## T07 — harmonic and plain elementary-symmetric prefix sums

From Chebyshev's standard estimates,
\[
\sum_{q\le R\atop q\text{ prime}}\log q\ll R,
\qquad
\sum_{q\le R\atop q\text{ prime}}\frac{\log q}{q}\ll\log R.
\tag{T18}
\]
Therefore
\[
\sum_{\omega(c)=k\atop P^+(c)\le R}
\frac{\prod_{q\mid c}\log q}{c}
\le
\frac1{k!}
\left(\sum_{q\le R}\frac{\log q}{q}\right)^k
\ll \frac{(C\log R)^k}{k!},
\tag{T19}
\]
and
\[
\sum_{\omega(c)=k\atop P^+(c)\le R}
\prod_{q\mid c}\log q
\ll \frac{(CR)^k}{k!}.
\tag{T20}
\]
The checker verified the elementary-symmetric inequalities through `k=5` on several cutoffs.

---

## T08 — the floor `+1` term and arbitrary-log bound

Use (T10) uniformly on the large-`y` range. From (T15), after the giant-prime uniqueness and the one remaining `log(pb)<=log N`,
\[
|\mathcal A_k^{\rm large}|
\ll
L\sum_c W_k^*(c)
\left(\frac NcD_R(c)+R\right),
\qquad L=\log N,
\tag{T21}
\]
where
\[
W_k^*(c)=k!(8/L)^k\prod_{q\mid c}\log q.
\]
The first term in (T21) is the genuine congruence main term. By (T17),(T19),
\[
\ll_k
N L(1+\log R)
\left(\frac{C\log R}{L}\right)^k.
\tag{T22}
\]

The second term is exactly the floor `+1` restoration. By (T20),
\[
\boxed{
\text{floor `+1` term}
\ll_k LR\left(\frac{CR}{L}\right)^k
=C^kR^{k+1}L^{1-k}=N^{o(1)}.
}
\tag{T23}
\]
This directly falsifies the feared hidden `N R^k` or `R^k`-times-main restoration. The plain symmetric `R^k` factor exists, but it is attached only to the `+1` count and therefore lacks an `N` multiplier; for fixed `k`, it is subpower.

Combining (T9),(T22),(T23),
\[
\boxed{
|\mathcal A_k|
\ll_k
N L(1+\log R)
\left(\frac{C\log R}{L}\right)^k
+N^{o(1)}.
}
\tag{T24}
\]
Since
\[
\log R=(\log\log(3N))^3=L^{o(1)},
\]
for every fixed `A>0` one may choose a fixed depth. At raw local level, for example,
\[
k=\lceil A\rceil+3
\]
suffices. If the inherited smooth/dyadic setup contributes a fixed additional factor `L^{C_0}`, choose
\[
\boxed{k>A+C_0+2.}
\tag{T25}
\]
Then
\[
\boxed{\mathcal A_k=O_A(NL^{-A}).}
\tag{T26}
\]
No Bettin–Chandee estimate is used in T03--T08.

---

## T09 — post-freeze comparison with Route167 / external I30

After `PROVISIONAL.md` was frozen, I opened:

- Route167, SHA-256 `820d3dd93e18838c68c57ca942469d0cfe58a5c74e3417c9bf82bf400595dbac`;
- external I30 `ALL_LOW_ABSOLUTE_LEMMA.md`, SHA-256 `f8491f0761e81ea9fae9560ecd777d998a3aa1d71a79c31b253fcbc20a441a6b`;
- external I30 `all_low_absolute_ledger.py`, SHA-256 `1925c22ab643f5434c3a7133ff79b036595452f95d54ec9f89e9e4624695f7f2`;
- external I30 `recursive_grouped_decomposition_check.py`, SHA-256 `f023a34470d34551340f876d9bfbc17371fff9b590a810a932dc920004ac4017`.

The mathematical conclusion agrees: the depth-`k` all-low branch is elementary and arbitrary-log negligible for fixed `k=k(A,C_0)`.

G410 adds/clarifies three points:

1. the exact formula (T16) for the gcd-harmonic `d` sum;
2. the exact floor count (T14) and explicit `+1` budget (T23), showing the feared `R^k` restoration is subpower because it has no `N` factor;
3. a small-`y` split (T9), so the proof does not need to silently assume every reflected denominator is macroscopic.

No hostile counterexample was found.

The comparison also confirms the scope guardrail: the all-low lemma does **not** certify the depth-`j<k` high-exit prefix-stability interface. Those branches retain a deterministic low-prefix divisibility selector and require a separate Route166 theorem-interface audit.

---

## T10 — final classification

- exact finite-depth grouped recursion: **proved_lemma**;
- exact terminal grouped sign/coefficient: **proved_lemma**;
- no-factorial-loss probability interpretation: **proved_lemma**;
- giant-prime uniqueness: **proved_lemma**;
- congruence modulus/count including floor `+1`: **proved_lemma**;
- exact gcd-harmonic `d` decomposition and `O_k(log R)` bound: **proved_lemma**;
- harmonic/plain elementary-symmetric estimates: **standard elementary input**;
- all-low depth-`k(A)` arbitrary-log absolute estimate without BC: **proved_lemma**;
- strict procedural status as a perfectly blind duplicate: **not satisfied**, because of the accidental pre-freeze grep leakage recorded in T00;
- high-exit prefix stability: **OPEN / outside this all-low lemma**;
- full Route106 post-root recursion closure: **OPEN pending high-exit interface**;
- Goldbach conjecture: **OPEN**.
