# G824 RESULT — Bettin–Chandee/Wright attack on the joint M2 `h × p1 × p2` reciprocal phase

Date: 2026-09-01
Logical session: `s_b5baed1d4ffcd4cf1882a326`

## Verdict

\[
\boxed{\textbf{PARTIAL POSITIVE: THE EXACT JOINT PHASE HAS A LITERAL BETTIN--CHANDEE INSERTION}}
\]

and this insertion gives a stronger BC-only shell deletion than the headline-theorem calculation recorded in frozen G823.  However,

\[
\boxed{\textbf{THE TOP }E\asymp1\textbf{ COLLAR REMAINS POWER-SUPERCRITICAL.}}
\]

Let

\[
Q=N_0^{1/2},\qquad H=Q^\eta,\qquad P=Q^\beta,
\qquad \beta=\frac{1+\eta}{2},
\qquad \frac17<\eta<\frac16,
\qquad P^2=QH,
\tag{824.1}
\]

where `N_0` is the fixed adversarial even Goldbach target.  On the hostile-certified near-primitive M2 family write

\[
q=rs,\qquad s\le (\log N_0)^B,\qquad r=de,
\tag{824.2}
\]

and put

\[
E=Q^\rho\asymp e.
\tag{824.3}
\]

Starting from G794's exact coherent contraction, every divisor term has phase

\[
e_d\!\left(\overline e\,N_0h\,\overline{s p_1p_2}\right).
\tag{824.4}
\]

Because `(e,d)=1`, this is exactly

\[
\boxed{
e_d\!\left(N_0h\,\overline{e s p_1p_2}\right).
}
\tag{824.5}
\]

Thus, without freezing `h`, the literal Bettin--Chandee variables are

\[
\boxed{
a=h,\qquad m=e s p_1p_2,\qquad n=d,\qquad \vartheta=N_0.
}
\tag{824.6}
\]

No reciprocity heuristic is needed for this map.

The physical coefficient `1/phi(e)` must be grouped into the `m`-coefficient before taking its `L^2` norm.  After this family restoration, the relevant norms are, up to fixed logarithms and `Q^{o(1)}`,

\[
\|\alpha\|\ll P E^{-1/2},\qquad
\|\beta\|\ll (Q/E)^{1/2},\qquad
\|\nu\|\ll H^{1/2},
\tag{824.7}
\]

so

\[
\boxed{
\|\alpha\|\|\beta\|\|\nu\|
\ll QH E^{-1}Q^{o(1)}.
}
\tag{824.8}
\]

The theorem lengths satisfy

\[
A=H,\qquad M\asymp EQH,\qquad N\asymp Q/E,
\qquad MN\asymp Q^2H,
\tag{824.9}
\]

and therefore

\[
\frac{|\vartheta|A}{MN}\asymp1.
\tag{824.10}
\]

The small lift `s` cancels from the power-scale product `MN`; all its exact masks and coefficients cost only the already-certified fixed logarithmic budget.

The key source-level optimization is that one should **not** immediately replace the Bettin--Chandee proof by its final symmetric headline theorem.  In the case `M>=N`, which is automatic here because

\[
\frac MN\asymp E^2H>1,
\tag{824.11}
\]

the primary Bettin--Chandee proof first proves the sharper bound

\[
\begin{aligned}
\mathcal B(M,N,A)
\ll{}&
\|\alpha\|\|\beta\|\|\nu\|(MN)^\varepsilon
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/4}\\
&\times\Big(
A^{1/2}M^{1/2}N^{3/8}
+A^{1/2}N^{7/8}
+A^{1/5}M^{3/5}N^{7/20}
+A^{7/20}M^{3/10}N^{13/20}
\Big).
\end{aligned}
\tag{824.12}
\]

Their published headline theorem later enlarges the third term from `A^(1/5)` to the symmetric `(AMN)^(7/20)(M+N)^(1/4)` form.  For the present asymmetric physical geometry that simplification loses a real power of `H`.

After the physical `H^{-1}` Route125 normalization, (824.12) yields on the dyadic `E` shell

\[
\boxed{
|\mathcal B_E|
\ll
Q^2Q^{o(1)}L^{O(1)}
\left(
Q^{-1/8}HE^{-7/8}
+Q^{-1/8}H^{1/2}E^{-15/8}
+Q^{-1/20}H^{4/5}E^{-3/4}
+Q^{-1/20}H^{13/20}E^{-27/20}
\right).
}
\tag{824.13}
\]

Writing `E=Q^rho`, the four excess exponents over the M2 critical scale `Q^2` are

\[
\begin{aligned}
\Delta_1&=-\frac18+\eta-\frac78\rho,\\
\Delta_2&=-\frac18+\frac12\eta-\frac{15}{8}\rho,\\
\Delta_3&=-\frac1{20}+\frac45\eta-\frac34\rho,\\
\Delta_4&=-\frac1{20}+\frac{13}{20}\eta-\frac{27}{20}\rho.
\end{aligned}
\tag{824.14}
\]

On the whole maintained M2 strip and for `rho>=0`, `Delta_3` is strictly the largest branch.  Hence every compact shell satisfying

\[
\boxed{
\rho>\rho_{BC}(\eta):=\frac{16\eta-1}{15}
}
\tag{824.15}
\]

is power-saving.  At the two M2 edges this threshold is

\[
\boxed{
\rho_{BC}(1/7)=\frac3{35},
\qquad
\rho_{BC}(1/6)=\frac19.
}
\tag{824.16}
\]

Equivalently, the sharpened BC proof deletes every compact shell

\[
E\ge Q^{(16\eta-1)/15+\kappa}
\qquad(\kappa>0\text{ fixed}).
\tag{824.17}
\]

This improves the BC-only headline-theorem threshold recorded in frozen G823,

\[
\rho_{BC,\mathrm{headline}}(\eta)=\frac{19\eta-1}{15},
\tag{824.18}
\]

whose endpoint values are `4/35` and `13/90`.

The improvement is genuine but does not close the hard top collar.  At `E=1`, the binding branch is

\[
\boxed{
Q^{-1/20}H^{4/5}
=Q^{\frac45\eta-\frac1{20}}.
}
\tag{824.19}
\]

Thus the restored top-shell bound is still larger than critical by

\[
\boxed{
Q^{\Delta_{BC}^{\rm top}},
\qquad
\Delta_{BC}^{\rm top}
=\frac45\eta-\frac1{20}>0.
}
\tag{824.20}
\]

Across the maintained strip this excess runs from

\[
\boxed{
\frac9{140}
\quad\text{to}\quad
\frac1{12}.
}
\tag{824.21}
\]

So the joint theorem really recovers a large portion of G794's missing literal `H` restoration.  Relative to the pointwise architecture, whose excess is `Q^eta` up to the tiny Korolev--Changa local power, the joint BC attack recovers

\[
\boxed{
\eta-\Delta_{BC}^{\rm top}
=\frac\eta5+\frac1{20},
}
\tag{824.22}
\]

namely `11/140` at the lower edge and `1/12` at the upper edge.  But the surviving factor (824.20) is a fixed power, so no fixed logarithmic improvement can finish it.

Frozen G823 subsequently supplies a stronger *shell frontier* by Bourgain--Garaev: its restored excess is

\[
\Delta_{BG}(\eta,\rho)=\frac{\eta-3\rho}{2}
\tag{824.23}
\]

and it deletes the larger range `rho>eta/3`.  Therefore G824 does **not** supersede G823's overall divisor frontier.  It does, however, sharpen the innermost deficit.  Comparing (824.14) and (824.23), the BC branch is better exactly when

\[
\boxed{
\rho<\rho_\times(\eta):=\frac1{15}-\frac{2\eta}{5}.
}
\tag{824.24}
\]

At `eta=1/7`, this is `rho<1/105`; at `eta=1/6` it shrinks to zero.  In particular, on the literal top shell `E=1`, BC is strictly better than Bourgain--Garaev for every strict `eta<1/6`, and ties it at the upper endpoint.  The best currently certified top-collar excess after combining frozen G823 with G824 is therefore

\[
\boxed{
\min\left\{
\frac{\eta-3\rho}{2},
-\frac1{20}+\frac45\eta-\frac34\rho
\right\}.
}
\tag{824.25}
\]

Wright I and Wright II do not remove this remaining power.

For Wright I, a literal use of the fixed denominator factor requires a factorization

\[
d=Rn
\tag{824.26}
\]

with one **fixed integer** `R` during a theorem call.  On one fixed `R=Q^sigma` cell the theorem-facing lengths are

\[
M\asymp EQH,\qquad N\asymp Q/(ER),\qquad A=H,
\tag{824.27}
\]

and its hypothesis `M << N^2` already imposes

\[
E^3R^2H\ll Q.
\tag{824.28}
\]

More importantly, the physical conductor family has no common power-sized denominator factor.  On the prime-conductor part of the literal top shell `e=1`, one has `d=r` prime, so the only factor choices are `R=1` or `R=d`; the latter gives `n=1` and violates (824.28).  Thus any theorem uniform on the entire top family must include the `R=1` slice.

Even on composite slices, freezing a power-sized `R` and then restoring a dyadic family of possible fixed factors by the legal triangle inequality costs `Q^sigma`.  Using the conservative printed Wright-I theorem statement, the five restored relative exponents are

\[
\begin{aligned}
W_1&=-\frac18+\eta-\frac78\rho+\frac38\sigma,\\
W_2&=-\frac18+\frac34\eta-\frac{11}{8}\rho+\frac14\sigma,\\
W_3&=-\frac1{20}+\frac{21}{20}\eta-\frac34\rho+\frac14\sigma,\\
W_4&=-\frac1{20}+\frac{13}{20}\eta-\frac{27}{20}\rho+\frac1{10}\sigma,\\
W_5&=-\frac18+\frac12\eta-\frac{15}{8}\rho-\frac18\sigma.
\end{aligned}
\tag{824.29}
\]

The potentially dominant branches `W1`--`W4` get **worse**, not better, as the varying `R` family is legally restored.

There is also a source-text discrepancy in Wright I: the displayed theorem statement has `A^{-1/20}` in its third bracket, while the later proof line derives the stronger `A^{-3/10}`.  G824 does not use the stronger line positively.  Even granting it optimistically for a no-go comparison only lowers the `R=1` third branch to the same top obstruction (824.19); positive `R` restoration still cannot close the family.  Hence the negative Wright conclusion is robust to this discrepancy.

Wright II, arXiv:2608.27732v1 (27 August 2026), was also checked directly from the current primary HTML.  Its Theorem 2.1 improves Bettin--Chandee when **both** theorem-facing `m` and `n` supports lie in intervals (or consecutive congruence-class segments) shorter than their dyadic scales by a fixed factor `X^{-theta}`.  In the favorable proof-level branch it inserts the structural gain

\[
X^{-2\theta/5}.
\tag{824.30}
\]

The physical G824 `m`- and `d`-families are full dyadic families; there is no inherited fixed-power subdyadic support restriction.  Artificially partitioning both full dyadic ranges into `X^theta` cells each creates `X^{2\theta}` cell pairs.  Equivalently, summing the cellwise `L^2` norms by Cauchy costs `X^theta`.  Thus the structural gain (824.30) restores globally as

\[
X^{-2\theta/5}\cdot X^\theta
=
\boxed{X^{3\theta/5}},
\tag{824.31}
\]

a loss, not a saving.  The paper itself notes that a *single* 1-bounded subdyadic cell can gain `X^{-7theta/5}` relative to a full dyadic cell; restoring the `X^{2theta}` artificial partition gives the same net `X^{3theta/5}` loss.  Wright II is powerful when subdyadic localization is already supplied by the arithmetic geometry, as in its Fouvry--Radziwill application, but the exact G824 packet does not contain such localization.

Accordingly the safe promotion is:

\[
\boxed{
\begin{array}{l}
\text{exact joint BC variable map: PASS},\\
\text{physical coefficient/family restoration: PASS},\\
\text{sharper BC proof-level deletion }\rho>(16\eta-1)/15: \text{PASS},\\
\text{BC whole top collar: FAIL by fixed power }Q^{4\eta/5-1/20},\\
\text{Wright-I fixed-factor repair: NO},\\
\text{Wright-II artificial subdyadic repair: NO},\\
\text{overall G823 divisor frontier: unchanged},\\
\text{innermost certified deficit: slightly sharpened by G824}.
\end{array}
}
\tag{824.32}
\]

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Exact phase and one-count chronology

G794 gives, after the coherent primitive-character contraction and before positive `h` restoration,

\[
\mathcal K_r(u)
=
\mu(r)\sum_{d\mid r}\frac1{\phi(r/d)}
 e_d\!\left(\overline{r/d}\,\bar u\right),
\tag{824.33}
\]

with

\[
u=s p_1p_2\overline{N_0h}\pmod r.
\]

Put `e=r/d`.  Then

\[
\bar u=N_0h\overline{s p_1p_2}\pmod d
\]

and hence (824.4)--(824.5) follow.  This algebra uses no positivity and no target average.

The first physical prime and second physical prime each occur exactly once.  Grouping `e s p_1p_2` into the BC variable `m` does not introduce a new arithmetic copy: it is only a change of theorem-facing coordinates.  Ordered prime-pair multiplicity is bounded, and any residual factorization multiplicity is divisor-bounded and therefore `Q^{o(1)}` in the `L^2` norm.

The exact `(h,s)=1` mask is retained by setting the arbitrary `h` coefficient to zero off the legal support.  The theorem accepts arbitrary coefficient arrays.  Likewise inherited unit masks merely delete illegal prime/conductor states.

The physical Möbius/`kappa`/root-number chronology is preserved until the BC absolute estimate is taken.  None of those signs is reused after that positive norm.

---

## 2. Physical coefficient norm and family count

Fix the subpower lift `s` and one dyadic complementary shell `e~E`.  The exact coherent divisor coefficient is `1/phi(e)`.  Define the theorem-facing `m` coefficient by summing all legal representations

\[
m=e s p_1p_2
\]

with their physical prime weights, smooth tensor factor and `1/(phi(s)phi(e))` coefficient.

On power scale, `1/phi(e)=E^{-1}Q^{o(1)}`.  There are `E` possible `e` values and `P^2` ordered prime states, with divisor-bounded representation multiplicity.  Therefore

\[
\|\alpha\|^2
\ll
E\,P^2\,E^{-2}Q^{o(1)}
=
P^2E^{-1}Q^{o(1)},
\tag{824.34}
\]

which proves the first estimate in (824.7).

The corresponding `d` range has length

\[
D\asymp \frac{Q}{sE}=\frac QE Q^{o(1)},
\]

so its arbitrary signed coefficient has

\[
\|\beta\|\ll D^{1/2}Q^{o(1)}.
\tag{824.35}
\]

Finally the legal `h` coefficient has support length `H`, hence

\[
\|\nu\|\ll H^{1/2}.
\tag{824.36}
\]

This is the place where an incorrect pointwise restoration would reintroduce the entire `H`; BC instead keeps `h` inside the trilinear norm.

The smooth physical `q`-localizer depends on `q=sde`.  G418's certified tensor/Mellin separation allows its smooth dependence to be written with only fixed logarithmic total norm as products in `se` and `d`; these factors are absorbed into `alpha_m` and `beta_d`.  No power-sized family is omitted.

---

## 3. Primary Bettin--Chandee source audit

Primary source inspected directly:

S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, Adv. Math. 328 (2018), 1234--1262; arXiv:1502.00769.

The cached primary source archive is

`literature/bettin_chandee_1502.00769_source`.

The paper defines

\[
\mathcal B(M,N,A)
=
\sum_{a,m,n\atop(m,n)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{n}\right)
\]

for arbitrary coefficients and nonzero integer `vartheta`.

G824 uses the proof-level `M>=N` estimate (824.12), read directly from the primary TeX near the end of the proof of the main theorem.  It is stronger on the present geometry than the subsequently symmetrized headline statement.  The source has no fixed-target averaging requirement; `vartheta=N_0` is one fixed integer, and the explicit phase-size factor is harmless because of (824.10).

No withdrawal or correction affecting the used published 2018 result was found in the current source audit.

---

## 4. Why the direct map is essentially the unique separable BC map

Several tempting permutations were checked.

1. **Split off `p2` from `m`.**  Writing `m=e s p1` would leave the numerator multiplier `h\bar p_2 mod d`.  This depends jointly on `p2` and the running modulus `d`, so it is not an independent short `a`-sequence accepted by BC.
2. **Leave `e` out of `m`.**  Then the multiplier `\bar e mod d` remains in the numerator and couples the shell quotient to the modulus.  Again the theorem coefficients are not separated.
3. **Reciprocity-swap `m` and `d`.**  Bezout reciprocity creates an additional smooth phase `N_0h/(md)`.  BC itself uses exactly this reciprocity to treat the opposite length ordering.  It does not give a stronger source branch than using the direct `M>=N` proof-level inequality before the final symmetrization.
4. **Freeze `p2` and apply a one-prime theorem.**  This returns to the G790 architecture and therefore forfeits the material `h` coherence that G794 proved must be retained.

Thus (824.6) is the natural exact map that simultaneously keeps `h,p1,p2` coherent and preserves independent theorem coefficients.

---

## 5. Wright I fixed-factor audit

Current primary source checked:

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2, revised 7 August 2026.

The local current TeX is

`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`.

Its fixed-factor theorem controls

\[
\mathcal B(M,N,A;R)
=
\sum\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{nR}\right),
\]

where `R` is fixed during the theorem call and `M<<N^2`.

A literal G824 insertion therefore requires `d=Rn`; the factor cannot be invented from the small inducing lift `s`, because the G824 denominator is `d`, not `sd`.

The printed theorem/proof discrepancy in the third `A` exponent was recorded rather than silently resolved.  The no-go conclusion survives even under the stronger proof-line version, so G824 does not depend on choosing which line is typographically intended.

---

## 6. Wright II subdyadic audit

Current primary source checked live on 2026-09-01:

Thomas Wright, *Trilinear Kloosterman fractions II: subdyadic intervals and nearly balanced convolutions*, arXiv:2608.27732v1, submitted 27 August 2026.

Theorem 2.1 assumes both theorem-facing `m` and `n` sets are intervals or consecutive congruence-class segments of cardinalities

\[
|\mathcal M|\ll MX^{-\theta},
\qquad
|\mathcal N|\ll NX^{-\theta}.
\tag{824.37}
\]

Its proof-level `M>=N` bound includes the sharpened branch

\[
A^{1/5}M^{3/5}N^{7/20}X^{-2\theta/5}.
\tag{824.38}
\]

This is a genuine new theorem.  But the G824 physical `m` and `d` supports have full dyadic width.  Creating (824.37) artificially requires restoring the full cell family, giving (824.31).  Hence Wright II supplies no source-legal power gain for this packet without a new arithmetic localization that is already subdyadic before theorem application.

---

## 7. Comparison with frozen G823

G823 was frozen/hash-valid before this final comparison; its RESULT SHA-256 is

`54d0ae18ebc6740cec9f39793f431555cf5fca57695097827516cd1c4612b9c5`.

G823's published Bourgain--Garaev insertion deletes every compact shell

\[
\rho>\eta/3.
\]

Since

\[
\frac\eta3
<
\frac{16\eta-1}{15}
\qquad\text{throughout }1/7<\eta<1/6,
\]

G823 remains stronger for the **width of the deleted divisor family**.

G824's contribution relative to that frozen frontier is different: its proof-level BC estimate lowers the residual exponent on the innermost collar according to (824.25).  This may matter to a successor theorem because the top-shell missing power is slightly smaller than the Bourgain--Garaev-only ledger at the lower M2 edge.

---

## 8. Diagnostic checker

`outputs/G824/exponent_check.py` uses exact rational arithmetic.  It verifies:

- sharpened BC thresholds `3/35` and `1/9`;
- headline-BC comparison thresholds `4/35` and `13/90`;
- top BC excesses `9/140` and `1/12`;
- recovered `H` exponents `11/140` and `1/12`;
- Bourgain--Garaev/BC crossover `1/105` at `eta=1/7` and `0` at `eta=1/6`;
- corrected Wright-I fixed-factor slopes after legal L1 restoration.

Finite execution of this checker is diagnostic only; the proof consists of the displayed exact substitutions into the primary source inequalities.

---

## 9. Claim ledger

| Claim | G824 status |
|---|---|
| G794 exact coherent divisor phase | frozen input |
| `e_d(inv(e) Nh inv(s p1 p2)) = e_d(Nh inv(e s p1 p2))` | **proved exact identity** |
| literal BC map `a=h,m=e s p1p2,n=d` | **PASS** |
| physical `1/phi(e)` family incorporated before `L2` | **PASS** |
| theorem phase-size factor harmless | **PASS: `|N0|H/(MN)~1`** |
| primary BC proof-level `M>=N` inequality stronger than headline statement here | **PASS / directly read** |
| sharpened BC deletion `rho>(16eta-1)/15` | **NEW PROVED COMPONENT DELETION** |
| endpoint thresholds | **`3/35`, `1/9`** |
| BC closes literal top shell | **NO** |
| BC top residual exponent | **`4eta/5-1/20`, i.e. `9/140` to `1/12`** |
| G824 improves G823 overall shell frontier | **NO; Bourgain--Garaev remains stronger** |
| G824 improves innermost residual deficit | **YES on `rho<1/15-2eta/5`** |
| Wright I fixed factor closes top family | **NO** |
| Wright II artificial subdyadic partition closes top family | **NO** |
| target averaging used | **NO** |
| M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 10. Provenance hashes

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
72c98f5557588662ec0119a69291f554c4b25c8858ac8b54aa74ba8d6eeb8b76  tasks/G824.md
b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45  outputs/G794/RESULT.md
4ee11afaf8e32be75be4e90ef379b7c6d5e5e794e209e9534aae6189651ca252  outputs/G790/RESULT.md
54d0ae18ebc6740cec9f39793f431555cf5fca57695097827516cd1c4612b9c5  outputs/G823/RESULT.md
9cbec6c9b849400b344666cbee62516d2bc7d70f36d5f816c28bc869e61a8a8e  outputs/G491/RESULT.md
2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22  literature/bettin_chandee_1502.00769_source
c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f  literature/wright_2604.25177/b-c_with_fixed_R_4.tex
745043ee66ddea9a611acc16093d82bfff8a99748b2a90dbb1be9baa20de969d  outputs/G824/exponent_check.py
```

Wright II was read from the current primary arXiv HTML for `2608.27732v1`; it was used only for a no-go/interface audit, not as a positive theorem imported into the proved BC component deletion.

---

## Bottom line

The G794 repair target was correct: one must not freeze `h`.  Once `h` is kept with both primes, the exact G790 divisor phase is already a literal Bettin--Chandee trilinear Kloosterman fraction.  Spending that joint oscillation pays a substantial fixed part of the missing `H`, and reading the primary BC proof before its final symmetric simplification improves the BC-only divisor threshold from G823's headline calculation.

But current BC/Wright technology still does not pay the entire material scale on the literal top shell.  The strongest direct BC branch leaves

\[
\boxed{Q^{4\eta/5-1/20}}
\]

above critical.  Combined with G823, the remaining M2 task is still a genuine top-collar joint theorem, now with the best certified shell-by-shell deficit given by (824.25).

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
