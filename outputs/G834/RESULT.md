# G834 RESULT — fixed-master-target lift for the sparse H4 divisor-descendant reflection family

Date: 2026-09-01  
Task: `G834`  
Durable session: `s_369679f23704dc5d3c0f5484`

## Executive verdict

\[
\boxed{\textbf{NEW EXACT FIXED-TARGET COMPRESSION / SHARPER THEOREM TARGET; NO H4 CLOSURE.}}
\]

G834 does **not** prove the fixed logarithmic saving required for H4 and does not prove Goldbach.

It does remove one misleading degree of freedom from the remaining H4 problem.  The G672 target-gcd descent gives, for one fixed adversarial row target `c`, a deterministic state

\[
q:=de\mid c,
\qquad c=q c_2,
\]

and G729 writes the arithmetic sign on that state through the reflection sequence

\[
R_{2c_2}(x)=\lambda(x)\lambda(2c_2-x).
\]

The key exact identity is

\[
\boxed{
R_{2c/q}(x)=R_{2c}(qx)
}
\tag{834.1}
\]

for every divisor `q|c` and every legal `0<x<2c/q`.

Thus **all divisor-descendant reflection targets are literally samples of one fixed adversarial master-target sequence**

\[
\boxed{\mathscr R_c(n):=\lambda(n)\lambda(2c-n)}
\tag{834.2}
\]

on divisor-dilated root lattices.

If G729's descended state has

\[
x_t=x_0-2Pt,
\qquad B(t)=R_{2c/q}(x_t),
\]

then exactly

\[
\boxed{
B(t)=\mathscr R_c(qx_0-2qPt),
}
\tag{834.3}
\]

and hence

\[
\boxed{
B(t)B(t+s)
=
\mathscr R_c(qx_0-2qPt)
\mathscr R_c(qx_0-2qP(t+s)).
}
\tag{834.4}
\]

The target variable has disappeared; the price is that the physical root modulus is enlarged from `2P` to

\[
\boxed{m_{q,\omega}=2qP_\omega.}
\tag{834.5}
\]

This is an exact coordinate change.  The deterministic `(d,e)` one-count remains attached, the physical outer coefficients remain attached, and no sign is created or discarded.

There is a second exact identity showing why Krishnamoorthy's dense target mean-square cannot be repurposed as a divisor-target average.  Write

\[
G_2(N):=\sum_{a+b=N}\lambda(a)\lambda(b).
\]

For every `q|c`,

\[
\boxed{
G_2(2c/q)
=
\sum_{\substack{1\le n<2c\\q\mid n}}
\lambda(n)\lambda(2c-n).
}
\tag{834.6}
\]

Therefore, for arbitrary coefficients `a_q` on divisors of `c`,

\[
\boxed{
\sum_{q\mid c}a_qG_2(2c/q)
=
\sum_{1\le n<2c}
\lambda(n)\lambda(2c-n)
\sum_{q\mid (n,c)}a_q.
}
\tag{834.7}
\]

So a complete divisor-descendant target average is not an extra Fourier/Parseval dimension at all: it is one **fixed-target binary Liouville convolution with a divisor weight**.  In the artificial comparison `a_q=mu(q)`, this becomes

\[
\boxed{
\sum_{q\mid c}\mu(q)G_2(2c/q)
=
\sum_{\substack{1\le n<2c\\(n,c)=1}}
\lambda(n)\lambda(2c-n).
}
\tag{834.8}
\]

Even a perfect Mobius alternation over all descendants merely inserts a coprimality projector; it does not manufacture a third independent Liouville variable or the `k>=3` convolution to which Krishnamoorthy's pointwise theorem applies.

Equation (834.8) is **comparison/no-go only**.  The physical H4 state has the surviving G672 sign `mu(e)`, not a freely chosen `mu(q)` weight, and all other state data depend on `(d,e)`.  One may not replace the deterministic physical family by the complete divisor sum in (834.8).

The strongest honest successor theorem is therefore a **fixed-master-target physical divisor-lattice Corradi--Katai theorem**.  It should act directly on the exact family

\[
\mathscr R_c(r_\omega-m_\omega t)
\mathscr R_c(r_\omega-m_\omega(t+s)),
\qquad
r_\omega=q_\omega x_{0,\omega},
\quad
m_\omega=2q_\omega P_\omega,
\]

with the inherited physical Fourier/localizer/kappa/root-number/Mobius coefficient and one-count left in place, and prove a fixed logarithmic saving for the aggregate before any additional positive norm.

No audited theorem currently proves this fixed-target sparse-lattice estimate.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen starting packet and sign chronology

The exact inputs used here are frozen/hash-valid results:

- G729: `61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370`;
- G782: `1e11801ed536d30fc238d6d42412fb0a624e0888b930b6cc573c8cf0ed571124`;
- G672: `60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966`.

G672 starts from a fixed row target `c` and defines uniquely

\[
d=(E,c),\qquad e=(k,c/d),
\]

so that

\[
E=dE_1,
\qquad k=e k_2,
\qquad n=de\,n_2,
\qquad c=de\,c_2.
\tag{1.1}
\]

The state is deterministic: every original tuple belongs to exactly one `(d,e)`.  No `tau(c)` multiplicity is part of the physical one-count.

Its sign chronology includes

\[
\mu(E)\mu(n)
=
\mu(e)\mu(E_1)\mu(n_2)
\]

on the certified support.  The two copies of `mu(d)` have already cancelled as `mu(d)^2=1`; that sign is spent and is **not** available later.  The surviving `mu(e)` and the inherited kappa/orientation/root-number signs remain in the physical outer coefficient.

G729 then compresses the primitive two-copy arithmetic sign on a descended H4 state to

\[
B_\omega(t)B_\omega(t+s),
\qquad
B_\omega(t)
=R_{2c_{2,\omega}}(x_{0,\omega}-2P_\omega t),
\tag{1.2}
\]

where

\[
R_T(x)=\lambda(x)\lambda(T-x).
\tag{1.3}
\]

G782 proves that the possible `2c_2=2c/(de)` form only a sparse deterministic divisor-descendant family and that Krishnamoorthy's dense target mean square cannot be restricted to it at fixed-log cost.

G834 changes coordinates **inside each deterministic state** and never reassigns a tuple to another divisor state.

---

## 2. Master-target lifting lemma

Let

\[
q=de\mid c,
\qquad T_q:=\frac{2c}{q}.
\]

For every legal `x`, complete multiplicativity of Liouville gives

\[
\begin{aligned}
R_{2c}(qx)
&=\lambda(qx)\lambda(2c-qx)\\
&=\lambda(q)\lambda(x)\lambda\!\left(q(T_q-x)\right)\\
&=\lambda(q)^2\lambda(x)\lambda(T_q-x)\\
&=R_{T_q}(x).
\end{aligned}
\tag{2.1}
\]

This proves (834.1).

### Important sign warning

The factor `lambda(q)^2=1` in (2.1) is merely the algebra of the two Liouville factors under dilation.  It is **not** a recovered physical Mobius sign.  In particular it does not revive G672's spent `mu(d)` and it does not cancel the surviving outer `mu(e)`.

**Classification:** `proved_lemma / new exact structural compression`.

---

## 3. Root-lattice lift

On one G729 state write

\[
x_t=x_0-2Pt.
\tag{3.1}
\]

Applying (2.1),

\[
B(t)
=R_{2c/q}(x_t)
=R_{2c}(qx_t)
=\mathscr R_c(qx_0-2qPt),
\tag{3.2}
\]

where `mathscr R_c` is (834.2).

Define

\[
r:=qx_0,
\qquad m:=2qP.
\tag{3.3}
\]

Then

\[
\boxed{B(t)=\mathscr R_c(r-mt).}
\tag{3.4}
\]

Consequently the determinant pair is

\[
\boxed{
B(t)B(t+s)
=
\mathscr R_c(r-mt)\mathscr R_c(r-m(t+s)).
}
\tag{3.5}
\]

Every divisor descendant therefore lives on the **same fixed target `2c`**, but on a state-dependent arithmetic progression whose modulus has been multiplied by the target-gcd factor `q=de`.

The change is one-to-one on the legal support, so the physical one-count is unchanged.  Smooth support and root reconstruction are simply transported by `x -> qx`; they are not replaced by a complete progression.

**Classification:** `proved_lemma / new exact H4 coordinate`.

---

## 4. Complete divisor-target compression

The preceding lift has a useful complete-model consequence.

For `q|c`,

\[
\begin{aligned}
G_2(2c/q)
&=\sum_{1\le a<2c/q}
\lambda(a)\lambda(2c/q-a).
\end{aligned}
\]

Put `n=qa`.  Then `q|n`, and because `q|2c`, also `q|(2c-n)`.  Using complete multiplicativity twice,

\[
\lambda(a)\lambda(2c/q-a)
=
\lambda(n)\lambda(2c-n).
\]

Therefore

\[
G_2(2c/q)
=
\sum_{\substack{1\le n<2c\\q\mid n}}
\mathscr R_c(n),
\]

which is (834.6).

Now let `a_q` be any complex numbers supported on divisors of `c`.  Interchanging finite sums yields

\[
\sum_{q\mid c}a_qG_2(2c/q)
=
\sum_{1\le n<2c}\mathscr R_c(n)
\sum_{\substack{q\mid c\\q\mid n}}a_q.
\]

Since the inner condition is `q|(n,c)`, this proves (834.7).

### 4.1 Artificial complete Mobius comparison

Taking `a_q=mu(q)` and using

\[
\sum_{q\mid g}\mu(q)=1_{g=1}
\]

gives (834.8).

This is a useful theorem-design warning.  Even if a complete divisor family with perfect Mobius weights were physically available, the descendant sum would become a **locally sieved fixed-target binary reflection**, not a higher-order convolution.

### 4.2 Why this is not a physical recombination

The actual G672/G729 H4 family does not have one common weight depending only on `q`:

- `(d,e)` is a deterministic state label, not an inclusion-exclusion variable;
- the physical sign is `mu(e)`, while `mu(d)` is already spent;
- descended scales and admissible ranges depend on `(d,e)`;
- `P`, the root residue, Fourier/localizer data, kappa/root-number coefficient, squarefree/gcd selectors and one-count all depend on the state.

Therefore (834.7)--(834.8) are **comparison/no-go identities**, not permission to sum or relabel physical states differently.

**Classification:** `proved_lemma / exact complete-model compression`.

---

## 5. What happens to the Krishnamoorthy 2026 resource

G782 source-checked Krishnarjun Krishnamoorthy, *On a conjecture of Corradi and Katai*, arXiv:2608.13266v1 (13 Aug 2026).  Its binary result supplies arbitrary-log mean-square cancellation **after summing over the target coefficient**.  Its `k>=3` theorem is pointwise, but the binary pointwise Corradi--Katai problem remains open.

A current status check on 2026-09-01 still finds arXiv `2608.13266` as `v1`; no later corrected/withdrawn version was found.  G834 does not use this theorem positively in an H4 estimate; it is comparison evidence only.

The master-target lift makes the interface failure even clearer than the density argument in G782.

Define

\[
F_q(\alpha)
:=
\sum_{\substack{1\le n<2c\\q\mid n}}
\lambda(n)e(n\alpha).
\tag{5.1}
\]

Then

\[
F_q(\alpha)
=
\lambda(q)
\sum_{1\le a<2c/q}\lambda(a)e(qa\alpha).
\tag{5.2}
\]

The quantity `G_2(2c/q)` is the Fourier coefficient at the **same master target `2c`** of `F_q(alpha)^2`:

\[
G_2(2c/q)
=
\int_0^1F_q(\alpha)^2e(-2c\alpha)\,d\alpha.
\tag{5.3}
\]

Hence varying `q` varies the **dilated input function**, not the Fourier coefficient being read.  Krishnamoorthy's Parseval gain comes from summing distinct target coefficients; a divisor sum in `q` does not reproduce that Parseval resource.

Indeed (834.7) proves that a complete `q`-sum can be collapsed back to a single weighted coefficient at target `2c`.  So no dense-target mean-square argument can become a positive H4 estimate merely by renaming the divisor-descendant parameter as a target average.

**Classification:** `proved theorem-interface no-go`, using no positive external estimate.

---

## 6. Fixed-target Fourier form on the lifted root lattice

After the lift, the optimistic unweighted root-progression first moment is

\[
C_{2c;m,r}
:=
\sum_{\substack{1\le n<2c\\n\equiv r\pmod m}}
\lambda(n)\lambda(2c-n),
\qquad m=2qP.
\tag{6.1}
\]

Let

\[
L_c(\alpha)
:=
\sum_{1\le n<2c}\lambda(n)e(n\alpha).
\tag{6.2}
\]

Additive-character detection gives exactly

\[
\boxed{
C_{2c;m,r}
=
\frac1m\sum_{h\bmod m}e(-rh/m)
\int_0^1
L_c(\alpha+h/m)L_c(\alpha)e(-2c\alpha)\,d\alpha.
}
\tag{6.3}
\]

This is the fixed-master-target analogue of G782's sparse reflection Fourier identity.  The lift does not make the Fourier problem easier: the modulus is now `m=2qP`, at least as large as the original root modulus.

For each `h`, Cauchy--Parseval gives the critical binary bound

\[
\left|
\int_0^1L_c(\alpha+h/m)L_c(\alpha)e(-2c\alpha)\,d\alpha
\right|
\le \|L_c\|_2^2
\asymp c.
\tag{6.4}
\]

A Davenport-type `L^infty` bound combined with `L^1<=L^2` again costs a square-root power and does not yield a fixed logarithmic saving for one coefficient.  Krishnamoorthy's useful `L^4`/Parseval mechanism becomes effective only after averaging target coefficients, which (5.3) shows is absent here.

Restoring the actual short interval, root legality and physical coefficient can only make a direct theorem attachment more specialized.

**Classification:** `exact Fourier reformulation / critical fixed-target barrier`.

---

## 7. Divisor-lattice dispersion does not provide free orthogonality

The master lift suggests trying dispersion across the dilated divisors `q`.  There are two exact obstacles.

### 7.1 Divisor lattices are strongly coherent

Already for the bare divisibility indicators, for positive integers `q_1,q_2`,

\[
\#\{n\le X:q_1\mid n,\ q_2\mid n\}
=
\frac{X}{\operatorname{lcm}(q_1,q_2)}+O(1).
\tag{7.1}
\]

After normalization by the individual densities `1/q_i`, the main-term correlation is

\[
\boxed{
\frac{\gcd(q_1,q_2)}{\sqrt{q_1q_2}}.
}
\tag{7.2}
\]

For nested or nearby divisors this can be large.  Thus a divisor family of one fixed integer is not an automatically orthogonal large-sieve family.

The real H4 lattices have moduli `2qP_omega`, so they carry additional state dependence; (7.1) is only an optimistic comparison.

### 7.2 The physical family can have no useful divisor multiplicity

G782 already records the decisive uniformity issue: the target-gcd architecture may supply only `q=1` in the hard range when the fixed target has no nontrivial legal divisor below the cutoff.  Consequently any theorem intended to hold for every fixed adversarial target cannot require cancellation from having many divisor descendants.

A legitimate positive theorem must therefore do at least one of the following:

1. give fixed-target cancellation on an individual physical divisor/root lattice;
2. exploit cancellation across **other actual outer variables** that remain numerous in every hard state;
3. prove a coefficient-specific signed transport/recombination using the physical `mu(e)`, kappa/root-number and localizer structure before positivity.

A generic Cauchy or positive large sieve over `q` cannot be the missing resource.

**Classification:** `proved architecture no-go`.

---

## 8. The tempting `mu(e)` collapse and why it is not yet legal

There is one suggestive comparison which should not be confused with a proof.

Fix `d` and put `C=c/d`.  If one had the **complete unweighted** descendant family in `e|C`, then the actual surviving sign `mu(e)` would give

\[
\sum_{e\mid C}\mu(e)G_2(2C/e)
=
\sum_{\substack{1\le n<2C\\(n,C)=1}}
\lambda(n)\lambda(2C-n).
\tag{8.1}
\]

So the physical-looking `mu(e)` has the right algebra to act as a primitive projector in a completely covariant model.

But H4 is not that model.  As `e` changes, the descended scales, legal root lattice, `P`, interval, localizers, one-count and outer coefficients also change.  The deterministic state partition cannot be replaced by a common function times `mu(e)` without proving a new covariance theorem for all those data.

Therefore (8.1) is a **design hint only**: a successful sign-preserving dispersion theorem might try to show that the physical `e`-dependence is sufficiently covariant that a controlled portion of this Mobius projector survives.  G834 does not prove such covariance.

This is precisely where a genuinely new theorem could enter without inventing a target average.

---

## 9. Zero mode after the master lift

G782 proved that complete determinant-shift averaging on one root lattice has the exact identity

\[
\sum_{t\ne u}B(t)B(u)
=
\left(\sum_tB(t)\right)^2-H.
\tag{9.1}
\]

Using (3.4), the coherent term is now explicitly

\[
\boxed{
\left(
\sum_t\mathscr R_c(r-mt)
\right)^2,
\qquad m=2qP.
}
\tag{9.2}
\]

Thus the zero-mode obligation is a **fixed-target sparse arithmetic-progression Corradi--Katai sum**.  The divisor-descendant target notation does not soften it.

Unless the actual physical kernel has an independently proved exact centering that annihilates this coherent direction before positivity, any Fourier/dispersion argument must control (9.2) or an equally strong coefficient-specific substitute.

No such exact H4 centering identity is imported here.

**Classification:** `exact consequence of frozen G782 + new coordinate`.

---

## 10. Sharpened successor theorem

Let `Omega_H4` denote the exact cleaned physical H4 family.  For each state `omega`, retain its unique target-gcd label

\[
q_\omega=d_\omega e_\omega,
\]

its G729 root data `x_{0,omega},P_omega`, and define

\[
r_\omega=q_\omega x_{0,\omega},
\qquad
m_\omega=2q_\omega P_\omega,
\tag{10.1}
\]

\[
\mathscr R_c(n)=\lambda(n)\lambda(2c-n).
\tag{10.2}
\]

Let `K_omega(t,s)` denote the **actual** inherited physical coefficient, including the exact Fourier/localizer/kappa/root-number data, the surviving target-gcd/Mobius information, squarefree/gcd selectors and deterministic one-count.  No coefficient is replaced by an arbitrary bounded weight.

A sufficient new theorem is:

> **Fixed-master-target physical divisor-lattice Corradi--Katai theorem.**  For some fixed `delta>0`, uniformly for every fixed adversarial row target `c` and every hard H4 dyadic cell,
> \[
> \boxed{
> \sum_{\omega\in\Omega_{\rm H4}}
> \sum_{\substack{t,s\\s\ne0}}
> \mathscr R_c(r_\omega-m_\omega t)
> \mathscr R_c(r_\omega-m_\omega(t+s))
> \mathcal K_\omega(t,s)
> \ll
> \mathfrak S_{\rm H4}(\log N)^{-\delta}.
> }
> \tag{10.3}
> \]

Here `mathfrak S_H4` is the inherited unsaved physical H4 scale on the corresponding `(d,e)`/cell aggregate.

The theorem is allowed to exploit cancellation across the **actual physical outer family**.  It is not allowed to replace the fixed target by a dense target average or to first take absolute values that erase the surviving physical signs.

Equation (10.3) is equivalent in arithmetic content to G729's reflection-autocorrelation theorem target, but it has two conceptual advantages:

1. the adversarial target is literally fixed once and for all at `2c`;
2. all descendant complexity is isolated in a family of sparse dilated lattices and their physical coefficients.

This is the narrowest G834 theorem statement.

**Status:** `OPEN`.

---

## 11. What a positive attack would now need

The master-target coordinate suggests three non-fake possibilities.

### 11.1 Physical Mobius covariance across `e`

Prove a sign-preserving transport theorem showing that, after a legal normalization of the actual `(d,e)` cells, enough of the `mu(e)`-weighted family shares a common kernel that the primitive-projector mechanism of (8.1) survives with only logarithmic restoration cost.

This must be proved with one-count and all localizers attached.  Merely summing `mu(e)` after replacing each state by a common complete convolution is illegal.

### 11.2 Exact centering of the fixed-target sparse zero mode

Prove from the actual H4 kernel that the coherent progression mode in (9.2) is annihilated before positivity.  Then a nonzero-frequency dispersion theorem might become plausible.  G782 shows why killing only oscillatory modes is insufficient.

### 11.3 New fixed-target AP/reflection theorem

Prove directly a Corradi--Katai type saving for

\[
\sum_{t\in I}
\lambda(r+mt)\lambda(2c-r-mt)
\]

uniformly in the macroscopic physical `(m,r)` range, or prove the corresponding aggregate weighted autocorrelation (10.3).  Existing fixed-coefficient affine/pretentious theorems and dense-target Fourier mean squares do not have these quantifiers.

At present no audited theorem supplies any of these three inputs.

---

## 12. Exact diagnostics

`outputs/G834/CHECKER.py` is stdlib-only.  It checks:

1. the master reflection lift (834.1) over many small `c,q,x`;
2. the root-lattice autocorrelation lift (834.4);
3. the arbitrary-weight divisor-target compression (834.7);
4. the artificial Mobius specialization (834.8);
5. the divisor-lattice intersection identity behind (7.1).

The finite checks are diagnostic only.  The displayed identities above have direct algebraic proofs.

---

## 13. Claim ledger

| Claim | G834 status |
|---|---|
| G729 reflection-autocorrelation coordinate | frozen/hash-valid input |
| G782 sparse divisor-target obstruction | frozen/hash-valid input |
| G672 deterministic target-gcd partition/sign chronology | frozen/hash-valid input |
| `R_{2c/q}(x)=R_{2c}(qx)` | **proved_lemma / new** |
| all H4 descendant targets unify to fixed master target `2c` | **proved_lemma / new** |
| lifted root modulus is `2qP` | **proved_lemma / new** |
| `G_2(2c/q)` is the `q`-divisible slice of fixed-target `G_2(2c)` | **proved_lemma / new** |
| arbitrary divisor-target sum equals one divisor-weighted fixed-target binary convolution | **proved_lemma / new** |
| complete `mu(q)` descendant sum is a coprimality-restricted binary convolution | **proved_lemma / comparison only** |
| physical `mu(e)` may be freely replaced by complete divisor Mobius inversion | **NO / illegal without covariance theorem** |
| Krishnamoorthy dense target Parseval becomes a divisor-`q` Parseval after the lift | **NO / exact no-go** |
| divisor lattices give automatic large-sieve orthogonality | **NO / coherent Gram geometry** |
| H4 always has many legal divisor descendants | **NO / may be singleton in hard range** |
| fixed-master-target theorem (10.3) | **OPEN / sharpened successor** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 14. Provenance and external-status note

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
f37a8a1cabfbc354eebadf0747de00e418392cb0e46aafb8298f6029cc3dc06c  tasks/G834.md
61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370  outputs/G729/RESULT.md
1e11801ed536d30fc238d6d42412fb0a624e0888b930b6cc573c8cf0ed571124  outputs/G782/RESULT.md
60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966  outputs/G672/RESULT.md
4bf36a931dcb4b8b6f7579bfc1f749a8f815386bf70ae12c108ffe9cf2bcdf60  outputs/G727/RESULT.md
c6ad037cb7b321cbddc8bcbb208f5529c79c45968c5cf3e3912564135be35f33  outputs/G730/RESULT.md
44a4e41bfde51dfdf89c0e1976f5b6c4143266e9ed30da201d5813669d51ce69  outputs/G782/sources/krishnamoorthy_2608.13266.pdf
```

Krishnamoorthy 2026 is used only as a comparison/no-go theorem interface, inherited from G782's direct primary-source audit.  No external theorem is used positively to prove a new H4 estimate in G834.  A 2026-09-01 web status check found arXiv `2608.13266` still listed as `v1` and found no corrected/withdrawn replacement.

No unfinished sibling result is used as evidence.  No Lean/lake was used.  No push was performed.  All G834 writes are confined to `outputs/G834`.

---

## Bottom line

The sparse divisor-descendant target family is not genuinely a family of different Corradi--Katai targets.  After the exact dilation

\[
x\mapsto qx,
\qquad q=de,
\]

all of it lives on the **single fixed adversarial target `2c`**:

\[
\boxed{
R_{2c/q}(x)=R_{2c}(qx).
}
\]

At the complete-model level, summing descendants gives one divisor-weighted fixed-target binary Liouville convolution, and even perfect Mobius weights only produce a coprimality projector.  This explains, in an exact coordinate rather than a density heuristic, why Krishnamoorthy's target-mean-square resource cannot be spent on the H4 descendant parameter.

The real unresolved object is therefore a fixed-target reflection autocorrelation sampled on a sparse family of macroscopic divisor-dilated root lattices, with the physical signed coefficient and one-count intact.  A breakthrough must control that object directly, exploit a proved physical `mu(e)` covariance before positivity, or prove an exact centering that removes its coherent fixed-target progression mode.

\[
\boxed{\textbf{H4 remains OPEN. Goldbach remains OPEN.}}
\]
