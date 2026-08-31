# G703 RESULT — strict-blind duplicate PASS for the U1 Stage-A constant material-residue projection obstruction

Date: 2026-08-31
Durable child: `goldbach-g703-260831`
Logical session: `s_46ad6dfda53914c0da62e514`

## Verdict

\[
\boxed{\textbf{STRICT-BLIND DUPLICATE PASS for G688 / Route346.}}
\]

Starting only from hostile-certified Route342 and its pre-fence ancestry, G703 independently derives the exact constant projection of the finite low-prime affine singular product on the physical primitive material residue space for fixed bounded nonzero
\[
c=k/e.
\]
The blind provisional was frozen read-only before G688, Route347, Route352, Route346, or derivatives were read.

The result is that deleting every zero-mean local/Ramanujan mode is **not sufficient** for Stage A. A same-order constant material-residue projection survives:
\[
\boxed{
\mathfrak A_{\mathcal P}(c)
=2
\prod_{\substack{\ell\in\mathcal P\\\ell\mid c}}
\frac{\ell}{\ell-1}
\prod_{\substack{\ell\in\mathcal P\\\ell\nmid c}}
\frac{\ell^2}{\ell^2-1},
}
\tag{703.1}
\]
where `P` is any finite set of unconditioned odd low primes below the macroscopic residual/hard-prime windows. Already-conditioned odd primes are omitted consistently. In Route316's flat normalization parity is retained and supplies the leading factor `2`; if a different normalization separately conditions parity, that leading factor is omitted.

Therefore the finite low-mode Stage-A arithmetic main splits exactly as
\[
\boxed{
\mathcal M_{\rm arith}^{\mathcal P}
=
\sum_c \bigl(\mathfrak A_{\mathcal P}(c)-1\bigr)X_c
+
\mathcal M_{\rm cent}^{\mathcal P},
}
\tag{703.2}
\]
with
\[
\boxed{
X_c=
\sum_{\omega:\,c_\omega=c}
W_\omega\mathcal V_{E,\omega}.
}
\tag{703.3}
\]
Only `O(1)` bounded nonzero values of `c` occur on the equality packet.

Thus even an ideal theorem eliminating every nonconstant low-prime/Ramanujan mode leaves
\[
\boxed{
\bigl(\mathfrak A_{\mathcal P}(c)-1\bigr)X_c,
}
\tag{703.4}
\]
a fixed nonzero multiple of the signed physical volume. The exact remaining zero-mode Stage-A theorem is therefore a fixed-log signed estimate for each `X_c`; no positive local-mode estimate can replace it.

G703 additionally records the exact finite-product centered variance, sharpening the already summable one-prime variance statement.

No whole U1 deletion follows. **Goldbach remains OPEN.**

---

## 1. Exact inherited affine geometry

On a legal nonzero-shift U1 cell,
\[
e=(h_1,h_2),\qquad h_i=e a_i,
\qquad (a_1,a_2)=1,
\qquad c=k/e\ne0.
\tag{703.5}
\]
On the Route316 prime-residual packet,
\[
A=a_2r_1,
\qquad B=a_1r_2,
\qquad C=cn,
\tag{703.6}
\]
with
\[
Ap_1-Bp_2=C,
\qquad (A,B)=1,
\qquad (AB,C)=1,
\qquad 2\mid ABC.
\tag{703.7}
\]
The residual primes `r_i` and hard prime `n` are macroscopic. Every low prime considered below is therefore different from them, so multiplication by `r_i` is a unit permutation modulo that low prime. Consequently the residue counting may be written equivalently in `(A,B)` or in the physical primitive material coordinates `(a_1,a_2)`. The latter is the preferred notation.

The exact physical coefficient before positivity remains
\[
W_{12}=c_{h_1}\overline{c_{h_2}}
\mu(r_1)\mu(r_2)
 w_n(h_1,r_1,p_1)
\overline{w_n(h_2,r_2,p_2)},
\tag{703.8}
\]
with all one-count, smooth, gcd, reciprocity and fixed-target factors retained. No sign is recovered after positivity.

The hostile-certified local factor is
\[
\sigma_\ell(A,B,C)=
\begin{cases}
\ell/(\ell-1),&\ell\mid ABC,\\
\ell(\ell-2)/(\ell-1)^2,&\ell\nmid ABC,
\end{cases}
\tag{703.9}
\]
and admissibility gives `sigma_2=2`.

---

## 2. Exact primitive material residue space

Fix an odd low prime `ell`, outside the already-conditioned set and below all macroscopic residual/hard-prime windows.

### 2.1 `ell` does not divide `c`

Because `(a_1,a_2)=1`, the exact primitive residue space is
\[
\boxed{
\mathcal D_\ell(c)
=\{(a_1,a_2)\bmod\ell:(a_1,a_2)\ne(0,0)\}.
}
\tag{703.10}
\]
It has `ell^2-1` points. Exactly `2(ell-1)` have one zero coordinate, and `(ell-1)^2` have neither zero.

### 2.2 `ell` divides `c`

Now `ell|C`. The condition `(AB,C)=1` forces both material coordinates to be units:
\[
\boxed{
\mathcal D_\ell(c)=(\mathbb F_\ell^\times)^2.
}
\tag{703.11}
\]

### 2.3 Parity

The giant primes and `n` are odd. From
\[
Ap_1-Bp_2=cn
\]
and `(AB,C)=1`:

- if `2|c`, both material slopes are odd;
- if `c` is odd, exactly one material slope is even.

Hence every populated primitive parity class has
\[
\boxed{\sigma_2=2}
\tag{703.12}
\]
with no parity fluctuation.

These are exact local residue spaces; no probabilistic heuristic is used.

---

## 3. One-prime constant projection and centered variance

### 3.1 Odd `ell` not dividing `c`

On the one-zero residue pairs,
\[
\sigma_\ell=\frac\ell{\ell-1};
\]
on the unit-unit pairs,
\[
\sigma_\ell=\frac{\ell(\ell-2)}{(\ell-1)^2}.
\]
Therefore
\[
\boxed{
\mu_\ell(c):=\mathbb E_{\mathcal D_\ell}\sigma_\ell
=\frac{\ell^2}{\ell^2-1}>1.
}
\tag{703.13}
\]

Let
\[
I_\ell=\mathbf 1_{\ell\mid a_1}+\mathbf 1_{\ell\mid a_2}.
\]
On the primitive space `I_ell` is `0` or `1`, with
\[
\mathbb E I_\ell=\frac2{\ell+1}.
\]
The exact centered identity is
\[
\boxed{
\sigma_\ell-\mu_\ell
=\frac\ell{(\ell-1)^2}
\left(I_\ell-\frac2{\ell+1}\right).
}
\tag{703.14}
\]
Hence
\[
\boxed{
\operatorname{Var}(\sigma_\ell)
=\frac{2\ell^2}{(\ell-1)^3(\ell+1)^2}
\asymp\frac2{\ell^3}.
}
\tag{703.15}
\]
The relative variance is especially simple:
\[
\boxed{
\frac{\operatorname{Var}(\sigma_\ell)}{\mu_\ell^2}
=\frac{2}{\ell^2(\ell-1)}.
}
\tag{703.16}
\]
Thus the centered odd-prime variances are summable.

### 3.2 Odd `ell` dividing `c`

The factor is constant on the exact residue space:
\[
\boxed{
\mu_\ell(c)=\frac\ell{\ell-1},
\qquad
\operatorname{Var}(\sigma_\ell)=0.
}
\tag{703.17}
\]

### 3.3 Parity

Likewise
\[
\boxed{
\mu_2=2,
\qquad
\operatorname{Var}(\sigma_2)=0.
}
\tag{703.18}
\]
Parity is entirely a constant mode. Relative to the flat uniform model it already contributes an exact `+1` to `S-1`.

---

## 4. Finite CRT constant projection and exact product variance

Let `P` be a finite set of unconditioned odd low primes. CRT makes the primitive material residue measure a product measure. Multiplying the one-prime means gives (703.1).

For the genuinely variable primes
\[
\mathcal V(c)=\{\ell\in\mathcal P:\ell\nmid c\},
\]
define
\[
Y_\ell=\frac{\sigma_\ell-\mu_\ell}{\mu_\ell}.
\]
Then
\[
\mathbb E Y_\ell=0,
\qquad
\mathbb E Y_\ell^2=\frac{2}{\ell^2(\ell-1)},
\tag{703.19}
\]
and exactly
\[
\boxed{
\mathfrak S_{\mathcal P}
=\mathfrak A_{\mathcal P}(c)
\prod_{\ell\in\mathcal V(c)}(1+Y_\ell).
}
\tag{703.20}
\]
The subset products
\[
\prod_{\ell\in J}Y_\ell
\]
are mutually orthogonal under the CRT product measure. Consequently
\[
\boxed{
\operatorname{Var}(\mathfrak S_{\mathcal P})
=
\mathfrak A_{\mathcal P}(c)^2
\left[
\prod_{\substack{\ell\in\mathcal P\\\ell\nmid c}}
\left(1+\frac{2}{\ell^2(\ell-1)}\right)-1
\right].
}
\tag{703.21}
\]
This exact finite-product variance is a G703 refinement. It makes the summable-variance statement transparent: adding more centered low-prime modes does not create a logarithmically divergent variance reservoir.

---

## 5. Constant plus nonconstant local-mode decomposition

Expanding (703.20),
\[
\boxed{
\mathfrak S_{\mathcal P}
=\mathfrak A_{\mathcal P}(c)
+
\mathfrak A_{\mathcal P}(c)
\sum_{\emptyset\ne J\subseteq\mathcal V(c)}
\prod_{\ell\in J}Y_\ell.
}
\tag{703.22}
\]
Every term in the sum has zero primitive-material mean. Therefore the exact constant projection is `A_P(c)` and all remaining terms are nonconstant centered modes.

Subtracting the flat principal `1` gives
\[
\mathfrak S_{\mathcal P}-1
=
\bigl(\mathfrak A_{\mathcal P}(c)-1\bigr)
+F_{\mathcal P}^{\circ},
\qquad
\mathbb E F_{\mathcal P}^{\circ}=0.
\tag{703.23}
\]
Multiplying by the exact physical coefficient and volume yields (703.2).

This proves the requested obstruction: **even perfect elimination of every nonconstant local/Ramanujan mode leaves a same-order signed volume**. In Route316's flat normalization,
\[
\mathfrak A_{\mathcal P}(c)\ge2,
\]
so
\[
\mathfrak A_{\mathcal P}(c)-1\ge1.
\]
If parity is separately conditioned away, the leading `2` is omitted, but every retained odd low-prime mean in (703.13)/(703.17) is still greater than one. The obstruction is therefore not merely a parity artifact.

---

## 6. Exact remaining Stage-A theorem

Assume the centered local/Ramanujan obligation has been solved. Then the exact remaining theorem is the zero-mode signed-volume estimate:

> **A0 — constant material-residue projection theorem.** For every bounded nonzero physical `c=k/e`, uniformly at fixed adversarial even `N` and on every fixed normalized U1 prime-residual cell, prove for some fixed `delta>0`
> \[
> \boxed{
> |X_c|
> =
> \left|
> \sum_{\omega:c_\omega=c}
> W_\omega\mathcal V_{E,\omega}
> \right|
> \ll
> Q_0P(\log N)^{-4-\delta}.
> }
> \tag{703.24}
> \]

Equivalently one may retain the exact fixed multiplier and bound
\[
\left|
(\mathfrak A_{\mathcal P}(c)-1)X_c
\right|
\ll Q_0P(\log N)^{-4-\delta}.
\tag{703.25}
\]
Because only `O(1)` values of `c` occur, summing over `c` costs no logarithm.

For the **full** Stage-A problem one also needs the centered-mode theorem
\[
\mathcal M_{\rm cent}^{\mathcal P}
\ll Q_0P(\log N)^{-4-\delta}
\tag{703.26}
\]
uniformly through a low-prime truncation whose tail is already fixed-log small by Route342/G682 arithmetic bookkeeping. G703 proves neither (703.24) nor (703.26); it proves that (703.24) cannot be omitted.

Route335 supplies no free algebraic logarithm: root-number reassembly is exact and the literal diagonal cannot be reused on this nonzero-shift family.

---

## 7. Strict-blind comparison

The blind provisional was frozen read-only at SHA-256

`709f1fc1cd8980b67ce7f47e7c0d211bc5f21323d149083d4e31a09ada045655`

before reading G688, Route346, Route347, Route352, or their derivatives.

Post-freeze comparison gives:

1. **G688 exact agreement.** The independent local spaces, means, centered formula, variance, parity constant mode, CRT projection, and A0 successor theorem agree exactly with G688.
2. **Notation refinement only.** G703's provisional wrote the local domain in `(A,B)`. G688 writes it in physical `(a_1,a_2)`. For low primes below the residual windows, `A=a_2r_1` and `B=a_1r_2` differ by unit multipliers, so the counting is exactly equivalent.
3. **Route346 replay gate: PASS.** Route346 states that an independent replay is required before promotion. G703 supplies that strict-blind replay and finds no flaw.
4. **Route347 is disjoint Stage B.** Its sub-square-root shift / anisotropic ternary theorem target begins only after exact Stage-A arithmetic centering. G703 neither proves nor refutes that Stage-B target.
5. **Route352 scope is correct.** Its partial frontier says the Stage-A constant projection is a separate obligation and Stage B still needs a fifth log. G703 confirms the Stage-A part.

Thus the parent-facing classification is:
\[
\boxed{\textbf{Route346 candidate survives strict-blind independent replay.}}
\]
A parent integrator may promote it; this child does not edit shared synthesis.

---

## 8. Diagnostics and provenance

`outputs/G703/checker.py` uses dependency-free exact rational arithmetic and verifies:

- all one-prime mean formulas;
- all one-prime variance formulas;
- relative variance `2/(ell^2(ell-1))`;
- parity constant mode;
- finite CRT product mean;
- exact product second moment / variance (703.21);
- centered indicator identity (703.14).

Latest output:

```text
LOCAL_MEAN_VARIANCE=PASS
FINITE_PRODUCT_PROJECTION_VARIANCE=PASS
CENTERED_INDICATOR_FORMULA=PASS
ALL_G703_CHECKS_PASS
```

Finite checks are diagnostic only; the promoted claims above have exact counting/CRT proofs.

No new external theorem is imported positively in G703. The new claims are elementary algebra and finite residue counting on hostile-certified Route342 geometry, so no new primary-theorem interface is required.

## 9. Classification

- strict blind fence / frozen provisional: **PASS**;
- exact primitive material residue space: **proved_lemma**;
- odd-prime constant projection: **proved_lemma**;
- centered one-prime formula: **proved_lemma**;
- centered local variance: **proved_lemma**;
- finite product constant projection: **proved_lemma**;
- exact finite product variance (703.21): **proved_lemma / G703 refinement**;
- parity entirely constant: **proved_lemma**;
- all nonconstant modes removed still leaves same-order signed volume: **proved_lemma**;
- G688 / Route346 independent replay: **STRICT-BLIND PASS**;
- A0 zero-mode fixed-log estimate: **OPEN**;
- A1 centered-mode fixed-log estimate: **OPEN**;
- full Stage A: **OPEN**;
- Stage B: **OPEN**;
- U1 / Goldbach: **OPEN**.

No Lean/lake was used. No push was performed.

**Goldbach remains OPEN.**
