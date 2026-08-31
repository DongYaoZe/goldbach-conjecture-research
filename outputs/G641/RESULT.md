# G641 RESULT — exact common-k determinant fibre exposes the right spectral target, but no current theorem attaches

Date: 2026-08-31
Durable child: `goldbach-g641-260831`
Logical session: `s_d7cbebf11916072e4a8515da`

## Executive verdict

**NEGATIVE CERTIFICATE FOR CURRENT SPECTRAL/KUZNETSOV ATTACHMENTS, WITH AN INDEPENDENT SELECTOR PROOF AND A SHARPER TWIST-CONDUCTOR GUARDRAIL. Whole M1 remains OPEN. Goldbach remains OPEN.**

Starting from hostile-certified Route289, G641 independently rederived the Route296/G631 determinant-fibre selector and then tested the exact selected fibre against the closest current spectral interfaces.

On a hard determinant-gcd fibre, write

\[
q_j=q_0+a_0j,\qquad B_j=B_0+c_0j,\qquad a_0B_0-q_0c_0=N_0.
\]

For rows `j1,j2`, set `Delta=j2-j1`, `g=(q1,q2)` and `q_i=gq_i'`. The complete determinant fibre

\[
q_2b_1-q_1b_2=N_0\Delta
\]

has the unique parametrization

\[
\boxed{b_1=B_1+q_1'u,\qquad b_2=B_2+q_2'u.}
\]

The original physical common-`k` pair is **exactly**

\[
\boxed{u\equiv0\pmod g,\qquad u=gk.}
\]

Thus

\[
\boxed{1_{g\mid u}=\frac1g\sum_{s\bmod g}e_g(su).}
\]

This selector was proved algebraically and independently finite-checked on 719,686 affine row pairs and more than twelve million projector evaluations.

The main new guardrail is that the apparently small projector modulus is small only in the artificial fibre coordinate. On the fibre,

\[
\boxed{
e_g(su)=e_{q_1}\!\big(s(b_1-B_1)\big)
       =e_{q_2}\!\big(s(b_2-B_2)\big).
}
\]

For every nonzero `s mod g`, the reduced additive conductor in either semiprime coordinate is at least

\[
\boxed{\frac{q_i}{(q_i,s)}\ge \frac{q_i}{g}.}
\]

In the live M1 core this is still `Q K^{-o(1)}` at fixed-power resolution. Moreover `q_i'=q_i/g` need **not** be invertible modulo `g`; a finite audit produced many examples such as `q1=4,q2=6,g=2,q1'=2`. Hence there is no legal shortcut that turns the common-`k` projector into a genuinely low-conductor one-sided semiprime twist.

After direct primary-source audit:

- Blomer--Milićević residue-class Kuznetsov is far outside range on the original affine modulus progression and does not turn the fibre variable `u` into its Kloosterman modulus;
- Assing--Blomer--Li spectralizes one Kloosterman-fraction family but has no source slot for two centered semiprime structures plus both exterior Möbius signs and the common-fibre selector;
- Bettin--Chandee's determinant corollary is a genuine thematic near-match, but it has only two arbitrary coefficient slots while its other two determinant variables must carry smooth derivative-controlled weights; G641 has four indispensable arithmetic structures;
- Blomer--Pascadi 2026 is a fixed-modulus two-array complete-Kloosterman theorem, whereas the G641 packet is a varying affine determinant family with two linked semiprime forms and exterior `mu(q1)mu(q2)`.

No source-legal transformation found here retains all required coordinates and yields a fixed `K^{-delta}`.

The shortest exact missing theorem is therefore not a generic Kloosterman black box but a **determinant-fibre signed covariance estimate**. Define

\[
L_i(u)=B_i+q_i'u,
\]

and, on one complete inherited live state `X`,

\[
\mathcal C_s(X)
=
\sum_{u\in I_X}
W_X(u)e_g(su)
\beta_K^\circ(L_1(u))
\overline{\beta_K^\circ(L_2(u))}.
\]

Then the exact physical covariance is

\[
\mathcal C_{\rm phys}(X)
=
\frac1g\sum_{s\bmod g}\mathcal C_s(X).
\]

A sufficient and essentially minimal global successor theorem is: for some fixed `delta>0`,

\[
\boxed{
\left|
\sum_{X\ {
m live}}
\mu(q_1)\mu(q_2)W_{\rm out}(X)
\frac1g\sum_{s\bmod g}\mathcal C_s(X)
\right|
\ll
A R K^{2-\delta}N^{o(1)}.
}
\]

This is exactly the hostile-certified M1 target expressed in the common-`u` coordinate. A pointwise fibre bound `\mathcal C_{phys}(X)\ll K_RK^{-\delta}` would be stronger than necessary because it would discard the exterior Möbius covariance.

No whole-M1 theorem is claimed.

---

## 1. Exact live M1 normalization

Use the hostile-certified high-determinant-quotient packet

\[
Q=N^{1/2},\qquad A=Q/K,\qquad R=QK^{-o(1)},
\qquad K_R=RK/Q=K^{1-o(1)}.
\]

Large determinant-gcd fibres are already deterministically small, so only

\[
e=(a,r)=K^{o(1)}
\]

can be fixed-power critical. Route289 and its inputs allow the surviving centered semiprime-dependent component to impose:

\[
|\Delta|=|j_2-j_1|=K^{1-o(1)},
\]

low shared physical/conductor gcd and huge lcm, own-unit and cross-unit conditions, no shared physical semiprime prime, and the exact one-count conductor/factor windows.

The physical mean-square target is

\[
\boxed{A R K^2N^{o(1)}}.
\]

Any fixed `K^{-delta}` gain is enough for this component.

The two arithmetic weights that must not be silently removed are

\[
\mu(q_1)\mu(q_2)
\]

and

\[
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)},
\]

where `beta_K^circ` is the true centered prime-times-prime coefficient, not an arbitrary replacement sequence.

---

## 2. Independent proof of the common-k selector

After dividing the determinant-gcd `e`, write

\[
a=e a_0,\qquad r=e r_0,\qquad N=eN_0,
\]

and

\[
q_j=q_0+a_0j,\qquad B_j=B_0+c_0j,
\qquad a_0B_0-q_0c_0=N_0.
\]

For `j1,j2`, define

\[
\Delta=j_2-j_1,\qquad q_i=q_{j_i},\qquad B_i=B_{j_i}.
\]

The determinant equation is

\[
q_2b_1-q_1b_2=N_0\Delta.
\tag{2.1}
\]

The point `(B1,B2)` solves (2.1). Let

\[
g=(q_1,q_2).
\]

Because

\[
q_2-q_1=a_0\Delta
\]

and the primitive affine state has `(a0,q1)=1`,

\[
\boxed{g=(q_1,q_2)=(q_1,\Delta)=(q_2,\Delta).}
\tag{2.2}
\]

In particular `g|Delta` and `g<=|Delta|`.

Write

\[
q_i=gq_i',\qquad (q_1',q_2')=1.
\]

Subtracting the base solution from (2.1) gives

\[
q_2'(b_1-B_1)=q_1'(b_2-B_2).
\]

Coprimality of `q1',q2'` implies a unique `u in Z` satisfying

\[
\boxed{
b_1=B_1+q_1'u,\qquad
b_2=B_2+q_2'u.
}
\tag{2.3}
\]

The original physical common-`k` parametrization is

\[
b_i=B_i+q_i k.
\]

Comparing with (2.3),

\[
\boxed{u=gk.}
\tag{2.4}
\]

Conversely every `u=gk` gives the original pair. Therefore the physical packet is neither the complete determinant fibre nor an arbitrary positive-density subset: it is exactly one residue class modulo `g` in the fibre coordinate.

The normalized additive projector

\[
\boxed{
1_{g\mid u}=\frac1g\sum_{s\bmod g}e_g(su)
}
\tag{2.5}
\]

preserves one-count exactly.

### Finite diagnostic

`CHECKER.py` independently tested:

- 719,686 legal affine row pairs;
- 5,037,802 physical `k -> u=gk` selector instances;
- 12,234,662 additive-projector values.

All passed. These checks are diagnostic only; (2.2)--(2.5) are exact proofs.

---

## 3. Small g is not a low semiprime conductor

There are two distinct facts.

### 3.1 `q_i'` need not be a unit modulo `g`

One must not write `u=\overline{q_i'}(b_i-B_i) mod g` without checking a coprimality condition. It can fail. For example,

\[
(q_1,q_2,g,q_1',q_2')=(4,6,2,2,3),
\]

so `(q1',g)=2`.

The diagnostic found 114,410 tested affine row pairs with `(q1',g)>1` or `(q2',g)>1`.

### 3.2 Exact phase transfer has near-full conductor

No inversion is needed for the correct identity. From `b_i-B_i=q_i'u` and `q_i=gq_i'`,

\[
\boxed{
e_g(su)=e_{q_i}\!\big(s(b_i-B_i)\big).
}
\tag{3.1}
\]

For `s not congruent 0 mod g`, the additive character in the `b_i` coordinate has reduced conductor

\[
\frac{q_i}{(q_i,s)}.
\]

Since `1<=|s|<g`,

\[
(q_i,s)\le |s|<g,
\]

hence

\[
\boxed{
\frac{q_i}{(q_i,s)}>\frac{q_i}{g}=q_i'.
}
\tag{3.2}
\]

On the hard low-shared-gcd packet, `g` is at most a subpower loss at fixed-power resolution, so (3.2) remains a near-`Q` conductor.

This is the key theorem-interface correction supplied by G641:

\[
\boxed{
\text{small projector modulus in }u
\not\Rightarrow
\text{small additive conductor in the semiprime variable}.}
\]

---

## 4. Exact selected-fibre scale

Let `I_X` be the interval of `u` for one inherited outer state `X`, after imposing the two semiprime dyadic windows. Since the physical `k` interval has length `K_R`, the enlarged determinant fibre has

\[
|I_X|\asymp gK_R,
\]

while (2.5) selects `\asymp K_R` physical points.

The normalized projector itself costs no polynomial factor if a future estimate is uniform in `s`: triangle inequality gives

\[
\frac1g\sum_{s\bmod g}|\mathcal C_s|
\le \sup_s|\mathcal C_s|.
\]

Thus `g` is not the principal analytic deficit. The deficit is that nonzero `s` changes the semiprime problem into a near-full-conductor twisted correlation for which the current trace/Kloosterman theorems have the wrong slots.

---

## 5. Blomer--Milicevic residue-class Kuznetsov

Primary source: *Kloosterman sums in residue classes*, Theorem 1 and Corollary 2.

For a fixed residue class of the Kloosterman modulus modulo `q_prog`, the corollary has the characteristic factor

\[
X^{1/2+2\theta}q_{\rm prog}^{1/2}.
\]

Against individual Weil bounds, the paper itself notes nontriviality for fixed Kloosterman arguments only when

\[
q_{\rm prog}\ll X^{(1-4\theta)/3-\varepsilon}.
\]

With `theta=7/64`,

\[
\frac{1-4\theta}{3}=\frac3{16}.
\]

The original affine M1 modulus progression has step

\[
a_0\asymp Q/K=Q^{5/6+o(1)}
\]

at the hostile upper K-scale, missing the source range by a macroscopic exponent.

One might hope the common-u selector replaces that huge progression modulus by the small `g`. It does not: `u` is a fibre coordinate indexing semiprime values, not the Kloosterman modulus `c` in the Blomer--Milicevic theorem. Any nonzero projector mode transferred to a semiprime coordinate has the near-full conductor (3.2).

**Verdict: no literal residue-class Kuznetsov attachment.**

---

## 6. Assing--Blomer--Li one-family Kuznetsov

Primary Theorem `thm-dr` estimates

\[
\sum b_{n,r,s}g(c,d,n,r,s)
 e\!\left(an\frac{\overline{rd}}{sc}\right),
\]

with `c,d` smooth derivative-controlled variables and one arbitrary sequence `b_{n,r,s}`. Its proof uses Kuznetsov/spectral large sieve on one reciprocal family.

The G641 selected fibre contains simultaneously

\[
\mu(q_1)\mu(q_2)
\]

and two centered semiprime linear forms

\[
\beta_K^\circ(B_1+q_1'u),\qquad
\beta_K^\circ(B_2+q_2'u).
\]

There is no source slot into which one can put the second centered semiprime factor as an arbitrary unit-scale oscillatory coefficient while keeping the source smoothness hypotheses in the transformed variables. Applying the theorem to one side and treating the other by absolute value removes the cross-fibre correlation that must produce the `K` saving.

**Verdict: one ordinary Kuznetsov family remains one-sided.**

---

## 7. Bettin--Chandee determinant theorem: closest geometry, wrong coefficient slots

Bettin--Chandee Corollary 1 treats

\[
m_1n_2-m_2n_1=\Delta
\]

with arbitrary coefficient sequences on `n1,n2` but **smooth derivative-controlled functions** on `m1,m2`.

After opening the two M1 semiprimes the exact equation is

\[
\boxed{
q_2p_1t_1-q_1p_2t_2=N_0\Delta.
}
\tag{7.1}
\]

The four indispensable arithmetic objects are:

1. `mu(q1)`;
2. `mu(q2)`;
3. prime-times-prime centered structure on `b1=p1t1`;
4. prime-times-prime centered structure on `b2=p2t2`.

Corollary 1 has only two arbitrary coefficient slots. Any assignment of the determinant variables forces at least two of the four objects into the smooth `f,g` slots or compresses opposite-side variables into nonseparable pair coefficients. Neither operation is source-legal for the exact M1 packet.

The common-`k` condition is an additional coupled selector, not a product smooth weight.

This explains why the determinant corollary, despite its striking formal resemblance to (7.1), does not already solve Route289.

**Verdict: genuine near-match, no legal four-arithmetic-weight attachment.**

---

## 8. Blomer--Pascadi 2026 fixed-modulus bilinear theorem

The audited primary theorem bounds

\[
\sum_{m,n}\alpha_m\beta_nS(am,n;c)
\]

at one fixed modulus `c`, with two arbitrary coefficient arrays and strong savings in favorable length ranges.

G641 has no fixed common modulus before destroying the determinant geometry. The varying affine `q1,q2`, common-u fibre, outer Möbius signs and the two centered semiprime linear forms are linked. Compressing them to two generic arrays is not an exact fixed-`c` transform, and the source theorem does not average a family of linked moduli generated by the same outer variables.

**Verdict: no fixed-modulus attachment.**

---

## 9. The exact theorem-facing covariance

For each complete live outer state `X`, let

\[
L_i(u)=B_i+q_i'u,
\]

and let `W_X(u)` include only already-certified smooth cutoffs and exact one-count/unit/no-shared-prime restrictions. Define

\[
\boxed{
\mathcal C_s(X)
:=
\sum_{u\in I_X}
W_X(u)e_g(su)
\beta_K^\circ(L_1(u))
\overline{\beta_K^\circ(L_2(u))}.
}
\tag{9.1}
\]

By the exact projector,

\[
\boxed{
\mathcal C_{\rm phys}(X)
=
\frac1g\sum_{s\bmod g}\mathcal C_s(X).
}
\tag{9.2}
\]

The complete surviving M1 contribution is the inherited outer sum

\[
\boxed{
\mathfrak S_{\rm fib}
=
\sum_{X\ {
m live}}
\mu(q_1)\mu(q_2)W_{\rm out}(X)
\mathcal C_{\rm phys}(X).
}
\tag{9.3}
\]

The notation `X live` includes the determinant-gcd/conductor partition and all hostile-certified Route289 restrictions. It is not a target average and does not enlarge the physical packet.

---

## 10. Shortest exact missing estimate

A source-level successor need not prove square-root cancellation on every fibre. The inherited M1 integration requires only one fixed power over the complete signed covariance:

### G641 determinant-fibre covariance target

For some fixed `delta>0`,

\[
\boxed{
|\mathfrak S_{\rm fib}|
\ll
A R K^{2-\delta}N^{o(1)}.
}
\tag{10.1}
\]

Equivalently, after inserting (9.2), a new trace/dispersion theorem may act on the exact normalized family

\[
\sum_{X\ {
m live}}
\mu(q_1)\mu(q_2)W_{\rm out}(X)
\frac1g\sum_{s\bmod g}
\sum_{u\in I_X}
W_X(u)e_g(su)
\beta_K^\circ(L_1(u))
\overline{\beta_K^\circ(L_2(u))}.
\tag{10.2}
\]

The theorem must be uniform through the low-`g` twists. A bound uniform in each `s` loses no factor `g` after the normalized projector.

A stronger sufficient theorem is the pointwise fibre estimate

\[
\boxed{
|\mathcal C_{\rm phys}(X)|
\ll K_RK^{-\delta}N^{o(1)}
}
\tag{10.3}
\]

for every outer state. But (10.3) discards all possible cancellation from `mu(q1)mu(q2)` and is therefore not the shortest target.

The natural new analytic object is thus a **determinant-relative, twist-uniform, four-arithmetic-weight covariance theorem**, not merely a better bound for an individual Kloosterman sum.

---

## 11. No-free-lunch ledger

- **Ignore `u=0 mod g`:** may thicken by `g`; harmless only if a separate fixed saving is already known and does not certify the exact physical theorem by itself.
- **Invert `q_i' mod g`:** illegal in general; `(q_i',g)` can exceed 1.
- **Transfer the twist exactly:** legal, but produces near-full semiprime conductor `>=q_i/g`.
- **Triangle over projector modes:** no `g` loss under a uniform mode estimate because of the `1/g` normalization.
- **Compress both centered semiprimes to generic arrays:** removes the remaining product structure and still does not manufacture one fixed Kloosterman modulus.
- **Discard `mu(q1)mu(q2)`:** yields a stronger pairwise theorem target; no current source proves it.
- **Average the Goldbach target:** not used and not allowed as a positive replacement.

---

## 12. Provenance

Direct project/source files used:

- Route289 hostile-certified M1 cleanup, SHA-256 `683f001cf79be543ff2f04912c63247ab7587741451c252f67404718f71ea7e0`;
- Route296 candidate selector note, SHA-256 `a00eac260519ae18867fe8a35dd010bb80d72461892edf464b3e7ea7f1bb4732`;
- G631 independent selector audit, SHA-256 `aac1cb1abb4d58dbf5aab216aff26fb44ef7a6cb7b3ed8388b99c4abb47b807d`;
- Blomer--Milicevic primary source, SHA-256 `741bf90fd23de08798e4dc0f3d442ed285cc2330cd72b4df18eea759c6b8500a`;
- Bettin--Chandee primary TeX, SHA-256 `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`;
- Assing--Blomer--Li primary TeX, SHA-256 `d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be`;
- Blomer--Pascadi 2026 primary TeX, SHA-256 `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

`SOURCE_MANIFEST.txt` records the exact local source paths and hashes.

No theorem from these sources is used to claim a new positive fixed-power M1 estimate. Their role is to certify the negative interface ledger and the exact missing theorem.

---

## 13. Classification

| Item | G641 status |
|---|---|
| common-u determinant parametrization | **proved lemma / independently verified** |
| physical iff `u=0 mod g` | **proved lemma / independently verified** |
| normalized additive projector | **exact** |
| `g=(q1,Delta)` on primitive affine state | **proved lemma** |
| `q_i'` always invertible mod `g` | **FALSE** |
| nonzero projector mode has small semiprime conductor | **FALSE; conductor >= q_i/g** |
| projector uniformity itself costs `g` | **NO if theorem is uniform in modes** |
| Blomer--Milicevic progression Kuznetsov literal match | **NO** |
| Assing--Blomer--Li one-family Kuznetsov literal match | **NO** |
| Bettin--Chandee determinant corollary retains all four arithmetic structures | **NO** |
| Blomer--Pascadi fixed-modulus theorem literal match | **NO** |
| fixed `K^{-delta}` on full G641 core | **NOT PROVED / OPEN** |
| shortest successor | **determinant-fibre signed covariance (10.1)/(10.2)** |
| whole M1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Final bottom line

The Route296/G631 selector is correct and useful, but not because it magically lowers the analytic conductor. It does something more precise: it gives an exact one-count coordinate in which the missing theorem can be stated without losing the physical common-`k` geometry.

The required breakthrough is a determinant-relative covariance theorem that simultaneously sees

\[
\mu(q_1)\mu(q_2),
\qquad
\beta_K^\circ(B_1+q_1'u)
\overline{\beta_K^\circ(B_2+q_2'u)},
\qquad
u\equiv0\pmod g,
\]

and gains any fixed `K^{-delta}` after the complete live outer average. None of the audited current one-level/fixed-modulus/determinant black boxes has all of these slots.

\[
\boxed{\textbf{M1 remains OPEN. Goldbach remains OPEN.}}
\]
