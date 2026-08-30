# G370 TRACE — hostile hardness audit of the all-small multilinear core

Date: 2026-08-30  
Durable child: `goldbach-g370-260830`  
Logical session: `s_b5eee8e3f89c90190c4717cd`

## 0. Durable-session / registry repair

The requested first bind

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g370-260830 --session-id s_b5eee8e3f89c90190c4717cd
```

initially failed with `unknown child dispatch: goldbach-g370-260830`.

Read-only registry inspection showed that an ordinary task row with that task id had already been inserted, but it was an inert orphan:

- state `QUEUED`;
- no `worker_protocol_tasks` row;
- no `child_dispatches` row;
- no `child_spawn_attempts` row;
- no `task_jobs` row;
- no worker;
- no LSM session;
- its cwd string was encoding-corrupted.

Neighboring G3xx children were official dispatches under parent `goldbach-main-260828`. After an exact transaction rechecked all the above invariants, only the orphan G370 task row was deleted. G370 was then recreated via the official `child-create` interface, with child key `g370`, correct UTF-8 workspace, same durable task id, and web-project lineage. Dispatch id: `dispatch_af1b1f14f47e402c`; prompt SHA-256: `87931324444dc27ae9af6439645593f683a7abe6b3f7c40cc2e61075ed86c34a`.

The bind then succeeded. No browser action, sibling child mutation, Git mutation, reset/clean, Lean/lake, or push was performed.

## 1. Task and source reading

Read:

- `tasks/G370.md`;
- `00_RESEARCH_PROTOCOL.md`;
- parent Routes 111, 121, 129, 130, 135, 139, 142, 145, 146;
- `tasks/G356.md` and `outputs/G356/RESULT.md` (G370 is a hostile follow-up, not an independent duplicate, so the sibling-output prohibition does not apply);
- neighboring task packets G369 and G371--G376 only to identify the wave-5 division of labor.

The task guardrail that DRZ arXiv:2601.00292 v1 is withdrawn/unusable was honored; it was not used.

External theorem actually used: Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351--372. Independently read the cached publisher PDF `outputs/G206/sources/baker_2012_prime_kloosterman.pdf`, SHA-256

`2B1B0690E08489B077BB632FEF2D6EA777EBE6684DC02EFE5D6AF9E67127CBDA`.

Printed p.352, Theorem 2 defines

\[
S_q(a;x)=\sum_{x<p\le2x\atop (p,q)=1}e_q(a\bar p)
\]

and proves

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll (Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon
\]

for

\[
Q^{1/2}\le x\le2Q.
\]

The proof's short interval form, equation (3.1), printed p.362, uses primes in `(x,(1+beta)x]` with the same `Q^(1/2)<=x<=2Q` ambient assumption. Thus smoothing/shortening does not make strict peeled-prime lengths below `Q^(1/2)` legal.

## 2. Re-derivation of the all-small peel obstruction

Let `kappa=mu*mu`. On squarefree `u`,

\[
\kappa(u)=(-2)^{\omega(u)}.
\]

The exact prime-only logarithmic identity is

\[
\kappa(u)=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p.
\]

This was rederived directly from `sum_{p|u} log p=log u` and checked finitely. Therefore if every prime factor of `u` lies below the Baker threshold, summing the entire all-small peel gives exactly `kappa(u)`. There is no gain from the peel weight itself.

## 3. Re-derivation of balanced factorability

For squarefree `u>1` with `P^+(u)<sqrt(u)`, define one deterministic selector as follows.

1. If a prime factor lies in `[u^(1/3),u^(1/2))`, take the least such prime as `d` and put `e=u/d`.
2. Otherwise order the prime factors increasingly and multiply until the product first reaches `u^(1/3)`; call that product `d`, and set `e=u/d`.

Then exactly

\[
u^{1/3}\le d,e\le u^{2/3},\qquad (d,e)=1.
\]

For squarefree `u`, multiplicativity on coprime factors gives

\[
\kappa(u)=\kappa(d)\kappa(e).
\]

In the primitive H5 layer `g=h=v=1`, `u~M>A`, while the all-small condition is `P^+(u)<A^(1/2)<u^(1/2)`, so this lemma applies throughout any fixed-margin `beta>alpha` cell.

## 4. Canonical-selector coupling

Define `Xi_{A,M}(d,e)` to be the indicator that

- `u=de` is in the selected dyadic `M` interval;
- `u` is squarefree;
- `P^+(u)<A^(1/2)`;
- `(d,e)=1`;
- `(d,e)` is the unique deterministic balanced split selected above.

Then the all-small coefficient is represented exactly by

\[
\kappa(d)\kappa(e)\Xi_{A,M}(d,e).
\]

`Xi` is not an ordinary product `xi_1(d)xi_2(e)`: its choice depends on the complete prime anatomy of `de` and thresholds depending on the product. A finite toy H5-like cell (`A=5000`, `7000<=u<=30000`) gave the two selected entries

\[
(23,305),\qquad(67,105),
\]

while both cross entries are absent from the selector support, a direct rank-one-product contradiction. This is only a finite witness, not an asymptotic tensor-rank lower bound, but it certifies that replacing `Xi` by a single separated coefficient pair is algebraically false.

## 5. Coefficient-blind separated reciprocal bound

For fixed reduced primitive `(a,K)`, assume optimistically that `Xi` could be separated for free and `D,E<a`. The kernel

\[
e_a(K\bar d\bar e)
\]

is a finite Fourier matrix after inversion. Orthogonality gives

\[
\left|\sum_{d\sim D}\alpha_d\sum_{e\sim E}\beta_e e_a(K\bar d\bar e)\right|
\le a^{1/2}\|\alpha\|_2\|\beta\|_2.
\]

With `DE~M` and divisor-bounded coefficients this is at best `(aM)^(1/2)N^{o(1)}`. Route125's primitive Poisson prefactor and material-frequency count cancel (`N/(AM)` times `AM/N`), so restoring the whole `a~A` family gives

\[
A^{3/2}M^{1/2}N^{o(1)}.
\]

Writing `A=N^alpha`, `M=N^beta`, this is sub-`N` only when

\[
3\alpha+\beta<2.
\]

At `alpha=1/2` this requires `beta<1/2`, missing the entire post-Route135 H5 exterior. Exact endpoint exponents:

\[
\beta=10/19\Rightarrow 77/76,
\qquad
\beta=13/24\Rightarrow49/48.
\]

This is a method-specific no-go for coefficient-blind separated orthogonality, not an impossibility theorem for arithmetic `kappa(d)kappa(e)`.

## 6. Endpoint atom after relaxing the selector

The Route125 physical log-lift is

\[
-\sum_{ab+mf=N}\mu(a)\kappa(m)
\frac{\log b\log f}{\log(mf)}W.
\]

Opening the full convolution `kappa(m)=sum_{de=m}mu(d)mu(e)` gives exactly

\[
-\sum_{ab+def=N}\mu(a)\mu(d)\mu(e)
\frac{\log b\log f}{\log(def)}W(a,b,de,f).
\]

The `d=1` cell is therefore

\[
-\sum_{ab+ef=N}\mu(a)\mu(e)
\frac{\log b\log f}{\log(ef)}W(a,b,e,f),
\]

a fixed-target two-Mobius lifted correlation. The `e=1` endpoint is symmetric.

There is a stronger coefficient identity after the complete `m/f` partition is recombined without the all-small restriction. For each `y>1`,

\[
\sum_{ef=y}\mu(e)\log f=\Lambda(y),
\]

so the global `d=1` fiber equals

\[
-\frac{\Lambda(y)}{\log y}.
\]

This is a prime-Mobius / Goldbach-strength face after restoring the outer `mu(a)` variable. Important limitation: inside the **restricted all-small sector** the endpoint is instead the truncated divisor sum with `P^+(e)<A^(1/2)`, not the full `Lambda(y)`. G370 therefore does not claim that the exact canonical all-small packet itself already contains the full prime atom.

## 7. Linear-span localization criterion

For any fixed finite factorization packet, write `T_N(omega)` for the linear form obtained by multiplying the `(d,e)` coefficient by a multiplier `omega(d,e)` while preserving all other signs and variables.

If a theorem gives `|T_N(w)|<=E_N` for every `w` in a class `W`, and the endpoint selector

\[
\delta_1(d,e)=1_{d=1}
\]

can be written as

\[
\delta_1=\sum_i c_i w_i,
\qquad w_i\in W,
\qquad \sum_i|c_i|\le L^C,
\]

then linearity gives immediately

\[
|T_N(\delta_1)|\le L^C E_N.
\]

Thus any ordinary localization theorem on the **full** `mu*mu` factorization whose multiplier span contains the endpoint has inherited the fixed-target endpoint problem. A standard dyadic partition covering all `d>=1` has an endpoint block `[1,2)`, hence contains `d=1` exactly.

But this implication must not be overstated. On the exact canonical selector support,

\[
d,e\gg M^{1/3},
\]

so `delta_1` vanishes identically. Dyadic localization *within `Xi` while retaining `Xi`* does not linearly recover `d=1`. Such a coupled local theorem is logically weaker than a theorem for the complete convolution coefficient class.

## 8. Minimal theorem that genuinely avoids the endpoint

For one primitive all-small H5 cell define

\[
H:=AM/N,
\]

and let `W_{a,j}(d,e)` denote the exact inherited Route125 smooth Poisson amplitude, including logarithmic normalization, with the already-standard polylogarithmic derivative/Fourier truncation. The minimal new theorem target is the single fixed signed aggregate

\[
\mathfrak C_{\Xi}(N;A,M)
:=\frac1H
\sum_{0<|j|\ll H L^{C_0}}
\sum_{a\asymp A}\mu(a)
\sum_{\substack{d,e\\(a,de)=1}}
\kappa(d)\kappa(e)\Xi_{A,M}(d,e)
W_{a,j}(d,e)
 e_a(Nj\overline{de}).
\]

The desired statement is

\[
\boxed{\mathfrak C_{\Xi}(N;A,M)=o(N/\log N)}
\]

uniformly for every fixed even adversarial `N`, in a nonempty post-Route135 region (at `A~N^(1/2)`, `beta>10/19`), with all inherited gcd/nonprimitive/dyadic families either included in the definition or separately restored with an explicit ledger.

Crucially, this theorem should be asserted only for the **one exact selector-weighted coefficient matrix**, or for a multiplier class whose linear span is proved not to recover the full-convolution endpoints. No ordinary promise of uniformity under selector removal, arbitrary separated `d/e` multipliers, or positive `L1/L2` domination is part of the minimal target.

A theorem per balanced `(D,E)` dyadic box is also logically safe if `Xi` is retained in every box; it is stronger than the single aggregate but still does not expose `d=1`. The genuinely dangerous step is not dyadic bookkeeping by itself, but replacing the coupled selector by a localization-stable full factorization class.

## 9. Exact finite checker

Created `outputs/G370/check_g370.py`. It checks:

- `kappa*log = -mu log` coefficientwise for `y<=1000`;
- the `d=1` endpoint `mu*log=Lambda` for `y<=1000`;
- the squarefree prime-peel identity for `u<=5000`;
- the balanced factorization for every squarefree `u<50000` with `P^+(u)<sqrt(u)` (4400 cases);
- `(d,e)=1` and `kappa(u)=kappa(d)kappa(e)`;
- a concrete non-product canonical-selector witness;
- exact fractions `77/76` and `49/48`.

Run result: `G370 exact finite checks passed`.

## 10. Research conclusion to carry into RESULT

The balanced-factorization proposal is neither a closure nor a dead end by pure algebra.

- It **does** remove the naive convolution endpoint if one keeps the canonical selector exactly.
- It **does not** make the coefficient separable, and the coefficient-blind two-factor Fourier bound is too weak in H5.
- Relaxing back to a standard full `mu*mu` factorization makes the endpoint reappear exactly.
- Therefore the first honest missing object is a selector-coupled multilinear reciprocal theorem at fixed `N`, not another ordinary separated/dyadic theorem advertised without its multiplier span.

Goldbach remains OPEN.
