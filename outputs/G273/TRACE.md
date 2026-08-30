# G273 TRACE — additive reciprocity / Kloosterman / spectral attack

Date: 2026-08-30
Durable child: `goldbach-g273-260830`
Logical session: `s_ba1d8a91f4509dc24ae84835`
Role: research

## 0. Scope and discipline

- Read `tasks/G273.md` and `00_RESEARCH_PROTOCOL.md` first.
- All project writes are confined to `outputs/G273`.
- No Lean/lake command and no push was used.
- No sibling RESULT/TRACE was read.
- Fixed even target `N` is kept fixed throughout. No averaging in `N` is introduced.

## 1. Project sources independently read

The following project reductions were read directly because they define the current obstruction or the comparison route:

- `synthesis/PARENT_ROUTE_061_subpower_hyperbola_zero_free_extension.md`;
- `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`;
- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`;
- `synthesis/PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md`;
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`;
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`;
- `synthesis/PARENT_ROUTE_120_selector_zero_moment_but_first_log_moment_revives.md`;
- `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`;
- `synthesis/PARENT_ROUTE_122_quantitative_polynomial_uniformity_near_miss.md`.

The theorem-facing naked core is therefore taken to be a smooth dyadic piece of

\[
  \sum_{ab+y=N}\mu(a)\mu(y)\log b,
\]
with the Route111 collar `a > N^{1/2} log(N)^{-B}` already removed, and with central additive shares treated separately from endpoints. Route121 identifies the same object as the selector `q=1` hard atom. Route117 warns that highly unbalanced sectors survive, so no balanced-Type-II assumption is made.

## 2. Primary sources independently inspected

### Bettin--Chandee

Local primary source: `literature/bettin_chandee_1502.00769_source` (gzip-compressed TeX), title *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769.

The source was decompressed only in memory. The relevant statement is Theorem 1 (`thm:boundTri`, printed pp. 2--3 in the arXiv PDF): for arbitrary dyadic coefficient sequences and `(m,n)=1`,

\[
\mathcal B(M,N,A)
\ll \|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\left[
(AMN)^{7/20+\varepsilon}(M+N)^{1/4}
+(AMN)^{3/8+\varepsilon}(AN+AM)^{1/8}
\right].
\]

No reduced-residue or primitivity hypothesis is imposed on the coefficient sequences; the summation itself requires `(m,n)=1`, and `vartheta` only has to be nonzero. Remark 1 (p. 3) permits a controlled smooth perturbation of the reciprocal phase. Corollary 1 (p. 4) is the determinant-equation application with arbitrary coefficient sequences on the two `n` variables and smooth weights on the two `m` variables.

### Wright 2026

Local primary source: `literature/wright_2604.25177_source`, arXiv:2604.25177, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*.

The source archive was read in memory. Theorem `BCimprovement` treats

\[
  e\!\left(\vartheta a\bar m/(nR)\right)
\]
when the denominator has a **fixed factor** `R`, under `M << N^2` and polynomial-size `R`. In the G273 gcd-reduced phase the common gcd moves into the numerator parameter `vartheta=N/g`; the denominator is `a_0` and has no fixed factor. Hence the legal specialization is `R=1`, where Wright explicitly says the result is Bettin--Chandee (7.2). The resulting exponent check is recorded below and does not extend the BC region.

### Blomer--Pascadi 2026

Local primary source: `literature/blomer_pascadi_2607.24311_source`, arXiv:2607.24311, *Bilinear forms with Kloosterman sums via quadratic characters*.

The general theorem `thm:bilinear-forms-general` was read from the source TeX. It bounds, for a fixed modulus `c`, bilinear forms in complete Kloosterman sums

\[
  \sum_{m,n}\alpha_m\beta_n S(am,n;c)
\]
with arbitrary coefficient sequences, but its parameter `a` is a unit modulo `c`. This is a complete-Kloosterman, fixed-modulus theorem, not an incomplete reciprocal-fraction theorem with a varying modulus.

## 3. Why the original two-Mobius form has no legal direct Poisson step

In

\[
  \sum_{a,b}\mu(a)\mu(N-ab)\log b,
\]
Poisson in `b` is not legal as a smooth-variable transformation because the weight `mu(N-ab)` is arithmetically rough on the `b` scale. Taking Fourier transforms of that sequence simply repackages the fixed-target Mobius correlation and supplies no theorem-facing smooth phase. This is the first reason a literal imitation of Route088 fails.

## 4. Exact logarithmic lift

A different exact identity creates a smooth factor without changing the fixed target. Since

\[
  \Lambda=\mu*\log,
  \qquad
  \mu*\Lambda=-\mu\log,
\]
put

\[
  \kappa:=\mu*\mu.
\]
Then for every `y>1`, coefficientwise,

\[
  \boxed{
  \mu(y)
  =-\frac{1}{\log y}
   \sum_{mf=y}\kappa(m)\log f.
  }
  \tag{4.1}
\]

Indeed `mu*Lambda=kappa*log=-mu log`. Thus a localized core becomes exactly

\[
  \boxed{
  -\sum_{ab+mf=N}
  \mu(a)\kappa(m)
  \frac{\log b\,\log f}{\log(mf)}
  \;W(a,b,m,f),
  }
  \tag{4.2}
\]
where the dyadic/smooth partition can be inserted after the identity. This preserves the fixed integer `N`.

This is the key G273 bridge: `a,m` carry arbitrary arithmetic coefficients, while `b,f` are smooth variables, exactly the orientation needed for the Route088 Poisson mechanism.

## 5. Separating the harmless `1/log(mf)` amplitude

On a dyadic box `m~M`, `f~F`, `MF~Y`, with a central share `Y >= N/log(N)^K`, one has `log Y ~ log N` and `log(mf/Y)=O(1)`. For any fixed `J`,

\[
  \frac1{\log(mf)}
  =\frac1{\log Y}
   \sum_{j<J}
   \left(-\frac{\log(mf/Y)}{\log Y}\right)^j
   +O_J((\log N)^{-J-1}).
\]

Each power of `log(mf/Y)=log m+log f-log Y` is a finite sum of a function of `m` times a function of `f`. The remainder is arbitrary-log negligible after choosing `J`, because the relevant divisor-counted number/absolute weight of solutions of `ab+mf=N` is `N log(N)^{O(1)}`. Hence the BC-facing amplitude can be separated with only powers of `log N`.

## 6. Exact gcd reduction and Poisson phase

Localize

\[
  a\asymp A,\quad b\asymp B,\quad m\asymp M,\quad f\asymp F,
\]
with both additive shares macroscopic up to polylogarithmic factors; more explicitly,

\[
N(\log N)^{-O(1)}\ll AB,MF\le N.
\]

Let

\[
  g=(a,m),\qquad a=ga_0,\qquad m=gm_0.
\]
A solution requires `g|N`; write `N=gN_0`. Always `(a_0,m_0)=1`. Unlike Route088, `kappa(m)` does not force `m` squarefree, so one must **not** claim pairwise coprimality of `g,m_0`; this is unnecessary. For fixed `g`, the coefficients are simply `mu(ga_0)` and `kappa(gm_0)`.

The equation is

\[
  a_0b+m_0f=N_0,
\]
so

\[
  \boxed{f\equiv N_0\overline{m_0}\pmod{a_0}.}
  \tag{6.1}
\]

Poisson in the smooth `f` variable gives

\[
  \frac1{a_0}\sum_{h\in\mathbb Z}
  \widehat\Phi_{a_0,m_0}(h/a_0)
  e\!\left(hN_0\frac{\overline{m_0}}{a_0}\right).
\]

Thus the nonzero frequencies have the exact phase

\[
  \boxed{
  e\!\left(\frac Ng\,h\frac{\overline{m_0}}{a_0}\right),
  }
  \tag{6.2}
\]
which is precisely Bettin--Chandee's reciprocal fraction. Smooth Fourier decay gives

\[
  H\asymp \frac{a_0}{F}\asymp\frac{A}{gF}
  \asymp \frac{AM}{gN}
  \tag{6.3}
\]
in a fixed macroscopic share, and the Poisson size prefactor is

\[
  \frac{F}{a_0}\asymp\frac{gF}{A}.
  \tag{6.4}
\]

For the theorem application, split `h!=0` into the two signs, replace `h<0` by `|h|` and `vartheta` by `-N/g`, and dyadically decompose `1<=|h|<=H(\log N)^{O(1)}`. This costs only an additional logarithmic factor and puts each block exactly into Bettin--Chandee's positive dyadic frequency convention.

The BC conductor factor is benign:

\[
  \frac{(N/g)H}{(M/g)(A/g)}
  \asymp \frac{N}{MF}
  =\log(N)^{O(K)}.
  \tag{6.5}
\]

No averaging over `N` has appeared. The averaging source is the genuine family `(h,m_0,a_0)` at this one fixed target.

## 7. Exact coefficient norms

The first coefficient norm is

\[
  \|\mu(ga_0)\|_2\le (A/g)^{1/2}.
\]

For `kappa=mu*mu`, at prime powers

\[
  \kappa(p)=-2,\qquad \kappa(p^2)=1,\qquad \kappa(p^e)=0\ (e\ge3),
\]
so `|kappa(n)|<=tau(n)`. Also `tau(n)^2<=tau_4(n)` multiplicatively, and

\[
  \sum_{n\le x}\tau_4(n)
  =\#\{rstu\le x\}
  \ll x(1+\log x)^3.
\]
Hence

\[
  \boxed{
  \sum_{m_0\asymp M/g}|\kappa(gm_0)|^2
  \ll \tau(g)^2\frac Mg(\log N)^3,
  }
  \tag{7.1}
\]
so

\[
  \|\kappa(gm_0)\|_2
  \ll \tau(g)(M/g)^{1/2}(\log N)^{3/2}.
\]

After the finite logarithmic separation, the `h` coefficient has norm `H^{1/2} log(N)^{O(1)}`. Thus the only difference from the Route088 norm ledger is a harmless polylogarithm/divisor factor; there is no hidden power loss from replacing the second `mu` by `kappa`.

## 8. Bettin--Chandee exponent ledger

Write

\[
  A=N^\alpha,\qquad M=N^\beta,
  \qquad s=\alpha+\beta,
\]
ignoring polylogarithmic perturbations. The `g=1` term is worst up to `N^{o(1)}`; increasing `g` shortens both coefficient ranges and the frequency range, while the extra `tau(g)` is subpower after the divisor sum.

If `s<1` by a fixed amount, then `H=N^{s-1}<1` by a fixed power, and every nonzero Poisson frequency is rapidly negligible by repeated integration by parts.

For `s>=1`, multiplying the Poisson prefactor, the three L2 norms, and Bettin--Chandee Theorem 1 gives the two exponents

\[
  \boxed{
  E_1(\alpha,\beta)
   =\frac7{10}(\alpha+\beta)
    +\frac14\max(\alpha,\beta)+\frac3{20},
  }
  \tag{8.1}
\]

and

\[
  \boxed{
  E_2(\alpha,\beta)
   =\frac78(\alpha+\beta)
    +\frac18\max(\alpha,\beta).
  }
  \tag{8.2}
\]

Therefore the complete **nonzero-frequency** part of the lifted dyadic box is

\[
  \ll N^{\max(E_1,E_2)+\varepsilon}(\log N)^C,
\]
and is `o(N/log N)` with a fixed power margin whenever `E_1<1` and `E_2<1`.

Checks:

- `alpha=beta=1/2`: `E_1=39/40`, `E_2=15/16`; hence `N^{39/40+o(1)}`.
- On `alpha+beta=1`, the reciprocal boundary is power-saving for `2/5<alpha,beta<3/5`.
- At the Route111 root `alpha=1/2`, the direct BC method continues past `beta=1/2` only to
  \[
    \boxed{\beta<10/19};
  \]
  at `beta=10/19`, `E_1=1` exactly. Thus the first BC-uncontrolled large-`m` sector has `M>=N^{10/19+o(1)}` and correspondingly `F<=N^{9/19+o(1)}`.

A symbolic rational check was run locally and confirmed `E_1(1/2,10/19)=1`, `E_2(1/2,10/19)=293/304`.

## 9. The zero mode is retained, not discarded

The `h=0` contribution is

\[
  \boxed{
  Z=\sum_{g\mid N}\sum_{a_0,m_0}
   \mu(ga_0)\kappa(gm_0)
   \frac{1}{a_0}\widehat\Phi_{a_0,m_0}(0),
  }
  \tag{9.1}
\]
up to the finite separated logarithmic amplitudes.

It has no reciprocal oscillation. It may plausibly be approachable by ordinary zero-free/PNT cancellation in one of the arithmetic variables or by exact global recombination, but G273 does **not** promote such an estimate without a separate source-and-uniformity audit. Thus (8.1)--(8.2) are explicitly an off-zero theorem, not a bound for the entire centered core.

This prevents the positive bridge from being misreported as Goldbach closure.

## 10. Spectral/Kuznetsov/Deshouillers--Iwaniec test

For fixed modulus `c=a_0`, completing the arbitrary `m_0`-sum gives schematically

\[
 \sum_{m_0}\beta_{m_0}e(k\overline{m_0}/c)
 =\frac1c\sum_{r\bmod c}\widehat\beta_c(r)S(r,k;c).
 \tag{10.1}
\]

This is a legal identity, but the dual coefficients `hat beta_c(r)` depend on the modulus `c`. At the central root `M~c`, Parseval gives

\[
 \sum_r|\widehat\beta_c(r)|^2\asymp cM\,\|\beta\|_{\rm normalized}^2,
\]
while the complete-Kloosterman second moment is of order `c^2` up to divisor factors. Completion followed by Cauchy therefore returns size `~c` for one modulus, and summing `c~N^{1/2}` moduli returns `~N`: no saving at the target scale. More importantly, a standard Kuznetsov/Deshouillers--Iwaniec spectral large sieve does not accept the modulus-dependent dual coefficient array in (10.1) as a single fixed coefficient sequence without another Cauchy step that incurs this loss.

Hence the direct spectral completion is a quantified no-gain route here; Bettin--Chandee is precisely better adapted to the incomplete reciprocal-fraction family with arbitrary coefficients.

## 11. Wright theorem test

Map Wright's variables as

- Wright frequency length `A_w = H`,
- inverted-variable length `M_w=M/g`,
- denominator length `N_w=A/g`,
- fixed denominator factor `R=1`.

There is no nontrivial fixed `R>1` to exploit. At the central root Wright's `R=1` estimate again has largest exponent `39/40`. At `alpha=1/2`, one of its five savings terms becomes critical already at

\[
  \beta=11/21\approx0.52381,
\]
which is slightly **worse** than the headline Bettin--Chandee boundary `10/19≈0.52632`. So Wright 2026 is a theorem near-miss for this phase, not an extension.

## 12. Blomer--Pascadi theorem test

Applying (10.1) would make one complete-Kloosterman argument `r` range over a full interval of length `c`, while the other argument is the short frequency `h`. In Blomer--Pascadi's general fixed-modulus bound, putting one argument length equal to `c` leaves the term

\[
  M^{1/15}/c^{1/15}=1
\]
in their saving factor `H(M,N,c)`, so the theorem gives no nontrivial saving in this completed geometry even before the sum over moduli. In addition, their displayed theorem requires the fixed multiplier `a` to be a unit modulo `c`, whereas `k=(N/g)h` need not be coprime to `a_0` without additional gcd splitting.

Thus the 2026 complete-Kloosterman improvement does not beat the reciprocal-fraction treatment for G273.

## 13. First exact remaining obstructions

There are two different obstructions and they must not be conflated:

1. **Zero mode:** even in the BC-covered exponent region, (9.1) survives and contains no Kloosterman phase. A pure reciprocal/spectral theorem cannot remove it.
2. **Unbalanced off-zero region:** even after isolating/subtracting the zero mode, the BC exponents fail in large-`m`/short-`f` boxes. At `A~N^{1/2}` the first boundary is `M=N^{10/19}`. The extreme `f=O(1)` slice is a fixed-target affine `mu`--`kappa` correlation after the lift. Any theorem stable under ordinary `f`-localization would have to control such slices; none of the audited Kloosterman theorems does.

The log lift therefore creates a genuine reusable partial Kloosterman interface but does not evade the fixed-target obstruction globally. It also does not alter Route121's warning that the selector `q=1` hard atom can be isolated by ordinary `q` localization.

## 14. Classification

- exact logarithmic lift (4.1)--(4.2): **proved lemma**;
- coefficient norm (7.1): **proved lemma**;
- exact fixed-`N` reciprocal phase (6.2): **proved lemma**;
- BC off-zero region (8.1)--(8.2): **literature-dependent proved local lemma**, from Bettin--Chandee Theorem 1 plus the displayed exact reduction;
- standard spectral completion as a stronger route: **negative/no-gain certificate in the direct completion geometry**;
- Wright 2026 fixed-factor theorem: **near-miss, no applicable fixed factor; `R=1` does not improve BC**;
- Blomer--Pascadi 2026 complete-Kloosterman theorem: **near-miss/no saving after the necessary completion**;
- zero-mode estimate: **open in this child**;
- large-`m` / short-`f` remainder: **open**;
- Goldbach conjecture: **OPEN**.
