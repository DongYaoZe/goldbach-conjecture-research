# G899 RESULT — two-stage switching refinement of the bad-semiprime count

Date: 2026-09-01  
Target: one fixed adversarial sufficiently large even integer `N` throughout.  
Verdict: **PROVED NO-GO for the direct branchwise two-stage Buchstab/Chen–Bado refinement under current (indeed substantially stronger-than-current) distribution strength.**  
Goldbach status: **OPEN**.

## Executive conclusion

Start from the repaired Bado bad-semiprime architecture, whose hostile-audited local coefficient is

\[
\frac4L-\Delta(L),
\qquad
\Delta(L)=4\int_{\sigma(L)}^{19/96}
\frac{h(\vartheta(s)/s-1)-h(L/s-1)}{s^2}\,ds,
\]

with

\[
\sigma(L)=\max\{1/9,2L-1\},
\]

and, after the G894 repairs, legal support

\[
\frac12\le L<\frac{29}{50}.
\]

The corresponding frozen coefficient crossing remains

\[
1.7510558011<a_*<1.7510558012.
\]

G899 asks whether a second switched correction can push the restricted exponent below `1.751` while retaining one-count and sign chronology.

The answer for the direct two-stage branchwise construction is **no**.  The exact physical second Buchstab split is legal and disjoint, but independently lower-sieving its two positive branches cannot improve the first-stage lower bound.  In fact G899 proves this after granting the second branch an unrealistically strong total distribution level

\[
\boxed{R_2=\frac23,}
\]

which is stronger than the fixed-`N` Lichtman/Bado input actually available.  Even in that optimistic envelope the switched lower main term is strictly decreasing as the second switching cutoff is moved away from the first Buchstab prime.  The optimum is the degenerate choice in which the second layer is empty.

Therefore

\[
\boxed{\Delta_2^{\rm direct}=0}
\]

for this whole branchwise mechanism.  The existing threshold `a_*` is not lowered.

A theorem genuinely beating `1.751` must therefore do something qualitatively different: couple the first and second physical branches before positivity, or use a double-sieve/weighted-switching inequality whose main term is not the sum of independent lower-sieve bounds.  It may not borrow a favorable sign from Runbo Li's already-scalar `1.9728` theorem.

---

## 1. Evidence gate

The task packet has no STRICT BLIND fence.  The following frozen/hash-valid project inputs were used:

```text
G851 RESULT.md
3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988

G856 RESULT.md
a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5

G894 RESULT.md
17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f
```

All three were re-hashed during G899 and were read-only with matching `RESULT.sha256` sidecars.

G894 is controlling for the support statement.  It classifies G856 as `REPAIR`, not `FAIL`: two endpoint/quantifier details must be inserted, but the legal support

\[
L<29/50
\]

and the root bracket near `1.7510558011` survive unchanged.

Primary/current external sources positively used:

1. Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.  Preserved source archive SHA-256:
   `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.
   G899 re-read the primary statement of Proposition 5.2 (well-factorable convolution estimate), Proposition 3.2, Definition 1.3, and the source anatomy framework through the preserved primary text/source.
2. Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, *Mathematical Reports* 28(78), 1–2 (2026), 39–61, DOI `10.59277/mrar.2026.28.78.1.2.39`, Theorem 1.1.  Preserved published PDF SHA-256:
   `bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

A fresh 2026-09-01 status search found the Lichtman arXiv record live and the Li paper as a published journal article; no correction, retraction, or withdrawal affecting the theorem statements used here surfaced.  This is a status check, not a claim that no future correction can exist.

The recent Bado manuscript is not imported as an established theorem here; G899 uses the already reconstructed and hostile-audited project theorem chain instead.

---

## 2. Fixed-`N` physical bad branch and one-count

For `1<a<2`, orient every physical bad semiprime complement uniquely as

\[
N-p=rq,
\qquad r\le q,
\]

with `p,r,q` prime and

\[
r>q^{a-1}.
\]

The smaller prime determines one exponent block

\[
r\asymp N^\rho,
\qquad L=1-\rho.
\]

Inside a fixed physical `(r,q)` block, write the terminal primality sieve in the standard form

\[
S_{\rm term}=S_{\rm init}-\sum_{\ell}S_{\ell}(\ell),
\tag{2.1}
\]

where `ell` is the first eligible sieve prime.  Every `S_ell(ell)` is a nonnegative physical count and every surviving object has a unique first `ell`.

For a second cutoff `Z>=ell`, Buchstab gives the exact identity

\[
\boxed{
S_\ell(\ell)
=
S_\ell(Z)
+
\sum_{\ell\le p<Z}S_{\ell p}(p).
}
\tag{2.2}
\]

The second prime `p` is the next eligible prime after `ell`: the inner condition in `S_{ell p}(p)` excludes every smaller eligible divisor.  Consequently the branches in (2.2) are disjoint physical branches, and `(ell,p)` is ordered canonically.  There is no factor two.

Substitution into (2.1) gives

\[
S_{\rm term}
=
S_{\rm init}
-
\sum_\ell S_\ell(Z)
-
\sum_\ell\sum_{\ell\le p<Z}S_{\ell p}(p).
\tag{2.3}
\]

Both second-stage branches retain the original outer **minus** sign.  Thus a lower bound for either positive branch would be favorable for the bad-count upper bound.  No sign manipulation is needed.

This establishes the exact algebraic and one-count part of the requested two-stage construction.

---

## 3. Sign firewall

The chronology is:

1. form the physical disjoint decomposition (2.2) while all counts are nonnegative;
2. apply lower-sieve inequalities to positive physical branches;
3. carry modified-sieve / Heath–Brown / Möbius signs algebraically inside theorem-facing discrepancy sums;
4. once an absolute discrepancy norm is applied, every such internal sign is dead;
5. never use a dead sign later as a negative main contribution.

No spectral root-number or `kappa` sign crosses the Lichtman theorem boundary into the physical main term.

Runbo Li's published theorem is imported only as the scalar fixed-target lower bound

\[
D_{1,2}(N)
\ge
1.9728\,C(N)\frac{N}{(\log N)^2}.
\tag{3.1}
\]

Li's internal Chen switching, double sieve, and weighted-sieve signs are therefore behind a hard theorem boundary.  Combining one of those internal negative terms with the outer minus sign in (2.3) would be sign reuse after positivity/theorem compression and is forbidden.  G899 does not do so.

---

## 4. First-stage lower-sieve main in the active second-switch region

Let

\[
\ell\asymp X^s,
\qquad s\ge\frac19,
\]

where `X=N^{1+o(1)}` is the local analytic scale.  The first-stage repaired anatomy level is `vartheta(s)`.  Put

\[
D_1=\vartheta(s)-s.
\]

The explicit linear lower-sieve function used by the repaired Bado coefficient is

\[
h(u)=\frac{\log(u-1)}u,
\qquad 2<u\le4.
\]

After removing the common positive local density factor, a positive branch sifted at exponent `z` with remaining level `D` has lower main proportional to

\[
\mathcal L(D,z)
=
\frac4D\log\left(\frac Dz-1\right),
\qquad 2<\frac Dz\le4,
\tag{4.1}
\]

and the lower main is zero once `D/z<=2`.

At the original cutoff `z=s`, this is precisely the local main underlying the `h(vartheta(s)/s-1)` term of `Delta(L)`.

---

## 5. An intentionally overpowered second-stage envelope

To rule out the direct branchwise strategy without depending on a delicate allocation of `ell`, `p`, and the well-factorable modulus among Lichtman's source factors, G899 grants the second branch much more than the current proof provides.

Assume every branch `S_{ell p}(p)` is allowed a total modulus level

\[
\boxed{R_2=\frac23.}
\tag{5.1}
\]

No claim is made that current fixed-`N` sources prove (5.1); it is an **optimistic strengthening** used for a no-go argument.  If the two-stage strategy cannot improve even under (5.1), it cannot improve by merely inserting the weaker current branchwise distribution theorems.

Write

\[
p\asymp X^t,
\qquad t\ge s,
\]

and set the remaining second-stage sieve level

\[
D_2=\frac23-s-t.
\tag{5.2}
\]

A nonzero lower-sieve main requires

\[
\frac{D_2}{t}>2,
\]

hence

\[
s+3t<\frac23.
\tag{5.3}
\]

Because `t>=s`, (5.3) forces

\[
s<\frac16.
\tag{5.4}
\]

On `1/9<=s<1/6`, the active first branch of the repaired anatomy function is exactly

\[
\vartheta(s)=\frac{1+s}{2},
\]

so

\[
D_1=\frac{1-s}{2}.
\tag{5.5}
\]

Moreover, throughout the second-active region,

\[
2<\frac{D_2}{t}\le4.
\tag{5.6}
\]

Indeed the maximum occurs at the smallest possible `s=t=1/9`:

\[
\frac{D_2}{t}
\le
\frac{2/3-2/9}{1/9}=4.
\]

Thus the explicit formula (4.1) is valid everywhere that the optimistic second layer has a nonzero lower main.

---

## 6. Exact derivative no-go

Fix `s`.  Let the second switching cutoff be `Z=X^z`, `z>=s`.  On the interval where the optimistic second branch remains active, the normalized two-stage lower main is

\[
\mathcal B_s(z)
=
\frac4{D_1}
\log\left(\frac{D_1}{z}-1\right)
+
\int_s^z
\frac4{tD_2(s,t)}
\log\left(\frac{D_2(s,t)}t-1\right)dt,
\tag{6.1}
\]

where

\[
D_2(s,t)=\frac23-s-t.
\]

The first term lower-sieves `S_ell(Z)`; the integral lower-sieves the disjoint positive `S_{ell p}(p)` branches.  The common outer prime-density factor `ds/s` is positive and irrelevant to the sign comparison.

Differentiate (6.1):

\[
\mathcal B_s'(z)
=
\frac4z
\left[
\frac{\log(D_2/z-1)}{D_2}
-
\frac1{D_1-z}
\right].
\tag{6.2}
\]

Put

\[
u_2=\frac{D_2}{z}.
\]

By (5.6), `2<u_2<=4`, so

\[
\log(u_2-1)\le\log3.
\tag{6.3}
\]

A completely rational estimate gives

\[
\log3<\frac{11}{10},
\tag{6.4}
\]

because the degree-five Taylor lower bound for `exp(11/10)` is

\[
\sum_{k=0}^{5}\frac{(11/10)^k}{k!}
=
\frac{36015101}{12000000}>3.
\]

On the other hand, from (5.2) and (5.5),

\[
3D_2-4(D_1-z)
=
3\left(\frac23-s-z\right)
-4\left(\frac{1-s}{2}-z\right)
=z-s\ge0.
\]

Therefore

\[
\frac{D_2}{D_1-z}\ge\frac43.
\tag{6.5}
\]

Combining (6.3)–(6.5),

\[
\log(u_2-1)
<\frac{11}{10}
<\frac43
\le
\frac{D_2}{D_1-z}.
\]

Hence the bracket in (6.2) is strictly negative:

\[
\boxed{\mathcal B_s'(z)<0.}
\tag{6.6}
\]

Thus, while the second layer has any nonzero lower-sieve main, moving the second cutoff to the right strictly **decreases** the total branchwise lower bound.

There is no hidden recovery after the second branch becomes inactive.  Its active upper endpoint is

\[
z<\frac{2/3-s}{3},
\]

whereas the first term in (6.1) stays active until

\[
z<\frac{D_1}{2}=\frac{1-s}{4}.
\]

And

\[
\frac{2/3-s}{3}<\frac{1-s}{4}
\]

for every positive `s`.  So after the second integral stops growing, the first term continues decreasing; once the first lower bound becomes zero, the accumulated total is already below its value at `z=s`.

Consequently the global optimum is

\[
\boxed{z=s.}
\tag{6.7}
\]

At `z=s`, the second sum is empty and (2.2) is just the original first-stage branch.  This proves

\[
\boxed{\text{no positive second correction arises from independent branchwise lower sieving.}}
\tag{6.8}
\]

The conclusion has a fixed numerical margin (`4/3-11/10=7/30`) before any `o(1)` terms, so ordinary logarithmic partition/freezing errors cannot reverse it.

---

## 7. What exactly has been ruled out

G899 rules out the following mechanism:

1. expose a first physical Buchstab prime `ell`;
2. expose a second ordered physical prime `p` by (2.2);
3. keep the two resulting physical branches disjoint;
4. lower-sieve each positive branch independently;
5. use current source-level distribution, or even any branchwise distribution no stronger than the deliberately granted `R_2=2/3` envelope;
6. subtract the resulting lower bounds from the bad-count upper bound.

Within this architecture the best second switch is no switch at all.

This is **not** a parity theorem saying that every conceivable two-stage Chen idea is impossible.  In particular G899 does not rule out:

- a genuine Chen double-sieve inequality coupling the two branches before they are separately lower-bounded;
- a signed/weighted inequality whose main term is not a sum of nonnegative branchwise lower bounds;
- a distribution theorem for a coupled `(ell,p,d)` object that changes the main-term functional itself rather than merely increasing the level `D_2`;
- a new cross-cell estimate that retains a physical sign before any positive norm.

Those are the correct successor directions.

---

## 8. Why the Li `1.9728` theorem cannot provide the missing second sign

Runbo Li's Theorem 1.1 is already a scalar inequality for the complete physical `p+P_2` count.  Its internal weighted sieve, Chen switching principle, and double sieve are used to prove that scalar lower bound.

The G899 bad-semiprime subtraction occurs **after** that theorem boundary.  Therefore a favorable internal Li branch is not an available signed coordinate.  Reusing it in (2.3) would combine signs belonging to two proofs after one of them has already been compressed through positivity.  This violates the project sign protocol and would not be a valid deduction from Theorem 1.1.

Hence any future two-stage improvement has to be proved as a new theorem on the actual bad-semiprime physical packet, or the Li lower theorem itself has to be rebuilt in a branch-labelled form whose signs have not yet been discarded.

---

## 9. Quantitative price of reaching `a=1.751`

The no-go above leaves the current root unchanged.  It is useful to quantify the minimum new global saving any successor theorem must produce.

For the repaired coefficient

\[
K(a)=\int_{(a-1)/a}^{1/2}
\frac{4/(1-\rho)-\Delta(1-\rho)}{\rho(1-\rho)}\,d\rho,
\]

one has the exact derivative

\[
-K'(a)
=
\frac{4a-\Delta(1/a)}{a-1}.
\tag{9.1}
\]

G856/G894 give

\[
a_*>a_-:=1.7510558011.
\]

Also the repaired correction satisfies

\[
\Delta(L)\le\frac{75\log3}{19}
<\frac{165}{38},
\tag{9.2}
\]

using (6.4).  On

\[
1.751\le a\le a_-=
\frac{17510558011}{10^{10}},
\]

(9.1)–(9.2) imply the uniform rational lower bound

\[
-K'(a)
>
\frac{17440000000}{4920710421}
>3.5442.
\tag{9.3}
\]

Since

\[
a_--1.751=\frac{558011}{10^{10}},
\]

and `K(a_*)=1.9728`, monotonicity yields

\[
\boxed{
K(1.751)-1.9728
>
\frac{6402442}{32373094875}
>
1.9777\times10^{-4}.
}
\tag{9.4}
\]

Thus any theorem that certifies the literal point

\[
a=1.751
\]

must create at least the fixed global coefficient saving in (9.4), beyond the current repaired one-stage correction.  Any theorem claiming a fixed `a<1.751` needs strictly more.

`CHECKER.py` verifies the exact rational arithmetic in (6.4) and (9.3)–(9.4).  These finite computations support explicit arithmetic only; they are not evidence for Goldbach itself.

A separate high-precision numerical replay of the frozen G856 integral (diagnostic only) gives a larger actual deficit at `a=1.751`, about `5.09e-4`; G899 does **not** use that floating value as a theorem input.

---

## 10. Successor theorem target

The weakest meaningful successor is no longer “one more Buchstab layer with a better level.”  G899 proves that merely increasing the independently lower-sieved second branch all the way to level `2/3` still loses to the unswitched first branch.

A successful theorem must instead alter the functional before branchwise positivity.  One acceptable target is:

> **Branch-coupled double-sieve theorem.**  For the fixed-`N` bad-semiprime packet and the exact ordered physical states `(ell,p)`, prove a one-sided inequality coupling `S_ell(Z)` and `S_{ell p}(p)` before independent lower sieving, with no target averaging and no post-norm sign reuse, whose integrated main-term gain at `a=1.751` exceeds
> \[
> \frac{6402442}{32373094875}.
> \]

Equivalent weighted/signed formulations are acceptable if they retain the physical branch labels until the favorable sign is created.

A theorem that only replaces `R_2` by a somewhat larger ordinary distribution level is not enough; G899 has already granted `R_2=2/3` and obtained zero improvement.

---

## 11. Claim-status ledger

- **proved_lemma:** exact disjoint second Buchstab decomposition (2.2), with unique ordered `(ell,p)` physical one-count.
- **proved_lemma:** sign chronology (2.3); both second-stage branches inherit the first Buchstab minus sign without resurrecting any analytic sign.
- **proved_lemma:** optimistic-level derivative no-go (6.6) under the overpowered branchwise level `R_2=2/3`.
- **proved_lemma:** direct branchwise two-stage correction is maximized by the degenerate `Z=ell` choice, hence contributes no new saving.
- **proved_lemma:** any theorem reaching `a=1.751` needs extra global coefficient saving greater than `6402442/32373094875 > 1.9777e-4`.
- **literature:** Runbo Li's fixed-`N` published `1.9728` lower bound; Lichtman's source distribution interfaces.
- **finite_verified:** exact rational checker for the logarithmic and threshold-gap inequalities.
- **open:** a branch-coupled/double-sieve/signed theorem that changes the main-term functional and produces the required saving.
- **open:** binary Goldbach.

---

## Parent-facing conclusion

G899 successfully builds the exact two-stage physical decomposition requested, but that construction exposes a structural no-go rather than a new exponent.

The first and second Buchstab branches can be made disjoint and sign-legal.  However, once they are lower-sieved independently, the second switching parameter only worsens the lower main term.  This remains true even after granting every second branch a total distribution level `2/3`, stronger than the current fixed-target machinery.  Therefore the repaired one-stage threshold

\[
1.7510558011<a_*<1.7510558012
\]

is unchanged by the direct two-stage branchwise Chen/Bado refinement.

To beat `1.751`, the next input must be genuinely branch-coupled before positivity.  At the literal point `a=1.751`, a rigorous successor must contribute more than

\[
1.9777\times10^{-4}
\]

of new global coefficient saving; a floating replay suggests the true deficit is larger, but only the rational lower bound is promoted.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
