# G1008 TRACE — physical q-Hilbert baseline calibration

Date: 2026-09-01  
Durable child: `goldbach-g1008-260901`  
Logical session: `s_42898b00455b250ac46b8dc8`

## T00 — assignment and durable setup

Read `tasks/G1008.md` and `00_RESEARCH_PROTOCOL.md`. Started a new durable Goal session and bound it with

`python -m lws child-bind-session goldbach-g1008-260901 --session-id s_42898b00455b250ac46b8dc8`.

Fences retained:

- one fixed adversarial sufficiently large even target `N`;
- no target averaging;
- preserve physical one-count and sign chronology;
- no reuse of Möbius/kappa/root-number signs after positivity;
- no Lean/lake;
- no push;
- writes only under `outputs/G1008`.

## T01 — calibration ancestry

Read frozen/hash-valid G837 and its TRACE, then Route423, Route391, G743, G748, G749 and G949. Also read G649 for the physical shift equation/raw ledger and G717 for the repaired positive character/cusp mass.

The exact calibration gap inherited from G949 is

`E_Q <= P^o M_Q D_Q`,

but the desired physical factor would require the separate theorem

`M_Q D_Q <= P^6/Q`.

G949 proves only that G837 removes a blind positive q-Cauchy factor relative to the same diagonal input mass. It does not identify that input mass with `P^6/Q`.

G887 was read for structural chronology only. Its old absolute-Q interpretation is explicitly superseded by frozen G949 and was not used positively.

No unfinished sibling RESULT was used as certified evidence. Tasks G1007/G1009/G1010 were read only to understand batch separation.

## T02 — primary DFI check

Read local primary TeX

`outputs/G616/sources/assing_blomer_li_2005.13915.tex`.

Located Lemma `lem4`, which prints

`delta_{n=0} = sum_{c << T^(1/2)} c^-1 sum_{a mod c}^* e(an/c) Delta_c(n)`

and the support/derivative bound `Delta_t^(j)(n) <<_j T^-1/2 |n|^-j` for `|n|<<T`.

For I30, `T~P` and `n=F=s_+c_+-s_-c_--d`.

Current web status check on 2026-09-01 found the arXiv record 2005.13915 and the published Advances in Mathematics 393 (2021), Paper 108076 / DOI 10.1016/j.aim.2021.108076. Exact-title correction/erratum search found no correction or withdrawal for the article. The source's own note about a correction in an earlier Drappeau/DI estimate is unrelated to the DFI lemma used here.

## T03 — exact q/r Parseval lemma

Derived directly

`sum_{d mod q}|R_q(d;psi)|^2 = phi(q)/q`

for every Dirichlet character on the unit group, by expanding the square and using additive orthogonality in d.

Therefore one-channel d mean-square is `phi(q)/q^2=q^-1+o(1)`.

Then used `phi(n)/n=sum_{h|n}mu(h)/h` to derive the dyadic aggregate

`sum_{q~Q} phi(q)/q^2 = log(2)/zeta(2)+o(1)`.

Thus a complete dyadic q family has constant-scale positive q/r Fourier energy. This is the exact aggregate version of the G837 sharpness warning: coherent q can remove a blind `Q` tax, but the natural Bessel norm is constant, not `Q^-1`.

## T04 — one-count / defect replication lemma

Tracked the exact physical constraint

`F=s_+c_+-s_-c_--d=0`.

For fixed physical levels `a=s_+c_+`, `b=s_-c_-`, the physical object has exactly one d, namely `d=a-b`.

After the DFI identity is opened before a positive diagonal norm, `a,b,d` are ambient independent coordinates and `F=a-b-d` runs through an interval of length `P` as d runs through its physical range. The map d -> F is a translation.

The primary pointwise bound gives `|Delta_q(F)|^2 << P^-1`, hence only

`sum_{|F|<<P}|Delta_q(F)|^2 << 1`.

Thus the DFI `P^-1` square pays for the `P` defect layers introduced by opening the exact one-count. It cannot then be credited a second time as though only `F=0` remained.

This identified the missing baseline theorem as a restriction theorem from the opened defect square function back toward the physical one-count hypersurface.

## T05 — conclusion and theorem target

Combined the two neutral ledgers:

- DFI defect frame: `P` layers times `P^-1` pointwise square = constant;
- q/r frame: `Q` channels times `Q^-1` one-channel d mean square = constant.

Therefore the existing positive ingredients contain no automatic fixed `Q^-1` physical gain.

Precise classification:

- refuted: the implication “G837 + standard DFI + hostile P^6 => M_Q D_Q <= P^6/Q”;
- open: the actual structured I30 payload could obey `M_Q D_Q^I30 <= P^6/Q` by a new covariance theorem;
- minimal successor: a DFI defect-direction restriction theorem, equivalently an effective squared-mass defect support `P/Q` rather than `P`, or a different transform that keeps the exact one-count through positivity.

At top `Q=P^1/2`, this would supply the desired physical `P^-1/2` factor.

## T06 — finite diagnostic

Created `outputs/G1008/CHECKER.py` only. It verifies:

1. principal-character exact R_q Parseval for q<80;
2. constant-scale dyadic q-family R mean-square on representative blocks;
3. toy defect ledger `P * P^-1 = 1`;
4. `P/Q` effective defect layers would give `Q^-1`;
5. q-channel exponent neutrality.

Run output:

```text
PASS exact principal R_q Parseval: sum_d |R_q|^2 = phi(q)/q
PASS dyadic q-family mean-square R budget is constant-scale, not Q^-1
PASS defect ledger: P layers x P^-1 = 1; P/Q effective layers would give Q^-1
PASS exponent ledger: q-count P^alpha and R mean square P^-alpha cancel
G1008 CHECKER PASS
```

Finite checks are diagnostic only.

## T07 — drafting and completion

Wrote self-contained `RESULT.md` and this `TRACE.md` under `outputs/G1008`. The final completion stage runs the checker again, scope/trailing-whitespace checks, secret scan, SHA-256 freeze of RESULT, and durable child completion. Goldbach remains OPEN.


## T08 — final protocol completion

Final validation after drafting:

- dependency-free checker rerun: PASS;
- scope listing contains only `CHECKER.py`, `CHECKER.txt`, `RESULT.md`, `RESULT.sha256`, `TRACE.md` under `outputs/G1008`;
- trailing-whitespace check: PASS;
- secret scan on `outputs/G1008/**/*`: no findings;
- all cited frozen/project hashes rechecked, including the actual task-file SHA-256;
- final frozen `RESULT.md` SHA-256:

`f271ae18cd0928ec260b183caea1485100677542ba6c7ea9cb8ff39501a66875`.

`RESULT.sha256` records this value and `RESULT.md` is read-only. A final post-TRACE scope/secret/hash verification is performed immediately before durable completion. No push was performed.
