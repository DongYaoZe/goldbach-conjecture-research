# G346 TRACE — Wave3 hostile integrator: exact post-zero-mode phase diagram

Date: 2026-08-30
Role: hostile integrator / research map
Write scope: `outputs/G346/` only.

## Durable session

Fresh Goal-mode logical session: `s_b13b495e646ff1bdf3966e5f`.
Bound durable child: `goldbach-g346-260830`.

## Project sources read independently

- `tasks/G346.md`, SHA-256 `0e521e0f5ec49cda9a6f8e170b590f96e3fc9e62607408f94520d57da3a5b209`.
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- Route115, SHA-256 `d13e22e31e046ce963234fbead95a025dd8e7e567ff91d5d86179d8950a85d3e` — hostile-certified ordinary Baker polygon.
- Route117, SHA-256 `0327a2ba1c239a9c366b7a7ac6196fef4e1876c20faaa404df8a2d26930dd3ba` — hostile-corrected endpoint/Type-I deletion; read only to prevent Route124 endpoint double count.
- Route118, SHA-256 `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f` — hostile-certified selector compression, q-support, actual-modulus BV collar.
- Route121, SHA-256 `821b316fb705ba603c24aab7bad33fd54ee7635d54fbe5ac47df1e783866e871` — hostile-certified q=1/core atom guardrail.
- Route125, current SHA-256 `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085` — off-zero hostile-certified; current file records G273/G301 duplicate certification.
- Route127, SHA-256 `82f91b3cd33bb7124ffc5dd26d953fa45b71b61fce7af0d5e12d474db5c8ac0f` — derivative actual-modulus Type-I deletion hostile-certified by G295/G327/G328.
- Route128, SHA-256 `5d3710eb983071cab6b1311675622e895c71dfc4773fc19405957738d8985918` — Route125 zero mode hostile-certified by G302/G323--G326.
- Route131, SHA-256 `7674fa5c816f684f1073cb49f8804236d576fcb183c936233426185beac893bb` — matched-moving-shift exact reduction, reclassified as short-interval energy.
- Route132, SHA-256 `f3558eada47c5c735558f7977b8a29dcf9b64aba50411d6084d554563c8d7015` — withdrawn DRZ v1 guardrail.
- Route134, SHA-256 `096b00f95fdaee26328b818440b55afabd05c20c129c45b182cdf7d1cb9ea1c1` — exact Fejer/short-interval-energy guardrail.
- Route135, SHA-256 `024cd34b8d0c0bffa2161c9d5b1d18cc1ae04ae22444fe38c212a4cfdd38c153` — hostile-certified complete Route125 lifted smooth-box theorem inside strict BC polygon.
- Route136, SHA-256 `0579f15ea07f8c6af1ba8fa8795e763c97baa0d95d02f37f04f6fffaf19a501c` — current parent live obstruction map, used only as a checklist; geometry rederived below.
- Route137, SHA-256 `03ac4df8d366eacd6fed438c228ee7c620206e8e9bcfd3933b5592a24ab5d30d` — structural common-gcd truncation.

No sibling `RESULT.md` or `TRACE.md` was read.

## Primary theorem sources independently inspected

### Baker 2012

Local primary extracted text: `outputs/G206/sources/baker_2012.txt`, SHA-256
`a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`.

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), Theorem 2, printed p.352:

`sum_{q~Q} max_{(a,q)=1}|S_q(a;x)| << (Q^(11/10)x^(4/5)+Q x^(11/12))Q^eps`
for `Q^(1/2)<=x<=2Q`, with `S_q` the prime reciprocal sum. The proof equation (3.1), printed p.362, treats the shortened interval `x<p<=(1+beta)x`, so smooth partial summation is legal. The theorem averages the full modulus family, not the fixed Goldbach target. Route115's hostile-certified gcd/orientation repair ensures the numerator is primitive before application and restores all subpower cofactors/frequencies.

### Bettin--Chandee

Primary source archive: `literature/bettin_chandee_1502.00769_source`, SHA-256
`2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`.

Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, arXiv primary preprint 1502.00769, Theorem 1, preprint p.2 / source lines 200--206. The coefficients `alpha_m,beta_n,nu_a` are arbitrary complex sequences on dyadic intervals, the inverse condition is `(m,n)=1`, and `vartheta != 0`. The bound is

`||alpha||||beta||||nu|| (1+|vartheta|A/(MN))^(1/2)` times
`(AMN)^(7/20+eps)(M+N)^(1/4) + (AMN)^(3/8+eps)(AN+AM)^(1/8)`.

There is no averaging over the fixed Goldbach target; Route125 creates the genuine trilinear variables by log lift + gcd extraction + Poisson before applying the theorem.

### Möbius Bombieri--Vinogradov

Primary extracted text: `outputs/G238/sources/murty_vatwani_chowla.txt`, SHA-256
`3fcda2c3e936d66ae4280565d9fc0783b6a41a21f2a721dfc15c872fe28acf61`.

Murty--Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), Proposition 3, printed p.115, quoting Siebert--Wolke Corollary 1: for every fixed `A>0` there is `B(A)>0` such that

`sum_{q<=x^(1/2)/(log x)^B} max_{a mod q} max_{y<=x} |sum_{n<=y,n=a mod q} mu(n)| << x/(log x)^A`.

The maximum is over all residue classes, primitive or nonprimitive, and all endpoints `y`; this is exactly why the actual modulus `d/(d,q)` is legal in Routes118/127 and the fixed target merely chooses a residue.

## Withdrawn theorem guardrail

On 2026-08-30 the current arXiv page for `arXiv:2601.00292` was independently opened. It explicitly says the paper is withdrawn and that a missed factor `L^2` in equation (2.53) changes `L^5` to `L^7`, so the claimed improved bound no longer follows. No DRZ v1 exponent is used by G346.

## H5 recomputation — complete Route125 region and first live exterior

Write `A=N^alpha`, `M=N^beta`, with `alpha>=1/2`, and in the central regime `alpha+beta>=1` put

`m=min(alpha,beta)`, `M0=max(alpha,beta)`.

Route125 nonzero exponents are

`E1 = 7/10(alpha+beta)+1/4 M0+3/20`,
`E2 = 7/8(alpha+beta)+1/8 M0`.

Thus exactly

`E1-1 = (14m+19M0-17)/20`,
`E2-1 = (7m+8M0-8)/8`.

In the central domain, `E1<1` implies `E2<1`, so Route135 completely deletes the fixed-margin cells

`14m+19M0<17`.

For `alpha+beta<1-delta`, nonzero modes are rapidly negligible by Route125 and the zero mode is now arbitrary-log small by Route128, so those fixed-margin lifted boxes are also not live.

The first central H5 boundary is therefore

`14m+19M0=17`.

Exact points:
- `alpha=1/2`: `beta=10/19`;
- diagonal: `alpha=beta=17/33`;
- on `alpha+beta=1` in the inherited half-plane `alpha>=1/2`: `(alpha,beta)=(3/5,2/5)`.

At `(1/2,1/2)`, `E1=39/40`, so the square-root lifted box is fully deleted after Route128+135.

A useful second line is where the second BC term itself crosses target:

`E2=1 <=> 7m+8M0=8`.

At `alpha=1/2`, this is `beta=9/16`. Therefore:
- `10/19 <= beta < 9/16`: only BC term 1 is exponent-fatal;
- `beta >= 9/16`: both BC terms are exponent-fatal (until any additional structural theorem intervenes).

The numerical dominance switches when

`E1=E2 <=> 7m+2M0=6`.

This switch occurs deep in the exterior, from diagonal `(2/3,2/3)` where both exponents equal `5/4`, to `(m,M0)=(4/7,1)`. It does not create coverage; it only says which already-failing BC term is larger.

For a fixed exterior cell the exact theorem improvement ledger is termwise:

`delta1=max(0,E1-1)`, `delta2=max(0,E2-1)`.

Each term with positive `delta_j` needs a relative gain stronger than `N^(-delta_j)` (or another mechanism replacing that term) to produce a power saving after the `N^o(1)` restoration. On `delta_j=0`, the exact endpoint target is `o(N/log N)`; a true `N log^{-1-eta}N` endpoint estimate would suffice without a power improvement.

## H4 recomputation — derivative actual-modulus Type-II

Route127 survivor:

`T_partial(N) = sum_{R<q<=Q_partial} c_R(q) log q sum_{dk+qm=N, d/(d,q)>sqrt(N/q)L^{-B}} mu(d)mu(m)log k`.

The q=1 atom is exactly absent because `log 1=0`, and all live derivative q satisfy `q>R` with `q<=N^o(1)`.

At fixed-power scale, if `d=N^delta`, then `(d,q)<=q=N^o(1)`, so

`log_N(d/(d,q)) = delta+o(1)`.

Therefore Route127's gcd gain is a genuine logarithmic/subpower wedge but **not** a new positive-width fixed-power region: the first power-scale survivor remains `delta=1/2` from above. The extremal `(d,q)=q` extension to about `d<=sqrt(Nq)` is only subpower and also requires the population condition `q|N`.

The first robust structural cell is the coprime sector `(d,q)=1` at the square-root actual-modulus boundary. For any live q, a k=2 diagnostic slice is

`c_R(q)log q log2 * sum_{d>sqrt(N/q)L^{-B}, (d,q)=1, 2d == N (mod q)} mu(d) mu((N-2d)/q)`

with positivity/support restrictions inherited from the original sum. Unlike Route121's q=1 atom this is not one universal q for every target; the exact obstruction is the full signed q-aggregate.

The theorem-facing target remains `T_partial(N)=o(N)`, because this is the first q-log derivative coefficient that would be multiplied by `1/log N` in a legitimate first-order smoothing/Mellin comparison. Any uniform `O(N log^{-eta}N)` bound for the full signed survivor would suffice. Ordinary q/k localization should not be advertised as exploiting derivative cancellation.

## H3 recomputation — matched family after common-gcd truncation

Take `H=L^K`, `G=L^(A+3)`. Route137 gives

`sum_{1<=h<H}|C_h^{g>G}(N)| <<_A NH/L^A`,

so the matched family may be restricted to `g<=G`, with `g|h`. Write `h=g ell`, `s=ga`, `t=gb`; then `g,a,b` are squarefree/pairwise coprime on support, `ga,gb<=R`, `(ab,ell)=1`, and the reduced equation is `bv-au=ell`.

The live recombined object is

`C_h^{<=G}(N)=sum_{g|h,g<=G} sum_{ga,gb<=R}^* mu(a)mu(b) T_{g,a,b,h/g}(N)`.

The signs in the a,b-family must stay inside `C_h`; triangle inequality across these cells is not part of the certified reduction.

First surviving atom:

`g=a=b=1`, giving

`sum_u mu(u)mu(u+ell) 1_{P^-(u(u+ell))>R} Lambda(N-u)Lambda(N-u-ell)`.

The same polylog shift `ell` moves both the Möbius/rough pair and prime pair at fixed reflection N.

Within the existing Route131 van-der-Corput architecture, a sufficient missing theorem is: for some fixed delta>0 and `H=L^K`,

`sum_{1<=h<H}|C_h^{<=G}(N)| << NH/L^(2+2delta)`

uniformly for every sufficiently large fixed even N; the removed `g>G` tail can be made smaller by choosing its A accordingly. Route134 shows that replacing this by a generic signed Fejer estimate is exactly a short-interval L2 energy estimate for `f_N(n)=Lambda(n)nu_R(N-n)`, so it is not a free averaging gain.

At fixed-power scale `g,a,b,h=N^o(1)`, so H3 has no positive-width exponent box; its improvement is structural (common-gcd truncation), not an exponent-sector deletion.

## Ordinary Baker exterior recomputation

Put `S=min(t1,t2)`, `T=max(t1,t2)`. Route115 completely deletes

`17/33<S<=T<9/17`, `T+11S/12<1`,

including its zero mode. Thus the live ordinary exterior is exactly

`17/33<S<=T<9/17`, `T+11S/12>=1`.

First exact frontier points:
- diagonal `(12/23,12/23)`;
- lower corridor closure `(17/33,19/36)`;
- top diagonal `(9/17,9/17)` has Baker exponent `69/68`, excess `1/68`.

Within this corridor Baker's second term is binding. For a fixed exterior cell define

`Delta_B=T+11S/12-1 >=0`.

A continuation of the same theorem architecture needs a relative gain stronger than `N^(-Delta_B)` on the restored nonzero family to obtain a power saving; at `Delta_B=0`, an endpoint `o(N/log N)` estimate is enough. The zero mode is not a live obstacle.

## Overlap / switching audit

One genuine new overlap exists and is already certified:

**Route125 off-zero + Route128 zero mode = Route135 complete strict-BC smooth-box deletion.**

This is genuine coverage that was absent before the zero-mode audits. In particular the root box `(1/2,1/2)` is now fully closed in the lifted coordinate.

No other certified switching closes a new region:

- Route127 is a derivative theorem interface, not a decomposition of the Route125 H5 exterior; its subpower gcd wedge cannot be double-counted as H5 fixed-power coverage.
- Route137/134 is a matched autocorrelation reformulation/structural truncation, not a partition of H5 or H4.
- The E1/E2 dominance switch inside the BC exterior changes which failing theorem term is larger but does not create a solved cell.
- Route124 is excluded: its displayed endpoint polygon is already inside Route117's endpoint deletion and is not counted.
- withdrawn DRZ v1 is excluded completely.

## Exact checker

`outputs/G346/phase_checker.py` uses exact `Fraction` arithmetic and verifies:
- Route125 first boundary points `(1/2,10/19)`, `(17/33,17/33)`, `(3/5,2/5)`;
- square-root exponent `39/40`;
- E1/E2 dominance switch line `7m+2M=6`, including `(2/3,2/3)` and `(4/7,1)`;
- ordinary Baker frontier and top excess `1/68`;
- derivative q/g power exponents are zero, so no fixed-power collar extension.

Final checker run before freezing: exit code 0, `checks=PASS`.

## Frozen result

`RESULT.md` frozen read-only after final reread/checker.
SHA-256: `d76b657631d5f2be9a6a37b476beee93c8d81d93a9ba8792a95de97c18ed0310`.
Sidecar: `outputs/G346/RESULT.sha256`.

## Final validation

- Frozen hash matches sidecar: `True`.
- `RESULT.md` attributes: `ReadOnly, Archive`.
- Child files only: `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `phase_checker.py` under `outputs/G346/`.
- Git scoped status: `?? outputs/G346/`.
- Exact checker rerun: `checks=PASS`.
- Secret scan: no findings.
- No Lean/lake command invoked.
- No git push invoked.

Goldbach remains OPEN.
