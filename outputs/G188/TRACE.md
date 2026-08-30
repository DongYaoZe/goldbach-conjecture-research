# G188 TRACE — hostile audit of arithmetic-anatomy patching beyond BC

Date: 2026-08-30  
Durable child: `goldbach-g188-260830`  
Logical session: `s_123d7d385de955b02d973e48`  
Active run at write time: `r_fdf86d8c5de9ae1f6ce96a24`

## 0. Scope and verdict discipline

Task: independently test whether splitting the Route088/089 high-high Möbius variables by smoothness, largest prime, prime/semiprime/near-prime/factor-rich anatomy can cover a **complete symmetric shell** beyond the Bettin–Chandee boundary `t=17/33`, while respecting Route093 zero-mode bookkeeping, factor-family aggregation, theorem coefficient hypotheses, and exact `N` powers.

This trace establishes a **negative certificate for the audited current-theorem patching strategy**, not an impossibility theorem and not a Goldbach proof. The crucial distinction is:

- a theorem may control an arithmetic subsector of the off-zero Poisson piece;
- this does **not** by itself delete that subsector as a shell under Route093;
- to delete a complete shell by anatomy partitioning, every off-zero anatomy piece must first be controlled, then the anatomy zero modes must be recombined to the complete shell zero mode, and only then may Route093 be invoked.

The audit below finds a robust relative-open off-zero anatomy that survives the proposed first-collar partitions, so that recombination never reaches that final stage.

No Lean/lake was used. No push was performed. All project writes for this task are confined to `outputs/G188/`.

## 1. Provenance

Local files read, with SHA-256:

- `00_RESEARCH_PROTOCOL.md` — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G188.md` — `cc8d0abb14d83952f7162bdcbedfff2152829eae658ff7c3d491901ac036a03c`
- `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md` — `1aad200d0eb6cd86139c06f3ca44b0bb3731e89cdb2b69de58c492b7bd4ee9f6`
- `synthesis/PARENT_ROUTE_089_BV_BC_root_bridge_to_high_high_parity.md` — `2362b63ac798318b0e6d64761c437e41111e69d5d93c9619b9f44b3e8bb05a9e`
- `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md` — `128caf4a9645969dd7a3d75da0d3c511c21621f76d4bdf28b82a23435d2419e1`
- `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md` — `c32aa431ffd82800b717d2da38cdb952567312c65ae9a05930904ecf9c703327`
- `outputs/G168/RESULT.md` — `1e9c7cd4af179a5a2685fa75aafed42f52fee3ac536ad3b349f38fabe040ec77`
- `outputs/G168/TRACE.md` — `7c4e77d36eef9288ba017dee74b4c610682625f370a0da7c4dc5d4d9fef59e7f`
- `outputs/G176/RESULT.md` — `11568f93a65c710af33bf6327de261c7965f2b2fc6b2e5983589ba14e9a4a2f2`
- `outputs/G176/TRACE.md` — `0d335638111c3303f8cca8d92b6bf37b8e133630875e0f97889fb947421ed55f`
- `outputs/G177/RESULT.md` — `0e7cbd7a0c1e89814b5ae46080e6fabb72c1703774e6b41ceabf76a12f48cee9`
- `outputs/G177/TRACE.md` — `3c236bcfda8f5cfd8ff2f546d8d767a5e14708e33d6cab07942d132441cc8322`
- `outputs/G178/RESULT.md` — `94d80601540c06cb465817f574520cd51ee9aeaa4b983c102e14b18b81036d03`
- `outputs/G178/TRACE.md` — `64b601227bc4d25cd25d98d1968cba5c6122e7fbb04dd513efddbcd066afa94d`

Primary sources independently checked in this run:

1. Bettin–Chandee, *Trilinear forms with Kloosterman fractions*, cached primary TeX `outputs/G55/bettin_chandee_primary.tex`, SHA-256 `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`. Theorem `thm:boundTri` and its arbitrary coefficient norms were re-read.
2. Thomas Wright, arXiv:2604.25177v2, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, local primary TeX `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, SHA-256 `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`. The fixed-`R` theorem `BCimprovement` and product-AP corollary `cor1.1.5` were re-read directly.
3. Valentin Blomer–Alexandru Pascadi, arXiv:2607.24311v1, *Bilinear forms with Kloosterman sums via quadratic characters*, local primary TeX `literature/blomer_pascadi_2607.24311/main.tex`, SHA-256 `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`. The full unequal-length theorem `thm:bilinear-forms-general` was re-read directly, including every displayed term in `H(M,N,c)`.
4. Xuancheng Shao–Igor Shparlinski–Laurence Wijaya, *Sums of Kloosterman sums over square-free and smooth integers*, Bull. Aust. Math. Soc. 113 (2026), 404–416, DOI `10.1017/S0004972725100609`. The current Cambridge full text was read in a Local Shell browser. It explicitly fixes prime modulus `p`; Theorem 2.1 treats squarefree **arguments**, Theorem 2.2 smooth **arguments** of a trace function, and the paper states that its squarefree input does not currently extend to arbitrary trace functions.
5. Peiming Deng, *On Kloosterman Sums with Oscillating Coefficients*, Canad. Math. Bull. 42 (1999), 285–290. Local primary PDF `outputs/G185/sources/deng_1999.pdf`, SHA-256 `190e399b5f840b1e2e17bf7fa0fbfdafff5ae8eea1034c56e8a02f0ad0c4026b`. The theorem was extracted directly: for `q <= X/log^(3/4) X`, the Möbius reciprocal sum is bounded by the two terms corresponding to `X q^(-1/2)` and `X^(4/5)q^(1/5)`, up to divisor/log factors.
6. M. A. Korolev, *On Kloosterman sums with multiplicative coefficients*, arXiv:1610.09171v1. The current arXiv HTML was read directly. Theorems 1–4 are logarithmic-saving results for multiplicative coefficients at fixed modulus; Theorem 5 is a prime-modulus Möbius power saving `x q^{-c epsilon^4}` with an unspecified absolute `c>0`.

The independent primary checks agree with the theorem-interface warnings in G168/G176/G177/G178; no result below is based only on a title or abstract slogan.

## 2. Exact symmetric Route088 object

Work first at `g=(a,c)=1`; a complete shell must in particular control this coprime subfamily. In a compact fixed-additive-share packet on the symmetric line set

`A=C=N^t`, `B=D=N^(1-t)`, `t>1/2`.

Route088 Poisson gives nonzero frequency length

`H ~ AC/N = N^(2t-1)`.

Up to certified smooth separability and logarithms, the off-zero object is

`E ~ (D/A) sum_{a~A} mu(a) sum_{c~A} mu(c) sum_{1<=h<=H} nu_h e(N h inv(c)/a)`.

The direct Bettin–Chandee exponents on the symmetric line are

`E_BC,1(t)=3/20+33t/20`,

`E_BC,2(t)=15t/8`.

Hence

- `E_BC,1(17/33)=1` and `E_BC,1(17/33+eta)=1+33 eta/20`;
- `E_BC,2(t)<1` exactly for `t<8/15`.

Thus the first post-BC collar is

`17/33 < t < 8/15`,

of width `1/55`, and BC fails there solely because of its first term.

## 3. A robust uncovered anatomy

The useful hostile test is not a prime or an extremely near-prime modulus. It is a **balanced squarefree semiprime family** in both long Möbius variables.

Choose a compact exponent interval, for example

`J=(27/50,14/25)=(0.54,0.56)`.

Inside a narrow positive-weight subbox of the dyadic shell, restrict

`a=p r`, `c=q s`,

where `p,r,q,s` are distinct primes, none divides `N`, and

`log p/log a in J`, `log q/log c in J`.

Equivalently the complementary prime factors have exponent in `(0.44,0.46)`. Choose the ordinary multiplicative intervals for `p,r,q,s` narrowly enough that `a,c` stay inside a fixed compact subinterval of their shell.

Properties:

1. `mu(a)=mu(c)=+1`: the two-prime Möbius signs are constant on this anatomy, so there is no hidden sign cancellation to spend.
2. `(a,c)=1` by pairwise distinctness.
3. This family is not `y`-smooth in the only useful subpower regime `y=A^{o(1)}`.
4. It is neither prime nor near-prime in any standard sense where the cofactor is subpower or the largest prime has exponent tending to one.
5. It is a genuine semiprime family with **both factors varying**; it is not a fixed-`R` slice.
6. By the prime number theorem in fixed multiplicative intervals, there are `A/log^2 A` such semiprimes per long variable up to fixed constants/logarithms. The pair family is therefore `A^2/log^4 A`, so it is not power-sparse.
7. The concrete `J` is not sacred. For any finite largest-prime/factor-exponent partition, perturb `J` inside `(1/2,1)` to avoid all partition boundaries. Thus one obtains a relative-open factor-exponent cell inside one branch of every finite partition of the proposed kind.

For the first collar, every prime factor above has size at least `A^0.44`, while `H<=N^(1/15)`. Therefore the prime factors are much larger than `H`; after excluding the finitely many prime divisors of `N`, `(Nh,a)=1` for every `1<=h<=H`. Thus the survivor is not created by a nonprimitive-phase pathology.

This balanced semiprime anatomy is the recurring witness below.

## 4. Smoothness partition: what is actually gained

G176 found one genuine restricted improvement by rerunning the **published smooth trace proof** for the exact reciprocal phase and extending its classical correlation step to squarefree composite modulus. That result is off-zero only and, in the useful regime `y=X^{o(1)}`, gives on the symmetric line

`E_smooth << N^(15t/8+o(1))`,

hence the restricted collar `17/33<t<8/15`.

This does not touch the balanced semiprime witness: its largest prime is `A^lambda` with `lambda>0.54`, not `A^{o(1)}`.

One might try to enlarge `y` until it includes the witness. The published SSW smooth bound contains an explicit factor `y^(1/2)`:

`|R_K(X,y)| <= Psi(X,y) y^(1/2) p^beta X^(-gamma+o(1))`,

with `beta=1/(4(1+alpha_s))`, `gamma=alpha_s^2/(2(1+alpha_s))`.

For a fixed power `y=X^theta`, the saddle point tends to one and `Psi(X,X^theta)` has full `X` power (only a fixed Dickman-density factor is lost). In the most favorable exponent bookkeeping this gives a reciprocal-sum scale

`X^(7/8+theta/2+o(1))`

when the modulus is also `~X`, and therefore the Route088 symmetric normalized scale

`N^[ t(15/8+theta/2) + o(1) ]`.

At the BC endpoint the largest power-smoothness exponent that could still satisfy the target is

`theta < 2(33/17-15/8)=9/68 = 0.132352...`.

To include the balanced semiprime witness one needs at least `theta>=27/50`. Even with the favorable `alpha_s=1` limiting exponents, the resulting normalized exponent at `t=17/33` is

`(17/33)(15/8+27/100)=221/200=1.105`.

So the explicit `y^(1/2)` loss prevents a power-smooth cutoff anywhere near `sqrt(A)` from turning the SSW mechanism into a complete-shell estimate.

For `t>=8/15`, even the subpower case `theta=0` has `15t/8>=1`, so this anatomy-specific positive mechanism disappears entirely.

Conclusion: smoothness partitioning creates a real restricted off-zero branch, but no exhaustive cover.

## 5. Wright fixed-factor patching: the missing family average is fatal

Wright's current primary theorem is genuinely useful when one denominator contains one **fixed integer factor** `R`. In the Route088 symmetric normalization, write

`R=N^rho`.

G168's exact substitution, rechecked against the current theorem statement, gives the five fixed-`R` `N` exponents

`W1 = 15t/8 - 3rho/8`,

`W2 = 15t/8 - rho/2`,

`W3 = (37t+1)/20 - rho/2`,

`W4 = (33t+3-13rho)/20`,

`W5 = 15t/8 - 7rho/8`.

A balanced semiprime factor can therefore make an individual fixed-`R` slice look very good. But a factor anatomy requires `R` itself to vary over a family of power size `N^rho/log N`. Wright's theorem does not average that `R` variable.

The legal triangle inequality loses essentially `N^rho`. More strongly, give the patch an **unproved favorable square-root family aggregation** `N^(rho/2)`. The binding third term then becomes

`W3+rho/2=(37t+1)/20`,

independent of how the semiprime is split.

At the BC endpoint this equals exactly

`(37*(17/33)+1)/20 = 331/330 > 1`.

It increases with `t`. Therefore even the gifted square-root aggregation cannot cover the first post-BC semiprime factor box; the actually available triangle aggregation is worse.

The same point blocks near-prime patching when the cofactor varies. If `R` is subpower, the fixed-`R` exponent tends to the `rho=0` threshold `t<19/37`, which already lies **left** of `17/33`. If `R` has positive power, a fixed slice can improve, but the missing `R`-family average restores the obstruction above.

Wright's product-in-progressions corollary is not a substitute for that missing average. In the Goldbach parametrization its fixed integer residue would be the Goldbach target; in the macroscopic product range it violates the corollary's `|a_res|<=X/12` setup, while replacing it by a least residue makes the representative vary with the modulus. The proof also Cauchy-squares the outer sequence before the Kloosterman input.

Conclusion: factorization exposes useful **thin slices**, not a complete semiprime/near-prime anatomy.

## 6. Fixed-modulus Kloosterman theorems: exact completion and a global obstruction

For a fixed favorable modulus `q=a`, the Route reciprocal phase has the exact finite Fourier expansion

`e(n inv(c)/q) = q^(-1) sum_{m mod q} S(m,n;q)e(-mc/q)`.

Thus

`T_q = q^(-1) sum_m A_q(m) sum_h nu_h S(N^(-1)m,h;q)`,

where `A_q(m)` is the finite Fourier transform of the `c`-coefficient.

For a semiprime-restricted `c` family of size `~q/log^2 q`, Parseval gives

`sum_m |A_q(m)|^2 = q * (# semiprime c states with weight^2)`,

so

`||A_q||_2 ~ q/log q`

up to logarithms. The semiprime restriction therefore changes **no power exponent** in the completion cost.

### 6.1 Blomer–Pascadi: a stronger all-`t>1/2` normalization obstruction

Let

`H=q^r`, where on the symmetric Route line `r=2-1/t>0`,

and split the complete Fourier variable into blocks `M=q^u`, `0<=u<=1`.

The exact Fourier factor, Parseval norm, `h`-norm, and block aggregation contribute the common ratio exponent

`B(u,r)=1/2-u/2-r/2`

relative to the trivial fixed-modulus reciprocal sum, before inserting `H(M,H,q)`.

The **current primary theorem itself** contains the positive term

`(M^(1/15)+H^(1/15))/q^(1/15)`.

Therefore the contribution of this one theorem term to the theorem/trivial ratio has exponent

`R_15(u,r)=1/2-u/2-r/2 + max(u,r)/15 - 1/15`.

For every `0<r<=1` and every `0<=u<=1`, elementary optimization gives

`R_15(u,r) >= -r/2`,

with equality at `u=1`.

But a complete symmetric shell has trivial Route scale `A^2=q^2`. To reach `o(N)` one needs a fixed-modulus saving satisfying

`q^(2+R) = o(N)`.

Since `q=N^t` and `r=2-1/t`, this is exactly

`R < 1/t-2 = -r`.

The theorem's unavoidable `R_15>=-r/2` cannot meet `R<-r` for any `r>0`.

**Therefore the current all-moduli Blomer–Pascadi unequal-length theorem, after the exact finite-Fourier bridge required by Route088, cannot by itself close a complete symmetric shell for any `t>1/2`.** This is stronger than the near-endpoint `2/15-r/2` obstruction recorded in G168.

For comparison, the G168 third-term lower bound gives

`R_BP >= 2/15-r/2`,

which is `53/510>0` at `t=17/33` (`r=1/17`) and still `17/240>0` at `t=8/15` (`r=1/8`). Hence in the entire first collar that theorem is not merely insufficient for `o(N)`; its displayed bound is worse than the trivial fixed-modulus reciprocal bound by a positive power.

### 6.2 Pascadi favorable composite factorization does not patch the balanced semiprime branch

G168's primary-source audit found the strongest favorable composite saving at the square-root critical geometry to be `q^(-1/12)`. Even **granting** that full saving to the Fourier blocks needed here gives, in the first-collar short-frequency geometry, theorem/trivial ratio

`q^(1/6-r/2)`.

At `r=1/17` this is `q^(7/51)`; at `r=1/8` it is `q^(5/48)`, both worse than trivial.

For larger `r`, note that a complete shell needs at least `q^(-r)` fixed-modulus saving. Once `r>1/12`, even a raw `q^(-1/12)` saving before completion is too small in power. Thus the favorable balanced-composite slogan does not furnish a later shell either.

Pascadi's modulus-average corollary requires the moduli being averaged to share one **fixed common large divisor**. The balanced semiprime family has no such common positive-power divisor, and averaging the divisor itself is precisely the missing operation.

Conclusion: fixed-modulus Kloosterman theorems do not turn semiprime anatomy into a complete-shell patch.

## 7. Direct reciprocal theorems: Deng and Korolev

### 7.1 Deng 1999

Deng's primary theorem assumes

`q <= X / log^(3/4) X`.

The robust semiprime witness may be placed with both `a` and `c` in the same narrow multiplicative interval, so `q~X` with ratio bounded above and below by constants. Neither orientation then satisfies the required logarithmic gap. Carving a logarithmically asymmetric substrip cannot cover the central comparable strip of a symmetric shell.

Thus Deng gives a genuine low/high reciprocal wing, but not the symmetric semiprime survivor.

### 7.2 Korolev

Korolev Theorems 1–4 give logarithmic savings at a fixed general modulus. After restoring the Route modulus family, a logarithmic saving leaves the symmetric `N` power at `2t>1`; semiprime counting changes only logarithms. It is therefore insufficient for any fixed `t>1/2`.

There is also a coefficient-interface issue if one tries to apply those theorems to the **isolated semiprime argument subsector**: the indicator `1_{Omega(n)=2}` is not the multiplicative coefficient allowed by Theorems 1–4. Applying a theorem to the full argument sum and only restricting the modulus family still leaves the power `2t`.

Korolev Theorem 5 is a power-saving theorem for **prime modulus** only:

`sum_{n<=x} mu(n)e_q(a n^*+bn) <<_epsilon x q^{-c epsilon^4}`,

where the paper states only that `c>0` is an absolute constant. It therefore does not apply to the balanced semiprime modulus witness. Moreover, with the printed `epsilon<0.1`, certifying a crossing of `t=17/33` from this theorem alone would require an explicit constant far larger than the theorem states: at the endpoint the normalization condition would demand `c>10000/17≈588.2`. No such quantitative constant is supplied.

Conclusion: direct reciprocal results do not cover the survivor.

## 8. Prime, near-prime, semiprime, factor-rich patch table

### Prime

Prime-modulus theorems may control some prime slices, but a prime slice is only an arithmetic subsector. Current Fouvry–Michel/Fouvry–Kowalski–Michel power regions recorded in G178 lie inside BC after Route normalization; Korolev's explicit-interface issue above prevents certifying a post-`17/33` crossing from its hidden constant. In any case, controlling primes does not control the semiprime witness.

### Near-prime

Writing `a=R n` can exploit a fixed cofactor `R`, but a genuine near-prime family has varying cofactor. Subpower `R` gives the `rho=0` Wright threshold `19/37<17/33`; positive-power `R` loses its gain upon family aggregation. Pascadi's fixed-modulus machinery still pays full Fourier/Parseval normalization.

### Balanced semiprime

This is the robust uncovered branch of Section 3. Both factors vary through power-sized prime intervals. It is not power-sparse, has no useful smoothness cutoff, has no fixed common factor, and survives the exact Wright and fixed-modulus normalization checks.

### Factor-rich / very smooth

The genuinely very smooth branch is the one positive anatomy supplied by G176 for `17/33<t<8/15`, off-zero only. A factor-rich branch whose largest prime is a fixed power is penalized by SSW's explicit `y^(1/2)`; a rough factor-rich branch remains outside that theorem. None of this removes the balanced semiprime branch, so a factor-rich complement cannot complete the partition.

Therefore a finite partition by these arithmetic labels can improve several cells without exhausting a symmetric shell.

## 9. Route093 zero modes: correct ledger

Route093 proves arbitrary-log smallness of the Poisson zero mode only for **complete smooth `a,c` shells** whose Mellin transforms retain the reciprocal-zeta zero. Arithmetic restrictions such as

- `P(c)<=y`,
- `a` prime,
- `a` semiprime,
- prescribed largest-prime exponent,
- near-prime/factor-rich cells,

change the Dirichlet/Mellin object and are not covered by that zero-mode deletion lemma.

In particular the balanced semiprime witness has `mu(a)mu(c)=+1`, so the full-shell alternating Möbius structure has been deliberately destroyed inside that cell. No Route093 arbitrary-log zero-mode estimate may be assigned to it separately.

There is one legal way anatomy patching could have worked: estimate **all** nonzero-frequency anatomy pieces, keep every anatomy zero mode in the ledger, sum those zero modes back to the complete smooth shell, and then apply Route093 once to the recombined zero mode.

G188 does not reject that bookkeeping principle. It fails one step earlier: the balanced semiprime nonzero-frequency piece is not controlled by the audited current theorems. Hence a complete-shell zero-mode recombination does not produce a deletable shell.

Any argument that says “the smooth sector is small, delete that part of the shell” before this recombination is invalid under the current Route093 rule.

## 10. Relative-open first-collar survivor under arbitrary finite anatomy cut points

Fix any compact `t` interval

`I=[17/33+eta,17/33+2eta] subset (17/33,8/15)`

with `eta>0` sufficiently small. Let a proposed finite arithmetic partition use thresholds for smoothness, largest-prime exponent, primality/semiprimality, near-primality, or number of factors.

Choose a compact prime-factor exponent interval `J subset (1/2,1)` that:

1. avoids every largest-prime threshold of the finite partition;
2. stays bounded away from one (so it is not near-prime in the subpower-cofactor sense);
3. is bounded below by, say, `0.54`, far above the useful smooth threshold `9/68` at the BC endpoint.

Then the family

`a=p r`, `c=q s`, `log p/log a, log q/log c in J`

lies wholly inside one semiprime/rough/largest-prime cell of the partition and occupies a relative-open set in `(t,lambda_a,lambda_c)` with only logarithmic density loss.

On this cell:

- direct BC has exponent `1+33(t-17/33)/20>1`;
- useful SSW smoothness is unavailable, and enlarging `y` to include it loses a fixed power;
- Wright requires a varying power-sized fixed-factor family; even gifted square-root aggregation has exponent at least `331/330` at the endpoint;
- exact fixed-modulus completion preserves full power Parseval energy; Blomer–Pascadi is worse than trivial throughout the entire first collar, while its unavoidable `1/15` theorem term is in fact insufficient for the global `o(N)` target for every `t>1/2`;
- Deng's range excludes the central `q~X` strip;
- Korolev's general-modulus savings are logarithmic and its power theorem is prime-modulus only;
- Route093 cannot delete this anatomy's zero mode separately.

This is the requested robust relative-open uncovered anatomy.

## 11. Exact arithmetic checks performed

Local Shell exact-rational checks gave:

- `8/15-17/33 = 1/55`;
- `E_BC,1(17/33)=1`;
- `E_BC,2(17/33)=85/88`;
- Wright gifted-square-root aggregate at `17/33`: `(37t+1)/20=331/330`;
- at `t=8/15`: `(37t+1)/20=311/300`;
- `r(17/33)=1/17`, `r(8/15)=1/8`;
- G168 Blomer–Pascadi ratio lower bound `2/15-r/2` is `53/510` at `17/33` and `17/240` at `8/15`;
- the granted Pascadi square-root saving ratio `1/6-r/2` is `7/51` and `5/48` respectively;
- SSW favorable power-smoothness threshold at the BC endpoint is `theta<9/68`;
- with `theta=27/50`, the favorable limiting normalized SSW exponent at the endpoint is `221/200`;
- symmetric trivial Route exponent at the endpoint is `2t=34/33`.

The new Blomer–Pascadi all-`t` obstruction was also checked algebraically: the theorem's `1/15` term yields `R_15(u,r)>=-r/2`, while the complete-shell target requires `R<-r`.

## 12. Hostile conclusion

The current published theorem palette does support **partial arithmetic improvements** beyond BC:

- very smooth reciprocal-argument cells (G176);
- some fixed-factor Wright slices;
- prime/fixed-modulus and logarithmically asymmetric reciprocal regimes.

But these pieces do not tile any certified complete symmetric post-BC shell. The first collar contains a power-dense balanced-semiprime cell that survives every proposed finite smoothness/largest-prime/prime-semiprime/near-prime/factor-rich partition after the required theorem hypotheses and factor/modulus aggregations are restored.

The missing input remains a theorem that averages the reciprocal phase simultaneously over a varying high-high modulus/factor family while retaining enough arithmetic information in the outer Möbius structure, or a genuinely different global recombination before the norm-taking steps.

Goldbach remains open.

## 13. Durable completion

Final `RESULT.md` SHA-256: `21905d336cfde27f625c28e47b68859c0d96c9ebf9cee6f2126ba58e866274b1`.

`lws child-complete goldbach-g188-260830 --completion-ref sha256:21905d336cfde27f625c28e47b68859c0d96c9ebf9cee6f2126ba58e866274b1 --json` succeeded: durable task status `completed`, legacy task state `COMPLETED`, generation `1`, protocol revision `4`.
