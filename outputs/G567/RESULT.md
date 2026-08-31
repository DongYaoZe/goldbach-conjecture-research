# G567 RESULT — centered ratio-Mellin twisted projector reduction for H4

Date: 2026-08-31

Status: **PROVED STRUCTURAL REDUCTION / ORDINARY-PRINCIPAL-MAIN DELETION + NEGATIVE CURRENT-THEOREM AUDIT. Goldbach remains OPEN.**

Durable child: `goldbach-g567-260831`.

## Verdict

G552 identified the correct component-localization object

\[
\mathcal P_q^{(\tau)}(m)
=\sum_{\substack{kE=m\\(k,q)=1}}
\mu(E)\log k\,(k/E)^{i\tau},
\qquad |\tau|\le (\log N)^D,
\]

and the Dirichlet series

\[
\sum_{m\ge1}\frac{\mathcal P_1^{(\tau)}(m)}{m^s}
=-\frac{\zeta'(s-i\tau)}{\zeta(s+i\tau)}.
\]

G567 sharpens that interface in four ways.

1. The exact coprime series is
   \[
   \boxed{
   D_{q,\tau}(s)
   :=\sum_{m\ge1}\frac{\mathcal P_q^{(\tau)}(m)}{m^s}
   =-\frac{A_q'(s-i\tau)}{\zeta(s+i\tau)},
   \qquad
   A_q(z)=\zeta(z)\prod_{p\mid q}(1-p^{-z}).
   }
   \tag{567.1}
   \]
   Thus the ordinary polar term depends on the physical coprimality modulus only through
   \[
   A_q\text{'s leading residue at }1
   =\prod_{p\mid q}(1-p^{-1})=\frac{\varphi(q)}q.
   \]
2. For `tau != 0`, the numerator pole at `s=1+i tau` is genuinely double. Its local principal density is explicit, extends continuously to the usual density `1` at `tau=0`, and is harmless after the still-present outer Möbius sum in the actual H4 macroscopic `n`-variable.
3. Therefore the true hard object may be **centered** by subtracting this ordinary twisted density. After centering, only exceptional-character mains need remain explicit on the right side of a future theorem.
4. No audited current theorem closes the centered fixed-target correlation. The exact nonzero-`tau` convolution introduces an extra divisor coefficient, but it is neither sparse nor a finite character convolution; and the uniform range contains `tau=0`, where the still-open reflected Möbius–prime correlation is literally recovered.

Hence G567 removes an ordinary-principal bookkeeping obstruction and produces a sharper theorem target, but it does **not** prove the H4 cell negligible.

---

## 1. Exact coprime twisted-projector algebra

For `Re(s)>1`, write

\[
G_q(z):=\prod_{p\mid q}(1-p^{-z}).
\]

Then

\[
\sum_{(k,q)=1}k^{-z}=\zeta(z)G_q(z)=A_q(z),
\]

and

\[
\sum_E\mu(E)E^{-w}=\frac1{\zeta(w)}.
\]

Therefore, directly from the definition,

\[
\begin{aligned}
D_{q,\tau}(s)
&=\left(\sum_{(k,q)=1}\log k\,k^{-(s-i\tau)}\right)
  \left(\sum_E\mu(E)E^{-(s+i\tau)}\right)\\
&=-\frac{A_q'(s-i\tau)}{\zeta(s+i\tau)}.
\end{aligned}
\]

This identity is exact and does not assume `q` squarefree.

There is also an exact coefficientwise divisor form. Define

\[
H_\tau(M):=\sum_{kE=M}\mu(E)(k/E)^{i\tau},
\qquad
\sum_M\frac{H_\tau(M)}{M^s}
=\frac{\zeta(s-i\tau)}{\zeta(s+i\tau)}.
\]

Inserting

\[
1_{(k,q)=1}=\sum_{r\mid(k,q)}\mu(r)
\]

and putting `k=rk_1` gives

\[
\boxed{
\mathcal P_q^{(\tau)}(m)
=\sum_{r\mid(q,m)}
\mu(r)r^{i\tau}
\left[
\mathcal P_1^{(\tau)}(m/r)
+(\log r)H_\tau(m/r)
\right].
}
\tag{567.2}
\]

At `tau=0`, `H_0=epsilon` and `P_1^(0)=Lambda`, so (567.2) becomes exactly the G552 completed projector identity

\[
\mathcal P_q^{(0)}(m)
=\sum_{r\mid(q,m)}\mu(r)\Lambda(m/r)
+1_{m\mid q}\mu(m)\log m.
\tag{567.3}
\]

Thus nonzero twist does not erase the endpoint/nonunit bookkeeping; it deforms it through the exact `H_tau` term.

---

## 2. The ordinary nonzero-tau double pole and its continuous tau=0 limit

Put

\[
s_0=1+i\tau.
\]

For `tau != 0`, the denominator in (567.1) is regular at `s_0`, while

\[
-\zeta'(s-i\tau)
=\frac1{(s-s_0)^2}+O(1).
\]

Since

\[
A_q(z)=\zeta(z)G_q(z),
\qquad
G_q(1)=\frac{\varphi(q)}q,
\]

one has

\[
-A_q'(s-i\tau)
=\frac{\varphi(q)/q}{(s-s_0)^2}+O_q(1),
\]

with **no simple-pole term** in the numerator derivative. Hence

\[
D_{q,\tau}(s)
=\frac{\varphi(q)}q
\left(
\frac{a_\tau}{(s-s_0)^2}
+\frac{b_\tau}{s-s_0}
\right)
+O_q(1),
\tag{567.4}
\]

where

\[
\boxed{
a_\tau=\frac1{\zeta(1+2i\tau)},
\qquad
b_\tau=-\frac{\zeta'(1+2i\tau)}{\zeta(1+2i\tau)^2}
=\left(\frac1\zeta\right)'(1+2i\tau).
}
\tag{567.5}
\]

The Perron residue of the polar part is

\[
\boxed{
\mathfrak M_\tau(x)
=
\frac{x^{1+i\tau}}{1+i\tau}
\left[
\frac{\log x-(1+i\tau)^{-1}}{\zeta(1+2i\tau)}
-\frac{\zeta'(1+2i\tau)}{\zeta(1+2i\tau)^2}
\right]
}
\tag{567.6}
\]

for `tau != 0`.

Differentiating removes the harmless Perron denominator terms:

\[
\boxed{
\mathfrak p_\tau(x)
:=\mathfrak M_\tau'(x)
=x^{i\tau}\left(a_\tau\log x+b_\tau\right).
}
\tag{567.7}
\]

This is the ordinary twisted **local density**.

The apparent singularity at `tau=0` is removable. Since

\[
\frac1{\zeta(1+w)}=w+O(w^2),
\]

we have

\[
a_\tau\to0,
\qquad
b_\tau\to1
\qquad(\tau\to0),
\]

so

\[
\boxed{
\mathfrak M_0(x):=x,
\qquad
\mathfrak p_0(x):=1.
}
\tag{567.8}
\]

Thus the nonzero-twist double pole does **not** create an additional unresolved main term. It is the analytic deformation of the ordinary prime-density main, and it passes continuously through `tau=0`.

The corresponding coprime principal density is

\[
\boxed{
\Pi_{q,\tau}(x)
:=\frac{\varphi(q)}q\,\mathfrak p_\tau(x).
}
\tag{567.9}
\]

No divisor-count loss appears in (567.9).

---

## 3. Proved H4 deletion of the ordinary twisted principal density

On the actual heavy `d=1` H4 bulk inherited from G552/G499,

\[
u\asymp X,
\qquad n\asymp Y,
\qquad q=Bu,
\qquad m=C-Bun\asymp C,
\qquad BXY\asymp C,
\tag{567.10}
\]

with `B,X=N^{o(1)}` and macroscopic `Y`. The legal ratio-Mellin weights have normalized derivatives bounded by a fixed power of `log N` for `|tau|<=log^D N`.

For fixed `D`, Lee--Leong's reciprocal-zeta bound in the classical/Korobov--Vinogradov zero-free region, together with Cauchy's estimate, gives

\[
|a_\tau|+|b_\tau|\ll_D (\log N)^{O_D(1)}
\qquad(|\tau|\le(\log N)^D),
\tag{567.11}
\]

where the small-`tau` range is covered by the removable expansion at `1`.

Moreover, since `m=C-Bun\asymp C` and `BuY/C\asymp1`, every fixed normalized `n`-derivative of

\[
\Pi_{Bu,\tau}(C-Bun)W_\tau(u,n)
\]

costs only `(log N)^{O_D(1)}` after scaling `n` by `Y`.

Lee--Leong Theorem 1.1 gives

\[
M(t):=\sum_{n\le t}\mu(n)
\ll t\exp(-c\sqrt{\log t})
\tag{567.12}
\]

for all sufficiently large `t`. Partial summation therefore yields, uniformly in each fixed `u` and `|tau|<=log^D N`,

\[
\sum_{n\asymp Y}
\mu(n)\Pi_{Bu,\tau}(C-Bun)W_\tau(u,n)
\ll_D
Y\exp(-c'\sqrt{\log Y})(\log N)^{O_D(1)}.
\tag{567.13}
\]

Summing the physical `u`-family costs its natural factor `X`, not an extra loss. Hence, for every fixed `A`, on the inherited macroscopic bulk,

\[
\boxed{
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)
\Pi_{Bu,\tau}(C-Bun)W_\tau(u,n)
\ll_{A,D}XY(\log N)^{-A}.
}
\tag{567.14}
\]

No averaging over the fixed target `C` is used.

**Classification:** (567.14) is a `proved_lemma`, literature-dependent only on the explicitly audited one-dimensional Mertens bound and reciprocal-zeta estimate.

This is the main positive result of G567.

---

## 4. The sharpened theorem target: centered twisted projector

Define the centered coefficient

\[
\boxed{
\mathcal R_{q}^{(\tau)}(m)
:=\mathcal P_q^{(\tau)}(m)-\Pi_{q,\tau}(m).
}
\tag{567.15}
\]

By (567.14), G552's desired component theorem is equivalent, up to arbitrary logarithmic error, to

\[
\boxed{
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)
\mathcal R_{Bu}^{(\tau)}(C-Bun)
W_\tau(u,n)
=
M_{\rm exc}^{(\tau)}(C)
+O_A(XY(\log N)^{-A}),
}
\tag{567.16}
\]

uniformly for `|tau|<=log^D N`, with every inherited physical selector retained.

This formulation is cleaner than (552.13): the ordinary principal-character term has been explicitly exposed and rigorously removed; only genuine exceptional-character mains remain on the right.

At `tau=0`, on the clean face `(Bu,C)=1`, G552 gives

\[
\mathcal P_{Bu}^{(0)}(C-Bun)=\Lambda(C-Bun),
\]

so

\[
\boxed{
\mathcal R_{Bu}^{(0)}(C-Bun)
=\Lambda(C-Bun)-\frac{\varphi(Bu)}{Bu}.
}
\tag{567.17}
\]

The subtracted smooth density is harmless by (567.14). Consequently the fixed-target reflected Möbius--prime problem is still literally present at `tau=0`.

Thus no theorem uniform on `|tau|<=log^D N` can bypass the known `tau=0` obstruction.

---

## 5. Exceptional-character poles remain explicit and genuinely different

For a primitive Dirichlet character `chi`, the untethered twisted coefficient has character transform

\[
\boxed{
F_{\chi,\tau}(s)
=-\frac{L'(s-i\tau,\chi)}{L(s+i\tau,\chi)}.
}
\tag{567.18}
\]

With the `k`-coprimality condition, put

\[
G_{q,\chi}(z)=\prod_{p\mid q}(1-\chi(p)p^{-z}),
\qquad
A_{q,\chi}(z)=L(z,\chi)G_{q,\chi}(z),
\]

so the exact transformed series is

\[
-\frac{A_{q,\chi}'(s-i\tau)}{L(s+i\tau,\chi)}.
\tag{567.19}
\]

Suppose a primitive real character has an exceptional real zero `beta_chi`. Then (567.19) has a possible pole at

\[
s=\beta_\chi-i\tau,
\]

with explicit residue

\[
\boxed{
\mathfrak c_{q,\chi}(\tau)
=-\frac{A_{q,\chi}'(\beta_\chi-2i\tau)}{L'(\beta_\chi,\chi)}.
}
\tag{567.20}
\]

At `tau=0`, since `L(beta_chi,chi)=0`, this reduces to the usual negative exceptional residue times the local coprimality factor.

This pole is not the ordinary pole of Sections 2--3 and is **not** removed by the centering (567.15).

G552's exact exceptional-target analysis remains binding: if the exceptional conductor divides the fixed heavy target in the bad branch, the quadratic character phase can align on the affine fiber, and the outer Möbius factor is not a legal reason to discard the main. Therefore `M_exc^(tau)(C)` in (567.16) must remain explicit.

---

## 6. Nonzero tau gives an exact extra convolution, but not a usable two-shift theorem

Factor the `q=1` Dirichlet series as

\[
-\frac{\zeta'(s-i\tau)}{\zeta(s+i\tau)}
=
\left(-\frac{\zeta'}\zeta(s-i\tau)\right)
\frac{\zeta(s-i\tau)}{\zeta(s+i\tau)}.
\]

Define

\[
\Lambda_\tau(a):=\Lambda(a)a^{i\tau},
\]

and

\[
\boxed{
h_\tau(b)
=b^{i\tau}\sum_{d\mid b}\mu(d)d^{-2i\tau}.
}
\tag{567.21}
\]

Then exactly

\[
\boxed{
\mathcal P_1^{(\tau)}=\Lambda_\tau*h_\tau.
}
\tag{567.22}
\]

Useful facts are immediate:

\[
|h_\tau(b)|\le\tau(b),
\qquad
h_0=\varepsilon,
\]

and for a prime `p`,

\[
h_\tau(p)=p^{i\tau}-p^{-i\tau}=2i\sin(\tau\log p).
\tag{567.23}
\]

Thus `h_tau` is not supported on a short or sparse set and is not a convolution of finitely many fixed Dirichlet characters.

Substituting (567.22) into the reflected equation produces

\[
ba+Bun=C
\]

with a prime weight on `a`, Möbius on `n`, and the divisor-bounded coefficient `h_tau(b)`. For each fixed `(b,u)` this is again a fixed-determinant reflected Möbius--prime correlation. The `b`-family changes slopes, not the fixed adversarial determinant `C`.

At `tau=0`, only `b=1` survives and the original hard Möbius--prime correlation is recovered exactly. Hence the additional convolution variable cannot supply a uniform theorem gain by itself.

**Conclusion:** the opposite shifts `s-i tau` and `s+i tau` are useful spectral coordinates, but they do not create an exploitable arithmetic “two-shift average” at the current theorem level.

---

## 7. Zero-free regions: what they do and do not buy

The zeta zero-free region is genuinely useful for G567, but only after keeping the logical level straight.

It gives:

1. uniform polylogarithmic control of `a_tau,b_tau` for `|tau|<=log^D N`;
2. the one-dimensional Mertens cancellation used in (567.14);
3. after character decomposition, the expected separation between ordinary principal poles, nonexceptional contour remainders, and an explicitly isolated exceptional real-zero pole.

It does **not** by itself prove (567.16). The reason is elementary: one-dimensional partial-sum control for the centered projector and one-dimensional partial-sum control for `mu(n)` do not control their pointwise product along

\[
m=C-Bun.
\]

The target is fixed and the affine reflection couples the two sequences before any averaging theorem applies.

In particular, separately estimating the two factors and then applying positive Cauchy/Parseval reproduces the critical norm barrier already recorded in G539/G552. The Archimedean factors `n^{i tau}` have absolute value one, so ordinary positive moments cannot turn the twist into a new saving.

---

## 8. Titchmarsh / dispersion / shifted-prime audit

### Assing--Blomer--Li

The primary source *Uniform Titchmarsh divisor problems* was independently inspected.

- Theorem `thm-a` proves an arbitrary-log error for
  \[
  \sum\Lambda(n)\tau(\sigma n+f),
  \]
  uniformly in its stated long-shift geometry.
- Theorem `hooley` replaces the divisor function by `(chi_1*chi_2)` for two fixed primitive characters of conductors at most a power of `log X`.
- Theorem `thm-dr` allows an arbitrary coefficient `b_{n,r,s}`, but only **after** the dispersion transformation has produced its exact reciprocal/Kloosterman phase and range.
- Proposition `TypeII` is a prime-progressions Type-II estimate under its displayed length/modulus conditions; it is not a black box for the pre-Cauchy fixed-reflection product in (567.16).

The coefficient `h_tau` in (567.21) is not a fixed finite character convolution, and inserting the outer `mu(n)` before ABL's dispersion step changes the theorem class. Therefore no literal ABL attachment closes (567.16).

### Lichtman

The primary source *Averages of the Möbius function on shifted primes* explicitly states fixed-shift cancellation

\[
\sum_{p\le X}\mu(p+h)=o(\pi(X))
\]

as the folklore conjectural problem, and Theorem `thm:main` proves cancellation only **after averaging over** `h<=H`, under `log H/log_2 X -> infinity`. Its higher correlation theorems likewise average the Möbius shifts.

The H4 variables `(b,u)` change slopes in `ba+Bun=C`; they do not average the fixed determinant/intercept `C` in the sense required by Lichtman's theorem. Therefore this source also does not close (567.16).

### Bilinear decompositions

Returning to the original `k,E,n` form merely gives the two Möbius signs `mu(E)mu(n)` with unit-modulus weights `k^{i tau}E^{-i tau}`. Any coefficient-uniform bilinear theorem has the same power ledger as at `tau=0`; any ordinary Cauchy step discards precisely these phases. No new fixed-power or logarithmic gain was found.

---

## 9. Finite exact checks

A transient Python checker, not retained as an output artifact, tested (567.2) for

- `1<=q<=30`,
- `1<=m<=60`,
- `tau in {0,0.17,1,-0.73}`.

It performed

\[
7200
\]

complex-valued checks and found **0 failures**.

The same checker independently tested the `tau=0` reduction (567.3) for all `1<=q<=30`, `1<=m<=60`, i.e.

\[
1800
\]

cases, again with **0 failures**.

These checks validate the exact finite algebra only; they are not evidence for the unresolved infinite correlation theorem.

---

## 10. Fixed-N / family / layer audit

- **Target:** `C` remains fixed and adversarial throughout. No theorem here averages `C` or the original Goldbach target.
- **Outer signs:** both physical Möbius signs are preserved until an explicitly legal operation. The principal-density deletion uses cancellation of the actual surviving outer `mu(n)`.
- **Physical `u` family:** summing `u` in (567.14) costs its natural `X`, already present in the target scale `XY`; no fictitious `u`-average saving is claimed.
- **Coprimality:** `(k,q)=1` is handled exactly by (567.1), or coefficientwise by (567.2). No squarefree assumption on `q` is hidden.
- **Principal term:** ordinary principal-character density is explicitly computed and removed by (567.14), not silently discarded.
- **Exceptional term:** retained explicitly as `M_exc^(tau)(C)`; no generic outer-Möbius cancellation is asserted on the exceptional branch.
- **Zero twist:** `tau=0` is included and gives the completed prime projector. It remains a hard theorem subcase after centering.
- **Nonzero twists:** controlled only at the level of principal density and exact algebra; the centered correlation is open.
- **Nonunit/endpoint layer:** the exact `H_tau` correction in (567.2) retains it. At `tau=0` this is the G552 endpoint atom, known to vanish only on the inherited macroscopic heavy bulk by the separate size argument.
- **Prime powers:** not dropped. At `tau=0`, `Lambda` includes prime powers; any later prime-only conversion must use the already certified separate prime-power subtraction.
- **Ratio-Mellin reconstruction:** a future theorem must still be uniform on the full material range `|tau|<=log^D N` and retain the legal smooth Fourier/Mellin decay. G567 does not replace this with the single frequency `tau=0`.
- **Component versus whole:** every statement is about the G552 heavy `d=1` H4 component-localization interface. No whole-H4 theorem is promoted.

---

## 11. Primary-source ledger

### Ethan Simpson Lee and Nicol Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141v4

Primary PDF independently inspected:

`outputs/G357/sources/lee_leong_2208.06141v4.pdf`

SHA-256:

`5c4a5e5286ee01333824808c9829c535042c0ee3e01eb8ea663027ad3285c4e6`.

Exact inputs used:

- **Theorem 1.1, printed p.1:** for sufficiently large `x`, explicit constants give
  \[
  |M(x)|<c_1x\exp(-c_2\sqrt{\log x}).
  \]
  G567 uses this only in the ordinary `n`-summatory variable and then partial summation; no target is averaged.
- **Corollary 3.2:** explicit bounds for `1/zeta(s)` throughout a Korobov--Vinogradov zero-free region, of size `(log t)^{2/3}(log log t)^{1/4}` up to the stated constant. G567 uses only the qualitative consequence that on `Re(s)=1`, `|Im(s)|<=log^D N`, `1/zeta` and, by Cauchy in the zero-free neighborhood, its first derivative have polylogarithmic size. The bounded small-height range is absorbed by analyticity and the removable zero at `s=1`.

### Edgar Assing, Valentin Blomer, Junxian Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915

Primary TeX independently inspected:

`literature/assing_blomer_li_2005.13915.tex`

SHA-256:

`5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`.

Exact interfaces audited:

- Theorem `thm-a`, source lines 117ff: `Lambda * tau` shifted-divisor theorem with `O_A(X log^{-A}X)` error under the displayed `X,Y,f,sigma` hypotheses.
- Theorem `hooley`, source lines 182ff: `(chi_1*chi_2)` with two primitive characters, conductors `<=log^C X`, and `chi_1 != chi_2`.
- Theorem `thm-dr`, source lines 206ff: transformed five-variable reciprocal/Kloosterman theorem with arbitrary `b_{n,r,s}` only inside its stated phase, gcd, smoothness, and length setup.
- Proposition `TypeII`, source lines 582ff: divisor-bounded Type-II coefficients inside a specific prime-progression dispersion architecture.

None has the literal pre-Cauchy coefficient/quantifier structure of (567.16).

### Jared Duker Lichtman, *Averages of the Möbius function on shifted primes*, arXiv:2309.08522

Primary TeX independently inspected:

`outputs/G112/sources/lichtman/Lichtman_Mobius_shifted_QJM3.tex`

SHA-256:

`034e3f3a69d4a0f9c15f8746c13992c9aa55ab5ea379680ed892573e778cb526`.

Exact interface audited:

- The abstract and introduction explicitly distinguish the fixed-shift conjecture from the proved average-shift theorem.
- Theorem `thm:main`, source lines 120ff, averages `h<=H` and assumes `log H/log_2 X -> infinity`; its quantitative fixed-power-`H` version gives a `log^{1/3-delta}` saving on that **shift average**.
- Theorem `thm:mainChowla` and related corollaries likewise require averaging over at least one Möbius shift.

The fixed H4 determinant `C` is not such an averaged shift.

No other external analytic theorem is used positively in G567.

---

## 12. Reusable statements

### Proposition G567.A — exact coprime ratio-twisted projector

For every integer `q>=1`, real `tau`, and `Re(s)>1`,

\[
\sum_m\mathcal P_q^{(\tau)}(m)m^{-s}
=-\frac{\partial_z[\zeta(z)\prod_{p\mid q}(1-p^{-z})]_{z=s-i\tau}}
{\zeta(s+i\tau)}.
\]

Coefficientwise, (567.2) holds exactly and reduces to G552's completed projector at `tau=0`.

### Proposition G567.B — ordinary twisted principal-density deletion

Define `a_tau,b_tau` by (567.5), continuously setting `a_0=0,b_0=1`, and

\[
\Pi_{q,\tau}(x)=\frac{\varphi(q)}q x^{i\tau}(a_\tau\log x+b_\tau).
\]

On every inherited macroscopic G552 heavy `d=1` H4 tensor with legal smooth ratio-Mellin weights, for every fixed `A,D`, uniformly for `|tau|<=log^D N`,

\[
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)
\Pi_{Bu,\tau}(C-Bun)W_\tau(u,n)
\ll_{A,D}XY(\log N)^{-A}.
\]

### Proposition G567.C — sharpened open theorem

It is sufficient to prove the centered fixed-target estimate

\[
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)
\mathcal R_{Bu}^{(\tau)}(C-Bun)W_\tau(u,n)
=M_{\rm exc}^{(\tau)}(C)+O_A(XY(\log N)^{-A})
\]

uniformly on the material ratio-Mellin range, where

\[
\mathcal R_q^{(\tau)}=\mathcal P_q^{(\tau)}-\Pi_{q,\tau}.
\]

At `tau=0` the clean face contains `mu(n)(Lambda(C-Bun)-phi(Bu)/(Bu))`, so this theorem remains genuinely open.

---

## Goldbach

G567 proves an exact ratio-twisted coprime-projector formula and removes the **ordinary** twisted principal density from the H4 theorem target using the surviving outer Möbius cancellation. It also makes the exceptional pole explicit and shows that the nonzero-twist convolution does not match current Titchmarsh/shifted-prime interfaces.

The centered fixed-target twisted correlation (567.16) is unresolved, already at `tau=0`. No whole-H4 theorem and no binary Goldbach proof follows.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
