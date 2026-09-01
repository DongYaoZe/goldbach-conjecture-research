# G823 RESULT — primary-literature raid for joint `h × prime × prime` reciprocal sums

Date: 2026-09-01  
Durable child: `Goldbach G823`  
Logical session: `s_74282cf46b52f3e096261436`

## Verdict

\[
\boxed{\textbf{NEW PROVED COMPONENT DELETION / SHARPER M2 DIVISOR FRONTIER}}
\]

For the exact pre-`h`-Poisson M2 coherent divisor shell inherited from G794, the published general-modulus Bourgain--Garaev prime-prime Kloosterman estimate applies literally after the already-certified tensor/unit decomposition. It gives a fixed-power bound on every compact divisor cell

\[
\boxed{
D=Q^\delta,
\qquad
\delta<1-\frac{\eta}{3},
}
\tag{823.1}
\]

where

\[
Q=N^{1/2},
\qquad
H=Q^\eta,
\qquad
P=Q^\beta,
\qquad
\beta=\frac{1+\eta}{2},
\qquad
\frac17<\eta<\frac16,
\qquad
P^2=QH.
\tag{823.2}
\]

Equivalently, writing the complementary shell quotient as

\[
E=Q/D,
\]

the only divisor range not deleted by this theorem is the top collar

\[
\boxed{
E\lesssim Q^{\eta/3}=H^{1/3}.
}
\tag{823.3}
\]

At the two maintained M2 edges the new frontier is

\[
\boxed{
\delta<\frac{20}{21}
\quad(\eta=1/7),
\qquad
\delta<\frac{17}{18}
\quad(\eta=1/6).
}
\tag{823.4}
\]

This strictly improves the strongest Bettin--Chandee shell frontier found in the same audit, namely `31/35` and `77/90` at the two endpoints.

However the Bourgain--Garaev theorem is still power-critical before the literal top shell. At `D\asymp Q`, its best branch pays only

\[
\boxed{H^{-1/2}}
\tag{823.5}
\]

of the full `H^{-1}` gain needed to offset positive restoration of the physical material family. Thus the top-shell restored bound remains larger than the M2 critical scale by

\[
\boxed{H^{1/2}=Q^{\eta/2}.}
\tag{823.6}
\]

No audited current theorem among Bettin--Chandee, Duke--Friedlander--Iwaniec, Irving/Fouvry--Shparlinski type prime-Kloosterman averages, Wright's fixed-factor improvement, Korolev--Changa, or current Blomer--Pascadi complete-Kloosterman technology removes this final collar with the exact fixed-target chronology retained.

Therefore G823 does **not** close M2.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Exact theorem-facing M2 packet

G823 starts from the hostile-certified exact coherent contraction audited in G794. On one legal separated pre-Poisson cell, after the small inducing-lift coordinates are fixed, the relevant physical block has the form

\[
\mathcal B
=
H^{-1}
\sum_{r\asymp Q}^{sf}\mu(r)
\sum_{d\mid r}\frac{1}{\phi(r/d)}
\sum_{h\asymp H}
\sum_{p_1,p_2\asymp P}
W_{r,d,h}(p_1,p_2)
 e_d\!\left(C_{r,d,N}\,h\,\overline{p_1p_2}\right).
\tag{823.7}
\]

Here:

- `N` is one fixed adversarial even target;
- `r` is odd squarefree and `r\asymp Q`;
- the exact theorem-facing unit support makes the reciprocal arguments and numerator legal modulo `d`;
- the Route125/localizer machinery already certified in G418/G491 expresses each legal cell as an `L^{O(1)}`-controlled finite/summable superposition of products of one-variable smooth weights;
- hence, after fixing `r,d,h`, the two prime coefficients may be treated as arbitrary bounded prime coefficients, at only a fixed logarithmic cost;
- no physical Mobius, `kappa`, or root-number sign is reused after an absolute theorem is applied.

This is precisely the joint reciprocal shape required by the task:

\[
\sum_h\sum_{p_1,p_2} a_hb_1(p_1)b_2(p_2)
 e_d(C h\overline{p_1p_2}).
\]

The basic scales are (823.2). It is convenient to write

\[
D=Q^\delta,
\qquad
E=Q^{1-\delta},
\qquad
r=de,
\qquad
d\asymp D,\ e\asymp E.
\tag{823.8}
\]

On a dyadic `d` shell, the number of `(r,d)` states together with the exact coefficient `1/phi(e)` contributes power scale

\[
\boxed{D\,Q^{o(1)}.}
\tag{823.9}
\]

Indeed `DE=Q`, while `1/phi(e)=E^{-1}Q^{o(1)}`. Thus before reciprocal cancellation the restored shell has scale

\[
D P^2=Q^{\delta+1+\eta},
\tag{823.10}
\]

because the `H` material cardinality cancels only the physical prefactor `H^{-1}`. The M2 critical target is `Q^2` up to fixed logarithms. Consequently the top shell `D\asymp Q` really requires one full power `H^{-1}` from a theorem that keeps enough of the joint variables coherent.

---

## 2. Positive theorem: Bourgain--Garaev general-modulus prime-prime bound

### 2.1 Primary source and status

G823 directly read the primary TeX of

> J. Bourgain and M. Z. Garaev, *Kloosterman sums in residue rings*, Acta Arithmetica **164** (2014), 43--64, DOI `10.4064/aa164-1-4`.

The local primary source is

`outputs/G451/sources/bourgain_garaev_residue_rings.tex`,

SHA-256

`f357df07ff019761adbbe971a72851c8c6059eccf3f8b2967fb0bfa0273e0eac`.

The journal/publisher record was checked during G823: this is a published 2014 Acta Arithmetica paper, not an unfinished preprint and no withdrawal/correction affecting the used result was found.

The exact source interface is the corollary labeled

`cor:doubleKloostWithPrimes`.

For arbitrary integer modulus `m`, `(a,m)=1`, primes in two ranges, bounded complex coefficients, and positive integers `k_1,k_2`, it gives

\[
\begin{aligned}
|S|
<{}&
(2k_1)^{1/k_2}(2k_2)^{1/k_1}
\left(
\frac{N_1^{k_1-1}}{m^{1/2}}
+
\frac{m^{1/2}}{N_1^{k_1}}
\right)^{1/(2k_1k_2)}\\
&\times
\left(
\frac{N_2^{k_2-1}}{m^{1/2}}
+
\frac{m^{1/2}}{N_2^{k_2}}
\right)^{1/(2k_1k_2)}
N_1N_2
\end{aligned}
\tag{823.11}
\]

for the prime-prime reciprocal phase `e_m(a p^{-1}q^{-1})`.

The physical dyadic prime boxes are obtained by zero-extending the arbitrary prime coefficients to a prefix of comparable length; smooth one-variable weights are absorbed by the already-certified tensor/Abel budget.

### 2.2 Exact M2 specialization

Take

\[
m=d\asymp D,
\qquad
N_1=N_2\asymp P.
\]

Since throughout M2

\[
D^{1/2}\le Q^{1/2}<P=Q^{(1+\eta)/2},
\]

the optimal literal source choice is already

\[
\boxed{k_1=k_2=1.}
\tag{823.12}
\]

Then (823.11) becomes

\[
\boxed{
|S_d(h)|
\ll
P^2
\left(D^{-1/2}+\frac{D^{1/2}}P\right)
Q^{o(1)}.
}
\tag{823.13}
\]

This is source-legal for arbitrary general modulus `d`; no primality or factorability assumption on `d` is needed.

### 2.3 Restore the exact physical shell

Summing the fixed-`h` estimate over the `H` material values spends the theorem's sign information, but the material count is exactly cancelled by the physical `H^{-1}` normalization. Restoring the `(r,d)` shell using (823.9) gives

\[
\begin{aligned}
|\mathcal B_D|
&\ll
D P^2
\left(D^{-1/2}+\frac{D^{1/2}}P\right)
Q^{o(1)}\\
&=
\boxed{
\left(D^{1/2}P^2+D^{3/2}P\right)Q^{o(1)}.
}
\tag{823.14}
\end{aligned}
\]

The two power exponents are

\[
E_1(\delta)=\frac\delta2+1+\eta,
\tag{823.15}
\]

and

\[
E_2(\delta)=\frac{3\delta}{2}+\beta.
\tag{823.16}
\]

The first is harmless throughout `0<=delta<=1`, since

\[
E_1(1)=\frac32+\eta<2.
\]

The second is the binding branch. Using `beta=(1+eta)/2`,

\[
E_2(\delta)<2
\iff
\boxed{\delta<1-\frac\eta3.}
\tag{823.17}
\]

Therefore on every compact cell

\[
\delta\le1-\frac\eta3-\kappa
\qquad(\kappa>0\text{ fixed})
\]

there exists a fixed `c=c(eta,kappa)>0` such that

\[
\boxed{
|\mathcal B_D|
\ll
Q^{2-c}L^{O(1)}.
}
\tag{823.18}
\]

This is a genuine new component deletion for the maintained M2 packet.

---

## 3. Exact survivor collar and its deficit

Write

\[
E=Q^\xi,
\qquad
D=Q^{1-\xi}.
\tag{823.19}
\]

Then the Bourgain--Garaev binding branch in (823.16), relative to the critical exponent `2`, has excess

\[
\boxed{
E_2(1-\xi)-2
=
\frac{\eta-3\xi}{2}.
}
\tag{823.20}
\]

Hence the theorem is power-saving exactly when

\[
\xi>\frac\eta3,
\]
critical at `xi=eta/3`, and supercritical for the top collar

\[
0\le\xi<\frac\eta3.
\]

Equivalently, the restored Bourgain--Garaev estimate on a surviving collar shell is

\[
\boxed{
Q^2\left(\frac{H}{E^3}\right)^{1/2}Q^{o(1)}.
}
\tag{823.21}
\]

This gives a precise successor target:

- at the new frontier `E=H^{1/3}`, no further power is required;
- at the top shell `E\asymp1`, one still needs `H^{-1/2}`;
- between them, the missing gain is exactly
  \[
  Q^{-(\eta-3\xi)/2}
  =\left(\frac{E^3}{H}\right)^{1/2}.
  \]

Thus G823 localizes the previous vague “need a joint h-prime-prime theorem” to the narrow collar `E<=H^(1/3)` and quantifies the remaining power requirement shell by shell.

---

## 4. Literature/no-match matrix

All entries below were checked against primary source text; only Bourgain--Garaev is used positively for the new theorem. Other entries are comparison/no-go interfaces, so an optimistic tensorization can only make the negative conclusion stronger.

| Source / interface | Literal theorem-facing use | M2 outcome |
|---|---|---|
| **Bourgain--Garaev 2014**, `cor:doubleKloostWithPrimes` | Direct arbitrary-modulus prime-prime reciprocal form, fixed `h`; `k1=k2=1` | **PASS:** deletes `delta<1-eta/3`; top deficit `eta/2` |
| **Bettin--Chandee**, Theorem `thm:boundTri` | After the legal reciprocity/tensor attachment, three-variable Kloosterman-fraction estimate | Gives a real intermediate shell saving, but the global safe frontier is only `delta<16/15-(19/15)eta`; top remains supercritical |
| **Duke--Friedlander--Iwaniec 1997**, Theorems 1--3 | Arbitrary-coefficient bilinear Kloosterman fractions | Fixed power locally, but top saving is much smaller than the required `H`; no whole-collar closure |
| **Irving**, fixed-numerator Type-II / prime average | Average over the prime/modulus family after freezing remaining variables | Strong local average but still leaves a positive fixed-power top deficit after restoring the material family |
| **Fouvry--Shparlinski 2011**, Theorems 3.1--3.3 | Prime reciprocal sums, including average over moduli | Useful one-prime/average-modulus comparison; does not jointly spend the complete `H × P × P` geometry at fixed target |
| **Wright 2026**, Theorem `BCimprovement` | Bettin--Chandee with a fixed denominator factor | Improves some unbalanced/fixed-factor configurations, but the top M2 shell remains power-supercritical |
| **Korolev--Changa 2020** | One prime variable at fixed `(r,h,p2)` | Source-legal pointwise fixed-power saving; G794 proves it is far too small to pay the lost `H` restoration |
| **Blomer--Pascadi 2026** | Complete-Kloosterman bilinear theorem after an exact dualization/opening | Correct local kernel only after opening a full Fourier vector; G742/G754 show positive block restoration costs more than the local saving |
| **spectral/dispersion reciprocity families** | Would need a theorem retaining fixed target, divisor shell, material variable and both prime variables before positivity | **No literal printed match found**; current distribution/spectral statements either average the wrong external parameter or require a positive norm that spends the surviving physical signs |

### 4.1 Bettin--Chandee quantitative comparison

The most favorable direct shell substitution in the primary Bettin--Chandee bound produces the two restored exponents

\[
\boxed{
\frac65+\frac{3\delta}{4}+\frac{19\eta}{20},
\qquad
1+\eta+\frac{7\delta}{8}.
}
\tag{823.22}
\]

The first gives the global-safe condition

\[
\boxed{
\delta<\frac{16}{15}-\frac{19}{15}\eta.
}
\tag{823.23}
\]

At the M2 endpoints this equals

\[
\frac{31}{35}\approx0.885714,
\qquad
\frac{77}{90}\approx0.855556.
\]

The Bourgain--Garaev frontier (823.4) is strictly larger at both ends.

At `delta=1`, the two BC branches miss the critical exponent by respectively

\[
\frac{19\eta-1}{20}
\quad\text{and}\quad
\eta-\frac18,
\tag{823.24}
\]

both positive on the maintained strict M2 strip.

### 4.2 DFI / Irving / Wright top-shell diagnostics

The exact rational endpoint diagnostics retained in `CHECKER.py` are:

- DFI top saving benchmark `(1-5 eta)/48`, leaving deficit
  \[
  \eta-\frac{1-5\eta}{48}>0;
  \]
- Irving top deficit `(11 eta-1)/8>0`;
- Wright fixed-factor top deficit `(21 eta-1)/20>0`.

These are comparison ledgers, not claims that the physical coefficients are easier than the source hypotheses. None reaches the full top-shell requirement.

### 4.3 Current complete-Kloosterman technology

Blomer--Pascadi's current primary theorem is genuinely stronger than classical complete-Kloosterman bilinear estimates in its own kernel. But the raw G823 phase is an **incomplete reciprocal fraction**, not a complete Kloosterman sum. G742/G754 prove that an exact one-prime dualization converts the packet to the correct complete-Kloosterman shell only at the price of a conductor-width additive Fourier vector. Their exact Parseval audit shows that blockwise positive restoration loses more than current fixed-modulus theorems save.

Thus one may not simply stack a `d^{-1/32}` complete-Kloosterman saving on top of (823.13). `CHECKER.py` records such a stack only as an explicitly optimistic diagnostic; it still leaves a positive top deficit throughout M2.

---

## 5. Why ordinary prime density or logarithms cannot close the survivor

The new collar obstruction is a fixed power, not a logarithmic shortage. At the top shell the relative excess is

\[
Q^{\eta/2}=H^{1/2},
\]

which ranges from `Q^(1/14)` to `Q^(1/12)` across the maintained strip. No finite prime-density factor or fixed `L^{-A}` gain can absorb it.

Near the frontier the deficit shrinks continuously according to (823.20), but for every fixed compact subcell strictly inside

\[
E<H^{1/3}
\]
there remains a fixed positive power. Therefore a successor cannot be merely a more careful logarithmic restoration of Bourgain--Garaev; it must exploit additional joint oscillation/coherence.

---

## 6. Weakest useful successor theorem

G823 narrows the analytic target to the collar

\[
\boxed{
D\asymp Q/E,
\qquad
1\lesssim E\lesssim H^{1/3}.
}
\tag{823.25}
\]

A sufficient theorem need not produce a uniform new fixed power on the entire old M2 range. It is enough to improve the Bourgain--Garaev restored estimate by

\[
\boxed{
\left(\frac{E^3}{H}\right)^{1/2}
L^{-A}
}
\tag{823.26}
\]

for some fixed logarithmic reserve `A`, uniformly on the exact legal M2 cell, before positive norms discard the physical chronology.

Equivalent useful formulations include:

1. a genuinely trilinear `h × p1 × p2` reciprocal theorem for arbitrary near-full modulus `d`;
2. an `h`-averaged refinement of the Bourgain--Garaev prime-prime theorem whose extra gain interpolates from `1` at `E=H^(1/3)` to `H^{-1/2}` at `E=1`;
3. a coherent spectral/dispersion theorem that keeps the divisor shell and both primes with the actual smooth material coefficients before Cauchy;
4. a direct exact mask-aware `h`-Poisson/CRT theorem which converts the remaining collar to the corrected G718/G789 active-conductor geometry without losing the surviving linear signs.

The top endpoint is especially transparent: **one additional square-root cancellation in the material scale would exactly pay the missing `H^{1/2}`.** Current audited black boxes do not provide that cancellation with the full physical coefficient retained.

---

## 7. Claim classification

| Claim | G823 status |
|---|---|
| exact M2 scales `H=Q^eta`, `P^2=QH` | **hostile-certified project input** |
| coherent divisor shell (823.7) | **frozen G794 input / exact** |
| shell coefficient-power mass `D Q^o(1)` | **proved scale lemma** |
| Bourgain--Garaev primary source is published/current | **primary-source + publisher-status check** |
| BG `k1=k2=1` specialization (823.13) | **literature + exact substitution** |
| BG global frontier `delta<1-eta/3` | **NEW PROVED COMPONENT THEOREM** |
| survivor `E<=H^(1/3)` | **proved equivalent reformulation** |
| top BG deficit `H^(1/2)` | **proved exact exponent ledger** |
| BC shell frontier (823.23) | **primary-source comparison + proved substitution** |
| DFI / Irving / Wright top closure | **NO by fixed-power exponent mismatch** |
| Korolev--Changa pointwise route closes whole packet | **NO; G794 restoration audit** |
| Blomer--Pascadi blockwise complete-Kloosterman route closes whole packet | **NO; exact G742/G754 full-Fourier restoration barrier** |
| existing spectral/dispersion theorem literally closes collar | **NOT FOUND** |
| whole M2 | **OPEN** |
| binary Goldbach conjecture | **OPEN** |

---

## 8. Primary-source / provenance ledger

### Task / protocol

- `00_RESEARCH_PROTOCOL.md`: SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G823.md`: SHA-256 `174af613301557d0c62cec178f43f2bd34892e9f4f11f7a7fdcaefe565893470`.

### Direct primary sources audited

1. Bourgain--Garaev, *Kloosterman sums in residue rings*, primary TeX SHA-256 `f357df07ff019761adbbe971a72851c8c6059eccf3f8b2967fb0bfa0273e0eac`. **Used positively.**
2. Bettin--Chandee, *Trilinear forms with Kloosterman fractions*, cached primary TeX SHA-256 `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`. Comparison/no-go.
3. Duke--Friedlander--Iwaniec, *Bilinear forms with Kloosterman fractions*, extracted primary text SHA-256 `48b907b639471169d6142a3ca84e90b82a9eb18a5c961ab4f73c768f6b228bcc`. Comparison/no-go.
4. A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, primary TeX SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`. Comparison/no-go.
5. Fouvry--Shparlinski, *On a ternary quadratic form over primes*, primary extracted text SHA-256 `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`. Comparison/no-go.
6. Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, primary TeX SHA-256 `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`. Current preprint; comparison/no-go only.
7. Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, current primary TeX SHA-256 `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`. Comparison/no-go only.

### Controlling frozen project inputs

- G794 `RESULT.md`: SHA-256 `b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45` — exact coherent divisor shell and pointwise-restoration warning.
- G742/G754 — exact complete-Kloosterman-shell / full-Fourier-width barrier, used only to classify the modern complete-Kloosterman interface.

No target averaging is used positively. No Lean/lake command was run. No push was performed. All G823 writes are confined to `outputs/G823/`.

---

## 9. Diagnostics

`outputs/G823/CHECKER.py` checks the rational exponent identities exactly. The preserved successful run in `CHECKER.txt` includes

```text
BG global-safe frontier delta < 20/21 0.9523809523809523
BG top deficit 1/14 0.07142857142857142
...
BG global-safe frontier delta < 17/18 0.9444444444444444
BG top deficit 1/12 0.08333333333333333
...
G823 EXACT EXPONENT DIAGNOSTICS PASS
```

It also verifies:

- the exact identity `3/2*(1-eta/3)+beta=2`;
- the complement-collar excess `(eta-3 xi)/2`;
- the Bettin--Chandee shell exponent simplifications;
- the endpoint no-match inequalities for DFI, Irving and Wright;
- that the new Bourgain--Garaev frontier strictly dominates the audited BC frontier throughout both endpoint tests.

Finite/numerical diagnostics are evidence only; the analytic theorem is the primary-source substitution in Sections 2--3.

---

## Parent-facing bottom line

G823 finds a real improvement rather than merely another no-match.

The exact M2 divisor shell already has the literal Bourgain--Garaev general-modulus prime-prime reciprocal kernel after fixing the material variable. Because the M2 prime length satisfies `P>sqrt(D)` on every divisor shell, the source's simplest `k1=k2=1` branch gives

\[
P^2(D^{-1/2}+D^{1/2}/P).
\]

After restoring the exact shell coefficient and cancelling the physical `H^{-1}` against the `H` material count, this deletes every compact shell

\[
D<Q^{1-\eta/3}.
\]

The entire unresolved divisor geometry is therefore compressed to

\[
E=Q/D\lesssim H^{1/3}.
\]

But this does not close the endpoint. At `D~Q`, Bourgain--Garaev supplies only `H^{-1/2}` while the physical restoration requires `H^{-1}`; the remaining fixed-power deficit is exactly `H^{1/2}`. The other audited current black boxes do not pay that deficit while retaining the fixed adversarial target and physical chronology.

The sharp successor target is now a joint theorem on the narrow `E<=H^(1/3)` collar, with additional saving `(E^3/H)^(1/2)` beyond the Bourgain--Garaev bound.

\[
\boxed{\textbf{M2 remains OPEN. Goldbach remains OPEN.}}
\]
