# G75 RESULT — hostile audit of pre-modulus dispersion for the exact `Lambda*mu` physical block

Date: 2026-08-29  
Durable child: `goldbach-g75-260829`  
Logical session: `s_91db2c5b0bdc1e4c2ed7477a`

## Executive verdict

**Negative for closure, but with a sharper theorem interface.** Starting from Route019 before declaring either `d=pb` or `k` to be the modulus is the correct place to preserve the remaining arithmetic structure. However, the hoped-for hidden cancellation inside the factorization `d=pb` does **not** exist: on squarefree support every prime divisor `p|d` contributes with the same sign. Existing DFI/Bettin--Chandee and 2025--26 fixed-modulus bilinear Kloosterman estimates still fail after the full outer-variable cost is restored. The `k`-modulus orientation instead exposes an exact fixed-shift quotient Möbius--von-Mangoldt correlation for which no current theorem supplies the needed pointwise saving.

The useful conclusion is therefore not a Goldbach proof. It is a narrower open target than Route021's arbitrary arithmetic-modulus-weighted theorem:

> **It is enough to prove the ABL/dispersion nonzero-frequency estimate only for the exact factorized Friedlander--Iwaniec modulus coefficient**
> \[
> \lambda(q)=\sum_{pb=q}(\log p)\mu(b)\mathbf 1_{\mu^2(q)=1}
> =-\mu(q)\log q\,\mathbf 1_{\mu^2(q)=1},
> \]
> while retaining the variables `p,b,n_1,n_2,h` jointly until after the decisive oscillatory estimate, with the inherited squarefree/gcd conditions and the exact moving endpoints. One does **not** need a theorem for arbitrary modulus coefficients.

To close the Goldbach route this signed estimate must imply, after undoing Cauchy/Poisson and summing all fixed polylogarithmic decompositions,
\[
\max(0,-\mathcal E_{\triangle,H}(N))=o(N/\log^2N)
\]
for every remaining dangerous dyadic block (or the sharper Route014 one-hole threshold). An inner power saving that disappears after outer summation is insufficient.

Goldbach remains open.

---

## 1. Exact starting identity and the first hostile correction

Route019 gives the exact physical block
\[
P_H=
\sum_{\substack{k\sim H\\pb>\alpha\\pbk<N}}
(\log p)\mu(b)\mu^2(pbk)\Lambda(N-pbk),
\tag{1}
\]
where `p` is prime. This comes from
\[
(\Lambda*\mu)(d)=-\mu(d)\log d
\]
without discarding the convolution variables before the prime support is used.

The first possible hope is that keeping `p` separate from `b` exposes cancellation which is destroyed by replacing `pb` by `d`. For the exact FI convolution this hope is false algebraically.

Let `q` be squarefree. For every prime `p|q`,
\[
\mu(q/p)=-\mu(q).
\]
Hence for any dyadic restrictions `p\in\mathcal P`, `q/p\in\mathcal B`,
\[
\boxed{
\lambda_{\mathcal P,\mathcal B}(q)
:=\sum_{\substack{p|q\\p\in\mathcal P\\q/p\in\mathcal B}}
(\log p)\mu(q/p)
=-\mu(q)
\sum_{\substack{p|q\\p\in\mathcal P\\q/p\in\mathcal B}}
\log p.
}
\tag{2}
\]
Every representation of one fixed `q` has the **same sign**. Summing all prime divisors gives
\[
\boxed{
\sum_{pb=q}(\log p)\mu(b)=-\mu(q)\log q.
}
\tag{3}
\]
Thus early formation of `q=pb` loses factorization information but does **not** lose an intra-`q` sign cancellation. In the especially dangerous balanced semiprime box `q=pr`, `p,r\asymp x^{1/4}`, the complementary factor `b` is itself prime and `\mu(b)=-1`; there is no Möbius oscillation inside that one parity layer at all.

What may still be lost by forming `q` too early is theorem-interface information: one prime factor is prime-supported, and the signed coefficient `-\mu(q)\log q` may cancel **between different moduli** if it is not destroyed by Cauchy/absolute values.

---

## 2. Squarefree support, gcds, and the primitive sector

A nonzero term of (1) has
\[
\mu^2(pbk)=1.
\]
Since `p` is prime and `\mu(b)` is present, this forces

- `b` and `k` squarefree;
- `(p,b)=(p,k)=(b,k)=1`;
- hence `q=pb` is squarefree and `(q,k)=1`.

On the primitive part `(N,pbk)=1`, put
\[
w=N-pbk.
\]
Then
\[
(w,pbk)=(N,pbk)=1.
\tag{4}
\]
Consequently every nonunit factor appearing in a later HB/Vaughan factorization of `w` is automatically coprime to `p,b,k`.

If `(N,pbk)>1`, then every common prime also divides `w`; since `\Lambda(w)\ne0`, `w` is a power of such a prime. The same nonprimitive/proper-prime-power separation already audited in Routes006/011 and G61 removes these terms at a fixed power saving relative to the root-scale target. G75 found no new gcd obstruction there. The delicate sector is therefore the primitive one, not a hidden common-factor exception.

The exact squarefree factorization also gives, when `q=pb` is fixed,
\[
\mu^2(qk)=\mathbf 1_{\mu^2(q)=1}\mathbf 1_{(q,k)=1}\mu^2(k).
\tag{5}
\]
If desired, the remaining squarefree condition can be opened as
\[
\mu^2(k)=\sum_{c^2|k}\mu(c),
\tag{6}
\]
with `(c,q)=1`; the large-`c` tail is the same type of square-divisor tail treated in the Route011 analysis. This does not manufacture a new sign gain.

---

## 3. The required order of operations: additive equation first, HB second

The exact physical equation is
\[
\boxed{pbk+w=N.}
\tag{7}
\]
Only after (7) is written should one expand `\Lambda(w)`. For any fixed high order `K`, the standard Heath--Brown identity is
\[
\Lambda(w)=
\sum_{j=1}^{K}(-1)^{j-1}\binom Kj
\sum_{\substack{w=m_1\cdots m_jn_1\cdots n_j\\m_i\le 2x^{1/K}}}
\mu(m_1)\cdots\mu(m_j)\log n_1.
\tag{8}
\]
Thus a genuinely pre-modulus cell has the full additive product relation
\[
\boxed{
pbk+m_1\cdots m_jn_1\cdots n_j=N,
}
\tag{9}
\]
with coefficient
\[
(\log p)\mu(b)\mu^2(pbk)
(-1)^{j-1}\binom Kj
\mu(m_1)\cdots\mu(m_j)\log n_1.
\tag{10}
\]
On the primitive sector all factors on the right product are coprime to `pbk` by (4).

Using high order does remove many decomposition-label obstructions. The later G61 hostile audit shows, for example, that with `K=26` the root-adjacent `j=1,2,3` layers are covered by existing Type-I/Maynard binary/triple estimates. But high order does **not** eliminate the stable four-effective-factor layer: its compressed pure four-unweighted coefficient is `-1`, and a relative-open non-quarter region survives. Therefore (9) is a better starting organization, not an automatic parity cancellation.

---

## 4. Modulus orientation A: `q=pb`

Put `q=pb`. Define the exact integer endpoints
\[
K_-(q)=\lceil H\rceil,
\qquad
K_+(q)=\min\left(\lceil2H\rceil-1,
\left\lfloor\frac{N-1}{q}\right\rfloor\right).
\tag{11}
\]
The `q`-slice is nonempty exactly when `K_-(q)\le K_+(q)`, and its reflected prime variable is
\[
w=N-qk,
\qquad K_-(q)\le k\le K_+(q).
\tag{12}
\]
Thus `w` lies in one progression `w\equiv N (mod q)` with exact extreme values
\[
N-qK_+(q)\le w\le N-qK_-(q).
\tag{13}
\]
In continuous shorthand this is the Route011 moving interval
\[
\max(0,N-2Hq)<w\le N-Hq,
\tag{14}
\]
with the integer endpoints retained by (11)--(13). In particular, the interval changes shape when `q>N/(2H)`; replacing it by a fixed rectangle before controlling the wedge is not legitimate.

After summing the `p,b` representations, the coefficient on this moving modulus is exactly (3):
\[
-\mu(q)\log q.
\tag{15}
\]
This recovers the Route018/019 parity-sensitive modulus weight. The factorized form (2) is still potentially useful analytically, but a theorem must exploit it **before** a Cauchy step turns (15) into a norm.

### 4.1 What happens in ABL-style dispersion

The Route021 source audit identifies the critical nonzero-frequency phase after ABL's Cauchy/Poisson manipulations as
\[
e\!\left(
 a_1h\frac{n_1-n_2}{q_0}
 \frac{\overline{q_1a_2n_0n_2\delta_1}}{n_1\delta_2q_2}
\right),
\tag{16}
\]
where `q_1,q_2` are the two copies of the large modulus. For G75 one should **not** immediately replace them by opaque variables; write
\[
q_i=p_i b_i.
\tag{17}
\]
The exact paired modulus coefficient is then
\[
(\log p_1)(\log p_2)\mu(b_1)\mu(b_2)
\tag{18}
\]
together with the inherited squarefree and coprimality restrictions.

This is the real benefit of the pre-modulus viewpoint: (16)--(18) form a signed, factorized moving-modulus multilinear sum. But it is **not** covered by the published ABL theorem, whose flexible arithmetic coefficient lies on other variables while the Kloosterman modulus variables carry smooth weights.

If one freezes `(n_1,n_2,h)`, the `q_1,q_2` weights can be put into arbitrary DFI coefficient sequences. That legal maneuver is quantitatively fatal; see Section 6.

---

## 5. Modulus orientation B: `k`

Now keep `k\sim H` as the modulus and write `d=pb`. Since `d>\alpha` and `w=N-kd`, the exact equivalence is
\[
\boxed{
0<w<N-\alpha k,
\qquad w\equiv N\pmod k.
}
\tag{19}
\]
Thus the moving endpoint is exactly
\[
Y_k=N-\alpha k,
\tag{20}
\]
which is the Route006 triangular endpoint; there is no rectangular replacement in this orientation.

Summing the `p,b` convolution first gives
\[
P_H=
-\sum_{k\sim H}\sum_{\substack{d>\alpha\\kd<N}}
\mu(d)\log d\,\mu^2(dk)\Lambda(N-kd).
\tag{21}
\]
On the primitive squarefree sector this may be written as the exact quotient correlation
\[
\boxed{
-\sum_{\substack{k\sim H\\(k,N)=1}}
\mu^2(k)
\sum_{\substack{0<w<Y_k\\w\equiv N\ (k)}}
\Lambda(w)
\mu\!\left(\frac{N-w}{k}\right)
\log\!\left(\frac{N-w}{k}\right)
\mathbf 1_{\substack{\mu^2((N-w)/k)=1\\((N-w)/k,k)=1}}.
}
\tag{22}
\]

This orientation has a different obstruction from Section 4. The troublesome Möbius sign is no longer a weight on the progression modulus; it is a **quotient weight** evaluated at `(N-w)/k`. Standard prime-in-AP theorems, fixed-modulus bilinear Kloosterman theorems, and ordinary large-sieve estimates do not estimate (22) pointwise for every fixed `N`. Opening the quotient back into `p b` simply returns the five-or-more-variable additive equation (9).

So the two orientations fail for complementary reasons:

- `q=pb` orientation: correct prime AP geometry, but the exact arithmetic sign lies on the moving Kloosterman modulus family;
- `k` orientation: simple root-sized modulus, but the exact sign becomes a fixed-shift quotient Möbius correlation.

Neither is removed by a notational change of modulus.

---

## 6. Hostile exponent tests of current Kloosterman inputs

A valid G75 gain must survive every outer sum and the undoing of Cauchy. Three independent stress tests reject the tempting black-box insertions.

### 6.1 Frozen-variable DFI at the critical `nu=1/5`

Route021's exact DFI rewrite has, for fixed `(n_1,n_2,h)`, geometric lengths
\[
M_{\rm DFI}\asymp N_{\rm DFI}\asymp x^{1/2+\nu+o(1)},
\tag{23}
\]
while the sparse coefficient norms contribute `x^{1/2+o(1)}` and the large numerator remains only `x^{o(1)}` relative to the product length.

DFI Theorem 2 then has exponent gap relative to direct `q_1q_2` counting
\[
-\frac1{96}+\frac{47}{48}\nu.
\tag{24}
\]
At
\[
\nu=\frac15,
\]
this is
\[
\boxed{\frac{89}{480}>0.}
\tag{25}
\]
Thus it is worse than direct counting by `x^{89/480+o(1)}`.

The fact that one factor `p` is prime can reduce support by logarithmic density, but cannot cancel a positive fixed `x`-power deficit.

### 6.2 Bettin--Chandee keeping the Poisson frequency

Keeping `h` as the third variable is stronger. Route021's exact specialization gives the two relative exponent gaps
\[
-\frac1{40}+\frac45\nu,
\qquad
-\frac1{16}+\frac78\nu.
\tag{26}
\]
At `nu=1/5` they are
\[
\boxed{\frac{27}{200}},
\qquad
\boxed{\frac9{80}}.
\tag{27}
\]
Both are positive. Thus even the arbitrary-coefficient trilinear theorem fails before one restores the remaining outer `n_1,n_2` averages. Preserving prime support cannot turn either fixed-power loss into a gain.

This does not contradict Route033/G56. There a genuinely **short** prime factor `s` is extracted and the remaining long arithmetic coefficient is placed in a BC-compatible denominator slot. The audited inequalities are favorable for `s\le x^{1/100}` (and even sufficiently large polylogarithmic `s` after log bookkeeping). The balanced `p,b\asymp x^{1/4}` sector has no such short factor, so Route033 is a local escape, not a global G75 solution.

### 6.3 Modern fixed-modulus bilinear Kloosterman estimates with outer factors restored

G59 identified the strongest nearby pre-`a^theta` fixed-modulus insertion at the surviving `nu=3/10` endpoint. Its actual lengths are
\[
M=x^{1/4},\qquad N=x^{7/20},\qquad c=x^{11/20}.
\tag{28}
\]
They are **not** both `\sqrt c`.

An optimistic factor-sensitive use of Pascadi's fixed-modulus theorem supplies only
\[
x^{-1/60+o(1)}
\tag{29}
\]
at this geometry. Restoring the moving `c` family, Poisson normalization and coefficient norms gives the outer exponent
\[
\frac{31}{20}-\delta,
\tag{30}
\]
while the internal target is `27/20`. Therefore any theorem used pointwise in `c` needs
\[
\boxed{\delta>\frac15.}
\tag{31}
\]
The actual `\delta=1/60` leaves a fixed gap `11/60`.

The 2026 Blomer--Pascadi general theorem was also specialized directly in G75, not via its headline balanced statement. Substituting (28) into its full `H(M,N,c)` gives the five relevant `x`-exponents
\[
-\frac1{128},\quad -\frac1{64},\quad
\boxed{\frac1{150}},\quad
\frac1{360},\quad -\frac1{75}.
\tag{32}
\]
Since the maximum is positive, this general fixed-modulus bound is **not even nontrivial** in the exact unbalanced cell (28). The advertised critical balanced saving `c^{-1/32}` cannot be transplanted to these lengths.

For orientation only, even granting a fictitious `c^{-1/12}` saving at (28) would give `\delta=11/240<1/5`, and granting `c^{-1/32}` gives `11/640<1/5`. Hence the outer-modulus cost, not a small improvement in the pointwise fixed-`c` exponent, is the decisive barrier.

A January 2026 preprint that initially advertised a stronger Kloosterman-fraction exponent cannot be used to evade (26): its claimed improvement was withdrawn after a missing `L^2` factor was found. G75 does not use that claim.

---

## 7. Why the existing exact cancellations do not close the pre-modulus block

Several project routes find genuine algebraic cancellation, but none transports through the required G75 interface automatically.

### Route038 / G60

For the `K=5,t=2` positive-Möbius-slot sector, exact cross-`j` finite differences kill residual `Omega<=3`. The first `Omega=4` survivor is explicit. After inherited roughness and a safe two-block residual localization, G60 reaches only
\[
O(x/\log^2x),
\]
not the required little-o. More importantly, this cancellation must be performed before labeled `n_i` localization; a Cauchy step on an isolated cell destroys it.

### G54 / Wu complement-side cancellation

The ordered complement coefficient cancels a canonical `Omega=3` branch and produces an extra density logarithm at `Omega=4`. But those variables are not the prime-side HB Möbius slots of (8). Route006 centering, Li switching and subsequent absolute values do not preserve that exact zero. It is a useful hint that **pre-Cauchy signed organization matters**, not a theorem for (1).

### Route050 / Route051

After legitimate HB compression, the remaining F4 boundary contains a binary fixed-reflection Möbius kernel and a 2+2 pair-energy barrier. Generic family-size large sieve loses the prime-density logarithms in the coefficient norms. These routes point in the same direction as G75: if a gain exists, it must occur before the pairwise Cauchy/energy step, with the arithmetic sign still present.

---

## 8. Comparison with the Route010/014 counterexample witness

Route010 proves that a sufficiently large Goldbach counterexample forces some remaining dyadic block to satisfy
\[
\boxed{
\mathcal E_{\triangle,H}(N)
\le-igl(2e^\gamma\log2-o(1)\bigr)
\frac{N}{(\log N)^2}.
}
\tag{33}
\]
The constant is approximately `2.46909065`. Route014 gives a stronger target in terms of the least missing odd prime and the actual support-product budget.

Therefore a safe universal closure target is
\[
\boxed{
\max(0,-\mathcal E_{\triangle,H}(N))
=o(N/\log^2N)
}
\tag{34}
\]
for every dangerous block left after the unconditional high-`k` and easy HB sectors are removed.

This is why statements such as “the inner Kloosterman sum saves `x^{-1/60}`” are irrelevant by themselves. G59's restoration shows concretely that such an inner saving can coexist with a final bound that misses the required scale by a fixed power.

---

## 9. Weakest new signed multilinear estimate exposed by G75

Route021 proposed an arithmetic-modulus-weighted ABL/Drappeau quintilinear theorem allowing **arbitrary** coefficients on the moving modulus variables. G75 can weaken this materially: the Goldbach route only needs the exact FI coefficient (2), and it can preserve its `p,b` factorization.

A schematic form of the required nonzero-frequency object is
\[
\begin{aligned}
\mathfrak Q_{m FI}
=&\sum_{\substack{p_1,b_1,p_2,b_2\\q_i=p_ib_i}}
(\log p_1)(\log p_2)\mu(b_1)\mu(b_2)
\sum_{n_1,n_2}\beta_{n_1}\overline{\beta_{n_2}}
\sum_{0<|h|<H'}
W(\mathbf v)
\\
&\qquad\times
 e\!\left(
 a_1h\frac{n_1-n_2}{q_0}
 \frac{\overline{q_1a_2n_0n_2\delta_1}}
 {n_1\delta_2q_2}
 \right),
\end{aligned}
\tag{SFI}
\]
where `W` is **only** the smooth localization and the exact inherited indicators from (1): squarefree support, pairwise coprimality, primitive residue, and the moving physical endpoint. No absolute value or Cauchy may be inserted in the `b_i` variables before `(SFI)` is estimated.

### Conjectural estimate `SFI-ABL`

For the root-adjacent parameter ranges and every HB Type-II/F4 subcell that survives the already-audited easy estimates, the exact form `(SFI)` satisfies the same dispersion-strength bound required in the ABL proof, with enough logarithmic slack that after undoing all Cauchy/Poisson normalizations and summing the fixed polylogarithmic decomposition one obtains
\[
\boxed{
\mathcal E^{\rm surviving}_{\triangle,H}(N)
=o(N/\log^2N)
}
\tag{35}
\]
uniformly for every sufficiently large even `N`.

The important restrictions making this weaker than Route021's broad target are:

1. only the exact coefficient `(log p)mu(b)` is required;
2. `q_i` need only factor as the actual `p_i b_i` from `Lambda*mu`;
3. one may use all exact squarefree and coprimality information;
4. only the physical moving endpoints are required;
5. only the Goldbach-sized fixed shift/residue is required;
6. no arbitrary modulus coefficient theorem is demanded;
7. only the one-sided/final strength needed to beat (33)--(34) is demanded.

At the same time, `(SFI-ABL)` must retain the `n_1,n_2,h` averaging jointly. Sections 6.1--6.2 prove quantitatively that freezing those variables and falling back to arbitrary-coefficient DFI/BC cannot work at `nu=1/5`.

A theorem of this exact signed type, or a genuinely coupled moving-modulus bilinear Kloosterman theorem that implies it, is the narrowest reusable analytic input found in this audit. It would be new mathematics; no current theorem checked here establishes it.

---

## 10. Classification

| Claim | G75 verdict |
|---|---|
| Route019 exact `p,b,k` identity | **verified** |
| `mu^2(pbk)` forces pairwise coprime squarefree `p,b,k` | **verified** |
| fixed squarefree `q=pb` has cancellation among its different prime divisors | **refuted**; all terms have sign `-mu(q)` |
| summing `p|q` recovers `-mu(q)log q` | **verified exactly** |
| keeping `p` separate is therefore useless | **refuted**; it preserves prime-factor/theorem-interface structure, just not intra-`q` sign cancellation |
| HB/Vaughan should be applied before writing `pbk+w=N` | **refuted as a safe strategy**; write the additive product equation first |
| `q=pb` orientation has a fixed reflected endpoint | **refuted**; endpoint moves with `q` and changes shape at `N/(2H)` |
| `k` orientation has endpoint `Y_k=N-alpha k` | **verified exactly** |
| `k` orientation removes the Möbius difficulty | **refuted**; it creates quotient weight `mu((N-w)/k)` |
| frozen-variable DFI works at `nu=1/5` | **refuted**, deficit `x^(89/480)` |
| Bettin--Chandee with `h` works at `nu=1/5` | **refuted**, deficits `x^(27/200)` and `x^(9/80)` |
| prime support alone can compensate these deficits | **refuted**; it supplies logarithmic, not fixed-power, sparsity |
| Route033 can exploit a genuinely short extracted prime | **verified locally** |
| Route033 covers balanced `p,b~x^(1/4)` | **no** |
| Blomer--Pascadi headline `c^-1/32` applies to the actual G59 unbalanced cell | **refuted** |
| full BP general theorem is nontrivial at `(1/4,7/20;11/20)` | **refuted**; a term has exponent `+1/150` |
| optimistic Pascadi `x^-1/60` fixed-`c` gain closes after outer restoration | **refuted**; direct route requires `x^-1/5` |
| existing cross-`j`/Wu cancellations survive arbitrary labeled localization and Cauchy | **refuted** |
| current theorem closes G75 | **no theorem located** |
| weaker exact-FI signed ABL estimate than arbitrary modulus-weight theorem can be formulated | **yes: `(SFI-ABL)`** |
| proving merely an inner power saving is enough | **refuted** by Route010/014 witness scale and G59 restoration |
| Goldbach conjecture | **open** |

---

## 11. Sources and reproducibility

Project material read in full or in the exact sections used:

- `00_RESEARCH_PROTOCOL.md`
- Routes 006, 010, 011, 014, 018, 019, 020, 021, 022, 033, 038, 050, 051
- G54, G56, G59, G60 results/traces
- G61 result for the high-order-HB sanity check
- Bettin--Chandee primary TeX preserved at `outputs/G56/bettin_chandee_primary.tex`
- Blomer--Pascadi 2026 primary TeX at `literature/blomer_pascadi_2607.24311/main.tex`
- local Lichtman/ABL/Maynard source archives already cited by the parent routes

Exact rational exponent checks performed in-session:

- DFI `nu=1/5` deficit: `89/480`;
- BC `nu=1/5` deficits: `27/200`, `9/80`;
- G59 outer fixed-modulus saving required: `1/5`;
- Pascadi residual after `1/60`: `11/60`;
- BP general-bound exponents at (28): `-1/128,-1/64,+1/150,+1/360,-1/75`.

No Lean/lake command was used. No push was performed.
