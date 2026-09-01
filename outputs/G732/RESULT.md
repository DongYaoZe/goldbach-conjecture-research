# G732 RESULT — H4 matched long third-pole localized contour attack

Date: 2026-09-01
Durable child: `goldbach-g732-260831`
Logical session: `s_f8661777ccebcbd09db24248`

## Verdict

**PARTIAL STRUCTURAL PROGRESS + SOURCE-CERTIFIED NO-GO FOR A UNIFORM THIRD-CONTOUR EXTRACTION. H4 and Goldbach remain OPEN.**

G732 works only on the globally synchronized, label-preserving matched exceptional branch

\[
\xi=\eta=\chi_* ,\qquad r_h^*=q_*/(q_*,c_h)\in\{1,2\},
\]

with the physical long-`V` variable left inside the literal `h,v,τ` localizer. No target averaging is introduced.

The outcome has four parts.

1. **The long third-pole residue template is repaired exactly.** The completed target-coprime `v` series is
   \[
   F_C(s)=\sum_{(v,C)=1}\frac{\mu(v)\chi_*(v)}{v^s}
   =\frac{G_C(s)}{L(s,\chi_*)},
   \qquad
   G_C(s):=\prod_{p\mid C}(1-\chi_*(p)p^{-s})^{-1}.
   \]
   Therefore the third residue is
   \[
   \operatorname*{Res}_{s=\beta_*}F_C(s)
   =\boxed{\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)}}.
   \]
   The schematic G709 triple-residue display omitted the explicit factor `G_C(β_*)`; it is not part of the separate gcd-mask multiplier `Γ_{h,*}`. G732 restores it below.

2. **The target-coprime Euler factor cannot cancel the pole.** Since `χ_*` is real and `0<β_*<1`, every local factor
   \[
   (1-\chi_*(p)p^{-\beta_*})^{-1}>0
   \]
   for `χ_*(p)∈{-1,0,1}`. Hence
   \[
   \boxed{G_C(\beta_*)>0.}
   \]
   The long third direction is genuinely present at the bare arithmetic level.

3. **A new scalar control is available:** the synchronized zero is so much closer to `1` than the Landau--Page cutoff scale that Tao--Teräväinen's primary Siegel-zero argument applies to the same zero after taking cutoff `Q=2T_{N,A}`. Their printed local argument gives
   \[
   \boxed{1/L'(\beta_*,\chi_*)\ll 1.}
   \]
   Thus the obstruction is not an uncontrolled blow-up of the reciprocal derivative. This does not make the residue small and does not control the shifted numerator `L'(β_*-2iτ,χ_*)` by itself.

4. **No source-audited theorem gives the requested fixed-log localized third-contour formula uniformly on the physical long branch.** The decisive obstruction is a quantitative conductor/length mismatch, not merely the word “localized.” If
   \[
   L:=\log N,\qquad \ell:=\log\log N,
   \]
   then the physical H4 ledger gives
   \[
   \boxed{\log V=O_A(\ell^4)}
   \]
   on every `v` block, whereas Route357 has
   \[
   \log T_{N,A}=L^{1/2}+O_A(\ell^4).
   \]
   Any contour shift justified only by the **global synchronized** Landau--Page window has horizontal width at most `O(1/log T_{N,A})`, and therefore
   \[
   \frac{\log V}{\log T_{N,A}}
   \ll_A \frac{\ell^4}{L^{1/2}}\to0.
   \]
   Even granting an ideal fixed-polylog bound for the reciprocal `L`-factor on that contour, the Mellin decay is only
   \[
   V^{-c/\log T_{N,A}}=\exp\!\left(-c\frac{\log V}{\log T_{N,A}}\right)=1-o(1),
   \]
   so it cannot produce even one fixed power of `1/log N`, let alone arbitrary `L^{-A}`.

The correct parent-facing conclusion is therefore

\[
\boxed{
\begin{array}{l}
\text{bare matched third pole: exact and nonzero;}\\
\text{correct residue factor: }G_C(\beta_*)/L'(\beta_*,\chi_*);\\
\text{reciprocal derivative: bounded, }1/L'(\beta_*,\chi_*)\ll1;\\
\text{uniform physical localized third extraction from current sources: NOT CERTIFIED.}
\end{array}}
\]

No matched-long cancellation and no fixed-log bound for the entire aggregate is proved.

---

## 1. Exact matched long object before a third contour

Use the hostile-certified primitive-label interpretation from G716. On a matched physical term the moving character equals the unique synchronized primitive real label `χ_*`, and the exact coherent condition is

\[
\boxed{r_h^*:=\frac{q_*}{(q_*,c_h)}\in\{1,2\}.}
\tag{732.1}
\]

With

\[
u=hv,\qquad g_h=h t_h,\qquad t_h=(B,C/h),
\qquad a_h=B/t_h,\qquad c_h=C/(h t_h),
\]

the physical Möbius signs are already compressed to

\[
\boxed{\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).}
\tag{732.2}
\]

There is no surviving independent `μ(h)` sign to spend later.

After the projector and long-`n` exceptional directions have been legally extracted, the smallest honest current long theorem wall is the localized double-residue plus the explicit long `v` sum. For fixed `(h,v,λ,τ)` it is

\[
\begin{aligned}
\mathfrak D_{h,v,\lambda}^*(\tau)
={}&-\frac{q_*}{\varphi(q_*)}
\sigma(r_h^*)\mu(t_h)(h t_h)^{-i\tau}
\chi_*(-B/t_h)\mu(v)\chi_*(v)\\
&\times
\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)^2}
\Gamma_{h,*}(\beta_*)\\
&\times
\int_{I_{h,v}}
 x^{\beta_*-1}(c_h-a_hvx)^{\beta_*-i\tau-1}
\mathscr W_{\lambda,\tau}(hv,x;h t_h)\,dx.
\end{aligned}
\tag{732.3}
\]

Every factor/product/ratio localizer, endpoint condition, one-count coefficient and material `τ` dependence remains inside `\mathscr W`. G732 never replaces one physical `v` block by a global Euler product.

**Classification:** exact inherited theorem interface, independently checked against frozen G716.

---

## 2. Exact third Dirichlet factor and repaired residue

The long target-sharing split has `(v,C)=1`, so the completed moving coefficient is exactly

\[
\boxed{
F_C(s)
:=\sum_{(v,C)=1}\frac{\mu(v)\chi_*(v)}{v^s}
=\frac{G_C(s)}{L(s,\chi_*)},
\qquad
G_C(s)=\prod_{p\mid C}(1-\chi_*(p)p^{-s})^{-1}.
}
\tag{732.4}
\]

If `L(β_*,χ_*)=0` is simple, then

\[
\boxed{
\operatorname*{Res}_{s=\beta_*}F_C(s)
=\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)}.
}
\tag{732.5}
\]

For every `p|C`, `|χ_*(p)p^{-β_*}|<1`, so each real local factor in `G_C(β_*)` is strictly positive. Therefore

\[
\boxed{G_C(\beta_*)>0.}
\tag{732.6}
\]

This yields an exact correction to the schematic triple template in G709.34. If a source-legal third contour is available, the mandatory residue is

\[
\boxed{
\begin{aligned}
\mathfrak T_{\lambda}^{*,\mathrm{corr}}
={}&-\frac{q_*}{\varphi(q_*)}
\int
\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)^3}
\,G_C(\beta_*)\\
&\times\sum_{h:r_h^*\in\{1,2\}}
\sigma(r_h^*)\mu(t_h)(h t_h)^{-i\tau}
\chi_*(-B/t_h)\Gamma_{h,*}(\beta_*)\\
&\times
\iint_{\text{literal long physical support}}
 v^{\beta_*-1}x^{\beta_*-1}
(c_h-a_hvx)^{\beta_*-i\tau-1}
\mathscr W_{\lambda,\tau}(hv,x;h t_h)
\,dx\,dv\,\frac{d\tau}{2\pi}.
\end{aligned}}
\tag{732.7}
\]

Equation (732.7) is a **mandatory residue formula conditional on the third shift**, not a claimed asymptotic.

The factor `G_C(β_*)` is distinct from `Γ_{h,*}(β_*)`: `Γ_{h,*}` is the label-preserving part of the primitive gcd mask, whereas `G_C` is the Euler correction for the completed condition `(v,C)=1`.

**Classification:** proved exact Dirichlet algebra / residue repair.

---

## 3. No visible arithmetic cancellation of the corrected residue

The repaired factor does not reveal a cancellation mechanism.

- `G_C(β_*)>0` by (732.6).
- The physical `μ(h)` sign is already consumed by (732.2).
- The natural `r=1/r=2` toggle has the inherited local factor
  \[
  1-2^{-s-i\tau},
  \]
  which is nonzero at `s=β_*` for real `τ`.
- G693's exact affine-density compression shows that the apparent `g_h^{-iτ}` phase is not an independent oscillation resource after the physical density is restored.
- Natural shared-prime `h/t_h` transfers preserve the complete bare arithmetic sign rather than reversing it.

Therefore G732 finds no exact cancellation that kills (732.7) before analytic estimation.

**Classification:** exact no-cancellation checks / inherited hostile-certified algebra.

---

## 4. New scalar bound: `1/L'(β_*,χ_*)` is harmless in size

Route357 uses

\[
R=L^{1/5},\qquad
\rho=5/2,\qquad
\kappa=73/20,
\]

and

\[
T_{N,A}=\mathcal Q_NQ_{\partial,A},
\qquad
\log\mathcal Q_N=R^{5/2}+2\log R.
\]

Hence

\[
\log T_{N,A}=L^{1/2}+O_A(\ell^4),
\tag{732.8}
\]

while the inherited exceptional depth is `O(R^{-κ})=O(L^{-73/100})`. Consequently

\[
R^{-\kappa}\log T_{N,A}\to0.
\tag{732.9}
\]

Take `Q=2T_{N,A}`. For sufficiently large `N`, the synchronized zero satisfies the Tao--Teräväinen `Q`-Siegel condition

\[
\beta_*>1-c_0/\log Q,
\qquad q_*<Q.
\]

Their primary Siegel-model proof shows, for such a simple exceptional real zero,

\[
\boxed{\frac1{L'(\beta_*,\chi_*)}\ll1.}
\tag{732.10}
\]

The proof is local around the exceptional zero: it bounds `L'/L`, obtains `L(s,χ_*)\gg|s-β_*|`, and takes the limit. G732 uses only this printed local analytic consequence; it does not import Tao--Teräväinen's global nilsequence theorem.

This is useful but narrow. It removes one possible scalar blow-up from (732.7), but it does **not** show that the triple main is small, nor does it give a uniform bound for the shifted numerator `L'(β_*-2iτ,χ_*)` over the whole material band.

**Classification:** literature-dependent proved application from primary source.

---

## 5. Physical `V` is subpower and has an explicit maximum logarithmic length

The H4 physical cutoff used in G709/Route357 gives

\[
Bu\le q_{\mathrm{orig}}\le Q_{\partial,A},
\qquad
\log Q_{\partial,A}=O_A(\ell^4).
\tag{732.11}
\]

Since `B\ge1`, `v\le u`, and every dyadic `v` block has `v\asymp V`,

\[
\boxed{
V\le Q_{\partial,A}\cdot O(1),
\qquad
\log V=O_A(\ell^4).
}
\tag{732.12}
\]

This explicit scale is the decisive input for every third-contour attempt.

---

## 6. Global synchronized zero window is quantitatively too thin

Ford--Maynard--Tao's primary Landau--Page lemma gives the ordinary nonexceptional zero-free width at cutoff `T` on the scale

\[
\eta_T\asymp1/\log T.
\]

Using (732.8) and (732.12),

\[
\boxed{
\eta_T\log V
\ll_A \frac{\ell^4}{L^{1/2}}\to0.
}
\tag{732.13}
\]

The even narrower synchronized bad-zero depth satisfies

\[
R^{-\kappa}\log V
\ll_A \frac{\ell^4}{L^{73/100}}\to0.
\tag{732.14}
\]

For a smooth Mellin transform, shifting from `Re(s)=β_*+o(1)` to `Re(s)=β_*-η` produces the basic length gain `V^{-η}`. Equations (732.13)--(732.14) therefore imply

\[
V^{-\eta_T}=1-o(1),
\qquad
V^{-O(R^{-\kappa})}=1-o(1).
\tag{732.15}
\]

Thus **the global synchronized conductor window alone cannot pay a fixed logarithm**. This remains true even if one optimistically grants only fixed-polylog growth to every remaining analytic factor.

This is stronger than G639's qualitative warning that `V` can be too short: it gives the exact global-scale obstruction after Route357 synchronization.

**Classification:** proved quantitative no-go for the global-cutoff contour architecture.

---

## 7. Landau--Page forces the exceptional conductor to be much larger than the direct short-modulus source ranges

The same Ford--Maynard--Tao lemma gives, for the exceptional conductor at cutoff `Q=2T_{N,A}`,

\[
q_*\gg \frac{(\log T_{N,A})^2}{(\log_2 T_{N,A})^2}.
\]

From (732.8),

\[
\boxed{
q_*\gg_A \frac{L}{\ell^2},
\qquad
\log q_*\ge (1-o(1))\ell.
}
\tag{732.16}
\]

This lower bound is crucial when trying to rescale known pointwise Möbius theorems to the physical variable `V`.

### 7.1 Tao--Teräväinen pseudopolynomial AP asymptotic does not rescale to `V`

Their primary paper fixes

\[
Q_M=\exp((\log M)^{1/10})
\]

at ambient length `M` and proves the exceptional Möbius progression main with pseudopolynomial error in that regime. To apply the same theorem at the physical scale `M\asymp V`, the synchronized conductor would need

\[
q_*<Q_V,
\qquad
\log q_*< (\log V)^{1/10}.
\tag{732.17}
\]

But (732.12) gives

\[
(\log V)^{1/10}=O_A(\ell^{2/5}),
\]

whereas (732.16) gives `log q_*\ge(1-o(1))\ell`. Therefore (732.17) fails for all sufficiently large `N`.

Keeping Tao--Teräväinen's ambient variable equal to the original macroscopic `N` does not help: its printed error is on the ambient `N` scale, while the entire physical `v` block is only `\exp(O_A(\ell^4))` long.

**Verdict:** source mismatch, not a usable localized third-pole theorem.

### 7.2 MSTT all-intervals Möbius-character lemma is also too small-conductor

The primary all-intervals paper contains the direct bound

\[
\sup_I\left|\sum_{\ell\in I}
\frac{\mu(r\ell)\chi(\ell)}{\ell^{1/2+it}}\right|
\ll_{\alpha,A}
\frac{X^{\alpha/2}}{\log^A X}
\]

for `I\subset[X^α,2X^α]` and character modulus `q\le\log^A X`, with fixed `α>0`.

To make the interval size comparable to `V`, rescale with fixed `α` so that `X^α\asymp V`. Then the modulus condition becomes

\[
q_*\le (\log V)^{O_A(1)}.
\]

But by (732.12)--(732.16), for every fixed power `K`,

\[
(\log V)^K\ll_A \ell^{4K}\ll q_*
\]

for all sufficiently large `N`.

Keeping `X=N` makes `X^α` power-sized and hence outside the physical subpower long-`V` branch.

**Verdict:** strong direct Möbius cancellation theorem, but its conductor/length interface misses the synchronized H4 exceptional character.

### 7.3 KMT hybrid theorem is averaged in the interval start

KMT's primary short-AP theorem controls a mean square integrated over interval starts `x\in[X,2X]`. G732 is fixed adversarial target and fixed physical packet. Replacing the required fixed packet by that start average would violate the task protocol.

**Verdict:** comparison only / no legal attachment.

---

## 8. Exact sufficient contour criterion and the actual-conductor candidate corridor

Although current sources do not prove the needed localized theorem, the exact analytic target can be stated sharply.

Let `J_{h,λ,τ}(v)` denote the literal post-double-residue `v` weight from (732.3), supported on `v\asymp V`, and let

\[
\widetilde J(s)=\int_0^\infty J(v)v^{s-1}\,dv.
\]

For a standard smooth physical block, repeated integration by parts gives fixed-polylog Mellin seminorms. Suppose one can prove, uniformly over the actual physical family, a contour `\mathcal C` to the left of `β_*` with distance `η>0` such that

1. `β_*` is the only crossed pole;
2. `G_C(s)/L(s,χ_*)` is at most a fixed power of `L` on `\mathcal C` after the physical height truncation;
3. the horizontal/tail pieces obey the same fixed-polylog seminorm budget.

Then elementary Mellin inversion gives

\[
\sum_{(v,C)=1}\mu(v)\chi_*(v)J(v)
=\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)}
\int J(v)v^{\beta_*-1}\,dv
+O\!\left(V^{\beta_*}L^{B}e^{-\eta\log V}\right).
\tag{732.18}
\]

Hence a fixed requested saving `L^{-A}` requires

\[
\boxed{
\eta\log V\ge (A+B+O(1))\ell.
}
\tag{732.19}
\]

If a future theorem works at the ordinary **actual-conductor** Landau--Page width

\[
\eta\asymp1/\log(q_*H)
\]

for physical Mellin height `H=L^{O_A(1)}`, then (732.19) becomes

\[
\boxed{
\log V\gg_A \ell\,\log(q_*H).
}
\tag{732.20}
\]

Because `log V=O_A(\ell^4)`, such an architecture can only hope to cover

\[
\boxed{
\log(q_*H)=O_A(\ell^3).
}
\tag{732.21}
\]

This yields a genuine new **candidate conductor split**:

- `log q_*\lesssim_A \ell^3` and sufficiently large `V`: an actual-conductor localized contour is numerically feasible;
- `log q_*\gg_A \ell^3`: even a Landau--Page-width contour with ideal fixed-polylog reciprocal bounds cannot buy `L^{-A}` at the maximum physical `V` length.

No primary theorem audited in G732 supplies the full hypotheses of (732.18) uniformly with the moving H4 `h,v,τ` localizer in the feasible corridor. Therefore (732.20)--(732.21) are a **proved theorem-design criterion / candidate frontier**, not a promoted estimate.

---

## 9. Why the large-conductor survivor is not removed by scalar or sign bookkeeping

For `log q_*\gg_A\ell^3`, the obstruction is robust.

- `1/L'(β_*,χ_*)\ll1` removes a possible large scalar but gives no cancellation.
- `G_C(β_*)>0` reinforces rather than annihilates the pole.
- `q_*/φ(q_*)` is positive.
- the visible `r=1/2`, `μ(t_h)` and target-sharing toggles have no universal sign-reversing involution after the physical localizers are restored;
- a global `E/L` identity cannot be assigned to the block because the needed horizontal displacement is quantitatively unavailable.

Therefore the high-conductor matched long branch remains a real exceptional functional, not a bookkeeping artifact.

---

## 10. Primary-source ledger

Primary sources read directly in this child:

1. **Ford--Maynard--Tao**, preserved text `outputs/G699/sources/ford_maynard_tao_1511.04468.txt`, SHA-256
   `91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803`.
   Used for the Landau--Page uniqueness window and the exceptional-conductor lower bound `q_Q\gg log^2 Q/log_2^2 Q`.
2. **Klurman--Mangerel--Teräväinen**, `outputs/G610/sources/kmt_linnik.tex`, SHA-256
   `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`.
   Read for the printed zero-free/pointwise contour discussion and to verify that its Linnik/Rodosskii input is not a localized Möbius exceptional asymptotic.
3. **Klurman--Mangerel--Teräväinen**, `outputs/G610/sources/kmt_intro.tex`, SHA-256
   `b6372366f0822df876f3e749f6ee9990763873f2901977187b6b5945a0ddb5ce`.
   Read for the exact hybrid/short-AP averaging interface.
4. **Tao--Teräväinen**, `outputs/G290/sources/tt_2107.02158/intro.tex`, SHA-256
   `6b40b1630b83df2287c1e357b0afca55931e05ada549e6bdf7ea055ecc19e03e`.
5. **Tao--Teräväinen**, `outputs/G290/sources/tt_2107.02158/orthogonality.tex`, SHA-256
   `053e2eb33641db6b8a6c115af44413bc5a42acf999f90c048e1a631562cb38eb`.
   Read for the explicit exceptional Möbius progression main and its ambient-length/conductor range.
6. **Tao--Teräväinen**, `outputs/G290/sources/tt_2107.02158/sieve.tex`, SHA-256
   `c5d099fa00638e27e4ad3ad6702ee328322e36e5be392539953bd447e99b2d93`.
   Used positively for the printed local bound `1/L'(β,χ_Siegel)\ll1`.
7. **Matomäki--Shao--Tao--Teräväinen all-intervals source**, `outputs/G290/sources/mstt1_2204.03754/All_intervals_arXiv-v4.tex`, SHA-256
   `28146a209432bfa745c19da60d42123424d7711d6c5b068f4381719c7a3b7f30`.
   Read for Lemma `le:nitcancel`, especially the direct arbitrary-log Möbius-character interval bound and its `q\le log^A X` restriction.

Certified project inputs:

- research protocol SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- G732 task SHA-256 `6330029d7cc8001a9d79cabe0b4a76f8a7913776ba61678381e8ee2c519d2956`;
- Route357 SHA-256 `830cfb331f0b9a01c9cdc85348e4b4928364e5b431c805bc9cbcbaf15efa27e0`;
- frozen hostile G716 RESULT SHA-256 `c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371`.

G709's current frozen disk artifact was read for notation/formulas, but G716 already documents its provenance/text defect. G732 therefore does not use G709 alone as certification of the primitive-label deletion; it uses frozen G716's independent hostile proof for that point.

---

## 11. Diagnostic

`outputs/G732/check_g732.py` verifies:

- `ρ/5=1/2`, `κ/5=73/100`, `(κ-ρ)/5=23/100`;
- `ell^4/L^(1/2) -> 0` and `ell^4/L^(73/100) -> 0` numerically on increasing samples;
- the FMT conductor lower logarithm dominates the Tao--Teräväinen rescaled `ell^(2/5)` cap;
- for every tested fixed exponent `A`, the FMT lower conductor eventually dominates `(log V)^A` at the maximal physical `log V=O(ell^4)` scale;
- all real local target-coprime Euler factors are positive at a real exceptional point.

Final output: `G732 CHECK PASS`.

The script is diagnostic only; the displayed asymptotic arguments are the proof.

---

## 12. Claim-status ledger

| Claim | G732 status |
|---|---|
| global primitive exceptional label `χ_*` | hostile-certified Route357/G716 input |
| matched label-preserving condition `r_h^*∈{1,2}` | hostile-certified exact input |
| physical sign `μ(hv)μ(g_h)=μ(v)μ(t_h)` | exact imported/rechecked algebra |
| completed long series `G_C(s)/L(s,χ_*)` | proved exact |
| third residue `G_C(β_*)/L'(β_*,χ_*)` | proved exact |
| `G_C(β_*)>0` | proved exact |
| G709.34 should explicitly contain `G_C(β_*)` | **REPAIR / proved exact** |
| `1/L'(β_*,χ_*)\ll1` | primary-source dependent proved application |
| visible `r=1/2` or target-sharing sign kills third residue | NO |
| physical `log V=O_A((loglog N)^4)` | certified project scale consequence |
| global synchronized cutoff gives enough contour width for fixed-log decay | **NO / proved quantitative no-go** |
| Tao--Teräväinen AP exceptional formula rescaled to physical `V` | **range mismatch** |
| MSTT direct Möbius-character arbitrary-log lemma rescaled to physical `V` | **range mismatch** |
| KMT hybrid theorem gives fixed-target long-`V` estimate | **NO; start-averaged interface** |
| actual-conductor contour criterion (732.18)--(732.21) | proved theorem-design reduction |
| low-conductor feasible corridor is already controlled by a read primary theorem | NO |
| high-conductor `log q_*\gg_A ell^3` branch can be deleted by standard contour width | NO |
| full matched long exceptional aggregate | OPEN |
| H4 | OPEN |
| binary Goldbach | OPEN |

---

## Bottom line

G732 does not turn the bare third `1/L` direction into an illicit physical asymptotic. It instead sharpens the long matched frontier in three useful ways:

\[
\boxed{
\operatorname*{Res}_{s=\beta_*}
\sum_{(v,C)=1}\frac{\mu(v)\chi_*(v)}{v^s}
=\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)},
\qquad G_C(\beta_*)>0,
\qquad \frac1{L'(\beta_*,\chi_*)}\ll1.
}
\]

But the physical outer length obeys only `log V=O_A((loglog N)^4)`. The synchronized global cutoff has `log T~(log N)^(1/2)`, so its zero-free horizontal displacement produces `V^{-1/log T}=1-o(1)`, not a logarithmic saving. The two strongest directly read Möbius-character source interfaces also fail after rescaling because the exceptional conductor is forced by Landau--Page to satisfy `q_*\gg log N/(loglog N)^2`.

The smallest honest current long wall therefore remains the frozen-G716 object: **localized matched double residue + explicit long `v` sum**. A future actual-conductor theorem could plausibly extract the third pole only in the rowwise corridor `log V\gg_A loglog N·log(q_*H)`; above `log q_*\asymp (loglog N)^3` even that standard-width architecture cannot pay the requested fixed logarithm at the maximum physical `V` scale.

\[
\boxed{\text{H4 remains OPEN. Goldbach remains OPEN.}}
\]
