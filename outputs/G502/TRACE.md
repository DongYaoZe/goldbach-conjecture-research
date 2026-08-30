# G502 TRACE — blind hostile duplicate of the fixed-residual Irving extension

## Durable execution / blindness fence

- Durable child: `goldbach-g502-260830`.
- Logical session: `s_7fdf5f83933136b314dedb5a`.
- Active run: `r_45c93bbfdd54d6e2e1013f51`.
- Goal plan: `3e7b9fefad3c4838a500e9699e04c3b2`.
- Bound successfully with `lws child-bind-session`.
- Task packet was UTF-8 with BOM/CR bytes and was decoded read-only.
- Before the provisional freeze I did **not** open `outputs/G486/RESULT.md`, `outputs/G486/TRACE.md`, Parent Route217, or Parent Route220. A synthesis text search explicitly filtered Route217/220 before content matching.
- No Lean/lake command and no push.

## Inputs read before provisional freeze

1. `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
2. `tasks/G502.md` (decoded read-only).
3. `synthesis/PARENT_ROUTE_205_factorable_modulus_Irving_candidate.md`, SHA-256 `3178364aef9fd62da2f2e5dba5c7b01dcb081b6bba441c4d52023b21c389a5d6`.
4. `synthesis/PARENT_ROUTE_213_main_giant_prime_tiny_residual_deficit_map.md`, SHA-256 `27d258e8bef74d3d51aee927c6ae5d85c900b9e50425516dbe3ee24e19cd3e20`.
5. Irving primary source, A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2 (29 Jan 2013). Cached primary PDF SHA-256 `e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`; extracted text SHA-256 `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.

Primary-source pages checked directly in the PDF:

- PDF p.2: Theorem 1.3,
  `sum_{q~Q}|S_q(a;x)| << (1+a/(xQ))^(1/2)(Q^(1/2)x^(11/8)+Q^(7/6)x^(2/3))(aQ)^eps`, for `Q^(1/2)<=x<=Q^(4/3)`.
- PDF p.6: Lemma 3.2, for **any integer a>0 and any L,M,Q>=1**,
  `sum_{q~Q}|W_{a,q}| << (1+a/(LMQ))^(1/2)(Q L M^(1/2)+Q^(1/2)L^(5/4)M^(3/2))(aQ)^eps`.
  There is no `L,M<=Q` hypothesis here.
- PDF p.10: Lemma 3.3 and Lemma 3.4; Type I has the pointwise gcd-sensitive estimate and the averaged max/fixed-numerator forms. Same page starts the Vaughan reduction, with `U=V<=x^(1/3)`, Type I reducible to `L<=U`, Type II `U<=L<=x/U`, divisor-bounded coefficients, and Fourier removal of the hyperbolic `lm~x` condition.
- PDF pp.12–13: proof of Theorem 1.3 from Lemmas 3.2/3.4; for ordinary fixed numerator it balances `QxU^(-1/2)` against `Q^(3/2)U` with `U=min(x^(1/3),Q^(-1/3)x^(2/3))`.

## Parent geometry reconstructed independently

Route205 leaves the exact giant-prime/tiny-residual complement

`q_phys = p r ~ N^(1/2)`, `P = N^beta`, `9/16 < beta < 7/12`,

with residual scale `R=N^rho`, `0<=rho<=lambda=2beta-1`, and giant prime scale

`X = N^(1/2-rho)`.

After Route205 additive reciprocity, the grouped Type-III product `n~P` is the Irving modulus. For one fixed nonzero material frequency, the arithmetic phase is of the form

`e_n(-K * overline(r p))`,

with `K` fixed while `n` varies. The smooth Archimedean reciprocity factor is inherited separately. The material frequency length is

`H ~ N^(beta-1/2)`,

and the Route125/205 Poisson prefactor is `H^(-1)` at power scale.

The hostile question is whether the prime structure of the giant factor `p` can be exploited **while keeping the fixed physical residual r inside Irving's Vaughan proof**.

## Exact fixed-r theorem-facing setup

Fix one exact residual `r~R` and one material frequency `h!=0`. Put

- Irving modulus scale: `Q_I = P=N^beta`;
- prime-variable scale: `x=X=N^(1/2-rho)`;
- fixed numerator: `a=|K|` (negative `K` is handled by conjugation);
- phase: `e_n(K overline(r p))` up to sign.

The physical support gives `(rp,n)=1`.

The crucial architecture is asymmetric across Vaughan types.

### Type II: absorb r into the arbitrary coefficient variable

Write a Vaughan Type-II block as `p=lm`, `LM~X`, with arbitrary divisor-bounded coefficient arrays. Orient the larger original Vaughan factor as `L`, so after symmetry

`X^(1/2) <= L <= X/U`, `M~X/L`.

Set `l'=r l`. Then the phase is literally

`e_n(K overline(l' m))`.

The new `l'` coefficient is the old coefficient on multiples of `r` and zero elsewhere. This is a legal arbitrary coefficient sequence for Irving Lemma 3.2. Its dyadic ambient length is `rL`; sparsity is allowed. The `m`-coefficient remains arbitrary. Coprimality becomes exactly `(l'm,n)=1`.

Lemma 3.2 therefore gives, uniformly for fixed `r`,

`T_II(r) << C_K N^o(1) [ P r L M^(1/2) + P^(1/2)(rL)^(5/4)M^(3/2) ]`,

where

`C_K=(1+|K|/(rLM P))^(1/2)=(1+|K|/(rXP))^(1/2)`.

Using `M~X/L` and the oriented range:

- first branch increases with `L` and is at most `P r X U^(-1/2)`;
- second branch decreases with `L` and is at most `P^(1/2) r^(5/4) X^(11/8)`.

### Type I: do **not** absorb r into the length

If one reindexed `l'=rl` also in Type I, Lemma 3.4 would pay an unnecessary factor `r`. Instead keep the original `L`-length and use Irving's Type-I proof pointwise.

For each Irving modulus `n`, because `(r l,n)=1`, the inner reciprocal-m sum has numerator congruent to `K overline(rl) mod n`. Lemma 3.3 depends on this numerator only through its gcd with `n`, and

`(K overline(rl),n)=(K,n)`.

Thus

`|W_n| << [ (K,n)(LM/P + L) + P^(1/2)L ] P^o(1)`

on `n~P`. The standard identity `(K,n)=sum_{d|(K,n)} phi(d)` gives

`sum_{n~P}(K,n) <= 3 P tau(K) = P N^o(1)`

because only divisors `d<=2P` can occur in a multiple `n~P`. Therefore the same averaged Type-I size as Lemma 3.4 survives **without a polynomial r-loss**:

`T_I(r) << N^o(1) [ X + P^(3/2) U ]`.

On primitive-numerator layers this also follows immediately from the literal max-over-residue statement of Lemma 3.4. The gcd summation above shows that no primitive-numerator assumption is actually needed for this Type-I extension.

This resolves the main numerator legality issue without averaging the Goldbach target.

## Vaughan cutoff and source legality

Balance the first Type-II branch with the second Type-I branch:

`P r X U^(-1/2) = P^(3/2) U`.

Hence choose

`U=(rX)^(2/3)P^(-1/3)`.

But `rX~N^(1/2)`, so at exponent scale

`U=N^((1-beta)/3)`,

independent of `rho`.

Irving requires `U<=X^(1/3)`. This is equivalent to

`r^2 X <= P`, i.e. `rho <= beta-1/2`.

Throughout the claimed window

`rho < (4-7beta)/6 < beta-1/2`,

since the gap at the upper claimed rho surface is `(13beta-7)/6>0` for `beta>9/16`. Thus Vaughan legality holds with a fixed positive margin on fixed-margin cells. `U>=1` because `beta<1`, and `U^2<=X` follows from the stronger `U<=X^(1/3)`.

Unlike Lemma 3.1, Irving Lemma 3.2 is stated for arbitrary positive `L,M,Q`; there is no hidden `rL<=P` requirement.

## Fixed-r bound after cutoff optimization

With the displayed U,

`P r X U^(-1/2) = P^(3/2)U = P^(7/6)(rX)^(2/3)`.

Thus for one exact residual r,

`T_r << N^o(1) [ P^(7/6)(rX)^(2/3) + P^(1/2)r^(5/4)X^(11/8) + X + P X^(1/2) ]`.

The last term is the prime-power removal after summing the Irving modulus family. Divisor-bounded Vaughan coefficients and log weights cost only `N^o(1)`.

## Residual-family restoration

The giant prime in Route205 is unique, so `q_phys=pr` is a one-count factorization. Restore `r~R` by the triangle inequality only after the fixed-r estimate. This deliberately discards the signed Mobius/kappa cancellation, with an **explicit** cost

`sum_{r~R}|kappa(r)| <= R N^o(1)`.

No stronger residual cancellation is assumed.

Since `rX~N^(1/2)`, the restored exponents are

1. balanced Type-II/Type-I branch:
   `E_A = 7beta/6 + 1/3 + rho`;
2. second Lemma-3.2 branch:
   `E_B = beta/2 + 11/16 + 7rho/8`;
3. prime powers:
   `E_pp = beta + 1/4 + rho/2`;
4. the `X` Type-I term restores to exponent `1/2`.

Moreover

`E_A-E_B = 2beta/3 - 17/48 + rho/8 > 0`

throughout `beta>9/16`, and

`E_A-E_pp = beta/6 + 1/12 + rho/2 > 0`.

Therefore `E_A` is the binding exponent on the target region.

The exact power-saving condition is

`7beta/6 + 1/3 + rho < 1`,

namely

`rho < (4-7beta)/6`.

This region is nonempty exactly for `beta<4/7`. Intersecting with the post-Route205 domain gives

`9/16 < beta < 4/7`, `0 <= rho < (4-7beta)/6`.

The claimed rho upper bound also lies strictly inside the Route205 complement condition `rho<=2beta-1` for `beta>9/16`.

At the critical surfaces `beta=4/7,rho=0` or `rho=(4-7beta)/6`, `E_A=1`; no equality collar is obtained from the cited source. Only fixed-positive-margin cells are certified.

## Material frequency, conductor, smooth weights, fixed target

For Route205 material frequencies, `|K| <= N^(beta+1/2+o(1))`. Since

`r X P ~ N^(beta+1/2)`,

Lemma 3.2's conductor factor is `N^o(1)` uniformly across the complete material-frequency family.

The number of material frequencies is `H=N^(beta-1/2+o(1))`; restoring them is cancelled by the inherited Route125/205 Poisson factor `H^(-1)`. This is not an average over the fixed adversarial Goldbach target `N`.

Route205 already supplies the controlled smooth/Mellin/Fourier separation and bounded-variation removal of the Archimedean reciprocity factor. For fixed r, the additional prime smooth weight is handled by the same Abel/partial-summation mechanism used by Irving. The claim is only for this controlled Route125/205 weight class, not for arbitrary unspecified nonseparable weights.

## Coprimality and prime powers

- Original support `(rp,n)=1` becomes exactly the inverse-domain condition in both Type I and II.
- Sparse reindexing `l'=rl` preserves `(l'm,n)=1` literally.
- Vaughan coefficients are divisor bounded as stated by Irving and absorbed into `N^o(1)`.
- Prime powers contribute at most `X^(1/2+o(1))` per Irving modulus and exact residual; after both families are restored this is `N^(beta+1/4+rho/2+o(1))`, strictly below the binding branch.
- The physical squarefree condition/unique giant prime means `p` and r are distinct; counting all prime-power errors only enlarges the error and is safe.

## Zero/principal bookkeeping

This Irving/Vaughan argument is only for nonzero reciprocal phases (`h!=0`). The `h=0`/principal term is not fed to Lemma 3.2 or Theorem 1.3. Its treatment is inherited from the already separated Route125/Route205 zero/principal ledger. G502 therefore claims a theorem for the nonzero giant-prime/tiny-residual component, to be combined by the parent with the already-certified zero/principal component; it does not silently re-delete the zero mode.

## Independent pre-unblinding verdict

**PASS**, with strict scope guardrails.

The fixed physical residual can legally be retained inside Irving's Vaughan proof by using two different legal theorem attachments on the two Vaughan types:

- Type II: sparse reindex `l'=rl` and fixed-numerator Lemma 3.2;
- Type I: original L-length plus the gcd-sensitive Lemma-3.3/3.4 proof, avoiding a polynomial r penalty.

After exact residual-family and material-frequency restoration, the binding exponent is

`7beta/6 + 1/3 + rho`,

so the exact strict window is

`9/16 < beta < 4/7`, `0 <= rho < (4-7beta)/6`.

This is a component result on the Route205/213 giant-prime/tiny-residual nonzero core, not a whole Goldbach proof. Goldbach remains OPEN.

`PROVISIONAL.md` is to be frozen read-only before any G486/Route217/Route220 content is opened.

## Provisional freeze

`PROVISIONAL.md` was frozen read-only **before** any blinded artifact was opened.

- Frozen provisional SHA-256: `d55158c358738a1d238435aff0772498264af945ff86781d9f6ebe5a62da07b8`.
- Attributes after freeze: `ReadOnly, Archive`.

Only after this freeze was the blindness fence lifted.

## Post-freeze comparison with G486 / Route217 / Route220

Opened after the freeze:

- `outputs/G486/RESULT.md`, SHA-256 `77582a5a3c59c0f9aed77a16248fa06c7ec02d08e6d0ecf3037cf2b7a2792250`; its `RESULT.sha256` sidecar matches exactly.
- `outputs/G486/TRACE.md`, SHA-256 `23c8aa9e6cc0777d494a36abed51087aac3934d2c9c8e20cd7e1eb944fca476a`.
- `synthesis/PARENT_ROUTE_217_U1_tiny_residual_positive_interfaces.md`, SHA-256 `e60e0614d258427b04d6d3ddf383672626cedcbaf8b4534d6a34cdc14e1532f8`.
- `synthesis/PARENT_ROUTE_220_wave18_live_map.md`, SHA-256 `ed113e081716b1f7a9725cdc702c779fd4bee79837868144c10f5cd9716e514b`.

### Comparison result

G486 reaches the **same binding branch and the same window** by a different legal assignment of the fixed residual inside Vaughan:

- G486 Type II puts `r` into the *smaller* variable `M`, giving
  `r^(1/2) P X^(1/2)L^(1/2) + r^(3/2)P^(1/2)X^(3/2)L^(-1/4)`;
- G486 Type I puts `r` into the coefficient-bearing short variable, giving
  `rX+rP^(3/2)U`;
- its cutoff is `U=r^(-1/3)P^(-1/3)X^(2/3)`;
- one fixed-r packet is
  `r^(2/3)P^(7/6)X^(2/3)+r^(3/2)P^(1/2)X^(11/8)+rX`.

All of these formulas follow literally from Irving Lemmas 3.2/3.4 after the sparse reindexing. G486's cutoff is source-admissible on the claimed region:

- `U>=1` requires `rho<=(1-beta)/3`; at the claimed upper surface the spare margin is `(5beta-2)/6>0`;
- `U<=X^(1/3)` is automatic for `beta>1/2`, with exponent gap `(2beta-1)/6+2rho/3>0`;
- Lemma 3.2 has no `L,M<=P` restriction.

After the exact residual family is restored, G486's exponents are

`J1=7beta/6+1/3+rho`,

`J2=beta/2+11/16+9rho/8`,

`J3=1/2+rho`,

plus the separately audited prime-power exponent

`Jpp=beta+1/4+rho/2`.

The two nontrivial ceilings are

`rho<(4-7beta)/6` and `rho<(5-8beta)/18`.

They cross at `beta=7/13`, below the Route213 strip, so the first is binding for every `beta>9/16`. Thus G486's exact claimed window is correct.

### Independent strengthening discovered by G502

The blind derivation used another legal hybrid:

- absorb `r` into the **larger** Type-II variable;
- keep the original Type-I length and reopen Lemma 3.4's pointwise gcd proof, using `sum_{n~P}(K,n)<<P tau(K)`.

This gives the same binding `J1`, but improves the nonbinding branches to

`J2*=beta/2+11/16+7rho/8`,

`JI*=1/2`.

Therefore the post-freeze difference is not a flaw in G486. It is an optional strengthening of secondary terms. The decisive window is unchanged.

## Final hostile classification

**PASS. No repair is required for G486's claimed strict component window.**

The source/proof-level positive-cofactor extension is legal; the residual family, numerator, coprimality, Vaughan cutoffs, prime powers, controlled smooth weights, material frequencies, and fixed-target quantifiers all survive. Route217 and Route220 explicitly list G486 as awaiting a blind hostile duplicate/source audit; G502 supplies that duplicate.

Guardrails remain:

1. strict fixed-positive margins only; no equality/polylog theorem-boundary collar is created;
2. this is the Route205/213 **nonzero** giant-prime/tiny-residual component only;
3. zero/principal bookkeeping remains separately inherited;
4. the controlled Route125/205 weight class is required;
5. the rest of the Route205 complement and Goldbach remain open.

Goldbach remains OPEN.

## Final freeze / durable completion record

- `RESULT.md` frozen read-only SHA-256: `dab635e6b3ff2c4c322f581b10cfc881c73d7c4152a135408427c1ec8cf62228`.
- `RESULT.sha256` matches the frozen RESULT exactly.
- Frozen blind `PROVISIONAL.md` SHA-256 remains `d55158c358738a1d238435aff0772498264af945ff86781d9f6ebe5a62da07b8`.
- Exact output allowlist: `PROVISIONAL.md`, `RESULT.md`, `RESULT.sha256`, `TRACE.md` only.
- Strict UTF-8 validation: PASS.
- `git diff --check -- outputs/G502`: PASS.
- Secret scan on G502 markdown outputs: no findings.
- LWS `child-complete` succeeded for `goldbach-g502-260830` with completion ref `outputs/G502/RESULT.md#sha256=dab635e6b3ff2c4c322f581b10cfc881c73d7c4152a135408427c1ec8cf62228`.
- Durable task status: `completed`; legacy task state: `COMPLETED`.
