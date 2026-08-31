# G562 TRACE — direct U1 equality weighted-h / pre-triangle attack

Date: 2026-08-31

## Durable/session setup

- Requested shorthand: `G562`.
- Fresh Local Shell logical session: `s_78bc61c24a5a00824106b0c6`.
- Goal plan: `e2402788e0634a4a813b052e6e0fa87b`.
- The inherited old-batch guess `goldbach-g562-260830` was tested first and correctly returned `unknown child dispatch`.
- A read-only `lws child-prompt` lookup showed that the actual registered child is `goldbach-g562-260831`.
- Bound successfully:
  `goldbach-g562-260831 session=s_78bc61c24a5a00824106b0c6`.
- This date rollover is infrastructure bookkeeping only; the task packet is `tasks/G562.md`.

## Task constraints

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G562.md` before mathematical work. G562 is not marked blind. The task requires:

- fixed adversarial even `N`, no target averaging;
- preserve Möbius/kappa signs and exact physical family counts;
- preserve principal/zero/nonunit/prime-power layers and theorem hypotheses;
- exploit equality `R=H^2` before Irving's opening triangle, without replacing the packet by the known power-supercritical positive global Cauchy;
- only write under `outputs/G562`;
- preserve `TRACE.md` and `RESULT.md`;
- no Lean/lake, no push;
- freeze RESULT read-only, write `RESULT.sha256`, scope-validate, `git diff --check` task-owned editable files, secret-scan, and durable-complete.

## Sources read

### Current parent/project frontier

- `tasks/G562.md` — SHA-256 `e35f4ff97cf61bec28c326d146b1a0337b3c7b676ac594868929fdcee8b334f0`.
- `00_RESEARCH_PROTOCOL.md` — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- Route239 — `5d48e9b9ceb25998c5d3b66f643799fb53b82e032aa773f21b16cd88cd094ba3`.
- Route240 — `9ebdfca4af11ca473f3f73a139d58c92ae0e0b9d83867d90c1db5c9061ceb556`.
- Route198 — `d28e2e893049e98d47bfb4085739ef8f6f00ca64eb51cf8df8302f76fe322ff6`.
- G550 — `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`.
- G529 — `d43d10e76f39a1ee8682da9e005960b54852c26732f836f9f200284bd52a1f26`.
- G464 — `e7686c0080fb87e4320e8a694daf777c740ed6daee7a6202b441277ed3ddfc6b`.
- G452 — `4342bf066a2135aac929fd838a0695ba00acac462ce3de755ffc39aa4b5fc57d`.
- G527 — `782b1549d5a37c38fe7fd8e9e8c186a3bc43cd4e6a8843bec8f2d9aa3159f0bd`.
- G528 — `a078c748d909975763d8f56591c95529bc509b263b61acb506e20e97b6d315af`.

Sibling **task packets** G554--G561 were read only to map responsibility. In particular G561 directly attacks fixed-r prime-pair dispersion; G562 therefore focuses on the complementary h-weighted/pre-triangle geometry. No G561 RESULT/TRACE was used.

### Primary source

- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, cached text SHA-256 `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.
- The exact Fouvry--Shparlinski square-root term and current theorem-interface facts are inherited from the source-audited G528/G550 ledger; G562 does not change those source formulas.

### Fresh 2026 literature check

A targeted current web search was made for a weighted-Cayley / h-numerator / bilinear-Kloosterman theorem that might literally attach after 2026-08-30. Two facts mattered:

1. Pascadi's 2026 *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums* is a strong complete-Kloosterman theorem, but its theorem variables/modulus interface does not match the linked varying `(h,r,p)` numerator family here.
2. Dong--Robles--Zeindler, *Bilinear forms with Kloosterman fractions and applications* (arXiv:2601.00292), has a current bibliographic correction explicitly stating that a missing `L^2` factor changes `L^5` to `L^7`, so the argument no longer yields the claimed improved bound. No claimed improved exponent from that preprint is imported into G562.

No literature hit supplied the centered fixed-target theorem required below.

## Inherited equality packet

Use

`Q0=N^(1/2)`, `P=N^beta`, `H=P/Q0`,
`lambda=2 beta-1`, `nu=3/2-2 beta`,
`R=N^lambda`, `G=N^nu`.

At equality:

- `R=H^2`;
- `RG=Q0`;
- `HRG=P`;
- on a compact beta substrip, `H<G` and even `HR=H^3<G` by a fixed power.

The pre-triangle packet is the G550 object

`H^-1 sum_h c_h sum_n eta_n sum_r mu(r) sum_{p prime} Gamma e_n(-Nh inv(rp)) e(Nh/(rpn))`.

The parent target is a genuinely subdiagonal energy of scale

`E_h << Q0 P L^(-2-2eta)`

after every fixed source log is charged.

## Attempt 1 — exploit h inside a fixed prime-modulus character moment

For prime `n~P`, fixed `r`, and giant primes `p_i~G`, inspect

`h1 inv(p1) = h2 inv(p2) mod n`.

The material support permits `|h_i| <= H L^B`. Because `HG L^B < P~n`, cross multiplication is an integer equality:

`h1 p2 = h2 p1`.

Also `p_i > H L^B`. If `p1 != p2`, primality forces one giant prime to divide a nonzero `h_i`, impossible. Therefore

`p1=p2` and `h1=h2`.

This is the new proved Lemma G562.A: **the fixed-r weighted h×giant-prime Cayley second moment is exactly diagonal** (up to smooth support conventions).

This repairs the generic G464 warning in this one coordinate: a giant denominator prime cannot divide the h numerator.

Finite checker:
- exact exponent identities at `beta=9/16,23/40,7/12`;
- exact toy congruence rigidity for `H=5`, primes `11,13,17,19`, modulus `101`.

## Why Attempt 1 does not close the physical packet

Irving's useful strength comes from averaging the modulus `n`, not from fixing `n` and using a complete character moment. The separate fixed-n character/Cauchy architecture was already shown by G452/G550 to be fixed-power supercritical. Therefore the diagonal lemma is a structural/interface improvement, not a restored U1 estimate.

## Attempt 2 — retain h before Irving's Cauchy

Fix `r`, but keep h inside the Cauchy step. Two copies indexed by `(h1,p1),(h2,p2)` lead, after reciprocal recombination, to an incomplete n-sum with

- modulus `c ~ r p1 p2`;
- numerator `A12 = N(h2 p1-h1 p2)` up to sign/exact gcd normalization.

For off-diagonal prime pairs the numerator cannot vanish by the same size/primality argument.

However the binding Fouvry--Shparlinski source term is

`tau(c) tau((A12,c)) log(2c) c^(1/2)`.

Its power term `c^(1/2)` does not improve when `A12` varies. Termwise application therefore gives `H^2` frequency pairs in the square, exactly canceled by the physical `H^-2` normalization. The exact diagonal is smaller but nonbinding.

**Conclusion:** inserting h but then applying F-S/Weil term-by-term gives zero useful h gain. A new theorem must average the numerator family `h2 p1-h1 p2` *before* replacing it by the positive square-root bound.

## Attempt 3 — Poisson in h

Return to `e_q(Nh inv(n))` and Poisson the length-H h-sum. Material duals have

`f=N inv(n)-j q`, `|f| ~ q/H`.

Using `n inv(n)=1+tq`, multiply by n and rewrite as

`q b+n f=N`.

Scales:

- `f~q/H~N/P`;
- `b~N/q~Q0`.

This is exactly the physical pre-Poisson additive equation. Thus h-Poisson is an involution/reassembly. No logarithmic gain arises without a new theorem for the original fixed-target prime/divisor packet.

## Attempt 4 — conductor descent from d=(h,r)

For squarefree `r~R`,

`#{h<=H:(h,r)=1}=H phi(r)/r+O(tau(r))`.

Uniformly `phi(r)/r >> 1/loglog r`, while `H` is a fixed power and `tau(r)=N^o(1)`. Thus the primitive h layer remains an iterated-log fraction of the whole family. Nonprimitive layers can be descended, but no uniform full `1/log N` appears.

**Conclusion:** conductor/gcd decomposition is useful cleanup, not the missing logarithm.

## Attempt 5 — full (h,r,p) multiplicative-character incidence

After exact prime-n reassembly, character orthogonality produces

`h2 r1 p1 = h1 r2 p2 mod n`.

Because `HRG=P~n`, this becomes a bounded-shift equation

`h2 r1 p1-h1 r2 p2 = k n`, `k=O(1)`.

This is a genuinely equality-specific reformulation.

### Zero shift

For `k=0`, the stronger `G>HR` forces `p1=p2`. Then

`h2 r1=h1 r2`.

Writing `h1=d a`, `h2=d b`, `(a,b)=1` gives

`r1=a s`, `r2=b s`.

On squarefree/coprime support,

`mu(r1)mu(r2)=mu(a)mu(b)mu(s)^2`.

Hence the common cofactor's Möbius sign is squared out. Ordinary Mertens on `s` cannot produce the missing log.

### Finite diagnostic

`checker.py` evaluates the simplified ratio kernel

`sum_{a,b<=X,(a,b)=1} mu(a)mu(b)/max(a,b)^2`.

Outputs:

- `X=100`: `0.553480173847`;
- `X=300`: `0.560484845421`;
- `X=1000`: `0.561030758155`.

The stabilization near a nonzero constant is only finite evidence that the ratio signs should not be assumed to give a logarithm. It is **not** used as proof of a limiting value.

**Conclusion:** any joint character theorem should be centered past the proportional zero-shift family and then attack the bounded nonzero shifts while retaining the Gauss/root-number phase.

## Attempt 6 — bilinear / pretentious / zero-density

For fixed n and p, the h×r rectangle has total length

`H R = H^3 = P/G < P`,

so it does not fill the prime conductor. The conductor is filled only jointly with p:

`H R G=P`.

This prevents a generic two-variable fixed-modulus bilinear theorem from being the natural equality mechanism.

For multiplicative characters, the residual length is

`R=P^(lambda/beta+o(1))`, with `lambda/beta in (2/9,2/7)`.

Current modewise short-character or zero-density/pretentious information is not a uniform theorem for the Möbius residual polynomial coupled to the h and prime polynomials plus Gauss phase. Separate character moments are already fixed-power supercritical. Principal/exceptional modes must remain explicit rather than being discarded.

## Sharp successor

The most useful G562 theorem target is not uncentered Parseval. It is a **centered pre-triangle numerator-dispersion / weighted-Cayley theorem**:

1. preserve `mu(r)` before Irving's outer triangle;
2. separate the exact proportional zero-shift `p1=p2, r1=a s, r2=b s` and standard diagonals;
3. gain, on the centered remaining family,

`E_h^cent << Q0 P L^(-2-2eta)`

after all fixed restoration logs;
4. equivalently, gain an extra `L^(-2-2eta)` before Irving's final square root by averaging the h-generated numerator family `N(h2 p1-h1 p2)` nontrivially.

This is distinct from the G561 fixed-r prime-pair line because the new cancellation must use the h-numerator family jointly with the prime pair/residual sign.

## Files created

Only under `outputs/G562`:

- `RESULT.md`;
- `TRACE.md`;
- `checker.py`.

`RESULT.sha256` will be written only after RESULT is frozen and hashed.

No Lean/lake. No push.

## Pre-final verdict

- Equality identity exposes real extra rigidity.
- One exact weighted-Cayley diagonal lemma is proved.
- No current legal theorem converts that lemma into the required subdiagonal restored energy.
- Exact equality whole nucleus remains OPEN.
- Goldbach remains OPEN.

Final freeze/hash/scope/durable-completion evidence is appended below after execution.

## Finalization evidence

Pre-completion validation:

- `checker.py`: PASS. Exact equality exponents and fixed-r `h x p` Cayley rigidity passed; ratio-kernel values are explicitly classified as finite diagnostics only.
- `git diff --no-index --check` was run on `RESULT.md`, `TRACE.md`, and `checker.py`. An initial two-line Markdown hard-break trailing-space finding in RESULT was repaired before freeze; rerun produced no whitespace-error output (exit `1` is the normal no-index "files differ" status).
- `RESULT.md` frozen read-only.
- Frozen `RESULT.md` SHA-256:
  `eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`.
- `RESULT.sha256` written with the same digest.
- Spawn fence before completion: `[]` (no unresolved child-spawn attempts).
- Durable completion succeeded:
  - child task: `goldbach-g562-260831`;
  - durable status: `completed`;
  - legacy state: `COMPLETED`;
  - completion ref: `sha256:eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`.
- Secret scan under `outputs/G562`: clean.
- Final owned directory contains exactly `RESULT.md`, `TRACE.md`, `checker.py`, `RESULT.sha256`.
- `RESULT.md` remains read-only and hash-stable after completion.
