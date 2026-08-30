# G419 RESULT — the M1 two-tiny-prime fiber needs a genuine short-frequency three-factor theorem

Date: 2026-08-30  
Durable child: `goldbach-g419-260830`  
Logical session: `s_954f6b98df33563307c7806e`

## Verdict

**Negative certificate with a sharper constructive theorem target. Goldbach remains OPEN.**

Starting from G407's hostile M1 fiber

\[
u=p\,t_1t_2,
\]

I find no published theorem among the audited Fouvry--Shparlinski, Baker, Irving, Bettin--Chandee, Wright, Bourgain--Garaev, or Shparlinski interfaces that produces a new fixed-power M1 deletion or weakens G407's cap

\[
\gamma<\frac72-6\beta.
\]

The negative result is stronger than the earlier statement “every FS two-block partition can fail.” Three new exact facts are obtained.

1. **Arbitrary fixed higher Cayley moments do not help.** Irving's `k=2` higher-moment window is *exactly* the old FS split window, and every `k\ge3` window is empty throughout M1.
2. **Even the stronger explicit general-modulus Bourgain--Garaev bilinear moment theorem is quantitatively too weak after the Route125 frequency normalization.** Optimizing over every possible continuous two-block grouping and all moment choices gives a best q-saving
   \[
   \delta_{BG,\max}(\beta)=\frac\beta2-\frac16,
   \]
   while the Route125 family requires
   \[
   \delta_{\rm req}=2\beta-1.
   \]
   The fixed q-exponent deficit is
   \[
   \boxed{
   \delta_{\rm req}-\delta_{BG,\max}
   =\frac{9\beta-5}{6}
   \in\left(\frac1{42},\frac1{24}\right).
   }
   \]
3. **The explicit hostile three-prime fiber has no hidden `kappa` sign oscillation:** because it is squarefree with three primes,
   \[
   \boxed{\kappa(pt_1t_2)=(\mu*\mu)(pt_1t_2)=-8.}
   \]
   Thus the missing mechanism must extract cancellation from the reciprocal phase / short-frequency geometry itself, not merely from signs of `kappa`.

The most useful output is an exact weaker-than-diagonal theorem target. After Cauchy in the smaller tiny factor, it suffices to prove a short-frequency three-factor energy estimate

\[
\boxed{
\mathcal E_3
\ll N^{\,1+\beta-\sigma_2-2\delta}
}
\]

for some fixed `\delta>0`, where `T_2=N^{\sigma_2}` is the smaller tiny-prime length. Complete-frequency Parseval gives only

\[
\mathcal E_3
\ll N^{o(1)}
\left(
N^{1+\beta}
+N^{1/2+2\beta-\sigma_2}
\right),
\]

so the two missing factors are exactly

\[
\boxed{T_2=N^{\sigma_2}\quad\text{and}\quad H=N^{\beta-1/2}.}
\]

On G407's hostile face `\sigma_2\le\beta-1/2+o(1)`, hence a theorem recovering roughly one short-frequency factor `H` beyond complete Parseval would already suffice. This is substantially weaker than demanding fully diagonal product-residue energy.

---

## 1. Exact unequal three-factor M1 polytope

Let

\[
Q=N^{1/2},\qquad M=N^\beta,\qquad
H=\frac MQ=N^{\beta-1/2},
\]

and define

\[
a=3\beta-\frac32,\qquad
m_-=2-3\beta,\qquad
m_+=4\beta-2,\qquad
b=\frac32-2\beta.
\]

The M1 strip is

\[
\boxed{\frac47<\beta<\frac7{12}.}
\]

The middle prime scale satisfies

\[
\boxed{m_-\le\tau\le m_+},
\qquad P=N^\tau.
\]

Writing the residual as `r=t_1t_2` with

\[
T_i=N^{\sigma_i},
\]

the exact three-factor support polytope is

\[
\boxed{
\begin{aligned}
\mathcal P_{M1}=\{(\beta,\tau,\sigma_1,\sigma_2):\;&
4/7<\beta<7/12,\\
&m_-\le\tau\le m_+,\\
&\sigma_1,\sigma_2>0,\\
&\sigma_1+\sigma_2=\beta-\tau,\\
&\sigma_1,\sigma_2\le a\}.
\end{aligned}}
\]

G407's robust hostile face is

\[
\boxed{
\sigma_1=a-\varepsilon,\qquad
\sigma_2=b-\tau+\varepsilon,
}
\]

for sufficiently small fixed `\varepsilon>0`.

The exact identities

\[
b-m_+=\frac72-6\beta>0,\qquad
b-m_-=\beta-\frac12
\]

show this face exists in every strict M1 cell.

After the already-certified Route125 Poisson and smooth-weight treatment, its primitive nonzero component is schematically

\[
\boxed{
\mathcal T
=\frac1H
\sum_{q\sim Q}\mu(q)
\sum_{1\le |h|\ll H}c_h
\sum_{p\sim P}
\sum_{t_1\sim T_1}
\sum_{t_2\sim T_2}
 c_{p,t_1,t_2}
 e_q\!\left(K_qh\overline{pt_1t_2}\right).
}
\]

The target `N` is fixed; no average over Goldbach targets is introduced.

---

## 2. The hostile coefficient is constant-sign

For a prime `\ell`,

\[
(\mu*\mu)(\ell)=-2.
\]

Since the G407 hostile fiber uses three distinct primes,

\[
\boxed{
\kappa(pt_1t_2)=-8.
}
\]

This has an important consequence for theorem design. The phrase “use the signed `\kappa` structure” is too optimistic on the actual obstruction: on this squarefree three-prime face there is no changing `\kappa` sign to exploit. A successful theorem may still exploit prime support, multiplicative structure and the reciprocal phase, but its gain cannot depend only on cancellation between positive and negative `\kappa` values.

---

## 3. Higher Cayley moments give no extension

Irving's Lemma 2.3 supplies arbitrary fixed reciprocal Cayley moments, and Lemma 3.1 converts them into q-averaged bilinear reciprocal estimates.

Compress the three physical variables into any two blocks of N-exponents

\[
x,\qquad \beta-x.
\]

After restoring the exact Route125 normalization, Irving's two theorem exponents are

\[
\boxed{
I_{1,k}(\beta,x)
=\frac12+\frac\beta2+\frac x2+
\frac{1-2x}{4k},
}
\]

\[
\boxed{
I_{2,k}(\beta,x)
=\frac12+\beta-\frac{x}{2k}.
}
\]

### k=1

\[
I_{1,1}=\frac34+\frac\beta2>1
\]

throughout M1, independently of `x`.

### k=2

The strict saving inequalities are exactly

\[
\boxed{m_+<x<b.}
\]

This is the already-known FS two-block window. Swapping the two blocks gives the complementary old window. Hence `k=2` reproduces rather than enlarges G407's partition geometry.

On the hostile face, the grouping `pt_2|t_1` has

\[
x=\tau+\sigma_2=b+\varepsilon,
\]

and therefore

\[
\boxed{
I_{1,2}(\beta,b+\varepsilon)=1+\frac\varepsilon4.
}
\]

The unperturbed face is exactly critical; the hostile perturbation is strictly outside.

### k>=3

The formal window is

\[
k(2\beta-1)<x<
\frac{2k(1-\beta)-1}{2(k-1)}.
\]

It is nonempty only when

\[
\beta<\frac{2k^2-1}{2k(2k-1)}.
\]

Already for `k=3` this is

\[
\beta<\frac{17}{30}<\frac47,
\]

and the threshold only worsens afterward. Thus

\[
\boxed{\text{all }k\ge3\text{ Cayley-moment windows are empty on M1}.}
\]

This closes the most natural “just take a higher moment” continuation.

---

## 4. Explicit general-modulus Bourgain--Garaev still misses by a fixed power

Bourgain--Garaev's general-modulus Theorem 3 gives a sharper individual bilinear inverse-product estimate with arbitrary bounded coefficients and independent moment choices on the two grouped variables.

If one grouped side has exponent `x`, define its q-relative exponent `\lambda=2x`. For a moment `k`, the loss exponent in their bound is

\[
d_k(\lambda)
=\max\left\{(k-1)\lambda-\frac12,
\frac12-k\lambda\right\}.
\]

For the split `x|\beta-x`, the q-power saving is

\[
\delta_{BG}
=-\frac{d_{k_1}(2x)+d_{k_2}(2\beta-2x)}{2k_1k_2}.
\]

Optimizing over **all continuous splits** and all positive moment choices gives

\[
\boxed{
\delta_{BG,\max}(\beta)=\frac\beta2-\frac16,
}
\]

attained at the ideal split

\[
x=\frac16,\qquad \beta-x,
\]

with moments `(2,1)` (or swapped).

For `k\ge3`, the best envelope is

\[
\delta_k=\frac\beta k-\frac1{2(2k-1)},
\]

and `k=2` dominates it throughout M1.

But the Route125 q/h normalization requires a q-saving of at least

\[
\boxed{
\delta_{\rm req}=\log_Q H=2\beta-1.
}
\]

Indeed the q-by-three-factor mass is

\[
QM=N^{\beta+1/2}=NH,
\]

while the `H` frequency count only cancels the Poisson prefactor `H^{-1}`.

Thus the exact deficit is

\[
\boxed{
\delta_{\rm req}-\delta_{BG,\max}
=\frac{9\beta-5}{6}.
}
\]

In strict M1,

\[
\boxed{
\frac1{42}<
\delta_{\rm req}-\delta_{BG,\max}
<\frac1{24}
}
\]

as a q-exponent. Equivalently the best published general-modulus two-block Bourgain--Garaev architecture misses the final N exponent by between

\[
\boxed{\frac1{84}\quad\text{and}\quad\frac1{48}.}
\]

This calculation is intentionally stronger than testing only the six actual subset partitions of `p,t_1,t_2`: it grants an optimally placed **continuous** regrouping, and still fails.

---

## 5. The closest genuine three-factor theorem is still not attachable

Bourgain--Garaev's prime-modulus Theorem 13 is a genuine unequal multilinear inverse-product estimate. For prime modulus `q`, arbitrary bounded coefficients and intervals `I_1,I_2,I_3`, it gives a power saving when

\[
|I_1||I_2||I_3|>q^{1/2+\varepsilon}.
\]

The M1 hostile triple satisfies this length condition very comfortably because

\[
PT_1T_2=N^\beta=q^{2\beta}.
\]

However it does **not** certify G419:

1. the actual Route125 modulus family contains all squarefree/composite `q\sim Q`; prime q alone does not dominate the signed family;
2. the theorem gives an unspecified `q^{-\delta}` saving, whereas after the Route125 normalization one quantitatively needs
   \[
   \delta>2\beta-1\in(1/7,1/6).
   \]

The Bourgain--Garaev general-modulus paper contains a qualitative multilinear lemma for a number `k=k(\gamma)` of anti-concentrated sets, but it does not state a literal quantitative `k=3` theorem for these three strongly unequal weighted physical factors and the full q-average.

Shparlinski's later multi-prime bounds likewise use a common cutoff in their displayed form and do not give an arbitrary-coefficient unequal three-interval q-average matching this family.

So the literature comes close qualitatively, but there is no source-legal theorem with the needed exact modulus and exponent ledger.

---

## 6. Nested prime theorems remain supercritical

Baker Theorem 2, after fixing and restoring `t_1t_2`, has exponents

\[
E_{B,1}=\beta+\frac{11}{20}-\frac\tau5,
\qquad
E_{B,2}=\beta+\frac12-\frac\tau{12}.
\]

The second term is minimized at `\tau=m_+`, but even there

\[
E_{B,2}
\ge\frac23(\beta+1)>1,
\]

with deficit

\[
\boxed{E_{B,2}-1\ge\frac{2\beta-1}{3}.}
\]

Irving Theorem 1.1 is not even source-legal on a strict M1 middle-prime cell: it requires

\[
P\ge Q^{2/3}\iff \tau\ge\frac13,
\]

whereas

\[
\tau\le m_+=4\beta-2<\frac13
\]

for every `\beta<7/12`.

Irving's fixed-numerator Theorem 1.3 cannot be recovered by fixing `t_1,t_2`, because the effective numerator then contains `\overline{t_1t_2}` modulo q and changes with q.

Therefore no nested Baker/Irving/FS route can avoid paying a polynomial third family using only its published maximum-over-numerator statement. The missing ingredient is exactly a theorem that averages the changing third-factor numerator before positive restoration.

---

## 7. Trilinear Kloosterman fractions and reciprocity do not expose the physical triple

If one compresses

\[
n=pt_1t_2,
\]

Bettin--Chandee sees only the total length `M=N^\beta`. At `Q=N^{1/2}` its Route125 exponents are

\[
E_1=\frac12+\frac{19}{20}\beta,
\qquad
E_2=\frac7{16}+\beta,
\]

both already supercritical in M1.

Additive reciprocity

\[
e_q(Kh\bar n)
=e_n(-Kh\bar q)\,e\!\left(\frac{Kh}{qn}\right)
\]

only swaps the reciprocal orientation. It does not turn the three factors of `n` into independent theorem-facing variables.

Wright Theorem 2.1 allows a fixed factor in the denominator, but fixing one tiny prime as that factor and then restoring its full family is exactly the polynomial loss G419 is forbidden to hide. Wright's theorem does not average the fixed factor.

Direct completion followed by spectral/Kuznetsov methods similarly compresses the physical triple into modulus-dependent full dual arrays; after Cauchy it returns the critical product-residue energy rather than a new three-factor saving.

---

## 8. Exact weaker-than-diagonal missing energy theorem

The most promising reduction is to Cauchy in **one tiny factor before product compression**.

Take `t_2` to be the smaller hostile tiny factor and write

\[
T_2=N^{\sigma_2},
\qquad
X=PT_1=N^{\beta-\sigma_2}.
\]

Define

\[
\boxed{
\mathcal E_3=
\sum_{q\sim Q}
\sum_{1\le |h|\ll H}
\sum_{t_2\sim T_2}
\left|
\sum_{p\sim P}
\sum_{t_1\sim T_1}
 c_{p,t_1}
 e_q\!\left(K_qh\overline{pt_1t_2}\right)
\right|^2.
}
\]

Then global Cauchy gives

\[
\boxed{
|\mathcal T|
\ll
H^{-1}(QHT_2)^{1/2}\mathcal E_3^{1/2}N^{o(1)}.
}
\]

Consequently it is sufficient to prove, for some fixed `\delta>0`,

\[
\boxed{
\mathcal E_3
\ll
N^{1+\beta-\sigma_2-2\delta}.
}
\]

### How far is ordinary Parseval from this?

Completing h modulo q and using product-residue multiplicity for `pt_1` gives

\[
\boxed{
\mathcal E_3
\ll N^{o(1)}
\left(Q^2M+QT_2X^2\right).
}
\]

At the exponent level this is

\[
N^{1+\beta+o(1)}
+
N^{1/2+2\beta-\sigma_2+o(1)}.
\]

The sufficient threshold has exponent

\[
1+\beta-\sigma_2.
\]

Therefore the two exact missing gains are

\[
\boxed{N^{\sigma_2}=T_2}
\]

and

\[
\boxed{N^{\beta-1/2}=H.}
\]

On the hostile face

\[
\sigma_2=b-\tau+\varepsilon
\le\beta-\frac12+\varepsilon.
\]

So a theorem which uses the *actual short h interval* rather than completing it, and recovers approximately one factor `H` beyond complete Parseval, is already strong enough.

This target is deliberately mild compared with a diagonal-energy conjecture. The formal diagonal scale

\[
QHM=N^{2\beta}
\]

lies below the sufficient threshold by

\[
N^{1-\beta-\sigma_2},
\]

a fixed positive power on every strict M1 cell. Thus a future proof may tolerate substantial off-diagonal energy.

---

## 9. Equivalent direct theorem target

An even cleaner future theorem may keep all four averaging variables `(q,h,p,t_1,t_2)` together and prove

\[
\boxed{
\sum_{q\sim Q}
\left|
\sum_{h\sim H}c_h
\sum_{p\sim P,t_1\sim T_1,t_2\sim T_2}
 c_{p,t_1,t_2}
 e_q\!\left(K_qh\overline{pt_1t_2}\right)
\right|
\ll Q M N^{-\delta}.
}
\]

The trivial size before normalization is `QHM`. Hence this asks for precisely one factor

\[
\boxed{H=N^{\beta-1/2}}
\]

of cancellation, plus a fixed margin. Multiplication by the original Poisson factor `H^{-1}` then gives

\[
\frac{QM}{H}N^{-\delta}=Q^2N^{-\delta}=N^{1-\delta}.
\]

This is the cleanest quantitative formulation of the missing unequal three-factor theorem on the explicit G407 obstruction.

---

## 10. Fixed target and nonprimitive descent

The primitive theorem interface is legal pointwise in the fixed even `N`: the q-averaged sources with a maximum over primitive numerator may absorb the actual `K_qh`.

For nonprimitive phases, put

\[
D=(K_qh,q),\qquad q=Dq',\qquad K_qh=Da',
\]

so that exactly

\[
e_q(K_qh\bar u)=e_{q'}(a'\bar u),
\qquad (a',q')=1.
\]

The physical factor lengths and the original `H^{-1}` Poisson prefactor do not change under this algebra. Exact `D`-layers form only a divisor family, as in certified Route156.

But G419's obstruction is already present in the primitive layer. Therefore nonprimitive descent cannot turn any of the failed published interfaces above into a whole-M1 theorem. A future three-factor result must either be stable under this exact descent or be paired with a separate large-D estimate.

---

## 11. Reusable G419 no-go / theorem target

> **G419 three-factor M1 certificate.** In the strict M1 strip `4/7<beta<7/12`, every cell contains a squarefree hostile fiber `u=p t_1t_2` with `m_-<=tau<=m_+`, `sigma_i<=a`, and `kappa(u)=-8`. For the Route125 nonzero family `Q=N^(1/2)`, `H=N^(beta-1/2)`, arbitrary fixed higher Irving Cayley moments do not enlarge the two-block FS polygon: `k=2` reproduces it exactly and all `k>=3` windows are empty. Even Bourgain--Garaev's stronger explicit general-modulus bilinear moment theorem, optimized over all continuous two-block groupings, saves at most `q^(-(beta/2-1/6))`, whereas the Route125 normalization requires `q^{-(2beta-1)}`; the deficit is `(9beta-5)/6` in q-exponent. Prime-only genuine multilinear theorems do not attach to the full composite q family with a sufficient stated quantitative margin. After Cauchy in the smaller tiny factor, it is sufficient to prove the short-frequency energy bound `E3 << N^(1+beta-sigma2-2delta)`. Complete-h Parseval misses this by exactly the factors `T2=N^sigma2` and `H=N^(beta-1/2)`. Hence the next useful theorem is a fixed-target, composite-q-average, strongly unequal **three-factor reciprocal short-frequency estimate** which recovers roughly one `H` beyond complete-frequency Parseval without absolutely restoring any physical factor.

This is a theorem-interface target, not a proof of M1 or Goldbach.

---

## 12. Exact checker / source artifacts

`outputs/G419/checker.py` verifies the rational exponent identities on 462 exact M1 sample cells, including all boundary formulas above.

Current output:

```text
G419 exact rational cells checked: 462
Irving k=2 = old FS window; k>=3 empty in M1: PASS
Best explicit general-modulus BG bilinear saving misses by q^(1/42..1/24): PASS
Hostile three-prime face and short-frequency energy ledger: PASS
```

Child-owned primary PDFs are preserved under `outputs/G419/sources/` with their hashes recorded in `TRACE.md`.

## Classification

| Claim | G419 verdict |
|---|---|
| exact unequal three-factor M1 polytope | **PROVED** |
| hostile squarefree coefficient `kappa=-8` | **PROVED** |
| higher Irving Cayley moments improve G407 split wall | **NO** |
| `k=2` Irving window | **exactly old FS window** |
| all `k>=3` Irving windows in M1 | **EMPTY** |
| optimized general-modulus Bourgain--Garaev bilinear grouping closes M1 | **NO; fixed deficit `(9beta-5)/6` in q-exponent** |
| prime-modulus genuine multilinear BG theorem | **QUALITATIVE NEAR-MISS; not a legal full-q quantitative attachment** |
| Shparlinski equal-cutoff multi-prime theorem | **does not match unequal weighted M1** |
| nested Baker/Irving with third family restored | **NO** |
| BC/Wright after compression | **NO NEW THREE-FACTOR GAIN** |
| complete-h Parseval after one-tiny Cauchy | **misses by exact `T2` and `H` factors** |
| weaker-than-diagonal energy threshold sufficient | **PROVED REDUCTION; OPEN THEOREM TARGET** |
| G407 cap improved | **NO** |
| complete M1 | **OPEN** |
| Goldbach conjecture | **OPEN** |
