# G550 TRACE

Date: 2026-08-31  
Logical session: `s_dab07eeb3638e166faebd722`

## 0. Scope and infrastructure

Assigned task: `tasks/G550.md`, SHA-256

`46b0705d406d86661556c806ddddbbbb910f70cfef117cbcccda559bd09771bc`.

Owned project write scope: **only `outputs/G550/`**.

The task explicitly says Git, Python, and the Python LWS CLI are under repair and must not be invoked. There was one sequencing error before the task packet was successfully read:

1. I inferred a durable id `goldbach-g550-260831` from the current date and attempted
   `$env:PYTHONPATH='src'; python -m lws child-bind-session ...`.
2. It failed with `unknown child dispatch: goldbach-g550-260831`; no registry binding occurred.
3. A subsequent pre-task status lookup also used the Python LWS CLI and found no G550 dispatch.

After reading the task packet, **no further Python, Git, or Python LWS CLI command was used**. Per Route234, registry bind/completion is therefore deferred rather than blocking the mathematical artifact. The native Local Shell logical session and Goal plan remain the durable work record.

No Lean/lake command was run. No push was performed.

## 1. Protocol and project sources

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G550.md`;
- Route125, Route205, Route216;
- Route228 and Route234;
- G527, G528, G529;
- G483 and G484 for the Irving pair-mask / end-to-end source interface;
- prior-wave G465 for the current complete-Kloosterman theorem map.

Current-wave sibling RESULT/TRACE artifacts were not read. Only neighboring Wave21 task titles were inspected to avoid accidental duplication.

A complete hash ledger is in `SOURCE_MANIFEST.txt`.

## 2. Primary source audit

### 2.1 Irving

Cached under `outputs/G550/sources/irving1301.6372.txt`.
SHA-256:

`2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.

Directly inspected Lemma 3.2 proof, printed pp.6--9. The exact proof order is:

1. opening triangle `sum_{q~Q}|W_{a,q}| <= sum_{l~L} W1(l)`;
2. Cauchy on `W1(l)`;
3. expansion in `m1,m2`;
4. additive reciprocity;
5. incomplete reciprocal/Kloosterman sum;
6. Lemma 2.1 square-root/gcd estimate;
7. final numerator gcd decomposition `(l,a)=u`, `(m,a/u)=v`, `a=uvc`.

Under Route205 variables `l=r`, `m=p`, `q_irving=n`. Therefore the **first** loss of the physical residual `mu(r)` is the opening triangle, not the later Cauchy step.

### 2.2 Fouvry--Shparlinski

Cached under `outputs/G550/sources/fouvry_shparlinski_2011.txt`.
SHA-256:

`ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Directly inspected Lemma 2.1. The exact square-root piece is

`tau(c) tau((a,c)) log(2c) c^(1/2)`

in addition to the Ramanujan/gcd term. This confirms why the binding prime-pair branch is not improved by ordinary BT/BDH: the root term itself does not impose a useful prime congruence.

### 2.3 Modern complete Kloosterman sources

Inspected theorem statements in:

- Pascadi 2026 `Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums`, cached SHA-256 `499affddc118c99ebea779a86ebf8ea09ec9996ed881d0898c183a48972bcf02`;
- Blomer--Pascadi 2026 `Bilinear forms with Kloosterman sums via quadratic characters`, cached `main.tex` SHA-256 `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

The fixed-r completion has

`c ~ R G^2 ~ N^(2-2 beta)/Z`, `D=c/P ~ N^(2-3 beta)/Z`,

with power ratio `(2-3 beta)/(2-2 beta)` between `3/10` and `5/14`, below the favorable near-root ranges of these theorems. A global cross-residual completion instead creates a varying linked modulus/argument family not covered by the fixed-modulus ordinary-array statements.

## 3. Exact pre-triangle packet

Retained the schematic but theorem-faithful family

`H^(-1) sum_h c_h sum_{n~P} eta_n sum_{r~R} mu(r) sum_{p~G prime} Gamma(r,p,n,h) e_n(-Nh inv(rp)) e(Nh/(rpn))`,

with:

- fixed adversarial `N`;
- `R=N^lambda Z`, `G=N^nu/Z`;
- one-count physical selector;
- giant prime `p`;
- arbitrary squarefree residual `r`;
- grouped Vaughan coefficient `eta_n`;
- material frequency `h`;
- exact numerator-gcd layers;
- smooth reciprocity factor.

Power identities checked:

`RG=N^(1/2)` and `R=H^2 Z`.

## 4. Signed residual attack

Attempted to keep `mu(r)` through the whole `x=rp` family and apply Cauchy only after the product family is assembled.

The selected product count is `O(Q0/L)` from the giant-prime density. Expanding the `n`-energy:

- diagonal: `P Q0/L`;
- generic cross-product pair: reciprocal completion modulus `~Q0^2=N`, giving Fouvry--Shparlinski square-root cost `Q0`;
- number of cross pairs: `O(Q0^2/L^2)`.

Thus the direct coefficient-blind bound returns energy scale `Q0^3/L^2`, and after `||eta||_2 ~ P^(1/2)L^O(1)` the power is

`P^(1/2) Q0^(3/2) = N^(beta/2+3/4) = N^(1+lambda/4)`.

This is a fixed-power regression by `R^(1/4)` at equality. To reach the desired pre-lift target in this architecture, the cross-residual energy would need a signed saving `R^(-1/2)L^(-2-2 eta)` relative to this coefficient-blind scale. Conclusion: ordinary global positive Cauchy is strategically wrong.

## 5. Prime-pair dispersion target

For fixed residual `r`, the binding Irving square before the final root contains

`sum_{p1 != p2 prime~G} sum_{n~P} w(n) e_{r p1 p2}(-Nh(p1-p2) inv(n))`.

Termwise FS root + prime cardinality gives `R^(1/2)G^3/L^2` up to fixed source logs. The final square root gives the known `1/L` prime-density factor.

Therefore a new theorem giving **one further final `L^(-1-eta)`** can be formulated as an extra `L^(-2-2eta)` saving in this prime-pair aggregate before the square root, after fixed source logs are normalized. This is only logarithmic strength, but it is a genuinely new mean-value theorem over incomplete Kloosterman sums; BT/BDH does not provide it.

## 6. R = H^2 audit

At `Z=1`, `R=H^2` exactly. Rechecked the coefficient-blind Parseval normalization: diagonal energy `Q0 P` gives

`Q0/sqrt(H) * sqrt(Q0 P) = Q0^2=N`.

Thus a useful weighted h-energy theorem needs subdiagonal saving `L^(-2-2eta)` at energy level (or an equivalent nonpositive weighted-Cayley theorem).

## 7. Character / zero-density audit

After the legal Vaughan reassembly test to a prime modulus `n~P`, multiplicative character expansion produces residual polynomial `sum mu(r)chi(r)` and giant-prime polynomial `sum_p chi(p)`.

- Principal character: explicit; residual is ordinary Mertens after finite coprimality deletion and is harmless.
- Nonprincipal bulk: separate large-sieve moments have power skeleton `P^(3/2)(RG)^(1/2)=N^(3 beta/2+1/4)`, equal to `N^(35/32)` at beta=9/16 and `N^(9/8)` at beta=7/12. Fixed-power supercritical.
- Exceptional real characters cannot be discarded; residual length is only `P^(lambda/beta)` with exponent in `(2/9,2/7)`, far too short for a uniform PNT-in-character estimate.

Conclusion: separate character moments/zero-density do not recover one log. A joint Gauss/Mobius/prime character moment would be a new theorem.

## 8. Structural prime-density component

New positive component:

Restrict residual `r` to a deterministic one-count product of `J` primes in prescribed fixed positive-power windows with total power `lambda` (polylog `Z` absorbed into one window). Then elementary prime upper bounds give

`#R_J(Z) <<_J R/L^J`.

Because Irving's opening triangle is linear in the residual family, the inherited full-restoration estimate improves by exactly `L^-J`:

`T_J(Z) << N Z^(-1/4) L^(C0-J) + N^(1-c_beta)`.

Hence any fixed integer `J>C0+1+eta` satisfies the desired signed-log-size target on this structural component. This does not use residual sign; it is a true support-density deletion.

Special case J=1: residual r prime supplies the “second prime-density logarithm” beyond the giant p. In an ideal zero-overhead ledger it reaches only `O(N/L)` after the Route125 lift, so not little-oh. The arbitrary squarefree residual family is not covered by any fixed J macroscopic-prime decomposition.

## 9. Validation artifact

`CHECKER.ps1` is PowerShell-only, as required by G550. It checks:

- `lambda=2(beta-1/2)`;
- equality critical Irving exponent = 1;
- global Cauchy exponent = `1+lambda/4`;
- fixed-r completion dual ratio `<5/12`;
- separate character exponent `3beta/2+1/4>1`.

`CHECKER.txt` records a PASS at beta = 9/16, 23/40, 7/12.

## 10. Final mathematical status

No current theorem checked here gives the missing `L^(-1-eta)` uniformly over the complete bounded-polylog residual family.

Most economical whole-family targets:

1. a prime-pair incomplete-Kloosterman dispersion gain `L^(-2-2eta)` before Irving's square root, or
2. a subdiagonal weighted h-energy gain `L^(-2-2eta)`, or
3. directly the exact signed pre-triangle transition theorem with post-restoration bound `N Z^(-1/4)L^(-1-eta)`.

The global residual-Cauchy route is less economical because it needs the fixed-power factor `R^(-1/2)` in addition to logarithms.

Goldbach remains **OPEN**.

## 11. Terminal protocol state

Terminal validation completed using only PowerShell/native Local Shell tools after the task packet was read.

- `secret_scan` on `outputs/G550`: clean.
- `CHECKER.ps1`: PASS at beta `9/16`, `23/40`, and `7/12`.
- Owned-file scope inspection: every G550 mathematical/source/validation artifact is under `outputs/G550/`.
- `RESULT.md` frozen read-only with `attrib +R`.
- Final SHA-256:

  `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`

- `RESULT.sha256` records the same value.
- Post-freeze `Get-FileHash` rehash matched exactly and `IsReadOnly=True`.
- `RESULT.md` was not edited after freeze.

Python LWS registry binding/completion remains intentionally **deferred** under the explicit G550/Route234 infrastructure rule. The pre-read failed bind attempt caused no child registry mutation. The native Local Shell Goal/session is the terminal durable record for this run.
