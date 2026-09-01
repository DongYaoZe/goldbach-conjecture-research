# G795 RESULT — joint h × p1 × p2 reciprocal packet exactly returns to the mask-aware M2 hard collar

Date: 2026-09-01
Durable child: `goldbach-g795-260901`
Logical session: `s_c423fd04b8b42aded09ece63`

## Verdict

\[
\boxed{\textbf{EXACT REASSEMBLY: G790 + MASK-AWARE }h\textbf{-POISSON = G718 STATE SPACE}}
\]

and

\[
\boxed{\textbf{CURRENT WRIGHT FIXED-FACTOR TRILINEAR KLOOSTERMAN-FRACTION BOUND DOES NOT CLOSE THE RESTORATION GAP}}
\]

G795 continues from the hostile G794 repair and deliberately does **not** freeze the material variable `h`. The main conclusion is exact rather than heuristic:

> after reindexing the coherent G790 divisor expansion by `v=r/d`, each divisor phase is literally the primitive-projector `v`-state phase of G718; applying the exact `(h,s)=1` Poisson transform reproduces G718's Ramanujan state, common frequency, incidence modulus, localizer scale, and state coefficient term by term.

Thus the coherent reciprocal-prime expansion from G790 does not create a new easier global M2 geometry once the `h`-coherence required by G794 is restored. It is an exact alternate coordinate system for the same mask-aware state family that later becomes the G789/G791 hard collar.

More precisely, G790 gives for odd squarefree primitive conductor `r` the exact reciprocal kernel

\[
\mathcal K_r(u)
=\mu(r)\sum_{d\mid r}\frac1{\phi(r/d)}
 e_d\!\left(\overline{r/d}\,\bar u\right),
\tag{795.1}
\]

with

\[
u=s p_1p_2\overline{Nh}\pmod r.
\]

Put

\[
\boxed{v:=r/d.}
\]

Then on the inherited unit support

\[
\boxed{
 e_d\!\left(\bar v\,\bar u\right)
 =e_d\!\left(Nh\,\overline{s p_1p_2v}\right).
}
\tag{795.2}
\]

This is exactly the `h`-phase in G718 before mask-aware Poisson, with primitive projector state `r=vd`.

Keeping the hostile-certified lift mask `(h,s)=1`, the exact finite Fourier identity

\[
\sum_{x\bmod ds\atop(x,s)=1}
 e_d(Ax)e_{ds}(-kx)
 =d\,1_{k\equiv As\ (d)}c_s(k)
\tag{795.3}
\]

with

\[
A\equiv N\overline{s p_1p_2v}\pmod d
\]

gives

\[
\boxed{k\equiv N\overline{p_1p_2v}\pmod d},
\qquad
\boxed{d\mid N-vkp_1p_2}.
\tag{795.4}
\]

Defining

\[
\boxed{j:=vk}
\tag{795.5}
\]

gives the exact physical incidence

\[
\boxed{d\mid N-jp_1p_2}
\tag{795.6}
\]

and, since `q=svd`, the exact localizer identity

\[
\boxed{
\frac{Hk}{ds}=\frac{Hj}{q}.
}
\tag{795.7}
\]

The Poisson amplitude is

\[
\boxed{\frac Hs c_s(k)}.
}
\tag{795.8}
\]

Let

\[
G=(q,j),\qquad R_0=q/G,
\]

and write

\[
g_s=(s,k),\qquad w=s/g_s.
\]

Then

\[
G=v g_s,\qquad R_0=wd,
\tag{795.9}
\]

and the Ramanujan factor collapses exactly to

\[
\boxed{
\frac{c_s(k)}{\phi(s)}=\frac{\mu(w)}{\phi(w)}.
}
\tag{795.10}
\]

After factoring the common Poisson amplitude `H`, the complete G790 divisor/lift coefficient becomes

\[
\boxed{
\frac{\mu(r)c_s(k)}{s\phi(s)\phi(v)}
=
\frac{\mu(R_0)}G
\frac{\mu(v)v}{w\phi(v)\phi(w)}.
}
\tag{795.11}
\]

The right side is precisely G718 equation (718.18).

Therefore G795 obtains the exact commuting diagram

\[
\boxed{
\text{G742 primitive Gauss packet}
\xrightarrow{\text{G790 coherent reciprocal inversion}}
\text{divisor reciprocal packet}
\xrightarrow{\text{exact masked }h\text{-Poisson}}
\text{G718 mask-aware states},
}
\tag{795.12}
\]

with no loss, no target average, and no missing lift state.

This has an important strategic consequence. G794 showed that freezing `h` and applying the Korolev--Changa prime reciprocal theorem leaves an unpayable positive factor

\[
H=Q^{2\beta-1},\qquad \frac47<\beta<\frac7{12}.
\]

G795 shows that the natural way to recover the missing `h`-coherence does not reveal an additional independent cancellation mechanism: it **exactly returns to the already hostile-certified G718/G789/G791 hard incidence geometry**. Thus the G790 local theorem remains useful, but it is not an independent bypass around the corrected M2 collar.

G795 also audits the most natural direct trilinear alternative available in the cached current literature: Thomas Wright's fixed-factor Bettin--Chandee improvement in the 2026 paper

> *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177,

whose theorem `BCimprovement` estimates

\[
\mathcal B(M,N,A;R)
=\sum_{a,m,n}\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{nR}\right)
\]

by an `L^2` prefactor times an explicit five-term bracket.

The G795 clean reciprocal phase can genuinely be placed in this theorem's kernel class. Even granting every favorable simplification and dropping the theorem's nonnegative oscillation-size factor

\[
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/4}\ge1,
\]

the exponent ledger does not close.

### Direct orientation

Take schematically

\[
A=H=Q^{2\beta-1},\qquad
M=P^2=Q^{2\beta},\qquad
N_w=Q^{1-\rho},\qquad
R=Q^\rho.
\tag{795.13}
\]

The third displayed term in Wright's bracket alone has exponent, relative to the literal `L^1` size,

\[
E_3=\frac\rho4+\frac{\beta-1}{10}.
\tag{795.14}
\]

By G794, a direct pre-Poisson theorem must in addition pay the missing `H` factor. The residual critical deficit from this term is therefore

\[
\boxed{
D_3=(2\beta-1)+E_3
=\frac{21\beta-11}{10}+\frac\rho4.
}
\tag{795.15}
\]

On the whole M2 strip and every legal `\rho\ge0`,

\[
\boxed{D_3\ge \frac1{10}.}
\tag{795.16}
\]

Thus the direct fixed-factor trilinear theorem misses the required scale by at least `Q^(1/10)` even under an optimistic comparison.

### Reciprocity-swapped orientation

Use additive reciprocity optimistically to swap the inverse variable and denominator, treating the resulting smooth Archimedean phase as harmless. Then the favorable aggregate orientation is

\[
M=Q,\qquad N_w=P^2=Q^{2\beta},\qquad A=H,\qquad R=1.
\tag{795.17}
\]

The five Wright bracket exponents become

\[
-\frac\beta4,
\qquad
\frac\beta4-\frac14,
\qquad
\frac{3-8\beta}{20},
\qquad
-\frac1{20},
\qquad
\frac{3\beta}{4}-\frac12.
\tag{795.18}
\]

For every

\[
\frac47\le\beta\le\frac7{12},
\]

the largest, hence limiting, exponent is exactly

\[
\boxed{-\frac1{20}.}
\tag{795.19}
\]

So even this more favorable orientation supplies at best `Q^{-1/20}` relative to the positive size, while G794 requires `H^{-1}=Q^{-(2\beta-1)}` merely to return to the certified critical scale. The remaining deficit is

\[
\boxed{
2\beta-1-\frac1{20}
\ge
\frac{13}{140}
}
\tag{795.20}
\]

at the lower M2 endpoint, and grows with `beta`.

Therefore the 2026 fixed-factor trilinear Kloosterman-fraction theorem does not provide the missing G795 whole-packet estimate. This is a theorem-interface/exponent no-go for the two stated orientations, not a lower bound for the arithmetic packet and not an impossibility theorem for a stronger coherent transform.

The surviving strategic target is now especially sharp:

\[
\boxed{
\text{do not freeze }h;\quad
\text{do not merely re-Poisson to G718 and then use positive moments;}\quad
\text{seek a coherent signed transfer of the G789/G791 hard collar to a theorem with genuine power room.}
}
\tag{795.21}
\]

Among the audited current endpoints, G791's Blomer--Pascadi all-modulus bilinear Kloosterman theorem remains the strongest quantified opportunity: it has power room on compact M2 strips **if** one can derive a bounded-complexity coherent transfer from the signed centered hard divisor packet to its bilinear complete-Kloosterman form before splitting the modulus/Fourier families positively. G795 does not construct that transfer.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Starting packet and fences

G795 works throughout with one fixed adversarial even `N`. No target average is introduced.

The controlling inputs are frozen/hash-validated G718, G742, G789, G790, G794 and G791. G790's local reciprocal identity is retained only in the scope certified by G794: its exact algebra and pointwise reciprocal-prime theorem survive, but its whole-packet candidate-breakthrough promotion does not.

The exact inducing lift coefficient and essential mask are retained. On the critical primitive numerator layer, write

\[
q=sr,\qquad (s,r)=1,
\]

with primitive conductor `r` and inducing lift `s`. The physical lift contributes `1/phi(s)` together with the primitive character twist; after the G790 coherent primitive-character contraction this becomes the reciprocal phase described below. The exact condition

\[
(h,s)=1
\]

is never discarded.

No Möbius, root-number, Ramanujan, or Route125/kappa sign is reused after a positive norm. In fact the decisive equivalence in Sections 2--4 is entirely linear and exact.

---

## 2. Reindexing G790's coherent divisor kernel

G790 proves the exact squarefree identity (795.1). For the M2 variables,

\[
\bar u\equiv Nh\,\overline{s p_1p_2}\pmod r.
\]

For one divisor `d|r`, define `v=r/d`. Because `r` is squarefree,

\[
(v,d)=1.
\]

Hence modulo `d`,

\[
\bar v\,\bar u
\equiv
Nh\,\overline{s p_1p_2v},
\]

which proves (795.2).

This is not merely similar to G718. G718 starts its mask-aware Poisson lemma with exactly

\[
\sum_{h:(h,s)=1}W(h/H)
 e_d\!\left(Nh\overline{suv}\right),
\qquad u=p_1p_2,
\]

and primitive-projector decomposition `r=vd`. Thus every G790 divisor term is one G718 projector state with the same `v,d`.

The G790 divisor coefficient

\[
\frac{\mu(r)}{\phi(v)}
\]

combines with the inherited inducing-lift factor `1/phi(s)` and the masked Poisson amplitude in exactly the way computed in Section 4.

**Classification:** new exact reindexing/equivalence lemma.

---

## 3. Exact mask-aware h-Poisson transform

For `(d,s)=1`, define the periodic function

\[
f(h)=1_{(h,s)=1}e_d(Ah).
\]

It has period `ds`. Its finite Fourier transform is (795.3). The proof is CRT: the `d` coordinate imposes `k=As mod d`, while the reduced `s` coordinate is a Ramanujan sum.

For G795,

\[
A=N\overline{s p_1p_2v}\pmod d.
\]

Then

\[
k\equiv As\equiv N\overline{p_1p_2v}\pmod d,
\]

which is equivalent to

\[
d\mid N-vkp_1p_2.
\]

The smooth Poisson transform contributes `H/s c_s(k)` and dual localizer

\[
\widehat W\!\left(\frac{Hk}{ds}\right).
\]

Set `j=vk`. Since `q=svd`, (795.7) follows exactly. Hence the common-frequency range is the same physical

\[
j\asymp Q/H
\]

range as in G718/G789.

There is no new shorter dual variable and no extra density factor.

**Classification:** exact Fourier/CRT algebra; identical to the hostile-certified G718 transform after the G790 reindexing.

---

## 4. Exact recovery of the G718 state coefficient

Let

\[
g_s=(s,k),\qquad w=s/g_s.
\]

For squarefree `s`,

\[
c_s(k)=\mu(w)\phi(g_s).
\]

Since `phi(s)=phi(g_s)phi(w)` on the exact coprime squarefree factorization,

\[
\frac{c_s(k)}{\phi(s)}=\frac{\mu(w)}{\phi(w)}.
\]

Now

\[
q=svd,\qquad j=vk.
\]

Because `(s,r)=1` and `(d,k)=1`,

\[
G=(q,j)=v(s,k)=vg_s
\]

and

\[
R_0=q/G=wd.
\]

The coefficient after combining

- G790 `mu(r)/phi(v)`,
- the inherited lift factor `1/phi(s)`, and
- the Poisson factor `c_s(k)/s`

is the left side of (795.11). Direct squarefree algebra gives the right side, exactly G718 (718.18).

Thus G790 plus faithful `h` restoration recovers not merely the same congruence but the same weighted state measure.

This rules out a potential loophole in which the reciprocal expansion might have returned to G718 geometry with a more favorable divisor weight. It does not.

**Classification:** new exact coefficient-identification lemma.

---

## 5. Relation to G789 and G791

Once (795.6)--(795.11) are established, G789 applies unchanged. At fixed physical `(q,j)`, the true incidence modulus is `d`, while the physical reduced modulus is `wd`. After the exact target/numerator/coprimality descendants and active-subset decomposition, the arbitrary-log small-active range is deleted only in the corrected scale

\[
\Gamma x\le J(\log N)^{-B},
\]

and the survivor satisfies the near-full-active collar

\[
tcwy\ll H(\log N)^B.
\]

G795 introduces no new factor that improves either statement.

After G740's principal/boundary separation, G791 identifies on a clean cross-conductor slice a surviving coefficient `C(G,w)mu(d)` and a near-primitive character collar at the conductor-square geometry

\[
JP^2=Q^2.
\]

Because G795's exact state is the same state, this remains the relevant unresolved global object.

**Classification:** exact inheritance from frozen hostile results; no new deletion claimed.

---

## 6. Why the Korolev--Changa local gain cannot be combined with exact h-Poisson for free

G794 already proved the restoration obstruction. Fixing `(r,s,h,p_2)` allows G790 to use Korolev--Changa on `p_1` and gain a small fixed power `Q^{-c}`. But summing those pointwise bounds positively over `h` leaves the factor

\[
H=Q^{2\beta-1},
\]

which is at least `Q^{1/7+o(1)}` on M2 and is far larger than the local saving.

G795 shows that using exact `h`-Poisson instead of positive `h` restoration does not preserve that one-variable Korolev--Changa gain as an independent bonus. The transform changes the theorem-facing object back to the centered hard incidence `d|N-jp_1p_2`; one cannot apply the old fixed-`h` reciprocal-prime estimate and then also claim the Poisson `h` cancellation. That would count the same oscillation twice across incompatible representations.

Thus the two legal choices are:

1. freeze `h`, use the reciprocal-prime theorem, and fail the `H` restoration ledger (G794); or
2. keep `h` coherent, Poisson exactly, and return to the G718/G789/G791 hard collar (G795).

A successful proof needs a theorem acting jointly enough to beat this dichotomy.

---

## 7. Wright 2026 fixed-factor trilinear Kloosterman fractions: genuine match, insufficient exponent

Primary source inspected directly:

`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`

SHA-256:

`c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`

The source title is

*Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*.

Its theorem `BCimprovement` bounds

\[
\mathcal B(M,N,A;R)
=
\sum_{a\sim A,m\sim M,n\sim N\atop(m,nR)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{nR}\right)
\]

by

\[
M^\varepsilon\|\alpha\|\|\nu\|\|\beta\|
(AMN)^{1/2}R^{1/4}
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/4}
\]

times the five-term bracket printed in the source.

Unlike several earlier literature comparisons, this is a real kernel match for the clean G795 reciprocal phase: `a` can represent `h`, `m` the semiprime/lift product, and `nR` the divisor modulus. The no-go below is therefore not based on saying “wrong kernel.”

### 7.1 Direct orientation

Use the favorable scale model (795.13). The theorem condition `M << N_w^2` allows `rho <= 1-beta` in the sampled range; the no-go already holds at `rho=0`.

The third bracket term is

\[
\frac{M^{1/10}}{R^{3/20}A^{1/20}N_w^{3/20}}.
\]

After including the outer `R^{1/4}`, its exponent is (795.14). Adding the G794-required `H` recovery gives (795.15), whose minimum is `1/10` at `beta=4/7`, `rho=0`.

The checker verifies the exact rational inequality on a dense grid; the displayed formula proves it continuously because it is increasing in both `beta` and `rho` on the allowed region.

The factor `(1+|theta|A/(MN))^(1/4)` was optimistically replaced by `1`; the actual theorem can only be weaker for this comparison.

### 7.2 Reciprocity-swapped orientation

Additive reciprocity can schematically exchange the inverse variable and denominator. G795 grants this transformation every favorable smoothness assumption and takes `R=1`. Under (795.17), the five bracket exponents simplify exactly to (795.18).

On `4/7 <= beta <= 7/12`, four exponents are at most `-1/20`, while the fourth equals `-1/20`; therefore the bracket cannot save more than `Q^-1/20`. Since the missing `H` exponent is at least `1/7`, the residual is at least `13/140`.

Again this is an optimistic no-go for this theorem architecture only. It does not preclude a stronger theorem that uses additional modulus-family or Möbius cancellation absent from Wright's positive `L^2` coefficient norms.

---

## 8. Diagnostics

`outputs/G795/CHECKER.py` currently prints

```text
PASS G790-divisor phase = G718 v-state phase cases=1632 maxerr=0.000e+00
PASS exact masked Fourier identity (718.3) cases=18310 maxerr=2.277e-13
PASS Poisson incidence d|(N-j u) and Hk/(ds)=Hj/q cases=1200
PASS G790+h-Poisson state weight = G718 (718.18) cases=15712
PASS Wright fixed-factor direct architecture leaves >=Q^(1/10) critical deficit (third term alone)
PASS Wright reciprocity-swapped orientation: best theorem saving=Q^-1/20, critical deficit >=Q^(13/140)
PASS Ramanujan mask collapse c_s(k)/phi(s)=mu(w)/phi(w) cases=490
ALL_G795_DIAGNOSTICS_PASSED
```

The finite checks are diagnostics only. The infinite statements are proved by the exact CRT identities and displayed exponent formulas.

---

## 9. Claim ledger

| Claim | G795 status |
|---|---|
| G790 reciprocal kernel identity | **frozen input / independently phase-matched here** |
| reindex `v=r/d` turns every G790 divisor phase into G718 pre-Poisson phase | **NEW PROVED EXACT LEMMA** |
| exact `(h,s)=1` Fourier transform | **reproved / G718-consistent** |
| common frequency after transform is `j=vk` | **PROVED** |
| true incidence is `d|N-jp1p2` | **PROVED** |
| localizer scale `Hk/(ds)=Hj/q` | **PROVED** |
| G790 + masked Poisson state coefficient equals G718 (718.18) | **NEW PROVED EXACT LEMMA** |
| G790 coherent expansion yields a smaller post-Poisson collar than G718/G789 | **NO / EXACTLY THE SAME STATE FAMILY** |
| pointwise Korolev--Changa gain plus exact h-Poisson may be counted as two independent savings | **NO** |
| Wright fixed-factor trilinear theorem literally matches a clean reciprocal kernel | **YES / PRIMARY-SOURCE MATCH** |
| Wright direct orientation closes critical M2 scale | **NO; deficit >= Q^(1/10)** |
| Wright reciprocity-swapped orientation closes critical M2 scale | **NO; deficit >= Q^(13/140)** |
| G789/G791 hard collar deleted | **NO** |
| coherent transfer to Blomer--Pascadi bilinear Kloosterman theorem | **OPEN** |
| M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 10. Successor target

G795 eliminates two misleading successor directions:

- “apply G790 pointwise and restore `h` later” fails by G794's `H` ledger;
- “keep `h` coherent and simply Poisson” gives exactly the known G718/G789/G791 collar.

A nonredundant successor should therefore attack the transformation **between** the centered hard incidence and a strong bilinear complete-Kloosterman theorem, not rediscover either endpoint.

One precise target is:

> Starting from the G791 clean signed shell
> \[
> \sum_{d\asymp Q}^{sf}\mu(d)
> \sum_{j\asymp J}\sum_{p_1,p_2\asymp P}
> A_d(j,p_1,p_2)
> \left(1_{d\mid N-jp_1p_2}-\frac1{\phi(d)}\right),
> \]
> retain the cross-`d` Möbius sign and exact lift/descendant masks, and derive before positivity a bounded-complexity family of bilinear complete-Kloosterman forms at modulus `d~Q` with both effective lengths in the Blomer--Pascadi power-saving range.

The difficult part is not the endpoint estimate; G791 already verified its exponent room. The difficult part is a **one-count, sign-preserving coherent transfer** that does not create a full additive Fourier vector and then norm its blocks independently.

This should be the primary G796 direction.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
