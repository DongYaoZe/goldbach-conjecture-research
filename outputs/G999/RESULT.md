# G999 RESULT — hostile audit of the G940 Burgess H4 deletion

Date: 2026-09-01
Durable child: `goldbach-g999-260901`
Logical session: `s_ef9a24e6880326ba9343f6ce`

## Verdict

\[
\boxed{\textbf{PASS WITH MINOR WORDING REPAIR / PROMOTE THE G940 COMPONENT THEOREM}}
\]

G999 independently hostile-audited the full G940 short-`k` Burgess deletion against frozen G939/G879/G882 and the primary/current Burgess and exceptional-modulus sources.

No substantive mathematical defect was found. The primitive real conductor reduction, bounded 2-adic split, weighted smooth Abel conversion, Burgess exponent ledger, super-polylogarithmic exceptional-conductor attachment, and fixed-log restoration all survive.

One sentence in G940 should be repaired: inside the G939 short-`k` complement G940 writes `K=q_*^(1/2+o(1))<q_o`. The equality is too strong because the new Burgess range includes cells as short as `q_*^(1/4+eta)`. The proof only needs and does have

\[
\boxed{K\le q_*^{1/2+o(1)}<q_o}
\]

for sufficiently large `N`. Replacing the equality by this upper bound leaves every source hypothesis and every exponent estimate unchanged.

Therefore the valid promoted component theorem is:

> For every fixed `eta in (0,1/4)` and every fixed `A>0`, on the frozen G939 matched actual-conductor residue corridor, every literal physical factor cell `k~K` satisfying
> \[
> K\ge q_*^{1/4+\eta}
> \]
> contributes
> \[
> O_{A,\eta}(XY(\log N)^{-A}).
> \]
> No target average is used. The exact quarter-power endpoint is not claimed.

The surviving matched factor endpoint remains

\[
\boxed{K<q_*^{1/4+\eta}}
\]

for arbitrary fixed `eta>0`. The separate short-`v` and high-actual-conductor branches remain outside this theorem.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen proof base

G999 recomputed the sidecar hashes and read-only status of the positive project inputs:

```text
b530a15626751b5fa60eaf65ef86f88480d143271d31ff9a3e5e9ae742ebb5bc  G879
 d853d388c7b24617ea2ae92995e5858fa9037b1ec8ebc72c584e5a8ea9107311  G882
832adb8c2e81178ca6baec776d9213c8b5a6f4b1efe41f743723b89e528b6364  G939
819a707d74b3e72ec1702235de1f5aa4a811be0d2da2929e07ce1144da3219d6  G940
```

All four were read-only and matched their `RESULT.sha256` sidecars.

G939 is the repaired starting point: after its residue-specific central/far Fourier repair, the live exceptional derivative is a literal smooth physical character sum in the factor variable `k`, with the primitive exceptional sign `chi_*(k)` still available before positivity.

G879 independently hostile-certifies the fixed-polylog physical restoration architecture. G882 supplies the synchronized exceptional-conductor lower bound used to convert a fixed conductor-power saving into arbitrary fixed logarithmic accuracy.

---

## 2. Primitive real conductor structure — PASS

Let `chi_*` be a primitive real nonprincipal character of conductor `q_*`.

For every odd prime power `p^a`, the kernel of reduction

\[
(\mathbb Z/p^a\mathbb Z)^\times\to(\mathbb Z/p\mathbb Z)^\times
\]

has odd order. A real character has image in `{+1,-1}` on units, hence is trivial on this kernel. Therefore primitiveness forces every odd local conductor exponent to be `1`.

For `2^a`, `a>=4`, the kernel of reduction to modulus `8` is the subgroup of units congruent to `1 mod 8`, which is exactly the subgroup of odd squares. A real character is trivial on squares, so every real character modulo `2^a` factors through modulus `8`. There is no nonprincipal primitive character modulo `2`.

Hence exactly

\[
\boxed{
q_*=q_2q_o,
\qquad q_2\in\{1,4,8\},
\qquad q_o\text{ odd squarefree}.
}
\tag{2.1}
\]

CRT primitiveness gives

\[
\chi_*=\chi_2\chi_o
\]

with `chi_o` primitive modulo `q_o`.

Since the synchronized exceptional conductor is eventually larger than every fixed power of `log N`, `q_o>1` for sufficiently large `N`.

**Status:** `proved_lemma`.

---

## 3. Bounded 2-adic split — PASS

Fix a legal physical factor cell `k~K` after the G939 full-line reconstruction. Its live row is

\[
\sum_k\chi_*(k)A(k),
\]

where schematically

\[
A(k)=(\log k)k^{-\beta_*}
F\left(\log\frac{k^2}{m}\right)
\]

and G939 supplies the uniform variation bound

\[
\boxed{
\|A\|_\infty+\int|A'(t)|dt
\ll K^{-\beta_*}(1+\log K)L^{C_F},
\qquad L=\log N.
}
\tag{3.1}
\]

Split into residues `a mod q_2`. Nonunit classes have zero `chi_2`. On a unit class write

\[
k=a+q_2j.
\]

Because `(q_2,q_o)=1`,

\[
\boxed{
\chi_o(a+q_2j)
=\chi_o(q_2)\chi_o(j+a\bar q_2),
}
\tag{3.2}
\]

where `bar q_2` is the inverse modulo `q_o`.

Thus the physical sum becomes at most eight ordinary consecutive-interval sums of the primitive character `chi_o mod q_o`.

The transformed weight is `A(a+q_2j)`. Since

\[
\frac d{dj}A(a+q_2j)=q_2A'(a+q_2j),
\]

the change of variables cancels the factor `q_2` in total variation. Hence (3.1) is preserved without a hidden conductor loss.

G999's independent checker tests both primitive real characters modulo `8`, rather than only one local model.

**Status:** `proved_lemma`.

---

## 4. Primary Burgess theorem — source interface PASS

G999 directly read the preserved current primary text:

D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2.

Local text SHA-256:

`fb80051d07ff02159861285107e8367f81db6de7f46b3a2f261ce99bfc42813d`.

For a primitive character modulo `q`, positive integer `H<=q`, and integer `r`, Heath-Brown proves, under the cube-free condition and

\[
H\ge q^{1/(2r)+\varepsilon},
\]

the maximal estimate whose `J=1` specialization is

\[
\max_{h\le H}|S(N;h)|^{3r}
\ll_{\varepsilon,r}
H^{3r-3}q^{3/4+3/(4r)+\varepsilon}.
\tag{4.1}
\]

Taking the `3r`-th root gives

\[
\boxed{
\max_{h\le H}|S(N;h)|
\ll_{\varepsilon,r}
H^{1-1/r}q^{(r+1)/(4r^2)+\varepsilon/(3r)}.
}
\tag{4.2}
\]

The `epsilon/(3r)` in G940 is therefore correct. This detail matters: G940 did not accidentally attach a full source `q^epsilon` after taking the root.

The maximal-prefix form is exactly what weighted Abel summation requires.

Current-source check on 2026-09-01: the arXiv record still lists v2, last revised 8 May 2012, with no later version or withdrawal.

**Status:** `literature`, source interface hostile-PASS.

---

## 5. Quarter-power exponent ledger — PASS

Fix

\[
0<\eta<1/4
\]

before `N` tends to infinity. Choose

\[
r\ge\max\{3,\lceil1/\eta\rceil\},
\qquad
\varepsilon_B=\eta/4.
\tag{5.1}
\]

After the bounded 2-adic split, the interval length satisfies

\[
H\asymp K/q_2\asymp K.
\]

If

\[
K\ge q_*^{1/4+\eta},
\tag{5.2}
\]

then for sufficiently large `q_*`,

\[
H\ge q_o^{1/(2r)+\varepsilon_B},
\tag{5.3}
\]

since

\[
\frac1{2r}+\frac\eta4
\le\frac{3\eta}{4}
<\frac14+\eta.
\]

The source upper condition `H<=q_o` follows from the G939 short-`k` upper range. The precise statement needed is

\[
K\le q_*^{1/2+o(1)},
\]

which is eventually `<q_o` because `q_o>=q_*/8`. This is the only wording repair to G940.

Divide (4.2) by the trivial interval length. Using (5.2), `q_o<=q_*`, and `epsilon_B=eta/4`, the relative exponent is

\[
-\frac{1/4+\eta}{r}
+\frac{r+1}{4r^2}
+\frac{\eta}{12r}
=
-\frac\eta r+rac1{4r^2}+rac\eta{12r}.
\]

Since `r>=1/eta`,

\[
\frac1{4r^2}\le\frac\eta{4r},
\]

so

\[
\boxed{
-\frac\eta r+rac1{4r^2}+rac\eta{12r}
\le -\frac{2\eta}{3r}.
}
\tag{5.4}
\]

Thus

\[
\boxed{
\delta_\eta:=\frac{2\eta}{3r}>0
}
\tag{5.5}
\]

and every such row gains

\[
q_*^{-\delta_\eta}.
\]

**Status:** `proved_lemma`.

---

## 6. Weighted smooth interval conversion — PASS

Abel summation and the maximal bound (4.2) give

\[
\left|\sum_j\chi_o(j)B(j)\right|
\le
\max_{h\le H}|S(j_0;h)|
\left(\|B\|_\infty+\int|B'|\right).
\]

Combining the exact variation transfer of Section 3 with (5.4)--(5.5) yields

\[
\boxed{
\left|
\sum_{k\asymp K}\chi_*(k)(\log k)k^{-\beta_*}
F\left(\log\frac{k^2}{m}\right)
\right|
\ll_\eta
q_*^{-\delta_\eta}
K^{1-\beta_*}(1+\log K)L^{C_F}.
}
\tag{6.1}
\]

The same-seminorm unsigned envelope is the same expression without `q_*^{-delta_eta}`. Thus the gain is relative and occurs while `chi_*(k)` is still live. After this step the character sign is not reused.

No physical Möbius/kappa/root-number sign is claimed a second time.

**Status:** `proved component row estimate`.

---

## 7. Exceptional conductor is super-polylogarithmic — PASS

G999 directly re-read the preserved primary KMT TeX:

Klurman--Mangerel--Teräväinen, *Multiplicative functions in short arithmetic progressions*, local source SHA-256

`48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.

In the proof of their Möbius corollary, for moduli

\[
m\le X^{\varepsilon^{200}}
\]

carrying a real zero greater than

\[
1-c_0/\log(X^{\varepsilon^{200}}),
\]

they state that Landau--Page plus Siegel implies all such moduli are multiples of one

\[
q_0\gg (\log X)^B
\]

for any fixed `B` in the application.

Frozen synchronized H4 data give

\[
1-\beta_*\ll_A L^{-73/100},
\qquad
\log q_*\ll_A L^{1/2}.
\tag{7.1}
\]

Choose an auxiliary scale

\[
\log X_\dagger=K_A L^{1/2}
\]

with fixed `K_A` large enough that

\[
q_*\le X_\dagger^{\varepsilon^{200}}.
\]

Then

\[
(1-\beta_*)\log(X_\dagger^{\varepsilon^{200}})
\ll_A L^{-23/100}\to0,
\]

so `q_*` itself belongs to the KMT exceptional-modulus set for sufficiently large `N`. Therefore `q_0|q_*`, and

\[
q_*\gg_B(\log X_\dagger)^B\asymp L^{B/2}.
\]

Renaming the fixed exponent gives

\[
\boxed{
q_*\gg_{A,C}L^C
\quad\text{for every fixed }C.
}
\tag{7.2}
\]

Current-source check on 2026-09-01: arXiv:1909.12280 lists v5, 19 June 2023, as current and gives the Proc. London Math. Soc. 127 (2023), 366--446 publication reference and DOI `10.1112/plms.12546`. The current journal page remains a research article; no correction/withdrawal affecting this statement was found.

The lower-bound constant is ineffective, as expected from Siegel's theorem. G940 only needs an asymptotic fixed-log component theorem, so effectivity is not required.

**Status:** `literature + proved scale attachment`, hostile-PASS.

---

## 8. All fixed-log restoration — PASS

G999 explicitly re-audited the reason no hidden `N^{o(1)}` family destroys the conductor-power saving.

Frozen G879 proves on the legal matched-long family:

\[
\sum_h V_h^{\beta_*}
\ll X\sum_{h\mid\operatorname{rad}C}\frac1h
\ll XL.
\tag{8.1}
\]

Thus target-sharing `h` is restored reciprocally, not by `tau(C)`.

There is one synchronized exceptional conductor `q_*`, not a conductor ensemble. The material `tau` interval, tensor/Fourier/Mellin truncations, legal smooth cell labels, parity/mask factors, and one-count restoration together cost only a fixed power of `L` once the physical decomposition and requested accuracy are fixed.

Frozen G939 separately repairs the exceptional residue itself and shows its central/far Fourier extension and physical weight seminorms also cost only fixed powers of `L`.

Consequently, for each fixed requested `A` and fixed `eta`, there is a finite exponent

\[
C_{\rm rest}(A,\eta)
\]

such that the complete restoration after (6.1) costs at most

\[
L^{C_{\rm rest}(A,\eta)}.
\tag{8.2}
\]

Since `delta_eta>0` is fixed, use (7.2) with a fixed `C` so large that

\[
C\delta_\eta>A+C_{\rm rest}(A,\eta)+3.
\]

Then

\[
q_*^{-\delta_\eta}L^{C_{\rm rest}(A,\eta)}
\ll_{A,\eta}L^{-A-3}.
\tag{8.3}
\]

The remaining logarithmic dyadic-cell count is absorbed by the spare powers. This is exactly the legal bridge from a conductor-power Burgess saving to arbitrary fixed logarithmic accuracy.

No moving `eta(N)` is used.

**Status:** aggregate component theorem PASS.

---

## 9. Minor repair and exact promoted statement

The only defect found is local wording in G940 Section 5:

> `K=q_*^(1/2+o(1))<q_o`.

For cells near the newly proved lower edge this equality is false. The correct statement is

\[
\boxed{K\le q_*^{1/2+o(1)}<q_o.}
\]

Only the upper bound is used to check Heath-Brown's `H<=q_o` condition. Therefore this correction changes no theorem hypothesis, exponent, or conclusion.

After this repair, G999 recommends promotion of the G940 component theorem.

---

## 10. Independent finite diagnostics

`outputs/G999/checker.py` reports

```text
G999 HOSTILE DIAGNOSTICS PASS
bounded_2adic_split_checks 704
burgess_exponent_ledger_checks 6
two_primary_square_subgroup_checks 10
finite checks are diagnostic only
```

The checker independently tests the exact bounded 2-adic linearization, including both primitive real local characters modulo `8`, the Burgess exponent inequalities, and the square-subgroup fact used in the 2-primary conductor proof.

These computations are diagnostic only.

---

## 11. Claim ledger

| Claim | G999 verdict |
|---|---|
| G939 full-line physical `k` reconstruction | **PASS / frozen input** |
| primitive real conductor structure (2.1) | **PROVED** |
| bounded 2-adic split | **PROVED** |
| `chi_o` primitive and cube-free modulus | **PASS** |
| Heath-Brown maximal Burgess interface | **PRIMARY-SOURCE PASS** |
| source `epsilon/(3r)` after root | **PASS** |
| `K>=q_*^(1/4+eta)` yields fixed `q_*^-delta_eta` | **PROVED** |
| weighted smooth Abel conversion | **PROVED** |
| KMT/Siegel `q_*>>_C(log N)^C` | **PRIMARY-SOURCE + ATTACHMENT PASS** |
| full fixed-log G879/G939 restoration | **PASS** |
| G940 wording `K=q_*^(1/2+o(1))` for the whole short complement | **REPAIR to `<=`** |
| arbitrary-log deletion for fixed `eta>0` | **PROMOTE / PROVED COMPONENT THEOREM** |
| exact `eta=0` endpoint | **OPEN** |
| `K<q_*^(1/4+eta)` matched residue | **OPEN** |
| separate short-`v` branch | **OPEN** |
| high-actual-conductor branch | **OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing promotion statement

> **G999 hostile certification of the G940 Burgess component.** Start from the frozen G939 repaired matched actual-conductor residue, where the literal physical factor variable `k~K` carries the still-live primitive real exceptional character `chi_*(k)`. A primitive real conductor factors exactly as `q_*=q_2q_o` with `q_2 in {1,4,8}` and `q_o` odd squarefree; after splitting at most eight 2-adic residue classes the physical sum is an ordinary consecutive-interval sum of the primitive character `chi_o mod q_o`, with no loss in the smooth weight variation. Heath-Brown's current v2 maximal Burgess theorem then applies. For every fixed `eta in (0,1/4)`, choosing fixed `r>=max(3,ceil(1/eta))` and source epsilon `eta/4` yields a relative factor `q_*^{-delta_eta}`, `delta_eta=2eta/(3r)>0`, whenever `K>=q_*^(1/4+eta)`. The KMT primary exceptional-modulus argument, attached at the synchronized H4 zero depth, gives `q_*>>(log N)^C` for every fixed `C`; hence this fixed conductor-power gain absorbs the entire fixed-polylog G879/G939 h/tau/localizer/one-count/restoration budget and gives `O_{A,eta}(XY log^{-A}N)` for every fixed `A`. Repair only the sentence `K=q_*^(1/2+o(1))<q_o` to `K<=q_*^(1/2+o(1))<q_o`; no mathematical conclusion changes. The exact quarter-power endpoint, sub-quarter matched residue, separate short-v branch, high-actual-conductor branch, H4, and Goldbach remain open.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
