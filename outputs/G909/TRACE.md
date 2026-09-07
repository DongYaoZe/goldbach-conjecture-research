# G909 TRACE — hostile endpoint integration for U1 beta=4/7

Date: 2026-09-01
Child: `goldbach-g909-260901`
Session: `s_a291a6a4c403aa3fb3e60ed7`

## T00 — task/protocol fence

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G909.md` before substantive endpoint work.

Task requirements enforced:

- one fixed adversarial sufficiently large even target `N`;
- no target averaging used as a substitute for pointwise control;
- deterministic one-count preserved;
- physical Mobius/kappa/root-number chronology retained until the first positive/absolute step and never reused afterward;
- exact algebra, frozen project input, primary-source theorem use, candidate reasoning, and finite diagnostics kept distinct;
- no Lean/lake; no push; writes only under `outputs/G909`.

Protocol SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
Task SHA-256: `a06f37c7a080d2805fa7de85af25588e716b94f006583c721bf492f7f9fef736`.

## T01 — required sibling finals and equality ancestry

Read and hash-validated:

- G817 RESULT: `ef6da458cb8833a00fd5019f82699d3804a4ad25bbf486cd67b390dda513883a`;
- G859 RESULT: `5b3aa09fd20b030e7bbe4c858fd45ceb2e562c91e8210393210e7bf5f847e5f6`;
- G858 RESULT: `62572c7698d43f8f00a927d3c7c8678613ac815e6e888b05e32e0d714b25667f`.

Then read the actual one-copy/interface ancestry needed to decide whether their endpoint logs were physically legal:

- G815 `1f1eefde0135d60fc54cc808a6537a4d8d8335046310532979dcaa3cb2b80099`;
- G816 `2d82c0ac2a75b93abf491e56df239f7e915c9fa065d7eaf02e0c32c2f91cfb06`;
- G747 `aeb72105248476edf0e7797958b521a4145756a0c97fca6692184ef8b71fa371`;
- G583 `6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b`;
- G603 `be2f902e0fb0f679a983375b9b856cdf2f73c3e13c788ff52b1b60439ab43044`;
- G635 `ce31e12307500c74de6a9a9efec3d9e9ff699711b186b336a9abebeb2673a621`;
- G617 `a061116e23e39b0c2f503a5c8eac560945c699330886778cfb87ba484731d2d8`;
- G550 `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`;
- G562 `eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`;
- G673 `d6d3512db4b8eee38a91c421b6ba19d92fbe327687a1edaf0e4a7bfefaac376e`;
- Route291 `d6eba859159655b9aef5df38c9c175a18a751f3367aa1fc9422dc906f17a18e2`;
- Route301 `a4ab7bbfc7d9932fccb6975177ac4d176247ec023b1a7c6227792cc0123ebf38`.

Purpose of the ancestry read: G909 needed the literal packet and restoration chronology, not only the final endpoint exponents.

## T02 — primary Irving source

Read cached primary TeX `outputs/G483/sources/irving-src/kloost_paper2.tex`, SHA-256

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Inspected directly:

- the Type-II modulus Cauchy and expanded pair step;
- the additive reciprocity / summation-by-parts removal of the smooth `q` factor;
- the arbitrary modulus endpoint partial sums;
- the Type-I incomplete reciprocal estimate;
- the Vaughan reduction and overlap rule: Type I only needs the truly short range while overlap cells may be treated as Type II.

Important source observation: Irving prints `U=V` for his own optimization, but this is a choice in his proof of the theorem, not an algebraic restriction of Vaughan's identity. G909 therefore separately derives the exact two-parameter Vaughan identity rather than inferring asymmetric legality from Irving's optimized statement.

Fresh status check on 2026-09-01: arXiv:1301.6372 remains live; no withdrawal/correction notice affecting the used argument surfaced.

## T03 — primary Fouvry--Shparlinski source

Read cached extracted primary text `outputs/G362/sources/fouvry_shparlinski_2011.txt`, SHA-256

`ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Inspected directly:

- Lemma 2.1, whose completion term contains the literal factor
  `tau(q) tau((a,q)) log(2q) q^(1/2)`;
- the displayed Vaughan `W1,W2,W3,W4` structure;
- the `W4` Cauchy expansion and use of `sum tau(m)^2 << M L^3`;
- the dyadic W4 summation.

Fresh status check on 2026-09-01: the Acta Arithmetica 150.3 (2011) paper is live on the Institute of Mathematics PAN site; no withdrawal/correction affecting Lemma 2.1 or the Vaughan calculation surfaced.

## T04 — exact endpoint powers

Set

`P=N^(4/7)`, `Q0=N^(1/2)`, `H=N^(1/14)`, `R=N^(1/7)`, `G=N^(5/14)`.

Checked exactly:

- `R=H^2`;
- `RG=Q0`;
- `P^(3/2) R=N`.

These identities identify the endpoint Type-I power as exactly critical.

The checker later verifies the two Type-II power branches as

- first branch `N^(25/28) S^(1/2)`;
- second branch `N S^(-1/4)`.

Thus only the second branch is logarithmically critical at small `S`; the first has fixed power room throughout the relevant endpoint lower collar.

## T05 — exact asymmetric Vaughan algebra

Derived independently:

`Lambda = mu_{<=U}*log - mu_{<=U}*1*Lambda_{<=V} + 1*mu_{>U}*Lambda_{>V} + Lambda_{<=V}`.

Derivation:

1. `Lambda=mu*log` and `log=1*Lambda`;
2. split `mu=mu_{<=U}+mu_{>U}` and `Lambda=Lambda_{<=V}+Lambda_{>V}`;
3. replace `mu_{>U}=mu-mu_{<=U}` in the low-Lambda term;
4. use `mu*1=epsilon`.

Therefore independent `U,V` are exact algebra. No external asymmetric-Vaughan theorem is required.

For `U=L^u`, `V=L^v`, all source range constraints hold for sufficiently large `N`, since every fixed polylog is much smaller than the positive-power giant scale `G`.

## T06 — hard-n coefficient interface

Replayed the G815/G858 inventory against the endpoint packet.

Passed layers:

- deterministic prescribed-J selector does not depend arithmetically on hard `n`;
- physical hard prime `n` is automatically coprime to `rsm` because `rsm~Q0<P~n`;
- `n|Nh` forces `n|N` on the material range; at most one hard prime, and the nonprincipal root-number reassembly vanishes there;
- root numbers are already the explicit centered reciprocal kernel, not a hidden coefficient sign;
- numerator gcd descents are source-internal / absolutely summable;
- remaining `n` dependence is smooth/local/Archimedean.

Using G583/G603's concrete normalization: after extracting the one Route125 lift log, multidimensional Abel/Stieltjes has `O(1)` total variation, and the weighted material-frequency derivative moment is summable. Hence no extra fixed endpoint logarithm is charged for separation or material restoration.

## T07 — endpoint-specific grouped multiplicity audit

This was the principal unresolved hostile issue inherited from G858.

G858's compact-interior safe wording was `N^{o(1)}` grouped representation growth after `(r,s)->ell`. At beta=4/7 one cannot simply multiply a log-critical estimate by arbitrary `N^{o(1)}`.

G909 split the synthetic factor by size.

### Fixed-polylog critical collar

Let every physical residual prime window have exponent at least `rho_*>0`. If `s<=L^B`, then for sufficiently large `N`, every prime factor of synthetic `s` is below `N^(rho_*)/10`, whereas every physical residual prime is above that threshold.

Given `ell=rs`, the physical residual is therefore exactly the product of the seven macroscopic prime factors in the prescribed windows, and `s` is the remaining small factor. Deterministic labeled one-count removes permutation/relabeling copies.

Conclusion: critical-collar grouped multiplicity is `O(1)`.

### Larger synthetic factor

For larger `S`, fixed-depth Vaughan/grouping multiplicity is divisor-bounded, hence `S^{o(1)}`. The binding Irving branch contributes `S^{-1/4}`, so the product is `S^{-1/4+o(1)}`. This absorbs the subpower multiplicity once the cell leaves the lower collar.

Conclusion: no arbitrary `N^{o(1)}` factor survives at the actual log-critical point.

## T08 — hard Lambda(n) ledger

Type I: F-S completion contributes `n^(1/2) log n`; physical hard weight is `Lambda(n)`. On prime hard moduli,

`sum Lambda(n) n^(1/2) log n << P^(3/2) L`.

Charge: `+1` fixed log.

Type II: weighted Cauchy gives

`(sum_{p~P} (log p)^2)^(1/2) << P^(1/2) L^(1/2)`.

Charge: `+1/2` fixed log.

No hard-prime-density negative credit is permitted: it is already consumed by the physical `Lambda(n)` normalization.

## T09 — Type-I exponents

`W2`: promote `U<s<=UV` overlap cells to Type II. On remaining `s<=U`, `log s/log G=L^(-1+o(1))`. Ledger:

`-7 residual +3 restoration +1 hard-Type-I -1 projector +u length = u-4`.

So `e_I2(u)=u-4`.

`W3`: short length `V=L^v`; long `log m` is positive-power and consumes the giant projector, leaving no extra negative log. Ledger:

`-7+3+1+v=v-3`.

So `e_I3(v)=v-3`.

## T10 — Type-II source replay

Worst `W4` orientation: smaller factor carries `Lambda(s)`; long factor has `|beta_m|<=tau(m)`.

Inside the squared modulus moment:

- two long-variable divisor second moments contribute `L^6`;
- literal F-S completion contributes one `L`;
- prescribed residual divisor complexity is constant;
- numerator-gcd descent contributes no fixed log on the critical branch.

Squared cost: `L^(7+o(1))`; after root: `L^(7/2+o(1))`.

The physical giant projector remains visible on the short Lambda factor:

`(1/log G) sum_{s~S} Lambda(s) << S L^-1`.

Together with hard-modulus `+1/2` and `S^-1/4`:

`e_II,Lambda(u)=-7+3+7/2+1/2-1-u/4=-1-u/4`.

Opposite W4 orientation: allocate `1/log G` to the long Lambda factor, making `Lambda(m)/log G` bounded on prime support. Source amplitude cost is at most `3/2`, plus hard-modulus `1/2`, so

`e_II,beta(v)<=-7+3+3/2+1/2-v/4=-2-v/4`.

Promoted W2/W3 Type-II cells are no worse.

## T11 — entropy/restoration audit

Checked every potential endpoint cardinality cost.

- seven prescribed physical windows are fixed component labels: no moving window dyad sum;
- two global equality arithmetic scale families plus Route125 lift are already exactly the Route301 linear `+3` budget;
- `b,f` share variables are handled by Abel/Stieltjes, not global positive dyadic summation;
- material `h` is restored by weighted Poisson moment, not cardinality;
- gcd/numerator states are absolutely summable on the critical branch;
- W4/Type-II synthetic scale sum is geometric because of `S^-1/4`;
- the genuine fixed-polylog lower collar has only `O(log log N)=L^{o(1)}` dyadic cells;
- no full `+1` Vaughan-window logarithm is legal or necessary.

## T12 — optimization

Four binding exponents:

`u-4`, `v-3`, `-1-u/4`, `-2-v/4`.

Solve separately:

`u-4=-1-u/4` -> `u=12/5`, value `-8/5`.

`v-3=-2-v/4` -> `v=4/5`, value `-11/5`.

Global maximum: `-8/5`.

Thus

`U=L^(12/5)`, `V=L^(4/5)`

and restored endpoint component

`<< N L^(-8/5+o(1)) + N^(1-c)`.

Margin beyond `N/L`: `L^(-3/5+o(1))`.

For comparison only: symmetric `U=V=L^(8/5)` gives G817's weaker but still positive `-7/5` exponent.

## T13 — sign chronology audit

No gain is attributed to a sign after an absolute/positive step.

- residual physical Mobius/kappa stays in the one-copy coefficient until Abel transfer and the subsequent Irving absolute/triangle step;
- after Irving erases it, no Mertens/Mobius cancellation is invoked;
- root-number data are algebraically reassembled into the centered reciprocal kernel before theorem use and are not reused later;
- hard-Lambda Type-II treatment is a positive weighted Cauchy;
- all endpoint savings in the final ledger are explicit density, physical projector, and analytic range factors.

PASS.

## T14 — exceptional branches

Checked against frozen endpoint ancestry:

- principal `1/(n-1)` centering term: fixed-power smaller;
- hard primes dividing fixed `N`: at most one and nonprincipal piece vanishes;
- proper hard prime powers: fixed-power smaller;
- proper powers in giant `Lambda/log` replacement: endpoint exponent `25/28<1`;
- nonbinding first Type-II branch: fixed power margin;
- beta>4/7: not improved by this log audit.

## T15 — finite diagnostics

Created `outputs/G909/checker.py` and ran it.

Recorded output:

```text
G909_DIAGNOSTICS_PASS
endpoint_scales: H=1/14 R=1/7 G=5/14 P=4/7
TypeII powers: term1=N^25/28 S^1/2 term2=N^1 S^-1/4
asymmetric optimum: u=12/5 v=4/5 max_log_exp=-8/5
margin beyond N/L: 3/5 log power
```

The checker validates exact rational exponent arithmetic only. It is not an infinite theorem proof.

## T16 — final classification

Endpoint integration verdict:

`HOSTILE PASS / PROMOTE prescribed-J=7 beta=4/7 equality component`.

Scope exclusions retained:

- unrestricted `Omega(r)=7` not covered;
- beta>4/7 not covered;
- later Stage-B moving-Gram packet not covered;
- whole U1 equality open;
- binary Goldbach open.

Final required protocol operations after writing this TRACE: rerun checker, scope/status inspection, secret scan, freeze RESULT read-only, compute/verify SHA-256, durable child-complete, finish logical session.

## T17 — final verification / freeze

Final checker rerun: `G909_DIAGNOSTICS_PASS`.

Task-owned file scope at freeze: `outputs/G909/` only; repository status for the task path is untracked `outputs/G909/` with no writes outside that directory by G909.

Secret scan on `outputs/G909`: no findings.

All checked text artifacts contain no unexpected non-newline control characters; `checker.txt` uses ordinary Windows CRLF line endings only.

`RESULT.md` was set read-only and frozen with SHA-256:

`f2318ba20d05e362371472c5653dc464484e08a2ee13c031f1d7042c1a115537`.

`RESULT.sha256` was written and immediately verified against the frozen file.
