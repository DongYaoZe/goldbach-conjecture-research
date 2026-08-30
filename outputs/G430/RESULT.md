# G430 RESULT — direct high-exit prefix stability is positive, but Route179 makes it optional

Date: 2026-08-30
Durable child: `goldbach-g430-260830`
Logical session: `s_bdd90f0613d6267a2f871a6a`

## Verdict

**PREFIX STABILITY CERTIFIED for every fixed recursion depth on strict Route166 cells. Strategically superseded by the stronger Route179 first-high symmetrization. Goldbach remains OPEN.**

G430 independently closes the theorem-facing arithmetic gate left open in Route167/G412: a fixed-rank squarefree low-prime prefix
\[
c\mid L,\qquad \omega(c)=j,\qquad P^+(c)\le R,
\]
does not create a new fixed-power obstruction in the high-exit family
\[
\boxed{dpb+sL=N,\qquad s>R.}
\]
The exact noncoprime CRT can be normalized, the determinant stays nonzero on `s_1\ne s_2`, the complete prefix family can be restored with an explicit ledger, the literal `S\asymp R` endpoint survives, and the Route166 two-level squarefree repair remains prefix-stable.

The direct theorem does **not** enlarge Route166. The certified positive-power region remains
\[
\boxed{33\alpha+36\nu<17,\qquad \alpha+\nu<8/15,}
\]
with fixed margins, and the compact subpower statement retains the literal pointwise range `s>R`, including `R<s\le2R`.

After the mandatory blind provisional was frozen, G430 unblinded against the later line. No G411 output exists. G413/G425/G426 and the current parent Route179 prove a stronger route: the entire low-prefix tree can be summed to the first high prime before Cauchy/CRT, so `c` disappears altogether. Consequently G430 is now an independent certification of the older finite-depth route, not a prerequisite for the current parent theorem.

---

## 1. Mandatory blind fence

Before reading G411, G413, Route176, G425/G426, or their derived syntheses, G430 independently wrote and froze

`outputs/G430/PROVISIONAL.md`

at

`SHA-256 4979ADAD96E138D24266AA5D78A18B50AA8AE6ED3144ECCACAF35032A0CC3E47`.

The blind provisional verdict was already positive. The unblinding phase below did not rewrite or weaken it.

---

## 2. Exact seven-factor overlap normalization

Fix one paired-Cauchy cell with squarefree `c,d_1,d_2`. Decompose prime membership in `(c,d_1,d_2)` by
\[
\begin{aligned}
u&=(c,d_1,d_2),\\
v_1&=(c,d_1)/u,\qquad v_2=(c,d_2)/u,\\
c&=uv_1v_2c_0,\\
(d_1,d_2)&=uq,\\
d_1&=uv_1q\delta_1,\qquad d_2=uv_2q\delta_2.
\end{aligned}
\tag{430.1}
\]
The seven factors
\[
u,v_1,v_2,c_0,q,\delta_1,\delta_2
\]
are pairwise coprime; they correspond to the seven nonempty membership patterns `111,110,101,100,011,010,001`. For fixed `c`, there are at most `4^j` choices for how its `j` primes occur in `(d_1,d_2)`.

The paired congruence system is
\[
L\equiv0\pmod c,
\qquad Ls_i\equiv N\pmod{d_ip_i}\quad(i=1,2).
\tag{430.2}
\]
Prefix compatibility is
\[
uv_1\mid N,\qquad uv_2\mid N.
\tag{430.3}
\]
Because the low parts in (430.1) are pairwise coprime this is equivalent to `uv_1v_2|N`. Put
\[
N_*:=N/(uv_1v_2).
\tag{430.4}
\]
Writing `L=cm`, (430.2) reduces exactly to
\[
\boxed{
 c_0ms_1\equiv N_*\pmod{q\delta_1p_1},
\qquad
 c_0ms_2\equiv N_*\pmod{q\delta_2p_2}.}
\tag{430.5}
\]
Thus every overlap part of the prefix has been absorbed into the target/effective low divisors. The only surviving prefix factor is `c_0`, which is coprime to both effective reciprocal moduli.

The exact effective common modulus is
\[
\boxed{
q=
\left(\frac{d_1}{(c,d_1)},\frac{d_2}{(c,d_2)}\right)
=rac{(d_1,d_2)}{(c,d_1,d_2)}.}
\tag{430.6}
\]
The residual compatibility condition is
\[
\boxed{q\mid N_*(s_1-s_2).}
\tag{430.7}
\]
Together with (430.3), this is equivalent to the exact G412 compatibility
\[
(c,d_1)|N,\qquad(c,d_2)|N,\qquad(d_1,d_2)|N(s_1-s_2),
\]
with no illicit simplification when `(d_1,d_2,N)>1`.

---

## 3. Full Poisson modulus, determinant, and exact CRT phase

Let
\[
W:=q\delta_1\delta_2p_1p_2.
\tag{430.8}
\]
On the same nondegenerate giant-prime sector used by Route166, the complete long-variable lattice modulus is
\[
\boxed{
M_c=\operatorname{lcm}(c,d_1,d_2)p_1p_2=cW.}
\tag{430.9}
\]
The prefix enlarges the unprefixed low lattice only by
\[
\boxed{
c_0=\frac{c}{(c,[d_1,d_2])}.}
\tag{430.10}
\]
The exact unequal-`s` determinant is
\[
\boxed{
\Delta_c:=\frac{N_*(s_1-s_2)}q.}
\tag{430.11}
\]
By (430.7) it is integral, and on `s_1\ne s_2` it is nonzero. Hence the prefix creates **no new determinant-zero family**.

If `rho` is the unique compatible class modulo `M_c`, generalized CRT gives
\[
\boxed{
\frac{\rho}{M_c}
\equiv
\frac{N_*}{c_0Ws_1}
+
\Delta_c
\frac{\overline{c_0\delta_1p_1s_2}}
{s_1\delta_2p_2}
-
N_*\frac{\overline{Ws_1}}{c_0}
\pmod1.}
\tag{430.12}
\]
When `c_0=1`, this reduces exactly to the Route166 phase after the target/gcd quotient is made.

The three terms are structurally clean:

1. `N_*/(c_0Ws_1)` is flatter than the inherited Route166 perturbation;
2. the middle term is the same nonzero Bettin--Chandee reciprocal phase, with only the fixed low multiplier `c_0` inserted into the inverse-base variable;
3. the last term is purely periodic modulo the fixed subpower integer `c_0`.

`outputs/G430/g430_crt_checker.py` verifies the complete original three-modulus system, (430.6)--(430.12), and the analogous `s_i^2` secondary system in 4,000 deterministic finite cases. Current checker SHA-256:

`88657851EEC88FF6E99C049D88BE170D09F3F85C75A179803759C7B9AAFFD87B`.

---

## 4. Literal ABL/Drappeau `q_0` normalization and removal of the low periodic term

For one Poisson frequency `h`, the last term of (430.12) is
\[
F_h(t)=e_{c_0}(-hN_*\bar t),
\qquad t=Ws_1\in(\mathbb Z/c_0\mathbb Z)^*.
\tag{430.13}
\]
Expand in the complete character basis modulo `c_0`:
\[
F_h(t)=\sum_{\chi\bmod c_0}\widehat F_h(\chi)\chi(t).
\tag{430.14}
\]
With normalized coefficients, Parseval gives
\[
\sum_\chi|\widehat F_h(\chi)|^2=1,
\qquad
\boxed{\sum_\chi|\widehat F_h(\chi)|\le\sqrt{\varphi(c_0)}\le c_0^{1/2}.}
\tag{430.15}
\]
Since
\[
\chi(Ws_1)=
\chi(q)\chi(\delta_1)\chi(\delta_2)
\chi(p_1)\chi(p_2)\chi(s_1),
\]
all factors become one-variable coefficient twists; `\widehat F_h(\chi)` is absorbed into the arbitrary frequency coefficient.

This is also a literal match to the ABL/Drappeau common-modulus language. ABL's spectral normalization takes a Dirichlet character whose conductor `q_0` divides the ambient modulus and, in its Type-II Poisson calculation, has
\[
W_{ABL}=q_0\delta_1q_1\delta_2q_2
\]
and a phase consisting of a flat term, a determinant reciprocal term, and a low periodic term. For every `chi mod c_0`, let `q_\chi|c_0` be its primitive conductor. That `q_\chi` is precisely an admissible `q_0`-type conductor. After the overlap extraction in (430.1), `c_0` is coprime to the reduced Route166 reciprocal variables, so no new ramified reciprocal gcd is hidden.

At theorem-statement level, ABL Theorem `thm-dr` also permits congruence conditions on the two smooth Kloosterman variables modulo a common `q`, with an explicit polynomial `q^{3/2}` cost and the coprimality hypothesis `(c_0d_0,q)=1`; Drappeau Theorem 2.1 is the corresponding earlier `a=1` input. Thus either the literal ABL common-conductor implementation or the direct character separation above costs only a fixed polynomial in the low prefix. G430 uses the direct separation for the sharper ledger below.

---

## 5. Bettin--Chandee theorem-facing hypotheses and the explicit prefix cost

The primary theorem used in the Route166 reciprocal step is Bettin--Chandee Theorem 1:
\[
\mathcal B(M,N,A)
\ll \|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\left((AMN)^{7/20+\varepsilon}(M+N)^{1/4}
 +(AMN)^{3/8+\varepsilon}(AN+AM)^{1/8}\right),
\tag{430.16}
\]
for arbitrary dyadically supported complex coefficient sequences, `(m,n)=1`, and fixed nonzero `vartheta`. Its following perturbation remark allows the inherited smooth flat term.

For (430.12):

- `Delta_c\ne0` gives the required nonzero reciprocal phase;
- after `q` is extracted, the two reciprocal variables are coprime;
- `c_0` is coprime to the effective low factors and `s_i>R` is coprime to every low prefix/divisor;
- multiplying one reciprocal variable by fixed `c_0` merely produces a sparse arbitrary coefficient sequence, which is allowed;
- the full Poisson modulus and frequency range grow by at most `c_0`;
- the BC amplitude and one inverse-base length therefore grow by at most `c_0`, leaving the conductor ratio unchanged at fixed power;
- the first flat term in (430.12) is smaller than its Route166 counterpart;
- the nonsmooth periodic term has already been separated by (430.14).

A safe monotone envelope follows directly from (430.16). Stretching the amplitude and one reciprocal variable by `c_0` costs at most
\[
c_0^{7/10+1/4}=c_0^{19/20}
\]
in the first BC geometry and at most
\[
c_0^{3/4+1/4}=c_0
\]
in the second. The amplitude `L^2` norm contributes at most `c_0^{1/2}`, and (430.15) another `c_0^{1/2}`. Hence one overlap cell pays at most
\[
\boxed{c_0^2.}
\tag{430.17}
\]
This is deliberately conservative; no unstated `N^{o(1)}` is used.

---

## 6. Complete prefix-family restoration

On macroscopic high-exit support, Route167's grouped depth-`j` coefficient has the absolute majorant
\[
B_j(c)
\ll_j
\frac{j!\prod_{r|c}\log r}{(\log N)^j}.
\tag{430.18}
\]
For fixed `j`, elementary symmetric-sum bounds give
\[
\boxed{
\sum_c\frac{B_j(c)}c
\ll_j\left(\frac{\log R}{\log N}\right)^j,}
\tag{430.19}
\]
\[
\boxed{
\sum_c\frac{B_j(c)}{\sqrt c}
\ll_j\left(\frac{\sqrt R}{\log N}\right)^j,}
\tag{430.20}
\]
and, using the safe theorem envelope (430.17),
\[
\boxed{
\sum_cB_j(c)c^2
\ll_j\left(\frac{R^3}{\log N}\right)^j.}
\tag{430.21}
\]
These follow from the explicit prime sums
\[
\sum_{p\le R}\frac{\log p}{p}\ll\log R,
\quad
\sum_{p\le R}\frac{\log p}{\sqrt p}\ll\sqrt R,
\quad
\sum_{p\le R}p^2\log p\ll R^3.
\]

If a strict Route166 cell has fixed reserve `N^{-eta}` after its original family restoration, all `4^j` overlap patterns and (430.21) cost at most
\[
4^jR^{3j}(\log N)^{-j}.
\tag{430.22}
\]
Because
\[
\frac{3j(\log\log(3N))^3}{\log N}\to0,
\]
for sufficiently large `N`, (430.22) is at most `N^{eta/2}`. A fixed power reserve survives.

Likewise the quotient target `N_*` differs from `N` by at most `R^j`; hence the normalized exponent changes by at most
\[
\frac{j(\log\log(3N))^3}{\log N}\to0.
\tag{430.23}
\]
Every fixed compact Route166 margin therefore survives.

---

## 7. Principal, zero mode, and literal endpoint

### Principal

For one copy set `e=(c,d)`. Compatibility requires `e|N`; if compatible the free Möbius variable is one residue class modulo
\[
\boxed{d/e=d/(c,d).}
\]
For fixed `c`, the map `d -> d/(c,d)` has multiplicity at most `2^j`. The induced squarefree coprimality `(m,c)=1` costs at most another `2^j` divisor expansion. Thus the same aggregate all-residue Möbius--BV input used by Route166 sees the complete effective modulus family `<=R` with only fixed multiplicity. The long lattice contributes `1/c`, and (430.19) restores the complete prefix family without an `R^j` loss.

### Zero mode

On a compatible paired cell all four centered zero-frequency densities are exactly
\[
\boxed{
\frac1{\operatorname{lcm}(c,d_1,d_2)p_1p_2}.}
\tag{430.24}
\]
Thus the hard-hard, hard-mean, mean-hard and mean-mean contributions still cancel pointwise as `1-1-1+1`. In the seven-factor normalization,
\[
[c,d_1,d_2]=c_0[d_1,d_2],
\]
so the prefix merely inserts the same density factor `1/c_0` in all four terms. Incompatible systems are empty throughout.

### Endpoint diagonal

For `s_1=s_2`,
\[
\boxed{
\sum_{d_1,d_2\le R}
\frac1{[c,d_1,d_2]}
\ll_j\frac{(\log R)^3}{c}.}
\tag{430.25}
\]
Consequently the fixed-prefix analogue of the Route166 endpoint estimate is
\[
\boxed{
D_{\rm diag}(c)
\ll_j B_j(c)
\left(
\frac{N}{c\sqrt S}(\log N)^C(\log R)^{3/2}
+R\sqrt{\frac Nc}(\log N)^C
\right).}
\tag{430.26}
\]
The first term sums by (430.19) and contains `S^{-1/2}\le R^{-1/2}`, which beats every fixed logarithm. The second sums by (430.20) and is at most
\[
\sqrt N\,R^{1+j/2}(\log N)^{O(1)}=N^{1/2+o(1)}.
\]
Therefore the literal first block
\[
\boxed{R<s\le2R}
\]
remains arbitrary-log negligible; no assumption `S/R -> infinity` appears.

---

## 8. Complete squarefree repair

Because every prefix prime is at most `R` while the exit prime satisfies `s>R`,
\[
\boxed{(s,c)=1.}
\tag{430.27}
\]
If the temporarily unrestricted long variable has `s|L`, write
\[
L=sL_1.
\]
Then automatically `c|L_1`, and the secondary equation is
\[
\boxed{dpb+s^2L_1=N,\qquad c|L_1.}
\tag{430.28}
\]
The prefix selector is therefore inherited *unchanged*. The checker independently verifies that the same seven-factor CRT algebra and exact phase survive after replacing `s_i` by `s_i^2`; the determinant becomes
\[
N_*(s_1^2-s_2^2)/q
\]
and remains nonzero for distinct positive primes.

This does **not** mean that one may replace `nu` by `2nu` in the fixed-power Route166 polygon. The analytic input is the already-certified Route166 two-level squarefree treatment: an `s^2` secondary component plus its `O(NR/S^2)` remainder. G430 proves that the prefix causes no new arithmetic/gcd/theorem-facing obstruction in that certified repair. The main remainder length gains the same harmonic `1/c`; floor terms are bounded by the plain prefix mass and are fixed-power harmless on strict Route166 cells. At `S\asymp R`, the inherited `NR/S^2\ll N/R` reserve is arbitrary-logarithmically strong.

---

## 9. Post-freeze unblinding

Only after `PROVISIONAL.md` was frozen did G430 read the forbidden line.

### G411

No `outputs/G411` exists. The G411 task was exactly the direct prefix-stability audit, but the current project map records that G411 never bound to a session and produced no result. There is therefore no sibling theorem to import or contradict G430's direct derivation.

### G413 / Route176

G413 finds a stronger exact identity: summing the whole log-size-biased low-prime recursion tree to its first prime `s>R` gives
\[
\mu(y)=-\sum_{s|y,\,s>R}
\mu(y/s)\frac{\log s}{\log H_R(y)}.
\tag{430.29}
\]
After the scalar integral separation, the theorem-facing long coefficient is
\[
b_u(n)=\mu(n)H_R(n)^{-u},
\]
and **no deterministic prefix `c` survives at all**. Route176 recorded this as a candidate bypass of the direct prefix CRT gate.

### G425 / G426

G425 independently reproduced the first-high mechanism blind and replayed Route166 end to end, obtaining PASS with the same literal endpoint and unchanged polygon. G426 independently audited the weighted-Möbius BV lemma required by the bypass and found it valid uniformly on the localized macroscopic dyadic scales actually used by Route166.

### Current parent status: Route179

Route179 has now promoted G413+G425+G426 to a **hostile-certified local Route166 extension**. Its strategic conclusion is explicit: the finite-depth prefix CRT problem is optional evidence rather than a necessary gate; one can sum the whole low-prefix tree before Cauchy/CRT and enter Route166 with no prefix.

Thus unblinding does not refute G430. It **supersedes its necessity**.

---

## 10. Residual theorem / obstruction map

Combining the independent direct audit with the current hostile-certified bypass yields the following map.

1. **Finite-depth high-exit prefix gate:** closed directly by G430 on every strict Route166 cell; additionally bypassed by Route179.
2. **Complete subpower low end in compact post-root Route166 cells:** no longer a live obstruction. The true all-low branch is negligible and every first-high block pointwise `s>R`, including `(R,2R]`, is deleted by Route179.
3. **Fixed positive-power high exits:** certified only inside
   \[
   \boxed{33\alpha+36\nu<17,\qquad \alpha+\nu<8/15.}
   \]
   Cells outside this polygon remain open.
4. **Route119:** separate ordinary central corridor remains open; G430 does not touch it.
5. **H4/H5 and their current residual cores:** unchanged by this Route106/reflected-prime audit.
6. **Binary Goldbach:** OPEN.

## Final classification

| item | G430 verdict |
|---|---|
| blind fence | **PASS; provisional frozen first** |
| exact three-modulus/noncoprime CRT | **PROVED** |
| effective common modulus | **`(d1,d2)/(c,d1,d2)`** |
| exact determinant | **NONZERO for `s1!=s2`** |
| exact off-zero phase | **PROVED / finite-checked** |
| ABL/Drappeau common-modulus interface | **SOURCE-COMPATIBLE / explicit polynomial cost** |
| Bettin--Chandee hypotheses | **PASS** |
| complete prefix-family restoration | **PASS with explicit ledgers** |
| principal term | **PASS** |
| zero-mode density/cancellation | **PASS** |
| literal `S~R` endpoint | **PASS** |
| `s not| L` two-level repair | **PASS; no naive `nu -> 2nu` claim** |
| Route166 power polygon changes | **NO** |
| G411 comparison | **NO OUTPUT EXISTS** |
| stronger first-high bypass | **HOSTILE-CERTIFIED by G413/G425/G426 -> Route179** |
| direct prefix theorem still necessary | **NO; now optional corroboration** |
| Goldbach | **OPEN** |

**Goldbach remains OPEN.**
