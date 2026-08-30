# G489 TRACE — tensor CRT hybrid for giant-prime/tiny-residual Type III

Date: 2026-08-30

Durable child: `goldbach-g489-260830`  
Logical session: `s_914dffeb50187eaa270a0b7e`

## 0. Task / protocol

Task packet: `tasks/G489.md`.

Goal: combine the legal G471 reciprocity/factorable-modulus picture with G474's CRT prime-factor descent on the Route213 giant-prime/tiny-residual complement. Test partial multiplicative Fourier expansion, tensor prime-field estimates, or character averaging capable of improving the G474 complementary `r^(1/2)` cost. Quantify the Route213 deficit and exact saving threshold.

Hard constraints obeyed:

- fixed adversarial even `N` throughout;
- only project writes under `outputs/G489`;
- no Lean/lake;
- no push;
- no target average;
- no sectorwise deletion of zero/principal terms;
- preserve `mu(q)` sign until a legal absolute theorem;
- strict theorem margins retained.

G489 is not a blinded duplicate. G471 and G474 are explicit required inputs, so they were read directly.

## 1. Read set and source hashes

Project/task sources:

- `tasks/G489.md`  
  SHA-256 `8094486a89f5bca29981c6a8c48fb8cbe54de4d2a6a2cd8ffde5f695dceac0ec`
- `00_RESEARCH_PROTOCOL.md`  
  SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `synthesis/PARENT_ROUTE_200_certified_post_9_16_TypeIII_geometry.md`  
  SHA-256 `1fbd0769ca06719c90bb2ece11df13bf22e79a8cfcd215d562afc766c4ee929c`
- `synthesis/PARENT_ROUTE_209_post916_structural_nogo_bundle.md`  
  SHA-256 `c8d1c7144855aa3c0a577397a39a0f87a110a5f4e59ed624904d3d6b79b199d4`
- `synthesis/PARENT_ROUTE_213_main_giant_prime_tiny_residual_deficit_map.md`  
  SHA-256 `27d258e8bef74d3d51aee927c6ae5d85c900b9e50425516dbe3ee24e19cd3e20`
- `outputs/G471/RESULT.md`  
  SHA-256 `f67830dc522b3d3fbe577ca1b7564736d69650920cb0d5f1a821ee81117725bc`
- `outputs/G474/RESULT.md`  
  SHA-256 `806757ebe9ee4e9d2ba3adaff87d1bc15fe8c29699cadc0b2057b849c076173e`

Primary literature independently checked:

1. A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2.  
   Cached PDF `outputs/G423/sources/irving2013.pdf`, SHA-256
   `e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.
   Extracted text was inspected at Lemma 3.2. The source bound has the same two terms used by G471/Route213.

2. J. Bourgain and M. Z. Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, arXiv:1211.4184v1.  
   Downloaded to `outputs/G489/bourgain_garaev_1211.4184.pdf`, SHA-256
   `937f881bd7de4bd5937618543a3516ea876232a1ea87e44f89e16d5fe711474d`, with local `pdftotext` extraction.
   Theorem 13 was inspected directly: arbitrary intervals `I_1,...,I_n`, bounded unary weights, product entropy `|I_1|...|I_n|>p^(1/2+epsilon)`, and conclusion `p^(-eta)` times the product volume for some `eta=eta(epsilon,n)>0`. No explicit numerical eta is printed.

A targeted web search for a ready-made character-averaged/tensor theorem with the exact G489 interface found related bilinear reciprocal/character literature but no direct source that could replace the missing averaged character theorem. No positive result in G489 relies on that search.

## 2. Starting geometry

Route213 assumes the post-G471 complement

`q=p*r ~ N^(1/2)`,

with giant prime

`p=N^(1/2-rho+o(1))`

and tiny squarefree residual

`r=N^(rho+o(1))`,

where

`0<=rho<=lambda=2 beta-1`, `9/16<beta<7/12`.

The balanced Type-III packet has

`n=d*l*k~P=N^beta`, `d,l,k~T=P^(1/3)`.

Route213's reciprocity/Irving orientation has exponents

`E1=beta+1/4+rho/2`,

`E2=beta/2+3/4-rho/4`.

Only E2 can fail, by

`Delta213=(lambda-rho)/4`.

G474's direct CRT orientation isolates a prime modulus but fully character-expands the complementary modulus. On `q=p*r` this pays `r^(1/2)` before the prime-field saving.

## 3. First failed thought: ordinary character averaging

For prime residual `r`, the multiplicative transform of

`F(u)=e_r(c/u)`

is a Gauss sum. The principal coefficient has magnitude 1 and all nonprincipal coefficients have magnitude `sqrt(r)`. Hence

`(1/(r-1)) sum_chi |hat F(chi)| = (1+(r-2)sqrt(r))/(r-1) ~ sqrt(r)`.

This was checked exactly in `check_g489.py` for residual primes 5,7,11,13.

Therefore any architecture that treats every character independently by a uniform prime-field theorem and then uses triangle inequality has a sharp `r^(1/2)` cost on a genuinely populated prime-residual subfamily.

I also tested the naive `L2/Linfty` interpolation idea. With normalized Fourier coefficients `a_chi=hat F/phi(r)`, Parseval gives `sum |a_chi|^2=1`. The natural character second moment of the Type-III sum, after discarding prime-phase cancellation, is only `T^3 N^o(1)`. Interpolation with the separate `p^(-eta)` `Linfty` theorem gives factors `(r^(1/2)p^(-eta))^theta`, `0<=theta<=1`. Optimizing theta gives no new exponent beyond the trivial second moment or the original G474 triangle route.

Conclusion: a useful character average must prove a genuinely subtrivial second moment that retains the prime phase. Merely invoking orthogonality/Cauchy is neutral.

## 4. Key positive idea: split the physical variables modulo the tiny residual

Because `rho<=lambda<1/6` while `beta/3>3/16`, one has

`r<T`

with fixed power margin on every compact cell. This changes the residue-class splitting economics completely compared with a generic G474 complement.

Start from exact CRT:

`e_(pr)(K/n)=e_p(K r^(-1) n^(-1))*e_r(K p^(-1)n^(-1))`.

For each Type-III variable write

`d=a+r x`, `l=b+r y`, `k=c+r z`.

On a fixed residue triple `(a,b,c)` the `r`-phase is constant. Modulo `p`,

`d = r(x+a/r)`,

so the p-phase is again a three-inverse Kloosterman phase, now on translated quotient intervals of length `T/r`, with a harmless unit multiplier `r^(-4)` in the numerator.

The exact identity was checked on several finite coprime `(p,r)` examples.

### Family count correction

At first sight there are `r^3` blocks. Paying `r^3` times a maximal block bound would be fatal and would miss the point. Bourgain--Garaev Theorem 13 is proportional to the actual product of interval lengths. Summing over all residue triples therefore gives

`sum_{a,b,c} |I_a||J_b||K_c| = (sum_a|I_a|)(sum_b|J_b|)(sum_c|K_c|) ~ T^3`.

Thus all residue blocks restore with no positive power of `r`.

This is the core G489 tensor lemma.

## 5. Exact entropy boundary

Each quotient interval has scale

`X=T/r=N^(beta/3-rho)`.

BG Theorem 13 for three variables requires

`X^3 > p^(1/2+epsilon_BG)`.

Hence

`beta-3rho > (1/2+epsilon_BG)(1/2-rho)`.

At zero margin:

`rho_ent=(4 beta-1)/10`.

The Route213 residual ceiling is `lambda=2 beta-1`, and

`lambda-rho_ent=(16 beta-9)/10`.

So at the old wall `beta=9/16`, `rho_ent=lambda=1/8`; immediately above it a small upper residual collar escapes the full residue split.

At `beta=7/12`:

`lambda=1/6`, `rho_ent=2/15`.

## 6. Direct tensor deletion threshold

G474 already audited the Route200 full-frequency normalization for a direct prime-field estimate. With no complementary cost, a prime-field relative saving `p^(-eta)` deletes the direct Type-III packet when

`eta(1/2-rho) > Delta200`,

where

`Delta200=(16 beta-9)/24`.

Thus

`eta_tensor=(16 beta-9)/(24(1/2-rho))`.

The old G474 full-character threshold on the same q=p*r anatomy is

`eta_char=(16 beta-9+12rho)/(24(1/2-rho))`.

Their exact difference is

`rho/(2(1/2-rho))`.

This is precisely the removed square-root complementary penalty.

Hostile top checks:

- rho=0: eta_tensor=1/36;
- rho=1/9: eta_tensor=1/28;
- rho=2/15: eta_tensor=5/132;
- full-character eta at rho=2/15: 29/132.

## 7. Exact Route213 comparison

If a prime-specific saving could be inserted *inside* Route213's second Irving branch, it would need

`eta_213=(lambda-rho)/(4(1/2-rho))`.

The tensor-CRT bound is a separate direct bound, so it cannot be multiplied into the Irving black box. Its actual threshold remains `eta_tensor` above.

The two thresholds cross when

`Delta200=Delta213`,

namely

`rho_x=(3-4 beta)/6`.

Also

`rho_ent-rho_x=(16 beta-9)/15>0`.

At the hostile top:

`rho_x=1/9 < rho_ent=2/15 < lambda=1/6`.

Interpretation:

- small rho: the direct tensor prime theorem is the easier target;
- middle entropy-legal rho: Route213's internal missing gain is easier;
- rho beyond rho_ent: full residue splitting no longer meets BG entropy.

## 8. Partial split / partial character hybrid

To test the task's explicit “only part of the tiny residual phase” suggestion, factor a residual component deterministically as

`r=s*t`, `s=N^xi`, `t=N^(rho-xi)`.

Split all three Type-III variables modulo `s`, leaving quotient intervals `T/s`. Character-expand only the remaining `t` additive phase. The cost is now `t^(1/2)`, not `r^(1/2)`.

Source entropy:

`beta-3xi > (1/2+epsilon_BG)(1/2-rho)`.

Direct deletion threshold:

`eta(1/2-rho) > Delta200 + (rho-xi)/2`.

This interpolates exactly between G474 (`xi=0`) and full G489 tensorization (`xi=rho`).

However, an arbitrary residual need not have a divisor at a desired exponent. Prime residuals allow only `xi=0` or `xi=rho`. So partial splitting gives honest extra factorable-residual components but no uniform bridge past the full-split entropy line.

## 9. Explicit current prime-field estimates

The older explicit Bourgain--Garaev trilinear exponent, after full residue splitting, gives relative exponent

`f_BG=5/36-3 beta/16+41 rho/144`.

Adding the Route200 deficit gives

`f_BG+Delta200=(69 beta+41 rho-34)/144`.

This is already positive at beta=9/16,rho=0. Hence no post-wall deletion.

The explicit Petridis--Shparlinski equal-length specialization gives

`f_PS=1/8-5 beta/24+3 rho/8`,

and

`f_PS+Delta200=(11 beta+9 rho-6)/24`,

also positive already at the wall.

These computations were rationally checked.

## 10. What BG Theorem 13 does certify qualitatively

Theorem 13 supplies an unspecified but strictly positive `eta(epsilon_BG,3)`.

Fix any `rho0` strictly between 0 and 1/8. At beta=9/16 the entropy inequality has a positive fixed margin. Freeze one admissible `epsilon_BG`; then the source supplies one fixed `eta0>0`. The tensor threshold tends to zero as beta decreases to 9/16. Hence, by continuity, there exists a nonzero but non-effective beta interval immediately above 9/16 where that fixed rho0 component is deleted.

This is a genuine qualitative improvement over G474 at fixed rho0>0: G474's character threshold remains positive at beta=9/16 because of the residual `sqrt(r)` cost, while G489's tensor threshold is zero there.

I do not turn this into an explicit parent polygon because the printed theorem does not quantify eta.

## 11. Exceptional and restoration checks

- The physical `mu(q)` sign is preserved through CRT. No sign cancellation is claimed.
- The result treats only nonzero material frequencies. Zero/principal Route125/135 bookkeeping is untouched.
- `p|K` for K=Nh: since the material frequency is much shorter than p, p cannot divide h. Thus p|K implies p|N. There are O(1) giant prime factors of fixed N. Restoring the residual and Type-III volume absolutely costs at most `RP=N^(beta+rho+o(1)) <= N^(3 beta-1+o(1)) < N^(3/4+o(1))`.
- Nonunits modulo r do not occur because the Type-III phase is on `(n,q)=1` support.
- The quotient intervals are shorter than p and wrap at most once after translation.
- Prime powers are not introduced: p is an actual prime factor in the squarefree modulus anatomy.
- Full splitting treats every residual r in the dyadic entropy-legal cell, not only factorable r. Partial splitting is explicitly only a component statement.

## 12. Finite/exact checker

`check_g489.py` verifies:

- CRT and residue-class transformed p-phase;
- entropy and crossover identities;
- hostile-top threshold fractions;
- explicit-source failure inequalities;
- sharp Gauss/Fourier L1 on prime residuals.

Final output:

`G489 EXACT CHECKS PASS`

## 13. Final classification

Positive:

- full-residual tensor residue splitting removes the `r^(1/2)` character cost exactly;
- source range `rho<(4 beta-1)/10` with strict entropy margin;
- exact tensor saving threshold and Route213 crossover;
- partial split/partial character interpolation;
- non-effective post-wall component from BG13 existence.

Negative / still open:

- triangle character restoration cannot improve sqrt(r);
- naive character Cauchy/interpolation is neutral;
- explicit BG2009 and Petridis--Shparlinski exponents still fail at the old wall even after tensorization;
- no explicit BG13 numerical endpoint;
- no uniform result for the full upper residual collar beyond rho_ent;
- no whole Route213 / H5 / Goldbach closure.

Goldbach remains OPEN.
