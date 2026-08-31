# G548 PROVISIONAL — blind determinant reduction before reading G533/Route234

Date: 2026-08-31
Blind status: frozen before any read of G533, Route234, or G533-derived notes.

## Verdict

**PASS candidate.** The late M1 determinant reduction can be reconstructed independently from G514/Route224 and Bettin–Chandee Corollary c1.

For

\[
ab-qr=N,\qquad
a\asymp Q/K,\ b\asymp QK,\ q\asymp Q,\ |r|\ll Q,
\]
with the physical outer factor `H`, the exact conclusions are:

### 1. Low quotient is genuinely subcritical

For nonzero `r`, let `e=(a,r)`. Solvability forces

\[
\boxed{e\mid N.}
\]

For fixed `(a,r)`, q occupies one residue class modulo `a/e`, hence the number of q-lifts in a Q-box is

\[
\boxed{Qe/a+O(1)\asymp eK+O(1).}
\]

On a dyadic `|r|\asymp R`, summing the exact target-gcd layers gives

\[
\boxed{\#\mathcal D_R\ll QR N^{o(1)}.}
\]

After all coefficient multiplicities and the physical H restoration,

\[
\boxed{\mathfrak D_R^{abs}\ll HQRN^{o(1)}.}
\]

Therefore

\[
\boxed{|r|\le Q/K\quad\Longrightarrow\quad
\mathfrak D\ll Q^2H K^{-1}N^{o(1)}.}
\]

More generally `R<=QK^{-delta}` automatically gives `K^{-delta}`. The named low-R region is thus robustly deleted without cancellation.

### 2. Zero quotient

`r=0` forces `ab=N`; there are only `N^{o(1)}` physical `(a,b)` pairs and Q possible q's, so

\[
\boxed{\mathfrak D_{r=0}\ll HQN^{o(1)}=Q^2H Q^{-1}N^{o(1)}.}
\]

### 3. Primitive affine parametrization

When `(a,r)=1`, every solution is

\[
\boxed{q=q_0+ja,\qquad b=b_0+jr.}
\]

The q-window gives `j`-length `Q/a\asymp K`; the b-window allows `QK/R>=K` for every `R<=Q`. Thus the actual chain length is

\[
\boxed{\asymp K.}
\]

### 4. Literal Bettin–Chandee determinant map

Undo

\[
a=\ell t_2,\qquad \ell\asymp Q/H,\quad t_2\asymp H/K,
\]
and retain

\[
n=t_2b=t_2pt_1\asymp QH,
\]
with its true coefficient

\[
\Gamma_n=\sum_{t_2pt_1=n}\gamma_{t_2}\lambda_p\delta_{t_1},
\qquad
\|\Gamma\|_2\ll(QH)^{1/2}N^{o(1)}.
\]

For `r>0`, Corollary c1 is applied to

\[
\boxed{\ell n-rq=N}
\]
with smooth variables

\[
M_1=Q/H,\qquad M_2=R,
\]
and arbitrary coefficient variables

\[
N_1=Q\ (q,\mu(q)),\qquad N_2=QH\ (n,\Gamma_n).
\]

For `r<0`, swap the two rows to use determinant `-N`; the same lengths result. This is source-legal because no prime/Mobius coefficient is put into a smooth BC slot.

The c1 aspect is

\[
\boxed{\mathcal R_{BC}=Q/R+R/Q.}
\]

The coefficient norms are

\[
\boxed{\|\alpha\|_2\ll Q^{1/2},\qquad
\|\beta\|_2\ll(QH)^{1/2}N^{o(1)}.}
\]

Thus c1 gives, before the physical H restoration,

\[
E_{BC}\ll
Q^{39/20}H^{11/10}
(Q/R+R/Q)^{3/2}N^{o(1)},
\]
and after restoring H,

\[
\boxed{
E_{BC}^{phys}\ll
Q^{39/20}H^{21/10}
(Q/R+R/Q)^{3/2}N^{o(1)}.
}
\]

Relative to critical `Q^2H`,

\[
\boxed{
\frac{E_{BC}^{phys}}{Q^2H}
=Q^{-1/20}H^{11/10}
(Q/R+R/Q)^{3/2}N^{o(1)}.
}
\]

The best case is `R\asymp Q`. Since

\[
H=Q^{2\beta-1},\qquad 4/7<\beta<7/12,
\]
the best-case excess exponent is

\[
\boxed{\frac{44\beta-23}{20}\in(3/28,2/15).}
\]

Hence BC c1 misses **even the critical scale** by at least `Q^{3/28-o(1)}` in the M1 closure; it has no nonempty strict M1 cell. Low R only worsens its aspect loss.

### 5. Main term and guardrails

Corollary c1 has a genuine main term; G548 does not discard it. Its absolute physical size on an R-block is

\[
\ll HQRN^{o(1)},
\]
so it is automatically harmless in the low-R deletion but can be critical near `R\asymp Q` absent additional Mobius cancellation.

The low-R count already includes every `(a,r)>1` layer via `e|N`; squarefree/primitive q restrictions only reduce the count; joint gcd layers in the BC map are fixed-target divisor layers and the primitive layer is the hostile one; endpoint and r-sign cells cost no power.

## Surviving range / theorem target

After the elementary deletion, the genuinely live determinant quotient range is

\[
\boxed{Q/K<|r|\ll Q.}
\]

The sharp successor target is, uniformly on those dyadic R-blocks,

\[
\boxed{
H\sum_{\ell n-rq=N}
f(\ell)g(r)\mu(q)\Gamma_n
\ll Q^2H K^{-\eta}N^{o(1)}
}
\]
for some fixed `eta>0`, with

\[
\Gamma_n=\sum_{t_2pt_1=n}\gamma_{t_2}\lambda_p\delta_{t_1}
\]
retained, fixed adversarial N, and all inherited selectors.

Bettin–Chandee Corollary c1 is polynomially too weak for this target.

**Goldbach remains OPEN.**
