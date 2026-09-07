# G1015 STRICT-BLIND FREEZE

Date: 2026-09-01
Logical session: `s_8aa087b9371b5f2648b4d688`
Durable child: `goldbach-g1015-260901`

## Blind boundary

Before this freeze I read only:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G1015.md`;
- allowed pre-G842 `outputs/G736/RESULT.md`, `outputs/G787/RESULT.md`, `outputs/G710/RESULT.md`;
- the corresponding allowed task packets `tasks/G736.md`, `tasks/G787.md`, `tasks/G710.md`.

I did **not** read G842, G891, G892, G955, Route415, Route424, Route425, or derivatives, and I ran no broad repository grep/search.

## Independent verdict frozen before comparison

**The favorable-coprime primitive high-shell relative-trace has a real off-diagonal saving, but that saving is not an intrinsic M1 aggregate gain.  In the exact multiplicative Fourier/Gauss normalization the primitive high shell is near-isometric on mean-zero coefficient vectors, and in the coprime two-modulus sector it tensor-factorizes.  Therefore a primitive relative-trace argument that reaches M1 only through an L2/positive-norm step cannot by itself supply the extra fixed `K^{-delta}` missing from G736's critical ledger.**

This verdict is already visible on the strongest favorable prime-modulus face.

Let `p` be an odd prime, `A,x` units mod `p`, and

\[
f_{A,p}(x):=e_p(A\bar x).
\]

For multiplicative characters mod `p`, with

\[
\tau_p(\chi)=\sum_{y\in(\mathbb Z/p\mathbb Z)^\times}\chi(y)e_p(y),
\]

finite multiplicative Fourier inversion gives exactly

\[
f_{A,p}(x)
=\frac1{p-1}\sum_{\chi\bmod p}
\tau_p(\chi)\overline{\chi(A)}\chi(x).
\tag{F1}
\]

The principal coefficient is `-1`, while every nonprincipal character is primitive and has `|tau_p(chi)|=sqrt(p)`. Hence the entire primitive high shell equals

\[
H_{A,p}(x)
:=\frac1{p-1}\sum_{\chi\ne\chi_0}
\tau_p(\chi)\overline{\chi(A)}\chi(x)
=f_{A,p}(x)+\frac1{p-1}.
\tag{F2}
\]

So there is **no pointwise high-shell power saving** even in the maximally primitive prime case.

The normalized primitive relative trace is

\[
R_p(u,v)
:=\frac1{p-2}\sum_{\chi\ne\chi_0}\chi(u)\overline{\chi(v)}
=\begin{cases}
1,&u\equiv v\pmod p,\\
-1/(p-2),&u\not\equiv v\pmod p.
\end{cases}
\tag{F3}
\]

Thus the off-diagonal relative trace really does save `p^{-1+o(1)}`.  But the Gauss-weighted Gram kernel actually produced by (F1) is

\[
G_p(u,v)
:=\frac{p}{(p-1)^2}
\sum_{\chi\ne\chi_0}\chi(u)\overline{\chi(v)}.
\tag{F4}
\]

For coefficients `a_u` supported on distinct unit residues,

\[
\sum_{u,v}a_u\overline{a_v}G_p(u,v)
=\frac{p}{(p-1)^2}
\left((p-1)\sum_u|a_u|^2-\left|\sum_u a_u\right|^2\right).
\tag{F5}
\]

In particular, on the mean-zero subspace,

\[
\boxed{
\sum_{u,v}a_u\overline{a_v}G_p(u,v)
=\frac{p}{p-1}\sum_u|a_u|^2.
}
\tag{F6}
\]

So the primitive high shell is a near-isometry, not a contracting operator, on the very type of centered direction relevant to `beta_K^circ`.

On a favorable coprime pair of distinct prime circle moduli `p_1,p_2`, the two primitive character spaces are independent and the relative-trace/Gram kernels tensor-factorize.  Hence the product high shell again has norm `1+o(1)` on tensor mean-zero directions; there is no automatic `K^{-delta}` factor.

This does not refute a future **restricted physical-subspace** theorem.  It refutes the stronger shortcut that primitive high-shell trace cancellation itself, after an ordinary positive norm or separable L2 step, supplies the missing M1 power.  To beat G736's exact critical ledger one must additionally prove a diagonal-deletion/cancellation statement tied to the live physical coefficients before their signs/centering are erased, or prove a genuinely correlated restricted-subspace trace theorem.  The `nu=0` slice still requires separate arithmetic treatment because the reciprocal phase is flat there by G787.

Finite diagnostic: `CHECKER.py` verifies (F1)--(F6) and the two-prime tensor factorization on explicit examples.

**Whole M1 remains OPEN. Goldbach remains OPEN.**
