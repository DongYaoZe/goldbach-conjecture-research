# G211 RESULT — hostile audit of the proposed Omega/log hierarchy

Date: 2026-08-30

Classification: **refuted as a uniform all-factor-box statement**.  The narrower positive-power balanced-cell estimate remains **open/not certified here**.

## Verdict

The proposed rule

\[
\text{product of }r\text{ primes versus product of }s\text{ primes}
\quad\Longrightarrow\quad
O\!\left(\frac{N}{\log^{r+s-2}N}\right)
\]

is **false if it is meant uniformly over all fixed factor boxes**.  The number `r+s` is not the correct logarithmic dimension.  What matters is the actual reciprocal-prime density of each factor interval.

For a prime interval `I(P)` of fixed multiplicative width,

\[
\sum_{p\in I(P)}\frac1p\asymp \frac1{\log P}.
\]

Thus a macroscopic factor box `P=N^{\theta+o(1)}` contributes one `1/log N`, but a subpower box `P=(\log N)^K` contributes only `1/log log N`, and a fixed prime such as `2` contributes no asymptotic prime-density logarithm at all.

This distinction is not cosmetic.  It gives pointwise lower bounds for every sufficiently large even `N` which contradict the proposed `N/log^2 N` scale in both requested `r+s=4` cases:

\[
\boxed{(r,s)=(2,2):\quad \mathcal M_{2,2}(N)\gg
\frac{N}{\log N\log\log N},}
\]

\[
\boxed{(r,s)=(1,3):\quad \mathcal M_{1,3}(N)\gg
\frac{N}{\log N\log\log N}.}
\]

If the subpower prime slot is frozen at `2`, both examples strengthen to

\[
\boxed{\mathcal M(N)\gg N/\log N.}
\]

Therefore an `Omega=4` anatomy is **not automatically `N/log^2 N`** after the two dense logarithmic weights.  The correct first-order ledger is interval-sensitive.

The examples use no exceptional target, no average over `N`, no unproved prime-distribution conjecture, no large gcd, and no hidden factor-ordering multiplicity.  They use only the prime number theorem in fixed-ratio intervals and an exact count of one residue class in a long interval.

---

## 1. Exact lattice-count lemma

Let `a,c` be coprime positive integers.  Put

\[
I_c=\left[\frac{N}{4c},\frac{N}{3c}\right].
\]

The congruence

\[
cd\equiv N\pmod a
\]

is one residue class modulo `a`.  Hence

\[
\#\{d\in I_c:cd\equiv N\pmod a\}
=\frac{N}{12ac}+O(1).
\tag{1.1}
\]

For every such `d`, define

\[
b=\frac{N-cd}{a}.
\]

Then

\[
\frac{2N}{3a}\le b\le\frac{3N}{4a},
\tag{1.2}
\]

so `b,d` lie in fixed central multiplicative boxes.  Whenever `N/(ac) -> infinity`, (1.1) gives

\[
\#\{(b,d):ab+cd=N\text{ in these boxes}\}\asymp \frac{N}{ac}.
\tag{1.3}
\]

This is a completely elementary pointwise statement.

For general `g=(a,c)`, there are no solutions unless `g|N`; after division by `g`, the corresponding lattice spacing shows the natural factor `g`:

\[
\#\text{central solutions}\ll 1+\frac{Ng}{ac}.
\tag{1.4}
\]

Thus gcd layers dividing `N` can enlarge local density and must be tracked; they cannot be discarded from a uniform theorem.

---

## 2. Semiprime–semiprime: a rigorous `N/(log N log log N)` lower bound

Fix

\[
Y=(\log N)^2,\qquad P=N^{1/10}.
\]

For sufficiently large `N`, the following prime intervals are disjoint:

\[
u\in(Y,2Y],\quad
p\in(P,2P],\quad
q\in(3P,4P],\quad
r\in(5P,6P].
\]

Set

\[
a=up,\qquad c=qr.
\]

Then `a` and `c` are squarefree semiprimes, `(a,c)=1`, and their factorization/order is unique because the four prime intervals are disjoint.

For every prime quadruple `(u,p,q,r)`, apply Section 1 with `a=up`, `c=qr`.  Since

\[
\frac{N}{upqr}\gg \frac{N^{7/10}}{(\log N)^2}\to\infty,
\]

there are

\[
\gg \frac{N}{upqr}
\tag{2.1}
\]

central solutions `(b,d)` of

\[
up\,b+qr\,d=N.
\]

On these solutions,

\[
\log b\asymp\log N,
\qquad
\log d\asymp\log N.
\tag{2.2}
\]

Hence the physical Route086 weight on this positive squarefree cell satisfies

\[
\begin{aligned}
\mathcal M_{2,2}(N)
&\gg N(\log N)^2
\left(\sum_{Y<u\le2Y\atop u\ {
m prime}}\frac1u\right)
\left(\sum_{P<p\le2P\atop p\ {
m prime}}\frac1p\right)\\
&\qquad\qquad\times
\left(\sum_{3P<q\le4P\atop q\ {
m prime}}\frac1q\right)
\left(\sum_{5P<r\le6P\atop r\ {
m prime}}\frac1r\right).
\end{aligned}
\tag{2.3}
\]

The prime number theorem in fixed-ratio intervals gives

\[
\sum_{Y<u\le2Y}\frac1u\asymp\frac1{\log Y}
\asymp\frac1{\log\log N},
\tag{2.4}
\]

while each macroscopic prime interval contributes `asymp 1/log N`.  Therefore

\[
\boxed{
\mathcal M_{2,2}(N)
\gg \frac{N}{\log N\log\log N}.
}
\tag{2.5}
\]

This holds for **every sufficiently large even `N`**.  Since

\[
\frac{N}{\log N\log\log N}
\bigg/
\frac{N}{\log^2N}
=\frac{\log N}{\log\log N}\to\infty,
\]

no uniform `O(N/log^2 N)` theorem can include this semiprime–semiprime family.

### Fixed-prime strengthening

Replace the subpower prime `u` by `2`: take

\[
a=2p,\qquad c=qr.
\]

Because `N` and `2pb` are even while `qr` is odd, every solution has `d=2f`.  The equation becomes

\[
pb+qrf=N/2.
\]

The same residue-class count, now with only three macroscopic prime sums, gives

\[
\boxed{\mathcal M_{2,2}^{(u=2)}(N)\gg N/\log N.}
\tag{2.6}
\]

The parity condition costs only a constant-density restriction on the dense variable; the formal prime factor `2` supplies **no `log N` density saving**.

---

## 3. Prime–triple `(1,3)`: the same obstruction

Use the same `Y` and `P`, and choose primes

\[
u\in(Y,2Y],\quad
p\in(P,2P],\quad
q\in(3P,4P],\quad
r\in(5P,6P].
\]

Set

\[
a=p,
\qquad
c=uqr.
\]

Then `a` is prime and `c` is a squarefree product of three primes, with unique factor assignment.  Since `(p,uqr)=1`, Section 1 gives

\[
\gg\frac{N}{puqr}
\]

central `(b,d)` solutions of

\[
pb+uqr\,d=N.
\]

Again `log b log d asymp (log N)^2`, so

\[
\boxed{
\mathcal M_{1,3}(N)\gg
\frac{N}{\log N\log\log N}.
}
\tag{3.1}
\]

Thus the `r+s=4` prediction `N/log^2 N` is false here as well.

If `u=2`, then

\[
pb+2qr\,d=N
\]

forces `b=2e`, and after division by `2`

\[
pe+qr\,d=N/2.
\]

The same count yields

\[
\boxed{\mathcal M_{1,3}^{(u=2)}(N)\gg N/\log N.}
\tag{3.2}
\]

Again parity removes no prime-density logarithm from a dense variable.

---

## 4. Corrected density ledger

For prime-factor boxes `P_i,Q_j` of fixed multiplicative width, the long-line first-moment scale is

\[
\boxed{
N(\log B)(\log D)
\prod_{i=1}^r\left(\sum_{p\in I(P_i)}\frac1p\right)
\prod_{j=1}^s\left(\sum_{q\in I(Q_j)}\frac1q\right)
}
\tag{4.1}
\]

up to gcd/local factors and fixed box constants.

Using `sum 1/p asymp 1/log P`, this is

\[
N(\log B)(\log D)
\left(\prod_i\frac1{\log P_i}\right)
\left(\prod_j\frac1{\log Q_j}\right).
\tag{4.2}
\]

Only under the extra hypothesis

\[
P_i=N^{\theta_i+o(1)},\qquad Q_j=N^{\eta_j+o(1)},
\qquad \theta_i,\eta_j>0\text{ fixed},
\tag{4.3}
\]

does (4.2) reduce to

\[
\asymp \frac{N}{\log^{r+s-2}N}
\]

when `log B,log D asymp log N`.

So the correct hierarchy is a **box-log hierarchy**, not an `Omega` hierarchy.

---

## 5. Why a blanket multidimensional Selberg sieve does not prove the positive-power balanced case

The counterexamples above refute the all-box statement.  They do **not** prove that the balanced Route098 cell with all four prime factors in positive-power boxes is larger than `N/log^2 N`.

There is nevertheless a second, independent obstruction to the proposed proof strategy.

For fixed coefficient products `a~A`, `c~C`, with `g=(a,c)`, a fixed-share `(b,d)` box contains at most

\[
O\!\left(1+\frac{Ng}{AC}\right)
\tag{5.1}
\]

lattice points.  On the symmetric Route098 shell

\[
A=C=N^t,\qquad t>1/2,\qquad g=1,
\]

this becomes

\[
O(1+N^{1-2t})=O(1).
\tag{5.2}
\]

Thus after the prime factors have been multiplied into `a` and `c`, there is **no long progression** left on which one may simply run `r+s` independent one-dimensional prime sieves.

Trying to sieve the factor variables before forming `a,c` is a different problem: the divisibility conditions live inside multiplicative coefficients of

\[
p_1\cdots p_r\,b+q_1\cdots q_s\,d=N,
\]

so the remainder terms are counts on a thin bilinear/multilinear congruence surface.  Recovering one `1/log` factor per prime slot requires distribution for those remainder terms; it is not a formal consequence of the sieve dimension.

This distinction is visible directly in Maynard's primary source `literature/maynard_2006.08250_source.tar`, `Uniform.tex`, Lemma `lmm:Sieve`: one upper-sieve weight has

\[
\sum_{d\le x^\epsilon}\frac{\lambda_d^+}{d}\ll\frac1{\log x}.
\]

Later two such factors are squared only after the underlying product sum has been expanded and a separate double-divisor distribution lemma controls the congruence remainder.  That mechanism is **not automatically available** for `ab+cd=N` with prime factors buried multiplicatively in both coefficients.

Therefore:

- all-macroscopic semiprime–semiprime has the *natural* `N/log^2 N` scale;
- G211 does **not** certify a uniform pointwise `O(N/log^2 N)` theorem for the balanced `t>1/2` Route098 cell;
- the short-line geometry explains why an elementary “dimension four sieve” slogan is insufficient.

---

## 6. Local factors for the target `N`

Even in a regime where a Selberg upper sieve applies, the correct statement is not usually a target-independent bare constant times the logarithmic main scale.

For the standard two-linear-form sieve, the local root classes merge at primes dividing the target.  The project’s independently audited classical calculation gives the familiar factor

\[
\prod_{\ell\mid N,\ \ell>2}\frac{\ell-1}{\ell-2}
\ll \log\log(3N).
\tag{6.1}
\]

This already shows that a proof which silently suppresses all `N`-local factors is using the wrong theorem shape.  In the present product-coefficient problem, gcd layers add a further exact condition `(a,c)|N` and density multiplier as in (1.4).

I do **not** claim here that (6.1) is a necessary lower factor for every Route086 anatomy.  The point is narrower: a rigorous uniform upper-sieve theorem must state and control its local product rather than replace it by an absolute constant without proof.

---

## 7. Parity and sign

For squarefree semiprime–semiprime,

\[
\mu(a)\mu(c)=+1,
\]

and for squarefree prime–triple,

\[
(-1)\cdot(-1)=+1.
\]

So both requested `r+s=4` anatomies are positive physical Route086 cells.

The fixed-`2` variants show the parity mechanism explicitly:

- `a=2p`, `c=qr` forces the dense variable `d` to be even;
- `a=p`, `c=2qr` forces the dense variable `b` to be even.

After dividing by `2`, one returns to a long coprime lattice equation.  The prime `2` has therefore consumed one formal Omega slot while costing only a constant-density parity restriction.  This is an exact example of why formal Omega count and sieve log dimension differ.

Because Route101 already shows macroscopic cancellation between positive and negative physical parity classes is needed, these positive cells should not be treated as harmless merely because their sign is favorable termwise.

---

## 8. Final classification

| Claim | G211 status |
|---|---|
| Uniform all-box `N/log^{r+s-2} N` bound based only on `Omega(a)=r, Omega(c)=s` | **REFUTED** |
| Semiprime–semiprime uniformly `O(N/log^2 N)` over all factor boxes | **REFUTED** |
| Prime–triple `(1,3)` uniformly `O(N/log^2 N)` over all factor boxes | **REFUTED** |
| Growing subpower-slot lower bound for both cases | **PROVED LEMMA:** `gg N/(log N log log N)` |
| Fixed-`2` lower bound for both cases | **PROVED LEMMA:** `gg N/log N` |
| All-macroscopic positive-power box natural scale | **HEURISTIC/FIRST-MOMENT:** `N/log^{r+s-2} N` up to local constants |
| Uniform balanced high-high pointwise upper bound at that scale from standard multidimensional sieve alone | **NOT CERTIFIED / OPEN HERE** |
| Need to track gcd and target-local factors | **PROVED structural requirement** |
| Goldbach closure | **NO; Goldbach remains open** |

## Parent-facing correction

Do not promote “all `r+s>=4` physical anatomy cells are absolutely negligible” from the proposed Omega hierarchy.

A safe replacement is:

> Count **macroscopic reciprocal-prime density slots**, not formal prime factors.  A factor interval `P` contributes `1/log P`, not automatically `1/log N`.  Only after imposing positive-power lower bounds on every prime-factor box, controlling target-local/gcd factors, and proving distribution for the thin product-coefficient relation may one hope to recover `N/log^{r+s-2}N` uniformly.

In particular, `r+s=4` does **not** imply `o(N/log N)` uniformly.  There are explicit semiprime–semiprime and prime–triple boxes at `N/(log N log log N)` scale, and fixed-prime endpoint boxes at `N/log N` scale.
