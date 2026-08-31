# G670 PROVISIONAL — STRICT-BLIND determinant-prime separation/local-factor audit

Date: 2026-08-31
Blind status at freeze: **G662, Route323, Route328 and their derivatives unread.**
Allowed basis: protocol/task; hostile-certified Routes289/304 and pre-305 structural ancestors Routes244/248/254/277 only.

## Provisional verdict

**PASS structural separation; NO local-factor power saving.**

On the Route289/304 live M1 fibre write
\[
L_i(k)=b_i=B_i+q_i k,\qquad i=1,2,
\]
with squarefree moduli `q_i`, full own/cross unit conditions, no shared physical semiprime prime, and
\[
D:=q_2b_1-q_1b_2=q_2B_1-q_1B_2=N_0(j_2-j_1)\ne0.
\]
Let
\[
g=(q_1,q_2).
\]
The following identities are exact.

## 1. Determinant/modulus gcd anatomy

Because `(b_1,q_1)=1`,
\[
(D,q_1)=(q_2b_1,q_1)=(q_2,q_1)=g.
\]
Similarly
\[
\boxed{(D,q_1)=(D,q_2)=g.}
\]
Since `q_1,q_2` are squarefree, their lcm is squarefree and every lcm-prime is either common or exclusive. Hence
\[
\boxed{(D,[q_1,q_2])=g.}
\]
Writing `q_i=g u_i`, we have `(u_1,u_2)=1` and, by squarefreeness, `(g,u_1u_2)=1`. The preceding identities imply
\[
\boxed{(D/g,u_1u_2)=1.}
\]
No claim is made that `(D/g,g)=1`; a common modulus prime may divide `D` to higher order.

Thus a prime dividing exactly one modulus cannot divide `D`. The only determinant primes lying in `q_1q_2` are the common-modulus primes `p|g`.

## 2. Determinant/physical-semiprime separation

The live Route289 packet has
\[
(b_1,b_2)=1,
\qquad
(b_1b_2,q_1q_2)=1.
\]
Reducing `D=q_2b_1-q_1b_2` modulo `b_1` gives
\[
(D,b_1)=(q_1b_2,b_1)=1,
\]
and symmetrically `(D,b_2)=1`. Therefore
\[
\boxed{(D,b_1b_2)=1.}
\]
In particular every true prime factor of either physical semiprime is disjoint from every determinant prime and from every modulus prime on the live core.

This is stronger than a heuristic “generic coprimality”: it is forced by the exact determinant equation together with the already-certified own-unit and no-shared-prime restrictions.

## 3. Prime-by-prime root anatomy

For a prime `p`, consider the two affine forms modulo `p`.

### (a) `p|g`
Then `p|q_1,q_2`. Own-unit gives `B_1,B_2` nonzero mod `p`, so neither form has a root modulo `p`. Although `p|D`, this is **not** a two-root collision prime.

### (b) `p|q_1/g`, `p\nmid q_2`
`L_1` is a nonzero constant mod `p`; `L_2` has one root. The cross-unit selector removes exactly that opposite-form root. Also `p\nmid D` by `(D,q_1)=g`.
The reflected case is identical.

### (c) `p\nmid q_1q_2`
Both forms have one root. Their roots coincide iff
\[
-q_1^{-1}B_1\equiv -q_2^{-1}B_2\pmod p,
\]
iff
\[
q_2B_1-q_1B_2=D\equiv0\pmod p.
\]
Hence the union of bad roots has cardinality
\[
\nu_p=
\begin{cases}
1,&p|D,\\
2,&p\nmid D.
\end{cases}
\]

## 4. Unit-normalized two-form local factor

Define `U_p` to be the inherited local own/cross-unit selector. Define the local covariance factor by conditioning on `U_p` and then normalizing by the product of the two conditional one-form `p`-unit densities:
\[
F_p^U=
\frac{\Pr(p\nmid L_1L_2\mid U_p)}
{\Pr(p\nmid L_1\mid U_p)\Pr(p\nmid L_2\mid U_p)}.
\]
This gives exactly
\[
\boxed{
F_p^U=
\begin{cases}
1,&p|q_1q_2,\\[2mm]
\dfrac{p}{p-1},&p\nmid q_1q_2,\ p|D,\\[3mm]
\dfrac{1-2/p}{(1-1/p)^2}
=1-\dfrac1{(p-1)^2},&p\nmid q_1q_2D.
\end{cases}}
\]
The first line is the important normalization point: common modulus primes `p|g` divide `D`, but they contribute `1`, not `p/(p-1)`; exclusive modulus primes are also neutral after the exact cross-unit conditioning.

At `p=2`, the generic-distinct case gives zero. Such a parity-inadmissible fibre has no odd-odd physical semiprime support. On the asymptotic live core the semiprime factors are hostile-certified to be power-sized and hence odd; every nonempty live fibre therefore has the admissible `p=2` factor (`1` if 2 is a modulus prime, or `2` for an off-modulus determinant collision).

## 5. No fixed K-power from local support

For odd generic primes,
\[
1-\frac1{(p-1)^2}>0,
\qquad
\sum_{p\ge3}\frac1{(p-1)^2}<\infty,
\]
so the infinite generic product converges to a positive constant. Replacing a generic prime by a modulus prime changes its factor to `1`; replacing it by an off-modulus determinant prime changes its factor to `p/(p-1)>1`. Thus every admissible live fibre satisfies
\[
\boxed{F^U(q_1,q_2,D)\gg 1.}
\]
Moreover
\[
F^U(q_1,q_2,D)
\ll
\prod_{\substack{p|D\\p\nmid q_1q_2}}\frac p{p-1}.
\]
If `r=omega(D)`, then `|D|\ge r!` up to an irrelevant constant once the distinct determinant primes are ordered, so `r=O(log|D|/loglog|D|)`. Since each `p/(p-1)<=2`, the product is `|D|^{o(1)}`. Therefore
\[
\boxed{1\ll F^U\ll |D|^{o(1)}.}
\]
On fixed-power strict M1 cells this cannot contain any uniform `K^{-delta}` saving. Local support can delete an inadmissible parity fibre exactly, but once a physical live fibre exists its unit-normalized local anatomy is non-small and determinant collisions are favorable, not suppressive.

## 6. Consequence for the theorem target

Determinant-prime separation prevents using a determinant prime as one of the two actual semiprime primes on either side. The local Euler/sieve anatomy therefore does not manufacture the missing covariance gain.

The shortest remaining theorem is still a genuinely signed fixed-target covariance bound for the exact Route289/304 live packet: for some fixed `delta>0`,
\[
\boxed{|\mathcal M_{\rm live}|\ll ARK^{2-\delta}N^{o(1)},}
\]
where `mathcal M_live` retains the exterior `mu(q_1)mu(q_2)`, the positive primitive-conductor weights/localizers, both centered semiprime structures, the exact common-`k` one-count (equivalently Route304's normalized common-`u` selector), and the low-gcd/high-lcm large-separation restrictions. No absolute value or positive norm may erase the physical signs before this covariance is obtained.

## 7. Diagnostic only

`outputs/G670/independent_check.py` exhaustively found and checked 250 small live examples with squarefree moduli and squarefree semiprime values. It verifies the gcd identities and the prime-by-prime root-count classification through primes <=53. This is corroboration only; the proofs above are exact algebra.

## Blind provisional classification

- determinant/modulus gcd identities: **PROVED_LEMMA**;
- determinant/physical-semiprime separation: **PROVED_LEMMA**;
- unit-conditioned root count/local factors: **PROVED_LEMMA**;
- admissible local product bounded below by a positive constant and above by `|D|^{o(1)}`: **PROVED_LEMMA**;
- fixed `K^{-delta}` saving from local support/sieve anatomy: **REFUTED as a uniform live-fibre mechanism**;
- shortest remaining signed covariance theorem: **OPEN**;
- M1 route closure: **OPEN**;
- Goldbach conjecture: **OPEN**.
