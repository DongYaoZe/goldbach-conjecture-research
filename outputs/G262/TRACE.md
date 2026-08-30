# G262 TRACE — Heath--Brown identity attack B (hostile duplicate)

Date: 2026-08-30
Durable child: `goldbach-g262-260830`
Logical session: `s_e3071b42cd3584dd6db420d1`
Session run: `r_ccbdf3aaf471ecfc720b4678`

## Scope / isolation

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G262.md`.
- Read the cited parent material needed for the fixed-target context: Parent Routes 111, 120, 121 and G116/G117/G118/G120/G121/G122 notes.
- Did **not** read `outputs/G261/RESULT.md` or `outputs/G261/TRACE.md` (nor any G261 result content).
- No Lean/lake command. No push.
- Project writes for this child are restricted to `outputs/G262/`.

## Primary source read

D. R. Heath-Brown, “Prime Numbers in Short Intervals and a Generalized Vaughan Identity,” *Canadian Journal of Mathematics* 34 (1982), 1365–1377, DOI 10.4153/CJM-1982-095-9.

Primary PDF checked at printed pp. 1367–1368:

- Lemma 1, equation (6): the generalized Vaughan/Heath--Brown identity.
- If `X^k >= x`, the residual term contributes no coefficient for `n<=x`.
- After dyadic splitting, equation (8) gives `O((log x)^(2k))` sums with `2k` product variables, one logarithmic variable, `k` short Möbius variables, and `2N_i<=X` on the short Möbius side.
- The source explicitly says some intervals may contain only the integer `1`.
- Printed p. 1368 explains regrouping into long-variable (Type-I-like) or bilinear forms; it does not supply cancellation for an arbitrary fixed-reflection weight.
- Printed p. 1370, Lemma 2, records the fixed-order divisor bounds used in the coefficient-size audit.

For `mu_X(n)=mu(n) 1_{n<=X}`, coefficient extraction gives, for `n<=x` and `X^k>=x`,

`Lambda = sum_{j=1}^k (-1)^(j-1) binom(k,j) (log * 1^{*(j-1)} * mu_X^{*j})`.

I independently sanity-checked this exact sign convention for `k=3`, `X=10`, all `2<=n<=1000`; maximum floating error was `9.1e-13`, with no failures. For composite examples the individual `j` pieces are large and cancel, e.g.

- `n=286`: pieces approximately `2.07944, -8.31777, +6.23832`, total `0`;
- `n=385`: pieces approximately `-7.19369, +14.38737, -7.19369`, total `0`.

This finite computation is only an algebra sanity check, not number-theoretic evidence.

## Exact fixed-target substitution

For the q=1 selector atom define

`C_1(N)=sum_{1<=m<N} mu(m) Lambda(N-m)`.

Writing `n=N-m` and inserting Heath--Brown gives exact multilinear terms

`sum (log b) mu(d_1)...mu(d_j) mu(N-b r_1...r_{j-1} d_1...d_j)`, 

with every `d_i<=X`. The target `N` remains inside the final reflected Möbius factor. No average over `N` appears.

For fixed `q`, the corresponding weight is

`f_{N,q}(n)=1_{n == N (mod q)} mu((N-n)/q)`;

a Heath--Brown block is therefore a product-variable sum with the joint coefficient

`1_{P == N (mod q)} mu((N-P)/q)`.

Again, `q` and `N` are fixed. Route121 moreover permits ordinary localizers to isolate the actual `q=1` atom, so an argument uniform under such localization must handle this fixed-target case.

## Hidden degenerate HB cell

Take the source identity with `k=3`, `X=(N-1)^(1/3)` and the `j=3` term. The source explicitly permits singleton-1 intervals for short variables. Choose

- logarithmic variable `n_1=2` (the dyadic interval `(1,2]`),
- short Möbius variables `n_4=n_5=n_6=1`,
- unrestricted variables `n_2=r`, `n_3=s` on dyadic intervals of lengths `U,V` with `U,V asymp sqrt(N)` and `2rs<N` throughout the box.

This legitimate individual HB cell is

`H_N(U,V)=(log 2) sum_{r~U} sum_{s~V} mu(N-2rs)`.

There are `asymp UV asymp N` pairs and the coefficients are exactly bounded by `log 2`. Hence termwise absolute values give only `O(N)`, already a full logarithm too weak for the required `o(N/log N)` (and a uniform per-cell triangle strategy must also pay the `O(log^(2k) N)` block count).

This is not asserted to be large. It is a theorem-interface obstruction: an independent-block HB strategy must actually prove cancellation in this fixed-N bilinear-polynomial Möbius sum.

## Cauchy / diagonal audit

For `H=sum_{r~U,s~V} mu(N-2rs)`, Cauchy in `r` gives

`|H|^2 <= U sum_{s1,s2} sum_{r~U} mu(N-2rs1) mu(N-2rs2)`.

The diagonal `s1=s2` contributes at most `U^2 V` to the right side, i.e. a bound `U sqrt(V)` for `H`. In the balanced box `U~V~sqrt(N)`, this is `N^(3/4)`, safely below `N/log N`. Thus the diagonal is **not** the primary obstruction here.

The missing input is the off-diagonal family

`sum_{r~U} mu(N-2s1 r) mu(N-2s2 r),  s1 != s2`.

For the two affine forms the determinant is

`2 N (s2-s1)`.

Hence a usable two-point Möbius theorem would have to be uniform while this discriminant varies with both the fixed target `N` and `s1-s2`, and while the coefficients `s_i` themselves grow with `N`. The audited parent Route122 explicitly does not provide such a legal every-fixed-target theorem.

## GCD degeneration audit

For a general fixed product factor `C`, put `g=(C,N)`.

- If `g` is not squarefree, then `mu(N-Cuv)=0` identically because a square divides every value.
- If `g` is squarefree, write `N=gN_0`, `C=gC_0`. Exactly

`mu(N-Cuv)=mu(g) mu(N_0-C_0uv) 1_{(g,N_0-C_0uv)=1}`.

Thus nonprimitive/common-factor geometry does not in general make a cell negligible; it either kills it for a square factor or reduces it to the same fixed-target shape with a local coprimality selector.

For the especially relevant even-target factor `C=2`,

`mu(N-2d)=-mu(N/2-d) 1_{N/2-d odd}`.

This is exactly why Parent Route121's smooth-localized `q=1`, fixed logarithmic divisor `k=2` slice becomes

`-(log 2) sum_{Q_BV<d<N/2} mu(d) mu(N/2-d) 1_{N/2-d odd}`,

rather than disappearing as a nonprimitive error.

## Coefficient norm ledger

In a dyadic Heath--Brown block, after grouping some product variables into `u` and the rest into `v`, the separated coefficients before the reflected factor satisfy fixed-order divisor bounds:

- side containing the logarithm: `|alpha_u| <= (log N) d_{2k}(u)`;
- other side: `|beta_v| <= d_{2k}(v)`.

Using Heath--Brown's fixed-order divisor estimates (Lemma 2, p. 1370), for fixed `k` these imply schematically

- `||alpha||_1 <= U (log N)^{O_k(1)}`,
- `||beta||_1 <= V (log N)^{O_k(1)}`,
- `||alpha||_2 <= U^{1/2+eps}(log N)^{O_k(1)}`,
- `||beta||_2 <= V^{1/2+eps}(log N)^{O_k(1)}`,

for every fixed `eps>0`.

So coefficient norms are not the hidden catastrophe; they are divisor-bounded. But they also supply no cancellation. The joint factor `mu(N-uv)` remains outside the separated coefficients.

## Short-variable / k-parameter audit

With fixed identity order `k` and the standard `X=N^(1/k)`, every Heath--Brown Möbius variable is short (`<=X`), but:

1. products of several short variables can exceed the square-root BV level;
2. the unrestricted zeta variables can be long;
3. grouping them leaves `mu(N-uv)` coupled to both sides;
4. if the inner grouped coefficient is a genuine divisor convolution, ordinary one-variable Möbius progression control does not automatically accept it as a bounded-variation weight.

Taking `k=k(N)` growing is not a free repair. The source decomposition has `O((log N)^(2k))` blocks, binomial constants and divisor orders depend on `k`, and the fixed-`k` coefficient estimates cease to give a fixed logarithmic ledger. Any growing-`k` implementation would need a new uniform-in-`k` proof and enough saving to pay that enlarged family.

## The recombination dichotomy

There are two qualitatively different uses of the identity.

1. **Estimate HB cells separately (or after coarse Type I/II grouping).** Then legitimate cells such as `H_N(U,V)` remain, and Cauchy leads to fixed-target two-Möbius off-diagonals. HB itself supplies no theorem for them.
2. **Retain exact cross-j/cell cancellation.** Composite-support cells can indeed cancel very strongly; this is built into the identity (the finite sanity examples above illustrate it). But the full exact recombination simply reconstructs `Lambda` and therefore the original q=1 prime--Möbius correlation. Parent Route121 then exposes, after the already-proved Type-I collar, the fixed `k=2` affine two-Möbius slice.

Thus the identity is a change of coordinates, not a new averaging source.

## Bottom-line trace classification

- Heath--Brown identity/source interface: verified from primary source.
- Exact fixed-N preservation under the identity: proved algebraically.
- Existence of degenerate balanced HB cells: proved from the `j=k=3` term plus the source's singleton-1 allowance.
- Coefficient norm issue: benign/divisor-bounded, not a saving mechanism.
- Cauchy diagonal: not fatal in balanced cells; off-diagonal is the real missing theorem.
- Common-gcd degeneracy: exact reduction above; not automatically negligible.
- Blockwise HB closure to `o(N/log N)`: not established; first obstruction is a fixed-target polynomial/two-Möbius correlation.
- Exact recombination closure: returns the q=1 prime--Möbius/two-Möbius core.
- Goldbach: OPEN.

## Additional elementary identity sanity check

Before freezing RESULT, 5000 random finite cases checked the exact gcd reduction `mu(N-Cuv)` against the squarefree-`gcd(C,N)` formula, and all even `N<200`, `1<=d<N/2` checked `mu(N-2d)=-mu(N/2-d)1_{N/2-d odd}`. All passed. This is only a finite check of the displayed elementary identities.

## Final freeze / write-scope audit

- RESULT frozen SHA-256: `ebb48519beab9ff85aa73b77cb7c3a9cc6bf48a7578fe3853ab94c24978f3e2a`.
- Post-freeze recomputation matches `RESULT.sha256`.
- Final child-owned file set: `TRACE.md`, `RESULT.md`, `RESULT.sha256`.
- Every Goldbach-workspace write script in this session resolved and asserted its destination parent as `outputs/G262`; no shared synthesis/audit/task file was written.
- The only write outside the Goldbach workspace was the explicitly required LWS durable-session binding in `D:\Documents\tools\localshell-web-supervisor`.
- No Lean/lake command was run. No git push was run. No destructive git/workspace command was run.
- `RESULT.md` was not modified after the digest above was computed.
