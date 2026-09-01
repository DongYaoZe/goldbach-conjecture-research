# G865 RESULT — centered Stage-A local-density covariance theorem

Date: 2026-09-01  
Durable child: `goldbach-g865-260901`  
Logical session: `s_04dc094215ac44278f7835dc`

## Executive verdict

\[
\boxed{\textbf{POSITIVE: THE CENTERED STAGE-A A1 LOCAL-DENSITY COVARIANCE HAS A FIXED-POWER SAVING.}}
\]

Starting from frozen G820 and using the later-frozen actual-Poisson interface G864 together with frozen G819, G865 proves the missing centered/nonconstant Stage-A theorem on every fixed compact strict U1 equality cell at one adversarial even target `N`.

Write
\[
L=\log N,
\qquad Q_0=N^{1/2},
\qquad P=N^\beta,
\qquad H=N^{\beta-1/2},
\qquad \frac9{16}<\beta<\frac7{12},
\]
with fixed positive distance from the endpoints.  Let
\[
\mathcal A_1
=
\sum_c\sum_{\omega:c_\omega=c}
W_\omega
\bigl(\mathfrak S_{E,\omega}-\mathfrak A_E(c)\bigr)
\mathcal V_{E,\omega}
\]
be G820's centered Stage-A local-density covariance, with all physical material, one-count, gcd, target and sign data retained before positivity.

Then G865 proves, for some fixed `\delta_N>0` depending only on the chosen compact U1 cell,
\[
\boxed{
|\mathcal A_1|
\ll
Q_0P\,L^{-4}\,H^{-1/20+o(1)}
+
Q_0P\,L^{-4-A}
}
\tag{865.1}
\]
for any prescribed fixed `A>0` after choosing the low-prime Euler cutoff with enough logarithmic margin.  Since `H=N^{\beta-1/2}` is a fixed positive power of `N` on a strict cell,
\[
H^{-1/20+o(1)}\ll_A L^{-A}
\]
for every fixed `A`.  Consequently, in particular, there exists a fixed `\delta>0` such that
\[
\boxed{
|\mathcal A_1|
\ll
Q_0P\,L^{-4-\delta}.
}
\tag{865.2}
\]

This is exactly the centered Stage-A theorem left open in G688/G703/G820.

The mechanism is **not** summable variance.  It is an actual weighted residue-equidistribution theorem for the physical Poisson material coefficient before positivity:

1. G864 identifies the physical coefficient on each smooth Poisson packet as
   \[
   c_h=\widehat W(h/H_q),\qquad H_q\asymp H,
   \]
   up to the already-legal bounded smooth/Stieltjes superpositions.
2. G819 reduces the Stage-A continuous shell to fixed-polylogarithmic projective mass, so for fixed residual/projective states each material side is a slow sequence of the form
   \[
   f(a)=c_{\sigma ea}U(a/H)
   \]
   with `e=O(1)`, fixed sign `\sigma`, and fixed-polylogarithmic sup/variation norm.
3. A discrete Abel lemma gives, uniformly for every modulus `m` coprime to the finitely conditioned local primes,
   \[
   \sum_{m\mid a}f(a)
   =\frac1m\sum_a f(a)+O(L^C),
   \tag{865.3}
   \]
   with no assumption that `\sum f(a)=0`.
4. Open the exact primitive material projector `(a_1,a_2)=1` by Möbius inversion and open the local-density multiplier by the exact squarefree divisor expansion from G820.  Truncate the primitive-gcd and local-divisor states at
   \[
   D=H^{1/10}.
   \]
   On the small states, (865.3) reconstructs **exactly** the uniform primitive CRT mean `\mathfrak A_E(c)` prime by prime.  Thus the centered main term cancels algebraically against the correct physical weighted residue densities.
5. The truncation errors are power-small: the primitive-gcd tail is `H^{-1/10+o(1)}`, while each local-divisor tail is `H^{-1/20}` up to fixed logarithms.  These estimates use only the pointwise physical material bound and the elementary inequality
   \[
   \lambda(d):=
   \prod_{p\mid d}\frac1{p-2}
   \le \frac{3^{\omega(d)}}d
   \le \frac{\tau_3(d)}d.
   \]

The result does **not** prove G820's constant mode
\[
\mathcal X_0
=\sum_c(\mathfrak A_E(c)-1)X_c,
\qquad
X_c=\sum_{\omega:c}W_\omega\mathcal V_{E,\omega}.
\]
The A0 / constant material-residue covariance remains open.  Therefore whole Stage A, U1 equality, and binary Goldbach remain open.

\[
\boxed{
\textbf{A1 centered local-density covariance: CLOSED.}
\quad
\textbf{A0 constant mode: OPEN.}
\quad
\textbf{Goldbach: OPEN.}
}
\]

---

## 1. Dependency and chronology gate

G865 was dispatched with the instruction that G824 and G830 were unfinished and could not be used positively unless they later froze before the relevant dependency gate.

At the initial G865 read gate:

- G820 was frozen/hash-valid and is the required starting point;
- G819, G703/G688, G706/G725/G722, G301 and G583 were frozen/hash-valid;
- G824 had later become hash-valid but lies on the unrelated M2 axis and is not used;
- G830 had no complete final freeze and is not used positively;
- G864 had appeared but initially had no `RESULT.sha256`, so its snippets were treated only as provisional information and no claim from it was used positively.

During the G865 continuation, G864 completed its freeze.  Immediately before positive use, G865 independently checked

```text
outputs/G864/RESULT.md
SHA-256 41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028
sidecar 41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028
attributes ReadOnly, Archive
```

and similarly rechecked the G819/G820 sidecars.  Only after this gate is G864 imported positively.

No new external theorem is required by the G865 proof.  The new argument is discrete Abel summation, exact divisor/Möbius algebra, and elementary tail estimates on frozen project identities.  No target averaging is introduced.

---

## 2. Exact Stage-A object and the new information from G864

G820 writes, on each bounded nonzero quotient `c`,
\[
\mathcal U_c
=\kappa_E(c)X_c+\mathcal A_{1,c}+\mathcal B_c,
\]
where
\[
\mathcal A_{1,c}
=
\sum_{\omega:c}
W_\omega
\bigl(\mathfrak S_{E,\omega}-\mathfrak A_E(c)\bigr)
\mathcal V_{E,\omega}.
\tag{865.4}
\]
G703/G688 proved that the multiplier is centered under the uniform primitive material-residue measure but explicitly warned that this alone is not cancellation under the physical signed measure.

G864 supplies the missing coefficient-specific input.  On one Route125 smooth Poisson packet,
\[
\boxed{c_h=\widehat W(h/H_q),\qquad H_q\asymp H,}
\tag{865.5}
\]
with rapid decay and smooth dependence after the standard legal smooth/Stieltjes superpositions.

G864 also correctly warns that the one-sided slow Archimedean pairing
\[
H^{-1}\sum_{a>0}c_{\sigma ea}U(a/H)
\]
is generally of natural constant size.  G865 does **not** try to make this sum zero.  Instead it compares its restriction to divisibility classes with its own unrestricted value.  This is the distinction that closes A1 while leaving A0 untouched.

---

## 3. Discrete Abel residue-sampling lemma

### Lemma G865-A

Let `f(a)` be a finitely supported complex sequence on an interval of length `O(H)` and define
\[
\|f\|_{BV}
:=\|f\|_\infty+
\sum_a|f(a+1)-f(a)|.
\]
Then for every integer `m>=1`,
\[
\boxed{
\sum_{m\mid a}f(a)
=\frac1m\sum_a f(a)+O(\|f\|_{BV}).
}
\tag{865.6}
\]
More generally, after restricting to one of finitely many fixed residue classes modulo a fixed integer `q_0`, the same formula holds for every `(m,q_0)=1`, with the implicit constant depending only on `q_0`.

### Proof

Put
\[
b_a=1_{m\mid a}-\frac1m.
\]
Every partial sum of `b_a` has absolute value at most `1`.  Abel summation therefore gives
\[
\left|\sum_a f(a)b_a\right|
\le
O\!\left(\|f\|_\infty+\sum_a|f(a+1)-f(a)|\right).
\]
The fixed-residue-class version uses
\[
1_{a\equiv r\ (q_0)}
\left(1_{m\mid a}-\frac1m\right),
\]
whose partial sums remain `O_{q_0}(1)` by CRT.  This proves the lemma. `square`

### Physical applicability

By (865.5), G864's exact Poisson coefficient is a sampled smooth Fourier transform.  G819's projective shell modes are smooth in `a/H` with fixed-polylogarithmic normalized derivative bounds.  Hence for fixed residual/projective/fixed-local states,
\[
f(a)=c_{\sigma ea}U(a/H)
\]
satisfies
\[
\boxed{\|f\|_{BV}\ll L^C}
\tag{865.7}
\]
for a fixed exponent `C` depending only on the finite decomposition order.  This follows directly by a product-difference estimate: the sampled Fourier transform has bounded discrete total variation on scale `H`, while `U(a/H)` has fixed-polylogarithmic total variation.

The finitely conditioned parity and primes dividing bounded `c` are absorbed into `q_0`.  Route291's one-count operation is on the physical residual/semiprime family, while G819 has already absorbed the smooth affine support dependence into its projective kernel.  No arbitrary material-residue mask is introduced in applying (865.6).

Crucially, (865.6) works whether or not `\sum_a f(a)` is small.  Thus G864's surviving one-sided Archimedean functional is carried, not discarded.

---

## 4. Exact local-factor divisor expansion

On the pairwise-coprime affine shell, G820 gives
\[
\mathfrak S
=2C_2F(c)F(n)F(r_1)F(r_2)F(a_1)F(a_2),
\]
with
\[
F(m)=
\prod_{\substack{p\mid m\\p>2}}
\frac{p-1}{p-2}
=
\sum_{\substack{d\mid m\\d\text{ odd squarefree}}}
\lambda(d),
\qquad
\lambda(d)=\prod_{p\mid d}\frac1{p-2}.
\tag{865.8}
\]
For a finite odd-prime Euler cutoff `z`, write `F_z` for the same product restricted to `p<=z`.

The elementary bound
\[
\frac1{p-2}\le\frac3p\qquad(p\ge3)
\]
gives
\[
\boxed{
\lambda(d)\le\frac{3^{\omega(d)}}d\le\frac{\tau_3(d)}d.
}
\tag{865.9}
\]
Consequently
\[
\sum_{d\le X}\lambda(d)
\le
\sum_{d\le X}\frac{\tau_3(d)}d
\ll (1+\log X)^3,
\tag{865.10}
\]
because `tau_3(d)` counts triples `abc=d` and three harmonic sums suffice.

Likewise
\[
\sum_{d>D}\frac{\lambda(d)}d
\le
D^{-1/2}
\sum_{d\ge1}\frac{\tau_3(d)}{d^{3/2}}
\ll D^{-1/2}.
\tag{865.11}
\]
All these estimates are elementary and uniform in the finite cutoff `z`.

---

## 5. Primitive-gcd opening and the finite main

Fix one sign/orientation, bounded `e,c`, one residual/projective state, and suppress the finite fixed local modulus `q_0=O_c(1)`.  Let `f(a_1),g(a_2)` be the two physical slow material-side weights after G819 separation.

The exact primitive condition is
\[
1_{(a_1,a_2)=1}
=
\sum_{d_0\mid a_1,\ d_0\mid a_2}\mu(d_0).
\tag{865.12}
\]
The truncated local multiplier contributes `F_z(a_1)F_z(a_2)`.  Thus, up to the fixed generic/c-conditioned local scalar, the weighted local sum is exactly
\[
\sum_{d_0,d_1,d_2}
\mu(d_0)\lambda(d_1)\lambda(d_2)
F_f([d_0,d_1])
F_g([d_0,d_2]),
\tag{865.13}
\]
where
\[
F_f(m)=\sum_{m\mid a}f(a),
\qquad
F_g(m)=\sum_{m\mid a}g(a).
\]
The unweighted local-density baseline is the same expression with `d_1=d_2=1`.

Set
\[
D=H^{1/10}.
\tag{865.14}
\]
Restrict first to `d_0,d_1,d_2<=D`.  By Lemma G865-A,
\[
F_f(m)=\frac{F_f(1)}m+O(L^C),
\qquad
F_g(m)=\frac{F_g(1)}m+O(L^C).
\tag{865.15}
\]
Substitution into (865.13) gives a scalar multiple of `F_f(1)F_g(1)` plus an error
\[
\boxed{
O\bigl(HL^{C'}+DL^{C'}\bigr),
}
\tag{865.16}
\]
relative to a natural two-material mass `H^2`; here (865.10) and the lcm denominators give only fixed logarithms.  Hence the finite-state discrepancy is
\[
\boxed{O(H^{-1}L^{C'}+H^{-19/10}L^{C'}).}
\tag{865.17}
\]

### Exact identification of the scalar

The finite-state scalar factors prime by prime.  For an unconditioned odd prime `p` not dividing `c`, the primitive baseline density is
\[
1-p^{-2}.
\]
Under the primitive local domain, with
\[
\lambda_p=\frac1{p-2},
\]
the mean of
\[
(1+\lambda_p1_{p\mid a_1})
(1+\lambda_p1_{p\mid a_2})
\]
is
\[
1+\frac{2\lambda_p}{p+1}.
\tag{865.18}
\]
Multiplying by the generic singular factor
\[
\frac{p(p-2)}{(p-1)^2}
\]
gives exactly
\[
\frac{p^2}{p^2-1},
\tag{865.19}
\]
which is the G703/G820 primitive material mean `m_p(c)`.

If `p|c`, the physical support forces both slopes to be units and the local singular factor is already constant `p/(p-1)`.  Parity is likewise a finite constant local state.  Therefore the scalar reconstructed by (865.13)--(865.19) is **exactly** the finite-cutoff constant projection
\[
\mathfrak A_{E,z}(c),
\]
not an approximate or alternative mean.

Thus the finite small-state part of
\[
(\mathfrak S_{E,z}-\mathfrak A_{E,z}(c))
\]
has no main term against the actual physical slow material measure.

---

## 6. Primitive-gcd tail

For `d_0>D`, discard the auxiliary Möbius sign only at this tail-estimate stage.  G819's pointwise material bound and (865.10) give
\[
F_z(a)\ll (1+\log H)^3
\tag{865.20}
\]
on the material support.

The number/weighted mass of pairs with `d_0|a_1,a_2` is bounded by
\[
L^{C}
\sum_{d_0>D}
\left(\frac Hd_0+1\right)^2.
\]
Hence
\[
\boxed{
\text{primitive-gcd tail}
\ll
H^2D^{-1}L^{C}+HL^{C+1}.
}
\tag{865.21}
\]
Relative to the natural material mass `H^2`, this is
\[
\boxed{O(H^{-1/10}L^C+H^{-1}L^{C+1}).}
\tag{865.22}
\]
No Möbius cancellation is credited here.

---

## 7. Local-divisor tails

For one material side,
\[
\sum_a|f(a)|
\sum_{\substack{d>D\\d\mid a}}\lambda(d)
\le
L^C
\sum_{d>D}\lambda(d)
\left(\frac Hd+1\right).
\]
Using (865.10)--(865.11),
\[
\boxed{
\sum_a|f(a)|
\sum_{\substack{d>D\\d\mid a}}\lambda(d)
\ll
HL^C D^{-1/2}+L^{C+3}.
}
\tag{865.23}
\]
Therefore either local-divisor tail costs, after restoring the other side and the harmless pointwise local factor,
\[
\boxed{
O(H^{-1/20}L^{C'}+H^{-1}L^{C'}).
}
\tag{865.24}
\]
relative to the natural two-material mass.

This is the binding structural error and explains the exponent `1/20` in (865.1).

---

## 8. Restoration over G819 projective states

G819 proves that the normalized Stage-A continuous-shell kernel has fixed-polylogarithmic projective mass:
\[
K_c
=
\sum_{\rho\le L^{C_M}}
U_\rho(a_2/H,r_1/R)
V_\rho(a_1/H,r_2/R)
T_\rho(n/P)
+O(L^{-M}).
\tag{865.25}
\]
It also proves bounded positive restoration of the primitive material gcd and fixed-power deletion of the residual diagonal.  Route291 supplies the physical residual one-count density; it does not create a new arbitrary low-prime mask in the material coordinate.

Apply Sections 3--7 for each fixed residual/projective/local state.  No cancellation in the residual primes or hard prime is required: the error may be restored absolutely because it already carries the fixed factor
\[
H^{-1/20+o(1)}.
\]
Every smooth/projective/dyadic restoration contributes only a fixed power of `L`, while the residual-diagonal exceptional family is fixed-power smaller independently.

Thus, for the finite low-prime Euler product,
\[
\boxed{
|\mathcal A_{1,z}|
\ll
Q_0P L^{-4}
H^{-1/20+o(1)}.
}
\tag{865.26}
\]
The exact pre-positive physical signs are retained through the centered cancellation.  Absolute values are used only after the centered main has canceled and only for the already-power-small error terms.

---

## 9. Euler tail and one fixed negative logarithm

Frozen G688 imports the exact G674 Euler-tail bookkeeping: on a fixed compact U1 cell, taking
\[
z=L^{1+\eta}
\]
gives a relative singular-series truncation error
\[
O\!\left(\frac{L^{-\eta}}{\log\log N}\right).
\tag{865.27}
\]
Choose `\eta` larger than the complete fixed restoration exponent plus any desired final logarithmic margin.  The tail then contributes
\[
\boxed{
O_A(Q_0P L^{-4-A}).
}
\tag{865.28}
\]
for any prescribed fixed `A`, after the same absolute envelope used in the frozen Stage-A bookkeeping.

Combining (865.26) and (865.28) proves (865.1)--(865.2).

The proof never infers cancellation from the summability of the local variance.  Summable variance is only a structural fact from G703.  The saving here comes from deterministic weighted residue discrepancy of the actual physical material sequence.

---

## 10. Why this does not contradict G864 or G819

G819 showed that arbitrary bounded material coefficients cannot yield a fixed-log theorem: the coherent model `c_h=1` saturates the zero projective mode.  G864 then proved that the true Poisson coefficient is much more structured, but also showed that its one-sided same-scale Archimedean transform is generally nonzero.

G865 carries that nonzero transform.  The key new observation is:

\[
\boxed{
\text{A1 does not need the unrestricted material sum to be small.}
}
\]

It needs divisibility restrictions to occur in the correct primitive CRT proportions **relative to that same unrestricted slow sum**.  Lemma G865-A provides exactly this:
\[
\sum_{p\mid a}f(a)
=\frac1p\sum_a f(a)+O(L^C).
\]
When all resonant primitive-gcd states are recombined before positivity, their main terms reconstruct `\mathfrak A_E(c)` and cancel by the definition of A1.  This is why G864's warning that resonant divisor states must return to the constant ledger is obeyed rather than bypassed.

The unrestricted one-sided Archimedean functional survives inside A0 / `X_c`.  G865 makes no claim about its size.

---

## 11. Sign and one-count chronology

The proof uses no erased sign twice.

- The physical material coefficients remain complex/signed through the residue-class comparison.
- The prime-residual pair sign is `+1` on the prime-residual Gram and is not credited as cancellation.
- Root-number phases have already been legally reassembled/canceled in the G671/G706 chronology and are not reused.
- The primitive-gcd Möbius sign in (865.12) is used algebraically to reconstruct the primitive local mean; once the tail is estimated positively, no further Möbius cancellation is claimed there.
- The deterministic residual/semiprime one-count structure is restored exactly as in Route291/G819; it is never replaced by an additional averaging parameter.
- Fixed target `N` is never averaged.

---

## 12. Claim ledger

| Claim | G865 status |
|---|---|
| G820 centered Stage-A object `A1` | **frozen input / previously OPEN** |
| actual Poisson coefficient `c_h=hat W(h/H_q)` | **frozen G864 input** |
| G819 continuous-shell low-projective reduction | **frozen input** |
| weighted progression discrepancy (865.6) | **NEW proved lemma** |
| local divisor coefficient bound (865.9)--(865.11) | **NEW elementary proved lemma** |
| finite primitive weighted local mean equals `A_{E,z}(c)` | **NEW proved algebraic theorem** |
| resonant divisor states may be deleted separately as nonprincipal modes | **NO** |
| resonant divisor states recombine to the primitive constant projection | **YES, NEW proved reduction** |
| primitive-gcd tail | **fixed-power small, proved by positive count** |
| local-divisor tails | **`H^{-1/20}` relative, proved** |
| centered finite-Euler Stage-A covariance | **fixed-power small, proved** |
| full centered Stage-A A1 covariance | **fixed-log / indeed fixed-power after Euler tail, PROVED** |
| A0 constant mode `X_c` | **OPEN** |
| whole Stage A / U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 13. Diagnostic check

A finite exact-arithmetic diagnostic independently checked the one-prime Euler identity
\[
\frac{p(p-2)}{(p-1)^2}
\mathbb E_{\rm primitive}
\bigl[(1+\lambda_p1_{p\mid a_1})(1+\lambda_p1_{p\mid a_2})\bigr]
=
\frac{p^2}{p^2-1}
\]
for ten odd primes.  A second diagnostic with slowly varying weighted material sequences shows the centered one-prime ratio decaying at the predicted inverse-length scale.  These computations are diagnostic only; Sections 3--9 are the proof.

---

## 14. Parent-facing consequence

The G820 decomposition
\[
\mathcal U
=\mathcal X_0+\mathcal A_1+\mathcal B
\]
can now be sharpened to
\[
\boxed{
\mathcal U
=\mathcal X_0+\mathcal B
+O_A(Q_0P L^{-4-A})
}
\tag{865.29}
\]
for every fixed `A`, on the centered Stage-A side, after taking `N` sufficiently large on the fixed compact strict cell.

Thus, if the physical Stage-B theorem is independently certified, the surviving U1 equality obstruction is no longer `A0+A1`; at this interface it reduces to the explicit constant-mode scalar
\[
\boxed{
\mathcal X_0
=\sum_c(\mathfrak A_E(c)-1)X_c.
}
\tag{865.30}
\]

G865 does not estimate (865.30).  That is the next Stage-A bottleneck.

**Goldbach remains OPEN.**
