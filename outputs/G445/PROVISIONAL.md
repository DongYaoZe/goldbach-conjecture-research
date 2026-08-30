# G445 PROVISIONAL — blind endpoint-collar transfer verdict

Date: 2026-08-30
Blindness status: **FROZEN BEFORE READING G444**
Durable child: `goldbach-g445-260830`
Logical session: `s_cdfa15fc64d14d5b10156b4c`

## Provisional verdict

\[
\boxed{\textbf{PASS: both nominal endpoint collars transfer into the same ordinary-central packet.}}
\]

Independently of G444, I find that the exact hostile-certified Route115/G239 largest-first packet normalization extends from

\[
\frac{17}{33}<S\le T<\frac9{17}
\]

to the closed exponent envelope

\[
\boxed{
\frac{17}{33}\le S\le T\le\frac9{17}.
}
\tag{P1}
\]

Neither equality layer is already owned by an adjacent certified complete route: Bettin--Chandee is strict at `17/33`; the Maynard `9/17` limit is strict and only an arithmetic subsector; project integration convention retains theorem equalities in boundary buckets unless a transfer is separately certified.

The transfer is not by continuity. Every endpoint-sensitive step retains an explicit fixed margin.

## Endpoint ledger

### 1. Exact largest-first geometry

Route106/G221 is algebraic. A macroscopic crossing remains uniquely

\[
c=pm,\qquad p=P^+(c),\qquad m\le R=N^{o(1)}.
\]

At the lower equality,

\[
\frac{17}{33}-\frac12=\frac1{66}>0,
\]

so the crossing prime is still polynomially above `sqrt N` and is the unique largest prime factor of the `N`-scale summand. The second-toggle crossing lies at exponent at most

\[
1-t\le\frac{16}{33}<\frac{17}{33},
\]

so no endpoint double counting appears.

Thus the same exact block survives:

\[
\mathcal A=
\sum_{m_1,m_2\le R}\mu(m_1)\mu(m_2)
\sum_{p_i\ \mathrm{prime},\ p_im_i\asymp C_i}
\sum_{p_1m_1b+p_2m_2d=N}
(\log b)(\log d)W,
\quad C_i=N^{t_i+o(1)}.
\tag{P2}
\]

### 2. Primitive phase descent and cofactor restoration

For distinct giant primes, `(c_1,c_2)=(m_1,m_2)=g`; no solution exists unless `g|N`. After division and cancellation of the small nonprimitive phase gcds, G239's exact two-orientation identity

\[
\frac{q_1'}{p_2}\frac{q_2'}{p_1}=\frac{ac}{s_1s_2}\ge1
\]

is unchanged at equality. The worst exponent ratio in (P1) is

\[
\frac ST\ge\frac{289}{297}>\frac12,
\]

so all Baker/Irving range comparisons retain fixed power slack. Every small cofactor/gcd/dyadic restoration remains `N^{o(1)}`.

### 3. Exceptional giant primes

The equal-giant-prime diagonal is at most

\[
N^{1-S+o(1)}\le N^{16/33+o(1)}.
\]

For an off-diagonal giant prime dividing `N`, the opposite dense variable is smaller than that prime because

\[
t_1+t_2-1\ge\frac1{33}>0,
\]

so there are no central solutions. A nonzero material frequency cannot contain a giant-prime factor because

\[
t_i-(t_1+t_2-1)=1-t_j\ge\frac8{17}.
\]

### 4. Material-frequency length / Poisson prefactor

The Fourier length is

\[
H=N^{t_1+t_2-1+o(1)},
\]

and throughout (P1)

\[
\frac1{33}\le t_1+t_2-1\le\frac1{17}.
\]

So there is no `H\asymp1` transition at an endpoint. The Poisson amplitude is `H^{-1}` at power scale; restoring the full material-frequency family still contributes `H^{-1}H=1`.

### 5. Corrected zero mode, including mixed `K11`

G240's displayed proof extends directly because on (P1)

\[
\lambda_i=t_iL+o(L)\gg L,
\qquad
B_i=(1-t_i)L+o(L)\gg L,
\]

with fixed constants. Its Taylor expansion therefore remains uniform. The mixed term is retained:

\[
K_{11}=\mathfrak S(N)+O_A(L^{-A}),
\]

while `K00,K10,K01,K20,K02` have no relevant residue and higher terms remain subpower/logarithmically negligible. Hence

\[
Z_0(N)=N\mathfrak S(N)I_N+o(N/L^2),
\qquad I_N=O(L^{-2}),
\]

so

\[
\boxed{Z_0(N)=o(N/L)}
\]

also on both collars. This is a direct denominator/moment bound, not continuity from a compact strict subrectangle.

### 6. Certified Irving margins

The fixed-cofactor hybrid exponents are

\[
J_1=\frac12T+\frac{11}{8}S,
\qquad
J_2=\frac76T+\frac23S.
\]

On (P1),

\[
J_1\le\frac{135}{136}<1,
\qquad
J_2\le\frac{33}{34}<1.
\]

At the mixed endpoint `(S,T)=(17/33,9/17)`,

\[
J_1=\frac{397}{408},
\qquad
J_2=\frac{3235}{3366}.
\]

Thus endpoint restoration losses are absorbed by fixed power margins.

For the half on/below the old Baker line, direct Irving itself gives a uniform bridge: if

\[
T+\frac{11}{12}S\le1,
\]

then

\[
T+\frac9{10}S
\le1-\frac S{60}
\le1-\frac{17}{1980}<1.
\tag{P3}
\]

Hence no Baker equality issue remains.

## Exact provisional closed-envelope statement

For every fixed even target `N`, every fixed smooth ordinary-central largest-first Route106 block whose ordered giant-prime exponents satisfy

\[
\boxed{
\frac{17}{33}\le S\le T\le\frac9{17}
}
\]

has complete contribution (zero plus nonzero frequencies)

\[
\boxed{\mathcal A(C_1,C_2;N)=o(N/\log N).}
\tag{P4}
\]

A convenient theorem split is:

- `T+11S/12<=1`: direct Irving, with the fixed margin (P3);
- `T+11S/12>=1`: the hostile-certified fixed-cofactor Irving hybrid, with worst exponent `135/136`;
- zero mode everywhere: corrected `K11` formula above.

Thus the ordinary-central Route115/119 **closed exponent envelope** is the full closed square (or ordered triangle) in (P1). No new reciprocal-prime estimate is required for its equality collars.

This statement is local to the ordinary-central branch. It does not close other centered/H4/later-U1 residuals. Goldbach remains **OPEN**.
