# G833 RESULT — exact physical-root branch centering after the G781 on-shell collapse

Date: 2026-09-01 (+08:00)

## Executive verdict

\[
\boxed{\textbf{NEW EXACT PHYSICAL-BRANCH CENTERING / ZERO MODE CARRIED / REMAINDER REDUCES TO A FOURIER COEFFICIENT / NO H4 LOG CLOSURE.}}
\]

G833 starts from hostile-certified Route368 and frozen/hash-valid G780/G781.  Its purpose is to compute the coherent unary-theta/on-shell square-class coefficient with the **actual physical Liouville/localizer weight**, subtract that coherent part exactly where possible, and determine whether a theorem for the remainder is now available.

The main conclusion is an exact sharpening of G781.

On the certified primitive H4 packet set

\[
P=akgh,\qquad H=2P,\qquad C_-=c_2-Ps,
\]

\[
\Delta=C_-^2-4PM=z^2,
\qquad z=z_0+Ht,
\qquad M=XY'.
\tag{833.1}
\]

For a legal signed root define the **actual physical signed coefficient**

\[
\boxed{
C_{\rm phys}(\omega,z)
:=\lambda(M)\lambda(M+c_2s)\,
\mathbf 1_{\rm legal}(z)\,
W_{\rm phys}(\omega,z),
}
\tag{833.2}
\]

where `W_phys` is the inherited punctured-\(\tau\) Fourier-overlap/localizer weight together with the one-count, squarefree/target-sieve, \(\kappa\)/orientation/root-number and outer-state factors.  No positive norm is taken in (833.2).

The coherent physical theta coefficient for one outer state is therefore

\[
\boxed{
\Theta_{\rm phys}(\omega)
=\lambda(M)\lambda(M+c_2s)
\sum_{z^2=\Delta}
\mathbf 1_{\rm legal}(z)W_{\rm phys}(\omega,z).
}
\tag{833.3}
\]

Frozen G780 proves that away from the exceptional face \(a=k=g=h=1\), at most one signed root is legal, so generically

\[
\boxed{
\Theta_{\rm phys}(\omega)=C_{\rm phys}(\omega,z_{\rm phys}).
}
\tag{833.4}
\]

The all-one face is retained as the explicit sum of the two legal signed-root coefficients if both occur.  Thus the physical theta coefficient is not a naked root count and not a universal scalar: it carries the complete signed H4 coefficient.

Now use the frozen G781 prime-coprime on-shell kernel.  For an odd prime \(q\) with

\[
(q,Hz)=1,
\tag{833.5}
\]

define

\[
\mathcal K_{q,\nu}(-z^2;H,z_0)
=\frac1q\sum_{b\bmod q}^{*}e_q(-bz^2)
\sum_{r\bmod q}e_q\!\left(b(z_0+Hr)^2+\nu r\right).
\tag{833.6}
\]

G781 gives

\[
\mathcal K_{q,\nu}
=e_q(\nu t)+e_q(\nu t^-)-\mathbf 1_{q\mid\nu},
\tag{833.7}
\]

where

\[
\boxed{
t^-\equiv -t-2z_0\overline H\pmod q.
}
\tag{833.8}
\]

The first phase in (833.7) is exactly the original physical root branch.  G833 therefore defines the **physical-root projector**

\[
\boxed{
\mathcal P^{\rm phys}_{q,\nu}(\omega,z):=e_q(\nu t).
}
\tag{833.9}
\]

and the exactly centered kernel

\[
\boxed{
\mathcal K^{\perp\rm phys}_{q,\nu}
:=\mathcal K_{q,\nu}-\mathcal P^{\rm phys}_{q,\nu}.
}
\tag{833.10}
\]

Then, with no estimate and no discarded mode,

\[
\boxed{
\mathcal K^{\perp\rm phys}_{q,\nu}
=
\begin{cases}
0,&\nu\equiv0\pmod q,\\
 e_q(\nu t^-),&\nu\not\equiv0\pmod q.
\end{cases}}
\tag{833.11}
\]

In particular the mandatory G781 zero mode is carried exactly:

\[
\boxed{
\mathcal K_{q,0}=1,
\qquad
\mathcal P^{\rm phys}_{q,0}=1,
\qquad
\mathcal K^{\perp\rm phys}_{q,0}=0.
}
\tag{833.12}
\]

Thus a **zero-mode-only subtraction is not the correct exact centering**: at every nonzero dual frequency the uncentered Salié kernel still contains the same physical branch \(e_q(\nu t)\).  The exact local finite-field analogue of theta-centering is to subtract the whole coherent physical-root branch (833.9), not merely the scalar \(\nu=0\) term.

Multiplying by the physical coefficient gives the coherent contribution

\[
\boxed{
C_{\rm phys}(\omega,z)e_q(\nu t).
}
\tag{833.13}
\]

At \(\nu=0\) this is literally \(C_{\rm phys}(\omega,z)\).  Summed over legal signed roots it is exactly the coefficient (833.3).  Hence the G781 statement “zero mode = 1” and the G780 statement “theta carries the physical coefficient” are the same local arithmetic fact in two normalizations.

The decisive new point is what happens after Fourier completion.  For any coefficient array \(B:\mathbb Z/q\mathbb Z\to\mathbb C\), use the convention

\[
\widehat B(\nu)=\frac1q\sum_{r\bmod q}B(r)e_q(-\nu r).
\tag{833.14}
\]

Discrete Fourier inversion gives the exact identities

\[
\boxed{
\sum_{\nu\bmod q}\widehat B(\nu)\mathcal P^{\rm phys}_{q,\nu}
=B(t),
}
\tag{833.15}
\]

and

\[
\boxed{
\sum_{\nu\bmod q}\widehat B(\nu)\mathcal K^{\perp\rm phys}_{q,\nu}
=B(t^-)-\widehat B(0).
}
\tag{833.16}
\]

Equation (833.15) is the exact obstruction to treating the subtraction as a free counterterm.  Once the dual-frequency coefficient is the Fourier transform of the physical root-lattice weight, the coherent branch reconstructs the **original local physical value**.  Subtracting it from the transformed expression merely moves that value into an explicit main term.  Restoring the main term restores the original H4 signed covariance.

This produces the following exact G833 no-go.

> **Physical-branch centering theorem.**  On every good prime on-shell state, the completed Salié kernel splits exactly into the physical root projector plus a centered opposite-root kernel.  The centered kernel has zero dual frequency identically removed, but the subtracted projector Fourier-inverts to the original physical local summand.  Therefore exact branch centering can simplify the remainder but cannot by itself produce a bound for the original H4 packet.

There is also a sharp description of the remainder.  From (833.8), for \(\nu\neq0\),

\[
\boxed{
\mathcal K^{\perp\rm phys}_{q,\nu}
=e_q\!\left(-2\nu z_0\overline H\right)e_q(-\nu t).
}
\tag{833.17}
\]

So after the coherent branch has been removed, the good-prime nonzero-frequency remainder is **not an unexplained Salié object at all**: it is an ordinary additive Fourier character of the physical lattice variable, up to a fixed phase.  For coefficients \(a_t\),

\[
\boxed{
\sum_t a_t\mathcal K^{\perp\rm phys}_{q,\nu}
=e_q\!\left(-2\nu z_0\overline H\right)
\sum_t a_t e_q(-\nu t).
}
\tag{833.18}
\]

Hence any saving in the centered remainder is exactly a theorem about additive Fourier decay of the **linked physical coefficient array**.  A coefficient-blind Salié/Weil estimate has no reserve left here.  Parseval is exact and positive,

\[
\sum_{\nu\bmod q}
\left|\sum_{t\bmod q}a_t e_q(-\nu t)\right|^2
=q\sum_{t\bmod q}|a_t|^2,
\tag{833.19}
\]

so a positive Fourier large sieve returns the physical energy unless one proves extra arithmetic cancellation in the actual \(a_t\).  In H4 those coefficients retain \(\lambda(M)\lambda(M+c_2s)W_{\rm phys}\) and the one-count chronology; they are not arbitrary separable weights to which an existing modular-root theorem can simply be attached.

Frozen G780's orientation lemma remains important here but must not be overused.  It says the opposite **exact signed discriminant root** is generically not another legal physical tuple for the same \((g,h,k,s,M)\).  This prevents interpreting (833.17) as a second physical-root cancellation.  It does **not** justify deleting the Fourier residue class \(t^-\) inside a pre-delta completed coefficient array: periodization and off-shell candidate states may still occupy that residue.  No such deletion is claimed in G833.

### Theorem search for the remainder

Two primary-source facts were rechecked directly.

1. **Louvel, Corollary 1.2.**  For fixed root indices, after the square/theta main term is isolated, the first moment of the modular-root sum has an \(O_{m,\ell,\varepsilon}(X^{3/4+\varepsilon})\) remainder.  The paper explicitly attributes the square main term to the exceptional weight-\(1/2\) spectrum.  This is a genuine fixed-index post-theta power saving.
2. **Qihang Sun, Theorem 1.3.**  The same-sign half-integral Kloosterman average is written as an explicit exceptional spectral contribution plus a uniform error; the exceptional parameters are retained rather than silently discarded.  This confirms that modern Kuznetsov technology controls a theta-orthogonal remainder once the exceptional part has been separated in a theorem-facing transform.

These results do not prove the physical G833 remainder estimate.  The mismatch is now especially transparent:

- Route368 has no independent free root/Kuznetsov modulus family;
- the exact Heath-Brown delta transform contains all moduli, including bad factors of \(H\) and \(z\), while (833.11) is the clean good-prime local identity;
- the moving H4 coefficient is linked and nonseparable;
- after exact physical-branch centering, the nonzero good-prime remainder is the additive Fourier transform (833.18), so one still needs Fourier decay of the actual two-Liouville/localizer coefficient;
- the subtracted main branch is exactly the original physical value by (833.15).

Therefore G833 proves no estimate of the required form

\[
\boxed{
\mathcal H_{d,e}\ll
\frac{Y^2}{d^2eK}(\log N)^{-\delta}
}
\tag{833.20}
\]

for any fixed \(\delta>0\).

What G833 does provide is a sharper successor theorem than “prove a stronger Salié large sieve”:

> **Linked Fourier-theta covariance theorem.**  After exact physical-root branch subtraction, prove fixed-log decay for the additive Fourier coefficients of the genuine H4 array \(\lambda(M)\lambda(M+c_2s)W_{\rm phys}\), uniformly across the physical moving \((g,h,k,s,M)\) family and the full delta-modulus decomposition, while separately estimating the restored physical-root/theta main term.  The zero mode must remain explicit throughout.

The first half is a theorem about physical Fourier decay, not generic Salié cancellation.  The second half is precisely the oriented theta/two-Liouville covariance already isolated by G780/G781.

Accordingly,

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen inputs and exact physical coefficient

Inputs used positively:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- Route368, SHA-256 `4040c408aead0fc5fd4fca96931f0104bc49982da4f8708699b4c2a0a899e105`;
- frozen G780 RESULT, actual SHA-256 `6f7591d3bc152e12a28cab769496471ab4d630b76e09652dcdf333bd0574de54`, matching its `RESULT.sha256`;
- frozen G781 RESULT, actual SHA-256 `0e25f6c2862ab2b9732bf2bcc0d54576f2c0762915451630f471e3ca0e66eb41`, matching its `RESULT.sha256`.

G780 supplies the exact physical theta amplitude and the orientation lemma.  G781 supplies the exact on-shell Salié kernel collapse and the mandatory good-modulus zero mode \(\mathcal K_{q,0}=1\).  G833 never replaces the actual coefficient by `1` in an analytic conclusion.

The coefficient (833.2) is understood as the pullback of the certified physical kernel, including the punctured-\(\tau\) overlap

\[
W_t\overline{W_{t+r}}
\int_{I_\tau}\widehat F_{m_t}(\tau)
\overline{\widehat F_{m_{t+r}}(\tau)}
 e^{i\tau(\zeta_t-\zeta_{t+r})}\,d\tau,
\tag{833.21}
\]

with all endpoint and one-count selectors retained.

**Classification:** hostile-certified/frozen input plus exact coefficient bookkeeping.

---

## 2. Exact branch-centering lemma

For good prime \(q\), G781's direct Ramanujan-sum evaluation gives

\[
\mathcal K_{q,\nu}
=\sum_{r:(z_0+Hr)^2\equiv z^2\,(q)}e_q(\nu r)
-\mathbf1_{q\mid\nu}.
\]

Since \((q,Hz)=1\), the two roots are

\[
r_+=t,
\qquad
r_-=t^-=-t-2z_0\overline H.
\]

Subtracting \(e_q(\nu t)\) proves (833.11).  At \(\nu=0\), the two root contributions and the Ramanujan correction are `2-1=1`; after subtracting the physical branch the result is `1-1=0`.  Thus the zero mode is not discarded or assumed negligible; it is explicitly absorbed into the physical projector.

**Classification:** `new proved_lemma`.

---

## 3. Fourier inversion shows why the counterterm is tautological

Let \(B\) be any function on \(\mathbb Z/q\mathbb Z\) and define (833.14).  Fourier inversion immediately gives

\[
B(t)=\sum_{\nu}\widehat B(\nu)e_q(\nu t),
\]

which is (833.15).  Using (833.11),

\[
\sum_\nu \widehat B(\nu)\mathcal K^{\perp\rm phys}_{q,\nu}
=\sum_{\nu\ne0}\widehat B(\nu)e_q(\nu t^-)
=B(t^-)-\widehat B(0),
\]

which proves (833.16).

Thus the “counterterm” represented by the physical branch is mathematically exact but analytically non-free: it is the evaluation functional at the original physical root.  This is stronger than merely observing that \(\mathcal K_{q,0}=1\).

**Classification:** `new proved_lemma`.

---

## 4. Centered remainder is ordinary Fourier, not hidden Salié cancellation

Equation (833.8) gives (833.17).  Therefore after branch subtraction the nonzero-frequency kernel has absolute value exactly `1` and is an affine-reflected additive character in \(t\).

Consequences:

1. no pointwise power of \(q\) is available from the centered kernel itself;
2. any average over \(t\) is exactly a Fourier coefficient of the physical coefficient array;
3. any coefficient-blind positive \(L^2\) treatment is governed by Parseval (833.19) and cannot manufacture a saving over the corresponding energy;
4. a useful theorem must exploit the arithmetic structure of the physical linked coefficients before positivity.

This also connects the G781 Salié picture to frozen G729's reflection picture: after the coherent root is removed, the surviving prime-good local kernel is literally an affine reflection in the root lattice followed by additive Fourier transform.

**Classification:** `new exact reduction / coefficient-blind no-go`.

---

## 5. Exceptional all-one face and bad moduli

G780 proves that both signed exact roots can be legal only on

\[
a=k=g=h=1.
\]

G833 does not delete this face.  The physical theta coefficient there is the sum of both signed-root amplitudes as in (833.3), and branch centering may be applied separately to each signed physical root in the one-to-one signed-\(z\) parametrization.

The clean identity (833.11) is stated only for odd prime \(q\) with \((q,Hz)=1\).  Frozen G781 additionally proves \(\mathcal K_{q,0}=1\) for every odd squarefree \(q\) with \((q,Hz)=1\), but the full nonzero-frequency branch anatomy for composite and bad-gcd moduli contains additional divisor strata.  Heath-Brown's exact delta identity contains those moduli and they cannot be thrown away in a positive H4 claim.

Thus no full all-modulus theta-centered transform is claimed here.

---

## 6. Primary-source remainder audit

### Louvel

Primary TeX `SalieSums.tex` was read directly (SHA-256 `ef93ce1d375e7f7ea3765f2717b8c30a0a1e4d44d8e15327c06a57c023f7b2ce`).  Corollary 1.2 states a fixed-parameter first moment

\[
\sum_{c\le X}S(m,\ell;c)
=C(m,\ell)X+O_{m,\ell,\varepsilon}(X^{3/4+\varepsilon}),
\]

and the surrounding introduction identifies the exceptional eigenvalue \(3/16\) as the source of the coherent half-integral-weight main spectrum.  The current arXiv primary page was checked on 2026-09-01 and gives no withdrawal notice.  G833 uses this only as a **fixed-index comparison**: it proves that a genuinely theta-centered auxiliary modulus problem can have a power-saving remainder.

### Sun

The cached primary PDF of Qihang Sun, arXiv `2309.05233`, was read directly.  Theorem 1.3 writes the same-sign half-integral Kloosterman average as explicit exceptional spectral terms plus a uniform error; the paper's discussion of eigenvalues in \([3/16,1/4)\) confirms that the exceptional contribution is retained.  The current arXiv primary page was checked on 2026-09-01 and gives no withdrawal notice.  Again, this is a theorem-interface comparison, not a direct H4 application.

No external theorem is asserted to estimate the actual physical coefficient (833.2).

---

## 7. Diagnostic computation

`outputs/G833/CHECKER.py` checks the exact finite identities for small good primes.  It verifies direct evaluation of (833.6), the branch split (833.7), exact centering (833.11), and the Fourier inversion identities (833.15)--(833.16).

Observed output:

```text
prime_kernel_and_centered_branch_checks=38636
fourier_inversion_branch_centering=PASS
checks=PASS (diagnostic only)
```

The finite computation is diagnostic only; Sections 2--4 are exact algebraic proofs.

---

## 8. Claim ledger

| Claim | G833 status |
|---|---|
| Route368 square-discriminant coordinate | **hostile-certified input** |
| G780 physical theta coefficient/orientation lemma | **frozen/hash-valid input** |
| G781 on-shell prime kernel and good zero mode `=1` | **frozen/hash-valid input** |
| physical theta coefficient is (833.3), with actual Liouville/localizer weight | **exact reconstruction** |
| generic coefficient is one oriented signed-root amplitude | **frozen G780 consequence** |
| full physical root branch is `e_q(nu t)` | **new exact identification** |
| subtracting only `nu=0` fully centers the kernel | **NO** |
| subtracting the full physical branch gives (833.11) | **new proved_lemma** |
| mandatory zero mode is carried and becomes exactly zero only after branch subtraction | **new proved_lemma** |
| subtracted branch Fourier-inverts to original physical value | **new proved_lemma** |
| branch subtraction is a free H4 counterterm | **REFUTED / tautological relocation** |
| centered good-prime nonzero remainder is an ordinary additive Fourier character | **new proved_lemma** |
| coefficient-blind Salié/Weil bound yields a new saving after centering | **NO** |
| fixed-index theta-centered auxiliary remainder has a power saving | **primary literature comparison** |
| current literature gives a fixed-log theorem for the full linked physical centered remainder | **NO / OPEN** |
| restored physical theta main term has a fixed-log estimate | **OPEN** |
| complete H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 9. Parent-facing conclusion

G833 identifies the exact centering operation suggested by G780/G781.

On a good prime modulus, the on-shell Salié kernel is the sum of two algebraic root phases minus the Ramanujan zero-frequency correction.  One root phase is the original physical lattice point.  Subtracting **that entire branch** gives an exactly zero-centered kernel: the zero mode vanishes and every nonzero mode is just the affine-reflected additive character of the opposite algebraic branch.

This is a real simplification, but it does not solve H4.  The removed branch is multiplied by the actual coefficient \(\lambda(M)\lambda(M+c_2s)W_{\rm phys}\), and Fourier inversion reconstructs the original physical local summand exactly.  Therefore the subtraction is a bookkeeping projector, not a new cancellation source.  The remainder is now seen to demand ordinary additive Fourier decay of the same linked physical coefficient, while the restored main branch is the oriented theta/two-Liouville covariance already isolated by G780/G781.

So the next theorem should no longer be phrased as a stronger generic Salié large sieve.  It should be a **linked physical Fourier-theta covariance theorem**, with the zero mode explicit and the subtracted physical branch separately estimated.

\[
\boxed{\textbf{No fixed-log G833 closure. H4 remains OPEN. Goldbach remains OPEN.}}
\]
