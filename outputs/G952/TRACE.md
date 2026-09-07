# G952 TRACE — composite-conductor quadratic-character autocorrelation for I30

Date: 2026-09-01
Logical session: `s_3ec452fb7d3b72dd0119473a`

## T00 — task/protocol fence

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G952.md`.

Task target: attack the final repaired I30 one-dimensional trace as a short shifted quadratic-character autocorrelation at moving squarefree/composite conductor and seek a uniform fixed `C^{-eta}` gain with `eta>delta`.

Hard fences retained throughout:

- one fixed adversarial sufficiently large even Goldbach target `N`;
- no target averaging used as pointwise evidence;
- no reuse of physical Möbius/`kappa`/root-number signs already erased by inherited positivity;
- preserve one-count/common `k` chronology;
- no Lean/lake;
- no push;
- all writes restricted to `outputs/G952`.

Started durable logical session `s_3ec452fb7d3b72dd0119473a` and a Goal plan.

## T01 — frozen I30 ancestry

Read the exact repaired chain:

- G838: full common-`k` Fourier transform and the top full-conductor character trace;
- G886: exact repaired discriminant map, width cancellation, fixed-cell `r,r'` independence;
- G887: legal pre-positivity product-character/DFI transform and full top `Q^{-1}` restoration while retaining downstream discriminant vector;
- G888: complete-discriminant Bessel lemma and moving-weight warning;
- G889: local/global phase-rank no-go after physical `k` compression.

Re-hashed frozen inputs. Final hashes used are recorded in RESULT Section 2.

At the first scan G953 was present but unfinished/unhashed, so it was treated only as provisional evidence. Later, before G952 final drafting, G953 became read-only/hash-valid with SHA-256

`213240ebf4f9665805cbc98f717f073b3c60f90f5c626841c249b09fe74fd89`.

Only then was its final weighted-support/d-only obstruction used positively.

G954 was still writable/unhashed when inspected. It was read only as explicitly provisional literature evidence and was not promoted to a theorem.

## T02 — exact target after G887

The frozen top trace is

`sum_h W((h-h0)/H) chi_C(h^2-Delta)`

with

`H ~ C^(1/2)`, `C ~ P^2`

on the balanced clean top sector, and the inherited I30 ledger needs a relative `C^-eta` with fixed `eta>delta` after the already-realized top `Q^-1` resource.

No `r,r'` stationary-phase route is available: G886 proves that those variables live in the Gauss/product-character coefficient and do not move `Delta` on a fixed repaired orbital cell.

## T03 — equal-slope shifted autocorrelation

On the equal-slope clean subfamily `Delta=4U^2`,

`chi_C(h^2-4U^2)=chi_C(h-2U) chi_C(h+2U)`.

Away from the nonunit/root set, since a quadratic character is unchanged on unit squares,

`chi_C(h^2-4U^2)=chi_C((h-2U)/(h+2U))`.

This exposed a fractional-linear/Möbius orbit but did not by itself create a source-safe ordinary Burgess interval.

## T04 — derive the exact complete Fourier transform

Let

`F_Delta(h)=chi_C(h^2-Delta)`

for odd squarefree `C` and `(Delta,C)=1`.

Use primitive quadratic Gauss inversion

`chi_C(y)=tau_C^-1 sum_t chi_C(t) e_C(t y)`.

Then

`hat F(m)=tau^-1 sum_t chi(t)e_C(-t Delta) sum_h e_C(t h^2+m h)`.

For unit `t`, completing the square gives

`sum_h e_C(t h^2+m h)=chi_C(t) tau_C e_C(-bar(4t)m^2)`.

Since `chi_C(t)^2=1`, all Gauss factors cancel and

`hat F(m)=sum_t^* e_C(-Delta t-bar(4t)m^2)`

which is exactly

`S(-Delta,-bar(4)m^2;C)`.

This is the main new G952 exact lemma. No external theorem is used.

## T05 — finite sign/normalization verification

Before promoting the identity, ran a direct finite checker over

- `(p,q)=(3,5),(5,7),(7,11),(5,11)`;
- every unit `Delta mod C`;
- every Fourier frequency `m mod C`.

Direct DFT and direct Kloosterman evaluation agreed in all 7,780 cases.

This specifically verified:

- the minus sign on `Delta`;
- the minus sign on `bar(4)m^2`;
- the absence of an extra quadratic/root-number factor.

Finite computation is diagnostic only; T04 is the exact proof.

## T06 — smooth Poisson and self-dual scale

Finite Fourier expansion plus ordinary Poisson gives

`T = (H/C) sum_m W_hat(mH/C)e_C(-m h0) S(-Delta,-bar(4)m^2;C)`.

For fixed smooth `W`, dual length is `M~C/H`.

At the hostile top `H~sqrt(C)`,

`M~sqrt(C)=H`.

Termwise Weil on each Kloosterman sum gives size `C^(1/2+o(1))`, and therefore the whole completed bound is only

`(H/C)*(C/H)*C^(1/2+o(1)) = C^(1/2+o(1)) ~ H`.

Thus ordinary completion is exactly critical. The missing fixed power is equivalent to cancellation among the square-argument Kloosterman values as `m` varies.

## T07 — balanced semiprime q-van-der-Corput check

On `C=pq`, `p,q~P`, `H~P`, CRT writes the trace function as a product of two local quadratic trace functions.

A factor-cancelling A-process shift by `rp` eliminates the p-local component, but support overlap allows only `r <= H/p=O(1)`. Likewise shifts by `rq` have only `O(1)` choices.

The standard van-der-Corput diagonal/first term is relative `1/R`; with `R=O(1)` it cannot yield a fixed `P^-epsilon`.

This is a structural no-go only for the tempting simple divisor-shift A-process. It does not rule out a genuinely new joint spectral/reciprocity theorem.

The checker confirms the `O(1)` shift reservoir on balanced numerical examples.

## T08 — G953 later-frozen comparison

After G953 froze, its final theorem was re-hashed and read.

G953 proves that the fixed-conductor discriminant Bessel mechanism needs weighted effective support

`D_eff >= C^(1+eta)/H`,

which is `P^(1+2eta)` at the top.

G886 makes `r,r'` unavailable as distinct discriminant states on a fixed cell, while physical `d` has only `P^(1+o(1))` states. Therefore `d`-only transversality is exactly critical and supplies no fixed power.

This is consistent with the G952 direct self-dual obstruction: either prove the direct Kloosterman-square/character trace theorem, or expose genuinely new transverse orbital/cross-conductor structure.

## T09 — current literature/interface search

Current primary publication records were checked for the most plausible direct attachments.

1. D. A. Burgess, *On the Quadratic Character of a Polynomial*, JLMS 1967. Current version-of-record metadata checked. Relevant historically, but not imported as a theorem for the moving composite top packet.
2. D. R. Heath-Brown, *Small solutions of quadratic congruences, and character sums with binary quadratic forms*, Mathematika 2016. Current publisher record checked. Its character-sum input is genuinely binary; a width-one restriction is not a legal black-box attachment.
3. Rena Chu, *Estimates for short character sums evaluated at homogeneous polynomials*, JLMS 2025. Current publisher page states prime modulus and multidimensional boxes, nontrivial at side lengths `p^(1/4+kappa)`. The I30 top trace is one-dimensional and has moving composite/squarefree conductor.
4. Searches for short Kloosterman sums / Kloosterman sums with square arguments and recent Salié/Kloosterman literature did not reveal a theorem with the exact fixed-composite, one-count, square-root-length input category.

No external theorem is used positively in G952, so no external theorem hypothesis is silently imported.

The unfinished G954 literature raid was read only as provisional sibling evidence; it independently points to the same missing direct composite trace / diagonal-preserving operator theorem, but G952 does not use it as proof.

## T10 — checker file and final diagnostics

Created only under `outputs/G952`:

- `CHECKER.py`.

Final diagnostic output:

```text
PASS exact DFT quadratic trace -> square-argument Kloosterman 7780
PASS equal-slope fractional-linear character identity 204
PASS balanced semiprime divisor-shift reservoir is O(1) [(101, 103, 100, 0, 0), (211, 223, 220, 1, 0), (401, 409, 405, 1, 0)]
G952 CHECKER PASS
```

Finite diagnostics are evidence only; the mathematical claims are proved in RESULT Sections 3--6.

## T11 — final mathematical classification

Promoted new exact content:

1. complete DFT identity
   `chi_C(h^2-Delta) <-> S(-Delta,-bar(4)m^2;C)`;
2. smooth Poisson equivalence between the I30 character wall and a square-root-length square-argument Kloosterman trace;
3. exact self-dual criticality of termwise Weil at `H=sqrt(C)`;
4. equal-slope fractional-linear character identity;
5. balanced semiprime simple divisor-shift A-process has only `O(1)` shift depth;
6. sharp equivalent successor theorem
   `sum_m W_hat(m/sqrt(C)) S(-Delta,-bar(4)m^2;C) << C^(1-eta+o(1))`, `eta>delta`.

Not proved:

- any uniform fixed `C^-eta` on the actual repaired packet;
- I30 closure;
- Goldbach.

## T12 — closeout

Final checker rerun passed with the same 7,780 DFT cases, 204 equal-slope ratio cases, and balanced divisor-shift diagnostics.

Marker scan for `TODO|TBD|PLACEHOLDER|FIXME` returned no matches.

`git status --short -- outputs/G952` shows only the owned untracked subtree `outputs/G952/`; `git diff --check -- outputs/G952` is clean. No shared synthesis/task/project file was edited by this child.

Local Shell secret scan over `outputs/G952/**` returned zero findings.

`RESULT.md` was frozen read-only and hashed:

```text
d6f2e8e389c44fce7c34c8ecefe12257b873ad09a920b16510b710493d65d7f5  RESULT.md
```

`RESULT.sha256` contains the same digest. Scope validation therefore passes.

No Lean/lake. No push. I30 remains OPEN. Goldbach remains OPEN.
