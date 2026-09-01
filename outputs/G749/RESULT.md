# G749 RESULT — hostile source/local audit of G743/G744 I30 pair normalization

Date: 2026-09-01  
Durable child: `goldbach-g749-260901`  
Logical session: `s_97b0022082679d9bc99e1210`

## Verdict

\[
\boxed{\textbf{LOCAL NORMALIZATION PASS; GLOBAL POSITIVE-NORM CLAIM NEEDS ONE QUALIFICATION}}
\]

G749 independently re-opened the primary DFI and Drappeau sources and hostile-audited the frozen G743/G744 pair-normalization claims prime by prime.

The local repaired algebra is sound:

1. the two repaired character packets really share the same primitive DFI residue;
2. their product is one Dirichlet character on a divisor of the common `q`;
3. on `p^e||q`, if that product character has primitive conductor `p^t`, then the normalized common-`r` transform is supported on the unique physical layer
   \[
   v_p(d)=e-t,
   \]
   has squared size `p^{-t}` there, and therefore contributes `p^{-e+o(1)}` after the physical `d`-layer is counted;
4. the principal-product-character Ramanujan layers give the same `O(p^{-e})` energy scale;
5. the dyadic cell `p^e||q` has cardinality density `O(p^{-e})` inside `q\asymp Q`;
6. the repaired generalized-cusp data are source-legal at character-wise level
   \[
   L_\chi=S d_\chi,
   \]
   with
   \[
   g_\chi=(S,d_\chi),\qquad
   w_\chi=d_\chi/g_\chi,
   \]
   exact geometric factor `sqrt(w_chi)`, Fourier dilation `k->w_chi k`, and unchanged Bessel argument;
7. consequently the purely local exponent identity used by G743 is exact:
   \[
   r_++r_--2e
   =-\min(e,M_+)-\min(e,M_-),
   \qquad r_\pm=(e-M_\pm)_+.
   \]

So there is no hidden local overlap factor missing from G743.

However, one sentence in the global interpretation must be weakened. G743 promotes the local factor above to a post-spectral positive pair-interface envelope

\[
\mathcal E_{\rm raw,cell}\ll
P^{6+o(1)}\mathfrak D_{\rm cell}^{-1}.
\]

The primary sources and frozen ancestry audited here do not separately prove that the dyadic `q`-cell density may be inserted into an already positive **pair-Gram norm** with no additional cost if the common `q` itself has first been split. At `q\asymp Q`, an ordinary positive Cauchy separation of the `q`-sum can cost a factor of order `Q`; at the top DFI scale this is `P^{1/2+o(1)}`. Therefore the safe statement is:

> **No fixed local normalization debt remains provided the future theorem keeps the common `q,r,d` packet coherent, or proves an equivalent weighted-`q` estimate before positive separation. Common `r,d` alone is not a sufficient theorem hypothesis.**

This is a qualification of G743's global positive-majorant wording, not a refutation of its local p-adic compensation.

G744 already points in the correct direction: its proposed DFI-conditioned pair-matrix theorem retains common `q,r,d,k`, and its fixed-transform-fiber rank bound `rank Omega<=phi(q)` is algebraically correct. G744 therefore survives this audit after making the common-`q` requirement explicit.

The unconditional global target remains exactly the hostile physical target

\[
\boxed{
\sum_{d,k}|\mathscr B_{\rm off}(d,k)|^2
\ll P^{11/2-2\delta+o(1)}.
}
\tag{0.1}
\]

Relative to the hostile coefficient-blind physical scale `P^{6+o(1)}`, every valid future pair-Gram / pair-trace theorem must provide

\[
\boxed{P^{1/2+2\delta-o(1)}}
\tag{0.2}
\]

of genuine covariance gain in the worst cell.

If a dyadic `q`-channel of size `Q=P^{\alpha+o(1)}` can be exploited for a full gain `Q`, then the still-missing gain is

\[
\boxed{P^{1/2+2\delta-\alpha-o(1)}}.
\tag{0.3}
\]

At the top DFI scale `\alpha=1/2`, even an ideal full `q` gain still leaves

\[
\boxed{P^{2\delta-o(1)}}
\tag{0.4}
\]

to be produced by common-`k` delocalization, a nonseparable pair trace, or another genuinely new covariance mechanism. This is the exact global power target for the next pair-Gram theorem in the G744 architecture.

I30 remains OPEN. Goldbach remains OPEN.

---

## 1. Frozen inputs and source status

The frozen G743 and G744 results were hash-checked before use:

```text
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
10c340c0294a32fd87b646ea4720c50cbed43b5ef0937beea7c0306e9de6c640  outputs/G744/RESULT.md
```

Both files are read-only and their hashes match their recorded `RESULT.sha256` files.

Other audited project inputs:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
97eaacd75170b5172450a55da51e392f9be13b26eb79f8f9cd7e9c2302b9a445  tasks/G749.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
c4a669e680c4f5c2a0c391a7adfe65b69a70259a4f7d2805d2925d3f85a3050a  outputs/G684/RESULT.md
7455f96ad4031eb6bc51883c4ece70b828a16895a93219a585969c245d489063  outputs/G717/RESULT.md
```

Primary sources directly re-opened:

```text
d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be  outputs/G616/sources/assing_blomer_li_2005.13915.tex
871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763  outputs/G56/drappeau_src/divtm-siegel.tex
```

The DFI source-facing facts used positively are exactly those printed in Assing--Blomer--Li Lemma `lem4`:

\[
\delta_{n=0}
=
\sum_{q\ll T^{1/2}}\frac1q
\sum_{r\bmod q}^{*}e_q(rn)\Delta_q(n),
\]

with `Delta_q(n)=0` outside `q<<T^(1/2)` and derivative size `T^{-1/2}|n|^{-j}` in the stated range.

The Drappeau source-facing facts used positively are:

- the standard generalized-cusp scaling matrix with `[q,w^2]`;
- singularity criterion `cond(chi)|q/(w,q/w)`;
- Kuznetsov/Petersson geometric kernel `S_{ab}(m,n;c)/c` with Bessel argument `4pi sqrt(mn)/c`;
- spectral normalization with `sqrt(mn) rho(m)rho(n)`;
- regular large-sieve cusp factor
  \[
  \mu(\mathfrak a)=(w,q/w)/q.
  \]

No withdrawn/corrected theorem is used positively.

---

## 2. Common product-character orthogonality — PASS

Fix one prime and write

\[
p^e\Vert q.
\]

The two one-side residual phases arise from

\[
e_q(+r s_+c_+),\qquad e_q(-r s_-c_-),
\qquad (r,q)=1.
\]

After the exact residual-conductor reduction and the G684 character expansion, the `r`-dependence of each side is a Dirichlet character of the common primitive DFI residue, up to fixed unit factors and harmless conjugation. Multiplying the plus/minus coefficients therefore produces one character `psi` on a divisor of `q`.

Let its primitive p-adic conductor be `p^t`, `0<=t<=e`, and define

\[
\mathcal R_{p^e}(d;\psi)
=
\frac1{p^e}
\sum_{r\bmod p^e}^{*}
\overline\psi(r)e_{p^e}(-dr).
\tag{2.1}
\]

### Nonprincipal case `t>0`

Write a unit modulo `p^e` as a class modulo `p^t` plus a lift variable. The lift sum is a complete additive geometric progression. Hence it vanishes unless

\[
p^{e-t}\mid d.
\]

If `d=p^{e-t}d_0`, the remaining primitive Gauss sum modulo `p^t` vanishes when `p|d_0` and has magnitude `p^{t/2}` when `(d_0,p)=1`. Therefore

\[
\boxed{
\mathcal R_{p^e}(d;\psi)=0
\quad\text{unless}\quad
v_p(d)=e-t,
}
\tag{2.2}
\]

and on the unique live layer

\[
\boxed{
|\mathcal R_{p^e}(d;\psi)|^2=p^{-t}.
}
\tag{2.3}
\]

This is valid for odd primes and for the 2-adic primitive characters as well.

### Principal case `t=0`

The sum is the normalized Ramanujan sum. For `q=p^e`,

\[
\frac{c_{p^e}(d)}{p^e}
=
\begin{cases}
0,&v_p(d)<e-1,\\
-1/p,&v_p(d)=e-1,\\
1-1/p,&v_p(d)\ge e.
\end{cases}
\tag{2.4}
\]

Again the energy average is concentrated on sparse physical valuation layers.

**Verdict:** G743's product-character selector is correct.

---

## 3. Physical `d` valuation matching — PASS

The physical `d` range has length `P^{1+o(1)}`, while `p^e|q` and `q<=P^{1/2+o(1)}`. Hence every required p-adic valuation layer is short enough that elementary counting is uniform:

\[
\#\{d\in I:v_p(d)=j\}
\ll |I|p^{-j}+1.
\]

For `t>0`, combining the layer density `p^{-(e-t)+o(1)}` with (2.3) gives

\[
p^{-(e-t)}p^{-t}=p^{-e}.
\tag{3.1}
\]

For the principal case, the two Ramanujan layers in (2.4) give

\[
O(p^{-e-1})+O(p^{-e})=O(p^{-e}).
\tag{3.2}
\]

No `d`-orthogonality is being claimed here. This is only a coefficient-blind support/counting gain after the exact `r`-sum has already been performed. Therefore G744's warning that one cannot diagonalize `r,r'` by a bare `d`-sum is not in conflict with (3.1).

**Verdict:** PASS.

---

## 4. Dyadic `q`-cell density — locally correct, globally conditional

For a dyadic block `q\asymp Q`, elementary counting gives

\[
\#\{q\asymp Q:v_p(q)=e\}
\ll Qp^{-e}.
\tag{4.1}
\]

Thus the relative cardinality density is `O(p^{-e})`. This part of G743 is correct.

The hostile issue is how this density is used after spectral reparametrization.

The DFI formula places the common `q` **inside the amplitude** before the final physical square:

\[
\mathscr B(d,k)
=
\sum_q\frac1q
\sum_{r\bmod q}^{*}e_q(-rd)\,\mathcal P_{q,r,d,k}.
\tag{4.2}
\]

If one first splits the `q` values positively, ordinary Cauchy on `q\asymp Q` may cost `Q`. A weighted Cauchy using the printed `1/q` changes where that factor occurs but does not by itself prove a free `q`-orthogonality theorem for the moving pair packet. Therefore the mere count (4.1) is not, by itself, a theorem that the final positive pair-Gram norm receives the same `p^{-e}` factor.

What is safe is either:

1. keep the common `q` inside the eventual pair theorem together with `r,d,k`; or
2. prove a source-facing weighted-`q` large-sieve/orthogonality estimate strong enough to justify the density before any positive `q` split.

This is exactly the kind of extra coherence already present in G744's schematic theorem (11.1).

**Verdict:** the local density count passes; G743's global positive-norm promotion requires the explicit common-`q` qualification.

---

## 5. Generalized-cusp normalization — PASS

The G684 repaired one-side data are source-legal.

For primitive parent conductor `d_chi|v`, set

\[
L_\chi=S d_\chi,
\qquad
 g_\chi=(S,d_\chi),
\qquad
 w_\chi=d_\chi/g_\chi.
\tag{5.1}
\]

Drappeau's cusp singularity criterion at level `L_chi` and denominator `S` requires

\[
d_\chi\mid \frac{L_\chi}{(S,L_\chi/S)}
=
\frac{S d_\chi}{(S,d_\chi)}
=S w_\chi,
\]

which is automatic because `g_chi|S`. Thus the character-wise moving level is source-legal.

The source geometric modulus is

\[
C=S\sqrt{w_\chi}\,c_0.
\]

Since the source Kuznetsov kernel contains `1/c`, replacing the ordinary modulus `Sc_0` by `C` contributes the exact outside factor

\[
\sqrt{w_\chi}.
\]

At the same time the Fourier index becomes `w_chi k`, and the Bessel argument is identically unchanged:

\[
\boxed{
\frac{4\pi\sqrt{m w_\chi k}}
{S\sqrt{w_\chi}c_0}
=
\frac{4\pi\sqrt{mk}}{Sc_0}.
}
\tag{5.2}
\]

The cusp numerator packet remains a one-count partition of the ordinary Kloosterman variables; no hidden `w_chi`-fold term multiplicity is source-required.

**Verdict:** PASS.

---

## 6. Character/cusp coefficient mass and local compensation — PASS as an algebraic ledger

G717 proved that if one positively separates the full repaired `(chi,u)` packet on one side, its coefficient-square mass is

\[
\mathfrak J(v,S)=v^{1+o(1)}.
\]

On `p^e||q`, let

\[
M_\pm=v_p(S_\pm),
\qquad
r_\pm=(e-M_\pm)_+.
\]

The two-side packet can therefore cost

\[
p^{r_++r_-+o(1)}.
\tag{6.1}
\]

If one has both certified local compensations

- common `r` + physical `d`: `p^{-e+o(1)}`;
- dyadic `q`-cell density inside the same coherent/weighted `q` theorem: `p^{-e+o(1)}`;

then

\[
\begin{aligned}
p^{r_++r_--2e}
&=p^{-\min(e,M_+)-\min(e,M_-)}\\
&\le1.
\end{aligned}
\tag{6.2}
\]

Equality occurs exactly at `M_+=M_-=0`.

The identity (6.2) was independently finite-checked in G749 together with the Gauss selector; no counterexample was found, including 2-adic samples.

The qualification is not the exponent algebra. It is that the second compensating factor must be realized **inside the same global pair estimate**, not appended after a positive `q` separation.

---

## 7. Audit of G744's two new algebraic structures

### 7.1 Common-`k` Schur/Bessel inequality

If

\[
A_{k\ell}=\langle u_\ell,u_k\rangle,
\qquad
B_{k\ell}=\langle v_\ell,v_k\rangle,
\]

then the tensor columns `u_k\otimes v_k` have Gram `A\circ B`. For PSD `B`, write

\[
B_{k\ell}=\sum_j\overline{b_{jk}}b_{j\ell},
\quad D_j=\operatorname{diag}(b_{jk}).
\]

Then

\[
A\circ B=\sum_jD_j^*AD_j,
\]

so

\[
\boxed{
\|A\circ B\|
\le
\min\big(\|A\|\max_kB_{kk},\|B\|\max_kA_{kk}\big).
}
\tag{7.1}
\]

This is correct. It gives a power gain only when a full one-side frame norm is power-larger than its largest single-column mass.

### 7.2 Fixed-transform-fiber DFI rank

After all auxiliary transform parameters are fixed,

\[
\Omega_{q,d,\xi}
=
\sum_{r\bmod q}^{*}
 e_q(-rd)
 a^+_{q,r,d,\xi}(a^-_{q,r,d,\xi})^*.
\]

Each summand has rank at most one, so

\[
\boxed{\operatorname{rank}\Omega_{q,d,\xi}\le\varphi(q).}
\tag{7.2}
\]

This is correct as a fiber statement. It does not imply a global rank bound after integrating/summing over `xi`, and it does not give free `r`-orthogonality after the `d` square is opened.

**Verdict:** G744's algebraic refinements PASS.

---

## 8. Exact global power target for the future pair-Gram theorem

The only unconditional raw/target comparison that survives every normalization choice is the hostile physical one:

\[
\mathcal E_{\rm raw}=P^{6+o(1)},
\qquad
\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)}.
\tag{8.1}
\]

Therefore the future theorem must save

\[
\boxed{P^{1/2+2\delta-o(1)}}.
\tag{8.2}
\]

The safest theorem statement is not a family-cardinality assertion. It is a direct coherent operator estimate for the full DFI-conditioned repaired pair packet:

\[
\boxed{
\sum_{d,k}
\left|
\sum_{q\ll P^{1/2+o(1)}}\frac1q
\sum_{r\bmod q}^{*}e_q(-rd)
\,\mathcal P_{q,r,d,k}
\right|^2
\ll P^{11/2-2\delta+o(1)},
}
\tag{8.3}
\]

where `P_{q,r,d,k}` must retain

- both balanced physical arrays;
- exact Gauss coefficients;
- character-wise primitive levels;
- generalized-cusp labels;
- unequal dilations `w_{chi_+}k,w_{chi_-}k`;
- the exact `sqrt(w_chi)` source factors;
- all Maaß, holomorphic and Eisenstein pieces;
- inherited gcd/localizer/far-frequency restrictions;
- auxiliary transform norms;
- fixed adversarial target;
- common `q,r,d,k` until the estimate has already captured their covariance.

### Dyadic `q`-channel form

If `q\asymp Q=P^{\alpha+o(1)}` and a new theorem extracts a genuine energy gain `Q` from the DFI `r`-channel, then the remaining gain is

\[
\boxed{
P^{1/2+2\delta}/Q
=P^{1/2+2\delta-\alpha+o(1)}.
}
\tag{8.4}
\]

At `Q=P^{1/2+o(1)}` this is exactly `P^{2\delta+o(1)}`. Hence the common-`r` channel, even perfectly exploited at the top scale, is not by itself enough.

### Common-`k` sufficient product target

If the residual gain is supplied by the common-`k` Schur inequality (7.1), write one-side frame bounds `B_\pm` and largest column masses `D_\pm`. A sufficient combined target is

\[
\boxed{
Q\,\max\left(\frac{B_+}{D_+},\frac{B_-}{D_-}\right)
\ge P^{1/2+2\delta-o(1)}.
}
\tag{8.5}
\]

No audited present theorem supplies (8.5) for the repaired moving character/cusp packet.

This is the sharp quantitative formulation left by G743/G744 after hostile normalization repair.

---

## 9. Classification table

| Claim | G749 verdict |
|---|---|
| frozen G743/G744 inputs hash-valid | **PASS** |
| DFI `1/q`, primitive `r`, `q<<P^(1/2)` source normalization | **PASS / primary source** |
| product of repaired `r`-characters is one character modulo divisor of `q` | **PASS** |
| nonprincipal selector `v_p(d)=e-t`, `|R|^2=p^-t` | **PASS / proved** |
| principal Ramanujan layers give `O(p^-e)` after `d` counting | **PASS / proved** |
| physical `d` layer contributes `p^-e` | **PASS** |
| dyadic `p^e||q` count is `O(Q/p^e)` | **PASS** |
| character-wise level `S d_chi` | **PASS / source-legal** |
| `w_chi=d_chi/(S,d_chi)` and exact `sqrt(w_chi)` | **PASS / source-legal** |
| Bessel scale unchanged | **PASS / exact identity** |
| local net exponent `p^-min(e,M_+)-min(e,M_-)` | **PASS if q-density is realized in same coherent estimate** |
| common `r,d` alone guarantees no positive post-spectral norm debt | **REPAIR: common `q` or equivalent weighted-q theorem also required** |
| unconditional post-spectral positive envelope `P^6/D_cell` already fully certified | **NOT YET as a separated positive pair-Gram norm** |
| G744 Schur/Bessel lemma | **PASS** |
| G744 fixed-fiber rank `<=phi(q)` | **PASS** |
| full ideal top-`q` gain alone closes I30 | **NO; still misses `P^(2delta)`** |
| exact worst-cell future gain | **`P^(1/2+2delta)`** |
| exact absolute future energy target | **`P^(11/2-2delta)`** |
| I30 | **OPEN** |
| Goldbach | **OPEN** |

---

## Bottom line

G743 found a real local compensation mechanism. The character/cusp packet does not carry an unavoidable extra overlap power once the primitive DFI residue is recombined with the physical `d` variable, and the source-facing cusp/width/Bessel bookkeeping is correct. No hidden p-adic normalization error was found.

The hostile repair is global: the second `p^{-e}` is a dyadic **q-family density**, not a pointwise local scalar. It becomes a legitimate compensation only inside an estimate that has not already destroyed the common `q` structure. Therefore the next theorem must preserve `q,r,d,k` jointly, not merely `r,d`.

With that repair, G744 is the better final interface. Its DFI low-channel structure and common-`k` Schur geometry identify where a new theorem could live, but the required power remains uncompromising:

\[
\boxed{P^{1/2+2\delta}}
\]

in the worst cell, or after an ideal top-scale `Q=P^{1/2}` DFI-channel gain, a still-new

\[
\boxed{P^{2\delta}}
\]

of additional covariance.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
