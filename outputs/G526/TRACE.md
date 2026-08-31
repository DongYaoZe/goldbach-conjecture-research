# G526 TRACE — blind two-split tensor optimization and MPSSh unbalanced extension

Date: 2026-08-31  
Durable child: `goldbach-g526-260831`  
Logical session: `s_9bdc454700d38f802928e126`  
Run: `r_f62d5bb003c97d726414fd5a`

## 0. Task discipline

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G526.md`. Task required:

- before provisional freeze, do not read G505 two-split discussion, G510, Route222 or Route227;
- independently determine how many residual splits are necessary to make the remaining residual phase unary;
- read primary MPSSh 2020 and optimize its asymmetric variables on the two-short/one-long geometry;
- freeze `PROVISIONAL.md` read-only;
- only then unblind and compare;
- fixed adversarial `N`, preserve signs/families/zero sectors/strict margins;
- write only under `outputs/G526`;
- no Lean/lake, no push.

A new Goal-mode Local Shell session was started and bound to `goldbach-g526-260831`.

## 1. Blind source ledger

Before provisional freeze, read:

- protocol and G526 packet;
- hostile-certified G489 RESULT/TRACE for the inherited giant-prime/tiny-residual balanced Type-III geometry and exact direct Route200 deficit;
- MPSSh 2020 primary arXiv source;
- Ayyad--Cochrane--Zheng 1996 primary interval-product source.

Did **not** read G505 RESULT/TRACE, G510 RESULT/TRACE, Route222 or Route227 before freeze.

MPSSh source recovered task-locally to:

`outputs/G526/sources/mpssh_2003.03493.tex`

SHA-256:

`F8538608572F63747B9A7216638D491F65AB8728119381ABF9BDC70A2FF58FA0`.

ACZ primary PDF saved task-locally:

`outputs/G526/sources/ayyad_cochrane_zheng_1996.pdf`

SHA-256:

`A208233520373A89B64AE6C8F93B29276A284EAA8FB3E529EA6093374D72EA6A`.

## 2. Primary MPSSh facts checked directly

Primary TeX lines 310--350 define the unary sum

`S(X,Y,Z)=sum alpha_x beta_y gamma_z e_p(xyz)`

with arbitrary complex unary weights bounded by one.

Theorem 6.1 lines 812--829 gives

`S <=~ p^(1/4) X^(3/4) Y^(21/26) Z^(1/2) E^x(Z)^(1/8)`

under `Y<=sqrt(p)`.

The paper defines `<=~` as a `p^(o(1))` loss. There is no `X>=Y>=Z` hypothesis in this theorem.

The same theorem also gives a pairwise-weight sum `T`, checked later as a side architecture.

## 3. Blind two-split derivation

Inherited component:

`q=p r ~ N^(1/2)`,

`p=N^(1/2-rho+o(1))` prime,

`r=N^(rho+o(1))`,

`9/16<beta<7/12`, `0<=rho<=2beta-1`,

`d,l,k~T=N^(beta/3)`.

CRT:

`e_pr(K/(dlk)) = e_p(K r^(-1)/(dlk)) e_r(K p^(-1)/(dlk))`.

Split only `d=a+r x`, `l=b+r y`, leave `k` unsplit.

Residual factor becomes

`e_r(C_{a,b} k^(-1))`,

which is unary in `k`.

Prime factor becomes

`e_p(K r^(-3) (x+c_a)^(-1)(y+c_b)^(-1)k^(-1))`.

Therefore the prime-field set lengths are `(T,T/r,T/r)`.

Minimality audit:

- 0 splits -> 3-variable residual coefficient;
- 1 split -> joint/pairwise coefficient in two variables;
- 2 splits -> unary coefficient;
- 3 splits -> constant but unnecessary.

Hence exactly two splits are minimal for the unary MPSSh `S` theorem.

## 4. Energy and source-size audit

For an interval `I` of length `L=T/r`, ACZ gives

`E^x(I) << L^4/p + L^2 log^2 p`.

Inversion preserves energy exactly. Since

`2 beta/3-rho < 1/2`

uniformly in the inherited strip, `L^2<p` with fixed margin, hence

`E^x(I^(-1)) <= L^(2+o(1))`.

Optimal MPSSh assignment identified blind:

`X=T`, `Y=L`, `Z=L`.

`Y<=sqrt(p)` is automatic; hostile exponent gap is `1/9` at `beta=7/12,rho=0`.

The long interval also satisfies `T<p` throughout the physical residual ceiling.

## 5. Exact residue restoration

For one residue pair:

`|S_ab| << p^(1/4) T^(3/4) L_a^(21/26) L_b^(3/4) N^o(1)`.

With `sum L_a,sum L_b <= T`, concavity gives

`sum L_a^(21/26) << r^(5/26) T^(21/26)`

and

`sum L_b^(3/4) << r^(1/4) T^(3/4)`.

Therefore total two-split packet:

`p^(1/4) T^(30/13) r^(23/52) N^o(1)`.

Relative to `T^3`:

`p^(1/4) T^(-9/13) r^(23/52)`.

Substitution yields relative exponent

`1/8 - 3 beta/13 + 5 rho/26`.

Adding inherited Route200 deficit `(16 beta-9)/24` yields

`(-39+68 beta+30 rho)/156`.

Thus strict deletion line:

`68 beta+30 rho<39`.

## 6. Asymmetric optimization audit

All unary MPSSh role assignments were tested.

- Long in X, short in Y,Z: `68 beta+30 rho<39` (best).
- Long in Y: `68 beta+39 rho<39`, plus extra `T<=sqrt(p)` requirement (worse).
- Long in Z with diagonal energy: same `68 beta+30 rho<39`, but extra size restriction.
- Long in Z with dense `T^4/p` energy: formal `108 beta+66 rho<65`; its required branch `T>sqrt(p)` has no overlap for `beta>1/2`.

MPSSh pairwise `T` theorem was also checked.

- On the same two-split geometry its first term has no post-9/16 cell.
- With only one residual split, the residual phase is pairwise and therefore legal for `T`. Choosing `(X,Y,Z)=(T,T/r,T)` gives first-term condition `350 beta-18 rho<195` and mandatory `rho<=1/2-2beta/3`; overlap survives only to `beta<102/181`. The second theorem term is harmless. This is a weaker side wedge.

## 7. Exact checker

Created:

`outputs/G526/check_g526.py`

and output

`outputs/G526/check_g526.txt`.

It uses exact `fractions.Fraction` arithmetic and prints:

`G526 CHECK PASS`.

It verifies the two-split powers, polygon, endpoint `39/68`, witnesses, permutation guards and one-split `T` side wedge.

## 8. Blind provisional freeze

Wrote `outputs/G526/PROVISIONAL.md` with the independent conclusion

`68 beta+30 rho<39`.

Frozen read-only before any forbidden access.

SHA-256:

`2796A73B0AD56F66F954DC5FD63BBBD11DC846852B59B7E26D8E515A5AC83764`.

Only after confirming `IsReadOnly=True` were blinded files opened.

## 9. Post-freeze unblind comparison

Read after freeze:

- G505 RESULT/TRACE;
- G510 RESULT/TRACE;
- Route222 reopened/final files;
- Route227;
- G524 RESULT/TRACE;
- G525 RESULT/TRACE.

Findings:

### G505

Independently agrees with the two-split CRT identity and minimal unary-split conclusion. G505 used Bourgain--Garaev's homogeneous theorem, so its residue blocks restore with no `r^c` relative loss. This does not conflict with G526: MPSSh's asymmetric sublinear powers cause the new exact concavity cost `r^(23/52)`.

### G510

Uses MPSSh after the three-split geometry and obtains `68 beta+69 rho<39`.

### G524 / G525

G524 blindly duplicates the G510 polygon and repairs its own initial weaker-energy false lead. G525 primary-source hostile audit confirms:

- arbitrary unary weights;
- no hidden ordering;
- only `Y<=sqrt(p)` for the S theorem;
- inverse translated interval legality;
- energy `K^(2+o(1))`;
- zero/nonunit/fixed numerator handling;
- residue restoration;
- strictness of the polygon.

Thus the source interface inherited by G526 is exceptionally well audited.

### Route222 / Route227

Both explicitly list “independent audit and optimization of the G505 two-variable tensor split, especially combined with MPSSh 2020” as a highest-value next gate. G526 supplies exactly that calculation.

## 10. Numerical improvement

Three-split MPSSh effective powers sum to `30/13`, giving residue penalty

`r^(3-30/13)=r^(9/13)=r^(36/52)`.

Two-split optimal penalty is `r^(23/52)`.

Improvement = `r^(13/52)=r^(1/4)`.

This lowers the integer-normalized rho coefficient from 69 to 30.

Boundary changes:

- beta intercept stays `39/68`;
- wall residual bound improves `1/92 -> 1/40`.

Witness `(113/200,1/200)` new margin:

`(39-68 beta-30 rho)/156 = 43/15600`.

Witness `(57/100,1/500)` margin:

`3/2600`.

## 11. Scope/exceptional ledger

- fixed adversarial `N`, never averaged;
- component only: direct balanced Type-III giant-prime/tiny-residual block;
- signs/Mobius/kappa coefficients preserved as bounded weights;
- no sign cancellation credit taken;
- nonzero material-frequency theorem only; `h=0`/principal untouched;
- `p|Nh` exception reduces to `p|N` because `|h|<p`; fixed target has O(1) such giant primes and inherited restoration is power-negligible;
- primitive support excludes nonunits;
- giant modulus factor `p` is an actual prime;
- Lambda prime powers remain allowed after logarithmic normalization;
- only two residual residue families introduced; exact fractional-moment restoration included;
- Route216 transition/equality collars untouched;
- every numerical claim requires a fixed positive margin from the line.

## 12. Classification before final freeze

- two-split unary CRT geometry: independently reproduced / PASS;
- MPSSh primary theorem interface: source checked / agrees with G525;
- short inverse energy: source-supported;
- optimal assignment: proved by permutation audit;
- new restoration `r^(23/52)`: exact proved algebra;
- new strict polygon `68 beta+30 rho<39`: positive component strengthening;
- whole U1 / Goldbach: open.

No Lean/lake was run. No push was performed. All G526-created project files are confined to `outputs/G526`.
