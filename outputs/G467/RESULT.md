# G467 RESULT — centered reciprocal energy does not beat the balanced Type-III wall

Date: 2026-08-30  
Durable child: `goldbach-g467-260830`  
Logical session: `s_434ea79e511d59a7cf08e7f6`

## Verdict

\[
\boxed{
\textbf{NEGATIVE CERTIFICATE FOR COEFFICIENT-UNIFORM CENTERED MOMENT METHODS.}
}
\]

For the Route200/G451 balanced Type-III atom

\[
T=P^{1/3},\qquad
\mathcal T_q(K)
=
\sum_{d,\ell,k\asymp T}
\mu(d)\Lambda(\ell)c(k)
 e_q\!\left(K\overline{d\ell k}\right),
\]

with primitive squarefree `q\asymp Q=N^{1/2}` and fixed adversarial target `N`, reopening the Irving/Bourgain-Garaev reciprocal moment and subtracting/centering its exact rational diagonal does **not** yield the required hostile-top gain

\[
\boxed{T^{-1/14-\varepsilon}=P^{-1/42-\varepsilon}}.
\]

The fourth moment is exactly where such a rescue would have to occur. With the binary shadow

\[
L=T^2,\qquad M=T,
\]

Irving's `k=2` bound splits into

\[
\boxed{Q^{5/4}T^2}
\qquad\text{and}\qquad
\boxed{QT^{5/2}}.
\]

At `beta=7/12` these are respectively

\[
N\,T^{1/14}
\qquad\text{and}\qquad
N\,T^{-1/14}.
\]

Thus the entire hostile-top deficit lies in the exact-rational fourth-moment contribution. To remove it through the fourth root one would need the exact reciprocal energy itself to improve by

\[
\boxed{T^{-2/7-\varepsilon}}.
\]

That is impossible for any coefficient-uniform centered inequality of Irving/Bourgain-Garaev type: the exact rational fourth energy already has full `T^{2-o(1)}` size on rigid prime fibers, not merely on an artifact of a weak off-diagonal estimate.

The actual coefficient classes do not alter this power obstruction. Möbius signs can cancel some composite non-permutation rational fibers, but the prime subfamily has no such cancellation. The same is true for normalized `Lambda`, and `c(k)=1` before smooth localization is completely uncentered. A genuinely joint coefficient-sensitive theorem **before** Hölder/absolute values remains open; this result does not rule that out.

The sixth moment does not help either. For `k=3`, its exact-rational term is actually nonbinding until `beta=15/26`, but the non-rational congruence term is power-saving only for

\[
\beta<9/16.
\]

So even perfect deletion of the sixth-moment rational diagonal would not open a post-`9/16` interval inside the same Irving architecture.

Goldbach remains **OPEN**.

---

## 1. Primary moment mechanism

Irving's Lemma 2.3 gives, for fixed integer `k>=1`,

\[
\sum_{q\asymp Q}J_T^{(k)}(q)
\ll
(QT^k+T^{2k})T^\varepsilon,
\tag{1}
\]

where `J_T^(k)(q)` counts reciprocal congruences

\[
\overline{m_1}+\cdots+\overline{m_k}
\equiv
\overline{m_{k+1}}+\cdots+\overline{m_{2k}}\pmod q.
\]

The `QT^k` term comes from the exact rational equality

\[
\frac1{m_1}+\cdots+\frac1{m_k}
=
\frac1{m_{k+1}}+\cdots+\frac1{m_{2k}},
\tag{2}
\]

which holds modulo every coprime `q`. Irving Lemma 2.2 bounds the number of such tuples by `T^{k+epsilon}`; its proof shows that the product of all `2k` denominators is square-full.

Lemma 3.1 then gives

\[
\sum_{q\asymp Q}\max_{(a,q)=1}|W_{a,q}|
\ll
Q\left(
Q^{1/(2k)}L^{(2k-1)/(2k)}T^{1/2}
+L^{(2k-1)/(2k)}T
\right)Q^\varepsilon.
\tag{3}
\]

The first term in (3) is exactly the rational-diagonal `QT^k` contribution after the `2k`-th root. The second is the non-rational divisor contribution.

Primary source checked independently: A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, local SHA-256

`E33CE581863D13081BDE2F7DA03B3E798C237DCA9C553C7710B917C96F8EB810`.

The Bourgain-Garaev prime-field and residue-ring reciprocal-energy papers were also checked; they provide strong unweighted reciprocal-count estimates but no theorem-facing weighted centering that deletes the exact rational diagonal in this varying-modulus Type-III packet.

---

## 2. Exact fourth rational diagonal

Let a positive rational be in lowest terms,

\[
s=\frac AB,\qquad (A,B)=1.
\]

Then

\[
\frac1x+\frac1y=\frac AB
\]

if and only if

\[
\boxed{(Ax-B)(Ay-B)=B^2.}
\tag{4}
\]

Hence every pair in the exact rational fiber is parameterized by a positive divisor `r|B^2`:

\[
\boxed{
x=\frac{B+r}{A},
\qquad
y=\frac{B+B^2/r}{A},
}
\tag{5}
\]

subject to integrality and dyadic support. The permutation is the involution `r <-> B^2/r`.

Therefore the exact rational diagonal is strictly larger than the permutation diagonal. For example,

\[
\boxed{
\frac1{102}+\frac1{187}
=
\frac1{110}+\frac1{165}
=
\frac1{66}.
}
\tag{6}
\]

The Möbius pair products in this example have opposite signs, so non-permutation rational fibers can indeed exhibit real coefficient cancellation. The negative result below is therefore **not** based on the false assertion that every exact Möbius fiber has one sign.

---

## 3. Exact sixth rational diagonal

For a target `s=A/B` and a chosen third denominator `z`, reduce

\[
s-\frac1z=\frac{Az-B}{Bz}
=\frac{A_z}{B_z}.
\]

Then the remaining pair is given exactly by the fourth-moment divisor parameterization

\[
(A_zx-B_z)(A_zy-B_z)=B_z^2.
\tag{7}
\]

Thus every exact sixth-moment fiber is recursively classified by choosing one denominator and one divisor of a squared reduced denominator. It contains:

- permutation triples;
- `2+1` lifts of non-permutation fourth-moment collisions;
- genuinely six-way collisions.

The first two classes alone show why “subtract the permutations” is not the same as “subtract the exact rational diagonal.”

---

## 4. Prime-fiber rigidity

The decisive obstruction is stronger than mere permutation counting.

### Lemma

Let `p_1,...,p_k` be distinct primes in `(T,2T]`. If `n_1,...,n_k` are positive integers in the same interval and

\[
\sum_{i=1}^k\frac1{p_i}
=
\sum_{j=1}^k\frac1{n_j},
\tag{8}
\]

then

\[
\boxed{
\{n_1,\ldots,n_k\}=\{p_1,\ldots,p_k\}
}
\tag{9}
\]

as multisets.

**Proof.** Multiply (8) by the product of all `2k` denominators. Reducing modulo a left prime `p_i` forces `p_i` to divide another denominator. It cannot divide another distinct left prime, so it divides some `n_j`. But every number lies in `(T,2T]`, and the only multiple of `p_i>T` in that interval is `p_i` itself. Thus `n_j=p_i`. Repeating for all distinct `p_i` proves (9). ∎

This gives `T^{k-o(1)}` exact-energy mass on completely rigid fibers.

---

## 5. The real coefficients still saturate in power

For a coefficient `b` define

\[
R_k(b;s)
=
\sum_{m_1,\ldots,m_k\asymp T\atop \sum1/m_i=s}
\prod_i b(m_i),
\qquad
\mathfrak D_k(b)=\sum_s|R_k(b;s)|^2.
\tag{10}
\]

Using the rigid prime fibers:

### Möbius

Since `mu(p)=-1`, every distinct prime `k`-tuple contributes only its `k!` permutations, all with the same product sign. Therefore

\[
\boxed{
\mathfrak D_k(\mu)
\ge
(k!)^2\binom{\pi(2T)-\pi(T)}k
=T^{k-o(1)}
}
\qquad(k=2,3).
\tag{11}
\]

So the Möbius coefficient does cancel some composite fibers but does **not** save a fixed power in the exact fourth/sixth rational energy.

### von Mangoldt

Normalize by the harmless logarithm `b=Lambda/log(2T)`. On primes in `(T,2T]`, `b(p)` is bounded below by a positive constant, hence

\[
\boxed{
\mathfrak D_k(\Lambda/\log(2T))=T^{k-o(1)}
\text{ from below.}
}
\tag{12}
\]

Unnormalized `Lambda` only adds logs.

### `c(k)`

Before smooth localization, `c(k)=1` exactly. Hence it also contains a full-power rigid prime diagonal. Smooth localization is analytic support bookkeeping, not a new arithmetic sign mechanism.

Thus no inequality uniform over bounded coefficients — and no rational-fiber argument based only on the individual `mu`, `Lambda`, or `1` classes — can replace the exact `T^k` energy by `T^{k-eta}` for fixed `eta>0`.

---

## 6. Fourth moment: exact hostile-top obstruction

With `L=T^2`, `M=T`, `k=2`, (3) becomes

\[
Q^{5/4}T^2+QT^{5/2}.
\tag{13}
\]

In `N`-exponents these are

\[
E_{4,\mathrm{rat}}
=\frac58+\frac{2\beta}{3},
\qquad
E_{4,\mathrm{nonrat}}
=\frac12+\frac{5\beta}{6}.
\tag{14}
\]

Therefore

\[
E_{4,\mathrm{rat}}<1
\iff
\beta<\frac9{16},
\]

while

\[
E_{4,\mathrm{nonrat}}<1
\iff
\beta<\frac35.
\]

At the hostile top `beta=7/12`,

\[
\boxed{
Q^{5/4}T^2=N T^{1/14},
\qquad
QT^{5/2}=N T^{-1/14}.
}
\tag{15}
\]

So a successful centered fourth-moment proof would have to reduce the exact rational energy by at least

\[
\boxed{T^{-2/7-\varepsilon}}
\tag{16}
\]

before taking the fourth root. But (11)-(12) show a `T^{2-o(1)}` exact-energy floor. Hence a coefficient-uniform centered fourth-moment inequality cannot meet (16).

---

## 7. Sixth moment: diagonal centering attacks the wrong term

With `k=3`, (3) gives

\[
Q^{7/6}T^{13/6}+QT^{8/3}.
\tag{17}
\]

Their `N`-exponents are

\[
E_{6,\mathrm{rat}}
=\frac7{12}+\frac{13\beta}{18},
\qquad
E_{6,\mathrm{nonrat}}
=\frac12+\frac{8\beta}{9}.
\tag{18}
\]

Hence

\[
E_{6,\mathrm{rat}}<1
\iff
\beta<\frac{15}{26},
\]

but

\[
\boxed{
E_{6,\mathrm{nonrat}}<1
\iff
\beta<\frac9{16}.
}
\tag{19}
\]

At `beta=7/12`, the rational term misses by only `T^{1/42}`, whereas the non-rational term misses by `T^{2/21}`. Therefore even deleting the sixth rational diagonal perfectly leaves a larger obstruction. The sixth moment does not provide a centered-diagonal escape from Route200.

---

## 8. Why subtraction after the moment is illegal

The rational diagonal is created only after taking `|W|^{2k}` and expanding. It is not a term in the original linear Type-III sum that can be removed and estimated later.

Therefore a decomposition

\[
\text{moment}=\text{exact rational part}+\text{other congruences}
\]

is useful for bookkeeping but does not permit replacing the moment by the centered remainder. The deleted rational part still has to be paid, unless a signed cancellation theorem is proved **before** the positive Hölder/orthogonality step.

This is also why Bourgain-Garaev improvements to non-diagonal reciprocal counts do not solve the fourth-moment problem: the binding fourth term is the exact-rational piece itself.

A coefficient-uniform theorem cannot evade this by “centering,” because its admissible class contains `b=1`, for which all exact rational tuples are positive and the permutation/prime diagonal already has full `T^k` power.

---

## 9. Linear centering of `mu`, `Lambda`, or `c` does not help

- Centering `mu` by its dyadic mean leaves prime values `-1+o(1)`, so the rigid prime fibers remain full power.
- Centering `Lambda` leaves prime values of logarithmic size. Splitting `Lambda=(Lambda-1)+1` merely creates a second `1`-coefficient Type-III piece with the same hard reciprocal moment.
- Since `c=1` before localization, `c-1=0`; the restored mean piece is precisely the original `k`-sum. It is not a Poisson principal/zero term that may be discarded.

Thus coefficient centering only redistributes the obstruction unless one has a new theorem controlling cross-cancellation between the centered and mean pieces.

---

## 10. What is and is not ruled out

### Ruled out / proved no-go

1. **Fourth moment:** coefficient-uniform centered rational-energy inequalities cannot supply the required `T^{-1/14}` output gain; they would need an impossible fixed-power reduction of a rigid `T^{2-o(1)}` exact energy.
2. **Permutation-only subtraction:** insufficient, because non-permutation exact rational fibers exist.
3. **Sixth rational-diagonal centering:** insufficient within Irving's architecture, because the non-rational sixth-moment term already binds exactly at `beta=9/16`.
4. **Naive centering of `mu`, `Lambda`, or `c`:** no fixed-power gain.

### Still open

A genuinely new estimate could still exploit the **joint** product coefficient

\[
\mu(d)\Lambda(\ell)c(k)
\]

before the first absolute-value/Hölder step, or correlate it with the varying modulus/frequency family. Such a theorem would no longer be a coefficient-uniform centered-energy inequality. The signed physical `mu(q)` route is separately assigned to G468 and is not claimed here.

No new post-`9/16` beta interval is certified by G467.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
