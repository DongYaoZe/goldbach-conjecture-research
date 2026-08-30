# G112 RESULT — shifted-prime Möbius average mapping audit

## Status

**Verdict: VARIABLE-DIRECTION MISMATCH, rigorously established for the audited additive-shift / average-Hardy–Littlewood–Chowla theorem interfaces. No usable saving for the fixed-target Goldbach packet follows from those theorems.**

This is a theorem-interface obstruction, not a claim that no future theorem can estimate the packet. The literature audited below averages an **additive shift** entering a unit-slope Möbius form. The Goldbach packet averages a prime `p` that is simultaneously a weight index and a **slope/dilation/modulus parameter** in `N-pr` while `N` is fixed. Those roles are algebraically inequivalent.

The target audited here is the G112 packet

\[
T_\alpha(N)
 = \sum_{p\le \alpha}\log p
   \sum_{\substack{r<N/p\\ P^-(r)>\alpha}}
   \mu(r)\Lambda(N-pr),
\tag{1}
\]

with the Route064/G99 canonical variant replacing `P^-(r)>alpha` by `P^-(r)>p` and carrying the squarefree/least-prime support. The obstruction below applies to both versions.

---

## 1. Exact theorem map from the audited literature

### Murty–Vatwani, *Twin primes and the parity problem*, JNT 180 (2017), 643–659

Their equation (1.2) is the **fixed-shift conjecture**

\[
\sum_{n\le x}\Lambda(n)\mu(n+h)=o(x)
\]

for fixed nonzero `h`. Their shifted-Möbius Elliott–Halberstam statement `EH_{mu_h}` is itself conjectural, and Theorem 1.1 is conditional on Elliott–Halberstam-type hypotheses for a **fixed even h**. They also recall the corrected Elliott conjecture for general affine forms of bounded multiplicative functions, but that is a conjectural framework, not an unconditional mixed `mu`–`Lambda` theorem usable here.

**Consequence for G112:** Murty–Vatwani supplies motivation for the parity obstruction, not an unconditional estimate for (1), and it does not average a varying coefficient `p` in `N-pr`.

### Matomäki–Radziwiłł–Tao, *An averaged form of Chowla's conjecture*, arXiv:1503.05121

The main theorem in the source (`Theorem [Chowla's conjecture on average]`, label `main`) gives, for `10 <= H <= X`,

\[
\sum_{h_1,\ldots,h_k\le H}
\left|\sum_{n\le X}\lambda(n+h_1)\cdots\lambda(n+h_k)\right|
\ll k\left(\frac{\log\log H}{\log H}+\frac1{\log^{1/3000}X}\right)H^kX.
\]

Every averaged parameter is an **additive shift** `h_i`; all linear forms have the same leading coefficient in the common variable `n`. There is no von Mangoldt factor and no coefficient/modulus average.

### Matomäki–Radziwiłł–Tao, *Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges*, arXiv:1707.01315

Theorem `Averaged correlations` (label `unav-corr`) treats, for `X^{sigma+eps} <= H <= X^{1-eps}`, almost all additive shifts `h` in correlations such as

\[
\sum_{X<n\le2X}\Lambda(n)\Lambda(n+h).
\]

Its Goldbach part (iv) proves the expected asymptotic for

\[
\sum_n\Lambda(n)\Lambda(N-n)
\]

for **all but** `O(H log^{-A}X)` integers `N` in `[X,X+H]`. Thus it is explicitly an **almost-all-N** theorem, not uniform control for an adversarial fixed target `N`.

### Lichtman, *Averages of the Möbius Function on Shifted Primes*, QJM 73 (2022), 729–757

Theorem 1.1 states

\[
\sum_{h\le H}\left|\sum_{q\le X,\ q\ {
m prime}}\mu(q+h)\right|
=o(H\pi(X))
\]

when `H<X` and `log H/log_2 X -> infinity`; for `H=X^theta`, it gives the quantitative factor `(log X)^{-1/3+delta}`.

Theorem 1.3 / the higher-correlation statement has the shape

\[
\sum_{h_1,\ldots,h_m\le H}
\left|\sum_{n\le X}
  \prod_{j=1}^m\mu(n+h_j)
  \prod_{i=1}^k\Lambda(n+a_i)
\right|,
\]

where the prime tuple `a_i` is **fixed**. The full technical Theorem 6.2 (source label `thm:mainChowla`) still averages only the additive shifts occurring in `mu(n+h_j)`; its auxiliary `G(n)` is fixed while the `h_j` vary. The paper itself emphasizes that the shift input to Möbius is the variable being averaged.

### Lichtman–Teräväinen, *On the Hardy–Littlewood–Chowla conjecture on average*, Forum Math. Sigma 10 (2022), e57; arXiv:2111.08912

Theorem 1.2 is the strongest direct near-hit found. For fixed `h_2,...,h_k,a_1,...,a_l` and

\[
(\log X)^{\ell+\varepsilon}\le H\le \exp((\log X)^a),
\]

it proves

\[
\sum_{h_1\le H}
\left|\sum_{n\le X}
 \mu(n+h_1)\cdots\mu(n+h_k)
 \Lambda(n+a_1)\cdots\Lambda(n+a_\ell)
\right|
\ll HX\frac{\log\log H}{\log H}.
\tag{2}
\]

Theorem 1.6 extends this to non-pretentious multiplicative functions, but the geometry is unchanged: `h_1` is an **additive shift** in a unit-slope multiplicative form, while every `a_i` is fixed.

**Bottom line of the literature map:** the later theorems substantially improve the *length* of the legal additive-shift average, but none turns a varying leading coefficient into a legal shift variable.

---

## 2. Algebraic obstruction: the slope-ratio invariant

For fixed `N` and `p`, the inner correlation in (1) is built from the two affine forms

\[
L_\mu(r)=r,\qquad L_\Lambda(r)=N-pr.
\]

Their slopes in `r` are `1` and `-p`, so the slope ratio is

\[
\frac{L_\Lambda'}{L_\mu'}=-p.
\tag{3}
\]

Under any nonconstant common affine reparametrization `r=A n+B`, the slopes become `A` and `-pA`; the ratio (3) is unchanged.

By contrast, every mixed additive-shift theorem above has forms such as

\[
\mu(n+h),\qquad \Lambda(n+a),
\]

or products of such forms. Their slopes in the common variable are equal, hence the ratio is `+1` (and remains `+1` after a common affine reparametrization, including a common reversal).

For every positive prime `p`,

\[
-p\ne 1.
\]

Therefore **no nondegenerate affine change of the common summation variable can turn the pair `(r, N-pr)` into a pair of ordinary additive translates of one common variable.** This is a formal obstruction, not a heuristic.

A finite identity check in `outputs/G112/mapping_audit.py` independently verifies the exact alternative normal forms below and that `r-(N-pr)` is not constant across two or more values of `r`.

---

## 3. Every natural change of variables leaves the wrong parameter direction

### 3.1 Prime-variable form

Put

\[
q=N-pr.
\]

Then exactly

\[
\sum_r\mu(r)\Lambda(N-pr)
=
\sum_{\substack{q<N\\q\equiv N\pmod p}}
\Lambda(q)\,
\mu\!\left(\frac{N-q}{p}\right),
\tag{4}
\]

with the corresponding support restrictions.

Thus `p` becomes simultaneously

1. the modulus of the progression `q ≡ N (mod p)`, and
2. the denominator/dilation in the Möbius argument `(N-q)/p`.

Equation (4) is **not** `Lambda(q) mu(q+h)`. The Möbius argument is a quotient along one residue class.

The roughness condition becomes

\[
P^-\!\left(\frac{N-q}{p}\right)>\alpha
\]

(or `>p` in the G99 canonical least-prime version), which is also a quotient-side selector absent from the shift theorems.

### 3.2 Progression-coordinate form

Write

\[
N=pH_p+a_p,\qquad 0\le a_p<p,
\]

and set `k=H_p-r`. Then

\[
N-pr=pk+a_p,\qquad r=H_p-k,
\]

so the inner sum becomes, over the corresponding `k` interval,

\[
\sum_k \mu(H_p-k)\Lambda(pk+a_p)\,1_{P^-(H_p-k)>\alpha}.
\tag{5}
\]

This is the most tempting attempted conversion: the Möbius factor now looks like a reflected translate. But the prime factor has leading coefficient `p`, and both its residue `a_p=N mod p` and the translate `H_p=floor(N/p)` vary with `p`. Theorems (2) and Lichtman's predecessors require `Lambda(n+a_i)` with **fixed unit slope and fixed `a_i`**. They do not cover the family `Lambda(pk+a_p)` averaged over growing primes `p`.

### 3.3 Multiple-of-p form

Putting `y=pr` gives

\[
\sum_{\substack{y<N\\p\mid y}}
\mu(y/p)\Lambda(N-y),
\tag{6}
\]

again a sparse dilation/projection coefficient, not a translated Möbius function.

These three exact forms exhaust the obvious attempts to move the coefficient `p` from the prime argument. In each form, `p` remains a slope, modulus, or quotient parameter rather than a legal additive shift.

---

## 4. Why the outer p-average does not repair the mismatch

The target has

\[
\sum_{p\le\alpha}\log p\,(\cdots).
\]

There are two separate roles to track.

### 4.1 `p` inside `N-pr` is the fatal role

The literature averages `h` while the coefficient of the common variable is fixed. In (1), changing `p` changes the coefficient of `r`, and in (4) changes both modulus and quotient map. Averaging over many such coefficients is not an average over translations.

The general affine Elliott *conjecture* quoted by Murty–Vatwani does not help: it is conjectural, it concerns bounded multiplicative functions, and it does not supply an unconditional mixed `mu`–`Lambda` estimate uniform in a growing affine coefficient `p` and a growing fixed target `N`.

### 4.2 The `log p` weight is not present in the shift theorems either

Even in the counterfactual world where `p` could be identified with a legal shift `h`, the available bounds are unweighted `L^1` averages over **all integer shifts**. Restricting to prime shifts and inserting `log p` can only be justified from those positive `L^1` bounds by the crude inequality `log p <= log alpha`, which costs a factor `log alpha`. No audited theorem gives the required von-Mangoldt weight in the **shift variable**.

This is secondary to the slope mismatch, but it prevents treating `log p` as a harmless decoration.

---

## 5. Roughness does not become a legal shift condition

For G112 the selector is `P^-(r)>alpha`; for the G99 least-prime face it is often `P^-(r)>p` together with squarefree support.

- In the prime-variable form (4), roughness is imposed on `(N-q)/p`.
- In the progression-coordinate form (5), it is imposed on `H_p-k`.
- If one expands the roughness condition by inclusion–exclusion/Buchstab-type decompositions, extra divisors of `r` produce forms with coefficient `pd` (and corresponding moduli `pd`) rather than eliminating the dilation.

Hence roughness is not a route from a coefficient average to an additive-shift average. It makes the family more coefficient-dependent.

---

## 6. Fixed-N uniformity is a separate hard failure

G112 requires a fixed adversarial target `N`.

1. Lichtman and Lichtman–Teräväinen average over `h`; their other shifts `a_i` are fixed parameters. Their statements do not give a pointwise bound for a prescribed growing `N` after any attempted identification.
2. “Almost all shifts” never implies a bound for one specified shift; the specified target may lie in the exceptional set.
3. MRT's long-shift Goldbach theorem explicitly gives the Goldbach asymptotic for **most `N` in an interval**, not every fixed `N`. The G112 packet cannot average `N` because its target is held fixed.
4. In (4), the fixed `N` also selects a different residue `N mod p` for every `p`, so a theorem uniform only in a fixed shift/residue would still need a new simultaneous-uniformity statement.

Thus there is no hidden “average p = average N” conversion.

---

## 7. Range audit: the near-hit is numerically long enough, but points in the wrong direction

This check is useful because it rules out the possibility that the only issue is an insufficient averaging length.

### Subpower cutoff

Route064 permits a scale such as

\[
\alpha=\exp((\log\log N)^3).
\]

If `p` were a genuine additive shift and `X` were of order `N`, then eventually

\[
(\log X)^{1+\varepsilon}\ll \alpha
\ll \exp((\log X)^a)
\]

for every fixed small `a>0`. Therefore the **numerical H-range** of Lichtman–Teräväinen Theorem 1.2(i) would be satisfied.

But even under this counterfactual identification, its relative gain is only

\[
G_{LT}(\alpha)\asymp \frac{\log\alpha}{\log\log\alpha}.
\]

Route065's parity budget requires a gain larger than roughly

\[
G_{req}(\alpha)\asymp
\frac{\log N\,\log\log\alpha}{\log\alpha}.
\]

For `log alpha=(log log N)^3`,

\[
\frac{G_{LT}}{G_{req}}
\asymp
\frac{(\log\log N)^6}
     {\log N\,(\log\log\log N)^2}
\longrightarrow 0.
\]

So at the subpower cutoff, the strongest direct later average-HLC saving is **far too weak even before the variable-direction mismatch**, and the prime weight `log p` would only worsen a deduction from an all-shift `L^1` bound.

### Fixed-power cutoff

For a hypothetical genuine shift range `H=X^theta`, Lichtman Theorem 1.1 gives a log-power quantitative saving, which would be large enough in magnitude to beat the Route065 iterated-log parity tax associated with fixed-power `alpha=N^eta`. This is only a **counterfactual magnitude benchmark**: the variable in (1) is not a shift, the prime-side slope varies with `p`, and the `log p` shift-weight is not covered.

Thus Route065's observation that fixed-power `alpha` is strategically more forgiving is consistent with the literature, but it does not create a legal theorem application.

---

## 8. Exact obstruction statement usable by the parent route

The following statement is safe to import into synthesis:

> **G112 mapping obstruction.** Fix `N` and let `p>0`. The mixed forms in the least-prime/unique-small-prime parity packet are `L_1(r)=r` and `L_2(r)=N-pr`, whose slope ratio is `-p`. This ratio is invariant under every common nondegenerate affine reparametrization. The unconditional MRT/Lichtman/Lichtman–Teräväinen average-Chowla / average-Hardy–Littlewood–Chowla theorems average additive translates of a common unit-slope variable (slope ratio `+1`), with the von Mangoldt shifts fixed. Therefore their averaging variable cannot be identified with the Goldbach prime coefficient `p`. Reparametrizing by `q=N-pr` instead yields `Lambda(q) mu((N-q)/p)` on `q ≡ N (mod p)`, retaining a quotient and modulus depending on `p`. The roughness selector and fixed-`N` requirement are not covered either. Consequently these theorems furnish **no rigorous saving for the G112 p-average**.

What would actually be needed is a theorem of a different interface, for example a bound uniform in fixed `N` for a coefficient/modulus average of reflected affine forms such as

\[
\sum_{p\le\alpha}\log p
\sum_r \mu(r)\,1_{P^-(r)>\alpha}\Lambda(N-pr),
\]

or an equivalent prime-progression/quotient formulation, with the exact roughness and squarefree selectors retained. Such a theorem is essentially the new analytic input already isolated by Routes064–065/G100, not a corollary of established average-shift results.

---

## Final classification

- **Usable saving obtained from established shifted-prime / average-HLC theorems:** **NO**.
- **Reason:** **variable-direction mismatch**, strengthened by roughness, growing-coefficient, prime-shift-weight, and fixed-`N` uniformity failures.
- **Rigorous component:** slope-ratio invariant plus exact identities (4)–(6).
- **Subpower alpha:** even a counterfactual legal application of the best later `log log H / log H` shift saving would miss the Route065 parity budget by an asymptotically large factor.
- **Required next theorem:** coefficient/dilation/modulus-average Möbius–von-Mangoldt cancellation uniform in fixed `N`, not another theorem averaging ordinary additive shifts.
