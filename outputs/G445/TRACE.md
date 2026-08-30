# G445 TRACE — blind hostile duplicate of Route115 endpoint-collar transfer

Date: 2026-08-30
Durable child: `goldbach-g445-260830`
Logical session: `s_cdfa15fc64d14d5b10156b4c`
Session run: `r_3de5689d4c5fb15d5f09af36`

## 0. Blindness / scope gate

G445 was started in a fresh Goal-mode logical session and bound to `goldbach-g445-260830` before substantive work.

Before freezing `PROVISIONAL.md`, I did **not** read `outputs/G444/*` and did not read any synthesis known to be produced from G444. Searches over project files explicitly excluded `G444` when they could traverse sibling outputs.

All writes by this child are confined to `outputs/G445/`. No Lean/lake command was run and no push was performed.

Task: decide independently whether the nominal ordinary-central equality collars

\[
S=\frac{17}{33},\qquad T=\frac9{17},
\]

can be admitted into the exact Route115/G239 largest-first packet normalization, or are already legally owned by adjacent route cells. Continuity alone is not accepted.

## 1. Sources read before provisional freeze

Project/protocol inputs read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G445.md`.
- `synthesis/PARENT_ROUTE_106_two_toggle_cutoff_boundary.md`, SHA-256 `81c3a9c53f595003f64712d7792d07bfa390f88c3c745a328d43629e51a3c8b0`.
- `outputs/G221/RESULT.md`, SHA-256 `f1aba6d6e6a22cb25542ee8ad0071a7c074ff25b5748ccd926b9e509afb42126`.
- `outputs/G230/RESULT.md`, SHA-256 `ece40a1396bc4555a037111da0b2354ad4a3c9cac9a20db926f49a22f34e864b`.
- `synthesis/PARENT_ROUTE_115_Baker_Route106_boundary_sector_candidate.md`, SHA-256 `d13e22e31e046ce963234fbead95a025dd8e7e567ff91d5d86179d8950a85d3e`.
- `outputs/G239/RESULT.md`, SHA-256 `10f23adc40c46429a0de571c928b5f0152c66be7fbdc2d835c33f54d815e8495`.
- `outputs/G240/RESULT.md`, SHA-256 `eb303defd406a38d0f101bc80c86b13495f11e570359db004253338e6940a4ff` (corrected mixed-`K11` zero mode).
- `synthesis/PARENT_ROUTE_119_Baker_exterior_exact_gap.md`, SHA-256 `d20b7d6c0dfafcbcbbeb285f734bd74c3c602e5f18084d1fae110e4fdaf24a0b`.
- `synthesis/PARENT_ROUTE_185_hostile_certified_Irving_fixed_cofactor_Route119_closure.md`, SHA-256 `408278a881e24d05e418a1658881464ad7f605b7b896d272b749c152c18e2c92`.
- `outputs/G439/RESULT.md`, SHA-256 `cb8e46d1d0aeeece31543107b4b7dcc41b0c91c12c60352a2546a4093950bddd`.
- neighboring scope checks: Routes094, 097, 098, 114, 187.

The relevant primary Baker/Irving theorem interfaces were already hostile/source certified in these parent inputs. G445 does not re-prove Irving; it only checks the fixed-power margins on endpoint packets once packet legality is established.

## 2. First question: are the equality layers already owned by adjacent routes?

I found **no certified adjacent ownership convention** for these two exponent equalities.

### Lower equality `S=17/33`

The complete-shell Bettin--Chandee result is explicitly strict on the symmetric frontier `t<17/33`; Route094 records the first survivor at/right of `17/33`. Thus BC does not own the equality.

The Maynard factorable corridor is also a strict open limiting range `17/33<t<9/17` and controls only a selected arithmetic subsector, not the complete ordinary largest-first boundary packet. It cannot own the equality shell globally.

Prime-prime Route114 is likewise strict and only an off-zero arithmetic anatomy.

### Upper equality `T=9/17`

Route097 explicitly says `t<9/17` is an epsilon-free **open** endpoint and not a theorem with equality. It is only factorable-subsector coverage in any case. No complete adjacent route found in the certified synthesis owns `T=9/17`.

### General project boundary discipline

Project integrations elsewhere explicitly retain theorem equality lines in a boundary/survivor bucket rather than silently assigning them to neighboring theorem-good regions (e.g. the boundary discipline in G382/G397/G424). G439 itself therefore correctly refused to infer an assignment without a certified statement.

Conclusion: if the collars are to disappear, G445 must prove the ordinary-central packet transfer itself. There is no bookkeeping shortcut already certified.

## 3. Exact largest-first boundary anatomy survives both equalities

Route106/G221 is combinatorial and has no special singularity at `17/33` or `9/17`. Every macroscopic crossing divisor is uniquely

\[
c=pm,\qquad p=P^+(c),\qquad m\le R=N^{o(1)}.
\]

For a fixed-power shell `c=N^{t+o(1)}`, the crossing prime is `p=N^{t+o(1)}` and the cofactor is subpower.

The ordinary endpoint rectangle proposed for transfer is

\[
\boxed{
\frac{17}{33}\le S\le T\le\frac9{17}.
}
\tag{T3.1}
\]

At the lower endpoint,

\[
\frac{17}{33}-\frac12=\frac1{66}>0.
\]

Hence even on `S=17/33`, every giant prime is still polynomially larger than `sqrt N`. Thus for an `N`-scale additive summand it is automatically the unique largest prime factor, exactly as in G230's largest-first derivation. At the top endpoint the margin is even larger.

The second-toggle crossing prime is bounded at exponent `1-t`. On (T3.1),

\[
1-t\le\frac{16}{33}<\frac{17}{33},
\]

with strict fixed margin (and at `t=9/17`, `1-t=8/17`). Therefore the first giant crossing and the lower second-toggle anatomy remain disjoint at the endpoint; no equality-induced double counting appears.

The exact central packet remains

\[
\mathcal A=
\sum_{m_1,m_2\le R}\mu(m_1)\mu(m_2)
\sum_{p_i\ \mathrm{prime},\ p_im_i\asymp C_i}
\sum_{p_1m_1b+p_2m_2d=N}
(\log b)(\log d)W,
\tag{T3.2}
\]

with `C_i=N^{t_i+o(1)}`. No theorem has been used in this step.

## 4. Primitive phase descent is endpoint-stable

For distinct giant primes put

\[
c_1=p_1m_1,\quad c_2=p_2m_2,\quad g=(m_1,m_2),
\]

and write `m_1=ga`, `m_2=gc`. Exactly as in G239,

\[
(c_1,c_2)=g,
\]

and there are no solutions unless `g|N`. After division by `g` the primitive equation is

\[
q_1b+q_2d=n,
\qquad q_1=p_1a,\ q_2=p_2c,
\qquad(q_1,q_2)=1.
\]

For nonzero frequency, cancel the small phase gcds

\[
s_1=(nh,a),\qquad s_2=(nh,c),
\]

to obtain

\[
q_1'=p_1a/s_1,\qquad q_2'=p_2c/s_2.
\]

The exact G239 identity

\[
\frac{q_1'}{p_2}\frac{q_2'}{p_1}=\frac{ac}{s_1s_2}\ge1
\tag{T4.1}
\]

is purely arithmetic and remains valid at both endpoint exponents. It supplies the same two-orientation comparability repair; no continuity statement is involved.

Baker's lower comparability also remains far from its boundary. The worst exponent ratio in the closed rectangle is

\[
\frac ST\ge\frac{17/33}{9/17}=\frac{289}{297}>rac12.
\tag{T4.2}
\]

Thus all subpower phase-gcd/coprimality repairs remain absorbed by a fixed power margin.

## 5. Giant-prime exceptional cases remain power-negligible/no-solution

All G239 exceptions survive with explicit margins.

### Equal giant prime

If `p_1=p_2=p`, then `p|N`. The remaining scale is `N/p`, so throughout (T3.1)

\[
\ll N^{1-S+o(1)}\le N^{16/33+o(1)}=o(N/L).
\]

### Giant prime dividing `N` off diagonal

If `p_1|N`, reduction modulo `p_1` forces `p_1|d`. But

\[
d=N^{1-t_2+o(1)}<N^{t_1-o(1)}\asymp p_1
\]

because on the closed rectangle

\[
t_1+t_2-1\ge 2\cdot\frac{17}{33}-1=\frac1{33}>0.
\tag{T5.1}
\]

Hence there are no such central solutions for large `N`.

### Giant prime dividing a nonzero frequency

The material frequency exponent is `t_1+t_2-1`, while

\[
t_1-(t_1+t_2-1)=1-t_2\ge\frac8{17}>0.
\]

Thus `|h|<p_i` with fixed margin and a nonzero material frequency cannot contain a giant-prime factor.

## 6. Material-frequency length and Poisson prefactor have no endpoint transition

Let the opposite dense-variable length be

\[
D_-=N^{1-t_-+o(1)}.
\]

The material Fourier length is

\[
H\asymp\frac{q_+}{D_-}
=N^{t_++t_--1+o(1)}
\]

up to the already recorded subpower cofactors. On (T3.1),

\[
\frac1{33}\le t_++t_--1\le\frac1{17}.
\tag{T6.1}
\]

Therefore `H` is a genuine positive power throughout the **closed** rectangle. There is no short-frequency `H~1` transition at either collar.

The Poisson amplitude is `D_-/q_+=H^{-1}` at fixed-power scale, so restoring all material frequencies still gives exactly

\[
H^{-1}\cdot H=1
\tag{T6.2}
\]

at power level. Subpower cofactors, dyadic/smooth partitions and frequency truncations cost only `N^{o(1)}` / fixed logarithmic powers as before.

## 7. Corrected zero mode extends algebraically, including `K11`

The only delicate endpoint candidate is the corrected zero mode, because G240 originally stated uniformity on compact subsets of the open rectangle. Its **proof formulas**, however, have no endpoint singularity on (T3.1).

After giant-prime PNT, G240's coupled coefficient is

\[
\mathcal A_N(\lambda_1,\lambda_2)
=
\sum_{(m_1,m_2)\mid_N}
\frac{\mu(m_1)\mu(m_2)}{[m_1,m_2]}
\frac1{(\lambda_1+z_1)(\lambda_2+z_2)},
\]

where `z_i=log(R/m_i)=o(L)` and

\[
\lambda_i=\log(C_i u_i/R)=t_iL+o(L).
\]

On the closed rectangle,

\[
\lambda_i\ge (17/33+o(1))L,
\qquad
B_i/L=1-t_i+o(1)\in[8/17,16/33]+o(1).
\tag{T7.1}
\]

Thus every denominator remains uniformly comparable to `L`; the Taylor expansion in `z_i/L` is unchanged.

The Route100 kernels are independent of `t_i`. The corrected leading term remains the mixed product

\[
K_{11}=\mathfrak S(N)+O_A(L^{-A}),
\]

while `K00,K10,K01,K20,K02` remain no-residue/arbitrary-log small and higher mixed terms are bounded absolutely by powers of `log R=o(L^\epsilon)`.

Consequently the same algebra gives uniformly on (T3.1)

\[
\mathcal A_N(\lambda_1,\lambda_2)
=
\frac{\mathfrak S(N)}{\lambda_1^2\lambda_2^2}+o(L^{-4}),
\]

and hence

\[
Z_0(N)=N\mathfrak S(N)I_N+o(N/L^2),
\qquad I_N=O(L^{-2}).
\tag{T7.2}
\]

Therefore

\[
\boxed{Z_0(N)=o(N/L)}
\tag{T7.3}
\]

on both endpoint collars. This is a direct re-run of the displayed G240 estimates using the closed-rectangle lower bounds (T7.1), not an inference by continuity. The mixed `K11` residue is retained rather than accidentally erased.

For a fixed normalized profile the explicit coefficient

\[
\frac{(1-t_1)(1-t_2)}{t_1^2t_2^2}
\]

is finite and uniformly bounded on (T3.1), so no logarithmic transition loss appears there either.

## 8. Irving margins on legally transferred endpoint packets

Once (T3.2) is legal, no new reciprocal theorem is needed.

The hostile-certified hybrid exponents are

\[
J_1=\frac12T+\frac{11}{8}S,
\qquad
J_2=\frac76T+\frac23S.
\]

They are increasing in `S,T`, so on the closed rectangle

\[
J_1\le\frac{135}{136},
\qquad
J_2\le\frac{33}{34}.
\tag{T8.1}
\]

At the mixed lower/top endpoint,

\[
J_1(17/33,9/17)=\frac{397}{408},
\qquad
J_2(17/33,9/17)=\frac{3235}{3366}.
\]

Thus all `N^{o(1)}` restorations are swallowed by a fixed positive power margin even at the hostile top corner.

For the part on/below the old Baker frontier, direct Irving is an even cleaner uniform bridge. If

\[
T+\frac{11}{12}S\le1,
\]

then its dominant exponent obeys

\[
T+\frac9{10}S
=
\left(T+\frac{11}{12}S\right)-\frac S{60}
\le1-\frac{17}{1980}<1.
\tag{T8.2}
\]

Therefore the complete closed envelope can be covered without asking Baker itself to prove a little-o on its equality line:

- `T+11S/12 <= 1`: direct Irving has the uniform fixed margin (T8.2);
- `T+11S/12 >= 1`: the certified fixed-cofactor hybrid has (T8.1).

The source range for direct Irving is also uniform: `S/T>=289/297>2/3` and `S<=T`.

## 9. Exact rational margin sanity check

A dependency-free exact-rational calculation checked the endpoint margins used above. It returned:

- `(17/33,17/33)`: `H=1/33`, hybrid gaps `3/88` and `1/18`;
- `(17/33,9/17)`: `H=25/561`, hybrid gaps `11/408` and `131/3366`;
- `(9/17,9/17)`: `H=1/17`, hybrid gaps `1/136` and `1/34`;
- worst Baker lower-ratio margin: `289/297-1/2=281/594`.

This is corroboration only; all inequalities are displayed exactly above.

## 10. Blind provisional conclusion before G444

**PROVISIONAL VERDICT: PASS.**

Neither endpoint equality is already legally owned by an adjacent certified route, but the exact Route106 largest-first normalization, G239 primitive phase descent and exceptional-case treatment, material-frequency/prefactor ledger, subpower restoration, and corrected G240 mixed-`K11` zero mode all extend to

\[
\boxed{17/33\le S\le T\le9/17}
\]

with explicit fixed margins. No step requires continuity from the strict interior.

Combining direct Irving on/below the old Baker line with the hostile-certified fixed-cofactor hybrid on/above it gives `o(N/log N)` throughout that closed ordinary-central envelope.

This provisional conclusion will be frozen before any G444 output is read. After freezing, G444 will be unblinded and compared for PASS/FAIL/REPAIR.

Goldbach remains OPEN.

## 11. Unblinding comparison with G444

`PROVISIONAL.md` was frozen read-only before this comparison, with SHA-256

`620a8ae1d7865e6f8638359de55bdf5744a636456ead27c567eb6c2e02a4d1e7`.

Only after that freeze did G445 inspect `outputs/G444`. At unblinding time G444 contained `TRACE.md` (SHA-256 `ab0dcd8b49b102029184fb486fd7480594c5e8c80650118968a1182c5864ca3e`); no `RESULT.md` or `PROVISIONAL.md` was yet present. No synthesis file mentioning G444 existed.

### Comparison status: PASS

G444 independently reaches the same substantive conclusion:

1. neither `S=17/33` nor `T=9/17` is already owned by an adjacent certified complete route;
2. Route106 largest-first giant-prime/small-cofactor packetization is algebraically valid at both equalities;
3. the G239 primitive phase descent and two-orientation repair survive unchanged;
4. `H=N^{t_1+t_2-1+o(1)}` remains a positive fixed power (`1/33` through `1/17`) and the Poisson prefactor cancels the frequency count;
5. all giant-prime exceptional cases remain power-negligible or impossible;
6. the corrected G240 mixed `K11` zero mode remains `o(N/L)` on the closed endpoint rectangle;
7. the Irving margins remain fixed powers, so subpower/log restoration losses are absorbable.

There is no contradiction with the frozen G445 provisional verdict.

### Useful strengthening imported after the blind comparison

G444 makes two presentation points more explicit than the frozen G445 provisional:

- it models a literal logarithmic collar as
  `C_i=N^{t_i} L^{kappa_i}`, `|kappa_i|<=K`, and notes the same proof allows a **uniform** `exp(o(L))` multiplier;
- on the entire lower collar `S=17/33`, direct Irving alone remains power-saving up to `T=9/17`, with hardest dominant exponent
  \[
  D_2(9/17,17/33)=1857/1870<1,
  \]
  gap `13/1870`.

The frozen G445 provisional used direct Irving on/below the old Baker line and the certified hybrid on/above it. That split was already sufficient and correct; G444's lower-collar observation is a simplification/strengthening, **not a repair**.

G444 also gives an explicit legal partition convention: add an endpoint collar packet in `log C_i` and use a smooth partition of unity (or assign the unique half-open dyadic threshold bin to the collar). Because the transfer estimates are linear in the packet weight and uniform for fixed normalized profiles, overlap weights sum back exactly and create no half-weight or extra zero-mode main. This supplies a clean implementation of the partition assignment that G439 had deliberately left uncertified.

## 12. Final post-unblinding decision

**PASS, no REPAIR required.**

The final parent-facing statement should use the explicit collar interpretation: the already-closed strict ordinary-central Route115/119 region extends to fixed logarithmic (more generally uniformly subpower) packets on both boundary lines, hence to the closed exponent envelope

\[
17/33\le S\le T\le9/17.
\]

For `S=17/33`, direct Irving alone suffices; for `T=9/17` and the remaining exterior, the hostile-certified fixed-cofactor hybrid supplies the worst fixed exponent `135/136`; the corrected zero mode is `o(N/L)` everywhere.

Goldbach remains OPEN.
