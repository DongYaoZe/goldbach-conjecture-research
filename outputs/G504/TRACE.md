# G504 TRACE

Date: 2026-08-31  
Durable child: `goldbach-g504-260830`  
Logical session: `s_89c88c2dd52e607c3fdb9d17`  
Session run: `r_2e5d4f70b7ce3aad8812bfbe`

## Scope / constraints

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G504.md`.
- Only wrote under `outputs/G504/`.
- No Lean/lake command run.
- No push performed.
- Fixed adversarial Goldbach target `N` throughout.
- Blindness fence obeyed: Route215 and Route215-derived synthesis were not read before `PROVISIONAL.md` was frozen read-only and hashed.

## Durable setup

Started new Local Shell logical session `s_89c88c2dd52e607c3fdb9d17` in Goal mode and bound

`goldbach-g504-260830 -> s_89c88c2dd52e607c3fdb9d17`.

## Blind source set

Before provisional freeze, read:

- protocol;
- G504 task;
- Route125;
- Route200;
- Route205;
- Route214;
- G471 RESULT;
- G481 RESULT;
- G482 RESULT;
- G483 RESULT;
- G501 RESULT;
- Irving primary TeX `outputs/G483/sources/irving-src/kloost_paper2.tex`.

Primary Irving statements directly inspected:

- Lemma 3.2 / `typeiinomax`, lines around source 210--283;
- Lemma 3.4 / `typei`, lines around 300--306;
- Vaughan, prime-power and product-window proof discussion, lines around 310--328 and 375--393.

The primary TeX hash at time of audit was

`23B836B587BC53733BAA04A97F37615CF9C96AD5095E58E7E00642F9CA2F4C8E`.

## Blind derivation

Route205 survivor:

`q=pr`, with unique giant prime `p`, residual `r~R=N^rho`, `p~G=N^(1/2-rho)`, grouped Type-III product `n~P=N^beta`.

Route125 frequency:

`H=QP/N=N^(beta-1/2)`, `K=Nh`.

Exact reciprocity:

`e_{pr}(K nbar)=e_n(-K overline{pr}) e(K/(prn))`.

Route214 map:

- Irving modulus scale `P` via `n`;
- prime length `G` via giant `p`;
- cofactor `R` via residual `r`.

No-residue-split joint Fourier for fixed `r` gives Type-II terms

`R^(3/2) P G U^(-1/2)` and `R P^(1/2) G^(11/8)`.

Type I kept in original `n` modulus gives

`G + P^(3/2) U`.

Restoring the full residual family absolutely costs one outer factor `R`, giving

- `T_A=R^(5/2) P G U^(-1/2)`;
- `T_B=R^2 P^(1/2) G^(11/8)`;
- `T_I=R P^(3/2) U`;
- `T_0=RG=N^(1/2+o(1))`.

Balance `T_A=T_I`:

`u_*=(1-beta+rho)/3`.

The Vaughan cap is legal throughout the target because

`rho<(4-7beta)/8 < (beta-1/2)/2`

for `beta>9/16`.

At the optimizer:

`E_main=1/3+7beta/6+4rho/3`,

hence

`E_main<1 <=> 7beta+8rho<4`.

The second Type-II exponent is

`E_B=11/16+beta/2+5rho/8`,

and

`E_main-E_B=(32beta+34rho-17)/48>0`

throughout `beta>9/16`.

Therefore the blind region is exactly

`9/16<beta<4/7`, `rho<(4-7beta)/8`

on strict fixed margins.

## Blind legality repairs

### Type-I fixed coprimality

Retain `1_(p,r)=1` under the `Lambda` replacement. Type II absorbs the factor into arbitrary arrays. For Type I use

`1_(m,r)=1 = sum_{d|(r,m)} mu(d)`, `m=dm'`,

so Irving Lemma 3.4 again sees literal unit long-variable coefficient. Cost `tau(r)=N^o(1)`.

### Numerator gcd

For Type I split uniquely by

`g=(K,n)`, `K=gK0`, `n=gn0`.

Then

`e_n(K overline{rp})=e_{n0}(K0 overline{rp})`, `(K0,n0)=1`.

There are `tau(K)=N^o(1)` gcd layers and the modulus scale only shortens, so Type I cannot worsen. Lemma 3.2 itself allows nonprimitive fixed numerator in Type II.

### Smooth reciprocity / frequencies

`|K|/(RGP)=|h|/H`; normalized smooth variation is polylogarithmic. Route125 tensor/Abel separation costs only `N^o(1)`. Frequency count cancels `H^-1`.

### Prime powers

Physical-family crude bound:

`R P G^(1/2)=N^(beta+1/4+rho/2+o(1))`, power-small on the claimed region. Prime powers are removed before transformed-modulus enlargement.

### One-count

Route205 giant prime is unique. No divisor multiplicity. `mu(q)=-mu(r)` is retained but no `mu(r)` cancellation is assumed; the residual family is paid absolutely.

## Exact checker

Created `outputs/G504/checker.py` before unblinding. It verifies with exact `Fraction` arithmetic:

- optimizer and equality of `T_A/T_I` exponents;
- parent boundary equivalence;
- Vaughan cap legality;
- second-term nonbinding;
- Route205 anatomy containment;
- lower-wall exponent `95/96`;
- top `beta=4/7,rho=0` exponent `1`;
- prime-power margin;
- direct Irving failure at the old `9/16` wall.

Checker output:

`PASS: blind G504 U1 joint-Fourier exponent ledger`.

## Provisional freeze

Wrote and froze read-only:

`outputs/G504/PROVISIONAL.md`

SHA-256:

`CA5DE6785349B8D4B04F07131B1FB16FF01DA52EDAF5A0108078BECF429C22EE`.

Only after this freeze was Route215 located and read.

## Unblinded comparison

Opened:

`PARENT_ROUTE_215_main_candidate_tiny_residual_joint_fourier_deletion.md`

SHA-256:

`6AD7B05DEE5ECE25E5E7F14BAE6F4656A542412704824E4041258D4AB90B32C8`.

Comparison result: exact agreement on

- variable map `q_G481=n`, `c=r`, giant `p` prime slot;
- fixed-residual hybrid terms;
- one outer residual factor `R`;
- optimizer `u_*=(1-beta+rho)/3`;
- main exponent and boundary `7beta+8rho<4`;
- second-term nonbinding;
- subpower residual endpoint for fixed compact `beta<4/7`;
- absence of residual Möbius cancellation;
- component-only scope.

G504 adds an explicit Type-I numerator-gcd descent but finds no correction to Route215.

## Source hashes

- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- G504 task: `3FF3929BC57BBD8A060AFB98314D76D05B137AF7EE3AE073F3620E9D1730DEE0`
- Route125: `353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085`
- Route200: `1FBD0769CA06719C90BB2ECE11DF13BF22E79A8CFCD215D562AFC766C4EE929C`
- Route205: `3178364AEF9FD62DA2F2E5DBA5C7B01DCB081B6BBA441C4D52023B21C389A5D6`
- Route214: `149164B55F18C343DB7A287BC6040CC3D73E5C829D39A7628A43903B9D34194F`
- Route215 (post-freeze only): `6AD7B05DEE5ECE25E5E7F14BAE6F4656A542412704824E4041258D4AB90B32C8`
- G471 RESULT: `F67830DC522B3D3FBE577CA1B7564736D69650920CB0D5F1A821EE81117725BC`
- G481 RESULT: `60952F0DBD07E5140735446EB8F36E0CE705B2ECFD11A9878F957BD63DBDC581`
- G482 RESULT: `282CF9C1DDD9A51C9BAAE911E9CB4A4C4BA21CC9C8F938A0956425F8D267CC34`
- G483 RESULT: `FDF00A0271651266C30E57DD1AC7BF3401D7BCD8DDAF6E94C134FE3F94787212`
- G501 RESULT: `0273E0FFC5ABA86F29A02469319C53519C796C349A4F13C2ABC8295562797DDF`

## Final conclusion before freeze

G504 verdict: **PASS**. Route215's application survives the requested independent blind end-to-end audit. The exact component region is

`9/16<beta<4/7`, `rho<(4-7beta)/8`

with strict fixed margins. No whole-U1 or Goldbach conclusion follows.

Final RESULT freeze:

- `RESULT.md` read-only: `True`;
- SHA-256: `EDB2034DEF3FD871C279DB23985E626333870E718E94B8B80B26148882ABCF78`;
- required sidecar: `RESULT.sha256`;
- durable completion reference: `file:outputs/G504/RESULT.md#sha256=edb2034def3fd871c279db23985e626333870e718e94b8b80b26148882abcf78`.

`RESULT.md` was not modified after this hash was computed.
