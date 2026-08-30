# G196 TRACE — constructive completion attempt for the Maynard factorable-modulus corridor

## Session / protocol state

- Durable child: `goldbach-g196-260830`
- New logical session: `s_6011d558aa9e9ea3498935dc`
- Active run: `r_2444f41cf121e46a8c3fd77a`
- Bound from the LWS repo with:
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g196-260830 --session-id s_6011d558aa9e9ea3498935dc`
- Goal-mode plan active.
- Project writes confined to `outputs/G196/`.
- No Lean/lake command used. No push/reset/rebase/clean used.

## Required material read so far

1. `00_RESEARCH_PROTOCOL.md`.
2. `tasks/G196.md`.
3. `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`.
4. `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`.
5. `synthesis/PARENT_ROUTE_096_minimal_post_BC_double_Mobius_theorem_target.md`.
6. `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`.
7. `outputs/G131/RESULT.md`.
8. `outputs/G176/RESULT.md`.
9. `outputs/G178/RESULT.md`.
10. `outputs/G183/RESULT.md` and `TRACE.md`.
11. `tasks/G191.md`. At first inspection `outputs/G191/RESULT.md` did not yet exist, so no G191 conclusion has been imported.
12. Maynard primary TeX `outputs/G127/sources/maynard_III/Uniform.tex`, especially the Siegel–Walfisz definition/examples and Proposition `prpstn:Zhang`.
13. Zhiyuan Yang 2026 primary TeX from `outputs/G191/sources/yang_2608.13299.tar`, member `recent2.tex`, especially (1.2), Definition of well-factorability, Theorems 1.1–1.2, and the proof discussion of well-factorable weights.

## Primary-source checks

### Maynard, Zhang-type Type II

The primary TeX states that `mu(n)` satisfies Maynard's Siegel–Walfisz condition (around lines 305–317). Proposition `prpstn:Zhang` (around lines 397–408) has

\[
Q_1Q_2=x^{1/2+\delta},\qquad NM\asymp x,
\]
\[
Q_1^7Q_2^{12}<x^{4-10\varepsilon},\qquad
x^{2\delta+\varepsilon}Q_1<N<\frac{x^{1-\varepsilon}}{Q_1},
\]

and gives an `L^1` sum of absolute centered product-progression discrepancies over the full `q_1,q_2` dyadic families, uniformly over compatible reduced residues. This independently confirms the theorem interface used by G183/Route097.

### Yang 2026

Primary member `recent2.tex` is titled *Convolution-type Bombieri-Vinogradov theorem with well-factorable Weights*. Lines 122–127 define a level-`Q` well-factorable sequence by requiring a convolution factorization for **every** split `Q=Q_1Q_2`. The basic convolution estimate (1.2), lines 134–146, has

\[
\sum_d\sum_q\gamma_d\lambda_q\left(\sum_{l\sim L}\sum_{p<x/l\atop lp\equiv a\ (dq)}1-
\frac1{\phi(dq)}\sum_{l\sim L}\sum_{p<x/l\atop (lp,dq)=1}1\right)
\ll_{\varepsilon,A,a}x\log^{-A}x,
\]

where `d~x^theta`, `l~x^nu`, and `lambda_q` is well-factorable. Theorem 1.2 requires `0<theta<nu-epsilon`. The displayed implied constants depend on the integer residue parameter `a`; the theorem as stated is not uniform in a Goldbach-sized growing residue. The special upper-bound-sieve conclusion uses Iwaniec well-factorable sieve weights, not an arbitrary indicator of a complementary modulus anatomy.

## Exact diagonal Maynard divisor window

Work on the symmetric shell

\[
A=C=X^t,\qquad \frac{17}{33}<t<\frac9{17},
\]

and the reduced squarefree sector `(a,N_G)=1`, `mu(a) != 0`. Write Maynard's selected factorization

\[
a=q_1q_2,\qquad q_1\asymp X^\rho,\qquad q_2\asymp X^{t-\rho}.
\]

For `gamma=alpha=t`, the epsilon-free inequalities are

\[
\frac{12t-4}{5}<\rho<1-t.
\]

It is cleaner to parameterize the **small complementary divisor** `r=q_2` by exponent

\[
\beta=t-\rho.
\]

Then the Maynard-factorable window is exactly

\[
\boxed{\ell(t)<\beta<u(t)},
\qquad
\ell(t):=2t-1,\qquad
u(t):=\frac{4-7t}{5}.
\]

Thus a squarefree reduced modulus `a~X^t` is structurally Maynard-factorable iff it possesses a divisor `r|a` whose size lies in

\[
\boxed{X^{2t-1}<r<X^{(4-7t)/5}}.
\]

The window width is

\[
\nu(t)-\ell(t)=\frac{9-17t}{5}>0
\]

precisely for `t<9/17`. At the BC endpoint `t=17/33`, the exponent window is

\[
\left(\frac1{33},\frac{13}{165}\right),
\]

with width `8/165`; it collapses to the single exponent `1/17` at `t=9/17`.

With Maynard's actual theorem parameter `epsilon`, the safe divisor window is

\[
\boxed{2t-1+\varepsilon<\beta<\frac{4-7t}{5}-2\varepsilon},
\]

which is nonempty iff `17t<9-15 epsilon`, agreeing with G183's epsilon bookkeeping. Ordinary dyadic subdivision of this fixed-power window costs only logarithms; one can choose a canonical eligible divisor of each modulus and dominate its discrepancy by Maynard's full `L^1(q_1,q_2)` sum.

## Exact complement anatomy (epsilon-free structural version)

Let

\[
I_t=(X^{\ell(t)},X^{\nu(t)}),
\qquad \ell(t)=2t-1,\quad \nu(t)=(4-7t)/5.
\]

Define

\[
\mathcal F_t=\{a\asymp X^t:\mu^2(a)=1,(a,N_G)=1,\ \exists r\mid a\text{ with }r\in I_t\},
\]

and `C_t` as its squarefree reduced complement. The complement has the exact divisor-gap characterization

\[
a\in\mathcal C_t
\iff
\forall r\mid a,\quad r\le X^{\ell(t)}\ \text{or}\ r\ge X^{\nu(t)}.
\]

A disjoint prime-factor anatomy is therefore:

1. **Prime:** `Omega(a)=1`. Always complementary.
2. **Semiprime:** `a=pq`, `p<q`; complementary exactly when `p<=X^ell` or `p>=X^nu` (up to the usual dyadic boundary convention).
3. **Rough composite:** `Omega(a)>=3` and `P^-(a)>=X^nu`. Every nontrivial divisor is already above the window.
4. **Inconvenient divisor-gap composite:** `Omega(a)>=3`, `P^-(a)<=X^ell`, but every subset product of its prime factors avoids `(X^ell,X^nu)`. Equivalently the ordered divisor set jumps directly from at most `X^ell` to at least `X^nu`.

For an actual fixed-margin theorem one replaces `I_t` by the trimmed Maynard window above; this only enlarges the complementary transition collars. The prime class remains in the complement for every fixed trimming.

## Current tool-interface findings

- Direct BC is already exhausted at `t=17/33`; its binding exponent on the diagonal is `E_BC,1=3/20+33t/20`, hence `>1` for every fixed `t>17/33`.
- G178's fully normalized direct reciprocal literature gives no complete strict-high-high cell: Deng's arbitrary-modulus fixed-power polygon forces the smaller long-variable exponent below `1/2`; general Gong–Jia/Korolev inputs are only logarithmic; the audited prime-modulus Fouvry–Michel/FKM polygons lie inside BC; Korolev's prime power theorem has an unspecified absolute saving constant and did not certify the BC endpoint numerically.
- G176's SSW-derived positive result applies when the **reciprocal Möbius variable** is subpower-smooth; by symmetry it covers off-zero pieces where either long Möbius coordinate is such a smooth anatomy, with diagonal exponent `15t/8<1` throughout the whole Maynard corridor. It does not cover prime/rough coordinates.
- Yang's primary theorem cannot simply absorb `C_t`: the complement indicator/Möbius coefficient is not a general well-factorable weight merely because it has a Buchstab or one-off factorization. Yang requires factorability for every level split. In addition, mapping the full modulus to Yang's arbitrary `d` gives `theta=t` while the natural convolution factor has `nu=t`, contradicting the strict `theta<nu-epsilon` hypothesis; splitting off only part of the modulus leaves a residual `q`-coefficient that is not known to be well-factorable. Finally the theorem is stated with constants depending on a fixed integer residue, whereas the Goldbach residue grows with `X`.

## Robust candidate survivor

A particularly robust complementary pair anatomy is

\[
a=p\asymp X^t,\qquad c=q\asymp X^t,
\]

with distinct primes `p,q` not dividing `N_G`. Both moduli are squarefree/reduced and have no nontrivial divisor in the Maynard window, neither coordinate is SSW-smooth, and reversing the Maynard orientation changes nothing because the other modulus is also prime. The corresponding off-zero Route088 packet has

\[
H\asymp X^{2t-1},
\]

and, schematically,

\[
\frac{D}{A}\sum_{0<|h|\ll X^{2t-1}}\nu_h
\sum_{p\asymp X^t}\sum_{q\asymp X^t}
 e\!\left(N_Gh\frac{\bar q}{p}\right).
\]

This prime-prime reciprocal packet is the current robust survivor to test against the remaining listed inputs. Its support is power-dense up to only logarithmic prime-density factors, so it cannot be discarded merely as a sparse set at the fixed-power post-BC scale.

## Next

Finish the hostile coverage audit of prime/semiprime/rough/divisor-gap classes, especially whether any Buchstab recombination or Yang well-factorable representation legally covers the prime-prime survivor. Then state either a complete-shell off-zero subinterval theorem or an exact no-closure certificate and write `RESULT.md`.

## Additional independent source checks and hard-cell refinement

### SSW primary article

Opened the Cambridge Core primary article for Shao–Shparlinski–Wijaya, *Sums of Kloosterman sums over square-free and smooth integers* (published online 20 Nov 2025; Bull. Aust. Math. Soc. 113 (2026), 404–416; DOI 10.1017/S0004972725100609). The article itself states that its trace functions are modulo a **prime** `p`; Theorem 2.2 is a sum over `y`-smooth integers against a nonexceptional trace function modulo that prime. Its introduction also confirms that Korolev–Shparlinski reaches the `p^(1/2+epsilon)` threshold only with logarithmic rather than power saving. Thus SSW is a genuine source for selected smooth-argument sectors, not a theorem over the varying balanced composite Route modulus.

G187/G188 were then used only as cross-checks, not as substitutes for the primary article. They sharpen the inherited G176 smooth-only calculation: fixed-power smoothness incurs the printed `y^(1/2)` cost; no useful choice of fixed-power cutoff can absorb balanced semiprimes in the first post-BC collar.

### Deng primary article

Read the cached primary PDF `outputs/G185/sources/deng_1999.pdf` by local `pdftotext`. Deng defines

`S(N,a,q)=sum_{n<=N,(n,q)=1} mu(n) e(a nbar/q)`

and his theorem is uniform for arbitrary integer modulus `q`, but requires (as printed, OCR-normalized)

`q <= N / log^(3/4) N`

and gives the two-term power estimate audited in G178. Thus Deng is not a theorem for an arithmetic restriction such as “n is a balanced semiprime”; on that restriction `mu(n)=+1` and the oscillating Möbius coefficient has disappeared. Applying Deng before restriction gives only the already-normalized high-high exclusion of G178.

### Wright / Bettin–Chandee primary TeX

Read `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`. Wright's abstract explicitly says the improvement is for a denominator with a **fixed factor**. Theorem `BCimprovement` defines

`B(M,N,A;R)=sum alpha_m beta_n nu_a e(theta*a*mbar/(nR))`

with `R` a parameter and gives a five-term refinement of Bettin–Chandee. There is no extra summation/mean over a family of `R` in that theorem. Consequently, exposing a prime factor of a semiprime Route modulus creates a varying family of `R` values that must be restored outside the theorem.

### Exact rational sanity check

A local exact-rational Python sanity check returned:

- at `t=17/33`: `ell=1/33`, `u=13/165`, window width `8/165`, `t/2-u=59/330`, `E_BC=1`, and the optimistically square-root-restored Wright obstruction `(37t+1)/20=331/330`;
- at `t=21/40`: `ell=1/20`, `u=13/200`, width `3/200`, `t/2-u=79/400`, `E_BC=813/800`, Wright obstruction `817/800`;
- at `t=9/17`: `ell=u=1/17`, `t/2-u=7/34`, `E_BC=87/85`, Wright obstruction `35/34`.

So balanced factors of exponent `t/2` lie uniformly and very far **above** the Maynard divisor window throughout the corridor.

## Stronger robust survivor: doubly balanced semiprimes

Use a compact multiplicative interval around `P=X^(t/2)` and restrict

\[
a=p_1p_2,\qquad c=r_1r_2,
\]

where all four primes are distinct, do not divide `N_G`, and each is `X^{t/2+o(1)}`; choose the intervals narrowly enough that `a,c` stay inside the original dyadic `X^t` shell. Then

- `mu(a)=mu(c)=+1`;
- the family has about `X^t/(log X)^2` elements per long coordinate, hence only logarithmic (not power) sparsity;
- the least nontrivial divisor of either modulus is `X^{t/2+o(1)}`;
- since `t/2 > u(t)` iff `t>8/19`, and the entire G196 corridor has `t>17/33>8/19`, both moduli belong to the **rough complement** of the Maynard window;
- reversing `a` and `c` leaves exactly the same anatomy;
- Buchstab/largest-prime recursion terminates at two primes; there is no smaller composite factor to expose.

This is stronger than the prime-prime witness because the varying Route modulus remains composite, so prime-modulus-only trace theorems are automatically excluded.

### Why Yang cannot absorb this balanced-semiprime family

There is an elementary support obstruction directly from Yang's definition of well-factorability.

1. If a residual Yang modulus `q` is prime and lives at the top of a level `Q`, its prime-indicator coefficient cannot be well-factorable: take the required split `Q=Q_1Q_2` with `Q_1=Q_2=sqrt(Q)`. For a prime `q~Q`, its only factor pairs are `(1,q)` and `(q,1)`, neither supported in the two `sqrt(Q)` boxes.
2. If a residual `q` is a balanced semiprime `q=pr~Q`, `p,r~Q^(1/2)`, take the required split `Q_1=Q^(1/3)`, `Q_2=Q^(2/3)`. None of `(1,pr),(p,r),(r,p),(pr,1)` lies in the required support rectangle. Therefore any well-factorable sequence of level comparable with `Q` must vanish on this hard cell.

Hence a Buchstab identity giving one convenient product representation is not enough: Yang requires a legal convolution representation for **every** level split. A bounded sum of pieces each supported on such balanced semiprimes has the same support obstruction unless cancellation changes the exact modulus coefficient, which would destroy the required Möbius/anatomy selector.

There are two other direct Yang mismatches:

- putting the entire Route modulus into Yang's arbitrary `d` gives `theta=t`; the natural long convolution factor has `nu=t`, while Theorem 1.2 requires the strict inequality `theta<nu-epsilon`;
- the theorem is stated with an implied constant depending on the integer residue `a`, whereas in Goldbach the residue representative is the growing target `N_G`; no required uniformity in such a growing residue is stated.

Finally, Yang's displayed theorem is a signed well-factorable-weighted discrepancy sum, not a pointwise/L1 absolute-discrepancy theorem for an arbitrary anatomy. Replacing the hard selector by an upper-bound sieve majorant does not dominate the signed centered discrepancy, and choosing discrepancy-dependent signs destroys well-factorability.

## Coverage audit of the exact complement

- **Prime complement:** not Maynard-factorable; prime-modulus direct trace theorems can at best cover a subsector and do not remove composite complements.
- **Semiprime complement:** balanced semiprimes above `X^u` form the terminal robust survivor. Very unbalanced semiprimes with the small factor below `X^ell` also remain outside the exact Maynard window; some fixed-factor slices may be individually easier, but family restoration is required.
- **Rough composite complement:** contains the balanced-semiprime survivor; therefore the class cannot be declared covered by a theorem that only handles selected higher-factor-count cases.
- **Inconvenient divisor-gap complement:** some cells can be recursively exposed by Buchstab, but any complete proof must also cover the terminal prime/semiprime leaves. The balanced-semiprime leaf already fails, so no complete recursion is obtained.
- **SSW smooth anatomy:** genuine partial off-zero coverage only; balanced semiprimes are outside every useful smooth cutoff.
- **Deng/general Korolev:** either wrong restricted coefficient/interface or insufficient fixed-power strength after full Route normalization.
- **Wright/BC:** BC fails immediately for `t>17/33`; Wright improves a fixed-factor slice but provides no average over the power-sized factor family. The inherited exact normalization gives, even after *granting* unavailable square-root aggregation over that family, the binding exponent `(37t+1)/20`, which equals `331/330` already at the left endpoint and increases thereafter.
- **Yang 2026:** blocked by exact well-factorability support, `theta<nu`, and growing-residue interfaces as above.
- **Symmetry with c:** no help for the doubly balanced-semiprime cell because both coordinates have identical hard anatomy.

Therefore the listed current tools do not produce a complete-shell off-zero theorem on any nonempty subinterval of `17/33<t<9/17`.

## Route093 bookkeeping consequence

No zero mode of a prime/semiprime/smooth/rough anatomy is deleted separately. The only legal final step would be: prove all `h!=0` anatomy cells small, retain all anatomy `h=0` pieces, recombine them to the complete smooth Möbius shell, then invoke Route093. Since the doubly balanced-semiprime `h!=0` cell is not controlled, this recombination never reaches a complete-shell deletion.

## Finalization

- Final `RESULT.md` SHA-256: `238c777b43b9c19784837495a8aff39838a6cdfbcd2c824a24793080e79a8f24`.
- Task-local status check: only `outputs/G196/` is untracked/modified by this child; it contains exactly `TRACE.md` and `RESULT.md`.
- No Lean/lake invocation. No push/reset/rebase/clean.
- Completion reference to publish: `sha256:238c777b43b9c19784837495a8aff39838a6cdfbcd2c824a24793080e79a8f24`.
- Durable completion confirmed by LWS: `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation 1, completion ref `sha256:238c777b43b9c19784837495a8aff39838a6cdfbcd2c824a24793080e79a8f24`.
