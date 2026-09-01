# G887 RESULT — top-conductor quadratic-discriminant pair estimate for I30

Date: 2026-09-01  
Durable child: `goldbach-g887-260901`  
Logical session: `s_85783068076a988955179a93`

## Verdict

\[
\boxed{\textbf{EXACT WEIGHTED-}q\textbf{ / DISCRIMINANT FACTORIZATION + FULL }Q^{-1}\textbf{ CHANNEL RESTORATION; THE EXTRA }C^{-\delta}\textbf{ IS STILL OPEN}}
\]

G887 makes a genuine positive advance on the top-conductor I30 interface, but it does **not** prove the requested full power endpoint and does not close I30.

The new point is that the two pieces isolated in frozen G837 and G838 can be combined **inside one legal pre-positivity object**, without multiplying two already-positive majorants.

After the exact Route344/G684 character/cusp repair, the DFI residue `r` appears only in the Gauss/Dirichlet-character coefficient

\[
A_v(\chi;\eta r)
=\frac{\overline\chi(\eta r)\tau_v(\chi)}{\varphi(v)},
\tag{0.1}
\]

while the repaired generalized-cusp orbital vector, including both moving spectra and the physical common base `k`, is independent of `r` once all repaired labels are fixed. Hence on one fixed repaired pair label `\Lambda` the common-`r` part of the nonseparable pair datum factors **before positivity** as

\[
\boxed{
\frac1q\sum_{r\bmod q}^{*}
 e_q(-rd)\,\Gamma_\Lambda(r)\,Y_{q,d,\Lambda}
=
\lambda_\Lambda R_q(d;\psi_\Lambda)Y_{q,d,\Lambda},
}
\tag{0.2}
\]

where

\[
R_q(d;\psi)
:=\frac1q\sum_{r\bmod q}^{*}
\overline\psi(r)e_q(-rd)
\tag{0.3}
\]

is exactly the twisted-Ramanujan transform of frozen G837, `\psi_\Lambda` is the product character obtained from the two repaired sides (lifted to `q`), and `Y` retains the complete character/cusp/width/spectral/common-`k` packet. No physical Möbius, `\kappa`, or root-number sign is reintroduced: the I30 object is already downstream of the inherited positive second moment, while (0.2) uses the still-live DFI phase **before** the new pair positivity is taken.

G837 proves, pointwise in nonzero physical `d`,

\[
|R_q(d;\psi)|^2\le \frac{(q,d)}q,
\qquad
\sum_{q\asymp Q}|R_q(d;\psi_q)|^2\ll P^{o(1)},
\tag{0.4}
\]

and its Hilbert-valued form permits the downstream vector to depend arbitrarily on `q,d,k` and all repaired labels. Therefore the subsequent common-`k` / discriminant transform can be left **inside** that vector. This gives an exact source-legal realization of the full weighted-`q` restoration required by Route391/G749: no blind factor `Q` is paid before the discriminant is used.

Independently, using Drappeau's primary same-cusp formula, G887 rederives the key repaired orbital algebra. If one side has source-legal level

\[
L=S d_\chi,
\qquad
 g=(S,d_\chi),
\qquad
 w=d_\chi/g,
\qquad
\mathfrak a=u/S,
\tag{0.5}
\]

then a same-cusp geometric modulus is

\[
c=\gamma L/g=\gamma S w.
\tag{0.6}
\]

When the two material Fourier indices are `wk,wk`, the source phase denominator is exactly

\[
\boxed{M=\gamma S=c/w,}
\tag{0.7}
\]

so the repaired width does **not** inflate the material discriminant conductor.

For one source orbit `(\alpha,\delta)` put

\[
t\equiv-\alpha-\delta\pmod M.
\tag{0.8}
\]

Drappeau's two printed congruences imply, with `\kappa=(\gamma,u)`, `\gamma'=\gamma/\kappa`, `u'=u/\kappa`, and `z=\gamma+u\delta`,

\[
\boxed{z^2+tuz+u^2\equiv0\pmod M.}
\tag{0.9}
\]

At a prime power `p^e||M` with `p\nmid u`, this shows that the local discriminant is the unit-square multiple

\[
u^2(t^2-4).
\]

If `p|u`, then `(u,S)=1` forces the `p`-part of `M` to come from `\gamma`, and Drappeau's first congruence `\alpha\delta\equiv1\pmod{\gamma d_\chi}` gives

\[
\boxed{\delta^2+t\delta+1\equiv0\pmod{p^e},}
\tag{0.10}
\]

whose discriminant is `t^2-4`. Thus on every odd local material prime the repaired same-cusp orbit carries exactly the expected quadratic-discriminant square class; fixed cusp numerators merely restrict the root set. Coherent summation of the full cusp packet is required before one advertises the unrestricted quadratic character.

This independent derivation was completed before sibling G886 froze. G886 then became read-only/hash-valid and independently confirmed the stronger global dependence statement:

\[
\boxed{
\Delta_{r,r',d;\Lambda,\Lambda'}
=\Delta_{d;\Lambda,\Lambda'}
=4A_{d;\Lambda,\Lambda'}B_{d;\Lambda,\Lambda'}
\pmod{C_{d;\Lambda,\Lambda'}},
}
\tag{0.11}
\]

on each clean classical `O\times O` cell. In particular, **the repaired discriminant does not move with `r,r'`**. The `r,r'` dependence belongs only to the DFI/Gauss coefficient. Thus there is no legal `r\mapsto\Delta` stationary-phase or character-nondegeneracy gain waiting to be extracted after G837: the DFI resource and the full-conductor discriminant resource are genuinely different resources.

On the odd squarefree clean top conductor, frozen G838 gives

\[
\sum_{k\bmod C\atop(k,C)=1}
S(Ak,Bk;C)e_C(hk)
=
\prod_{p\mid C}
\left(1+p\Big(\frac{h^2-4AB}{p}\Big)\right),
\tag{0.12}
\]

and after smooth Poisson the only critical Fourier constituent is

\[
\boxed{
T^{\rm full}_{C,\Lambda}
=
K\sum_h \widehat W_\Lambda(hK/C)
\chi_C(h^2-\Delta_\Lambda),
\qquad
K\asymp C^{1/2}.
}
\tag{0.13}
\]

All proper-conductor constituents are already power-small in G838. Combining (0.2)--(0.4) with (0.13) therefore proves the following exact endpoint reduction:

> **G887 top-conductor factorization theorem.** On every frozen repaired top `O\times O` cell for which the coherent cusp packet has been recombined and the odd squarefree clean conductor formula applies, the full DFI `q` family may be estimated by G837 **without separating the common-`k`/discriminant vector**. The resulting aggregate pays no `Q`-sized Cauchy tax. Any further uniform estimate
> \[
> \sum_h\widehat W_\Lambda(hK/C)\chi_C(h^2-\Delta_\Lambda)
> \ll (C/K)C^{-\eta+o(1)}
> \tag{0.14}
> \]
> with fixed `\eta>\delta` would then combine multiplicatively at the exponent level with the already-retained common-channel gain and close the worst top I30 cell.

Indeed at the top scales

\[
Q=P^{1/2+o(1)},
\qquad
C=P^{2+o(1)},
\tag{0.15}
\]

one has exactly

\[
\boxed{
Q^{-1}C^{-\delta}
=P^{-1/2-2\delta+o(1)},
}
\tag{0.16}
\]

which is the hostile-certified missing gain from `P^{6+o(1)}` down to `P^{11/2-2\delta+o(1)}`.

However G887 does **not** prove (0.14). The reduction also proves why an additional pass through DFI orthogonality cannot substitute for it. Frozen G837 has a sharp principal-channel example, and after (0.11) the discriminant trace is independent of the DFI residue. Therefore no theorem using only the `q,r,d` product-character arithmetic can yield a uniform extra `C^{-\varepsilon}` on the worst coprime top cell. The missing fixed power must come from the actual `h`/orbital trace, or from a genuinely new theorem coupling the moving orbital family in a way stronger than the currently available coefficient-blind bounds.

No audited current theorem was found that supplies (0.14) for the actual moving **composite** repaired conductors. In particular:

- ordinary Burgess bounds for `\sum\chi(n)`, including cube-free composite moduli, do not directly apply to `\chi_C(h^2-\Delta)`;
- Burgess's polynomial-character work is not a black-box composite-modulus `C^{-\eta}` theorem at this moving packet, and the classical polynomial argument is precisely a separate problem;
- modern prime-modulus Burgess bounds for characters evaluated at forms do not match the moving composite top conductor `C\asymp P^2`;
- Blomer--Pascadi's 2026 `C^{-1/32}` dense bilinear Kloosterman estimate was already source-audited in frozen G838 and fails to attach to the common-`k` diagonal by the nuclear-norm/rank obstruction;
- applying one-side spectral/Kuznetsov estimates separately destroys the common `k` and returns the coefficient-blind critical scale.

In the equal-slope clean subfamily `A=B=U`,

\[
\Delta=4U^2,
\tag{0.17}
\]

and the residual character is transparently the shifted autocorrelation

\[
\boxed{
\chi_C(h^2-4U^2)
=\chi_C(h-2U)\chi_C(h+2U).
}
\tag{0.18}
\]

This is a useful sharpening of the theorem target, but it is not a proof of power cancellation on a length-`C^{1/2}` interval for the moving composite character. Treating the square discriminant as a rare event would also be invalid: it is an exact orbital coordinate, not an independently sparse selector.

Accordingly the final verdict is

\[
\boxed{
\begin{array}{l}
\text{exact repaired }r\text{-coefficient / orbital separation: PASS},\\
\text{weighted-}q\text{ Bessel combined with common-}k\text{ trace before positive splitting: PASS},\\
\text{full possible top }Q^{-1}\text{ common-channel restoration: PASS},\\
\text{repaired width inflation of discriminant conductor: NO},\\
\text{stationary phase from }r,r'\mapsto\Delta: NO\text{ (the map is constant on a fixed cell)},\\
\text{proper conductor pieces: already power-small by G838},\\
\text{full-conductor }C^{-\delta}\text{ trace saving: OPEN},\\
\text{I30: OPEN},\\
\text{Goldbach: OPEN}.
\end{array}
}
\tag{0.19}
\]

---

## 1. Dependency chronology and fixed-target fences

The target `N` remains one fixed adversarial even integer throughout. No average over Goldbach targets is introduced.

At the initial G887 dependency gate:

- G838, G837, G840, G792, G793 and the maintained Route404/Route391 parents were frozen/hash-valid;
- G824 had become read-only/hash-valid, but it is an M2 result and is not used positively here;
- G830's final `RESULT.md` was not frozen/hash-valid and is not used positively;
- G886 was unfinished, so its then-existing checker was treated only as provisional orientation and was not used as a theorem.

G887 independently re-read Drappeau's primary same-cusp congruence formula and derived (0.7)--(0.10). Only **after** that derivation did G886 freeze. Its final read-only/hash-valid RESULT, SHA-256

```text
b871ee884723054d42eee77839d03057051dd39e31b5e76154f3a50246b629c6  outputs/G886/RESULT.md
```

was then read as an independent corroborating sibling. This chronology avoids circular dependence.

The I30 object is already downstream of an inherited positive second moment. Therefore no old Möbius/`\kappa`/root-number sign is used in G887. The only oscillatory coefficient spent here is the still-live DFI phase/product-character coefficient, and it is spent in (0.2) **before** the new positive norm.

---

## 2. Exact factorization of the repaired DFI residue

On one repaired side frozen G748 gives

\[
v=\frac q{(q,sc)},\quad c=h_0c_0,\quad S=sh_0,\quad(c_0,v)=1,
\tag{2.1}
\]

and a residual phase

\[
e_v(\alpha_r c_0),
\qquad
\alpha_r=\eta r,
\quad (\eta,v)=1,
\tag{2.2}
\]

with the side sign incorporated in `\eta`.

Multiplicative Fourier inversion is exact:

\[
e_v(\eta r c_0)
=
\sum_{\chi\bmod v}
\frac{\overline\chi(\eta r)\tau_v(\chi)}{\varphi(v)}
\overline\chi(c_0).
\tag{2.3}
\]

The G684 repaired cusp identity then replaces `\bar\chi(c_0)S(m,k;Sc_0)` by a coherent sum over character-wise levels `Sd_\chi`, cusp numerators `u`, and dilated indices `w_\chi k`. Crucially, no `r` remains in that orbital vector.

For two repaired plus/minus sides at the same DFI residue, multiply their Gauss coefficients. All `r` dependence is a single product character

\[
\overline{\psi_\Lambda(r)}
\tag{2.4}
\]

(up to a fixed unit character value and fixed Gauss factors). Lift `\psi_\Lambda` to `q`, setting the coefficient to zero off the legal local support. This is exactly the product-character interface proved in G743/G748/G837.

Hence at fixed repaired label `\Lambda`, all remaining data can be written as an `r`-independent Hilbert vector `Y_{q,d,\Lambda}` and (0.2) follows by finite linearity.

This factorization is stronger than saying that the `r` phase is still visible after the positive square. It says that **on the repaired character interface it can be summed exactly before the square**, leaving the common-`k` vector untouched.

---

## 3. Weighted-`q` theorem attaches without touching the discriminant

Frozen G837 proves for every nonzero `d`

\[
|R_q(d;\psi)|^2\le(q,d)/q
\tag{3.1}
\]

and

\[
\sum_{q\asymp Q}(q,d)/q\ll\tau(|d|)=P^{o(1)}.
\tag{3.2}
\]

Its Hilbert-valued consequence allows arbitrary vectors `X_{q,a}(d,k)`:

\[
\sum_{d\ne0,k}
\left\|
\sum_{q\asymp Q}\sum_a
\lambda_{q,a}R_q(d;\psi_{q,a})X_{q,a}(d,k)
\right\|^2
\ll
P^{o(1)}M
\sum_{q,a,d,k}\|X_{q,a}(d,k)\|^2,
\tag{3.3}
\]

provided `\sum_a|\lambda_{q,a}|^2\le M` on the repaired cell.

Take `X` to be the **entire** downstream repaired two-spectrum/common-`k` orbital vector, including the G792 skew projector and, after Poisson, its discriminant trace. Because (3.3) permits arbitrary `q,d,k` dependence, no commutation or independence assumption about the orbital conductor is needed.

Thus G887 does not multiply a scalar q-bound by a scalar discriminant-bound. It inserts the discriminant object inside the same vector-valued q estimate. This is precisely the nonseparable ordering demanded by G749 and the G887 task.

The gain is also sharp as a q-resource. G837's principal-character single-channel example shows that no uniform extra `P^{-\varepsilon}` follows from the `q,r,d` transform alone. Therefore any residual fixed power after (3.3) must be charged to new orbital/common-`k` arithmetic.

---

## 4. Independent primary-source discriminant replay

G887 directly inspected Sary Drappeau's primary TeX

```text
outputs/G56/drappeau_src/divtm-siegel.tex
```

for the same-cusp formula. For a singular cusp `\mathfrak a=u/S` at level `L=S d_\chi`, Drappeau states that

\[
\mathcal C(\mathfrak a,\mathfrak a)
=\frac{L}{(S,L/S)}\mathbf N
=Sw\mathbf N,
\quad
w=\frac{d_\chi}{(S,d_\chi)}.
\tag{4.1}
\]

Write a source modulus as `c=\gamma Sw`. The source summand has phase

\[
e\!\left(\frac{m\alpha+n\delta}{c}\right)
\tag{4.2}
\]

and the repaired self-orbit has material indices `m=n=wk`. Hence

\[
e\!\left(\frac{wk(\alpha+\delta)}{\gamma Sw}\right)
=e_M(k(\alpha+\delta)),
\qquad M=\gamma S.
\tag{4.3}
\]

This proves width cancellation (0.7) directly from the source.

Drappeau's printed source conditions are

\[
(\delta,\gamma d_\chi)=1,
\quad
(\gamma+u\delta,S)=1,
\quad
\delta(\gamma+u\delta)\equiv u\pmod g,
\tag{4.4}
\]

and

\[
\alpha\delta\equiv1\pmod{\gamma d_\chi},
\tag{4.5}
\]

\[
\alpha\equiv
\gamma'\overline{u'}+u'\overline{(\gamma'+u'\delta)}
\pmod{S\gamma'},
\quad
\gamma'=\frac\gamma\kappa,
\quad
u'=\frac u\kappa,
\quad
\kappa=(\gamma,u).
\tag{4.6}
\]

Put `t=-\alpha-\delta (mod M)` and `z'=\gamma'+u'\delta`. Multiplying (4.6) by `u'z'` gives

\[
\alpha u'z'
\equiv \gamma'z'+u'^2
\pmod{S\gamma'}.
\tag{4.7}
\]

Therefore

\[
z'^2+t u'z'+u'^2
=z'\gamma'-\alpha u'z'+u'^2
\equiv0\pmod{S\gamma'}.
\tag{4.8}
\]

Multiplying by `\kappa^2` and using `z=\kappa z'=\gamma+u\delta` gives

\[
z^2+tuz+u^2\equiv0\pmod{\kappa^2S\gamma'},
\]

and `\kappa^2S\gamma'` is divisible by `\kappa S\gamma'=M`, proving (0.9).

If an odd `p|M` does not divide `u`, division by the unit `u` yields

\[
\left((2z+tu)u^{-1}\right)^2
\equiv t^2-4\pmod{p^e}.
\tag{4.9}
\]

If `p|u`, then `(u,S)=1`, so the p-part of `M` is contained in `\gamma`; (4.5) implies `\alpha\delta\equiv1 (mod p^e)` and

\[
\delta^2+t\delta+1
=1-\alpha\delta
\equiv0\pmod{p^e},
\tag{4.10}
\]

hence

\[
(2\delta+t)^2\equiv t^2-4\pmod{p^e}.
\tag{4.11}
\]

This is an exact proof, not a finite experiment. The checker only stress-tests it.

The current publication record was rechecked on 2026-09-01: Drappeau's paper is the 2017 Proceedings of the London Mathematical Society version of record; no correction or withdrawal affecting this formula was found.

---

## 5. The top discriminant after G886's completed repair

After G887's independent source replay, G886 froze and was hash-validated. Its global correction is essential:

- on fixed repaired `O\times O` cell the clean discriminant is `4AB`;
- `r,r'` do not alter `A,B,C` merely by the Route344 repair;
- the DFI pair variables remain in a scalar coefficient;
- source widths cancel from the material conductor;
- fixed cusp numerators impose restricted affine-root selectors, while coherent cusp recombination restores the full quadratic root count.

Thus the correct theorem-facing object is not G838's earlier schematic `\Delta_{r,r',d}` but

\[
\Delta_{d;\Lambda,\Lambda'}.
\tag{5.1}
\]

This kills a tempting but invalid strategy: one cannot seek an extra Weyl/Weil saving by claiming that the DFI phase makes the discriminant sweep a nondegenerate polynomial in `r-r'`. It does not.

The actual benefit is cleaner separation of roles:

1. `q,r,d` arithmetic is handled coherently by (0.2)--(0.4);
2. common `k` is kept once by G792;
3. the orbital Fourier transform is a fixed-on-cell quadratic discriminant;
4. the remaining top power must come from that orbital trace or from an average over its **actual moving cells**, not from fictional `r` motion.

---

## 6. Quantitative endpoint

Frozen G649/G792 give

\[
\mathcal E_{\rm raw}=P^{6+o(1)},
\qquad
\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)}.
\tag{6.1}
\]

The missing relative gain is

\[
P^{-1/2-2\delta+o(1)}.
\tag{6.2}
\]

At top DFI conductor

\[
Q=P^{1/2+o(1)},
\tag{6.3}
\]

G837/G887 can recover the full q-family resource corresponding to

\[
Q^{-1}=P^{-1/2+o(1)}
\tag{6.4}
\]

relative to the separated q-family normalization. The remaining target is

\[
P^{-2\delta+o(1)}.
\tag{6.5}
\]

On the balanced G838 top orbital cell

\[
C=P^{2+o(1)},
\qquad
K\asymp C^{1/2}=P^{1+o(1)},
\tag{6.6}
\]

so

\[
C^{-\delta}=P^{-2\delta+o(1)}.
\tag{6.7}
\]

Therefore `Q^{-1}C^{-\delta}` is not just a heuristic target; it is exactly the exponent needed by the inherited I30 ledger.

Because routine dyadic/label restoration costs `P^{o(1)}`, a source theorem with a fixed margin `\eta>\delta` in (0.14) is the safest sufficient formulation.

---

## 7. Current theorem-interface audit

### 7.1 Classical Burgess bounds

For a cube-free modulus, classical Burgess bounds give fixed-power cancellation for ordinary short sums `\sum\chi(n)` at length above the quarter-power threshold. The G887 full-conductor sum is instead

\[
\sum_h W(h/H)\chi_C(h^2-\Delta),
\qquad H\asymp C^{1/2}.
\tag{7.1}
\]

Replacing `\chi_C(h^2-\Delta)` by `\chi_C(h)` changes the arithmetic problem. G887 found no source-legal reduction from (7.1) to an ordinary Burgess sum that preserves the moving repaired conductor and weights.

### 7.2 Polynomial-character Burgess technology

Burgess's 1963/1967 polynomial papers are highly relevant historical guidance, but they do not provide the needed black-box theorem for the actual moving composite-conductor packet. In particular, the standard literature distinguishes short polynomial-character sums from the ordinary Burgess inequality. G887 does not import a prime-modulus polynomial theorem as if it were uniform over the composite `C\asymp P^2` family.

### 7.3 Recent character sums at forms

Recent Burgess-type theorems for characters evaluated at forms have strong prime-modulus and multidimensional results. Their hypotheses and conductor geometry do not literally match the one-dimensional moving composite quadratic trace (7.1). No positive attachment is claimed.

### 7.4 Blomer--Pascadi 2026

Frozen G838 directly source-audited Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1. Their square-root-length dense bilinear theorem has genuine power, but G838 proves that the common-`k` diagonal has nuclear norm too large for a black-box transfer. G887's repaired factorization does not remove that rank mismatch.

### 7.5 Separate one-spectrum Kuznetsov / large sieves

These estimates erase the common `k` or positively separate the repaired packet. They return the raw coefficient-blind scale and violate the architecture demanded by G749/G792. They are not substitutes for (0.14).

**Literature verdict:** no current audited theorem supplies a uniform fixed `C^{-\eta}` for (7.1) over the full repaired moving composite top-conductor family while retaining the one-count/cusp coherence required by the project.

---

## 8. Equal-slope subfamily and the exact residual autocorrelation

On a clean equal-slope cell

\[
A=B=U,
\qquad (2U,C)=1,
\tag{8.1}
\]

one has

\[
\Delta=4U^2
\tag{8.2}
\]

and

\[
\chi_C(h^2-4U^2)
=\chi_C(h-2U)\chi_C(h+2U).
\tag{8.3}
\]

Thus a particularly sharp successor theorem may be phrased as a **short shifted quadratic-character autocorrelation theorem at moving composite conductor**, averaged only over the actual repaired orbital family and never over the Goldbach target.

The shift `4U` moves with the orbital cell. A theorem only for one fixed shift or only after averaging arbitrary targets is not sufficient.

Equation (8.3) also shows why the square-discriminant language must not be misunderstood. The factorization is exact algebra, not a density saving. The sum can only be reduced if one proves cancellation of this autocorrelation.

---

## 9. Sharp successor theorem

The shortest sufficient top theorem now has no fictional `r`-motion:

> **Top I30 quadratic-pair theorem.** For the hostile-certified repaired top `O\times O` packet, after the exact character/cusp repair and coherent cusp recombination, retain the common `q,d`, both moving repaired spectra and the G792 one-count common base `k`. Perform the product-character DFI transform before positivity. Then prove, uniformly on the worst locally coprime top cells, an aggregate bound whose relative gain over separated coefficient-blind energy is
> \[
> Q^{-1}C^{-\eta+o(1)}
> \]
> for some fixed `\eta>\delta`, with `Q=P^{1/2+o(1)}`, `C=P^{2+o(1)}`.

By G887, the `Q^{-1}` part may be supplied by the already-proved G837 weighted-q Bessel theorem **without separating the discriminant vector**. Hence the genuinely new analytic content may equivalently be stated as:

\[
\boxed{
\text{prove a fixed }C^{-\eta}\text{ gain for the full-conductor fixed-on-cell quadratic trace after all repaired labels are restored.}
}
\tag{9.1}
\]

A theorem with this exact interface would supply the missing top power. No such theorem is proved here.

---

## 10. Finite diagnostics

`outputs/G887/CHECKER.py` verifies, on large finite families:

1. the Drappeau source congruences imply the repaired same-cusp quadratic relation and the local square class `t^2-4`;
2. source width cancels from the material-frequency modulus;
3. clean equal-slope CRT cells have `\Delta=4U^2` and simple odd local roots;
4. `Q^{-1}C^{-\delta}` equals exactly `P^{-1/2-2\delta}` at the top scales;
5. square discriminant gives the shifted character identity (8.3).

Diagnostic output:

```text
PASS Drappeau repaired same-cusp discriminant square-class 110069 136148
PASS repaired width cancellation
PASS clean equal-slope Delta=4U^2 and odd local nondegeneracy 7
PASS Q^-1 C^-delta exponent equals missing P^(-1/2-2delta)
PASS square-discriminant trace = shifted quadratic-character autocorrelation
G887 CHECKER PASS
```

The finite checks are diagnostic only. Sections 2--6 contain the exact arguments.

---

## 11. Provenance

Frozen/project inputs used positively:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
5f325861577ffdb00fb7bec52a90877efa764ed9945fd732dcafdc22e0d9c3ba  tasks/G887.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
c4a669e680c4f5c2a0c391a7adfe65b69a70259a4f7d2805d2925d3f85a3050a  outputs/G684/RESULT.md
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
86d98e99cc8f8620eb24fc1501af0fcd9c21a8b9b408f8788747c6621ea2d35c  outputs/G748/RESULT.md
1a150aabd4804fffdc9ffd9afce9293651c549837efb04d79c263c23da75ba1c  outputs/G749/RESULT.md
de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1  outputs/G792/RESULT.md
94ab87472c3fcfbfda5d30eb7b2bdb867d8b0f973a5462681a796bd73136f6ee  outputs/G793/RESULT.md
ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1  outputs/G837/RESULT.md
8031405dbbefa700a07f460d5320c2698e28ef0d7dfd8dfe114365a7205e09f1  outputs/G838/RESULT.md
b01fd63a0f27252d74c0483c8c6f6aa7f36204ff092c9a63dd804d21703728b0  outputs/G839/RESULT.md
9efae875d4ccfa88115caee2858d2bdf25d56465189700bbd2bc49191bfdb0ef  outputs/G840/RESULT.md
f32d409eb43e16d9db5fe0f563e71d8cb61d9b23f3d03c512abe8fbb9c510c3d  synthesis/PARENT_ROUTE_391_hostile_certified_I30_local_normalization_frontier.md
a60e5e552c7acdf9836e164d16fdbe4fb8543e8ac86c719de72520f8e7c39169  synthesis/PARENT_ROUTE_404_I30_M1_wave34_frontier.md
```

Post-independent-derivation corroborating sibling:

```text
b871ee884723054d42eee77839d03057051dd39e31b5e76154f3a50246b629c6  outputs/G886/RESULT.md
```

Primary source directly read positively:

- Sary Drappeau, *Sums of Kloosterman sums in arithmetic progressions, and the error term in the dispersion method*, Proc. London Math. Soc. 114 (2017), 684--732; local primary TeX `outputs/G56/drappeau_src/divtm-siegel.tex`. The same-cusp formula and congruence conditions around the source labels `eq:expr-Saa`, `eq:Saa-cond-delta`, `eq:Saa-cond-alpha` were read directly. The 2017 version of record remains current in the status check performed on 2026-09-01.

No external theorem is used positively to claim the missing `C^{-\delta}`. Literature items discussed in Section 7 are interface comparisons/no-go checks only.

No Lean/lake. No push. No target averaging.

---

## 12. Classification table

| Claim | G887 status |
|---|---|
| repaired DFI residue occurs only in Gauss/product-character coefficient after G684 repair | **proved/inherited exact** |
| common `r` may be summed before new positivity while retaining both repaired spectra/common `k` | **PROVED exact factorization** |
| G837 weighted-q Bessel theorem accepts the full downstream discriminant vector | **YES / exact theorem interface** |
| blind q-family `Q` tax is necessary | **NO; removed by G837 inside the combined estimate** |
| q/r arithmetic supplies more than the full top `Q^{-1}` resource uniformly | **NO / sharp G837 obstruction** |
| repaired width inflates material discriminant conductor | **NO / independently source-proved** |
| same-cusp source orbit has quadratic discriminant square class `t^2-4` | **PROVED from primary congruences** |
| repaired clean-cell discriminant moves with `r,r'` | **NO; frozen G886 correction** |
| clean odd-squarefree common-k transform is `h^2-4AB` | **frozen G838 / G886 exact** |
| proper-conductor pieces are critical | **NO; G838 power-small** |
| equal-slope full conductor becomes shifted quadratic-character autocorrelation | **PROVED exact** |
| current audited theorem gives required uniform `C^{-eta}` on moving composite repaired top packet | **NO / OPEN** |
| full `Q^{-1}C^{-delta}` I30 top estimate | **NOT PROVED** |
| I30 | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## Bottom line

G887 resolves an important ordering question. The weighted-`q` theorem and the common-`k` discriminant theorem do **not** have to be applied as two separated positive estimates. The Route344 repair isolates the DFI residue into a product character, so its exact twisted-Ramanujan transform can be taken first; G837 then controls the entire q family while the two repaired spectra and common-`k` orbital vector remain intact. This preserves the whole available `Q^{-1}` top-channel resource with no new normalization debt.

The completed G886 map then removes the other tempting shortcut: the repaired discriminant does not actually move with `r,r'` on a fixed orbit. Thus the DFI phase cannot be spent twice. After the q resource is exhausted, the top wall is exactly the full-conductor one-dimensional quadratic trace

\[
\sum_{|h|\asymp C^{1/2}}
W(h/C^{1/2})\chi_C(h^2-\Delta),
\]

with moving composite repaired conductor and all cusp labels coherently restored. A fixed `C^{-\eta}` gain with `\eta>\delta` would finish this top I30 cell; G887 found no current source theorem that supplies it.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
