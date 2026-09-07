# G935 TRACE — additive-energy attack on M2 semiprime residue variance

Date: 2026-09-01 (+08:00)
Logical session: `s_f05364e2d99e004e491b2ede`

## 0. Task and protocol read

Read:

- `tasks/G935.md`, prompt SHA recorded in the Wave27 manifest as `630105089c0d0c4cfe4cf396c405012a9f71fe317c033841ebf9b41c1e86e9ca`;
- `00_RESEARCH_PROTOCOL.md`.

Hard fences applied:

- one fixed adversarial sufficiently large even `N`;
- no target averaging used positively;
- preserve one-count and physical sign chronology;
- no Lean/lake;
- no push;
- writes confined to `outputs/G935`;
- no Goldbach claim without a complete independently audited proof.

## 1. Context search

Searched the workspace for

- `M2 semiprime`,
- `F_d(r)`,
- `semiprime residue variance`,
- `centered variance`.

The controlling chain found was G828 -> G871/G878. Other related outputs were read only for orientation.

Verified frozen dependencies directly by SHA-256 and read-only flag:

- G828: `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9`, frozen;
- G871: `ae8f22996dfd319eecba0112e9af8375a708650240287583456b1856e283025b`, frozen;
- G878: `4e578f8c328948d680f18ee08266aef2ab5ae68c5f1651456721a4b5070704f1`, frozen.

G925 was also inspected, but direct validation showed that at this checkpoint its RESULT was not read-only and no `RESULT.sha256` existed. Therefore G925 was demoted to provisional consistency evidence and not used positively.

No G927/G932/G933/G934 finalized RESULT was available at the attempted read path, so none is used.

## 2. Frozen exact target

From frozen G828/G871/G878, for a hard squarefree level `d`,

`G_d = (Z/dZ)^x`, `q=phi(d)`, and

`F_d(r)=sum_{p1 p2 = r mod d} b1(p1)b2(p2)`.

The centered variance is

`V_d = sum_r^* |F_d(r)-T_d/q|^2`

and multiplicative Plancherel gives

`V_d = q^{-1} sum_{chi != chi0} |P1(chi)P2(chi)|^2`,

where `Pi(chi)=sum_p bi(p)chi(p)`.

This is already a positive post-sign object. The fixed target `N` and the physical Mobius/kappa/root-number signs are no longer live variables in this norm. No later argument is allowed to recover them.

## 3. Exact additive-energy coordinate

Defined residue functions

`fi(r)=sum_{p=r mod d} bi(p)`.

Then exact multiplication in `G_d` gives

`F_d = f1 * f2`.

Therefore

`V_d = ||f1*f2||_2^2 - |T1T2|^2/q`.

This is the centered multiplicative energy of the two short-prime packets.

Fourier transform gives

`hat(F)(chi)=P1(chi)P2(chi)`.

No external theorem is needed.

## 4. Normalization

Set

`Bi = ||fi||_2^2`.

On strict hard cells, `P<d`, so distinct physical primes cannot collide mod `d`, hence

`Bi=sum_p |bi(p)|^2`.

Set

`Xi(chi)=|Pi(chi)|^2/Bi`.

Then exact second-moment orthogonality yields

`q^{-1} sum_{chi != chi0} Xi(chi) = 1 - |Ti|^2/(q Bi)`.

For ordinary bounded prime localizers the principal correction is

`|Ti|^2/(qBi) << P/(d log P) L^{O(1)} = o(1)`.

The target becomes exactly

`V_d/(B1B2)=q^{-1} sum_{chi != chi0} X1(chi) X2(chi)`.

This was the key conceptual normalization.

## 5. First attempted route: marginal large spectrum

For `t>=1`, defined

`Si(t)={chi != chi0: Xi(chi)>=t}`.

Parseval + Markov gives only

`|Si(t)| <= q/t`.

Intersecting two independent bounds gives

`|S1(t) cap S2(u)| <= q min(1/t,1/u)`.

Dyadic box contribution is then at most

`t u min(1/t,1/u)=min(t,u)`,

which is not summable to a uniform/polylogarithmic bound as the threshold grows.

Conclusion: **separate large-spectrum control is structurally insufficient**.

This is an exact no-go for that proof architecture, not for all additive combinatorics.

## 6. Joint spectrum target

Observed that the natural missing estimate is

`|S1(t) cap S2(u)| << q L^C/(tu)`.

Proof of sufficiency:

- split each `Xi` into `<1` plus dyadic levels `[2^j,2^{j+1})`;
- low regions are controlled by the first moments;
- each high-high box contributes at most `O(L^C)` under the joint-tail estimate;
- only logarithmically many boxes occur because
  `Xi <= (sum |bi|)^2/Bi`.

Therefore the joint-tail estimate implies

`V_d << B1B2 L^{C+O(1)}`.

Proof of converse:

If `V_d <= C_*B1B2`, every character in `S1(t) cap S2(u)` contributes at least `tu B1B2` to the positive character sum, so

`|S1(t) cap S2(u)| <= q C_*/(tu)`.

Thus the joint incidence theorem and the desired variance are equivalent up to dyadic logarithms.

## 7. Symmetric-packet stress test

Set `b1=b2=b`. Then `X1=X2=X` and

`V_d/B^2=q^{-1} sum X(chi)^2`.

The joint-tail target with `t=u` becomes

`#{chi:X(chi)>=t} << q L^C/t^2`.

This is exactly the fourth-moment tail obtained by Markov from the target fourth moment. Conversely its dyadic sum gives the fourth moment.

Conclusion: on symmetric physical cells, the large-spectrum theorem is not simpler than G878's fourth moment. It is a reformulation.

## 8. Second attempted route: energy increment / inverse structure

For an unweighted prime packet `A`, let

`M=|A| ~ P/log P`.

The uncentered multiplicative energy is

`E=V+M^4/q`.

Compared to the maximal set-energy scale `M^3`:

- desired diagonal regime `V~M^2` gives `E/M^3 << 1/M + M/q = o(1)`;
- an `H`-times-diagonal failure `V~H M^2` gives
  `E/M^3 << H/M + M/q`.

Since `H=P^2/d`,

`H/M ~ P log P/d = d^{beta-1+o(1)}=o(1)`

and

`M/q ~ P/(d log P)=o(1)`.

Therefore even the bad `H`-loss regime remains sparse/low-energy relative to `M^3`.

Conclusion: a classical energy-increment inverse mechanism whose structural trigger requires energy to be a non-negligible fraction of `M^3` has no automatic trigger distinguishing the desired and bad regimes. A successful inverse theorem would need a genuinely sparse normalization sensitive to the `H` factor.

No external inverse theorem is invoked positively; this is only a scale comparison.

## 9. Square-root Fourier scale

For an unweighted packet, `B=M` and diagonal fourth moment is `~M^2`, so material characters satisfy

`|P(chi)|^2 ~ M`, i.e. `|P(chi)| ~ sqrt(M)`.

Relative to the `l^1` mass `M`, this is `M^{-1/2}`.

This explains why a structural argument that only isolates coefficients which are a fixed fraction of full mass is not aimed at the relevant scale.

The correct object is not a tiny exceptional large spectrum but the weighted joint overlap of a potentially macroscopic square-root-scale spectrum.

## 10. Finite diagnostic attempt and repair

Initial `run_python` call returned an upstream 502. Retried through `run_shell`.

The system Python was the LocalShell workbuddy interpreter but did not expose NumPy to this command path, so the diagnostic was rewritten dependency-free using only the Python standard library.

For prime moduli `1009,2003,4001`, exponent `beta=.575`, and actual unweighted primes in `[P,2P]`, computed all multiplicative characters via a primitive root.

Observed:

- `d=1009`, `P=53`, `M=12`, `P^2/d=2.784`, `V/M^2=1.885`, 377 characters above `sqrt(M)`, 11 above `2sqrt(M)`;
- `d=2003`, `P=79`, `M=16`, `P^2/d=3.116`, `V/M^2=1.903`, 743 above `sqrt(M)`, 38 above `2sqrt(M)`;
- `d=4001`, `P=117`, `M=21`, `P^2/d=3.421`, `V/M^2=1.851`, 1498 above `sqrt(M)`, 52 above `2sqrt(M)`;
- no tested character was above `3sqrt(M)`.

Interpretation: diagonal-scale fourth moment is compatible with a substantial square-root-level spectrum. The desired theorem concerns its weighted tail, not its absence.

Classification: finite diagnostic only.

## 11. Literature/source discipline

No external result is needed positively for any G935 lemma. Therefore no new literature citation is promoted.

The result uses only:

- finite-group convolution identities;
- finite character orthogonality/Plancherel;
- Markov inequality;
- dyadic decomposition;
- elementary scale identities from the frozen physical M2 parameters.

Names such as "energy increment" are descriptive of the requested strategy, not imported black-box theorems.

## 12. Successor theorem

The sharp theorem target is:

For every hard physical squarefree `d`, legal physical `b1,b2`, and `t,u>=1`, prove

`|S1(t) cap S2(u)| << phi(d) L^C/(tu)`.

Equivalent integrated form:

`phi(d)^(-1) sum_{chi != chi0} X1(chi)X2(chi) << L^{O(1)}`.

For symmetric packets this contains the fixed-modulus prime fourth moment. Therefore any progress must exploit arithmetic information about the prime packets or preserve a transverse signed coordinate before this positive norm is formed; abstract marginal spectrum bookkeeping is insufficient.

## 13. Claim ledger

- exact multiplicative convolution: proved;
- exact centered energy identity: proved / frozen consistency;
- normalized joint covariance identity: proved;
- joint-tail sufficiency: proved;
- variance -> joint-tail necessity: proved;
- separate Parseval tails sufficient: refuted as a proof architecture;
- symmetric joint tail easier than fourth moment: refuted; equivalent up to logs;
- ordinary high-energy inverse normalization separates diagonal from H-loss: refuted by scale calculation;
- finite diagonal-size behavior: diagnostic only;
- uniform diagonal-strength M2 variance: open;
- Goldbach: open.

## 14. Write-scope note

The global research protocol requests activity logging in `audit/ACTIVITY.jsonl`, but the G935 task-specific completion fence says **write only under `outputs/G935`**. The narrower child ownership rule was followed. This TRACE is therefore the complete child-local activity record; no shared audit file was modified.

## 15. Final verification

- `CHECKER.py` executed successfully and printed `G935 CHECKER: PASS`.
- Residue-space and character-space formulas agreed to relative error below `1e-13` in all three diagnostic cases.
- Python syntax compilation passed; generated `__pycache__` was removed.
- Trailing-whitespace check passed.
- Child-local `secret_scan` returned no findings.
- `git status --short -- outputs/G935` showed only the G935-owned untracked directory; no shared project file was edited.
- `git diff --check -- outputs/G935` returned clean.
- Final frozen `RESULT.md` SHA-256 is `36dc6b386a97d7f48af3612be56a996730c7e6a9f02ea40f7d989709311c14a2`.
- `RESULT.sha256` matches the final RESULT and `RESULT.md` is read-only.

Completion verdict: sharp obstruction/successor theorem target only; M2 and binary Goldbach remain OPEN.
