# G528 TRACE — source audit of the G509 prime-sensitive Irving logarithmic refinement

Date: 2026-08-31  
Durable child: `goldbach-g528-260831`  
Logical session: `s_c63f77141768cf779652e624`  
Goal run: `r_f178e7941c2f59d806833965`

## 0. Scope and durable setup

The task packet asks for a hostile source audit of the logarithmic refinement claimed in G509. The specific questions are whether every printed/source `x^epsilon` loss can really be replaced by a **fixed power of `log N`** in the transition anatomy, whether the forced near-giant prime gives the stated density logarithm, whether the grouped Vaughan coefficient can be carried on Irving's averaged-modulus variable, whether nonprimitive material numerators have been treated legally, and what exact condition on

\[
Z=R/N^\lambda=N^{\rho-\lambda}
\]

is sufficient for `o(N/log N)`.

A fresh Local Shell logical session was started in Goal mode and successfully bound by

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g528-260831 --session-id s_c63f77141768cf779652e624
```

Hard rules retained:

- fixed adversarial even target `N` throughout;
- writes only under `outputs/G528`;
- preserve `TRACE.md` and `RESULT.md`;
- no Lean/lake;
- no push;
- final RESULT read-only, sidecar SHA-256, scope validation, durable completion.

## 1. Sources read independently

### Project/proof ancestry

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `outputs/G509/RESULT.md`, SHA-256 `f99efc25417cd9e8d0dcf48276ad1a2922417410c72328c26faedcc287bfc116`.
- `outputs/G509/TRACE.md`, SHA-256 `affe3f2d06ca5c67a570fd4edbda2f6788acfc62abb2562c0551ec2a11b2e1b7`.
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`, SHA-256 `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`.
- `synthesis/PARENT_ROUTE_200_certified_post_9_16_TypeIII_geometry.md`, SHA-256 `1fbd0769ca06719c90bb2ece11df13bf22e79a8cfcd215d562afc766c4ee929c`.
- `synthesis/PARENT_ROUTE_205_factorable_modulus_Irving_candidate.md`, SHA-256 `3178364aef9fd62da2f2e5dba5c7b01dcb081b6bba441c4d52023b21c389a5d6`.
- `synthesis/PARENT_ROUTE_213_main_giant_prime_tiny_residual_deficit_map.md`, SHA-256 `27d258e8bef74d3d51aee927c6ae5d85c900b9e50425516dbe3ee24e19cd3e20`.
- `synthesis/PARENT_ROUTE_214_candidate_I30_joint_fourier_extension.md`, SHA-256 `149164b55f18c343db7a287bc6040cc3d73e5c829d39a7628a43903b9d34194f`.
- `synthesis/PARENT_ROUTE_216_integrated_residual_free_U1_after_Route205.md`, SHA-256 `ce567854620653a601a4de4d9ae4c29ce1d6c6e6d75131f5c4256b19bebb1794`.
- `outputs/G471/RESULT.md`, SHA-256 `f67830dc522b3d3fbe577ca1b7564736d69650920cb0d5f1a821ee81117725bc`.
- `outputs/G483/RESULT.md`, SHA-256 `fdf00a0271651266c30e57dd1ac7bf3401d7bcd8ddaf6e94c134fe3f94787212`.
- `outputs/G484/RESULT.md`, SHA-256 `f72713219939ecde20ae0f505fb4fe4473541bede8e0f5cb47dbf62903a5c17e`.
- `outputs/G488/RESULT.md`, SHA-256 `9d4d220e0c1877a12840b129b269dc278ba1c79f5e973190d8cdba7af221479c`.
- `outputs/G489/RESULT.md`, SHA-256 `2c8b9b153b5de72f4830d9e46f392fb26f821a7162ce1ff6b124890a0490ac84`.
- `outputs/G501/RESULT.md`, SHA-256 `0273e0ffc5aba86f29a02469319c53519c796c349a4f13c2abc8295562797ddf`.
- `outputs/G405/RESULT.md`, SHA-256 `6d97e59f48637a6479c250d27efaa7d4f1a3fcb05c8d910081a03321ccd3877f`.

### Primary sources

1. A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, cached text
   `outputs/G483/sources/irving1301.6372.txt`, SHA-256
   `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.
   Read Lemma 2.1 and the full proof of Lemma 3.2, including the final `a=uvc` support-removal step.
2. E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, cached text
   `outputs/G362/sources/fouvry_shparlinski_2011.txt`, SHA-256
   `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.
   Read the exact short Kloosterman–Ramanujan Lemma 2.1 from which Irving derives his weakened Lemma 2.1.

## 2. G509 geometry and notation retained

On a fixed compact substrip of

\[
\frac9{16}<\beta<\frac7{12},
\]
put

\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta=\frac12-\lambda.
\]

G509's transition anatomy writes

\[
q=pr,
\qquad
R=N^\rho,
\qquad
G=N^{1/2-\rho},
\qquad
P=N^\beta,
\]

where `p~G` is an actual prime, `r~R` is the arbitrary near-`lambda` cofactor, and

\[
\rho=\lambda+\delta,
\qquad
Z=N^\delta=R/N^\lambda.
\]

For the lower transition line the Route205 critical power is exactly

\[
E_2
=\frac\beta2+\frac34-\frac\rho4
=1-\frac\delta4.
\]

The opposite branch is

\[
E_1
=\beta+\frac14+\frac\rho2
=2\beta-\frac14+\frac\delta2,
\]

and is fixed-power below one on every compact beta substrip for a shrinking collar.

A transient exact-rational checker reverified these identities and the exceptional-sector exponents at representative rational beta values. It returned `PASS` and created no project file.

## 3. Exact source locations of Irving's epsilon loss

Irving's printed Lemma 3.2 is

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\varepsilon
\left(1+\frac a{LMQ}\right)^{1/2}
\left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\varepsilon.
\]

The proof-level sources relevant to G528 are:

1. **Irving Lemma 2.1.** Irving explicitly says it is obtained from Fouvry–Shparlinski by inserting crude `phi` and divisor estimates.
2. **Off-diagonal gcd summation.** Irving uses
   \[
   \sum_{h\le H}(h,n)\ll H\tau(n)\ll_\varepsilon Hn^\varepsilon.
   \]
3. **Removing coefficient support coprime to the fixed numerator.** Irving writes
   \[
   (l,a)=u,
   \qquad
   a=bu,
   \qquad
   l=ku,
   \]
   then
   \[
   (m,b)=v,
   \qquad
   m=vj,
   \qquad
   b=cv,
   \]
   so `a=uvc`, and finally counts these factorizations by `O(a^epsilon)`.
4. In the later prime theorem Irving also absorbs Vaughan divisor coefficients into `Q^epsilon`; Route205 instead uses Lemma 3.2 directly on the already-grouped Vaughan product, so G528 must audit that grouped coefficient separately rather than inherit this last shorthand.

No source theorem gives an epsilon-uniform constant when epsilon tends to zero. G488 was correct on this point.

## 4. Exact Fouvry–Shparlinski short-sum factors

The primary Fouvry–Shparlinski Lemma 2.1 keeps the factors that Irving suppresses. For modulus `c`, numerator `b`, and a short interval, it has a Ramanujan/main contribution containing exact gcd and totient ratios, plus a square-root contribution

\[
\tau(c)\tau((b,c))\log(2c)c^{1/2}.
\]

Therefore the source `c^epsilon` is not literally “just one divisor moment”; it abbreviates:

- `c/phi(c)`-type ratios;
- `tau(c)`;
- `tau((b,c))`;
- one completion logarithm `log(2c)`.

In the G509 prime transition block, after the coprimality-to-numerator reduction and for distinct primes `p_1,p_2`,

\[
c=r p_1p_2,
\qquad
(b,c)=(p_1-p_2,r).
\]

Because the physical support is squarefree, `p_i` do not divide `r`; and for distinct primes neither divides `p_1-p_2`. Hence

\[
\tau(c)\ll\tau(r),
\qquad
\tau((b,c))\le\tau(r).
\]

All fixed moments of these factors over `r~R` are `R(log R)^{O(1)}`. The totient ratios are at worst powers of `loglog N`. The explicit completion logarithm is a positive `log N` power, but it is fixed and can be put into a global logarithmic overhead.

Thus the exact source supports a **fixed polylog loss**, but G509's prose should not describe the prime `1/log G` as a pristine logarithm untouched by the Kloosterman source: source-positive logs coexist and belong in `C_0`.

## 5. Weighted averaged-modulus coefficient eta_n

This is source-legal after one explicit weighted-Cauchy insertion.

The G509 theorem-facing sum has the shape

\[
\sum_{n\sim P}|\eta_n|
\left|
\sum_{r\sim R}\sum_{p\sim G}^{p\ {m prime}}
\gamma_{r,p}e_n(A\overline{rp})
\right|.
\]

Irving's proof first moves the `l` variable outside the absolute value. For fixed `r`, replace his unweighted first Cauchy

\[
\sum_{n\sim P}|S_r(n)|
\le P^{1/2}\left(\sum_{n\sim P}|S_r(n)|^2\right)^{1/2}
\]

by

\[
\sum_{n\sim P}|\eta_n||S_r(n)|
\le
\left(\sum_{n\sim P}|\eta_n|^2\right)^{1/2}
\left(\sum_{n\sim P}|S_r(n)|^2\right)^{1/2}.
\]

The second factor is **exactly Irving's same arithmetic second moment**. The grouped asymmetric-Vaughan coefficient has, for fixed finite route bookkeeping,

\[
|\eta_n|\ll\tau_J(n)(\log N)^B
\]

for fixed `J,B`; hence fixed divisor-moment estimates give

\[
\sum_{n\sim P}|\eta_n|^2
\ll
P(\log N)^{C_\eta}.
\]

Therefore the new modulus weight costs only `log^{C_eta/2}N`; it does not require a pointwise `N^epsilon`, and no polynomial representation-family is restored after grouping.

This is the proof G509 needed to display explicitly.

## 6. Prime restriction and the two Irving branches

For fixed `r`, the large reciprocal variable is restricted to primes `p~G`.

### Diagonal

The diagonal `p_1=p_2` contains only

\[
\ll G/\log G
\]

choices. After the weighted modulus Cauchy and the final square root, it gives

\[
\frac{P R G^{1/2}}{(\log G)^{1/2}}
\]

up to fixed logarithmic losses.

### Square-root Kloosterman term

For the off-diagonal square-root term there are at most

\[
\ll G^2/(\log G)^2
\]

ordered prime pairs. The modulus inside the short Kloosterman bound has size

\[
r p_1p_2\asymp R G^2.
\]

Ignoring only the fixed divisor/totient/log factors already put into `C_0`, the square-root term before Cauchy is therefore

\[
R^{1/2}G\cdot \frac{G^2}{(\log G)^2}.
\]

After the weighted new-modulus Cauchy and summation over `r`, this yields the critical branch

\[
\boxed{
\frac{P^{1/2}R^{5/4}G^{3/2}}{\log G}
}
\]

up to a fixed power of `log N`.

So the full `1/log G` prime-density gain in the **critical branch** is real. It is not a prime-pair theorem; it is merely the cardinality of two prime summation variables before the square root.

### Ramanujan/gcd branch

For the other off-diagonal source term, enlarge one prime variable to all integer differences:

\[
\sum_{p_1\sim G}
\sum_{p_2\sim G}^{p_2\ {m prime}}
(p_1-p_2,r)
\ll
\frac{G^2}{\log G}\tau(r).
\]

After including the exact totient factors and Cauchy, this gives only fixed-power-smaller terms of shapes

\[
P^{1/2}RG(\log N)^C,
\qquad
PR^{1/2}(\log N)^C.
\]

Their N-exponents are at most `beta/2+1/2` and `beta+rho/2`, both uniformly below one. No delicate prime-pair distribution is required.

## 7. The primitive-numerator sentence in G509 is false

G509 states that on the “primitive Route205 transition packet” the final Irving support-removal step disappears because both reciprocal factors are already coprime to the material numerator.

That is not inherited from Route205.

G484 explicitly records the opposite guardrail:

> for a nonzero material frequency, additive reciprocity does not require `(K,q)=1`; Irving Lemma 3.2 permits arbitrary integer numerator, and exact material-frequency numerator gcd layers must be retained.

G405 likewise treats `D=(K_j,q)` by an explicit numerator descent. Therefore G509's shortcut cannot be accepted literally.

This is the main reason G528 is **REPAIR rather than PASS**.

## 8. Source-legal repair of arbitrary material numerator

The error is repairable without returning to a pointwise `tau(A)` loss.

Let the nonzero Irving numerator be `A` (in Route205, `A=Nh` up to inherited fixed factors). First split the prime sum into

\[
\mathcal P_0=\{p\sim G:p\nmid A\},
\qquad
\mathcal P_A=\{p\sim G:p\mid A\}.
\]

Because `|A|=N^{O(1)}` on the material range and `G=N^{c+o(1)}` with fixed `c>0`,

\[
\#\mathcal P_A
\le \frac{\log|A|}{\log G}=O(1)
\]

uniformly on a compact beta substrip.

The `p|A` family is therefore sparse and fixed-power small. This agrees with the independently audited G489 exceptional-prime ledger: material `h` is shorter than the giant prime, so a giant physical prime dividing `K=Nh` is a fixed-target divisor and there are only `O(1)` such primes. Directly replaying the Cauchy calculation with `O(1)` large-prime values gives branches no larger in power than

\[
PR,
\qquad
P^{1/2}R^{5/4}G^{1/2},
\]

whose equality-line exponents are respectively

\[
3\beta-1,
\qquad
2\beta-\frac12,
\]

both at most `3/4` and `2/3` at the hostile top. Thus this sector is safely fixed-power negligible after all logarithmic restoration.

Now take `p\nmid A`. Irving's final source decomposition has

\[
u=(r,A),
\qquad
r=uk,
\qquad
A=ub.
\]

Since `p` is prime and `p\nmid A`, the second source gcd is necessarily `v=(p,b)=1`. Thus no three-way unweighted factorization count is needed. For each `u|A`, Irving's transformed lengths/numerator are

\[
R_u=R/u,
\qquad
G_u=G,
\qquad
A_u=A/u.
\]

Crucially the conductor ratio is invariant:

\[
\frac{A_u}{R_uGP}
=rac A{RGP}.
\]

The two principal branches gain factors

\[
u^{-1}
\qquad\text{and}\qquad
u^{-5/4},
\]

respectively. Therefore summing **all** source gcd states costs only

\[
\sum_{u|A}\frac1u
=\sigma_{-1}(A)\ll\log\log(3|A|),
\]

and

\[
\sum_{u|A}u^{-5/4}
\le\zeta(5/4).
\]

This is pointwise in the material numerator; no target average and no `epsilon(N)` are introduced.

Hence the exact source `a=uvc` step is repairable at fixed polylog cost in the prime-sensitive collar. The source's crude `O(a^epsilon)` count is not needed.

## 9. Smooth/Archimedean/material-frequency logarithms

The reciprocity factor is

\[
e(A/(rpn)).
\]

Its normalized variation is controlled by

\[
|A|/(RGP).
\]

For material `A=Nh` and frequency length `H=QP/N`, this ratio is `|h|/H`. On the core material range `|h|\ll H(\log N)^B`, any fixed collection of derivatives costs only a fixed power of `log N`; the smooth Fourier tail beyond such a range is arbitrary-power negligible. Therefore no `N^{o(1)}` tensor mass is intrinsically required here: direct Abel/partial summation gives a fixed polylog cost.

The Route125 Poisson factor `H^{-1}` and the complete material-frequency `L^1` mass cancel at power scale. This cancellation supplies no negative logarithm. Any fixed smooth-tail/localizer losses join `C_0`.

The physical logarithmic lift

\[
\frac{\log b\log f}{\log(mf)}
\]

is a genuine positive factor `asymp log N` on the macroscopic cells. The critical prime restriction supplies `1/log G`, and on the compact transition strip

\[
\log G\asymp\log N.
\]

Thus these two leading logs cancel up to a fixed constant. The explicit positive logs from the short-Kloosterman source, `eta_n` moment, gcd/totient factors, smooth separation, dyadic families, and any enlarged material range remain as a single fixed `log^{C_0}N` overhead.

## 10. Uniformity in beta and shrinking collar

G509 correctly restricts the claim to a fixed compact beta substrip. Let

\[
K_\beta\Subset(9/16,7/12).
\]

The transition anatomy requires collar width `w=w(N)` satisfying

\[
3w<\min\{\nu-\lambda,\nu-2\lambda\}.
\]

On a compact beta substrip the right side has a fixed positive lower bound, so every `w(N)->0` satisfies this eventually. The analytic source constants above are then uniform for

\[
0\le\delta\le w(N):
\]

- `R,G,P` remain fixed positive powers of `N` bounded away from zero/infinity exponents;
- `log G asymp log N` uniformly;
- Irving's conductor factor is polylogarithmic uniformly on the material range;
- fixed divisor moments have constants independent of the dyadic lengths;
- prime-count upper bounds are uniform;
- the first Irving branch and every exceptional/gcd branch retain fixed positive power margins.

No theorem is certified by this audit if beta itself approaches `7/12` on the same scale as the structural gap `nu-2lambda`; the anatomy condition must still be checked. Equality `delta=0` remains analytically critical.

## 11. Corrected prime-sensitive bound and collar criterion

Collecting the exact source factors yields, for some fixed finite `C_0`, the restored selected transition packet estimate

\[
\boxed{
\mathcal T_{\rm collar}(Z)
\ll
N Z^{-1/4}(\log N)^{C_0}
+N^{1-c_\beta}
}
\]

uniformly on every fixed compact beta substrip and every source-legal shrinking transition collar. Here `c_beta>0` is fixed on that compact set, and `C_0` depends only on the finite frozen Vaughan/smooth/divisor bookkeeping, not on `N`, `delta`, or the particular material frequency.

G528 does **not** extract a numerical value of `C_0`: the project sources leave several fixed divisor/smooth exponents symbolic. What is source-legal is the existence of one fixed exponent.

The exact condition delivered by this bound is

\[
\frac{N Z^{-1/4}L^{C_0}}{N/L}
=rac{L^{C_0+1}}{Z^{1/4}}
\longrightarrow0.
\]

Therefore the weakest explicit asymptotic condition in terms of this audited `C_0` is

\[
\boxed{
\frac{Z^{1/4}}{L^{C_0+1}}\to\infty
}
\]

or equivalently

\[
\boxed{
\frac Z{L^{4(C_0+1)}}\to\infty.
}
\]

If `Z=L^C`, every fixed

\[
C>4(C_0+1)
\]

works. G509's displayed `C_1=4(C_0+2)` is safe but not weakest. At `C=4(C_0+1)` one gets only the critical `O(N/L)` scale unless an additional slowly growing factor is present.

For a dyadic union `Z>=Z_0`, the `Z^{-1/4}` cells form a geometric series, so summing the collar does not itself cost another full logarithm; the smallest `Z` controls the union.

## 12. Classification reached in the audit

- Exact G509 transition power `E_2=1-delta/4`: survives.
- Forced prime cardinality gain in the critical branch: survives.
- Grouped Vaughan modulus coefficient with fixed polylog loss: survives after an explicit weighted Cauchy step.
- Exact Fouvry–Shparlinski divisor/phi/completion factors: fixed-polylog after `r`-average; G509's shorthand needs clarification.
- G509 statement that the material numerator is already primitive: **false**.
- Irving final `a=uvc` source loss: **repairable** by splitting `p|A`, then summing `u|A` with `u^-1` / `u^-5/4` weights.
- Fixed `C_0` existence: **source-legal after repair**.
- Numerical explicit `C_0`: **not extracted/certified by the symbolic inherited bookkeeping**.
- Exact `o(N/log N)` criterion: `Z^(1/4)/L^(C0+1)->infinity`.
- Equality `Z=1` and the bounded critical inner collar: remain open.
- Goldbach: open.

No Lean/lake command was run. No push was performed.
