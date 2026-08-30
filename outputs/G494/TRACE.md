# G494 TRACE

Date: 2026-08-30  
Durable child: `goldbach-g494-260830`  
Logical session: `s_94207ba754555b576647f3fa`  
Run: `r_344721919ad59a7c76e6c40d`

## 0. Scope and protocol

Task: attack the exact G477 centered short-shift family

`h1*r1*r2 - h2*p1*p2 = k*q`, `|k| <= H^2`,

after the uniform principal baseline has already been subtracted. Explore DFI/dispersion, determinant methods, divisor correlations, delta/Kuznetsov, additive combinatorics, and semiprime distribution. Keep centered signs; never treat the self-diagonal as a lower bound.

Hard rules followed:

- fixed adversarial Goldbach target `N` throughout the original Route194 packet;
- no target averaging introduced;
- exact G477 centering retained;
- no Lean/lake;
- no push;
- all project writes confined to `outputs/G494`;
- Goldbach remains OPEN.

## 1. Durable workflow

Started a new Local Shell durable logical session:

- session `s_94207ba754555b576647f3fa`;
- run `r_344721919ad59a7c76e6c40d`;
- Goal plan `84bf01f522d7439fa5bbeb1d53d7ba5b`.

Bound successfully with

`python -m lws child-bind-session goldbach-g494-260830 --session-id s_94207ba754555b576647f3fa`.

## 2. Project sources read

Hashes recorded before child writes:

- `00_RESEARCH_PROTOCOL.md` — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G494.md` — `7abdb0da7b5887e0979cd8a8f20891e812a329531c7c8eb2fecb46713deb53c4`.
- `outputs/G477/RESULT.md` — `f8d6c016ab58837aea4b5bf030ab88fc4be89bb459b62d78000a8897a4ace02f`.
- `outputs/G477/TRACE.md` — `b11724ff3c300f1c1960c4645a75e9418743b2976979d62860fb58b543acd946`.
- Route194 — `e7565d430c0b32ffcaec57a0212ba554d604c8e875ac080107af9b6567b54a58`.
- `outputs/G446/RESULT.md` — `1dcd32763acb578102130560f25877883c01e732d75287d6f0878b678edb0ad9`.
- `outputs/G448/RESULT.md` — `339b6db84bcfa3e115449be68b82dea7755df177019de0573c0016b218339d0c`.
- `outputs/G450/RESULT.md` — `84a0760370fdabe80361f65775894b81fe0a09b94597c1f298c842cafea6e548`.

`outputs/G494` did not exist before this child wrote its files.

## 3. Starting G477 identity

G477 proves, on prime `q~Q`,

`V_q = q ( D_q - |T|^2/(q-1) )`,

where `D_q` is the weighted collision count for

`h1*r1*r2 == h2*p1*p2 (mod q)`.

The full congruence is

`h1*r1*r2-h2*p1*p2=kq`, `|k| << H^2`.

G477 also proves:

- the principal/uniform baseline is already the subtracted `|T|^2/(q-1)`;
- `k=0` gives only the identity/permutation semiprime diagonal at legal M2 scale separation;
- this diagonal is created by the positive moment and is neither physical main term, Poisson zero mode, nor principal character;
- the self-diagonal is not a lower bound for the true centered moment.

Those facts were treated as certified inputs and preserved exactly.

## 4. New compression to a single coefficient sequence

Define

`c(n)=sum_{h*p1*p2=n} A(h,p1,p2)`

for one legal separated Route125 localizer.

Regrouping the G477 tuple pairs gives exactly

`D_q = sum_{n1 == n2 (mod q)} c(n1) conjugate(c(n2))`.

Therefore

`D_q-|T|^2/(q-1)`

is the unit-residue centered variance

`E_q(c)=sum_{a in units mod q} |sum_{n==a(q)}c(n)-T/(q-1)|^2`.

This is purely algebraic and keeps all centered signs.

## 5. Scale computation

Inherited balanced M2 scales:

`Q=N^(1/2)`,
`H=N^(beta-1/2)`,
`P1,P2=N^(beta/2)`,
`U=P1P2=N^beta=QH`,
`4/7<beta<7/12`.

The compressed product scale is

`X=HU=QH^2=N^(2beta-1/2)`.

Put `theta=2beta-1`, so `1/7<theta<1/6`. Then

`X=Q^(1+2theta)` and `Q=X^(1/(1+2theta))`.

Exact endpoint checks:

- `beta=4/7`: `X=N^(9/14)`, `Q=X^(7/9)`, `H=X^(1/9)`, `P=X^(4/9)`;
- `beta=7/12`: `X=N^(2/3)`, `Q=X^(3/4)`, `H=X^(1/8)`, `P=X^(7/16)`.

Thus the required modulus satisfies `Q=X^(3/4..7/9)`.

The shift range is exactly natural:

`H^2=X/Q`, hence `|k|<=X/Q`.

## 6. Exact sufficient theorem normalization

G477 asks for

`sum_q V_q << Q^3 H^2 N^(-2eta)`.

Since `V_q=q E_q(c)` and `q~Q`, this is equivalent to

`sum_q E_q(c) << Q^2 H^2 N^(-2eta)`.

Using `X=QH^2`, the right side is

`Q X N^(-2eta)`.

So G494's exact successor theorem is a fixed-power **sub-BDH** estimate

`sum_{q~Q} E_q(c) << Q X N^(-2eta)`.

Ordinary character orthogonality plus the multiplicative large sieve gives only `QX N^o(1)`, exactly the critical scale.

This normalization was checked with exact rational arithmetic during exploration.

## 7. DFI / dispersion exploration

Current primary literature checked includes:

- Fouvry--Radziwiłł, `arXiv:1811.08672`, *Level of distribution of unbalanced convolutions*;
- Thomas Wright, `arXiv:2604.25177`, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*;
- classical Duke--Friedlander--Iwaniec bilinear Kloosterman-fraction technology.

Fouvry--Radziwiłł gives a weak level `1/2+1/66` for its unbalanced convolution interface. Wright improves parameter regions through a fixed-factor trilinear theorem but remains near the square-root modulus scale.

G494 instead needs a quadratic centered variance with `Q>=X^(3/4)`. No legal variable substitution into the checked theorems was found.

Applying the bare large sieve after compressing to `c` returns exactly `QX`, so ordinary dispersion without new arithmetic input is circular at the target power.

## 8. Determinant-method exploration

For fixed `kq`, rewrite the collision as

`det [[h1,h2],[u1,u2]] = kq`, `u_i=semiprime`.

This gives a useful geometry but does not yield the desired theorem because:

- the box is highly anisotropic (`u/h ~ Q`);
- lower-row entries are prime-semiprime restricted;
- a raw point count does not subtract the exact uniform residue baseline;
- G494 needs a fixed-power error below the centered main density, not merely an upper bound.

No checked determinant-surface theorem provides that weighted centered asymptotic.

## 9. Shifted divisor/correlation exploration

The same equation is a shifted correlation

`sum_n c(n+kq) conjugate(c(n))`.

Classical additive-divisor and modern shifted-multiplicative-function methods are relevant precedents, but their coefficient classes and/or shift uniformity do not match the prime-restricted `c`.

Important exceptional-set guardrail: the prime-q/short-k family has pair count

`~ (Q/log Q) H^2 = X/log Q = o(X)`.

Therefore a theorem valid for “all but o(X) shifts” may have every G494 shift inside its exceptional set. An almost-all-shift theorem is not enough without a quantitatively much smaller exceptional set or special control of multiples of prime `q`.

## 10. Delta / Kuznetsov exploration

A delta-symbol expansion would lead to transformed prime sums and Kloosterman-type kernels. No general obstruction prevents such a new theorem, but the required interface must retain simultaneously:

- both semiprime products;
- both short h variables;
- the q family;
- all k up to H^2;
- exact principal centering;
- fixed-power error below QX.

Routine completion+Cauchy loses the centered joint structure and falls back to the large-sieve scale. No checked Kuznetsov theorem directly gives the G494 six-variable centered estimate at `Q=X^(3/4..7/9)`.

## 11. Additive-combinatorial exploration

Primary product-of-primes support results checked:

- Matomäki--Teräväinen, `arXiv:2301.07679`, *Products of primes in arithmetic progressions*;
- Szabó, `arXiv:2208.05762`, *On the existence of products of primes in arithmetic progressions*.

These demonstrate strong multiplicative support/dense-model phenomena, but support density is not L2 equidistribution. Even representation in almost every residue class would not imply `E_q(c)` is power smaller than its natural variance.

The prime-size regime is also different from the prescribed M2 dyadic boxes.

## 12. Semiprime-distribution exploration

At semiprime scale `U`, the modulus is

`Q=U^(6/7..7/8)`.

This is far beyond the checked two-prime distribution levels. Convolution with the short h factor raises the total length to `X` and improves the relative exponent only to `Q=X^(3/4..7/9)`, still outside the checked divisor/prime AP ranges.

No semiprime theorem supplied a positive attachment.

## 13. Strategic interpretation

For a generic length-X coefficient sequence with L2 mass of power X, natural centered residue variance is `~X` per q, hence `~QX` after the q-family. The large sieve has the same power scale.

Therefore G477's sufficient variance theorem asks for sub-generic/sub-BDH variance.

This is a heuristic difficulty assessment, **not a lower bound**. It does not contradict G477's exact uniform-ratio cancellation example. Arithmetic structure could in principle force much smaller centered variance.

The compression does, however, show that trying to solve M2 specifically through the first positive centered moment is a stronger target than merely finding cancellation in the original signed near-primitive Gauss-character sum. The direct signed Route194/G448 theorem remains strategically distinct.

## 14. Final classification

- exact `c(n)` centered-residue reformulation: `proved_lemma`;
- scale `X=QH^2`, modulus `Q=X^(3/4..7/9)`: exact algebra;
- short shift `|k|<=X/Q`: exact support identity;
- required sub-BDH theorem `sum E_q << QX N^-2eta`: exact equivalent sufficient target;
- standard large-sieve bound `QX`: literature/direct normalization;
- DFI/dispersion direct closure: no;
- determinant-method direct closure: no theorem found;
- divisor-correlation/almost-all-shift direct closure: no;
- delta/Kuznetsov direct closure: no theorem found;
- additive combinatorics support => variance implication: no;
- semiprime AP direct closure: no;
- fixed-power centered variance gain: OPEN;
- M2: OPEN;
- Goldbach: OPEN.

## 15. Files

G494 created only:

- `outputs/G494/RESULT.md`;
- `outputs/G494/TRACE.md`.

Final freeze/hash/durable-completion information:

- `RESULT.md` frozen read-only.
- frozen RESULT SHA-256: `8896d604417d1a8f543fe83edcbf88451e7cd25a50f98beac765b3f80a207317`.
- exact child artifact set at freeze: `RESULT.md`, `TRACE.md` only.
- `child-spawn-status`: empty list; no unresolved spawn transaction.
- `child-complete goldbach-g494-260830` succeeded with completion ref `sha256:8896d604417d1a8f543fe83edcbf88451e7cd25a50f98beac765b3f80a207317`.
- `RESULT.md` was not edited after freezing/hashing.
