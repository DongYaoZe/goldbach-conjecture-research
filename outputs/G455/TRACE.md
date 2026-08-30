# G455 TRACE — fixed-positive-power first-high exterior attack

## Durable session / protocol

- Durable child: `goldbach-g455-260830`
- Logical session: `s_b0b35b80def51f8ff4570d20`
- Active run: `r_7b2ed3c62773d4fb701e52a9`
- Goal plan: `c0e9c43872364634b44a5a46d3eb215a`
- Bound with:
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g455-260830 --session-id s_b0b35b80def51f8ff4570d20`
- Project writes confined to `outputs/G455/`.
- No Lean/lake command used.
- No push/reset/rebase/clean used.

## Task read

`tasks/G455.md` asks for the complementary fixed-positive-power Route166 first-high region. Route179's subpower theorem must not be used as if it covered `s=N^nu`; the certified first-high collapse may be used only to remove the low-prefix obstruction. Required tests: exact binding inequality, Irving/Fouvry--Shparlinski/Baker refinements, Route185-like fixed-cofactor reciprocity, alternate reciprocal orientation, and pointwise fixed `N`.

## Main project / primary materials read

Project:

1. `00_RESEARCH_PROTOCOL.md`
2. `tasks/G455.md`
3. `synthesis/PARENT_ROUTE_166_certified_postroot_QR_reflected_prime_endpoint_import.md`
4. `synthesis/PARENT_ROUTE_179_hostile_certified_size_biased_first_high_collapse.md`
5. `synthesis/PARENT_ROUTE_185_hostile_certified_Irving_fixed_cofactor_Route119_closure.md`
6. `outputs/G56/RESULT.md` for the exact Cauchy/Poisson second-moment normalization.
7. G410/G412/G413/G414/G430/G444 results as route-interface cross-checks.

Independent-workspace proof artifacts:

8. `...Goldbach conjecture-independent/outputs/I28/RESULT.md`
9. `.../I28B/RESULT.md`
10. `.../I29B/RESULT.md`
11. `.../I29D/RESULT.md`
12. I29 exact CRT, low-divisor, first-high and exponent ledgers.

Primary theorem text:

13. Irving 2013 extraction `outputs/G423/sources/irving2013.txt`, especially Theorem 1.1 and Lemmas 3.2/3.4.
14. Fouvry--Shparlinski 2011 extraction `outputs/G362/sources/fouvry_shparlinski_2011.txt`, especially the averaged reciprocal-prime theorem.
15. Baker's averaged theorem as quoted with exact exponents/range in Irving's primary introduction and cross-checked against the cached Baker extraction.

## Source hashes at pre-write audit

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- G455 task: `2c2bc93e178f108b0c06b7aefba2e1b2fb13514768cc4a5dfc04414493f45743`
- Route166: `a80f4758c6315be6c2cbfad2c2ec60d64f3fb0275656c61ff6290330f995e778`
- Route179: `ad7469f7f9b97e57182ef84c27d8dc26fcd7af4526fbdce6783e5a3e288ae6f2`
- Route185: `408278a881e24d05e418a1658881464ad7f605b7b896d272b749c152c18e2c92`
- G56 RESULT: `38e095702b32b28521e7888e4210fd925027daa5fbf62e839eb2c197e31d37eb`
- Irving primary extraction: `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`
- Fouvry--Shparlinski primary extraction: `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`
- I28B RESULT: `21c198f96a5fac3e65e344d3f80cb87811947bb3abfcbe0f2e487d284da640a9`
- I29B RESULT: `ca1220880a92deec2c2036f7e19de17cc1fc16659967df6ae2abceec421f6855`
- I29D RESULT: `7a7f684f67ebec507128efdb478206a3702bf6dfa31f7bfbec535bebf156dda3`

## Reconstructed Route166 baseline

With
`P=N^alpha`, `S=N^nu`, long length `L=N/S`, and post-gcd low modulus `m_1=N^o(1)`, the Route166/I28B Poisson frequency length is

`H ~ m_1 P^2 / L = m_1 P^2 S/N`.

BC sees reciprocal products `s_2p_1` and `s_1p_2`. After restoring `S^2`, Poisson normalization, and comparing with second-moment target `NS`, the certified gaps are

`g1=(33 alpha+36 nu-17)/20`,
`g2=(15 alpha+15 nu-8)/8`.

For `1/2<alpha<17/33`, the first inequality is binding; the two `nu` upper bounds only cross at `alpha=11/15`, far outside the route.

Route179 exactly removes the deterministic low reflected-prime prefix but explicitly says the fixed-positive-power BC polygon is unchanged. I did not use its subpower deletion theorem for `nu>0`.

## New orientation discovered

Instead of feeding both products `s_2p_1,s_1p_2` to BC, fix `(m_1,s_2,h)` and use the exact CRT identity to set

`q=s_1 p_2`.

The nonflat phase becomes

`e_q(a_{s1,s2,h} * inverse(p_1))`

with

`a_{s1,s2,h} = h N' ((s_1-s_2)/m_1) inverse(s_2) mod q`.

This is exactly Irving's reciprocal-prime object with prime variable `p_1~P` and average modulus scale `Q=SP`.

A temporary exact Python CRT check tested `357840` valid instances and verified the equality modulo one, including nontrivial `m_1`.

The remaining first CRT phase is smooth in `p_1`: at `h=H`, its total phase variation across a `P`-block is `O(1)`. Thus partial summation is source-legal.

## Crucial restoration calculation

For fixed `(m_1,s_2,h)`, unique separated factorization means the `(s_1,p_2)` family is a subset of Irving's positive `sum_{q~SP} max_a`.

Irving gives

`B_I(Q,P)=Q^(5/4)P^(5/8)+Q P^(9/10)+Q^(7/6)P^(13/18)`.

The hard-hard offzero second moment satisfies

`T_off <= (L/(m_1P^2)) * S * H * B_I(SP,P) * N^o(1)`

and `(L/(m_1P^2))*H=1`, hence

`T_off <= S B_I(SP,P) N^o(1)`.

The target is `T0=NS`. Therefore no factor-family count remains: it is enough that `B_I(SP,P)<N^(1-c)`.

This gives exactly

- `15 alpha+10 nu<8`,
- `19 alpha+10 nu<10`,
- `34 alpha+21 nu<18`.

For `alpha>1/2` the first is redundant. The other two cross at `(30/59,2/59)`. The right endpoint is `alpha<10/19`.

## Exact rational audit

A local rational-arithmetic check recovered:

- old right wall `17/33`;
- new right wall `10/19`;
- extension width `7/627`;
- new corner `(30/59,2/59)`;
- at `alpha=1/2`: old `nu<1/72`, new `nu<1/21`;
- at `alpha=17/33`: new `nu<7/330`.

Witness chosen:

`alpha=13/25`, `nu=1/100`.

Route166 first left side is `438/25>17`. Irving exponents are `79/80`, `499/500`, `1789/1800`; the second moment margin is `1/500`, hence `1/1000` after Cauchy before epsilon/log losses.

## Nonprimitive numerator audit

For `q=s_1p_2`, primitivity can fail only from the numerator `hN'(s_1-s_2)/m_1`.

- `p_2` cannot divide `h` because `H<P` in the new polygon.
- `p_2` cannot divide `s_1-s_2` because `S<P`.
- If `p_2|N'`, there is at most one giant prime; trivial `p_1` counting gives second moment `S^2P`, ratio `SP/N`, power-small.
- If `s_1|h`, the phase descends exactly to modulus `p_2`; frequencies lose a factor `S`, and Irving at `Q=P,x=P` gives `S B_I(P,P)`. Its binding exponent is `19alpha/10<1`, implied by the main new inequality.
- If `s_1|N'`, only `O(1/nu)` short primes in the dyadic block can divide fixed `N'`; the same modulus-`p_2` Irving estimate applies.

No target averaging is used.

## Easy-sector audit beyond the old alpha wall

Rechecked rather than assuming Route166's former upper wall:

- `s_1=s_2`: `N S^-1/2` fixed-power small.
- `p_1=p_2`, `s_1!=s_2`: hard-hard vanishes; mean pieces get `1/P`.
- zero mode cancels pointwise.
- hard-mean floor ratio is `N^(alpha+nu-1+o(1))`, fixed-power small because the new second inequality implies `alpha+nu<1`.
- squarefree `s|ell` correction has a fixed `S^-1` gain.
- `S<P`, `H<P`, post-root largest-prime conditions, and physical endpoint separation all hold in the new polygon.

Thus no old easy-sector inequality blocks `alpha>17/33` up to the new Irving right endpoint.

## Named theorem comparisons

Same `Q=SP,x=P` orientation:

Baker gives the smaller region
`19alpha+11nu<10`, `23alpha+12nu<12`.

Fouvry--Shparlinski gives
`19alpha+13nu<10`, `23alpha+13nu<12`, smaller still.

Irving's fixed-numerator Theorem 1.3 is not legal because the numerator varies with `(s_1,s_2,h)` and the modulus. The maximum-over-residue Theorem 1.1 is necessary.

Route185-style reciprocity with positive-power cofactor `s_1` incurs an `S^(1/2)` character-expansion cost. Even an optimistic ledger gives conditions such as `19alpha+15nu<10`, so it is dominated by keeping `s_1` inside Irving's averaged modulus.

Trying to use the short prime `s` as Irving's reciprocal prime variable fails Irving's range (`S` is far below `P^(2/3)`).

## Final mathematical conclusion before writing

G455 finds a genuine fixed-positive-power extension of Route166. The correct theorem interface is the varying composite modulus `q=s_1p_2`, not a BC pair of reciprocal products and not a Route185-style removal of the positive-power cofactor.

New binding frontier:

- `34alpha+21nu=18` for `1/2<alpha<30/59`;
- `19alpha+10nu=10` for `30/59<alpha<10/19`.

The hostile extremizers are therefore Irving's `Q^(7/6)P^(13/18)` and `Q P^(9/10)` terms; the first Irving term is never binding post-root.

Goldbach remains open.

## Final validation

- Exact CRT-to-Irving phase reorientation finite check: `357840` valid instances, all passed.
- Independent rational exponent audit passed for the new envelope, old/new wall comparisons, Irving theorem range, and inherited easy-sector inequalities.
- `git diff --check -- outputs/G455` passed with no diagnostics.
- `secret_scan` on `outputs/G455/*.md` returned no findings.
- Owned directory contains exactly `RESULT.md` and `TRACE.md`.
- Frozen `RESULT.md` SHA-256:
  `01ef069247d9be8b2588e5cf4e269a46b707f631f5716ae0f17375199a8b7811`
- Durable completion reference:
  `sha256:01ef069247d9be8b2588e5cf4e269a46b707f631f5716ae0f17375199a8b7811`

## Durable completion

`child-complete` succeeded directly.

- `durable_task_status=completed`
- `legacy_task_state=COMPLETED`
- `generation=0`
- `protocol_revision=1`
- `completion_ref=sha256:01ef069247d9be8b2588e5cf4e269a46b707f631f5716ae0f17375199a8b7811`
