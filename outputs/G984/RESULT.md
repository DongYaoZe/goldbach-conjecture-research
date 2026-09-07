# G984 RESULT — canonical U1 closure audit after Wave36

Date: 2026-09-01
Durable logical session: `s_a82eff4da184e056af258234`

## Verdict

\[
\boxed{\textbf{PASS WITH ONE SCOPE REPAIR — THE WAVE36 U1 FRONTIER HAS A CANONICAL NONOVERLAPPING FORM.}}
\]

The requested Wave36 integration is valid, but only after keeping **two independent labels** visible:

1. the residual-family label (`prime residual`, i.e. `Omega(r)=1`, versus the squarefree `Omega(r)=7` Irving family); and
2. the beta regime (`9/16<beta<4/7`, the exact `beta=4/7` Irving endpoint, or `4/7<beta<7/12`).

With those labels retained, there is no hidden overlap.  The canonical maintained frontier is:

### Prime-residual strict cells

For every fixed compact prime-residual U1 equality cell

\[
K\Subset(9/16,7/12),
\]
G820/G922 give the exact algebraic decomposition

\[
\boxed{
\mathcal U_{\rm pr,K}
=\mathcal A_0+\mathcal A_1+\mathcal B.
}
\tag{984.1}
\]

Here `A0` is the constant Stage-A local-density mode, `A1` is the centered/nonconstant Stage-A mode, and `B` is the singular-series-centered physical Stage-B discrepancy.  Wave36 closes the latter two independently:

\[
\boxed{
|\mathcal A_1|
\ll Q_0P L^{-4}H^{-1/20+o(1)}+Q_0P L^{-4-A}
}
\tag{984.2}
\]
by the repaired G915 theorem and independent strict-blind G916 duplicate, and

\[
\boxed{
|\mathcal B|
\ll Q_0P L^{-4-\delta_B}
}
\tag{984.3}
\]
by G861+G913, with G920 major-main compatibility and G921 minor-arc support.

Since `H=N^{beta-1/2}` is a fixed positive power of `N` on a compact strict cell, (984.2) gives a fixed negative logarithm.  Therefore for some cell-dependent fixed `delta_K>0`,

\[
\boxed{
\mathcal U_{\rm pr,K}
=\mathcal A_0
+O_K\!\left(Q_0P L^{-4-\delta_K}\right).
}
\tag{984.4}
\]

Thus the **only prime-residual strict-cell survivor is A0**.

The literal survivor is G917's fixed-target resonant scalar

\[
\boxed{
\mathcal A_0(N)
=\sum_{(e,c)\in\mathcal K_N}
\bigl(\mathfrak A_E(c)-1\bigr)\mathcal X_{e,c}(N),
}
\tag{984.5}
\]
where

\[
\boxed{
\mathcal X_{e,c}(N)
=\sum_j\int
\mathcal C_{j,1}(ea_1;r_1p_1)
\overline{\mathcal C_{j,2}(ea_2;r_2p_2)}
\,e\!\left(-\frac{Nec}{r_1r_2p_1p_2}\right)
\,d\nu^{\rm phys}_{j,e,c,N},
}
\tag{984.6}
\]
subject to the exact determinant shell

\[
a_2r_1p_1-a_1r_2p_2=cn.
\tag{984.7}
\]

No unused physical Mobius, `kappa`, or root-number sign remains available in (984.5)--(984.7).  G918/G919/G922 show that ordinary gauge recombination or resonant-major reconstruction does not algebraically cancel this term.

### Squarefree Omega(r)=7 Irving family

This family is physically disjoint from the prime-residual Stage-A/B family.  Its current canonical beta decomposition is

\[
\boxed{
\mathcal U_{7}
=\mathcal U_{7,<}
+\mathcal U_{7,=}
+\mathcal U_{7,>}.
}
\tag{984.8}
\]

The three top-level terms are disjoint by beta regime:

- `U_{7,<}`: unrestricted squarefree `Omega(r)=7`, `9/16<beta<4/7`;
- `U_{7,=}`: the full unrestricted squarefree `Omega(r)=7` family at the exact endpoint `beta=4/7`;
- `U_{7,>}`: `4/7<beta<7/12`.

The statuses are exact:

\[
\boxed{\mathcal U_{7,<}=o(N/L)}
\tag{984.9}
\]
with fixed power saving on every compact substrip by G912.  Inside the endpoint family `U_{7,=}`, every deterministic component consisting of seven primes in seven fixed prescribed positive-power windows satisfies

\[
\boxed{\mathcal U_{7,=}^{\rm pres}=o(N/L)}
\tag{984.10}
\]
by the independent endpoint theorems G909 and strict-blind G910.  This is a **component theorem inside** `U_{7,=}`, not a separate top-level summand.  The whole endpoint remains

\[
\boxed{\mathcal U_{7,=}\ \text{OPEN}}
\tag{984.11}
\]
because G911 proves that the current positive Vaughan--Irving interface does not coherently recover the six scale degrees at the unrestricted endpoint; in particular, positive restoration over the growing scale partition consumes the endpoint logarithmic margin and subpower-scale configurations are not covered by the fixed-positive-power window hypothesis.  Finally

\[
\boxed{\mathcal U_{7,>}\ \text{OPEN}}
\tag{984.12}
\]
with no nonempty post-`4/7` deletion interval certified by G923.

The important scope repair is therefore:

\[
\boxed{
\text{“beta=4/7 endpoint closed” is false without the prescribed-window qualifier.}
}
\tag{984.13}
\]

The promoted endpoint statement is only the component theorem `U_{7,=}^{pres}` inside the still-open full endpoint `U_{7,=}`.  Adding “prescribed endpoint + unrestricted endpoint” as two top-level summands would double count.  The canonical top-level partition is instead the disjoint beta partition (984.8), with the prescribed theorem recorded as an internal endpoint subcomponent result.

---

## 1. Dependency/status gate

G984 was executed after the Wave36 parent syntheses Route419, Route420 and Route425 were already present.  Every project RESULT used positively below was independently rehashed and had a matching `RESULT.sha256` sidecar:

- G909: `f2318ba20d05e362371472c5653dc464484e08a2ee13c031f1d7042c1a115537`;
- G910: `1b6d8f174290fe0ecb4f0acbaaa81c055913798cbac751a8af698f348217c03c`;
- G911: `e18ff922a54b989a5945c0d7b7a23128230bdb34071ba94603449026ad12f507`;
- G912: `e9d589cd84454a9891bffae1348ddd5c8d7639d7e570fd9deaf48836293d3d31`;
- G913: `57930428ff618cbce420d9ce1bc57fd5b9e584c3844f87810372aa90c5a5c287`;
- G915: `961f9c6d6e919a7e8e73e5b6007982a353bf27da354c66909faa77934abb3bb3`;
- G916: `d597b9a3e2638f5a46bf08ef5c869e7d6b9977cfe46a353c6dc309fcc0e6f68f`;
- G917: `4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5`;
- G920: `427a7fcd6956684890487717f6c809999a0dc368e9356a5c7e8cf2f64b0a8682`;
- G921: `a201233233b3b3e74683355d7f6aef90cf26a6842f4881db225f3a885f13ba68`;
- G923: `d5b5ff1449fe52bb05923e7fad16c39d256efef2b47e15a462b9afdb758b6d69`.

The controlling Wave36 syntheses were also read directly:

- Route419 SHA-256 `b222d8b057da89c3df68177279d6f5989339bbeabed0289096b6596ebd1ba594`;
- Route420 SHA-256 `d96d2627e6a16a621e6da88a26e1783cb6a6dffd20887473596c6b4b99658e37`;
- Route425 SHA-256 `63c06e6a5718c11852a1aed2e3cc7d362a3eb57728e51e1205f3bf034984bcce`.

At the G984 dependency gate, task files G971--G983 existed but their output directories did not contain `RESULT.md`.  None of those unfinished/missing sibling conclusions is used positively here.  This is important especially for G978/G979/G980/G981/G982/G983: their task objectives describe exactly the endpoint/post-`4/7`/A1/A0 frontier, but G984 does not infer their conclusions from their prompts.

No new external theorem is imported positively by G984.  G984 uses only frozen project theorems whose primary-source obligations were discharged in their own proofs, plus exact algebra/set-theoretic integration.  Hence there is no new external correction/withdrawal audit to attach in this child.

Task G984 SHA-256: `b34a0ea4c13d5471feb3a59a9ba36e479dd3fe260c984a84f979ccd2e0988e0f`.

Protocol SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

---

## 2. Exact prime-residual Stage-A/B decomposition

Fix one adversarial sufficiently large even `N` and one compact strict prime-residual U1 equality cell.  Put

\[
L=\log N,\quad Q_0=N^{1/2},\quad P=N^\beta,
\quad H=P/Q_0,
\quad 9/16<\beta<7/12.
\tag{984.14}
\]

Let `omega` range over the exact physical one-count atoms on one bounded nonzero quotient fibre `c`.  Let

- `W_omega` be the exact signed/complex physical coefficient before the relevant positivity steps;
- `I_omega` be the exact affine prime incidence;
- `V_{E,omega}` be the matching conditioned Archimedean/uniform model;
- `S_{E,omega}` be the conditioned affine singular series;
- `A_E(c)` be the constant primitive-material projection of `S_E` on the fixed quotient fibre.

Then G820/G922 give the coefficientwise identity

\[
I_\omega-V_{E,\omega}
=\bigl(A_E(c)-1\bigr)V_{E,\omega}
+\bigl(S_{E,\omega}-A_E(c)\bigr)V_{E,\omega}
+\bigl(I_\omega-S_{E,\omega}V_{E,\omega}\bigr).
\tag{984.15}
\]

After multiplying by `W_omega` and summing the exact one-count family, define

\[
A_{0,c}
=\bigl(A_E(c)-1\bigr)
\sum_{\omega:c}W_\omega V_{E,\omega},
\tag{984.16}
\]

\[
A_{1,c}
=\sum_{\omega:c}W_\omega
\bigl(S_{E,\omega}-A_E(c)\bigr)V_{E,\omega},
\tag{984.17}
\]

\[
B_c
=\sum_{\omega:c}W_\omega
\bigl(I_\omega-S_{E,\omega}V_{E,\omega}\bigr).
\tag{984.18}
\]

Thus

\[
\boxed{U_c=A_{0,c}+A_{1,c}+B_c}
\tag{984.19}
\]
is an exact identity before any estimate.  Summing the `O(1)` physical quotient/gcd fibres yields (984.1).

There is no overlap among the three terms: their multipliers add exactly to `I-V`.  In particular `A1` is not a subset of Stage B and Stage B is not an alternative definition of `A1`.  The gauge-transposition identity of G922 can move displayed copies of `A0` between the two brackets, but it preserves the total and creates no new cancellation.  For the canonical Wave36 ledger G984 keeps the original singular-series gauge (984.15), because G913 and G915/G916 prove precisely the `B` and `A1` estimates in that gauge.

**Classification:** exact algebra from frozen project inputs.

---

## 3. Stage B is genuinely closed, not merely interface-clean

A hidden bookkeeping risk would be to use G861 alone.  That would be insufficient: G861 only proves the physical hard-`n` selector has the correct coefficient type.

Wave36 closes the full chain:

1. G861 returns to the literal packet and proves there is no positive-density discontinuous moving hard-`n` selector.  Apart from the singleton `1_{n|N}`, the hard coordinate is `Lambda(n)` times controlled smooth/BV data.
2. G913 carries that coefficient through the full G724/G752 theorem and obtains
   \[
   |B|\ll Q_0P L^{-4-\delta_B}.
   \]
3. G920 repairs the short-prime normalization by inserting the exact factors `1/log p_i` in the theorem-facing short-prime coordinates and proves that the major singular integral/series reconstructs the Route342/G671 physical main.
4. G921 independently supplies the physical minor-arc theorem at arbitrary fixed logarithmic precision.

Therefore there is no hidden Stage-B major/main-functional residue left to be counted again in `A0` or `A1`.

The exceptional singleton hard-prime layer `1_{n|N}` is already power-small in the Stage-B theorem and is not a fourth positive-density family.

**Classification:** frozen project theorem integration.

---

## 4. The repaired A1 theorem is promotion-grade

A second hidden risk is to quote G865 literally.  G915 proved that one sentence in G865 was false: an integer-size cutoff `d_i<=D` does not itself factor as an Euler product.  The repair is to compare the finite truncated divisor coefficient to the full absolutely convergent divisor/Euler coefficient, with mismatch

\[
\ll L^C D^{-1/2}.
\]

Taking

\[
D=H^{1/10}
\]
returns the same binding gain

\[
D^{-1/2}=H^{-1/20}.
\]

This gives (984.2).  G916 reconstructs the same centered Stage-A mechanism under a strict-blind fence and independently certifies a fixed-power saving.  Therefore the theorem used in G984 is the **repaired G915/G916 theorem**, never the refuted literal cutoff-factorization sentence from G865.

Since `beta-1/2` is bounded below by a fixed positive number on each compact strict cell, the factor `H^{-1/20+o(1)}` dominates every fixed negative logarithm after shrinking the fixed power margin.  Thus A1 is genuinely negligible at the parent scale.

**Classification:** frozen repaired theorem + strict-blind duplicate.

---

## 5. A0 is not canceled by the closed pieces

Once (984.2) and (984.3) are inserted into the exact identity (984.1), the only possible strict prime-residual main is A0.  Three frozen no-go results prevent a bookkeeping cancellation from being mistaken for a theorem:

- G918: the Poisson/Ramanujan resonant modes reassemble the constant projection rather than annihilate it;
- G919: even before the Archimedean Stage-A volume projection, the resonant divisor major arcs reconstruct the same `A_E(c)-1` contribution;
- G922: a one-parameter gauge can transpose A0 between Stage A and Stage B, but any correct Stage-B asymptotic reinstates exactly the missing A0 local main.

Therefore the statement

\[
\mathcal U_{\rm pr,K}=A_0+\text{small}
\]
is not merely the consequence of choosing a convenient centering convention.  It is invariant under the audited gauge manipulations at the target scale once the physical prime main is restored correctly.

G917 then literalizes A0 as (984.5)--(984.7).  Its orientation involution gives

\[
\mathcal X_{e,-c}=\overline{\mathcal X_{e,c}},
\qquad
\mathfrak A_E(-c)-1=\mathfrak A_E(c)-1\in\mathbb R,
\]
so paired orientations contribute twice a real part.  They do not cancel antisymmetrically.

**Classification:** exact algebra + frozen project no-go theorems.

---

## 6. Residual-family separation: the essential scope repair

The phrase “only strict-cell survivor is A0” can be misread as a theorem about every U1 residual anatomy.  That wording is too broad.

The Stage-A/B packet in G913/G915/G917 is the **prime-residual** family.  Its residual is prime, hence

\[
\Omega(r)=1.
\]

The G909/G910/G911/G912 Irving family is instead squarefree with

\[
\Omega(r)=7.
\]

These families are disjoint exactly, not merely asymptotically:

\[
\boxed{\{\Omega(r)=1\}\cap\{\Omega(r)=7\}=\varnothing.}
\tag{984.20}
\]

Consequently:

- the G912 unrestricted strict-interior deletion is **not** an alternative proof of prime-residual A0;
- the prime-residual A0 survivor is **not** a counterexample to G912;
- the beta=`4/7` prescribed-J endpoint theorem says nothing about prime-residual A0 at the same numerical beta;
- Stage A/B does not fill the unrestricted Omega=7 endpoint gap.

This residual label is the main bookkeeping repair required for a canonical parent statement.

---

## 7. Exact endpoint bookkeeping

At `beta=4/7`, let `R_7^{end}` denote the full unrestricted squarefree seven-prime endpoint family.  Any deterministic prescribed-seven-window component `R_{7,J}^{pres}` appearing in G909/G910 satisfies

\[
R_{7,J}^{pres}\subset R_7^{end}.
\tag{984.21}
\]

For one fixed such component one may of course form the literal disjoint set partition

\[
R_7^{end}=R_{7,J}^{pres}\ \dot\cup\ (R_7^{end}\setminus R_{7,J}^{pres}),
\tag{984.22}
\]

but this is **not** the analytic endpoint closure theorem.  G909/G910 close the fixed prescribed component; G911 leaves the full endpoint open because the unrestricted family requires coherent control over a growing six-dimensional scale partition, and the known endpoint logarithmic margin is lost under positive cell restoration.  Some endpoint configurations also contain subpower residual-prime scales and are outside the fixed-positive-power prescribed-window hypothesis.

Thus the correct maintained statement is: the full endpoint `U_{7,=}` is one open top-level family with many individually controlled prescribed subcomponents.  One must **not** write

\[
U_{endpoint}=U_{prescribed}+U_{unrestricted},
\]

because the first object is contained in the second.  This is the genuine overlap trap found by G984.

---

## 8. Post-4/7 family

For

\[
4/7<\beta<7/12,
\]
G923 proves an exact additive-reciprocity reorientation of the terminal U1 atom,

\[
e_n(-Nh\overline q)e(Nh/(nq))=e_q(Nh\overline n),
\]
but none of the audited Irving/Vaughan, Bettin--Chandee, Shen, or direct completion interfaces gives a nonempty certified deletion interval in this strip.  Its certified post-`4/7` gain is therefore empty.

Hence the post-`4/7` residual family must stay explicitly separated from the prime-residual A0 statement.  It is a different theorem wall, not part of A0.

The Wave36 parent synthesis Route425 records exactly these surviving U1 fronts: A0, the unrestricted Omega=7 endpoint, and the post-`4/7` regime.

---

## 9. Boundary guardrails

All “strict-cell” theorems used above are compact-open statements.  They do not claim the outer equality-strip boundaries by continuity.

In particular:

- G912 does not claim `beta=9/16`;
- G923 concerns the open post-wall strip `4/7<beta<7/12` and not `beta=7/12`;
- G913/G915/G916 are stated on compact strict prime-residual cells.

Therefore a global parent theorem that explicitly includes either outer boundary must retain its pre-existing boundary/equality-cell decomposition.  G984 does not create a new boundary theorem by taking limits.

This is not a new Wave36 survivor inside the strict cells; it is a scope guardrail preventing accidental endpoint promotion.

---

## 10. Canonical parent-facing decomposition

Modulo the already-maintained pre-Wave36 U1 families which Route425 does not list as live, the current U1 frontier can be stated canonically as

\[
\boxed{
\mathcal U_1^{\rm live}
=
\mathcal A_0^{\rm pr,strict}
+\mathcal E_{7,=}^{\rm unrestricted}
+\mathcal E_{7,>4/7}
+\mathcal E_{\rm outer\ boundary},
}
\tag{984.23}
\]
where the last term is included only if the parent global statement includes the outer non-strict boundaries.

More explicitly, the strict prime-residual packet satisfies

\[
\boxed{
\mathcal U_{\rm pr,strict}
=\mathcal A_0^{\rm pr,strict}
+O(Q_0P L^{-4-\delta}),
}
\tag{984.24}
\]
while the unrestricted squarefree seven-prime family satisfies

\[
\boxed{
\begin{array}{rcl}
9/16<\beta<4/7 &:& \text{CLOSED with fixed power saving},\\[2mm]
\beta=4/7,\ \text{each fixed prescribed seven-window component} &:& \text{CLOSED},\\[2mm]
\beta=4/7,\ \text{full unrestricted endpoint} &:& \text{OPEN},\\[2mm]
4/7<\beta<7/12 &:& \text{OPEN}.
\end{array}
}
\tag{984.25}
\]

This is the exact meaning of the Wave36 slogan:

\[
\boxed{
\textbf{Stage B closed + repaired A1 closed => A0 is the sole prime-residual strict-cell obstruction,}
}
\]

with the unrestricted endpoint and post-`4/7` Irving families carried separately.

---

## 11. Hidden-overlap / missing-family audit

| Candidate bookkeeping defect | G984 verdict |
|---|---|
| Treat prime residual and Omega=7 as same family | **INVALID; disjoint by Omega(r)** |
| Add prescribed beta=4/7 endpoint and unrestricted endpoint as separate top-level summands | **DOUBLE COUNTS; prescribed is an internal subcomponent of the unrestricted endpoint** |
| Use G861 alone as Stage-B closure | **INVALID; requires G913/G920/G921 integration** |
| Quote G865 cutoff factorization literally | **INVALID; use repaired G915 + blind G916** |
| Count A1 again inside Stage B | **INVALID; exact multipliers in (984.15) are disjoint additive pieces** |
| Cancel A0 by changing centering gauge | **INVALID; G919/G922 reconstruct it** |
| Reuse residual Mobius/root-number sign in A0 | **INVALID; chronology exhausted before A0** |
| Promote unrestricted beta=4/7 from prescribed endpoint theorem | **INVALID** |
| Promote beta>4/7 by continuity or reciprocity alone | **INVALID; G923 range empty** |
| Use G971--G983 prompt objectives as evidence | **INVALID; no RESULT.md at G984 gate** |
| Hidden positive-density Stage-B hard-n selector | **NO; G861/G913 close it, singleton n|N is exceptional** |
| New strict prime-residual survivor besides A0 | **NONE FOUND** |
| Outer beta boundaries automatically included | **NO; retain separate boundary labels if globally needed** |

Thus no unaccounted **Wave36 strict prime-residual** family remains.  The only qualification is that “only A0” must never be promoted to an untagged whole-U1 statement.

---

## 12. Diagnostics

`outputs/G984/CHECKER.py` performs finite diagnostic checks that:

- the beta regimes `pre-4/7`, exact `4/7`, and `post-4/7` are pairwise disjoint;
- `Omega(r)=1` and `Omega(r)=7` residual labels are disjoint;
- an endpoint family is exactly partitioned into a prescribed subset and its complement;
- the exact algebra `U=A0+A1+B` and `U=A0+(A1+B)` is internally consistent on random complex test values;
- the Hermitian orientation pair contributes `2*kappa*Re X`, not cancellation.

These computations are diagnostic only; all promoted mathematical statements are exact algebra or frozen project theorems.

---

## 13. Claim ledger

| Claim | Status |
|---|---|
| Exact `U=A0+A1+B` on prime-residual strict cell | **proved algebra / frozen G820-G922 input** |
| Physical Stage B | **CLOSED, frozen G913 with G920/G921 support** |
| Centered Stage-A A1 | **CLOSED after G915 repair; independently duplicated by G916** |
| Prime-residual strict cell reduces to A0 + small | **PROVED integration** |
| Literal A0 scalar (984.5)-(984.7) | **frozen G917 exact formula** |
| A0 algebraically cancels with closed pieces | **NO** |
| Unrestricted Omega=7, `9/16<beta<4/7` | **CLOSED, frozen G912** |
| Prescribed-window Omega=7 endpoint `beta=4/7` | **CLOSED, frozen G909/G910** |
| Unrestricted Omega=7 endpoint | **OPEN globally; fixed prescribed-window subcomponents are CLOSED inside it** |
| Post-`4/7` U1 Irving family | **OPEN; G923 gives no nonempty deletion interval** |
| Whole U1 | **OPEN** |
| Binary Goldbach | **OPEN** |

---

## Final conclusion

G984 confirms the Wave36 parent slogan after repairing its scope.

The prime-residual nonzero-shift strict U1 packet has the exact decomposition

\[
\mathcal U_{\rm pr}=A_0+A_1+B.
\]

Stage B is now a complete physical theorem, not merely a coefficient-interface claim, and the centered Stage-A `A1` theorem survives the G915 cutoff repair with an independent G916 blind duplicate.  Hence on every compact strict prime-residual cell

\[
\boxed{
\mathcal U_{\rm pr}=A_0+O(Q_0P L^{-4-\delta}).
}
\]

No other strict prime-residual survivor exists in the audited ledger.

The full U1 statement is nevertheless not closed.  The squarefree `Omega(r)=7` family is separately closed only on `9/16<beta<4/7`; at `beta=4/7` only prescribed-window components are promoted while the full unrestricted endpoint remains open as a coherent-union problem; and no fixed post-`4/7` interval is currently deleted.  These are separate physical families and must not be folded into A0.

\[
\boxed{\textbf{Canonical Wave36 U1 frontier: A0 + full unrestricted endpoint + post-4/7 family.}}
\]

\[
\boxed{\textbf{Whole U1 remains OPEN. Binary Goldbach remains OPEN.}}
\]
