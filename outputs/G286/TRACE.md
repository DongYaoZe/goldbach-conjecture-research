# G286 TRACE — hardness certificate: prime–Möbius vs Goldbach/Chowla

Date: 2026-08-30
Role: adversarial / hardness-certificate child
Durable task: `goldbach-g286-260830`
Logical session: `s_8febc0f0b2b5fde0aeb2d9a8`

## Scope / discipline

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G286.md`.
- Read parent Routes 111, 116, 117, 118, 120, 121, 122 independently.
- Did **not** read G287 RESULT/TRACE.
- No Lean/lake. No push.
- All writes by this child are confined to `outputs/G286`.
- No external theorem is used in the proofs below. The only imported mathematical identity is the elementary Dirichlet-convolution identity
  \[
  \Lambda=\mu*\log,
  \]
  which is expanded directly coefficientwise wherever needed.

## Source hashes actually inspected

- `00_RESEARCH_PROTOCOL.md`: SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G286.md`: SHA-256 `3048add47540abbd017bf30b758936688f7869d38bc6f420a05f97b8734fd54e`
- Route111: `fd13a3e30755e0222c2b477323a76a60b358bceda04ff275ae018334fa1e85ea`
- Route116: `b0715d4554c9390c11117c47ca9dffd92c1b09c20881475ea467eb0667e0a952`
- Route117: `0327a2ba1c239a9c366b7a7ac6196fef4e1876c20faaa404df8a2d26930dd3ba`
- Route118: `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`
- Route120: `4e124cda8b9f536865a03ce3a7473cde5c3a21186038a15dda09d4158110d9df`
- Route121: `821b316fb705ba603c24aab7bad33fd54ee7635d54fbe5ac47df1e783866e871`
- Route122: `1370455d5a8841fde8fab1c2cb4c6e11b13185162fd34378752960187f20c801`

## 1. Exact Goldbach reconstruction from the full prime–Möbius dilation family

Define, exactly as in Route118,
\[
S_q(N):=\sum_{m<N/q}\mu(m)\Lambda(N-qm).
\]
For every integer `N>=3`, finite rearrangement and `Lambda=mu*log` give
\[
\begin{aligned}
\sum_{q<N}(\log q)S_q(N)
&=\sum_{q<N}(\log q)\sum_{m<N/q}\mu(m)\Lambda(N-qm)\\
&=\sum_{b<N}\Lambda(N-b)\sum_{qm=b}\mu(m)\log q\\
&=\sum_{b<N}\Lambda(N-b)\Lambda(b).
\end{aligned}
\]
Therefore the exact transfer identity is
\[
\boxed{
G_\Lambda(N):=\sum_{a+b=N}\Lambda(a)\Lambda(b)
=\sum_{q<N}(\log q)S_q(N).
}
\tag{G286.1}
\]

This is the cleanest exact hardness certificate in this child. The *whole* dilation family is not merely analogous to weighted Goldbach: with the `log q` weights it reconstructs weighted Goldbach exactly.

### Immediate quantitative transfer

Suppose a proposed theorem gives, for every `q<N`,
\[
S_q(N)=M_q(N)+E_q(N)
\]
with a divisor-scale arbitrary-log error
\[
|E_q(N)|\le C_A\frac{N}{qL^A},\qquad L=\log N.
\]
Then, using only
\[
\sum_{q<N}\frac{\log q}{q}=O(L^2),
\]
we have
\[
\boxed{
\sum_{q<N}(\log q)E_q(N)=O_A(NL^{2-A}).
}
\tag{G286.2}
\]
Thus an all-`q` asymptotic at the natural `N/q` scale with arbitrary logarithmic saving is automatically summable strongly enough to evaluate `G_Lambda(N)` pointwise, provided the main terms `M_q` are explicit enough to sum.

If in addition
\[
\sum_{q<N}(\log q)M_q(N)\ge c\frac{N}{L^C}
\]
for some fixed `c>0,C`, and `A>C+3`, then (G286.1)–(G286.2) give
\[
G_\Lambda(N)\ge \frac c2\frac{N}{L^C}
\]
for all sufficiently large `N`.

### Why this lower bound gives an actual prime+prime representation

Let `P_2(N)` denote the contribution to `G_Lambda(N)` from pairs in which at least one summand is a **proper prime power** `p^e`, `e>=2`. The number of proper prime powers below `N` is crudely
\[
\ll \sum_{2\le e\le \log_2N}N^{1/e}\ll \sqrt N\,L.
\]
Each ordered pair contributes at most `L^2`. Hence
\[
\boxed{P_2(N)\ll \sqrt N\,L^3.}
\tag{G286.3}
\]
Since `N/L^C \gg \sqrt N\,L^3` for every fixed `C`, a lower bound `G_Lambda(N) >= cN/L^C` eventually cannot be supported only on proper prime powers. Therefore for sufficiently large even `N` it forces at least one representation `N=p_1+p_2` with both summands prime.

So the following implication is **literal, not heuristic**:

> An all-`q` pointwise asymptotic for `S_q(N)` whose weighted main terms sum to `>=cN/L^C` and whose errors are summable as in (G286.2) proves binary Goldbach for all sufficiently large even `N`.

Finite initial `N` would then be a separate finite verification problem.

## 2. A zero-main all-q cancellation formulation is not even a legal global target

A tempting overstatement is
\[
|S_q(N)|\ll_A \frac{N}{qL^A}
\quad\text{for all }1\le q<N.
\tag{G286.4}
\]
There is a trivial endpoint obstruction: if `q>N/2`, only `m=1` can occur, so
\[
S_q(N)=\Lambda(N-q).
\]
Taking `q=N-2` gives
\[
\boxed{S_{N-2}(N)=\Lambda(2)=\log2.}
\tag{G286.5}
\]
But the right side of (G286.4) is `O(L^{-A})`. Thus (G286.4) is false for every fixed `A>0` once `N` is large.

Even after restricting to a range where `N/q` is long, one must remember (G286.1): sufficiently uniform main-term asymptotics across `q` are a weighted-Goldbach theorem in disguise.

## 3. Selector-specific pointwise bounds: exact project implication, not standalone Goldbach implication

Route118 has
\[
\mathcal P_R(N)=\sum_q c_R(q)S_q(N),
\]
with
\[
\sum_q\frac{|c_R(q)|}{q}\ll (\log R)^2,
\]
all `2<=q<=R` annihilated, and the tail `q>Q_A` already arbitrary-log negligible.

Therefore a pointwise theorem on the *surviving selector family*
\[
|S_q(N)|\ll_A\frac{N}{qL^A}
\qquad(q=1\text{ or }R<q\le Q_A)
\tag{G286.6}
\]
would imply
\[
\sum_{q\le Q_A}|c_R(q)S_q(N)|
\ll_A \frac{N}{L^A}(\log R)^2
=o(N/L)
\]
for `A` chosen with one spare logarithm. Combined with Route118's high-`q` tail, this closes the reflected prime-selector face `P_R(N)`.

This implication is exact **inside the parent reduction**, but it is not by itself a standalone proof of Goldbach because Route116 only states that this is the unique surviving *nonboundary* face. Hence it must not be advertised as an exact logical equivalence with Goldbach.

The important hardness point is instead that (G286.6) unnecessarily asks for the isolated `q=1` atom separately, despite Route118 only needing the single signed `c_R` aggregate.

## 4. The q=1 atom is not literally Goldbach under the transfer identity

For `q=1`,
\[
S_1(N)=\sum_{m<N}\mu(m)\Lambda(N-m).
\tag{G286.7}
\]
Expanding `Lambda=mu*log`,
\[
\boxed{
S_1(N)=\sum_{dk+m=N}\mu(d)\mu(m)\log k.
}
\tag{G286.8}
\]
This is the naked two-Möbius affine object underlying Routes111/117/121 after the square-root collar is removed.

However, in the exact Goldbach reconstruction (G286.1), the coefficient of `S_1` is `log1=0`. Hence
\[
\boxed{\text{(G286.1) gives no direct implication from a bound for }S_1(N)\text{ alone to Goldbach.}}
\tag{G286.9}
\]
This is a useful anti-overclaim: the isolated `q=1` problem is a hard transformed fixed-target correlation, but calling a bare `S_1` estimate “equivalent to Goldbach” is not justified by the Möbius-inversion algebra.

## 5. Exact fixed-k slices of q=1 and the generalized-Chowla interface

For fixed `k>=2`, define the unweighted affine slice
\[
C_k(N;I):=\sum_{d\in I\atop kd<N}\mu(d)\mu(N-kd).
\tag{G286.10}
\]
A `k`-localizer applied to (G286.8) isolates
\[
(\log k)C_k(N;I).
\]
Thus any theorem for the hard `q=1` residual that is **uniform under localizers capable of isolating a fixed k** automatically proves the corresponding pointwise two-linear-form Möbius estimate.

For Route121's hard range one may take schematically
\[
I=(N^{1/2}L^{-B},\,(N-R)/k).
\]
For fixed `k`, this interval still has length `\asymp N`; the parent target `o(N/L)` therefore asks for a genuine sign saving, not an endpoint estimate.

### k=2 is an exact parity-restricted reflected two-Möbius correlation

Let `N=2M`. Then
\[
\mu(2r)=
\begin{cases}
-\mu(r),&r\text{ odd},\\
0,&r\text{ even}.
\end{cases}
\]
Therefore
\[
\boxed{
C_2(2M;I)
=-\sum_{d\in I\atop M-d\text{ odd}}\mu(d)\mu(M-d).
}
\tag{G286.11}
\]
This is exactly the parity-restricted reflected additive two-Möbius correlation noted in Route121.

It is a fixed-target two-affine-form / generalized-Chowla-type problem. But it is **not** literally the standard fixed-shift Chowla sum
\[
\sum_{n\le X}\mu(n)\mu(n+h),
\]
because in (G286.11) the second form is reflected (`M-d`) and the intercept `M` grows with the summation length. This distinction must be preserved.

### When a fixed-k formulation really does contain standard binary Chowla

Suppose somebody strengthens the Route117-style lemma to the sign-uniform affine statement
\[
\sum_{n\le X}\mu(n)\mu(H-kn)=o(X)
\tag{G286.12}
\]
uniformly for every fixed nonzero integer slope `k` **and** for intercepts `H` that may stay fixed while `X\to\infty`.

Then taking
\[
k=-1,\qquad H=h
\]
gives exactly
\[
\boxed{
\sum_{n\le X}\mu(n)\mu(n+h)=o(X),
}
\tag{G286.13}
\]
the binary fixed-shift Chowla statement for `mu`.

So a proof that claims the Route117 slice estimate is “insensitive to the sign of k” or “uniform for every fixed affine slope/intercept” must audit its intercept range. If fixed `H` is admitted, standard binary Chowla is literally a special case.

If the theorem requires `H\asymp X` (as Route117 naturally has with `H=N`), then this specialization is not legal, and one may only call the result generalized-Chowla-*strength*, not an implication to standard fixed-shift Chowla.

## 6. Localizer no-free-lunch restated as a theorem-interface blacklist

Route121 proves the selector support gap
\[
\operatorname{supp}c_R\subset\{1\}\cup(R,\infty).
\]
Therefore any ordinary smooth multiplicative `q` cutoff with `w(1)=1` and `w(q)=0` for `q>=R` isolates the `q=1` atom on the actual support.

Hence a proposed theorem of the form
\[
\sum_q w(q)c_R(q)\,\mathcal T_q(N)=o(N/L)
\tag{G286.14}
\]
uniformly over a standard localizer class that contains such a `w` **already contains a q=1 theorem**. If the same interface is also uniform under ordinary `k` localization after `Lambda=mu*log`, it contains (G286.10) for each fixed `k`.

Thus the genuinely weaker theorem target is the one fixed signed aggregate with the actual coefficient `c_R(q)`, with no localization-stability promise broad enough to span the atom selector.

This is an exact implication of the interface, not a lower bound saying cross-share cancellation cannot occur.

## 7. Absolute values / Cauchy ledger

For a fixed `k` slice of length `X\asymp N`, termwise absolute values give at best
\[
|C_k(N;I)|\le \#I\ll N.
\]
Cauchy gives the same scale:
\[
|C_k|\le \Big(\sum_{d\in I}\mu(d)^2\Big)^{1/2}
\Big(\sum_{d\in I}\mu(N-kd)^2\Big)^{1/2}
\ll N.
\]
The parent hard target after localization is `o(N/L)` (indeed a fixed `k` term carries the constant factor `log k`). Thus early absolute values/Cauchy lose at least the needed logarithmic saving and erase the only available two-sign cancellation.

For `S_q`, whose raw length is `X_q=N/q`, the trivial absolute-value scale is at least `O(X_qL)` because `Lambda<=L`. A proposed divisor-scale error `N/(qL^A)=X_qL^{-A}` requires a saving of `L^{A+1}` over that crude bound. Such a statement cannot come from norm bookkeeping alone.

## 8. Reusable blacklist

### BL-1 — “All-q zero-main arbitrary-log cancellation”
Do not assert
\[
|S_q(N)|\ll_A N/(qL^A)
\]
for all `q<N`. It is directly refuted by `q=N-2`, where `S_q(N)=log2`.

### BL-2 — “All-q divisor-scale asymptotic is routine BV”
A pointwise asymptotic for every `q` with error `O_A(N/(qL^A))`, plus summable explicit main terms, evaluates weighted Goldbach exactly by (G286.1). If the reconstructed main term is `>=cN/L^C`, it proves binary Goldbach for all sufficiently large even `N` by (G286.3). Treat such a theorem as Goldbach-strength, not as a standard distribution lemma.

### BL-3 — “Selector pointwise estimates for every surviving q are harmless”
They are sufficient but structurally stronger than Route118 needs. In particular they demand the isolated `q=1` fixed-target two-Möbius atom separately, whereas the intended theorem may exploit only the one fixed signed `c_R` aggregate.

### BL-4 — “Uniform smooth q-localization of the selector aggregate”
Because of the support gap `{1} union (R,infinity)`, standard localization that can separate the atom forces a standalone `q=1` theorem. If additionally stable under `k` localization it forces every fixed-`k` affine two-Möbius slice.

### BL-5 — “Route117 fixed-k theorem is just standard Chowla”
For positive fixed `k` and growing intercept `N`, it is a reflected affine/generalized-Chowla-type correlation, not literally standard fixed-shift Chowla. The exact implication to standard Chowla only appears if the claimed uniformity extends to signed slopes and permits a fixed intercept; then `k=-1,H=h` gives the standard sum exactly.

### BL-6 — “Cauchy after fixing k is enough”
It gives `O(N)` on a length-`\asymp N` slice, while the localized parent target is `o(N/L)`. It loses precisely the sign cancellation being sought.

## 9. Finite sanity checks (not used as proof)

A short local Python script (no files written) checked:

- (G286.1) at `N=20,30,50,64`, agreeing to floating-point roundoff;
- (G286.11) for `M=15,20,25`, with exact integer agreement.

The first attempt used unavailable `sympy`; it was rerun with elementary local factorization. These checks are only indexing/sign diagnostics.

## 10. Primary-source ledger

No external theorem is used in this child’s proved statements, so there is no external primary-source theorem to import or quote. The parent routes were used only for project definitions, certified reductions, and the precise theorem interfaces under audit. In particular:

- the maximal Möbius-BV theorem in Routes111/118 is **not** invoked here;
- the 2023/2026 polynomial-Möbius theorems discussed in Route122 are **not** invoked here;
- no claim here depends on an unverified source-level theorem statement.

## 11. Status

- Exact Goldbach transfer identity from the full `S_q` family: **proved_lemma**.
- Prime-power contamination bound and Goldbach transfer criterion: **proved_lemma**.
- Endpoint refutation of all-q zero-main divisor-scale cancellation: **refuted formulation**.
- `q=1` expansion and absence of a direct implication via the transfer identity: **proved algebra / negative certificate**.
- Fixed-`k` and `k=2` parity reductions: **proved_lemma**.
- Exact standard-Chowla embedding for sign-uniform slopes with fixed intercept allowed: **proved conditional interface implication**.
- Bare positive-`k`, growing-intercept slice implies standard Chowla: **NOT proved; do not claim**.
- Goldbach conjecture: **OPEN**.
