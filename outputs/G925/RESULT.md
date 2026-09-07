# G925 RESULT — strict-blind localization of the M2 missing logarithm in the complementary divisor v

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g925-260901`
Logical session: `s_d1442471e6f46342f44fc736`

## Verdict

\[
\boxed{\textbf{PASS: the large-}v\textbf{ tail is arbitrary-fixed-log negligible after retaining }v=r/D\textbf{ exactly.}}
\]

Starting from the frozen hostile-certified G867/G868 Parseval repair, and keeping the complementary divisor

\[
r=vD
\]

instead of summing all `D|r` immediately, one obtains a stronger localization than the coarse `O(\sqrt r)` divisor-shell restoration.

On the G868 normalized large-incidence shell,

\[
|S_D|\ll \frac{P\sqrt{HD}}{\log P},
\qquad D>C_*HP,
\tag{925.1}
\]

while the exact `v,D`-dependent part of the coherent-shell coefficient is

\[
\frac{\mu(v)\mu(D)}{\phi(v)},
\qquad r=vD,
\qquad (v,D)=1
\tag{925.2}
\]

on the physical squarefree support.  Retaining `(v,D)=1` in the one-count and using only elementary inclusion-exclusion gives, for `X>=1`,

\[
\sum_{D\asymp X\atop(D,v)=1}\sqrt D
\ll
X^{3/2}\frac{\phi(v)}v+X^{1/2}\tau(v).
\tag{925.3}
\]

Consequently the clean physical pre-`h`-Poisson contribution with `v>V` satisfies

\[
\boxed{
\mathcal B_{v>V}^{\rm large,clean}
\ll
\frac{Q^2}{\log P}V^{-3/2}
+
\frac{Q}{\log P}L^{O(1)}.
}
\tag{925.4}
\]

Here

\[
L=\log N,
\qquad
Q=N^{1/2},
\qquad
P=Q^\beta,
\qquad
H=Q^{2\beta-1},
\qquad
P^2=QH,
\qquad
\frac47<\beta<\frac7{12}.
\tag{925.5}
\]

The `D<=C_*HP` branch is already fixed-power negligible by G868 and hence arbitrary-log negligible after every fixed legal restoration.  Thus (925.4) controls the only relevant large-`D` part of the `v` tail.

After restoring the known Route125 macroscopic factor `\asymp L`, using `\log P=(\beta/2)L`, and charging the fixed legal tensor/localizer/endpoint budget `L^{C_{\rm rest}}`, (925.4) becomes

\[
\boxed{
\mathcal B_{v>V}^{\rm phys}
\ll
Q^2L^{C_{\rm rest}}V^{-3/2}
+Q L^{O(1)}.
}
\tag{925.6}
\]

Therefore, for every prescribed fixed `R>0`, there is a fixed

\[
B=B(R,C_{\rm rest})
\]

such that

\[
\boxed{
v>L^B
\quad\Longrightarrow\quad
\mathcal B_{v>L^B}
=O_R(Q^2L^{-R}).
}
\tag{925.7}
\]

A sufficient choice is any

\[
\frac32 B>C_{\rm rest}+R
\tag{925.8}
\]

with a fixed safety margin.  The `Q L^{O(1)}` term is automatically smaller than `Q^2L^{-R}` for every fixed `R` once `N` is sufficiently large.

There is an important quantifier correction.  Formula (925.6) does **not** prove that one universal exponent `B_0`, fixed once and for all independently of `R`, makes `v>L^{B_0}` arbitrary-log negligible for every `R`.  It proves the standard project form: for each requested `R`, choose a fixed collar exponent `B(R)`.

### What remains at `v=1`

The top coherent incidence shell is

\[
\boxed{v=1,\qquad D=r.}
\tag{925.9}
\]

Its divisor coefficient is `1/phi(1)=1`; no complementary-divisor decay remains.  Before taking absolute values over the modulus family the residual has the schematic exact form

\[
\boxed{
\mathcal T_{v=1}
=
H^{-1}
\sum_{s\le L^{B_s}}\frac1{\phi(s)}
\sum_{D\asymp Q/s}
\mu(D)\,\rho_{s,D}\,S_D,
}
\tag{925.10}
\]

where `rho_{s,D}` denotes only the inherited legal outer coefficient data that remain linear after the fixed-`D` Cauchy/Parseval construction of `S_D`; coefficient phases already absorbed into the `L^2` step are spent and are not included in `rho`.  In particular the local Parseval step (925.1) does **not** use the outer modulus sign `mu(D)`; that sign is therefore still available in (925.10) provided one does not perform the final modulus triangle inequality.

If one does restore the `D` family positively, then

\[
|\mathcal T_{v=1}^{\rm clean}|
\ll
\frac{Q^2}{\log P},
\tag{925.11}
\]

and the physical Route125 factor `\asymp L` exactly consumes the `1/log P`, leaving

\[
\boxed{|\mathcal T_{v=1}^{\rm phys}|\ll Q^2L^{C_{\rm rest}}.}
\tag{925.12}
\]

Thus `v=1` remains exactly at the logarithmic wall under the presently certified positive restoration.

However, G925 does **not** prove that `v=1` is the only residual obstruction.  For every fixed `v>=2`, the same re-summation gives a constant factor of size `v^{-5/2}` in the main positive bound, not a factor tending to zero with `N`.  Hence the strongest strict-blind localization proved here is

\[
\boxed{
\text{all }v>L^{B(R)}\text{ are arbitrary-log negligible, while the polylogarithmic collar }1\le v\le L^{B(R)}\text{ remains.}
}
\tag{925.13}
\]

The `v=1` face is the cleanest and largest top shell inside that collar, but positive size alone does not delete fixed `v=2,3,\ldots`.

Accordingly the sharp successor theorem target is a **signed modulus-family estimate**, uniform for `v` in the surviving polylogarithmic collar, which gains a negative logarithm before the final modulus positivity.  A convenient theorem-facing form is

\[
\left|
\sum_{D\asymp X\atop(D,vs)=1}
\mu(D)\rho_{s,v,D}S_D
\right|
\ll
\frac{P\sqrt H}{\log P}
X^{3/2}L^{-A_0},
\tag{925.14}
\]

uniformly for `v,s<=L^{O(1)}` and for every legal fixed cell, with `A_0` large enough to dominate the certified restoration exponent.  An arbitrary-fixed-log version of (925.14) would be especially robust.  The surviving resources are precisely the outer `mu(D)` sign and any `kappa`/root-number structure still linear at this stage; none may be reused after a modulus triangle inequality.

No such signed modulus-family theorem is proved in G925.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Strict-blind fence and evidence discipline

The task requires strict blindness to G869 and Route411.  That fence was maintained through the completion of this RESULT:

- `outputs/G869` was not read;
- Route411 was not read;
- no statement from either was used, even provisionally.

Positive frozen/hash-valid inputs used are:

- G867, the one-sided Cauchy plus complete inverse-sampling Parseval `H` repair;
- G868, the hostile logarithmic audit and clean bound (925.1), the exact pre-Poisson lift restoration, and the Route125 `L/log P` ledger;
- G826 only for the already-frozen exact identification that the coherent shell complement is `v=r/D` and that the physical shell sign is `mu(v)mu(D)` before post-Poisson reparameterization.

No new external theorem is imported positively.  The new argument uses only finite inclusion-exclusion, dyadic counting, elementary divisor estimates, and the frozen project theorems above.  Therefore the task's primary/current-source audit requirement is vacuous for the new G925 step.

The target `N` is one fixed adversarial sufficiently large even integer throughout.  No averaging over `N` occurs.

---

## 2. Frozen Parseval input with `v` left unsummed

G868 certifies that on one normalized legal separated pre-`h`-Poisson cell, for a large coherent incidence modulus `D`,

\[
|S_D|\ll \frac{P\sqrt{HD}}{\log P}.
\tag{925.15}
\]

The physical pre-Poisson restoration is

\[
H^{-1}
\sum_{s\le L^{B_s}}\frac1{\phi(s)}
\sum_{r\asymp Q/s}\mu(r)E_{r,s}.
\tag{925.16}
\]

Instead of first summing the divisor shells inside `E_{r,s}`, write

\[
r=vD.
\tag{925.17}
\]

Because `mu(r)` restricts to squarefree `r`, both `v` and `D` are squarefree and

\[
(v,D)=1,
\qquad
\mu(r)=\mu(v)\mu(D).
\tag{925.18}
\]

The exact `v`-dependent divisor coefficient is `1/phi(v)` after the other fixed cell factors are suppressed.  Thus the normalized large-shell part may be bounded, only after the local Parseval gain has been obtained, by

\[
\frac{P}{\sqrt H\log P}
\sum_s\frac1{\phi(s)}
\sum_v\frac1{\phi(v)}
\sum_{D\asymp Q/(sv)\atop(D,v)=1}\sqrt D.
\tag{925.19}
\]

Here

\[
\frac{P}{\sqrt H}=\sqrt Q
\tag{925.20}
\]

by `P^2=QH`.

No post-Poisson `(g,w,x,y)` descendant family is multiplied into (925.19).  G826 is used only as a coordinate/sign dictionary; pre- and post-Poisson state counts are not double-counted.

---

## 3. Elementary weighted coprime-count lemma

For every integer `v>=1` and `X>=1`, inclusion-exclusion gives

\[
\#\{n\le X:(n,v)=1\}
=
\sum_{e\mid v}\mu(e)\left\lfloor\frac Xe\right\rfloor
=
X\frac{\phi(v)}v+O(\tau(v)).
\tag{925.21}
\]

The same estimate holds on a dyadic interval `D~X`.  Since `sqrt(D)<<sqrt(X)` there,

\[
\sum_{D\asymp X\atop(D,v)=1}\sqrt D
\ll
X^{3/2}\frac{\phi(v)}v
+X^{1/2}\tau(v),
\tag{925.22}
\]

which proves (925.3).

The physical squarefree restriction on `D` only removes terms, so it cannot worsen this positive bound.

This lemma is exact elementary arithmetic; no prime number theorem, Mertens theorem, or target average is used.

---

## 4. Main `v` tail

Insert

\[
X\asymp\frac{Q}{sv}
\tag{925.23}
\]

into the main term of (925.22).  The factor `phi(v)` cancels the shell coefficient `1/phi(v)`:

\[
\frac1{\phi(v)}X^{3/2}\frac{\phi(v)}v
\asymp
\left(\frac Qs\right)^{3/2}v^{-5/2}.
\tag{925.24}
\]

After the outer prefactor `sqrt(Q)/log P`, the main tail is therefore

\[
\frac{Q^2}{\log P}
\sum_s\frac1{s^{3/2}\phi(s)}
\sum_{v>V}v^{-5/2}.
\tag{925.25}
\]

The lift series is absolutely convergent by `phi(s)>=1`, and

\[
\sum_{v>V}v^{-5/2}\ll V^{-3/2}.
\tag{925.26}
\]

This proves the first term of (925.4).

The `v^{-5/2}` is the precise gain obtained by retaining both the complementary-divisor coefficient and the exact coprime one-count.  If `(v,D)=1` were discarded before counting, one would obtain a weaker but still sufficient tail.

---

## 5. Inclusion-exclusion error is power-smaller globally

The error term in (925.22) contributes

\[
\frac{\sqrt Q}{\log P}
\sum_{s\le L^{B_s}}\frac1{\phi(s)}
\left(\frac Qs\right)^{1/2}
\sum_{v\ll Q/s}
\frac{\tau(v)}{v^{1/2}\phi(v)}.
\tag{925.27}
\]

For squarefree `v`, an elementary bound suffices.  If `v` is odd, then for every prime `p|v`, `p-1>=sqrt p`, so

\[
\phi(v)\ge\sqrt v.
\]

If `2|v`, then

\[
\phi(v)\ge\sqrt{v/2}.
\tag{925.28}
\]

Hence

\[
\frac{\tau(v)}{v^{1/2}\phi(v)}
\ll
\frac{\tau(v)}v.
\tag{925.29}
\]

Also, by the elementary divisor double sum,

\[
\sum_{v\le Y}\frac{\tau(v)}v\ll (1+\log Y)^2.
\tag{925.30}
\]

The `s` range is only polylogarithmic and its remaining positive factor is at worst polylogarithmic.  Therefore (925.27) is

\[
\ll \frac Q{\log P}L^{O(1)},
\tag{925.31}
\]

which is a fixed power of `Q` below the critical `Q^2` scale and hence arbitrary-log negligible after every fixed legal restoration.

---

## 6. Small incidence moduli

The Parseval diagonal theorem is applied only for `D>C_*HP`.  The complementary range `D<=C_*HP` does not need the new `v` argument: G868 already certifies it as fixed-power negligible uniformly over the full divisor/lift family.

Thus splitting by `v` cannot resurrect that branch.  It remains `O_R(Q^2L^{-R})` for every fixed `R` after all fixed legal polylogarithmic factors are restored.

---

## 7. Physical logarithmic restoration and collar quantifiers

G868 certifies that the normalized prime `L^2` norms provide exactly one factor `1/log P`, while the Route125 macroscopic physical coefficient contributes `asymp L`.  Since

\[
\log P=\frac\beta2L
\tag{925.32}
\]

uniformly on M2, their ratio is bounded above and below by positive constants.

Let `C_rest` denote the fixed exponent needed to restore the legal tensor/Mellin/Fourier/localizer/endpoint and exact cell bookkeeping in the chosen maintained interface.  Multiplying (925.4) by that fixed budget gives (925.6).

For any fixed `R`, choose a fixed `B` with (925.8).  Then `V=L^B` proves (925.7).

The quantifiers are therefore

\[
\boxed{
\forall R>0\ \exists B=B(R,\text{fixed interface})>0:
\quad v>L^B\Rightarrow O_R(Q^2L^{-R}).
}
\tag{925.33}
\]

G925 deliberately does **not** reverse these quantifiers.

---

## 8. Exact sign chronology

The sign ledger is preserved as follows.

1. Before any modulus-family positivity, the coherent shell carries
   \[
   \mu(r)=\mu(v)\mu(D).
   \]
   Other fixed descendant/tensor coefficients are kept in their actual cell location.
2. The one-sided Cauchy operation is internal to one fixed `D` shell.  It spends the prime/coefficient phases that enter the relevant `L^2` norm, but it does not average or cancel the outer shell sign `mu(D)`.
3. Complete additive Parseval is likewise performed at fixed `D`; it does not consume `mu(D)`.
4. In the proof of the large-`v` tail, after (925.1) has been obtained, absolute values are taken over `(s,v,D)`.  On that deleted tail, `mu(v)mu(D)` and any still-linear root-number/`kappa` phases are thereby spent and are not reused.
5. On the residual collar, especially `v=1`, G925 stops **before** the modulus triangle inequality.  Therefore `mu(D)` and only those inherited outer arithmetic coefficients not already spent inside fixed-`D` Cauchy/Parseval remain available for a successor signed theorem.
6. G925 never inserts the later post-Poisson Ramanujan sign `mu(w)` into the pre-Poisson Parseval sum.  That would mix coordinate systems and double-count chronology.

No physical sign is used twice.

---

## 9. The `v=1` top shell and why it is still critical

Set `v=1`.  Then

\[
r=D,
\qquad
\frac1{\phi(v)}=1,
\qquad
\mu(r)=\mu(D).
\tag{925.34}
\]

The positive `D` count on `D~Q/s` gives

\[
\sum_{D\asymp Q/s}\sqrt D\ll (Q/s)^{3/2}.
\tag{925.35}
\]

Combining with the Parseval prefactor `sqrt(Q)/log P` and the lift coefficient gives

\[
|\mathcal T_{v=1}^{\rm clean}|
\ll
\frac{Q^2}{\log P}
\sum_s\frac1{s^{3/2}\phi(s)}
\ll
\frac{Q^2}{\log P}.
\tag{925.36}
\]

Restoring the physical Route125 `L` removes this only negative logarithm.  Thus the current method reaches the critical `Q^2` scale exactly.

This is an upper-bound obstruction, not a lower bound.  G925 does not claim the actual `v=1` packet is of size `Q^2`; it proves that the certified positive architecture supplies no smaller scale.

---

## 10. Why fixed `v>1` is not deleted by size alone

For any fixed squarefree `v`, the main re-summed bound has relative factor

\[
\asymp v^{-5/2}.
\tag{925.37}
\]

That is a useful numerical constant but not a negative power of `L`.  Therefore the argument does not justify

\[
\text{“only }v=1\text{ survives.”}
\]

What is proved is that the dangerous family is compressed to a polylogarithmic `v` collar.  The `v=1` top shell is the most canonical member and the largest single positive majorant, but a complete deletion theorem must either treat all `v<=L^B` uniformly or prove a further mechanism that removes `v>1` inside the collar.

---

## 11. Successor theorem target

The exact remaining resource is modulus-family cancellation before positivity.  A robust successor would prove, uniformly for

\[
v,s\le L^{B_0},
\qquad
X\asymp Q/(sv),
\qquad
D>C_*HP,
\]

that

\[
\boxed{
\left|
\sum_{D\asymp X\atop(D,vs)=1}^{\rm sf}
\mu(D)\rho_{s,v,D}S_D
\right|
\ll
\frac{P\sqrt H}{\log P}
X^{3/2}L^{-A_0}.
}
\tag{925.38}
\]

The exponent `A_0` must be quantitatively larger than the fixed positive restoration budget if the fully restored packet is to gain a negative logarithm.  An `O_A(L^{-A})` version would automatically pay every fixed legal bookkeeping loss.

Possible sources of such a theorem include the still-linear `mu(D)` modulus sign, root-number/`kappa` correlations, or a sampling theorem that avoids complete positive enlargement.  G925 proves none of these; it only isolates the exact place where such cancellation must enter.

---

## 12. Claim ledger

| Claim | G925 verdict |
|---|---|
| G867/G868 Parseval recovers the material `H` | frozen hostile-certified input |
| exact coherent complement is `v=r/D` | frozen G826 exact bridge |
| physical pre-Poisson shell sign is `mu(v)mu(D)` | frozen exact input |
| `(v,D)=1` on physical squarefree support | exact |
| weighted coprime count (925.3) | **PROVED elementary** |
| main retained-`v` tail is `V^{-3/2}` after global re-summation | **PROVED** |
| inclusion-exclusion error is only `Q L^{O(1)}` globally | **PROVED** |
| `v>L^{B(R)}` arbitrary-fixed-log negligible | **PROVED COMPONENT THEOREM** |
| one universal fixed `B_0` gives every `L^{-R}` by this argument | **NO / not proved** |
| `v=1` has coefficient `1` and `D=r` | **EXACT** |
| positive `v=1` restoration has clean scale `Q^2/log P` | **PROVED from G868** |
| Route125 `+L` consumes that clean prime-density log | frozen G868 ledger |
| `v=1` therefore has certified spare negative log | **NO** |
| all fixed `v>=2` are negligible merely from `v^{-5/2}` | **NO** |
| residual family compressed to `v<=L^{B(R)}` | **YES** |
| outer `mu(D)` survives the fixed-`D` Parseval step if modulus triangle is not taken | **YES, exact chronology** |
| signed modulus-family saving (925.38) | **OPEN successor theorem** |
| full M2 deletion | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 13. Provenance

Frozen/hash-valid project inputs verified during G925:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
ffc8b352f1aebcf86f7fad94fb21451cb643b6681f2fbddd514811ee1dc432d9  tasks/G925.md
352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0  outputs/G867/RESULT.md
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  outputs/G868/RESULT.md
10841c303568df01ff63e554fedd0329c0716b80546b5341d7633cdac64ed8e1  outputs/G826/RESULT.md
```

All three RESULT inputs were checked read-only and sidecar-hash-valid.

No external theorem was newly imported.  No web theorem is needed.  No target average, Lean/lake command, or push was used.

Strict-blind fence: G869 and Route411 were not read.

---

## Parent-facing reusable statement

> **G925 localizes the post-Parseval M2 logarithmic wall to a polylogarithmic complementary-divisor collar.** Keep the G868 coherent shell as `r=vD` instead of summing `D|r` immediately.  The exact coefficient is `mu(v)mu(D)/phi(v)` and squarefreeness forces `(v,D)=1`.  On the large shell G868 gives `|S_D| << P sqrt(H D)/log P`.  Elementary inclusion-exclusion yields `sum_{D~X,(D,v)=1} sqrt D << X^(3/2) phi(v)/v + X^(1/2) tau(v)`.  With `X~Q/(sv)` and `P/sqrt H=sqrt Q`, the main global `v` tail is therefore `Q^2/log P * sum_{v>V}v^(-5/2) << Q^2/log P * V^(-3/2)`; the inclusion-exclusion error is only `Q polylog`, hence power-small.  The already-certified small-`D` shell is also power-small.  After the Route125 `+log N` factor cancels `1/log P` and after a fixed restoration budget `L^C`, one gets `Q^2 L^C V^(-3/2)`.  Thus for every requested `R` one can choose a fixed `B=B(R,C)` so that all `v>L^B` are `O_R(Q^2L^(-R))`.  The quantifiers matter: one universal `B_0` does not by this positive argument give every `R`.  At `v=1`, one has the top shell `D=r`, coefficient `1`, and untouched outer sign `mu(D)`.  Positive modulus restoration gives exactly `Q^2/log P` clean and therefore `Q^2` after the physical Route125 logarithm, so no spare log is certified.  Fixed `v>1` inside the collar also remain potentially critical up to a constant `v^(-5/2)`, so G925 does not claim that only `v=1` survives.  The next theorem must gain a logarithm from the signed modulus family `sum_D mu(D) rho_{s,v,D} S_D`, uniformly for `v` in the polylog collar, before the modulus triangle inequality spends `mu(D)` and the still-linear root-number/kappa structure.  M2 and Goldbach remain open.
