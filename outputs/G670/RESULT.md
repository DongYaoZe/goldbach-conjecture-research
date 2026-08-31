# G670 RESULT — blind hostile duplicate of M1 determinant-prime separation/local-factor anatomy

Date: 2026-08-31
Durable child: `goldbach-g670-260831`

## Verdict

**PASS WITH ONE HOSTILE WORDING REPAIR.**

The strict-blind derivation independently confirms the main structural content later found in G662/Route323:

1. on the hostile-certified Route289/304 final M1 fibre, determinant primes outside the common modulus gcd are disjoint from both squarefree moduli and from both physical semiprimes;
2. the exact unit-normalized two-form local factor is
\[
\boxed{
\sigma_p(D;q_1,q_2)=
\begin{cases}
1,&p\mid q_1q_2,\\[2mm]
\dfrac{p}{p-1},&p\nmid q_1q_2,\ p\mid D,\\[3mm]
1-\dfrac1{(p-1)^2},&p\nmid q_1q_2D;
\end{cases}}
\]
3. on every nonempty parity-admissible live fibre the local product is bounded below by an absolute positive constant and above by a subpower factor, so **local support/sieve anatomy contains no fixed `K^{-delta}` saving**;
4. the remaining theorem is still a genuinely signed determinant-relative centered semiprime covariance retaining exterior `mu(q_1)mu(q_2)` and the exact common-`u`/common-`k` one-count.

The hostile repair is a precision issue in G662 §4, not in Route323's maintained statement. From
\[
(D,\operatorname{rad}(q_1q_2))=g,
\qquad g=(q_1,q_2),
\]
one may say that every **determinant prime outside `g`** is off-modulus, or equivalently
\[
\left(\frac{\operatorname{rad}(D)}g,q_1q_2\right)=1.
\]
One may **not** say that every prime of `D/g` is off-modulus: if a common modulus prime divides `D` to exponent at least two, it survives division by the squarefree `g`.

This repair does not alter Route323 or Route328's M1 frontier. Whole M1 remains **OPEN**. Goldbach remains **OPEN**.

---

## 1. Blindness protocol and frozen provisional

Before the provisional freeze I did **not** read:

- `outputs/G662/*`;
- Route323;
- Route328;
- derivatives depending on those outputs.

The strict-blind basis was:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G670.md`;
- hostile-certified Routes289 and 304;
- only the explicitly cited pre-305 structural ancestors Routes244/248/254/277 needed to decode the final M1 fibre.

The blind provisional was frozen read-only before comparison:

`PROVISIONAL.md` SHA-256

`861CE9535BD3C895883EB9FE35775DD2CDCE6452B79EF24FF936C6D4AB5CA75C`.

The comparison phase began only after this freeze.

---

## 2. Final hostile-certified M1 fibre

Write
\[
q_j=q_0+a_0j,\qquad B_j=B_0+c_0j,\qquad b_{j,k}=B_j+q_jk,
\]
with
\[
a_0B_0-q_0c_0=N_0.
\]
For two distinct live rows put
\[
q_i=q_{j_i},\quad B_i=B_{j_i},\quad b_i=B_i+q_i k,
\quad \Delta=j_2-j_1,
\]
and
\[
\boxed{D:=q_2b_1-q_1b_2=q_2B_1-q_1B_2=N_0\Delta\ne0.}
\tag{2.1}
\]
Let
\[
g=(q_1,q_2).
\]

The Route289 live core may impose:

- squarefree physical Möbius moduli `q_1,q_2`;
- large row separation `|Delta|=K^(1-o(1))`;
- low shared gcd / huge lcm;
- own units `(b_i,q_i)=1`;
- cross units `(b_1,q_2)=(b_2,q_1)=1`;
- no shared physical semiprime prime, hence `(b_1,b_2)=1`;
- both true centered semiprime structures and the exterior physical Möbius signs retained.

Consequently
\[
\boxed{(b_1b_2,q_1q_2)=1,\qquad (b_1,b_2)=1.}
\tag{2.2}
\]

---

## 3. Exact determinant/modulus gcd relations

From (2.1), modulo `q_1`,
\[
D\equiv q_2b_1\pmod{q_1}.
\]
Since `(b_1,q_1)=1`,
\[
(D,q_1)=(q_2,q_1)=g.
\]
Similarly
\[
\boxed{(D,q_1)=(D,q_2)=g.}
\tag{3.1}
\]

Because `q_1,q_2` are squarefree, their lcm is squarefree. A prime in `[q_1,q_2]` is either common, hence in `g`, or belongs to exactly one modulus. By (3.1), an exclusive modulus prime cannot divide `D`. Therefore
\[
\boxed{(D,[q_1,q_2])=g.}
\tag{3.2}
\]
Equivalently,
\[
\boxed{(D,\operatorname{rad}(q_1q_2))=g.}
\tag{3.3}
\]

Write
\[
q_1=gu_1,\qquad q_2=gu_2.
\]
Squarefreeness gives
\[
(u_1,u_2)=1,\qquad (g,u_1u_2)=1.
\]
Equation (3.1) gives
\[
\boxed{(D/g,u_1u_2)=1.}
\tag{3.4}
\]

**Hostile valuation warning.** Nothing above implies `(D/g,g)=1`. If `p|g` and `p^2|D`, then `p|D/g`. The exact prime-separation object is instead
\[
\boxed{\left(\frac{\operatorname{rad}(D)}g,q_1q_2\right)=1.}
\tag{3.5}
\]

Thus the safe sentence is: every determinant prime **outside the common modulus gcd `g`** is disjoint from both moduli.

---

## 4. Exact determinant/physical-semiprime separation

Reduce (2.1) modulo `b_1`:
\[
D\equiv -q_1b_2\pmod{b_1}.
\]
Using `(q_1,b_1)=1` and `(b_1,b_2)=1`,
\[
(D,b_1)=1.
\]
By symmetry,
\[
(D,b_2)=1.
\]
Hence
\[
\boxed{(D,b_1b_2)=1.}
\tag{4.1}
\]

Therefore every true prime factor of either physical semiprime is disjoint from every determinant prime. Combined with (2.2), every physical semiprime prime is also disjoint from both physical moduli.

This is exact algebra, not a density heuristic.

---

## 5. Complete prime-by-prime root anatomy

Let
\[
F_i(k)=B_i+q_i k.
\]
For a prime `p`, let `nu_{i,p}` be the number of roots of `F_i(k)=0 mod p`, and `nu_p` the number of roots of `F_1F_2=0 mod p`.

### 5.1 Common modulus prime `p|g`

Both slopes vanish mod `p`. Own unit makes `B_1,B_2` nonzero mod `p`, hence
\[
\nu_{1,p}=\nu_{2,p}=\nu_p=0.
\tag{5.1}
\]
Although `p|D`, this is **not** a root-collision prime.

### 5.2 Exclusive modulus prime

Suppose `p|q_1/g`, `p\nmid q_2`. Then `F_1` is a nonzero constant and `F_2` has exactly one root. Thus
\[
\nu_{1,p}=0,\quad \nu_{2,p}=1,\quad \nu_p=1.
\tag{5.2}
\]
By (3.1), `p\nmid D`. The reflected case is identical.

The inherited cross-unit selector removes precisely the opposite-form root on the live packet.

### 5.3 Prime outside both moduli

If `p\nmid q_1q_2`, each form has one root. They coincide iff
\[
-q_1^{-1}B_1\equiv -q_2^{-1}B_2\pmod p,
\]
iff
\[
q_2B_1-q_1B_2=D\equiv0\pmod p.
\]
Hence
\[
\boxed{
\nu_p=
\begin{cases}
1,&p|D,\\
2,&p\nmid D.
\end{cases}}
\qquad (p\nmid q_1q_2).
\tag{5.3}
\]

---

## 6. Exact unit-normalized two-form local factor

Normalize the joint allowed density by the product of the two one-form allowed densities, after inheriting the exact unit selector. Equivalently,
\[
\sigma_p=
\frac{1-\nu_p/p}
{(1-\nu_{1,p}/p)(1-\nu_{2,p}/p)}.
\tag{6.1}
\]
Substituting (5.1)--(5.3) gives
\[
\boxed{
\sigma_p(D;q_1,q_2)=
\begin{cases}
1,&p\mid q_1q_2,\\[2mm]
\dfrac{p}{p-1},&p\nmid q_1q_2,\ p\mid D,\\[3mm]
1-\dfrac1{(p-1)^2},&p\nmid q_1q_2D.
\end{cases}}
\tag{6.2}
\]

The first line is the main normalization point: a common modulus prime `p|g` is also a determinant prime but contributes `1`, not `p/(p-1)`.

For `p=2`, the generic-distinct line is zero. Such a fibre is parity-inadmissible for the asymptotic live physical semiprime packet, whose hostile-certified prime factors are power-sized and hence odd. Every nonempty live fibre therefore has the admissible parity alternative: `2|q_1q_2` (local factor `1`) or an off-modulus determinant collision `2|D` (local factor `2`).

---

## 7. Compatibility with Route304 common-u selector

Route304 writes the complete determinant fibre as
\[
b_1=B_1+(q_1/g)u,\qquad b_2=B_2+(q_2/g)u,
\]
with the physical line exactly one class `u=u_* mod g` (in the canonical coordinates, `u=gk`).

If `(p,g)=1`, multiplication by `g` permutes residues mod `p`, so the local root ledger in `u` is identical to that in `k`.

If `p|g`, the physical selector fixes one residue mod `p`; own-unit makes both corresponding physical values nonzero. This is exactly the `sigma_p=1` case.

Thus the normalized common-u projector preserves (6.2) exactly. No hidden polynomial factor in `g` arises from local support.

---

## 8. Local product scale and the fixed-power no-go

For an admissible fibre define the truncated support product
\[
\mathfrak S_z(D;q_1,q_2)=\prod_{p\le z}\sigma_p(D;q_1,q_2).
\tag{8.1}
\]
This is only a local-support diagnostic, not a claimed asymptotic main term for the true centered semiprime covariance.

For odd generic primes,
\[
1-\frac1{(p-1)^2}>0,
\qquad
\sum_{p\ge3}\frac1{(p-1)^2}<\infty,
\]
so the generic Euler product has a positive limit. Replacing a generic prime by a modulus prime changes its factor to `1`; replacing it by an off-modulus determinant prime changes it to `p/(p-1)>1`. Hence every parity-admissible live fibre has
\[
\boxed{\mathfrak S_z(D;q_1,q_2)\gg1}
\tag{8.2}
\]
uniformly in `z`.

Also
\[
\mathfrak S_z(D;q_1,q_2)
\ll
2\prod_{\substack{p|D\\p\nmid q_1q_2}}\frac p{p-1}.
\tag{8.3}
\]
If `r=omega(D)`, the product of `r` distinct primes is at least `r!`, so
\[
r=O\!\left(\frac{\log(3|D|)}{\log\log(3|D|)}\right).
\]
Since `p/(p-1)<=2`, (8.3) is
\[
|D|^{o(1)}.
\]
Therefore
\[
\boxed{1\ll\mathfrak S_z(D;q_1,q_2)\ll |D|^{o(1)}.}
\tag{8.4}
\]

This is already enough to answer the G670 question: on every nonempty live fibre the unit-normalized local anatomy is **not small at all**, so it cannot provide a uniform fixed `K^{-delta}` gain. Determinant collisions make the two-form avoidance problem locally easier, not harder.

A positive/absolute two-form sieve can recover ordinary density/logarithmic information, but not the required fixed-power covariance saving after the semiprime normalization.

---

## 9. Shortest remaining signed covariance theorem

Let `X` denote the full outer state of the hostile-certified Route289/304 survivor, including determinant-gcd and primitive-conductor partitions. Put
\[
g_X=(q_1,q_2),\qquad q_i'=q_i/g_X,
\]
and let
\[
L_i(u)=B_i+q_i'u.
\]
Retain the exact physical selector `u=u_* mod g_X`, all live unit/no-shared restrictions, and the true centered one-count semiprime coefficient `beta_K^circ`.

Schematically define
\[
\mathcal C_X=
\sum_{u\in I_X}
1_{u\equiv u_*\ (g_X)}
W_X(u)
\beta_K^\circ(L_1(u))
\overline{\beta_K^\circ(L_2(u))}.
\tag{9.1}
\]
Then the shortest sufficient new input is: for some fixed `delta>0`,
\[
\boxed{
\left|
\sum_{X\in\mathscr X_{\rm live}}
\mu(q_1)\mu(q_2)
W_{\rm out}(X)\mathcal C_X
\right|
\ll ARK^{2-\delta}N^{o(1)}.
}
\tag{9.2}
\]

The positive primitive-conductor weights/localizers belong inside `X` and `W_out`. The exterior Möbius signs may not be replaced by positive norms. No target averaging is allowed: `N` stays fixed adversarially.

A pointwise bound for every single determinant fibre is stronger than necessary. The requested theorem is a **global signed determinant-relative centered semiprime covariance**.

---

## 10. Post-freeze comparison with G662 / Route323 / Route328

After `PROVISIONAL.md` was frozen, I read G662 and Routes323/328.

### Agreements

The blind result independently reproduces G662/Route323's central facts:

- `(D,b_1b_2)=1`;
- `(D,rad(q_1q_2))=g` on squarefree modulus support;
- the exact three-case local factor (6.2);
- common-u preservation of the local anatomy;
- local product only order-one/subpower;
- no deterministic `K^{-delta}` from local sieve support;
- the remaining theorem is signed determinant-relative centered semiprime covariance.

This gives an independent hostile duplicate of Route323's structural core. Route328's maintained sentence

> M1: final signed determinant-relative centered semiprime covariance with exact common-u selector; local sieve anatomy supplies no fixed power

survives unchanged.

### One wording repair in G662

G662 §4 states after the radical gcd identity that “every prime of `D/g` is disjoint from `q_1q_2b_1b_2`.” The `b_1b_2` part is harmless because `(D,b_1b_2)=1`, but the modulus part does not follow: a common modulus prime may occur in `D` to higher multiplicity.

A concrete affine diagnostic is
\[
q_0=a_0=B_0=1,\qquad c_0=0,
\]
\[
j_1=5,\quad j_2=9,\quad k=22.
\]
Then
\[
q_1=6,\quad q_2=10,\quad g=2,
\]
\[
b_1=133=7\cdot19,\qquad b_2=221=13\cdot17,
\]
with full unit/no-shared conditions, and
\[
D=10\cdot133-6\cdot221=4=N_0(j_2-j_1).
\]
Thus
\[
D/g=2
\]
still shares the modulus prime `2`.

This does **not** refute G662's main determinant-prime separation, nor Route323, both of which correctly speak about determinant primes **outside the common gcd**. The precise repair is simply
\[
\boxed{\text{replace `prime of D/g' by `prime of rad(D)/g', or by `determinant prime outside g'.}}
\]

---

## 11. Diagnostics

`outputs/G670/independent_check.py` is an independent diagnostic, not a proof. It checks 250 small squarefree-modulus / squarefree-semiprime live examples, all gcd identities, and local root counts through primes `<=53`. It also preserves the explicit `D/g` wording counterexample above.

The diagnostic passes.

---

## 12. Claim classification

- final Route289/304 fibre used as input: **HOSTILE-CERTIFIED INPUT**;
- `(D,q_1)=(D,q_2)=(D,[q_1,q_2])=g`: **PROVED_LEMMA**;
- `(D/g,(q_1/g)(q_2/g))=1`: **PROVED_LEMMA**;
- `(rad(D)/g,q_1q_2)=1`: **PROVED_LEMMA**;
- `(D,b_1b_2)=1`: **PROVED_LEMMA**;
- exact prime-by-prime root ledger: **PROVED_LEMMA**;
- exact unit-normalized factor (6.2): **PROVED_LEMMA**;
- common-u selector preserves local factor: **PROVED_LEMMA**;
- admissible local product `1 << S_z << |D|^{o(1)}`: **PROVED_LEMMA**;
- local support/sieve anatomy supplies a fixed `K^{-delta}`: **REFUTED as a uniform live-fibre mechanism**;
- G662 sentence “every prime of D/g is off-modulus”: **REFUTED / WORDING REPAIR REQUIRED**;
- Route323 structural core: **INDEPENDENTLY CORROBORATED**;
- signed covariance bound (9.2): **OPEN**;
- whole M1: **OPEN**;
- Goldbach conjecture: **OPEN**.

No external analytic theorem was used positively in G670; all new positive claims above are exact elementary algebra from hostile-certified project inputs. Finite checks are diagnostic only.

**Goldbach remains OPEN.**
