# PARENT ROUTE 167 — finite-depth low-prime recursion after Route166

Date: 2026-08-30
Status: **MIXED: exact recursion + parent-proved all-low lemma; high-exit prefix stability candidate. Goldbach OPEN.**

This route imports and continues independent I30 in the current main line.

## 1. Exact finite-depth recursion

For squarefree reflected `y>1`,
\[
\mu(y)=-\sum_{q\mid y,\ q\ \mathrm{prime}}
\frac{\log q}{\log y}\mu(y/q).
\]
Fix
\[
R=\exp((\log\log(3N))^3)
\]
and iterate to one fixed depth `k`. Classify each next peeled prime as low (`q<=R`) or high (`q>R`). Group the first `j` low choices by their unordered squarefree product
\[
c=q_1\cdots q_j,
\qquad \omega(c)=j,
\qquad P^+(c)\le R.
\]
Let `A_j(c;y)` be the sum of the ordered logarithmic branch weights over all permutations of the prime set of `c`.

The exact grouped decomposition is
\[
\boxed{
\begin{aligned}
\mu(y)
={}&\sum_{0\le j<k}
\sum_{\substack{c\mid y\\\omega(c)=j\\P^+(c)\le R}}
\sum_{\substack{s\mid y/c\\s>R\ \mathrm{prime}}}
(-1)^{j+1}A_j(c;y)
\frac{\log s}{\log(y/c)}
\mu(y/(cs))\\
&+\sum_{\substack{c\mid y\\\omega(c)=k\\P^+(c)\le R}}
(-1)^kA_k(c;y)\mu(y/c).
\end{aligned}}
\]

The independent checker verified this identity on 60,565 finite squarefree samples.

For a high-exit branch `y=c s \ell`, set
\[
L=c\ell.
\]
Because `c,\ell` are coprime squarefree and `\mu(c)=(-1)^j`, the sign collapses exactly to
\[
\boxed{(-1)^{j+1}\mu(\ell)=-\mu(L).}
\]
Thus every high-exit branch has the same long Möbius sign as Route166, with an additional deterministic low-prefix divisibility condition `c|L` and a smooth grouped branch weight.

## 2. Parent-proved all-low remainder

On the depth-`k` all-low branch, write `y=c\ell` with
\[
\omega(c)=k,
\qquad P^+(c)\le R.
\]
In the Route166 full-Q_R post-root coordinate, the local equation is
\[
\boxed{dpb+c\ell=N,}
\qquad d\le R,
\qquad p>\sqrt N.
\]
For fixed `(c,d,\ell)`, put
\[
n=(N-c\ell)/d.
\]
Any admissible giant prime satisfies `p|n`, `p>\sqrt N`, and `0<n<N`; therefore at most one such prime exists and `b=n/p` is then determined. Hence the `(p,b)` family may be estimated absolutely.

Let
\[
e=(c,d).
\]
The congruence
\[
c\ell\equiv N\pmod d
\]
has no solution unless `e|N`; if compatible it is one residue class modulo `d/e`, so on a macroscopic interval
\[
\#\ell\ll \frac{N(c,d)}{cd}+1.
\]
For fixed squarefree `c` with `omega(c)=k`,
\[
\sum_{d\le R}|\mu(d)|\frac{(c,d)}d
\ll_k\log R.
\]

On fixed macroscopic support,
\[
|A_k(c;y)|
\le
B_k(c):=
\frac{k!\prod_{q\mid c}\log q}
{\log^k(Y_0/R^k)}.
\]
Elementary symmetric-sum bounds give
\[
\sum_c\frac{B_k(c)}c
\ll_k
\left(\frac{\log R}{\log N}\right)^k,
\]
and
\[
\sum_c B_k(c)
\ll_k
\left(\frac{R}{\log N}\right)^k.
\]
Consequently
\[
\boxed{
|\mathcal C_{\rm low,k}|
\ll_k
N(\log N)^C\log R
\left(\frac{\log R}{\log N}\right)^k
+N^{1/2+o(1)}.
}
\]
For every requested fixed `A`, choosing one fixed depth `k=k(A,C)` sufficiently large gives
\[
\boxed{
\mathcal C_{\rm low,k}=O_A(N(\log N)^{-A}).
}
\]

This is an elementary absolute estimate; no Bettin–Chandee theorem is needed for the all-low remainder.

**Trust level:** complete parent proof and independent finite diagnostics exist, but no blind hostile duplicate has yet certified this lemma. Keep it as `proved_lemma / hostile-pending` until that pass is complete.

## 3. The only new recursion interface: high-exit prefix stability

A high-exit branch has
\[
y=c s\ell,
\qquad c\le R^j=N^{o(1)},
\qquad s>R,
\]
and after absorbing the prefix into the long variable `L=c\ell`, the Route166 equation is again
\[
\boxed{dpb+sL=N,}
\]
but now with the deterministic support condition
\[
\boxed{c\mid L}
\]
and grouped smooth coefficient `A_j(c;sL)`.

The desired prefix-stability theorem is:

> For every fixed depth `j`, adding one fixed squarefree subpower divisibility selector `c|L`, with `omega(c)=j` and `P^+(c)<=R`, preserves the Route166 principal and paired-Cauchy/Bettin–Chandee estimates on every strict Route166 exponent cell, after summing the complete `c` family with its grouped branch weights.

### Principal term: parent audit is positive

For fixed `c`, write `L=cm`. Since `\mu(L)` is already squarefree, the induced coprimality `(m,c)=1` may be expanded over the `2^j` divisors of `c`. For a low divisor `d`, let `e=(c,d)`. Compatibility requires `e|N`; after dividing, the free Möbius variable lies in one residue class modulo `d/e`.

The map
\[
d\mapsto d/(c,d)
\]
has multiplicity at most `\tau(c)=2^j`, so the same aggregate all-residue Möbius-BV theorem sums the effective modulus family. The long length is reduced by `1/c`, and the grouped prefix family restores through
\[
\boxed{
\sum_c\frac{|A_j(c)|}{c}
\ll_j
\left(\frac{\log R}{\log N}\right)^j.
}
\]
Hence the principal high-exit prefix family pays no `R^j` loss.

### Endpoint diagonal: parent audit is positive

Freeze one prefix `c` before Cauchy. The long support has size `L_c\asymp N/(cS)`. On `s_1=s_2=s`, the simultaneous conditions
\[
L\equiv0\pmod c,
\qquad Ls\equiv N\pmod{d_i}
\]
place `L`, when compatible, in one class modulo
\[
\operatorname{lcm}(c,d_1,d_2).
\]
For squarefree `c,d_i`,
\[
\sum_{d_1,d_2\le R}
\frac1{\operatorname{lcm}(c,d_1,d_2)}
\ll_j\frac{(\log R)^3}{c}.
\]
Therefore the fixed-`c` endpoint diagonal has the scale
\[
\boxed{
D_{\rm diag}(c)
\ll
|A_j(c)|
\left(
\frac{N}{c\sqrt S}(\log N)^C(\log R)^{3/2}
+R\sqrt{\frac Nc}(\log N)^C
\right).
}
\]
The first term sums by the harmonic prefix contraction above; the second may be restored crudely because
\[
R\sqrt N\sum_c |A_j(c)|c^{-1/2}=N^{1/2+o(1)}
\]
for fixed `j`. Thus the literal `S\asymp R` diagonal remains harmless.

### Off-zero BC step: still the theorem-facing gate

The extra condition `c|L` is a common subpower arithmetic progression in the long variable. The natural implementation is to keep it inside the ABL/Drappeau common-modulus (`q_0`) normalization rather than reparameterize and create moving inverses of `c` in the prime moduli.

For fixed `c,d_1,d_2`, every new modulus/gcd factor is `R^{O(j)}=N^{o(1)}`. The expected theorem-facing reciprocal variables remain the two giant-prime/reflected-prime products up to fixed subpower multipliers, and the Route166 BC gaps have a fixed negative-power reserve on compact strict cells.

However, the exact noncoprime three-modulus CRT formula with overlaps among `c,d_1,d_2,N`, the resulting nonzero determinant, coefficient multiplicity, and perturbation derivative bound have **not yet received an independent hostile derivation**. This is the single real I30 prefix-stability gate.

## 4. Conditional recursion consequence

If the high-exit prefix-stability lemma is certified, then for every requested fixed `A` one may choose one fixed depth `k=k(A)` such that:

1. every depth-`j<k` high-exit branch is reduced to the already certified Route166 theorem on the same strict exponent cells, with only harmonic/subpower prefix restoration;
2. the depth-`k` all-low remainder is `O_A(N\log^{-A}N)` by the elementary lemma above.

Thus the **pure `s<=R` recursive obstruction disappears inside the Route166 theorem region**.

This conditional statement does not enlarge Route166's theorem polygon. High-exit primes at fixed positive-power scales outside
\[
33\alpha+36\nu<17,
\qquad \alpha+\nu<8/15
\]
remain separate undeleted components, and Route119 remains unrelated/open.

## 5. Cross-line interaction with current H4/H5 work

Route167 is analytically orthogonal to the current H5 Route153–165 anatomy program and to H4 Route159/163. It is another global branch inherited from Route102/106. Success here therefore removes an independent obstruction rather than improving the H5 beta endpoint.

The structural lesson is nevertheless shared with G395: exact combinatorial reweighting of many small prime choices can turn a coupled selector/factor family into harmonic one-variable weights before the analytic theorem is applied. A later cross-line task should test whether the G395 random first-crossing symmetrization can simplify the I30 prefix tree further.

## Scope

- exact finite-depth grouped recursion: **proved exact identity**;
- all-low absolute lemma: **parent-proved / hostile-pending**;
- principal prefix stability: **parent-audited positive**;
- endpoint diagonal prefix stability: **parent-audited positive**;
- off-zero ABL/BC prefix stability: **candidate theorem-interface gate**;
- full Route106 reflected sector: **OPEN**;
- Goldbach: **OPEN**.
