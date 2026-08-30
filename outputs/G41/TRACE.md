# G41 TRACE — hostile audit of Route 008 joint margin

Date: 2026-08-28
Durable session: `s_5a5a0c32afb962a07bc9ab4a`
LWS child: `goldbach-g41-260828`

## Constraints and source hashes

- `00_RESEARCH_PROTOCOL.md` SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G41.md` SHA-256 `45ceaaca3666a62053433ef856abc25a36d8271c16f3818c7ccabd0151b743f4`.
- `synthesis/PARENT_ROUTE_008_joint_margin.md` SHA-256 `4f62df592b2272eda7732a1e85ffcd8fcef644cc3d84df3674402085a9d412a2`.
- No local Lean/lake compile; no push; writes restricted to `outputs/G41`.

## Claim under attack

For even sufficiently large `N`, with

`S(N)=2 C_2 prod_{p|N,p>2}(p-1)/(p-2)` and
`A(N)=prod_{p∤N,p>2}(1-1/(p(p-1)))`,

Route 008 claims the absolute-uniform lower bound

`S(N) (1-A(N)) >> 1/log N`,

then uses it to strengthen the Route007 counterexample witness to a dyadic block of size at most `-c N/(log N)^2`.

## Audit decomposition

Attacks to run:

1. Re-check `S(N) >> log q`, where `q` is the least odd prime not dividing `N`.
2. Re-check `1-A(N) >= 1/(q(q-1))`.
3. Re-check the universal missing-prime tail above `y=C log N`, including the maximal number/weight of prime divisors of `N` above `y`.
4. Optimize in `q` without losing an absolute constant.
5. Try extremal divisor sets and actual even `N` numerically.
6. Check whether the imported squarefree-correlation error remains absorbable after multiplication by `S(N)`.
7. Reconstruct Route007's counterexample sign identity and dyadic pigeonhole.
8. Search the literature for the same or stronger joint bound.

## First algebraic pass

### Tail divisor subtraction

Let `L=log N`, `y=C L`. If `m` distinct prime divisors of `N` exceed `y`, then `y^m < product p <= N`, hence `m <= L/log y`. Since `x_p=1/(p(p-1))` decreases,

`sum_{p>y, p|N} x_p <= (L/log y) * 1/(y(y-1))`.

For `y=C L`, this is asymptotic to `1/(C^2 L log y)`. The full prime tail is asymptotic to `1/(C L log y)`. Thus, at the level of asymptotic orders, choosing fixed sufficiently large `C` should leave a positive absolute fraction. The hostile question is whether one-sided PNT constants can be made simultaneous and absolute; this will be made explicit below.

### q optimization

From `S >> log q` and `1-A >= max(q^{-2} up to constants, 1/(L log L))`, balancing at `q≈sqrt(L log L)` gives `(log q)/(L log L)≈1/(2L)`. The calculus itself appears sound for `q>=3`; the audit must instead target the hypotheses/constants feeding it.

## Detailed hostile reconstruction

### 1. Singular-series boost from the least missing prime — PASS

Let `q` be the least odd prime not dividing `N`. Every odd prime `p<q` divides `N`, so

`S(N) >= 2 C2 prod_{3<=p<q}(p-1)/(p-2)`.

For each `p>2`,

`(p-1)/(p-2) = [p/(p-1)] / [1-1/(p-1)^2] > p/(p-1)`.

Mertens therefore gives a one-sided absolute constant `c_S>0` such that, for all sufficiently large `q`,

`S(N) >= c_S log q`.

For the finitely many smaller odd primes `q`, decrease `c_S` once. Thus `(S-q)` is genuinely absolute-uniform. No dependence on `N` is hidden in the implied constant.

Useful upper bound for later error absorption: with `C2(D)=prod_{p|N,p>2}(1-1/(p-1)^2)`,

`S(N)=2 [C2/C2(D)] prod_{p|N,p>2} p/(p-1) <= 2 prod_{p|N,p>2} p/(p-1)=N/phi(N)`

for even `N`, because `C2/C2(D)<=1`. Hence the standard maximal-order bound `N/phi(N)<<log log N` gives `S(N)<<log log N` (and certainly `<<log N`). This supplies the upper bound needed when multiplying Huang--Li's arbitrary-log squarefree error.

### 2. First missing prime — PASS

Because the infinite product defining `A(N)` contains the factor `1-x_q` and every other factor is in `(0,1)`,

`A(N) <= 1-x_q`, hence `1-A(N)>=x_q=1/[q(q-1)]>1/q^2`.

No convergence issue arises: `sum_p x_p<infinity`, so the Euler product is positive and absolutely convergent in logarithm.

### 3. Universal missing-prime tail — PASS, with explicit one-sided constants

Set `L=log N`, `y=C L` with fixed `C`. PNT plus partial summation yields

`sum_{p>y} 1/p^2 ~ 1/(y log y)`.

Since `x_p=1/[p(p-1)] >= 1/p^2`, for all sufficiently large `y` one may fix, for example, a one-sided bound

`sum_{p>y} x_p >= 1/(2 y log y)`.

If `m` distinct prime divisors of `N` exceed `y`, their product is at most `N` and exceeds `y^m`, so

`m <= L/log y`.

Also `x_p<=1/[y(y-1)]` for `p>y`, hence

`sum_{p>y,p|N}x_p <= L/[log y * y(y-1)]`.

For large `y`, `y/(y-1)<=2`, so with `y=C L`,

`sum_{p>y,p|N}x_p <= 2/(C^2 L log y)`

whereas

`sum_{p>y}x_p >= 1/(2 C L log y)`.

Choosing a fixed `C>=8` leaves at least

`T_N:=sum_{p>y,p∤N}x_p >= 1/(4 C L log y)`

for all sufficiently large `N` (with more slack if desired). Since `log y=log L+O_C(1)`, this is `>>1/(L log L)` with an absolute constant after fixing `C` once.

Then

`A(N)<=exp(-sum_{p∤N}x_p)<=exp(-T_N)`.

As `T_N->0`, eventually `1-exp(-T_N)>=T_N/2`, proving

`1-A(N)>>1/(log N log log N)`.

Attack on the divisor-count step failed: the product-size inequality is exactly strong enough. Attack on PNT uniformity failed: because `C` is fixed before `N->infinity`, ordinary one-sided PNT constants suffice; no short-interval or AP version of PNT is used.

### 4. q-optimization with unequal constants — PASS

The two inputs have absolute constants, so for some `a,b>0`,

`S(N)(1-A(N)) >= (log q) max(a/q^2, b/(L log L))`.

It is not necessary to balance the constants exactly. Put `Q=sqrt(L log L)`. If `q<=Q`, since `log t/t^2` decreases for `t>=3`,

`(log q)/q^2 >= (log Q)/Q^2 = (log Q)/(L log L) ~ 1/(2L)`.

If `q>Q`,

`log q/(L log L) >= log Q/(L log L) ~ 1/(2L)`.

Taking the smaller of the two fixed constants proves

`S(N)(1-A(N)) >> 1/L`.

Unequal `a,b` merely change the final constant. No gap found in the optimization.

## Extremal constructions and numerical attacks

### 5. Primorial family shows the claimed order is sharp

Let

`N_z = 2 prod_{3<=p<=z} p`.

Then `log N_z = theta(z) ~ z` by PNT. Write `C2(z)=prod_{3<=p<=z}(1-1/(p-1)^2)`. Exactly,

`S(N_z)=2 C2/C2(z) * prod_{3<=p<=z} p/(p-1)`.

Since `C2(z)->C2` and Mertens gives `prod_{p<=z}p/(p-1)~e^gamma log z`, the omitted `p=2` factor cancels the leading 2 and

`S(N_z) ~ e^gamma log z`.

Also

`A(N_z)=prod_{p>z}(1-x_p)`.

Because `sum_{p>z}x_p ~ 1/(z log z)` and `sum_{p>z}x_p^2=o(1/(z log z))`,

`1-A(N_z) ~ 1/(z log z)`.

Therefore

`S(N_z)(1-A(N_z)) ~ e^gamma/z ~ e^gamma/log N_z`.

This is a decisive hostile stress test in the *opposite* direction: it does not refute JMG, but it shows the `1/log N` order cannot be uniformly improved by any factor tending to infinity. The scale of Route008 is asymptotically sharp on an explicit actual-integer family.

### 6. One-hole / tail-depletion search — no defeating family found

Created `outputs/G41/joint_margin_stress.py` (SHA-256 at creation `7f171eecde58bdbd6e11016596dff2ba8b6040622c8f13f9eb39e67d7fb1b7c9`) and saved output to `joint_margin_stress.txt`.

The script approximates the convergent Euler products using every odd prime up to `2,000,000`, then evaluates:

- primorial divisor sets `p<=z`;
- all `p<=z` except one prime `q` near `z^a`, `a=0.55,...,0.95`;
- exhaustive search over every single omitted prime `q<=z` for several `z`.

Representative normalized values `F(N) log N`, `F=S(1-A)`:

- primorial-like `z=499`: `1.44771376`;
- `z=1999`: `1.53487856`;
- `z=9999`: `1.59021245`;
- one-hole `z=9999, q=6311`: `1.59263179`;
- exhaustive one-hole best at `z=4999`: `1.57123904`, attained by omitting the endpoint prime `q=4999` (essentially shifting the primorial cutoff).

No tested family drove `F(N) log N` toward zero. The primorial values rise slowly toward the predicted asymptotic constant `e^gamma≈1.78107`. These computations are finite evidence only; the analytic primorial asymptotic above is the proof of sharpness.

The one-hole experiments specifically attack the possibility of spending the factorization budget on primes above the least missing `q` to erase the universal tail. They can change constants but did not change the `1/log N` scale, matching the tail-subtraction proof.

## Route007 consequence audit

### 7. Squarefree baseline after multiplying by S(N) — PASS, but Route008 should state the upper bound

Route006/G37 uses the Huang--Li arbitrary-log estimate

`U(N):=sum_{n<N} Lambda(n) mu^2(N-n) = A(N)N + O_B(N/log^B N)`

for every fixed `B>0`. Hence

`C_mu(N)<=|C_mu(N)|<=U(N)` and

`N-C_mu(N) >= (1-A(N))N - O_B(N/log^B N)`.

Multiplying by `S(N)`, the error is at most

`O_B(S(N)N/log^B N)`.

Using the proved upper bound `S(N)<=N/phi(N)<<log log N` (or the weaker `S<<log N` already used in G37), choose fixed `B>2` with slack. Then this error is `o(N/log N)`. Combining JMG gives

`S(N)(N-C_mu(N)) >= c N/log N`

for all sufficiently large even `N`, after reducing `c` once. Thus `(baseline+)` is valid. Route008's phrase “choosing B with enough slack before multiplying by S(N)” is mathematically correct but not fully self-contained unless it explicitly recalls an upper bound for `S(N)`.

### 8. Hypothetical Goldbach counterexample — PASS

Route006 gives, for fixed sufficiently large `L` and arbitrary fixed logarithmic accuracy,

`r_tilde(N)=S(N)(N-C_mu(N))+E_triangle(N;alpha)+O_A(N/log^A N)`.

If `N` is not a sum of two genuine primes, every nonzero von-Mangoldt convolution term has at least one proper prime power. There are `O(sqrt N)` proper prime powers below `N`, each term has weight `O(log^2 N)`, and either side can be the proper prime power, so

`r_tilde(N)=O(sqrt N log^2 N)=o(N/log N)`.

Choose `A>2`. Comparing with the baseline yields, for sufficiently large counterexamples,

`E_triangle(N;alpha) <= -c N/log N`

with a fixed positive constant `c` (e.g. half the JMG/baseline constant after all errors are absorbed). No sign reversal found.

### 9. Dyadic bad-block size — PASS

By Route006's definition, `E_triangle` sums over `(k,N)=1`; the `k=1` progression discrepancy is exactly zero. With

`K=(N-1)/alpha ~ sqrt N log^L N`, fixed `L`, the range `2<=k<K` has

`J<=1+log_2 K = O(log N)`

nonempty dyadic blocks. In fact for every fixed `L`, once `N` is sufficiently large relative to `L`, `log K <= log N`, so an absolute numerical block-count constant can be used; only the threshold depends on `L`.

If their sum is at most `-cN/log N`, one block is at most

`-cN/(J log N) <= -c' N/log^2 N`.

Thus `(DB+)` loses exactly one logarithm and is a valid consequence of JMG plus the audited Route006 identity.

Minor notation warning inherited from Route007: inequalities such as `>=M(N)+O(...)` should be written `>=M(N)-O(...)`; Route008's final `>>` statements are unaffected once errors are explicitly absorbed.

## Literature search

### 10. Primary-source result and exact search target

Current arXiv record checked: Jing-Jing Huang and Huixi Li, *On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture*, arXiv:2005.03811v2, last revised 2022-08-28, published in CANT IV (2021), DOI `10.1007/978-3-030-67996-5_17`.

Their arXiv HTML defines

`A(N)=prod_{p∤N,p>2}(1-1/[p(p-1)])`

and Corollary 2 uses only the separate estimate `1-A(N)>>1/log^2 N`, obtained from a least prime not dividing `N` of size at most `2 log N`. The current source does not advertise the stronger joint product `S(N)(1-A(N))>>1/log N` in the passages found.

Current related paper checked: Marco Cantarini, *Averages of diagonal Elliott-Halberstam problem twisted by Möbius function with Sobolev and Hölder-Zygmund weights*, arXiv:2607.09110v1 (2026-07-10). Search results/restatement reproduce Huang--Li's lower-bound framework `R(N)>=N S(N)(1-A(N))+...`, but no exact joint `1/log N` lower bound was located.

Targeted web searches included exact/near-exact strings combining `1-A(N)`, `mathfrak S(N)`, the Euler product `1-1/(p(p-1))`, “least prime not dividing N”, Goldbach, Huang--Li, and Möbius. No paper stating this exact joint bound or a stronger uniform order was found. This is a negative search result only, **not** evidence of novelty.

Search also surfaced unrelated/recent Goldbach papers (including Li--Liu 2026 `(1+1.9)` and restricted-Goldbach arithmetic-progression work), none of whose retrieved statements supplied this joint Euler-product inequality.

## Interim verdict

All direct attacks on the mathematical inequality `(JMG)` failed. The universal tail, divisor-count subtraction, and q-optimization can be written with fixed one-sided constants using only PNT/Mertens-level input. The primorial family proves the `1/log N` order is essentially best possible. The Route007 strengthening to a counterexample block of order `-N/log^2 N` also survives, conditional only on the already-audited Route006 decomposition and its arbitrary-log squarefree estimate.

## Final validation

- `RESULT.md` written self-contained.
- Final SHA-256 of `outputs/G41/RESULT.md`: `85A52CE05E0830D8D16584148AA027A69E2D52212ABE51E9EC7148A894AB6A4D`.
- `git diff --check -- outputs/G41` returned clean.
- `git status --short -- outputs/G41` shows only the new untracked G41 output directory; no other path was written by this child.
- `secret_scan` over `outputs/G41` found no secrets.
- No local `lean`, `lake`, or formal compilation command was executed.
- No `git push` was executed.
- Test artifacts are `joint_margin_stress.py` and `joint_margin_stress.txt` under `outputs/G41`.

