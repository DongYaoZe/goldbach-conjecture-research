# G688 RESULT — U1 affine singular-series Stage-A low-mode projection and constant-mode obstruction

Date: 2026-08-31  
Durable child: `goldbach-g688-260831`  
Logical session: `s_444c7495dd367e58f79ca203`

## Verdict

**PARTIAL NEGATIVE / SHARPENED STRUCTURAL REDUCTION. No fixed-log Stage-A saving is proved.**

G688 attacks the signed U1 affine singular-series arithmetic main

\[
\mathcal M_{\rm arith}
=\sum_\omega W_\omega
\bigl(\mathfrak S(A_\omega,B_\omega,C_\omega)-1\bigr)
\mathcal V_\omega.
\tag{0.1}
\]

The main new result is an exact low-prime decomposition showing that a natural strategy — kill all nonprincipal Ramanujan/residue modes by signed large sieve or dispersion — is **not sufficient**. Even after every zero-mean low-prime mode is removed, a same-order **constant material-residue projection** survives.

For a bounded nonzero shift quotient
\[
c=k/e,\qquad e=(h_1,h_2),\qquad h_i=e a_i,\qquad(a_1,a_2)=1,
\]
and any finite set `P` of unconditioned odd low primes, the exact constant projection of the truncated affine singular product over the physical primitive material residue space is
\[
\boxed{
\mathfrak A_{\mathcal P}(c)
=2
\prod_{\substack{\ell\in\mathcal P\\\ell\mid c}}
\frac\ell{\ell-1}
\prod_{\substack{\ell\in\mathcal P\\\ell\nmid c}}
\frac{\ell^2}{\ell^2-1}.
}
\tag{0.2}
\]

Consequently the finite low-mode Stage-A main splits exactly as
\[
\boxed{
\mathcal M_{\rm arith}^{\mathcal P}
=
\sum_c
\bigl(\mathfrak A_{\mathcal P}(c)-1\bigr)X_c
+
\mathcal M_{\rm cent}^{\mathcal P},
}
\tag{0.3}
\]
where
\[
\boxed{
X_c:=\sum_{\omega:\,c_\omega=c}W_\omega\mathcal V_\omega.
}
\tag{0.4}
\]

Since the equality packet has bounded `k`, only `O(1)` values of `c` occur. The coefficients in front of `X_c` are fixed `O(1)` arithmetic constants and, in the Route316 flat normalization, parity alone already prevents them from tending to zero.

Thus Stage A cannot be reduced merely to a nonprincipal low-mode large sieve. One must additionally prove a new fixed-log estimate for the constant-projection signed volume `X_c`, or find an exact opposite physical component. No such estimate or opposite component is proved here.

This sharpens the Route316/335 successor target but does not close `J=7`, U1, or Goldbach.

**Goldbach remains OPEN.**

---

## 1. Exact inherited affine geometry and signed main

On a legal nonzero-shift U1 affine cell,
\[
e=(h_1,h_2)\mid k,\qquad h_i=e a_i,\qquad(a_1,a_2)=1,\qquad c=k/e\ne0.
\tag{1.1}
\]
On the Route316 prime-residual model,
\[
A=a_2r_1,\qquad B=a_1r_2,\qquad C=cn,
\tag{1.2}
\]
with
\[
Ap_1-Bp_2=C,\qquad(A,B)=1,\qquad(AB,C)=1,\qquad 2\mid ABC.
\tag{1.3}
\]

The exact physical covariance coefficient before positivity may be kept jointly as
\[
W_{12}=c_{h_1}\overline{c_{h_2}}\mu(r_1)\mu(r_2)
 w_n(h_1,r_1,p_1)\overline{w_n(h_2,r_2,p_2)},
\tag{1.4}
\]
with all one-count, smooth, gcd, reciprocity and fixed-target factors retained.

The local root count gives
\[
\sigma_\ell(A,B,C)=
\begin{cases}
\ell/(\ell-1),&\ell\mid ABC,\\
\ell(\ell-2)/(\ell-1)^2,&\ell\nmid ABC,
\end{cases}
\tag{1.5}
\]
and `sigma_2=2`. Multiplying (1.5) gives the hostile-certified Route316 singular series.

Equivalently,
\[
\mathfrak S
=
\sum_{s\mid\operatorname{rad}|AB|}\frac{\mu^2(s)}{\phi(s)}
\sum_{\substack{d\ge1\\(d,AB)=1}}\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
\tag{1.6}
\]
The unique `(s,d)=(1,1)` term is `1`, exactly the uniform principal mode. Therefore (0.1) is the correct arithmetic main after principal centering. G688 independently rederived this bookkeeping before attacking its size.

---

## 2. Exact odd-prime material-residue projection

Fix an odd low prime `ell` outside any already-conditioned set and below all macroscopic residual/hard-prime windows.

### 2.1 `ell` does not divide `c`

The physical material residue domain is
\[
\mathcal D_\ell=\{(a_1,a_2)\bmod\ell:(a_1,a_2)\ne(0,0)\}.
\tag{2.1}
\]
There are `ell^2-1` pairs. Exactly `2(ell-1)` have one zero coordinate and `(ell-1)^2` have neither zero.

The local factor is `ell/(ell-1)` on the one-zero pairs and `ell(ell-2)/(ell-1)^2` otherwise. Hence
\[
\boxed{\mathbb E_{\mathcal D_\ell}\sigma_\ell=\frac{\ell^2}{\ell^2-1}.}
\tag{2.2}
\]

Let `X_i=1_{ell|a_i}`. Since `X_1X_2=0` on (2.1),
\[
\boxed{
\sigma_\ell
=\frac{\ell^2}{\ell^2-1}
+\frac\ell{(\ell-1)^2}
\left(X_1+X_2-\frac2{\ell+1}\right).
}
\tag{2.3}
\]
The second term has zero uniform mean on the physical primitive residue domain.

Its exact variance is
\[
\boxed{
\operatorname{Var}_{\mathcal D_\ell}(\sigma_\ell)
=\frac{2\ell^2}{(\ell-1)^3(\ell+1)^2}\asymp\frac2{\ell^3}.
}
\tag{2.4}
\]
Thus the centered odd-prime local variances are summable. There is no automatic logarithmic amplifier from accumulating many such centered local modes.

### 2.2 `ell` divides `c`

Now `ell|C`. From `(AB,C)=1`, both material slopes are units modulo `ell`, and
\[
\boxed{\sigma_\ell=\frac\ell{\ell-1}}
\tag{2.5}
\]
identically. This local factor has no residue oscillation to exploit.

---

## 3. Parity is entirely a constant mode

Admissibility gives
\[
\boxed{\sigma_2=2.}
\tag{3.1}
\]
If `2|c`, `(AB,C)=1` forces both material slopes odd. If `c` is odd, admissibility forces `2|AB`, selecting the complementary primitive parity branch.

Either way, parity lies wholly in the constant projection. A theorem which only estimates nonconstant residue modes does not touch it.

---

## 4. Finite CRT projection and closed calibration

For a finite set `P` of unconditioned odd low primes, CRT gives (0.2). Already-conditioned odd primes are omitted. If a different normalization separately conditions parity, the leading `2` must also be omitted; Route316's flat normalization retains it.

For the completely unconditioned odd-prime product, the classical Euler product at `s=2` gives the calibration
\[
\boxed{
\mathfrak A(c)=\frac{\pi^2}{4}
\prod_{\substack{\ell\mid c\\\ell>2}}\left(1+\frac1\ell\right).
}
\tag{4.1}
\]
This does not assert that the actual physical material coefficient is uniformly distributed modulo all primes. It identifies the constant CRT projection of the arithmetic kernel itself.

In particular, ideal low-prime material equidistribution would not make the singular-series bias average to `1`; it would expose the fixed constant (4.1).

---

## 5. Exact Stage-A split

For the finite low-prime kernel define
\[
F_{\mathcal P,\omega}^{\circ}:=\mathfrak S_{\mathcal P,\omega}-\mathfrak A_{\mathcal P}(c_\omega).
\tag{5.1}
\]
Then cellwise
\[
\mathfrak S_{\mathcal P,\omega}-1
=\bigl(\mathfrak A_{\mathcal P}(c_\omega)-1\bigr)+F_{\mathcal P,\omega}^{\circ}.
\tag{5.2}
\]
Summing with the exact physical coefficient yields
\[
\boxed{
\mathcal M_{\rm arith}^{\mathcal P}
=\sum_c\bigl(\mathfrak A_{\mathcal P}(c)-1\bigr)X_c
+\sum_\omega W_\omega F_{\mathcal P,\omega}^{\circ}\mathcal V_\omega.
}
\tag{5.3}
\]
The second term is the proper target for a centered local-mode large sieve or dispersion theorem. The first term is invisible to every theorem that only removes nonconstant residue modes.

This is an exact decomposition, independent of whether the physical weight is equidistributed in residue classes.

---

## 6. Existing physical signs do not remove `X_c`

On Route316's prime-residual covariance, `mu(r_1)mu(r_2)=+1`. On a squarefree prescribed-window residual containing exactly `J` primes, each copy has `mu(r_i)=(-1)^J`, so the pair again has product `+1`. Deterministic one-count supplies no alternating sign.

For low `d<n` and `C=cn`, `c_d(cn)=c_d(c)`, so low modes and the constant projection are coherent across the hard-prime family.

Hostile-certified root-number summation reassembles the centered reciprocal kernel; in the covariance the normalized root number is paired with its conjugate. No separate root-number sign remains.

Physical swap sends `(A,B,C,c)` to `(B,A,-C,-c)` and conjugates the coefficient, while `A_P(-c)=A_P(c)`. Thus the `c,-c` orbit is Hermitian, not automatically antisymmetric.

The exact `k=0` geometric compensation has disjoint support and cannot be reused.

The remaining possible cancellation lies in the genuine joint material/smooth coefficient. The project certifies rapid decay and weighted `L1` control for `c_h`, but no zero-mean identity against these arithmetic modes. Reverse Poisson reconstructs the original fixed-target equation rather than giving a free logarithm.

Therefore `X_c` is not already known to vanish or to have a fixed logarithmic saving.

---

## 7. Euler tail does not remove the constant-mode problem

The exact G674 Euler-tail lemma gives, on a fixed compact U1 cell, for `z=(log N)^(1+eta)`, a relative singular-series truncation error
\[
O\left(\frac{(\log N)^{-\eta}}{\log\log N}\right).
\tag{7.1}
\]
Thus high Euler modes can be made fixed-log small at the arithmetic-bookkeeping level.

However, after this truncation, (5.3) still contains the constant projection. The literal primorial through `z` is super-polynomial and is not a legal single physical modulus, so centering must remain in Euler/Ramanujan mode language.

Hence Euler truncation plus nonprincipal low-mode dispersion does not prove Stage A.

---

## 8. Sharpened successor theorem

G688 splits the missing Stage A into two independent signed obligations.

### A0 — constant material-residue projection

For every bounded physical nonzero `c`, prove for some fixed `delta>0`
\[
\boxed{
\left|\sum_{\omega:c_\omega=c}W_\omega\mathcal V_\omega\right|
\ll Q_0P(\log N)^{-4-\delta}.
}
\tag{8.1}
\]
Since only `O(1)` values of `c` occur, restoration costs no logarithm. This is a genuinely signed linear cross-slope/cross-hard-prime covariance theorem of the same qualitative class demanded by Route335 for the prescribed `J=7` frontier.

### A1 — centered arithmetic modes

After subtracting the constants (0.2), prove the same fixed-log gain for
\[
\sum_\omega W_\omega F_{\mathcal P,\omega}^{\circ}\mathcal V_\omega
\tag{8.2}
\]
uniformly through a low-prime truncation with tail (7.1).

At first order, for `ell` not dividing `c`, the centered local mode is explicitly
\[
\boxed{
\frac\ell{(\ell-1)^2}
\left(1_{\ell\mid a_1}+1_{\ell\mid a_2}-\frac2{\ell+1}\right).
}
\tag{8.3}
\]
Thus A1 is a concrete signed material-divisibility discrepancy problem, not merely a generic “singular-series cancellation” request.

G688 proves neither (8.1) nor (8.2). Its contribution is the proof that (8.1) cannot be omitted.

---

## 9. Exact diagnostics

`outputs/G688/checker.py` and `checker.txt` verify, using exact rational arithmetic:

- (2.2) for multiple odd primes;
- (2.3) cellwise;
- variance (2.4);
- constant factor (2.5);
- finite CRT product means (0.2);
- numerical convergence toward (4.1).

Final line: `ALL G688 CHECKS PASS`.

These checks are diagnostic only; the promoted statements are elementary algebraic identities proved above.

---

## 10. Classification

- exact arithmetic-main centering: **proved algebra / inherited hostile geometry**;
- odd-prime local mean (2.2): **proved_lemma**;
- centered local formula (2.3): **proved_lemma**;
- local variance (2.4): **proved_lemma**;
- `ell|c` constant factor: **proved_lemma**;
- parity constant mode: **proved_lemma**;
- finite CRT projection (0.2): **proved_lemma**;
- closed product (4.1): **classical Euler-product calibration**;
- constant-plus-centered Stage-A split (5.3): **proved algebraic reduction**;
- nonprincipal low-mode large sieve alone closes Stage A: **NO / structurally insufficient**;
- residual Möbius/root-number/swap gives free cancellation: **NO under exact certified sign ledger**;
- constant-projection estimate (8.1): **OPEN**;
- centered-mode estimate (8.2): **OPEN**;
- full Stage-A `M_arith` fixed-log saving: **OPEN**;
- prescribed-window `J=7` U1 equality: **OPEN**;
- Goldbach conjecture: **OPEN**.

No new external theorem is imported positively in G688; all new promoted claims are elementary local arithmetic/algebra on hostile-certified inputs. No Lean/lake was used. No push was performed.
