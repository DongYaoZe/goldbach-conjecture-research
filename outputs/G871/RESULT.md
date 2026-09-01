# G871 RESULT — fixed-modulus centered semiprime variance: exact diagonal saturation and theorem gap

Date: 2026-09-01
Logical session: `s_ecc1db8a7540f9c02044a5df`
Durable child: `goldbach-g871-260901`

## Verdict

\[
\boxed{\textbf{SHARP DIAGONAL-SATURATION / FIXED-MODULUS THEOREM-GAP CERTIFICATE; M2 NOT CLOSED.}}
\]

Starting from the frozen G828 reduction, the hard fixed-modulus arithmetic target is

\[
V_d=
\sum_{r\in(\mathbb Z/d\mathbb Z)^\times}
\left|F_d(r)-\frac{T_d}{\phi(d)}\right|^2
=
\frac1{\phi(d)}\sum_{\chi\ne\chi_0\ (d)}
|P_1(\chi)P_2(\chi)|^2,
\tag{0.1}
\]

where

\[
F_d(r)=\sum_{p_1p_2\equiv r\ (d)}b_1(p_1)b_2(p_2),
\qquad
P_i(\chi)=\sum_{p\asymp P}b_i(p)\chi(p),
\qquad
P^2=dH,
\tag{0.2}
\]

on the hard M2 range

\[
P=d^{\beta+o(1)},\qquad
\frac47<\beta<\frac7{12},\qquad
H=d^{2\beta-1+o(1)}.
\tag{0.3}
\]

G871 does **not** prove the desired uniform estimate

\[
V_d\ll P^2(\log N)^{-B}
\tag{0.4}
\]

for every hard squarefree `d`. Instead it proves two exact structural facts that sharply locate what such a theorem can and cannot be.

### First: there is an exact diagonal-covariance lower floor

For every hard `d` with the prime support shorter than one residue period (in particular `2P<d`, automatic asymptotically on the M2 strip), put

\[
M_i=\sum_p b_i(p),
\qquad
S_{12}=\sum_p b_1(p)\overline{b_2(p)}.
\tag{0.5}
\]

Then

\[
\boxed{
V_d\ge
\frac{\phi(d)}{\phi(d)-1}
\left|S_{12}-\frac{M_1\overline{M_2}}{\phi(d)}\right|^2.
}
\tag{0.6}
\]

This follows only from exact character orthogonality and Cauchy; no external theorem and no positivity before centering are used.

For a symmetric ordinary smooth prime cell `b_1=b_2=b` of bounded size and nondegenerate support,

\[
S_{12}=\sum_p|b(p)|^2\asymp \frac P{\log P},
\qquad
M_1=M_2\asymp\frac P{\log P},
\tag{0.7}
\]

while `P/d=o(1)`. Hence

\[
\boxed{V_d\gg \frac{P^2}{(\log P)^2}.}
\tag{0.8}
\]

Thus a theorem uniform over the physical smooth-prime localizer class cannot have arbitrary logarithmic saving. In the natural unweighted/normalized-prime convention,

\[
\boxed{B>2\ \text{is impossible on overlapping symmetric cells}.}
\tag{0.9}
\]

The exponent `2` is the genuine diagonal saturation floor, not an artifact of a large-sieve proof.

### Second: reaching even the admissible range `0<B<=2` requires a prime-restricted ACZ-type asymptotic, not an unsigned energy bound

Let

\[
c_n=\sum_{p_1p_2=n}b_1(p_1)b_2(p_2).
\tag{0.10}
\]

Exact residue grouping gives

\[
E_d:=\sum_r|F_d(r)|^2
=
\sum_{n_1\equiv n_2\ (d)}c_{n_1}\overline{c_{n_2}},
\qquad
\boxed{V_d=E_d-\frac{|T_d|^2}{\phi(d)}}.
\tag{0.11}
\]

Since the product support has length `P^2=dH`, write

\[
E_d=C_0+\sum_{0<|k|\ll H}C_k,
\qquad
C_k=\sum_n c_{n+kd}\overline{c_n}.
\tag{0.12}
\]

The literal diagonal satisfies

\[
C_0=\sum_n|c_n|^2\ll \frac{P^2}{(\log P)^2}
\tag{0.13}
\]

for the frozen physical normalized smooth-prime class (bounded ordered semiprime multiplicity). But the principal term in (0.11) has power scale

\[
\frac{|T_d|^2}{\phi(d)}\asymp
\frac{P^4}{d(\log P)^4}
=
\frac{P^2H}{(\log P)^4}
\tag{0.14}
\]

for ordinary prime-indicator normalization. It is polynomially larger than (0.13).

Therefore the `O(H)` nonzero shifts in (0.12) must collectively reconstruct the principal term before the centered remainder can fall to diagonal scale. To obtain (0.4), one needs schematically

\[
\sum_{0<|k|\ll H}C_k
=
\frac{|T_d|^2}{\phi(d)}-C_0
+O\!\left(P^2L^{-B}\right),
\tag{0.15}
\]

which asks for relative precision

\[
\boxed{
O\!\left(\frac{L^{4-B}}{H}\right)
}
\tag{0.16}
\]

against the off-diagonal principal scale (with the displayed log power specialized to unit prime-indicator normalization). Because `H=d^{1/7+o(1)}` to `d^{1/6+o(1)}`, this is a **fixed-power relative precision**, not a routine logarithmic refinement.

Consequently any argument that first upper-bounds `C_k` individually, or replaces (0.11) by an uncentered positive fourth moment, loses exactly the arithmetic mechanism needed to cancel the large principal term. This is the fixed-modulus form of the saturation warning requested by G871.

The surviving sharp theorem target is therefore:

\[
\boxed{
\sum_{p_1p_2\equiv p_1'p_2'\ (d)}
 b_1(p_1)b_2(p_2)
 \overline{b_1(p_1')b_2(p_2')}
=
\frac{|T_d|^2}{\phi(d)}
+O\!\left(P^2L^{-B}\right),
}
\tag{0.17}
\]

uniformly for **each** hard squarefree `d` and the actual smooth prime weights. This is a prime-restricted, fixed-modulus analogue of the Ayyad--Cochrane--Zheng interval-energy theorem. No audited current theorem supplies (0.17) in the M2 prime range.

A useful exact adversarial diagnostic is also immediate from (0.1): for every nonprincipal character

\[
\boxed{
V_d\ge \frac{|P_1(\chi)P_2(\chi)|^2}{\phi(d)}.
}
\tag{0.18}
\]

Thus a single character on which both prime sums have near-full mass would force the much larger scale `P^2H/log^4 P`. G871 does **not** assert that such a character exists; (0.18) merely shows why a uniform fixed-`d` theorem must control simultaneous prime-character bias, including imprimitive characters for composite squarefree `d`.

No target averaging over `N` or over `d` is used positively. Binary Goldbach remains **OPEN**.

---

## 1. Dependency gate and chronology

The dispatch rule singled out G824 and G830 because both were unfinished when G871 was assigned.

At G871's dependency gate on 2026-09-01:

- G828 was frozen/hash-valid with SHA-256 `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9`;
- G518 was frozen/hash-valid with SHA-256 `afa23892a58a1f3564aba62e181463fb923769eb2c41f0492b62183188d572cd`;
- G679 was frozen/hash-valid with SHA-256 `db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3`;
- G824 had become frozen/hash-valid with SHA-256 `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`, so the dispatch rule permitted its later comparison use;
- G830 had a `RESULT.md` but no `RESULT.sha256`, so it remained provisional and is **not used positively** anywhere in G871.

G828 is the only structural dependency needed for the definition (0.1). G679 supplies the already-frozen physical semiprime coefficient `l^2` scale. G824 is used only as a transverse comparison in Section 7.

---

## 2. Exact centered energy before any new positivity

Extend `F_d` by zero to nonunits. Since all hard-cell prime factors are units modulo `d`,

\[
E_d:=\sum_{r\bmod d}^{*}|F_d(r)|^2
=\sum_{p_1,p_2,p_1',p_2'}
 b_1(p_1)b_2(p_2)
 \overline{b_1(p_1')b_2(p_2')}
 1_{p_1p_2\equiv p_1'p_2'\ (d)}.
\tag{2.1}
\]

Expanding the square in G828's exact centered definition and using

\[
\sum_r^{*}F_d(r)=T_d
\tag{2.2}
\]

gives exactly

\[
V_d=E_d-\frac{|T_d|^2}{\phi(d)}.
\tag{2.3}
\]

This identity must be preserved. It is incorrect for the present purpose to declare the equality `p_1p_2=p_1'p_2'` a positive lower bound for `V_d` term-by-term, because (2.3) contains a larger principal subtraction and the nonzero congruence shifts participate in that cancellation.

Introduce the integer semiprime coefficient (0.10). Then (2.1) becomes

\[
E_d=
\sum_{k\in\mathbb Z}
\sum_n c_{n+kd}\overline{c_n},
\tag{2.4}
\]

where only `|k|\ll P^2/d=H` occur. Equation (2.4), together with the subtraction in (2.3), is the correct additive-correlation coordinate.

**Classification:** proved exact algebra from frozen G828 definitions.

---

## 3. Exact cross-diagonal lower bound

The lower floor can be extracted without illegally separating the four-prime congruence.

Assume the prime supports lie inside an interval of diameter `<d`, true asymptotically since `P=d^{\beta+o(1)}` with `beta<1`. Define

\[
M_i=\sum_p b_i(p),
\qquad
S_{12}=\sum_p b_1(p)\overline{b_2(p)}.
\tag{3.1}
\]

For all characters modulo `d`, exact orthogonality gives

\[
\frac1{\phi(d)}
\sum_{\chi\bmod d}P_1(\chi)\overline{P_2(\chi)}
=S_{12},
\tag{3.2}
\]

because two supported primes congruent modulo `d` are equal. Removing the principal character,

\[
\sum_{\chi\ne\chi_0}
P_1(\chi)\overline{P_2(\chi)}
=
\phi(d)S_{12}-M_1\overline{M_2}.
\tag{3.3}
\]

Now apply Cauchy **only after the exact nonprincipal centering has been performed**:

\[
\left|
\sum_{\chi\ne\chi_0}
P_1(\chi)\overline{P_2(\chi)}
\right|^2
\le
(\phi(d)-1)
\sum_{\chi\ne\chi_0}|P_1(\chi)P_2(\chi)|^2.
\tag{3.4}
\]

Divide by `phi(d)(phi(d)-1)` and use (0.1). This proves (0.6).

For `b_1=b_2=b`, (0.6) specializes to

\[
V_d\ge
\frac{\phi(d)}{\phi(d)-1}
\left(
\sum_p|b(p)|^2-rac{|\sum_pb(p)|^2}{\phi(d)}
\right)^2.
\tag{3.5}
\]

On a nondegenerate bounded smooth prime cell,

\[
\sum_p|b(p)|^2\asymp P/\log P,
\qquad
|\sum_pb(p)|\ll P/\log P,
\qquad
P/d=o(1),
\tag{3.6}
\]

so (0.8) follows.

For unequal cells with little or no common prime support, (0.6) can be small; G871 does **not** claim a universal lower bound `P^2/log^2 P` for every possible complex separated tensor. The proved statement is the exact cross-diagonal floor (0.6). Its symmetric/overlapping specialization is enough to show the natural saturation scale and to forbid a uniform `B>2` theorem over a class containing such cells.

**Classification:** new proved lemma.

---

## 4. Why the principal term forces fixed-power relative precision

For ordinary unit prime weights, the total two-prime mass has size

\[
T_d\asymp \frac{P^2}{(\log P)^2}.
\tag{4.1}
\]

Therefore

\[
\frac{|T_d|^2}{\phi(d)}
\asymp
\frac{P^4}{d(\log P)^4}
=
\frac{P^2H}{(\log P)^4}.
\tag{4.2}
\]

By contrast, unique factorization gives the literal equality-diagonal scale

\[
C_0=\sum_n|c_n|^2\ll \frac{P^2}{(\log P)^2}.
\tag{4.3}
\]

Thus the large main term in (4.2) is not supplied by the literal diagonal. It is reconstructed by the roughly `H` nonzero shifts `n_1-n_2=kd` in (2.4). The centered theorem is precisely an asymptotic statement for their aggregate.

If the desired error is `P^2L^{-B}`, its ratio to the principal scale is

\[
\frac{P^2L^{-B}}{P^2H L^{-4}}
=
\frac{L^{4-B}}H.
\tag{4.4}
\]

Since

\[
H=d^{2\beta-1+o(1)},
\qquad
\frac17<2\beta-1<\frac16,
\tag{4.5}
\]

no fixed power of `log` can replace the missing relative precision.

This explains why the following standard maneuvers are structurally insufficient by themselves:

1. bound every shifted correlation `C_k` absolutely and sum `O(H)` shifts;
2. apply a fixed-modulus positive large sieve to the semiprime sequence of length `P^2=dH`;
3. use independent positive fourth moments for the two prime factors before exploiting their same-character covariance.

All three discard the exact subtraction in (2.3) before the principal-scale off-diagonal has been matched.

**Classification:** proved scale obstruction, not a lower bound on the true `V_d` beyond Section 3.

---

## 5. A single-character obstruction criterion

Because every summand in the character representation (0.1) is nonnegative, for every `chi != chi_0`,

\[
V_d\ge \phi(d)^{-1}|P_1(\chi)P_2(\chi)|^2.
\tag{5.1}
\]

Hence (0.4) implies the necessary uniform bound

\[
|P_1(\chi)P_2(\chi)|
\ll
P\,d^{1/2}L^{-B/2}.
\tag{5.2}
\]

If one hypothetical character had

\[
|P_i(\chi)|\asymp P/\log P
\tag{5.3}
\]

for both prime packets, then

\[
V_d\gg
\frac{P^4}{d(\log P)^4}
=
\frac{P^2H}{(\log P)^4},
\tag{5.4}
\]

which violates `P^2L^{-B}` for every fixed `B` once `H` is a fixed power. This is an exact **criterion**, not an existence assertion. No Siegel-zero or exceptional-character existence claim is made.

For composite squarefree `d`, the sum (0.1) includes imprimitive characters. A uniform theorem must therefore control those inherited conductor slices as well; proving only a prime-modulus primitive-character statement would not establish G871's every-hard-`d` target.

---

## 6. Primary literature comparison

No external theorem is needed for the proved lower bound or obstruction above. The following primary sources were audited only to test whether the remaining upper bound (0.17) is already available.

### 6.1 Ayyad--Cochrane--Zheng: the dense-interval analogue works

A. Ayyad, T. Cochrane and Z. Zheng, *The Congruence x1 x2 = x3 x4 (mod p), the Equation x1 x2 = x3 x4, and Mean Values of Character Sums*, J. Number Theory 59 (1996), 398--413, DOI `10.1006/jnth.1996.0105`.

For intervals of length `B` modulo a prime `p`, their theorem gives a fourth nonprincipal character moment of diagonal order up to logarithms,

\[
\frac1{p-1}\sum_{\chi\ne\chi_0}
\left|\sum_{x=a+1}^{a+B}\chi(x)\right|^4
\ll B^2\log^2p.
\tag{6.1}
\]

This is exactly the kind of fixed-modulus centered multiplicative-energy theorem one would like after replacing dense intervals by primes. But its coefficient set is an interval, not the prime subset; it cannot be imported as (0.17).

Current publisher record was checked on 2026-09-01; no correction/withdrawal affecting this theorem was found.

### 6.2 Friedlander--Kurlberg--Shparlinski: prime products, but averaged moduli

J. B. Friedlander, P. Kurlberg and I. E. Shparlinski, *Products in Residue Classes*, Math. Res. Lett. 15 (2008), 1133--1147.

Their Theorem 1 gives, for the variance `P(x,m)` of products of two primes over reduced residue classes, the averaged bounds

\[
R(x,M)\ll x^4(\log x)^{-A}+Mx^2
\tag{6.2}
\]

for general moduli and

\[
R_\pi(x,M)
\ll
\bigl(M^{-1}x^4+Mx^2\bigr)(\log x)^{-2}
\tag{6.3}
\]

when the modulus average is restricted to primes.

At `x=P`, `M\asymp d\asymp Q`, `P^2=QH`, the `MP^2` term is the natural diagonal power scale in the **sum over moduli**. Dividing heuristically by the number `~Q/log Q` of prime moduli shows why one negative log at an average prime modulus is plausible. But G871 requires every fixed adversarial hard `d`; (6.3) is therefore only an inadmissible average-`d` comparison, never a positive substitute.

The general-modulus average (6.2) also contains a first term `P^4L^{-A}=QP^2H L^{-A}` at the summed scale; fixed logarithmic `A` cannot uniformly replace the polynomial `H` in a pointwise extraction.

The current International Press primary PDF was checked on 2026-09-01; no correction/withdrawal affecting Theorem 1 was found.

### 6.3 Shparlinski fixed-modulus product energy: unsigned bound loses `H`

I. E. Shparlinski, *On short products of primes in arithmetic progressions* (primary source cached in the project), Lemma 5.1 proves that the number of prime quadruples with

\[
p_1p_2\equiv q_1q_2\pmod m,
\qquad p_i,q_i\le x,
\tag{6.4}
\]

is at most

\[
x^{2+o(1)}\left(\frac{x^2}{m}+1\right).
\tag{6.5}
\]

At `x=P`, `m=d`, this is

\[
P^{2+o(1)}(H+1),
\tag{6.6}
\]

which has exactly the ambient `H` loss. It is an unsigned energy upper bound and does not retain the principal subtraction in (2.3), so it does not establish (0.17).

This source is used only as a no-match comparison.

---

## 7. Relation to the now-frozen G824 route

G824 was unfinished when G871 was dispatched, but had become hash-valid before the G871 dependency gate. Its exact joint `h x p1 x p2` Bettin--Chandee insertion is therefore eligible as frozen comparison evidence.

G824 shows that retaining `h,p1,p2` jointly can recover a substantial part of the material loss, but the literal top `E\asymp1` collar remains power-supercritical; its best BC branch still carries the excess `Q^{4\eta/5-1/20}` on the M2 strip. This is transverse to G871: it neither proves nor refutes the fixed-`d` variance theorem (0.17), but confirms that the missing gain is not already supplied by the current direct trilinear route.

G830 remained unfrozen at the dependency gate and is not used.

---

## 8. What is now proved about the logarithmic target

The situation is sharper than the G828 statement “prove diagonal-scale variance”.

1. **Exact lower floor on overlapping cells.** Equation (0.6) is unconditional. For symmetric physical prime cells it gives `V_d >> P^2/log^2 P`.
2. **Consequent ceiling on `B`.** A uniform theorem across such cells cannot have `B>2` under the ordinary bounded-prime-weight normalization.
3. **`0<B<=2` remains mathematically possible.** The lower bound does not rule it out, and the finite diagnostics are consistent with `B=2` scale.
4. **But it requires an asymptotic, not a bound.** The `O(H)` shifted product correlations must reproduce the principal term to relative error `L^{4-B}/H`.
5. **Known interval technology has the right shape but wrong support.** ACZ achieves the dense-interval analogue.
6. **Known prime technology has the right support but wrong quantifier.** FKS obtains strong variance only after averaging moduli.
7. **Known fixed-modulus unsigned energy loses the full `H`.** It cannot exploit centering.

Accordingly the most precise successor statement is:

> **Fixed-modulus prime-ACZ theorem.** For every hard squarefree `d`, `P=d^{\beta+o(1)}`, `4/7<beta<7/12`, and every legal physical smooth prime pair `b_1,b_2`, prove (0.17) for some fixed `0<B<=2`, uniformly through the inherited unit/lift masks; or construct an explicit hard-modulus/character family violating it.

A theorem only for almost all moduli, prime moduli, averaged targets, or a positive uncentered moment is not enough.

---

## 9. Finite diagnostics

`CHECKER.py` verifies, on small prime moduli and unweighted dyadic prime cells:

- exact identity `V_d=E_d-|T_d|^2/phi(d)`;
- exact shift decomposition `E_d=sum_k C_k`;
- the cross/symmetric Cauchy lower floor;
- the M2 exponent identities `H=d^(2 beta-1)`, with endpoint exponents `1/7` and `1/6`;
- the ambient semiprime-energy loss factor `P^2/d=H`.

A diagnostic sample near the lower M2 edge gave `V_d/(P^2/log^2 P)` between about `1.2` and `1.7` for the tested prime moduli. This is evidence only, not an asymptotic theorem.

---

## 10. Claim classification

| Claim | G871 status |
|---|---|
| G828 exact definition/character form of `V_d` | frozen/hash-valid input |
| `V_d=E_d-|T_d|^2/phi(d)` | **proved exact lemma** |
| shift decomposition with `O(H)` shifts | **proved exact lemma** |
| cross-diagonal lower bound (0.6) | **NEW PROVED LEMMA** |
| symmetric prime-cell floor `V_d >> P^2/log^2 P` | **proved under stated nondegenerate bounded smooth-weight hypotheses** |
| uniform `B>2` theorem for a class containing such cells | **REFUTED by the lower floor** |
| fixed-modulus `0<B<=2` upper bound for every hard squarefree `d` | **OPEN** |
| ACZ interval fourth moment attaches directly to primes | **NO / support mismatch** |
| FKS averaged prime-modulus variance substitutes for fixed `d` | **NO / quantifier mismatch** |
| unsigned fixed-modulus product energy proves centered variance | **NO / loses `H`** |
| one highly biased nonprincipal character would obstruct the target | **proved conditional criterion; existence not asserted** |
| G830 used positively | **NO — unfrozen at dependency gate** |
| M2 closed | **NO** |
| binary Goldbach proved | **NO — remains OPEN** |

---

## 11. Bottom line

G871 turns the G828 scalar target into a sharply calibrated theorem interface.

The desired variance is not allowed to be arbitrarily small: on overlapping symmetric prime cells its true floor is already

\[
P^2/\log^2P.
\]

At the same time, proving even a single admissible negative logarithm uniformly at every hard squarefree modulus requires the nonzero product-difference shifts to reproduce a principal term larger than that floor by a factor roughly `H/log^2 P`, with fixed-power relative accuracy. Existing fixed-modulus unsigned energy estimates lose that factor; existing strong prime-product variance estimates average the modulus; the dense-interval ACZ theorem has the right fixed-modulus architecture but the wrong coefficient set.

Therefore G871 supplies a **precise diagonal-saturation obstruction and exact successor theorem**, but not the missing upper bound.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]
