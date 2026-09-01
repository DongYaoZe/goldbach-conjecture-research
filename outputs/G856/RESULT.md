# G856 RESULT — optimized repaired bad-semiprime coefficient and the true support wall

Date: 2026-09-01  
Target: one adversarial sufficiently large fixed even integer `N` throughout.  
Goldbach status: **OPEN**.

## Executive verdict

The numerical optimization has a sharper answer than frozen G807's literal-support cap.

1. If one refuses to strengthen Bado's printed Lemma 5.2 / Proposition 5.3 beyond their displayed condition

   \[
   L\le \frac{125}{221},
   \]

   then frozen G807's support-capped coefficient has the rigorous conditional crossing

   \[
   1.75147434130<a_{\rm cap}<1.75147434134.
   \]

2. That cap is **not the true repaired analytic support wall**. The central transfer proposition is stated for

   \[
   \frac{21}{50}<\rho<\frac12,
   \qquad L=1-\rho<\frac{29}{50}.
   \]

   G856 proves that every elementary inequality used in Lemma 5.2 remains valid on the whole interval

   \[
   \frac12\le L<\frac{29}{50}.
   \]

   Frozen G851 now supplies exactly the needed source-legal repaired Proposition 4.5^R on the original paper-used range. With that theorem as input, the proof of Proposition 5.3 extends verbatim to the full range. The `125/221` restriction is a theorem-specialization convenience, not a genuine coefficient-support barrier.

3. On this full repaired support, a validated interval computation gives the unique coefficient crossing

   \[
   \boxed{1.7510558011<a_*<1.7510558012.}
   \]

   Thus Bado's Section-8 diagnostic `1.75105580114...` is numerically correct **and, after the support-extension lemma below, no longer requires extrapolating the local correction outside the repaired transfer range**.

4. A convenient theorem point is

   \[
   a=\frac{219}{125}=1.752,
   \]

   for which G856 rigorously certifies

   \[
   1.9728-K(1.752)
   >0.0086151358569807952.
   \]

   Therefore `1.768` is substantially conservative at the coefficient level.

5. **Final project promotion gate:** after the numerical/support work was finished, G851, G852, G853 and G854 all became read-only/hash-valid. Most importantly, frozen G851 explicitly promotes a source-legal repaired Proposition 4.5^R on the entire original range `21/50<rho<1/2`; G852 and G853 independently close the two-log and small-`nu` modules, and G854 closes the fixed-target deweighting/survivor cleanup. G850 remains absent, but G851's task explicitly authorized an independent reconstruction when G850 was unavailable, and its final frozen verdict is PASS. Frozen G855 remains textually `REPAIR` only because its dependency gate closed earlier; its scalar endgame, normalization, count implication and sign direction were already VERIFIED there. Re-running that gate with the later frozen modules closes the missing conjunct.

   The resulting G856 status is:

   - full-support optimization and support-extension lemma: **proved / interval-certified**;
   - repaired bad-semiprime upper theorem on the full `L<29/50` support: **project-internal proved theorem**, using frozen G851 plus G854 (with G852/G853 as independent module checks);
   - Proposition `(1+a)` for every fixed `a>a_*`: **VERIFIED in the current project audit chain**;
   - in particular Proposition `(1+1.752)`: **VERIFIED in the current project audit chain**.

   This is not a claim that Bado's August-2026 preprint is correct verbatim or peer-reviewed; the printed proposition still needs the explicit repairs recorded by G851. Binary Goldbach remains open.

Goldbach remains OPEN.

---

## 1. Dependency chronology

The task packet explicitly forbids positive use of unfinished evidence.

At G856's initial dependency gate:

- `outputs/G850` through `outputs/G855` had no usable frozen results;
- G824 had become frozen/hash-valid but is unrelated to this Bado optimization and is not used;
- G830 remained unfinished and is not used.

During G856:

- G852 later became frozen/hash-valid, SHA-256 `49fd19b1f440c062e8239f8f30c8db5648803964e20fdd7d9d4c50d386ca388e`, closing the standalone two-log removal module;
- G854 later became frozen/hash-valid, SHA-256 `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345`, closing the AP-specific prime-power/survivor cleanup;
- G855 became frozen/hash-valid, SHA-256 `57156d42c5f68d70481eac6ead89021f2fedba90b2f261d4d090981b1d57be9a`; its frozen verdict is `REPAIR`, but the reason is purely chronological: its gate closed before G850--G854 existed, while its scalar endgame was already verified;
- G851 then became frozen/hash-valid, SHA-256 `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`, with final verdict **PASS for repaired Proposition 4.5^R** and explicit promotion of the repaired transfer to an internal proved-lemma/theorem status on the original paper-used range;
- G852 became frozen/hash-valid, SHA-256 `49fd19b1f440c062e8239f8f30c8db5648803964e20fdd7d9d4c50d386ca388e`, closing the two-log module;
- G853 became frozen/hash-valid, SHA-256 `c1ffd8fb0f53fc5f4ac61a6d4743e43f290818d8eb5fe663373861804a1e181e`, closing the small-`nu` endpoint module;
- G854 became frozen/hash-valid, SHA-256 `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345`, closing AP-specific deweighting and terminal survivors;
- G850 remained absent, but G851's packet explicitly authorized independent reconstruction when G850 was unavailable, so G850's absence no longer blocks the repaired transfer gate.

Frozen G807 is used positively only for its already-certified **literal support-capped numerical threshold**. Its final SHA-256 is

`961494ec8a3c6c659faea692997337030ea95862ea06f08e11f0b8a5b8085dfd`.

---

## 2. Primary-source facts re-read independently

### 2.1 Bado preprint

Primary source directly read:

Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, author-uploaded ResearchGate preprint, 19 Aug 2026, DOI `10.13140/RG.2.2.17384.64003`.

The current ResearchGate page still labels the item a preprint / early-stage work; G856 found no current correction/withdrawal notice replacing the text used here. It is an audit target, not imported as established literature.

The source states:

- Proposition 4.5: repaired-transfer target range
  \[
  21/50<\rho<1/2,
  \qquad
  \max\{1/9,2L-1\}+\varepsilon<s<19/96-\varepsilon,
  \qquad L=1-\rho;
  \]
- Lemma 5.2 as printed only for `1/2<=L<=125/221`;
- Proposition 5.3 as printed with the same `L<=125/221` cap;
- Proposition 5.4 says the same global formula holds more generally for fixed `a` whose integration interval lies in the transfer range, with endpoint truncations;
- Section 8 solves the full integral numerically and reports `a_num=1.75105580114...`.

The tension between the printed local cap and the Section-8 optimization is exactly what G856 resolves.

### 2.2 Runbo Li lower bound

Primary published source directly checked from

`outputs/G806/sources/li_2026_published.pdf`, SHA-256

`bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, *Mathematical Reports* 28(78), 1--2 (2026), 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`, Theorem 1.1:

\[
D_{1,2}(N)\ge 1.9728\,C(N)\frac{N}{(\log N)^2}
\]

for sufficiently large even fixed `N`.

A current status check still finds the published article and no correction/retraction affecting this theorem.

---

## 3. Exact coefficient architecture

Write

\[
\tau(a)=\frac{a-1}{a},
\qquad
L=1-\rho.
\]

Bado's local correction is

\[
\Delta(L)
=4\int_{\sigma(L)}^{19/96}
\frac{h(\vartheta(s)/s-1)-h(L/s-1)}{s^2}\,ds,
\tag{3.1}
\]

where

\[
\sigma(L)=\max\left\{\frac19,2L-1\right\},
\]

\[
\vartheta(s)
=\min\left\{\frac{1+s}{2},\frac{32-34s}{39},\frac{57}{64}-\frac{3s}{2}\right\},
\]

and

\[
h(u)=
\begin{cases}
0,&u\le2,\\
\dfrac{\log(u-1)}u,&2<u\le4.
\end{cases}
\]

The global bad-semiprime coefficient is

\[
K(a)=\int_{\tau(a)}^{1/2}
\frac{4/(1-\rho)-\Delta(1-\rho)}{\rho(1-\rho)}\,d\rho.
\tag{3.2}
\]

Without the correction,

\[
K_0(a)=4\bigl(2-a-\log(a-1)\bigr).
\tag{3.3}
\]

For a fixed `a`, the largest `L` appearing in (3.2) is

\[
L_{\max}=1-\tau(a)=\frac1a.
\tag{3.4}
\]

Thus the actual repaired transfer wall `L<29/50` allows every fixed

\[
a>\frac{50}{29}=1.7241379\ldots,
\tag{3.5}
\]

provided the local coefficient proof is valid throughout that transfer range.

---

## 4. New support-extension lemma

### Lemma G856.1

Assume the repaired Proposition 4.5 transfer is available uniformly on compact subranges of its original paper-used range

\[
\frac{21}{50}<\rho<\frac12,
\qquad
\sigma(L)<s<\frac{19}{96},
\qquad L=1-\rho.
\]

Then the three inequalities used in Bado Lemma 5.2 remain valid for every

\[
\boxed{\frac12\le L<\frac{29}{50}}:
\]

\[
\vartheta(s)>L,
\qquad
\vartheta(s)>3s,
\qquad
\frac Ls-1\le4,
\qquad
\frac{\vartheta(s)}s-1\le4.
\tag{4.1}
\]

Consequently the proof of the improved local coefficient Proposition 5.3 extends, with no coefficient change, to compact subintervals of the whole transfer range `1/2<=L<29/50`.

### Proof

First,

\[
2L-1<2\cdot\frac{29}{50}-1=\frac4{25}<\frac{19}{96},
\]

so the favorable `s` corridor remains nonempty.

For `s<=25/128`, the active first branch is

\[
\vartheta(s)=\frac{1+s}{2}.
\]

Because `s>2L-1`,

\[
\vartheta(s)>L.
\]

For `25/128<=s<19/96`, the source's branch monotonicity gives

\[
\vartheta(s)\ge\vartheta(19/96)=\frac{19}{32}.
\]

The old printed proof used `19/32>125/221`; the stronger range still has the fixed rational margin

\[
\frac{19}{32}-\frac{29}{50}=\frac{11}{800}>0.
\tag{4.2}
\]

Hence `vartheta(s)>L` throughout.

Next, each branch exceeds `3s` for `s<19/96`:

- `(1+s)/2>3s` for `s<1/5`, and `19/96<1/5`;
- `(32-34s)/39>3s` for `s<32/151`, and `19/96<32/151`;
- `57/64-3s/2>3s` exactly for `s<19/96`.

Now set

\[
u_0=\frac Ls-1.
\]

If `L<=5/9`, then `s>=1/9`, so

\[
u_0\le9L-1\le4.
\]

If `L>=5/9`, then the active lower wall is `s>=2L-1`, hence

\[
u_0\le\frac{L}{2L-1}-1
=\frac{1-L}{2L-1}\le4,
\]

with equality only at `L=5/9`; the right side decreases afterwards.

Finally let

\[
u_1=\frac{\vartheta(s)}s-1.
\]

On the first branch,

\[
u_1=\frac{1-s}{2s}\le4
\]

because `s>=1/9`. On the second and third displayed branches, the expressions decrease with `s`; already at `s=25/128` they are respectively

\[
\frac{757}{325}<4,
\qquad
\frac{103}{50}<4.
\tag{4.3}
\]

Thus (4.1) holds on the full transfer range.

Inspecting the proof of Proposition 5.3, after Proposition 4.5 is invoked the displayed `125/221` cap enters only through these Lemma-5.2 inequalities: it guarantees `vartheta(s)>L` and keeps both lower-sieve parameters in the explicit `u<=4` formula. The baseline `4/L` term also remains available: Bado's ordinary transfer threshold is `rho>103/256`, while the repaired range here has `rho>21/50>103/256`. Replacing Lemma 5.2 by G856.1 therefore extends the same proof to `L<29/50` without changing `Delta(L)` or any sign.

Moreover `vartheta(s)>L` gives `u_1>u_0`, and `h` is nondecreasing on `[0,4]`; hence `Delta(L)>=0` throughout the extended range. This proves the support extension. `support_checker.py` verifies the endpoint rational arithmetic diagnostically; it is not the proof.

---

## 5. Why the correction stays a valid positive saving

For `0<=u<=4`,

\[
0\le h(u)\le\frac{\log 3}{4}.
\]

Indeed `h=0` up to `2`, and `log(u-1)/u` is increasing on `[2,4]` because, with `t=u-1 in[1,3]`,

\[
1+\frac1t-\log t>0.
\]

Therefore, for all `L` in the repaired range,

\[
\Delta(L)
\le 4\frac{\log3}{4}
\int_{1/9}^{19/96}\frac{ds}{s^2}
=\frac{75\log3}{19}.
\]

But

\[
\frac4L>\frac{200}{29}.
\]

Since `75 log 3/19 < 200/29`,

\[
\boxed{\frac4L-\Delta(L)>0}
\tag{5.1}
\]

uniformly on `1/2<=L<29/50`.

Thus the integrand in (3.2) is positive. As `a` increases, `tau(a)` increases, so `K(a)` is strictly decreasing throughout the legal interval. Hence a sign-changing bracket for `K(a)-1.9728` determines a unique crossing.

---

## 6. Exact reversal of the full correction integral

To certify the root independently of the source's floating-point quadrature, set

\[
U=\frac1a,
\qquad b=2U-1=\frac2a-1,
\qquad d=2-a,
\qquad C=-\log(a-1).
\]

In the root neighborhood one has

\[
\frac19<b<\frac{25}{128},
\qquad
\frac29<d<\frac13.
\]

Writing

\[
E(a)=\int_{1/2}^{1/a}\frac{\Delta(L)}{L(1-L)}\,dL
=E_+(a)-E_-(a),
\tag{6.1}
\]

reversing the two integrations gives six smooth one-dimensional integrals.

The positive part is

\[
\begin{aligned}
E_+(a)=&
8\int_{1/9}^{b}
\frac{\log((1-3s)/(2s))\log((1+s)/(1-s))}{s(1-s)}\,ds\\
&+8C\int_b^{25/128}
\frac{\log((1-3s)/(2s))}{s(1-s)}\,ds\\
&+256C\int_{25/128}^{19/96}
\frac{\log((57-224s)/(64s))}{s(57-160s)}\,ds.
\end{aligned}
\tag{6.2}
\]

For

\[
g(x)=\frac{\log((1-2x)/x)}{x(1-x)},
\qquad C_3=C+2-a,
\]

the negative part is

\[
\begin{aligned}
E_-(a)=&
4\int_{1/5}^{2/9}g(x)
\left[\log\frac{9x-1}{1-x}-2+10x\right]dx\\
&+4\int_{2/9}^{d}g(x)\,[x-\log(1-x)]\,dx\\
&+4C_3\int_d^{1/3}g(x)\,dx.
\end{aligned}
\tag{6.3}
\]

Equations (6.2)--(6.3) are exact, not a numerical approximation. They follow from the domain conditions

\[
L\le\min\left(U,\frac{1+s}{2}\right)
\]

for the first term and, after `x=s/L`,

\[
\max\left(\frac12,\frac1{9x}\right)
\le L\le
\min\left(U,\frac1{2-x}\right)
\]

for the second.

Finally

\[
K(a)=4(2-a-\log(a-1))-E(a).
\tag{6.4}
\]

---

## 7. Validated numerical certificate

`verify_full_interval.py` evaluates the six smooth integrals by interval arithmetic plus the exact one-panel Simpson fourth-derivative error bound

\[
|R|\le\frac{(B-A)^5}{2880}\max_{[A,B]}|f^{(4)}|.
\]

Every rational panel endpoint is widened outward before derivative interval evaluation. The computation is therefore a finite certificate for the explicit integral, not evidence for the infinite Goldbach conjecture.

At

\[
a_-=1.7510558011,
\]

it certifies

\[
K(a_-)-1.9728
\in
[3.9572220734,3.9587430533]\times10^{-10}>0.
\]

At

\[
a_+=1.7510558012,
\]

it certifies

\[
K(a_+)-1.9728
\in
[-5.1722521954,-5.1707312156]\times10^{-10}<0.
\]

Together with strict monotonicity,

\[
\boxed{1.7510558011<a_*<1.7510558012.}
\tag{7.1}
\]

This independently validates the source's diagnostic `1.75105580114...`.

At the simple rational point

\[
a=\frac{219}{125}=1.752,
\]

G856 obtains

\[
K(1.752)
\in
[1.9641848641428571012,
 1.9641848641430192048],
\]

hence

\[
\boxed{
1.9728-K(1.752)
>0.0086151358569807952.
}
\tag{7.2}
\]

For comparison, the full correction at `a=1.768` is far inside the safe region:

\[
K(1.768)
\in
[1.8196866941251401430,
 1.8196866941255941065].
\tag{7.3}
\]

Section 6 of the source deliberately used only a tiny rational sub-rectangle of the available correction, which is why its published hand proof has much less visible margin than (7.3).

---

## 8. Literal cap versus repaired-source optimum

The four relevant numbers are now:

| quantity | value | meaning | status |
|---|---:|---|---|
| `a_BV` | `(1.88057742355,1.88057742356)` | frozen G805 classical BV coefficient crossing | previously certified |
| `a_cap` | `(1.75147434130,1.75147434134)` | refined coefficient if correction is artificially clipped at printed `L<=125/221` | frozen G807 conditional coefficient result |
| `a_*` | `(1.7510558011,1.7510558012)` | full refined coefficient on repaired transfer range `L<29/50` | **G856 interval-certified on frozen repaired Prop. 4.5^R** |
| advertised theorem point | `221/125=1.768` | hand-rational theorem point | conservative |

Thus frozen G807 was correct under its stated literal-cap policy, but its description of `~1.7510558` as an unsupported extrapolation can now be sharpened:

> The printed Proposition 5.3 is capped at `125/221`, but the cap is removable by the elementary G856.1 extension. The full root `~1.75105580114` lies comfortably inside the actual transfer wall because
> \[
> \frac1{a_*}\approx0.571084028<0.58=\frac{29}{50}.
> \]

So the lower optimum is not blocked by source-range geometry. At the final G856 gate the repaired analytic transfer has also completed the project's freeze/hostile gate via frozen G851; the former support-capped obstruction is therefore removed in the current reconstructed chain.

---

## 9. Fixed-N theorem implication

The final dependency gate now supplies the needed modules. Frozen G851 proves the repaired Proposition 4.5^R on the complete paper-used transfer range; G854 proves the application-specific deweighting/terminal cleanup; G852 and G853 provide independent frozen checks of the two most delicate local repairs; and frozen G855 already verifies the scalar count bridge, common normalization, sign chronology and final fixed-`N` implication once the repaired upper theorem exists. Combining those modules with G856.1 gives, uniformly for each fixed

\[
a>\frac{50}{29},
\]

the repaired bad-semiprime bound

\[
B_a(N)
\le
(K(a)+o(1))C(N)\frac{N}{(\log N)^2}.
\tag{9.1}
\]

All endpoint, one-count, deweighting, coprimality and sign repairs are part of the frozen chain; no provisional sibling is needed.

For every fixed

\[
a>a_*,
\]

strict monotonicity and (7.1) give

\[
K(a)<1.9728.
\]

Runbo Li's fixed-target theorem then yields, for all sufficiently large even `N`, a representation

\[
N=p+rq,
\qquad
r\le q^{a-1},
\]

with `p,q` prime and `r=1` or prime, after the same `O(1)` complement-`1` cleanup already isolated in the repaired architecture.

Therefore the current frozen audit chain proves

\[
\boxed{\text{Proposition }(1+a)\text{ for every fixed }a>a_*}
\tag{9.2}
\]

in the project's internal theorem sense. In particular

\[
\boxed{\text{Proposition }(1+1.752)\text{ is VERIFIED by the current project chain}.}
\tag{9.3}
\]

This should be described externally as a newly reconstructed/audited theorem candidate until it receives independent mathematical scrutiny beyond this project; it is not evidence that the original Bado preprint is valid verbatim.

No assertion is made at the exact root `a=a_*`, where the main coefficient has zero limiting gap.

---

## 10. Sign and one-count firewall

G856 changes no physical chronology.

- The bad semiprime is still oriented once by `r<=q`.
- The correction `Delta(L)` comes from enlarging a lower bound for a positive Buchstab layer which is then subtracted from the terminal upper bound.
- No Heath--Brown/Mobius sign erased inside an absolute discrepancy norm is reused.
- Extending `L` from `125/221` to `<29/50` changes only the range on which the already-visible outer Buchstab saving is evaluated; it introduces no new sign.
- The optimization is for one fixed adversarial even `N`, never an average over targets.

---

## 11. Claim-status ledger

- **proved_lemma:** G856.1 extends Bado Lemma 5.2 from `L<=125/221` to the full repaired transfer range `L<29/50`.
- **proved_lemma:** under repaired Proposition 4.5, the proof of the local coefficient Proposition 5.3 extends to the same full range with unchanged `Delta(L)`.
- **proved_lemma:** positivity of `4/L-Delta(L)` on that range and strict monotonicity of `K(a)`.
- **finite_verified:** six-integral interval enclosure; root bracket (7.1); margins (7.2)--(7.3).
- **literature:** Runbo Li's published fixed-`N` lower bound `1.9728`, read directly from the primary published PDF.
- **project_verified / proved theorem:** repaired bad-semiprime bound (9.1) on the full support, assembled from frozen G851/G854 with frozen G852/G853 independent repair checks and the previously verified scalar/sign/normalization modules.
- **project_verified:** Proposition `(1+a)` for every fixed `a>a_*`; explicit safe point `(1+1.752)`.
- **not used / not needed:** G850 remains absent because frozen G851 independently reconstructed and hostilely certified the repaired Proposition 4.5^R under its task's fallback clause.
- **open:** binary Goldbach.

---

## Parent-facing conclusion

G856 changes the optimization picture materially. The old support-capped threshold

\[
1.75147434130<a_{\rm cap}<1.75147434134
\]

is only what one gets by treating Bado's printed `L<=125/221` in Lemma 5.2/Proposition 5.3 as immutable. It is not the true analytic wall. The elementary inequalities behind that lemma remain valid all the way to the repaired Proposition-4.5 transfer wall `L<29/50`. Re-running the complete correction on this genuinely legal range gives

\[
\boxed{1.7510558011<a_*<1.7510558012.}
\]

Thus `1.768` is conservative, and `1.752` has a rigorously certified coefficient margin exceeding `0.00861513` below Li's `1.9728` constant. The repaired transfer theorem is now frozen/hostilely certified by G851, with G852/G853/G854 also frozen. Re-running the end-to-end gate therefore promotes Proposition `(1+a)` for every fixed `a>a_*` inside the current project audit chain; `a=1.752` is an explicit simple verified point below `1.768`.

This promotion is deliberately narrower than Goldbach and narrower than claiming the Bado manuscript correct as written. The theorem here is the **repaired reconstructed chain**, not the unmodified preprint.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
