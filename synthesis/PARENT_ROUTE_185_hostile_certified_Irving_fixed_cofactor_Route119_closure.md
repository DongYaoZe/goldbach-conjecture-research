# Parent Route185 — hostile-certified Irving fixed-cofactor closure of the full ordinary-central Route119 residual

Date: 2026-08-30
Status: **HOSTILE-CERTIFIED LOCAL CLOSURE. Goldbach remains OPEN.**

## Certification chain

Route181 was a positive candidate from G427. It is now independently certified by:

- **G437**: full blind hostile duplicate, frozen before reading G427/Route181, final verdict PASS;
- **G438**: independent narrow source/theorem-interface audit of the exact fixed-cofactor reciprocity transfer and Irving Lemmas 3.2/3.4, final verdict PASS.

G437 RESULT SHA-256:
`e1f7ccb567ee56849902212285566860f5b67c52ff28dce29493dcad3f310d00`

G438 RESULT SHA-256:
`67c8913305b2c24f68a5499eea8fef0fd10a7c8a575aa10e3d788f10badeaa61`

The independent audits found no hidden polynomial family loss, source-range mismatch, modulus-dependent Type-II coefficient, conductor failure, CRT sign error, or illegal zero-mode deletion.

---

## 1. Starting Route119 corridor

The hostile-certified Route115/G239 ordinary giant-boundary packet leaves

\[
\frac{17}{33}<S\le T<\frac9{17},
\qquad
T+\frac{11}{12}S\ge1.
\]

For one primitive nonzero Poisson packet the phase has the form

\[
e_q(A\overline{cp}),
\]

with

\[
q\asymp Q=N^{T+o(1)},\qquad p\asymp x=N^{S+o(1)},\qquad c=N^{o(1)},
\]

and fixed integer numerator `A` on each material-frequency packet.

---

## 2. Direct Irving improvement

Irving Theorem 1.1 is source-legal throughout the Route119 corridor and gives

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_ε
\left(Q^{5/4}x^{5/8}+Qx^{9/10}+Q^{7/6}x^{13/18}\right)Q^ε.
\]

In the corridor the middle term dominates, deleting

\[
\boxed{T+\frac9{10}S<1.}
\]

This improves the direct diagonal frontier from Baker's `12/23` to `10/19`, but direct Theorem 1.1 alone does not close the formal top corner.

---

## 3. Exact fixed-cofactor reciprocity

For `(c,q)=(p,cq)=1`,

\[
\boxed{
e_q(A\overline{cp})
=e_{cq}(A\bar p)e_c(-A\bar q\bar p).
}
\]

This is an exact CRT/additive reciprocity identity, not an approximation. Independent finite checks in G427 and G437 verified the sign and modulus placement on disjoint large tuple sets; G438 rederived the identity independently.

Split `q mod c`. The mod-`c` factor is then a fixed function on the unit group and has multiplicative character expansion

\[
F_r(lm)=\sum_{χ\bmod c}\widehat F_r(χ)χ(l)χ(m),
\]

with total `L^1` character mass at most `c^{1/2}` per residue class. Since `c=N^{o(1)}`, every such cost is subpower.

---

## 4. Hybrid Vaughan architecture

The source-legal architecture is asymmetric:

1. **Type I stays on modulus `q`.** Irving Lemma 3.4 contains `max_{(a,q)=1}` and therefore absorbs the varying residue `A\bar c mod q` while preserving the Type-I condition `β_m=1`.

2. **Type II is transformed.** After reciprocity, residue splitting, and character expansion, set `C=cq`, enlarge the physical subset to all `C\asymp cQ`, and apply Irving Lemma 3.2 with the literal fixed numerator `A`. The character-twisted coefficient arrays are independent of `C`.

The literal Irving conductor factor

\[
\left(1+\frac{|A|}{LM\,cQ}\right)^{1/2}
\]

is uniformly `N^{o(1)}` over the whole material-frequency range; equivalently G437 identifies the ratio with `|h|/H` up to subpower factors.

All smooth/tensor separation, Vaughan divisor weights, prime powers, repeated transformed moduli, small factors, and material-frequency restoration cost only `N^{o(1)}`. The material-frequency count is cancelled by the existing Route115 Poisson `H^{-1}` factor.

---

## 5. Certified nonzero-frequency estimate

The hybrid gives

\[
\boxed{
E_{\ne0}
\ll
N^{T/2+11S/8+o(1)}
+
N^{7T/6+2S/3+o(1)}.
}
\]

In the entire Route119 corridor the first exponent dominates because

\[
\frac{S}{T}>\frac{289}{297}>\frac{16}{17}.
\]

At the formal closed top corner `S=T=9/17`,

\[
\boxed{
\frac12T+\frac{11}{8}S=rac{135}{136},
\qquad
\frac76T+\frac23S=rac{33}{34}.
}
\]

Thus the nonzero family has a uniform fixed-power saving of at least `1/136` before subpower losses.

---

## 6. Zero mode

Irving is not used for `h=0`. The already hostile-certified corrected Route115/G239 zero theorem gives

\[
Z_0(N)=N\mathfrak S(N)I_N+o(N/L^2),
\qquad I_N=O(L^{-2}),
\]

hence

\[
Z_0(N)=o(N/L).
\]

No local zero mode is discarded sectorwise.

---

## Final certified statement

For every fixed even target `N`, the complete hostile-certified ordinary-central Route119 residual satisfies

\[
\boxed{
\mathcal E_{119}(N)=o(N/\log N).
}
\]

Equivalently, the ordinary-central Route119 block is **closed**.

This is a project-level local closure only. Other centered/H4/later-U1 residuals remain. **Goldbach remains OPEN.**
