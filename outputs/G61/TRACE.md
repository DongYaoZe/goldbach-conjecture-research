# G61 TRACE — hostile audit of high-order HB binary/triple reduction

Date: 2026-08-29
Durable child: `goldbach-g61-260829`
Logical session: `s_f36a9e68ebfabd48c846bd19`

## Constraints

- Only task-local writes under `outputs/G61`.
- No Lean/lake.
- No push.
- Parent claims are treated as hypotheses until reconstructed from primary sources.

## 1. Inputs read

Read `00_RESEARCH_PROTOCOL.md`, `tasks/G61.md`, Routes 020/022/025/032/033/035/036/037/038/039, and G52/G55/G56/G57/G58/G59 RESULT files. Also inspected Route023 and Route040 after the pure-sector issue became relevant.

Primary archives read in place:

- `literature/lichtman_2309.08522_source.tar`, member `primesAPGold2.tex`.
- `literature/maynard_2006.08250_source.tar`, member `Uniform.tex`.

## 2. Primary-source facts recovered

### Lichtman

`proposition:DoubleDivisor` assumes `N1,N2 >= x^(3 epsilon)`, `N1 N2 M ~ x`, and

`Q <= (x/M)^(2/3-3 epsilon)`.

It sums absolute discrepancies over `q~Q`, has two *unweighted rough* explicit variables and an arbitrary divisor-bounded residual coefficient, and permits an extra `log n1`. It is not an individual-modulus theorem and is not the right unrestricted input for G61 j=2 unless roughness is imposed.

The displayed Heath--Brown identity has the usual cutoff `m_i <= 2 x^(1/k)` for arbitrary fixed `k`, but the source display uses `(-1)^j`; this is the known global-sign typo (standard sign `(-1)^(j-1)`). The size/cutoff geometry is unaffected.

### Maynard individual double-divisor lemma

`lmm:DoubleDivisor` states uniformly for every interval pair `I1,I2 subset [1,x]`, every `q <= x^(2/3-epsilon)`, and `(a,q)=1`,

`sum_{n1 n2 ~ x, n1 in I1, n2 in I2, n1 n2 = a (q)} 1`

minus the coprime mean is

`O_A(x/(q log^A x))`.

No lower bound on either individual interval length appears. This is the correct unrestricted j=2 input after fixing the small residual product.

### Maynard Triple

`prpstn:Triple` assumes `QR=x^(1/2+delta)`, `N1 N2 N3 M ~ x`, and

`M < min(R x^(-4 delta) log^(-C)x, Q^(1/2) x^(-2 delta) log^(-C)x)`.

The residual coefficient `alpha_m` may satisfy `|alpha_m| <= tau(m)^A`. The three displayed variables have arbitrary smooth `[1,2]` weights; there is no roughness hypothesis in the proposition. The outer modulus expression is

`sum_{q~Q} sum_{r~R} sup_{(a,qr)=1} |discrepancy| << x/log^A x`.

The proof explicitly says that if `min(N1,N2,N3) <= x^epsilon`, the proposition follows from Maynard's double-divisor lemma and partial summation. Thus tiny explicit variables are already included; they are not a hidden endpoint gap.

Maynard's `lmm:Partition` and `lmm:Separation` provide the required smooth localization / removal of product inequalities with only fixed polylogarithmic cost. The separation lemma explicitly allows O(1) inequalities of monomial-product form and handles polylogarithmically short variables value-by-value.

The paper notes that `prpstn:MainProp` and subsequent propositions do not require `delta>0`, so the root-adjacent `delta=o(1)` use is not blocked by sign of delta.

### Maynard four-factor and Zhang statements

Maynard explicitly writes that he is “still not able to handle the terms with four factors each of length `x^(1/4+O(delta))`” in the completely uniform setup.

`prpstn:Zhang` assumes `Q1 Q2=x^(1/2+delta)` and

`Q1^7 Q2^12 < x^(4-10 epsilon)`, `x^(2 delta+epsilon) Q1 < N < x^(1-epsilon)/Q1`.

For literal balanced semiprime factors `Q1=Q2=x^(1/4+o(1))`, the first left exponent tends to `19/4>4`, so the separated orientation is impossible. Bundling the semiprime into Q2 gives exponent 6>4; bundling into Q1 makes the N interval collapse at root scale (`N>x^(1/2+epsilon)` and `N<x^(1/2-epsilon)`). Hence no literal balanced-semiprime orientation survives.

## 3. First structural warning

Route039's high-order idea can genuinely make the *j=2 and j=3 labels* easy, but that alone does not imply that the first surviving four-long-factor geometry is uniquely quarter-balanced. In particular the old G58 exponent shape `(0.18,0.18,0.32,0.32)` can reappear legally in a `j=4` term with all four Möbius slots equal to 1. The next steps enumerate whether such non-quarter four-factor cells survive all sourced mechanisms, and distinguish this from exact cross-j compression (Routes023/040).

## 4. Exact threshold computations

Task-local `hb_threshold_audit.py` gives:

- j=2, residual `m=m1 m2` has exponent at most `2/K`; Maynard's individual binary-divisor lemma allows root modulus if
  `1/2+o(1) < (2/3-epsilon)(1-2/K)`.
  At zero epsilon this is equivalent to `K>8`. At K=9 the zero-epsilon ceiling is `14/27` and the theorem-epsilon allowance is still positive (`epsilon<1/42` before the root `o(1)`). At K=26 the ceiling is `8/13`, with fixed zero-epsilon margin `3/26` over `1/2`.
- j=3, at balanced semiprime modulus factors Q,R=`x^(1/4+o(1))`, Triple requires residual exponent `<1/8-o(1)`. Since the three HB Möbius slots multiply to at most `8 x^(3/K)`, the exact fixed-power threshold is `K>24`. K=25 has margin `1/200`; K=26 has margin `1/104`.
- Fixed binomial constants are harmless for fixed K: at K=26 `sum_{j>=1} binom(26,j)=2^26-1=67108863`. A naive full dyadic split has at most `log^(52) x` scale cells; all binary/Triple estimates allow arbitrary log-power saving, so the source exponent `A` is increased before localization.

`hb_identity_probe.py` checked the corrected-sign identity coefficientwise in the independent formal basis `{log p}` (prime valuations), with exact integer arithmetic. K=1,2,5,9,26 all returned zero failures on the tested complete ranges. This is a sanity check, not a substitute for the Heath--Brown identity theorem. A first floating-point implementation timed out / was numerically ill-conditioned at K=26 because the fixed binomial cancellation is large; it was replaced by the exact coefficientwise probe.

## 5. j=1 reconstruction

Fix `m1`. If `(a,q)=1` but `(m1,q)>1`, both the congruence indicator and coprime mean vanish exactly. Otherwise `n1` lies in one reduced residue class modulo q. For any interval J, each reduced residue class contains `|J|/q+O(1)` integers, and the average over all reduced residue classes has the same main term with O(1) endpoint error. Partial summation gives O(log x) with the HB `log n1` weight.

Summing over `m1 <= 2x^(1/K)` and all root-adjacent q in one dyadic block costs at most

`x^(1/K) * x^(1/2+o(1)) * log^O(1) x`.

For K=26 this is `x^(7/13+o(1))`, power-negligible against `x/log^A x`. No lower bound `N1 >> q` is actually needed; Route039's length comparison is sufficient but not necessary.

## 6. j=2 reconstruction and repairs

Collapse `m=m1m2`. On a fixed HB scale cell,

`|alpha_m| <= tau_2(m)` and `m <= 4x^(2/K)`.

For each fixed m with `(m,q)=1`, Maynard's individual `lmm:DoubleDivisor` is applied with local product scale `X ~ x/m` and residue `a m^{-1} mod q`. Its error is

`O_A(X/(q log^A X))`.

Summing over q~Q and then over residual m uses

`sum_{q~Q} 1/q = O(1)`, `sum_{m~M} tau_2(m)/m = log^O(1)x`,

so the complete error is `x/log^(A-O(1))x`. Prime-semiprime restriction and a Route006-type `log q` weight cost only another log. If `(m,q)>1`, the centered summand is identically zero for primitive a.

Sharp dyadic endpoints and the condition that the full product lie in the physical interval are removed by Maynard's `lmm:Separation` / interval subdivision. Signed residual coefficients are split into positive/negative parts exactly as Maynard does in his own applications. The HB `log n1` is handled by partial summation (or by writing `log n1=log N1+log(n1/N1)` after smoothing), costing one log.

Therefore the unrestricted j=2 coverage is verified with Maynard's individual lemma for every dyadic N1,N2 cell, including tiny N_i. Lichtman's `proposition:DoubleDivisor` is an optional rough-supported alternative only when its `N1,N2>=x^(3epsilon)` hypotheses are actually met; it should not be cited as the universal unrestricted input.

## 7. j=3 reconstruction and repairs

Collapse `m=m1m2m3`. On each scale cell `|alpha_m|<=tau_3(m)` and `m<=8x^(3/K)`. Maynard Triple directly admits such an arbitrary divisor-bounded residual coefficient.

At `Q=x^(1/4+eta_Q)`, `R=x^(1/4+eta_R)`, `delta=eta_Q+eta_R=o(1)`, Triple's two residual ceilings have exponent

`1/4 + eta_R - 4delta` and `1/8 + eta_Q/2 - 2delta`.

The second is limiting near the balanced root point and equals `1/8+o(1)`. K=26 has fixed margin `1/104`, so all root-adjacent o(1), fixed constants 8, and `log^C x` losses are absorbed for large x. K=25 also works (margin `1/200`); K=24 does not because the source condition is strict with a negative log power. Thus Route039's exact threshold `K>24` is correct.

Tiny N_i do not invalidate the proposition: its proof explicitly dispatches `min(N_i)<=x^epsilon` via Maynard's individual double-divisor lemma and partial summation. The HB log can remain on a smoothed explicit n-slot or be absorbed into the residual coefficient at a cost <=log x. Product localization is covered by `lmm:Partition` and `lmm:Separation`.

For modulus compatibility, the desired balanced prime-pair family is a subset of Maynard's outer sum over all integer q~Q,r~R. Any bounded coefficient and a weight `log(qr)` are dominated by `log x` times the nonnegative outer absolute-discrepancy sum. Hence no factorability of the modulus coefficient is needed here. The `sup_{(a,qr)=1}` is stronger than the fixed Goldbach residue once the nonprimitive sector is removed.

## 8. Primitive residue / prime-power split

The AP propositions require `(a,q)=1`. This is repaired before HB expansion. If `(a,q)>1` and a prime-weighted variable `n` satisfies `n=a (mod q)`, then every shared prime divides n. Thus a nonzero von Mangoldt weight forces n to be a power of that shared prime (apart from the isolated equality n=a). For balanced semiprime root moduli, a has only O(1) prime divisors in the quarter shell; proper prime powers are O(x^(1/2+o(1))) in total, and the equality n=a contributes at most the root-family size `x^(1/2+o(1))`. Divisor counting for q|n-a and the mean term adds only x^o(1)/polylog factors. This whole nonprimitive/prime-power sector is power-negligible and can be deleted before applying HB. Thus all j=1/2/3 theorem uses may assume primitive residue.

## 9. Low-effective-factor enumeration at K=26

Write t for the number of positive-fixed-power Möbius (`m`) slots and u for the number of positive-fixed-power unweighted (`n`) slots, with r=t+u the effective factor count. Subpower/unit slots are absorbed into the residual at x^o(1) cost.

For r<=4 the exact table in `hb_threshold_audit.txt` shows:

- u=1: direct Type-I; for r<=4 the residual m exponent is at most 3/26 and q plus residual exponent is at most 8/13<1.
- u=2: binary divisor; for r<=4 residual m exponent is at most 2/26 and the q ceiling is at least 8/13>1/2.
- u=3: Triple; for r<=4 residual m exponent is at most 1/26, leaving margin 9/104 to the 1/8 ceiling.
- u=0 and r<=4 cannot carry total size x, since four m slots have total exponent at most 4/26<1.
- Therefore every effective cell with r<=3 is covered, and every r=4 cell with t>=1 is covered.

The first effective-factor-count survivor is exactly the **pure four-n sector** `t=0,u=4`, after subpower slots are compressed. This supports the “four effective factors first” part of Route039.

## 10. Quarter-scale uniqueness is false

The pure four-n sector is not forced to have exponents `(1/4,1/4,1/4,1/4)`. `four_factor_survivor_audit.py` searched the exponent simplex while *generously granting* every original-variable subproduct as a legal Lichtman balanced-MainProp coefficient. It marks a cell covered if any of the following holds:

- one factor exponent >1/2 (direct Type-I);
- the smallest exponent <1/8 (absorb it into Triple residual);
- the two smallest exponents sum <1/4 (absorb them into a binary-divisor residual);
- any oriented subproduct enters the generous zero-slack Lichtman windows `(0,1/32)` or `(1/4,9/32)`.

Even under this over-generous test there are 609 sorted survivors on the 1/100 grid. In particular

`(0.18,0.18,0.32,0.32)`, `(0.20,0.20,0.30,0.30)`, and `(0.25,0.25,0.25,0.25)`

all survive. The G58-shaped relative-open box

`0.17<a,b<0.19`, `0.31<c,d<0.33`, `a+b+c+d=1`

has a fixed gap from all four tested mechanisms: singles/oriented subproducts lie in (.17,.19), (.31,.33), (.34,.38), or (.48,.50], none in the MainProp windows; min>1/8; the two smallest sum>.34; max<1/2.

Thus “four quarter-scale long factors are the first stable survivor” is too narrow. The correct statement is: **four unweighted long effective factors are the first stable factor-count layer, and the surviving layer contains an open non-quarter region.**

## 11. Cross-j stability of the non-quarter F4 layer

The pure-sector concern is not removed merely by saying “all m_i=1 terms cancel across j.” Route040's exact compression gives, for every K>=s, the coefficient of an ordered compressed s-tuple as

`A_{K,s}=sum_{j=s}^K (-1)^(j-1) binom(K,j) binom(j-1,s-1)=(-1)^(s-1)`.

The task-local exact-rational script reproduces this through s=8 at K=26. Hence the compressed four-effective-factor term has coefficient exactly `-1`, independent of K. Its F4 sum runs over *all* ordered `b1 b2 b3 b4=n`, `b_i>1`; the identity does not restrict them to quarter scale. The G58-shaped non-quarter box therefore reappears inside the order-stable F4 parity layer.

Route023's stronger pointwise cancellation on a fixed squarefree composite is not a license to delete F4 alone: it uses cancellation with the other F_s layers and, carried to completion, reconstructs Lambda. Route040 states this limitation explicitly.

## 12. Relation to Route033/037 and Route035

Route033/G56 can delete the part of a four-factor cell in which some factor exposes a suitable medium prime. Route037's independent all-gap sieve at r=4 still lands at only `x/log^(8/5-o(1))` after restoring the HB log and Route006 `log d`; it does not reach `o(x/log^2 x)`. This deficit is factor-count based and remains in the non-quarter F4 box.

Route035 deletes a different, much narrower object: the canonical ordered **physical Omega=4 prime-factor sector** with `d=p1p2>alpha`. Its physical ordering/high-divisor geometry itself forces all four prime factors into a quarter shell, after which a two-linear-form upper sieve wins the missing log. A generic HB/F4 variable is an arbitrary integer factor (and may be composite), so Route035 does not delete the full F4 parity layer, nor the non-quarter open box above.

## 13. Validation / task-local hygiene

Final task-local checks reran all three Python audits and compared stdout byte-for-byte at the line level with the captured `.txt` outputs. `python -m py_compile` succeeded for all scripts; the generated `__pycache__` was immediately removed so only deliberate reproducibility artifacts remain. A task-local obvious-secret regex scan returned no matches. `git status --short -- outputs/G61` shows only the untracked task-local output directory. No Lean/lake command was invoked and no Git push was performed.

One numerical implementation note is preserved for audit honesty: the first naive HB probe timed out, and a later floating-log version exhibited cancellation conditioning at K=26. The final checked probe avoids both issues by expanding every `log n` exactly into prime-valuation coefficients and using integer Dirichlet convolution; it returns zero exact failures through the stated complete finite test ranges.

## 14. Final RESULT hash

`RESULT.md` SHA-256:

`e3aa164fbb63d664cb1c317c922c8608079866002d0520f350f21178ce4e1774`

The same value is stored in `outputs/G61/RESULT.sha256` and is used as the durable child completion reference.
