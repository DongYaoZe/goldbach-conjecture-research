# G540 TRACE

Date: 2026-08-31
Durable child: `goldbach-g540-260831`
Logical session: `s_d9d68c302db5687cae8ff2d5`
Active run at freeze preparation: `r_c86f15fa84932231af1e9905`

## Protocol / scope

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G540.md` before substantive work.
- Goal: attack the exact Route214/G501 + Route226 balanced transformed I30 packet at `Q~P`, `L~M~P^(1/2)` and improve the aggregate `P^(15/8)` exponent by a fixed power if possible; otherwise isolate the first surviving obstruction.
- Only `outputs/G540` was writable by this child.
- Fixed adversarial target throughout.
- Preserved signed Mobius/kappa structure, physical-family counts, zero/principal pieces, strict positive margins, and component-vs-whole distinctions.
- No Lean/lake. No push.

## Exact theorem-facing packet reconstructed

After the already-certified Route214/G501 reciprocity/Fourier/Vaughan reductions and after fixing all short packet parameters, the difficult balanced Type-II contribution is reduced, up to `P^{o(1)}`, to

\[
T(P):=\sum_{C\in\mathcal C(P)} |W_C|,
\qquad
W_C=\sum_{l\asymp P^{1/2}}\sum_{m\asymp P^{1/2}}
\alpha_l\beta_m\,e_C(A\overline{lm}),
\]

where `|alpha_l|,|beta_m|<=P^{o(1)}`, the numerator `A` is fixed within the packet, and the physical sparse modulus family has cardinality `P^{1+o(1)}`. Enlarging the physical family to the full dyadic integer family remains legal only after the Route214/G501 modulus scalar/twist removals.

Irving Lemma 3.2 at `Q~P`, `L~M~P^(1/2)` gives

\[
T(P)\ll P^{15/8+o(1)}.
\]

This is the exponent to beat.

## First exact cross-modulus obstruction

Taking Cauchy only in the modulus variable gives

\[
T(P)^2\le P^{1+o(1)}\sum_{C\asymp P}|W_C|^2.
\]

Therefore a genuine improvement

\[
T(P)\ll P^{15/8-\kappa}
\]

requires, for some fixed `delta>0`,

\[
\boxed{
\sum_{C\asymp P}|W_C|^2\ll P^{11/4-\delta}.
}
\]

The natural second-moment scale is `P^3`, so this asks for at least `P^{1/4+delta}` cancellation.

Opening the square gives the exact off-diagonal phase

\[
e_C\!\left(A\left(\overline{n_1}-\overline{n_2}\right)\right)
=
e_C\!\left(A(n_2-n_1)\overline{n_1n_2}\right),
\qquad n_i=l_im_i\asymp P.
\]

The diagonal `n_1=n_2` contributes only `P^{2+o(1)}` to the second moment, so the `15/8` wall is not a diagonal obstruction. It is an off-diagonal **cross-modulus reciprocal correlation** obstruction.

## Source trail and hostile tests

### Route214 / G501 / Route226 / G521

Read and independently reconstructed:

- `synthesis/PARENT_ROUTE_214_candidate_I30_joint_fourier_extension.md`
- `outputs/G501/RESULT.md`, `TRACE.md`
- `synthesis/PARENT_ROUTE_226_H4_I30_wave19_frontier.md`
- `outputs/G521/RESULT.md`, `TRACE.md`
- supporting exact normalization from Route196, G455, G481.

Confirmed the `15/8` balanced exponent and that `P^{15/8-kappa}` would move the Route226 alpha wall from `8/15` to `8/(15-8kappa)`.

### Compression + duality to ordinary Kloosterman fractions

Compress `n=lm` into a divisor-bounded coefficient `gamma_n`, with

\[
\|\gamma\|_2=P^{1/2+o(1)}.
\]

Dualizing the modulus-level `l^1` norm and applying reciprocity produces a balanced two-variable Kloosterman-fraction form with both length scales `P` and both `l^2` norms `P^{1/2+o(1)}`.

- Bettin--Chandee gives aggregate exponent `39/20 = 1.95`.
- Shen Part II combined DFI/BC lemma gives aggregate exponent `47/24 \approx 1.95833`.

Both are worse than `15/8 = 1.875`. Thus compressing away the `l*m` product structure destroys precisely the structure needed for a gain.

### Baker prime-variable average

Baker's averaged prime-variable Kloosterman theorem at the direct `Q=x=P` scale gives

\[
P^{23/12+o(1)},
\]

which is worse than `15/8` by exactly `1/24`.

If one first opens the modulus second moment, reciprocity produces modulus about `P^2` and prime interval about `P`; Baker then gives a second moment at the natural `P^3` scale and restores to `P^2`, with no gain.

### Shen 2026 Part I arithmetic exponent pairs

Primary source downloaded and read from arXiv source `2607.07710`.
The short incomplete-Kloosterman theorem requires the modulus to be squarefree and all prime factors at most `q^eta` for sufficiently small `eta`.

The off-diagonal reciprocal modulus after opening the second moment is `n_1n_2~P^2`, with `n_i=l_im_i` and factors of size about `P^(1/2)`; the required smooth-factor hypothesis is therefore not satisfied for arbitrarily small `eta`.

Even **granting the hypothesis illegally** and using the optimistic first nontrivial arithmetic exponent pair `(kappa,lambda)=(1/6,2/3)`, an interval of length `P` modulo `P^2` gives exponent `P^(5/6)` per off-diagonal pair sum. Summing `P^2` pairs yields second moment `P^(17/6)`, hence restored first moment

\[
P^{23/12},
\]

again worse than `15/8` by `1/24`.

Higher arithmetic-exponent-pair moments were explicitly optimized; they move the restored exponent toward `2` rather than below `15/8`.

### Multiplicative-character large sieve

Expanding reciprocal additive phases into multiplicative characters and using the generic character large sieve produces second moment `P^{3+o(1)}`. After Cauchy this is `P^{2+o(1)}`. No `P^{1/4}` second-moment saving occurs.

### Kuznetsov / spectral large sieve

Audited Assing--Blomer--Li, `Uniform Titchmarsh divisor problems`, including the stated Kloosterman-sum multilinear theorem and the spectral-large-sieve/Kuznetsov machinery.

Mapping the opened G540 second moment to their theorem forces the geometric scales roughly

- modulus variable `c~P`,
- reciprocal denominator/product variable `r~P^2`,
- remaining coefficient variable `n~P`,

with a large fixed numerator inherited from the packet. Substitution into their displayed `K(a,C,D,N,R,S)` ledger is not below the natural `P^3` G540 second-moment scale. Their theorem is powerful for the Titchmarsh dispersion geometry but does not supply the required `P^(1/4+delta)` saving in this balanced reciprocal geometry.

### Complete-Kloosterman bilinear estimates

Read current Blomer--Pascadi `main.tex` (`arXiv:2607.24311` source in the project literature), including the balanced theorem and general unbalanced theorem.

At the critical square-root length their complete-Kloosterman theorem saves `c^{-1/32}` at fixed modulus. Even if one could attach it without interface loss and restore the `P` physical moduli trivially, the first-moment exponent would be

\[
2-1/32=63/32>15/8.
\]

The strongest balanced semiprime-style saving audited earlier, `1/12`, would restore to

\[
2-1/12=23/12>15/8.
\]

Therefore fixed-modulus complete-Kloosterman power savings are quantitatively insufficient unless the modulus average itself is preserved. In pointwise language one needs a fixed-modulus reciprocal bound `P^(1-delta)` with `delta>1/8` merely to beat `15/8` after trivial restoration.

### Higher moments / modulus anatomy / vector cofactors

- Existing Irving higher-moment hierarchy was rechecked; the balanced extremizer remains optimized at the known `15/8` mechanism rather than producing a lower aggregate exponent.
- Taking higher moments of the new cross-modulus off-diagonal problem only raises the required diagonal/off-diagonal bookkeeping and the optimistic restored exponents tend toward `2`.
- The mesoscopic cofactors in the I30 endpoint are `P^{o(1)}`. Vector-valued retention of these cofactors cannot by itself create a fixed `P^{-kappa}` saving.
- Finite-depth factor anatomy does not force a new positive-power factor uniformly; the first surviving family can remain genuinely mesoscopic.

## Exact numerical checker

`outputs/G540/checker.py` uses exact rational arithmetic and verifies:

- current exponent `15/8`;
- pointwise threshold `delta>1/8`;
- required second moment `11/4` and `P^(1/4)` deficit from `P^3`;
- BC compressed-dual exponent `39/20`;
- Shen combined compressed-dual exponent `47/24`;
- Baker direct `23/12` and second-moment restoration `2`;
- optimistic-but-inapplicable Shen Part I restoration `23/12`;
- fixed-modulus Blomer--Pascadi restoration `63/32`;
- generic character-large-sieve restoration `2`;
- hypothetical wall movement formula.

Checker status before freeze: PASS.

## Source hashes recorded during audit

- Shen Part II source tar `2607.06575`: `b072c226aee4e58cfba778ae8764efa7395f705585dcf00bf26a8532fe093f1a`
- Shen Part I source tar `2607.07710`: `2c745024b566ff420594573dba8fd3539e0f05903da844332a72754d453c1760`
- Route214: `149164b55f18c343db7a287bc6040cc3d73e5c829d39a7628a43903b9d34194f`
- G501 RESULT: `0273e0ffc5aba86f29a02469319c53519c796c349a4f13c2abc8295562797ddf`
- Route226: `573ef58cfed81c40d31183227771ca4d620fa1ff2864faf527e5ee890e494a72`
- G521 RESULT: `069914db8204c55883113265a0e22e8ec4c9384377eaa7f71e59698619386099`
- Blomer--Pascadi current source: `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`
- Baker--Munsch--Shparlinski source: `15069f1b90187e9ba22dffe189e5ba07d14d4bc3e6da7b451a7d82957c320bd9`
- G455 RESULT: `01ef069247d9be8b2588e5cf4e269a46b707f631f5716ae0f17375199a8b7811`
- G481 RESULT: `60952f0dbd07e5140735446eb8f36e0ce705b2ecfd11a9878f957bd63dbdc581`

## Mathematical checkpoint

No unconditional fixed-power improvement below `P^(15/8)` was found.

The first clean missing theorem is now isolated:

> For the fixed-numerator, product-sensitive balanced reciprocal family
> `W_C=sum_{l,m~sqrt(P)} alpha_l beta_m e_C(A inv(lm))`, prove an averaged second moment
> `sum_{C~P}|W_C|^2 << P^(11/4-delta)` for some fixed `delta>0`, uniformly in the certified packet parameters, **without compressing `lm` before exploiting the modulus average**.

Equivalently, one needs at least `P^(1/4+delta)` cancellation in the cross-modulus off-diagonal correlation. This is a genuinely new theorem interface, not a missing optimization of the audited current inputs.

Goldbach remains OPEN.

## Freeze / completion checkpoint

- `RESULT.md` frozen read-only (`ReadOnly, Archive`).
- Verified SHA-256: `aa1a95b687769acc90007365f3aacc940e1fbf61ad9a5e3aa519690a96b4a1f8`.
- `RESULT.sha256` matches the frozen file hash.
- `secret_scan` over `outputs/G540`: no findings.
- Exact-rational `checker.py` had PASS after its final edit; its file was not modified afterward. A later direct Python-launch validation attempt stalled in the hardened runtime, but no checker or mathematical input changed after the successful PASS.
- Scoped repository status confirms G540-owned changes only under `outputs/G540`.
- Durable LWS child `goldbach-g540-260831` marked `completed` with completion ref `sha256:aa1a95b687769acc90007365f3aacc940e1fbf61ad9a5e3aa519690a96b4a1f8`; protocol revision 1, legacy task state `COMPLETED`.
- No push performed.
