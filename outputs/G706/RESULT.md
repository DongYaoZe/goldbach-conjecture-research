# G706 RESULT — direct signed attack on the U1 Stage-A constant projection X_c

Date: 2026-08-31  
Durable child: `goldbach-g706-260831`  
Logical session: `s_e8d6b0a2cb894c055266c014`

## Executive verdict

\[
\boxed{\textbf{NEW EXACT PHASE-COLLAPSE / SLOW-PHASE REDUCTION; NO FIXED-LOG X_c BOUND PROVED.}}
\]

G706 directly attacks the Stage-A constant material projection

\[
X_c:=\sum_{\omega:\,c_\omega=c}W_\omega\mathcal V_\omega,
\qquad c=k/e\in\mathbb Z\setminus\{0\},
\]

on hostile-certified Route342, before positivity.

The main new fact is an exact simplification of the **actual physical reciprocal phases** on every live nonzero-shift pair.  Write

\[
q_i=r_ip_i\asymp Q_0=N^{1/2},
\qquad
h_2q_1-h_1q_2=kn,
\qquad n\asymp P\text{ prime}.
\]

The one-copy pre-positive phase inherited from the Route125/205 packet is

\[
 e_n(-Nh\overline q)\,
 e\!\left(\frac{Nh}{qn}\right).
\]

For a covariance pair, the modular phases cancel **exactly** on the incidence, while the two Archimedean reciprocity phases combine to

\[
\boxed{
 e_n(-Nh_1\overline{q_1})
 \overline{e_n(-Nh_2\overline{q_2})}=1,
}
\]

and

\[
\boxed{
 e\!\left(\frac{Nh_1}{q_1n}\right)
 \overline{e\!\left(\frac{Nh_2}{q_2n}\right)}
 =e\!\left(-\frac{Nk}{q_1q_2}\right).
}
\tag{0.1}
\]

Thus the full reciprocal phase on the live pair is

\[
\boxed{
\Phi_{N,k}(q_1,q_2)=e\!\left(-\frac{Nk}{q_1q_2}\right),
}
\tag{0.2}
\]

which is independent of the hard prime `n` and of the individual material frequencies `h_i` except through the bounded integer `k`.

Because `q_i\asymp Q_0=N^{1/2}`, this is a **slow dyadic phase**.  On a literal factor-two box `Q_0\le q_i\le2Q_0`,

\[
\frac{Nk}{q_1q_2}\in[k/4,k]
\]

for `k>0` (with reversed signs for `k<0`), so the total phase-argument variation is at most `3|k|/4=O(1)`.  Its normalized derivatives are `O_k(Q_0^{-1})`.  Hence this target-dependent reciprocal factor can be transferred by Abel/variation at `O_k(1)` cost; it is **not a high-frequency source of an automatic fixed logarithmic saving**.

This has a sharp consequence for the proposed attacks on `X_c`:

- hard-prime `n` averaging does not see an oscillatory reciprocal phase after the exact incidence is imposed;
- for fixed `(q_1,q_2,n,k)`, hostile-certified G628 gives at most one material pair `(h_1,h_2)` in the whole legal `H(\log N)^B` box, so there is no long `h` progression on which the certified material coefficients `c_h` can be dispersed;
- the prime-residual M?bius pair is `+1`, normalized root numbers have already reassembled/cancelled according to their exact chronology, and the deterministic one-count selector supplies no alternating sign;
- swapping the two Gram copies sends `c\mapsto-c` and conjugates the complete signed cell, so
  \[
  \boxed{X_{-c}=\overline{X_c}}
  \tag{0.3}
  \]
  on the complete oriented packet.  The `\pm c` orbit therefore gives `2 Re X_c`, not an antisymmetric zero;
- the principal/uniform projector is already spent and the exact `k=0` component has disjoint support, so neither is an opposite physical copy of `X_c`.

G706 also independently reconstructs the finite low-prime constant projection needed to isolate `X_c`.  For a finite set `\mathcal P` of unconditioned odd low primes,

\[
\boxed{
\mathfrak A_{\mathcal P}(c)
=2
\prod_{\substack{\ell\in\mathcal P\\\ell\mid c}}
\frac{\ell}{\ell-1}
\prod_{\substack{\ell\in\mathcal P\\\ell\nmid c}}
\frac{\ell^2}{\ell^2-1}.
}
\tag{0.4}
\]

Thus the finite Stage-A arithmetic main contains

\[
\boxed{
\sum_c(\mathfrak A_{\mathcal P}(c)-1)X_c
}
\tag{0.5}
\]

in addition to its centered nonconstant local modes.  Formula (0.4) agrees with the later G688 constant-projection calculation, but G706 rechecks it directly from the primitive material residue space.

No exact zero-mean identity for the actual `c_h` family was found.  The hostile-certified material input supplies rapid decay and the weighted moment

\[
H^{-1}\sum_h |c_h|(1+|h|/H)^3\ll1,
\]

but no certified identity such as `\sum c_h=0` and no multiplicative orthogonality against the fixed-`c` fibre.  Even a global zero-mean relation would not by itself kill `X_c`, because the one-count/affine fibre selects a different `h` pair for each outer state rather than summing all `h` with a common coefficient.

Accordingly G706 proves **no** estimate

\[
|X_c|\ll Q_0P(\log N)^{-4-\delta}.
\]

The constant projection remains open.  What is sharpened is its exact theorem interface: after (0.1)--(0.2), a successful theorem must obtain a fixed logarithmic gain from a genuinely signed **cross-slope / cross-semiprime / cross-hard-prime covariance of the physical material coefficients and one-count volumes**, not from the reciprocal phase, M?bius sign, root-number reassembly, `\pm c` symmetry, or ordinary one-dimensional material dispersion.

No whole U1 deletion follows.  **Goldbach remains OPEN.**

---

## 1. Hostile-certified Stage-A coordinate

Work at one fixed adversarial even target `N` and one compact normalized U1 equality cell.  Put

\[
Q_0=N^{1/2},\qquad P=N^\beta,\qquad H=N^{\beta-1/2},
\]

\[
R=H^2,\qquad G=N^{3/2-2\beta},
\qquad RG=Q_0,\qquad HRG=P,
\]

with

\[
9/16<\beta<7/12.
\]

On the prime-residual component,

\[
q_i=r_ip_i,
\qquad r_i\asymp R\text{ prime},
\qquad p_i\asymp G\text{ prime}.
\]

The bounded nonzero-shift incidence is

\[
\boxed{
h_2q_1-h_1q_2=kn,}
\tag{1.1}
\]

where `n\asymp P` is prime and `0<|k|=O(1)` on the actual compact packet.

Exact material gcd descent gives

\[
e=(h_1,h_2)\mid k,
\qquad h_i=e a_i,
\qquad(a_1,a_2)=1,
\qquad c=k/e\ne0,
\]

so

\[
\boxed{a_2q_1-a_1q_2=cn.}
\tag{1.2}
\]

Because `e|k` and `k` is bounded, only `O(1)` values of `e` and `c` occur.

After fixing residual primes,

\[
A=a_2r_1,
\qquad B=a_1r_2,
\qquad C=cn,
\]

and the giant primes satisfy

\[
Ap_1-Bp_2=C,
\qquad(A,B)=1,
\qquad(AB,C)=1.
\]

Route342 supplies the exact arithmetic-centering identity before positivity.  G706 focuses only on its constant material projection, not on the centered Stage-B remainder.

---

## 2. Independent derivation of the constant material projection

Fix an odd unconditioned low prime `\ell`, below all macroscopic prime windows.

### 2.1 `\ell\nmid c`

The primitive material residue domain is

\[
\mathcal D_\ell
=\{(a_1,a_2)\bmod\ell:(a_1,a_2)\ne(0,0)\}.
\]

It has `\ell^2-1` points.  Exactly `2(\ell-1)` have one zero coordinate and `(\ell-1)^2` have both coordinates nonzero.

The affine two-prime local factor equals

\[
\frac{\ell}{\ell-1}
\]

on the one-zero states and

\[
\frac{\ell(\ell-2)}{(\ell-1)^2}
\]

on the two-unit states.  Therefore

\[
\begin{aligned}
\mathbb E_{\mathcal D_\ell}\sigma_\ell
&=\frac{2(\ell-1)\,\ell/(\ell-1)
 +(\ell-1)^2\,\ell(\ell-2)/(\ell-1)^2}
 {\ell^2-1}\\
&=\boxed{\frac{\ell^2}{\ell^2-1}}.
\end{aligned}
\tag{2.1}
\]

### 2.2 `\ell\mid c`

Then `\ell|C`.  Since `(AB,C)=1`, both material slopes are units modulo `\ell`.  The local factor is constant:

\[
\boxed{\sigma_\ell=\frac\ell{\ell-1}.}
\tag{2.2}
\]

### 2.3 parity

In the maintained flat normalization the `2`-adic admissibility factor is exactly `2` on every populated cell.  It is entirely constant in the material-residue projection.

### 2.4 finite CRT product

Chinese remainder multiplication of (2.1)--(2.2), together with parity, gives (0.4).  Hence the finite low-mode arithmetic kernel has the exact decomposition

\[
\mathfrak S_{\mathcal P,\omega}-1
=
(\mathfrak A_{\mathcal P}(c_\omega)-1)
+F^\circ_{\mathcal P,\omega},
\]

where `F^\circ` has zero uniform material-residue mean for each fixed `c`.

Multiplying by the actual physical coefficient gives (0.5) with

\[
X_c=\sum_{\omega:c_\omega=c}W_\omega\mathcal V_\omega.
\]

Thus a theorem controlling only `F^\circ` cannot close Stage A.

**Classification:** exact/proved local arithmetic and CRT identity.

---

## 3. Exact collapse of the physical reciprocal phase

The theorem-facing one-copy signed packet before the destructive triangle contains

\[
\boxed{
 e_n(-Nh\overline q)
 e\!\left(\frac{Nh}{qn}\right),
\qquad q=rp.
}
\tag{3.1}
\]

Retain two copies with the second conjugated, exactly as in the physical covariance.

### 3.1 modular phase

From (1.1), modulo `n`,

\[
h_2q_1\equiv h_1q_2\pmod n.
\]

All supported `q_i` are units modulo `n`, so

\[
h_2\overline{q_2}
\equiv h_1\overline{q_1}\pmod n.
\]

Therefore

\[
\boxed{
-Nh_1\overline{q_1}+Nh_2\overline{q_2}
\equiv0\pmod n.
}
\tag{3.2}
\]

The hard-prime modular reciprocal phase is exactly `1` on every live incidence.

### 3.2 Archimedean phase

Equation (1.1) gives the rational identity

\[
\frac{h_1}{q_1}-\frac{h_2}{q_2}
=-\frac{kn}{q_1q_2}.
\]

Hence

\[
\frac Nn
\left(\frac{h_1}{q_1}-\frac{h_2}{q_2}\right)
=-\frac{Nk}{q_1q_2},
\]

which proves (0.1)--(0.2).

This is stronger than the earlier observation that the one-copy phases have only `O(1)` oscillations on the material scale: **after opening the exact incidence, all `n`- and `h`-dependence in the reciprocal phase disappears.**

**Classification:** exact/proved algebraic phase identity.

---

## 4. The surviving target phase is slowly varying

Let `Q=Q_0=N^{1/2}` and first take the clean factor-two model

\[
Q\le q_i\le2Q.
\]

For `k>0`,

\[
\frac k4
\le
\frac{Nk}{q_1q_2}
\le k.
\]

Thus its complete dyadic argument range has length at most

\[
\boxed{3k/4.}
\tag{4.1}
\]

The same absolute bound holds for negative `k`.  Differentiating the unwrapped phase argument,

\[
\left|\frac{\partial}{\partial q_1}
\frac{Nk}{q_1q_2}\right|
\ll_k Q^{-1},
\qquad
\left|\frac{\partial}{\partial q_2}
\frac{Nk}{q_1q_2}\right|
\ll_k Q^{-1}.
\tag{4.2}
\]

Consequently the phase may be included in the existing smooth/Abel coefficient class with `O_k(1)` variation.  It supplies no large Fourier frequency or long oscillatory family.

This does not prove the phase contributes zero cancellation; a bounded phase can still interact with arithmetic coefficients.  It proves the narrower and relevant statement that **standard oscillatory integration/dispersion cannot claim a fixed-log gain merely from its frequency size**.

**Classification:** exact scale/variation lemma.

---

## 5. Actual material coefficient: what is and is not certified

The concrete hostile-certified Poisson normalization allows a `C^{12}` implementation with

\[
|c_h|\ll(1+|h|/H)^{-12},
\]

\[
H^{-1}\sum_h|c_h|(1+|h|/H)^3\ll1,
\]

and an arbitrary-log-small tail outside `|h|\le H(\log N)^4`.

These facts are useful for **absolute restoration** and bounded variation of the physical packet.  They do not include an identity

\[
\sum_hc_h=0,
\]

nor any multiplicative-character orthogonality, nor a fixed-log covariance theorem for

\[
c_{h_1}\overline{c_{h_2}}
\]

on the determinant fibres (1.1).

The G706 search through the maintained Route125/205/equality ancestry found no stronger certified zero-mean property of this particular material coefficient.

More importantly, G628 gives the exact fibre rigidity:

> for fixed `(q_1,q_2,n,k)`, the entire legal `H(\log N)^B` material box contains at most one pair `(h_1,h_2)`.

Thus even if one had a useful ordinary mean value of `c_h`, it would not be applicable after the outer semiprimes are frozen.  To use the `c_h` signs one must correlate **different outer states**, where the selected material pair changes together with `q_1,q_2,n`.

That is precisely a cross-slope/cross-modulus theorem, not ordinary one-variable Poisson cancellation.

---

## 6. Hard-prime and character dispersion after phase collapse

The hard prime `n` still occurs in the affine relation and in the inherited physical coefficient/volume.  But (3.2) shows that the reciprocal modular phase itself is identically trivial on the live incidence, and (3.1) reduces the Archimedean phase to (0.2), which does not depend on `n`.

Likewise, normalized root-number summation is already hostile-certified as an exact coordinate reassembly before positivity and a unitary cancellation against its conjugate inside the quadratic Gram.  It cannot be counted a second time as an `n`-oscillation in `X_c`.

Therefore a future average over `n\asymp P` must exploit genuine arithmetic correlation in the remaining coefficient/one-count/volume, not a leftover reciprocal or Gauss phase.

A fresh 2026 literature probe found current work on prime-pair error terms and classical/modern linear-form prime problems, but no printed theorem with the literal fixed-target interface here: bounded nonzero `c`, growing unequal material slopes, prime-residual one-count structure, actual `c_h` coefficient, and a fixed-log relative cancellation of the signed archimedean volume.  No external theorem is imported positively in G706.

---

## 7. Cross-cell symmetries and opposite-component search

### 7.1 swap / `c\leftrightarrow-c`

The exact physical Gram involution exchanges the two copies:

\[
(1,2)\leftrightarrow(2,1),
\qquad k\mapsto-k,
\qquad c\mapsto-c.
\]

The complete joint cell coefficient is conjugated.  The archimedean prime-pair volume is carried to the swapped volume by relabelling its two forms.  Hence the oriented cell map is a bijection and

\[
\boxed{X_{-c}=\overline{X_c}.}
\]

The target phase (0.2) also conjugates because `k` changes sign.  Thus the complete `\pm c` orbit is

\[
X_c+X_{-c}=2\operatorname{Re}X_c,
\]

not zero.

### 7.2 residual M?bius / `\kappa`

On the prime-residual pair,

\[
\mu(r_1)\mu(r_2)=+1.
\]

The original U1 residual-free `\kappa` coordinate contributes `\kappa(1)=1`.  No alternating residual sign survives inside this component.

### 7.3 root number

At the linear stage it reconstructs the reciprocal kernel; at the quadratic stage it is paired with its conjugate.  It supplies no independent opposite main after that chronology.

### 7.4 principal and zero shift

The principal character has already removed the unique uniform mode.  The exact geometric compensator is supported on `k=0`, while every `X_c` here has `c\ne0`.  Reusing either would double count an already-spent physical term.

### 7.5 target dependence

No target average is permitted.  The surviving explicit target phase is the slow factor (0.2).  The remaining fixed-target dependence lives in one-count/gcd/support geometry and must be retained by any future theorem.

No exact opposite physical component was found.

---

## 8. What G706 can actually bound

By absolute values and the inherited raw prime-residual density/volume ledger, `X_c` is at the same natural Stage-A scale as the constant arithmetic main.  G706 finds no deterministic factor smaller than that scale.

In particular, none of the following yields a proved fixed `L^{-\delta}`:

1. a zero-mean identity for `c_h` — none certified/found;
2. material `h` dispersion after fixing outer semiprimes — fibre has at most one point;
3. hard-prime reciprocal oscillation — cancels exactly by (3.2);
4. Archimedean reciprocal oscillation — reduces to the bounded-variation phase (0.2);
5. residual M?bius — pair sign is constant `+1`;
6. root-number orthogonality — already spent in exact reassembly/unitarity;
7. `c\leftrightarrow-c` pairing — Hermitian, not antisymmetric;
8. principal or `k=0` compensation — already spent/disjoint support.

Thus the requested A0 estimate remains

\[
\boxed{
|X_c|
\ll
Q_0P(\log N)^{-4-\delta}
\quad\text{for some fixed }\delta>0,
}
\tag{8.1}
\]

for every bounded nonzero physical `c`.

G706 does not prove (8.1).

---

## 9. Sharpened successor theorem

The new exact phase identity lets one state the missing theorem more narrowly.

> **U1 Stage-A slow-phase material covariance theorem.**  For each bounded nonzero integer `c`, uniformly on every fixed compact normalized U1 equality cell and fixed adversarial even `N`, retain the exact one-count/gcd/localizer data and the physical material coefficients.  Sum the legal nonzero-shift cells with `k/e=c` after replacing the already-reassembled reciprocal pair phase by its exact value
> \[
> e\!\left(-\frac{Nk}{q_1q_2}\right).
> \]
> Then prove for some fixed `\delta>0`
> \[
> \boxed{|X_c|\ll Q_0P(\log N)^{-4-\delta}.}
> \]
> The gain must arise from signed correlation across distinct material slopes and/or distinct physical semiprime/hard-prime states.  It cannot be charged to a one-dimensional `h` sum, a residual sign, or a residual reciprocal frequency.

This is strictly more precise than asking for generic “Stage-A signed cancellation”: the only explicit reciprocal phase left in `X_c` is slow and can be absorbed into the coefficient at bounded variation.

A theorem for the centered nonconstant low-prime modes is still a separate A1 obligation and does not imply this A0 theorem.

---

## 10. Exact diagnostics

`outputs/G706/check_g706.py` verifies diagnostically:

- the local constant projection (2.1)--(2.2) for several low primes and fixed `c`;
- 28,460 exact finite incidence cases of the modular phase cancellation and rational Archimedean identity (0.1);
- swap `k\mapsto-k` conjugation of the surviving phase;
- exact factor-two phase range `3|k|/4` in the normalized `N=Q^2` model;
- finiteness of the `c=k/e` fibre when `e|k` and `|k|` is bounded.

Current output:

```text
G706 CHECK PASS
constant local projections: PASS
exact reciprocal phase-collapse cases: 28460
incidence phase = exp(-2pi i N k/(q1 q2)): PASS
swap k->-k conjugation: PASS
dyadic target-phase total argument variation <= 3|k|/4: PASS
bounded c=k/e fibre count: PASS
```

Finite checks are diagnostic only.  The promoted identities are proved algebraically above.

---

## 11. Classification

| Item | G706 status |
|---|---|
| Route342 exact arithmetic centering | **hostile-certified input** |
| constant low-prime material projection (0.4) | **proved_lemma / independently rederived** |
| constant-plus-centered Stage-A split | **proved algebraic reduction** |
| exact modular reciprocal phase cancellation on live incidence | **new proved_lemma** |
| exact surviving phase `e(-Nk/(q1q2))` | **new proved_lemma** |
| surviving phase has only `O_k(1)` dyadic variation | **proved scale lemma** |
| hard-prime `n` supplies reciprocal oscillation after incidence | **NO; exact cancellation** |
| fixed outer state contains a long material `h` progression | **NO; hostile-certified fibre rigidity** |
| certified zero mean / multiplicative orthogonality of actual `c_h` | **NONE FOUND** |
| residual M?bius / `\kappa` gives Stage-A sign | **NO; pair is +1 / `\kappa(1)=1`** |
| root number gives a second Stage-A sign | **NO; exact chronology forbids reuse** |
| `X_{-c}=-X_c` | **NO** |
| `X_{-c}=\overline{X_c}` | **proved Hermitian relation** |
| principal or `k=0` term is an opposite `X_c` component | **NO; spent/disjoint** |
| fixed-log A0 bound (8.1) | **OPEN** |
| centered nonconstant-mode A1 theorem | **OPEN / separate** |
| Stage A | **OPEN** |
| U1 equality | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

G706 does not solve the Stage-A constant projection.  It removes a major false lead: once the physical equality incidence is imposed, the hard-prime reciprocal phase cancels exactly and the Archimedean phase collapses to the slow factor

\[
\boxed{e(-Nk/(q_1q_2)).}
\]

So `X_c` is not hiding a long hard-prime/root-number exponential sum waiting for a standard dispersion theorem.  Nor is there a long material fibre after the outer semiprimes are fixed.  The surviving problem is a genuinely signed cross-state covariance of the actual Poisson material coefficients and the physical one-count/archimedean volumes, with only bounded reciprocal phase variation.

That sharper A0 theorem remains open.  **Goldbach remains OPEN.**
