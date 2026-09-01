# G761 TRACE

## Task

Direct weighted upper bound for the Li–Liu semiprime branch in the literal `(1+1.9)` certificate. Fixed adversarial even `N`; no target averaging except explicitly labelled comparison/no-go. No Lean/lake. No push. Writes restricted to `outputs/G761`.

## 2026-09-01 — protocol and source audit

1. Read `tasks/G761.md`, SHA-256 `363f0e2204f2f7b1213a1cea767d0b7b57e56af87db372f699f0cd22dec22a2e`.
2. Read `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
3. Searched project task/synthesis material only to locate the exact primary source and the intended `0.0004`, `9/10` interface; did not rely on unfinished Wave33 sibling outputs.
4. Read the preserved primary text `outputs/G38/li_liu_2606.05224.txt`, SHA-256 `c94fe4c88cbd818a4b7ddb3e57411f595ac324a2926f5171e26b66bbfed7be7e`.
5. Independently checked the current arXiv record `2606.05224`: current version is v2, last revised 2026-08-08; the preserved v2 manuscript is dated 2026-08-11. No withdrawal/correction flag was observed on the current arXiv page.

## Primary formulas extracted

Li–Liu define

`D_{1,a}(N) = #{N=p+rq : p,q prime, r=1 or prime, r<=q^(a-1)}`.

Theorem 1.1 gives, for all sufficiently large fixed even `N`,

`D_{1,1.9}(N) > 0.0004 C(N) N/log^2 N`.

The Goldbach sequence is

`A={N-p : p<(1-epsilon)N}`.

Proposition 4.1 uses the physical weight

`w_delta(n)=1_{P^-(n)>=N^delta} - 1_{Omega(n)=2}1_{P^-(n)>=N^tau} + 1_{Omega(n)>=3}1_{P^-(n)>=N^tau} - 1_{Omega(n)>=3}1_{P^-(n)>=N^delta}`.

On physical prime / semiprime inputs:

- prime `n`: `w_delta(n)=1`;
- `n=rq`, primes `r<q`: `w_delta(rq)=1_{N^delta<=r<N^tau}`.

For Theorem 1.1:

`alpha=4/53`, `beta=4/33`, `gamma=3/11`, `tau=9/19-epsilon`.

## Reconstruction of the underlying pointwise-weight aggregate

Proposition 4.2 combines two Proposition-4.1 cutoff weights `(kappa,tau)` and `(sigma,tau)`. On a genuine semiprime `rq`, the **sum of those two exact pointwise base weights** is 1 on `[kappa,sigma)` and 2 on `[sigma,tau)`.

Proposition 4.3 is built from the two nests `(alpha,1/3)` and `(beta,gamma)`. Therefore, if one adds just the four underlying Proposition-4.1 pointwise weights before later Buchstab/sifting manipulations, their semiprime multiplicity is

- `1` for `alpha <= log r/log N < beta`;
- `2` for `beta <= ... < gamma`;
- `3` for `gamma <= ... < 1/3`;
- `4` for `1/3 <= ... < tau`.

A prime complement occurs in all four base weights.

This `1,2,3,4` table is only an algebraic diagnostic of the four exact base weights. It is **not** asserted to be an exact prime/semiprime branch decomposition of the final `G_i` inequality: Proposition 4.3 is one-sided and its derivation includes Buchstab transformations, error terms, sieve replacements and dropped nonnegative pieces. The rigorous no-go below depends only on the exact Proposition-4.1 semiprime weight `+1`, so it is independent of this later interface issue.

## First route check: direct positive upper bound

A direct `<0.0004` bound on the actual positive semiprime mass would be breakthrough-level if it held under the appropriate Goldbach-free hypothesis. Before trying sophisticated dispersion estimates, checked whether such a standalone uniform upper bound is even compatible with the size of the literal branch.

The answer is no.

## Rigorous comparison/no-go average

This is explicitly an **averaged no-go diagnostic**, not a positive theorem for the fixed adversarial target.

For large `X`, restrict to primes

- `p in [X/2,3X/5]`,
- `r in [X^(1/10),X^(1/5)]`,
- `q in [X/(2r),3X/(5r)]`.

Then `rq in [X/2,3X/5]` and `N=p+rq in [X,6X/5]` is even.

For large `X`, every such triple lies strictly inside the Li–Liu physical semiprime support:

- `p/N<=3/5<1-epsilon`;
- `r>N^(4/53)`;
- `r<N^(9/19-epsilon)`;
- `q>>X^(4/5)>r`, hence `P^-(rq)=r`;
- `r<=q^(9/10)` holds with large margin.

PNT gives

`#p ~ 0.1 X/log X`,

and uniformly in the `r` range

`#q ~ 0.1 X/[r log(X/r)]`.

Partial summation over prime `r` gives

`sum_r 1/[r log(X/r)] ~ (1/log X) int_(1/10)^(1/5) du/[u(1-u)]`.

The integral equals `log(9/4)=0.810930216216...`, so the selected triple count is

`T(X) ~ 0.01 log(9/4) X^2/log^2 X = 0.008109302162... X^2/log^2 X`.

This lower bounds the summed unit-weight Li–Liu semiprime mass over even `N in [X,6X/5]`.

## Mean of Li–Liu C(N)

For even `N=2m`,

`C(2m)=C_2 prod_{p|m,p>2}(p-1)/(p-2)`.

The mean over `m` is

`C_2 prod_{p>2}(1 + 1/[p(p-2)]) = 1`,

because

`1 + 1/[p(p-2)] = (p-1)^2/[p(p-2)]`,

the reciprocal of the corresponding Euler factor in `C_2`.

Thus by partial summation

`sum_{X<=N<=6X/5, N even} C(N)N/log^2 N ~ 0.11 X^2/log^2 X`.

Multiplying by `0.0004` gives only

`0.000044 X^2/log^2 X`.

Ratio against the selected unweighted branch:

`0.008109302162... / 0.000044 = 184.3023...`.

Even after the deliberately conservative comparison of dividing this selected exact unit-weight mass by 4 (the number of underlying base pointwise weights combined in the Proposition-4.3 construction), the coefficient is `0.002027325541...`, still `46.07558...` times the summed target.

Conclusion: a universal standalone positive upper bound at the requested scale is false. There are infinitely many even targets violating it.

## Hardy–Littlewood scale calibration (heuristic only)

For fixed prime `r` with `(r,N)=1`, the two linear forms `q` and `N-rq` have singular series

`2 C(N) (r-1)/(r-2)`.

This predicts for the base unit-weight corridor, as `epsilon->0`, the normalized constant

`2 int_(4/53)^(9/19) du/[u(1-u)] = 4.800330842666...`.

For the four-base-weight aggregate diagnostic `1,2,3,4` (not a final `G_i` branch identity), the predicted constant is

`11.478123553595...`,

or `2.869530888399...` after division by 4.

These are diagnostics only; they are not used in the rigorous no-go.

## Tool-route assessment

- Prime-pair / Selberg upper sieve: can bound the positive count at its natural `N/log^2 N` scale, but cannot force a constant below a threshold contradicted by the branch's actual average size.
- Dispersion / bilinear Kloosterman estimates: can improve remainder terms or levels of distribution; they do not cancel the positive main term of the physical semiprime count.
- `r<=q^(9/10)` asymmetry: insufficient by itself; the rigorous no-go box lies well inside a much more asymmetric region (`r<=X^(1/5)`, `q>>X^(4/5)`).
- Semiprime-distribution input: same issue; it estimates a positive population and does not distinguish `r=1` from `r` prime.

## Surviving fixed-N interface

The average no-go does not exclude a theorem that assumes the same target has no Goldbach representation and then exploits that absence to force a correlation/cancellation in the semiprime branch. No such theorem was found.

Therefore a viable next lemma must be parity-coupled, e.g. a sign-preserving relation whose semiprime term becomes small specifically when the prime branch vanishes, or a signed observable inserted before the final positive norm/majorization. A standalone positive mass upper bound is the wrong object.

## Numerical evidence files

`constant_check.py` computes:

- unit-corridor HL comparison constant `4.800330842666`;
- four-base-weight aggregate HL comparison constant `11.478123553595`;
- normalized constant `2.869530888399`;
- selected-box rigorous coefficient `0.008109302162`;
- normalized selected coefficient `0.002027325541`;
- summed target coefficient `0.000044`;
- no-go ratios `184.302322` and `46.075580`.

Output preserved in `constant_check.txt`.

## Post-independence frozen sibling cross-check

After the independent G761 argument and first RESULT/TRACE drafts were already written, `outputs/G760/RESULT.md` became available as frozen/hash-validated evidence. I verified its SHA-256 `9409bef52354959837eba230e4fb11cd50312c89afe8650c4526eaca2b612647`, matching `RESULT.sha256`, and verified the file is read-only. G760 independently confirms the exact Proposition-4.1 pointwise `+1` prime/semiprime merge and, crucially, confirms that the later `G_i` inequality is one-sided and cannot be treated as an exact branch decomposition. I therefore tightened G761's `1,2,3,4` language to the four-base-weight aggregate diagnostic above. The rigorous average no-go uses only the exact Proposition-4.1 `+1` branch and was unchanged.

## Final classification

- exact Li–Liu Proposition-4.1 semiprime pointwise weight `+1`: `proved_lemma` from the primary proof;
- four-base-weight `1,2,3,4` aggregate profile: `proved_lemma` as an algebraic pre-`G_i` diagnostic only;
- average standalone-upper-bound obstruction: `proved_lemma` / comparison-no-go;
- Hardy–Littlewood size calibration: `heuristic`;
- fixed-target Goldbach-free semiprime suppression: `open`;
- Goldbach conjecture: `open`.

## Final validation and durable completion

Pre-freeze acceptance checks:

- output tree contained exactly `RESULT.md`, `TRACE.md`, `constant_check.py`, `constant_check.txt`;
- `constant_check.py` reran successfully with the recorded constants;
- direct UTF-8 text-hygiene scan found no trailing whitespace or unexpected control characters;
- scoped git status showed only `?? outputs/G761/` and `git diff --check -- outputs/G761` passed;
- Local Shell secret scan over `outputs/G761/**/*` returned zero findings.

`RESULT.md` was then frozen read-only and hashed:

`c88094da6bf3d379fd83ef65b1b45f05779cbd6653d1430d5996e445c21476c6  RESULT.md`

`RESULT.sha256` contains the same digest. Official LWS durable completion succeeded for `goldbach-g761-260901` with:

- `durable_task_status=completed`;
- `generation=0`;
- `protocol_revision=1`;
- `legacy_task_state=COMPLETED`;
- completion ref `sha256:c88094da6bf3d379fd83ef65b1b45f05779cbd6653d1430d5996e445c21476c6`.

No Lean/lake. No push. Frozen `RESULT.md` was not modified after hashing.
