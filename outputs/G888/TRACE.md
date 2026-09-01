# G888 TRACE — q-coherent overlap + nonseparable common-k/discriminant trace

Date: 2026-09-01
Durable logical session: `s_065db88309ba0c1e0891b952`

## T00 — task/protocol fence

Read `tasks/G888.md` and `00_RESEARCH_PROTOCOL.md` before mathematical work.

Task target: integrate the sharp G837 common-q/product-character Bessel gain with the G792/G838 nonseparable pair/common-k geometry in one estimate, and decide whether the residual `P^(2 delta)` can come from transverse common-k/discriminant cancellation.

Hard fences used throughout:

- one fixed adversarial even Goldbach target `N`;
- no target averaging;
- no reuse of Mobius/kappa/root-number signs already erased by inherited positivity;
- no Lean/lake;
- no push;
- all writes restricted to `outputs/G888`.

## T01 — dependency gate and dispatch chronology

Hash-valid frozen positive inputs at the G888 gate:

- G792 RESULT SHA-256 `de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1`;
- G837 RESULT SHA-256 `ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1`;
- G838 RESULT SHA-256 `8031405dbbefa700a07f460d5320c2698e28ef0d7dfd8dfe114365a7205e09f1`.

Relevant supporting frozen inputs also inspected:

- G839 RESULT SHA-256 `b01fd63a0f27252d74c0483c8c6f6aa7f36204ff092c9a63dd804d21703728b0`;
- G840 RESULT SHA-256 `9efae875d4ccfa88115caee2858d2bdf25d56465189700bbd2bc49191bfdb0ef`;
- G649 RESULT SHA-256 `01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493`.

Special dispatch chronology required by G888:

- G824 was unfinished at dispatch, but by the G888 dependency gate its `RESULT.md` was read-only and `RESULT.sha256` matched SHA-256 `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`. It is an M2 result and was not needed positively for G888.
- G830 still had no final `RESULT.sha256` and its `RESULT.md` was not read-only. It was therefore not used positively.
- tasks G886/G887 exist, but no `outputs/G886` or `outputs/G887` existed at the gate. Their hoped exact discriminant-map/top-conductor results are unavailable evidence.

## T02 — frozen quantitative I30 ledger

From G649/G792/G837/G838:

`E_raw = P^(6+o(1))`,
`E_target = P^(11/2-2 delta+o(1))`,
with maintained `0<delta<1/4`.

Thus the missing energy gain is `P^(1/2+2 delta)`.

At top DFI scale `Q=P^(1/2+o(1))`, a full coherent common-q/r channel can account for at most `Q^-1=P^-1/2+o(1)`, leaving the residual target `P^-2 delta+o(1)`.

G840 gives the useful overlap-refined form. If `q=P^(alpha+o(1))` and the certified overlap exponent is `theta`, then after a full coherent q-channel the still-needed power is

`P^-max(0, 1/2+2 delta-theta-alpha)+o(1)`.

At top scale this is `P^-max(0,2 delta-theta)+o(1)`.

## T03 — first compatibility audit: strongest G837 versus strongest G838

G837 proves the scalar product-character transform

`R_q(d;psi)=q^-1 sum_r^* conjugate(psi(r)) e_q(-rd)`

and the Hilbert-valued q-Bessel estimate after *all* common-r dependence has been isolated into this scalar transform. Its downstream vector may depend arbitrarily on `d,k`, but not on a still-live `r` variable.

G792/G838's strongest discriminant mechanism is different. In the positive pair square the hard O x O geometry still carries `(r,r')`, and the hoped discriminant is `Delta_{r,r',d,...}`. G838 explicitly records that the exact arithmetic `r,r',d -> Delta` map is not yet printed by the source-level pair construction.

Therefore the strongest forms cannot simply be chained:

- scalarize `r` first to use G837: the presently-unproved moving `r,r'` discriminant information may be lost;
- retain the moving `r,r'` pair orbital packet: G837's scalar product-character theorem no longer applies as a black box.

This is the first main G888 obstruction.

## T04 — exact new discriminant correlation identity

To test whether the residual power is dimensionally available, derive a source-free finite-field lemma.

For an odd prime `p`, let `chi_p` be the Legendre symbol. For residues `x,y`,

`sum_{Delta mod p} chi_p((x-Delta)(y-Delta))`

is exactly

- `p-1` if `x=y mod p`;
- `-1` otherwise.

Proof: if `x=y`, every term except `Delta=x` is a nonzero square. If `x!=y`, the quadratic polynomial has two distinct roots and the standard elementary complete quadratic-character correlation is `-1`; this can also be verified by the substitution `(x-Delta)/(y-Delta)` which bijects away from one exceptional value.

Applied with `x=h1^2`, `y=h2^2`, this is the complete-discriminant Gram kernel.

## T05 — balanced semiprime discriminant Bessel lemma

Let `C=p1 p2`, with distinct odd primes `p_i` both comparable to `P`, and let

`chi_C=chi_{p1} chi_{p2}`.

For a coefficient sequence `b_h` on an interval of length `H <= P (log P)^B`, define

`S_b(Delta)=sum_h b_h chi_C(h^2-Delta)`.

CRT factorization gives the exact Gram entry

`K_C(h1,h2)=prod_{p|C} kappa_p(h1,h2)`,

where `kappa_p=p-1` if `h1^2=h2^2 mod p`, and `kappa_p=-1` otherwise.

For fixed `h1`, count `h2` by collision type. A congruence `h2^2=h1^2 mod p` has only the two residue classes `h2=+-h1 mod p`, hence `O(H/p+1)` points in the interval. Simultaneous collision modulo both primes has at most four CRT residue classes modulo `C`, and `H<<C`, hence `O(1)` points. Therefore the normalized absolute row sum satisfies

`C^-1 sum_{h2} |K_C(h1,h2)| <<_B P^o(1)`.

Schur's test yields the exact new Bessel interface

`(1/C) sum_{Delta mod C} |S_b(Delta)|^2 << P^o(1) sum_h |b_h|^2`.

For the fixed smooth Fourier weights in G838, truncate the rapidly decaying h-tail at `P (log P)^B`; the discarded tail is smaller than any prescribed log/power after choosing B. Thus the same power ledger applies.

This lemma is elementary and uses no external theorem.

## T06 — sampled-discriminant consequence and required transverse rank

Let a finite state family `Z` map to discriminants `Delta_z mod C`, with maximum fiber multiplicity `mu`.

If the same h-vector `b` is used throughout the family, then

`sum_{z in Z}|S_b(Delta_z)|^2 <= mu sum_Delta |S_b(Delta)|^2`

and hence

`sum_z |S_b(Delta_z)|^2 << mu C P^o(1) ||b||_2^2`.

Pointwise Cauchy would give

`sum_z |S_b(Delta_z)|^2 <= |Z| H ||b||_2^2`.

Thus the complete-discriminant Bessel resource gives the energy gain

`G_Delta = |Z| H/(mu C)`.

On the balanced I30 model `C~P^2`, `H~P`, write effective distinctness

`|Z|/mu = P^(1+rho+o(1))`.

Then the gain is `P^(rho+o(1))`.

At top q scale on overlap exponent `theta`, the residual target is `P^-max(0,2delta-theta)`. Therefore the discriminant state needs

`rho > max(0,2delta-theta)`,

i.e.

`|Z|/mu >= P^(1+max(0,2delta-theta)+epsilon)`

for a strict fixed power.

Worst coprime top cell (`theta=0`): need effective distinctness `P^(1+2delta+epsilon)`. Since `delta<1/4`, this exponent is strictly below `3/2`.

A complete discriminant family (`|Z|/mu~C=P^2`) gives a full `P^-1` energy improvement, which is far stronger than `P^-2delta`.

## T07 — why coefficient coherence is essential

The sampled Bessel lemma is not a theorem for arbitrary moving h-vectors `b_z`.

If `b_z` is permitted to depend adversarially on `Delta_z`, choose it aligned with the vector `h -> chi_C(h^2-Delta_z)` on the physical h-window. Then every individual trace can have size comparable with its Cauchy maximum. The discriminant family can saturate separately at each state.

Thus a positive attachment requires one of:

1. one common h-vector on a large transverse family;
2. a `P^o(1)`-rank decomposition into common h-vectors;
3. a new joint estimate which controls the moving weights directly.

G838's actual schematic weight is `W_{q,r,r',d}(h)` and its low-rank/coherent separation across the needed discriminant family has not been certified.

This reproduces, in discriminant language, G840's exact warning that a tight frame gives no saving for a family of inputs `X_d` that moves with the frame line.

## T08 — state-count resource audit: where the extra dimension can come from

At the top scale `q~Q=P^(1/2)`:

- one fixed q has about `q^2=P` ordered `(r,r')` states;
- the balanced discriminant modulus has `C~P^2` residues;
- dual character length is `H~P`.

Therefore `(r,r')` variation alone provides only `C/H=P` candidate states. This is exactly the threshold at which the complete-discriminant Bessel estimate merely matches pointwise Cauchy; it produces no extra fixed power.

The fixed-target I30 packet also has the physical far shift `d` ranging on the P scale (`a,b~P`, `d=a-b`, with the far collar only removing a smaller region). Thus `(r,r',d)` has dimensional size about

`q^2 P ~ P^2 ~ C`.

If the exact map `(r,r',d)->Delta mod C` is bounded-to-one and the h-weight is coherent, this is enough to populate a complete discriminant family and obtain the potential `P^-1` energy gain.

This identifies the decisive transverse variable:

**the extra power cannot be credited to r,r' geometry alone; it must use genuine d/discriminant transversality (or an equivalent additional arithmetic dimension).**

Using variation in q itself to inflate the discriminant count would risk counting the same top `Q=P^(1/2)` resource already recovered by G837. Moreover the orbital conductor C may move with q. G888 therefore does not count q twice.

## T09 — one-estimate formulation

At a factorized product-character interface, G837 is Hilbert-valued. Let `Y_{q,a}(d)` be the entire downstream G792 common-k/pair object (including its discriminant transform) in one Hilbert space, *provided* it is independent of the already-transformed r variable. Then G837 gives directly

`sum_d || sum_{q~Q,a} lambda_{q,a} R_q(d;psi_{q,a}) Y_{q,a}(d)||^2`

`<< P^o(1) M sum_{q,a,d} ||Y_{q,a}(d)||^2`.

This is the legal way to place the q-Bessel step around the pair geometry: q is not split before the r transform, and k/discriminant data remain in the downstream Hilbert vector.

If the RHS pair vectors then satisfy the coherent sampled-discriminant Bessel hypothesis of T06/T07 on the same physical packet, the residual `P^-2delta` can be supplied there. This is not reusing a sign or a q-density after positivity; the two resources are distinct coordinates of one block operator.

But the certified actual interface does not yet establish the needed factorization/coherence. Consequently this is a conditional composition theorem, not an I30 deletion.

## T10 — overlap-refined combined endpoint

Use G840's frozen overlap ledger. For `q=P^(alpha+o(1))` and overlap exponent `theta`, after a full coherent q-channel the residual exponent is

`r(alpha,theta)=max(0,1/2+2delta-theta-alpha)`.

A sufficient new joint theorem on the discriminant side is an energy gain `P^-rho` with

`rho > r(alpha,theta)`.

At top scale this is `rho>max(0,2delta-theta)`.

Thus:

- `theta>=2delta`: top overlap cell needs no extra discriminant power once the q-channel is realized;
- `0<=theta<2delta`: needs only `P^-(2delta-theta)`;
- worst coprime cell `theta=0`: needs exactly `P^-2delta`.

The exact semiprime discriminant Bessel resource is capable of `rho=1` under full transversality/coherence, so the dimension budget is more than sufficient for every maintained `delta<1/4`.

## T11 — literature probe, comparison only

A current web/primary-metadata probe considered whether a pointwise Burgess-style theorem could bypass the missing discriminant averaging.

Checked publisher metadata for D. A. Burgess, *On the Quadratic Character of a Polynomial*, J. London Math. Soc. 42 (1967), 73--80, DOI `10.1112/jlms/s1-42.1.73`, and current composite-modulus Burgess literature. Standard composite Burgess results found concern linear Dirichlet character sums; no source-safe theorem was adopted that gives the required uniform fixed-power estimate for the actual moving semiprime-modulus sums `chi_C(h^2-Delta)` at the G838 interface.

No external theorem from this probe is used positively in G888. The new positive lemma T04--T06 is proved directly.

## T12 — finite diagnostics

Created `outputs/G888/CHECKER.py` and saved `CHECKER.txt`.

It verifies:

- the exact prime complete-discriminant correlation identity in 373 local cases;
- normalized semiprime Gram row sums on several balanced examples;
- maintained `delta<1/4` implies a hypothetical full `P^-1` discriminant resource is stronger than the residual `P^-2delta`;
- worst-cell effective-distinctness threshold is `P^(1+2delta+o(1))`.

Saved output begins `G888 CHECKER PASS`.

Finite checks are diagnostic only.

## T13 — conclusion to preserve in RESULT

New proved content:

1. exact balanced-semiprime complete-discriminant Bessel lemma;
2. exact sampled-discriminant multiplicity/gain formula;
3. resource count showing r,r' alone is critical, while r,r',d has enough dimension in principle;
4. exact compatibility diagnosis between G837 scalar r transform and G838 moving r,r' discriminant packet;
5. overlap-refined exponent target for a future single joint q/discriminant estimate.

Final status:

- the extra `P^(2delta)` **can arise quantitatively** from transverse common-k/discriminant cancellation if bounded-fiber discriminant variation and coefficient coherence are proved;
- those attachment hypotheses are not currently certified;
- strongest existing G837 and G838 interfaces cannot simply be multiplied or black-box composed without losing precisely the moving r,r' information needed for the transverse theorem;
- G886/G887 remain the natural missing attachment tasks and have no returned outputs at this gate;
- I30 OPEN;
- Goldbach OPEN.
