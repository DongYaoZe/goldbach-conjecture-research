# Parent Route 059 — fixed-power variable hyperbola and rough-composite annihilation

Date: 2026-08-29

Status: **candidate structural reduction pending hostile audit.** This route does not prove Goldbach. It changes the Route006 hyperbola from the square-root/polylog choice to a fixed lower power and isolates exactly what does and does not improve.

## 1. Fixed-power cutoff

Fix

\[
0<\eta<\frac12,
\qquad
\alpha=N^\eta,
\qquad
K=\frac{N-1}{\alpha}=N^{1-\eta+o(1)}.
\]

The intended concrete stress value is `eta=1/100`, but the algebra below is for every fixed `eta` in `(0,1/2)`.

The reason for keeping `eta` fixed and positive is analytic, not algebraic. The Huang–Li zero-free-region coefficient lemmas used to complete truncated divisor Euler products have arbitrary logarithmic saving when `log alpha asymp log N`. At a merely polylogarithmic `alpha`, that completion is not presently justified to the `N/log N` precision needed by Route008. Thus this route does **not** claim that `alpha=(log N)^C` is currently safe.

## 2. Low divisor side remains in classical BV

The Route006 low side is

\[
S_1(\alpha)=
\sum_{n<N}\Lambda(n)\mu^2(N-n)
\sum_{\substack{d\mid N-n\\d\le\alpha}}\mu(d)\log(1/d).
\]

After `mu^2=sum_{b^2|m}mu(b)` and the standard truncation

\[
B=(\log N)^{A+O(1)},
\]

the prime progression moduli are

\[
q=[b^2,d]\le \alpha B^2=N^\eta(\log N)^{O_A(1)}.
\]

For every fixed `eta<1/2`, these lie strictly inside the classical Bombieri–Vinogradov range with a fixed power margin. Repeating the Huang–Li low-divisor proof should therefore give, for every fixed `A`,

\[
\boxed{
S_1(N^\eta)=\mathfrak S(N)N+O_{A,\eta}(N/\log^A N).
}
\tag{2.1}
\]

The error completion uses the same fixed-power zero-free-region coefficient estimates as Huang–Li. Equation (2.1) is marked **candidate pending a dedicated source-level hostile audit**, although its BV modulus geometry is strictly easier than Route006's square-root/polylog choice.

## 3. Exact triangular form is unchanged

For `m=N-n` and squarefree support, complementary divisors give exactly

\[
S_2(\alpha)=
\sum_{k<K}\mu(k)
\sum_{\substack{n<N-\alpha k\\n\equiv N\pmod k}}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}.
\tag{3.1}
\]

Define the same centered triangular scalar as Route006,

\[
\mathcal E_\triangle(N;\alpha)
=\sum_{\substack{k<K\\(k,N)=1}}\mu(k)D_k(N;\alpha).
\]

No rectangularization is used.

## 4. The triangular mean still evaluates to `-S(N) C_mu(N)`

After swapping the mean term, let

\[
x_m=\left\lceil\frac m\alpha\right\rceil-1.
\]

Choose any fixed

\[
0<\delta<1-\eta,
\]
for example `delta=(1-eta)/2`.

If `x_m>=N^delta`, Huang–Li Lemma 1 applies uniformly because `log N <<_eta log x_m`, giving

\[
J_N(m)=-\mathfrak S(N)+O_\eta(\log N\,e^{-c_\eta\sqrt{\log N}}).
\]

If `x_m<N^delta`, then

\[
m<\alpha(N^\delta+1)
\ll N^{\eta+\delta},
\]

and `eta+delta<1`. The elementary bound `J_N(m)<<log^2N` makes this entire range power-negligible, even after `Lambda` and singular-series factors are restored. The omitted `m<=alpha` part of `C_mu(N)` is also only `N^{eta+o(1)}`.

Hence the same argument as Route006 gives the candidate fixed-power statement

\[
\boxed{
M_\triangle(N;N^\eta)
=-\mathfrak S(N)C_\mu(N)
+O_{A,\eta}(N/\log^A N).
}
\tag{4.1}
\]

Unlike Section 2, this extension is nearly formal from Huang–Li Lemma 1 once `eta>0` is fixed.

## 5. Route011 high-`k` BV wedge survives the lowered cutoff

Take one complementary-modulus block `k~H` with

\[
H\ge \sqrt N(\log N)^{R(A)}.
\]

In Route011's physical expansion the high divisor lies in

\[
\alpha<d<N/H,
\]
so

\[
d\le D:=N/H\le \frac{\sqrt N}{(\log N)^{R(A)}}.
\]

After the same polylogarithmic `g,c` truncation the actual prime progression modulus is

\[
q=dgc^2\le D(\log N)^{O_A(1)},
\]
which is in maximal BV exactly as before. The repaired Route011 AP main term uses differences of the partial sums `U_N,V_N`; with `alpha=N^eta`, both the lower endpoint `alpha` and every nonempty upper endpoint are fixed powers of `N`, so the Huang–Li zero-free-region constants still cancel with arbitrary logarithmic accuracy.

Thus the Route011 mechanism should extend to

\[
\boxed{
H\ge\sqrt N(\log N)^{R(A)}
\Longrightarrow
\mathcal E_{\triangle,H}(N;N^\eta)
=O_{A,\eta}(N/\log^A N).
}
\tag{5.1}
\]

This is also marked pending hostile audit. Its important consequence would be that although `K=N^{1-eta}` is much larger than the old root-scale `K`, the entire genuinely large-`k` range is still harmless; any counterexample witness remains at or below the root/polylog band.

## 6. Exact rough-composite annihilation

For squarefree `m>1`, define

\[
W_{\rm low,\alpha}(m)
=-\sum_{\substack{d\mid m\\d\le\alpha}}\mu(d)\log d,
\qquad
W_{\rm high,\alpha}(m)
=-\sum_{\substack{d\mid m\\d>\alpha}}\mu(d)\log d.
\]

Always

\[
W_{\rm low,\alpha}(m)+W_{\rm high,\alpha}(m)=\Lambda(m).
\tag{6.1}
\]

Now suppose `m` is squarefree composite and

\[
P^-(m)>\alpha.
\]

Then the only divisor `d<=alpha` is `d=1`, whose logarithm is zero. Therefore

\[
W_{\rm low,\alpha}(m)=0.
\]

Since `Lambda(m)=0`, (6.1) gives

\[
\boxed{
P^-(m)>\alpha,\ m\text{ squarefree composite}
\quad\Longrightarrow\quad
W_{\rm high,\alpha}(m)=0.
}
\tag{6.2}
\]

This is exact and pointwise before any Cauchy/triangle inequality. Thus every `alpha`-rough squarefree composite complement disappears from the **physical** high-divisor sum without a Route056 excision price.

For `eta=1/100`, every surviving squarefree composite complement must have at least one prime factor

\[
p\le N^{1/100}.
\tag{6.3}
\]

Prime complements are the intended Goldbach support and do not satisfy (6.2). Proper prime-power complements are absent from the squarefree `mu^2` support and remain part of the usual bookkeeping error.

## 7. Counterexample support

On a Goldbach counterexample, a prime complement `m` together with nonzero `Lambda(N-m)` forces the other side to be a proper prime power rather than a proper prime. Standard counting makes this power-negligible on the scales used in Routes006–010. Therefore, modulo the already-audited prime-power bookkeeping, a hypothetical counterexample's physical high-divisor mass under (6.2) is forced onto

\[
\boxed{
\text{squarefree composite }m\text{ with }P^-(m)\le N^\eta.
}
\tag{7.1}
\]

This is the genuinely new support localization supplied by the lowered hyperbola.

## 8. Crucial circularity warning

Equation (6.2) must not be oversold. For **every** squarefree composite `m`, not only rough ones,

\[
W_{\rm high,\alpha}(m)=-W_{\rm low,\alpha}(m).
\tag{8.1}
\]

Consequently rewriting the complete surviving composite high side through the low divisor sum simply reconstructs the original low/high cancellation and, globally, the original Goldbach convolution. Because `d<=alpha` is BV-friendly, one can analytically evaluate that rewritten composite mass—but doing so only recovers the forced negative Route006 discrepancy `-S(N)(N-C_mu(N))`. It is not a contradiction.

Thus the useful content of Route059 is **support localization**, not a free evaluation of the high side.

Any future argument must exploit the explicit least/small prime factor in (7.1) **before** summing the complete low-divisor identity back together. A proof that merely writes `W_high=-W_low` and invokes the already-known `S1` estimate is circular.

## 9. Centered-sector warning: rough physical zero does not mean zero discrepancy

After swapping the original Route006 mean, it is itself an exact sum over complements `m`:

\[
M_\triangle
=\sum_m\Lambda(N-m)\mu(m)J_N(m),
\qquad
J_N(m)\approx-\mathfrak S(N)
\]

outside the already-negligible small-`x_m` range. Therefore if one partitions the **centered** scalar by a rough-composite family `B`, then (6.2) only says its physical part is zero; the corresponding mean piece is generally

\[
M_B\approx-\mathfrak S(N)
\sum_{m\in B}\Lambda(N-m)\mu(m),
\]

which is a shifted prime–Möbius correlation and need not be small from the algebra alone.

Thus Route059's exact rough-composite annihilation is a physical-support lemma, not a theorem that the same family contributes zero to `E_triangle`. Any future sectorwise centered argument must either control this restricted mean correlation, or keep the whole unpartitioned mean until cross-sector cancellation has been accounted for. This is the variable-alpha analogue of the Route056/G91 centering warning.

## 10. Existing Route033 does not automatically apply

Route033/G55/G56 extracts a short/medium prime from the relevant **prime-side / Heath--Brown convolution variable** in its audited applications. The factor in (7.1) divides the reflected complement

\[
m=N-n,
\]
not the prime-side HB argument `n`.

Therefore the statement

> `P^-(m)<=N^{1/100}`, so Route033 applies

is presently **invalid without a new variable transport**.

This variable-side distinction is exactly analogous to the earlier Wu/Li versus HB-factor warnings in Routes050/053/G70.

## 11. New analytic target

A legal continuation should partition the surviving composite complement by a canonical small factor, for example its least prime

\[
p=P^-(m)\le N^\eta,
\qquad m=pr,
\]

and keep that factor explicit before absolute values. One seeks a theorem for the Route006 centered/physical package with phase geometry

\[
\Lambda(N-pr)
\]

and the remaining Möbius/squarefree high-divisor coefficient, uniformly for `p<=N^eta`, preferably with enough averaging in `p` to recover a fixed power or logarithmic saving.

Natural possible interfaces to audit include:

1. Type-I / Titchmarsh-divisor estimates with a genuinely short multiplicative factor `p`;
2. dispersion after summing over `p` before the high-divisor variable is absolutized;
3. a complement-side analogue of Route033's short-prime Bettin–Chandee extraction;
4. Buchstab/least-prime partition followed by BV for the remaining modulus where possible.

The first task is not to prove one of these optimistically, but to determine the exact coefficient and modulus geometry after the least-prime partition.

## 12. Current classification

- fixed-power `alpha=N^eta`, `0<eta<1/2`: **candidate safe hyperbola**;
- `S1(N^eta)=S(N)N+O_A(N/log^A N)`: **candidate, source-level audit required**;
- triangular mean (4.1): **candidate/probable from Huang–Li Lemma 1**;
- repaired Route011 high-`k` wedge (5.1): **candidate extension, audit required**;
- rough squarefree composite annihilation (6.2): **proved exact algebraically**;
- counterexample physical support reduces to `P^-(m)<=N^eta` plus negligible prime powers: **candidate consequence of exact algebra + existing bookkeeping**;
- existing Route033 automatically handles that small complement factor: **refuted / wrong variable side**;
- rewriting all surviving composites as `-W_low` proves Goldbach: **refuted / circular reconstruction**;
- a complement-side short-factor dispersion theorem sufficient for the surviving package: **open**;
- Goldbach conjecture: **open**.

## Bottom line

Lowering the hyperbola to a **fixed positive power** does produce a real structural localization: all squarefree composite complements with no prime factor below `N^eta` vanish pointwise from the physical high-divisor sum. The cost is not a larger unresolved high-`k` tail, because Route011's maximal-BV mechanism should still remove `k>>sqrt N` after the physical squarefree expansion.

But the surviving small-factor composite sector is not automatically solved. Recombining it with the low divisor side is the original Goldbach tautology, and Route033's existing short-prime theorem lives on the wrong variable side. The next genuine target is therefore a **complement-side least-prime-factor dispersion problem** for `m=pr` with `p<=N^eta`, not another balanced-semiprime root theorem.