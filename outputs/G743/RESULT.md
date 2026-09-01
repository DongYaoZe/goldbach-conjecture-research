# G743 RESULT — full repaired I30 overlap-normalization compensation audit

Date: 2026-09-01  
Durable child: `goldbach-g743-260831`

## Verdict

\[
\boxed{\textbf{POSITIVE NORMALIZATION CLOSURE; THE TWO-SPECTRUM COVARIANCE REMAINS OPEN}}
\]

G743 resolves the normalization question left open by Route344/G684 and sharpened by G713/G717, but it does **not** prove the missing I30 analytic covariance theorem.

The main conclusion is:

> **After the repaired Route344 character packets, primitive character-wise levels, generalized cusp packets, exact `sqrt(w_chi)` source factor, Fourier dilation `k -> w_chi k`, and common DFI variables are propagated coherently, no new fixed positive power is forced into the raw I30 energy.**

More precisely, on every fixed p-adic DFI cell `p^e || q`, if

\[
M_\pm:=v_p(S_\pm),
\qquad
r_\pm:=(e-M_\pm)_+,
\]

then the worst positive coefficient-square mass of the repaired character--cusp packet is

\[
p^{r_++r_-+o(1)}.
\]

If the common DFI residue `r` is kept until the two repaired sides are recombined, the product character in that common `r`-sum gives, together with the physical `d`-family, a uniform local energy factor `p^{-e}`. The dyadic DFI-modulus cell `p^e || q` itself has cardinality density `p^{-e}`. Hence the complete local normalization factor is

\[
\boxed{
p^{r_++r_--2e+o(1)}
=
p^{-\min(e,M_+)-\min(e,M_-)+o(1)}
\le 1.
}
\tag{0.1}
\]

Equality at the p-power level occurs only when

\[
M_+=M_-=0,
\]

i.e. the locally coprime cell. Any genuine overlap receives a favorable local density factor. A fixed **global** power saving occurs only when the product of those favorable local factors is itself `P^{Omega(1)}`; a single fixed small prime gives only a constant-factor improvement.

Consequently the hostile-certified physical ledger is genuinely the correct worst-case repaired ledger:

\[
\boxed{\mathcal E_{\rm raw}=P^{6+o(1)}},
\qquad
\boxed{\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)}}.
\tag{0.2}
\]

Thus the worst remaining I30 covariance deficit is still

\[
\boxed{P^{1/2+2\delta}},
\tag{0.3}
\]

and the worst normalization cell is the old coprime sector, not a deep p-adic overlap sector.

This does **not** say that one may split the repaired character/cusp families into separate positive norms and then apply one-cusp Drappeau large sieves for free. That is a different, later analytic operation. G717 correctly showed that such a premature split can create a conductor-size family cost. G743's conclusion is instead that the **exact paired spectral interface itself** carries no extra fixed-power normalization debt once the common DFI `r`, physical `d`, and `q`-cell density are kept attached.

I30 remains OPEN. Goldbach remains OPEN.

---

## 1. Certified physical starting ledger

Route305/G649 gives the fixed-adversarial-target I30 geometric energy

\[
\mathcal C_{d,k}
=
\sum_b
\Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b),
\tag{1.1}
\]

with both balanced product arrays and all inherited gcd/localizer restrictions retained. The physical energy is

\[
\mathcal E_{\rm phys}
=
\sum_{d,k}|\mathcal C_{d,k}|^2.
\tag{1.2}
\]

The hostile-certified coefficient-blind scale and sufficient target are

\[
\boxed{\mathcal E_{\rm phys}\ll P^{6+o(1)}},
\tag{1.3}
\]

\[
\boxed{\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)}}.
\tag{1.4}
\]

The literal same-`b` diagonal is only

\[
P^{5+o(1)},
\]

hence is subcritical for fixed `delta<1/4`.

The coefficient-preserving DFI separation is

\[
s_+c_+-s_-c_--d=0
\]

and the primary DFI delta formula gives

\[
\delta_{n=0}
=
\sum_{q\ll P^{1/2+o(1)}}\frac1q
\sum_{r\bmod q}^{*}
 e_q(rn)\Delta_q(n).
\tag{1.5}
\]

Therefore the two balanced geometric blocks share the same

\[
\boxed{q,r,d,k}.
\tag{1.6}
\]

No Mobius/kappa/root-number sign erased by the inherited positive physical energy is reused below.

---

## 2. Repaired Route344 one-side packet

Fix one side and one p-adic valuation cell. Route344/G684 gives

\[
v=\frac q{(q,sc)},
\qquad
c=hc_0,
\qquad
S=sh,
\qquad
(c_0,v)=1.
\tag{2.1}
\]

The residual additive phase is expanded exactly as

\[
e_v(\alpha c_0)
=
\sum_{\chi\bmod v}
A_v(\chi;\alpha)\overline\chi(c_0),
\tag{2.2}
\]

where

\[
A_v(\chi;\alpha)
=
\frac{\overline\chi(\alpha)\tau_v(\chi)}{\varphi(v)},
\qquad
\sum_{\chi\bmod v}|A_v(\chi;\alpha)|^2=1.
\tag{2.3}
\]

For primitive parent `chi*` with conductor `d_chi | v`, the source-legal data are

\[
L_\chi=S d_\chi,
\qquad
g_\chi=(S,d_\chi),
\qquad
w_\chi=\frac{d_\chi}{g_\chi}.
\tag{2.4}
\]

The normalized generalized-cusp geometric identity has the exact factor

\[
\sqrt{w_\chi}
\]

and uses

\[
k\mapsto w_\chi k,
\qquad
C=S\sqrt{w_\chi}\,c_0.
\tag{2.5}
\]

The Bessel argument is unchanged identically:

\[
\boxed{
\frac{4\pi\sqrt{m\,w_\chi k}}
{S\sqrt{w_\chi}\,c_0}
=
\frac{4\pi\sqrt{mk}}{Sc_0}.
}
\tag{2.6}
\]

Thus the `w_chi` dilation does not move a cell to a new Bessel-transform scale. It changes the source Fourier index and normalization, but not the physical oscillatory scale.

The character-wise automorphic level `L_chi=S d_chi` is genuine metadata and must remain attached to any later spectral theorem. It is **not**, by itself, a multiplicity factor in the exact Kuznetsov identity.

---

## 3. The apparent positive character--cusp debt

G717 proved the exact power-scale formulas

\[
\mathfrak M(v,S)
:=
\sum_{\chi\bmod v}
|A_v(\chi;\alpha)|^2w_\chi
\asymp
\frac{v}{(S,v)},
\tag{3.1}
\]

and, if the generalized cusp numerator packet is also separated positively,

\[
\mathfrak J(v,S)
:=
\sum_{\chi\bmod v}
|A_v(\chi;\alpha)|^2
w_\chi\varphi(g_\chi)
=
v^{1+o(1)}.
\tag{3.2}
\]

This is a real guardrail. It means that if the `(chi,u)` packet is Cauchy-separated before its original DFI coupling is used, one side can apparently cost a full residual conductor.

On one prime-power DFI cell put

\[
p^e\Vert q,
\qquad
M=v_p(S),
\qquad
r=(e-M)_+.
\tag{3.3}
\]

Then `p^r` is the p-part of the residual modulus `v`, and (3.2) gives one-side coefficient-square mass

\[
p^{r+o(1)}.
\tag{3.4}
\]

For the plus/minus pair the naive separated mass is therefore

\[
\boxed{p^{r_++r_-+o(1)}}.
\tag{3.5}
\]

G743's task is to decide whether this is a genuine physical raw-energy loss. It is not.

---

## 4. New lemma: the common DFI `r`-sum restores the product character

The crucial point is that the plus and minus Gauss packets are not independent. Their additive coefficients both contain the **same DFI unit residue `r mod q`**.

After multiplying the two local character coefficients, the `r`-dependence is one Dirichlet character `psi` modulo a divisor of `q` (up to harmless conjugation/sign convention). Lift `psi` to modulus `q` and write its primitive p-adic conductor as

\[
p^t,
\qquad 0\le t\le e.
\]

The p-part of the normalized common-`r` transform is

\[
\mathcal R_{p^e}(d;\psi)
:=
\frac1{p^e}
\sum_{r\bmod p^e}^{*}
\overline\psi(r)e_{p^e}(-dr).
\tag{4.1}
\]

### 4.1 Nonprincipal product character

If `t>0`, `psi*` is primitive modulo `p^t`. Writing a unit modulo `p^e` by its class modulo `p^t` and a lift variable gives an inner geometric progression. It vanishes unless

\[
p^{e-t}\mid d.
\]

If `p^{e-t+1}|d`, primitive Gauss orthogonality kills the remaining sum. Therefore

\[
\boxed{
\mathcal R_{p^e}(d;\psi)=0
\quad\text{unless}\quad
v_p(d)=e-t.
}
\tag{4.2}
\]

On the unique surviving valuation layer, the unnormalized sum has magnitude

\[
p^{e-t}\,p^{t/2},
\]

so

\[
\boxed{
|\mathcal R_{p^e}(d;\psi)|^2=p^{-t}
\quad\text{when}\quad v_p(d)=e-t.
}
\tag{4.3}
\]

The physical `d` interval has length `P^{1+o(1)}`, while `p^e|q` and `q\ll P^{1/2+o(1)}`. Hence the valuation layer `v_p(d)=e-t` has relative cardinality

\[
p^{-(e-t)+o(1)}.
\]

Combining with (4.3), uniformly in `t`, gives

\[
\boxed{
\text{common-}r\text{ transform + physical }d\text{ density}
\ \ll\ p^{-e+o(1)}.
}
\tag{4.4}
\]

### 4.2 Principal product character

For `t=0`, (4.1) is the normalized Ramanujan sum. For `q=p^e`,

\[
\frac{c_{p^e}(d)}{p^e}
=
\begin{cases}
0,&v_p(d)<e-1,\\
-1/p,&v_p(d)=e-1,\\
1-1/p,&v_p(d)\ge e.
\end{cases}
\tag{4.5}
\]

The corresponding squared size times physical `d`-density is

\[
O(p^{-e-1})+O(p^{-e})
=
O(p^{-e}).
\tag{4.6}
\]

Thus (4.4) holds for the principal product character as well.

### 4.3 Composite `q`

CRT makes (4.1)--(4.6) multiplicative over prime powers. Therefore this compensation is legal for arbitrary DFI modulus `q`, not merely squarefree `q`.

**Classification:** `proved_lemma`.

---

## 5. The second factor: p-adic density of the DFI modulus cell

Dyadically restrict

\[
q\asymp Q,
\qquad Q\le P^{1/2+o(1)}.
\]

For fixed `p^e`,

\[
\#\{q\asymp Q:v_p(q)=e\}
\ll \frac{Q}{p^e}.
\tag{5.1}
\]

Inside one dyadic DFI block the factor `1/q` and all smooth delta-symbol seminorms are uniform up to constants/polylogarithms. Consequently the coefficient-blind positive `q`-norm inherits the exact power-scale cell density

\[
\boxed{p^{-e+o(1)}}.
\tag{5.2}
\]

This is cardinality, not oscillatory cancellation, and therefore remains legal after the physical positive energy has been formed.

Combining (4.4) and (5.2) gives total DFI/physical compensation

\[
\boxed{p^{-2e+o(1)}}.
\tag{5.3}
\]

---

## 6. Full local compensation identity

Return to the repaired pair mass (3.5). On the fixed cell let

\[
r_+=(e-M_+)_+,
\qquad
r_-=(e-M_-)_+.
\]

The character--cusp packet contributes at most

\[
p^{r_++r_-+o(1)}.
\]

The coherent common-`r`/physical-`d` and DFI-`q` densities contribute

\[
p^{-2e+o(1)}.
\]

Hence the net p-adic normalization is

\[
\begin{aligned}
 p^{r_++r_--2e+o(1)}
&=
 p^{-\{e-r_+\}-\{e-r_-\}+o(1)}\\
&=
\boxed{
 p^{-\min(e,M_+)-\min(e,M_-)+o(1)}.
}
\tag{6.1}
\end{aligned}
\]

This is never a positive power loss.

The equality condition is exact:

\[
\boxed{
 r_++r_-=2e
 \iff M_+=M_-=0.
}
\tag{6.2}
\]

Thus the locally worst repaired normalization cell is exactly the no-overlap/coprime cell. Every genuine overlap is favorable at that prime.

This is the compensation that G713/G717 could not certify when the character/cusp packet was examined in isolation.

**Classification:** `proved_lemma` from G717's packet-mass lemma plus §§4--5.

---

## 7. Global cellwise raw exponent

For a complete p-adic cell define its deterministic normalization credit

\[
\mathfrak D_{\rm cell}
:=
\prod_{p^e\Vert q}
 p^{\min(e,M_{+,p})+\min(e,M_{-,p})}.
\tag{7.1}
\]

The local factors multiply by CRT and independent valuation counting. Therefore the repaired exact pair interface has the coefficient-blind cellwise envelope

\[
\boxed{
\mathcal E_{\rm raw,cell}
\ll
P^{6+o(1)}\mathfrak D_{\rm cell}^{-1}.
}
\tag{7.2}
\]

Put

\[
\vartheta_{\rm cell}
:=
\frac{\log \mathfrak D_{\rm cell}}{\log P}\ge0.
\tag{7.3}
\]

Then

\[
\boxed{
\mathcal E_{\rm raw,cell}
\ll
P^{6-\vartheta_{\rm cell}+o(1)}.
}
\tag{7.4}
\]

The sufficient global target remains

\[
P^{11/2-2\delta+o(1)}.
\]

Hence the amount of further covariance gain required on this cell is at most

\[
\boxed{
P^{\max(0,\,1/2+2\delta-\vartheta_{\rm cell})+o(1)}.
}
\tag{7.5}
\]

Consequences:

1. **Worst cells:** `vartheta_cell=0`, including the globally coprime residual geometry. They still require the full `P^(1/2+2delta)` gain.
2. **Polynomial-overlap cells:** if `mathfrak D_cell=P^{theta+o(1)}` with fixed `theta>0`, the required analytic gain drops by exactly `P^theta`.
3. **Automatically subcritical cells:** if
   \[
   \vartheta_{\rm cell}>1/2+2\delta,
   \]
   the normalization density alone places the cell below the target.
4. A single fixed small overlapping prime gives only a constant credit and must not be advertised as a fixed `P`-power saving.

The restoration over valuation patterns costs only divisor-type `P^{o(1)}` bookkeeping, so it does not change these fixed exponents.

---

## 8. Why the Bessel/Fourier normalization is now safe

The apparent Route344 danger came from three pieces being viewed separately:

- `sqrt(w_chi)` from the geometric `1/c` normalization;
- the Fourier index `w_chi k`;
- the moving generalized-cusp family.

The first two do not alter the physical Bessel scale because of (2.6). The full coefficient-square effect of the first and the cusp packet is already included in `mathfrak J(v,S)=v^{1+o(1)}`. Section 6 then compensates precisely that worst conductor mass at the exact paired DFI level.

Therefore there is no additional `w_chi` factor to append to (7.2). Doing so would double-count the normalization debt.

Character-wise levels `L_chi=S d_chi` likewise remain part of the spectral index set, but exact Kuznetsov is an identity: one may not charge Weyl-law family cardinality as an extra raw factor unless a subsequent positive spectral estimate actually performs that separation.

---

## 9. Important boundary: this does not prove a separated one-spectrum large sieve

Drappeau's primary regular-spectrum large sieve says, for one fixed singular cusp and multiplier conductor `q0`,

\[
T^2+q_0^{1/2}\mu(\mathfrak a)N^{1+\varepsilon}.
\tag{9.1}
\]

On Route344 character-wise data,

\[
\mu(\mathfrak a)=\frac1{S w_\chi},
\qquad N\asymp w_\chi K,
\]

so the `N`-term becomes

\[
\frac{K\sqrt{d_\chi}}S.
\tag{9.2}
\]

Equation (9.2) is a **later theorem cost**, not a raw normalization multiplier. If one first separates every `chi` and cusp `u` and then applies (9.1) independently, the common DFI product-character orthogonality in §4 is already gone. G743 does not certify that architecture.

This distinction is essential:

- **certified here:** exact paired repaired spectral interface has the same worst raw power `P^6` as the physical object;
- **not certified here:** a product of separate fixed-cusp large-sieve bounds attains `P^6`;
- **still missing:** a moving pair/Schur-product spectral theorem that exploits the common `q,r,d,k` before such separation and gains the remaining (7.5).

Thus the normalization wall is closed without pretending that the analytic covariance wall is closed.

---

## 10. Consequence for Route366 / G713

Route366/G713 should now be read with the following quantitative repair.

The Cartesian pair-family product Gram remains the right post-PSD object, and the `p^2` rank obstruction to one standard RS cover remains intact. But the sentence

> “the old `P^6 -> P^(11/2-2delta)` ledger has not yet been re-certified after Route344”

can now be retired **at the exact paired normalization level**.

The correct maintained target is:

\[
\boxed{
\text{moving repaired pair/Schur-product covariance}
\quad\text{with worst deficit }P^{1/2+2\delta}.
}
\tag{10.1}
\]

The theorem must retain:

1. both balanced physical arrays;
2. common DFI `q,r`;
3. common physical `d,k`;
4. coherent plus/minus character packets;
5. character-wise primitive levels `S_\pm d_{\chi_\pm}`;
6. moving generalized cusp numerators;
7. unequal dilations `w_{\chi_+}k`, `w_{\chi_-}k`;
8. exact `sqrt(w_chi)` source normalization;
9. Maaß, holomorphic and Eisenstein spectra;
10. fixed adversarial target and all hostile-certified localizers.

It may use the local credit (7.1), but must not manufacture a gain by separately Cauchy-splitting the repaired packet and then reusing the common `r`-orthogonality afterward.

No audited current theorem proves (10.1).

---

## 11. Finite diagnostic

`outputs/G743/CHECKER.py` verifies:

- the exact common-`r` Gauss selector for odd prime powers `p=3,5,7`, `e<=3`;
- the full 2-adic analogue for `e<=5`;
- the nonprincipal formula `|R|^2=p^{-t}` on exactly `v_p(d)=e-t`;
- the principal Ramanujan layers;
- the local identity
  \[
  r_++r_--2e=-\min(e,M_+)-\min(e,M_-);
  \]
  on 23,416 valuation cells;
- equality only for `M_+=M_-=0`;
- Bessel-scale invariance under `k->wk`, `C->sqrt(w)C`;
- the elementary dyadic `q`-cell cardinality bound.

Final output:

```text
G743 CHECKER PASS
odd common-r Gauss cases= 116508
2-adic common-r Gauss cases= 682
max complex-roundoff= 2.768618667658984e-15
normalization ledger cases= 23416
equality cells are exactly M_+=M_-=0; count= 24
```

These checks are diagnostic only; the asymptotic conclusions use the exact algebra and source normalization above.

---

## 12. Provenance and source status

Frozen/project inputs directly inspected:

```text
E8D1F7E7EF9A959DFADDC2952520F962395EEF191C8C6E16169E530DACA19DBD  tasks/G743.md
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
4693EA31B7AFC84BC9D223139B4E6FB984A00C969221BD011067C44A30454B42  synthesis/PARENT_ROUTE_305_hostile_certified_I30_split_two_spectrum_interface.md
1D292D84EFE357DDAA6F7C65AFA79B6887C26B9E17F2E7256FF02B160436629F  synthesis/PARENT_ROUTE_319_hostile_certified_I30_moving_level_Hadamard_interface.md
21FCD83F9A03B0F0BCED2EE8BB893504014FEB43A276EDA10521C2AC6E997941  synthesis/PARENT_ROUTE_344_repaired_candidate_I30_padic_spectral_interface.md
DE60B9F415C5B500D6523FCC2D2C3E61EDD58FD0C2392E1AD8FEAB0D00A47A8B  synthesis/PARENT_ROUTE_366_repaired_candidate_I30_Schur_product_Gram.md
CE2E96C314AEB988FA6E7C3E33DD68741BFF8B1BF165FA6BFC8940DB3714F78A  outputs/G616/RESULT.md
01AC68604D66A586A18C5D0D99F553868E6923794412924848A25B0625B22493  outputs/G649/RESULT.md
59E8E40138B90C1B9A774B758C19A41DAFEDBE6D0CA2FDA1B02A86BC6B37FB34  outputs/G665/RESULT.md
6D0344836F9804EE795E68D6E0A5B0EB2838B7719C4C67DB9F109D13FEE58721  outputs/G680/RESULT.md
C4A669E680C4F5C2A0C391A7ADFE65B69A70259A4F7D2805D2925D3F85A3050A  outputs/G684/RESULT.md
721B65E86D28C971678A49FA76334901E983C80BB377E1E4EAB6EBC745E36098  outputs/G713/RESULT.md
7455F96AD4031EB6BC51883C4ECE70B828A16895A93219A585969C245D489063  outputs/G717/RESULT.md
```

Primary sources directly inspected for positive source-facing facts:

```text
871F1F293D2A72D940E8660804FF000B2A64DE87D0098BA2AAFCB5ECCF69B763  outputs/G56/drappeau_src/divtm-siegel.tex
D2CB54B4C7013A52E715E34109A476B578A5FA22143BF10FD2DAD2E2805636BE  outputs/G616/sources/assing_blomer_li_2005.13915.tex
```

The primary facts used are:

- DFI delta symbol with `q << P^(1/2)` and weight `1/q`;
- Drappeau's generalized-cusp Kuznetsov normalization `S/c`, Bessel argument `4 pi sqrt(mn)/c`, and spectral `sqrt(mn) rho(m)rho(n)`;
- Drappeau's cusp factor `mu(a)` only for the guardrail in §9, not as a proof of the new pair covariance.

No withdrawn/corrected theorem is used positively. No target averaging is introduced. No Lean/lake. No push.

---

## 13. Classification table

| Claim | G743 status |
|---|---|
| Route344 coherent Gauss-character packet | **source-audited input** |
| character-wise level `L_chi=S d_chi` | **source-audited input** |
| cusp width/dilation `w_chi=d_chi/(S,d_chi)` | **source-audited input** |
| normalized geometric `sqrt(w_chi)` factor | **source-audited input** |
| Bessel argument unchanged after dilation | **proved exact** |
| separated character+cusp mass `J(v,S)=v^(1+o(1))` | **G717 proved input** |
| common DFI `r` + physical `d` gives `p^-e` energy factor | **new proved lemma** |
| dyadic `p^e||q` DFI cell gives `p^-e` density | **proved counting** |
| net repaired cell factor (6.1) | **new proved lemma** |
| overlap forces an extra raw power loss | **REFUTED** |
| coprime cell is worst normalization cell | **PROVED at p-adic power scale** |
| repaired exact interface worst raw energy | **`P^(6+o(1))`, re-certified** |
| sufficient target | **`P^(11/2-2delta+o(1))`** |
| worst remaining deficit | **`P^(1/2+2delta)`** |
| separate fixed-cusp large sieves are automatically power-neutral | **NO / not proved** |
| moving repaired Schur-product covariance theorem | **OPEN** |
| I30 deleted | **NO** |
| Goldbach conjecture | **OPEN** |

---

## Bottom line

The repaired overlap geometry does **not** worsen the I30 exponent once it is normalized in the same coordinates in which it arose. The apparent conductor-size character/cusp mass is a consequence of looking at the packet after detaching it from the common DFI residue. Keep that residue coherent: product-character Gauss orthogonality forces a matching physical `d` valuation, while the corresponding DFI `q` valuation cell is itself sparse. Prime by prime the two densities exactly dominate the worst repaired packet mass.

Therefore Route344's normalization repair no longer blocks quoting the old physical worst-case deficit. The correct successor may again target a genuine moving pair/Schur-product spectral saving of

\[
\boxed{P^{1/2+2\delta}}
\]

on the worst coprime cells, with smaller demands on polynomial-overlap cells.

That analytic covariance theorem is still new and unproved.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
