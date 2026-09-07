# G991 RESULT — exact cross-level Parseval orthogonality and localization of the signed D-covariance wall

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g991-260901`  
Logical session: `s_8d4da73c0a9e17670f00e4f7`

## Executive verdict

\[
\boxed{\textbf{NEW EXACT CROSS-LEVEL REDUCTION + FIXED-POWER COMPONENT DELETIONS; FINAL LOGARITHMIC COVARIANCE OPEN.}}
\]

G991 keeps the physical outer `mu(D)` sign before the final modulus triangle and constructs the requested genuine `D_1,D_2` quadratic kernel while retaining the material variable `h` and both physical primes.

The principal new result is stronger than generic cross-level near-orthogonality:

> **After pulling two legal large M2 levels `D_1,D_2` to their common modulus `[D_1,D_2]`, complete cross-Parseval is exactly level-diagonal.**

If

\[
g=(D_1,D_2),\qquad D_1=ga,\qquad D_2=gb,
\]

then the common-modulus collision relation is

\[
 b h\overline{p_1}\equiv a h'\overline{p_1'}\pmod{[D_1,D_2]}.
\]

The exact unit mask implies `(h,D_1)=(h',D_2)=1`. Reducing modulo `a` forces `a=1`; reducing modulo `b` forces `b=1`. Hence a complete cross-level resonance requires

\[
\boxed{D_1=D_2.}
\]

On the diagonal, frozen G867 injectivity then forces `(h,p_1)=(h',p_1')`.

Consequently every actual `D_1\ne D_2` interaction is **entirely caused by the centered discrepancy of the restricted inverse-prime `p_2` sampling set**, not by a nonzero complete-Parseval main term.

This gives two further unconditional reductions for the global signed-D strategy:

1. the whole diagonal level contribution is smaller than the coefficient-blind D-Cauchy critical energy by a factor `X^{-1}=Q^{-1}L^{O(1)}`;
2. all distinct-level pairs with
   \[
   [D_1,D_2]\le P^2L^C
   \]
   are fixed-power negligible by a large-gcd incidence count, with relative factor
   \[
   \frac{P^2}{X^2}L^{O(1)}
   =Q^{\eta-1}L^{O(1)},
   \qquad \eta=2\beta-1\in(1/7,1/6),
   \]
   i.e. between `Q^{-6/7+o(1)}` and `Q^{-5/6+o(1)}`.

Thus the unique hard cross-level family is

\[
\boxed{
D_1\ne D_2,
\qquad
[D_1,D_2]>P^2L^C,
}
\]

and its kernel is exactly a centered restricted-sampling discrepancy. On this family

\[
P<\sqrt{[D_1,D_2]}\,L^{-C/2},
\]

so the physical second-prime interval lies below the square root of the common lcm modulus. The current pointwise homogeneous reciprocal-prime theorem audited in frozen G933 therefore does not even have its printed source-length range on this survivor.

G991 does **not** prove the final logarithmic cancellation theorem. The sharp successor is a signed centered cross-level covariance estimate on the super-prime-square lcm region. Such an estimate would yield precisely the desired logarithmic improvement after taking the square root of the global `p_2` energy.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence gate and the G925 status correction

The task points to the G925 top/polylog-`v` collar. At the G991 evidence gate, however,

`outputs/G925/RESULT.md`

is writable and has no `RESULT.sha256`. G925 is therefore **provisional only** and is not used as a positive theorem.

The needed collar is independently reconstructed below from frozen/hash-valid inputs:

```text
5083b371379eb495c50f812d4589d5f67a5e1673adb84d090c9aa593aa438c6c  outputs/G795/RESULT.md
352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0  outputs/G867/RESULT.md
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  outputs/G868/RESULT.md
b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876  outputs/G872/RESULT.md
6de4852db7daf0ea3e2519cde09753e83959f19c4136c2d9d0b5ddf862c7a45c  outputs/G876/RESULT.md
4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4  outputs/G933/RESULT.md
38a68e2fd3161a88b6a3f11a679bcd53ec6da307a6470744bd7badddf8fc397f  outputs/G926/RESULT.md
```

Nearby G989 was also writable/no-sidecar and was not used positively.

No new external theorem is used positively in the new G991 lemmas. Literature comparisons below use already source-audited frozen inputs only. The target `N` stays fixed and adversarial throughout.

---

## 2. Independent reconstruction of the polylog-v collar

Frozen G795 gives the exact coherent coordinate

\[
r=vD,\qquad (v,D)=1,
\]

and on squarefree support

\[
\boxed{
\frac{\mu(r)}{\phi(v)}
=
\frac{\mu(v)\mu(D)}{\phi(v)}.
}
\tag{2.1}
\]

The physical phase is exactly

\[
\boxed{
 e_D\!\left(Nh\overline{s v p_1p_2}\right).
}
\tag{2.2}
\]

Frozen G867/G868 give on the large shell `D>C_*HP`

\[
\boxed{
|S_D|\ll \frac{P\sqrt{HD}}{\log P},
}
\tag{2.3}
\]

where

\[
P=Q^\beta,
\quad
H=Q^{2\beta-1},
\quad
P^2=QH,
\quad
\frac47<\beta<\frac7{12}.
\tag{2.4}
\]

For fixed `s,v` put

\[
X\asymp Q/(sv),\qquad D\asymp X.
\]

Using `sum_{D~X}sqrt D << X^{3/2}` and the pre-Poisson factors `H^{-1}/(phi(s)phi(v))`,

\[
\mathcal B_{v>V}^{clean}
\ll
\frac{Q^2}{\log P}
\sum_s\frac1{s^{3/2}\phi(s)}
\sum_{v>V}\frac1{v^{3/2}\phi(v)}.
\tag{2.5}
\]

For squarefree `v`,

\[
\phi(v)\ge \sqrt{v/2},
\]

hence

\[
\sum_{v>V}\frac1{v^{3/2}\phi(v)}\ll V^{-1}.
\]

The `s` series converges absolutely, so

\[
\boxed{
\mathcal B_{v>V}^{clean}
\ll
\frac{Q^2}{\log P}V^{-1}.
}
\tag{2.6}
\]

Frozen G868 supplies the physical Route125 factor `asymp L=log N`, with `log P~L`, and only a fixed legal restoration budget `L^{C_rest}`. Thus

\[
\boxed{
\forall R>0\ \exists B=B(R,C_{rest}):
\quad
v>L^B\Rightarrow O_R(Q^2L^{-R}).
}
\tag{2.7}
\]

The frozen small-D branch is already fixed-power negligible. Therefore G991 independently reaches the required polylogarithmic `v` collar without using provisional G925.

**Classification:** proved component theorem from frozen G795/G867/G868.

---

## 3. Exact signed D-family before the modulus triangle

Fix one legal collar state

\[
s,v\le L^{B_0},
\qquad
X\asymp Q/(sv).
\]

Define on the large-D branch

\[
A_D(x)
:=
\sum_{h\asymp H}a_D(h)
\sum_{p_1\asymp P}b_{1,D}(p_1)
 e_D\!\left(c_Dh\overline{p_1}x\right),
\tag{3.1}
\]

with

\[
\boxed{c_D\equiv N\overline{sv}\pmod D.}
\tag{3.2}
\]

The inherited populated support has

\[
(Nsvhp_1p_2,D)=1.
\tag{3.3}
\]

The physical fixed-D packet is

\[
S_D
=
\sum_{p_2\asymp P}b_{2,D}(p_2)A_D(\overline{p_2}).
\tag{3.4}
\]

Let `rho_D` contain only the inherited outer coefficient data that remain linear after the fixed-D construction. The signed family is

\[
\boxed{
\mathcal T_{s,v}
=
\sum_{D\asymp X}^{sf}
\mu(D)\rho_D S_D.
}
\tag{3.5}
\]

No modulus triangle has yet spent `mu(D)`.

---

## 4. The non-diagonal D1,D2 kernel

Write

\[
F(p_2)
:=
\sum_{D\asymp X}^{sf}
\mu(D)\rho_D b_{2,D}(p_2)A_D(\overline{p_2}).
\]

Then

\[
\mathcal T_{s,v}=\sum_{p_2}F(p_2).
\]

One Cauchy in the same physical second-prime family gives

\[
\boxed{
|\mathcal T_{s,v}|^2
\le
n_*\mathcal E_{s,v},
\qquad
\mathcal E_{s,v}:=\sum_{p_2}|F(p_2)|^2,
}
\tag{4.1}
\]

where cleanly `n_*<<P/log P`. Expanding,

\[
\boxed{
\mathcal E_{s,v}
=
\sum_{D_1,D_2}
\mu(D_1)\mu(D_2)
\rho_{D_1}\overline{\rho_{D_2}}
\mathcal K(D_1,D_2),
}
\tag{4.2}
\]

with

\[
\boxed{
\mathcal K(D_1,D_2)
:=
\sum_{p_2}
 b_{2,D_1}(p_2)\overline{b_{2,D_2}(p_2)}
 A_{D_1}(\overline{p_2})
 \overline{A_{D_2}(\overline{p_2})}.
}
\tag{4.3}
\]

This is a genuine non-diagonal level kernel formed before D-level positivity.

**Classification:** proved exact reduction.

---

## 5. New exact theorem: complete cross-Parseval is level-diagonal

Fix `D_1,D_2`, write

\[
g=(D_1,D_2),
\qquad
D_1=ga,
\qquad
D_2=gb.
\]

Squarefreeness gives

\[
(a,b)=(a,g)=(b,g)=1.
\]

Let

\[
M=[D_1,D_2]=gab.
\]

Because `(Nsv,M)=1`, one common unit

\[
c\equiv N\overline{sv}\pmod M
\]

reduces to the multipliers `c_{D_i}`.

Pull the two additive systems to `Z/MZ`. A pair of physical frequencies contributes

\[
 e_M\!\left(
 c\left(
 b h\overline{p_1}-a h'\overline{p_1'}
 \right)x
 \right).
\]

Complete orthogonality requires

\[
\boxed{
 b h\overline{p_1}
\equiv
 a h'\overline{p_1'}
\pmod M.
}
\tag{5.1}
\]

Reduce modulo `a`. The right side vanishes, while `b,h,p_1` are units modulo `a` by the exact physical masks. Hence `a|h`. But `(h,a)=1`, so `a=1`. Similarly `b=1`. Therefore

\[
\boxed{D_1=D_2.}
\tag{5.2}
\]

On the diagonal `D_1=D_2=D`, frozen G867's large-shell injectivity makes the remaining collision exactly

\[
(h,p_1)=(h',p_1').
\]

Thus

\[
\boxed{
\sum_{x\bmod M}A_{D_1}(x)\overline{A_{D_2}(x)}
=
\begin{cases}
D E_D,&D_1=D_2=D,\\
0,&D_1\ne D_2,
\end{cases}
}
\tag{5.3}
\]

where

\[
E_D:=\sum_{h,p_1}|a_D(h)b_{1,D}(p_1)|^2.
\]

**Classification:** new proved lemma.

---

## 6. Cross-level restricted-sampling discrepancy

Because `M>=D_i>C_*HP>2P`, distinct physical `p_2` give distinct inverse residues modulo M.

Define the weighted sampling function

\[
\nu_{12}(x)
:=
\sum_{p_2}
 b_{2,D_1}(p_2)\overline{b_{2,D_2}(p_2)}
 1_{x\equiv\overline{p_2}\,(M)}.
\tag{6.1}
\]

Set

\[
\bar\nu_{12}
:=
M^{-1}\sum_{x\bmod M}\nu_{12}(x),
\qquad
\nu_{12}^{\circ}(x):=\nu_{12}(x)-\bar\nu_{12}.
\]

Then exactly

\[
\mathcal K(D_1,D_2)
=
\bar\nu_{12}
\sum_{x\bmod M}A_{D_1}(x)\overline{A_{D_2}(x)}
+
\mathcal D(D_1,D_2),
\tag{6.2}
\]

where

\[
\boxed{
\mathcal D(D_1,D_2)
:=
\sum_{x\bmod M}
\nu_{12}^{\circ}(x)
A_{D_1}(x)\overline{A_{D_2}(x)}.
}
\tag{6.3}
\]

By (5.3),

\[
\boxed{
D_1\ne D_2
\Longrightarrow
\mathcal K(D_1,D_2)=\mathcal D(D_1,D_2).
}
\tag{6.4}
\]

Hence all non-diagonal level interaction is precisely a centered inverse-prime sampling discrepancy.

On the diagonal, (6.2) is the weighted same-level density/discrepancy decomposition of frozen G933.

**Classification:** new proved exact reduction.

---

## 7. Diagonal levels are globally power-small

By positive completion,

\[
\mathcal K(D,D)\le DE_D.
\tag{7.1}
\]

On a clean prime-indicator cell,

\[
E_D\ll HP/\log P.
\tag{7.2}
\]

There are `O(X)` levels, so the total diagonal energy is

\[
\ll X^2HP/\log P\cdot L^{O(1)}.
\tag{7.3}
\]

The coefficient-blind D-Cauchy bound for (4.1) has critical energy

\[
\boxed{
\mathcal E_{crit}
:=X\sum_{D\asymp X}DE_D
\asymp X^3HP/\log P
}
\tag{7.4}
\]

up to fixed cell factors. Therefore the diagonal is smaller by

\[
\boxed{X^{-1}=Q^{-1}L^{O(1)}.}
\tag{7.5}
\]

So the hard same-level G933 discrepancy is not an obstruction for this global signed-D strategy.

**Classification:** new proved scale consequence.

---

## 8. Small-lcm cross pairs are power-small

Pairwise sampled Cauchy gives

\[
|\mathcal K(D_1,D_2)|
\le
\sqrt{D_1E_{D_1}D_2E_{D_2}}
\ll
XHP/\log P\cdot L^{O(1)}.
\tag{8.1}
\]

Fix a constant C and suppose

\[
[D_1,D_2]\le P^2L^C.
\tag{8.2}
\]

Since `D_i~X`,

\[
(D_1,D_2)\gg X^2/(P^2L^C).
\]

For any G,

\[
\#\{D_1,D_2\asymp X:(D_1,D_2)\ge G\}
\ll
\sum_{g\ge G}(X/g)^2
\ll X^2/G.
\tag{8.3}
\]

Thus the number of pairs satisfying (8.2) is

\[
\boxed{\ll P^2L^C.}
\tag{8.4}
\]

Their total cross energy divided by (7.4) is

\[
\ll
\frac{P^2}{X^2}L^{O(1)}.
\]

Using `X~Q/(sv)`, `s,v` polylogarithmic, and `P^2=QH`,

\[
\boxed{
\frac{P^2}{X^2}L^{O(1)}
=Q^{\eta-1}L^{O(1)},
\qquad
\eta=2\beta-1\in(1/7,1/6).
}
\tag{8.5}
\]

This is `Q^{-6/7+o(1)}` to `Q^{-5/6+o(1)}`. Hence every fixed legal logarithmic restoration is harmless.

Therefore

\[
\boxed{
D_1\ne D_2,\quad [D_1,D_2]\le P^2L^C
}
\]

is a fixed-power-negligible cross-level component.

**Classification:** new proved component theorem; no Möbius cancellation used.

---

## 9. Sharp hard survivor and literature interface

The only cross-level family still capable of sitting at the logarithmic wall is

\[
\boxed{
D_1\ne D_2,
\qquad
[D_1,D_2]>P^2L^C.
}
\tag{9.1}
\]

On this family the kernel is exactly `mathcal D(D_1,D_2)` by (6.4). Moreover

\[
P<\sqrt{[D_1,D_2]}\,L^{-C/2}.
\tag{9.2}
\]

Frozen G933 directly audited the current Korolev--Changa homogeneous reciprocal-prime theorem and records its useful source range beginning at `q^{1/2+epsilon}`. Taking `q=[D_1,D_2]`, the G991 hard survivor lies below that square-root threshold. Thus that pointwise theorem does not literally attach here.

Frozen G872 proves that if the levels are first placed into a positive orthogonal direct sum, multiplication by `mu(D)` is a unitary sign gauge and produces no gain. Frozen G876 proves that coupling the levels in common physical coordinates creates a genuine cross-level arithmetic covariance rather than a free operator saving.

G991 therefore localizes the exact missing theorem to the centered restricted-sampling covariance on distinct, low-gcd, super-prime-square-lcm levels.

---

## 10. Minimal successor theorem

Coefficient-blind D-Cauchy gives only

\[
\mathcal E_{s,v}
\le
X\sum_D\mathcal K(D,D)
\le
X\sum_DDE_D,
\tag{10.1}
\]

which is the critical scale.

Define the hard signed covariance

\[
\mathcal C_{s,v}^{hard}
:=
\sum_{\substack{D_1\ne D_2\\[D_1,D_2]>P^2L^C}}
\mu(D_1)\mu(D_2)
\rho_{D_1}\overline{\rho_{D_2}}
\mathcal D(D_1,D_2).
\tag{10.2}
\]

A sufficient theorem for a linear fixed logarithmic gain `L^{-A}` is

\[
\boxed{
|\mathcal C_{s,v}^{hard}|
\ll
X\left(\sum_{D\asymp X}DE_D\right)L^{-2A-C_0},
}
\tag{10.3}
\]

uniformly for the legal polylogarithmic `s,v` collar and exact physical tensor/mask cells, with `C_0` large enough to pay the fixed restoration budget.

Sections 7--8 are already power-smaller. Hence (10.3) would imply

\[
\mathcal E_{s,v}
\ll
X\sum_DDE_D\,L^{-2A},
\]

and (4.1), with `n_*<<P/log P`, gives

\[
\boxed{
|\mathcal T_{s,v}|
\ll
\frac{P\sqrt H}{\log P}X^{3/2}L^{-A}.
}
\tag{10.4}
\]

This is exactly the desired signed modulus-family improvement at the G991 normalization.

No frozen project theorem or audited current literature theorem proves (10.3).

**Status:** OPEN successor theorem.

---

## 11. Relation to the direct Möbius-reciprocal route

Exact additive reciprocity before the quadratic step converts the same top/collar D-family into a long Möbius reciprocal sum modulo the physical composite modulus `sv p_1p_2`. Frozen G926 shows that this direct route has ample source length but no current semiprime/general-modulus black box preserving the physical masks and coefficient structure.

G991 is the quadratic restricted-sampling realization of the same missing arithmetic. Its new value is that it removes two substantial pieces from the future theorem:

- the whole same-level diagonal;
- every cross-level pair with lcm at most `P^2L^C`.

A future theorem need act only on the distinct low-gcd super-prime-square-lcm covariance.

---

## 12. Exact diagnostics

`outputs/G991/CHECKER.py` is stdlib-only. It verifies common-lcm pullback, exact distinct-level orthogonality, diagonal resonance, the sampling density/discrepancy identity and a finite large-gcd count.

Clean output:

```text
PAIR (77, 91) full_err=4.842e-14 sample=7.233570 density=0.000000 discrepancy=7.233570 M=1001 reson=0
PAIR (77, 143) full_err=5.171e-14 sample=5.597773 density=0.000000 discrepancy=5.597773 M=1001 reson=0
PAIR (91, 143) full_err=1.206e-13 sample=5.078183 density=0.000000 discrepancy=5.078183 M=1001 reson=0
PAIR (77, 77) full_err=5.684e-14 sample=10.713801 density=12.000000 discrepancy=1.286199 M=77 reson=4
PAIR (91, 91) full_err=0.000e+00 sample=6.162674 density=12.000000 discrepancy=5.837326 M=91 reson=4
PAIR_COUNT squarefree_odd_levels= 32 gcd>=20 exact= 36 union_majorant= 889
G991 EXACT CROSS-LEVEL CHECK PASS
```

Finite checks are diagnostic only; the promoted statements have direct proofs above.

---

## 13. Claim ledger

| Claim | G991 status |
|---|---|
| G925 is frozen/certified at G991 gate | **NO — provisional only** |
| required polylog-v tail localization | **YES — independently reproved from frozen G795/G867/G868** |
| outer `mu(D)` remains live before modulus triangle | **YES / exact chronology** |
| global p2-Cauchy creates a genuine `D_1,D_2` kernel | **NEW PROVED EXACT REDUCTION** |
| complete cross-Parseval has distinct-level resonances | **NO — NEW EXACT LEVEL ORTHOGONALITY** |
| every non-diagonal level interaction is centered inverse-prime sampling discrepancy | **NEW PROVED LEMMA** |
| diagonal levels are an obstruction for the global signed-D strategy | **NO — power-smaller by `X^{-1}`** |
| same-level G933 theorem must be solved first | **NO for this strategy** |
| `[D_1,D_2]<=P^2L^C` cross pairs are deletable | **YES — NEW fixed-power component** |
| hard survivor | **distinct levels, lcm `>P^2L^C`, centered discrepancy only** |
| Korolev--Changa pointwise reciprocal-prime theorem attaches on hard survivor | **NO — physical P is below `sqrt(lcm)`** |
| positive level-diagonal spectral norm can exploit `mu(D)` | **NO — frozen G872 sign-gauge theorem** |
| signed hard covariance theorem (10.3) | **OPEN** |
| requested full logarithmic D-family theorem proved | **NO** |
| M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

G991 constructs the exact non-diagonal signed `D_1,D_2` kernel requested by the task and materially shrinks the theorem frontier.

The decisive exact fact is that **complete cross-Parseval is strictly level-diagonal**: after common-lcm pullback, the unit masks force every resonance to have `D_1=D_2`. Therefore all genuine cross-level interaction is not a complete-Fourier main term; it is the centered discrepancy created by sampling only the physical inverse primes.

For the global signed-D strategy the diagonal itself is fixed-power small, and large-gcd/small-lcm cross pairs are also fixed-power small. The only hard family is

\[
D_1\ne D_2,\qquad [D_1,D_2]>P^2L^C,
\]

where the `p_2` interval lies below the square root of the common lcm and the current pointwise reciprocal-prime theorem does not enter its printed range.

The remaining theorem is therefore very specific: prove a signed centered cross-level restricted-Parseval covariance estimate of the form (10.3) on this super-prime-square-lcm family before a positive D-level norm erases `mu(D_1)mu(D_2)`. An `L^{-2A}` energy saving gives exactly `L^{-A}` in the linear modulus family.

That covariance theorem remains open.

\[
\boxed{\textbf{M2 remains OPEN. Goldbach remains OPEN.}}
\]
