# Parent Route 064 — full centered kernel for a subpower hyperbola; variable-alpha is a reorganization, not a parity break

Date: 2026-08-29

Status: **proved full-centered reduction, independently hostile-audited twice by G119 and G120.** Both audits independently confirm the complete centered sign, the whole off-divisor mean kernel, the disappearance of Route063's apparent `log r`, and admissible-cutoff alpha-invariance. The pointwise asymptotic excludes a globally negligible `m=O(alpha^2)` range; primitive/nonprimitive physical differences are globally arbitrary-log negligible and must be included in exact cutoff bookkeeping. Goldbach remains open.

## 1. Setup

Take

\[
\alpha=\exp((\log\log N)^3)
\]

(or any cutoff for which the strengthened Route061 Lemma-1 estimates hold to arbitrary logarithmic order). Put

\[
x_m:=\left\lceil \frac m\alpha\right\rceil-1.
\]

The exact Route006 centered scalar may be switched in the complement variable `m=N-n` as

\[
\mathcal E_\triangle(N;\alpha)
=
\sum_{1<m<N}\Lambda(N-m)
\left[
P_\alpha(m)-\mu(m)J_N(m)
\right]
+\text{the standard prime-power/nonprimitive bookkeeping},
\tag{1.1}
\]

where

\[
P_\alpha(m)
:=
\mu(m)
\sum_{\substack{k\mid m\\k<m/\alpha}}
\mu(k)\log\frac{k}{m}
=W_{\rm high,\alpha}(m)
\tag{1.2}
\]

on squarefree support, and

\[
J_N(m)
:=
\sum_{\substack{k\le x_m\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m}.
\tag{1.3}
\]

The distinction from Route063 is crucial: (1.3) contains **all** mean moduli `k<=x_m`, not merely the divisors `k|m`.

## 2. Pointwise evaluation of the entire mean kernel

Define

\[
A_N(R):=
\sum_{\substack{k\le R\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)},
\]

and

\[
L_N(R):=
\sum_{\substack{k\le R\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{R}{k}.
\]

Then identically

\[
J_N(m)
=-L_N(x_m)+\log\frac{x_m}{m}\,A_N(x_m).
\tag{2.1}
\]

G106 verifies the strengthened Route061 estimates

\[
L_N(R)=\mathfrak S(N)+O_B((\log N)^{-B}),
\qquad
A_N(R)=O_B((\log N)^{-B})
\tag{2.2}
\]

uniformly whenever `sqrt(log R)/(loglog N) -> infinity`; in particular at every `R>=alpha`.

If

\[
m\ge 2\alpha^2,
\]

then `x_m>=alpha` for large `N`. G120 confirms that the exact pointwise replacement below should only be asserted in this G106-valid range (or whenever `x_m>=alpha`); the complementary `m=O(alpha^2)` range is globally `N^{o(1)}`. Moreover

\[
\left|\log\frac{x_m}{m}\right|
\le \log(2\alpha)
=O((\log\log N)^3).
\]

Choosing `B` larger than the requested final saving therefore gives the **pointwise** estimate

\[
\boxed{
J_N(m)
=-\mathfrak S(N)+O_A((\log N)^{-A})
}
\tag{2.3}
\]

uniformly for `2alpha^2<=m<N`.

The omitted range `m<2alpha^2=N^{o(1)}` contributes only `N^{o(1)}` times polylogarithmic weights and is negligible relative to `N/log^A N` for every fixed `A`. Inside that tiny range the exact formula remains `P^*_{N,alpha}(m)-mu(m)J_N(m)`; one must not claim the asymptotic `J_N(m)=-S(N)+small` pointwise there.

Hence the full centered scalar has the parent-ready form

\[
\boxed{
\mathcal E_\triangle(N;\alpha)
=
\sum_{m<N}\Lambda(N-m)
\left(
W_{\rm high,\alpha}(m)
+\mathfrak S(N)\mu(m)
\right)
+O_A\!\left(\frac{N}{(\log N)^A}\right),
}
\tag{2.4}
\]

with the usual convention that proper prime powers/nonprimitive pieces are carried by the already-audited bookkeeping. For the squarefree composite bulk, (2.4) is the exact relevant formula up to arbitrary logarithmic order.

## 3. Consequences for rough and unique-small-prime complements

For a squarefree composite `m`,

\[
W_{\rm high,\alpha}(m)=-W_{\rm low,\alpha}(m).
\tag{3.1}
\]

### 3.1 Alpha-rough composite

If

\[
P^-(m)>\alpha,
\]

then the only low divisor is 1, so

\[
W_{\rm low}=W_{\rm high}=0.
\]

Therefore its **full centered** coefficient is

\[
\boxed{
\mathfrak S(N)\mu(m)+O_A((\log N)^{-A}).
}
\tag{3.2}
\]

Thus Route059's exact physical annihilation does **not** annihilate the centered sector. It transports the obstruction entirely into a rough shifted Möbius-prime correlation.

### 3.2 Unique small prime

Let

\[
m=pr,
\qquad p\le\alpha<P^-(r),
\]

with `m` squarefree composite. The low divisors are `1,p`, hence

\[
W_{\rm low}(m)=\log p,
\qquad
W_{\rm high}(m)=-\log p.
\]

Since `mu(m)=-mu(r)`, (2.4) gives

\[
\boxed{
E_m
=-\log p-\mathfrak S(N)\mu(r)
+O_A((\log N)^{-A}).
}
\tag{3.3}
\]

There is **no unsuppressed `log r`** in the complete centered coefficient. The `log r` term of Route063 is a real intermediate term in the divisor-supported portion of the mean, but is canceled by the off-divisor mean contribution when (1.3) is restored.

## 4. Correct interpretation of Route063

Route063 remains useful as a diagnostic of how derivative mass migrates **inside the divisor-supported centered packet**. Its statement that the packet's derivative concentrates at `k=p` is correct for that restricted packet.

It must not be promoted to a formula for the full `E_triangle`. The full off-divisor mean adds exactly the pieces needed to replace the apparent `log r` survivor by the singular-series Möbius coefficient in (3.3).

Thus the true post-Route061 bottleneck is not

\[
\sum \mu(r)\Lambda(N-pr)\log r,
\]

but rather the more fundamental rough parity correlation

\[
\boxed{
\sum \mu(r)\Lambda(N-pr)
}
\tag{4.1}
\]

plus the explicit short boundary coefficient `log p`.

## 5. Approximate alpha-invariance

Let `alpha_1,alpha_2` be two admissible cutoffs for which:

1. the low-divisor term satisfies
   \[
   S_1(\alpha_i)=\mathfrak S(N)N+O_A(N/log^A N),
   \]
2. the triangular mean satisfies
   \[
   M_\triangle(\alpha_i)=-\mathfrak S(N)C_\mu(N)+O_A(N/log^A N).
   \]

The underlying squarefree weighted Goldbach sum is cutoff-independent. G120 points out that, for the coprime-modulus version of the centered scalar, the nonprimitive physical deletion is cutoff-dependent. Write explicitly

\[
\widetilde r(N)=S_1(\alpha_i)+M_\triangle(\alpha_i)+\mathcal E_\triangle(\alpha_i)+R_{\rm nc}(\alpha_i)+PP_{\rm fixed},
\]

where `PP_fixed` is the proper-prime-power squarefree-replacement error. For every admissible fixed-power or promoted subpower cutoff here,

\[
R_{\rm nc}(\alpha_i)=O_A(N/\log^A N).
\]

Subtracting the two decompositions, including `R_nc(alpha_1)-R_nc(alpha_2)`, gives

\[
\boxed{
\mathcal E_\triangle(N;\alpha_1)
-
\mathcal E_\triangle(N;\alpha_2)
=O_A(N/log^A N).
}
\tag{5.1}
\]

So lowering the hyperbola cannot, by itself, make the global centered parity obstruction smaller. It only reorganizes that obstruction into a different arithmetic packet.

This is an important strategic no-go correction: any progress from the subpower hyperbola must come from a theorem that is easier to apply to the reorganized rough/small-prime correlation, not from a change in the global required size.

## 6. Counterexample interpretation

For a sufficiently large Goldbach counterexample, Routes008/010 already force

\[
\mathcal E_\triangle(N;\alpha)
\le -(e^\gamma-o(1))\frac{N}{\log N}
\]

for any admissible cutoff, by (5.1).

At a subpower cutoff, the same negative mass must therefore be produced by the sum of:

- rough-composite parity coefficients `S(N)mu(m)`;
- small-prime boundary coefficients coming from `W_high,alpha(m)`;
- proper-prime-power/nonprimitive errors, already negligible.

Hence Route061 has not reduced the **amount** of parity cancellation required; it has removed the root-semiprime geometric disguise and exposed the underlying rough Möbius correlation more directly.

## 7. New theorem target

A genuinely useful next input would control, uniformly in the fixed Goldbach target `N`, a rough shifted Möbius-prime correlation such as

\[
\sum_{\substack{r<X\\P^-(r)>\alpha}}
\mu(r)\Lambda(N-pr)
\tag{7.1}
\]

for `p<=alpha=exp((loglog N)^3)`, preferably after averaging over `p`, together with the multiple-small-prime boundary packets. A theorem only for ordinary primes in AP, or only for a divisor-supported centered subpacket, does not suffice.

## 8. Classification

- G106 strengthened coefficient lemmas: **hostile-audited / promoted**.
- pointwise full mean-kernel formula (2.3): **independently hostile-audited by G119 and G120 in the G106-valid range; the tiny `m=O(alpha^2)` exception is absorbed globally**.
- full centered coefficient formula (2.4): **independently hostile-audited by G119 and G120; the plus sign `+S(N)mu(m)` is confirmed**.
- alpha-rough physical high vanishes: **exact proved lemma from Route059/G97/G98**.
- alpha-rough centered sector vanishes: **refuted; it becomes `S(N)mu(m)`**.
- unique-small-prime full centered coefficient contains `log r`: **refuted; complete coefficient is (3.3)**.
- Route063 divisor-supported derivative concentration: **diagnostic only, not full E_triangle**.
- admissible-cutoff alpha-invariance (5.1): **independently hostile-audited by G119 and G120 after explicit primitive/nonprimitive bookkeeping**.
- rough shifted Möbius-prime correlation controlled by current machinery: **open**.
- Goldbach conjecture: **open**.

## Bottom line

The subpower hyperbola is analytically legitimate, but it is not itself a parity-breaking device. Its main value is conceptual and structural: it turns the old root-semiprime endpoint into an almost pure rough Möbius parity correlation. Once the entire Route006 mean is restored, the apparent derivative-sized `log r` term disappears. Any actual proof advance must now exploit the arithmetic of that rough shifted Möbius-prime correlation or its small-prime average, rather than relying on the cutoff change alone.
