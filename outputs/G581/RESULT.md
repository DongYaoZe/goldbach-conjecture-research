# G581 RESULT — exact all-τ primitive collapse for centered H4 and the surviving fixed-target theorem

Date: 2026-08-31
Durable child: `goldbach-g581-260831`

## Verdict

**PROVED STRUCTURAL COMPONENT DELETION + SHARPENED CENTERED THEOREM TARGET; WHOLE GOOD-BRANCH H4 REMAINS OPEN.**

G581 finds a new exact simplification of the G552/G567/G568 heavy-`d=1` H4 interface.

Let

\[
q=Bu,\qquad g=(q,C),\qquad q=ga,\qquad C=gc,
\]

and for the reflected variable put

\[
m=C-qn=gM,\qquad M=c-an.
\]

Then `(a,c)=1`, hence `(a,M)=1`. For the ratio-Mellin projector

\[
\mathcal P_q^{(\tau)}(m)
:=
\sum_{kE=m\atop(k,q)=1}
\mu(E)(\log k)(k/E)^{i\tau},
\]

G581 proves for **every real `τ`** the exact identity

\[
\boxed{
\mathcal P_q^{(\tau)}(gM)
=
\mathbf 1_{\mu^2(g)=1}
\mathbf 1_{(M,g)=1}
\mu(g)g^{-i\tau}
\mathcal P_1^{(\tau)}(M).
}
\tag{581.1}
\]

This holds before reassembling dyadic `(k,E)` factor cells. Therefore:

- if `g=(Bu,C)` is nonsquarefree, the **entire physical H4 ratio-Mellin row vanishes identically**;
- if `g` is squarefree but `(C/g-(Bu/g)n,g)>1`, that physical `n`-row also vanishes identically;
- every survivor is transported exactly to the primitive `q=1` ratio projector, with multiplier `mu(g)g^{-iτ}` and the physical `E`-localizer rescaled by `g`.

This is a genuine H4 component deletion, stronger than an arbitrary-log estimate, and it is uniform in the complete material `τ`-range.

However, the surviving good-arithmetic core is still unresolved. At `τ=0`, (581.1) becomes

\[
\boxed{
\mathcal P_q^{(0)}(gM)
=
\mathbf 1_{\mu^2(g)=1,(M,g)=1}
\mu(g)\Lambda(M),
}
\tag{581.2}
\]

so the required uniform theorem still contains the fixed-target reflected Möbius--prime correlation

\[
\sum_n\mu(n)\Lambda(c-an),
\qquad (a,c)=1,
\]

as an exact subcase. No audited unconditional theorem gives arbitrary-log cancellation for it.

Goldbach remains **OPEN**.

---

## 1. Exact proof of the all-τ collapse

Take one nonzero term in `P_q^(τ)(gM)`. Then

\[
kE=gM,\qquad (k,q)=1,\qquad \mu(E)\ne0.
\]

Thus `E` is squarefree and `(k,g)=1`. Every prime dividing `g` must therefore occur in `E`.

If `p^2|g`, only one copy of `p` can occur in squarefree `E`; another copy must occur in `k`, contradicting `(k,g)=1`. Hence nonsquarefree `g` gives no term at all.

Assume now that `g` is squarefree. Every prime of `g` occurs in `E`, so write

\[
E=gE'.
\]

If some `p|g` also divides `M`, then `gM` contains at least two copies of `p`; one is in `E` and another must again occur in `k`, contradiction. Hence `(M,g)=1` is necessary.

Conversely, when `g` is squarefree and `(M,g)=1`, the map

\[
(k,E'):\ kE'=M
\quad\longleftrightarrow\quad
(k,E=gE'):\ kE=gM
\]

is a bijection on nonzero Möbius support. Since

\[
(a,M)=1,\qquad (g,M)=1,
\]

one automatically has `(k,q)=1`. Finally,

\[
\mu(gE')=\mu(g)\mu(E'),
\qquad
(k/(gE'))^{i\tau}=g^{-i\tau}(k/E')^{i\tau},
\]

which proves (581.1).

**Classification:** `proved_lemma`.

### Physical-cell form

For arbitrary smooth dyadic localizers `W_K,W_Q`, the same argument gives

\[
\begin{aligned}
&\sum_{kE=gM\atop(k,q)=1}
\mu(E)(\log k)(k/E)^{i\tau}W_K(k)W_Q(E)\\
&=\mathbf 1_{\mu^2(g)=1,(M,g)=1}
\mu(g)g^{-i\tau}
\sum_{kE'=M}
\mu(E')(\log k)(k/E')^{i\tau}W_K(k)W_Q(gE').
\end{aligned}
\tag{581.3}
\]

Thus the zero statements above are not created by cancellation between distinct factor cells.

A finite diagnostic checked (581.1) for 35,136 small `(q,C,n,τ)` tuples, with `τ∈{0,0.17,1,-0.73}`, and found zero failures. The proof, not the finite computation, is the basis of the claim.

---

## 2. Relation to G568: its primitive collapse becomes exact

G568 expanded the completed `τ=0` coprime projector as a divisor correction and proved that nonprimitive `r<g` contributions were prime-power sparse and therefore fixed-power negligible.

Equation (581.2) is stronger. After the complete divisor correction and endpoint term are algebraically recombined, the result is exactly

\[
\mathbf 1_{g\ {m squarefree},(M,g)=1}\mu(g)\Lambda(M).
\]

Hence the nonprimitive pieces need not be carried as a residual analytic error in the completed projector: their total contribution is already encoded in the exact support/cancellation identity (581.2).

This sharpening also survives the ratio-Mellin localization by (581.3).

**Classification:** `proved_lemma / strengthening of G568 structural reduction`.

---

## 3. Centering and primitive collapse do not commute coefficientwise

G567 defines the ordinary ratio-twisted principal density

\[
\Pi_{q,\tau}(x)
=\frac{\varphi(q)}q\,\mathfrak p_\tau(x),
\]

where

\[
\mathfrak p_\tau(x)
=x^{i\tau}(a_\tau\log x+b_\tau),
\quad
a_\tau=\frac1{\zeta(1+2i\tau)},
\quad
b_\tau=\left(\frac1\zeta\right)'(1+2i\tau),
\]

with continuous limit `p_0(x)=1`. Its centered coefficient is

\[
\mathcal R_q^{(\tau)}(x)
=\mathcal P_q^{(\tau)}(x)-\Pi_{q,\tau}(x).
\]

Put

\[
I_g(M)=\mathbf 1_{\mu^2(g)=1,(M,g)=1}.
\]

Then (581.1) gives exactly

\[
\boxed{
\mathcal R_{ga}^{(\tau)}(gM)
=I_g(M)\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M)
-\frac{\varphi(ga)}{ga}\mathfrak p_\tau(gM).
}
\tag{581.4}
\]

If one instead collapses first and naively substitutes the `q=1` centered coefficient

\[
\mathcal R_1^{(\tau)}(M)
=\mathcal P_1^{(\tau)}(M)-\mathfrak p_\tau(M),
\]

there is a nonzero commutator:

\[
\boxed{
\begin{aligned}
\mathcal C_{g,a,\tau}(M)
={}&I_g(M)\mu(g)g^{-i\tau}\mathfrak p_\tau(M)\\
&-\frac{\varphi(ga)}{ga}\mathfrak p_\tau(gM).
\end{aligned}
}
\tag{581.5}
\]

Already at `τ=0,g=1`, this is

\[
1-\frac{\varphi(a)}a,
\]

so naive commutation is false even on the cleanest face.

The safe formulation is therefore either:

1. center at the original physical `q=Bu` exactly as G567 does, or
2. after the collapse retain the transported center
   \[
   \boxed{
   \widetilde{\mathcal R}_{g,a,\tau}(M)
   :=I_g(M)\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M)
   -\frac{\varphi(ga)}{ga}\mathfrak p_\tau(gM).
   }
   \tag{581.6}
   \]

G567 already proved that the complete original `q`-level density contributes

\[
O_{A,D}(XY(\log N)^{-A})
\]

against the surviving outer Möbius sum, uniformly for material `|τ|<=log^D N`. Thus globally, up to that proved error, the hard problem may be stated using the first term of (581.6). This is a **global equivalence**, not coefficientwise recentering.

**Classification:** noncommutation and (581.4)--(581.6) are `proved_lemma`; the principal-density deletion imported from G567 is `proved_lemma / literature-dependent on Lee--Leong`.

---

## 4. Good arithmetic versus the exceptional branch

Let `q0` be Guo/KMT's possible unique primitive real exceptional conductor and set

\[
\rho_C=\frac{q_0}{(q_0,C)}.
\]

### Good branch

If

\[
\boxed{\rho_C>\Omega,}
\tag{581.7}
\]

then for every `g|C`,

\[
\frac{q_0}{(q_0,C/g)}
\ge
\frac{q_0}{(q_0,C)}
>\Omega.
\tag{581.8}
\]

Hence every primitive target `c=C/g` surviving (581.1) is still outside Guo's exceptional set. In the actual Guo/KMT progression-Fourier calls there is no real-character main.

This is an arithmetic cleanup, not a global zero-free assumption for every auxiliary modulus that a different dispersion proof might introduce.

### Bad branch

If `rho_C<=Omega`, the heavy target can itself be exceptional. G567's character transform has an explicit possible exceptional-zero pole, and G552 showed that an aligned quadratic exceptional phase can be coherent on the affine fiber. G581 therefore retains a possible

\[
M_{\rm exc}^{(\tau)}(C)
\]

in any full theorem statement. It is not removed by ordinary centering and is not assumed to cancel against `mu(u)` or `mu(n)`.

**Classification:** good-branch propagation is `proved_lemma` from Guo's exact exceptional-set structure; bad-branch main is `open/explicitly retained`.

---

## 5. Exact remaining good-branch τ-uniform theorem

For each physical `u`, define

\[
g=(Bu,C),\qquad a=Bu/g,\qquad c=C/g,
\qquad M=c-an.
\]

On the Guo/KMT good branch, a sufficient physical centered theorem is:

for every fixed `A,D`, uniformly over the inherited legal H4 tensor and

\[
|\tau|\le(\log N)^D,
\]

prove

\[
\boxed{
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)
\widetilde{\mathcal R}_{g,a,\tau}(c-an)
W_\tau(u,n)
\ll_{A,D}XY(\log N)^{-A}.
}
\tag{581.9}
\]

Using G567's proved ordinary-density deletion, (581.9) is globally equivalent up to arbitrary-log error to

\[
\boxed{
\begin{aligned}
&\sum_{u\asymp X}
\mu(u)\mu(g)g^{-i\tau}
\sum_{n\asymp Y}
\mu(n)
\mathbf 1_{\mu^2(g)=1,(c-an,g)=1}\\
&\hspace{42mm}\times
\mathcal P_1^{(\tau)}(c-an)W_\tau(u,n)
\ll_{A,D}XY(\log N)^{-A}.
\end{aligned}
}
\tag{581.10}
\]

At `τ=0`,

\[
\mathcal P_1^{(0)}=\Lambda,
\]

so the clean `g=1` face of (581.10) is exactly

\[
\boxed{
\sum_{n\asymp Y}\mu(n)\Lambda(c-an)W(n),
\qquad (a,c)=1,
}
\tag{581.11}
\]

with `c` fixed and adversarial.

Therefore the ratio twist does not hide the old obstruction: any theorem uniform on the full material `τ`-range must solve the fixed-target reflected Möbius--prime subcase at `τ=0`.

For `τ!=0`, G567's exact identity

\[
\mathcal P_1^{(\tau)}=\Lambda_\tau*h_\tau
\]

introduces equations

\[
b\ell+an=c
\]

with a divisor-bounded but nonsparse coefficient `h_tau(b)`. This changes factorization/slopes, not the fixed determinant `c`, and supplies no known replacement for (581.11).

**Classification:** (581.9)--(581.10) are the sharpened `open` theorem target.

---

## 6. A genuine arbitrary-log Type-I subcomponent can be removed before Cauchy

G581 also tested the requested Vaughan/Heath--Brown direction without first discarding `mu(n)`.

Murty--Vatwani Proposition 3 (quoting Siebert--Wolke Corollary 1) states that for every `A` there exists `B` such that

\[
\sum_{d\le Y^{1/2}/(\log Y)^B}
\max_{r\pmod d}\max_{z\le Y}
\left|\sum_{n\le z\atop n\equiv r(d)}\mu(n)\right|
\ll_A Y(\log Y)^{-A}.
\tag{581.12}
\]

It yields the following direct lemma.

### Lemma G581.B — small-modulus Möbius Type-I deletion

Fix `(a,c)=1`. Let

\[
D\le Y^{1/2}/(\log Y)^B.
\]

Suppose `|alpha_d|<=log^C N` and each smooth `W_d` has polylogarithmically bounded supremum and normalized total variation. Then, for `B=B(A,C)` sufficiently large,

\[
\boxed{
\sum_{d\le D}\alpha_d
\sum_{n\asymp Y\atop d\mid(c-an)}
\mu(n)W_d(n)
\ll_A Y(\log N)^{-A}.
}
\tag{581.13}
\]

Indeed `d|(c-an)` forces `(a,d)=1` because `(a,c)=1`, so it picks the single residue

\[
n\equiv c\bar a\pmod d.
\]

Partial summation reduces each smooth interval to the maximal endpoint in (581.12), and the polylog coefficient/variation loss is absorbed by increasing the source logarithmic exponent.

This deletes, for example, bounded/polylog-coefficient small-divisor Type-I pieces exposed by opening the prime factor before Cauchy. The material factor `(c-an)^{iτ}` has only polylogarithmic normalized derivative loss for `|τ|<=log^D N`, so it does not change this conclusion on such a piece.

**Guardrail:** (581.13) does **not** prove that every divisor-bounded Vaughan/Heath--Brown component is polylog-bounded after grouping, and it does not touch the balanced Type-II core. No whole-H4 or whole-Vaughan deletion is claimed from it.

**Classification:** `literature-dependent proved component lemma`.

---

## 7. Current-theorem audit of the balanced survivor

### Assing--Blomer--Li

The primary ABL source was read directly.

- Theorem `thm-a` estimates `Lambda(n) tau(sigma n+f)`.
- Theorem `hooley` allows `(chi_1*chi_2)` for two fixed primitive characters of polylogarithmic conductor.
- Theorem `thm-dr` permits arbitrary coefficients only after the specific dispersion/Kuznetsov transformation has produced its reciprocal Kloosterman phase.
- Proposition `TypeII` treats divisor-bounded coefficients inside an **averaged prime-progression discrepancy** after the corresponding dispersion architecture.

None is a black-box pre-Cauchy estimate for

\[
\mu(n)\Lambda(c-an)
\]

at one fixed adversarial `c`. Applying a positive Cauchy first spends precisely the Möbius sign whose cancellation is required.

### Lichtman

Lichtman's primary theorem averages an additive shift `h`. In H4, `c` stays fixed while `u` changes the slope `a`. That is not the theorem's averaging variable. The structural range also allows a very short/subpower `u`-family, so no uniform theorem can rely on a long slope average.

### Guo/KMT

The good branch removes the possible exceptional character from their specific short-AP/progression-Fourier variance calls. It does not turn the fixed additive product in (581.11) into a multiplicative/AP mean. The missing estimate remains a coupled fixed-target Type-II problem.

### Positive dispersion

After the first square/Cauchy, the self-diagonal is already at the natural scale and the outer `mu(n)` sign has disappeared. Current Kloosterman estimates can be strong on transformed off-diagonals, but no audited interface compensates for a natural-scale positive diagonal strongly enough to give arbitrary logarithmic saving in (581.10).

### Pretentious/two-Möbius methods

Current KMT/Chowla technology supplies AP/short-interval variance or translation-averaged correlations. It does not prove the fixed reflection at `τ=0`. Mangerel's primary fixed-reflection Liouville theorem itself proves only

\[
\left|\sum_{n<N}\lambda(n)\lambda(N-n)\right|<N-1,
\]

not `o(N)`, and has no prime/projector localization. It therefore cannot close (581.11).

**Verdict:** no audited current theorem closes the balanced survivor.

---

## 8. Reusable statements

### Proposition G581.A — physical all-τ primitive-collapse lemma

For `q=ga`, `C=gc`, `(a,c)=1`, `M=c-an>0`, any real `τ`, and arbitrary factor localizers,

\[
\mathcal P_q^{(\tau)}(gM)
=
\mathbf 1_{g\ {m squarefree},(M,g)=1}
\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M),
\]

with the exact localized version (581.3). The forbidden supports vanish term-by-term.

### Proposition G581.B — centering commutator

The original q-level center and primitive collapse satisfy (581.4), and recentering at q=1 introduces exactly the commutator (581.5). Thus centering and collapse are not coefficientwise interchangeable.

### Proposition G581.C — good-branch theorem target

After G567's ordinary-density deletion and G581.A, the precise remaining good-branch physical theorem is (581.10), uniformly in material `τ`. Its `τ=0,g=1` subcase is the fixed reflected Möbius--prime sum (581.11).

### Proposition G581.D — small-modulus Type-I deletion

The Möbius-BV estimate (581.12) implies the arbitrary-log Type-I component estimate (581.13), provided the exposed modulus is root-minus-logs and its grouped coefficient/localizer has only polylogarithmic loss.

---

## Primary-source ledger

- Jizhou Guo, *Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*, arXiv:2608.23500v3. Cached primary source `outputs/G520/sources/guo_src/`; Sections 8--9 inspected directly.
- Oleksiy Klurman, Alexander P. Mangerel, Joni Teräväinen, *Multiplicative functions in short arithmetic progressions*, arXiv:1909.12280 / Proc. LMS 127 (2023). `outputs/G238/sources/kmt/mainthms.tex`, SHA-256 `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.
- Edgar Assing, Valentin Blomer, Junxian Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915. `literature/assing_blomer_li_2005.13915.tex`, SHA-256 `5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`.
- Jared Duker Lichtman, *Averages of the Möbius function on shifted primes*. Primary TeX SHA-256 `034e3f3a69d4a0f9c15f8746c13992c9aa55ab5ea379680ed892573e778cb526`.
- Alexander P. Mangerel, *On a Goldbach-type problem for the Liouville function*. Primary TeX SHA-256 `08663fe3ad83b624608c6dd49485baa17db67356114e3024ea5e9d9f242a5ef5`.
- M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, Proposition 3 (citing Siebert--Wolke Corollary 1). Local primary PDF SHA-256 `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.
- Ethan Simpson Lee and Nicol Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141v4, Theorem 1.1 and Corollary 3.2. Local primary PDF SHA-256 `5c4a5e5286ee01333824808c9829c535042c0ee3e01eb8ea663027ad3285c4e6`.

No withdrawn or corrected result is used positively.

---

## Goldbach

G581 achieves a real H4 structural advance: a nontrivial portion of the physical ratio-Mellin heavy face vanishes **identically**, and every survivor is placed in a unique primitive `q=1` projector coordinate. It also resolves the order-of-operations question for centering by exhibiting the exact noncommuting term.

The remaining good-branch theorem is now the explicit centered/transported fixed-target estimate (581.9), equivalently (581.10) after G567's already-proved ordinary-density deletion. Its `τ=0` clean face remains the fixed reflected Möbius--prime problem, so no whole H4 arbitrary-log deletion follows from current literature.

Possible bad-branch exceptional mains remain explicit.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
