# G960 RESULT — independent end-to-end fixed-N gate for `a=1.7510548`

Date: 2026-09-01  
Target: one adversarial sufficiently large fixed even integer `N` throughout.

## Verdict

\[
\boxed{\textbf{PASS WITH EXPLICIT REPAIR — PROMOTION-GRADE INTERNAL PROJECT THEOREM}}
\]

The candidate G901 theorem is **not source-legal verbatim**, but its two substantive interface defects are repairable with room:

1. the literal Lichtman Proposition 5.2 epsilon losses must be paid, rather than using the principal anatomy levels exactly;
2. the second moving Buchstab cutoff in `S(A_{\ell p},p)` must be frozen on short multiplicative `p`-packets before `p` is inserted as a source modulus factor.

After both repairs, an independent interval certificate still leaves a fixed positive coefficient gap. Therefore the following statement is promotion-grade **as a literature-dependent internal project theorem**:

> For
> \[
> a=\frac{4377637}{2500000}=1.7510548,
> \]
> every sufficiently large even integer `N` has primes `P,q` and an auxiliary `r` equal to `1` or a prime such that
> \[
> \boxed{N=P+rq,\qquad r\le q^{a-1}.}
> \]

This is Proposition `(1+1.7510548)` in the project's standard parametrization.

It is much weaker than binary Goldbach.  
\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 1. Evidence boundary

G960 did not promote unfinished sibling work.

- G957 had no result files at the G960 gate.
- G958 had an unfinished `TRACE.md`; it was used only as hostile guidance.
- G959 had interval-certificate scripts/output but no `RESULT.md`; it was non-load-bearing corroboration.
- G901's current `RESULT.md` was not frozen/read-only. Its SHA-256 during the audit was
  `3226480e5412589ee2bb5623fed8d0f000991e19207ad97185e66d3dc5403264`.

Frozen positive project dependencies used after direct inspection:

- G851 — repaired fixed-target Bado/Lichtman transfer, SHA-256  
  `3a12773e7c60147f621b204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
- G852 — two-log removal,  
  `49fd19b1f440c062e8239f8f30c8db5648803964e20fdd7d9d4c50d386ca388e`;
- G853 — small-`nu` endpoint repair,  
  `c1ffd8fb0f53fc5f4ac61a6d4743e43f290818d8eb5fe663373861804a1e181e`;
- G854 — AP-specific proper-prime-power deweighting and terminal-survivor cleanup,  
  `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345`;
- G856 — repaired one-Buchstab coefficient architecture,  
  `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`;
- G894 — strict compact-support endpoint repair,  
  `17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f`;
- G895 — independently reconstructed fixed-N count bridge/normalization,  
  `ce31d9e1342ff51cda13863dd5eb48b210f1a021d9863f61c28f89b2461ad515`;
- G896 — independent interval-Taylor certificate for the old coefficient,  
  `fab2e49c0e5f92512c08ffe985307e6fe06dbc92c6a1fba01645dc9d5e9a4dcf`.

---

## 2. Primary-source interfaces rechecked

### 2.1 Lichtman

Primary source archive:

`literature/lichtman_2309.08522_source.tar`  
SHA-256 `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

The source proposition labelled `proposition:MainProp` (compiled Proposition 5.2) is uniform over

\[
0<|a|<x^{1+\varepsilon}
\]

and, for a short factor `U=x^\nu` and source-modulus exponents `(A,B,C)`, requires literal strict inequalities with `-8\varepsilon` and `-15\varepsilon` reserves. At residue exponent one and spectral exponent `\theta=7/32`, the anatomy function is

\[
\boxed{
\vartheta(t)=\min\left\{
\frac{1+t}{2},
\frac{32-34t}{39},
\frac{57}{64}-\frac{3t}{2}
\right\}.}
\tag{2.1}
\]

The current arXiv record was checked again on 2026-09-01; no correction or withdrawal affecting the used source statement surfaced.

### 2.2 Maynard

Primary preserved text:

`outputs/G38/maynard_2006.07088.txt`  
SHA-256 `2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

Maynard's Proposition 5.2 and proof supply the two-large-variable divisor-function progression endpoint used behind the frozen G851/G852 repairs. The proof is uniform on arbitrary subintervals after separation and supports the two-log Abel/layer-cake repair. The current AMS record identifies *Memoirs AMS* 306 (2025), no. 1543; no correction/withdrawal surfaced.

### 2.3 Linear-sieve functions

Primary published text used for the standard linear-sieve differential equations:

K. Matomaki and S. Zuniga Alterman, *Weighted sieves with switching*, *Math. Proc. Cambridge Philos. Soc.* 179 (2025), 351--372.

Local text SHA-256:
`17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`.

With

\[
\phi(u)=\frac{f(u)}{2e^\gamma},
\qquad
\Phi(u)=\frac{F(u)}{2e^\gamma},
\]

the source differential system gives

\[
(u\phi(u))'=\Phi(u-1).
\tag{2.2}
\]

For `3<u<=5`,

\[
\boxed{
\Phi(u)=\frac{1+\displaystyle\int_2^{u-1}\frac{\log(t-1)}t\,dt}{u}.}
\tag{2.3}
\]

The current Cambridge record remains live; no correction/withdrawal surfaced.

### 2.4 Runbo Li

Primary published PDF:

`outputs/G806/sources/li_2026_published.pdf`  
SHA-256 `bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

For every sufficiently large fixed even `N`, the published theorem states

\[
\boxed{
D_{1,2}(N)\ge1.9728\,C(N)\frac{N}{(\log N)^2}.}
\tag{2.4}
\]

The current 2026 bibliographic record gives *Mathematical Reports* 28(78), nos. 1--2, 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`. No correction/retraction surfaced in the targeted check.

G960 uses (2.4) strictly as a published literature theorem; it does not claim an internal re-proof of Li's full numerical computation.

---

## 3. Physical two-Buchstab geometry

Use the repaired Bado/Lichtman coordinates

\[
\frac{21}{50}<\rho<\frac12,
\qquad L=1-\rho,
\]

and first/second exposed Buchstab primes

\[
\ell\asymp x^s,
\qquad p\asymp x^v,
\qquad 0<v<s.
\]

G960 retains the explicit safe triangle

\[
T_0=\frac{25}{128},
\qquad
s_*=\frac{147}{1280},
\]

\[
\boxed{
\mathcal T=\left\{(s,v):
\frac19\le s\le s_*,
\quad
\frac{1-s}{11}\le v\le T_0-s
\right\}.}
\tag{3.1}
\]

On this region

\[
s+v\le\frac{25}{128}<\frac15,
\]

so both anatomy levels use the first branch of (2.1):

\[
\vartheta(s)=\frac{1+s}{2},
\qquad
\vartheta(s+v)=\frac{1+s+v}{2}.
\tag{3.2}
\]

The physical ordering is strict because

\[
\frac19>\frac12\frac{25}{128},
\]

hence `v<=25/128-s<s`.

The second exposed prime is therefore physically smaller than `ell`, and after the moving-cutoff freeze below, every residual sieve prime is smaller still. This gives exact recovery of the two exposed prime factors from the source modulus and no representation multiplicity.

---

## 4. Repair I — pay the literal source epsilon

G901's wording used the principal levels `vartheta(s)` and `vartheta(s+v)` too literally. The source inequalities have fixed negative epsilon margins.

G960 fixes

\[
\varepsilon=10^{-10}
\]

and uses throughout

\[
\boxed{\vartheta_*(t)=\vartheta(t)-20\varepsilon.}
\tag{4.1}
\]

This is a genuine fixed source parameter, not a limiting symbolic epsilon inserted after the theorem.

Using the same two-margin hierarchy as frozen G851, every actually used `Q_1,Q_2,Q_3` cell remains literal source-legal. The task checker proves the following reserves exactly:

\[
Q_3\text{ exponent reserve}
=\frac{53}{768}-14\varepsilon
>0.0690104152,
\tag{4.2}
\]

and, against the right sides of the literal Proposition-5.2 inequalities,

\[
\boxed{
R_2=28\varepsilon,
\quad
R_3=22\varepsilon,
\quad
R_4=\left(23+36\frac7{32}\right)\varepsilon
=\frac{247}{8}\varepsilon.}
\tag{4.3}
\]

All are strictly positive.

The complete old-level second-Buchstab identity is also still covered. On the safe strip the overlap/assignment reserve is bounded below by

\[
\boxed{
\frac{545}{2560}-20\varepsilon
=0.212890623\ldots>0.}
\tag{4.4}
\]

Thus no unfavorable second-prime cell is dropped when the refinement is inserted.

The no-medium fallback only becomes easier after lowering the total anatomy level; its zero-margin ceiling `153/256` already lies below `2/3` by

\[
\frac23-\frac{153}{256}=\frac{53}{768}>0.
\tag{4.5}
\]

---

## 5. Repair II — freeze the second moving Buchstab cutoff

This is the most important interface not written explicitly in G901.

The second physical layer is

\[
S(\mathcal A_{\ell p},p).
\]

Its residual sieve support depends on the same running prime `p` that the new source assignment wants to place into the modulus factor `Q_2=\ell p`. Therefore one cannot directly claim an independent 1-bounded source modulus array.

Partition the `p` range into short multiplicative packets

\[
Y<p\le Y(1+\eta_B),
\qquad
\eta_B=(\log N)^{-B}.
\tag{5.1}
\]

For each packet, Buchstab gives the exact nonnegative identity

\[
\boxed{
S(\mathcal A_{\ell p},Y)-S(\mathcal A_{\ell p},p)
=
\sum_{Y\le r<p}S(\mathcal A_{\ell p r},r)
\ge0.}
\tag{5.2}
\]

Since the second layer is being **upper-bounded before subtraction** inside the first-layer lower bound, replacing `p` by the lower packet endpoint `Y` is safe. It weakens the desired saving, so no favorable sign is being invented.

After this replacement the modified upper-sieve coefficient is supported on residual primes `<Y` and is independent of the running `p`. Since

\[
P^+(d)<Y<p<\ell,
\]

the largest two prime factors of the source modulus recover `ell,p` uniquely. Thus the `Q_2=ell p` coefficient is genuinely one-count and source-admissible.

The positive freezing loss is negligible by elementary counting. Discarding remaining sifting conditions gives

\[
E_{\mathrm{freeze},2}
\ll
\eta_B x+\eta_B x^{s+2v+o(1)}.
\tag{5.3}
\]

On (3.1),

\[
\boxed{
s+2v\le2\frac{25}{128}-\frac19=\frac{161}{576}<1.}
\tag{5.4}
\]

Hence

\[
\boxed{
E_{\mathrm{freeze},2}
\ll_A x(\log x)^{-A}}
\tag{5.5}
\]

for every fixed `A`, by taking `B` sufficiently large. No distribution theorem is used in this freezing estimate, so there is no circularity.

The identical sign principle is already frozen for the first moving Buchstab cutoff in G851.

---

## 6. Narrowing one over-strong G901 statement

G901 described one finite union of exponent polytopes as the **complete exact** multi-Buchstab legal set. G960 does not need, and does not promote, that completeness wording. Other harmless legal placements of residual well-factorable pieces may exist.

What is proved and used is narrower:

> The explicit assignment family with the ordered exposed product `Q_2=ell p` and the repaired G851-style `Q_1,Q_3` split is source-legal on the safe triangle after (4.1), with the endpoint and one-count repairs above.

That is sufficient for the numerical improvement and the final theorem.

---

## 7. Source-shrunk nested coefficient

Let

\[
\Phi(u)=F(u)/(2e^\gamma).
\]

On the safe triangle, after the same `20 eps` shrink is paid at both old and new levels,

\[
\boxed{
u_{0,\varepsilon}(s,v)
=
\frac{1-s-2v-40\varepsilon}{2v},}
\tag{7.1}
\]

and

\[
\boxed{
u_{1,\varepsilon}(s,v)
=u_{0,\varepsilon}(s,v)+\frac12.}
\tag{7.2}
\]

The source-shrunk outer `L` range also changes. Since

\[
\vartheta_*(s)=\frac{1+s}{2}-20\varepsilon,
\]

the outer weight is conservatively

\[
\boxed{
W_\varepsilon(s)
=\log\frac{1+s-40\varepsilon}{1-s+40\varepsilon}.}
\tag{7.3}
\]

Thus a rigorously safe nested saving is

\[
E_{2,\varepsilon}
=4\int\!W_\varepsilon(s)
\int
\frac{\Phi(u_{0,\varepsilon})-\Phi(u_{1,\varepsilon})}
{s v^2}\,dv\,ds,
\tag{7.4}
\]

restricted to any inscribed region on which the source inequalities hold.

No unshrunk endpoint is used in the certified gain.

---

## 8. Independent interval certificate

Task-owned files:

- `outputs/G960/checker.py`, SHA-256  
  `8af629540f177adb7cc3d872394eda14589fd6a78abff4d0368f71b38655e08f`;
- `outputs/G960/checker.txt`, SHA-256  
  `5ac2a89f5ea1b72d7491eb2775386f20fcb45648f3743e262bb20649fa704bca`.

The checker first imports only frozen G896's independent interval-Taylor implementation to evaluate the **old** one-Buchstab coefficient at

\[
a=\frac{4377637}{2500000}.
\]

It obtains

\[
\boxed{
K_{\rm old}(a)-1.9728
\in
[9.139918032490400\ldots,
 9.139918032518123\ldots]\times10^{-6}.}
\tag{8.1}
\]

For the new gain it independently uses (2.3), verifies `Phi` is decreasing on the required interval, and integrates a rational `10 x 10` inscribed rectangle core of (3.1) using directed interval arithmetic and a composite Simpson formula with explicit fourth-derivative remainder.

The retained exact rectangle area is

\[
\frac{90601}{16220160000}.
\tag{8.2}
\]

The fully source-shrunk saving is certified as

\[
\boxed{
E_{2,\varepsilon,\rm core}
\in
[1.0247342540627665\ldots,
 1.0247486709284282\ldots]\times10^{-5}.}
\tag{8.3}
\]

Subtracting (8.1),

\[
\boxed{
E_{2,\varepsilon,\rm core}
-igl(K_{\rm old}(a)-1.9728\bigr)
>
1.1074245081095423\times10^{-6}.}
\tag{8.4}
\]

Therefore, after the actual source epsilon shrink,

\[
\boxed{
K_{\rm new}(1.7510548)
<1.9728-1.1074245081\times10^{-6}.}
\tag{8.5}
\]

The packet-freezing error (5.5), all source discrepancies, and all fixed-polylogarithmic restoration costs are `o(1)` on this normalized coefficient scale, so they do not consume the fixed gap (8.4) for sufficiently large `N`.

The checker also proves exact positive endpoint margins

\[
\boxed{
\frac{29}{50}-\frac1a
=
\frac{1951473}{218881850}>0,}
\tag{8.6}
\]

and

\[
\boxed{
\frac2a-1-\frac{147}{1280}
=
\frac{153112001}{5603375360}>0.}
\tag{8.7}
\]

Thus neither the repaired-transfer endpoint `L=29/50` nor the outer-`L` triangle support is being touched.

This numerical computation certifies explicit real inequalities only; it is not a finite search over Goldbach targets.

---

## 9. Fixed-target cleanup and deweighting

G960 directly re-opened the frozen G854 cleanup lemma.

After the source discrepancy has been proved with arbitrary logarithmic saving:

1. **Proper analytic prime powers.** Replacing the temporary von-Mangoldt normalized weights by genuine prime indicators costs
   \[
   o_A(N(\log N)^{-A})
   \]
   for every fixed `A`. Physical prime-square complements `r=q` are not deleted by this step: they remain genuine prime pairs and are counted exactly once.

2. **Exceptional equality.** The case `uv=N`, where a naive divisor-support argument fails, is separated and is power-negligible because the modulus level is a fixed power below `N`.

3. **Almost-prime endpoint.** Excluding the possible value `N-P=1` from Li's convenient count costs at most one representation.

4. **Terminal endpoint.** The value `N-rq=1` costs `O(1)`.

5. **Composite false terminal survivors.** Because the terminal sieve omits primes dividing `N`, any surviving positive composite `N-rq` must have least prime divisor dividing `N`; in the prime-pair geometry this forces
   \[
   r\mid N\quad\text{or}\quad q\mid N.
   \]
   On the transferred range these pairs contribute
   \[
   O((\log N)N^{29/50+o(1)}+(\log N)N^{1/2})
   =o_A(N(\log N)^{-A}).
   \]

All cleanup therefore satisfies

\[
\boxed{
o\!\left(C(N)\frac{N}{(\log N)^2}\right)}
\tag{9.1}
\]

for the single fixed target `N`.

No averaging over Goldbach targets is introduced.

---

## 10. One-count and singular-series normalization

For `1<a<2`, define the once-counted bad semiprime set by the canonical orientation

\[
N=P+rq,
\qquad r\le q,
\qquad r>q^{a-1},
\tag{10.1}
\]

with all three displayed nonunit variables prime.

Distinct-prime semiprimes have a unique orientation; a square `r=q` is also counted exactly once. Prime complements are outside the bad set and may be written with auxiliary factor `r=1`.

The upper bad-count coefficient and Li's lower theorem use the same normalization

\[
\boxed{C(N)\frac{N}{(\log N)^2},}
\tag{10.2}
\]

where

\[
C(N)=
\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}
\prod_{p>2}\left(1-\frac1{(p-1)^2}\right).
\tag{10.3}
\]

The second Euler product converges to a positive constant and every factor in the first product is `>1`; consequently

\[
C(N)\ge c_*>0.
\tag{10.4}
\]

Hence a fixed positive coefficient gap dominates all `O(1)` endpoint terms for sufficiently large `N`.

No hidden factor `2`, ordered-pair conversion, or alternative singular-series convention appears at the comparison point.

---

## 11. End-to-end subtraction

Let

\[
\delta_0:=1.1074245081\times10^{-6}.
\]

By Sections 3--10, after choosing the fixed packet/source parameters and then taking the fixed target `N` sufficiently large,

\[
\boxed{
B_a(N)
\le
(1.9728-\delta_0+o(1))
C(N)\frac{N}{(\log N)^2},}
\tag{11.1}
\]

where

\[
a=1.7510548.
\]

Runbo Li supplies

\[
D_{1,2}(N)
\ge
1.9728 C(N)\frac{N}{(\log N)^2}.
\tag{11.2}
\]

Let `D^*_{1,2}` exclude the possible endpoint `N-P=1`. Then

\[
D^*_{1,2}(N)\ge D_{1,2}(N)-1.
\tag{11.3}
\]

Combining (10.4), (11.1)--(11.3),

\[
D^*_{1,2}(N)-B_a(N)>0
\]

for every sufficiently large fixed even `N`.

Thus at least one element of the Chen count is not `a`-bad. If its complement is prime, set the auxiliary factor `r=1`. If it is semiprime, write it uniquely as `rq` with `r<=q`; because it is not bad,

\[
r\le q^{a-1}.
\]

Therefore

\[
\boxed{
N=P+rq,
\qquad
r\le q^{0.7510548},
}
\tag{11.4}
\]

with `P,q` prime and `r=1` or prime.

This proves Proposition `(1+1.7510548)` from the stated literature inputs and frozen project lemmas.

---

## 12. Sign / positivity firewall

The promotion depends on the following chronology and no other hidden sign resource.

1. Buchstab identities are exact before any absolute-value theorem.
2. The physical bad terminal count is initial sifted mass minus nonnegative first Buchstab layers.
3. A first layer is lower-bounded as a lower-sieved initial term minus **upper-bounded positive second layers**.
4. Increasing the legal second-layer distribution level decreases those upper bounds, so it increases the first-layer lower bound.
5. Because the first layer is globally subtracted, this produces a negative correction to the bad-count upper coefficient.
6. Both moving-cutoff packet freezes weaken the desired saving. Their positive error is retained and bounded; it is never dropped with the wrong sign.
7. Heath--Brown/Mobius signs are retained algebraically until a positive discrepancy norm erases them. No erased sign is later reused.
8. No spectral root-number sign crosses a theorem boundary here. The number `7/32` is a spectral exponent only.

Hence the new saving in (8.4) is not created by sign resurrection.

---

## 13. Claim-status ledger

- `literature`: Runbo Li fixed-target `1.9728` theorem.
- `literature`: Lichtman large-residue well-factorable distribution interfaces.
- `literature`: Maynard divisor-function progression endpoint.
- `literature`: standard linear-sieve differential equations / explicit `Phi` branch.
- `proved_lemma`: source-epsilon repair `vartheta_*=vartheta-20 eps` with literal Proposition-5.2 reserves.
- `proved_lemma`: complete old-level coverage of the physical second Buchstab identity on the retained strip.
- `proved_lemma`: nested second-cutoff packet freeze with error `O_A(x log^{-A}x)`.
- `proved_lemma`: exact one-count of the ordered exposed pair after freezing.
- `finite_verified`: source-shrunk interval saving and strict positive coefficient margin (8.4).
- `proved_project_input`: fixed-target proper-prime-power and terminal-survivor cleanup from frozen G854.
- `proved_project_input`: endpoint/singular-series/physical count bridge from frozen G894/G895.
- `promotion_grade / literature-dependent internal theorem`: Proposition `(1+1.7510548)`.
- `not promoted`: G901's wording that its displayed multi-Buchstab union is the complete exact legal polytope.
- `open`: further optimization of the nested Buchstab region and binary Goldbach.

---

## 14. Parent-facing conclusion

The old repaired one-Buchstab threshold near `1.7510558011` is **not** the limit of the currently available source chain. A genuinely source-legal two-Buchstab refinement already yields a strict improvement.

G901 identified the correct mechanism, but two source-interface repairs are required before promotion: pay the fixed Lichtman epsilon losses and freeze the second moving `p` cutoff. G960 performs both repairs and then recomputes the coefficient with the shrunken levels and shrunken outer `L` support.

The certified surviving gap is

\[
\boxed{>1.1074245081\times10^{-6}.}
\]

That fixed gap survives all arbitrary-log transfer/freeze/restoration errors and all power-negligible fixed-target cleanup terms.

Therefore:

\[
\boxed{\textbf{Proposition }(1+1.7510548)\textbf{ is promotion-grade from the stated inputs.}}
\]

The correct provenance is **G901 mechanism + G960 explicit repairs**, not G901 verbatim.

\[
\boxed{\textbf{Binary Goldbach remains OPEN.}}
\]
