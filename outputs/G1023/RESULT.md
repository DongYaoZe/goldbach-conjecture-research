# G1023 RESULT — independent outward interval certificate for the third-Buchstab crossing

Date: 2026-09-02
Target: one fixed adversarial sufficiently large even integer `N` throughout.
Goldbach status: **OPEN**.

## Executive verdict

\[
\boxed{\textbf{PASS}}
\]

G1023 independently recomputes the Route426 / repaired Route417 base scalar coefficient, the frozen G960 source-shrunk two-prime safe core, and the explicit physically disjoint third-prime core proposed in G962. The task-owned numerical certificate does **not** import the G959, G960, or G962 numerical scripts. It reconstructs the formulas and performs fresh outward interval enclosures.

The requested bracket is certified:

\[
\boxed{1.75105467530<a_{23,\mathrm{core}}<1.75105467531.}
\tag{0.1}
\]

A tighter 1024-panel outward re-evaluation of the same explicit cores gives

\[
\boxed{
1.7510546753009446
<a_{23,\mathrm{core}}
<1.7510546753009447.}
\tag{0.2}
\]

Hence the strongest explicit safe point certified by G1023 **using exactly these same disjoint cores** is

\[
\boxed{a=1.7510546753009447.}
\tag{0.3}
\]

The improvement relative to the promoted Route426 point `1.7510548` is

\[
1.7510548-1.7510546753009447
=1.246990553\times10^{-7}.
\]

The numerical sharpening in (0.2) comes from a tighter outward enclosure of the already source-shrunk G960 core; it is not a new physical Buchstab region.

G1023 is an independent **interval/scalar gate**. It does not claim a proof of binary Goldbach. The fixed-target representation consequence uses the already frozen Route426/G960 endgame plus the independently rechecked disjoint third-layer source/sign geometry below.

---

## 1. Evidence and provenance boundary

Task packet: `tasks/G1023.md`.

Frozen positive project inputs re-opened before use:

- **G959** independent Route417 interval engine, frozen RESULT SHA-256
  `d8aa90ac9d0e78caa78bd653fbae34f8f42906129b7524408b46e7739124f0d4`;
- **G960** source-shrunk two-Buchstab fixed-`N` theorem gate, frozen RESULT SHA-256
  `988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52`.

G1023 did **not** import either certificate implementation into its task-owned computation; their frozen results are comparison/provenance inputs only.

At the dependency gate, **G962 was not frozen and had no `RESULT.sha256` sidecar**. Its RESULT hash at inspection was

`ae20e32b02fedc32a3cc5b70d3d82da39a2daf6e44208eb6feb9f69d46d45413`.

Therefore G962 was treated as a **provisional candidate specification** of the third-prime box and formula. G1023 independently rechecked the primary Lichtman source formula, exact source margins, physical disjointness, sieve-parameter ranges, and the numerical third-core lower bound before using it.

No target averaging is used.

---

## 2. Primary/current source gate

### 2.1 Lichtman

Primary local archive:

`literature/lichtman_2309.08522_source.tar`

SHA-256

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.

The primary TeX was opened directly. Load-bearing statements rechecked:

1. Proposition 5.2 / `proposition:MainProp`: three modulus blocks `Q_1,Q_2,Q_3`, 1-bounded coefficient arrays, literal negative epsilon reserves, and uniformity in the growing residue.
2. The anatomy function
   \[
   \vartheta(t)=\min\left\{\frac{1+t}{2},\frac{32-34t}{39},\frac{57}{64}-\frac{3t}{2}\right\}
   \tag{2.1}
   \]
   after setting the Goldbach residue exponent to one and spectral exponent to `7/32`.
3. Proposition `piecewiseeta`, especially the complete top-three-prime source formula
   \[
   \begin{aligned}
   \vartheta(t_1,t_2,t_3)=\max\{&\vartheta(t_1),\vartheta(t_2),\vartheta(t_1+t_2),\vartheta(t_1+t_2+t_3),\\
   &w(t_1,t_2,t_3),w(t_1,t_3,t_2),\\
   &\psi(\vartheta(t_1+t_3),t_1+2t_2+t_3),\\
   &\psi(\vartheta(t_2+t_3),2t_1+t_2+t_3)\}.
   \end{aligned}
   \tag{2.2}
   \]

A current arXiv status check on 2026-09-02 still exposed the 30 Aug 2023 record and no later revision/correction/withdrawal affecting the used statement.

### 2.2 Linear sieve

Primary published text: Kaisa Matomäki and Sebastian Zuniga–Alterman, *Weighted sieves with switching*, *Math. Proc. Cambridge Philos. Soc.* 179 (2025), 351–372, DOI `10.1017/S0305004125000258`.

Local extracted text used in the audit has SHA-256

`17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`.

The source gives

\[
(sF(s))'=f(s-1),\qquad (sf(s))'=F(s-1),
\tag{2.3}
\]

and on `2<=s<=4`,

\[
\frac{f(s)}{2e^\gamma}=\frac{\log(s-1)}s.
\tag{2.4}
\]

The Cambridge publication page remained live on 2026-09-02; no correction or withdrawal affecting these standard formulas was found.

### 2.3 Fixed-target lower count

The Romanian Academy 2026 contents page remained live on 2026-09-02 and lists Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, in *Mathematical Reports* 28(78), nos. 1–2 (2026). The frozen Route426/G960 endgame uses its published fixed-target `1.9728` lower theorem. G1023 does not re-prove Li's numerical lower theorem.

---

## 3. Base coefficient independently reconstructed

G1023 reconstructs the repaired Route417 scalar coefficient directly as the same six explicit one-dimensional integrals used in the frozen architecture. With `U=1/a`,

\[
K_{417}(a)=K_0(a)-E_+(a)+E_-(a),
\qquad
K_0(a)=4\bigl(2-a-\log(a-1)\bigr),
\tag{3.1}
\]

with the branch splits at

\[
\frac19,\quad \frac{25}{128},\quad \frac{19}{96},\quad
\frac15,\quad\frac29,\quad\frac13
\]

and moving endpoints `2/a-1` and `2-a`.

`outputs/G1023/certificate.py` evaluates all six pieces by exact-rational-panel composite Simpson quadrature with an outward fourth-derivative remainder. No ordinary point quadrature is used as the proof of the root sign.

The base coefficient is strictly decreasing on this compact legal neighborhood by the already proved positive-local-coefficient representation; G1023 uses that monotonicity only after both endpoint signs are interval certified.

---

## 4. Independent source-shrunk G960 two-prime core

Fix the source epsilon exactly as in the promotion-grade G960 repair:

\[
\varepsilon=10^{-10},\qquad \vartheta_*(t)=\vartheta(t)-20\varepsilon.
\tag{4.1}
\]

Use the same explicit `10 x 10` inscribed rectangle core inside

\[
\frac19\le s\le\frac{147}{1280},
\qquad
\frac{1-s}{11}\le v\le\frac{25}{128}-s.
\tag{4.2}
\]

The retained exact rectangle area is independently recovered as

\[
\boxed{\frac{90601}{16220160000}.}
\tag{4.3}
\]

The source-shrunk upper-sieve arguments are

\[
u_{0,\varepsilon}(s,v)=\frac{1-s-2v-40\varepsilon}{2v},
\qquad
u_{1,\varepsilon}=u_{0,\varepsilon}+\frac12.
\tag{4.4}
\]

The outer `L` weight is

\[
W_\varepsilon(s)=
\log\frac{1+s-40\varepsilon}{1-s+40\varepsilon}.
\tag{4.5}
\]

Using the published upper-sieve branch and a fresh 32-panel inner integral, G1023 certifies

\[
\boxed{
\begin{aligned}
E_{2,\mathrm{core}}\in[
&0.00001024738271627110223822033526859\ldots,\\
&0.00001024738535466212714318005016511\ldots].
\end{aligned}}
\tag{4.6}
\]

This is **compatible with** G960's wider frozen interval

\[
[1.0247342540627665\ldots,1.0247486709284282\ldots]\times10^{-5};
\]

G1023 merely resolves the same safe core more tightly.

Take the strict rational truncation

\[
\boxed{
S_2=
\frac{51236913581355511}{5000000000000000000000}
=1.02473827162711022\times10^{-5},}
\tag{4.7}
\]

which is below the lower endpoint in (4.6).

---

## 5. Independent third-prime source geometry

Use the explicit box

\[
\mathcal B=\left\{(s,v,w):
\frac{223}{2000}\le s\le\frac9{80},\quad
\frac{997}{10000}\le v\le\frac{1001}{10000},\quad
\frac{947}{10000}\le w\le\frac{951}{10000}
\right\}.
\tag{5.1}
\]

The ordering is physical:

\[
s>v>w.
\tag{5.2}
\]

G1023 directly checks the complete primary-source formula (2.2), not only an eight-subset heuristic. On every corner of the box the winning source term is

\[
\boxed{
\psi(\vartheta(v+w),2s+v+w)=\vartheta(v+w),}
\tag{5.3}
\]

with exact gap to the next source term

\[
\boxed{\frac{127}{8000}>0.}
\tag{5.4}
\]

Thus the improved third-stage distinguished block is `Q_2=pq`.

Before inserting the improvement, the old source-shrunk two-exposed level covers **every** physical third prime `0<w<v`. The exact worst margin is

\[
\boxed{
\vartheta(s+v)-20\varepsilon-(s+3v)
\ge\frac{79462499}{500000000}>0.}
\tag{5.5}
\]

The improved `Q_2=pq` gate has margin

\[
\boxed{
\vartheta(v+w)-20\varepsilon-(2s+v+w)
\ge\frac{88699999}{500000000}>0.}
\tag{5.6}
\]

and the new-minus-old level gain is

\[
\boxed{\frac{187}{8000}>0.}
\tag{5.7}
\]

The third lower-sieve arguments remain in the correct explicit branch:

\[
2<u_0<u_1<4.
\tag{5.8}
\]

Their exact corner ranges are

\[
\frac{132012499}{47550000}
\le u_0\le
\frac{133962499}{47350000},
\tag{5.9}
\]

\[
\frac{144949999}{47550000}
\le u_1\le
\frac{145649999}{47350000}.
\tag{5.10}
\]

Since

\[
h(u):=\frac{\log(u-1)}u
\]

is increasing on `[2,4]`, the third-layer correction is pointwise positive.

---

## 6. Physical disjointness, one-count, and signs

The retained G960 core satisfies

\[
v\le\frac{25}{128}-s,
\]

whereas the new box starts strictly above that wall:

\[
\boxed{
v_0+s_0-\frac{25}{128}=\frac{1271}{80000}>0.}
\tag{6.1}
\]

Thus `S_2` and the third-layer core are physically disjoint. Their savings may be added; no same physical Buchstab branch is credited twice.

The nested physical signs remain

\[
-S_\ell+S_{\ell p}-S_{\ell p q}.
\tag{6.2}
\]

The old level first reconstructs the complete third-prime family by (5.5). On the favorable box, increasing the legal lower-sieve level for the negative third layer increases the lower bound for `S_{ell p q}`; because that positive count is subtracted from the positive second layer, the second-layer upper bound decreases and the final bad coefficient decreases. No sign is recreated after an absolute-value/discrepancy theorem.

After packet-freezing the running third cutoff, residual sieve factors lie below `q<p<ell`; hence the three largest exposed prime factors recover `ell,p,q` uniquely. There is no factor `2`, `3`, or `3!` multiplicity.

The packet `+1` exponents remain power-saving:

\[
s+2v\le\frac{3127}{10000}<1,
\qquad
s+v+2w\le\frac{1007}{2500}<1.
\tag{6.3}
\]

These are analytic support/error checks, not target averaging.

---

## 7. Independent third-core interval

Using only exact rational geometry plus outward elementary logarithms, G1023 obtains

\[
\boxed{
\begin{aligned}
E_{3,\mathrm{core}}\in[
&0.0000000309735919547775327217465259987042659\ldots,\\
&0.0000000309735919547775327217465259987042659\ldots].
\end{aligned}}
\tag{7.1}
\]

Take the strict rational truncation

\[
\boxed{
S_3=\frac{12389436781911}{400000000000000000000}
=3.09735919547775\times10^{-8}.}
\tag{7.2}
\]

Therefore the total independently safe same-core subtraction is

\[
\boxed{
S=S_2+S_3
=\frac{102783563082258797}{10^{22}}
=1.02783563082258797\times10^{-5}.}
\tag{7.3}
\]

---

## 8. Requested root bracket

Define the conservative scalar function

\[
F(a)=K_{417}(a)-1.9728-S.
\tag{8.1}
\]

At

\[
a_-=1.75105467530
\]

G1023 certifies

\[
F(a_-)>8.6176940\times10^{-12}>0.
\tag{8.2}
\]

At

\[
a_+=1.75105467531
\]

it certifies

\[
F(a_+)<-8.2667733\times10^{-11}<0.
\tag{8.3}
\]

All support conditions are strict at both endpoints, including

\[
1/a<29/50,
\qquad
2/a-1>147/1280,
\qquad
a<160/89.
\tag{8.4}
\]

Hence the task-requested bracket (0.1) is independently certified.

---

## 9. Tight same-core bracket

A separate task-owned script `refine_root.py` reruns only the base six-integral coefficient with **1024 exact-rational Simpson panels** while keeping the safe rational `S_2,S_3` fixed.

At

\[
a_L=\frac{8755273376504723}{5000000000000000}
=1.7510546753009446,
\]

it certifies

\[
\boxed{
F(a_L)\in
[2.3461473145\times10^{-16},
 8.2247270812\times10^{-16}]>0.}
\tag{9.1}
\]

At

\[
a_U=\frac{17510546753009447}{10000000000000000}
=1.7510546753009447,
\]

it certifies

\[
\boxed{
F(a_U)\in
[-6.7833393384\times10^{-16},
 -9.0475957168\times10^{-17}]<0.}
\tag{9.2}
\]

The intervals are disjoint from zero. Therefore

\[
\boxed{
1.7510546753009446<a_{23,\mathrm{core}}<1.7510546753009447.}
\tag{9.3}
\]

Because smaller `a` is the stronger restricted-Goldbach statement and `F` is decreasing here, the smallest decimal point proved to be on the favorable side by this certificate is the upper endpoint

\[
\boxed{a=1.7510546753009447.}
\tag{9.4}
\]

No claim is made that (9.3) is the globally optimal threshold available from all two-/three-Buchstab cells. It is the crossing for these explicit disjoint cores and these conservative rational lower bounds.

---

## 10. Fixed-target consequence and status

Frozen G960 already supplies the fixed-`N` bridge from a strict coefficient gap below `1.9728` to the representation

\[
N=P+rq,
\qquad r\le q^{a-1},
\]

with `P,q` prime and `r=1` or prime, after source-epsilon payment, moving-cutoff freezing, deweighting, endpoint cleanup, one-count, and singular-series normalization.

G1023 changes only the bad-semiprime upper coefficient by adding the independently checked, physically disjoint third-layer saving. The support inequalities are strictly valid at (9.4). Consequently the same endgame gives the **candidate promotion-grade internal restricted-Goldbach point**

\[
\boxed{
N=P+rq,\qquad r\le q^{0.7510546753009447}
}
\tag{10.1}
\]

for every sufficiently large fixed even `N`, conditional only on the same published/frozen inputs as Route426 plus the explicit source/sign lemmas rechecked in Sections 5–7.

The appropriate scope is crucial:

- **proved/finite-verified:** the scalar interval inequalities and root signs;
- **proved lemma / source-dependent:** the disjoint third-layer source geometry, sign chronology and exact margins stated above;
- **frozen project theorem input:** Route426/G960 fixed-target endgame;
- **literature input:** Lichtman, standard linear sieve, Runbo Li lower theorem;
- **not claimed:** a globally optimized multi-Buchstab frontier;
- **not claimed:** binary Goldbach.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 11. Reproducibility artifacts

Task-owned files:

- `certificate.py` — independent base + two-prime + third-prime outward certificate;
- `certificate.txt` — recorded requested-bracket run;
- `refine_root.py` — independent 1024-panel tight root gate;
- `refine_root.txt` — recorded tight-root output;
- `TRACE.md` — provenance and execution trace.

No Lean/lake command was run. No push was performed.

## Final classification

\[
\boxed{\textbf{G1023: PASS}}
\]

The requested G962-scale bracket survives independent recomputation and sharpens, on the same explicit disjoint cores, to

\[
\boxed{1.7510546753009446<a_{23,\mathrm{core}}<1.7510546753009447.}
\]

The strongest safe explicit decimal point certified by this task is

\[
\boxed{1.7510546753009447.}
\]

Binary Goldbach remains open.
