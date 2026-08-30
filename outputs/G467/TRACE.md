# G467 TRACE — centered reciprocal energy attack on the balanced Type-III cell

Date: 2026-08-30  
Durable child: `goldbach-g467-260830`  
Logical session: `s_434ea79e511d59a7cf08e7f6`

## T00. Scope and target

G467 attacks only the Route200/G451 balanced weighted Type-III cell

\[
T=P^{1/3},\qquad L=T^2=P^{2/3},\qquad M=T=P^{1/3},\qquad Q=N^{1/2},
\]

with

\[
\frac9{16}<\beta<\frac7{12},\qquad P=N^\beta,
\]

and, on a fixed material-frequency / numerator-descent layer,

\[
\mathcal T_q(K)
=
\sum_{d\asymp T}\sum_{\ell\asymp T}\sum_{k\asymp T}
\mu(d)\Lambda(\ell)c(k)
 e_q\!\left(K\overline{d\ell k}\right),
\]

where `c(k)` is bounded and is identically `1` before smooth localization. The modulus is primitive squarefree `q\asymp Q`; the Goldbach target `N` remains fixed and adversarial.

The assigned question is whether one can reopen the fourth/sixth reciprocal moment and subtract or center the exact rational diagonal before it becomes the positive `QM^k` term in Irving's energy estimate. The hostile-top required output gain is

\[
P^{-1/42}=T^{-1/14}.
\]

G467 does **not** use the physical `mu(q)` sign; that is the separate G468 assignment.

---

## T01. Sources independently inspected

Project inputs:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- `tasks/G467.md`, SHA-256 `83926DD4C183061F043486A7F6B11B1CAA40EB18CDC46E18342C1C6C844E127D`.
- `synthesis/PARENT_ROUTE_200_certified_post_9_16_TypeIII_geometry.md`, SHA-256 `1FBD0769CA06719C90BB2ECE11DF13BF22E79A8CFCD215D562AFC766C4EE929C`.
- `outputs/G442/RESULT.md`, SHA-256 `58E50BD1CBCAA24FCEF93A6F0AD85D92823D9CFE923AFE9D0496ABB5C2CD39BE`.
- `outputs/G451/RESULT.md`, SHA-256 `938F63E8B7B5A3BFCF82A2F6850128DA4414B5FEB2A5F4F45062A7D82324DEE4`.

Primary literature:

- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, local `outputs/G423/sources/irving2013.pdf`, SHA-256 `E33CE581863D13081BDE2F7DA03B3E798C237DCA9C553C7710B917C96F8EB810`.
- J. Bourgain and M. Z. Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, local `outputs/G419/sources/bourgain_garaev_1211.4184.pdf`, SHA-256 `937F881BD7DE4BD5937618543A3516EA876232A1EA87E44F89E16D5FE711474D`.
- J. Bourgain and M. Z. Garaev, *Kloosterman sums in residue rings*, local `outputs/G419/sources/bourgain_garaev_1309.1124.pdf`, SHA-256 `3746ADB39E0A64BDBAB19F49596E9623BA943CA505211B95224ED0CA04D8D785`.

Primary Irving pages containing Lemmas 2.2, 2.3, 3.1 and the proof were extracted independently before the final no-go was formulated.

---

## T02. Exact Irving moment interface

Irving defines `J_M^(k)(q)` as the number of `2k`-tuples satisfying the reciprocal congruence

\[
\overline{m_1}+\cdots+\overline{m_k}
\equiv
\overline{m_{k+1}}+\cdots+\overline{m_{2k}}\pmod q.
\]

Lemma 2.2 proves that the exact rational equation

\[
\frac1{m_1}+\cdots+\frac1{m_k}
=
\frac1{m_{k+1}}+\cdots+\frac1{m_{2k}}
\tag{T02.1}
\]

has `O(T^{k+epsilon})` solutions on a length-`T` box. Its key structural observation is that the product of all `2k` denominators is square-full: every prime divisor must occur in at least two denominators.

Lemma 2.3 then gives the averaged count

\[
\sum_{q\asymp Q}J_T^{(k)}(q)
\ll (QT^k+T^{2k})T^\varepsilon.
\tag{T02.2}
\]

The `QT^k` term is the exact-rational part (T02.1), since those tuples solve the congruence for every coprime modulus. The `T^{2k}` term comes from nonzero integer numerators `F`, each admitting only divisor-many `q\asymp Q`.

In Lemma 3.1, Hölder plus extension of the outer variable to a complete residue system gives

\[
|W|^{2k}\ll L^{2k-1}QJ_T^{(k)}(q),
\]

and hence

\[
\sum_{q\asymp Q}\max_{(a,q)=1}|W_{a,q}|
\ll
Q\left(
Q^{1/(2k)}L^{(2k-1)/(2k)}T^{1/2}
+L^{(2k-1)/(2k)}T
\right)Q^\varepsilon.
\tag{T02.3}
\]

The first term comes from the exact-rational `QT^k` contribution; the second comes from the non-rational `T^{2k}` contribution.

---

## T03. Exact fourth-moment rational diagonal classification

Let a positive rational reciprocal sum be reduced as

\[
s=\frac AB,\qquad (A,B)=1.
\]

Then

\[
\frac1x+\frac1y=\frac AB
\]

is equivalent to the exact divisor equation

\[
\boxed{(Ax-B)(Ay-B)=B^2.}
\tag{T03.1}
\]

Proof: `Axy=B(x+y)` and completing the product gives (T03.1).

Thus the complete pair fiber is parameterized by positive divisors `r|B^2`:

\[
x=\frac{B+r}{A},
\qquad
y=\frac{B+B^2/r}{A},
\tag{T03.2}
\]

subject only to integrality and the dyadic support. The permutation involution is

\[
r\longleftrightarrow B^2/r.
\]

This gives an exact classification of the fourth rational diagonal. Importantly, permutation pairs are not the whole exact diagonal. Non-permutation fibers genuinely occur. A finite exact example inside `(100,200]` is

\[
\frac1{102}+\frac1{187}
=
\frac1{110}+\frac1{165}
=
\frac1{66}.
\tag{T03.3}
\]

For the Möbius weights the two pair products in (T03.3) even have opposite signs. So some non-permutation exact fibers can cancel after weighting. This is real structure, but it does not yield a uniform fixed power; the prime-fiber obstruction below survives.

---

## T04. Exact sixth-moment rational diagonal classification

For a reduced target `s=A/B` and a chosen third denominator `z`, write

\[
s-\frac1z=\frac{Az-B}{Bz}
=
\frac{A_z}{B_z}
\]

in lowest terms. Then every triple representation

\[
\frac1x+\frac1y+\frac1z=s
\]

is obtained exactly by applying (T03.1)-(T03.2) to the reduced pair target `A_z/B_z`.

Thus sixth-moment exact fibers admit an exact recursive divisor classification: choose `z`, reduce `s-1/z`, then choose a divisor of `B_z^2` satisfying integrality and support. Structurally they split into:

1. full permutation triples;
2. `2+1` lifts of fourth-moment collisions (one common denominator on the two sides);
3. genuinely six-way rational collisions with no shared denominator.

The lifted class is already nonempty: adjoining any legal `z` to (T03.3) produces a non-permutation exact six-tuple.

Irving's square-full-product argument applies to all three classes and yields the global `T^{3+epsilon}` upper bound.

---

## T05. Prime-fiber rigidity lemma

### Lemma G467-A

Let `p_1,...,p_k` be distinct primes in `(T,2T]`. If positive integers `n_1,...,n_k` in the same interval satisfy

\[
\sum_{i=1}^k\frac1{p_i}
=
\sum_{j=1}^k\frac1{n_j},
\tag{T05.1}
\]

then the multisets are equal:

\[
\{n_1,\ldots,n_k\}=\{p_1,\ldots,p_k\}.
\]

**Proof.** Multiply (T05.1) by the product of all `2k` denominators. Reducing modulo one left prime `p_i`, equality forces `p_i` to divide at least one other denominator. It cannot divide another distinct left prime. Hence it divides some `n_j`. But `p_i>T` and `n_j<=2T`, while `2p_i>2T`, so the only possible multiple in the dyadic interval is `n_j=p_i`. Distinct `p_i` use distinct right slots, proving the claim. ∎

This is the sharp local form of the square-full-product mechanism on a prime subfamily.

---

## T06. The actual coefficient classes still have full-power exact energy

For a coefficient sequence `b` on `(T,2T]`, define its exact rational `k`-fold reciprocal convolution

\[
R_k(b;s)
=
\sum_{m_1,\ldots,m_k\asymp T\atop \sum 1/m_i=s}
\prod_{i=1}^k b(m_i),
\]

and exact rational energy

\[
\mathfrak D_k(b)=\sum_s|R_k(b;s)|^2.
\tag{T06.1}
\]

Lemma G467-A gives a rigorous prime-fiber floor.

### Möbius coefficient

For `b(m)=mu(m)`, distinct prime tuples have product `(-1)^k` and their reciprocal sum fiber contains only their `k!` permutations. Hence

\[
\mathfrak D_k(\mu)
\ge
(k!)^2\binom{\pi(2T)-\pi(T)}k
= T^{k-o(1)}
\qquad(k=2,3).
\tag{T06.2}
\]

Thus Möbius signs can cancel some composite non-permutation fibers, but they cannot remove a fixed power of the exact rational fourth/sixth energy.

### von Mangoldt coefficient

Normalize by the harmless logarithm, `b(m)=Lambda(m)/log(2T)`, so `|b|=O(1)`. On primes in `(T,2T]`, `b(p)` is bounded below by a positive constant. The same rigid prime fibers give

\[
\mathfrak D_k(\Lambda/\log(2T))=T^{k-o(1)}
\quad\text{from below}.
\tag{T06.3}
\]

Unnormalized `Lambda` only adds logarithmic factors.

### The `c(k)` coefficient

Before smooth localization, `c(k)=1` exactly, so the same prime fibers give `T^{k-o(1)}`. Smooth dyadic localization is analytic support bookkeeping, not an arithmetic sign source. A coefficient-uniform theorem must in particular accept the literal `c=1` case.

Therefore **each of the three coefficient classes appearing in the Type-III atom has exact rational fourth/sixth energy of full power `T^k`, up to logarithms/subpowers**.

---

## T07. Exact fourth/sixth exponent ledger

Take Irving's binary shadow with

\[
L=T^2,\qquad M=T.
\]

### Fourth moment: `k=2`

The exact-rational term in (T02.3) is

\[
Q^{5/4}T^2
=N^{5/8+2\beta/3},
\tag{T07.1}
\]

and is saving exactly for

\[
\beta<\frac9{16}.
\]

The non-rational term is

\[
QT^{5/2}
=N^{1/2+5\beta/6},
\tag{T07.2}
\]

which remains saving up to `beta<3/5`, in particular throughout Route200.

At the hostile top `beta=7/12`,

\[
Q^{5/4}T^2=N\,T^{1/14},
\qquad
QT^{5/2}=N\,T^{-1/14}.
\tag{T07.3}
\]

So the fourth moment is exactly the tempting centered-diagonal attack: if the exact energy `QT^2` could be improved by

\[
T^{-2/7-\varepsilon},
\]

its fourth root would supply the required `T^{-1/14-epsilon}` output gain.

But (T06.2)-(T06.3) show that no coefficient-uniform exact-energy inequality, and no argument using only the individual `mu/Lambda/1` coefficient class at the rational-fiber level, can produce such a fixed-power reduction.

### Sixth moment: `k=3`

The exact-rational term is

\[
Q^{7/6}T^{13/6}
=N^{7/12+13\beta/18},
\tag{T07.4}
\]

which is saving up to

\[
\beta<\frac{15}{26}.
\]

The non-rational term is

\[
QT^{8/3}
=N^{1/2+8\beta/9},
\tag{T07.5}
\]

and is saving **only** for

\[
\beta<\frac9{16}.
\]

At `beta=7/12`, the exact-rational term misses by only `T^{1/42}`, but the non-rational term misses by the larger factor `T^{2/21}`. Therefore even a hypothetical perfect subtraction of the sixth-moment rational diagonal would not open the post-`9/16` strip within Irving's same averaged-moment architecture. The binding obstruction has moved to the non-rational congruence sector.

This explains why switching from fourth to sixth moment does not rescue the centered-diagonal idea.

---

## T08. Why post-moment subtraction is not a legal proof step

The exact rational diagonal is **not a linear summand of the original Type-III exponential sum**. It is created after taking `|W|^{2k}`, expanding, and applying residue orthogonality.

Consequently, writing schematically

\[
\text{moment}=\text{rational diagonal}+\text{remainder}
\]

does not allow one to replace the moment by the remainder. The removed diagonal must still be bounded, or one must prove a signed cross-cancellation theorem at an earlier linear/bilinear/trilinear stage.

For unweighted/nonnegative coefficients, every rational solution contributes positively, so there is no cancellation to exploit after expansion. In particular the coefficient-uniform class contains `b=1`, for which permutation tuples alone give `T^k` and Irving's `QT^k` contribution is power-sharp.

For signed Möbius weights, cancellations among non-permutation rational fibers do occur (T03.3), but Lemma G467-A leaves `T^{k-o(1)}` rigid prime fibers. More importantly, a theorem that first replaces coefficients by absolute values has already erased precisely the sign needed to exploit any such cancellation.

Thus a successful use of coefficient signs would have to precede the positive Hölder/orthogonality step. That would be a genuinely coefficient-sensitive trilinear/dispersion theorem, not a centered version of the existing coefficient-uniform energy inequality.

---

## T09. Linear coefficient centering also fails to create the needed gain

Three obvious centerings were tested conceptually.

1. `mu - average(mu)`: the dyadic average is `o(1)`, while on primes `mu(p)=-1`; the rigid prime-fiber floor remains `T^{k-o(1)}`.
2. `Lambda - average(Lambda)`: after logarithmic normalization, prime values remain order `1`; the prime-fiber floor again survives. Moreover splitting `Lambda=(Lambda-1)+1` introduces a separate `1`-coefficient Type-III piece with the same reciprocal diagonal.
3. `c-1`: before localization `c=1`, so this “centering” is zero but the restored mean piece is exactly the original `k`-sum. It is not a Poisson zero/principal term that can be discarded.

Hence linear coefficient centering merely redistributes the same hard component unless one proves cross-cancellation between the centered and mean pieces. Estimating them separately reconstructs the original obstruction.

---

## T10. Finite exact diagnostics

As finite evidence only, exact Fraction arithmetic was used on dyadic intervals for `T=12,20,32,50`.

For `b=1`, `mu`, and normalized `Lambda`, both fourth and sixth exact rational energies stayed at the natural `T^k` power. At `T=50`:

- fourth: `D_2(1)/T^2=2.0136`, `D_2(mu)/T^2=0.708`;
- sixth: `D_3(1)/T^3=6.15376`, `D_3(mu)/T^3=1.232448`.

Normalized `Lambda` showed only the expected logarithmic sparsity, not a power gain. Mixed-sign non-permutation Möbius fibers first appeared in this check, e.g. (T03.3), confirming that the no-go must be based on rigid fibers / theorem uniformity rather than the false claim that every Möbius rational fiber has one sign.

These computations are `finite_verified` diagnostics only; the proof-level obstruction is Lemma G467-A plus the exponent ledger.

---

## T11. Classification and remaining opening

- Irving Lemmas 2.2/2.3/3.1: **literature, primary checked**.
- Bourgain-Garaev reciprocal-energy results: **literature, primary checked; no weighted centered theorem eliminating the exact diagonal**.
- Fourth rational fiber divisor parameterization: **proved_lemma**.
- Sixth rational fiber recursive classification: **proved_lemma**.
- Prime-fiber rigidity: **proved_lemma**.
- Full-power exact fourth/sixth energy for `mu`, normalized `Lambda`, and `1` via prime fibers: **proved_lemma at power level**.
- Fourth-moment centered-energy target: would require `T^{-2/7}` in the exact energy to yield `T^{-1/14}` after the fourth root; **refuted for coefficient-uniform energy inequalities**.
- Sixth-moment diagonal centering: **no-go within Irving architecture**, because its non-rational term already binds at `beta=9/16`.
- A genuinely joint coefficient-sensitive pre-Hölder trilinear theorem: **OPEN**.
- Signed physical `mu(q)` averaging: deliberately left to G468.
- Complete H5 / Goldbach: **OPEN**.

No Lean/lake was run. No push was performed.

## T12. Freeze record

`RESULT.md` was frozen read-only after final text validation.

Frozen SHA-256:

`7072E9458AAEB74ED2EDAF13C1CA788347D53F0997B64CCCC081F93335581576`

Pre-completion checks passed: exact two-file scope, strict UTF-8/control-character scan, `git diff --check`, and secret scan.

Durable completion accepted: `goldbach-g467-260830` -> `COMPLETED` with the frozen hash above.
