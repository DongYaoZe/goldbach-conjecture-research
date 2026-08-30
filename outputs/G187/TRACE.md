# G187 TRACE — arithmetic-anatomy completion attempt on the first post-BC symmetric collar

## 0. Scope and protocol

Task: test whether the G176 smooth-sector gain can be promoted to a **complete** symmetric shell

\[
A=C=N^t,\qquad \frac{17}{33}<t<\frac{8}{15},
\]

by partitioning the squarefree Möbius variables according to smoothness / largest prime factor, applying the strongest legal theorem to each arithmetic anatomy, and recombining only at the end. No partial arithmetic subsector is allowed to delete its own Poisson zero mode (Route093 rule).

This child is an independent theorem-interface / exponent audit. It does **not** assert Goldbach.

All project writes are confined to `outputs/G187/`. No Lean/lake and no push were used.

## 1. Material read

### Project protocol and route notes

Read in full:

- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G187.md`.
- `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`.
- `synthesis/PARENT_ROUTE_089_BV_BC_root_bridge_to_high_high_parity.md`.
- `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`.
- `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`.

Read `RESULT.md` and `TRACE.md` for all required previous children:

- G165, G166, G168, G176, G177, G178.

### Primary sources independently checked

1. **Bettin–Chandee**, *Trilinear forms with Kloosterman fractions*, local primary TeX/source cache `literature/bettin_chandee_1502.00769_source`.
   The trilinear theorem was checked directly, including the factor
   \((1+|\vartheta|A/(MN))^{1/2}\) and the two terms
   \((AMN)^{7/20}(M+N)^{1/4}\) and
   \((AMN)^{3/8}(AN+AM)^{1/8}\).

2. **Thomas Wright**, arXiv:2604.25177, current local source
   `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`.
   The fixed-factor theorem `BCimprovement` was read directly. In the notation of that theorem its bound is
   \[
   M^\varepsilon\|\alpha\|\|\beta\|\|\nu\|(AMN)^{1/2}R^{1/4}
   \left(1+\frac{|\vartheta|A}{MN}\right)^{1/4}
   \]
   times the five-term bracket
   \[
   N^{-1/8}
   +R^{1/8}N^{1/8}M^{-1/4}
   +\frac{M^{1/10}}{R^{3/20}A^{1/20}N^{3/20}}
   +\frac{N^{3/20}}{A^{3/20}M^{1/5}}
   +\frac{N^{3/8}}{M^{1/2}},
   \]
   under, in particular, the partially-fixed-modulus setup with `R` fixed for one theorem application.

3. **Shao–Shparlinski–Wijaya**, *Sums of Kloosterman sums over square-free and smooth integers*, Bull. Aust. Math. Soc. 113 (2026), 404–416, DOI 10.1017/S0004972725100609. The formal Cambridge article was read directly. Theorem 2.2 states, for a nonexceptional bounded-conductor isotypic trace function modulo a prime, `X >= p^(1/2)` and `y >= log X`,
   \[
   |R_K(X,y)|\le \Psi(X,y)y^{1/2}p^\beta X^{-\gamma+o(1)},
   \]
   where
   \[
   \beta=\frac1{4(1+\alpha_s)},\qquad
   \gamma=\frac{\alpha_s^2}{2(1+\alpha_s)}
   \]
   and `alpha_s=alpha(X,y)` is the smooth-number saddle point. The source explicitly says that when `y=X^{o(1)}` the factor `y^(1/2)` may be dropped. It also gives
   \[
   \alpha_s=(1+o(1))\frac{\log(1+y/\log X)}{\log y}.
   \]
   Consequently, for fixed positive-power `y=X^delta`, `alpha_s -> 1`, but the printed `y^(1/2)=X^{delta/2}` is a genuine power and may **not** be dropped.

4. **Fouvry–Kowalski–Michel**, *Algebraic trace functions over the primes*, arXiv:1211.6043v3 / Duke Math. J. 163 (2014). Primary arXiv HTML was read directly. Theorems 1.5 and 1.7 were checked: prime-modulus trace functions against primes / Möbius give power savings in the stated ranges; the useful prime-variable range is roughly `X > p^(3/4+epsilon)` for fixed conductor. Rational exponential reciprocal phases are within the trace-function framework when nonexceptional.

5. **Korolev–Shparlinski**, *Sums of algebraic trace functions twisted by arithmetic functions*, arXiv:1804.01337v2 / Pacific J. Math. 304 (2020). Primary arXiv HTML was read directly. Theorem 2.1 gives for prime modulus `p`, `N >= p^(1/2+epsilon)`,
   \[
   \sum_{n\le N}\mu(n)K(n)\ll_\varepsilon N\frac{\log\log p}{\log p},
   \]
   for a nonexceptional isotypic trace function. This is logarithmic, not fixed-power, and the modulus is prime.

6. **Peiming Deng**, *On Kloosterman Sums with Oscillating Coefficients*, Canad. Math. Bull. 42 (1999), 285–290, DOI 10.4153/CMB-1999-034-8. The primary Cambridge PDF was read directly in memory. Deng defines
   \[
   S(N,a,q)=\sum_{n\le N,(n,q)=1}\mu(n)e_q(a\bar n)
   \]
   and proves, for arbitrary positive integer `q`, `(a,q)=1`, and
   \[
   1\le q\le N/\log^{3/4}N,
   \]
   the bound
   \[
   S(N,a,q)\ll Nd(q)\left(\frac{\log^{5/2}N}{q^{1/2}}
      +\frac{q^{1/5}\log^{13/5}N}{N^{1/5}}\right).
   \]
   Thus this is genuinely composite-modulus capable, but requires the summation length to dominate the modulus at polynomial scale for fixed-power use.

The source reading above was independent; prior children were used to locate relevant interfaces and to cross-check normalizations, not as substitutes for the primary statements.

## 2. Route088 normalization to be preserved

For a fixed gcd state `g=(a,c)`, write

\[
a=g a_0,\qquad c=g c_0,
\]

with squarefree reduced Möbius variables on the surviving support. Route088's pre-Cauchy reciprocal phase in one orientation is

\[
e_{a_0}\!\left((N/g)h\,\overline{c_0}\right),
\]

with natural nonzero-frequency length

\[
H_g\asymp \frac{AC}{gN}
\]

and the exact Poisson prefactor inherited from Route088. The opposite orientation exchanges `a_0,c_0`. The zero mode is retained throughout this child.

On the symmetric line the direct BC exponents are

\[
E_{BC,1}=\frac3{20}+\frac{33t}{20},\qquad
E_{BC,2}=\frac{15t}{8}.
\]

Hence direct BC stops exactly at `t<17/33`; its second term would survive until `t<8/15` but cannot be isolated from the first term on the full shell.

## 3. Re-deriving the G176 smooth estimate for a fixed-power cutoff

G176 used a very smooth cutoff `y=C_0^{o(1)}` with `log y/loglog C_0 -> infinity`; then `alpha_s ->1` and SSW permits the explicit `y^(1/2)` factor to be deleted. The special signed reciprocal / squarefree-composite extension gives the inner scale

\[
C_0^{3/4+o(1)}q^{1/8}.
\]

For G187 take instead

\[
y=C_0^{1/u},\qquad u>1\ \text{fixed}.
\]

The formal SSW formula gives `alpha_s ->1`, so `Psi(C_0,y)=C_0^{1+o(1)}`, `beta->1/8`, `gamma->1/4`; however `y` is no longer `C_0^{o(1)}`, hence `y^(1/2)` remains. Therefore the derived signed reciprocal estimate is

\[
\sum_{\substack{c_0\sim C_0\\P(c_0)\le y}}
\mu(c_0)e_q(k\overline{c_0})W(c_0/C_0)
\ll
C_0^{3/4+1/(2u)+o(1)}q^{1/8}.
\]

The G176 justification for the signed weight and squarefree composite effective modulus still applies: the Möbius factor separates before the proof's Cauchy step, and CRT plus prime Weil bounds complete correlations with only divisor-subpower loss.

Restoring Route088's prefactor, the `a_0` family and the `h!=0` family gives

\[
E_{g,\mathrm{smooth}\ c}(u)
\ll
A^{9/8}C^{3/4+1/(2u)}
 g^{-15/8-1/(2u)}N^{o(1)}.
\]

Thus on `A=C=N^t`,

\[
F_{\mathrm{smooth}}(t,u)
=t\left(\frac{15}{8}+\frac1{2u}\right).
\]

The fixed-power condition is

\[
t<\frac{8u}{15u+4}. \tag{S}
\]

This threshold exceeds the BC boundary iff

\[
\frac{8u}{15u+4}>\frac{17}{33}
\iff u>\frac{68}{9}.
\]

So the first integral choice is `u=8`, giving

\[
\frac{17}{33}<t<\frac{16}{31},
\]

whose width is exactly `1/1023`. As `u -> infinity`, the upper threshold tends monotonically to `8/15`. For a fixed target `t<8/15`, (S) is equivalent to

\[
u>\frac{4t}{8-15t}.
\]

Thus **the smooth piece itself can be pushed through any fixed compact subinterval of the G187 collar by taking `u` sufficiently large**. The problem is the nonsmooth complement.

Equivalently, writing `y=C_0^delta`, the smooth condition is

\[
t\left(\frac{15}{8}+\frac\delta2\right)<1,
\qquad
\delta<\frac{2}{t}-\frac{15}{4}. \tag{S-delta}
\]

At `t=17/33`, the maximal power cutoff is `delta<9/68`; at `t=13/25`, `delta<5/52`; it tends to zero as `t -> 8/15`.

## 4. Exact largest-prime-factor partition of the complement

For squarefree `c_0` in the nonsmooth part, define its unique largest prime

\[
p=P(c_0)>y,
\]

and write

\[
c_0=p r,\qquad p\nmid r,\qquad P(r)<p.
\]

Because the support is squarefree,

\[
\mu(c_0)=\mu(p)\mu(r)=-\mu(r). \tag{M}
\]

This is an exact Buchstab-style partition (ties do not occur because `c_0` is squarefree). Dyadically set

\[
p\asymp P=N^\lambda,\qquad r\asymp R=N^{t-\lambda},\qquad PR\asymp C_0.
\]

The least-prime-factor refinement of `r` may be iterated if `r` is composite, but it does not remove the terminal two-prime state analyzed below.

There is no fixed-power Dickman sparsity available in the dangerous fixed-power blocks: for power-scale smoothness parameters, smooth-number densities are constants depending on exponent ratios, and the two-prime block has only logarithmic sparsity.

## 5. Wright after exposing one factor

The natural attempt is to turn a factor of `c_0` into Wright's fixed `R`. Use the Poisson orientation in which the factored variable appears in the denominator.

Let

\[
\rho=\min(\lambda,t-\lambda).
\]

- If `lambda<=t/2`, fix the largest prime `p` as Wright's `R=N^rho` and retain `r` as the theorem's denominator variable.
- If `lambda>=t/2`, fix `r` as Wright's `R=N^rho` and retain `p` as the theorem's denominator variable.

This choice also makes Wright's `M << N^2` condition compatible with the symmetric shell.

For `g=1` (already a genuine component of the complete shell), the parameter map is

\[
M_w=N^t,\qquad
N_w=N^{t-\rho},\qquad
A_w=H=N^{2t-1},\qquad
R=N^\rho,\qquad
\vartheta=N.
\]

The conductor factor is not constant:

\[
\frac{\vartheta A_w}{M_wN_w}=N^\rho=R,
\]

so Wright's theorem correctly pays its fourth root.

Including coefficient norms and the exact Route088 Poisson normalization gives, for **one fixed factor `R`**, the five exponents

\[
\begin{aligned}
W_1&=\frac{15t}{8}-\frac{3\rho}{8},\\
W_2&=\frac{15t}{8}-\frac{\rho}{2},\\
W_3&=\frac{37t+1}{20}-\frac{\rho}{2},\\
W_4&=\frac{33t+3-13\rho}{20},\\
W_5&=\frac{15t}{8}-\frac{7\rho}{8}.
\end{aligned} \tag{W}
\]

The third term is the decisive restoration obstruction.

A real factor block contains about `N^rho` possible fixed factors (a prime restriction saves logarithms only). Wright's theorem has no average over that factor. Triangle inequality would therefore turn

\[
W_3\mapsto W_3+\rho
=\frac{37t+1}{20}+\frac\rho2>1
\]

throughout the G187 collar.

More strongly, even granting a **hypothetical square-root aggregation** across the varying fixed factor—strictly more than the stated theorem supplies—gives

\[
W_3+\frac\rho2=\frac{37t+1}{20}. \tag{W*}
\]

This is power-saving only for

\[
t<\frac{19}{37}=0.513513\ldots,
\]

whereas

\[
\frac{17}{33}-\frac{19}{37}=\frac{2}{1221}>0.
\]

At the BC endpoint itself,

\[
\frac{37(17/33)+1}{20}=\frac{331}{330}=1+\frac1{330},
\]

and at `t=8/15` it is `311/300=1+11/300`.

Thus **factor exposure does not create a complete post-BC nonsmooth box**: the fixed-factor gain `-rho/2` in `W3` is exactly consumed even by an optimistically square-root-sized restoration cost.

## 6. The terminal uncovered anatomy: doubly balanced semiprimes

The cleanest unavoidable anatomy is obtained by taking both reduced Möbius variables to be balanced products of two primes:

\[
c_0=p r,\qquad a_0=q s,
\]

with

\[
p,r,q,s\asymp N^{t/2}.
\]

Choose the dyadic intervals so that the products lie in the required `A_0,C_0` shells and choose the larger prime as `P(c_0)` / `P(a_0)`.

This cell has four crucial properties.

### 6.1 It lies in the nonsmooth complement for every useful SSW cutoff

Any fixed-power cutoff able to prove (S-delta) in the G187 collar satisfies `delta<9/68` already at the left endpoint, hence `delta<1/2`. Therefore primes of size `C_0^(1/2)` are above the cutoff and the balanced semiprime cell remains nonsmooth.

Conversely, choosing `y>=C_0^(1/2)` to absorb this cell into the smooth side makes SSW's printed `y^(1/2)` loss at least `C_0^(1/4)`. Its symmetric Route exponent becomes at least

\[
t\left(\frac{15}{8}+\frac14\right)=\frac{17t}{8}>1
\]

throughout `t>17/33`. Thus no legal cutoff can simultaneously hide the balanced semiprimes and keep the SSW smooth estimate at the required fixed-power strength.

### 6.2 The Möbius oscillation disappears on this cell

For two distinct primes,

\[
\mu(pr)=+1,
\]

and similarly `mu(qs)=+1`. In the largest-prime notation (M), `r` is prime, so `-mu(r)=+1`.

Thus this terminal anatomy has no remaining Möbius sign in either reduced variable. A hoped-for cancellation mechanism based purely on retaining `mu(r)` cannot operate here.

### 6.3 The cell is only logarithmically sparse

The number of balanced semiprimes in a dyadic product interval is of order `X/(log X)^2` at the power scale (one may restrict both primes to suitable fixed subintervals around `sqrt X`). Hence BC coefficient `L^2` norms improve only by powers of logarithms, not by `N^{-delta}`. The direct BC first exponent therefore remains, at power scale,

\[
\frac3{20}+\frac{33t}{20}>1
\]

for every `t>17/33`.

### 6.4 Wright still fails after the factor is restored

Here `rho=t/2`. The fixed-factor third exponent is

\[
W_3=\frac{37t+1}{20}-\frac t4.
\]

For a single fixed prime/cofactor this is attractive. But the factor varies through `N^{t/2+o(1)}` states. Even granting square-root restoration costs `N^{t/4}`, leaving exactly

\[
N^{(37t+1)/20+o(1)},
\]

which exceeds `N` by a fixed power across the entire target interval. Triangle restoration is worse:

\[
W_3+\frac t2=\frac{37t+1}{20}+\frac t4.
\]

At `t=17/33`, the fixed slice itself has exponent `577/660`, but the optimistic square-root restored block has exponent `331/330`; this makes the missing average completely explicit.

Because the same balanced semiprime anatomy can be imposed on **both** `a_0` and `c_0`, exchanging the Poisson orientation does not help.

## 7. Direct prime / reciprocal trace attempts on the balanced semiprime cell

Fixing, say, `r` turns the reciprocal phase as a function of prime `p` into a rational trace of the form

\[
p\mapsto e_{a_0}(K\overline p)
\]

(up to a unit depending on `r`). The natural prime length is

\[
P\asymp N^{t/2},
\]

while the Route modulus is

\[
a_0\asymp N^t.
\]

Thus the prime variable is exactly at the square-root scale of the modulus.

- Fouvry–Kowalski–Michel's prime trace theorem is power-saving in the fixed-conductor regime only once the prime length is roughly above modulus `^(3/4+epsilon)`. `N^{t/2}` is much shorter. Moreover the full Route modulus `a_0` is squarefree composite, not prime.
- Their Möbius trace theorem has the same prime-modulus issue and is not a prime-prime bilinear theorem.
- Korolev–Shparlinski reaches prime-modulus length `p^(1/2+epsilon)` for Möbius twists but only with logarithmic saving; the balanced prime variable is at the endpoint `p^(1/2)` and the Route modulus is composite.
- Deng does allow arbitrary composite modulus, but requires `q <= X/log^(3/4)X`; after exposing a balanced prime, the summation length is `X~q^(1/2)`, so its hypothesis fails badly. Applied before factor exposure, G178's exact normalization already shows its fixed-power high-high region is on the low-factor/BV side and does not pass the BC root.

No audited direct trace theorem supplies the missing prime-prime / varying-factor average in this anatomy.

## 8. Type-I/II and least-prime-factor refinements

For a general nonsmooth `c_0=pr`, one may further factor `r` at its least or largest prime and rerun a Type-I/II decomposition. This can create sub-anatomies where a long residual variable is smooth enough for SSW or where a fixed cofactor is favorable to Wright.

However, this recursion terminates at the balanced semiprime cell above. There `r` is itself prime, so there is no further divisor anatomy to expose. Both Möbius signs are constant, and both prime variables have square-root length relative to the opposite Route modulus. Therefore no Type-I/II recursion can establish a **complete** shell unless it introduces a genuinely new bilinear prime-prime / varying-factor cancellation theorem not present in the audited toolkit.

The same observation also prevents an argument based on Dickman scarcity: this cell has only logarithmic, not fixed-power, density loss.

## 9. Zero-mode bookkeeping

No partial arithmetic zero mode was deleted in this audit.

The legal bookkeeping would be:

1. partition the `h!=0` contribution into smooth and all nonsmooth anatomies;
2. prove `o(N/log N)` for every off-zero anatomy;
3. recombine the corresponding `h=0` pieces into the complete smooth shell;
4. only then invoke Route093's arbitrary-log zero-mode deletion for the full shell.

Step 2 fails on the doubly balanced semiprime anatomy. Therefore the full-shell zero-mode lemma cannot be used to claim completion. The obstruction is already an **off-zero** obstruction, so preserving the zero mode does not weaken the negative certificate.

## 10. Exact missing theorem / required saving

Under Wright's factor exposure, an ideal square-root restoration leaves the binding exponent

\[
B(t)=\frac{37t+1}{20}=1+\frac{37t-19}{20}.
\]

Hence a theorem that genuinely averages the varying fixed factor while retaining the reciprocal/Möbius arithmetic would need an **additional power saving beyond square-root restoration** of at least

\[
N^{-(37t-19)/20-\varepsilon}
\]

on the relevant normalized block.

At the first BC endpoint this deficit is exactly `N^{-1/330}`; it grows continuously to `N^{-11/300}` at `t=8/15`.

A logically suitable new input could be, for example, a theorem that simultaneously averages Wright's fixed factor rather than freezing it, or a bilinear prime-prime reciprocal trace estimate for squarefree composite Route moduli at the square-root-length geometry. None of the primary sources checked here supplies such a theorem.

## 11. Final classification

- Fixed-power generalization of the **smooth** G176 sector: **YES**. For `y=C_0^(1/u)`, the correct exponent is `t(15/8+1/(2u))`; the first integral `u` producing a post-BC interval is `u=8`, and arbitrary fixed `t<8/15` is reachable by sufficiently large fixed `u`.
- Complete nonsmooth complement with current BC/Wright/SSW/direct-trace toolkit: **NO**.
- Exact terminal uncovered anatomy: **doubly balanced semiprimes** `a_0=qs`, `c_0=pr` with all prime factors of scale `N^(t/2)`; Möbius signs are constant and density loss is only logarithmic.
- Exact exponent obstruction after Wright factor exposure and even hypothetical square-root factor aggregation:
  \[
  \boxed{\frac{37t+1}{20}>1\quad\text{for all }t>17/33}
  \]
  because `17/33>19/37`.
- Complete-shell post-BC interval certified by this task: **empty**.
- Route093 zero-mode rule: respected; no sectorwise zero-mode cancellation was used.
- Goldbach closure: **not obtained**.
