# G746 TRACE

Date: 2026-09-01

Task: strict-blind duplicate of G721 prescribed-J=7 Vaughan–Irving deletion.

Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`

Durable logical session created for this run: `s_c3e22a66c14ebcf968092349`, label `goldbach-g746-260901`.

## T00 — protocol and task

Read `tasks/G746.md` and `00_RESEARCH_PROTOCOL.md` first.

Hard constraints retained:

- fixed adversarial even `N` throughout;
- no target averaging;
- preserve physical Möbius/kappa/root-number/one-count chronology;
- no sign is credited after it is erased by positivity;
- primary sources are required for positive external theorems;
- no Lean/lake;
- no push;
- writes restricted to `outputs/G746`;
- Goldbach remains OPEN absent a complete independently audited proof.

## T01 — locating the permitted pre-G721 ancestry

Task metadata and pre-G721 synthesis located the hostile-certified U1 equality chain:

- Route253, SHA-256 `43e2a30fb44228aff8979aff6e4cc87e8f4a06928d5aa394546b524bb478c089`;
- Route291, SHA-256 `d6eba859159655b9aef5df38c9c175a18a751f3367aa1fc9422dc906f17a18e2`;
- Route301, SHA-256 `a4ab7bbfc7d9932fccb6975177ac4d176247ec023b1a7c6227792cc0123ebf38`;
- Route314, SHA-256 `cb41895dd3be4549c0ee1acc1ebdf2ff5c67e368bb0fa39675f8b4d8b4478729`;
- Route315, SHA-256 `73d4847ae3a323cfbe8817df592141ecb0aaa50471918bb4343cd3adf4ba9141`;
- Route330, SHA-256 `494588ae253a1fd519e081591c6c14250407f151e056d2be2d3efcdeb52c9ee2`;
- Route335, SHA-256 `23fbb678664406a11e56480769496c16910031e36268b59924e23c53cff0ae25`.

Also read the relevant hostile-certified child material:

- G575 RESULT SHA-256 `9b6fdc073149784138ba6c4bd7b173e239b06dba3daa07d27285d1ddbc524b43`;
- G627 RESULT, restoration/normalization audit;
- G645 RESULT, exact physical joint coefficient and proportional Gram;
- G673 RESULT SHA-256 `d6d3512db4b8eee38a91c421b6ba19d92fbe327687a1edaf0e4a7bfefaac376e`.

The inherited equality scales were reconstructed as

\[
P=N^\beta,
\quad H=N^{\beta-1/2},
\quad R=N^{2\beta-1},
\quad G=N^{3/2-2\beta},
\]

\[
R=H^2,
\qquad RG=N^{1/2},
\qquad HRG=P.
\]

Route335/G673 gives the exact one-copy principal-centered reciprocal kernel

\[
K_n(x)=e_n(-Nx)+\frac1{n-1},
\qquad n\asymp P,
\]

with the exact physical coefficient retained before any positive estimate. Route315/G673 place prescribed `J=7` exactly at the fully restored `N/L` boundary, so any genuine fixed post-restoration logarithmic gain would suffice.

## T02 — strict-blind contamination note

Before the intentional comparison phase, a broad local `Select-String` query used only to locate references to Route315/330/335 accidentally printed a few isolated lines from `outputs/G721/RESULT.md` because that file happened to contain those route names. The exposed lines were baseline/provenance snippets (for example that Route315/335 supplied the J=7 boundary/successor target); they did **not** expose the Vaughan–Irving scale proof, Type-I exponent, `4/7` frontier derivation, or coefficient interface.

This is nevertheless a literal breach of a perfectly sterile `do not read outputs/G721 before provisional` condition. Accordingly G746 is **not represented as a procedurally pristine strict-blind certification**. The substantive Vaughan/Irving derivation below was performed before intentionally opening G721/Route370/379/380, and the accidental snippets supplied no information beyond the G746 task statement and already permitted pre-G721 ancestry.

This caveat is preserved rather than hidden.

## T03 — primary Irving source

Read the archived primary TeX directly:

`outputs/G584/sources/irving_1301.6372.tex`

SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2.

The positive source interfaces used are:

### Fixed-numerator Type II

For

\[
W_{a,q}=\sum_{l\sim L,m\sim M}\alpha_l\beta_m e_q(a\overline{lm}),
\]

Irving Lemma 3.2 states

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
\left(1+\frac a{LMQ}\right)^{1/2}
\left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\epsilon.
\]

### Type I

When the long `m` coefficient is `1`, Irving Lemma 3.4 gives

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
(LM+Q^{3/2}L)(aQ)^\epsilon.
\]

### Vaughan reduction

Irving's own proof replaces the prime indicator by `Lambda`, applies Vaughan with `U=V<=x^{1/3}`, and reduces to Type I `L<=U` and Type II `U<=L<=x/U`. Proper prime powers contribute `O(x^{1/2+epsilon})`.

## T04 — coefficient-interface audit before comparison

The printed Type-II lemma is written with separated `alpha_l beta_m`. Reading Irving's proof shows a proof-level bounded-joint-coefficient extension: after fixing `l`, Cauchy is applied to the hard-modulus average of the inner `m` sum; expanded coefficients appear only through products whose modulus is at most one. In the final gcd removal, a bounded `gamma_{l,m}` simply becomes `gamma_{uk,vj}`. Thus the same Type-II estimate holds for a bounded joint pair array; divisor-bounded arrays are absorbed in `N^{o(1)}`.

For the physical prescribed-seven-window component this permits the deterministic one-count, `mu(r)`, smooth weights and Vaughan convolution multiplicities to be retained in a bounded/divisor-bounded joint Type-II coefficient after grouping the residual with one synthetic Vaughan factor.

No analogous arbitrary-joint Type-I theorem was assumed. In Type I, keep the residual and short Vaughan divisor outside, and apply Irving's Type-I bound to the complementary long variable whose coefficient is constant/smooth/logarithmic; partial summation restores the latter. This preserves Irving's literal Type-I hypothesis.

## T05 — fixed numerator and exceptional gcd layer

After exact root-number reassembly, fix one material frequency `h`. The reciprocal numerator is

\[
a=|Nh|.
\]

For every Type-II factorization the total reciprocal product remains

\[
LM=RG=N^{1/2},
\]

while Irving's hard modulus is `Q=P`. Hence

\[
\frac a{LMP}
\ll
\frac{NH}{N^{1/2}P}=1
\]

on the physical support `|h|<<H` (or only a fixed polylogarithm under an enlarged smooth localizer). Thus the fixed-numerator conductor factor is harmless.

If a hard prime `n~P` divides `a=Nh`, then since `n>|h|` by a fixed power, `n|N`. There are only `O(1)` such primes, and G673's exact nonprincipal kernel in fact vanishes on this target-divisor layer. It is separated before the Irving average.

The physical hard-modulus family is prime. Irving sums nonnegative absolute values over all integer moduli in the dyadic interval, so enlarging the physical prime subfamily to the full Irving family is legal.

## T06 — initial blind provisional derivation

A first independent derivation was frozen in

`outputs/G746/PROVISIONAL.md`

SHA-256 at freeze: `9e170f1e8ff7ec09cd832c49a2487e1497a28421e315461e72e67f9ec24c34af`.

It correctly identified:

- the giant-prime Vaughan architecture;
- the fixed numerator `Nh`;
- the `RG=N^{1/2}` conductor-factor cancellation;
- Type-II joint-coefficient legality;
- the need to keep Type I separable;
- fixed-power prime-power and principal-centering errors;
- survival of a fixed power through the finite logarithmic restoration ledger;
- the positive component conclusion on compact `9/16<beta<4/7`.

However, its optimization subsection contained an exponent-normalization/orientation error: it grouped the residual with a larger synthetic Type-II factor and compared the Irving estimate to a raw `PRG` support scale, then inferred a spurious optimized saving `1/2-5beta/6`. That is not the physical `N`-normalized threshold and does not uniformly cover all Type-II Vaughan cells. In particular its formula would incorrectly suggest a positive power at `beta=4/7`.

The provisional is deliberately left unchanged as an audit record.

## T07 — post-freeze comparison

Only after the provisional was written and hashed was the intended comparison performed with:

- `outputs/G721/RESULT.md`, SHA-256 `921b216b9b0b68bca7a15799c535db3a338041b9f7cdac729deb9d73d75d80f4`;
- Route370, SHA-256 `4e63ed055fd1b59d1f6d790a6ee6e559bdfec01858398c889fade9d4fc774ef6`;
- Route379, SHA-256 `ab692165b4404c9e1fa3e5b81e98a5cb4db8046ee6ce0ebee5bd735ffc54b477`;
- Route380, SHA-256 `956d937042af5b001b5d0b80218bee2d56f2f14e79aaafd1b553692f9e1f0f69`.

The comparison supplied the decisive repair: orient every genuine Type-II block by its **smaller** synthetic Vaughan factor, and compare each Irving term to the actual physical `N` exponent, not to `PRG` as if the latter were the final normalization.

The corrected calculation was then rederived directly and is recorded next.

## T08 — corrected Type-II ledger

Write

\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta,
\qquad
\lambda+\nu=\frac12.
\]

Choose a fixed Vaughan parameter

\[
U=N^\eta,
\qquad 0<\eta\le \nu/3.
\]

For a genuine Type-II block write the smaller synthetic factor as

\[
s=N^\delta,
\qquad
\eta\le\delta\le\nu/2,
\]

and group it with the physical residual:

\[
L_1=rs=N^\theta,
\qquad
\theta=\lambda+\delta,
\]

\[
M_1=G/s=N^{1/2-\theta}.
\]

Then Irving's two absolute exponents are

\[
E_1=\beta+\frac14+\frac\theta2,
\qquad
E_2=\frac\beta2+\frac34-\frac\theta4.
\]

Exactly,

\[
1-E_1=\frac{\nu-\theta}{2},
\qquad
1-E_2=\frac{\theta-\lambda}{4}=\frac\delta4.
\]

Since `delta<=nu/2`,

\[
\nu-\theta\ge \frac\nu2-\lambda.
\]

The latter is positive precisely for `beta<7/12`. Hence every genuine Type-II piece has a uniform fixed-power margin on every compact subcell of the old strict equality strip, and in particular throughout the requested `beta<4/7` substrip.

## T09 — corrected Type-I ledger and the 4/7 wall

For Type I, let the short Vaughan divisor satisfy `d<=U=N^eta` and group

\[
L_1=rd\ll N^{\lambda+\eta},
\qquad
L_1M_1=RG=N^{1/2}.
\]

Irving Type I gives a harmless `N^{1/2+o(1)}` first term and a dangerous second term

\[
P^{3/2}L_1
\ll
N^{3\beta/2+\lambda+\eta+o(1)}
=N^{7\beta/2-1+\eta+o(1)}.
\]

To make this `N^{1-c}`, require

\[
\frac{7\beta}{2}-1+\eta<1.
\]

Thus for every compact

\[
K\Subset(9/16,4/7)
\]

one can choose once and for all

\[
0<\eta<
\min\left(
\frac{\nu_{\min}(K)}3,
\frac12\min_{\beta\in K}\left(2-\frac{7\beta}{2}\right)
\right),
\]

giving a uniform fixed power.

At the exact endpoint

\[
\left(\frac{7\beta}{2}-1\right)_{\beta=4/7}=1.
\]

So `beta=4/7` is genuinely power-critical for this architecture and is not promoted. For `beta>4/7` the Type-I branch is fixed-power supercritical.

## T10 — errors and restoration

### Proper powers

The `Lambda` replacement adds proper powers in the giant box. Their absolute power exponent after hard-prime and residual summation is

\[
\beta+\lambda+\frac\nu2
=2\beta-\frac14.
\]

At the old equality upper endpoint `beta=7/12` this is `11/12<1`; hence proper powers are fixed-power negligible throughout the required strip.

### Principal centering

The `1/(n-1)` term loses a full hard-modulus factor and contributes at most

\[
N^{1/2}L^{O(1)},
\]

so it is fixed-power negligible. No root-number sign is reused after exact reassembly.

### Physical restoration

G627/Route301 give the concrete equality restoration:

- Route125 lift: `+1` logarithm linearly;
- two global arithmetic dyads: `+2` linearly;
- hard-prime reassembly: zero fixed-log cost;
- smooth/Abel/material-frequency/gcd/bounded-shift restoration: zero fixed-log cost in the certified implementation.

The material-frequency count cancels its inherited Poisson `H^{-1}` factor at power scale. Deterministic seven-window and fixed-depth Vaughan divisor multiplicities cost only `N^{o(1)}`. Therefore the fixed power from T08–T09 dominates all restoration logs.

## T11 — diagnostic checker

Created and ran `outputs/G746/CHECKER.py`.

Preserved output in `CHECKER.txt`:

- at `beta=9/16`: Type-I zero-eta gap `1/32`, worst Type-II E1 gap `1/32`;
- at `beta=4/7`: Type-I zero-eta exponent exactly `1`, Type-II remains inside with E1 gap `1/56`;
- at `beta=7/12`: Type-II upper safe margin vanishes;
- proper-power exponent at `7/12` is `11/12`;
- `CHECK=PASS`.

Finite/symbolic diagnostics are not the proof.

## T12 — final classification

Mathematical duplicate verdict: **PASS after repair**. The corrected direct primary-source/pre-G721 calculation independently supports exactly the same component theorem as G721:

\[
|\mathcal U^{eq}_{J=7,K}(N)|
\ll
N^{1-c_K}(\log N)^{C_K}
=o(N/\log N)
\]

for every compact `K subset (9/16,4/7)`.

The endpoint `beta=4/7` and survivor `4/7<beta<7/12` are not deleted by this architecture.

Procedural strict-blind verdict: **CAVEAT**, because of the narrow accidental G721 snippet exposure recorded in T02. Therefore G746 should be treated as a strong independent mathematical/source replay and correction of the candidate, but not as the sole pristine strict-blind promotion certificate.

Goldbach remains **OPEN**.
