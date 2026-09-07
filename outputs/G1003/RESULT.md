# G1003 RESULT — q=1 is one pre-positive master-reflection/parity sequence; determinant geometry is its Gram lift

Date: 2026-09-01  
Durable child: `goldbach-g1003-260901`  
Logical session: `s_eb0f48e1d642595622d7f059`

## Executive verdict

\[
\boxed{\textbf{NEW EXACT q=1 NORMAL FORM + SHARP OBSTRUCTION; NO FIXED-LOG DELETION PROVED.}}
\]

G1003 does **not** prove a fixed negative logarithmic saving for the surviving `q=1` H4 channel, does not close H4, and does not prove Goldbach.

It does isolate the `q=1` obstruction more sharply than the later four-endpoint/determinant formulation.

For `q=de=1`, the G672 descent is literally

\[
E=E_1,\qquad k=k_2,\qquad n=n_2,\qquad c=c_2,
\]

with

\[
kE+an=c,
\tag{1003.1}
\]

and the target-gcd sign is gone:

\[
\mu(e)=1.
\]

The two copies of `\mu(d)` were already spent as `\mu(d)^2=1` upstream. The only inner arithmetic coefficient before positivity is therefore

\[
\boxed{\mu(E)\mu(n).}
\tag{1003.2}
\]

All physical one-count, squarefree/gcd, ratio/Fourier/localizer, kappa/root-number and other inherited outer data remain attached.

Fix `k` and parameterize one physical affine fibre by

\[
E_t=E_0+at,\qquad n_t=n_0-kt,
\qquad kE_t+an_t=c.
\tag{1003.3}
\]

On nonzero Möbius support the exact `q=1` target masks imply

\[
(E_t,c)=(n_t,c)=1,
\]

hence

\[
\boxed{(E_t,n_t)=1.}
\tag{1003.4}
\]

Therefore the two Möbius signs are actually one parity bit:

\[
\boxed{\mu(E_t)\mu(n_t)=\mu(E_tn_t).}
\tag{1003.5}
\]

Define the fixed-master reflection sequence from G834

\[
\mathscr R_c(x):=\lambda(x)\lambda(2c-x).
\tag{1003.6}
\]

Putting

\[
x_t:=2an_t,
\]

one has `2c-x_t=2kE_t`, and squarefreeness gives the exact **one-copy**, pre-positive identity

\[
\boxed{
\mu(E_t)\mu(n_t)
=\lambda(ak)\,\mathscr R_c(x_t),
\qquad
x_{t+1}=x_t-2ak.
}
\tag{1003.7}
\]

Thus the `q=1` H4 coefficient is already a single fixed-adversarial-master reflection sequence sampled on a macroscopic arithmetic progression of step `2ak` **before** the mean square, common-gcd peeling, or determinant variable is introduced.

This is equivalent in arithmetic content to G595's earlier selected reflected-Liouville identity after a harmless factor-2/master-target rescaling. G1003's new point is the exact identification with the later G834 master sequence and the consequences below for the proposed determinant/reflection attack.

There is an equivalent reducible-quadratic Möbius form. Put

\[
Q_k(t):=E_tn_t.
\]

Then

\[
Q_k(t)
=-ak t^2+(an_0-kE_0)t+E_0n_0,
\tag{1003.8}
\]

and, using `kE_0+an_0=c`, its discriminant is exactly

\[
\boxed{\operatorname{disc} Q_k=c^2.}
\tag{1003.9}
\]

Equivalently, for

\[
z_t:=kE_t-an_t,
\qquad z_{t+1}=z_t+2ak,
\]

one has

\[
\boxed{
E_tn_t=\frac{c^2-z_t^2}{4ak},
\qquad
\mu(E_t)\mu(n_t)
=\mu\!\left(\frac{c^2-z_t^2}{4ak}\right).
}
\tag{1003.10}
\]

So the `q=1` core is not four independent Möbius signs. Before positivity it is one target-sieved parity sequence coming from a reducible quadratic with square discriminant `c^2`.

G1003 then tests the three most obvious sources of a free sign and finds exact obstructions.

1. **The apparent outer `\lambda(k)` is not a third sign.** From (1003.7),
   \[
   \mu(E)\mu(n)=\lambda(a)\lambda(k)\mathscr R_c(2kE).
   \]
   But the reflected endpoint `2kE` already contains the same `\lambda(k)`, so the outside factor cancels it algebraically. Regrouping by `m=kE` gives the original primitive projector
   \[
   \sum_{kE=m}\mu(E)(\log k)(k/E)^{i\tau}=\mathcal P_1^{(\tau)}(m),
   \]
   which at `\tau=0` is `\Lambda(m)` and in the exact all-`\tau` identity is `\Lambda_\tau*h_\tau`. Thus spending `\lambda(k)` as if it were independent would reuse the original `\mu(E)` information in different coordinates.

2. **The target reflection is even, not antisymmetric.** Exactly
   \[
   \mathscr R_c(x)=\mathscr R_c(2c-x).
   \tag{1003.11}
   \]
   For the `n`-side point `x=2an`, its reflected point is `2kE`. To lie again on the same `n`-side lattice `2a\mathbb Z` one needs `a\mid kE`. The exact core has `(a,k)=(a,E)=1`, so this happens only for `a=1`; even there (1003.11) gives the **same** sign, not the opposite sign. Hence reflection pairing supplies no algebraic cancellation.

3. **The determinant orientation is Hermitian, not antisymmetric.** G647's exact pre-positive fibre is
   \[
   A_k(\tau)=\sum_t \mu(E_t)\mu(n_t)V_{k,t}(\tau),
   \tag{1003.12}
   \]
   where `V` contains the true `m`-dependent Fourier kernel, localizer and physical coefficient. Its positive square has Gram kernel
   \[
   G_k(t,u)=\int V_{k,t}(\tau)\overline{V_{k,u}(\tau)}\,d\tau,
   \qquad
   G_k(u,t)=\overline{G_k(t,u)}.
   \tag{1003.13}
   \]
   The arithmetic product is invariant under swapping the endpoints. Thus the two orientations of a determinant pair contribute
   \[
   2\,\mu(E_t)\mu(n_t)\mu(E_u)\mu(n_u)\,\Re G_k(t,u),
   \tag{1003.14}
   \]
   not zero. No hidden orientation/root-number sign is created by exchanging the endpoints.

This also explains the relation to G729. After the positive square is expanded and a particular off-diagonal pair is peeled by

\[
g=(E,E'),\qquad h=(n,n'),\qquad r=ghs,
\]

G729's primitive master-lattice step becomes

\[
2P=2akgh.
\]

That is a **pair-dependent sublattice** of the one-copy progression (1003.7): one primitive step corresponds to moving by `gh` original fibre steps. The common-discriminant/determinant formulation is therefore a lossless reorganization of the Gram expansion of the same pre-positive master-reflection sequence; it does not manufacture a new independent parity sign.

The sharpest honest obstruction is consequently:

> **q=1 master-parity obstruction.** After every currently certified component deletion, the remaining `q=1` arithmetic is a fixed-target, naturally weighted correlation of the single sequence
> \[
> t\longmapsto \mu(E_tn_t)
> =\lambda(ak)\mathscr R_c(x_0-2ak t),
> \]
> with growing physical lattice step and the actual ratio/Fourier/localizer coefficient. The target-gcd Walsh sign is absent; reflection is sign-even; determinant orientation is Hermitian; and the apparent `\lambda(k)` is only a gauge rewrite of the already present Möbius sign. No exact algebraic sign remains to be extracted for free.

A clean sufficient successor theorem is the **q=1 fixed-master physical reflection mean-square theorem**: for some fixed `\delta>0` after the complete fixed logarithmic bookkeeping, uniformly for every fixed adversarial target `c` and every hard `q=1` H4 cell,

\[
\boxed{
\sum_{k\asymp K}
\int_{I_\tau}
\left|
\sum_{t\in I_k}
\mathscr R_c(x_{0,k}-2ak t)
V_{k,t}(\tau)
\right|^2d\tau
\ll
\frac{Y^2}{K}(\log N)^{-\delta}.
}
\tag{1003.15}
\]

Here `V_{k,t}` is the **actual** physical coefficient, including every squarefree/gcd/target mask, one-count, `m`-dependent Fourier/localizer factor and kappa/root-number data. The harmless fixed factor `\lambda(ak)` has been omitted inside the absolute square.

An even weaker and more faithful target is to prove the corresponding final physical `q=1` contribution directly **before the outer Cauchy/positive norm**, using (1003.7) inside the inherited punctured-`\tau` integral and all actual outer signs. Such a theorem could exploit a genuine centering or covariance of the physical kernel that (1003.15) discards. No current project theorem supplies either estimate.

No external theorem is used positively in G1003. All positive statements above are exact algebra or frozen/hash-validated project inputs. Therefore G1003 makes no new literature claim requiring a fresh primary-source promotion.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Exact q=1 chronology

G672 gives, on nonzero Möbius support,

\[
E=dE_1,\quad k=ek_2,\quad n=de\,n_2,\quad c=de\,c_2,
\]

and

\[
\mu(E)\mu(n)
=\mu(e)\mu(E_1)\mu(n_2).
\]

The two `\mu(d)` factors have already squared out. G885 proves that for `q=de=1` the assignment cube is a singleton and `\mu(e)=1`, so no target-gcd Walsh cancellation exists. G948 deletes only the sufficiently large `q` tail and explicitly leaves `q=1` untouched.

Hence on the present channel

\[
E=E_1,\quad k=k_2,\quad n=n_2,\quad c=c_2,
\]

with exact reduced equation (1003.1). G672's retained masks include

\[
(a,c)=(a,E)=(a,k)=1,
\qquad
(E,c)=(k,c)=(n,c)=1,
\tag{1.1}
\]

along with the remaining squarefree, support, physical one-count and localizer selectors.

If a prime divided both `E` and `n`, then it would divide `kE+an=c`, contradicting `(E,c)=1` (equivalently `(n,c)=1`). This proves (1003.4). On nonzero Möbius support both `E,n` are squarefree, so their coprimality proves (1003.5).

**Classification:** exact consequence of frozen G672/G885/G948 plus elementary algebra.

---

## 2. One-copy fixed-master reflection lemma

Define `\mathscr R_c` by (1003.6). On the affine fibre (1003.3), put

\[
x_t=2an_t.
\]

Then

\[
2c-x_t=2(kE_t+an_t)-2an_t=2kE_t.
\]

Complete multiplicativity of Liouville and squarefreeness give

\[
\begin{aligned}
\mathscr R_c(x_t)
&=\lambda(2an_t)\lambda(2kE_t)\\
&=\lambda(ak)\lambda(n_t)\lambda(E_t)\\
&=\lambda(ak)\mu(n_t)\mu(E_t).
\end{aligned}
\]

Since `\lambda(ak)^2=1`, this is (1003.7). Also `n_{t+1}-n_t=-k`, hence `x_{t+1}-x_t=-2ak`.

The same identity may be written with `x_t'=2kE_t`, which advances by `+2ak`.

G595 (595.32) had already exposed the equivalent selected reflected-Liouville identity with unscaled target `c` and coordinate `x=kE`. G1003 does not relabel that old fact as wholly new. The new structural statement is that on the exact `q=1` frontier it is **literally the fixed master sequence of G834 before positivity**, and the later determinant lattice is a sublattice of this one-copy progression.

**Classification:** exact q=1 synthesis / new theorem-interface sharpening.

---

## 3. Reducible-quadratic parity normal form

Multiply the two affine forms in (1003.3):

\[
Q_k(t)
=(E_0+at)(n_0-kt)
=-ak t^2+(an_0-kE_0)t+E_0n_0.
\]

Its discriminant is

\[
(an_0-kE_0)^2+4akE_0n_0
=(an_0+kE_0)^2
=c^2.
\]

This proves (1003.9). By (1003.5), on the exact populated support

\[
\mu(E_t)\mu(n_t)=\mu(Q_k(t)).
\]

Alternatively set `z_t=kE_t-an_t`. Then

\[
(c-z_t)(c+z_t)=4an_t\,kE_t=4akE_tn_t,
\]

which proves (1003.10), and `z_{t+1}-z_t=2ak`.

The square discriminant is not a sparsity gain: it is exactly the algebraic certificate that `Q_k` factors into the two original affine forms. Treating square discriminants as a rare ambient event would compare the physical packet with the wrong enlarged box, just as G708 warned after its pair-level factor switch.

**Classification:** `proved_lemma / new q=1 normal form`.

---

## 4. Why the apparent outer λ(k) is not new entropy

Using the endpoint `x=2kE`, (1003.7) becomes

\[
\boxed{
\mu(E)\mu(n)
=\lambda(a)\lambda(k)\mathscr R_c(2kE).
}
\tag{4.1}
\]

This may look as though the pre-positive `k`-sum carries an extra Liouville sign. It does not.

Indeed

\[
\lambda(k)\lambda(2kE)=\lambda(2E),
\]

so the outer `\lambda(k)` cancels the `k` already contained in the first reflected endpoint. Equation (4.1) is exactly the original two-Möbius coefficient written in different coordinates.

The physical divisor chronology gives an independent check. For fixed `m=kE`,

\[
\sum_{kE=m}\mu(E)(\log k)(k/E)^{i\tau}
=\mathcal P_1^{(\tau)}(m).
\tag{4.2}
\]

Frozen G595/G609 give

\[
\mathcal P_1^{(0)}(m)=\Lambda(m),
\qquad
\mathcal P_1^{(\tau)}=\Lambda_\tau*h_\tau.
\tag{4.3}
\]

Thus regrouping the same physical divisor orbit does not expose a third independent Chowla variable; it recovers the primitive prime/divisor projector. The ratio localizer and Mellin phase prevent one from simply summing all `k` as a free Liouville average, while discarding those dependencies would change the physical packet.

**Classification:** exact sign-chronology no-go.

---

## 5. Reflection involution gives no odd pairing

By definition,

\[
\mathscr R_c(2c-x)=\mathscr R_c(x).
\]

For the physical `n`-side sample `x=2an`, the reflected endpoint is

\[
2c-x=2kE.
\]

For this to equal `2an'` for an integer `n'`, one needs `a\mid kE`. From `(a,k)=(a,E)=1`, this is equivalent to `a=1`.

Thus generically the reflection involution leaves the chosen `n`-side sampling lattice. In the exceptional `a=1` case it remains within the integer lattice but preserves, rather than reverses, the reflection sign.

Therefore neither the exact reflection symmetry nor pairing opposite sides of the target yields a signed cancellation identity.

**Classification:** `proved_lemma / architecture no-go`.

---

## 6. Determinant geometry is the Gram expansion of the same sequence

G647's exact q=1 specialization is

\[
A_k(\tau)
=\sum_t \mu(E_t)\mu(n_t)
\widehat F_{kE_t}(\tau)e^{i\tau\log(k/E_t)}W_{k,t}.
\tag{6.1}
\]

Define

\[
V_{k,t}(\tau)
:=\widehat F_{kE_t}(\tau)e^{i\tau\log(k/E_t)}W_{k,t}.
\]

Then

\[
\sum_k\int |A_k(\tau)|^2d\tau
=
\sum_{k,t,u}
\mu(E_t)\mu(n_t)\mu(E_u)\mu(n_u)G_k(t,u),
\tag{6.2}
\]

where `G_k` is (1003.13). It is a positive-semidefinite Gram matrix, and

\[
G_k(u,t)=\overline{G_k(t,u)}.
\]

Writing `u=t+r` gives the G647 determinant identity

\[
E_tn_{t+r}-E_{t+r}n_t=-cr.
\]

Peeling

\[
g=(E_t,E_{t+r}),\qquad h=(n_t,n_{t+r}),\qquad r=ghs
\]

then gives G708/G729's primitive determinant/reflection coordinates. On that layer, the one-copy sample `x=2an` advances by

\[
2ak\cdot gh=2akgh=2P
\]

when one advances one primitive fibre unit. Hence G729's root lattice is exactly the relevant gcd-sublattice of (1003.7).

This proves the structural hierarchy

\[
\boxed{
\text{one-copy q=1 master reflection}
\longrightarrow
\text{Gram square}
\longrightarrow
\text{determinant/gcd sublattices}
\longrightarrow
\text{G729 autocorrelation}.
}
\tag{6.3}
\]

The arrows are reorganizations, not new sources of arithmetic sign.

Endpoint swap sends `(t,u)` to `(u,t)` and conjugates `G_k`; the four-Möbius/reflection product is unchanged. This proves (1003.14). A gain from the actual physical kernel is still possible, but it would have to be a **proved centering/orthogonality/covariance property of that kernel**, not a formal orientation cancellation.

**Classification:** `proved exact synthesis / sharp no-free-sign statement`.

---

## 7. What remains theorem-level hard

The q=1 channel has now been reduced below the four-point language. Its arithmetic core can be written equivalently as

\[
\mu(E_t)\mu(n_t),
\qquad
\mu(Q_k(t)),
\qquad
\lambda(ak)\mathscr R_c(x_0-2ak t),
\]

with

\[
\operatorname{disc} Q_k=c^2.
\]

These are the same sign, not three independent resources.

The exact target masks remove common factors with the fixed target, but they do not provide a parity-changing involution. The resulting natural-average problem is a selected/growing-coefficient two-linear Möbius correlation, equivalently a sparse fixed-target binary Liouville reflection. Frozen G595/G647/G729 already document why the currently audited natural-correlation, averaged-shift, and dense-target results do not literally attach to that fixed-adversarial, moving-lattice physical coefficient.

G1003 does not use any of those external theorems positively and makes no stronger literature claim.

---

## 8. Minimal successor theorem

### 8.1 Stronger clean mean-square form

For a hard q=1 cell, choose the exact fibre intervals `I_k`, master residues `x_{0,k}`, and let `V_{k,t}(\tau)` be the full inherited physical coefficient. Prove for some fixed final `\delta>0`

\[
\sum_{k\asymp K}
\int_{I_\tau}
\left|
\sum_{t\in I_k}
\mathscr R_c(x_{0,k}-2ak t)V_{k,t}(\tau)
\right|^2d\tau
\ll
\frac{Y^2}{K}L^{-\delta},
\qquad L=\log N.
\tag{8.1}
\]

No target average and no replacement of the physical coefficient by an arbitrary bounded sequence are permitted.

### 8.2 Weaker physical pre-positive form

Even (8.1) may spend useful outer structure. The genuinely weakest target is the actual q=1 part of the inherited G609/G672 punctured physical sum, with

\[
\mu(E_t)\mu(n_t)
=\lambda(ak)\mathscr R_c(x_{0,k}-2ak t)
\]

inserted **before** the outer Cauchy/positive norm, and with the physical `u`, kappa/root-number, localizer and `\tau` integration left intact. Prove the required final fixed logarithmic saving directly there.

A positive result could therefore still come from a nontrivial signed covariance or exact centering of the real physical kernel. G1003 proves only that target-gcd Walsh, reflection parity, determinant orientation, and an apparent extra `\lambda(k)` cannot supply that saving for free.

**Status:** OPEN.

---

## 9. Exact finite diagnostic

`outputs/G1003/CHECKER.py` is stdlib-only. It verifies on the exact small q=1 core:

- `(E,n)=1` and the compression `\mu(E)\mu(n)=\mu(En)`;
- the one-copy master identity (1003.7) and lattice step;
- the quadratic identity/discriminant `c^2`;
- the determinant identity for pairs on one fibre;
- the fact that the apparent outer `\lambda(k)` is algebraically gauge;
- reflection sign-evenness and the same-`n`-lattice criterion;
- Hermitian, rather than antisymmetric, endpoint swap for a Gram kernel.

It reports

```text
PASS q=1 one-copy reflection identities states=62105
PASS q=1 pair/determinant identities pairs=519704
PASS reducible quadratic Mobius form has exact discriminant c^2
PASS apparent outer lambda(k) is algebraically gauge, not a third sign
PASS reflection involution is even; same n-side lattice iff a=1 on legal core
PASS Gram endpoint-swap is Hermitian, not antisymmetric
G1003_CHECKER=PASS
```

The finite check is diagnostic only; all displayed identities above have direct proofs.

---

## 10. Provenance

Frozen project inputs used positively were hash-validated and read-only:

```text
bdbcca9064dca723e191b39efb13fd87ea03e93ec53d4ed8dbcc9146a3525e06  outputs/G595/RESULT.md
40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364  outputs/G609/RESULT.md
6049aa6a830d87530ac4720eca6be03f324771c9c8b4d54915c196f9fca0aafe  outputs/G612/RESULT.md
3d4ac2fff7a1a21e1fdbac6501ee77a0703079526ca140e4e468207510d5ac67  outputs/G619/RESULT.md
0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b  outputs/G647/RESULT.md
60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966  outputs/G672/RESULT.md
d76b1e6d9966d6664f689048d2e0ff0d8448c9305d2b0b7df06528b2c2419994  outputs/G708/RESULT.md
61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370  outputs/G729/RESULT.md
1e11801ed536d30fc238d6d42412fb0a624e0888b930b6cc573c8cf0ed571124  outputs/G782/RESULT.md
48ab1c7801a7caa15163e9402d5e3c1a96621b7551fb22ac5c8e11459eff251b  outputs/G834/RESULT.md
6dc6e32c27c72abc02fa7e762165662afc12f8b802ef39ddef6a3dfcc161b449  outputs/G885/RESULT.md
e6b7ae90a1d4cfaac19f3b7b34b9adb65fb3486e6ad69fb8fd8aaababc1db450  outputs/G948/RESULT.md
```

No unfinished sibling RESULT was used as evidence. Neighboring G1000--G1009 **task packets only** were glanced at to keep theorem targets nonduplicative; their outputs were not read.

No external theorem is promoted positively in G1003. No Lean/lake was used. No push was performed. All G1003 writes are confined to `outputs/G1003`.

## Parent-facing conclusion

The exact `q=1` frontier has only one inner parity bit before positivity:

\[
\boxed{
\mu(E_t)\mu(n_t)
=\mu(E_tn_t)
=\lambda(ak)\mathscr R_c(x_0-2ak t),
\qquad \operatorname{disc}(E_tn_t)=c^2.
}
\]

The later four-Möbius determinant packet is the Gram/autocorrelation expansion of this same master sequence on pair-dependent gcd sublattices. Target-gcd Walsh is absent; reflection is even; orientation swap is Hermitian; and the apparent outer `\lambda(k)` is not independent arithmetic entropy.

So the shortest honest next input is a fixed-target physical master-reflection/parity estimate such as (8.1), or a still more delicate direct pre-positive estimate exploiting genuine centering/covariance of the actual kernel.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
