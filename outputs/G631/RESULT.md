# G631 RESULT — final M1 low-gcd covariance: exact determinant-fibre selector, but no fixed-power closure

Date: 2026-08-31
Durable child: `goldbach-g631-260831`
Logical session: `s_93278fd7eb456e7e7b7b65d8`

## Verdict

\[
\boxed{\textbf{STRUCTURAL SHARPENING / NO M1 CLOSURE}}
\]

G631 does **not** prove the missing
\[
\mathcal M_{\rm core}\ll A_0RK^{2-\delta}N^{o(1)}
\]
for any fixed `delta>0`; it does not delete M1 and does not prove binary Goldbach.

It does prove one useful exact reduction for the final large-separation, low-gcd, cross-unit survivor and gives a source-audited reason why several natural current-theorem attacks still do not attach.

The hostile-certified starting collar is
\[
R=QK^{-o(1)},\qquad S_i=q_i/d_i=K^{o(1)},\qquad e=K^{o(1)},
\]
with `Q=N^{1/2}`, low shared conductor/modulus gcd, huge lcm, own/cross-unit true semiprime factors, and
\[
|j_1-j_2|=K^{1-o(1)}.
\]
All statements are pointwise in the fixed adversarial even target `N`.

## 1. New proved lemma: exact recovery of the physical common-k line inside the determinant fibre

After the determinant-gcd descent write
\[
q_j=q_0+a_0j,
\qquad
B_j=B_0+c_0j,
\qquad
b_{j,k}=B_j+q_jk,
\]
with
\[
a_0B_0-q_0c_0=N_0=N/e.
\]
For `Delta=j_2-j_1`,
\[
q_2b_{j_1,k}-q_1b_{j_2,k}=N_0\Delta.
\tag{631.R1}
\]
Let
\[
g=(q_1,q_2).
\]
The primitive affine face gives exactly
\[
\boxed{g=(q_1,\Delta)=(q_2,\Delta),}
\tag{631.R2}
\]
and Route277's low-gcd survivor has `g<=K^{gamma+o(1)}` after any fixed high-gcd split `K^gamma`.

Now forget `k` temporarily and take any integer solution `(b_1,b_2)` of the same determinant equation (631.R1). Write `q_i=gq_i'`. Subtracting the `k=0` solution gives
\[
q_2(b_1-B_1)=q_1(b_2-B_2),
\]
so, since `(q_1',q_2')=1`, there is a unique integer `u` with
\[
\boxed{
b_1=B_1+q_1'u,
\qquad
b_2=B_2+q_2'u.
}
\tag{631.R3}
\]
The original physical pair occurs **iff**
\[
\boxed{u\equiv0\pmod g,\qquad u=gk.}
\tag{631.R4}
\]
Equivalently
\[
1_{g\mid u}=\frac1g\sum_{s\bmod g}e_g(su).
\tag{631.R5}
\]

So a generic determinant equation enlarges the physical common-`k` line by exactly a low-gcd lattice thickening; the one-count condition is an explicit small progression/twist, not an unrecoverable hidden constraint. This is the main new G631 structural output.

A future determinant theorem can therefore be asked to be uniform under the small twist in (631.R5), or to retain the progression `u=0 mod g` directly. If it first sums all `gK` points of the thickened determinant fibre, its saving must still absorb that possible `g<=K^{gamma+o(1)}` density loss.

## 2. A generic determinant-relative additive large sieve still sits at the Q^2 wall

On the own-unit packet `(q_j,B_j)=1`. At `k=0`,
\[
\frac{B_1}{q_1}-\frac{B_2}{q_2}
=\frac{N_0\Delta}{q_1q_2}.
\tag{631.R6}
\]
Write `Delta=g delta`. Since `(N_0,q_1q_2)=1` and (631.R2) removes all common factors of `delta` with `q_i/g`, the exact reduced denominator is
\[
\boxed{
D_{12}=\frac{q_1q_2}{g(\delta,g)}.
}
\tag{631.R7}
\]
Thus
\[
q_1q_2/g^2\le D_{12}\le q_1q_2/g.
\]
The final survivor includes `g=1`, so reduced rationality guarantees only the usual Farey-scale spacing `\gg Q^{-2}`. Huge lcm does not improve a standard spacing-only large sieve; its inverse-spacing constant can still be `Q^{2-o(1)}`, far above the desired `K`-scale saving. Large `|Delta|` changes the numerator but does not remove this product-denominator wall.

This is a no-go only for **generic additive spacing**. It does not rule out a new arithmetic trace/determinant theorem exploiting the exact numerator and factorization.

## 3. Primary-source theorem audit

G631 read the relevant primary statements directly and found no legal fixed-power closure.

- **Bettin--Chandee, _Trilinear forms with Kloosterman fractions_.** Their determinant corollary is close to `m_1n_2-m_2n_1=Delta` but has two arbitrary arithmetic coefficient slots and smooth weights in the other two. G631 needs four arithmetic structures after opening the true determinant: `mu(q_1),mu(q_2)` and the two prime-product semiprime factors. Assigning either pair to the smooth slots is illegal. **No-match.**
- **Assing--Blomer--Li.** The printed shifted-convolution/Kloosterman interfaces do not retain two Möbius coefficients and both centered prime-product coefficients on this determinant. **No-match.**
- **Blomer--Pascadi 2026.** The new bilinear Kloosterman theorem is genuinely strong for a fixed modulus with two arbitrary sequences, but no source-legal transformation was found from the varying almost-coprime G631 moduli plus shared affine step to that kernel while retaining all four arithmetic structures. **No-match, but a relevant precedent.**
- **Kerr--Shparlinski--Wu--Xi incomplete reciprocal bilinear theorem.** A tempting claim that completing the `t` variable gives dual length `q/T` is false here: `t` carries a prime weight, not a smooth interval weight, so its discrete Fourier transform need not truncate. Replacing it by a smooth interval destroys the true semiprime coefficient. **Shortcut refuted.**
- **Baier sparse large sieve.** Its additive sparse-modulus framework does not overcome the exact `Q^{-2}` fraction-spacing wall (631.R7), and scalarizing the semiprime/Möbius packet before applying it would discard the structure whose covariance is sought. **No-match.**

No external theorem is used positively to assert a new cancellation bound.

## 4. Root-number route remains genuinely cross-modulus

Near-full primitive characters remain constant along each physical `k` progression, and the same near-full conductor does not repeat at two distinct `j` points. Large separation does not create ordinary same-character orthogonality.

A tested simplification was explicitly rejected: the true ancestor reciprocal kernel is
\[
\mu(q)e_q(Nh\overline{pt_1t_2}),
\]
not the version with the physical `h` omitted. After the second Poisson transform, `N\bar u\equiv\ell mod q`, so the phase is `e_q(h\ell)` with `h~H` and `ell~Q/H`; it is unit-scale, not almost constant. G631 does **not** use a false phase-flatness claim.

No checked theorem proves the needed covariance of *different* primitive conductors/root numbers jointly with `mu(q_i)` and `beta_K^circ` before exact reassembly.

## 5. Sharpened missing theorem

The final obstruction can be stated more cleanly now. On each fixed large-separation low-gcd pair, the physical semiprime covariance is a progression-restricted determinant-fibre sum
\[
\sum_{u\asymp gK_R}
1_{g\mid u}\,
\beta_K^\circ(B_1+q_1'u)
\overline{\beta_K^\circ(B_2+q_2'u)}
\tag{631.R8}
\]
with the exterior physical sign `mu(q_1)mu(q_2)` still coupled across the `j` sum. Here the semiprime coefficient must retain its true two-prime factorization when a theorem uses that structure.

A sufficient genuinely new input would be a determinant/spectral/dispersion theorem that

- works uniformly for `g<=K^{gamma+o(1)}` and the small progression/twist (631.R5);
- retains both Möbius factors;
- retains both centered prime-product coefficients (or opens their four prime slots legally);
- is pointwise in the fixed target `N`;
- gives any fixed `K^{-delta}` over the inherited `A_0RK^2` mean-square scale after the certified positive partitions are restored.

Current checked theorems do not provide this interface.

## 6. Diagnostic and classification

`outputs/G631/CHECKER.py` reports:

```text
affine_cases=12000
parameterization_checks=160962
reduced_denominator_checks=6226
common_k_selector=PASS
determinant_frequency_denominator=PASS
```

The computation checks finite algebra only.

| Claim | Status |
|---|---|
| determinant-fibre parametrization (631.R3) | **proved_lemma** |
| physical selector `u=0 mod g` (631.R4--R5) | **proved_lemma** |
| reduced denominator formula (631.R7) | **proved_lemma** |
| spacing-only additive/sparse large sieve closes final M1 | **no-go for that mechanism** |
| prime-weight completion gives automatic `q/T` short dual | **refuted** |
| direct Bettin--Chandee / ABL / Blomer--Pascadi / KSWXi attachment | **primary-source no-match** |
| cross-modulus root-number/centered-semiprime theorem | **open** |
| `M_core << A_0 R K^{2-delta}N^{o(1)}` | **open** |
| whole M1 deletion | **NO** |
| binary Goldbach | **OPEN** |

Full derivation and source ledger: `outputs/G631/TRACE.md`.

\[
\boxed{\textbf{M1 OPEN. Binary Goldbach OPEN.}}
\]
