# G581 TRACE — direct H4 centered ratio-Mellin good-branch attack

Date: 2026-08-31
Durable child: `goldbach-g581-260831`
Logical session: `s_bd4770ce7adabff55ea7018f`

## 0. Scope and status discipline

Task: combine G567's centered ratio-Mellin projector with G568's Guo/KMT good-branch primitive reflected face, retain the fixed adversarial Goldbach target, and either obtain a genuine H4 component deletion or isolate the exact remaining centered `tau`-uniform theorem.

No target average is introduced below. Physical `mu(u)` and `mu(n)` signs are retained until an operation that explicitly uses them. The possible bad-branch exceptional real-character main is never principal-centered away.

Final classification preview:

- **proved_lemma / structural positive:** there is an exact all-`tau`, physical-cell primitive-collapse identity, stronger than the completed `tau=0` reduction in G568;
- **proved_lemma / exact component deletion:** whole physical rows vanish identically when `g=(Bu,C)` is nonsquarefree, and individual `n` rows vanish identically when the reduced reflected variable shares a prime with `g`;
- **proved_lemma:** ordinary G567 centering does not commute coefficientwise with the `g`-collapse; the commutator is explicit;
- **literature-dependent partial analytic deletion:** root-minus-logs small-modulus Type-I Möbius progression pieces can be killed before Cauchy by the Siebert--Wolke/Murty--Vatwani maximal Möbius-BV theorem;
- **open:** the surviving balanced centered fixed-target correlation, uniformly in the material ratio-Mellin parameter;
- Goldbach remains OPEN.

## 1. Inputs and primary-source audit

Project reductions read:

- `outputs/G552/RESULT.md`, SHA-256 `405ea4596ce9363829ee95174c141d8b79cbe2bca9d0fd152a8154d0553a5194`;
- `outputs/G567/RESULT.md`, SHA-256 `bc59b4a21412000c7696251a7da7852369ef588a53c647623d5ac639f806bf66`;
- `outputs/G568/RESULT.md`, SHA-256 `f789be7bb4de02e5c17b65a472ced65550a43176a64a5507137bf12aef48cb90`.

Primary sources independently inspected:

1. **Guo 2026 v3**, *Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*, arXiv:2608.23500v3, cached source under `outputs/G520/sources/guo_src/`. In particular Sections 8--9 were read directly. Section 9 gives the single global possible exceptional conductor and the exact exceptional-shift condition `q0/(q0,h)<=Omega`; the progression-Fourier theorem still averages starting points/translations and is not a fixed reflected Möbius--prime theorem.
2. **Klurman--Mangerel--Teräväinen**, *Multiplicative functions in short arithmetic progressions*, arXiv:1909.12280 / Proc. LMS 127 (2023), cached primary TeX `outputs/G238/sources/kmt/mainthms.tex`, SHA-256 `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`. The Möbius specialization isolates one possible real exceptional conductor; the theorem class is AP/short-interval variance for a multiplicative function.
3. **Assing--Blomer--Li**, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915, primary TeX `literature/assing_blomer_li_2005.13915.tex`, SHA-256 `5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`. Theorem `thm-a`, Theorem `hooley`, Theorem `thm-dr`, and Proposition `TypeII` were inspected directly.
4. **Lichtman**, *Averages of the Möbius function on shifted primes*, primary TeX `outputs/G112/sources/lichtman/Lichtman_Mobius_shifted_QJM3.tex`, SHA-256 `034e3f3a69d4a0f9c15f8746c13992c9aa55ab5ea379680ed892573e778cb526`. The paper explicitly states fixed-shift Möbius-on-primes cancellation as conjectural and proves an average over shifts.
5. **Mangerel**, *On a Goldbach-type problem for the Liouville function*, primary TeX `outputs/G520/sources/mangerel_src/LGConjV5.tex`, SHA-256 `08663fe3ad83b624608c6dd49485baa17db67356114e3024ea5e9d9f242a5ef5`. The main theorem is only strict non-extremality of the fixed reflection; the introduction explicitly records `o(N)` as conjectural.
6. **Murty--Vatwani**, *A remark on a conjecture of Chowla*, primary PDF `literature/murty_vatwani_chowla.pdf`, SHA-256 `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`. Proposition 3 on printed p.115 quotes Siebert--Wolke Corollary 1: for every `A` there is `B` such that
   `sum_{q<=x^(1/2)/log^B x} max_a max_{y<=x}|sum_{n<=y,n=a(q)} mu(n)| <<_A x log^{-A}x`.
7. **Lee--Leong**, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141v4, primary PDF `outputs/G357/sources/lee_leong_2208.06141v4.pdf`, SHA-256 `5c4a5e5286ee01333824808c9829c535042c0ee3e01eb8ea663027ad3285c4e6`. Theorem 1.1 and Corollary 3.2 were independently reread; these are the external one-dimensional inputs behind G567's proved ordinary-principal-density deletion.

No withdrawn/corrected theorem is used positively.

## 2. Starting point: G567 + G568

For real `tau`, G552/G567 define

`P_q^tau(m) = sum_{kE=m,(k,q)=1} mu(E) log(k) (k/E)^(i tau)`.

G567 proved the exact coprime Dirichlet series and exposed the ordinary principal density

`Pi_{q,tau}(x) = phi(q)/q * p_tau(x)`,

where

`p_tau(x)=x^(i tau)(a_tau log x+b_tau)`,

`a_tau=1/zeta(1+2 i tau)` and `b_tau=(1/zeta)'(1+2 i tau)`, with the continuous convention `p_0(x)=1`.

It then proved, on the inherited macroscopic H4 tensor and uniformly for material `|tau|<=log^D N`, that the complete ordinary principal-density contribution is `O_A(XY log^{-A}N)`.

G568 treated only the completed `tau=0` face and showed that its divisor corrections reduce, modulo fixed-power-negligible material, to the primitive reflected sum. G581 now reopens the *factor definition* of `P_q^tau`, which gives a stronger exact statement.

## 3. New exact all-tau primitive collapse

Fix one physical `u,n`. Put

`q=Bu`, `g=(q,C)`, `q=g a`, `C=g c`, and

`m=C-qn=gM`, where `M=c-a n`.

Since `(a,c)=1`, one has the exact invariant

`(a,M)=(a,c-a n)=1`.

### Lemma G581.A — exact all-tau collapse

For every real `tau`,

`P_q^tau(gM)`

is identically zero unless

- `g` is squarefree, and
- `(M,g)=1`.

On the surviving support,

`P_q^tau(gM) = mu(g) g^(-i tau) P_1^tau(M)`.

Equivalently,

`P_q^tau(C-Bun)`

`= 1_{mu^2(g)=1} 1_{(c-an,g)=1} mu(g) g^(-i tau) P_1^tau(c-an)`.

### Direct proof

Take a nonzero factor term `kE=gM`. Since `mu(E)!=0`, `E` is squarefree. Because `(k,q)=1`, in particular `(k,g)=1`. Every prime factor of `g` must therefore be supplied by `E`.

If `p^2|g`, squarefreeness lets `E` contain at most one copy of `p`, forcing a remaining copy into `k`, contradiction. Hence nonsquarefree `g` gives no factorization at all.

Assume now `g` squarefree. Every `p|g` occurs in `E`, so write `E=gE'`. If also `p|M` for some `p|g`, then `gM` contains at least two copies of `p`; one lies in squarefree `E`, so another must lie in `k`, again contradicting `(k,g)=1`. Hence `(M,g)=1` is necessary.

Conversely, when `g` is squarefree and `(M,g)=1`, the map

`(k,E') with kE'=M  <->  (k,E=gE') with kE=gM`

is bijective on nonzero Möbius support. Because `(M,a)=1` and `(M,g)=1`, `(k,q)=1` is automatic. Moreover

`mu(gE')=mu(g)mu(E')`

and

`(k/(gE'))^(i tau)=g^(-i tau)(k/E')^(i tau)`.

Summing proves the identity.

This proof is coefficientwise and does not use cancellation.

### Physical dyadic/localized version

The same argument works *before factor-cell reassembly*. For arbitrary localizers `W_K,W_Q`,

`sum_{kE=gM,(k,q)=1} mu(E)log k (k/E)^(i tau) W_K(k)W_Q(E)`

equals zero on the two forbidden supports, and otherwise equals

`mu(g)g^(-i tau) sum_{kE'=M} mu(E')log k (k/E')^(i tau) W_K(k)W_Q(gE')`.

Therefore the vanishing is an exact **physical H4 component deletion**, not cancellation borrowed from other `(K,Q)` cells.

### Stronger tau=0 consequence

At `tau=0`, `P_1^0(M)=Lambda(M)`. Thus

`P_q^0(gM) = 1_{g squarefree,(M,g)=1} mu(g) Lambda(M)`.

So the nonprimitive correction terms in the G568 completed divisor expansion do not merely have sparse aggregate support: after all exact correction terms and the endpoint atom are combined, they cancel to this single primitive formula. G568's fixed-power-negligible reduction is correct but not sharp.

## 4. Finite exact diagnostic

A transient checker tested Lemma G581.A for

- `1<=q<=44`,
- `1<=C<=69`,
- `1<=n<=49` whenever `C-qn>0`,
- `tau in {0,0.17,1,-0.73}`.

It directly enumerated divisors and Möbius values and compared both sides.

Result:

`35136 checks, 0 failures, maximum floating discrepancy 1.33e-15`.

This is only a diagnostic; the proof above is exact and independent of finite computation.

## 5. Centering before/after the g-collapse does not naively commute

G567 centers at the original physical coprimality modulus:

`R_q^tau(x)=P_q^tau(x)-Pi_{q,tau}(x)`.

Let

`I_g(M)=1_{g squarefree,(M,g)=1}`.

Applying Lemma G581.A gives the exact identity

`R_{ga}^tau(gM)`

`= I_g(M) mu(g) g^(-i tau) P_1^tau(M) - phi(ga)/(ga) p_tau(gM)`.

If one instead first collapses and then replaces `P_1^tau` by the q=1 centered coefficient

`R_1^tau(M)=P_1^tau(M)-p_tau(M)`,

one obtains an explicit commutator:

`R_{ga}^tau(gM)`

`= I_g(M) mu(g)g^(-i tau) R_1^tau(M) + C_{g,a,tau}(M)`,

where

`C_{g,a,tau}(M)`

`= I_g(M)mu(g)g^(-i tau)p_tau(M) - phi(ga)/(ga)p_tau(gM)`.

This is generally nonzero. Already at `tau=0`, `g=1`, it becomes

`1-phi(a)/a`.

Hence:

**centering and primitive collapse do not commute coefficientwise.**

The safe order is the G567 order: center at the original `q=Bu`, use G567's proved outer-`mu(n)` estimate to remove the *complete q-level ordinary density*, and only then apply Lemma G581.A to the surviving `P_q^tau` piece. No pointwise assertion about the commutator is needed.

A future proof may equivalently retain the transported physical center

`Rtilde_{g,a,tau}(M)`

`:= I_g(M)mu(g)g^(-i tau)P_1^tau(M) - phi(ga)/(ga)p_tau(gM)`.

That is the exact centered coefficient after primitive collapse.

## 6. Good and bad arithmetic branches

Let `q0` denote Guo/KMT's possible unique primitive real exceptional conductor and put

`rho_C=q0/(q0,C)`.

### Good branch

Assume `rho_C>Omega`. Since `g|C`,

`(q0,C/g) <= (q0,C)` in the divisibility sense, hence

`q0/(q0,C/g) >= q0/(q0,C)>Omega`.

Thus every surviving primitive target `c=C/g` remains outside Guo's exceptional set. In the exact Guo/KMT progression calls, no exceptional character main survives.

This is only an exceptional-main cleanup. It is **not** a global zero-free hypothesis for every auxiliary modulus that a new Vaughan/dispersion proof may create.

### Bad branch

When `rho_C<=Omega`, the heavy target can be exceptional. G567's character transform

`-A'_{q,chi}(s-i tau)/L(s+i tau,chi)`

has the possible exceptional-real-zero pole explicitly. G552 also showed that on an aligned quadratic branch the exceptional phase can be constant along the inner affine fiber. Therefore any future all-branch theorem must keep

`M_exc^tau(C)`

explicit. G581 makes no claim that the outer Möbius signs cancel it.

## 7. The sharp good-branch tau-uniform theorem after G581

On the good branch, the exact centered physical target can be written as

`sum_{u~X} mu(u) sum_{n~Y} mu(n) Rtilde_{g,a,tau}(c-a n) W_tau(u,n)`

with

`g=(Bu,C)`, `a=Bu/g`, `c=C/g`, `(a,c)=1`,

uniformly for `|tau|<=log^D N`.

Equivalently, using G567's already-proved arbitrary-log deletion of the complete q-level density, it is sufficient to prove

`sum_{u~X} mu(u) mu(g) g^(-i tau)`

` * sum_{n~Y} mu(n) 1_{g squarefree,(c-a n,g)=1} P_1^tau(c-a n) W_tau(u,n)`

`<<_{A,D} XY log^{-A}N`.

The word “equivalently” here is **global up to G567's proved q-density error**, not a coefficientwise recentering of `P_1^tau`.

At `tau=0`, this contains the exact fixed-target primitive core

`sum mu(u)mu(g) sum mu(n) 1_{(c-a n,g)=1} Lambda(c-a n) W`.

On the clean `g=1` face this is simply

`sum_n mu(n) Lambda(c-a n)W`,

with fixed adversarial `c` and `(a,c)=1`. Thus the old reflected Möbius--prime obstruction survives literally inside the required uniform theorem.

For nonzero `tau`, G567's exact factorization

`P_1^tau = Lambda_tau * h_tau`

turns the equation into fixed-determinant forms

`b ell + a n = c`

with divisor-bounded but nonsparse `h_tau(b)`. Varying `b` changes a slope/factor, not the fixed determinant `c`; and `tau=0` remains in the uniform range anyway.

## 8. Vaughan/Heath--Brown before Cauchy: what can actually be deleted

The task asked to open the prime/projector structure before a positive norm spends `mu(n)`. This does yield a genuine partial arbitrary-log deletion.

Murty--Vatwani Proposition 3 gives, for every `A`, some `B`,

`sum_{d<=Y^(1/2)/log^B Y} max_r max_{z<=Y} |sum_{n<=z,n=r(d)} mu(n)| <<_A Y log^{-A}Y`.

Consequently, by partial summation:

### Lemma G581.B — small-modulus Möbius Type-I deletion

Fix `(a,c)=1`. Suppose `D<=Y^(1/2)/log^B Y`, `|alpha_d|<=log^C N`, and each smooth `W_d` has sup norm and normalized total variation at most `log^C N`. Then for `B=B(A,C)` large enough,

`sum_{d<=D} alpha_d sum_{n~Y, d|(c-a n)} mu(n) W_d(n) <<_A Y log^{-A}N`.

Indeed `d|(c-an)` forces `(a,d)=1`, so it selects the single residue `n=c a^{-1} (mod d)`, and the maximal-endpoint Möbius-BV estimate sums exactly the needed moduli. The polylog coefficient and variation losses are absorbed by increasing the source exponent.

This lemma applies, for example, to bounded/polylog-coefficient small-divisor Type-I subpieces exposed by opening `Lambda(c-an)` before Cauchy. The unit-modulus factor `(c-an)^{i tau}` is also harmless on the material range because its normalized derivatives cost only powers of `log N`.

**Guardrail:** this does not license every divisor-bounded Vaughan/HB coefficient at once, and it does not control the balanced Type-II sector. G581 does not promote a whole Vaughan decomposition from Lemma G581.B.

## 9. Why the balanced core still has no current attachment

### ABL

ABL Theorem `thm-a` estimates `Lambda(n) tau(sigma n+f)` and Theorem `hooley` replaces `tau` only by a convolution of two fixed primitive characters of polylogarithmic conductor. Neither coefficient is the outer `mu(n)` in a fixed reflection.

ABL Proposition `TypeII` does allow arbitrary divisor-bounded Type-II coefficients, but inside an **averaged prime-AP discrepancy** `u_R(...;q)` and only after the dispersion/Cauchy architecture has produced that theorem-facing form. It is not a pre-Cauchy signed estimate for `mu(n)Lambda(c-an)`. Theorem `thm-dr` similarly accepts arbitrary coefficients only inside its precise transformed reciprocal/Kloosterman phase.

Therefore ABL cannot be inserted after the diagonal has already spent the H4 Möbius sign and then be credited with recovering it.

### Lichtman

Lichtman's primary theorem averages the additive shift `h`. The H4 family keeps the adversarial determinant `c` fixed; varying `u` changes the slope `a=Bu/g`. This is not the shift average in Lichtman's theorem. Moreover the H4 range allows `X=N^{o(1)}` and does not guarantee any long independent slope family.

### Guo/KMT

KMT/Guo clean the exceptional character from their short-AP/progression-Fourier variance on the good branch. Their averaging variable is a progression start/translation or AP residue family, not a theorem for the product `mu(n) P_1^tau(c-an)` at one fixed `c`. Absence of the special real-character main does not imply cancellation of the balanced additive correlation.

### Slope averaging over u

A uniform H4 theorem cannot depend on a long slope average: the admissible structural class contains very short/subpower `u` families, and the clean fixed-slope model is already open. Grouping `un` into one variable also creates a localized `mu*mu` coefficient and does not change the fixed determinant; it merely moves the missing localization/correlation theorem.

### Positive dispersion

Squaring a balanced surviving block produces a natural self-diagonal. If the first Cauchy is treated positively, the physical `mu(n)` sign is gone and the diagonal is already at the natural scale. Current Kloosterman estimates can control transformed off-diagonal pieces but do not supply an arbitrary-log saving below that already-paid diagonal for this fixed determinant.

### Two-Möbius pretentious/character technology

KMT-type pretentious estimates and current Chowla technology control multiplicative functions in AP/short intervals or correlations after translation averaging. They do not provide a pointwise fixed-reflection theorem for the `tau=0` subcase. Mangerel's primary reflected-Liouville theorem only gives strict non-extremality `<N-1`, explicitly far weaker than `o(N)`, and has no prime/projector localization.

## 10. Final mathematical status

New exact positive information:

1. `g=(Bu,C)` nonsquarefree => the entire physical ratio-Mellin H4 factor row is **identically zero**.
2. `g` squarefree but `(C/g-(Bu/g)n,g)>1` => that physical `n` row is **identically zero**.
3. Every survivor is exactly transported to a q=1 ratio projector at the primitive reflected target, with multiplier `mu(g)g^{-i tau}` and with the physical E-localizer rescaled by `g`.
4. Ordinary centering before/after this reduction has an exact, nonzero commutator; the correct theorem uses the transported q-center or removes the complete q-density globally via G567.
5. Root-minus-logs small-modulus Möbius Type-I pieces can be arbitrarily-log deleted before Cauchy, but the balanced sector remains.

The sharp remaining good-branch theorem is the `tau`-uniform fixed-target primitive correlation displayed in Section 7. It already contains the fixed reflected Möbius--prime problem at `tau=0`, so no audited current source closes it.

Bad-branch exceptional mains remain explicit.

Goldbach remains OPEN.
