# G428 RESULT — reopened Baker deletes a nonempty later-U1 upper-collar subregion; the residual-free atom remains a prime-average theorem gap

Date: 2026-08-30  
Durable child: `goldbach-g428-260830`  
Logical session: `s_99f079762005fbb842cf9e26`

## Verdict

**POSITIVE NEW CANDIDATE UPPER-COLLAR DELETION + SHARPENED NEGATIVE CERTIFICATE FOR THE GENUINE `r=1` ATOM. Goldbach remains OPEN.**

Starting from the hostile-certified Route175 later-U1 family

\[
Q=N^{1/2},\qquad u=pr\asymp N^\beta,\qquad P=N^\tau,\qquad R=N^{\beta-\tau},
\]

with upper collar

\[
\tau\ge h:=1-\beta,
\]

reopening Baker's 2012 Heath--Brown proof **below Theorem 2** gives a genuinely new power-saving region. The important point is that the selected prime length `P` may exceed `Q`, so Baker Theorem 2 itself is not a legal black-box citation. Nevertheless, on the claimed cells:

1. every Heath--Brown Type-II factor is still strictly shorter than `Q`, so Baker Lemmas 9--10 apply literally;
2. every Type-I block lies in Baker's Case 1, whose proof does not require `P<=2Q`;
3. the complete signed residual `kappa(r)` may be absorbed into the shorter Type-II factor exactly as in the hostile-certified Route173 mechanism.

The resulting exact Baker window is

\[
\boxed{
\frac{13}{24}<\beta<\frac{21}{38},
\qquad
5\beta-\frac94<\tau<3-\frac92\beta.
}
\tag{1}
\]

Intersecting (1) with Route175's upper U1 collar deletes a nonempty open subset that was not previously covered.

Define

\[
L_B:=5\beta-\frac94,
\qquad
U_B:=3-\frac92\beta,
\qquad
d:=6\beta-\frac{11}{4}.
\]

Then, with all inequalities interpreted with fixed positive theorem margins:

\[
\boxed{
\frac{13}{24}<\beta<\frac{23}{42}:
\quad L_B<\tau\le d
\text{ is deleted};
}
\tag{2}
\]

\[
\boxed{
\frac{23}{42}<\beta<\frac{11}{20}:
\quad L_B<\tau<U_B
\text{ is deleted};
}
\tag{3}
\]

\[
\boxed{
\frac{11}{20}<\beta<\frac{21}{38}:
\quad L_B<\tau<U_B
\text{ is deleted}.
}
\tag{4}
\]

The exact crossovers are

\[
L_B=h\iff\beta=\frac{13}{24},
\qquad
U_B=d\iff\beta=\frac{23}{42},
\qquad
L_B=U_B\iff\beta=\frac{21}{38}.
\tag{5}
\]

Thus the reopened Baker window is born from the lower edge of the upper collar at `13/24`, loses the physical top `d` at `23/42`, and collapses at `21/38`.

Crucially, it **never reaches the genuine residual-free atom**

\[
\boxed{r=1,\qquad R=1,\qquad\tau=\beta,}
\tag{6}
\]

which occurs for every `beta>11/20` in the certified U1 anatomy.

For that atom the strongest directly audited prime-variable average here is Fouvry--Shparlinski 2011, Theorem 3.3. It gives

\[
\mathcal T_{r=1}
\ll N^{o(1)}
\left(Q^{13/10}P^{3/5}+Q^{13/12}P^{5/6}\right),
\tag{7}
\]

so at `P=N^beta`, `Q=N^{1/2}` the two exponents are

\[
\frac{13}{20}+\frac35\beta,
\qquad
\frac{13}{24}+\frac56\beta.
\tag{8}
\]

The first remains saving for every fixed `beta<7/12`; the second is exactly critical at `beta=11/20` and fails throughout the genuine `r=1` range. Its exact local deficit is

\[
\boxed{
\Delta_{r=1}(\beta)
=\frac{20\beta-11}{24}.
}
\tag{9}
\]

Hence a clean future theorem sufficient for the entire residual-free atom range is an improvement of the second Fouvry--Shparlinski term by

\[
\boxed{P^{-1/21-\varepsilon}.}
\tag{10}
\]

Indeed the normalized required exponent is

\[
\frac{20\beta-11}{24\beta},
\]

whose supremum on `11/20<beta<7/12` is `1/21` at the limiting top edge. Equivalently the raw N-saving required tends to only `1/36`, substantially smaller than the generic Route175 upper-collar target `P^{-1/7}`.

Thus G428 both advances the upper collar and identifies a sharper theorem interface at its structurally irreducible endpoint.

Goldbach remains **OPEN**.

---

## 1. Starting family and exact upper-collar deficit

Route175 is hostile-certified. For a primitive-squarefree U1 fiber

\[
u=pr,
\qquad P=N^\tau,
\qquad R=N^{\beta-\tau},
\]

Fouvry--Shparlinski Lemma 2.7 gives, after the already-certified Route125 smooth-weight, frequency, whole-u selector and numerator-descent restoration,

\[
\mathcal T_{U1}
\ll N^{o(1)}
\left(QPR^{1/2}+Q^{5/4}P^{1/2}R\right).
\tag{11}
\]

The first term has exponent

\[
E_1=\frac12+\frac\beta2+\frac\tau2,
\]

so on the upper collar `tau>=1-beta` its excess is

\[
E_1-1=\frac{\tau-(1-\beta)}2.
\tag{12}
\]

The second term is already saving there. At `r=1`, `tau=beta`, the missing Route175 gain is `N^{-(beta-1/2)}` and no residual-size factor can help.

The U1 upper prime is unique by Route162 (`2b>beta`, with `b=3/2-2beta`). At `r=1` the selector weight is literally one and

\[
\kappa(p)=-2.
\]

There is therefore no hidden selector average or residual cancellation at this endpoint.

---

## 2. Baker primary source and why Theorem 2 cannot simply be quoted

Primary source:

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. **156.4** (2012), 351--372, DOI `10.4064/aa156-4-4`.

Primary PDF SHA-256 independently checked locally:

`2b1b0690e08489b077bb632fef2d6ea777ebe6684dc02efe5d6af9e67127cbda`.

Relevant source locations:

- Heath--Brown decomposition: equations (2.24)--(2.25), printed pp.361--362;
- Lemma 9, reciprocal Type-II bound: printed p.363;
- Lemma 10, average fourth reciprocal energy: printed p.363;
- Lemma 11 and the proof of Theorem 2: printed pp.363--364;
- Type-I Case 1 and Case 2 are separated explicitly in that proof.

Baker Theorem 2 itself assumes

\[
Q^{1/2}\le x\le2Q.
\]

In the later U1 collar `x=P` may exceed `Q`. Therefore applying Theorem 2 as a black box would be illegal. G428 instead reuses only the source subarguments whose literal length hypotheses remain valid.

---

## 3. Reopened Type II with the signed residual inside the energy estimate

A Baker Type-II block writes the selected prime variable after Heath--Brown as

\[
p=mn,
\qquad M_0N_0\asymp P,
\]

and after symmetry one may take

\[
P^{1/2}\lesssim N_0\lesssim P^{2/3},
\qquad M_0\le N_0.
\tag{13}
\]

The phase is

\[
e_q(A_j\overline{rmn}).
\]

Absorb the complete signed residual into the shorter factor:

\[
U=R M_0,\qquad V=N_0,\qquad UV=RP=N^\beta.
\tag{14}
\]

The coefficient on `u=rm` is a divisor convolution of `kappa(r)` with the Heath--Brown coefficient and remains `N^{o(1)}` pointwise after the already-certified smooth tensor separation.

Baker Lemmas 9--10 plus Holder give the reusable four-term estimate

\[
\boxed{
Q^{9/8}(UV)^{3/4}
+Q U^{3/4}V
+Q U V^{3/4}
+Q^{7/8}UV.
}
\tag{15}
\]

Writing `N_0=N^eta`, `tau/2<=eta<=2tau/3`, the worst N-exponents are

\[
E_A=\frac9{16}+\frac34\beta,
\tag{16A}
\]

\[
E_B\le\frac12+\frac34\beta+\frac16\tau,
\tag{16B}
\]

\[
E_C\le\frac12+\beta-\frac18\tau,
\tag{16C}
\]

\[
E_D=\frac7{16}+\beta.
\tag{16D}
\]

Thus Type II is power-saving provided

\[
\beta<\frac7{12},
\qquad
\tau<3-\frac92\beta,
\qquad
\tau>8\beta-4,
\qquad
\beta<\frac9{16}.
\tag{17}
\]

The final Baker window found below lies below `21/38<9/16`, so the last condition is automatic.

### Literal Type-II source lengths

On the claimed window,

\[
V\le P^{2/3}<Q
\]

because `tau<beta<21/38`, while

\[
U\le N^{\beta-\tau/2}<Q.
\]

In fact `tau>L_B>=11/24` at the birth point and the latter inequality has a large fixed margin. Hence Baker Lemma 9's literal `U,V<=q` hypotheses are satisfied even though the original prime length `P` can exceed `Q`.

---

## 4. Type I gives the decisive lower Baker line

In Baker's Heath--Brown decomposition every Type-I block has its long variable at least `P^(2/3)` at the power scale. Baker's Type-I Case 1 applies whenever

\[
N_0>Q^{2/5}P^{1/5}.
\]

The inequality

\[
P^{2/3}>Q^{2/5}P^{1/5}
\]

is equivalent to

\[
\tau>\frac37.
\]

Every cell claimed by G428 has

\[
\tau>L_B\ge L_B(13/24)=\frac{11}{24}>\frac37.
\]

Therefore **all relevant Type-I blocks are in Baker Case 1**; no use of Theorem 2's global `P<=2Q` range is made.

Case 1 gives

\[
Q^{11/10}P^{4/5}
\]

before restoring the residual. Restoring `r` absolutely costs `R N^{o(1)}`, so

\[
E_I=\frac{11}{20}+\beta-\frac15\tau.
\tag{18}
\]

Hence Type I is saving exactly when

\[
\boxed{\tau>5\beta-\frac94=L_B.}
\tag{19}
\]

This lower line is stronger than the Type-II `E_C` line because

\[
L_B-(8\beta-4)=\frac74-3\beta>0
\]

for `beta<7/12`.

Combining (16)--(19) therefore gives (1). Its nonemptiness condition is

\[
5\beta-\frac94<3-\frac92\beta
\iff
\boxed{\beta<\frac{21}{38}}.
\tag{20}
\]

---

## 5. Exact intersection with the hostile-certified Route175 upper collar

The Route175 upper U1 collar is:

- for `13/24<beta<11/20`, `h<=tau<=d`;
- for `11/20<beta<7/12`, `h<=tau<=beta`.

The exact identities

\[
L_B-h=6\beta-\frac{13}{4},
\tag{21}
\]

\[
U_B-d=\frac{23}{4}-\frac{21}{2}\beta,
\tag{22}
\]

produce the new `23/42` crossover. This yields the deletion map (2)--(4).

The remaining upper-collar portions after G428 still include, depending on beta,

- a lower slice `h<=tau<=L_B`;
- for `beta>23/42`, an upper slice beginning at `U_B`;
- and for every `beta>11/20`, the endpoint `tau=beta`, `r=1`.

No equality surface of the Baker inequalities is promoted: `tau=L_B`, `tau=U_B`, and `beta=21/38` remain theorem collars unless separately supplied with logarithmic saving.

---

## 6. Full Route125 frequency, smooth-weight, prime-power and descent ledger

### 6.1 Frequencies and prefactor

The Route125 material frequency length is

\[
H=N^{\beta-1/2+o(1)}
\]

and the Poisson prefactor is `H^{-1}` at the power scale. Baker/Fouvry--Shparlinski are applied separately for each material frequency. Restoring `H N^eta` frequencies cancels the Poisson prefactor up to `N^eta`; the farther smooth Fourier tail is arbitrary-power small.

The target `N` remains fixed and adversarial throughout.

### 6.2 Smooth weights

The certified Route175/G381 bounded-variation and tensor-separation interface applies unchanged. In the Baker Type-II opening the residual and one Heath--Brown variable are convolved only after separating the smooth one-variable factors; the resulting coefficient remains divisor-bounded. Outer logarithmic prime weights cost only polylogarithmic factors.

### 6.3 Prime powers

Replacing the genuine prime weight by `Lambda` for the Heath--Brown identity and subtracting proper prime powers costs at most

\[
QRP^{1/2}N^{o(1)}.
\]

Its exponent is

\[
\frac12+\beta-\frac\tau2
\le\frac32\beta<\frac78
\]

on the upper collar. Thus prime powers are negligible.

### 6.4 Nonprimitive numerator descent

For each nonzero material frequency write

\[
D=(A_j,q),\qquad q=Dq'.
\]

Then exactly

\[
e_q(A_j\overline{pr})
=e_{q'}((A_j/D)\overline{pr}).
\]

On layers where the Baker Type-II lengths remain below `q'`, every positive power of `Q` in (15) improves after replacing `Q` by `Q/D`.

If `q'<max(U,V)`, trivial summation of the full descended family gives

\[
(Q/D)PRN^{o(1)}.
\]

The condition `q'<max(U,V)` forces enough descent that its exponent is `<1` throughout (1): both `beta+2tau/3<1` and `2beta-tau/2<1` follow from the strict Baker lines. Thus deep descent is power-saving. The Type-I Case-1 threshold only becomes easier when `Q` is replaced by `Q/D`.

There are only `N^{o(1)}` exact divisor layers per material frequency. No new gcd collar appears.

---

## 7. Fouvry--Shparlinski prime average: exact test of the upper collar

Primary source:

Etienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. **150.3** (2011), 285--314, DOI `10.4064/aa150-3-5`.

- Lemma 2.7, printed p.296, is the source of Route175.
- Theorem 3.3, printed p.301, proves uniformly for `1<=x<=Q^(3/2)`

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
\left(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6}\right)Q^\varepsilon.
}
\tag{23}
\]

For a fixed residual `r`, apply (23) to the prime variable and restore the residual family absolutely. This gives

\[
R\left(Q^{13/10}P^{3/5}+Q^{13/12}P^{5/6}\right)N^{o(1)}.
\tag{24}
\]

The exponents are

\[
F_1=\frac{13}{20}+\beta-\frac25\tau,
\qquad
F_2=\frac{13}{24}+\beta-\frac16\tau.
\tag{25}
\]

The second term satisfies

\[
F_2=1\iff\tau=6\beta-\frac{11}{4}=d.
\tag{26}
\]

But the physical upper U1 collar always has `tau<=d` in the first later band, and for `beta>11/20` one has `d>=beta`, so (23) deletes **no open upper-collar cell** after the full residual family is restored.

Numerator descent causes no hidden loss. On good descended layers (23) improves with the smaller modulus scale. If `P>(Q/D)^(3/2)`, the required descent is so deep that the trivial descended family is already power-saving; indeed the resulting exponent is `<beta+2tau/3<1` in the present geometry.

---

## 8. The genuine `r=1` atom and its sharp current theorem target

At `r=1`, no residual family is restored. Route162 gives exactly one upper prime and selector weight one. The normalized off-zero family is schematically

\[
H^{-1}\sum_{1\le |j|\ll HN^\varepsilon}
\sum_{q\sim Q}\mu(q)
\sum_{p\sim P}^{\rm prime}(\log p)
W_{q,j}(p/P)e_q(Nj\bar p).
\tag{27}
\]

Fouvry--Shparlinski Theorem 3.3 gives (7)--(8). Therefore:

\[
\frac{13}{20}+\frac35\beta<1
\quad\text{for}\quad\beta<\frac7{12},
\]

while

\[
\frac{13}{24}+\frac56\beta<1
\iff
\beta<\frac{11}{20}.
\]

Since the actual atom starts only for `beta>11/20`, the second term is the exact current obstruction.

A local theorem only needs to improve it by

\[
N^{-(20\beta-11)/24-\varepsilon}.
\tag{28}
\]

If expressed as a prime-length power `P^{-sigma}`, the exact condition is

\[
\sigma>rac{20\beta-11}{24\beta}.
\tag{29}
\]

The right side increases to `1/21` as `beta->7/12`. Thus (10) is a clean uniform residual-free target.

This is much sharper than simply repeating the generic `P^{-1/7}` target from Route175, because Theorem 3.3 has already exploited the fact that `r=1` leaves a genuine one-prime reciprocal average.

---

## 9. Other tested interfaces do not close `r=1`

### 9.1 Reopened Baker at `r=1`

The Type-II second Baker-energy term becomes

\[
QP^{11/12},
\]

with exponent

\[
\frac12+\frac{11}{12}\beta.
\]

It is saving only for `beta<6/11`, strictly below the onset `11/20` of the certified `r=1` atom. Thus the new Baker mechanism cannot reach (6).

### 9.2 Bettin--Chandee arbitrary-coefficient trilinear theorem

Treating the material frequency as the third BC variable gives, after the exact frequency prefactor, a first BC term of exponent

\[
\boxed{\frac12+\frac{19}{20}\beta,}
\]

which is saving only for `beta<10/19`. The prime support does not improve the L2 norm at the power scale. Hence the BC arbitrary-coefficient theorem is already supercritical throughout the `r=1` upper collar. Wright's arbitrary-coefficient partially-fixed-modulus refinement likewise does not provide the missing prime-specific saving in this map.

### 9.3 Additive reciprocity

The exact reciprocity transformation changes

\[
e_q(A\bar p)
\]

into a modulus-`p` inverse phase in `q`, times a smooth reciprocal correction. This moves the difficulty to a prime-modulus family with a signed Mobius coefficient on `q`; it does not create a second prime variable or a target average. No audited prime-variable theorem applies to this transformed inner `mu(q)` sequence.

### 9.4 Complete Kloosterman / spectral completion

Completing the short inverse phase introduces a full dual Fourier variable before one reaches a complete Kloosterman kernel. Current complete-Kloosterman bilinear theorems, e.g. Pascadi 2026 Theorem 1.1 and the Blomer--Pascadi 2026 complete-sum framework, are estimates for bilinear forms in complete sums at a fixed modulus. They do not by direct substitution preserve the present varying prime modulus together with the original Mobius `q` coefficient and the material-frequency normalization. A generic completion/Parseval step loses the short-frequency advantage rather than producing the required `P^{-1/21}`.

Thus no positive `r=1` attachment is claimed from complete-sum spectral technology.

---

## 10. Exact checker

`outputs/G428/check_g428.py` is a dependency-free rational guardrail. It verifies:

- the new Baker boundaries `13/24`, `23/42`, `21/38`;
- all Type-I and Type-II exponent inequalities on exact interior rational cells;
- literal Type-II length conditions;
- the Baker Case-1 condition `tau>3/7` on every claimed cell;
- the Fouvry--Shparlinski critical line `tau=d`;
- the `r=1` Fouvry--Shparlinski deficit `1/36` at the limiting top;
- the normalized target `P^{-1/21}`;
- the Baker `r=1` threshold `6/11` and BC threshold `10/19`;
- the prime-power bound.

Final output:

```text
G428 EXACT CHECKS PASS
Baker new beta ceiling = 21/38 = 0.5526315789473685
Baker lower line tau > 5 beta - 9/4
Baker upper line tau < 3 - 9 beta/2
transition U=d at beta=23/42 = 0.5476190476190477
r=1 FS deficit at beta->7/12 = 1/36
uniform r=1 sufficient prime gain = P^(-1/21-epsilon)
```

The checker verifies algebra only; the infinite estimates depend on the cited primary theorems plus the hostile-certified Route125/Route175 transfer interfaces.

---

## 11. Classification and parent-facing reusable statements

### New candidate positive statement

> **G428 reopened-Baker later-U1 lemma.**  
> At the hostile-certified primitive-squarefree later-U1 root, preserve the complete signed residual and reopen Baker's Heath--Brown decomposition. Absorb the residual into the shorter Type-II factor before Baker Lemmas 9--10, while using only Baker Type-I Case 1. Then every fixed-margin cell satisfying
> \[
> \frac{13}{24}<\beta<\frac{21}{38},
> \qquad
> 5\beta-\frac94<\tau<3-\frac92\beta
> \]
> has a fixed power saving after complete Route125 frequency, smooth-weight, prime-power and numerator-descent restoration. Intersecting with Route175 gives the deletions (2)--(4).

Status: **candidate theorem-interface extension**, internally derived from primary Baker lemmas and hostile-certified transfer inputs; it should receive an independent hostile duplicate before parent promotion.

### Sharp residual-free missing theorem

> **G428 `r=1` target.**  
> For `11/20<beta<7/12`, the genuine U1 fiber `u=p`, `P=N^beta`, reduces after the exact Route125 normalization to a fixed-target prime reciprocal average. Fouvry--Shparlinski Theorem 3.3 leaves only the second term
> \[
> Q^{13/12}P^{5/6}.
> \]
> A local gain `N^{-(20beta-11)/24-epsilon}` suffices, and a uniform prime gain
> \[
> \boxed{P^{-1/21-\varepsilon}}
> \]
> suffices throughout the full residual-free range.

Status: **open theorem interface / negative certificate for audited current inputs**.

### Not claimed

G428 does not delete:

- the complete later-U1 upper collar;
- the residual-free atom `r=1`;
- Route175's lower U1 collar;
- T0, M1, or M2;
- unreduced original physical-overlap layers outside the attached certified interfaces;
- H5 as a whole;
- the Goldbach conjecture.

**Goldbach remains OPEN.**
