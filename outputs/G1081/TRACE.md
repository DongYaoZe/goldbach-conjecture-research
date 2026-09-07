# G1081 TRACE — all-sector identity local-density four-structure covariance

Date: 2026-09-02 (+08:00)
Durable child: `goldbach-g1081-260901`
Logical session: `s_96bab1432b22a39fd82635e6`

## 0. Protocol / task / evidence fence

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G1081.md`, SHA-256 `6e7d7a5d402a6467d665c478aae0c60fd6e0a0a748811437cfc9bef01c143ce5`;
- `tasks/BATCH_29_G1021_G1084_MANIFEST.md`, SHA-256 `d0f32d32f3aeac92aa1074de474ea00dab7fa87ba5f03ac86bad044cda7d5690`.

The manifest records G1081 as “All-sector identity local-density four-structure covariance.”  G1081 is not STRICT BLIND.  One fixed sufficiently large adversarial even target `N` is retained throughout.  No target averaging.  No Lean/lake.  No push.  Goldbach-workspace writes are restricted to `outputs/G1081`.

Fresh Goal session was bound successfully:

`goldbach-g1081-260901 session=s_96bab1432b22a39fd82635e6`.

## 1. Wave38 dependency status changed during the run

At the first G1081 dependency gate, G1078/G1079/G1080 had no RESULT.  Therefore the G1018 all-sector physical closure could not be treated as independently audited.

On continuation, G1078 had become frozen/read-only/hash-valid:

- G1078 SHA-256 `1bbdb38021c22dc22eb5b509f0be5ba466512b0b560d2dd5fefa16738d50874d`.

G1079 and G1080 still had no RESULT at that gate.

G1078 is a hostile audit.  Its verdict is crucial:

1. G1018’s **local all-sector Ramanujan transform passes** exactly;
2. the claimed aggregate physical `Q^{-1}` off-identity deletion **fails** because of the same two-delta shellwise one-count transfer gap isolated by G1016;
3. on a general independently unfolded outer state, the `x=r_0` term is
   `W(r_0/R)c_{c1}(E1)c_{c2}(E2)`, not `W(r_0/R)phi(c1)phi(c2)`;
4. `phi(c1)phi(c2)` is correct only on the exact physical locus `E1=E2=0` or after exact full two-delta recombination.

Therefore G1081 may rigorously analyze the **on-shell / fully recombined identity operator**, but it may not promote that operator to the sole global M1 survivor without an additional G1078-style two-delta transfer theorem.

## 2. Frozen project inputs used positively

Frozen/read-only/hash-valid results used:

- G736 SHA `c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8` — exact two-delta Heath-Brown expansion and common-quotient transform;
- G956 SHA `278f3864671521caef12f26ee8d0939ac1eacbc1206745c054518d70098b695e` — favorable positive local-density four-structure core;
- G1017 SHA `dc5d86b00a3027ddddb649877597f228b5ff3b067f58557d242b7d8cef1fafef` — local-density divisor resonance, principal `d=1` coefficient one;
- G1018 SHA `dcf11f16183736e70989dece76f124759060ab5781dda4f9a7fc0335ddd2262f` — exact all-sector local Ramanujan transform and on-shell identity coefficient, but its aggregate deletion is used only subject to G1078’s hostile correction;
- G1019 SHA `13758a89e846565f65adafff6e891692e3c360124c07e3df0f309ed6fac2bb86` — generic centered-coefficient no-go and elementary lower bound for `phi(C)/C`;
- G1020 SHA `810d7d6cf67736884a55579c2806b57688dd610f6ab801085e5694204481da34` — semiprime-square deletion and parity-preserving cross-product normal form;
- G1078 SHA `1bbdb38021c22dc22eb5b509f0be5ba466512b0b560d2dd5fefa16738d50874d` — hostile all-sector transfer correction.

No unfinished sibling theorem is used positively.

## 3. Primary source audit: Heath-Brown delta theorem

Primary source cached and read directly:

D. R. Heath-Brown, *A new form of the circle method, and its application to quadratic forms*, J. Reine Angew. Math. 481 (1996), 149–206.

Cached primary PDF:

`outputs/G736/sources/heath_brown_circle.pdf`

SHA-256:

`1183e4e349e80e8e3c7e0a99dc13d4c234ab609c9fcf1b85a00f4da8519d6814`.

Cached extracted text SHA-256:

`9b919e2d452bd3a4cd22de57f5e630cf4a9bf139856dd57ab096a795a732df38`.

Theorem 1 states, for every integer `n` and `Q>1`,

`delta_n = c_Q Q^{-2} sum_{q>=1} sum_{a mod q}^* e_q(an) h(q/Q,n/Q^2)`,

with `c_Q=1+O_N(Q^{-N})` for every fixed `N` and the stated smooth/support properties of `h`.

Current-source audit on 2026-09-02 rechecked the De Gruyter Brill publisher record and Oxford institutional record.  The ordinary 1996 article remains listed under DOI `10.1515/crll.1996.481.149`; no correction, withdrawal, or retraction affecting Theorem 1 was located.

Only Theorem 1 itself is used positively below.

## 4. Exact new lemma: the identity local-density circle operator is one

Set `n=0` in Heath-Brown Theorem 1.  Since `delta_0=1` and `e_q(0)=1`, the primitive numerator sum is `phi(q)`.  Therefore

`1 = c_Q Q^{-2} sum_{q>=1} phi(q) h(q/Q,0)`.

This is an **exact identity** for the full circle expansion, not an asymptotic local-density heuristic.

Apply the identity independently to the two physical delta symbols.  On the exact physical locus `E1=E2=0`,

`1 = c_Q^2 Q^{-4} sum_{c1,c2>=1} phi(c1)phi(c2) h(c1/Q,0)h(c2/Q,0)`.

Define

`rho(c1,c2) = phi(c1)/c1 * phi(c2)/c2`.

Then

`phi(c1)phi(c2) = c1 c2 rho(c1,c2)`

and hence

`boxed: c_Q^2 Q^{-4} sum_{c1,c2} c1 c2 rho(c1,c2) h(c1/Q,0)h(c2/Q,0) = 1`.

Thus the **complete unpartitioned physical identity-circle local-density operator is exactly the identity operator**.

If the physical outer coefficient `F_Y` is kept linear and independent of the circle variables at the exact recombination stage, then state by state

`sum_Y F_Y * [full identity-circle operator] = sum_Y F_Y`.

This does not spend either physical Möbius sign, either centered-semiprime coefficient, one-count, kappa, or root-number sign; the circle operator is evaluated exactly before any positivity.

Important scope qualification: a fixed dyadic/circle-localized cell need not itself equal one.  The exact statement is for the full pair of delta identities after the circle partition is recombined.  If a legal partition of unity in `c1,c2` is inserted, the cell projectors add to one.  Therefore no negative logarithm may be credited merely from seeing `rho(c1,c2)` inside a cell unless one proves a genuine covariance with the physical coefficient or an independently useful cell-support theorem.

Classification: **proved lemma from primary Theorem 1**.

## 5. Two-dimensional Euler-resonance form

Exactly,

`phi(c)/c = sum_{d|c} mu(d)/d`.

Therefore

`rho(c1,c2) = sum_{d1|c1,d2|c2} mu(d1)mu(d2)/(d1 d2)`.

The pair `(d1,d2)=(1,1)` occurs with coefficient exactly `1`.

Hence for any four-structure state coefficient `F_X`,

`sum_X rho(c1_X,c2_X) F_X`

contains the literal unweighted moment

`M_{1,1}=sum_X F_X`

with coefficient one.  If all proper `(d1,d2)` moments are estimated only after triangle inequality, the principal moment survives untouched.  Any use of the divisor Möbius coefficients must therefore remain coherent with `M_{1,1}` until a gain is extracted.  These divisor Möbius coefficients are circle-local-density algebra and are distinct from the two physical Möbius signs; they must not be conflated or reused after positivity.

This is the two-circle counterpart of frozen G1017’s one-density principal resonance.

## 6. New elementary mean theorem: local density is constant order on natural circle populations

Define `rho_1(n)=phi(n)/n`.  The divisor identity gives

`sum_{n<=X} rho_1(n)
 = sum_{d<=X} mu(d)/d * floor(X/d)`

`= X sum_{d<=X} mu(d)/d^2 + O(sum_{d<=X}1/d)`.

Using the absolutely convergent Euler product

`sum_{d>=1} mu(d)/d^2 = 1/zeta(2)`

and the tail bound `X sum_{d>X}d^{-2}=O(1)`, one gets

`boxed: sum_{n<=X} phi(n)/n = X/zeta(2) + O(log X)`.

Therefore

`boxed: (1/X) sum_{X<n<=2X} phi(n)/n = 1/zeta(2) + O(log X/X)`.

For two independent dyadic circle variables,

`boxed: (1/X^2) sum_{X<c1,c2<=2X} rho(c1,c2)
 = 1/zeta(2)^2 + O(log X/X)`.

Thus the all-sector identity local density has a positive constant dyadic mean, about `(6/pi^2)^2`, not a negative logarithm.

A simple positive-proportion corollary follows because `0<=rho_1(n)<=1`.  For any fixed `alpha<1/zeta(2)`, a positive proportion of `n in (X,2X]` satisfy `rho_1(n)>=alpha` for sufficiently large `X`.  Hence a positive proportion of circle pairs have both factors bounded below by fixed constants.  The coefficient support is not logarithmically sparse.

This theorem is source-free except for the standard absolutely convergent Euler product at `s=2`.

## 7. Pointwise and average no-go for a coefficient-only gain

Frozen G1019 proves elementarily

`phi(c)/c >= 1/(2 log_2 c)`.

On polynomial-size M1 circle moduli this is `K^{-o(1)}`.  Thus `rho(c1,c2)` has no fixed `K^{-delta}` pointwise suppression.

The new dyadic mean theorem is stronger in the average direction: on natural circle populations the product density has constant mean.  Consequently one cannot obtain a fixed negative logarithm or fixed `K` power by a positive argument that merely declares the local density to be “small.”

A negative logarithm could still arise from a **genuine covariance** between low-density divisibility states and the physical four-structure coefficient.  But that is precisely a new four-structure theorem; it is not a free property of `phi(c1)/c1 phi(c2)/c2`.

## 8. Interaction with the physical two Möbius and two centered-semiprime structures

On the on-shell identity packet the physical arithmetic coefficient is schematically

`F_X = Omega_X mu(q1_X)mu(q2_X) beta_K^circ(b1_X) conjugate(beta_K^circ(b2_X))`.

The new identity-projector lemma says that after exact **full circle recombination**, the circle local-density layer contributes scalar one.  Therefore no new physical sign is created and no physical sign is spent by evaluating that layer.

The surviving arithmetic problem is not improved by replacing the density with a generic positive majorant.  Frozen G1019 shows that arbitrary centered coefficient classes still contain a scalar witness reproducing the Mertens-hard two-Möbius channel.  The literal prime-product anatomy of the two centered semiprime coefficients must remain present.

## 9. G1020 square deletion and the sharper identity theorem target

Frozen G1020 deletes every term touching an internal repeated semiprime prime `p=t` with a `K^{-1/2+o(1)}` support gain.  Write

`gamma_K = beta_K^{!=} - lambda_K`,

where `beta_K^{!=}` denotes the distinct-prime semiprime coefficient.

The square-deleted centered product is

`gamma_1 conjugate(gamma_2)`

`= beta_1^{!=} conjugate(beta_2^{!=})
 - lambda_1 conjugate(beta_2^{!=})
 - beta_1^{!=} conjugate(lambda_2)
 + lambda_1 conjugate(lambda_2)`.

The last term is the raw two-Möbius scalar channel.  Therefore the zero-, one-, and two-semiprime insertion levels must remain coherent until the gain is extracted.

On the actual--actual level G1020 gives exact cross-products

`x1=q2 b1`, `x2=q1 b2`, `x1-x2=N0 Delta`

and

`mu(x1)mu(x2)=mu(q1)mu(q2)`.

The semiprime insertion is parity preserving; cross-product fusion is not a free extra Möbius sign.

After full physical identity-circle recombination, the sharp identity theorem target is therefore **unweighted**:

`| sum_{physical X} Omega_X mu(q1_X)mu(q2_X)
   gamma_K(b1_X) conjugate(gamma_K(b2_X)) |
 << A R K^(2-delta) N^o(1)`

for some fixed `delta>0`, with all zero/one/two insertion levels and the physical one-count kept coherent before positivity.

No such theorem is proved in G1081.

## 10. Hostile G1078 prevents sole-survivor promotion

G1078 proves that G1018’s local all-sector Ramanujan identity is exact but its physical `Q^{-1}` off-identity deletion is not established.  The transformed outer variables are independently unfolded; at `x=r0` one has `c_{c1}(E1)c_{c2}(E2)` until the two delta equations are restored.  Therefore the identity-projector lemma above may not be inserted shellwise before physical recombination and then used to restore one-count after absolute values.

Consequently G1081 does **not** claim:

- that all nonidentity all-sector physical descendants are already deleted;
- that the identity covariance is already the sole global M1 gate;
- that the full G1018 route is hostile-certified.

The G1081 identity result is exact on the physical locus / after complete two-delta recombination.  To make it the sole all-sector survivor, one first needs the transfer theorem isolated by G1078.

## 11. Weakest sufficient successor package

There are now two logically separate gates.

### T — all-sector two-delta transfer

Prove G1078’s missing unfolded-to-physical transfer for the off-identity Ramanujan remainder, retaining both delta expansions, common one-count, both physical Möbius factors, both true centered semiprime coefficients, and all live kappa/root-number signs until the gain is obtained.  A fixed `K^{-delta_T}` physical saving suffices.

### C — unweighted identity four-structure covariance

After exact recombination and G1020 square deletion, prove for some fixed `delta_C>0`

`| sum Omega_X mu(q1_X)mu(q2_X)
       gamma_K(b1_X) conjugate(gamma_K(b2_X)) |
 << A R K^(2-delta_C) N^o(1)`.

The theorem must couple the zero/one/two insertion levels and may use the parity-preserving cross-product coordinates on the two-insertion level, but may not split the centered product or positive-norm away either physical Möbius factor before the gain.

The local-density factors themselves need not appear in the final theorem: after full identity-circle recombination they are the identity normalization.

## 12. Diagnostics

Created:

- `outputs/G1081/check_g1081.py`;
- `outputs/G1081/check_g1081.txt`.

The checker verifies finite algebra only:

- 5,000 randomized `phi(n)/n = sum_{d|n}mu(d)/d` instances;
- exact summatory rearrangement on several finite ranges;
- dyadic mean convergence checks;
- positive-density diagnostic on `10000<c<=20000` (`phi(c)/c>=0.30` for about 0.9396 of the sample);
- 3,969 centered four-level expansion identities.

It records that the delta-zero projector is an analytic exact consequence of Heath-Brown Theorem 1, not a finite computation.

Output ends `G1081 CHECK PASS`.

## 13. Working verdict before freeze

`EXACT IDENTITY-PROJECTOR OBSTRUCTION + CONSTANT-MEAN LOCAL-DENSITY NO-GO + UNWEIGHTED FOUR-STRUCTURE SUCCESSOR; GLOBAL ALL-SECTOR PROMOTION BLOCKED BY G1078 TRANSFER GAP.`

No fixed log or fixed `K` power is obtained from the identity coefficient.  The coefficient is not an extra source of cancellation; after complete physical circle recombination it reproduces scalar one.  The new result sharpens the final arithmetic target but does not close M1.

M1 remains OPEN.  Binary Goldbach remains OPEN.

## 14. Final freeze / validation record

Authoritative final RESULT freeze:

- `RESULT.md` SHA-256: `4fb8d61506738bb6109bcb5e45f1e74863f17fe4ad44872ec9b305b92bd2a225`;
- `RESULT.md` set read-only before final validation;
- `RESULT.sha256` stores the same digest;
- RESULT structure/caveat markers: PASS;
- checker rerun: `G1081 CHECK PASS`;
- `git diff --check -- outputs/G1081`: clean at pre-freeze gate.

Final classification remains:

`EXACT IDENTITY-PROJECTOR OBSTRUCTION + CONSTANT-MEAN LOCAL-DENSITY NO-GO + UNWEIGHTED PARITY-PRESERVING FOUR-STRUCTURE SUCCESSOR; GLOBAL ALL-SECTOR SOLE-SURVIVOR PROMOTION BLOCKED BY FROZEN G1078 TWO-DELTA TRANSFER GAP.`

Frozen hostile G1078 is incorporated explicitly. G1079/G1080 were still unavailable at the final mathematical gate and are not used. No Lean/lake. No push/reset/rebase/clean. M1 remains OPEN. Goldbach remains OPEN.
