# TRACE — G1043

## 0. Task and discipline

Task: formulate a single physical fixed-target covariance theorem *before* the destructive Cauchy split that would simultaneously eliminate the prime-residual `A0` obstruction and bypass the post-`4/7` Irving wall; attack that theorem directly and quantify the sufficient theta.

Fixed throughout: one adversarial sufficiently large even target `N`. No averaging over target `N` is used anywhere. No Lean/lake. No push. All writes are restricted to `outputs/G1043`.

Status vocabulary follows `00_RESEARCH_PROTOCOL.md`:

- `exact algebra`: finite identities or elementary inequalities proved here;
- `frozen proved input`: read-only sibling result with matching SHA-256 sidecar;
- `literature`: theorem read from a primary/current source and used under its stated hypotheses;
- `candidate comparison`: unfinished sibling material used only as a consistency check, never as positive proof input;
- `diagnostic`: finite computation illustrating or stress-testing an exact statement.

Goldbach remains OPEN.

## 1. Direct sources and provenance

### 1.1 Frozen project inputs actually used

The following sibling `RESULT.md` files were checked as read-only and with matching SHA-256 sidecars before positive use:

- G857 — hash `04ee918ddbda38afd7feb2c9d839015ecc2a904e842aac05827f06abca885889`;
- G858 — `62572c7698d43f8f00a927d3c7c8678613ac815e6e888b05e32e0d714b25667f`;
- G912 — `e9d589cd84454a9891bffae1348ddd5c8d7639d7e570fd9deaf48836293d3d31`;
- G917 — `4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5`;
- G919 — `2fa0624219a34d52103900431b7a78c30800d42eb1822131bf06410bf377b7da`;
- G923 — `d5b5ff1449fe52bb05923e7fad16c39d256efef2b47e15a462b9afdb758b6d69`;
- G924 — `acb3adfe2179229c8f45fcd5327e8ae8a42aff401cd8d57a6c6a49208561f3e8`;
- G980 — `e601acafdb44158e260c5610a0f593462c029705011e8893e0625f14c8d6e616`.

Their relevant content is summarized, not silently strengthened:

- G857/G858: after the exact physical decomposition there is no hidden nonexceptional discrete selector in the hard-prime variable outside the reciprocal kernel; exact Abel/Stieltjes separation is compatible with later bilinear decomposition.
- G912: unrestricted squarefree `Omega(r)=7` physical one-count in the below-`4/7` architecture is frozen and coefficient-interface compatible.
- G917: the prime-residual `A0` scalar is an exact physical nonzero-shift descendant after the destructive split; its Mobius pair contributes `+1`, `kappa(1)=1`, root-number is already reassembled, and no reusable sign remains after positivity.
- G919: standard positive major-arc/spectral manipulations that collapse the resonant divisor states reproduce `A0` rather than cancel it.
- G923: the terminal pre-split reciprocal packet can be written, after exact coefficient separation, in the shape

  `(1/H) sum_h c_h sum_{q~Q} b_q sum_{n~P} Lambda(n) e_q(N h \bar n)`

  together with finitely many analogous physical atoms; additive reciprocity is exact and the physical one-count is preserved.
- G924: `A0` and the post-`4/7` barrier are two descendants of the same pre-Cauchy physical packet. In the legacy accounting, preserving a factor `H^{-Theta}` moves the frontier to

  `beta < (4-Theta)/(7-2Theta)`,

  equivalently

  `Theta_req(beta) = (7 beta - 4)/(2 beta - 1)`.

  Thus total legacy material resource `Theta=1/2` reaches every strict `beta<7/12`.
- G980: direct complete hard-prime Fourier completion plus coefficient-uniform Kloosterman control restores only the neutral global line `N H^{1/2}` before an `H^{-1/2}` material recovery; in other words `H^{-1/2}` is exactly what is needed merely to return to size `N`.

### 1.2 Unfinished sibling material checked only for comparison

- G981 had a `RESULT.md` but no sidecar/read-only freeze at inspection time. Its raw hash was `422ee43ac151fe9380eb18cce0a74685577aab2b1ae9d5b74e7c79f3e7286e87`. It independently suggested one-factor completion and ratio grouping. G1043 does not rely on it; the key identities and exponents below were independently re-derived.
- G1033 had only provisional output at inspection time, raw hash `def3ffa099d000edf192f0849853694e6226e8b42565b76e07585bcbdeb659ba`, no accepted sidecar/read-only freeze. It is not positive input.
- G1034–G1042 had no accepted outputs at the time checked.

### 1.3 Primary literature used positively

#### Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372

Primary cached TeX:

`outputs/G584/sources/irving_1301.6372.tex`

SHA-256 checked:

`23B836B587BC53733BAA04A97F37615CF9C96AD5095E58E7E00642F9CA2F4C8E`.

Relevant source statements read directly:

- Vaughan decomposition may be taken with `U=V <= x^{1/3}`; Type I has the short factor `L<=U`; Type II has `U<=L<=x/U`; the product restriction `lm~x` in Type II can be removed by Fourier analysis.
- Irving's Type-I estimate in the needed normalization is

  `sum_{q~Q} max_{(a,q)=1} |W_{a,q}| << (L M + Q^{3/2} L) Q^eps`

  for the unit coefficient on the complementary factor in that lemma.

The live arXiv record was rechecked on 2026-09-03; no withdrawal/correction notice was observed. Only these explicitly checked source features are used positively.

#### Blomer–Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311

Primary local source:

`literature/blomer_pascadi_2607.24311/main.tex`

SHA-256 checked:

`77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`.

The checked statements include Lemma 5.1, a coefficient-uniform bilinear bound of size

`c^{o(1)} ||alpha||_2 ||beta||_2 min(c, sqrt(M N c))`

for interval lengths `M,N<=c`, and the headline balanced-range power saving around square-root length. This paper is **not** used as the positive engine of G1043. It is used only to audit the present literature boundary: its square-root-interval saving does not automatically apply to the complete `q`-length vectors arising below, while the general complete-vector regime is neutral. The live arXiv record was rechecked on 2026-09-03; no withdrawal/correction notice was observed.

## 2. Scale ledger

Work on a compact exponent cell

`K subset (9/16, 7/12)`

with

`P = N^beta`, `Q = N^{1/2}`, `H = P/Q = N^{beta-1/2}`.

Hence `P = H Q` exactly at exponent level and `H>1` on the whole strip.

Two theta ledgers must be kept separate.

### 2.1 Legacy total-material theta

Frozen G924's old ledger says that if a future theorem preserves a *total* material factor `H^{-Theta}` relative to the original route, then

`Theta_req(beta)=(7 beta - 4)/(2 beta - 1)`.

At `beta=4/7`, this is `0`; at `beta=7/12`, it is `1/2`.

Thus `Theta=1/2` is the total resource that reaches the top strict endpoint in the old architecture.

### 2.2 Incremental theta after the new exact reduction

The exact G1043 reduction below independently recovers that entire `H^{-1/2}` material factor by a legal one-factor completion and ratio-energy argument — but that recovery is *spent* returning the Type-II packet to the neutral line `N^{1+o(1)}`.

Therefore the genuinely new theorem sought after this reduction needs only an **incremental** factor `H^{-theta}` with any fixed `theta>0` on a compact cell. Conflating `Theta=1/2` and this new incremental `theta>0` would double count the same material resource.

## 3. Start before destructive Cauchy

Use the frozen G923 packet before the Stage-A/Stage-B destructive split:

`T = (1/H) sum_h c_h sum_{q~Q} b_q sum_{n~P} Lambda(n) e_q(N h \bar n)`

with the exact physical `q=rp` one-count and the previously frozen Mobius/kappa/root-number chronology intact.

No positivity has yet discarded `b_q`. No descendant sign is reused later. No target averaging appears.

The finite physical atom list can be handled atom-by-atom; for notational clarity only one atom is displayed.

## 4. Source-legal Vaughan reorientation

Apply Vaughan to the hard `Lambda(n)` at cutoff

`U0 := H`.

This is admissible because Irving allows `U0<=P^{1/3}` and

`H<=P^{1/3}`

is equivalent to

`beta-1/2 <= beta/3`, i.e. `beta<=3/4`,

which holds throughout the target strip.

The crucial geometry is

`P/H = Q`.

So every Type-II atom can be oriented with factors `u v ~ P` such that

`H <= U <= P^{1/2}`, `V=P/U <= P/H=Q~q`.

The `uv~P` support condition may be removed by the Fourier device explicitly allowed in Irving's source; this only introduces bounded-frequency coefficient atoms and does not change the fixed-target chronology.

### 4.1 Type I becomes power harmless

Irving's Type-I lemma gives, after summing `q~Q`,

`P + Q^{3/2} H`

up to `N^{o(1)}` coefficient/divisor factors.

Because `Q=N^{1/2}` and `H=N^{beta-1/2}`,

`Q^{3/2} H = N^{3/4} N^{beta-1/2} = N^{beta+1/4}`.

At the top endpoint `beta=7/12`,

`beta+1/4 = 5/6 < 1`.

Thus the entire reoriented Type-I contribution is `N^{1-c_K}` on every compact `K subset (9/16,7/12)`.

This already removes the old post-`4/7` Type-I power wall. The remaining issue is Type II.

## 5. Exact one-factor completion for Type II

Fix one physical Type-II atom at modulus `q~Q`:

`T_q(U,V) = (1/H) sum_h sum_{u~U} sum_{v~V} A_q(h,u) B_q(v) e_q(N h \overline{u v})`,

where `H<=U<=P^{1/2}`, `V=P/U<=q`, and the coefficients are the exact bounded/divisor-bounded descendants of the physical packet.

On the unit support, coprimality separates and

`\overline{u v} = \bar u \bar v (mod q)`.

Complete only the `v` variable. Define the unnormalized finite Fourier transform

`\widehat B_q(k) = sum_{v~V,(v,q)=1} B_q(v) e_q(-k v)`.

Then finite Fourier inversion gives the exact identity

`T_q = (1/(Hq)) sum_{h,u} sum_{k mod q} A_q(h,u) \widehat B_q(k) S(k, N h \bar u; q)`,

where

`S(a,b;q)=sum_{x mod q,(x,q)=1} e_q(a x + b \bar x)`.

Using the exact symmetry `S(a,b;q)=S(b,a;q)`, define the *physical ratio-residue vector*

`Gamma_q(z) = sum_{h,u: N h \bar u == z (mod q)} A_q(h,u)`.

Then

`T_q = (1/(Hq)) sum_{z,k mod q} Gamma_q(z) \widehat B_q(k) S(z,k;q)`.      (G1043.1)

This is the desired pre-Cauchy theorem-facing normal form. It is exact finite algebra and occurs before the destructive split that creates `A0`.

## 6. Energy of the completed factor

Because `V<=q`, Parseval yields

`||\widehat B_q||_2^2 = q sum_{v mod q} |B_q(v)|^2 << q V N^{o(1)}`.      (G1043.2)

The `N^{o(1)}` absorbs divisor-bounded Vaughan coefficients and the fixed finite atom decomposition.

## 7. Energy of the physical ratio vector

The nontrivial point is to avoid a full `h,u` Cauchy loss. Let

`d=(N,q)`.

### 7.1 Large target-gcd moduli are negligible

Set

`D=N^{1/8}`.

For `d>D`, the number of `q~Q` divisible by such a divisor of the fixed target is at most

`(Q/D+1) N^{o(1)}`

by the divisor bound on fixed `N`. A trivial `P N^{o(1)}` bound per such physical modulus gives aggregate

`P Q / D * N^{o(1)} = N^{beta+3/8+o(1)}`.

At `beta=7/12` the exponent is

`7/12+3/8 = 23/24 < 1`.

Thus the large-gcd set is power harmless on the full strict strip.

### 7.2 Good gcd: congruence collisions lift to an integer ratio equality

Now assume `d<=D`.

A collision in `Gamma_q` means

`N h_1 \bar u_1 == N h_2 \bar u_2 (mod q)`.

After removing `d=(N,q)` this implies

`q/d | h_1 u_2 - h_2 u_1`.      (G1043.3)

The Poisson coefficient in `h` may be truncated at

`|h| <= H (log N)^B`

for arbitrary fixed `B`, with an arbitrarily strong logarithmic tail loss already available from the smooth physical transform.

Since `U<=P^{1/2}`,

`|h_1 u_2-h_2 u_1| << H P^{1/2} (log N)^B = N^{3 beta/2 - 1/2} (log N)^B`.

For `beta<7/12`,

`3 beta/2 - 1/2 < 3/8`.

But `q/d >= N^{1/2}/N^{1/8}=N^{3/8}` up to fixed dyadic constants. Hence on every compact `K subset (9/16,7/12)` and sufficiently large `N`, the strict exponent margin beats the logarithm and (G1043.3) forces

`h_1 u_2 = h_2 u_1` as an integer equality.      (G1043.4)

### 7.3 Multiplicative-energy count

The number of weighted solutions to

`h_1 u_2 = h_2 u_1`, `|h_i|<<H(log N)^B`, `u_i~U`,

with divisor-bounded coefficients is

`<< H U N^{o(1)}`.      (G1043.5)

Elementary proof: write the common reduced ratio as `h/u=a/b` with `(a,b)=1`; all pairs are integer multiples `(h,u)=m(a,b)`. The contribution at fixed `(a,b)` is the square of the admissible multiplicity, and summing these squares over primitive ratios gives `O(HU log^C N)` by the standard divisor/harmonic estimate. Signed `h` only changes the constant.

Therefore on the good-gcd moduli,

`||Gamma_q||_2^2 << H U N^{o(1)}`.      (G1043.6)

## 8. Exact full Kloosterman operator norm

Define the complete `q x q` Kloosterman matrix

`K_q(z,k)=S(z,k;q)`

for residues `z,k mod q`.

There is an elementary exact factorization

`K_q(z,k)=sum_{x in (Z/qZ)^x} e_q(zx) e_q(k x^{-1})`.

Think of the two complete additive Fourier transforms as unnormalized operators of norm `sqrt(q)`, with the middle map restricting/permuting the unit coordinates. Hence

`||K_q||_{2->2} <= q`.

This bound is sharp. Fix a unit `x0` and let

`beta_k = q^{-1/2} e_q(-k x0^{-1})`.

Then `||beta||_2=1`, and summing first in `k` selects exactly `x=x0`, giving

`(K_q beta)_z = sqrt(q) e_q(z x0)`.

The output has `l2` norm `q`. Therefore

`||K_q||_{2->2}=q` exactly.      (G1043.7)

This proves a sharp obstruction: **no coefficient-uniform theorem for arbitrary complete vectors can replace `q` by `q^{1-delta}` for any fixed `delta>0`**. Any genuine saving must use the arithmetic structure/correlation of the *physical* pair `(Gamma_q, \widehat B_q)`, cross-modulus information before positivity, or another non-generic mechanism.

## 9. The exact half-material recovery — and why it only reaches neutral

Combine (G1043.2), (G1043.6), and `UV=P`:

`||Gamma_q||_2 ||\widehat B_q||_2`

`<< (H U)^{1/2} (q V)^{1/2} N^{o(1)}`

`= (H q U V)^{1/2} N^{o(1)}`

`= (H q P)^{1/2} N^{o(1)}`.

Since `P=H q`, this equals

`H q N^{o(1)}`.      (G1043.8)

Using the exact neutral operator norm (G1043.7), the numerator in (G1043.1) is

`<< q * H q * N^{o(1)} = H q^2 N^{o(1)}`.

The prefactor `1/(Hq)` therefore gives

`|T_q| << q N^{o(1)}`.      (G1043.9)

Under the same exact physical restoration/global normalization already frozen in G923/G980, this is precisely the neutral global `N^{1+o(1)}` line.

Comparison with frozen G980: the direct full hard-prime completion had the `N H^{1/2}` loss and required `H^{-1/2}` merely to return to `N`. The ratio-energy reduction above recovers that entire half-material factor *exactly*, without invoking an unproved Kloosterman improvement. But the recovered resource is completely spent reaching neutral. It does not yet delete the packet.

## 10. Sharp successor theorem

The theorem that would now suffice can be stated at the actual physical vectors rather than for arbitrary coefficients.

### UPC_K(theta): physical pre-Cauchy covariance theorem

Fix a compact `K subset (9/16,7/12)`. For every physical Type-II atom produced from the exact G923 packet by the legal Vaughan cutoff `U0=H`, and for every good-gcd physical modulus `q~Q`, let `Gamma_q` and `\widehat B_q` be exactly as in (G1043.1). Suppose there exists a fixed `theta>0` such that, after summing the physical moduli with their still-unspent coefficient `b_q`, one has either the pointwise physical-vector form

`|sum_{z,k} Gamma_q(z) \widehat B_q(k) S(z,k;q)|`

`<< q H^{-theta} ||Gamma_q||_2 ||\widehat B_q||_2 N^{o(1)}`      (UPC-point)

for these physical vectors only, or more weakly the direct aggregate form

`|(1/H) sum_{q in Q_phys} (b_q/q) sum_{z,k} Gamma_q(z) \widehat B_q(k) S(z,k;q)|`

`<<_K N H^{-theta} N^{o(1)}`.      (UPC-agg)

The aggregate version is the logically weakest successor because it allows cross-`q` cancellation and does not pretend to improve the exact arbitrary-vector norm.

### Sufficiency of any incremental theta>0

On a compact `K`, let

`eta_K = min_{beta in K} (beta-1/2)>0`.

Then

`H^{-theta}=N^{-theta(beta-1/2)} <= N^{-theta eta_K}`.

Thus UPC gives a fixed power saving

`N^{1-c_K}`, `c_K=theta eta_K>0`,

after the exact neutral reduction. Type I and large-gcd exceptional moduli were already `N^{1-c'_K}`. Therefore **any fixed incremental `theta>0` suffices** to delete the whole pre-split packet on a compact cell.

Equivalently, because `q=N^{1/2}`,

`H^{-theta}=q^{-delta}`, `delta=theta(2 beta-1)>0`.

So the missing theorem can also be viewed as any positive physical covariance saving beyond the exact complete-vector norm, with the `delta` allowed to depend on the compact beta-cell through this relation.

## 11. Why this simultaneously addresses A0 and post-4/7

This is the main architectural conclusion.

1. **Post-4/7 wall.** The legal Vaughan cutoff `U0=H` makes Type I power harmless all the way to strict `beta<7/12`; the old exponent `7 beta/2-1` no longer controls this route.

2. **Prime-residual A0.** Frozen G924 identifies `A0` as a descendant created only after the same physical packet is destructively split. UPC is applied at (G1043.1), before that split and before positivity destroys the cross-branch covariance. If UPC deletes the pre-split packet, the `A0` descendant is never created. This does not claim a post hoc cancellation of `A0`; it bypasses its formation.

3. **Sign chronology.** The theorem is allowed to use the physical `b_q` exactly once before positivity. After a positive bound is taken, no sign is resurrected. Mobius/kappa/root-number factors already frozen into the physical coefficients are not re-factored or counted twice.

Hence one pre-Cauchy physical covariance theorem is genuinely unified: it attacks the common ancestor rather than separately patching its two bad descendants.

## 12. Literature boundary after the exact obstruction

The exact norm identity (G1043.7) rules out the most tempting overstatement: there cannot be a coefficient-uniform power saving for the complete Kloosterman matrix on arbitrary vectors.

The checked 2026 Blomer–Pascadi source provides nontrivial results for structured interval-length regimes, including balanced square-root ranges, but its general complete-vector bound is neutral. Those theorems do not directly imply UPC for the actual full Fourier/ratio vectors here.

The checked Irving source supplies the legal Vaughan geometry and the now-harmless Type-I estimate, not the missing physical covariance.

No checked primary source in this task supplied UPC-point or UPC-agg. This is a statement about the sources actually audited here, not an exhaustive claim over all literature.

## 13. Diagnostics

`outputs/G1043/CHECKER.py` was written to verify the exponent identities and finite operator-norm saturation. Its tests include:

- legacy `Theta_req(4/7)=0`, `Theta_req(7/12)=1/2`;
- `U0=H` Vaughan admissibility on the strip;
- Type-I top exponent `5/6`;
- large-target-gcd top exponent `23/24`;
- ratio-lift exponent tending to `3/8` only at the strict top endpoint;
- algebra `sqrt(HU)*sqrt(qV)=Hq` when `UV=P=Hq`;
- exact Kloosterman operator-norm saturation for `q=5,7,11` using the additive-character singular vector;
- conversion `H^{-theta}=q^{-theta(2 beta-1)}`.

Finite computation is diagnostic only; the operator-norm statement itself was proved algebraically above.

## 14. Claim ledger

### Exact/proved here

- legal exponent geometry for cutoff `U0=H`;
- Type-I exponent simplification to `beta+1/4` under Irving's source theorem;
- one-factor finite Fourier completion (G1043.1);
- large-`(N,q)` exceptional-modulus power bound;
- good-gcd collision lifting to `h1 u2=h2 u1` on compact cells;
- multiplicative-energy bound `||Gamma_q||_2^2 << HU N^{o(1)}`;
- complete Kloosterman matrix operator norm `||K_q||=q` exactly;
- neutral Type-II restoration and exact recovery of the previously missing half-material factor;
- sufficiency of any new incremental `theta>0` in UPC on compact cells.

### Frozen project input

- exact pre-split packet and one-count chronology;
- identification of `A0` and the post-`4/7` barrier as common descendants;
- old total-theta frontier;
- neutral-line calibration from direct completion.

### Literature input

- Irving Vaughan/Type-I facts stated above.

### Candidate / not proved

- UPC-point and UPC-agg themselves. No present theorem proving them is supplied.

## 15. Research verdict before closeout

G1043 does **not** prove Goldbach and does **not** prove the requested covariance theorem.

It does produce a sharper normal form and obstruction:

- the old post-`4/7` Type-I wall can be removed by a source-legal cutoff/reorientation;
- one-factor completion plus physical ratio energy recovers the full `H^{-1/2}` material loss identified by G980;
- generic full-vector Kloosterman improvement is impossible because the operator norm is exactly `q`;
- after the exact recovery, the weakest remaining sufficient successor is a coefficient-specific *physical* pre-Cauchy covariance estimate with any incremental `H^{-theta}`, `theta>0`, preferably in aggregate form before positivity;
- such a theorem would eliminate the common ancestor and hence bypass both `A0` and the post-`4/7` wall simultaneously.

Goldbach remains OPEN.

## 16. Completion / validation log

Pre-freeze and post-edit validation completed:

- `python outputs/G1043/CHECKER.py`: PASS;
- `python -m py_compile outputs/G1043/CHECKER.py`: PASS; transient `__pycache__` removed;
- UTF-8 decode and U+FFFD scan on RESULT/TRACE: PASS;
- placeholder scan: PASS;
- adversarial theta-ledger / overclaim scan: PASS;
- `git diff --check -- outputs/G1043`: PASS;
- scoped Git status: only `?? outputs/G1043/` for this child;
- task-scoped secret scan before freeze: zero findings;
- live arXiv records for Irving 1301.6372 and Blomer–Pascadi 2607.24311 rechecked on 2026-09-03; no withdrawal/correction notice observed.

Final RESULT freeze:

- SHA-256: `90ed489de50816bae137ef2a2a05817156d1c183a6148e6fb6c2a6c3ba78588f`;
- `RESULT.sha256` contains the same digest with `RESULT.md`;
- RESULT attributes after freeze: `ReadOnly, Archive`;
- post-freeze digest recomputation matched the sidecar.

LWS durable completion returned:

- child task id: `goldbach-g1043-260901`;
- durable task status: `completed`;
- completion ref: `sha256:90ed489de50816bae137ef2a2a05817156d1c183a6148e6fb6c2a6c3ba78588f`;
- legacy task state: `COMPLETED`.

Goldbach remains OPEN.
