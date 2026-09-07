# G947 TRACE

Date: 2026-09-01
Task: `G947`
Durable session: `s_3a7a2be6f2b03bf380f8edc1`

## 0. Protocol constraints

- Fixed adversarial Goldbach target throughout; no target averaging used positively.
- Read `tasks/G947.md` and `00_RESEARCH_PROTOCOL.md` before the substantive derivation.
- Preserved the G672 sign chronology: the two `mu(d)` copies are spent as `mu(d)^2=1`; only the single `mu(e)` is used as the assignment Walsh sign.
- No sign is invoked after a positive norm has erased it.
- No Lean/lake. No push.
- Writes confined to `outputs/G947`.
- No external theorem is used positively in the new G947 lemmas.

## 1. Frozen dependency gate

Hash/read-only validated positive inputs:

- G609: `40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364`;
- G612: `6049aa6a830d87530ac4720eca6be03f324771c9c8b4d54915c196f9fca0aafe`;
- G619: `3d4ac2fff7a1a21e1fdbac6501ee77a0703079526ca140e4e468207510d5ac67`;
- G672: `60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966`;
- G729: `61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370`;
- G834: `48ab1c7801a7caa15163e9402d5e3c1a96621b7551fb22ac5c8e11459eff251b`;
- G885: `6dc6e32c27c72abc02fa7e762165662afc12f8b802ef39ddef6a3dfcc161b449`.

Protocol hash: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
Task hash: `db24aaa42b8e872f736422587b679c3f06790b5c1d19dd0a9e02240a07d47112`.

No unfinished sibling was used positively.

## 2. Starting point from G885

For fixed squarefree `q=de`, G885 defines the complete physical assignment contribution `A_q(S)` before the outer `mu(e)` sign and proves

`H_q = sum_S (-1)^|S| A_q(S)`.

This is the top Walsh coefficient, equivalently the full mixed finite difference.

G885 left open whether the actual assignment dependence is sufficiently covariant to make this coefficient small.

## 3. Exact prime-transfer map

Starting from the G612/G619/G672 descent

`E=d E1`, `k=e k2`, `n=q n2`, `c=q c2`, `q=de`,

with reduced equation

`k2 E1 + a n2 = c2`,

I toggled one prime `p|q` between the two assignment sides.

If `p|d`, define

`d'=d/p`, `e'=ep`, `E'=E/p`, `k'=pk`.

If `p|e`, use the inverse

`d'=pd`, `e'=e/p`, `E'=pE`, `k'=k/p`.

Direct algebra shows:

- `k'E'=kE`;
- `k'E'+an=c`;
- `d'e'=q`;
- `E'/d'=E1`;
- `k'/e'=k2`;
- `n2,c2` unchanged.

The ratio changes by `p^2` in the `d -> e` direction.

A finite checker independently verified the map over 19,834 populated tuples and 7,032 prime toggles.

## 4. First attempted route: smooth assignment covariance

The first hope was that, because the reduced core is unchanged, different assignments might be close enough for a finite-difference/smoothness estimate.

This fails at the physical ratio scale. Moving one prime changes

`z=log(k/E)` to `z+2 log p`.

This is not a small increment in the physical factor/ratio partition. A hard cell need not be invariant under the toggle. Therefore taking the top Walsh derivative after restricting to one hard cell can create an artificial full-sized boundary term.

Conclusion: the full assignment orbit must be restored before any covariance argument, or unmatched assignments must remain as explicit boundary terms.

## 5. Exact primitive-projector Walsh factorization

The G672 assignment-dependent logarithm/Mellin coefficient is

`log(e k2) (e/d)^(i tau)`.

For fixed reduced core and `q`, put

`Z_q(tau)=prod_{p|q}(1-p^(2 i tau))`.

Then direct divisor expansion gives

`sum_{e|q} mu(e) log(e k2) (e/d)^(i tau)`

`= q^(-i tau) [ log(k2) Z_q(tau) + Z_q'(tau)/(2i) ]`.

Equivalent expanded form:

`q^(-i tau)[log(k2) prod_p(1-x_p) - sum_p log(p) x_p prod_{r!=p}(1-x_r)]`

with `x_p=p^(2i tau)`.

The checker verified this exact algebra after replacing `x_p` and `log p` by rational formal test values.

## 6. Center behavior

At `tau=0`:

- `omega(q)>=2`: exact zero;
- `q=p` prime: exact value `-log p`.

Hence the higher-dimensional cube really has additional central vanishing, but the prime cube does not.

Near zero, each factor obeys

`|1-p^(2i tau)| <= 2 min(1, |tau| log p)`,

so the `omega(q)=r` coefficient has at least `r-1` small-frequency powers. This is a useful positive lemma for `r>=2`, not a complete H4 estimate.

## 7. Why the requested average theorem fails structurally

The requested statement sought small top-Walsh coefficient on average over internal H4 states.

The `q=p` layer blocks any deduction from Walsh geometry alone:

- the assignment cube has only two points;
- the top Walsh coefficient is just a first difference;
- the exact primitive-projector first difference already leaves `-log p` at the center in the perfectly covariant comparison model;
- reciprocal state restoration has weight `1/p`, which can be constant-sized (`p=2`);
- no frozen theorem gives smallness for the physical prime-transfer commutator after the reflection/root-lattice data are restored.

This is not a lower bound on the true H4 sum. Actual Liouville/Mobius/kappa/root-number arithmetic may cancel. The conclusion is only that the desired saving cannot be proved from assignment dimension, smooth localizers, or target-divisor averaging alone.

## 8. Sharpened theorem target

The correct first gate is the physical prime-transfer commutator.

For matched states, compare the complete physical scalar at `omega` and `T_p omega`; keep all fixed-master reflection arithmetic, physical localizers, one-count, kappa/root-number signs and support selectors. Add an explicit unmatched boundary contribution for transferred states leaving the hard cell.

Required estimate:

`sum_{p|c} sum_{omega matched} (A_omega-A_{T_p omega}) + boundary = natural_scale * O(L^{-delta})`.

Only after this prime layer is controlled can the exact higher-order phase vanishing for `omega(q)>=2` be profitably exploited.

This target is strictly sharper than the generic G885 phrase “top-Walsh covariance theorem”.

## 9. Diagnostics

Created `CHECKER.py` using only the Python standard library.

Final output:

```text
PASS exact top-Walsh factorization and tau=0 vanishing order
PASS prime-transfer involution cases=19834 toggles=7032
G947_CHECKER=PASS
```

Finite tests are diagnostic only.

## 10. Final mathematical status before freeze

New proved lemmas:

- exact prime-transfer involution on the target-gcd assignment orbit;
- exact preservation of the reduced H4 core;
- exact ratio shift by `2 log p`;
- exact Walsh-Fourier factorization of the logarithm/Mellin assignment coefficient;
- exact central vanishing for `omega(q)>=2`;
- exact prime obstruction `-log p` for `q=p`.

Open:

- fixed-log cancellation for the actual prime-transfer H4 commutator;
- material-frequency higher-q remainder;
- whole H4;
- binary Goldbach.

Goldbach remains OPEN.

## 11. Pre-freeze validation

- `CHECKER.py`: PASS.
- scoped `git status --porcelain=v1 -- outputs/G947`: only the owned untracked directory.
- `git diff --check -- outputs/G947`: clean.
- explicit trailing-whitespace scan over owned files: clean after removing four Markdown hard-break spaces.
- Local Shell MCP secret scan over `outputs/G947/*`: no findings.
- no Lean/lake; no push.

The result is ready for freeze/hash and durable child completion.

## 12. Durable completion receipt

The durable child registry accepted completion after RESULT freeze:

- child task id: `goldbach-g947-260901`;
- durable task status: `completed`;
- legacy task state: `COMPLETED`;
- completion reference: `sha256:d8fd2d669c142441a0fe7781342d75150599a6f487b8a641598976d902235f27`.

This receipt is appended to TRACE only. The frozen `RESULT.md` and its SHA-256 are unchanged.
