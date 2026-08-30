# G403 TRACE — blind hostile duplicate of FS Lemma-2.7 one-medium deletion

Date: 2026-08-30
Durable child: `goldbach-g403-260830`
Logical session: `s_84655151ef2ac88868e26d4c`

## 0. Scope and blind-reading fence

Task: independently audit the proposed Fouvry–Shparlinski Lemma 2.7 attachment to the Route162 one-medium survivor, freeze a blind provisional result, then compare with G396.

Before the provisional freeze I read:
- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G403.md`;
- Route153;
- Route156;
- Route158;
- Route162;
- G381 RESULT + TRACE;
- the primary Fouvry–Shparlinski 2011 source text extracted from the source PDF.

Before the provisional freeze I did **not** read:
- `outputs/G396/RESULT.md`;
- `outputs/G396/TRACE.md`;
- `synthesis/PARENT_ROUTE_165_wave9_live_obstruction_map.md`;
- any synthesis known to be derived from G396.

No Lean/lake. No push. Project writes confined to `outputs/G403`.

## 1. Durable session and binding

Started fresh logical session `s_84655151ef2ac88868e26d4c`, run `r_816446d12ae47afd48b66e8e`, in Goal mode.

Bound successfully:

`python -m lws child-bind-session goldbach-g403-260830 --session-id s_84655151ef2ac88868e26d4c`

## 2. Parent anatomy reconstructed independently

Route162 states that in

`15/28 < beta < 13/24`

a primitive squarefree one-medium survivor has a unique non-tiny prime `p=N^{tau+o(1)}` with

`b <= tau <= c`,

where

`b = 3/2 - 2 beta`,
`c = 12 beta - 6`,

and residual `r` is tiny-supported with `R=N^(beta-tau)`.

Route158 provides an exact whole-u equal-weight selector whenever the tagged theorem is uniform in arbitrary inner coefficients.

Route156 supplies exact numerator-gcd descent and a theorem-independent large-gcd bound for the same Route125 pre-theorem object.

G381 supplies the exact bounded-variation/Abel interface for the Fouvry–Shparlinski double-sum architecture, preserving one fixed signed residual coefficient.

## 3. Primary source — literal Lemma 2.7

Primary bibliographic source:
Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arithmetica 150 (2011), 285–314, DOI 10.4064/aa150-3-5.

Primary source metadata independently confirmed on the IMPAN journal page. The child used the previously archived primary source extraction `outputs/G381/fouvry_shparlinski_2011.txt` only as a text rendering of the paper, not G396-derived material.

The paper defines

`S(a,q,beta,L,M,(M_l)) = sum_{l<=L,(l,q)=1} |sum_{m<=M_l,(m,q)=1} beta_m e_q(a overline{lm})|`,

with `(a,q)=1`, arbitrary positive `L,M`, variable `1<=M_l<=M`, and one fixed finite complex sequence `beta_m`.

Lemma 2.7, printed p.296, assumes additionally `L,M<=q` and gives

`S << ||beta||_infty q^epsilon ( L M^(1/2) + q^(1/4) L^(1/2) M )`.

This is an individual-q theorem, not a q-average theorem.

## 4. Route mapping

Set

`Q=N^(1/2)`, `P=N^tau`, `R=N^(beta-tau)`.

Use outer reciprocal variable `l=p` and inner coefficient

`beta_r = mu^2(r) kappa(r) 1_{r~R}`.

Because `|kappa(r)|<=tau(r)=N^o(1)`, the source coefficient norm is harmless.

The exact post-Poisson analytic r-weight is handled by G381's bounded-variation Abel argument: the variable cutoff `M_l` in the source allows a p-dependent maximizing partial sum while keeping the arithmetic sequence fixed. Hence Lemma 2.7 inherits the exact Route125 weight at polylog cost.

After inner absolute values are formed, enlarge the outer prime set to all integers in the dyadic p-cell. This is a one-sided inequality and introduces no prime powers.

## 5. q-family restoration and exact exponents

For one q and one material frequency, Lemma 2.7 gives

`P R^(1/2) + Q^(1/4) P^(1/2) R`.

Summing q~Q gives

`Q P R^(1/2) + Q^(5/4) P^(1/2) R`.

Substitution yields N-exponents

`E1 = 1/2 + beta/2 + tau/2`,
`E2 = 5/8 + beta - tau/2`.

Therefore fixed-power saving versus N is exactly

`tau < 1-beta`,
`tau > 2 beta - 3/4`.

Thus the claimed theorem window is confirmed:

`2 beta - 3/4 < tau < 1 - beta`.

Exact raw margin:

`Delta_2.7 = (1/2) min(tau-(2beta-3/4), (1-beta)-tau)`.

## 6. Route125 material frequency ledger

With `F=N^(1-beta)` and `H=Q/F=N^(beta-1/2)`, the product of the Poisson prefactor and material-frequency count is power-neutral:

`(F/Q)*H=1`.

Using cutoff `H N^eta` costs only `N^eta`; choose eta below the fixed theorem margin. Smooth Fourier decay kills the remainder after restoring the full q,p,r family `QPR=N^(1/2+beta+o(1))`.

No hidden polynomial frequency loss found.

## 7. Source length hypotheses

Lemma 2.7 requires P,R<=q.

On the theorem window:
- `tau < 1-beta < 1/2`, hence `P<Q`;
- `beta-tau < 3/4-beta <1/4`, hence `R<Q`.

Inside the actual one-medium band, `R` is much shorter: `beta-tau <= a=3beta-3/2 <=1/8` across the strip.

No root source-length failure.

## 8. Intersection with Route162 and breakpoint

One-medium interval: `b<=tau<=c`, with `b=3/2-2beta`, `c=12beta-6`.

Lower theorem boundary:

`b-(2beta-3/4)=9/4-4beta >0` throughout beta<13/24.

Upper theorem boundary:

`(1-beta)-c=7-13beta`.

Therefore:
- if `15/28<beta<7/13`, the whole one-medium interval lies strictly inside Lemma 2.7 (for fixed beta margin);
- if `7/13<beta<13/24`, only `tau<1-beta` is deleted, leaving upper tail `1-beta <= tau <= c` modulo collars;
- `beta=7/13`, `tau=c=1-beta=6/13` is a zero-margin transition point.

## 9. p|r and reciprocal coprimality

Exact squarefree peel has p∤r. Remove this moving condition, apply the theorem to the unrestricted fixed inner sequence, then subtract the artificial diagonal r=ps.

Physical diagonal bound inherited from the exact Route125 ledger:

`T_diag << N^(1/2+beta-tau+o(1))`.

On the Lemma-2.7 window this is strongly power-saving. At the lower theorem boundary its exponent approaches `5/4-beta<3/4` for beta>1/2.

The source `(p,q)=(r,q)=1` restrictions match reciprocal invertibility on the primitive component.

## 10. Exact numerator-gcd descent

For each material frequency, write

`d=(K_j,q)`, `q=d q'`, `K_j=d K'_j`, `(K'_j,q')=1`.

Then exactly

`e_q(K_j overline{pr}) = e_{q'}(K'_j overline{pr})`.

On source-legal descended layers P,R<=q', summing Lemma 2.7 over q'~Q/d gives

`(Q/d) P R^(1/2) + (Q/d)^(5/4) P^(1/2) R`.

Thus d only improves the theorem powers; d-divisor multiplicity is N^o(1).

Do not alter the original Poisson factor F/Q or original frequency length H=Q/F.

On large-gcd layers where q'<max(P,R), Route156's exact theorem-independent isolation gives

`T_bad << M max(P,R) N^o(1)`.

In the one-medium band P>R, so

`T_bad << N^(beta+tau+o(1))`,

which is power-saving exactly for `tau<1-beta`. Hence the same upper Lemma-2.7 condition closes the nonprimitive descent, and equality `tau=1-beta` remains a genuine no-margin line.

## 11. Whole-u selector audit

Lemma 2.7 is uniform for arbitrary fixed inner coefficients through `||beta||_infty`, so Route158 applies.

With equal-weight good-prime selector G, squarefree u=pr and selected p∈G produce residual

`beta_r^(G) = mu^2(r) kappa(r)/(1+Omega_G(r))`,

which depends only on r and fixed G, is independent of p,q,j,K_j, and obeys `|beta_r^(G)|<=tau(r)`.

Therefore every primitive squarefree u-fiber containing a Lemma-2.7-good one-medium prime is deleted as a whole fiber.

## 12. Blind provisional freeze

Independent provisional verdict written to `PROVISIONAL.md` before any G396 read.

Frozen provisional SHA-256 from `file_write`:

`745d88f418f8e491441105128b7c2a9cc0a7d2503f0b101a331367fc7c52e717`.

No G396 or Route165 material had been read at this point.

Next step: compare this frozen blind result with G396, then write final RESULT without altering the provisional file.

Goldbach remains OPEN.

## 13. Post-freeze comparison with G396

Only after PROVISIONAL.md was frozen and hash-reconfirmed did I read outputs/G396/RESULT.md and TRACE.md.

Agreement:
- identical Lemma-2.7 mapping QPR^(1/2)+Q^(5/4)P^(1/2)R;
- identical exponents E1=1/2+beta/2+tau/2, E2=5/8+beta-tau/2;
- identical exact window 2beta-3/4<tau<1-beta;
- identical breakpoint eta=7/13;
- identical deletion 15/28<beta<7/13: entire one-medium interval;
- identical remaining tail for 7/13<beta<13/24: 1-beta<=tau<=12beta-6 modulo collars;
- identical legality of bounded-variation weights, whole-u selector promotion, fixed-N primitive numerator use, and exact-gcd descent.

Sharpenings adopted after comparison:
1. In the one-medium geometry, 	au>=b and ho=beta-tau<=a, while -a=3-5beta>0. Hence P/R=N^(tau-rho) has a fixed positive power; eventually p>r. Therefore the exact squarefree condition p not| r is automatic and no artificial diagonal needs to be introduced here. My blind provisional diagonal subtraction was valid but unnecessarily weak.
2. Deep numerator descent can be bounded directly by the descended complete family (Q/D)PR, exponent 1/2-lambda+beta, once P>q'; because lambda>1/2-tau and 	au<1-beta, this is strictly below 1. This is sharper than invoking the coarser Route156 M max(P,R) bound, though both close the same window.
3. The remaining collar has exact width 13beta-7 and residual exponent ho in [6-11beta, 2beta-1]; at beta->13/24 these tend to width 1/24 and rho interval [1/24,1/12].
4. The statement that the residual is ultra-smooth supplies no extra factorization beyond <=N^a;  may itself be prime. No further deletion may assume a second residual factor.

Exact rational cross-check after comparison confirmed:
- at beta=15/28: =c=3/7, lower Lemma-2.7 line 9/28, upper 13/28;
- at beta=7/13: =11/26, c=1-beta=6/13;
- at beta=13/24: =5/12, c=1/2, upper Lemma-2.7 line 11/24;
- -a=3-5beta>0 throughout, so p>r with fixed power margin.

Conclusion after sibling comparison: the blind provisional PASS is confirmed; final RESULT may be stronger on p|r and deep descent, but PROVISIONAL.md remains untouched at its frozen hash.

Goldbach remains OPEN.

## 14. Freeze / scope validation

- Frozen PROVISIONAL SHA-256: 745d88f418f8e491441105128b7c2a9cc0a7d2503f0b101a331367fc7c52e717.
- Frozen RESULT SHA-256: 9014c5b64e96a17614906d7c5f489677d67c30284197435c0bbd925f8450d506.
- PROVISIONAL.md and RESULT.md were set read-only after hashing.
- Final child-owned directory contains exactly PROVISIONAL.md, RESULT.md, and TRACE.md.
- Scoped git status shows only these three G403 files.
- git diff --check -- outputs/G403 returned clean.
- RESULT and PROVISIONAL are not edited after this boundary.
- No Lean/lake. No push.

Goldbach remains OPEN.
