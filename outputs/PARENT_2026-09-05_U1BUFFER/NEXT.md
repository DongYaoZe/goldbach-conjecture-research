# Active Goal continuation

Session: s_dad5c937f56c24dbfd8b45ef.
Goal plan: 48ef1a2cb18b487fb177b546cfd9ec5a. Keep the successor step active.
Latest main proof: RESULT.md, Route444; TRACE last complete step U015.

User instruction: continue persistently, use smaller proof steps and more durable TRACE entries. Append each mathematical claim and its status when obtained. Do not wait for a new child wave; do not manufacture a Goldbach closure.

## Immediate proof target: a tapered cutoff with a fully quantified second moment

The sharp b_Z is now understood enough to test a more specific refinement. Do the algebra first.

For candidate 0<eta<=1/60, take
\[
Z_0=N^{1/12+\eta},\quad Z_1=N^{1/12+2\eta},\quad
R=N^{1/6-3\eta},
\]
and
\[
w(d)=\frac{\log(Z_1/d)_+-\log(Z_0/d)_+}{\log(Z_1/Z_0)},\quad
\alpha(d)=\mu(d)w(d).
\]
Then w=1 below Z0 and w=0 above Z1. The exact modified identity should be checked as
\[
\Lambda=\alpha*\log-\alpha*\mathbf1*\Lambda_{\le R}
+\Lambda_{\le R}+(\mu-\alpha)*\mathbf1*\Lambda_{>R}.
\]
Its remainder coefficient vanishes below Z0 and its full Type-I support is <=Z1 R. These are candidate calculations to be proved and entered as U016 onward, not already accepted results.

Next:
1. Verify all source, factor-support, ratio-buffer and proper-power exponents with these three cutoffs.
2. For the Lambda-on-short-side branch, derive a rigorous second-moment bound for the new complementary divisor coefficient on V>=P^(1/2). Read the applicable primary Selberg/truncated-divisor correlation theorem or prove the required upper bound; no ordinary numerical experiment counts as a theorem.
3. Keep the Lambda-on-long-side branch separate, because its complementary length may be much smaller and the same correlation error may fail.
4. Count the prime Lambda L2 factor, the h/ratio multiplicities, physical variation and q restoration explicitly. A 1/log improvement in one squared norm can be canceled by a log loss in the other. Do not declare a reciprocal saving until the complete ledger is below neutral.
5. If tapering only improves bookkeeping, state the exact limit and continue to the prime/b-divisor reciprocal covariance of RESULT.md (18), preserving the joint signs of the rough and small-prime-radical parts.

## Already closed; do not redo

- Route443's complete two-Buchstab assembly and its two fixed-shrink effects.
- Route434 old-point scalar repair with margin >1.638481e-6.
- Route442 stronger scalar point a=1.750984 and its declared-input insertion assembly.
- Route444 asymmetric sharp cutoff family, proper-power deletions, ratio support.
- Unit-projected additive uniformity of mu and b_Z for arbitrary polynomial-size q.
- Final exact checks: exact_checks.py and exact_checks.json.

## Access and execution

Workspace: D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture.
Use Local Shell MCP new. This runtime returns no active_run; explicit session_id with session_run_id=null has been the working session/plan interface.
Resume the existing logical session with takeover if this is a new agent turn.
Default Local Shell Python suffices for exact_checks.py. Existing D:\Program Files\anaconda\python.exe is needed only for the previous interval scalar checker.
Do not run Lean/lake, compile TeX, push, alter frozen child results, or add unrelated verification chores.
