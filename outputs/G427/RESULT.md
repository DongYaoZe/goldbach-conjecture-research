# G427 RESULT — Irving fixed-cofactor hybrid deletes the full Route119 ordinary-central residual

Date: 2026-08-30  
Durable child: `goldbach-g427-260830`  
Logical session: `s_6374e54aa3bf4a6fdcb3aebc`

## Verdict

**POSITIVE LITERATURE-DEPENDENT ROUTE119 CLOSURE CANDIDATE.**

Starting from the hostile-certified Route115/G239 ordinary largest-first normalization, the entire Route119 residual corridor

\[
\boxed{
\frac{17}{33}<S\le T<\frac9{17},
\qquad
T+\frac{11}{12}S\ge1
}
\tag{1}
\]

admits a stronger source-legal estimate than the Baker theorem used in Route115.

There are two levels of improvement.

1. **Direct Irving Theorem 1.1 already improves Baker.** It replaces the binding Baker term
   \[
   QX^{11/12}
   \]
   by
   \[
   QX^{9/10},
   \]
   and therefore deletes the nonempty Route119 subregion
   \[
   \boxed{T+\frac9{10}S<1.}
   \tag{2}
   \]
   On the diagonal this moves the boundary from `12/23` to `10/19`.

2. **A fixed-cofactor reciprocity transfer allows Irving's stronger fixed-numerator Type-II machinery to be used without imposing a fixed-numerator hypothesis on the Type-I pieces.** The resulting complete nonzero-frequency bound is
   \[
   \boxed{
   E_{\ne0}
   \ll
   N^{\frac12T+\frac{11}{8}S+o(1)}
   +
   N^{\frac76T+\frac23S+o(1)}.
   }
   \tag{3}
   \]
   Throughout (1), the first exponent dominates, and
   \[
   \boxed{
   \frac12T+\frac{11}{8}S
   <\frac{135}{136}<1.
   }
   \tag{4}
   \]
   Hence the **whole Route119 nonzero family is power-saving**, uniformly up to the hostile limiting corner.

Route115's zero mode was already independently hostile-certified and is unchanged by this replacement. Therefore, conditional only on the already-certified Route115/G239 normalization and zero-mode theorem,

\[
\boxed{
\text{the full ordinary-central Route119 residual is deletable.}
}
\tag{5}
\]

The worst off-zero margin from (4) is `N^{-1/136+o(1)}`.

This is a substantial project-level advance, but under the research protocol it should receive an **independent hostile duplicate before parent promotion**. It is not a proof of binary Goldbach. **Goldbach remains OPEN.**

---

## 1. Certified starting normalization

Use the exact Route115/G239 packet after small-gcd extraction. For distinct giant primes, write

\[
m_1=ga,\qquad m_2=gc,\qquad (a,c)=1,\qquad n=N/g.
\]

After Poisson in the second smooth solution variable and cancellation of the nonprimitive small divisor

\[
s=(nh,a),
\]

the relevant primitive nonzero phase is

\[
\boxed{
 e_q\!\left(A\overline{cp}\right),
}
\tag{6}
\]

where

\[
q=p_1\frac{a}{s},\qquad
A=\frac{nh}{s},\qquad
p=p_2.
\tag{7}
\]

For one fixed small packet `(g,a,c,s)` and one nonzero material frequency `h`:

- `(A,q)=1`;
- `(c,q)=1`;
- `q=N^{T+o(1)}`;
- `p\asymp X=N^{S+o(1)}`;
- all small factors are at most
  \[
  R=\exp((\log\log(3N))^3)=N^{o(1)}.
  \]

The material frequency length and Poisson prefactor are

\[
H=N^{T+S-1+o(1)},
\qquad H^{-1},
\tag{8}
\]

so applying an estimate separately for every `h` and restoring all `H` frequencies costs no fixed power.

The fixed Goldbach target is never averaged.

---

## 2. First improvement: Irving Theorem 1.1

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2 / Functiones et Approximationes Commentarii Mathematici 51 (2014), Theorem 1.1, proves

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
\left(
Q^{5/4}x^{5/8}
+Qx^{9/10}
+Q^{7/6}x^{13/18}
\right)Q^\varepsilon
\tag{9}
\]

for

\[
Q^{2/3}\le x\le Q^{3/2}.
\tag{10}
\]

This theorem explicitly improves both Fouvry--Shparlinski and Baker in the near-balanced range.

### Range check

In Route119,

\[
\frac ST>
\frac{17/33}{9/17}
=\frac{289}{297}
>\frac23,
\tag{11}
\]

and `S<=T`, so (10) holds with a large fixed exponent margin after every `N^{o(1)}` small-factor distortion.

Mapping `(Q,x)=(N^T,N^S)` gives

\[
I_1=\frac54T+\frac58S,
\qquad
I_2=T+\frac9{10}S,
\qquad
I_3=\frac76T+\frac{13}{18}S.
\tag{12}
\]

Across Route119,

\[
I_1-I_2=\frac{10T-11S}{40}<0,
\tag{13}
\]

because `T/S<297/289<11/10`, and

\[
I_3-I_2=\frac{15T-16S}{90}<0,
\tag{14}
\]

because `T/S<297/289<16/15`.

Thus Irving's middle term is the unique binding term throughout the corridor.

Consequently direct Theorem 1.1 deletes

\[
\boxed{
\frac{17}{33}<S\le T<\frac9{17},
\quad
T+\frac{11}{12}S\ge1,
\quad
T+\frac9{10}S<1.
}
\tag{15}
\]

A compact equivalent description is

\[
\boxed{
\frac{17}{33}<S<\frac{10}{19},
\qquad
\max\!\left(S,1-\frac{11}{12}S\right)
\le T<
\min\!\left(\frac9{17},1-\frac9{10}S\right).
}
\tag{16}
\]

Useful landmarks are

\[
\frac{12}{23}<\frac{10}{19},
\qquad
\frac{10}{19}-\frac{12}{23}=\frac{2}{437},
\tag{17}
\]

and the Irving line meets the old top edge `T=9/17` at

\[
S=\frac{80}{153}.
\tag{18}
\]

So even the direct theorem already proves a genuine new Route119 polygon.

At the hostile top corner, however,

\[
I_2(9/17,9/17)=\frac{171}{170}>1,
\]

leaving a clean `Q^{-1/90}` gap beyond Irving, rather than Route119's earlier `Q^{-1/36}` gap beyond Baker.

---

## 3. Exact fixed-cofactor reciprocity identity

The small inner cofactor `c` prevents direct use of Irving's fixed-numerator Theorem 1.3 if one merely rewrites

\[
e_q(A\overline{cp})=e_q(A\bar c\bar p),
\]

because `\bar c mod q` varies with the modulus.

There is, however, an exact transfer to the enlarged modulus `cq`.

For `(c,q)=(p,cq)=1`, additive reciprocity gives

\[
\frac{\bar c_q}{q}+\frac{\bar q_c}{c}
\equiv \frac1{cq}\pmod1.
\]

Multiplying by `A\bar p_{cq}` yields

\[
\boxed{
 e_q(A\overline{cp})
 =
 e_{cq}(A\bar p)
 \,e_c(-A\bar q\bar p).
}
\tag{19}
\]

All inverse subscripts are the natural moduli.

`checker.py` verified (19) exactly on **33,120** finite coprime tuples.

This identity is the key new mechanism in G427.

---

## 4. The periodic factor is legally separable

Fix `c` and split the outer moduli into residue classes

\[
q\equiv u\pmod c,\qquad (u,c)=1.
\tag{20}
\]

There are at most `c=N^{o(1)}` such classes. On one class the second factor in (19) is

\[
\omega_u(p)
:=e_c(-A\bar u\bar p),
\tag{21}
\]

a fixed unit-modulus function on `(Z/cZ)^x`.

By multiplicative Fourier inversion,

\[
\omega_u(r)
=
\sum_{\chi\bmod c}\widehat\omega_u(\chi)\chi(r),
\tag{22}
\]

where

\[
\sum_\chi|\widehat\omega_u(\chi)|
\le \varphi(c)^{1/2}
=N^{o(1)}
\tag{23}
\]

by Parseval and Cauchy--Schwarz.

For the Vaughan Type-II factorization `p=lm`, Dirichlet characters satisfy

\[
\chi(lm)=\chi(l)\chi(m).
\tag{24}
\]

Thus the periodic factor changes the two theorem-facing coefficient sequences separately; it does **not** create an outer-modulus-dependent inner coefficient.

This is exactly the coefficient class permitted by Irving Lemma 3.2.

---

## 5. Hybrid Irving proof: fixed numerator only where it is legal

The strongest point is that one does **not** need to claim a character-twisted version of Irving Theorem 1.3 wholesale.

Apply Vaughan's identity to the original prime sum in (6), exactly as Irving does.

### Type II

For every Type-II piece, use (19), split (20), expand (22), and put

\[
C=cq.
\]

Then the theorem-facing phase is

\[
e_C(A\overline{lm}),
\]

with **literal fixed integer numerator `A`** across the whole `C`-average.

The transformed moduli are a subset of `C\asymp cQ`. Since Irving Lemma 3.2 is an `L^1` sum over all moduli, enlarging this special subset to all `C\asymp cQ` is legal. The fixed character twists from (24) are absorbed into Irving's arbitrary bounded coefficient sequences `alpha_l,beta_m`.

Irving Lemma 3.2 (primary PDF pp.6--9) allows arbitrary complex `alpha_l,beta_m` bounded by 1, with the fixed numerator dependence explicit. Divisor-function coefficients produced by Vaughan are absorbed into `N^{o(1)}`, exactly as Irving states in the proof of his theorems.

### Type I

For Type-I pieces, **do not perform the fixed-cofactor transfer**. Leave the phase as

\[
e_q(A\bar c\,\overline{lm}).
\]

The effective primitive numerator may vary with `q`, but Irving Lemma 3.4 is already a

\[
\sum_{q\sim Q}\max_{(a,q)=1}
\]

Type-I estimate. Hence the varying `A\bar c` is legally absorbed by the maximum, and the inner Type-I coefficient remains the required `1`.

This hybrid use of Lemma 3.2 and Lemma 3.4 avoids the only obvious obstruction to applying the fixed-numerator technology to a general Route115 small-cofactor packet.

---

## 6. Re-running Irving's optimization

Irving's proof of Theorem 1.3 gives, for `LM\asymp X`, the Type-II bound

\[
\left(1+\frac{|A|}{XQ}\right)^{1/2}
\left(
QXU^{-1/2}
+Q^{1/2}X^{11/8}
\right)N^{o(1)},
\tag{25}
\]

and Type I contributes

\[
Q^{3/2}U\,N^{o(1)}.
\tag{26}
\]

In G427 Type II uses `cQ` instead of `Q`, but `c=N^{o(1)}`, so every fixed-power exponent is unchanged.

Choose, as in Irving,

\[
U=\min(X^{1/3},Q^{-1/3}X^{2/3}).
\tag{27}
\]

Since `S<=T` in Route119, the second branch is the exponent-level choice. Combining (25)--(27) yields

\[
\boxed{
Q^{1/2}X^{11/8}
+Q^{7/6}X^{2/3}
}
N^{o(1)}.
\tag{28}
\]

This is the same power shape as Irving Theorem 1.3, but it has now been derived legally for the Route115 fixed-small-cofactor phase without assuming that `A\bar c mod q` is fixed.

---

## 7. Fixed-target conductor ledger

For one material frequency,

\[
A=\frac{N}{g}\frac{h}{s}.
\]

The material range is

\[
|h|\ll HN^{o(1)},
\qquad
H=N^{T+S-1+o(1)}.
\]

Thus

\[
|A|\ll N^{T+S+o(1)}.
\tag{29}
\]

Meanwhile

\[
XQ=N^{S+T+o(1)}.
\tag{30}
\]

Therefore

\[
\boxed{
1+\frac{|A|}{XQ}=N^{o(1)}.
}
\tag{31}
\]

The target `N` remains fixed and adversarial; it appears only inside the fixed numerator for each `h` packet. No target averaging is used.

Negative frequencies are handled by conjugation / replacing `A` with `|A|` in the absolute-value theorem.

---

## 8. Exact Route119 exponent polygon

Put

\[
Q=N^{T+o(1)},\qquad X=N^{S+o(1)}.
\]

Equation (28) gives

\[
\boxed{
J_1(T,S)=\frac12T+\frac{11}{8}S,
\qquad
J_2(T,S)=\frac76T+\frac23S.
}
\tag{32}
\]

Their difference is

\[
J_1-J_2=\frac{17S-16T}{24}.
\tag{33}
\]

In Route119,

\[
\frac TS<\frac{297}{289}<\frac{17}{16},
\]

so

\[
\boxed{J_1>J_2.}
\tag{34}
\]

Both exponents are increasing in `S,T`. Hence their worst point is the limiting top corner. There

\[
J_1(9/17,9/17)
=\frac{135}{136},
\tag{35}
\]

and

\[
J_2(9/17,9/17)
=\frac{33}{34}.
\tag{36}
\]

Consequently the complete nonzero Route119 family satisfies

\[
\boxed{
E_{\ne0}\ll N^{135/136+o(1)}.
}
\tag{37}
\]

The strict inequalities `S,T<9/17` only improve this margin.

---

## 9. Smooth weights, endpoints, and all outer families

### Smooth weights

G239 hostile-certified that the Route115 Poisson amplitudes and ratio weights have fixed/polylogarithmic normalized variation. For the hybrid proof one additionally needs the prime-side coefficient entering Lemma 3.2 to be independent of the varying modulus.

On every dyadic compact box, a smooth coupled amplitude in normalized `(q/Q,p/X)` variables admits a finite Fourier/Mellin tensor expansion

\[
W(q/Q,p/X)
=\sum_j c_j U_j(q/Q)V_j(p/X)+O(N^{-A})
\tag{38}
\]

with total coefficient mass `N^{o(1)}` after choosing any fixed required differentiability order. The `U_j` factor is harmless in an `L^1` modulus sum; `V_j` is handled by partial summation in the prime variable. Thus no forbidden `q`-dependent Type-II coefficient is introduced.

Irving himself explicitly removes logarithmic weights by partial summation and handles the product restriction `lm\asymp x` by Fourier analysis in the proof of Theorems 1.1/1.3.

### Prime powers

Irving's proof replaces primes by `Lambda` and records the total prime-power contribution as `O(X^{1/2+epsilon})` for one modulus packet. After full outer-modulus restoration and the cancelling `H^{-1}*H` frequency ledger, this is at most

\[
QX^{1/2}N^{o(1)}
=N^{T+S/2+o(1)}.
\]

Throughout the corridor,

\[
T+\frac S2<\frac{27}{34}<1,
\tag{39}
\]

so prime powers are power-negligible.

### Small packets

Restoring `m_1,m_2,g,a,c,s`, residue classes modulo `c`, multiplicative-character expansions, dyadic pieces, and tensor terms costs

\[
R^{O(1)}N^{o(1)}=N^{o(1)}.
\tag{40}
\]

### Outer modulus family

For fixed small data, `p_1 -> q=p_1a/s` and `q -> C=cq` are injective. Irving sums over all moduli in a dyadic interval, so restriction to this prime-times-small-factor family costs nothing.

### Frequency family

The estimate is applied separately to every material nonzero `h`. The `H` resulting applications exactly cancel the Poisson prefactor `H^{-1}` at fixed-power scale, as in certified Route115.

### Exceptional giant-prime cases

The `p_1=p_2`, giant-prime-divides-`N`, and giant-prime-divides-`h` cases are exactly the power-negligible/no-solution cases already certified in G239; the Irving replacement does not alter them.

### Zero mode

No Irving theorem is used for `h=0`. Route115/G239's signed zero-mode theorem remains separate and already gives `o(N/log N)`.

---

## 10. Why the other requested ingredients are no longer the bottleneck

### Fouvry--Shparlinski Section 2

Their averaged reciprocal-energy Lemma 2.3 is the ancestor of Baker's Type-II input. Irving Lemma 2.3 generalizes it to arbitrary fixed higher moments, and Lemma 3.1 converts that stronger energy into the direct improvement (9). The superficially stronger one-coefficient branches of FS Lemma 2.4/Corollary 2.6 do not replace an arbitrary Vaughan Type-II piece because one theorem-facing factor is unweighted there; Irving Lemma 3.2 is the appropriate arbitrary-coefficient fixed-numerator interface.

### Bourgain--Garaev

The explicit general-modulus bilinear reciprocal theorem can be optimized on the critical two-factor Type-II split, but in the Route119 near-balanced range its restored exponent is no better than the old pointwise/Garaev architecture. It is not needed once Irving's modulus-average higher moment is retained.

### Wright

Wright Theorem 2.1 permits a fixed denominator factor `R`, but the Route115 cofactors are only `N^{o(1)}`. Its explicit `R` factors therefore cannot improve the fixed-power frontier here. More importantly, the fixed-cofactor reciprocity identity (19) gives a stronger legal use of that arithmetic information through Irving's fixed-numerator modulus average.

### Pascadi / Milićević--Qin--Wu / Blomer--Pascadi

The 2025--26 breakthroughs concern bilinear forms of **complete Kloosterman sums**

\[
S(am,n;c),
\]

not the incomplete one-prime reciprocal coefficient in (6). Completing the prime reciprocal sum produces full dual coefficient arrays and is not a literal substitution into those theorems. Blomer--Pascadi's current general-modulus theorem gives a `c^{-1/32}` critical square-root saving, but its published balanced bound becomes non-saving on the `c^{2/3}` dual length generated by the hostile Vaughan endpoint. Pascadi's non-abelian result is also weakest on near-prime moduli, precisely the Route115 anatomy. These theorems are therefore compatible with G427 but are not premises of (37).

The withdrawn Dong--Robles--Zeindler v1 result is not used.

---

## 11. Reusable lemma

### Fixed-small-cofactor Irving lemma for Route115

Let `q` range over a dyadic family `q~Q`, let `c=N^{o(1)}` be fixed with `(c,q)=1`, and let `A` be fixed during one modulus-average packet. Consider a prime reciprocal sum with phase

\[
e_q(A\overline{cp}).
\]

Assume:

1. `Q^{1/2+delta} <= X <= Q^{1+o(1)}` for a fixed `delta>0`;
2. the prime and modulus amplitudes are smooth dyadic weights of `N^{o(1)}` tensor/variation norm;
3. Type-II coefficient sequences after Vaughan are divisor-bounded;
4. all nonprimitive factors common to `A` and `q` have already been cancelled.

Then, after splitting `q mod c`, applying (19), and expanding the finite periodic factor by multiplicative characters modulo `c`, Irving Lemma 3.2 applies to every Type-II piece with the literal fixed numerator `A`; Type I is bounded in the original modulus by Irving Lemma 3.4. Consequently

\[
\boxed{
\sum_{q\sim Q}^{\rm relevant}
\left|\sum_{p\sim X}^{\rm prime} w_{q}(p)e_q(A\overline{cp})\right|
\ll
\left(1+\frac{|A|}{QX}\right)^{1/2}
\left(Q^{1/2}X^{11/8}+Q^{7/6}X^{2/3}\right)N^{o(1)}.
}
\tag{41}
\]

The theorem remains pointwise in the external Goldbach target; `A` may depend on that fixed target and on a separately fixed Fourier frequency.

Applied to Route119 and restored over all frequencies/small packets, (41) gives (37).

---

## 12. Exact checker

`outputs/G427/checker.py` verifies:

- the exact phase transfer (19) on **33,120** coprime finite tuples;
- all Irving Theorem 1.1 exponent comparisons;
- the new direct line `T+9S/10=1` and diagonal `10/19`;
- the hybrid exponents `J1,J2`;
- the hostile top values `135/136` and `33/34`;
- the fixed-target conductor exponent cancellation;
- the prime-power exponent ledger;
- `J1<1` on **1,594 exact rational Route119 residual cells**.

Final checker output is preserved in `outputs/G427/checker.txt`.

---

## 13. Primary-source ledger

Primary sources inspected directly:

1. **A. J. Irving**, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2 / Funct. Approx. Comment. Math. 51 (2014): Theorems 1.1 and 1.3; Lemmas 2.3, 3.1, 3.2, 3.4; proof §§4.1 and 4.3. Local primary text SHA-256 `2A11E879CE470B9119A0CD1A50CE0C65E758F7D09853D261287D2139C3D10100`; PDF SHA-256 `E33CE581863D13081BDE2F7DA03B3E798C237DCA9C553C7710B917C96F8EB810`.
2. **Roger C. Baker**, *Kloosterman sums with prime variable*, Acta Arith. 156 (2012): Theorem 2 and its Heath--Brown Type-I/II proof. Local text SHA-256 `A5A1B4B338A9645DC2B15BD02B1C9B914F7657FA737376D13BA3B0FB5FCBF8F6`.
3. **E. Fouvry and I. E. Shparlinski**, *On a ternary quadratic form over primes*, Acta Arith. 150 (2011): Lemmas 2.1--2.7, especially averaged reciprocal energy Lemma 2.3 and double-sum Lemma 2.4. Local text SHA-256 `EE518550A217E35647E0A74E8B1DCC57ACA96C1B70573013E2D4626E420F9BF6`.
4. **J. Bourgain and M. Z. Garaev**, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, arXiv:1211.4184, local text SHA-256 `5302551191855EEA7593FB82C912F8E7292AD464D388E4DC49A61C6716959ED3`.
5. **J. Bourgain and M. Z. Garaev**, *Kloosterman sums in residue rings*, arXiv:1309.1124, Theorem 3 and multilinear Lemma 1, local text SHA-256 `F6B8E7AE4B6253B77F2C00A46D6F4F21CDBA5F31AE4C27D93CD96BEEC3500270`.
6. **Thomas Wright**, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177, Theorem 2.1, cached source SHA-256 `DC6D5309D2A5CFC87E6F5FD02D1A39855683FB15E330928E46B39E053917A3E2`.
7. **Alexandru Pascadi**, *Non-abelian amplification and bilinear forms with Kloosterman sums*, current primary text SHA-256 `499AFFDDC118C99EBEA779A86EBF8EA09EC9996ED881D0898C183A48972BCF02`.
8. **Valentin Blomer and Alexandru Pascadi**, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, Theorems `thm:bilinear-forms-balanced-lengths` and `thm:bilinear-forms-general`, primary TeX SHA-256 `77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`.
9. **Milićević--Qin--Wu**, current bilinear-complete-Kloosterman source, local text SHA-256 `AD7973362AB19843836365FBDCCD4980B53696928F546480A62364775EED6A4C`.

Project inputs:

- Route115 SHA-256 `D13E22E31E046CE963234FBEAD95A025DD8E7E567FF91D5D86179D8950A85D3E`;
- Route119 SHA-256 `D20B7D6C0DFAFCBCBBEB285F734BD74C3C602E5F18084D1FAE110E4FDAF24A0B`;
- hostile G239 RESULT SHA-256 `10F23ADC40C46429A0DE571C928B5F0152C66BE7FBDC2D835C33F54D815E8495`.

---

## Final classification

| Claim | G427 verdict |
|---|---|
| direct Irving Theorem 1.1 attaches to Route119 | **YES** |
| direct new subpolygon | `T+9S/10<1` |
| direct diagonal frontier | `10/19` |
| direct remaining top q-gap | `Q^{-1/90}` |
| fixed-cofactor phase transfer (19) | **PROVED EXACTLY** |
| periodic cofactor phase preserves Type-II coefficient separation | **YES; multiplicative-character expansion, N^{o(1)} cost** |
| Irving Lemma 3.2 fixed numerator on transformed Type II | **LEGAL** |
| Irving Lemma 3.4 on untransformed Type I | **LEGAL** |
| fixed-N conductor | **N^{o(1)} / harmless** |
| complete Route119 nonzero family | `N^{135/136+o(1)}` |
| Route119 zero mode | **already hostile-certified in Route115/G239** |
| full Route119 ordinary-central residual | **DELETABLE, pending independent hostile duplicate before promotion** |
| current complete-Kloosterman breakthroughs needed | **NO; wrong kernel for this proof** |
| Goldbach conjecture | **OPEN** |
