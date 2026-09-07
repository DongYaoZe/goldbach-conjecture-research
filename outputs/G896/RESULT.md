# G896 RESULT — independent interval certificate for the repaired coefficient root

Date: 2026-09-01
Target: one adversarial sufficiently large fixed even integer `N` throughout the surrounding sieve architecture.
Task: `G896 — Rigorous independent interval certificate for a* and coefficient`.
Goldbach status: **OPEN**.

## Executive verdict

**PASS for the explicit repaired coefficient functional on its true legal support.**

G896 independently rebuilt the load-bearing numerical certificate. It does **not** reuse G856's Simpson verifier. The new verifier uses exact rational panel endpoints, directed interval arithmetic, exact symbolic derivatives, and an integrated sixth-order Taylor remainder on every panel.

For the repaired full-support coefficient

\[
K(a)=4\bigl(2-a-\log(a-1)\bigr)-E(a),
\]

G896 rigorously certifies

\[
\boxed{1.7510558011<a_*<1.7510558012,}
\]

where `a_*` is the unique crossing of

\[
K(a)=1.9728
\]

in the root neighborhood.

At the simple rational point

\[
a=\frac{219}{125}=1.752,
\]

the independent interval certificate gives

\[
K(1.752)\in
[1.9641848641429710500491,\,
 1.9641848641429710805059],
\]

hence

\[
\boxed{
1.9728-K(1.752)
>0.0086151358570289194941.
}
\]

The full integration interval is strictly inside the repaired support wall. At the lower root-bracket endpoint `a=1.7510558011`, the exact rational support reserve is

\[
\frac{29}{50}-\frac1a
=
\frac{7806182319}{875527900550}>0.
\]

Thus the root certificate does not rely on evaluating the local correction at, or beyond, the open endpoint `L=29/50`.

This is a rigorous finite certificate for the explicit scalar coefficient functional. It is not a proof of binary Goldbach and does not by itself replace the analytic repaired-transfer modules. **Goldbach remains OPEN.**

---

## 1. Evidence boundary and true legal support

G896 is not STRICT BLIND, but numerical independence was enforced deliberately.

### Frozen project inputs used positively

The following frozen/hash-valid project results were revalidated before use:

- G851 `RESULT.md`, SHA-256
  `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
- G894 `RESULT.md`, SHA-256
  `17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f`.

G851 supplies the hostile-certified repaired Proposition 4.5^R transfer on compact subranges of

\[
\frac{21}{50}<\rho<\frac12.
\]

G894 hostilely re-audits the support extension and returns **REPAIR, not FAIL**. Its corrected legal statement is

\[
\boxed{\frac12\le L<\frac{29}{50}},
\qquad L=1-\rho,
\]

with two important proof-writing qualifications:

1. the inherited condition
   \[
   \sigma(L)<\frac L3,
   \qquad
   \sigma(L)=\max\left\{\frac19,2L-1\right\},
   \]
   must be retained; it holds throughout `L<29/50` because `29/50<3/5`;
2. Proposition 4.5^R is applied on compact subranges, so for each fixed `a>50/29` one first fixes the positive distance of `1/a` from `29/50` and then chooses the source epsilons beneath that margin.

The coefficient formula itself is unchanged by those repairs.

G893 had no frozen `RESULT.sha256` at the G896 evidence gate and is not used positively.

### G856 status in this task

Frozen G856 was read only after the G896 target was identified. Its numerical answer is used solely as an **after-the-fact comparator**. No G856 interval routine, Simpson panel value, derivative bound, or saved numerical integral is imported into the G896 proof.

---

## 2. Primary/current source interface used for the comparison constant

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, `Mathematical Reports` 28(78) (2026), no. 1--2, 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`, Theorem 1.1, states for every sufficiently large even fixed `N`

\[
D_{1,2}(N)\ge
1.9728\,C(N)\frac{N}{(\log N)^2}.
\]

G896 rechecked the current Romanian Academy publication record and the primary published PDF on 2026-09-01. The publication remains live; no correction or retraction affecting the displayed `1.9728` theorem was found.

The August-2026 Bado manuscript remains a preprint/audit target, not an imported established theorem. Its current indexed record was also rechecked. G896 uses the repaired project reconstruction of its coefficient architecture, not the unmodified manuscript as a black-box theorem.

---

## 3. Explicit repaired coefficient functional

Write

\[
\tau(a)=\frac{a-1}{a},
\qquad
U=\frac1a,
\qquad
L=1-\rho.
\]

The repaired local correction is

\[
\Delta(L)=
4\int_{\sigma(L)}^{19/96}
\frac{
 h(\vartheta(s)/s-1)-h(L/s-1)
}{s^2}\,ds,
\]

where

\[
\sigma(L)=\max\left\{\frac19,2L-1\right\},
\]

\[
\vartheta(s)=
\min\left\{
\frac{1+s}{2},
\frac{32-34s}{39},
\frac{57}{64}-\frac{3s}{2}
\right\},
\]

and on the range used here

\[
h(u)=
\begin{cases}
0,&u\le2,\\
\dfrac{\log(u-1)}{u},&2<u\le4.
\end{cases}
\]

The global coefficient is

\[
K(a)=
\int_{\tau(a)}^{1/2}
\frac{4/(1-\rho)-\Delta(1-\rho)}
{\rho(1-\rho)}\,d\rho.
\]

Equivalently,

\[
K(a)=K_0(a)-E(a),
\]

with

\[
K_0(a)=4\bigl(2-a-\log(a-1)\bigr)
\]

and

\[
E(a)=
\int_{1/2}^{1/a}
\frac{\Delta(L)}{L(1-L)}\,dL.
\]

For every point certified below, `U=1/a<29/50` exactly, so the entire `L` integration lies in the repaired legal support.

---

## 4. Exact reversal to six smooth one-dimensional integrals

The interval code does not numerically integrate the original nested integral. G896 independently reverses the integration order first.

Put

\[
b=2U-1=\frac2a-1,
\qquad
d=2-a,
\qquad
C=-\log(a-1).
\]

Throughout the certified root neighborhood and at `a=1.752`, exact rational comparisons give

\[
\frac19<b<\frac{25}{128},
\qquad
\frac29<d<\frac13.
\]

Write

\[
E(a)=E_+(a)-E_-(a).
\]

The positive contribution becomes

\[
\begin{aligned}
E_+(a)=&
8\int_{1/9}^{b}
\frac{\log((1-3s)/(2s))\log((1+s)/(1-s))}
{s(1-s)}\,ds\\
&+8C\int_b^{25/128}
\frac{\log((1-3s)/(2s))}{s(1-s)}\,ds\\
&+256C\int_{25/128}^{19/96}
\frac{\log((57-224s)/(64s))}
{s(57-160s)}\,ds.
\end{aligned}
\]

For

\[
g(x)=\frac{\log((1-2x)/x)}{x(1-x)},
\qquad
C_3=C+2-a,
\]

the negative contribution becomes

\[
\begin{aligned}
E_-(a)=&
4\int_{1/5}^{2/9}
g(x)
\left(\log\frac{9x-1}{1-x}-2+10x\right)dx\\
&+4\int_{2/9}^{d}g(x)
\left(x-\log(1-x)\right)dx\\
&+4C_3\int_d^{1/3}g(x)\,dx.
\end{aligned}
\]

These are exact changes of order/variables. Every integrand is smooth on its closed integration interval at the three evaluation points.

Classification: **proved_lemma** for the explicit scalar functional.

---

## 5. Independent directed interval method

The load-bearing verifier is

`outputs/G896/interval_taylor_certificate.py`.

Its SHA-256 is

`2fb132827631458b7111cd091107bc1509188279200c58d9e221a1b0d73d3454`.

It differs structurally from the previous Simpson certificate.

Each of the six exact integrals is subdivided into equal panels with exact `Fraction` endpoints. For one panel `[m-h,m+h]`, Taylor's theorem through degree five gives

\[
\int_{m-h}^{m+h}f(x)\,dx
=
2hf(m)
+\frac{h^3}{3}f''(m)
+\frac{h^5}{60}f^{(4)}(m)
+R,
\]

with the rigorous bound

\[
\boxed{
|R|\le
\frac{h^7}{2520}
\sup_{x\in[m-h,m+h]}|f^{(6)}(x)|.
}
\]

This follows directly by integrating the sixth-derivative Taylor remainder; all odd Taylor terms cancel on the symmetric panel.

Implementation details:

- panel endpoints and midpoints are exact Python rational numbers;
- SymPy generates `f`, `f''`, `f^(4)`, `f^(6)` algebraically;
- `mpmath.iv` evaluates every logarithm, arithmetic operation and derivative enclosure with interval arithmetic at 80 decimal digits;
- the sixth derivative is interval-evaluated on the **whole rational panel hull**;
- the signed remainder interval is added explicitly;
- no ordinary floating-point quadrature value is ever promoted to a proof bound.

The main persisted run uses 96 panels **per one-dimensional integral**. A second independent run with 48 panels per integral is also persisted and gives the same strict signs with wider, still tiny, enclosures.

This is a finite directed/interval-arithmetic proof of the displayed scalar inequalities, not an empirical quadrature.

---

## 6. Certified root bracket

Let

\[
a_-=1.7510558011
=\frac{17510558011}{10^{10}}.
\]

The exact legal-support margin is

\[
\frac{29}{50}-\frac1{a_-}
=
\frac{7806182319}{875527900550}>0.
\]

The 96-panel Taylor certificate gives

\[
K(a_-)-1.9728
\in
[3.9582945105146375\times10^{-10},
 3.9582947877705494\times10^{-10}],
\]

so

\[
K(a_-)>1.9728.
\]

At

\[
a_+=1.7510558012,
\]

the exact support margin is

\[
\frac{29}{50}-\frac1{a_+}
=
\frac{1951545587}{218881975150}>0,
\]

and the certificate gives

\[
K(a_+)-1.9728
\in
[-5.1711797582915033\times10^{-10},
 -5.1711794810355888\times10^{-10}],
\]

so

\[
K(a_+)<1.9728.
\]

### Uniqueness

On the repaired legal range, the local saving satisfies `Delta(L)>=0`. Moreover the crude rigorous bound

\[
0\le h(u)\le\frac{\log3}{4}
\]

implies

\[
\Delta(L)
\le
\frac{75\log3}{19}
<
\frac{200}{29}
<
\frac4L
\qquad
\left(\frac12\le L<\frac{29}{50}\right).
\]

Hence the integrand defining `K(a)` is strictly positive. Since `tau(a)=(a-1)/a` is strictly increasing, `K(a)` is strictly decreasing for fixed legal `a` in this range.

The endpoint sign change therefore encloses the unique crossing:

\[
\boxed{1.7510558011<a_*<1.7510558012.}
\]

Classification: **finite_verified** for the endpoint evaluations plus **proved_lemma** for strict monotonicity.

---

## 7. Certified point `a=1.752`

At

\[
a=\frac{219}{125}=1.752,
\qquad
U=\frac{125}{219},
\]

the exact support margin is

\[
\frac{29}{50}-U
=\frac{101}{10950}>0.
\]

The 96-panel certificate gives

\[
E(1.752)
\in
[0.1678909559862178297505,
 0.1678909559862178602073]
\]

and

\[
K(1.752)
\in
[1.9641848641429710500491,
 1.9641848641429710805059].
\]

Therefore

\[
1.9728-K(1.752)
\in
[0.0086151358570289194941,
 0.0086151358570289499509].
\]

In particular,

\[
\boxed{
1.9728-K(1.752)
>0.0086151358570289194941>0.
}
\]

The 48-panel cross-check independently retains the weaker but still ample lower margin

\[
1.9728-K(1.752)>0.0086151358570274707791.
\]

Classification: **finite_verified**.

---

## 8. Persisted certificate artifacts

- `interval_taylor_certificate.py`
  - SHA-256 `2fb132827631458b7111cd091107bc1509188279200c58d9e221a1b0d73d3454`
- `interval_taylor_certificate.txt` — 96-panel main certificate
  - SHA-256 `7cdcfa674c77d11881d1cc2d0b69e6ae94a0945948a24e9a9599c05b9a6cbabf`
- `interval_taylor_crosscheck_48.txt` — independent panel-count cross-check
  - SHA-256 `7c24f8290f1e860227125c2bfd19e7d3b6e0d707bad4700dea6fbcd4c9f99388`

Both output files end with

`G896_INTERVAL_TAYLOR_CERTIFICATE=PASS`.

---

## 9. Sign, one-count and fixed-target firewall

G896 performs only the scalar coefficient certification after the repaired analytic architecture has produced the explicit positive bad-semiprime integrand. It does not re-expand or reuse any internal Möbius, kappa, Heath--Brown, root-number, or lower-sieve sign.

Accordingly:

- no sign erased by an absolute discrepancy norm is resurrected in this calculation;
- no new representation is introduced, so physical semiprime one-count is unchanged;
- the coefficient is normalized in the same `C(N)N/(log N)^2` units as the `1.9728` comparison constant;
- no average over Goldbach targets is taken;
- the surrounding analytic statement remains for one arbitrary fixed sufficiently large even `N`.

The only numerical operation is evaluation of an explicit scalar functional already downstream of those sign/one-count firewalls.

---

## 10. Claim-status ledger

| Claim | Status |
|---|---|
| true repaired support `1/2<=L<29/50` with compact-endpoint qualification | **proved project input: frozen G851 + hostile G894 repair** |
| six-integral reversal of `E(a)` | **proved_lemma** |
| Taylor-panel enclosure and sixth-derivative remainder formula | **proved_lemma** |
| 96-panel directed interval execution | **finite_verified** |
| independent 48-panel cross-check | **finite_verified** |
| `K(1.7510558011)>1.9728` | **finite_verified** |
| `K(1.7510558012)<1.9728` | **finite_verified** |
| strict decrease of `K(a)` on the legal root neighborhood | **proved_lemma** |
| `1.7510558011<a_*<1.7510558012` | **finite_verified + proved monotonicity** |
| `1.9728-K(1.752)>0.0086151358570289194941` | **finite_verified** |
| Runbo Li fixed-target `1.9728` lower coefficient | **literature; primary published theorem** |
| complete end-to-end Proposition `(1+a)` implication | **not re-audited in G896; delegated to the dedicated end-to-end gate** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

G896 supplies the requested independent numerical certification. The full repaired coefficient is legally evaluated at the root because its entire `L` interval stays a fixed positive distance below `29/50`. A new directed interval implementation based on integrated sixth-order Taylor enclosures, rather than Simpson quadrature, proves

\[
\boxed{1.7510558011<a_*<1.7510558012}
\]

and at the simple point

\[
a=1.752
\]

proves the explicit coefficient reserve

\[
\boxed{
1.9728-K(1.752)>0.0086151358570289194941.
}
\]

This independently confirms the scalar optimization while respecting G894's endpoint/support repair. It does not claim that the original Bado preprint is correct verbatim, and it does not prove binary Goldbach.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
