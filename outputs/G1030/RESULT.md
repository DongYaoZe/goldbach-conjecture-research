# G1030 RESULT — exact remaining deficit at `a=1.7509` after validated multi-Buchstab gains

Date: 2026-09-02  
Target: one adversarial sufficiently large fixed even integer `N` throughout.  
Goldbach status: **OPEN**.

## Executive verdict

The fixed-`N` coefficient ledger can be sharpened beyond G965 by replacing its provisional G901 numerical core with the **source-shrunk, end-to-end promotion-grade G960 core**, and by independently repairing the one missing global-consistency lemma in the frozen G898 correction.

At

\[
a=1.7509=\frac{17509}{10000},
\]

the resulting repaired bad-semiprime coefficient exceeds Runbo Li's published comparison constant `1.9728` by an interval

\[
\boxed{
0.0014114644716814314971
< D_{1030} <
0.0014114646160005924143.
}
\tag{1}
\]

Therefore the weakest clean **global incremental theorem** sufficient for positivity is any sign-legal correction satisfying

\[
\boxed{
\mathcal E_{\rm new}>0.001411464616000593.
}
\tag{2}
\]

The exact new once-counted physical ratio collar created when the promoted reference exponent

\[
a_{\rm ref}=1.7510548=\frac{4377637}{2500000}
\]

is lowered to `1.7509` is

\[
\boxed{
q^{7509/10000}<r\le q^{1877637/2500000},
}
\tag{3}
\]

or, with

\[
L=\frac{\log q}{\log(rq)},
\]

\[
\boxed{
\frac{2500000}{4377637}<L\le\frac{10000}{17509}.
}
\tag{4}
\]

The exponent width is exactly

\[
\boxed{\frac{387}{2500000}=0.0001548,}
\tag{5}
\]

and the `L`-width is exactly

\[
\boxed{
\frac{3870000}{76648046233}
=5.049052376672078\ldots\times10^{-5}.
}
\tag{6}
\]

The sharper **collar-only weakest successor theorem** is not naturally stated as a near-total saving.  Let `B_C(N)` denote the once-oriented bad-semiprime contribution supported on (3), in the same `C(N)N/(log N)^2` normalization as the repaired coefficient ledger.  The validated ledger at `a_ref` has a fixed surplus interval

\[
\boxed{
1.9109201570228857\times10^{-6}
< M_{\rm ref}<
1.9110647787758029\times10^{-6}.
}
\tag{7}
\]

Hence it is sufficient to prove, for some fixed `eta>0`,

\[
\boxed{
B_{\mathcal C}(N)
\le
\left(1.9109201570228857\times10^{-6}-\eta\right)
C(N)\frac{N}{(\log N)^2}.
}
\tag{8}
\]

This theorem acts **only** on the exact new collar and leaves the already promoted `a_ref` ledger unchanged.  Equivalently, relative to the present collar upper coefficient it must save more than (2).

The current repaired collar increment is

\[
\boxed{
0.0014133755361576153
< I_{\rm collar}<
0.0014133755364602073.
}
\tag{9}
\]

Thus a collar-only repair has to remove approximately `99.8648%` of that current upper coefficient:

\[
\boxed{
0.9986478718999466\ldots
<\frac{D_{1030}}{I_{\rm collar}}<
0.9986479742233138\ldots .
}
\tag{10}
\]

So (8) is the logically narrowest theorem, but it is quantitatively severe.  A weaker local improvement spread over a broader already once-counted bad-semiprime branch may be much more realistic.

No binary Goldbach theorem follows here.

---

## 1. Evidence and promotion boundary

Task packet:

- `tasks/G1030.md`, SHA-256 `5eb0fb4e2baf350b57fe1a8a79cfee1dcc26a6ace2cd0b418bb2069abc8d62f4`.
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Frozen / promotion-grade project inputs used positively:

- G856 repaired one-Buchstab coefficient, SHA-256 `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`;
- G898 frozen second-Buchstab local correction, SHA-256 `546fbf0a2df6a923f5fe2b15730cb07b28fab182964ea2b38229c25f2d1d87d0`, used only after the missing complete-old-family lemma is independently repaired in Section 3 below;
- G960 promotion-grade source-shrunk two-Buchstab theorem, SHA-256 `988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52`;
- G965 previous `a=1.7509` coefficient/collar ledger, SHA-256 `65b4c4a6079ce344d69e2453d8dae65107a01629c538bb3cb37bb7c0841c4c7d`;
- G1028 tighter two-core promotion gate, SHA-256 `5e25496a1b87b02dba352dffbd153366b962592f0a5220460bda82a18e3cf6a7`;
- parent Route426 maintained promotion note, SHA-256 `87feb55d255e410d2ef988c36e41457c90d4dc38e01090ef8ea262f736d551e9`.

At the final G1030 dependency gate on 2026-09-02, `G1021`--`G1027` still had no `RESULT.md`.  In particular the strict-blind duplicate, hostile audit, interval certificate, and end-to-end gate intended to validate the G962 third-Buchstab candidate had not returned.  Therefore **no G962 third-Buchstab numerical gain is used positively in G1030**.

G1028 explicitly declines promotion of the tighter scalar point `1.751054728631`; therefore the promotion-grade reference for the exact collar is still Route426/G960's

\[
a_{\rm ref}=1.7510548.
\]

This evidence firewall is important: “all validated gains” here means gains whose source/sign attachment is either already promotion-grade (G960) or independently repaired and re-proved inside this child (G898 Section 3), not unfinished higher-Buchstab candidates.

---

## 2. Primary-source boundary

Two external interfaces remain load-bearing only through the repaired frozen project chain, but were directly rechecked.

### 2.1 Lichtman

Local primary TeX:

`outputs/G806/sources/lichtman_2309.08522/src/primesAPGold2.tex`

SHA-256 `8567ad5b272d8e2fbad07db6bccacd6629905f3934d3a5ac03c39fb61abf270e`.

Proposition `proposition:MainProp` literally requires, for `NM~x`,

\[
Q_1<Nx^{-\epsilon},
\]

\[
N^2Q_2Q_3^2<x^{1-8\epsilon},
\]

\[
a^\theta NQ_1Q_2^5Q_3^2<x^{2-15\epsilon},
\]

\[
(NQ_3/Q_2)^{2\theta}NQ_1Q_2^5Q_3^2<x^{2-15\epsilon},
\]

and is uniform over

\[
0<|a|<x^{1+\epsilon}.
\]

Thus the fixed growing Goldbach residue used in the repaired transfer is within the literal source interface.  A current arXiv check on 2026-09-02 still exposes arXiv:2309.08522 as the active Lichtman record; no correction/withdrawal affecting this proposition surfaced.

### 2.2 Runbo Li

Local current arXiv-v4 primary TeX:

`outputs/G806/sources/arxiv_v4/main.tex`

SHA-256 `15ba8738602051e6916d772e92b225755fa8448f2eb7974e11d38fe5d6c328b1`.

Its theorem states for sufficiently large even `N`

\[
D_{1,2}(N)\ge1.9728\,C(N)\frac{N}{(\log N)^2}.
\tag{11}
\]

The 2026 published journal record remains indexed as *Mathematical Reports* 28(78), nos. 1--2, pp. 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`; no correction/retraction affecting (11) surfaced in the 2026-09-02 status check.

No new external theorem beyond these already audited interfaces is introduced by G1030.

---

## 3. Independent repair of the G898 complete-old-family lemma

G898's favorable rectangle is

\[
\frac{393}{2000}\le s\le\frac{79}{400},
\qquad
\frac{389}{2000}\le t\le\frac{39}{200},
\]

and its incremental correction is source-legal on that rectangle.  The logical issue identified after G898 is that the differential-difference reassembly needs the **entire physical second-Buchstab family** at the old level before a favorable subfamily can be replaced by a stronger upper bound.

G1030 repairs this directly.

On the entire G898 first-prime box the anatomy level is

\[
\vartheta(s)=\frac{57}{64}-\frac{3s}{2}.
\]

For an arbitrary physical second exposed prime exponent `0<t<s`, the two-placement old-level cover is guaranteed by

\[
\vartheta(s)>s+2t.
\]

Since `t<s`, it suffices to check `vartheta(s)>3s`, and uniformly

\[
\vartheta(s)-3s
=
\frac{57}{64}-\frac92s
\ge
\frac{57}{64}-\frac92\frac{79}{400}
=
\boxed{\frac3{1600}>0.}
\tag{12}
\]

The margin is fixed, so all literal source epsilon reserves can be chosen below it.  The no-medium fallback remains within the already repaired G851/G856 range.  The moving-second-cutoff elementary loss is power-saving uniformly because

\[
s+2t<3s\le\frac{237}{400}<1.
\tag{13}
\]

Thus every second-prime cell is first controllable at the old level, after which G898's favorable rectangle may legally receive the improved level.  This closes the missing reassembly step without adding a new distribution hypothesis.

Status of (12)--(13): **proved lemma from exact algebra + frozen repaired source geometry + directly read primary Lichtman interface.**

The physical sign remains the same: the positive first Buchstab layer is globally subtracted; its positive second descendants are upper-bounded before subtraction inside the lower bound; lowering those upper bounds therefore lowers the final bad-semiprime upper coefficient.  No Möbius/dispersion sign is resurrected after positivity.

---

## 4. Why G898 and G960 may be added

The G960 retained source-shrunk core lies in

\[
\frac19\le s\le\frac{147}{1280},
\]

while G898 has

\[
\frac{393}{2000}\le s\le\frac{79}{400}.
\]

Exact arithmetic gives

\[
\boxed{
\frac{147}{1280}<\frac{393}{2000}.
}
\tag{14}
\]

Therefore the two corrections are disjoint in the **first physical exposed Buchstab prime**.  They do not subtract the same first-layer packet twice, so their coefficient savings are additive.

This is stronger than merely observing that their source-modulus assignments look different: the disjointness is physical before positivity.

---

## 5. Repaired coefficient ledger at `a=1.7509`

G965 independently replayed the frozen G856 coefficient and obtained

\[
K_{856}(1.7509)-1.9728
\in
[0.0014225160327861355,
 0.0014225160329366398].
\tag{15}
\]

The frozen G898 correction contributes

\[
E_{898}(1.7509)
\in
[8.040743954197207\times10^{-7},
 8.040743954197209\times10^{-7}].
\tag{16}
\]

G960's **source-shrunk promotion-grade** retained core satisfies

\[
E_{960}
\in
[1.0247342540627665\times10^{-5},
 1.0247486709284282\times10^{-5}].
\tag{17}
\]

Because of (14), subtracting (16) and (17) from (15) is legitimate.  Directed endpoint subtraction gives

\[
D_{1030}^{-}
=0.0014225160327861355
-8.040743954197209\times10^{-7}
-1.0247486709284282\times10^{-5},
\]

\[
D_{1030}^{+}
=0.0014225160329366398
-8.040743954197207\times10^{-7}
-1.0247342540627665\times10^{-5},
\]

which is exactly the interval (1).

This improves G965's previous provisional G901-core target because G960's source-shrunk certified core is slightly larger than the earlier provisional retained core and, crucially, has already passed the fixed-`N` end-to-end source/sign gate.

Equation (2) follows immediately.

---

## 6. Exact ratio collar and saturation

For an oriented semiprime complement

\[
N=P+rq,
\qquad r\le q,
\]

the restricted representation at exponent `a` regards the semiprime as good when

\[
r\le q^{a-1}.
\]

Lowering from `a_ref=1.7510548` to `a=1.7509` therefore changes status only for

\[
q^{a-1}<r\le q^{a_{ref}-1},
\]

which is exactly (3).

The exponent endpoints are rational:

\[
a-1=\frac{7509}{10000},
\qquad
a_{ref}-1=\frac{1877637}{2500000},
\]

and their difference is (5).

In `L` coordinates the condition `r=q^\eta` gives

\[
L=\frac{1}{1+\eta},
\]

so the collar becomes (4).  Exact subtraction gives (6).

The G960 core has outer ceiling

\[
L_{960,\max}
=\frac{1+147/1280}{2}
=\boxed{\frac{1427}{2560}=0.557421875},
\tag{18}
\]

whereas the new collar begins at

\[
\frac{2500000}{4377637}=0.5710843544\ldots.
\]

Hence the entire G960 correction has saturated before the collar begins and cancels exactly when comparing the two exponents.  The same was already true for the earlier provisional G901 retained core.

G965's repaired collar increment after the G898 subtraction is therefore unchanged and equals (9).

---

## 7. The weakest collar theorem

Let the validated/repaired ledger at `a_ref` have normalized surplus `M_ref` below the Li threshold.  Since lowering `a` only adds the new collar,

\[
D_{1030}=I_{\rm collar}-M_{\rm ref}.
\tag{19}
\]

Using outward endpoints from (1) and (9),

\[
M_{\rm ref}^{-}
=I_{\rm collar}^{-}-D_{1030}^{+}
=1.9109201570228857\times10^{-6},
\]

\[
M_{\rm ref}^{+}
=I_{\rm collar}^{+}-D_{1030}^{-}
=1.9110647787758029\times10^{-6}.
\tag{20}
\]

Therefore the genuinely weakest theorem localized to the newly exposed population is (8): after all existing corrections and unchanged old branches, the **entire residual normalized contribution of the collar itself** need only be made strictly smaller than the guaranteed old surplus `M_ref^-`.

Equivalently, starting from the current collar upper coefficient, a new theorem may be phrased as an incremental saving

\[
\mathcal E_{\rm collar}>D_{1030}^{+},
\]

which is (2).

The required fractional deletion is (10).  This does not make (8) false; it shows why a theorem supported only on this tiny collar is strategically unattractive.

For comparison, a hypothetical constant local reduction spread over the entire repaired bad `L` interval would only need

\[
\delta>0.004926873990428202,
\tag{21}
\]

whereas a constant local reduction forced to live only on the collar would need

\[
\delta_{\rm collar}>6.847403254282334.
\tag{22}
\]

These are diagnostic reformulations, not additional theorem claims.

---

## 8. Fixed-target chronology and one-count firewall

Every comparison above keeps the physical chronology intact.

1. `N` is one fixed adversarial sufficiently large even target; there is no averaging over Goldbach targets.
2. A bad semiprime is oriented once as `r<=q`; distinct-prime semiprimes and squares are not double-counted.
3. The first Buchstab identity is exact before any positivity step.
4. The G898 and G960 improvements lower upper bounds for positive descendants inside lower bounds for first layers that are globally subtracted; hence both create negative corrections to the bad upper coefficient.
5. Their first-prime supports are physically disjoint by (14).
6. The G898 moving-cutoff loss is retained with the unfavorable sign and is power-saving by (13).
7. G960 already froze its moving cutoff and paid literal source epsilon losses before promotion.
8. No Möbius, kappa, root-number, or dispersion sign erased by a positive norm is reused later.
9. Proper analytic prime powers, terminal false survivors, singular-series normalization and endpoint cleanup are inherited from the already repaired fixed-`N` G854/G856/G960 chain.
10. The new collar contains exactly those once-oriented semiprimes whose good/bad status changes between `a_ref` and `a`; all older good and bad populations are unchanged.

Thus (1)--(10) are a ledger on the actual physical fixed-target count, not on a target-averaged surrogate.

---

## 9. Diagnostics

Task-owned checker:

`outputs/G1030/check_g1030.py`.

It verifies with exact `Fraction` arithmetic where possible and high-precision `Decimal` arithmetic for inherited interval endpoints:

- exact exponent collar (3), width (5);
- exact `L` collar (4), width (6);
- G960 saturation ceiling (18);
- physical disjointness (14);
- G898 complete-old-family reserve (12);
- directed endpoint arithmetic producing (1), (7), (9), (10), (21), and (22).

The persisted run terminates with

`ALL_G1030_CHECKS_PASSED`.

This computation certifies scalar interval arithmetic and exact rational geometry.  It is not a finite search over Goldbach targets and does not by itself prove an infinite theorem beyond the already stated analytic inputs.

---

## 10. Claim-status ledger

- **literature:** Lichtman well-factorable distribution interface, directly checked from primary TeX.
- **literature:** Runbo Li fixed-target `1.9728` lower theorem, directly checked from primary current TeX/published record.
- **proved project input:** frozen G856 fixed-target repaired coefficient architecture.
- **proved lemma in G1030:** missing complete-old-family repair for G898, with exact margin `3/1600`.
- **proved lemma in G1030:** physical disjointness of G898 and G960 first-prime supports.
- **promotion-grade project input:** source-shrunk G960 two-Buchstab correction and Proposition `(1+1.7510548)`.
- **finite_verified / exact arithmetic:** remaining-deficit interval (1), exact collar (3)--(6), old surplus (7), collar increment (9), deletion fraction (10).
- **open:** theorem (2), equivalently collar theorem (8), or any broader sign-safe correction producing the same global gain.
- **excluded from positive premises:** unfinished/unvalidated G962 third-Buchstab gain and all absent G1021--G1027 validation tasks.
- **open:** binary Goldbach.

---

## Final conclusion

After every currently validated or independently repaired multi-Buchstab gain that can be used without crossing an unfinished promotion boundary, the exact fixed-`N` deficit at `a=1.7509` is at most

\[
\boxed{1.4114646160005925\ldots\times10^{-3}.}
\]

A clean successor target is therefore

\[
\boxed{\mathcal E_{\rm new}>1.411464616000593\times10^{-3}.}
\]

The narrowest physical place on which the **new exponent loss itself** lives is exactly

\[
\boxed{q^{0.7509}<r\le q^{0.7510548}},
\]

but a collar-only theorem would need to annihilate about `99.8648%` of the current collar upper coefficient.  The logically weakest collar formulation is instead (8): leave all previously promoted branches unchanged and reduce the full residual collar contribution below the pre-existing `a_ref` surplus.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
