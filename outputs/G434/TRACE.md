# G434 TRACE — beyond-square-root H4 reduced-`E` signed dispersion attack

## 0. Task/session provenance

Task: `tasks/G434.md`  
Task SHA-256: `bfedf92cb3872e56741793ec46294a06ddbd60711212a028df889c4d51165a94`  
Protocol SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

Durable child: `goldbach-g434-260830`.

The child had already been bound to logical session `s_91d9d418fb34d2d22377deb4`. When this conversation later attempted to start a fresh G434 session, `child-bind-session` correctly refused to replace the existing binding. The unused conflicting session `s_e745410e6dd47d7f00538ff5` was cancelled without writing project outputs. Work then resumed/took over the already-bound G434 logical session. This preserved LWS exactly-once ownership; no browser replay was performed.

Active run used for the substantive completion: `r_083cc3fe0912fc71c7df3042`.

G434 has no packet instruction declaring it an independent duplicate. Nevertheless the mathematical investigation was restricted to the hostile-certified Route171 state plus independently inspected external theorem sources; later H4 candidate routes were not imported as results.

Hard constraints observed: fixed adversarial even `N`; no target/shift averaging; preserve Möbius signs until legal Cauchy; no Lean/lake; no push; only `outputs/G434` written by this child.

---

## 1. Project sources read

### 1.1 Hostile-certified parent

`synthesis/PARENT_ROUTE_171_hostile_certified_H4_reduced_E_collar.md`  
SHA-256: `2bf22971fe80ed61bdd31caecd7dc89fb80f4ec83327c1be651b8c1bc1eaaaef`.

The parent records the hostile-certified reduced complementary modulus normalization and the small-`E` deletion. G434 is explicitly aimed at the complement where `E` is too large for the one-dimensional Möbius progression theorem.

### 1.2 Route171 normalization provenance

`outputs/G408/RESULT.md`  
SHA-256: `b8a79a54a48cdae4f14ccc912ab6090d83ed59f719346d9ee74e7c7c2afa6710`.

`outputs/G398/RESULT.md`  
SHA-256: `4b1f414cbfcf852d96592a04517a869c9e626b2697a99a67fc58984c3d94a721`.

These were read only to reconstruct the already-promoted Route171 normalization/ledger. The exact facts extracted were:

- `q=p^e v h`, `A=p^e h`;
- `g=(d,m)`, `d=gD`, `m=gn`;
- `F=(D,A)`, `D=F D1`;
- forced target-gcd factor `H` and reduced complementary modulus `E`;
- second normalization `A=F A0`, `v=H J u`;
- exact final equation `E k + A0 J n u = C`, `C=N/(g F H)`;
- exact sign factorization containing `mu(E) mu(J) mu(n) mu(u)`;
- exact Route127 actual modulus `d/(d,q)=G E`;
- dyadic normalized lengths `U~V/(H J)` and `Y<<N/(g A V)`;
- outer-cell trivial size `N L/(g A H J)` after the single `log k` weight.

---

## 2. External sources independently inspected

### 2.1 Murty–Vatwani Möbius progression input

Project text: `outputs/G238/sources/murty_vatwani_chowla.txt`  
SHA-256: `3fcda2c3e936d66ae4280565d9fc0783b6a41a21f2a721dfc15c872fe28acf61`.

M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111–123.

Checked the primary statements used by Route171:

- printed p.114: for every fixed `K`, uniformly for `q <= (log x)^K` and all residue classes, a Möbius progression estimate `<< x exp(-c_K sqrt(log x))`;
- printed p.115, Proposition 3: maximal all-residue Möbius Bombieri–Vinogradov up to `sqrt(x)/log^B x`.

This was used only to confirm why G434 starts outside the one-dimensional theorem range.

### 2.2 Fouvry–Radziwiłł

Primary TeX: `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`  
SHA-256: `6206814742ed079d75742556d0a214f3e8db97419aa813d4c0cb4e6acb052cb7`.

Title: *Level of distribution of unbalanced convolutions*.

Independently inspected:

- their formal Siegel–Walfisz sequence definition;
- product discrepancy `E(alpha,beta,M,N,q,a)` and modulus sum `Delta`;
- Theorem `Generalresult`;
- Proposition `pr:prep` giving arbitrary-log product-progression discrepancy in three exponent regimes;
- proof discussion after `Generalresult`, especially the Cauchy/Poisson/Kloosterman and spectral-diagonal issues.

Crucial literal hypothesis: `Generalresult` takes one fixed integer residue `1<=|a|<=X/3`, with `X=MN`; the smoother main corollaries have similarly restrictive fixed-`a` ranges.

### 2.3 Wright 2026

Primary TeX: `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`  
SHA-256: `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`.

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177.

Inspected:

- Theorem `BCimprovement`, which improves Bettin–Chandee when the denominator has a fixed factor `R`;
- Corollary `cor1.1.5`, improving the Fouvry–Radziwiłł exponent ranges but retaining `|a|<=X/12` in the broad-residue cases;
- Theorem `dispthm`, whose general dispersion form retains `|a|<=X/3`.

### 2.4 Classical multiplicative large sieve benchmark

Cached cross-check: `literature/nguyen_2308.06839/main.tex`  
SHA-256: `905b4b542e4e75357368205e56856ecf7fc1ad60242fd977f19f753a2ec589ab`.

The standard primitive-character multiplicative large sieve is used there in the familiar `Q^2+N` form; the exact two-factor application gives

`(1/Q)(Q^2+M)^(1/2)(Q^2+N)^(1/2) X^(1/2+eps)`.

This agrees with the standard Iwaniec–Kowalski Theorem 7.13 interface. It was used only as a no-go benchmark, not as a positive imported Goldbach lemma.

---

## 3. Exact normalized algebra derived

Freeze one hostile-certified Route171 outer state. The exact equation is

`E k + A0 J n u = C`, `C=N/(g F H)`.

Set `B=A0 J`. Then

`E k + B u n = C`.

The signs not frozen into outer constants are

`mu(E) mu(n) mu(u)`

(and fixed `mu(F)mu(J)` factors). Therefore the literal reduced product congruence is

`B u n == C (mod E)`.

Because Route171 gives `(E,A0 n C)=1` and the live equation forces the other required reductions, the product residue is reduced.

On `v~V`:

`U~V/(H J)`, `Y<<N/(g A V)`.

Since `A=F A0`,

`B U Y ~ (A0 J)*(V/(H J))*(N/(g F A0 V)) = N/(g F H)=C`.

Physical positivity `k>=1` gives the strict inequality `Bun<C` for every supported tuple.

This strict endpoint inequality became the key theorem-interface test below.

---

## 4. Dyadic signed cell and Abel normalization

After dyadic localization `E~Q`, `u~U`, `n~Y`, and retaining the inherited interval/coprimality cuts in a weight `W`, the live sum is

`sum_{E~Q} mu(E) sum_{u,n; E|(C-Bun)} mu(u)mu(n) W(E,u,n) log((C-Bun)/E)`.

As already certified in Route171, `log k` is monotone/smooth enough for Abel summation at cost `O(log N)`. The unlogged cell therefore has natural scale `UY`, corresponding after outer normalization to `N/(g A H J)`.

No family-count factor `Q` may simply be appended: for one `E` a product congruence has density `1/E`, and across `E~Q` the raw coherent scale is again `UY`. Conversely, one may not replace the `E` family by `tau(C-Bun)` because that discards the requested sign.

---

## 5. Dispersion in `E`

Defined

`T_E = sum_{u~U,n~Y; Bun=C mod E} mu(u)mu(n)W_E(u,n)`.

Kept `mu(E)` until Cauchy:

`|sum_E mu(E)T_E|^2 <= Q sum_E |T_E|^2`.

Expanded the energy exactly. A pair contributes iff

`E | C-Bu1 n1` and `E | C-Bu2 n2`.

Subtracting gives

`E | u1 n1-u2 n2`

because `(B,E)=1`. Thus

`E | gcd(C-Bu1n1, u1n1-u2n2)`.

All four internal signs `mu(u1)mu(n1)mu(u2)mu(n2)` remain inside this energy.

Sufficient theorem calculation:

If for every fixed `A`

`sum_{E~Q}|T_E|^2 << (UY)^2/(Q L^(2A))`,

then E-Cauchy gives `UY L^-A`. Requesting two spare powers after replacing `A` by `A+2` absorbs the single Abel `L` and the fixed `loglog(N)^O(1)` outer ledgers.

This became target `(G434-E)` / `(T-A)` in RESULT.

---

## 6. Dispersion in `n`

Defined

`R_n = sum_{E~Q} mu(E) sum_{u~U; Bun=C mod E} mu(u) W_{E,n}(u)`.

Kept `mu(n)` until Cauchy:

`|sum_n mu(n)R_n|^2 <= Y sum_n |R_n|^2`.

Expanded two copies. For `E1,E2,u1,u2`, the simultaneous congruences are

`B u1 n = C (mod E1)`,
`B u2 n = C (mod E2)`.

Let `h=(E1,E2)`. Reducedness lets us cancel `B n` modulo `h`, giving the necessary and sufficient compatibility

`u1 == u2 (mod h)`.

When compatible, CRT gives one reduced class for `n` modulo `[E1,E2]`.

Therefore the expanded signed pair-family keeps

`mu(E1)mu(E2)mu(u1)mu(u2)`

and has the exact gcd coupling `u1=u2 mod (E1,E2)`.

Sufficient theorem:

`sum_{n~Y}|R_n|^2 << U^2 Y L^(-2A)`.

Then n-Cauchy gives `UY L^-A`.

### Finite checker

First attempt used `sympy` and failed because that module is unavailable in the Local Shell Python environment. It did not modify project files.

Re-ran a stdlib-only exact checker. It enumerated admissible small `C,B,E1,E2,u1,u2` and directly searched one full CRT period for `n`. Output:

`CRT compatibility cases 176259`

with no assertion failures. Thus `u1=u2 mod gcd(E1,E2)` was verified on 176,259 finite states.

The same stdlib checker verified

`sum_{d|x} mu(d) log(x/d)=Lambda(x)`

for every `2<=x<200`.

These finite checks support the algebra only; they are not evidence for the infinite energy estimates.

---

## 7. Fouvry–Radziwiłł theorem test

This was the most promising black-box test because the G434 core is literally a two-factor product progression.

To make the residue fixed, scale the second product variable:

`m=u`, `n'=B n`.

Then the congruence is

`m n' == C (mod E)`.

So the fixed integer residue would be exactly `a=C`.

But every supported tuple satisfies `mn'=Bun<C` because `Ek>=1`. On any dyadic product interval `X0<mn'<=2X0` that intersects the G434 support, one has `X0<C`. Fouvry–Radziwiłł `Generalresult` requires the fixed integer residue to satisfy `C<=X0/3`. Impossible.

This is stronger than saying merely `C~X0`: the residue lies beyond every positive product point.

Tried the obvious repair: replace `C` by a small residue representative `C-t_E E`. Rejected: `t_E` depends on `E`, whereas Fouvry–Radziwiłł average over moduli with one fixed integer `a`. Fixed adversarial Goldbach target also rules out target averaging.

Conclusion: theorem map **fails exactly at the fixed-residue hypothesis**.

---

## 8. Wright 2026 test

Wright improves the Kloosterman-fraction step for a denominator with a fixed factor and improves the Fouvry–Radziwiłł exponent ranges.

However:

- `cor1.1.5` still has `|a|<=X/12` in its broad-residue cases;
- `dispthm` still has `|a|<=X/3`.

G434 again has fixed `a=C>X` on every physical product block. Therefore the fixed-factor improvement does not attach to the literal G434 endpoint geometry.

No positive theorem was imported from Wright.

---

## 9. Multiplicative-character large-sieve test

For reduced `E`, character orthogonality factorizes the product condition into the two Möbius character sums.

An absolute first-moment use gives the standard benchmark

`sqrt(UY)/Q * sqrt((Q^2+U)(Q^2+Y)) * log^O(1)`.

This was rejected as a G434 solution because it pays the `E` family absolutely before exploiting `mu(E)`.

Then tested the legal ordering: preserve `mu(E)` to E-Cauchy, expand `sum|T_E|^2`, detect each product congruence by characters, and apply Cauchy in the character family. A one-sided classical large sieve plus `|sum_u mu(u)chi(u)|<=U` gives

`sum_E |T_E|^2 << U^2 (Q^2+Y)Y/Q * log^O(1)`.

The target is

`U^2 Y^2/(Q L^(2A))`.

The large-sieve bound has no negative logarithmic power even when `Q^2<<Y`, and the hostile G434 condition ensures the `Q^2` term cannot be discarded uniformly. Swapping `u,n` gives the same no-gain conclusion.

Therefore a simple product of two classical quadratic large-sieve estimates is not enough; a mixed signed fourth-moment/energy theorem is genuinely new input.

---

## 10. Complementary-divisor test

Exact switch:

`k=(C-Bun)/E`.

After switching, the sign is

`mu(E)=mu((C-Bun)/k)`.

Thus `mu(E)` does not become an independent `mu(k)` or other standard one-variable sequence.

Considered completing the E-divisor sum using

`sum_{E|x} mu(E) log(x/E)=Lambda(x)`.

Rejected as an illegal sectorwise completion. G434 contains only a dyadic live reduced-`E` sector; the Route127 gate uses the actual modulus `GE`, and the forced gcd/physical/pivotal restrictions are `E`-dependent. Completing to all divisors would mix already-deleted and still-live sectors and could create cancellation not justified by any estimate.

The full-divisor identity remains only a guardrail/check, not a transformation used in the result.

---

## 11. Target-divisor averaging test

From E-dispersion, `E` divides both a target shift and an off-diagonal product difference. But Route171 has `(E,C)=1`; there is no general `E|N` relation.

Therefore no averaging over divisors of the fixed target `N` appears for free. Paying possible `E` by `tau(C-Bun)` or forced target-gcd states by `tau(N)` violates the requested signed/reciprocal ledger and was not used.

---

## 12. Spectral/Kloosterman completion test

The Fouvry–Radziwiłł proof discussion was used as the closest primary description of the standard route. They note that in the tiny-factor regime, Cauchy then Poisson leads to Kloosterman sums with large product moduli and a naive Weil bound can fail to recover the trivial bound; spectral treatment has its own diagonal restriction. Their successful route uses Bettin–Chandee/DFI technology within a legal fixed-residue convolution setup.

G434's fixed endpoint residue prevents entry to that published setup. A separate direct completion after E-Cauchy turns the problem into a positive character/Kloosterman energy unless a theorem preserves the signed modulus pair. No audited Kuznetsov/DFI theorem was found matching the exact `mu(E1)mu(E2)` family in the CRT/gcd geometry derived above.

Thus the missing spectral interface was formulated as the signed energy target rather than as an ungrounded pointwise Kloosterman conjecture.

---

## 13. Final mathematical status before writing RESULT

Proved exact reductions:

1. `Ek+Bun=C` and `Bun=C mod E`.
2. `BUY~C`, with strict physical endpoint `Bun<C`.
3. E-energy off-diagonal `E | gcd(C-Bu1n1,u1n1-u2n2)`.
4. n-energy CRT compatibility `u1=u2 mod gcd(E1,E2)`.
5. sufficient energy targets `(T-A)` and `(T-B)`.

Refuted theorem attachments / no-go findings:

1. Fouvry–Radziwiłł literal beyond-root product-dispersion map: fixed residue too large.
2. Wright 2026 repair: same fixed-residue obstruction.
3. one-sided classical multiplicative large sieve after legal Cauchy: no arbitrary-log energy gain.
4. complementary divisor makes an independent Möbius variable: false.
5. sectorwise completion to `Lambda`: illegal.
6. free target-divisor (`E|N`) average: false.

Open:

- prove either signed energy target in a nonempty large-`E` Route171 sector;
- full H4 packet;
- Goldbach.

---

## 14. Output/freeze protocol

At this point only `outputs/G434/TRACE.md` and `outputs/G434/RESULT.md` have been created by this child. The next completion steps are:

1. inspect both files for consistency;
2. run `git diff --check -- outputs/G434`;
3. run secret scan scoped to `outputs/G434`;
4. inspect scoped git status/write set;
5. freeze `RESULT.md` and compute SHA-256;
6. do not edit RESULT after hashing;
7. call LWS `child-complete goldbach-g434-260830 --completion-ref <RESULT_SHA>`;
8. mark Goal plan/session complete.

No Lean/lake and no push.

## 15. RESULT freeze and scoped validation

`RESULT.md` was frozen after the substantive audit. Final SHA-256:

`ce3a4dc25928e3df13c0c4476ded9897cd37f285b48e60475bb8fe5d646d3184`

Validation performed after the freeze:

- `git diff --check -- outputs/G434`: passed with no output;
- `git status --short -- outputs/G434`: only the owned untracked directory `outputs/G434/` containing `RESULT.md` and `TRACE.md`;
- scoped secret scan `outputs/G434/*.md`: no findings;
- no files outside `outputs/G434` were created/modified by the G434 child;
- no Lean/lake; no push.

`RESULT.md` is not to be edited after the above hash.

## 16. Durable-completion reconciliation

Attempted the requested command

`child-complete goldbach-g434-260830 --completion-ref ce3a4dc25928e3df13c0c4476ded9897cd37f285b48e60475bb8fe5d646d3184`.

LWS rejected it with `child is already completed with a different completion_ref`. I then inspected the durable registry rather than overwriting terminal state. The registry shows that, while this bound logical session was still active, the parent project closeout marked G434 completed/superseded at timestamp `1788107236.2751355` with completion reference

`superseded:file:synthesis/PROJECT_CLOSEOUT_LEDGER_2026-08-31.md#sha256=29383674e7d9aadd69a5a1ef82373bf1aae7d171cb337d08bc21d7c6a37cd77e`.

The durable task row is `COMPLETED` and remains bound to this logical session `s_91d9d418fb34d2d22377deb4`. Because LWS terminal completion is intentionally immutable/idempotent, I did **not** rewrite that parent closeout record. The frozen G434 research artifact therefore has its own RESULT SHA-256 above, while the already-terminal durable task retains the parent project's explicit `superseded:` completion reference.

This is an operational reconciliation, not a mathematical change. `RESULT.md` remains frozen and unchanged. The final steps are to finish the Goal plan/logical session and report both hashes/state accurately.
