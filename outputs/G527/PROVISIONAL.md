# G527 PROVISIONAL — blind hostile duplicate: transition-collar anatomy and polylog endpoint deletion

Date: 2026-08-31

Status: **BLIND PROVISIONAL — frozen before reading G509 RESULT/TRACE, Route223, Route227, or any G509-derived synthesis. Goldbach OPEN.**

Durable child: `goldbach-g527-260831`
Logical session: `s_0ecc89f7aaff8fd920f3228b`

## 0. Blindness fence and scope

This provisional note was derived only from:

- `00_RESEARCH_PROTOCOL.md`;
- hostile-certified Route205;
- hostile-certified Route216;
- Route200/Route125 only for inherited normalization/geometry checks;
- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372 primary TeX, especially the proof of the no-maximum bilinear lemma used by Route205.

Before freezing this file I did **not** read G509 RESULT/TRACE, Route223, Route227, or any G509-derived synthesis.

The object is only the Route205/216 primitive squarefree residual-free U1 **nonzero-frequency** factorable-modulus component at fixed adversarial target `N`. Global zero/principal bookkeeping stays with Route135/Route216 and is not re-deleted sectorwise here.

Put

\[
Q=N^{1/2},\qquad P=N^\beta,
\qquad \frac9{16}+\eta_0\le \beta\le \frac7{12}-\eta_0
\]
for a fixed positive margin `eta_0`, and define

\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta=\frac12-\lambda.
\]
Then

\[
\frac18<\lambda<\frac16,\qquad
\frac13<\nu<\frac38,\qquad
2\lambda<\nu.
\]
All constants below may depend on the fixed margins and on the fixed finite Vaughan/smooth decomposition complexity, never on the adversarial `N`.

---

## 1. Shrinking-collar structure lemma

Let `Delta=Delta(N)>0` satisfy `Delta=o(1)` and, for large `N`,

\[
4\Delta<\nu-2\lambda.
\tag{1.1}
\]
Because `q\asymp N^{1/2}`, dyadic constants create only `O(1/log N)` uncertainty in base-`N` exponents; absorb this harmlessly into `Delta`.

Assume `q` is squarefree and every divisor of `q` lying in the Route205 open window

\[
N^\lambda<d<N^\nu
\]
actually lies in one of the endpoint collars

\[
N^\lambda<d\le N^{\lambda+\Delta}
\quad\text{or}\quad
N^{\nu-\Delta}\le d<N^\nu.
\tag{1.2}
\]
Equivalently, there is no divisor exponent in the central interval

\[
\lambda+\Delta<\log_N d<\nu-\Delta.
\tag{1.3}
\]

### Lemma 1 — unique near-giant prime

Under (1.1)--(1.3), `q` contains a unique prime factor `p` with

\[
\log_N p\ge \nu-O(\Delta),
\tag{1.4}
\]
and hence

\[
q=pr,
\qquad
\log_N r\le \lambda+O(\Delta).
\tag{1.5}
\]
If `q` is a genuine transition modulus, meaning it possesses at least one divisor in the open Route205 window but no central divisor (1.3), then necessarily

\[
\log_N p=\nu+O(\Delta),
\qquad
\log_N r=\lambda+O(\Delta).
\tag{1.6}
\]
The cofactor `r` is **not forced to be prime, semiprime, rough, or otherwise simple**; only its total scale is forced.

### Proof

Suppose first that no prime factor of `q` has exponent at least `nu-Delta` (enlarging constants by the dyadic `O(1/log N)` fuzz if needed).

Any prime factor with exponent strictly between `lambda+Delta` and `nu-Delta` would itself contradict (1.3). Therefore every prime factor is at most `N^{lambda+Delta}`.

Multiply prime factors of `q` until the product exponent first exceeds `lambda+Delta`. The previous partial product was at most `lambda+Delta`, and the newly inserted prime is also at most `lambda+Delta`; hence the first crossing product has exponent at most

\[
2\lambda+2\Delta<\nu-\Delta
\]
by (1.1), while by construction it is larger than `lambda+Delta`. This produces a forbidden central divisor, contradiction.

Thus a prime factor `p` satisfying (1.4) exists. It is unique because two such factors would have product exponent

\[
2\nu-O(\Delta)>\frac12
\]
for fixed `beta` and sufficiently small `Delta`, impossible for `q\asymp N^{1/2}`.

The complement `r=q/p` then has exponent at most `lambda+O(Delta)`, proving (1.5). If a strict selected divisor exists, we are not deep inside the structural region `p>N^nu, r<N^lambda`; complementarity of divisor exponents around `1/2` forces both scales into their respective collars, yielding (1.6). ∎

### Consequence

The Route216 transition family is not a qualitatively new many-small-prime modulus species. Once the collar shrinks below the fixed combinatorial gap `nu-2lambda`, it is already a **unique near-giant prime times arbitrary near-lambda cofactor** family.

The word `arbitrary` is essential. A cofactor

\[
r\asymp N^\lambda(\log N)^D
\]
may itself contain many small squarefree prime factors. Its proper divisors can remain in the lower endpoint collar, and no argument above forces additional structure.

---

## 2. Canonical transition parameter

For a genuine transition modulus use the canonical unique factorization

\[
q=pr,
\]
with `p` the unique near-giant prime from Lemma 1. Orient Irving exactly as Route205 with

\[
A\asymp r,
\qquad
B\asymp p,
\qquad
AB\asymp N^{1/2},
\qquad
R_{\rm Irving}=P=N^\beta.
\]
Write

\[
r=N^\lambda T
\tag{2.1}
\]
up to dyadic constants, so complementarity gives

\[
p\asymp N^\nu T^{-1}.
\tag{2.2}
\]
The transition collar has `T=N^{o(1)}`. The exact Route205 power terms become, multiplicatively rather than merely at exponent level,

\[
PAB^{1/2}
\asymp
N^{2\beta-1/4}T^{1/2},
\tag{2.3}
\]

\[
P^{1/2}A^{5/4}B^{3/2}
\asymp
NT^{-1/4}.
\tag{2.4}
\]
Indeed at the lower endpoint `theta=lambda`, Route205's exponents satisfy

\[
E_1(\lambda)=2\beta-\frac14<1,
\qquad
E_2(\lambda)=1.
\tag{2.5}
\]
The fixed first-term gap is

\[
\delta_1
=1-E_1(\lambda)
=\frac54-2\beta
>0,
\tag{2.6}
\]
with a uniform positive lower bound on every fixed compact beta strip.

Therefore **the only genuinely critical endpoint term is (2.4)**. Moving outward from equality by a multiplicative factor `T` yields exactly the gain

\[
T^{-1/4}.
\tag{2.7}
\]
This is the quantitative anatomy of the shrinking collar.

The upper collar is not independent: `p=N^nu/T` and `r=N^lambda T` are complements. The same `T` parametrizes the distance from both endpoint equalities.

---

## 3. Reopening Irving's proof: why the printed N^epsilon need not remain N^epsilon here

Route205 invokes the no-maximum Irving bilinear estimate in the orientation

\[
L=A,\quad M=B,\quad R=P.
\]
The printed primary bound contains a factor of the form

\[
(|K|P)^\varepsilon.
\]
At a fixed positive power margin this is harmless. It is not harmless in a polylogarithmic collar, because `N^epsilon` destroys the gain `T^{-1/4}` when `T=(log N)^C`.

For the **special G527 family**, however, the proof-level sources of epsilon-loss are all finite divisor-function losses, and they can be retained under averages rather than replaced pointwise by `X^epsilon`.

### 3.1 Exact places where the epsilon appears

In Irving's primary proof of the no-maximum bilinear lemma:

1. incomplete Kloosterman/Weil bounds are weakened by divisor-function factors;
2. the off-diagonal gcd sum uses
   \[
   \sum_{h\le H}(h,n)\ll H\tau(n),
   \]
   followed in print by `tau(n)<<n^epsilon`;
3. removal of numerator-coprimality conditions is organized by finitely many divisor/gcd layers;
4. in the Route205 transplant, the grouped Vaughan coefficient `eta_n` was safely bounded pointwise by `N^{o(1)}`;
5. smooth partitions, dyadic cells and the material-frequency family contribute only finitely many logarithmic families after the already-certified `H^{-1}` versus `H` cancellation.

None of these is intrinsically a polynomial loss.

### 3.2 Why the special transition family improves the bookkeeping

The canonical factorization is

\[
q=pr,
\]
where `p` is prime and unique.

Do **not** enlarge the `p`-sum to all integers. Retaining prime support gives

\[
\#\{p\asymp B\}\ll \frac{B}{\log B}
\tag{3.1}
\]
and correspondingly reduces diagonal and pair counts in Irving's Cauchy expansion. This is at least a logarithmic gain; it is not needed for the power exponents but matters in an endpoint audit.

For the arbitrary cofactor `r`, do not take a worst-case divisor bound. The proof encounters only fixed powers/products of fixed-order divisor functions. Standard fixed-moment divisor estimates give, for every fixed `j,k`,

\[
\sum_{n\le X}\tau_j(n)^k
\ll_{j,k}
X(\log X)^{C(j,k)}.
\tag{3.2}
\]
Thus all divisor factors depending on `r` can be paid by fixed powers of `log N` after the same Cauchy/Hölder steps already present in the proof.

Likewise the grouped Vaughan coefficient is a fixed finite divisor/log convolution. Instead of the pointwise statement `eta_n=N^{o(1)}`, retain its second/fixed moments:

\[
\sum_{n\asymp P}|\eta_n|^2
\ll P(\log N)^{K_\eta}
\tag{3.3}
\]
for some fixed `K_eta`. The outer modulus average in Irving's proof begins with Cauchy; inserting the weight `eta_n` changes the unweighted factor `P^{1/2}` only by a fixed polylogarithm through (3.3).

The primitive physical modulus condition keeps the physical factor pair coprime to the fixed Goldbach target `N`. Hence for the fixed numerator `K=Nh`, the extra gcd layers on `(r,p)` depend on the material frequency `h`, not on an uncontrolled divisor count of the adversarial `N`. Averaging the fixed-order divisor functions of `h` over the material range again costs only a fixed polylogarithm by (3.2).

### 3.3 Provisional weighted endpoint lemma

Re-running Irving's proof with the above quantities left inside their natural averages yields the same two power terms and a fixed logarithmic loss:

\[
\boxed{
\mathcal T(A,B)
\ll
(\log N)^{K_*}
\left(
PAB^{1/2}
+P^{1/2}A^{5/4}B^{3/2}
\right),
}
\tag{3.4}
\]
for some finite fixed `K_*`, after the already-certified Route205/216 restoration of the material nonzero frequencies and finitely many smooth/dyadic/gcd layers.

`K_*` is deliberately not optimized here. The point is qualitative but rigorous at the level required for the collar: every occurrence comes from a fixed divisor moment or a finite logarithmic family, so the exponent is a fixed constant rather than `epsilon log N` or an `N^{o(1)}` shoulder.

The prime support of `p` can only improve the logarithmic exponent in (3.4). No claim below relies on extracting its best possible `1/log B` saving.

---

## 4. Polylogarithmic collar deletion

Substitute (2.3)--(2.4) into (3.4):

\[
\boxed{
\mathcal T(T)
\ll
(\log N)^{K_*}
\left(
N^{2\beta-1/4}T^{1/2}
+NT^{-1/4}
\right).
}
\tag{4.1}
\]
Because the collar is shrinking, `T=N^{o(1)}`. By the fixed power gap (2.6), the first term is `N^{1-delta_1+o(1)}` and is harmless.

For the critical term, if

\[
T\ge (\log N)^C,
\tag{4.2}
\]
then

\[
NT^{-1/4}(\log N)^{K_*}
\le
N(\log N)^{K_*-C/4}.
\tag{4.3}
\]
There are only a fixed-polylogarithmic number of dyadic/smooth/restoration cells; absorb their count into `K_*` (or add one extra logarithm explicitly).

Hence for any prescribed fixed `A>0`, choosing

\[
\boxed{
C>4(K_*+A+2)
}
\tag{4.4}
\]
gives the recombined outer-collar contribution

\[
O\!\left(\frac{N}{(\log N)^A}\right).
\tag{4.5}
\]
In particular, choosing `A>1` makes it negligible relative to the global `N/log N` Goldbach-scale reserve.

Therefore the shrinking transition family satisfies the provisional deletion

\[
\boxed{
r\ge N^\lambda(\log N)^C
\quad\Longrightarrow\quad
\text{Route205/216 nonzero-frequency component is logarithmically negligible},
}
\tag{4.6}
\]
for some sufficiently large fixed `C`.

Equivalently, in the upper endpoint variable,

\[
p\le N^\nu(\log N)^{-C}
\]
inside the transition geometry is deleted by the same estimate.

This improves the coarse subpower shoulder to an exponent-width of order

\[
\frac{\log\log N}{\log N},
\]
which is genuinely polylogarithmic distance from the equality line.

---

## 5. What remains and must not be merged

Three families must remain logically separate.

### 5.1 Structural giant-prime core

If

\[
p\ge N^\nu,\qquad r\le N^\lambda,
\]
there need be no divisor in the open Route205 window at all. This is the strict structural core already isolated by Route205/216. G527 does not claim to delete it by the collar argument.

### 5.2 Exact equality line

At the critical scale

\[
r\asymp N^\lambda,
\qquad p\asymp N^\nu,
\]
with no growing multiplicative separation, (2.4) is exactly of size `N` at the power level:

\[
P^{1/2}A^{5/4}B^{3/2}\asymp N.
\]
The current proof gives no power saving there. Prime density may contribute favorable logarithms, but without a fully optimized and sign-sensitive endpoint calculation it is not legitimate to promote equality to a deleted theorem point.

**Exact equality remains live.**

### 5.3 Bounded-polylog inner collar

For

\[
1<T< (\log N)^C,
\]
the gain `T^{-1/4}` is at most a bounded fixed log power and cannot be guaranteed to dominate the full fixed polylogarithmic proof/restoration loss. This inner collar is not deleted by (4.1).

Thus after the provisional G527 refinement, the transition survivor is reduced to

\[
\boxed{
q=pr,\quad p\text{ unique near-giant prime},\quad
r=N^\lambda(\log N)^{O(1)},
}
\]
plus the exact equality/structural-side distinction. The cofactor remains arithmetically arbitrary within that narrow scale.

---

## 6. Hostile checks

### Fixed target / hidden averaging

All averaging is over physical/modulus/frequency variables already present in Route205/216. The Goldbach target `N` is fixed throughout. No average over targets is introduced.

### Sign and one-count selector

The unique giant prime makes the factorization `q=pr` canonical. The physical `mu(q)`/pair mask is retained exactly; there is no divisor multiplicity from summing over several possible factorizations.

### Zero/principal component

The argument is only for the material nonzero-frequency Route205/216 component. It does not delete a zero mode separately. Route135/216 global zero bookkeeping remains untouched.

### Component versus whole

Even (4.6) is not a whole-U1 theorem and says nothing by itself about other residual/nonprimitive/boundary atoms. It refines only the already-certified Route205/216 component.

### Endpoint continuity

No continuity argument is used to include equality. The strict endpoint remains separate.

### Beta top

The combinatorial gap `nu-2lambda` and the harmless first-term gap are used with fixed positive margins. No uniform statement is made when `beta` itself approaches `7/12` at an `N`-dependent rate.

---

## 7. Reproducible sanity checks

A finite exponent-grid stress test was run independently before freezing this note. For representative values `beta=0.565,0.575,0.58`, thousands of squarefree exponent partitions of total exponent `1/2` were enumerated. Among all partitions with no subset sum in the central collar, every sample possessed exactly one prime-factor exponent in the upper collar and a residual on the lambda scale; zero violations were found.

The same script reproduced exactly

\[
E_2(\lambda)=1,
\qquad
E_1(\lambda)=2\beta-1/4<1,
\]
and the multiplicative endpoint dependence

\[
\text{term 1}\propto T^{1/2},
\qquad
\text{term 2}\propto T^{-1/4}.
\]
The finite test is only a stress check; Lemma 1 and equations (2.3)--(2.7) are algebraic proofs.

---

## 8. Blind provisional verdict

**PROVISIONAL PASS for the strengthened transition anatomy.**

Starting only from hostile-certified Route205/216 and Irving's primary proof, I independently obtain:

1. once the endpoint collar shrinks below the fixed gap `nu-2lambda`, every central-free/transition squarefree modulus has a **unique near-giant prime**;
2. its complementary factor is an **arbitrary near-lambda cofactor**;
3. with `r=N^lambda T`, the only critical Irving term is exactly `N T^{-1/4}`;
4. retaining the prime support and replacing pointwise divisor `N^epsilon` bounds by fixed divisor moments throughout Irving/Vaughan/gcd restoration yields a **fixed polylogarithmic** loss `(log N)^{K_*}`;
5. consequently all transition shells with
   \[
   r\ge N^\lambda(\log N)^C
   \]
   are logarithmically negligible for sufficiently large fixed `C`;
6. the **exact equality line** and the **bounded-polylog inner collar** remain live and must not be silently included;
7. the structural giant-prime/tiny-cofactor core is separate and is not closed here.

No Goldbach closure is claimed.
