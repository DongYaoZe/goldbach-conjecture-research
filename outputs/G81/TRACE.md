# G81 TRACE — independent theorem hunt for the low-k canonical Omega=3 remainder

Date: 2026-08-29
Durable child: `goldbach-g81-260829`
Logical session: `s_277991c2be41123613e3a693`
Active run: `r_8c4d01cd6eea0b63bfaff794`

Status: active hostile audit. No Lean/lake. No push. Write scope restricted to `outputs/G81/`.

## 0. Task and protocol

Read `00_RESEARCH_PROTOCOL.md`, `tasks/G81.md`, and `tasks/G80.md`. G81 asks for an independent solve/refutation attempt of G80 using published prime×P2, Titchmarsh, Chen-switching, binary-linear-form sieve, and dispersion technology, with fixed Goldbach target and coefficient-uniformity tracked exactly.

Mandatory predecessors already read: G54, G57, G70; Routes035 and 053. For the underlying G80 target I also inspected Routes006/011/018/019/042 as needed.

## 1. First exact reduction: the low-complement remainder is sign-definite

On the canonical squarefree `Omega=3` complement

`m=p1 p2 p3`, with `p1<p2<p3`, `p1,p2~N^(1/4)`, `p3~N^(1/2)`, and the root-adjacent high divisors present,

the three low-complement-modulus physical terms are:

- `k=1`, high divisor `d=m`: coefficient `+log m`;
- `k=p1`, high divisor `d=p2 p3`: coefficient `-log(p2 p3)`;
- `k=p2`, high divisor `d=p1 p3`: coefficient `-log(p1 p3)`.

Their exact same-`m` sum is

`log m-log(p2p3)-log(p1p3)=-log p3`.

Hence after the mutual-high reciprocal pair has been separated as in Route053, the canonical low-k physical remainder is schematically

`- sum_{p1<p2<p3} log p3 * Lambda(N-p1 p2 p3)`

with the exact Route006 order, root-band, squarefree, coprimality, and moving-endpoint restrictions inherited from the parent decomposition.

This is a crucial hostile correction to any hope of cancellation among `k=1,p1,p2`: after they are recombined legally, the low-k remainder is nonpositive term by term. Any gain must therefore come from proving this positive counting mass is small, not from internal sign cancellation.

## 2. Direct two-linear-form log budget

Fix `A=p1p2` and let `t=p3`. The prime constraints are the two linear forms

`t`, `N-A t`.

A standard dimension-two Selberg/Brun upper sieve gives at best, uniformly in an admissible interval of length `X~N^(1/2+o(1))`,

`#{t prime : N-A t prime} << X/(log X)^2 * singular_factor(A,N)`.

Restoring `Lambda(N-At)` and the low-k coefficient `log t` spends the two sieve logarithms. Summing the remaining prime pair `p1,p2` contributes only its two prime-density logarithms. Thus the generic direct upper-sieve scale is exactly

`O(N/log^2 N)`

(up to local and polylogarithmic factors), not `o(N/log^2 N)`.

This reproduces the endpoint G80 asks us to beat. The ongoing theorem search therefore focuses on whether averaging over `A=p1p2`, Titchmarsh/dispersion, or Chen switching supplies a genuine further logarithm or a provably small one-sided constant.


## 3. Published-theorem interface audit

### 3.1 Assing--Blomer--Li: large shift is uniform, but the modulus family / prime quotient is not isolated

Primary source checked: E. Assing, V. Blomer, J. Li, *Uniform Titchmarsh divisor problems*, Adv. Math. 393 (2021), arXiv:2005.13915; local primary TeX `literature/assing_blomer_li_2005.13915.tex`.

- Theorem `thm-a` gives a completely shift-uniform asymptotic for `sum Lambda(n) tau(sigma n+f)` with arbitrary log saving. This is a divisor-weight theorem. It does not impose that a complementary divisor/quotient is prime, so it does not count the canonical `p3` layer.
- Theorem `PrimeAp` allows a residue `a1*bar(a2)` with `a1<=x^(1+delta)`, hence a Goldbach-sized numerator is permitted. But the displayed theorem sums the AP discrepancies over all `q<=Q` with coefficient `1`; it is not an arbitrary `lambda_q` theorem selecting `q=p1p2`.
- More fundamentally, ordinary AP equidistribution for `n == N (mod q)` controls all quotients `(N-n)/q`; G80 requires that quotient itself be the root-size prime `p3`. Re-inserting that primality condition is exactly the two-linear-form sieve endpoint.

Verdict: ABL fixes the large-shift problem but not the prime-quotient / balanced-semiprime-selector problem.

### 3.2 Maynard II and Runbo Li 2026: flexible modulus weights, but fixed residue

Primary sources checked from cached texts:

- J. Maynard, *Primes in arithmetic progressions to large moduli II: Well-factorable estimates*. Theorem 1.1 handles triply well-factorable `lambda_q` to level `x^(3/5-eps)`, but the paper explicitly says the residue `a` is viewed as a fixed positive integer and implied constants may depend on `a`.
- Runbo Li, *Primes in arithmetic progressions to large moduli and refinements of Harman's sieve* (2026), arXiv:2602.20917. Theorem 1.1 permits divisor-bounded bilinear coefficients `lambda_{1,q1} lambda_{2,q2}` but states "for any fixed a in Z\{0}".

Our residue is the varying Goldbach target `a=N`, of the same order as `x`, so neither theorem can simply be quoted with `a=N` uniformly.

### 3.3 Maynard III: residue uniformity is available, but balanced quarter x quarter moduli fail the factor-size hypotheses

Primary source checked from `outputs/G58/_maynard_uniform.txt`: J. Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*.

The exact statements are decisive.

- Theorem 1.1 (weak error): `q=q1 q2`, complete `sup_a` uniformity, but
  `Q1 <= x^(1/10-3 delta)/(log x)^C`,
  `Q2 <= x^(4/10+4 delta)(log x)^C`.
  The paper itself summarizes this as requiring a factor of size close to `x^(1/10)`.
- Theorem 1.2 (good log-power error): requires `q=q1 q2 q3` and
  `x^(40 delta)<Q2<x^(1/20-7 delta)` together with a compatible `Q3` range.
- The prime minorant theorem requires a divisor in about `[x^(2/5+5delta),x^(3/7)]`.

For the G80 canonical modulus `q=p1p2` with both prime factors `p_i=x^(1/4+o(1))`, the only divisors are `1,p1,p2,q`. There is no nontrivial `x^(1/10)` factor, no genuine third small factor, and no divisor in the minorant's `x^(2/5)` window. Relabeling does not fix this.

Verdict: Maynard III supplies precisely the needed growing-residue uniformity but its convenient-divisor geometry excludes the rough balanced semiprime modulus.

### 3.4 Fouvry--Radziwill / classical BFI

The unbalanced-convolution dispersion theorem of Fouvry--Radziwill and the classical BFI large-modulus theorems provide strong structured-modulus averaging, but their standard formulations use a fixed nonzero residue. This is the same fixed-residue mismatch as Maynard II/Runbo Li when the Goldbach target varies.

### 3.5 Chen/Wu/Li switching

Project primary-source provenance: Jie Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), arXiv:0709.3764, especially Lemma 2.2 and equations (2.3)--(2.6), audited in Route009/G54/G70; modern Runbo Li refinements use the same Chen/Wu certificate plus switching.

The relevant facts are:

1. Chen switching is an upper-bound device for dangerous `p+P3` layers and is parity-legal.
2. The common classical switched `P3` region is not literally the quarter-quarter-half canonical cell (standard presentations place the second ordered factor in a different exponent range).
3. Wu/Li's broader `U7/S11` architecture does contain the canonical quarter pair, but its coefficient zero is part of a one-sided sieve certificate. G70 proves that this inequality cannot be multiplied by Route006's changing-sign derivative / centered kernel.
4. Li's quoted `S11 <= 1.30656 C(N)N/log^2 N` is an upper bound for a different unweighted sieve quantity. It is not a bound for the derivative-weighted low-k physical mass. Restoring `log p3 * Lambda(n)` does not preserve the numerical constant or even that normalization.

Therefore the attractive numerical comparison `1.30656 < 2.469...` is invalid for G80.

### 3.6 Route033-type custom dispersion

Route033 derives a large-residue theorem with arbitrary bounded weights on balanced semiprime moduli, but only after the prime side has a genuinely short prime convolution `s<=x^(1/100)` and a long complementary variable. The G80 quotient `p3` has length `x^(1/2+o(1))`, so there is no short-prime slot to feed into that theorem. Ordinary AP control after dropping the primality of `p3` again loses the exact G80 object.

## 4. Constant-budget audit

Route010's universal counterexample witness is a negative dyadic block of size

`(2 e^gamma log 2 - o(1)) N/log^2 N = (2.4690906...-o(1)) N/log^2 N`.

No checked off-the-shelf estimate gives the canonical low-k mass with a uniform constant below this threshold after all weights are restored.

The direct two-linear-form upper sieve has the local factor

`prod_{ell|AN, ell>2} (ell-1)/(ell-2)`

and a crude uniform bound of order `loglog N` from the `N`-part; the polylogarithmic quarter/root shell also has `O_L(loglog N)` dyadic cells per variable. This is enough for an order bound but not a clean universal constant below `2.469...`.

The Wu/Li numerical constants concern differently normalized one-sided sieve sums and cannot be transplanted to Route006's `log p3 Lambda(N-p1p2p3)` mass.

## 5. Hostile conclusion

The theorem hunt does **not** establish `o(N/log^2 N)` for the canonical low-k remainder, and it does not locate a valid published constant below the parent witness budget.

It also does **not** prove a lower bound `Omega(N/log^2 N)` for the exact fixed-target canonical cell; such a lower bound would require positive information on the simultaneous primality of `p3` and `N-p1p2p3` averaged over the balanced semiprime coefficient, precisely where sieve parity prevents an elementary lower sieve. Therefore the mathematical statement `low-k=o(N/log^2 N)` is not refuted.

What is refuted is the proposed *off-the-shelf closure*: standard two-linear-form sieve, Titchmarsh divisor theorems, classical Chen switching, Maynard II/III, Runbo Li's current large-moduli theorem, and the existing Route033 dispersion interface do not by themselves supply the missing logarithm or the required small constant for this exact fixed-target weighted cell.

Heuristically a fixed positive-width canonical factor box has natural weighted size `asymp N/log^2 N`, so a genuine little-o theorem would require a new structural cancellation/depletion mechanism, not merely sharper bookkeeping in the existing upper sieve.


## 6. Reverse-audit correction: proper prime powers

Route035's literal `ell<A` shortcut does not automatically hold here because `A=p1p2` is itself root-size.  The correct argument is periodic CRT counting: for `N-Ap3=ell^e`, `ell<=sqrt N` and `ell^e==N (mod A)` has at most `e^2` roots modulo squarefree `A`; since `sqrt N/A` is only polylogarithmic in the root band, there are only polylogarithmically many such `ell` per `(p1,p2)` after summing exponents.  With two quarter-prime sums and both log weights this is `N^(1/2+o(1))`.  Thus the prime-power sector is still power-negligible, but by an adapted CRT count, not by blindly copying Route035.

Broad `p+P2` / `p+P3` lower-bound theorems (including Runbo Li's recent `p+P3` work) do not isolate the quarter-quarter-half canonical factor cell, so they neither prove nor refute little-o for the exact G80 remainder.


## 7. Finalization

Frozen `outputs/G81/RESULT.md` SHA-256 (independently matched by PowerShell and Python):

`76704f7d622e6ac925f19360b0b10d5ed251661670539d188670e0f333d5d796`

LWS completion reference: `sha256:76704f7d622e6ac925f19360b0b10d5ed251661670539d188670e0f333d5d796`.

LWS `child-complete` returned `durable_task_status=completed`, `generation=1`, `protocol_revision=4`, `legacy_task_state=COMPLETED`.
