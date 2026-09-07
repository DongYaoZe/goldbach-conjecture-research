# G976 RESULT — arithmetic local-density covariance theorem for U1 A0

Date: 2026-09-01 (+08:00)  
Logical session: `s_ba90500f5e8d102ad00e62b2`

## Executive verdict

\[
\boxed{\textbf{NO NEW FIXED LOG FROM LOCAL-FACTOR FLUCTUATIONS; EXACT FINITE RESONANCE NORMAL FORM.}}
\]

G976 starts from the frozen literal A0 formula of G917 and treats it as a fixed-target signed covariance between the exact determinant-shell one-count measure and the hostile-certified constant local-density projection.

The requested local-factor/dispersion attack does **not** produce a new negative logarithm. The reason can now be stated exactly rather than heuristically:

1. all genuinely nonconstant local-density modes belong to the centered Stage-A channel A1, and frozen strict-blind G916 already gives them a fixed-power saving;
2. frozen G864/G918 delete every genuinely nonprincipal bounded/polylogarithmic Poisson/Ramanujan material mode, while the states which escape that filter are precisely principal resonances;
3. those resonances reconstruct the constant projection `\mathfrak A_E(c)` exactly;
4. after this reconstruction, A0 has **no growing Euler fluctuation family left**. It is a finite-dimensional signed functional of the bounded physical quotient `c`.

The new arithmetic normal form is as follows. Work on one fixed conditioned local cell `E`. Let `\mathcal U_E` be the odd local primes whose Euler factors have **not** already been conditioned away, and put

\[
\operatorname{rad}_E(c)
:=\prod_{\substack{p\mid c\\p>2,\ p\in\mathcal U_E}}p.
\tag{976.1}
\]

Let `\alpha_E` denote the constant projection with none of those unconditioned primes dividing the quotient; equivalently it is the formal `c=1` baseline in the same conditioning convention. At an unconditioned odd prime, frozen G703 gives

\[
m_p(0)=\frac{p^2}{p^2-1}
\qquad(p\nmid c),
\]
while
\[
m_p(1)=\frac p{p-1}
\qquad(p\mid c).
\]
Their exact ratio is

\[
\frac{m_p(1)}{m_p(0)}=1+\frac1p.
\tag{976.2}
\]

Therefore

\[
\boxed{
\mathfrak A_E(c)
=\alpha_E
\prod_{p\mid\operatorname{rad}_E(c)}\left(1+\frac1p\right)
=\alpha_E
\sum_{d\mid\operatorname{rad}_E(c)}\frac1d.
}
\tag{976.3}
\]

Repeated prime powers in `c` are irrelevant. In the flat parity-included normalization,

\[
\alpha_{\rm flat}=\frac{\pi^2}{4},
\]
so (976.3) recovers frozen G820's formula

\[
\mathfrak A_{\rm flat}(c)
=\frac{\pi^2}{4}
\prod_{\substack{p\mid c\\p>2}}
\left(1+\frac1p\right).
\tag{976.4}
\]

Now let `\mathcal X_{e,c}(N)` be G917's literal physical shell scalar and define the **quotient-resonance moments**

\[
\boxed{
\mathcal M_d(N)
:=
\sum_{\substack{(e,c)\in\mathcal K_N\\ d\mid c}}
\mathcal X_{e,c}(N),
}
\tag{976.5}
\]

where `d` is odd squarefree and supported on `\mathcal U_E`; `\mathcal M_1` is the complete signed A0 shell mass before inserting the local-density multiplier. Because the physical nonzero quotient satisfies `|c|=O(1)` on a fixed compact U1 equality cell, only `O(1)` such divisors occur.

Substituting (976.3) into G917's

\[
\mathcal A_0(N)
=\sum_{(e,c)\in\mathcal K_N}
(\mathfrak A_E(c)-1)\mathcal X_{e,c}(N)
\]
and interchanging the finite sums gives the exact identity

\[
\boxed{
\mathcal A_0(N)
=(\alpha_E-1)\mathcal M_1(N)
+\alpha_E
\sum_{\substack{d\in\mathcal D_N\\d>1}}
\frac{\mathcal M_d(N)}d,
}
\tag{976.6}
\]

where

\[
\mathcal D_N
:=\bigcup_{(e,c)\in\mathcal K_N}
\{d:d\mid\operatorname{rad}_E(c)\}.
\tag{976.7}
\]

This is the principal new result of G976. It identifies the exact arithmetic obstruction after all local resonant main terms have been collected.

On the complete oriented packet, frozen G917 gives

\[
\mathcal X_{e,-c}=\overline{\mathcal X_{e,c}}.
\]
Since `d\mid c` is even under `c\mapsto-c`, every moment satisfies

\[
\boxed{
\mathcal M_d(N)
=2\operatorname{Re}
\sum_{\substack{c>0,(e,c)\in\mathcal K_N\\d\mid c}}
\mathcal X_{e,c}(N)
\in\mathbb R.
}
\tag{976.8}
\]

Thus the local-density coefficient does not create an orientation sign. In the flat normalization all coefficients in (976.6) are positive. Any cancellation must therefore come from the physical signed/complex shell measure itself, not from the Euler multiplier.

### What local dispersion can and cannot do

For `p\nmid c`, frozen G703 gives relative centered variance

\[
\frac{\operatorname{Var}(\sigma_p)}{m_p(0)^2}
=\frac{2}{p^2(p-1)}
\asymp p^{-3}.
\tag{976.9}
\]

Hence the local variance reservoir is absolutely summable:

\[
\sum_p\frac{2}{p^2(p-1)}<\infty.
\]
More sharply, beyond a cutoff `z`,

\[
\prod_{p>z}
\left(1+\frac{2}{p^2(p-1)}\right)-1
=O(z^{-2}).
\tag{976.10}
\]

Similarly, once `z` exceeds every prime factor of the bounded physical quotient `c`, the remaining generic constant-product tail is common to every `c` fibre and satisfies

\[
\prod_{p>z}(1-p^{-2})^{-1}
=1+O(z^{-1}).
\tag{976.11}
\]

Both estimates are elementary; no prime number theorem is needed. Choosing `z` as a sufficiently large fixed power of `L=\log N` makes these tails arbitrarily fixed-log small under the already-certified fixed-polylogarithmic absolute restoration envelope.

Therefore the high-Euler tail is **not** the A0 obstruction. Nor is there a logarithmically divergent fluctuation variance to exploit. The centered finite-prime modes are exactly A1 and are already fixed-power small by G916. The nonprincipal material Fourier modes are power-small by G864/G918. The only arithmetic modes left after those operations are precisely the finite principal moments in (976.6).

Consequently, on every compact strict cell, the full Stage-A local-density covariance has the sharpened structure

\[
\boxed{
\text{Stage-A arithmetic covariance}
=
(\alpha_E-1)\mathcal M_1
+\alpha_E\sum_{d>1}\frac{\mathcal M_d}{d}
+O\!\left(Q_0P L^{-4}H^{-1/20+o(1)}
+Q_0P L^{-4-A}\right),
}
\tag{976.12}
\]

for arbitrary prescribed fixed `A`, using the frozen G916 A1 theorem and the certified Euler/smooth tails. Thus, **after subtracting all principal resonant terms displayed in (976.6), the remaining local-density error is already fixed-power/arbitrary-log small.**

This resolves the arithmetic-local-density part of the task negatively but sharply: there is no further local-factor fluctuation theorem to prove inside A0. A0 itself *is* the finite principal resonance.

### Why probabilistic centering does not help

Let

\[
\mu_N(c):=\sum_{e:(e,c)\in\mathcal K_N}\mathcal X_{e,c}(N)
\]
be the signed/complex pushforward of the exact physical one-count shell to the bounded quotient space. Then

\[
\mathcal A_0(N)
=\sum_c\kappa_E(c)\mu_N(c),
\qquad
\kappa_E(c)=\mathfrak A_E(c)-1.
\tag{976.13}
\]

This is sometimes naturally called a covariance, but it is not a centered probability covariance: `\mu_N` is signed/complex and `\kappa_E` has a nonzero constant component. For any scalar `\lambda`, exactly

\[
\mathcal A_0
=\lambda\mathcal M_1
+\sum_c(\kappa_E(c)-\lambda)\mu_N(c).
\tag{976.14}
\]

Choosing `\lambda` to make the second coefficient vector have zero mean with respect to an auxiliary reference measure merely transfers the same-order universal resonance into `\lambda\mathcal M_1`. Unless a new theorem already controls `\mathcal M_1`, this is bookkeeping, not a saving.

The most natural choice `\lambda=\alpha_E-1` gives exactly

\[
\boxed{
\mathcal A_0
=(\alpha_E-1)\mathcal M_1
+\alpha_E
\sum_{d>1}\frac{\mathcal M_d}{d},
}
\]
so the centered remainder consists only of finitely many quotient-divisibility biases. There is no growing `c`-family: `c=O(1)` physically. A finite Fourier/dispersion transform in `c` therefore has only `O(1)` dimension and cannot generate an `N`-dependent logarithmic gain by orthogonality alone.

### One-count chronology

The reduction does not replace the exact one-count measure by a free residue average. Each `\mathcal M_d` retains, through `\mathcal X_{e,c}`, all of G917's literal data:

- the actual Poisson coefficients
  \[
  \mathcal C_{j,1}(ea_1;r_1p_1)
  \overline{\mathcal C_{j,2}(ea_2;r_2p_2)};
  \]
- the exact determinant shell
  \[
  a_2r_1p_1-a_1r_2p_2=cn;
  \]
- the deterministic one-count membership;
- primitive gcd and conditioned local projectors;
- residual and hard-prime restrictions;
- the slow fixed-target phase
  \[
  e\!\left(-\frac{Nec}{r_1r_2p_1p_2}\right).
  \]

The residual Möbius pair is already `+1`; `\kappa(1)=1`; the root-number phase has already been spent in the exact reassembly. G976 does not resurrect any of these signs.

Frozen G916 is especially relevant: its BV progression theorem proves that the actual smooth Poisson material coefficient equidistributes divisibility subclasses to the expected `1/m` proportions with fixed-power error. In A1 those main terms cancel against the subtracted `\mathfrak A_E(c)`. In A0 there is no centered subtraction; the same progression main reconstructs the moments in (976.6). Applying the same dispersion a second time would simply reproduce the principal resonance.

### Sharp obstruction and minimal successor theorem

G976 therefore isolates a smaller theorem target than “control arbitrary local-density fluctuations.” The exact remaining arithmetic object is the finite vector

\[
\boxed{
\bigl(\mathcal M_d(N)\bigr)_{d\in\mathcal D_N}.
}
\tag{976.15}
\]

The weakest sufficient theorem is the **single weighted quotient-resonance covariance estimate**

> **G976.R — fixed-target quotient-resonance theorem.** For every sufficiently large adversarial even `N` and every maintained compact strict U1 equality cell, prove for some fixed `\delta>0`
> \[
> \boxed{
> \left|
> (\alpha_E-1)\mathcal M_1(N)
> +\alpha_E
> \sum_{\substack{d\in\mathcal D_N\\d>1}}
> \frac{\mathcal M_d(N)}d
> \right|
> \ll Q_0P L^{-4-\delta}.
> }
> \tag{976.16}
> \]
> Every `\mathcal M_d` must use the literal G917 physical shell measure and actual Poisson coefficient; no target averaging and no coefficient-uniform positive replacement are permitted.

Equation (976.16) is exactly G917's aggregate A0 theorem rewritten in its minimal arithmetic resonance basis. It permits cancellation among all bounded `c`, `e`, and divisor-resonance layers. It is weaker than requiring individual bounds for every `\mathcal M_d`.

A stronger but modular sufficient theorem would prove

\[
|\mathcal M_d(N)|
\ll Q_0P L^{-4-\delta}
\qquad(d\in\mathcal D_N)
\tag{976.17}
\]
for every one of the `O(1)` physical resonant divisors. Nothing in the current local-density algebra proves (976.17).

The most important component is `\mathcal M_1`: it is the complete physical resonant shell mass with no quotient-divisibility oscillation at all. Even if every nontrivial `d>1` bias were controlled separately, the universal term

\[
(\alpha_E-1)\mathcal M_1
\]
remains. In the flat normalization its coefficient is

\[
\frac{\pi^2}{4}-1,
\]
a fixed positive constant. This makes precise why a pure local-factor fluctuation argument cannot finish A0.

G722/G819 explain what would be needed analytically: a genuinely signed fixed-target theorem for the actual determinant-shell/Poisson one-count covariance before a coefficient-uniform positive norm. Alternatively G924 shows that moving earlier, before Stage-A volume and the Irving Cauchy split, a pre-Cauchy half-material theorem could bypass A0 entirely. G976 proves neither route.

No new external analytic theorem is used positively by G976. All new positive statements are exact Euler/divisor algebra and finite-dimensional covariance reductions from frozen project inputs. Therefore no new primary-source literature theorem is imported.

\[
\boxed{\textbf{A0 remains OPEN. U1 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Evidence and dependency gate

Frozen/read-only, sidecar-matching inputs used positively:

- G917 — literal A0 shell scalar and exact physical one-count measure;
- G916 — strict-blind fixed-power closure of centered A1 by actual Poisson BV progression equidistribution;
- G918 — exact nonprincipal/resonant Poisson-Ramanujan filter and reconstruction of the A0 constant projection;
- G703 — one-prime material constant means and summable centered variance;
- G820 — constant projection, flat closed form, and aggregate real A0 scalar;
- G864 — actual Poisson coefficient and one-sided resonant Archimedean operator;
- G819 — Stage-A continuous-shell/projective one-count representation;
- G722 — fixed-quotient determinant/projective criticality and positive-method barrier;
- G725/G922 — centering/gauge no-go: moving the constant mode does not create a local-density cancellation;
- G924 — pre-Cauchy bypass architecture, used only to classify a distinct successor route.

At the G976 dependency gate, `outputs/G974`, `outputs/G975`, and `outputs/G977` did not yet contain `RESULT.md`; no unfinished sibling claim was used.

No external theorem is used positively. No target averaging. No Lean/lake. No push.

---

## 2. Exact signed pushforward formulation

For one conditioned cell `E`, define the literal signed/complex measure on the bounded quotient family by

\[
d\omega_N(e,c;j,\text{shell})
:=
\mathcal C_{j,1}
\overline{\mathcal C_{j,2}}
 e\!\left(-\frac{Nec}{r_1r_2p_1p_2}\right)
 d\nu^{\mathrm{phys}}_{j,e,c,N}.
\tag{976.18}
\]

Then

\[
\mathcal X_{e,c}(N)=\int d\omega_N(e,c;\cdot)
\tag{976.19}
\]
and

\[
\mathcal A_0(N)=\int \kappa_E(c)\,d\omega_N.
\tag{976.20}
\]

The word “covariance” must therefore be read as a signed pairing. There is no positive probability measure and no automatic conditional-expectation identity. The only exact local projection is the uniform primitive-CRT projection which produced `\mathfrak A_E(c)` upstream; applying that projection has already removed the centered local modes.

This distinction prevents a false variance proof: zero mean in the reference CRT measure does not imply zero pairing against `d\omega_N`, exactly as frozen G725/G922 emphasize.

---

## 3. Proof of the local-density divisor formula

At each unconditioned odd prime `p`, frozen G703 gives the primitive material mean

\[
m_p(c)=
\begin{cases}
\dfrac{p^2}{p^2-1},&p\nmid c,\\[4pt]
\dfrac p{p-1},&p\mid c.
\end{cases}
\tag{976.21}
\]

The ratio computation (976.2) is exact:

\[
\frac{p/(p-1)}{p^2/(p^2-1)}
=\frac{p+1}{p}.
\]

Factor out every generic mean into `\alpha_E`. Since already-conditioned factors are omitted from both cases, only unconditioned prime divisors of `c` change the product. This proves the first equality in (976.3).

The second equality follows by expanding the squarefree Euler product:

\[
\prod_{p\mid r}\left(1+\frac1p\right)
=\sum_{d\mid r}\frac1d
\qquad(r\text{ squarefree}).
\tag{976.22}
\]

No analytic input occurs.

---

## 4. Proof of the resonance-moment transform

Insert (976.3) into G917:

\[
\begin{aligned}
\mathcal A_0
&=\sum_{e,c}
\left(
\alpha_E\sum_{d\mid\operatorname{rad}_E(c)}\frac1d-1
\right)\mathcal X_{e,c}\\
&=(\alpha_E-1)\sum_{e,c}\mathcal X_{e,c}
+\alpha_E\sum_{e,c}
\sum_{\substack{d\mid\operatorname{rad}_E(c)\\d>1}}
\frac{\mathcal X_{e,c}}d.
\end{aligned}
\tag{976.23}
\]

The physical quotient family is finite, so the order of summation may be exchanged with no convergence issue. The inner condition is exactly `d|c` for the permitted squarefree `d`, yielding (976.6).

This is not an approximation, truncation, or probabilistic model.

---

## 5. Euler-tail and variance audit

For `0<x\le1/4`,

\[
-\log(1-x)\le2x.
\]
Hence for `z\ge2`,

\[
\log\prod_{p>z}(1-p^{-2})^{-1}
\le2\sum_{n>z}n^{-2}
\ll z^{-1},
\]
which proves (976.11).

Likewise

\[
\log\prod_{p>z}
\left(1+\frac{2}{p^2(p-1)}\right)
\le
\sum_{p>z}\frac{2}{p^2(p-1)}
\ll\sum_{n>z}n^{-3}
\ll z^{-2},
\]
which proves (976.10).

Thus increasing the local cutoff only improves a summable tail. There is no logarithmic variance growth. This is exactly the opposite of a setting where a central-limit or large-sieve accumulation might provide a new `L^{-\delta}`.

---

## 6. Why the G916 dispersion mechanism stops exactly at A0

G916's elementary BV progression lemma is

\[
\sum_{m\mid a}f(a)
=\frac1m\sum_af(a)+O(\|f\|_{BV}).
\tag{976.24}
\]

The actual material coefficient has `\|f\|_{BV}\ll L^C`. After opening the primitive gcd and local divisor expansions, every small divisor state therefore has a deterministic main proportional to the unrestricted material mass plus a fixed-power small discrepancy.

For A1, the local multiplier is centered:

\[
\mathfrak S_E-\mathfrak A_E(c).
\]
The deterministic progression mains reconstruct `\mathfrak A_E(c)` and cancel against this subtraction. Only the fixed-power discrepancy remains.

For A0, the multiplier is already

\[
\mathfrak A_E(c)-1.
\]
There is no second centered subtraction. The deterministic progression main is therefore the desired A0 resonance itself. Reapplying (976.24) does not produce another discrepancy; it reproduces (976.6).

This is the cleanest arithmetic explanation for the stopping point:

\[
\boxed{
\text{BV/local dispersion proves equidistribution around the main; A0 is the main.}
}
\tag{976.25}
\]

---

## 7. Exact finite-dimensional obstruction

Because `|c|\le C_{\rm cell}` for a fixed compact cell,

\[
\#\mathcal D_N=O_{C_{\rm cell}}(1).
\]
All local-density information in A0 is therefore compressed to a fixed finite coefficient vector

\[
\left(\alpha_E-1,\ \frac{\alpha_E}{d_2},\ldots,\frac{\alpha_E}{d_J}\right).
\]

No length in this vector tends to infinity with `N`. A finite Fourier transform, finite dispersion matrix, or finite variance decomposition can only change the norm by a constant depending on the cell. It cannot by itself manufacture a negative power of `\log N`.

This statement does **not** prove a lower bound for the actual A0 scalar. The physical moments may cancel strongly. It proves only that such cancellation would be a new theorem about the fixed-target one-count/Poisson shell measure, not a consequence of local Euler fluctuations.

---

## 8. Minimal successor hierarchy

The exact hierarchy after G976 is:

1. **Arithmetic-local modes:** closed. Centered modes and nonprincipal modes are fixed-power/arbitrary-log small by G916/G918.
2. **Euler tail:** closed. It is summable and can be truncated beyond any required logarithmic margin.
3. **Finite principal resonance vector:** open. It is (976.15).

The minimal theorem is the one scalar estimate (976.16).

A useful stronger hierarchy would be:

- first prove the universal resonant mass theorem
  \[
  |\mathcal M_1|\ll Q_0P L^{-4-\delta};
  \]
- then prove the finitely many quotient-divisibility bias estimates
  \[
  |\mathcal M_d|\ll Q_0P L^{-4-\delta},\qquad d>1.
  \]

But this decomposition is theorem engineering only. The project should not demand it if a direct signed estimate for their weighted combination is available.

A theorem which averages over the target `N` is not a substitute. A theorem which first replaces the actual Poisson/one-count measure by arbitrary positive coefficients is also not enough: G722/G819 show the resulting determinant/projective energy is critical.

---

## 9. Diagnostics

`outputs/G976/check_g976.py` uses standard-library exact rational arithmetic and finite sanity checks. The preserved output is

```text
PASS conditioned local-density divisor expansion
PASS exact finite quotient-resonance moment transform
PASS Hermitian real resonance moments
PASS summable generic/variance Euler tails
G976 EXACT ARITHMETIC COVARIANCE DIAGNOSTICS PASS
```

It checks:

- (976.22) for many `c` and several excluded/conditioned prime sets;
- the exact transformation from direct `\sum_c(\alpha_E\prod(1+1/p)-1)X_c` to the moment formula (976.6) for arbitrary signed complex stand-in masses;
- Hermitian reality of the `\pm c` resonance moments;
- the elementary summability bounds for the generic Euler and centered-variance tails.

Finite diagnostics are not proofs of the infinite asymptotic claims; Sections 3--7 contain the proofs/reductions.

---

## 10. Claim ledger

| Claim | G976 status |
|---|---|
| G917 literal A0 physical shell formula | **frozen/hash-valid input** |
| centered Stage-A A1 fixed-log/power saving | **frozen strict-blind G916 input** |
| nonprincipal Poisson/Ramanujan material modes | **frozen G864/G918: fixed-power small** |
| resonant divisor states reconstruct `\mathfrak A_E(c)` | **frozen G916/G918 input** |
| conditioned ratio `m_p(1)/m_p(0)=1+1/p` | **proved exact** |
| conditioned divisor formula (976.3) | **NEW proved exact algebra** |
| finite resonance-moment transform (976.6) | **NEW proved exact algebra** |
| every resonance moment is real after orientation pairing | **proved exact from G917 symmetry** |
| high generic Euler tail | **summable / arbitrary-log removable** |
| high centered local variance tail | **summable / arbitrary-log removable** |
| local-factor variance supplies a growing logarithmic reservoir | **NO** |
| probabilistic centering of `\kappa_E(c)` removes A0 | **NO; transfers a multiple of `\mathcal M_1`** |
| finite `c`-dispersion alone yields `L^{-\delta}` | **NO coefficient-free mechanism** |
| after all resonant main terms are subtracted, local arithmetic remainder | **already fixed-power/arbitrary-log small** |
| quotient-resonance theorem (976.16) | **OPEN** |
| A0 | **OPEN** |
| U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing reusable statement

> **G976 arithmetic A0 resonance normal form.** On one fixed conditioned U1 cell, let `alpha_E` be the generic primitive-material constant projection and `rad_E(c)` the odd squarefree product of the unconditioned primes dividing the bounded quotient `c`. The local means satisfy `m_p(p|c)/m_p(p∤c)=1+1/p`, hence
> \[
> A_E(c)=\alpha_E\prod_{p|rad_E(c)}(1+1/p)
> =\alpha_E\sum_{d|rad_E(c)}1/d.
> \]
> If
> \[
> M_d(N)=\sum_{(e,c)\in K_N,\ d|c}X_{e,c}(N),
> \]
> then the literal G917 scalar is exactly
> \[
> A_0(N)=(\alpha_E-1)M_1(N)
> +\alpha_E\sum_{d>1}M_d(N)/d,
> \]
> over only `O(1)` squarefree divisors because `c=O(1)`. The `c↔-c` involution makes every `M_d` a real Hermitian aggregate. All genuinely nonconstant local modes are A1 and have a fixed-power saving by strict-blind G916; G864/G918 kill nonprincipal material modes; generic Euler and centered-variance tails are summable (`O(z^{-1})` and `O(z^{-2})`). Therefore after all principal resonant terms above are subtracted, the remaining local-density error is already fixed-power/arbitrary-log small. There is no further logarithmic fluctuation reservoir inside A0. The exact survivor is the finite vector of principal quotient-divisibility shell moments `M_d`, especially the universal mass `M_1`. A successful next theorem must prove a signed fixed-target estimate for the displayed weighted combination using the actual Poisson/one-count shell measure, or move earlier to an unsplit/pre-Cauchy architecture; local Euler dispersion alone cannot close it.

\[
\boxed{\textbf{A0 OPEN; U1 OPEN; Goldbach OPEN.}}
\]
