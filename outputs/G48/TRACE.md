# G48 TRACE — moderate-H fixed-target parity block

Date: 2026-08-28
Durable child: `goldbach-g48-260828`
Local durable session: `s_a0379be0283a883218d7cdca`

Scope: only `outputs/G48/`. No Lean/lake compilation. No push.

## 0. Inputs read

Read in full:
- `00_RESEARCH_PROTOCOL.md`
- `tasks/G48.md`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- repaired `synthesis/PARENT_ROUTE_011_high_k_BV_wedge.md`
- `outputs/G38/RESULT.md`

Primary local texts inspected:
- Maynard, *Primes in Arithmetic Progressions to Large Moduli III: Uniform Residue Classes*, arXiv:2006.08250, local PDF/TXT under `outputs/G38/`.
- Lichtman, *Primes in Arithmetic Progressions to Large Moduli, and Goldbach Beyond the Square-Root Barrier*, arXiv:2309.08522, local PDF/TXT.
- Pascadi, *On the Exponents of Distribution of Primes and Smooth Numbers*, arXiv:2505.00653v2, local PDF/TXT.
- Runbo Li, *Primes in Arithmetic Progressions to Large Moduli and Refinements of Harman's Sieve*, arXiv:2602.20917v6 (27 May 2026), local PDF/TXT.
- Friedlander–Iwaniec asymptotic sieve text as recovered by G38, when needed for comparison.

Current-primary web check on 2026-08-28 recovered the same arXiv records for Maynard III, Lichtman, Pascadi and Runbo Li; no newer theorem was found in the searched primary literature that simultaneously gives (i) arbitrary/growing residue `a~x`, (ii) good logarithmic saving, and (iii) arbitrary bilinear/raw Möbius-log modulus weights beyond `x^{1/2}`.

## 1. Geometry and notation

Set
\[
H=N^\eta,\qquad D=N/H=N^{1-\eta}.
\]
Write
\[
\vartheta_d:=1-\eta.
\]
Below the Route011 BV wedge means the genuinely new fixed-power regime is `eta<1/2`, hence `vartheta_d>1/2`.

For one complementary block, Route011 gives the exact physical term
\[
P_H=-\sum_{\alpha<d<D}\mu(d)\log d
 \sum_{k\in[H,2H),\,dk<N}\mu^2(dk)\Lambda(N-dk).
\tag{1}
\]
Expanding `mu^2` as in G38/Route011, for squarefree `d` write `b=gc`, `g=(b,d)`, `g|d`, `(c,d)=1`, and `k=gc^2\ell`. The prime AP modulus is exactly
\[
q=dgc^2.
\tag{2}
\]
The prime interval is
\[
\max(0,N-2dH)<n\le N-dH,\qquad n\equiv N\pmod q.
\tag{3}
\]
As in repaired Route011, truncate
\[
g\le (\log N)^u,\qquad c\le(\log N)^v
\]
with arbitrarily large fixed `u,v`; the discarded tails are `O_A(N/log^A N)` after choosing `u,v` from `A`. Therefore the polynomial-size factor geometry of `q` is the same as that of `d` up to `N^{o(1)}`. In particular a rough semiprime `d=p_1p_2` remains a two-polynomial-factor modulus after the legitimate truncation; one may not manufacture a third polynomial factor from `g,c` without reintroducing an already absolutely-negligible tail.

The repaired Route011 AP main-term collapse is not intrinsically a BV statement. After truncate -> define coprime AP main term -> extend `g,c` -> Euler product, the full main term is expressed through `U_N` and `V_N`, and the limiting `-S(N)` constants in `V_N` cancel between physical endpoints. For any fixed-power moderate block with all nonzero cutoffs `N^c`, `c>0`, the same zero-free-region estimates give `O_A(N/log^A N)`. Thus beyond-BV work can focus on the AP discrepancy; structured discrepancies may be removed while leaving the *global* main-term cancellation intact.

## 2. Exact Maynard III theorem match

The local PDF page containing Theorems 1.1 and 1.2 was rendered to `outputs/G48/maynard_thm12_page.png` because text extraction loses some absolute-value nesting.

### 2.1 Theorem 1.1: completely uniform but wrong error scale

Maynard III Theorem 1.1: for `delta>0`,
\[
Q_1\le x^{1/10-3\delta}(\log x)^{-C},\qquad
Q_2\le x^{4/10+4\delta}(\log x)^C,
\]
and `q=q1 q2`, the sum over dyadic `q1,q2` of the sup over *all* reduced residues of the absolute prime-count discrepancy is
\[
\ll_C \delta\,\pi(x)+\frac{x(\log\log x)^2}{(\log x)^2}.
\tag{4}
\]
This genuinely allows the residue `a=N` and only asks for a convenient factor near `x^{1/10}`. But after partial summation from `pi` to `Lambda`, (4) gives at best
\[
O\!\left(\delta x+\frac{x(\log\log x)^2}{\log x}\right),
\tag{5}
\]
up to fixed logarithmic losses. Route007/010 localization needs a block error smaller than a fixed multiple of `N/log^2 N` (indeed arbitrary-log saving is the safe target). For fixed `delta`, (5) is orders too large; even formally letting `delta` tend to zero does not remove the second term. Therefore Theorem 1.1 cannot eliminate a Route007 negative witness.

### 2.2 Theorem 1.2: good error, arbitrary residue, narrow 3-factor geometry

Maynard III Theorem 1.2 states: `0<delta<1/1000`, `Q1 Q2 Q3=x^{1/2+delta}`, and
\[
x^{40\delta}<Q_2<x^{1/20-7\delta},
\tag{6}
\]
\[
\frac{x^{1/10+12\delta}}{Q_2}<Q_3<\frac{x^{1/10-4\delta}}{Q_2^{3/5}}.
\tag{7}
\]
Then
\[
\sum_{q_1\le Q_1}\sum_{q_2\le Q_2}
\sup_{(b,q_1q_2)=1}
\sum_{q_3\le Q_3}
\sup_{\substack{(a,q_1q_2q_3)=1\\a\equiv b\;(q_1q_2)}}
\left|\pi(x;q_1q_2q_3,a)-\frac{\pi(x)}{\phi(q_1q_2q_3)}\right|
\ll_{A,\delta}\frac{x}{(\log x)^A}.
\tag{8}
\]
Thus the growing residue `a=N` is legitimate: for fixed target `N`, take `b=N mod q1q2`; the theorem has exactly the needed sup structure. The absolute values also allow arbitrary bounded signs/restrictions on a selected structured subfamily, after absorbing the physical `log d` and finitely/polylogarithmically many `g,c` choices by asking for larger `A`.

Write `Q2=x^beta`, `Q3=x^gamma`. Then
\[
40\delta<\beta<1/20-7\delta,
\tag{9}
\]
\[
1/10+12\delta-\beta<\gamma<1/10-4\delta-(3/5)\beta.
\tag{10}
\]
The two gamma bounds are compatible exactly because `beta>40 delta`. The remaining factor exponent is
\[
\alpha=1/2+\delta-\beta-\gamma.
\tag{11}
\]
Near the lower beta edge, the canonical pattern is approximately
\[
(\alpha,\beta,\gamma)=(0.4-11\delta,\,40\delta,\,0.1-28\delta),
\]
while near the upper beta edge it remains one large factor around `0.38--0.40` plus two genuinely positive smaller polynomial factors.

Translating total modulus `q~d=N^{1-eta}` gives
\[
1-\eta=1/2+\delta,
\quad 0<\delta<1/1000,
\]
so the only fixed-power strip in which Maynard III Theorem 1.2 can directly treat a structured part is
\[
\boxed{0.499<\eta<0.5.}
\tag{12}
\]
This is an actual large-residue/good-error theorem match, but only for `d` admitting the 3-factor pattern (9)-(11), up to `N^{o(1)}` perturbations from `g,c`.

### 2.3 Moving endpoints

The physical AP is an interval (3), not the prefix `[1,x]` in Theorem 1.2. This is not free. A safe reduction needs exponent slack.

Let `Y=N^{1-kappa}`. In the terminal edge `0<N-dH\le Y`, the number of relevant `d` is `O(Y/H+1)`. For each such `d`,
\[
\#\{k\in[H,2H):dk<N\}\ll 1+HY/N.
\]
Therefore the absolute physical edge is
\[
\ll (Y/H+Y^2/N)(\log N)^2
=O\bigl(N^{1-\eta-\kappa}+N^{1-2\kappa}\bigr)(\log N)^2,
\tag{13}
\]
which is power-negligible versus `N/log^A N` for any fixed `kappa>0`; the AP main-term edge has the same or smaller scale after the standard `1/phi(q)` bounds. On the remaining region the nonzero endpoints are at least `N^{1-kappa}`. Dyadically partitioning endpoint sizes and applying Theorem 1.2 with `x` equal to the endpoint scale only perturbs all exponent inequalities by `O(kappa)`. Hence a structured-factor claim is rigorous only **inside** the theorem region with fixed positive exponent slack, choosing `kappa` smaller than that slack. No exact-boundary claim is made.

## 3. Exact failures of the other modern theorems

### 3.1 Lichtman 2023: fixes `a=N`, but only for triply-well-factorable weights

Lichtman Theorem 1.7 gives, in the large residue range `|a|<x^{1+eps}`, level
\[
\vartheta_1=(5-\theta)/8-\varepsilon.
\]
With Kim-Sarnak `theta=7/32`,
\[
\vartheta_1=153/256-\varepsilon\approx0.597656-\varepsilon.
\]
Formally this corresponds to
\[
\eta>1-153/256=103/256\approx0.402344.
\tag{14}
\]
But the weight must be triply well-factorable. The raw truncated G48 coefficient is not. For level `Q`, choose the mandatory split `Q^{1/3}Q^{1/3}Q^{1/3}`. If `q=p_1p_2~Q` with `p_1,p_2>Q^{1/3}`, no factorization `q=q1q2q3` with all `qi\le Q^{1/3}` exists, so every triply-well-factorable weight must vanish at this `q`. G48 is nonzero there. This is a support theorem, not a heuristic mismatch.

### 3.2 Pascadi 2025: 5/8 is fixed-residue in the proved prime theorem

Pascadi Theorem 1.3(i) gives level `Q\le x^{5/8-eps}` for triply-well-factorable prime weights, but states `a in Z\{0}` fixed and its implied constant depends on `a`. The paper remarks that similar large-`a` results should be possible, not that Theorem 1.3 already proves them. Therefore along the Goldbach diagonal `a=N~x`, the theorem has two independent failures:
1. quantifiers/uniformity in the residue;
2. raw G48 modulus weight is not triply well-factorable.
The formal exponent `eta>3/8` is **not an unconditional G48 interval**.

### 3.3 Runbo Li 2026: flexible bilinear/trilinear geometry, still fixed residue

Runbo Li Theorem 1.1 (v6, 27 May 2026) gives a bilinear product-weight theorem for divisor-bounded `lambda_1(q1)lambda_2(q2)` under
\[
Q_1^2Q_2<x^{1-eps},\qquad Q_1^7Q_2^{12}<x^{4-eps},
\tag{15}
\]
for any **fixed** nonzero integer residue `a`. If `Q1=x^alpha`, `Q2=x^beta`, the largest possible total exponent is found at
\[
2\alpha+\beta=1,\qquad7\alpha+12\beta=4,
\]
namely
\[
(\alpha,\beta)=(8/17,1/17),\qquad \alpha+\beta=9/17.
\tag{16}
\]
Thus even if the residue problem were ignored, this bilinear theorem only reaches `eta>8/17`. More precisely, for a two-factor modulus of total exponent `vartheta`, assigning exponent `alpha` to `Q1` requires
\[
(12\vartheta-4)/5<\alpha<1-\vartheta.
\tag{17}
\]
This interval exists iff `vartheta<9/17`.

For the balanced semiprime `alpha=beta=vartheta/2`, the second inequality in (15) becomes
\[
19\vartheta/2<4,\quad\text{i.e.}\quad\vartheta<8/19\approx0.42105,
\tag{18}
\]
which fails throughout every beyond-square-root block `vartheta>1/2`.

Li's trilinear results extend selected product geometries to total exponent `17/32`, but are again stated for fixed `a`. The logical mismatch is exact: a theorem `for each fixed a, as x->infinity`, with constants/thresholds depending on `a`, does not imply a uniform statement on the diagonal `a=N`, `x~N`.

## 4. Factor-geometry adversary

### 4.1 Explicit squarefree dangerous semiprime family

The dangerous sign in (1) is `mu(d)=+1`, beginning with squarefree semiprimes. Let
\[
\vartheta=1-\eta>1/2
\]
and choose primes in dyadic intervals
\[
p_1\asymp N^{\vartheta/2},\qquad p_2\asymp N^{\vartheta/2},\qquad d=p_1p_2\asymp N^\vartheta.
\tag{19}
\]
(Existence in such fixed-power dyadic intervals for large `N` follows from the prime number theorem; the point is factor geometry, not a prescribed exact `d`.) Then `mu(d)=+1` and the polynomial-scale divisor exponents are only
\[
0,\quad\vartheta/2,\quad\vartheta.
\tag{20}
\]
For `vartheta~1/2`, this is `{0,1/4,1/2}`. There is no divisor anywhere near `N^{1/10}`. Thus the blanket claim “every dangerous d has a convenient ~N^{1/10} divisor” is false.

A subtlety: Theorem 1.2 sums `q_i<=Q_i`; it does **not** explicitly impose lower dyadic bounds on the actual `q_i`, so one must not argue merely that the theorem 'requires three nontrivial actual factors'. Instead use the top `d~D` scale. Here `q~d~x^(1/2+delta)` is itself at the theorem's full level `Q1 Q2 Q3=x^(1/2+delta)`. The parameter inequalities force `Q2=x^beta` with `beta<1/20`, `Q3=x^gamma` with `gamma<1/10+o(1)`, and from the lower bound on `Q3`,
\[
Q_1=x^{1/2+\delta}/(Q_2Q_3)<x^{2/5-11\delta}.
\]
Thus a balanced semiprime `d=p1p2`, `p_i~x^{(1/2+delta)/2}>x^{1/4}`, cannot be packed into the three boxes: neither prime fits the `Q2` or `Q3` box, while putting both into `q1` exceeds `Q1`. Taking `q2=1` or `q3=1` does not help, because then the product of the remaining box capacities is smaller than the full level by a fixed positive power. The polylogarithmic `g,c` surviving the legitimate truncation likewise cannot supply the missing polynomial-scale capacity.

This gives a sharp top-scale support counterexample to any attempted full-block use of Maynard III Theorem 1.2. Some *unbalanced* semiprimes, or lower-`d` dyadic pieces with power slack below `D`, can of course fit the theorem; the claim is only that a full moderate-H block always retains an uncovered rough top-scale semiprime family.

### 4.2 The obstruction is larger than one `1/2,1/4,1/4` point

The canonical central box is
\[
(k,p_1,p_2)\sim(N^{1/2},N^{1/4},N^{1/4}),
\tag{21}
\]
obtained at `eta=1/2`, `d=p1p2` balanced. But the actual theorem mismatch is a larger set:
- for every fixed `eta<1/2`, balanced semiprimes give
\[
(k,p_1,p_2)\sim\bigl(N^\eta,N^{(1-\eta)/2},N^{(1-\eta)/2}\bigr);
\tag{22}
\]
- more generally, every rough semiprime box
\[
(k,p,r)\sim(N^\eta,N^\rho,N^{1-\eta-\rho})
\tag{23}
\]
with both prime factors polynomial-sized is outside the **good-error uniform-residue three-factor theorem** unless extra polynomial factors exist (they do not for semiprimes);
- even the current fixed-residue bilinear theorem only covers the subgeometry (17), and balanced semiprimes never satisfy it beyond the square-root boundary.

Hence `1/2,1/4,1/4` is the most symmetric limiting point, not the whole obstruction.

## 5. Rewrite `-mu(d) log d = (Lambda*mu)(d)` and parity audit

Exactly,
\[
-\mu(d)\log d=(\Lambda*\mu)(d)=\sum_{pe=d}(\log p)\mu(e)
\tag{24}
\]
on squarefree `d`; only prime `p` occurs in the `Lambda` factor. Substituting into (1) gives schematically
\[
P_H=\sum_{p,e}(\log p)\mu(e)\,\mathcal A_{pe}(N;H),\qquad \mathcal A_{pe}\ge0,
\tag{25}
\]
with the squarefree/coprimality and `g,c` expansion retained.

This identity is useful but does **not** remove parity:
- `e=1` is the prime-`d` class and is favorable (positive);
- `e` prime gives `d=pe` semiprime and is negative;
- the sign has merely moved from `mu(d)` to `mu(e)`.

For dangerous semiprime `d=pr`, (24) has the two terms
\[
-(\log p)-(\log r)=-\log d,
\]
so no hidden favorable sign appears after factorization. The balanced core of (25) is precisely the `k,p,r` three-variable box (22), with the central limit (21).

For higher `Omega(d)`, (24) can expose more factorization and may allow Maynard III on structured pieces when the complement `e` itself has conveniently sized factors. But the `e` prime layer is irreducible under this identity and already supplies the semiprime obstruction above. Thus the surviving parity block is provably at least the full semiprime factor-geometry family, not just higher-order rough composites.

## 6. One-sided sign attempts

For
\[
A_d=\sum_{k\in[H,2H),dk<N}\mu^2(dk)\Lambda(N-dk)\ge0,
\]
(1) is `P_H=-sum mu(d) log d A_d`. Prime `d` (`mu=-1`) is favorable and may be discarded in a lower bound. The mathematically valid sign deletion is
\[
P_H\ge -\sum_{\substack{d\;squarefree\\\mu(d)=+1}}\log d\,A_d.
\tag{26}
\]
But (26) destroys the parity-layer cancellation. G38 finite experiments show this RHS has magnitude of order `N` on tested large-divisor slices while the signed total is much smaller; e.g. at `N=300000` the separate `Omega=1,2,3,4` layers (divided by `N`) were approximately `+1.7405,-2.8410,+1.1265,-0.1080`.

Analytically, Brun-Titchmarsh/upper-bound sieve control of the RHS of (26) is also only a natural-order upper bound, not `O(N/log^2 N)`. Existing majorants therefore do not make (26) one-sided sufficient. Maynard III Theorem 1.3 is a **minorant** for primes; multiplying a prime minorant by a negative dangerous coefficient gives an upper bound, the wrong direction for a lower bound on `P_H`. Runbo Li constructs majorants in some structured fixed-residue ranges, but fixed-residue uniformity fails on `a=N` and, even ignoring that, controlling only the negative parity mass cannot recover the cancellation lost in (26).

No legitimate inequality was found that both (i) uses the good sign of prime `d`, and (ii) retains enough opposite-parity cancellation to reach the Route007 witness scale. The safe conclusion is a mismatch certificate, not an impossibility theorem.

## 7. Reproducible exponent check

`factor_geometry.py` and `factor_geometry.txt` reproduce the linear-exponent arithmetic. In particular they verify:
- Maynard III structured strip `0.499<eta<0.5` from `0<delta<1/1000`;
- Lichtman large-residue formal level `153/256`, hence formal `eta>103/256`, with the explicit warning that the TWF hypothesis fails;
- Runbo Li bilinear extreme `(8/17,1/17)`, total `9/17`, and the exact feasibility boundary; the balanced assignment fails already once total modulus exponent exceeds `8/19`, hence throughout the beyond-square-root range.

## 8. Interim verdict

1. **No whole fixed-power eta interval below `1/2` is currently proved for the full Route006 dyadic block by the checked post-BV AP theorems.** Rough dangerous semiprimes survive in every such block. In the actual Route006 geometry `k<K~sqrt(N) log^L`, fixed `eta>1/2` is not a relevant asymptotic block; the unconditional whole-block result is instead Route011's logarithmic high-`H` wedge `H>=sqrt(N) log^R`. Thus the checked modern theorems do not enlarge that whole-block wedge to any nonempty fixed interval `eta<1/2`.
2. There is a genuine **structured-subfamily** gain from Maynard III with good error and growing residues, but only in the thin strip `0.499<eta<0.5`, and only for moduli admitting the exact 3-factor geometry (9)-(11) with positive slack. These structured AP discrepancies can be removed from the global block because the repaired Route011 full AP main term still cancels by the zero-free-region argument.
3. Lichtman's large-residue level would formally reach `eta>103/256`, but triply-well-factorability fails on the raw coefficient. Pascadi's `5/8` theorem and Runbo Li's 2026 product-weight advances are fixed-residue theorems and cannot be used on the diagonal `a=N~x`; Pascadi also retains the TWF mismatch.
4. The irreducible surviving core after `(Lambda*mu)` contains the entire rough semiprime family (23); the symmetric `1/2,1/4,1/4` box is only its central endpoint.

## 9. Completion record

The exponent/factorization arithmetic was preserved in `factor_geometry.py` / `factor_geometry.txt`; Maynard III's theorem page was visually checked in `maynard_thm12_page.png`; the final self-contained synthesis is `RESULT.md`. A final scope check showed only the new untracked directory `outputs/G48/` in `git status --short -- outputs/G48`; no file outside the child-owned directory was written.

Final `RESULT.md` SHA256:

`504207fa7c7155a3e4641960f3867f633ace4fc0c58819b0da00f771808e6240`

The same value is stored in `RESULT.sha256`. No Lean/lake compilation was run and no push was performed.

LWS completion succeeded with durable status `completed` and completion reference:

`outputs/G48/RESULT.md#sha256=504207fa7c7155a3e4641960f3867f633ace4fc0c58819b0da00f771808e6240`