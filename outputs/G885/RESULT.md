# G885 RESULT — target-gcd Walsh projection and two-dimensional divisor-lattice Gram for the fixed-master H4 reflection

Date: 2026-09-01  
Task: `G885`  
Durable session: `s_1711a05d68ba60111e88227b`

## Executive verdict

\[
\boxed{\textbf{NEW EXACT SIGN COMPRESSION + SHARPER DISPERSION GEOMETRY; NO FIXED-LOG H4 CLOSURE.}}
\]

G885 starts from frozen/hash-valid G834 and attacks the single fixed-master Liouville reflection on the physical divisor-dilated root lattices without averaging the Goldbach target.

It does **not** prove the requested fixed negative power of `log N`, does not close H4, and does not prove Goldbach.

It proves two exact structural statements that sharpen the remaining theorem target.

First, the surviving target-gcd sign `mu(e)` has an exact Walsh interpretation.  Fix a squarefree target-gcd product

\[
q=de.
\]

For every prime divisor of `q`, the deterministic G672 state assigns that prime either to `d` or to `e`.  If the complete physical scalar contribution of the assignment `S subset P(q)` is denoted by `A_q(S)` (and is set to `0` when that assignment has no legal physical state), then the whole signed `q`-block is exactly

\[
\boxed{
\mathcal H_q
=\sum_{S\subseteq P(q)}(-1)^{|S|}A_q(S).
}
\tag{885.1}
\]

Thus `mu(e)` is the **top Walsh character** of the `d/e` assignment cube.  If `omega(q)=k`, then

\[
\boxed{
\mathcal H_q=(-1)^k
\Delta_{p_1}\cdots\Delta_{p_k}A_q(\varnothing),
}
\tag{885.2}
\]

where `Delta_p F(S)=F(S union {p})-F(S)`.

Consequently every assignment-independent term, and more generally every multilinear assignment component of degree `< omega(q)`, cancels exactly.  In the ideal perfectly covariant model `A_q(S)=A_q` for every assignment,

\[
\boxed{
\mathcal H_q=0\quad(q>1),
\qquad
\mathcal H_1=A_1.
}
\tag{885.3}
\]

This is both a positive compression and a no-go.  A perfect use of the surviving physical `mu(e)` sign can annihilate every nontrivial target-gcd layer, but **it can never remove the `q=1` master lattice**, where `d=e=1` and the sign is `+1`.  Hence target-gcd Mobius covariance alone cannot close H4 uniformly in the fixed adversarial target.

Second, the natural dispersion geometry for the H4 autocorrelation is genuinely two-dimensional.  For a residue lattice

\[
\mathcal L_{m,r}(X)
:=\{(x,y)\in[1,X]^2:
 x\equiv r\pmod m,
 y\equiv r\pmod m\},
\]

two compatible lattices have normalized asymptotic Gram coefficient

\[
\boxed{
\rho_2(m_1,m_2)
=\frac{(m_1,m_2)^2}{m_1m_2},
}
\tag{885.4}
\]

rather than the one-dimensional coherence `(m1,m2)/sqrt(m1 m2)`.  In the ideal common-`P` divisor family

\[
m_q=2Pq,\qquad q\mid c,\quad c\text{ squarefree},
\]

the exact model row sum is

\[
\boxed{
\sum_{q'\mid c}
\frac{(q,q')^2}{qq'}
=
\prod_{p\mid c}\left(1+\frac1p\right)
=
\sum_{d\mid c}\frac1d
\le 1+\log c.
}
\tag{885.5}
\]

Thus, **after one has a genuinely centered two-point lattice family and a common-`P` subfamily**, Schur/large-sieve geometry costs only a fixed logarithm; there is no `tau(c)` or generic `N^{o(1)}` loss in this ideal pair-lattice Gram.

However (885.5) is not the desired arithmetic cancellation.  The actual H4 moduli are

\[
\boxed{m_\omega=2q_\omega P_\omega,}
\tag{885.6}
\]

with state-dependent `P_omega`, residue, interval, localizers, one-count, kappa/root-number coefficient and outer signs.  More importantly, a positive Gram/large-sieve step erases the very `mu(e)` and other outer signs that (885.1) preserves.  It also leaves the coherent `q=1` master-lattice contribution untouched.

The sharp successor problem therefore splits into two logically different estimates:

1. a **`q=1` fixed-master reflection theorem** for the physical master lattice, using Liouville arithmetic or other retained outer signs;
2. a **top-Walsh covariance theorem** for `q>1`, bounding the actual highest-order `d/e` assignment derivative before positivity.

The two-dimensional divisor-lattice Gram can be used only after an exact centering/covariance reduction that respects those physical coefficients.

No audited theorem in the frozen input packet proves either required estimate.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen inputs and dependency gate

The positive project inputs used by G885 are frozen/hash-valid:

- G834 `RESULT.md`: `48ab1c7801a7caa15163e9402d5e3c1a96621b7551fb22ac5c8e11459eff251b`;
- G729 `RESULT.md`: `61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370`;
- G672 `RESULT.md`: `60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966`.

G834 gives the exact master-target lift.  For one deterministic G672 state, put

\[
q=de\mid c,
\qquad
\mathscr R_c(n)=\lambda(n)\lambda(2c-n),
\]

and let G729's root data be `x_0,P`.  Then

\[
R_{2c/q}(x)=R_{2c}(qx)
\]

and

\[
\boxed{
B_\omega(t)
=\mathscr R_c(r_\omega-m_\omega t),
\qquad
r_\omega=q_\omega x_{0,\omega},
\quad
m_\omega=2q_\omega P_\omega.
}
\tag{1.1}
\]

The four-endpoint sign in the determinant pair is

\[
B_\omega(t)B_\omega(t+s).
\tag{1.2}
\]

Every physical Fourier/localizer, squarefree/gcd selector, one-count, kappa/orientation/root-number factor and surviving Mobius sign remains in the outer kernel.

G672 proves the exact target-gcd chronology

\[
d=(E,c),\qquad e=(k,c/d),\qquad q=de=(kE,c)=(n,c),
\tag{1.3}
\]

and, on physical nonzero Mobius support,

\[
\boxed{
\mu(E)\mu(n)
=\mu(e)\mu(E_1)\mu(n_2).
}
\tag{1.4}
\]

The two `mu(d)` copies have already become `mu(d)^2=1`; that sign is spent.  The single `mu(e)` is still physical and is the sign exploited below.

### Dispatch-time unfinished siblings

The G885 task explicitly warned about G824 and G830.

At G885's dependency gate on 2026-09-01:

- G824 had become frozen/read-only and hash-valid (`728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`), but it is an M2 reciprocal-phase task and is not used positively here;
- G830 still had no `RESULT.sha256` and its `RESULT.md` was not frozen/read-only.  G885 did not read or use G830 positively.

No unfinished sibling is used as evidence.

---

## 2. Exact target-gcd assignment cube

Because G672 works on squarefree Mobius support and `(d,e)=1`, a fixed squarefree product

\[
q=de
\]

has a canonical Boolean assignment cube.

Write

\[
q=p_1\cdots p_k.
\]

For a subset `S subset {1,...,k}`, define

\[
e_S:=\prod_{i\in S}p_i,
\qquad
d_S:=q/e_S.
\tag{2.1}
\]

Then

\[
\mu(e_S)=(-1)^{|S|}.
\tag{2.2}
\]

Let `A_q(S)` be the **complete scalar contribution after all internal variables of the physical `(d_S,e_S)` state have been summed**, but before the outer `mu(e_S)` sign is discarded.  If that assignment has no legal physical state, put `A_q(S)=0`.  This convention makes the full Boolean cube exact without inventing any tuple or multiplicity.

Grouping the physical H4 sum by `q` gives (885.1):

\[
\mathcal H_q
=\sum_{S}(-1)^{|S|}A_q(S).
\]

No positivity has been taken.

**Classification:** `proved_lemma / exact sign reorganization`.

---

## 3. `mu(e)` is the top Walsh character

Define the forward assignment difference

\[
\Delta_iF(S):=F(S\cup\{i\})-F(S)
\qquad(i\notin S).
\tag{3.1}
\]

The standard finite-difference expansion is elementary:

\[
\Delta_1\cdots\Delta_kF(\varnothing)
=
\sum_{S\subseteq[k]}
(-1)^{k-|S|}F(S).
\tag{3.2}
\]

Multiplying by `(-1)^k` gives

\[
\boxed{
\sum_{S\subseteq[k]}(-1)^{|S|}F(S)
=(-1)^k\Delta_1\cdots\Delta_kF(\varnothing).
}
\tag{3.3}
\]

Taking `F=A_q` proves (885.2).

Equivalently, if the function on the assignment cube is written in its multilinear form

\[
F(z_1,\ldots,z_k)
=
\sum_{J\subseteq[k]}c_J\prod_{j\in J}z_j,
\qquad z_i\in\{0,1\},
\tag{3.4}
\]

then (3.3) kills every `c_J` with `|J|<k` and keeps only the full interaction coefficient `c_[k]`, up to sign.

Therefore the physical target-gcd sign does not act as vague random Mobius noise.  It is an exact **highest-order assignment-covariance projector**.

**Classification:** `proved_lemma / new theorem-facing sign compression`.

---

## 4. Exact covariance cancellation and the unavoidable `q=1` block

For `q>1`,

\[
\sum_{S\subseteq P(q)}(-1)^{|S|}
=(1-1)^{\omega(q)}=0.
\tag{4.1}
\]

Hence for any scalar reference `C_q`,

\[
\boxed{
\mathcal H_q
=
\sum_S(-1)^{|S|}\bigl(A_q(S)-C_q\bigr)
\qquad(q>1).
}
\tag{4.2}
\]

One may take `C_q` to be an average, a distinguished assignment, or a model common kernel.  Equation (4.2) is exact and shows that only **failure of covariance across `d/e` assignments** survives.

In particular, in the ideal model

\[
A_q(S)\equiv C_q,
\]

one gets exact annihilation for every `q>1`.

But for `q=1`, there is only

\[
d=e=1,
\qquad
\mu(e)=1,
\]

and therefore

\[
\boxed{\mathcal H_1=A_1.}
\tag{4.3}
\]

This gives a rigorous limitation:

> No argument whose only cancellation source is the target-gcd sign `mu(e)` can prove a uniform H4 saving unless it separately controls the `q=1` physical master-lattice contribution.

Other outer physical signs remain available and may still cancel `q=1`; G885 does not claim otherwise.

**Classification:** `proved exact no-go for mu(e)-only closure`.

---

## 5. Why actual H4 is not yet the covariant cube

Equation (4.2) is useful only if one can bound the assignment defects.

The G672/G729/G834 state data are not presently covariant under moving one prime of `q` from `d` to `e`:

- the descended scales are
  \[
  K'=K/e,
  \qquad E'=E_0/d,
  \qquad Y'=Y/(de),
  \]
  so `d` and `e` enter asymmetrically;
- the ratio phase carries
  \[
  (e/d)^{i\tau};
  \]
- the logarithmic coefficient contains `log(e k_2)`;
- legal root residues and intervals move;
- `P_omega`, hence `m_omega=2qP_omega`, is state-dependent;
- localizer/tensor data, one-count, kappa/root-number factors and primitive selectors remain attached.

Therefore replacing every `A_q(S)` by one common complete convolution would be illegal.  The exact new theorem target is to control the top discrete derivative in (885.2) **with these differences attached**.

A sufficient form is

\[
\boxed{
\left|
\sum_{\substack{q\mid c\\q>1}}
(-1)^{\omega(q)}
\Delta_{p_1}\cdots\Delta_{p_{\omega(q)}}A_q(\varnothing)
\right|
\ll
\mathfrak S_{>1}L^{-\delta}
}
\tag{5.1}
\]

for some fixed `delta>0`, where the differences mean the actual physical assignment changes, not an artificial relabeling.

No frozen theorem proves (5.1).

---

## 6. Two-dimensional pair-lattice Gram

The reflection autocorrelation is a two-point object.  This improves the **geometry** of modulus dispersion compared with a one-point progression.

For integers `m>=1`, residues `r`, and `X>=1`, define

\[
\mathcal L_{m,r}(X)
=
\{(x,y):1\le x,y\le X,
\ x\equiv y\equiv r\pmod m\}.
\tag{6.1}
\]

Let two congruence systems `(m_1,r_1)` and `(m_2,r_2)` be compatible.  Put

\[
l=[m_1,m_2].
\]

In one coordinate the simultaneous congruences select one residue modulo `l`, so

\[
\#\{x\le X:x\equiv r_i\pmod{m_i},\ i=1,2\}
=
\frac Xl+O(1).
\tag{6.2}
\]

Therefore

\[
\#(\mathcal L_{m_1,r_1}(X)\cap
\mathcal L_{m_2,r_2}(X))
=
\frac{X^2}{l^2}
+O\!\left(\frac Xl+1\right).
\tag{6.3}
\]

If the residues are incompatible, the intersection is empty.

Also

\[
\#\mathcal L_{m_i,r_i}(X)
=
\frac{X^2}{m_i^2}
+O\!\left(\frac X{m_i}+1\right).
\tag{6.4}
\]

Hence, away from boundary-dominated degenerate boxes, the normalized Gram coefficient is

\[
\boxed{
\rho_2(m_1,m_2)
=
\frac{m_1m_2}{[m_1,m_2]^2}
=
\frac{(m_1,m_2)^2}{m_1m_2}.
}
\tag{6.5}
\]

This is the square of the usual one-dimensional divisibility-lattice coherence.

**Classification:** `proved_lemma / exact asymptotic lattice geometry`.

---

## 7. Harmonic row sum on an ideal common-`P` divisor family

Suppose temporarily that a physical subfamily has one common `P` and compatible residues, so

\[
m_q=2Pq,
\qquad q\mid c,
\]

with `c` squarefree.  Then the common factor `2P` cancels from (6.5), leaving

\[
\rho_2(q,q')=
\frac{(q,q')^2}{qq'}.
\tag{7.1}
\]

Fix `q|c`.  Since `c` is squarefree, summing over all `q'|c` factors prime by prime.  For each `p|c`, whether `p|q` or not, the two choices `p|q'` and `p not|q'` contribute local weights `1` and `1/p` in some order.  Hence

\[
\boxed{
\sum_{q'\mid c}
\frac{(q,q')^2}{qq'}
=
\prod_{p\mid c}\left(1+\frac1p\right).
}
\tag{7.2}
\]

The right side is independent of `q`.  Because `c` is squarefree,

\[
\prod_{p\mid c}\left(1+\frac1p\right)
=
\sum_{d\mid c}\frac1d
\le
\sum_{1\le d\le c}\frac1d
\le 1+\log c.
\tag{7.3}
\]

Thus Schur's test gives an `O(1+log c)` model operator norm for this normalized pair-lattice Gram.

This is a genuine geometric improvement over the one-coordinate divisor-lattice Gram: the local off-diagonal factor is `1/p`, not `1/sqrt(p)`.

But (7.2) is only a **common-`P`, centered/normalized comparison interface**.  It is not yet an estimate for the physical H4 sum.

**Classification:** `proved_lemma / new large-sieve geometry`.

---

## 8. Why the Gram improvement still gives no fixed-log cancellation

There are four independent obstructions.

### 8.1 `P_omega` is not fixed

The actual modulus is `2q_omega P_omega`, and the frozen packet provides no theorem reducing the whole physical outer family to boundedly many common-`P` groups with the row sum (7.2).  Repeated or highly coherent physical moduli may still have large multiplicity.

### 8.2 Positive Gram bounds erase the useful signs

A Schur/Cauchy/large-sieve estimate is a positive quadratic bound.  If taken before exploiting (885.1), it discards `mu(e)` and the other physical kappa/root-number/Mobius signs.  Those signs cannot then be reused.

### 8.3 Geometric near-orthogonality is not arithmetic cancellation

Even a perfectly orthogonal family of progression indicators does not force

\[
\mathscr R_c(n)=\lambda(n)\lambda(2c-n)
\]

to have small mean on one fixed adversarial lattice.  The comparison sequence `mathscr R_c(n)=1` saturates the coherent direction.  This is the same zero-mode obstruction already exposed in G729/G834, now in pair-lattice language.

### 8.4 `q=1` survives every target-gcd Walsh cancellation

Even a hypothetical perfect covariance theorem killing all `q>1` leaves the master state `d=e=q=1`.  Any full proof must obtain cancellation there from Liouville arithmetic, a different retained physical sign, or an exact physical centering whose removed main term is itself controlled.

Therefore (7.2) should be viewed as a tool for a **centered remainder after sign-preserving reduction**, not as the missing theorem itself.

---

## 9. Sharpened successor theorem

Write the exact physical H4 master-coordinate contribution as

\[
\mathcal H
=
\mathcal H_1+
\sum_{\substack{q\mid c\\q>1}}\mathcal H_q,
\tag{9.1}
\]

with `H_q` defined by (885.1).

A clean sufficient replacement for G834's single theorem target is the following two-gate statement.

### Gate A — master-lattice theorem

For the complete physical `q=1` family,

\[
\boxed{
|\mathcal H_1|
\ll
\mathfrak S_1L^{-\delta}.
}
\tag{9.2}
\]

This is a genuinely fixed-target Corradi--Katai/reflection estimate.  Target-gcd Mobius cancellation is unavailable here.

### Gate B — top-Walsh covariance theorem

For the `q>1` physical family,

\[
\boxed{
\left|
\sum_{q>1}
(-1)^{\omega(q)}
\Delta_{p_1}\cdots\Delta_{p_{\omega(q)}}A_q(\varnothing)
\right|
\ll
\mathfrak S_{>1}L^{-\delta}.
}
\tag{9.3}
\]

The estimate may use the two-dimensional Gram geometry of Sections 6--7 **after** the differences and other outer signs have been preserved legally.

Together (9.2)--(9.3), with the inherited fixed-log restoration budgets, would imply the G834 H4 saving.

Neither gate is proved here.

---

## 10. Diagnostic checks

`outputs/G885/CHECKER.py` is stdlib-only and checks:

1. `sum_{de=q} mu(e)=0` for nontrivial squarefree `q` and `=1` for `q=1`;
2. the top-Walsh / repeated finite-difference identity (885.2);
3. annihilation of lower-degree assignment polynomials;
4. the exact divisor Gram row identity (7.2);
5. the common-`P` invariance of that row sum;
6. finite-box two-dimensional congruence intersections against the `gcd^2/(m_1m_2)` asymptotic model.

The finite checks are diagnostic only.  Equations (885.1)--(885.5) have direct algebraic/counting proofs above.

---

## 11. Claim ledger

| Claim | G885 status |
|---|---|
| G834 fixed-master lift | frozen/hash-valid input |
| G729 reflection autocorrelation | frozen/hash-valid input |
| G672 target-gcd sign chronology | frozen/hash-valid input |
| `mu(e)` is the top Walsh character of fixed-`q` assignments | **proved_lemma / new** |
| assignment-independent `q>1` contribution cancels exactly | **proved_lemma / new** |
| all assignment degree `< omega(q)` components cancel | **proved_lemma / new** |
| target-gcd `mu(e)` can cancel `q=1` | **NO / exact no-go** |
| normalized two-point lattice coherence is `gcd^2/(m_1m_2)` | **proved_lemma / new** |
| common-`P` divisor pair-lattice Gram row is `prod(1+1/p)` | **proved_lemma / new** |
| that row is at most `1+log c` | **proved_lemma** |
| physical H4 family has one common `P` | **not proved / generally false as stated** |
| positive large sieve may discard `mu(e)` and later reuse it | **NO** |
| Gate A `q=1` master-lattice saving | **OPEN** |
| Gate B top-Walsh covariance saving | **OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Provenance and external-theorem note

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
bfe72981dee4965e5e2cb6fc15d0b60178009cb775b4c90f1e7d522f4d261069  tasks/G885.md
48ab1c7801a7caa15163e9402d5e3c1a96621b7551fb22ac5c8e11459eff251b  outputs/G834/RESULT.md
61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370  outputs/G729/RESULT.md
60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966  outputs/G672/RESULT.md
```

No external theorem is used positively in a new G885 estimate.  The result is algebraic/lattice-geometric and depends only on frozen project identities plus elementary finite-difference and congruence counting.  Therefore no external literature status claim is required for the new lemmas.

No Lean/lake was used.  No push was performed.  All writes are confined to `outputs/G885`.

---

## Bottom line

G834 reduced ordinary H4 to one master reflection sequence sampled on divisor-dilated root lattices.  G885 identifies exactly what the surviving target-gcd sign can do there.

For fixed `q=de`, `mu(e)` is not a heuristic source of randomness: it is the highest Walsh character on the prime-assignment cube.  It annihilates every lower-order assignment-covariant component, but it leaves the top covariance defect.  In the perfectly covariant limit it kills every `q>1` block and **necessarily leaves the `q=1` master lattice**.

At the same time, the autocorrelation's two-dimensional lattice geometry has squared gcd coherence, and an ideal common-`P` divisor family has only harmonic-divisor Gram row

\[
\prod_{p\mid c}(1+1/p)\le1+\log c.
\]

So sparse-modulus dispersion is not hopeless geometrically.  The missing theorem is more specific: first preserve and exploit the top-Walsh physical covariance, then use pair-lattice dispersion on a genuinely centered remainder, while separately proving cancellation on the unavoidable `q=1` fixed-master lattice.

\[
\boxed{\textbf{H4 remains OPEN. Goldbach remains OPEN.}}
\]
