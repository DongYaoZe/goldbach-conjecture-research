# G245 TRACE — hostile audit of Route118 selector compression and Type-I deletion

Date: 2026-08-30  
Durable child: `goldbach-g245-260830`  
Logical session: `s_6d00ed7cd1f058d3071f927a`  
Active run: `r_2bf77d3fac8a01add84f552f`

## T00 — session, Goal mode, binding, and scope

Started a **new** Local Shell MCP durable logical session before substantive work and started a Goal-mode plan.

Bound the LWS child from

`D:\Documents\tools\localshell-web-supervisor`

with

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g245-260830 --session-id s_6d00ed7cd1f058d3071f927a
```

which returned

```text
goldbach-g245-260830 session=s_6d00ed7cd1f058d3071f927a
```

All persistent project writes are confined to `outputs/G245/`. No Lean/lake command is used. No push is used. No shared synthesis file is edited.

Task: hostile-check every exact identity and quantitative truncation in Route118, especially the selector coefficients, the high-q tail including endpoint terms, the exact gcd/progression geometry after `Lambda=mu*log`, the maximal Möbius-BV aggregation, and the isolated `q=1` slice. If sound, state a parent-safe theorem without assuming the remaining two-sign aggregate is small.

## T01 — project chain read independently

Read in full before accepting inherited claims:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G245.md`, SHA-256 `474ca05b968a7d9151ab14e102a953f0d93d2bea34debdad6bbc62d7a23b7382`;
- `synthesis/PARENT_ROUTE_109_nonboundary_Mobius_selector.md`, SHA-256 `0e4fcaddd895ed0d49b4c2df9ff66e07e4de72f95a8354e16d7e677543149fe5`;
- `synthesis/PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md`, SHA-256 `b0715d4554c9390c11117c47ca9dffd92c1b09c20881475ea467eb0667e0a952`;
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`, SHA-256 `ccdcfffa09354f77224c6417e6d79a76c0bcb639e65d151a7b26eeabee17e256`;
- `outputs/G236/RESULT.md` + TRACE;
- `outputs/G241/RESULT.md` + TRACE;
- `outputs/G243/RESULT.md` + TRACE;
- `synthesis/PARENT_ROUTE_082_subpower_rough_Mobius_Davenport_candidate.md`;
- `outputs/G153/RESULT.md` for the independently hostile-audited smooth-divisor Rankin tail.

The current Route116 hash differs from an earlier hash recorded by G241 because the parent later incorporated the `(A,g)` repair; G245 audits the current file, not the stale version.

## T02 — primary Murty--Vatwani theorem inspected independently

Primary cached PDF:

`literature/murty_vatwani_chowla.pdf`

Independent SHA-256:

```text
8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E
```

Rendered and visually inspected journal p.115 / PDF p.5, then extracted its text. Proposition 3, citing Siebert--Wolke, states that for every fixed `C>0` there is `B=B(C)>0` such that

\[
\sum_{a\le X^{1/2}/(\log X)^B}
\max_{r\bmod a}\max_{Y\le X}
\left|\sum_{m\le Y,\ m\equiv r\pmod a}\mu(m)\right|
\ll_C \frac{X}{(\log X)^C}.
\tag{T02.1}
\]

Hostile source checks:

- the residue maximum is over **all** classes `r mod a`, with no coprimality hypothesis;
- the endpoint maximum `max_{Y<=X}` is explicit;
- the modulus range is square root divided by a fixed logarithmic power;
- `B` depends only on the requested fixed saving exponent, not on any selector parameter `q`.

Thus the theorem interface used by Route118 is genuinely available.

## T03 — exact selector compression rederived coefficientwise

Use

\[
b_R(s)=\mu(s)1_{s\le R},\qquad
h_R(h)=1_{P^+(h)\le R},
\]

with the standard convention `P^+(1)=1`. Route109/G236 gives exactly

\[
\nu_R=b_R*(h_R*\mu).
\]

Associativity of finite divisor sums therefore gives

\[
\boxed{\nu_R=c_R*\mu,\qquad c_R=b_R*h_R.}
\tag{T03.1}
\]

For fixed `q`,

\[
c_R(q)=\sum_{s\mid q}\mu(s)1_{s\le R}1_{P^+(q/s)\le R}.
\tag{T03.2}
\]

If a term is nonzero, `s<=R` cannot contain a prime `>R`, while `q/s` is R-smooth; hence all prime factors of `q` are `<=R`. Conversely, if `q` is R-smooth, every divisor quotient `q/s` is R-smooth. Therefore

\[
\boxed{
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\ s\le R}\mu(s).
}
\tag{T03.3}
\]

No squarefree approximation is being made: nonsquarefree `s` are present but have `mu(s)=0`.

Substituting `nu_R=c_R*mu` into the additive convolution and writing `y=qm` gives the exact finite identity

\[
\boxed{
\mathcal P_R(N):=(\Lambda\oplus\nu_R)(N)
=\sum_{1\le q<N}c_R(q)S_q(N),
\quad
S_q(N)=\sum_{1\le m<N/q}\mu(m)\Lambda(N-qm).
}
\tag{T03.4}
\]

The inequalities mean positive integers and are exact; there is no `m=0` endpoint.

## T04 — low-q annihilation, including prime powers and repeated primes

Assume `q>1` and `rad(q)<=R`. Since `rad(q)<=R` implies every prime factor of `q` is `<=R`, the R-smooth indicator in (T03.3) equals one. Every divisor `s` with `mu(s) != 0` is squarefree and hence divides `rad(q)`, so

\[
s\le \operatorname{rad}(q)\le R.
\]

Thus the cutoff `s<=R` omits no nonzero Möbius divisor, and

\[
\boxed{
c_R(q)=\sum_{s\mid q}\mu(s)=0.}
\tag{T04.1}
\]

This proof explicitly includes:

- prime powers `q=p^e`, for which the only nonzero Möbius-divisor terms are `1` and `p`, giving `1-1=0`;
- repeated-prime integers such as `p^a r^b`, because nonzero `mu(s)` still sees only the squarefree divisors of `rad(q)`;
- arbitrary exponents: the condition is on `rad(q)`, not on `q` itself.

Consequently

\[
c_R(1)=1,
\qquad
c_R(q)=0\quad(2\le q\le R),
\tag{T04.2}
\]

and every nonzero `q>1` must satisfy

\[
P^+(q)\le R,\qquad \operatorname{rad}(q)>R.
\tag{T04.3}
\]

A dependency-free finite diagnostic independently checked (T03.3), (T03.1), and (T04.1) for `R=5,10,30` and all tested `n,q<1000`, including `q=4,8,12,18,24,36,60,72,900`; all assertions passed.

## T05 — reciprocal selector majorants

Undo the `q=sh` grouping only inside an absolute majorant:

\[
|c_R(q)|
\le\sum_{sh=q,\ s\le R,\ P^+(h)\le R}|\mu(s)|.
\]

Hence

\[
\sum_q\frac{|c_R(q)|}{q}
\le
\left(\sum_{s\le R}\frac{|\mu(s)|}{s}\right)
\left(\sum_{P^+(h)\le R}\frac1h\right).
\tag{T05.1}
\]

The first factor is at most

\[
\prod_{p\le R}(1+1/p)\ll\log(2R),
\]

and the second is exactly

\[
\prod_{p\le R}(1-1/p)^{-1}\ll\log(2R).
\]

Therefore

\[
\boxed{\sum_q|c_R(q)|/q\ll(\log(2R))^2.}
\tag{T05.2}
\]

Similarly, using `tau(sh)<=tau(s)tau(h)`,

\[
\sum_q\frac{|c_R(q)|\tau(q)}q
\le
\left(\sum_{s\le R}\frac{|\mu(s)|\tau(s)}s\right)
\left(\sum_{P^+(h)\le R}\frac{\tau(h)}h\right).
\tag{T05.3}
\]

Now

\[
\sum_{s\le R}\frac{|\mu(s)|\tau(s)}s
\le\prod_{p\le R}(1+2/p)\ll(\log(2R))^2,
\]

and

\[
\sum_{P^+(h)\le R}\frac{\tau(h)}h
=\prod_{p\le R}(1-1/p)^{-2}
\ll(\log(2R))^2.
\]

Thus

\[
\boxed{\sum_q|c_R(q)|\tau(q)/q\ll(\log(2R))^4.}
\tag{T05.4}
\]

No cardinality of the smooth numbers enters.

## T06 — high-q tail rederived with all endpoint terms

This is the place where the G243 RESULT wording contains a potentially dangerous but harmless loose `+O(L)`. One should **not** propagate that extra term.

From the exact positive-integer range in (T03.4), the number of admissible `m` is

\[
\left\lfloor\frac{N-1}{q}\right\rfloor\le\frac Nq.
\]

Since `|Lambda(n)|<=log N` for `1<=n<N`, one has the sharper exact-count bound

\[
\boxed{|S_q(N)|\le \frac{N\log N}{q}.}
\tag{T06.1}
\]

There is **no separate `+1` endpoint cost**. If one kept an independent `O(L)` and triangle-summed it over all smooth `q`, the reciprocal-tail argument would no longer directly control that piece; the correct cure is simply the exact floor count (T06.1).

For `Q>R`, ungroup inside the absolute tail:

\[
\begin{aligned}
\sum_{q>Q}|c_R(q)S_q(N)|
&\le N\log N
 \sum_{s\le R}\frac{|\mu(s)|}{s}
 \sum_{\substack{P^+(h)\le R\\sh>Q}}\frac1h\\
&\le N\log N
 \sum_{s\le R}\frac{|\mu(s)|}{s}
 \sum_{\substack{P^+(h)\le R\\h>Q/R}}\frac1h.
\end{aligned}
\tag{T06.2}
\]

For `T>1`, choose

\[
\delta=\frac1{2\log(2R)}.
\]

Rankin gives

\[
\sum_{h>T,\ P^+(h)\le R}\frac1h
\le
T^{-\delta}
\prod_{p\le R}(1-p^{-1+\delta})^{-1}.
\tag{T06.3}
\]

Because `delta log p<=1/2`, the shifted Euler product differs from the ordinary Mertens product by only `O(1)` in its logarithm; hence

\[
\prod_{p\le R}(1-p^{-1+\delta})^{-1}
\ll\log(2R).
\tag{T06.4}
\]

Thus

\[
\sum_{h>T,\ P^+(h)\le R}\frac1h
\ll
\log(2R)\exp\!\left(-\frac{\log T}{2\log(2R)}\right).
\tag{T06.5}
\]

This is the same smooth reciprocal tail independently hostile-audited in Route082/G153, here rederived with the exact constants needed for the selector tail.

Let

\[
L=\log(3N),\quad \ell=\log\log(3N),\quad
R=e^{\ell^3},
\]

and choose

\[
T_A=\exp(C_A\log(2R)\log L),\qquad
Q_A=R T_A.
\tag{T06.6}
\]

Then (T06.2)--(T06.5) give

\[
\sum_{q>Q_A}|c_R(q)S_q(N)|
\ll
N L\,(\log(2R))^2 L^{-C_A/2}.
\tag{T06.7}
\]

Since powers of `log R=ell^3` are smaller than every fixed positive power of `L`, choosing `C_A` with a fixed spare margin proves

\[
\boxed{
\sum_{q>Q_A}c_R(q)S_q(N)=O_A(NL^{-A}).
}
\tag{T06.8}
\]

Moreover

\[
\log Q_A
=\log R+C_A\log(2R)\log L
=O_A(\ell^4)=o(\log N),
\tag{T06.9}
\]

so `Q_A=N^{o(1)}` and, for sufficiently large `N`, `Q_A<N`.

Verdict on Route118.7--118.9: **valid**, with the proof-text clarification that the tail should use (T06.1), not a separately summed `+O(L)`.

## T07 — exact `Lambda=mu*log` expansion and physical progression geometry

For every positive integer `n`,

\[
\Lambda(n)=\sum_{dk=n}\mu(d)\log k.
\tag{T07.1}
\]

Substituting into (T03.4) and interchanging finite sums gives exactly

\[
\boxed{
S_q(N)=\sum_{dk+qm=N}\mu(d)\mu(m)\log k,
}
\tag{T07.2}
\]

with all variables positive integers.

Fix `q,d` and let

\[
g=(d,q),\qquad d=ga,\qquad q=gb,\qquad (a,b)=1.
\]

If `g` does not divide `N`, no solution exists. If `g|N`, then

\[
a k+b m=N/g.
\tag{T07.3}
\]

Therefore `m` lies in the single residue class

\[
\boxed{m\equiv b^{-1}(N/g)\pmod a,\qquad a=d/(d,q).}
\tag{T07.4}
\]

This residue need not be primitive because `gcd(N/g,a)` may exceed one. The primary Murty--Vatwani theorem permits it.

The **physical positive-k endpoint** is

\[
1\le m\le Y_{q,d}:=\left\lfloor\frac{N-d}{q}\right\rfloor,
\tag{T07.5}
\]

whenever the right side is positive. In particular

\[
Y_{q,d}\le X_q:=N/q.
\tag{T07.6}
\]

On the physical progression the weight is

\[
w_{q,d}(m)=\log\frac{N-qm}{d}=\log k.
\tag{T07.7}
\]

It is monotone nonnegative, takes values in `[0,log N]`, and its total variation is at most `log N`. Thus Abel summation costs `O(L)` and the maximal endpoint in (T02.1) exactly covers every `Y_{q,d}`. The endpoint `k=1`, when it occurs, has weight `log 1=0`; no boundary term is hidden there.

## T08 — exact gcd multiplicity and Type-I deletion for each q

Fix `q` and an actual modulus

\[
a=d/(d,q).
\]

Writing `g=(d,q)`, one has `d=ag` with

\[
g\mid q,\qquad (a,q/g)=1.
\tag{T08.1}
\]

Conversely these conditions give `(ag,q)=g`. Thus for fixed `(q,a)` there are at most `tau(q)` possible `d` values. Different `g` may have different residues, endpoints, and weights; G245 does **not** combine them. Instead each is dominated by the residue/endpoint maxima in (T02.1), after which the factor `tau(q)` is harmless.

Define

\[
D_q:=\frac{X_q^{1/2}}{(\log X_q)^B},
\qquad X_q=N/q,
\tag{T08.2}
\]

where `B=B(C)` is the single exponent supplied by Murty--Vatwani for a chosen fixed saving `C`.

Let `S_q^I` be the part of (T07.2) with `a=d/(d,q)<=D_q`. By T07 and T08.1,

\[
|S_q^I(N)|
\ll
L\tau(q)
\sum_{a\le D_q}
\max_{r\bmod a}\max_{Y\le X_q}
\left|\sum_{m\le Y,\ m\equiv r(a)}\mu(m)\right|.
\tag{T08.3}
\]

Applying the primary theorem at its own scale `X_q` gives

\[
\boxed{
|S_q^I(N)|
\ll_C L\tau(q)\frac{X_q}{(\log X_q)^C}.
}
\tag{T08.4}
\]

This formula keeps `gcd(d,q)`, nonprimitive residues, and physical endpoints exact.

## T09 — summing Type I over the selector band: no cardinality or q-dependent B loss

After the high-q truncation, `q<=Q_A=N^{o(1)}`. Hence uniformly on this band

\[
\log X_q=\log(N/q)=\log N-o(\log N)\asymp L.
\tag{T09.1}
\]

The exponent `B=B(C)` in T08.2 is the **same fixed exponent for every q**, because the primary theorem is uniform in `X` and its `B` depends only on `C`.

Multiply (T08.4) by `|c_R(q)|` and sum:

\[
\begin{aligned}
\sum_{q\le Q_A}|c_R(q)S_q^I(N)|
&\ll_C
N L
\sum_{q\le Q_A}
\frac{|c_R(q)|\tau(q)}{q(\log X_q)^C}\\
&\ll
N L^{1-C}
\sum_q\frac{|c_R(q)|\tau(q)}q\\
&\ll
N L^{1-C}(\log(2R))^4.
\end{aligned}
\tag{T09.2}
\]

Choose `C=C(A)` with fixed spare powers. Then

\[
\boxed{
\sum_{q\le Q_A}c_R(q)S_q^I(N)=O_A(NL^{-A}).
}
\tag{T09.3}
\]

The selector-band aggregation costs only the reciprocal moment (T05.4). No factor `# {q}`, `Q_A`, or `R` appears. There is no illicit q-dependent use of the literature theorem.

## T10 — exact surviving remainder and the isolated q=1 slice

Let `S_q^{II}` be the complementary part of (T07.2), i.e.

\[
\frac d{(d,q)}>D_q.
\]

Combining exact low-q annihilation, high-q tail T06.8, and Type-I deletion T09.3 yields

\[
\boxed{
\begin{aligned}
\mathcal P_R(N)
&=\sum_{q\le Q_A}c_R(q)
\sum_{\substack{dk+qm=N\\
d/(d,q)>X_q^{1/2}/(\log X_q)^B}}
\mu(d)\mu(m)\log k\\
&\qquad+O_A(NL^{-A}),
\qquad X_q=N/q.
\end{aligned}
}
\tag{T10.1}
\]

The `q`-sum is automatically supported only on

\[
q=1
\quad\text{or}\quad
R<q\le Q_A,\quad P^+(q)\le R,\quad \operatorname{rad}(q)>R.
\tag{T10.2}
\]

Crucially,

\[
c_R(1)=1.
\tag{T10.3}
\]

Therefore the isolated `q=1` contribution in the remainder is exactly

\[
\boxed{
\sum_{\substack{dk+m=N\\d>N^{1/2}/(\log N)^B}}
\mu(d)\mu(m)\log k.
}
\tag{T10.4}
\]

It is **not** deleted by selector cancellation and it is **not** estimated by G245. Formula (T10.1) includes it literally. Any future theorem that first takes absolute values separately over `q` must still control (T10.4); alternatively, a genuinely signed aggregate theorem could allow cancellation between this singleton and the `q>R` correction band before absolute values.

No assumption is made that such cancellation occurs.

Verdict on Route118.12: **exactly valid as an asymptotic reduction**, including the `q=1` slice.

## T11 — hostile verdict

No exact failure was found.

All challenged statements survive:

1. `nu_R=(b_R*h_R)*mu=c_R*mu` coefficientwise;
2. formula for `c_R(q)`;
3. annihilation for every `q>1` with `rad(q)<=R`, including prime powers and repeated-prime integers;
4. reciprocal moments `sum |c_R|/q` and `sum |c_R|tau/q`;
5. subpower high-q cutoff `Q_A=exp(O_A((loglog N)^4))`;
6. exact `Lambda=mu*log` affine equation;
7. actual progression modulus `d/(d,q)`, nonprimitive residue classes, and physical endpoints;
8. maximal Möbius-BV Type-I deletion with one uniform `B=B(A)` and reciprocal selector aggregation;
9. exact Type-II remainder, with `q=1` present with coefficient one.

One proof-text clarification is recommended for parent promotion: replace the loose line `|S_q|<=NL/q+O(L)` by the exact-count inequality `|S_q|<=NL/q`. The `+O(L)` is unnecessary and should not be triangle-summed over the high-q smooth family. This is **not** a defect in the claimed tail because the sharper bound is immediate from the exact positive-integer endpoint.

The final selector-weighted two-sign Type-II aggregate remains **OPEN**. Goldbach remains **OPEN**.

## T12 — finite diagnostic record

A dependency-free in-memory Python check through Local Shell MCP verified:

```text
PASS: c formula, annihilation, and nu=c*mu for R=5,10,30 and all n,q<1000
```

Selected repeated-prime examples at `R=30` gave

```text
q=4   rad=2   c=0
q=8   rad=2   c=0
q=12  rad=6   c=0
q=18  rad=6   c=0
q=24  rad=6   c=0
q=36  rad=6   c=0
q=60  rad=30  c=0
q=72  rad=6   c=0
q=900 rad=30  c=0
```

The diagnostic is corroboration only; T03--T10 are the proof.

## T13 — pre-freeze artifact note

A temporary rendered PNG of Murty--Vatwani PDF p.5 was created under `outputs/G245/` solely for primary-source visual inspection. It will be removed before final scope validation so the durable child output contains only `TRACE.md` and `RESULT.md`.

## T14 — frozen RESULT hash and final validation

`RESULT.md` was frozen before hashing. Final SHA-256:

```text
A33CAE69CFF9053328C3ED23C3E9A2F6FDB2617A8C78682B06202E478118EAD5
```

Final artifact checks passed:

- `outputs/G245/` contains only `RESULT.md` and `TRACE.md`;
- strict UTF-8 decoding passed for both files with no U+FFFD replacement character;
- `secret_scan` returned no findings;
- scoped `git diff --check -- outputs/G245` returned no whitespace error;
- scoped `git status --short -- outputs/G245` showed only the task-owned untracked directory.

The temporary Murty--Vatwani page render was removed before validation.

## T15 — durable child completion

The official LWS completion command

```text
$env:PYTHONPATH='src'; python -m lws child-complete goldbach-g245-260830 --completion-ref 'outputs/G245/RESULT.md#sha256=A33CAE69CFF9053328C3ED23C3E9A2F6FDB2617A8C78682B06202E478118EAD5' --json
```

succeeded with

```text
child_task_id: goldbach-g245-260830
durable_task_status: completed
completion_ref: outputs/G245/RESULT.md#sha256=A33CAE69CFF9053328C3ED23C3E9A2F6FDB2617A8C78682B06202E478118EAD5
generation: 1
protocol_revision: 4
legacy_task_state: COMPLETED
```

`RESULT.md` was not modified after hashing. No Lean/lake command was run. No push was performed.
