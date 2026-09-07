# G965 RESULT — fixed-N coefficient target at `a=1.7509`

Date: 2026-09-01

Task: quantify the remaining main-order coefficient deficit at the fixed exponent

\[
a=1.7509=\frac{17509}{10000},
\]

for one adversarial sufficiently large even target `N`, after the repaired fixed-`N` bad-semiprime analysis and the currently available two-Buchstab improvements; then identify the narrowest physical branch that a successor saving can attack.

## Executive verdict

**NO theorem at `a=1.7509` is proved here.  The coefficient target is now sharply quantified.**

Let `K_856(a)` be the frozen repaired one-Buchstab bad-semiprime coefficient of G856 and let Runbo Li's published fixed-target Chen lower coefficient be

\[
\frac{1233}{625}=1.9728.
\]

A fresh interval replay at `a=1.7509` gives

\[
\boxed{
K_{856}(1.7509)-1.9728
\in
[0.0014225160327861355,\ 0.0014225160329366398].
}
\tag{1}
\]

The frozen G898 two-Buchstab rectangle contributes, at this `a`,

\[
\boxed{
E_{898}(1.7509)
\in
[8.040743954197207\times10^{-7},\
 8.040743954197209\times10^{-7}].
}
\tag{2}
\]

Hence **using G898 alone** the remaining coefficient deficit is

\[
\boxed{
D_{898}(1.7509)
\in
[0.0014217119583907158,\ 0.0014217119585412201].
}
\tag{3}
\]

G901 is not frozen and has not yet received its independent hostile duplicate G958.  It therefore cannot be silently promoted to a theorem premise.  Nevertheless its persisted `8 x 8` rational two-Buchstab core was rerun independently in G965, and the exact support/disjointness checks pass.  The certified retained saving is

\[
E_{901,\mathrm{core}}
\in
[9.791259210970012\times10^{-6},\
 9.792008482964377\times10^{-6}].
\tag{4}
\]

The G898 rectangle has first-Buchstab exponent

\[
\frac{393}{2000}\le s\le\frac{79}{400},
\]

whereas the G901 retained core has

\[
\frac19\le s\le\frac{147}{1280}.
\]

Since

\[
\frac{147}{1280}<\frac{393}{2000},
\]

the retained corrections are physically disjoint in the first exposed Buchstab prime and may be added without double counting.  On the **G898 + rerun-G901-core ledger**, the remaining deficit is

\[
\boxed{
D_{965}
\in
[0.0014119199499077514,\ 0.0014119206993302501].
}
\tag{5}
\]

Therefore a new source-legal, sign-safe main-order correction of global coefficient

\[
\boxed{\mathcal E_{\rm new}>0.001411920699330251}
\tag{6}
\]

is a clean sufficient theorem target for `a=1.7509` **after** the G898 rectangle and the explicitly rerun G901 core.  If one refuses the still-unpromoted G901 core and uses only the frozen G898 child, the corresponding clean target is

\[
\boxed{\mathcal E_{\rm new}>0.001421711958541221.}
\tag{7}
\]

These are coefficient targets, not claims that such a correction is available.

The narrowest newly exposed physical population when one lowers the exponent from G901's explicit point

\[
a_{\rm ref}=1.7510548
\]

to `1.7509` is the once-counted bad-semiprime ratio collar

\[
\boxed{q^{0.7509}<r\le q^{0.7510548}.}
\tag{8}
\]

Equivalently, with `L=\log q/\log(rq)` in the repaired coefficient coordinate,

\[
\boxed{
\frac{2500000}{4377637}<L\le\frac{10000}{17509}
}
\tag{9}
\]

or numerically

\[
0.5710843544131229<L\le0.5711348449368896.
\]

This is the **minimal new ratio branch** created by changing the exponent.  However, a successful correction is not logically required to be supported only on this collar: a new negative row elsewhere on the already once-counted bad-semiprime branch may compensate globally.  If one insists on a collar-only repair, the current ledger shows that more than `99.897%` of the collar's main coefficient must be removed, making that localization extremely demanding.

Goldbach remains OPEN.

---

## 1. Provenance and status firewall

The following inputs were read directly and hashed before the computation.

- `tasks/G965.md` — SHA-256 `6872b6877e4f5bf3b4c17e305d829ac779af16cda5ee279bd6157c3488660ddf`.
- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- frozen G856 `RESULT.md` — SHA-256 `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`.
- G856 `verify_full.py` — SHA-256 `c34438930eb305c350d21791a92aa46aaf48511d206e7b4ab81d11007a9a866f`.
- frozen G898 `RESULT.md` — SHA-256 `546fbf0a2df6a923f5fe2b15730cb07b28fab182964ea2b38229c25f2d1d87d0`.
- G898 `CHECKER.py` — SHA-256 `a68458c556694ac64e642505cfbf2c63494e584ac82a9f75f3302d33fd1b19cf`.
- current G901 `RESULT.md` — SHA-256 at the G965 dependency gate `3226480e5412589ee2bb5623fed8d0f000991e19207ad97185e66d3dc5403264`.
- G901 `cert_u5_rect.py` — SHA-256 `ee4c53563b4fe79b54ca3ed7402c8678c6fbe07e8f9b1883a17500d97f699951`.
- G901 `polytope_check.py` — SHA-256 `52778aeaaebb60b57bc217a1f70121bf84c1c8a037642c7d113634c34cf45ee2`.
- Runbo Li published PDF — SHA-256 `bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.
- local primary Lichtman source `primesAPGold2.tex` — SHA-256 `8567ad5b272d8e2fbad07db6bccacd6629905f3934d3a5ac03c39fb61abf270e`.

At the dependency gate, `outputs/G958` through `outputs/G964` relevant to the new two-Buchstab audit/optimization batch were absent.  In particular, G965 does **not** pretend that G901 has already passed G958 or G960.

Claim statuses used below:

- **project_verified input:** frozen repaired G856 fixed-`N` coefficient architecture;
- **frozen candidate improvement:** G898 two-exposed-prime rectangle, whose exact checker is rerun here but whose own RESULT requests an independent duplicate before parent theorem promotion;
- **unfinished candidate input, rechecked arithmetically:** G901 explicit rational core;
- **literature:** Runbo Li's published `1.9728` fixed-target lower theorem and Lichtman's distribution interfaces;
- **finite_verified in G965:** all interval values and exact rational geometry produced by `outputs/G965/checker.py`;
- **open:** any new correction large enough to satisfy (6) or (7), and binary Goldbach.

A current source-status check on 2026-09-01 still finds Lichtman's arXiv record `2309.08522` active and Runbo Li's 2026 *Mathematical Reports* article published under DOI `10.59277/mrar.2026.28.78.1.2.39`; no correction/withdrawal affecting the interfaces used here was surfaced.  The local primary source was also read directly: Lichtman's convolution proposition states the three-factor modulus inequalities at TeX lines 1176--1194, and his piecewise factorization level is defined at lines 1353--1394.

---

## 2. Fixed-`N` repaired coefficient at `a=1.7509`

For the bad-semiprime branch write

\[
\tau(a)=\frac{a-1}{a},
\qquad L=1-\rho.
\]

The frozen G856 coefficient is

\[
K_{856}(a)
=
\int_{\tau(a)}^{1/2}
\frac{4/(1-\rho)-\Delta(1-\rho)}{\rho(1-\rho)}\,d\rho,
\tag{10}
\]

with the full repaired transfer support

\[
\frac{21}{50}<\rho<\frac12,
\qquad
\frac12<L<\frac{29}{50}.
\]

Equivalently,

\[
K_{856}(a)=4(2-a-\log(a-1))-E(a),
\tag{11}
\]

where the six one-dimensional reversed integrals in G856 give a rigorous interval evaluation.

At

\[
a=\frac{17509}{10000},
\]

`checker.py` reruns that interval formula with 256 Simpson panels per smooth piece and obtains (1).  This is substantially sharper than the older root-bracket-only bound used in G900:

\[
K_{856}(1.7509)-1.9728
<0.00145314860077241.
\]

The direct replay shows the true repaired-coefficient deficit is about `1.4225160e-3` before the two-Buchstab gains retained here.

The calculation is for one fixed adversarial sufficiently large even `N`.  No averaging over `N` is introduced.

---

## 3. G898 contribution at the target point

G898 uses the physically ordered second-Buchstab rectangle

\[
\mathcal R_{898}:
\quad
\frac{393}{2000}\le s\le\frac{79}{400},
\qquad
\frac{389}{2000}\le t\le\frac{39}{200}.
\tag{12}
\]

Its certified local constant is

\[
C_2
\in
[2.80671097259801270966\times10^{-6},
 2.80671097259801298363\times10^{-6}].
\tag{13}
\]

The global saving at exponent `a` is

\[
E_{898}(a)=C_2[-\log(a-1)].
\tag{14}
\]

At `a=1.7509`, the outer weight is

\[
-\log(a-1)
=0.28648279187629883027\ldots,
\]

and (14) gives (2).  Subtracting only this frozen-child contribution from (1) gives (3).

The sign chronology is the same as in G898: the first Buchstab layer is a positive physical layer globally subtracted from the bad-semiprime upper bound; after a second Buchstab opening its positive second-prime terms are upper bounded before subtraction.  The improved upper transfer therefore enlarges the lower bound for the first layer and lowers the final bad count.  No sign is recovered after an absolute discrepancy norm.

---

## 4. What may safely be imported from G901

G901's source-level claim is stronger than G898 and is not frozen.  G965 therefore does not import its final Proposition `(1+1.7510548)` as a theorem.

What G965 does use as a **reproducible candidate coefficient module** is its explicit retained rational core.  The underlying safe triangle is

\[
\mathcal T:
\quad
\frac19\le s\le s_*:=\frac{147}{1280},
\qquad
\frac{1-s}{11}\le v\le\frac{25}{128}-s.
\tag{15}
\]

On this triangle the two relevant anatomy levels are on the first branch,

\[
\vartheta(s)=\frac{1+s}{2},
\qquad
\vartheta(s+v)=\frac{1+s+v}{2},
\]

and the upper linear-sieve parameters obey

\[
4<u_0<u_1\le5.
\]

The persisted interval code certifies an `8 x 8` rational rectangle core with area

\[
\frac{168259}{31142707200}
\]

and saving (4).  G965 reran both `polytope_check.py` and `cert_u5_rect.py`; the exact support checks and interval certificate pass in the local Anaconda environment containing `sympy` and `mpmath`.

At `a=1.7509`,

\[
\frac2a-1=\frac{2491}{17509}=0.1422696898\ldots>s_*,
\]

so the same G901 retained core is fully available and its outer `L` integral has already saturated at `(1+s)/2`; the certified saving does not shrink when moving from `1.7510548` to `1.7509`.

Most importantly for addition with G898,

\[
s_* = \frac{147}{1280}=0.11484375
<
\frac{393}{2000}=0.1965.
\tag{16}
\]

Thus the retained G901 and G898 modules are disjoint in the first physical Buchstab prime exponent.  Their savings may be added without assigning one physical packet two negative corrections.

Subtracting both gives (5).

This numerical/source check is **not** a substitute for the dedicated hostile G958 audit.  Until that task returns PASS, equation (5) is best interpreted as the sharpest current source-conditional theorem target, while (3) is the safer G898-only target.

---

## 5. The exact new ratio collar created by `a=1.7509`

The restricted representation asks for

\[
r\le q^{a-1}.
\]

G901's explicit reference point is

\[
a_{\rm ref}=1.7510548=\frac{4377637}{2500000}.
\]

Lowering to `a=1.7509` does not change the prime branch or the semiprimes already good at the smaller exponent.  It only reclassifies as bad the once-oriented semiprimes satisfying

\[
q^{0.7509}<r\le q^{0.7510548},
\]

which is (8).

In the coefficient coordinate `L`, the upper endpoint is `1/a`, so the newly added interval is exactly

\[
\mathcal C_{965}
=
\left(
\frac1{1.7510548},
\frac1{1.7509}
\right]
=
\left(
\frac{2500000}{4377637},
\frac{10000}{17509}
\right].
\tag{17}
\]

This is the narrowest **newly exposed physical ratio branch**.  It remains inside the repaired transfer range because

\[
\frac{10000}{17509}<\frac{29}{50}.
\]

The outer coefficient measure of the collar is

\[
J_{\rm collar}
=
\int_{1/a_{\rm ref}}^{1/a}
\frac{dL}{L(1-L)}
\]

and the interval computation gives

\[
J_{\rm collar}
=
0.0002061313703290176632\ldots.
\tag{18}
\]

G901's retained core does not touch this collar.  Indeed its largest outer `L` is

\[
L_{901,\max}
=\frac{1+s_*}{2}
=\frac{1427}{2560}
=0.557421875,
\]

whereas the collar starts at

\[
\frac{2500000}{4377637}=0.5710843544\ldots.
\tag{19}
\]

Within the collar, the first-Buchstab lower wall is

\[
\sigma(L)=2L-1,
\]

and at the target endpoint

\[
\sigma(1/a)=\frac{2491}{17509}=0.1422696898\ldots.
\]

Thus the physical first-prime band relevant to a collar-specific correction is

\[
\boxed{
2L-1<s<\frac{19}{96},
\qquad L\in\mathcal C_{965}.
}
\tag{20}
\]

G898's rectangle lies near the top of this band and is available there, but its contribution on such a narrow `L` interval is tiny.

---

## 6. How much of the collar would have to be removed?

Because the G901 retained saving is already saturated before the collar begins, it cancels when comparing the two exponents `1.7510548` and `1.7509`.  G898 contributes a small collar saving

\[
E_{898,\rm collar}
\in
[5.785511788991183\times10^{-10},
 5.785511788991184\times10^{-10}].
\tag{21}
\]

After that subtraction, the current union ledger assigns the new collar the coefficient increment

\[
\boxed{
I_{\rm collar}
\in
[0.0014133755361576153,\ 0.0014133755364602073].
}
\tag{22}
\]

Compare this with the total remaining deficit (5).  If a future theorem were required to get **all** of its new gain solely from `\mathcal C_{965}`, it would have to save the fraction

\[
\frac{D_{965}}{I_{\rm collar}}
\in
[0.9989701346068990,\ 0.9989706650567051].
\tag{23}
\]

So a collar-only correction must delete more than

\[
\boxed{99.8970\%}
\]

of the current collar main coefficient.

This is an obstruction to the naive slogan "the exponent moved only by `1.548e-4`, so a tiny local patch should suffice."  The collar is tiny in width, but almost its whole bad-semiprime main mass must be removed if no gain is borrowed from the pre-existing bad branch.

It does **not** prove that a successful theorem must literally be collar-supported.  Global coefficient bookkeeping allows a new sign-safe correction on any still-visible once-counted bad-semiprime packets.

---

## 7. Minimal generic successor inequalities

There are three useful ways to state the next target.

### 7.1 Global coefficient theorem

On the G898 + rerun-G901-core ledger, prove a source-legal correction `\mathcal E_new` to the bad-semiprime upper coefficient such that

\[
\mathcal E_{\rm new}>0.001411920699330251.
\tag{24}
\]

Then the resulting bad coefficient is strictly less than `1.9728`, so after the already-repaired fixed-`N` endgame one obtains Proposition `(1+1.7509)`, conditional on promotion of the imported two-Buchstab interfaces.

### 7.2 Constant local reduction across the whole bad `L` interval

Suppose a new physical inequality lowers the local bad coefficient by at least a constant `\delta` for every

\[
\frac12\le L\le\frac1{1.7509},
\]

without altering one-count or the existing signed corrections.  Since

\[
\int_{1/2}^{1/a}\frac{dL}{L(1-L)}=-\log(a-1),
\]

the checker gives the sufficient target

\[
\boxed{\delta>0.004928465999941.}
\tag{25}
\]

This is much more plausible in scale than a collar-only deletion because it spreads the required saving across the entire already-legal bad-semiprime band.

### 7.3 Constant local reduction supported only on the new collar

If the correction is forced to vanish outside `\mathcal C_{965}`, the corresponding constant local reduction must satisfy

\[
\boxed{\delta_{\rm collar}>6.849615840018.}
\tag{26}
\]

This simply restates the near-total deletion requirement (23) in local-coefficient units.

The natural theorem-search conclusion is therefore:

> **Do not optimize only the geometrically new collar unless the method nearly annihilates it.  A weaker but broader sign-legal second/third-Buchstab, switching, or reverse-sequence correction across the already legal bad-semiprime branch is quantitatively more realistic.**

Any such theorem must be formed before positivity/norms erase the sign and must preserve the unique orientation `r<=q` and the first/second Buchstab ordering.

---

## 8. Fixed-target sign and one-count ledger

The coefficient analysis never changes the physical chronology.

1. `N` is fixed and adversarial throughout.
2. Each bad semiprime is oriented once as `r<=q`.
3. The G856 correction enlarges a lower bound for a positive first Buchstab layer that is subtracted from the terminal upper count.
4. In G898/G901-type second openings, positive second-prime descendants are upper bounded before their subtraction inside the first-layer lower bound.
5. The G898 and retained G901 corrections are disjoint in first-prime `s`, so their global gains are additive with no double subtraction.
6. No Möbius, kappa, root-number, or dispersion sign is reused after an absolute value or positive norm.
7. The new ratio collar (17) consists only of semiprimes whose status changes when `a` is lowered; prime representations and already-good semiprimes are untouched.

Thus equations (3), (5), and (22) are coefficient bookkeeping on the true fixed-target physical branches rather than a target-averaged surrogate.

---

## 9. Diagnostics

`outputs/G965/checker.py` is the persisted diagnostic.  It imports the existing interval routines without modifying their files and reruns:

- G856's six-integral coefficient at `a=1.7509` and `a=1.7510548`;
- G898's certified constant `C2` and its target/collar contributions;
- G901's retained `8 x 8` interval core;
- exact rational disjointness of the G898/G901 first-prime supports;
- exact new-collar endpoints;
- G901 nonintersection with the collar;
- the target first-Buchstab lower wall;
- the residual deficits and collar-only saving fraction.

The final run prints

`ALL_G965_CHECKS_PASSED`.

The interval computations require `sympy` and `mpmath`; the local hardened default Python lacks those packages, so the persisted checker is run with the existing local Anaconda Python.  No packages were installed and no predecessor artifact was modified.

---

## 10. Claim-status ledger and conclusion

- **proved from frozen project input + interval replay:** equation (1), the repaired G856 deficit at `a=1.7509`.
- **finite_verified / frozen-child arithmetic:** equations (2)--(3), G898 saving and G898-only residual.
- **finite_verified arithmetic, source-promotion pending:** equation (4), the rerun G901 retained core.
- **proved exact geometry:** G898/G901 retained supports are disjoint in first-Buchstab `s`; the ratio collar is exactly (17); G901's retained core does not reach it.
- **finite_verified, conditional on adding the source-legal G901 core:** equations (5)--(6), the sharpest current two-Buchstab ledger target.
- **proved coefficient consequence:** a collar-only correction must remove more than `99.8970%` of the current collar coefficient on that ledger.
- **open:** a new physical inequality achieving (24), (25), or an equivalent global saving; promotion of G901 pending hostile/end-to-end audit; binary Goldbach.

The central quantitative answer is therefore

\[
\boxed{
\mathcal E_{\rm new}>1.411920699330251\times10^{-3}
}
\]

on the disjoint G898 + rerun-G901-core ledger, with the conservative G898-only target

\[
\boxed{
\mathcal E_{\rm new}>1.421711958541221\times10^{-3}.
}
\]

The narrowest newly exposed physical branch is

\[
\boxed{q^{0.7509}<r\le q^{0.7510548}},
\]

but concentrating the entire correction there requires near-total collar deletion.  The stronger strategic target is a broad, sign-legal main-order improvement on the already once-counted bad-semiprime branch.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
