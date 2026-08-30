# Parent Route 066 — full subpower Route059 infrastructure candidate

Date: 2026-08-29

Status: **proved infrastructure lemma; hostile-audited by G116 after one proof-attribution repair.** G106 proves the strengthened coefficient core; G116 independently proves the full `S1`, triangular mean, global nonprimitive error, and repaired Route011 high-`k` wedge at `alpha=exp((loglog N)^3)`, including top blocks `D~alpha`. The only correction is that `U_N(R)` needs its own Mertens/zero-free-region argument rather than being literally supplied by G106; G116 provides that proof. No Goldbach closure.

Set
\[
L=\log N,\qquad \ell=\log\log(3N),\qquad
\alpha=\exp(\ell^3),\qquad K=(N-1)/\alpha.
\]

G106 verifies the sharpened Huang–Li / Goldston–Yıldırım coefficient estimates at every cutoff `R>=alpha` with errors `O_A(log^{-A}N)`.

## 1. Low-divisor S1

Repeat Huang–Li's squarefree expansion with `B=(log N)^{A+C}`. The large-`b` tail is unchanged and is `O_A(N/log^A N)` after choosing `C` large. The nonprimitive `(bd,N)>1` sector is bounded by
\[
\alpha B(\log N)^2=N^{o(1)}=O_A(N/\log^A N).
\]
For the primitive part the AP modulus satisfies
\[
q=[b^2,d]\le \alpha B^2
=\exp(\ell^3+O_A(\ell))
\ll \sqrt N/(\log N)^{C_A},
\]
so maximal classical Bombieri–Vinogradov gives arbitrary logarithmic saving after the standard `tau_3(q)` Cauchy loss. The finite-`b` main coefficient is completed using the G106-strengthened coefficient lemma at `R=alpha`. Hence the parent derivation gives
\[
S_1(\alpha)=\mathfrak S(N)N+O_A(N/\log^A N).
\]

## 2. Triangular mean

For `m=N-n`, let
\[
x_m=\lceil m/\alpha\rceil-1,
\quad
J_N(m)=\sum_{k\le x_m,(k,N)=1}\frac{\mu(k)}{\varphi(k)}\log(k/m).
\]
Choose a threshold
\[
R_0=\exp(C_A\ell^3)
\]
with fixed `C_A` large enough for the desired coefficient saving. If `x_m>=R_0`, the strengthened Lemma 1 gives
\[
J_N(m)=-\mathfrak S(N)+O_A(\log^{-A}N)
\]
with the usual harmless `log(m/x_m)` correction. If `x_m<R_0`, then
\[
m\ll \alpha R_0=\exp(O_A(\ell^3))=N^{o(1)},
\]
and the crude bound `J_N(m)<<log^2N` makes the entire exceptional range `O_A(N/log^A N)`. Therefore
\[
M_\triangle(N;\alpha)
=-\mathfrak S(N)C_\mu(N)+O_A(N/\log^A N).
\]

## 3. High-k Route011

For a dyadic block `k~H` with
\[
H\ge \sqrt N(\log N)^{R(A)},
\qquad D=N/H,
\]
the exact squarefree expansion gives the same prime moduli
\[
q=dgc^2\le DGC^2.
\]
After fixed polylogarithmic truncation in `g,c`, choose `R(A)` so these moduli lie in maximal BV. The corrected AP-main-term formula uses coefficient sums `U_N,V_N` at cutoffs among `alpha,D/2,D`. Every nonempty cutoff is at least `alpha`, so the G106 strengthened zero-free estimates apply even in the top blocks where `D~alpha`. The `-mathfrak S(N)` constants in `V_N` cancel between endpoints exactly as in G44/G97/G98.

The nonprimitive block error is `O(D polylog N)` and is at most root-sized. Thus each high block has arbitrary logarithmic saving, and summing `O(log N)` blocks still gives
\[
\sum_{H\ge\sqrt N(\log N)^R}\mathcal E_{\triangle,H}
=o(N/\log^2N)
\]
after asking for spare logs.

## 4. Global nonprimitive k sector

The crude global error formerly bounded by `K polylog N` becomes
\[
K\,\mathrm{polylog}N
= N\exp(-\ell^3+O(\ell))
=O_A(N/\log^A N)
\]
for every fixed `A`.

## 5. Hostile audit disposition (G116)

G116 confirms unconditionally, for every fixed `A`,

\[
S_1(\alpha)=\mathfrak S(N)N+O_A(N/\log^A N),
\]

\[
M_\triangle(N;\alpha)=-\mathfrak S(N)C_\mu(N)+O_A(N/\log^A N),
\]

and for a suitable fixed `R(A)`,

\[
H\ge\sqrt N(\log N)^{R(A)}
\Longrightarrow
\mathcal E_{\triangle,H}(N;\alpha)=O_A(N/\log^A N).
\]

It also proves the missing coefficient family

\[
U_N(R)=O_A(R/\log^A N),\qquad R\ge\alpha,
\]

by factoring its Dirichlet series through `1/zeta(s)` and using the same actual-contour `p|N` Euler-factor control as G106. The `V_N(R)=-S(N)+O_A(log^{-A}N)` constants cancel exactly in the high-block endpoint differences. The top branch `alpha<D<2alpha` is handled explicitly. Thus the complete subpower infrastructure is promoted.

## 6. Consequence

The complete repaired Route006/008 architecture may use a genuinely subpower cutoff while retaining the same global and dyadic counterexample margins. The physical squarefree-composite support is then localized to complements possessing a prime factor
\[
p\le\exp((\log\log N)^3),
\]
while `alpha`-rough composites have zero high coefficient exactly.

This is a structural reduction only. Routes064–065 show that the surviving rough Möbius parity packet becomes denser as alpha decreases, so the subpower cutoff is not automatically optimal for final closure.
