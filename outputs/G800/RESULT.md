# G800 RESULT — hostile audit of Bado double Heath–Brown factorization ranges

Cutoff: 2026-09-01  
Target: one adversarial sufficiently large fixed even integer `N` throughout.  
Audited object: Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem* (author-uploaded preprint, 19 Aug 2026), especially Lemma 4.4 and Proposition 4.5, against Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522v1, especially Lemma 3.3 and Propositions 3.2 and 5.2.  
Overall status: **the principal exponent polytope is consistent, but Proposition 4.5 is NOT certified as written because three source-interface gaps remain. No irreparable uncovered exponent cell was found. Goldbach remains OPEN.**

## 1. Executive verdict

The double Heath–Brown idea is structurally sound. Applying the `k=3` identity separately to `Λ(r)` and `Λ(q)` gives at most twelve factor variables. If there is a factor on the medium scale, Bado sends the box to Lichtman Proposition 5.2. If there is no medium factor, each of the two prime expansions must contribute exactly one large variable, leaving a very small product of the other factors; that complementary box is intended for Lichtman Proposition 3.2. The main exponent calculations (Bado (29)–(31)) really do reduce to the three facets of the stated function

`vartheta(s)=min((1+s)/2, (32-34s)/39, 57/64-3s/2)`

when `theta=7/32`. The complementary two-large region also has a genuine fixed exponent reserve

`2/3 - 153/256 = 53/768`.

However the proof as currently written has three non-cosmetic theorem-interface defects.

1. **Lower Type-II epsilon gap (`proved defect`, repair plausible).** Bado classifies a Type-II factor by `A=x^nu` with `epsilon <= nu <= 1/3-epsilon` and then prescribes
   `D1=x^(nu-2epsilon)`.
   For `epsilon <= nu < 2epsilon` this is `<1`, so the claimed factorization and the dyadic block `Q1~D1` do not exist in the form required by Proposition 5.2. At the exact lower boundary `nu=epsilon`, even replacing `D1` by `1` does not satisfy the strict first condition `Q1 < A x^(-epsilon)`. The paper checks `D3>=1` but not `D1>=1`.

   A standard repair is to introduce two distinct margins, for example take the Heath–Brown medium threshold `eta=4 epsilon_source`. Then every Type-II variable has `nu>=4 epsilon_source`, so `D1=x^(nu-2 epsilon_source)>=x^(2 epsilon_source)`. The no-medium complement then has `M<=x^(40 epsilon_source)` instead of `x^(10 epsilon_source)`. This remains source-legal for sufficiently small `epsilon_source`: the conservative complementary inequality still has room because its smaller positive root is about `0.00219757`. This repair is not written in Bado's parameter hierarchy, so G800 does not silently insert it into the theorem.

2. **Double-log bookkeeping gap (`proved defect`, repair plausible but must be written).** Lichtman's Heath–Brown identity (Lemma 3.3) contains one factor `log n1`. Bado applies the identity separately to both `Λ(r)` and `Λ(q)`, so a generic product box carries **two logarithmic factors**, one from each expansion. Nevertheless Lemma 4.4 says there is “one possible logarithmic factor”, and the complementary argument says there is “at most one logarithmic factor on a large variable”. Those statements do not follow from the displayed double identity and are literally false in general.

   This matters at the source interface. Lichtman Proposition 3.2 explicitly states the unweighted result and an extension with **one** factor `log n1`; it does not state a two-log version. Proposition 5.2 requires its two convolution coefficients to be 1-bounded. Thus the current text cannot cite the source theorem verbatim for a box carrying both Heath–Brown logs. A repair should prove a two-log removal/normalization lemma, uniformly on every required subinterval, before applying the source theorem. Since each logarithm is only polylogarithmic and the discrepancy estimates permit arbitrarily large logarithmic savings, such a repair looks elementary, but it must be supplied rather than assumed.

3. **Wrong truncation lemma for the long Type-II coefficient (`proved citation/interface defect`, repair plausible).** Bado writes that a divisor-bounded long coefficient `beta_v` can be truncated to polylogarithmic size “by Lichtman's Lemma 4.3”. That is not what Lichtman's Lemma 4.3 says. Lichtman's Lemma 4.3 says that truncating a *Siegel–Walfisz rough sequence* `alpha_n` by the condition `tau(n)<=log^C x` preserves its Siegel–Walfisz property. The negligibility of large divisor-bounded coefficients in Lichtman's own proof is obtained first from his Lemma 4.1 (a Shiu-type divisor bound in progressions), after which Lemma 4.3 is used only to preserve the short coefficient's Siegel–Walfisz condition.

   Bado therefore needs a separate Lemma-4.1/Shiu-style reduction for `beta_v`, with the actual modulus `ell d`, interval lengths, and summations checked. The available scales make such a repair plausible: the long variable is at least roughly `x^(2/3)` while the modulus is below about `x^(153/256)`, leaving a fixed exponent reserve. But the cited lemma does not by itself establish the reduction.

Because these three gaps occur before the source theorems may legally be invoked, **G800 cannot certify Proposition 4.5 as presently written**. Equally importantly, the hostile audit did **not** find a principal-exponent cell that remains uncovered after the natural margin repair. The status is therefore “proof-interface repair required”, not “factorization strategy refuted”.

---

## 2. Reconstruction of the double Heath–Brown polytope

Write

- `r ~ N^rho`, `21/50 < rho < 1/2`;
- `q ~ N^L`, `L=1-rho`, hence `1/2 < L < 29/50`;
- after one Buchstab prime, `ell ~ N^s` with
  `max(1/9,2L-1)+epsilon < s < 19/96-epsilon`.

For each of `Λ(r)` and `Λ(q)`, Lichtman's Lemma 3.3 with `k=3` has terms

`mu(m1)...mu(mj) log(n1)`

with at most `2j<=6` factor variables. Double expansion therefore produces at most twelve variables. The `m_i` from each individual expansion have their usual `R^(1/3)` cutoff; after dyadic subdivision every factor is rough whenever the full prime variable is restricted to be `z0`-rough.

Fix a decomposition threshold `eta>0`. A factor exponent is called

- small if `<eta`;
- medium if in `[eta,1/3-eta]`;
- large if `>1/3-eta`.

If there is no medium factor, the `r` expansion cannot consist entirely of small factors, because it has at most six factors and `r>N^(21/50)`, whereas their product would be `<N^(6eta)`. It cannot contain two large factors, because their product exceeds `N^(2/3-2eta)>N^(1/2)>r` for small `eta`. Hence exactly one large factor comes from the `r` expansion.

The same reasoning applies to the `q` expansion. Not all factors can be small because `q>N^(1/2-o(1))`; two large factors would exceed `N^(2/3-2eta)`, which is larger than `q<N^(29/50+o(1))` for sufficiently small `eta`. Thus exactly one large factor comes from the `q` expansion. At most ten remaining factors are small, so their product obeys

`M <= N^(10 eta)`.

This proves the required **priority dichotomy**:

- if a medium factor exists, use Type II;
- otherwise there are exactly two large factors, one from each expansion, and a small residual product.

Bado's phrase “exactly one of the following alternatives occurs” is stronger than the proof: a box may possess a medium factor and also happen to have two large variables. This is a wording defect, not a coverage defect, because the actual application can and should give priority to Type II whenever a medium factor exists.

No separate single-large/terminal cell survives the no-medium complement. This is exactly the benefit of decomposing both prime variables rather than only one.

---

## 3. Type-II source map to Lichtman Proposition 5.2

Let the isolated medium factor have size

`U=A=x^nu`,

and group all remaining prime-factor variables into `V~x/U`, where the local product scale is `x~rq~N` up to the paper's polylogarithmic product cutoff. After freezing the moving Buchstab cutoff, Bado wants the remaining lower-sieve level

`D_ell = x^(vartheta_* - s)`,

where `vartheta_*=vartheta(s)-C epsilon`.

The proposed well-factorable split is

`D1=x^(nu-2epsilon)`,
`D3=x^(vartheta_*-s-nu+2epsilon)`,

with source parameters

`Q1~D1`, `Q2~x^s` (the prime `ell`), `Q3~D3`.

Ignoring only the reserved negative epsilon margins, Lichtman's four conditions become:

1. `Q1 < U x^(-epsilon)`;
2. `U^2 Q2 Q3^2 < x^(1-8epsilon)`;
3. `|N|^theta U Q1 Q2^5 Q3^2 < x^(2-15epsilon)`;
4. `(UQ3/Q2)^(2theta) U Q1 Q2^5 Q3^2 < x^(2-15epsilon)`.

Because the residue is the adversarial Goldbach target and `x=N/polylog(N)` at worst, `|N|<x^(1+epsilon)` for every fixed positive epsilon and all sufficiently large `N`; this source quantifier is legal.

The principal exponents in conditions 2–4 are exactly

- `2 vartheta_* - s`;
- `theta + 2 vartheta_* + 3s`;
- `2theta(vartheta_*-2s)+2vartheta_*+3s`.

With `theta=7/32`, these respectively require

- `vartheta_* < (1+s)/2`;
- `vartheta_* < 57/64 - 3s/2`;
- `vartheta_* < (32-34s)/39`.

So the displayed `vartheta(s)` is algebraically correct. The endpoint `s=19/96` is also not where `D3` fails: at that endpoint the active branch is `vartheta=19/32`, and

`vartheta - s - 1/3 = 1/16`.

Hence `D3` has a substantial principal margin even at the top of the permitted `s` range. The missing lower-bound check is instead `D1>=1`, as identified in the executive verdict.

### Coefficient independence

After Bado's cutoff-freezing step, the modified sieve weight depends on a fixed interval endpoint `Y`, not on the running prime `ell`. The well-factorable factor sequences for `d=d1d3` can therefore be fixed on each short `ell` interval. The Heath–Brown coefficients depend on the chosen dyadic factor box, not on `ell`, `d1`, or `d3`. The prime indicator of `ell` is just the 1-bounded `Q2` coefficient allowed by Proposition 5.2. Thus no running-modulus dependence was found in the intended coefficient arrays, **provided** the separate truncation and log-removal repairs are made before invoking Proposition 5.2.

---

## 4. Complementary two-large cell and Lichtman Proposition 3.2

In the no-medium case choose the unique large variable from each prime expansion:

`n1~N1`, `n2~N2`, with `N1,N2 > x^(1/3-eta)`,

and group all remaining factors as `m~M`, `M<=x^(10eta)`.

Lichtman Proposition 3.2 requires

`N1,N2 > x^(3 epsilon_source)`

and

`Q <= (x/M)^(2/3-3 epsilon_source)`.

The first condition is automatic for a sufficiently small source epsilon. Bado has total modulus bounded by

`ell d <= x^(vartheta(s)-c epsilon) <= x^(153/256-c epsilon)`.

At zero margin the reserve relative to the source's `2/3` exponent is

`2/3 - 153/256 = 53/768 ~= 0.0690104`.

For the paper's same-epsilon choice `M<=x^(10epsilon)`, the conservative inequality

`153/256 + 2epsilon < (1-10epsilon)(2/3-3epsilon)`

holds for sufficiently small epsilon (the smaller positive equality root is approximately `0.006008`). Under the safer repair `eta=4 epsilon_source`, hence `M<=x^(40epsilon_source)`, the analogous inequality still holds for `epsilon_source < 0.00219757` approximately. Thus the epsilon-hierarchy repair does not create a new uncovered complementary cell.

### Modulus one-count

Proposition 3.2 gives an unweighted sum of absolute discrepancies over source moduli. To dominate the Bado lower-sieve weighted sum one needs bounded multiplicity of the representation `q_source=ell*d`. The freezing construction has every prime divisor of `d` below `Y<ell` and `(d,ell)=1`. Consequently `ell` is the unique largest prime factor of `ell d`, so `(ell,d)` is recovered uniquely from the source modulus. With `|lambda_d|<=1`, no hidden multiplicity or restoration factor appears here.

### Remaining source issue

The exponent range is legal, but the statement “at most one logarithmic factor on a large variable” is not. There are generically two Heath–Brown logarithms. Lichtman Proposition 3.2 explicitly adds only one log-weight variant. A two-log reduction must therefore be written before this box is source-certified.

---

## 5. Truncation / 1-boundedness audit

Lichtman Proposition 5.2 requires `alpha_u` and `beta_v` to be 1-bounded; `alpha_u` must additionally be rough and Siegel–Walfisz.

Bado first obtains a divisor-bounded convolution coefficient `beta_v` and then cites Lichtman Lemma 4.3 for truncation. This citation is wrong. The source facts are:

- Lichtman Lemma 4.1: a Shiu-type bound for divisor functions in arithmetic progressions;
- Lichtman Lemma 4.3: if a rough divisor-bounded `alpha_n` is already Siegel–Walfisz, then imposing `tau(n)<=log^C x` preserves Siegel–Walfisz;
- in Lichtman's proof of Proposition 3.1, Lemma 4.1 is used to discard the large-coefficient set, and only then Lemma 4.3 preserves the truncated short sequence.

Thus Bado's desired reduction is not source-certified by the cited lemma. A correct proof should first apply an appropriate Shiu/Lemma-4.1 estimate to the actual long coefficient in the congruence family, then normalize both retained coefficient arrays to 1-bounded size, and use Lemma 4.3 only where Siegel–Walfisz preservation is needed.

This repair also gives the natural place to strip the two Heath–Brown logarithms: normalize or remove every logarithmic factor before invoking the 1-bounded theorem, paying only a fixed power of `log x` and increasing the requested saving exponent. What remains open in the present preprint is not the size of that entropy, but the missing written lemma establishing this uniformly for every dyadic/subinterval form used.

---

## 6. Restoration entropy

The combinatorial restoration cost is logarithmic, not polynomial.

- At most twelve Heath–Brown factor variables give `O((log N)^12)` dyadic boxes.
- Freezing the moving Buchstab cutoff partitions the `ell` range into only a fixed power of `log N` short intervals.
- Dyadic subdivision of `d1,d3`, interval separation, and ordinary partial summation add only fixed logarithmic powers.
- Both Lichtman source estimates permit an arbitrarily large logarithmic saving exponent `A`, so these finite powers can be absorbed by requesting a larger input `A`.

No positive restoration of a material-length variable analogous to the project's M2 `H`-loss occurs here. The only unclosed restoration issue found is theorem-interface legality for the two log weights and the divisor-coefficient truncation; it is not a power-size entropy loss.

---

## 7. Boundary and cell ledger

| Cell / issue | Hostile verdict |
|---|---|
| HB variable count | Correct: at most 12 after two `k=3` expansions. |
| No-medium `r` expansion | Correct for sufficiently small margin: exactly one large variable. |
| No-medium `q` expansion | Correct for sufficiently small margin: exactly one large variable. |
| Residual product | Correct under no-medium: at most ten small factors, `M<=N^(10eta)`. |
| “Exactly one alternative” wording | False as a disjoint dichotomy; repair by priority: Type II if medium exists, else two-large. No coverage loss. |
| Type-II principal facets | Correct; (29)–(31) reproduce the three branches of `vartheta(s)`. |
| `D3>=1` | Has a robust principal margin; not the problematic endpoint. |
| `D1>=1` | **Gap:** fails for the written `nu in [epsilon,2epsilon)`. Needs distinct margin hierarchy/reclassification. |
| Fixed target residue `N` | Legal for Prop. 5.2 (`|N|<x^(1+epsilon)`) and Prop. 3.2 (uniform nonzero residue). |
| Two-large modulus exponent | Correct with fixed reserve `53/768`; remains legal after a reasonable epsilon-hierarchy repair. |
| Terminal / Type-I cell | No independent terminal cell remains after double decomposition and priority dichotomy. |
| Coefficient dependence on running modulus | No defect found after cutoff freezing; arrays can be fixed per short interval. |
| Modulus one-count in Prop. 3.2 | Correct: `ell` is the unique largest prime factor of `ell d`, hence no multiplicity blow-up. |
| Number of HB log factors | **Gap:** generic double expansion has two, not at most one. |
| Prop. 3.2 log interface | **Gap:** source explicitly states only a one-log extension. Two-log reduction must be proved. |
| Prop. 5.2 long coefficient truncation | **Gap:** Bado cites the wrong Lichtman lemma; a Shiu/Lemma-4.1 reduction is required. |
| Restoration entropy | Polylogarithmic only; source `A` can absorb it once the missing lemmas are supplied. |

---

## 8. Repair packet that would be sufficient for a re-audit

G800 recommends treating Proposition 4.5 as repairable only after the following are written explicitly.

1. Introduce separate constants `eta_HB` and `epsilon_L` with, say, `eta_HB >= 4 epsilon_L`. Apply Lemma 4.4 with `eta_HB`, not the same epsilon used in Lichtman's inequalities.
2. In Type II choose `D1=x^(nu-2epsilon_L)` and verify `D1>=x^(2epsilon_L)`; verify `D3>=1` separately on the compact `(rho,s)` region.
3. Recompute the complementary bound with `M<=x^(10 eta_HB)` and state an explicit smallness condition on `epsilon_L`. The fixed gap `53/768` is ample for this.
4. State and prove a “two Heath–Brown logs” lemma covering every placement of the two logarithmic variables in both the Type-II and two-large grouping, uniform over the subintervals needed for partial summation.
5. Replace the false Lemma-4.3 truncation citation by a complete large-divisor-coefficient estimate using Lichtman Lemma 4.1/Shiu (or another primary theorem with matching modulus/interval hypotheses), then use Lemma 4.3 only to preserve the short coefficient's Siegel–Walfisz property.
6. Only after steps 1–5 invoke Lichtman Propositions 5.2 and 3.2 and restore the `O(log^C N)` boxes.

If those repairs survive an independent audit, G800 currently sees no remaining factorization-range obstruction to Bado's transfer proposition. This is a **conditional repair assessment**, not a proof of Proposition 4.5.

---

## 9. Source/status notes

### Bado
Primary source inspected: author-uploaded ResearchGate preprint, *Restricted almost-prime representations in the binary Goldbach problem*, uploaded 19 Aug 2026, DOI 10.13140/RG.2.2.17384.64003. The page still labels the work a preprint/early-stage item. Targeted searches through 2026-09-01 found no arXiv version, journal publication, correction, withdrawal, or retraction. The paper is therefore not imported as verified literature.

### Lichtman
Primary source inspected: Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522v1. The exact theorem statements checked were Lemma 3.3, Proposition 3.2, Lemmas 4.1 and 4.3, Proposition 5.2, and the Section 6 discussion of Iwaniec's modified well-factorable linear-sieve weights. No later arXiv version was located in the source check used by G800.

Relevant source facts used positively were read from the primary paper, not from a secondary summary.

---

## 10. Claim-status ledger

- `proved_lemma`: the double-expansion variable-count/no-medium geometry; the algebra reducing Bado (29)–(31) to the three `vartheta(s)` facets; the fixed complementary exponent reserve `53/768`; the lower Type-II `D1<1` defect for `epsilon<=nu<2epsilon`; the fact that double HB produces two log weights; the mismatch between Bado's truncation citation and Lichtman Lemma 4.3.
- `literature`: the exact statements of Lichtman Lemma 3.3 and Propositions 3.2/5.2, including residue uniformity and coefficient hypotheses; Iwaniec modified weights being well-factorable as stated by Lichtman.
- `conditional`: the proposed epsilon-hierarchy, two-log-removal, and Shiu-style truncation repairs. They look sufficient at exponent level but have not been inserted into and re-audited as a complete proof.
- `open`: Bado Proposition 4.5 as a fully source-legal theorem after all repairs; the subsequent global `(1+1.768)` claim; binary Goldbach.

## Final conclusion

**G800 does not certify Bado's double Heath–Brown transfer as written.** The hostile audit found no fatal hole in the main exponent polytope and no genuinely uncovered terminal cell, but it found three concrete proof-level interface gaps: the lower Type-II epsilon split can make `D1<1`, the double decomposition carries two logarithmic weights although the text/source interface accounts for only one, and the long-coefficient truncation cites the wrong Lichtman lemma. Each has a plausible standard repair with enough exponent and logarithmic reserve, but those repairs must be written and independently audited before Proposition 4.5 can be promoted. **Goldbach remains OPEN.**
