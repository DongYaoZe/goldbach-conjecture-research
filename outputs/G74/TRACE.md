# G74 TRACE — dual-modulus orientation audit

Date: 2026-08-29  
Durable child id: `goldbach-g74-260829`  
Logical session: `s_cc9ff18ffc572954f06d8814`  
Active run: `r_8cf5899fbabb177aaf3b7c9b`

## 0. Scope / hard constraints

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G74.md`.
- Child write scope is stricter than the generic protocol: only `outputs/G74` may be modified.
- No Lean/lake. No push.
- Goal: reopen the exact Route006 triangular form with the complementary divisor `k` kept as the AP modulus and test whether this orientation genuinely avoids the balanced-semiprime high-divisor `d` family-size/log-budget obstruction.

## 1. Inputs read

Canonical parent routes read in full:

- `synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `synthesis/PARENT_ROUTE_011_high_k_BV_wedge.md`
- `synthesis/PARENT_ROUTE_018_unique_divisor_shell_obstruction.md`
- `synthesis/PARENT_ROUTE_019_FI_neutralization_and_trilinear_core.md`
- `synthesis/PARENT_ROUTE_026_semiprime_true_order_large_sieve_log_budget.md`
- `synthesis/PARENT_ROUTE_027_family_size_diagonal_barrier.md`
- `synthesis/PARENT_ROUTE_038_partial_cross_j_positive_m_slots.md`
- `synthesis/PARENT_ROUTE_045_stable_tail_prime_triple.md`
- `synthesis/PARENT_ROUTE_049_stable_tail_tau3_Goldbach_circularity.md`
- `synthesis/PARENT_ROUTE_050_Omega4_binary_Mobius_kernel.md`
- `synthesis/PARENT_ROUTE_051_F4_pair_energy_barrier.md`

Prior hostile audits read:

- `outputs/G60/RESULT.md` plus the relevant full TRACE sections on Route038, localization, the `Omega=4` endpoint, roughness and log aggregation.
- `outputs/G63/RESULT.md` plus the relevant full TRACE sections on Route006 compatibility, Maynard `Triple`, the reflected-coefficient mismatch, Iwaniec crop, and the long-Lambda survivor.

The primary-source theorem facts used below are not newly promoted: where needed I rely only on theorem interfaces already source-audited in G60/G63 (Maynard/Lichtman/Iwaniec) and independently rederive the G74 orientation algebra.

## 2. First exact algebra check: the apparent `mu(k)` phase is not free

Route006 on a dyadic `k` block has the physical part

\[
\sum_{k\sim H}\mu(k)
\sum_{\substack{n<N-\alpha k\\n\equiv N\pmod k}}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}.
\]

Put `m=N-n=kd`. Then `d>alpha` and

\[
\log\frac{k}{m}=-\log d,
\qquad
\mu(k)\mu(kd)=\mu(d)\mu^2(kd)
\]
for all positive integers `k,d`. Hence the physical block is exactly

\[
P_H=-\sum_{k\sim H}\sum_{d>\alpha,\,kd<N}
\mu(d)\mu^2(kd)(\log d)\Lambda(N-kd).
\tag{G74.1}
\]

This is Route011/019 viewed without first declaring `d` the modulus. The outer `mu(k)` has disappeared **before any inequality**. Therefore a method that both (i) uses the exact divisibility `k|N-n` and (ii) claims a free random phase from the original `mu(k)` is double-counting cancellation.

The block mean is a different object: its `mu(k)/phi(k)` is not neutralized because no divisibility condition is imposed there. On root-scale blocks its initial-sum difference is precisely the zeta-zero-free-region cancellation mechanism already isolated in Route011. Thus the unresolved physical term, not the mean, is where any new gain must occur.

## 3. Reproducibility probe planned

Create `dual_orientation_probe.py` to check:

1. `mu(k)mu(kd)=mu(d)mu^2(kd)` on a finite box;
2. the exact equality between the raw triangular `k`-modulus physical block and (G74.1), including strict `d>alpha`;
3. equality after swapping summation order to the `d`-first orientation;
4. a simple log-ledger model distinguishing sparse-modulus gain from sparse-coefficient `L2` gain.


## 4. Character audit with `k` kept as modulus

Before using the quotient `d`, split

\[
\log\frac{k}{N-n}=\log k-\log(N-n).
\]

For fixed target `N`, the two prime-side sequences

\[
a_N(n)=\Lambda(n)\mu(N-n),\qquad
b_N(n)=\Lambda(n)\mu(N-n)\log(N-n)
\]
are independent of `k` (the moving endpoint `Y_k` is handled separately).  Thus on `(k,N)=1`, modulo the standard correction from prime powers sharing a prime with `k`, character orthogonality schematically writes

\[
D_k=\frac1{\varphi(k)}\sum_{\chi\ne\chi_0}\overline{\chi}(N)
\left(\log k\sum_{n<Y_k}a_N(n)\chi(n)-\sum_{n<Y_k}b_N(n)\chi(n)\right)+\text{local correction}.
\tag{G74.2}
\]

This is a legitimate generic-large-sieve interface, but it is too weak.  At `k~Q~x^(1/2)` the modulus family is dense.  The reflected Möbius factors do not make the `L2` norm sparse: trivially

\[
\sum_{n\ll x}|a_N(n)|^2\le\sum_{n\ll x}\Lambda(n)^2\ll x\log x,
\]

and the `b_N` channel is one logarithm larger.  Once Cauchy/quadratic norms are taken, the outer `mu(k)` has absolute value one and contributes no saving.  A classical root-scale character large sieve therefore remains at the no-saving endpoint (up to logs).

The tempting response is to isolate the dangerous balanced-semiprime quotient

\[
d=\frac{N-n}{k}=pr.
\]

But then the coefficient becomes

\[
1_{(N-n)/k\in\mathcal S}\,\mu((N-n)/k)\log((N-n)/k),
\tag{G74.3}
\]

which depends jointly on `n` and the modulus `k`.  It is no longer one coefficient sequence to which the usual character large sieve or Maynard/Lichtman AP propositions can be applied.  If instead one parametrizes `n=N-kd`, the congruence is automatic and the character is constant on the support (`chi(n)=chi(N)`): the problem has become the fixed-target product equation, not a conventional AP-discrepancy problem.

So the `k` orientation faces a fork:

1. keep an admissible `k`-independent reflected coefficient and lose the semiprime sparsity completely; or
2. expose the semiprime `d` anatomy and thereby create a modulus-dependent quotient coefficient outside current AP/large-sieve interfaces.

This is the first decisive theorem-interface mismatch specific to the proposed orientation.

## 5. Exact logarithmic ledger

Write `L=log Q` and take the balanced root box `Q~x^(1/2)`.

### 5.1 `d` as structured modulus (Route026 architecture)

Balanced semiprime moduli have about `Q/L^2` elements and total primitive-character family size of order `Q^2/L^2`.  Granting the ideal true-family-size quadratic constant, the `1/phi(d)` normalization and Cauchy give the unweighted discrepancy scale

\[
\frac{x}{L^2}.
\]

The exact derivative coefficient `log d~L` then gives

\[
\boxed{x/L}.
\tag{G74.4}
\]

This is Route026's one-log deficit relative to the universal `x/L^2` dyadic witness target.

### 5.2 `k` as dense modulus, semiprime `d` moved into a coefficient

Even grant an unrealistically favorable decoupling in which the semiprime quotient becomes one ordinary coefficient sequence in a `d`-variable.  Without the derivative, its support density `L^-2` gives only

\[
\|1_{d\in\mathcal S}\|_2\asymp \sqrt{Q}/L,
\]

namely **one** logarithm in an `L2` norm, not two.  Restoring `log d~L` gives

\[
\|(\log d)1_{d\in\mathcal S}\|_2\asymp\sqrt Q.
\tag{G74.5}
\]

Thus the entire semiprime density gain is spent by the derivative before the dense `k`-modulus large sieve is even used.  The optimistic generic Cauchy scale reverts to

\[
\boxed{x}
\tag{G74.6}
\]

(up to coefficient logs).  This is one logarithm worse than the ideal Route026 `d`-modulus ledger.  In the exact problem the situation is no better, because (G74.3) is not actually a decoupled coefficient.

The task-local probe records these log exponents as

- `d_as_modulus_generic_weighted`: `L^-1`;
- `k_as_modulus_optimistic_semiprime_coefficient_weighted`: `L^0`.

### 5.3 Coarse localized `F4`

Route051 shows that the actual coarse `F4` pair coefficients already have multiplicative energy

\[
E(P)\asymp P^2\log P,
\]

and the distinguished-log pair has an extra two powers in its squared norm.  Consequently even the `d`-as-modulus ideal true-family-size `2+2 -> Cauchy` argument returns order `x`, not `x/L`.  Therefore on this particular hardest coarse F4 architecture the two naive orientations tie at the bad order `x`; the `k` orientation still does not improve it and additionally suffers the quotient-coefficient interface failure.

This distinction matters: `d`-as-modulus is strictly better in the generic semiprime character ledger, but the special F4 multiplicative-energy cost can consume that advantage.  There is no theorem-free global ordering of all conceivable pre-Cauchy methods.

## 6. Signed `mu(k)` and Friedlander--Iwaniec neutralization

The original Route006 notation makes `mu(k)` look like an inter-modulus phase.  In the physical term it is not available independently:

\[
\mu(k)\mu(N-n)=\mu(k)\mu(kd)=\mu(d)\mu^2(kd).
\]

Hence any argument that opens the exact divisibility and then still claims square-root cancellation from `mu(k)` has counted the same parity sign twice.

This is exactly Route019's FI warning.  With a schematic FI inner factor `mu(dk)`, taking `gamma(k)=mu(k)` is the maximally neutralizing choice:

\[
\gamma(k)\mu(dk)=\mu(d)\mu^2(dk).
\]

The `k`-parity is removed, not exploited.  The mean term does retain `mu(k)/phi(k)`, but in the root-adjacent blocks that mean is already super-logarithmically small by the Huang--Li/zero-free-region initial-sum difference used in Route011.  It is not the obstruction.

A genuinely new dispersion theorem could of course keep the signed `k`-sum before Cauchy without first opening the quotient.  Nothing here disproves such a theorem.  But it would have to exploit a joint fixed-reflection correlation involving `mu(k)` and `mu(N-n)`; after the exact product constraint is opened it is precisely cancellation in the complementary `d`-parity/binary-product kernel.  It is therefore a new parity-breaking input, not a free consequence of choosing the other orientation.

## 7. Divisor switching is an equivalence, not a logarithmic gain

In the root block the exact physical double sum is

\[
-\sum_{k\sim H}\sum_{d>\alpha,\,kd<N}
\mu(d)\mu^2(kd)(\log d)\Lambda(N-kd).
\tag{G74.7}
\]

Switching the order gives

\[
-\sum_{d>\alpha}\mu(d)\log d
\sum_{k\sim H,\,kd<N}\mu^2(kd)\Lambda(N-dk),
\tag{G74.8}
\]

which is exactly the Route011 physical form.  For fixed `d`, the prime variable runs in an interval and residue class modulo `d`; for fixed `k`, it runs in a residue class modulo `k`.  The derivative stays attached to `d` in either description.

Thus ordinary divisor switching cannot move the logarithm onto a harmless variable or create another sparse family.  It simply chooses whether the structured semiprime `d` is exposed as a modulus (useful to current structured-modulus theorems) or hidden as a quotient coefficient (bad for those theorems).

Route018 supplies a hostile sanity check: a dangerous semiprime complement `d=pq` can occur with a unique shell divisor `k=ell`, even with `k` prime.  Therefore no algebraic implication says that the corresponding `k` family is itself balanced-semiprime, sparse, or factorable in a way that recovers the lost family-size logs.

## 8. HB cross-j survivor with `k` retained

Apply order-5 HB to the prime-side variable `n` and perform Route038's cross-j cancellation before factorwise localization.  For the first `t=2`, `Omega(R)=4` survivor write

\[
n=AR,
\]

with coefficient `c_U(A) beta_4(R) log R`.  The exact physical condition is then

\[
\boxed{AR+kd=N.}
\tag{G74.9}
\]

The Route006 external weight is safe through the cross-j algebra, but opening (G74.9) again neutralizes `mu(k)` and leaves the high-divisor Möbius derivative.  Equivalently Route050 packages it as the binary kernel

\[
\mathcal K_{N,\alpha}(N-AR),
\]

whose physical part is the high-divisor sum

\[
-\sum_{d\mid N-AR,\ d>\alpha}\mu(d)\log d.
\]

Using `-(mu(d)log d)=(Lambda*mu)(d)` gives `d=pb` and the still more explicit pre-Cauchy equation

\[
\boxed{AR+p b k=N}
\tag{G74.10}
\]

with weights `(log p)mu(b)mu^2(pbk)` on the complement side.  There is no surviving `mu(k)` phase.

This is the correct place for a genuinely new pre-Cauchy dispersion/Kuznetsov/Poisson argument.  But such an argument must estimate a fixed-target binary additive equation between two multiplicative products while retaining `c_U(A)` and `mu(b)` (or the equivalent high-divisor kernel).  That is Route050's theorem target.  Calling `k` the modulus does not turn (G74.10) into an existing one-coefficient AP theorem.

## 9. Stable-tail cell with `k` retained

G63 verified that the completed pure tail may be collapsed first to

\[
-\Lambda*H^{*3}
\]
while retaining all Route006 external total-product weights, including the dyadic `k` block.  Thus the algebraic collapse is compatible with the proposed orientation.

The actual `k`-modulus AP cell nevertheless still carries

\[
\mu(N-n)\log\frac{k}{N-n}.
\tag{G74.11}
\]

Maynard `Triple` controls a bare post-compression `Lambda*H^3` AP discrepancy (with a short `Lambda` slot), but not the extra coupled reflected coefficient (G74.11).  G63 already source-audited this precise hypothesis mismatch.  Replacing (G74.11) by the quotient `d=(N-n)/k` merely returns `-mu(d)log d` and the product equation above.

Therefore the stable-tail compression also confirms the same dichotomy: keep a conventional `k`-AP coefficient and face a reflected-Möbius theorem mismatch, or expose `d` and return to the high-divisor parity kernel.

## 10. Hostile verdict

1. **Exact physical algebra:** `k`-as-modulus and `d`-as-modulus are exact reindexings.  Neither is intrinsically mathematically weaker for a hypothetical theorem that treats the full pre-Cauchy product equation.
2. **Free signed `mu(k)` gain:** refuted.  It neutralizes exactly against `mu(N-n)` on the physical support.
3. **Generic current character toolkit:** `k`-as-modulus is strictly less favorable in the balanced-semiprime cell.  Moving semiprime sparsity from the modulus family into one coefficient loses a square root of the density gain, and `log d` spends what remains; the optimistic ledger is `x`, versus `x/log x` for ideal true-family-size `d` moduli.
4. **Actual coarse F4:** both naive Cauchy architectures are already at order `x` because Route051's pair energy consumes the `d`-modulus advantage.  This is a tie at a bad scale, not an escape for `k`.
5. **First `k`-orientation theorem-interface mismatch:** if one tries to exploit semiprime `d`, the coefficient is the modulus-dependent quotient (G74.3), outside ordinary one-sequence AP/large-sieve theorems.  If one refuses that transformation, the first specialized stable-tail interface already fails on the coupled reflected `mu(N-n)` coefficient (G63).
6. **First genuinely orientation-neutral open theorem:** a pre-Cauchy fixed-target estimate for (G74.9)/(G74.10), equivalently Route050's binary Möbius kernel, retaining the complement-side sign before Cauchy.
7. **Goldbach:** remains open.

## 11. Finite reproducibility

`dual_orientation_probe.py` checked `mu(k)mu(kd)=mu(d)mu^2(kd)` for `k,d<80` and compared the raw triangular, neutralized `(k,d)`, and switched `d`-first blocks for four finite examples.  The three values agreed in every case:

- `(N,alpha,H)=(120,5,4)`: `27.4411822422`;
- `(200,7,5)`: `21.6298585685`;
- `(420,9,8)`: `172.529775838`;
- `(840,11,12)`: `488.486230262`.

The script exits with `All assertions passed.`  The finite checks are diagnostics only; the identities above are algebraic.


## 12. Final hostile correction: switching alone is neutral, but reciprocal pairing before absolute values is not

The first pass correctly proved that merely rewriting the ordered double sum `k`-first or `d`-first creates no gain.  That statement was too strong if interpreted as ruling out **symmetrizing the two orientations before Cauchy**.  The final adversarial pass therefore pairs the actual ordered physical terms `(k,d)` and `(d,k)` whenever both belong to the Route006 domain.

For the ordered term

\[
T(k,d)=-\mu(d)\mu^2(kd)(\log d)\Lambda(N-kd),
\]

the reciprocal term is

\[
T(d,k)=-\mu(k)\mu^2(kd)(\log k)\Lambda(N-kd).
\]

Both terms are present exactly on the mutual-high domain

\[
\alpha<k<K,\qquad \alpha<d<K,\qquad kd<N.
\tag{G74.12}
\]

Hence, on squarefree support,

\[
\boxed{
T(k,d)+T(d,k)
=-\{\mu(d)\log d+\mu(k)\log k\}\Lambda(N-kd).
}
\tag{G74.13}
\]

Since `mu(k)mu(d)=mu(kd)`, the parity of the total complement gives an exact dichotomy.

- If `Omega(kd)` is odd, `mu(k)=-mu(d)` and
  \[
  \boxed{T(k,d)+T(d,k)
  =\mu(d)\log(k/d)\,\Lambda(N-kd).}
  \tag{G74.14}
  \]
  In one common dyadic root cell, `|log(k/d)|<=log 2`; over the whole Route006 mutual root band it is at most `log(K/alpha)=O_L(log log N)`.
- If `Omega(kd)` is even, `mu(k)=mu(d)` and
  \[
  \boxed{T(k,d)+T(d,k)
  =-\mu(d)\log(kd)\,\Lambda(N-kd).}
  \tag{G74.15}
  \]
  No derivative-log saving occurs.

Thus the dual orientation exposes a **real pre-Cauchy cross-parity gain** on the odd-total-parity mutual-high sector.  In the canonical `d=pr` balanced-semiprime layer, a prime complementary `k` gives exactly `log(k/d)` instead of `-log d`.  This is not the generic `k`-modulus character large sieve; it uses both orientations simultaneously.

The strengthened finite probe verifies (G74.14)-(G74.15), the same-dyadic `log 2` bound, and the exact mutual-high domain criterion.

### Why this does not overturn the main no-escape conclusion

1. The pairing does **not** exist when one complementary factor is outside the mutual-high band.  For `k` a fixed power below `sqrt N`, its partner `d` is a fixed power above `sqrt N` and generally cannot re-enter as a Route006 modulus `d<K`; Route018's unique-shell examples live precisely in such asymmetric regimes.
2. The pairing is an identity for the **physical divisor part**, not for each centered `D_k`.  The `-1/phi(k)` mean has no divisor involution.  The whole root-adjacent mean may be removed first by Route011's already-audited zero-free-region estimate, but a factorization-sensitive sub-mean cannot simply be paired.
3. Opposite-parity pairing removes the derivative-sized `log N` down to `O(1)` in one transpose-paired dyadic cell, or `O(log log N)` over the full polylog root band.  Combining this with Route026's ideal unweighted semiprime-family scale `x/log^2 x` reaches the **critical endpoint** `O(x/log^2 x)` per comparable cell (or incurs a `log log x` factor over the whole band); it does not by itself provide the required little-o or a favorable constant.
4. Same-parity/even `Omega(kd)` is the exact first survivor: the coefficient remains `+-log(kd)`.  This is the sieve-parity obstruction in dual-orientation form.
5. Route051's coarse F4 pair-energy logarithm is an internal coefficient-energy cost and is not automatically removed by complement-side `k<->d` pairing.  Thus the F4 barrier still requires a specialized pre-Cauchy/square-function mechanism.

The corrected final verdict is therefore: **pure `k`-as-modulus does not beat the barrier, but symmetrizing the two orientations before absolute values yields a genuine odd-parity root-band logarithmic cancellation.  The first stable survivor is even total complement parity, together with the theorem-interface problem of preserving this transpose pairing through centering and multilinear estimates.**

## 13. Completion hash

RESULT.md SHA-256: `9e45bf422209fe6ec560fd54d2eb02f73b8f64ceebc88d7212fe768986d61beb`.
Completion reference: `sha256:9e45bf422209fe6ec560fd54d2eb02f73b8f64ceebc88d7212fe768986d61beb`.


LWS child-complete returned durable_task_status=completed, generation=1, protocol_revision=4, legacy_task_state=COMPLETED.

