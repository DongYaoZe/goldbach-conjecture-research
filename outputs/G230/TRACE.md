# G230 TRACE — constructive theorem search for the ordinary giant-prime cutoff boundary

Date: 2026-08-30
Durable child: `goldbach-g230-260830`
Logical session: `s_e379db136bcc9c92c6275b8e`
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`
Write scope: `outputs/G230/` only

## 0. Task and discipline

Task packet: `tasks/G230.md`.

The task grants Route106 provisionally and asks that every macroscopic cutoff crossing be written as

\[
 c=p m,\qquad p=P^+(c)>R,\qquad m\le R,
\]

with the giant prime exposed **before** any Cauchy/absolute value.  The target is either a genuinely covered positive-density ordinary boundary sector with `o(N/log N)` contribution, or an explicit theorem-interface no-go plus a minimal new bilinear/dispersion theorem that would suffice.

No Lean/lake was run.  No push was performed.  Goldbach is treated as OPEN throughout.

## 1. Independent source ledger

I independently read the protocol, task, all cited project routes/results, and the relevant primary-source theorem statements before theorem matching.

SHA-256 ledger:

- `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`
  `A5EE7904585A68E0ED23E218EF095A754C11F65C991B3F99CAB04C56D359347D`
- `synthesis/PARENT_ROUTE_100_low_boundary_union_physical_parity_candidate.md`
  `D2EB9A04454501D315555A54562C05694A5C9F70F838322CF7AA2684EF8F9ED0`
- `synthesis/PARENT_ROUTE_102_truncated_mu_log_boundary_compression.md`
  `912C325A9E33186F21C328A507FD771755E53AF23EDEDA3A20FCBB2112002AAB`
- `synthesis/PARENT_ROUTE_105_small_radical_boundary_decomposition.md`
  `F1EF3885C140232257331D895435F33B77CCC2C08BC5A1FFB1ABA6AB3B568D18`
- `synthesis/PARENT_ROUTE_106_two_toggle_cutoff_boundary.md`
  `2594CD4783966B5FEB0E7FA5C6E268B01345F2DD91561106E898B80F4A6050B3`
- `outputs/G197/RESULT.md`
  `66751B5A18465CD92E6294D7A05F05BA31AB111425A7C022B6229299AE604C02`
- `outputs/G221/RESULT.md`
  `F1ABA6D6E6A22CB25542EE8AD0071A7C074FF25B5748CCD926B9E509AFB42126`
- `outputs/G225/RESULT.md`
  `0B0F09A969CF7436C3BD16F530721FF850C75ED6E02441DA66C666537D052900`
- `outputs/G226/RESULT.md`
  `E4192B750BB013773331DF0E6502F305FDE1BB741DB23F522835FD3ADFA29593`
- Maynard III, `outputs/G127/sources/maynard_III/Uniform.tex`
  `E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`
- Yang 2026, `outputs/G191/sources/recent2.tex`
  `9BB792063F09F3537455C657E1D8BBDF909D3B1DAC479ECD71BE6ACD09B5C86A`
- Wright 2026, `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`
  `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`
- Fouvry–Radziwill, `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`
  `6206814742ED079D75742556D0A214F3E8DB97419AA813D4C0CB4E6ACB052CB7`
- Motohashi 1976 classical Bombieri-type induction paper,
  `literature/motohashi_1976_induction_BV.pdf`
  `C07DB13F6AE4750E8FFF4FB7122F2A44374669CA484CAFD1151B4B3E370F096C`

For the Motohashi PDF I used local `pdftotext` only (no OCR).  Its displayed property (C) is a maximal square-root-level Bombieri distribution condition for arithmetic functions, and Theorem 1 preserves it under convolution when the component functions satisfy the stated hypotheses.

## 2. Route106 terminal coordinate, written with the giant prime explicit

Recall

\[
Q_R(y)=\sum_{\substack{c\mid y\\c>R}}\mu(c)\log(y/c),\qquad D=\operatorname{rad}(y).
\]

Route106 gives, for `k=omega(y)>=2`,

\[
Q_R(y)=\frac1k\sum_{\substack{c\mid D\\c>R\\\kappa_R(c)>0}}
\mu(c)\kappa_R(c)
\left(\log\frac yc+\frac1{k-1}\log\frac Dc\right).
\tag{G230.1}
\]

If `c>R^2`, Route106 proves `kappa_R(c)=1` and the crossing representation is unique:

\[
 c=p m,\qquad p=P^+(c)>R,\quad m\le R.
\tag{G230.2}
\]

Since `m<p`, `p` cannot divide `m`, `m` is squarefree, and

\[
\mu(c)=\mu(pm)=-\mu(m).
\]

Write `y=c b=pmb`.  Since `c` is squarefree,

\[
\frac{\operatorname{rad}(y)}c
=\frac{\operatorname{rad}(b)}{(\operatorname{rad}(b),c)}.
\]

Thus define the exact Route106 multiplicity/log weight

\[
W_R(c,b):=
\frac1{\omega(cb)}
\left(
\log b+
\frac{1}{\omega(cb)-1}
\log\frac{\operatorname{rad}(b)}{(\operatorname{rad}(b),c)}
\right)
\tag{G230.3}
\]

when `omega(cb)>=2`.  The macroscopic-crossing part of `Q_R` is therefore

\[
Q_R^{\rm mac}(y)
=-\sum_{\substack{m\le R\\m\ {
m squarefree}}}\mu(m)
\sum_{\substack{p>R\ {
m prime}\\pm>R^2\\pmb=y}}
W_R(pm,b),
\tag{G230.4}
\]

with the `omega(y)=1` prime-power collar kept separate.

Consequently the exact **macroscopic/macroscopic** contribution to the ordinary packet is

\[
\boxed{
\begin{aligned}
\mathcal H_{\rm mac,mac}^{(0)}(N)
={}&\sum_{m_1,m_2\le R}\mu(m_1)\mu(m_2)
\sum_{\substack{p_1,p_2>R\ {
m prime}\\p_im_i>R^2}}
\sum_{\substack{b,d\ge1\\p_1m_1b+p_2m_2d=N}}
W_R(p_1m_1,b)W_R(p_2m_2,d),
\end{aligned}}
\tag{G230.5}
\]

where the `m_i` are squarefree and the displayed `W_R` terms are restricted to `omega(p_i m_i b_i)>=2` on each side.  The omitted `omega=1` cases are exactly the prime-power collar below.  Because the variables `p_i` are already prime, one may harmlessly write their unit weights as

\[
1=\frac{\Lambda(p_i)}{\log p_i};
\tag{G230.6}
\]

hence the precise prime-log denominators are visible if a prime-distribution theorem is invoked.

This is the general exact dyadic theorem-facing coordinate after Route106.  It is not the pre-Route106 `M_R` anatomy of G197/G226.

### Prime-power collar

Route106 gives

\[
Q_R(p^e)=-(e-1)\log p\qquad(p>R,e\ge2).
\]

There are `O(N^{1/2} log N)` proper prime powers `<=N`.  Also trivially

\[
|Q_R(n)|\le \tau(n)\log N=N^{o(1)}\log N.
\]

Therefore all additive pairs in which either total summand is a proper prime power contribute

\[
N^{1/2+o(1)}=o(N/\log N)
\]

up to harmless logarithms.  This collar is not the hard block.

## 3. The clean central giant-prime form: largest-first Route106 before Cauchy

The post-Bettin–Chandee modulus corridor inherited from Route097 is

\[
\frac{17}{33}<t<\frac9{17}.
\tag{G230.7}
\]

Suppose a total additive summand `x<=N` has a boundary modulus

\[
c=pm=N^{t+o(1)},\qquad t>1/2,\quad m\le R=N^{o(1)}.
\]

Then

\[
p=N^{t+o(1)}>N^{1/2+o(1)}.
\]

For large `N`, `p^2>N`, so `p` occurs only once in `x`; moreover if `x=pz`, then

\[
z=x/p<N^{1-t+o(1)}<N^{1/2-o(1)}<p.
\]

Hence **p is automatically the unique largest prime factor of x**.  This lets us use the fixed, largest-first Route106 formula (106.7) without any largest-prime sieve condition.

The first-toggle piece is

\[
A_R(p,z)
=-\sum_{\substack{m\mid\operatorname{rad}(z)\\m\le R}}
\mu(m)\log\frac z m.
\tag{G230.8}
\]

Every displayed crossing is `c=pm`; in the fixed-power corridor it is macroscopic and has unique crossing prime `p`.

The one-toggle residual can be written, before or after the second toggle, as

\[
B_R(p,z)=-(\log p)M_R(z),
\tag{G230.9}
\]

because the full divisor Möbius sum of `z>1` is zero.  The second toggle boundaryizes (G230.9), but its crossing prime is at most `P^+(z)<N^{1-t+o(1)}`.  In particular, when `t>=17/33+o(1)`, every second-toggle crossing has exponent at most

\[
1-t+o(1)\le \frac{16}{33}+o(1)<\frac{17}{33}.
\]

Therefore the Route097 central boundary corridor `(17/33,9/17)` is represented entirely by the **first-toggle A branch** of the largest-first decomposition.  This is the key clean coordinate absent from the older G197 `M_R` picture.

Writing `z=mb`, the central first-toggle piece is

\[
A_R(p,z)=-\sum_{m\le R}\mu(m)\sum_{z=mb}\log b.
\tag{G230.10}
\]

On both additive sides, the central/corridor dyadic block is therefore exactly

\[
\boxed{
\begin{aligned}
\mathcal A(C_1,C_2;B_1,B_2)
={}&\sum_{m_1,m_2\le R}\mu(m_1)\mu(m_2)
\sum_{\substack{p_i\ {
m prime}\\p_im_i\sim C_i}}
\sum_{\substack{b\sim B_1,d\sim B_2\\
 p_1m_1b+p_2m_2d=N}}
\log b\log d,
\end{aligned}}
\tag{G230.11}
\]

with `m_i` squarefree.  There is no `omega` multiplicity in this chosen canonical representation.

For a fixed-proportion additive region `x,y\asymp N`, if

\[
C_i=N^{t_i+o(1)},
\]

then

\[
p_i=N^{t_i+o(1)},\qquad
B_i=N^{1-t_i+o(1)}.
\tag{G230.12}
\]

In the corridor,

\[
\frac{8}{17}<1-t_i<\frac{16}{33},
\tag{G230.13}
\]

i.e. the dense complement is genuinely near square-root length, not an FR/Wright tiny short variable.

Additive endpoint collars of power-saving width are harmless: if `min(x,N-x)<=N^{1-delta}`, then the trivial bound on `Q_R` gives `O(N^{1-delta+o(1)})=o(N/log N)`.  Thus any positive-density hard sector has both total summands `N^{1+o(1)}`, and (G230.12) is the relevant length geometry.

## 4. Legal summation order 1: fix cofactors and sum the two giant primes

From (G230.11), fixing `m_1,m_2,b,d` gives the binary prime linear equation

\[
(m_1b)p_1+(m_2d)p_2=N.
\tag{G230.14}
\]

For a single fixed coefficient pair this is a binary Goldbach-type linear form.  It is not turned into a one-prime asymptotic by any of the cited distribution theorems.  Summing `p_1,p_2` first therefore exposes, rather than removes, a binary-prime correlation.

Fixing `p_2,m_2,d` instead gives

\[
p_1m_1b=N-p_2m_2d,
\]

so `p_1` is a prime divisor of one specific integer after `m_1,b` are fixed; this is not an arithmetic-progression average.

Conclusion: the direct prime-first order has no existing theorem interface.

## 5. Legal summation order 2: expose one giant prime and use prime AP/BV on the other

Fix the second boundary modulus

\[
q=c_2=p_2m_2.
\]

For fixed `m_1,b`, (G230.11) implies

\[
p_1m_1b\equiv N\pmod q.
\tag{G230.15}
\]

After the harmless subpower gcd split `g=(m_1,q)` (no solutions unless `g|N`), the primitive modulus is `q/g=N^{t_2+o(1)}`.  Classical prime Bombieri–Vinogradov applied to `p_1` itself would require

\[
q/g\lesssim P_1^{1/2}(\log N)^{-B},
\]

hence at exponent level

\[
t_2<\frac{t_1}{2}.
\tag{G230.16}
\]

But in the central corridor

\[
t_2>\frac{17}{33},\qquad
\frac{t_1}{2}<\frac9{34},
\]

so (G230.16) is impossible by a huge margin.

If instead one invokes square-root Bombieri distribution for the whole convolution `p_1*b` of total length `X=N^{1+o(1)}`, the modulus ceiling is `X^{1/2}`, again below `N^{17/33}`.

Thus classical BV does not cover the central double-giant block.

For noncentral scales, an AP discrepancy may exist when one boundary exponent is much smaller.  This does **not** by itself estimate the full reflected boundary correlation, because the opposite-side quotient carries its own Route106 boundary weight.  No positive-density ordinary sector was certified from this observation.

## 6. Maynard III after the exact coordinate change

Maynard III Proposition `prpstn:Zhang` (primary source `Uniform.tex`) assumes

\[
Q_1Q_2=X^{1/2+\delta},
\]

\[
Q_1^7Q_2^{12}<X^{4-10\varepsilon},
\tag{G230.17}
\]

and, for the Siegel–Walfisz convolution factor of length `N_M`,

\[
X^{2\delta+\varepsilon}Q_1<N_M<X^{1-\varepsilon}/Q_1.
\tag{G230.18}
\]

In G230 coordinates `X=p_1b=N^{1+o(1)}` and the outer boundary modulus is

\[
q=p_2m_2=N^{t_2+o(1)},\qquad m_2=N^{o(1)}.
\]

There are only two genuine allocations of the prime×subpower modulus to `(Q_1,Q_2)`.

### 6.1 `Q_1` subpower, `Q_2` giant

Then (G230.17) requires

\[
12t_2<4,
\]

so `t_2<1/3`, impossible in the central corridor.

### 6.2 `Q_1` giant, `Q_2` subpower

Now (G230.17) only asks `7t_2<4`, which is compatible with `t_2<9/17<4/7`.  The length condition kills the mapping.

Here `delta=t_2-1/2+o(1)`, so the lower exponent in (G230.18) is

\[
2\delta+t_2=3t_2-1.
\]

If the SW factor is the prime variable `p_1` of exponent `t_1`, the upper inequality gives

\[
t_1<1-t_2,
\]

impossible for `t_1,t_2>1/2`.

If the SW factor is the dense `b` variable of exponent `1-t_1`, then (G230.18) requires

\[
3t_2-1<1-t_1<1-t_2.
\tag{G230.19}
\]

The left inequality implies

\[
t_1+3t_2<2.
\tag{G230.20}
\]

Yet throughout the open corridor

\[
t_1+3t_2>4\cdot\frac{17}{33}=\frac{68}{33}=2+\frac{2}{33}.
\]

So even the favorable giant-in-`Q_1` allocation fails by a fixed exponent gap.

Maynard's other factorable-modulus interfaces need genuine intermediate factors.  A boundary modulus `pm`, `m=N^{o(1)}`, has no polynomial-scale intermediate divisor; this is the post-Route106 version of the Route097/G197 factorability obstruction.

## 7. Yang 2026 after the exact coordinate change

Yang's equation (1.2) and Theorem 1.2 have an arbitrary divisor-bounded modulus slot

\[
d\sim X^\theta
\]

and a well-factorable modulus slot `q`, with the convolution written as `l*p` and

\[
0<\theta<\nu-\varepsilon,
\tag{G230.21}
\]

where `l~X^nu` and the other factor is prime.

The only natural central mapping is

- prime `p` = G230 giant `p_1`;
- `l` = dense factor `b`, so `nu=1-t_1+o(1)`;
- unrestricted modulus `d` = opposite boundary `p_2m_2`, so `theta=t_2+o(1)`.

But

\[
t_2-(1-t_1)=t_1+t_2-1>rac1{33}
\tag{G230.22}
\]

throughout the corridor, so (G230.21) fails uniformly.

Putting the giant boundary into Yang's well-factorable slot also fails structurally.  For the balanced split of its level, a nonzero sequence supported on `q=pm` with `m=N^{o(1)}` and `p\asymp q` cannot be expressed as a convolution of two bounded sequences each supported below the square-root scale: every divisor is either subpower or giant.  Thus the prime-shell boundary weight is not well-factorable in Yang's sense.

There is an additional independent issue: Yang's displayed constants are `<<_{a,A,epsilon}`, i.e. the residue is fixed, while the Goldbach coordinate has a residue derived from the growing target `N` after the gcd split.  The scale obstruction already suffices; the residue issue is not being used to manufacture the no-go.

## 8. Fouvry–Radziwill and Wright after the exact coordinate change

Both FR and Wright estimate an outer modulus average

\[
\sum_{q\sim Q}|E(\alpha,\beta,M,N,q,a)|
\]

for a convolution `MN\asymp X`, with one sequence Siegel–Walfisz and with strong restrictions on the short factor when `Q` exceeds `X^{1/2}`.

In the central G230 block the convolution is

\[
p_1\cdot b,
\]

with short length exponent

\[
\beta=1-t_1\in(8/17,16/33).
\]

The outer modulus has exponent `t_2`.

### 8.1 Wright improved condition (i)

Wright's Corollary `cor1.1.5` permits

\[
N_{\rm short}\le Q^{-33/28}X^{17/28-\varepsilon}.
\]

At exponent level this asks

\[
1-t_1\le \frac{17}{28}-\frac{33}{28}t_2-\varepsilon.
\tag{G230.23}
\]

At the **lower endpoint** `t_2=17/33`, the right side is exactly

\[
\frac{17}{28}-\frac{33}{28}\frac{17}{33}=0.
\]

For every interior `t_2>17/33` it is negative, while the actual short factor has exponent at least `8/17>0`.  Hence there is no overlap at all.

Wright's alternatives (ii)/(iii) impose

\[
Q\le X^{45/89-\varepsilon},\qquad \frac{45}{89}=0.505617\ldots<\frac{17}{33}.
\]

### 8.2 Fouvry–Radziwill condition (i)

FR requires

\[
N_{\rm short}\le Q^{-11/12}X^{17/36-\varepsilon}.
\]

At `t_2=17/33`, again the allowed short exponent is exactly zero:

\[
\frac{17}{36}-\frac{11}{12}\frac{17}{33}=0.
\]

Its alternatives have

\[
Q\le X^{53/105-\varepsilon},\qquad
\frac{53}{105}=0.504761\ldots<\frac{17}{33}.
\]

Thus the post-BC boundary corridor starts exactly where the strongest FR/Wright modulus endpoint is attained only in the degenerate **subpower-short-variable** limit.  G230 has a near-square-root dense factor instead.  This is a precise theorem-interface seam, not a qualitative mismatch.

Wright's fixed-factor improvement in the Kloosterman denominator does not remove this problem: its final dispersion corollary is still an outer `q`-average for an unbalanced convolution.  The cutoff `R` in G230 is not automatically Wright's fixed complementary divisor parameter.

## 9. Legal summation order 3: Linnik dispersion before Cauchy

The closest existing mechanism is exactly FR/Wright: keep an outer modulus average, run Linnik dispersion, and take Cauchy only after the structured average has been formed.

G230 improves the input structure further because on every macroscopic boundary

\[
q=pm,\qquad m\le R,
\]

and this representation is unique.  Therefore one could hope for additional cancellation from the prime `p` and the signed subpower cofactor before the FR/Wright Cauchy step.

However, neither FR nor Wright has a theorem whose hypotheses exploit **prime×subpower outer moduli** in exchange for allowing a near-balanced convolution at

\[
Q=X^{17/33+o(1)}\text{ to }X^{9/17+o(1)}.
\]

Their stated estimates already fail the length inequalities above.  Maynard covers near-balanced convolutions only by demanding factorability of the modulus, which the prime×subpower boundary lacks.

This produces a genuine “gap between theorem families”:

- Maynard: near-balanced convolution available, but modulus must split at polynomial scales;
- FR/Wright: nonfactorable general modulus average above `1/2` available, but convolution must be extremely unbalanced;
- G230 boundary: near-balanced convolution **and** prime×subpower nonfactorable modulus.

No cited theorem occupies this intersection.

## 10. Legal summation order 4: additive Fourier / circle method

For the canonical first-toggle block define schematically, after dyadic localization,

\[
F_i(\alpha)=
\sum_{m\le R}\mu(m)
\sum_{p\sim P_i(m)}
\sum_{b\sim B_i}\log b\,e(\alpha pmb).
\tag{G230.24}
\]

Then

\[
\mathcal A=\int_0^1F_1(\alpha)F_2(\alpha)e(-N\alpha)\,d\alpha.
\tag{G230.25}
\]

This is an exact circle-method formulation of (G230.11).

A raw Parseval/Cauchy step is far too lossy even before the subpower cofactor sum.  Restrict to the legal `m=1` piece, with `P=N^t`, `B=N^{1-t}`, `t>1/2`.  Since a number `pb<=N` cannot have two distinct prime factors both exceeding `sqrt(N)`, the representations `(p,b)` in this piece are unique in the giant prime.  Hence

\[
\int_0^1|F_{m=1}(\alpha)|^2d\alpha
\asymp
\sum_{p\sim P}\sum_{b\sim B}(\log b)^2
\asymp N\log N.
\tag{G230.26}
\]

The direct Cauchy estimate for the product of two such pieces is therefore on the order of `N log N`, whereas the desired scale is `o(N/log N)`.  This loses roughly two logarithms even in the simplest giant-prime subpiece.

This does **not** rule out a nontrivial minor-arc theorem.  It shows only that the missing input would have to be a genuine bilinear prime×dense exponential-sum/dispersion estimate preserving the signed boundary structure, not Parseval plus an absolute value.  None of the cited sources states such a fixed-`N` additive theorem in the required near-balanced prime×subpower-modulus range.

## 11. Multiple crossings and the `<=R^2` collar

Route106 proves

\[
\kappa_R(c)\ge2\implies c\le R^2=N^{o(1)}.
\]

This is useful and genuinely separates the macroscopic unique-giant boundary from the multiple-crossing collar.

Classical prime BV and the Möbius-BV input used in Route100 have enormous modulus room at `R^2`.  Thus one-variable progression discrepancies attached to this collar are accessible.  But the ordinary packet is a **simultaneous reflected additive correlation**: after fixing one small boundary modulus the opposite-side Route106 weight remains evaluated on the complementary quotient.  A one-variable discrepancy bound alone does not certify the entire collar as `o(N/log N)`.

Accordingly I record the `<=R^2` branch as a real partial interface, but not as a completed positive-density sector.

## 12. Exact rational endpoint check

A read-only rational-arithmetic check gave:

- corridor: `17/33 = 0.515151...`, `9/17 = 0.529411...`;
- dense exponent interval: `8/17 = 0.470588...` to `16/33 = 0.484848...`;
- Wright condition-(i) short exponent at `t=17/33`: exactly `0`;
- FR condition-(i) short exponent at `t=17/33`: exactly `0`;
- minimum Maynard quantity `t1+3t2`: `68/33 = 2 + 2/33`;
- minimum Yang gap `theta-nu`: `1/33`;
- classical-prime-BV maximum `t1/2` in the corridor: `9/34=0.264705...`, versus `t2>=17/33`;
- Wright alternate modulus ceiling `45/89=0.505617...`;
- FR alternate modulus ceiling `53/105=0.504761...`.

These identities are exact rational comparisons, not numerical heuristics.

## 13. Classification: no certified positive-density sector from present theorems

I did **not** find a legal current-theorem route proving an `o(N/log N)` bound for a positive-density ordinary macroscopic double-boundary sector after Route106.

The strongest certified statement is instead an explicit theorem-interface no-go for the natural central double-giant sector:

\[
17/33<t_1,t_2<9/17,
\qquad x,y\asymp N.
\]

In that sector the giant-prime exposure is especially clean (G230.11), but:

1. classical prime BV would require `t_2<t_1/2`;
2. Maynard with subpower `Q_1` requires `t_2<1/3`; with giant `Q_1` its length conditions imply `t_1+3t_2<2`, contradicted by `68/33>2`;
3. Yang's unrestricted-modulus mapping requires `t_2<1-t_1`, contradicted by a `>=1/33` exponent gap, while the well-factorable mapping is structurally impossible;
4. FR/Wright allow modulus exponent `17/33` only when the short convolution exponent has collapsed to `0`, whereas G230's dense factor exponent is `~0.47--0.485`;
5. raw Fourier Cauchy loses the needed logarithmic scale.

This is a constructive no-go: it identifies the exact missing intersection of theorem hypotheses.

## 14. Minimal new theorem interface that would suffice

There are two useful formulations.

### 14.1 Literal boundary-correlation theorem (minimal object)

For fixed `eta>0`, let `R=exp((log log(3N))^3)`.  For dyadic `C_i=N^{t_i+o(1)}` in a compact part of the central corridor, define the macroscopic Route106 boundary sum by the exact weights (G230.3):

\[
\mathcal B_R(C_1,C_2;N)
:=
\sum_{\substack{m_1,m_2\le R}}
\mu(m_1)\mu(m_2)
\sum_{\substack{p_i\ {
m prime}\\p_im_i\sim C_i}}
\sum_{\substack{b,d\\p_1m_1b+p_2m_2d=N}}
W_R(p_1m_1,b)W_R(p_2m_2,d).
\tag{G230.27}
\]

A theorem proving, uniformly in this range,

\[
\boxed{
\mathcal B_R(C_1,C_2;N)\ll_{A,\eta}N(\log N)^{-A}
}
\tag{G230.28}
\]

(or merely `o(N/log N)`) after the prime-power collar is removed would directly close that ordinary macroscopic/macroscopic boundary block.  This is the literal minimal target and preserves all Route106 multiplicity/log weights before Cauchy.

### 14.2 Standard-form sufficient dispersion theorem

A more reusable analytic theorem would be a **maximal Bombieri–Vinogradov/dispersion estimate for a near-balanced prime×dense convolution to prime×subpower moduli**.

Let

\[
\mathcal Q_R(Q)=\{q\sim Q:q=pm,\ p=P^+(q)\text{ prime},\ m\le R,\ q>R^2\}.
\]

For `PB\asymp X`, define the convolution

\[
a_{P,B}(n)=\sum_{\substack{pb=n\\p\sim P\ {
m prime}\\b\sim B}}\log b.
\]

The missing theorem should be uniform for

\[
P=X^{t+o(1)},\quad B=X^{1-t+o(1)},\quad
Q=X^{s+o(1)},\qquad
17/33+\eta\le t,s\le9/17-\eta,
\]

for growing residues `|a|<=X` and subpower multipliers/gcd splits, and should give a maximal estimate of the form

\[
\boxed{
\sum_{q\in\mathcal Q_R(Q)}
\max_{Y\le X}
\left|
\sum_{\substack{n\le Y\\n\equiv a\ (q)}}a_{P,B}(n)
-\frac1{\phi(q)}
\sum_{\substack{n\le Y\\(n,q)=1}}a_{P,B}(n)
\right|
\ll_{A,\eta}\frac{X}{(\log X)^A}.
}
\tag{G230.29}
\]

Crucially, (G230.29) is **not** a theorem for all moduli: it only asks for the terminal Route106 family `q=prime × subpower`.  It also asks for a near-balanced convolution, which is exactly where FR/Wright fail and where Maynard presently needs modulus factorability.

A maximal form lets the smooth canonical quotient weight `log((N-hn)/q)` in (G230.11) be inserted by Abel summation.  To turn the resulting centered estimate into the raw boundary block one must also preserve the signed `mu(m)` principal-term recombination; the Route100 `mu/phi` zero mechanism is the natural candidate, but I have **not** certified all gcd- and dyadic-weight bookkeeping for that principal term here.  Thus (G230.29) is the clean standard-form analytic missing input, while (G230.28) is the literal sufficient theorem for the exact boundary object.

## 15. Final research status

- Route106 giant-prime exposure: used exactly and not collapsed back to pre-Route106 G197 anatomy.
- General macroscopic boundary form with all multiplicity/log weights: derived in (G230.5).
- Clean central post-BC first-toggle form: derived in (G230.11).
- Prime powers: absolutely negligible collar.
- Classical BV / Maynard / Yang / FR / Wright: exact theorem-hypothesis checks completed.
- Circle method / raw Cauchy: exact Fourier formulation and scale loss recorded.
- Linnik-before-Cauchy: identifies a missing prime×subpower-modulus near-balanced dispersion theorem; no cited theorem fills it.
- `<=R^2` multiple-crossing collar: genuine one-variable BV interface, not a completed simultaneous fixed-`N` estimate.
- Positive-density ordinary boundary sector proved `o(N/log N)`: **NONE CERTIFIED**.
- Explicit theorem-interface no-go: **YES**, for the natural central double-giant corridor.
- Goldbach conjecture: **OPEN**.
