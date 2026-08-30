# G181 TRACE — hostile audit of Chapman–Mudgal versus Route090

Date: 2026-08-30  
Durable child: `goldbach-g181-260829`  
Logical session: `s_508fe1bd83196ee14f3c4aa9`  
Active run: `r_40d5ba4395255a167f6c4116`

## 0. Session and protocol

Started a NEW durable Local Shell logical session and a Goal-mode plan, then bound it with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g181-260829 --session-id s_508fe1bd83196ee14f3c4aa9
```

Binding returned:

```text
goldbach-g181-260829 session=s_508fe1bd83196ee14f3c4aa9
```

Read before writing:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G181.md`
- Routes089/090/094
- G169 RESULT/TRACE
- Chapman–Mudgal arXiv:2605.15434v1 throughout via the primary arXiv HTML, including all sections and the exact §8 proof of Theorem 1.3.

No Lean/lake. No push. No G181 file existed before this child wrote its output.

## 1. Exact determinant re-derived independently

Fix `b,d` and put

\[
g=(b,d),\quad b=gb_0,\quad d=gd_0,\quad (b_0,d_0)=1.
\]

Two Route090 solutions satisfy

\[
ba_i+dc_i=N\qquad(i=1,2).
\]

Subtracting gives

\[
b_0(a_1-a_2)+d_0(c_1-c_2)=0,
\]

hence for an integer displacement `ell`,

\[
a_1-a_2=d_0\ell,
\qquad c_1-c_2=-b_0\ell.
\]

Multiplying the first target equation by `c_2`, the second by `c_1`, and subtracting gives

\[
b(a_1c_2-a_2c_1)=N(c_2-c_1)=Nb_0\ell.
\]

Therefore

\[
\boxed{a_1c_2-a_2c_1=N\ell/g.}
\]

This immediately falsifies any claim that Route090 supplies one fixed determinant across the second moment. The determinant must be stratified by both `g` and `ell`.

## 2. Route lattice normalization checked

The one-dimensional solution lattice is

\[
a=a_*+d_0t,\qquad c=c_*-b_0t.
\]

For `AB~CD~N`, the active length is

\[
T_g\asymp A/d_0\asymp C/b_0\asymp Ng/(BD).
\]

For fixed gcd `g`, there are at most `BD/g^2` pairs `(b,d)`. Thus

- diagonal: `(BD/g^2) T_g ~ N/g`;
- unsigned full pair volume: `(BD/g^2) T_g^2 ~ N^2/(BD)`.

After divisor summation, the diagonal is `N log^{O(1)}N` and the trivial second moment is `N^2/(BD) N^{o(1)}`. For `BD=N^{1-delta}`, Route090 must save a whole `N^delta` factor.

## 3. Chapman–Mudgal theorem interface read directly

Primary source: arXiv:2605.15434v1.

Theorem 1.1:

\[
T(H,X)=\sigma_\infty(H/X^2)\mathfrak S_H X^2+O(X^{3/2+\varepsilon})
\]

for the unweighted sharp common cube.

Theorem 1.3:

\[
T(H,X)=c(H)X^2+O(X^{1+\varepsilon}+X^\varepsilon|H-X^2|).
\]

The §8 proof was checked, not just the introduction. The key Lemma 8.1 assumes intervals `I_u` with

\[
|I_u|=u+O(\sigma).
\]

After adding/removing `O(sigma)` points, the authors obtain a complete residue interval modulo `u` and use Ramanujan-sum bounds. This is the extra symmetry responsible for the `X^{1+epsilon}` error.

The paper's own introduction compares this to a smooth weighted count whose available error is only `X^{3/2+epsilon}`. So the strongest result is not a generic smooth-weight theorem.

## 4. Positive dyadic shell excludes `H=X^2+O(X)`

A complete Route090 shell has fixed support constants

\[
\kappa A\le a_i\le KA,
\qquad \kappa C\le c_i\le KC,
\qquad \kappa>0.
\]

Assume `A>=C`. The smallest symmetric cube containing it has side `X=KA`. Positivity yields

\[
|a_1c_2-a_2c_1|\le(K^2-\kappa^2)AC.
\]

For `A=C`, this is

\[
|H|\le (1-(\kappa/K)^2)X^2,
\]

a fixed proportional gap from `X^2`. For `A/C` power-unbalanced, `H/X^2` is even smaller.

Therefore Theorem 1.3's Ramanujan symmetry regime misses every complete positive dyadic shell directly.

I also checked the cumulative fantasy: without lower shell cutoffs, `H=X^2+O(X)` would force

\[
\ell=gX^2/N+O(gX/N).
\]

In a balanced box `g<=N/X`, so the window contains only `O(1)` displacement values per gcd layer. It still does not control the full off-diagonal family.

## 5. Aspect ratio and rescaling checks

Writing `A=N^alpha`, `C=N^gamma`, `m=max(alpha,gamma)`, the common cube side is `X~N^m`, while the Route determinant scale is `AC=N^{alpha+gamma}`. Hence

\[
AC/X^2=N^{-|alpha-gamma|}.
\]

Any power aspect ratio forces the determinant away from the special symmetry surface.

Multiplying the shorter coordinate family by an integer to balance side lengths was also checked. It creates a divisibility sublattice and multiplies the determinant but does not remove the positive shell lower cutoff or produce a theorem for the restricted sublattice. Dropping divisibility only returns to the too-large full-cube count.

## 6. Signed Mobius coefficients: decisive theorem-level failure

Route090 expands to four coefficients

\[
\mu(a_1)\mu(c_1)\mu(a_2)\mu(c_2)
\]

plus smooth packet weights and the two fixed-target equations.

Chapman–Mudgal's asymptotic is for coefficient `1`. Its error term is the discrepancy of the **unweighted total count** from its explicit main. There is no theorem allowing that error to bound an arbitrary signed subfamily. For the Route sum, the direct legal inequality is only domination by the entire positive count `T(H,X)`, main included.

In a balanced high-high box `A=C=X=N^{(1+delta)/2}`, that main scale is

\[
X^2=N^{1+delta},
\]

exactly the trivial Route second-moment power. So even the best geometric padding gives no normalization gain.

## 7. Sharp/smooth shell isolation cannot be recovered by one-parameter inclusion-exclusion

To isolate four independent dyadic shell variables from cumulative sharp counts, one would need rectangular counts with four independent cutoffs. Chapman–Mudgal Theorem 1.3 is only for the common centered cube. Mixed finite differences of a one-parameter cube count do not isolate the Route shell.

Moreover smoothing destroys the exact complete-residue interval used in §8. The source itself confirms that the smooth analogue has the weaker `X^{3/2}` error.

## 8. Numerology trap recorded

For the symmetric box `A=C=X=N^t`, `t>1/2`, one has `T_1=N^{2t-1}`. If, counterfactually, a Mobius-weighted smooth determinant theorem supplied `X^{3/2}` per determinant stratum, then summing the `T_1` strata would cost

\[
N^{2t-1}N^{3t/2}=N^{7t/2-1}.
\]

This is `<=N` for `t<=4/7`. Since Route094's unresolved symmetric region starts at `t>=17/33`, the exponent-only overlap `[17/33,4/7]` is nonempty.

This is **not** literature coverage. It precisely identifies a potentially useful NEW weighted/smooth determinant theorem one might seek.

## 9. Final hostile verdict

No direct Chapman–Mudgal theorem controls a genuine fixed-power Route090 high-high box.

Independent fatal mismatches:

1. determinant varies as `N ell/g`;
2. sharp common cube versus smooth positive dyadic shell;
3. the `H=X^2+O(X)` symmetry surface is geometrically absent from a complete positive shell;
4. power aspect ratios worsen the embedding;
5. integer rescaling creates unsupported divisibility weights;
6. unweighted counts do not control four-Mobius signed sums at the asymptotic-error scale;
7. restoring family sizes leaves the full `N^2/(BD)` trivial second-moment scale.

Goldbach remains open.

## 10. Verification to be appended

`RESULT.md` hash and durable child completion status are appended after final scope checks.

### Final verification

`RESULT.md` SHA-256:

```text
FC16F1CD77EB39F3739E57A480F26F2D530F5257458BB6EDC8AD5674FD7925EC
```

Scoped verification before durable completion found exactly two G181-owned files: `RESULT.md` and `TRACE.md`. No Lean/lake command and no push were run.

### Durable completion

The stale initial spawn fence `spawn_05050a179edb4a0d` was first reconciled without replay: read-only UI Automation identified this exact G181 project conversation, LWS adopted it as `worker_70a7a7cfd9e6`, and the spawn transitioned to `COMPLETED`.

Durable completion then succeeded with:

```text
child_task_id: goldbach-g181-260829
durable_task_status: completed
completion_ref: sha256:FC16F1CD77EB39F3739E57A480F26F2D530F5257458BB6EDC8AD5674FD7925EC
legacy_task_state: COMPLETED
```
