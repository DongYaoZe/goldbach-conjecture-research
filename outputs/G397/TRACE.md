# G397 TRACE

## Session / protocol

- Fresh durable logical session: `s_346de2a02020c0125d9e09e3`.
- Active run: `r_17a284de7248a45ad91fdb5f`.
- Bound before substantive work to `goldbach-g397-260830`.
- Read `tasks/G397.md` and `00_RESEARCH_PROTOCOL.md` first.
- Writes restricted to `outputs/G397`.
- No Lean/lake. No push.
- Goldbach remains OPEN.

## Sources read

Project:
- `synthesis/PARENT_ROUTE_139_kappa_prime_peel_Baker_component_candidate.md`.
- `synthesis/PARENT_ROUTE_143_Fouvry_Shparlinski_giant_prime_peel_candidate.md`.
- `synthesis/PARENT_ROUTE_153_certified_direct_FS_Lemma24_signed_residual.md`.
- `synthesis/PARENT_ROUTE_154_good_prime_selector_anatomy_candidate.md`.
- `synthesis/PARENT_ROUTE_155_wave7_live_obstruction_map.md`.
- `outputs/G382/RESULT.md`, especially exact Regions D/E/F and Route143 tau-dependent threshold.
- `outputs/G384/RESULT.md` and `TRACE.md`, only after independently checking its primary theorem interface; not assumed as a promoted theorem.

Availability check:
- G390/G391 directories exist but final RESULT/TRACE were absent when inspected.
- G392 directory contained source images/text but no final RESULT.
- G393 directory absent.
Hence no hostile selector/squarepart/interaction promotion was assumed from those tasks.

Primary:
- Roger C. Baker, `Kloosterman sums with prime variable`, Acta Arith. 156.4 (2012), cached at `outputs/G206/sources/baker_2012.txt`; Theorem 2, printed p.352, and proof neighborhood checked directly.
- E. Fouvry and I. E. Shparlinski, `On a ternary quadratic form over primes`, Acta Arith. 150.3 (2011), cached at `outputs/G362/sources/fouvry_shparlinski_2011.txt`; Lemma 2.4 p.295 and Theorem 3.3 p.301 checked directly.

## Tagged interval skeleton

Set
`a=3beta-3/2`, `b=3/2-2beta`, `c=6beta-11/4`, `d=2-3beta`, `e=4beta-2`.

From G382/Route153:
- D, 13/24<beta<11/20: bad tags `[0,a] U [b,c]`; Route143 deletes `(c,beta]`.
- E, 11/20<beta<4/7: bad tags `[0,a] U [b,beta]`.
- F, 4/7<beta<7/12: bad tags `[0,a] U [d,e] U [b,beta]`.
Baker contributes no open saving interval above 13/24.

## Selector re-derivation

For deterministic theorem-good set G and squarefree u, with Omega_G(u)>0, use lambda_p(u)=1_G(p)/Omega_G(u).
Because kappa(u/p)=(-2)^(omega(u)-1) for every p|u,
`kappa(u)=-2 sum_{p|u} lambda_p(u) kappa(u/p)`.
For selected p in G and u=pr, lambda_p(pr)=1/(1+Omega_G(r)); therefore residual coefficient is kappa(r)/(1+Omega_G(r)), depends only on r, and is bounded by |kappa(r)|.
This preserves FS arbitrary-inner coefficient legality and cannot worsen Baker/Route143 residual restoration.
Conclusion: whole-u survivor => every prime divisor lies in bad tag set.

## Arithmetic multiplicity derivation

### D/E: beta<4/7

`2b>beta <=> beta<3/5`, true. So at most one prime with tau>=b.
Also `beta-b=a`. If such prime p exists, residual exponent rho=beta-tau<=a, and all residual primes are tiny.

D has tau<=c, so rho>=beta-c=11/4-5beta>0.
E allows tau up to beta, so rho may be 0.

### F: 4/7<beta<7/12

Exact identities/inequalities:
- `a<d<e<b`.
- `d+e=beta`.
- `beta-b=a`.
- `2b>beta`: at most one upper.
- `b+d>beta <=> beta<7/12`: no upper+middle.
- `3d>beta <=> beta<3/5`: at most two middle.

One middle tau in [d,e] leaves rho=beta-tau in [d,e]. Residual contains only tiny primes, and d>a, so at least two tiny factors are necessary.

Two middles leave rho<=beta-2d=7beta-4. Since `7beta-4<a <=> beta<5/8`, this total residual is below tiny cap throughout the requested range.

## New internal multiplicity crossings

Pure tiny core with k distinct factors needs `k a >= beta+o(1)`.
- `4a=beta` gives beta=6/11.
- `3a=beta` gives beta=9/16.
Thus fixed-margin skeleton: >=5 tiny factors below 6/11; >=4 between 6/11 and 9/16; >=3 above 9/16 through 7/12.

## Endpoint audit

- beta=13/24: a=1/8,b=5/12,c=1/2; Baker/Route143 full threshold at 1/2.
- beta=11/20: a=3/20,b=2/5,c=beta; partial Route143 interval dies and upper-prime residual may become 1.
- beta=4/7: a=3/14,d=e=2/7,b=5/14; middle gap born as equality point; two middle primes can exactly fill beta.
- beta=7/12: a=d=1/4,e=b=1/3 and b+d=beta; direct FS intervals collapse, and upper+middle coexistence first becomes possible only at the endpoint.

## Squarepart audit

Read G384 but did not assume it. Independently checked FS Lemma 2.4 hypotheses and algebra of its family-restored exponents:
`5/8+3beta/4-nu/2-tau/4`,
`1/2+3beta/4-nu/2+tau/4`,
`5/8+beta/2+tau/4`,
`1/2+beta-nu-tau/4`.
These are neutral/favorable in nu relative to squarefree direct FS. Also u=1 count `N^(1/2+beta/2+o(1))` is directly power-saving for beta<1.
But G392/G393 final interaction audits were absent. Therefore no full cube-free anatomy was inferred by naive beta->beta-2nu substitution.

## Exact checker

`outputs/G397/checker.py` uses `fractions.Fraction` and verifies:
- region D/E/F endpoint orderings;
- all identities `beta-b=a`, `d+e=beta`, residual maxima;
- at-most-one-upper, no upper+middle, at-most-two-middle inequalities;
- exact values at 13/24, 11/20, 4/7, 7/12;
- ultra-smooth factor-count crossings 6/11 and 9/16.
Expected output: `G397_EXACT_CHECKS=PASS`.

## Status before freeze

Mathematical classification complete. It is a structural survivor anatomy result only; no listed survivor is estimated here. Fixed positive theorem margins and equality collars are retained explicitly. Goldbach remains OPEN.

## Freeze checkpoint

RESULT.md frozen SHA-256: `c93c04b10257a84f978a608087772f6cb9d86300a4fcd29056296e59b6d414f3`. RESULT will not be modified after this point.
