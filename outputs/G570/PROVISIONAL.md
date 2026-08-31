# G570 PROVISIONAL — blind verdict before reading G564 / Routes245–247

Status: **BLIND PROVISIONAL FROZEN CANDIDATE VERDICT.**

## Verdict

\[
\boxed{
\textbf{PASS core / PASS with scope repair for the joint corollary / M1 OPEN.}
}
\]

Starting independently from the exact numerator gcd
\[
g=(h,q),\qquad q=gm,\qquad h=gh_0,
\]
G570 derives the exact periodic-Poisson identity
\[
\sum_{(h_0,m)=1}W(gh_0/H)e_m(Nh_0\bar u)
=
\frac{H}{gm}\sum_\ell \widehat W^\sharp(H\ell/(gm))c_m(N-u\ell).
\]
Hence the determinant coordinate is retained exactly. The top face is
\[
\boxed{m\mid u\ell-N.}
\]

For every unit dual frequency the conductor/Poisson compatibility identity is
\[
\boxed{
 c_m(N-u\ell)
=
\frac1{\phi(m)}
\sum_{d\mid m}d
\sum_{\psi\bmod d}^{*}
\psi(u\ell\bar N).
}
\]
It follows by true primitive-conductor grouping and the induced Gauss identity
\[
\tau_m(\chi_{\psi,S})=\mu(S)\psi(S)\tau_d(\psi),
\qquad m=dS.
\]
The top-face congruence automatically makes ell a unit, so this specialization is source-legal there.

On the top face, the exact positive primitive-conductor weights are
\[
\boxed{
 w_m(d)=\frac{d\phi^*(d)}{\phi(m)^2},
\qquad
\sum_{d\mid m}w_m(d)=1,
\qquad
w_m(d)\ge0.
}
\]
Moreover, for `S=m/d`,
\[
\boxed{
 w_m(d)\le\phi(S)^{-2}\le S^{-2}N^{o(1)}.
}
\]
The conductor-one weight is exactly `phi(m)^(-2)`. Abstract squarefree conductor 2 has zero primitive-character count; on the physical M1 root all q,m are odd anyway because N is even and `(N,q)=1`.

The principal exact-g determinant top face has
\[
ab-mr=N,
\qquad a\asymp Q/K,
\qquad b\asymp QK,
\qquad m\asymp Q.
\]
Combining Route244's exact determinant gcd `e=(a,r)` with the positive conductor partition is legal pointwise and gives
\[
\boxed{
\mathfrak D^{top}_{R,S,e}
\ll
\frac{HQR}{eS^2}N^{o(1)}.
}
\]
If
\[
R=QK^{-\varrho},\qquad S=K^\varsigma,\qquad e=K^\eta,
\]
then relative to `Q^2H` the gain is exactly
\[
\boxed{K^{-(\varrho+2\varsigma+\eta)+o(1)}}.
\]
Thus only the joint collar
\[
R=QK^{-o(1)},\qquad S=K^{o(1)},\qquad e=K^{o(1)}
\]
can remain fixed-power-critical on the principal top face.

There are two mandatory scope guardrails.

1. For nonunit numerator layers `g>1`, the determinant modulus is the **reduced** modulus `m=q/g`, and `r` may extend to `Qg`; the principal `R<=Q` ledger cannot simply be copied. A direct exact-g lattice count nevertheless preserves the safe inequality `HQR/(eS^2)` up to subpower factors, while G514 supplies the critical fallback.
2. Exact-g Poisson contains proper Ramanujan divisor faces in addition to the top face. The positive `w_m(d)` partition is a top-face identity, not a positive decomposition of the whole Ramanujan kernel.

Finally, the physical full-conductor odd top face is a hard witness:
\[
 w_m(m)
=
\prod_{p\mid m}\left(1-\frac1{(p-1)^2}\right)
\gg 1.
\]
Therefore `S=1,e=1,R\asymp Q` retains order-one spectral mass. No M1 closure follows from the `S^{-2}` partition alone.

**Goldbach remains OPEN.**
