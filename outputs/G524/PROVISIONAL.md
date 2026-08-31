# G524 PROVISIONAL — blind MPSSh tensor polygon audit

Date: 2026-08-31  
Durable child: `goldbach-g524-260831`  
Logical session: `s_40bfc32f5bea902ac86d3f9a`

**BLIND STATUS:** frozen before reading G510 RESULT/TRACE, Route222/227, or any G510-derived synthesis.

## Blind verdict

Starting only from the certified G489/G505 tensor-CRT geometry and the primary Macourt–Petridis–Shkredov–Shparlinski source, the claimed line

\[
68\beta+69\rho<39
\]

is a real algebraic branch of the MPSSh Theorem 6.1 bound, but it is **not the full deletion condition**. The shifted-reciprocal multiplicative-energy estimate has two terms, and after restoring the three residue blocks and the Route200 family deficit the complete bound has two exponent branches

\[
\boxed{
E_A(\beta,\rho)=\frac{622\beta+396\rho-351}{1248},
\qquad
E_B(\beta,\rho)=\frac{68\beta+69\rho-39}{156}.
}
\]

The tensor component is power-saving only when both are strictly negative.

Moreover

\[
E_A-E_B=\frac{2\beta-1-4\rho}{32}.
\]

Thus the first branch dominates for

\[
\rho<\frac{2\beta-1}{4},
\]

which is exactly the regime where the first energy term

\[
L^{7/2}p^{-1/2}
\]

dominates the second term `L^2`, with

\[
L=T/r=N^{\beta/3-\rho},
\qquad
p=N^{1/2-\rho}.
\]

For `rho >= (2 beta-1)/4`, the second branch dominates. But in the whole post-wall range `beta>=9/16`, at the smallest such rho one already has

\[
68\beta+69\frac{2\beta-1}{4}-39
=\frac{410\beta-225}{4}>0.
\]

Therefore the second-branch region contains **no post-9/16 deletion point**.

The exact blind deletion polygon is consequently

\[
\boxed{
\frac9{16}<\beta<\frac{351}{622},
\qquad
0\le\rho<\frac{351-622\beta}{396}.
}
\]

The upper beta width beyond the old wall is

\[
\frac{351}{622}-\frac9{16}=\frac9{4976}>0.
\]

At the wall the limiting rho height is

\[
\frac{351-622(9/16)}{396}=\frac1{352}.
\]

Hence there is a genuine but extremely narrow explicit MPSSh deletion triangle.

The task-specified witness

\[
(\beta,\rho)=\left(\frac{113}{200},\frac1{200}\right)
\]

satisfies the second line because

\[
68\beta+69\rho
=\frac{7753}{200}<39,
\]

but fails the first line:

\[
622\beta+396\rho
=\frac{70682}{200}=353.41>351.
\]

More precisely,

\[
E_A\left(\frac{113}{200},\frac1{200}\right)
=\frac{241}{124800}>0,
\]

while

\[
E_B\left(\frac{113}{200},\frac1{200}\right)
=-\frac{47}{31200}<0.
\]

So the displayed witness is **not certified by the complete MPSSh bound**. It lies in the regime where the omitted first energy term is dominant.

A simple valid post-wall witness for the blind polygon is, for example,

\[
(\beta,\rho)=\left(\frac{563}{1000},\frac1{1000}\right),
\]

for which both branches are strictly negative.

## Derivation

On the G489 full residual split,

\[
q=pr\asymp N^{1/2},\quad
p=N^{1/2-\rho+o(1)},\quad
r=N^{\rho+o(1)},\quad
T=N^{\beta/3},
\]

and every prime-field interval has length

\[
L=T/r=N^{\beta/3-\rho}.
\]

For a fixed residue triple the p-phase is, after inversion and harmless unit scaling,

\[
\mathbf e_p(Axyz)
\]

on three inverse translated intervals of cardinality `L`, with arbitrary bounded unary coefficients inherited from the localized `mu`, normalized `Lambda`, and the third Type-III coefficient. MPSSh Theorem 6.1 gives

\[
|S|
\lesssim
p^{1/4}L^{3/4+21/26+1/2}E^\times(\mathcal Z)^{1/8}.
\]

For an inverse translated interval, the primary source records

\[
E^\times(\mathcal Z)
\le
L^{7/2}p^{-1/2+o(1)}+L^{2+o(1)}.
\]

Therefore

\[
|S|
\lesssim
p^{3/16}L^{519/208}
+
 p^{1/4}L^{30/13}.
\]

Relative to the residue-block trivial volume `L^3`, the two factors are

\[
p^{3/16}L^{-105/208},
\qquad
p^{1/4}L^{-9/13}.
\]

Summing the actual `r^3` residue blocks restores `T^3=r^3L^3`; it introduces no extra positive residual power beyond the `L=T/r` already present in these relative factors.

Route200's inherited direct packet deficit is

\[
\Delta_{200}(\beta)=\frac{16\beta-9}{24}.
\]

Adding this deficit to the two relative exponents gives exactly `E_A,E_B` above.

The theorem hypothesis `L<=p^{1/2}` is automatic with fixed power margin throughout `9/16<beta<7/12`, `rho>=0`, since

\[
\beta/3-\rho<1/4-\rho/2.
\]

This provisional makes no claim about zero/principal frequencies, transition collars, or whole-U1 closure. It concerns the same nonzero balanced Type-III component and family restoration inherited from G489/G505/Route200.

Goldbach remains OPEN.
