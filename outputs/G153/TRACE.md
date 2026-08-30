# G153 TRACE — hostile audit of subpower rough-Möbius Davenport inheritance

Date: 2026-08-29  
Durable child: `goldbach-g153-260829`  
Logical session: `s_cdedae505677314e695aefea`  
Session run: `r_3c21139dc6fd6f0cc837d2b1`

## T00 — session, Goal mode, binding, and write isolation

Started a **new** Local Shell MCP durable logical session and a Goal-mode plan before substantive work.

The new session is

- logical session: `s_cdedae505677314e695aefea`;
- active run: `r_3c21139dc6fd6f0cc837d2b1`.

From

`D:\Documents\tools\localshell-web-supervisor`

bound it to the requested durable child with the equivalent Windows `cmd` form

```text
set PYTHONPATH=src&&python -m lws child-bind-session goldbach-g153-260829 --session-id s_cdedae505677314e695aefea
```

which returned

```text
goldbach-g153-260829 session=s_cdedae505677314e695aefea
```

All task-owned writes are restricted to `outputs/G153/`. No Lean/lake command was run. No push was performed. No destructive workspace operation was used.

## T01 — governing protocol and task packet

Read in full:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G153.md`.

The task is to verify or refute Parent Route082's claim that

\[
a_y(n)=\mu(n)\mathbf1_{P^-(n)>y}
\]

inherits Davenport's arbitrary fixed logarithmic linear-phase cancellation for `2<=y<=alpha0=exp((loglog(3N))^3)` on macroscopic ranges `log X asymp log N` through

\[
a_y=h_y*\mu,
\qquad
h_y(d)=\mathbf1_{P^+(d)\le y}.
\]

Required hostile points include coefficientwise prime-power verification, the `d<=sqrt X` split, the Rankin tail, the actual `y` range, the `lambda_0` consequence and its compatibility with G131, partial summation, and a quantitative statement of why this does not close `ab+pcd=N`.

## T02 — cited routes and adversarial audits read

Read the full cited parent routes:

- `synthesis/PARENT_ROUTE_082_subpower_rough_Mobius_Davenport_candidate.md`;
- `synthesis/PARENT_ROUTE_070_preCauchy_additive_product_interface.md`;
- `synthesis/PARENT_ROUTE_081_subpower_rough_harmonic_zero_free_candidate.md`.

Read both `RESULT.md` and `TRACE.md` in full for:

- `outputs/G131/`;
- `outputs/G146/`;
- `outputs/G150/`.

Relevant inherited facts were checked against their derivations rather than only their executive summaries:

1. G131 proves the exact canonical unit coefficient
   \[
   \lambda_0(q)=-\mu(q)\mathbf1_{P^-(q)\le\alpha}.
   \]
2. G131's large-mean test requires `alpha<Q` and `2Q<alpha^2` and then gives `sum_{Q<q<=2Q}lambda_0(q)~ -Q/log Q`.
3. G146 shows that the prime-divisor peel does not create same-frequency cancellation: fully recombining `c,d` restores the original parity coefficient.
4. G150 proves a different, zero-frequency/harmonic cancellation only at fully recombined macroscopic endpoints; it explicitly fails at small/fixed-depth cutoffs.
5. Route070's surviving hard geometry is the simultaneous additive-product relation `ab+pcd=N`, and early Cauchy destroys the Möbius sign.

These facts are compatible with, but do not themselves prove, the Route082 Fourier claim.

## T03 — primary/classical Davenport source check

The imported analytic theorem needed here is the complete Möbius linear-phase estimate

\[
\sup_{\beta\in\mathbb R}
\left|\sum_{m\le M}\mu(m)e(m\beta)\right|
\ll_B \frac{M}{(\log M)^B}
\tag{T03.1}
\]

for every fixed `B>0`.

I independently checked a modern primary statement in Ben Green and Terence Tao, *The Möbius function is strongly orthogonal to nilsequences*, Annals of Mathematics 175 (2012), p. 542, equation (1.1). In their normalization it reads

```text
| E_{n in [N]} mu(n)e(alpha n) | <<_A log^{-A} N
```

uniformly in real `alpha`, and the text immediately identifies this as Davenport's classical result for the linear case.

I also independently verified the official bibliographic metadata for Davenport's original 1937 QJM papers:

- H. Davenport, *On Some Infinite Series Involving Arithmetical Functions*, QJM os-8 (1937), 8--13, DOI `10.1093/qmath/os-8.1.8`;
- H. Davenport, *On Some Infinite Series Involving Arithmetical Functions (II)*, QJM os-8 (1937), 313--320, DOI `10.1093/qmath/os-8.1.313`.

The original Oxford full text is access-restricted in the present environment, so the exact displayed modern primary formulation is the Green--Tao statement, with the original Davenport papers used as verified primary provenance. No stronger modern theorem is needed.

## T04 — coefficientwise convolution audit at every prime power

Set

\[
h_y(n)=\mathbf1_{P^+(n)\le y},\quad h_y(1)=1.
\]

Both `h_y` and `mu` are multiplicative, so it is enough to inspect `(h_y*mu)(p^k)`.

### `p<=y`

For every `j>=0`, `h_y(p^j)=1`. For `k>=1`, only the Möbius exponents `0,1` contribute:

\[
(h_y*\mu)(p^k)
=h_y(p^k)\mu(1)+h_y(p^{k-1})\mu(p)
=1-1=0.
\]

Also `a_y(p^k)=mu(p^k)1_{p>y}=0`.

### `p>y`

For `j>=1`, `h_y(p^j)=0`, hence

\[
(h_y*\mu)(p^k)=\mu(p^k)=a_y(p^k).
\]

At the unit both sides are `1`. Therefore, coefficientwise and without any use of an Euler product outside absolute convergence,

\[
\boxed{a_y=h_y*\mu.}
\tag{T04.1}
\]

Consequently, exactly,

\[
A_y(X;\theta)
:=\sum_{n\le X}a_y(n)e(n\theta)
=
\sum_{\substack{d\le X\\P^+(d)\le y}}
\sum_{m\le X/d}\mu(m)e(dm\theta).
\tag{T04.2}
\]

The floor implicit in `m<=X/d` is part of the exact identity and creates no separate approximation error.

## T05 — small smooth divisor range `d<=sqrt X`

Put `D=X^(1/2)`. If `d<=D`, then

\[
M=X/d\ge X^{1/2}.
\]

Under the task hypothesis `log X asymp L=log N`, one has `log M asymp L`. Applying Davenport uniformly at the phase `d theta` gives, for fixed `B`,

\[
\left|\sum_{m\le X/d}\mu(m)e(dm\theta)\right|
\ll_B \frac{X/d}{L^B}.
\]

Therefore

\[
\text{small-}d
\ll_B
\frac X{L^B}
\sum_{P^+(d)\le y}\frac1d.
\]

The reciprocal mass is exact because only finitely many primes occur:

\[
\sum_{P^+(d)\le y}\frac1d
=
\prod_{p\le y}(1-p^{-1})^{-1}
\ll \log(2y)
\tag{T05.1}
\]

by Mertens' product theorem.

For `y<=alpha0`, `log(2y)<<ell^3`, so choosing `B` with a fixed number of spare powers proves

\[
\boxed{\text{small-}d\ll_A XL^{-A}.}
\tag{T05.2}
\]

No dyadic count is incurred in this direct initial-sum argument.

## T06 — hostile Rankin audit of `d>sqrt X`

For `d>D`, use the trivial inner estimate `<=X/d`. Then

\[
\text{large-}d
\le
X\sum_{\substack{d>D\\P^+(d)\le y}}\frac1d.
\]

Take

\[
\delta=\frac1{2\log(2y)}.
\]

Rankin's trick gives

\[
\sum_{\substack{d>D\\P^+(d)\le y}}\frac1d
\le
D^{-\delta}
\prod_{p\le y}(1-p^{-1+\delta})^{-1}.
\tag{T06.1}
\]

### Finite Euler product

Since `delta log p<=1/2`,

\[
p^\delta-1\ll\delta\log p.
\]

Thus

\[
\sum_{p\le y}p^{-1+\delta}
=
\sum_{p\le y}\frac1p
+O\!\left(\delta\sum_{p\le y}\frac{\log p}{p}\right)
=\log\log y+O(1).
\tag{T06.2}
\]

The prime-power terms with exponent at least `2` contribute `O(1)` uniformly. Indeed the present `delta` is uniformly below `1/2`, so `2(1-delta)>1` with absolute slack. Hence

\[
\boxed{
\prod_{p\le y}(1-p^{-1+\delta})^{-1}
\ll\log(2y).
}
\tag{T06.3}
\]

This directly resolves the task's most important hostile concern: the shifted smooth Euler product is not exponentially large. It is only logarithmic for this choice of shift.

### Rankin decay

Since `D=sqrt X`,

\[
D^{-\delta}
=
\exp\!\left(-\frac{\log X}{4\log(2y)}\right).
\]

Therefore

\[
\boxed{
\text{large-}d
\ll
X\log(2y)
\exp\!\left(-c\frac{\log X}{\log(2y)}\right).
}
\tag{T06.4}
\]

For `y<=alpha0=e^{ell^3}` and `log X asymp L`, the exponent has size `L/ell^3`. Since

\[
\frac{L/\ell^3}{\log L}\asymp\frac{L}{\ell^4}\to\infty,
\]

(T06.4) is `O_A(XL^-A)` for every fixed `A`.

Combining T05 and T06 establishes the Route082 main claim.

## T07 — the actual `y` range and the meaning of “sharp”

The task asks whether

\[
\log y=o(\log X/\log\log X)
\]

is enough. It is, immediately, for the literal absolute choice in T06: then

\[
\frac{\log X}{\log y}\gg \log\log X
\]

by an unbounded factor, so the exponential in T06.4 beats every fixed logarithmic power.

The current cutoff has

\[
\log y\le\ell^3,
\qquad
\ell^3=o(L/\ell),
\]

because `ell^4/L->0`. It is therefore extremely safely inside this sufficient regime.

### Hostile correction: little-`o` is not the absolute frontier

It would be too strong to call the little-`o` condition the sharp range of Rankin's method.

For a fixed requested saving exponent `A`, choose instead

\[
\delta=K_A/\log(2y)
\]

with `K_A` a sufficiently large fixed constant (and treat the finitely many tiny `y` separately). Then `delta log p<=K_A`; the shifted Euler product is still `<<_A log(2y)`. Therefore even

\[
\log y\le C\frac{\log X}{\log\log X}
\]

for a fixed `C` is compatible with arbitrary **fixed** logarithmic saving after choosing `K_A` depending on `A,C`.

For the **fixed-eta Rankin implementation actually audited**, write

\[
U=\frac{\log D}{\log(2y)}.
\]

Taking `delta=K/log(2y)` with `K` fixed after the requested logarithmic exponent is fixed makes the Euler product `<<_K log(2y)` and gives tail decay essentially `exp(-K U)`. Hence arbitrary prescribed fixed logarithmic powers are available whenever `U` is at least a positive constant multiple of `loglog X`, after increasing `K` as necessary. This corresponds to the borderline scale

\[
\boxed{\log y\asymp\log X/\log\log X.}
\tag{T07.1}
\]

Thus the little-`o` condition requested in G153 is sufficient but stronger than necessary; any fixed constant multiple of the borderline is still covered. Conversely, if `log y/(log X/loglog X)->infinity`, then `U=o(loglog X)` and this fixed-`eta` Rankin proof cannot supply every prescribed fixed log power. A more elaborate smooth-number optimization might extend the arithmetic range, but G153 does not claim a necessity theorem beyond the actual Route082 implementation. The promoted `log y<=ell^3` cutoff has overwhelming slack.

## T08 — dyadic localization, endpoints, and slowly varying weights

Let

\[
S_y(T;\theta)=\sum_{n\le T}a_y(n)e(n\theta).
\]

The proof is uniform whenever `log T asymp L` with fixed comparison constants. Therefore a dyadic interval follows exactly by differencing:

\[
\sum_{X<n\le2X}a_y(n)e(n\theta)
=S_y(2X;\theta)-S_y(X;\theta),
\]

and is `O_A(XL^-A)` uniformly in `theta`.

For a `C^1` weight `w` on `[X,2X]`, partial summation gives the bound

\[
\ll_A L^{-A}
\left(
X\|w\|_\infty+
\int_X^{2X}t|w'(t)|dt
\right).
\tag{T08.1}
\]

Thus fixed powers of logarithmic derivative loss, smooth dyadic cutoffs, and ordinary slowly varying weights are absorbed by spare powers in the Davenport exponent.

This does **not** establish the full canonical `lambda_t` for `t>0`. G131's exact formula contains

\[
(q/P^-(q))^{-t},
\]

which depends on the least-prime factor and is not one globally smooth function of `q`. A separate least-prime decomposition would be needed. G153 deliberately makes no such promotion.

## T09 — exact `lambda_0` consequence

At the promoted threshold `alpha0`, G131 gives

\[
\lambda_0(q)=-\mu(q)\mathbf1_{P^-(q)\le\alpha_0}.
\]

Since

\[
a_{\alpha_0}(q)=\mu(q)\mathbf1_{P^-(q)>\alpha_0},
\]

one has exactly

\[
\boxed{\lambda_0(q)=-\mu(q)+a_{\alpha_0}(q).}
\tag{T09.1}
\]

Applying complete Davenport to the first term and T05--T06 to the second gives, whenever `log Q asymp L`,

\[
\boxed{
\sup_\theta
\left|\sum_{q\le Q}\lambda_0(q)e(q\theta)\right|
\ll_A QL^{-A}.
}
\tag{T09.2}
\]

This is a genuine strengthening of the one-variable information available in G131.

## T10 — exact reconciliation with G131's large-mean interval

G131's explicit counterexample to a naively small dyadic mean assumes

\[
\alpha_0<Q,
\qquad
2Q<\alpha_0^2.
\]

With `alpha0=e^{ell^3}`, this forces

\[
Q<e^{2\ell^3},
\qquad
\log Q=O(\ell^3)=o(L).
\]

Therefore G131's interval is necessarily **subpower** in `N` and lies outside the hypothesis `log Q asymp L` used in T09.2.

On that interval G131 has exactly

\[
\lambda_0(q)=-\mu(q)-\mathbf1_{q\text{ prime}}.
\]

Equivalently, the rough term `a_alpha0(q)` equals `-1` on those primes `q>alpha0` and carries the prime-sized mean. The smooth-divisor tail in T06 is not sufficiently long there, so the two statements are perfectly consistent.

## T11 — quantitative failure of naive Hölder/Cauchy closure

The new Fourier lemma is real, but it does not control the special Fourier coefficient forced by the simultaneous prime equation.

For a fixed least prime `p`, a typical long rough-Möbius factor has length `R~N/p`. The new lemma can yield schematically

\[
\|M_p\|_\infty\ll_A (N/p)L^{-A}.
\]

The prime polynomial has

\[
\|S_\Lambda\|_2^2
=\sum_{n\le N}\Lambda(n)^2
\asymp NL.
\]

Using only `L^infty(M_p)` and `L^1(S_Lambda)<=L^2(S_Lambda)` therefore gives

\[
\ll_A
\frac{N^{3/2}L^{1/2-A}}p.
\tag{T11.1}
\]

For fixed small `p`, this contains an `N^(1/2)` power loss relative to the global `N/L` margin; no fixed Davenport logarithmic exponent can absorb it.

The phase-blind Parseval route similarly gives

\[
\|M_p\|_2\|S_\Lambda\|_2
\lesssim
N\sqrt{L/p},
\tag{T11.2}
\]

which exceeds `N/L` by `~L^(3/2)/sqrt(p)` for fixed small `p`.

After Vaughan expansion the true object is

\[
\sum_q\lambda_t(q)
\sum_d\Lambda(d)d^{-t}\gamma(N-qd)\Xi(q,d),
\]

or the exact equation

\[
ab+pcd=N.
\]

The prime `d`/reflected Vaughan factor is tied to the same outer least-prime coefficient. It cannot be regarded as an independent source of cancellation. G131/G146's exact recombination

\[
\sum_{cd=r}\mu(c)c^{-t}\Lambda(d)d^{-t}
=-r^{-t}\mu(r)\log r
\]

shows explicitly that globally multiplying “Möbius cancellation” and “prime cancellation” merely reconstructs the original parity coefficient.

Hence Route082 removes **one-variable long rough-Möbius Fourier pseudorandomness** as an independent obstruction but leaves the fixed-`N`, selector-compatible, pre-Cauchy joint correlation open.

## T12 — hostile verdict and classification

The central Route082 lemma **survives**.

Proved internally from the classical input:

- coefficientwise `a_y=h_y*mu` at every prime power;
- reciprocal smooth mass `<<log(2y)`;
- shifted Rankin product `<<log(2y)` for `delta=1/(2log(2y))`;
- arbitrary-log uniform linear-phase bound for `y<=alpha0`, `log X asymp log N`;
- dyadic and smooth fixed-log-loss variants;
- exact macroscopic `lambda_0` Davenport consequence;
- exact compatibility with G131's subpower mean example.

Qualified/refused:

- `log y=o(log X/loglog X)` is sufficient but not the absolute sharp method frontier;
- no full `lambda_t`, `t>0`, has been proved;
- no power-modulus or simultaneous-prime theorem follows from one-variable Fourier cancellation;
- no Hölder/Cauchy closure of `ab+pcd=N` follows;
- no Goldbach proof follows.

## T13 — files written before finalization

At this stage the only task-owned files are

- `outputs/G153/RESULT.md`;
- `outputs/G153/TRACE.md`.

The final `RESULT.md` hash, scoped git-status check, LWS durable completion reference, and terminal session/Goal state are recorded below after the result file is frozen.

## T14 — final verification and durable completion

After the final range wording was tightened, `RESULT.md` was frozen and hashed with SHA-256:

```text
3406D9A798AF48C243791806597DF4896F5F37B9DC4621980F4269E60C51EEAD
```

A scoped workspace check showed only the untracked task-owned directory `outputs/G153/`, containing exactly `RESULT.md` and `TRACE.md`; no shared synthesis/source file was modified by G153.

The exact LWS completion command was discovered from `python -m lws child-complete --help` and then run with the frozen hash reference. It returned:

- child task: `goldbach-g153-260829`;
- durable status: `completed`;
- generation: `1`;
- protocol revision: `4`;
- completion reference: `outputs/G153/RESULT.md#sha256=3406D9A798AF48C243791806597DF4896F5F37B9DC4621980F4269E60C51EEAD`;
- legacy task state: `COMPLETED`.

`RESULT.md` was not modified after the hash was computed. No Lean/lake command was used. No push was performed.
