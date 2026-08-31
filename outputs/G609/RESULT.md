# G609 RESULT — hostile functional/source audit of the G595 H4 central ratio-frequency deletion

Date: 2026-08-31  
Durable child: `goldbach-g609-260831`  
Logical session: `s_972dc5b572f009b03cad2361`

## Verdict

\[
\boxed{\textbf{REPAIR}}
\]

The mathematical **puncture-and-tail mechanism of G595 is correct on the maintained macroscopic heavy-H4 bulk**, and the literal zero twist need not be covered by a future pointwise theorem. However, the parent-facing statement must be repaired before promotion because G595's displayed seminorm ledger is only in the ratio variable `z`, while compatibility with the hostile-certified Route261/G587 centering commutator requires uniform mixed control in the physical product variable `m=C-Bun` as well. Also, an `N^{o(1)}` restoration factor cannot be silently absorbed by a fixed logarithmic choice of `J` or `D`; the restoration must be replaced by the exact one-count / fixed-polylog ledger that is actually available.

After making those two repairs, the component theorem is rigorous:

for every requested `A>0` and every fixed legal H4 smooth/tensor log budget, one can choose fixed exponents `J=J(A)` and `D=D(A)` such that the complete physical contribution from

\[
|\tau|\le L^{-J}
\qquad\text{and}\qquad
|\tau|>L^D,
\qquad L:=\log N,
\]

is

\[
\boxed{O_A(XY L^{-A})}.
\]

Hence the new analytic theorem is needed only on

\[
\boxed{L^{-J(A)}\le |\tau|\le L^{D(A)}}.
\tag{609.1}
\]

The exact root-minus-log Möbius-BV Type-I deletion remains compatible with this truncation. The surviving punctured balanced fixed-target Type-II correlation remains OPEN. No whole-H4 closure and no Goldbach proof follows.

A strict blind sibling, G608, was read **only after the independent G609 derivation had already reached this verdict**; it independently certifies the same puncture/tail mechanism. G609's additional contribution is the missing mixed-seminorm / integrated-centering quantifier repair.

**Goldbach remains OPEN.**

---

## 1. Exact ratio-Fourier inversion: PASS

Fix one surviving primitive row and all external cell parameters. For a physical factor pair

\[
m=kE>0,
\qquad z=\log(k/E),
\]

write the actual smooth factor-cell profile as

\[
F_{\xi,m}(z),
\]
where `xi` records the fixed outer/tensor state (`u,g,a,c`, dyadic cell labels, and any already-separated smooth parameters). The notation `F_m` in G595 suppresses `xi`; that suppression is harmless only if the uniformity below is stated explicitly.

Use the convention

\[
\boxed{
\widehat F_{\xi,m}(\tau)
:=\frac1{2\pi}\int_{\mathbb R}F_{\xi,m}(z)e^{-i\tau z}\,dz,
\qquad
F_{\xi,m}(z)=\int_{\mathbb R}\widehat F_{\xi,m}(\tau)e^{i\tau z}\,d\tau.
}
\tag{609.2}
\]

Then, because the divisor sum for fixed `m` is finite, Fourier inversion may be inserted term by term:

\[
\begin{aligned}
\mathcal P_{1,\mathrm{cell}}(m)
&:=\sum_{kE=m}\mu(E)\log k\,
F_{\xi,m}(\log(k/E))\\
&=\int_{\mathbb R}\widehat F_{\xi,m}(\tau)
\sum_{kE=m}\mu(E)\log k\,(k/E)^{i\tau}\,d\tau\\
&=\boxed{
\int_{\mathbb R}\widehat F_{\xi,m}(\tau)
\mathcal P_1^{(\tau)}(m)\,d\tau.}
\end{aligned}
\tag{609.3}
\]

This is exactly G595's convention: the `1/(2pi)` factor is in the forward transform and there is no extra factor in the inverse integral.

The dependence of `widehat F` on `m` is **not** an error and must not be discarded. Equation (609.3) is pointwise in `m` and in every external parameter. One simply keeps

\[
\widehat F_{\xi,c-an}(\tau)
\]
inside the physical `(u,n)` sum.

The Gaussian diagnostic in `checker.py` verifies the normalization numerically; the proof is the standard Fourier inversion above.

**Classification:** `proved_lemma`.

---

## 2. Physical factor cells give the mixed seminorms G595 did not state

The maintained H4 bulk is tensorized into standard smooth dyadic factor cells. On the factor side one may write, schematically,

\[
W\!\left(\frac{k}{K},\frac{E}{E_0},\frac{k/E}{R}\right)
\]
with fixed compact support and normalized derivatives bounded by fixed powers of `L`. This is exactly the localizer class used in G552 and hostile-certified in G586 under the primitive collapse.

In `(m,z)` coordinates,

\[
k=\sqrt m\,e^{z/2},
\qquad
E=\sqrt m\,e^{-z/2}.
\tag{609.4}
\]

Hence the support in `z` has `O(1)` length, and the differential operators

\[
\partial_z,
\qquad m\partial_m
\]
are fixed linear combinations of the normalized factor derivatives `k partial_k` and `E partial_E`. Consequently, for every fixed integers `R,S`, the actual cell satisfies a mixed bound of the form

\[
\boxed{
\mathfrak N_{R,S}
:=
\sup_{\xi,m}
\sum_{j\le R}\sum_{r\le S}
\left\|
(m\partial_m)^r\partial_z^jF_{\xi,m}
\right\|_{L^1(dz)}
\le L^{C_{R,S}}
}
\tag{609.5}
\]
for fixed bookkeeping exponents `C_{R,S}`.

This is the parent-safe seminorm statement. G595 displayed only the `S=0` part.

### Along the physical affine row

After primitive collapse,

\[
M=c-an,
\qquad M\asymp c
\]
on the legal factor cell, and the maintained heavy geometry gives

\[
\frac{aY}{c}\asymp1.
\tag{609.6}
\]
Therefore

\[
Y\partial_n
=-aY\partial_M
=O(1)\,(M\partial_M)
\]
on support. Thus (609.5) implies fixed-polylog sup/variation bounds in the `n` variable for

\[
\widehat F_{\xi,M}(\tau)
\]
uniformly on every fixed material range `|tau|<=L^D`.

This is precisely the missing condition needed to feed the Fourier kernel into the G567/G587 principal-density and centering-commutator theorems.

### Effect of the physical gcd collapse

G586 proves that `E=gE'` maps

\[
E_0\mapsto E_0/g,
\qquad R\mapsto gR
\]
without changing normalized smooth seminorms. In the ratio coordinate this is only a translation by `log g`; Fourier transformation therefore contributes a unit factor `g^{-i tau}`. No polynomial factor of `g` appears.

The function `g=(Bu,C)` may jump with `u`, but no smooth `u`-derivative of `g` is required: `u` is restored by one-count absolute summation, not by partial summation across gcd jumps.

**Classification:** `proved_lemma` from the certified physical localizer class.

---

## 3. Fourier kernel bounds with the exact normalization

From (609.2) and (609.5),

\[
\boxed{
|\widehat F_{\xi,m}(\tau)|
\le \frac1{2\pi}\|F_{\xi,m}\|_1
\ll L^{C_{0,0}}.
}
\tag{609.7}
\]

For every fixed `R>=1`, integration by parts gives

\[
\boxed{
|\widehat F_{\xi,m}(\tau)|
\le \frac1{2\pi}|\tau|^{-R}
\|\partial_z^RF_{\xi,m}\|_1
\ll_R L^{C_{R,0}}(1+|\tau|)^{-R}.
}
\tag{609.8}
\]

The same estimates hold after fixed normalized `m`/`n` derivatives by using `C_{R,S}`.

There is no atom and no `1/tau` singularity at `tau=0`.

**Classification:** `proved_lemma`.

---

## 4. Uniform projector bound and the affine divisor first moment: PASS

For every real `tau`,

\[
\begin{aligned}
|\mathcal P_1^{(\tau)}(m)|
&\le \sum_{E|m}|\mu(E)|\log(m/E)\\
&\le \boxed{\tau(m)\log m}.
\end{aligned}
\tag{609.9}
\]

Now fix a primitive row

\[
M_n=c-an>0,
\qquad (a,c)=1,
\]
and let `n` range over an interval of length `Y`. Since `M_n<=c`, divisor pairing gives

\[
\tau(M_n)
\le 2\sum_{d\le\sqrt c}1_{d|M_n}.
\]
If `(d,a)>1`, the congruence

\[
an\equiv c\pmod d
\]
has no solution, because a common prime divisor of `a,d` would divide `c`, contradicting `(a,c)=1`. Otherwise there is one residue class modulo `d`, so

\[
\#\{n\in I_Y:d|c-an\}\le Y/d+1.
\]
Hence

\[
\boxed{
\sum_{n\in I_Y\atop c-an>0}\tau(c-an)
\ll Y\log(2c)+\sqrt c.
}
\tag{609.10}
\]

This is exactly the divisor first moment G595 needs. It is elementary and does not invoke a distribution theorem.

`checker.py` verifies the underlying divisor-pairing inequality in more than 500,000 finite coprime affine examples.

**Classification:** `proved_lemma`.

---

## 5. The `sqrt(c)` endpoint survives per row but is power-small after honest outer restoration

The endpoint term in (609.10) must not simply be dropped. On a fixed row, combining (609.7), (609.9), and an interval `|tau|<=delta` gives

\[
\ll
\delta L^{C_{0,0}}
\left(YL^2+\sqrt c\,L\right).
\tag{609.11}
\]

For physical `u`,

\[
g_u=(Bu,C),\qquad c_u=C/g_u\le C.
\]
There is **no independent gcd family**: `g_u` is determined by `u`. Therefore

\[
\sum_{u\asymp X}\sqrt{c_u}
\le X\sqrt C.
\tag{609.12}
\]

The maintained heavy-H4 bulk satisfies

\[
C\asymp BXY,
\qquad B,X=N^{o(1)},
\qquad Y=N^{\eta+o(1)}
\]
for a fixed positive macroscopic exponent `eta` on each strict cell. Thus

\[
\boxed{
\frac{X\sqrt C}{XY}
\ll
\frac{\sqrt C}{Y}
\asymp
\sqrt{\frac{BX}{Y}}
=N^{-\eta/2+o(1)}.
}
\tag{609.13}
\]

So the `sqrt(c)` contribution is fixed-power smaller than the physical `XY` scale. This is stronger than any fixed logarithmic saving.

This conclusion is valid only on the maintained macroscopic bulk. Boundary states where `Y` is not macroscopic must remain assigned to the already-separated short-residual / boundary-tail reductions; Route272 should say so explicitly.

**Classification:** `proved component bound on the maintained bulk`.

---

## 6. Outer `u/g` restoration: the G595 `N^{o(1)}` wording must be repaired

A fixed negative power of `log N` does **not** in general dominate an unspecified `N^{o(1)}` factor. Therefore the sentence in G595 that combines a fixed choice of `J` with an `XY N^{o(1)}` restoration is not, by itself, a proof of arbitrary logarithmic saving.

Fortunately, the actual H4 restoration is sharper.

- `u` is a one-count physical variable of length `asymp X`;
- `g=(Bu,C)` is deterministic for each `u` and is not separately summed;
- the collapse multiplier `mu(g)g^{-i tau}` has modulus one;
- G587 explicitly audits the restoration and obtains the natural factor `X` with no independent gcd multiplicity;
- any remaining tensor/localizer/kappa bookkeeping relevant to one chosen physical packet has a **fixed logarithmic** exponent.

Accordingly define one fixed exponent

\[
C_{\rm out}
\]
which contains all restored polylogarithmic weights/tensor-cell losses that are not already included in `C_{R,S}`. Then every central/tail estimate below is made with `L^{C_out}`, not an unquantified `N^{o(1)}`.

No Möbius sign is reused after the absolute value in the puncture/tail estimate. The outer `mu(u)` may be retained syntactically, but the proof pays that family absolutely.

**Classification:** G595 wording `REPAIR`; physical restoration itself `PASS`.

---

## 7. Central-window deletion with an explicit uniform `J`

Let

\[
\delta=L^{-J}.
\]
Combining Sections 3--6 gives, for the raw physical primitive projector,

\[
\begin{aligned}
|S_{\rm cen}|
&\ll
XY\,L^{-J+C_{0,0}+C_{\rm out}+2}
+X\sqrt C\,L^{-J+C_{0,0}+C_{\rm out}+1}.
\end{aligned}
\tag{609.14}
\]

The second term is fixed-power negligible by (609.13). Therefore, for any requested `A`, it is sufficient to choose

\[
\boxed{
J\ge
\max\{2,\ A+C_{0,0}+C_{\rm out}+4\}.
}
\tag{609.15}
\]

Then

\[
\boxed{S_{|\tau|\le L^{-J}}=O_A(XY L^{-A}).}
\tag{609.16}
\]

The lower bound `J>=2` is convenient when the ordinary center is included: using

\[
1/\zeta(1+w)=w+O(w^2)
\]
near `w=0`, the G567 density

\[
\mathfrak p_\tau(M)
=M^{i\tau}(a_\tau\log M+b_\tau)
\]
is uniformly `O(1)` on `|tau|<=L^{-J}` for `J>=2`. Thus the same measure argument also removes the central slice of the centered coefficient.

A fixed `J` gives only the corresponding fixed log saving. Arbitrary-log negligibility means `J` is chosen after the requested final `A`.

**Classification:** `proved_lemma`; G595 formula is valid only after `C_out` is folded into its displayed `C_0`.

---

## 8. Far-tail deletion with an explicit uniform `D`

Fix any integer `R>=2`. From (609.8),

\[
\int_{|\tau|>L^D}
|\widehat F_{\xi,m}(\tau)|\,d\tau
\ll_R
L^{C_{R,0}-D(R-1)}.
\tag{609.17}
\]

Using the same affine divisor ledger and outer restoration,

\[
|S_{\rm tail}|
\ll_R
XY\,
L^{C_{R,0}+C_{\rm out}+2-D(R-1)}
+\text{fixed-power endpoint error}.
\tag{609.18}
\]

Hence it is sufficient to choose

\[
\boxed{
D(R-1)\ge
A+C_{R,0}+C_{\rm out}+4.
}
\tag{609.19}
\]

For example, one may simply take `R=2` and

\[
D\ge A+C_{2,0}+C_{\rm out}+4.
\]
More efficiently one can take a larger fixed `R` if its legal seminorm exponent `C_{R,0}` is known.

Then

\[
\boxed{S_{|\tau|>L^D}=O_A(XY L^{-A}).}
\tag{609.20}
\]

Crucially, this tail is removed from the **original Fourier inversion before invoking Route261's theorem**, so no recentering theorem is extrapolated beyond its stated material range.

**Classification:** `proved_lemma`.

---

## 9. Interaction with the hostile-certified centering commutator

Route261/G587 proves that original physical `q=Bu` centering and the collapsed `q=1` centering are not coefficientwise equal, but their complete commutator is arbitrary-log negligible on the maintained bulk for every fixed material range

\[
|\tau|\le L^D.
\]

To use that theorem after ratio-Fourier inversion, the weight passed to G587 is the **actual**

\[
W_\tau(u,n)
\widehat F_{\xi,c-an}(\tau),
\tag{609.21}
\]
not a frozen representative kernel. Section 2 proves that its normalized `n`-variation is bounded by a fixed power of `L` for fixed `D`. Therefore the G587 hypotheses remain valid.

### Integrated commutator budget

Let `C_ctr(D)` be a fixed exponent bounding the relevant sup/variation loss of (609.21) and the inherited tensor weights for `|tau|<=L^D`. To obtain a final integrated error `XY L^{-A}`, request the pointwise G567/G587 principal-density/commutator estimates with the stronger logarithmic exponent

\[
\boxed{
A_{\rm ctr}
:=A+D+C_{\rm ctr}(D)+4.
}
\tag{609.22}
\]

The interval has length `O(L^D)`, so integrating the pointwise arbitrary-log estimate then leaves `O_A(XY L^{-A})`.

The primary theorem needed in the first commutator term is the maximal Möbius Bombieri--Vinogradov theorem of Siebert--Wolke. G609 inspected the original 1971 scan directly: Corollary 1 on printed p.328 gives the sum over moduli up to root-minus-log, a maximum over **all residue classes**, and a maximum over all endpoints. This exactly supports G587's smooth partial summation. The second commutator/principal-density term uses the one-dimensional Mertens/reciprocal-zeta input; G609 also inspected the current Lee--Leong primary TeX directly and confirmed the required `M(x) << x exp(-c sqrt(log x))` form and reciprocal-zeta bounds. No withdrawn/corrected result is used.

Thus the center and the puncture can be combined in either safe order:

1. remove the far tail from the raw physical Fourier integral;
2. on `|tau|<=L^D`, invoke the integrated physical-center / primitive-center equivalence with (609.21);
3. remove `|tau|<=L^-J` by the absolute width estimate;
4. leave only the punctured primitive centered middle band.

No sign is spent twice.

**Classification:** `literature-dependent proved compatibility`, after the mixed-seminorm repair.

---

## 10. Primary-source audit

G609 used external literature positively only through already-maintained centering/Type-I infrastructure and rechecked those sources directly.

### Siebert--Wolke, 1971

H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), 327--341.

Directly inspected original scan page:

`outputs/G587/sources/siebert_wolke/p328.jpg`.

Corollary 1 states, in modern notation, that for every `A>0` some `B=B(A)` satisfies

\[
\sum_{d\le x^{1/2}/(\log x)^B}
\max_{r\pmod d}\max_{y\le x}
\left|
\sum_{n\le y\atop n\equiv r\pmod d}\mu(n)
\right|
\ll_A x(\log x)^{-A}.
\tag{609.23}
\]

The maximum is visibly over all residue classes, not merely reduced classes, and the endpoint maximum is part of the printed theorem.

### Lee--Leong

Ethan Simpson Lee and Nicol Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141v4.

Directly inspected cached primary TeX:

`outputs/G360/sources/lee_leong_2208.06141/main.tex`.

The source states explicit versions of

\[
M(x)\ll x\exp(-c\sqrt{\log x})
\]
and explicit reciprocal-zeta bounds in the classical/Korobov--Vinogradov zero-free regions. These are asymptotically more than sufficient to pay any fixed logarithmic loss on the macroscopic `Y` bulk.

No other external theorem is needed for the new G609 puncture/tail proof: Fourier inversion, integration by parts, and (609.10) are proved directly.

---

## 11. Repaired punctured-tau theorem target

Let the legal H4 localizer class come with fixed exponents

\[
C_{R,S},\qquad C_{\rm out},\qquad C_{\rm ctr}(D)
\]
as in Sections 2, 6, and 9. Given final requested saving `A`:

1. choose a fixed `R>=2`;
2. choose `D` satisfying (609.19);
3. choose `J` satisfying (609.15);
4. when invoking the certified centering/Type-I source theorems, request the stronger internal exponent (609.22), and choose their root-minus-log parameter `B` only **after** all fixed coefficient/variation losses are included.

Then all Fourier frequencies outside

\[
L^{-J}\le|\tau|\le L^D
\]
are already negligible, and the physical q-level center may be replaced globally by the primitive q=1 center with arbitrary-log error.

A parent-safe sufficient middle-band theorem is therefore:

> Uniformly over every maintained macroscopic primitive H4 row `(a,c)=1`, every legal tensor/factor localizer in the mixed seminorm class (609.5), every root-scale live divisor block outside the certified Möbius-BV range, and every
> \[
> L^{-J}\le|\tau|\le L^D,
> \]
> prove arbitrary-log cancellation for the **centered primitive fixed-target Type-II packet**, with all physical Möbius/kappa, squarefree/gcd, and one-count structure retained.

A pointwise theorem is stronger than necessary. The weakest natural target is the actual integrated physical statement against

\[
\widehat F_{\xi,c-an}(\tau).
\]
If a pointwise theorem is used, its requested logarithmic exponent must include the fixed `L^D` integration length and kernel/tensor budgets; one should not quote the same `A` before and after Fourier restoration without spare logs.

This is the repaired form of Route272.

---

## 12. PASS / REPAIR / FAIL ledger

| Item | G609 verdict |
|---|---|
| Fourier normalization in G595 (595.12) | **PASS** |
| exact `m`-dependent inversion (595.13) | **PASS** |
| replacing `widehat F_m` by an `m`-independent kernel | **FORBIDDEN; not needed** |
| `z`-seminorm Fourier decay | **PASS** |
| `m`/external mixed seminorms stated in G595 | **MISSING / REPAIR** |
| mixed seminorms for actual physical dyadic cell | **PROVED / PASS** |
| affine divisor first moment | **PASS** |
| retained `sqrt(c)` endpoint term | **PASS** |
| `sqrt(c)` negligible after heavy-H4 restoration | **PASS on maintained macroscopic bulk** |
| extra independent `g` multiplicity | **NO; `g=(Bu,C)` is deterministic** |
| arbitrary-log deduction from unspecified `N^{o(1)}` | **INVALID AS WORDING / REPAIR** |
| exact/fixed-polylog one-count restoration | **PASS** |
| central window deletion | **PASS after repaired fixed-log ledger** |
| one fixed finite `J` works for every `A` | **NO** |
| far Fourier tail deletion | **PASS with explicit (609.19)** |
| one universal `D` without seminorm-growth data | **NOT REQUIRED / NOT CLAIMED** |
| integrated compatibility with G587 centering commutator | **PASS after mixed-seminorm repair** |
| punctured balanced Type-II theorem itself | **OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

Therefore the requested categorical verdict is:

\[
\boxed{
\textbf{REPAIR the Route272/G595 theorem-facing formulation,}
\text{ but retain the puncture/tail deletion as a valid proved component.}
}
\]

The repaired statement is now quantitatively uniform and source-compatible. It does not solve the middle band.

---

## 13. Provenance

Project/source hashes checked by G609:

```text
BDBCCA9064DCA723E191B39EFB13FD87EA03E93EC53D4ED8DBCC9146A3525E06  outputs/G595/RESULT.md
EBA8DD892E1FB12B9E6AF48027B4BC213F29E02CE7A914EB9F14B40B92DE2424  outputs/G595/TRACE.md
799DB30E92EC56584904115084E312BBE330A7183305C6D9EAE002D7911C8426  Route261
ADA187B9330A1C028EBADD9DC34A767BE4C46330A0DB1B6E617CA1D70D4A7CB6  Route272 candidate
F640327C683C9B85A89853ABF052219502D5428ABEFAE20218CFFD189D6EEA47  Route219
8FB407B79C86A1485A40C07997211F47C495000177E61D0A91FE34BEF8CA0ED5  outputs/G587/RESULT.md
405EA4596CE9363829EE95174C141D8B79CBE2BCA9D0FD152A8154D0553A5194  outputs/G552/RESULT.md
BF18CB21624B66AA2BF55D1FA9950F1645FFF7A05ABE414B3B6F6B0E3BEB5CA4  Lee--Leong primary main.tex
B814B2A9BF385A45635133BA9B719282D3214776DA958A103175E3C4F37F409E  Siebert--Wolke original p.328 scan
```

Post-derivation blind-sibling cross-check:

`outputs/G608/RESULT.md` SHA-256 `9A94E3A1C912FFE48DD1A62E01A3DC938D3DDEE6EC6B5D9EE45611EAD69EAE0A`.

G608 independently PASSes the puncture/tail component; G609's categorical `REPAIR` concerns the stronger parent-facing mixed-seminorm and log-budget formulation, not a contradiction of G608's component certification.

No Lean/lake was run. No push was performed. All G609 writes are under `outputs/G609/`.
