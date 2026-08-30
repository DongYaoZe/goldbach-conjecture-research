# G252 TRACE — independent constructive audit of Route120 and the actual Route118 q-kernel

Date: 2026-08-30  
Durable child: `goldbach-g252-260830`  
Logical session: `s_175277b6c8fef71f435fe192`  
Goal mode: active during research

## Scope and constraints

Task packet: `tasks/G252.md`.

Constraints followed:

- child wrote only under `outputs/G252/`;
- no Lean/lake command was run;
- no git push was run;
- existing sibling outputs were read only;
- Goldbach is treated as OPEN throughout.

## Sources independently read

Core project sources:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md` — `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`.
- `synthesis/PARENT_ROUTE_120_selector_zero_moment_but_first_log_moment_revives.md` — `4e124cda8b9f536865a03ce3a7473cde5c3a21186038a15dda09d4158110d9df`.
- `outputs/G243/RESULT.md` — `6873a685a3ddefc493688c77b9ab928680ecfa1d6b99d89749aee7abfc0de04c`.
- `outputs/G245/RESULT.md` — `a33cae69cff9053328c3ed23c3e9a2f6fdb2617a8c78682b06202e478118ead5`.
- `outputs/G246/RESULT.md` — `4e5c7f0df34d74d821db2b30dbc03b5cf92705031d7973fd50eb6815caa975c0`.

Additional project dependencies read to understand the threshold boundary and fixed-N obstruction:

- Routes105/106/108/109/116/117;
- `outputs/G230/RESULT.md`;
- `outputs/G232/RESULT.md`.

Primary-source cache checked independently:

- Huang--Li v2 TeX `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex` — SHA-256 `9b9a204484ea053eac27eca53ff515075fb6c48bf29f7550711cfb2983f8ee4f`. Lines 216--367 contain Lemma 2 and its proof: factorization through `zeta(s+1)^{-1}`, differentiated Dirichlet series, truncated Perron, zero-free contour, and `exp(-c sqrt(log R))` error.
- Murty--Vatwani primary PDF `literature/murty_vatwani_chowla.pdf` — SHA-256 `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.
- Cached text extraction `outputs/G238/sources/murty_vatwani_chowla.txt` — SHA-256 `3fcda2c3e936d66ae4280565d9fc0783b6a41a21f2a721dfc15c872fe28acf61`; Proposition 3 at extracted lines 223--231 visibly contains both `max` over residue classes and `max` over endpoints, with moduli through `x^{1/2}/(log x)^B`.

## Step A — rederive Route120 moments

Definitions:
\[
C_R(z)=M_R(z)H_R(z),\quad
M_R(z)=\sum_{s\le R}\mu(s)s^{-z},\quad
H_R(z)=\prod_{p\le R}(1-p^{-z})^{-1}.
\]

The classical zero-free estimate for `M(x)=sum_{n<=x}mu(n)` implies, by partial summation, for each fixed `j`,
\[
M_R^{(j)}(1)=(1/zeta)^{(j)}(1)+O_j((log R)^{O_j(1)}e^{-c sqrt(log R)}).
\]
This is the same analytic mechanism explicitly implemented in the Huang--Li primary proof for a differentiated Möbius Dirichlet series.

Using `1/zeta(z)=(z-1)-gamma(z-1)^2+...` gives
\[
M_R(1)=small,\qquad M_R'(1)=1+small.
\]
Mertens product and the prime logarithmic sum give
\[
H_R(1)=e^gamma log R(1+o(1)),
\qquad H_R'(1)/H_R(1)=-log R+O(1).
\]
Thus
\[
C_R(1)=O_A(L^{-A}),
\qquad
C_R'(1)=(e^gamma+o(1))log R.
\]
No discrepancy with Route120/G246 was found.

## Step B — inspect actual q dependence before trying Taylor

Route118 post-BV remainder:
\[
K_q^{II}(N)=
\sum_{dk+qm=N,\ d/(d,q)>sqrt(N/q)/(log(N/q))^B}
mu(d)mu(m)log k.
\]

Set `g=(d,q)`, `d=ga`, `q=gb`, `(a,b)=1`. Then solutions require `g|N` and
\[
ak+bm=N/g.
\]
For fixed `(q,d)`, the Möbius variable lies in a residue class modulo `a=d/(d,q)`, but changing q changes `g`, `b`, divisibility by `g`, the residue class, the endpoint, and the Type-II threshold.

For fixed `(d,k)`, put `y=N-dk`. Then the q dependence becomes exactly
\[
1_{q|y}mu(y/q),
\]
plus the q-dependent Type-II cutoff. This is a divisor-lattice spike, not a smooth function of `log q/L`.

Conclusion: no pointwise Taylor expansion in q is legal from `q=N^{o(1)}` alone.

## Step C — make a legal logarithmic-moment deformation

Instead of differentiating the arithmetic kernel in q, define the finite weighted sum
\[
T_j^{II}(N;Q)=sum_{q<=Q}c_R(q)(log q)^j K_q^{II}(N).
\]
For each fixed j:

1. Route118 Type-I estimate picks up at most `(log Q)^j`, because
   \[
   sum |c_R(q)|tau(q)(log q)^j/q
   <=(log Q)^j O((log R)^4).
   \]
   The primary Möbius-BV theorem permits arbitrary fixed logarithmic savings, so this is absorbed.
2. The high-q Rankin tail remains arbitrary-log small after a fixed log moment, by the same exponential reciprocal smooth tail with a slightly enlarged cutoff constant.

Therefore the `j=1` moment of the post-BV kernel equals the full affine moment up to `O_A(NL^{-A})`.

## Step D — exact divisor-localized first coefficient

Define
\[
D_R(y)=sum_{q|y}c_R(q)mu(y/q)log q.
\]
Then
\[
T_1^{II}(N;Q)=sum_{dk<N}mu(d)log k D_R(N-dk)+O_A(NL^{-A}).
\]

To compute `D_R`, use the logarithmic derivation `delta f=f log` and
\[
delta(f*g)=delta f*g+f*delta g.
\]
With
\[
c_R=b_R*h_R,
\quad b_R=mu 1_{<=R},
\quad a_R=h_R*mu=mu 1_{P^->R},
\]
and
\[
lambda_R(n)=Lambda(n)1_{P^+(n)<=R},
\]
the R-smooth Euler product gives the exact coefficient identity
\[
delta h_R=h_R*lambda_R.
\]
Hence
\[
D_R=(delta c_R)*mu=(delta b_R+b_R*lambda_R)*a_R.
\]

Write `y=uv`, where u is the full R-smooth prime-power part of y and v is R-rough. Since the first factor is R-smooth and `a_R` is R-rough Möbius, a nonzero convolution term must take the complete u on the first side. Thus
\[
D_R(y)=mu(v)\{mu(u)1_{u<=R}log u+sum_{s|u,s<=R}mu(s)Lambda(u/s)\}.
\]

This is the main new exact formula.

## Step E — support consequences

1. If `s_R(y)<=R`, G246's coefficientwise support gap says every `q>1` divisor has `c_R(q)=0`; q=1 has log 1=0. Hence `D_R(y)=0` exactly.
2. If `D_R(y)ne0`, the only possible new term has `u/s=p^j` with `s<=R` and `p<=R`. Therefore
   \[
   s_R(y)=rad(u)<=sp<=R^2.
   \]
   Combining with point 1 gives
   \[
   D_R(y)ne0 => R<s_R(y)<=R^2.
   \]

This shows that the first q-log moment boundaryizes to a one-toggle small-radical collar.

## Step F — squarefree exact coefficient

If y is squarefree and `S=s_R(y)`, then `u=S` and only `S/s=p` can contribute to Lambda. Therefore
\[
D_R(y)=mu(y)[1_{S<=R}log S-sum_{p|S,S/p<=R}log p].
\]
When `S<=R`, the second sum is `log S`, giving zero. When `S>R`,
\[
D_R(y)=-mu(y)sum_{p|S,S/p<=R}log p.
\]
The surviving primes are exactly pivotal one-toggle primes whose deletion moves the small radical back below the cutoff.

## Step G — complementary-divisor identity

Define
\[
\widetilde D_R(y)=sum_{q|y}c_R(q)mu(y/q)log(y/q).
\]
Then exactly
\[
D_R(y)+\widetilde D_R(y)=\nu_R(y)\log y.
\]
On `s_R(y)>R`, the RHS vanishes. So q-log and complementary m-log moments cancel exactly if they appear with equal coefficients. The actual Type-II cutoff is not symmetric in q and m, so this identity is a guardrail, not a closure.

## Step H — finite sanity check

A dependency-free Python checker tested every y<=2000 at R=5,10,30.

For each R it compared:

- direct divisor sum `sum_{q|y} c_R(q) mu(y/q) log q`;
- the derived full-small-part formula.

Results:

- R=5: max discrepancy `1.776e-15`, zero formula failures, zero admitted-support failures, zero support beyond R^2.
- R=10: max discrepancy `2.665e-15`, same zero-failure counts.
- R=30: max discrepancy `4.441e-15`, same zero-failure counts.

Repeated-prime examples were included. This check is evidence only.

## Step I — theorem-interface conclusion

The global harmonic derivative `-e^gamma log R` is a correct smooth-test response, but it is not the arithmetic first derivative after divisor localization. The actual first coefficient is the boundary sequence `D_R` above.

This yields a genuine structural first-order deletion: selector-admitted fibers vanish exactly, and only `R<s_R<=R^2` survives. But the correlation
\[
B_1(N)=sum_{dk<N}mu(d)log k D_R(N-dk)
\]
is still a fixed-target two-sign object after the classical square-root BV range is exhausted.

A safe weaker theorem interface for any future q-smoothing argument is therefore
\[
B_1(N)=o(N),
\]
which would make a perturbation of size `(log q)/L` contribute `o(N/L)`. This does not imply the zeroth-order Route118 target by itself; a legal smoothing representation and higher-order remainder control would still be needed.

## Final status

- New exact first-moment boundaryization theorem: PROVED.
- Pointwise q-Taylor regime: REFUTED as an unsupported method.
- First-moment boundary correlation estimate: OPEN.
- Route118 Type-II target: OPEN.
- Goldbach conjecture: OPEN.
## Final artifact hash

`RESULT.md` SHA-256: `a6f1f2af90f14b892e21adeeda7cf2adf66180cf2464b7ed697369a13c6651ab`.
