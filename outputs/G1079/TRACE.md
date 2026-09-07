# G1079 TRACE

Date: 2026-09-02
Task: G1079 — Strict-blind all-sector Ramanujan M1 reconstruction
Logical session: s_9da2473541296f76eeb94720
Intended LWS child id: goldbach-g1079-260902

## Strict-blind fence
Before PROVISIONAL I read only the explicit whitelist: `00_RESEARCH_PROTOCOL.md`, `outputs/G736/RESULT.md`, `outputs/G710/RESULT.md`, `outputs/G678/RESULT.md`, plus the cached Heath-Brown circle-method primary source under `outputs/G736/sources/`. I did NOT read G1018/G1020, Route432/433, sibling finals, or perform broad repository content search.

Operational note: the first official LWS `child-bind-session goldbach-g1079-260902` attempt returned `unknown child dispatch`; the logical session itself is active. I will repair/register the durable child only through official LWS commands, without registry mutation.

## Whitelist provenance
- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G1079.md`: `fd900876ebf5251f2078d3a828e36aff75dd75b386a753e3406be01777a4b107`
- `outputs/G736/RESULT.md`: `c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8`
- `outputs/G710/RESULT.md`: `9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b`
- `outputs/G678/RESULT.md`: `54976b7e58c124baf65da0c4bb326d084aebfbeec4d75a7fb3c2040ea1157022`
- Heath-Brown primary PDF: `1183e4e349e80e8e3c7e0a99dc13d4c234ab609c9fcf1b85a00f4da8519d6814`
- cached text extraction: `9b919e2d452bd3a4cd22de57f5e630cf4a9bf139856dd57ab096a795a732df38`

Primary-source audit: Heath-Brown Theorem 1 (cached text lines 99--123) states the exact one-dimensional delta expansion with primitive numerator sum, `c_Q=1+O_N(Q^{-N})`, smooth `h(x,y)`, and `h(x,y) << x^{-1}`. G1079 uses this only as the exact one-circle identity; the two-circle formula is the product of two copies.

## Exact pre-determinant coordinates
Retain the G710/G736 physical equations

`E_i(r)=X_i-q_i r`, with `X_i=a_0 b_i-N_0`, i=1,2,

one common physical quotient r, and before positivity the exterior `mu(q_1)mu(q_2)` and both true centered semiprime coefficients.

For circle moduli `c_1,c_2`, primitive numerators `h_i (mod c_i)^*`, and smooth common-r weight W, put

`theta = h_1 q_1/c_1 - h_2 q_2/c_2`.

Poisson is exactly

`sum_r W(r/R)e(-r theta) = R sum_m W_hat(R(m+theta))`.

## NEW exact all-sector lcm resonance
No favorable coprimality is needed. Put

`d=(c_1,c_2)`, `L=lcm(c_1,c_2)=c_1 c_2/d`,

and

`nu_d = h_1 q_1(c_2/d) - h_2 q_2(c_1/d) + m L`.

Then identically

`m+theta = nu_d/L`.

Thus every material Poisson mode obeys

`|nu_d| << (L/R)(log N)^B`

for the same derivative budget used in G736. The common circle gcd reduces the raw product-denominator resonance width by the exact factor d. This statement is valid in every gcd sector; it does not invert q_i or the opposite circle modulus.

Classification: NEW `proved_lemma` (elementary algebra + Poisson decay inherited from the exact smooth transform).

## NEW exact all-sector Ramanujan reconstruction
For fixed c_1,c_2, do NOT solve the numerator congruences separately. Sum all primitive numerators after inverse Poisson reconstruction. Since

`sum_{h (mod c)}^* e_c(h n)=c_c(n)`,

one has the exact identity

`sum_{h_1^*,h_2^*} e_{c_1}(h_1 X_1)e_{c_2}(-h_2 X_2)
   R sum_m W_hat(R(m+theta))
 = sum_r W(r/R)c_{c_1}(E_1(r))c_{c_2}(E_2(r)).`

This is the arbitrary-sector two-circle transform in a form with no coprimality loss and no missing boundary/gcd sectors. It preserves the common physical one-count r exactly.

Classification: NEW `proved_lemma`; exact finite Fourier identity plus Poisson.

## Ramanujan descendant expansion
Use the exact divisor formula

`c_c(n)=sum_{d|c} d mu(c/d) 1_{d|n}`.

Therefore the fixed `(c_1,c_2)` reconstructed kernel equals

`sum_{d_1|c_1,d_2|c_2} d_1 d_2 mu(c_1/d_1)mu(c_2/d_2)
  1_{d_1|E_1(r)}1_{d_2|E_2(r)}`

inside the physical r-sum.

Call `(d_1,d_2)=(1,1)` the identity divisor descendant. Every other pair is a nonidentity Ramanujan descendant.

## PROVISIONAL — established independently before reading forbidden comparison files
**PROVISIONAL VERDICT:** the arbitrary-sector transform is exact, but the proposed strategy “all nonidentity descendants are fixed-power small after legal physical restoration” is false as a general inference.

Reason: on the exact physical support `E_1(r)=E_2(r)=0`, every divisor selector is 1. Hence

`c_{c_i}(0)=sum_{d|c_i} d mu(c_i/d)=phi(c_i)`

and the complete descendant family reconstructs `phi(c_1)phi(c_2)`. The identity divisor descendant contributes only `mu(c_1)mu(c_2)`, while the nonidentity descendants jointly contribute

`phi(c_1)phi(c_2)-mu(c_1)mu(c_2)`.

For generic large circle moduli this is the dominant part, not a fixed-power error. In particular legal restoration does not leave oscillatory congruence conditions: the physical equations force every `d_i|E_i` selector to be true.

There is a second exact aggregate obstruction at the circle-modulus level. In Heath-Brown's one-circle identity at `n=0`, the c=1 term is only `O(Q^{-1})` by `h(Q^{-1},0)<<Q`, while the full sum is exactly 1. Therefore the aggregate of nonidentity circle moduli `c>=2` is `1+O(Q^{-1})`; they carry main mass. For the product two-circle identity, the sole `(c_1,c_2)=(1,1)` circle sector is `O(Q^{-2})`, so its complement reconstructs `1+O(Q^{-1})` on double physical support.

Thus one cannot delete all nonidentity circle/Ramanujan descendants by absolute or post-restoration fixed-power estimates. Any successful use of the all-sector transform must retain cancellation/recombination ACROSS descendants before the exact physical deltas are reimposed, or isolate a narrower genuinely oscillatory off-shell subfamily.

This PROVISIONAL was recorded before reading G1018/G1020 or Route432/433. The strict-blind embargo is now released for adversarial comparison only; later comparison sources will be explicitly labeled as post-PROVISIONAL.

## Post-PROVISIONAL comparison and terminology correction
After the strict-blind PROVISIONAL was durably written, I read frozen G1018/G1020, Route432/433, hostile G1016, and completed hostile G1078.

The blind provisional used the phrase “identity divisor descendant” for `(d_1,d_2)=(1,1)` in the elementary divisor expansion of the Ramanujan sums. G1018 uses **identity descendant/orbit** for a different object: the physical trace point `x=r_0`. This distinction matters. My observation that the divisor pieces jointly reconstruct `phi(c_1)phi(c_2)` is correct algebra, but it does NOT refute G1018's claim that the geometric `x != r_0` descendants might be small. From here onward “identity” means the G1018 physical trace point `x=r_0` unless explicitly prefixed “divisor”.

Post-PROVISIONAL hashes/status:
- frozen G1018 RESULT: `dcf11f16183736e70989dece76f124759060ab5781dda4f9a7fc0335ddd2262f`;
- frozen G1020 RESULT: `810d7d6cf67736884a55579c2806b57688dd610f6ab801085e5694204481da34`;
- frozen hostile G1016 RESULT: `89455220c28f216b87849f4989eb9f89be303fac41f4b4f117ffdd3ace7181fa`;
- frozen hostile G1078 RESULT: `1bbdb38021c22dc22eb5b509f0be5ba466512b0b560d2dd5fefa16738d50874d`;
- Route432: `d77990de79585ef9ec291ecf9710009803c02f4056aa83513cdca7f5cd46147a`;
- Route433: `1cafbec8ebfed389930d784aa7e5a3082505848018ebfb24d2eb980bb8b0d910`.

G1078 independently confirms the exact all-sector transform and the fixed-physical-state gcd estimate, but rejects G1018's literal promotion: G1018 first transforms an independently unfolded G736 state and then specializes `X_i=q_i r_0`; after positivity it quotes the physical one-count. G1016 already proves that no such unfolded shellwise positive transfer envelope is inherited. This hostile objection is valid against the literal G1018 chronology.

## NEW repair: physical-first redundant two-delta reconstruction
There is, however, a legal reordering which avoids the hostile transfer gap and proves the task's requested “after legal physical restoration” statement.

Fix one **already physical** M1 outer state `omega`. It contains the true common quotient `r_0` and satisfies

`X_i=q_i r_0`, i=1,2.

Let `V` be its compact common-quotient localizer. Insert the exact redundant identity

`V(r_0/R) = sum_{x in Z} V(x/R) delta(X_1-q_1 x) delta(X_2-q_2 x)`.

This does not unfold the physical `b_i,q_i` state: only a dummy integer x is introduced. Since `q_i !=0`, the product of deltas selects exactly `x=r_0`.

Now expand both deltas by Heath-Brown Theorem 1 with circle parameter `mathcal Q ~ Q`:

`delta(n)=c_mathcalQ mathcalQ^{-2} sum_{c>=1} h(c/mathcalQ,n/mathcalQ^2)c_c(n)`.

Here the Ramanujan sum already includes the primitive numerator sum. No physical sign is used.

For `x != r_0`, put `t=r_0-x !=0`; then `n_i=q_i t !=0`. The primary-source bound `|h(u,y)| << u^{-1}` gives

`|h(c/mathcalQ,n_i/mathcalQ^2)c_c(n_i)|
 <= const * (mathcalQ/c)(c,n_i)`.

The exact divisor identity `(c,M)=sum_{d|(c,M)} phi(d)` yields, for any polynomial/subpower-supported circle cutoff `Cmax`,

`sum_{c<=Cmax} (c,M)/c
 <= sum_{d|M} phi(d)/d * H_{Cmax/d}
 <= tau(|M|)(1+log Cmax)`.

For maintained M1, `|q_i t|<=N^{O(1)}` and the Heath-Brown support restricts `c<=Q N^{o(1)}`, so this is `N^{o(1)}` uniformly. Therefore each one-circle absolute sum is

`<< mathcalQ N^{o(1)}`.

Multiplying the two circle sums and the two delta normalizations `mathcalQ^{-4}` gives, for each nonzero t,

`<< mathcalQ^{-2}N^{o(1)}`.

There are `O(R N^{o(1)})` material x/t values on fixed-complexity compact cells. Hence for **each already physical outer state**

`|R_off(omega)| << R mathcalQ^{-2} N^{o(1)} = Q^{-1+o(1)}`

because `mathcalQ~Q` and `R=Q K^{-o(1)}`.

This is an absolute per-physical-state theorem, not a ratio against an unfolded `Q^4` shell. Only now discard the still-live physical signs and use the genuine physical envelope inherited from G678: the maintained physical M1 state mass is `ARK^2N^{o(1)}` (AR outer states, K^2 row pairs, true centered semiprime one-count `N^{o(1)}` pointwise). Thus

`M_off << ARK^2 Q^{-1+o(1)}`.

Since `K=N^{kappa+o(1)}` with compact strict-M1 `kappa<1/12`, `Q^{-1}` is stronger than a fixed negative K power; at the endpoint conversion it is `K^{-6+o(1)}` and is even stronger for smaller kappa.

**Classification:** NEW `proved component deletion`, conditional only on the frozen physical M1 envelope and the directly audited Heath-Brown exact delta theorem/bound. It avoids G1016 because physical restoration occurs BEFORE the descendant split and before positivity. We do not claim that G1018's original unfolded subpiece was already small.

## Exact complete-sum sanity check
For the complete, unpartitioned Heath-Brown expansion the conclusion is even stronger algebraically: for each physical state and every `x != r_0`, the complete one-circle sum equals `delta(q_i(r_0-x))=0`, while at x=r0 it equals 1. Thus the full offidentity sum cancels exactly. The `Q^{-1+o(1)}` estimate is needed only to control dyadic/fixed-complexity circle pieces absolutely without relying on cancellation across all circle cells.

## Consequence for the maintained frontier
- G1018/G1078 all-sector Ramanujan transform: PROMOTE as exact.
- G1078 rejection of G1018's literal unfolded-to-physical promotion: ACCEPT.
- G1079 supplies an alternate legal physical-first transfer, proving the geometric x!=r0 all-sector descendants fixed-power small after physical restoration.
- Non-favorable circle sectors themselves are not small: their x=r0 identity survives with positive product local density `(phi(c_1)/c_1)(phi(c_2)/c_2)` on normalized circle cells.
- The restoration gate is therefore closed only in this repaired chronology. The surviving identity/local-density two-Mobius/two-centered-semiprime covariance is still open (and G1020 later sharpens its internal centering structure).
- M1 remains OPEN. Binary Goldbach remains OPEN.

## External-source correction audit
Direct primary source used positively: D. R. Heath-Brown, *A New Form of the Circle Method, and its Application to Quadratic Forms*, J. reine angew. Math. 481 (1996), 149--206, Theorem 1; cached PDF/text hashes are recorded above. A fresh 2026-09-02 web check found the paper still listed in the Oxford University Research Archive and bibliographic databases under DOI `10.1515/crll.1996.481.149`; a targeted search for erratum/correction/withdrawal did not surface one. This is recorded as a search audit, not as a mathematical theorem about nonexistence of corrections.

## Durable child correction
The registered child uses date suffix `260901`, not the initially guessed `260902`. Official bind succeeded:
`goldbach-g1079-260901 session=s_9da2473541296f76eeb94720`.
No registry mutation was performed.

## Final pre-seal verification
- `RESULT.md` written self-contained with the physical-first repair and explicit distinction between Ramanujan divisor descendants and geometric `x != r_0` descendants.
- Fresh 2026-09-02 current-source audit: Oxford University Research Archive and the current De Gruyter/Brill article page both still list Heath-Brown's 1996 paper under DOI `10.1515/crll.1996.481.149`; a targeted erratum/correction/withdrawal search surfaced no contrary record. This is a search audit only.
- `python outputs/G1079/CHECKER.py`: PASS on all six diagnostic families.
- `python -m py_compile outputs/G1079/CHECKER.py`: PASS; generated `__pycache__` removed afterward because it is not a research artifact.
- `git diff --check -- outputs/G1079`: clean, but the directory is untracked, so this is not treated as sufficient by itself.
- `git status --short -- outputs/G1079`: only `?? outputs/G1079/`.
- Local secret scan over `outputs/G1079/**`: zero findings.
- Direct untracked-file UTF-8/control-character/trailing-whitespace check is run immediately after this trace append and recorded below if successful.
- Direct untracked-file text validation: PASS after removing harmless Markdown trailing spaces from RESULT; UTF-8 decoding/control-character/trailing-whitespace checks clean on RESULT.md, TRACE.md and CHECKER.py.

## Final seal / durable completion
- Final frozen `RESULT.md` SHA-256: `0389541c8600af0ad85b36e43c06f1b83b17f0033c391051a4e8b374cd6926ef`.
- `outputs/G1079/RESULT.sha256` contains the same digest.
- `RESULT.md` is read-only and was rehashed unchanged after freeze.
- Final checker remained `G1079_CHECKER=PASS`.
- Direct untracked-file text validation passed after harmless Markdown trailing spaces were removed before sealing.
- Scoped status remained only `?? outputs/G1079/`; no G1079 write occurred outside the owned directory.
- Secret scan returned zero findings before sealing; one final post-sidecar scan follows.
- Correct registered durable child is `goldbach-g1079-260901` (not the initially guessed `260902`).
- Official LWS completion succeeded with completion ref `sha256:0389541c8600af0ad85b36e43c06f1b83b17f0033c391051a4e8b374cd6926ef`, returning durable status `completed`, legacy state `COMPLETED`, generation `0`, protocol revision `1`.
- RESULT is not modified after its final freeze.
