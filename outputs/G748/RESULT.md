# G748 RESULT — strict-blind hostile duplicate of the I30 normalization closure

Date: 2026-09-01  
Durable child: `goldbach-g748-260901`  
Logical session: `s_40b434d296b1ccda9a59f13a`

## Verdict

\[
\boxed{\textbf{PASS — independent normalization closure, with one exact constant refinement}}
\]

G748 independently reaches the same fixed-power conclusion as G743, before reading G743 or Route377:

> **The exact coherent repaired two-side spectral interface has worst raw energy `P^(6+o(1))`; Route344's character/cusp/width repairs do not force an additional fixed positive power.**

The strict-blind conclusion was frozen first in `PROVISIONAL.md`, SHA-256

```text
72bc95e801839f3a4d14ba1f8eb0cde9e94f729414ddaecad0fb3caf46265280
```

Only after that freeze were `outputs/G743/RESULT.md` and Route377 opened.

The post-freeze hostile replay then re-derived the sharper local compensation used by G743. On a fixed prime-power DFI cell

\[
p^e\Vert q,
\qquad
M_\pm=v_p(S_\pm),
\qquad
r_\pm=(e-M_\pm)_+,
\]

the worst positive repaired character--cusp coefficient mass is

\[
p^{r_++r_-+o(1)}.
\]

Keeping the **same DFI unit residue** on both sides and only then taking the physical `d`-energy gives the exact full-period Parseval density

\[
\boxed{(1-1/p)p^{-e}}
\tag{0.1}
\]

for every fixed product-character conductor, including the principal Ramanujan case. Thus G743's `p^{-e+o(1)}` statement is correct at the power scale; G748 sharpens only the constant.

The exact valuation cell `p^e || q` among a dyadic `q~Q` block has cardinality density

\[
\ll p^{-e}.
\tag{0.2}
\]

Therefore the complete local fixed-power normalization factor is

\[
\boxed{
 p^{r_++r_--2e+o(1)}
 =p^{-\min(e,M_+)-\min(e,M_-)+o(1)}
 \le 1.
}
\tag{0.3}
\]

Equality at the p-power level occurs exactly when

\[
M_+=M_-=0.
\]

So the **worst normalization sector is the locally coprime sector**, not a deep-overlap sector. Genuine overlap can provide a local density credit; it gives a fixed global `P`-power improvement only if the product of those local credits is itself `P^{Omega(1)}`.

The hostile-certified physical ledger is therefore re-certified for the exact repaired interface:

\[
\boxed{\mathcal E_{\rm raw}=P^{6+o(1)}},
\qquad
\boxed{\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)}}.
\tag{0.4}
\]

The remaining worst analytic deficit is still

\[
\boxed{P^{1/2+2\delta}}.
\tag{0.5}
\]

This is **not** a proof of the missing moving pair-spectrum covariance theorem. A proof architecture that prematurely Cauchy-separates characters and generalized cusp labels can still manufacture a conductor-size positive-family tax, with a crude global envelope as bad as `P^(7+o(1))`. G748 proves that such a tax belongs to the larger separated positive majorant, not to the exact repaired physical/spectral packet.

**I30 remains OPEN. Goldbach remains OPEN.**

---

## 1. Strict-blind protocol and freeze

G748 was explicitly a strict-blind duplicate of G743. Before the provisional freeze, G748 read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G748.md`;
- repaired Route344;
- frozen G717 normalization warning/result;
- the certified Route305/G649 physical energy ledger;
- the certified Route319/G665 common-`q,r,d,k` two-spectrum interface;
- G684's repaired source-facing cusp/character normalization;
- Drappeau's primary TeX directly;
- the Assing--Blomer--Li primary TeX directly for the DFI delta statement.

Before the freeze G748 did **not** read:

- `outputs/G743/*`;
- Route377.

The independent conclusion was written to `PROVISIONAL.md`, hashed, and made read-only before comparison. It already concluded that:

1. character packets are Fourier coordinates, not new physical copies;
2. generalized cusp labels form a one-count partition, not a physical multiplicity;
3. `k -> w_chi k` is a source-coordinate dilation of the same physical base `k`;
4. the two sides must retain the same DFI residue and same physical `d,k`;
5. exact linear spectral reparametrization cannot by itself enlarge the scalar physical energy;
6. `P^7` can arise only after replacing the coherent packet by a larger separated positive norm.

Post-freeze comparison with G743/Route377 agreed and supplied the sharper prime-by-prime compensation formula. G748 then replayed that formula independently rather than treating it as inherited truth.

---

## 2. Certified physical starting object

The hostile-certified I30 geometric correlation is

\[
\mathcal C_{d,k}
=
\sum_b
\Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b),
\tag{2.1}
\]

with both balanced product arrays and all inherited localizers/gcd collars retained. Its positive physical energy is

\[
\mathcal E_{\rm phys}
=
\sum_{d,k}|\mathcal C_{d,k}|^2.
\tag{2.2}
\]

The certified coordinates are

\[
\mathcal E_{\rm phys}\ll P^{6+o(1)},
\tag{2.3}
\]

\[
\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)},
\tag{2.4}
\]

and the literal same-`b` diagonal is

\[
P^{5+o(1)}.
\tag{2.5}
\]

Hence for fixed `delta<1/4` the diagonal is subcritical and the missing off-diagonal gain is

\[
P^{1/2+2\delta}.
\tag{2.6}
\]

The coefficient-preserving DFI split uses

\[
s_+c_+-s_-c_--d=0.
\]

The primary DFI formula, checked directly in the Assing--Blomer--Li TeX, has

\[
\delta_{n=0}
=
\sum_{q\ll T^{1/2}}\frac1q
\sum_{r\bmod q}^{*} e_q(rn)\Delta_q(n).
\tag{2.7}
\]

For the I30 shift equation `T~P`, therefore

\[
q\ll P^{1/2+o(1)}
\tag{2.8}
\]

and the plus/minus blocks retain the same

\[
\boxed{q,r,d,k}.
\tag{2.9}
\]

No target averaging is introduced anywhere in G748.

---

## 3. Repaired Route344 one-side packet

On one side freeze a p-adic valuation cell and write

\[
v=\frac q{(q,sc)},
\qquad
c=hc_0,
\qquad
S=sh,
\qquad
(c_0,v)=1.
\tag{3.1}
\]

Because `(r,q)=1`, the residual DFI phase is an additive character modulo `v`:

\[
e_v(\alpha_r c_0),
\tag{3.2}
\]

where `alpha_r` is a fixed unit times the common DFI residue `r`, with the side sign included.

Multiplicative Fourier inversion gives

\[
e_v(\alpha_r c_0)
=
\sum_{\chi\bmod v}
A_v(\chi;\alpha_r)\overline\chi(c_0),
\tag{3.3}
\]

\[
A_v(\chi;\alpha_r)
=
\frac{\overline\chi(\alpha_r)\tau_v(\chi)}{\varphi(v)},
\qquad
\sum_\chi |A_v(\chi;\alpha_r)|^2=1.
\tag{3.4}
\]

For the primitive parent of `chi`, let

\[
d_\chi=\operatorname{cond}(\chi),
\qquad
g_\chi=(S,d_\chi),
\qquad
w_\chi=\frac{d_\chi}{g_\chi},
\qquad
L_\chi=S d_\chi.
\tag{3.5}
\]

The repaired bare generalized-cusp identity is

\[
\overline\chi(c_0)S(m,k;Sc_0)
=
\sum_{u\bmod g_\chi}^{*}
S^{(L_\chi,\chi^*)}_{\infty,u/S}
\left(m,w_\chi k;S\sqrt{w_\chi}c_0\right).
\tag{3.6}
\]

The source-normalized geometric kernel carries the exact factor `sqrt(w_chi)`:

\[
\begin{aligned}
&\frac{e_v(\alpha_r c_0)S(m,k;Sc_0)}{Sc_0}
\Phi\left(\frac{4\pi\sqrt{mk}}{Sc_0}\right)\\
&\quad=
\sum_{\chi\bmod v}A_v(\chi;\alpha_r)\sqrt{w_\chi}
\sum_{u\bmod g_\chi}^{*}
\frac{S^{(L_\chi,\chi^*)}_{\infty,u/S}
(m,w_\chi k;S\sqrt{w_\chi}c_0)}
{S\sqrt{w_\chi}c_0}
\Phi\left(
\frac{4\pi\sqrt{m w_\chi k}}
{S\sqrt{w_\chi}c_0}
\right).
\end{aligned}
\tag{3.7}
\]

The Bessel argument is unchanged exactly:

\[
\boxed{
\frac{\sqrt{m w_\chi k}}
{S\sqrt{w_\chi}c_0}
=
\frac{\sqrt{mk}}{Sc_0}.
}
\tag{3.8}
\]

G748 checked Drappeau's primary source directly. The general-cusp Kuznetsov formula is indeed normalized geometrically by `S_ab(m,n;c)/c` and spectrally by `sqrt(mn) rho_a(m)rho_b(n)`, with holomorphic, Maaß and Eisenstein pieces. Thus `sqrt(w_chi)` and the Fourier dilation are mandatory source data, not optional notation.

Also crucially, G684's one-count CRT statement remains intact: for fixed `chi`, the `u mod g_chi` sum is a disjoint partition of the original ordinary Kloosterman terms. It does not create `phi(g_chi)` new physical copies.

---

## 4. The G717 normalization warning is real but conditional on positive separation

G717 proved

\[
\mathfrak M(v,S)
=
\sum_\chi |A_v(\chi)|^2w_\chi
\asymp \frac{v}{(S,v)},
\tag{4.1}
\]

and, after additionally Cauchy-separating the generalized cusp numerators,

\[
\mathfrak J(v,S)
=
\sum_\chi |A_v(\chi)|^2w_\chi\varphi(g_\chi)
=v^{1+o(1)}.
\tag{4.2}
\]

On a prime-power residual cell with

\[
p^e\Vert q,
\qquad
M=v_p(S),
\qquad
r_0=(e-M)_+,
\tag{4.3}
\]

the p-part of the separated positive one-side packet can therefore cost

\[
p^{r_0+o(1)}.
\tag{4.4}
\]

For both sides the naive separated coefficient mass is

\[
p^{r_++r_-+o(1)}.
\tag{4.5}
\]

This is exactly the G717 warning. The key issue is whether (4.5) may be charged before the common DFI residue and physical `d` density are used. The answer is **no** if one is trying to measure the exact repaired pair packet. Doing so replaces a coherent Fourier/one-count reparametrization by a strictly larger positive family norm.

---

## 5. Common-`r` local transform — hostile replay

The plus and minus Gauss coefficients depend on the **same** DFI unit residue `r`. After multiplying the two repaired coefficients, their `r`-dependence is a single Dirichlet product character `psi` modulo a divisor of `q`.

Fix `p^e || q`. Let the primitive p-part of `psi` have conductor

\[
p^t,
\qquad 0\le t\le e.
\]

Define the normalized local DFI transform

\[
\mathcal R_{p^e}(d;\psi)
=
\frac1{p^e}
\sum_{r\bmod p^e}^{*}
\overline\psi(r)e_{p^e}(-dr).
\tag{5.1}
\]

### 5.1 Nonprincipal product character

Suppose `t>0`. Write `psi` as the lift of a primitive character modulo `p^t`. Split a unit modulo `p^e` into its residue modulo `p^t` and its lift direction. The inner lift geometric progression forces

\[
p^{e-t}\mid d.
\]

If one more factor of `p` divides `d`, primitive Gauss orthogonality kills the remaining sum. Hence

\[
\boxed{
\mathcal R_{p^e}(d;\psi)=0
\quad\text{unless}\quad
v_p(d)=e-t.
}
\tag{5.2}
\]

On that unique valuation layer, the unnormalized sum has magnitude

\[
p^{e-t}p^{t/2},
\]

so

\[
\boxed{
|\mathcal R_{p^e}(d;\psi)|^2=p^{-t}.
}
\tag{5.3}
\]

In one complete residue period `d mod p^e`, the number of points with `v_p(d)=e-t` is

\[
\varphi(p^t)=(1-1/p)p^t.
\]

Therefore the **exact average over one physical `d` residue period** is

\[
\frac1{p^e}
\sum_{d\bmod p^e}
|\mathcal R_{p^e}(d;\psi)|^2
=
\boxed{(1-1/p)p^{-e}}.
\tag{5.4}
\]

This is the exact-constant refinement found by G748. At fixed-power scale it is `p^{-e+o(1)}`.

### 5.2 Principal product character

If `t=0`, (5.1) is the normalized Ramanujan sum. Exactly,

\[
\frac{c_{p^e}(d)}{p^e}
=
\begin{cases}
0,&v_p(d)<e-1,\\
-1/p,&v_p(d)=e-1,\\
1-1/p,&v_p(d)\ge e.
\end{cases}
\tag{5.5}
\]

Averaging the square over one full `d mod p^e` period again gives

\[
\boxed{(1-1/p)p^{-e}}.
\tag{5.6}
\]

So principal and nonprincipal product characters have the same exact full-period Parseval mass.

### 5.3 Why this may be used after the positive physical energy

This step does not resurrect any Möbius/kappa/root-number sign. It uses only the DFI additive Fourier coordinate that is still present in both sides before they are artificially separated. The physical energy already sums over `d`; one is evaluating the exact unit-group Fourier transform inside that positive `d`-sum.

The legal order is:

1. retain both repaired sides at the same `r`;
2. multiply them;
3. group the resulting `r` dependence by its product character;
4. perform the common `r` transform;
5. use the physical `d`-energy/density;
6. only afterward apply any positive bound to the remaining character/cusp/spectral coefficients.

If one Cauchy-separates the two character/cusp packets before step 4 and later tries to reuse (5.4), the argument double-counts a correlation already destroyed by Cauchy. G748 does not permit that.

CRT makes the calculation multiplicative across prime powers, including the 2-adic factors.

**Classification:** `proved_lemma` / independently replayed.

---

## 6. Exact DFI valuation-cell density

Now dyadically restrict `q~Q`. For fixed prime `p` and exact valuation `e>=1`,

\[
\#\{q\asymp Q:v_p(q)=e\}
\le \frac{Q}{p^e}+O(1).
\tag{6.1}
\]

Thus the positive cardinality density of the exact `p^e || q` cell is

\[
\boxed{\ll p^{-e}}
\tag{6.2}
\]

at fixed-power scale.

This is not cancellation; it is a disjoint counting partition of the original DFI modulus family. It remains legal after positive majorization.

The primary DFI weight `1/q`, the delta smooth factors, and the dyadic localizers vary only within the already-accounted dyadic scale, so (6.2) is exactly the p-adic density credit relevant to the coefficient-blind cell ledger.

**Classification:** elementary `proved_lemma`.

---

## 7. Full local normalization ledger

Combine:

- worst repaired separated pair coefficient mass `p^(r_++r_-+o(1))` from G717;
- common-`r` plus physical `d` density `(1-1/p)p^{-e}` from §5;
- exact DFI valuation-cell density `\ll p^{-e}` from §6.

The harmless factor `(1-1/p)` is bounded and multiplicative; globally it is absorbed in `P^{o(1)}`. At fixed-power scale the net local factor is

\[
p^{r_++r_--2e+o(1)}.
\tag{7.1}
\]

Since

\[
r_\pm=(e-M_\pm)_+,
\]

we have the exact exponent identity

\[
\boxed{
 r_++r_--2e
 =-\min(e,M_+)-\min(e,M_-).
}
\tag{7.2}
\]

Therefore

\[
\boxed{
 p^{r_++r_--2e+o(1)}
 =p^{-\min(e,M_+)-\min(e,M_-)+o(1)}
 \le1.
}
\tag{7.3}
\]

Equality in the exponent occurs iff

\[
M_+=M_-=0.
\tag{7.4}
\]

Hence:

- locally coprime/no-overlap cells are the worst normalization cells;
- shallow or deep overlap never forces a new positive power;
- overlap may yield a density credit;
- a fixed small overlapping prime supplies only a constant credit, not a fixed global power of `P`.

This is the decisive normalization closure.

---

## 8. Global cellwise statement

Define

\[
\mathfrak D_{\rm cell}
=
\prod_{p^e\Vert q}
 p^{\min(e,M_{+,p})+\min(e,M_{-,p})}.
\tag{8.1}
\]

The p-adic valuation decomposition is disjoint and has only divisor-pattern `P^{o(1)}` bookkeeping complexity. Therefore the exact repaired pair packet on one complete cell has coefficient-blind envelope

\[
\boxed{
\mathcal E_{\rm raw,cell}
\ll P^{6+o(1)}\mathfrak D_{\rm cell}^{-1}.
}
\tag{8.2}
\]

If

\[
\vartheta_{\rm cell}
=\frac{\log\mathfrak D_{\rm cell}}{\log P}\ge0,
\tag{8.3}
\]

then

\[
\mathcal E_{\rm raw,cell}
\ll P^{6-\vartheta_{\rm cell}+o(1)}.
\tag{8.4}
\]

Relative to the target, the further analytic covariance gain required on that cell is at most

\[
\boxed{
P^{\max(0,\,1/2+2\delta-\vartheta_{\rm cell})+o(1)}.
}
\tag{8.5}
\]

The globally worst cells have `vartheta_cell=0`, so the global theorem still has to handle the full old deficit `P^(1/2+2delta)`.

---

## 9. Why `sqrt(w_chi)` and Fourier dilation do not reintroduce a second debt

Drappeau's primary fixed-cusp regular spectral large sieve has the printed form

\[
\big(T^2+q_0^{1/2}\mu(\mathfrak a)N^{1+\varepsilon}\big)\|a_N\|_2^2,
\tag{9.1}
\]

with

\[
\mu(\mathfrak a)=\frac{(W,q/W)}q.
\tag{9.2}
\]

For Route344 character-wise data,

\[
q=L_\chi=S d_\chi,
\qquad W=S,
\qquad
\mu(\mathfrak a)=\frac1{S w_\chi}.
\tag{9.3}
\]

The source Fourier index is `n=w_chi k`, so for a physical base interval `k~K`, the source index length is

\[
N\asymp w_\chi K.
\tag{9.4}
\]

Hence the `N`-dependent printed coefficient becomes

\[
\sqrt{d_\chi}\,\mu(\mathfrak a)N
=
\frac{K\sqrt{d_\chi}}S,
\tag{9.5}
\]

with explicit width cancelled.

G748 uses (9.5) only as a source-level consistency check. It is **not** being claimed that Drappeau's one-fixed-cusp theorem supplies the missing pair covariance. The `T^2` part, the moving family of character-wise levels, the generalized cusp family, and the product-spectrum correlation remain analytic data that a new theorem must handle.

The point is narrower: G717's `J(v,S)` already measures the worst positive coefficient cost after charging `sqrt(w_chi)` and cusp multiplicity. Once §7 compensates that whole mass in the exact paired DFI coordinates, appending another standalone `w_chi` factor would double-count the same normalization issue.

Similarly, the two source Fourier indices

\[
n_+=w_{\chi_+}k,
\qquad
n_-=w_{\chi_-}k
\tag{9.6}
\]

come from the **same physical base `k`**. Replacing them by two independent source intervals creates a larger theorem-interface object and loses the common-frequency covariance.

---

## 10. Exact coherent spectral raw energy versus a positive spectral majorant

This distinction is essential.

For fixed physical `(q,r,d,k)` and fixed valuation cells, let `T_{+,r}(k)` and `T_{-,r}(k)` denote the complete repaired spectral sums, including:

- all Gauss characters;
- primitive conductors;
- character-wise levels;
- all generalized cusp numerators;
- exact `sqrt(w_chi)` factors;
- the dilated Fourier indices;
- holomorphic, Maaß and Eisenstein pieces.

By the repaired generalized-cusp identity followed linearly by Kuznetsov,

\[
T_{\pm,r}(k)=G_{\pm,r}(k),
\tag{10.1}
\]

where `G` is the original source-normalized one-side geometric block.

Therefore pointwise

\[
T_{+,r}(k)T_{-,r}(k)
=
G_{+,r}(k)G_{-,r}(k).
\tag{10.2}
\]

Inserting the same DFI residue sum and then the same physical `d,k` energy gives the identical scalar. Thus the exact coherent spectral representation has the same raw physical energy:

\[
\boxed{
\mathcal E_{\rm exact\ repaired\ spectrum}
=
\mathcal E_{\rm phys}
\ll P^{6+o(1)}.
}
\tag{10.3}
\]

By contrast, if one first Cauchy-separates characters and cusps on each side, G717 gives a possible family factor

\[
(v_+v_-)^{1+o(1)}\le q^{2+o(1)}\le P^{1+o(1)}.
\tag{10.4}
\]

Bolting (10.4) onto the old raw coordinate can produce a crude positive envelope as bad as

\[
P^{7+o(1)}.
\tag{10.5}
\]

Equation (10.5) is not the raw energy of the repaired interface. It is the cost of an analytic architecture that destroys the common local Fourier/DFI coherence before exploiting it.

---

## 11. Post-freeze comparison with G743 / Route377

After the strict-blind provisional was frozen, G748 opened:

```text
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
56ff952dc891e37e071c7e2c010d565942900427557531d497b496d8feff76c0  synthesis/PARENT_ROUTE_377_candidate_I30_normalization_closed_pair_Gram.md
```

Comparison result:

- G748's pre-comparison qualitative verdict agrees with G743: no extra fixed-power raw normalization debt.
- G743's sharper local factor (7.3) survives hostile replay.
- G748 refines G743's local phrase “common-r transform + physical d density gives `p^-e`” to the exact complete-residue-period identity `(1-1/p)p^-e`; this is the same `p^-e+o(1)` power scale.
- The q-cell density factor `p^-e` survives as a positive counting fact.
- Equality remains exactly the locally coprime cell.
- No conclusion about the still-missing pair-spectrum covariance is strengthened beyond G743/Route377.

Thus G748 is a successful independent duplicate rather than a new route beyond Route377.

---

## 12. Independent diagnostic

`CHECKER.py` was written independently under `outputs/G748`; it does not import or execute G743's checker.

It verifies numerically/exactly at finite prime powers:

1. nonprincipal common-`r` Gauss support and magnitude for odd prime powers and 2-adic primitive conductors;
2. principal Ramanujan layers;
3. exact full-`d`-period Parseval mean `(1-1/p)p^-e`;
4. exponent identity
   \[
   r_++r_--2e=-\min(e,M_+)-\min(e,M_-);
   \]
   and equality only at `M_+=M_-=0`;
5. exact-valuation q-cell counting upper bounds;
6. Bessel-scale invariance under `k -> wk`, `c -> sqrt(w)c`.

Latest output:

```text
G748 CHECKER PASS
nonprincipal common-r Gauss cases= 2182 max error= 2.0816681711721685e-15
principal Ramanujan cases= 655 max error= 2.220446049250313e-16
d-density Parseval cases= 42 max q*mean= 0.8571428571428572
normalization ledger cases= 2700 equality cells= 12
q-cell counting cases= 100 worst additive excess= 0.3999999999999999
Bessel invariance cases= 324 max error= 7.105427357601002e-15
```

These finite tests are diagnostic only. The fixed-power proof is the exact character/Gauss algebra, Ramanujan formula, DFI counting, and the certified source identities above.

---

## 13. Source and provenance ledger

Pre-freeze inputs:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
267741a080782e66aa2735778362c2fdbce68d304e422f53aaa5ce58e23e36fd  tasks/G748.md
21fcd83f9a03b0f0bced2ee8bb893504014feb43a276eda10521c2ac6e997941  synthesis/PARENT_ROUTE_344_repaired_candidate_I30_padic_spectral_interface.md
7455f96ad4031eb6bc51883c4ece70b828a16895a93219a585969c245d489063  outputs/G717/RESULT.md
c4a669e680c4f5c2a0c391a7adfe65b69a70259a4f7d2805d2925d3f85a3050a  outputs/G684/RESULT.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
59e8e40138b90c1b9a774b758c19a41dafedbe6d0ca2fda1b02a86bc6b37fb34  outputs/G665/RESULT.md
4693ea31b7afc84bc9d223139b4e6fb984a00c969221bd011067c44a30454b42  synthesis/PARENT_ROUTE_305_hostile_certified_I30_split_two_spectrum_interface.md
1d292d84efe357ddaa6f7c65afa79b6887c26b9e17f2e7256ff02b160436629f  synthesis/PARENT_ROUTE_319_hostile_certified_I30_moving_level_Hadamard_interface.md
```

Primary sources directly inspected before the final positive use:

```text
871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763  outputs/G56/drappeau_src/divtm-siegel.tex
d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be  outputs/G616/sources/assing_blomer_li_2005.13915.tex
```

Primary facts used positively:

- Drappeau: singular-cusp conductor criterion, scaling normalization, generalized-cusp Kuznetsov `S/c`, Bessel argument, spectral `sqrt(mn) rho rho`, and fixed-cusp large sieve factor `mu(a)`;
- DFI formula as printed in the Assing--Blomer--Li source: modulus `q << T^(1/2)`, coefficient `1/q`, and primitive residue sum.

Strict-blind freeze:

```text
72bc95e801839f3a4d14ba1f8eb0cde9e94f729414ddaecad0fb3caf46265280  outputs/G748/PROVISIONAL.md
```

Post-freeze comparison only:

```text
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
56ff952dc891e37e071c7e2c010d565942900427557531d497b496d8feff76c0  synthesis/PARENT_ROUTE_377_candidate_I30_normalization_closed_pair_Gram.md
```

Diagnostics:

```text
786e29a095dac368bd9c8616a1f6a19efbda99c0af245b45db5d08e6507e44df  outputs/G748/CHECKER.py
9a68a9a34e21131f8676a66666878887f8227865e5783a06c7a092e7027d00ec  outputs/G748/CHECKER.txt
```

No withdrawn/corrected theorem was used positively. No target averaging. No Lean/lake. No push.

---

## 14. Final classification

| Claim | G748 status |
|---|---|
| strict-blind independence before provisional | **PASS; hash-frozen** |
| Route344 coherent character packet | **source-audited input** |
| generalized cusp labels are one-count | **certified input / retained** |
| `sqrt(w_chi)` source factor | **source-audited mandatory input** |
| `k -> w_chi k` dilation | **source-audited mandatory input** |
| Bessel scale unchanged | **proved exact** |
| G717 positive separated mass `J(v,S)=v^(1+o(1))` | **proved inherited guardrail** |
| common-`r` nonprincipal Gauss layer | **independently proved/replayed** |
| principal Ramanujan layer | **independently proved/replayed** |
| exact full-period `d` Parseval mass | **`(1-1/p)p^-e`** |
| power-scale common-`r` + `d` factor | **`p^-e+o(1)`** |
| exact `p^e||q` cell density | **`<=p^-e` power-scale counting** |
| net local exponent | **`-min(e,M_+)-min(e,M_-)`** |
| overlap causes extra fixed-power raw loss | **REFUTED** |
| locally coprime cell is worst normalization cell | **PROVED** |
| exact repaired interface worst raw energy | **`P^(6+o(1))` re-certified** |
| crude separated positive spectral envelope | **may reach `P^(7+o(1))`; not exact raw energy** |
| target energy | **`P^(11/2-2delta+o(1))`** |
| remaining worst covariance deficit | **`P^(1/2+2delta)`** |
| existing fixed-cusp one-spectrum large sieves close pair covariance | **NO** |
| moving repaired pair/Schur-product covariance theorem | **OPEN** |
| I30 | **OPEN** |
| Goldbach | **OPEN** |

## Bottom line

G748 independently confirms the normalization closure required by the task. The repaired Route344 character packet, generalized cusp widths, exact `sqrt(w_chi)`, Fourier dilation, character-wise levels and cusp labels are all real and must be carried. But when they are kept in the **same coordinates in which they arose**—especially the same DFI unit residue, physical `d`, and common base frequency `k`—their worst positive conductor mass is compensated prime by prime by the common-residue/physical-`d` Fourier density and by the actual density of the corresponding DFI modulus cell.

The exact constant in the first density is `(1-1/p)p^-e`, refining but not changing G743's power-scale `p^-e` statement. Consequently no overlap cell forces a new positive fixed power, and the worst repaired raw energy is again

\[
\boxed{P^{6+o(1)}}.
\]

The project has therefore removed the **normalization** ambiguity around Route344. It has not removed the genuinely analytic wall: a new moving pair-spectrum/product-Gram theorem must still gain

\[
\boxed{P^{1/2+2\delta}}
\]

on the worst coprime cells while preserving the common `q,r,d,k`, the two balanced arrays, and the coherent repaired local packets.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
