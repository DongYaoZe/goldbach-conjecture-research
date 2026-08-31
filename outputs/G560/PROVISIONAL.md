# G560 PROVISIONAL — blind replay of the high-R KxK affine M1 reduction

Date: 2026-08-31
Durable child: `goldbach-g560-260831`

## Blind verdict

**POSITIVE STRUCTURAL REPLAY / SHARPENED THEOREM TARGET; NO M1 CLOSURE. Goldbach remains OPEN.**

Before this file was frozen, G560 did not read G549, Route239, Route240, or any synthesis derived from them.

Starting only from hostile-certified Route238/G533/G548 determinant geometry, G560 independently finds the following.

Let

\[
ab-qr=N,
\qquad
A:=Q/K,
\qquad
a\asymp A,
\quad b\asymp QK,
\quad q\asymp Q,
\quad |r|\asymp R,
\]

with the exact inherited signed coefficients retained. Route238 already deletes every fixed-power smaller quotient, so the only fixed-power-critical collar is

\[
R=QK^{-o(1)}.
\]

On the primitive gcd layer `(a,r)=1`, write

\[
q=q_0+ja,
\qquad b=b_0+jr,
\qquad j\asymp K.
\]

Now resolve the high-R variable itself modulo a:

\[
\boxed{r=c+ka,\qquad(c,a)=1.}
\]

The k-length is

\[
K_R\asymp R/a=RK/Q.
\]

Hence at the hostile top `R\asymp Q`, `K_R\asymp K`, while throughout `R=QK^{-o(1)}` one has `K_R=K^{1-o(1)}`.

Choose q0 from

\[
q_0c\equiv-N\pmod a
\]

and put

\[
B_0=(N+q_0c)/a.
\]

Then the complete two-coordinate packet is exactly

\[
\boxed{
q_j=q_0+ja,
\qquad
r_k=c+ka,
\qquad
b_{j,k}=B_0+q_0k+cj+ajk.
}
\]

Equivalently,

\[
b_{j,k}=B_j+q_jk=C_k+r_kj.
\]

Every corner satisfies

\[
ab_{j,k}-q_jr_k=N.
\]

For

\[
h=j_1-j_2,
\qquad
\ell=k_1-k_2,
\]

the exact grid identities are

\[
q_{j_1}-q_{j_2}=ah,
\qquad
r_{k_1}-r_{k_2}=a\ell,
\]

\[
b_{j_1,k}-b_{j_2,k}=r_kh,
\qquad
b_{j,k_1}-b_{j,k_2}=q_j\ell,
\]

\[
\boxed{
q_{j_1}b_{j_2,k}-q_{j_2}b_{j_1,k}=Nh,
}
\]

\[
\boxed{
r_{k_1}b_{j,k_2}-r_{k_2}b_{j,k_1}=N\ell,
}
\]

\[
 b_{j_1,k_1}-b_{j_1,k_2}-b_{j_2,k_1}+b_{j_2,k_2}
 =ah\ell,
\]

and, most strongly,

\[
\boxed{
 b_{j_1,k_1}b_{j_2,k_2}
 -b_{j_1,k_2}b_{j_2,k_1}
 =Nh\ell.
}
\]

Thus opening the j-square does not destroy the determinant geometry. For each nonzero j-difference h, the k-family is itself an affine chain on the nearby fixed determinant

\[
q_1b_2-q_2b_1=Nh.
\]

## Weakest useful mean-square target

Define

\[
S_{a,c,k}
=
\sum_{j\asymp K}
\mu(q_0+ja)\beta(b_{j,k})W_{a,c,k}(j),
\]

and

\[
\mathcal M_1(R)
=
\sum_{a\asymp A}
\sum_{c\bmod a,(c,a)=1}
\sum_{k\asymp K_R}
|S_{a,c,k}|^2.
\]

There are `\asymp AR` outer `(a,c,k)` states. The completely trivial second moment is

\[
\mathcal M_1(R)\ll ARK^2N^{o(1)}.
\]

One Cauchy gives

\[
|\mathfrak D_R^{(1)}|
\ll
H(AR)^{1/2}\mathcal M_1(R)^{1/2}N^{o(1)}.
\]

Therefore the **weakest fixed-power theorem shape** needed is merely

\[
\boxed{
\mathcal M_1(R)
\ll ARK^{2-\delta}N^{o(1)}
}
\]
for any fixed `delta>0`. It implies

\[
\boxed{
|\mathfrak D_R^{(1)}|
\ll HQRK^{-\delta/2}N^{o(1)}
}
\]

and hence, on `R=QK^{-o(1)}`,

\[
\boxed{
|\mathfrak D_R^{(1)}|
\ll Q^2H K^{-\delta/2+o(1)}.
}
\]

A random-size moment `ARK` would be much stronger than necessary. Any fixed power saved from the trivial second moment already closes the fixed-power-critical collar.

The h=0 diagonal is only `ARK N^{o(1)}` and therefore does not obstruct this weak target for `0<delta<1`.

## Gcd fibers

For

\[
e=(a,r)>1,
\]
solvability forces `e|N`. Write

\[
a=ea_0,
\quad r=er_0,
\quad N=eN_0,
\quad(a_0,r_0)=1.
\]

Then

\[
a_0b-qr_0=N_0.
\]

Writing

\[
r_0=c_0+ka_0,
\qquad q=q_0+ja_0,
\]
produces an exact `(Ke)\times K_R` rectangle with

\[
b_{j,k}=B_0+q_0k+c_0j+a_0jk.
\]

The nearby determinants become

\[
q_1b_2-q_2b_1=(N/e)h,
\]

and

\[
b_{11}b_{22}-b_{12}b_{21}=(N/e)h\ell.
\]

The fixed-e physical point mass is

\[
\boxed{QR/e.}
\]

Hence every `e\ge K^\eta` is already `K^{-eta}`-subcritical by counting. The only fixed-power-critical gcd descendants have `e=K^{o(1)}`; the primitive e=1 layer is a complete hard witness.

For fixed e the completely trivial second moment is still

\[
\boxed{ARK^2,}
\]
independent of e, because the outer family loses `e^2` while the j-length gains `e`. A uniform `K^{-delta}` second-moment saving therefore gives

\[
\mathfrak D_{R,e}
\ll
\frac{HQR}{e}K^{-\delta/2}N^{o(1)},
\]
which is summable over `e|N`.

## Finite validation

`check_g560.py` independently passed:

```text
primitive KxK corner identities checked: 12879
gcd-fiber rectangular identities checked: 12992
second-moment scale ledgers checked: 75
G560 exact structural checks: PASS
```

This is finite validation of the algebra and scale ledger only. The mean-square saving remains open.

## Blind classification

\[
\boxed{
\textbf{POSITIVE STRUCTURAL REPLAY / SHARPENED THEOREM TARGET; NO M1 CLOSURE}
}
\]

The correct next theorem is not required to reach random square-root scale. It only needs any fixed power improvement over the trivial second moment of the exact signed KxK/KxK_R affine packet, uniformly over the small target-gcd fibers.

**Goldbach remains OPEN.**
