# G1064 RESULT — exceptional quadratic quarter-power endpoint audit

Date: 2026-09-02
Target: one fixed adversarial sufficiently large even integer N

## Verdict

\[
\boxed{\textbf{NO-GO for a fixed conductor-power endpoint saving; H4 remains OPEN.}}
\]

G1064 audits whether the synchronized exceptional real character at the exact physical scale

\[
K\asymp q_*^{1/4}
\]

can yield the missing uniform saving

\[
q_*^{-\delta}
\]

needed to delete the H4 endpoint after G939/G940 restoration.

The answer is negative with current source-legal technology. The strongest audited endpoint result remains the G1059 conductor-log saving

\[
(\log q_*)^{-1/100},
\]

which is genuine but insufficient for the full H4 restoration budget.

## Main findings

### 1. Exceptional-zero large-sum route

The Deuring--Heilbronn + Granville--Soundararajan mechanism is valid only in the amplitude range

\[
\mathcal N\le (\log x)^{1/100},
\]

where

\[
|S(x,\chi_*)|=x/\mathcal N.
\]

At

\[
x\asymp q_*^{1/4},
\]

this produces only logarithmic saving. It cannot reach

\[
\mathcal N=q_*^\delta.
\]

Therefore the route cannot provide the fixed conductor-power theorem required by G1000/G1059 successor criteria.

### 2. Derivative channel obstruction

The H4 residue exposes

\[
L'(\beta_*-2i\tau,\chi_*),
\]

not \(L(\beta_*-2i\tau,\chi_*)\). Since the exceptional zero is simple,

\[
L(\beta_*,\chi_*)=0,\qquad L'(\beta_*,\chi_*)\ne0.
\]

Hence the exceptional zero itself does not create a free cancellation factor in the physical k-sum.

### 3. Functional-equation / dual completion route

Smooth Poisson completion does not solve the endpoint. At the transformed length scale the Burgess exponent ledger leaves a positive conductor defect:

\[
\frac{(r-1)^2}{4r^2}>0.
\]

The best fixed moment still loses a conductor power. No hidden endpoint cancellation was found.

### 4. Special quadratic structure

Quadraticity is already fully exploited by:

- almost cube-free conductor decomposition;
- bounded 2-adic splitting;
- Burgess applicability.

It removes the modulus-shape obstruction but does not remove the quarter-power barrier.

### 5. Stronger exceptional-character machinery

Matomaki--Merikoski style lacunarity methods exploit exceptional-character structure, but their current interfaces depend on exceptional depth and sieve parameters. They do not supply a uniform exact-quarter-power fixed conductor-power estimate for the literal physical interval sum.

## Sharp successor theorem

Any one of the following would close the missing endpoint component:

1. Uniform physical-cell estimate

\[
|S_A(K;m)|\ll q_*^{-\delta}K^{1-\beta_*}(\log K)^C;
\]

for fixed \(\delta>0\).

2. More generally a factor \(E(q_*,N)\) satisfying

\[
-\log E(q_*,N)\gg_A \log\log N
\]

uniformly on the synchronized exceptional corridor.

No such theorem is currently established here.

## Final status ledger

| Claim | Status |
|---|---|
| G1059 \((\log q_*)^{-1/100}\) endpoint gain | PASS |
| fixed-r Burgess endpoint power saving | FAIL |
| exceptional zero alone gives power saving | FAIL |
| quadratic structure closes endpoint | FAIL |
| Poisson/dual completion closes endpoint | FAIL |
| fixed conductor-power successor theorem | OPEN |
| H4 | OPEN |
| Binary Goldbach | OPEN |

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
