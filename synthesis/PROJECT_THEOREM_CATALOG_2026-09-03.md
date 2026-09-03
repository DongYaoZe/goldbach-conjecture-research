# Goldbach Project Theorem and Result Catalog — 2026-09-03

## 0. Purpose and status vocabulary

This catalog is the durable mathematical digest of the project through Wave38 (`G1084`, Route441). It is not a claim that binary Goldbach has been proved. The purpose is to separate more than one thousand child explorations into reusable mathematics with explicit status.

Status labels used below:

- **MAINTAINED THEOREM** — an internally complete fixed-target theorem chain with independent/hostile audit at the project standard. This is still not external peer review.
- **CERTIFIED COMPONENT THEOREM** — a complete theorem for a strict component/collar/subfamily, not a proof of its whole parent route.
- **EXACT STRUCTURAL LEMMA** — proved algebra/geometry/normalization which reduces a hard family but may give no analytic saving.
- **NO-GO / BARRIER THEOREM** — a rigorous obstruction to a specified theorem class or proof order, not an impossibility theorem for the underlying arithmetic statement.
- **CANDIDATE BREAKTHROUGH** — a strong child result not yet independently hostile-certified.
- **OPEN SUCCESSOR THEOREM** — a precisely stated estimate which would close a maintained hard core if proved.

Throughout, all Goldbach statements are for one fixed adversarial sufficiently large even integer `N`; no averaging over targets is permitted unless a statement explicitly says otherwise.

---

# I. Restricted fixed-target Goldbach theorems

The project developed a separate, genuinely theorem-producing side axis. In project notation, Proposition `(1+a)` means that every sufficiently large even `N` can be represented as
\[
N=P+rq,
\]
with `P,q` prime, `r=1` or prime, and
\[
r\le q^{a-1}.
\]
These statements are strictly weaker than binary Goldbach.

## R1. Classical BV/linear-sieve restricted theorem — Route406

**Status:** MAINTAINED THEOREM / independently hostile-certified.

The classical Bombieri--Vinogradov plus upper linear-sieve route gives
\[
B_a(N)\le \{8(2-a-\log(a-1))+o(1)\}C(N)\frac{N}{\log^2 N}.
\]
Comparing with the fixed-target `1.9728` lower theorem gives a root
\[
a_{BV}=1.880577423557\ldots
\]
and hence Proposition `(1+a)` for every fixed `a>a_{BV}`.

**Value:** clean baseline theorem independent of later Bado/Lichtman repairs; useful as a self-contained control calculation.

## R2. Repaired Bado/Lichtman `(1+1.768)` theorem — Route407

**Status:** MAINTAINED THEOREM for the **project-repaired chain**; original preprint remains REPAIR as written.

Wave34-35 repaired the small-`nu` Type-II case, the two Heath--Brown logarithmic losses, long-coefficient truncation, coupling-region separation, proper prime powers and terminal survivors. Independent hostile reconstruction passed.

**Value:** demonstrates that the main distribution mechanism really improves the classical BV restricted theorem after exact fixed-N cleanup.

## R3. Repaired support-extension threshold — Route417

**Status:** MAINTAINED THEOREM.

After extending the analytic support to the true transfer wall `L<29/50`, interval certification gives
\[
1.7510558011<a_*<1.7510558012.
\]
For every fixed `a>a_*`, Proposition `(1+a)` holds.

**Value:** first major numerical compression of the restricted exponent after the repaired distribution theorem.

## R4. Two-exposed-prime Buchstab theorem — Route426

**Status:** MAINTAINED THEOREM.

After explicit source-epsilon payment and moving-cutoff freezing, Wave37 promotes
\[
\boxed{a=1.7510548}.
\]
The source/legal two-prime core has independently interval-certified positive room.

## R5. Three-exposed-prime Buchstab theorem — Route434

**Status:** MAINTAINED THEOREM; strongest maintained restricted theorem as of 2026-09-03.

Wave38 supplies four independent gates:

- G1021 strict-blind independent reconstruction;
- G1022 hostile primary-source/interface audit and repair;
- G1023 independent outward interval certificate;
- G1024 independent fixed-N end-to-end gate.

The maintained conclusion is
\[
\boxed{N=P+rq,\qquad r=1\text{ or prime},\qquad r\le q^{0.75105467531}}
\]
for every sufficiently large even `N`.

The strict coefficient margin at the promoted decimal is tiny but fixed (`>4.2486\times10^{-11}` in the hostile/end-to-end normalization), and the complete source branch is proved on the entire box rather than inferred from corners.

A tighter scalar/source-safe crossing for the same explicit cores is certified by G1023:
\[
1.7510546753009446<a_{23,\mathrm{core}}<1.7510546753009447,
\]
but the fully independent end-to-end promotion is deliberately stated at `1.75105467531`.

## R6. Candidate third-layer improvement — G1026 / Route435

**Status:** CANDIDATE BREAKTHROUGH / promotion-grade child theorem; independent hostile duplicate still required.

Exact source enumeration plus a large explicit interval-certified subfamily gives
\[
E_3>0.00018,
\]
and the conservative crossing
\[
1.75103496<a_{\rm safe}<1.75103497.
\]
Thus `a=1.75103497` is a serious theorem candidate. The child explicitly does not claim global optimization.

## R7. Candidate post-peak two-Buchstab theorem below `1.751` — G1032

**Status:** CANDIDATE BREAKTHROUGH; discovery child only.

At
\[
a=1.75099,
\]
a disjoint post-peak two-Buchstab region has interval-certified saving
\[
E_{\rm post}\ge0.0006434415127279316\ldots,
\]
against old coefficient excess at most
\[
0.0006007536584346179\ldots,
\]
leaving margin
\[
>4.2687854293\times10^{-5}.
\]
If an independent hostile duplicate confirms the source assignment, recurrence localization, checker and fixed-N bridge, this would materially improve Route434.

## R8. Positive fourth-layer component — G1027

**Status:** CERTIFIED COMPONENT / not globally integrated.

There is a genuinely positive fourth exposed Buchstab action with a safe local theorem-facing credit of order `9e-9`. This proves that the source/sign geometry has not yet reached a formal Buchstab-depth dead end, though the global optimized fourth-layer coefficient remains open.

### Publication/deepening assessment for the restricted axis

**Manuscript-ready theorem:** R5 can be written as a focused paper now, with a clear external-proof dependency chain and reproducible interval certificate.

**Highest-value immediate hostile check:** R7 (`a=1.75099`). Its numerical margin is orders of magnitude larger than the R5 endpoint margin, making it a strong candidate for the next independent theorem paper after audit.

**Optimization project:** combine a complete source-legal two-prime optimizer with all five three-prime winner families and then a fourth-layer partition. This is a finite-dimensional but technically delicate optimization problem, not an unspecified analytic mystery.

---

# II. U1: equality-residual and prime-residual decomposition

## U1. Factorable-modulus residual-free integration — Route216

**Status:** CERTIFIED COMPONENT FRAMEWORK.

The end-to-end U1 factorable-modulus decomposition makes A safe, C/D vanish, B groups cost only `N^{o(1)}`, and fixed-margin factorable moduli are deleted. The structural survivor is a giant-prime times tiny-residual core plus transition/equality collars.

## U2. Strict U1 core and residual exponent windows — G486/G503, Route235

**Status:** CERTIFIED STRUCTURAL REGION.

Successive audits identify strict cores such as
\[
9/16<\beta<4/7,
\]
with explicit residual-power restrictions (first `rho<(4-7\beta)/6`, later strengthened to `(4-7\beta)/2` on the certified subarchitecture). Two-split and three-split MPSSh inequalities give explicit linear feasibility walls.

## U3. Transition-collar deletion and prescribed-J prime residuals — Routes242/275

**Status:** CERTIFIED COMPONENT THEOREMS.

A centered transition collar has the form
\[
T_J^{central}(Z)\ll_J NZ^{-1/4}L^{7/2-J}+N^{1-c_\beta}.
\]
For fixed prescribed positive-power prime windows, sufficiently large `J` deletes the collar. The scope is **prescribed windows**, not unrestricted `\Omega(r)=J`.

## U4. Equality density+ratio hierarchy — Route291

**Status:** HOSTILE-CERTIFIED STRUCTURAL THEOREM.

If a residual one-count has density
\[
W_R\ll RL^{-\delta+o(1)},
\]
then nonzero shifts gain
\[
I^{R,ne0}\ll PL^{-2-2\delta+o(1)}.
\]
For prescribed `J` windows, the nonzero-shift ledger becomes `PL^{-2J-2+o(1)}`. Zero shift has an exact ratio geometry; the prime `J=1` face is ratio-rigid/literal diagonal, whereas multiwindow residuals can swap proportionally.

## U5. Prescribed `J=7` deletion and endpoint

**Status:** MAINTAINED COMPONENT THEOREM.

The prescribed-seven-window U1 family is closed on compact
\[
9/16<\beta<4/7,
\]
and each fixed prescribed-window component at the exact endpoint `\beta=4/7` is also closed after the Wave36 hostile/strict-blind audits.

For unrestricted squarefree `\Omega(r)=7`, the strict interior `9/16<\beta<4/7` is closed, but the full unrestricted endpoint remains open.

## U6. Prime-residual Stage B

**Status:** HOSTILE-CERTIFIED CLOSED.

G861's physical hard-prime extraction, repaired for provenance/exhaustiveness by G971, plus the G913/G920/G921 analytic chain, is hostile-certified by G973. The exact `\Lambda(n)` typing, short-prime `/\log p` normalization, one-count, local factors, singular integral and fixed-target main are all audited.

## U7. Stage-A centered mode `A1`

**Status:** CLOSED / promotion-grade.

G915 repairs a finite-Euler truncation mismatch; the binding deterministic error is `D^{-1/2}`. With `D=H^{1/10}`, the centered mode gains `H^{-1/20}`. G916 independently reproduces the mechanism; G982 reconciles the two.

## U8. Stage-A constant mode `A0`

**Status:** OPEN, but structurally canonicalized.

Wave37-38 proves several exact reductions:

- on the prime-residual packet the zero-shift collision is diagonal; the live obstruction is nonzero bounded shift (G975);
- local-density/Euler fluctuations compress to a finite principal-resonance vector (G976/G1034);
- coefficient-only Poisson/large-sieve does not create a free saving because the physical Stage-A test reconstructs the resonance (G977);
- finite bounded-quotient changes of basis cannot generate an `N`-dependent logarithmic gain (G1038);
- splitting identity/nonidentity and bounding separately leaves `A0` in the identity orbit (G1037);
- an unsplit `A0+B` theorem is not weaker now that Stage B is certified (G1039).

These are reusable **NO-GO / BARRIER THEOREMS** for proof architecture.

## U9. Pre-Cauchy U1 normal form — G1043 / Route436

**Status:** EXACT STRUCTURAL THEOREM + SHARP SUCCESSOR TARGET.

On any compact `K\Subset(9/16,7/12)`, with
\[
P=N^\beta,\quad Q=N^{1/2},\quad H=P/Q,
\]
choose Vaughan cutoff `U_0=H`. Then the Type-I top exponent is `5/6`, so the old Type-I `4/7` wall disappears.

One-factor completion produces
\[
T_q=\frac1{Hq}\sum_{z,k\bmod q}\Gamma_q(z)\widehat B_q(k)S(z,k;q),
\]
with
\[
\|\Gamma_q\|_2^2\ll HU N^{o(1)},\qquad
\|\widehat B_q\|_2^2\ll qV N^{o(1)}.
\]
The complete Kloosterman matrix has **exact operator norm `q`**, and the norm is saturated. This is a rigorous no-go for arbitrary-vector power saving.

The exact physical energy recovers the entire historical `H^{-1/2}` loss and reaches the neutral line. Therefore the remaining new theorem can be stated extremely sharply: any coefficient-specific pre-Cauchy covariance saving
\[
NH^{-\theta},\qquad \theta>0,
\]
on compact cells would simultaneously bypass A0 and the post-`4/7` wall.

### Publication/deepening assessment for U1

A technical paper can be built around U6--U9: hostile-certified Stage B, closed centered A1, canonical A0 resonance/no-go, and the G1043 pre-Cauchy normal form. The most theorem-like new result is the exact operator/energy reduction of G1043; the missing covariance can be stated as a precise conjecture rather than hidden in prose.

---

# III. M2: coherent conductor, factor entropy, and restricted sampling

## M2.1. Exact conductor/lift/projector reductions — Routes194/237/243/248/249/255

**Status:** CERTIFIED STRUCTURAL INFRASTRUCTURE.

Key durable conclusions include:

- the M2 lift Möbius sign cancels exactly in the conductor decomposition; it must not be reused;
- proper-projector tails `m>(\log N)^B` are arbitrary-log negligible;
- fixed small proper projector has no zero-frequency resonance, while a near-top nonzero frequency remains live;
- primitive and small-proper projectors share a common frequency parameterization;
- special low-modulus localization (e.g. `m=3`) removes high-adic-frequency tails but leaves bounded-adic near-top walls.

## M2.2. Direct compression no-go — Route268

**Status:** NO-GO.

An arbitrary prime-supported physical sequence cannot be compressed exactly to only a small additive mode family without retaining prime-aware information. This prevents a tempting but illegal "project to d/P modes and forget the prime vector" shortcut.

## M2.3. Reciprocal-product barrier — Route285 / G614

**Status:** CERTIFIED THEOREM-INTERFACE NO-GO.

At `4/7<\beta<7/12`, direct reciprocal packets require a full `H` recovery. A clean two-prime Bourgain--Garaev application recovers only `H^{1/2}`; fixed CRT splitting leaves a complementary same-prime reciprocal weight. The route derives exact sufficient power exponents for any future CRT-stable theorem.

## M2.4. Full H-power recovery — G867/G868

**Status:** HOSTILE-CERTIFIED MAJOR COMPONENT.

A one-sided Cauchy plus complete Parseval recovers the entire material `H` power and brings the top shell to the critical `Q^2` scale. This is one of the largest structural advances of the program: the old M2 fixed-power deficit is gone; only a logarithmic/covariance gain remains.

## M2.5. Complementary factor collar and high-factor-count deletion — G997/G1045/G1046

**Status:** STRICT-BLIND DUPLICATED + HOSTILE-CERTIFIED COMPONENT THEOREM.

For any fixed required log accuracy, the coherent conductor survivor can be restricted to a polylog complementary factor `v` and
\[
\omega(r)=O_A(\log\log N).
\]
G1045 sharpens the high-factor-count rate to
\[
I(a)=a\log a-a+1
\]
and proves
\[
\mathcal B_{\omega(d)\ge a\log\log N}^{full}
\ll_a Q^2L^{C_{rest}-I(a)}.
\]
The surviving large divisor has a prime factor at least
\[
\exp(c_A\log N/\log\log N),
\]
which is super-polylogarithmic but may be subpower.

## M2.6. Canonical theorem classes P, R, S — G998 / Route429

**Status:** CERTIFIED CANONICALIZATION.

All positive completed fixed-level variance/fourth-moment approaches form one class **P**, which is logarithmically saturated by the exact self-fourth floor.

Only two genuinely nonredundant analytic branches remain:

- **R:** restricted inverse-prime sampling / matrix covariance before complete Parseval;
- **S:** signed cross-level centered covariance before positive level norming.

This equivalence DAG prevents future work from rediscovering the same positive fourth-moment norm under different names.

## M2.7. Scalar Korolev theorem versus vector theorem — G988/G1047

**Status:** POSITIVE LITERATURE ATTACHMENT + NO-GO.

Korolev's arbitrary-integer-modulus reciprocal theorem already gives an almost-full `1/\log` saving for the scalar Möbius reciprocal variable at the actual composite modulus. The scalar composite modulus is therefore not the obstacle.

A routine Hilbert-valued extension is false/insufficient: the missing theorem must retain the actual coherent `h,p_1,p_2` packet and is essentially the signed S covariance itself.

## M2.8. Exact signed cross-level kernel — G991

**Status:** EXACT REDUCTION + COMPONENT DELETIONS.

Complete cross-Parseval is exactly level-diagonal. The diagonal contribution is power-smaller, and low-lcm distinct-level pairs are fixed-power deletable. The hard S family has
\[
D_1\ne D_2,\qquad [D_1,D_2]>P^2L^C,
\]
and the remaining kernel is a centered restricted inverse-prime sampling discrepancy below the square-root length of the common lcm modulus.

## M2.9. Restricted sampling / balanced determinant energy — G989/G994/G995/G1051

**Status:** EXACT MATRIX REDUCTIONS + SHARP SUFFICIENT CRITERIA.

The raw sampling energy contains a deterministic floor and must be recentered. Ordinary additive energy/Schatten-4 is one moment too weak. A useful sixth-order theorem must be a genuinely cubic six-cycle, not merely a positive same-character sixth moment.

On prime levels, G1051 proves an exact Gauss-twisted determinant factorization. A fixed shift is a character of
\[
hp_1'-h'p_1.
\]
Fouvry--Shparlinski--Xi's published quadrilinear theorem gives a real `H^{-3/4}` **fixed-shift** saving, but summing all shifts loses too much.

A clean sufficient target is
\[
\mathcal E_{bal}\ll E^2m^{1/2}d^{o(1)},
\]
or more generally exponent
\[
\alpha<\frac{1-\beta}{3\beta-1}.
\]
This criterion has fixed power slack throughout the strict M2 strip.

### Publication/deepening assessment for M2

A structural paper can state the high-`\omega` deletion as a theorem, the P/R/S canonicalization as a proposition, and the prime-level determinant covariance as a theorem/conditional theorem with the FSX application. The main open conjecture can be stated in either the balanced-energy or signed-cross-level form.

---

# IV. H4: target-gcd descent, exceptional conductors, and physical commutators

## H4.1. Complementary-modulus/gcd normalization — Routes159/163/171/174/175

**Status:** CERTIFIED STRUCTURAL COMPONENTS.

Higher prime powers, coprime complementary-modulus collars, large target-gcd descendants and several later-U1-style collars are power/logarithmically negligible after exact normalization. This reduces the H4 ordinary branch to first-power target-gcd and short collars rather than arbitrary prime-power geometry.

## H4.2. Ordinary principal ratio density and primitive collapse — Routes250/251/261

**Status:** HOSTILE-CERTIFIED EXACT FORMULAS.

The ordinary principal ratio-Mellin density can be deleted/normalized globally, and the primitive projector collapses explicitly for all material frequencies. These identities are a major simplification of the H4 state space.

## H4.3. Punctured-frequency reduction — Route278

**Status:** HOSTILE-CERTIFIED COMPONENT REDUCTION.

After the mixed-seminorm repair, central `|\tau|<=L^{-J}` and far `|\tau|>L^D` bands are arbitrary-log controllable. Only a finite punctured material-frequency corridor requires a new Type-II/physical theorem.

## H4.4. Exceptional matched-pole anatomy — Routes279/282/288

**Status:** CERTIFIED EXACT ARITHMETIC ANATOMY.

A possible primitive real exceptional character has projector series
\[
-L'(s-i\tau,\chi)/L(s+i\tau,\chi).
\]
The coherent branch is characterized by `q_0/(q_0,c)\in\{1,2\}`. On both branches the outer coefficient retains an `E(s)/L(s,\chi)` pole with nonzero local factor on populated support. Bare arithmetic signs do not cancel the exceptional mode.

This is not a proof that the full physical weighted exceptional main is nonzero; it is an exact warning that one cannot erase it by local sign bookkeeping.

## H4.5. Target-gcd descent source mismatch — Route287

**Status:** HOSTILE REPAIR / NO-GO FOR A CLAIMED INPUT.

The exact descended tuple forces an extra target-coprimality condition `(n_2,c)=1`. Therefore the desired sequence is target-sieved Möbius, not bare Möbius. The printed Siebert--Wolke / Murty--Vatwani theorem does not directly provide the required growing-target-uniform BV statement. Large `de` deletion survives, but the previously advertised `d/e` Type-I deletion is conditional on a new target-sieved Möbius theorem.

## H4.6. Burgess matched exceptional component — G940/G999

**Status:** HOSTILE-CERTIFIED COMPONENT THEOREM.

For every fixed `\eta>0`, matched actual-conductor cells with
\[
K\ge q_*^{1/4+\eta}
\]
are arbitrary-log negligible after full restoration.

## H4.7. Exact quarter-power exceptional logarithmic gain — G1059

**Status:** STRICT-BLIND CERTIFIED COMPONENT ESTIMATE.

At `K\asymp q_*^{1/4}`, fixed-`r` Burgess gives no conductor-power saving. Nevertheless the synchronized exceptional character has the source-legal relative gain
\[
(\log q_*)^{-1/100}
\]
for the literal physical weighted row. This uses zero-forcing plus explicit Deuring--Heilbronn exclusion.

The gain is too weak to close the H4 component because `\log q_*` is only iterated-logarithmic relative to `N` on the corridor. A fixed `q_*^{-\delta}` remains sufficient.

G1059 also repairs the older G1001 range overclaim; the `(\log\log N)^{-1/8}` claim is not promoted.

## H4.8. Prime target-gcd tail — G1004/G1060

**Status:** HOSTILE-CERTIFIED COMPONENT THEOREM WITH QUANTIFIER GUARDRAIL.

For every requested fixed `A`, there exists `B_A` such that
\[
q=p\ge L^{B_A}
\]
is arbitrary-log negligible after complete ordinary-H4 restoration. One fixed `B` does **not** give every logarithmic order. The live prime commutator therefore has only polylogarithmic target primes, including `p=2`.

## H4.9. Small-composite reduction — G1005/G1063

**Status:** EXACT REDUCTION + CERTIFIED TAIL DELETION.

Every small-composite Walsh block reduces to a background-stable second-order physical prime-transfer commutator. G1063 proves the exact second-difference Leibniz identity: the standalone degree-one logarithmic defect disappears at second order, and the reduced determinant/reflection core is common across toggles.

Additionally, composite states with a prime factor `P^+(q)\ge L^{B_A}` are arbitrary-log negligible. Hence the remaining composite theorem only needs all-polylog-prime squarefree `q`.

The physical mixed commutator itself is OPEN.

## H4.10. Determinant-energy heavy/light dichotomy — G1068

**Status:** CERTIFIED STRUCTURAL COMPONENT.

The abstract weighted-diagonal concentration obstruction from G1006 is bypassed in the actual H4 packet. Split by actual physical mass:

- light packets are deleted absolutely;
- on heavy packets, the combination of a pointwise polylog envelope, `O(T)` determinant slices and a macroscopic `T^2` packet envelope forces the weighted diagonal to be an arbitrary fixed logarithmic fraction of the mass.

Thus a separate coefficient-diffuseness Gate D is unnecessary. The determinant route now needs only the signed off-diagonal shared-displacement covariance on heavy packets.

### Publication/deepening assessment for H4

The strongest standalone theorem candidates are H4.6, H4.7, H4.8, H4.9's tail, and H4.10. They could form a coherent technical paper on "exceptional and target-gcd collars in a fixed-target Goldbach reflection problem," with the open physical commutators stated explicitly.

---

# V. M1: affine determinant geometry and the circle-free final covariance

## M1.1. Low-conductor and determinant quotient deletion — Routes236/238/244/248

**Status:** HOSTILE-CERTIFIED COMPONENTS.

Low induced primitive conductors disappear with power saving. Large determinant quotients are deleted. The top critical packet is an affine `K\times K` grid; high shared conductor gives an explicit inverse-`D` saving. The maintained survivor has near-full conductor, low shared gcd/physical gcd, huge lcm and cross-unit structure.

## M1.2. Short differences and shared-prime cleanup — Route289

**Status:** HOSTILE-CERTIFIED COMPONENT THEOREMS.

Short affine differences `0<|\Delta|\le K^{1-\eta}` are subcritical, and opposite-conductor semiprime overlap gains `K^{-1+o(1)}` after correcting an older provenance overstatement. The hard core is large separation, low gcd, huge lcm, no shared physical semiprime prime.

## M1.3. Primitive relative-trace algebra — G842/G955/G1016

**Status:** LOCAL EXACT LEMMA; old physical component promotion REJECTED.

On the favorable-coprime circle sector, the dual frequency is primitive modulo `C`, reciprocal phases collapse by CRT, and Möbius opening plus Poisson gives an exact divisor-shell trace. For a fixed unfolded state, high divisor shells are locally `K^{-\eta}` smaller.

Hostile G1016 proves that one cannot multiply this local ratio by the physical `ARK^2` scale after shellwise positivity: the independently unfolded two-delta packet has not yet restored the physical common-one-count density. Thus the old "high-shell physical deletion" is a **NO-GO/REPAIR**, not a maintained theorem.

## M1.4. All-sector Ramanujan transform and hostile correction — G1018/G1078

**Status:** LOCAL EXACT TRANSFORM PASS; original physical promotion FAIL/REPAIR.

The arbitrary-sector two-circle finite Fourier transform is exactly a product of Ramanujan sums, and the physical identity coefficient is `\varphi(c_1)\varphi(c_2)`. Hostile G1078 accepts the local transform but identifies the same unfolded-to-physical transfer gap in the proposed `Q^{-1}` component deletion.

## M1.5. Physical-first all-sector circle bypass — G1079/G1084

**Status:** STRICT-BLIND RECONSTRUCTED + INDEPENDENTLY CERTIFIED COMPONENT THEOREM.

Reorder the proof. Begin with an already physical M1 state; insert redundant circle/delta resolutions only in a dummy common quotient. Then the geometric offidentity remainder is
\[
\ll Q^{-1+o(1)}
\]
per physical state, and after the true physical envelope is restored,
\[
\boxed{\mathcal M_{off}\ll ARK^2Q^{-1+o(1)}}.
\]
This avoids the G1016 transfer error entirely.

Full identity-circle recombination is a reproducing operator equal to scalar one: circle/local-density geometry gives no additional saving on the hard identity state.

## M1.6. Internal square layer and parity-preserving cross products — G1020/G1082

**Status:** CERTIFIED COMPONENT + EXACT NORMAL FORM.

Affine semiprime-square hits are `K^{-1/2+o(1)}` sparse and therefore fixed-power negligible. On the remaining distinct-semiprime insertion level, crossed products
\[
x_1=q_2b_1,\qquad x_2=q_1b_2
\]
satisfy a fixed-target shift and preserve Möbius parity. This gives a clean arithmetic model but no free new sign.

## M1.7. Final circle-free covariance — G1084

**Status:** OPEN SUCCESSOR THEOREM, maximally compressed.

Let
\[
\gamma_K=\beta_K^{\ne}-\lambda_K.
\]
After all certified component deletions and complete physical recombination, the remaining core is
\[
\mathcal C_{phys}=
\sum_{\omega\in\mathscr P_{hard}}
\Omega_\omega\mu(q_{1,\omega})\mu(q_{2,\omega})
\gamma_K(b_{1,\omega})\overline{\gamma_K(b_{2,\omega})}.
\]
The desired theorem is
\[
|\mathcal C_{phys}|\ll ARK^{2-\delta}N^{o(1)}
\]
for some fixed `\delta>0`.

Termwise centering before the gain recreates the raw affine Möbius/Mertens channel. A successful theorem must see the actual prime-product centered coefficient coherently.

### Publication/deepening assessment for M1

The physical-first bypass is strong enough to state as a standalone theorem. A technical paper can present: the unfolded-transfer no-go, the corrected physical-first theorem, square-layer deletion, and the exact final parity-preserving insertion covariance conjecture.

---

# VI. I30: shifted-level double-Kloosterman and physical graph restriction

## I30.1. Irving moment baseline and early trims — Route214/241/252/290

**Status:** CERTIFIED COMPONENTS / BARRIER.

The printed Irving moment architecture has a `15/8` wall. Large cross-gcd states and close-product shifts are fixed-power deletable. After Wave26 trims, the hard family may impose large `|d|,|k|`, small relevant gcds, and a target energy
\[
P^{11/2-2\delta+o(1)}.
\]

## I30.2. Split quadratic geometry — Route297

**Status:** EXACT STRUCTURAL LEMMA.

With `c=b(b+d)` and `x=2b+d`,
\[
x^2=d^2+4c.
\]
The geometry is a split quadratic/split-torus orbit, not an irreducible real-quadratic norm. The common reciprocal kernel becomes one Kloosterman object modulo `c`, but current one-spectrum Kuznetsov/relative-trace technology does not match the required two-spectrum split orbit.

## I30.3. q-channel normalization repair — Route423/G1007/G1008/G1069

**Status:** HOSTILE-CERTIFIED NO-TAX THEOREM + NO-GO.

The coherent q/product-character transform removes a blind q-Cauchy tax, but the full q frame has constant-scale positive energy. It does **not** give an automatic physical `Q^{-1}` below the `P^6` baseline.

A sufficient new calibration is an actual structured restriction estimate such as
\[
M_Q\mathcal D_Q^{I30}\ll P^6/Q.
\]
The q-frame itself cannot supply this factor for arbitrary downstream Hilbert vectors.

## I30.4. h-weight low complexity — G950/G1013

**Status:** HOSTILE-CERTIFIED STRUCTURAL LEMMA.

After coherent cusp recombination, the physical h-weight is a common low-complexity smooth convolution family with `P^\varepsilon`-rank approximation. Weight irregularity is not the live obstruction.

## I30.5. Cross-conductor relative trace and fixed-D obstruction — G1012/G1072/G1074

**Status:** EXACT REDUCTIONS + NO-GOS.

A genuine pre-positive cross-`C_1,C_2` relative trace and product-modulus discriminant Bessel formula exist. Freezing the product modulus before positivity remains critical; its motion helps only if the discriminant moves jointly.

Equal-slope common-integer-discriminant families have only critical `P^{1+o(1)}` physical multiplicity, even after compatible lifts, and cannot meet the old transverse threshold. Formal cusp/spectral/r labels cannot be counted as entropy if they leave the repaired discriminant unchanged.

## I30.6. Canonical physical-graph theorem — Route439/G1076/G1077

**Status:** OPEN SUCCESSOR THEOREM.

The q calibration and discriminant/transverse spreading must be fused in one physical weighted energy on the actual graph in `(q,d,C,\Delta,h)` space. One cannot multiply two separately unearned black-box savings.

### Publication/deepening assessment for I30

This line is presently strongest as a barrier/reduction paper rather than a positive Goldbach theorem. The normalization repair and split-orbit geometry are valuable because they sharply rule out several tempting but false factor-counting arguments.

---

# VII. Cross-cutting analytic component theorems from earlier waves

The following earlier results remain reusable beyond one route.

## C1. Fouvry--Shparlinski signed-residual windows — Route153

**Status:** HOSTILE-CERTIFIED COMPONENT THEOREM.

For signed residual components, the theorem is legal in the explicit windows
\[
3\beta-3/2<\tau<2-3\beta
\]
or
\[
4\beta-2<\tau<3/2-2\beta,
\]
with `1/2<\beta<7/12`. For `\beta<4/7`, the union is continuous:
\[
3\beta-3/2<\tau<3/2-2\beta.
\]

## C2. Nonprimitive numerator descent — Route156

**Status:** CERTIFIED EXACT TRANSFER.

The Route153 signed-residual windows survive nonprimitive numerator descent without illegally restoring canceled signs.

## C3. Squarepart extension — Route160/161

**Status:** CERTIFIED COMPONENT REGION.

Cube-free `m=uv^2` introduces four explicit exponent constraints and yields a usable region `\beta<3/4`, `\nu>3\beta/2-7/8`; large squarepart collar `\nu>\beta-1/2` is trivial. Compatibility with selector/descent is audited.

## C4. T0 and Baker signed-residual deletion — Routes169/173

**Status:** CERTIFIED COMPONENT THEOREMS.

T0 deletion holds through `10/19<\beta<9/16`. Baker signed-residual closure covers `15/28<\beta<13/24`; combined with earlier routes, no fixed-margin structural survivor remains in the indicated subrange under that anatomy. The `9/16` wall is architecture-specific, not claimed universal.

## C5. Central rectangle — Route189

**Status:** CERTIFIED GEOMETRIC CLOSURE.

The full central rectangle `17/33\le S\le T\le9/17` closes the corresponding earlier Route119 family.

## C6. MPSSh / transition estimates — Routes235/275

**Status:** CERTIFIED EXPLICIT INEQUALITIES.

Two-split condition `68\beta+30\rho<39`; three-split `68\beta+69\rho<39`. Transition collars have exact `Z^{-1/4}` gain with explicit logarithmic restoration.

## C7. M1 high-shared-conductor graph — Route277

**Status:** HOSTILE-CERTIFIED COMPONENT THEOREM.

High shared conductor satisfies
\[
|M_{\ge D}|\ll ARK^2D^{-1}N^{o(1)}+ARKN^{o(1)},
\]
so `D=K^\gamma` gives a fixed `K^{-\gamma}` saving. The survivor has low shared conductor/physical gcd and huge lcm.

## C8. U1 transition equality exact-ratio geometry — Routes253/276/291

**Status:** CERTIFIED STRUCTURAL LEMMAS.

Zero shifts are governed by reduced-ratio geometry rather than an undifferentiated diagonal. Prime residual is literal diagonal; multiwindow residuals can have swaps. This distinction is load-bearing in later equality arguments.

---

# VIII. High-value negative results and proof-order guardrails

These are not failures to be discarded; they are reusable theorem-class exclusions.

1. **Signed-residual absolute-value guardrail:** preserve Möbius/root-number structure until the exact theorem boundary. Many early apparent gains vanish after sign-safe restoration.
2. **M2 sign-gauge no-go:** after positive level Parseval, multiplying by outer `\mu(D)` is a unitary sign gauge and gives no cancellation. Signed-level saving must occur before level positivity.
3. **U1 A0 identity-orbit no-go:** any decomposition which isolates the identity/principal mode and bounds it separately simply reproduces A0.
4. **Complete Kloosterman arbitrary-vector no-go (G1043):** the full matrix has exact norm `q` and saturating vectors. A new theorem must be coefficient-specific.
5. **M2 self-fourth saturation:** positive completed fixed-level fourth-moment/variance methods have a diagonal floor and cannot supply the robust extra logarithms by themselves.
6. **H4 ratio-smoothness no-go:** fixed `q=6` has fixed nonzero ratio shifts; smoothness alone cannot make a second finite difference logarithmically small.
7. **H4 exceptional bare-sign no-go:** the coherent exceptional branch carries the same `1/L(s,\chi)` pole in the outer coefficient; a local sign flip does not cancel it.
8. **M1 unfolded-shell transfer no-go (G1016/G1078):** a local high-shell ratio cannot be multiplied by the physical one-count envelope after shellwise positivity. The physical-first ordering of G1079 is required.
9. **M1 generic centering no-go:** termwise centered expansion can hide a fixed-power Mertens problem rather than solve it. The true prime-product coefficient must remain coherent.
10. **I30 q-frame calibration no-go:** removing a blind q-Cauchy loss is not the same as earning physical `Q^{-1}`. The natural coherent q frame is constant-scale.
11. **I30 formal-entropy no-go:** labels which do not move the repaired discriminant cannot be counted as new transverse entropy.
12. **Buchstab numerical-only guardrail:** an interval crossing does not promote a theorem unless source winner, moving cutoff, one-count, endpoint cleanup and fixed-N bridge are independently checked (G1028 is the clean warning).

---

# IX. Current minimal open theorem targets

The project has converged from a large exploratory tree to a small set of explicit covariance theorems.

## T-U1: physical pre-Cauchy covariance

For compact `K\Subset(9/16,7/12)`, prove for some fixed `\theta>0`
\[
\left|\frac1H\sum_{q\in\mathcal Q_{phys}}\frac{b_q}{q}
\sum_{z,k}\Gamma_q(z)\widehat B_q(k)S(z,k;q)\right|
\ll_K NH^{-\theta}N^{o(1)}.
\]
This would bypass both prime-residual A0 and the post-`4/7` wall.

## T-M2-R: balanced restricted-sampling energy

A strong clean form is
\[
\mathcal E_{bal}\ll E^2m^{1/2}d^{o(1)},
\]
or any exponent `\alpha<(1-\beta)/(3\beta-1)`. This would close the R branch with fixed power room.

## T-M2-S: signed super-lcm cross-level covariance

On `D_1\ne D_2`, `[D_1,D_2]>P^2L^C`, retain `\mu(D_1)\mu(D_2)`, both primes and material variables before positive level norm and gain a fixed logarithm/power.

## T-H4-E: exceptional quarter-power power saving

At `K\asymp q_*^{1/4}`, improve the proven `(\log q_*)^{-1/100}` to a factor whose negative logarithm dominates `\log\log N`; a fixed `q_*^{-\delta}` is more than sufficient.

## T-H4-P: polylog-prime transfer commutator

For `p<L^B`, pair the physical `(p,1)` and `(1,p)` target-gcd assignments with all boundary/localizer/root data retained and prove a fixed negative logarithm.

## T-H4-C: all-polylog-prime composite mixed commutator

For small squarefree composite `q` with every prime divisor `<L^B`, prove the background-stable two-prime second difference of the full physical coefficient has arbitrary fixed logarithmic saving.

## T-H4-D: heavy-packet signed determinant covariance

After the G1068 light/diagonal deletions, prove a fixed-log gain for the shared-displacement off-diagonal on heavy physical packets.

## T-M1: parity-preserving distinct-semiprime insertion covariance

Prove for some fixed `\delta>0`
\[
\left|\sum_{\omega\in\mathscr P_{hard}}
\Omega_\omega\mu(q_1)\mu(q_2)
\gamma_K(b_1)\overline{\gamma_K(b_2)}\right|
\ll ARK^{2-\delta}N^{o(1)}.
\]
The theorem must see the actual centered prime-product coefficient coherently.

## T-I30: fused physical graph restriction-relative trace

Prove one weighted operator theorem on the actual `(q,d,C,\Delta,h)` graph which simultaneously calibrates the q/defect mass and gains genuine moving discriminant/conductor power before positivity.

---

# X. Recommended article decomposition

1. **Restricted theorem paper:** Route434 as the main theorem; Route417/426 as historical steps; G1026/G1032 quarantined in an "unpromoted further improvements" appendix.
2. **Long exploration paper/monograph:** the full program architecture, theorem catalog, certified component results, barrier theorems, and current covariance frontier.
3. **Structural reductions paper:** G1043 U1 pre-Cauchy theorem, G1045 M2 high-factor theorem, G1051 M2 determinant covariance, G1059 H4 endpoint log theorem, G1068 H4 heavy/light theorem, and G1079 M1 physical-first bypass, with their precise open successor conjectures.

These three manuscripts are complementary: the first contains the strongest unconditional restricted-Goldbach theorem maintained internally; the second documents the research program; the third extracts reusable analytic/arithmetic lemmas independent of the final Goldbach conclusion.

---

## Final project status

The project has produced a nontrivial chain of fixed-target restricted-Goldbach theorems and many exact component/structural theorems. It has also narrowed the binary-Goldbach-directed routes to a small family of coefficient-specific covariance estimates. None of the maintained results proves binary Goldbach.

**Binary Goldbach remains OPEN.**
