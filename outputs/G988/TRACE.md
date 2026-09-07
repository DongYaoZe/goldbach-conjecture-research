# G988 TRACE

Date: 2026-09-01 (+08:00)
Child: `goldbach-g988-260901`
Logical session: `s_d52a009e98e3f70f9d0142b5`

## 1. Task and protocol

Read:

```text
b5243764ad41ea7e8dcf6d4d99d2a67b37329e16fa07297cbb49884f2545d1f4  tasks/G988.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
```

Objective: after G926 additive reciprocity, attack the long Möbius reciprocal sum directly at the actual modulus `u=s p1 p2`, seeking one fixed negative logarithm without prime-modulus reduction.  Preserve fixed adversarial `N`, exact physical one-count, sign chronology and masks; if no whole theorem attaches, return the sharpest obstruction and minimal successor theorem.

No STRICT BLIND fence was present.  No Lean/lake and no push were used.  Writes were confined to `outputs/G988`.

## 2. Durable session setup

Started/resumed logical session:

` s_d52a009e98e3f70f9d0142b5 `

and bound LWS child:

`goldbach-g988-260901`.

Goal plan `ab0c08ce66784096b591dcf0908c5f8d` was created with four stages: project packet, source audit, theorem matching/obstruction, write/validate/complete.

## 3. Frozen project inputs

Read frozen/hash-valid positive inputs:

```text
38a68e2fd3161a88b6a3f11a679bcd53ec6da307a6470744bd7badddf8fc397f  outputs/G926/RESULT.md
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  outputs/G868/RESULT.md
b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876  outputs/G872/RESULT.md
a25ffc0d1a14c0b7fc6f1fde9b1b1ad6478fdcded7b4d0eae7f0790112fa2775  outputs/G825/RESULT.md
b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45  outputs/G794/RESULT.md
9cbec6c9b849400b344666cbee62516d2bc7d70f36d5f816c28bc869e61a8a8e  outputs/G491/RESULT.md
5cf953e51d31926570b17b32aecc861bd22e8548f89b6667c71885613e301392  outputs/G462/RESULT.md
3ff988ffa98bf1aad33df3ae9681fd67f508c527c6bfdc4e32dcaac5d4b3461e  outputs/G742/RESULT.md
```

Key inherited facts:

- G926 top `v=1` shell retains `mu(r)` and after additive reciprocity becomes a length `Q/s` reciprocal sum modulo `u=s p1 p2`.
- G868 clean levelwise Parseval bound is `P sqrt(Hr)/log P`; restoring levels positively plus the physical Route125 macroscopic log lands exactly at `Q^2`.
- G872 proves level-direct-sum positivity is sign-blind: `mu(r)` is a unitary gauge after that stage.
- G825/G794 provide the exact top divisor phase and legal tensor-separated pre-Poisson cell.
- G491/G742 preserve the primitive numerator/lift masks and cell chronology.
- G462 already audited numerator-coprimality exceptions `p_i|N` and showed them fixed-power small.

## 4. Primary source discovery: the earlier diagnosis was too strong for a logarithmic target

G926 correctly observed that Fouvry--Kowalski--Michel is prime-modulus and that Bourgain--Garaev general-modulus multilinear technology requires nontrivial factor-entropy hypotheses.

For G988, however, the requested strength is only one fixed negative logarithm.  Re-reading M. A. Korolev, *Kloosterman sums with multiplicative coefficients* (Izv. Math. 82 (2018), 647--661; arXiv:1610.09171) revealed a directly relevant arbitrary-modulus theorem that earlier power-saving audits had not used at this strength.

Primary TeX was copied into the child scope:

```text
7fec569881822e0efc731e2875301e2553e3bf1d7e426c04beb841d78f17a9e5  outputs/G988/sources/korolev_1610.09171.tex
```

The source defines

`S_q(x;f)=sum'_{n<=x} f(n) e_q(a n* + b n)`

with `(a,q)=1`, and Theorem 1 states for arbitrary sufficiently large integer `q`, fixed `0<epsilon<1/2`, multiplicative `|f|<=1`, and `q^(1/2+epsilon) << x <= q`:

`|S_q(x;f)| <= 562 x loglog(q)/(epsilon log(q))`.

This is not prime-modulus-only.  Korolev Theorem 5 is prime-only but gives a fixed power for `f=mu`; that was the theorem relevant to G462's stronger fixed-power objective.  G988 instead uses Theorem 1.

## 5. Current/correction status audit

On 2026-09-01, current web records were checked:

- MathNet/Izvestiya live article record: `https://www.mathnet.ru/php/archive.phtml?jrnid=im&option_lang=eng&paperid=8633&wshow=paper`;
- arXiv record: `https://arxiv.org/abs/1610.09171`.

The MathNet record still lists the published 2018 article and English version, with received date 24 Nov 2016 and revised manuscript date 20 Mar 2017.  A targeted search found no correction or withdrawal record.  G988 uses the published theorem positively.

## 6. Exact reciprocity specialization

At the top divisor `d=r`, G825 has

`C_r = N inverse(s) (mod r)`, hence the phase is exactly

`e_r(N h inverse(s p1 p2))`.

With

`u=s p1 p2`, `(r,u)=1`,

additive reciprocity gives

`e_r(Nh inverse(u)) = e(Nh/(ru)) e_u(-Nh inverse(r))`.

The Archimedean factor is retained inside the smooth `r` weight.  On the physical box

`N~Q^2`, `h~H`, `r~Q/s`, `u~sP^2=sQH`,

so

`Nh/(ru) ~ Q^2 H / ((Q/s)(sQH)) ~ 1`.

Therefore the scaled derivatives of that factor are bounded on a fixed dyadic cell and Abel summation is harmless.

## 7. Literal Korolev hypothesis matching

Set

`q=u=s p1 p2 ~ s Q^(2 beta)`,
`x=X=Q/s`,
`f=mu`,
`b=0`,
`a=-Nh`.

Choose the fixed value `epsilon=1/4`.

Then

`X/u^(3/4) ~ Q^(1-3 beta/2) s^(-7/4)`.

Endpoint exponents:

- beta=4/7: `1-3 beta/2 = 1/7`;
- beta=7/12: `1-3 beta/2 = 1/8`.

Since `s<=L^B`, the worst ratio is still `Q^(1/8-o(1))`; therefore the lower-length hypothesis is uniformly satisfied.

Also

`u/X ~ s^2 Q^(2 beta-1) >= Q^(1/7-o(1))`,

so `2X<u` for large `N`; the initial-interval theorem may be differenced to a dyadic interval.

Korolev requires `(a,u)=1`.  The primitive numerator/lift cell gives `(Nh,s)=1`; `p_i~P>H` implies `p_i` cannot divide `h`.  The only generic exceptions are `p_i|N`; frozen G462 proves those are fixed-power small after one physical prime is frozen.  Hence the hard generic packet has `(Nh,u)=1`.

The primed Korolev sum already imposes `(r,u)=1`, and `mu(r)` itself kills nonsquarefree `r`.

## 8. New positive scalar theorem

For a fixed normalized legal tensor cell and fixed generic `s,h,p1,p2`, standard dyadic differencing and partial summation give

`sum_{r~Q/s,(r,u)=1} mu(r) V(r) e_u(-Nh inverse(r))
 << (Q/s) loglog(u)/log(u)`.

Because `log u ~ log Q ~ log N`, for every fixed `delta<1` this is

`<<_delta (Q/s) (log N)^(-delta)`.

This is a real positive theorem-level component.  It refutes the statement that the composite/semiprime modulus itself blocks a fixed negative logarithm in the scalar reciprocal problem.

It also shows that G926's high-omega factor-entropy decomposition is unnecessary for **scalar logarithmic** cancellation.  That decomposition may remain relevant for fixed-power goals or other theorem architectures.

## 9. Global restoration calculation: scalar Korolev improves the wrong norm

The scalar theorem freezes `h,p1,p2`.  Restoring them by absolute values on a normalized prime-indicator cell gives

`sum_h |a_h| << H`,
`sum_{p_i} |b_i(p_i)| << P/log P`.

The physical pre-Poisson normalization is `H^-1`, and the lift sum satisfies

`sum_s 1/(s phi(s)) < infinity`.

Thus before the Route125 macroscopic `L` weight:

`B_scalar << Q P^2 loglog(Q) / ((log P)^2 log Q)
          ~ Q^2 H loglog(Q)/L^3`.

Restoring the physical macroscopic `L` gives

`B_scalar << Q^2 H loglog(Q)/L^2`.

The ratio to the clean G868 critical scale `Q^2` is

`H loglog(Q)/L^2`.

Across M2,

`H=Q^(2 beta-1)` ranges from `Q^(1/7)` to `Q^(1/6)`.

Therefore the scalar theorem remains polynomially supercritical after physical restoration.  Even gifting away the macroscopic `L` leaves `H loglog/L^3`, still polynomially divergent.

This is the decisive no-go for using Korolev as a pointwise black box.

## 10. Proof-order obstruction with G868/G872

Could one first use G868 to recover `H` and then add Korolev's `r`-saving? No.

G868's gain occurs after one-sided Cauchy and complete Parseval at each level.  G872 proves that once the level family is placed in a positive direct sum, multiplication by `mu(r)` is unitary; the sign has no further effect.  It is illegal to claim scalar Möbius cancellation after that positive step.

Could one first use Korolev and then claim the G868 `H` recovery? Also no.  Korolev requires a fixed modulus `u=s p1 p2`, so it scalarizes the very `h,p1,p2` variables whose joint collision/Parseval geometry recovers `H`.

Hence exact dichotomy:

- Korolev first: obtains `L^(-1+o(1))` in `r`, loses the joint `H` recovery;
- Parseval first: recovers `H`, spends the cross-`r` sign.

## 11. Minimal successor theorem

For fixed `s`, put `X=Q/s`.  Summing the G868 per-level clean bound over `X` levels gives the baseline

`X * P sqrt(HX)/log P`.

Restoring `H^-1`, the lift weight and physical macroscopic `L` yields exactly `Q^2` because

`P/sqrt(H)=sqrt(Q)` and `sum_s s^(-3/2)/phi(s)<infinity`.

Therefore the genuinely minimal successor is a **logarithmic improvement of this joint baseline before positivity**, for example

`| sum_{r~X} mu(r) sum_{h,p1,p2} W e_{s p1 p2}(-Nh inverse(r)) |
 << L^(-delta-C_rest) X P sqrt(HX)/log P`,

uniformly in the exact legal masks/descendants, or a direct nonseparable physical-weight theorem with a surviving `L^-delta` that does not separately pay the tensor nuclear norm.

Interpretations:

1. Hilbert/vector-valued Korolev theorem;
2. semiprime-modulus-averaged Möbius reciprocal theorem at the G868 Parseval norm;
3. pre-positivity cross-level covariance theorem for the literal physical packet.

No theorem audited in G988 supplies this.

## 12. Sign/mask chronology

- fixed adversarial `N` only; no target average;
- `mu(r)` is used only before positivity;
- `(r,u)=1` retained and theorem-native;
- `(h,s)=1` retained;
- numerator generic coprimality checked, with `p_i|N` exceptions assigned to frozen G462 power-small layer;
- both physical primes counted once;
- `h` counted once;
- additive reciprocity exact, Archimedean factor retained;
- Route125/kappa/lift/descendant coefficients treated as legal external cell data;
- no post-Poisson descendant family multiplied on top of the pre-Poisson packet;
- no arbitrary nonsmooth extra `r` coefficient is silently included in the positive Korolev lemma.

## 13. Diagnostics

Created and ran `outputs/G988/checker.py`:

```text
Korolev eps=1/4 length margin Q^ 1/8 at hostile beta=7/12
M2 H exponent range Q^[ 1/7 , 1/6 ]
Direct scalar restoration ratio to critical Q^2 after physical L is H*loglog(Q)/L^2, hence polynomially divergent.
G988 CHECK PASS
```

Diagnostics verify exponent bookkeeping only.

## 14. Final classification before freeze

New positive component:

- arbitrary-composite scalar Möbius reciprocal sum on the M2 top cell gains `loglog/log` by Korolev Theorem 1, uniformly with fixed `epsilon=1/4`.

New correction:

- the physical semiprime/composite modulus is not the scalar logarithmic obstruction;
- high-omega factor entropy is unnecessary for that scalar log target.

Sharp remaining obstruction:

- scalar Korolev and joint G868 Parseval require incompatible theorem order; pointwise Korolev leaves the polynomial `H`, while Parseval positivity erases `mu(r)`.

Minimal successor:

- Parseval-compatible/vector-valued semiprime-modulus Korolev theorem with a fixed negative logarithm on the full physical packet.

No M2 deletion is proved.  Binary Goldbach remains OPEN.

## 15. Completion protocol

Final `RESULT.md` SHA-256:

`71ee1613382e21f6ed8d342ea3d8e34402b3bea0b084286adc79a6fbed18c537`

`RESULT.sha256` was written with that hash and `RESULT.md` was set read-only.  Pre-freeze/final checks recorded:

- `outputs/G988/checker.py` -> `G988 CHECK PASS`;
- UTF-8/mojibake/notation scan passed;
- trailing-whitespace scan passed after cleanup;
- `git diff --check -- outputs/G988` returned no whitespace errors;
- `git status --short -- outputs/G988` showed only the new `outputs/G988/` scope;
- Local Shell secret scan over `outputs/G988/**` returned zero findings.

LWS durable completion succeeded:

```text
child_task_id: goldbach-g988-260901
durable_task_status: completed
completion_ref: sha256:71ee1613382e21f6ed8d342ea3d8e34402b3bea0b084286adc79a6fbed18c537
generation: 0
protocol_revision: 1
legacy_task_state: COMPLETED
```

A post-completion hash/sidecar check and secret scan are run after this TRACE update.  `RESULT.md` remains frozen and is not modified.
