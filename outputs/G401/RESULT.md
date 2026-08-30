# G401 RESULT — exact symmetrized first crossing reaches T0 precisely to beta<9/16, and the wall is genuine

Date: 2026-08-30
Durable child: `goldbach-g401-260830`

## Verdict

**POSITIVE BLIND CONFIRMATION + SHARP MAXIMALITY THEOREM FOR THE CURRENT BILINEAR FS DIVISOR-SELECTOR ARCHITECTURE. Goldbach remains OPEN.**

On the Route162 primitive-squarefree T0 ultra-smooth core

\[
Q=A=N^{1/2},
\qquad
u\asymp N^\beta,
\qquad
P^+(u)\le N^{a+o(1)},
\qquad
a=3\beta-\frac32,
\]

an exact prime-permutation first-crossing partition removes the coupled selector obstruction from G386/G387. With the symmetric threshold

\[
\boxed{T=\frac34-\beta,}
\]

the selected factor pair `u=de` satisfies

\[
\boxed{
N^{T-o(1)}<d,e\le N^{T+a+o(1)},
\qquad
T+a=2\beta-\frac34.
}
\]

For every fixed-margin

\[
\boxed{
\frac{10}{19}<\beta<\frac9{16},
}
\]

this entire symmetric factor interval lies strictly inside the certified Route153 Fouvry–Shparlinski good union, after splitting dyadic cells between the two asymmetric Lemma-2.4 orientations at factor exponent `beta/2`.

The complete nonzero T0 contribution, including exact numerator-gcd descent via hostile-certified Route156, satisfies

\[
\boxed{
\mathcal T_{T0}(N)
\ll N^{\beta+7/16+o(1)}.
}
\tag{1}
\]

Thus the raw fixed-power margin is

\[
\boxed{
\frac9{16}-\beta.
}
\tag{2}
\]

The endpoint

\[
\boxed{\beta=9/16}
\]

is a genuine no-margin wall. More strongly, for every fixed `beta>9/16` there are squarefree T0 fibers consisting of three nearly equal tiny primes for which **no nontrivial divisor lies in the current FS theorem-good interval at all**. Therefore no first-crossing threshold, variable threshold, or other divisor-selector using only the already-certified Route153 bilinear FS interfaces can cover the whole T0 core beyond `9/16`.

A naive multi-stage repair that freezes one of the three approximately equal factors and applies one currently certified FS Section-2 estimate to the other two is already larger than `N` at `beta=9/16`. Going farther would require genuinely new multilinear analytic input, not another optimization of the existing bilinear interfaces.

This result concerns the **primitive-squarefree T0 shape**, not all H5. Above `15/28`, Route162 contains additional U1/M1/M2 and related survivor shapes. Goldbach remains **OPEN**.

---

## 1. Blindness certificate

G401 was explicitly required to work blind relative to G395/G400.

Before reading any

- `outputs/G395/RESULT.md` or `TRACE.md`;
- `outputs/G400/*`;
- synthesis route derived from G395,

G401 independently read the allowed pre-G395 infrastructure, independently inspected the primary Fouvry–Shparlinski source, derived the selector and endpoint, wrote `PROVISIONAL.md`, and froze it read-only.

Frozen blind provisional SHA-256:

`2528cf14ea3e5e67f205d93f3efa2a0bd059c8fa1fd26a6821cdb6bd9a0e1bec`

Only after that freeze were G395 and G400 opened for comparison.

Pre-freeze principal inputs:

- Route153 SHA-256 `02dd9b8b361cc7a6b11b870a7dd49bed8679894ae67d02e0a7f67393cfb2a025`;
- Route162 SHA-256 `f59e827ce58928b8c8f1cd55132967beeeed5d185db73386baaccd4cc1757a5d`;
- G381 RESULT SHA-256 `c763b78f0b62417a76e487c764120defce6be0f4d2174adeb76d75fb55ed0af9`;
- G386 RESULT SHA-256 `470f9acf96b174a99876c6ea0cc0eee9e6e0b3d1e8d991adf773acbc5de15b3c`;
- G387 RESULT SHA-256 `20df242af9b7fdd8e8992ec35d8be2011ac6d9e57690652778b8756808e7ca36`.

Primary source independently inspected:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314.

Cached primary PDF SHA-256:

`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

---

## 2. Exact symmetrized first-crossing selector

Fix

\[
Y=N^T.
\]

Let squarefree

\[
u=\prod_{i=1}^k p_i.
\]

Take every permutation of the prime factors and multiply in that order until the running product first exceeds `Y`. Let the first-crossing prefix be `d`, and put `e=u/d`.

For a divisor `d|u`, define

\[
\boxed{
C_Y(d)=1_{d>Y}\#\{p\mid d:d/p\le Y\}.
}
\tag{3}
\]

Write

\[
r=\omega(d),
\qquad
s=\omega(e).
\]

Exactly

\[
\boxed{C_Y(d)(r-1)!s!}
\]

prime permutations select this `d`. Hence its exact normalized selector weight is

\[
\boxed{
C_Y(d)\frac{(r-1)!s!}{(r+s)!}.
}
\tag{4}
\]

Every permutation has one first crossing, so these weights sum to one.

### Exact separation by a Beta integral

Use

\[
\frac{(r-1)!s!}{(r+s)!}
=
\int_0^1 z^{r-1}(1-z)^s\,dz.
\]

Therefore

\[
\boxed{
1
=
\int_0^1
\sum_{de=u}
C_Y(d)z^{\omega(d)-1}(1-z)^{\omega(e)}\,dz.
}
\tag{5}
\]

On squarefree support,

\[
\kappa(u)=\kappa(d)\kappa(e),
\qquad \kappa=\mu*\mu,
\]

so

\[
\boxed{
\kappa(u)
=
\int_0^1
\sum_{de=u}
\kappa(d)C_Y(d)z^{\omega(d)-1}
\kappa(e)(1-z)^{\omega(e)}\,dz.
}
\tag{6}
\]

For each fixed `z`, (6) is a product of one-variable coefficient sequences. There is **no remaining coupled `Xi(d,e)`**.

Moreover

\[
C_Y(d)\le\omega(d),
\qquad
|\kappa(n)|\le\tau(n),
\]

so the coefficient sup norms are `N^{o(1)}` uniformly in `z`. The integral has total measure one and creates no positive family-count loss.

This is equivalent to the discrete fixed-`omega(d)` separation found independently in G395/G400, because

\[
\boxed{
C_Y(d)\frac{(r-1)!s!}{(r+s)!}
=
\frac{C_Y(d)}{r\binom{r+s}{r}}.
}
\tag{7}
\]

But formula (5)–(6) was derived by G401 before either child was read.

---

## 3. General threshold optimization

Put

\[
a=3\beta-\frac32,
\qquad
b=\frac32-2\beta.
\]

A T0 fiber has all prime factors at most `N^{a+o(1)}`.

For a first-crossing threshold `N^T`, the selected prefix obeys

\[
\boxed{
T<\log_Nd\le T+a+o(1),
}
\tag{8}
\]

and its complement obeys

\[
\boxed{
\beta-T-a-o(1)\le\log_Ne<\beta-T.
}
\tag{9}
\]

For `beta<4/7`, Route153's two certified FS orientations form the continuous factor-length good union

\[
\boxed{a<\tau<b.}
\tag{10}
\]

To put **both complete first-crossing envelopes** inside (10), the four endpoint inequalities reduce exactly to

\[
\boxed{
a<T<3-5\beta.
}
\tag{11}
\]

Indeed

\[
\beta-b=a,
\qquad
b-a=3-5\beta,
\qquad
\beta-2a=3-5\beta.
\]

Thus such a threshold exists iff

\[
\boxed{
\beta<\frac9{16}.
}
\tag{12}
\]

The threshold maximizing the minimum endpoint margin is the midpoint:

\[
\boxed{
T_*=\frac34-\beta.
}
\tag{13}
\]

For this choice

\[
T_*+a=2\beta-\frac34,
\]

and the complement has exactly the same interval. Hence

\[
\boxed{
T_*<\log_Nd,\log_Ne\le T_*+a+o(1).
}
\tag{14}
\]

The common geometric distance to the outside FS boundaries is

\[
\boxed{
T_*-a=b-(T_*+a)
=rac94-4\beta
=4\left(\frac9{16}-\beta\right).
}
\tag{15}
\]

---

## 4. Split between both certified FS orientations

Let

\[
D=N^\delta,
\qquad E=N^{\beta-\delta},
\qquad Q=N^{1/2}.
\]

### Lower half: `delta<=beta/2`

Use the published Corollary-2.6 / third-Lemma-2.4 orientation. Its two physical exponents are

\[
E_{3,1}=\frac58+\frac34\beta-\frac14\delta,
\qquad
E_{3,2}=\frac12+\frac34\beta+\frac14\delta.
\]

Since `delta>=T_*=3/4-beta`,

\[
E_{3,1}\le\beta+\frac7{16}.
\]

Since `delta<=beta/2`,

\[
E_{3,2}\le\frac12+\frac78\beta
<\beta+\frac7{16}
\]

for `beta>1/2`.

### Upper half: `delta>=beta/2`

Use the companion second-Lemma-2.4 orientation. Its exponents are

\[
E_{2,1}=\frac58+\frac12\beta+\frac14\delta,
\qquad
E_{2,2}=\frac12+\beta-\frac14\delta.
\]

The symmetric envelope gives

\[
\delta\le T_*+a=2\beta-rac34,
\]

so

\[
E_{2,1}\le\beta+\frac7{16},
\]

while

\[
E_{2,2}\le\frac12+\frac78\beta
<\beta+\frac7{16}.
\]

Therefore all selected cells satisfy the single root bound (1).

Equivalently, using the exact Route153 branch margins, every cell has raw saving at least

\[
\boxed{
\Delta_{\rm FS}\ge\frac9{16}-\beta.
}
\tag{16}
\]

This exactly answers the task's test of the symmetric threshold.

---

## 5. Coprimality and coefficient ledger

### One-variable coefficient legality

For fixed z the two arithmetic coefficients can be taken as

\[
\alpha_z(d)
=
\mu^2(d)1_{P^+(d)\le N^{a+o(1)}}
\kappa(d)C_Y(d)z^{\omega(d)-1},
\]

\[
\beta_z(e)
=
\mu^2(e)1_{P^+(e)\le N^{a+o(1)}}
\kappa(e)(1-z)^{\omega(e)}.
\]

Both are one-variable sequences with `N^{o(1)}` sup norm.

The FS outer variable is an arbitrary integer. Hence whichever selected factor occupies the outer slot may be composite. Its bounded coefficient is removed after taking the inner signed absolute value; no theorem for arbitrary signed outer coefficients is being assumed.

### Exact `(d,e)=1`

Independent pair summation restores coprimality by

\[
1_{(d,e)=1}
=
\sum_{c\mid d,e}\mu(c).
\]

For fixed c, write `d=c\ell`, `e=cm`. The fixed reciprocal factor `\bar c^2` is absorbed into the numerator. Both theorem lengths shrink by c, producing `c^{-5/4}` and `c^{-7/4}` gains in the two Corollary-2.6 terms. Hence the complete c-family is absolutely summable up to divisor-subpower coefficient factors.

No polynomial coprimality-family loss occurs.

---

## 6. Exact Route125 weight, physical lengths, frequencies, and fixed N

G381's hostile-certified bounded-variation/Abel interface applies to each G401 coefficient cell.

For fixed modulus q, outer factor, and material frequency j, retain the exact transformed Route125 smooth/log weight as a BV function of the inner reciprocal variable. Abel summation converts it into a source-permitted moving terminal cutoff `M_ell`, leaving the arithmetic inner sequence fixed.

Thus the exact analytic weight does not reintroduce a d,e selector coupling.

For `beta<9/16`,

\[
D,E<N^{b+o(1)}<Q=N^{1/2}
\]

with fixed margin, so the literal FS length conditions are satisfied on the primitive descended layers.

The material frequency length is

\[
H\asymp N^{\beta-1/2+o(1)},
\]

while the Poisson prefactor is `H^{-1}` at power scale. Hence the full material frequency family costs no fixed power, and the smooth Fourier tail is arbitrary-power small.

The FS estimate is maximal in the primitive numerator. The Goldbach target N remains fixed and adversarial; **no target averaging is introduced**.

---

## 7. Nonprimitive numerator descent does not change the frontier

Post-freeze, G401 independently checked the already hostile-certified Route156 attachment.

For

\[
e_q(K_j\overline{de}),
\]

put

\[
h=(K_j,q),
\qquad q=hq',
\qquad K_j=hK_j'.
\]

Then exactly

\[
(K_j',q')=1,
\qquad
\boxed{
e_q(K_j\overline{de})
=e_{q'}(K_j'\overline{de}).
}
\]

Good descent layers apply the same FS estimate at scale `Q/h` with only favorable h-powers.

Route156 bounds the large-descent complement by

\[
T_{\rm bad}
\ll M\max(D,E)N^{o(1)}.
\]

Since the symmetric envelope gives

\[
\max(D,E)\le N^{2\beta-3/4+o(1)},
\]

we obtain

\[
\boxed{
T_{\rm bad}
\ll N^{3\beta-3/4+o(1)}.
}
\tag{17}
\]

This is power-saving for every `beta<7/12`, hence throughout the whole G401 range `beta<9/16`.

Therefore exact numerator-gcd descent does not consume the new frontier.

---

## 8. Why beta=9/16 is a genuine wall

At equality,

\[
\beta=\frac9{16},
\qquad
a=\frac3{16},
\qquad b=\frac38.
\]

The optimized threshold satisfies

\[
T_*=a,
\qquad
T_*+a=b.
\]

So the selected interval lands exactly on the two strict theorem boundaries and (2) vanishes.

This is not merely a fixed-threshold optimization failure.

For any fixed

\[
\beta>\frac9{16},
\]

\[
\frac\beta3<a,
\qquad
\frac{2\beta}{3}>b.
\]

Choose three distinct primes

\[
p_1,p_2,p_3=N^{\beta/3+o(1)}
\]

so that `u=p_1p_2p_3~N^beta`. Each prime lies inside the T0 tiny cap. But every nontrivial proper divisor has exponent either approximately `beta/3`, below a, or `2beta/3`, above b.

Hence this T0 fiber contains **no divisor in the Route153 good interval**.

Therefore:

\[
\boxed{
\text{for }\beta>9/16,
\text{ no divisor-selector architecture using only the current bilinear Route153 FS interfaces can delete all T0 fibers.}
}
\tag{18}
\]

At equality, the same model puts one-prime divisors at a and two-prime divisors at b, showing geometrically why the wall is exactly no-margin.

---

## 9. Variable and multi-stage thresholds

A variable threshold cannot defeat (18), because the extremal three-prime fiber simply has no theorem-good divisor to select. If the threshold is allowed to depend jointly on both factors, it also tends to recreate a coupled arithmetic coefficient, but the no-divisor obstruction is already decisive.

A straightforward multi-stage alternative freezes one factor of length `N^{beta/3}` and applies one certified bilinear FS estimate to the other two. After restoring the frozen family, representative source exponents are

\[
\frac58+\frac34\beta,
\qquad
\frac12+\frac{11}{12}\beta,
\qquad
\frac12+\frac{23}{24}\beta,
\qquad
\frac9{16}+\frac56\beta.
\]

At `beta=9/16` these are respectively

\[
\frac{67}{64},
\qquad
\frac{65}{64},
\qquad
\frac{133}{128},
\qquad
\frac{33}{32},
\]

all above one.

So freezing a polynomial factor family before a single currently certified FS call cannot cross the wall. A true extension would require a new multilinear reciprocal/Cayley theorem or another new analytic input that monetizes all three factors simultaneously.

---

## 10. Post-freeze independent comparison

After G401's blind provisional was frozen, G395/G400 were read.

### G395

G395 RESULT SHA-256:

`b51a3733cf3378deb25146d4c83c887c5a719a577f6caeecb18919fe4ebfb719`.

It independently derived the same exact permutation count and equivalent separated selector, but chose a threshold designed to use the published third FS branch alone in the first post-BC strip.

No flaw in the shared selector/FS interface was found.

### G400

G400 RESULT SHA-256:

`b28be4998b92fb8d04302a1b46179d9ed70c33ddea3cee9210adc43c138e5758`.

G400 was itself a blind hostile duplicate. Its frozen provisional, written before G395 access, independently derived exactly

\[
T=\frac34-\beta,
\qquad
\mathcal T_{T0}\ll N^{\beta+7/16+o(1)},
\qquad
\beta<\frac9{16}.
\]

Thus G401's blind derivation is independently corroborated by both the discovery child and another blind hostile child.

G401 additionally supplies the sharp three-nearly-equal-prime **no-good-divisor maximality proof** and the explicit frozen-third current-FS no-go beyond the wall.

---

## 11. Scope and consequence

For the primitive-squarefree Route162 T0 shape, the existing FS architecture now gives a complete fixed-margin nonzero deletion throughout

\[
\boxed{
10/19<\beta<9/16.
}
\]

In the first post-BC strip `10/19<beta<15/28`, Route162 says T0 is the only primitive-squarefree no-good shape, so the already independently duplicated G395 mechanism is eligible for parent integration there.

Above `15/28`, deleting T0 alone does not delete Route162's other one-/two-survivor-prime shapes. G401 does **not** prove:

- whole H5 through `9/16`;
- elimination of U1/M1/M2 or other non-T0 shapes;
- unlisted squarepart/nonreduced anatomies beyond their separate certified routes;
- a sectorwise zero-mode theorem;
- Goldbach.

The Route125 zero mode remains governed by its separate complete-box certification and is not illicitly reused sectorwise here.

---

## 12. Exact checker

`outputs/G401/checker.py` verifies with exact rational arithmetic and finite prime-permutation enumeration:

- the exact selector permutation count and total mass one;
- the Beta-integral/fixed-omega equivalence;
- the general threshold condition and `9/16` endpoint;
- the symmetric interval identities;
- the branch-by-branch uniform source margin;
- the three-prime wall obstruction;
- the frozen-third multi-stage current-FS no-go;
- Route156 large-descent compatibility.

Final output:

```text
Exact permutation/Beta selector identity: PASS
General T feasibility iff beta<9/16: PASS
Symmetric T=3/4-beta gives interval (T,T+a] with uniform source margin 9/16-beta: PASS
beta=9/16 is exact no-margin wall; 3-equal-prime divisor obstruction beyond wall: PASS
Frozen-third multi-stage use of certified FS bounds is >N at beta>=9/16: PASS
Route156 large-descent complement exponent 3beta-3/4 is saving through beta<9/16: PASS
Beta-integral selector equals fixed-omega(d) separation exactly: PASS
ALL G401 CHECKS PASSED
```

These checks are algebra/exponent guardrails, not computational evidence for Goldbach.

---

## 13. Final classification

| Statement | G401 verdict |
|---|---|
| exact prime-permutation first-crossing selector | **proved lemma** |
| exact Beta-integral separabilization | **proved lemma** |
| equivalence to fixed-omega separation | **proved identity; independently corroborated post-freeze** |
| FS Lemmas 2.3–2.4 / Corollary 2.6 | **primary-source literature, independently checked** |
| composite selected divisor legal as FS outer variable | **YES, primary interface** |
| G381 BV/Abel exact weight transfer | **hostile-certified project input** |
| exact coprimality restoration | **proved, absolutely summable** |
| symmetric threshold `T=3/4-beta` | **proved optimal fixed threshold** |
| full T0 root exponent | **`beta+7/16`, proved from certified interfaces** |
| T0 fixed-margin frontier | **`beta<9/16`** |
| arbitrary numerator descent | **legal via Route156; frontier unchanged** |
| `beta=9/16` | **genuine no-margin wall** |
| any divisor-selector using current Route153 bilinear FS beyond `9/16` | **impossible for all T0 fibers; three-prime obstruction** |
| freeze-one-factor current-FS multi-stage repair | **quantitatively fails at the wall** |
| new multilinear extension beyond wall | **OPEN theorem target** |
| whole H5 / Goldbach | **NOT PROVED / OPEN** |

**Goldbach remains OPEN.**
