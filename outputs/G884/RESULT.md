# G884 RESULT — aggregate C4 swapped-target two-Möbius attack

Date: 2026-09-01
Durable child: `goldbach-g884-260901`
Logical session: `s_c9dcca19d3db8b022d795c52`

## Executive verdict

\[
\boxed{\textbf{NEW AGGREGATE COMMON-QUOTIENT KERNEL + DETERMINANT-SLICE NORMALIZATION BARRIER; NO FIXED-LOG H4 CLOSURE.}}
\]

G884 attacks the exact C4 swapped-target representation from frozen G836 **across the full physical outer family**, keeping the Goldbach target fixed and allowing cancellation in the internal coefficient variables before any final absolute value.

The attempt does not produce a fixed negative logarithm. It does, however, sharpen why the most obvious aggregate completions fail and what a genuinely sufficient aggregate theorem must look like.

Frozen G836 gives, on the cleaned C4 support,

\[
\alpha=kg,\qquad \beta=ah,\qquad (\alpha,\beta)=1,
\]

\[
\boxed{\alpha pA+\beta qC=c_2,\qquad \alpha qB+\beta pD=c_2,}
\tag{884.1}
\]

with

\[
\mu(E)\mu(E')\mu(n)\mu(n')
=\mu(A)\mu(C)\mu(B)\mu(D).
\tag{884.2}
\]

The C4 residue parameters satisfy

\[
s=\sigma_{p,q}+pq(u-t),
\qquad
z=\zeta_{p,q}+\alpha\beta pq(t+u).
\tag{884.3}
\]

The first new G884 fact is that **common outer-factor completion is not Möbius annihilation**. Fix `a,h,g,p,q,C,D` and define, whenever the displayed quotients are integral,

\[
R_1:=\frac{c_2-ahqC}{gp},
\qquad
R_2:=\frac{c_2-ahpD}{gq}.
\tag{884.4}
\]

Then the two target equations force

\[
kA=R_1,\qquad kB=R_2.
\tag{884.5}
\]

If one makes the maximally favorable artificial completion over **all common** `k`, the two surviving Möbius signs on that side give the exact pair-divisor kernel

\[
\boxed{
\mathfrak K(R_1,R_2)
:=
\sum_{k\mid(R_1,R_2)}
\mu(R_1/k)\mu(R_2/k).
}
\tag{884.6}
\]

This is not the product of two independent identities
`sum_{A|R_1} mu(A)` and `sum_{B|R_2} mu(B)`: the physical `k` is common to both endpoints.

The kernel is multiplicative in the pair. If

\[
r=v_\ell(R_1),\qquad s=v_\ell(R_2),
\]

then its local factor is

\[
\boxed{
\mathfrak K_\ell(r,s)=
\begin{cases}
1,&r=s=0,\\
2,&r=s\ge1,\\
-1,&|r-s|=1,\\
0,&|r-s|\ge2.
\end{cases}}
\tag{884.7}
\]

Consequently

\[
\boxed{\mathfrak K(R,R)=2^{\omega(R)}>0.}
\tag{884.8}
\]

Thus complete common-`k` summation can **reinforce** diagonal common-quotient layers rather than cancel them. If the actual endpoint source weight contributes the same `log k` on both copies, the corresponding diagonal completion contains

\[
\sum_{k\mid R}\mu(R/k)^2(\log k)^2\ge0,
\tag{884.9}
\]

again with no annihilation.

The same phenomenon occurs on the other side. Fix `k,g,h,p,q,A,B` and define

\[
S_1:=\frac{c_2-kgpA}{hq},
\qquad
S_2:=\frac{c_2-kgqB}{hp}.
\tag{884.10}
\]

Then

\[
aC=S_1,\qquad aD=S_2,
\]

and complete common-`a` summation of the two residual Möbius signs is exactly

\[
\mathfrak K(S_1,S_2).
\tag{884.11}
\]

So neither the `alpha` side nor the `beta` side can be legally replaced by two independent one-end Möbius inversions. The common outer factor is precisely what couples the two swapped representations.

This also clarifies G836's one-end divisor recombination guardrail. Completing one endpoint in isolation can return an `epsilon` or `Lambda` convolution, but that operation is **not** the physical two-end completion because the second endpoint must use the same `k` (or the same `a`).

The second new G884 fact is that the light-cone determinant is not a sparse positive selector. From (884.3), on a target-line box with `J` allowed values of each of `t,u`, for any threshold `H_s>=0`,

\[
\#\{(t,u):|s|\le H_s\}
\le
J\left(\frac{2H_s}{pq}+3\right).
\tag{884.12}
\]

Hence whenever `H_s=o(pqJ)`, the complement has

\[
J^2-o(J^2)
\]

pairs. This is the exact counting reason that the already-certified deletion of the logarithmically thin small-determinant band leaves a **dense** macroscopic-determinant family. Large `|s|` is not itself a source of a negative logarithm.

The third new fact is a normalization barrier for importing random/almost-all coefficient theorems into the aggregate C4 family. Suppose an ambient coefficient theorem gives

\[
\sum_{\theta\in\mathcal C}|T_\theta|^2
\ll
M X^2L^{-A},
\qquad M=|\mathcal C|.
\tag{884.13}
\]

For a physical coefficient subset `P subset C` with unit-bounded weights, Cauchy gives only

\[
\left|\sum_{\theta\in\mathcal P}w_\theta T_\theta\right|
\le
|\mathcal P|^{1/2}M^{1/2}X L^{-A/2}.
\tag{884.14}
\]

Relative to the natural physical trivial scale `|P|X`, the price is

\[
\boxed{
\left(\frac{M}{|\mathcal P|}\right)^{1/2}L^{-A/2}.
}
\tag{884.15}
\]

Therefore an ambient `D`-dimensional coefficient mean square restricted to a codimension-`r` physical set of size at most `H^{D-r+o(1)}` loses

\[
\boxed{H^{r/2-o(1)}}
\tag{884.16}
\]

before its logarithmic saving can be used. On any polynomial coefficient scale `H=N^{\kappa+o(1)}`, no fixed power of `log N` absorbs this loss.

This applies directly to the determinant geometry. Two affine forms

\[
L_1(j)=b_1-a_1j,
\qquad
L_2(j)=b_2-a_2j
\]

coming from the fixed-target H4 reversal obey a determinant condition of the shape

\[
\boxed{a_2b_1-a_1b_2=c_2r.}
\tag{884.17}
\]

Inside a coefficient box of side `H`, fixing three coefficients determines the fourth, so one fixed determinant slice has at most `O(H^3)` integer coefficient quadruples inside an ambient `O(H^4)` box. Even an ideal ambient four-coefficient second moment would therefore lose at least `H^{1/2}` when restricted by Cauchy to the physical determinant slice.

The same issue already appears in the preserved primary source of Diao's random-binary-form theorem. Its Theorem `thm-Chowla` averages over a combinatorial coefficient cube of dimension at least two, and its proof establishes an ambient two-free-coefficient second moment. G884 does **not** use that theorem positively: apart from the different homogeneous binary-form geometry, restricting such a coefficient average to a one-long-direction or fixed-determinant physical slice incurs exactly the loss (884.15)--(884.16). An almost-all coefficient theorem is therefore not a substitute for a theorem normalized by the actual physical coefficient measure.

There is also no automatic `p<->q` sign cancellation. Frozen G836 already shows that every `g,h,p,q` Möbius sign occurs twice and squares out in (884.2), and a populated diagonal `p=q` layer has no universal antisymmetric law. The small `p,q` ranges can be restored at fixed-log cost, but their Möbius factors themselves are not an unused sign budget.

Therefore the G884 aggregate attack reaches a sharper negative conclusion:

> The remaining difficulty is **not** that one must prove pointwise Chowla on every target line. Aggregate cancellation is still a legitimate weaker target. But an ambient coefficient average is too coarse, and complete `alpha/beta` divisor completion has the wrong main kernel. What is needed is a cancellation theorem **directly on the fixed-target determinant/C4 physical measure**, with the common `k,a` couplings, one-count chronology and physical Fourier/localizer kernel retained.

A suitable successor can be stated as a physical determinant-slice restriction theorem. Let `P_C4(c_2;d,e)` be the exact cleaned coefficient/endpoint measure arising from the G836 C4 packet after the already-certified `g,h,p,q` and small-determinant deletions. A sufficient estimate is that for some fixed `delta>0`,

\[
\boxed{
\sum_{\omega\in\Omega_{C4}(d,e)}
\sum_{p,q,t,u}
F_{\omega;p,q}(t)F_{\omega;q,p}(u)
\mathcal K^{\rm phys}_{\omega;p,q}(t,u)
\ll
\frac{Y^2}{d^2eK}L^{-\delta},
}
\tag{884.18}
\]

**proved directly against the physical measure**, or by a second-moment/restriction theorem whose normalization is proportional to the physical mass rather than to a larger ambient coefficient box.

Equivalently, a useful intermediate theorem would control the ratio-localized common-quotient kernels obtained from (884.6) and (884.11) after subtracting any explicitly identified physical main term, uniformly on the fixed determinant slice. G884 does not prove such a theorem.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Starting packet and dependency chronology

G884 uses frozen/hash-valid G836 as its direct structural input. G836 itself is based on frozen G647/G685/G729 and related hostile-certified H4 anatomy.

At the G884 dependency gate:

- `G824` had subsequently become read-only and hash-valid; it was therefore eligible under the task's chronology rule, but G884 did not need it positively;
- `G830` still had no `RESULT.sha256` and was not read-only, so it remained unfinished and was **not** used positively.

No external theorem is used positively to prove a saving in G884.

The fixed adversarial even target is retained throughout. No average over the Goldbach target is introduced.

---

## 2. Exact common-quotient Möbius kernel

Starting from (884.5), a common `k` must divide both `R_1,R_2`. Conversely every common divisor `k` determines

\[
A=R_1/k,\qquad B=R_2/k.
\]

Therefore the completed sign is exactly (884.6).

To compute its Euler factor, let

\[
a=v_\ell(R_1),\qquad b=v_\ell(R_2).
\]

Then

\[
\mathfrak K_\ell(a,b)
=
\sum_{j=0}^{\min(a,b)}
\mu(\ell^{a-j})\mu(\ell^{b-j}).
\tag{884.19}
\]

Because `mu(ell^m)=0` for `m>=2`, a summand is nonzero only when both `a-j` and `b-j` lie in `{0,1}`.

- If `a=b=0`, the factor is `1`.
- If `a=b>=1`, the two choices `j=a` and `j=a-1` each contribute `1`, giving `2`.
- If `|a-b|=1`, exactly one choice survives and contributes `-1`.
- If `|a-b|>=2`, no choice survives.

This proves (884.7), hence (884.8).

**Classification:** `proved_lemma / new G884 aggregate completion law`.

---

## 3. Why independent endpoint completion is illegal

For one equation alone, a complete factorization sum can use standard identities such as

\[
\sum_{d\mid n}\mu(d)=\mathbf 1_{n=1},
\qquad
\sum_{d\mid n}\mu(d)\log(n/d)=\Lambda(n).
\]

But in the paired C4 packet the quotient variable `k` is the **same variable** in both equations. Replacing

\[
kA=R_1,\qquad kB=R_2
\]

by two independent divisor sums changes the physical one-count. The correct completion is (884.6), not a product of two one-variable convolutions.

The same warning applies to the common `a` in (884.10)--(884.11).

This is an exact chronology/one-count issue, not merely an estimate loss.

**Classification:** `proved structural guardrail`.

---

## 4. Light-cone determinant density

Fix an interval of `J` consecutive legal `t` values and `J` consecutive legal `u` values. Since

\[
s=\sigma+pq(u-t),
\]

for a fixed `t` the condition `|s|<=H_s` restricts `u` to an interval of length at most

\[
2H_s/(pq)+2.
\]

Summing over `t` proves (884.12).

Thus a condition requiring `|s|` to be macroscopic removes only a thin diagonal strip from the `t,u` square. This independently confirms that the G685 small-determinant deletion is a cleanup step, not the missing arithmetic cancellation.

**Classification:** `proved_lemma / positive-count no-go`.

---

## 5. Ambient coefficient averages and the codimension loss

Equation (884.14) is simply Cauchy--Schwarz followed by (884.13). It is useful because it quantifies a common misuse of random-form theorems.

If an ambient theorem averages over `H^D` coefficient choices but the physical family occupies only `H^{D-r+o(1)}` of them, then

\[
\sqrt{M/|\mathcal P|}=H^{r/2-o(1)}.
\]

A source saving `L^{-A}` with fixed `A` cannot beat a fixed positive power of `N`.

This does **not** say coefficient averaging is useless. It says the average must be proved either

1. directly on the determinant/physical slice, or
2. with a restriction inequality strong enough to replace ambient mass `M` by the effective physical mass.

That is exactly the weaker aggregate theorem G884 was asked to search for.

**Classification:** `proved normalization lemma`; no impossibility theorem for all future coefficient methods.

---

## 6. Primary-source comparison: Diao random binary forms

Directly inspected preserved primary source:

Yujiao Diao, *Liouville function, von Mangoldt function and norm forms at random binary forms*, arXiv:2506.18065.

The preserved source states Theorem `thm-Chowla`: for a combinatorial coefficient cube of side `H` and dimension at least two, all but a logarithmically small fraction of degree-`d` binary forms have logarithmic Liouville cancellation on a dense two-variable box. In the proof, equation `g=0-2` gives an ambient second moment over two free coefficients.

G884 uses this only as a **comparison**. There are two independent mismatches:

1. G836's C4 sign is a product of four affine one-variable factors in separate `t,u` coordinates with a fixed target/intercepts and an arbitrary physical cross-kernel, not a naked homogeneous binary form sum;
2. even granting an embedding into a suitable ambient coefficient family, the fixed determinant/physical coefficient slice loses a half-power per missing coefficient dimension by (884.15)--(884.16).

Hence Diao's theorem does not close G884.

G731/G164 remain the inherited literature comparisons for other current Chowla/correlation inputs; G884 promotes no new external theorem.

---

## 7. Diagnostic checker

`outputs/G884/checker.py` is stdlib-only and verifies:

- the exact Euler product formula (884.7) for all pairs `R_1,R_2<=240`;
- the diagonal identity `K(R,R)=2^{omega(R)}` for `R<1000`;
- nonnegativity of the diagonal `log^2 k` common-quotient completion;
- the light-cone small-difference counting bound;
- the codimension-one Cauchy loss `H^{1/2}`.

Final diagnostic output before freeze:

```text
PASS pair-kernel Euler formula up to 240x240
PASS diagonal K(R,R)=2^omega(R) up to 999
PASS diagonal log^2-weighted completion is nonnegative
PASS light-cone small-difference counting bound
PASS codimension-one Cauchy loss = H^(1/2)
ALL_G884_DIAGNOSTIC_CHECKS_PASSED
```

Finite checks are diagnostic only; Sections 2--5 contain direct proofs.

---

## 8. Claim classification

| Claim | G884 status |
|---|---|
| G836 C4 swapped-target/light-cone representation | **frozen input** |
| common-`k` completion is pair kernel (884.6) | **proved_lemma / new** |
| Euler factors (884.7) | **proved_lemma / new** |
| diagonal common-quotient completion equals `2^{omega(R)}` | **proved_lemma / new** |
| common-`a` completion has the same kernel | **proved_lemma / new** |
| completing the two endpoints independently is legal | **NO; violates common-variable one-count** |
| macroscopic determinant restriction is positively sparse | **NO; dense complement by (884.12)** |
| ambient coefficient second moment restricts to physical slice at no cost | **NO; codimension half-power loss** |
| Diao random-binary-form theorem closes C4 aggregate | **NO ATTACH / comparison only** |
| `p<->q` supplies a universal Möbius antisymmetry | **NO** |
| physical determinant-slice aggregate estimate (884.18) | **OPEN / sharpened successor** |
| fixed negative logarithmic H4 saving | **NOT PROVED** |
| binary Goldbach | **OPEN** |

---

## 9. Provenance

Directly read/hash-checked inputs:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
99e89f116b6f97f6980523b799775f60a68c9f0541a6d8d0171f2a806c27dbb3  tasks/G884.md
584933a5d4bffcf3143151f40d6cc53a30b77f2a960fcdd92b5d9338c6764e61  outputs/G836/RESULT.md
0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b  outputs/G647/RESULT.md
60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966  outputs/G672/RESULT.md
b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963  outputs/G685/RESULT.md
61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370  outputs/G729/RESULT.md
1819d293b4e2eb86446c01cceb36429a42fc124daee7a5e60b3ac717c7d8d006  outputs/G731/RESULT.md
48ab1c7801a7caa15163e9402d5e3c1a96621b7551fb22ac5c8e11459eff251b  outputs/G834/RESULT.md
04a455c542e9e415219b27964c6b73ac3b330954e3f6b922baaecc926918ea7b  outputs/G164/RESULT.md
03365bd01b3d3d69af4b74355e1547f829637bd9e38f5f61d450d3b4c68d9089  outputs/G731/sources/2506.18065/Rational_Hasse.tex
```

No Lean/lake command was used. No push was performed. All writes are confined to `outputs/G884`.

## Parent-facing conclusion

G884 does not close G836's swapped-target theorem, but it rules out two tempting aggregate shortcuts more sharply than a generic “fixed-target Chowla is open” statement.

First, `alpha=kg` and `beta=ah` cannot be completed endpoint-by-endpoint. The physical common `k` and common `a` create the explicit pair Möbius kernel

\[
\mathfrak K(R,S)=\sum_{d|(R,S)}\mu(R/d)\mu(S/d),
\]

whose diagonal is `2^{omega(R)}`. Full outer-factor completion therefore has a genuine common-divisor main structure rather than automatic cancellation.

Second, the light-cone determinant makes the family a fixed determinant slice, but that slice is dense in the physical `t,u` variables and sparse only relative to a larger ambient coefficient box. Restricting an ambient random/coefficient second moment to it costs a polynomial half-power per codimension, which destroys a fixed logarithmic gain on polynomial coefficient cells.

So the correct next analytic target is a **fixed-target determinant-slice restriction/cancellation theorem normalized by the physical C4 measure itself**, not pointwise Chowla on every line and not an almost-all theorem in an ambient coefficient cube.

\[
\boxed{\textbf{No H4 closure. Goldbach remains OPEN.}}
\]
