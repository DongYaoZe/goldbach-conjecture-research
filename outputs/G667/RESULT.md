# G667 RESULT — strict-blind hostile duplicate confirms zero-cost indefinite proportional dispersion and the J=8 regularization no-go

Date: 2026-08-31  
Durable child: `goldbach-g667-260831`  
Logical session: `s_b18d9c3d1b46707a4a37d82d`

## Verdict

**BLIND HOSTILE DUPLICATE: PASS after one normalization correction to the frozen provisional.**

Starting only from hostile-certified Routes291, 301 and 314 (plus older normalization/background routes), G667 independently reconstructs the exact principal-centered proportional dispersion at fixed adversarial even `N` and U1 equality. Before the blind provisional was frozen, `outputs/G656`, Route320, Route328 and syntheses derived from them were not read.

After freeze, comparison with G656/Route320 revealed one exact normalization correction: the canonical signed form is not `E_n^circ-G_n`, but

\[
\boxed{
\mathfrak D_n
=
\mathfrak E_n^\circ-
\left(1-\frac1{n-1}\right)\mathfrak G_n.
}
\tag{667.1}
\]

Equivalently, `D_n` is exactly the **off-diagonal** principal-centered covariance. With this correction, G667 independently confirms the substantive G656/Route320 conclusions:

1. the whole rational-slope proportional Gram can be separated from the centered character energy with **zero additional fixed-log cost**;
2. on prescribed `J` residual windows,
   \[
   \boxed{|\mathfrak D_n|\ll P(\log N)^{-2J-2+o(1)}};
   \tag{667.2}
   \]
3. `D_n` cannot dominate the actual principal-free hard-prime Gauss/root-number linear functional: on a one-slope packet `D_n=0` while the physical linear coefficient is unit size;
4. any return to a positive Cauchy/dual-norm architecture loses at least
   \[
   \boxed{E_{\rm prop}\ge J+1}
   \tag{667.3}
   \]
   at energy level;
5. with hostile-certified `B_eq=6`, the first strict prescribed-window threshold is again
   \[
   \boxed{J_{\min}=8,}
   \tag{667.4}
   \]
   with `J=7` exactly on the `N/L` boundary.

Thus the path

\[
\text{indefinite full-proportional subtraction}
\to
\text{positive regularization}
\to
\text{Cauchy}
\]

cannot make the formal Route301 `J=4` ledger actionable. Lower than `J=8` requires a genuinely **signed linear** theorem for the original hard-prime/root-number packet, or an exact opposite physical compensation identity already present before positivity.

No whole U1 equality closure is obtained. Goldbach remains **OPEN**.

---

## 1. Fixed-N setup and exact proportional Gram

Fix the adversarial even target `N`; no target averaging is used. At U1 equality,

\[
R=H^2,\qquad RG=Q_0,\qquad HRG=P,
\]

and the hard prime modulus satisfies `n~P`.

Keep every physical one-count selector, Möbius/kappa sign, prescribed-window weight, smooth/gcd localizer, target dependence and root-number phase inside the joint coefficient

\[
\alpha_n(h,r,p).
\]

Define the exact rational slope

\[
\rho(h,r,p)=\frac{h}{rp}
\]

and fibre amplitude

\[
A_n(\rho)
=
\sum_{h/(rp)=\rho}\alpha_n(h,r,p).
\tag{667.5}
\]

Hostile-certified Route314 gives the entire proportional zero-shift object exactly as

\[
\boxed{
\mathfrak G_n=\sum_\rho |A_n(\rho)|^2.
}
\tag{667.6}
\]

This already contains literal diagonal and every nonliteral ratio/swap/permutation face, with all physical signs retained before the positive norm.

**Classification:** imported hostile-certified structural identity.

---

## 2. Exact principal-centered dispersion identity

Let

\[
M=n-1,
\qquad
T_n(\chi)=\sum_\rho A_n(\rho)\chi(\rho),
\]

where denominators are invertible modulo the hard prime `n` on the maintained packet. Define the normalized nonprincipal character energy

\[
\mathfrak E_n^\circ
=
\frac1M\sum_{\chi\ne\chi_0}|T_n(\chi)|^2.
\tag{667.7}
\]

Finite character orthogonality gives exactly

\[
\frac1M\sum_{\chi\ne\chi_0}
\chi(u)\overline{\chi(v)}
=
\mathbf1_{u\equiv v\pmod n}-\frac1M.
\tag{667.8}
\]

Therefore

\[
\mathfrak E_n^\circ
=
\sum_{\rho,\sigma}
A_n(\rho)\overline{A_n(\sigma)}
\left(
\mathbf1_{\rho\equiv\sigma\pmod n}-\frac1M
\right).
\tag{667.9}
\]

Route253 identifies congruence equality with the bounded-shift incidence

\[
h_1r_2p_2-h_2r_1p_1=kn.
\]

The exact rational equality `rho=sigma` is the `k=0` proportional face. Splitting the diagonal `rho=sigma` from `rho!=sigma` in (667.9) gives

\[
\boxed{
\mathfrak E_n^\circ
=
\left(1-\frac1M\right)\mathfrak G_n
+
\mathfrak D_n,
}
\tag{667.10}
\]

with

\[
\boxed{
\mathfrak D_n
=
\sum_{\rho\ne\sigma}
A_n(\rho)\overline{A_n(\sigma)}
\left(
\mathbf1_{\rho\equiv\sigma\pmod n}-\frac1M
\right).
}
\tag{667.11}
\]

Equivalently, writing

\[
C_n^{\ne0}
=
\sum_{\substack{\rho\ne\sigma\\ \rho\equiv\sigma\pmod n}}
A_n(\rho)\overline{A_n(\sigma)}
\]

and

\[
C_{\rm all}
=
\sum_{\rho\ne\sigma}A_n(\rho)\overline{A_n(\sigma)},
\]

one has

\[
\boxed{
\mathfrak D_n=C_n^{\ne0}-\frac{C_{\rm all}}{n-1}.
}
\tag{667.12}
\]

This is the exact principal-centered proportional quadratic dispersion. The extraction itself uses no triangle decomposition over ratio families and hence costs no fixed logarithm.

**Classification:** `proved_lemma` by finite character orthogonality.

### Correction to the frozen blind provisional

The blind provisional used `E_n^circ-G_n`, thereby over-subtracting the diagonal by `G_n/(n-1)`. That term is power-small for the logarithmic ledger but the exact canonical identity is (667.10)-(667.12). The frozen provisional has not been edited; the correction is preserved explicitly here and in `TRACE.md`.

---

## 3. Zero-extra-log bound for the signed quadratic form

For exactly `J` residual primes in deterministic fixed positive-power windows, Route291 gives each fixed nonzero bounded shift the one-count energy scale

\[
\mathcal I_{n,k}^{J,\ne0}
\ll
P L^{-2J-2+o(1)},
\qquad L=\log N.
\tag{667.13}
\]

Only boundedly many shifts occur on the maintained compact packet, so

\[
|C_n^{\ne0}|
\ll
P L^{-2J-2+o(1)}.
\tag{667.14}
\]

The fixed-`n` absolute physical triple mass is

\[
H\cdot(RL^{-J+o(1)})\cdot(G/L)
=
P L^{-J-1+o(1)}
\tag{667.15}
\]

because `HRG=P` and the giant-prime variable contributes one prime-density logarithm. Thus, with

\[
S_n=\sum_\rho A_n(\rho),
\]

\[
|S_n|\ll P L^{-J-1+o(1)}.
\]

Since

\[
C_{\rm all}=|S_n|^2-\mathfrak G_n,
\]

and `n-1~P`, the principal background satisfies

\[
\frac{|C_{\rm all}|}{n-1}
\ll
P L^{-2J-2+o(1)}
\tag{667.16}
\]

(the diagonal correction is no larger and in fact power-smaller at fixed macroscopic scale).

Combining (667.12), (667.14), (667.16):

\[
\boxed{
|\mathfrak D_n|
\ll
P L^{-2J-2+o(1)}.
}
\tag{667.17}
\]

Hence the signed quadratic operation has

\[
\boxed{E_{\rm ind}=0.}
\]

No new external theorem is used here; the only analytic scale input is hostile-certified Route291, and the new work is exact finite character algebra.

**Classification:** `proved_lemma` from hostile-certified project inputs.

---

## 4. Exact root-number one-slope obstruction

The decisive issue is whether the signed quadratic form can control the original hard-prime/root-number **linear** packet.

For prime `n`, unit `z`, and `M=n-1`, define the usual Gauss sum

\[
\tau(\overline\chi)
=
\sum_{a\bmod n}\overline\chi(a)e_n(a).
\]

Summing over all multiplicative characters and using finite orthogonality gives

\[
\frac1M\sum_{\chi\bmod n}
\tau(\overline\chi)\chi(z)
=e_n(z).
\]

The principal Gauss sum is `-1`; therefore

\[
\boxed{
\frac1M\sum_{\chi\ne\chi_0}
\tau(\overline\chi)\chi(z)
=e_n(z)+\frac1M.
}
\tag{667.18}
\]

Thus the principal-free hard-prime/root-number coefficient at any slope has magnitude

\[
\left|e_n(z)+\frac1M\right|
\ge 1-\frac1M.
\tag{667.19}
\]

Now take a coefficient packet supported on **one exact rational slope** `rho_0`. By definition (667.11) has no off-diagonal pair, hence

\[
\boxed{\mathfrak D_n=0.}
\tag{667.20}
\]

But the physical principal-free root-number linear packet is nonzero and has unit-scale coefficient by (667.19). Therefore for every fixed finite `C`,

\[
|\mathcal L_{\rm root}(A)|^2
\le L^C|\mathfrak D_n(A)|
\]

fails coefficient-uniformly.

This is stronger and cleaner than merely observing that an indefinite form can be negative: the exact canonical `D_n` vanishes on a one-slope packet while the physical linear functional survives.

**Classification:** `proved no-go` by elementary Gauss-sum/character algebra.

---

## 5. Positive regularization and the unavoidable dual loss

Suppose one tries to repair the signed form by

\[
K_\lambda
=
\mathfrak D+\lambda\mathfrak G,
\qquad \lambda>0,
\tag{667.21}
\]

and then return to Cauchy/dual norm.

### 5.1 PSD lower bound on pairwise incongruent slopes

Take `m` exact rational slopes that are pairwise incongruent modulo `n`. On this subspace, `D` has diagonal zero and every off-diagonal entry `-1/M`. Testing the all-ones vector gives

\[
\langle K_\lambda\mathbf1,\mathbf1\rangle
=
m\lambda-\frac{m(m-1)}M.
\]

Thus positivity requires

\[
\boxed{
\lambda\ge\frac{m-1}{M}.
}
\tag{667.22}
\]

This is a structural PSD constraint; no sign is reused after a norm.

### 5.2 One-slope dual norm forces the full density loss back

On a one-slope vector,

\[
K_\lambda(A)=\lambda|A|^2,
\]

while the root-number linear coefficient is `asymp 1`. Therefore any Cauchy/dual estimate based on `K_lambda` has dual constant at least

\[
\lambda^{-1}.
\tag{667.23}
\]

The proportional Gram has safe scale

\[
\mathfrak G\ll P L^{-J-1+o(1)},
\tag{667.24}
\]

whereas the ideal signed form is at

\[
P L^{-2J-2+o(1)}.
\]

If `lambda` is chosen small enough that the regularizer itself does not exceed the ideal signed target scale, then necessarily

\[
\lambda\ll L^{-J-1+o(1)},
\]

and (667.23) yields

\[
\lambda^{-1}
\gg L^{J+1-o(1)}.
\]

If `lambda` is larger, the positive term `lambda G` itself restores the missing density. Either way, the regularize-then-Cauchy architecture cannot avoid an effective energy-level loss of at least

\[
\boxed{E_{\rm prop}\ge J+1.}
\tag{667.25}
\]

A useful way to see the no-free-lunch is that Cauchy turns

\[
\lambda^{-1}(\lambda\mathfrak G)=\mathfrak G;
\]

the one-copy Gram scale inevitably reappears.

This is an architecture-specific no-go, not a theorem that every conceivable signed linear method is impossible.

**Classification:** `proved architecture no-go`.

---

## 6. Prescribed-window threshold

Route301 hostile-certifies the safe equality energy restoration budget

\[
B_{eq}=6
\]

and the ledger condition for a proportional operation with energy cost `E_prop`:

\[
J>3+\frac{E_{\rm prop}}2.
\tag{667.26}
\]

Insert (667.25):

\[
J>3+\frac{J+1}{2}
\iff
J>7.
\]

Therefore

\[
\boxed{J_{\min}=8,}
\]

with `J=7` exactly at the `N/L` boundary.

Equivalently, after the full Gram scale `P L^{-J-1}` is restored, square root plus `L^{B_eq/2}=L^3` gives net logarithmic exponent

\[
3-\frac{J+1}{2};
\]

strictly beating `L^{-1}` again requires `J>7`.

**Classification:** `proved ledger consequence`.

---

## 7. Blind comparison after provisional freeze

The frozen blind provisional SHA-256 is recorded separately in `PROVISIONAL_BLIND.sha256`. Only after that file was made read-only were the comparison sources opened.

### G656

G656 gives the exact same corrected canonical form (667.1)/(667.11), the same zero-extra-log bound, the same one-slope Gauss/root-number obstruction, the same `E_prop>=J+1` regularization/Cauchy loss and the same `J_min=8` threshold.

The only substantive difference from the blind provisional is the diagonal normalization correction already stated: `E-G` over-subtracts by `G/(n-1)`, whereas the exact off-diagonal principal-centered dispersion subtracts `(1-1/(n-1))G`.

### Route320

Route320 is exactly the candidate synthesis of the same structural theorem/no-go. G667 independently reproduces its core result after the blind fence. This hostile duplicate therefore supports **PASS** for the Route320 candidate at the algebraic/ledger level. Promotion status is left to the parent integrator.

### Route328

Route328's maintained frontier states that U1 equality is closed for deterministic prescribed-window `J=8` by positivity alone, while lower `J` requires a signed linear proportional dispersion and/or an exact compensation of the remaining arithmetic main. G667 is consistent with that frontier and supplies no lower-J closure.

---

## 8. Independent finite diagnostics

`outputs/G667/checker.py` performs two independent diagnostics.

1. For primes `5,7,11,13`, it constructs multiplicative characters explicitly and checks
   \[
   \frac1{n-1}\sum_{\chi\ne\chi_0}\tau(\overline\chi)\chi(z)
   =e_n(z)+\frac1{n-1}
   \]
   for every nonzero residue `z`. Worst numerical error was about `3.23e-15`.
2. On a finite slope/residue incidence packet it checks the exact decomposition
   \[
   E^\circ=(1-1/M)G+D,
   \]
   the one-slope `D=0` obstruction, and the pairwise-incongruent PSD regularizer bound `lambda >= (m-1)/M`.

The checker prints `PASS`. These computations are diagnostic only; all main statements above have exact algebraic proofs.

---

## 9. Claim table

- Full proportional zero-shift object is `sum_rho |A_n(rho)|^2`: **hostile-certified project input**.
- Exact principal-centered off-diagonal dispersion (667.11): **proved_lemma**.
- Zero-extra-log bound `|D_n| << P L^{-2J-2+o(1)}`: **proved_lemma from Route291 + exact algebra**.
- One-slope root-number coefficient remains unit size: **proved_lemma**.
- Finite-log domination of the physical root-number packet by `|D_n|`: **REFUTED coefficient-uniformly**.
- Positive regularization followed by Cauchy has `E_prop>=J+1`: **proved architecture no-go**.
- Under `B_eq=6`, first strict prescribed-window threshold is `J=8`: **proved ledger consequence**.
- Formal `J=4` full-proportional-deletion ledger becomes actionable by this quadratic theorem alone: **NO**.
- A genuinely signed linear theorem or pre-existing exact physical compensation could still beat the no-go: **OPEN**.
- Whole U1 equality below the maintained `J=8` component: **OPEN**.
- Goldbach conjecture: **OPEN**.

## Bottom line

G667 independently validates the substance of G656/Route320. The exact signed quadratic dispersion really does remove the proportional zero-shift Gram at zero extra fixed-log cost, but that gain lives only at the quadratic level. The physical principal-free Gauss/root-number linear functional survives on a single slope where the signed quadratic form is identically zero. Reintroducing positivity and then applying Cauchy necessarily returns at least one full prescribed-window density factor, quantified as `E_prop>=J+1`, and the hostile-certified equality ledger therefore returns to `J_min=8`.

This is a clean architecture no-go, not a Goldbach proof.
