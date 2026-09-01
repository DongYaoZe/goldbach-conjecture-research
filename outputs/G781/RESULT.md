# G781 RESULT — on-shell Salié kernels collapse to the physical square-root branch; no aggregate H4 log gain

Date: 2026-09-01 (+08:00)  
Logical session: `s_c49d226b424c8b45043d8f97`

## Executive verdict

\[
\boxed{\textbf{NEW EXACT ON-SHELL KERNEL COLLAPSE / SHARP LARGE-SIEVE NO-GO / NO FIXED-LOG H4 CLOSURE.}}
\]

G781 starts from frozen G727's exact sign-preserving delta/Salié transform and asks whether averaging the resulting kernels over the physical `g,h,k,s,M/q` shells can gain a fixed negative power of `log N` while keeping the actual linked H4 coefficient.

The answer is negative with a new exact reason.

On the hostile-certified quadratic-discriminant coordinate, put

\[
P=akgh,\qquad H=2P,\qquad C_-=c_2-Ps,
\]

\[
A(M)=4PM-C_-^2.
\]

Every physical tuple satisfies

\[
\boxed{A(M)=-z^2,\qquad z=z_0+Ht,}
\tag{781.1}
\]

where `z=z_0+Ht` is the exact legal root lattice. G727's prime-coprime complete kernel is

\[
\mathcal K_{q,\nu}(A;H,z_0)
:=\frac1q\sum_{b\bmod q}^{*}e_q(bA)
\sum_{r\bmod q}e_q\!\left(b(z_0+Hr)^2+\nu r\right).
\tag{781.2}
\]

For an odd prime `q` with `(q,H)=1`, G781 evaluates (781.2) **again on the physical locus** `A=-z^2`, without using the Gauss/Salié formula. Since

\[
\sum_{b\bmod q}^{*}e_q(bD)=-1+q\,\mathbf 1_{q\mid D},
\]

one obtains the exact identity

\[
\boxed{
\mathcal K_{q,\nu}(-z^2;H,z_0)
=
\sum_{r:\,(z_0+Hr)^2\equiv z^2\,(q)}e_q(\nu r)
-\mathbf 1_{q\mid\nu}.
}
\tag{781.3}
\]

If `q\nmid z`, the two roots are

\[
r_+=(z-z_0)\overline H,\qquad
r_-=(-z-z_0)\overline H\pmod q.
\tag{781.4}
\]

Because the physical root itself is `z=z_0+Ht`,

\[
\boxed{r_+\equiv t\pmod q.}
\tag{781.5}
\]

Thus one of the two Salié/root phases is literally the original physical lattice point. The delta/Salié completion has not manufactured a new oscillatory variable there; it has Fourier-dualized and then reconstructed the legal root.

The zero mode is even more rigid. For prime `q\nmid Hz`,

\[
\boxed{\mathcal K_{q,0}(-z^2;H,z_0)=1.}
\tag{781.6}
\]

For `q\mid z` but `q\nmid H` it is `0`. Moreover, for every odd squarefree modulus `q` with `(q,Hz)=1`, the same conclusion holds:

\[
\boxed{\mathcal K_{q,0}(-z^2;H,z_0)=1.}
\tag{781.7}
\]

This follows by writing the zero mode as

\[
\frac1q\sum_{r\bmod q}c_q\bigl((z_0+Hr)^2-z^2\bigr)
\]

and factoring the Ramanujan sums and the `r`-sum prime by prime. Each good prime factor contributes exactly `1`.

Equation (781.6) is exactly the square-class degeneration hidden in G727's character formula

\[
\mathcal K_{q,0}=\varepsilon_q^2\left(\frac{A}{q}\right).
\]

Indeed, when `A=-z^2` and `q\nmid z`,

\[
\varepsilon_q^2\left(\frac{-z^2}{q}\right)
=\left(\frac{-1}{q}\right)^2=1.
\tag{781.8}
\]

So the hoped-for quadratic-character average has **no quadratic-character oscillation on the physical support**.

This gives a sharp audit of Heath-Brown's quadratic large sieve. His 1995 Theorem 1 proves the optimal mean-value bound for Jacobi symbols when both modulus and argument are restricted to positive odd squarefree values. His Corollary 2 treats general arguments but replaces the squarefree `\ell^2` energy by a square-pair energy containing all pairs with `n_1n_2` a square. The H4 radicands are exactly negative squares. Hence, after the common `\chi(-1)` factor is removed, all good columns satisfy

\[
\chi(-z_j^2)=\chi(-1)
\]

whenever the conductor is coprime to `z_j`. In the nonsquarefree large-sieve energy, **every pair of square-supported arguments lies in the same square class**. The quadratic large sieve therefore degenerates to the full coherent square-class energy rather than producing a new saving.

Equivalently, for coefficients `a_j` and a real primitive character `\chi` whose conductor is coprime to every `z_j`,

\[
\boxed{
\sum_j a_j\chi(-z_j^2)
=\chi(-1)\sum_j a_j.
}
\tag{781.9}
\]

Any cancellation in (781.9) comes from the coefficients `a_j` themselves, not from averaging the quadratic characters. In G781 those coefficients contain the same physical factor

\[
\boxed{\lambda(M)\lambda(M+c_2s)W_{\rm phys}}
\tag{781.10}
\]

that H4 was already trying to control.

This is not merely a zero-frequency curiosity. For `q\nmid z` and `q\nmid\nu`, (781.3)--(781.5) give

\[
\boxed{
\mathcal K_{q,\nu}(-z^2;H,z_0)
=e_q(\nu t)
+e_q\!\left(\nu(-t-2z_0\overline H)\right).
}
\tag{781.11}
\]

The first term is the exact physical root branch. The second is the opposite algebraic square-root branch. Frozen G780 proves that, except on the special face `a=k=g=h=1`, the opposite signed discriminant root is not another legal physical tuple. Therefore the physical one-count/orientation structure does not create a generic cancellation between the two terms in (781.11). On the generic support there is one oriented physical root and one auxiliary opposite-root phase.

This exact local identity explains the spectral obstruction found independently in frozen G728 and G780. The square-discriminant channel is the unary-theta channel. In finite-field language, the zero mode is the coherent square-class projector (781.6)--(781.7); in half-integral spectral language, the same square support produces the exceptional theta main term. A theorem controlling only the theta-orthogonal/cuspidal remainder has not bounded the original H4 packet until the physical theta coefficient is separately estimated.

The current 2026 modular-root bilinear literature gets close to the **oscillatory complement**, but not to the complete physical aggregate.

### Baier 2026

Stephan Baier's current primary preprints are especially close. In arXiv:2605.01635v3, Theorem 6(i) treats bilinear sums over modular square roots for arbitrary separable sequences on every odd squarefree modulus `r`, and Corollary 7(i) gives, in the unshifted case,

\[
\Sigma_0
\ll
\bigl(L^{1/2}M^{1/2}r^{1/4}+M\bigr)
\|\alpha\|_2\|\beta\|_\infty r^\varepsilon.
\tag{781.12}
\]

The explicit `+M` term is important: the theorem itself retains a coherent/root-count contribution rather than claiming uniform cancellation of all square-root modes. G781's exact zero-mode identity shows why a full physical application cannot simply drop such a term on the H4 square class.

Baier's earlier arXiv:2601.15448v4 also gives unconditional bilinear modular-square-root bounds and additive-energy estimates. These are genuine current near-matches, but the H4 attachment still fails for the complete packet: the physical coefficient is not a free separable `alpha_l beta_m`, the exact one-count selects an oriented legal root rather than a symmetric unrestricted set of modular roots, and the Fourier/localizer selectors become linked to the same physical state after completion. No theorem in these papers estimates the full coefficient (781.10) with all of those selectors retained.

### Shparlinski--Xiao 2026

Their Theorem 2.5 is a strong prime-modulus Type-II theorem for

\[
\sum_{m,n}\alpha_m\beta_n
\sum_{x^2\equiv amn+b\,(q)}e_q(\lambda x),
\]

with arbitrary **separable** weights `alpha_m beta_n` and nonzero frequency. The certified C4 anatomy behind G727 makes the H4 radicand literally an affine shifted product, so the kernel geometry matches. But the second Liouville sign and physical selectors form a joint coefficient in the product variables, and their theorem excludes the zero-frequency square-class channel by the condition `gcd(a lambda,q)=1`. The exact hard mode (781.6) is therefore outside the theorem.

### Blomer--Pascadi 2026

Their Theorem 1.1 gives a power saving for bilinear forms with ordinary Kloosterman sums `S(am,n;c)` for arbitrary moduli and arbitrary separable sequences. The printed theorem is not a shifted-Salié/modular-root theorem. More importantly, even a hypothetical Salié analogue would need an explicit square-class/theta main-term subtraction before a coefficient-blind operator bound could hold on the physical locus, because (781.6) is exactly `1` there.

Accordingly, G781 obtains a new **coefficient-blind no-go theorem** but not an impossibility theorem for the actual arithmetic coefficient:

> Any proposed aggregate Salié estimate whose saving comes solely from quadratic-character/Salié orthogonality, and which treats the physical coefficient only through a positive norm, cannot gain a fixed logarithm on the full H4 packet. On the exact square-discriminant support, the zero-mode kernel is the identity on the good squarefree-modulus family and the nonzero-mode kernel contains the physical root branch itself.

The actual coefficient (781.10) might still cancel arithmetically. But proving that requires a theorem about the linked physical two-Liouville/root coefficient, not a generic Salié or quadratic-character large sieve. In frozen G729 coordinates this is the weighted reflection autocorrelation; in frozen G780 coordinates it is the oriented theta coefficient.

Therefore no bound of the required form

\[
\boxed{
\mathcal D_{d,e}
\ll
\frac{Y^2}{d^2eK}(\log N)^{-\delta}
}
\tag{781.13}
\]

for any fixed `delta>0` is proved for the complete G727/G781 physical transform.

The sharp successor theorem is now a **theta-centered linked-coefficient theorem**, not a larger generic Salié large sieve. One must construct an exact decomposition

\[
\mathcal D_{d,e}
=
\mathcal M_{\square/\theta,d,e}
+
\mathcal D^{\perp\theta}_{d,e}
\tag{781.14}
\]

with the physical sign and one-count coefficient retained, and then prove both

\[
|\mathcal M_{\square/\theta,d,e}|
\ll
\frac{Y^2}{d^2eK}(\log N)^{-\delta}
\tag{781.15}
\]

and

\[
|\mathcal D^{\perp\theta}_{d,e}|
\ll
\frac{Y^2}{d^2eK}(\log N)^{-\delta}.
\tag{781.16}
\]

Current modular-root/Salié and Kuznetsov technology is plausibly relevant to (781.16) after a legal transform. The new G781 collapse shows that (781.15) is the unavoidable hard part: its local arithmetic kernel is `1` on the physical square class, so it is a weighted form of the original H4 covariance.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Starting packet and normalization

Frozen G727 supplies the exact physical discriminant coordinate and the prime-coprime Salié kernel. The natural unsaved H4 mean-square scale remains

\[
\mathfrak S_{d,e}\asymp\frac{Y^2}{d^2eK}.
\tag{1.1}
\]

The legal root is not a free integer; it lies in one class

\[
z=z_0+Ht,\qquad H=2akgh.
\tag{1.2}
\]

The physical coefficient before any positive norm contains

\[
\lambda(M)\lambda(M+c_2s)
\]

and the inherited one-count, squarefree, target-sieve, kappa/root-number and Fourier/localizer data.

No target averaging is introduced in G781.

---

## 2. Proof of the prime on-shell kernel collapse

Set `A=-z^2` in (781.2). Interchanging the `b` and `r` sums gives

\[
\mathcal K_{q,\nu}
=
\frac1q\sum_{r\bmod q}e_q(\nu r)
\sum_{b\bmod q}^{*}
 e_q\!\left(b((z_0+Hr)^2-z^2)\right).
\]

For prime `q`,

\[
\sum_{b\bmod q}^{*}e_q(bD)
=-1+q\mathbf 1_{D\equiv0\,(q)}.
\]

Hence

\[
\mathcal K_{q,\nu}
=
-\frac1q\sum_{r\bmod q}e_q(\nu r)
+
\sum_{(z_0+Hr)^2\equiv z^2}e_q(\nu r),
\]

which is exactly (781.3). The first term is `-1` if `q|nu` and `0` otherwise.

If `(q,H)=1` and `q\nmid z`, the quadratic congruence has exactly the roots (781.4). If `z=z_0+Ht`, then `r_+=t`, proving (781.5) and (781.11). At `nu=0` there are two roots and the correction is `-1`, proving (781.6). If `q|z`, there is one repeated root and the zero-mode correction cancels it, giving `0`.

**Classification:** `new proved_lemma`.

---

## 3. Odd squarefree zero mode

For odd squarefree `q`, write

\[
\mathcal K_{q,0}(-z^2)
=
\frac1q\sum_{r\bmod q}
 c_q\bigl((z_0+Hr)^2-z^2\bigr).
\tag{3.1}
\]

If `(q,Hz)=1`, CRT and multiplicativity of the Ramanujan sum factor (3.1) into the product of the corresponding prime expressions. Each prime factor contributes `1` by the previous section. Therefore (781.7) follows.

This gives a positive-density algebraic family of moduli on which the zero-mode arithmetic kernel is coherent rather than oscillatory; more fundamentally, the complete delta transform is an exact identity and cannot create coefficient-independent cancellation on the physical locus.

**Classification:** `new proved_lemma`.

---

## 4. Quadratic large-sieve audit

Primary source checked directly: D. R. Heath-Brown, *A Mean Value Estimate For Real Character Sums*, Acta Arith. 72 (1995), 235--275.

Theorem 1 gives

\[
\sum_{m\le M}^{*}
\left|\sum_{n\le N}^{*}a_n\left(\frac nm\right)\right|^2
\ll_\varepsilon
(MN)^\varepsilon(M+N)
\sum_{n\le N}^{*}|a_n|^2,
\tag{4.1}
\]

where both starred variables are positive odd squarefree integers.

The squarefree restriction on the argument is not cosmetic. The paper's introduction explicitly explains that square support creates coherent character columns. Corollary 2 treats non-squarefree arguments at the price of a square-pair energy.

The H4 input `A=-z^2` lies exactly in the excluded square class. Thus the optimal `\ell^2` orthogonality (4.1) is unavailable, and the general energy is saturated by square-pair interactions. Equation (781.9) gives the elementary exact reason.

**Classification:** `primary-source theorem + new theorem-interface no-go`.

---

## 5. Current modular-root bilinear theorems

### 5.1 Baier

Primary files checked directly:

- Stephan Baier, *On certain bilinear sums with modular square roots and applications*, arXiv:2601.15448v4 (3 Jul 2026);
- Stephan Baier, *Partial progress towards the large sieve for square moduli*, arXiv:2605.01635v3 (20 Jul 2026).

The latter Theorem 6(i) is notable because it works for odd squarefree moduli and arbitrary separable coefficient sequences. Its Corollary 7(i) is (781.12), containing the explicit `+M` term.

This is closer to G781 than an ordinary Kloosterman theorem, but it does not estimate the oriented, linked coefficient produced by the H4 one-count transform. Nor does it remove the coherent root-count mode.

**Classification:** `literature near-match / no literal physical attachment`.

### 5.2 Shparlinski--Xiao

Primary source checked directly: arXiv:2601.10113v1. Their shifted Type-II theorem accepts separable `alpha_m beta_n` and a nonzero root frequency modulo a large prime. The H4 shifted-product radicand matches its geometry, but the physical coefficient is nonseparable and the zero-frequency square-class channel is outside its hypotheses.

**Classification:** `literature near-match / misses linked zero mode`.

### 5.3 Blomer--Pascadi

Primary source checked directly: arXiv:2607.24311v1. Theorem 1.1 is for ordinary Kloosterman sums at arbitrary moduli. It is not a printed theorem for the quadratic-character-twisted Salié/root kernel, and the on-shell square-class main would require separate centering even in a Salié analogue.

**Classification:** `literature / no literal kernel attachment`.

---

## 6. Relation to the frozen theta and reflection coordinates

Frozen G728 proves that the exact square-discriminant root activates the exceptional unary-theta channel rather than a generic half-integral cuspidal remainder. Frozen G780 proves that the physical root is generically oriented: both `z` and `-z` are legal only on the `a=k=g=h=1` face. Frozen G729 rewrites the physical two-Liouville sign as a weighted autocorrelation of one fixed-target reflection sequence.

G781 supplies the missing local arithmetic bridge among these descriptions:

- the zero Salié frequency is the coherent square-class projector `K=1`;
- nonzero Salié frequencies are sums over the algebraic square-root branches;
- one of those branches is exactly the legal physical root `t`;
- the physical orientation prevents generic `+z/-z` cancellation;
- therefore the theta coefficient carries the original linked physical covariance.

So the Salié, theta and reflection formulations are not three independent sources of cancellation. On the physical square locus they are three representations of the same surviving hard channel.

**Classification:** `proved structural synthesis from frozen inputs + new local lemma`.

---

## 7. Diagnostic checker

`outputs/G781/checker.py` is diagnostic only. It reports

```text
prime_on_shell_root_formula=PASS 18375
prime_zero_mode_collapse=PASS 3234
odd_squarefree_zero_mode_collapse=PASS 4536
quadratic_character_square_class_gram=PASS 129
checks=PASS (diagnostic only)
```

The proofs above are exact and do not depend on the finite checks.

---

## 8. Claim ledger

| Claim | G781 status |
|---|---|
| G727 legal root lattice and prime Salié kernel | **frozen/hash-validated input** |
| physical locus satisfies `A=-z^2` | **exact certified input** |
| prime on-shell kernel formula (781.3) | **new proved_lemma** |
| one nonzero-frequency root phase is exactly the physical lattice point `t` | **new proved_lemma** |
| prime good zero mode equals `1` | **new proved_lemma** |
| odd squarefree good zero mode equals `1` | **new proved_lemma** |
| quadratic-character large sieve gives independent H4 cancellation on this locus | **NO; square-class Gram collapses** |
| Heath-Brown 1995 theorem applies in its optimal squarefree-input form to `A=-z^2` | **NO** |
| Baier 2026 removes the coherent H4 root mode | **NO; theorem retains a nonoscillatory term and has coefficient/interface mismatch** |
| Shparlinski--Xiao 2026 controls the physical linked zero mode | **NO; nonzero frequency + separable weights + prime modulus** |
| Blomer--Pascadi 2026 directly controls G727 Salié kernels | **NO; ordinary Kloosterman theorem** |
| opposite Salié root is generically another physical state | **NO; frozen G780 orientation lemma** |
| Salié averaging alone supplies a fixed negative log for complete H4 | **NO** |
| complete linked physical coefficient has a fixed-log estimate | **OPEN** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 9. Provenance

Project/frozen inputs:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
cdaa2f70cbfa3ff58c4f62c96d36c61422d4c77b94da08bab3865a8cfbc0cf73  tasks/G781.md
4bf36a931dcb4b8b6f7579bfc1f749a8f815386bf70ae12c108ffe9cf2bcdf60  outputs/G727/RESULT.md
fbe31969e3acf5f119b13d040cf19304efe314225312d748a7309736854a7eec  outputs/G728/RESULT.md
61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370  outputs/G729/RESULT.md
6f7591d3bc152e12a28cab769496471ab4d630b76e09652dcdf333bd0574de54  outputs/G780/RESULT.md
```

Primary sources read directly:

```text
33f15853cad9933955197e1f4ad5a25e204a4c4377a87d36e7e3835d2cd93e68  outputs/G781/sources/heath_brown_realchar_1995.pdf
340f0ccf9953f413eef741ff5eb2c7ffbc2ce55cc2e7d21a3adb4e088a2f7312  outputs/G781/sources/baier_2601.15448v4.pdf
58023fda80a440f1b3c8d332b452e5bf401bc4a583ef89fe1eba7248e606bdfd  outputs/G781/sources/baier_2605.01635v3.pdf
6bab12aac2a001debd50ff638c526bc46cd778e06dcd4b64edd0279d56475c3e  outputs/G727/sources/shparlinski_xiao_2601.10113.pdf
d2e5b377f427390e55b8b24917bc9712c220f037bfec295ccae882d1a6c76f5a  outputs/G727/sources/blomer_pascadi_2607.24311.pdf
```

No corrected/withdrawn result is used positively. No target averaging is introduced. No Lean/lake was used. No push was performed. All G781 writes are confined to `outputs/G781`.

## Parent-facing conclusion

G781 shows that the aggregate-Salié idea encounters a structural obstruction before any delicate exponent arithmetic.

On the exact H4 discriminant support the radicand is a negative square. The normalized zero Salié kernel is then exactly `1` on every good prime and, more generally, every good odd squarefree modulus. The nonzero Salié kernel is simply a Fourier sum over the algebraic square-root branches, one of which is the original legal physical root. Consequently quadratic-character large-sieve orthogonality collapses into one square class, and generic Salié cancellation only concerns a complement after the coherent root/theta channel has been removed.

The best current modular-root theorems are close to that complement, but none estimates the full oriented linked H4 coefficient. The hard term is therefore not “lack of a strong enough Weil bound”; it is the physical square-class/theta coefficient itself, equivalently the surviving two-Liouville/reflection covariance.

\[
\boxed{\textbf{No fixed-log G781 closure. H4 remains OPEN. Goldbach remains OPEN.}}
\]
