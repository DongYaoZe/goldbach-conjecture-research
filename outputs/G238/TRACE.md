# G238 TRACE — direct research on the Route111 affine two-Möbius residual

Date: 2026-08-30
Durable child task: `goldbach-g238-260830`
Durable logical session: `s_8755f5719aa2fe403fb4df10`
Active run: `r_c90681429feb22f37541baaa`
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`
Write boundary: **only `outputs/G238/`**.

## T00 — session, Goal mode, binding, and discipline

Started a new Local Shell MCP logical session before substantive work, created a Goal-mode plan, and bound it from the LWS repository with

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g238-260830 --session-id s_8755f5719aa2fe403fb4df10
```

which returned

```text
goldbach-g238-260830 session=s_8755f5719aa2fe403fb4df10
```

No Lean/lake command will be used. No push will be performed. No destructive workspace operation is permitted.

## T01 — task and governing/project sources read independently

Read in full:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G238.md`;
- `synthesis/PARENT_ROUTE_082_subpower_rough_Mobius_Davenport_candidate.md`;
- `synthesis/PARENT_ROUTE_085_full_centered_minor_only_reduction.md`;
- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`;
- `tasks/G153.md`, `outputs/G153/RESULT.md`, `outputs/G153/TRACE.md`;
- `tasks/G232.md`, `outputs/G232/RESULT.md`, `outputs/G232/TRACE.md`.

The exact surviving Route111 object is

\[
\mathcal R(N)=
\sum_{2\le b\le N^{1/2}L^B}(\log b)
\sum_{Q_{\rm BV}<a<(N-R)/b}\mu(a)\mu(N-ba),
\qquad
Q_{\rm BV}=N^{1/2}L^{-B}.
\]

Route111/G232 already proves by maximal Möbius Bombieri–Vinogradov plus fixed-modulus Abel summation that the complementary collar `R<a<=Q_BV` is arbitrary-log negligible. Thus G238 must not repackage one-variable Möbius cancellation as a solution: it must test genuine two-Möbius/affine correlation theorems against the growing slope `b`, fixed target `N`, unweighted `a`-average, and the full aggregate `b`-sum.

## T02 — first literature-interface audit

The initial literature audit distinguishes four theorem shapes that are easy to confuse with the required one:

1. averaged fixed **additive shifts** in Chowla-type correlations;
2. logarithmically averaged fixed-shift binary correlations;
3. unweighted correlations only for **almost all scales**;
4. variance/dispersion of one multiplicative function in arithmetic progressions, typically averaged over moduli and/or residues.

None may be inserted into the Route111 residual without checking coefficient growth, exceptional scales/residues, and whether the second Möbius sign remains present.

## T03 — primary literature audit (current through 2026-08-30)

### T03.1 Matomäki–Radziwiłł–Tao averaged Chowla

Primary arXiv record inspected: K. Matomäki, M. Radziwiłł, T. Tao, *An averaged form of Chowla's conjecture*, arXiv:1503.05121, published in Algebra & Number Theory 9 (2015). Their theorem averages the ordinary correlations over additive shifts: for fixed `k` and `H=H(X)->infinity`, `H<=X`,

\[
\sum_{h_1,\dots,h_k\le H}
\left|\sum_{n\le X}\lambda(n+h_1)\cdots\lambda(n+h_k)\right|
=o(H^kX).
\]

The decay is quantitative at roughly `loglog H/log H`. This is not a theorem for the fixed affine forms `a` and `N-ba`: the target/intercept `N` is fixed, the slope `b` grows, and the averaging variable is itself inside the coefficient of the second form rather than being a freely averaged additive shift.

### T03.2 Tao–Teräväinen: logarithmic correlations / almost all scales

Primary arXiv records inspected:

- T. Tao, J. Teräväinen, *The structure of logarithmically averaged correlations of multiplicative functions, with applications to the Chowla and Elliott conjectures*, arXiv:1708.02610;
- T. Tao, J. Teräväinen, *The structure of correlations of multiplicative functions at almost all scales, with applications to the Chowla and Elliott conjectures*, arXiv:1809.02518.

The latter gives ordinary two-point Chowla at all scales outside a set of zero logarithmic density, for fixed shifts/coefficients in the theorem's correlation architecture. G238 needs every fixed Goldbach target `N`; an exceptional set of scales cannot simply be discarded. Neither theorem is uniform for a slope ranging up to `N^(1/2) polylog N` in the fixed-intercept form `N-ba`.

### T03.3 current 2026 growing-shift logarithmic results

Primary arXiv record inspected on 2026-08-30:

Jizhou Guo, *Quantitative Logarithmic Chowla Correlations Uniformly over Growing Shifts*, arXiv:2608.23500 (submitted 2026-08-24). For every fixed `0<kappa<1/700`, Guo proves

\[
\sup_{1\le h\le(\log x)^\kappa}
\left|\sum_{n\le x}\frac{\lambda(n)\lambda(n+h)}n\right|
\ll_\kappa(\log x)^{1-c_\kappa}.
\]

The paper explicitly emphasizes that this is logarithmically weighted and does not prove ordinary Cesàro two-point Chowla. It therefore cannot be converted to the G238 unweighted correlation by partial summation: knowing a bound for `sum c_n/n` does not control `sum c_n` without uniform information over all upper endpoints. Its allowed growing additive shift is also only polylogarithmic and is not the affine dilation `b` here.

Primary arXiv record also inspected:

Siddarth Menon, *Improved bounds for multiplicative functions in almost all short intervals*, arXiv:2607.15574 (2026). It improves the Matomäki–Radziwiłł short-interval method and the resulting averaged Chowla rate, but remains an averaged-shift/almost-all-short-interval interface rather than a pointwise fixed-`N` affine two-Möbius theorem.

### T03.4 almost-all-interval higher uniformity

Primary arXiv record inspected:

K. Matomäki, M. Radziwiłł, X. Shao, T. Tao, J. Teräväinen, *Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, arXiv:2411.05770v2 (2026; to appear in Inventiones).

The results give powerful nilsequence/Gowers uniformity for Möbius and related functions on almost all interval locations, with arbitrary-log estimates in long-enough ranges. This cannot be inserted directly: `mu(N-ba)` is another multiplicative sign sequence, not a fixed-complexity nilsequence, and the single fixed location determined by `N` is not licensed to avoid the exceptional interval set.

### T03.5 KMT multiplicative functions in arithmetic progressions

Primary source independently fetched from

`https://export.arxiv.org/e-print/1909.12280`

and preserved as

`outputs/G238/sources/kmt_1909.12280.tar`

SHA-256:

`FD7F866A7A9FEB16A2341FBB62B66E1272CAE6401A3B8AAD963CFECC026CC7B6`

Extracted TeX was read directly. In Klurman–Mangerel–Teräväinen, *Multiplicative functions in short arithmetic progressions* (PLMS 127 (2023)), Theorem `MRAPTHM` gives, for almost all suitable moduli `q<=Q<=x/10`, a variance over residue classes

\[
\sum_{r\pmod q}
\left|\sum_{n\le x\atop n\equiv r(q)}f(n)-\text{pretentious main term}\right|^2
\ll \varepsilon\phi(q)(x/q)^2.
\]

The exceptional set of moduli is nearly power-saving, and GRH removes it for typical moduli. This still does not control the **selected** residue `r=N mod q` strongly enough: taking a square root of the whole variance gives at best a scale like `sqrt(epsilon) x/sqrt(q)`, which is worse than `x/q` near `q~sqrt x`. Their maximal-residue theorem in the middle range requires smooth-supported multiplicative functions and remains below a square-root exponent. Thus KMT does not extend Route111's selected-residue Möbius collar beyond the classical square-root barrier.

### T03.6 Murty–Vatwani / Siebert–Wolke Möbius BV

Cached primary PDF independently read:

`literature/murty_vatwani_chowla.pdf`

SHA-256:

`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`

M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, Proposition 3 (citing Siebert–Wolke Corollary 1), gives for every fixed `A>0` some `B(A)>0` such that

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{r\pmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv r(q)}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\tag{T03.1}
\]

The maxima over both residue and endpoint are precisely what is needed for the new legal Type-I reduction below.

### T03.7 Fouvry–Radziwiłł and Wright dispersion

Primary TeX independently read:

- `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`, SHA-256 `6206814742ED079D75742556D0A214F3E8DB97419AA813D4C0CB4E6ACB052CB7`;
- `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, SHA-256 `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`.

Both the FR theorem and Wright's improvement estimate an **outer modulus average of arithmetic-progression discrepancies of a multiplicative convolution** `alpha*beta`. Their clean unbalanced corollaries require the short sequence length at least `exp((log X)^epsilon)`, and the general theorems retain an `E^*` small-modulus distribution input. More fundamentally, the G238 object contains an additional coefficient `mu(a)` or `mu(N-ba)` tied to the same quotient/modulus relation; inserting that sign no longer leaves the theorem's AP discrepancy object. Hence these papers remain useful dispersion templates, not a theorem proving G238.

## T04 — exact reassembly as one truncated convolution

Write

\[
Q:=Q_{\rm BV}=N^{1/2}L^{-B_0},
\qquad B_{\max}=N^{1/2}L^{B_0}=N/Q,
\]
where `B_0` is the Route111 exponent, and define

\[
F_Q(x):=\sum_{\substack{a\mid x\\a>Q}}\mu(a)\log(x/a)
       =((\mu\mathbf 1_{>Q})*\log)(x).
\tag{T04.1}
\]

If `x=ab<N` and `a>Q`, then automatically `b<N/Q=B_max`; the omitted `b=1` term has `log 1=0`. Therefore the G238 residual reassembles **exactly** as

\[
\boxed{
\mathcal R(N)=
\sum_{\substack{x+y=N\\y>R}}F_Q(x)\mu(y).
}
\tag{T04.2}
\]

This eliminates the triangular `(a,b)` bookkeeping without losing signs.

For every `x>=2`,

\[
|F_Q(x)|\le\sum_{d\mid x}\log d
=\frac12\tau(x)\log x.
\tag{T04.3}
\]

Let `X_0=N/L^C`. The classical divisor summatory formula gives

\[
\sum_{n\le X_0}\tau(n)\ll X_0\log X_0,
\]
so

\[
\sum_{x\le X_0}|F_Q(x)|\ll X_0L^2.
\tag{T04.4}
\]

For the opposite edge use

\[
\sum_{n\le T}\tau(n)=T\log T+(2\gamma-1)T+O(T^{1/2}).
\]
Hence for `Y_0=N/L^C`,

\[
\sum_{N-Y_0<x<N}|F_Q(x)|
\ll L\left(Y_0L+N^{1/2}\right)
\ll Y_0L^2+N^{1/2}L.
\tag{T04.5}
\]

Consequently, for every fixed `A`, choosing `C=C(A)>=A+4` yields the **certified centralization**

\[
\boxed{
\mathcal R(N)=
\sum_{\substack{x+y=N\\x,y>N/L^{C(A)}}}
F_Q(x)\mu(y)
+O_A(NL^{-A}).
}
\tag{T04.6}
\]

For large `N`, `N/L^C>R=exp((loglog(3N))^3)`, so the old `y>R` condition is automatic in the central sum. Equivalently, in the original variables one may impose

\[
\boxed{N/L^C<ab<N-N/L^C}
\tag{T04.7}
\]

at arbitrary fixed logarithmic cost. This is a genuine new subrange reduction: both additive sides may be assumed macroscopic.

## T05 — legal square-divisor expansion: reduce one Möbius to a polylogarithmic square parameter plus Liouville

The exact multiplicative identity

\[
\boxed{
\mu(n)=\sum_{d^2\mid n}\mu(d)\lambda(n/d^2)
}
\tag{T05.1}
\]

is verified prime-power by prime-power. Substituting it only into the first Möbius factor gives

\[
\mathcal R(N)=
\sum_{d\ge1}\mu(d)
\sum_{b\ge2}(\log b)
\sum_{\substack{m\ge1\\d^2m>Q\\bd^2m<N-R}}
\lambda(m)\mu(N-bd^2m).
\tag{T05.2}
\]

The tail `d>D` is absolutely controlled without any cancellation:

\[
\begin{aligned}
|T_{d>D}|
&\le
\sum_{d>D}\sum_{b\le N/d^2}(\log b)\frac{N}{bd^2}\\
&\ll NL^2\sum_{d>D}d^{-2}
\ll \frac{NL^2}{D}.
\end{aligned}
\tag{T05.3}
\]

Thus for every `A`, with `D=L^{A+3}`,

\[
\boxed{
\mathcal R(N)=
\sum_{d\le L^{A+3}}\mu(d)
\sum_{b\ge2}(\log b)
\sum_m\lambda(m)\mu(N-bd^2m)
+O_A(NL^{-A}),
}
\tag{T05.4}
\]

with the exact inherited inequalities on `m` understood.

This is a clean theorem interface: after an arbitrary-log tail, the missing object is an **unweighted mixed Liouville–Möbius affine correlation** with fixed intercept `N` and slope `c=bd^2`. The `d=1` piece already contains

\[
\sum_m\lambda(m)\mu(N-bm),
\tag{T05.5}
\]

so logarithmic fixed-shift Chowla results do not suffice.

## T06 — second legal expansion: the whole small-`bd` Type-I sector is killed by Möbius BV

For `a>1`, divisor inversion gives exactly

\[
\mu(a)=-\sum_{\substack{d\mid a\\d<a}}\mu(d)
       =-\sum_{\substack{dm=a\\m\ge2}}\mu(d).
\tag{T06.1}
\]

Hence

\[
\boxed{
\mathcal R(N)=
-\sum_{b\ge2}(\log b)
\sum_{d\ge1}\mu(d)
\sum_{\substack{m\ge2\\dm>Q\\bdm<N-R}}
\mu(N-bdm).
}
\tag{T06.2}
\]

Fix a final saving exponent `A`. Choose a much stronger exponent in (T03.1), and let

\[
Q_*:=N^{1/2}L^{-B_*(A)}
\]
be the corresponding Möbius-BV level. For fixed `b,d` with `q=bd`, the inner `m` sum is an interval of the progression

\[
n\equiv N\pmod q.
\]

If

\[
E(q):=\max_{r\pmod q}\max_{Y\le N}
\left|\sum_{n\le Y\atop n\equiv r(q)}\mu(n)\right|,
\]
then an interval costs at most `2E(q)`. Therefore the part of the exact expansion (T06.2) with `bd<=Q_*` satisfies

\[
|T_{bd\le Q_*}|
\le 2L\sum_{q\le Q_*}\tau(q)E(q).
\tag{T06.3}
\]

The divisor weight is harmless with spare logarithms. Split at `tau(q)<=L^J`. The low-divisor part is bounded by `L^J` times (T03.1). On the high-divisor set use

\[
E(q)\le N/q+1,
\]

and the standard second moments

\[
\sum_{q\le X}\tau(q)^2\ll X(\log X)^3,
\qquad
\sum_{q\le X}\frac{\tau(q)^2}{q}\ll(\log X)^4.
\]

Since `tau(q)>L^J` implies `tau(q)<=tau(q)^2/L^J`, the high-divisor contribution to (T06.3) is

\[
\ll \frac{NL^5}{L^J}+\frac{Q_*L^4}{L^J}.
\]

Taking `J` large in terms of `A` and requesting enough spare power in (T03.1) gives

\[
\boxed{T_{bd\le Q_*}=O_A(NL^{-A}).}
\tag{T06.4}
\]

Important scope statement: (T06.4) kills a **subsum of the exact divisor expansion**, not a literal region of the original `(a,b)` pairs. It is nevertheless a rigorous Type-I elimination. Every surviving transformed term has

\[
\boxed{bd>Q_*=N^{1/2}L^{-B_*(A)},}
\tag{T06.5}
\]

and hence

\[
\boxed{m<N/(bd)\le N^{1/2}L^{B_*(A)}.}
\tag{T06.6}
\]

So after all currently available one-Möbius progression cancellation is used, the obstruction is forced into a balanced square-root-scale Type-II geometry. This sharpens Route111: the problem is no longer merely “beyond the BV collar”; after a legal Möbius divisor expansion, **all small product moduli `bd` are gone as well**.

## T07 — why averaging over `b` / Cauchy / BDH still stops

For a dyadic rectangle `a~A`, `b~B`, set schematically

\[
C_b:=\sum_{a\sim A}\mu(a)\mu(N-ba)
\]
with the central/product cutoffs inserted.

A Cauchy step in `b` produces

\[
\sum_{b\sim B}|C_b|^2
=
\sum_{a_1,a_2\sim A}\mu(a_1)\mu(a_2)
\sum_{b\sim B}
\mu(N-ba_1)\mu(N-ba_2).
\tag{T07.1}
\]

The off-diagonal is again a two-Möbius correlation in two varying affine forms. A large sieve for arbitrary coefficients only sees the diagonal after one has a theorem controlling these off-diagonal signs; it does not create that theorem.

Likewise, fixing `a` turns the `b` variable into one Möbius progression `n≡N (mod a)`, but a BDH/BV bound followed by Cauchy leaves the outer coefficient `mu(a)` and loses too much at the large `a` scales. KMT's residue variance does not fix this because the selected residue is `N mod a`, and a square-root of the variance is too large near the square-root modulus.

Reciprocity via `y=N-ab` yields `b | N-y` and coefficient `mu((N-y)/b)`; this quotient-dependent Möbius sign is exactly what prevents standard AP dispersion from becoming a one-sequence discrepancy theorem.

## T08 — the small-slope obstruction is already present at `b=2`

If one tries to control dyadic `b` blocks separately, even the first block contains

\[
(\log2)\sum_{Q<a<(N-R)/2}\mu(a)\mu(N-2a).
\tag{T08.1}
\]

For the Goldbach target `N=2M`,

\[
\mu(N-2a)=\mu(2(M-a))
=-\mu(M-a)\mathbf1_{M-a\text{ odd}},
\tag{T08.2}
\]

so this becomes a parity-restricted pointwise additive two-Möbius convolution at the fixed target `M`. None of the audited unconditional current Chowla/Elliott theorems supplies an `O(N/L^K)` bound for this every-`M`, unweighted sum. Thus any method that estimates each `b` block separately must already solve a genuinely binary affine-Chowla problem; only a method exploiting cancellation **between different slopes** could bypass that individual slice.

## T09 — logarithmic averaging cannot be deweighted here

Suppose one knows only

\[
\sum_{n\le X}\frac{c_n}{n}=o(\log X).
\]

Partial summation in the reverse direction would require uniform control of the logarithmically weighted sums at every upper endpoint, with a quantitative rate strong enough after multiplication by the endpoint. A single all-scale logarithmic estimate such as Guo's does not imply `sum_{n<=X}c_n=o(X)`, much less the fixed power-log saving required here. Therefore no legal deweighting of the current logarithmic Chowla theorems was found.

## T10 — a precise new theorem interface

The exact missing statement can be formulated without the project-specific convolution. For dyadic `A,B`, central intervals `I_b subset [A,2A]`, and fixed target `N`, define

\[
C_b(N;I_b):=\sum_{a\in I_b}\mu(a)\mu(N-ba).
\]

A very useful Barban–Davenport–Halberstam-type **affine Chowla second moment** would be

\[
\boxed{
\sum_{b\sim B}|C_b(N;I_b)|^2
\ll_\varepsilon N^\varepsilon AB
}
\tag{T10.1}
\]

uniformly whenever the two affine forms are positive and central and `B<=N^{1/2}polylog N`. For `B` bounded this includes square-root cancellation in the fixed-slope binary correlation, so it is genuinely new; it is not claimed to follow from present literature.

Why (T10.1) would close the residual: on one dyadic rectangle, Cauchy gives

\[
\left|\sum_{b\sim B}(\log b)C_b\right|
\ll L\sqrt B\,(N^\varepsilon AB)^{1/2}
=N^{\varepsilon/2}L\,B\sqrt A.
\]

Since `AB<<N` and `B<=N^{1/2}polylog N`, this is

\[
\ll N^{3/4+\varepsilon}polylog N.
\]

Summing the `O(L^2)` dyadic pieces remains `o(N/L)`. Thus (T10.1) is far more than enough quantitatively, while matching exactly the missing off-diagonal created by a legal dispersion step.

An even closer, weaker theorem interface is a signed dyadic aggregate:

\[
\boxed{
\sum_{B<b\le2B}(\log b)
\sum_{a\in I_b}\mu(a)\mu(N-ba)
\ll N L^{-3}
}
\tag{T10.2}
\]

uniformly for the admissible dyadic `B`; `O(L)` such `b` blocks would give `o(N/L)`. Statement (T10.2) explicitly allows cancellation between slopes and is therefore logically weaker than controlling each `b` separately. It is essentially the minimal “averaged affine-Chowla” theorem suggested by G238.

After the legal square-divisor reduction (T05.4), one may instead target the mixed form

\[
\sum_{b\sim B}(\log b)
\sum_m\lambda(m)\mu(N-bd^2m),
\qquad d\le L^K,
\tag{T10.3}
\]

uniformly in the fixed intercept and growing coefficient. This is a standard-looking affine Elliott formulation of the same missing cancellation.

## T11 — research verdict

Certified advances:

1. exact reassembly `R(N)=sum_{x+y=N}F_Q(x)mu(y)`;
2. arbitrary-log removal of both additive endpoint strips, leaving `x,y>N/polylog N`;
3. exact square-divisor/Liouville expansion with all `d>polylog N` negligible absolutely;
4. exact divisor expansion of the first Möbius sign, after which the entire transformed Type-I sector `bd<=sqrt(N)/log^{B_*(A)}N` is arbitrary-log negligible by maximal Möbius BV;
5. therefore the remaining obstruction is a balanced square-root Type-II affine two-sign problem, not a bookkeeping/family-size issue.

Literature boundary:

- averaged additive-shift Chowla: wrong averaging geometry;
- logarithmic Chowla, including current growing shifts: wrong weight and far too small coefficient range;
- almost-all-scale ordinary Chowla: cannot discard the fixed target `N`;
- KMT large-modulus variance: averages residue classes, not the selected `N mod q`, and pointwise extraction is too weak;
- FR/Wright: multiplicative-convolution AP discrepancy, not a reflected two-Möbius correlation;
- almost-all short-interval/nilsequence uniformity: second Möbius is not a fixed nilsequence and the location is fixed.

No unconditional theorem found in the audited current primary literature proves `R(N)=o(N/L)` for every fixed even `N`. Goldbach remains open.

## T12 — final artifact validation

Final RESULT.md SHA-256 (computed before child completion):

$hash

Validation performed:

- RESULT.md and TRACE.md present under outputs/G238/;
- supporting primary-source copies/extractions remain under outputs/G238/sources/;
- RESULT.md explicitly states Goldbach remains OPEN;
- owned-path git status is only ?? outputs/G238/;
- no Lean/lake command was run; no push was performed.

## T13 — LWS completion-fence reconciliation

The first `child-complete` attempt was blocked by stale spawn attempt `spawn_1d6966ddbd214033` in state `ARMED`. Inspection showed it had `window_handle=null`, `browser_pid=null`, and `conversation_url=null`, so no browser-side effect had begun. The installed LWS registry state machine explicitly permits `ARMED -> FAILED`. To avoid opening/sending a duplicate child conversation, the stale pre-side-effect attempt was retired to `FAILED` through the LWS registry API, with the separately bound durable logical session `s_8755f5719aa2fe403fb4df10` recorded in the reason. No browser mutation or prompt replay was performed.

## T14 — durable completion published

`child-complete goldbach-g238-260830` succeeded after the stale pre-side-effect spawn was retired. Persisted LWS state:

- `durable_task_status = completed`;
- `legacy_task_state = COMPLETED`;
- `completion_ref = sha256:24A3D7AAD35EE97132E1902773629F7660E4ABF829135C95ECBDA2E32F565418`.
