# G107 TRACE — hostile audit of the `R=N^theta L(N)` S1 extension

Date: 2026-08-29
Durable child task: `goldbach-g107-260829`
Logical session: `s_2f0aa1b18362e0dc4c352335`
Run: `r_6e5c09e8224126f50499369f`

## Scope and discipline

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G107.md` before forming a verdict.
- Wrote only under `outputs/G107/`.
- No Lean/lake and no push.
- Route061 and earlier audits were treated only as cross-checks; the coefficient product and `S_1` argument below were rebuilt from Huang–Li primary TeX first.

## Durable-session setup

A new Goal-mode logical session was created and bound to the durable child task.

Required binding command (successful form):

```text
cmd /d /c "set PYTHONPATH=src&& python -m lws child-bind-session goldbach-g107-260829 --session-id s_2f0aa1b18362e0dc4c352335"
```

The first PowerShell-style attempt was rejected by the Local Shell safety checker before execution; the `cmd` spelling above succeeded and returned `ok:true`.

## Sources read

Primary:

1. `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`
   - SHA-256: `9b9a204484ea053eac27eca53ff515075fb6c48bf29f7550711cfb2983f8ee4f`
   - coefficient series lemma: lines 216–355
   - finite-`b` coefficient lemma: lines 371–484
   - exact `S_1` expansion and mean-value error: lines 624–797
   - EH definition/theorem parameter dependence: lines 136–177
2. `outputs/G35/hl_v1_src/main.tex`
   - SHA-256: `c12ffae668b18acf17eaa5a7017fab66e856d539c58bfea5c7847cf3cbf34b99`
   - compared against v2 around `serieslemma` and the `S_1` section. The changes are chiefly notation, typography, the restriction to positive even `N`, and citation/clarification edits; the relevant contour condition and `S_1` modulus architecture remain the same.

Secondary/cross-check only:

- `synthesis/PARENT_ROUTE_061_subpower_hyperbola_zero_free_extension.md`, SHA-256 `0fe650e62b402d83cc8fd6995cace5e5c150db9184b5a9955a16f0279a2ba3d1`.
- `outputs/G97/RESULT.md`, `outputs/G98/RESULT.md`, `outputs/G106/RESULT.md`.
- `outputs/G35/TRACE.md` and `outputs/G35/RESULT.md` for provenance of the archived Huang–Li source copies.

Tooling failures recorded:

- `file_grep` could not run because the local `rg.exe` backend was absent. I replaced it with a read-only Python repository search.
- An initial v1/v2 comparison used the wrong v1 filename (`Huang-Li_CANT_2019.tex`) and failed with `FileNotFoundError`; directory inspection showed the correct v1 file is `hl_v1_src/main.tex`, after which comparison succeeded.
- One `cmd dir ... & dir ...` probe was parsed by the PowerShell wrapper before reaching `cmd`; a read-only Python directory listing was used instead.

## 1. Primary reconstruction of the coefficient Euler product

For squarefree `b,d`, Huang–Li use (v2 lines 392–406)

\[
\phi([b^2,d])=\frac{b\phi(b)\phi(d)}{\phi((b,d))}.
\]

Thus, after extending the `b`-sum to infinity, the inner factor for fixed squarefree `d` coprime to `N` is

\[
\prod_{p\nmid N}
\left(1-\frac{\phi((p,d))}{p(p-1)}\right).
\]

The local factor is

- if `p∤d`: `1-1/[p(p-1)]`;
- if `p|d`: `1-(p-1)/[p(p-1)]=1-1/p`.

Therefore

\[
\frac{1-1/p}{1-1/[p(p-1)]}
=\frac{(p-1)^2}{p^2-p-1},
\]

and hence exactly

\[
\prod_{p\nmid N}
\left(1-\frac{\phi((p,d))}{p(p-1)}\right)
=\mathcal A(N)g_N(d),
\]

with

\[
g_N(d)=\prod_{\substack{p\mid d\\p\nmid N}}
\frac{(p-1)^2}{p^2-p-1}.
\]

This reproduces v2 lines 459–470 without assuming Route061.

The Dirichlet series from the primary source is

\[
f_N(s)=\sum_{(d,N)=1}\frac{\mu(d)g_N(d)}{\phi(d)d^s}
=\prod_{p\nmid N}\left(1-\frac{p-1}{(p^2-p-1)p^s}\right)
=\zeta(s+1)^{-1}h_N(s),
\]

where

\[
h_N(s)=
\prod_{p\mid N}(1-p^{-s-1})^{-1}
\prod_{p\nmid N}
(1-p^{-s-1})^{-1}
\left(1-\frac{p-1}{(p^2-p-1)p^s}\right).
\]

Differentiation gives the coefficient `mu(d) log(1/d) g_N(d)/phi(d)` (v2 lines 252–266), and the residue at `s=0` is

\[
f_N'(0)=h_N(0)=\frac{\mathfrak S(N)}{\mathcal A(N)}
\]

(v2 lines 295–297). Local multiplication by `\mathcal A(N)` reproduces the usual Goldbach singular-series factors: for `p∤N`, `p(p-2)/(p-1)^2`; for `p|N`, the adjusted local factor is `p/(p-1)` (with `p=2` providing the leading factor 2).

## 2. Published series lemma at `R=N^theta L(N)`

Huang–Li's published lemma states (v2 lines 216–228), under

\[
\log N\ll\log R,
\]

that

\[
\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)\log(1/d)g_N(d)}{\phi(d)}
=\mathfrak S(N)+O(e^{-c_2\sqrt{\log R}}).
\]

Their proof uses

\[
|h_N(s)|\ll e^{(\log N)^{1/4}},\qquad
|h_N'(s)|\ll e^{(\log N)^{1/4}}\log N
\]

and then replaces this by `exp(c_3 (log R)^(1/4))` using `log N << log R` (v2 lines 309–331). The contour height is

\[
T=\exp(\sqrt{c_2\log R})
\]

(v2 line 352).

Now set

\[
R=N^\theta L(N),\qquad 0<\theta<1\text{ fixed},\qquad
L(N)\to\infty,\quad \log L=o(\log N).
\]

Once `L>=1`,

\[
\log R=\theta\log N+\log L\ge\theta\log N,
\]

so the published hypothesis holds with comparison constant at most `1/theta`. Also `log R=(theta+o(1))log N`.

Consequences:

1. **No new zero-free-region lemma is needed for this particular superconstant extension.** The new low-`R` sharpening in Route061 is relevant when `R` is far below every fixed power of `N`; it is not needed for `R=N^theta L`.
2. For each fixed `theta` and each fixed admissible function `L`, the published contour yields an exponentially small error and hence `O_A(log^{-A}N)` for every fixed `A`.
3. The source does **not** state uniformity over a varying family of comparison constants. Its own theorem explicitly says its final implicit constant depends on `A` and `theta` (v2 line 177).
4. Dependence on the *rate* of `L` enters primarily through the onset at which `L>=1` and the later inequalities `RB^2<N` etc. There is no single onset uniform over the class of all functions `L=N^{o(1)}`.

The quarter-power term in the contour estimate does not itself create a counterexample: for each fixed comparison constant it is eventually dominated by the negative `sqrt(log R)` exponent. What is absent is a class-uniform statement with only an `A`-subscript.

## 3. Finite-`b` coefficient sum with `d<=R`

Define

\[
C_R:=\sum_{d\le R}\mu(d)\log(1/d)
\sum_{\substack{b\le B\\(bd,N)=1}}
\frac{\mu(b)}{\phi([b^2,d])},
\qquad B=(\log N)^{A+4}.
\]

Huang–Li extend the `b`-sum to infinity and bound the tail at v2 lines 409–447. For `R=N^theta L`, any fixed subpower `L` satisfies `R<N` eventually, because for any `epsilon<1-theta`, eventually `L<=N^epsilon`. After that point:

- `|log d|<=log N` for `d<=R`;
- every nonnegative majorant with `d<=R` is bounded by the same one with `d<N`;
- the published tail estimate remains

\[
\ll \frac{(\log N)^3\log\log N}{B}
=O_A((\log N)^{-A}).
\]

Hence the exact Euler-product reduction becomes, pointwise in `L`,

\[
C_R=
\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)\log(1/d)g_N(d)}{\phi(d)}
+O_A((\log N)^{-A}),
\]

and the published series lemma then gives

\[
C_R=\mathfrak S(N)+O_A((\log N)^{-A})
\]

for fixed `theta,L`, after an `L`-dependent onset. If the notation is required to mean uniformity simultaneously over all subpower functions, this conclusion is not supplied by the source.

## 4. Exact `S_1` mean/truncation audit

The primary identity is (v2 lines 624–637)

\[
S_1(R)=
\sum_{d\le R}\mu(d)\log(1/d)
\sum_{\substack{b<\sqrt N\\[b^2,d]<N}}\mu(b)
\sum_{\substack{n<N\\n\equiv N\pmod{[d,b^2]}}}\Lambda(n).
\]

### 4a. Large `b`

Huang–Li's large-`b` majorant replaces the outer `d`-range by `d<N` using the intrinsic condition `[b^2,d]<N` (v2 lines 639–663). Therefore the argument is independent of how large the formal cutoff `R` is:

\[
S_{1,b>B}\ll \frac{N(\log N)^4}{B}
\ll \frac{N}{(\log N)^A}.
\]

This part survives unchanged.

### 4b. Bad coprimality `(bd,N)>1`

The source records `O(alpha B (log N)^2)` for `alpha=N^theta` (v2 lines 673–686). The displayed union over `p|N` is too crude if read literally, because summing over every prime divisor of `N` would introduce an unnecessary `omega(N)` factor. The bound is nevertheless recoverable directly:

- let `q=[b^2,d]`;
- if `Lambda(n) != 0` and `n≡N (mod q)` with `(q,N)>1`, then `n=r^ell` for a prime `r`;
- every prime dividing both `q` and `N` also divides `n`, hence must equal the unique base prime `r`;
- consequently, for each contributing pair `(b,d)`, there is at most one possible base prime, and the total `Lambda`-weight of its powers below `N` is at most `log N`.

Thus, with `|log d|<=log R`,

\[
E_{\rm bad}\ll RB\,(\log R)(\log N).
\]

Once `R<N`, this is

\[
E_{\rm bad}\ll RB(\log N)^2
=N^\theta L(N)(\log N)^{A+6}.
\]

For each fixed subpower `L`, this is `O_A(N/log^A N)` eventually because

\[
L(N)\le \frac{N^{1-\theta}}{(\log N)^{2A+6}}
\]

eventually. The onset depends on the particular rate of `L` (and on `theta,A`). There is no class-uniform onset from the bare statement `L=N^{o(1)}`.

### 4c. Dropping `[b^2,d]<N`

The source drops this condition after `b<=B`, `d<=N^theta` (v2 line 688). For the new cutoff this requires

\[
[b^2,d]\le B^2R<N,
\]

i.e.

\[
L(N)<\frac{N^{1-\theta}}{(\log N)^{2A+8}}.
\]

Every fixed subpower `L` satisfies this eventually, but again not with an onset uniform over the entire class.

### 4d. Endpoint convention `n<N` versus EH's `n<=y`

Huang–Li define EH with `max_{y<=N}` (v2 lines 136–145), whereas the `S_1` progression is `n<N` and their error subtracts `N/phi(q)` (v2 lines 702–728). This can be repaired cleanly by choosing `y=N-1`:

\[
\sum_{n<N\atop n\equiv N(q)}\Lambda(n)-\frac N{\phi(q)}
=\left(\sum_{n\le N-1\atop n\equiv N(q)}\Lambda(n)-\frac{N-1}{\phi(q)}\right)-\frac1{\phi(q)}.
\]

The extra endpoint sum over `q<=Q` is at most `sum_{q<=Q}1/phi(q)`, which is logarithmic (and even much cruder subpower bounds would suffice). Thus the endpoint convention is a harmless omission, not an obstruction.

The real cutoff `d<=R` versus integer `floor(R)` is also harmless: changing the convention at one endpoint changes at most one coefficient of size `O((log R)^2/R)`, far below the quoted exponential series-lemma error for large `R`.

### 4e. Modulus and EH range — the decisive new requirement

After grouping by

\[
z=[b^2,d],
\]

Huang–Li get (v2 lines 718–760)

\[
E_1(R)\ll
N^{1/2}(\log N)^{3/2}
\left(\sum_{z\le RB^2}\frac{\tau_3(z)^2}{z}\right)^{1/2}
\left(\sum_{z\le RB^2}|\Delta(z)|\right)^{1/2},
\]

where the divisor moment costs `O((log N)^9)` once `RB^2<N`.

For the original `R=N^theta`, the source invokes

\[
EH\!\left(N^\theta(\log N)^{2A+8}\right)
\]

(v2 lines 762–781), exactly because

\[
RB^2=N^\theta(\log N)^{2A+8}.
\]

For the proposed extension,

\[
\boxed{RB^2=N^\theta L(N)(\log N)^{2A+8}.}
\]

Therefore the same Cauchy/EH derivation requires prime-distribution control all the way to this **larger** modulus range, with the second EH sum bounded by `N/(log N)^(2A+12)` (or stronger).

The Huang–Li theorem only assumes the smaller range `N^theta(log N)^(2A+8)` (v2 line 165). An arbitrary super-polylogarithmic subpower, e.g. `exp(sqrt(log N))`, cannot be swallowed by changing a fixed logarithmic exponent. Thus the published EH hypothesis at the original level does **not** justify the extended `E_1` estimate.

A sufficient repair is either:

1. assume an EH estimate directly up to `Q=RB^2` with the needed logarithmic saving, with its constants/uniformity stated; or
2. assume a fixed amount of exponent slack, e.g. EH up to `N^(theta+eta)` for some fixed `eta>0` with `theta+eta<1`; then every fixed subpower `L` satisfies `RB^2<=N^(theta+eta)` eventually (with an `L`-dependent onset).

## 5. Quantifier audit

There are three distinct claims that must not be conflated.

### Pointwise in `L`

Fix `theta` and fix one function `L` with `L->infinity` and `log L=o(log N)`. Then eventually:

\[
R<N,\qquad RB^2<N,
\qquad RB(\log N)^2=o(N/\log^A N).
\]

The coefficient lemma is covered by the published `log N << log R` hypothesis. If EH is strengthened to the required modulus range, the entire `S_1` derivation closes.

### Uniform constants but `L`-dependent onset

Some elementary/contour constants can be chosen independently of `L` for fixed `theta` after `L>=1`, but the threshold at which the subpower inequalities above hold necessarily depends on the rate of `L` unless an explicit envelope is supplied. The EH constant can also inherit dependence on the chosen modulus function unless a stronger fixed EH hypothesis is used.

### Uniform over the whole class of subpower functions

The bare class `L=N^{o(1)}` has no common rate. There is no single `N_0` after which all such functions simultaneously satisfy the needed inequalities: one may build admissible functions with arbitrarily long transients before their exponent becomes small. Thus a literal class-uniform `O_A` statement is not warranted without an envelope or a fixed stronger distribution hypothesis.

## Audit conclusion

The algebraic Euler-product core is sound and the published series lemma is sufficient pointwise for `R=N^theta L(N)` when `theta` is fixed. Large-`b`, endpoint, and bad-coprime terms are also pointwise harmless for every fixed subpower `L`.

The extension does **not** follow under Huang–Li's unchanged EH hypothesis, because the exact `S_1` modulus range expands by the full factor `L(N)`. In addition, the notation `O_A` is too strong if it is intended to be uniform over all `theta` and all subpower functions with no rate envelope. A repaired statement must specify the enlarged EH range (or fixed exponent slack) and its uniformity, and must say whether the asymptotic is pointwise in `L` or uniform over a restricted family.

## Finalization

Independent final hash check:

- `RESULT.md` SHA-256: `eb6f22ce27abbf44b2dc543521b81cb1c85ed95ae90f78f84bfb6a5b6914e353`.
- `RESULT.md` final line: `superconstant_extension_needs_extra_uniformity`.
- Exactly one allowed verdict token occurs in `RESULT.md`.
- `outputs/G107/` contained exactly `TRACE.md` and `RESULT.md` at verification time.

Durable completion command:

```text
cmd /d /c "set PYTHONPATH=src&& python -m lws child-complete goldbach-g107-260829 --completion-ref sha256:eb6f22ce27abbf44b2dc543521b81cb1c85ed95ae90f78f84bfb6a5b6914e353 --json"
```

LWS returned `durable_task_status=completed`, `generation=1`, `protocol_revision=4`, and `legacy_task_state=COMPLETED` with the exact same completion reference.
