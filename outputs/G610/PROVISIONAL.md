# G610 PROVISIONAL — blind hostile reconstruction of the H4 exceptional Fourier/pole channel

Date: 2026-08-31  
Durable child: `goldbach-g610-260831`  
Status at freeze: **STRUCTURAL PASS / GENUINE FULLY ALIGNED EXCEPTIONAL SURVIVOR / NO H4 CLOSURE.**

## Blindness statement

This provisional was derived from `PARENT_ROUTE_261_hostile_certified_H4_all_tau_primitive_collapse_and_recentering.md`, its already-certified antecedents Route250/251/239, and primary Guo/KMT source files. `outputs/G596`, Route273, and Route274 were not opened before this freeze.

One search command intended to exclude Route273 used the pattern `Route273` rather than the actual filename fragment `Route_273`; consequently the grep output accidentally exposed exactly one line from that file, namely the displayed twisted Dirichlet-series summand `sum_M chi(M) P_1^(tau)(M) M^{-s}`. No context, conclusion, local factor, alignment criterion, or sibling verdict was read from the fenced files. The derivations below were carried out independently from the definition of `P_1^(tau)` and are therefore **near-blind rather than perfectly blind**. This breach is recorded rather than concealed.

Goldbach remains OPEN.

---

## 1. Starting H4 coordinate

Route261 gives, on a surviving squarefree primitive-collapse row,

\[
q=Bu=ga,\qquad C=gc,\qquad C-qn=gM,\qquad (a,c)=1,
\]

and for every real material frequency `tau`,

\[
\mathcal P_q^{(\tau)}(gM)
=1_{\mu^2(g)=1}1_{(M,g)=1}\mu(g)g^{-i\tau}
 \mathcal P_1^{(\tau)}(M).
\]

The primitive projector is

\[
\mathcal P_1^{(\tau)}(M)
=\sum_{uv=M}\mu(v)\log u\,(u/v)^{i\tau}.
\tag{P1}
\]

The fixed-target reflection is `M=c-an`. The physical outer coefficient in the clean H4 row contains `mu(n)`. No target averaging is introduced below.

---

## 2. Exceptional pole of the twisted primitive projector

For `Re(s)` large, (P1) factors exactly:

\[
\sum_{M\ge1}\frac{\mathcal P_1^{(\tau)}(M)}{M^s}
=-\frac{\zeta'(s-i\tau)}{\zeta(s+i\tau)}.
\tag{P2}
\]

Let `chi` be a primitive Dirichlet character. Twisting coefficientwise by `chi(M)` gives

\[
\boxed{
F_{\chi,\tau}(s)
:=\sum_{M\ge1}\frac{\chi(M)\mathcal P_1^{(\tau)}(M)}{M^s}
=-\frac{L'(s-i\tau,\chi)}{L(s+i\tau,\chi)}.
}
\tag{P3}
\]

This follows directly by separating `u,v`:

\[
\sum_u \chi(u)\log u\,u^{-(s-i\tau)}=-L'(s-i\tau,\chi),
\qquad
\sum_v\mu(v)\chi(v)v^{-(s+i\tau)}=L(s+i\tau,\chi)^{-1}.
\]

Suppose now that `chi` is the possible primitive real quadratic Landau--Page character and that `L(beta,chi)=0` is a simple real exceptional zero. Then the denominator in (P3) vanishes at

\[
s_0=\beta-i\tau.
\]

Its residue is

\[
\boxed{
\operatorname*{Res}_{s=\beta-i\tau}F_{\chi,\tau}(s)
=-\frac{L'(\beta-2i\tau,\chi)}{L'(\beta,\chi)}.
}
\tag{P4}
\]

At `tau=0`, this is exactly `-1`. Since the exceptional zero is simple, `L'(beta,chi)\ne0`; continuity therefore shows that the residue stays nonzero for all sufficiently small `|tau|`. Thus the exceptional pole is **not** merely a measure-zero `tau=0` artifact.

For a smooth Mellin localizer `V(M/X)`, shifting the Mellin contour across this pole produces the exceptional term

\[
-\frac{L'(\beta-2i\tau,\chi)}{L'(\beta,\chi)}
X^{\beta-i\tau}\widetilde V(\beta-i\tau),
\tag{P5}
\]

subject to the usual contour hypotheses. This is a component statement about the `chi`-twisted projector, not a pointwise formula for the full physical H4 sum.

At `tau=0`, (P3) is the standard exceptional prime channel: `P_1^(0)=Lambda` and the pole corresponds to the familiar `-chi(M)X^beta` secondary term after smoothing.

---

## 3. Same-character Fourier coefficient on `c-an`

Let the possible primitive quadratic character have conductor

\[
D=2^\nu d,\qquad \nu\in\{0,2,3\},
\]

where `d` is odd squarefree. Define the normalized same-character multiplicative Fourier coefficient

\[
\boxed{
J_D(a,c)
:=\frac1{\varphi(D)}
\sum_{x\bmod D}\chi(x)\chi(c-ax).
}
\tag{P6}
\]

Because `chi` is primitive quadratic and `(a,c)=1`, CRT gives an exact product of local factors.

### Odd prime `p|d`

Write `chi_p` for the Legendre symbol modulo `p`. Direct evaluation gives

\[
\boxed{
J_p(a,c)=
\begin{cases}
0,&p\mid a,\\[2mm]
\chi_p(-a),&p\mid c,\\[2mm]
-\chi_p(-a)/(p-1),&p\nmid ac.
\end{cases}}
\tag{P7}
\]

The third line is the quadratic Jacobi sum

\[
\sum_x\chi_p(x)\chi_p(c-ax)=-\chi_p(-a).
\]

Hence an odd conductor prime has exactly three possible roles:

- **slope collision** `p|a`: exact zero;
- **target alignment** `p|c`: full magnitude one;
- **misalignment** `p\nmid ac`: suppression exactly `1/(p-1)`.

### Conductor `4`

For the primitive character `chi_{-4}`,

\[
\boxed{
J_4(a,c)=0
\quad\text{unless }a\text{ is odd and }2\mid c.
}
\tag{P8}
\]

On the nonzero face,

\[
\boxed{
J_4(a,c)=\chi_{-4}(-a)(-1)^{c/2},
}
\tag{P9}
\]

so `|J_4|=1`.

### Conductor `8`

For either primitive quadratic character modulo `8`, `chi_8` or `chi_{-8}`,

\[
\boxed{
J_8(a,c)=0
\quad\text{unless }a\text{ is odd and }4\mid c.
}
\tag{P10}
\]

On the nonzero face,

\[
\boxed{
J_8(a,c)=\chi(-a)(-1)^{c/4},
}
\tag{P11}
\]

again of magnitude one.

Thus the 2-adic factor is not a small analytic loss: it is an **exact zero-or-unit gate**.

---

## 4. Exact zero, sparse, and fully aligned faces

Assume first that none of the exact-zero conditions occurs. Put

\[
u_{\rm mis}:=\prod_{\substack{p\mid d\\p\nmid c}}p.
\]

From (P7)--(P11),

\[
\boxed{
|J_D(a,c)|
=\prod_{p\mid u_{\rm mis}}\frac1{p-1}
=u_{\rm mis}^{-1+o(1)}.
}
\tag{P12}
\]

This gives the hostile classification.

### Exact-zero faces

`J_D(a,c)=0` if:

1. some odd `p|D` divides `a`; or
2. `4|D` but the conductor-4 2-adic alignment fails; or
3. `8|D` but the conductor-8 2-adic alignment fails.

These vanish algebraically, not by averaging.

### Partially misaligned / sparse faces

If all zero gates pass but one or more odd conductor primes fail to divide `c`, the same-character coefficient is suppressed by the explicit product (P12). If the misaligned odd radical grows, this is a genuine sparse factor.

However no uniform fixed power may be asserted merely from (P12): `u_mis` could be bounded or polylogarithmic while a large part of the exceptional conductor divides the fixed target quotient. Thus “not fully aligned” is not automatically “negligible enough for H4.”

### Fully aligned face

The coefficient has magnitude one exactly when every odd conductor prime divides `c` and the appropriate 2-adic divisibility holds. Equivalently,

\[
\boxed{
\frac{D}{(D,2)}\mid c.
}
\tag{P13}
\]

Because `(a,c)=1`, (P13) also forces `(a,D)=1`.

On this face the Fourier statement strengthens to an exact pointwise identity for every integer `n`:

\[
\boxed{
\chi(c-an)=\varepsilon_\chi(a,c)\chi(n),
\qquad |\varepsilon_\chi(a,c)|=1,
}
\tag{P14}
\]

where `epsilon_chi(a,c)=J_D(a,c)`.

The zero sets agree as well: if a conductor prime divides `n`, the same conductor prime divides `c-an`, and conversely.

Thus the fully aligned exceptional character does not merely have a large Fourier coefficient; it **diagonalizes the reflected affine map exactly**.

---

## 5. The physical outer `mu(n)chi(n)` direction is not harmless

Route261's clean H4 row retains the physical outer sign `mu(n)`. On the fully aligned exceptional face, (P14) turns the exceptional reflected character into

\[
\mu(n)\chi(c-an)
=\varepsilon_\chi(a,c)\mu(n)\chi(n).
\tag{P15}
\]

The Dirichlet series of this outer direction is

\[
\boxed{
\sum_{n\ge1}\frac{\mu(n)\chi(n)}{n^s}
=\frac1{L(s,\chi)}.
}
\tag{P16}
\]

Hence the same exceptional zero `beta` gives **another simple pole** at `s=beta`, with residue

\[
\boxed{1/L'(\beta,\chi).}
\tag{P17}
\]

Therefore one may not claim that the physical Möbius sign automatically cancels the exceptional prime mode. On the maximally aligned face it is precisely the pretentious exceptional direction singled out by KMT.

This agrees with the primary KMT statement: their Möbius AP variance must exclude moduli divisible by one possible `q_0`, because Siegel zeros bias the distribution of `mu` in residue classes. Guo's current exceptional-modulus argument likewise organizes all surviving bad branches by one primitive real conductor.

No lower bound for the complete H4 contribution is proved here. The point is narrower: **the available zero-free/KMT deletion cannot simply dispose of the aligned `mu chi` component.**

---

## 6. Fixed-target arithmetic and alignment

In H4,

\[
c=C/g,\qquad a=Bu/g,\qquad (a,c)=1.
\]

The exceptional character is fully aligned precisely when its conductor satisfies (P13) against the fixed target quotient `c`.

Because the Goldbach target is fixed adversarially, one cannot average `c` to make this condition rare. Conversely:

- if an odd exceptional conductor prime enters the slope `a`, the same-character channel is exactly zero;
- if it misses both `a` and `c`, it contributes the explicit `1/(p-1)` suppression;
- if the full reduced conductor divides `c`, the character survives with unit Fourier coefficient and exact affine diagonalization.

This is the correct component-vs-whole distinction. Landau--Page uniqueness gives at most one such primitive real character; **uniqueness alone does not make its physical contribution small.**

---

## 7. Relation to the Guo/KMT good branch

Primary Guo v3, Section 9, proves that all exceptional KMT branches come from one primitive real conductor `q_0` and defines the exceptional shift set by divisibility `q_0|hq` for some small major-arc denominator. Outside that set the KMT main is deleted.

The H4 aligned condition above is a different but compatible arithmetic projection: it asks whether the same exceptional character is an eigenmode of the fixed reflection `n -> c-an`. On the good arithmetic branch of Route251 the inherited condition excludes the exceptional KMT main, but G610's task is precisely to understand what remains when that exceptional character is not absent.

The fully aligned face is therefore a genuine exceptional channel, not an artifact of a positive norm or a union bound.

---

## 8. Provisional hostile verdict

\[
\boxed{\textbf{STRUCTURAL PASS, NO CLOSURE.}}
\]

Independently of the fenced sibling result, the H4 exceptional channel has the following exact anatomy:

1. `chi(M)P_1^(tau)(M)` has Dirichlet series `-L'(s-i tau,chi)/L(s+i tau,chi)`.
2. A simple exceptional zero `beta` creates a pole at `beta-i tau` with residue `-L'(beta-2i tau,chi)/L'(beta,chi)`; it is nonzero throughout a neighborhood of `tau=0`.
3. The same-character coefficient of `chi(c-an)` is the CRT product (P7)--(P11).
4. Exact zero faces occur from conductor/slope collision or bad 2-adic alignment.
5. Partially aligned odd primes pay exactly `1/(p-1)` each.
6. Full alignment is `D/(D,2)|c`, and then `chi(c-an)=epsilon chi(n)` pointwise.
7. The physical outer coefficient becomes `mu(n)chi(n)`, whose Dirichlet series `1/L(s,chi)` has the same exceptional pole.
8. Therefore the fully aligned exceptional face is **not deleted** by the standard KMT/zero-free mechanism and remains a structured open component.
9. No whole-H4 theorem, no Goldbach theorem, and no every-target cancellation statement is proved.

Finite local-factor checks in `checker.py` verify the odd-prime, conductor-4, conductor-8, fully aligned pointwise, and partial-misalignment identities. They are diagnostic only.
