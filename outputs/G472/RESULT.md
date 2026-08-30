# G472 RESULT — deterministic dense-divisible modulus splitting does not bridge Route200 to published Type III

Date: 2026-08-30
Durable child: `goldbach-g472-260830`

## Verdict

\[
\boxed{\textbf{NO LEGAL POST-}9/16\textbf{ SUBFAMILY THEOREM WAS OBTAINED FROM DETERMINISTIC }q=q_1q_2\textbf{ SPLITS.}}
\]

The main new conclusion is stronger than the original rough “`q` is too large for Polymath Type III” diagnosis:

> **Even granting ideal dense divisibility of the complementary modulus, every direct deterministic way of splitting off a positive-power factor of the Route200 modulus either violates the literal Polymath Type-III length inequalities or leaves an equally hard positive-power periodic selector/reciprocal phase from the discarded factor.**

There is one numerically striking but ultimately false bridge: divisor switching with a theorem-sized complementary modulus creates an exact `P^(3/7) x P^(4/7)` balance. This matches the G442 hostile-top target, but the `P^(3/7)` object is a progression quotient carrying the discarded `q1` divisibility condition, not a free Heath--Brown/Vaughan multiplicative factor.

Goldbach remains **OPEN**.

---

## 1. Route200 scale

The certified residual-free U1 Type-III packet has

\[
T_q(K)=\sum_{d,\ell,k\asymp T}
 a_d b_\ell c_k\,e_q(K\overline{d\ell k}),
\qquad T=P^{1/3},
\]

with
\[
P=N^\beta,\qquad Q=N^{1/2}=P^\rho,
\qquad \rho=\frac1{2\beta},
\]

and
\[
\boxed{\frac9{16}<\beta<\frac7{12}
\quad\Longleftrightarrow\quad
\frac67<\rho<\frac89.}
\]

The reduced packet has primitive squarefree `q~Q`, primitive reciprocal numerator, and `(q,d\ell k)=1`.

Thus no positive-power factor of `q` can disappear by another numerator-gcd descent, and no modulus divisor is literally a factor of one of the three physical inverse variables.

---

## 2. Exact Polymath balanced Type-III ceiling is `P^(4/7)`, not `P^(2/3)`

Primary source checked independently:

D. H. J. Polymath, *New equidistribution estimates of Zhang type*, arXiv:1402.0811; Algebra & Number Theory **8** (2014), 2067--2199.

Definition 2.6(iii) requires three smooth factors `N1,N2,N3` satisfying
\[
N_iN_j\gg x^{1/2+\sigma},
\qquad
x^{2\sigma}\ll N_i\ll x^{1/2-\sigma},
\]
and Theorem 2.8(v) gives the singly densely-divisible Type-III theorem under
\[
\sigma>\frac1{18}+\frac{28}{9}\varpi+\frac29\delta,
\qquad
Q\ll x^{1/2+2\varpi}.
\]

For Route200's balanced triple with `x=P` and
\[
N_1=N_2=N_3=P^{1/3},
\]
one has only
\[
\sigma<\frac16.
\]
Even with `delta -> 0`, this forces
\[
\varpi<\frac1{28},
\]
therefore
\[
\boxed{Q<P^{4/7-o(1)}.}
\]

The independent condition `varpi<1/12` only gives the coarse ceiling `P^(2/3)`; it is **not simultaneously attainable** with the equal-three-factor Type-III geometry.

Hence the literal mismatch is actually
\[
\boxed{P^{6/7}<Q<P^{8/9}
\quad\text{versus}\quad
Q_{\rm Poly}<P^{4/7-o(1)}.}
\]

---

## 3. Exact no-go for `q=q1 q2` with `q1` absorbed as Polymath's rough factor

Write
\[
q_1=P^\eta,
\qquad q_2=P^{\rho-\eta}.
\]

Grant the most favorable possible interpretation: insert `q1` as the one arbitrary rough coefficient sequence `alpha`. Then the Polymath ambient scale is
\[
x'=P^{1+\eta},
\]
while the three smooth factors remain `P^(1/3)`.

The pair-product condition forces
\[
\sigma\le
\frac{1-3\eta}{6(1+\eta)}.
\]
For Theorem 2.8(v) to have even positive `varpi`, one must have
\[
\boxed{\eta<\frac15.}
\tag{1}
\]

Optimizing `varpi` at this boundary gives the largest legal complementary modulus on the original `P` scale:
\[
\boxed{q_2<P^{(4+\eta)/7-o(1)}}.
\tag{2}
\]

But `q2=P^(rho-eta)`, so (2) requires
\[
\eta>\frac{7\rho-4}{8}.
\]
Since `rho>6/7`,
\[
\boxed{\eta>\frac14.}
\tag{3}
\]

Equations (1) and (3) contradict each other.

Therefore:

\[
\boxed{
\text{There is no deterministic positive-power split }q=q_1q_2
\text{ for which }q_1\text{ becomes the rough Polymath factor and }q_2\text{ is theorem-legal.}
}
\]

This remains true even if `q2` is granted exactly the dense-divisibility hypothesis required by the theorem with no inherited-`delta` degradation.

---

## 4. Absorbing `q1` into a physical factor does not help

There are two possible meanings.

### Literal multiplicative absorption

Because `(q,d\ell k)=1`, `q1` cannot divide `d`, `ell`, or `k`. Replacing `d` by `q1 d` changes the distributed integer.

If `q1` is summed, this is just the rough-alpha model above and is impossible by Section 3. If `q1` is fixed, the new sequence is supported on multiples of `q1`, not a smooth coefficient sequence of Definition 2.6(iii).

### Congruence parametrization

Writing a physical factor as
\[
d=c+q_1m
\]
produces an affine inverse variable, not a multiplicative smooth factor.

Even if one grants the fictitious best-case model in which this simply shortens one factor to `P^(1/3-eta)`, the optimized Polymath ceiling for `q2` becomes
\[
P^{(8-11\eta)/14}.
\]
The actual `q2=P^(rho-eta)` would require
\[
\eta>\frac{14\rho-8}{3}.
\]
At the smallest possible `rho=6/7`, this already says
\[
\eta>\frac43,
\]
impossible.

Thus the scale obstruction survives even this unrealistically favorable shortening model.

---

## 5. CRT/completion leaves the discarded modulus factor alive

For `(q1,q2)=1`,
\[
\boxed{
 e_{q_1q_2}(K\overline{n})
 =e_{q_1}(K\overline{q_2}\,\bar n)
  e_{q_2}(K\overline{q_1}\,\bar n),
\qquad n=d\ell k.
}
\]

So applying a theorem modulo `q2` leaves a joint `q1`-periodic reciprocal phase in the product `d\ell k`.

For prime `r=q1`, the best standard separable treatment is multiplicative-character expansion of
\[
e_r(A\bar n).
\]
Its nonprincipal Fourier coefficients are normalized Gauss sums of magnitude `sqrt(r)/(r-1)`, hence
\[
\boxed{\sum_\chi |c_\chi|\asymp \sqrt r.}
\]
Each mode twists all three factors by
\[
\chi(d)\chi(\ell)\chi(k).
\]
These are no longer the three smooth coefficient sequences required by the published Polymath Type-III theorem.

If one nevertheless triangle-sums the modes, the exact `l1` cost is `q1^(1/2+o(1))`. Reducing the original modulus down to the `P^(4/7)` scale already needs
\[
q_1\ge P^{2/7+o(1)},
\]
so this standard completion costs at least
\[
P^{1/7+o(1)},
\]
far larger than the hostile-top improvement `P^(-1/42)` sought by Route200.

Thus completion modulo the complementary factor is not a free descent.

---

## 6. Divisor switching produces a real identity but a fake theorem bridge

On a progression-side representation, write
\[
n-a=qm,
\qquad n\asymp P.
\]
Since `q=P^rho`,
\[
m\asymp P^{1-\rho}.
\]

Now choose the largest literal balanced-Polymath complementary modulus
\[
q_2=P^{4/7},
\qquad q_1=P^{\rho-4/7}.
\]
Then exactly
\[
\boxed{
q_1m=P^{(\rho-4/7)+(1-\rho)}=P^{3/7}.}
\]

So divisor switching exposes
\[
\boxed{P^{3/7}\times P^{4/7},}
\]
precisely the G442 hostile-top balance.

This is **not** a legal Type-III attachment. The relation is
\[
n=a+q_2(q_1m),
\]
and `q1 m` is the progression quotient. The original full modulus `q1 q2` is equivalent to the extra condition
\[
\boxed{q_1\mid (n-a)/q_2.}
\]
Dropping it changes the packet; keeping it restores the discarded positive-power modulus information as a quotient-divisibility selector.

Hence the `3/7 x 4/7` identity is a useful structural clue, but exploiting it requires a genuinely new theorem for a triple convolution jointly with a quotient-divisibility / mixed-modulus selector.

---

## 7. Rebasing the theorem at the full Route125 scale `x=N` also fails

One might try to include the Route125 complementary physical variable as Polymath's rough fourth factor, so that the ambient variable is `x=N` and `q=N^(1/2)` is no longer too large.

Then the three balanced prime-decomposition factors have sizes
\[
N^{\beta/3}.
\]
Their pair products have scale
\[
N^{2\beta/3}<N^{7/18}<N^{1/2}.
\]
But Type III requires every pair product to exceed
\[
x^{1/2+\sigma}
\]
for positive `sigma`.

Therefore the full-`N` rebase fails the Type-III length geometry before any modulus theorem is invoked.

---

## 8. Dense divisibility does not give a second free factorization gain

Polymath Section 7 already exploits dense divisibility internally by factoring its theorem modulus `d=rs` at an optimized scale before Cauchy--Schwarz and hyper-Kloosterman correlation estimates.

The resulting theorem still has Theorem 2.8(v)'s global parameter restriction. Therefore one cannot cite dense divisibility once more after the theorem and simply discard an external modulus factor.

G472's no-go granted the strongest favorable scenario that the complementary factor remains theorem-dense, so the failure is not merely an inheritance technicality.

---

## 9. Strongest conclusion

For the literal primitive Route200 balanced Type-III packet, current published Polymath/Heath-Brown-style Type-III technology does **not** yield a nonempty deletion subfamily beyond `beta=9/16` by any of the following deterministic operations:

1. direct use of the full modulus;
2. split `q=q1q2` and treat `q1` as the one rough convolution factor;
3. multiply/absorb `q1` into one physical variable;
4. parameterize one physical variable modulo `q1` and apply Type III to the shortened variable;
5. apply Type III only to `q2` after CRT/completion;
6. divisor-switch the progression quotient and reinterpret `q1m` as a new physical factor;
7. rebase the Type-III theorem at the full Route125 ambient scale `N`.

The exact first new theorem suggested by this audit is not “more dense divisibility”. It is one of:

- a Type-III estimate stable under a positive-power periodic/character twist on all three smooth factors;
- a four-variable theorem for
  \[
  d\ell k-a=q_2t
  \]
  with a nontrivial divisor selector on `t`;
- or a direct weighted trilinear reciprocal theorem at the original full modulus `q=P^(6/7..8/9)`.

Modern complete-Kloosterman/prime-factor-descent possibilities are separate G473/G474 targets and are not silently claimed here.

---

## Reproducibility

`outputs/G472/checker.py` uses exact rational arithmetic and verifies:

- `rho in (6/7,8/9)` on 1,000 strict rational beta cells;
- the `4/7` balanced Polymath ceiling;
- the incompatible split conditions `eta<1/5` and `eta>(7rho-4)/8>1/4`;
- the optimistic one-variable-shortening contradiction;
- the exact divisor-switch identity `3/7`;
- failure of full-`N` Type-III pair balance.

Final checker output:

```text
G472 exact rational scale identities checked: 1000 beta cells
ALL ASSERTIONS PASSED
```

---

## Classification

| Claim | G472 status |
|---|---|
| Polymath Definition 2.6 / Theorem 2.8(v) interface | **literature, primary checked** |
| balanced equal-triple modulus ceiling is `P^(4/7-o(1))` | **proved derivation** |
| `P^(2/3)` is the literal balanced ceiling | **refuted; only a coarse independent ceiling** |
| rough-alpha deterministic split can bridge Route200 | **refuted by exact exponent contradiction** |
| physical-factor shortening can bridge | **refuted even in an optimistic fictitious model** |
| CRT removes the complementary `q1` phase | **NO** |
| multiplicative completion preserves the Polymath smooth coefficient class | **NO** |
| divisor switching gives exact `3/7 x 4/7` balance | **proved lemma** |
| that balance is already a legal Polymath Type-III decomposition | **NO; quotient selector remains** |
| rebasing at `x=N` solves the modulus mismatch | **NO; pair lengths are below `N^(1/2)`** |
| nonempty post-`9/16` deterministic dense-split deletion | **NO** |
| Goldbach conjecture | **OPEN** |

**Goldbach remains OPEN.**
