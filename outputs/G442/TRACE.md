# G442 TRACE — direct attack beyond the residual-free U1 beta=9/16 Irving/Vaughan barrier

Date: 2026-08-30
Durable child: `goldbach-g442-260830`
Logical session: `s_ee669f84a2557508b50e0616`
Active run during finalization: `r_b8a66cd4bbf42e1f496ecfa4`

## 0. Scope and discipline

Task packet: `tasks/G442.md`.

Target atom:

\[
r=1,\qquad \tau=\beta,\qquad Q=N^{1/2},\qquad P=N^\beta,
\qquad \frac9{16}<\beta<\frac7{12}.
\]

Only `outputs/G442/**` was written. No Lean/lake and no push were used.

The hostile-certified parent assumptions were Route175 and Route186. G436 was read because the G442 packet explicitly identifies its standard Irving/Vaughan endpoint as the obstruction; G442 did not assume any extra unpublished conclusion from G436 beyond independently rechecking the displayed source formulas needed here.

## 1. Sources actually inspected

Primary/source-level inputs:

- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2. Local PDF: `outputs/G423/sources/irving2013.pdf`, SHA-256 `e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.
- S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*. Local source: `outputs/G55/bettin_chandee_primary.tex`, SHA-256 `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.
- J. Bourgain and M. Z. Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, local PDF `outputs/G419/sources/bourgain_garaev_1211.4184.pdf`, SHA-256 `937f881bd7de4bd5937618543a3516ea876232a1ea87e44f89e16d5fe711474d`.
- J. Bourgain and M. Z. Garaev, *Kloosterman sums in residue rings*, local PDF `outputs/G419/sources/bourgain_garaev_1309.1124.pdf`, SHA-256 `3746adb39e0a64bdbab19f49596e9623ba943ca505211b95224ed0ca04d8d785`.
- É. Fouvry, E. Kowalski, Ph. Michel, *Algebraic trace functions over the primes*, arXiv:1211.6043, fetched into `outputs/G442/sources/fouvry_kowalski_michel_1211.6043.pdf`, SHA-256 `dab887e22fb0dc6ef1df2ffa10dca3cd68907f94435381d82aee32c1a5d1bbc5`.
- M. A. Korolev and I. E. Shparlinski, Möbius/trace-function paper arXiv:1804.01337, fetched into `outputs/G442/sources/korolev_shparlinski_1804.01337.pdf`, SHA-256 `00ffdae19f3ad7063aa4a833bbea78befecd4f8dee358e3d456ef05ff36364ac`.
- M. A. Korolev, *On Kloosterman sums with multiplicative coefficients*, local TeX `outputs/G355/sources/korolev_1610.09171.tex`, SHA-256 `7fec569881822e0efc731e2875301e2553e3bf1d7e426c04beb841d78f17a9e5`.
- V. Blomer and A. Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters* (2026 project copy), `literature/blomer_pascadi_2607.24311/main.tex`, SHA-256 `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.
- Current arXiv metadata for A. Dong, N. Robles, D. Zeindler, arXiv:2601.00292v2, preserved as `outputs/G442/sources/dong_robles_zeindler_2601.00292_metadata.xml`, SHA-256 `afede88e80ed12b3d8bdea23a1cc675835bea6f580ee0f67073e1ff0db3c6a4a`. The v2 author comment states that a missed factor changes `L^5` to `L^7` and that the corrected argument no longer gives the claimed improved bound.

Project normalization/cross-check inputs:

- `outputs/G417/RESULT.md`, SHA-256 `02b315ff043973d21e832d1dd621233e639c2724568e0746c20f62c6e996e195`.
- `outputs/G436/RESULT.md`, SHA-256 `f401eaf330db4bdbf32fd2b52b934515ea53a4b425801b35dcde7c3094c63ca1`.
- hostile-certified Route175 synthesis, SHA-256 `e4ed9acf6b2355444889157f7f4c0232aa3b16080db046014926afd7b5c58303`.
- hostile-certified Route186 synthesis, SHA-256 `fc7759ff4ad554015767c9e1935ba45cfe65ba6809d0b3c456152c7478df526a`.

## 2. Exact inherited residual-free normalization

At the squarefree Route125 lifted root the coefficient before selecting `u=pr` has the exact signed form

\[
-\sum_{qb+uf=N}\mu(q)\kappa(u)\,A(q,b,u,f),
\qquad \kappa=\mu*\mu.
\]

For the residual-free atom `r=1`, `u=p` is prime and the outer modulus variable therefore genuinely retains a Möbius factor `mu(q)` before any max/absolute-value majorization.

Poisson in the smooth solution variable gives, for each nonzero material frequency `j`,

\[
\frac1q\widehat\Phi_{q,p}(j/q)e_q(Nj\bar p).
\]

On the central/macroscopic share,

\[
H\asymp \frac P Q=N^{\beta-1/2},
\]

and the Poisson prefactor is `H^{-1}` at fixed-power scale. This is the normalization used below. No average over the fixed Goldbach target `N` is introduced.

## 3. Recheck of the standard Irving/Vaughan barrier

Irving Lemma 3.1 states, for `L,M<=Q`, integer `k>=1`, and arbitrary bounded coefficients,

\[
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll_{k,\varepsilon}
Q\left(
Q^{1/(2k)}L^{1-1/(2k)}M^{1/2}
+L^{1-1/(2k)}M
\right)Q^\varepsilon.
\]

Irving Section 4 uses Vaughan with `U=V<=x^{1/3}`. After reclassifying the middle Type-I blocks, the theorem-facing ranges reduce to

\[
L\le U\quad\text{(Type I)},
\qquad
U\le L\le x/U\quad\text{(Type II)}.
\]

With the best endpoint `U=x^{1/3}`, Type II necessarily reaches

\[
L=P^{2/3},\qquad M=P^{1/3}.
\]

For `k=2`, this produces

\[
Q^{5/4}P^{2/3}+QP^{7/8}.
\]

Together with Irving Lemma 3.4 for Type I, the standard reopened bound is

\[
Q^\varepsilon\left(
Q^{5/4}P^{2/3}+QP^{7/8}+Q^{3/2}P^{1/3}+P+QP^{1/2}
\right).
\]

Since `N=Q^2`, the first term has `N`-exponent

\[
E_0(\beta)=\frac58+\frac{2\beta}{3}.
\]

Thus its exact excess above the target for `beta>9/16` is

\[
\Delta_N(\beta)=E_0(\beta)-1
=\frac{16\beta-9}{24},
\]

or, expressed as a required prime-side gain,

\[
\boxed{
\Delta_P(\beta)
=\frac{\Delta_N(\beta)}{\beta}
=\frac23-\frac{3}{8\beta}.
}
\]

This grows from `0` at `beta=9/16` to

\[
\Delta_N(7/12)=\frac1{72},
\qquad
\Delta_P(7/12)=\frac1{42}.
\]

The general-`k` calculation at the forced `2/3 x 1/3` endpoint reproduces the sharp no-go: at `P=Q^sigma`, `sigma=2 beta`, the two source exponents are

\[
A_k=1+\frac1{2k}+\sigma\left(\frac56-\frac1{3k}\right),
\qquad
B_k=1+\sigma\left(1-\frac1{3k}\right).
\]

At `sigma=9/8`, `A_2=2` and `B_3=2`; no integer `k` gives both `<2` for `sigma>9/8`.

## 4. New G442 structural calculation: the number 1/3 is the real decomposition obstruction

This is the most useful new calculation in G442.

Suppose, hypothetically, that a legal prime decomposition could be arranged so that

- every genuine Type-I rough/short coefficient factor is at most `P^theta`, and
- every Type-II block can be oriented as
  \[
  L=P^{1-\theta},\qquad M=P^\theta,
  \qquad \frac13<\theta\le\frac12,
  \]
  at its worst imbalance.

Using Irving Lemma 3.1 with `k=2`, the two Type-II terms become

\[
Q^{5/4}P^{3/4-\theta/4},
\qquad
QP^{3/4+\theta/4}.
\]

Irving Lemma 3.4 makes the Type-I binding term

\[
Q^{3/2}P^\theta.
\]

Writing `P=Q^sigma`, `sigma=2 beta`, the three strict target conditions are

\[
\theta>3-\frac3\sigma
=3-\frac{3}{2\beta},
\]

\[
\theta<\frac1{2\sigma}
=\frac1{4\beta},
\]

and

\[
\theta<\frac4\sigma-3
=\frac2\beta-3.
\]

Throughout `9/16<beta<7/12`, the Type-I upper bound `1/(4 beta)` is the tighter upper condition. Therefore the exact feasible balance window is

\[
\boxed{
3-\frac{3}{2\beta}<\theta<\frac1{4\beta}.
}
\]

Its width is

\[
\boxed{
\frac{7-12\beta}{4\beta}>0
\quad\Longleftrightarrow\quad
\beta<\frac7{12}.
}
\]

At the old boundary `beta=9/16`, the window begins at `theta=1/3`; at the hostile top it collapses to the single point

\[
\theta=\frac37.
\]

Thus current Irving bilinear estimates themselves are numerically strong enough to cover **every strict beta<7/12** if the prime-support decomposition can move the worst binary split beyond `1/3` without creating an uncontrolled third variable.

A convenient interior choice is

\[
\theta_*(\beta)
=\frac12\left(3-\frac{3}{2\beta}+\frac1{4\beta}\right)
=\frac32-\frac{5}{8\beta}.
\]

At this choice the `N`-exponents are

\[
E_I=\frac34+\beta\theta_*,
\]

\[
E_{II,1}=\frac58+\beta\left(\frac34-\frac{\theta_*}{4}\right),
\]

\[
E_{II,2}=\frac12+\beta\left(\frac34+\frac{\theta_*}{4}\right),
\]

with exact margins

\[
1-E_I=\frac{7-12\beta}{8},
\quad
1-E_{II,1}=\frac{7-12\beta}{32},
\quad
1-E_{II,2}=\frac{3(7-12\beta)}{32}.
\]

So a legal decomposition with this balance would give a fixed saving

\[
\boxed{N^{-(7-12\beta)/32+o(1)}}
\]

for every strict target beta.

`outputs/G442/checker.py` verifies these identities exactly with rational arithmetic and scans 499 strict rational cells. `checker.out` ends in `PASS`.

### Why ordinary Vaughan/Heath--Brown does not automatically realize this window

Irving's Vaughan reduction uses `U<=P^{1/3}` precisely so that the intermediate Type-I range up to `U^2` can be reclassified as Type II (`U^2<=P/U`). Taking `U>P^{1/3}` leaves a Type-I rough-coefficient sector

\[
P/U<L\le U^2
\]

which is not covered by the same Type-II reclassification; Lemma 3.4 then pays `Q^{3/2}L`, worse than the desired `Q^{3/2}P^theta` ledger.

Unequal Vaughan parameters do not cure the minimax issue: increasing the lower Type-II cutoff forces a larger product of the small parameters and hence a larger Type-I rough coefficient range. The balanced choice is already the favorable binary minimax.

A Heath--Brown identity introduces more factors, but the configuration with three medium factors of size about `P^{1/3}` is exactly the obstruction. Any binary grouping of such a Type-III block recreates

\[
P^{2/3}\times P^{1/3}.
\]

Therefore a genuinely new attachment must either:

1. control this Type-III block without first grouping it into the old binary endpoint, or
2. provide a different identity/partition whose rough Type-I coefficient and smaller Type-II factor simultaneously fall in the G442 theta window.

No checked published decomposition supplied that property with the Route125 varying-modulus coefficient geometry intact.

## 5. Irving Lemmas 3.2/3.3 do not open the strip

Irving Lemma 3.2, for a fixed literal numerator, gives

\[
\sum_{q\sim Q}|W_{a,q}|
\ll
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\varepsilon.
\]

At the unavoidable standard endpoint `L=P^{2/3}`, `M=P^{1/3}`, its terms are

\[
QP^{5/6},
\qquad
Q^{1/2}P^{4/3}.
\]

The second is `<Q^2` exactly when

\[
P<Q^{9/8}.
\]

So fixed-numerator reciprocity does not cross the old boundary.

Lemma 3.3 is a pointwise Type-I estimate and Lemma 3.4 is its modulus-average consequence. They are already responsible for the upper condition `theta<1/(4 beta)` in the structural calculation above; they supply no hidden improvement at the Type-II obstruction.

## 6. Bettin--Chandee / direct reciprocity checks

Linearizing the modulus absolute values by coefficients `c_q` and applying additive reciprocity gives schematically

\[
\sum_{p\sim P}\alpha_p
\sum_{q\sim Q}c_q
 e_p(-a\bar q)e(a/(pq)).
\]

Bettin--Chandee permits arbitrary coefficient arrays and a smooth perturbation, so this is an optimistic theorem-facing model even before worrying about the exact Route125 tensorization.

With `M=Q`, `N=P`, `A=1`, its two terms after coefficient norms have power shape

\[
P^{11/10}Q^{17/20},
\qquad
PQ^{7/8}.
\]

The second becomes critical at `P=Q^{9/8}`, while the first is already worse in the present unbalanced region. Thus direct bilinear reciprocity gives no extension.

One can also optimistically keep the material frequency `h` as Bettin--Chandee's third variable, with

\[
H=P/Q,
\qquad AMN=HPQ=P^2,
\]

and then restore the Poisson factor `H^{-1}`. The resulting model terms are

\[
QP^{19/20},
\qquad
PQ^{7/8}.
\]

Again there is no post-`9/16` gain; in fact the first term is already too large. Hence using the native frequency as a third BC variable does not supply the missing `P^{-1/42}`.

## 7. Bourgain--Garaev reciprocal energy: why the binding diagonal survives

Irving Lemma 3.1 is powered by the averaged reciprocal congruence count

\[
\sum_{q\sim Q}J_M^{(k)}(q)
\ll (QM^k+M^{2k})M^\varepsilon.
\]

The term `QM^k` is not a weak off-diagonal estimate: it contains the exact rational diagonal

\[
\frac1{m_1}+\cdots+\frac1{m_k}
=
\frac1{m_{k+1}}+\cdots+\frac1{m_{2k}},
\]

which holds modulo every `q`; permutation diagonals alone already have order `M^k`.

At `k=2`, this `QM^k` piece is precisely the source of the binding

\[
Q^{5/4}P^{2/3}
\]

term after Hölder. Bourgain--Garaev reciprocal-set estimates can strongly improve non-diagonal congruence counts in many fixed-modulus geometries, but they do not delete this exact rational diagonal. Once the standard absolute-value/Hölder expansion has been taken, its coefficient contribution is positive/diagonal.

Therefore merely replacing Irving's off-diagonal reciprocal-energy estimate by a stronger reciprocal-set theorem cannot move the frontier. A successful energy attachment must be coefficient-sensitive **before** this diagonalization, or must use a genuinely multilinear/dispersion architecture in which the diagonal is not paid absolutely.

## 8. The exact Möbius sign in q: a genuine alternative route, but current theorems are quantitatively too weak

Because the residual-free Route125 atom retains `mu(q)`, reciprocity gives, for fixed prime `p` and frequency `j`,

\[
\sum_{q\sim Q}\mu(q)\,W_{p,j}(q)
 e_p(-Nj\bar q)e(Nj/(pq)).
\]

Except for at most one `p|N`, `Nj` is a unit modulo `p` (`j<P`), and `q\mapsto e_p(-Nj/q)` is a bounded-conductor rational trace function. The real factor `e(Nj/(pq))` has bounded dyadic conductor for material `j<=H`, so in an optimistic separated/smooth model it is harmless. The exact Route125 Fourier weight has additional `p,q,j` dependence; no claim below relies on pretending this is easier than it is.

### Korolev--Shparlinski 2018

Their Theorem 2.1 applies to nonexceptional bounded-conductor trace functions for lengths `X>=p^{1/2+epsilon}`, but only gives

\[
\ll X\frac{\log\log p}{\log p}.
\]

Our `Q=P^rho` has

\[
\rho=\frac1{2\beta}\in\left(\frac67,\frac89\right),
\]

so the range is legal, but a logarithmic saving cannot repair a polynomial deficit.

### Fouvry--Kowalski--Michel Theorem 1.7

For a smooth Möbius-twisted trace sum their explicit estimate is

\[
\sum_n\mu(n)K(n)V(n/X)
\ll X(1+p/X)^{1/6}p^{-\eta},
\qquad \eta<\frac1{24},
\]

up to fixed Sobolev/conductor constants.

At `X=Q=P^rho<P`, the best possible prime-modulus saving relative to the trivial length `Q` is therefore

\[
\boxed{
\delta_{\rm FKM}^{\max}(\beta)
=\frac\rho6-\frac18
=\frac1{12\beta}-\frac18.
}
\]

It decreases from

\[
\delta_{\rm FKM}^{\max}(9/16)=\frac5{216}
\]

to

\[
\delta_{\rm FKM}^{\max}(7/12)=\frac1{56}.
\]

If one then sums the prime modulus `p` trivially, the signed reciprocity route needs a saving

\[
PQ\,P^{-\delta}<Q^2
\quad\Longleftrightarrow\quad
\boxed{\delta>1-\rho=1-\frac1{2\beta}}.
\]

At the hostile top this is `delta>1/7`, versus FKM's maximum `1/56`. In fact `delta_FKM^max < 1-rho` throughout the entire G442 target strip (verified exactly by `checker.py`). Thus FKM alone proves no nonempty post-`9/16` strip in this signed orientation.

### Korolev arXiv:1610.09171, Theorem 5

For prime modulus `p` and `x>=p^{1/2+epsilon}` it gives

\[
\sum_{n\le x}\mu(n)e_p(a n^{-1}+bn)
\ll_\varepsilon x p^{-c\varepsilon^4}
\]

for some absolute `c>0`.

This is structurally very close to the reciprocal `mu(q)` inner sum and is a genuine theorem-level power saving. However the published theorem exposes only an unspecified absolute `c`; it does not certify a fixed exponent as large as the direct G442 requirement `1-rho` (up to `1/7`), nor the weaker `1/42` Irving-improvement target in a hybrid. Its proof explicitly notes that the underlying Bourgain result did not give the precise decreasing factor and refers to Baker's separate quantitative calculation for a related case. Consequently this source is recorded as a genuine near-miss, not as a promoted closure theorem.

## 9. 2025--26 complete-Kloosterman inputs

Blomer--Pascadi 2026 proves strong fixed-modulus bilinear forms with complete Kloosterman sums for arbitrary interval coefficient sequences; in the square-root critical regime the advertised saving is `c^{-1/32}`. The general theorem is nevertheless a **fixed modulus `c`** theorem whose physical coefficient arrays live on integer intervals.

Direct completion of the G442 incomplete reciprocal-prime sum modulo each varying `q` changes the geometry:

- the short/prime physical support is sent through inversion/completion;
- the resulting dual coefficient array depends on the particular modulus `q`;
- the dual support is full or essentially full at the theorem-facing scale;
- summing the complete-sum estimate independently over every `q~Q` loses the varying-modulus advantage that makes Irving useful.

Equivalently, after reciprocity/completion one encounters inverse images such as `\bar l (mod q)`, not a single modulus-independent integer interval coefficient sequence to which the fixed-modulus theorem can be applied uniformly across the `q` family.

Therefore the recent complete-Kloosterman theorems are not a legal drop-in replacement for the G442 varying-composite-modulus incomplete prime average. This is a coefficient-interface obstruction, not a claim that spectral technology can never solve the problem.

The arXiv v2 metadata for Dong--Robles--Zeindler 2601.00292 was also checked because its title claims improved Kloosterman-fraction bounds. The current v2 author comment records a missed `L^2` factor and explicitly says the corrected argument no longer leads to the claimed improved bound. It is therefore not used as positive input.

## 10. Best explicit theorem targets after G442

No nonempty interval `9/16<beta<7/12` is proved by the checked inputs.

The weakest/cleanest remaining interfaces found are:

### Target A — structural balance / Type III theorem (preferred)

Produce a legal prime decomposition whose worst Type-I coefficient length and Type-II smaller-factor cutoff can be placed at some

\[
3-\frac{3}{2\beta}<\theta<\frac1{4\beta}.
\]

Then **existing Irving Lemmas 3.1 and 3.4 already close that fixed beta**. Using the midpoint `theta_*` gives a certified conditional margin `N^{-(7-12 beta)/32+o(1)}`.

At the hostile top the required balance tends to

\[
P^{4/7}\times P^{3/7},
\]

so the standard `P^{2/3} x P^{1/3}` binary grouping must be replaced by a genuine Type-III or equivalent decomposition mechanism.

### Target B — direct improvement of the Irving binding term

At the existing binary endpoint it is enough to replace

\[
Q^{5/4}P^{2/3}
\]

by

\[
Q^{5/4}P^{2/3-\gamma}
\]

with

\[
\boxed{
\gamma>\frac23-\frac{3}{8\beta}.
}
\]

Uniformly up to the hostile top, `gamma>1/42+epsilon` suffices.

Because this term comes from the exact `QM^k` rational diagonal in Irving's Hölder/energy proof, a successful theorem cannot arise merely by improving the non-diagonal reciprocal-energy count after the same absolute-value expansion.

### Target C — signed Möbius reciprocity average

A direct theorem of the form

\[
\sum_{p\sim P\atop p\,\mathrm{prime}}
\left|
\sum_{q\sim Q}\mu(q)W_{p,j}(q)e_p(-K_j\bar q)
\right|
\ll PQ\,P^{-\delta}
\]

would close after frequency restoration if

\[
\delta>1-\frac1{2\beta}.
\]

This asks for `P^{-1/7-epsilon}` at the hostile top, substantially stronger than Target B; current FKM gives only `P^{-1/56+o(1)}` there.

## 11. Classification

- Standard Irving Lemma 3.1 + Vaughan at `1/3`: **sharp no-go beyond beta=9/16**.
- Irving Lemma 3.2 fixed numerator: **same beta=9/16 barrier at the bad endpoint**.
- Irving Lemmas 3.3/3.4: **Type-I side; no hidden crossing**.
- Bettin--Chandee direct reciprocity / material-frequency trilinearization: **negative in exponent ledger**.
- Bourgain--Garaev reciprocal energy after standard Hölder: **exact rational diagonal survives; cannot improve binding term by off-diagonal energy alone**.
- Exact `mu(q)` preservation: **real structural opportunity**, but checked Möbius-trace theorems are quantitatively insufficient or expose no certifiable large enough exponent.
- 2025--26 complete-Kloosterman theorems: **no legal varying-modulus coefficient attachment found**.
- Alternative decomposition: **numerically sufficient if it reaches the explicit theta window; current checked Vaughan/HB interfaces leave a Type-III obstruction**.
- G442 target strip proved: **NO**.
- Goldbach conjecture: **OPEN**.
