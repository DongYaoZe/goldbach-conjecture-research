# G835 RESULT — matched-long H4 actual-conductor corridor integration

Date: 2026-09-01
Durable child: `goldbach-g835-260901`
Logical session: `s_89688ae9f24cf55983a2060b`

## Verdict

**POSITIVE AGGREGATE CORRIDOR THEOREM FOR THE MATCHED-LONG CONTOUR REMAINDER; THE MATCHED RESIDUE SURVIVES. H4 and Goldbach remain OPEN.**

G835 integrates the rowwise actual-conductor contour theorem of frozen G784 with the full hostile-certified matched-long H4 `h,lambda,tau`/localizer family. The main point is that the restoration from one row to the complete physical family costs only a fixed power of `L=log N`, not an unspecified `N^{o(1)}` factor. Consequently the rowwise arbitrary-log remainder can be promoted to an aggregate arbitrary-log remainder after requesting finitely many extra logarithms.

Write

\[
L:=\log N,\qquad \ell:=\log L.
\]

Let `chi_*` be the synchronized primitive real exceptional character of conductor `q_*`, when it exists, with simple zero `beta_*`. On the matched coherent branch

\[
\boxed{
 r_h^*:=\frac{q_*}{(q_*,c_h)}\in\{1,2\}
}
\tag{835.1}
\]

and after the projector and long-`n` exceptional residues have been legally extracted, the remaining long moving coefficient is

\[
\mu(v)\chi_*(v),\qquad (v,C)=1,
\]

with the literal endpoint, gcd mask, factor/product/ratio localizers, one-count data and material `tau` kernel retained in the physical row weight.

For every final requested logarithmic accuracy `A>0`, there is a fixed constant `C_A^\sharp` depending also on the fixed physical smooth/tensor budget such that the complete matched-long contribution from rows satisfying

\[
\boxed{
\log V\ge C_A^\sharp\bigl(\ell^2+\log q_*\bigr)
}
\tag{835.2}
\]

admits the source-legal third-pole extraction row by row, and after restoring the full matched family the total contour **remainder** is

\[
\boxed{
O_A\!\left(XY L^{-A}\right).
}
\tag{835.3}
\]

The extracted main is the corrected G732/G784 matched third residue with

\[
\boxed{
\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)},
\qquad
G_C(s)=\prod_{p\mid C}(1-\chi_*(p)p^{-s})^{-1}.
}
\tag{835.4}
\]

This residue is **not** deleted by G835. On the coherent support `G_C(beta_*)>0`; the reciprocal derivative is bounded rather than zero; the physical sign identity has already consumed the apparent `mu(h)` sign; and the hostile-certified target-sharing recombination does not give a universal annihilation of the exceptional pole.

Thus G835 promotes G784 from a row theorem to a genuine whole-family **corridor theorem for the remainder**, but it does not prove cancellation of the exceptional matched main.

---

## 1. Certified starting point and sign chronology

The hostile-certified matched-long coordinate uses

\[
u=hv,\qquad h=(u,\operatorname{rad}C),\qquad (v,C)=1,
\]

and

\[
g_h=(Bh,C)=h t_h,
\qquad
a_h=B/t_h,
\qquad c_h=C/(h t_h).
\]

The exact physical sign identity is

\[
\boxed{
\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).
}
\tag{835.5}
\]

Therefore no independent `mu(h)` sign remains available for later cancellation. G835 never reuses a sign after a positive estimate.

The matched primitive-label condition is precisely (835.1). G716 hostile-certifies that genuinely nonprincipal dangerous-mask components change the moving primitive label and therefore cannot contribute to the matched `(chi_*,chi_*)` double/triple pole. Label-preserving principal/parity mask factors remain as a finite multiplier in the row weight.

The completed target-coprime moving series is exactly

\[
\sum_{(v,C)=1}\frac{\mu(v)\chi_*(v)}{v^s}
=\frac{G_C(s)}{L(s,\chi_*)}.
\tag{835.6}
\]

This is a completed-series identity only; the physical localized contour is justified by G784, not by replacing a finite physical block with an Euler product.

---

## 2. Actual-conductor row theorem used by G835

Frozen G784 proves the following. For a Mellin-admissible row weight `J=J_{h,lambda,tau}` supported on `v\asymp V`, with fixed-order normalized Mellin seminorms bounded by a fixed power of `L`, one has

\[
\begin{aligned}
&\sum_{(v,C)=1}\mu(v)\chi_*(v)J(v)\\
&\quad=
\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)}
\int_0^\infty J(v)v^{\beta_*-1}\,dv
+O_{A'}\!\left(\mathcal S_JV^{\beta_*}L^{-A'}\right)
\end{aligned}
\tag{835.7}
\]

provided

\[
\log V\ge C_{A'}\bigl(\ell^2+\log q_*\bigr).
\tag{835.8}
\]

The proof uses the current Benli--Goel--Twiss--Zaman explicit Deuring--Heilbronn theorem at the **actual modulus `q_*`**, not the much larger global synchronization cutoff. Its usable shift is

\[
\Delta_*\asymp
\min\left\{\ell^{-1},\frac{\ell}{10\log q_*+\log(2H)+107}\right\},
\tag{835.9}
\]

for fixed Mellin height `H=L^D`, after the target Euler and convexity costs are capped at fixed-polylog size.

G835 independently rechecked the current cached primary v3 source formula: for `q>400000`, `T>=4`, the explicit corollary uses

\[
c_1=10,\qquad c_2=1,\qquad c_3=107,\qquad c_4=1/16.
\tag{835.10}
\]

The primary source also supplies the primitive-character Phragmen--Lindelof bound used in G784. No corrected/withdrawn theorem is used positively here.

The independent strict-blind duplicate G830 was not frozen during the G835 analysis, so G835 does **not** describe G784 as G830-certified. Instead, G835 directly rechecked the theorem-facing primary constants and uses G784 as frozen/hash-valid project evidence.

---

## 3. Restoring the complete `h` family costs only one fixed logarithm

This is the main new integration step.

For every squarefree physical `u`, the split

\[
u=hv,\qquad h=(u,\operatorname{rad}C)
\]

is unique. On an outer dyadic block `u\asymp X`, a fixed `h` has

\[
v\asymp V_h\asymp X/h
\]

up to the fixed dyadic constants. There is no separate multiplicity attached to `g_h`: once `h` is fixed,

\[
g_h=(Bh,C)
\]

is deterministic.

Hence the natural absolute length restoration obeys

\[
\sum_{h\mid\operatorname{rad}C}V_h
\ll X\sum_{h\mid\operatorname{rad}C}\frac1h.
\tag{835.11}
\]

The divisor sum factors as

\[
\sum_{h\mid\operatorname{rad}C}\frac1h
=\prod_{p\mid C}\left(1+\frac1p\right).
\tag{835.12}
\]

A completely elementary bound sufficient at logarithmic precision is

\[
\prod_{p\mid C}\left(1+\frac1p\right)
\le\sum_{d\le C}\frac1d
\le1+\log C
\ll L.
\tag{835.13}
\]

Therefore

\[
\boxed{
\sum_h V_h\ll XL.
}
\tag{835.14}
\]

This replaces the forbidden bookkeeping phrase “`N^{o(1)}` many `h` states” by an explicit fixed-log reciprocal restoration. It is enough for arbitrary-log promotion: ask the row theorem for one extra logarithm, plus the other fixed physical budgets below.

No cancellation from `mu(t_h)` is used in (835.11)--(835.14); the restoration is absolute.

**Classification:** `proved_lemma`.

---

## 4. `tau`, localizer and one-count restoration

The remaining physical family does not introduce a super-polylogarithmic loss.

### Material `tau`

Hostile-certified Route278/G609 reduces the material frequency to

\[
L^{-J}\le |\tau|\le L^D
\tag{835.15}
\]

for fixed `J,D` chosen from the requested precision. The central and far-tail bands are already arbitrary-log negligible. The middle-band integration length is at most `O(L^D)`.

### Mixed physical localizers

G609 proves that the actual smooth factor/ratio cell has fixed-polylog mixed seminorms in both the ratio coordinate and the physical product variable `m=C-Bun`. In particular, after restriction to a fixed `h,lambda,tau` row and after the legal `x` integration, ordinary subdivision gives a Mellin-admissible `v` weight with a fixed-polylog seminorm budget. A non-smooth moving breakpoint must be subdivided first; G835 does not ignore such a breakpoint.

### One-count chronology

The H4 outer variable is counted physically once. The gcd data are deterministic functions of the physical tuple, rather than independent summed families. Label-preserving mask factors and the exact parity/`r_h^*=1,2` states remain inside the row coefficient. Any fixed tensor/Vaughan/localizer subdivision cost is a fixed power `L^{C_{\rm phys}}` by the maintained H4 architecture.

Therefore the full restoration from row error to aggregate error costs

\[
L^{C_{\rm rest}}
\tag{835.16}
\]

for some fixed finite `C_rest` depending only on the chosen physical smooth/tensor budget and requested material truncation exponents, not on `N` as a growing exponent.

Given a desired final exponent `A`, invoke G784 rowwise with

\[
A':=A+C_{\rm rest}+3.
\tag{835.17}
\]

Increasing the requested row accuracy merely changes the fixed corridor constant in (835.8). Renaming that enlarged constant gives (835.2), and summing/integrating the errors gives (835.3).

**Classification:** `proved integration theorem` from hostile-certified fixed-polylog H4 restoration plus frozen G784.

---

## 5. Exact aggregate corridor theorem

Let `mathcal H_corr(A)` be the set of populated matched-long physical rows satisfying:

1. the matched primitive-label/coherence condition `r_h^* in {1,2}`;
2. all literal H4 squarefree, gcd, endpoint, factor/product/ratio and one-count restrictions;
3. the row has been subdivided into a genuinely Mellin-admissible smooth cell;
4. its physical target-coprime length satisfies
   \[
   \log V_h\ge C_A^\sharp(\ell^2+\log q_*).
   \tag{835.18}
   \]

Then the portion of the localized matched double-residue functional supported on `mathcal H_corr(A)` equals its corrected third-residue functional plus

\[
\boxed{O_A(XY L^{-A}).}
\tag{835.19}
\]

All physical `h,lambda,tau` and localizer data remain inside the extracted main. There is no target average.

This is the strongest theorem G835 can certify from the current ingredients.

---

## 6. Is the corridor a nonempty part of the physical branch?

Two distinct statements must not be conflated.

### 6.1 Scale corridor is genuinely nonempty for sufficiently low/medium actual conductor

The inherited physical maximum satisfies

\[
\boxed{
\log V=O_A(\ell^4).
}
\tag{835.20}
\]

Therefore the interval of possible scales satisfying (835.18) is nonempty whenever, with enough constant slack,

\[
\boxed{
\log q_*\lesssim_A \ell^4.
}
\tag{835.21}
\]

For example, if `q_*<=L^K` for a fixed `K`, then `log q_*=O(ell)` and the sufficient threshold in (835.18) is only `O_A(ell^2)`, far below the allowed maximum `O_A(ell^4)`. Thus the theorem is not a vacuous asymptotic inequality: it defines a genuine low/medium-conductor, sufficiently-long scale corridor.

### 6.2 But current H4 geometry does not force a populated row into it for every fixed adversarial target

The target-sharing split can make

\[
V_h=X/h
\]

arbitrarily short; hostile-certified short-`v` work explicitly allows `V=O(1)` and even populated singleton behavior. There is no current theorem saying that every fixed adversarial even `N` with an exceptional matched branch must also contain positive physical mass at a scale satisfying (835.18).

Hence G835 proves a **conditional component deletion by physical row location**, not a uniform positive proportion of the entire matched-long branch for every target.

Likewise, when

\[
\log q_*\gg_A\ell^4,
\tag{835.22}
\]

the physical upper bound (835.20) makes the G784/G835 corridor empty. Such high-conductor states remain open.

**Classification:** scale nonemptiness `proved`; target-by-target population `open / not implied`.

---

## 7. No fixed-power deletion follows from this contour architecture

Inside the corridor the contour gain is

\[
\exp(-c\Delta_*\log V).
\tag{835.23}
\]

The corridor is arranged so that this beats every prescribed fixed power of `L`. But the physical outer length is only subpower in `N`:

\[
\log V=O(\ell^4)=o(L).
\tag{835.24}
\]

Also `Delta_*<=O(1/ell)`. Hence uniformly on the whole physical branch

\[
\Delta_*\log V=O(\ell^3)=o(L).
\tag{835.25}
\]

A fixed `N^{-eta}` saving would require an exponent comparable to `eta L`, which (835.25) cannot supply. Thus this architecture gives arbitrary fixed logarithmic / superlogarithmic decay on sufficiently favorable rows, but **not a uniform fixed power of `N`**.

This is a quantitative limitation, not merely missing bookkeeping.

**Classification:** `proved no-go for fixed-N-power saving from this contour displacement alone`.

---

## 8. The matched residue cannot be declared negligible

The whole-family contour theorem (835.19) says

\[
\text{matched corridor}=
\text{corrected third residue}+\text{arbitrary-log error}.
\]

It does not say that the first term is small.

The reasons are structural:

1. `G_C(beta_*)>0` on the relevant completed target-coprime factor;
2. `1/L'(beta_*,chi_*)` is bounded, not zero;
3. `L'(beta_*-2i tau,chi_*)` is at most fixed-polylog on the material band, but is not identically zero;
4. the exact physical sign identity (835.5) leaves `mu(v)mu(t_h)` and spends the apparent `mu(h)`;
5. hostile-certified Route288 shows that the bare target-sharing reassembly does not algebraically annihilate the exceptional `E/L` direction;
6. the actual localizers depend on `h`, so no new exact physical sign-reversing involution appears in the aggregate restoration performed here.

Accordingly the extracted residue remains an explicit matched exceptional main that requires a new signed aggregate theorem or an exact physical recombination theorem.

---

## 9. What remains after G835

G835 removes one ambiguity from the H4 exceptional frontier.

Previously the rowwise G784 theorem still had to be integrated against the full physical matched-long family without accidentally losing the arbitrary-log gain to state multiplicity. G835 proves that this restoration is legal on the corridor.

The remaining matched exceptional difficulties are now sharply separated:

1. **low/medium conductor + sufficiently long smooth rows:** third contour is legal; only the extracted matched residue remains;
2. **short/finitely localized `v`:** no third continuous pole is legal; retain the finite exceptional main;
3. **high actual conductor relative to physical length:** the G784/G835 contour corridor is unavailable;
4. **aggregate residue cancellation/control:** open even inside the corridor.

Therefore no whole matched-long deletion, no H4 closure, and no binary Goldbach proof follows.

---

## 10. Claim-status ledger

| Claim | G835 status |
|---|---|
| synchronized exceptional primitive label | hostile/source-certified Route357 input |
| matched mask-label deletion | hostile-certified G716 ancestry |
| completed third series `G_C/L` and corrected residue | maintained/frozen G732 input |
| G784 rowwise actual-conductor theorem | frozen/hash-valid input; primary constants independently rechecked |
| G830 independent duplicate | **not available/frozen during G835 analysis; not used positively** |
| `h`-family reciprocal restoration `sum_h V_h << XL` | **proved_lemma** |
| material `tau` integration costs fixed log | hostile-certified Route278/G609 input |
| physical localizer/tensor seminorm restoration fixed-polylog | hostile-certified input |
| full-family corridor remainder `O_A(XY L^-A)` | **proved integration theorem** |
| scale corridor nonempty for low/medium `q_*` | **proved scale consequence** |
| every adversarial target has populated mass in corridor | **NO / open** |
| fixed `N^-eta` saving from this contour architecture | **NO / proved scale no-go** |
| matched third residue deleted | **NO** |
| high-conductor rows deleted | **NO / open** |
| short exceptional branch deleted | **NO / open** |
| whole matched-long branch deleted | **NO / open** |
| H4 | **OPEN** |
| binary Goldbach conjecture | **OPEN** |

---

## 11. Provenance

Frozen/hash-valid project inputs checked during G835:

- protocol `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- G716 RESULT: `c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371`;
- G732 RESULT: `21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258`;
- G784 RESULT: `47fb100e9492a5f1c9d1354a4916a3477d1771fda474fb5d744a42ab1aff8b4e`;
- hostile-certified Route278: `38e4d89bea102da4ed496c7a4a9b89406ee570a193298c2a1eb09937998b312a`;
- hostile-certified Route288: `cbaca321fa4f357f70b7760badd6e92d9220435c775ac978ef9b03caf30cda89`;
- hostile/source-certified Route357: `830cfb331f0b9a01c9cdc85348e4b4928364e5b431c805bc9cbcbaf15efa27e0`;
- maintained Route374: `c37e3b6b515db8d0c7532432ddbfecdfa2b0f177f92de9a668ac862ec238cba0`.

Primary source rechecked directly from the cache already stored under `outputs/G784/sources`:

- Benli--Goel--Twiss--Zaman, current arXiv v3 source `main-arxiv-v3.tex`, using Corollary 1.1 with exact constants `(10,1,107,1/16)` and the primitive Phragmen--Lindelof lemma.

No target averaging was used. No Lean/lake command was used. No push was performed. G835 writes only under `outputs/G835`.

## Bottom line

The G784 actual-conductor theorem **does survive restoration of the entire physical matched-long H4 family**. After charging the unique target-sharing `h` split, material `tau`, exact one-count and localizer/tensor budgets by fixed powers of `log N`, one obtains an aggregate third-contour remainder theorem on

\[
\boxed{
\log V\ge C_A^\sharp\bigl((\log\log N)^2+\log q_*\bigr).
}
\]

The scale corridor is genuinely available for sufficiently low/medium actual conductor, but current geometry does not force every adversarial target to populate it. The theorem deletes the **remainder after residue extraction**, not the residue itself, and cannot yield a fixed `N`-power saving because the physical long direction is only subpower in `N`.

**Goldbach remains OPEN.**
