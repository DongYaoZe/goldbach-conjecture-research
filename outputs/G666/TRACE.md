# G666 TRACE — hostile audit of target-sieved Möbius BV and Route326 H4 ratio integration

Date: 2026-08-31
Durable child: `goldbach-g666-260831`
Logical session: `s_b74a1eb8037f905ee8b004d1`

## 0. Scope / protocol

Task: `tasks/G666.md`, SHA-256 `34c76c37a89dadaa32a68322b694392d04a05b69a2c9bd06761fc3024fd5375b`.

Protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

The durable task was initially `QUEUED/open` with id `goldbach-g666-260831`. A new logical session was started, Goal mode was enabled, and the child was bound by

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g666-260831 --session-id s_b74a1eb8037f905ee8b004d1
```

which returned

```text
goldbach-g666-260831 session=s_b74a1eb8037f905ee8b004d1
```

Hard constraints observed: fixed adversarial target; no target averaging; no Lean/lake; no push; only `outputs/G666` is written.

A pre-write `git status --short` showed one unrelated pre-existing untracked path only:

```text
?? outputs/G669/
```

This is recorded so later scope validation does not misattribute it to G666.

## 1. Project inputs read

Directly read:

- `outputs/G644/RESULT.md`, SHA-256 `cb41b14c42060e5d262c3ac4b9760bbd047541cde021c97c7e67a06babf3cdfa`;
- `outputs/G644/TRACE.md`, SHA-256 `4ada6fa16422ec8dc35963354f83af2e3a99941d96f3ee16ca40aea96e1a236`;
- strict-blind independent `outputs/G654/RESULT.md`, SHA-256 `454e3ba55ed2bf8cdce1245051aa956742b4afd9f3024581ac40d766f9c36704`;
- `outputs/G654/TRACE.md`, SHA-256 `87e03a184de678981f35963354f83af2e3a99941d96f3ee16ca40aea96e1a236` as reported by the tool read in this run;
- `synthesis/PARENT_ROUTE_326_hostile_certified_H4_target_sieved_Mobius_BV_ratio_deletion.md`, SHA-256 `c7a2af0eec1a258f5303c278f8f6f4dd34a7a4739999321e4502f260906922c9`;
- `synthesis/PARENT_ROUTE_287_hostile_certified_repaired_H4_target_gcd_descent.md`, SHA-256 `dccb9b6be0a7a388bc705dc5f7a994d015877acdf9842264e341b52304e6aab5`;
- `outputs/G619/RESULT.md`, SHA-256 `3d4ac2fff7a1a21e1fdbac6501ee77a0703079526ca140e4e468207510d5ac67`.

Note: the G654 TRACE hash in the tool response was `87e03a184de678981f35963354f83af2e3a99941d96f3ee16ca40aea96e1a236`; it is retained here exactly as observed and will be rechecked before freeze if cited in RESULT.

## 2. Primary sources read directly

### 2.1 Granville--Shao 2018

Primary published copy already cached in the workspace:

`outputs/G654/sources/granville_shao_2018.pdf`

PDF SHA-256 (inherited independently from G654/G644 and matching both copies):

`c4a8ee0b92dd8e8071148369c4cd2b7223b0a43770dccb951e03007cf0d57f58`.

Extracted primary text:

`outputs/G654/sources/granville_shao_2018.txt`, SHA-256
`b319961ea350339cff5f9cb95c353011b9c1a242ed500dfac1c5a0afe0fbbfe0`.

Bibliography: Andrew Granville and Xuancheng Shao, *When Does the Bombieri--Vinogradov Theorem Hold for a Given Multiplicative Function?*, Forum of Mathematics, Sigma 6 (2018), e15, DOI `10.1017/fms.2018.14`.

The primary text was read around the definitions of `Delta`, the Bombieri--Vinogradov hypothesis, the Siegel--Walfisz criterion, the class `C`, and Theorem 2.1. The decisive exact points are:

1. `Delta(f,x;q,a)` is defined only for reduced `(a,q)=1` and subtracts the reduced-residue principal average.
2. The Siegel--Walfisz criterion is stated for **any** reduced `(a,q)=1`; it is not restricted to `q<=log^D x`.
3. Class `C` is the multiplicative class satisfying `|Lambda_f(n)|<=Lambda(n)`.
4. Immediately before Theorem 2.1 the paper says Theorem 1.1 is inconvenient when `f` depends on the current `x`, and Section 2 supplies uniform versions.
5. Theorem 2.1 fixes `A>=0`, `B>A+5`, `epsilon>0`, `gamma=2A+6+epsilon`, `Q=x^(1/2)(log x)^(-B)`, `y=x(log x)^(-gamma)`.
6. Its prime-supported hypothesis is required for **all** `X in [y,x]` and includes the exact denominator `(log x)^A log(x/y)`. This extra `log(x/y)` factor was suppressed in some project summaries and must be restored in a hostile theorem statement. It is harmless because `log(x/y)=gamma log log x` and the prime input is available with arbitrary fixed-log slack.
7. Its Siegel--Walfisz hypothesis is `|Delta(f,X;q,a)| << X/(log x)^(A+2B)` for every reduced `(a,q)=1`, all moduli `q`, and every `X in [x^(1/2),x]`.
8. The conclusion loses one logarithm: centered BV is `<<x/(log x)^(A-1)`.

The paper itself explicitly identifies the classical Bombieri--Vinogradov theorem with the BV hypothesis for `1_P`; this is the exact interface needed for the `-1_P` part of the target-sieved prime restriction.

Current publisher-status check on 2026-08-31: the Cambridge Core article page still lists the paper as the 2018 research article e15 under the same DOI. Targeted searches for corrigendum/correction/retraction returned the article/volume listing and no separate correction or retraction item. This is a current bibliographic check, not a mathematical proof.

### 2.2 Murty--Vatwani 2018

Primary cached copy:

`outputs/G654/sources/murty_vatwani_chowla.pdf`, SHA-256
`8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.

Extracted primary text was read around Proposition 3. The proposition states: for every `A>0` there is `B=B(A)>0` such that

\[
\sum_{q\le x^{1/2}(\log x)^{-B}}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{n\le y,\ n\equiv a(q)}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\]

Thus it is a bare-Möbius, all-residue, maximal-endpoint root-minus-logarithms BV theorem. In particular `q=1` supplies arbitrary-log maximal Mertens cancellation.

Current journal-status check on 2026-08-31: the Journal of the Ramanujan Mathematical Society volume 33(2) page continues to list the Murty--Vatwani article; a targeted correction/corrigendum search did not surface a separate correction item.

## 3. Exact theorem-hypothesis audit

### 3.1 `f_c` belongs to class `C` — PASS

Let

\[
f_c(n)=\mu(n)1_{(n,c)=1},\qquad c\ne0.
\]

At `p\nmid c`, the local Dirichlet factor is `1-p^{-s}`; at `p|c` it is `1`. Therefore for every `j>=1`

\[
\Lambda_{f_c}(p^j)=
\begin{cases}
-\log p,&p\nmid c,\\
0,&p|c.
\end{cases}
\]

Hence `|Lambda_{f_c}(n)|<=Lambda(n)` exactly. No dependence on the number of prime factors of `c` enters this class membership.

Classification: `proved_lemma / PASS`.

### 3.2 Exact target convolution — PASS

Define

\[
h_c(d)=1_{\{p|d\Rightarrow p|c\}}.
\]

Then

\[
\sum_d h_c(d)d^{-s}=\prod_{p|c}(1-p^{-s})^{-1}
\]

and therefore exactly

\[
\boxed{f_c=\mu*h_c.}
\]

This is the cancellation-preserving representation used below; no finite-depth inclusion--exclusion is used.

Classification: `proved_lemma / PASS`.

### 3.3 Uniform reciprocal mass and large-divisor tail — PASS

If the distinct target primes are `p_1<...<p_r`, then `p_j>=j+1` and `r<=log|c|/log2`. Thus for `|c|<=X^K`,

\[
\prod_{p|c}(1-p^{-1})^{-1}\le (\log X)^{O_K(1)}.
\]

For the tail choose `delta=1/loglog X` and `P_0=(log X)^2`. Rankin gives

\[
\sum_{d>X^{1/2}}h_c(d)/d
\le X^{-\delta/2}\prod_{p|c}(1-p^{-1+\delta})^{-1}.
\]

For `p<=P_0`, `p^delta<=e^2`, so the product costs a fixed log power. For `p>P_0`, the function `p^{-1+delta}` is decreasing and therefore

\[
p^{-1+\delta}\le P_0^{-1+\delta}=e^2(\log X)^{-2};
\]

polynomial target size permits only `O_K(log X/loglog X)` such target primes. Hence the large-prime Euler factor is `exp(o_K(1))`. The total tail is

\[
\ll_K \exp\!\left(-\frac{\log X}{2\log\log X}\right)(\log X)^{O_K(1)},
\]

which beats every fixed negative power of `log X`.

This recheck found no sign reversal in the monotonicity used in G644/G654: `p^{-1+delta}` decreases for large `X` because `delta<1`.

Classification: `proved_lemma / PASS`.

### 3.4 Target-uniform raw Mertens — PASS

From `f_c=mu*h_c`,

\[
\sum_{n\le X}f_c(n)=\sum_{d\le X}h_c(d)M(X/d).
\]

For `d<=sqrt X`, the inner length is `>=sqrt X`, so Murty--Vatwani Proposition 3 at modulus `1`, applied at the **inner scale** `X/d`, gives arbitrary-log Mertens cancellation with `log(X/d)asymp log X`. Summing costs only the reciprocal target mass. For `d>sqrt X`, use `|M(X/d)|<=X/d` and the super-log tail. Thus, for every fixed `R,K`,

\[
\boxed{\sum_{n\le X}\mu(n)1_{(n,c)=1}\ll_{K,R}X(\log X)^{-R}}
\]

uniformly for `|c|<=X^K`.

Classification: `proved_lemma`, literature-dependent through Murty--Vatwani / PASS.

### 3.5 Full Siegel--Walfisz range — PASS

For `(q,c)=1`, every `d` with `h_c(d)=1` is invertible modulo `q`; both the progression and the reduced principal term convolve exactly, giving

\[
\Delta(f_c,X;q,a)=\sum_{d\le X}h_c(d)\Delta(\mu,X/d;q,a\bar d).
\]

Fix a desired SW exponent `R` and then a fixed `D` large enough.

- If `q<=(log X)^D` and `d<=sqrt X`, then `q` lies far inside the Murty--Vatwani root-minus-log range at the inner scale `X/d>=sqrt X`. Proposition 3 bounds each raw residue sum; averaging raw reduced residues does not enlarge the bound, so the centered `Delta(mu,...)` is arbitrary-log small. The reciprocal target mass is only a fixed log power.
- The `d>sqrt X` tail is super-log small.
- If `(q,c)>1`, remove from `c` every prime dividing `q`, obtaining `c^(q)`. On a reduced residue and in the reduced principal average all integers are already coprime to `q`, hence `Delta(f_c,X;q,a)=Delta(f_{c^(q)},X;q,a)` exactly.
- If `q>(log X)^D`, use only `|f_c|<=1`:
  \[
  |\Delta(f_c,X;q,a)|\ll X/q+1+X/\varphi(q).
  \]
  The elementary `phi(q)>=sqrt(q/2)` makes this `O(X(log X)^(-R))` when `D>2R+O(1)`.

Therefore the **all-modulus** Siegel--Walfisz hypothesis of Granville--Shao Theorem 2.1 is verified uniformly for polynomial-size target `c`.

Classification: `proved_lemma / PASS`.

### 3.6 Prime-supported BV — PASS, with one statement repair

On primes,

\[
f_c1_P=-1_P+e_c,\qquad e_c(p)=1_{p|c}.
\]

The primary Granville--Shao paper explicitly identifies the classical prime Bombieri--Vinogradov theorem with their BV hypothesis for `1_P`. For the target spike,

\[
\sum_{q\le Q}\max_{(a,q)=1}|\Delta(e_c,X;q,a)|
\ll Q\omega(c)+\omega(c)\sum_{q\le Q}1/\varphi(q).
\]

Since `omega(c)<<_K log x`, this is `x^(1/2)(log x)^{O_K(1)}` and hence fixed-power smaller than the required near-`x` scale for every `X>=y=x(log x)^(-gamma)`.

The exact Granville--Shao hypothesis has denominator

\[
(\log x)^A\log(x/y),
\]

not merely `(log x)^A`. Classical prime BV can be requested with one or more extra fixed logarithms; since `log(x/y)=gamma loglog x`, this requirement is still met. Also the same global `Q=x^(1/2)L^{-B}` must fit the prime-BV root range at the shortest `X=y`; this costs a fixed `gamma/2+O(1)` increase in `B`.

Thus the hypothesis is valid, but parent statements should retain or explicitly budget the `log(x/y)` factor.

Classification: theorem attachment `PASS`; wording/budget `REPAIR`.

### 3.7 Granville--Shao Theorem 2.1 application — PASS

The paper's explicit motivation and theorem formulation confirm that the current-scale multiplicative function may depend on the chosen `x`; there is no hidden requirement that one fixed `f` work at all scales. Once the class-C, prime-supported BV and full SW hypotheses above are verified uniformly in polynomial `c`, Theorem 2.1 yields centered root-minus-fixed-log BV. The output loses one log, so the final desired exponent is obtained by choosing a larger internal `A`.

No target average is introduced.

Classification: `literature + proved hypothesis verification / PASS`.

## 4. A small strengthening: raw BV does not actually need `(q,c)=1`

G644/G654 stated their final raw maximal theorem with `(q,c)=1` because that is the H4 geometry. The hostile audit shows the restriction is unnecessary at the theorem level.

Granville--Shao already gives centered BV for all `q` and reduced residues. For **any** `q`, not necessarily coprime to `c`, the principal reduced-residue sum satisfies

\[
\sum_{n\le X,(n,q)=1}f_c(n)
=
\sum_{n\le X}\mu(n)1_{(n,cq)=1}.
\]

This is just the target-Mertens sum with enlarged polynomial target `cq`; in the BV range `q<=X^(1/2)` one has `|cq|<=X^{K+1/2}`. Therefore the principal term is arbitrary-log small uniformly, and summing it with `1/phi(q)` costs only a fixed logarithmic power.

Thus one obtains the stronger raw fixed-endpoint theorem over **all** moduli `q<=X^(1/2)L^{-B}`, still only for reduced residues. Endpoint maximalization below preserves this strengthening.

Classification: `proved strengthening`.

## 5. Endpoint maximalization — PASS

The Granville--Shao conclusion is fixed-endpoint. For final endpoint maximum, choose a fixed `M` larger than the final error budget and grid `[xL^{-M},x]` with mesh `H=xL^{-M}`.

- Small endpoints `z<=xL^{-M}` contribute absolutely at most
  \[
  \sum_{q\le Q}(z/q+1)\ll xL^{-M+1}+x^{1/2}.
  \]
- There are only `O(L^M)` gridpoints. At every gridpoint `t>=xL^{-M}`, the same physical target remains polynomial in `t` after replacing the target exponent by one fixed larger exponent (for instance `2K+2` for large `x`), and the physical modulus range fits the theorem at scale `t` after a fixed `M/2+O(1)` increase in `B`.
- Apply the raw fixed-endpoint theorem at all gridpoints with `M` additional requested logs, then sum over gridpoints.
- The interval between a point and its preceding gridpoint has length at most `H` and is handled by the same absolute `H/q+1` count.

No moving epsilon is used.

Statement repair: the final modulus exponent should be written as depending not only on the requested accuracy and target polynomiality exponent but also on any fixed endpoint/smoothness budget used to form the maximal/weighted corollary.

Classification: `proved_lemma / PASS with dependency clarification`.

## 6. Smooth-weight compatibility — PASS

For

\[
S_{q,r}(z)=\sum_{n\le z,n\equiv r(q)}f_c(n),
\]

Abel summation gives

\[
\left|\sum_{n\equiv r(q)}f_c(n)W_q(n)\right|
\le \max_z|S_{q,r}(z)|\,\bigl(2\|W_q\|_\infty+\operatorname{Var}(W_q)\bigr).
\]

Hence any inherited H4 family with fixed

\[
\|W_q\|_\infty+\operatorname{Var}(W_q)\le (\log x)^C
\]

costs only `C+O(1)` requested logs. G619's audited descended logarithm, Mellin phase `|tau|<=L^D`, and physical localizer have exactly a fixed-polylogarithmic variation budget after the already-recorded seminorm enlargement.

This proves compatibility for the **actual legal H4 smooth class**. It should not be rhetorically broadened to weights with an unfixed or subpower variation budget.

Classification: `proved_lemma / PASS`.

## 7. Target polynomiality at every H4 descended scale — PASS with fixed-cell/fixed-eta quantifier

The exact target selector in G619 is the original

\[
(n_2,c)=1,
\]

so the target in the BV theorem is `c`, not merely `c_2`.

On one strict macroscopic H4 cell,

\[
Y=N^{\delta+o(1)},\qquad \delta>0,
\]

and balance gives `c\asymp aY` with the inherited slope `a=N^{o(1)}`. For every fixed `epsilon_0>0`, eventually `a<=Y^{epsilon_0}`, so

\[
|c|\ll Y^{1+\epsilon_0}.
\]

After the already-certified large-target-gcd deletion, fix `eta<1` and retain `de<Y^eta`. Then the descended Möbius scale

\[
x_{d,e}\asymp Y/(de)\gg Y^{1-\eta},
\]

so

\[
|c|\ll x_{d,e}^{K_{\eta,\epsilon_0}}
\]

with one fixed exponent, e.g.

\[
K_{\eta,\epsilon_0}>(1+\epsilon_0)/(1-\eta).
\]

At endpoint gridpoints `t>=x_{d,e}L^{-M}`, increase this once more by a fixed amount. Therefore the theorem is uniform across **all retained `(d,e)` states of that fixed cell and fixed eta**.

Quantifier repair: `B` is not claimed uniform over an uncontrolled family in which `eta->1` or the macroscopic exponent `delta->0`; it may depend on the fixed polynomiality exponent induced by the chosen cell/eta.

Classification: `proved scale lemma / PASS with quantifier repair`.

## 8. Reduced residue — PASS

G619 gives on every populated state

\[
(E_1,c)=1,\qquad(a,E_1)=1,\qquad c_2|c.
\]

The Möbius progression is

\[
n_2\equiv c_2\bar a\pmod{E_1}.
\]

Since `(c_2,E_1)=1`, this residue is reduced. This is exactly the residue class admitted by Granville--Shao.

The all-`q` strengthening in Section 4 does not eliminate the need for a reduced residue; it only shows that theorem-level coprimality `(q,c)=1` was not necessary.

Classification: `inherited proved lemma / PASS`.

## 9. Route326 ratio inequality — exact recomputation

On a descended state, up to fixed dyadic constants,

\[
q\asymp E_0/d,\qquad x\asymp Y/(de).
\]

The source theorem applies once the physical modulus lies under the root-minus-log range. After absorbing the fixed dyadic constants by one fixed increase in `B`, the route condition is

\[
\boxed{
\frac{E_0}{d}
\le
\left(\frac{Y}{de}\right)^{1/2}
\left(\log\frac{Y}{de}\right)^{-B}.
}
\]

Squaring gives

\[
\frac{E_0^2}{d^2}
\le
\frac{Y}{de}
\left(\log\frac{Y}{de}\right)^{-2B}.
\]

Multiplying by `d^2` and rearranging gives exactly

\[
\boxed{
\frac d e
\ge
\frac{E_0^2}{Y}
\left(\log\frac{Y}{de}\right)^{2B}.
}
\]

There is no missing factor `de`, no reciprocal reversal, and no exponent error.

On `de<Y^eta` in a fixed strict macroscopic cell, `log(Y/(de))\asymp log Y\asymp log N`, so the parent may replace the local logarithm by `log N` only after changing a fixed exponent/constant. The exact theorem-facing form should retain `log(Y/(de))`.

Classification: `proved algebra / PASS`.

## 10. Complete `(d,e)` restoration — PASS

For a fixed state, after charging the fixed H4 smooth budget, the BV error has natural scale

\[
\frac{Y}{de}L^{-R}.
\]

The deterministic state family satisfies `d|c`, `e|c/d`, hence

\[
\sum_{d|c}\sum_{e|c/d}\frac1{de}
\le
\left(\sum_{r|c}\frac1r\right)^2
\le(1+\log|c|)^2.
\]

Thus complete state restoration costs at most two crude fixed logarithms. It does **not** require `tau(c)`, `N^epsilon`, or a generic `N^{o(1)}` against an arbitrary-log saving.

The inherited subpower slope is used only to establish a fixed polynomial relation between `c` and the descended theorem scale; it is not multiplied into the analytic error.

Classification: `proved restoration / PASS`.

## 11. Final audit verdict

No fatal source or exponent defect was found in the G644/G654 positive component theorem. The hostile result is:

- theorem substance: **PASS**;
- source-exact statement/budget dependencies: **REPAIR** in two places (restore the `log(x/y)` factor in the prime-supported hypothesis; state the dependence of the final `B` on fixed target-polynomiality / endpoint / smoothness budgets and, in H4, on the fixed cell/eta through that polynomiality exponent);
- theorem-level raw modulus restriction `(q,c)=1`: can actually be **strengthened away** for reduced residues by using target `cq` in the principal term;
- Route326 ratio algebra and complete H4 state restoration: **PASS**;
- complementary states failing the ratio gate: **OPEN**;
- whole H4: **OPEN**;
- binary Goldbach: **OPEN**.

No target averaging was used. No physical Möbius/kappa/root-number sign was reused after a positive norm. No whole-route closure is claimed.
