# G451 TRACE — residual-free U1 beyond 9/16 by nonstandard Vaughan / Type III audit

Date: 2026-08-30
Durable child: `goldbach-g451-260830`
Logical session: `s_9fc6294d3ab51bb79d3f7362`
Scope: only `r=1`, `tau=beta`, `9/16<beta<7/12`, with `Q=N^{1/2}`, `P=N^beta`.

## 0. Protocol / task fence

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G451.md`. The task explicitly forbids another optimization of the already exhausted symmetric Vaughan + Irving Lemma 3.1 architecture. The allowed goal is a genuinely different decomposition (asymmetric Vaughan / Heath–Brown / Type III/IV) and a literal source audit.

Read the certified parent material independently:

- `synthesis/PARENT_ROUTE_188_hostile_certified_residual_free_U1_to_9_16.md`;
- `synthesis/PARENT_ROUTE_187_wave13_unified_live_obstruction_map.md`;
- `synthesis/PARENT_ROUTE_193_wave14_postacceptance_live_map.md`;
- source-audit children G436/G440/G441 where needed to recover the exact theorem-facing normalization.

Route188's certified post-restoration packet is

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;P)|
\ll N^{o(1)}\left(Q^{5/4}P^{2/3}+QP^{7/8}+Q^{3/2}P^{1/3}+P+QP^{1/2}\right).
\]

The binding term is `Q^{5/4}P^{2/3}`. It equals `N` at `beta=9/16`; at `beta=7/12` it is `N^{73/72}`, hence the hostile-top deficit is exactly

\[
N^{-1/72}=P^{-1/42}.
\]

No re-optimization of that symmetric packet was attempted.

## 1. Primary-source copies assembled under G451

Task-owned copies were placed in `outputs/G451/sources/` only. Important files:

- Irving, *Average bounds for Kloosterman sums over primes* (2013): `irving2013.pdf`, `irving2013.txt`.
- Helfgott, arXiv:1501.05438 source bundle: `helfgott_1501.05438.eprint`, unpacked under `helfgott/`.
- Bourgain–Garaev prime-field source, arXiv:1211.4184: `bourgain_garaev_primefield.tex`.
- Bourgain–Garaev residue-ring source, arXiv:1309.1124: PDF/text plus exact `bourgain_garaev_residue_rings.tex`.
- Bettin–Chandee primary TeX: `bettin_chandee.tex`.
- Wright arXiv:2604.25177 TeX: `wright_2604.25177.tex`.
- Polymath, arXiv:1402.0811 TeX: `polymath_1402.0811.tex`.

Representative SHA-256 values recorded at acquisition include:

- Bettin–Chandee TeX: `6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E`;
- Bourgain–Garaev prime-field TeX: `47E6937D6B75D7ED5A0652929AF65A87D37D9F667B67939A097C58CC95D76B82`;
- Bourgain–Garaev residue-ring PDF: `3746ADB39E0A64BDBAB19F49596E9623BA943CA505211B95224ED0CA04D8D785`;
- Irving PDF: `E33CE581863D13081BDE2F7DA03B3E798C237DCA9C553C7710B917C96F8EB810`;
- Wright TeX: `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`.

## 2. Literal source interfaces

### 2.1 General asymmetric Vaughan identity

Helfgott `introductionp.tex`, equation `eq:vaughan`, literally states

\[
\Lambda
=\mu_{\le U}*\log
-\Lambda_{\le V}*\mu_{\le U}*1
+1*\mu_{>U}*\Lambda_{>V}
+\Lambda_{\le V},
\]

and explicitly says `U,V` may be chosen freely. This is the correct source for a genuinely asymmetric test.

### 2.2 Irving

Irving Lemma 3.1 literally gives, for `1<=L,M<=Q` and integer `k>=1`,

\[
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll Q\left(Q^{1/(2k)}L^{(2k-1)/(2k)}M^{1/2}
+L^{(2k-1)/(2k)}M\right)Q^\varepsilon.
\]

Lemma 3.4 gives Type I

\[
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll (LM+Q^{3/2}L)Q^\varepsilon
\]

when the second coefficient is identically one. Irving Section 4 then specializes Vaughan symmetrically (`U=V\asymp x^{1/3}`), which is exactly the architecture Route188 already exhausted.

### 2.3 Bourgain–Garaev

Prime-field theorem `thm:Kloost 1/2` (arXiv:1211.4184) gives for **prime** `p`, intervals `I_1,...,I_n`, product length `>p^{1/2+epsilon}`, and bounded individual coefficients:

\[
\max_{(a,p)=1}
\left|\sum_{x_i\in I_i}\prod_i\alpha_i(x_i)
 e_p(a x_1^{-1}\cdots x_n^{-1})\right|
<p^{-\delta}\prod_i|I_i|
\]

for some existential `delta=delta(epsilon,n)>0`.

The arbitrary-modulus residue-ring paper instead gives:

1. an explicit **bilinear** Theorem `thm:Kloost Karatsuba range` with arbitrary modulus `m`, bounded coefficients, and tunable moments `k_1,k_2`;
2. Lemma `lem:B2`, also for arbitrary modulus, but with the number of factors itself equal to a theorem-selected `k=k(gamma)`, unweighted set sums, projection/non-concentration conditions at every sufficiently large divisor, and only existential saving `q^{-tau(gamma)}`;
3. Theorem `thm:linear sqrt log m`, a linear reciprocal sum with only logarithmic saving.

### 2.4 Bettin–Chandee / Wright

Bettin–Chandee Theorem `thm:boundTri` treats

\[
\mathcal B(M,N,A)=\sum_{a,m,n}\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{n}\right)
\]

and gives

\[
\|\alpha\|\|\beta\|\|\nu\|
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\left((AMN)^{7/20+\varepsilon}(M+N)^{1/4}
+(AMN)^{3/8+\varepsilon}(AN+AM)^{1/8}\right).
\]

Wright's `BCimprovement` gives the fixed-denominator-factor extension. For `R=1` it explicitly says it is BC (7.2), with five displayed saving terms.

### 2.5 Heath–Brown / Polymath Type III

Polymath Lemma `hbi` literally gives the `K`-fold Heath–Brown identity

\[
\Lambda=\sum_{j=1}^K(-1)^{j-1}\binom Kj
\mu_{\le}^{*j}*1^{*(j-1)}*L
\]

on `[x,2x]`, with every Möbius factor truncated at `(2x)^{1/K}`.

Its `New Type III estimates` theorem, however, sums discrepancies over special densely-divisible modulus sets and has modulus scale

\[
d\lessapprox x^{1/2+2\varpi},\qquad \varpi<1/12,
\]

so even at the absolute stated ceiling the theorem is below `x^{2/3+o(1)}`.

## 3. A concrete asymmetric Vaughan decomposition that really removes the old Type-II endpoint

Choose once and for all

\[
U=P^{2/5},\qquad V=P^{5/8}.
\]

This is intentionally not the symmetric `P^{1/3}` choice.

Write Helfgott's four terms as `A-B+C+D`.

### A: `mu_{<=U}*log`

Dyadically, the short factor has length `L<=U`. Partial summation removes the logarithm at subpower cost, so Irving Lemma 3.4 gives

\[
A\ll N^{o(1)}(P+Q^{3/2}U).
\]

At the hostile top `beta=7/12`,

\[
Q^{3/2}U=N^{3/4+(2/5)\beta}\le N^{59/60},
\]

so A has a uniform fixed power margin throughout the whole target strip.

### C: `1*mu_{>U}*Lambda_{>V}`

Here `d>U` and `ell>V`, hence

\[
d\ell>P^{2/5+5/8}=P^{41/40}>2P
\]

for large `P`. Since the packet is supported on `n=d ell k\asymp P`, C is empty.

### D: `Lambda_{<=V}`

Since `V=P^{5/8}=o(P)`, D has no support in the `p\asymp P` packet.

Thus this asymmetric decomposition has genuinely removed the old mandatory `P^{2/3} x P^{1/3}` Type-II endpoint from the `C` term. The entire remaining non-Type-I problem is

\[
B=\mu_{\le P^{2/5}}*\Lambda_{\le P^{5/8}}*1.
\]

This is the useful structural outcome of G451: the Route188 wall is not a consequence of a logically mandatory symmetric Type-II block; asymmetric Vaughan moves the obstruction into a genuine Type III convolution.

## 4. The unavoidable balanced Type III cell

The B term contains the dyadic cell

\[
d\asymp P^{1/3},\qquad \ell\asymp P^{1/3},\qquad k\asymp P^{1/3},
\]

because `1/3<2/5` and `1/3<5/8`. On a fixed material-frequency/gcd-descent layer its reciprocal phase has the literal form

\[
T_q(K)=
\sum_{d\asymp P^{1/3}}
\sum_{\ell\asymp P^{1/3}}
\sum_{k\asymp P^{1/3}}
\mu(d)\Lambda(\ell)c(k)
 e_q\!\left(K\overline{d\ell k}\right),
\]

with `c(k)` bounded (equal to 1 before smooth localization), divisor/log losses only subpower, primitive squarefree `q\asymp Q`, and fixed material numerator K on each descent layer. Any partition of the three `1/3` factors into two nonempty groups is exactly `P^{1/3} x P^{2/3}`. Therefore any **bilinear regrouping** returns the Route188 endpoint and cannot by itself cross `beta=9/16`.

At `beta=7/12`, that regrouped Irving term is `N^{73/72+o(1)}`; a genuinely trilinear treatment must supply at least the missing `P^{-1/42-epsilon}` at the hostile top (or any fixed additional gain for a smaller nonempty interval immediately above `9/16`).

## 5. Literal theorem audit on this Type III cell

### 5.1 Irving higher moments

Collapsing any two of the three factors produces the already-certified `P^{2/3} x P^{1/3}` block. Route188's all-integer-k audit applies verbatim; no new decomposition gain survives after the collapse. This is not re-optimization; it is a structural identification of the new Type III cell's bilinear shadow.

### 5.2 Bourgain–Garaev arbitrary-modulus bilinear theorem: explicit numerical failure

Collapse two `P^{1/3}` factors to a divisor-bounded coefficient at length `P^{2/3}`. Apply the residue-ring Theorem `thm:Kloost Karatsuba range` with

\[
N_1=P^{1/3}=Q^{2\beta/3},\qquad
N_2=P^{2/3}=Q^{4\beta/3}.
\]

Exhausting the integer moments in the target strip shows the optimal literal choice is `k_1=2,k_2=1`. The theorem then supplies only

\[
Q^{-\beta/6+o(1)}
\]

relative to the trivial product length. Summing the remaining modulus family gives

\[
\sum_{q\sim Q}|T_q(K)|
\ll N^{1/2+11\beta/12+o(1)},
\]

which is `o(N)` only for

\[
\beta<6/11<9/16.
\]

At the wall the total exponent is `65/64`; at the hostile top it is `149/144`. Thus this arbitrary-modulus BG theorem is quantitatively weaker than Route188 here.

### 5.3 Bourgain–Garaev prime-field genuine multilinear theorem: exact interface mismatch

For `n=3` the prime-field `thm:Kloost 1/2` has exactly the desired multiplicative-inverse phase and arbitrary bounded individual coefficients. However:

- it assumes the modulus is prime, whereas the Route188 atom is a primitive-squarefree **full** `q\asymp Q` family and contains composite moduli;
- its saving is only stated as an existential `p^{-delta(epsilon,3)}`. A direct pointwise-to-q-average use would need `delta>2 beta-1`, i.e. at least `1/8` at the wall and `1/6` at the hostile top; the theorem does not state such a quantitative lower bound.

Therefore it cannot certify even a nonempty new beta interval for the required full modulus family.

### 5.4 Bourgain's arbitrary-modulus multilinear lemma: wrong factor-count/weight/quantitative interface

The residue-ring Lemma `lem:B2` does allow arbitrary q and a multiplicative product phase, but it chooses an unspecified number `k=k(gamma)` of set factors, is stated for unweighted sets satisfying projection non-concentration at all large divisors, and gives only existential `q^{-tau(gamma)}`. The present Type III cell has exactly three weighted factors (`mu`, `Lambda`, `1`).

A high-order Heath–Brown identity can manufacture more factors, but that does not make this lemma literal for the present packet: one would still have to prove the exact factor count, weighted reduction, divisor-projection hypotheses, and a quantitative `tau` large enough (or supply a new q-average hybrid). Those ingredients are not in the cited theorem.

### 5.5 Bettin–Chandee: literal mapping exists, but the exponents fail

For a fixed material frequency K, dualize the absolute values over q and collapse the three Type III factors to a divisor-bounded coefficient `alpha_m` on `m\asymp P`; then BC can be applied literally with the denominator variable `n=q\asymp Q`. The natural stronger use keeps the material frequency `h` as BC's `a`-average of length

\[
H\asymp P/Q,
\]

with `theta\asymp N=Q^2`; hence `|theta|H/(PQ)=O(1)`. After the certified Poisson restoration `H^{-1}`, BC gives

\[
P^{19/20}Q+P Q^{7/8}
\]

(up to subpower factors). In N-exponents these are

\[
N^{1/2+19\beta/20},\qquad N^{7/16+\beta}.
\]

The first requires `beta<10/19`, already below the target; the second is exactly critical at `beta=9/16`. Thus BC does not extract the needed Type III gain.

(Using `A=1` separately for each fixed K is no better: its first term is `P^{11/10}Q^{17/20}`, requiring `beta<23/44`.)

### 5.6 Wright fixed-R improvement: literal mapping still fails numerically

At `R=1`, retain `A=H=P/Q`, `M=P`, `N=Q`, and restore by `H^{-1}`. Wright's five terms become, up to subpower factors,

\[
P Q^{7/8},\quad
P^{3/4}Q^{9/8},\quad
P^{21/20}Q^{9/10},\quad
P^{13/20}Q^{13/10},\quad
P^{1/2}Q^{11/8}.
\]

Their N-exponents are respectively

\[
\beta+7/16,
\quad 3\beta/4+9/16,
\quad 21\beta/20+9/20,
\quad 13\beta/20+13/20,
\quad \beta/2+11/16.
\]

The third already requires `beta<11/21`, and the fourth `beta<7/13`; both lie below `9/16`. So Wright does not open the strip either.

### 5.7 Polymath / Heath–Brown Type III theorem: modulus scale mismatch before coefficient issues

For our convolution length `x=P`,

\[
Q=P^{1/(2\beta)}\in(P^{6/7},P^{8/9})
\quad\text{throughout }9/16<\beta<7/12.
\]

Polymath's literal Type III theorem has `d\lessapprox x^{1/2+2\varpi}` with `varpi<1/12`, hence at most `d\lessapprox x^{2/3+o(1)}`, and moreover restricts d to special densely-divisible sets. Thus it has **no modulus-scale overlap at all** with the present `Q\asymp P^{6/7..8/9}` squarefree family. Heath–Brown factorization therefore does not import Zhang/Polymath Type III into G451.

## 6. Result of the exploration

A genuinely asymmetric Vaughan choice (`U=P^{2/5}`, `V=P^{5/8}`) successfully removes the old symmetric Type-II endpoint and leaves Type I with a hostile-top `N^{59/60+o(1)}` bound. The first unavoidable new block is the balanced Type III cell `P^{1/3} x P^{1/3} x P^{1/3}` inside `mu_{<=U}*Lambda_{<=V}*1`.

Every literal candidate theorem inspected either:

- collapses back to the Route188 bilinear wall (Irving),
- is quantitatively too weak for arbitrary composite/squarefree q (BG bilinear),
- has the right trilinear phase only for prime modulus and existential saving (BG prime-field),
- has an arbitrary-modulus high-factor set-sum interface not matching the weighted three-factor cell (Bourgain lemma),
- is literally applicable after collapse/frequency averaging but numerically loses before `9/16` (BC/Wright), or
- is a Type III distribution theorem on moduli only up to `P^{2/3+o(1)}`, far below `Q>P^{6/7}` (Polymath).

Therefore G451 finds **no certified nonempty new beta interval**. The exact decomposition-level next input is now sharper than Route188: one needs a q-averaged, general primitive-squarefree-modulus, weighted trilinear reciprocal estimate for the balanced cell that retains the third inverse factor and gives an additional fixed power; at the hostile top the required extra is exactly `P^{-1/42-epsilon}` beyond the Route188 bilinear shadow.

No Lean/lake was run. No push was performed.
