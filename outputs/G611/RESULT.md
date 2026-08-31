# G611 RESULT — G596 double-pole target survives; exact 2-adic sharpening

Date: 2026-08-31
Durable child: `goldbach-g611-260831`
Logical session: `s_1e0749e682820d010a2423f4`

## Verdict

**PASS WITH 2-ADIC SHARPENING; NO CURRENT CLOSURE THEOREM. Goldbach remains OPEN.**

G611 independently hostile-audited G596's exceptional double-pole mode from the primary Guo/KMT interfaces and the exact H4 primitive-collapse algebra. The central target survives unchanged at power scale.

Let

`g=(Bu,C)`, `Bu=g a`, `C=g c`, `(a,c)=1`, `M=c-a n`.

On surviving squarefree primitive support,

`P_{Bu}^{(tau)}(C-Bun) = 1_{(M,g)=1} mu(g) g^{-i tau} P_1^(tau)(M)`.

For the unique possible primitive real exceptional character chi of conductor q0 and simple real zero beta0,

`sum_M chi(M) P_1^(tau)(M) M^{-s} = -L'(s-i tau,chi)/L(s+i tau,chi)`.

Thus the projector pole is at

`s=beta0-i tau`

with exact residue

`-L'(beta0-2 i tau,chi)/L'(beta0,chi)`.

The outer exceptional Mobius transform is `1/L(s,chi)`, with residue `1/L'(beta0,chi)`. Therefore the clean double residue has exactly one leading minus and the squared denominator

`-L'(beta0-2 i tau,chi)/L'(beta0,chi)^2`.

No missing Perron factor, denominator, or sign changes the target scale.

## 1. Exact same-character local coefficient

Define

`kappa(a,c;q0) = (1/phi(q0)) sum_{r mod q0,(r,q0)=1} chi(r) chi(c-a r)`.

Write `q0=2^nu qodd`, `nu in {0,2,3}`, with qodd odd squarefree.

For every odd prime `p|q0`, G611 independently re-derived G596's exact formula:

`kappa_p(a,c) = chi_p(-a)` if `p|c`;

`kappa_p(a,c) = 0` if `p∤c` and `p|a`;

`kappa_p(a,c) = -chi_p(-a)/(p-1)` if `p∤ac`.

Hence with

`rodd=qodd/(qodd,c)`,

`(a,rodd)>1` forces `kappa=0`, while otherwise

`|kappa| <= 1/phi(rodd)`.

The maximally aligned face `q0|c` still has

`kappa=chi(-a)`, `|kappa|=1`.

### Exact 2-adic sharpening

G596 used only the safe bound `|kappa_2|<=1`. G611 gives the complete primitive-real table.

For conductor 4, chi_{-4}:

- `c=0 mod4`, a odd: `kappa_4=chi_{-4}(-a)`;
- `c=2 mod4`, a odd: `kappa_4=chi_{-4}(a)`;
- c odd: `kappa_4=0`.

For conductor 8, chi_8=(2/.):

- `c=0 mod8`, a odd: `kappa_8=chi_8(-a)`;
- `c=4 mod8`, a odd: `kappa_8=-chi_8(a)`;
- otherwise: `kappa_8=0`.

For conductor 8, chi_{-8}=(-2/.):

- `c=0 mod8`, a odd: `kappa_{-8}=chi_{-8}(-a)`;
- `c=4 mod8`, a odd: `kappa_{-8}=chi_{-8}(a)`;
- otherwise: `kappa_{-8}=0`.

Thus there are additional exact 2-adic zero faces. However surviving partial 2-adic alignment can still have magnitude one, so G596 was right not to claim a generic 2-adic saving. The fully aligned obstruction is unchanged.

## 2. Progression normalization

The exceptional projector density carries

`q0/phi(q0)`,

not `1/phi(q0)`.

This factor remains attached to the full exceptional conductor even after misaligned odd local factors are exposed. Prime by prime, the combined scalar `(q0/phi(q0))*kappa` contributes

- aligned odd p: `[p/(p-1)] chi_p(-a)`;
- misaligned unit odd p: `-[p/(p-1)^2] chi_p(-a)`;
- residual p dividing a: zero.

Therefore there is no hidden `q0^{-1}` saving and no replacement by a reduced aligned-conductor density. G596's normalization passes.

## 3. Physical shifts, logarithms, and p-adic alignment

The exact H4 primitive collapse retains the physical scalar

`mu(u) mu(g) g^{-i tau}`

and rescales the E-localizer by `E=gE'`. The exceptional density is in the primitive variable `M=c-a n`; there is no missing `g^(beta0-1)` factor.

The physical `log k` is exactly what creates the numerator derivative `-L'`. Any additional exterior logarithmic amplitudes inherited from H4 must remain in the promoted physical weight/localizer class with their actual size and derivative bounds. They may not be silently normalized away from the exact main.

Full p-adic alignment is exactly

`v_p(C) >= v_p(Bu)+v_p(q0)`

for every `p|q0`, including `v_2(q0)=2` or `3`. This is equivalent to `q0|C/(Bu,C)` and was independently finite-checked.

## 4. Correct double-residue functional

On the clean unit primitive model the mandatory matched pole is

`M_dbl^(tau)(a,c;W)`

`= -(q0/phi(q0)) kappa(a,c;q0)`

`  * L'(beta0-2 i tau,chi)/L'(beta0,chi)^2`

`  * integral x^(beta0-1) (c-a x)^(beta0-i tau-1) W(x) dx`.

The actual H4 term additionally carries

`mu(u) mu(g) g^{-i tau}`

and the exact finite gcd/unit masks and rescaled factor localizers.

At tau=0 and full alignment this reduces to

`-(q0/phi(q0)) chi(-a)/L'(beta0,chi)`

` * integral x^(beta0-1)(c-a x)^(beta0-1)W(x) dx`.

The factor `1/L'(beta0,chi)` is retained exactly; no audited source allows it to be treated as harmless. Thus the correct problem is a matched-pole subtraction problem, not a theorem declaring the exceptional mode to be error.

## 5. Current theorem audit

No current established theorem closes the resulting aligned outer affine sum.

- **KMT, Proc. LMS 2023:** retains a most-correlated-character main and isolates the possible exceptional primitive real conductor, but its variance/AP theorem does not control this fixed affine double-pole coupling.
- **Lichtman, QJM 2022:** explicitly identifies fixed-shift Mobius cancellation on shifted primes as a folklore conjecture and proves cancellation only after averaging the shift.
- **Guo, arXiv:2608.23500v3 (2026):** supplies the quantitative growing-shift logarithmic Chowla and the one-exceptional-conductor progression-Fourier architecture, but not the fixed adversarial H4 affine theorem.
- **Wright, arXiv:2507.10780 (2025):** controls primes in arithmetic progressions under a Siegel-zero hypothesis; it does not control the simultaneously pretentious outer `mu(n)chi(n)` factor.

A version-sensitive near-miss is Carella arXiv:2206.12956. The current v3 full text places its Mobius shifted-prime theorem under an explicit unproved `Hypothesis 2.1`; therefore it is **conditional and inadmissible** as an unconditional G611 input. Earlier unconditional-looking formulations cannot be imported in place of the current theorem statement.

A July 2026 ResearchGate-only preprint claiming fixed two-point Chowla was also found. No arXiv/journal version or independent verification was found; G611 does not treat it as established theorem input.

## 6. Weakest successor theorem in workspace notation

Guo's primary exceptional-modulus argument gives at most one primitive real exceptional conductor satisfying

`q0 <= exp(R^rho) R^2`,

and, if it exists, ineffectively

`q0 >>_A R^A`

for every fixed A. Only primitive bad faces with

`q0/(q0,c) <= Omega`

need exceptional bookkeeping; the strongest face is `q0|c`.

A sufficient successor theorem must be uniform for:

- every fixed adversarial even target C;
- every inherited legal heavy-H4 tensor with macroscopic n-length Y and physical subpower u-family X;
- `g=(Bu,C)`, `a=Bu/g`, `c=C/g`, with g squarefree and `(c-a n,gq0)=1` on the primitive unit face;
- every material `|tau| <= (log N)^D` for fixed D;
- the exact H4 smooth coefficient/localizer class, including all exterior logarithmic amplitudes, with polylogarithmically bounded normalized derivatives.

It must prove:

1. **matched-pole extraction:** after the physical u/g/frequency families are restored, the exceptional projection equals the fully localized version of the double residue above — with the exact 2-adic kappa table, unit/gcd masks, rescaled factor localizers and `mu(u)mu(g)g^{-i tau}` — plus `O_A(XY (log N)^(-A))`;
2. **outer-main control:** the signed outer sum of these explicit double-residue mains is `O_A(XY (log N)^(-A))`, unless an exact physical recombination with another retained exceptional main is proved;
3. the centered nonexceptional remainder obeys the same H4 error budget.

This is weaker and more precise than asking for a generic fixed-shift prime theorem, because it allows the exceptional pole explicitly and asks only for cancellation after the correct matched mode has been removed.

## 7. Classification

| Claim | G611 verdict |
|---|---|
| primitive H4 collapse and `g^{-i tau}` shift | **PASS** |
| projector exceptional pole location | **PASS** |
| projector residue | **PASS** |
| outer `1/L` residue | **PASS** |
| odd local coefficient (596.6) | **PASS** |
| exact conductor-4/8 coefficient | **SHARPENED by G611** |
| `q0/phi(q0)` density normalization | **PASS** |
| full p-adic alignment condition | **PASS** |
| double-residue sign / denominator | **PASS** |
| hidden residual power from local factors | **NO** |
| current published/primary theorem closes aligned outer sum | **NO** |
| G596 target needs scale-changing repair | **NO** |
| G596 target promotion | **CERTIFY, with exact 2-adic table appended** |
| Goldbach conjecture | **OPEN** |

## Bottom line

G596 correctly identified the first exceptional bad-branch wall after primitive collapse. G611 certifies the double-pole target and sharpens its local conductor anatomy: the mod 4/8 factors have additional exact zero faces, but the surviving aligned/partially aligned 2-adic modes can still have unit magnitude. Nothing found changes the physical scale or removes the fully aligned double-pole obstruction.

**Goldbach remains OPEN.**
