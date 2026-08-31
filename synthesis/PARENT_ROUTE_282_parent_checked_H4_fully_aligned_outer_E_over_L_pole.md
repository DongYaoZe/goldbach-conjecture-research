# Route282 — parent-checked H4 fully aligned outer E/L pole

Status: **PARENT-CHECKED STRUCTURAL CANDIDATE after G613.** This sharpens the fully aligned subbranch of hostile-certified Route279, but is not yet independently duplicated. H4 and Goldbach remain OPEN.

## Exact fully aligned subbranch
Work inside the strongest exceptional coherent branch

\[
q_0\mid c=C/g,
\]

which is a subbranch of Route279's repaired coherent condition `q_0/(q_0,2)|c` (equivalently `r_g in {1,2}`). G613 does **not** cover the whole `r_g=2` collar.

Split squarefree `u` uniquely as

\[
u=hv,
\qquad h\mid \operatorname{rad}(C),
\qquad (v,C)=1.
\]

Then `g_h=(Bh,C)` is independent of `v`, and the bare outer exceptional coefficient factors exactly as

\[
\mu(u)\mu(g_h)g_h^{-i\tau}\chi(-Bu/g_h)
=A_\tau(h)\mu(v)\chi(v).
\]

Thus the moving target-coprime direction is literally `mu(v)chi(v)`, while the target-sharing part is finite.

Consequently the bare aligned outer Dirichlet series has the form

\[
\boxed{F_\tau(s)=\frac{E_{B,C,\chi,\tau}(s)}{L(s,\chi)}},
\]

with `E` a finite Euler factor supported on primes dividing the fixed target. On every nonempty aligned local support,

\[
\boxed{E_{B,C,\chi,\tau}(\beta_0)\ne0}
\]

for real `tau`; each two-term local factor is bounded below by `1-p^{-\beta_0}>0`. Hence the outer physical Möbius signs do **not** algebraically kill the exceptional direction.

Parent verification independently checked the `u=hv` coefficient factorization on 7,174 finite squarefree cases and rechecked the finite-Euler nonvanishing inequality.

## Exact p-adic empty-row deletions
For `p|q_0`, with

\[
e=v_p(q_0),\quad b_p=v_p(B),\quad c_p=v_p(C),\quad \varepsilon_p=v_p(u)\in\{0,1\},
\]

full alignment plus squarefree `g` requires

\[
\boxed{b_p+\varepsilon_p\le1,
\qquad b_p+\varepsilon_p\le c_p-e.}
\]

Thus a fully aligned row is empty if some `p|q_0` has `b_p\ge2` or `b_p>c_p-e`.

## Scope guardrail
This is a structural no-free-lunch lemma for the fully aligned branch only. It is **not** a proved third-pole asymptotic for the complete localized H4 packet: the physical exceptional main still carries `u`-dependent localized integrals, `(M,g)=1`, endpoints, material `tau`, and finite residue factors. The next theorem must explicitly extract and control the resulting exceptional aligned outer main.
