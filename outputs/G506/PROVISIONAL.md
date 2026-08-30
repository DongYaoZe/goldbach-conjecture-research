# G506 PROVISIONAL — blind end-to-end reconstruction of full Vaughan-B U1 integration

Date: 2026-08-31
Blind fence: **frozen before reading `outputs/G484/*` or `synthesis/PARENT_ROUTE_216*`.**
Inputs used: hostile-certified Routes135,188,200,205; Irving primary source only.

## Provisional classification

**PROVISIONAL PASS / whole-factorable-U1 upgrade.**

Assuming exactly the hostile-certified Route205 factorable-modulus theorem, the post-`9/16` residual-free U1 prime packet can be integrated through the **entire** asymmetric Vaughan decomposition with
\[
U=P^{2/5},\qquad V=P^{5/8},
\qquad Q=N^{1/2},\qquad P=N^\beta,
\qquad 9/16<\beta<7/12.
\]
The four algebraic Vaughan pieces may be labeled
\[
\Lambda=A+B+C+D
\]
with
\[
A=\mu_{\le U}*\log,
\qquad
B=-\mu_{\le U}*\Lambda_{\le V}*1,
\qquad
C=\Lambda_{\le V},
\qquad
D=\mu_{>U}*\Lambda_{>V}*1.
\tag{P.1}
\]
On the physical dyadic support `n\asymp P`:

- `A` is globally power-safe by Irving Type I, with worst restored exponent
  \[
  3/4+2\beta/5<1,
  \]
  tending only to `59/60` at `beta->7/12`;
- `C` is identically empty because `V=P^{5/8}=o(P)`;
- `D` is identically empty for large `P` because
  \[
  UV=P^{41/40}\gg P;
  \]
- the **whole B packet**, without any internal Type-II/III subdivision, can be regrouped at the original product variable `n`:
  \[
  b_{U,V}(n)
  =-\sum_{dmk=n\atop d\le U,\,m\le V}\mu(d)\Lambda(m),
  \]
  and exactly
  \[
  |b_{U,V}(n)|
  \le \sum_{m|n}\Lambda(m)\tau(n/m)
  \le \tau(n)\log n
  =N^{o(1)}.
  \tag{P.2}
  \]
  Since the reciprocal phase depends only on `n`, Route205 applies to this exact grouped coefficient on every selected-divisor modulus cell.

Consequently the Route205 theorem is not merely a balanced-Type-III component theorem after this Vaughan integration: on every fixed-margin factorable modulus cell it deletes the **whole residual-free U1 prime packet**. The only post-`9/16` modulus survivors are the structural no-interior-divisor family
\[
q=\varpi r,
\qquad
\varpi\ge N^{\nu-o(1)}\text{ prime},
\qquad
r\le N^{\lambda+o(1)},
\tag{P.3}
\]
where
\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta=\frac12-\lambda,
\qquad
2\lambda<\nu,
\tag{P.4}
\]
plus the factorization transition/equality collars that Route205's strict theorem does not cover.

This is a component/whole-U1 statement only on the residual-free primitive-squarefree H5/U1 root already certified by the input routes. It does not delete the giant-prime/tiny-core survivor, the transition collars, other H5 shapes, or Goldbach.

---

## 1. Exact asymmetric Vaughan identity

Let `*` denote Dirichlet convolution and write
\[
\mu=\mu_{\le U}+\mu_{>U},
\qquad
\Lambda=\Lambda_{\le V}+\Lambda_{>V}.
\]
Use
\[
\log=\Lambda*1,
\qquad
\mu*1=\varepsilon.
\]
Then
\[
\begin{aligned}
A+B+D
&=\mu_{\le U}*\Lambda*1
 -\mu_{\le U}*\Lambda_{\le V}*1
 +\mu_{>U}*\Lambda_{>V}*1\\
&=\mu_{\le U}*\Lambda_{>V}*1
 +\mu_{>U}*\Lambda_{>V}*1\\
&=\mu*\Lambda_{>V}*1\\
&=\Lambda_{>V}*(\mu*1)\\
&=\Lambda_{>V}.
\end{aligned}
\]
Adding `C=Lambda_{<=V}` proves (P.1) exactly for **arbitrary positive cutoffs U,V**. No condition `U=V` or `U,V<=P^{1/3}` belongs to this algebraic identity.

A finite checker over several unrelated integer `(U,V)` pairs verified (P.1) for all `2<=n<300` to floating log precision (`<4e-15` error); this is only a sanity check, not the proof.

This distinction is source-critical. Irving's own proof of his prime theorem chooses symmetric `U=V<=x^{1/3}` in order to organize all pieces into his particular Type-I/II architecture. G506 does **not** assert that his published prime theorem remains unchanged under `V=P^{5/8}`. Instead it uses (P.1) algebraically and attaches separate certified estimates to the surviving pieces.

---

## 2. Why C and D vanish completely

The separated Route125/U1 localizer restricts the original prime/product variable to a compact dyadic interval
\[
cP\le n\le CP
\]
with fixed `0<c<C`.

For `C`, `Lambda_{<=V}(n)` vanishes once
\[
V=P^{5/8}<cP.
\]
Thus `C=0` identically for sufficiently large `P`.

For `D`, any nonzero convolution term has
\[
n=dmk,
\qquad d>U=P^{2/5},
\qquad m>V=P^{5/8},
\qquad k\ge1.
\]
Hence
\[
n>UV=P^{41/40}.
\]
Since `P^{1/40}>C` eventually, this contradicts `n<=CP`. Therefore
\[
\boxed{C=D=0}
\]
on the full asymptotic dyadic packet, not merely after an upper bound.

---

## 3. A is globally safe

Expanding
\[
A(n)=\sum_{dk=n\atop d\le U}\mu(d)\log k,
\]
dyadically localize `d\asymp L`, `k\asymp M`, so `LM\asymp P` and `L\le U`. The `log k` weight and the original smooth `n/P` localizer are removed/introduced by partial summation with polylogarithmic cost. Irving's Type-I lemma then gives, uniformly in the primitive numerator,
\[
\sum_{q\sim Q}\max_{(a,q)=1}|A_q(a)|
\ll N^{o(1)}\left(P+Q^{3/2}U\right).
\tag{P.5}
\]
With `Q=N^{1/2}`, `P=N^beta`, `U=P^{2/5}` this is
\[
N^{\beta+o(1)}
+N^{3/4+2\beta/5+o(1)}.
\]
Throughout the strict post-`9/16` strip the second exponent is binding and
\[
\delta_A(\beta)
=1-\left(\frac34+\frac{2\beta}{5}\right)
=\frac{5-8\beta}{20}>0.
\tag{P.6}
\]
At the hostile top `beta->7/12`,
\[
3/4+2\beta/5\to59/60,
\qquad
\delta_A\to1/60.
\]
Thus A is power-negligible **for all q**, including the eventual structural modulus survivor; no factorability assumption is needed for A.

The material-frequency family does not alter (P.5): the Type-I estimate is uniform via `max_a`; summing `h\asymp H` is canceled by the inherited Route125 `H^{-1}` normalization exactly as in Route188.

---

## 4. Entire B packet groups at fixed n

The exact B coefficient is
\[
b_{U,V}(n)
=-\sum_{dmk=n\atop d\le U,\,m\le V}\mu(d)\Lambda(m).
\tag{P.7}
\]
Taking absolute values **after** grouping,
\[
\begin{aligned}
|b_{U,V}(n)|
&\le \sum_{m|n}\Lambda(m)
       \#\{d:d|n/m\}\\
&\le \tau(n)\sum_{m|n}\Lambda(m)\\
&=\tau(n)\log n.
\end{aligned}
\tag{P.8}
\]
Therefore `b_{U,V}(n)=N^{o(1)}` uniformly on `n\asymp P`.

This exact regrouping eliminates the apparent need to treat separate Type-II/Type-III ranges. In the reciprocal packet the arithmetic phase is
\[
e_q(K\overline n),
\]
which depends only on the product `n=dmk`. There is no residual dependence on `d,m,k` once (P.7) has been formed. The sharp cutoff indicators `d<=U`, `m<=V` are internal to `b(n)` and cost no external family count.

On a Route205 one-count factorization `q=ab`, additive reciprocity gives
\[
e_{ab}(K\bar n)
=e_n(-K\overline{ab})e(K/(abn)).
\]
Now `n\asymp P` is precisely the averaged modulus in the Route205/Irving-Lemma-3.2 orientation. Multiplying the modulus-`n` summand by an arbitrary coefficient of size `N^{o(1)}` is legal because the certified theorem bounds the absolute modulus sum; (P.8) is absorbed in the existing `N^{o(1)}` budget.

No tensor decomposition of `b(n)` is required.

---

## 5. Route205 window now deletes whole B

Let the deterministic selected divisor be
\[
a\asymp N^\theta,
\qquad
b\asymp N^{1/2-\theta}.
\]
Route205's hostile-certified restored exponents are
\[
E_1=\beta+\frac14+\frac\theta2,
\qquad
E_2=\frac\beta2+\frac34-\frac\theta4.
\tag{P.9}
\]
Thus B is fixed-power negligible whenever
\[
\boxed{
\lambda<\theta<\nu,
\qquad
\lambda=2\beta-1,
\quad
\nu=\frac32-2\beta.
}
\tag{P.10}
\]
Indeed
\[
1-E_1=\frac34-\beta-\frac\theta2>0
\iff \theta<\nu,
\]
\[
1-E_2=\frac14-\frac\beta2+\frac\theta4>0
\iff \theta>\lambda.
\]
Every fixed positive distance from both endpoints supplies a fixed `N^{-eta}` margin. The `N^{o(1)}` factor (P.8), divisor functions, dyadic selected-divisor scales, and smooth separations are absorbed by this margin.

Because A is already safe and C/D vanish, this proves a **whole-U1 theorem on every fixed-margin Route205 factorable modulus family**, not merely a theorem for the balanced `P^{1/3}` three-factor subcell that motivated Route200.

---

## 6. Exact nonfactorable anatomy

Assume first an ideal sharp complement: squarefree
\[
q\asymp N^{1/2}
\]
has **no divisor** with exponent in `(lambda,nu)`. In our strip
\[
2\lambda<\nu,
\qquad
2\nu>1/2.
\tag{P.11}
\]

If every prime factor of q were `<=N^lambda`, multiply prime factors until the running product first exceeds `N^lambda`. The previous product is `<=N^lambda`, and the newly adjoined prime is also `<=N^lambda`, so the new divisor is
\[
N^\lambda<d\le N^{2\lambda}<N^\nu,
\]
contradiction. Hence q contains a prime factor `varpi>N^lambda`; by the no-divisor hypothesis it must satisfy
\[
\varpi\ge N^{\nu-o(1)}.
\]
Two such primes cannot occur since `2nu>1/2`. Write `q=varpi r`. If `r>N^lambda`, then again the no-divisor hypothesis forces `r>=N^nu`, which together with `varpi>=N^nu` contradicts `q\asymp N^{1/2}`. Thus
\[
r\le N^{\lambda+o(1)}.
\]
Conversely, every `q=varpi r` with `r<=N^{lambda-o(1)}` and `varpi>=N^{nu+o(1)}` has no divisor in the open middle window: divisors not containing `varpi` lie inside the tiny core, while those containing it are already giant.

Therefore the sharp structural complement is exactly the giant-prime/tiny-core anatomy (P.3), up to the unavoidable dyadic/subpower endpoint notation.

### Transition collars

Route205 is only a strict fixed-margin theorem. For a fixed `eta>0` it deletes moduli possessing a selected divisor with
\[
\lambda+\eta\le\theta\le\nu-\eta.
\]
The remainder is **larger** than the sharp no-divisor family: a modulus may possess middle divisors only within the endpoint collars
\[
\lambda<\theta<\lambda+\eta
\qquad\text{or}\qquad
\nu-\eta<\theta<\nu,
\]
as well as equality/subpower variants. These transition collars must remain explicit. One may not send `eta=eta(N)->0` through the theorem without new uniform estimates.

Thus the honest post-G506 survivor is
\[
\boxed{
\text{giant-prime}\times\text{tiny core}
\quad+\quad
\text{factorization transition/equality collars}.
}
\tag{P.12}
\]
The beta equality lines `beta=9/16` and `beta=7/12` are also not promoted by this strict argument.

---

## 7. Restoration audit

### 7.1 Zero frequency

Route135 hostile-certifies the Route125 zero mode at
\[
Z^{(0)}\ll_J N(\log N)^{-J}
\]
with the zero-mode proof logically separate from the BC off-zero inequalities. The post-`9/16` Vaughan discussion concerns only nonzero material frequencies; no zero mode is recreated by (P.1).

### 7.2 Numerator gcd / nonprimitive layers

The input Routes188/205 already certify exact numerator descent/coprimality bookkeeping. The Vaughan identity is applied to the coefficient in the original `n` variable before any such descent. Regrouping B at fixed n commutes with the descent because both the phase and the gcd condition see only `(n,q)` and the descended numerator, not the internal factorization `n=dmk`. Hence no new d/m/k family appears on nonprimitive layers. The primitive layer remains the fixed-power worst case under the certified ledger.

### 7.3 Material frequencies

For A, Irving Type I is uniform in the numerator, so the number of physical h's cancels the Route125 `H^{-1}` factor. For B, Route205's exponents (P.9) are already the **restored** full-frequency exponents, including the Archimedean factor
\[
(1+|K|/(ABP))^{1/2}=O(1)
\]
for `|K|<=QP=ABP`. Grouping B does not add another frequency family.

### 7.4 Prime powers

As in Irving's primary proof, replacing the prime indicator by Lambda introduces only prime powers `p^j`, `j>=2`, in the original n-variable. Absolute counting over `q\sim Q` gives, before harmless logs,
\[
Q P^{1/2}=N^{1/2+\beta/2},
\]
which is at most `N^{19/24+o(1)}` at the hostile top. Full h restoration again cancels `H^{-1}`. Internal Lambda(m) prime powers inside B are **not errors**; they are part of the exact Vaughan identity and are already covered by (P.8).

### 7.5 Signed Mobius / kappa structure

The outer squarefree modulus coefficient `mu(q)` is retained in the Route205 one-count pair mask `Gamma(a,b)`; no cancellation beyond the hostile-certified pair-mask theorem is assumed. The inherited signed U1/kappa multiplier is carried unchanged through the Lambda replacement/Vaughan identity and is only an O(1)/polylog coefficient at this stage; no favorable sign cancellation is used in the proof.

### 7.6 Family counts and smooth weights

- A uses only `O(log P)` dyadic d-ranges.
- B is grouped **before** any d/m/k dyadic subdivision, so there is no polynomial decomposition-family restoration at all; (P.8) is a single coefficient sequence.
- The modulus factorization is deterministic one-count as in Route205; dyadic divisor scales contribute only `N^{o(1)}`.
- Smooth Route125 localizers, Abel/partial summation, and reciprocity weights are precisely within the certified Route188/205 classes and cost polylogarithms only.
- Endpoint/factorization collars are retained rather than hidden inside an `N^{o(1)}` statement.

---

## 8. Relation to Route188 and final blind map

Route188 already deletes the entire residual-free U1 atom in
\[
11/20<\beta<9/16.
\]
The blind G506 derivation gives, for
\[
9/16<\beta<7/12,
\]
a whole-U1 deletion on the Route205 **factorable modulus subfamily**. Thus the only fixed-power post-`9/16` residual-free U1 survivor left by these inputs is (P.12).

Nothing here proves the giant-prime/tiny-core family negligible. It also does not address other H5 anatomy, squarepart variants, the transition collars, or the Goldbach conjecture.

## Provisional verdict before unblinding

\[
\boxed{\textbf{PASS, subject to late comparison only.}}
\]

The key reason is not a stronger trilinear theorem. It is the exact coefficient-level observation that the asymmetric Vaughan identity has only A+B on `n\asymp P`, A is uniformly Type-I safe, and **all of B can be compressed to one divisor-bounded coefficient in the original product variable n before Route205 is applied**.

Goldbach remains open.
