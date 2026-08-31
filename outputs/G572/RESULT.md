# G572 RESULT — independent source audit of G567 centered ratio-Mellin principal-density deletion

Date: 2026-08-31
Durable child: `goldbach-g572-260830`

## Verdict

**PASS WITH A CENTERING/PRECISION REPAIR. G567's aggregate ordinary-principal deletion survives; its displayed center is not the exact fixed-gcd physical-layer center. No whole H4 claim. Goldbach remains OPEN.**

G572 obeyed the source-first blindness requirement. Before opening `outputs/G567/RESULT.md` or `TRACE.md`, it independently derived the exact coprime ratio-Mellin Dirichlet series, the nonzero-`tau` Laurent coefficients, the `tau=0` collision, coefficientwise divisor correction, and the outer-Möbius principal-density deletion. That derivation was frozen read-only as

`outputs/G572/SOURCE_PROVISIONAL.md`

with SHA-256

`7CD19071DEF7FA9419409C8F5081B0EE5566128287865393A7D6D1F73A7540E1`.

After unblinding, the independent formulas agree with G567 on all requested core algebra and on the Lee--Leong/Mertens deletion. The one substantive precision repair is this:

> `phi(q)/q * p_tau(m)` is the **global Dirichlet-series pole density after averaging all gcd layers of m against q**. The actual H4 packet fixes `(q,m)=(Bu,C)`. On that fixed gcd layer, the exact coefficientwise ordinary pole is instead
> \[
> \boxed{1_{(Bu,C)=1}\,p_\tau(m).}
> \]
> The `log r` principal pieces in the divisor/nonunit correction cancel exactly.

Thus G567's centered coefficient

\[
\mathcal R^{G567}_{q,\tau}(m)
=\mathcal P_q^{(\tau)}(m)-\frac{\phi(q)}q\,\mathfrak p_\tau(m)
\]

should not be described as literally coefficientwise centered on a fixed H4 gcd layer. The exact physical-layer Dirichlet-pole center is

\[
\boxed{
\mathcal R^{\rm layer}_{Bu,\tau}(C-Bun)
:=\mathcal P_{Bu}^{(\tau)}(C-Bun)
-1_{(Bu,C)=1}\,\mathfrak p_\tau(C-Bun).
}
\tag{572.1}
\]

However, this does **not** invalidate G567's main positive estimate. The difference between the two centers is the smooth kernel

\[
\left(1_{(Bu,C)=1}-\frac{\phi(Bu)}{Bu}\right)
\mathfrak p_\tau(C-Bun),
\tag{572.2}
\]

and the surviving outer `mu(n)` kills (572.2) uniformly with arbitrary logarithmic saving on the inherited macroscopic H4 bulk. Hence the two centered theorem targets are equivalent after the physical outer Möbius sum.

G567's exceptional-character warning also survives unchanged: the exceptional pole is at a different `L`-zero location and is not erased by either ordinary centering convention.

---

## 1. Exact source-first coprime projector series — PASS

For real `tau`, define

\[
\mathcal P_q^{(\tau)}(m)
=\sum_{kE=m\atop(k,q)=1}
\mu(E)\log k\left(\frac{k}{E}\right)^{i\tau}.
\]

Put

\[
F_q(z)=\prod_{p\mid q}(1-p^{-z}),
\qquad
A_q(z)=\zeta(z)F_q(z).
\]

For `Re s>1`, direct separation gives

\[
\boxed{
D_q(s,\tau)
:=\sum_m\frac{\mathcal P_q^{(\tau)}(m)}{m^s}
=-\frac{A_q'(s-i\tau)}{\zeta(s+i\tau)}.
}
\tag{572.3}
\]

This agrees exactly with G567 (567.1). It does not assume `q` squarefree.

The global Euler factor is

\[
F_q(1)=\prod_{p\mid q}(1-p^{-1})=\frac{\phi(q)}q.
\tag{572.4}
\]

Classification: **proved_lemma / PASS**.

---

## 2. Exact coefficientwise divisor/nonunit correction — PASS

Define

\[
H_\tau(M):=\sum_{ab=M}\mu(b)(a/b)^{i\tau},
\]

so

\[
\sum_M\frac{H_\tau(M)}{M^s}
=\frac{\zeta(s-i\tau)}{\zeta(s+i\tau)}.
\]

Möbius inclusion-exclusion on `(k,q)=1` gives exactly

\[
\boxed{
\mathcal P_q^{(\tau)}(m)
=\sum_{r\mid(q,m)}\mu(r)r^{i\tau}
\left[
\mathcal P_1^{(\tau)}(m/r)
+(\log r)H_\tau(m/r)
\right].
}
\tag{572.5}
\]

At `tau=0`, `H_0=epsilon` and `P_1^(0)=Lambda`, hence

\[
\boxed{
\mathcal P_q^{(0)}(m)
=\sum_{r\mid(q,m)}\mu(r)\Lambda(m/r)
+1_{m\mid q}\mu(m)\log m.
}
\tag{572.6}
\]

This agrees exactly with G552 and G567. The endpoint atom is real; on the inherited macroscopic heavy bulk it is absent by the separate G552 size relation `m>q`.

A pre-unblinding finite diagnostic checked (572.5) for `q<=15`, `m<80` and four real twists to maximum floating error `1.2e-14`, and (572.6) to `7e-16`. The proof is algebraic; the computation is only a guardrail.

Classification: **proved_lemma / PASS**.

---

## 3. Nonzero-tau pole order and coefficients — PASS

For `tau!=0`, set

\[
s_\tau=1+i\tau,
\qquad w=s-s_\tau.
\]

Since

\[
A_q(1+w)=\frac{F_q(1)}w+C_q+O(w),
\]

differentiation gives

\[
-A_q'(1+w)=\frac{F_q(1)}{w^2}+O(1),
\]
with no `1/w` term. Therefore

\[
D_q(s,\tau)
=\frac{F_q(1)a_\tau}{w^2}
+\frac{F_q(1)b_\tau}{w}
+O(1),
\tag{572.7}
\]

where

\[
\boxed{
a_\tau=\frac1{\zeta(1+2i\tau)},}
\qquad
\boxed{
b_\tau=\left(\frac1\zeta\right)'(1+2i\tau)
=-\frac{\zeta'(1+2i\tau)}{\zeta(1+2i\tau)^2}.}
\tag{572.8}
\]

Thus G567 is correct that the nonzero-twist ordinary pole is genuinely double.

For the untwisted endpoint,

\[
D_q(s,0)=\frac{F_q(1)}{s-1}+O(1).
\tag{572.9}
\]

Using

\[
\frac1{\zeta(1+z)}=z-\gamma z^2+O(z^3),
\]

one gets

\[
a_\tau=2i\tau+O(\tau^2),
\qquad b_\tau=1+O(\tau),
\tag{572.10}
\]

so the double pole degenerates continuously to the simple `tau=0` pole.

The associated base local density is

\[
\boxed{
\mathfrak p_\tau(x)
=x^{i\tau}(a_\tau\log x+b_\tau),
\qquad
\mathfrak p_0(x)=1.
}
\tag{572.11}
\]

For any analytic Mellin kernel `K(s)`, the double-pole residue is `a_tau K'(s_tau)+b_tau K(s_tau)`, which tends to `K(1)`. This is the clean continuity statement; one should not strengthen it to uniform pointwise closeness when `|tau| log N` is order one.

Classification: **proved_lemma / PASS**.

---

## 4. The fixed-gcd principal-density repair

This is the new hostile-audit point.

G567 uses the global pole of (572.3) to define

\[
\Pi_{q,\tau}^{\rm global}(m)
:=\frac{\phi(q)}q\,\mathfrak p_\tau(m).
\tag{572.12}
\]

That is a correct global Dirichlet-series pole density. But actual H4 does not average all gcd layers. It has

\[
q=Bu,
\qquad m=C-Bun,
\qquad
\boxed{(q,m)=(Bu,C)=:g_u,}
\tag{572.13}
\]

so `g_u` is fixed throughout the `n`-fiber.

Now extract the ordinary pole **coefficientwise** from (572.5).

The base projector `P_1^(tau)` has ordinary local density `p_tau(x)`. The auxiliary coefficient `H_tau` has Dirichlet series

\[
\frac{\zeta(s-i\tau)}{\zeta(s+i\tau)},
\]

so for `tau!=0` its ordinary simple-pole local density is

\[
\boxed{a_\tau x^{i\tau};}
\tag{572.14}
\]

at `tau=0` this continuously becomes zero, consistent with `H_0=epsilon`.

For a fixed divisor `r|g_u`, the two principal pieces in (572.5) combine as

\[
\begin{aligned}
&r^{i\tau}\left[
\mathfrak p_\tau(m/r)
+(\log r)a_\tau(m/r)^{i\tau}
\right]\\
&=m^{i\tau}
\left[a_\tau(\log m-\log r)+b_\tau+a_\tau\log r\right]\\
&=\mathfrak p_\tau(m).
\end{aligned}
\tag{572.15}
\]

The `log r` terms cancel exactly. Summing the Möbius divisor factor therefore gives

\[
\boxed{
\Pi_{q,\tau}^{(g)}(m)
=\mathfrak p_\tau(m)
\sum_{r\mid g}\mu(r)
=1_{g=1}\,\mathfrak p_\tau(m).
}
\tag{572.16}
\]

Hence on the physical H4 fiber,

\[
\boxed{
\Pi_{Bu,\tau}^{\rm H4}(C-Bun)
=1_{(Bu,C)=1}\,\mathfrak p_\tau(C-Bun).
}
\tag{572.17}
\]

A finite algebraic diagnostic with arbitrary complex `a,b`, twists `0,0.13,1.1`, and `1<=g<=30` verified the cancellation identity exactly to numerical precision.

### Why this does not contradict `phi(q)/q`

Globally, as `m` ranges over all integers,

\[
1_{(m,q)=1}
\]

has average density `phi(q)/q`. Thus averaging the fixed-gcd formula (572.16) over all `m` recovers precisely the global Euler factor in (572.12). G567's Laurent calculation is correct; its **interpretation on the deterministic H4 gcd layer** needs the repair.

Classification: **proved_lemma / REPAIR**.

---

## 5. G567's ordinary-principal deletion still passes

Define the exact layer-centered coefficient along H4 by

\[
\boxed{
\mathcal R^{\rm layer}_{Bu,\tau}(C-Bun)
:=\mathcal P_{Bu}^{(\tau)}(C-Bun)
-1_{(Bu,C)=1}\mathfrak p_\tau(C-Bun).
}
\tag{572.18}
\]

G567 instead uses

\[
\mathcal R^{G567}_{Bu,\tau}(m)
=\mathcal P_{Bu}^{(\tau)}(m)
-\frac{\phi(Bu)}{Bu}\mathfrak p_\tau(m).
\]

Their difference is

\[
\boxed{
\mathcal R^{G567}_{Bu,\tau}(m)
-\mathcal R^{\rm layer}_{Bu,\tau}(m)
=\left(1_{(Bu,C)=1}-\frac{\phi(Bu)}{Bu}\right)
\mathfrak p_\tau(m).
}
\tag{572.19}
\]

For fixed `u`, the arithmetic prefactor in parentheses is bounded and independent of `n`. On the inherited H4 bulk,

\[
m=C-Bun\asymp C,
\qquad B,X=N^{o(1)},
\qquad BXY\asymp C,
\]

with macroscopic `Y`. For every fixed `D` and fixed derivative order `j`, uniformly for `|tau|<=log^D N`,

\[
Y^j\frac{d^j}{dn^j}
\left[
\mathfrak p_\tau(C-Bun)W_\tau(u,n)
\right]
\ll (\log N)^{O_{D,j}(1)}.
\tag{572.20}
\]

The direct Lee--Leong primary source gives, for sufficiently large `t`,

\[
M(t):=\sum_{n\le t}\mu(n)
\ll t\exp(-c\sqrt{\log t}),
\tag{572.21}
\]

and its Corollary 3.2 gives a polylogarithmic reciprocal-zeta bound on `Re s=1`; Cauchy in the zero-free neighborhood supplies the corresponding fixed derivative bound used for `b_tau`.

Partial summation in the actual `n` variable therefore gives, uniformly in `u` and the material twist range,

\[
\boxed{
\sum_{n\asymp Y}\mu(n)
\left(1_{(Bu,C)=1}-\frac{\phi(Bu)}{Bu}\right)
\mathfrak p_\tau(C-Bun)W_\tau(u,n)
\ll_{A,D}Y(\log N)^{-A}.
}
\tag{572.22}
\]

Summing the physical `u` family absolutely costs only its natural `X`. Hence

\[
\boxed{
\sum_u\mu(u)\sum_n\mu(n)
\left(
\mathcal R^{G567}_{Bu,\tau}
-\mathcal R^{\rm layer}_{Bu,\tau}
\right)(C-Bun)W_\tau
\ll_{A,D}XY(\log N)^{-A}.
}
\tag{572.23}
\]

Therefore G567's global-center theorem target and the exact fixed-gcd-center theorem target are **equivalent at the physical aggregate level up to arbitrary-log error**.

So the main positive G567 claim — ordinary principal bookkeeping can be removed with the surviving outer Möbius sign — is correct.

Classification: **literature-dependent proved attachment / PASS WITH PRECISION REPAIR**.

---

## 6. Direct audit of the Lee--Leong primary input — PASS

After the source-first provisional was frozen and G567 revealed its exact primary source, G572 directly inspected

`outputs/G357/sources/lee_leong_2208.06141v4.pdf`

SHA-256

`5c4a5e5286ee01333824808c9829c535042c0ee3e01eb8ea663027ad3285c4e6`.

The source is Ethan Simpson Lee and Nicol Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141v4 (26 Jul 2024).

- Theorem 1.1 states an explicit bound of the form
  \[
  |M(x)|<c_1(x_0)x\exp(-c_2(x_0)\sqrt{\log x})
  \]
  for all `x>=x0>=e^363.11` with computable positive constants.
- Corollary 3.2 supplies explicit bounds for `1/zeta(sigma+it)` in a Korobov--Vinogradov zero-free region and in particular a `(log t)^(2/3)(log log t)^(1/4)`-type bound on `sigma=1` for sufficiently large `t`.

These statements are more than sufficient for the qualitative uses in G567/G572. Since `|tau|<=log^D N`, the needed reciprocal-zeta values and a fixed number of derivatives are at worst polylogarithmic; the bounded small-height/tiny-`tau` range is handled by analyticity of `1/zeta` and its simple zero at 1.

No target averaging is introduced.

Classification: **primary-source PASS**.

---

## 7. Exceptional-character pole separation — PASS

G567's character transform

\[
-\frac{A_{q,\chi}'(s-i\tau)}{L(s+i\tau,\chi)},
\qquad
A_{q,\chi}(z)=L(z,\chi)
\prod_{p\mid q}(1-\chi(p)p^{-z}),
\tag{572.24}
\]

is correct. If a primitive real character has an exceptional real zero `beta_chi`, the denominator produces a possible pole at

\[
\boxed{s=\beta_\chi-i\tau}
\tag{572.25}
\]

with residue

\[
\boxed{
-\frac{A_{q,\chi}'(\beta_\chi-2i\tau)}{L'(\beta_\chi,\chi)}.
}
\tag{572.26}
\]

This is a different singularity from the ordinary zeta pole at `1+i tau`. Subtracting either the G567 global ordinary center or the repaired fixed-gcd ordinary center cannot erase it.

Moreover, the inherited G552/Route232 bad branch allows the exceptional quadratic phase to align on the fixed affine fiber. No outer-Möbius cancellation may be assumed without a separate theorem. Thus `M_exc^(tau)(C)` must remain explicit.

The fixed-gcd repair in Section 4 does not change this conclusion. In particular, the ordinary identity `sum_{r|g}mu(r)=0` for `g>1` is not a license to cancel the character-dependent exceptional local factors.

Classification: **proved structural separation / PASS**.

---

## 8. Repaired centered theorem target

A parent-safe exact formulation is:

For every fixed `A,D`, uniformly on the inherited ratio-Mellin material range, seek

\[
\boxed{
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)
\mathcal R^{\rm layer}_{Bu,\tau}(C-Bun)
W_\tau(u,n)
=M_{\rm exc}^{(\tau)}(C)
+O_A(XY(\log N)^{-A}),
}
\tag{572.27}
\]

where `R^layer` is (572.18).

By (572.23), this is equivalent up to arbitrary-log error to G567's displayed centered theorem using `R^G567`. Therefore **no existing positive result is lost** by making the repair.

At `tau=0`, on the clean face `(Bu,C)=1`, the exact layer center is

\[
\boxed{
\mathcal R^{\rm layer}_{Bu,0}(C-Bun)
=\Lambda(C-Bun)-1,
}
\tag{572.28}
\]

whereas G567 writes `Lambda(C-Bun)-phi(Bu)/(Bu)`. Their difference is the smooth constant `1-phi(Bu)/(Bu)`, already arbitrary-log negligible after the outer `mu(n)` sum. Thus both formulations retain the same genuinely open fixed-target reflected Möbius--prime core.

Equation (572.28) is a **Dirichlet-pole centering statement**, not a claim of a prime-number-theorem-in-progressions asymptotic for the sparse affine progression. G572 does not import such an unproved fixed-target AP theorem.

No current theorem from G567's ABL/Lichtman audit closes (572.27), and the `tau=0` hard subcase remains.

Classification: **repaired theorem target / OPEN**.

---

## 9. Final hostile classification

| G567 claim/interface | G572 verdict |
|---|---|
| exact coprime Dirichlet series | **PASS / proved independently** |
| no hidden squarefree assumption on `q` | **PASS** |
| exact divisor/nonunit correction | **PASS** |
| `tau=0` endpoint atom | **PASS** |
| nonzero `tau` pole is double | **PASS** |
| Laurent coefficients `a_tau,b_tau` | **PASS** |
| continuous `tau->0` collision | **PASS**, with mesoscopic-uniformity wording guardrail |
| Lee--Leong Mertens input | **PASS from primary source** |
| uniform derivative/variation for `|tau|<=log^D N` | **PASS** on inherited macroscopic H4 bulk |
| `q=Bu` dependence blocks outer-`mu(n)` deletion | **NO; G567 correctly avoids this** |
| `phi(q)/q p_tau` is the global Dirichlet pole density | **PASS** |
| `phi(q)/q p_tau` is the exact fixed-H4-gcd coefficientwise center | **REPAIR: false; exact layer center is `1_(q,C)=1 p_tau`** |
| G567 ordinary-principal aggregate deletion | **PASS after repair** |
| G567 centered target equivalent to exact layer-centered target | **PASS, difference is arbitrary-log negligible** |
| ordinary centering erases exceptional main | **NO; G567 correctly retains it** |
| centered fixed-target twisted theorem is proved | **NO / OPEN** |
| whole H4 deletion | **NO / OPEN** |
| Goldbach | **OPEN** |

## Bottom line

G567's principal algebra, pole calculus, primary-source Mertens input, and aggregate outer-Möbius deletion are sound. The audit finds a useful conceptual repair rather than a failure:

\[
\boxed{
\frac{\phi(q)}q\mathfrak p_\tau
\text{ is the all-gcd global pole average, while actual H4 fixes a gcd layer and has }
1_{(q,C)=1}\mathfrak p_\tau.
}
\]

Because the difference is itself a smooth ordinary density annihilated by the surviving `mu(n)` with arbitrary logarithmic saving, G567's sharpened open theorem remains valid after replacing its center by the exact physical-layer center.

The exceptional-character main remains explicit, and the centered fixed-target correlation is still open already at `tau=0`.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
