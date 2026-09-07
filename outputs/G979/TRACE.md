# G979 TRACE — Mellin scale-coupling for unrestricted U1 beta=4/7

Date: 2026-09-01
Task: `tasks/G979.md`
Durable child: `goldbach-g979-260901`
Logical session: `s_de0895a4150cc7deaccece28`

## T01 — protocol and durable setup

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G979.md` before substantive analysis. Started a new durable logical session and Goal plan, then bound `goldbach-g979-260901` to the session.

Guardrails retained throughout:

- one fixed sufficiently large adversarial even target `N`;
- no target averaging;
- exact physical one-count and sign chronology;
- no reuse of Mobius/kappa/root-number signs after positivity;
- no Lean/lake;
- no push;
- writes restricted to `outputs/G979`;
- finite diagnostics are not infinite proofs.

## T02 — frozen dependency gate

Read and hash-verified frozen project ancestry:

- G818: unrestricted seven-prime canonical partition / `O(L^6)` scale entropy;
- G860: unrestricted strict-interior integration and endpoint whole-shell sparsity;
- G909: hostile-promoted prescribed-seven-window endpoint, best exponent `-8/5`;
- G911: coherent-scale endpoint obstruction and `22/5` unrestricted comparison benchmark;
- G912: hostile integration retaining unrestricted beta=4/7 as OPEN.

Also read the cached primary Irving TeX. The immediately adjacent G978 task had no completed result at the dependency gate and was not used as evidence.

## T03 — exact aggregate product-shell Mellin transform

Instead of enumerating all six-dimensional internal scale cells, start from the recombined physical residual integer `r`. A fixed smooth shell weight `W(r/R)` has the exact Mellin inversion

```text
W(r/R) = (1/2pi) integral Wtilde(t) (r/R)^(it) dt.
```

Therefore any exact physical residual sum can be represented with one Mellin frequency `t`. The fixed smooth transform has arbitrary-power decay, so polylogarithmic truncation is harmless at any requested fixed log precision.

This proves that explicit `O(L^6)` cell enumeration is not necessary merely to impose `r~R`. It does not create a saving because `|r^(it)|=1`.

## T04 — exact six-dimensional internal scale geometry

For the ordered prime factors `r=pi_1...pi_7`, set `y_j=log pi_j` and `s=sum y_j=log r`. Define

```text
u_j = y_j - s/7,  j=1,...,6.
```

Then the seventh coordinate is forced by `sum u_j=0`. Hence at fixed product scale the relative scale shape has exactly six independent linear coordinates. This is the continuous/Mellin counterpart of G818/G860's `O(L^6)` canonical entropy.

## T05 — zero scale-frequency obstruction

Model the canonical scale-cell amplitudes `S_k` on a finite six-dimensional box and take their DFT. The unrestricted physical union is exactly the zero frequency:

```text
S_hat(0) = sum_k S_k.
```

Parseval controls the total energy over all frequencies but provides no special deficit at frequency zero. Cauchy on the zero mode exactly reproduces the positive `number_of_cells * per_cell_bound` estimate when only uniform cell bounds are known.

Thus a scale Fourier transform is a coordinate change, not itself a cancellation theorem.

## T06 — positive first-moment invariance under exact recombination

The canonical cells are disjoint in `r`. If `a=sum_k a^(k)`, then exactly

```text
sum_r |a_r| = sum_k sum_r |a_r^(k)|.
```

So recombining the cells before theorem application removes the explicit phrase “pay `L^6` cells” but does not reduce the positive `ell^1` mass seen by a theorem which subsequently triangles the aggregate coefficient.

At beta=4/7 the actual comparison is therefore still prescribed density `R L^(-7+o(1))` versus unrestricted whole-shell density `R L^(-1+o(1))`.

## T07 — direct Irving Type-I source check

Read Irving's cached primary TeX at the exact Type-I definition/proof. For `beta_m=1`, the proof writes

```text
W <= sum_l | sum_m e(a overline(lm)/q) |
```

before applying the incomplete reciprocal/Weil estimate. The averaged Type-I lemma then has the usual `(LM+Q^(3/2)L)` shape.

This source order is decisive. A Mellin-twisted grouped coefficient

```text
alpha_l(t) = sum_{rd=l} c(r,d) r^(it)
```

satisfies

```text
|alpha_l(t)| <= sum_{rd=l}|c(r,d)|.
```

If Irving is applied frequency-by-frequency, the twist is erased by the outer triangle before reciprocal cancellation. If frequencies are recombined first, one returns to the original aggregate coefficient and the same triangle. Therefore no Mellin repartition which ultimately returns to the present Type-I lemma can provide cross-scale cancellation.

A current arXiv check on 2026-09-01 found Irving 1301.6372 live; no withdrawal/correction marker affecting this interface surfaced.

## T08 — quantitative root-entropy ledger

Use the strongest frozen endpoint normalization: G909 gives prescribed exponent `-8/5`. Replacing `L^-7` by unrestricted `L^-1` gives the G911 comparison exponent `22/5`.

Grant a fantasy perfect square-root gain in `d` independent scale directions. Then

```text
E_d = 22/5 - d/2,  0 <= d <= 6.
```

Even at `d=6`, `E_6=7/5`. Since the target requires exponent `<-1`, full six-dimensional root entropy is still short by `12/5` logs. Pure root-entropy closure would require `d>54/5`, while only six scale directions exist.

This is a conditional comparison diagnostic, not an impossibility theorem for a stronger arithmetic operator.

## T09 — exact centered character transform

For prime hard modulus `n`, define

```text
tau(chi) = sum_y^* chi(y) e_n(y).
```

Multiplicative Fourier inversion gives

```text
e_n(A/x) = 1/(n-1) sum_chi tau(chi) conj(chi(A)) chi(x).
```

The principal Gauss sum is `-1`, so the exact physical centered kernel satisfies

```text
K_n(x) = e_n(A/x) + 1/(n-1)
       = 1/(n-1) sum_{chi != chi0} tau(chi) conj(chi(A)) chi(x).
```

Thus project centering is exactly principal multiplicative-character removal. Combining this with the shell Mellin transform gives a genuine low-dimensional pre-Irving transform.

No unjustified factorization of the full physical residual coefficient into seven independent prime weights is made.

## T10 — character Plancherel hostile normalization

At beta=4/7, `n~N^(4/7)`, `r~N^(1/7)`, `p~N^(5/14)`, and `rp~N^(1/2)`. After harmless fixed shell subdivision if needed, `(r,p)->rp` is injective and the products are distinct modulo `n`.

For `C_chi=sum c_{r,p} chi(rp)`, character orthogonality gives

```text
sum_chi |C_chi|^2 = (n-1) sum_{r,p}|c_{r,p}|^2.
```

For nonprincipal characters `|tau(chi)|^2=n`, so Cauchy in the centered character expansion yields only

```text
|sum c_{r,p} K_n(rp)| << sqrt(n * sum |c|^2).
```

For `K` unit-size pairs this is `sqrt(nK)`, while trivial is `K`. The physical support has at most `K<<RG=N^(1/2)<n`, so bare character Plancherel is worse. At maximal support the loss ratio is `N^(1/28)=H^(1/2)`.

Therefore a successful character theorem must exploit arithmetic correlation between Gauss phases and the actual physical coefficient, not mere character orthogonality.

## T11 — successor theorem

The shortest honest successor keeps the complete unrestricted `r` sum inside the reciprocal norm before the Type-I outer triangle and proves `N L^(-1-delta)` after certified restoration.

Equivalent transformed form: prove a weighted nonprincipal-character/Mellin estimate for the exact coefficient

```text
sum_{chi != 1} tau(chi) conj(chi(A)) chi(p)
    sum_r a_r chi(r) r^(it)
```

uniformly over the physical Mellin range and selectors, beating raw Plancherel by a genuine arithmetic amount.

In the best G909/G911 comparison, even gifting full six-scale root entropy leaves a need for `>L^(-12/5)` additional reciprocal cancellation; relative to the unrestricted positive baseline the total new gain remains `>L^(-27/5)`.

No such theorem is proved.

## T12 — diagnostic checker

Created dependency-free `outputs/G979/checker.py`. It verifies:

- centered nonprincipal character expansion on several small prime moduli;
- Gauss/character energy numerically;
- multiplicative Plancherel on an injective toy product set;
- finite DFT zero-mode identity and Parseval;
- the exact rational root-entropy comparison ledger.

Output:

```text
PASS centered multiplicative-character expansion maxerr= 1.0925547913453373e-14
PASS multiplicative Plancherel on injective product set relerr= 9.09131049353187e-15
PASS DFT zero-mode identity and Parseval
PASS ideal d-dimensional root-entropy ledger
d_to_exponent= [(0, '22/5'), (1, '39/10'), (2, '17/5'), (3, '29/10'), (4, '12/5'), (5, '19/10'), (6, '7/5')]
full_6d_exponent=7/5; extra_logs_needed_beyond_full_root_entropy=12/5+delta
ALL_G979_DIAGNOSTIC_CHECKS_PASSED
```

Finite checks are diagnostic only.

## T13 — claim discipline

Promoted as proved:

- one-Mellin aggregate shell representation;
- exact six relative scale coordinates;
- zero-mode identity and Plancherel barrier;
- positive first-moment invariance under disjoint recombination;
- present-Type-I Mellin no-gain interface;
- exact centered nonprincipal character representation;
- bare-character-Plancherel normalization loss.

Comparison/conditional only:

- `E_d=22/5-d/2` and the `12/5` remaining log gap, because these inherit the frozen G909/G911 endpoint normalization.

Not promoted:

- any unrestricted beta=4/7 endpoint deletion;
- any whole-U1 closure;
- Goldbach.

## T14 — provenance

See `SOURCE_MANIFEST.txt`. No external theorem is used positively to claim a new saving. Irving is used to certify the existing Type-I interface. The new transform identities are direct algebra.

Pre-freeze validation, final RESULT hash/freeze and durable completion are recorded after those operations. RESULT.md will not be modified after freeze.
