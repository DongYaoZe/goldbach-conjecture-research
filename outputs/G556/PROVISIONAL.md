# G556 PROVISIONAL — blind prescribed-macroscopic-J transition component

Date: 2026-08-31
Blind status: frozen before reading G550 or Route239/240.

## Verdict

**PASS / proved component lemma from hostile-certified Route228 + G527/G528. Goldbach remains OPEN.**

Fix a compact strict beta-cell inside
\[
9/16<\beta<7/12,
\]
put
\[
L=\log N,\qquad \lambda=2\beta-1,
\qquad r=N^\lambda Z,
\]
and remain on the hostile-certified Route228 residual-free U1 transition nonzero-frequency component. For fixed `J>=1`, restrict the physical cofactor to a deterministic one-count family
\[
r=t_1\cdots t_J,
\]
where every `t_i` is prime in a prescribed dyadic/macroscopic fixed-positive-power window
\[
t_i\asymp X_i=N^{\sigma_i}z_i,
\qquad \sigma_i\ge\sigma_*>0,
\qquad \prod_iX_i\asymp N^\lambda Z,
\]
with the `z_i` bounded by fixed powers of `L` on the prescribed `Z` shell.

Then the same reopened Irving proof used by G527/G528 gains one **full** factor `L^{-1}` per prescribed cofactor prime. If `C_0` is the same fixed finite fully-restored logarithmic exponent in the hostile-certified Route228/G528 transition estimate, the restricted component satisfies
\[
\boxed{
\mathcal T_J(Z)
\ll
N Z^{-1/4}L^{C_0-J}+N^{1-c_\beta}.
}
\tag{P1}
\]
The implied constant may depend on the compact beta set, J, and prescribed window exponents, but not on N or bounded-polylog Z.

No numerical value of J is certified because `C_0` itself has not been numerically frozen.

## 1. One-count support has density L^{-J}

The physical analytic variable is the integer `r`, not an expanded ordered prime tuple. For each prescribed prime slot,
\[
\#\{t_i\asymp X_i:t_i\text{ prime}\}
\ll X_i/\log X_i
\ll X_i/L,
\]
since every `sigma_i` is a fixed positive power. Hence the actual one-count support obeys
\[
\boxed{\#\mathcal R_J\ll R L^{-J}.}
\tag{P2}
\]
If windows overlap, a deterministic ordering/tie-breaker assigns each physical r once. Counting ordered tuples is used only as an upper bound for (P2); it is never restored as a family. Any `J!` multiplicity is a fixed constant, not a logarithm.

Thus there is no hidden free factor-count log and no double counting.

## 2. Irving's opening triangle preserves the full density

In the primary proof of Irving Lemma 3.2, after the first reciprocal variable `l` is fixed one has an opening triangle of the form
\[
\sum_{n\sim P}|W_{A,n}|\le\sum_lW_1(l).
\]
Under Route205, `l=r`. Cauchy is then applied **inside** `W_1(r)`; there is no preliminary Cauchy over r. Therefore restricting from all `r~R` to `\mathcal R_J` multiplies the resulting proof bound by
\[
\#\mathcal R_J/R\ll L^{-J},
\]
not merely by `L^{-J/2}`.

The second reciprocal variable is the unique giant prime
\[
p\asymp G=N^{1/2-\lambda}Z^{-1}.
\]
Its prime-pair count already supplies the baseline `1/log G`, as hostile-certified by G527/G528. The critical square-root skeleton on the J-prime component is therefore
\[
\ll
P^{1/2}R^{1/4}G^{1/2}
\#\mathcal R_J\#\{p\sim G:p\text{ prime}\}
\ll
\frac{P^{1/2}R^{5/4}G^{3/2}}{L^{J}\log G}.
\tag{P3}
\]
The exact power identity is
\[
P^{1/2}R^{5/4}G^{3/2}=NZ^{-1/4}.
\tag{P4}
\]
The first Irving branch similarly gains `L^{-J}` and retains a fixed power gap throughout every compact strict beta-cell.

After the same Route125 lift and source/smooth/frequency restoration used to define G528's exponent `C_0`, (P3) is exactly (P1) at the logarithmic-ledger level.

## 3. Numerator gcd does not consume a selected prime logarithm

Let `A=Nh!=0` be one fixed material numerator.

- If the unique giant prime p divides A, there are only `O(1)` such p and this sector is fixed-power smaller (G528 mechanism).
- If one prescribed cofactor prime `t_i` divides A, that slot has only `O(1)` admissible choices because `t_i=N^{sigma_i+o(1)}` with `sigma_i>0`, whereas the unrestricted slot has scale `X_i/L`. Such a branch is fixed-power smaller.
- Equivalently, in Irving's support-removal, any nontrivial `u=(r,A)` contains a macroscopic selected prime; on the critical branch the inherited `u^{-5/4}` factor is already fixed-power saving.

Thus the only logarithmically critical numerator layer has `(rp,A)=1` and retains all J cofactor-prime density factors. No target average is used.

## 4. Smooth/divisor/family ledger

The J-prime restriction introduces no compensating logarithmic cost:

1. `tau(r)=2^J` on this squarefree component, so r-divisor moments are fixed constants.
2. Route205/Irving accepts an arbitrary bounded pair mask, so the one-count prime-factor support stays inside the physical r-mask; it is not tensor-expanded.
3. The grouped Vaughan coefficient on the averaged modulus n uses the same fixed L2 moment as G528.
4. The Archimedean factor and Abel/smooth variation depend only on the physical product r and have the same fixed-polylog cost.
5. Material-frequency restoration, prime powers, nonunits, and the global zero-mode handling are unchanged.
6. Inherited physical mu/kappa signs are retained; no new cancellation is credited to them.

Hence the same baseline `C_0` may be used and the relative improvement is `C_0 -> C_0-J`.

## 5. Exact target condition

Dividing (P1) by `N/L`, the critical ratio is
\[
Z^{-1/4}L^{C_0-J+1}.
\]
Therefore this component is `o(N/L)` whenever
\[
\boxed{Z^{1/4}L^{J-C_0-1}\to\infty.}
\tag{P5}
\]
At exact transition equality `Z=1`, a formal sufficient condition is
\[
\boxed{J>C_0+1.}
\tag{P6}
\]
Because the inherited source convention certifies only existence of a fixed finite `C_0`, not its numeric minimum, (P6) **does not certify any numerical small J**.

## 6. Component-only guardrail

This theorem applies only to the prescribed one-count macroscopic J-prime subfamily of r. It does not imply:

- every bounded-polylog transition cofactor has J prime factors;
- every such prime factor lies in one of the prescribed fixed-positive windows;
- a sum over all J and all window patterns is free;
- the generic transition nucleus, U1, H5, or Goldbach is closed.

Generic r anatomies remain live.

## Blind provenance

Before this file was frozen I read Route228, G527, G528, Route205/216/125, and the primary Irving/Fouvry–Shparlinski source material cited by them. I did **not** read G550 or Route239/240.

**Goldbach remains OPEN.**
