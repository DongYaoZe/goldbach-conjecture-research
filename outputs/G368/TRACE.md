# G368 TRACE — all-small balanced multilinear attack

Date: 2026-08-30
Durable child: `goldbach-g368-260830`
Logical session: `s_01845faa0a5f7c6b88241a10`

## 0. Scope, isolation, and durable-state repair

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G368.md` first.
- G368 named no independent duplicate sibling, so the required starting source `G356` was read directly.
- Read relevant current parent synthesis Routes135–139, 145, 146.
- Independently inspected primary Bettin–Chandee and Wright sources. DRZ arXiv:2601.00292 v1 was not used; the project guardrail marks it withdrawn/unusable.
- Fixed even Goldbach target is never averaged. Below it is denoted `N0` to avoid collision with theorem parameters.
- No Lean/lake and no push.
- Deliberate project writes are confined to `outputs/G368`.

The LWS durable task `goldbach-g368-260830` initially existed only as a `tasks` row (`QUEUED`) with no `worker_protocol_tasks` or `child_dispatches` row. The official `child-create` command could not attach a dispatch to an existing orphan task. After read-only comparison with neighboring G36x records and assertions that the task was untouched, unbound, and the parent `goldbach-main-260828` was OPEN, only the two missing durable rows were inserted transactionally. No browser state was touched. The required `child-bind-session` command then succeeded.

Source snapshot hashes used here:

- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G368.md`: `8fef9f2bbb91bdfecd9e22005ce43bc864fbfa9cbeeb11862661d3adb1abb515`
- `outputs/G356/RESULT.md`: `2f38c9bbc01fc58f61364855346269407b81ca0ce31e4cbbb8db5b4229e8adcc`
- Route135: `024cd34b8d0c0bffa2161c9d5b1d18cc1ae04ae22444fe38c212a4cfdd38c153`
- Route136: `0579f15ea07f8c6af1ba8fa8795e763c97baa0d95d02f37f04f6fffaf19a501c`
- Route137: `03ac4df8d366eacd6fed438c228ee7c620206e8e9bcfd3933b5592a24ab5d30d`
- Route138: `0afd56e22095f2274d68b44d7d546e59d872fb3376be4a3f341b595a2bea5b7c`
- current Route139: `096eeb94449089adec2ffc89ea3d6bb668ac3173b875e4a4b8cfd05fef0d9284`
- Route145: `ea93d0536465ff13b786be5f87be0849cf4afc394f5e91a0d14b4f08f8eac00c`
- Route146: `4eb7db6d5bc2797a7943b3e6583c537f444c19fe9b583ce12bc1b755c3242853`
- Bettin–Chandee cached primary source: `2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`
- Wright cached arXiv source: `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`

Current arXiv metadata was also checked: Wright arXiv:2604.25177 is at v2, revised 7 Aug 2026.

## 1. Exact starting geometry from G356

In the primitive all-small H5 layer, G356 has

\[
A=N_0^\alpha,\qquad M=N_0^\beta,\qquad H\asymp \frac{AM}{N_0},
\]

with `A` the reciprocal modulus scale and `M` the squarefree all-small core scale. At the live wall `alpha=1/2`, H5 starts at `beta=10/19+o(1)`.

The all-small condition supplies a deterministic balanced split

\[
u=de,\qquad D=N_0^\delta,\quad E=N_0^\epsilon,\quad DE\asymp M,
\]

which may be oriented so that `D<=E`, hence

\[
\frac\beta3\le\delta\le\frac\beta2,
\qquad
\frac\beta2\le\epsilon\le\frac{2\beta}3,
\qquad
\delta+\epsilon=\beta.
\tag{1.1}
\]

The theorem-facing primitive block has schematic form

\[
\mathcal T_{A,D,E,H}(N_0)
=\frac1H\sum_{j\asymp H}\sum_{a\asymp A}\mu(a)
\sum_{d\asymp D}\sum_{e\asymp E}
\kappa(d)\kappa(e)\Xi(d,e)W(a,d,e,j)
 e_a(N_0j\overline d\,\overline e),
\tag{1.2}
\]

with inherited coprimalities. `Xi` is the coupled canonical all-small selector. The `1/H` normalization is the Route125 Poisson prefactor. The target is `o(N0/log N0)`.

G356 already showed that fixed-`a` separated Fourier orthogonality gives only `A^(3/2) M^(1/2)`, too large. G368 therefore keeps `d,e` separate until theorem use.

## 2. Primary Bettin–Chandee audit: recombination simply returns Route135

Primary source: S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, Adv. Math. 328 (2018), 1234–1262; Theorem 1, arXiv:1502.00769 manuscript p.2.

For arbitrary coefficients supported on dyadic intervals and `theta != 0`, their Theorem 1 bounds

\[
\sum_{a,m,n\atop(m,n)=1}\nu_a\alpha_m\beta_n
 e\!\left(\vartheta\frac{a\bar m}{n}\right)
\]

by

\[
\|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\left((AMN)^{7/20+\varepsilon}(M+N)^{1/4}
 +(AMN)^{3/8+\varepsilon}(AN+AM)^{1/8}\right).
\tag{2.1}
\]

Exact reciprocity gives

\[
e_a(N_0j\overline{de})
=e_{de}(-N_0j\bar a)e\!\left(\frac{N_0j}{ade}\right).
\tag{2.2}
\]

If `d,e` are recombined to `u=de`, (2.2) maps back to the ordinary Route125/Bettin–Chandee trilinear architecture with denominator `u`. Route135 has already optimized exactly that recombined interface and stops at `beta=10/19` for `alpha=1/2`. Hence ordinary BC after recombination is not a new attack on G356 factorability.

## 3. Wright fixed-factor theorem: the natural non-recombined map

Primary source: Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2 (7 Aug 2026), Theorem 2.1, manuscript p.4.

Wright considers

\[
\mathcal B(M_w,N_w,A_w;R)
=\sum_{a_w\sim A_w,m\sim M_w,n\sim N_w\atop(m,nR)=1}
\nu_{a_w}\alpha_m\beta_n
 e\!\left(\vartheta\frac{a_w\bar m}{nR}\right),
\]

under `M_w << N_w^2` and `R << M_w^C` for a fixed large `C`. Theorem 2.1 gives

\[
\begin{aligned}
\mathcal B\ll &M_w^\varepsilon\|\alpha\|_2\|\nu\|_2\|\beta\|_2
(A_wM_wN_w)^{1/2}R^{1/4}
\left(1+\frac{|\vartheta|A_w}{M_wN_w}\right)^{1/4}\\
&\times\left(
N_w^{-1/8}
+R^{1/8}N_w^{1/8}M_w^{-1/4}
+M_w^{1/10}R^{-3/20}A_w^{-1/20}N_w^{-3/20}
+N_w^{3/20}A_w^{-3/20}M_w^{-1/5}
+N_w^{3/8}M_w^{-1/2}
ight).
\end{aligned}
\tag{3.1}
\]

To expose `d,e` simultaneously as far as this theorem permits, use (2.2) and **fix `d` only at theorem application**. Grant, favorably, zero-cost separation of the smooth reciprocal correction in (2.2); this can only make the theorem interface easier. Map

\[
A_w=H,\qquad M_w=A,\qquad N_w=E,\qquad R=D,\qquad\vartheta=-N_0.
\tag{3.2}
\]

The canonical selector is allowed inside the arbitrary `e`-coefficient once `d` is fixed. The theorem averages `j,a,e`; `N0` remains fixed. The hypothesis `A<<E^2` is legal by fixed margin in H5 because `E>=M^{1/2}` and `beta>alpha`. The polynomial condition on `D` is harmless.

The key oscillation ratio is

\[
\frac{N_0H}{AE}=D.
\tag{3.3}
\]

Thus the *published* theorem contributes `D^(1/4)` from its explicit fixed-factor prefactor and another `D^(1/4)` from (3.3).

## 4. Exact first-term obstruction for Wright

Divisor-bounded squarefree `kappa` coefficients have dyadic `L2` norms `D^{1/2}N0^{o(1)}` and `E^{1/2}N0^{o(1)}`. For one fixed `d`, the product of the three coefficient norms with `(HAE)^(1/2)` is

\[
HAE\,N_0^{o(1)}.
\]

Already the first term `E^{-1/8}` in (3.1) therefore gives, after the two `D^{1/4}` factors,

\[
H A E D^{1/2}E^{-1/8}N_0^{o(1)}.
\]

Restore the Poisson prefactor `1/H` and the complete fixed-`d` family (`sum_{d~D}|kappa(d)|=D N0^{o(1)}`). The resulting contribution is

\[
\boxed{
A M D^{1/2}E^{-1/8}N_0^{o(1)}.
}
\tag{4.1}
\]

Its power exponent is

\[
W_1=\alpha+\beta+\frac\delta2-\frac\epsilon8
=\alpha+\frac78\beta+\frac58\delta.
\tag{4.2}
\]

By (1.1),

\[
\boxed{W_1\ge\alpha+\frac{13}{12}\beta.}
\tag{4.3}
\]

At the existing BC wall `(alpha,beta)=(1/2,10/19)`, the lower bound is exactly

\[
\frac{61}{57}=1+\frac4{57}.
\]

So the first Wright term alone is already polynomially too large. The other four terms need not be considered to certify failure of this direct fixed-factor strategy.

The chosen orientation is also optimal for this first-term use of Wright. If one instead fixes the larger factor `E` and takes theorem denominator variable `D`, the corresponding exponent is `alpha+beta+epsilon/2-delta/8`. Its excess over (4.2) is

\[
\frac58(\epsilon-\delta)\ge0.
\]

Moreover the swapped orientation can violate Wright's `M_w<<N_w^2` hypothesis when `D` is near `M^(1/3)`. Thus no alternate `d/e` orientation rescues the black-box fixed-factor theorem.

## 5. Stronger no-go: even a favorable oscillation-factor sharpening is insufficient

The proof architecture naturally suggests the more favorable hypothetical factor

\[
\left(1+\frac{|\vartheta|A_w}{R M_wN_w}\right)^{1/4},
\]

which would be `O(1)` in (3.2), because `N0 H/(DAE)=1`. **This is not claimed as the published theorem.** Grant it only as a best-case stress test.

Then one `D^{1/4}` disappears, but the explicit `R^{1/4}` remains. The normalized first-term scale becomes

\[
A M D^{1/4}E^{-1/8}N_0^{o(1)},
\]

with exponent

\[
W_1^\sharp
=\alpha+\frac78\beta+\frac38\delta
\ge\boxed{\alpha+\beta}.
\tag{5.1}
\]

The H5 exterior has `alpha+beta>1` (in particular `alpha=1/2`, `beta>1/2`). Hence even this favorable correction **still cannot enter H5**. Merely restoring the missing `R` in Wright's oscillation factor would not solve G368.

At the old BC wall `alpha=1/2, beta=10/19`, the minimal excess is `1/38`. If `delta=beta/3`, an additional gain `D^{-theta}` needs `theta>57/380=0.15`; in the most balanced split `delta=beta/2`, the required `theta` rises to `9/40=0.225`. A quarter-power gain in the `d` direction would therefore be genuinely theorem-crossing.

## 6. Generic character/determinant separation hits the exact N0 barrier

There is a second, independent method-specific barrier. Work on the favorable sublayer where `(N0 j,a)=1` and `a` is squarefree. Fourier inversion on `(Z/aZ)^*` gives

\[
e_a(N_0j\overline{de})
=\frac1{\varphi(a)}\sum_{\chi\,({\rm mod}\,a)}
\tau_a(\chi;N_0j)\chi(d)\chi(e),
\tag{6.1}
\]

with the usual Gauss coefficient. Grant the favorable uniform square-root bound `|tau_a|<=a^{1/2+o(1)}`.

In the first live H5 collar inherited from G356 (in particular `10/19<=beta<=13/24` at `alpha=1/2`), `D<a` and `HE<a` by fixed power margin. Group the `j,e` product into one Dirichlet polynomial of length `HE`; its coefficient square norm is `HE N0^{o(1)}` by the divisor bound. Character orthogonality modulo each `a` gives

\[
\sum_\chi |D_a(\chi)|^2\ll aD N_0^{o(1)},
\qquad
\sum_\chi |C_a(\chi)|^2\ll aHE N_0^{o(1)}.
\]

Cauchy only at this theorem-facing character stage, then absolute restoration of the `a` family, yields after the `1/H` Poisson normalization

\[
\boxed{
A^{3/2}M^{1/2}H^{-1/2}N_0^{o(1)}.
}
\tag{6.2}
\]

Since `H=AM/N0`, this simplifies exactly to

\[
\boxed{A N_0^{1/2+o(1)}.}
\tag{6.3}
\]

At `A=N0^{1/2}` it is `N0^{1+o(1)}`: the extra `j` average buys exactly enough square-root energy to reach the theorem scale but provides **no logarithmic or power margin**. Thus plain character/determinant large-sieve separation does not close H5 either. Any spectral/determinant route must exploit extra signed arithmetic across `a,d,e`, not just generic character orthogonality.

This calculation is internal; no external large-sieve theorem is invoked.

## 7. Minimal missing multilinear theorem that would give a real H5 gain

Sections 4–5 identify what Wright loses: the fixed denominator factor `d` is frozen and restored positively. A useful theorem must average `d` jointly (or otherwise gain at least a quarter-power in that direction) **and** avoid the non-natural `D^{1/4}` oscillation-ratio loss.

A clean sufficient interface is the following fixed-target four-linear estimate, for the exact canonical selector and inherited coprimalities:

\[
\boxed{
|\mathcal T_{A,D,E,H}(N_0)|
\ll N_0^{o(1)} A M E^{-1/8},
}
\tag{7.1}
\]

where `T` is (1.2), `H=AM/N0`, `DE=M`, `D<=E`, and the bound is uniform for every fixed even `N0`. This is the first Wright term after both fixed-`d` quarter-power losses have been monetized, but (7.1) is stated directly so it does not assume the other Wright terms magically improve.

Because every oriented canonical split has `E>=M^{1/2}`, (7.1) implies

\[
|\mathcal T|\ll N_0^{\alpha+15\beta/16+o(1)}.
\]

Therefore at `alpha=1/2` it would give a genuine complete balanced-all-small H5 extension for

\[
\boxed{\beta<8/15=0.53333\ldots,}
\tag{7.2}
\]

strictly beyond the current complete BC wall `10/19=0.526315...`.

On the most unbalanced legal canonical split `E~M^{2/3}`, the same interface would permit

\[
\boxed{\beta<6/11=0.54545\ldots.}
\tag{7.3}
\]

These are theorem-interface thresholds, **not proved regions**. A real theorem must handle all coupled selector, gcd, smooth-amplitude and family-count layers before a whole-box claim is possible.

## 8. Exact arithmetic/exponent checks

Dependency-free exact rational arithmetic checked:

- published Wright first-term lower exponent at `(1/2,10/19)` is `61/57`;
- favorable `R`-sensitive stress-test lower exponent is at least `alpha+beta`, hence `39/38` at the BC wall;
- direct missing-theorem scale (7.1) gives exponent `151/152` at `(1/2,10/19)` in the worst oriented balanced split;
- its uniform threshold is exactly `beta=8/15`;
- at the extreme `E=M^(2/3)` its threshold is exactly `beta=6/11`;
- the character-separation barrier has exponent `alpha+1/2=1` when `alpha=1/2`.

These are algebraic checks only, not an asymptotic computation.

## 9. Classification / parent takeaway

- G356 balanced factorability: retained exactly.
- Recombine `d,e` and use Bettin–Chandee: returns Route135, no new gain.
- Wright Theorem 2.1 with one canonical factor fixed: **rigorous method-specific negative certificate**; first term already has exponent at least `alpha+13 beta/12`.
- Favorable restoration of an `R` in Wright's oscillation factor alone: still fails throughout H5, with lower exponent `alpha+beta`.
- Generic character/determinant separation: exact `N0`-scale barrier at `A=sqrt(N0)`; no logarithmic saving.
- A joint `d`-averaged / four-linear theorem of scale (7.1): **open**, but would genuinely cross the complete H5 wall to `beta<8/15` uniformly in the balanced all-small sector.
- Route135 zero mode remains closed.
- DRZ v1 remains unused/forbidden.
- Partial anatomy is not promoted to a whole-box theorem.
- Goldbach conjecture remains **OPEN**.
