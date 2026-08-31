# G644 TRACE — target-sieved Möbius BV repair audit trail

Date: 2026-08-31
Durable child: `goldbach-g644-260831`
Logical session: `s_f975aece7fe1ef4cf5d92afb`
Goal plan: `3d31d1cf18384fb4999771a14093ebfc`

## 0. Scope and task discipline

Task: `tasks/G644.md`.

Objective: repair the exact H4 source interface isolated by G619/Route287 by proving, if source-legal, a root-minus-fixed-logarithms Bombieri--Vinogradov theorem for

\[
f_c(n)=\mu(n)1_{(n,c)=1}
\]

uniformly for one fixed adversarial polynomial-size target `c`, with endpoint maxima and fixed-polylog smooth-weight compatibility. No target averaging. A generic `N^o(1)` or `tau(c)` loss is forbidden in the arbitrary-log deletion.

Child scope was obeyed: all writes are under `outputs/G644`. No Lean/lake command and no push were used.

The durable child was explicitly bound to the recovered original logical session by

```text
python -m lws child-bind-session goldbach-g644-260831 --session-id s_f975aece7fe1ef4cf5d92afb
```

which returned

```text
goldbach-g644-260831 session=s_f975aece7fe1ef4cf5d92afb
```

## 1. Controlling project inputs

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256
  `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G644.md`, SHA-256
  `5fd7ac3406f31aa76bc277d3cc7d67bd1e0f2dd0a1d8227eed4e6e635ba3a238`;
- `outputs/G619/RESULT.md`, SHA-256
  `3d4ac2fff7a1a21e1fdbac6501ee77a0703079526ca140e4e468207510d5ac67`;
- `synthesis/PARENT_ROUTE_287_hostile_certified_repaired_H4_target_gcd_descent.md`, SHA-256
  `dccb9b6be0a7a388bc705dc5f7a994d015877acdf9842264e341b52304e6aab5`.

G619 supplies the exact descendant

\[
k_2E_1+an_2=c_2,
\]

with

\[
(E_1,c)=1,
\qquad
(a,E_1)=1,
\qquad
(n_2,c)=1,
\]

and scales

\[
q\asymp E_0/d,
\qquad
x_{d,e}\asymp Y/(de).
\]

The source gap is therefore exactly the target-sieved Möbius progression, not a bare Möbius progression.

## 2. Primary sources inspected

### 2.1 Granville--Shao 2018

Cached primary PDF:

`outputs/G644/sources/granville_shao_2018.pdf`

SHA-256:

`c4a8ee0b92dd8e8071148369c4cd2b7223b0a43770dccb951e03007cf0d57f58`.

Text extraction SHA-256:

`b319961ea350339cff5f9cb95c353011b9c1a242ed500dfac1c5a0afe0fbbfe0`.

Bibliography: Andrew Granville and Xuancheng Shao, *When Does the Bombieri--Vinogradov Theorem Hold for a Given Multiplicative Function?*, Forum of Mathematics, Sigma 6 (2018), e15, DOI 10.1017/fms.2018.14.

Direct visual inspection of the published PDF verified two points that were decisive:

1. immediately before the uniform section, the authors state that Theorem 1.1 is of little use when `f` depends on the current `x`, and that Section 2 gives uniform versions;
2. Theorem 2.1 is exactly such a uniform version. It takes
   \[
   Q=x^{1/2}(\log x)^{-B},
   \qquad B>A+5,
   \]
   assumes prime-supported BV for `f 1_P` on `y<=X<=x`, plus a full Siegel--Walfisz bound
   \[
   |\Delta(f,X;q,a)|\ll X(\log x)^{-A-2B}
   \]
   for every reduced `(a,q)=1` and every modulus `q`, for `x^(1/2)<=X<=x`, and concludes centered BV with one fixed logarithm lost.

The unrestricted `q` quantifier in the Siegel--Walfisz hypothesis was visually checked from the theorem page; it is not a polylogarithmic-modulus-only condition.

### 2.2 Murty--Vatwani 2018

Cached primary PDF:

`outputs/G644/sources/murty_vatwani_chowla.pdf`

SHA-256:

`8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.

Text extraction SHA-256:

`3fcda2c3e936d66ae4280565d9fc0783b6a41a21f2a721dfc15c872fe28acf61`.

Bibliography: M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111--123.

Proposition 3 was read directly. It states a maximal-endpoint, all-residue Bombieri--Vinogradov theorem for bare Möbius:

\[
\sum_{q\le x^{1/2}(\log x)^{-B}}
\max_{a\pmod q}\max_{y\le x}
\left|
\sum_{\substack{n\le y\\n\equiv a\pmod q}}\mu(n)
\right|
\ll_A x(\log x)^{-A}.
\]

This is the fixed-sequence cancellation input used in the final convolution proof.

### 2.3 Siebert--Wolke 1971

Primary scan pages cached:

- p.327 SHA-256 `bbad1fc0c440ff778b9a8c44959871e865ae77896152558893c466eecf327e89`;
- p.328 SHA-256 `b814b2a9bf385a45635133ba9b719282d3214776da958a103175e3c4f37f409e`;
- p.329 SHA-256 `98170d251ca3643030c88246e0b4dd236540a67fdf3c0130dee3dd1d21179473`;
- p.330 SHA-256 `95094d9b03240301f9b617821639775b5e0724995d9879a9a982add24b68a7a4`;
- p.331 SHA-256 `d12aba158129484df5e0e6054a8c2d07b197cb6eb440f05fd99312b073eeb888`.

Bibliography: Hartmut Siebert and Dieter Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), 327--341.

The hostile source check confirmed G619's objection. Printed p.329 states `Satz 1a` with the target condition

\[
\omega(m)\le A_1\log\log x.
\]

Printed p.330 bounds the target Euler product through a divisor-type fixed-log estimate. Thus that intermediate theorem cannot simply be promoted to arbitrary polynomial-size adversarial targets.

## 3. First attempted repair and why it was not frozen

The first positive attempt was to adapt the Siebert--Wolke small-modulus contour directly to

\[
F_c(s,\chi)=L(s,\chi)^{-1}
\prod_{\substack{p\mid c\\p\nmid q}}
(1-\chi(p)p^{-s})^{-1}.
\]

A preliminary split of target primes suggested that on a standard zero-free contour near `Re(s)=1` the extra product can be held to a fixed logarithmic power when `|c|<=x^K`.

This was deliberately **not** used as the final proof. Inspection of the later Siebert--Wolke proof pages showed that their target factor enters Riesz/complex-integral stages where the printed proof is organized for the sparse-target hypothesis. Re-running the entire exceptional-character and contour bookkeeping would introduce avoidable source risk.

Verdict on this attempt: useful diagnostic, superseded. No final claim depends on a new Siebert--Wolke contour theorem.

## 4. Discovery of the uniform modern interface

Granville--Shao Theorem 2.1 solved the principal uniformity architecture: it is explicitly designed for a multiplicative function that may depend on the current scale `x`.

For

\[
f_c(n)=\mu(n)1_{(n,c)=1},
\]

local Euler factors show

\[
|\Lambda_{f_c}(n)|\le\Lambda(n),
\]

so `f_c` lies in Granville--Shao's class `C` uniformly.

The theorem then reduces the task to two inputs:

1. prime-supported BV for `f_c 1_P`;
2. a target-uniform full Siegel--Walfisz criterion for `f_c`.

The first is easy because

\[
f_c(p)=-1+1_{p\mid c}.
\]

Classical prime BV handles `-1_P`; the target spike has only `omega(c)` terms and contributes at most `x^(1/2)` times a fixed logarithmic factor, far below the required `X log^{-A}x` scale on the Granville--Shao range `X>=x log^{-gamma}x`.

## 5. Exact convolution repair of the Siegel--Walfisz input

The decisive exact identity is

\[
\boxed{f_c=\mu*h_c},
\]

where

\[
h_c(d)=1_{\{\text{all prime divisors of }d\text{ divide }c\}}.
\]

The Dirichlet series of `h_c` is

\[
\prod_{p\mid c}(1-p^{-s})^{-1},
\]

so the convolution identity is exact.

### 5.1 Fixed-log reciprocal mass

Let the distinct target primes be `p_1<...<p_r`. Then `p_j>=j+1`, and polynomial target size gives `r<<_K log X`. Therefore

\[
\log\prod_{p\mid c}(1-p^{-1})^{-1}
\ll 1+\sum_{j\le r}p_j^{-1}
\ll 1+\log(r+1),
\]

hence the deliberately crude but sufficient bound

\[
\sum_d h_c(d)/d\ll_K(\log X)^2.
\]

No prime number theorem is needed for this positive estimate.

### 5.2 Super-log Rankin tail

With

\[
\delta=1/\log\log X,
\qquad
P_0=(\log X)^2,
\]

Rankin gives

\[
\sum_{d>X^{1/2}}\frac{h_c(d)}d
\le
X^{-\delta/2}
\prod_{p\mid c}(1-p^{-1+\delta})^{-1}.
\]

The small target primes contribute only `(log X)^O(1)` by the ordinary harmonic sum bound. For target primes above `P_0`, polynomial target size bounds their number by

\[
O_K(\log X/\log\log X),
\]

while each Euler increment is `O((log X)^-2)`. Thus

\[
\sum_{d>X^{1/2}}\frac{h_c(d)}d
\ll_K
\exp\!\left(-\frac{\log X}{2\log\log X}\right)
(\log X)^{O(1)}.
\]

This beats every fixed negative power of `log X`.

### 5.3 Raw target-Mertens

From convolution,

\[
\sum_{n\le X}f_c(n)
=
\sum_{d\le X}h_c(d)
\sum_{m\le X/d}\mu(m).
\]

For `d<=X^(1/2)`, the inner length is at least `X^(1/2)`, so Murty--Vatwani Proposition 3 at modulus `1`, with arbitrarily many requested logarithms, applies. Summation over `d` costs only the fixed reciprocal mass above. The large-`d` tail is handled absolutely by Rankin.

Hence, uniformly for `|c|<=X^K`, every fixed `R` has

\[
\sum_{n\le X}\mu(n)1_{(n,c)=1}
\ll_{K,R}X(\log X)^{-R}.
\]

### 5.4 Correction of a draft mistake

An earlier draft attempted to control the centered-to-raw principal term by applying the centered discrepancy lemma at modulus `q=1`. That is wrong because

\[
\Delta(f,X;1,0)=0
\]

identically. This was caught before freezing.

The final argument uses the **separately proved raw target-Mertens estimate** above. This correction is reflected in final `RESULT.md` Section 6.

### 5.5 Full all-modulus Siegel--Walfisz

For `(q,c)=1`, convolution gives the exact centered identity

\[
\Delta(f_c,X;q,a)
=
\sum_{d\le X}h_c(d)
\Delta(\mu,X/d;q,a\bar d).
\]

For `q<=(log X)^D`, the `d<=X^(1/2)` terms are controlled by Murty--Vatwani Proposition 3 because each inner scale is at least `X^(1/2)` and every fixed polylogarithmic modulus is deep inside its root-minus-log range. The reciprocal target mass costs only fixed logs. The `d>X^(1/2)` terms are super-logarithmically small by Rankin.

If `(q,c)>1`, remove from `c` the target primes that divide `q`. On every term relevant to a reduced residue and to the reduced-residue principal average, `(n,q)=1`, so the centered discrepancy is unchanged. The resulting target is coprime to `q` and no larger than the original target.

For `q>(log X)^D`, use only `|f_c|<=1`:

\[
|\Delta(f_c,X;q,a)|
\ll X/q+1+X/\varphi(q).
\]

The elementary bound

\[
\varphi(q)\ge\sqrt{q/2}
\]

follows factor by factor from

\[
\varphi(q)^2/q
=
\prod_{p^v\Vert q}p^{v-2}(p-1)^2.
\]

Choosing fixed `D>2R+6` proves the full all-modulus Siegel--Walfisz criterion with arbitrary fixed logarithmic saving.

No exceptional-zero contour is needed in this final proof.

## 6. Granville--Shao attachment

For the master scale `x`, Granville--Shao requires its SW input for `x^(1/2)<=X<=x`. If `|c|<=x^K`, then throughout that range

\[
|c|\le X^{2K},
\]

and `log X` is comparable with `log x`; thus the local lemma applies uniformly with fixed exponent `2K`.

The prime-supported hypothesis is classical prime BV plus the finite target-prime spike. Choosing the final modulus logarithm exponent large enough also keeps the physical master range

\[
Q=x^{1/2}(\log x)^{-B}
\]

inside the classical prime-BV range at every `X>=x(log x)^(-gamma)`.

Granville--Shao then gives centered target-sieved BV at the fixed endpoint.

## 7. Centered-to-raw conversion

The final theorem is restricted to `(q,c)=1`, which is exactly the H4 physical situation.

For such `q`,

\[
\sum_{\substack{n\le x\\(n,q)=1}}f_c(n)
=
\sum_{n\le x}\mu(n)1_{(n,cq)=1}.
\]

Since `q<=x^(1/2)` and `|c|<=x^K`, the enlarged target `cq` is still polynomial-size: `|cq|<=x^(K+1/2)`. The raw target-Mertens lemma therefore makes the principal term arbitrarily log-small uniformly in `q`. Summing its `1/phi(q)` factor costs only a fixed logarithmic power.

This converts centered Granville--Shao BV to a raw fixed-endpoint target-sieved BV theorem.

## 8. Endpoint maximum and smooth weights

A fixed logarithmic grid upgrades the fixed endpoint to

\[
\max_{z\le x}.
\]

Choose `H=x(log x)^(-M)` with fixed `M` larger than the desired final accuracy. Endpoints below `H` are trivial. There are at most `(log x)^M` gridpoints above `H`; at each such point the same physical modulus range lies within the local root range after increasing the final modulus-log exponent by the fixed amount `M/2+O(1)`. Between gridpoints, the interval contribution is bounded by

\[
x(\log x)^{-M+1}+x^{1/2}.
\]

Abel summation then allows any `q`-dependent weight supported in `[1,x]` with

\[
\|W_q\|_\infty+\operatorname{Var}(W_q)
\le(\log x)^C
\]

at the cost of requesting `C+O(1)` extra logarithms.

G619 has already certified that the actual descended H4 logarithm, material Mellin phase on `|tau|<=L^D`, and localizer live in such a fixed-polylog smooth class.

## 9. H4 polynomiality and ratio map

On a strict macroscopic H4 cell,

\[
Y=N^{\delta+o(1)}
\]

with fixed `delta>0`, and the H4 balance gives

\[
c\asymp aY,
\qquad a=N^{o(1)}.
\]

On the already certified survivor `de<Y^eta`,

\[
x_{d,e}=Y/(de)>Y^{1-\eta}.
\]

For any fixed small `epsilon>0`, eventually `a<=Y^epsilon`; hence

\[
|c|\ll x_{d,e}^{(1+\epsilon)/(1-\eta)}.
\]

Thus one fixed polynomiality exponent works for all retained descended states. The inherited `N^o(1)` is used only to verify fixed polynomiality; it is not inserted into the logarithmic error ledger.

G619 gives

\[
q\asymp E_0/d,
\qquad x=x_{d,e}\asymp Y/(de),
\qquad(E_1,c)=1,
\]

and a reduced residue. Fixed dyadic constants in `q asymp E_0/d` are absorbed by increasing the final modulus logarithm exponent by one.

Therefore all states satisfying

\[
\frac{E_0}{d}
\le
\left(\frac{Y}{de}\right)^{1/2}
\left(\log\frac{Y}{de}\right)^{-B}
\]

are arbitrary-log negligible. Algebraically this is

\[
\frac de
\ge
\frac{E_0^2}{Y}
\left(\log\frac{Y}{de}\right)^{2B}.
\]

Complete deterministic `(d,e)` restoration costs only

\[
\sum_{d|c}\sum_{e|c/d}\frac1{de}
\le
\left(\sum_{r|c}\frac1r\right)^2
\le(1+\log|c|)^2.
\]

No `tau(c)` and no generic `N^o(1)` are paid against a logarithmic saving.

## 10. Naive inclusion--exclusion no-go

The exact convolution is useful only because the entire `h_c` family is retained and its large-`d` tail is controlled by Rankin. A fixed polylogarithmic truncation does not work.

For the adversarial polynomial target

\[
c=\prod_{(\log x)/2<p\le\log x}p,
\]

the classical Chebyshev prime-counting bounds give `log c=Theta(log x)` and `>>log x/log log x` target primes in the interval. Products of `J+1` target primes exceed `(log x)^J`, while the reciprocal mass of those products is `>>(log log x)^(-(J+1))`, not an arbitrary negative power of `log x`. Thus fixed-depth absolute inclusion--exclusion / Bonferroni truncation cannot produce the needed theorem. This preserves G619's strategic no-go while separating it from the successful full convolution argument.

## 11. Final classification

The final result is classified as

**POSITIVE CANDIDATE COMPONENT THEOREM / Route287 source repair.**

What is proved from stated inputs:

- `f_c` belongs uniformly to Granville--Shao class `C`;
- target-uniform raw Mertens and full SW for polynomial-size `c` via exact convolution and bare Möbius BV;
- target-prime spike is harmless in the prime-supported BV hypothesis;
- Granville--Shao gives centered root-minus-fixed-log BV;
- separate raw target-Mertens converts centered to raw on `(q,c)=1`;
- fixed-log endpoint maximalization and Abel smooth-weight compatibility;
- H4 polynomiality on every strict `de<Y^eta` macroscopic cell;
- unconditional deletion of the Route287 states satisfying the ratio/root gate.

What is not proved:

- states failing the ratio gate;
- complete punctured H4;
- binary Goldbach.

Because this changes the Route287 frontier by a new positive theorem attachment, an independent hostile duplicate is recommended before the parent calls it hostile-certified.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

## 12. Freeze and validation record

Pre-freeze authored-file validation:

- `RESULT.md`: strict UTF-8, no BOM, no disallowed control bytes, no trailing whitespace;
- `TRACE.md`: strict UTF-8, no BOM, no disallowed control bytes, no trailing whitespace;
- no `TODO`, `FIXME`, `PLACEHOLDER`, or `TBD` marker in authored artifacts;
- all explicit `(644.*)` equation references in `RESULT.md` resolve to an existing equation tag;
- required candidate verdict and explicit `Goldbach remains OPEN` marker present;
- secret scan of `outputs/G644/**` returned zero findings;
- scoped git status before freeze: `?? outputs/G644/`; unrelated sibling `?? outputs/G650/` was observed outside scope and not touched.

Temporary PNG renders made solely to inspect Granville--Shao pages 3--5 were removed before freeze; the primary PDF/text and original Siebert--Wolke scan pages remain cached.

`RESULT.md` was set read-only and hashed:

```text
cb41b14c42060e5d262c3ac4b9760bbd047541cde021c97c7e67a06babf3cdfa  RESULT.md
```

The same line was written to `outputs/G644/RESULT.sha256`.

Durable completion response is appended below after `child-complete` succeeds.

### Durable completion

`child-complete` returned:

```json
{
  "child_task_id": "goldbach-g644-260831",
  "durable_task_status": "completed",
  "completion_ref": "outputs/G644/RESULT.md#sha256=cb41b14c42060e5d262c3ac4b9760bbd047541cde021c97c7e67a06babf3cdfa",
  "generation": 0,
  "protocol_revision": 1,
  "legacy_task_state": "COMPLETED"
}
```
