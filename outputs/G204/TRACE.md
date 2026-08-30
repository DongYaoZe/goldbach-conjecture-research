# G204 TRACE — constructive absolute upper-sieve attack on the balanced-semiprime cell

Date: 2026-08-30
Durable child: `goldbach-g204-260830`
Logical session: `s_179f8eb8921708f953a7e0d3`
Scope: only the physical cell
\[
q_1q_2 b+p_1p_2d=N,
\]
with `q_i,p_i` prime in fixed compact multiplicative intervals of scale `N^(t/2)`, `b,d` in smooth fixed-share intervals of scale `N^(1-t)`, and
\[
\frac{17}{33}<t<\frac9{17}.
\]
No Lean/lake command was run. No push was performed. All writes are confined to `outputs/G204`.

## 1. Mandatory project reading

Read independently before the attack:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G204.md`;
- `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`;
- `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`;
- `synthesis/PARENT_ROUTE_098_balanced_semiprime_residual.md`;
- `tasks/G187.md`, `outputs/G187/RESULT.md`;
- `tasks/G188.md`, `outputs/G188/RESULT.md`.

The relevant inherited facts are only used as context: Route097 covers a factorable arithmetic subsector but misses balanced semiprimes; Route098 identifies the present cell as a robust residual; Route093 forbids deleting a partial arithmetic zero mode. G204 is different: it asks whether the **entire positive physical cell** is already small enough by an absolute upper bound, without first subtracting a principal term.

## 2. Independent sieve-source check

I separately checked standard sieve interfaces rather than treating the parent synthesis as a sieve theorem.

Primary/expository sources inspected:

1. H. Diamond, H. Halberstam, H.-E. Richert, *Combinatorial sieves of dimension exceeding one*, J. Number Theory 28 (1988), 306–346, DOI `10.1016/0022-314X(88)90046-7`. This is a genuine higher-dimensional sieve source: the sieve dimension is meaningful only after a sifting sequence and a level/remainder estimate have been supplied.
2. J. Friedlander, H. Iwaniec, *Asymptotic sieve for primes*, Ann. of Math. 148 (1998), 1041–1065, arXiv `math/9811186`. This explicitly identifies the classical parity obstruction and the need for extra bilinear information when ordinary sieve axioms are insufficient.
3. H. Iwaniec, *Sieve Methods*, ICM Helsinki proceedings (1978), especially the discussion of Chen-style switching: switching can turn an unusable direct sieve remainder into a tractable one, but does not create a missing distribution theorem for free.

I also checked a modern Selberg-sieve formulation to make sure the formal implication is correct: in dimension `kappa`, a power level plus an accumulated remainder of the required size gives the expected `(log D)^(-kappa)` upper bound. The issue below is therefore not a mysterious bad DHR constant; it is failure to supply the needed level/remainder for the fixed-target product hypersurface.

## 3. Notation and fixed-share normalization

Write
\[
Q=N^{t/2},\qquad A=Q^2=N^t,\qquad B=N^{1-t}.
\]
All prime intervals have lengths comparable to `Q`; both additive-share intervals have lengths comparable to `B`. Fixed compact multiplicative constants are suppressed in `\ll` notation.

The smooth fixed-share factors are bounded. Also
\[
\log b\asymp\log d\asymp\log N,
\]
so it suffices to bound the **unweighted number of labelled representations** by `o(N/log^3 N)` in order to obtain the requested weighted `o(N/log N)`.

The random-density prediction is stronger:
\[
\#\mathcal R_{\rm expected}\asymp \frac{N}{(\log N)^4},
\qquad
\sum \log b\log d\asymp \frac{N}{(\log N)^2}.
\]
But this prediction may not be assumed.

## 4. Formal sieve dimension is four — but that alone proves nothing

If one forgets the product geometry and just asks for small-prime divisibility of the four coordinates `q1,q2,p1,p2`, the generic local sieve dimension is `4`.

For a small prime `ell` not dividing `N`, over `F_ell` the congruence
\[
x_1x_2b+y_1y_2d=N
\]
has about `ell^5` solutions, while the solutions with all four prime coordinates nonzero have proportion
\[
1-\frac4\ell+O(\ell^{-2}).
\]
Hence the formal Euler product is of dimension four. If one had a genuine level statement of the shape
\[
A(\mathbf r)
 =X\,g_N(\mathbf r)+R(\mathbf r),
\qquad
\sum_{r_1r_2r_3r_4\le D}|R(\mathbf r)|\ll_A X(\log N)^{-A}
\]
for some `D=N^delta`, then a 4-dimensional Selberg/DHR upper sieve would give four prime logarithms. With `X` of natural size `N`, the physical weighted cell would then be `\ll N/log^2 N` up to harmless local factors.

This is only a **conditional sieve template**. Establishing the displayed distribution statement for the exact equation is already a bilinear/product-progression problem. The standard upper sieve consumes such a theorem; it does not prove it.

Primes dividing `N` are not a fatal singular-factor issue. In a formal small-prime sieve one may omit `ell|N`; this costs at worst a factor of size `(N/phi(N))^4 \ll (log log N)^4`, still harmless compared with a whole power of `log N`. In the elementary bound below even this factor is unnecessary.

## 5. Direct two-prime modulus count: the `+1` term is power-fatal

First fix
\[
a=q_1q_2,\qquad c=p_1p_2.
\]
In the generic coprime case `(a,c)=1`, the equation imposes one residue class
\[
b\equiv Na^{-1}\pmod c.
\]
The `b` interval has length `B`, whereas
\[
c\asymp A=N^t>B=N^{1-t}
\]
throughout `t>1/2`. Thus the only unconditional lattice estimate is
\[
\#\{b\in I_B:ab\equiv N\pmod c\}
 \le \frac{B}{c}+1.
\]

The `B/c` part gives exactly the desired random-size scale after summing the four prime families:
\[
\left(\frac{A}{\log^2N}\right)
\left(B\sum_{p_1,p_2\asymp Q}\frac1{p_1p_2}\right)
\ll \frac{N}{\log^4N}.
\]

But the `+1` part gives
\[
\ll
\left(\frac{A}{\log^2N}\right)^2
=
\frac{N^{2t}}{\log^4N},
\]
which is larger than the expected `N/log^4 N` by the fixed power
\[
\boxed{N^{2t-1}}.
\]
In the G204 corridor this ranges from `N^(1/33)` just above the left endpoint to `N^(1/17)` near the right endpoint.

Therefore summing balanced semiprimes directly in the full modulus `p1p2` is not a usable Brun–Titchmarsh argument: the modulus is longer than the `b` progression, and the pointwise endpoint error is power-fatal.

## 6. One-factor switching removes the power loss

The useful switch is to expose only one prime factor of `c`.

Fix labelled primes `q1,q2` and put `a=q1q2`. Fix a labelled prime `p1\asymp Q`. If `p1\nmid a`, every valid representation must satisfy
\[
ab\equiv N\pmod{p_1}.
\]
Since
\[
\frac{B}{Q}=N^{1-3t/2},
\]
and in the whole corridor
\[
1-\frac{3t}{2}\ge \frac7{34}>0,
\]
the `b` interval contains a positive-power number of residues modulo `p1`. Hence
\[
\#\{b\in I_B:ab\equiv N\pmod{p_1}\}
\ll \frac{B}{p_1}+1.
\]

For each such `b`, define
\[
M=\frac{N-ab}{p_1}.
\]
A target representation requires
\[
M=p_2d,
\qquad p_2\asymp Q,\ d\asymp B.
\]
For a fixed positive `M`, the number of target-scale prime divisors `p2` is uniformly `O(1)`. In fact, asymptotically it is at most two: three prime divisors each of size `N^(t/2)` would have product `N^(3t/2)`, whereas `M\asymp N^(1-t/2)`, and
\[
\frac{3t}{2}>1-\frac t2
\quad\Longleftrightarrow\quad t>\frac12.
\]
Once `p2` is chosen, `d=M/p2` is determined. This avoids any divisor-function `N^{o(1)}` loss.

Now use the elementary prime-count upper bounds in fixed multiplicative intervals:
\[
\#\{q_i\}\ll \frac{Q}{\log N},
\qquad
\sum_{p_1\asymp Q}\frac1{p_1}\ll \frac1{\log N},
\qquad
\#\{p_1\asymp Q\}\ll\frac{Q}{\log N}.
\]
The generic representation count is therefore
\[
\begin{aligned}
R_{\rm gen}
&\ll
\frac{Q^2}{\log^2N}
\left(
B\sum_{p_1\asymp Q}\frac1{p_1}
+\#\{p_1\asymp Q\}
\right)\\
&\ll
\frac{Q^2B}{\log^3N}
+rac{Q^3}{\log^3N}.
\end{aligned}
\]
Since `Q^2B=N`, while
\[
Q^3=N^{3t/2}\le N^{27/34},
\]
we obtain
\[
\boxed{R_{\rm gen}\ll \frac{N}{\log^3N}.}
\]

This is a genuine uniform absolute upper bound for every fixed even `N`, with constants depending only on the fixed support intervals.

## 7. Shared-prime / gcd exceptional strata are power-smaller

The only obstruction to inverting `a mod p1` is `p1|a`. Since `a=q1q2` with prime factors of scale `Q`, this means `p1=q1` or `p1=q2` (up to the labelled interval overlap). In any actual representation, such a shared prime divides both summands and therefore must divide `N`.

The number of prime divisors of `N` of size `\asymp Q` is `O_t(1)`. Fixing such a shared prime leaves only one free `q` prime and the `b` interval; the target `p2` multiplicity is still `O(1)`. Thus
\[
R_{\rm shared}
\ll \frac{QB}{\log N}
=\frac{N^{1-t/2}}{\log N},
\]
up to a fixed label constant. This is power-smaller than `N/log^3 N` uniformly in the G204 corridor.

Likewise, a common large prime between the two semiprime products forces that prime to divide `N`; all such gcd layers are power-smaller. There is no growing singular-series factor capable of destroying the stated bound.

## 8. Restoring `log b log d`: exact `N/log N` barrier

Smooth fixed-share weights are bounded and
\[
|\log b\log d|\ll (\log N)^2.
\]
Consequently the full absolute physical cell satisfies the proved lemma
\[
\boxed{
\sum_{q_1q_2b+p_1p_2d=N}
|W|\,\log b\log d
\ll \frac{N}{\log N}.
}
\]

This is **not** `o(N/log N)` and therefore does not meet the G204 positive-theorem requirement.

The bookkeeping is exact: two logarithms come from the free prime pair `q1,q2`, one comes from the harmonic sum over the switched factor `p1`, while the residual factor `p2` is controlled only by an `O(1)` deterministic multiplicity bound. The two additive logarithmic weights give back two powers of `log N`. Hence
\[
\underbrace{(\log N)^{-3}}_{\text{three prime densities}}
\times
\underbrace{(\log N)^2}_{\log b\log d}
=
\boxed{(\log N)^{-1}}.
\]
The missing quantity is exactly one more prime harmonic factor `(log N)^(-1)`.

## 9. Why a second Brun/Selberg switch does not supply the fourth log

Continue the generic switched setup. Let `b=b_0+p_1j`; then
\[
M_j=\frac{N-a(b_0+p_1j)}{p_1}=M_0-aj.
\]
The progression length is
\[
J\asymp \frac{B}{p_1}\asymp N^{1-3t/2}.
\]
The residual prime has size
\[
p_2\asymp Q=N^{t/2}.
\]
Thus
\[
\boxed{\frac{Q}{J}=N^{2t-1}>1.}
\]
For a fixed residual prime `p2` not sharing a factor with `a`, the congruence `p2|M_j` occupies one residue class modulo `p2`. Therefore
\[
\#\{j\in I_J:p_2\mid M_j\}
\le \frac{J}{p_2}+1.
\]
Summing this pointwise over `p2\asymp Q` gives
\[
\sum_{p_2\asymp Q}
\left(\frac{J}{p_2}+1\right)
\ll
\frac{J}{\log N}+rac{Q}{\log N}.
\]
The wanted term is `J/log N`. The endpoint remainder is larger by
\[
\frac{Q}{J}=N^{2t-1}.
\]

There are only two honest options with current elementary absolute information:

1. sum the `+1` errors and lose the power `N^(2t-1)`; or
2. use the pointwise fact that each `M_j` has only `O(1)` target-scale prime divisors, obtaining `O(J)` and thereby losing exactly the final `1/log N`.

This is the precise switch barrier. A second beta/Brun/Selberg stage cannot simply assume the `J/log N` average; proving it is a new distribution theorem.

## 10. Equivalent product-progression formulation of the missing input

After the first switch the residual relation is
\[
p_2d\equiv M_0\pmod a,
\qquad p_2\asymp Q,\ d\asymp B,\ a=q_1q_2\asymp A.
\]
The expected number of pairs for fixed outer data is
\[
\frac{QB}{A}=N^{1-3t/2}=J.
\]
But both individual variables are shorter than the modulus `a`; counting these product residues with a prime restriction on `p2` is an incomplete inverse/product-progression problem, not a formal consequence of a sieve axiom.

A sufficient new input would be an averaged estimate of the schematic form
\[
\sum_{q_1,q_2,p_1}
\sum_{j\asymp J}
1_{\exists\,p_2\asymp Q:\ p_2\mid M_j,\ M_j/p_2\asymp B}
\ll
\frac{1}{\log N}
\sum_{q_1,q_2,p_1}J,
\]
with uniform fixed-target control and a remainder strong enough after all outer prime families are restored. Such a theorem supplies exactly the missing fourth prime logarithm and would improve the weighted physical cell to `\ll N/log^2 N`.

But this is already the balanced-semiprime reciprocal/product-progression problem identified in Routes097/098 and G187/G188. Calling the subsequent use of Selberg/DHR a “4-dimensional sieve” does not manufacture this missing theorem.

## 11. Semiprimes in AP over dense `b,d`: same obstruction in another coordinate

Fix `b,d` and reduce by `g=(b,d)`. The line of possible `(a,c)` has natural parameter length approximately
\[
H=\frac{A}{B}=N^{2t-1}.
\]
A standard small-prime sieve on the two values `a,c` can make them rough and gives only the density of two rough numbers, approximately `(log N)^(-2)`. This treats a balanced semiprime merely as a rough composite and does not recover the two additional prime-factor logarithms.

Trying to expose a prime factor `q\asymp Q` inside this line immediately hits
\[
Q\gg H
\]
throughout the corridor. Thus each large prime factor selects at most one line parameter. The expected prime harmonic density is again hidden in an endpoint remainder, and one is back at the product-progression problem above.

So “sum semiprimes in AP over dense `b,d`” does not by itself create a second logarithmic saving. The density is dense in the outer two-dimensional family, but the decisive inner progression after one large factor is exposed is short.

## 12. Classification

### Proved lemma
For the full labelled balanced-semiprime physical cell in any fixed compact support with
\[
\frac{17}{33}<t<\frac9{17},
\]
including bounded smooth fixed-share factors and the weights `log b log d`,
\[
\boxed{S_{\rm phys}(N,t)\ll N/\log N}
\]
uniformly for every fixed even `N`, with shared-prime/gcd strata power-smaller.

### Open step
No standard Selberg/Brun/DHR/beta-sieve argument audited here upgrades this to
\[
N/\log^{1+\eta}N.
\]
The missing factor is exactly one `1/log N`, and obtaining it requires an averaged large-prime-divisor/product-progression estimate beyond the pointwise sieve remainder.

### Negative conclusion for G204's requested positive theorem
The absolute-sieve shortcut **does not currently delete the balanced-semiprime cell**. It reaches the boundary order `N/log N`, not little-o of that order.

This does not show the cell is truly of size `N/log N`; the natural heuristic remains `N/log^2 N` after the additive log weights. The result is a method barrier, not a lower-bound obstruction and not a Goldbach proof.
