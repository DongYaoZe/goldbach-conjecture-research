# G730 RESULT — exact linked-AP divisor-pair dispersion; the apparent long Kloosterman phase collapses to the subpower `ah` modulus

Date: 2026-09-01  
Durable child: `goldbach-g730-260831`  
Logical session: `s_0b82dfa0505b95ae5974d32d`

## Verdict

\[
\boxed{\textbf{NEW EXACT DIVISOR-PAIR / DISPERSION REFINEMENT; NO FIXED-LOG H4 SAVING PROVED.}}
\]

G730 attacks the hostile-certified Route345 primitive two-Liouville packet before positivity, using the exact divisor-pair selector and the candidate Route362 factor-switch only as an equivalent coordinate.

The main new result is that the two correlated divisibilities and the small quotient selector collapse to **one exact arithmetic progression**, and that after this collapse the apparently promising macroscopic Kloosterman fraction loses its macroscopic reciprocal variable.

On the cleaned primitive packet write

\[
E=gX,\qquad E'=gX',\qquad n=hY,\qquad n'=hY',
\qquad (g,h)=1,
\]
\[
r=ghs,
\qquad X'-X=ahs,
\qquad Y'-Y=-kgs,
\]
\[
kgX+ahY=kgX'+ahY'=c_2.
\tag{730.1}
\]

Put

\[
M:=XY'=\frac{En'}{gh}.
\tag{730.2}
\]

Route345 gives exactly

\[
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2s),
\tag{730.3}
\]

and

\[
M+c_2s=X'Y.
\tag{730.4}
\]

G730 proves the following sharper selector.

Define

\[
B:=gX',
\qquad
b_{X'}:=c_2\overline{ah}\pmod B,
\tag{730.5}
\]

where the inherited primitive unit relations give `(ah,B)=1`. Then the whole physical one-count condition in the moving `k` direction is exactly

\[
\boxed{
Y'=M/X\equiv b_{X'}\pmod{gX'}.
}
\tag{730.6}
\]

Equivalently, with

\[
Q:=gXX'=EE'/g,
\qquad
R:=Xb_{X'}\pmod Q,
\tag{730.7}
\]

one has the single progression

\[
\boxed{M\equiv R\pmod Q.}
\tag{730.8}
\]

This is equivalent to the Route345/G708 divisor-pair conditions

\[
X\mid M,\qquad X'\mid M+c_2s,
\tag{730.9}
\]

together with the primitive quotient selector. Conversely, once `(X,X',s,M)` satisfies the legal support, (730.6) reconstructs uniquely

\[
Y'=M/X,
\qquad
k=\frac{c_2-ahY'}{gX'},
\qquad
Y=Y'+kgs.
\tag{730.10}
\]

Thus there is no divisor-function multiplicity hidden in this dispersion coordinate.

The decisive hostile point is what happens when (730.8) is Fourier-detected. The residue phase is

\[
e_Q(-\ell R)
=e_{gX'}\!\left(-\ell c_2\overline{ah}\right).
\tag{730.11}
\]

The macroscopic variables `X` and `s` have disappeared from the reciprocal factor. By additive reciprocity,

\[
\boxed{
 e_{gX'}\!\left(-\ell c_2\overline{ah}\right)
 =
 e_{ah}\!\left(\ell c_2\overline{gX'}\right)
 e\!\left(-\frac{\ell c_2}{ah\,gX'}\right).
}
\tag{730.12}
\]

Actual H4 has `a=Bu/g=N^{o(1)}`, while the cleaned same-side gcd `h` is polylogarithmic after Route331/345 cleanup. Hence the only reciprocal modulus exposed by exact reciprocity is the **subpower modulus `ah`**, not a new pair of independent macroscopic denominator variables.

The same collapse is visible in the more seductive local expression

\[
e_{X'}(c_2\ell s\overline X).
\]

Since `X'-X=ahs`, one has exactly

\[
\boxed{s\overline X\equiv-\overline{ah}\pmod{X'},}
\tag{730.13}
\]

so the alleged `s`--`X` Kloosterman oscillation is already equal to a short-modulus phase on the physical support.

This gives a clean no-go for the **naive** Bettin--Chandee attachment which treats `(s,X,X')` as independent long variables. The primary Bettin--Chandee theorem is real and strong, but the exact H4 relation which defines the packet destroys precisely that independent reciprocal geometry. Delaying the relation and applying a theorem in the enlarged ambient box is not legitimate unless the delta constraint `X'-X=ahs` is itself retained and its zero/major mode controlled.

A second exact obstruction appears in the determinant-corollary route. Bettin--Chandee Corollary `c1` geometrically matches

\[
XY'-X'Y=-c_2s,
\tag{730.14}
\]

but its literal coefficient architecture has two smooth variables and two arbitrary one-variable coefficient sequences. The physical coefficient is

\[
\lambda(X)\lambda(X')\lambda(Y)\lambda(Y')
=\lambda(XY')\lambda(X'Y),
\tag{730.15}
\]

so every endpoint variable carries arithmetic sign, while the two compressed signs are **cross-products**, not coefficients of two single determinant variables. No assignment to the printed corollary leaves the other two variables smooth. Cauchy/positivity to manufacture smooth slots erases a Liouville pair and returns the unsaved positive energy. G708's exact square-divisor analysis also shows that `lambda=mu*1_square` creates no new long bilinear variable on this primitive support.

Finally, the exact finite Fourier decomposition of (730.8) separates the remaining problem into two theorem-facing pieces. For the actual physical weight `W`,

\[
\begin{aligned}
&1_{M\equiv R\,(Q)}\lambda(M)\lambda(M+c_2s)W(M)\\
&\quad=\frac1Q\lambda(M)\lambda(M+c_2s)W(M)\\
&\qquad+\frac1Q\sum_{0<\ell<Q}
 e_{gX'}(-\ell c_2\overline{ah})
 \lambda(M)\lambda(M+c_2s)W(M)e_Q(\ell M).
\end{aligned}
\tag{730.16}
\]

After summing `M` and all physical outer states:

1. the `ell=0` term is the dense fixed-target two-Liouville correlation with the **dilated shift `c_2s`**;
2. the nonzero modes are two-Liouville additive Fourier coefficients, multiplied by the short/subpower reciprocal phase (730.12).

Neither part is covered by a current audited theorem. Menon's 2026 averaged Chowla theorem gives a nearly `1/log` average over a **complete shift window**, but G730 needs the sparse fixed-dilation family `h=c_2s`. The only literal domination

\[
\sum_{s\le S}|C(c_2s)|
\le \sum_{h\le c_2S}|C(h)|
\tag{730.17}
\]

costs the factor `c_2`; the corresponding `L^2` restriction costs `c_2^{1/2}`. The fixed adversarial reduced target `c_2` is not uniformly polylogarithmic on the hard H4 states, so the source theorem cannot pay this loss. The nonzero modes are even farther from the printed theorem because of the additive frequency and the exact physical kernel.

Therefore G730 does **not** prove a fixed negative logarithmic saving. It does sharpen the missing theorem substantially:

> the next dispersion theorem should be a **linked AP-discrepancy two-Liouville theorem**, uniform in the exact physical family, which keeps both `lambda(M)` and `lambda(M+c_2s)` before positivity and exploits the average over `(X,X',s)` while retaining `X'-X=ahs`. It must control both the fixed-target zero mode and the short-modulus reciprocal discrepancy.

A sufficient aggregate bound is, for some fixed `delta>0`,

\[
\boxed{
\mathcal A^{\rm link}_{d,e}
\ll
\frac{Y^2}{d^2eK}(\log N)^{-\delta},
}
\tag{730.18}
\]

where `mathcal A_link` is the exact Route345 clean family written with (730.8), all target/gcd/squarefree/one-count/root-number/Fourier-localizer selectors retained. The theorem may average over all physical `g,h,a,X,X',s` states; it does not need a pointwise estimate for every sparse progression.

No current audited result proves (730.18).

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Certified starting packet and scale

The current Route345 is not the historical child `outputs/G345`; child numbers were reused across waves. G730 follows the current synthesis provenance: hostile-certified G681 plus strict-blind independent G685, with G708/Route362 used only for an equivalent factor-switch.

On one Route329 hard target-gcd state `(d,e)`, Route308 gives fibre length

\[
T\asymp Y/(dK)
\tag{730.19}
\]

and natural tau-Plancherel mean-square scale

\[
\boxed{
\mathfrak S_{d,e}=\frac{Y^2}{d^2eK}.
}
\tag{730.20}
\]

Route331/345 allow, before spending any Möbius sign, arbitrary-log deletion of:

- logarithmically large same-side gcds `g=(E,E')`, `h=(n,n')`;
- logarithmically large cross gcds `(E,n')`, `(E',n)`;
- the logarithmically thin primitive determinant range `0<|s|<=T L^{-B}`.

Thus the hard packet may retain polylogarithmic gcd layers and macroscopic primitive determinant `s`, with all physical signs still present.

The exact primitive equations are (730.1). The two reduced endpoint pairs are coprime on each side. G685 additionally gives the same-endpoint coprimalities and the C4 cross-gcd anatomy; those selectors are left intact below rather than expanded unnecessarily.

The outer H4 slope is

\[
a=Bu/g.
\tag{730.21}
\]

Routes208/219/261 certify that actual H4 has `B,u=N^{o(1)}`, hence `a=N^{o(1)}`. This is useful only for the **size of the reciprocal modulus after (730.12)**. G730 does not replace the `a` family by a cardinality loss; it stays inside the physical aggregate.

**Classification:** hostile-certified inherited packet and exact scale.

---

## 2. Exact single-AP divisor-pair selector

Start from the shifted endpoint equation

\[
kgX'+ahY'=c_2.
\tag{730.22}
\]

The populated primitive selectors give

\[
(ah,gX')=1.
\tag{730.23}
\]

Therefore (730.22) is equivalent to

\[
Y'\equiv c_2\overline{ah}\pmod{gX'},
\]
which proves (730.6).

Multiplying by `X` proves (730.8):

\[
M=XY'\equiv Xc_2\overline{ah}\pmod{gXX'}.
\]

Now use

\[
X'=X+ahs.
\tag{730.24}
\]

Modulo `X'`,

\[
X\equiv-ahs.
\]
Hence (730.6) gives

\[
M+c_2s
=XY'+c_2s
\equiv s(c_2-ahY')
\equiv0\pmod{X'}.
\]

So `X'|M+c2s` follows automatically. Conversely the Route345/G708 pair of divisibilities plus the quotient condition modulo `g` returns (730.6) by CRT, since `(g,X')=1`.

Thus the apparent two-divisor selector is a **single one-count AP** once the physical difference relation is retained.

### One-count reconstruction

Given a legal `(g,h,a,X,X',s,M)` satisfying (730.24), `X|M` and (730.8), set

\[
Y'=M/X.
\]
Then (730.6) makes

\[
k=(c_2-ahY')/(gX')
\]
an integer, and `Y=Y'+kgs` satisfies both endpoint equations. Positivity, dyadic support and the inherited gcd/squarefree masks decide whether the reconstructed point is physically populated; there is at most one such `k,Y,Y'` for fixed data.

This agrees with G708's quadratic coordinate, where fixing `(g,h,k,s,M)` gives at most two roots in `X`; the two coordinates are different one-count projections of the same packet.

**Classification:** `proved_lemma`, new G730 refinement.

---

## 3. Exact reciprocal-phase collapse

Fourier detection of (730.8) gives

\[
1_{M\equiv R(Q)}
=\frac1Q\sum_{\ell\bmod Q}e_Q(\ell(M-R)).
\tag{730.25}
\]

Because `R=Xb`, `Q=X(gX')`,

\[
e_Q(-\ell R)=e_{gX'}(-\ell b),
\]
which is (730.11).

This identity is important because a less reduced derivation can misleadingly produce a phase involving `s\bar X/X'`. But from (730.24), `(s,X')=(X,X')=1` and

\[
X\equiv-ahs\pmod{X'},
\]
so

\[
s\overline X\equiv-\overline{ah}\pmod{X'}.
\]
Thus both derivations give the same collapsed reciprocal.

Let `A=ah`, `B=gX'`. Standard additive reciprocity for `(A,B)=1` says

\[
\frac{\overline A}{B}+\frac{\overline B}{A}
\equiv\frac1{AB}\pmod1.
\]
Multiplying by `-ell c2` proves (730.12).

### Consequence for a Bettin--Chandee attack

The primary Bettin--Chandee theorem estimates a trilinear phase

\[
e(\vartheta a\bar m/n)
\]
with three independent dyadic coefficient sequences. If one pretends that `s`, `X`, `X'` are such a long triple, the exact H4 constraint (730.24) has been omitted. Reimposing it changes the reciprocal phase to (730.11), or after reciprocity to a modulus `ah=N^{o(1)}`.

Therefore the obvious long-variable BC map is **not a legal specialization of the physical packet**.

This is not a universal impossibility theorem for all future delta/dispersion methods. One may Fourier-detect (730.24) before applying a theorem. But then the detector and its zero/major modes are part of the theorem, and no audited BC theorem supplies the required estimate with the two Liouville coefficients and that linked delta retained.

**Classification:** `proved_lemma` for the collapse; `literature-interface no-go` for the naive BC specialization.

---

## 4. Why the Bettin--Chandee determinant corollary is still one coefficient architecture short

The determinant identity

\[
XY'-X'Y=-c_2s
\]
looks literally like Bettin--Chandee Corollary `c1`. G730 checked the primary source directly.

The corollary treats

\[
m_1n_2-m_2n_1=\Delta
\]
with smooth functions on `m1,m2` and arbitrary coefficient sequences on `n1,n2`. Its nonzero-frequency proof is indeed a Kloosterman-fraction argument.

But the physical H4 coefficient before positivity is

\[
\lambda(X)\lambda(X')\lambda(Y)\lambda(Y').
\]

There is no variable assignment in which two endpoint variables become smooth:

- put arbitrary coefficients on `X,X'`: `lambda(Y)lambda(Y')` remains in the two smooth slots;
- put them on `Y,Y'`: the two `X` signs remain;
- put one variable from each side in the arbitrary slots: the other two signs remain;
- compress to `lambda(M)lambda(M+c2s)`: `M=XY'` and `M+c2s=X'Y` are crossed products, not two single variables of the determinant corollary.

The relation `X'-X=ahs` is an additional arithmetic selector not present in the printed determinant corollary and is precisely the relation causing the reciprocal collapse of Section 3.

The standard square-divisor identity for Liouville does not repair this. G708 proves on the exact C4 support that its only surviving square divisors are the already-exposed small cross-gcd squares, so the expansion reassembles the same endpoint Möbius signs and creates no new long smooth variable.

A Cauchy step that erases one remaining Liouville pair produces positive diagonal energy of the same order as the physical state count because `|lambda|=1`. Such a step may be part of a more sophisticated dispersion proof, but **Cauchy plus the current determinant theorem alone does not create a fixed-log gain**.

**Classification:** exact coefficient audit + primary-source non-attachment.

---

## 5. Exact zero-mode / nonzero-mode ledger

For one fixed legal outer state, let `I` be the physical `M` interval and let `W_{X,X',s}(M)` denote the exact pulled-back physical weight, including all retained localizer/root-number/kappa selectors.

The sparse progression sum is

\[
\mathcal C_{X,X',s}
=
\sum_{\substack{M\in I\\M\equiv R\,(Q)}}
\lambda(M)\lambda(M+c_2s)W_{X,X',s}(M).
\tag{730.26}
\]

Equation (730.25) gives the exact decomposition

\[
\mathcal C_{X,X',s}
=\mathcal C^{(0)}_{X,X',s}
+\mathcal C^{(*)}_{X,X',s},
\tag{730.27}
\]
where

\[
\boxed{
\mathcal C^{(0)}_{X,X',s}
=\frac1Q\sum_{M\in I}
\lambda(M)\lambda(M+c_2s)W_{X,X',s}(M),
}
\tag{730.28}
\]

and

\[
\boxed{
\begin{aligned}
\mathcal C^{(*)}_{X,X',s}
=\frac1Q\sum_{0<\ell<Q}
&e_{gX'}(-\ell c_2\overline{ah})\\
&\times\sum_{M\in I}
\lambda(M)\lambda(M+c_2s)W_{X,X',s}(M)e_Q(\ell M).
\end{aligned}}
\tag{730.29}
\]

This is the cleanest theorem ledger found by G730.

### 5.1 Zero mode

The zero mode is no longer a macroscopic sparse progression. But its shift family is not free: it is exactly

\[
h_{\rm Chowla}=c_2s.
\]

Menon's current Theorem `thm:improved_avg_chowla` gives for a complete shift window

\[
\frac1H\sum_{h\le H}
\left|\frac1Z\sum_{m\le Z}\lambda(m)\lambda(m+h)\right|
\ll
\frac{\log\log H}{\log H}
+\frac{(\log\log Z)^2}{\log Z}.
\tag{730.30}
\]

The physical subset is the arithmetic dilation `h=c2s`. Taking `H=c2S`, the literal consequence is only

\[
\sum_{s\le S}|C_Z(c_2s)|
\le
\sum_{h\le c_2S}|C_Z(h)|,
\]
which costs the factor `c2` relative to an `S`-average. The `L^2` shift identity used in Menon's proof improves this only to a square-root density loss if one selects every `c2`-th shift. No project theorem makes `c2` uniformly polylogarithmic on the hard fixed-target H4 packet.

Hence Menon's theorem is a genuine near-match but not a legal zero-mode deletion.

### 5.2 Nonzero modes

The nonzero modes retain both Liouville signs inside the additive Fourier coefficient

\[
\sum_M\lambda(M)\lambda(M+c_2s)W(M)e_Q(\ell M).
\]

The external reciprocal factor can be rewritten with the subpower modulus `ah` by (730.12). Applying triangle inequality over `ell` loses the whole modulus `Q`; applying Cauchy in `M` or one Liouville sign returns positive energy. No current Bettin--Chandee/KMT/Menon theorem estimates this exact two-Liouville Fourier family with the linked physical `(X,X',s)` selector.

Thus the dispersion split is informative but not closing.

**Classification:** exact finite Fourier algebra; literature no-attachment.

---

## 6. Family restoration ledger

A future theorem must be measured against (730.20), not against an enlarged ambient box.

### Target states `(d,e)`

Route329 already certifies restoration of the surviving target-gcd states by reciprocal mass with fixed logarithmic cost. G730 does not introduce a target average.

### Same-side and cross gcds

Route331 and Route345/G685 allow logarithmically large `g,h` and cross-gcd layers to be deleted with arbitrary logarithmic strength **before signs are spent**. A future fixed-log theorem may therefore reserve enough of that deletion budget to restore only polylogarithmic gcd layers.

### Primitive determinant `s`

The small nonzero primitive determinant band is already arbitrary-log negligible. The remaining `s` is macroscopic in the physical fibre parameter, but it is not an independent BC reciprocal variable because `X'-X=ahs`.

### Outer slope `a`

Actual H4 has `a=N^{o(1)}`. G730 never restores it by its raw cardinality. In the exact same-side layer the moving `k` fibre has length

\[
J\asymp K/(aeh),
\]
so the physical one-count already carries the reciprocal shortening in `a,h`. Dyadic decomposition of the subpower `a` range costs only `O(log a_{max})=L^{o(1)}` boxes. Any future theorem should keep this physical normalization rather than triangle-summing `a` values.

### Quadratic-root coordinate

If Route362/G708 is used instead, the legal root multiplicity is at most two. No divisor-family factor is incurred.

### Fourier frequencies

The `ell mod Q` family in (730.29) is **not** a harmless restoration family. It must remain inside the analytic theorem. Triangle restoration would lose `Q` and destroy the target scale.

These points make (730.18) a genuinely aggregate theorem target rather than a disguised pointwise requirement.

---

## 7. Weakest successor theorem after G730

Define `Omega_link(d,e)` to be the exact Route345 clean family after all already-certified deletions. For every state let

\[
X'=X+ahs,
\quad Q=gXX',
\quad R=Xc_2\overline{ah}\pmod Q.
\]

Then the ordinary H4 hard aggregate has the exact form

\[
\boxed{
\mathcal A^{\rm link}_{d,e}
=
\sum_{\Omega_{\rm link}(d,e)}
1_{M\equiv R\,(Q)}
\lambda(M)\lambda(M+c_2s)
W_{\rm phys}.
}
\tag{730.31}
\]

A sufficient successor theorem is: for some fixed `delta>0`, uniformly in every fixed adversarial hard target state,

\[
\boxed{
\mathcal A^{\rm link}_{d,e}
\ll
\mathfrak S_{d,e}L^{-\delta-C_*},
}
\tag{730.32}
\]

where `C_*` is one fixed spare restoration budget. Equivalently, it is enough to prove compatible fixed-log estimates for the exact zero and nonzero mode aggregates (730.28)--(730.29), with cancellation between them also allowed if established before positivity.

The theorem may average across all physical `(g,h,a,X,X',s,M)` states. It is **strictly weaker** than a pointwise Chowla theorem on every Route345 progression and more faithful than an ambient determinant theorem which forgets `X'-X=ahs`.

A reusable analytic formulation would be a **linked AP-discrepancy two-Liouville theorem** which controls

\[
\sum_{X',s}\omega_{X',s}
\left[
\sum_{M\equiv R\,(Q)}\lambda(M)\lambda(M+c_2s)W
-rac1Q\sum_M\lambda(M)\lambda(M+c_2s)W
\right]
\tag{730.33}
\]

with the physical outer coefficient `omega` and the difference condition `X'-X=ahs` retained, plus a corresponding fixed-target zero-mode theorem for (730.28).

No audited theorem currently supplies these two inputs.

**Status:** `open`.

---

## 8. Finite diagnostic

`outputs/G730/checker.py` is dependency-free and checks the exact algebra on squarefree populated toy configurations. The final run reports

```text
PHYSICAL_SELECTOR_CASES 188498
FOURIER_RECIPROCITY_CASES 1696482
ONECOUNT_RECONSTRUCTIONS 188498
ALL_G730_DIAGNOSTICS_PASSED
```

It verifies:

- both endpoint equations;
- `M+c2s=X'Y`;
- the two-Liouville compression;
- the single AP selector (730.6)--(730.8);
- the old pair of divisor conditions;
- `s\bar X=-\overline{ah} (mod X')`;
- Fourier residue reduction from modulus `Q` to `gX'`;
- additive reciprocity to modulus `ah`;
- exact one-count reconstruction of `k,Y,Y'`.

The first shell run hit the Local Shell default 10-second execution timeout before producing output. The identical dependency-free script was rerun with a 60-second command timeout and passed. This is diagnostic evidence only; the lemmas above have direct algebraic proofs.

---

## 9. Primary-source interface audit

### Bettin--Chandee

Primary TeX checked directly: Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*.

Theorem `thm:boundTri` genuinely treats arbitrary coefficient sequences in

\[
\sum_{a,m,n}\nu_a\alpha_m\beta_n
 e(\vartheta a\bar m/n),
\]

and Corollary `c1` treats a determinant equation with two smooth and two arbitrary coefficient variables. The theorem is not being weakened here; the obstruction is the exact H4 coefficient/delta architecture described in Sections 3--4.

No Bettin--Chandee estimate is used positively to claim a G730 saving.

### Menon 2026

Primary TeX checked directly: Siddarth Menon, *Improved Bounds for Multiplicative Functions in Almost All Short Intervals*, current project snapshot arXiv:2607.15574v1.

Theorem `thm:improved_avg_chowla` is exactly the complete-shift average (730.30). Its proof also displays an `L^2` average over all shifts. Neither statement gives a fixed-target sparse-dilation theorem for the subset `h=c2s` without the density loss recorded in Section 5.

No Menon theorem is used positively to prove a G730 saving.

No withdrawn/corrected result is used positively anywhere in G730.

---

## 10. Claim classification

| Claim | G730 status |
|---|---|
| Route345 primitive two-Liouville packet | **hostile-certified input** |
| Route362 quadratic-discriminant factor-switch | **candidate structural input; algebra independently compatible** |
| exact single-AP selector (730.6)--(730.8) | **proved_lemma / new** |
| exact one-count reconstruction (730.10) | **proved_lemma / new** |
| old two-divisor selector follows from single AP | **proved_lemma** |
| apparent `s\bar X/X'` reciprocal collapses | **proved_lemma / new** |
| Fourier residue reciprocal is modulo `gX'` with inverse `ah` | **proved_lemma / new** |
| additive reciprocity reduces reciprocal modulus to subpower `ah` | **proved_lemma / new** |
| naive long-variable Bettin--Chandee map is legal | **NO; exact delta omitted** |
| BC determinant Corollary `c1` accepts the full physical coefficient | **NO; two smooth slots conflict with four endpoint signs / crossed two-sign coefficient** |
| Cauchy/positivity alone yields fixed log | **NO; positive diagonal is at natural state scale** |
| Fourier zero mode is dense two-Liouville with shift `c2s` | **proved exact decomposition** |
| Menon complete-shift theorem deletes zero mode uniformly | **NO; fixed dilation `c2` incurs uncontrolled density loss** |
| nonzero modes are a current BC/KMT theorem specialization | **NO legal attachment identified** |
| linked AP-discrepancy theorem (730.32)--(730.33) | **OPEN / narrow successor** |
| fixed negative logarithmic saving for G730 packet | **NOT PROVED** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 11. Provenance

Project/source hashes used in G730:

```text
6d631e09d6520b64c2b155667ca6128de726c0989e652cad9d71849820b49115  tasks/G730.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
49c2f29c4a63a59a6e6c536c019226a400730e0078c98f7e3a7eac686cda04ef  Route345
c1c87b4dc72786440e3db5f558420db233a733dc6aa95517c09864151ac69342  Route362 candidate
2403bf398d40d3713ae31e738cc6ab6f55ab36795d1a603735b65c7c58c44a4d  G681 RESULT
b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963  G685 RESULT
d76b1e6d9966d6664f689048d2e0ff0d8448c9305d2b0b7df06528b2c2419994  G708 RESULT
dccb9b6be0a7a388bc705dc5f7a994d015877acdf9842264e341b52304e6aab5  Route287
8ead1d883b3b8ddd7129231cf0c19282ce5e20d2ad7034127d469ce603852530  Route308
54c6534daf940c849172adc3a42b3b5d4203b1711e49b7832a56282bc640e37c  Route329
32e90abbd4508c430e4cb5ca6de556ed30f26d4e4e7fc44362c8bc4b5549e3ae  Route331
07d81b8b6acae6b7bf98a1b4b9cb21e40cddf41a811eda33de1a9bf500e4cf7b  Route208
f640327c683c9b85a89853abf052219502d5428abefae20218cffd189d6eea47  Route219
6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e  Bettin--Chandee primary TeX
8ad390a70b1c2a64a9363e46517538bfef56d4a95e179d4fa39a02c87ae6ae4b  Menon primary TeX
```

The current workspace contains old outputs whose child numbers coincide with later route numbers. In particular historical `outputs/G345` and `outputs/G362` are unrelated to the current Route345/362 synthesis and were not used as evidence.

No target averaging was introduced. No Lean/lake command was run. No push was performed. All G730-owned writes are under `outputs/G730`.

## Bottom line

G730 does not find the requested fixed logarithmic saving, but it makes the divisor-pair dispersion obstruction substantially more rigid and explicit.

The primitive selector is not really two independent large divisibility conditions. It is one progression

\[
\boxed{
M\equiv Xc_2\overline{ah}\pmod{gXX'}.
}
\]

Once this exact relation is used, the tempting long reciprocal phase collapses:

\[
\boxed{
 e_{gX'}(-\ell c_2\overline{ah})
 =e_{ah}(\ell c_2\overline{gX'})
  e(-\ell c_2/(ahgX')).
}
\]

Thus the repaired H4 divisor-pair problem is **not** a ready-made macroscopic Bettin--Chandee trilinear form. Its zero mode is the fixed-dilation two-Liouville obstruction, while its nonzero modes are two-Liouville additive Fourier coefficients with only a subpower reciprocal modulus outside them.

That is the exact frontier G730 leaves to the next theorem.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
