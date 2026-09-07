# G983 RESULT — U1 A0 wildcard: exact Poisson–Mellin resonance and primitive rank-one obstruction

Date: 2026-09-01  
Durable child: `goldbach-g983-260901`  
Logical session: `s_60ba86880e5f0dc535e5b3cf`

## Executive verdict

\[
\boxed{\textbf{NEW EXACT POISSON–MELLIN RESONANCE LEMMA + EXPLICIT PRIMITIVE RANK-ONE NO-GO}}
\]

but

\[
\boxed{\textbf{NO FIXED-LOG A0 BOUND IS PROVED.}}
\]

G983 attacks the literal fixed-target Stage-A scalar of frozen G917,

\[
\mathcal A_0(N)
=\sum_{(e,c)\in\mathcal K_N}
\varkappa_E(c)\,\mathcal X_{e,c}(N),
\qquad
\varkappa_E(c)=\mathfrak A_E(c)-1,
\tag{0.1}
\]

where

\[
\mathcal X_{e,c}(N)
=
\sum_j\int
\mathcal C_{j,1}(ea_1;r_1p_1)
\overline{\mathcal C_{j,2}(ea_2;r_2p_2)}
 e\!\left(-\frac{Nec}{r_1r_2p_1p_2}\right)
 d\nu^{\rm phys}_{j,e,c,N},
\tag{0.2}
\]

with the exact shell

\[
a_2r_1p_1-a_1r_2p_2=cn,
\qquad (a_1,a_2)=1,
\tag{0.3}
\]

and the literal Poisson coefficient

\[
\mathcal C(h;q)=\frac Fq\widehat W(hF/q).
\tag{0.4}
\]

The main new observation is that the one-sided physical material family has an **exact universal Mellin main**, and that main survives the primitive-gcd projector with an explicit nonzero constant.

Let `W\in C_c^1((0,\infty))`, use

\[
\widehat W(\xi)=\int_0^\infty W(t)e(-\xi t)\,dt,
\qquad e(x)=e^{2\pi i x},
\]

and define

\[
M_{-1}(W):=\int_0^\infty \frac{W(t)}t\,dt.
\tag{0.5}
\]

Then for every positive integer `e`, every fixed positive integer `d`, and `\lambda\to0^+`,

\[
\boxed{
\lambda\sum_{\substack{a\ge1\\ d\mid a}}
\widehat W(ea\lambda)
=
-\frac{i}{2\pi e d}M_{-1}(W)
+O_W(\lambda).
}
\tag{0.6}
\]

This is exactly the physical scale in (0.4), with `\lambda=F/q\asymp H^{-1}`. In particular the leading one-sided main is **independent of the aspect ratio `F/q`** after the physical Poisson prefactor has been included. Varying the semiprime modulus, the `f`-length, or the normalized cell ratio does not create a new mean-zero factor in this channel.

For the concrete nonnegative `C^{12}` multiplicative dyadic cutoff frozen in G583,

\[
w(x)=\chi(x)-\chi(2x),
\qquad 0\le w\le1,
\qquad \operatorname{supp}w\subset[1/2,2],
\]

one has the exact identity

\[
\boxed{
M_{-1}(w)=\int_0^\infty\frac{w(t)}t\,dt=\log2.
}
\tag{0.7}
\]

Hence its physical one-sided Poisson mean is explicitly

\[
\boxed{
\lambda\sum_{a\ge1}\widehat w(ea\lambda)
=-\frac{i\log2}{2\pi e}+O(\lambda).
}
\tag{0.8}
\]

The full two-sided zero-mean identity of frozen G864 is therefore now resolved at the lowest normalized mode in the sharpest possible way: the positive and negative material directions contain **opposite nonzero Mellin residues**. Their cancellation is global; neither oriented half is small.

Opening the exact primitive projector,

\[
1_{(a_1,a_2)=1}
=\sum_{d\mid a_1,\ d\mid a_2}\mu(d),
\tag{0.9}
\]

gives, for the symmetric basic G583 profile and `\lambda\asymp H^{-1}`,

\[
\boxed{
\lambda^2
\sum_{\substack{a_1,a_2\ge1\\(a_1,a_2)=1}}
\widehat w(ea_1\lambda)
\overline{\widehat w(ea_2\lambda)}
=
\frac{3(\log2)^2}{2\pi^4e^2}
+O\!\left(\lambda\log\frac1\lambda\right).
}
\tag{0.10}
\]

Equivalently, on the project scale `\lambda\asymp H^{-1}` the error is `O((\log H)/H)`. The main constant is strictly positive.

Thus the primitive material gcd does not restore a logarithmic cancellation. It preserves a genuine rank-one resonant channel whose leading coefficient is

\[
\boxed{
\frac1{\zeta(2)}
\left|\frac{-i\log2}{2\pi e}\right|^2
=
\frac{3(\log2)^2}{2\pi^4e^2}.
}
\tag{0.11}
\]

G983 also checks that this is not merely an accidental constant-test phenomenon. Since the G583 cutoff has `C^{12}` regularity, for every integer `0\le m\le10`,

\[
\boxed{
\int_0^\infty x^m\widehat w(ex)\,dx
=
\frac{m!\,i^{-(m+1)}}{(2\pi e)^{m+1}}
\int_0^\infty\frac{w(t)}{t^{m+1}}\,dt
\ne0.
}
\tag{0.12}
\]

All inverse Mellin moments on the right are strictly positive before multiplication by the displayed phase, because `w\ge0` and `w\not\equiv0`. Therefore the first eleven polynomial slow modes of the one-sided Stage-A material operator are not annihilated by the actual Poisson coefficient.

These lemmas sharpen the A0 obstruction substantially, but they do **not** prove that the complete physical scalar (0.1) is bounded below or that G917.A0 is false. The full object still contains:

- the fixed determinant-shell/Archimedean kernel;
- the slow fixed-target phase `e(-Nec/(r_1r_2p_1p_2))`;
- exact residual, hard-prime and one-count states;
- the finite `(e,c,j)` aggregate;
- possible signed/complex cancellation across distinct outer physical states.

The new result is therefore a **sharp theorem-class no-go**, not a counterexample to the desired A0 bound:

> Any post-Stage-A argument which hopes to obtain `L^{-\delta}` merely from the actual Poisson coefficient, its two-sided zero mean, primitive-gcd restoration, smoothness, or a coefficient-blind positive material norm cannot succeed uniformly. The exact physical coefficient contains a nonzero one-sided Mellin block, and the primitive projector leaves an explicit positive rank-one constant rather than a logarithm.

This is independently compatible with the late-frozen G974 result. G974 became frozen/hash-valid only after G983 had already begun its independent analysis. It proves that after the natural U1 normalization

\[
HRG=P,
\qquad R^2G^2=N,
\tag{0.13}
\]

the determinant shell, reciprocal phase and Poisson argument all become fixed compact, unit-scale objects; there is no growing Stage-A spectral parameter. G983 adds the coefficient-specific statement that the lowest normalized material matrix coefficient is not merely allowed to be nonzero: for the concrete physical dyadic profile it is explicitly nonzero, and remains nonzero after primitive-gcd restoration.

Accordingly the most faithful successor theorem is no longer a generic Poisson large sieve or a direct Stage-A spectral bound. One must either:

1. prove a genuinely signed **outer-state cancellation theorem** for the complete physical contraction of these explicit resonant Mellin operators before positivity; or
2. move back before the Stage-A volume/identity-orbit collapse, to the resonant discrete determinant theorem of frozen G919/G974; or
3. prove the stronger pre-Cauchy physical material theorem isolated by frozen G924, which would bypass A0 rather than estimate it after projection.

A minimal A0-only formulation is:

> **G983.M — resonant Mellin-shell covariance theorem.** Retain the literal G917 determinant shell, actual one-count, all bounded `(e,c)` layers and physical local projectors. Replace no physical material coefficient by an arbitrary bounded sequence. Prove for some fixed `\delta>0` that the complete aggregate of the one-sided resonant Archimedean operators
> \[
> \mathcal P_{e,W}[U]
> :=\int_0^\infty\widehat W(ex)U(x,\cdot)\,dx,
> \]
> including in particular the explicit nonzero rank-one component (0.8)--(0.11), satisfies
> \[
> \boxed{
> |\mathcal A_0(N)|
> \ll Q_0P(\log N)^{-4-\delta}
> }
> \]
> by cancellation across the **outer physical determinant/one-count states** before a coefficient-uniform positive norm is taken.

G983 does not prove this theorem.

No new external analytic theorem is used positively. The promoted new statements are elementary Fourier/Mellin identities and exact primitive-projector asymptotics on frozen project geometry. No target averaging, Lean/lake, or push is used.

\[
\boxed{\textbf{A0 remains OPEN. U1 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence gate and chronology

G983 is not STRICT BLIND.

Frozen/hash-valid positive project inputs used:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
61bcce282945e80e02581e3808bbb63861aacd6590d0e9df3111878435631cb0  tasks/G983.md
6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b  outputs/G583/RESULT.md
4d5c8df2df3c075d5d605baad0d9c049ef6354c077aebaa74fba211da971e3f9  outputs/G819/RESULT.md
41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028  outputs/G864/RESULT.md
4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5  outputs/G917/RESULT.md
2fa0624219a34d52103900431b7a78c30800d42eb1822131bf06410bf377b7da  outputs/G919/RESULT.md
acb3adfe2179229c8f45fcd5327e8ae8a42aff401cd8d57a6c6a49208561f3e8  outputs/G924/RESULT.md
```

Chronology matters for the Wave37 siblings.

- At the initial G983 dependency gate, `outputs/G974/RESULT.md` did not yet exist.
- G983 derived the Poisson–Mellin identity and the primitive-rank-one calculation independently.
- During the later gate, G974 had become read-only/hash-valid with SHA-256
  `3e025ea0dfd9508dc4530f0e25ff1b74fca7151eb1ffcecb767673954135430d`.
  It was then admitted as **late-frozen comparison evidence** and agrees with the independent G983 conclusion.
- At the final pre-write gate, G975/G976/G977/G982 had writable `RESULT.md` files without `RESULT.sha256`; G981 had no result. None is used positively by G983.

No external literature theorem is imported positively, so no new correction/withdrawal audit is required.

---

## 2. Exact one-sided Poisson–Mellin lemma

Let

\[
\widehat W(\xi)=\int_0^\infty W(t)e^{-2\pi i\xi t}\,dt,
\]

with `W` compactly supported away from zero. For `\varepsilon>0`,

\[
\int_0^\infty
 e^{-\varepsilon x}e^{-2\pi i e t x}\,dx
=\frac1{\varepsilon+2\pi i e t}.
\tag{2.1}
\]

Because `t` is bounded away from zero, dominated convergence gives

\[
\int_0^\infty\widehat W(ex)\,dx
=\int_0^\infty W(t)\frac1{2\pi i e t}\,dt
=-\frac{i}{2\pi e}M_{-1}(W).
\tag{2.2}
\]

Now put

\[
f_e(x)=\widehat W(ex).
\]

For `d\ge1`, Euler/Riemann summation with mesh `d\lambda` gives

\[
d\lambda\sum_{m\ge1}f_e(dm\lambda)
=\int_0^\infty f_e(x)\,dx+O_W(d\lambda).
\tag{2.3}
\]

Dividing by `d` proves (0.6):

\[
\lambda\sum_{d\mid a}\widehat W(ea\lambda)
=-\frac{i}{2\pi e d}M_{-1}(W)+O_W(\lambda).
\]

The crucial feature is the cancellation of the physical mesh. In G917,

\[
\lambda=F/q,
\]

so the same factor which makes the material sequence long is already the Poisson prefactor. The limiting one-sided mass depends on the inverse Mellin moment of the source profile and on `e,d`, but **not** on `F/q`.

**Classification:** `proved_lemma`.

---

## 3. Exact G583 inverse Mellin mass

G583 fixes

\[
w(x)=\chi(x)-\chi(2x),
\]

where `\chi(x)=1` for sufficiently small positive `x` and `\chi(x)=0` for `x\ge2`. For `0<\varepsilon<1/4` and `M>2`,

\[
\begin{aligned}
\int_\varepsilon^M\frac{w(x)}x\,dx
&=\int_\varepsilon^M\frac{\chi(x)}x\,dx
 -\int_{2\varepsilon}^{2M}\frac{\chi(u)}u\,du\\
&=\int_\varepsilon^{2\varepsilon}\frac{\chi(x)}x\,dx
 -\int_M^{2M}\frac{\chi(u)}u\,du.
\end{aligned}
\tag{3.1}
\]

The first integrand is exactly `1/x`; the second vanishes. Hence

\[
\boxed{M_{-1}(w)=\log2.}
\tag{3.2}
\]

This is an exact identity, not a numerical approximation.

Combining with Section 2 proves (0.8).

**Classification:** `proved_lemma`.

---

## 4. Primitive-gcd rank-one constant

Let

\[
B_d(\lambda)
:=\lambda\sum_{\substack{a\ge1\\d\mid a}}
\widehat w(ea\lambda).
\]

From (0.6)--(0.7),

\[
B_d(\lambda)
=-\frac{i\log2}{2\pi e d}+O(\lambda).
\tag{4.1}
\]

Open the primitive projector:

\[
\lambda^2
\sum_{(a_1,a_2)=1}
\widehat w(ea_1\lambda)
\overline{\widehat w(ea_2\lambda)}
=
\sum_{d\ge1}\mu(d)|B_d(\lambda)|^2.
\tag{4.2}
\]

For `d\le\lambda^{-1}`, (4.1) gives a total approximation error

\[
O\!\left(
\lambda\sum_{d\le\lambda^{-1}}\frac1d
+\lambda^2\sum_{d\le\lambda^{-1}}1
\right)
=O\!\left(\lambda\log\frac1\lambda\right).
\tag{4.3}
\]

For the large-`d` tail, Schwartz decay of `\widehat w` gives `B_d(\lambda)\ll_w d^{-1}` after the standard material-tail summation, so its squared tail is `O(\lambda)`. Therefore

\[
\sum_d\mu(d)|B_d(\lambda)|^2
=
\frac{(\log2)^2}{4\pi^2e^2}
\sum_{d\ge1}\frac{\mu(d)}{d^2}
+O\!\left(\lambda\log\frac1\lambda\right).
\tag{4.4}
\]

Using the elementary Euler product

\[
\sum_{d\ge1}\frac{\mu(d)}{d^2}
=\prod_p(1-p^{-2})
=\frac1{\zeta(2)}
=\frac6{\pi^2}
\tag{4.5}
\]

proves (0.10)--(0.11).

The auxiliary Möbius sign in (0.9) is used only to construct the exact primitive density. No later stochastic cancellation is credited to it.

**Classification:** `proved_lemma`.

---

## 5. Low polynomial modes also survive

For `0\le m\le10`, the `C^{12}` Fourier decay of the G583 cutoff makes

\[
\int_0^\infty x^m\widehat w(ex)\,dx
\]

absolutely convergent. Insert the regulator `e^{-\varepsilon x}` and differentiate the elementary Laplace integral, obtaining

\[
\int_0^\infty
x^m e^{-\varepsilon x}e^{-2\pi i e t x}\,dx
=\frac{m!}{(\varepsilon+2\pi i e t)^{m+1}}.
\tag{5.1}
\]

Dominated convergence, again using `t\ge1/2` on the support, gives

\[
\int_0^\infty x^m\widehat w(ex)\,dx
=
\frac{m!}{(2\pi i e)^{m+1}}
\int_0^\infty\frac{w(t)}{t^{m+1}}\,dt.
\tag{5.2}
\]

Because `w\ge0` and is nonzero, every inverse Mellin moment on the right is strictly positive. This proves (0.12).

Thus killing only the constant mode by a hand-chosen local centering would not create a general material theorem: a whole low-order fixed-dimensional Mellin block survives.

**Classification:** `proved_lemma` for `0\le m\le10`; no claim beyond the regularity supported by G583 is needed.

---

## 6. Relation to the full two-sided zero mean

Frozen G864 proves, for support away from zero,

\[
\sum_{h\in\mathbb Z}\widehat W(h/H)=0.
\tag{6.1}
\]

There is no contradiction with (0.8). For real `w`,

\[
\widehat w(-x)=\overline{\widehat w(x)},
\]

and (0.8) gives the one-sided limits

\[
\int_0^\infty\widehat w(ex)dx
=-\frac{i\log2}{2\pi e},
\qquad
\int_{-\infty}^0\widehat w(ex)dx
=+\frac{i\log2}{2\pi e}.
\tag{6.2}
\]

They cancel only after the two orientations are recombined against the **constant test**. The physical A0 shell does not retain that unrestricted constant test: it carries orientation, projective shell weights, gcd states and the fixed target phase. Frozen G918/G919 already showed that the resonant divisor states turn this global zero mean into the constant local projection rather than a second cancellation.

G983's contribution is to identify the one-sided residue explicitly for the actual G583 profile.

---

## 7. Sharp scope of the no-go

The new lemmas prove the following theorem-class obstruction.

### G983.NG — post-Stage-A material-only no-go

Consider an argument which begins after the G917 Stage-A shell passage and whose only proposed new saving comes from one or more of:

- the actual one-sided Poisson coefficient;
- the full two-sided Poisson zero mean, after separate orientation has already been imposed;
- primitive-gcd Möbius restoration followed by a positive norm;
- bounded variation / smoothness of the normalized material profile;
- a coefficient-blind operator or large-sieve contraction in the material coordinate alone.

Such data do not imply any uniform fixed negative power of `log N` for the material part. The concrete G583 profile has the explicit primitive rank-one limit (0.10), and its first eleven polynomial slow modes are nonzero by (0.12).

This is a **method no-go**, not a lower bound for the complete physical A0 scalar. A future theorem may exploit cancellation between this Mellin block and distinct outer physical determinant/one-count states before positivity.

---

## 8. Late-frozen G974 comparison

G974 was not available at the initial G983 gate. After the independent G983 derivation it became frozen/hash-valid and was read as comparison evidence.

Its exact normalized identities are

\[
HRG=P,
\qquad R^2G^2=N,
\]

\[
x_2y_1z_1-x_1y_2z_2=cu,
\]

and

\[
e\!\left(-\frac{Nec}{r_1r_2p_1p_2}\right)
=e\!\left(-\frac{ec}{y_1y_2z_1z_2}\right).
\]

It also writes the literal Poisson coefficient as `H^{-1}` times a fixed smooth normalized function. Hence the Stage-A determinant, reciprocal phase and Poisson profile contain no growing spectral parameter.

G983 and G974 therefore meet cleanly:

- G974: **geometry/operator scale is fixed**;
- G983: **the actual coefficient has an explicit nonzero low Mellin block on that fixed scale**.

Together they make a direct post-Stage-A coefficient-blind spectral/Poisson contraction especially implausible, while still leaving open a genuinely signed outer-state covariance.

No G974 claim is needed to prove Sections 2--7.

---

## 9. Minimal successor hierarchy

The remaining routes are now sharply separated.

### 9.1 A0-only route

Prove the literal G983.M theorem from the executive summary: a fixed-target signed cancellation of the resonant Archimedean/Mellin material operators **across the exact outer physical shell states** before positivity.

This theorem must see more than `W` and `(a_1,a_2)=1`; otherwise (0.10) is a saturating constant mode.

### 9.2 Restored discrete determinant route

Frozen G919 and late-frozen G974 show that one may move earlier and restore the discrete determinant, where a genuine circle/relative-trace object exists. But its principal/resonant divisor orbit reconstructs A0. A successful theorem must keep that orbit signed and coupled to the remaining physical states before an identity/off-diagonal positive split.

### 9.3 Pre-Cauchy bypass

Frozen G924 isolates the stronger theorem: retain half a material square-root `H^{-1/2}` before the destructive Cauchy/Stage-A split. Its exact frontier law reaches `beta<7/12` and would bypass A0 entirely. G983 supplies no such gain.

---

## 10. Diagnostic checker

`outputs/G983/CHECKER.py` is standard-library only and checks finite/numerical identities supporting the exact algebra:

```text
G983 CHECKER PASS
scale-free U1 exponent identities PASS
G583 integral w(t)/t dt = 0.6931471799506448 target log(2)= 0.6931471805599453
inverse Mellin moments m=0..10 all positive; min= 0.6694422633166898 max= 2.244061703067407
sum_{d<=50000} mu(d)/d^2 = 0.6079271129624664 target 6/pi^2= 0.6079271018540267
primitive one-sided constant e=1 = 0.007398483172640792
finite computations are diagnostic only
```

The numerical integral is not the proof of (0.7); Section 3 proves it exactly. The finite Möbius sum is not the proof of (4.5); it is only a consistency check.

---

## 11. Claim ledger

| Claim | G983 status |
|---|---|
| literal G917 A0 formula | **frozen/hash-valid input** |
| actual Poisson coefficient `F/q * hat W(hF/q)` | **frozen G917/G864 input** |
| one-sided Poisson–Mellin asymptotic (0.6) | **NEW PROVED LEMMA** |
| leading one-sided main depends on `F/q` | **NO; aspect ratio cancels at leading order** |
| G583 inverse Mellin mass `M_-1(w)=log 2` | **NEW PROVED EXACT IDENTITY** |
| G583 one-sided material mean vanishes | **NO; explicit `-i log2/(2πe)`** |
| primitive-gcd projector kills that mean | **NO** |
| primitive symmetric rank-one constant (0.10) | **NEW PROVED LEMMA; strictly positive** |
| low polynomial slow modes `m=0..10` are annihilated | **NO; exact nonzero Mellin moments** |
| two-sided global zero mean contradicts the one-sided residue | **NO; opposite half-line residues cancel only globally** |
| post-Stage-A material-only data imply a fixed log | **REFUTED as a coefficient-blind theorem class by the explicit rank-one channel** |
| full physical `A0` has a nonzero lower bound | **NOT PROVED** |
| G917.A0 is false | **NOT PROVED** |
| outer determinant/one-count cancellation may still close A0 | **OPEN** |
| G983.M resonant Mellin-shell theorem | **OPEN successor** |
| Stage-A A0 | **OPEN** |
| whole U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Parent-facing reusable statement

> **G983 A0 wildcard result.** For the literal G917 physical Poisson coefficient, the one-sided material family has an exact Mellin residue rather than a hidden zero mean. If `W` is supported away from zero, then with `lambda=F/q -> 0`,
> \[
> \lambda\sum_{d|a}\widehat W(ea\lambda)
> =-\frac{i}{2\pi e d}\int W(t)\frac{dt}{t}+O_W(\lambda).
> \]
> The leading term is independent of the physical aspect ratio `F/q`. For G583's concrete nonnegative `C^{12}` dyadic profile `w=chi(x)-chi(2x)`, the inverse Mellin mass is **exactly** `log 2`, so the oriented one-sided mean is `-i log2/(2 pi e)`, not zero. Opening the exact primitive projector gives the explicit symmetric rank-one limit
> \[
> \frac{3(\log2)^2}{2\pi^4e^2}>0,
> \]
> up to `O((log H)/H)`. Moreover the polynomial material moments `m=0,...,10` are all nonzero inverse-Mellin moments. Thus the actual Poisson coefficient, its global two-sided zero mean, and primitive-gcd restoration cannot by themselves manufacture the missing negative logarithm after Stage A. This is a sharp post-Stage-A material-only no-go, **not** a lower bound for the complete A0 scalar: cancellation across the exact determinant/one-count/finite `(e,c,j)` outer states remains possible. Late-frozen G974 independently shows the normalized Stage-A determinant/reciprocal/Poisson kernel has no growing spectral parameter, so the minimal A0-only successor is a genuinely signed outer-state covariance of these explicit resonant Mellin operators before positivity, or else one must move earlier to the G919 resonant discrete determinant / G924 pre-Cauchy architecture.

\[
\boxed{\textbf{A0 OPEN; U1 OPEN; Goldbach OPEN.}}
\]
