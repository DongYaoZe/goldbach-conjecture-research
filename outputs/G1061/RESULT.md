# G1061 RESULT — polylog-prime first-order H4 transfer commutator

Date: 2026-09-03  
Task: `G1061`  
Durable logical session: `s_47063ef09122a78aaa519994`

## Verdict

\[
\boxed{\textbf{REQUESTED FIXED-NEGATIVE-LOG FIRST-ORDER TRANSFER COMMUTATOR THEOREM NOT PROVED.}}
\]

For the remaining prime target-gcd layer

\[
q=p<(\log N)^B,
\]

the exact `(d,e)=(p,1)` / `(1,p)` transfer preserves the complete G672 reduced arithmetic core, but the full physical coefficient is not known to be transfer-covariant. After exact zero extension, the prime block is

\[
\boxed{
\mathcal C_p
=
\sum_\eta \sigma_\eta(\log k_2)
\bigl(\mathcal K_p^-(\eta)-\mathcal K_p^+(\eta)\bigr)
-(\log p)\sum_\eta\sigma_\eta\mathcal K_p^+(\eta).
}
\tag{1061.1}
\]

Here every `K` is the **complete integrated physical coefficient** after removing only the displayed Walsh sign/log factor: parent support and ratio weight, exact one-count data, all retained Mobius signs, kappa/orientation/root-number data, and the later determinant/reflection packet remain attached. Missing physical corners are coefficient zero.

G1061 adds one exact completion lemma which sharpens the obstruction. Put

\[
m=kE=c-an,
\qquad
q=(m,c)=(n,c).
\]

For a nonzero-Mobius physical tuple, `q` is squarefree. If one removes the H4 factor-ratio truncation and restores **all** squarefree divisor factorizations `E|m`, then

\[
\boxed{
\sum_{E\mid m}\mu(E)\log(m/E)=\Lambda(m),
}
\tag{1061.2}
\]

and hence, with the physical outer `mu(n)` retained,

\[
\boxed{
\sum_{E\mid m}\mu(E)\mu(n)\log(m/E)=\mu(n)\Lambda(m).
}
\tag{1061.3}
\]

On the `q=p` layer this has an especially rigid consequence:

- if `m` is not a prime power, the completed divisor block is exactly zero;
- if `m=r^j` and `q=p>1`, then necessarily `r=p`, so the only nonzero completed residue is `mu(n) log p`;
- writing `n=p n_2`, this residue is `-mu(n_2) log p`, exactly the orientation of the explicit first-order logarithmic defect in (1061.1).

Thus the idealized **fully completed** first-order state sum does not reveal a hidden logarithmic cancellation theorem. It either cancels to zero for non-prime-powers or returns the prime-power von Mangoldt residue. This is the prime-layer version of G836's exact statement that complete divisor recombination reconstructs `Lambda`.

The completion identity does **not** close G1061. In a strict balanced H4 packet the divisor family is truncated by the actual factor/ratio localization and multiplied by assignment-dependent physical coefficients. Restoring the internal smooth cells cancels their artificial boundaries, but leaves the translation commutator of the **parent physical weight**. Removing the parent H4 localization altogether exits the strict H4 packet and simply reverses the factorization back to the original von Mangoldt coefficient.

Consequently the unresolved object is exactly the one already isolated by G1004, now with a sharper completion obstruction:

\[
\text{complete physical transport defect}
\quad + \quad
\text{explicit }(-\log p)\text{ defect}.
\]

No frozen theorem gives this aggregate a fixed negative power of `log N` for one fixed adversarial target. In particular `p=2` remains legal, and the physical ratio displacement

\[
2\log p\ge 2\log2
\]

is a fixed nonzero amount. G609 smoothness/BV seminorms therefore do not make the parent-support symmetric difference tend to zero with `N`, and the material Fourier multiplier can have unit size away from the already-deleted central frequency window.

The inherited G1004/G948 reciprocal-majorant argument does delete all prime states with

\[
p\ge (\log N)^{B_A}
\]

to arbitrary requested fixed logarithmic precision without spending a sign. Hence only the **polylog-prime collar**, including the smallest target primes, remains.

A weakest sufficient successor theorem is therefore the exact aggregate physical statement: for one fixed adversarial target and some fixed `delta>0`,

\[
\boxed{
\left|
\sum_{\substack{p\mid c\\ p<(\log N)^B}}
\bigl(\mathcal D_p+\mathcal L_p\bigr)
\right|
\ll
\mathfrak S_{\rm prime}(\log N)^{-\delta},
}
\tag{1061.4}
\]

where

\[
\mathcal D_p
=
\sum_{\eta\in\Omega_p}
\sigma_\eta(\log k_2)
(\mathcal K_p^- -\mathcal K_p^+),
\qquad
\mathcal L_p
=-(\log p)
\sum_{\eta\in\Omega_p}
\sigma_\eta\mathcal K_p^+,
\tag{1061.5}
\]

and every `K` is the actual integrated zero-extended physical coefficient. The theorem may use cancellation across physical outer states and across the small prime divisors of the **same fixed target**, but may not average the target itself and may not discard parent boundaries or reuse any sign after positivity.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Protocol and dependency gate

G1061 is not marked STRICT BLIND. The governing protocol, task packet and exact predecessor chain needed for the first-order transfer were read directly. No unfinished sibling result is used positively.

Verified SHA-256 inputs:

```text
00_RESEARCH_PROTOCOL.md  67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3
tasks/G1061.md           928564b94181cfa81da0ff7bb6b25d44a6814ee53a36b58aa77472bc132797af
G609 RESULT              40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364
G672 RESULT              60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966
G836 RESULT              584933a5d4bffcf3143151f40d6cc53a30b77f2a960fcdd92b5d9338c6764e61
G947 RESULT              d8fd2d669c142441a0fe7781342d75150599a6f487b8a641598976d902235f27
G948 RESULT              e6b7ae90a1d4cfaac19f3b7b34b9adb65fb3486e6ad69fb8fd8aaababc1db450
G1004 RESULT             3443b1b73ba597fa6dd467b9b5c0309221291067c2dae86d1a9ea881af335f14
```

The new G1061 statement (1061.2)--(1061.3) is elementary exact divisor algebra plus the frozen deterministic target-gcd partition. No new external theorem is used positively, so there is no new primary-source correction/withdrawal dependency to audit.

**Classification:** protocol/frozen-input gate `PASS`.

---

## 2. Exact prime transfer and sign chronology

Start with one nonzero-Mobius physical tuple

\[
kE+an=c,\qquad (a,c)=1.
\tag{1061.6}
\]

G672 defines

\[
d=(E,c),\qquad e=(k,c/d),\qquad q=de=(n,c),
\tag{1061.7}
\]

and writes

\[
E=dE_1,\qquad k=e k_2,\qquad n=q n_2,\qquad c=q c_2,
\]

so that

\[
k_2E_1+an_2=c_2.
\tag{1061.8}
\]

For `q=p` the two target assignments are

\[
(d,e)=(p,1),\qquad(d,e)=(1,p).
\]

The exact transfer moves

\[
(k,E,n)\mapsto(pk,E/p,n)
\]

and preserves `q`, `k_2,E_1,n_2,c_2` and the product `kE`. The G672 sign identity is

\[
\mu(E)\mu(n)=\mu(e)\mu(E_1)\mu(n_2).
\tag{1061.9}
\]

The two copies of `mu(d)` have already cancelled. Therefore the only target-assignment Walsh sign is

\[
\mu(e)=+1\quad\text{for }(p,1),
\qquad
\mu(e)=-1\quad\text{for }(1,p).
\tag{1061.10}
\]

No later argument may revive the spent `mu(d)` sign.

G1004 re-audits the downstream chronology and proves that on matched reduced states the later determinant/reflection variables are built from the common reduced tuple. Hence the reduced root/reflection core is transfer-covariant. This does not imply equality of the complete physical coefficients.

**Classification:** frozen exact input.

---

## 3. Exact zero-extended first-order commutator

For a matched reduced state `eta`, let

- `K_p^-(eta)` be the complete physical coefficient in `(d,e)=(p,1)` after removing only the explicit `+1` Walsh sign and `log k_2`;
- `K_p^+(eta)` be the complete physical coefficient in `(d,e)=(1,p)` after removing only the explicit `-1` Walsh sign and `log(pk_2)`.

Every actual support/localizer/one-count/kappa/root-number/reflection selector remains in `K`. If a physical corner is absent, its coefficient is zero.

With `sigma_eta` denoting the retained reduced sign, direct expansion gives

\[
\begin{aligned}
\mathcal C_p
&=\sum_\eta\sigma_\eta
\left[(\log k_2)K_p^- -\log(pk_2)K_p^+\right]\\
&=\sum_\eta\sigma_\eta(\log k_2)(K_p^- -K_p^+)
-(\log p)\sum_\eta\sigma_\eta K_p^+.
\end{aligned}
\]

This is (1061.1). It separates the real first-order problem into

\[
\mathcal D_p
:=\sum_\eta\sigma_\eta(\log k_2)(K_p^- -K_p^+)
\tag{1061.11}
\]

and

\[
\mathcal L_p
:=-(\log p)\sum_\eta\sigma_\eta K_p^+.
\tag{1061.12}
\]

Even perfect transfer covariance `K_p^-=K_p^+` would kill only `D_p`; the explicit logarithmic defect `L_p` remains. Conversely, controlling `L_p` alone is insufficient while `D_p` is not controlled.

**Classification:** frozen G1004 exact identity, restated in G1061 scope.

---

## 4. New exact completion lemma

Let

\[
m:=kE=c-an.
\tag{1061.13}
\]

For every divisor `E|m`, put `k=m/E`. The elementary Dirichlet-convolution identity gives

\[
\sum_{E\mid m}\mu(E)\log(m/E)=\Lambda(m).
\tag{1061.14}
\]

A direct proof is immediate from `mu * log = Lambda`, but the needed state compatibility can also be checked from the physical variables. Because `(a,c)=1` and `m=c-an`,

\[
(m,c)=(an,c)=(n,c)=q.
\tag{1061.15}
\]

Since `mu(n) != 0`, `q` is squarefree. For every squarefree divisor term with `mu(E) != 0`, the deterministic definitions

\[
d=(E,c),\qquad e=(m/E,c/d)
\]

satisfy

\[
(d,e)=1,\qquad de=q.
\tag{1061.16}
\]

Thus on a fixed `q=p` row every divisor term belongs to one of the two target-prime assignment classes; non-target primes of `E` are carried only by the reduced factors `E_1,k_2`.

Multiplying (1061.14) by the fixed physical `mu(n)` gives (1061.3).

Now suppose `q=p>1` and `Lambda(m) != 0`. Then `m=r^j` for some prime `r`. Since

\[
p=q=(m,c),
\]

`p|m`, hence `r=p`. Therefore

\[
\Lambda(m)=\log p.
\tag{1061.17}
\]

Also `n=p n_2` with `p\nmid n_2`, so

\[
\mu(n)=-\mu(n_2),
\]

and the completed signed residue is

\[
\boxed{\mu(n)\Lambda(m)=-\mu(n_2)\log p.}
\tag{1061.18}
\]

This exactly matches the sign orientation of the first-order logarithmic defect after the G672 target-gcd descent.

The finite checker independently verified the divisor/state algebra for 99,361 physical-style tuples, including 2,233 composite-`q` completed zeros and 2,666 nonzero `q>1` cases, all of which were matching prime powers. Its floating error in (1061.14) was below `1.3e-15`.

The checker is diagnostic; the proof above is exact.

**Classification:** new `proved_lemma` + finite diagnostic.

---

## 5. Why the completion lemma is not an H4 estimate

The strict balanced H4 packet does not contain the unweighted full divisor family in (1061.14). A physical term is schematically

\[
\mu(E)\log(m/E)\,K(E,m/E),
\tag{1061.19}
\]

where `K` contains the actual factor/ratio localizer and the remaining physical selectors. Therefore the H4 sum is a **weighted/truncated** divisor sum, not `Lambda(m)`.

G836 proves the exact guardrail: if the ratio localizer is removed and the complete factorization is restored, the sum simply reconstructs the original von Mangoldt coefficient. That is an algebraic undoing of the H4 decomposition, not a new cancellation theorem inside one strict balanced H4 cell.

This distinction is essential. It forbids the invalid step

\[
\text{complete divisor identity}
\quad\Longrightarrow\quad
\text{strict H4 commutator small}.
\]

The completion lemma instead tells us exactly what a hypothetical complete transport would collapse to, and therefore localizes the failure to the physical truncation/transport coefficient.

**Classification:** exact structural no-go for the naive completion mechanism.

---

## 6. Parent boundary survives restoration of internal cells

Let the physical parent ratio weight be decomposed as

\[
W(z)=\sum_j F_j(z),
\qquad z=\log(k/E).
\]

The prime transfer changes the physical ratio by

\[
z\mapsto z+2\log p.
\tag{1061.20}
\]

G1004 proves that summing the exact cellwise commutators over all internal factor cells cancels the **artificial internal cell boundaries**. What remains is the translation defect of the parent weight itself, together with the explicit `-log p` term.

Thus the hard boundary is not an artifact of a bad smooth partition. It is supported on the zero-extended parent physical support wherever

\[
W(z)\ne W(z+2\log p).
\tag{1061.21}
\]

No frozen theorem shows that this symmetric-difference mass is `L^{-delta}` for all legal prime divisors of the fixed target.

**Classification:** frozen exact boundary identity + unresolved physical estimate.

---

## 7. Smoothness and Fourier geometry do not supply the missing logarithm

G609 gives fixed-polylog mixed seminorms for the legal physical ratio class. But the smallest possible transfer already has

\[
2\log2\approx1.38629,
\]

while the legal ratio cells have `O(1)` width. The displacement is therefore not a small parameter tending to zero with `N`.

Equivalently, on the material Fourier band the first-order translation factor contains

\[
p^{-i\tau}-p^{i\tau},
\]

which may have unit size. The tiny central Fourier window has already been removed in the frozen H4 architecture and cannot control the full punctured material band.

Hence neither a Taylor estimate nor ratio smoothness alone implies

\[
|\mathcal C_p|\ll (\text{natural scale})L^{-\delta}.
\]

This is an architecture obstruction to that proof mechanism, not a lower bound for the true H4 arithmetic.

**Classification:** frozen no-go, independently rechecked in G1061 scope.

---

## 8. The only surviving prime collar is polylogarithmic

G948 supplies an absolute reciprocal state envelope. G1004 combines it with the elementary fixed-target bound

\[
\#\{p\mid c:p\ge P\}\le \frac{\log|c|}{\log P}
\]

to obtain

\[
\sum_{\substack{p\mid c\\p\ge P}}\frac1p
\ll
\frac{\log|c|}{P\log P}.
\tag{1061.22}
\]

After paying the fixed physical logarithmic restoration exponent, choosing

\[
P=L^{B_A},\qquad L=\log N,
\]

with `B_A` sufficiently large makes all prime states `p>=L^{B_A}` arbitrary-log negligible.

No Walsh/Mobius/kappa/root-number sign is spent in this tail deletion. Those signs remain available on the collar

\[
p<L^{B_A}.
\tag{1061.23}
\]

The collar still contains `p=2`, so reciprocal state mass and shift size alone do not close it.

**Classification:** inherited proved component theorem.

---

## 9. Weakest sufficient successor theorem

Let `Omega_p` be the exact zero-extended matched reduced family after all already-certified H4 deletions for each fixed target prime

\[
p\mid c,\qquad p<L^B.
\]

Retain (1061.11)--(1061.12) with the actual integrated physical coefficients. A sufficient theorem is the aggregate fixed-target estimate (1061.4) for some `delta>0` after all fixed restoration budgets are specified.

The important quantifiers are:

1. one fixed adversarial sufficiently large even target `N`;
2. uniform over the complete legal physical outer one-count family and retained H4 cells;
3. exact zero extension at parent support boundaries;
4. every Mobius/kappa/orientation/root-number sign retained in its original chronology until actually used;
5. cancellation across small prime divisors of this same fixed target is allowed;
6. averaging over nearby targets is forbidden.

No frozen theorem proves (1061.4).

**Status:** `OPEN`.

---

## 10. Claim ledger

| Claim | G1061 status |
|---|---|
| Exact `q=p` transfer preserves G672 reduced tuple | frozen proved input |
| Downstream reduced determinant/reflection core is transfer-covariant | frozen G1004 proved input |
| Complete physical coefficients are transfer-covariant | **OPEN / not implied** |
| Exact first-order zero-extended decomposition (1061.1) | frozen G1004 proved lemma |
| Full unweighted divisor completion gives `Lambda(m)` | **NEW PROVED LEMMA** |
| On `q=p`, completed nonzero residue forces `m=p^j` | **NEW PROVED LEMMA** |
| Signed completed residue is `-mu(n_2) log p` | **NEW PROVED LEMMA** |
| Therefore strict balanced H4 commutator is small | **NO; invalid inference** |
| Internal factor-cell boundaries survive full cell restoration | **NO; they telescope** |
| Parent support translation boundary is automatically fixed-log small | **OPEN** |
| G609 smoothness under `2 log p` gives `L^{-delta}` | **NO** |
| Prime tail `p>=L^B` can be deleted absolutely | inherited proved component theorem |
| Polylog-prime first-order physical transfer theorem | **OPEN** |
| Whole H4 | **OPEN** |
| Binary Goldbach | **OPEN** |

---

## Parent-facing promotion statement

> **G1061 prime-collar audit.** The requested fixed-negative-log first-order H4 transfer theorem is not presently proved. For `q=p`, the exact `(p,1)<->(1,p)` transfer preserves the G672 reduced tuple and therefore the downstream reduced determinant/reflection core, but not the complete physical coefficient. The exact zero-extended block remains `D_p+L_p = sum sigma log k_2(K^- - K^+) - (log p)sum sigma K^+`. G1061 adds an exact completion lemma: for `m=kE=c-an`, restoring every squarefree divisor factorization gives `sum_{E|m} mu(E) log(m/E)=Lambda(m)`; on the `q=p` layer the signed completed block is zero unless `m=p^j`, in which case it is `-mu(n_2)log p`, precisely the first-order logarithmic residue. This sharpens rather than removes the obstruction. A strict balanced H4 packet is a weighted/truncated divisor sum, so the completion identity cannot be applied inside it; restoring internal factor cells only telescopes to the parent physical translation boundary, and removing the parent localization merely reverses the H4 decomposition back to von Mangoldt. Fixed shifts `2log p`, including `2log2`, are not small, so G609 smoothness alone gives no `L^{-delta}`. G1004/G948 already delete `p>=L^B`, leaving only the polylog-prime collar. The weakest sufficient successor remains an aggregate fixed-target theorem for the complete zero-extended physical commutator over `p|c, p<L^B`. H4 and binary Goldbach remain open.

\[
\boxed{\textbf{G1061: new exact completion obstruction; requested commutator closure remains OPEN.}}
\]
