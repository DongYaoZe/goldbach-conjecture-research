# G200 TRACE — constructive balanced-semiprime modulus research

## Session / scope

- Durable child: `goldbach-g200-260830`
- Fresh Goal-mode logical session: `s_6d8db450d5e25a830fcf6da9`
- Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`
- Owned write scope: `outputs/G200` only.
- No Lean/lake was run. No push was performed.

Task: on the symmetric line

\[
A=C=N^t,\qquad \frac{17}{33}<t<\frac9{17},
\]

restrict to the arithmetic cell

\[
a=q_1q_2,\qquad c=p_1p_2,
\]

where all four primes lie in fixed dyadic windows of size

\[
P:=N^{t/2}.
\]

Audit every legal **pre-Cauchy** attempt to exploit this four-prime factorization, restore all four prime families, and either obtain a nonempty fixed exponent interval or isolate the first exact theorem/exponent mismatch.

## Project sources read independently

Read in full before relying on their conclusions:

- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G200.md`.
- `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`.
- `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`.
- `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`.
- `synthesis/PARENT_ROUTE_098_balanced_semiprime_residual.md`.
- `outputs/G167/RESULT.md`, `G168`, `G176`, `G177`, `G178`, `G180`, `G181`, `G182`, `G183`, `G187`, `G188`.

`outputs/G179/RESULT.md` is absent in the workspace. I read `tasks/G179.md` instead and do not attribute any result to a nonexistent G179 result file.

The project-side facts used only as orientation were then rechecked against primary theorem statements wherever they matter below.

## Primary sources checked

### Maynard III — Uniform residue classes

Primary TeX:
`outputs/G127/sources/maynard_III/Uniform.tex`

SHA-256:
`e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`

Relevant source lines:

- 337–347: `prpstn:MainProp` (Type II).
- 397–408: `prpstn:Zhang`.
- 420–433: `prpstn:Triple`.

Important literal hypotheses:

\[
QR=x^{1/2+\delta},\qquad
x^{6\delta}(\log x)^C\le R\le x^{1/10-3\delta}(\log x)^{-C}
\]

for `MainProp`, and

\[
Q_1Q_2=x^{1/2+\delta},\qquad Q_1^7Q_2^{12}<x^{4-10\epsilon}
\]

for `Zhang`.

`Triple` has only one arbitrary sequence `alpha_m`; its other three variables are **unweighted smooth sums** with smooth cutoffs `psi_i`. It is therefore not a theorem for two prime-indicator coefficient sequences plus an arbitrary third sequence.

### Maynard I — Fixed residue classes

Primary TeX:
`outputs/G127/sources/maynard_I/Fixed.tex`

SHA-256:
`f41d78f804bb2295a5b3379fc32020ef99edb81446b45c4c72dc6126ad36cc68`

Relevant source lines:

- line 122: global condition `Q_1^{12}Q_2^7 < x^{4-100 epsilon}`.
- 866ff: `prpstn:4Primes`.
- 882ff: `prpstn:3Primes`.
- 1144–1160: `prpstn:TripleRough`.
- 1990ff: `prpstn:TripleDivisor`.

`TripleRough` explicitly assumes

\[
Qx^\epsilon<KL,\quad QK<x^{1-2\epsilon},\quad
KL<\frac{x^{153/224-10\epsilon}}{Q^{1/7}},\quad
KL^4<\frac{x^{57/32-10\epsilon}}Q,
\]

with arbitrary divisor-bounded coefficient sequences, two of which are rough/Siegel–Walfisz. Thus it is a genuinely relevant pre-Cauchy candidate and was tested in all distinct placements of `(p_1,p_2,d)` below.

### Maynard II — well-factorable moduli

Primary PDF:
`outputs/G40/maynard_well_factorable.pdf`

SHA-256:
`04516b141dfac689f317d533189eabf9b50cec200706159aaa3d8dbe1e25bfb4`

The source definition requires a well-factorable (or triply well-factorable) modulus weight to refactor for **every** admissible prescribed factorization of the level. A weight supported on semiprimes with both prime factors pinned to `~Q^{1/2}` is not well-factorable in that sense.

Proposition 5.2 was read directly from the PDF. Its key range is

\[
Q\le (x/M)^{2/3-3\epsilon}.
\]

### Bettin–Chandee

Primary TeX:
`outputs/G55/bettin_chandee_primary.tex`

SHA-256:
`6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`

Theorem `thm:boundTri` begins at line 200. It is a three-sequence trilinear Kloosterman-fraction theorem. The proof's first decisive operation is Cauchy in one arbitrary coefficient family. Splitting either long Möbius variable into two prime factors does not create a four-linear theorem input.

### Wright

Primary source:
`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`

SHA-256:
`c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`

Theorem `BCimprovement` begins at line 119. It improves Bettin–Chandee with one factor `R` **fixed**. The proof still uses Cauchy. Any application to a balanced semiprime must restore the missing moving prime family afterwards.

### Pascadi, current non-abelian amplification paper

Current arXiv HTML independently opened during this child:
`https://arxiv.org/html/2511.08445v2`

The current source contains the balanced semiprime-modulus bilinear Kloosterman-sum theorem and the general divisor-sensitive theorem (Theorem 7.1 in the HTML inspected). These are genuine power-saving results for matrices of classical Kloosterman sums

\[
S(am,n;c)=\sum_{x\bmod c}^{*} e_c(amx+n\bar x),
\]

including favorable factorization of `c`.

The source also has a modulus-average corollary with a **fixed common divisor**. It does not average the common divisor as a second moving prime family.

### Fouvry–Kowalski–Michel trace functions

Primary TeX cache:
`outputs/G206/sources/fkm_1211.6043.tar.ungz`

SHA-256:
`71a2fe608e44a5313d07d4b3b7066a82b68cc237913df74af7caad9b7ea6ab1e`

Despite its extension, this file is the plain uncompressed TeX source.

Relevant lines:

- 550ff: `primesumthm`, trace weights vs primes **modulo one prime `p`**.
- 1092ff: `typeIIsumthm`, again one prime modulus.
- 2428ff: `equidthm`, the paper's almost-prime-modulus application.

The source explicitly notes that the nontrivial prime-sum threshold is about `X ~ p^{3/4}`. Its almost-prime-modulus application uses CRT multiplicativity of hyper-Kloosterman sums and two separate prime-modulus equidistribution statements; it is not a prime-sum theorem for a product of two independently moving prime-modulus trace functions.

### Iwaniec — prime-moduli large sieve

Primary PDF:
`literature/iwaniec_2022_large_sieve_prime_moduli.pdf`

SHA-256:
`86c22dd08687effb6e458e45c33ef4220f3f02860575eb488d87be6db29a568b`

Theorem 2 is a mean-square large sieve over **prime denominators** for linear additive characters

\[
\sum_n a_n e(an/q),
\]

with the sum over all reduced residues `a (mod q)`. Its proof is already a squared/duality framework. It does not estimate an incomplete reciprocal-prime phase with a second CRT component attached.

### DFI provenance limitation

The exact paper was independently identified as

W. Duke, J. Friedlander, H. Iwaniec,
*Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), 23–43,
DOI `10.1007/s002220050135`.

Crossref and Semantic Scholar independently confirmed the bibliographic identity; Semantic Scholar currently marks the full text closed. The official Springer PDF endpoint returned an HTML access page, and the legacy UCLA author URL is no longer reachable from the current environment. Therefore I do **not** use any numerical DFI exponent as a decisive independent premise in G200. This source-access gap does not weaken the certificate below: the stronger Bettin–Chandee three-sequence theorem and the more promising newer Maynard/Pascadi/FKM interfaces already fail independently for exact reasons.

---

## Exact balanced-cell object and required saving

Suppressing fixed smooth dyadic weights and harmless `N^{o(1)}` factors, the Route098 high–high off-zero term on the balanced semiprime cell has the shape

\[
E_{\rm bal}
\asymp
N^{1-2t}
\sum_{\substack{q_1,q_2\sim P\\q_i\ {m prime}}}
\sum_{\substack{p_1,p_2\sim P\\p_i\ {m prime}}}
\sum_{1\le h\ll H}
\nu_h\,
 e_{q_1q_2}\!\left(Nh\,\overline{p_1p_2}\right),
\tag{T.1}
\]

with

\[
P=N^{t/2},\qquad H=N^{2t-1}.
\tag{T.2}
\]

Both Möbius signs are `+1` on this cell.

The raw number of terms is

\[
\asymp \frac{P^4H}{(\log N)^4}
=\frac{N^{4t-1}}{(\log N)^4}.
\tag{T.3}
\]

The target `E_bal=o(N/log N)` requires the raw oscillatory sum in (T.1) to be

\[
o\!\left(\frac{N^{2t}}{\log N}\right).
\tag{T.4}
\]

Thus, compared with raw counting, one needs a power saving of at least

\[
N^{2t-1+o(1)}.
\tag{T.5}
\]

If a theorem saved `P^{-sigma}` in just **one** balanced prime family while retaining the other three, then

\[
\frac{\sigma t}{2}>2t-1
\quad\Longleftrightarrow\quad
\sigma>4-\frac2t.
\tag{T.6}
\]

Across the full corridor the right side rises from

\[
\frac2{17}\quad\text{at }t=\frac{17}{33}
\]

to

\[
\frac2{9}\quad\text{as }t\nearrow\frac9{17}.
\]

Hence a uniform one-family saving `P^{-1/4}` would close the **entire strict corridor** with fixed power margin. The missing theorem is therefore not required to be fantastically strong; it must instead keep the four-factor arithmetic visible before Cauchy.

---

## Attempt A — Maynard III Type II with a balanced prime modulus factor

Take the outer modulus `a=q_1q_2~N^t`. In `MainProp`, `QR=x^{1/2+delta}` gives

\[
\delta=t-\frac12.
\]

A legal use of the visible factorization has `R~P=x^{t/2}`. The source upper bound on `R` gives

\[
\frac t2 < \frac1{10}-3\left(t-\frac12\right)
=\frac85-3t,
\]

hence

\[
\boxed{t<\frac{16}{35}}.
\tag{A.1}
\]

This is already below `1/2`, so it is empty in G200.

For `prpstn:Zhang`, balanced `Q_1=Q_2=x^{t/2}` gives

\[
Q_1^7Q_2^{12}=x^{19t/2}<x^{4-10\epsilon},
\]

so in the epsilon-free limit

\[
\boxed{t<\frac8{19}}.
\tag{A.2}
\]

Again empty. The same obstruction appears in the fixed-residue 3-prime/4-prime propositions through their global `Q_1^{12}Q_2^7<x^4` condition.

`SecondProp` requires a genuinely smaller third factor `Q_3`; the balanced semiprime has only two factors both of size `x^{t/2}`, so its factor geometry is not present.

## Attempt B — Maynard III `Triple`

This is the one Maynard III proposition whose raw scale condition is not immediately fatal in this corridor. But source lines 420–433 show the exact input:

- one arbitrary sequence `alpha_m`;
- three **smooth unweighted** variables `n_1,n_2,n_3`.

Our exact arithmetic cell requires at least two independent prime indicators `1_{p_1 prime}`, `1_{p_2 prime}` while retaining the `d`-weight. Replacing a smooth `n_i` sum by a prime-indicator sequence is not an allowed specialization of the theorem. Decomposing the prime indicators first by Heath–Brown/Vaughan returns to Type-II/prime-product propositions and their failed factor inequalities.

Thus the first failure here is a **theorem-input mismatch**, not a numerical exponent.

## Attempt C — Maynard I `TripleRough`, all placements

Let the three product factors be `p_1,p_2,d`, with exponents

\[
\frac t2,\quad \frac t2,\quad 1-t,
\]

and modulus scale `Q=x^t`.

There are only three distinct placements up to swapping the equal primes.

1. `(K,L,M)=(P,P,D)`: then `KL=x^t=Q`, contradicting the strict source condition
   \[
   Qx^\epsilon<KL.
   \]

2. `(K,L,M)=(P,D,P)`: the source condition
   \[
   KL<x^{153/224}/Q^{1/7}
   \]
   becomes
   \[
   1-\frac t2<\frac{153}{224}-\frac t7,
   \]
   i.e.
   \[
   \boxed{t>\frac{71}{80}}.
   \tag{C.1}
   \]
   Empty here.

3. `(K,L,M)=(D,P,P)`: `QK=x^{t+1-t}=x`, contradicting
   \[
   QK<x^{1-2\epsilon}.
   \]

So `TripleRough` has **no legal placement** in the G200 corridor.

## Attempt D — Maynard II well-factorable / Proposition 5.2

The balanced semiprime modulus indicator is not a well-factorable weight because both prime factors are pinned near `Q^{1/2}` and cannot be refactored at arbitrary prescribed scales.

Even granting the most favorable exact mapping into Proposition 5.2, place the unrestricted `d`-weight in its arbitrary `M` sequence:

\[
M=x^{1-t},\qquad Q=x^t.
\]

Then

\[
Q\le (x/M)^{2/3-3\epsilon}
\]

would require, ignoring epsilon,

\[
t\le \frac{2t}{3},
\]

impossible for `t>0`. Thus there is an exponent failure even before the prime-support issue of its other factors is considered.

## Attempt E — direct Bettin–Chandee after semiprime restriction

Bettin–Chandee has only three arbitrary coefficient sequences. Grouping

\[
a=q_1q_2,\qquad c=p_1p_2
\]

back into the two long variables exactly returns the Route094 geometry. The semiprime restriction improves only logarithmic density / L2 norms, not the power exponents.

The binding symmetric first term is

\[
E_{BC,1}=N^{\frac{3+33t}{20}+o(1)}.
\tag{E.1}
\]

Its excess over `N` is

\[
\frac{33t-17}{20}>0
\tag{E.2}
\]

for every fixed `t>17/33`. No power of `log N` from prime sparsity can absorb this fixed positive power.

At the **single endpoint** `t=17/33`, the prime-density logs may improve an equality-scale estimate, but G200 asks for the strict corridor and a nonempty exponent interval. There is no open interval obtained this way.

## Attempt F — Wright with one fixed semiprime factor

Fix, for example, `q_2~P` and apply Wright's fixed-`R` theorem to the remaining trilinear variables. This can improve a **fixed slice**.

Restoring the moving `q_2` family is mandatory. The source-facing binding exponent after that restoration is

\[
N^{(37t+1)/20+o(1)}.
\tag{F.1}
\]

At the left endpoint this is already

\[
\frac{37(17/33)+1}{20}=\frac{331}{330}>1,
\]

and it increases with `t`. Hence

\[
\boxed{(37t+1)/20>1\quad\text{throughout }t>17/33.}
\tag{F.2}
\]

A fixed-factor theorem cannot be promoted to the full arithmetic cell by omitting the restoration cost.

## Attempt G — reciprocity / partial CRT

For coprime `a,c`, additive reciprocity swaps the reciprocal phase between the two long variables, up to a smooth low-frequency factor. On `A=C=N^t` this does not change any scale.

CRT gives schematically

\[
e_{q_1q_2}(k\overline{p_1p_2})
=
 e_{q_1}(k\,\overline{p_1p_2q_2})
 e_{q_2}(k\,\overline{p_1p_2q_1}),
\tag{G.1}
\]

up to the standard CRT normalization. This exposes two prime-modulus trace factors, but **both depend on the same moving prime variables**. Reciprocity merely exchanges the roles of the `p` and `q` pairs. No factor becomes a harmless coefficient without destroying the cancellation in the other component.

## Attempt H — prime-modulus trace functions / simultaneous averaging

For one fixed prime modulus, the reciprocal additive character

\[
x\mapsto e_q(A\bar x)
\]

is a bounded-conductor rank-one trace function on `F_q^*`. Since the moving prime interval has length `~q` in the balanced cell, the Fouvry–Kowalski–Michel prime theorem would be strong enough **if only one such trace factor were present**.

But after CRT the prime variable is weighted by a product

\[
K_{q_1}(p)\,K_{q_2}(p),
\tag{H.1}
\]

where `q_1,q_2` are distinct moving primes of the same size. FKM's theorem is over one finite field / one prime modulus and does not allow an arbitrary second moving prime-modulus trace factor as a coefficient sequence.

Treating the product as a periodic function modulo `q_1q_2` produces a composite modulus of size `P^2`, while the prime variable has length only `P`, exactly the square-root scale of the composite modulus. The prime-modulus `X~p^{3/4}` theorem does not extend to this composite-ring object.

The FKM source's own almost-prime-modulus application confirms the distinction: it uses twisted multiplicativity of **complete hyper-Kloosterman sums** and separate Sato–Tate equidistribution in each prime modulus; it does not prove cancellation for a prime sum carrying a product such as (H.1).

Therefore the first exact missing theorem interface in this route is:

> a prime-sum / bilinear estimate that keeps a product of two independently moving prime-modulus reciprocal trace factors visible before Cauchy.

That is precisely the four-prime structure G200 was asked to search for.

## Attempt I — Iwaniec prime-moduli large sieve

The 2022 prime-moduli large sieve estimates

\[
\sum_{q\sim Q,\ q\ {m prime}}\sum_{a\bmod q}^{*}
\left|\sum_n a_n e(an/q)\right|^2.
\]

It is a **linear additive phase in `n`**, summed over all residues after squaring/duality.

Our CRT component is instead

\[
e_{q_1}(k\overline{p_1p_2q_2})
\]

with reciprocal dependence on the moving prime product, multiplied by the second CRT factor. Converting this to the large-sieve input requires completion/Fourier expansion and a square/duality step, exactly what the task asked to avoid before exploiting all four primes. Hence it does not supply the desired pre-Cauchy four-factor estimate.

## Attempt J — Pascadi before full Cauchy

This is the strongest genuinely new candidate found in the current literature because Pascadi's v2 theorem really does exploit a balanced semiprime modulus.

However, its matrix is the Kloosterman matrix

\[
S(m,n;c)=\sum_x^* e_c(mx+n\bar x).
\]

Let `F` denote the additive Fourier matrix on units (suppressing normalization) and `J` inversion. Then

\[
S(m,n;c)\quad\text{is the kernel of}\quad FJF,
\tag{J.1}
\]

whereas our bare two-prime inverse phase

\[
e_c(k\overline{p_1p_2})
\]

as a matrix in `(p_1,p_2)` is, up to harmless permutations/scalings,

\[
JFJ.
\tag{J.2}
\]

These are not the same restricted operator. Conjugating (J.2) into a Kloosterman matrix requires Fourier-transforming one or both prime-interval vectors. Their short prime supports then become dense Fourier vectors, outside the short-interval/arbitrary-coefficient support to which Pascadi's theorem is applied.

Equivalently: to manufacture the complete Kloosterman `x`-sum from our incomplete reciprocal phase, one must first complete a prime variable. That is already the structural transition to the post-Cauchy/completion regime audited in G167/G168, where the restoration/normalization loss reappears.

Pascadi's modulus-average corollary does not fix this: it averages moduli with one **fixed common divisor**. In the G200 cell that would fix, say, `q_1`; restoring the full moving `q_1` family is still required, and the kernel mismatch remains before that point.

Thus the Pascadi candidate fails by **operator/theorem shape before exponent**.

---

## Synthesis: exact missing estimate

Define the normalized raw sum

\[
\mathcal T(P,H)=
\sum_{q_1,q_2,p_1,p_2\sim P\atop \text{all prime}}
\sum_{h\le H}\nu_h
e_{q_1q_2}(Nh\overline{p_1p_2}),
\qquad
P=N^{t/2},\ H=N^{2t-1}.
\tag{S.1}
\]

A theorem of the form

\[
\mathcal T(P,H)
\ll
\frac{P^4H}{(\log N)^4}\,P^{-\sigma+o(1)}
\tag{S.2}
\]

with

\[
\sigma>4-\frac2t
\tag{S.3}
\]

would close that fixed `t`. A uniform `sigma=1/4` closes the whole strict corridor.

No primary theorem checked here supplies (S.2), or an equivalent estimate, while retaining all four prime families before Cauchy/completion.

The source failures are exact:

- Maynard `MainProp`: `t<16/35`.
- Maynard `Zhang` / fixed 3–4 prime modulus condition: `t<8/19`.
- Maynard `TripleRough`: all three placements fail; the only non-immediate one requires `t>71/80`.
- Maynard II Prop. 5.2: requires `t<=2t/3` in the favorable mapping.
- Maynard III `Triple`: coefficient-shape mismatch (three smooth unweighted factors, not two prime indicators).
- Bettin–Chandee: power excess `(33t-17)/20` for every fixed `t>17/33`.
- Wright fixed factor after restoration: `(37t+1)/20>1` throughout.
- FKM: one prime modulus only; no product of two moving prime-modulus trace weights.
- Iwaniec prime large sieve: linear additive / squared interface, not reciprocal four-prime phase.
- Pascadi: `FJF` Kloosterman matrix versus our `JFJ` inverse-phase matrix; completion destroys the short prime support and returns to the post-Cauchy regime.
- Reciprocity/CRT: exposes the missing joint theorem but does not itself save a power.

## Research verdict

No nonempty fixed interval inside

\[
\frac{17}{33}<t<\frac9{17}
\]

is certified for the **whole balanced-semiprime arithmetic cell** by the cited/current theorem interfaces.

The constructive output is a sharp theorem target rather than a vague obstruction: prove a genuinely joint two-prime-modulus prime-sum estimate for (S.1), or an equivalent four-linear pre-Cauchy theorem, with a one-prime-family saving exceeding `P^{-2/9}` uniformly (for example `P^{-1/4}`). That would be strong enough to remove the entire residual corridor without requiring the much stronger generic composite-modulus bounds that current trace-function theorems would suggest.

