# G444 TRACE — Route115 endpoint-collar transfer at S=17/33 and T=9/17

Date: 2026-08-30  
Durable child: `goldbach-g444-260830`  
Logical session: `s_5d026df6e0048fca417b0935`

## Scope

Task: determine whether the exact Route115/G239 giant-prime packetization and corrected zero-mode normalization extend to the nominal route-definition equality/logarithmic collars
\[
S=17/33\qquad\hbox{or}\qquad T=9/17,
\]
so that the already-certified Route185/G439 reciprocal-prime estimates can be attached without a new theorem.

No stronger reciprocal-sum theorem was searched for. No Lean/lake command and no push was used. All G444 writes are confined to `outputs/G444`.

## Sources read

Project/task sources:

- `tasks/G444.md`, SHA-256 `7bfd46fe3090696715cfd3bc4c9305f19c5a6f80a01a252dd307a9033385a7d5`.
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- Route106, SHA-256 `81c3a9c53f595003f64712d7792d07bfa390f88c3c745a328d43629e51a3c8b0`.
- Route088, SHA-256 `1aad200d0eb6cd86139c06f3ca44b0bb3731e89cdb2b69de58c492b7bd4ee9f6`.
- Route094, SHA-256 `c32aa431ffd82800b717d2da38cdb952567312c65ae9a05930904ecf9c703327`.
- Route097, SHA-256 `d89a9b65a7f34300e2e72ec0b47d1223d9246e8c5581ce3cb955a2fa14477261`.
- Route098, SHA-256 `5c4e3ef84c10df132aefbd7cae0467c055885d5e3500a0748383174062198b0d`.
- Route100, SHA-256 `91c0448b3447aa8a3d3cb367a470a5a2f592809c5db8c93fb8fca1339dc6be87`.
- Route114, SHA-256 `26ec8ece6bf4ed6dbdcf8ec0c6b0c1f919a67788b0a89aa6686344a4bd9eb3c5`.
- Route115, SHA-256 `d13e22e31e046ce963234fbead95a025dd8e7e567ff91d5d86179d8950a85d3e`.
- Route119, SHA-256 `d20b7d6c0dfafcbcbbeb285f734bd74c3c602e5f18084d1fae110e4fdaf24a0b`.
- Route185, SHA-256 `408278a881e24d05e418a1658881464ad7f605b7b896d272b749c152c18e2c92`.
- Route187, SHA-256 `ce290d480289decf86e3cffb2bc2544f4488926bac3bd25f5d8d39caa3b0480e`.
- `outputs/G239/RESULT.md`, SHA-256 `10f23adc40c46429a0de571c928b5f0152c66be7fbdc2d835c33f54d815e8495`.
- `outputs/G240/RESULT.md`, SHA-256 `eb303defd406a38d0f101bc80c86b13495f11e570359db004253338e6940a4ff`.
- `outputs/G439/RESULT.md`, SHA-256 `cb8e46d1d0aeeece31543107b4b7dcc41b0c91c12c60352a2546a4093950bddd`.

Primary theorem sources independently checked, only to verify literal ranges already inherited by Route115/185:

- Roger Baker, *Kloosterman sums with prime variable*, Acta Arith. 156 (2012), Theorem 2 and proof equation (3.1). Cached PDF SHA-256 `2B1B0690E08489B077BB632FEF2D6EA777EBE6684DC02EFE5D6AF9E67127CBDA`; cached text SHA-256 `a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`. Theorem 2 has `Q^(1/2)<=x<=2Q` and bound `Q^(11/10)x^(4/5)+Qx^(11/12)` times `Q^epsilon`.
- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2. Cached PDF SHA-256 `E33CE581863D13081BDE2F7DA03B3E798C237DCA9C553C7710B917C96F8EB810`; cached text SHA-256 `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`. Theorem 1.1 has `Q^(2/3)<=x<=Q^(3/2)`; Lemma 3.2 is the fixed-numerator Type-II modulus average and Lemma 3.4 has the `max_(a,q)=1` Type-I form with `beta_m=1`.

## Endpoint collar model

Put
\[
L=\log N,\qquad R=\exp((\log\log(3N))^3).
\]
A logarithmic endpoint packet is taken with
\[
C_i=N^{t_i}L^{\kappa_i},\qquad |\kappa_i|\le K
\]
for fixed `K`, fixed central additive-share localizers, and
\[
17/33\le t_i\le 9/17,
\]
with at least one `t_i` equal to an endpoint. The same proof works for any factor `exp(o(L))` in place of `L^{kappa_i}` provided the `o(L)` is uniform.

The exact rational geometry on the closed rectangle is:
\[
2\cdot\frac{17}{33}-1=\frac1{33},
\qquad
2\cdot\frac9{17}-1=\frac1{17},
\]
\[
\frac{17/33}{9/17}=\frac{289}{297}>\frac23.
\]
Hence the endpoint rectangle remains a fixed distance from every genuine geometric degeneration: both giant-prime exponents exceed `1/2`, both dense complementary variables have positive power length, and the Poisson frequency length is itself a positive fixed power.

## 1. Exact giant-prime / small-cofactor transfer

Route106 proves that every macroscopic cutoff crossing `c>R^2` has a unique crossing prime:
\[
c=P^+(c)m,\qquad m\le R.
\]
For an endpoint packet `c_i\asymp C_i=N^{t_i}L^{O(1)}` with `t_i>=17/33`, one has `c_i/R^2 -> infinity` by a fixed power of `N`. Therefore the exact Route115 decomposition
\[
c_i=p_i m_i,\qquad p_i=P^+(c_i),\qquad m_i\le R
\]
continues literally at both equality collars. In particular
\[
p_i=N^{t_i+o(1)}>N^{1/2+1/66-o(1)}.
\]
No new factorization cell appears at equality.

## 2. Primitive phase transfer

Assume first `p_1!=p_2`. Since `p_i>R>=m_j`,
\[
(c_1,c_2)=(m_1,m_2)=:g.
\]
Write
\[
m_1=ga,\qquad m_2=gc,\qquad n=N/g.
\]
There are no physical solutions unless `g|N`; after division,
\[
p_1ab+p_2cd=n.
\]
Poisson in `d` modulo
\[
q_1=p_1a
\]
produces exactly
\[
e_{q_1}(nh\,\overline{p_2c}).
\]
Outside the giant-prime target exceptions below, `p_1` does not divide `Nh`, so
\[
s_1=(nh,q_1)=(nh,a)\mid a\le R.
\]
After primitive cancellation,
\[
q=q_1/s_1=p_1(a/s_1),\qquad A=nh/s_1,
\]
and the phase is exactly
\[
\boxed{e_q(A\overline{cp_2})},
\]
with `(A,q)=1` and the fixed cofactor `c<=R`. The transposed Poisson orientation gives the symmetric formula.

The G239 orientation repair also survives unchanged. If
\[
s_2=(nh,c),\qquad q_2'=p_2c/s_2,
\]
then
\[
\frac{q_1'}{p_2}\frac{q_2'}{p_1}=\frac{ac}{s_1s_2}\ge1.
\]
Thus one orientation has reduced modulus at least comparable to the opposite giant prime; a fixed smooth two-way partition gives Baker's literal `x<=2Q` condition. Endpoint equality does not alter this exact identity.

## 3. Material frequencies and Poisson prefactor

Let `D_2` be the dense `d`-length in the first orientation. On fixed central additive shares,
\[
D_2=N^{1-t_2}L^{O(1)}.
\]
Before primitive phase cancellation,
\[
q_1=p_1a=C_1/g\cdot N^{o(1)},
\]
so the material frequency scale is
\[
\boxed{
H\asymp\frac{q_1}{D_2}
=\frac{C_1C_2}{gN}\,N^{o(1)}.
}
\]
Because `g<=R=N^{o(1)}` and `t_i` lie in the closed endpoint rectangle,
\[
N^{1/33-o(1)}\ll H\ll N^{1/17+o(1)}.
\]
Thus there is no hidden `H\asymp1` transition on either endpoint collar.

The Poisson amplitude remains
\[
D_2/q_1=H^{-1},
\]
while the material nonzero frequencies have cardinality `H N^{o(1)}`. Therefore
\[
\boxed{(D_2/q_1)\times H=1}
\]
at fixed-power scale exactly as in G239. The later small phase divisor `s_1` changes the reciprocal modulus but does not retrospectively change the Poisson frequency count or prefactor. Route185's conductor ratio remains `|h|/H` up to subpower factors.

## 4. Restoration and nonprimitive layers

All restoration variables remain subpower:
\[
g,s_i,a,c,m_i\le R,
\]
and the two-way orientation split, smooth prime-shell partition, residue split modulo the fixed cofactor, character expansion, Vaughan coefficients and repeated transformed moduli cost only
\[
R^{O(1)}L^{O(1)}=N^{o(1)}.
\]
The endpoint transfer does not change any literal modulus by a fixed power. Since the inherited Irving margins on the formal closed rectangle are fixed positive powers, these losses remain absorbable.

The direct Irving source range also remains uniformly legal after phase reduction. With outer exponent `T` and inner exponent `S`,
\[
S/T\ge289/297>2/3,
\qquad S\le T<3T/2,
\]
so `Q^(2/3)<=x<=Q^(3/2)` survives every `N^{o(1)}` cofactor distortion.

## 5. Exceptional giant-prime cases

All G239 exceptional arguments remain stronger than needed at equality.

1. **Equal giant prime.** If `p_1=p_2=p`, then `p|N`. There is at most one such `p` because
   \[
   p>N^{17/33-o(1)}>N^{1/2}.
   \]
   The remaining lattice is bounded by
   \[
   R^{O(1)}(N/p)L^{O(1)}\le N^{16/33+o(1)},
   \]
   hence power-negligible.

2. **A giant prime divides N off diagonal.** Reducing modulo that prime forces the opposite dense variable to be divisible by it. But
   \[
   t_1+t_2\ge34/33>1,
   \]
   so `d=N^{1-t_2+o(1)}<p_1=N^{t_1+o(1)}` (and symmetrically). Thus no central solution exists for large `N`.

3. **A giant prime divides h.** The largest material frequency exponent is `t_1+t_2-1`; compared with either giant prime this differs by the other exponent minus `1`, at most `-8/17+o(1)`. Hence `0<|h|<p_i` throughout the material range.

No endpoint exception survives.

## 6. Corrected zero mode on the closed rectangle

The only place G240 explicitly used a compact subset of the open Route115 rectangle was to guarantee uniform macroscopic denominators and giant-prime separation. The closed endpoint rectangle still has stronger uniform bounds:
\[
17/33\le t_i\le9/17.
\]
For a logarithmic endpoint packet,
\[
\lambda_i=\log(C_i u_i/R)=t_iL+o(L),
\]
\[
B_i=\log(\text{physical dense scale})=(1-t_i)L+o(L),
\]
uniformly on fixed compact smooth supports. Thus both `lambda_i` and `B_i` are bounded above and below by fixed positive multiples of `L`.

The exact G240 PNT-main coefficient remains
\[
\mathcal A_N(\lambda_1,\lambda_2)
=
\sum_{m_1,m_2\le R\atop(m_1,m_2)\mid N}
\frac{\mu(m_1)\mu(m_2)}{[m_1,m_2]}
\frac1{(\lambda_1+z_1)(\lambda_2+z_2)},
\qquad z_i=\log(R/m_i).
\]
Since `z_i=o(L)`, the same quadratic Taylor expansion is uniform. Route100/G240 give
\[
K_{11}=\mathfrak S(N)+O_A(L^{-A}),
\]
while `K00,K10,K01,K20,K02` have no residue and are arbitrary-log small. The mixed product of the two linear Taylor terms therefore survives:
\[
\boxed{
\mathcal A_N(\lambda_1,\lambda_2)
=
\frac{\mathfrak S(N)}{\lambda_1^2\lambda_2^2}+o(L^{-4}).
}
\]
The crude lcm-kernel bound handles higher mixed terms exactly as in G240.

Consequently the complete zero mode on an endpoint packet is still
\[
\boxed{
Z_0(N)=N\mathfrak S(N)I_N+o(N/L^2),
\qquad I_N=O(L^{-2}),
}
\]
uniformly on the closed rectangle. For a fixed scaled smooth profile,
\[
I_N=\frac1{L^2}
\left(
\frac{(1-t_1)(1-t_2)}{t_1^2t_2^2}J_\Psi+o(1)
\right).
\]
The coefficient is finite and uniformly bounded at all endpoint corners; exact rational checks give approximately `3.34` at `(17/33,17/33)` and `2.82` at `(9/17,9/17)` before multiplication by `J_Psi`. Hence the mixed `K11` term is retained and the endpoint zero mode remains `o(N/L)`.

## 7. Equality partition / no-double-counting audit

The certified adjacent statements are strict:

- Route088/094: direct BC symmetric coverage only `t<17/33`.
- Route166's adjacent post-root ordinary/reflected coverage is also `alpha<17/33`.
- Route097: the factorable arithmetic subsector only has epsilon-free open endpoint `t<9/17`, and is not a complete-shell theorem anyway.
- Route119/185: the promoted ordinary-central residual was stated with `S>17/33` and `T<9/17`.
- later band statements around `9/17` use strict intervals on either side and do not certify the Route115 equality shell.

Therefore the equality collars are **not already owned by a certified adjacent route**. They are genuine bookkeeping gaps, not double-counted cells.

A legal partition convention is immediate. For any fixed logarithmic collar width `K`, insert a smooth partition of unity in `log C_i` with three pieces: strict-lower/interior route, endpoint collar `|log C_i-t_*L|<=K log L`, and strict-upper/interior route. The endpoint-transfer proof above is linear in the smooth packet weight and uniform for every fixed normalized profile, so overlap weights may be estimated separately and sum exactly to the original packet. With hard dyadic half-open bins, simply assign the unique bin containing the threshold to the endpoint collar. No half-weight or extra zero-mode main is created; the smooth cutoff only changes the profile `Psi` in the already-uniform formula.

## 8. Quantitative closure margins

Exact rational checks were run with Python `fractions.Fraction`.

Closed-rectangle hybrid exponents from G439 are
\[
J_1=T/2+11S/8,
\qquad J_2=7T/6+2S/3.
\]
At the worst top corner,
\[
J_1=135/136,
\qquad J_2=33/34.
\]
So the inherited hybrid has at least a `1/136` fixed-power reserve before subpower restoration.

The lower collar `S=17/33` is even easier: direct Irving Theorem 1.1 is uniformly power-saving all the way to `T=9/17`. Its dominant exponent is
\[
D_2=T+9S/10,
\]
and at the hardest lower-collar corner
\[
D_2(9/17,17/33)=1857/1870,
\]
leaving the fixed gap `13/1870`.

Thus after the normalization transfer:

- the whole lower collar `S=17/33` closes already by direct Irving;
- the whole top collar `T=9/17` closes by the certified fixed-cofactor hybrid, with the corner also covered directly;
- the zero mode is `o(N/L)` on both.

## Decision

No normalization identity fails at either endpoint. The strict inequalities in Route115/G239 were route-scope/theorem-margin guards, not algebraic prerequisites for the giant-prime decomposition, Poisson phase, material-frequency normalization, nonprimitive restoration, exceptional-case deletion, or corrected `K11` zero mode.

The endpoint-transfer lemma is therefore valid for fixed logarithmic collars. The two nominal Route115/Route119 equality collars may be promoted as closed after parent integration. Goldbach remains OPEN.
