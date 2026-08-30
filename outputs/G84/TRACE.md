# G84 TRACE — global reciprocal-pairing / transpose-packet hostile audit

Date: 2026-08-29
Durable child: `goldbach-g84-260829`
Logical session: `s_de4a411a3edd7a2de40201a6`
Active run: `r_9b33776bf88a8cd3f2c9170d`

Status: mathematical audit complete; final RESULT hash computed; durable child completion recorded below.

Hard constraints observed: only `outputs/G84/` was written; no Lean/lake command; no push.

## 0. Protocol and task

Read in full:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G84.md`.

G84 asks whether the exact G70/G74 reciprocal physical coefficient

`C(k,d)=-mu(d) log d-mu(k) log k`

can be retained globally by a symmetric two-dimensional `(log k,log d)` partition paired with its transpose before Cauchy/absolute values. Mandatory audits are odd/even total parity, root-block mean removal, product/end-point boundaries, packet count, the small-complement remainder, and compatibility with Route010's one-bad-block witness.

## 1. Parent material and primary sources actually read

Mandatory parent routes read in full:

- Route006, both exact triangular and BV signed-scalar forms;
- Route010 exact joint-margin extremizer;
- Route014 budgeted one-hole extremizer;
- Route026 semiprime true-order large-sieve log budget;
- Route027 family-size diagonal barrier;
- Route053 reciprocal high-divisor log difference.

Mandatory predecessor audits/results read in full:

- G57;
- G70;
- G74;
- G76, G77, G78, G79, G80, G81.

Direct primary-source checks relevant to this child:

1. Huang--Li local primary TeX `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`, SHA-256 `9b9a204484ea053eac27eca53ff515075fb6c48bf29f7550711cfb2983f8ee4f`. Their quoted Goldston--Yildirim lemma explicitly assumes `log N << log R`; this is the hypothesis used by Route011/G57 to remove an unfiltered root-block mean. The source also confirms the exact complementary-divisor change of variables in their `S_2(alpha)` treatment.
2. Assing--Blomer--Li local source `literature/assing_blomer_li_2005.13915.tex`: Theorem `thm-a` is a Titchmarsh divisor theorem, while `PrimeAp` is a prime-AP theorem with a specific weighted-modulus interface. Neither statement is a theorem for the sign-separated reciprocal packet below.
3. Maynard, *Primes in arithmetic progressions to large moduli III*, cached primary text `outputs/G58/_maynard_uniform.txt`: the completely uniform theorem requires conveniently sized modulus factors (e.g. a factor near `x^(1/10)` in the weak-error theorem); the good-error theorem has a three-factor geometry. The text explicitly flags the hard four factors of length `x^(1/4+O(delta))`. This does not supply an automatic estimate for a balanced semiprime-versus-prime transpose packet.

No new literature claim is promoted beyond the interfaces directly inspected or already source-audited by the mandatory predecessors.

## 2. Exact physical decomposition before any inequality

Write `m=N-n=kd` on the squarefree physical support. Route006's physical high-divisor contribution is

`P = - sum_{k<K} sum_{d>alpha, kd<N} mu(d) mu^2(kd) log d Lambda(N-kd)`,

where

`alpha=sqrt(N)/(log N)^L`, `K=(N-1)/alpha`.

Split exactly into

- the **mutual-high** region `R`: `alpha<k<K`, `alpha<d<K`, `kd<N`;
- the **low-complement boundary**: `k<=alpha`, `d>alpha`, `kd<N`.

On `R`, the implication `d<K` is automatic from `k>alpha` and `kd<N`. The map `(k,d)->(d,k)` preserves every geometric condition and `Lambda(N-kd)`.

Therefore

`P_mut = -1/2 sum_R mu^2(kd) [mu(d)log d+mu(k)log k] Lambda(N-kd)`.

There is no diagonal fixed point on nonzero support: if `k=d>1`, then `mu^2(kd)=0`. Thus the factor `1/2` is only a convenient ordered-sum notation; equivalently one can sum once over unordered reciprocal pairs.

The low-complement term is exactly

`P_low = - sum_{k<=alpha} sum_{d>alpha, kd<N} mu(d)mu^2(kd)log d Lambda(N-kd)`.

It has no reciprocal partner in Route006, because the transpose would use the now-small `k` as a high divisor and violates `d>alpha`. This is the exact boundary defect of the involution.

## 3. Symmetric global dyadic packetization

Use the same global power-of-two grid as Route010 and clip it to `(alpha,K)`. Let the resulting root intervals be `I_1,...,I_J`. Then

`J = log_2(K/alpha)+O(1) = (2L/log 2) log log N+O_L(1)`.

For `i<=j`, define the transpose packet

`Pi_ij = R intersect ((I_i x I_j) union (I_j x I_i))`,

with the obvious single-square convention when `i=j`.

This partition has the required properties:

1. every reciprocal pair is in exactly one packet;
2. the exact product cutoff `kd<N` is transpose-invariant, so a hyperbola-cut cell introduces no orientation error;
3. there are only `J(J+1)/2=O_L((loglog N)^2)` packets;
4. at most two clipped root-endpoint intervals occur, hence only `O(J)` packets touch an endpoint clip;
5. for fixed `i`, the hyperbola `kd=N` can cross only `O(1)` dyadic `j`-boxes (the product range of a box has bounded multiplicative width), hence only `O(J)` packets are genuinely product-boundary cut.

So the global transpose organization itself costs only powers of `loglog N`; there is no hidden `log N` number of root packets.

## 4. Exact odd/even parity dichotomy on every packet

Because `mu^2(kd)=1`, `k,d` are squarefree and coprime. The total parity is `Omega(kd)`.

### Odd total parity

Then `mu(k)=-mu(d)`, so an unordered reciprocal pair has coefficient

`C_odd(k,d)=mu(d) log(k/d)`.

If `(k,d)` lies in `I_i x I_j`,

`|C_odd(k,d)| <= (|i-j|+1)log 2`

(up to a harmless improvement from clipped endpoints). Uniformly over the whole mutual root band,

`|C_odd(k,d)| <= log(K/alpha) = 2L loglog N+O_L(1)`.

Thus the derivative-sized `~(1/2)log N` coefficient is genuinely removed before Cauchy.

### Even total parity

Then `mu(k)=mu(d)`, and

`C_even(k,d)=-mu(d) log(kd)`.

Since `alpha^2<kd<N`,

`log(kd)=log N+O_L(loglog N)` uniformly. The full derivative logarithm survives.

No deterministic parity-density theorem follows from the algebra. In particular one may not assume half the packet mass is odd, or that the even sector is sparse. G57 deletes one important canonical `Omega=4` physical sector, but that does not delete every even-parity mutual packet.

## 5. Centered mean: what can legally be removed

The mean term has no condition `k|m`, hence no divisor `d=m/k` to transpose. There is no pointwise two-dimensional pairing for the centered mean.

For a root dyadic `k` block `H>alpha/2`, however, the **whole unfiltered block mean** is a difference of Huang--Li/Goldston--Yildirim initial sums with cutoffs comparable to `H`. The primary-source hypothesis `log N << log H` holds because `H=N^(1/2)(log N)^{O(1)}`. Consequently the whole root-block mean is `O_A(N/log^A N)` for every fixed `A`, exactly as audited in G57.

Therefore the legal order is:

1. keep each whole root `k`-block mean unpartitioned and remove it;
2. only then split the physical root block into `(k,d)` packets and transpose-pair them.

It is **not** legal to assign a separate Huang--Li mean to odd parity, even parity, a canonical `P1/P2` cell, or a sign half `k<d`/`k>d`.

No analogous blanket statement was used for all `k<=alpha`. In particular `k=1` has centered discrepancy exactly zero because its physical progression equals its mean term. This is why a large low-`k` **physical** remainder cannot by itself be promoted to a large centered low-`k` discrepancy.

## 6. Critical no-go 1: even the same-dyadic odd reciprocal sector has main-scale sign halves

The coefficient reduction to `O(1)` is exact, but it does not imply little-o. A PNT averaging construction gives a sharper obstruction than the Route026/027 log ledger.

Take a sequence

`X=9*4^r`, `H=2^r`, so `sqrt(X)=3H`.

Choose primes `p1` with

`X^0.240 <= p1 <= X^0.245`,

and for each such `p1` choose a prime `p2` so that

`A=p1 p2 in [0.45 sqrt(X),0.46 sqrt(X)]`.

Then choose

`p3 in [0.40 sqrt(X),0.41 sqrt(X)]`,

and

`q in [X,1.01X]`,

all prime, and set

`N=A p3+q`.

For large `r`:

- `p1<p2<p3`;
- `p1>N^g` for Wu/Li's `g=1/2-3/11.49=0.238903...`;
- `p2<N^(1/3)<p3`;
- `A,p3>alpha(N)`;
- `A in [1.35H,1.38H]` and `p3 in [1.20H,1.23H]`, so **both reciprocal orientations lie in the same global Route010 dyadic root block** `[H,2H)`;
- `m=A p3 in [0.18X,0.1886X]` and `N in [1.18X,1.1986X]`;
- `q` is a proper reflected prime and `(A,N)=1`.

Here `mu(A)=+1`, `mu(p3)=-1`, so the reciprocal pair is odd total parity and contributes

`log(p3/A) Lambda(q) <= -c0 log X`,

where

`c0=log(0.45/0.41)=0.0930904...`.

All selected contributions have the **same negative sign**.

The PNT gives

`# {(p1,p2)} >= (c_A+o(1)) sqrt(X)/log X`,

where a conservative explicit asymptotic coefficient is

`c_A=(0.01/0.261) log(0.245/0.240)=0.0007900...`.

Also

`# {p3 in [.40,.41]sqrt(X)} >= (0.01/0.51+o(1))sqrt(X)/log X`,

and

`sum_{X<=q<=1.01X} log q >= (0.009+o(1))X`.

Therefore, summing the selected negative reciprocal-pair mass over the even targets in `[1.18X,1.1986X]` gives

`<= -c X^2/log^2 X`

for some absolute `c>0`. There are only `(0.0093+o(1))X` even targets in that interval. Pigeonhole yields an even `N` with

`P_mut,odd,selected(N) <= -c' N/log^2 N`

for an absolute `c'>0`. The diagnostic uses deliberately conservative constants and still obtains `c'>10^(-6)` before further safety shrinkage.

Swapping the `A` and `p3` coefficient intervals produces the same count with positive `log(p3/A)`. Hence **both sign halves of a fixed-width same-dyadic odd reciprocal packet have natural `N/log^2 N` mass along subsequences**.

Consequences:

- a same-dyadic `|log(k/d)|<=log2` bound reaches the critical scale but cannot imply uniform little-o by absolute values;
- any global little-o for the full signed odd packet would require a second, genuinely analytic cancellation **across the diagonal** between `k<d` and `k>d` scale regions;
- transpose pairing itself provides no exact involution for that second cancellation because the canonical factor types are asymmetric (semiprime `A` versus prime `p3`).

This sharpens Route026/027: the missing logarithm is truly removed, but what remains is a real main-scale population, not merely an artifact of a crude upper bound.

## 7. Critical no-go 2: the unpaired low-complement boundary is also main-scale physically

For a canonical squarefree `Omega=3` complement

`m=p1 p2 p3`, `A=p1p2`,

with `p1,p2<alpha<A,p3`, the mutual pair is

- `(k,d)=(p3,A)`: `-log A`;
- `(k,d)=(A,p3)`: `+log p3`;

hence `log(p3/A)`.

The remaining high-divisor terms have low complementary moduli `k=1,p1,p2` and combine exactly to

`log m-log(p2p3)-log(p1p3)=-log p3`.

Thus

`full fixed-m coefficient = log(p3/A)-log p3 = -log A`.

The finite probe with `(p1,p2,p3)=(101,103,1009)`, `alpha=200` gives

- full `-9.249849505071`;
- mutual `-2.333134484717`;
- low `-6.916715020354`;

and exact recombination.

G80 supplied a PNT averaging construction for this low physical remainder. I independently checked its arithmetic:

- prime intervals `.60-.61 X^(1/4)`, `.70-.71 X^(1/4)`, `.45-.46 X^(1/2)`, and `[X,1.01X]`;
- target interval `[1.189X,1.209226X]`;
- PNT weighted quadruple coefficient `1.6e-7`;
- only `0.010113X+o(X)` even targets;
- pigeonhole coefficient `1.5821e-5` in `X` units, or `1.3083e-5` after the conservative conversion `N<=1.209226X`.

Hence the isolated canonical low physical remainder is **not** uniformly `o(N/log^2 N)`: along infinitely many even targets it is at most `-cN/log^2N` for a fixed `c>0`.

This resolves an inconsistency between G80 and G81. G81's statement that a uniform low-remainder little-o was "not mathematically refuted" is incorrect if it refers to the isolated physical remainder: a subsequence suffices to refute a uniform all-even-`N` little-o. G81 is still correct that G80 does **not** prove such a lower bound for every prescribed target, does not identify Goldbach counterexamples, and does not refute possible cancellation after restoring the centered low-`k` mean and other sectors.

## 8. Positive result: a shrinking diagonal canonical odd strip is deletable

There is one useful sector where reciprocal pairing really yields little-o.

Let `eta=1/loglog N` and restrict the canonical coprime `Omega=3` mutual sector to

`|log(p3/A)| <= eta`, `A=p1p2`, with `p1>=N^g` and the proper reflected value prime.

For `A~H` in the root range, the canonical semiprime count is

`#A << H/log N`

because the first prime factor is bounded below by the fixed power `N^g`. For fixed `A`, the ratio restriction confines `p3` to an interval of length `O(eta H)`. The same dimension-two Selberg upper-sieve argument fully audited in G57 gives

`# {p3: p3 prime, N-Ap3 prime} << S(A,N) eta H/log^2 N`,

with `S(A,N) << S(N)` on this coprime canonical sector and `S(N)<<loglog N`.

Restoring `Lambda(N-Ap3)<=log N` and the reciprocal coefficient `<=eta` gives one dyadic scale

`<< S(N) eta^2 H^2/log^2 N`.

The sum of `H^2` over the geometrically spaced admissible root scales is `O(N)`. Therefore

`|P_mut,odd,diag| << S(N) eta^2 N/log^2 N`

`<< N/(log^2 N loglog N) = o(N/log^2 N)`.

So reciprocal pairing genuinely deletes a nontrivial **shrinking diagonal strip**. The PNT no-go in section 6 shows why the width must shrink (or some new signed theorem must be used): at any fixed multiplicative separation one can construct main-scale sign-definite subpackets.

## 9. Route010 one-bad-block compatibility

Route010's counterexample witness is a statement about the original **centered one-dimensional `k` blocks**:

some block satisfies

`E_triangle,H <= -(2 e^gamma log2-o(1)) N/log^2N`,

where `2e^gamma log2=2.4690906498...`.

The transpose packetization does not preserve this witness blockwise.

1. An off-diagonal packet `(I_i x I_j) union (I_j x I_i)` combines physical contributions from two different Route010 `k` blocks. A negative block can be canceled by its transpose partner in the packet. A packet bound therefore does not imply an individual-block bound.
2. The number of root `k` blocks is only
   `J_root=O_L(loglog N)`,
   while Route010 averages over
   `J_total=(log N)/(2log2)+O_L(loglog N)`
   nontrivial blocks. The one bad block may lie below `alpha`, completely outside the mutual-high transpose region.
3. The root means may be removed before packetization, but the low-`k` means cannot be discarded by the same argument. The exact `k=1` centered discrepancy is zero, illustrating that low physical mass and low centered mass are different objects.
4. The same-dyadic negative PNT construction in section 6 has the correct `N/log^2N` scale and sign, but its explicit constant is tiny compared with `2.469...`; it is a no-little-o certificate, not a contradiction to the Route010 constant budget.

Thus a global transpose-packet theorem would have to be translated back to one-dimensional centered blocks, or else prove a stronger packet-level consequence of the global Route010 deficit. That bridge is not automatic.

## 10. Exact survivors after the G84 attack

After making every legal reciprocal pairing before absolute values, the remaining obstructions are sharply separated:

1. **Odd mutual packets, fixed width:** derivative log is removed, but each sign half can have genuine `N/log^2N` physical mass. A new signed cancellation across the diagonal is required for a global little-o.
2. **Even mutual packets:** coefficient remains `Theta(log N)` pointwise. G57 removes the canonical root `Omega=4` physical sector, but not all even-parity packets.
3. **Low-complement boundary `k<=alpha`:** no transpose partner exists. In canonical `Omega=3` its physical remainder is `-log p3` and is provably main-scale along a subsequence.
4. **Low-`k` centering:** the physical boundary cannot be directly identified with Route010's centered witness; the corresponding mean/other-sector interaction remains part of the open theorem.
5. **One-bad-block transport:** off-diagonal transpose packets mix Route010 blocks, so packet cancellation and blockwise negativity are not interchangeable.

The exact first theorem target beyond G84 is therefore not another family-size improvement. It is a **signed, centered cross-diagonal/low-boundary estimate** that simultaneously retains (a) the reciprocal log-ratio sign, (b) the low-`k` centering, and (c) enough one-dimensional block information to compare with Route010/014.

## 11. Finite diagnostics

Task-local `packet_probe.py` / `packet_probe.txt` are diagnostics only. They verify:

- 899 squarefree coprime reciprocal identities below 80;
- odd/even coefficient formulas;
- exact canonical `Omega=3` full/mutual/low split;
- G80 averaging interval constants;
- the same-dyadic PNT construction constants, including `|log(p3/A)|>=0.0930904...` and a conservative averaged coefficient `>10^-6` in `N/log^2N` units;
- elementary transpose-packet count formulas.

All assertions pass.

## 12. Hostile classification

- symmetric 2D transpose packetization on the mutual-high physical sector: **proved exact**;
- endpoint/product boundary destroys the mutual-high involution: **false**;
- root-block mean may be factorwise/packetwise paired: **false**;
- whole unfiltered root-block mean may be removed first: **yes, source-verified**;
- odd total parity removes the derivative log: **proved exact**;
- even total parity removes the derivative log: **false**;
- fixed-width same-dyadic odd paired physical sector is automatically `o(N/log^2N)`: **refuted as an absolute/sign-half claim by a PNT averaging construction**;
- shrinking `|log(k/d)|<=1/loglog N` canonical odd strip: **proved `o(N/log^2N)`**;
- isolated canonical low physical remainder is uniformly little-o: **refuted**;
- G80 versus G81 conflict: **resolved in favor of G80 for uniform physical little-o, while preserving G81's centered/fixed-target caveat**;
- transpose packet bounds automatically contradict Route010's one-bad-block witness: **refuted**;
- Goldbach conjecture: **open**.

## 13. Completion record

`RESULT.md` SHA-256:

`0e26a3e3ea72ff60bdde63a331bb67ce40db3028e64cc21f0bcc4f521370ab94`

Durable child completion command used completion reference:

`sha256:0e26a3e3ea72ff60bdde63a331bb67ce40db3028e64cc21f0bcc4f521370ab94`

LWS completion response:

- `durable_task_status: completed`
- `generation: 1`
- `protocol_revision: 4`
- `legacy_task_state: COMPLETED`
