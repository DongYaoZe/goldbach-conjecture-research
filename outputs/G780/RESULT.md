# G780 RESULT — theta centering exposes an oriented physical main term; no H4 log gain

Date: 2026-09-01
Durable child: `goldbach-g780-260901`
Logical session: `s_32f9812165584b6be67daf3b`

## Executive verdict

\[
\boxed{\textbf{NEW EXACT ORIENTATION LEMMA + EXPLICIT THETA COUNTERTERM INTERFACE / NO PHYSICAL FIXED-LOG CLOSURE.}}
\]

G780 starts from hostile-certified Route368 and frozen/hash-validated G728 and keeps the actual physical H4 coefficient rather than the naked square selector. The main conclusion is sharper than G728's statement that no certified `z\leftrightarrow-z` antisymmetry was known.

On the certified primitive H4 packet, put

\[
P=akgh,\qquad C_-=c_2-Ps,\qquad M=XY',
\]

so that

\[
kgX^2+(Ps-c_2)X+ahM=0,
\]

\[
\boxed{\Delta=C_-^2-4PM=z^2,\qquad z=kgX-ahY'.}
\tag{780.1}
\]

The exact physical H4 root coefficient has the form

\[
\boxed{
\lambda(M)\lambda(M+c_2s)\,
\mathbf 1_{\rm legal}(z)\,
W_{\rm phys}(g,h,k,s,M,z),
}
\tag{780.2}
\]

where `W_phys` is not a free bounded weight. It is the pullback of the certified physical punctured-`tau` Fourier-overlap/localizer kernel, together with the inherited one-count, target-sieve, kappa/orientation/root-number and outer-sign factors. In the pre-factor-switch coordinates its nontrivial overlap piece is of the certified form

\[
W_t\overline{W_{t+r}}
\int_{I_\tau}
\widehat F_{m_t}(\tau)
\overline{\widehat F_{m_{t+r}}(\tau)}
 e^{i\tau(\zeta_t-\zeta_{t+r})}\,d\tau,
\tag{780.3}
\]

with every endpoint selector retained. No positive norm is taken in forming (780.2).

The new exact fact is:

> **G780 orientation lemma.** On the certified primitive support, if both discriminant signs `z` and `-z` reconstruct legal physical tuples for the same fixed `(g,h,k,s,M)`, then
> \[
> \boxed{a=k=g=h=1.}
> \tag{780.4}
> \]
> In particular every nondegenerate state has at most one legal signed square root. The case `z=0` is also confined to the same `a=k=g=h=1` face.

Thus the physical one-count structure does not create a generic `+z/-z` cancellation. It usually chooses an **oriented unary-theta root**.

For one state `omega=(g,h,k,s,M,\ldots)`, extend the physical root coefficient by zero away from legal roots and write

\[
A_\omega(z):=\mathbf 1_{\rm legal}(z)W_{\rm phys}(\omega,z).
\tag{780.5}
\]

If `Delta=z_0^2>0`, the exact arithmetic coefficient carried by the unary-theta square channel is

\[
\boxed{
\mathcal T_\omega
=
\lambda(M)\lambda(M+c_2s)
\bigl(A_\omega(z_0)+A_\omega(-z_0)\bigr).
}
\tag{780.6}
\]

For `Delta=0`, the bracket is interpreted as the single `A_\omega(0)` term. Formula (780.6) is the transform-independent arithmetic theta amplitude: the scalar automorphic normalization depends on which auxiliary Kuznetsov/root-modulus transform is chosen, but the physical coefficient multiplying the exceptional square channel is fixed by (780.6).

By (780.4), on every nondegenerate physical state this simplifies to

\[
\boxed{
\mathcal T_\omega
=
\lambda(M)\lambda(M+c_2s)
W_{\rm phys}(\omega,z_{\rm phys}).
}
\tag{780.7}
\]

There is therefore no root-pair sign gain to harvest. The theta channel carries the full surviving physical coefficient.

Louvel's primary normalization makes the same statement quantitative for a fixed auxiliary root mode. For

\[
\mathcal R_\ell(m;c)
=
\sum_{x\bmod c\atop x^2\equiv m\,(c)}
 e(2\ell x/c),
\]

his Corollary 1.2 gives, for fixed `m,ell`,

\[
\sum_{c\le C}\mathcal R_\ell(m;c)
=C(m,\ell)C+O_{m,\ell,\varepsilon}(C^{3/4+\varepsilon}),
\tag{780.8}
\]

and for a positive square `m` the theta main coefficient is nonzero; in particular

\[
\boxed{C(m,1)=\frac{8}{\pi^2}.}
\tag{780.9}
\]

Consequently, if one freezes one physical outer state and the basic root mode `ell=1` in exactly this auxiliary normalization, its exceptional contribution is

\[
\boxed{
\frac{8}{\pi^2}C\,
\lambda(M)\lambda(M+c_2s)
A_{\omega,\theta},
}
\tag{780.10}
\]

where `A_{omega,theta}` is the relevant physical theta coefficient (equal to (780.7) on a nondegenerate one-root state). This is a comparison statement for a fixed theorem-facing modulus average; Route368 itself has no free independent `c`-average.

There is an exact formal centering:

\[
\boxed{
\mathcal H_{d,e}
=
\mathcal M_{\theta,d,e}
+
\mathcal H^{\perp\theta}_{d,e},
\qquad
\mathcal H^{\perp\theta}_{d,e}:=\mathcal H_{d,e}-\mathcal M_{\theta,d,e},
}
\tag{780.11}
\]

where `M_theta` is the complete exceptional projection, including every unary-theta variant forced by the physical level, root residue class, kappa/root-number data and localizers. This is a legitimate bookkeeping identity **only if the removed main term is retained as a separate term**.

What G780 rules out is the hoped-for free signed compensation. There is no certified identity of the form

\[
\mathcal M_{\theta,d,e}+\mathcal D_{\rm phys}=0
\tag{780.12}
\]

with an already-present physical diagonal/counterterm `D_phys`. Nor does root parity provide one. For a nondegenerate state `-z` is not another legal physical state at all; on the exceptional `a=k=g=h=1` face the two-Liouville factor is still unchanged under the root switch, and no inherited kappa/root-number/localizer law contributes a forced minus sign.

Thus subtracting `M_theta` by hand merely relocates the original difficulty. Restoring the subtraction requires estimating

\[
\boxed{
\sum_{\omega}
\lambda(M)\lambda(M+c_2s)
A_{\omega,\theta},
}
\tag{780.13}
\]

which is precisely a theta-weighted version of the hard signed H4 two-Liouville covariance.

There is nevertheless a useful **local spectral positive statement**. In Louvel's fixed-parameter first moment, after subtracting the explicit square theta main one has, for example at `ell=1`,

\[
\sum_{c\le C}
\left(\mathcal R_1(m;c)-\frac8{\pi^2}\right)
=O_{m,\varepsilon}(C^{3/4+\varepsilon})
\qquad(m>0\text{ a square}).
\tag{780.14}
\]

So once the theta term is genuinely removed in a **fixed-index auxiliary modulus problem**, the remaining spectrum has much more than a fixed logarithmic saving.

That does **not** prove the required physical H4 estimate. The attachment fails at the aggregate level for three independent reasons already visible in the certified packet:

1. Route368 contains no free independent Kuznetsov/root modulus average; a transform creating one must itself be exact and sign-preserving.
2. The physical indices, root residue/level data and `W_phys` move with `(g,h,k,s,M)`; Louvel's remainder in (780.8) has constants depending on the fixed indices and is not a uniform theorem for this moving H4 family.
3. The full exceptional projector is larger than one naked theta vector. G728's primary-source audit shows that congruence restrictions produce theta functions with characteristics/twists, and current strong Kuznetsov estimates control the cusp/continuous complement only after all exceptional `3/16` pieces have been isolated. They do not estimate (780.13).

Therefore G780 obtains **no certified fixed negative power of `log N`** for the actual physical `C+E` remainder after a complete exact H4 transform, because such a theorem-facing transform with the moving coefficient has not yet been established. The fixed-parameter Louvel power saving is evidence that the post-theta spectrum is not the conceptual bottleneck; the bottleneck is the signed physical theta coefficient and the exact uniform attachment.

The sharp successor is now more specific than G728's generic theta-centered relative trace:

> **Oriented-theta H4 covariance theorem.** Build an exact signed transform of the Route368 packet whose exceptional part is the complete characteristic-theta projection of (780.6), and prove for some fixed `delta>0`
> \[
> |\mathcal M_{\theta,d,e}|
> +|\mathcal C_{d,e}|
> +|\mathcal E_{d,e}|
> \ll
> \mathfrak S_{d,e}(\log N)^{-\delta},
> \qquad
> \mathfrak S_{d,e}\asymp\frac{Y^2}{d^2eK},
> \tag{780.15}
> \]
> with the physical `lambda(M)lambda(M+c_2s)`, one-count and root-number/localizer coefficient kept unsquared until each component is legitimately estimated.

The new orientation lemma says that the theta theorem cannot be weakened to an antisymmetric `z/-z` cancellation lemma: except on the all-one face, there is only one legal orientation.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Exact physical packet

Route368 certifies the quadratic discriminant coordinate

\[
kgX^2+(Ps-c_2)X+ahM=0,
\qquad
P=akgh,
\qquad
M=XY',
\]

with

\[
C_-=c_2-Ps=kgX+ahY',
\qquad
z=kgX-ahY'.
\]

Hence

\[
C_-+z=2kgX,
\qquad
C_--z=2ahY'.
\tag{780.16}
\]

Frozen G728 records the exact physical root packet as

\[
\sum_{\Omega_{\rm quad}(d,e)}
\lambda(M)\lambda(M+c_2s)
\sum_{z^2=\Delta\atop z\ {m legal}}
W_{\rm phys}(g,h,k,s,M,z).
\tag{780.17}
\]

G780 does not replace `W_phys` by `1` in any analytic conclusion. The only place a unit weight is used is the finite diagnostic for exact root legality, where it is explicitly non-analytic.

The physical weight is inherited from the pre-factor-switch tau-Plancherel packet. It contains the overlap (780.3) and all exact squarefree, target-sieve, target-coprime, support, one-count, kappa/orientation/root-number and outer state factors.

**Classification:** hostile-certified input + exact pullback identification.

---

## 2. New signed-root orientation lemma

The certified primitive support supplies

\[
(a,k)=1,
\qquad
(a,g)=1,
\qquad
(k,h)=1,
\qquad
(g,h)=1,
\]

hence

\[
\boxed{(kg,ah)=1.}
\tag{780.18}
\]

G715's certified converse repair gives

\[
\boxed{(X,ah)=1.}
\tag{780.19}
\]

The shifted endpoint version gives the symmetric fact

\[
\boxed{(Y',kg)=1.}
\tag{780.20}
\]

Indeed `(k,n')=1` with `n'=hY'` gives `(k,Y')=1`, while shifted same-endpoint coprimality `(E',n')=1` with `E'=gX'` gives `(g,Y')=1`.

For the physical root `z`, reconstruction is

\[
X=\frac{C_-+z}{2kg},
\qquad
Y'=\frac{C_--z}{2ah}.
\tag{780.21}
\]

If the opposite sign `-z` is also integral for the same fixed `(g,h,k,s,M)`, its reconstructed variables are

\[
X_- =\frac{C_--z}{2kg}=\frac{ahY'}{kg},
\qquad
Y'_- =\frac{C_-+z}{2ah}=\frac{kgX}{ah}.
\tag{780.22}
\]

The first integrality forces `kg|ahY'`. By (780.18) this gives `kg|Y'`, and by (780.20) therefore `kg=1`. Similarly the second integrality forces `ah|X`; (780.19) gives `ah=1`. Positivity of the integer factors implies

\[
a=h=1,
\qquad
k=g=1.
\]

This proves (780.4). If `z=0`, (780.21) itself gives `kgX=ahY'`, and the same divisibility argument again forces the all-one face.

So the generic physical root is not a `±` pair. The one-count/root-integrality selectors choose an orientation before any spectral estimate is used.

**Classification:** `new proved_lemma`.

---

## 3. Finite orientation diagnostic

`outputs/G780/CHECKER.py` enumerates small exact primitive/squarefree endpoint packets with the inherited gcd conditions and tests reconstruction of the opposite discriminant sign.

Output:

```text
physical_cases=17935
opposite_root_integral=193
opposite_root_legal=193
counterexamples_to_only_akgh1=0
orientation_lemma_diagnostic=PASS
```

Every simultaneously legal opposite-root example in the finite sample lies on `a=k=g=h=1`, exactly as the proof predicts. The finite enumeration is diagnostic only; (780.4) is proved algebraically above.

---

## 4. Exact theta arithmetic coefficient

The classical unary theta series is

\[
\theta(\tau)=\sum_{z\in\mathbb Z}e(z^2\tau),
\]

so its `Delta`-th Fourier coefficient is the signed-root count of `z^2=Delta`. With a physical root weight the relevant square-supported distribution is

\[
\sum_{z^2=\Delta}A_\omega(z).
\]

Because the Liouville factor in (780.2) depends on `(M,s)` and not on the sign of `z`, it factors outside the root sum. This gives (780.6) exactly.

The root switch therefore cannot turn

\[
\lambda(M)\lambda(M+c_2s)
\]

into its negative. On the generic physical support there is not even a second legal root on which such a sign could act.

Congruence restrictions do not remove the conclusion. As G728 verifies from Louvel's explicit basis, restricting a square root to residue classes replaces the naked theta vector by theta functions with characteristics/twists; it does not project automatically to the cuspidal complement.

**Classification:** `proved interface consequence` from Route368/G728 plus the new orientation lemma.

---

## 5. Primary-source normalization: the basic theta main term

Primary source read directly: Benoit Louvel, *The first moment of Salié sums*, arXiv:1107.5282v2, cached primary TeX SHA-256

`ef93ce1d375e7f7ea3765f2717b8c30a0a1e4d44d8e15327c06a57c023f7b2ce`.

Louvel defines the same modular square-root Fourier sum and relates it exactly to Salié sums. His Corollary 1.2 gives (780.8). For square `m`, the main coefficient is nonzero; in the basic `ell=1` normalization it is (780.9). The paper identifies the source of this term with the exceptional eigenvalue `3/16` and constructs an explicit unary-theta basis for the weight-`1/2` modular-form space.

Thus, after freezing a physical outer coefficient, the basic theta counterterm is not mysterious: it is the scalar `(8/pi^2)C` times that coefficient. What is hard is summing those physical coefficients over the H4 family.

No claim is made that one universal scalar `(8/pi^2)` is the complete physical exceptional projector at every moving level. The complete projector includes all characteristic/twisted theta vectors selected by the exact physical congruence data.

**Classification:** `literature` for Louvel; exact coefficient attachment for a frozen outer state.

---

## 6. Why root-parity centering fails

A tempting definition is

\[
A_\omega^{\rm odd}(z)
=\frac{A_\omega(z)-A_\omega(-z)}2.
\]

But the physical square-root sum extracts the even combination

\[
A_\omega(z_0)+A_\omega(-z_0),
\]

not the odd one. More seriously, on a nondegenerate state one of these two terms is absent because the corresponding root is not physical. Replacing the missing term by an artificial copy changes the one-count problem.

On the exceptional all-one face, the physical Liouville sign is still invariant under `z->-z`, and no inherited exact law says

\[
W_{\rm phys}(-z)=-W_{\rm phys}(z).
\]

Therefore no exact antisymmetric counterterm is available.

**Classification:** `proved no-go for the proposed parity identity`; this is not a no-go theorem for all future theta compensation mechanisms.

---

## 7. The only exact centering currently available

Once a concrete sign-preserving spectral transform has been chosen, let `P_theta` denote the complete exceptional projection. Then

\[
\mathcal M_\theta=P_\theta\mathcal H,
\qquad
\mathcal H^{\perp\theta}=(1-P_\theta)\mathcal H
\]

is exact. This is the mathematically correct theta-centered decomposition.

It is not a proof step by itself. The original quantity is recovered only after `M_theta` is added back. By (780.6)--(780.7), that term retains the unsquared physical two-Liouville sign and the actual physical kernel.

Hence a useful counterterm requires one of two genuinely new inputs:

- a physical identity producing an already-present term exactly equal to `-M_theta`; or
- a signed estimate for `M_theta` itself.

G780 finds neither. The new orientation lemma makes clear why the simplest candidate, root-pair cancellation, cannot provide the first option.

---

## 8. Cusp/continuous remainder test

For Louvel's literal fixed-parameter auxiliary modulus problem, subtracting the square theta main leaves the `C^{3/4+eps}` remainder (780.14), a power gain relative to the linear main term.

This answers the local spectral question positively: **after exact theta subtraction, the fixed-index remainder is small**.

The physical H4 question is different. To deduce

\[
\mathcal H^{\perp\theta}_{d,e}
\ll
\mathfrak S_{d,e}(\log N)^{-\delta}
\]

one needs an exact sign-preserving transform with uniform control over the moving physical indices, levels, root characteristics and linked `W_phys`. Route368 does not supply an independent modulus family, and Louvel's fixed-index error is not uniform in the needed H4 parameters. Frozen G728 further records that current strong half-integral Kuznetsov technology must first subtract all exceptional terms and still requires a theorem-facing transform.

Therefore:

- fixed-index auxiliary spectral remainder: **power saving available**;
- actual complete H4 cusp/continuous remainder after a legal physical transform: **no fixed-log theorem proved**;
- theta main term: **still hard and carries the full signed covariance**.

This distinction is essential. It prevents a true theorem about a frozen Salié first moment from being misreported as a theorem about the moving fixed-target H4 packet.

---

## 9. Claim ledger

| Claim | G780 status |
|---|---|
| Route368 square-discriminant coordinate | **hostile-certified input** |
| G728 unary-theta obstruction | **frozen/hash-validated input** |
| actual physical coefficient is `lambda(M)lambda(M+c2s) W_phys` with all selectors | **certified reconstruction** |
| `(Y',kg)=1` on physical support | **proved from shifted inherited coprimalities** |
| both `z` and `-z` legal implies `a=k=g=h=1` | **new proved_lemma** |
| `z=0` outside all-one face | **NO; proved impossible on certified primitive support** |
| generic physical root is oriented/one-sided | **proved consequence** |
| theta arithmetic coefficient is (780.6) | **proved interface identity** |
| generic theta coefficient reduces to one physical signed root (780.7) | **proved consequence** |
| Louvel fixed-index square first moment has linear theta main | **primary literature** |
| basic `ell=1` coefficient is `8/pi^2` | **primary literature** |
| fixed-index post-theta remainder gains a power | **primary literature** |
| root-parity gives a physical theta cancellation | **REFUTED generically** |
| complete theta projection may simply be discarded | **NO** |
| an already-existing physical counterterm cancels theta | **not found / OPEN** |
| current work proves fixed-log bound for physical `M_theta` | **NO / OPEN** |
| current work proves fixed-log bound for complete moving H4 cusp+continuous part | **NO / OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 10. Provenance

Exact frozen/project inputs:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G780.md` — SHA-256 `8511117c79809e1a6e9a261a9e5347d7aff01917e77ed49a1eea2ebfa91fbb61`;
- Route368 — SHA-256 `4040c408aead0fc5fd4fca96931f0104bc49982da4f8708699b4c2a0a899e105`;
- frozen G728 RESULT — SHA-256 `fbe31969e3acf5f119b13d040cf19304efe314225312d748a7309736854a7eec`;
- frozen hostile G715 RESULT — SHA-256 `4d88f10bf5e6268e0f63c38baa7d038935fbc772b26ad41493af535121ee1f9f`;
- frozen G685 explicit same-endpoint gcd anatomy — SHA-256 `b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963`;
- certified G647 physical Fourier-overlap reconstruction — SHA-256 `0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b`.

Primary source used positively:

- Benoit Louvel, *The first moment of Salié sums*, primary TeX cached under G728, SHA-256 `ef93ce1d375e7f7ea3765f2717b8c30a0a1e4d44d8e15327c06a57c023f7b2ce`.

A frozen G727 result was read as post-analysis comparison evidence only (SHA-256 `4bf36a931dcb4b8b6f7579bfc1f749a8f815386bf70ae12c108ffe9cf2bcdf60`); no G780 proved claim depends on it.

No target averaging is introduced into the H4 claim. Louvel's modulus average is explicitly classified as an auxiliary fixed-parameter comparison. No Lean/lake was used. No push was performed.

## Parent-facing conclusion

G780 resolves the most immediate question left by G728: the physical one-count/root selectors do **not** secretly make the unary-theta channel antisymmetric. In fact they do nearly the opposite. Except on the degenerate `a=k=g=h=1` face, the two algebraic square roots cannot both be physical; the H4 packet chooses one oriented root. The theta main therefore carries the full physical coefficient `lambda(M)lambda(M+c2s)W_phys` rather than a `+/-` pair with a potential sign cancellation.

A theta-centered decomposition is exact and useful as bookkeeping, and Louvel shows that after subtracting the exceptional theta main a fixed-index auxiliary modulus average has a genuine power-saving remainder. But the removed main term is the same hard signed H4 covariance, and no exact physical counterterm cancels it. The moving physical levels/indices/kernel also prevent the fixed-index remainder theorem from being promoted to a complete H4 fixed-log estimate.

The next spectral task should therefore target the **oriented characteristic-theta coefficient itself**, not another attempt to pair `z` with `-z`.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]


