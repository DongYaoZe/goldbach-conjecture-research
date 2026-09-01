# G785 RESULT — localized deletion of unmatched H4 exceptional pole models using DH

Date: 2026-09-01  
Durable child: `goldbach-g785-260901`  
Logical session: `s_a08f1c07cc34fc69ad616d3c`

## Verdict

\[
\boxed{\textbf{POSITIVE ONE-SIDED EXCEPTIONAL-MODEL DELETION / LONG OUTER-ONLY REDUCED, NOT CLOSED}}
\]

G785 combines the exact G734 conductor classification with the quantitative Deuring--Heilbronn repulsion of G735, including the hostile height repair of G756. The main new device is **exact coefficientwise pole centering**: instead of first moving a contour through the literal coupled fixed-target H4 kernel, subtract the unique exceptional pole model directly from the arithmetic coefficient. This is an exact identity before any norm or target averaging.

The resulting component frontier is:

| unmatched branch | G734 exceptional ledger | G785 result |
|---|---:|---|
| projector-only, finite short `v` | projector order 1 | **explicit projector-pole model is arbitrary-log negligible**; pole-centered fixed-reflection remainder survives |
| projector-only, completed long `v` | projector order 1 | **same deletion**; no exceptional pole remains in the remainder |
| outer-only, finite short `v` | moving `n` order 1 | for **nonprincipal** source projector `q_xi>1`, explicit `n`-pole model is arbitrary-log negligible; a possible principal `xi=1` subtype is retained |
| outer-only, completed long `v` | moving `n,v` order 2 | for **nonprincipal** source projector `q_xi>1`, all pieces containing the macroscopic `n`-pole model are arbitrary-log negligible; one `v`-residue × pole-centered-`n` fixed-reflection functional survives; a possible principal `xi=1` subtype is retained |
| matched short | order 2 | **untouched** |
| matched long | order 3 | **untouched** |

Thus projector-only ceases to carry a distinct **exceptional-pole main** after exact centering. The same is proved for the outer-only short branch when its source projector is nonprincipal. For a nonprincipal outer-only completed-long row, the two-pole ledger is genuinely reduced to one explicit `v`-residue functional coupled to a pole-centered macroscopic `n` sequence. Because G734 calls `xi` a primitive real quadratic projector label but does not separately spell out a `q_xi=1` convention, G785 conservatively retains any principal source-projector subtype as a separate ordinary prime-pole survivor rather than deleting it by terminology.

This is **not** a proof that every complete unmatched physical row is `O_A(\log^{-A}N)`: the pole-centered fixed-reflection remainders are not bounded here. The matched exceptional long/short branches are deliberately left separate and unchanged.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Certified starting point

Let

\[
L:=\log N.
\]

G734, with the frozen G716 primitive-label repair, supplies one synchronized primitive real exceptional label

\[
\chi_*,\qquad q_*:=\operatorname{cond}(\chi_*),
\qquad L(\beta_*,\chi_*)=0,
\]

if the global exceptional slot is nonempty. If it is empty, every unmatched exceptional term considered below is empty and there is nothing to prove in G785.

For one real quadratic dangerous-mask descendant,

\[
\eta_d=\operatorname{prim}(\xi\psi_d),
\qquad (d,q_\xi)=1,
\qquad \operatorname{cond}(\eta_d)=q_\xi d.
\tag{785.1}
\]

G734 then gives the exact one-sided alternatives.

### Projector-only

\[
\boxed{\xi=\chi_*,\qquad \eta_d\ne\chi_*},
\qquad
\boxed{q_{\eta}=q_*d>q_*}.
\tag{785.2}
\]

There is one exceptional projector direction and no exceptional moving direction.

### Outer-only

\[
\boxed{\xi\ne\chi_*,\qquad \eta_d=\chi_*},
\qquad
\boxed{q_*=q_\xi d}.
\tag{785.3}
\]

Here `d>1` is the unique odd squarefree complementary conductor factor. It must be supported on the row's dangerous mask primes. In particular, G734 already proves that no outer-only quadratic-mask row exists for `q_*\in\{4,8\}`.

On a coherent target-sharing row write

\[
u=hv,
\qquad
g_h=(Bh,C)=h t_h,
\qquad
a_h=B/t_h,
\qquad
c_h=C/(h t_h).
\tag{785.4}
\]

The physical signs remain exactly

\[
\boxed{\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).}
\tag{785.5}
\]

No later estimate in G785 reuses a `\mu(h)` sign.

The exact auxiliary physical term has the schematic form

\[
\mathcal A_{\xi,d}
=
\int\sum_h B_{\xi,d,h,\tau}
\sum_{v,n}
\mu(v)\eta_d(v)\mu(n)\eta_d(n)
Q_{\xi,\tau}(c_h-a_hvn)
W_{\xi,d,h,\tau}(v,n)
\frac{d\tau}{2\pi},
\tag{785.6}
\]

where

\[
Q_{\xi,\tau}(m):=\xi(m)\mathcal P_1^{(\tau)}(m),
\tag{785.7}
\]

and all physical endpoints, factor/ratio localizers, gcd masks and one-count constraints remain in `B,W`.

**Classification:** frozen exact project input, with G734/G716 hash-validated before reuse.

---

## 2. Why the naive localized-contour shortcut is still forbidden

The primitive projector coefficient is

\[
\mathcal P_1^{(\tau)}(m)
=
\sum_{ab=m}\mu(b)\log a\,(a/b)^{i\tau}.
\tag{785.8}
\]

At the central frequency,

\[
\boxed{\mathcal P_1^{(0)}(m)=(\mu*\log)(m)=\Lambda(m).}
\tag{785.9}
\]

Consequently the literal projector-only fixed-reflection row contains, at `\tau=0`, a prime-weighted fixed-target reflection against a Möbius-character sequence. Merely saying “the moving character is nonexceptional, so shift its contour” does not separate that product.

The directly read primary paper of Lichtman, *Averages of the Möbius function on shifted primes*, explicitly states fixed-shift cancellation of Möbius on shifted primes as a folklore conjecture and proves an **average over the shift**. That theorem is used here only as a guardrail: it cannot be substituted for the fixed adversarial H4 target.

Therefore G785 does **not** claim a source theorem that directly moves the literal two-factor physical contour. The progress below comes from an exact algebraic pole subtraction that changes the singular term into a smooth one-variable weight before applying a one-variable contour theorem.

**Classification:** exact identity + primary-source no-go comparison.

---

## 3. Exact coefficientwise pole-centering lemma

The following elementary observation is the main new structural device.

### Lemma 785.A — coefficientwise removal of a simple pole

Suppose

\[
D(s)=\sum_{m\ge1}\frac{a(m)}{m^s}
\]

has a simple pole at `s=s_0` with residue `r`. Define

\[
\boxed{a^\circ(m):=a(m)-r\,m^{s_0-1}.}
\tag{785.10}
\]

Then, initially in the common half-plane of absolute convergence and hence by meromorphic continuation,

\[
\boxed{
\sum_{m\ge1}\frac{a^\circ(m)}{m^s}
=D(s)-r\,\zeta(s-s_0+1).
}
\tag{785.11}
\]

The two terms on the right have the same residue `r` at `s=s_0`, so the pole cancels.

More importantly for H4, (785.10) is an **exact pointwise coefficient identity**. It may be inserted into (785.6) without moving the fixed target, averaging `N`, discarding an endpoint, or taking a positive norm.

**Classification:** `proved_lemma`.

---

## 4. The two exceptional H4 centering identities

### 4.1 Exceptional projector

For the primitive exceptional character, G610 gives

\[
F_{*,\tau}(s)
:=
\sum_{m\ge1}\frac{Q_{\chi_*,\tau}(m)}{m^s}
=-\frac{L'(s-i\tau,\chi_*)}{L(s+i\tau,\chi_*)}.
\tag{785.12}
\]

Put

\[
s_\tau:=\beta_*-i\tau,
\qquad
c_\tau:=-\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)}.
\tag{785.13}
\]

Then `c_tau` is the exact residue at `s=s_tau`. Define

\[
\boxed{
Q^\circ_{*,\tau}(m)
:=Q_{\chi_*,\tau}(m)-c_\tau m^{\beta_*-i\tau-1}.
}
\tag{785.14}
\]

By Lemma 785.A,

\[
\boxed{
\sum_{m\ge1}\frac{Q^\circ_{*,\tau}(m)}{m^s}
=-\frac{L'(s-i\tau,\chi_*)}{L(s+i\tau,\chi_*)}
-c_\tau\zeta(s-\beta_*+i\tau+1).
}
\tag{785.15}
\]

The distinguished projector pole is gone exactly.

At `\tau=0`, `c_0=-1`, so (785.14) reads

\[
Q^\circ_{*,0}(m)=\chi_*(m)\Lambda(m)+m^{\beta_*-1}.
\tag{785.16}
\]

This formula makes the logic transparent: G785 is **not** proving the fixed-reflection prime--Möbius correlation small; it isolates the explicit exceptional singular model `-m^{\beta_*-1}` and leaves the centered prime remainder visible.

### 4.2 Exceptional moving Möbius sequence

Let

\[
b_*(n):=\mu(n)\chi_*(n),
\qquad
\sum_{n\ge1}\frac{b_*(n)}{n^s}=\frac1{L(s,\chi_*)}.
\tag{785.17}
\]

Put

\[
\boxed{r_*:=\frac1{L'(\beta_*,\chi_*)}},
\qquad
\boxed{b_*^\circ(n):=b_*(n)-r_*n^{\beta_*-1}.}
\tag{785.18}
\]

Then

\[
\boxed{
\sum_{n\ge1}\frac{b_*^\circ(n)}{n^s}
=rac1{L(s,\chi_*)}
-r_*\zeta(s-\beta_*+1),
}
\tag{785.19}
\]

so the distinguished moving pole is canceled exactly.

G785 directly re-read the Tao--Teräväinen primary Siegel-zero argument, which proves in its stated regime

\[
L(s,\chi_*)\gg |s-\beta_*|
\quad\Longrightarrow\quad
\boxed{r_*\ll1.}
\tag{785.20}
\]

Route357's synchronized zero is eventually deep enough to lie in the same local Siegel-zero regime used for this consequence, as already checked in G732.

**Classification:** exact identities; (785.20) primary-literature dependent.

---

## 5. G756's missing contour-height quantifier is supplied for the pole models

Hostile G756 correctly observed that Route278 controls the physical ratio frequency `tau`, not the independent height of a later Mellin/Perron contour. G785 does not reuse `tau` as that height.

G609 proves for the actual H4 smooth factor cells that, in the physical product variable `m` and ratio variable `z`, for every fixed derivative order

\[
\mathfrak N_{R,S}
\ll L^{C_{R,S}}.
\tag{785.21}
\]

Along the affine physical row

\[
M=c-an,
\qquad M\asymp c,
\qquad aY/c\asymp1,
\tag{785.22}
\]

this gives fixed-polylog normalized derivative and variation bounds in the long `n` variable. In the target-sharing coordinates used in (785.6), `a=a_hv` and `c=c_h`.

Multiplying a legal cell by either

\[
M^{\beta_*-i\tau-1}
\qquad\text{or}\qquad
n^{\beta_*-1}
\tag{785.23}
\]

preserves the same type of bound on the material band `|\tau|\le L^{D(A)}`: each normalized derivative costs at most a fixed power of `1+|\tau|`, while `aY/M\asymp1` on support.

Repeated Mellin integration by parts therefore gives, for any requested `B`, a fixed `K=K(A,B)` such that the independent transform can be truncated at

\[
\boxed{T_c=L^K}
\tag{785.24}
\]

with tail `O(L^{-B})` relative to the physical one-count scale. In particular

\[
\boxed{\log T_c=O_{A,B}(\log L)=o(\sqrt L),}
\tag{785.25}
\]

which is stronger than G756's required `O_A(\sqrt L)` height guardrail.

Boundary states where the macroscopic geometry (785.22) fails remain in the already-separated boundary/short-residual reductions; G785 makes no new claim about them.

**Classification:** `proved interface lemma` from hostile-certified G609 localizer seminorms.

---

## 6. Quantitative DH contour lemma at the enlarged rowwise conductors

Route357 gives

\[
\log T_{N,A}=O_A(\sqrt L),
\qquad
\delta_*:=1-\beta_*\ll_A L^{-73/100}.
\tag{785.26}
\]

Benli--Goel--Twiss--Zaman Corollary 1.1, directly re-read in its current v3, says that if a common modulus `Q` contains the exceptional zero and another zero `rho`, then for the relevant range

\[
1-\Re\rho
\ge
\frac{
\log\!\left(
\dfrac{1/16}{\delta_*(10\log Q+\log T+107)}
\right)
}{10\log Q+\log T+107}.
\tag{785.27}
\]

For every character used below we will have

\[
\log Q=O_A(\sqrt L),
\qquad
\log T=O_{A,B}(\log L).
\tag{785.28}
\]

Thus

\[
\delta_*(10\log Q+\log T+107)
\ll_A L^{-23/100},
\]

and hence every zero other than `beta_*` obeys

\[
\boxed{
1-\Re\rho\gg_A\frac{\log L}{\sqrt L}.
}
\tag{785.29}
\]

Take a contour a fixed fraction of this distance inside the zero-free strip. The Hadamard/zero-sum mechanism used explicitly in the directly read KMT primary source gives, on such a contour and at the low height (785.24), reciprocal/log-derivative losses of size at most

\[
\exp(O_A(\sqrt L)).
\tag{785.30}
\]

A quick way to see the scale is the standard local partial-fraction formula: in a unit height band there are `O(\log(qT))` zeros, all at horizontal distance `\gg (\log L)/\sqrt L`; integrating the resulting `L'/L` bound from `\sigma>1` across the zero-free strip costs `O(\log(qT))=O_A(\sqrt L)` in the logarithm. Finite imprimitive Euler factors have smaller cost.

For the numerator `L'` occurring in a nonprincipal projector transform, no stronger theorem is needed: periodicity gives the elementary partial-sum bound `|\sum_{n\le x}\chi(n)|\le q`, and partial summation in `\Re s\ge1/2` yields a crude

\[
|L'(s,\chi)|\ll q(1+|s|)^2,
\tag{785.31}
\]

again only `\exp(O_A(\sqrt L))` at the conductors and heights in (785.28).

On a macroscopic physical one-variable scale

\[
Z=N^{\eta_0+o(1)},\qquad \eta_0>0,
\tag{785.32}
\]

a fixed-fraction shift of (785.29) gains

\[
\boxed{
Z^{-c\log L/\sqrt L}
=
\exp\{-c_A\sqrt L\log L\}.
}
\tag{785.33}
\]

This dominates (785.30)--(785.31), every fixed power of `L`, the material `tau` integration length, and the certified fixed-polylog localizer/cell ledger. Hence for every fixed `B`,

\[
\boxed{
\text{a G609-isolated macroscopic nonexceptional transform in the conductor class (785.28) is }O_B(L^{-B})
}
\tag{785.34}
\]

relative to its physical one-count scale.

This is the source-legal form of the G735/G756 numerical saving actually used below.

---

## 7. Projector-only: the exceptional pole model is now deleted

Assume

\[
\xi=\chi_*,
\qquad \eta:=\eta_d\ne\chi_*.
\tag{785.35}
\]

Insert the exact identity

\[
Q_{\chi_*,\tau}(M)
=c_\tau M^{\beta_*-i\tau-1}+Q^\circ_{*,\tau}(M)
\tag{785.36}
\]

into the literal physical term (785.6), with

\[
M=c_h-a_hvn.
\]

### 7.1 Pole-model term

For fixed legal `(h,v,tau)` the singular model becomes

\[
\boxed{
 c_\tau
 \sum_n \mu(n)\eta(n)
 (c_h-a_hvn)^{\beta_*-i\tau-1}
 W_{h,v,\tau}(n).
}
\tag{785.37}
\]

G734 gives `eta!=chi_*`. G609 gives the uniform smooth seminorms and independent low-height truncation of Section 5. The physical `n` scale is macroscopic on the maintained hard packet. Therefore (785.34) applies.

The scalar `c_tau` does not spoil the saving. From (785.13), (785.20), and the elementary numerator estimate (785.31),

\[
|c_\tau|\le \exp(O_A(\sqrt L))
\tag{785.38}
\]

throughout the material band; this is swallowed by (785.33).

After requesting spare logarithms for the finite cell ledger, mask `\ell^1` cost, `tau` integration and one-count restoration,

\[
\boxed{
\mathcal A_{\mathrm{proj-only,pole}}
=O_A(\mathcal S_{\mathrm{phys}}L^{-A})
}
\tag{785.39}
\]

for every fixed `A`, where `\mathcal S_{\mathrm{phys}}` denotes the corresponding unsigned physical one-count scale of the packet.

The estimate uses the long `n` cancellation once and then restores `v,h` by their physical one-count measure. It does **not** spend the `\mu(v)` sign and then reuse it.

This argument is identical for:

- finite short `v`, because the macroscopic `n` factor already suffices;
- completed long `v`, because no completion of `v` is needed to obtain (785.39).

### 7.2 Centered remainder

The exact remaining term is

\[
\sum_{v,n}
\mu(v)\eta(v)\mu(n)\eta(n)
Q^\circ_{*,\tau}(c_h-a_hvn)W(v,n).
\tag{785.40}
\]

Its distinguished projector pole has been removed by (785.15), and its moving labels are nonexceptional, but it is still a pointwise fixed-reflection product. G785 does **not** infer cancellation in (785.40) from separate one-variable zero-free estimates.

Thus:

\[
\boxed{
\text{projector-only exceptional pole model: DELETED to arbitrary-log precision; complete row: reduced to a pole-centered fixed-reflection core.}
}
\tag{785.41}
\]

This is a genuine strengthening of G734/G735: the missing local height interface is supplied for the singular model without asserting an unavailable theorem for the centered product.

---

## 8. Outer-only: exact progression geometry exposes the nonexceptional projector

Assume

\[
\xi\ne\chi_*,
\qquad \eta_d=\chi_*,
\qquad q_*=q_\xi d,
\tag{785.42}
\]

with `d>1` the odd squarefree dangerous complementary factor.

For fixed `(h,v)` put

\[
\boxed{A:=a_hv.}
\tag{785.43}
\]

Because `(a_h,c_h)=1` and `(v,C)=1`,

\[
\boxed{(A,c_h)=1.}
\tag{785.44}
\]

Moreover

\[
A=\frac{Bu}{g_h}\le Bu=q_{\rm orig}\le Q_{\partial,A_0},
\qquad
\log A=O_{A_0}((\log\log N)^4).
\tag{785.45}
\]

Under the substitution

\[
m=c_h-An,
\tag{785.46}
\]

the physical `n`-sum becomes a smooth sum over the single reduced progression

\[
\boxed{m\equiv c_h\pmod A.}
\tag{785.47}
\]

Character orthogonality is therefore exact:

\[
1_{m\equiv c_h\bmod A}
=
\frac1{\varphi(A)}
\sum_{\theta\bmod A}\overline\theta(c_h)\theta(m)
\quad\text{on the progression support.}
\tag{785.48}
\]

No target averaging is involved.

### Lemma 785.B — nonprincipal outer-only progression twists cannot recreate the exceptional or principal projector

Assume here `q_\xi>1`, i.e. the source-facing quadratic projector is nonprincipal. Then every primitive inducing character of `xi theta`, with `theta mod A`, is distinct from both `chi_*` and the principal character.

**Exceptional exclusion.** Every prime in `d` is dangerous, so G734 gives

\[
(d,Aq_\xi c_h)=1.
\tag{785.49}
\]

But `chi_*=xi psi_d` has conductor `q_\xi d`; a twist whose modulus divides `A` cannot manufacture the missing conductor factor `d`.

**Principal exclusion.** Projector coherence gives

\[
\frac{q_\xi}{(q_\xi,c_h)}\in\{1,2\}.
\tag{785.50}
\]

Hence every odd conductor prime of `xi` lies in `c_h`, while `(A,c_h)=1`; a character modulo `A` cannot cancel those local components. If the quadratic conductor is `4` or `8`, (785.50) forces `c_h` to contain respectively enough 2-primary conductor to make `A` odd, so a modulus-`A` twist cannot cancel the 2-primary component either.

The same argument survives the certified finite label-preserving mask collar: the other dangerous mask primes are disjoint from `d` and `q_\xi`, and imprimitive presentation only adds finite Euler factors.

Therefore every actual projector character created by (785.48) is a nonprincipal label different from `chi_*`.

**Guardrail.** G734 uses the phrase “primitive real quadratic projector label” but does not separately state whether conductor `1` is excluded by convention. Therefore G785 makes no terminological inference: if an `xi=1` outer-only source mode is present, it carries the ordinary zeta/prime pole and is **not** deleted by Lemma 785.B or by DH.

**Classification:** `proved_lemma` from G734/G716 conductor support + exact row geometry.

### 8.1 Enlarged conductors remain in the DH scale

For any twist in (785.48),

\[
q_{\operatorname{prim}(\xi\theta)}\le q_\xi A
\tag{785.51}
\]

up to the already-certified finite local collar. Since `\log q_\xi=O_A(\sqrt L)` and (785.45) is `o(\sqrt L)`, the pairwise common modulus with `q_*` still satisfies

\[
\boxed{\log [q_*,q_{\operatorname{prim}(\xi\theta)}]=O_A(\sqrt L).}
\tag{785.52}
\]

Also `\delta_*\log Q\to0`, so the same exceptional zero satisfies the hypothesis of the explicit DH corollary at this enlarged pairwise modulus. Thus (785.29)--(785.34) apply uniformly to every twist.

The `1/\varphi(A)` factor in (785.48) exactly normalizes the `\varphi(A)` character family; bounding the individual transforms uniformly does not create an `A`-sized loss.

---

## 9. Outer-only finite short `v`: nonprincipal-projector pole model is deleted

Assume `q_\xi>1`. On the finite short-`v` branch there is only one moving exceptional direction, the macroscopic `n` sequence `b_*(n)`.

Insert

\[
b_*(n)=r_*n^{\beta_*-1}+b_*^\circ(n).
\tag{785.53}
\]

The explicit pole model is

\[
\boxed{
 r_*\sum_n n^{\beta_*-1}
 Q_{\xi,\tau}(c_h-a_hvn)W(n).
}
\tag{785.54}
\]

Use `m=c_h-An` and (785.48). Each character component is a smooth one-variable projector transform

\[
\sum_m (\xi\theta)(m)\mathcal P_1^{(\tau)}(m)\,\mathcal W(m),
\tag{785.55}
\]

whose Dirichlet series, after primitive induction and finite Euler factors, is

\[
-\frac{L'(s-i\tau,\operatorname{prim}(\xi\theta))}
       {L(s+i\tau,\operatorname{prim}(\xi\theta))}.
\tag{785.56}
\]

Lemma 785.B excludes both the exceptional label and the principal label. Sections 5--6 therefore give arbitrary-log decay uniformly. Since `r_*\ll1`,

\[
\boxed{
\mathcal A_{\mathrm{outer-only,short,pole}}
=O_A(\mathcal S_{\mathrm{phys}}L^{-A}).
}
\tag{785.57}
\]

The exact remainder

\[
\sum_n b_*^\circ(n)
Q_{\xi,\tau}(c_h-a_hvn)W(n)
\tag{785.58}
\]

has no distinguished `n` pole but is still a centered fixed-reflection correlation and is not estimated here.

Hence, for the nonprincipal-projector subtype,

\[
\boxed{
\text{outer-only short exceptional pole model: DELETED; complete short row: reduced to a pole-centered fixed-reflection core.}
}
\tag{785.59}
\]

If `xi=1` is admitted as a separate source-projector subtype, (785.56) has an ordinary principal zeta/prime pole rather than a DH-repelled nonprincipal denominator. G785 retains that subtype as an **OPEN ordinary-prime-pole survivor**.

---

## 10. Outer-only completed long `v`: nonprincipal-projector double pole reduced to one residue functional

Assume again `q_\xi>1`. On a legally completed long-`v` branch both moving coefficients are

\[
b_*(v)b_*(n).
\]

Use the exact centering (785.18) in both variables:

\[
\boxed{
\begin{aligned}
b_*(v)b_*(n)
={}&r_*^2v^{\beta_*-1}n^{\beta_*-1}\\
&+r_*b_*^\circ(v)n^{\beta_*-1}\\
&+r_*v^{\beta_*-1}b_*^\circ(n)\\
&+b_*^\circ(v)b_*^\circ(n).
\end{aligned}}
\tag{785.60}
\]

### 10.1 Terms containing the macroscopic `n` pole model

The first and second lines of (785.60) contain `n^{\beta_*-1}`. For every fixed physical `v`, the exact progression argument of Sections 8--9 applies. It does not matter whether the external `v` coefficient is `v^{\beta_*-1}` or `b_*^\circ(v)`: the saving is obtained in the macroscopic `n`/reflected-projector transform first, and `v` is then restored once by the physical one-count measure.

Therefore

\[
\boxed{
\text{both long outer-only pieces containing the }n\text{-pole model are arbitrary-log negligible.}
}
\tag{785.61}
\]

### 10.2 The surviving `v`-only residue functional

The third line of (785.60) gives

\[
\boxed{
\mathcal R_{v\text{-res}}
=
 r_*\int\sum_{h,v,n}
 v^{\beta_*-1}b_*^\circ(n)
 Q_{\xi,\tau}(c_h-a_hvn)
 W_{h,v,\tau}(n)
 \frac{d\tau}{2\pi},
}
\tag{785.62}
\]

with the exact physical signs/local factors outside the displayed centered coefficient retained as in (785.6).

This is the genuine unmatched long survivor. The macroscopic `n` direction is now pole-centered, but the fixed-reflection product with the projector remains. One cannot simply reverse the Section 9 argument and sum the projector in `v`: frozen G732 shows the physical long-`v` scale is only subpower,

\[
\log V=O_A((\log\log N)^4),
\tag{785.63}
\]

and fixing `n` makes the corresponding progression modulus contain the macroscopic `n` scale. Its logarithm is then no longer `O(\sqrt L)`, so the pairwise DH substitution used in (785.52) is not available from the inherited exceptional-depth information. More basically, the number of physical `v` points is too short for the same macroscopic contour gain.

No audited source bounds (785.62) with arbitrary logarithmic saving.

### 10.3 Fully centered remainder

The fourth line gives

\[
\boxed{
\mathcal R_{\mathrm{cent}}
=
\int\sum_{h,v,n}
 b_*^\circ(v)b_*^\circ(n)
 Q_{\xi,\tau}(c_h-a_hvn)
 W_{h,v,\tau}(n)
 \frac{d\tau}{2\pi}.
}
\tag{785.64}
\]

Both distinguished moving poles are removed, but the fixed-reflection correlation remains analytically open.

Thus the exact completed-long conclusion is

\[
\boxed{
\text{G734 outer-only order }2
\quad\longrightarrow\quad
\text{one explicit }v\text{-residue functional }(785.62)
+\text{ fully centered remainder }(785.64).
}
\tag{785.65}
\]

The original two-pole unmatched exceptional wall is strictly reduced, but not erased.

As in Section 9, a possible principal `xi=1` outer-only long subtype is not covered by the DH projector argument and remains separately OPEN.

---

## 11. Matched exceptional long and short branches remain separate

G785 never applies the one-sided centering argument to

\[
\xi=\eta=\chi_*.
\]

Therefore:

- the matched finite short-`v` synchronized main remains the separate theorem target inherited from G709/G716;
- the matched completed long-`v` exceptional continuation, including the corrected third-pole issue studied in G732, remains separate and untouched.

No conclusion about either matched branch is inferred from the unmatched deletions above.

\[
\boxed{\text{matched short: OPEN; matched long: OPEN.}}
\tag{785.66}
\]

---

## 12. What was actually gained

The distinction between a **whole physical row** and its **exceptional singular increment** is essential.

### G785 proves

1. coefficientwise projector-pole centering is an exact legal operation;
2. coefficientwise moving-pole centering is an exact legal operation;
3. G609's physical smooth cells supply the independent polylog Mellin height missing in G756, once the pole model has become a smooth one-variable weight;
4. DH then gives enough separation to beat all conductor/localizer costs on the macroscopic isolated direction;
5. projector-only pole model is arbitrary-log negligible on both short and long `v`;
6. for outer-only rows with nonprincipal source projector `q_xi>1`, the short `n`-pole model is arbitrary-log negligible;
7. for outer-only completed long `v` with `q_xi>1`, every term containing the macroscopic `n` pole model is arbitrary-log negligible;
8. the surviving long one-sided residue is precisely (785.62), not the original double-pole functional.

### G785 does not prove

1. the pole-centered fixed-reflection remainders (785.40), (785.58), (785.64) are small;
2. the long `v`-only residue functional (785.62) is small;
3. a fixed-target prime--Möbius reflection theorem;
4. a whole-H4 arbitrary-log estimate;
5. any deletion of the matched short/long exceptional mains;
6. any DH deletion of a possible principal outer-only source-projector subtype `xi=1`.

This is the source-safe meaning of “finish localized deletion using DH”: **finish the deletion wherever the exceptional singular model can be made into one isolated macroscopic factor without destroying the physical kernel, and stop exactly where a centered fixed-reflection product remains.**

---

## 13. Claim-status ledger

| Claim | G785 status |
|---|---|
| G734 exact projector-only/outer-only conductor split | **frozen/hash-validated input** |
| G735 DH width | **primary theorem + hostile G756 repair rechecked** |
| global one exceptional label | **frozen input + FMT primary Landau--Page directly re-read** |
| coefficientwise simple-pole centering (785.10)--(785.11) | **proved_lemma** |
| exceptional projector centering (785.14)--(785.15) | **proved_lemma** |
| exceptional moving centering (785.18)--(785.19) | **proved_lemma** |
| `1/L'(beta_*,chi_*) << 1` | **primary-literature application directly re-read** |
| independent `T_c=L^K` for explicit pole-model weights | **proved from hostile-certified G609 seminorm ledger** |
| DH contour cost dominated by macroscopic geometric gain | **proved analytic consequence with KMT primary contour mechanism** |
| projector-only pole model, short `v` | **arbitrary-log negligible** |
| projector-only pole model, long `v` | **arbitrary-log negligible** |
| complete projector-only physical row | **NOT proved small; reduced to centered core** |
| outer-only progression twist can recreate `chi_*` when `q_xi>1` | **NO, proved conductor exclusion** |
| outer-only progression twist can become principal when `q_xi>1` | **NO, proved coherence exclusion** |
| possible principal source-projector mode `xi=1` | **NOT COVERED / retain if present** |
| outer-only short `n`-pole model, `q_xi>1` | **arbitrary-log negligible** |
| complete outer-only short physical row | **NOT proved small; reduced to centered core** |
| outer-only long terms containing `n` pole model, `q_xi>1` | **arbitrary-log negligible** |
| outer-only long `v`-only residue (785.62) | **OPEN** |
| outer-only long fully centered remainder | **OPEN** |
| matched finite short branch | **untouched / OPEN** |
| matched completed long branch | **untouched / OPEN** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 14. Primary/project provenance

### Frozen/project inputs

- `00_RESEARCH_PROTOCOL.md` SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G785.md` SHA-256 `bed876c18aa4f0bf43ad4903fdceeee0b08ea7d3637c6fdeba8a8c8bb3d140e5`.
- G734 RESULT SHA-256 `e07837449a555f658af52bf5c13e7da4e476cff5a7404c1828f899d0b94eb8cf`; sidecar matched.
- G735 RESULT SHA-256 `706aa72ea527bb782d3df9e5c417a4d11bd38ad5561bba56612d608ec4499832`; sidecar matched.
- G756 RESULT SHA-256 `c64054ca37afeb3b356aaaaf23dfd89ee5ca4aa27e46dbb2a1d23c026bfe1565`; sidecar matched.
- G716 RESULT SHA-256 `c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371`.
- G609 RESULT SHA-256 `40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364`.
- Route278 SHA-256 `38e4d89bea102da4ed496c7a4a9b89406ee570a193298c2a1eb09937998b312a`.
- G732 RESULT SHA-256 `21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258`.

### Primary sources directly read

1. Ford--Maynard--Tao, *Chains of large gaps between primes*, preserved text SHA-256 `91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803`; Lemma 2.1 used for the Landau--Page uniqueness framework.
2. Kübra Benli, Shivani Goel, Henry Twiss, Asif Zaman, *Explicit Deuring--Heilbronn phenomenon for Dirichlet L-functions*, current cached arXiv:2410.06082v3, SHA-256 `679af7661a8f76c082e70bbc0bc36b8785ec08e6dc02dd9fbe28d41298fa771f`; Corollary 1.1 used quantitatively.
3. Klurman--Mangerel--Teräväinen `linnik.tex`, SHA-256 `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`; zero-free contour/log-derivative mechanism used for the analytic-cost ledger.
4. Tao--Teräväinen `sieve.tex` from the preserved 2107.02158 source; directly checked the local Siegel-zero estimate yielding `1/L'(beta_*,chi_*) << 1`.
5. Jared Duker Lichtman, *Averages of the Möbius function on shifted primes*, preserved source SHA-256 `034e3f3a69d4a0f9c15f8746c13992c9aa55ab5ea379680ed892573e778cb526`; comparison/no-go only, never used as a fixed-target theorem.

No withdrawn or corrected result is used positively. No target averaging was introduced.

---

## Parent-facing reusable statement

> **G785 unmatched exceptional localization reduction.** Start from G734's exact one-sided conductor split and G735/G756's quantitative DH repulsion. Instead of performing an unjustified contour shift through the literal fixed-reflection H4 kernel, subtract the unique simple pole coefficientwise. For the exceptional projector, `Q_{*,tau}(m)=c_tau m^{beta_*-i tau-1}+Q^circ_{*,tau}(m)` exactly; for the exceptional moving sequence, `mu(n)chi_*(n)=r_*n^{beta_*-1}+b_*^circ(n)` exactly. The distinguished poles cancel in the Dirichlet series of the centered coefficients. G609's mixed physical seminorms then give an independent polylogarithmic Mellin height for the explicit smooth pole models, repairing G756's height quantifier. DH supplies zero separation `>>(log log N)/sqrt(log N)` and macroscopic geometric decay `exp(-c sqrt(log N) log log N)`, which dominates conductor and contour costs. Consequently the projector-only pole model is arbitrary-log negligible on both short and long `v`. For outer-only rows with nonprincipal source projector `q_xi>1`, changing `m=c_h-a_hvn` exposes only nonprincipal, nonexceptional projector twists on the progression `m==c_h mod a_hv`: G734's complementary conductor `q_*=q_xi d` and dangerous-prime coprimality prevent recreation of `chi_*`, while projector coherence prevents a principal twist. Hence the outer-only short `n`-pole model is arbitrary-log negligible, and on completed long `v` every piece containing the macroscopic `n` pole model is likewise deleted. The exact nonprincipal long survivor is a single `v^{beta_*-1}` residue weight against the pole-centered `n` sequence and the fixed-reflection projector, plus a fully centered remainder. If a conductor-1 principal source projector is admitted by convention, G785 retains it separately because its projector has the ordinary zeta/prime pole. The matched finite-short and completed-long exceptional branches are untouched. H4 and binary Goldbach remain open.
