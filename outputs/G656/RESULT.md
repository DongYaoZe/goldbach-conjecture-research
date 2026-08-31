# G656 RESULT — an exact zero-cost indefinite proportional dispersion exists, but it cannot replace positive Cauchy; regularized-positive cost restores the J=8 threshold

Date: 2026-08-31

Durable child: `goldbach-g656-260831`

Logical session: `s_dd66ebbbd361deed00b4d890`

## Verdict

**PARTIAL POSITIVE + ARCHITECTURE NO-GO.**

G656 constructs and estimates the exact indefinite proportional-dispersion form requested by the task. On a prescribed-`J` residual-window U1 equality component, the signed quadratic form

\[
\boxed{
\mathfrak D_n
:=
\mathfrak E_n^\circ-
\left(1-\frac1{n-1}\right)\mathfrak G_n
}
\]

has **zero additional energy-level fixed-log cost**:

\[
\boxed{
|\mathfrak D_n|
\ll
P(\log N)^{-2J-2+o(1)}.
}
\tag{656.1}
\]

This is a genuine signed dispersion theorem at the quadratic level. It exactly removes the whole proportional zero-shift Gram while retaining the nonzero-shift covariance and subtracting only the uniform principal-character background.

However, (656.1) does **not** make the Route301 conditional `J=4` threshold actionable. The reason is exact and algebraic: the physical hard-prime reconstruction contains a slope-dependent Gauss/root-number linear functional which is nonzero on a packet supported on a single exact slope, whereas `\mathfrak D_n=0` on every one-slope packet. Thus no inequality of the form

\[
|\mathcal L_{\rm root}(A)|^2
\le
(\log N)^C |\mathfrak D_n(A)|
\]

can hold with any finite `C`, uniformly on coefficient packets. The principal term changes only a uniform rank-one component and cannot compensate the slope-dependent additive phase.

If one repairs the indefiniteness by adding back a positive multiple of the proportional Gram and then uses Cauchy/dual norm, the minimum coefficient-uniform energy cost is at least

\[
\boxed{E_{\rm prop}\ge J+1}
\tag{656.2}
\]

at the prescribed-`J` logarithmic scale. Combining this with hostile-certified `B_{eq}=6` gives

\[
J>3+\frac{J+1}{2},
\]
so the first strict threshold is again

\[
\boxed{J_{\min}=8.}
\tag{656.3}
\]

Therefore G656 proves a real zero-cost indefinite cancellation theorem, but also proves that the route

\[
\text{indefinite subtraction}\to\text{positive regularization}\to\text{Cauchy}
\]

cannot realize `J=4`. A genuinely new **signed linear dispersion theorem** or a pre-existing exact physical compensation identity would still be needed.

Whole U1 equality remains **OPEN**. Goldbach remains **OPEN**.

---

## 1. Fixed-N equality packet and hostile-certified inputs

Fix one adversarial even target `N`; no target averaging is used. On the hostile-certified U1 equality geometry,

\[
R=H^2,
\qquad RG=Q_0,
\qquad HRG=P,
\]

with hard prime modulus `n\asymp P`.

Route291 supplies the prescribed-window density transfer: if the residual family consists of exactly `J` primes in deterministic fixed-positive-power windows, then its one-count mass is

\[
W_{\mathcal R_J}
\ll R L^{-J+o(1)},
\qquad L=\log N,
\]

and every fixed nonzero bounded equality shift has support

\[
\mathcal I_{n,k}^{J,\ne0}
\ll P L^{-2J-2+o(1)}.
\tag{656.4}
\]

Route301 hostile-certifies the conservative full equality energy restoration budget

\[
\boxed{B_{eq}=6}
\tag{656.5}
\]

and the ledger rule that a full proportional operation costing `L^{E_prop}` at energy level would require

\[
\boxed{J>3+E_{prop}/2.}
\tag{656.6}
\]

The existence and cost of that operation are exactly the issue attacked here.

---

## 2. Exact proportional Gram, independently verified

For fixed prime `n`, let `x=(h,r,p)` and retain the complete normalized physical coefficient

\[
\alpha_n(x),
\]

including the material coefficient, physical Möbius/kappa sign, one-count selector, smooth/gcd localizers and any normalized physical phase already present at this stage. Do **not** factor this coefficient artificially.

Define the exact rational slope

\[
\rho(x)=\frac{h}{rp}\in\mathbb Q^\times
\]

and aggregate

\[
A_n(\rho)
=
\sum_{x:\rho(x)=\rho}\alpha_n(x).
\tag{656.7}
\]

Then

\[
T_n(\chi)=\sum_\rho A_n(\rho)\chi(\rho).
\]

Character orthogonality modulo the prime `n` gives

\[
\frac1{n-1}
\sum_{\chi\bmod n}|T_n(\chi)|^2
=
\sum_{\rho,\sigma}
A_n(\rho)\overline{A_n(\sigma)}
\mathbf 1_{\rho\equiv\sigma\ (n)}.
\tag{656.8}
\]

The exact equality shift `k=0` is exactly `\rho=\sigma` in `\mathbb Q`. Therefore the entire proportional zero-shift Gram is

\[
\boxed{
\mathfrak G_n
=
\sum_\rho |A_n(\rho)|^2.
}
\tag{656.9}
\]

This independently reproduces the central Route306/G645 identity. It includes every literal diagonal and every nonliteral Route253 ratio/swap face exactly once. The extraction itself has no logarithmic triangle loss.

**Classification:** `proved_lemma`.

---

## 3. Exact principal-centered indefinite dispersion identity

Let `M=n-1` and remove the principal character:

\[
\mathfrak E_n^\circ
=
\frac1M
\sum_{\chi\ne\chi_0}|T_n(\chi)|^2.
\]

Since

\[
\frac1M\sum_{\chi\ne\chi_0}
\chi(u)\overline{\chi(v)}
=
\mathbf 1_{u\equiv v\ (n)}-\frac1M,
\]

we obtain the exact identity

\[
\boxed{
\mathfrak E_n^\circ
=
\left(1-\frac1M\right)\mathfrak G_n
+
\mathfrak D_n,
}
\tag{656.10}
\]

where

\[
\boxed{
\mathfrak D_n
=
\sum_{\rho\ne\sigma}
A_n(\rho)\overline{A_n(\sigma)}
\left(
\mathbf 1_{\rho\equiv\sigma\ (n)}-\frac1M
\right).
}
\tag{656.11}
\]

Equivalently, define

\[
C_n^{\ne0}
=
\sum_{\substack{\rho\ne\sigma\\\rho\equiv\sigma\ (n)}}
A_n(\rho)\overline{A_n(\sigma)},
\qquad
C_{\rm all}
=
\sum_{\rho\ne\sigma}A_n(\rho)\overline{A_n(\sigma)}.
\]

Then

\[
\boxed{
\mathfrak D_n=C_n^{\ne0}-\frac{C_{\rm all}}{n-1}.
}
\tag{656.12}
\]

Thus the subtraction removes the entire rational-slope diagonal and preserves precisely the nonzero-shift covariance, with only the uniform principal background subtracted.

**Classification:** exact `proved_lemma`.

---

## 4. Zero-extra-log bound for the signed form

For prescribed `J` windows, the absolute physical triple mass at fixed `n` is

\[
H\cdot (R L^{-J+o(1)})\cdot(G/L)
=
P L^{-J-1+o(1)}
\tag{656.13}
\]

because `HRG=P` and the giant prime contributes its one density logarithm. Therefore, with

\[
S_n=\sum_\rho A_n(\rho),
\]

we have

\[
|S_n|
\ll P L^{-J-1+o(1)}.
\]

Since

\[
C_{\rm all}=|S_n|^2-\mathfrak G_n,
\]

division by `n-1\asymp P` yields

\[
\frac{|C_{\rm all}|}{n-1}
\ll
P L^{-2J-2+o(1)}.
\tag{656.14}
\]

The diagonal correction divided by `n` is smaller at fixed power scale.

On the other hand, Route291 gives (656.4), and there are only boundedly many actual equality shifts on the compact packet. Therefore

\[
|C_n^{\ne0}|
\ll
P L^{-2J-2+o(1)}.
\tag{656.15}
\]

Combining (656.12)--(656.15) proves the promised theorem

\[
\boxed{
|\mathfrak D_n|
\ll
P L^{-2J-2+o(1)}.
}
\tag{656.16}
\]

No new sign is reused after a positive estimate: the Route291 nonzero-shift input is already coefficient-blind after absolute one-count mass, while the principal-background term is bounded directly by total absolute mass.

Hence the algebraic/signed-dispersion cost is

\[
\boxed{E_{ind}=0.}
\tag{656.17}
\]

**Classification:** `proved_lemma` from hostile-certified Route291 plus exact orthogonality.

---

## 5. Why the zero-cost theorem cannot replace Cauchy

The hard-prime reconstruction carries the Gauss/root-number weight. For prime `n`, unit `z`, and `M=n-1`, expand the Gauss sum and use character orthogonality:

\[
\boxed{
\frac1M
\sum_{\chi\ne\chi_0}
\tau(\overline\chi)\chi(z)
=
e_n(z)+\frac1M.
}
\tag{656.18}
\]

Indeed the all-character sum equals `M e_n(z)` and the principal Gauss sum is `-1`.

Thus the principal-free root-number linear coefficient attached to a slope is

\[
b_n(\rho)=e_n(z(\rho))+\frac1M,
\]

so

\[
|b_n(\rho)|\ge1-\frac1M.
\tag{656.19}
\]

Now take a coefficient packet supported on one exact slope `\rho_0`. There are no off-diagonal slope pairs, hence

\[
\mathfrak D_n=0,
\]

but its principal-free root-number linear packet has size at least

\[
\left(1-\frac1M\right)|A_n(\rho_0)|.
\]

Therefore for **every finite fixed `C`**,

\[
|\mathcal L_{\rm root}(A)|^2
\ll L^C |\mathfrak D_n(A)|
\]

is false as a coefficient-uniform inequality.

The principal character cannot repair this: it changes only the uniform rank-one coefficient, whereas `e_n(z(\rho))` varies with the slope. Equation (656.18) is already the exact principal/root-number decomposition; it contains no hidden compensating `-\mathfrak G_n` term.

This is the first exact obstruction to making the zero-cost signed quadratic theorem directly actionable.

**Classification:** `proved no-go` for domination by the indefinite form alone.

---

## 6. Positive regularization lower bound

Suppose one tries to return to a Cauchy-compatible positive form by adding a multiple of the proportional Gram:

\[
K_\lambda=\mathfrak D+\lambda\mathfrak G.
\]

On `m` exact slopes that are pairwise incongruent modulo `n`, the kernel of `\mathfrak D` has diagonal `0` and off-diagonal entries `-1/M`. Testing the all-ones vector gives

\[
\langle K_\lambda\mathbf1,\mathbf1\rangle
=m\lambda-\frac{m(m-1)}M.
\]

Hence positive semidefiniteness requires

\[
\boxed{
\lambda\ge\frac{m-1}{M}.
}
\tag{656.20}
\]

More importantly, on the physical prescribed-`J` logarithmic scale,

\[
\mathfrak G_n
\ll P L^{-J-1+o(1)},
\tag{656.21}
\]

whereas the desired signed scale is `P L^{-2J-2+o(1)}`. If the positive regularizer is not to swamp (656.16), one must have

\[
\lambda\ll L^{-J-1+o(1)}.
\tag{656.22}
\]

But a one-slope vector has positive quadratic mass exactly `\lambda|A|^2`, while its root-number linear coefficient is unit size by (656.19). The dual/Cauchy constant is therefore at least

\[
\lambda^{-1}
\gg L^{J+1-o(1)}.
\]

Thus the architecture

\[
\mathfrak D
\to
\mathfrak D+\lambda\mathfrak G\succeq0
\to
\text{Cauchy}
\]

has the rigorous energy-level lower bound

\[
\boxed{E_{prop}\ge J+1.}
\tag{656.23}
\]

This is an architecture-specific no-go. It does **not** rule out a genuinely different signed linear theorem which estimates the original root-number packet without positive regularization.

---

## 7. Threshold ledger: why J=4 is still not actionable

Insert (656.23) into the hostile-certified Route301 ledger (656.6):

\[
J>3+\frac{J+1}{2}
\iff
J>7.
\]

Therefore the first strict prescribed-window threshold in this regularized-positive architecture is

\[
\boxed{J_{\min}=8.}
\]

The `J=4` failure is quantitative. Its zero-cost indefinite form has energy scale

\[
P L^{-10+o(1)}.
\]

The minimum Cauchy-compatible dual loss is `L^5`, leaving effective energy exponent `-5`. Restoring `B_{eq}=6` and taking the square root gives logarithmic exponent

\[
\frac{6-5}{2}=\frac12,
\]

far above the required exponent `<-1`.

Thus `J=4` remains only a **formal conditional ledger** for a future genuinely signed linear cancellation theorem. G656 does not close it.

---

## 8. Reusable theorem / no-go statement

### Lemma G656.A — zero-cost indefinite proportional dispersion

On a hostile-certified U1 equality cell with prescribed `J` macroscopic residual prime windows, the exact principal-centered proportional subtraction satisfies

\[
\mathfrak D_n
=
\mathfrak E_n^\circ-
\left(1-\frac1{n-1}\right)\mathfrak G_n
\]

and uniformly

\[
|\mathfrak D_n|
\ll P L^{-2J-2+o(1)}.
\]

No additional fixed logarithmic cost is incurred.

### Lemma G656.B — root-number/Cauchy incompatibility

No finite-log coefficient-uniform inequality can dominate the principal-free root-number linear packet by `|\mathfrak D_n|`, because a one-slope packet has `\mathfrak D_n=0` but a root-number coefficient of modulus at least `1-1/(n-1)`.

If one restores positivity by `\mathfrak D_n+\lambda\mathfrak G_n` without allowing the Gram regularizer to exceed the signed target scale, the associated Cauchy/dual-norm cost is at least `L^{J+1-o(1)}` at energy level. Under `B_eq=6`, this forces `J\ge8` for a strict `o(N/L)` prescribed-window component bound.

---

## 9. Finite diagnostic

`outputs/G656/checker.py` verifies on finite prime-modulus packets:

- the exact identity (656.10)--(656.12);
- the exact nonprincipal Gauss/root-number formula (656.18);
- the one-slope no-go;
- the PSD regularizer lower bound;
- the `B_eq=6` threshold arithmetic, including `J=8` as the first strict integer.

The checker passes. These computations are diagnostic only; the statements above have exact algebraic proofs.

---

## 10. Provenance and claim status

Project inputs read directly:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G656.md` — `932a8bbe7a199a2ef7190cb3a6b5f836fb791537afb625a6b12c2aac1b885f3e`;
- Route291 — `d6eba859159655b9aef5df38c9c175a18a751f3367aa1fc9422dc906f17a18e2`;
- Route301 — `a4ab7bbfc7d9932fccb6975177ac4d176247ec023b1a7c6227792cc0123ebf38`;
- Route253 — `43e2a30fb44228aff8979aff6e4cc87e8f4a06928d5aa394546b524bb478c089`;
- G617 RESULT — `a061116e23e39b0c2f503a5c8eac560945c699330886778cfb87ba484731d2d8`;
- G645 RESULT — `4801a3a8012214ab959b5f4b016ceaac49e4a4db9dd71fe2dd814e4017047395`;
- candidate Route306 — `97905144b02f2aaa42454b9abd92c74e5adcd4a49bb4473eab9d4d80c323b9c7`.

Route306 was used only after independently rederiving its core proportional-Gram identity.

No new external theorem is used positively in G656, so no new primary-source theorem import is required. The only imported analytic bounds are already hostile-certified project inputs. New steps are elementary finite character orthogonality, exact Gauss-sum expansion, and Hermitian/PSD linear algebra.

No target averaging. No Lean/lake. No push.

## Goldbach

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
