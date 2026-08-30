# G519 RESULT — H4 fixed-target outer convolution logarithmic cancellation attack

Date: 2026-08-31  
Durable child: `goldbach-g519-260830`

**Durable-registry note.** While this child investigation was still in progress, parent `PARENT_ROUTE_221_project_closeout.md` closed the project notebook and reclassified undelivered G519 as `DEFERRED FUTURE RESEARCH`. The durable task was therefore already terminal with completion reference `deferred-future-research:file:synthesis/PARENT_ROUTE_221_project_closeout.md#sha256=9feb87d503c62c500db5146015694fea6337332ffcf47fab7ef99193fe331a3a` before this RESULT froze. LWS correctly refused replacing that terminal completion reference. The present `outputs/G519` artifact is a post-closeout execution/refinement of the deferred H4 wall; it is **not** automatically incorporated into or certified by Route221.

## Verdict

**STRUCTURAL PROGRESS + NEGATIVE WHOLE-FAMILY CERTIFICATE. Goldbach remains OPEN.**

G519 attacks the exact Route219 whole-family object

\[
\mathcal S(C)=\sum_{Br+m=C}A_X(r)G_{K,Q}(m),
\]

where

\[
A_X(r)=\sum_{un=r}\mu(u)\mu(n)w_1(u)w_2(n),
\qquad
G_{K,Q}(m)=\sum_{kE=m}\mu(E)(\log k)w_3(k)w_4(E),
\]

with the actual H4 scales

\[
X,B=N^{o(1)},\qquad BXY\asymp C,\qquad KQ/B\asymp XY,
\]

and fixed adversarial Goldbach target `C`.

No unconditional arbitrary-logarithmic or subpower saving for the **whole localized family** is proved. The strongest new conclusions are instead exact barrier lemmas:

1. **Localized `μ*log` is not a localized `Λ`.** On every hard divisor shell, the two cumulative `Λ` terms cancel exactly; smooth compact shells have the same cancellation by Stieltjes/partial summation. Therefore uniform Titchmarsh theorems for `Λ(n)τ(f-n)` cannot be inserted merely by “completing” `G_{K,Q}`.
2. **Each individual localized Fourier factor does satisfy Davenport-type arbitrary-log decay**, because one macroscopic Möbius variable remains available. However any coefficient-blind Fourier pairing with Parseval/Cauchy is exactly critical: its diagonal energy is of size `XY` after the identity `KQ/B=XY` is restored. A fixed number of logarithms cannot pay the missing square-root power.
3. The unlocalized identities
   \[
   \mu*\log=\Lambda,
   \qquad
   \mu*\mu=\kappa=\tau*\mu^{*4}
   \]
   are exact, but using them globally converts the problem into a signed family of reflected prime/divisor correlations with a long scaling/divisor parameter. The published Assing–Blomer–Li interfaces audited here do not accept that family.

Thus Route219's weak successor target remains genuinely open:

\[
\boxed{
\sum_{Br+m=C}A_X(r)G_{K,Q}(m)
\ll_A XY(\log N)^{-A}
}
\]

for every populated exact H4 bulk tensor and fixed adversarial `C`. In fact any uniform saving `XY/\Psi(N)` with `\Psi(N)\to\infty` would already be new useful progress.

---

## 1. Exact Route219 object and critical mass

Parent Route219 compresses the complete beyond-joint-root normalized H4 bulk by grouping

\[
r=un,\qquad m=kE.
\]

After legal smooth tensor separation,

\[
\mathcal S(C)=\sum_{Br+m=C}A_X(r)G_{K,Q}(m).
\tag{1.1}
\]

The dyadic variables satisfy

\[
u\asymp X,\quad n\asymp Y,\quad k\asymp K,\quad E\asymp Q,
\]

and

\[
\boxed{KQ/B\asymp XY.}
\tag{1.2}
\]

The elementary divisor bound gives only

\[
\mathcal S(C)\ll XYN^{o(1)}.
\tag{1.3}
\]

This is critical rather than saving. G519 preserves fixed `C`; no target average is introduced.

---

## 2. Exact localization lemma: the `Λ` main term cancels

For `R\ge1`, define the cumulative truncated coefficient

\[
T_R(m):=\sum_{\substack{E\mid m\\E\le R}}
\mu(E)\log\frac mE,
\]

and the complementary tail

\[
\mathcal E_R(m):=\sum_{\substack{E\mid m\\E>R}}
\mu(E)\log\frac mE.
\]

The exact divisor identity

\[
\mu*\log=\Lambda
\]

gives coefficientwise

\[
\boxed{T_R(m)=\Lambda(m)-\mathcal E_R(m).}
\tag{2.1}
\]

Hence for a hard localized shell `U<E\le V`,

\[
\begin{aligned}
\sum_{\substack{E\mid m\\U<E\le V}}
\mu(E)\log\frac mE
&=T_V(m)-T_U(m)\\
&=\boxed{\mathcal E_U(m)-\mathcal E_V(m)}.
\end{aligned}
\tag{2.2}
\]

The two `Λ(m)` terms cancel **identically**.

Therefore

\[
\boxed{
\text{a genuine localized }E\text{-shell has no surviving }\Lambda\text{ main coefficient.}
}
\tag{2.3}
\]

This is not an endpoint artifact. If `w(E)` is a smooth compactly supported dyadic shell, Stieltjes summation writes the shell as an integral of the cumulative `T_y`; the constant `Λ(m)` integrates against the total jump of `w`, which is zero. Thus a smooth shell is again a superposition of the tails `\mathcal E_y` and has no free `Λ` term.

### Size of the completion tail

On `m\asymp KQ` and `R\asymp Q`, complementary divisors have length

\[
\frac mR\asymp K.
\]

So completing the `E`-shell to a full convolution imports a tail on exactly the original complementary `k` scale. It is not a lower-dimensional boundary term and does not come with a power or logarithmic saving merely from support.

This is the principal exact obstruction to a naive Titchmarsh insertion.

---

## 3. Positive lemma: both localized Fourier polynomials have arbitrary-log pointwise decay

Let

\[
\widehat A_B(\alpha)
:=\sum_r A_X(r)e(B r\alpha)
=\sum_{u\asymp X}\mu(u)w_1(u)
\sum_{n\asymp Y}\mu(n)w_2(n)e(Bun\alpha),
\tag{3.1}
\]

and

\[
\widehat G(\alpha)
:=\sum_mG_{K,Q}(m)e(m\alpha)
=\sum_{k\asymp K}(\log k)w_3(k)
\sum_{E\asymp Q}\mu(E)w_4(E)e(kE\alpha).
\tag{3.2}
\]

On the macroscopic H4 states under discussion, `Y,Q=N^{c+o(1)}` for positive cellwise powers where Davenport's classical uniform linear-phase Möbius estimate applies with arbitrary fixed logarithmic strength. Smooth partial summation therefore yields, for every fixed `A>0`,

\[
\boxed{
\|\widehat A_B\|_\infty
\ll_A XY(\log N)^{-A},
}
\tag{3.3}
\]

and

\[
\boxed{
\|\widehat G\|_\infty
\ll_A KQ(\log N)^{-A}.
}
\tag{3.4}
\]

Thus the failure of Route219 is **not** absence of one-dimensional Möbius Fourier pseudorandomness. Both factors separately possess as many fixed logarithms as requested.

---

## 4. Why Davenport + Parseval is still exactly critical

Fourier inversion gives

\[
\mathcal S(C)=\int_0^1
\widehat A_B(\alpha)\widehat G(\alpha)e(-C\alpha)\,d\alpha.
\tag{4.1}
\]

The exact coefficient energies satisfy divisor bounds

\[
\|\widehat A_B\|_2^2
=\sum_r|A_X(r)|^2
\ll XY N^{o(1)},
\tag{4.2}
\]

\[
\|\widehat G\|_2^2
=\sum_m|G_{K,Q}(m)|^2
\ll KQ N^{o(1)}.
\tag{4.3}
\]

Cauchy therefore gives

\[
|\mathcal S(C)|
\ll (XY\cdot KQ)^{1/2}N^{o(1)}.
\]

Using (1.2),

\[
(XY\cdot KQ)^{1/2}
=XY\sqrt B,
\]

and `B=N^{o(1)}` is absorbed into the existing subpower ledger. This reproduces the Route219 critical scale

\[
\boxed{|\mathcal S(C)|\ll XYN^{o(1)}.}
\tag{4.4}
\]

Trying to insert the pointwise Davenport saving on one side is much worse. From `L^1\le L^2`,

\[
|\mathcal S(C)|
\le \|\widehat A_B\|_\infty\|\widehat G\|_1
\ll_A XY(\log N)^{-A}(KQ)^{1/2}N^{o(1)},
\tag{4.5}
\]

which carries an extra factor approximately `\sqrt{XY}` (up to subpower `B`). Reversing the roles gives the same defect.

No arbitrarily large but **fixed** logarithmic power can overcome a fixed positive power such as `Y^{1/2}` on a macroscopic cell.

This proves a reusable architecture statement:

> **G519 Fourier-energy barrier.** Uniform Davenport decay of either localized Möbius polynomial, used only through `L^∞` together with coefficient-blind Parseval/Cauchy on the partner, cannot produce the required whole-family logarithmic deletion. The positive diagonal energy is already at the Route219 critical mass.

This is a barrier for this proof architecture, not an impossibility theorem for a joint signed argument.

---

## 5. Fixed gcd sector shows the same critical identity

The underlying four-variable equation is

\[
BkE+Bu n=C
\]

after the Route219 grouping. On a fixed gcd sector of the original affine parametrization, the two natural family sizes appearing after one Cauchy step have product

\[
\boxed{
\left(\frac{XK}{d}\right)
\left(\frac{Qd}{BX}\right)
=\frac{KQ}{B}=XY.
}
\tag{5.1}
\]

Thus no choice of the gcd splitting parameter `d` changes the critical power scale. This is the same invariant seen in Fourier language in §4.

The checker verifies (5.1) symbolically over exact rational test states.

---

## 6. Why uniform Titchmarsh technology does not attach after localization

The closest audited primary source is Assing–Blomer–Li, *Uniform Titchmarsh divisor problems* (Adv. Math. 393 (2021), 108076), local source SHA-256

`5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`.

Their Theorem `thm-a` proves an arbitrary-log error for

\[
\sum\Lambda(n)\tau(\sigma n+f)
\]

uniformly in the shift, including the dual/reflected case. Their Theorem `PrimeAp` also gives strong prime distribution to moduli slightly beyond the square root, with specific small auxiliary congruence parameters.

The fixed-target geometry is therefore **not** by itself the fatal mismatch.

The mismatch is the actual localized coefficient pair:

- `G_{K,Q}` is not `Λ`; by §2 its `Λ` terms cancel exactly shell-by-shell;
- `A_X` is a localized `μ*μ`, not the divisor function `τ` or one of the fixed character convolutions in the stated ABL Titchmarsh theorem;
- completing either localization creates long signed tails/scale parameters rather than a negligible boundary.

Hence the direct replacement

\[
G_{K,Q}\rightsquigarrow\Lambda
\]

is mathematically illegal for the whole localized Route219 tensor.

---

## 7. Full convolution identities do not repair the interface

Without localization one has

\[
\boxed{\kappa:=\mu*\mu.}
\tag{7.1}
\]

At the level of Dirichlet series,

\[
\sum\frac{\kappa(n)}{n^s}=\zeta(s)^{-2}.
\]

Since `τ=1*1` has Dirichlet series `ζ(s)^2`, the exact coefficient identity is

\[
\boxed{\kappa=\tau*\mu^{*4},}
\tag{7.2}
\]

where `μ^{*4}` means fourfold Dirichlet convolution of `μ` with itself.

The checker verifies (7.2) coefficientwise on a finite range.

Formally inserting (7.2) into an unlocalized reflected `κ`–`Λ` correlation produces a family of the shape

\[
\sum_d\mu^{*4}(d)
\sum_t\tau(t)\Lambda(C-Bdt).
\tag{7.3}
\]

This is not the ABL `thm-a` sum: the prime variable lies in a progression with moving step `Bd`, and the outer `d` is a long signed convolution variable. ABL's stated auxiliary congruence parameters are fixed/small in a different interface; the theorem does not supply an arbitrary signed average over the scaling family in (7.3).

Moreover Route219 needs the original localizations, for which §2 shows that the full `Λ` completion cancels back into same-scale tails.

Thus (7.2) is a useful exact normal form but not a closure theorem.

---

## 8. Circle method / zero-free-region audit

Equation (4.1) is already the exact circle-method representation.

### Major arcs

Zero-free-region/Davenport information is favorable for the Möbius-containing factors, and on sufficiently classical major arcs one can make the corresponding one-dimensional Möbius polynomial arbitrarily logarithmically small.

### Minor arcs

The obstacle is global recombination. A standard minor-arc pointwise bound on one factor combined with Parseval/Large Sieve energy for the other again incurs the critical diagonal described in §4. The available arbitrary-log `L^∞` bounds are far larger than square-root scale on a macroscopic interval, so they do not lower the full `L^2×L^2` pairing by a logarithm.

Consequently an ordinary major/minor split using only separate one-variable exponential-sum information does not close Route219. A successful circle-method proof would need a genuinely **joint** estimate, large-values theorem, bilinear restriction phenomenon, or arithmetic decorrelation exploiting the two signed localized convolution structures simultaneously.

---

## 9. Exact remaining theorem target

G519 sharpens the missing input to the following whole-family statement.

For every exact populated Route219 H4 tensor with fixed adversarial `C`, actual subpower `B,X`, inherited squarefree/coprimality/selectors, and

\[
KQ/B\asymp XY,
\]

prove either

\[
\boxed{
\sum_{Br+m=C}A_X(r)G_{K,Q}(m)
\ll_A XY(\log N)^{-A}
}
\tag{9.1}
\]

for all fixed `A`, or even the weaker

\[
\boxed{
\sum_{Br+m=C}A_X(r)G_{K,Q}(m)
\ll \frac{XY}{\Psi(N)},
\qquad \Psi(N)\to\infty.
}
\tag{9.2}
\]

The theorem must preserve localization and exploit cancellation **jointly**. It cannot simply:

- replace a localized `μ*log` shell by `Λ`;
- spend one Möbius sign via Cauchy and appeal to positive energy;
- average the fixed Goldbach target;
- discard the moving scale/divisor family produced by global convolution identities.

A theorem of shape (9.2) would already be enough to create genuinely new progress beyond the Route208 joint-root frontier.

---

## 10. Claim classification

| Claim | Status |
|---|---|
| Route219 compression (1.1), critical relation `KQ/B=XY` | inherited proved structure |
| hard-shell identity (2.2) and exact cancellation of `Λ` | **proved lemma** |
| smooth shell also cancels the constant `Λ` term | **proved by partial/Stieltjes summation** |
| completion tail is on original `k` scale | **proved scale identity** |
| localized `A_X` has Davenport arbitrary-log Fourier decay | **proved from classical uniform Möbius exponential-sum input** |
| localized `G_{K,Q}` has Davenport arbitrary-log Fourier decay | **proved from same input** |
| separate Davenport bounds + Parseval close the whole family | **NO; exact critical-energy barrier** |
| gcd splitting changes the critical product scale | **NO; refuted by (5.1)** |
| localized `G_{K,Q}` may be replaced by `Λ` with negligible error | **FALSE** |
| ABL uniform dual Titchmarsh accepts the exact localized coefficient pair | **NO** |
| `κ=τ*μ^{*4}` | **proved exact convolution identity** |
| this full identity plus ABL closes Route219 | **NO; moving signed scaling family remains** |
| standard major/minor arcs using separate one-variable bounds close Route219 | **NO** |
| no conceivable future joint theorem can close Route219 | **NOT CLAIMED** |
| Goldbach conjecture | **OPEN** |

---

## 11. Reproducibility and provenance

Project inputs independently read for this child include:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G519.md`;
- `synthesis/PARENT_ROUTE_219_H4_critical_outer_convolution_map.md`, SHA-256 `f640327c683c9b85a89853abf052219502d5428abefae20218cffd189d6eea47`;
- G499/G500 beyond-root structural results;
- G479 bulk complementary-divisor anatomy;
- G214 localized `μ*log` recombination result;
- G51 ABL interface audit;
- Route208/G480 actual H4 subpower ancestry.

Primary source independently inspected:

- Edgar Assing, Valentin Blomer, Junxian Li, *Uniform Titchmarsh divisor problems*, local TeX SHA-256 `5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`. In particular G519 inspected `thm-a`, `PrimeAp`, `thm-dr`, and the stated Type-II interface.

Classical Davenport Möbius Fourier decay was used as an already-audited standard literature input; G519 also located modern local sources explicitly recording that theorem.

`outputs/G519/CHECKER.py` verifies:

- `μ*log=Λ` on finite ranges;
- exact shell cancellation `T_V-T_U=E_U-E_V`;
- `κ=τ*μ^{*4}`;
- the Route219 critical family-count identities.

Checker output:

`OK: G519 exact convolution, shell-cancellation, kappa factorization, and critical-family identities verified`

No Lean/lake command was run. No push was performed. No Goldbach claim is made.
