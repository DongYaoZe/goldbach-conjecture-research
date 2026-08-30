# G76 RESULT — Abel summation does not transport the Wu zero into the real Route006 prefix

Date: 2026-08-29
Durable child: `goldbach-g76-260829`
Logical session: `s_dd662a03f90922195e44d518`

**Status: obstruction certificate / negative result for the proposed Abel transport. Not a Goldbach proof.**

No Lean/lake command was run. No push was performed. New files are confined to `outputs/G76/`.

## Executive conclusion

The proposed idea has a clean split verdict.

1. **Abel summation itself is perfectly compatible with an exact cutoff-by-cutoff zero.** If an unweighted prefix `F(D)` vanished for every moving cutoff `D`, then both the Abel boundary term and the integral term would vanish, so `log d` would cost nothing.
2. **The canonical Wu `Omega=3` zero cannot be made into the actual Route006 unweighted `d`-prefix.** One can manufacture a cutoff-parametrized Wu combination that stays pointwise zero by gating *every* Wu term with the same ordered pair condition `p1 p2 <= D`, but `U1,U2,U3` do not carry that Route006 divisor. The genuine Route006 fixed-`H` prefix has a nonzero jump at `D=p1p2`. Its Abel endpoint therefore restores a full `Theta(log N)` factor.

So G76 does **not** recover the missing logarithm. The first failure is the same logical boundary exposed by G70: Wu Lemma 2.2 is a one-sided weighted-sieve certificate, not an exact arithmetic identity that may replace the Route006 canonical-pair summand. Removing the derivative weight before trying the transport does not change that fact.

The centered mean is not the decisive problem: in the canonical root range it can still be removed globally with arbitrary logarithmic saving by the Route011/G57 Huang--Li argument. The obstruction is already present in the physical prefix before centering or Cauchy.

If a future theorem supplies the missing exact prefix identity, the canonical `Omega=4` remainder is already harmless by Route035/G57: it is `o(N/log^2 N)` even with the original `log d` restored.

---

## 1. Exact Abel formula for one Route006 dyadic block

For

`alpha = sqrt(N)/(log N)^L`

and a block `H <= k < 2H`, write the physical term as

\[
P_H=-\sum_{\alpha<d<N/H}\mu(d)\log d
\sum_{\substack{H\le k<2H\\dk<N}}
\mu^2(dk)\Lambda(N-dk).
\]

Define the unweighted real-cutoff prefix

\[
F_H(D):=-\sum_{\alpha<d\le D}\mu(d)
\sum_{\substack{H\le k<2H\\dk<N}}
\mu^2(dk)\Lambda(N-dk).
\tag{1}
\]

The product restriction `dk<N` stays inside the coefficient, so the moving upper cutoff causes no hidden rectangularization. With the usual right-continuous step-function convention, partial summation gives

\[
\boxed{
\sum_{\alpha<d\le B} a_d\log d
=F_H(B)\log B-\int_\alpha^B\frac{F_H(t)}t\,dt,
}
\tag{2}
\]

where `a_d` is the unweighted outer summand and `F_H(alpha)=0`.

Equivalently,

\[
F_H(B)\log\alpha
+F_H(B)\log(B/\alpha)
-\int_\alpha^B F_H(t)\frac{dt}{t}.
\tag{3}
\]

Hence if `F_H(D)=0` identically, the derivative weight disappears exactly. There is no analytic defect in Abel summation.

---

## 2. The cutoff-parametrized Wu zero that *does* work — but is not Route006

Wu Lemma 2.2 has signed combination

\[
3U_1+U_2-U_3-U_4+U_5+U_6-2U_7-U_8-U_9-U_{10}-U_{11}.
\tag{4}
\]

In the canonical balanced `Omega=3` point of G54,

\[
m=p_1p_2p_3,
\qquad p_1<p_2<p_3,
\]

with `p1 p2` the ordered `U7` pair, the active multiplicities are

\[
U_1=1,\quad U_2=1,\quad U_3=2,\quad U_7=1,
\]

and all other displayed terms vanish. Thus

\[
3+1-2-2=0.
\tag{5}
\]

Now define an **artificial common-gated** family by multiplying every pointwise `U_j` indicator by

\[
1_{\alpha<p_1p_2\le D}\,
1_{H\le p_3<2H}\,
\mu^2(m)\Lambda(N-m).
\tag{6}
\]

Then (5) is still zero for every real `D`: all four active contributions turn on simultaneously at `D=p1p2`. The strict order is unambiguous on squarefree support; the reflected `Lambda` weight is common and nonnegative; the `alpha` threshold and `H` gate are common. Abel applied to this artificial family has zero boundary and zero integral.

This observation is exact but tautological. It does **not** identify the family with Route006.

---

## 3. Why the genuine Route006 prefix is different

The canonical Route006 block uses

\[
d=p_1p_2,\qquad k=p_3\asymp H.
\]

Since `mu(d)=+1`, the physical point contributes

\[
-\log(p_1p_2)\Lambda(N-m).
\tag{7}
\]

After removing `log d`, its true fixed-`H` prefix contribution is

\[
F_{H,m}(D)=
\begin{cases}
0,&D<p_1p_2,\\
-\Lambda(N-m),&D\ge p_1p_2,
\end{cases}
\tag{8}
\]

up to the physical upper endpoint.

There is no Route006 `U1/U2/U3` compensator in the same `d`-prefix and same `H` block:

- `U1,U2` have no extracted pair divisor at all;
- `U3` extracts one prime, and in the root-adjacent cell `p1,p2<alpha`, so these singleton divisors are not high Route006 divisors;
- only `U7` explicitly carries the canonical pair `p1p2`.

Thus the common gate (6) is extra structure attached after knowing the full ordered factorization. It is not the moving divisor cutoff in (1).

Substituting (8) into Abel gives a nonzero boundary term of size

\[
-\Lambda(N-m)\log B.
\tag{9}
\]

At the root endpoint `log B=(1/2+o(1))log N`. The same prime-density calculation used in G54 puts the **unweighted** canonical three-prime reflected mass only at `N/log^2 N`; multiplying by the endpoint logarithm returns the bad

\[
\boxed{N/\log N}
\]

scale. The missing logarithm has simply migrated from the original coefficient into the Abel boundary.

This occurs before Cauchy and before absolute values.

---

## 4. Natural Wu boundary crossing also fails uniformity

The mismatch can be seen without Route006. If the moving cutoff is inserted only into Wu terms according to their actual extracted variables, then in the critical root cell `U1,U2,U3` are already present throughout `D>alpha`, while `U7` turns on only when `D` reaches `p1p2`. Therefore the canonical coefficient is

\[
3+1-2=2
\]

for `alpha<D<p1p2`, and becomes `0` only after the `-2U7` crossing.

So the only way to make the Wu coefficient zero for **every** cutoff is to retrofit the same pair-product gate onto terms that do not naturally carry it. That is precisely the non-Route006 construction of Section 2.

At the root-adjacent endpoint the interval `p1p2/alpha` is only polylogarithmic, so this synthetic crossing by itself costs at most logarithmic `loglog N` volume, not necessarily a full `log N`. But it still fails the exact-zero target, and more importantly it is not the actual Route006 prefix. The real fixed-H prefix has the terminal nonzero value (8), which is what creates the full endpoint logarithm.

---

## 5. Wu's one-sided proof is still the first logical incompatibility

The primary source confirms that Wu Lemma 2.2 is not an equality. In the proof, equation (2.3) drops a nonnegative term, and the passage from (2.6) to the final formula lower-bounds a residual `Delta_2`, producing `U10,U11`. Hence the balanced point coefficient `0` is a coefficient in a one-sided lower-bound certificate.

Removing `log d` does not turn that certificate into an arithmetic-function identity. To use the artificial common-gated zero to cancel (8), one would still have to substitute/multiply a one-sided Chen/Wu inequality inside Route006's signed fixed-target functional. That operation is invalid for exactly the reason isolated by G70.

Li 2026 does not provide the missing identity either. In equation (26), `S11` is switched to a new set `A'`; equations (27)--(28) then Buchstab-expand and estimate the **switched prime-side variable**. The new primes are not extra factors of the original complement `m` or of `d=p1p2`, and `S11` is estimated separately rather than retaining the `U1/U2/U3/U7` zero.

---

## 6. Required support checks

### `p1<p2` order

On the Route006 squarefree support the primes are distinct. The `U7` residual sieve forces `p1,p2` to be the two smallest factors in the canonical cell, so the pair is unique. No equality boundary can create an extra multiplicity.

### `alpha` threshold

The attempted transport applies only when

\[
p_1p_2>\alpha.
\]

The artificial common gate respects this, but the actual Route006 prefix has its nonzero jump exactly at `D=p1p2`.

### Dyadic `H`

For canonical `Omega=3`, `H\asymp p3`. Since

\[
p_1p_2>\alpha,\qquad p_1<p_2<p_3,
\]

we have `p2>sqrt(alpha)` and therefore

\[
H\gg N^{1/4}(\log N)^{-L/2}.
\tag{10}
\]

So `log H` is a fixed positive fraction of `log N`, safely inside the Huang--Li zero-free-region range used for the block mean.

### Reflected-prime weight

`Lambda(N-m)` is a common positive factor on the physical point. It preserves a genuine pointwise zero, but cannot create the missing Route006 compensators.

### Centered mean

The Route006 mean term has no condition `k|m`, hence no pointwise complementary divisor `d=m/k` and no ordered `p1p2` gate. Therefore there is **no exact centered cutoff-by-cutoff Wu identity**.

However, Route011/G57 already show that for the range (10) the whole unpartitioned dyadic mean is

\[
M_H=O_A(N/\log^A N)
\]

for every fixed `A`. Thus one may remove the global mean before factorizing the physical block. Centering is not the first obstruction; the physical equality already fails.

### G70 reciprocal pairing

When the residual `p3>alpha`, the exact Route006 complement swap pairs `(d,k)` and `(k,d)` and changes the `P1` coefficient to

\[
\log(k/d).
\]

This remains a real gain. But the swapped term lies in block `H'\asymp d`, not generally the original `H\asymp k`. Fixed-H Abel summation therefore does not inherit it unless reciprocal blocks are paired before absolute values. This is a different mechanism from a Wu cutoff zero.

---

## 7. A direct divisor-prefix sanity check

Even after all H-blocks are recombined, the true high-divisor prefix is not the Wu zero. For squarefree

\[
m=q_1q_2q_3
\]

define

\[
A_D(m)=-\sum_{d\mid m,\ \alpha<d\le D}\mu(d).
\]

For the exact finite example

\[
(q_1,q_2,q_3)=(11,13,101),\qquad \alpha=100,
\]

the high divisors are

`101,143,1111,1313,14443`

and the successive `-mu(d)` prefixes are

`1,0,-1,-2,-1`.

So neither the local nor the completed high-divisor prefix has the cutoff-uniform Wu zero. This is consistent with Routes018/052: full shell recombination tends toward the localized prime detector and eventually the Goldbach convolution, not toward the Chen/Wu certificate.

---

## 8. Conditional `Omega=4` remainder

Suppose, contrary to the obstruction above, that a future theorem supplies a **genuine** Route006 cutoff identity annihilating the canonical `Omega=3` physical branch before Abel. Then the next canonical ordered root-adjacent `Omega=4` sector is already controlled by Route035, as independently audited in G57.

For one root dyadic `H` block,

\[
\boxed{
|P_{H,\mathrm{can},\Omega=4}|
\ll_L
\frac{N(\log\log N)^5}{(\log N)^3}
+N^{3/4+o(1)}+N^{1/2+o(1)}
=o(N/\log^2N).
}
\tag{11}
\]

This bound already includes the Route006 `log d` coefficient. Summing the `O_L(loglog N)` root-adjacent H blocks gives at worst

\[
O_L\!\left(\frac{N(\log\log N)^6}{(\log N)^3}\right)
+N^{3/4+o(1)},
\]

still `o(N/log^2 N)`.

So the canonical `Omega=4` remainder is not what kills G76. The failure is earlier: there is no exact Wu-to-Route006 unweighted prefix identity on which Abel can act.

---

## 9. Parent-facing verdict

| Claim | G76 verdict |
|---|---|
| Exact Abel formula for the Route006 `log d` weight | **proved** |
| Abel preserves a prefix that is zero for every `D` | **proved** |
| Common-gated pointwise Wu `Omega=3` coefficient stays zero for every `D` | **proved, but artificial** |
| That common-gated family is the actual Route006 divisor prefix | **refuted** |
| Natural/source-syntactic Wu cutoff stays zero through all boundary crossings | **refuted** |
| Fixed-H Route006 canonical `Omega=3` unweighted prefix terminates at zero | **refuted** |
| Abel avoids the external `log d` loss in the real block | **refuted; boundary restores `Theta(log N)`** |
| `p1<p2`, squarefree ordering, or reflected `Lambda` breaks a genuine zero | **no** |
| Centered mean is the first failure | **no; global root-block mean is negligible** |
| G70 reciprocal `P1` finite-difference gain remains valid | **yes, but generally cross-block** |
| Li switching supplies the needed same-complement prefix identity | **no** |
| Conditional canonical `Omega=4` remainder | **`o(N/log^2N)` by Route035/G57** |
| Goldbach conjecture | **open** |

## Bottom line

**The Abel idea fails for a precise reason: it can preserve a zero, but the only cutoff-uniform Wu zero available is not the Route006 prefix.** In the real fixed-H physical sum the canonical `Omega=3` point leaves a nonzero unweighted prefix jump at `d=p1p2`; partial summation then places the missing derivative logarithm into the endpoint term and recreates the `N/log N` branch. The one-sided nature of Wu's certificate prevents replacing that prefix by the artificial zero. Consequently G76 does not close Route006, although it sharpens the obstruction and confirms that the canonical `Omega=4` remainder would already be negligible if the missing exact transport were ever found.
