# Route283 — candidate I30 trimmed shifted-level two-Kuznetsov core

Status: **ONE-CHILD CANDIDATE / PARENT-CHECKED EXPONENT LEDGER after G616.** I30 and Goldbach remain OPEN.

Start from hostile-certified Route252 primitive far core and the parent-checked common-reciprocal identity of Route269. Write

\[
a=l_1m_1,\qquad b=l_2m_2,\qquad d=a-b,
\]

with `a,b\asymp P`, `(a,b)=1`, and retain the balanced factorization coefficient. The completed primitive kernel is

\[
\frac{P}{ab}\sum_k W_{a,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b).
\]

The natural normalized family scale is `P^{3+o(1)}` and the sufficient target is `P^{11/4-\delta+o(1)}`.

## New elementary component reductions
G616 proves the following before invoking any new spectral theorem.

1. **Sparse dual-frequency deletion.** Any selected `k`-set with
   \[
   |\mathcal K|\le P^{3/4-\eta}
   \]
   contributes at most
   \[
   \boxed{P^{11/4-\eta+o(1)}}.
   \]
   Hence the hard core may impose `|k|>P^{3/4-\eta}` and may discard arbitrary exceptional `k`-sets of that cardinality.

2. **Numerator-gcd deletion.** With
   \[
   H_A=(A,a)(A,b),
   \]
   one has
   \[
   \boxed{\mathcal M(H_A)\ll P^{3+o(1)}H_A^{-1}}.
   \]
   Thus `H_A\ge P^{1/4+\eta}` is subcritical and the survivor may assume
   \[
   (A,a)(A,b)\le P^{1/4+o(1)}.
   \]

3. **Large `(A,k)` deletion.** The set of `|k|\ll P` with `(A,k)\ge P^{1/4+\eta}` has cardinality at most `P^{3/4-\eta+o(1)}`, so it is removed by item 1.

Together with Route252, the candidate hard packet therefore has

\[
|d|>P^{3/4-\eta},\qquad |k|>P^{3/4-\eta},
\]

\[
(A,a)(A,b)\le P^{1/4+o(1)},\qquad (A,k)\le P^{1/4+o(1)},
\]

while preserving both balanced factorizations and the shifted levels `b,b+d`.

Parent arithmetic independently rechecked the critical exponents: `2+3/4=11/4`, `3-1/4=11/4`, the natural-to-target deficit is `1/4`, and the same-`b` energy diagonal `P^{5+o(1)}` lies below the proposed `P^{11/2-2\delta+o(1)}` energy target.

## Current theorem target
No source-legal chain found by G616 using standard two-Kuznetsov, delta-symbol separation, current spectral reciprocity, or fixed/common-modulus product-of-Kloosterman theorems proves the needed gain while retaining the additive level relation and the original balanced coefficient.

A sufficient new theorem is a shifted-level energy/correlation estimate for

\[
\mathcal C_{d,k}=\sum_b \Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b)
\]

such as

\[
\sum_{d,k}|\mathcal C_{d,k}|
\ll P^{15/4-\delta+o(1)}
\]

or the stronger

\[
\sum_{d,k}|\mathcal C_{d,k}|^2
\ll P^{11/2-2\delta+o(1)}.
\]

These are not proved here. Route283 is a sharpened theorem interface, not an I30 deletion theorem.
