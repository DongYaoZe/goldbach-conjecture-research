# G315 TRACE

Date: 2026-08-30
Durable child: `goldbach-g315-260830`
Logical session: `s_61701fa6e4ebfc3574ef7cab`
Run: `r_55c32a379935ee32f9d52ef9`

## Scope discipline

- Read `tasks/G315.md` first.
- Read `00_RESEARCH_PROTOCOL.md`.
- Read parent synthesis Routes116–126 as current project context.
- Did **not** read any sibling task `RESULT.md` or `TRACE.md`.
- Primary-source TeX was read from local source copies already present in the project tree; these are source artifacts, not sibling conclusions.
- No Lean/lake commands were run.
- No push was run.
- Before writing, `outputs/G315` was absent and restricted `git status -- outputs/G315` was empty.

## Primary sources inspected

1. Matthiesen–Teräväinen–Wang, `outputs/G257/sources/mtw/main.tex`, *Quantitative asymptotics for polynomial patterns in the primes*.
   - The Möbius polynomial-pattern theorem in the introduction.
   - Proposition 3.1 / `prop:GVNT3`, including coefficient hypotheses, normalization and proof.
   - Proposition 4.1 / `prop:leng`, quantitative ordinary `U^k` uniformity of Möbius.
   - Explicit remark that the quantitative generalized-von-Neumann proposition is not published in a multivariate-parameter form.
2. Kravitz–Kuca–Leng, `outputs/G258/sources/kkl/concatenation-revision.tex`, *Quantitative concatenation for polynomial box norms*.
   - Theorem `T: single box norm bound simplified` (first main theorem).
   - The full growing-coefficient theorem `T: single box norm bound`.
   - The exact independent-base normalization and the one-scalar-parameter translation architecture.
3. James Leng, `outputs/G290/sources/leng_2312.10772/Final_Version.tex`, *Efficient Equidistribution of Nilsequences*.
   - Theorem `t:mobiusuniformity` (cited as Theorem 6 by MTW).
4. Tao–Teräväinen, source tree `outputs/G290/sources/tt_2107.02158`, *Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions*.
   - Main quantitative Gowers statements, Siegel model, `siegel-uniform`, and one-dimensional nilsequence orthogonality architecture.
5. MRSTT short-interval source was inspected for context, but no MRSTT theorem is needed in the final argument.

## Mathematical exploration

### A. Start from the actual fixed fiber

The target block is
\[
C=\sum_{a\in I_A,b\in I_B}\mu(a)\mu(N-ab)W(a,b),
\]
with fixed even `N`. Rather than change variables to a residue progression immediately, define
\[
G(a,b)=W(a,b)\mu(N-ab).
\]
This preserves all available two-dimensional internal averaging.

### B. Two exact Cauchy steps

Normalize to averages. With `|mu(a)|<=1`, Cauchy in `a`, then Cauchy after expanding the `b` pair, gives
\[
|E_{a,b}\mu(a)G(a,b)|^4
\le E_{a_0,a_1,b_0,b_1}
G(a_0,b_0)\overline{G(a_0,b_1)}
\overline{G(a_1,b_0)}G(a_1,b_1).
\]
This is exactly a rectangular box norm. The crucial point is that the first Möbius sign has been discarded by Cauchy, so the remaining arithmetic theorem must make the pullback `mu(N-ab)` box-uniform.

### C. Identify the polynomial corner

For `P(a,b)=N-ab`,
\[
P(a,b)+P(a+h,b+k)-P(a,b+k)-P(a+h,b)=-hk.
\]
Thus the four Möbius arguments in the box norm are not an additive parallelogram. Ordinary `U^2(mu)` does not measure them. Higher PET generates a multivariate polynomial system but does not create an independent common-shift average.

### D. Test the most dangerous anisotropic cell

If the `b`-interval is the singleton `{2}`, the rectangular box norm is exactly the `L^2` norm of `mu(N-2a)`. For `N=2M`, `mu(2(M-a))^2` is the indicator that `M-a` is odd squarefree. Inclusion–exclusion gives density `4/pi^2`, hence box norm `2/pi+o(1)` on a long central interval. So the raw box norm is not small even though ordinary Gowers norms of Möbius are small. This disproves any uniform all-box bridge from fixed-fiber box norm to ordinary `U^k(mu)` with only logarithmic losses.

### E. Literal MTW substitution

MTW Proposition 3.1 averages both a common shift `n` of length about `M^d` and a polynomial parameter `m` of length `M`, normalized by `M^(d+1)`. If the common shift is pinned to one Goldbach target with a singleton weight, the desired fixed-shift sum loses a factor `M^d` when the theorem is unnormalized. This is polynomial, so arbitrary-log `U^k` savings cannot repair it.

There is a second mismatch if one freezes `b` and writes the shift polynomial as `-b m`: on balanced cells the leading coefficient is comparable to the parameter length, while Proposition 3.1 requires it to be at most a small power `M^eta`.

### F. Literal KKL substitution

KKL sums an independent ambient base `x` and a scalar polynomial parameter `z`. If the base is forced to one point by a delta weight, the normalized density parameter must satisfy `delta <= M^(-D)`. Their theorem requires `M >= C delta^(-C)` (or, in the full theorem, `K >= C delta^(-C)`), which then fails for large `M`. So singleton localization of the base is not a legal route to a pointwise fixed target.

Structurally, `N-ab` is also not a translation `x+p(z)` with `p` independent of `x`: whichever of `a,b` is treated as the base, the other multiplies it.

### G. Quantitative target

After normalizing the local logarithmic weight by `ell_B=1+log(2B)`, the exact block inequality is
\[
|C|\ll ell_B AB ||G||_Box.
\]
At most `O(L^2)` relevant dyadic cells and `AB<=N` show that a uniform `L^-5` box bound is comfortably sufficient for `o(N/L)`. Thus the logarithmic strength of MTW Proposition 4.1 would be enough if the correct fixed-fiber norm bridge existed with only polylogarithmic losses. It does not.

## First exact obstruction frozen

The first exact obstruction is **norm/interface mismatch, not a log-power deficit**:

- legal two-variable Cauchy produces a fixed-`N` four-Möbius rectangle box norm;
- published arithmetic uniformity controls one-dimensional additive Gowers norms after an independent dense shift average;
- pinning that shift/base causes a polynomial normalization loss;
- a uniform direct bridge is actually false in the singleton `b=2` sector.

The strongest reusable output is therefore the fixed-fiber box lemma plus the anisotropic no-go and the balanced-only theorem target recorded in `RESULT.md`.

## Finalization

- RESULT SHA-256: `a11b1baec78f21eb148baf4a816bde85ed1753c6c4af6b25589a93597873710e`
- RESULT frozen read-only after hashing.
- Restricted workspace status showed only `outputs/G315/RESULT.md`, `TRACE.md`, and after hashing `RESULT.sha256` as this child's files.
- Durable completion reference: `sha256:a11b1baec78f21eb148baf4a816bde85ed1753c6c4af6b25589a93597873710e`

