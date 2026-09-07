# G962 RESULT — source-shrunk third-Buchstab extension and a new certified core crossing

Date: 2026-09-01
Target: one fixed adversarial sufficiently large even integer `N` throughout.
Goldbach status: **OPEN**.

## Executive verdict

\[
\boxed{\textbf{PASS — positive third-Buchstab component, with a new promotion-grade constant-core point.}}
\]

G962 proves a genuinely positive **third exposed Buchstab** correction after paying the literal Lichtman source epsilon losses, freezing the moving sieve cutoffs in the sign-safe direction, preserving physical one-count, and checking the complete three-prime source formula rather than a nominal unsigned anatomy gain.

A late dependency change strengthened the conclusion. During final validation, G959 and G960 became frozen/hash-valid. Frozen G960 supplies a promotion-grade source-shrunk two-Buchstab core and the complete fixed-`N` endgame at

\[
a_0=1.7510548.
\]

G962's third-layer box is physically disjoint from G960's retained two-prime core, so its new saving can be added without double counting. Using frozen G959's independent interval implementation of the repaired Route417 coefficient, G960's safe two-prime core lower bound, and G962's new third-prime lower bound yields the certified constant-core crossing

\[
\boxed{
1.75105467530<a_{23,\mathrm{core}}<1.75105467531.}
\tag{0.1}
\]

Hence the explicit point

\[
\boxed{a=1.75105467531}
\tag{0.2}
\]

is on the favorable side of the scalar comparison and inherits G960's fixed-target count bridge. In the project's standard notation this gives the promotion-grade internal theorem

\[
\boxed{\text{Proposition }(1+1.75105467531)}
\tag{0.3}
\]

from the stated frozen project lemmas and primary literature inputs.

This improves G960's explicit point by

\[
\boxed{1.7510548-1.75105467531=1.2469\times10^{-7}.}
\tag{0.4}
\]

The new result is still not the globally optimized two-/three-Buchstab threshold: G961, whose task is the full source-legal two-prime optimization, remained unavailable at G962's final dependency gate. Thus (0.1) is the crossing of a **safe explicit disjoint-core upper coefficient**, not a claim of global optimality.

Binary Goldbach remains OPEN.

---

## 1. Evidence boundary and final dependency chronology

Task packet:

`tasks/G962.md`

SHA-256

`454161e72cf5e1ab0b11327b9f1953c3a66ab18ef487c57b29781be44fe30660`.

Protocol:

`00_RESEARCH_PROTOCOL.md`

SHA-256

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Frozen positive dependencies used in the final theorem:

- **G851**, repaired fixed-`N` source transfer, SHA-256
  `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
- **G856**, repaired full-support one-Buchstab/Route417 architecture, SHA-256
  `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`;
- **G959**, independent outward interval certificate for the old coefficient, final RESULT SHA-256
  `d8aa90ac9d0e78caa78bd653fbae34f8f42906129b7524408b46e7739124f0d4`;
- **G960**, source-epsilon/moving-cutoff repaired two-Buchstab theorem and end-to-end fixed-`N` gate, final RESULT SHA-256
  `988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52`.

Frozen G898 was read only for historical/scope comparison and is not a premise of the final G962 theorem.

`outputs/G901/RESULT.md` was provisional during G962 and is not used positively. The third-layer source geometry was reconstructed independently from the primary Lichtman source.

Dependency status changed while G962 was running:

- initial gate: G957--G961 had no RESULT;
- late final gate: G959 and G960 became frozen/hash-valid; G957, G958 and G961 still had no final RESULT.

G959/G960 were then read and incorporated before G962 freeze. This was load-bearing: G960 identified two repairs that the first G962 draft also needed, namely literal source epsilon shrink and moving-cutoff freezing. The final result below includes both repairs.

No target averaging is used anywhere.

---

## 2. Primary-source gate and current status

### 2.1 Lichtman

Primary local archive:

`literature/lichtman_2309.08522_source.tar`

SHA-256

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.

The primary TeX was read directly. Load-bearing interfaces:

1. Proposition 5.2 (`proposition:MainProp`, TeX lines 1176--1194), the three-block `Q_1,Q_2,Q_3` well-factorable convolution estimate with literal `-8 epsilon` and `-15 epsilon` source losses and a growing-residue supremum.
2. The anatomy function (lines 1353--1367): for Goldbach residue exponent `alpha=1` and spectral exponent `kappa=7/32`,
   \[
   \vartheta(t)=\min\left\{\frac{1+t}{2},\frac{32-34t}{39},\frac{57}{64}-\frac{3t}{2}\right\}.
   \tag{2.1}
   \]
3. Proposition `piecewiseeta` (lines 1370--1394) and its proof (lines 1544--1605), which supplies the complete top-three-prime source alternatives, including the two greedy terms and two gated nonconsecutive-pair terms.
4. Modified Iwaniec upper/lower linear-sieve weights (lines 1610--1630).
5. Standard linear-sieve functions (line 1738).

A fresh arXiv status check on 2026-09-01 still showed only v1, submitted 30 Aug 2023, with no later version or withdrawal in the submission history.

### 2.2 Maynard

Primary local text:

`outputs/G38/maynard_2006.07088.txt`

SHA-256

`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

James Maynard, *Primes in Arithmetic Progressions to Large Moduli II: Well-Factorable Estimates*, arXiv:2006.07088, published in *Memoirs of the American Mathematical Society* 306 (2025), no. 1543.

The primary text confirms the triply well-factorable `Q_1Q_2Q_3` architecture and the underlying 1-bounded modulus-factor convolution machinery inherited by Lichtman's refinement. A targeted current check found the 2025 AMS publication active and no correction/withdrawal affecting the used interface.

### 2.3 Linear-sieve and lower-count inputs

G962 imports the already source-checked standard sieve differential equations and Runbo Li `1.9728` lower theorem through frozen G959/G960. G962 does not replace those primary-source audits with a sibling assertion; it uses the frozen results only after their own primary-source provenance and status gates were verified.

---

## 3. Literal source epsilon shrink

The principal anatomy values cannot be inserted at equality into Lichtman Proposition 5.2. Following the repair now frozen in G960, fix

\[
\varepsilon=10^{-10}
\]

and define

\[
\boxed{\vartheta_*(t)=\vartheta(t)-20\varepsilon.}
\tag{3.1}
\]

This same shrink is used at every new G962 source level.

To see why `20 epsilon` is sufficient, let the distinguished `Q_2` exponent be `B=t`, let the isolated medium factor be `U=x^nu`, and use total source level

\[
\Theta=\vartheta(t)-20\varepsilon.
\]

Choose total block exponents

\[
A=\nu-2\varepsilon,
\qquad
C=\Theta-t-\nu+2\varepsilon.
\tag{3.2}
\]

When an exposed prime is placed into `Q_1` or `Q_3`, it is included inside the corresponding total exponent `A` or `C`; the coverage gates below guarantee that it fits.

The four literal source inequalities then inherit the same reserves as in G960:

- `Q_1<Ux^{-epsilon}`: reserve `epsilon`;
- the `U^2Q_2Q_3^2` inequality: reserve `28 epsilon` beyond the source requirement;
- the residue-dependent `Q_1Q_2^5Q_3^2` inequality: reserve `22 epsilon` after the fixed `x^{epsilon}` residue-scale allowance;
- the final spectral inequality: reserve
  \[
  \left(23+36\frac7{32}\right)\varepsilon=\frac{247}{8}\varepsilon.
  \tag{3.3}
  \]

Thus the new G962 levels are literal source-legal, not merely principal-exponent diagnostics.

---

## 4. The explicit third-prime box

Take

\[
\boxed{
\mathcal B=
\left\{(s,v,w):
\frac{223}{2000}\le s\le\frac9{80},\quad
\frac{997}{10000}\le v\le\frac{1001}{10000},\quad
\frac{947}{10000}\le w\le\frac{951}{10000}
\right\}.}
\tag{4.1}
\]

Here

\[
\ell\asymp x^s,
\qquad p\asymp x^v,
\qquad q\asymp x^w,
\qquad \ell>p>q.
\]

Exact basic margins are

\[
s_0-\frac19=\frac7{18000},
\qquad
s_0-v_1=\frac{57}{5000},
\qquad
v_0-w_1=\frac{23}{5000}.
\tag{4.2}
\]

The balance point is

\[
\mu=\frac{25}{128}.
\]

The two smaller exponents stay just below it,

\[
\mu-(v_1+w_1)=\frac9{80000}>0,
\tag{4.3}
\]

while

\[
s_0+v_0-\mu=\frac{1271}{80000}>0.
\tag{4.4}
\]

Therefore

\[
\vartheta(v+w)=\frac{1+v+w}{2}
\]

on the whole box, whereas `vartheta(s+v)` is already on the descending side of the anatomy function.

---

## 5. Exact factor-assignment enumeration

Each exposed prime `ell,p,q` may be placed into `Q_1,Q_2,Q_3`, so there are

\[
3^3=27
\]

raw assignments. Grouping by the exact exposed subset placed in `Q_2` gives:

| exposed subset in `Q_2` | raw assignments |
|---|---:|
| empty | 8 |
| `{ell}` | 4 |
| `{p}` | 4 |
| `{q}` | 4 |
| `{ell,p}` | 2 |
| `{ell,q}` | 2 |
| `{p,q}` | 2 |
| `{ell,p,q}` | 1 |

A naive eight-subset comparison is not enough. The primary Lichtman source has additional legal greedy factorizations and gated nonconsecutive pairs. G962 therefore checks the complete source formula.

For ordered `t_1=s,t_2=v,t_3=w` with `s<=mu`, the source gives

\[
\begin{aligned}
\vartheta(s,v,w)=\max\{&
\vartheta(s),\vartheta(v),\vartheta(s+v),\vartheta(s+v+w),\\
&w(s,v,w),w(s,w,v),\\
&\psi(\vartheta(s+w),s+2v+w),\\
&\psi(\vartheta(v+w),2s+v+w)
\},
\end{aligned}
\tag{5.1}
\]

where `psi(X,Y)=X` for `X>=Y` and `0` otherwise, and after specializing `kappa=7/32, alpha=1`,

\[
w(t_1,t_2,t_3)=
\psi\left(
\min\left\{
\frac{66-34t_3}{107},
\frac{153}{256}-\frac{3t_3}{8},
1-2t_2
\right\},
\frac{1+t_1}{2}
\right).
\tag{5.2}
\]

`verify_core.py` checks all eight box corners. The unique principal winner is

\[
\boxed{
\psi(\vartheta(v+w),2s+v+w)=\vartheta(v+w),}
\tag{5.3}
\]

with principal gap to every other source term at least

\[
\boxed{\frac{127}{8000}.}
\tag{5.4}
\]

After paying the `20 epsilon` shrink, this winner still has a fixed margin because `20 epsilon <<127/8000`.

The block interpretation is exact: put

\[
Q_2=pq.
\]

The larger exposed prime `ell` goes into `Q_1` in the high-medium subrange and into `Q_3` in the complementary subrange.

---

## 6. Old two-prime level first covers every third prime

The third Buchstab identity cannot be improved only on favorable `q` cells unless the old second-layer upper coefficient is first reconstructed from a complete third-prime family.

For fixed `s,v`, use the old source-shrunk two-exposed level

\[
\boxed{\Theta_2^*=\vartheta(s+v)-20\varepsilon.}
\tag{6.1}
\]

and put `ell p` into `Q_2`.

For any physical third prime `0<w<v`, put `q` into `Q_1` or `Q_3`. The two medium-exponent assignments overlap if

\[
\Theta_2^*>s+v+2w.
\]

It is enough to prove the stronger condition with `w=v`. The principal margin is

\[
\vartheta(s+v)-(s+3v)\ge\frac{6357}{40000},
\]

so after source shrink

\[
\boxed{
\Theta_2^*-(s+3v)
\ge\frac{79462499}{500000000}>0.}
\tag{6.2}
\]

Thus the old source-shrunk level controls the **complete** third-prime identity before the improved box is inserted. This is the no-sign-cheating firewall.

The no-medium fallback remains source-legal. The new principal level satisfies

\[
\frac23-\max_{\mathcal B}\vartheta(v+w)
=\frac{259}{3750}>0,
\tag{6.3}
\]

and the source shrink only increases this reserve.

---

## 7. Stronger third-prime level

On `B`, set

\[
\boxed{\Theta_3^*=\vartheta(v+w)-20\varepsilon.}
\tag{7.1}
\]

and use `Q_2=pq`.

The principal gate is

\[
\vartheta(v+w)>2s+v+w.
\]

Its exact principal margin is

\[
\frac{887}{5000},
\]

and after the source shrink

\[
\boxed{
\Theta_3^*-(2s+v+w)
\ge\frac{88699999}{500000000}>0.}
\tag{7.2}
\]

The source-shrunk level gain is unchanged because the same fixed shrink is paid on both sides:

\[
\boxed{
\Theta_3^*-\Theta_2^*
=\vartheta(v+w)-\vartheta(s+v)
\ge\frac{187}{8000}>0.}
\tag{7.3}
\]

---

## 8. Moving-cutoff freezes and one-count

### 8.1 Direct two-prime upper level

To view `Theta_2^*` directly as a two-exposed upper-sieve level, one may use the frozen G960 packet repair for the running second prime `p`. On the G962 box the harmless `+1` part of that packet error has exponent

\[
\boxed{s+2v\le\frac{3127}{10000}<1.}
\tag{8.1}
\]

so the same short-packet argument gives arbitrary logarithmic saving.

For the third-layer proof itself, it is cleaner to open the physical third Buchstab identity and reconstruct the old `Theta_2^*` upper coefficient from fixed lower packet endpoints; then only the third running cutoff is genuinely new.

### 8.2 Third moving cutoff

Partition the physical third prime into short multiplicative packets

\[
Y<q\le Y(1+\eta_B),
\qquad \eta_B=(\log x)^{-B}.
\]

For a positive third-layer set,

\[
\boxed{
S(\mathcal A_{\ell p q},q)
=
S(\mathcal A_{\ell p q},Y)
-
\sum_{Y\le r<q}S(\mathcal A_{\ell p q r},r).}
\tag{8.2}
\]

G962 needs a **lower** bound for the left side. Therefore it lower-sieves the frozen first term and upper-bounds the positive error sum. This direction is essential; simply replacing `q` by a packet endpoint and dropping the sign would be invalid.

Dropping residual sifting conditions and using elementary counting gives, after summing packets,

\[
E_{\mathrm{freeze},3}
\ll
\eta_B x+\eta_B x^{s+v+2w+o(1)}.
\tag{8.3}
\]

On `B`,

\[
\boxed{s+v+2w\le\frac{1007}{2500}<1.}
\tag{8.4}
\]

Hence for every fixed `A`, choosing `B` sufficiently large gives

\[
E_{\mathrm{freeze},3}\ll_A x(\log x)^{-A}.
\tag{8.5}
\]

The frozen residual sieve weight is supported on primes `<Y<q`. Consequently in every third-layer source modulus

\[
\ell p q d,
\qquad P^+(d)<q<p<\ell,
\]

the largest three prime factors uniquely recover `ell,p,q`. Thus

\[
(\ell,p,q,d)\mapsto \ell p qd
\]

is injective. No factor `2`, `3`, or `3!` appears.

---

## 9. Exact sign chronology

Let `S_{ell p}(p)` be a positive second Buchstab layer. In the bad-semiprime upper bound the physical chronology is

\[
\boxed{-S_\ell+S_{\ell p}-S_{\ell p q}.}
\tag{9.1}
\]

Open the second layer at a lower cutoff `z<p`:

\[
S_{\ell p}(p)
=
S_{\ell p}(z)
-
\sum_{z\le q<p}S_{\ell p q}(q).
\tag{9.2}
\]

To upper-bound the positive left side:

1. upper-sieve `S_{ell p}(z)`;
2. lower-sieve every positive `S_{ell p q}(q)` before subtracting it.

The old `Theta_2^*` level is available for every `q`, so these old lower terms exactly reassemble the old second-layer upper linear-sieve coefficient. On `B`, replacing the old third-layer lower level by the larger `Theta_3^*` increases the lower bound for `S_{ell p q}`. Since that term is subtracted in (9.2), the second-layer upper bound decreases, and therefore the final bad coefficient decreases.

No Mobius, Heath--Brown, modified-sieve, spectral, or root-number sign is reused after an absolute discrepancy norm. The gain comes solely from the still-live physical Buchstab sign in (9.2).

---

## 10. Two-prime gain on the G962 branch is nonnegative

The final combined theorem starts from frozen G960's coefficient. G960's retained two-prime core does not touch the G962 `(s,v)` region: its safe triangle has

\[
v\le\frac{25}{128}-s,
\]

while G962 begins at `v=v_0`. The exact separation is

\[
\boxed{
v_0+s_0-\frac{25}{128}=\frac{1271}{80000}>0.}
\tag{10.1}
\]

Thus the physical gain regions are disjoint.

On the G962 branch, before the third improvement, moving from the old one-prime level `vartheta_*(s)` to the direct two-exposed level `vartheta_*(s+v)` cannot worsen the coefficient. The relevant normalized upper-sieve parameters satisfy exactly

\[
3<u_0^{(2)}<u_1^{(2)}<4
\tag{10.2}
\]

throughout the box, as checked by `verify_core.py`.

For `3<=u<=4`, the primary linear-sieve formula is

\[
\Phi(u)=\frac{1+\displaystyle\int_2^{u-1}\frac{\log(t-1)}t\,dt}{u}.
\tag{10.3}
\]

Its derivative numerator is

\[
u\frac{\log(u-2)}{u-1}
-\left(1+\int_2^{u-1}\frac{\log(t-1)}t\,dt\right).
\]

The integral is nonnegative, while on `[3,4]`

\[
\frac{u\log(u-2)}{u-1}
\le\frac{4\log2}{3}<1,
\]

using `log2<3/4`. Hence

\[
\boxed{\Phi'(u)<0\quad(3\le u\le4).}
\tag{10.4}
\]

Therefore the intermediate two-prime improvement on the G962 branch is itself positive. G962 does **not** take numerical credit for it in the final root; it counts only the smaller third-layer increment below. This makes the final scalar subtraction conservative.

---

## 11. Third-layer sieve coefficient

Normalize

\[
\Phi(u)=F(u)/(2e^\gamma),
\qquad
\phi(u)=f(u)/(2e^\gamma).
\]

The standard differential equation

\[
(u\Phi(u))'=\phi(u-1)
\]

gives

\[
\frac{d}{dw}\left[\frac{\Phi(D/w)}w\right]
=-\frac{\phi((D-w)/w)}{w^2}.
\tag{11.1}
\]

Thus the third Buchstab opening has the exact lower-sieve density `w^{-2}`.

Define the source-shrunk third-stage parameters

\[
u_0=rac{\Theta_2^*-s-v-w}{w},
\qquad
u_1=rac{\Theta_3^*-s-v-w}{w}.
\tag{11.2}
\]

The checker proves

\[
2<u_0<u_1<4
\]

throughout `B`, with exact corner ranges

\[
\frac{132012499}{47550000}
\le u_0\le
\frac{133962499}{47350000},
\tag{11.3}
\]

\[
\frac{144949999}{47550000}
\le u_1\le
\frac{145649999}{47350000}.
\tag{11.4}
\]

On this interval

\[
\phi(u)=h(u)=\frac{\log(u-1)}u.
\]

For `2<=u<=4`, writing `t=u-1`,

\[
h'(u)=\frac{1+1/t-\log t}{u^2}>0.
\tag{11.5}
\]

Indeed the numerator decreases on `1<=t<=3` and at `t=3` is positive because `log3<4/3`.

Hence `h(u_1)-h(u_0)>0` pointwise.

---

## 12. Source-shrunk third-layer interval certificate

The first exposed prime `s` is on the first anatomy branch. After paying the `20 epsilon` source shrink, the safe outer `L` endpoint is

\[
\vartheta_*(s)=\frac{1+s}{2}-20\varepsilon.
\]

Therefore its exact outer weight is

\[
W_\varepsilon(s)
=
\log\frac{1+s-40\varepsilon}{1-s+40\varepsilon}.
\tag{12.1}
\]

The full G962 box is certainly present whenever

\[
a\le\frac{160}{89},
\tag{12.2}
\]

a conservative condition which includes every point near the current frontier.

The third-layer correction is bounded below by

\[
\begin{aligned}
E_{3,\mathcal B}\ge4\int_{s_0}^{s_1}
&W_\varepsilon(s)\frac{ds}{s}
\int_{v_0}^{v_1}\frac{dv}{v}\\
&\times\int_{w_0}^{w_1}
\frac{h(u_1)-h(u_0)}{w^2}\,dw.
\end{aligned}
\tag{12.3}
\]

`verify_core.py` uses exact rational arithmetic for every source/ordering/support margin and outward interval arithmetic only for the elementary logarithms in a monotone lower envelope of (12.3).

It certifies

\[
\boxed{
\begin{aligned}
E_{3,\mathrm{core}}\in[
&0.000000030973591954777532721746525998704265939875378741979176391268810937209819,\\
&0.000000030973591954777532721746525998704265939875378741979176391268810937210745].
\end{aligned}}
\tag{12.4}
\]

In particular the safe rational lower bound

\[
\boxed{
S_3:=\frac{3097359195477}{10^{20}}
=3.097359195477\times10^{-8}}
\tag{12.5}
\]

satisfies

\[
S_3<E_{3,\mathrm{core}}.
\]

---

## 13. Combining frozen G960 with the disjoint G962 core

Frozen G960's source-shrunk `10 x 10` two-prime core satisfies

\[
E_{2,960}>1.0247342540627665\times10^{-5}.
\]

Use the strict downward truncation

\[
\boxed{
S_2:=\frac{25618356351569}{2500000000000000000}
=1.02473425406276\times10^{-5}.}
\tag{13.1}
\]

By (10.1), the G960 retained physical core and G962 box are disjoint. The intermediate G962 two-prime gain is positive by Section 10 but is deliberately ignored numerically. Therefore the repaired bad-count coefficient satisfies the conservative upper bound

\[
\boxed{
K_{23}^{\mathrm{up}}(a)
:=K_{417}(a)-S_2-S_3.}
\tag{13.2}
\]

The total safe subtraction is

\[
\boxed{
S_2+S_3
=
\frac{1027831613258237}{10^{20}}
=1.027831613258237\times10^{-5}.}
\tag{13.3}
\]

No numerical credit is taken for the additional positive two-prime gain on the G962 branch itself.

---

## 14. Rigorous new root

G962 uses frozen G959's independent Route417 interval engine

`outputs/G959/interval_certificate.py`

SHA-256

`31670b1f943300a6131ea18e6e7ff49f480e8611b335f51dd35e13b8525ac171`.

G959 independently reconstructs the repaired six-integral coefficient and proves the old coefficient is strictly decreasing on this legal neighborhood. G962's new `refine_root.py` subtracts only the safe rational constants (13.1) and (12.5).

At

\[
a_-=1.75105467530
\]

it certifies

\[
K_{23}^{\mathrm{up}}(a_-)-1.9728
\in
[4.8778893140,4.8808794819]\times10^{-11}>0.
\tag{14.1}
\]

At

\[
a_+=1.75105467531
\]

it certifies

\[
K_{23}^{\mathrm{up}}(a_+)-1.9728
\in
[-4.2515973389,-4.2486071709]\times10^{-11}<0.
\tag{14.2}
\]

The exact support checks at both endpoints are positive:

- `1/a<29/50` with fixed room;
- the G960 outer core break `2/a-1>147/1280` with fixed room;
- the G962 box is fully present by `a<160/89`.

Since `K_417` is strictly decreasing and the safe subtractions are constants on this support neighborhood, (14.1)--(14.2) give the unique safe constant-core crossing

\[
\boxed{1.75105467530<a_{23,\mathrm{core}}<1.75105467531.}
\]

The explicit point `a=1.75105467531` has a fixed positive coefficient margin of more than `4.2486e-11`. Although tiny, it is independent of `N`; all source discrepancies, packet-freezing losses, deweighting errors and terminal cleanup terms are `o(1)` on the normalized coefficient scale and are therefore eventually smaller for sufficiently large fixed `N`.

---

## 15. Fixed-target representation consequence

Frozen G960 already closes the end-to-end fixed-`N` interfaces after the two source repairs:

- literal Lichtman epsilon losses;
- moving-cutoff packetization;
- proper prime-power deweighting;
- exceptional equality and terminal survivor cleanup;
- one-count for ordered bad semiprimes;
- singular-series normalization;
- comparison with Runbo Li's published fixed-target `1.9728` lower theorem.

G962 changes only the bad-semiprime **upper** coefficient by adding a disjoint, sign-safe source-legal saving. At the slightly smaller point `a=1.75105467531`, the same repaired support conditions remain strict, as verified in Section 14.

Therefore, for every sufficiently large fixed even `N`, at least one element of the Chen-type lower count is not `a`-bad. Equivalently there exist primes `P,q` and `r` equal to `1` or a prime such that

\[
\boxed{
N=P+rq,
\qquad
r\le q^{0.75105467531}.}
\tag{15.1}
\]

This is Proposition `(1+1.75105467531)` in the project's standard notation.

This conclusion remains very far from binary Goldbach, which would require essentially `a=1`.

---

## 16. Why this is not yet the full optimized third-Buchstab theorem

The intended sibling G961 is charged with integrating **every** source-legal two-Buchstab cell. It remained unavailable at the final G962 gate.

Thus G962 does not claim:

1. that G960's retained two-prime core is the full two-prime optimum;
2. that the G962 third-prime box is the full positive third-layer region;
3. that (0.1) is the true limiting crossing of the current distribution theorem.

In fact the proof intentionally discards the positive intermediate two-prime gain on the G962 box and keeps only a tiny monotone lower envelope of the third-layer integral. Hence the actual available coefficient may be better.

The sharp successor is to freeze G961, intersect its exact physical cell ledger with the G962 third-prime action, remove any overlap, and optimize the full source-shrunk three-prime functional with interval arithmetic.

---

## 17. Reproducibility artifacts

Final pre-freeze G962 computation files:

- `verify_core.py` — exact source geometry, source shrink, disjointness, sieve-parameter ranges, packet-error exponents and third-core interval;
- `checker.txt` — recorded output of `verify_core.py`;
- `refine_root.py` — independent combined-root checker using frozen G959 Route417 interval engine and safe rational G960/G962 subtractions;
- `refine_root.txt` — recorded root output.

The core checker ends with

```text
PASS: G962 source-shrunk third-layer core is legal and E3 > 3.09e-8
```

The root checker ends with

```text
G962_COMBINED_ROOT_BRACKET=PASS
ROOT: 1.7510546753 < a_23 < 1.75105467531
```

No Lean/lake command was run. No push was performed.

---

## 18. Claim-status ledger

| Statement | Status |
|---|---|
| repaired fixed-`N` source transfer | **frozen G851 input** |
| repaired Route417/full-support coefficient | **frozen G856 input** |
| independent Route417 interval engine | **frozen G959 input** |
| source-shrunk two-Buchstab core and fixed-N endgame | **frozen G960 input** |
| Lichtman three-block and top-three source formulas | **primary-source literature** |
| Maynard triply well-factorable architecture | **primary-source published literature** |
| 27 raw exposed-prime `Q1/Q2/Q3` assignments | **proved exact** |
| complete eight-term source winner `Q2=pq` on `B` | **proved lemma / exact rational** |
| literal `20 epsilon` source shrink remains legal | **proved lemma** |
| old source-shrunk level covers all physical third primes | **proved lemma** |
| third cutoff packet freeze with arbitrary-log loss | **proved lemma** |
| one-count of `ell p q d` | **proved exact** |
| exact physical sign chronology `-,+,-` | **proved lemma** |
| intermediate G962 two-prime gain is positive | **proved lemma** |
| `E3_core>S3=3.097359195477e-8` | **finite_verified interval certificate** |
| G960/G962 physical cores are disjoint | **proved exact** |
| safe combined crossing (0.1) | **finite_verified + strict monotonicity** |
| Proposition `(1+1.75105467531)` | **promotion-grade literature-dependent internal project theorem** |
| globally optimized two-/three-Buchstab threshold | **OPEN / pending G961 and fuller optimization** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

A third exposed Buchstab prime gives a real source-legal gain after all literal repairs.

On the rational box `B`, the complete Lichtman top-three-prime formula selects

\[
Q_2=pq
\]

and raises the source-shrunk third-stage level from

\[
\vartheta(s+v)-20\varepsilon
\]

to

\[
\vartheta(v+w)-20\varepsilon,
\]

with fixed rational room. The old level first covers every physical third prime, so the old second-layer upper sieve is reconstructed before the new lower level is inserted. The signs remain exactly `-,+,-`; the running third cutoff is frozen with its error carried in the unfavorable direction; and `ell>p>q>P^+(d)` gives exact one-count.

The source-shrunk third-core saving is

\[
\boxed{E_{3,\mathrm{core}}>3.097359195477\times10^{-8}.}
\]

Because the box is disjoint from frozen G960's retained two-prime core, combining the two safe constants with the frozen G959 Route417 interval engine yields

\[
\boxed{1.75105467530<a_{23,\mathrm{core}}<1.75105467531.}
\]

Thus the project can safely promote the explicit point

\[
\boxed{1.75105467531}
\]

subject to the same literature-dependent status as frozen G960. This is a strict improvement of `1.7510548`, but it is not claimed globally optimal because G961 and the full third-prime polytope remain unfinished.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
