# G465 TRACE — balanced weighted Type-III reciprocal theorem attack beyond 9/16

Date: 2026-08-30
Durable child: `goldbach-g465-260830`
Logical session: `s_8281c659db286d3b87afae04`

## 0. Scope / protocol

Task: start from G451's asymmetric-Vaughan negative certificate and attack the unavoidable balanced Type-III reciprocal cell on the actual squarefree-composite `q~N^(1/2)` family, with fixed adversarial Goldbach target and fixed material numerator/frequency layer. Test Bourgain–Garaev multilinear inverse sums, Bettin–Chandee/Wright regroupings, dense-divisibility decompositions, and recent complete-Kloosterman bilinear technology after a legal completion. Seek a fixed-power strip beyond `beta=9/16`; otherwise isolate the weakest genuinely new theorem needed.

The task packet was UTF-16-ish/truncated-by-one-byte and was decoded explicitly. It imposed no sibling-blindness fence. `00_RESEARCH_PROTOCOL.md` was read first. All project writes are confined to `outputs/G465`. No Lean/lake. No push.

Goldbach remains OPEN throughout.

## 1. Starting geometry imported from G451

Read `outputs/G451/RESULT.md` and `TRACE.md` as explicitly requested by G465.

Write

`Q=N^(1/2)`, `P=N^beta`, `9/16<beta<7/12`, `H=P/Q`.

The asymmetric Vaughan choice

`U=P^(2/5)`, `V=P^(5/8)`

removes the old forced symmetric Type-II endpoint but leaves in

`mu_{<=U} * Lambda_{<=V} * 1`

the unavoidable balanced cell

`d ~ ell ~ k ~ X := P^(1/3)`.

On each primitive numerator/frequency descent layer its reciprocal phase is

`T_q(K) = sum_{d,ell,k~X} a_d b_ell c_k e_q(K overline{d ell k})`,

where the actual arithmetic coefficients are divisor/log bounded (`mu`, `Lambda`, and a smooth/1 coefficient), `(d ell k,q)=1`, `q~Q` is squarefree composite in the target family, and `K` is fixed and primitive modulo the descended modulus.

Any bilinear grouping is `X x X^2 = P^(1/3) x P^(2/3)`. G451's Irving shadow is

`Q^(5/4) P^(2/3)`.

Its `N` exponent is `5/8+2 beta/3`; it is exactly 1 at `beta=9/16` and is `73/72` at `beta=7/12`. Thus an extra `P^{-eta}` over this shadow reaches

`beta < 9/(16-24 eta)`;

any fixed `eta>0` opens a strip, and `eta>1/42` reaches the hostile top.

## 2. Primary-source ledger

Child-local primary/source copies under `outputs/G465/sources`:

1. Bourgain–Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums* (arXiv source underlying arXiv:1211.4184), SHA-256
   `47e6937d6b75d7ed5a0652929af65a87d37d9f667b67939a097c58cc95d76b82`.
2. Bourgain–Garaev, *Kloosterman sums in residue rings* (arXiv:1309.1124 source), SHA-256
   `f357df07ff019761adbbe971a72851c8c6059eccf3f8b2967fb0bfa0273e0eac`.
3. Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, current arXiv source fetched directly from arXiv under `wright_v2/`; theorem-source SHA-256
   `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`.
4. Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311 current source fetched directly from arXiv; `main.tex` SHA-256
   `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.
5. Bettin–Chandee primary TeX and Polymath arXiv:1402.0811 source were copied child-locally for the regrouping/dense-divisibility comparisons.

## 3. Bourgain–Garaev: sharpened interface diagnosis

### 3.1 Prime-field genuine multilinear theorem

The prime-field theorem labelled `thm:Kloost 1/2` is genuinely of the desired shape:

`sum alpha_1(x_1)...alpha_n(x_n) e_p(a x_1^{-1}...x_n^{-1})`

for intervals `I_i`, with bounded individual coefficients, provided the product of interval lengths exceeds `p^(1/2+epsilon)`. For `n=3`, our product length is `P=Q^(2 beta)`, comfortably above `Q^(1/2+epsilon)`.

Fatal points:

1. the theorem assumes **prime modulus**, while G465 needs the full squarefree-composite `q~Q` family;
2. its saving is only existential `q^{-delta(epsilon,3)}`.

If one ignored the first problem and summed a pointwise `q^{-delta}` trilinear saving over all `q~Q`, then

`Q P Q^{-delta} < N`

requires

`delta > 2 beta - 1`,

namely `delta>1/8` already at the old wall and `delta>1/6` at `beta=7/12`. The source theorem does not provide such a quantitative lower bound.

### 3.2 Arbitrary-modulus Bourgain lemma: projection is not the real blocker

The residue-ring paper quotes Bourgain's arbitrary-modulus multilinear lemma `lem:B2`: for each fixed `gamma>0` there exist `epsilon(gamma)>0`, `tau(gamma)>0`, and a theorem-selected integer `k=k(gamma)`, for unweighted sets `A_1,...,A_k subset Z_q` satisfying

- `|A_i|>q^gamma`, and
- for every divisor `q_1|q`, `q_1>q^epsilon`, every residue fiber has size `<q_1^{-gamma}|A_i|`,

one gets an existential `q^{-tau}` product-set exponential saving.

G465 sharpens G451 here: **the projection condition itself is compatible with the balanced interval-inverse sets.** If `I` is an interval of length `X=Q^theta`, `theta=2 beta/3 in (3/8,7/18)`, then inversion is a bijection on units and a fiber modulo `q_1` corresponds to one ordinary residue class modulo `q_1`. Hence

`#fiber <= X/q_1 + 1`.

After the usual `q^{o(1)}` loss from coprimality (and similarly for the prime support), for any fixed `gamma<theta` and all sufficiently large `Q` this meets the required non-concentration on every `q_1>Q^epsilon`. Thus dense projection is not the decisive failure.

The genuine failures are stronger:

- `k` is theorem-selected and is not asserted to equal the required **three** factors;
- the lemma is stated for unweighted sets, while the exact cell has `mu`/`Lambda` weights (these weights can be partly reduced to set pieces, but not enough to repair the factor-count theorem);
- the saving `tau(gamma)` is existential. A direct three-factor pointwise route would need at least `tau>2 beta-1`, not merely some unspecified positive value.

A higher-order Heath–Brown identity does not certify the missing interface: the source gives no relation between theorem-selected `k(gamma)` and factor lengths/weights that guarantees all factors remain `>q^gamma` with the required arithmetic coefficients.

### 3.3 Explicit arbitrary-modulus bilinear theorem

If two balanced factors are collapsed, Bourgain–Garaev's explicit arbitrary-modulus Karatsuba-range theorem returns the already-audited G451 estimate

`sum_{q~Q}|T_q(K)| << N^(1/2+11 beta/12+o(1))`,

nontrivial only for `beta<6/11<9/16`. Thus the explicit theorem is quantitatively below the target.

## 4. Dense-divisibility decomposition: not available for the full family

Squarefree composite does **not** imply densely divisible. A robust counterfamily is

`q=p_1 p_2`, with `p_1,p_2 ~ Q^(1/2)` primes.

Such `q` have divisor exponents only near `0,1/2,1`; they have no divisor near the `Q^(1/3)`-type scale required by a generic Type-III factorization. This semiprime family has polynomial cardinality (only logarithmic density loss), so it cannot be discarded in a fixed-power theorem merely because it is not densely divisible.

Even on a densely-divisible subfamily, the Polymath/Zhang Type-III modulus scale does not overlap the present geometry. In terms of the convolution length `P`,

`Q=P^(1/(2 beta)) in (P^(6/7),P^(8/9))`,

whereas the cited Polymath Type-III theorem has modulus at most `P^(2/3+o(1))` and special modulus support. Thus dense divisibility does not open a G465 strip.

## 5. Bettin–Chandee and the stronger Wright fixed-R test

G451 already checked the natural `R=1` Bettin–Chandee collapse; after material-frequency restoration it gives

`P^(19/20)Q + P Q^(7/8)`,

with the second term exactly critical at `beta=9/16`.

G465 tested a more faithful use of the third balanced factor via additive reciprocity.

For `x=d ell k`, exactly

`e_q(N h overline{x}) = e(-N h overline{q}/x) * e(N h/(q x))`.

The correction `e(Nh/(q x))` has bounded normalized derivatives on the dyadic box because `N H/(Q P)~1`; standard smooth tensor separation costs only `N^{o(1)}`. Fix `k~X` and map Wright's theorem as

- Wright `m = q`, so `M_W=Q` and the `mu(q)` coefficient remains inside the arbitrary outer sequence;
- Wright `n=d ell`, so `N_W=P^(2/3)`;
- Wright frequency `a=h`, so `A_W=H=P/Q`;
- fixed denominator factor `R_W=k~P^(1/3)`;
- `vartheta=-N`.

This is literal after smooth separation: `(q,d ell k)=1` is the theorem coprimality, `M_W << N_W^2` holds in the entire target strip, and `R_W << M_W^A` is harmless.

The theorem factor

`(1+|vartheta| A_W/(M_W N_W))^(1/4)`

is of size `P^(1/12)`, not 1. Using the exact L2 norms, summing the fixed-`k` estimate over `k~X`, and restoring the Route125 Poisson factor `H^{-1}` gives the five monomials

`Q P^(13/12)`,
`Q^(3/4) P^(31/24)`,
`Q^(23/20) P^(29/30)`,
`Q^(19/20) P^(67/60)`,
`Q^(1/2) P^(17/12)`.

Their `N` exponents are respectively

`1/2+13 beta/12`,
`3/8+31 beta/24`,
`23/40+29 beta/30`,
`19/40+67 beta/60`,
`1/4+17 beta/12`.

At `beta=9/16` these are

`71/64, 141/128, 179/160, 353/320, 67/64`.

Thus **every term already exceeds 1 at the old wall**; the least bad is still `67/64`. At `beta=7/12` the least bad is `155/144`. The alternate balanced assignment with a `P^(2/3)` fixed `R` is worse. Therefore Wright's genuine fixed-factor improvement does not open any substrip.

## 6. Current complete-Kloosterman technology after legal completion

Blomer–Pascadi arXiv:2607.24311 proves new bilinear bounds for complete Kloosterman sums for **all moduli**. The balanced theorem saves `c^{-1/32}` at square-root length, and the paper gives a general unequal-length theorem

`sum alpha_m beta_n S(a m,n;c) << ||alpha|| ||beta|| c^(1+o(1)) H(M,N,c)`

for coefficients supported on ordinary integer intervals.

### 6.1 Exact completion

Complete one smooth balanced factor `k~X` modulo a fixed `q`. With `A=K overline{d ell}`, Poisson completion gives schematically

`sum_{k~X} c(k)e_q(A overline{k})`
` = q^{-1} sum_h chat(h/q) S(h,A;q)`,

with effective dual length

`Z=q/X`.

This completion is legal. The problem is what it produces: after collapsing `n=d ell~X^2`, the Kloosterman argument contains

`K overline{n} (mod q)`,

so the coefficient is supported on a **modular inverse image of a short product interval**, not on an ordinary interval in the Kloosterman argument. Blomer–Pascadi's theorem does not state an arbitrary-subset version of this form. Covering the inverse image by ordinary intervals loses a positive power and is not a legal free reduction.

### 6.2 Optimistic exponent test still fails

To make the test maximally favorable, ignore that interface failure and pretend the inverse-product support is an ordinary interval of length `M=X^2`. Pair it with the dual interval `N=Z=q/X`. Put

`X=q^theta`, `theta=2 beta/3`.

Then `M=q^(2theta)`, `N=q^(1-theta)`. The completion prefactor and L2 norms imply that, relative to the original `X^3` trivial Type-III size, the pre-`H` exponent is

`1/2 - 3 theta/2`.

Substituting these lengths in Blomer–Pascadi's exact general `H(M,N,q)`, the binding positive term is

`q^(-2/9+5 theta/6)`.

Hence even under the fake-interval advantage the final ratio to the original trivial size is

`q^(5/18-2 theta/3+o(1))`
` = q^((5-8 beta)/18+o(1))`.

This is **larger than 1 throughout the whole G465 strip**. Exact endpoints:

- `beta=9/16`: loss `q^(1/36)`;
- `beta=7/12`: loss `q^(1/54)`.

Therefore the current all-modulus complete-Kloosterman theorem fails twice: first at the literal interval interface, and even after granting that interface for free, at the exponent level.

Full completion of all three short factors is still less competitive: generic square-root complete-sum control is too expensive because each original factor has length below `q^(1/2)`.

## 7. Weakest genuinely new theorem isolated

No audited theorem opens a nonempty `beta>9/16` strip.

The cleanest sufficient new input is a genuine weighted three-factor theorem on the actual primitive squarefree-composite modulus family which improves the Irving bilinear shadow by any fixed power of `P`:

`sum_{q~Q, q squarefree composite} |T_q(K)|`
` << N^o(1) Q^(5/4) P^(2/3) P^(-eta)`

uniformly for primitive fixed `K` and divisor/log-bounded balanced coefficients, with `eta>0`.

This is deliberately stronger than a signed-q theorem but has the cleanest interface. It gives

`5/8 + beta(2/3-eta) < 1`,

hence

`beta < 9/(16-24 eta)`.

So:

- every fixed `eta>0` opens a nonempty strip immediately beyond `9/16`;
- `eta=1/100` reaches `beta<225/394`;
- `eta=1/84` reaches `beta<63/110`;
- `eta>1/42` reaches the full hostile top `7/12`.

A cruder pointwise theorem `|T_q(K)|<<P q^{-delta}` would need `delta>2 beta-1`, i.e. `>1/8` at the wall and `>1/6` at the top, so that is substantially stronger than the genuinely needed `P^{-eta}` augmentation of the existing averaged shadow.

A theorem preserving the signed `mu(q)` and/or the full `h` family before absolute values could be weaker still; that is a different joint signed target of the Route198/G452 type and is not supplied by any theorem audited here.

## 8. Reproducibility

`outputs/G465/checker.py` verifies with exact rational arithmetic:

- all five Wright exponents and the `67/64` wall obstruction;
- the `155/144` hostile-top Wright obstruction;
- the optimistic Blomer–Pascadi completion losses `q^(1/36)` and `q^(1/54)`;
- direct pointwise q-saving thresholds `1/8` and `1/6`;
- the exact `beta<9/(16-24 eta)` theorem-target formula and `eta=1/42 -> 7/12`.

Checker status: PASS.

## 9. Classification

- G451 balanced Type-III cell: **accepted starting geometry / negative certificate**.
- Bourgain–Garaev prime-field theorem: **literature; right phase, wrong modulus family and nonquantitative saving**.
- Bourgain arbitrary-modulus projection condition: **not a fatal obstruction for interval inverses; factor-count/weight/quantitative interface remains fatal**.
- dense-divisibility: **not forced by squarefree composite q; modulus-scale mismatch remains even on dense subfamilies**.
- Bettin–Chandee: **no new strip**.
- Wright fixed-R reciprocal regrouping: **literal new mapping tested; quantitatively fails already at 9/16**.
- Blomer–Pascadi 2026 all-modulus complete-Kloosterman technology: **legal completion found, but inverse-support interface mismatch; optimistic interval replacement still quantitatively fails**.
- fixed-power `beta>9/16` deletion: **NOT OBTAINED**.
- new theorem target: **isolated precisely**.
- Goldbach: **OPEN**.

## 10. Freeze / final validation

- checker.py: PASS.
- Secret scan under outputs/G465: no findings.
- git diff --check -- outputs/G465: clean.
- Frozen RESULT.md SHA-256: 8b7ead5778a21d08bde8c677ab245c239d27415cdf579cee8222e19a9bbadf7f.
- RESULT.md set read-only; sidecar RESULT.sha256 created.
- RESULT is not edited after this boundary.
- All project writes are under outputs/G465.
- No Lean/lake. No push.

Goldbach remains OPEN.
