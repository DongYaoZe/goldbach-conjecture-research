# G649 TRACE

Date: 2026-08-31
Durable child: `goldbach-g649-260831`
Logical session: `s_b530d5bc27092ebe7f60bbbf`

## 0. Protocol and binding

Task: `tasks/G649.md`, SHA-256

```text
ad63e4fe354b2570dd2427d426a256a87ea291212d63d6f87d9ab3b139e66c1b
```

Research protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3
```

A new durable logical Goal-mode session was started and bound to

```text
goldbach-g649-260831
```

with session id

```text
s_b530d5bc27092ebe7f60bbbf
```

The project write fence was `outputs/G649` only. No Lean/lake was run. No push was performed. The target `N` remained fixed/adversarial throughout. No target averaging was introduced. The I30 packet is already post-positive-second-moment, so no physical Mobius/kappa sign was reused after it had been erased.

## 1. Blindness fence / independent selector phase

The G649 task explicitly required independent verification of the split selector before using Route297. Before the provisional freeze, the following were read:

- hostile-certified Route290;
- its certified I30 ancestry Route283, Route269, Route252, Route241;
- certified child results G616, G624, G625 as needed for the exact Route290 normalization and coefficient/family ledger.

Before freeze, the following were deliberately not read:

- `synthesis/PARENT_ROUTE_297_candidate_I30_split_selector_relative_trace_geometry.md`;
- `outputs/G633/RESULT.md` or TRACE;
- later blind/source audits G642/G643;
- syntheses known to derive from Route297.

The hostile-certified starting packet was reconstructed as

\[
\mathcal C_{d,k}
=\sum_b \Gamma_{b+d,b}W_{b+d,b}(k)
 S(A\bar d,k;b+d)S(A\bar d,k;b),
\]

with balanced factorizations `b+d=l_1m_1`, `b=l_2m_2`, all four factors of size `P^(1/2)`, far `d,k`, and the certified small numerator/frequency gcd collars.

The raw energy scale was recorded as `P^(6+o(1))`, sufficient target `P^(11/2-2delta+o(1))`, and same-`b` diagonal `P^(5+o(1))`.

## 2. Independent split-selector derivation

Set

\[
a=b+d,
\qquad c=ab=b(b+d),
\qquad x=a+b=2b+d.
\]

Then exactly

\[
x^2-d^2=4c.
\]

Conversely the positive parity-compatible root recovers

\[
a=(x+d)/2,
\qquad b=(x-d)/2.
\]

Thus the selector is one-count, with no hidden representation multiplicity. On primitive support,

\[
(a,b)=1\iff(b,d)=1\iff(d,c)=1.
\]

The algebra is split `Q x Q`: trace `x`, norm `c`, discriminant `d^2`. It is not a genuine real quadratic field/nonsplit torus.

Exact CRT on `(d,ab)=1` gives

\[
S(A\bar d,k;a)S(A\bar d,k;b)=S(Ad,k;ab).
\]

The important guardrail was recorded immediately: CRT does not license replacement of the selected moduli by all `c~P^2`, because `(d,c)` uniquely recovers the shifted levels and their two balanced-product coefficient arrays.

## 3. Independent checker and provisional freeze

Created `outputs/G649/check_selector.py`. Before unblinding it checked:

- forward split-selector reconstruction;
- converse reconstruction from `(d,c)`;
- primitive gcd equivalence;
- direct small-modulus CRT Kloosterman identities;
- raw/target/diagonal exponent arithmetic.

The finite checker returned

```text
G649 SELECTOR CHECKS PASS
forward split-selector tuples=2802
converse split-selector tuples=1232
CRT Kloosterman tuples=10584, max_error=5.038e-14
selector: c=b(b+d), r=2b+d, r^2-d^2=4c
primitive condition: gcd(b,b+d)=1 iff gcd(d,c)=1 on selector support
energy: raw P^6, target P^(11/2-2delta), same-b diagonal P^5; diagonal harmless iff delta<1/4
```

The independent derivation was frozen read-only in `PROVISIONAL.md` before Route297 was opened. Its SHA-256 is

```text
d519306a9f4a600ae44e14ea0dc2c8a11de913239996901ff647f0308f951620
```

and `PROVISIONAL.sha256` records the same value.

The provisional identified a valid but nonoptimal product-level delta equation

\[
x^2-d^2-4c=0,
\]

whose natural size is `P^2` and hence whose DFI conductor would be `P`. That was explicitly classified as a formal construction target, not an analytic theorem.

## 4. Post-freeze comparison with Route297 / G633

After the provisional was frozen, Route297 and G633 were opened. Their central selector geometry agreed with the independent G649 derivation.

The main post-freeze refinement was important: to preserve all four balanced factors, apply DFI to

\[
s_+c_+-s_-c_--d=0,
\qquad s_\pm,c_\pm\asymp P^{1/2},
\]

rather than to the product-level square equation.

This shift has size `P`, so the DFI auxiliary modulus is only

\[
q\ll P^{1/2+o(1)}.
\]

The delta character separates exactly as

\[
e_q(r(s_+c_+-s_-c_--d))
=e_q(-rd)e_q(rs_+c_+)e_q(-rs_-c_-).
\]

The two signs/sides share the same `(q,r,d,k)`.

Later in the turn, the completed blind audit G642 and source-hostile audit G643 became available. Both independently PASSed the Route297/G633 central geometry and theorem-interface classification. Their post-freeze hashes are recorded in RESULT.md.

## 5. Direct primary-source DFI audit

Directly inspected:

```text
outputs/G616/sources/assing_blomer_li_2005.13915.tex
SHA-256 d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be
```

Assing--Blomer--Li Lemma `lem4` recalls the DFI delta symbol. The source states, for `|n|<<T`,

\[
\delta_{n=0}
=
\sum_{q\ll T^{1/2}}\frac1q
\sum_{r\bmod q}^{*}e_q(rn)\Delta_q(n),
\]

with derivative control

\[
\Delta_q^{(j)}(n)\ll_jT^{-1/2}|n|^{-j}.
\]

Therefore the product-shift equation at scale `T~P` has exact theorem-facing conductor `q<<P^(1/2+o(1))`.

A Fourier/Mellin separation of the smooth delta weight then leads structurally to the one-side blocks

\[
\mathcal K_{q,r}^{\pm}(d,k;\xi)
=
\sum_{s,c\asymp P^{1/2}}
\alpha_s^{\pm}\beta_c^{\pm}
V_{d,k,q,\xi}^{\pm}(s,c)
 e_q(\pm rsc)
 S(A\bar d,k;sc).
\]

A wording guardrail from G643 was retained: the transform norms in this smooth separation must be charged in any full future proof; G649 does not assert a literally cost-free Fourier separation.

## 6. Direct ABL spectral-interface audit

ABL Theorem `thm-dr` was read directly. Its theorem accepts one arbitrary coefficient family `b_{n,r,s}`, while its modulus coordinates `c,d` enter a smooth compactly supported function with derivative bounds. It has an explicit outside factor `q^(3/2)`.

The proof uses one Kuznetsov spectrum. Its spectral quantities explicitly contain Fourier coefficients

\[
\rho_{f,\mathfrak a}(n)
\]

at singular cusps `\mathfrak a in {infinity,1/s}`. In the generalized Kloosterman part of the proof the automorphic levels have shape `qrs`; the cusp `1/s` moves with the factor `s`.

For G649 this yields three literal black-box mismatches:

1. the second balanced factor coefficient `beta_c` is arithmetic precisely in a modulus coordinate that ABL expects to be smooth;
2. the DFI product twist `e_q(rsc)` is arithmetic rather than a smooth deformation; residue splitting exposes the progression modulus and its printed `q^(3/2)` tax, which is `P^(3/4)` at the top DFI conductor;
3. applying one-spectrum bounds separately to the two signs loses the common `(q,r,d,k)` covariance.

The `q^(3/2)` observation was not promoted into a standalone impossibility theorem; the structural mismatch is the primary source-level no-attachment.

## 7. Sharpened moving-level two-spectrum target

Using the actual ABL spectral output as a guide, a legal one-side factorable-modulus Kuznetsov would morally place the plus/minus blocks on levels

\[
Q_\pm\asymp q s_\pm,
\]

up to exact gcd/nebentypus/cusp descendants that a future theorem must state. At the top DFI conductor,

\[
q\asymp P^{1/2},
\qquad s_\pm\asymp P^{1/2},
\]

so both automorphic levels are `P^(1+o(1))`. The common material frequency `k` has length `P`, i.e. it is itself level-length.

Granting such a one-side transform purely to identify the next theorem, the paired spectral expression must retain

\[
\rho_{f_+,1/s_+}(k)
\overline{\rho_{f_-,1/s_-}(k)}
\]

under the same `q,r,d,k`. This led to the formal product-spectrum bilinear form written explicitly in RESULT.md:

\[
\begin{aligned}
\mathscr B(d,k)
={}&
\sum_{q\ll P^{1/2}}q^{-1}
\sum_{r(q)}^{*}e_q(-rd)
\sum_{s_+,s_-\asymp P^{1/2}}
\sum_{f_+,f_-}
\Omega_{q,r,d}(f_+,s_+;f_-,s_-)\\
&\times
\rho_{f_+,1/s_+}(k)
\overline{\rho_{f_-,1/s_-}(k)}.
\end{aligned}
\]

Continuous, holomorphic and Maass pieces are all part of any actual theorem.

The shortest missing estimate is a common-`d,k` Hadamard-product spectral large sieve strong enough to imply

\[
\sum_{d,k}|\mathscr B_{off}(d,k)|^2
\ll P^{11/2-2\delta+o(1)},
\]

which is an extra `P^(-1/2-2delta)` covariance gain relative to separate coefficient-blind spectral energies.

No present theorem was found with that exact interface.

## 8. Fresh 2026-08-31 current-literature audit

Because G649 is theorem-interface research and the literature is fast-moving, fresh web verification was performed.

### Pascadi, published 21 August 2026

Located Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, published in GAFA on 21 August 2026, arXiv:2511.08445. The publisher theorem statements were inspected directly.

The paper proves genuinely new fixed-composite-modulus bilinear Kloosterman estimates in the balanced `sqrt(C)` range. Its general Theorem 1.1 saves a fixed power over `C^1`; a highlighted balanced product-of-two-comparable-primes regime reaches a saving of order `C^(-1/12)`.

G649 tested the actual split-selector density against that operator norm rather than importing the saving abstractly.

Fix the CRT modulus

\[
C=ab\asymp P^2.
\]

The selector then leaves only divisor-many allowed difference rows:

\[
R_C\le\tau(C)=P^{o(1)},
\]

while `k` has length `P=sqrt(C)`. A fixed-modulus operator bound with saving `C^(-eta)` gives at best power

\[
P^{5/2-2\eta}.
\]

Direct Weil on the actual sparse selector rows is only

\[
P^{2+o(1)}.
\]

Therefore a dense-box fixed-modulus operator theorem begins to improve the selector only when

\[
\eta>1/4.
\]

The highlighted current `eta=1/12` gives `P^(7/3+o(1))`, still worse than sparse-row Weil. The generic exponent is weaker still.

This exact threshold was added to `check_selector.py` and verified algebraically.

### Hu--Petrow--Young 2026

Freshly checked their generalized PGL2 Petersson/Bruggeman--Kuznetsov formula, Forum of Mathematics, Sigma 14 (2026), e27, arXiv:2411.05672. It gives a much more flexible one-PGL2 relative-trace/PBK framework with specified local test functions and an optimal large sieve for the resulting families. It is relevant technology but still a one-spectrum theorem; no published product-GL2 common-`q,r,d,k` coupling matching G649 was found.

### Blomer--Risager--Shparlinski 2025

Checked their JLMS paper on triple sums of Kloosterman sums and modular inverses. Their theorems average dense/smooth modulus intervals and do not accept the arbitrary G649 split-selector coefficient retaining both balanced factorizations. Full modulus enlargement is illegal here.

### Knightly--Li and other relative-trace comparisons

Knightly--Li's one-GL2 adelic Kuznetsov relative-trace viewpoint was used conceptually only. Real-quadratic/Hilbert approaches remain a geometry mismatch because the selector algebra is split. No current result was used to claim analytic closure.

## 9. Final mathematical classification

Proved/hostile-certified structural facts:

- exact one-count split selector;
- exact primitive gcd relation;
- exact common-reciprocal CRT collapse;
- raw energy/target/diagonal ledger;
- coefficient-preserving DFI conductor `q<<P^(1/2+o(1))` from primary source;
- paired product-twist block shape;
- same-`b` diagonal is subcritical for `delta<1/4`.

Structural theorem target:

- two independently moving common-`q` GL2 spectra;
- moving cusp data attached to the balanced factor `s_+,s_-`;
- common material `d,k`, especially the common level-length `k` sequence;
- product of two cusp Fourier coefficients before any separate positive norm;
- extra `P^(1/2+)` covariance saving.

Open:

- a source-legal factorable-modulus transform accepting both arbitrary balanced arrays and DFI twist;
- the joint two-spectrum large sieve / relative-trace estimate;
- I30 deletion;
- Goldbach.

## 10. Current project/source hashes

Pre-freeze inputs:

```text
51097e840397c40c4f50649c5c87acd0b969a647a5521c716c8c52544ce12ca3  synthesis/PARENT_ROUTE_290_hostile_certified_I30_trimmed_shifted_level_core.md
ce2e96c314aeb988fa6e7c3e33dd68741bff8b1bf165fa6bfc8940db3714f78a  outputs/G616/RESULT.md
a59965281746b5a68728cf99ae2b7fb56403fea673ad270b859aa93d76fe0569  outputs/G624/RESULT.md
0b5e4d98d1a2ad383c7dbc535e3c403f179374aa4c80b2ae780227bd15226075  outputs/G625/RESULT.md
```

Primary ABL source:

```text
d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be  outputs/G616/sources/assing_blomer_li_2005.13915.tex
```

Post-freeze comparison:

```text
991b29d8471e7f69ef8f21e5c35ad3d2e9f2eb24727ac2a9075a3f00146d6b4a  synthesis/PARENT_ROUTE_297_candidate_I30_split_selector_relative_trace_geometry.md
00bfaee41534993391a987de2e337f9eddceab4a7f924d3075cd263d8ae3b2f0  synthesis/PARENT_ROUTE_298_wave26_partial_maintained_frontier.md
5664463e0cfd3cfb3974ded90fa65c85b8e71fc92897ac4f6273f17bece745ff  outputs/G633/RESULT.md
86c231c559c5db249a98c0cac8e719c33200d375ee14f19d6f45ab9bd0599e1f  outputs/G642/RESULT.md
9d2e353e6b3cd7a56977dd086d843ae7a0b4f24ffbec0980afcd8b872ec80fc2  outputs/G643/RESULT.md
```

## 11. Final verification and freeze

The final checker was rerun after all mathematical edits and returned `G649 SELECTOR CHECKS PASS`; the checker also passed a Python AST syntax parse without creating a `__pycache__` artifact.

Task-owned editable files passed both ordinary `git diff --check` and explicit untracked-file whitespace checks. The frozen blind provisional remained byte-stable with SHA-256

```text
d519306a9f4a600ae44e14ea0dc2c8a11de913239996901ff647f0308f951620
```

and matched `PROVISIONAL.sha256`. A secret scan restricted to `outputs/G649/**` returned zero findings.

The final `RESULT.md` was then frozen read-only. Its SHA-256 is

```text
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493
```

and `RESULT.sha256` records the same value. The mathematical result is frozen; the remaining operation is the external durable-child completion using this completion reference.

**I30 remains OPEN. Goldbach remains OPEN.**
