# G161 RESULT — symmetric two-Mobius additive-product coordinate

## Verdict

**PARTIAL MATCH / GLOBAL FAIL.** Route086 is algebraically exact and locally improves theorem compatibility, but no examined published theorem closes all boxes or the `d=1` centered atom.

The important correction is two-sided:

1. **Positive:** unlike old Route070, the `d>1` quotient is only `log d`, not a prime indicator. Maynard III therefore genuinely controls a nontrivial factorable-modulus region of the four-variable coordinate.
2. **Negative:** this does **not** make ABL/Topacogullari/DFI/BC/Wright or Maynard a global solution. Generic balanced/unfactorable boxes and `d=1` survive, and all local principal/diagonal terms must still be recombined through Route085/G151.

## 1. Exact coefficient identity and atoms

With `S=mathfrak S(N)` and

`G_N(1)=S`, `G_N(d)=log d` for `d>1`,

we have exactly

`G_N = log + S 1_{1}`,

hence

`mu*G_N = Lambda + S mu`.

This is correct at `n=1`, primes, prime powers, and general composites. In particular for `p^k`, `k>=2`, the `d=1` term is killed by `mu(p^k)=0` and `mu*log(p^k)=log p`.

Therefore

`T_N := r_Lambda(N)+S C_mu(N) = sum_{ab+cd=N} mu(a)mu(c)log b G_N(d)`.

The boundary terms are exact:

- `b=1` vanishes;
- `d=1` equals `S C_mu(N)`;
- the complete `d>1` contribution is exactly `r_Lambda(N)`.

So full recombination is binary Goldbach again. Any gain must occur **before** recombination.

## 2. Keep the global major

Route085/G151 must be retained. Local progression theorems only control discrepancies/errors; their principal terms are not zero and may be of main-term size. G138 already demonstrates that isolated sectors can carry a genuine `N/log N` main.

Accordingly, every local principal/diagonal below remains in the ledger until the full Route085/G151 recombination. No factor-box major is discarded.

## 3. Key d>1 rewrite

For `d>1`, orient with `c` as modulus:

`ab == N (mod c)`, `d=(N-ab)/c`.

The right logarithm separates **exactly** as

`log d = log(N-ab)-log c`.

Thus, on a smooth macroscopic box, the hard object is a product-convolution discrepancy for `mu(a)` and normalized `log b`, with external `mu(c)`. Smooth insertion and restoring the two logarithms cost only `log^O(1)N`.

This is the structural reason Route086 is better than Route070.

## 4. Published-theorem fit matrix

| Source / theorem | Arbitrary coefficient slots | Shift / residue | Modulus averaging | G161 fit |
|---|---|---|---|---|
| ABL `thm1` | none on the triple product; shifted side fixed Hecke `lambda` | very uniform | n/a | **No** |
| ABL `lem8` | fixed Hecke–Hecke shifted correlation | long shifts allowed | n/a | **No** |
| ABL `lem9` | arbitrary `alpha_m,beta_n` on product side; Cauchy then Hecke–Hecke | long shifts | n/a | **No**: other Möbius cannot replace Hecke slot |
| ABL `cor10` | arbitrary product coefficients, shifted side fixed Hecke | long shifts | n/a | **No** |
| ABL `TypeII` | arbitrary divisor-bounded product coefficients; short factor `x^eta..x^(1/4+eta)` | `a1` up to `x^(1+delta)` — good for Goldbach | signed/smooth q-average, **not L1 and no arbitrary q coefficient** | **Near match only**: cannot insert outer `mu(c)` directly |
| Topacogullari Thm 1.1 | fixed `d_k(n)d(n±h)` | `h<<x^(15/19)` (source notes weaker extension toward `x^(1-eps)`) | spectral shifted divisor | **No**: wrong coefficient class |
| Pitt / DFI | automorphic / reciprocal Kloosterman structures | application-dependent | downstream | **No direct fit** |
| Bettin–Chandee `thm:boundTri` | arbitrary coefficients in reciprocal phase, L2 norms | phase parameter | after dispersion/Cauchy | **Building block only** |
| Maynard III main Type II | arbitrary divisor-bounded `alpha,beta`, one SW; `mu` explicitly SW | **sup over all reduced residue classes** | **L1 absolute discrepancy** over factorable `qr` | **Yes, nontrivial d>1 slice** |
| Wright 2026 `cor1.1.5` | arbitrary divisor-bounded coefficients, one SW | requires fixed integer `|a|<=X/12` in large-shift cases | L1 over q | **No for Goldbach** because residue integer is `N_Goldbach > X~ab` |

### ABL warning

ABL TypeII is tempting because its coefficient and large-shift ranges look close. But its published q-average does not allow the essential external `mu(q)`. Treating it as an L1 theorem would be an invalid strengthening. Thus it is not credited as a direct Route086 region.

### BC/DFI warning

BC/DFI estimate reciprocal Kloosterman phases produced **after** dispersion/completion. BC explicitly Cauchys an arbitrary coefficient into an L2 norm. They are not a theorem on `ab+cd=N` with both Möbius signs intact.

## 5. Genuine Maynard-controlled region

Maynard III `prpstn:MainProp` assumes

`QR=x^(1/2+delta)`, `NM asy x`,

`x^(6delta)log^C x <= R <= x^(1/10-3delta)/log^C x`,

`Q x^(2delta)log^C x <= N_SW <= x^(1/2-3delta)/log^C x`,

and gives an `x/log^A x` **L1 absolute** discrepancy uniformly in the reduced residue.

A concrete nonempty Route086 slice is:

- full modulus `c=qr ~ x^0.501`;
- `r~x^0.09`, `q~x^0.411`;
- one `a,b` factor in the SW slot at `x^0.45`, the other at `x^0.55`;
- `d~x^0.499`;
- `(c,N_Goldbach)=1`;
- `c` restricted to this conveniently factorable slice.

For example `delta=0.001` gives genuine room in Maynard's inequalities. Use `mu` in the SW slot and normalize `log/L`. The fixed Goldbach residue is allowed because Maynard is uniform over reduced residues. `log d=log(N-ab)-log c` and smooth partial summation cost only powers of `log N`. Taking Maynard's error exponent A large absorbs these losses and all polylogarithmic dyadic/factor partitions, yielding a summable `o(N/log N)` discrepancy error.

This is a **real published-theorem match**. It shows Route086 is not merely cosmetic locally.

But Maynard requires convenient factorization of the modulus; it does not control a full generic c-box. I do not silently extend this certified slice through `(c,N)>1` either.

## 6. Explicit surviving relative-open box

Fix small `eps>0`. On

`alpha+beta=1`, `gamma+delta=1`,

let

`U_eps = { 1/2+eps < alpha,gamma < 1/2+2eps }`,

so `beta,delta` lie in `(1/2-2eps,1/2-eps)`. Keep both products `ab` and `cd` a fixed positive proportion of N.

This whole balanced box remains open:

- ABL TypeII's arbitrary-coefficient short factor is only up to `x^(1/4+eta)`;
- ABL/Pitt/Topacogullari shifted theorems have fixed structured shifted coefficients;
- Maynard controls only appropriately factorable modulus slices (prime/unfactorable a or c remain);
- Wright's L1 theorem fails the Goldbach fixed-shift-size hypothesis;
- BC/DFI are downstream reciprocal-phase L2 tools;
- using b or d as modulus puts a hard quotient weight `mu((N-...)/b)` or `mu((N-...)/d)` outside the theorem class.

Thus `U_eps` is an explicit relative-open survivor, even though useful sub-slices inside it can be removed by Maynard.

## 7. The `d=1` atom still blocks global closure

`d=1` is exactly

`S(N) sum_{ab+c=N} mu(a)mu(c)log b = S(N) C_mu(N)`.

No named theorem audited here gives the required fixed-N estimate for this atom. More importantly, Route085/G151 says it must remain coupled to the prime-side minor after the full major cancellation. Bounding it separately is not assumed.

Therefore even a hypothetical solution of every `d>1` smooth box would not by itself complete Route086.

## 8. Weakest genuinely new input

The missing theorem should be formulated directly before Cauchy in the additive-product variables.

For the surviving balanced generic-modulus region, a minimal local statement is:

> For every fixed small eps and smooth W supported in `U_eps`, with `ab` and `cd` both macroscopic,
> 
> `sum_{ab+cd=N,d>1} mu(a)mu(c)log b log d W(a,b,c,d) = M_W(N) + O_A(N log^{-A}N)`
> 
> uniformly for even N and arbitrary A, including generic squarefree/unfactorable a,c. `M_W(N)` is the actual dispersion principal/diagonal term and must be retained, not set to zero. Both Möbius coefficients must survive until theorem-level cancellation rather than being Cauchyed into norms.

For complete closure, sum the remaining hard d>1 boxes **together with the exact d=1 atom**, and require their retained `M_W` terms to match the restriction of the single Route085/G151 global major. The remainder must be `o(N/log N)`.

That is weaker than proving every factor box from scratch because Maynard III already removes a genuine nontrivial subregion, but it is still a new theorem.

## Bottom line

Route086 improves the geometry enough to expose a **real Maynard III region**, but it does not furnish a published full proof. The residual problem is now sharper:

**generic balanced/unfactorable two-Möbius additive-product dispersion + the coupled `d=1` centered endpoint, with the global major/diagonal recombination preserved.**
