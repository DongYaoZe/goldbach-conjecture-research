# G608 BLIND PROVISIONAL — H4 punctured-tau reduction

Date: 2026-08-31
Durable child: `goldbach-g608-260831`
Logical session: `s_0affac141be1673f02698e75`

## Blindness certificate

This provisional was written and frozen before reading any of:

- `outputs/G595/*`;
- `synthesis/PARENT_ROUTE_272_*`;
- `synthesis/PARENT_ROUTE_274_*`.

The blind proof base was only the G608 task packet/protocol, hostile-certified Route261, and pre-forbidden ratio-Mellin/factor-cell sources G552/G586 (with G567 consulted only to verify that centering has a removable, not singular, tau=0 limit). No sibling conclusion was used.

## Verdict

**PASS, with an important quantifier qualification.** On every hostile-certified heavy-H4 smooth factor packet, the exact ratio-Mellin reconstruction may be reduced, with arbitrary logarithmic accuracy, to a punctured polylogarithmic band

\[
L^{-J_0}\le |\tau|\le L^D,
\qquad L:=\log N,
\]

where for each requested final saving `A` one chooses the puncture exponent `J_0=J_0(A)` sufficiently large, and `D>0` is any fixed cutoff exponent for standard fixed-profile smooth cells (more generally `D` must dominate any fixed polylogarithmic derivative-growth exponent of the legal packet class).

Two distinct statements are proved:

1. **Small neighborhood:** for every `A>0` there exists fixed `J_0(A)` such that the full physical contribution of `|tau|<=L^{-J_0}` is
   \[
   O_A(XY L^{-A}).
   \]
   A single fixed `J_0` does **not** give arbitrary-log saving for all `A`; it gives only the corresponding finite power of `L^{-1}`. Thus the puncture is a requested-accuracy-dependent reduction.

2. **High tail:** for every `A>0`, the full physical contribution of `|tau|>L^D` is
   \[
   O_A(XY L^{-A})
   \]
   by repeated integration by parts in the **original m-dependent Fourier kernel**, before Route261's `|tau|<=L^D` recentering theorem is invoked.

No pointwise smallness at `tau=0` is claimed. The coefficient at `tau=0` remains the hard reflected Möbius-prime face. It is harmless to the physical factor-cell reconstruction only after integrating over a sufficiently narrow neighborhood and using a uniform absolute outer bound.

This does **not** close H4. The remaining punctured band still requires a new centered fixed-target theorem. Goldbach remains OPEN.

---

## 1. Exact m-dependent ratio kernel

Take one legal smooth factor/ratio packet after the exact Route261 primitive scale relabeling. For a positive integer `m` in its physical product support, write

\[
k=\sqrt m\,e^{z/2},\qquad E=\sqrt m\,e^{-z/2},\qquad z=\log(k/E).
\]

For a general joint smooth localizer `W`, define the **m-dependent** one-variable profile

\[
\Phi_m(z)
:=W\!\left(
\frac{\sqrt m e^{z/2}}K,
\frac{\sqrt m e^{-z/2}}{E_0},
\frac{e^z}{R}
\right),
\]

with irrelevant absent arguments deleted in a separated packet. Use the Fourier convention

\[
\widehat\Phi_m(\tau)=\int_{\mathbb R}\Phi_m(z)e^{-i\tau z}\,dz,
\qquad
\Phi_m(z)=\frac1{2\pi}\int_{\mathbb R}\widehat\Phi_m(\tau)e^{i\tau z}\,d\tau.
\]

Then factor-pair inversion is exact:

\[
\boxed{
\sum_{kE=m}\mu(E)\log k\,W(k,E,k/E)
=
\frac1{2\pi}\int_{\mathbb R}
\widehat\Phi_m(\tau)\,
\mathcal P_1^{(\tau)}(m)\,d\tau,
}
\tag{P1}
\]

where

\[
\mathcal P_1^{(\tau)}(m)
=
\sum_{kE=m}\mu(E)\log k\,(k/E)^{i\tau}.
\]

The kernel is **not** replaced by a fixed `m_0` kernel and is never pulled out of the `(u,n)` sum. In Route261's squarefree clean row `m=M=c-an`, the exact factor `mu(g)g^{-i tau}` has modulus one and the localizer scale map `E_0 -> E_0/g`, `R -> gR` preserves normalized smooth seminorms, so the same estimates apply rowwise.

For fixed-profile dyadic smooth weights, `Phi_m` has uniformly bounded support length and uniformly bounded `z`-derivatives on every admissible `m`. Hence for each integer `r>=0`,

\[
\boxed{
|\widehat\Phi_m(\tau)|\ll_r (1+|\tau|)^{-r}
}
\tag{P2}
\]

uniformly in the actual `m`. More generally, if the legal packet class has

\[
\|\partial_z^r\Phi_m\|_1\ll_r L^{c_0+c_1r},
\]
then

\[
|\widehat\Phi_m(\tau)|
\ll_r L^{c_0+c_1r}(1+|\tau|)^{-r}.
\tag{P3}
\]

No arithmetic theorem is used in (P1)–(P3); these are Fourier inversion and integration by parts.

---

## 2. Uniform absolute physical bound

Route261 reduces a surviving heavy row to

\[
q=Bu=ga,\qquad C=gc,\qquad M=c-an,
\qquad (a,c)=1,
\]

with `B,X=N^{o(1)}`, `BXY asymp C`, macroscopic `Y`, and physical `m`/`M` on a macroscopic product cell. The exact twist has unit modulus, so pointwise

\[
\boxed{
|\mathcal P_1^{(\tau)}(M)|
\le \sum_{E\mid M}\log(M/E)
\le (\log M)\tau(M)
\ll L\tau(M).
}
\tag{P4}
\]

The outer average of `tau(c-an)` is elementary and uniform in the row. If `d|c-an`, then `(d,a)=1`, since `(a,c)=1`; hence there is at most one residue class of `n mod d`. Divisor pairing gives

\[
\begin{aligned}
\sum_{n\in I_Y}\tau(c-an)
&\le
2\sum_{d\le\sqrt{M_{\max}}}
\#\{n\in I_Y:d\mid c-an\}\\
&\ll
2\sum_{d\le\sqrt{M_{\max}}}
\left(\frac Yd+1\right)\\
&\ll YL+\sqrt{M_{\max}}.
\end{aligned}
\tag{P5}
\]

On actual heavy H4 support `M_max << Y N^{o(1)}` while `Y` is macroscopic, so `sqrt(M_max)<<Y` for sufficiently large `N`. Thus

\[
\boxed{
\sum_{n\in I_Y}|\mathcal P_1^{(\tau)}(c-an)|
\ll YL^2
}
\tag{P6}
\]

uniformly in real `tau`. Restoring `u~X`, smooth tensor pieces, kappa/log weights, gcd-row bookkeeping, and the already certified physical one-count structure costs only a fixed logarithmic factor `L^{C_out}` beyond the explicit `X` count. Therefore the complete absolute physical mass satisfies

\[
\boxed{
\mathfrak A(\tau)\ll XY L^{C_*}
}
\tag{P7}
\]

for one fixed bookkeeping exponent `C_*`, uniformly in `tau`. This step deliberately discards Möbius signs; they are not reused after this positive bound.

---

## 3. The tau=0 neighborhood is small by integral mass, not by a point

Let `epsilon=L^{-J_0}`. Keeping the actual kernel inside the outer sum and using Fubini plus (P7),

\[
\begin{aligned}
|S_{|\tau|\le\epsilon}|
&\le \frac1{2\pi}
\int_{|\tau|\le\epsilon}
\sum_{u,n}
|\widehat\Phi_{M(u,n)}(\tau)|
|\mathcal P_1^{(\tau)}(M(u,n))|
\,d\tau\\
&\ll
XY L^{C_*}\,\epsilon
\sup_{m,|\tau|\le1}|\widehat\Phi_m(\tau)|.
\end{aligned}
\tag{P8}
\]

For fixed-profile cells the supremum is `O(1)`; under the general bound (P3) with `r=0`, it is `O(L^{c_0})`. Hence

\[
\boxed{
S_{|\tau|\le L^{-J_0}}
\ll XY L^{-J_0+C_*+c_0}.
}
\tag{P9}
\]

Given any requested `A`, choose

\[
J_0>A+C_*+c_0+2.
\]

Then

\[
\boxed{
S_{|\tau|\le L^{-J_0(A)}}=O_A(XY L^{-A}).
}
\tag{P10}
\]

This is the correct rigorous meaning of “puncture tau=0”. It does **not** say that `P_1^(0)(M)=Lambda(M)` is small, and it does not use “measure zero” as an argument. Indeed the value at `tau=0` may remain as hard as before. The gain comes from the `L^{-J_0}` **L1 width** multiplied by a uniform absolute physical bound.

The same conclusion holds for Route261's centered projector: subtracting its ordinary principal density changes (P7) by only another fixed logarithmic factor; moreover G567's exact density has a removable, continuous limit at `tau=0`, not a nonintegrable singularity. But the proof above does not need pointwise analytic cancellation in that center.

---

## 4. The high-tau tail is Schwartz-negligible before recentering

The tail must be removed in the original physical inversion, because Route261's global centering replacement is only stated uniformly for `|tau|<=L^D`.

For fixed-profile cells, (P2) gives for arbitrary `r>1`

\[
\sup_m\int_{|\tau|>L^D}
|\widehat\Phi_m(\tau)|\,d\tau
\ll_r L^{-D(r-1)}.
\tag{P11}
\]

Combining with (P7),

\[
|S_{|\tau|>L^D}|
\ll XY L^{C_*}L^{-D(r-1)}.
\tag{P12}
\]

For every requested `A`, choose `r>1+(A+C_*)/D`; then

\[
\boxed{
S_{|\tau|>L^D}=O_A(XY L^{-A}).
}
\tag{P13}
\]

For the more general polylogarithmic seminorm class (P3),

\[
\int_{|\tau|>L^D}|\widehat\Phi_m(\tau)|d\tau
\ll_r
L^{c_0+c_1r-D(r-1)}.
\tag{P14}
\]

Thus any fixed `D>c_1` gives arbitrary-log tail saving after choosing `r` sufficiently large. This is exactly where a derivative-growth exponent, if present, must be paid; no hidden theorem uniformity beyond `L^D` is assumed.

---

## 5. Exact surviving band and logical consequence

After (P10) and (P13), the original physical H4 factor cell equals, up to `O_A(XY L^{-A})`, the same m-dependent integral restricted to

\[
\boxed{
L^{-J_0(A)}\le |\tau|\le L^D.
}
\tag{P15}
\]

Only **after** this truncation does one invoke Route261's hostile-certified primitive collapse and global recentering on the retained `|tau|<=L^D` band. No theorem is applied outside its stated tau range.

Consequently the exact hard value `tau=0` is no longer, by itself, a logical obstruction to controlling one smooth physical factor cell. A future theorem may be formulated on the punctured band (P15), approaching zero only at an accuracy-dependent polylogarithmic rate. This is strictly weaker than asking for a theorem uniform at `tau=0`.

However no estimate on the middle punctured band is proved here. In particular G608 does not prove H4 deletion, a Goldbach representation, or any pointwise reflected Möbius-prime theorem.

**Goldbach remains OPEN.**

## Blind-stage claim ledger

- exact m-dependent inversion (P1): **proved_lemma**;
- uniform Fourier tail bounds (P2)/(P3): **proved_lemma**;
- outer divisor-average bound (P5) and physical absolute mass (P7): **proved_lemma** on inherited macroscopic H4 support;
- requested-accuracy small puncture (P10): **proved_lemma**;
- fixed-J puncture gives all logarithmic orders: **FALSE / refuted quantifier strengthening**;
- high tail (P13)/(P14): **proved_lemma**;
- punctured-band reduction (P15): **proved_lemma**;
- middle punctured band controlled: **OPEN**;
- H4 / Goldbach: **OPEN**.
