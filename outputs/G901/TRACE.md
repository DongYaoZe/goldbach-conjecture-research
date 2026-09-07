# G901 TRACE

Date: 2026-09-01
Task: `G901 — Full-range multi-Buchstab anatomy theorem`.
Fixed target: one adversarial sufficiently large even `N`.

## Session / protocol

- Durable logical session: `s_6b49c236b145d0ea1f6539a0`.
- Goal plan: `5e68c4df6e69400fb37e2b8cf47392ab`.
- Read `tasks/G901.md` and `00_RESEARCH_PROTOCOL.md` before substantive work.
- No STRICT BLIND fence applies.
- No Lean/lake; no push/commit; every write is under `outputs/G901`.

## Frozen/project inputs

Read frozen/hash-valid:

- G851 RESULT `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`.
- G856 RESULT `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`.
- G894 RESULT `17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f`.

G894 is REPAIR, not FAIL. G901 carries its omitted `sigma(L)<L/3` condition and its compact-subrange endpoint discipline.

At the initial dependency gate, most G893/G895--G900 sibling results were absent or unfinished and were not used positively.

## Primary sources / status

Positive theorem interfaces directly read from local primary/current texts:

1. Lichtman arXiv:2309.08522, archive SHA-256 `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`: Proposition 5.2, Proposition 3.2, well-factorable modified upper/lower sieve weights.
2. Maynard, *Primes in Arithmetic Progressions to Large Moduli II*, local primary text SHA-256 `2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.
3. Matomaki--Zuniga-Alterman, *Weighted sieves with switching*, local published-text SHA-256 `17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`: linear-sieve functions and Lemma 2.5.
4. Runbo Li 2026 published PDF SHA-256 `bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`: fixed-N `1.9728` lower theorem.

Web status checks on 2026-09-01 confirmed current arXiv/publisher records and surfaced no correction or withdrawal affecting these interfaces.

## Multi-Buchstab polytope derivation

For exposed exponents `s_i`, total `S`, target total source level `Theta`, partition the exposed primes among `Q1,Q2,Q3` and split residual well-factorable exponent `R=Theta-S` as `r1+r3=R`. Set

`A=sum(I1)+r1`, `B=sum(I2)`, `C=sum(I3)+r3`.

Literal Lichtman Proposition-5.2 principal inequalities at medium HB exponent `nu`, `kappa=7/32`:

- `A<nu`;
- `2nu+B+2C<1`;
- `kappa+nu+A+5B+2C<2`;
- `2kappa(nu+C-B)+nu+A+5B+2C<2`.

The legal Type-II set is the finite union of these linear polytopes. Full Type-II coverage means every medium `nu` has an assignment. No-medium cells use Proposition 3.2 separately.

This direct finite-feasibility formulation replaced an earlier exploratory subset-sum shorthand; the shorthand is not load-bearing.

## Two-prime old-level coverage

For `ell~x^s`, `p~x^v`, `p<ell`, target old level `Theta0=vartheta(s)`:

- when `nu` is large enough, put `p` into Q1;
- otherwise put `p` into Q3;
- retain the same total Q1/Q3 exponents as the one-prime G851 construction.

The two assignments overlap if `vartheta(s)-s>2v`. Since `v<s` and the useful one-prime range has `vartheta(s)>3s`, this holds for every physical second prime.

This was the decisive hostile check: the complete second Buchstab identity has a baseline old upper transfer, so no unmatched second-prime region is discarded.

## Strong two-prime transfer

Set `t=s+v`, put the ordered product `ell p` in Q2, and take total level `Theta1=vartheta(t)`.

On the certified region `t<=25/128`, `vartheta(t)=(1+t)/2` and

`vartheta(t)-t >= 103/256 > 1/3`,

so the residual Q3 factor stays positive for all medium HB exponents. No-medium fallback has reserve

`2/3-153/256=53/768`.

One-count is exact because every residual sieve prime is smaller than `p<ell`; the two largest prime factors recover the exposed pair.

## Nested coefficient and signs

Physical identity:

`S(A_ell,ell)=S(A_ell,z)-sum_{z<=p<ell} S(A_{ell p},p)`.

To lower-bound the first layer, lower-sieve the first term and upper-sieve each positive second term. A stronger second-layer upper estimate raises the first-layer lower estimate; the first layer is globally subtracted from the bad-count upper bound. No discrepancy-norm sign is reused.

Normalize `phi=f/(2e^gamma)`, `Phi=F/(2e^gamma)`. From the published linear-sieve DDE,

`(u phi(u))'=Phi(u-1)`.

With `d_s=vartheta(s)-s`, `H(v)=phi(d_s/v)/v` satisfies

`H'(v)=-Phi((d_s-v)/v)/v^2`.

Therefore the old second-stage terms reassemble the direct lower-sieve coefficient. Stronger cells contribute exactly

`[Phi(u0)-Phi(u1)]/(s v^2)`,

where `u0=(vartheta(s)-s-v)/v` and `u1=(vartheta(s+v)-s-v)/v`.

If the new level is reset to the old level, the increment is identically zero. This is the double-count firewall.

## Safe explicit triangle

Selected

`s in [1/9,147/1280]`,
`v in [(1-s)/11,25/128-s]`.

`polytope_check.py` gives exact rational support margins and verifies:

- `v<s`;
- `s+v<=25/128`;
- old level has fixed room;
- new Q3 has `>=103/256` pre-medium room;
- final `a` stays strictly inside `L<29/50`;
- the outer `L` break `2/a-1` lies above `s*=147/1280`.

On the triangle, `u1=u0+1/2` and `4<u0<u1<=5`. Hence only

`Phi(u)=[1+int_2^(u-1) log(t-1)/t dt]/u`

is needed.

## Numerical exploration and non-load-bearing failures

- A first scipy call under the Workbuddy Python failed because scipy was not installed; no mathematical output was used.
- A nested mpmath diagnostic under Anaconda timed out; not load-bearing.
- An early diagnostic touched `u=5` under floating comparison; repaired only for exploration.
- Fast scipy diagnostic in Anaconda estimated the whole explicit triangle saving at about `1.2225e-5`, motivating the interval certificate.

These exploratory scripts are not theorem inputs.

## Directed interval certificate

`cert_u5_rect.py` uses `mpmath.iv` at 70 digits and validated composite Simpson with an explicit fourth-derivative remainder.

It also certifies `Phi'(u)<0` on `[4,5]` with 64 rational subintervals; worst upper derivative:

`-0.0011450255724607613`.

The load-bearing lower bound uses 8 rational `s` strips and 8 rational `v` rectangles per strip. Exact retained area:

`168259/31142707200`.

Certified saving:

`[9.7912592109700121108654e-6, 9.7920084829643770787916e-6]`.

`cert_final_17510548.py` evaluates the exact G856 six-integral interval formula with 128 panels at

`a=4377637/2500000=1.7510548`.

Old excess:

`[9.1399162995560995804198e-6, 9.1399187670265662395519e-6]`.

Net margin:

`[6.5134044394344587131356e-7, 6.5209218340827749837182e-7]`.

The assertion that the lower margin is positive passes.

## Theorem status

Together with frozen G854/G855 terminal/deweighting/one-count cleanup and Runbo Li's published fixed-N lower theorem, the positive coefficient gap yields Proposition `(1+1.7510548)` from the stated inputs.

Classification:

- polytope: `proved_lemma`;
- old-level full second-prime coverage: `proved_lemma`;
- stronger two-prime transfer: `proved_lemma`;
- nested coefficient: `proved_lemma`;
- interval saving and coefficient comparison: `finite_verified`;
- restricted theorem `(1+1.7510548)`: `candidate_breakthrough / internally proved from stated inputs`, pending independent hostile duplicate.

Binary Goldbach remains OPEN.

## Finalization

The long initial PowerShell write command failed before writing RESULT/TRACE because the generated command exceeded a Windows command-length boundary. It caused no project mutation outside `outputs/G901`; RESULT and TRACE were then written through the local Python tool.

No Lean/lake. No push. Final scope validation, secret scan, RESULT freeze/hash, Goal completion and durable child completion follow this entry.
