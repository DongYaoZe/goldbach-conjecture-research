# G1031 RESULT — branch-labelled reverse-sequence double sieve below Route426

Date: 2026-09-02
Target: one adversarial sufficiently large fixed even integer `N` throughout.
Durable child: `goldbach-g1031-260901`

## 0. Executive verdict

\[
\boxed{\textbf{NO CURRENT SOURCE-LEGAL REVERSE-SEQUENCE DOUBLE-SIEVE SAVING IS PROVED}}
\]

but the missing theorem is now substantially sharper than in G900 because the baseline is the **promotion-grade Route426 two-Buchstab theorem**, not the older repaired one-Buchstab row.

The exact physical reverse sequence on a short bad-semiprime box is

\[
\mathcal R_\rho
:=\{N-rq:\ r\asymp N^\rho,\ q\asymp N^{1-\rho},\ r,q\text{ prime}\},
\qquad
L:=1-\rho,
\tag{0.1}
\]

with the canonical orientation `r<=q`. Its standard initial primality-sieve upper coefficient is `4/L`. The Route426 correction acts on a **different signed row**: it improves the lower bound for a positive first Buchstab layer which is subsequently subtracted. Therefore a genuine standalone reverse upper-double-sieve theorem for the initial term would combine additively with Route426 without double counting.

The required reverse saving is very small if it acts broadly.

Let `E_2` be the promotion-grade, source-shrunk Route426 core of frozen G960. G1031 independently reruns its interval certificate and obtains

\[
\boxed{
E_2\in
[1.0247342540627665,\ 1.0247486709284283]\times10^{-5}.}
\tag{0.2}
\]

The same physical core remains fully available when `a` is decreased from the promoted point

\[
a_{426}=1.7510548
\]

to `1.751` or `1.7509`, because the outer `L` range only expands and the retained source-shrunk triangle was already saturated.

Using frozen G856 for the repaired base coefficient and subtracting (0.2), G1031 certifies

\[
\boxed{
K_{426}(1.751)-1.9728
\in
[4.99204740964515,\ 4.99204885284698]\times10^{-4},}
\tag{0.3}
\]

and

\[
\boxed{
K_{426}(1.7509)-1.9728
\in
[1.41226854607685,\ 1.41226869039602]\times10^{-3}.}
\tag{0.4}
\]

Now define a new reverse-sequence correction `H_B(s)>=0` by the standalone local theorem

\[
S(\mathcal R_\rho;P_N,N^{1/2})
\le
\left\{
\frac{4(1-H_B(2L))}{L}+o(1)
\right\}
\frac{C(N)}{\log N}X_\rho,
\tag{0.5}
\]

uniformly on the required compact boxes, where `X_rho` is the unweighted once-counted prime-pair mass and the total error is summable to `o(C(N)N/log^2 N)`.

If (0.5) holds while the already-certified Buchstab corrections are left intact, the new global saving is exactly

\[
\boxed{
E_H(a)
=4\int_{1/2}^{1/a}
\frac{H_B(2L)}{(1-L)L^2}\,dL.}
\tag{0.6}
\]

Hence the **weakest coefficient-level successor condition** is simply

\[
\boxed{
E_H(a)>K_{426}(a)-1.9728.}
\tag{0.7}
\]

For a uniform bound `H_B(2L)>=h_0` across the whole bad `L` range, the multiplier is

\[
J(a)=4\int_{1/2}^{1/a}\frac{dL}{(1-L)L^2}
=4(2-a-\log(a-1))=K_0(a).
\tag{0.8}
\]

The final interval checker gives the sharp uniform thresholds

\[
\boxed{
h_0>0.000233120964275\quad\text{suffices at }a=1.751,}
\tag{0.9}
\]

\[
\boxed{
h_0>0.000659220531269\quad\text{suffices at }a=1.7509.}
\tag{0.10}
\]

Thus the clean rational hypotheses

\[
\boxed{H_B(2L)\ge0.000234}
\tag{0.11}
\]

and

\[
\boxed{H_B(2L)\ge0.000660}
\tag{0.12}
\]

would imply Proposition `(1+1.751)` and `(1+1.7509)` respectively, with certified residual coefficient margins exceeding

\[
1.88236579\times10^{-6}
\quad\text{and}\quad
1.66988015\times10^{-6}.
\tag{0.13}
\]

The main obstruction is therefore **theorem-interface, not numerical size**.

A targeted audit of the current primary source chain does not provide (0.5):

- Wu's `H(s),h(s)` are defined for the special Chen sequence `A={N-p}` and its `U_k(N)` convolutional weights. The primary paper explicitly motivates double-sieve improvement as special-sequence information beyond the sharp general linear-sieve bounds. Those `H` values cannot be transplanted to (0.1).
- Matomäki--Zuniga Alterman's general switching framework requires a separate switched-sequence level of distribution `(A4)` and a switched/original main-term comparison `(A5)`. For the natural reverse-Bado two-coordinate set, writing the target variable as `p_1 m` produces the switched physical equation
  \[
  \boxed{r\ell+p_1m=N,}
  \tag{0.14}
  \]
  with `r` prime. Frozen G851 controls the original prime-product congruence family behind `N-rq`; it does not prove the required distribution theorem or main-term comparison for (0.14).
- MZA's published general theorem is also a weighted existence theorem aimed at `(p,P_3)` under both original and switched distribution hypotheses, not a ready-made positive `H_B` correction for the prime terminal sieve (0.5).

A fresh source/status search on 2026-09-02 confirmed the current Cambridge 2025 MZA publication and the Wu arXiv/publisher records; no primary theorem specifically establishing the reverse-Bado interface (0.5) or the switched family (0.14) surfaced in the targeted search. This is a bounded literature audit, not a universal nonexistence claim.

There is also a useful localization obstruction. If one insists that the reverse saving act **only** on the newly exposed ratio collar below Route426, then the required normalized saving is enormous:

\[
H_B>0.976789802\quad(a=1.751),
\tag{0.15}
\]

\[
H_B>0.978211377\quad(a=1.7509).
\tag{0.16}
\]

So the plausible successor is a weak but broad reverse correction on the already-visible bad-semiprime band, not a near-total deletion of the tiny new collar.

**Disposition:** no new unconditional exponent is proved in G1031. The correct successor is the branch-labelled reverse theorem (0.5), or more weakly any nonuniform version satisfying (0.7). Restricted Goldbach below Route426 remains open. Binary Goldbach remains **OPEN**.

---

## 1. Evidence gate and chronology

G1031 is not STRICT BLIND. It nevertheless uses only frozen/hash-valid mathematical predecessors positively where status is load-bearing.

### Positive project inputs

- **G802**, frozen/hash-valid: exact once-count normalization, local density `g(ell)=1/(ell-1)`, prime-pair mass `X_rho`, and baseline coefficient `4/L`.
- **G851**, frozen/hash-valid: repaired fixed-target distribution transfer for the first Buchstab layer. Used to identify exactly what the existing source theorem controls; not claimed to control the new switched family (0.14).
- **G856**, frozen/hash-valid: repaired one-Buchstab coefficient `K_856(a)` and interval code.
- **G959**, frozen/hash-valid: independent scalar corroboration of the two-prime core; not needed numerically once G960 is used, but confirms the scale independently.
- **G960**, frozen/hash-valid: promotion-grade source-epsilon repair, second moving-cutoff freeze, exact one-count, source-shrunk two-Buchstab core, and fixed-N endgame at `a=1.7510548`.
- **G900**, frozen/hash-valid: earlier reverse-sequence target and primary-source cache. G1031 independently recomputes the Route426-era thresholds rather than inheriting G900's older G856-only numbers.
- **G970**, frozen/hash-valid: comparison showing that a genuinely non-nested row is required below a direct nested-row crossing. G1031's reverse row is such a non-nested theorem interface.

`G899` and `G969` were not frozen/hash-valid at the G1031 final gate and are not used positively. `G966` has no result artifact. `G1029` and `G1030` had no result artifacts at the initial G1031 dependency gate and are not premises.

The synthesis files recording Route426/Route433 status are used as status/context records only; the mathematical load is carried by frozen G960/G959.

No target averaging is introduced. No Lean/lake. No push.

---

## 2. Exact physical reverse sequence

Fix one compact short `rho` box with

\[
\tau(a)<\rho<\frac12,
\qquad
L=1-\rho,
\]

and the canonical physical orientation

\[
r\le q,
\qquad
r\asymp N^\rho,
\qquad
q\asymp N^{1-\rho}.
\tag{2.1}
\]

Let `X_rho` denote the unweighted prime-pair mass in this box. Frozen G802 gives

\[
dX_\rho
=(1+o(1))\frac{N}{\log N}
\frac{d\rho}{\rho(1-\rho)}.
\tag{2.2}
\]

For each physical pair put

\[
n=N-rq.
\tag{2.3}
\]

The initial terminal-primality sieve is therefore a sieve on the multiset `R_rho` of (0.1). The Goldbach local sieve product excludes primes dividing `N`; at `z=N^{1/2}` the standard upper linear sieve with level `D=N^{L-o(1)}` has parameter

\[
s=2L+o(1),
\]

and G802's exact normalization gives

\[
U_0(\rho)
\le
\left(\frac4L+o(1)\right)
\frac{C(N)}{\log N}X_\rho.
\tag{2.4}
\]

The endpoint/proper-prime-power/false-survivor cleanup is already part of the frozen repaired chain and remains `o(C(N)N/log^2 N)`.

This is the object to which a reverse double sieve must attach. A theorem about the original Chen sequence, or merely about the distribution of `rq mod d`, is not by itself a theorem about (2.4).

---

## 3. Sign chronology and why a standalone reverse row can be added to Route426

The relevant local Buchstab chronology has the schematic exact form

\[
T_{\rm terminal}=U_0-T_1,
\tag{3.1}
\]

where `U_0` is the initial positive sifted term and `T_1>=0` is the first exposed-prime layer.

The repaired G856 estimate has two different one-sided inputs:

\[
U_0\le U_{\rm lin},
\qquad
T_1\ge L_1.
\tag{3.2}
\]

Thus

\[
T_{\rm terminal}\le U_{\rm lin}-L_1,
\]

whose local coefficient is `4/L-Delta(L)`.

Route426/G960 does **not** improve `U_0`. It opens positive descendants inside `T_1`, upper-bounds those descendants before subtraction inside the lower bound for `T_1`, and proves

\[
T_1\ge L_1+E_2^{\rm phys}.
\tag{3.3}
\]

Consequently

\[
T_{\rm terminal}
\le U_{\rm lin}-L_1-E_2^{\rm phys}.
\tag{3.4}
\]

Now suppose a new reverse theorem independently proves the standalone bound

\[
U_0\le U_{\rm lin}-E_H^{\rm phys}.
\tag{3.5}
\]

Combining the two true inequalities for the **actual distinct quantities** `U_0` and `T_1` gives

\[
T_{\rm terminal}
\le
U_{\rm lin}-E_H^{\rm phys}-L_1-E_2^{\rm phys}.
\tag{3.6}
\]

This is sign-legal and additive. No representation is counted twice and no sign is reused after positivity.

The qualification “standalone” is essential. A proposed proof of (3.5) may not secretly define its saving by reusing the already-subtracted physical `T_1` estimate and then advertise that same subtraction as an independent upper-double-sieve correction. The theorem must genuinely upper-bound `U_0` itself.

This is the exact branch-labelled firewall required by G1031.

---

## 4. Route426 core remains available below the promoted point

Frozen G960 retains the source-shrunk triangle

\[
\frac19\le s\le s_*:=\frac{147}{1280},
\qquad
\frac{1-s}{11}\le v\le\frac{25}{128}-s,
\tag{4.1}
\]

with fixed source epsilon and a `10 x 10` rational inscribed core of exact area

\[
\boxed{\frac{90601}{16220160000}.}
\tag{4.2}
\]

Its certified saving is (0.2).

The outer `L` integral for this core is already saturated at `a_426`. Lowering `a` increases `1/a`, hence can only enlarge the outer bad range. The check needed for the same retained core is

\[
\frac2a-1>s_*.
\tag{4.3}
\]

At `a=1.751`, exactly

\[
\frac2a-1-s_*
=\frac{61323}{2241280}>0,
\tag{4.4}
\]

and at `a=1.7509`,

\[
\frac2a-1-s_*
=\frac{614657}{22411520}>0.
\tag{4.5}
\]

Both margins are about `2.7e-2`, overwhelmingly larger than the fixed G960 source shrink. Therefore the identical once-counted source-shrunk Route426 core is legal at both target points.

This does **not** claim that Route426 itself already proves those smaller exponents; it only carries forward a rigorously certified negative coefficient module whose support remains physically present.

---

## 5. Recomputed Route426 deficits

The G1031 checker imports frozen G856's interval evaluator and frozen G960's source-shrunk core evaluator independently.

### 5.1 `a=1.751`

Frozen G856 replay gives

\[
K_{856}(1.751)-1.9728
\in
[0.0005094522276737994,
 0.0005094522278253248].
\tag{5.1}
\]

Subtracting the full interval (0.2) in the safe direction gives (0.3). Thus a new theorem must save at least

\[
4.99204885284698\times10^{-4}
\tag{5.2}
\]

as a clean global coefficient target.

### 5.2 `a=1.7509`

Likewise

\[
K_{856}(1.7509)-1.9728
\in
[0.0014225160327861355,
 0.0014225160329366398],
\tag{5.3}
\]

and after Route426

\[
K_{426}(1.7509)-1.9728
\in
[0.0014122685460768512,
 0.0014122686903960122],
\tag{5.4}
\]

which is (0.4).

These are the appropriate Route426-baseline deficits. G900's older thresholds were intentionally conservative and predate the promotion-grade source-shrunk two-Buchstab subtraction.

---

## 6. Exact reverse-double-sieve functional

Suppose (0.5) is proved with an arbitrary nonnegative measurable/localized correction `H_B(2L)` supported on any source-legal union of short boxes.

Relative to the classical coefficient `4/L`, the local reduction is

\[
\frac{4H_B(2L)}L.
\tag{6.1}
\]

Multiplying by the prime-pair measure (2.2) and changing variables `L=1-rho` gives exactly

\[
E_H(a)
=4\int_{1/2}^{1/a}
\frac{H_B(2L)}{(1-L)L^2}\,dL,
\]

with the integral automatically restricted to the support of `H_B` if the theorem is local. This proves (0.6).

Therefore the branch-labelled combined coefficient satisfies

\[
\boxed{
K_{426+RBDS}(a)
\le
K_{856}(a)-E_2-E_H(a).}
\tag{6.2}
\]

Equation (0.7) is then the weakest scalar sufficient condition for crossing the published `1.9728` lower row.

No fixed uniform `H_B` is mathematically necessary; only the weighted integral (0.7) matters.

---

## 7. Uniform theorem targets

If

\[
H_B(2L)\ge h_0
\qquad
\left(\frac12\le L\le\frac1a\right),
\tag{7.1}
\]

then

\[
E_H(a)\ge h_0J(a),
\qquad
J(a)=4(2-a-\log(a-1)).
\tag{7.2}
\]

The interval checker gives

\[
J(1.751)
=2.14139850887200923119\ldots,
\tag{7.3}
\]

and

\[
J(1.7509)
=2.14233116750519532109\ldots.
\tag{7.4}
\]

Dividing the full residual intervals by the corresponding directed `J` intervals gives (0.9)--(0.10).

For the clean rational constants in (0.11)--(0.12), the checker certifies

\[
0.000234J(1.751)-D_{426}(1.751)
>1.88236579135\times10^{-6},
\tag{7.5}
\]

\[
0.000660J(1.7509)-D_{426}(1.7509)
>1.66988015741\times10^{-6}.
\tag{7.6}
\]

These margins are fixed main-order margins; ordinary arbitrary-log freezing/restoration errors would not consume them once a theorem with the stated `o(1)` uniformity is actually proved.

Hence:

> **Conditional theorem RBDS-1031A.** A source-legal standalone fixed-target reverse upper-double-sieve theorem (0.5) with `H_B(2L)>=0.000234` uniformly on the required `a=1.751` bad range, and total error `o(C(N)N/log^2 N)`, implies Proposition `(1+1.751)` when combined with the promotion-grade Route426 core.

> **Conditional theorem RBDS-1031B.** The same interface with `H_B(2L)>=0.000660` on the `a=1.7509` bad range implies Proposition `(1+1.7509)`.

The implications are proved. Their common reverse theorem hypothesis is OPEN.

---

## 8. Why current Wu double-sieve data do not prove `H_B>0`

The primary Wu source fixes

\[
\mathcal A=\{N-p:p\le N,\ p\text{ prime}\}
\tag{8.1}
\]

and defines its correction functions by inequalities for

\[
\Phi(N,\sigma,s)
\]

uniformly over `sigma in U_k(N)`. The resulting `H(s),h(s)` are therefore properties proved for that special Goldbach/Chen sequence and its specific convolutional modulus weights.

This distinction is structural. Wu's primary introduction recalls that the ordinary linear-sieve upper/lower bounds are sharp in the general class, with parity-model sequences attaining them, and explains that Chen obtains an improvement for **special sequences** such as (8.1). Thus a good level of distribution plus the standard dimension-one local density does not by itself imply a fixed positive double-sieve correction.

The reverse sequence (0.1) is not (8.1). Even though Wu's tabulated `H` values on his own sequence are numerically far larger than the tiny thresholds in Section 7, importing those values would be an invalid theorem transfer.

G900 also checked the alternative direct placement in which one first exposes the smaller semiprime factor and applies Wu to the original Chen sequence. That placement is source-legal but its coefficient is far worse than the repaired Bado row in the present exponent range. It is not a reverse improvement.

Therefore:

\[
\boxed{
\text{current Wu tables give no proved positive }H_B\text{ for }\mathcal R_\rho.}
\tag{8.2}
\]

This is a theorem-interface statement, not a claim that a reverse analogue is false.

---

## 9. Exact MZA switched family that would have to be controlled

Matomäki--Zuniga Alterman's primary set-up starts with a two-coordinate set `A` and

\[
a_n=\sum_{p:(p,n)\in A}1.
\tag{9.1}
\]

To model the reverse Bado sequence naturally on one `rho` box, take the first coordinate to be the large factor `q` and place in `A` the relation

\[
n=N-rq,
\qquad r\text{ prime in the fixed rho box}.
\tag{9.2}
\]

Then the prime first-coordinate sum in (9.1) recovers the desired prime `q` branch.

MZA's switch factors a composite target as

\[
n=p_1m
\tag{9.3}
\]

and reverses which coordinate is sieved. Substituting (9.2) yields the exact switched relation

\[
\boxed{r\ell+p_1m=N.}
\tag{9.4}
\]

Here `ell` is the newly sieved first coordinate. This identifies the actual new arithmetic family rather than hiding it behind the phrase “switched sequence.”

MZA Assumption 3.1 requires, separately:

- `(A1)`: level of distribution for the original sequence;
- `(A4)`: level of distribution for the switched sequence `b_{x^alpha,ell}`;
- `(A5)`: asymptotic comparison of the switched main mass with the original one.

Frozen G851 proves powerful fixed-target distribution for the original Bado/Lichtman progression family. It controls the congruence structure generated when a sieve modulus divides `N-rq`, i.e. prime-product residue families of the form

\[
rq\equiv N\pmod d.
\tag{9.5}
\]

It does **not** state a level-of-distribution theorem for the branch-labelled coefficients generated by (9.4), and it does not prove MZA `(A5)` for those coefficients. In particular the running prime `r`, the switched factor `p_1`, the residual product `m`, and the sieve modulus on `ell` are coupled by one fixed-target additive product equation.

Thus MZA exposes precisely what a proof would need, but it does not close the reverse theorem from the currently frozen G851 input.

Moreover the headline MZA theorem concerns detection of `(p,P_3)` when both original and switched levels reach `0.267`; it is not itself an upper-double-sieve theorem with coefficient (0.5). Even after `(A4)`--`(A5)` were proved, an additional weight optimization/interface derivation would still be needed to turn that machinery into a quantitative `H_B` for the present prime-terminal upper row.

---

## 10. Why the tiny newly exposed collar is the wrong place to demand the whole saving

The ratio wall at Route426 is

\[
r\le q^{0.7510548}.
\]

At a smaller target `a`, the newly bad states form the collar

\[
q^{a-1}<r\le q^{0.7510548}.
\tag{10.1}
\]

If a reverse correction is supported **only** on this collar, its total classical reverse multiplier is

\[
J_{\rm collar}(a)
=K_0(a)-K_0(1.7510548).
\tag{10.2}
\]

The interval checker obtains at `a=1.751`

\[
J_{\rm collar}
=0.0005110668481299807571\ldots
\tag{10.3}
\]

so the Route426 residual requires

\[
\boxed{H_B>0.976789801787}
\tag{10.4}
\]

if the whole correction is confined there.

At `a=1.7509`,

\[
J_{\rm collar}
=0.0014437254813160706528\ldots
\tag{10.5}
\]

and the corresponding requirement is

\[
\boxed{H_B>0.978211376521.}
\tag{10.6}
\]

Thus nearly the entire classical initial upper mass of the new collar would have to disappear. This is qualitatively different from the broad thresholds (0.9)--(0.10), which are only `2e-4--7e-4`.

The correct research target is therefore a **weak broad non-nested correction on the already source-visible bad band**, not a heroic collar annihilation.

---

## 11. Sharp successor theorem

The weakest useful theorem can be stated without pretending `H_B` is uniform.

### RBDS-1031 — branch-labelled reverse initial-row theorem

For one fixed adversarial sufficiently large even `N`, on a source-legal finite partition of the physical once-counted prime-pair boxes

\[
r\le q,
\qquad
\tau(a)<\rho<\frac12,
\]

prove a standalone upper bound for the actual initial reverse primality sieve `U_0(rho)` of the form

\[
U_0(\rho)
\le
\left\{
\frac4L-\varepsilon_B(L)+o(1)
\right\}
\frac{C(N)}{\log N}X_\rho,
\tag{11.1}
\]

with `epsilon_B(L)>=0`, total error summable to `o(C(N)N/log^2 N)`, and without using as part of the claimed saving the already-certified first-/second-Buchstab subtractions.

Require only

\[
\boxed{
\int_{1/2}^{1/a}
\frac{\varepsilon_B(L)}{L(1-L)}\,dL
>D_{426}(a),}
\tag{11.2}
\]

where `D_426(a)=K_426(a)-1.9728` is the certified residual. Equation (11.2) is equivalent to (0.7) under `epsilon_B=4H_B/L`.

This theorem is strictly weaker than demanding a Wu-shaped correction, a global constant `H_B`, or a full MZA `(p,P_1)` theorem. It asks only for the exact main-order saving needed on the physical initial row.

At the two benchmark points, clean sufficient totals are

\[
\int\frac{\varepsilon_B(L)}{L(1-L)}dL
>0.000499204885285
\quad(a=1.751),
\tag{11.3}
\]

and

\[
>0.001412268690397
\quad(a=1.7509).
\tag{11.4}
\]

No current audited theorem proves (11.1)--(11.2).

---

## 12. Current-source status check

The cached primary texts were re-read, and a targeted fresh search was performed on 2026-09-02.

- Jie Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem*, Acta Arith. 114 (2004), arXiv:0705.1652: current arXiv/publisher records remain available.
- Jie Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), arXiv:0709.3764: current arXiv/publisher record remains available.
- K. Matomäki and S. Zuniga Alterman, *Weighted sieves with switching*, Math. Proc. Cambridge Philos. Soc. 179 (2025), 351--372, DOI `10.1017/S0305004125000258`: current Cambridge publication remains live and the author's current publication list still records it.

No correction/withdrawal affecting the interfaces used here surfaced. No primary result specifically proving the reverse-Bado initial-row correction or the switched equation (9.4) surfaced in the targeted search.

No external theorem is used positively to assert `H_B>0`; the literature audit is used to identify why that hypothesis remains open.

---

## 13. Reproducibility

`outputs/G1031/checker.py` imports only frozen G856/G960 certificate code for the load-bearing numerical statements. It checks:

1. the exact G960 retained area `90601/16220160000`;
2. the source-shrunk Route426 saving interval;
3. exact support saturation at `a=1.751` and `1.7509`;
4. G856 excess intervals at both targets;
5. Route426 residual deficit intervals;
6. exact interval evaluation of `J(a)=K_0(a)`;
7. directed critical uniform `H_B` thresholds;
8. strict positive margins for clean `0.000234` and `0.000660` hypotheses;
9. collar-only critical fractions above `0.97`;
10. the already-negative residual at the promoted Route426 point.

The run ends with

`ALL_G1031_DIAGNOSTICS_PASSED`.

The computation is an interval certificate for explicit coefficient arithmetic. It is not evidence that the missing reverse theorem is true and is not a finite Goldbach search.

---

## 14. Claim ledger

| Claim | Status |
|---|---|
| physical reverse sequence (0.1) and one-count orientation | **exact / frozen G802 geometry** |
| initial local coefficient `4/L` | **frozen G802 theorem normalization** |
| Route426 source-shrunk `E_2` module | **frozen G960 promotion-grade input; independently rerun** |
| same `E_2` core remains available at `a=1.751,1.7509` | **proved exact support monotonicity + interval replay** |
| Route426 residual intervals (0.3)--(0.4) | **finite_verified interval certificate** |
| standalone reverse row combines additively with Route426 | **proved exact inequality/sign chronology** |
| reverse functional (0.6) | **proved exact algebra** |
| uniform critical thresholds (0.9)--(0.10) | **finite_verified** |
| clean `0.000234` / `0.000660` conditional implications | **proved conditional theorem** |
| Wu's published `H(s)` may be transplanted to reverse Bado | **NO** |
| G851 original distribution automatically implies reverse `H_B>0` | **NO** |
| natural MZA switched family is `r ell+p_1m=N` | **proved exact rewriting** |
| current G851 proves MZA `(A4),(A5)` for that family | **NOT ESTABLISHED / OPEN** |
| current audited primary theorem proves positive reverse `H_B` | **NO theorem found** |
| collar-only route is numerically mild | **NO; requires >97.6% normalized saving** |
| Proposition `(1+1.751)` | **conditional on RBDS-1031; not proved here** |
| Proposition `(1+1.7509)` | **conditional on RBDS-1031; not proved here** |
| binary Goldbach | **OPEN** |

---

## 15. Provenance hashes

The final `SOURCE_MANIFEST.txt` records exact hashes. Load-bearing frozen RESULT hashes include:

- G802: `e6535774dd57ab973894e5416cbdd3306cd30704e1e1c1e45c8aafb47220d7c1`;
- G851: `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
- G856: `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`;
- G900: `2e14631bd7ebf1df08aab299ff99a62f075f17f7f0af78568d581691f3c08e96`;
- G959: `d8aa90ac9d0e78caa78bd653fbae34f8f42906129b7524408b46e7739124f0d4`;
- G960: `988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52`;
- G965: `65b4c4a6079ce344d69e2453d8dae65107a01629c538bb3cb37bb7c0841c4c7d`;
- G970: `84d46f6b10bf861b2d241ddd9bb7216c744e7a16ecd06ee502d8cbf5ff08bfa1`.

Cached primary-source hashes:

- Wu 2008 text: `2e6bd146e686a5f263e5a8a024dc949b33c116036843814004290a802cd218ec`;
- Wu 2008 PDF: `6715a00765161e566df6cf12a8155474e9bcb07a3b2f198395a8334e35a42392`;
- MZA text: `17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`;
- MZA PDF: `d647614df18640e77156c0b2c89cce15024ee4db30aead5b205d565d05f47e12`.

---

## Final conclusion

Route426 changes the quantitative target but not the structural reverse-sequence obstruction.

The promotion-grade two-Buchstab core lowers the residual deficit to only

\[
4.99205\times10^{-4}
\]

at `a=1.751` and

\[
1.41227\times10^{-3}
\]

at `a=1.7509`. A broad uniform reverse correction of merely

\[
2.34\times10^{-4}
\quad\text{or}\quad
6.60\times10^{-4}
\]

would cross the comparison line. These are tiny by double-sieve standards.

But current published Wu corrections belong to a different special sequence, and the general MZA switching framework exposes genuinely new `(A4),(A5)` obligations for the switched fixed-target family

\[
r\ell+p_1m=N.
\]

No audited current theorem supplies those obligations or an equivalent standalone upper saving for the actual reverse initial row.

Therefore the right next theorem is not another nested Buchstab optimization and not a collar-only patch. It is a **broad, branch-labelled reverse initial-row theorem** satisfying (11.1)--(11.2).

\[
\boxed{\textbf{G1031: sharp successor isolated; no new unconditional exponent. Goldbach OPEN.}}
\]
