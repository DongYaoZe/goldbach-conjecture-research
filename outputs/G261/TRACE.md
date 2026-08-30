# G261 TRACE — Heath--Brown identity attack A

Date: 2026-08-30
Durable child: `goldbach-g261-260830`
Logical session: `s_72d26dac54b682cea512a50a`
Session run: `r_2fd9795ee43673341e7b73ea`
Role: research / heterogeneous exploration

## T00 — scope and independence

Read `tasks/G261.md` and `00_RESEARCH_PROTOCOL.md` first. The task explicitly names G262 as an independent duplicate. I did **not** read `tasks/G262.md`, `outputs/G262/RESULT.md`, or `outputs/G262/TRACE.md`; workspace searches for Heath--Brown material explicitly excluded G262 paths.

The child write scope is stricter than the shared protocol's normal `audit/ACTIVITY.jsonl` convention: the user says **only write under `outputs/G261`**. Therefore this TRACE is the complete child-side activity record; no shared audit file was modified.

No Lean/lake command was run. No push was performed.

## T01 — accepted parent object

The current parent Route118 gives

\[
\mathcal P_R(N)=(\Lambda\oplus\nu_R)(N)
=\sum_{q<N}c_R(q)S_q(N),
\qquad
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]

with

\[
R=\exp((\log\log(3N))^3),
\]

and exact selector support

\[
q=1
\quad\text{or}\quad
R<q\le Q_A=N^{o(1)},
\]

after an arbitrary-log negligible high-q tail. Route118 already deletes the actual-modulus Type-I range after the exact identity `Lambda=mu*log`.

Route121 adds the decisive same-share fact: on every selector-retained share `y=N-dk` with `s_R(y)<=R`, no nonzero `q>1` selector correction can divide `y`. Thus the q=1 atom survives literally on the hard retained support. Smooth q-localization can isolate it.

The q=1 atom is

\[
S_1(N)=\sum_{m<N}\mu(m)\Lambda(N-m).
\]

After `Lambda=mu*log` and the square-root Mobius-BV collar, this is the same centered affine two-Mobius core as Routes111/117/121.

## T02 — source check: Heath--Brown identity

Primary source checked independently:

D. H. J. Polymath, *New equidistribution estimates of Zhang type*, Algebra & Number Theory 8 (2014), 2067--2199, arXiv:1402.0811v3.

- Lemma 3.3, equation (3.3), arXiv PDF p.16 (PDF index P15), states that for any integer `K>=1`, on `[x,2x]`,
  \[
  \Lambda
  =\sum_{j=1}^K(-1)^{j-1}\binom Kj
  \mu_{\le}^{*j}*1^{*(j-1)}*L,
  \]
  where `L(n)=log n` and
  \[
  \mu_{\le}(n)=\mu(n)1_{n\le(2x)^{1/K}}.
  \]
- The proof is finite and exact on the dyadic interval.

For G261 I choose

\[
\boxed{K=3.}
\]

Reason: `K=3` is already deep enough to expose a genuine trilinear packet with three unrestricted `1/1/L` factors, while the three Mobius factors are truncated at `(2x)^{1/3}`. A larger fixed K only increases the number of factors and logarithmic bookkeeping; it does not address the fixed-target theorem mismatch diagnosed below.

## T03 — exact multilinear packets after fixing N

Insert the K=3 identity into `S_q(N)` on a dyadic prime block `x<N-qm<=2x`. The j-th term has the exact schematic form

\[
T_{j,q}(N;x)=
\sum_{\substack{
 a_1\cdots a_j b_1\cdots b_j+qm=N\\
 a_i\le(2x)^{1/3}\\
 x<a_1\cdots a_j b_1\cdots b_j\le2x}}
\gamma_j\,
\mu(a_1)\cdots\mu(a_j)\mu(m)\log b_1,
\]

where `gamma_j=(-1)^{j-1} binom(3,j)` and `b_2,...,b_j` carry the constant-one coefficient. Smooth or ordinary dyadic localization of every factor creates only `O((log N)^6)` boxes for K=3.

A localized box has scales

\[
A_1\cdots A_jB_1\cdots B_j\asymp x.
\]

The coefficient norms are divisor-bounded of fixed order after grouping variables; the sole logarithmic coefficient contributes at most `L=log N` pointwise. This is a **genuine** multilinear form after N is fixed: the equation removes only one degree of freedom (m), leaving the prime-side factor variables free.

In particular, the j=3 term contains boxes with

\[
a_1=a_2=a_3=1,
\qquad
B_1\asymp B_2\asymp B_3\asymp x^{1/3},
\]

so three power-scale variables remain and

\[
T_{III}\sim
\sum_{b_1\sim x^{1/3}}
\sum_{b_2\sim x^{1/3}}
\sum_{b_3\sim x^{1/3}}
(\log b_1)\mu(N-b_1b_2b_3)
\]

on q=1, up to smooth cutoffs and the other K=3 terms needed for the exact identity. Thus the assigned goal “at least two long variables remain after fixing N” is achieved algebraically.

## T04 — the usable averaging source in a clean Type-I box

Consider first q=1 and a localized HB box in which one factor `v` is kept free and all other prime-side factors are grouped into `h`. The box has

\[
hv+m=N.
\]

Assume the coefficient of v is either a smooth dyadic coefficient, 1, or `log v`; all these have `O(L^C)` endpoint size plus total variation after the linear change of variable below. Let the grouped coefficient of h be fixed-order divisor-bounded.

For fixed h,

\[
m=N-hv,
\qquad
m\equiv N\pmod h.
\]

Thus **the averaging variable is m**, equivalently v along the one residue class modulo h. The target N is not averaged: it merely specifies the residue class `N mod h`.

If the v-weight is `log v`, then after `v=(N-m)/h` it becomes

\[
w_h(m)=\log\frac{N-m}{h},
\]

whose endpoint size and total variation on a dyadic v interval are `O(L)`. Abel summation therefore reduces it to the maximal partial sums of Mobius in the residue class `m=N (mod h)`.

Primary source checked independently:

M. Ram Murty and A. Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111--123, Proposition 3 on printed p.115 (PDF P4), citing Siebert--Wolke. For every fixed `A>0` there exists `B=B(A)` such that

\[
\sum_{h\le N^{1/2}/L^B}
\max_{r\pmod h}\max_{Y\le N}
\left|\sum_{\substack{n\le Y\\n\equiv r\pmod h}}\mu(n)\right|
\ll_A \frac{N}{L^A}.
\]

The maximum is over **all** residue classes, so no `(N,h)=1` hypothesis is needed. An arbitrary interval is the difference of two prefixes.

The fixed-order divisor weight in the grouped HB coefficient is handled by the same divisor-weight pruning already certified in current Route117/G242: truncate `tau_C(h)` at a polylogarithmic level, request spare powers in Proposition 3, and use standard fixed moments plus the trivial progression count on the exceptional divisor-heavy moduli.

Therefore, for every requested final `A`, some `B=B(A,C)` gives the reusable implication

\[
\boxed{
h\le N^{1/2}L^{-B}
\Longrightarrow
\text{aggregate clean-free-factor HB box}=O_A(NL^{-A}).}
\]

Equivalently, on a prime-side block with product `hv\asymp x\asymp N`, every box with a clean free factor

\[
v\ge N^{1/2}L^B
\]

falls to maximal Mobius-BV. This is a genuine power-scale Type-I wedge and survives fixed N.

For general selector q, the same fixed-cell algebra gives

\[
hv+qm=N.
\]

Writing `g=(h,q)`, there are no solutions unless `g|N`; if `g|N`, the actual progression modulus for m is

\[
\frac{h}{(h,q)}.
\]

This is exactly the “actual modulus” geometry already exploited and certified in Route118. Thus HB does not reveal a hidden primitive-residue problem.

## T05 — why this is not a new full closure

The clean-factor lemma only applies if a variable can be left with a coefficient of bounded variation **and** the complementary product is within the Mobius-BV square-root range.

There are HB boxes where this is false in every direct orientation.

### Balanced Type II

After grouping the HB factors into two packets one reaches

\[
T_{II}(N)=
\sum_{u\sim U}\alpha_u
\sum_{v\sim V}\beta_v\mu(N-uv),
\qquad UV\asymp N,
\]

with `U,V` both power-scale, notably `U,V\asymp N^{1/2}`, and fixed-order divisor/convolution coefficients `alpha,beta`.

If v carried a smooth coefficient, this would reduce to T04. In the hard boxes `beta_v` is itself a nontrivial convolution coefficient. After `m=N-uv`, the weight becomes

\[
\beta_{(N-m)/u},
\]

not a bounded-variation test function of m. Proposition 3 controls an **unweighted Mobius progression sum** (or bounded-variation scalar weights after Abel), not this joint reflected convolution coefficient.

Thus “u is below sqrt(N), so apply BV” is an illegal step in the hard Type-II packet.

### Balanced Type III

Take the explicit j=3 box with three long variables `V_i\asymp N^{1/3}`. Fixing two variables gives

\[
m=N-(v_1v_2)v_3,
\]

so the progression modulus is

\[
v_1v_2\asymp N^{2/3},
\]

outside the square-root Mobius-BV range.

One can instead group `v_1v_2=w` and fix `v_3`, which gives a small modulus `v_3\asymp N^{1/3}`, but then w carries a `d_2`-type convolution coefficient (and the log weight on one factor). The resulting progression is no longer an unweighted Mobius progression. Expanding that coefficient simply restores the original trilinear box. This is the first exact “grouping does not buy both small modulus and clean coefficient” obstruction.

## T06 — primary-source audit of standard Type I/II/III machinery

The same Polymath primary source gives the relevant theorem interface.

Theorem 1.1, arXiv PDF pp.2--3, proves an exponent of distribution

\[
\theta=\frac12+\frac7{300}
\]

for `Lambda` in arithmetic progressions to restricted smooth squarefree moduli `q<=x^{theta-epsilon}`, summed over q, with CRT-compatible invertible residue classes. The implied constant is independent of the permitted residue classes.

The paper's overview (pp.3--4) explicitly says the Heath--Brown decomposition reduces that **AP-distribution** theorem to Type I, II and III estimates, followed by dispersion/completion/exponential-sum estimates. Section 3, around equations (3.5)--(3.14), again shows the outer object is a sum of AP discrepancies over a modulus family.

This theorem does **not** state a fixed-target estimate for

\[
\sum_{u,v}\alpha_u\beta_v\mu(N-uv)
\]

or

\[
\sum_{v_1,v_2,v_3}\gamma_{v_1,v_2,v_3}
\mu(N-v_1v_2v_3).
\]

The name “Type III” therefore cannot be transferred merely because the HB lengths resemble a Type-III factorization. In Polymath the deep averaging is over AP moduli/residue-discrepancy families. In G261 the difficult q=1 atom has no such outer modulus family: N is fixed and appears as an additive intercept inside the Mobius argument.

## T07 — q-averaging is not an escape hatch

One might hope that Route118's q sum supplies exactly the outer modulus averaging missing from T06. Route121 prevents this from being a routine fix.

On a selector-retained additive share `y=N-dk` with `s_R(y)<=R`, every nonzero q>1 correction vanishes termwise. The q=1 atom is therefore physically isolated on the hard support. Moreover the support gap

\[
\{1\}\cup(R,Q_A]
\]

allows an ordinary smooth multiplicative q-localizer to select q=1 alone.

Consequently any Type-I/II/III theorem stable under ordinary q-localization would already have to estimate the singleton q=1 fixed-target blocks in T05. Current AP-dispersion results do not do this.

This does **not** prove that the one special unlocalized signed c_R aggregate cannot have cross-share cancellation. It only rules out treating q as a generic freely-localizable dispersion family that automatically resolves the q=1 hard block.

### Shifted-divisor/Mobius stress test

The cube-root box can be recombined schematically into a reflected additive convolution resembling

\[
\sum_n d_3(n)\mu(N-n),
\]

so I separately checked the cached primary source Jared Duker Lichtman, *Averages of the Mobius Function on Shifted Primes*, Q. J. Math. 73 (2022), 729--757. Its divisor-correlation theorem has the form

\[
\sum_{h\le H}
\left|
\sum_{n\le X}\mu(n+h)\prod_i d_{k_i}(n+a_i)
\right|
=o(HX\,\operatorname{polylog}X),
\]

under `log H/log_2 X -> infinity`, and the source explicitly emphasizes the need to **average the shift h entering Mobius**. This does not specialize to the reflected fixed-sum coefficient `mu(N-n)` for one adversarial N. The related Matomaki--Radziwill--Tao long-shift technology cached in the project likewise gives almost-all-shift / almost-all-N conclusions in the relevant additive-correlation settings, not a uniform every-N estimate.

Thus the special `d_3`-like reassembly does not currently repair the fixed-target interface. The safe negative statement is not “no shifted-divisor theorem exists”; it is “the audited shifted-divisor/Mobius theorems obtain their saving from averaging the additive shift/target that G261 must keep fixed.”

## T08 — Cauchy audit: exact loss and the next correlation

The task forbids casual Cauchy/absolute values, so quantify it rather than use it as a proof.

Let

\[
T=\sum_{u\sim U}\alpha_u
\sum_{v\sim V}\beta_v\mu(N-uv),
\qquad UV\asymp N,
\]

and suppose for bookkeeping that

\[
\sum_{u\sim U}|\alpha_u|^2\ll U L^C,
\qquad
|\beta_v|\ll L^C.
\]

Cauchy in u gives

\[
|T|^2
\le
\left(\sum_u|\alpha_u|^2\right)
\sum_u\left|\sum_v\beta_v\mu(N-uv)\right|^2.
\]

The diagonal `v_1=v_2` in the second moment is

\[
\ll UVL^{2C},
\]

so its contribution to `|T|` is

\[
\ll U\sqrt V\,L^{O(C)}
=\frac{N}{\sqrt V}L^{O(C)}.
\]

For a balanced box `V\asymp N^{1/2}`, this is

\[
N^{3/4}L^{O(C)}=o(N/L),
\]

so **the diagonal loss is not the obstruction**.

The off-diagonal terms require cancellation in

\[
\boxed{
\sum_{u\sim U}
\mu(N-u v_1)\mu(N-u v_2),
\qquad v_1\ne v_2,
}
\]

averaged with the `v_1,v_2` coefficients. This is a two-linear-form Mobius correlation with a common **fixed intercept N** and varying slopes. A mere trivial estimate gives no saving over the original `N L^{O(1)}` scale.

A sufficient second-moment theorem would be, schematically,

\[
\sum_{u\sim U}\left|\sum_{v\sim V}\beta_v\mu(N-uv)\right|^2
\ll
\frac{UV^2}{L^{C_0}}
\]

with `C_0` larger than the coefficient/dyadic losses. Then Cauchy would yield `o(N/L)`. No audited current theorem supplies this uniformly for **every fixed N** across the hard power-scale boxes.

Current Route122 explains the closest polynomial-Mobius technology: published qualitative/quantitative polynomial theorems retain a macroscopic common additive shift variable that is averaged. The fixed bivariate system `mu(a)mu(N-ab)` (and the Cauchy-produced fixed-intercept pair above) lies outside that published interface.

Thus Cauchy diagnoses a plausible new theorem but is not itself a saving.

## T09 — quantitative bookkeeping

Target required by G261:

\[
o(N/L).
\]

For K=3:

- HB coefficients `binom(3,j)` are O(1).
- There are at most six multiplicative factors in a j=3 term.
- Ordinary dyadic localization creates `O(L^6)` boxes; smooth finer-than-dyadic partitions may cost a fixed larger polylogarithm, still absorbable by arbitrary-log Mobius-BV.
- Pointwise Mobius factors have norm at most 1.
- The sole L-factor is at most L.
- Grouped coefficients have fixed divisor-function growth and `L^2` norms of size `scale * L^{O(1)}`.
- Selector q lies in `{1} union (R,Q_A]`, with `Q_A=N^{o(1)}` after the certified high-q tail; parent Route118 has reciprocal coefficient bounds sufficient for its actual-modulus Type-I aggregation.
- Clean-free-factor Type-I boxes can therefore be requested with error `O_A(N/L^A)` with enough spare A to pay every K=3 polylogarithmic loss.
- Balanced Type-II/III boxes have natural trivial size `N L^{O(1)}`, so at least `L^{-1-o(1)}` signed cancellation is genuinely required. No termwise absolute estimate can meet the target.

Proper-prime-power replacement is not the bottleneck: since `|nu_R|<=1`, the contribution of `p^k`, `k>=2`, to the prime-side von-Mangoldt sum is `O(sqrt(N)L^2)`, power-negligible compared with `N/L`.

## T10 — strongest result and first exact obstruction

Strongest positive output:

> **Clean-free-factor Heath--Brown Type-I lemma.** After K=3 HB and fixed-order dyadic localization, any q=1 block in which one prime-side factor can be kept as a bounded-variation free variable v and the complementary product h is at most `N^{1/2}L^{-B(A)}` is `O_A(N/L^A)` in aggregate. Fixed N is harmless because varying v makes the reflected Mobius variable m run in one residue class modulo h, and Murty--Vatwani Proposition 3 maximizes over every residue class.

Sharp negative output:

> **HB Type-II/III interface no-go (for current blockwise machinery).** K=3 does produce two/three long variables, but in the balanced surviving boxes one cannot simultaneously obtain (i) an actual modulus within the square-root Mobius-BV range and (ii) an unweighted/bounded-variation reflected Mobius progression. Polymath's Type I/II/III theorems estimate AP discrepancies averaged over modulus families, not these fixed-N product-shift Mobius correlations. Ordinary q-localization isolates the q=1 atom, so the selector band does not remove this theorem-interface failure.

The first exact obstruction is already the balanced Type-II packet

\[
\boxed{
\sum_{u\sim U}\alpha_u
\sum_{v\sim V}\beta_v\mu(N-uv),
\qquad U,V\asymp N^{1/2},
}
\]

with nontrivial convolution coefficients on both sides; or, after Cauchy, the fixed-intercept two-Mobius linear-form average in T08. The balanced Type-III cube-root packet is an independent, more visibly multilinear witness of the same interface problem.

This is a **partial-region result + theorem near-miss/negative certificate**, not a Goldbach proof.

Goldbach remains OPEN.

## T11 — freeze/hash revalidation before completion

`RESULT.md` was marked read-only before durable completion. During the mandatory final revalidation, an earlier intermediate digest (`b9cc1b12a0abdfb7d332d37b62117c5ef06a559309590bf571a812339435ea59`) did **not** reproduce, so completion was halted rather than accepting a stale hash.

The current read-only `RESULT.md` was then re-read in full and independently hashed. Its canonical SHA-256 is

`ff52564c130bf416b09cd1c1256ee7d95471b9eea687b470161ebf5dabca2f56`.

`outputs/G261/RESULT.sha256` contains that same digest. No edit to `RESULT.md` was made after this revalidation began. The remaining pre-completion checks are: recompute the digest once more, verify the read-only flag and digest file, audit this run's mutation paths, and only then invoke `lws child-complete`.
