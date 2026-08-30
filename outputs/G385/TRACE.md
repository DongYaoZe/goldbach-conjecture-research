# G385 TRACE — prime-selector / component-to-anatomy audit

Status while working: **positive exact selector lemma found; Route149-dependent anatomy promotion remains conditional on Route149 itself surviving its separate hostile audits. Goldbach OPEN.**

## 0. Protocol / isolation

Durable child: `goldbach-g385-260830`.

New Goal-mode logical session:

- session `s_03e6a0e610dac396bad54217`
- active run `r_fd5c13a883c09935acc6394c`

Bound with

`PYTHONPATH=src python -m lws child-bind-session goldbach-g385-260830 --session-id s_03e6a0e610dac396bad54217`.

Read independently:

- `00_RESEARCH_PROTOCOL.md`, SHA256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G385.md`, SHA256 `b3f5b6bb64f55feae34c3ab6a21201342a02de7bd589138c78883956cbc911b2`;
- Routes139, 143, 146, 147, 148, 149, 150, 152;
- a freshly downloaded primary copy of Fouvry--Shparlinski 2011.

No sibling RESULT/TRACE was needed. No Lean/lake. No push. All writes are under `outputs/G385`.

Primary source cache:

- `sources/fouvry_shparlinski_2011.pdf`
- SHA256 `DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`

I extracted/visually checked printed pp.294--295. The source defines

\[
\mathfrak S(a,q,\beta,L,M,(M_\ell))
=
\sum_{\ell\le L\atop(\ell,q)=1}
\left|
\sum_{m\le M_\ell\atop(m,q)=1}
\beta_m e_q(a\bar\ell\bar m)
\right|,
\]

where `(beta_m)_{m<=M}` is one fixed arbitrary complex sequence, independent of the outer variable `ell`, and only `||beta||_infty` enters Lemma 2.4. The source explicitly allows arbitrary cutoffs `1<=M_ell<=M` and assumes `L,M<=q`. This is the exact selector-facing interface.

## 1. What must be fixed

On the primitive squarefree core Route139 has

\[
\kappa(u)=(-2)^{\omega(u)}
\]

and for each prime `p|u`

\[
\kappa(u)=-2\kappa(u/p).
\tag{T1}
\]

The familiar logarithmic identity

\[
\kappa(u)=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p
\]

is just the weighted average of (T1) with weights `log p/log u`.

A tagged-prime component theorem does not by itself delete the `u`-fiber, because the log identity includes every prime divisor. G385 asks whether one can instead choose only theorem-good divisors without making the residual coefficient depend on the outer prime.

## 2. Raw largest-prime / first-crossing selectors

### Largest prime

The deterministic selector

\[
\lambda_p^{\max}(u)=1_{p=P^+(u)}
\]

gives, after `u=pr`,

\[
\lambda_p^{\max}(pr)=1_{P^+(r)<p}.
\]

Thus the inner residual coefficient would be `kappa(r) 1_{P^+(r)<p}`, which depends on the outer `p`; it is not literally a legal Lemma-2.4 `beta_r`.

A finite-rank localization is not cheap. Restrict to interlacing outer primes

`p=(7,13,19,29)`

and one-prime residuals

`s=(5,11,17,23)`.

The incidence matrix `1_{s_j<p_i}` is

\[
\begin{pmatrix}
1&0&0&0\\
1&1&0&0\\
1&1&1&0\\
1&1&1&1
\end{pmatrix},
\]

of rank 4. The same construction at theorem scale gives rank growing like the number of available primes, so no exact `N^{o(1)}` *finite discrete* tensorization exists for the raw moving threshold.

This does not prove that a Perron/continuous integral is impossible; it proves only that the naive coefficient is illegal and a cheap finite tensor split cannot repair it automatically.

### First crossing

Choosing the first prime after a threshold `T` forces

\[
1_{\text{no prime factor of }r\text{ in }(T,p)}.
\]

Again the endpoint moves with `p`. For interlacing primes the matrix is upper triangular of full rank; `check_selector.py` verifies an exact rank-4 witness. Same conclusion: raw insertion into Lemma 2.4 is illegal.

## 3. Exact positive selector

Let `G` be any deterministic set of **theorem-good primes**, normally a union of dyadic prime cells lying a fixed distance inside component-theorem ranges. Define

\[
\Omega_G(u)=\#\{p\mid u:p\in G\}.
\]

For every squarefree `u>1` define the global weighted selector

\[
\boxed{
\lambda_p(u)=
\begin{cases}
\displaystyle \frac{1_G(p)}{\Omega_G(u)},&\Omega_G(u)>0,\\[6pt]
\displaystyle \frac1{\omega(u)},&\Omega_G(u)=0,
\end{cases}
\qquad p\mid u.
}
\tag{T2}
\]

Then exactly

\[
\sum_{p\mid u}\lambda_p(u)=1.
\tag{T3}
\]

Combining (T1) and (T3),

\[
\boxed{
\kappa(u)
=-2\sum_{p\mid u}\lambda_p(u)\kappa(u/p).
}
\tag{T4}
\]

This is an exact replacement for the all-prime logarithmic peel.

### Good branch factorization

If `p in G`, `u=pr` is squarefree, and `Omega_G(u)>0`, then

\[
\boxed{
\lambda_p(pr)=\frac1{1+\Omega_G(r)}.
}
\tag{T5}
\]

Therefore the residual coefficient is

\[
\boxed{
\beta_r^{(G)}
=\mu^2(r)\frac{\kappa(r)}{1+\Omega_G(r)},
}
\tag{T6}
\]

which is completely independent of the outer prime `p`, the modulus `q`, and the Poisson frequency. Moreover

\[
|\beta_r^{(G)}|\le |\kappa(r)|\le 2^{\omega(r)}\le\tau(r)=r^{o(1)}.
\]

Thus it lies exactly in Fouvry--Shparlinski Lemma 2.4's arbitrary `ell^infty` coefficient slot.

### No-good fallback branch

If `Omega_G(u)=0`, then all prime divisors are outside `G` and for `u=pr`

\[
\lambda_p(pr)
=\frac{1_{\Omega_G(r)=0}}{1+\omega(r)}.
\tag{T7}
\]

This is also a one-variable residual coefficient. Hence (T2) is a **global** partition of unity, not merely a partial definition on the good anatomy.

The point is that the theorem-good branch is supported only on theorem-good outer primes whenever at least one such divisor exists. Hard small tags of the same `u` receive coefficient zero.

## 4. The `p|r` diagonal

The exact squarefree reindexing has `p\nmid r`. Lemma 2.4 does not encode this relation in `beta_r`. Enlarge to all squarefree `r` and subtract the diagonal `p|r`.

For one cell `p~P`, `r~R`, the number of diagonal pairs is `O(R N^{o(1)})`, because `r=ps`. Restoring the modulus family costs

\[
Q R N^{o(1)}.
\]

At the Route149 root `Q=N^{1/2}`, `R=N^{\beta-\tau}`. Every Route149-good cell satisfies `R<Q` by fixed margin, so

\[
Q R=N^{1/2+\beta-\tau}<N^{1-\delta}.
\]

At the lowest integrated threshold `tau=3 beta-3/2`, the exponent is `2-2 beta<1` for every fixed `beta>1/2`. Thus the diagonal is power-saving and does not reintroduce forbidden outer-prime dependence.

## 5. Log-partition and randomized/tensorizable variants

The uniform selector (T2) is already enough. I nevertheless tested the requested variants.

### Piecewise-constant log partition

If positive weights are constant on each outer dyadic cell, say `w(p)=w_j` on cell `j`, then

\[
\lambda_p(u)=\frac{w(p)}{\sum_{s\mid u,s\in G}w(s)}
\]

gives for `p` in fixed cell `j`

\[
\lambda_p(pr)=\frac{w_j}{w_j+W_G(r)},
\]

which again depends only on `r` after the cell is fixed.

### General smooth positive weights

For arbitrary positive `w`, put

\[
W_G(r)=\sum_{s\mid r,s\in G}w(s).
\]

Then exactly

\[
\boxed{
\frac{w(p)}{w(p)+W_G(r)}
=\int_0^\infty w(p)e^{-t w(p)}e^{-tW_G(r)}\,dt.
}
\tag{T8}
\]

This is a continuous rank-one tensorization. The inner coefficient

`kappa(r) exp(-t W_G(r))`

is independent of the outer prime and is no larger than `|kappa(r)|`. For a polynomially bounded weight ratio the integral of the outer supremum costs at most logarithmically, hence only `N^{o(1)}`.

The original log weight is a special case:

\[
\frac{\log p}{\log p+\log r}
=\int_0^\infty (\log p)p^{-t}r^{-t}\,dt.
\]

### Randomized selector

Choosing a theorem-good divisor at random uniformly gives selection probability exactly `1/Omega_G(u)`, i.e. (T2). More generally, exponential clocks of rates `w(p)` select `p` with probability `w(p)/sum w`; identity (T8) is the deterministic integral representation of that probability. No probabilistic error term is needed: only the exact expectation weights are used.

## 6. Component-to-anatomy lemma

Suppose a set `G` is a union of `O(log N)` dyadic prime cells and, on each cell, the tagged prime component has a fixed-power bound **uniformly for every residual coefficient `c_r` with `|c_r|<=N^{o(1)}`**, with the inherited smooth weights and cutoffs. Then the entire squarefree `u`-anatomy with

\[
\Omega_G(u)>0
\]

has the same fixed-power deletion after replacing `kappa(r)` by (T6), summing the cells, and adding the power-saving `p|r` diagonal.

This is a proved algebra/interface lemma. It does not depend on Route149 being ultimately certified; Route149 is one prospective source of the required coefficient-stable component bounds.

For Baker/Route143 cells, the same reweighting is harmless because those arguments restore the residual family absolutely; dividing the residual coefficient by `1+Omega_G(r)` can only improve that restoration.

## 7. Consequence if Route149 survives its own hostile audits

Route149 candidate gives, at the primitive squarefree root,

\[
I_1=(3\beta-3/2,\,2-3\beta),
\qquad
I_2=(4\beta-2,\,3/2-2\beta),
\]

for `1/2<beta<7/12`, with fixed margins.

Therefore, conditional only on Route149's component theorem being certified, G385 upgrades it to:

> every squarefree `u~N^beta` containing at least one prime divisor whose exponent `tau` lies in `I_1 union I_2` is deleted as an entire `u`-fiber.

For `beta<4/7`, the union is

\[
(a,b)=(3\beta-3/2,\,3/2-2\beta),
\qquad a+b=\beta.
\]

The no-good complement has no prime divisor in `(N^a,N^b)`. Since `2b>beta` in this range, it has one of two forms (away from theorem-boundary collars):

1. all prime factors are at most `N^a`;
2. there is a unique prime factor `p>=N^b`, and the residual product is at most `N^{beta-b}=N^a`.

So Route149 + G385 collapses a wide tagged-prime family to an exact small-core / one-large-prime anatomy.

## 8. Integrated current-H5 consequence (conditional on Route149)

Use Route150's current tagged-component map and include the already certified Baker/Route143 cells in `G`.

Let

\[
a=3\beta-3/2,
\qquad
b=3/2-2\beta,
\qquad
c=12\beta-6.
\]

### `10/19<beta<15/28`

Route150 says Route149 + certified Baker/Route143 covers every tagged scale `tau>a`. The selector therefore upgrades this to:

\[
\boxed{P^+(u)\le N^{a+\varepsilon}}
\]

for every surviving primitive squarefree `u`-fiber. More concretely, after fixing a theorem margin `eps>0`, any `u` having a prime divisor `p>N^{a+eps}` is deleted; only the very-small-prime smooth core and the fixed boundary collar remain.

At `beta=10/19`, `a=3/38`.

### `15/28<beta<13/24`

The tagged survivor scales in Route150 are `tau<=a` and the middle collar

\[
b\le\tau\le c.
\]

Hence, after the selector, every surviving `u` has all prime factors in those survivor scale sets (up to fixed boundary collars). Since

\[
2b-\beta=3-5\beta>0
\]

through this range, there is at most one middle-collar prime. If it exists, its residual product has exponent at most

\[
\beta-b=a.
\]

Thus the remaining anatomy is exactly:

1. the all-small core `P^+(u)<=N^{a+margin}`, or
2. one middle-collar prime `p~N^tau`, `b<=tau<=c`, times an all-small residual `r<=N^{a+margin}`.

At `beta=15/28`, `b=c=3/7`, so the middle collar is born from a point. At `beta=13/24`, `a=1/8`, `b=5/12`, `c=1/2`; the strict endpoint itself is not claimed.

This is the intended component-to-anatomy gain: hard tiny prime tags of a fiber no longer survive merely because the all-prime log identity also contains them.

## 9. Exact checker

`outputs/G385/check_selector.py` verifies:

- the global partition of unity and exact kappa identity for 3041 squarefree `u<5000`;
- the factorization `lambda_p(pr)=1/(1+Omega_G(r))` on the good branch;
- the coefficient-compatible no-good fallback;
- full-rank moving-threshold matrices for largest-prime and first-crossing raw selectors;
- exact Route149/Route150 fractions and structural identities;
- power saving of the `p|r` diagonal at the critical lower threshold.

The checker exits with `all exact checks passed`.

## 10. Guardrails

- The selector lemma is **proved_lemma**.
- Anatomy deletion using Route149 remains **conditional on/promotable with Route149's own component certification**; G385 does not certify Route149's pending exact-weight hostile checks.
- The result is for the primitive squarefree peeled core. It does not by itself solve nonprimitive, nonreduced, squarepart, or `u=1` layers.
- The all-small residual core remains a live theorem target; the selector localizes it rather than solving it.
- Goldbach remains OPEN.
