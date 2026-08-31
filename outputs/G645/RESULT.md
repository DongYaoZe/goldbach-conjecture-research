# G645 RESULT — exact proportional-Gram extraction exists at zero algebraic log cost, but no nontrivial positive pre-Cauchy projector can remove it

Date: 2026-08-31

Durable child: `goldbach-g645-260831`

Logical session: `s_0a641584671bad76e005415d`

## Verdict

**STRUCTURAL POSITIVE + PRE-CAUCHY PROJECTOR NO-GO. U1 equality remains OPEN. Goldbach remains OPEN.**

G645 constructs the complete proportional `k=0` object exactly, with no enumeration loss and with every physical one-count/smooth/prescribed-window weight retained. The correct coordinate is the exact rational slope

\[
\rho(h,r,p):=\frac{h}{rp}.
\]

For a fixed hard prime modulus `n`, aggregate the actual joint physical coefficient

\[
\alpha_n(h,r,p)=c_h\mu(r)w_n(h,r,p)
\]

by exact slope:

\[
A_n(\rho):=\sum_{\rho(h,r,p)=\rho}\alpha_n(h,r,p).
\]

Then the **entire proportional zero-shift Gram** is exactly

\[
\boxed{\mathfrak G_n=\sum_\rho |A_n(\rho)|^2.}
\tag{645.1}
\]

Expanding (645.1) recovers every Route253 reduced-ratio face exactly once:

\[
p_1=p_2=p,
\qquad
h_1=\sigma ad,
\quad h_2=\sigma bd,
\qquad
r_1=as,
\quad r_2=bs,
\quad (a,b)=1.
\tag{645.2}
\]

Thus there **is** an exact all-at-once proportional-Gram extraction. It does not require triangle summation over `(a,b)` and therefore has **zero additional fixed logarithmic cost as an algebraic identity**.

However, this does **not** supply the Route292 hypothesis. G645 proves a stronger obstruction:

> Any linear operation inserted before the positive character norm/Cauchy step whose resulting positive quadratic form deletes every exact-ratio diagonal must annihilate the entire character packet. More generally, any positive-semidefinite kernel with zero diagonal on every ratio coordinate is identically zero.

Therefore there is no nontrivial positive physical projector that removes the whole proportional Gram while retaining the nonzero-shift information, at zero log cost or at any finite fixed-log cost.

The exact quadratic subtraction

\[
\mathfrak E_n^{\circ}
-
\left(1-\frac1{n-1}\right)\mathfrak G_n
\tag{645.3}
\]

is legal algebra and costs no logarithm, but it is an **indefinite dispersion form**, not a positive energy. It cannot replace the positive Cauchy norm without a new theorem or an independent compensating term already present in the original linear identity.

Consequently:

1. Route292's `J=4` branch remains **conditional and not actionable**: the required exact full proportional pre-Cauchy projector does not exist in the positive-norm architecture.
2. The obstruction is not a finite logarithmic norm such as `L`, `L^2`, etc.; there is **no finite projector-loss exponent** that fixes positivity while retaining unit-scale off-diagonal information.
3. Under the still-candidate Route292 budget `B_eq=6`, if one gives up zero-shift compensation entirely and simply bounds the complete proportional Gram positively, the generic prescribed-window threshold is
   \[
   \boxed{J_{\min}=8,}
   \]
   with `J=7` exactly at the `N/L` boundary.
4. If some separate legal mechanism supplies **literal-diagonal compensation only**, the existing conditional Route292 threshold `J_min=7` remains unchanged.
5. A genuinely new route to `J=4` must provide an **indefinite dispersion cancellation theorem or a pre-existing linear compensation identity**, not a positive projector.

No target average is used anywhere.

---

## 1. Exact physical character packet

On the hostile-certified Route253 equality packet, for fixed prime `n~P`, write

\[
T_n(\chi)
=
\sum_{h,r,p}
\alpha_n(h,r,p)
\chi(h)\overline{\chi(rp)},
\tag{1.1}
\]

where

\[
\alpha_n(h,r,p)=c_h\mu(r)w_n(h,r,p).
\tag{1.2}
\]

The joint weight `w_n` is deliberately not factorized. It contains all inherited:

- prescribed residual-window one-count selectors;
- smooth/localizer weights;
- gcd and numerator restrictions;
- fixed adversarial `N` dependence;
- any normalized root-number or physical phase already present at this stage.

All reciprocal variables are units modulo the prime `n` on the maintained critical packet.

Define the exact rational slope

\[
\rho(x)=\rho(h,r,p)=\frac{h}{rp}\in\mathbb Q^\times.
\tag{1.3}
\]

For a character modulo `n`, `\chi(\rho)` means the well-defined quotient character value on its numerator and denominator. Grouping (1.1) by exact rational slope gives

\[
\boxed{
T_n(\chi)=\sum_{\rho}A_n(\rho)\chi(\rho),
\qquad
A_n(\rho)=\sum_{x:\rho(x)=\rho}\alpha_n(x).
}
\tag{1.4}
\]

This is only a regrouping of the actual physical one-count sum. No coefficient is replaced by an arbitrary model sequence.

**Classification:** `proved_lemma`.

---

## 2. Exact proportional Gram is the rational-slope diagonal

Character orthogonality gives

\[
\frac1{n-1}\sum_{\chi\bmod n}|T_n(\chi)|^2
=
\sum_{\rho,\rho'}
A_n(\rho)\overline{A_n(\rho')}
\mathbf 1_{\rho\equiv\rho'\ (n)}.
\tag{2.1}
\]

In original coordinates, the congruence is

\[
h_1r_2p_2\equiv h_2r_1p_1\pmod n,
\]

so each congruent pair has

\[
h_1r_2p_2-h_2r_1p_1=kn.
\tag{2.2}
\]

The exact zero shift is

\[
k=0
\iff
\frac{h_1}{r_1p_1}=\frac{h_2}{r_2p_2}
\iff
\rho_1=\rho_2
\quad\text{in }\mathbb Q.
\tag{2.3}
\]

Therefore the entire zero-shift contribution before principal subtraction is exactly

\[
\boxed{\mathfrak G_n=\sum_\rho |A_n(\rho)|^2.}
\tag{2.4}
\]

This is positive by construction. It includes the literal diagonal and every nonliteral proportional swap/permutation face.

**Classification:** `proved_lemma`.

---

## 3. Exact reduced-ratio `(a,b)` expansion with one-count weights intact

Route253/G575 proves that every legal `k=0` pair has

\[
p_1=p_2=p
\tag{3.1}
\]

and, because `h_1,h_2` have the same sign, unique coordinates

\[
h_1=\sigma ad,
\qquad
h_2=\sigma bd,
\qquad
r_1=as,
\qquad
r_2=bs,
\qquad
(a,b)=1,
\tag{3.2}
\]

with `\sigma\in\{\pm1\}`.

The uniqueness is elementary:

\[
d=(|h_1|,|h_2|),
\quad
a=|h_1|/d,
\quad b=|h_2|/d,
\quad s=r_1/a=r_2/b.
\]

Hence (2.4) expands exactly as

\[
\boxed{
\begin{aligned}
\mathfrak G_n
={}&
\sum_{p,\sigma}
\sum_{(a,b)=1}
\sum_{d,s}^{\rm legal}
 c_{\sigma ad}\overline{c_{\sigma bd}}
 \mu(as)\mu(bs)\\
&\qquad\times
 w_n(\sigma ad,as,p)
 \overline{w_n(\sigma bd,bs,p)}.
\end{aligned}}
\tag{3.3}
\]

Every physical selector remains inside `w_n`. In particular, prescribed residual-window membership is imposed on the actual residuals `as` and `bs`; there is no replacement by an unrestricted `Omega(r)=J` condition.

On the legal squarefree proportional support,

\[
\mu(as)\mu(bs)=\mu(a)\mu(b),
\tag{3.4}
\]

because the common `\mu(s)^2` is squared away. For the exact prescribed `J`-prime residual family, `\mu(r_i)=(-1)^J` is constant and the residual product sign on the Gram is `+1`.

The important bookkeeping point is that (3.3) is an **identity**, not an estimate. Leaving it grouped as (2.4) or (3.3) introduces no sum over dyadic ratio classes and no extra fixed logarithm.

**Classification:** `proved_lemma`.

---

## 4. Exact principal-centered compensation/dispersion identity

After removing the principal character,

\[
\mathfrak E_n^\circ
:=
\frac1{n-1}
\sum_{\chi\ne\chi_0}|T_n(\chi)|^2
\tag{4.1}
\]

satisfies

\[
\mathfrak E_n^\circ
=
\sum_{\rho,\rho'}
A_n(\rho)\overline{A_n(\rho')}
\left(
\mathbf 1_{\rho\equiv\rho'\ (n)}
-
\frac1{n-1}
\right).
\tag{4.2}
\]

Separating the exact rational diagonal gives

\[
\boxed{
\mathfrak E_n^\circ
=
\left(1-\frac1{n-1}\right)\mathfrak G_n
+
\mathfrak D_n,
}
\tag{4.3}
\]

where

\[
\boxed{
\mathfrak D_n
=
\sum_{\rho\ne\rho'}
A_n(\rho)\overline{A_n(\rho')}
\left(
\mathbf 1_{\rho\equiv\rho'\ (n)}
-
\frac1{n-1}
\right).
}
\tag{4.4}
\]

Equation (4.3) is the requested exact **compensation/dispersion identity**. It removes the whole Route253 proportional Gram in one operation and has no fixed-log normalization loss.

But `\mathfrak D_n` is not positive. For example, if two nonzero ratio amplitudes are supported on distinct residue classes modulo `n`, their cross part in (4.4) is negative when the phases are aligned. Thus (4.4) is not a replacement positive energy.

**Classification:** exact algebraic identity; `B_proj,algebraic=0`.

---

## 5. Positive-projector no-go

This is the decisive G645 lemma.

Let `\Theta_n` be the finite set of exact rational slopes present on the physical cell. Suppose a linear pre-Cauchy operation leads to a positive quadratic norm on the ratio amplitudes,

\[
Q(A)=\langle K A,A\rangle,
\qquad K\succeq0.
\tag{5.1}
\]

To remove **every** proportional zero-shift face coefficientwise, its ratio-diagonal must vanish:

\[
K_{\rho\rho}=0
\qquad(\rho\in\Theta_n).
\tag{5.2}
\]

For a positive-semidefinite matrix,

\[
|K_{\rho\rho'}|^2
\le
K_{\rho\rho}K_{\rho'\rho'}.
\tag{5.3}
\]

Combining (5.2) and (5.3) gives

\[
K_{\rho\rho'}=0
\quad\text{for every }\rho,\rho',
\]

hence

\[
\boxed{K=0.}
\tag{5.4}
\]

So no nonzero positive quadratic projector can erase the exact-ratio diagonal while retaining any off-diagonal covariance.

### Equivalent physical-coordinate formulation

Let

\[
C:\ell^2(\mathcal X_n)\to\mathbb C^{\Theta_n},
\qquad
(C\alpha)_\rho=A_n(\rho),
\tag{5.5}
\]

be exact ratio aggregation. If a physical linear projector `P` is required to make the complete proportional Gram vanish for every input,

\[
\|CP\alpha\|_2^2=0
\qquad\text{for every }\alpha,
\tag{5.6}
\]

then

\[
CP=0.
\tag{5.7}
\]

But the transformed character packet is exactly

\[
T_{P\alpha}(\chi)
=
\sum_\rho(CP\alpha)_\rho\chi(\rho)=0.
\tag{5.8}
\]

Thus an exact physical projector that eliminates the whole proportional Gram also eliminates the whole character packet, including all nonzero-shift information.

**Classification:** `proved_lemma`.

---

## 6. No finite logarithmic tradeoff

The obstruction is stronger than “the projector costs one logarithm.”

Suppose a positive kernel tries to suppress every ratio diagonal to size at most `\varepsilon` while preserving some off-diagonal coefficient at unit scale. Positivity gives

\[
|K_{\rho\rho'}|
\le
\sqrt{K_{\rho\rho}K_{\rho'\rho'}}
\le\varepsilon.
\tag{6.1}
\]

So any positive operation that saves `L^{-c}` on the zero-shift diagonal automatically saves at least the same amount on the off-diagonal coefficient. Rescaling to restore the off-diagonal to unit size restores the diagonal as well.

Therefore there is no finite exponent `b` for which a positive projector can be described as

\[
\text{“full exact zero-shift removal at cost }L^b\text{ while keeping the live off-diagonal.”}
\]

The safe classification is

\[
\boxed{B_{proj,+}=\infty\text{ / not defined for exact positive removal}.}
\tag{6.2}
\]

This is a structural impossibility statement, not an asymptotic lower bound on some unrelated algorithm.

---

## 7. Why the zero-log algebraic subtraction cannot be fed into Cauchy

From (4.3),

\[
\mathfrak E_n^\circ
=
\left(1-\frac1{n-1}\right)\mathfrak G_n+\mathfrak D_n,
\qquad
\mathfrak G_n\ge0.
\tag{7.1}
\]

The Route253 energy-to-linear step requires a positive quantity under a square root. Replacing `\mathfrak E_n^\circ` by `\mathfrak D_n` is invalid because `\mathfrak D_n` can be negative.

Taking absolute values does not help:

\[
\mathfrak E_n^\circ
\le
\left(1-\frac1{n-1}\right)\mathfrak G_n
+|\mathfrak D_n|,
\tag{7.2}
\]

which restores exactly the Gram one wanted to remove.

A one-ratio packet makes the point sharp: then `\mathfrak D_n=0` but

\[
\mathfrak E_n^\circ
=
\left(1-\frac1{n-1}\right)|A_n(\rho)|^2>0.
\]

Thus an exact quadratic compensation is useful only if a **separate physical identity already contains the opposite Gram term**, or if one proves a genuinely indefinite dispersion estimate before positive Cauchy. Neither is supplied by Routes253/291/292.

**Classification:** `proved no-go for the requested positive insertion`.

---

## 8. What a legal future compensation must look like

G645 narrows the missing interface substantially. A successful `J=4` implementation cannot be another positive character projector. It must instead supply one of the following:

1. an exact **linear** identity in the original U1 packet whose expansion already contains a compensating `-\mathfrak G_n` term before Cauchy;
2. an **indefinite dispersion theorem** controlling the signed form `\mathfrak D_n` together with the physical linear quantity, without replacing it by a positive norm that reinstates `\mathfrak G_n`;
3. a different architecture in which the proportional ratio fibers are absent from the physical linear packet before the character second moment is formed.

A formal subtraction of (3.3) after squaring is not enough.

---

## 9. Numerical threshold update under candidate Route292 `B_eq=6`

This section is **conditional on the candidate numerical budget**

\[
B_{eq}=6.
\tag{9.1}
\]

G645 does not promote Route292's source-normalization status.

### Full proportional Gram somehow removed

Route291's nonzero prescribed-`J` energy is

\[
Q_0P L^{-2J-2+o(1)}.
\]

With a hypothetical additional energy projector loss `b`, the restored linear exponent is

\[
\frac{B_{eq}+b-2J-2}{2}.
\]

To beat `N/L`, one needs

\[
\boxed{J>\frac{B_{eq}+b}{2}.}
\tag{9.2}
\]

For `b=0`, `B_eq=6`, this is the familiar conditional `J_min=4`. G645 proves that no nontrivial positive exact projector realizes any finite `b`, including `b=0`.

### Only literal diagonal compensated

For generic `J>=3`, Route291's one-window proportional face has raw energy

\[
Q_0P L^{-J-2+o(1)}.
\]

With `B_eq=6`, `J=6` gives exactly `N/L`, and

\[
\boxed{J_{\min}^{literal}=7}
\tag{9.3}
\]

provided some separate legal literal-diagonal compensation is granted.

### No zero-shift compensation at all

The largest zero-shift face is then the literal diagonal `D=\varnothing`, whose Route291 scale is

\[
Q_0P L^{-J-1+o(1)}.
\tag{9.4}
\]

After `B_eq=6`, the linear bound is

\[
|\mathcal U_{J,0}|
\ll
N L^{(5-J)/2+o(1)}.
\tag{9.5}
\]

Hence

\[
J=7\Longrightarrow N L^{-1+o(1)}
\]

is only the boundary, while

\[
\boxed{J_{\min}^{no\ zero\ compensation}=8.}
\tag{9.6}
\]

This is the strongest clean numerical fallback produced by G645 under candidate `B_eq=6` if the physical argument stays entirely positive after the second moment.

All three thresholds concern **prescribed-window one-count residual families**, not unrestricted `\Omega(r)=J`.

---

## 10. Finite diagnostic

`outputs/G645/checker.py` verifies, on a finite toy packet:

- 14,400 exact checks of `k=0` iff rational slopes agree;
- 144 reduced-ratio coordinate reconstructions in the matching-giant-prime/same-sign subfamily;
- exact equality between the rational-fiber Gram and the direct `k=0` pair expansion;
- candidate-`B_eq=6` boundary arithmetic:
  - full hypothetical centering: `J=3` boundary, `J=4` strict;
  - literal-only: `J=6` boundary, `J=7` strict;
  - no zero-shift compensation: `J=7` boundary, `J=8` strict.

Finite checking is diagnostic only; the proofs above are exact algebra.

---

## 11. Claim classification

| Claim | G645 status |
|---|---|
| rational-slope fiber regrouping preserves all physical weights | **proved_lemma** |
| full proportional `k=0` Gram equals `sum_rho |A_n(rho)|^2` | **proved_lemma** |
| reduced `(a,b,d,s,p,sigma)` expansion is unique and complete | **proved_lemma / Route253-compatible** |
| exact Gram extraction requires a ratio-family logarithmic triangle | **FALSE** |
| exact algebraic Gram subtraction fixed-log cost | **0** |
| algebraic subtraction is a positive energy | **FALSE** |
| nontrivial positive exact full proportional projector exists | **REFUTED** |
| finite fixed-log positive projector loss can repair the no-go | **REFUTED in this architecture** |
| Route292 `J=4` is now actionable | **NO** |
| Route292 `J=4` threshold arithmetic under exact legal centering | **unchanged, conditional** |
| literal-only `J=7` | **conditional on separate legal literal compensation** |
| no-zero-compensation threshold under candidate `B_eq=6` | **`J=8`, conditional on the candidate budget** |
| whole U1 equality nucleus | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 12. Provenance

Project inputs read directly:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G645.md` — `d99391efd2d7cacfb9bb92165039adccec0022a79bf5fc0e204ff10b4bb3cdfb`;
- Route253 — `43e2a30fb44228aff8979aff6e4cc87e8f4a06928d5aa394546b524bb478c089`;
- Route291 — `d6eba859159655b9aef5df38c9c175a18a751f3367aa1fc9422dc906f17a18e2`;
- candidate Route292 — `efc43790891cc55ee24e9d1cd6dfe8b5069bb073d5de152e6feb74e1b16398de`;
- G575 RESULT — `9b6fdc073149784138ba6c4bd7b173e239b06dba3daa07d27285d1ddbc524b43`;
- G617 RESULT — `a061116e23e39b0c2f503a5c8eac560945c699330886778cfb87ba484731d2d8`;
- G626 RESULT — `6fcc9c12bb7ef734405e40097e0abb3f3edaef0efd7b4b7f7819c96f89bfc1a8`;
- G627 RESULT — `278742a69084f84e9f34b7de24b989984e7a37dcf126bb11a13e4b1643060471`;
- G605 RESULT — `840f54149a65fbdf4064b6088cfe3ed57f58aee4168fa3312c88bec74440b1a7`.

No external theorem is used positively in the new G645 lemmas, so no new primary-source theorem import is required. The result rests on hostile-certified project geometry, elementary character orthogonality, exact rational arithmetic, and elementary positive-semidefinite linear algebra.

No target averaging. No Lean/lake. No push.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
