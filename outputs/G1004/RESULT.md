# G1004 RESULT — H4 small-prime prime-transfer commutator

Date: 2026-09-01  
Task: `G1004`  
Durable logical session: `s_30ab9be3ee0115789ed66e5a`  
LWS child: `goldbach-g1004-260901`

## Executive verdict

\[
\boxed{\textbf{REQUESTED FULL SMALL-PRIME FIXED-LOG COMMUTATOR THEOREM NOT PROVED.}}
\]

G1004 does, however, sharpen the G947/G948 frontier in three rigorous ways.

1. **Matched prime transfer preserves more of the hard H4 arithmetic than G947's general-state warning suggested.**  After the G672 target-gcd descent, the exact transfer
   \[
   T_p:(k,E,n)\longleftrightarrow(pk,E/p,n)
   \]
   keeps the reduced variables
   \[
   k_2,E_1,n_2,c_2
   \]
   fixed.  The later Route331/Route345/G681/G708/G729 variables are built from this reduced tuple.  Consequently, on a matched reduced state, the later determinant/reflection arithmetic core — including the Plancherel endpoints, `g,h,s,M`, and
   \[
   P=akgh
   \]
   in the notation where the descended `k` is G672's `k_2` — is transfer-covariant.  The fixed-master lift also has the same `q=p` on both assignments.  Thus the root/reflection arithmetic itself is **not** the intrinsic first-order prime-transfer defect.

2. **The complete prime block has an exact zero-extended commutator decomposition.**  All unmatched cell-boundary states can be included by setting the missing physical coefficient to zero.  The prime block then splits exactly into a physical coefficient-transport commutator plus the unavoidable logarithmic defect `log p`.  This preserves every physical sign until the displayed algebraic subtraction.

3. **The large part of the G948 small-prime collar is absolutely deletable.**  G948 leaves prime states
   \[
   p<\exp(D_A(\log\log N)^2).
   \]
   G1004 shows that, for every requested final precision `A`, all prime target-gcd states
   \[
   p\ge (\log N)^{B_A}
   \]
   are already arbitrary-log negligible for a sufficiently large fixed `B_A`, using only G948's reciprocal physical state envelope and the elementary number of large prime divisors of one polynomial-size fixed target.  No Mobius/Walsh/kappa/root-number sign is spent.  Hence the true prime-transfer wall may be restricted to a **polylogarithmic prime collar**.

What remains is still genuine.  In particular `p=2` can occur.  On the physical ratio coordinate

\[
z=\log(k/E),
\]

the two assignments are separated by

\[
2\log p.
\]

G609's factor/ratio cells have `O(1)` width in `z`, so even `p=2` gives a fixed non-vanishing displacement.  Smoothness or Taylor expansion therefore supplies no factor tending to zero with `N`.  After all cells are restored, the same issue becomes an exact parent-weight translation/boundary commutator.  Reassembling all factor pairs beyond the H4 localization only reverses the decomposition and reconstructs the von Mangoldt coefficient, as G836 already records.

Thus the sharp successor theorem is now:

> **Polylog-prime physical transfer theorem.**  For `p|(c)` with `p<(log N)^B`, pair the two exact physical assignments `(d,e)=(p,1)` and `(1,p)` on their common G672 reduced core.  Before positivity, and with every one-count, support/localizer, Mobius, kappa/root-number and integrated Fourier coefficient retained, prove a fixed negative logarithm for the aggregate zero-extended physical coefficient-transport commutator plus its explicit `log p` defect.

No current frozen project theorem proves this uniformly for one adversarial fixed target.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Protocol, dependency gate, and provenance

G1004 is not marked STRICT BLIND.  The explicit predecessor chain G947/G948 and the exact H4 ancestry needed to audit the physical variables were read independently.

SHA-256 values at analysis time:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
79714913072ef12a46491e3554c00bb72c32623c102e950876cfa1efd24e78da  tasks/G1004.md
40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364  outputs/G609/RESULT.md
e7a0124c961d643b118e3a750a19b4ffc16b3ec90331c7e2f80b480ff243dafe  outputs/G629/RESULT.md
60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966  outputs/G672/RESULT.md
2403bf398d40d3713ae31e738cc6ab6f55ab36795d1a603735b65c7c58c44a4d  outputs/G681/RESULT.md
d76b1e6d9966d6664f689048d2e0ff0d8448c9305d2b0b7df06528b2c2419994  outputs/G708/RESULT.md
61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370  outputs/G729/RESULT.md
48ab1c7801a7caa15163e9402d5e3c1a96621b7551fb22ac5c8e11459eff251b  outputs/G834/RESULT.md
584933a5d4bffcf3143151f40d6cc53a30b77f2a960fcdd92b5d9338c6764e61  outputs/G836/RESULT.md
6dc6e32c27c72abc02fa7e762165662afc12f8b802ef39ddef6a3dfcc161b449  outputs/G885/RESULT.md
d8fd2d669c142441a0fe7781342d75150599a6f487b8a641598976d902235f27  outputs/G947/RESULT.md
e6b7ae90a1d4cfaac19f3b7b34b9adb65fb3486e6ad69fb8fd8aaababc1db450  outputs/G948/RESULT.md
```

The relevant route syntheses were also read:

- Route329 — integrated H4 target-sieved ratio survivor;
- Route331 — primitive determinant cleanup;
- Route345 — primitive two-Liouville reduction.

No new external theorem is invoked positively in G1004.  The new content is exact algebra and elementary fixed-target divisor counting applied to already-frozen project envelopes.  Therefore G1004 creates no new primary-source correction/withdrawal dependency.

The Goldbach target remains one fixed sufficiently large adversarial even integer throughout.  No target averaging is introduced.

**Classification:** protocol/provenance gate passed.

---

## 2. Exact G672 prime transfer

Start with a nonzero-Mobius physical tuple

\[
kE+an=c,\qquad (a,c)=1.
\tag{2.1}
\]

G672 defines

\[
d=(E,c),\qquad e=(k,c/d),\qquad q=de,
\tag{2.2}
\]

and writes

\[
E=dE_1,\qquad k=e k_2,\qquad n=q n_2,\qquad c=q c_2,
\tag{2.3}
\]

with

\[
\boxed{k_2E_1+an_2=c_2.}
\tag{2.4}
\]

For prime `q=p` there are two assignment types.

### 2.1 `d=p,e=1` to `d=1,e=p`

Put

\[
E=pE_1,\qquad k=k_2,
\]

and transfer

\[
(k,E,n)\mapsto(pk,E/p,n)=(pk_2,E_1,pn_2).
\tag{2.5}
\]

The product `kE`, the target `c`, `q=p`, and all reduced variables `k_2,E_1,n_2,c_2` remain fixed.

The inverse transfer is

\[
(k,E,n)\mapsto(k/p,pE,n).
\tag{2.6}
\]

The defining gcd assignments are preserved in the appropriate opposite state, exactly as in G947.

### 2.2 Sign chronology

The exact G672 sign is

\[
\mu(E)\mu(n)=\mu(e)\mu(E_1)\mu(n_2).
\tag{2.7}
\]

The two `mu(d)` copies have already squared to `1`; no `mu(d)` sign is available here.

Thus for `q=p` the two assignments differ by the surviving Walsh sign

\[
\mu(e)=+1\quad(d=p,e=1),
\qquad
\mu(e)=-1\quad(d=1,e=p).
\tag{2.8}
\]

No positivity has yet been taken.

**Classification:** frozen exact input, independently checked algebraically and finitely.

---

## 3. Correction: the later reflection arithmetic core is transfer-covariant on matched reduced states

G947 correctly warns that the complete H4 state data are generally state-dependent.  For the specific matched prime-transfer pair, however, the later variable chronology is more rigid than that general warning suggests.

G681 explicitly starts after one surviving target-gcd state and writes the **descended** equation

\[
kE+an=c_2,
\tag{3.1}
\]

with

\[
k\asymp K/e.
\]

Therefore G681's `k,E,n` are G672's reduced variables `k_2,E_1,n_2`, with subscripts suppressed.

The subsequent Plancherel pair is

\[
E'=E+ar,\qquad n'=n-kr,
\tag{3.2}
\]

and Route331 defines

\[
g=(E,E'),\qquad h=(n,n'),\qquad r=ghs.
\tag{3.3}
\]

Route345/G708 then use

\[
M=XY',
\qquad E=gX,\ E'=gX',\ n=hY,\ n'=hY',
\tag{3.4}
\]

and

\[
P=akgh.
\tag{3.5}
\]

Since a matched `T_p` pair has exactly the same reduced `k,E,n,c_2`, all quantities in (3.2)--(3.5) are the same whenever the same reduced Plancherel/determinant state is represented on both sides.  In particular G729's reflection sequence

\[
B(t)=R_{2c_2}(x_0-2Pt)
\tag{3.6}
\]

has the same target and root step on the matched reduced core.

G834's master lift multiplies by the common target-gcd product `q=p` on both sides, so the master target remains the same as well.

This does **not** imply that the complete physical H4 coefficients are equal.  It only localizes the defect more sharply:

- the reduced determinant/reflection arithmetic is covariant;
- assignment-dependent physical factor/ratio localization remains;
- literal support and moving parent boundaries remain;
- inherited one-count/tensor/kappa/root-number data must still be transported exactly and are not proved covariant merely by (3.1)--(3.6).

Thus G947's Gate B1 survives, but the root-lattice arithmetic is no longer itself the leading unknown for a matched prime-transfer pair.

**Classification:** `proved_lemma / new scope correction`.

---

## 4. Exact zero-extended physical commutator

Fix a prime `p|c` and one reduced internal state `eta` common to the two algebraic assignments.

Let

\[
\mathcal K_p^-(\eta)
\]

be the **complete integrated physical coefficient** for `(d,e)=(p,1)` after removing only

- the explicit Walsh sign `mu(e)=+1`, and
- the explicit logarithm `log k_2`.

Let

\[
\mathcal K_p^+(\eta)
\]

be the corresponding coefficient for `(d,e)=(1,p)` after removing

- the explicit Walsh sign `mu(e)=-1`, and
- the explicit logarithm `log(pk_2)`.

Each `K` still contains every actual ratio-Fourier integral, support/localizer, one-count, kappa/root-number coefficient, and later reflection/determinant factor.

If one assignment is absent from a chosen hard-cell representation, define its `K` to be zero.  This is exact zero extension; it invents no tuple.

Let `sigma_eta` denote the retained reduced arithmetic sign, for example `mu(E_1)mu(n_2)` before the later exact Liouville compression.  Then the full prime block is exactly

\[
\begin{aligned}
\mathcal C_p
&=
\sum_\eta \sigma_\eta
\left[
(\log k_2)\mathcal K_p^-(\eta)
-\log(pk_2)\mathcal K_p^+(\eta)
\right]\\
&=
\boxed{
\sum_\eta \sigma_\eta(\log k_2)
\left[
\mathcal K_p^-(\eta)-\mathcal K_p^+(\eta)
\right]
-(\log p)
\sum_\eta \sigma_\eta\mathcal K_p^+(\eta).
}
\end{aligned}
\tag{4.1}
\]

Equation (4.1) is the exact first-order physical commutator decomposition requested by G1004.

It has two genuinely different terms:

1. **transport defect**
   \[
   \mathcal D_p
   :=
   \sum_\eta \sigma_\eta(\log k_2)
   \bigl(\mathcal K_p^- -\mathcal K_p^+\bigr);
   \tag{4.2}
   \]
2. **logarithmic prime defect**
   \[
   \mathcal L_p
   :=
   -(\log p)\sum_\eta\sigma_\eta\mathcal K_p^+(\eta).
   \tag{4.3}
   \]

G947's central identity `-log p` is precisely the model form of (4.3).

No sign has been spent to obtain (4.1).

**Classification:** `proved_lemma / new exact complete coefficient decomposition`.

---

## 5. Integrated ratio-kernel specialization

G609 writes the original factor decomposition at fixed product

\[
m=kE,
\qquad
z=\log(k/E)
\tag{5.1}
\]

through a physical ratio profile

\[
F_{\xi,m}(z)
\tag{5.2}
\]

with exact Fourier inversion.

For a matched prime-transfer pair let

\[
a_p:=\log p,
\qquad
z':=\log(k_2/E_1).
\tag{5.3}
\]

The two physical ratios are

\[
z_- = z'-a_p,
\qquad
z_+ = z'+a_p,
\tag{5.4}
\]

so the full displacement is

\[
z_+-z_-=2\log p.
\tag{5.5}
\]

In the idealized subcase where every factor other than the common ratio profile is identical on the two assignments, (4.1) becomes pointwise

\[
\boxed{
\mathcal C_p(F;z')
=(\log k_2)
\left[F_m(z'-a_p)-F_m(z'+a_p)\right]
-a_pF_m(z'+a_p).
}
\tag{5.6}
\]

For a single Fourier mode this has multiplier

\[
\boxed{
(\log k_2)
\left(p^{-i\tau}-p^{i\tau}\right)
-(\log p)p^{i\tau}.
}
\tag{5.7}
\]

This is exactly the `q=p` specialization of G947's Walsh-Fourier factorization.

**Classification:** `proved exact specialization`.

---

## 6. Why smoothness does not prove the commutator estimate

G609 proves that a physical factor/ratio cell has `O(1)` support length in `z` and fixed-polylog derivative seminorms.

But even the smallest allowed prime gives

\[
2\log2\approx1.38629.
\tag{6.1}
\]

This displacement does not tend to zero with `N`.

More generally the G948 survivor allows, before G1004's tail sharpening,

\[
p<\exp(D(\log\log N)^2),
\]

so

\[
2\log p=O((\log\log N)^2),
\tag{6.2}
\]

which can grow.

Therefore the mean-value estimate

\[
|F(z-a_p)-F(z+a_p)|
\le 2a_p\|F'\|_\infty
\tag{6.3}
\]

provides at best another fixed/polylog factor.  It does not produce `L^{-delta}`.

The same obstruction is visible in frequency space: on a material band the factor

\[
p^{-i\tau}-p^{i\tau}
\]

can have unit size.  G609's already-deleted tiny central Fourier window does not control the whole punctured material band.

Thus neither ratio smoothness nor punctured Fourier geometry by itself proves Gate B1.

**Classification:** `proved architecture no-go for the smooth-shift mechanism`.

---

## 7. Exact restoration of factor cells and the boundary term

Suppose a physical parent ratio weight is decomposed into smooth cells

\[
W(z)=\sum_j F_j(z).
\tag{7.1}
\]

Applying (5.6) cellwise and summing gives the exact identity

\[
\boxed{
\sum_j \mathcal C_p(F_j;z')
=(\log k_2)
\left[W(z'-a_p)-W(z'+a_p)\right]
-a_pW(z'+a_p).
}
\tag{7.2}
\]

This is the integrated-ratio form of the hard-cell boundary bookkeeping.

Consequences:

- internal partition boundaries cancel exactly when the full partition is restored;
- the remaining translation defect is supported wherever the **parent physical weight** fails to be invariant under `z -> z+2log p`;
- on any exactly transfer-saturated region where `W` is constant, the first term in (7.2) vanishes but the explicit `-log p` term remains;
- at the parent support boundary, the translation term is a genuine zero-extended boundary commutator and cannot be silently discarded.

G609 supplies smooth seminorms, not a fixed-log estimate for the symmetric-difference mass of the parent support under a fixed shift such as `2log2`.

There is also no free escape by removing all ratio localization.  G836 records the exact complete divisor identity

\[
\sum_{E|m}\mu(E)\log(m/E)=\Lambda(m).
\tag{7.3}
\]

Thus full factor recombination reconstructs the prime coefficient rather than creating a new cancellation theorem.

**Classification:** `proved exact boundary/restoration identity + structural no-go`.

---

## 8. G672 ratio-survivor gate is compatible with the exact transfer after cell transport

This point is useful because it prevents a false source of unmatched states.

On a source cell `(d,e)=(p,1)` with physical `E` scale `E_0`, G672's survivor condition is

\[
p<\frac{E_0^2}{Y}
\left(\log\frac{Y}{p}\right)^{2B}.
\tag{8.1}
\]

Under exact transfer the partner has physical `E` scale `E_0/p` and state `(d,e)=(1,p)`.  Its survivor inequality is

\[
\frac1p
<
\frac{(E_0/p)^2}{Y}
\left(\log\frac{Y}{p}\right)^{2B}.
\tag{8.2}
\]

Multiplying (8.2) by `p` shows it is exactly equivalent to (8.1).

Likewise the descended lengths

\[
K/e,\qquad E_0/d,\qquad Y/(de)
\]

are the same reduced lengths on the paired cells after the natural scale transport.

Therefore G672's ratio gate itself does not destroy a legal matched prime-transfer pair once the relevant factor-cell scales are restored.  Unmatched terms arise from the complete physical parent support/other selectors, not from an algebraic mismatch of the G672 ratio inequality.

**Classification:** `proved_lemma / new compatibility clarification`.

---

## 9. New theorem: absolute deletion of the polylogarithmically large prime tail

G948 proves the complete positive majorant

\[
|\mathcal H(\mathcal Q)|
\ll
XYL^{C_{\rm phys}}
\sum_{(d,e)\in\mathcal Q}\frac1{de}
+O_A(XYL^{-A}),
\tag{9.1}
\]

for a fixed physical logarithmic exponent `C_phys` after the legal material-frequency/localizer budgets are chosen.

Restrict to prime target-gcd states

\[
q=de=p.
\]

For a fixed target prime there are at most two assignments,

\[
(p,1),\qquad(1,p).
\]

Hence for any `P>=2`,

\[
\sum_{\substack{q=p\ge P\\\text{prime assignment states}}}
\frac1q
\le
2\sum_{\substack{p|c\\p\ge P}}\frac1p.
\tag{9.2}
\]

If

\[
r_P(c):=\#\{p|c:p\ge P\},
\]

then

\[
P^{r_P(c)}\le |c|,
\]

so

\[
r_P(c)\le\frac{\log|c|}{\log P}.
\tag{9.3}
\]

Therefore

\[
\boxed{
\sum_{\substack{q=p\ge P\\\text{prime assignment states}}}
\frac1q
\le
\frac{2\log|c|}{P\log P}.
}
\tag{9.4}
\]

On the maintained H4 packet, G948 has

\[
|c|\le N^{C_c},
\]

hence

\[
\sum_{q=p\ge P}\frac1q
\ll_{C_c}
\frac{L}{P\log P}.
\tag{9.5}
\]

Choose

\[
P_A=L^{B_A},
\tag{9.6}
\]

where for example

\[
B_A>A+C_{\rm phys}+3.
\tag{9.7}
\]

Then (9.1) and (9.5) give

\[
\begin{aligned}
|\mathcal H_{q=p\ge P_A}|
&\ll
XYL^{C_{\rm phys}}
\frac{L}{L^{B_A}B_A\log L}
+O_A(XYL^{-A})\\
&=O_A(XYL^{-A}).
\end{aligned}
\tag{9.8}
\]

Thus:

\[
\boxed{
q=p\ge (\log N)^{B_A}
\quad\Longrightarrow\quad
\text{complete prime target-gcd family is arbitrary-log negligible.}
}
\tag{9.9}
\]

No physical sign is used in this proof.

This strictly sharpens G948's prime-layer consequence.  Since

\[
L^{B_A}
<
\exp(D_A(\log L)^2)
\]

for every fixed `B_A,D_A>0` and sufficiently large `N`, G1004 deletes the entire intermediate collar

\[
(\log N)^{B_A}
\le p<
\exp(D_A(\log\log N)^2).
\tag{9.10}
\]

**Classification:** `new proved component theorem`.

---

## 10. Why the remaining polylog-prime collar is still hard

After Section 9, only

\[
p<L^{B_A}
\tag{10.1}
\]

needs a genuine prime-transfer theorem.

This does not by itself yield a saving:

- `p=2` may be a legal target-gcd state;
- the reciprocal mass `1/p` is then `1/2`;
- the ratio displacement `2log p` is fixed, not shrinking;
- the exact commutator (4.1) retains the two-Mobius / later Liouville arithmetic;
- the actual physical coefficient-transport difference has no frozen pointwise fixed-target theorem;
- the `log p` term is not zero, and replacing a logarithmic coefficient by another positive logarithm is not by itself a theorem relative to G729's natural unsaved scale, where all fixed logarithmic weight budgets must be accounted for explicitly.

In particular, one may not assert a free `log p/log N` saving unless the exact normalization of the complete physical kernel supplies the corresponding denominator.  The frozen G729 successor theorem treats the physical kernel as a whole and does not provide such a normalization identity.

Thus G1004 does **not** promote the `log p` defect to a fixed-log deletion.

**Classification:** remaining estimate `open`.

---

## 11. Minimal successor theorem after G1004

For a fixed requested final precision choose `B=B_A` as in Section 9.  Let `Omega_p` denote the complete zero-extended matched reduced family for prime target-gcd `p<L^B` after all already-certified deletions.

For each reduced state retain the exact decomposition (4.1).  A sufficient new theorem is: for some fixed `delta>0`,

\[
\boxed{
\left|
\sum_{\substack{p|c\\p<L^B}}
\left(
\mathcal D_p+\mathcal L_p
\right)
\right|
\ll
\mathfrak S_{\rm prime}L^{-\delta},
}
\tag{11.1}
\]

where

\[
\mathcal D_p
=
\sum_{\eta\in\Omega_p}
\sigma_\eta(\log k_2)
(\mathcal K_p^- -\mathcal K_p^+),
\tag{11.2}
\]

and

\[
\mathcal L_p
=-(\log p)
\sum_{\eta\in\Omega_p}
\sigma_\eta\mathcal K_p^+.
\tag{11.3}
\]

Every `K` in (11.2)--(11.3) is the actual **integrated** physical coefficient.  Boundary states are included by zero extension.  The theorem may exploit cancellation across all physical outer states and across the small prime divisors of the one fixed target, but it may not replace that target by an average over nearby targets.

Compared with G947's Gate B1, this successor is sharper in two ways:

1. it only needs `p<L^B`, because the complementary prime tail is now deleted absolutely;
2. it need not solve a fictitious mismatch in the G729 reflection arithmetic core, because that core is covariant on matched reduced states.

The unresolved object is the physical coefficient transport plus the surviving signed reduced packet.

**Status:** OPEN.

---

## 12. Finite diagnostics

`outputs/G1004/CHECKER.py` is standard-library only.  It checks:

1. exact prime-transfer preservation of the G672 reduced core;
2. the formal zero-extended commutator decomposition (4.1);
3. the `q=p` ratio-Fourier multiplier (5.7);
4. the restored-cell identity (7.2);
5. the elementary prime reciprocal-tail inequality underlying (9.4);
6. the reduced Route331/Route345/G708/G729 root-core algebra on populated synthetic cases.

Observed output before final freeze:

```text
PASS prime-transfer reduced-core preservation cases=53372 toggles=63025
PASS formal zero-extended commutator decomposition cases=5000
PASS q=p ratio-Fourier multiplier cases=2000
PASS restored-cell boundary identity cases=3000
PASS prime reciprocal-tail inequality checks=40000
PASS reduced Route331/345/G708/G729 root-core algebra checks=1055
G1004_CHECKER=PASS
```

These computations are diagnostics only.  The new exact identities and the prime-tail theorem are proved directly above.

---

## 13. Claim ledger

| Claim | G1004 status |
|---|---|
| G947 exact prime-transfer involution | frozen proved input / independently checked |
| G948 subpower target-gcd tail | frozen proved input |
| matched transfer preserves `k_2,E_1,n_2,c_2` | proved exact input |
| matched transfer preserves later reduced determinant/reflection arithmetic core | **NEW PROVED SCOPE CORRECTION** |
| general unrelated H4 states have common `P_omega` | NO |
| exact zero-extended decomposition (4.1) | **NEW PROVED LEMMA** |
| ratio specialization (5.6)--(5.7) | **NEW PROVED LEMMA** |
| internal cell boundaries disappear after restoration | yes, into exact parent translation identity (7.2) |
| parent physical boundary is automatically small | NO / OPEN |
| smoothness under `2log p` yields fixed negative log | NO |
| G672 ratio survivor is compatible with matched transfer after cell-scale transport | **NEW PROVED COMPATIBILITY** |
| prime states `p>=L^{B_A}` arbitrary-log negligible | **NEW PROVED COMPONENT THEOREM** |
| all G948 prime states below `exp(D(loglog N)^2)` remain necessary | NO; sharpened to polylog collar |
| `p=2` is deleted by state mass | NO |
| `log p` defect automatically gives `L^{-delta}` | NOT PROVED |
| physical coefficient-transport commutator for `p<L^B` | OPEN |
| whole G947 Gate B1 | OPEN |
| whole H4 | OPEN |
| binary Goldbach | OPEN |

---

## Parent-facing promotion statement

> **G1004 prime-transfer sharpening.**  In the G947/G948 ordinary-H4 prime target-gcd layer, pair the exact assignments `(d,e)=(p,1)` and `(1,p)` through `T_p`.  The G672 reduced core is identical on the pair.  Auditing the notation downstream shows that Route331/345/G681/G708/G729 operate on those reduced variables; hence the matched determinant/reflection arithmetic core, including `g,h,s,M` and `P=akgh`, is also identical.  The genuine defect is therefore localized to the complete physical coefficient transport, support/boundary data, and the explicit logarithmic change.  With exact zero extension the prime block is `sum sigma log k_2(K^- - K^+) - (log p) sum sigma K^+`.  For a common ratio profile this is `log k_2[F(z-log p)-F(z+log p)]-(log p)F(z+log p)`, whose Fourier multiplier is `log k_2(p^{-itau}-p^{itau})-(log p)p^{itau}`.  Restoring cells gives the exact parent-weight translation identity; O(1)-width smoothness supplies no N-decaying factor, and full divisor recombination only returns Lambda.  On the positive side, G948's reciprocal state envelope plus `#\{p|c:p>=P\}<=log|c|/log P` yields `sum_{prime states,p>=P}1/p <=2log|c|/(P log P)`.  Consequently, for every requested final precision, all `p>=(log N)^B` are arbitrary-log negligible without spending a sign.  The remaining Gate B1 is only the polylog-prime collar `p<(log N)^B`, including `p=2`, and requires a new fixed-target physical coefficient-transport theorem.  H4 and binary Goldbach remain open.

\[
\boxed{\textbf{G1004: real structural narrowing and new prime-tail deletion; requested commutator closure remains OPEN.}}
\]
