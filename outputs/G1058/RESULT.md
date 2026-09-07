# G1058 RESULT — punctured-frame cross-level centering for the canonical S/R core

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g1058-260901`
Logical session: `s_9bb48dfb2b62cdef379eefe6`

## Verdict

\[
\boxed{
\textbf{NEW EXACT S-BRANCH CENTERING + FIXED-POWER ZERO-MODE DELETION;}
\quad
\textbf{NO S/R CLOSURE.}
}
\]

G1058 attacks only the two canonical Route429 survivors from frozen G998:

- **S:** signed cross-level centered covariance before level positivity;
- **R:** restricted inverse-prime sampling before complete Parseval.

No contemporaneous G1049--G1057 final was frozen at the G1058 evidence gate, so none is used.

The new result is a sharpening of S which also exposes the exact common centered matrix underlying S and R.

For two distinct hard levels `D_1,D_2` in the G991 signed family, put

\[
g=(D_1,D_2),\qquad D_1=ga,\qquad D_2=gb,
\qquad M=[D_1,D_2]=gab.
\]

Pull both fixed-level additive packets to `Z/MZ`. Frozen G991 proves exact complete cross-level orthogonality:

\[
\sum_{x\bmod M}A_{D_1}^{\uparrow}(x)
\overline{A_{D_2}^{\uparrow}(x)}=0
\qquad(D_1\ne D_2).
\tag{1058.1}
\]

Let the actual common physical second-prime sample carry weight

\[
w_{12}(p)=b_{2,D_1}(p)\overline{b_{2,D_2}(p)},
\qquad
W_{12}=\sum_p w_{12}(p),
\]

and let `x_p=\bar p (mod M)`. Because the exact unit masks make every populated `p` a unit modulo both levels, `x_p` is a nonzero residue modulo `M`.

Define the **punctured-frame centered sampler**

\[
\nu_{12}^{\#}(x)
:=
\sum_p w_{12}(p)1_{x=x_p}
-\frac{W_{12}}{M-1}1_{x\ne0}.
\tag{1058.2}
\]

Then

\[
\sum_{x\bmod M}\nu_{12}^{\#}(x)=0,
\]

and the physical cross-level sampling kernel has the exact decomposition

\[
\boxed{
\begin{aligned}
\mathcal K(D_1,D_2)
={}&
\sum_{x\ne0}\nu_{12}^{\#}(x)
 A_{D_1}^{\uparrow}(x)
 \overline{A_{D_2}^{\uparrow}(x)}\\
&-
\frac{W_{12}}{M-1}
 A_{D_1}^{\uparrow}(0)
 \overline{A_{D_2}^{\uparrow}(0)}.
\end{aligned}}
\tag{1058.3}
\]

The second line is an explicit rank-one zero-frequency correction. It is **not** a new analytic obstruction. On one normalized prime-indicator cell,

\[
|W_{12}|\ll \frac P{\log P}L^{O(1)},
\qquad
|A_D^{\uparrow}(0)|\ll
H\frac P{\log P}L^{O(1)}.
\tag{1058.4}
\]

For `D_i\asymp X`, elementary gcd summation gives

\[
\boxed{
\sum_{D_1,D_2\asymp X}\frac1{[D_1,D_2]}
\ll \log X.
}
\tag{1058.5}
\]

Therefore the entire restored rank-one cross-level energy is

\[
\ll
\frac{H^2P^3}{(\log P)^3}L^{O(1)}.
\tag{1058.6}
\]

Frozen G991's coefficient-blind critical cross-level energy is

\[
\mathcal E_{\rm crit}
\asymp
X^3\frac{HP}{\log P}
\tag{1058.7}
\]

up to fixed legal polylogarithmic cell factors. On the maintained polylogarithmic `s,v` collar, `X=Q L^{O(1)}` and `P^2=QH`; hence

\[
\boxed{
\frac{\mathcal E_{\rm rank}}{\mathcal E_{\rm crit}}
\ll
\frac{H^2}{Q^2}L^{O(1)}
=Q^{2\eta-2}L^{O(1)},
\qquad \frac17<\eta<\frac16.
}
\tag{1058.8}
\]

Thus the energy ratio is between `Q^{-12/7+o(1)}` and `Q^{-5/3+o(1)}`. After the one global `p_2` Cauchy of G991, the corresponding linear ratio is only

\[
\boxed{
\frac H Q L^{O(1)}
=Q^{\eta-1}L^{O(1)},
}
\tag{1058.9}
\]

between `Q^{-6/7+o(1)}` and `Q^{-5/6+o(1)}`. Every fixed restoration logarithm is harmless.

Consequently the canonical S survivor may be sharpened from “centered restricted inverse-prime cross-level discrepancy” to the **pure punctured-centered hard covariance**

\[
\boxed{
D_1\ne D_2,\qquad
[D_1,D_2]>P^2L^C,\qquad
\mathcal K^{\#}(D_1,D_2)
:=
\sum_{x\ne0}\nu_{12}^{\#}(x)
A_{D_1}^{\uparrow}(x)
\overline{A_{D_2}^{\uparrow}(x)}.
}
\tag{1058.10}
\]

There is no remaining complete-Parseval main term, no nonzero-frame density term, and no dangerous zero mode. The only live S obstruction is genuine cross-level covariance on the hard super-prime-square lcm family.

G1058 also records an exact frequency-localization lemma. In the G991 common-lcm phase a cross frequency is

\[
k
\equiv
b h\overline{p_1}
-a h'\overline{p_1'}\pmod M.
\tag{1058.11}
\]

Because the inherited masks make the first term a unit modulo `a` and the second a unit modulo `b`, while `(a,b)=(a,g)=(b,g)=1`, one has

\[
\boxed{(k,M)\mid g.}
\tag{1058.12}
\]

Thus any reduction of the reciprocal-prime modulus caused by a numerator gcd can come only from the **shared level gcd** `g`; no hidden common factor can be contributed by the coprime level parts `a,b`. This is a useful guardrail for future pointwise reciprocal-prime attempts, but it does not itself give the missing covariance saving.

On the diagonal `D_1=D_2=D`, the same punctured-frame construction is exactly frozen G989's corrected R decomposition. Hence S and R are diagonal/off-diagonal blocks of one natural centered sampling Gram system. This is a coordinate unification, not a theorem equivalence: a diagonal block estimate does not algebraically control the signed off-diagonal quadratic form, and an off-diagonal estimate does not control a bad diagonal block.

No current frozen theorem closes either centered block. In particular:

- frozen G989/G990 leave the R physical-vector/operator theorem open;
- frozen G994 shows a coefficient-uniform diagonal-scale six-cycle/Schatten-6 estimate would be sufficient for R, but does not prove it;
- frozen G995 shows ordinary same-character positive fourth/sixth moments at diagonal strength do not supply the missing R logarithm;
- frozen G988 gives an almost full scalar Möbius reciprocal logarithm for fixed physical parameters, but restoring those parameters loses a polynomial factor `H`;
- frozen G991 leaves the signed hard off-diagonal covariance open.

G1058 proves one further no-free-combination statement. At power/log scale the two already-known S endpoints are

\[
\text{scalar Korolev-first:}
\quad Q^2H L^{-2+o(1)},
\tag{1058.13}
\]

and

\[
\text{Parseval-first:}
\quad Q^2L^{O(1)}.
\tag{1058.14}
\]

Any argument which merely combines these **numerical endpoint bounds** by a geometric-mean/Hölder/interpolation step with weight `0<\theta\le1` retains a factor

\[
H^\theta L^{O(1)}=Q^{\eta\theta}L^{O(1)},
\tag{1058.15}
\]

which dominates every fixed logarithmic saving. At `\theta=0` one simply returns the critical Parseval bound. Thus the known scalar signed theorem and known positive Parseval theorem cannot be spliced by black-box interpolation; a new joint covariance/vector-valued estimate is genuinely required. This is only a no-go for such black-box endpoint combination, not for a new theorem exploiting their internal arithmetic simultaneously.

The sharp restoration-aware successors after G1058 are therefore:

### S successor — punctured hard cross-level covariance

For a cellwise theorem, prove for some fixed `A` larger than the complete declared restoration exponent

\[
\boxed{
\left|
\sum_{\substack{D_1\ne D_2\\[D_1,D_2]>P^2L^C}}
\mu(D_1)\mu(D_2)
\rho_{D_1}\overline{\rho_{D_2}}
\mathcal K^{\#}(D_1,D_2)
\right|
\ll
\mathcal E_{\rm crit}L^{-2A}.
}
\tag{1058.S}
\]

The square root from the global `p_2` Cauchy then gives `L^{-A}` in the linear signed packet. If the theorem is proved directly for the fully restored nonseparable physical packet, the separate cell-restoration exponent need not be paid again.

### R successor — punctured fixed-level physical-vector restriction

For each hard level, with the exact G989 centered matrix `K_D^{\#}` and actual factorable physical vector `c_D`, prove

\[
\boxed{
|c_D^*K_D^{\#}c_D|
\ll dE_D L^{-2A},
}
\tag{1058.R}
\]

or the corresponding sampled norm estimate, with `A` large enough to survive the declared restoration ledger. The nonzero-frame density term and G989 rank-one correction are already power-small relative to this target. A coefficient-uniform six-cycle theorem of G994 is sufficient but stronger than (1058.R).

Neither (1058.S) nor (1058.R) is proved here.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence gate and chronology

G1058 has no STRICT BLIND whitelist. The following project inputs were checked read-only and SHA-valid before positive use:

```text
352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0  G867
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  G868
4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4  G933
71ee1613382e21f6ed8d342ea3d8e34402b3bea0b084286adc79a6fbed18c537  G988
70012bf79d47e9884c82a76a104b039a2ebe963fc5f77b1c084bb1812aff21a9  G989
65d2bc0322b2183c2f1270d1f8ef530160fb28a55b24a57277213c174505df87  G991
783e936ae429ceeb8bb10c8819b1532579c010d58e9c1391612f436864212a46  G994
9f34fe4618a5d7c56cd799dcb37a4f9f7e8357145f12a0a705e5f3eaffa0452b  G995
7b3629fe37d7ad0a76563761ada3c984edf2a558e96ce7ddea845a529f34e6e7  G997
cac75cb25b500228f6503886922cbafc28f091dd9f37771cf8567312510919c0  G998
```

The contemporaneous G1049--G1057 output directories were checked explicitly. No sibling `RESULT.md` was frozen and hash-valid at the evidence gate; their unfinished artifacts were not used.

`N` is one fixed adversarial sufficiently large even target throughout. G1058 never introduces target averaging.

The chronology is:

1. outer `mu(D)` remains linear through the G991 global `p_2` Cauchy and the cross-level expansion;
2. G1058 performs only exact additive recentering of the already-formed cross-level kernel;
3. the rank-one correction is deleted by a positive fixed-power bound, and no sign used in that deletion is reused;
4. the remaining S target keeps `mu(D_1)mu(D_2)` linear until the new open covariance theorem (1058.S);
5. on R, G1058 starts inside the already-positive sampled moment and does not reconstruct any erased Möbius/kappa/root-number sign.

No physical prime or material variable is counted twice. No pre-Poisson and post-Poisson descendant families are multiplied together.

No new external theorem is used positively in G1058. References to Korolev or 2026 literature are inherited frozen project context only; the new promoted statements are finite-group algebra, elementary gcd/lcm summation, and scale bookkeeping.

---

## 2. Exact proof of the punctured-frame decomposition

For `D_1\ne D_2`, let `A_i^\uparrow` denote the G991 pullback to the common modulus `M`. The physical cross kernel is

\[
\mathcal K(D_1,D_2)
=
\sum_p w_{12}(p)
A_1^\uparrow(x_p)
\overline{A_2^\uparrow(x_p)}.
\tag{1058.16}
\]

Insert the identity, valid for `x\ne0`,

\[
\sum_p w_{12}(p)1_{x=x_p}
=
\frac{W_{12}}{M-1}+\nu_{12}^{\#}(x).
\]

Then

\[
\mathcal K
=
\frac{W_{12}}{M-1}
\sum_{x\ne0}A_1^\uparrow(x)\overline{A_2^\uparrow(x)}
+
\sum_{x\ne0}\nu_{12}^{\#}(x)A_1^\uparrow(x)\overline{A_2^\uparrow(x)}.
\]

By frozen G991, the complete sum over all `x mod M` is zero. Therefore

\[
\sum_{x\ne0}A_1^\uparrow(x)\overline{A_2^\uparrow(x)}
=-A_1^\uparrow(0)\overline{A_2^\uparrow(0)},
\]

which proves (1058.3). No estimate and no distribution hypothesis is used.

**Classification:** NEW exact lemma.

---

## 3. Global rank-one deletion

On one normalized cell, Cauchy and the frozen prime-density norms give

\[
|W_{12}|
\le \|b_{2,D_1}\|_2\|b_{2,D_2}\|_2
\ll \frac P{\log P}L^{O(1)}.
\tag{1058.17}
\]

At zero additive frequency the phase disappears, so

\[
A_D^\uparrow(0)
=\left(\sum_h a_D(h)\right)
\left(\sum_{p_1}b_{1,D}(p_1)\right),
\]

and the bounded normalized physical support gives

\[
|A_D^\uparrow(0)|
\ll H\frac P{\log P}L^{O(1)}.
\tag{1058.18}
\]

Thus a pair contributes at most

\[
\ll
\frac{H^2P^3}{(\log P)^3}
\frac{L^{O(1)}}{[D_1,D_2]}.
\tag{1058.19}
\]

To sum reciprocal lcms, use

\[
\frac1{[m,n]}=\frac{(m,n)}{mn}\ll X^{-2}(m,n)
\qquad(m,n\asymp X).
\]

Also

\[
(m,n)\le\sum_{q\mid m,\ q\mid n}q.
\]

The number of multiples of `q` in a dyadic interval of scale `X` is at most `2X/q`, hence

\[
\sum_{m,n\asymp X}(m,n)
\le
\sum_{q\le2X}q\left(\frac{2X}{q}\right)^2
\ll X^2\log X.
\]

This proves (1058.5) and then (1058.6).

Using `X=Q/(sv)` with `s,v` polylogarithmic and `P^2=QH` gives

\[
\frac{H^2P^3}{X^3HP}
=
\frac{HP^2}{X^3}
=
\frac{H^2}{Q^2}L^{O(1)}.
\]

Since `eta<1/6`, even after every fixed legal logarithmic restoration this is a fixed-power deletion.

**Classification:** NEW proved component theorem.

---

## 4. Cross-frequency gcd localization

Write `D_1=ga`, `D_2=gb`. Squarefreeness and the definition of `g` give

\[
(a,b)=(a,g)=(b,g)=1.
\]

The G991 common-modulus frequency difference has form (1058.11), where each inherited inverse is taken in its own level and then pulled to `M`.

Modulo `a`, the second term vanishes. The first term is a unit modulo `a`: `b` is coprime to `a`, and the exact masks make `h` and `p_1` units modulo `D_1`, hence modulo `a`. Therefore `(k,a)=1`. Similarly `(k,b)=1`. Since `M=gab`, every common divisor of `k` and `M` is supported on `g`, proving (1058.12).

If one reduces a reciprocal-prime phase by `delta=(k,M)`, the reduced modulus is `M/delta` with `delta|g`. Thus a future pointwise theorem cannot claim an unrecorded modulus collapse through the coprime level parts.

**Classification:** NEW exact lemma; no logarithmic saving by itself.

---

## 5. Unified centered block picture and why two branches remain

For `D_1=D_2=D`, the punctured additive frame gives frozen G989:

\[
\mathcal M_D
=
\frac{n_D}{D-1}(DE_D-|A_D(0)|^2)
+
\mathcal K_D^{\#}.
\tag{1058.20}
\]

For `D_1\ne D_2`, G1058 gives

\[
\mathcal K(D_1,D_2)
=
-\frac{W_{12}}{M-1}A_{D_1}(0)\overline{A_{D_2}(0)}
+
\mathcal K_{12}^{\#}.
\tag{1058.21}
\]

The diagonal density/rank terms are power-small at the R theorem target; the off-diagonal rank term is power-small by Section 3. Therefore both canonical branches can be expressed using centered punctured sampling blocks:

- R asks for a strong bound on the **diagonal physical-vector block** `K_D^{#}`;
- S asks for cancellation in the **signed off-diagonal aggregate** `K_{12}^{#}`.

This does not collapse S and R into one proven theorem. Abstractly, diagonal and off-diagonal blocks are independent: a block matrix may have zero off-diagonal part and arbitrarily large diagonal, or zero diagonal and arbitrarily large off-diagonal part. Arithmetic may relate them only through a genuinely new theorem; exact recentering alone does not.

This explains why G998's two-branch classification survives the stronger common-space normalization.

---

## 6. Endpoint-combination no-go

Frozen G988 shows that, if one freezes all physical variables so that the reciprocal modulus is scalar, the signed conductor sum gains essentially one logarithm. Restoring the physical variables absolutely yields, after the macroscopic Route125 factor,

\[
Q^2H L^{-2+o(1)}.
\]

Frozen G868/G991 recover the missing material power `H` through a positive Parseval/Cauchy mechanism but sit at critical scale `Q^2L^{O(1)}` and erase the level sign if positivity is taken first.

Suppose an attempted proof does not create a new joint arithmetic estimate but merely combines these two established numerical bounds by a geometric mean with parameter `theta`. Relative to `Q^2` it is bounded only by

\[
H^\theta L^{O(1)}.
\]

For every fixed `theta>0`, `H^theta=Q^{eta theta}` exceeds every fixed power of `log N`; for `theta=0` there is no signed gain. Hence black-box interpolation cannot turn the two existing endpoints into a logarithmic M2 deletion.

The point is not that interpolation theorems are forbidden. The point is that **the missing theorem must improve a joint norm**, not simply average the known scalar and positive bounds.

**Classification:** NEW exact scale no-go for endpoint-only combination.

---

## 7. Restoration ledger and weakest sufficient successors

Let `C_rest` denote the complete fixed exponent needed after a cellwise theorem for tensor/Mellin/endpoint/cell restoration, after avoiding all pre-/post-Poisson double counting.

### 7.1 S

An energy theorem saving `L^{-2A}` with

\[
A>C_{rest}+\delta
\]

for a desired final `L^{-delta}` is sufficient, because G991 takes one square root after the global `p_2` Cauchy. G1058 shows that theorem only needs to see the punctured-centered hard family (1058.10). The zero mode has already been deleted by a fixed power.

If instead the theorem is formulated directly for the original fully restored nonseparable signed physical packet, no additional `L^{C_rest}` should be multiplied afterwards; any stated final negative logarithm is then judged at that direct normalization.

### 7.2 R

Inside the positive sampled moment, a direct actual-vector estimate of the form (1058.R) is the weakest natural target. A coefficient-uniform operator theorem is stronger. Frozen G994's six-cycle theorem is stronger still but enjoys fixed-power room, so any fixed polylog loss in that theorem would be harmless.

A same-character diagonal positive moment is not an interchangeable substitute: frozen G995 proves that diagonal-strength fourth/sixth marginal moments reproduce only the already-spent one prime-density logarithm.

No logarithm may be counted both as a physical prime density and again as a moment/TT* copy of the same prime family.

---

## 8. Diagnostics

`outputs/G1058/CHECKER.py` verifies:

1. the rank correction energy ratio exponent `2 eta-2`, namely `-12/7` to `-5/3`;
2. the corresponding linear exponent `eta-1`, namely `-6/7` to `-5/6`;
3. a finite distinct-level common-lcm example with exact complete cross-Parseval zero;
4. the punctured-frame decomposition (1058.3) to floating-point precision;
5. the gcd localization `(k,M)|g` on the finite model;
6. a dyadic reciprocal-lcm `O(log X)` sanity check.

The recorded run must end with

```text
G1058_CHECKER_PASS
```

Diagnostics are not proofs; Sections 2--4 contain the symbolic proofs.

---

## 9. Claim ledger

| Claim | G1058 status |
|---|---|
| G998 leaves exactly canonical S/R branches | frozen/hash-valid input |
| G991 complete cross-Parseval is zero for `D_1!=D_2` | frozen/hash-valid input |
| G989 nonzero-frame centering on diagonal R | frozen/hash-valid input |
| exact off-diagonal punctured-frame identity (1058.3) | **NEW PROVED LEMMA** |
| reciprocal-lcm sum `sum 1/[D1,D2] << log X` | **NEW elementary proof** |
| off-diagonal zero-mode/rank term is fixed-power negligible after full fixed-log restoration | **NEW PROVED COMPONENT DELETION** |
| hard S survivor can be restricted to pure punctured-centered covariance | **NEW PROVED REDUCTION** |
| cross frequency satisfies `(k,[D1,D2]) | (D1,D2)` | **NEW PROVED LEMMA** |
| numerator gcd can secretly collapse coprime level factors | **NO** |
| S and R admit one centered block coordinate system | **YES / exact coordinate bridge** |
| this coordinate bridge proves S from R or R from S | **NO** |
| scalar Korolev + Parseval endpoint interpolation closes S | **NO / proved endpoint-scale no-go** |
| G994 six-cycle theorem itself is proved | **NO / OPEN** |
| punctured R physical-vector theorem (1058.R) | **OPEN** |
| punctured signed S theorem (1058.S) | **OPEN** |
| M2 closed | **NO** |
| binary Goldbach | **OPEN** |

---

## Parent-facing reusable statement

> **G1058 wildcard result.** The Route429 S branch admits one further exact normalization. For every distinct hard pair `D_1,D_2`, pull the two additive packets to `M=[D_1,D_2]`. G991 gives zero complete cross-Parseval mass. Center the actual inverse-prime sample against the uniform measure on the `M-1` nonzero additive residues. The cross kernel is then exactly a punctured-centered covariance plus the explicit rank-one correction `-W_{12}A_{D_1}(0)overline{A_{D_2}(0)}/(M-1)`. Summing `1/[D_1,D_2]` over a dyadic level box costs only `O(log X)`, so the entire rank correction is smaller than the G991 critical energy by `H^2/Q^2*L^{O(1)}=Q^{2eta-2+o(1)}`; after the global p2 Cauchy its linear effect is `H/Q=Q^{eta-1+o(1)}`. Hence it is arbitrary-fixed-log negligible. The live S theorem may therefore be stated solely for the pure punctured-centered hard covariance on `D_1!=D_2`, `[D_1,D_2]>P^2L^C`. Moreover every cross frequency `k=b h p_1^{-1}-a h' p_1'^{-1}` satisfies `(k,M)|(D_1,D_2)`, so numerator gcd reduction can occur only through the shared level gcd. On the diagonal, the same punctured-frame construction is exactly G989's R matrix, giving a common block coordinate system: R is the diagonal physical-vector restriction problem and S the signed off-diagonal covariance problem. The bridge does not imply either theorem from the other. Finally, merely interpolating the known scalar Korolev-first bound `Q^2 H L^{-2+o(1)}` with the critical Parseval-first bound leaves `H^theta` for every positive interpolation weight and cannot close M2. A genuinely joint centered covariance/restriction theorem, with enough log saving to pay the full restoration ledger, remains necessary. M2 and Goldbach remain open.
