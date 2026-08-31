# G543 SOURCE_PROVISIONAL — independent primary-source memo

Date: 2026-08-31
Status: frozen before reading G526 or Route229/234.

## 1. Sources inspected independently

### MPSSh 2020 primary source

S. Macourt, G. Petridis, I. D. Shkredov, I. E. Shparlinski, *Bounds of Trilinear and Trinomial Exponential Sums*, arXiv:2003.03493.

Cached TeX inspected directly at `outputs/G525/sources/mpssh_2003.03493.tex`, SHA-256
`f8538608572f63747b9a7216638d491f65ab8728119381abf9bdc70a2ff58fa0`.

The paper defines, for arbitrary sets `X,Y,Z subset F_p`, the unary-weight sum

S(X,Y,Z;alpha,beta,gamma) = sum_{x in X,y in Y,z in Z} alpha_x beta_y gamma_z e_p(xyz),

with each weight bounded in sup norm by 1. It also defines the more general pair-weight sum T with bounded rho_{x,y}, sigma_{x,z}, tau_{y,z}.

Theorem 6.1 (`thm:STsums` in the primary TeX) states for the unary-weight sum, under the single displayed size condition `Y <= p^(1/2)`,

S << p^(1/4+o(1)) X^(3/4) Y^(21/26) Z^(1/2) E^x(Z)^(1/8).

The energy-bearing theorem role is therefore **Z**. The theorem is stated for arbitrary sets; there is no interval-position or ordering requirement on X,Y,Z beyond the displayed Y condition. For the pair-weight T sum the source instead assumes `Y,Z <= p^(1/2)` and gives

T << p^(1/8+o(1)) X^(7/8) Y^(47/52) Z^(47/52) + X Y Z^(3/4).

The G543 asymmetric two-split mechanism is naturally an S-bound attachment, not a T-bound attachment.

### Cilleruelo–Garaev interval source

J. Cilleruelo, M. Z. Garaev, *Congruences involving product of intervals and sets with small multiplicative doubling modulo a prime and applications*, arXiv:1404.5070v2 / Math. Proc. Camb. Phil. Soc. 160 (2016), 477–494.

Primary arXiv source/HTML was inspected independently. MPSSh explicitly invokes Equation (3) of this paper for the shifted reciprocal interval application.

MPSSh takes an arbitrary-position integer interval I=[k+1,k+Z] embedded in F_p and the set

  Zset = { z^{-1}+a : z in I }.

For a fixed nonexceptional lambda, its multiplicative-energy equation reduces to

  (y+b)(z+b)=mu,   y,z in I,

with b,mu depending on a,lambda. Cilleruelo–Garaev Equation (3) gives uniformly for such translated intervals a solution bound

  Z^(3/2) p^(-1/2+o(1)) + Z^(o(1)).

MPSSh separately counts the exceptional product values 0 and a^2 by O(Z^2), sums over O(Z^2) lambda-values, and obtains the explicit primary-source consequence

  E^x(Zset) <= Z^(7/2) p^(-1/2+o(1)) + Z^(2+o(1)).

Hence the clean interval-energy regime

  E^x(Zset)=Z^(2+o(1))

holds whenever `Z <= p^(1/3)` (and with a fixed power margin if one wants all `p^(o(1))` losses harmless inside a strict deletion cell). The interval may start at arbitrary k; no origin-at-zero assumption is present.

## 2. Invariance/interface checks

- Nonzero scalar dilation preserves cardinality and multiplicative energy: E^x(cA)=E^x(A).
- Inversion on a unit set preserves multiplicative energy: E^x(A^{-1})=E^x(A), because the product equality simply inverts.
- Thus a fixed nonzero numerator dilation may be absorbed into a theorem set without changing the source hypotheses. Likewise the theorem is indifferent to replacing a physical unit interval image by its inverse image, provided all denominators are units.
- The primary MPSSh S theorem allows arbitrary bounded unary complex weights. Smooth dyadic/tensor coefficients are therefore source-legal after normalization by their sup norm; logarithmic/divisor-size weights must first be factored out as `p^(o(1))`/log losses and cannot be silently treated as <=1.
- Because only Y carries the source size restriction in the S theorem, the asymmetric assignment X=long, Y=short, Z=short is source-legal whenever the short length is <=p^(1/2). The energy input on Z additionally asks for the stronger short-length condition <=p^(1/3) if one wants E^x(Z)=Z^(2+o(1)).
- Zero/nonunit points cannot be inverted. They must be removed or estimated separately before the reciprocal theorem attachment. MPSSh's shifted-reciprocal energy discussion itself explicitly isolates zero-product exceptional values, so there is no hidden claim that inversion is legal at zero.

## 3. Exact asymmetric two-split source algebra

Let the theorem-facing cardinalities be

  X=T,   Y=T/r,   Z=T/r,

and assume the short translated reciprocal set satisfies

  E^x(Z)=(T/r)^(2+o(1)).

Substitution into the primary S bound gives

  p^(1/4+o(1)) T^(3/4) (T/r)^(21/26) (T/r)^(1/2) (T/r)^(1/4)

  = p^(1/4+o(1)) T^(30/13) r^(-81/52).

The physical theorem-facing volume is

  XYZ = T^3 r^(-2).

Therefore the exact source-level ratio to trivial volume is

  p^(1/4+o(1)) T^(-9/13) r^(23/52).

This independently confirms the claimed **r^(23/52)** restoration exponent. It is a consequence of the unequal theorem exponents and cannot be replaced by an integer family count without losing the actual gain.

At this stage no project-specific translation from `(p,T,r)` to `(beta,rho)` has been imported from G526 or Route229/234. The source-level strict nontriviality inequality is exactly

  p^(1/4) T^(-9/13) r^(23/52) <= p^(-delta)

for some fixed delta>0 after all subpower/log losses.

## 4. Guardrails before sibling comparison

- Fixed adversarial Goldbach target N is untouched; neither primary theorem averages N.
- The MPSSh source theorem controls a nonzero additive character sum over a prime field. Any zero/principal Fourier mode in the project reduction must be handled by its own exact/main-term argument, not by Theorem 6.1.
- Exceptional/nonunit denominator sectors and numerator=0 mod p sectors must be separated before using inversion/dilation.
- A component theorem does not imply whole-U1/whole-Type-III deletion without exact restoration of residue classes and all outer physical families.
- Every final project inequality must have fixed positive margin because the primary estimates contain `p^(o(1))` and the project also carries logarithmic/tensor decomposition losses.

This memo is deliberately frozen before opening G526 or Route229/234.
