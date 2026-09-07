# G1027 RESULT — a source-legal positive fourth exposed Buchstab correction

Date: 2026-09-02
Target convention: one fixed adversarial sufficiently large even integer `N`; no target averaging.
Goldbach status: **OPEN**.

## Executive verdict

\[
\boxed{\textbf{PASS — there is a genuinely positive fourth exposed Buchstab correction.}}
\]

The fourth layer is **not** killed by the alternating Buchstab sign.  Its correct use is subtler than the third layer.

The physical chronology in the bad-semiprime upper bound is

\[
\boxed{-S_{\ell}+S_{\ell p}-S_{\ell p q}+S_{\ell p q r}.}
\tag{0.1}
\]

Thus the fourth child `S_{ell p q r}` has a positive outer sign.  One may not lower-bound it and subtract that lower bound.  Instead, the negative third parent `-S_{ell p q}` is lower-bounded by opening Buchstab once more; this lower bound contains **upper bounds** for the positive fourth children.  On a source-legal four-prime cell, a stronger distribution level makes those fourth-child upper bounds smaller.  Therefore the lower bound for the negative third parent becomes larger, and the terminal bad coefficient decreases.

G1027 constructs such a cell directly from Lichtman's Proposition 5.2, without pretending that the fourth exposed prime is covered by the source's top-three anatomy formula.

Fix

\[
\varepsilon=10^{-10},\qquad
\vartheta_*(t)=\vartheta(t)-20\varepsilon,
\]

where

\[
\vartheta(t)=\min\left\{
\frac{1+t}{2},\frac{32-34t}{39},\frac{57}{64}-\frac32t
\right\}.
\tag{0.2}
\]

On the rational box

\[
\boxed{
\begin{aligned}
\frac{14}{125}\le s\le\frac{57}{500},&\qquad \ell\asymp x^s,\\
\frac{23}{250}\le v\le\frac{97}{1000},&\qquad p\asymp x^v,\\
\frac{87}{1000}\le w\le\frac{183}{2000},&\qquad q\asymp x^w,\\
\frac{2}{25}\le r\le\frac{81}{1000},&\qquad r_4\asymp x^r,
\end{aligned}}
\tag{0.3}
\]

we have strictly

\[
s>v>w>r.
\]

The best preceding three-layer level used here is

\[
\Theta_3=\vartheta_*(v+w),\qquad Q_2=pq,
\tag{0.4}
\]

whereas the new fourth-layer level is obtained by the nonconsecutive exposed product

\[
\boxed{
\Theta_4=\vartheta_*(s+r),\qquad Q_2=\ell r_4.}
\tag{0.5}
\]

The exact checker proves

\[
\boxed{\Theta_3-\vartheta_*(s+v)\ge\frac{39}{8000}>0,}
\tag{0.6}
\]

so this is genuinely a favorable three-layer branch, and then

\[
\boxed{\Theta_4-\Theta_3\ge\frac{7}{4000}=0.00175>0.}
\tag{0.7}
\]

For the fourth child, both old and new normalized upper-sieve parameters lie strictly in `(2,3)`, where the primary linear sieve gives

\[
\Phi(u):=\frac{F(u)}{2e^\gamma}=\frac1u.
\tag{0.8}
\]

Consequently the new level strictly lowers the fourth-child upper main coefficient.  A rigorous interval calculation gives

\[
\boxed{
E_{4,\mathcal B}
>
1.8448313488690949\times10^{-8}.
}
\tag{0.9}
\]

After reserving half for all already-identified `o(1)` packet/freezing/localization losses, G1027 may safely expose the theorem-facing fixed credit

\[
\boxed{S_4=9\times10^{-9}.}
\tag{0.10}
\]

Thus any sign-safe three-layer coefficient envelope which contains this physical branch and has not already performed the fourth-child refinement can be strictly improved by this local operation.

G1027 does **not** announce a new globally optimized restricted-Goldbach exponent: `G1026`, whose task is the full source-legal three-Buchstab optimization, had no completed `RESULT.md` at the final G1027 dependency gate.  The new result is the requested positive fourth-layer correction theorem, not a claim that the full three-/four-layer coefficient has already been globally optimized.

Binary Goldbach remains open.

---

## 1. Evidence and provenance boundary

Task packet:

`tasks/G1027.md`
SHA-256

`1381e05ca27ccaaaad67cc7c268246210086582b2931cd28ba2eda93d202d2f0`.

Protocol:

`00_RESEARCH_PROTOCOL.md`
SHA-256

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Frozen positive project inputs used:

- G851, repaired fixed-target Lichtman transfer, SHA-256
  `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
- G960, frozen source-shrunk two-Buchstab moving-cutoff/one-count architecture, SHA-256
  `988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52`.

At the final dependency gate, G1026 had no result file.  The existing G962 `RESULT.md` was not frozen/hash-certified and was therefore **not** used as a positive premise.  It was read only as provisional candidate guidance during exploration.  Every load-bearing four-layer source assignment below was then rebuilt directly from the primary source.

### Primary sources used positively

**Lichtman.** Local primary archive:

`literature/lichtman_2309.08522_source.tar`
SHA-256

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

The load-bearing theorem is Proposition 5.2 (`proposition:MainProp` in the source TeX), the three-block `Q_1,Q_2,Q_3` convolution estimate with the literal `-8 epsilon` and `-15 epsilon` margins.  G1027 also uses the source definition of `vartheta(t)` only as an algebraic convenient way of satisfying those inequalities.

A current arXiv check on 2026-09-02 found arXiv:2309.08522 still at submission version v1, dated 2023-08-30; no correction or withdrawal affecting the used statement surfaced.

**Matomaki--Zuniga Alterman.** Local primary published-text extraction:

`outputs/G128/matomaki_zuniga_2405.19063.txt`
SHA-256

`17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`.

Its Section 2.3 defines the linear-sieve functions by

\[
sF(s)=2e^\gamma\qquad(0<s\le3),
\]

and states the upper/lower linear-sieve theorem.  Therefore (0.8) is literal primary-source input.  The Cambridge University Press article remains live as *Mathematical Proceedings of the Cambridge Philosophical Society* 179 (2025), 351--372, DOI `10.1017/S0305004125000258`; no erratum/retraction affecting this formula surfaced in the current check.

No unpublished external theorem is used positively.

---

## 2. Exact alternating chronology

Write `S(C,z)` for the nonnegative sifted count of a fixed physical cell.  Buchstab gives

\[
S(C,z_2)=S(C,z_1)-\sum_{z_1\le t<z_2}S(C_t,t),
\qquad z_1<z_2.
\tag{2.1}
\]

Starting from the first layer with outer minus sign and repeatedly opening the currently exposed positive/negative child gives

\[
-S_\ell+S_{\ell p}-S_{\ell p q}+S_{\ell p q r}.
\tag{2.2}
\]

The fourth step must be read in the following upper/lower direction.

For the negative third parent,

\[
S_{\ell p q}(q)
=
S_{\ell p q}(Y)
-
\sum_{Y\le r<q}S_{\ell p q r}(r).
\tag{2.3}
\]

To obtain a **lower bound** for the left side one uses

- a lower certificate for `S_{ell p q}(Y)`;
- upper certificates for every positive child `S_{ell p q r}(r)`.

Hence, if an old three-layer source level gives child upper bounds `U_3(r)` and a stronger legal fourth-layer level gives

\[
U_4(r)<U_3(r)
\]

on a disjoint cell, then

\[
L_{\ell p q}^{(4)}
=
L_{\ell p q}(Y)-\sum U_4(r)
>
L_{\ell p q}(Y)-\sum U_3(r)
=L_{\ell p q}^{(3)}.
\tag{2.4}
\]

Since the third parent occurs with outer sign `-`, (2.4) **decreases** the terminal upper coefficient.

This is the only sign used for the fourth correction.  No Mobius, kappa, root-number, Heath--Brown, or spectral sign is resurrected after an absolute-value/positive norm.

---

## 3. Rational four-prime box

Let the four exposed prime exponents satisfy (0.3).  Exact ordering margins are

\[
s_0-v_1=\frac3{200},
\qquad
v_0-w_1=\frac1{2000},
\qquad
w_0-r_1=\frac3{500}.
\tag{3.1}
\]

Put

\[
\mu=\frac{25}{128}.
\]

The checker proves

\[
s_0+v_0-\mu=\frac{139}{16000}>0,
\tag{3.2}
\]

\[
\mu-(v_1+w_1)=\frac{109}{16000}>0,
\tag{3.3}
\]

and

\[
\mu-(s_1+r_1)=\frac1{3200}>0.
\tag{3.4}
\]

Thus

- `s+v` is on the descending side of the anatomy function;
- `v+w` is strictly on the first branch;
- `s+r` is also strictly on the first branch, but closer to the peak.

Therefore the exact corner comparison gives (0.6) and (0.7).

This choice is deliberately not an infinitesimal edge box: all ordering and source-assignment margins are fixed rational powers.

---

## 4. Why the initial top-three shortcut is rejected

The primary source's compact formula `vartheta(t_1,t_2,t_3)` is formulated in terms of the three largest prime factors of a well-factorable modulus.  In a four-exposed-prime state

\[
\ell>p>q>r,
\]

the fourth prime `r` is not one of those top three.

Therefore the tempting statement

> “the source top-three formula directly contains the pair `ell*r`”

is not accepted.

G1027 instead works one level lower, directly with Proposition 5.2.  It explicitly constructs the `Q_1,Q_2,Q_3` factor assignment with

\[
Q_2=\ell r.
\]

This correction is essential to the final proof.

---

## 5. Direct Proposition-5.2 assignment for the old three-layer level

For comparison first use

\[
B_3=v+w,
\qquad
\Theta_3=\vartheta(v+w)-20\varepsilon,
\qquad
Q_2=pq.
\tag{5.1}
\]

Let the isolated medium exponent in the standard G851 Type-II decomposition be

\[
4\varepsilon\le\nu\le\frac13-4\varepsilon.
\]

As in the repaired source hierarchy, set total block exponents

\[
A=\nu-2\varepsilon,
\qquad
C=\Theta_3-B_3-\nu+2\varepsilon.
\tag{5.2}
\]

For the three-exposed parent, the remaining exposed prime `ell` can be put into `Q_1` or `Q_3`; the intervals overlap with a large fixed margin.

More importantly for (2.3), the **old** level must upper-bound every fourth child before any favorable fourth cell is inserted.  The two remaining exposed factors are then `ell` and `r`, with `r<q`.

For two factors `a>b`, total free capacity `T=Theta-B` can place them in `Q_1,Q_3` for every medium `nu` using the four deterministic states

1. both in `Q_3`;
2. `b` in `Q_1`, `a` in `Q_3`;
3. `a` in `Q_1`, `b` in `Q_3`;
4. both in `Q_1`,

provided

\[
T\ge a+2b,
\qquad
T\ge2a.
\tag{5.3}
\]

Taking the worst physical fourth prime `r=q`, G1027 proves for `a=s,b=w`

\[
\boxed{
\Theta_3-(v+w+s+2w)\ge\frac{87}{800}>0,}
\tag{5.4}
\]

\[
\boxed{
\Theta_3-(v+w+2s)\ge\frac{711}{4000}>0,}
\tag{5.5}
\]

before the harmless fixed `20 epsilon` shrink.  These margins are enormously larger than the source epsilon slack.

Thus the old three-layer level first covers the **complete fourth-prime identity**.  No unfavorable `r` is silently dropped before the new cell is credited.

---

## 6. New direct assignment `Q_2=ell*r`

Now take

\[
B_4=s+r,
\qquad
\Theta_4=\vartheta(s+r)-20\varepsilon,
\qquad
Q_2=\ell r.
\tag{6.1}
\]

The remaining exposed primes are `p>q`.  Put

\[
T_4=\Theta_4-B_4.
\]

A deterministic assignment valid for every medium `nu` is obtained by the following partition:

- if `nu<=T_4-v-w`, put `p,q` in `Q_3`;
- next, put `q` in `Q_1` and `p` in `Q_3`;
- next, put `p` in `Q_1` and `q` in `Q_3`;
- at the high end, put both `p,q` in `Q_1`.

The exact sufficient overlap margins are

\[
\boxed{
\Theta_4-(s+r+v+2w)\ge\frac{49}{400}>0,}
\tag{6.2}
\]

\[
\boxed{
\Theta_4-(s+r+2v)\ge\frac{417}{2000}>0.}
\tag{6.3}
\]

Hence all exposed factors fit with fixed room.  Any residual well-factorable part fills the unused `Q_1,Q_3` capacities exactly as in the repaired G851/G960 source architecture.  Unit atoms are separated before dyadic subdivision, as in frozen G851.

Because the four exposed prime ranges are pairwise ordered and disjoint, the coefficient of

\[
Q_2=\ell r
\]

is 1-bounded: the two prime factors are recovered by their size ranges and cannot be represented in two different exposed ways.

---

## 7. Literal Proposition-5.2 epsilon inequalities

For either `t=B_3` or `t=B_4`, write

\[
\Theta=\vartheta(t)-20\varepsilon,
\]

and use

\[
Q_1=x^{\nu-2\varepsilon},
\quad
Q_2=x^t,
\quad
Q_3=x^{\Theta-t-\nu+2\varepsilon}.
\tag{7.1}
\]

The four source inequalities then have the same explicit reserves as the repaired one-/two-layer transfer.

### Source condition 1

\[
Q_1<x^{\nu-\varepsilon}.
\]

### Source condition 2

The exponent of `U^2Q_2Q_3^2` is

\[
2\vartheta(t)-t-36\varepsilon\le1-36\varepsilon,
\]

leaving

\[
\boxed{28\varepsilon}
\]

beyond the required `1-8 epsilon`.

### Source condition 3

After the standard fixed-target reserve `N^kappa<=x^{kappa+epsilon}`, the exponent is

\[
\kappa+2\vartheta(t)+3t-37\varepsilon\le2-37\varepsilon,
\]

leaving

\[
\boxed{22\varepsilon}
\]

beyond the required `2-15 epsilon`.

### Source condition 4

Its principal exponent is bounded by the middle branch of `vartheta`, and the epsilon reserve is

\[
\boxed{
(23+36\kappa)\varepsilon
=\frac{247}{8}\varepsilon>0,
\qquad \kappa=\frac7{32}.}
\tag{7.2}
\]

The worst new `Q_3` exponent is still

\[
\boxed{
\log_xQ_3\ge
\frac{1037499979}{15000000000}
>0.06916.}
\tag{7.3}
\]

Thus the direct four-prime factorization is literal-source legal, not only a principal-exponent sketch.

---

## 8. No-medium fallback

The Type-II split above handles every cell with a medium Heath--Brown factor.  The standard no-medium fallback must also remain legal.

On the new box,

\[
\vartheta(s+r)\le\vartheta(s_1+r_1)=0.5975
\]

while

\[
\frac{153}{256}=0.59765625.
\]

Hence the principal fallback margin is exactly

\[
\boxed{
\frac{153}{256}-\vartheta(s_1+r_1)=\frac1{6400}>0.}
\tag{8.1}
\]

and the `20 epsilon` shrink increases it.

The extra exposed factors do not create an absolute-modulus multiplicity: after the running cutoff is frozen, all residual sieve primes are below `r`, so the four largest prime factors recover `ell,p,q,r` uniquely.  Therefore the no-medium absolute modulus sum remains 1-count in the same way as the repaired G851/G960 fallback.

---

## 9. Moving cutoff freezes

All running sieve cutoffs are frozen on multiplicative packets of relative width

\[
\eta_B=(\log x)^{-B}.
\]

The physical signs determine the safe direction.

### Second cutoff `p`

The second layer is positive and is upper-bounded before it is used in the preceding lower certificate.  Replacing `p` by a lower packet endpoint overcounts and is safe.  The elementary `+1` exponent is

\[
\boxed{s+2v\le\frac{77}{250}=0.308<1.}
\tag{9.1}
\]

### Third cutoff `q`

The third layer is negative and must be lower-bounded.  The packet identity is kept with its positive thin child error, which is upper-bounded rather than discarded.  Its `+1` exponent is

\[
\boxed{s+v+2w\le\frac{197}{500}=0.394<1.}
\tag{9.2}
\]

### Fourth cutoff `r`

The fourth child is positive and is upper-bounded, so replacing the running cutoff by the lower packet endpoint again overcounts safely.  If one measures the overcount explicitly through the fifth thin Buchstab child, its `+1` exponent is

\[
\boxed{s+v+w+2r\le\frac{929}{2000}=0.4645<1.}
\tag{9.3}
\]

Thus every packet boundary contribution is

\[
O(\eta_B x)+x^{1-\delta_0}O(\eta_B)
\]

for some fixed `delta_0>0` on this box.  Choosing `B` after the required logarithmic accuracy makes the total packet cost `O_A(x log^{-A}x)`.

No target averaging and no distribution theorem are used to hide these freezing errors.

---

## 10. Exact one-count

After the fourth cutoff is frozen, the residual sieve divisor satisfies

\[
P^+(d)<r<q<p<\ell.
\]

The four exposed boxes are pairwise disjoint.  Therefore the largest four prime factors of

\[
\ell p q r d
\]

recover `ell,p,q,r` in order.  In particular

\[
(\ell,p,q,r,d)\longmapsto \ell p q r d
\]

is injective on the physical support.

This simultaneously proves:

1. no factor `2`, `3`, `4`, or `4!` occurs;
2. the nonconsecutive product `Q_2=ell*r` is itself uniquely factorized by the exposed size ranges;
3. deterministic `Q_1/Q_3` placement does not duplicate a physical representation.

All coprimality conditions with the fixed target `N` are inherited physically from the `P_N` support exactly as in G851/G960.

---

## 11. Fourth-child upper-sieve coefficient

For a fourth child, define

\[
u_3=
\frac{\Theta_3-s-v-w-r}{r},
\qquad
u_4=
\frac{\Theta_4-s-v-w-r}{r}.
\tag{11.1}
\]

The checker proves

\[
\boxed{
\frac{105374999}{40500000}
\le u_3\le
\frac{109249999}{40000000},}
\tag{11.2}
\]

that is approximately

\[
2.60185<u_3<2.73125,
\]

and

\[
\boxed{
\frac{106999999}{40500000}
\le u_4\le
\frac{112499999}{40000000},}
\tag{11.3}
\]

approximately

\[
2.64198<u_4<2.81250.
\]

Thus both lie inside the primary-source range `0<u<=3` where

\[
\Phi(u)=1/u.
\]

Since

\[
u_4-u_3
=
\frac{\Theta_4-\Theta_3}{r},
\]

(0.7) gives the uniform rational lower bound

\[
\boxed{
\Phi(u_3)-\Phi(u_4)
\ge
\frac{2800000000000000}{995540607038250081}
>0.00281254.}
\tag{11.4}
\]

This is the pointwise positive fourth-layer material gain.

---

## 12. Rigorous coefficient integral

The repaired outer first-layer weight is

\[
W_\varepsilon(s)
=
\log\frac{1+s-40\varepsilon}{1-s+40\varepsilon}.
\tag{12.1}
\]

It is increasing in `s`.  The fourth opening contributes one prime-density factor for each previously exposed internal prime and the final Buchstab derivative contributes `dr/r^2`.  Therefore the local coefficient improvement is

\[
E_{4,\mathcal B}
=
4\int_{s_0}^{s_1}
W_\varepsilon(s)\frac{ds}{s}
\int_{v_0}^{v_1}\frac{dv}{v}
\int_{w_0}^{w_1}\frac{dw}{w}
\int_{r_0}^{r_1}
\frac{\Phi(u_3)-\Phi(u_4)}{r^2}\,dr.
\tag{12.2}
\]

Use `W_epsilon(s)>=W_epsilon(s_0)` and (11.4).  Every remaining integral is elementary:

\[
\int\frac{ds}{s}=\log\frac{s_1}{s_0},
\quad
\int\frac{dv}{v}=\log\frac{v_1}{v_0},
\quad
\int\frac{dw}{w}=\log\frac{w_1}{w_0},
\quad
\int_{r_0}^{r_1}\frac{dr}{r^2}=\frac1{r_0}-\frac1{r_1}.
\tag{12.3}
\]

`CHECKER.py` evaluates only these elementary logarithms by outward interval arithmetic.  It proves

\[
\boxed{
\begin{aligned}
E_{4,\mathcal B}\in[
&0.00000001844831348869094933843579272119543325988901578297843139711152216545758203679165198877,\\
&0.00000001844831348869094933843579272119543325988901578297843139711152216545758203679166886034]
\end{aligned}}
\tag{12.4}
\]

for the displayed conservative lower-envelope calculation.

In particular

\[
\boxed{E_{4,\mathcal B}>1.8\times10^{-8}.}
\tag{12.5}
\]

Since every packet/freezing/restoration loss above is `o(1)` on the normalized coefficient scale, sufficiently large fixed `N` permits the robust credit

\[
\boxed{S_4=9\times10^{-9}.}
\]

---

## 13. Relation to a three-layer optimized coefficient

The full four-prime box is present whenever

\[
2/a-1>s_1.
\]

A simple exact sufficient condition is

\[
\boxed{a<\frac{1000}{557}\approx1.7953321364,}
\tag{13.1}
\]

which contains the current `a≈1.751...` restricted-Goldbach frontier by a large fixed margin.

Let `K_3(a)` denote any source-legal sign-safe coefficient obtained after stopping at the third exposed prime, and suppose its local certificate on this branch uses the best pre-fourth child level `Theta_3`.  Replacing only the fourth-child upper certificate on `B` by the direct `Q_2=ell*r` theorem gives

\[
\boxed{
K_4(a)\le K_3(a)-S_4
}
\tag{13.2}
\]

for sufficiently large fixed `N`, provided the rest of the coefficient ledger treats this branch exactly once.

Equation (13.2) is a **local refinement operator**, not a claim that a particular unfinished sibling's scalar value is correct.

At the final G1027 gate:

- the full G1026 three-layer optimizer was unavailable;
- therefore G1027 does not publish a new numerical root of `K_4(a)=1.9728`;
- the positive fourth-layer theorem itself is independent of that missing global integration.

This is the correct scope of the requested result.

---

## 14. Sharp successor theorem

The weakest successor needed to turn G1027 into a new promoted decimal threshold is now purely a **global coefficient integration gate**:

1. freeze a complete source-legal three-layer coefficient ledger;
2. locate every four-prime cell on which a direct Proposition-5.2 assignment gives a child upper level larger than the best three-layer inherited level;
3. partition overlapping assignments deterministically so every physical child is used once;
4. integrate all nonnegative fourth-layer increments with outward intervals;
5. rerun the fixed-`N` coefficient crossing/endgame.

No new conceptual sign mechanism is needed for the cell proved here.

A fuller fourth-layer optimizer should especially explore nonconsecutive products such as

\[
Q_2=\ell r,
\]

because the source top-three summary formula does not enumerate them once `r` is the fourth-largest exposed prime, even though Proposition 5.2 itself can legally exploit them.

---

## 15. Reproducibility

Task-owned files:

- `CHECKER.py` — exact rational source/assignment/sign geometry and outward interval coefficient lower bound; SHA-256
  `bc3ec0a7f576b0fb53115b10f54712c0ea6968168c550413fcf593fd79183a3a`;
- `CHECKER.out` — successful captured run; SHA-256
  `5569975dfa9709da26db5e5b60763633c8b1a1519d474e2ce5a6a86d0622bb24`.

The successful run ends with

```text
source-shrunk fourth-layer E4 lower interval=
[1.8448313488690949...e-8, 1.8448313488690949...e-8]
safe theorem-facing fourth-layer credit= 9/1000000000 9e-09
G1027_FOURTH_LAYER_CERTIFICATE=PASS
```

No Lean/lake command was run.  No push was performed.

---

## 16. Claim-status ledger

| statement | status |
|---|---|
| fixed-target repaired source architecture | **frozen G851/G960 input** |
| Lichtman Proposition 5.2 | **primary-source literature** |
| linear-sieve `Phi(u)=1/u` for `u<=3` | **primary published literature** |
| strict four-prime ordering on (0.3) | **proved exact** |
| three-layer level beats old two-layer level by `39/8000` | **proved exact** |
| fourth level beats three-layer level by `7/4000` | **proved exact** |
| old three-layer level covers complete fourth-prime identity | **proved exact** |
| direct `Q2=ell*r` assignment covers every medium split | **proved exact** |
| literal Proposition-5.2 epsilon reserves | **proved exact from source inequalities** |
| no-medium fallback reserve `1/6400` | **proved exact** |
| p/q/r packet-freeze powers `<1` | **proved exact** |
| four-exposed-factor one-count | **proved exact** |
| fourth-child parameters lie in `(2,3)` | **proved exact** |
| `E4_B>1.8448313488690949e-8` | **finite_verified outward interval certificate** |
| safe asymptotic fourth-layer coefficient credit `9e-9` | **proved local theorem for sufficiently large fixed N from stated inputs** |
| globally optimized three-layer coefficient | **unavailable at G1027 gate / OPEN here** |
| globally optimized fourth-layer threshold | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

A fourth exposed Buchstab prime supplies a real positive correction.

The correct mechanism is not to treat the positive fourth child as a new negative layer.  Rather, one opens the negative third parent, upper-bounds its positive fourth children, and improves those upper bounds.  On the explicit rational box (0.3), the direct source assignment

\[
\boxed{Q_2=\ell r}
\]

raises the source-shrunk fourth-child level above the best inherited three-layer level by at least

\[
\boxed{7/4000}.
\]

All Proposition-5.2 inequalities, complete-old-level coverage, deterministic `Q_1/Q_3` assignments, moving-cutoff signs, no-medium fallback, coprimality and one-count survive with fixed room.  Since the fourth-child upper-sieve parameters lie in `(2,3)`, the gain reduces to the elementary monotone identity `Phi(u)=1/u` and admits a clean outward interval certificate:

\[
\boxed{E_{4,\mathcal B}>1.8448313488690949\times10^{-8}.}
\]

A robust fixed credit `9e-9` is therefore available after asymptotic losses.  The next task is global four-layer integration once the complete three-layer optimizer is frozen.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
