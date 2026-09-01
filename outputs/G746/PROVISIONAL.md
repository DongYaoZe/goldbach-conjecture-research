# G746 PROVISIONAL — blind Vaughan–Irving deletion on prescribed J=7 U1 equality cells

Date: 2026-09-01

Status: **PROVISIONAL COMPONENT THEOREM; Goldbach remains OPEN.**

This provisional was derived from the pre-G721 hostile-certified U1 equality ancestry (Routes253/291/301/314/315/330/335 and G575/G627/G645/G673) plus the archived primary TeX of A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes* (arXiv:1301.6372v2). It does not use Route370/379/380 or a substantive conclusion from G721.

## 1. Equality scales

Fix a compact strict cell with
\[
\frac9{16}<\beta<\frac47,
\qquad P=N^\beta,
\qquad Q_0=N^{1/2}.
\]
The hostile-certified equality identities give
\[
H=N^{\beta-1/2},\qquad R=H^2=N^{2\beta-1},\qquad G=N^{3/2-2\beta},
\]
so
\[
R=H^2,\qquad RG=Q_0=N^{1/2},\qquad HRG=P.
\]
The physical hard prime is `q~P`, the giant prime is `p~G`, and the prescribed residual is `r~R` with exactly seven primes in deterministic positive-power windows.

After exact root-number reassembly the live signed linear kernel is
\[
K_q\!\left(-N\frac{h}{rp}\right)
=e_q(-Nh\overline{rp})+\frac1{q-1}.
\]
The exponential numerator `a=|Nh|` is fixed when `h` is fixed and the hard modulus `q` varies.

## 2. Primary Irving input

Irving's printed Lemma 3.2 gives, for
\[
W_{a,q}=\sum_{l\sim L,m\sim M}\alpha_l\beta_m e_q(a\overline{lm}),
\]
\[
\sum_{q\sim Q}|W_{a,q}|
\ll_ε
\left(1+\frac a{LMQ}\right)^{1/2}
\left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\epsilon.
\tag{2.1}
\]
His Lemma 3.4 gives Type I (`beta_m=1`)
\[
\sum_{q\sim Q}|W_{a,q}|
\ll_ε (LM+Q^{3/2}L)(aQ)^\epsilon.
\tag{2.2}
\]
The paper then applies Vaughan with Type I `L<=U` and Type II `U<=L<=x/U`.

A proof-level extension of Lemma 3.2 to an arbitrary bounded joint coefficient `gamma_{l,m}` is legal: Irving first fixes `l`, Cauchy-squares the `q`-average of the inner `m` sum, and thereafter the coefficients enter only through products of modulus at most one. In the gcd-removal step they become `gamma_{uk,vj}`, still bounded. Thus (2.1) is unchanged for bounded joint pair coefficients. Divisor-bounded coefficients cost only `N^{o(1)}` after normalization.

## 3. Vaughan decomposition and coefficient organization

Replace the giant-prime indicator by `Lambda(p)` and decompose with Vaughan. Prime powers will be restored separately.

For a Type-II block `p=lm`, combine the residual with one Vaughan factor:
\[
s=rl,\qquad S\asymp RL,\qquad M\asymp G/L.
\]
Then
\[
e_q(-Nh\overline{rlm})=e_q(-Nh\overline{sm}),
\]
with the literal fixed numerator `a=|Nh|` across the hard-modulus average.

The prescribed-seven-window one-count, `mu(r)`, smooth cutoffs, Vaughan divisor weights and the possible nonunique representations `s=rl` are absorbed into a joint coefficient `gamma_{s,m}`. The number of representations is divisor-bounded, hence `N^{o(1)}`. The `lm~G` boundary may likewise be retained inside the joint coefficient/Fourier interval restriction. This is source-safe under the proof-level joint-coefficient extension of (2.1).

For Type I, do **not** need a joint-coefficient extension. Keep `(r,l)` outside and apply Irving's short-Kloosterman/Type-I bound to the long free `m` variable for each fixed `(r,l)`. This preserves the defining Type-I condition that the long coefficient is `1`.

Any physical hard-prime cutoff depending only on `q` is restored by bounded-variation/Abel summation. On the strict equality packet `q>P` exceeds `h,r,p` by fixed powers, so unit/gcd selectors involving these variables are automatic. After root-number reassembly there is no surviving root-number coefficient to be reused.

## 4. Fixed-numerator conductor factor

For Type II,
\[
SMQ=(RL)MP=RGP=N^{1/2}P.
\]
Since `|h|<=H=N^{\beta-1/2}=P/N^{1/2}`,
\[
a=|Nh|\le NH=N^{1/2}P,
\]
therefore
\[
\boxed{1+\frac a{SMQ}\ll1.}
\tag{4.1}
\]
This is uniform over the whole physical material-frequency range. The factor `(aP)^epsilon` is `N^{O(\epsilon)}`.

If `q|a`, then because `q>|h|`, necessarily `q|N`. There is at most one prime `q>N^{1/2}` dividing the fixed target `N`; this exceptional hard modulus is power-small by a trivial bound and is removed before using Irving.

## 5. Type-II inequalities

By symmetry of a Type-II Vaughan block, orient the two Vaughan variables so that
\[
G^{1/2}\ll L\ll G/U,
\qquad M\asymp G/L,
\]
and combine `r` with the `L` side.

Applying (2.1) with `Q=P`, `S=RL`, `M=G/L` gives
\[
\sum_{q\sim P}|W_{Nh,q}^{II}|
\ll N^{o(1)}\left[
PRG^{1/2}L^{1/2}
+P^{1/2}R^{5/4}G^{3/2}L^{-1/4}
\right].
\tag{5.1}
\]
Relative to the coefficient-blind hard-modulus/residual/giant-prime scale `PRG`, the two ratios are
\[
\left(\frac LG\right)^{1/2}
\le U^{-1/2},
\tag{5.2}
\]
and
\[
P^{-1/2}R^{1/4}G^{1/2}L^{-1/4}
\le P^{-1/2}R^{1/4}G^{3/8}
=N^{-(3\beta/4-5/16)}.
\tag{5.3}
\]
On `9/16<beta<4/7`,
\[
\frac{3\beta}{4}-\frac5{16}\ge \frac7{64}>0.
\]

## 6. Type-I inequalities and optimal U

For Type I with `L<=U`, apply the Type-I bound to the free long variable `m` for each residual. Summing the residual support absolutely gives
\[
\sum_{q\sim P}|W_{Nh,q}^{I}|
\ll N^{o(1)}\left[RG+P^{3/2}RL\right].
\tag{6.1}
\]
Relative to `PRG`, the first term saves `P^{-1}` and the second has ratio
\[
P^{1/2}\frac LG\le P^{1/2}\frac UG.
\tag{6.2}
\]
Balance (5.2) and (6.2) by choosing
\[
\boxed{U=G^{2/3}P^{-1/3}=N^{1-5\beta/3}.}
\tag{6.3}
\]
This is admissible because `beta<3/5`:
\[
1\ll U\le G^{1/3}.
\]
The balanced ratio is
\[
U^{-1/2}=P^{1/6}G^{-1/3}
=N^{-(1/2-5\beta/6)}.
\tag{6.4}
\]
Thus the binding power saving is
\[
\boxed{c(\beta)=\frac12-\frac56\beta>0.}
\tag{6.5}
\]
At the limiting upper endpoint `beta=4/7`, this equals `1/42`; on every compact strict subcell it is uniformly larger than a positive constant.

The second Type-II saving (5.3) is always much stronger in this strip, so (6.5) governs.

## 7. Prime powers, centering, and exceptional families

### Giant-prime powers
Replacing the prime indicator by `Lambda` introduces `p^k~G`, `k>=2`. Their weighted count is `O(G^{1/2+o(1)})` against a prime-variable power scale `G`, hence they are smaller by
\[
G^{-1/2+o(1)}=N^{-3/4+\beta+o(1)},
\]
a fixed power throughout the strip.

### Principal centering correction
The exact root-number reassembly contributes `+1/(q-1)`. Bounding its coefficient mass absolutely gives an extra factor `P^{-1+o(1)}` relative to the exponential hard-modulus scale. Hence this correction is fixed-power smaller and cannot consume the Irving gain.

### Hard prime dividing N
As above, there is at most one `q~P>N^{1/2}` with `q|N`; its contribution is fixed-power sparse. The reciprocal nonprincipal kernel is in fact zero on this exceptional layer in the exact pre-G721 reassembly.

### Prime hard moduli
The physical hard moduli are prime. Irving sums nonnegative absolute values over all integers `q~P`; restricting that average to the physical prime subset can only decrease it. No hard-prime prime-power replacement is needed for this step.

## 8. Restoration ledger

All remaining operations in the hostile-certified equality normalization cost only fixed powers of `log N` or `N^{o(1)}`:

- Route125 lift: `L^{+1}` linearly;
- two global arithmetic dyads: `L^{+2}` linearly;
- hard-prime reassembly: fixed-log cost zero;
- smooth/Abel/material-frequency/gcd/bounded-shift restoration: fixed-log cost zero in the certified concrete implementation;
- prescribed seven-window one-count and Vaughan divisor multiplicities: `N^{o(1)}`.

The Irving estimate is uniform in each fixed material frequency `h`; summing/restoring the physical `h` family therefore preserves the same relative fixed-power saving. Any fixed number of logarithmic restorations is dominated by `N^{-c(\beta)+o(1)}`.

Hostile-certified Route315/G673 place the generic prescribed `J=7` original signed linear packet exactly at the fully restored `N/L` boundary without extra cancellation. G673's certified successor interface says any extra fixed `L^{-sigma}` after restoration suffices. The present estimate supplies the strictly stronger factor
\[
N^{-c_K+o(1)}
\]
on every compact `K\Subset(9/16,4/7)`, so the component becomes
\[
\boxed{
|\mathcal U_{J=7,K}^{eq}|
\ll N^{1-c_K+o(1)}L^{O(1)}
=o(N/L).
}
\tag{8.1}
\]

## 9. Provisional verdict

**PROVISIONAL POSITIVE COMPONENT DELETION.** Deterministic prescribed-seven-window U1 equality cells on every compact strict `9/16<beta<4/7` admit a source-safe Vaughan decomposition plus Irving fixed-numerator Type I/II treatment giving a uniform fixed-power saving. The binding exponent is
\[
\boxed{c(\beta)=1/2-5\beta/6,}
\]
with limiting value `1/42` at `beta=4/7` before `N^{o(1)}` losses.

This is only the stated prescribed-window equality component. It does not cover unrestricted `Omega(r)=7`, other U1 anatomies, endpoint/collar issues outside the compact strict range, or Goldbach as a whole. **Goldbach remains OPEN.**
