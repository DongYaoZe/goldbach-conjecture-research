# G928 RESULT — hostile audit of G874 composite-D coherence transfer

Date: 2026-09-01 (+08:00)

## Verdict

\[
\boxed{\textbf{PASS WITH TWO LEDGER/WORDING REPAIRS}}
\]

G928 independently audits the G874 composite-\(D\) coherence transfer against frozen G826 and G789. The mathematical core survives.

The exact statement that passes is:

\[
\boxed{
\mathcal H_B(\mathcal F)
=
\mathcal C^\circ(\mathcal F)-\mathcal S_B(\mathcal F),
}
\tag{928.1}
\]

where \(\mathcal C^\circ(\mathcal F)\) is the whole centered coherent shell aggregate, \(\mathcal S_B(\mathcal F)\) is the signed aggregate of effective-small active descendants

\[
\Gamma x\le J L^{-B},
\tag{928.2}
\]

and \(\mathcal H_B(\mathcal F)\) is the complementary signed hard-active aggregate

\[
\Gamma x>J L^{-B}.
\tag{928.3}
\]

This is an exact partition of the G789 active-subset expansion. It is formed before any new positivity, does not isolate one chosen active divisor \(x\), and does not introduce

\[
\sum_{x\mid D}|\mathcal A_D(x)|.
\]

Hence the projection step itself incurs **no active-divisor \(\tau(D)\) loss**.

The G789 effective-small-active theorem is also hereditary under restriction to an arbitrary shell-defined outer subfamily \(\mathcal F\). Its proof first uses exact reduced-frequency mean zero and an endpoint discrepancy bound; thereafter all shell-label restoration is by positive divisor/harmonic/Euler majorants. Inserting an indicator \(1_{\omega\in\mathcal F}\) therefore only removes summands from the same positive majorant. Thus, for every fixed \(R\), after choosing \(B=B(R,\mathrm{cell})\),

\[
\boxed{
\mathcal S_B(\mathcal F)\ll_R Q^2L^{-R}.
}
\tag{928.4}
\]

On any shell family on which the frozen G826 coherent theorem gives a fixed-power shell estimate

\[
\mathcal C^\circ(\mathcal F)
\ll Q^2 Q^{-\delta}L^{O(1)},
\qquad \delta>0,
\tag{928.5}
\]

one final triangle inequality, taken only after the two signed aggregates have been formed, gives

\[
\boxed{
\mathcal H_B(\mathcal F)
\ll_R Q^2\bigl(Q^{-\delta}L^{O(1)}+L^{-R}\bigr)
=O_R(Q^2L^{-R}).
}
\tag{928.6}
\]

Thus the G874 composite-\(D\) hard-projection theorem is valid as an **aggregate projection theorem**.

Two repairs are required before promotion.

1. The phrase “no divisor-count loss” must be read as **no new active-divisor \(\tau(D)\) loss created by the projection \(\mathcal H=\mathcal C-\mathcal S\)**. G790/G826's already-certified outer coherent-shell restoration still carries its own \(r/\phi(r)\) or \(Q^{o(1)}\) factors. G928 does not erase those costs.
2. On the clean G826 slice, replacing \(1/\phi(v)\) by a reciprocal \(1/v\) is only valid up to the standard squarefree \(Q^{o(1)}\) factor. Therefore the clean surviving shell power should be stated as \(Q^{-\eta_0+o(1)}\), or equivalently as \(Q^{-\delta}\) for some fixed \(0<\delta<\eta_0\) once \(Q\) is sufficiently large. This is fully sufficient for the G874 arbitrary-fixed-log conclusion.

With those repairs, G874's concrete clean squarefree composite-\(D\) component is promotable.

\[
\boxed{\textbf{Composite aggregate hard-collar component: VERIFIED WITH REPAIRED WORDING.}}
\]

No termwise estimate for one prescribed active \(x\) follows. The remaining composite hard collar outside the G826 coherent-saving region, full M2, and binary Goldbach remain open.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Scope and evidence gate

G928 works at one fixed sufficiently large adversarial even target \(N\). No averaging over \(N\) is introduced.

Controlling project inputs:

- frozen G874, the theorem being audited;
- frozen G826, the exact G790\(\leftrightarrow\)G789 bridge and surviving coherent shell theorem;
- frozen G789, the corrected mask-aware active-subset theorem and effective-small-active deletion;
- frozen G790/G794 only to inspect the underlying coherent-shell restoration and the external prime-Kloosterman interface.

G928 does not import any unfinished sibling theorem positively.

The exact hashes read at the audit gate were:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
38b921a29f6e84a3f0bccbeb400d33b9bede1aa0e8c9aa0f909bf0fce3fe377f  tasks/G928.md
a8d8f6c274473198dc89cb630154fa287135a77167b96083cd8cddf806f73b2f  outputs/G874/RESULT.md
10841c303568df01ff63e554fedd0329c0716b80546b5341d7633cdac64ed8e1  outputs/G826/RESULT.md
989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c  outputs/G789/RESULT.md
4ee11afaf8e32be75be4e90ef379b7c6d5e5e794e209e9534aae6189651ca252  outputs/G790/RESULT.md
b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45  outputs/G794/RESULT.md
15ff2f3d8d5e5dd19f047e2f95393fa934f5c13abb15d8484ad2402f261f92ce  outputs/G790/SOURCE_AUDIT.md
```

No Lean/lake command is used. No push is performed. G928 writes only under `outputs/G928`.

---

## 2. Re-derivation of the exact active vector

Frozen G789 gives, for one exact squarefree true incidence modulus \(D\),

\[
\mu(D)
\left(
1_{D\mid M}-\frac1{\phi(D)}
\right)
=
\sum_{xy=D\atop x>1}
\mu(x)\Delta_x(M)\frac{\mu(y)}{\phi(y)},
\tag{928.7}
\]

with

\[
M=N_A-vg\ell p_1p_2.
\tag{928.8}
\]

All common physical factors may be kept in a single outer coefficient \(\mathcal W_\omega\). Define the complete physical descendant

\[
\mathcal A_\omega(x)
:=
\mathcal W_\omega
\mu(x)\Delta_x(M_\omega)
\frac{\mu(D_\omega/x)}{\phi(D_\omega/x)}.
\tag{928.9}
\]

Here \(\mathcal W_\omega\) includes exactly once the inherited target/numerator/projector/lift coefficients, localizer, root-number/\(\kappa\) data, one-count state, smooth cell coefficient and the two-prime packet. It does **not** contain a second copy of \(\mu(D)\).

Then one exact centered shell is

\[
\boxed{
\mathcal C_\omega^\circ
=
\sum_{x\mid D_\omega,\ x>1}\mathcal A_\omega(x).
}
\tag{928.10}
\]

This is exact algebra before positivity.

**Status:** `proved exact re-expression from frozen G789/G826`.

---

## 3. Hostile audit of the hard = coherent − small identity

For any shell-defined family \(\mathcal F\), define

\[
\mathcal S_B(\mathcal F)
:=
\sum_{\omega\in\mathcal F}
\sum_{\substack{x\mid D_\omega,\ x>1\\
\Gamma_\omega x\le JL^{-B}}}
\mathcal A_\omega(x),
\tag{928.11}
\]

and

\[
\mathcal H_B(\mathcal F)
:=
\sum_{\omega\in\mathcal F}
\sum_{\substack{x\mid D_\omega,\ x>1\\
\Gamma_\omega x>JL^{-B}}}
\mathcal A_\omega(x).
\tag{928.12}
\]

The two conditions are complementary and exhaustive on the nonempty active divisors. Therefore

\[
\mathcal C^\circ(\mathcal F)
=
\mathcal S_B(\mathcal F)+\mathcal H_B(\mathcal F)
\tag{928.13}
\]

and (928.1) follows identically.

No analytic estimate, Cauchy inequality, divisor bound, or absolute value is needed to reach (928.13). In particular the operation is **not**

\[
|\mathcal H_B|
\le
\sum_{D}\sum_{x\mid D}|\mathcal A_D(x)|.
\]

The hostile concern in G826 was exactly that a coherent shell estimate cannot be assigned termwise to one coordinate after the active split. G874 does not do this. It takes the complementary signed projection of the whole active vector after subtracting an independently controlled signed small projection.

**Status:** `proved_lemma; G874 exact projection PASS`.

---

## 4. Heredity of the G789 small-active theorem

The decisive audit point is whether frozen G789's theorem

\[
\Gamma x\le JL^{-B}
\quad\Longrightarrow\quad
O_R(Q^2L^{-R})
\tag{928.14}
\]

continues to hold after restricting the outer shell labels to the same family on which G826 supplies coherent saving.

G789 Section 5 proves, for fixed \(x,y,w\), exact reduced-frequency mean zero and endpoint control

\[
\max_X
\left|
\sum_{\ell\le X\atop(\ell,wxy)=1}
\Delta_x(N_A-vg\ell u)
\right|
\le
2^{\omega(x)}\tau(wy).
\tag{928.15}
\]

G789 Section 6 then restores the remaining state variables by positive bounds. Its displayed architecture is

\[
\sum_{x\le X_\Gamma}2^{\omega(x)}
\quad\text{and}\quad
\sum_y\frac{\tau(y)}{\phi(y)},
\tag{928.16}
\]

followed by the positive restoration factors

\[
\sum_{A\mid N}\frac1A,
\quad
\sum_t\frac1t,
\quad
\sum_c\frac1c,
\quad
\sum_v\frac1{v\phi(v)},
\quad
\sum_g\frac1{g^2},
\quad
\sum_w\frac{\tau(w)}{w\phi(w)}.
\tag{928.17}
\]

The essential reduced-frequency cutoff is

\[
X_\Gamma=\frac{J}{\Gamma}L^{-B},
\qquad \Gamma=Avg.
\tag{928.18}
\]

The reciprocal \(1/\Gamma\) is what keeps the target/projector/lift restoration logarithmic or absolutely convergent.

Now multiply every exact outer state by an arbitrary shell-family indicator

\[
0\le 1_{\omega\in\mathcal F}\le1.
\tag{928.19}
\]

After (928.15), the proof already works with nonnegative majorants. The new indicator therefore only deletes terms. There is no use of cancellation between distinct \(A,t,c,v,g,w,D\) labels in the restoration stage.

Hence the G789 estimate is hereditary:

\[
\boxed{
\mathcal S_B(\mathcal F)\ll_RQ^2L^{-R}
}
\tag{928.20}
\]

for every shell-defined \(\mathcal F\), with the same type of fixed \(B=B(R,\mathrm{cell})\).

This conclusion is stronger and more precise than merely saying “restriction cannot hurt”: it identifies the point in the proof at which positivity has already been taken and proves that the restriction is inserted before only monotone restoration operations remain.

**Status:** `proved consequence of frozen G789 proof architecture`.

---

## 5. Restoration scale and the first repair

G874 says there is “no \(\tau(D)\) loss.” The hostile reading must distinguish two different restoration layers.

### Layer A: the new G874 projection

At this layer there is literally only

\[
\mathcal H_B=\mathcal C^\circ-\mathcal S_B.
\]

There is no summation of absolute values over active coordinates. Therefore **no new factor depending on the number of divisors of \(D\)** is generated here.

### Layer B: the pre-existing coherent shell theorem

Frozen G790/G826 derives its shell theorem only after the coherent primitive-projector contraction. The exact divisor-shell coefficient mass is

\[
\sum_{d\mid r}\frac1{\phi(r/d)}
=
\frac r{\phi(r)}.
\tag{928.21}
\]

This is much smaller than a naive \(\tau(r)\) restoration and is certified by the exact coherent contraction, but it is still a real pre-existing outer restoration factor. Standard squarefree estimates may also be recorded as \(Q^{o(1)}\).

Therefore the wording promoted from G928 is:

> **The G874 hard/coherent/small projection introduces no new active-divisor \(\tau(D)\) loss. The already-certified coherent-shell theorem retains its own \(r/\phi(r)\), fixed-logarithmic and \(Q^{o(1)}\) restoration factors.**

This is the sharp statement supported by the ledger.

**Status:** `wording repair; no mathematical failure`.

---

## 6. Can the G826 shell theorem be restricted to composite D?

Yes, at shell level.

G826's exact bridge identifies the G790 divisor shell with the whole true incidence modulus

\[
D=D_{\rm incidence},
\tag{928.22}
\]

not with the later active divisor \(x\). The G790/G794 analytic estimate is applied to the coherent \(D\)-shell before the active split. Primality of \(D\) is not used in the local arbitrary-modulus prime-Kloosterman theorem; it was introduced later in G826 only to ensure that the centered active expansion has a unique nonprincipal state \(x=D,y=1\).

For composite \(D\), uniqueness is lost, but the shell-level theorem remains a statement about the whole coherent shell. Restricting the post-contraction shell restoration to squarefree composite \(D\) only removes nonnegative terms from the already positive outer shell majorant. Hence the coherent shell estimate remains valid on the composite restriction.

What does **not** follow is a bound on one selected active \(x\). G928 preserves the distinction:

\[
\text{coherent shell restriction to composite }D:
\quad \textbf{PASS},
\]

while

\[
\text{termwise projection to one active }x:
\quad \textbf{NOT PROVED}.
\]

**Status:** `G874 composite shell restriction PASS`.

---

## 7. The second repair: the exact surviving power

On the clean slice

\[
A=t=c=g=w=1,
\qquad q=vD\asymp Q,
\qquad \Gamma=v,
\tag{928.23}
\]

G826 uses the shell condition

\[
\phi(v)D^\kappa\ge HQ^{\eta_0},
\tag{928.24}
\]

with

\[
\kappa=\frac{29-5\sqrt{33}}{160}
=0.001732417\ldots,
\qquad
\eta_0=\frac\kappa4.
\tag{928.25}
\]

The convenient exponent range in G826 is obtained after using the standard lower bound

\[
\phi(v)\gg vQ^{-o(1)}.
\tag{928.26}
\]

Accordingly, when the range is written purely as a condition on \(D\) using \(vD\asymp Q\), the resulting restored gain should be understood as

\[
Q^{-\eta_0+o(1)},
\tag{928.27}
\]

not as a literal uniform \(Q^{-\eta_0}\) with no subpower factor.

This does not damage G874. Choose any fixed

\[
0<\delta<\eta_0.
\tag{928.28}
\]

For sufficiently large \(Q\), (928.27) is \(O(Q^{-\delta})\). A fixed power beats every prescribed fixed negative logarithm, so the subtraction theorem still gives (928.6).

The promoted clean range may therefore retain G826's displayed exponent window

\[
P^{3/4}\le D
\le
Q^{(2-2\beta-\eta_0)/(1-\kappa)},
\tag{928.29}
\]

provided the theorem is phrased as a fixed-power saving **after the standard \(Q^{o(1)}\) restoration**, rather than attaching the exact exponent \(\eta_0\) to the final normalized bound.

**Status:** `minor exponent-ledger wording repair; component theorem survives`.

---

## 8. Sign and one-count chronology

G928 reconstructs the sign chronology and finds no reuse.

1. The pre-Poisson shell carries the physical primitive/projector sign \(\mu(v)\mu(D)\), together with inherited target/numerator signs.
2. Mask-aware \(h\)-Poisson creates the Ramanujan lift sign \(\mu(w)\). This is a new sign and is not an old lift-Möbius sign reused.
3. Centering does not create a new sign.
4. The exact active split rewrites the existing shell sign once:
   \[
   \mu(D)=\mu(x)\mu(y).
   \tag{928.30}
   \]
5. G826 spends coherent shell cancellation only on the whole shell aggregate. It is not reapplied independently to the active descendants.
6. G789 spends reduced-frequency mean-zero only on the small-active projection, after which its restoration is positive.
7. G874/G928 form \(\mathcal H=\mathcal C-\mathcal S\) and take one final triangle inequality between two already-certified signed aggregates.

No product of the two gains is claimed. The final error is the sum

\[
Q^{-\delta}L^{O(1)}+L^{-R}.
\tag{928.31}
\]

No sign is invoked after the stage at which that sign has been erased by positivity.

**Status:** `sign/one-count audit PASS`.

---

## 9. Primary-source status audit

G928 does not introduce a new external theorem, but the positive G826 shell estimate ultimately relies on the same Korolev--Changa theorem audited in G790/G794. G928 rechecked the current MathNet primary record and full-text article on 2026-09-01.

Primary source:

M. A. Korolev and M. E. Changa, **New Estimate for Kloosterman Sums with Primes**, *Matematicheskie Zametki* 108:1 (2020), 94--101; English translation *Mathematical Notes* 108:1 (2020), 87--93. DOI `10.4213/mzm12693`; English DOI `10.1134/S0001434620070081`.

Current MathNet record:

`https://www.mathnet.ru/eng/mzm12693`

The current record still presents the work as the ordinary published article, with full text available. No withdrawal or erratum/correction notice was displayed on the checked record.

The full-text Theorem 1 states for arbitrary integer \(q\), fixed

\[
0<\delta<1/100,
\qquad
0<\varepsilon\le1/6,
\]

and

\[
q^{1/2+\varepsilon}\le X\le q^{3/2}
\]

that

\[
T_q(X)\ll Xq^\delta\Delta,
\]

with the same printed five branches and

\[
\alpha=\frac{29-5\sqrt{33}}8
\]

used by G790/G794. The paper explicitly notes that \(q\) is arbitrary and need not be prime.

Therefore the external theorem interface required by the G826 composite shell theorem remains source-legal.

**Status:** `primary-source current-status recheck PASS`.

---

## 10. Independent finite diagnostics

`outputs/G928/CHECKER.py` uses exact rational arithmetic and independently tests:

1. the squarefree active-subset identity (928.7);
2. genuine composite fanout into multiple active divisors;
3. the exact projection identity \(\mathcal H=\mathcal C-\mathcal S\) for many thresholds;
4. the clean passive complement identity \(q/(vx)=y\);
5. equivalence of the clean hard effective-active threshold with a small passive complement in exact synthetic states.

The checker deliberately never replaces the signed hard projection by a sum of absolute active coordinates.

Finite checks are diagnostic only. The analytic heredity theorem is proved from the monotone restoration architecture of frozen G789, not by computation.

Existing G874 and G826 diagnostics were also rerun during the hostile audit and passed. A subsequent attempt to rerun G789's checker encountered a Local Shell connector HTTP 502 before execution; this is a transport failure, not a mathematical counterexample. G928 therefore relies on the frozen/hash-valid G789 result plus direct inspection of its proof architecture for the analytic heredity claim.

---

## 11. Promoted theorem

### Theorem 11.1 — audited composite hard-projection transfer

Let \(\mathcal F\) be any exact shell-defined family of frozen G789/G826 states at one fixed sufficiently large adversarial even target \(N\). Suppose the frozen coherent shell theorem gives, after its certified fixed-logarithmic and \(Q^{o(1)}\) restoration,

\[
\mathcal C^\circ(\mathcal F)
\ll
Q^2Q^{-\delta}L^{C}
\tag{928.32}
\]

for some fixed \(\delta>0\) and fixed \(C\).

Then for every fixed \(R>0\) there is a fixed \(B=B(R,C,\mathrm{cell})\) such that the complementary G789 hard-active projection satisfies

\[
\boxed{
\mathcal H_B(\mathcal F)
=O_R(Q^2L^{-R}).
}
\tag{928.33}
\]

The proof is the exact identity

\[
\mathcal H_B=\mathcal C^\circ-\mathcal S_B,
\]

the hereditary G789 estimate

\[
\mathcal S_B\ll_RQ^2L^{-R},
\]

and one final triangle inequality.

The theorem introduces no sum over \(|\mathcal A_D(x)|\), hence no new active-divisor \(\tau(D)\) factor. It controls the aggregate hard-active projection, not any prescribed coordinate \(x\).

### Corollary 11.2 — clean composite component

On the clean slice \(A=t=c=g=w=1\), restrict G826's coherent-saving range to squarefree composite \(D\). Then, after the standard shell restoration and for any fixed \(R\), all hard descendants satisfying

\[
vx>JL^{-B}
\tag{928.34}
\]

have aggregate contribution

\[
O_R(Q^2L^{-R}).
\tag{928.35}
\]

Since \(q=vxy\asymp Q\), every such descendant has

\[
y=\frac q{vx}\ll HL^B.
\tag{928.36}
\]

This is a genuine squarefree composite-\(D\) corrected hard-collar deletion.

---

## 12. Claim ledger

| Claim | G928 verdict |
|---|---|
| `hard = centered coherent - effective-small` | **PASS / exact** |
| partition performed before positivity | **PASS** |
| G826 shell saving may be assigned to each active `x` | **NO** |
| G789 small-active theorem hereditary under shell restriction | **PASS / proved from positive restoration architecture** |
| restriction to composite `D` preserves the shell-level G826 estimate | **PASS** |
| projection introduces `sum_{x|D}|A_D(x)|` | **NO** |
| projection introduces a new `tau(D)` loss | **NO** |
| there are no divisor/subpower restoration factors anywhere in the parent theorem | **NO / wording repaired** |
| G790 coherent shell coefficient mass remains `r/phi(r)` | **YES / inherited exact restoration** |
| clean exponent statement should retain `Q^{o(1)}` from `phi(v)` restoration | **YES / repair** |
| fixed power remains after that repair | **YES** |
| arbitrary-fixed-log hard projection follows | **YES** |
| clean squarefree composite G826 range yields aggregate hard-collar deletion | **VERIFIED WITH REPAIRED WORDING** |
| one prescribed composite active `x` is bounded | **NO** |
| composite shells outside G826 coherent-saving region are deleted | **NO** |
| full M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing reusable statement

> **G928 hostile audit of G874: PASS WITH TWO WORDING REPAIRS.** Frozen G789 gives the exact signed active vector `C_D^circ=sum_{xy=D,x>1} A_D(x)`. Splitting by the corrected effective-active threshold `Gamma x<=J L^-B` gives exact complementary aggregates `S_B` and `H_B`, hence `H_B=C^circ-S_B` before positivity. G789's small-active theorem is hereditary under any outer shell restriction because after exact reduced-frequency mean zero its restoration is entirely by positive divisor/harmonic/Euler majorants; an outer indicator only deletes terms. Thus on the same shell family `S_B<<_R Q^2L^-R`. If frozen G826 gives a coherent shell fixed power, then one final triangle inequality gives `H_B=O_R(Q^2L^-R)`. No `sum_{x|D}|A_D(x)|` occurs, so the transfer introduces no new active-divisor `tau(D)` loss. The wording must nevertheless retain the pre-existing coherent-shell `r/phi(r)`, fixed-log and `Q^{o(1)}` restoration; similarly the clean G826 power after replacing `phi(v)` is best written `Q^{-eta0+o(1)}`, which still contains a fixed power and therefore beats every fixed logarithm. G826's shell theorem may be restricted to squarefree composite `D` because primality was used only later for uniqueness of the active coordinate, not in the arbitrary-modulus shell estimate. Consequently the clean composite G826 range has a verified aggregate hard-collar deletion `vx>J L^-B`, equivalently `y=q/(vx)<<HL^B`. No termwise theorem for one composite active `x` follows. M2 and binary Goldbach remain open.
