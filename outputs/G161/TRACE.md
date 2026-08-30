# G161 TRACE — hostile source-level audit of the symmetric two-Mobius coordinate

Date: 2026-08-29
Durable child: `goldbach-g161-260829`
Logical session: `s_3ee4ad56f757caa4ef9eb488`
Scope: only `outputs/G161` written. No Lean/lake. No push.

## 0. Protocol / mandatory corpus

Read in full:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G161.md`
- Routes 070, 080, 082, 083, 084, 085, 086
- G131, G138, G144, G145, G146, G147, G148, G150, G151, G152 RESULT/TRACE files.
- `outputs/G149` does not exist. `tasks/G149.md` exists and G150 is the replacement hostile audit of that rough-harmonic-major target. I did not silently invent a G149 result.

Primary theorem sources read:

- Assing–Blomer–Li, arXiv:2005.13915 source: `literature/assing_blomer_li_2005.13915.tex`.
- Bettin–Chandee primary TeX: `outputs/G55/bettin_chandee_primary.tex`.
- Maynard III primary TeX: `outputs/G127/sources/maynard_III/Uniform.tex`.
- Wright 2026 primary TeX: `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`.
- Topacogullari, *The shifted convolution of generalized divisor functions*, arXiv:1605.02364v1, source fetched and read in memory from export.arxiv.org; no source file was persisted.
- Pitt/DFI theorem shapes were cross-checked against ABL's explicit theorem generalizations/references and BC's primary-source quotation of the DFI97 main bilinear Kloosterman-fraction estimate. No claim below relies on a stronger DFI/Pitt statement than those quoted there.

Local SHA256 provenance:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- G161 packet: `f0c5db313321b3a6b93d873ee091961ae14f1235f0e5af3aece45a37b221998b`
- Route070: `76b254d71c7012782d40cc8ecb8e776bae93cc77421c4c1999aeb94c40900968`
- Route080: `18c525ba6486d9fab540d8d48d22337401753d3b7aae1544a9c7943efc65bcd5`
- Route082: `2217baad4f125e9146a816c48cda363e046691ebb2468a26f8a2936f4ee235e6`
- Route083: `0e0bbd0b7ae1e291c3c8d7c3c5bc9719c9ee8f544ab19003e81234404a994e46`
- Route084: `1548d8f377b4b9e5501fb35b0556ad2f48897b29b48488bb4b5b180a83142671`
- Route085: `741e96f37a5a77c9107f5be92b237b24f8bf23e248013ada9e54f3c25057c55f`
- Route086: `0d94e1659f8dac15ff571454916a800c0b46fccc340c921f2c9d831caa29d864`
- ABL: `5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`
- BC: `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`
- Maynard III: `e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`
- Wright 2026: `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`

## 1. Coefficientwise verification of the coordinate

Let `S = mathfrak S(N)` and

`G_N(1)=S`, `G_N(d)=log d` for `d>1`.

Equivalently

`G_N = log + S * 1_{d=1}`

because `log 1=0`. Hence

`mu * G_N = mu*log + S mu = Lambda + S mu`.

This is coefficientwise exact, including all boundary cases:

- `n=1`: RHS is `S`; LHS is `Lambda(1)+S mu(1)=S`.
- `n=p`: convolution gives `log p - S`, equal to `Lambda(p)+S mu(p)`.
- `n=p^k`, `k>=2`: the `d=1` term is killed by `mu(p^k)=0`; `mu*log` gives `k log p-(k-1)log p=log p=Lambda(p^k)`.
- numbers with at least two distinct prime factors satisfy the standard `mu*log=Lambda` identity; the extra atom is exactly `S mu(n)`.

Expanding the first Lambda in `r_Lambda(N)+S C_mu(N)` gives

`T_N = sum_{ab+cd=N} mu(a)mu(c) log b G_N(d)`.

Boundary atoms:

- `b=1` vanishes because `log 1=0`.
- `d=1` is **not** negligible and is exactly

  `S sum_{ab+c=N} mu(a)mu(c)log b = S C_mu(N)`.

- the entire `d>1` part is exactly `r_Lambda(N)`, because `sum_{cd=n,d>1}mu(c)log d=Lambda(n)`.

Thus globally Route086 is algebraically equivalent to the original coupled binary object. Its only possible advantage is local theorem compatibility before the `a,b` and `c,d` convolutions are recombined.

## 2. Major/diagonal discipline inherited from Route085/G151

I retain G151's exact full-packet conclusion:

`T_N = S N + R_cent,m(N) + O_A(N/L^A)`

(up to the notation used there), and I do **not** set any local factor-box principal term to zero.

G138 already exhibits a genuine `N/log N` sector main. G146/G150/G151 show that c=1 and the full hyperbolic packet are required for the exact major cancellation. Therefore every theorem-fit test below distinguishes:

1. a published theorem controlling a local **discrepancy/error**, from
2. an unjustified claim that the whole local box is minor.

Only (1) is allowed. All principal/diagonal pieces must be retained and recombined globally.

## 3. Smooth localization and useful exact rewrite for d>1

Write dyadic scales as `a~A`, `b~B`, `c~C`, `d~D`, with the physical products `AB` and `CD` both at most `N` and, in the genuinely central region, `AB asy N`, `CD asy N`.

For `d>1`, orient with `c` as modulus. The equation is

`ab == N (mod c)`, `d=(N-ab)/c`.

The apparently coupled logarithm is harmless in a macroscopic complement box because of the **exact** separation

`log d = log(N-ab) - log c`.

Thus a smooth `d>1` box can be reduced, up to routine smooth partial summation/Mellin separation and log losses, to a product-in-progressions discrepancy for

`alpha_a = mu(a)`, `beta_b = (log b)/L`

(or the roles interchanged), with a smooth weight in `ab`, followed by an external `mu(c)` and at most two powers of `L`. If a theorem gives `x log^{-K}x` with arbitrary K and an L1 average over the moduli, those log losses and O(L^O(1)) dyadic partitions are summable to `o(N/L)`.

The crucial issue is therefore **not** the `log d` weight. It is whether the theorem permits:

- arbitrary coefficients in the `a,b` convolution before a destructive Cauchy;
- fixed Goldbach residue `N mod c`, uniformly even when `N` is size x;
- an L1/absolute-value modulus average (or arbitrary modulus coefficients) so the outer `mu(c)` can remain intact until theorem application;
- generic enough moduli and the relevant factor-length range.

## 4. ABL theorem-by-theorem hostile fit

### ABL Theorem `thm1`

Statement: smooth `k,l,m` triple with **no arbitrary arithmetic coefficients**, estimating

`sum G(k,l,m) lambda(rklm+f)`

where `lambda` is a fixed Hecke eigenvalue sequence. Power saving exponent `23/24` is impressive but irrelevant to the Route086 coefficient class.

Verdict: **NO direct fit**. Replacing the Hecke coefficient by `mu*G_N` is not licensed; replacing the triple smooth coefficients by two Mobius factors is not licensed.

### ABL Theorem `lem8`

Statement: shifted correlation of two fixed Hecke sequences

`sum_n lambda(m1 n+f) lambda(m2 n+f) g(n)`

with squarefree `m1,m2` and detailed gcd factors.

Verdict: **NO direct fit**. Both shifted sequences are structural Hecke coefficients, not arbitrary Möbius/log convolutions.

### ABL Proposition `lem9`

Statement: bounded arbitrary `alpha_m,beta_n` and squarefree support in `m`, but the shifted side is still

`lambda(sigma mn+f)`.

The proof explicitly starts by Cauchy in the beta/n variable and then uses `lem8` on the resulting Hecke-Hecke correlation.

Verdict: **NO direct fit**. The arbitrary slots occur on the product side only. The other Route086 Möbius sign would have to be hidden in the shifted `lambda` slot, which is illegal. This is exactly the “arbitrary coefficients only after/around a Cauchy” trap G161 asked to test.

### ABL Corollary `cor10`

Statement: arbitrary bounded `alpha_m,beta_n`, squarefree `alpha_m` support, smooth `g(mn)`, but again the shifted coefficient is fixed Hecke `lambda(sigma mn+f)`.

Verdict: **NO direct fit** for the same reason.

### ABL Proposition `TypeII`

This is the closest ABL statement. It permits divisor-bounded arbitrary `alpha_m,beta_n`, `x=MN`, and

`x^eta <= N_short <= x^(1/4+eta)`, `Q <= x^(1/2+delta)`,

with large fixed numerator `|a1| <= x^(1+delta)`, and estimates a q-average of

`alpha_m beta_n u_R(mn * inv(a1)*a2; q)`.

The large-shift/residue uniformity is good enough for Goldbach (`a1=N_Goldbach` can be size x), and the `a,b` coefficient slots can indeed hold normalized `mu` and `log`.

But the published proposition is a **signed/smooth q-average**, not an L1 sum of absolute discrepancies and not a theorem with arbitrary q-coefficients. Route086 carries the essential outer factor `mu(c)` when `q=c`. Inserting `mu(q)` is not a stated specialization. Taking absolute values termwise destroys the theorem. Cauchy on q loses the modulus Möbius sign and demands an unstated second-moment theorem.

Verdict: **NEAR MATCH, NOT a direct Route086 theorem**. It would become directly useful if upgraded to permit arbitrary divisor-bounded modulus coefficients (or an L1 modulus discrepancy) in the same range.

This corrects an initially tempting but false inference: the disappearance of the prime quotient in Route086 is not by itself enough to make ABL TypeII applicable.

## 5. Topacogullari 1605.02364

Primary Theorem 1.1 (`thm: main theorem`) is for

`D_k^±(x,h) = sum d_k(n) d(n±h)`, `k>=4`, `h << x^(15/19)`,

with a power-saving asymptotic. The smooth theorem has the same structured coefficients. The source notes an extension to `h << x^(1-eps)` with weaker error and altered mains.

The proof opens `d_k` into smooth/dense factor variables; the Cauchy step merges those dense divisor variables and the hard shifted object remains a divisor correlation.

Verdict: **NO direct fit**. Route086 has two genuine Mobius coefficient slots. Neither `d_k` nor `d` is an arbitrary coefficient slot, and the Goldbach additive reflection is not converted to Topacogullari's fixed structured divisor-divisor shift by a legal regrouping. The shift range is a secondary obstruction; the coefficient class is already fatal.

## 6. Pitt / DFI / Bettin-Chandee

BC primary source defines

`B(M,N,A)=sum alpha_m beta_n nu_a e(theta a \bar m/n)`

and Theorem `thm:boundTri` gives an L2-norm bound with the `7/20` and `3/8` exponents. BC also quotes the DFI97 main bilinear Kloosterman-fraction estimate

`B_a(M,N) << ||alpha|| ||beta|| (a+MN)^(3/8)(M+N)^(11/48+eps)`.

These are genuine arbitrary-coefficient theorems, but in **reciprocal phase variables produced after dispersion/completion**, not in the original additive-product equation. BC's proof itself begins with Cauchy in one coefficient variable (`B <= ||alpha|| C_1^(1/2)`).

BC's determinant-equation corollary has `m1 n2 - m2 n1 = Delta`, smooth weights on the two m variables, and arbitrary coefficients only on the n variables. Positive `ab+cd=N` is not this determinant equation without making a positive variable negative, and the two Mobius coefficients do not land in the allowed slots anyway.

Pitt's results generalized by ABL similarly have fixed automorphic/divisor structure on the shifted side.

Verdict: **BUILDING BLOCK / NO direct fit**. A new dispersion derivation might end in BC/DFI, but that derivation is exactly part of the missing theorem; invoking BC/DFI at the starting line is circular. Their L2 norms also erase the very Möbius signs one hopes to exploit if Cauchy is applied too early.

## 7. Maynard III — the one genuine published nontrivial match

Maynard defines a Siegel-Walfisz sequence and explicitly notes that `mu(n)` satisfies it. Normalize every log coefficient by L; the missing powers of L are restored outside the theorem and are harmless because the theorem has arbitrary log savings.

### Main Type II proposition

Maynard's `prpstn:MainProp` has

`Q R = x^(1/2+delta)`, `NM asy x`,

`x^(6delta) log^C x <= R <= x^(1/10-3delta)/log^C x`,

`Q x^(2delta) log^C x <= N_SW <= x^(1/2-3delta)/log^C x`,

and divisor-bounded `alpha_n,beta_m`, with `alpha_n` Siegel-Walfisz. It concludes

`sum_{q~Q} sum_{r~R} sup_(a,qr)=1 | product-convolution discrepancy mod qr | <<_A x/log^A x`.

This is exactly the missing structural feature ABL TypeII lacks: **L1 absolute discrepancy and complete residue-class uniformity**. Hence an external bounded coefficient such as `mu(qr)` can be kept until the theorem and then discarded only after the theorem has supplied the needed cancellation/error bound.

A concrete nonempty Route086 region is, for example (exponents relative to `x asy N_Goldbach`):

- `c=qr ~ x^0.501`, with `r~x^0.09`, `q~x^0.411`;
- `a~x^0.45`, `b~x^0.55` (or a legal nearby smooth box);
- `d~x^0.499` so `cd asy x`;
- `(c,N_Goldbach)=1`;
- `c` restricted to the factorable-modulus slice represented by such q,r.

Taking `delta=0.001`, the displayed Maynard inequalities have a genuine margin (ignoring the adjustable log margins). `alpha_a=mu(a)` is SW and divisor-bounded; `(log b)/L` is bounded. The fixed residue `N_Goldbach mod c` is allowed because Maynard takes a supremum over all reduced residue classes. The exact identity `log d=log(N-ab)-log c` plus smooth partial summation only costs powers of L. Therefore the discrepancy contribution of this slice is `o(N/L)` after choosing Maynard's A large enough and summing O(L^O(1)) dyadic/factor partitions.

Maynard's `SecondProp` and `Zhang` proposition enlarge the factor-length coverage under more detailed factorization/residue-compatibility hypotheses. For the fixed Goldbach residue the residue-compatibility condition in the Zhang-type statement is not itself fatal: the residue mod a subfactor is automatically inherited from the same fixed N.

**Certified positive conclusion:** Route086 has a genuine published-theorem-compatible `d>1` subregion. It is not merely formal repackaging locally.

**But:** Maynard requires convenient factorization of the modulus. A generic dyadic c-box contains prime and otherwise inconvenient squarefree c. The theorem does not control the whole c-box. I also restrict the certified statement above to `(c,N)=1`; extending it through all non-reduced residue classes requires additional gcd bookkeeping not present verbatim in the theorem and is not credited here.

## 8. Wright 2026

Wright's Corollary `cor1.1.5` is also an L1 convolution-in-progressions theorem with divisor-bounded arbitrary coefficients and one Siegel-Walfisz factor. This superficially looks ideal.

However the large-shift cases require the fixed residue integer `a` to satisfy `1 <= |a| <= X/12`, where `X asy mn` is the product length. In a Goldbach orientation `mn=ab<N_Goldbach`, while the fixed residue integer is `a=N_Goldbach`. Thus `N_Goldbach <= X/12` is impossible in the relevant positive-product shell. The small-shift alternative is even less applicable.

Wright explicitly remarks in the introduction that no fixed positive delta is known for the generic beyond-half problem with `alpha=mu`, `beta=log`.

Verdict: **NO direct Goldbach-shift fit**, despite the correct arbitrary-coefficient/L1 architecture.

Wright's improved BC theorem is again a downstream reciprocal-phase estimate, not a direct escape from this shift obstruction.

## 9. Orientation/grouping audit

I tested the natural ways to expose a published theorem.

### (i) Group x=ab, y=cd, x+y=N

This is a shifted convolution of two localized arithmetic functions

`F(x)=sum_{ab=x}mu(a)log b`, `H(y)=sum_{cd=y}mu(c)log d`.

No ABL/Topacogullari/Pitt theorem permits **both** F and H to be arbitrary Möbius/log convolutions. Full recombination gives back `Lambda(x)Lambda(N-x)`.

### (ii) c as modulus

`ab == N (mod c)`, with external `mu(c)` and dense quotient log d.

- Maynard III: YES on factorable-modulus slices in its exponent ranges, with reduced residue.
- ABL TypeII: coefficient/range near-match but fails the external `mu(c)` modulus coefficient/L1 requirement.
- Wright: correct L1 architecture but fixed-shift-size condition fails.

### (iii) a as modulus

Symmetric to (ii), interchanging `(a,b)` and `(c,d)` for `d>1`. Same conclusions. It can enlarge the controlled union, but it does not remove generic balanced/unfactorable boxes.

### (iv) b as modulus

Then `cd == N (mod b)` but the quotient is `a=(N-cd)/b` and carries `mu(a)`. The hard Möbius weight is now a quotient-dependent weight, not an arbitrary product coefficient. None of the named AP theorems allows it.

### (v) d as modulus

Symmetric to (iv): quotient `c=(N-ab)/d` carries the hard Mobius weight. No named theorem fit.

### (vi) determinant / reciprocal-phase grouping

BC/DFI become available only after dispersion/completion and usually Cauchy. The original plus equation is not their determinant equation in positive variables, and no published reduction preserving both Mobius signs through the required ranges was found.

### (vii) Cauchy before applying a theorem

This is not credited as a solution. In ABL `lem9` and BC this is exactly how arbitrary coefficients are converted to L2 energies. The surviving bounds depend on norms, not the Möbius signs. G146/G152 already show that such norm placements are polynomially too expensive for the global target in the balanced regime.

### (viii) full convolution recombination

`d>1` recombines to Lambda on the right, and the full `(a,b)` sum recombines to Lambda on the left. This is binary Goldbach again. It is an identity, not progress.

## 10. Diagonal / main / aggregation accounting

- Maynard/Wright-type theorems estimate progression **discrepancies**, not the principal term. The principal term must remain in the ledger and be merged with the Route085/G151 global major. No local zero-main claim is made.
- ABL/BC dispersion theorems contain explicit diagonals or low-character pieces. These cannot be dropped before recombination.
- Ordinary dyadic localization contributes only `L^O(1)` boxes. Maynard's arbitrary `A` in `x/log^A x` absorbs normalized `log b`, `log d`, smooth partial summation, and those polylogarithmic counts in the certified slice.
- I do **not** use an `N^o(1)` gcd decomposition and call it a log loss. The clean Maynard-positive region is therefore stated with `(c,N)=1`.
- `d=1` is a separate centered atom and is not covered by any d>1 progression theorem.

## 11. Explicit relative-open survivor

Fix a small `eps>0`. On the relative exponent surface

`alpha+beta=1`, `gamma+delta=1`,

consider the open set

`U_eps = { 1/2+eps < alpha,gamma < 1/2+2eps }`,

so

`1/2-2eps < beta,delta < 1/2-eps`,

and also keep physical product constants bounded away from 0 and 1 so both `ab` and `cd` are macroscopic and `ab+cd=N` is feasible.

This is a genuinely balanced two-Mobius box: both possible Möbius moduli `a,c` are a little beyond square root, while their companion variables are a little below square root.

Why the whole box survives:

1. ABL `TypeII` only reaches a product factor `<=x^(1/4+eta)` and therefore misses these balanced `a,b` and `c,d` pairs.
2. ABL `thm1/lem8/lem9/cor10`, Pitt and Topacogullari have the wrong fixed shifted coefficient class.
3. Maynard can control **factorable slices** of this box (and Zhang-type balanced slices when the modulus has the required factorization), but a generic c- or a-box includes prime/unfactorable moduli. No Maynard theorem cited controls the whole box.
4. Wright has the right L1 architecture but fails the large fixed Goldbach shift condition.
5. BC/DFI are downstream reciprocal-phase estimates and no published pre-Cauchy reduction of this whole generic-modulus box was found.
6. Orienting by b or d puts a Möbius function on the quotient and loses the product-convolution theorem structure.

Thus `U_eps` is an explicit **relative-open surviving exponent region**. The prime/unfactorable-modulus slice inside it is a particularly clear witness that Maynard's factorization hypothesis cannot be silently ignored.

## 12. The d=1 obstruction

The boundary is exactly

`T_{d=1}(N)=S(N) sum_{ab+c=N} mu(a)mu(c)log b = S(N) C_mu(N)`.

It is not a small technical endpoint of the d>1 dispersion. It is the centered Möbius atom from Route085. None of the named published theorems supplies the required fixed-N estimate for it by itself.

Moreover Route085/G151 says it must remain coupled to the prime-side minor after the full major cancellation. Proving `C_mu` small separately is stronger than the currently justified target and is not assumed.

## 13. Weakest genuinely new theorem suggested by the audit

The missing input should not be phrased as a new Hecke/divisor shifted convolution. It should be a **generic-modulus balanced two-Mobius additive-product dispersion theorem before Cauchy**.

A minimal local version for the open survivor is:

> For every fixed small eps and every smooth W supported in `U_eps` with `ab` and `cd` both macroscopic, uniformly for even N,
> 
> `sum_{ab+cd=N, d>1} mu(a)mu(c) log b log d W(a,b,c,d) = M_W(N) + O_A(N log^{-A}N)`,
> 
> for arbitrary A, where `M_W(N)` is the principal/diagonal term produced by the dispersion and **is retained**, not declared zero. The theorem must include generic squarefree a,c, including moduli with no convenient x^(~1/10) factor, and the proof must preserve the two Möbius coefficients until the theorem-level cancellation rather than Cauchy them into norms.

For complete Route086 closure one still needs an endpoint-coupled form: after summing the surviving smooth boxes together with the exact `d=1` atom, the sum of their retained `M_W` terms must be identified with the restriction of the **single global** Route085/G151 major, and the remainder must be `o(N/log N)`.

Equivalently, if `H_N` denotes the union of the not-already-certified d>1 boxes plus `d=1`, the weakest operational new statement is

`sum_{(a,b,c,d) in H_N, ab+cd=N} mu(a)mu(c)log b G_N(d) - M_H(N) = o(N/log N)`,

where `M_H` is defined by the global major/diagonal decomposition, not by independent boxwise guesses.

This is materially weaker than asking for a new theorem on every factor box: Maynard already removes a nontrivial factorable-modulus region. But it is still a genuinely new theorem.

## 14. Final hostile verdict

**PARTIAL MATCH / GLOBAL FAIL.**

Route086 does buy something real: once the reflected prime quotient has become a dense logarithm, Maynard III directly controls a nontrivial, explicitly nonempty factorable-modulus d>1 region with arbitrary convolution coefficients and a summable error. That improvement over Route070 is genuine.

But no examined published theorem closes all smooth boxes, and no theorem handles the d=1 centered atom in the required coupled way. ABL's TypeII is only a near match because it lacks the required arbitrary/L1 modulus coefficient slot; Topacogullari/Pitt/ABL shifted theorems have fixed structured shifted coefficients; BC/DFI are downstream L2 reciprocal-phase tools; Wright's L1 theorem has a fatal fixed-shift-size restriction; Maynard needs convenient modulus factorization.

Therefore Route086 is **not a completed bridge to the literature**. Globally it still repackages the coupled Goldbach obstruction, while locally it exposes a genuine Maynard-controlled subregion and a sharper residual target: generic balanced/unfactorable two-Mobius boxes plus the d=1 centered endpoint, with global main recombination preserved.
