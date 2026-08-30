# G144 TRACE — hostile prime-only `c`-band minor-arc audit

Date: 2026-08-29  
Durable child: `goldbach-g144-260829`  
Logical session: `s_6aac6c0688c3d9d6f5b0aace`  
Active run: `r_73e50ad887afc15b84c24bec`

## Task contract

Task packet: `tasks/G144.md`.

Required target: independently attack the G132 sign-frozen box

\[
p\asymp N^{1/10},\qquad c\asymp N^{3/20},\qquad d\asymp N^{3/4},
\]

for the fixed-target equation `n+pcd=N`, testing genuinely phase-sensitive/bilinear/trilinear methods rather than accepting the phase-blind `L^2 x L^2` endpoint. Any unbounded saving over `N/log N` on minor arcs counts as progress, but the major main must be explicit and Route064-compatible.

Output restriction observed: only `outputs/G144/TRACE.md` and `outputs/G144/RESULT.md` were created/modified. No Lean/lake command and no push.

## Session/bootstrap

- Started a **new Goal-mode logical session** through Local Shell MCP:
  `s_6aac6c0688c3d9d6f5b0aace`.
- Bound the durable child from the LWS repository with
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g144-260829 --session-id s_6aac6c0688c3d9d6f5b0aace`.
- Binding succeeded exactly: `goldbach-g144-260829 session=s_6aac6c0688c3d9d6f5b0aace`.

## Sources read before analysis

Workspace protocol and structural parents:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G144.md`;
- `outputs/G132/RESULT.md`, `outputs/G132/TRACE.md`;
- `outputs/G126/RESULT.md`;
- `outputs/G127/RESULT.md`;
- `outputs/G131/RESULT.md`;
- `outputs/G137/RESULT.md`;
- `outputs/G71/RESULT.md`;
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`;
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`;
- `synthesis/PARENT_ROUTE_070_preCauchy_additive_product_interface.md`.

Adjacent task split was also inspected to avoid duplicating G143/G145/G146:

- G143 = Stieltjes/cumulative P2 audit;
- G145 = independent literature search for the prime-only box;
- G146 = recombination across adjacent `c`-bands.

Primary/reference source interfaces checked directly:

1. Maynard III primary `Uniform.tex`, especially Proposition 5.3 (`Type II estimate near x^(1/2)`): exact theorem form is a factorized-modulus multiplicative congruence discrepancy `nm == a mod q1q2`, not a quotient-prime theorem.
2. Assing--Blomer--Li primary TeX, `PrimeAP` and Type-II architecture: very strong one-prime AP averaging, still no simultaneous quotient-prime selector.
3. Bettin--Chandee primary TeX, Theorem 1: trilinear Kloosterman fraction input starts with inverse phase `e(theta a \bar m/n)`.
4. Wright 2026 primary TeX: separated convolution/Siegel--Walfisz AP interface.
5. Matomäki--Zuniga-Alterman primary cached text: explicitly recalls Chen's reversal of roles, where a three-prime-product contribution is removed by an upper-bound sieve on the switched prime sequence.
6. G57/G94's previously preserved Vaughan/Selberg-sieve source audit: exact two-linear-form residue model `A_r=(rho(r)/r)X+R_r`, `|R_r|<=rho(r)`, and the uniform upper sieve for `t` and `N-At`.

## Independent reconstruction of the G132 block

G126 before reflected Vaughan decomposition has the exact block

\[
T_{\mathcal B}
=-\sum_{n+pcd=N}
\omega_p\mu(c)\frac{\Lambda(d)}{\log(cd)}\Lambda(n)\Xi_{\mathcal B}.
\]

For the G132 exponents

\[
\rho=0.1,\quad \kappa=0.15,\quad \delta=0.75,
\]

one has `C<P^2`. Together with `P^-(c)>p`, every composite `c` would have at least two prime factors exceeding `p`, hence `c>p^2`, contradiction. Therefore `c` is prime throughout and

\[
\mu(c)=-1.
\]

The physical block after exact recombination is therefore

\[
T_{\mathcal B}
=\sum_{n+pcd=N}
\omega_p\frac{\Lambda(d)}{\log(cd)}\Lambda(n)\Xi_{\mathcal B}\ge0.
\]

This was the first decisive observation: the hostile G132 `L^2 x L^2` endpoint concerns the Fourier **energy envelope**, while the actual physical coefficient in this one box has frozen sign and can be bounded before taking Cauchy.

## First sanity bound: no reflected-prime information needed for the unit packet

Prime counts in the three fixed-power intervals are

\[
\#p\ll P/L,\qquad \#c\ll C/L,\qquad \#d\ll D/L.
\]

Since `Lambda(n)<=L` and `Lambda(d)/log(cd)<=1`, the complete unit block satisfies immediately

\[
T_{\mathcal B}\ll L(PCD/L^3)\ll N/L^2.
\]

Thus even the entire full-circle coefficient is already `o(N/L)` for `omega_p=1`. This alone refutes the idea that the `L^2 x L^2` endpoint should be interpreted as actual fixed-box size.

For the stress weight `omega_p=log p`, this crude estimate returns to `N/L`, so a further logarithm is still needed there.

## Stronger step: fix `Q=pc` and upper-sieve `d` and `N-Qd`

Set

\[
Q=pc\asymp N^{1/4}.
\]

The remaining proper-prime conditions are exactly

\[
d\in\mathbb P,\qquad N-Qd\in\mathbb P.
\]

For a prime `ell`, define

\[
\nu_Q(\ell)=\#\{x\pmod\ell:x(N-Qx)\equiv0\pmod\ell\}.
\]

If `(Q,N)=1`, direct calculation gives

- `nu_Q(ell)=2` for `ell` not dividing `QN`;
- `nu_Q(ell)=1` for `ell|QN`.

For squarefree `r`, CRT then gives on any interval `I`

\[
\#\{d\in I:r\mid d(N-Qd)\}
=\frac{\nu_Q(r)}r|I|+O(\nu_Q(r)),
\]

uniformly in `Q,N`. This verifies the exact remainder hypothesis of the classical Selberg upper sieve without any Bombieri--Vinogradov input.

The singular factor is

\[
\mathfrak S_Q(N)
=2C_2\prod_{\ell|NQ,\ell>2}\frac{\ell-1}{\ell-2}.
\]

For `Q=pc` primitive,

\[
\mathfrak S_Q(N)
=\mathfrak S(N)\frac{p-1}{p-2}\frac{c-1}{c-2}
=(1+o(1))\mathfrak S(N),
\]

because `p,c` are fixed positive powers of `N`. If `(Q,N)>1`, `N-Qd` is divisible by the common large prime for every `d`, so the macroscopic proper-prime contribution vanishes.

Therefore the standard dimension-two upper sieve gives

\[
R_Q\ll \mathfrak S(N)D/L^2.
\]

Restoring `Lambda(n)<=L` and summing the two outer prime variables yields

\[
T_{\mathcal B}^{proper}\ll \mathfrak S(N)N/L^3,
\]

and with `omega_p=log p`,

\[
T_{\mathcal B,\log p}^{proper}\ll \mathfrak S(N)N/L^2.
\]

This logarithmic bookkeeping was independently sanity-checked in a Local Shell Python calculation:

- `rho+kappa+delta=1`;
- `rho+kappa=1/4`;
- unit total logarithmic exponent = `-3`;
- derivative total logarithmic exponent = `-2`.

## Prime-power exceptional sector

The reflected von Mangoldt support includes `n=ell^k`, `k>=2`. There are only `O(N^(1/2))` such values. For fixed `p,c,n`, the equation determines at most one `d=(N-n)/(pc)`. Hence

\[
T_{pp}\ll (PC/L^2)N^{1/2}L\ll N^{3/4}L^{O(1)},
\]

and the derivative packet gains at most one more logarithm. Both are power-negligible relative to `N/L`.

## Major-arc recheck

For conventional polylogarithmic major denominators `r<=L^B`, all three prime variables are units modulo `r`.

For reduced `a/r`, every unit `u` has exactly `phi(r)^2` unit-triple representations `xyz=u`, so

\[
\sum_{x,y,z\in(\mathbb Z/r\mathbb Z)^*} e(axyz/r)
=\phi(r)^2c_r(a).
\]

After dividing by the three prime-progression densities, the `pcd` polynomial has the rational coefficient

\[
c_r(a)/\phi(r)=\mu(r)/\phi(r).
\]

The reflected prime exponential sum has the same coefficient. Summing the numerator `a` against `e(-aN/r)` produces

\[
\sum_r \mu(r)^2c_r(N)/\phi(r)^2=\mathfrak S(N).
\]

Thus the major main is exactly the ordinary Goldbach singular-series kernel, in agreement with G132 and compatible with Route064:

\[
M_B(N)=\mathfrak S(N)J_B(N)
\frac{PCD}{\rho\kappa(\kappa+\delta)L^3}+O_A(N/L^A).
\]

For the derivative packet multiply by `(rho+o(1))L`.

## Minor-arc deduction

Because the full coefficient is the sum of major and minor pieces,

\[
T_m=T_{full}-T_M.
\]

The full-box upper sieve and the major estimate therefore give

\[
|T_m|\ll \mathfrak S(N)N/L^3+O_A(N/L^A)
\]

for the unit packet, and

\[
|T_{m,\log p}|\ll \mathfrak S(N)N/L^2+O_A(N/L^A)
\]

for the derivative stress packet.

Using the standard maximal-order estimate `mathfrak S(N)<<loglog N`, the gains over `N/L` are unbounded:

\[
h_{unit}(N)\asymp L^2/\log\log N,
\qquad
h_{deriv}(N)\asymp L/\log\log N.
\]

## Hostile tests of the named alternatives

### Direct Vinogradov/Vaughan on the inner prime sum

A fixed-`pc` pointwise minor estimate is not uniform after dilation: an ambient minor frequency can become an inner major. Concrete resonance:

\[
\theta=1/(pc),\qquad e(\theta pcd)=e(d)=1.
\]

Since `pc~N^(1/4)` is far beyond the polylog major denominator, this frequency belongs to the ambient minor set. Thus one cannot simply apply a usual minor-arc prime bound separately for every outer pair.

### Maynard Type II / Type III-style AP machinery

Primary Proposition 5.3 was inspected. Its object is a multiplicative congruence `nm==a mod q1q2` with separated coefficients. It does not keep the quotient-prime selector from G126. No direct transplant.

### Dispersion / large sieve

Cauchy in the outer family creates a positive diagonal and still does not encode simultaneous primality of `d` and `N-pcd`. Here the Mobius sign is already frozen, so there is no hidden cancellation that justifies paying this diagonal. The physical upper sieve is strictly better for the local task.

### Bettin--Chandee / Kloosterman

Primary Theorem 1 starts from `e(theta a bar(m)/n)`. Such a kernel only appears after a dispersion/completion step and therefore lies downstream of the exact additive equation. No need to invoke it once the whole fixed box is absolutely small.

### ABL / Wright

Both remain strong near-hits for other routes, but both control an AP/convolution object lacking the compulsory quotient prime. No direct G144 closure from those black boxes was found; instead the simpler reversal-of-roles sieve closes this fixed box.

## Strategic limitation

This is deliberately **not** promoted to all of Route070.

- The proof uses frozen `mu(c)=-1`; composite-`c` bands do not remain positive.
- Exact global recombination over `c,d` reverses the G126 peel and restores the original rough Möbius parity packet.
- A broad two-factor parameter region has enough dyadic cells to spend logarithmic savings under a naive triangle inequality.
- Major mains are genuine and must remain in the Route064-centered recombination.
- Therefore the adjacent-band task G146 is still mathematically necessary.

## Final local conclusion

The G132 prime-only fixed box is **not** a true minor-arc endpoint. A standard two-linear-form upper sieve after exact Vaughan recombination gives an unbounded saving even for the `log p` hostile stress packet. The parent should update G132's interpretation from “first concrete minor-arc obstruction” to “first phase-blind norm endpoint; fixed prime-only box itself is removable.”

Goldbach remains open.


## Final verification and durable completion

Final scoped verification found exactly two task files: `RESULT.md` and `TRACE.md` under `outputs/G144`; scoped git status was only `?? outputs/G144/`.

`RESULT.md` SHA-256:

`a97153d4ec6f47d791a17a148ca3cf8291815675ed6b69f06d15b823d6194fd9`

LWS completion command used:

`$env:PYTHONPATH='src'; python -m lws child-complete goldbach-g144-260829 --completion-ref 'outputs/G144/RESULT.md#sha256=a97153d4ec6f47d791a17a148ca3cf8291815675ed6b69f06d15b823d6194fd9' --json`

LWS returned durable status `completed`, generation `1`, protocol revision `4`, legacy state `COMPLETED`, with the same completion reference.
