# G460 PROVISIONAL — blind M1 short-frequency resonance reduction

Status: **BLIND PROVISIONAL DERIVATION, frozen before reading `outputs/G454` or Route197.**  
Goldbach remains **OPEN**.

## 1. Inputs read before this freeze

- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G460.md` (decoded as UTF-8-sig; it contains a stray NUL before `00_RESEARCH_PROTOCOL.md`, interpreted as the obvious protocol filename).
- Route153, the certified direct Fouvry--Shparlinski Lemma-2.4 component.
- Route162, the certified selector-compressed primitive squarefree H5 survivor anatomy.
- Route191/193 live-map descriptions of M1.
- frozen G419 negative certificate / hostile M1 three-prime anatomy.
- primary Fouvry--Shparlinski 2011 Lemmas 2.3--2.4 and Corollary 2.6 from the cached PDF, SHA-256 `dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

Not read before this freeze:

- `outputs/G454/RESULT.md`;
- `outputs/G454/TRACE.md`;
- `synthesis/PARENT_ROUTE_197_M1_short_frequency_resonance_candidate.md`.

## 2. Hostile M1 coordinate system

Work on the primitive squarefree Route162 M1 root. Put

\[
Q=N^{1/2},\qquad M=N^\beta,\qquad H=M/Q=N^{\beta-1/2},
\]
with

\[
\frac47<\beta<\frac7{12}.
\]

Use the standard M1 abbreviations

\[
a=3\beta-\frac32,\qquad
m_-=2-3\beta,\qquad
m_+=4\beta-2,\qquad
b=\frac32-2\beta.
\]

The hostile G419 fiber is

\[
u=p\,t_1t_2,
\]
with three distinct primes and

\[
P=N^\tau,\qquad T_i=N^{\sigma_i},
\]
where

\[
m_-<\tau<m_+,
\qquad
\sigma_1+\sigma_2=\beta-\tau,
\qquad
\sigma_i\le a.
\]

On the robust hostile face, for a sufficiently small fixed `epsilon>0`,

\[
\boxed{
\sigma_1=a-\varepsilon,
\qquad
\sigma_2=b-\tau+\varepsilon.
}
\tag{P1}
\]

Choose `epsilon` smaller than the fixed distance of the strict cell from `tau=m_-`; then `T_2<H`. Define

\[
\eta:=\beta-\frac12,
\qquad
K:=\frac{H}{T_2}=N^\kappa.
\]

From (P1),

\[
\boxed{
\kappa=\eta-\sigma_2=\tau-m_- -\varepsilon.
}
\tag{P2}
\]

Also put

\[
X:=PT_1=N^{\tau+\sigma_1}.
\]

Then

\[
\boxed{X=QK}
\tag{P3}
\]

because

\[
\tau+\sigma_1
=\tau+a-\varepsilon
=\frac12+\tau-m_- -\varepsilon
=\frac12+\kappa.
\]

Finally, since `tau<m_+`,

\[
0<\kappa<m_+-m_-=7\beta-4<\frac1{12}.
\tag{P4}
\]

Thus already

\[
\boxed{\sqrt K<N^{1/24}}
\tag{P5}
\]

with a fixed margin on every strict M1 cell.

## 3. Primitive post-Poisson family

The hostile primitive nonzero component has the schematic form

\[
\mathcal T
=\frac1H
\sum_{q\sim Q}\mu(q)
\sum_{1\le |h|\ll H}c_h
\sum_{p\sim P}
\sum_{t_1\sim T_1}
\sum_{t_2\sim T_2}
 c_{p,t_1,t_2}
 e_q\!\left(A_qh\,\overline{pt_1t_2}\right),
\tag{P6}
\]

where `A_q` is a unit on the primitive layer, the target `N` is fixed, and all smooth/tensor/logarithmic factors are harmless `N^{o(1)}` by the already-certified Route153 treatment. On this exact squarefree three-prime fiber

\[
\kappa(pt_1t_2)=-8,
\]

so the new gain must be geometric rather than a hidden sign cancellation.

## 4. Collision rigidity for `(h,t_2)`

For fixed primitive `q`, consider

\[
\phi_q(h,t):=h\bar t\pmod q.
\]

Suppose

\[
\phi_q(h_1,t_1)=\phi_q(h_2,t_2).
\]

Then

\[
q\mid h_1t_2-h_2t_1.
\tag{P7}
\]

On the hostile face,

\[
HT_2=N^{\eta+\sigma_2}
\]

has exponent far below `1/2`; indeed `sigma_2<eta` on every strict cell after choosing `epsilon` below the `tau-m_-` margin, hence

\[
HT_2<N^{2\eta}<N^{1/6}<Q.
\tag{P8}
\]

Therefore (P7), including fixed dyadic constants, rigidifies to the integer equality

\[
\boxed{h_1t_2=h_2t_1.}
\tag{P9}
\]

Now `t_1,t_2` here denote the two prime denominators in the collision test. If both pairs are **nonresonant**, meaning

\[
t_i\nmid h_i,
\]

then (P9) forces `t_1=t_2` (otherwise one prime divides the corresponding `h`), and then `h_1=h_2`.

Hence

\[
\boxed{
(h,t_2)\mapsto h\bar t_2\pmod q
\text{ is injective on }t_2\nmid h.
}
\tag{P10}
\]

The only collision mechanism is therefore the exact resonance

\[
\boxed{t_2\mid h.}
\tag{P11}
\]

## 5. Resonant branch is already a certified FS branch

On (P11), write

\[
h=k t_2,
\qquad |k|\ll K=H/T_2.
\]

Because `t_2` is a unit modulo primitive `q`,

\[
h\,\overline{pt_1t_2}
\equiv k\,\overline{pt_1}\pmod q.
\tag{P12}
\]

Thus `t_2` disappears **exactly** from the reciprocal phase. The number of `(t_2,k)` pairs is

\[
T_2K=H
\]

up to logarithms/dyadic constants, so absolute restoration of this family is exactly cancelled by the original Poisson factor `H^{-1}`.

For each fixed `(k,t_2)`, Route153/Fouvry--Shparlinski Lemma 2.4 applies to the two remaining variables `(p,t_1)`. Use the averaged branch coming from the second term of Lemma 2.4:

\[
B_{\rm res}
\ll
Q^{5/4}P^{3/4}T_1^{1/2}
+Q P^{3/4}T_1.
\tag{P13}
\]

The two `N` exponents are

\[
E_{R,1}=\frac58+\frac34\tau+\frac12\sigma_1,
\qquad
E_{R,2}=\frac12+\frac34\tau+\sigma_1.
\tag{P14}
\]

With `sigma_1=a-epsilon`, both increase with `tau`, so the worst point is `tau=m_+`, `epsilon=0`. There

\[
E_{R,1}\le -\frac{13}{8}+\frac92\beta<1,
\]

\[
E_{R,2}\le 6\beta-\frac52<1,
\]

and both equal `1` only at the excluded top endpoint `beta=7/12`. Thus the resonant branch has a fixed power saving on every strict hostile cell.

So the entire `t_2|h` collision mass is already deleted by a source-legal certified FS attachment.

## 6. Nonresonant energy and the exact remaining factor `K`

Write

\[
x=pt_1\sim X=QK
\]

and compress the divisor-bounded `(p,t_1)` coefficient to `A_x`; each integer has only `N^{o(1)}` such representations. For fixed `q`, let

\[
S_q(z)=\sum_{x\sim X}A_x e_q(A_q z\bar x).
\]

By injectivity (P10), the nonresonant energy is bounded by the **complete** additive-frequency energy:

\[
\mathcal E_{\rm nr}
\le
\sum_{q\sim Q}\sum_{z\bmod q}|S_q(z)|^2.
\tag{P15}
\]

Orthogonality gives

\[
\sum_{z\bmod q}|S_q(z)|^2
=q\sum_{x\equiv y\,(q)}A_x\overline{A_y}.
\tag{P16}
\]

Since the physical `x` interval has length `X=QK`, every residue modulo `q\asymp Q` contains at most

\[
O(1+X/q)=O(K)
\]

possible integers, and the product representation multiplicity is `N^{o(1)}`. Therefore

\[
\boxed{
\mathcal E_{\rm nr}
\ll Q^2 X K\,N^{o(1)}.
}
\tag{P17}
\]

This is the exact residue-energy analogue of the Cayley/Parseval step. Relative to the sufficient G419 energy scale `Q^2X`, the only remaining loss is

\[
\boxed K.
\tag{P18}
\]

Applying global Cauchy to (P6) over the nonresonant `(q,h,t_2)` family gives

\[
|\mathcal T_{\rm nr}|
\ll
H^{-1}(QHT_2)^{1/2}\mathcal E_{\rm nr}^{1/2}N^{o(1)}.
\]

Using `H=KT_2`, `X=QK` and (P17),

\[
\boxed{
|\mathcal T_{\rm nr}|
\ll Q^2\sqrt K\,N^{o(1)}
=N\sqrt K\,N^{o(1)}.
}
\tag{P19}
\]

Hence the exact surviving defect is

\[
\boxed{\sqrt K=\sqrt{H/T_2}.}
\tag{P20}
\]

This gains the entire factor `T_2` compared with the complete-h Parseval defect `H` in the G419 energy ledger.

## 7. Why the obvious fourth-moment Cayley completion does not beat (P17)

If one instead compresses `x=pt_1` and applies a full fourth-moment/Cayley bound to the `z`-sum, primary Lemma 2.3 gives

\[
\sum_{q\sim Q}J_X(q)
\ll (X^2Q+X^4)N^{o(1)}.
\]

Here `X=QK>Q`, so the `X^4` term dominates. After Cauchy over the available nonresonant frequency set, this is worse than the elementary exact L2 residue energy (P17), by a positive factor involving `T_2\sqrt K`. Thus (P17), not the generic completed Cayley fourth moment, is the strongest directly audited positive-energy bound in this geometry.

## 8. Provisional verdict

**Positive structural reduction, not an M1 deletion.** The M1 short-frequency family splits exactly into:

1. a resonant branch `t_2|h`, where `t_2` cancels from the phase and the full `(t_2,k)` family costs only `H`, exactly cancelled by the Poisson prefactor; the remaining `(p,t_1)` sum is power-saving by the certified FS branch (P13);
2. a nonresonant branch, where `(h,t_2)` is collision-rigid/injective and the best direct residue-energy argument gives only
   \[
   |\mathcal T_{nr}|\ll N\sqrt K\,N^{o(1)}.
   \]

The remaining positive-power defect is therefore exactly `sqrt(K)`, with

\[
K=N^{\tau-m_- -\varepsilon},
\qquad
0<\log_N K<\frac1{12},
\]

so

\[
\boxed{\sqrt K<N^{1/24}}
\]

uniformly on strict hostile cells.

A new theorem saving `K^{1/2}N^\delta` (or uniformly `N^{1/24+\delta}` at the absolute hostile top) in the nonresonant short-frequency energy would close this hostile M1 face. Nothing in this provisional note proves the full M1 anatomy or binary Goldbach.

## 9. Blind checker

`outputs/G460/checker.py`, SHA-256 before this freeze:

`2dc43bf33f50c2133689da3de3301e3b5cfb404bade1d89330f6ec1d0b157ef2`

It exactly verifies the hostile identities, the resonant FS inequalities, the `K< N^(1/12)` endpoint, the energy-defect algebra, a finite prime-denominator collision-rigidity model, and `kappa(p_1p_2p_3)=-8`.
