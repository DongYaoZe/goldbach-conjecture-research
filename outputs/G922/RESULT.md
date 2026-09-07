# G922 RESULT - unsplit A0+A1+Stage-B constant-gauge cancellation

Date: 2026-09-01
Durable child: `goldbach-g922-260901`
Logical session: `s_d28ca6e52f3b8860089dc02f`

## Executive verdict

\[
\boxed{\textbf{NO FORCED ALGEBRAIC / LOCAL-DENSITY CANCELLATION OF A0.}}
\]

G922 keeps G820's constant gauge and asks whether the exact Stage-A constant scalar A0, the centered Stage-A term A1, and the Stage-B discrepancy can cancel more strongly when recombined before final positivity.

The answer is structurally sharp:

1. There is an exact **gauge-transposition identity** which can move any chosen fraction of A0 between Stage A and Stage B, but this creates no new cancellation.
2. The most useful transposed gauge absorbs all of A0 into Stage B. The new remainder is
   \[
   \boxed{
   \mathcal C_c:=\mathcal A_{0,c}+\mathcal B_c
   =\sum_{\omega:c_\omega=c}W_\omega
   \Bigl(\mathcal I_\omega-
   [1+\mathfrak S_{E,\omega}-\mathfrak A_E(c)]
   \mathcal V_{E,\omega}\Bigr).
   }
   \tag{922.1}
   \]
   Then
   \[
   \boxed{\mathcal U_c=\mathcal A_{1,c}+\mathcal C_c.}
   \tag{922.2}
   \]
3. However the correct local-density main for the prime incidence is still `\mathfrak S_E\mathcal V_E`. Relative to the transposed model in (922.1), the omitted major/local-density main is exactly
   \[
   \boxed{
   [\mathfrak S_E-(1+\mathfrak S_E-\mathfrak A_E(c))]\mathcal V_E
   =(\mathfrak A_E(c)-1)\mathcal V_E.
   }
   \tag{922.3}
   \]
   After multiplication by the physical coefficient and summation this is precisely A0.
4. Therefore no exact Euler/CRT/local-density identity makes A0 disappear. A proof that `\mathcal C_c` is small without separately proving A0 would have to establish a genuinely new fixed-target signed correlation
   \[
   \mathcal B_c=-\mathcal A_{0,c}+\text{small},
   \tag{922.4}
   \]
   between the prime-distribution discrepancy and the physical Poisson/material coefficient. This is not a standard local-density cancellation and is not implied by centering.
5. G725's older centering-gauge invariance is thus strengthened into a one-parameter exact transposition theorem: the proposed A0/Stage-B cancellation is literally a change of bookkeeping unless a new analytic theorem proves (922.4).

A finite exact local-density countermodel rules out any coefficient-uniform algebraic identity forcing A0+A1+StageB to be small: take a model with `\mathcal I=\mathfrak S_E\mathcal V_E` and with the local multiplier equal to its constant projection. Then A1=0 and Stage B=0 while A0, and hence the unsplit covariance, is nonzero whenever `\mathfrak A_E(c)\ne1`.

The newest evidence makes the remaining interface narrower but does not alter this conclusion. Frozen G865 claims a fixed-power saving for A1. A later hostile G915 result currently lacks `RESULT.sha256`, so G922 treats it only as provisional evidence; it finds one false exact cutoff-factorization sentence in G865 but supplies a repair preserving the same `H^{-1/20}` saving. G922 does not need that repair as a premise for its exact no-go theorem. On Stage B, frozen G861 discharges the old moving-discrete-family type blocker and frozen G863 supplies a BV minor-arc theorem, but G814's main-functional compatibility remains binding and G920/G921 have no final `RESULT.md` at the G922 closeout gate. Therefore G922 does not assume Stage B is closed.

The sharp successor target is consequently the signed transposed remainder (922.1), before positivity. It is logically weaker than proving A0 and Stage B separately while Stage B remains open. But it is **not** a local-density shortcut: under any correct Stage-B asymptotic with main `\mathfrak S_E\mathcal V_E`, (922.1) has A0 as its major main. If Stage B is later proved small, then bounding the unsplit packet becomes equivalent, at the target scale, to bounding A0 itself.

\[
\boxed{\textbf{A0 remains OPEN. U1 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Fixed-target packet and notation

Fix one sufficiently large adversarial even target `N` and one compact strict prime-residual U1 equality cell. No target averaging is used.

For one bounded nonzero quotient `c`, let

- `W_\omega` be the exact physical signed/complex coefficient before positivity, retaining the legal material, one-count, gcd, target, Möbius/kappa/root-number chronology;
- `\mathcal I_\omega` be the exact affine prime-pair incidence;
- `\mathcal V_{E,\omega}` be the matching conditioned uniform/Archimedean principal model;
- `\mathfrak S_{E,\omega}` be the corresponding conditioned affine singular series;
- `\mathfrak A_E(c)` be G820's constant primitive-material projection of `\mathfrak S_E` on the fixed `c` fibre.

Put
\[
\kappa_E(c):=\mathfrak A_E(c)-1,
\qquad
\mathfrak S_{E,\omega}^{\circ}:=
\mathfrak S_{E,\omega}-\mathfrak A_E(c).
\tag{922.5}
\]
Then define
\[
X_c:=\sum_{\omega:c}W_\omega\mathcal V_{E,\omega},
\tag{922.6}
\]
\[
\mathcal A_{0,c}:=\kappa_E(c)X_c,
\tag{922.7}
\]
\[
\mathcal A_{1,c}:=
\sum_{\omega:c}W_\omega
\mathfrak S_{E,\omega}^{\circ}\mathcal V_{E,\omega},
\tag{922.8}
\]
\[
\mathcal B_c:=
\sum_{\omega:c}W_\omega
(\mathcal I_\omega-\mathfrak S_{E,\omega}\mathcal V_{E,\omega}),
\tag{922.9}
\]
and the exact principal-centered unsplit packet
\[
\mathcal U_c:=
\sum_{\omega:c}W_\omega
(\mathcal I_\omega-\mathcal V_{E,\omega}).
\tag{922.10}
\]
G820/G725 give the exact identity
\[
\boxed{
\mathcal U_c=\mathcal A_{0,c}+\mathcal A_{1,c}+\mathcal B_c.
}
\tag{922.11}
\]
No estimate is used in (922.11).

---

## 2. New exact gauge-transposition lemma

G725 proved that for any inserted multiplier `M_\omega`,
\[
\mathcal I-\mathcal V
=(M-1)\mathcal V+(\mathcal I-M\mathcal V).
\]
G922 specializes this freedom to the constant mode itself.

For any scalar parameter `t`, define on a fixed `c` fibre
\[
\boxed{
M_{t,\omega}:=
\mathfrak S_{E,\omega}-t\kappa_E(c).
}
\tag{922.12}
\]
Let
\[
\mathcal A_c[t]
:=\sum_{\omega:c}W_\omega(M_{t,\omega}-1)\mathcal V_{E,\omega},
\]
\[
\mathcal B_c[t]
:=\sum_{\omega:c}W_\omega
(\mathcal I_\omega-M_{t,\omega}\mathcal V_{E,\omega}).
\]
Since
\[
M_t-1
=(\mathfrak S_E-\mathfrak A_E(c))+(1-t)(\mathfrak A_E(c)-1),
\]
one gets exactly
\[
\boxed{
\mathcal A_c[t]
=\mathcal A_{1,c}+(1-t)\mathcal A_{0,c},
}
\tag{922.13}
\]
and
\[
\boxed{
\mathcal B_c[t]
=\mathcal B_c+t\mathcal A_{0,c}.
}
\tag{922.14}
\]
Therefore
\[
\boxed{
\mathcal A_c[t]+\mathcal B_c[t]=\mathcal U_c
\quad\text{for every }t.
}
\tag{922.15}
\]

This is the **constant-mode gauge-transposition lemma**.

Two special gauges matter.

### G820 constant gauge

Taking `M=\mathfrak A_E(c)` gives
\[
\mathcal U_c=\mathcal A_{0,c}+(\mathcal A_{1,c}+\mathcal B_c),
\]
which is G820's constant-gauge split.

### A0-absorbed gauge

Taking `t=1` in (922.12) gives
\[
\boxed{
M^*_{\omega}
=\mathfrak S_{E,\omega}-\kappa_E(c)
=1+\mathfrak S_{E,\omega}^{\circ}.
}
\tag{922.16}
\]
Then
\[
\boxed{\mathcal A_c[1]=\mathcal A_{1,c},}
\tag{922.17}
\]
\[
\boxed{
\mathcal B_c[1]=\mathcal B_c+\mathcal A_{0,c}=\mathcal C_c.
}
\tag{922.18}
\]
Hence (922.2).

The exact meaning of “A0 cancels with Stage B” is therefore transparent: it means one is trying to prove smallness of the Stage-B remainder in the gauge `M^*=1+\mathfrak S_E^\circ`. Algebra has merely moved A0 into that remainder.

**Classification:** new proved exact algebra.

---

## 3. Local-density main of the absorbed remainder

The singular-series model is not arbitrary. The local root calculation fixes the correct arithmetic main for the prime incidence as
\[
\mathfrak S_E\mathcal V_E.
\]
Compare this with the absorbed gauge (922.16). Exactly
\[
\begin{aligned}
\mathfrak S_E-M^*
&=\mathfrak S_E-[1+\mathfrak S_E-\mathfrak A_E(c)]\\
&=\mathfrak A_E(c)-1\\
&=\kappa_E(c).
\end{aligned}
\tag{922.19}
\]
Therefore if a correct Stage-B major-arc theorem is applied to the exact incidence, the major contribution of `\mathcal C_c` is
\[
\boxed{
\kappa_E(c)
\sum_{\omega:c}W_\omega\mathcal V_{E,\omega}
=\mathcal A_{0,c}.
}
\tag{922.20}
\]

Thus standard local-density analysis does not cancel A0; it reproduces A0 inside the transposed remainder.

Equivalently,
\[
\mathcal C_c
=\mathcal A_{0,c}+\mathcal B_c.
\]
A theorem `\mathcal C_c=\text{small}` which avoids a separate A0 bound must prove the nonstandard signed correlation
\[
\boxed{
\mathcal B_c=-\mathcal A_{0,c}+\text{small}.
}
\tag{922.21}
\]
This is an analytic covariance statement about the **error from the correct prime local-density main**. It is not an Euler-factor identity and is not supplied by centering.

**Classification:** exact consequence of the certified local-density model; no Stage-B closure assumed.

---

## 4. Constant projection cannot vanish by local centering

Let `\mathbf P_c` denote the finite primitive-CRT constant projection used in G688/G820. By definition,
\[
\mathbf P_c\mathfrak S_E^\circ=0,
\tag{922.22}
\]
while
\[
\boxed{
\mathbf P_c(\mathfrak S_E-1)
=\mathfrak A_E(c)-1
=\kappa_E(c).
}
\tag{922.23}
\]

This is the clean local-density obstruction. Centering removes the nonconstant local modes, not the constant mode.

In the flat normalization G820 records
\[
\mathfrak A_{\rm flat}(c)
=\frac{\pi^2}{4}
\prod_{\substack{\ell\mid c\\\ell>2}}
\left(1+\frac1\ell\right),
\tag{922.24}
\]
so the constant projection is visibly same-order. G922 does not substitute (922.24) for the conditioned `\mathfrak A_E(c)` in identities. G674 requires already-conditioned local factors to be omitted consistently. Frozen G653 further certifies that deleting any finite set of already-conditioned odd local factors in its normalization does not turn the singular-series obstruction into a logarithmic error.

Hence the A0 scalar is not produced by double-counting the hard modulus or by a removable finite local normalization.

---

## 5. Exact algebraic/local-density no-go model

To rule out a coefficient-uniform algebraic assertion that the three pieces must cancel, consider a theorem-interface model on one cell with
\[
\mathcal I=\mathfrak S_E\mathcal V_E.
\tag{922.25}
\]
This is the “perfect local-density model”: Stage B is exactly zero.

Further choose a local state in which the multiplier equals its constant projection,
\[
\mathfrak S_E=\mathfrak A_E(c).
\tag{922.26}
\]
Then
\[
\mathcal A_1=0,
\qquad
\mathcal B=0,
\]
but
\[
\boxed{
\mathcal U=\mathcal A_0
=W(\mathfrak A_E(c)-1)\mathcal V.
}
\tag{922.27}
\]
For nonzero `W\mathcal V` and `\mathfrak A_E(c)\ne1`, this is nonzero.

This is **not** asserted to be a physical prime configuration. Its purpose is precise: it refutes any proof which uses only the formal Stage-A/Stage-B decomposition and local-density algebra to conclude cancellation of A0. A genuinely physical proof must use additional information about `W` and the actual prime discrepancy.

`outputs/G922/checker.py` verifies this countermodel and the gauge identities numerically over exact/algebraic random tests.

---

## 6. What the actual Poisson coefficient changes

Frozen G864 restores the physical material coefficient on a smooth Route125 packet as
\[
c_h=\widehat W(h/H_q),\qquad H_q\asymp H,
\tag{922.28}
\]
and proves strong cancellation against genuine nonprincipal bounded/polylogarithmic residue frequencies. It also proves that the complete two-sided Poisson family has an exact global mean identity.

But the oriented Stage-A constant channel is the one-sided same-scale Archimedean functional
\[
\mathcal P_{\sigma,e,W}U
=\int_0^\infty\widehat W(\sigma ex)U(x,\cdot)\,dx,
\tag{922.29}
\]
which is generally nonzero. G864 therefore leaves A0 open.

This is exactly consistent with G922. The actual Poisson coefficient can kill nonconstant material frequencies, but after those are removed the local constant projection multiplies the coherent one-sided Archimedean mode. There is no algebraic sign forcing Stage B to cancel it.

No residual Möbius sign is available: on the prime-residual Gram the pair is `+1`. Root-number phases have already been legally spent/reassembled in the inherited chronology and are not reused here.

---

## 7. A1 status and why it does not supply an A0 cancellation

Frozen/hash-valid G865 claims
\[
|\mathcal A_1|
\ll Q_0P L^{-4}H^{-1/20+o(1)}
+Q_0P L^{-4-A}.
\tag{922.30}
\]
A later hostile G915 output was available at the G922 continuation gate but had no `RESULT.sha256`, so it is **provisional evidence only**. G915 identifies a literal flaw in G865's statement that an integer-size divisor cutoff factors exactly prime by prime; it then proves a repair with deterministic mismatch `O(D^{-1/2}L^{O(1)})`, preserving the same `H^{-1/20}` conclusion.

G922 does not need (922.30) for its exact gauge/no-go theorem. The only safe consequence stated here is conditional on the repaired A1 theorem being promoted:

\[
\boxed{
\mathcal U
=\sum_c\mathcal C_c
+O(Q_0P L^{-4}H^{-1/20+o(1)})
+\text{Euler/smooth tails}.
}
\tag{922.31}
\]

Thus once A1 is accepted as closed, the sharp unsplit problem is indeed `\sum_c\mathcal C_c`, i.e. A0 plus Stage B before positivity. This is a useful theorem-engineering reduction, but it does not change the local-density main (922.20).

---

## 8. Current Stage-B evidence gate

G922 does not assume a Stage-B closure.

- Frozen G813 rejected the old G776 promotion because the complete moving hard-`n` family had not been placed in the source class.
- Frozen G814 proved the additional main-functional legality criterion for any off-shell extension.
- Frozen G861 later discharges the moving-discrete-family blocker at the coefficient-interface level: the generic discrete hard-`n` mask is empty, with only a singleton target exception, and the remaining hard-prime coordinate is `\Lambda(n)` times controlled smooth/BV data.
- Frozen G863 proves a prime-indexed BV minor-arc theorem, but explicitly did not verify the full physical BV norm available to it at that time.
- At the G922 closeout gate, G920 and G921 had no final `RESULT.md`. Therefore the G814 major/main compatibility and the final physical minor/BV attachment are not promoted by G922.

This status matters conceptually. While Stage B remains open, a direct theorem for
\[
\sum_c(\mathcal A_{0,c}+\mathcal B_c)
\tag{922.32}
\]
is logically weaker than bounding A0 and Stage B separately, because it permits a genuine physical cross-cancellation. G922 finds no algebraic/local-density reason for such a cross-cancellation, but does not rule out a new analytic theorem proving it.

---

## 9. Conditional equivalence after A1 and Stage B close

Let
\[
T:=Q_0P L^{-4}.
\]
Suppose future certified results give, for some fixed positive exponents,
\[
|\mathcal A_1|\ll T L^{-\delta_1},
\qquad
|\mathcal B|\ll T L^{-\delta_B}.
\tag{922.33}
\]
Then from
\[
\mathcal U=\mathcal A_0+\mathcal A_1+\mathcal B
\]
one has
\[
\boxed{
\mathcal U
=\mathcal A_0+O(TL^{-\delta_*}),
\qquad
\delta_*:=\min(\delta_1,\delta_B).
}
\tag{922.34}
\]
Consequently, at every weaker target exponent `0<\delta<\delta_*`,

- a fixed-log bound for A0 implies the same for the unsplit packet;
- a fixed-log bound for the unsplit packet implies the same for A0.

Thus once both A1 and Stage B are independently small, the unsplit architecture is **equivalent at target scale to A0**. Any advantage of the unsplit route exists only before the Stage-B discrepancy is independently controlled.

This gives the sharp interpretation of G922: there is a potentially weaker theorem target now, but no hidden local-density annihilation of the constant mode.

---

## 10. Sharp successor theorem

The weakest genuinely new theorem suggested by G922 is not another Euler projection. It is the following fixed-target signed covariance.

### G922.C - A0-absorbed prime-discrepancy theorem

For every sufficiently large fixed adversarial even `N` and every fixed compact strict prime-residual U1 equality cell, prove for some fixed `\delta>0`
\[
\boxed{
\left|
\sum_c\sum_{\omega:c}
W_\omega
\Bigl(
\mathcal I_\omega-
[1+\mathfrak S_{E,\omega}-\mathfrak A_E(c)]
\mathcal V_{E,\omega}
\Bigr)
\right|
\ll Q_0P L^{-4-\delta}.
}
\tag{922.35}
\]
All actual material, one-count, target and sign data must remain intact until the theorem has used them; no target average is permitted.

If the repaired A1 theorem is certified, (922.35) directly closes the whole nonzero-shift principal-centered packet at this interface.

But (922.35) is not a standard Stage-B local-distribution theorem. Its comparison model differs from the true singular-series main by the constant mode `\kappa_E(c)\mathcal V_E`. Therefore a proof must exploit a new signed correlation of the actual physical packet strong enough to make the prime-distribution error cancel that constant mode, or else indirectly prove A0 small.

A theorem which simply runs the usual correct major/minor asymptotic for `\mathcal I` will recover A0 on the major arcs by (922.20) and return to the existing bottleneck.

---

## 11. Claim ledger

| Claim | G922 status |
|---|---|
| G820 constant-gauge identity | **frozen input** |
| G725 centering-gauge invariance | **frozen input** |
| one-parameter constant-mode transposition (922.12)-(922.15) | **NEW PROVED exact algebra** |
| A0 can be completely absorbed into a new Stage-B remainder | **YES / exact identity** |
| absorbed remainder is `I-[1+S-A]V` | **NEW PROVED exact** |
| correct local-density main of absorbed remainder is zero | **NO** |
| correct local-density main of absorbed remainder is exactly A0 | **YES / PROVED algebraically from true main `SV`** |
| centered local modes algebraically cancel A0 | **NO** |
| local-density algebra forces A0+A1+B to be small | **REFUTED by exact theorem-interface countermodel** |
| finite conditioned normalization makes A0 automatically logarithmically small | **NO; frozen G653/G674 guardrail** |
| actual Poisson nonprincipal-mode cancellation removes A0 | **NO; frozen G864 leaves one-sided resonant mode** |
| G865 A1 theorem | **frozen positive claim; later provisional G915 says REPAIR but conclusion survives** |
| G915 independent promotion used as frozen evidence | **NO; no RESULT.sha256 at G922 gate** |
| Stage B fully certified closed | **NO at G922 gate** |
| direct `A0+B` theorem is logically weaker while Stage B remains open | **YES** |
| direct `A0+B` theorem follows from local-density algebra | **NO** |
| after A1 and Stage B both close, unsplit theorem is equivalent at target scale to A0 | **YES / exact triangle consequence** |
| G922.C proved | **OPEN** |
| A0 | **OPEN** |
| U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Provenance and source scope

Frozen/hash-valid inputs positively used by G922:

```text
920d1ccd410eb403d2948ef53eb9ce789865ba0d561ce2402e2d039297ae95ed  tasks/G922.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
09978d9eea25ba27de7dc1d2341d5ee3bd897ef0753dadae709b69cfb25a57fc  outputs/G820/RESULT.md
1bc15264b7c91a3d0edce92ec7f5eaea2ef09d6ea5c32fdf3596ad3871537e15  outputs/G725/RESULT.md
5b9cf7aaa42903e550531c00d2e99ef80ba033515e0f629f509cdc56a33287f0  outputs/G688/RESULT.md
7fdffcf545444de2b2aa31e52cf7c79c10e3550d294dcd2ee216926caaeecdcd  outputs/G674/RESULT.md
3b1134d1f9d85ee5ebf79254de3898cae2be3683d3ad5fd14b6b07435db8b71b  outputs/G653/RESULT.md
41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028  outputs/G864/RESULT.md
c7542c09299bc1923147cb3fc7346fd463b79a35dbcc6b8ad796e68a19653cc8  outputs/G865/RESULT.md
7c1e8419c993d7dc83414b101f52ce86a6390102e08ed99116bbcec33c467e11  outputs/G814/RESULT.md
7382e5f6385fd0d8adf5991937fb38c17434aae2d1404c94728c9e2251b1a8f0  outputs/G861/RESULT.md
47323b01213efb29c31489dbba3057de0c5cea9d93354946fbde371d2a642277  outputs/G863/RESULT.md
```

Provisional sibling evidence, explicitly **not** promoted as frozen:

```text
961f9c6d6e919a7e8e73e5b6007982a353bf27da354c66909faa77934abb3bb3  outputs/G915/RESULT.md
```

At the final dependency gate `outputs/G917/RESULT.md`, `outputs/G920/RESULT.md`, and `outputs/G921/RESULT.md` did not exist. No claim from those tasks is used.

G922 imports no new external theorem positively. Its new promoted content is exact algebra, a local-projection argument, and an explicit algebraic countermodel. No Lean/lake. No push. No target averaging.

---

## Parent-facing reusable statement

> **G922 constant-mode transposition theorem.** Write the fixed-quotient nonzero-shift packet as `U_c=A0_c+A1_c+B_c`, where `A0_c=(A_E(c)-1)X_c`, `A1_c=sum W(S_E-A_E(c))V_E`, and `B_c=sum W(I-S_EV_E)`. For every scalar `t`, the gauge `M_t=S_E-t(A_E(c)-1)` gives exactly
> \[
> A[t]=A1_c+(1-t)A0_c,
> \qquad
> B[t]=B_c+tA0_c.
> \]
> In particular `t=1` moves all of A0 into the Stage-B remainder
> \[
> C_c=A0_c+B_c
> =\sum W\{I-[1+S_E-A_E(c)]V_E\},
> \]
> and `U_c=A1_c+C_c`. This is the sharpest unsplit theorem target if A1 is controlled, but it is not a local-density cancellation: the correct prime main is `S_EV_E`, so the major/local-density main of `C_c` is exactly `(A_E(c)-1)X_c=A0_c`. Hence any proof that `C_c` is small without separately bounding A0 must prove a genuinely new fixed-target signed covariance `B_c=-A0_c+small`; algebra merely moved the obstruction. Once A1 and Stage B are both independently small, the unsplit packet is equivalent at the target scale to A0 itself.

\[
\boxed{\textbf{A0 OPEN; U1 OPEN; Goldbach OPEN.}}
\]
