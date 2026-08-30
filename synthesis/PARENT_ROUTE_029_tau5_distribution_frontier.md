# Parent Route 029 — the pure fivefold block sits on the known `tau_5` distribution frontier

Date: 2026-08-29

Status: **literature-mismatch certificate + exact identification of the local divisor block. No new distribution theorem is proved.**

## 1. The Route025 pure sector is a localized higher-divisor block

In the pure `j=5` Heath--Brown sector

\[
m_1=\cdots=m_5=1,
\]

the integer-side coefficient is

\[
\sum_{n_1\cdots n_5=n}\log n_1.
\]

Without dyadic localization this equals

\[
\frac{\tau_5(n)}5\log n.
\]

Inside the canonical dyadic cell `n_i~x^(1/5)`, it is the corresponding localized fivefold divisor convolution, with one logarithmic factor. Thus Route025's difficult block is genuinely a localized `tau_5` arithmetic-progression problem, not merely an artifact of prime decomposition notation.

## 2. Known pointwise distribution does not reach square root for `tau_5`

Current literature summaries for generalized divisor functions record the classical pointwise exponents

\[
\theta_4=1/2,
\qquad
\theta_5=9/20,
\qquad
\theta_6=5/12,
\]

with only `tau_2` and `tau_3` known pointwise beyond `1/2`.  In particular the classical Friedlander--Iwaniec bound for `tau_5` is

\[
\boxed{\theta_5=9/20<1/2.}
\]

The same literature explicitly lists `theta_k>=1/2` for `k>=5` as open in the general pointwise problem.

For averaged-modulus Bombieri--Vinogradov type distribution, general theorems cover `k>=4` below `1/2`; reaching or exceeding `1/2` for general `tau_k`, `k>=4`, is likewise not an off-the-shelf theorem.

Primary/current reference checked by parent: *Generalized divisor functions in arithmetic progressions: I* (Journal of Number Theory; its introductory tables summarize the best known pointwise and averaged exponents and references to Friedlander--Iwaniec, Heath-Brown, Fouvry--Kowalski--Michel, etc.).

## 3. Consequence for Route025

Therefore the tempting continuation

> “after cross-`j` regrouping the hard sector is only `tau_5`, so use a known divisor-function AP theorem beyond square root”

is invalid.  There is no general such theorem.

Our problem is **more structured** than the general `tau_5` problem:

- moduli are restricted to balanced semiprimes `q=pr`;
- the relevant coefficient is localized to five comparable factors;
- the residue is the fixed Goldbach-size residue `a~x`;
- only a signed/weighted modulus aggregate may ultimately be needed, not a pointwise asymptotic for every modulus.

Hence the general `tau_5` frontier is a mismatch certificate, not a formal impossibility result for the Goldbach-specific family.

## 4. Relation to Routes025--028

- Route025 shows ordinary within-layer regrouping still leaves a joint balanced-semiprime obstruction.
- Route026 shows an ideal true-family-size semiprime character large sieve saves two logs but Route006's `log d` costs one back.
- Route027 proves a generic quadratic large sieve cannot improve below family size.
- Route028 identifies the fully balanced semiprime layer as the unique even-parity layer logarithmically critical under such generic estimates.

Route029 adds that the integer-side pure fivefold coefficient itself lies at a known distribution frontier.  Thus the missing theorem is naturally expected to be genuinely multilinear/signed or semiprime-specific, rather than a forgotten standard divisor-function estimate.

## 5. Classification

- pure `m_i=1,j=5` coefficient is localized `(log n) tau_5(n)/5`: **exact after summing dyadic cells; localized cell is an exact fivefold divisor convolution**;
- a general pointwise `tau_5` exponent beyond `1/2` is known: **false**;
- classical recorded `tau_5` pointwise exponent `9/20`: **literature fact**;
- general averaged `tau_k`, `k>=4`, beyond-square-root theorem is available: **not in the checked literature; square-root-or-better remains a frontier**;
- balanced-semiprime/localized `tau_5` may be easier than general `tau_5`: **open interface**;
- Goldbach conjecture: **open**.
