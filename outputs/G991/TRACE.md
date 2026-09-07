# G991 TRACE — signed D-level cross-covariance after Parseval

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g991-260901`
Logical session: `s_8d4da73c0a9e17670f00e4f7`

## T00 — scope, evidence gate, and status

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G991.md` first. G991 is not STRICT BLIND.

The task points to the G925 top/polylog-v collar, but at the G991 evidence gate `outputs/G925/RESULT.md` is writable and has no `RESULT.sha256`. Therefore G925 is **provisional navigation only** and no positive final inference below depends on it.

Frozen/read-only/hash-valid project inputs used positively:

```text
5083b371379eb495c50f812d4589d5f67a5e1673adb84d090c9aa593aa438c6c  outputs/G795/RESULT.md
352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0  outputs/G867/RESULT.md
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  outputs/G868/RESULT.md
b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876  outputs/G872/RESULT.md
6de4852db7daf0ea3e2519cde09753e83959f19c4136c2d9d0b5ddf862c7a45c  outputs/G876/RESULT.md
4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4  outputs/G933/RESULT.md
38a68e2fd3161a88b6a3f11a679bcd53ec6da307a6470744bd7badddf8fc397f  outputs/G926/RESULT.md
```

Nearby G989 existed but was writable/no-sidecar and was not used positively.

No new external theorem is used positively in the G991 lemmas. The only external-theorem comparisons are inherited source-audited negative interfaces from frozen G872/G926/G933. Hence no uncited primary theorem is promoted.

One fixed adversarial sufficiently large even target N is retained throughout. No target averaging, Lean/lake, or push is used.

---

## T01 — independently rebuild the polylog-v collar from frozen inputs

Frozen G795 gives the exact coherent shell coordinate

\[
r=vD,\qquad (v,D)=1,
\]

and, on squarefree support,

\[
\boxed{\frac{\mu(r)}{\phi(v)}=\frac{\mu(v)\mu(D)}{\phi(v)}.}
\tag{991.1}
\]

The exact physical phase is

\[
\boxed{
 e_D\!\left(Nh\overline{s v p_1p_2}\right).
}
\tag{991.2}
\]

Frozen G867/G868 give, on the large coherent shell `D>C_*HP`, the clean fixed-D Parseval bound

\[
\boxed{
|S_D|\ll \frac{P\sqrt{HD}}{\log P},
}
\tag{991.3}
\]

with

\[
P=Q^\beta,\qquad H=Q^{2\beta-1},\qquad P^2=QH,
\qquad \frac47<\beta<\frac7{12}.
\tag{991.4}
\]

The pre-Poisson physical factor is `H^{-1}` and the inducing lift has coefficient `1/phi(s)`.

For fixed `s,v`, put

\[
X\asymp \frac{Q}{sv},\qquad D\asymp X.
\tag{991.5}
\]

Using only `#\{D\asymp X\}\ll X`,

\[
\sum_{D\asymp X}\sqrt D\ll X^{3/2}.
\]

Thus the clean tail `v>V` is

\[
\ll \frac{P}{\sqrt H\log P}
\sum_s\frac1{\phi(s)}
\sum_{v>V}\frac1{\phi(v)}
\left(\frac Q{sv}\right)^{3/2}.
\]

Since `P/sqrt(H)=sqrt(Q)`, this is

\[
\ll \frac{Q^2}{\log P}
\sum_s\frac1{s^{3/2}\phi(s)}
\sum_{v>V}\frac1{v^{3/2}\phi(v)}.
\tag{991.6}
\]

On the squarefree physical v-support,

\[
\phi(v)\ge \sqrt{v/2},
\]

because for every odd prime `p`, `p-1>=sqrt(p)`, and the prime 2 costs at most `sqrt 2`. Hence

\[
\sum_{v>V}\frac1{v^{3/2}\phi(v)}\ll \sum_{v>V}v^{-2}\ll V^{-1}.
\tag{991.7}
\]

Also `sum_s s^{-3/2}/phi(s)` converges absolutely. Therefore

\[
\boxed{
\mathcal B^{clean}_{v>V}\ll \frac{Q^2}{\log P}V^{-1}.
}
\tag{991.8}
\]

Frozen G868 gives the physical Route125 macroscopic factor `asymp L=log N`, with `log P~L`, and only a fixed legal restoration budget `L^{C_rest}`. Therefore for every requested fixed R one may choose a fixed `B=B(R,C_rest)` so that

\[
\boxed{
v>L^B\Longrightarrow O_R(Q^2L^{-R}).
}
\tag{991.9}
\]

The frozen G868 small-D branch is fixed-power negligible and remains so after the same restriction.

Thus G991 independently obtains the only G925 input it needs: the dangerous family is a polylogarithmic v-collar, with quantifiers `for every R there exists B(R)`.

Classification: **proved component theorem from frozen G795/G867/G868; independent of provisional G925**.

---

## T02 — exact signed collar packet before modulus triangle

Fix one legal `s,v` collar cell with

\[
s,v\le L^{B_0},\qquad X\asymp Q/(sv).
\]

On the large-D branch define

\[
A_D(x)
:=
\sum_{h\asymp H}a_{D}(h)
\sum_{p_1\asymp P}b_{1,D}(p_1)
 e_D\!\left(c_Dh\overline{p_1}x\right),
\tag{991.10}
\]

where

\[
\boxed{c_D\equiv N\overline{sv}\pmod D.}
\tag{991.11}
\]

The inherited unit mask gives

\[
(Nsvhp_1p_2,D)=1
\tag{991.12}
\]

on populated terms. The fixed-D physical packet is

\[
S_D=\sum_{p_2\asymp P}b_{2,D}(p_2)A_D(\overline{p_2}).
\tag{991.13}
\]

Let `rho_D` contain exactly the outer coefficient data still linear after the fixed-D construction; do not put any phase already spent inside a positive norm back into rho.

The signed D-family is

\[
\boxed{
\mathcal T_{s,v}
=\sum_{D\asymp X}^{sf}
\mu(D)\rho_D S_D.
}
\tag{991.14}
\]

This is the literal resource that would be lost by the modulus triangle inequality.

Classification: exact frozen-coordinate reconstruction.

---

## T03 — one global p2 Cauchy creates the requested non-diagonal D1,D2 kernel

Do **not** take absolute values in D. Write

\[
F(p_2):=
\sum_{D\asymp X}^{sf}
\mu(D)\rho_D b_{2,D}(p_2)A_D(\overline{p_2}).
\]

Then

\[
\mathcal T_{s,v}=\sum_{p_2}F(p_2)
\]

and one Cauchy in the same physical second-prime family gives

\[
\boxed{
|\mathcal T_{s,v}|^2
\le n_*\,\mathcal E_{s,v},
\qquad
\mathcal E_{s,v}:=\sum_{p_2}|F(p_2)|^2,
}
\tag{991.15}
\]

where `n_*` is the physical p2 support size (cleanly `ll P/log P`). Expanding the energy,

\[
\boxed{
\mathcal E_{s,v}
=\sum_{D_1,D_2}
\mu(D_1)\mu(D_2)
\rho_{D_1}\overline{\rho_{D_2}}
\mathcal K(D_1,D_2),
}
\tag{991.16}
\]

with the genuine cross-level kernel

\[
\boxed{
\mathcal K(D_1,D_2)
:=\sum_{p_2}
 b_{2,D_1}(p_2)\overline{b_{2,D_2}(p_2)}
 A_{D_1}(\overline{p_2})
 \overline{A_{D_2}(\overline{p_2})}.
}
\tag{991.17}
\]

No D-sign has been erased before (991.16). This is exactly the non-diagonal quadratic form requested by G991.

Classification: **proved exact reduction**.

---

## T04 — pairwise common-lcm pullback

Fix `D_1,D_2` and let

\[
g=(D_1,D_2),\qquad D_1=ga,\qquad D_2=gb,
\qquad (a,b)=(a,g)=(b,g)=1,
\tag{991.18}
\]

using squarefreeness. Put

\[
M=[D_1,D_2]=gab.
\tag{991.19}
\]

Because `(Nsv,M)=1`, there is one common unit

\[
c\equiv N\overline{sv}\pmod M
\]

whose reductions modulo `D_i` are the `c_{D_i}` in (991.11).

Pull `A_{D_i}` back to functions on `Z/MZ` by reduction of x. For one pair of physical frequencies the complete-x phase is

\[
 e_M\!\left(
 c\left(
 b h\overline{p_1}-a h'\overline{p_1'}
 \right)x
 \right).
\tag{991.20}
\]

Hence complete orthogonality demands

\[
\boxed{
bh\overline{p_1}\equiv ah'\overline{p_1'}\pmod M.}
\tag{991.21}
\]

This is the exact cross-level Parseval collision relation.

Classification: **proved exact common-space formula**.

---

## T05 — new theorem: complete cross-Parseval is exactly level-diagonal

Suppose (991.21) holds.

Reduce modulo `a`. Since `(a,bhp_1)=1` by (991.12) and squarefree coprimality,

\[
a\mid h.
\]

But `(h,D_1)=1`, hence `(h,a)=1`; therefore

\[
\boxed{a=1.}
\]

Likewise reduction modulo `b` gives

\[
\boxed{b=1.}
\]

Thus

\[
D_1=D_2=g.
\tag{991.22}
\]

When `D_1=D_2=D`, the collision relation is the ordinary G867 condition

\[
h\overline{p_1}\equiv h'\overline{p_1'}\pmod D.
\]

On the maintained large branch `D>C_*HP`, G867 injectivity implies

\[
(h,p_1)=(h',p_1').
\]

Therefore

\[
\boxed{
\sum_{x\bmod M}
A_{D_1}(x)\overline{A_{D_2}(x)}
=
\begin{cases}
D E_D,&D_1=D_2=D,\\
0,&D_1\ne D_2,
\end{cases}}
\tag{991.23}
\]

where

\[
E_D:=\sum_{h,p_1}|a_D(h)b_{1,D}(p_1)|^2.
\]

This is stronger than generic cross-level near-orthogonality: **the complete Fourier systems at distinct physical levels are exactly orthogonal after the common-lcm pullback.**

Classification: **NEW PROVED LEMMA**.

---

## T06 — exact density/discrepancy split for the cross-level prime sample

Because `M>=D_i>C_*HP>2P`, distinct physical primes `p_2~P` give distinct inverse residues modulo M.

For the pair `(D_1,D_2)` define the weighted inverse-prime sampling function

\[
\nu_{12}(x)
:=
\sum_{p_2}
 b_{2,D_1}(p_2)\overline{b_{2,D_2}(p_2)}
 1_{x\equiv\overline{p_2}\,(M)}.
\tag{991.24}
\]

Let

\[
\bar\nu_{12}:=\frac1M\sum_{x\bmod M}\nu_{12}(x),
\qquad
\nu_{12}^\circ(x):=\nu_{12}(x)-\bar\nu_{12}.
\tag{991.25}
\]

Then exactly

\[
\mathcal K(D_1,D_2)
=
\bar\nu_{12}
\sum_{x\bmod M}A_{D_1}(x)\overline{A_{D_2}(x)}
+
\mathcal D(D_1,D_2),
\tag{991.26}
\]

where

\[
\boxed{
\mathcal D(D_1,D_2)
:=
\sum_{x\bmod M}
\nu_{12}^\circ(x)
A_{D_1}(x)\overline{A_{D_2}(x)}.
}
\tag{991.27}
\]

By (991.23),

\[
\boxed{
D_1\ne D_2
\quad\Longrightarrow\quad
\mathcal K(D_1,D_2)=\mathcal D(D_1,D_2).
}
\tag{991.28}
\]

Thus **every non-diagonal level interaction is purely a centered restricted-sampling discrepancy.**

For `D_1=D_2`, (991.26) reduces to G933's same-level density/discrepancy split (with weighted prime localizers).

Classification: **NEW PROVED EXACT REDUCTION**.

---

## T07 — diagonal levels are power-smaller for the signed-family target

The fixed-D restricted moment satisfies

\[
\mathcal K(D,D)
\le D E_D
\tag{991.29}
\]

by the same positive completion used in G867.

On a clean cell,

\[
E_D\ll \frac{HP}{\log P}.
\tag{991.30}
\]

There are `O(X)` levels with `D~X`, so the whole diagonal energy is

\[
\ll \frac{HP}{\log P}X^2L^{O(1)}.
\tag{991.31}
\]

The coefficient-blind D-Cauchy critical scale for (991.15) is

\[
\boxed{
\mathcal E_{crit}
:=X\sum_{D\asymp X}DE_D
\asymp \frac{HP}{\log P}X^3
}
\tag{991.32}
\]

up to the fixed cell budget. Hence the diagonal ratio is

\[
\boxed{X^{-1}=Q^{-1}L^{O(1)},}
\tag{991.33}
\]

a fixed-power saving. Therefore the same-level G933 discrepancy, although hard for a per-level strategy, is **not** the obstruction in the global signed-D strategy.

Classification: **NEW scale consequence**.

---

## T08 — small-lcm / large-gcd cross pairs are also power-smaller

For any pair, sampled Cauchy and (991.29) give

\[
|\mathcal K(D_1,D_2)|
\le
\sqrt{D_1E_{D_1}D_2E_{D_2}}
\ll
X\frac{HP}{\log P}L^{O(1)}.
\tag{991.34}
\]

Fix any constant C and call a pair small-lcm if

\[
[D_1,D_2]\le P^2L^C.
\tag{991.35}
\]

Since `D_i~X`, such a pair has

\[
(D_1,D_2)\gg \frac{X^2}{P^2L^C}.
\]

The number of ordered pairs with gcd at least G is bounded by

\[
\sum_{g\ge G}
\#\{D\asymp X:g\mid D\}^2
\ll
X^2\sum_{g\ge G}g^{-2}
\ll \frac{X^2}{G}.
\tag{991.36}
\]

Therefore the number of small-lcm pairs is

\[
\boxed{\ll P^2L^C.}
\tag{991.37}
\]

Their total absolute cross energy is at most

\[
\ll
P^2L^C\cdot
X\frac{HP}{\log P}L^{O(1)}.
\tag{991.38}
\]

Relative to (991.32), this is

\[
\boxed{
\frac{P^2}{X^2}L^{O(1)}
=
\frac HQ\,(sv)^2L^{O(1)}
=Q^{\eta-1}L^{O(1)},
\qquad \eta=2\beta-1\in(1/7,1/6),
}
\tag{991.39}
\]

which ranges from `Q^{-6/7+o(1)}` to `Q^{-5/6+o(1)}` and is therefore arbitrary-fixed-log negligible after every fixed legal restoration.

So G991 proves a second genuine component deletion:

\[
\boxed{
D_1\ne D_2,\ [D_1,D_2]\le P^2L^C
\quad\text{is power-small in the cross-level energy.}
}
\tag{991.40}
\]

No Mobius cancellation is credited in this deletion.

Classification: **NEW PROVED COMPONENT THEOREM**.

---

## T09 — sharp hard survivor: centered discrepancy beyond the prime square

After T07--T08, only

\[
\boxed{
D_1\ne D_2,\qquad [D_1,D_2]>P^2L^C
}
\tag{991.41}
\]

can contribute at the logarithmic wall.

On this survivor the complete cross mean is zero by T05, so the kernel is exactly the centered discrepancy (991.27). Moreover

\[
P<\sqrt{[D_1,D_2]}\,L^{-C/2}.
\tag{991.42}
\]

Thus the physical second-prime sample lies **below the square root of the common lcm modulus**.

This matters for the nearest pointwise reciprocal-prime route. Frozen G933 directly audited the current Korolev--Changa homogeneous reciprocal-prime theorem: its useful range begins at prime length `q^{1/2+epsilon}`. In the G991 hard cross-level survivor, with `q=[D_1,D_2]`, the physical P is already below `q^{1/2}`. Hence that theorem has no literal pointwise attachment even before one confronts the huge `(h,p_1,h',p_1')` correlation family.

Frozen G872 proves that a level-diagonal spectral/direct-sum norm is exactly blind to `mu(D)`. Frozen G876 proves that pulling levels into common physical coordinates produces a genuine positive cross-level Gram/covariance theorem target rather than a free operator gain. G991 now identifies the concrete pre-Poisson version of that target as (991.27) on the super-prime-square lcm region.

Classification: **new sharp obstruction + frozen literature-interface comparison**.

---

## T10 — exact logarithmic successor theorem

The coefficient-blind D-Cauchy inequality gives only

\[
\mathcal E_{s,v}
\le
X\sum_D\mathcal K(D,D)
\le
X\sum_DDE_D,
\tag{991.43}
\]

which is precisely the critical energy (991.32). It spends the D-level arithmetic.

Let

\[
\mathcal C_{s,v}^{hard}
:=
\sum_{\substack{D_1\ne D_2\\
[D_1,D_2]>P^2L^C}}
\mu(D_1)\mu(D_2)
\rho_{D_1}\overline{\rho_{D_2}}
\mathcal D(D_1,D_2).
\tag{991.44}
\]

A sufficient theorem for a fixed logarithmic gain A is

\[
\boxed{
|\mathcal C_{s,v}^{hard}|
\ll
X\left(\sum_{D\asymp X}DE_D\right)L^{-2A-C_0},
}
\tag{991.45}
\]

uniformly over the legal polylog `s,v` collar and physical tensor/mask cells, with `C_0` large enough to pay the fixed restoration budget.

Indeed T07--T08 are power-smaller, so (991.45) implies

\[
\mathcal E_{s,v}
\ll
X\sum_DDE_D\,L^{-2A}
\]

and hence by (991.15), using `n_*\ll P/log P`,

\[
\boxed{
|\mathcal T_{s,v}|
\ll
\frac{P\sqrt H}{\log P}
X^{3/2}L^{-A},
}
\tag{991.46}
\]

which is exactly the signed modulus-family improvement required at the G925/G991 normalization.

No frozen or current source-audited theorem proves (991.45).

Classification: **proved sufficient criterion; theorem OPEN**.

---

## T11 — relation to the direct Mobius-reciprocal route

Before squaring, exact additive reciprocity converts the same signed D-sum into a long Mobius reciprocal sum modulo the physical composite modulus `sv p_1p_2`. Frozen G926 shows that this route has generous source length but lacks a current semiprime/general-modulus theorem with the required physical masks and factor-entropy interface.

G991 is not an independent escape from G926. It is the **quadratic restricted-sampling incarnation** of the same missing cross-level arithmetic. Its gain is that it identifies two pieces that no longer need a new theorem:

1. all diagonal levels;
2. all cross-level pairs with lcm at most `P^2L^C`.

The remaining theorem is solely the signed centered covariance on distinct low-gcd levels with lcm beyond the physical prime square.

---

## T12 — diagnostics

`outputs/G991/CHECKER.py` verifies on finite legal unit examples:

1. exact common-lcm pullback of two level phases;
2. complete cross-Parseval equals zero for distinct levels;
3. diagonal complete Parseval has only `(h,p_1)=(h',p_1')` resonances;
4. restricted inverse-prime sampling equals density main plus centered discrepancy;
5. for distinct levels the density main is zero, so the entire sample kernel is discrepancy;
6. a finite large-gcd-pair count is below the elementary divisor-union majorant.

Recorded output:

```text
PAIR (77, 91) full_err=4.842e-14 sample=7.233570 density=0.000000 discrepancy=7.233570 M=1001 reson=0
PAIR (77, 143) full_err=5.171e-14 sample=5.597773 density=0.000000 discrepancy=5.597773 M=1001 reson=0
PAIR (91, 143) full_err=1.206e-13 sample=5.078183 density=0.000000 discrepancy=5.078183 M=1001 reson=0
PAIR (77, 77) full_err=5.684e-14 sample=10.713801 density=12.000000 discrepancy=1.286199 M=77 reson=4
PAIR (91, 91) full_err=0.000e+00 sample=6.162674 density=12.000000 discrepancy=5.837326 M=91 reson=4
PAIR_COUNT squarefree_odd_levels= 32 gcd>=20 exact= 36 union_majorant= 889
G991 EXACT CROSS-LEVEL CHECK PASS
```

The finite computation is diagnostic only. T05--T10 have direct proofs.

---

## T13 — claim ledger

| Claim | G991 status |
|---|---|
| G925 frozen/certified at G991 gate | **NO; writable/no sidecar, provisional only** |
| polylog-v tail localization needed by task | **YES; independently reproved from frozen G795/G867/G868** |
| outer `mu(D)` survives fixed-D Parseval if modulus triangle is not taken | **exact chronology** |
| global p2 Cauchy produces genuine `D1,D2` kernel | **NEW PROVED EXACT REDUCTION** |
| complete cross-Parseval has distinct-level resonances | **NO; NEW exact level orthogonality** |
| all non-diagonal level interaction is centered inverse-prime sampling discrepancy | **NEW PROVED LEMMA** |
| diagonal level energy is critical | **NO; power-smaller by `X^-1` for signed-family strategy** |
| same-level G933 discrepancy must be solved before cross-level route | **NO; diagonal is globally power-small here** |
| `[D1,D2]<=P^2L^C` cross pairs can be deleted | **YES; NEW fixed-power component** |
| hard survivor | **distinct levels, lcm `>P^2L^C`, centered discrepancy only** |
| Korolev--Changa pointwise prime-reciprocal theorem attaches there | **NO; `P<sqrt(lcm)`** |
| level-diagonal spectral norm can use `mu(D)` | **NO; frozen G872 sign-gauge theorem** |
| signed hard covariance estimate (991.45) | **OPEN successor theorem** |
| requested full logarithmic D-family cancellation proved | **NO** |
| M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## T14 — parent-facing conclusion

G991 succeeds in constructing the requested non-diagonal `D_1,D_2` Parseval kernel and sharply localizes where a signed theorem must act, but it does not prove the final logarithmic covariance theorem.

The key new exact fact is that after pulling two physical levels to the common modulus `[D_1,D_2]`, complete cross-Parseval is **strictly level-diagonal**. The unit mask forces every putative distinct-level resonance to imply `D_1=D_2`. Therefore all actual cross-level interaction comes from the centered discrepancy of the inverse-prime sampling set.

For the global signed-D strategy, the diagonal contribution is already power-small relative to the D-Cauchy critical energy, so the per-level G933 matrix problem is not the obstruction here. Cross pairs with `[D_1,D_2]<=P^2L^C` are also power-small by a simple large-gcd incidence count. The unique hard piece is therefore

\[
D_1\ne D_2,\qquad [D_1,D_2]>P^2L^C,
\]

with kernel exactly `D(D_1,D_2)`. On this family the physical second-prime length is below the square root of the common modulus, so the current pointwise reciprocal-prime input used elsewhere in M2 has no literal range.

The minimal successor is (991.45): a signed centered cross-level restricted-Parseval covariance theorem gaining `L^{-2A}` at energy level. Its square root gives precisely the desired `L^{-A}` improvement in the linear signed D-family while retaining the physical `h,p_1,p_2` packet.

No audited theorem proves that covariance.

**M2 remains OPEN. Goldbach remains OPEN.**
