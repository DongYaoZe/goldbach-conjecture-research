# G541 TRACE — latest-literature audit for any fixed aggregate gain beyond the I30 `15/8` wall

Date: 2026-08-31
Durable child: `goldbach-g541-260831`
Logical session: `s_912c203fa25243386b0315ee`
Session run: `r_7da1e18913d7a6a76fb1aaaa`

## Constraints observed

- The task packet and `00_RESEARCH_PROTOCOL.md` were read before the substantive audit.
- All project writes were kept under `outputs/G541/`.
- No Lean/lake command was used.
- No git push/reset/rebase/clean was used.
- Shared synthesis/routes and sibling outputs were read only.
- Fixed adversarial Goldbach target `N` was retained throughout.
- The audit distinguishes a theorem on one fixed modulus/component from a theorem on the full averaged physical modulus family.
- Local principal/zero pieces are not silently discarded: G541 audits the already-isolated off-zero balanced Type-II wall only.
- Corrected/withdrawn results were not used as positive evidence.

## 1. Exact starting point

The maintained Route226/G521 I30 theorem target is the hostile-certified Route214/G501 transformed packet

\[
Q=P^{1+o(1)},\qquad L=M=P^{1/2+o(1)},
\]
with fixed numerator `A` (power-level conductor already audited in G501), divisor-bounded Vaughan/twist arrays, and a physical modulus family of cardinality

\[
|\mathcal C(P)|=P^{1+o(1)}.
\]

The theorem-facing quantity can be written

\[
\mathcal T(P)
=
\sum_{C\in\mathcal C(P)}
\left|
\sum_{l\sim L}\alpha_l
\sum_{m\sim M}\beta_m
 e_C(A\overline{lm})
\right|.
\tag{1.1}
\]

The current certified bound is

\[
\boxed{\mathcal T(P)\ll P^{15/8+o(1)}}.
\tag{1.2}
\]

The smaller companion Type-I/Type-II contribution `P^(11/6+o(1))` is not binding and is not the target of G541.

For fixed `alpha>8/15`, `P=N^alpha`, an aggregate improvement

\[
P^{15/8+o(1)}\to P^{15/8-\kappa+o(1)}
\]
would close that I30 mesoscopic sector exactly if

\[
\boxed{\kappa>15/8-1/\alpha}.
\tag{1.3}
\]

Thus **any fixed legal `kappa>0` is meaningful**. The question is whether a theorem existing by 2026-08-31 supplies one after exact family restoration.

## 2. Outer absolute values and signed structure

The physical modulus family descends from signed Möbius/kappa arithmetic, but (1.1) is already an `L^1` modulus target. Dualizing the absolute values introduces arbitrary unit phases `zeta_C`:

\[
\mathcal T(P)
=
\sup_{|\zeta_C|\le1}
\left|
\sum_C\zeta_C
\sum_{l,m}\alpha_l\beta_m e_C(A\overline{lm})
\right|.
\tag{2.1}
\]

Therefore a theorem that genuinely improves (1.2) must either

1. average the `C` family while allowing arbitrary outer coefficients `zeta_C`, or
2. act before the absolute value in an exact stronger project reformulation whose restoration still gives (1.1).

A theorem for each fixed `C` separately does **not** inherit cancellation from the original Möbius sign after the `L^1` target has been formed.

This is the family-restoration test applied below.

## 3. The universal fixed-modulus threshold

The trivial balanced inner sum has size `P^{1+o(1)}`. Suppose a fixed-modulus theorem gives the optimistic pointwise bound

\[
|W_C|\ll P^{1-\delta+o(1)}.
\]

Restoring `P^{1+o(1)}` physical moduli by triangle inequality gives

\[
\mathcal T(P)\ll P^{2-\delta+o(1)}.
\]

To improve the existing `15/8` wall one needs

\[
2-\delta<15/8,
\]
hence

\[
\boxed{\delta>1/8.}
\tag{3.1}
\]

This simple threshold is a useful adversarial filter. Any fixed-modulus critical saving at most `1/8` is quantitatively insufficient even before checking whether its kernel matches (1.1).

## 4. Irving: the published higher-moment hierarchy is already optimized

Primary source audited: A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372.

G521 already records Irving Lemma 3.1 in the form

\[
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll
Q\left(
Q^{1/(2k)}L^{(2k-1)/(2k)}M^{1/2}
+L^{(2k-1)/(2k)}M
\right)Q^\varepsilon.
\]

At `Q=P`, `L=M=P^(1/2)` the two exponents are

\[
A_k=7/4+1/(4k),\qquad B_k=2-1/(4k).
\]

They cross at `k=2`, and among integer `k>=1`

\[
\boxed{\min_k\max(A_k,B_k)=15/8.}
\]

Hence reopening the printed Irving moment parameter cannot yield `kappa>0`.

A targeted primary-literature search through 2026-08-31 did not locate an Irving successor theorem with the same decisive combination: fixed numerator, arbitrary balanced Type-II arrays, and a full `L^1` average over the varying `P`-scale modulus family, with exponent strictly below `15/8`. The modern near matches are audited next.

This is a search-based no-match statement, not a proof that no such theorem could exist outside the searched literature.

## 5. Bettin–Chandee: exact legal compression lands back at `15/8` plus a worse term

BC controls arbitrary coefficient sequences in

\[
\sum_{a,m,n}\nu_a\alpha_m\beta_n
 e(\vartheta a\bar m/n).
\]

For the exact I30 packet, the only clean compression that preserves coefficient separability is

\[
n_0=lm\asymp P,
\qquad
\gamma_{n_0}=\sum_{lm=n_0}\alpha_l\beta_m,
\]
with

\[
\|\gamma\|_2\le P^{1/2+o(1)}.
\]

Dualize the outer modulus absolute values into `zeta_C`, put the inverse variable `m_BC=n_0~P`, denominator `n_BC=C~P`, and take the BC frequency variable to be the singleton `a_BC=1`, with `vartheta=A`. G501's conductor calculation gives `1+|A|/P^2=P^{o(1)}`.

The two BC bracket contributions then have total exponents

\[
1+7/10+1/4=39/20,
\]
and

\[
1+3/4+1/8=15/8.
\]

Thus the theorem gives

\[
\boxed{P^{39/20+o(1)}+P^{15/8+o(1)}},
\]
which is dominated by `P^(39/20)` and is worse than Irving's aggregate theorem.

Trying to keep `l,m` as separate BC variables is not legal: the exact phase contains `\overline{lm}` and no one-variable coefficient substitution makes one factor into BC's linear frequency slot without depending on the other varying denominator variable.

So BC supplies **no legal positive aggregate kappa** for (1.1).

## 6. Wright 2026 v2: fixed-factor refinement still gives a binding `39/20` term

Primary source audited: Thomas Wright, arXiv:2604.25177v2, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions* (August 2026 version). Local primary TeX was read directly.

Wright's theorem has phase

\[
e\left(\theta a\bar m/(nR)\right)
\]
with a **fixed** denominator factor `R`, arbitrary `L^2` coefficients, and estimate

\[
(AMN)^{1/2}R^{1/4}
(1+|\theta|A/(MN))^{1/4}
\]
times five bracket terms.

Map the compressed I30 packet as above with

\[
M\asymp P,\quad N\asymp P,\quad A_{\rm W}=1,
\quad R=P^{o(1)}
\]
(the only fixed common factors supplied naturally by the mesoscopic I30 cofactors are subpower). The product of the two coefficient norms and `(AMN)^(1/2)` contributes `P^(2+o(1))`. The five Wright bracket exponents at power scale are

\[
-1/8,-1/8,-1/20,-1/20,-1/8.
\]

Hence the five total terms are

\[
15/8,\quad15/8,\quad39/20,\quad39/20,\quad15/8.
\]

Therefore

\[
\boxed{\text{Wright compressed I30 bound is }P^{39/20+o(1)},}
\]
again worse than Irving.

Wright's product-AP corollaries do average moduli, but they are the output of a dispersion argument for unbalanced convolution discrepancies, require a Siegel–Walfisz factor and fixed residue-size hypotheses, and are not a theorem on the arbitrary balanced reciprocal arrays in (1.1). Reversing the application theorem to infer a stronger Kloosterman-fraction subcomponent would be invalid.

No `kappa>0` is obtained.

## 7. Fixed-modulus complete-Kloosterman advances: all fail the `delta>1/8` restoration threshold

### 7.1 Blomer–Pascadi 2026

Primary source audited: Valentin Blomer and Alexandru Pascadi, arXiv:2607.24311, *Bilinear forms with Kloosterman sums via quadratic characters* (27 July 2026).

Their balanced critical fixed-modulus theorem is valid for all moduli and saves

\[
\delta=1/32
\]
over the trivial complete-Kloosterman bilinear scale.

Even granting, unrealistically favorably, a direct transfer to the reciprocal kernel of (1.1), trivial restoration of the physical modulus family gives

\[
P^{2-1/32}=P^{63/32},
\]
which exceeds `P^(15/8)` by

\[
63/32-15/8=3/32.
\]

Thus it fails before any kernel-conversion loss is paid.

### 7.2 Milićević–Qin–Wu

The arbitrary-modulus balanced fixed-modulus Kloosterman-sum theorem gives a critical saving of order `q^(-1/100)` in its advertised balanced range. Restoring `P` moduli yields the optimistic scale

\[
P^{199/100},
\]
which exceeds `P^(15/8)` by `23/200`.

Again, no aggregate gain.

### 7.3 Pascadi fixed-modulus results

Pascadi's non-abelian amplification theorem has a much stronger **special-factorization** balanced example, reaching saving `c^(-1/12)` for examples such as suitable `p^2` or balanced `pq` moduli. But

\[
1/12<1/8,
\]
so even this optimistic fixed-modulus saving restores only to

\[
P^{23/12},
\]
which is worse than the wall by exactly

\[
23/12-15/8=1/24.
\]

Moreover the I30 physical modulus family contains a varying giant prime and does not uniformly have the favorable fixed factorization required for the strongest example.

Thus **none of the current fixed-modulus complete-Kloosterman records crosses the necessary `1/8` threshold**.

## 8. Pascadi's genuine modulus average: closest positive interface, but its fixed common divisor is only subpower in I30

This is the most important theorem-interface check beyond G521.

Pascadi's Corollary 7.9 (v2) gives an actual `L^1` average over moduli `c~C` divisible by one **fixed common divisor** `q`, with arbitrary coefficients (allowed to depend on `c` under a uniform domination) and a complete-Kloosterman bilinear form. Schematically,

\[
\sum_{c\sim C\atop q\mid c}
\left|\sum_{m,n}\alpha_m(c)\beta_n(c)S(m,n;c)\right|
\]
receives a gain expressed through the chosen factorization `q=dd'e` and the square-full parameter `f`.

The exact I30 modulus in the G501 mesoscopic bridge is, up to notation,

\[
C_{\rm phys}
=(\text{subpower cofactors})\cdot p_2,
\qquad p_2\asymp P,
\]
where the giant prime `p_2` varies over the physical modulus family. Once the short parameters are fixed, the common divisor available uniformly to the family is only

\[
q_{\rm common}=N^{o(1)}=P^{o(1)}.
\]

At critical complete-Kloosterman lengths, Pascadi's Corollary-7.9 gain then contains at best fixed-common-divisor powers such as `q_common^{-1/6}` (up to the detailed minimum), hence only

\[
P^{-o(1)},
\]
not `P^{-\kappa}` for any fixed `kappa>0`.

Trying instead to choose the giant prime `p_2` as the fixed divisor destroys the average: `p_2` itself varies. Splitting the family according to `p_2` leaves essentially one giant-prime slice at a time and then requires restoration of the full `P^{1+o(1)}` family. No printed theorem simultaneously averages this varying fixed divisor and preserves its gain.

Therefore Pascadi's short-modulus average is a **real near-match but not a full Route226 match**. It supplies no fixed aggregate kappa on the physical I30 family.

## 9. Trace-function bilinear forms: fixed prime modulus, too small even under a favorable hypothetical match

Primary source audited: Fouvry–Kowalski–Michel–Sawin, arXiv:2511.09459, *Bilinear forms with trace functions*.

Their Type-II theorem is for a **fixed prime modulus** and trace functions whose underlying sheaves satisfy specified geometric monodromy conditions. If one optimistically ignores the sheaf mismatch and inserts the balanced lengths

\[
M=N=q^{1/2},
\]
the theorem's moment parameter `\ell` gives a pointwise saving

\[
\delta_\ell=(\ell-7)/(8\ell^2).
\]

The best integer value occurs at `\ell=14`:

\[
\boxed{\delta_{\rm best}=1/224.}
\]

This is far below the necessary `1/8`; trivial family restoration gives

\[
P^{2-1/224}=P^{447/224},
\]
which is worse than `15/8` by `27/224`.

In addition, the reciprocal rank-one phase in (1.1) is not automatically in the paper's favorable nonabelian/gallant monodromy class. Hence `1/224` is only an optimistic stress test, not a legal positive I30 application.

Older prime-modulus trace/Kloosterman bilinear savings such as `1/64` likewise fail the `1/8` restoration threshold.

## 10. Spectral large sieve: no theorem located with the required averaging axis

Current spectral advances were checked in two forms:

1. exceptional-spectrum large-sieve inequalities at a **fixed level** (including Pascadi/Blomer–Pascadi applications);
2. prime-distribution theorems using Deshouillers–Iwaniec-type spectral large sieve with special well-/triply-well-factorable modulus weights.

Neither is a theorem of the form (2.1) with an arbitrary outer unit sequence `zeta_C`, fixed numerator, and balanced reciprocal Type-II arrays.

A direct Cauchy reduction of (1.1) would require a second moment at least as strong as

\[
\sum_{C\sim P}|W_C|^2
\ll P^{11/4-2\kappa+o(1)}
\tag{10.1}
\]
for a desired `L^1` bound `P^(15/8-kappa)`. No checked current spectral large-sieve statement yields (10.1) for the exact reciprocal packet with arbitrary physical-modulus coefficients.

Converting `e_C(A\bar n)` to complete Kloosterman sums by finite Fourier expansion introduces a full dual-frequency family and moves the signed sequence into `L^2` energy; the fixed-level spectral theorems do not recover the missing arbitrary `C`-family cancellation for free.

Thus the spectral route is a **new-theorem target**, not a current black-box improvement.

## 11. Prime-AP distribution theorems are not reversible reciprocal estimates

### Lichtman / Maynard / factorable-modulus distribution

Recent beyond-square-root prime-distribution theorems obtain strong mean values when the modulus coefficient is well-, triply-well-, or explicitly multiply-factorable. Those are theorems about prime/AP discrepancies with special coefficient structure. The exact I30 theorem target (1.1) has arbitrary balanced Vaughan arrays and, after `L^1` dualization, arbitrary unit coefficients on the physical modulus family. No legal argument identifies those coefficients with the required well-factorable class.

Therefore the AP conclusions cannot simply be imported as a stronger reciprocal Type-II estimate.

### Runbo Li 2026 v6

Very recent primary source checked: Runbo Li, arXiv:2602.20917v6, *Primes in arithmetic progressions to large moduli and refinements of Harman's sieve*.

The current paper proves mean-value theorems for primes with bilinear modulus weights up to `x^(9/17)` and trilinear forms up to `x^(17/32)`, using Harman-sieve constructions and existing arithmetic Type-II inputs. Its Theorem 1.1, for example, controls a prime/AP discrepancy weighted by divisor-bounded sequences `lambda_{1,q1} lambda_{2,q2}` under explicit inequalities on `Q1,Q2`.

This is not a black-box theorem for the reciprocal kernel (1.1), nor for arbitrary balanced Vaughan subcomponents. Using the final prime-distribution conclusion to infer an improved estimate for one internal Type-II component would reverse the logical direction of the proof and violate the task's component-vs-whole discipline.

So this very recent paper does not supply a legal I30 kappa.

## 12. Dong–Robles–Zeindler 2026: excluded as positive evidence by the current correction

The local workspace contains a v1 source of arXiv:2601.00292 that advertised a `1/12` balanced Kloosterman-fraction saving. Current e-print metadata records the authors' correction:

- equation (2.53) missed a factor `L^2`;
- `L^5` becomes `L^7`;
- the remaining argument is valid but **does not lead to the improved bound as claimed**.

Accordingly G541 does not use the advertised improvement as a theorem. Its old `P^(23/12)` comparison in G521 remains only a historical/negative scale diagnostic; it is not current positive evidence.

## 13. Outcome of the primary-literature search through 2026-08-31

The targeted search included:

- Irving and successors / reciprocal sums over primes;
- Bettin–Chandee and Wright v2;
- Pascadi v2 and Blomer–Pascadi 2026;
- Milićević–Qin–Wu arbitrary-modulus Kloosterman bilinear forms;
- trace-function bilinear forms;
- spectral large-sieve directions;
- factorable-modulus prime-distribution results;
- Runbo Li v6 and other very recent 2026 material;
- current correction status of Dong–Robles–Zeindler.

No checked **current** primary theorem gives a legal fixed

\[
\boxed{\kappa>0}
\]
in the full Route226 aggregate target (1.1).

The correct literature-dependent statement is therefore

\[
\boxed{\kappa_{\rm currently\ located}=0.}
\tag{13.1}
\]

This is a theorem-interface no-go for the audited current literature, **not** a proof of mathematical optimality of `15/8`.

The closest genuine averaged-modulus theorem is Pascadi Corollary 7.9, but its common divisor must be fixed; in the actual I30 family the fixed common part is only `P^o(1)` while the `P`-scale giant factor varies. The closest fixed-modulus records have pointwise savings strictly below the necessary `1/8` family-restoration threshold.

## 14. Exact successor theorem after G541

The maintained next theorem can be stated without ambiguity:

> For the exact fixed-target I30 transformed packets with `Q=P^(1+o(1))`, `L=M=P^(1/2+o(1))`, fixed numerator `A`, and the certified divisor-bounded Vaughan/twist arrays, prove for some fixed `kappa>0`
> \[
> \sum_{C\in\mathcal C(P)}
> \left|
> \sum_{l\sim L}\alpha_l
> \sum_{m\sim M}\beta_m
> e_C(A\overline{lm})
> \right|
> \ll P^{15/8-\kappa+o(1)}.
> \]

Equivalently a pre-absolute-value/vector-valued theorem is acceptable only if exact restoration implies this `L^1` estimate.

Promising genuinely-new directions would have to add one feature absent from the current black boxes:

1. cross-modulus reciprocal cancellation with arbitrary outer coefficients;
2. a spectral second moment of strength (10.1) for the exact fixed-numerator packet;
3. a varying-common-divisor extension of Pascadi's modulus-average theorem that gains a fixed `P` power after the divisor family is restored;
4. special use of the actual Möbius/kappa arithmetic before the outer absolute values, with an exact global reformulation.

## 15. Reproducibility and provenance

`outputs/G541/exponent_audit.py` was run successfully with exact rational arithmetic. It verifies:

- fixed-modulus restoration threshold `delta>1/8`;
- Pascadi special-composite optimistic aggregate `23/12`, excess `1/24`;
- Blomer–Pascadi all-moduli optimistic aggregate `63/32`, excess `3/32`;
- Milićević–Qin–Wu optimistic aggregate `199/100`, excess `23/200`;
- older prime Kloosterman `1/64` optimistic aggregate `127/64`, excess `7/64`;
- FKMS hypothetical best balanced trace saving `1/224`, aggregate `447/224`;
- BC compressed terms `39/20` and `15/8`;
- Wright compressed terms with binding `39/20`.

Selected local SHA-256 provenance at audit time:

- `tasks/G541.md`: `073AFC1DFE34513254719E468546F8563CE5F2632AC39357D6C47BBAFB8DD54C`;
- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`;
- Route214: `149164B55F18C343DB7A287BC6040CC3D73E5C829D39A7628A43903B9D34194F`;
- Route226: `573EF58CFED81C40D31183227771CA4D620FA1FF2864FA527E5EE890E494A72`;
- G501 RESULT: `0273E0FFC5ABA86F29A02469319C53519C796C349A4F13C2ABC8295562797DDF`;
- G521 RESULT: `069914DB8204C55883113265A0E22E8EC4C9384377EAA7F71E59698619386099`;
- Bettin–Chandee cached primary: `2755E3FDBF4F5E12E5EC1763FB3FCFFF2BFC5D5874657E8A105FCE8BC49CBB22`;
- Wright v2 local TeX: `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`;
- Blomer–Pascadi local TeX: `77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`;
- local DRZ v1 source (not positive authority): `614CFBC06261CE6EE27D40AA3090EC8AD9B03E4A36438E83C1D7AF98795843A8`;
- Runbo Li v6 source tar: `B0FC912E5FA29B6D14A6D17DE487E67C703A9CAD87888AB39E9464A3D97AE392`.

No Lean/lake was used. No push was performed. Goldbach remains open.
