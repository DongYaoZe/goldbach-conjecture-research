# G967 RESULT — large-residue Pascadi transfer below 1.751

Date: 2026-09-02
Target: one adversarial sufficiently large fixed even integer `N0` throughout.
Verdict: **CURRENT THEOREM NO-GO; CONDITIONAL TRANSFER SHARPLY CLOSED.**
Goldbach status: **OPEN**.

## 1. Executive conclusion

G967 closes the question left by G907 as far as current theorems permit.

The good news is that the theorem-facing **convolution shape is not the obstruction**. Pascadi's primary-source triply-well-factorable convolution proposition already has the exact discrepancy kernel needed by the repaired G851/G856 architecture:

\[
\sum_{q_1,q_2,q_3}\gamma_{q_1}\lambda_{q_2}\nu_{q_3}
\sum_{m,n}\alpha_n\beta_m
\left(
\mathbf 1_{mn\equiv a\pmod{q_1q_2q_3}}
-\frac{\mathbf 1_{(mn,q_1q_2q_3)=1}}{\varphi(q_1q_2q_3)}
\right).
\]

Thus the earlier coarse description "Pascadi is only a single-prime AP theorem" is too pessimistic for this application. The source contains the needed prime-prime/convolution-level interface.

The bad news is sharper. Pascadi's theorem and its proof are for a **fixed residue** `a`; the implied constants depend on `a`. In the proof, replacing fixed `a` by the physical Goldbach residue `a=N0\asymp x` dilates the exceptional-spectrum coefficient index itself. The source puts

\[
n=|a\ell|,\qquad r=s_0s_1s_2,
\]

with `ell=h1*s1-h2*s2`. For fixed `a` it writes

\[
\mathcal N\ll_a HS/S_0,\qquad
\mathcal R\asymp S^2/S_0.
\]

For growing `|a|` the literal scale is instead

\[
\boxed{\mathcal N\asymp |a|HS/S_0},
\qquad
\boxed{\mathcal R\asymp S^2/S_0},
\]

so

\[
\boxed{\frac{\mathcal N}{\mathcal R}\asymp \frac{|a|H}{S}.}
\tag{1.1}
\]

For `a=N0\asymp x`, `H\ge1`, and a 5/8-scale modulus factor `S\le x^{5/8+o(1)}`, (1.1) gives

\[
\boxed{\mathcal N/\mathcal R\ge x^{3/8-o(1)}}.
\tag{1.2}
\]

The exceptional sequence is therefore overlong by a fixed power. This is the actual proof-level large-residue obstruction.

Current 2026 exceptional-spectrum improvements do not repair this regime. Pascadi's current `arXiv:2511.08445v2` composite-level large sieve and Blomer--Pascadi's current `arXiv:2607.24311v1` arbitrary-level improvement gain beyond the Deshouillers--Iwaniec baseline only when the coefficient length is not too large relative to the spectral level. In the overlong regime `N_spec>=q_spec`, their displayed improvement terms are `O(1)` (indeed power-decaying after choosing a term in each minimum), so the admissible spectral tempering is only `X\asymp1`. They do not undo (1.2).

Accordingly, there is no legal current theorem that permits substituting the adversarial growing residue `a=N0` into Pascadi's fixed-residue 5/8 / linear-sieve anatomy.

However, if one assumes exactly the growing-residue successor theorem formulated in Section 6 below, the G851/G856 physical architecture transfers without changing one-count or signs, the favorable corridor becomes

\[
\boxed{s<1/5},
\]

and the G907 finite coefficient diagnostic is reproduced:

\[
\boxed{K_P(1.751)=1.9724400551\ldots<1.9728},
\]

with conditional crossing

\[
\boxed{1.75096<a_P<1.75097}.
\]

Thus the large-residue Pascadi successor is genuinely strong enough to beat `1.751`; it is simply not presently proved.

Goldbach remains **OPEN**.

---

## 2. Exact physical interface inherited from G851/G856

Work in one fixed local prime-pair product scale `x=N0^{1+o(1)}`. A once-counted bad semiprime complement is oriented as

\[
N_0-p=rq,\qquad r\le q,
\]

with

\[
r\asymp x^\rho,\qquad q\asymp x^{1-\rho},\qquad L:=1-\rho.
\]

The badness condition for Proposition `(1+a0)` is

\[
r>q^{a_0-1},
\]

hence

\[
\rho>\tau(a_0):=\frac{a_0-1}{a_0},
\qquad
L<\frac1{a_0}.
\tag{2.1}
\]

The repaired G851 correction exposes one Buchstab prime

\[
\ell\asymp x^s
\]

and a modified **lower** linear-sieve coefficient `\widetilde\lambda_d^-`, supported physically on primes below the frozen cutoff and coprime to `N0`. The total arithmetic-progression modulus is

\[
k=\ell d,
\qquad
(k,N_0)=1.
\tag{2.2}
\]

The exact theorem-facing discrepancy cell is therefore of the form

\[
\sum_{\ell}\sum_d
c_\ell\,\widetilde\lambda_d^-
\sum_{m\sim M}\sum_{n\sim N}
\alpha_m\beta_n
\left(
\mathbf 1_{mn\equiv N_0\pmod{\ell d}}
-
\frac{\mathbf 1_{(mn,\ell d)=1}}{\varphi(\ell d)}
\right),
\tag{2.3}
\]

where `MN\asymp x`, the coefficients are the repaired divisor-bounded/rough/Siegel--Walfisz boxes supplied by G851 after its legal truncation/separation steps, and all exact Heath--Brown/Mobius/lower-sieve signs are kept until a theorem's absolute discrepancy norm erases them.

Two one-count facts are unchanged from G851:

1. the physical semiprime is oriented once by `r<=q`;
2. because all prime factors of `d` are below the frozen Buchstab cutoff and `ell` is the exposed prime above that support, the map `(ell,d) -> ell*d` is injective in the correction cells.

No target averaging is used or allowed.

---

## 3. Pascadi's source-level kernel actually matches (2.3)

Primary source: Alexandru Pascadi, *On the exponents of distribution of primes and smooth numbers*, `arXiv:2505.00653v2` (current arXiv version; last revised 29 Jun 2025).

The source proposition labelled `prop:well-fact-convolution` assumes `MN\asymp x`, three modulus factors `Q1,Q2,Q3`, a rough Siegel--Walfisz short coefficient, a bounded companion coefficient, and bounded modulus arrays supported on `(q_i,a)=1`. Its conclusion is an arbitrary-logarithmic-saving bound for exactly

\[
\sum_{q_1\sim Q_1}\sum_{q_2\sim Q_2}\sum_{q_3\sim Q_3}
\gamma_{q_1}\lambda_{q_2}\nu_{q_3}
\sum_{n\sim N}\alpha_n\sum_{m\sim M}\beta_m
\left(
\mathbf 1_{mn\equiv a\pmod q}
-\frac{\mathbf 1_{(mn,q)=1}}{\varphi(q)}
\right),
\]

with `q=q1*q2*q3`.

Therefore, after the same coefficient-tail truncation, range separation, and well-factorable splitting already used legally in G851, the **algebraic/convolution interface is suitable** for (2.3). The missing hypothesis is uniformity when the residue itself grows like `N0\asymp x`.

Pascadi's current theorem statement has error constant

\[
\ll_{\epsilon,A,a}x(\log x)^{-A},
\]

so direct substitution `a=N0` is not licensed. His introduction explicitly says the paper focuses on fixed/small residues, explains that large `a\ll x^{1+\epsilon}` introduces non-Archimedean Ramanujan--Petersson issues at primes dividing `a`, and says appropriate non-Archimedean analogues *should* allow stronger ranges. That paragraph is prospective, not a theorem.

For an arbitrary adversarial Goldbach target one also cannot use the remark that the full range should be accessible when `a` is well-factorable: a fixed even target may be `2` times a large prime, so no favorable factorization of `N0` may be assumed.

---

## 4. Sharp proof-level obstruction: residue dilation of the spectral index

The relevant proof step is Pascadi's Kloosterman consequence in the primes section. After extracting

\[
s_0=(s_1,s_2),
\]

the source sets

\[
n=|a\ell|,
\qquad
r=s_0s_1s_2,
\qquad
\ell=h_1s_1-h_2s_2.
\]

It then places these variables into dyadic ranges

\[
n\sim\mathcal N,
\qquad
r\sim\mathcal R,
\]

and, because `a` is fixed, writes

\[
\mathcal N\ll_a HS/S_0,
\qquad
\mathcal R\asymp S^2/S_0.
\tag{4.1}
\]

The dependence hidden by `\ll_a` is not cosmetic. Literally,

\[
\mathcal N\ll |a|HS/S_0.
\tag{4.2}
\]

At the maximal supported dyadic length this gives

\[
\mathcal N\asymp |a|HS/S_0,
\qquad
\frac{\mathcal N}{\mathcal R}\asymp\frac{|a|H}{S}.
\tag{4.3}
\]

The exceptional large-sieve framework in the same source permits spectral parameter

\[
X\ll \max(1,q/\mathcal N)\,Y/(1+|\xi|^2).
\tag{4.4}
\]

The additive structured sequence has

\[
Y=\max\left(
1,
\frac{\mathcal N H}{|a|(H+L)L\min T_H}
\right).
\tag{4.5}
\]

A potentially misleading intermediate thought is that (4.5) itself loses a factor `|a|`. That is **not the correct final obstruction**: once the true growing-residue length (4.2) is inserted, the displayed `|a|` can cancel inside `Y`. The decisive damage is that the sequence length `\mathcal N` itself has grown by `|a|`, so the baseline factor `q/\mathcal N` in (4.4), and the length geometry of the downstream Kloosterman estimate, are destroyed.

For the physical Goldbach substitution `a=N0\asymp x`, a 5/8-scale factor has

\[
S\le x^{5/8+o(1)},
\qquad H\ge1.
\]

Hence (4.3) yields the unconditional exponent calculation

\[
\frac{\mathcal N}{\mathcal R}
\gg x^{1-5/8-o(1)}
=
\boxed{x^{3/8-o(1)}}.
\tag{4.6}
\]

So this proof enters the strongly overlong regime `\mathcal N\gg\mathcal R` by a power of `x`.

This is the sharp obstruction G967 records.

---

## 5. Why the newest 2026 large sieves do not repair (4.6)

### 5.1 Pascadi 2511.08445v2

Current primary status checked 2026-09-02: `arXiv:2511.08445v2`, revised 21 Jun 2026 after referee comments.

Its composite-level exceptional large sieve permits, schematically,

\[
X\ll 1+q/N
+\min\left(
\frac{q^2}{d^{1/3}N^{7/3}},\ldots
\right)
+\min\left(
\frac{q^{7/4}}{d^{1/4}N^2},\ldots
\right).
\tag{5.1}
\]

If `N>=q`, choosing the first entry in each minimum gives

\[
\frac{q^2}{d^{1/3}N^{7/3}}
\le q^{-1/3},
\qquad
\frac{q^{7/4}}{d^{1/4}N^2}
\le q^{-1/4},
\tag{5.2}
\]

because `d>=1`. Thus (5.1) gives only

\[
X=O(1)
\]

in the overlong regime relevant to (4.6). This is not the missing common-multiplier removal.

### 5.2 Blomer--Pascadi 2607.24311v1

Current primary status checked 2026-09-02: Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, `arXiv:2607.24311v1`, submitted 27 Jul 2026; no later arXiv version displayed.

Its arbitrary-level exceptional-spectrum theorem likewise has an admissible `X` built from `1+q/N` plus terms that decay when `N>=q` (for example the first displayed term in one minimum is `q^(18/11)/N^(23/11)<=q^(-5/11)`, and `q^2/N^3<=q^(-1)`). The paper itself notes that the constant `1` dominates in the overlong range.

Therefore the new 2026 arbitrary-modulus bilinear technology still does not provide an `X` that behaves as though the effective coefficient length were the undilated `HS/S0` rather than `|a|HS/S0`.

Its uniform Kloosterman multiplier `a mod c` should not be confused with the issue here: the missing theorem must control the common **integer Fourier-index dilation** `rho_f(a n)` / `n=|a|ell`, not merely allow an invertible multiplier inside a complete Kloosterman sum.

### 5.3 Consequence

Neither 2511.08445v2 nor 2607.24311v1 supplies a legal proof of a growing-residue version of Pascadi's convolution proposition with the fixed-residue 5/8 anatomy.

The current-theorem verdict is therefore **NO-GO**.

---

## 6. Minimal successor theorem

Three equivalent levels are useful. Level B is the cleanest theorem for a future child to target; Level C identifies the atomic analytic novelty.

### A. Physical G851-facing successor

For every fixed adversarial `N0\asymp x`, prove uniformly over the repaired correction cells that

\[
\sum_{\ell,d}
 c_\ell\widetilde\lambda_d^-
\sum_{m,n}\alpha_m\beta_n
\left(
\mathbf 1_{mn\equiv N_0\pmod{\ell d}}
-
\frac{\mathbf 1_{(mn,\ell d)=1}}{\varphi(\ell d)}
\right)
\ll_A x(\log x)^{-A},
\tag{6.1}
\]

with `(ell*d,N0)=1`, the exact G851/G856 coefficient class and sign chronology, and the factor ranges corresponding to Pascadi's anatomy

\[
\vartheta_P(s)
=
\min\left\{\frac{1+s}{2},\frac{2-3s}{2}\right\}.
\tag{6.2}
\]

No average over `N0` may replace (6.1).

### B. Clean source-level successor

Prove a growing-residue-uniform version of Pascadi's `prop:well-fact-convolution` with the **same** `Q1,Q2,Q3` range conditions and `alpha,beta` hypotheses, but with

\[
0<|a|\le x^{1+\epsilon}
\]

and an error

\[
\ll_{A,\epsilon}x(\log x)^{-A}
\tag{6.3}
\]

whose implied constant is uniform in `a` (up to `x^{o(1)}` losses already absorbed in the theorem), rather than `\ll_{A,\epsilon,a}`.

Together with the already-frozen G851 coefficient reductions and factorization, (6.3) directly yields (6.1).

### C. Atomic spectral successor

The proof bottleneck can be stated as a non-Archimedean structured exceptional large sieve for a common multiplier. One sufficient schematic form is a bound for

\[
\sum_{\lambda_f<1/4}X^{\theta_f}
\left|
\sum_{m\sim M}b_m\rho_{f\mathfrak a}(a m)
\right|^2
\]

uniformly in `(a,q)=1`, `|a|\le x^{1+\epsilon}`, with regular-spectrum-sized right side and with admissible exceptional tempering depending on the **undilated structured length `M`**, not on `|a|M`:

\[
X\gtrsim \max(1,q/M)\times(\text{the same structured gain used by Pascadi}).
\tag{6.4}
\]

An equivalent additive-convolution version that directly treats

\[
a(h_1\ell_1-h_2\ell_2)
\]

without converting its effective spectral length to `|a|HL` would also suffice.

This is precisely the sort of non-Archimedean analogue Pascadi's introduction identifies prospectively. No current theorem located in the audit states (6.4) for arbitrary `a\ll x^{1+\epsilon}`.

---

## 7. Conditional transfer geometry if Section 6 is granted

Assume the successor theorem in Section 6 with arbitrary logarithmic saving and fixed endpoint margins.

The G851 lower-sieve geometry is

\[
s>\sigma(L):=\max\left\{\frac19,2L-1\right\}.
\tag{7.1}
\]

On the candidate extension range `s<1/5`, Pascadi's anatomy (6.2) is on its first branch:

\[
\vartheta_P(s)=\frac{1+s}{2}.
\tag{7.2}
\]

Then

\[
\vartheta_P(s)>3s
\iff
\frac{1+s}{2}>3s
\iff
s<\frac15.
\tag{7.3}
\]

Moreover, from `s>2L-1`,

\[
\vartheta_P(s)=\frac{1+s}{2}>L.
\tag{7.4}
\]

Thus every compact cell

\[
\boxed{
\sigma(L)+\eta<s<\frac15-\eta
}
\tag{7.5}
\]

is legally favorable under the successor theorem. Equality endpoints are not promoted.

For `a0=1.751`, (2.1) has

\[
L\le1/1.751<3/5,
\]

so `sigma(L)<1/5`; the corridor is nonempty throughout the required correction range.

### Buchstab h-domain audit

The correction uses

\[
h(u)=\frac{\log(u-1)}u
\quad(2<u\le4),
\]

with zero below `u=2`.

On (7.5),

\[
\frac{\vartheta_P(s)}s-1
=
\frac{1-s}{2s}
\le4
\]

because `s>=1/9`, with equality at `s=1/9`.

Also

\[
\frac Ls-1\le4.
\]

If `L<=5/9`, use `s>=1/9`; if `L>=5/9`, use `s>=2L-1`, for which `(1-L)/(2L-1)` decreases from `4`. Hence no part of the conditional integral evaluates `h` outside its audited domain.

---

## 8. Conditional coefficient consequence

Under the successor theorem, replace the repaired current correction cutoff `19/96` by `1/5` and the repaired anatomy by `vartheta_P`.

Define

\[
\Delta_P(L)
=
4\int_{\sigma(L)}^{1/5}
\frac{
 h(\vartheta_P(s)/s-1)
 -h(L/s-1)
}{s^2}\,ds,
\tag{8.1}
\]

and

\[
E_P(a_0)
=
\int_{1/2}^{1/a_0}
\frac{\Delta_P(L)}{L(1-L)}\,dL.
\tag{8.2}
\]

Then the once-counted bad-semiprime coefficient is conditionally

\[
K_P(a_0)
=
4\bigl(2-a_0-\log(a_0-1)\bigr)
-E_P(a_0).
\tag{8.3}
\]

`conditional_transfer_check.py` independently reproduces the G907 diagnostic using deterministic composite Simpson quadrature:

- `K_P(1.75096)-1.9728 = +0.000005105562...`;
- `K_P(1.75097)-1.9728 = -0.000086158957...`;
- `K_P(1.75100) = 1.972440055135...`;
- hence `K_P(1.751)-1.9728 = -0.000359944865...`.

Therefore, **conditional on Section 6**, the coefficient crossing lies in

\[
\boxed{1.75096<a_P<1.75097},
\tag{8.4}
\]

and `1.751` has a visible positive margin against Li's `1.9728` lower coefficient.

This finite computation proves only the explicit integral comparison. It does not prove the missing analytic successor theorem and does not prove Goldbach.

---

## 9. Sign, residue, and one-count firewall

G967 introduces no new physical decomposition.

- `N0` is one fixed adversarial target; there is no target average.
- The semiprime complement remains oriented once by `r<=q`.
- The exposed Buchstab layer is still globally subtracted.
- `\widetilde\lambda_d^-` remains a signed lower-sieve coefficient until the distribution theorem takes an absolute discrepancy norm.
- No Mobius/Heath--Brown sign erased by that norm is later reused as a positive main-term saving.
- `(ell*d,N0)=1` comes from physical support, not from deleting non-coprime discrepancy moduli after the fact.
- The map `(ell,d)->ell*d` remains the same one-count map certified in G851.
- Replacing the theorem technology conditionally changes only the distribution range; it does not alter the physical count.

---

## 10. Claim-status ledger

- **project input / frozen:** G851 repaired physical prime-prime/lower-sieve transfer architecture and sign/one-count interface.
- **project input / frozen:** G856 full-support coefficient architecture and current threshold `1.7510558011<a_*<1.7510558012`.
- **project input / frozen:** G907 current-literature raid and conditional Pascadi numerical diagnostic.
- **literature / primary:** Pascadi `arXiv:2505.00653v2` fixed-residue triply-well-factorable convolution theorem and linear-sieve anatomy.
- **proved_lemma (G967):** the Pascadi convolution discrepancy kernel matches the repaired G851 theorem-facing kernel; the obstacle is not prime-prime shape mismatch.
- **proved_lemma (G967):** growing residue causes `N_spec/R_spec \asymp |a|H/S`; for `a\asymp x` and `S<=x^(5/8+o(1))`, this is at least `x^(3/8-o(1))`.
- **literature/current-source audit:** Pascadi `2511.08445v2` and Blomer--Pascadi `2607.24311v1` do not restore nontrivial exceptional tempering in that overlong regime.
- **open:** the growing-residue-uniform convolution theorem of Section 6.
- **conditional:** if Section 6 is proved, the favorable corridor extends to `s<1/5` and the G907 conditional coefficient crosses below `1.751` as in (8.4).
- **not a proof:** the finite Simpson diagnostic.
- **open:** binary Goldbach.

---

## Parent-facing conclusion

G967 sharpens G907 in two directions.

First, it removes a false negative: Pascadi's source-level **convolution theorem is structurally compatible** with the repaired Goldbach correction. We do not need a new theorem merely to change a single-prime AP statement into a prime-prime discrepancy kernel.

Second, it identifies the real missing analytic novelty. The growing residue `N0\asymp x` multiplies the exceptional Fourier-index length by `N0`; in the source Kloosterman step this forces

\[
\mathcal N/\mathcal R\ge x^{3/8-o(1)}.
\]

The strongest relevant 2026 general/composite-level exceptional large sieves do not give useful `X>1` in that overlong regime. The required successor is therefore a genuinely **non-Archimedean common-multiplier structured large sieve**, or equivalently a growing-residue-uniform version of Pascadi's convolution proposition.

If that one theorem is supplied, the rest of the physical transfer is already in place and the correction legally reaches `s<1/5`, yielding the conditional numerical crossing

\[
1.75096<a_P<1.75097
\]

and

\[
K_P(1.751)=1.9724400551\ldots<1.9728.
\]

At present the theorem is missing.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
