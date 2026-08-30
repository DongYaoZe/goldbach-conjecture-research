# G180 TRACE — Chapman–Mudgal versus Route090 determinant second moment

Date: 2026-08-30  
Durable child: `goldbach-g180-260829`  
Logical session: `s_1975135d50297cb869bb303f`  
Active run: `r_2d7694d863ce1e405b8c7ca0`

## 0. Session and protocol actions

A NEW Local Shell logical session was started and put in Goal mode for this child. The required durable binding was run from

`D:\Documents\tools\localshell-web-supervisor`

with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g180-260829 --session-id s_1975135d50297cb869bb303f
```

and returned

```text
goldbach-g180-260829 session=s_1975135d50297cb869bb303f
```

The Goal plan used five stages: bind; read sources; independent mathematical audit; write `TRACE.md`/`RESULT.md`; verify/hash/complete.

Hard constraints respected throughout:

- no Lean or lake command;
- no push;
- no destructive workspace operation;
- no writes outside `outputs/G180/`;
- no Goldbach-resolution claim.

## 1. Sources read before writing

Project sources:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G180.md`;
- Routes 088–094, including
  - `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`,
  - `synthesis/PARENT_ROUTE_089_BV_BC_root_bridge_to_high_high_parity.md`,
  - `synthesis/PARENT_ROUTE_090_high_high_short_factor_second_moment_target.md`, SHA-256 `7a01b322984d3dd808ff9b10e51e7f050031274813b412c5ed9716b9a79f0f2b`,
  - `synthesis/PARENT_ROUTE_091_zero_mode_two_variable_Selberg_kernel_candidate.md`,
  - `synthesis/PARENT_ROUTE_092_polylog_product_endpoint_removal_candidate.md`,
  - `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`,
  - `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`, SHA-256 `a13092bd1874f27eb0cc92c85f6f5d2c4167cc35493330597b47695a3e91524f`;
- `outputs/G165/{TRACE,RESULT}.md` through `outputs/G169/{TRACE,RESULT}.md`;
- G169 `RESULT.md` SHA-256 `609be6eff28b0e6ba3056bf9b2b75dba28d99ea7a5101ab34607059db59ab92a`.

Primary external source read directly through Local Shell browser:

- Jonathan Chapman and Akshat Mudgal, *Counting solutions to the quadratic determinant equation*, arXiv:2605.15434v1, 14 May 2026;
- primary HTML: `https://arxiv.org/html/2605.15434`;
- relevant portions read: abstract and theorem statements, proof ideas, Sections 2–8, especially Theorems 1.1 and 1.3, Lemmas 6.3 and 8.1, and the Section 8 proof split between difference-type and additive-type solutions.

Browser session used for the primary source: `6184025590514d8a855f87b7091ae15c`; page id `c7f3fd502ffb`.

## 2. Route090 normalization independently rechecked

The inherited high-high smooth box is

\[
a\asymp A,\quad c\asymp C,\quad b\asymp B,\quad d\asymp D,
\qquad AB\asymp CD\asymp N,
\]

with

\[
AC=N^{1+\delta},\qquad BD=N^{1-\delta}.
\]

For fixed `b,d`, put

\[
g=(b,d),\quad b=gb_0,\quad d=gd_0,\quad (b_0,d_0)=1.
\]

If `g\nmid N` there are no solutions. If `g|N`, one solution `(a_*,c_*)` generates all solutions by

\[
a=a_*+d_0t,\qquad c=c_*-b_0t.
\]

The support length is

\[
T_g\asymp \min(A/d_0,C/b_0)\asymp \frac{Ng}{BD}.
\]

For one gcd layer, `#(b,d)\ll BD/g^2`, so the diagonal is

\[
\ll (BD/g^2)T_g\asymp N/g,
\]

and the full trivial second moment is

\[
\ll (BD/g^2)T_g^2\asymp N^2/(BD).
\]

Thus the primitive beyond-root layer needs a factor `T_1\asymp N^\delta` beyond the trivial second moment. This agrees with G169 and was used as the quantitative filter.

## 3. Exact two-solution determinant identities

Take

\[
ba_1+dc_1=N,\qquad ba_2+dc_2=N.
\]

Define

\[
\Delta_{12}=a_1c_2-a_2c_1.
\]

First equation times `c_2` minus second equation times `c_1` gives

\[
b\Delta_{12}=N(c_2-c_1).
\]

First equation times `a_2` minus second equation times `a_1` gives

\[
d(c_1a_2-c_2a_1)=N(a_2-a_1),
\]

hence

\[
d\Delta_{12}=N(a_1-a_2).
\]

Subtracting the original equations and dividing by `g` gives

\[
b_0(a_1-a_2)+d_0(c_1-c_2)=0.
\]

Since `(b_0,d_0)=1`, there is an integer `k` such that

\[
a_1-a_2=d_0k,\qquad c_1-c_2=-b_0k.
\]

Therefore

\[
\boxed{\Delta_{12}=(N/g)k.}
\]

No sign correction was needed relative to the identities suggested in the task packet.

For `\Delta_{12}\ne0`, the same identities reconstruct the short coefficients:

\[
b=N(c_2-c_1)/\Delta_{12},\qquad d=N(a_1-a_2)/\Delta_{12}.
\]

This reconstruction formula became important: the Route family is a thin incidence subfamily of a determinant surface, not the full determinant surface.

## 4. Chapman–Mudgal theorem statements audited

Theorem 1.1 of arXiv:2605.15434v1 gives, for the full common cube of radius `X`,

\[
T(H,X)=\sigma_\infty(H/X^2)\mathfrak S_HX^2
+O_\varepsilon(X^{3/2+\varepsilon}).
\]

Theorem 1.3, with `Delta=H-X^2`, gives

\[
T(H,X)=\left(8/\zeta(2)-4\right)
\left(\sum_{r|H}1/r\right)X^2
+O_\varepsilon(X^{1+\varepsilon}+X^\varepsilon|\Delta|).
\]

Thus the square-root error occurs for `H=X^2+O(X)`.

The paper's proof outline and Section 8 were read to determine where the gain arises rather than treating Theorem 1.3 as a formal black box.

## 5. Critical source-level sign observation

Chapman–Mudgal split the signed determinant problem into positive additive-type and positive difference-type equations.

In Section 8, for determinant target `H=X^2+Delta`, the paper first bounds the positive difference-type solutions by an elementary divisor argument. It then says that it suffices to estimate the additive-type solutions. The improved sawtooth estimate uses the fact that, for the additive problem, the interval `I_u` at fixed modulus `u` has

\[
|I_u|=u+O(|\Delta|/(dX)).
\]

Lemma 8.1 completes this to a full residue interval modulo `u` and invokes Ramanujan sums.

The Route determinant quadruple, by contrast, is

\[
a_1c_2-a_2c_1=(N/g)k
\]

with all four variables positive. It is positive **difference-type**. Therefore the exact Ramanujan mechanism is not acting on the Route subfamily. This was the first decisive theorem-interface failure.

## 6. Radius/exponent audit

Set

\[
A=N^\alpha,\qquad C=N^\gamma,
\qquad s=\alpha+\gamma,
\qquad m=\max(\alpha,\gamma).
\]

A Chapman–Mudgal common radius containing the Route variables must satisfy

\[
X\asymp N^m
\]

up to fixed shell constants.

The determinant support is at most

\[
(N/g)T_g\asymp N^2/(BD)\asymp AC=N^s.
\]

For the special condition `H\asymp X^2` to be possible at exponent level, one needs

\[
s=2m,
\]

which is equivalent to `\alpha=\gamma`. If `|\alpha-\gamma|\ge\eta>0`, then `AC/X^2\ll N^{-\eta}` and `|H-X^2|\asymp X^2`; Theorem 1.3's special error degenerates to the trivial main scale.

Therefore the special regime cannot contain a relative-open two-dimensional factor box. At most it can touch the balanced locus.

## 7. Width of the special window in the Route displacement variable

On the balanced locus `A\asymp C\asymp X`,

\[
T_g\asymp gX^2/N.
\]

Since `H=(N/g)k`, the square-root window

\[
H=X^2+O(X)
\]

becomes

\[
k=gX^2/N+O(gX/N).
\]

But `g\le\min(B,D)` and `B,D\ll N/X` in this balanced high-high box. Hence

\[
gX/N=O(1).
\]

So the square-root window covers at most `O(1)` integer `k` values. In the primitive layer `g=1`, if `X=N^t` with `t<1`, the window width is `N^{t-1}=o(1)`.

For a genuine beyond-root symmetric box,

\[
t>1/2,\qquad T_1\asymp N^{2t-1}=N^\delta.
\]

Therefore the special window cannot control the full displacement family. Its center is itself on the scale `T_g`, i.e. an extremal-displacement region.

## 8. Fixed-shift count versus ambient determinant count

For one `g` and one admissible displacement `k`, the native Route incidence count is

\[
\#\{(b,d,\text{base point})\}
\ll (BD/g^2)T_g\asymp N/g.
\]

In the balanced case, the full determinant surface at one determinant has Chapman–Mudgal main scale `X^2`. Since

\[
X^2\asymp (N/g)T_g,
\]

using the ambient determinant count costs a factor `T_g` relative to the native fixed-shift family.

This is exactly the power that Route090 must save from the full second moment. Therefore the determinant embedding is quantitatively backwards if the common-slope/fixed-target restrictions are discarded.

The reconstruction formulas

\[
b=N(c_2-c_1)/\Delta_{12},\quad d=N(a_1-a_2)/\Delta_{12}
\]

identify the lost restrictions precisely: integrality, positivity, dyadic short-factor ranges, and a common fixed target select only a thin rational-slope subset of the ambient determinant surface.

## 9. Möbius-weight audit

The Route090 second moment expands with coefficient

\[
\mu(a_1)\mu(c_1)\mu(a_2)\mu(c_2)
\]

and smooth weights.

Chapman–Mudgal's count is unweighted. Their physical-space reduction counts unweighted points in an arithmetic progression by interval length plus sawtooth. In Lemma 8.1 the complete interval modulo `u` is summed with unit coefficients, producing a Ramanujan sum.

With four Möbius factors inserted, the corresponding complete residue interval is Möbius-weighted. The sum is no longer a Ramanujan sum. There is no theorem in the paper that supplies cancellation for this weighted affine family.

Taking absolute values is legal but erases all Möbius cancellation and returns to the `N^2/(BD)` trivial scale. The determinant `X^2` main is an auxiliary geometric main and cannot be subtracted from the signed Route second moment or inserted into Route085's unique global-major ledger.

## 10. Generic theorem check and epsilon condition

The generic Theorem 1.1 was also checked, not only the special theorem. Its error is `X^{3/2+epsilon}`, but an upper bound for an unweighted count still contains the `X^2` main.

For the symmetric beyond-root line `X=N^t`, `delta=2t-1>0`, one has

\[
X^2=N^{1+\delta}.
\]

Even if one chooses, for example, `epsilon=delta/100`, the main remains `N^{1+delta}` and cannot approach `N log^C N`. Thus the conditional epsilon audit in the packet is not triggered: there is no legally positive box whose power margin needs propagation.

## 11. Alternative repair attempts considered

1. **Swap pair order / determinant sign.** This changes the sign of `k` and the determinant but leaves the positive Route quadruple in difference-type geometry.
2. **Choose `X=sqrt(H)` for each displacement.** For bulk `|k|<T_g`, this radius is smaller than the actual base coordinates `a_i,c_i` in the shell, so the quadruple does not fit in the theorem's cube.
3. **Enlarge to the common cube.** Legal only for an absolute positive count; it introduces the `T_g` normalization loss and destroys dyadic incidence.
4. **Use the generic `X^{3/2}` error.** The positive `X^2` main cannot be discarded in the Möbius-weighted problem.
5. **Invoke the Section 8 Ramanujan completion directly.** It requires unit weights and the additive-type almost-complete residue interval; the Route subfamily has neither.
6. **Absorb outer `(b,d)` by determinant reconstruction.** The reconstruction is unique when integral, but Chapman–Mudgal does not count only quadruples satisfying those integrality/range restrictions. Dropping them causes the full missing-factor loss.

No repair produced diagonal-order second-moment control.

## 12. Final no-match certificate

No nonempty relative-open beyond-root factor box survives.

The independent failure chain is:

1. exact determinant reduction is valid;
2. common-radius special geometry forces exponent balance `alpha=gamma`;
3. even there `H=X^2+O(X)` corresponds to only `O(1)` displacement values;
4. the actual Route positive determinant equation is difference-type, whereas the paper's Ramanujan mechanism is additive-type;
5. the ambient determinant main overcounts the native fixed-shift family by `T_g`, exactly the missing Route090 factor;
6. the four Möbius signs prevent replacing that main by a theorem error or preserving the Ramanujan completion.

Therefore Chapman–Mudgal does not move the Route094 certified frontier.

## 13. Sharpened theorem interface suggested by the failure

A useful future theorem must keep the thin Route incidence and the Möbius weights. In native variables it should prove

\[
\sum_{b,d}|M_{b,d}(N)|^2\ll N\log^C N
\]

with the exact high-high supports and gcd layers.

A determinant version must retain simultaneously

\[
\Delta=a_1c_2-a_2c_1,
\quad b=N(c_2-c_1)/\Delta\in\mathbb Z_{>0},
\quad d=N(a_1-a_2)/\Delta\in\mathbb Z_{>0},
\]

with `b\asymp B,d\asymp D`, fixed target `N`, and coefficient

\[
\mu(a_1)\mu(c_1)\mu(a_2)\mu(c_2).
\]

A Chapman–Mudgal-like physical theorem would need Möbius-weighted complete-residue cancellation uniformly for the whole `|k|\ll T_g` family, not merely unweighted endpoint symmetry at `H=X^2+O(X)`.

## 14. Output state before completion

Files intentionally created by G180:

- `outputs/G180/TRACE.md`
- `outputs/G180/RESULT.md`

No other workspace path was modified by this child.

Final `RESULT.md` SHA-256 after read-back verification:

```text
114ad6c38394ed7340bae6a5eafed713c6ddedb09e424061202e214113751b80
```

Directory scope check found exactly `TRACE.md` and `RESULT.md` under `outputs/G180/`. This hash is the completion reference used for the durable child record.
