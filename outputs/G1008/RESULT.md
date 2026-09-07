# G1008 RESULT — physical q-Hilbert baseline calibration for I30

Date: 2026-09-01  
Durable child: `goldbach-g1008-260901`  
Logical session: `s_42898b00455b250ac46b8dc8`

## Verdict

\[
\boxed{\textbf{NO AUTOMATIC PHYSICAL }Q^{-1}\textbf{ CALIBRATION FROM G837/DFI; A NEW DEFECT-RESTRICTION THEOREM IS REQUIRED}}
\]

G1008 resolves the calibration question in the precise hostile sense left by G949.

Let the G837 weighted-`q` estimate be written

\[
\mathcal E_Q\ll P^{o(1)}M_Q\mathcal D_Q,
\qquad
\mathcal D_Q=\sum_{q\asymp Q,a,d,k}\|X_{q,a}(d,k)\|^2.
\tag{0.1}
\]

The hoped-for physical promotion was

\[
\boxed{M_Q\mathcal D_Q\stackrel{?}{\ll}Q^{-1+o(1)}P^6.}
\tag{0.2}
\]

G1008 does **not** prove (0.2). More importantly, it proves that (0.2) is **not a formal consequence** of the G837 twisted-Ramanujan theorem, the printed DFI delta-symbol bounds, or the hostile physical one-count ledger. Two exact positive-energy identities explain why.

First, for every Dirichlet character `psi` on the unit group modulo `q`, with

\[
R_q(d;\psi)=\frac1q\sum_{r\bmod q}^{*}\overline{\psi(r)}e_q(-rd),
\]

additive Parseval gives the exact identity

\[
\boxed{
\sum_{d\bmod q}|R_q(d;\psi)|^2=\frac{\varphi(q)}q.
}
\tag{0.3}
\]

Hence the mean square in `d` is `\varphi(q)/q^2=q^{-1+o(1)}`. Summed over a dyadic family `q\asymp Q`,

\[
\boxed{
\sum_{q\asymp Q}\frac{\varphi(q)}{q^2}\asymp1.
}
\tag{0.4}
\]

Thus the exact common-`r` transform is **q-family energy-neutral** after the whole dyadic family is counted: the `q^{-1}` mean-square density of one channel is compensated by `Q` channels. This is the positive-energy reason G837 removes a blind factor `Q` but does not itself create a new absolute `Q^{-1}`.

Second, the primary DFI formula used by the I30 split has, for `T\asymp P`,

\[
\delta_{F=0}
=\sum_{q\ll P^{1/2}}\frac1q
\sum_{r\bmod q}^{*}e_q(rF)\Delta_q(F),
\qquad
|\Delta_q(F)|\ll P^{-1/2}
\tag{0.5}
\]

on `|F|\ll P`. The exact physical shift is

\[
F=s_+c_+-s_-c_--d.
\tag{0.6}
\]

Before DFI, `F=0` is a one-count condition: for fixed physical levels `a=s_+c_+`, `b=s_-c_-`, it selects exactly `d=a-b`. After the delta symbol is opened and a positive diagonal Hilbert norm is taken, the same fixed `(a,b)` is present for `\asymp P` possible physical `d`, equivalently `\asymp P` defect values `F=a-b-d`. Therefore the printed pointwise DFI bound gives only

\[
\boxed{
\sum_{|F|\ll P}|\Delta_q(F)|^2\ll1,
}
\tag{0.7}
\]

not the physical-slice factor `P^{-1}` suggested by `|\Delta_q(0)|^2` alone. The `P^{-1}` square of the delta weight is exactly capable of paying for the extra `P` defect layers created when the one-count hypersurface is opened. At the level of a positive square function this is **normalization-neutral**, not a new power saving.

Equations (0.3)--(0.7) identify the missing calibration cleanly:

> **The q/r frame and the DFI defect frame are each Parseval-neutral once the coordinates introduced by the transform are included. A genuine physical `Q^{-1}` can only come from a new correlation/restriction property of the actual I30 payload across the defect direction, or from a theorem that never enlarges the physical one-count into the full positive defect square function.**

This also gives the exact no-double-credit rule. G743/G748 used common-`r`/physical-`d` density together with the `q`-cell density to re-certify the repaired physical `P^6` normalization. G749 required common `q` coherence. G837 supplies that no-extra-`Q` coherence theorem. Counting the same q/r resource again as an automatic `P^6\mapsto P^6/Q` gain is not licensed.

The strongest classification is therefore:

- the **automatic calibration claim** “G837 plus the existing physical/DFI ledger implies (0.2)” is **REFUTED**;
- a special theorem proving (0.2) for the **actual structured I30 vectors** is **OPEN**, not refuted;
- the missing theorem is no longer a generic q-large-sieve theorem. It is a **physical one-count / DFI-defect restriction theorem**.

At the top DFI scale `Q=P^{1/2+o(1)}`, such a new theorem would still be extremely valuable: (0.2) would supply the desired `P^{-1/2}` physical factor. But that power must be earned from structure not present in G837's arbitrary-vector hypothesis and not contained in the printed delta-symbol pointwise bounds.

Accordingly

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Certified starting point

The hostile physical I30 correlation is

\[
\mathcal C_{d,k}
=\sum_b\Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b),
\tag{1.1}
\]

with both balanced product arrays, fixed adversarial target, and all inherited localizers retained. Frozen G649 gives

\[
\mathcal E_{\rm phys}=\sum_{d,k}|\mathcal C_{d,k}|^2
\ll P^{6+o(1)},
\tag{1.2}
\]

with sufficient target

\[
P^{11/2-2\delta+o(1)}.
\tag{1.3}
\]

The exact coefficient-preserving shift is

\[
F=s_+c_+-s_-c_--d=0,
\tag{1.4}
\]

and the two separated geometric blocks share the same `q,r,d,k`.

Frozen G743/G748 establish the repaired local character/cusp normalization; G749 adds the global common-`q` qualifier. Frozen G837 proves the weighted-`q` Bessel theorem and G949 correctly repairs its interpretation: relative to the same diagonal q-Hilbert mass, a blind q-Cauchy factor can be removed, but an absolute physical `Q^{-1}` requires a new calibration of that diagonal mass.

G1008 attacks exactly that missing comparison.

---

## 2. Exact q/r Parseval identity

Let `psi` be any Dirichlet character on `(Z/qZ)^*`, primitive or imprimitive, and define

\[
R_q(d;\psi)=q^{-1}\sum_{r\bmod q}^{*}\overline{\psi(r)}e_q(-rd).
\]

Then

\[
\begin{aligned}
\sum_{d\bmod q}|R_q(d;\psi)|^2
&=\frac1{q^2}\sum_{r,s\bmod q}^{*}
\overline{\psi(r)}\psi(s)
\sum_{d\bmod q}e_q(d(s-r))\\
&=\frac1{q^2}\sum_{r\bmod q}^{*}q\\
&=\boxed{\frac{\varphi(q)}q}.
\end{aligned}
\tag{2.1}
\]

No conductor analysis is needed. This is ordinary finite Fourier Parseval on the unit-supported vector.

Consequently the average over one complete `d` period is

\[
\boxed{
\frac1q\sum_{d\bmod q}|R_q(d;\psi)|^2
=\frac{\varphi(q)}{q^2}.
}
\tag{2.2}
\]

For physical `d` intervals of length `P^{1+o(1)}` and `q\le P^{1/2+o(1)}`, complete periods dominate endpoint errors, so the power scale is uniformly `q^{-1+o(1)}`.

### Dyadic q-family mass

Using

\[
\frac{\varphi(n)}n=\sum_{h\mid n}\frac{\mu(h)}h,
\]

one obtains

\[
\begin{aligned}
\sum_{Q\le q<2Q}\frac{\varphi(q)}{q^2}
&=\sum_{h<2Q}\frac{\mu(h)}{h^2}
\sum_{Q/h\le m<2Q/h}\frac1m\\
&=\frac{\log2}{\zeta(2)}+o(1).
\end{aligned}
\tag{2.3}
\]

Thus

\[
\boxed{
\sum_{q\asymp Q}\frac{\varphi(q)}{q^2}\asymp1.
}
\tag{2.4}
\]

This is stronger than the statement that G837's coefficient is bounded. It shows the complete q/r Fourier frame has **constant-scale total positive energy** over a dyadic q family. There is no hidden `Q^{-1}` in that frame norm.

This does not contradict the useful G837 theorem. Blind Cauchy would replace the coherent q sum by something of size `Q` times the diagonal input. G837 reduces that operator cost to constant scale. Equation (2.4) says constant scale is the natural Parseval scale, not `Q^{-1}`.

**Classification:** `proved_lemma`.

---

## 3. Exact physical one-count versus the DFI defect dimension

The primary DFI delta symbol used in frozen G649 is printed in Assing--Blomer--Li as

\[
\delta_{n=0}
=\sum_{q\ll T^{1/2}}\frac1q\sum_{r\bmod q}^{*}
 e_q(rn)\Delta_q(n),
\tag{3.1}
\]

with

\[
\Delta_q(n)=0\quad(q\gg T^{1/2}),
\qquad
\Delta_q^{(j)}(n)\ll_j T^{-1/2}|n|^{-j}
\tag{3.2}
\]

for `|n|\ll T`. In I30, `T\asymp P` and `n=F` from (1.4).

The relevant distinction is not cosmetic:

- **physical object:** `F=0` is imposed exactly, so fixed `(a,b)` has one physical `d=a-b`;
- **opened DFI object:** `a,b,d` are temporarily independent, and `F=a-b-d` runs through an interval of length `\asymp P` as `d` runs through its physical range.

For fixed `a,b`, the map

\[
d\longmapsto F=a-b-d
\tag{3.3}
\]

is a translation and hence one-to-one. Thus opening the one-count constraint introduces one full defect dimension of cardinality `P^{1+o(1)}`.

Since (3.2) gives `|\Delta_q(F)|^2\ll P^{-1}`, a positive square over the opened defect dimension gives only

\[
\boxed{
\sum_{|F|\ll P}|\Delta_q(F)|^2\ll1.
}
\tag{3.4}
\]

The tempting physical-slice estimate

\[
|\Delta_q(0)|^2\ll P^{-1}
\tag{3.5}
\]

cannot be inserted **after** the proof has replaced the exact `F=0` one-count by an ambient positive norm over all defect layers. Doing so would silently restore the one-count after positivity and double-spend the delta-symbol normalization.

This is the archimedean analogue of the G749 warning about q-cell density: a density factor is real only while the corresponding coordinate has not already been enlarged positively.

**Classification:** `proved structural/counting lemma` from the primary DFI bound plus the exact I30 shift map.

---

## 4. Why the two neutralities block an automatic physical Q gain

There are two distinct positive frames in the repaired route.

### 4.1 DFI defect frame

The pointwise square factor is `P^{-1}`, but the opened defect coordinate has `P` layers:

\[
P\cdot P^{-1}=1.
\tag{4.1}
\]

Thus the printed DFI bounds alone are neutral after the physical one-count is opened.

### 4.2 Common-r / q frame

For one `q\asymp Q`, exact Parseval gives d-mean-square `Q^{-1+o(1)}`. There are `Q^{1+o(1)}` q channels:

\[
Q\cdot Q^{-1}=1
\tag{4.2}
\]

at power scale. Thus the common-r transform is also neutral after the whole q family is counted.

Equations (4.1)--(4.2) are precisely consistent with the repaired project history:

1. G743/G748: local character/cusp normalization can be compensated without worsening `P^6` if physical d and q-cell densities remain attached.
2. G749: q must remain coherent; otherwise a blind positive q split can cost `Q`.
3. G837: keeping q coherent removes that artificial `Q` tax.
4. G949: this gives a **no-tax theorem**, not yet a new physical `Q^{-1}`.

G1008 now explains the baseline mismatch geometrically: the diagonal q-Hilbert mass lives on an enlarged DFI defect square function. The physical `P^6` lives on the exact `F=0` one-count hypersurface. Positive Parseval normalization pays for the enlargement; it does not automatically restrict the enlarged square function back to the physical hypersurface.

---

## 5. What is actually refuted

It is important not to overstate the negative result.

### Refuted

The implication

\[
\boxed{
\text{G837 weighted-q theorem}
+\text{standard DFI bounds}
+\text{hostile physical }P^6
\Longrightarrow
M_Q\mathcal D_Q\ll P^6/Q
}
\tag{5.1}
\]

is refuted. The q/r Parseval norm is constant on a dyadic q family, and the DFI pointwise `P^{-1}` square is consumed by the opened defect dimension. No remaining fixed q-family power is present in those positive ingredients.

Likewise, no refinement of G837 valid for arbitrary downstream Hilbert vectors can insert a uniform `Q^{-1}` in front of `M_Q\mathcal D_Q`; G837's one-active-principal-q example already proves that, and (2.4) supplies the aggregate full-family version of the same guardrail.

### Not refuted

A theorem exploiting the **special actual I30 payload** could still prove

\[
M_Q\mathcal D_Q^{\rm I30}\ll P^{6+o(1)}/Q.
\tag{5.2}
\]

Such a theorem would not be a consequence of q/r orthogonality alone. It would be a new restriction/covariance theorem showing that the actual opened defect square function is much smaller than its coefficient-blind ambient size.

Therefore (5.2) remains `open`, not `refuted`.

---

## 6. Minimal successor theorem

The minimal successor should no longer be advertised as another q-large sieve. G837 already supplies the correct q Bessel theorem.

A sufficient new statement is:

> **I30 DFI-defect restriction / baseline theorem.** For every hostile-certified dyadic I30 cell `q\asymp Q\le P^{1/2+o(1)}`, form the exact repaired G837 Hilbert payload with the DFI smooth weight, both balanced arrays, all character/cusp/source normalizations, physical masks, and common base `k` included. Prove
> \[
> \boxed{
> M_Q\mathcal D_Q^{\rm I30}
> \ll Q^{-1+o(1)}P^6.
> }
> \tag{6.1}
> \]
> No target averaging and no sign erased by the inherited positive moment may be used.

The non-tautological analytic content of (6.1) is a restriction gain in the defect direction. In a model where the DFI pointwise square is `P^{-1}`, the ambient defect family has `P` layers. A `Q^{-1}` improvement corresponds to reducing the effective squared-mass support from

\[
P
\quad\text{to at most}\quad
P/Q
\tag{6.2}
\]

or proving an equivalent cancellation/covariance estimate. At the top scale `Q=P^{1/2}`, this means effective defect mass `P^{1/2+o(1)}` rather than the full `P`.

Any theorem that obtains the same factor by keeping `F=0` one-count coherent through a different pair transform is equally sufficient. What is forbidden is to open to all `F`, take a positive square, and later reinsert the pointwise `F=0` density as though the other defect layers had never been introduced.

Once (6.1) is proved, G837 may legitimately transfer this calibrated q-Hilbert mass to the coherent output without a blind q-Cauchy loss. The remaining I30 transverse/orbital theorem is separate.

---

## 7. Primary-source status

The positive external input used by G1008 is the DFI lemma as printed in the local primary TeX

`outputs/G616/sources/assing_blomer_li_2005.13915.tex`,

SHA-256

`d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be`.

The relevant printed statement is Lemma `lem4`: support `q\ll T^{1/2}`, coefficient `1/q`, primitive residue sum, and derivative/size bound `\Delta_q^{(j)}(n)\ll_jT^{-1/2}|n|^{-j}` for `|n|\ll T`.

Current status was checked on 2026-09-01. Assing--Blomer--Li, *Uniform Titchmarsh divisor problems*, remains listed as the published *Advances in Mathematics* 393 (2021), Paper 108076, DOI `10.1016/j.aim.2021.108076`, with arXiv record `2005.13915`. An exact-title correction/erratum search found no correction or withdrawal for this article. The source itself notes a correction to a different earlier Drappeau/Deshouillers--Iwaniec estimate elsewhere in its proof; that note does not alter the DFI lemma used here.

No external theorem is needed for the new Parseval lemma (2.1) or the one-count replication lemma; both are elementary exact arguments.

---

## 8. Finite diagnostic

`outputs/G1008/CHECKER.py` is dependency-free. It verifies:

1. for principal characters on `2<=q<80`, exact complete-period Parseval
   \[
   \sum_{d\bmod q}|R_q(d;1)|^2=\varphi(q)/q;
   \]
2. representative dyadic q families have constant-scale total mean-square `R_q` budget;
3. the defect ledger `P` layers times pointwise square `P^{-1}` is neutral;
4. restricting to `P/Q` effective defect layers would give exactly `Q^{-1}`;
5. exponent bookkeeping `Q` channels times `Q^{-1}` one-channel d mean square is neutral.

Output:

```text
PASS exact principal R_q Parseval: sum_d |R_q|^2 = phi(q)/q
PASS dyadic q-family mean-square R budget is constant-scale, not Q^-1
PASS defect ledger: P layers x P^-1 = 1; P/Q effective layers would give Q^-1
PASS exponent ledger: q-count P^alpha and R mean square P^-alpha cancel
G1008 CHECKER PASS
```

Finite computations are diagnostic only; Sections 2--6 contain the exact argument.

---

## 9. Provenance and classification

Frozen/project inputs used positively:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
304e4a751626672bb2bddf4c9746f8cfdb07ab7d047bf0b12a2dd760f3732145  tasks/G1008.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
7455f96ad4031eb6bc51883c4ece70b828a16895a93219a585969c245d489063  outputs/G717/RESULT.md
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
86d98e99cc8f8620eb24fc1501af0fcd9c21a8b9b408f8788747c6621ea2d35c  outputs/G748/RESULT.md
1a150aabd4804fffdc9ffd9afce9293651c549837efb04d79c263c23da75ba1c  outputs/G749/RESULT.md
ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1  outputs/G837/RESULT.md
52260c100685ea22b766cb418e9358292fe2281f64f958f83fd7b45e96d92040  outputs/G949/RESULT.md
1f8448c4e9c4adf87ed4bc3c3ea5621b8366a003ab848023097b33432fd48640  synthesis/PARENT_ROUTE_423_I30_wave36_quantitative_repair.md
```

G887 was read only for the exact structural factorization later hostilely repaired by frozen G949; its superseded claim of an automatic absolute `Q^{-1}` was not used positively.

No unfinished sibling RESULT was used as certified evidence. No target averaging. No Lean/lake. No push. Writes are restricted to `outputs/G1008`.

| Claim | G1008 status |
|---|---|
| exact `R_q` complete-d Parseval | **proved_lemma** |
| dyadic total `R_q` positive mean-square is constant-scale | **proved_lemma** |
| DFI pointwise square `P^-1` survives after opening `P` defect layers as a new `P^-1` gain | **NO / refuted bookkeeping** |
| G837 removes blind q-Cauchy `Q` tax | **frozen proved input / retained** |
| G837 alone gives absolute physical `Q^-1` from `P^6` | **REFUTED** |
| standard DFI source bounds calibrate `M_Q D_Q <= P^6/Q` | **NO** |
| actual structured I30 payload might satisfy a new `P^6/Q` restriction theorem | **OPEN** |
| minimal new content is defect-direction restriction/effective support `P/Q` | **YES / theorem target** |
| I30 | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The missing q-baseline problem is now sharply localized. G837 already does the q job it is capable of doing: after the exact product-character `r` transform it turns the dyadic q family into a Bessel family and avoids an artificial factor `Q`. Exact Parseval shows that this is naturally a constant-norm q frame, not a `Q^{-1}` frame.

The remaining mismatch is physical. The hostile `P^6` energy is supported on the one-count hypersurface `F=0`. The separated q-Hilbert input is a positive square function on the opened defect direction. The DFI coefficient has square size `P^{-1}`, but opening the constraint creates `P` defect layers, so that resource is normalization-neutral. A physical `Q^{-1}` therefore requires a genuinely new restriction/covariance theorem that cuts the effective defect mass by `Q`, or an alternative transform that retains the physical one-count through the positive estimate.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
