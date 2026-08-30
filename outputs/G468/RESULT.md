# G468 RESULT — signed q-average of the balanced Type-III diagonal before Holder

Date: 2026-08-30
Durable child: `goldbach-g468-260830`

## Verdict

**PARTIAL POSITIVE ALGEBRA + NO FIXED-POWER GAIN CERTIFICATE. Goldbach remains OPEN.**

Preserving the physical squarefree-modulus sign `mu(q)` does change Irving's exact reciprocal diagonal in a real way **if one forms the formal signed single-modulus Cayley average before taking absolute values**:

- the exact rational diagonal becomes a dyadic coprime Mertens sum in `q`;
- the nonzero rational difference becomes a signed divisor/Mobius sum over `q|F`;
- on the balanced fourth moment, the permutation diagonal therefore no longer contributes a positive `Q T^2` to that formal signed object.

However this does **not** produce a legal improvement to the original Type-III packet. Irving's Holder step is a positive pointwise inequality. One cannot multiply

\[
|W_q|^4\le L^3 q J_T^{(2)}(q)
\]

by `mu(q)` and retain the inequality. If the physical q-average is kept linear and one then uses any ordinary Cauchy/Holder/even moment, a new positive **q-pairing diagonal** appears with `mu(q)^2=1`. Thus the formal signed Cayley energy is not a norm and is not a majorant for the signed Type-III sum.

There is also a quantitative barrier even under the optimistic fiction that the formal signed diagonal could replace Irving's positive one. At the hostile top

\[
\beta=7/12,\qquad Q=N^{1/2},\qquad P=N^{7/12},\qquad T=P^{1/3},
\]

the missing gain is

\[
P^{-1/42-\varepsilon}.
\]

A signed diagonal estimate of relative strength `Q^{-delta_q}` would enter Irving's fourth moment only through a fourth root, giving

\[
Q^{-\delta_q/4}=P^{-\delta_q/(8\beta)}.
\]

Hence at `beta=7/12` one would need

\[
\boxed{\delta_q>1/9}
\]

before the fourth root in order to recover `P^{-1/42}`. Classical zero-free-region cancellation for Mobius gives only

\[
Q\exp(-c\sqrt{\log Q})=Q^{1-o(1)},
\]

i.e. **no fixed positive `delta_q`**. Therefore the fixed-power gain delivered by the currently legal signed-diagonal mechanism is exactly

\[
\boxed{0}.
\]

The q-sign nevertheless identifies a cleaner missing theorem: a direct fixed-target Mobius reciprocal theorem for the linear q-sum before any positive q-moment, with varying composite trace modulus supplied by the balanced Type-III product.

---

## 1. Certified starting geometry

Route200 certifies the residual-free U1 cell

\[
Q=N^{1/2},\qquad P=N^\beta,\qquad 9/16<\beta<7/12,
\]

and the unavoidable weighted reciprocal Type III block

\[
d\asymp \ell\asymp k\asymp T:=P^{1/3},
\]

with phase

\[
e_q\!\left(K\overline{d\ell k}\right).
\]

All statements here are on one fixed adversarial even target `N`; no target average is introduced.

Group two balanced variables into

\[
L\asymp T^2=P^{2/3}
\]

and retain the third as

\[
M\asymp T=P^{1/3}.
\]

Up to the already-certified smooth/gcd/material-frequency localizers, the theorem-facing local form is

\[
W_q=
\sum_{l\asymp L}\alpha_l
\sum_{m\asymp M}\beta_m
 e_q\!\left(K\overline{lm}\right),
\tag{1.1}
\]

where the grouped coefficients are divisor-bounded. Which of the three physical Type-III factors is called `m` does not matter for the diagonal argument.

Irving Lemma 3.1 with `k=2` starts from the fixed-q Holder inequality and produces

\[
|W_q|^4\ll L^3 q\,J_M^{(2)}(q),
\tag{1.2}
\]

where `J_M^(2)(q)` counts

\[
\bar m_1+\bar m_2\equiv\bar m_3+\bar m_4\pmod q,
\qquad (m_1m_2m_3m_4,q)=1.
\tag{1.3}
\]

Primary Irving Lemmas 2.2 and 2.3 give

\[
\sum_{q\sim Q}J_M^{(2)}(q)
\ll (QM^2+M^4)M^{o(1)}.
\tag{1.4}
\]

The `QM^2` term is the exact-rational diagonal and produces Route200's binding bilinear shadow

\[
Q^{5/4}P^{2/3}.
\tag{1.5}
\]

At `beta=7/12`, (1.5) is `N^(73/72)`, hence the known `P^(-1/42)` deficit.

---

## 2. Exact signed single-modulus Cayley reassembly

Define the formal signed Cayley average

\[
\mathfrak J_\mu(M,Q)
:=\sum_{q\sim Q}\mu(q)J_M^{(2)}(q).
\tag{2.1}
\]

For one ordered quadruple put

\[
A=m_1m_2m_3m_4
\]

and

\[
\boxed{
F=
 m_2m_3m_4+m_1m_3m_4
-m_1m_2m_4-m_1m_2m_3.
}
\tag{2.2}
\]

If `(q,A)=1`, then (1.3) is exactly equivalent to

\[
q\mid F.
\tag{2.3}
\]

Therefore

\[
\boxed{
\mathfrak J_\mu
=
\sum_{m_1,\ldots,m_4\asymp M}
\sum_{\substack{q\sim Q\\(q,A)=1\\F=0\ \text{or}\ q\mid F}}
\mu(q).
}
\tag{2.4}
\]

This gives a literal disjoint split.

### 2.1 Exact rational diagonal `F=0`

Here the congruence holds for every admissible q, so the q-factor is

\[
\boxed{
\mathcal M_Q(A)
:=\sum_{\substack{q\sim Q\\(q,A)=1}}\mu(q).
}
\tag{2.5}
\]

Thus the `Q` factor in Irving's positive diagonal has become a coprime dyadic Mertens sum.

The permutation diagonal is already enough to see this exactly. If

\[
r_q=\#\{m\asymp M:(m,q)=1\},
\]

then the unweighted ordered permutation contribution to `J_M^(2)(q)` is

\[
2r_q^2-r_q.
\tag{2.6}
\]

Hence its signed q-average is

\[
\sum_{q\sim Q}\mu(q)(2r_q^2-r_q),
\tag{2.7}
\]

or, after interchanging `q` with the one/two m variables, a finite linear combination of sums of the exact form (2.5).

For general Type-III weights the permutation contribution is similarly

\[
2A_q^2-B_q,
\qquad
A_q=\sum_{m\asymp M\atop(m,q)=1}|\beta_m|^2,
\quad
B_q=\sum_{m\asymp M\atop(m,q)=1}|\beta_m|^4,
\tag{2.8}
\]

which is nonnegative for fixed q but becomes a signed combination of coprime Mertens sums after multiplication by `mu(q)` and interchange of summation.

There are also genuine non-permutation rational solutions to `F=0` in dyadic intervals. For example

\[
\frac1{10}+\frac1{15}
=
\frac1{12}+\frac1{12}.
\]

So one must keep Irving's full rational diagonal, not silently identify it with permutations. The same q-factor (2.5) occurs for every exact rational solution.

### 2.2 Off-diagonal `F!=0`

Now the exact q-factor is

\[
\boxed{
\mathcal D_Q(F;A)
:=
\sum_{\substack{q\sim Q\\q\mid F\\(q,A)=1}}\mu(q).
}
\tag{2.9}
\]

This is a genuine signed divisor/Mobius correlation.

Moreover the balanced fourth-moment polynomial has the sharper size

\[
|F|\ll M^3\asymp P.
\tag{2.10}
\]

Thus any divisor `q\asymp Q` is accompanied by a complementary cofactor

\[
|r|=|F|/q\ll P/Q=:H.
\tag{2.11}
\]

Equivalently (2.9) is a divisor sum over a cofactor of length at most the physical material-frequency scale `H`.

Without additional arithmetic cancellation,

\[
|\mathcal D_Q(F;A)|\le\tau(|F|)=P^{o(1)},
\tag{2.12}
\]

which reproduces Irving's `M^4` off-diagonal scale. At the hostile top that off-diagonal term is already below the target; it is not the binding obstruction.

---

## 3. Uniform coprime Mertens bound for the formal diagonal

The following is enough for the permutation diagonal and, termwise, for every exact rational solution.

### Lemma G468.A

Fix `C>0`. Uniformly for integers

\[
1\le A\le X^C,
\]

one has, for dyadic intervals and for fixed-complexity smooth dyadic weights,

\[
\boxed{
\sum_{n\sim X\atop(n,A)=1}\mu(n)
\ll_C
X\exp(-c_C\sqrt{\log X})(\log X)^{O_C(1)}.
}
\tag{3.1}
\]

#### Proof

Primary Murty--Vatwani p.114 records the classical zero-free-region estimate

\[
M(Y):=\sum_{n\le Y}\mu(n)
\ll Y\exp(-c\sqrt{\log Y}),
\tag{3.2}
\]

as the `q=1` case of its stated small-modulus Mobius progression estimate.

Let `rho_A(t)` be the indicator that every prime divisor of `t` divides `A`. Coefficientwise,

\[
\boxed{
\mu(n)1_{(n,A)=1}=(\mu*\rho_A)(n).
}
\tag{3.3}
\]

Hence

\[
\sum_{n\le X\atop(n,A)=1}\mu(n)
=
\sum_{t\le X\atop P^+(t)\mid\operatorname{rad}(A)}
M(X/t).
\tag{3.4}
\]

Split at `t=sqrt(X)`.

For `t<=sqrt(X)`, (3.2) gives

\[
\ll X e^{-c'\sqrt{\log X}}
\sum_{P^+(t)\mid\operatorname{rad}(A)}\frac1t.
\]

The reciprocal semigroup mass is

\[
\prod_{p\mid A}(1-1/p)^{-1}
\ll_C (\log X)^{O(1)}.
\tag{3.5}
\]

For `t>sqrt(X)`, Rankin with `eta=1/sqrt(log X)` gives

\[
\sum_{t>\sqrt X\atop P^+(t)\mid\operatorname{rad}(A)}\frac1t
\le
X^{-\eta/2}
\prod_{p\mid A}(1-p^{-1+\eta})^{-1}.
\tag{3.6}
\]

Because `A<=X^C`, the Euler product in (3.6) is `exp(O_C(log log X))`; split the prime factors at `exp(sqrt(log X)/2)` and use the logarithmic budget `sum_{p|A} log p<=C log X` on the large factors. Thus (3.6) is

\[
\ll_C e^{-c''\sqrt{\log X}}.
\]

This proves the sharp-prefix estimate; a dyadic interval is a difference of two prefixes and smooth weights follow by Abel summation. QED.

In G468, on the rational fourth-moment diagonal

\[
A=m_1m_2m_3m_4\ll M^4=P^{4/3},
\]

while `Q=N^(1/2)`. Throughout `beta<7/12`, `A<=Q^C` for an absolute fixed `C`, so the lemma is uniform on every diagonal tuple.

Consequently the **permutation** part of the formal signed diagonal satisfies cleanly

\[
\boxed{
\mathfrak J_{\mu,\rm perm}
\ll Q M^2
\exp(-c\sqrt{\log Q})(\log N)^{O(1)}.
}
\tag{3.7}
\]

The full exact-rational diagonal has the same q-cancellation termwise, with Irving Lemma 2.2 supplying only the usual `M^{2+o(1)}` count.

This is a genuine arithmetic improvement over a positive `QM^2` **inside the formal signed object (2.1)**.

---

## 4. Why the formal signed energy is not a legal Irving majorant

This is the decisive stopping point.

Irving does not have an identity

\[
W_q^4=L^3qJ_M^{(2)}(q).
\]

He has the positive inequality (1.2). Multiplying that inequality by `mu(q)` is invalid whenever `mu(q)=-1`. Therefore

\[
\sum_q\mu(q)J_M^{(2)}(q)
\]

cannot simply replace

\[
\sum_qJ_M^{(2)}(q)
\]

in Lemma 3.1.

The finite checker makes this visible: the signed Cayley count is often negative. It is an arithmetic correlation, not an energy norm.

### 4.1 If q is averaged first, the positive q-diagonal returns

Let the physical signed packet be

\[
S=\sum_{q\sim Q}\mu(q)W_q.
\tag{4.1}
\]

The exact second moment is

\[
|S|^2
=
\sum_{q_1,q_2}
\mu(q_1)\mu(q_2)
W_{q_1}\overline{W_{q_2}}.
\tag{4.2}
\]

Its diagonal `q_1=q_2` is

\[
\boxed{
\sum_{q\sim Q}\mu(q)^2|W_q|^2
=
\sum_{q\sim Q\atop q\ \rm squarefree}|W_q|^2\ge0.
}
\tag{4.3}
\]

Thus the physical q-sign has already squared out. Cauchy merely makes this explicit:

\[
|S|^2\le Q\sum_q|W_q|^2.
\]

The fourth and higher even global moments contain the analogous permutation pairings

\[
q_i=q_j,
\]

with every paired Mobius factor becoming `mu(q)^2=1`.

Hence every coefficient-blind positive q-moment recreates a positive diagonal. To benefit from (2.5), one needs a genuinely **linear signed q theorem** or a non-positive-moment argument that proves cancellation between the q-diagonal and cross-modulus terms.

This is exactly the proof-order obstruction already foreshadowed by Route198/G464, now localized to the balanced Type-III diagonal itself.

---

## 5. Quantitative hostile-top ledger

Route200 gives the fixed-power deficit in P-units

\[
\Delta_P(\beta)
=
\frac23-\frac{3}{8\beta}.
\tag{5.1}
\]

Suppose, optimistically, that a sign-compatible theorem replaced the diagonal factor `Q` in Irving's fourth-moment input by

\[
Q^{1-\delta_q}.
\]

After the fourth root, the Type-III estimate gains

\[
Q^{-\delta_q/4}.
\]

Since

\[
Q=P^{1/(2\beta)},
\]

this is

\[
P^{-\delta_q/(8\beta)}.
\]

Therefore the exact formal threshold is

\[
\boxed{
\delta_q>8\beta\Delta_P(\beta)
=\frac{16\beta-9}{3}.
}
\tag{5.2}
\]

At the old wall `beta=9/16`, the required exponent tends to zero, as expected. At the hostile top

\[
\boxed{
\beta=7/12
\quad\Longrightarrow\quad
\delta_q>1/9.
}
\tag{5.3}
\]

Indeed

\[
Q^{-1/36}=P^{-1/42}
\]

because `Q=P^(6/7)`, and the fourth root of a `Q^{-1/9}` diagonal saving is `Q^{-1/36}`.

By contrast Lemma G468.A gives only

\[
\exp(-c\sqrt{\log Q})
=Q^{-c/\sqrt{\log Q}},
\]

so

\[
\delta_q(Q)\to0.
\]

Thus even the optimistic formal signed-energy insertion gives no fixed `P^{-delta}`. It cannot supply the required `P^{-1/42}` at the hostile top and cannot certify any fixed post-`9/16` interval.

A fixed-power estimate

\[
\sum_{q\sim Q\atop(q,A)=1}\mu(q)
\ll Q^{1-\delta}
\]

uniformly in the relevant A would already be a fixed-power Mertens-type theorem far beyond the zero-free-region input used here. G468 does not assume such a theorem.

---

## 6. Direct q-first formulation: the actual linear theorem target

There is one legal way to preserve `mu(q)`: sum q **before** any positive q-moment.

For fixed

\[
x=lm\asymp P,
\]

additive reciprocity gives

\[
\boxed{
 e_q(K\bar x)
 =e\!\left(\frac{K}{qx}\right)
 e_x(-K\bar q).
}
\tag{6.1}
\]

Thus the inner signed q-object is

\[
\boxed{
\mathcal R_x(K)
=
\sum_{q\sim Q\atop(q,x)=1}
\mu(q)
 e_x(-K\bar q)
 e\!\left(\frac{K}{qx}\right).
}
\tag{6.2}
\]

The Archimedean factor is a harmless smooth weight on each Route125 localizer. The hard arithmetic object is a Mobius reciprocal trace sum of length `Q` modulo the varying **composite** Type-III product `x`.

On a moment diagonal the trace phases in (6.2) cancel and one recovers exactly the coprime Mertens sum (2.5). Away from the diagonal one gets the harder composite-modulus correlation.

Therefore the diagonal audit identifies, rather than solves, the missing theorem:

> a fixed-adversarial-N, linear signed-q Mobius reciprocal estimate for the varying balanced composite moduli `x`, strong enough to survive the outer two-factor Type-III family without using a coefficient-blind q-moment.

Existing Route198/G464 audits explain why the published Irving+FKM route does not provide this theorem: Irving's Cayley gain is created only after local positive moments, while FKM's Mobius trace theorem requires a fixed prime trace modulus.

---

## 7. Exact finite checker

`outputs/G468/checker.py` is stdlib-only. For several small dyadic `(M,Q)` blocks it verifies exactly:

1. direct computation of the signed Cayley average `sum_q mu(q)J_M^(2)(q)`;
2. the tuplewise divisor reassembly (2.4);
3. the split into `F=0` and `F!=0`;
4. the exact permutation count `2r_q^2-r_q`;
5. existence of genuine non-permutation rational diagonal solutions on a dyadic interval;
6. the hostile-top exponent identity
   \[
   P^{-1/42}=(Q^{-1/9})^{1/4}.
   \]

Representative output includes

```text
M=10 Q=29 ...
rational diagonal tuples 194 permutation tuples 190 nonperm rational 4
exact tuple/divisor reassembly PASS
hostile top deficit in P exponent = 1/42
required formal signed-diagonal Q exponent delta_q = 1/9
check: Q^{-1/9} fourth-root gain = P^{-1/42} PASS
```

The finite computation verifies algebra only; the asymptotic Mobius estimate is supplied by Lemma G468.A and the cited primary source.

---

## 8. Primary-source ledger

### A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372 (2013)

Cached PDF SHA-256:

`e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`

Visually audited pages under `outputs/G468/sources/rendered/`.

- **Lemma 2.2, printed p.4:** exact rational reciprocal equality has `O(M^{k+epsilon})` solutions; proof uses the square-full denominator product.
- **Definition of `J_M^(k)(q)`, printed p.4:** congruence of sums of modular reciprocals.
- **Lemma 2.3, printed p.5:**
  \[
  \sum_{q\sim Q}J_M^{(k)}(q)
  \ll (QM^k+M^{2k})M^\epsilon.
  \]
  It separates exact rational equality (`F=0`) from `q|F`, `F!=0`.
- **Lemma 3.1 proof, printed pp.5-6:** fixed-q Holder first, extension/completion in the long variable, then the nonnegative `J_M^(k)(q)` energy, and only afterward q-averaging.

These exact proof locations certify the sign-loss point used in Section 4.

### M. Ram Murty and A. Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111-123

Cached PDF SHA-256:

`8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`

Printed p.114 records uniformly for small moduli the classical estimate

\[
\sum_{n\le x\atop n\equiv a(q)}\mu(n)
=O\!\left(xe^{-c\sqrt{\log x}}\right),
\]

with `c>0` independent of q in its displayed logarithmic range. The `q=1` specialization supplies (3.2). G468 derives the coprime variant (3.1) by the exact finite-Euler-factor convolution (3.3) and Rankin splitting; it does not import an uncited fixed-power Mertens theorem.

---

## 9. Reusable statements

### G468.B — signed reciprocal-diagonal identity

For the balanced fourth-moment Cayley congruence, the formal physical-Mobius q-average splits exactly as

\[
\sum_{F=0}\mathcal M_Q(m_1m_2m_3m_4)
+
\sum_{F\ne0}\mathcal D_Q(F;m_1m_2m_3m_4),
\]

with `F` given by (2.2). Thus the exact rational/permutation diagonal is not intrinsically positive once the single q-family is kept signed.

### G468.C — positive-moment reappearance

The identity in G468.B cannot be inserted into Irving Lemma 3.1. Any ordinary q-Cauchy/even-moment control of the true linear signed q-average contains a positive paired-modulus diagonal with `mu(q)^2=1`. Hence exploiting G468.B requires a genuinely signed cross-modulus theorem, not a rearrangement of Irving's existing positive energy proof.

### G468.D — exact hostile-top calibration

If a future sign-compatible diagonal theorem gains `Q^{-delta_q}` before the fourth root, then it crosses Route200 exactly when

\[
\delta_q>(16\beta-9)/3.
\]

At `beta=7/12` this is `delta_q>1/9`. Present zero-free-region Mobius cancellation has `delta_q=o(1)` and therefore supplies **zero fixed-power gain** relative to the required `P^{-1/42}`.

---

## Final classification

- Exact signed-q divisor/Mobius reassembly of Irving's fourth-moment congruence: **PROVED**.
- Permutation diagonal becomes coprime Mertens in the formal signed single-q energy: **PROVED**.
- Nonzero rational difference becomes a compressed signed divisor sum with cofactor `<=P/Q`: **PROVED**.
- Uniform coprime Mertens bound (3.1): **PROVED from the cited classical Mertens bound plus elementary convolution/Rankin bookkeeping**.
- Signed Cayley energy is a legal replacement for Irving's positive energy: **NO**.
- Ordinary q-Cauchy/Holder preserves physical `mu(q)` cancellation: **NO; the q-pairing diagonal has `mu(q)^2=1`**.
- Fixed q-power gain supplied by current Mertens input: **NONE (`delta_q=0` at fixed-power scale)**.
- Formal q-diagonal power needed at `beta=7/12`: **`Q^{-1/9-epsilon}` before the fourth root**, equivalent to `P^{-1/42-epsilon}` afterward.
- New post-`9/16` U1 interval proved: **NO**.
- Goldbach conjecture: **OPEN**.
