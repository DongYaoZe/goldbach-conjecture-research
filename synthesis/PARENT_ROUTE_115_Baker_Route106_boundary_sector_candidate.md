# Parent Route 115 — hostile-certified Baker deletion sector in the ordinary Route106 giant boundary

Date: 2026-08-30
Status: **HOSTILE-CERTIFIED by independent G239/G240, with the restoration and zero-mode corrections below.** Goldbach remains open.

Work on one fixed-share smooth largest-first Route106 central block
\[
\mathcal A=
\sum_{m_1,m_2\le R}\mu(m_1)\mu(m_2)
\sum_{p_i\ {\rm prime},\ p_im_i\asymp C_i}
\sum_{p_1m_1b+p_2m_2d=N}
(\log b)(\log d)W,
\]
where `R=exp((loglog(3N))^3)`, `C_i=N^{t_i+o(1)}` and
\[
17/33<t_i<9/17.
\]
Put
\[
T=\max(t_1,t_2),\qquad S=\min(t_1,t_2).
\]

## 1. Nonzero frequencies: exact Baker polygon
For distinct giant primes, `(p_1m_1,p_2m_2)=(m_1,m_2)=g`; no solution exists unless `g|N`. After division by `g`, Poisson gives a reciprocal prime phase with one outer modulus equal to a giant prime times a subpower cofactor and the opposite giant prime as the prime variable.

A subtlety found by G239 is essential. If the phase numerator shares a small factor with the modulus, cancellation can shrink the reduced modulus by as much as a subpower factor. Therefore Baker's literal upper hypothesis `x<=2Q` is **not automatic** merely from the exponent relation `S<=T`. The repair is to retain the two equivalent Poisson orientations and choose the orientation after the small nonprimitive gcd is known. One orientation always leaves a Baker modulus large enough for the opposite prime interval, with no fixed-power loss. All cancelled gcds, `m_i`, dyadic partitions and repeated representations cost only `N^{o(1)}`.

Roger Baker's 2012 Theorem 2 then gives the two exponents
\[
E_1=\frac{11}{10}T+\frac45S,
\qquad
E_2=T+\frac{11}{12}S.
\]
The Poisson Fourier prefactor and the number of relevant frequencies cancel at the power scale. Hence the complete nonzero-frequency family is power-saving when
\[
E_1<1,\qquad E_2<1.
\]
Inside the Route106 corridor the second inequality is stronger, so the exact covered region is
\[
\boxed{
17/33<t_i<9/17,
\qquad
\max(t_1,t_2)+\frac{11}{12}\min(t_1,t_2)<1.
}
\tag{115.1}
\]
For `S<=T`, equivalently
\[
\boxed{
17/33<S<12/23,
\qquad S\le T<1-\frac{11}{12}S.
}
\tag{115.2}
\]
On the diagonal the endpoint is `t=12/23`; as `S downarrow 17/33`, the limiting upper value is `T=19/36`.

The equal-giant-prime diagonal and giant primes dividing `N` are power-negligible in the fixed-share central block. A nonzero Fourier frequency cannot contain a giant-prime factor because its length has exponent `t_1+t_2-1<t_i`.

## 2. Zero mode: exact coupled lcm kernel
Baker does not control `h=0`. For fixed `c_i=p_im_i`, the zero Poisson density is the additive-line lattice density. For distinct giant primes it reduces after prime harmonic summation to the coupled kernel
\[
\frac{\mu(m_1)\mu(m_2)1_{(m_1,m_2)\mid N}}{[m_1,m_2]}
\]
multiplied by
\[
\frac{L^2}{(\log(C_1u)-\log m_1)(\log(C_2v)-\log m_2)}.
\]
The giant-prime PNT error is arbitrary-log small after summing the reciprocal `m` mass.

## 3. Correction: the zero mode is not arbitrary-log small
The earlier parent explanation using only `K00,K10,K01` was incomplete. Expanding both reciprocal prime densities produces a mixed first-order product containing `log m_1 log m_2/L^2`. G240 verifies that the corresponding Route100 `K11` residue **survives** and equals the singular-series factor. Thus the zero mode has a genuine sub-target term
\[
\boxed{
Z_0(N)=N\,\mathfrak S(N)\,I_N+o(N/L^2),
\qquad I_N=O(L^{-2}).
}
\tag{115.3}
\]
For a fixed normalized smooth profile,
\[
I_N=\frac1{L^2}
\left(
\frac{(1-t_1)(1-t_2)}{t_1^2t_2^2}J_\Psi+o(1)
\right).
\tag{115.4}
\]
The pure second derivatives `K20,K02` have no residue and are arbitrary-log small on the shrinking contour. Higher Taylor terms are absolutely bounded using
\[
\sum_{m_1,m_2\le R}\frac{(m_1,m_2)}{m_1m_2}\ll(\log R)^3.
\]
Since `mathfrak S(N)<<loglog(3N)`, (115.3) still yields
\[
\boxed{Z_0(N)=o(N/L).}
\tag{115.5}
\]
This is the exact conclusion needed for deletion of the smooth block; no claim of arbitrary-log zero-mode cancellation is retained.

## 4. Certified block deletion
Combining the hostile-certified Baker nonzero-frequency estimate with (115.5), every fixed smooth Route106 central giant-boundary block satisfying (115.1) obeys
\[
\boxed{
\mathcal A(C_1,C_2;N)=o(N/\log N).
}
\tag{115.6}
\]
uniformly on compact subsets of the strict Baker polygon.

Therefore G230's earlier no-go statement is superseded on this positive-area region. The unresolved ordinary giant-boundary frontier begins outside
\[
T+\frac{11}{12}S<1.
\]
The next ordinary task is to attack that exterior region; no Goldbach closure follows.
