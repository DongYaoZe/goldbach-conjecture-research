# G902 RESULT — parity-sensitive signed perturbation of the repaired sieve

Date: 2026-09-01  
Target regime: one adversarial sufficiently large fixed even integer `N` throughout.  
Status: **proved signed perturbation cone + sharp repaired-source parity obstruction. Goldbach remains OPEN.**

## 1. Executive verdict

G902 obtains both a positive construction and a sharp obstruction.

### Positive result

The repaired bad-semiprime theorem can be inserted with an arbitrary nonnegative strength before positivity.  Let

\[
D^*_{1,2}(N)=P(N)+S(N)
\]

be the physical prime-plus-`P_2` count after the harmless complement-`1` cleanup, with every genuine semiprime complement canonically written once as

\[
N-p=rq,\qquad r\le q,
\]

and let

\[
B_a(N)=\#\{N=p+rq:\ r,q\text{ prime},\ r\le q,\ r>q^{a-1}\}
\]

be the repaired `a`-bad semiprime count.  Frozen G856 proves, from the repaired transfer chain, that for every fixed

\[
a>\frac{50}{29},
\]

\[
B_a(N)\le (K(a)+o_a(1))\,C(N)\frac{N}{\log^2N}.
\tag{1.1}
\]

Together with the frozen Runbo-Li lower interface used in G856,

\[
D^*_{1,2}(N)\ge (1.9728-o(1))\,C(N)\frac{N}{\log^2N},
\tag{1.2}
\]

this gives the following **genuine signed perturbation family**.  For fixed legal parameters `a_j>50/29` and coefficients `t_j>=0`, define

\[
\boxed{
\mathcal F_{\mathbf a,\mathbf t}(N)
:=D^*_{1,2}(N)-\sum_{j=1}^k t_j B_{a_j}(N).
}
\tag{1.3}
\]

Then rigorously

\[
\boxed{
\mathcal F_{\mathbf a,\mathbf t}(N)
\ge
\left(1.9728-\sum_{j=1}^k t_jK(a_j)-o_{\mathbf a,\mathbf t}(1)\right)
C(N)\frac{N}{\log^2N}.
}
\tag{1.4}
\]

The physical coefficient of a prime complement is exactly `1`, while a semiprime `rq` has coefficient

\[
\boxed{
1-\sum_{j:\,r>q^{a_j-1}}t_j.
}
\tag{1.5}
\]

Thus G902 **does prove a nontrivial negative semiprime correction before positivity**.  It is not a formal sign decoration: (1.4) is a fixed-target lower bound obtained in the legal direction from the repaired upper rows.

For example frozen G856 interval-certifies

\[
K(1.752)<1.9641848641430192048.
\]

Taking one row with `a=1.752` and `t=1/2` gives a pointwise weight `1` on primes, `1/2` on the `1.752`-bad semiprime branch, and `1` on the complementary semiprime branch, together with

\[
\boxed{
\mathcal F_{1.752,1/2}(N)
>
(0.99070756792849-o(1))\,C(N)\frac{N}{\log^2N}.
}
\tag{1.6}
\]

At `t=1` this specializes to the repaired restricted-Goldbach count already certified by G856.

### Sharp obstruction

The same construction exposes an exact parity blind core.  The repaired transfer exists only for `a>50/29`.  Therefore every legal bad-set row vanishes identically on

\[
\boxed{
\mathscr C_{m core}
:=\{rq:\ r,q\text{ prime},\ r\le q,\ r\le q^{21/29}\}.
}
\tag{1.7}
\]

Indeed `a-1>21/29` for every legal `a`, so a core semiprime is never `a`-bad.  Consequently every perturbation (1.3), no matter how many legal repaired rows are combined, has

\[
\boxed{
\text{prime coefficient}=1,
\qquad
\text{core-semiprime coefficient}=1.
}
\tag{1.8}
\]

This is a coefficientwise source-cone obstruction.  Any target weight that keeps prime coefficient `1` but gives even one core semiprime coefficient at most `1-epsilon` cannot be deduced from nonnegative combinations of the current repaired lower/upper rows alone.  A new theorem must put a signed or upper-bound row directly on the core.

The exact geometric meaning is especially clean.  With

\[
\rho:=\frac{\log r}{\log(rq)},
\]

condition `r<=q^(21/29)` is equivalent to

\[
\boxed{\rho\le\frac{21}{50}.}
\tag{1.9}
\]

Thus the repaired sieve has genuinely broken parity on the balanced outer band `rho>21/50`, but the entire inner semiprime band `rho<=21/50` remains coefficientwise indistinguishable from the binary-prime branch inside the present theorem cone.

This is sharper than a generic slogan that “sieves have a parity problem”: it identifies the exact surviving cell and proves that arbitrary iteration of the **currently repaired** correction cannot touch it.

---

## 2. Inputs and evidence status

No unfinished G899--G901 result was used; those output directories were absent at the G902 dependency gate.

The following frozen/hash-valid project results were used positively:

- **G856**, SHA-256 `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`: repaired bad-semiprime theorem on the full transfer support `a>50/29`, interval-certified threshold `a_*`, and the explicit `K(1.752)` enclosure;
- **G811**, SHA-256 `e1c6781ac2bb6e3ce213925d573324dc639f99d29f5eae05ef4b0ecf3990c62b`: exact branch-labelled residual parity contrast and nested-shell locking theorem;
- **G767**, SHA-256 `96b38a0b38b23e55d5b91465697f3bb432f8908effa6799b3b071cfecff6d8e3`: exact residual parity/divisor selectors and the direct well-factorable selector support wall;
- **G762**, SHA-256 `f3add781918f91585b729176bdf9ba8e2ffb16bd021fea0adf3919b3ef7f446c`: exact one-parameter prime/semiprime perturbation inside the earlier Li--Liu branch-labelled support.

All four `RESULT.md` files were independently re-hashed before use and were Windows read-only.

G902 invokes **no new external theorem positively** beyond these frozen project inputs.  In particular, it does not silently treat a provisional sibling statement as literature.  The external primary-source audits on which G856/G767/G811 depend remain those recorded in their frozen traces; G902's new statements below are exact algebra and consequences of the frozen project theorem interfaces.

---

## 3. Exact physical state space and one-count

Fix one sufficiently large even `N`.  Remove the possible complement `1` exactly as in the repaired chain; this changes the count by at most `1` and is asymptotically irrelevant.  Every remaining `P_2` complement counted by `D^*_{1,2}` is either

1. a prime `q`; or
2. a genuine semiprime `rq` with a unique canonical ordering `r<=q`.

Write

\[
P(N)=\#\{p:\ N-p\text{ prime}\},
\]

and let `S(N)` denote the canonical semiprime count.  Then

\[
D^*_{1,2}=P+S.
\tag{3.1}
\]

There is no factor of two on nonsquare semiprimes and no half-weight on squares.  A square `r=q` belongs to every sufficiently restrictive bad set because `a<2`, but it is still counted once under the canonical orientation.

For a semiprime state define the exact shape parameter

\[
\eta(r,q):=\frac{\log r}{\log q}\in(0,1].
\tag{3.2}
\]

Then

\[
r>q^{a-1}
\quad\Longleftrightarrow\quad
\eta>a-1.
\tag{3.3}
\]

Hence

\[
B_a=\sum_{rq\in S}1_{\eta(r,q)>a-1}.
\tag{3.4}
\]

Substituting (3.4) into (1.3) immediately proves the physical coefficient formula (1.5).  No analytic estimate is involved in this step.

---

## 4. The repaired signed perturbation cone

The useful point is that the sign in (1.3) is legal.  Equation (1.1) is an **upper bound** for a physical nonnegative bad-semiprime count.  Therefore multiplying it by `-t_j`, `t_j>=0`, gives

\[
-t_jB_{a_j}
\ge
-t_j(K(a_j)+o(1))X_N,
\qquad
X_N:=C(N)\frac{N}{\log^2N}.
\tag{4.1}
\]

Adding these inequalities to the physical total-count lower bound (1.2) gives (1.4).  No Möbius, Heath--Brown, `kappa`, root-number, or lower-sieve sign is recreated after an absolute theorem has erased it.

Thus the maximal finite perturbation cone generated by the current repaired rows has coefficient functions

\[
\boxed{
c_{\mathbf a,\mathbf t}(\eta)
=1-\sum_jt_j1_{\eta>a_j-1},
\qquad t_j\ge0,\quad a_j>50/29.
}
\tag{4.2}
\]

These are decreasing step functions of the semiprime balance parameter `eta`, normalized to `1` on the prime branch.

If one wants the perturbation itself to remain pointwise nonnegative, it suffices to impose

\[
\sup_\eta\sum_{j:\eta>a_j-1}t_j\le1.
\tag{4.3}
\]

This condition is **not** required for the lower inequality (1.4): a signed weight may have negative outer-cell coefficients because the corresponding physical bad count is controlled from above.  But (4.3) is useful when one wants an actual nonnegative detector.

The same description extends formally to a positive finite measure `nu` on legal thresholds:

\[
c_\nu(\eta)
=1-\int_{(50/29,2)}1_{\eta>a-1}\,d\nu(a),
\tag{4.4}
\]

provided `int K(a)dnu(a)` is finite.  This shows that the blind-core conclusion below is not an artifact of using finitely many thresholds.

---

## 5. Exact blind-core theorem

### Theorem G902-A — repaired-source blind core

Let `c(eta)` be any coefficient function obtainable from a finite nonnegative combination of the Runbo total-count lower row and repaired bad-semiprime upper rows (1.1), normalized so that the prime coefficient is `1`.  Then

\[
\boxed{
c(\eta)=1\quad\text{for every }\eta\le\frac{21}{29}.}
\tag{5.1}
\]

Equivalently, every semiprime with

\[
r\le q^{21/29}
\tag{5.2}
\]

has exactly the same coefficient as a prime complement.

### Proof

Every legal repaired row has `a>50/29`, hence

\[
a-1>\frac{21}{29}.
\]

If `eta<=21/29`, then `eta<=a-1` for every legal row, so each bad indicator in (4.2) is zero.  Therefore `c(eta)=1`.  This proves (5.1).

No distribution theorem, asymptotic, or numerical computation is used.

### Exact exponent form

For a semiprime `m=rq` set

\[
\rho=\frac{\log r}{\log m}.
\]

Then

\[
r\le q^{21/29}
\Longleftrightarrow
29\log r\le21\log q
\Longleftrightarrow
50\log r\le21\log(rq),
\]

hence exactly

\[
\boxed{\rho\le21/50.}
\tag{5.3}
\]

On macroscopic complements `rq=N^{1+o(1)}`, this is the familiar smaller-prime power range

\[
r\le N^{21/50+o(1)}.
\]

So the surviving blind core occupies a fixed positive-width exponent band; it is not an endpoint artifact.

---

## 6. Farkas/source-cone obstruction to a full parity perturbation

Suppose one seeks a lower detector `T` with

- prime coefficient `1`;
- coefficient at most `1-epsilon` on every genuine semiprime, for some fixed `epsilon>0`.

Consider one nonnegative state variable corresponding to any core cell (5.2).  A normalized nonnegative combination of the current repaired source rows has coefficient exactly `1` on that variable by Theorem G902-A.

To deduce `T>=RHS` coefficientwise from such lower rows and nonnegativity, the target coefficient must dominate the combined source coefficient on every free nonnegative state.  On the core this would require

\[
1-\varepsilon\ge1,
\]

which is impossible.

Therefore:

\[
\boxed{
\text{No lower-bound LP generated only by the current repaired rows can reduce every semiprime coefficient below the prime coefficient.}
}
\tag{6.1}
\]

This is a **source-cone obstruction**, not a universal impossibility theorem.  It is removed immediately if one supplies a new row that actually sees the core, for example a signed parity correlation or a source-legal upper bound for a core subcount.

The obstruction is stronger than numerical failure at the optimized root `a_*`.  The coefficient crossing `a_*≈1.7510558` concerns whether the *outer bad shell* can be fully subtracted with positive remaining main term.  Even if its constant were improved arbitrarily, the repaired transfer support itself stops at `rho>21/50`, leaving (5.3) untouched.

---

## 7. Exact all-semiprime parity perturbation and why it is new input

The algebraic prime/semiprime selector still exists.  On the canonical residual variable put

\[
\lambda_r=
\begin{cases}
+1,&r=1\quad(\text{prime complement}),\\
-1,&r\text{ prime}\quad(\text{semiprime complement}).
\end{cases}
\tag{7.1}
\]

Then

\[
J(N):=\sum_{D^*_{1,2}\text{ states}}\lambda_r=P-S.
\tag{7.2}
\]

For `0<=theta<=1`, the exact global branch-sensitive weight

\[
D_\theta:=P+\theta S
\]

satisfies

\[
\boxed{
D_\theta
=\frac{1+\theta}{2}D^*_{1,2}
+\frac{1-\theta}{2}J.
}
\tag{7.3}
\]

At `theta=0`, this is exactly the prime branch.

Equivalently, using the physical complement Möbius sign `mu(N-p)=-1` on primes and `+1` on squarefree semiprimes,

\[
M:=-P+S=-J,
\]

and

\[
D_\theta
=\frac{1+\theta}{2}D^*_{1,2}
-\frac{1-\theta}{2}M.
\tag{7.4}
\]

These identities distinguish **every** semiprime, including the blind core.  But a useful fixed-target lower bound for any `theta<1` requires a genuinely signed estimate for `J` (equivalently an upper bound for `M`).  The repaired positive bad-count rows do not supply such an estimate: on the core their coefficient vector is identical to the prime vector.

Thus the exact selector is not missing; the missing object is a theorem that estimates it before positivity.

---

## 8. Quantitative direct-selector wall on the repaired core

Frozen G767 proves a support theorem for the most literal attempt to realize an exact residual divisor selector through a well-factorable modulus coefficient.

Any divisor sum

\[
K(r)=\sum_{d\mid r}a(d)
\]

satisfying

\[
K(1)=1,
\qquad
K(p)=0
\]

for every residual prime in the target range must have

\[
a(1)=1,
\qquad
a(p)=-1.
\tag{8.1}
\]

If such a coefficient is well-factorable of level `Q`, its balanced factorization forces it to vanish on primes `p>=sqrt Q`.  Therefore a direct selector reaching residual primes up to `R` requires

\[
Q\ge R^2.
\tag{8.2}
\]

The repaired blind core reaches the normalized smaller-factor endpoint `rho=21/50`.  On a macroscopic complement this means

\[
R=N^{21/50-o(1)}.
\]

Hence the direct exact-selector level requirement becomes

\[
\boxed{
Q\ge N^{21/25-o(1)}=N^{0.84-o(1)}.
}
\tag{8.3}
\]

For comparison, the Li--Liu branch architecture audited in G767 has a displayed well-factorable ceiling at exponent `3/5`.  The direct selector therefore misses by the exact exponent gap

\[
\boxed{
\frac{21}{25}-\frac35=\frac6{25}=0.24.
}
\tag{8.4}
\]

Using Runbo's `19101/32000` displayed maximum instead gives the still larger gap

\[
\frac{21}{25}-\frac{19101}{32000}
=\frac{7779}{32000}
=0.24309375.
\tag{8.5}
\]

This is deliberately scoped.  It blocks a **direct well-factorable divisor-selector insertion**.  It does not prove that no future dispersion, spectral, switching, or relative-trace theorem can estimate `J` by a different organization.

---

## 9. Relation to the optimized threshold `a_*`

Frozen G856 certifies

\[
1.7510558011<a_*<1.7510558012.
\]

The corresponding good/bad boundary inside a semiprime is

\[
\tau(a)=\frac{a-1}{a}.
\]

A diagnostic decimal evaluation gives

\[
0.42891597208278
<\tau(a_*)<
0.42891597211540.
\tag{9.1}
\]

Thus the standalone optimized repaired theorem fully subtracts semiprimes above roughly the `rho=0.428916` boundary.  But the analytic transfer is actually available down to `rho>21/50=0.42`; rows below `a_*` merely cost more than the full Runbo lower constant if used with coefficient `1`.

G902's cone allows those subcritical rows with **fractional multipliers**.  They can therefore push a rigorous negative correction all the way down toward `rho=21/50` while preserving a positive lower main by choosing sufficiently small coefficients.

What they cannot do, regardless of coefficient optimization, is cross `rho=21/50`.  This distinguishes two different barriers:

1. **coefficient crossing `a_*`** — quantitative and already improved by G856;
2. **blind-core wall `rho=21/50`** — structural for the current repaired theorem family.

The second is the true G902 parity obstruction.

---

## 10. Sign chronology audit

G902 uses only the following signs.

1. `-t_j B_{a_j}` is legal because `B_{a_j}` is a physical nonnegative count with a proved **upper** bound.  Multiplying an upper bound by a negative scalar reverses it exactly once, yielding the lower row (4.1).
2. The internal Heath--Brown/Möbius signs used to prove the repaired distribution theorem are already behind the frozen G856/G851 theorem boundary.  G902 never reuses them.
3. The residual parity sign `lambda_r` / `mu(N-p)` in Section 7 is introduced only as an exact pre-positive algebraic selector.  No existing positive norm is claimed to estimate it.
4. No root-number or `kappa` sign is imported from a theorem after positivity.
5. All counts use one canonical semiprime orientation `r<=q`.
6. No target average is used.

So the negative correction proved in Section 4 is source-legal, while the stronger all-semiprime parity perturbation is correctly left as an open signed theorem target.

---

## 11. Successor theorem target

The sharp successor is now local and explicit.

A future theorem must put new information on some positive-width part of

\[
\boxed{
r\le q^{21/29}}
\tag{11.1}
\]

before positivity.  Equivalent useful shapes include:

1. a fixed-target signed residual-parity estimate
   \[
   J_{\rm core}(N)
   :=P_{\rm coupled}(N)-S_{\rm core}(N)
   \]
   with a main-scale lower bound;
2. a source-legal upper bound for a nontrivial core shell which can be inserted with a negative coefficient exactly as in (4.1);
3. an extension of the repaired switching/distribution theorem to smaller `rho<21/50`, with constants strong enough that fractional or full shell subtraction remains useful;
4. a nonlocal cross-shell identity whose analytic estimate is obtained while the residual Möbius/Liouville sign is still live.

What will **not** help is another optimization of `K(a)` on the existing `rho>21/50` support: such an optimization changes the cost of outer-shell subtraction but leaves every core coefficient exactly equal to the prime coefficient.

The separate Wave36 hybrid task G903 is the natural place to test whether classical-BV rows can penetrate below this repaired wall.  G902 does not pre-empt that comparison.

---

## 12. Claim-status ledger

| Statement | Status |
|---|---|
| exact coefficient formula (1.5)/(4.2) for repaired signed perturbations | **proved_lemma** |
| lower bound (1.4) from frozen repaired bad-count rows | **proved from frozen project inputs** |
| explicit `a=1.752,t=1/2` negative correction and coefficient (1.6) | **proved from frozen G856 interval input** |
| every repaired row is blind on `r<=q^(21/29)` | **proved_lemma** |
| exact equivalence of the blind core with `rho<=21/50` | **proved_lemma** |
| arbitrary finite/measure-valued iteration leaves core coefficient equal to prime coefficient | **proved_lemma** |
| current repaired source cone cannot produce a target with all semiprime coefficients `<` prime coefficient | **proved source-cone/Farkas obstruction** |
| exact global residual parity selector `J=P-S` | **proved_lemma** |
| useful fixed-target bound for `J` | **OPEN** |
| direct well-factorable exact-selector wall `Q>=N^(21/25-o(1))` | **proved by adapting frozen G767 support theorem** |
| impossibility of every future parity-sensitive method | **NOT CLAIMED** |
| binary Goldbach conjecture | **OPEN** |

---

## 13. Parent-facing conclusion

The repaired restricted-Goldbach sieve does admit a real signed perturbation, not just a formal Möbius decoration.  Any positive combination of its bad-semiprime upper rows may be subtracted from the Runbo total count, producing explicit branch-sensitive step weights and a rigorous fixed-target lower bound.  In particular, `a=1.752,t=1/2` already halves the weight of every `1.752`-bad semiprime while retaining a lower main coefficient greater than `0.9907075679`.

But the exact geometry of the repaired transfer reveals the parity wall:

\[
\boxed{r\le q^{21/29}\quad\Longleftrightarrow\quad \rho\le21/50.}
\]

Every current repaired correction is zero there.  Hence every source-legal iterated perturbation leaves those semiprimes with coefficient exactly `1`, the same coefficient as a prime complement.  No further optimization of the same repaired coefficient functional can change this.

To move materially toward binary Goldbach, the next theorem must penetrate that core **before positivity**.  A literal residual divisor selector would require level `N^(21/25-o(1))`, already `6/25` beyond the Li--Liu `3/5` well-factorable ceiling, so the likely escape is a genuinely signed/nonlocal dispersion or switching theorem rather than a free extra sieve weight.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
