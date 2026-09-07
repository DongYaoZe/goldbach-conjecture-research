# G1022 RESULT — hostile source/interface audit of the G962 third-Buchstab core

Date: 2026-09-02
Target: one fixed adversarial sufficiently large even integer `N` throughout.
Task: `tasks/G1022.md`.
Goldbach status: **OPEN**.

## Executive verdict

There are two verdicts which must be distinguished.

1. **G962 verbatim artifact:**
   \[
   \boxed{\textbf{REPAIR}}
   \]
   because its `verify_core.py` checks the complete Lichtman top-three formula only at the eight corners of a box containing piecewise `min/max/psi` functions. Corner checking is not, by itself, a proof of a whole-box winner. Also, its statement that there are `3^3=27` raw `Q_1/Q_2/Q_3` assignments is only combinatorial bookkeeping; the completeness theorem is Lichtman's source factorization proposition, not the raw count. Finally, G962 itself is presently writable and has no valid `RESULT.sha256`, so G1022 does not use G962 positively as frozen evidence.

2. **The mathematical proposition requested by G1022:** after repairing the whole-box source proof independently and rechecking the remaining interfaces,
   \[
   \boxed{\textbf{PASS WITH EXPLICIT REPAIR}}
   \]
   for the project-internal literature-dependent theorem
   \[
   \boxed{\text{Proposition }(1+1.75105467531).}
   \]

The repaired audit independently proves that on the entire rational third-Buchstab box the unique Lichtman source winner is
\[
\psi\!\bigl(\vartheta(v+w),2s+v+w\bigr)=\vartheta(v+w),
\]
with whole-box gap at least
\[
\boxed{\frac{127}{8000}}.
\]
The literal source epsilon reserves, moving-cutoff sign, one-count, disjointness from frozen G960, third-layer lower-sieve coefficient, scalar normalization and fixed-`N` endgame all survive.

An independent G1022 checker obtains
\[
E_{3,\mathrm{core}}
\in
[3.0973591954777532721746525998704265939875\ldots,
 3.0973591954777532721746525998704265939875\ldots]\times10^{-8},
\]
so the safe truncation
\[
S_3=3.097359195477\times10^{-8}
\]
is valid. Combining it with frozen G960's safe source-shrunk two-prime core and frozen G959's independent Route417 interval engine again gives
\[
\boxed{1.75105467530<a_{23,\mathrm{core}}<1.75105467531.}
\]
At the explicit favorable endpoint `a=1.75105467531`, the normalized coefficient remains below `1.9728` by more than `4.2486e-11`, a fixed positive constant.

This does not prove binary Goldbach.

\[
\boxed{\textbf{Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence gate

G1022 directly read `G962` line by line, but did not promote it as frozen evidence.

Current G962 state at the audit gate:

- `outputs/G962/RESULT.md` SHA-256
  `ae20e32b02fedc32a3cc5b70d3d82da39a2daf6e44208eb6feb9f69d46d45413`;
- no matching `RESULT.sha256`;
- `RESULT.md` is writable.

Therefore every load-bearing third-layer statement below was re-derived in G1022.

Frozen/hash-valid positive project inputs used by G1022:

- **G851**, repaired fixed-`N` source transfer, SHA-256
  `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
- **G856**, repaired Route417/full-support coefficient architecture, SHA-256
  `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`;
- **G959**, independent Route417 interval engine, SHA-256
  `d8aa90ac9d0e78caa78bd653fbae34f8f42906129b7524408b46e7739124f0d4`;
- **G960**, source-shrunk two-Buchstab theorem and complete fixed-`N` endgame, SHA-256
  `988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52`.

At the final G1022 gate, G1021 and G1024 still had no `RESULT.md`; G1023 had a writable result without a valid sidecar. None is used positively.

No target average is introduced.

---

## 2. Primary-source audit

### 2.1 Lichtman

Primary local source:

`literature/lichtman_2309.08522_source.tar`, SHA-256
`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.

G1022 directly re-read the load-bearing TeX:

- Proposition 5.2 (`proposition:MainProp`, source lines 1176--1194), with
  \[
  Q_1<Nx^{-\epsilon},
  \]
  \[
  N^2Q_2Q_3^2<x^{1-8\epsilon},
  \]
  \[
  |a|^\theta NQ_1Q_2^5Q_3^2<x^{2-15\epsilon},
  \]
  \[
  (NQ_3/Q_2)^{2\theta}NQ_1Q_2^5Q_3^2<x^{2-15\epsilon};
  \]
- the anatomy function, lines 1353--1367;
- Proposition `piecewiseeta`, lines 1370--1394;
- the factorization proof, especially cases (i)--(iv), lines 1515--1605;
- modified Iwaniec upper/lower linear-sieve weights, lines 1610--1645;
- the explicit sieve terms, lines 1708--1738.

At Goldbach residue exponent `alpha=1` and spectral exponent `theta=7/32`, the source anatomy is
\[
\vartheta(t)=\min\left\{\frac{1+t}{2},\frac{32-34t}{39},\frac{57}{64}-\frac{3t}{2}\right\},
\]
with balance point
\[
\mu=\frac{25}{128}.
\]

The source top-three formula is exactly
\[
\begin{aligned}
\vartheta(t_1,t_2,t_3)=\max\{&
\vartheta(t_1),\vartheta(t_2),\vartheta(t_1+t_2),\vartheta(t_1+t_2+t_3),\\
&w(t_1,t_2,t_3),w(t_1,t_3,t_2),\\
&\psi(\vartheta(t_1+t_3),t_1+2t_2+t_3),\\
&\psi(\vartheta(t_2+t_3),2t_1+t_2+t_3)\}.
\end{aligned}
\]
In the proof, the final nonconsecutive term is source case (iii), in which the product of the second and third largest exposed primes is the distinguished factor. Thus for ordered `ell>p>q`, the G962 action `Q_2=pq` is a genuine primary-source case, not a guessed assignment.

G1022 also rechecked the source restrictions omitted from the short G962 narrative:

- the top exposed exponent must satisfy `t_1<=mu` for the three-prime enhancement;
- the factorization lemmas require the total level below `5/8`.

Both have fixed room on the chosen box; see Section 4.

A current arXiv check on 2026-09-02 still shows the same 30 Aug 2023 record; no correction or withdrawal affecting the used statement surfaced.

### 2.2 Maynard

Primary local text:

`outputs/G38/maynard_2006.07088.txt`, SHA-256
`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

James Maynard, *Primes in Arithmetic Progressions to Large Moduli II: Well-Factorable Estimates*.

G1022 re-read the triply well-factorable definition and the `Q_1Q_2Q_3` convolution architecture, including Proposition 8.2 in the preserved primary text. The current AMS record lists the published work as *Memoirs of the American Mathematical Society* 306 (2025), no. 1543. No correction or withdrawal affecting the used interface surfaced in the targeted current check.

Maynard supplies the underlying three-block architecture; the sharper anatomy and the actual nonconsecutive `pq` case used here are read from Lichtman's primary source.

---

## 3. The G1022 repair: prove the source winner on the whole box

Use the same rational box
\[
\mathcal B=\left\{(s,v,w):
\frac{223}{2000}\le s\le\frac9{80},\quad
\frac{997}{10000}\le v\le\frac{1001}{10000},\quad
\frac{947}{10000}\le w\le\frac{951}{10000}
\right\}.
\]
The physical ordering is strict:
\[
\ell\asymp x^s>p\asymp x^v>q\asymp x^w.
\]

### 3.1 All anatomy branches are fixed

The exact margins are
\[
\mu-(v_1+w_1)=\frac9{80000}>0,
\]
\[
(s_0+v_0)-\mu=\frac{1271}{80000}>0,
\]
\[
(s_0+w_0)-\mu=\frac{871}{80000}>0.
\]
Also the descending branches `b_2,b_3` cross at `25/224<mu`. Hence throughout the entire box,
\[
\vartheta(s)=\frac{1+s}{2},\qquad
\vartheta(v)=\frac{1+v}{2},\qquad
\vartheta(v+w)=\frac{1+v+w}{2},
\]
while
\[
\vartheta(s+v)=\frac{57}{64}-\frac32(s+v),
\]
\[
\vartheta(s+w)=\frac{57}{64}-\frac32(s+w),
\]
\[
\vartheta(s+v+w)=\frac{57}{64}-\frac32(s+v+w).
\]

Thus the relevant `theta` terms are affine on the whole box.

### 3.2 The greedy terms are also on fixed branches

For
\[
w(t_1,t_2,t_3)
=\psi\left(\min\left\{\frac{66-34t_3}{107},\frac{153}{256}-\frac{3t_3}{8},1-2t_2\right\},\frac{1+t_1}{2}\right),
\]
the middle quantity is the minimum everywhere in `B`, and the `psi` gate is active everywhere.

For `w(s,v,w)` the exact margins are
\[
\frac{66-34w}{107}-\left(\frac{153}{256}-\frac{3w}{8}\right)
\ge\frac{420931}{17120000},
\]
\[
1-2v-\left(\frac{153}{256}-\frac{3w}{8}\right)
\ge\frac{1521}{6400},
\]
\[
\frac{153}{256}-\frac{3w}{8}-\frac{1+s}{2}
\ge\frac{919}{160000}.
\]

For `w(s,w,v)` the corresponding margins are
\[
\frac{425831}{17120000},\qquad
\frac{1597}{6400},\qquad
\frac{619}{160000}.
\]

Therefore both greedy terms are affine on the full box.

### 3.3 Both nonconsecutive `psi` gates are active

The first has whole-box room
\[
\vartheta(s+w)-(s+2v+w)\ge\frac{6857}{40000}>0,
\]
and the desired `pq` gate has
\[
\vartheta(v+w)-(2s+v+w)\ge\frac{887}{5000}>0.
\]

Thus all eight terms of Lichtman's source formula are affine on `B`. **Only after this branch proof** is checking vertex extrema mathematically sufficient.

### 3.4 Whole-box gaps

Let
\[
T_*=\psi(\vartheta(v+w),2s+v+w)=\vartheta(v+w).
\]
G1022 obtains the following exact minimum gaps over the whole box:

| competitor | `min_B(T_*-competitor)` |
|---|---:|
| `theta(s)` | `819/20000` |
| `theta(v)` | `947/20000` |
| `theta(s+v)` | `187/8000` |
| `theta(s+v+w)` | `6617/40000` |
| `w(s,v,w)` | `5609/160000` |
| `w(s,w,v)` | `5909/160000` |
| `psi(theta(s+w),s+2v+w)` | `127/8000` |

Hence
\[
\boxed{
\vartheta(s,v,w)=\vartheta(v+w)
}
\]
uniquely throughout `B`, with minimum source-formula gap
\[
\boxed{\frac{127}{8000}}.
\]

This repairs the only substantive proof-format defect found in G962.

The raw count `3^3=27` remains true because each exposed prime can combinatorially belong to one of three source factors. However G1022 narrows the interpretation:

> the number `27` is not a completeness proof of legal source assignments; source legality/completeness comes from Lichtman's Proposition `piecewiseeta` and its cases (i)--(iv).

---

## 4. Literal source epsilon and hidden source ceilings

Fix
\[
\varepsilon=10^{-10},
\qquad
\vartheta_*(t)=\vartheta(t)-20\varepsilon.
\]

For a Type-II medium factor `U=x^\nu`, distinguished `Q_2` exponent `t`, and total source level `\Theta=\vartheta_*(t)`, take
\[
A=\nu-2\varepsilon,
\qquad
C=\Theta-t-\nu+2\varepsilon.
\]
Thus
\[
Q_1=x^A,\qquad Q_2=x^t,\qquad Q_3=x^C.
\]

Exactly as in frozen G851, direct substitution into Lichtman Proposition 5.2 gives safe reserves
\[
R_1=\varepsilon,
\qquad
R_2=28\varepsilon,
\qquad
R_3\ge22\varepsilon,
\qquad
R_4=(23+36\cdot7/32)\varepsilon=\frac{247}{8}\varepsilon.
\]
The third reserve includes the fixed `|a|<x^{1+eps}` residue allowance and is deliberately rounded downward.

For the old distinguished product `t=s+v` and the new product `t=v+w`, even at the largest allowed medium exponent `nu=1/3-4eps`, the remaining `Q_3` exponent has the exact lower bounds
\[
C_{\rm old}\ge\frac{386874979}{15000000000}>0,
\]
\[
C_{\rm new}\ge\frac{1035999979}{15000000000}>0.
\]
No neutral/negative factor size occurs.

The source three-prime proposition requires `t_1=s<=mu`; here
\[
s\le\frac9{80}<\frac{25}{128}.
\]
Its factorization lemmas also require total level below `5/8`. G1022 checks the stronger source-shrunk statement
\[
\boxed{
\frac58-\max_{\mathcal B}\vartheta_*(v+w)
=\frac{13700001}{500000000}>0.}
\]
Thus the new level is not near the `5/8` factorization wall.

---

## 5. Old coverage first, then the third-layer improvement

A sign-safe third Buchstab refinement must first reconstruct the old second-layer coefficient for every physical third prime.

For fixed `(s,v)`, use the old source-shrunk level
\[
\Theta_2^*=\vartheta(s+v)-20\varepsilon.
\]
With `Q_2=ell p`, any physical `q<p` can go into the complementary source factor. The stronger worst-case check at `w=v` gives
\[
\boxed{
\Theta_2^*-(s+3v)
\ge\frac{79462499}{500000000}>0.}
\]
throughout `B`.

Thus the old source level covers the **complete** third-prime Buchstab family before any favorable local replacement.

On the selected box, the new source-shrunk level is
\[
\Theta_3^*=\vartheta(v+w)-20\varepsilon,
\]
with the exact new `Q_2=pq` gate
\[
\boxed{
\Theta_3^*-(2s+v+w)
\ge\frac{88699999}{500000000}>0.}
\]
and level gain
\[
\boxed{
\Theta_3^*-\Theta_2^*
=\vartheta(v+w)-\vartheta(s+v)
\ge\frac{187}{8000}>0.}
\]

This is a genuine source-level strengthening, not an unsigned anatomy bonus.

---

## 6. Moving third cutoff and exact sign chronology

The physical second-layer Buchstab identity is
\[
S(\mathcal A_{\ell p},p)
=S(\mathcal A_{\ell p},z)
-\sum_{z\le q<p}S(\mathcal A_{\ell pq},q).
\]
In the bad-semiprime upper bound the chronology is
\[
\boxed{-S_\ell+S_{\ell p}-S_{\ell pq}.}
\]
Therefore the new third-layer distribution level is useful only through a **lower bound** for the positive `S_{ell p q}` term before it is subtracted.

Partition `q` into short multiplicative packets
\[
Y<q\le Y(1+\eta_B),
\qquad \eta_B=(\log N)^{-B}.
\]
Then
\[
S(\mathcal A_{\ell pq},q)
=S(\mathcal A_{\ell pq},Y)
-\sum_{Y\le r<q}S(\mathcal A_{\ell pqr},r).
\]
To lower-bound the left side, G1022 uses a lower sieve on the frozen first term and an upper bound on the positive error sum. This is the only safe direction.

After discarding residual sifting conditions only inside that positive error,
\[
E_{\rm freeze,3}
\ll \eta_B x+\eta_B x^{s+v+2w+o(1)}.
\]
The box gives
\[
\boxed{s+v+2w\le\frac{1007}{2500}<1.}
\]
so the error is `O_A(x log^{-A}x)` for every fixed `A`, after choosing `B` large enough.

The inherited second moving-cutoff exponent is likewise
\[
\boxed{s+2v\le\frac{3127}{10000}<1.}
\]
so both freezes are power-separated in their `+1` terms.

No Möbius, modified-sieve, spectral or root-number sign is reused after an absolute discrepancy norm. The only sign creating the third improvement is the still-live physical Buchstab minus sign.

---

## 7. One-count and disjointness from G960

After freezing the third cutoff, the residual lower-sieve modulus `d` has
\[
P^+(d)<Y<q<p<\ell.
\]
Therefore the largest three prime factors of the physical modulus `ell p q d` uniquely recover `ell,p,q`. The map
\[
(\ell,p,q,d)\mapsto\ell p qd
\]
is injective.

There is no factor `2`, `3` or `3!` in the source transfer. The factorization into `Q_1,Q_2,Q_3` is a coefficient representation, not a second physical counting of the semiprime representation.

Frozen G960's retained two-prime core satisfies
\[
v\le\frac{25}{128}-s.
\]
The G1022/G962 third box begins at `v=997/10000`, and
\[
\boxed{
\frac{997}{10000}+\frac{223}{2000}-\frac{25}{128}
=\frac{1271}{80000}>0.}
\]
Hence the G960 retained core and the new third-layer physical box are strictly disjoint. Adding their safe scalar savings does not double count.

On the G1022 box, the intermediate direct two-prime improvement from `vartheta_*(s)` to `vartheta_*(s+v)` is nonnegative; it is not credited numerically. Therefore subtracting only the third-layer increment is conservative.

---

## 8. Independent third-core coefficient certificate

Normalize
\[
\Phi(u)=F(u)/(2e^\gamma),\qquad
\phi(u)=f(u)/(2e^\gamma).
\]
The standard DDE gives
\[
(u\Phi(u))'=\phi(u-1).
\]
Thus for fixed residual exponent `D`,
\[
\frac{d}{dw}\left[\frac{\Phi(D/w)}{w}\right]
=-\frac{\phi((D-w)/w)}{w^2}.
\]
This explains the physical third-Buchstab `w^{-2}` density.

With the source shrink included, define
\[
u_0=\frac{\Theta_2^*-s-v-w}{w},
\qquad
u_1=\frac{\Theta_3^*-s-v-w}{w}.
\]
G1022 independently verifies
\[
2<u_0<u_1<4
\]
throughout the box. Hence
\[
\phi(u)=\frac{\log(u-1)}u
\]
on the entire required range, and this function is increasing there.

Using only monotone endpoint bounds and outward interval arithmetic, task-owned `CHECKER.py` obtains
\[
\begin{aligned}
E_{3,\mathrm{core}}\in[
&0.00000003097359195477753272174652599870426593987537874197917639126881093721026505995576969095,\\
&0.00000003097359195477753272174652599870426593987537874197917639126881093721026505995587010351].
\end{aligned}
\]
Therefore the strict downward truncation
\[
\boxed{
S_3:=\frac{3097359195477}{10^{20}}
=3.097359195477\times10^{-8}
}
\]
is safe.

This computation does not import G962's checker.

---

## 9. Scalar crossing and normalization

Frozen G960 proves a source-shrunk explicit two-prime core lower bound larger than
\[
\boxed{
S_2:=\frac{25618356351569}{2500000000000000000}
=1.02473425406276\times10^{-5}.
}
\]
Because its retained rectangle is fully present on the present support neighborhood, `S_2` is a constant safe subtraction here rather than a value specific only to the decimal `1.7510548`.

By Section 7 the two physical cores are disjoint, so
\[
S_2+S_3
=1.027831613258237\times10^{-5}
\]
is a safe combined subtraction from the frozen Route417 coefficient.

G1022 imports only frozen G959's independent interval engine for the old coefficient. At
\[
a_-=1.75105467530
\]
it obtains
\[
K_{417}(a_-)-1.9728-S_2-S_3
\in
[4.8778893140,4.8808794819]\times10^{-11}>0.
\]
At
\[
a_+=1.75105467531
\]
it obtains
\[
K_{417}(a_+)-1.9728-S_2-S_3
\in
[-4.2515973389,-4.2486071709]\times10^{-11}<0.
\]

Frozen G959 also supplies strict monotonicity of `K_417` on this neighborhood. Thus
\[
\boxed{1.75105467530<a_{23,\mathrm{core}}<1.75105467531.}
\]

The exact support checks at the favorable point remain positive:

- `1/a<29/50`;
- `2/a-1>147/1280`, so the complete G960 core is still present;
- `a<160/89`, so the complete G1022 third box is present.

No singular-series normalization is changed by the new third layer.

---

## 10. Fixed-`N` endgame

Frozen G960 already audits, for one fixed adversarial sufficiently large even `N`, the following interfaces:

1. proper prime-power deweighting;
2. exceptional equality and endpoint cleanup;
3. composite terminal survivors caused by omitted primes dividing `N`;
4. once-counted orientation of the bad semiprime;
5. common singular-series normalization;
6. comparison with Runbo Li's published fixed-target lower theorem
   \[
   D_{1,2}(N)\ge1.9728 C(N)N/(\log N)^2.
   \]

G1022 changes only the bad-count upper coefficient and moves `a` by a fixed amount inside the same strict support neighborhood. Every source discrepancy, packet-freezing error, deweighting error and terminal cleanup term remains `o(1)` on the normalized coefficient scale.

At `a=1.75105467531` the coefficient gap is tiny but fixed:
\[
1.9728-K_{23}^{\rm up}(a)>4.2486\times10^{-11}.
\]
Consequently, after fixing all source/packet parameters, the `o(1)` errors are eventually smaller than this positive constant for every sufficiently large fixed `N`.

The same counting implication as frozen G960 therefore gives primes `P,q` and `r` equal to `1` or a prime with
\[
\boxed{
N=P+rq,
\qquad
r\le q^{0.75105467531}.
}
\]

Thus, within the current audited project chain,
\[
\boxed{\textbf{Proposition }(1+1.75105467531)\textbf{ passes the hostile source/interface audit.}}
\]

This is a literature-dependent internal theorem, not a proof of binary Goldbach and not a claim that G962's unfrozen artifact should itself be used as the proof object.

---

## 11. Precise repair ledger for G962

| G962 item | hostile verdict | G1022 repair |
|---|---|---|
| eight-corner check of complete source formula | **insufficient as written** | prove all `theta`, greedy and `psi` branches fixed on the entire box; then affine vertex extrema are valid |
| `3^3=27` source assignments | **true but only bookkeeping** | source completeness is attributed to Lichtman `piecewiseeta`, not to the raw count |
| `Q_2=pq` source action | **PASS** | directly matched to Lichtman factorization case (iii) |
| `20 eps` shrink | **PASS** | all four Proposition-5.2 reserves re-derived |
| source hidden `t_1<=mu` condition | **PASS** | checked explicitly |
| source hidden total-level `<5/8` condition | **PASS** | checked explicitly, gap `13700001/500000000` after shrink |
| old level covers every `q<p` | **PASS** | exact margin `79462499/500000000` |
| third moving-cutoff freeze | **PASS** | sign direction and `s+v+2w<1` independently re-derived |
| one-count | **PASS** | top-three-prime injectivity after frozen cutoff |
| disjointness from G960 | **PASS** | exact gap `1271/80000` |
| third-core coefficient | **PASS** | independently outward-certified in G1022 |
| combined root bracket | **PASS** | recomputed with frozen G959 and G960 |
| fixed-`N` implication | **PASS** | inherited only from frozen G960 after strict support checks |
| G962 artifact freeze status | **FAIL administratively** | G1022 does not treat G962 as frozen evidence |

No fatal mathematical defect was found.

---

## 12. Claim-status ledger

| Statement | Status |
|---|---|
| Lichtman Proposition 5.2 / `piecewiseeta` / modified linear-sieve interfaces | **primary-source literature** |
| Maynard triply well-factorable architecture | **primary published literature** |
| frozen repaired fixed-`N` transfer | **G851 input** |
| frozen Route417 architecture | **G856 input** |
| frozen old coefficient interval engine | **G959 input** |
| frozen source-shrunk two-prime theorem/endgame | **G960 input** |
| all source branches fixed on `B` | **proved exact** |
| unique whole-box source winner with gap `127/8000` | **proved exact** |
| literal source epsilon reserves | **proved exact** |
| `t_1<=mu` and `<5/8` source ceilings | **proved exact** |
| complete old third-prime coverage | **proved exact** |
| new `Q2=pq` gate and level gain | **proved exact** |
| third cutoff freeze sign and power bound | **proved lemma** |
| exact physical one-count | **proved exact** |
| G960/G1022 disjointness | **proved exact** |
| `E3_core>S3` | **finite_verified outward interval** |
| root bracket `(1.75105467530,1.75105467531)` | **finite_verified + frozen monotonicity** |
| Proposition `(1+1.75105467531)` | **PASS WITH EXPLICIT REPAIR / literature-dependent internal theorem** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

The hostile audit found a real proof-presentation defect in G962, but not a fatal mathematical defect.

G962's eight-corner source check was too weak by itself because Lichtman's top-three anatomy contains piecewise `min/max/psi` terms. G1022 repairs this by proving every relevant branch is fixed throughout the entire rational box. The complete source formula then consists of affine functions, and exact vertex extrema prove that
\[
\boxed{
\psi(\vartheta(v+w),2s+v+w)=\vartheta(v+w)
}
uniquely wins on the whole box with gap at least
\[
\boxed{127/8000}.
\]

All literal epsilon reserves, hidden source ceilings, moving-cutoff signs, one-count and disjointness checks pass. The independent G1022 coefficient certificate gives the same safe third-layer gain and the same crossing
\[
\boxed{1.75105467530<a_{23,\rm core}<1.75105467531.}
\]
so the explicit point
\[
\boxed{a=1.75105467531}
\]
survives the hostile source/interface audit.

The correct status is therefore:

\[
\boxed{\textbf{G962 verbatim: REPAIR; Proposition }(1+1.75105467531)\textbf{: PASS after G1022 repair.}}
\]

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
