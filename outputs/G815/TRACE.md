# G815 TRACE — repair G721 Irving interface by hard-modulus projective separation

Date: 2026-09-01  
Durable child: `goldbach-g815-260901`  
Logical session: `s_70d20ac3e1b75fbd8d957a73`

## T00 — assignment / protocol

Read first:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G815.md`.

Task: directly attack the G747 blocker in G721 by separating the actual J=7 equality coefficient from the running hard modulus `n`, while preserving the reciprocal/Kloosterman coefficient. Fixed adversarial even `N`; no target averaging; no Lean/lake; no push; writes only under `outputs/G815`.

Started Local Shell logical session `s_70d20ac3e1b75fbd8d957a73` with the durable-child objective and a four-step Goal-mode plan.

## T01 — controlling frozen inputs

Read directly:

- `outputs/G721/RESULT.md`;
- `outputs/G747/RESULT.md`;
- `outputs/G776/RESULT.md`.

G747's blocker is precise: Irving Lemma 3.2 needs its pair array independent of the averaged modulus. G721 imported this from Route205 without an equality-specific proof.

G747 also independently certified every other relevant item conditionally on that missing separation: source Vaughan ranges, Type-II safe window, Type-I exponent, one-count structure, proper powers, centering and fixed-epsilon interior bookkeeping.

G776 suggested that in the later Stage-B packet most apparent hard-`n` dependence is not intrinsic arithmetic dependence, but G815 cannot use the Stage-B shell phase collapse because the one-copy reciprocal phase is exactly the phase Irving needs.

## T02 — reconstruct actual one-copy packet rather than schematic `w_n`

Read:

- G645/G673/G575 for the hostile schematic packet;
- G550/G562/G706/G720 for the actual pre-triangle one-copy packet;
- G482/G528/G583/G603/G635 for smooth/Abel, gcd, hard-prime and restoration chronology.

The actual packet is recorded repeatedly as

\[
H^{-1}\sum_h c_h\sum_{n\sim P}\eta_n
\sum_{r\sim R}\mu(r)\sum_{p\sim G}^{p\,prime}
\Gamma_{n,h}(r,p)
 e_n(-Nh\overline{rp})e(Nh/(rpn)).
\]

Critical observation: the fast modular reciprocal factor is already **outside** `Gamma`. The black-box notation `w_n` in the hostile character packet was intentionally permissive and should not be promoted to a claim that an arbitrary arithmetic `n`-mask is physically present.

G583 supplies concrete material decay

\[
|c_h|\ll(1+|h|/H)^{-12}
\]

and fixed-order derivative/Abel control. G603/G635 supply a legal concrete normalization where quotient/share smooth weights are moved by finite-variation Abel/Stieltjes rather than by an uncontrolled `N^{o(1)}` tensor step.

## T03 — primary Irving source audit

Read cached primary TeX

`outputs/G483/sources/irving-src/kloost_paper2.tex`.

At Lemma 3.2 the proof:

1. fixes `l`;
2. Cauchys over the running modulus `q`;
3. opens `(m1,m2)`;
4. pulls the coefficient product outside the `q`-sum;
5. converts to an incomplete reciprocal `q`-sum;
6. removes a smooth Archimedean factor by summation by parts;
7. uses the Fouvry--Shparlinski/Weil short reciprocal bound on arbitrary interval endpoints.

Thus G747's modulus-independence objection is confirmed.

Also read the primary Type-I lemma: its long coefficient is literally `beta_m=1`; product support may be inserted by modifying the proof. Therefore any repair must preserve constant/interval long-variable structure in Type I.

Current arXiv web check on 2026-09-01 found arXiv:1301.6372 live and no withdrawal notice surfaced.

## T04 — audit all possible discrete arithmetic dependence on hard `n`

The following exhaustive inventory was made.

1. **One-count:** depends on residual/giant physical factorization and prescribed windows, not on hard `n`.
2. **Coprimality `(n,rp)`:** automatic because `rp~Q0<P~n` and hard `n` is prime.
3. **After Vaughan `p=sm`:** still `rsm~Q0<P`, so `(n,rsm)=1` automatic.
4. **Primitive material numerator:** `n` cannot divide nonzero `h` because `h<<HL^B<P` by a fixed power. Thus `n|Nh` implies `n|N`.
5. **Target divisor exception:** since `P>N^{1/2}`, at most one hard prime in the box divides fixed `N`.
6. **Numerator gcds with reciprocal variables:** these are Irving's own `u,v` descent and are independent of running `n`.
7. **Root numbers:** G673 reassembles them exactly into `K_n(x)=e_n(-Nx)+1/(n-1)`; they are not a second hidden coefficient at the Irving stage.
8. **Principal correction:** separate fixed-power-small term, not part of Irving kernel.
9. **Hard `eta_n`:** equality hard family reassembled to genuine `Lambda(n)`/prime support by G720/G635; `log n` is scalar one-variable weight and prime support can be enlarged after absolute values once the pair array is independent.
10. **Original Route125 gcd/fixed-target layers:** fixed or absolutely summable, no running-`n` arithmetic predicate.

Conclusion: all nonexceptional residual `n` dependence outside the reciprocal kernel is smooth/local.

## T05 — rejected approach: literal finite Fourier tensor not needed

Initially considered copying G776's finite Fourier/Mellin tensor truncation. This is less clean here because a finite smoothness implementation naturally gives fixed logarithmic approximation errors rather than a canonical fixed-power error, and one would then have to estimate the residual physical packet.

A stronger exact route exists: multidimensional Abel/Stieltjes separation. It uses only first mixed derivatives and creates no approximation error.

This also aligns directly with Irving's own use of summation by parts and arbitrary interval endpoints.

## T06 — exact Abel/Stieltjes separator

After giant-prime Vaughan, on one fixed cell write

\[
p=sm,\qquad \ell=rs,\qquad \ell m\asymp Q_0.
\]

Put all discrete arithmetic data into an `n`-independent array `D_h(r,s,m)`. The remaining joint smooth factor is

\[
F_h(n/P,r/R,s/S,m/M),
\]

including

\[
e(Nh/(rsmn)).
\]

Because

\[
NH/(Q_0P)=1,
\]

its mixed normalized derivatives through the four theorem-facing variables are bounded by

\[
(\log N)^{C}(1+|h|/H)^4.
\]

Repeated one-variable Abel gives an exact finite sum of boundary terms plus Stieltjes integrals of rectangular partial sums. Each rectangle has only

- an interval cutoff in `n`, and
- an `n`-independent joint `(r,s,m)` coefficient.

After grouping `rs=ell`, define

\[
\gamma_{\ell,m}=\sum_{rs=\ell}D_h(r,s,m)
1_{r\le r_0}1_{s\le s_0}1_{m\le m_0}.
\]

This is independent of `n`, which is precisely G482-A's hypothesis. Deterministic one-count/fixed-depth convolution bounds avoid new polynomial multiplicity.

The Stieltjes total mass is the Hardy--Krause variation, hence a fixed polylogarithm.

## T07 — why modulus interval cutoffs are source-legal

The Abel decomposition introduces `n<=n0` rather than the full dyadic modulus interval. This was checked against Irving's primary proof.

The proof already reaches

\[
\max_{Q'\sim Q}\left|\sum_{Q\le q<Q'}\cdots\right|
\]

before applying the short reciprocal estimate. Fouvry--Shparlinski's input is uniform for arbitrary endpoints. G603 separately hostile-certified this arbitrary-interval implementation.

Thus every Stieltjes atom inherits the same Irving powers.

## T08 — Type-I compatibility

G747 had already checked the Type-I coefficient shape conditional on hard-modulus separation.

After G815's Abel transfer:

- prescribed residual/one-count arithmetic stays on the short/grouped side;
- the complementary long variable carries only interval/product support and a smooth/log factor;
- one-dimensional Abel removes the smooth/log factor;
- the remaining long coefficient is `1` on an interval.

This matches Irving's printed Type-I lemma. No arbitrary joint long-variable mask is inserted.

## T09 — material-family summability

Irving's conductor factor is

\[
(1+|h|/H)^{1/2}.
\]

Four mixed Abel derivatives cost at most `(1+|h|/H)^4`. With G583's `C^12` Poisson decay, the normalized material summand decays like

\[
(1+|h|/H)^{-12+4+1/2}
=(1+|h|/H)^{-15/2},
\]

which is absolutely summable after `H^{-1}` normalization.

Therefore the exact full material family can be retained; no logarithmic truncation error is necessary.

## T10 — exponent ledger after repair

Imported G747's independently checked conditional formulas.

Type II, with `s=N^delta`, `theta=lambda+delta`:

\[
1-E_1=(\nu-\theta)/2,
\qquad
1-E_2=\delta/4.
\]

Type I:

\[
E_I=7\beta/2-1+\eta.
\]

On any compact `K subset (9/16,4/7)`, choose fixed `eta>0` inside the Type-I and Type-II margins. Then every new Stieltjes/projective fixed-log cost is absorbed by the fixed power margin.

At `beta=4/7`, `E_I=1+eta` for every fixed `eta>0`; endpoint remains open.

## T11 — diagnostic checker

Created `outputs/G815/CHECKER.py`.

The first run failed because two representative beta samples were accidentally chosen above `4/7`. This was a diagnostic-input error, not a mathematical contradiction. The samples were corrected to rational points inside `(9/16,4/7)`.

Final output:

```text
G815_DIAGNOSTICS_PASS
typeI_frontier_beta= 4/7
material_weight_exponent= -15/2
```

The checker is diagnostic only.

## T12 — classification before final validation

- G747 modulus-dependence diagnosis: CONFIRMED.
- actual arithmetic hard-`n` masks outside reciprocal kernel: NONE except harmless exceptional layer.
- remaining smooth joint `n` dependence: exact bounded-variation class.
- exact multidimensional Abel/Stieltjes modulus separation: PROVED.
- Type-II joint pair coefficient independent of `n`: PROVED.
- Type-I long coefficient compatibility: PROVED using G747's already-checked structure + Abel.
- material restoration: absolutely summable.
- G721 compact interior conditional source envelope: repaired at this interface.
- fresh hostile integration replay: still recommended before globally labeling Route370 hostile-certified.
- `beta=4/7`: OPEN.
- whole U1 equality: OPEN.
- Goldbach: OPEN.

Final validation/freeze/hash/durable-completion record will be appended after those operations.

## T14 — final validation/freeze

- CHECKER.py: G815_DIAGNOSTICS_PASS.
- git diff --check -- outputs/G815: clean.
- task-local secret scan: no findings.
- RESULT.md frozen read-only.
- Frozen RESULT SHA-256: `1f1eefde0135d60fc54cc808a6537a4d8d8335046310532979dcaa3cb2b80099`.
- RESULT.sha256 written with the same digest.
- No Lean/lake; no push.
- Goldbach remains OPEN.

