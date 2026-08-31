# Route343 — hostile-certified M1 excess determinant-valuation deletion

Status: **HOSTILE-CERTIFIED COMPONENT DELETION after G678 + strict-blind G683, independently rederived again in G694.** Whole M1 remains OPEN.

On the final hostile-certified M1 determinant fibre, with

\[
D=N_0\Delta,\qquad g=(q_1,q_2),
\]

define for squarefree `q`

\[
h_q(n)=\prod_{\substack{p\mid q\\p\mid n}}p^{\max(v_p(n)-1,0)}.
\]

The complete common-modulus primary factor in the determinant is

\[
\boxed{g\,h_{q_1}(\Delta)}.
\]

The separated determinant cofactor

\[
\boxed{D_* = D/(g h_{q_1}(\Delta))}
\]

satisfies

\[
\boxed{(D_*,q_1q_2b_1b_2)=1.}
\]

For every fixed `0<theta<1`, uniformly in the squarefree modulus,

\[
\sum_{n\le X} h_q(n)^\theta\ll_\theta X,
\qquad
\#\{n\le X:h_q(n)>Y\}\ll_\theta X Y^{-\theta}.
\]

Hence for any fixed `eta>0`, the high-excess component obeys

\[
\boxed{
\mathcal M_{h>K^\eta}
\ll A R K^{2-\eta\theta}N^{o(1)}.
}
\]

This is a genuine fixed-power support deletion before any final signed covariance theorem. On the surviving low-excess core,

\[
gh_{q_1}(\Delta)\le K^{\eta+o(1)}
\]

and `D_*` is fully prime-separated.

G694 adds a guardrail: multiplicative or additive detection **after** imposing the exact determinant fibre is termwise flat. In particular

\[
\boxed{b_1\bar q_1\equiv b_2\bar q_2\pmod{D_*}},
\]

so post-determinant character detection supplies no free `K`-oscillation. The remaining theorem must act pre-determinant or directly on the signed four-structure covariance.
