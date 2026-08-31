# G578 TRACE — blind hostile duplicate of G569 close-product/lcm transform

Date: 2026-08-31  
Durable child: `goldbach-g578-260831`  
Logical session: `s_c3089db3e465ba148b2e431e`

## 0. Protocol and blind fence

Task packet SHA-256:

`b00d40fecc36d50af41edcf8b2d5f88148ab3eb5f1a9900c806cf2378e47ca27`

Protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

The durable dispatch for this wave is `goldbach-g578-260831` (the older `-260830` name was not registered). A fresh Goal-mode Local Shell session was started and bound before substantive work.

Strict blindness was obeyed. Before freezing `PROVISIONAL.md` I read:

- `00_RESEARCH_PROTOCOL.md`;
- `synthesis/PARENT_ROUTE_214_candidate_I30_joint_fourier_extension.md`, SHA-256 `149164b55f18c343db7a287bc6040cc3d73e5c829d39a7628a43903b9d34194f`;
- `outputs/G501/RESULT.md`, SHA-256 `0273e0ffc5aba86f29a02469319c53519c796c349a4f13c2abc8295562797ddf`;
- `outputs/G501/TRACE.md`, SHA-256 `b5849c47d46cb68da290915c1be1f4a6367e15ccfbb74fff850f28bbf12c0816`.

I did **not** read `outputs/G569/*`, Route246/247 material derived from it, or Route241 before the provisional freeze.

No new external theorem is used positively in the G578 component proof. The only analytic starting interface imported is the already hostile-certified Route214/G501 transformed Type-II packet. The close-product estimate, gcd counting, lcm reciprocity, smooth completion coordinate, and CRT factorization are proved directly here.

## 1. Independent transformed Type-II second moment

Route214/G501 certifies that after the no-residue-split cofactor Fourier step, modulus-level absolute value, and legal transformed-modulus enlargement, the central balanced Type-II packet may be written at power scale as

\[
W_C(A)=\sum_{l\sim P^{1/2}}\sum_{m\sim P^{1/2}}
\alpha_l\beta_m e_C(A\overline{lm}),
\qquad C\asymp Q_*=P N^{o(1)},
\]

with fixed divisor-bounded coefficient arrays independent of `C` and with all inherited short/dyadic/localizer factors contributing only `N^{o(1)}` on the mesoscopic I30 central packet.

Group by the product

\[
n=lm,
\qquad
\gamma_n=\sum_{lm=n}\alpha_l\beta_m.
\]

Because the factors live in fixed dyadic windows and the original arrays are divisor-bounded,

\[
|\gamma_n|\le \tau(n)^{O(1)}=P^{o(1)},
\qquad
\sum_{n\asymp P}|\gamma_n|^2\ll P^{1+o(1)}.
\]

This grouping is legal even though the original product representation is not unique. It absorbs all representation multiplicity into a divisor factor and does not manufacture a sign or assume any cross-coprimality.

The positive second moment is

\[
\mathcal M(P;A)
=\sum_{C\asymp Q_*}
\left|\sum_{n\asymp P}\gamma_n e_C(A\bar n)W_C(n)\right|^2.
\]

If one instead starts from the first-moment modulus sum, the outer Cauchy relation is

\[
T^2\le Q_*\mathcal M.
\]

The critical Route214/G501 balanced branch corresponds to the `P^{15/8+o(1)}` first-moment scale, equivalently the `P^{11/4+o(1)}` second-moment target.

A crucial interface point is that `C` is the **dense enlarged transformed modulus family**. Completing the original sparse physical prime/semiprime moduli directly would be illegal. G578 does not reopen or weaken the Route214/G501 enlargement gate.

## 2. Exact diagonal

For `n_1=n_2`, the phase difference vanishes identically. Hence

\[
\mathcal M_{\rm diag}
\ll Q_*\sum_{n\asymp P}|\gamma_n|^2
\ll P^{2+o(1)}.
\]

Under the outer Cauchy relation,

\[
T_{\rm diag}\ll P^{3/2+o(1)},
\]

well below `P^{15/8}`. The exact product diagonal is therefore removed unconditionally and kept out of all lcm-reciprocity formulas.

## 3. Independent close-product deletion

Let

\[
D=P^{3/4-\eta},
\qquad \eta>0\text{ fixed}.
\]

The number of ordered integer pairs `n_1,n_2\asymp P` with

\[
0<|n_1-n_2|\le D
\]

is `O(PD)`. The grouped Type-II multiplicities cost only `P^{o(1)}`. Paying the complete transformed modulus interval trivially therefore gives

\[
\mathcal M_{\rm close}
\ll Q_*\,P D\,P^{o(1)}
= P^{11/4-\eta+o(1)}.
\]

Equivalently, after the outer Cauchy step,

\[
T_{\rm close}
\ll P^{15/8-\eta/2+o(1)}.
\]

Thus the close-product off-diagonal has a genuine fixed `P^{-eta/2}` improvement over the critical Route214 first-moment branch. Since `P=N^{alpha+o(1)}` with fixed positive `alpha` in I30, inherited subpower localizers cannot consume this saving.

### 3.1 gcd-stratified check of the same count

Let

\[
g=(n_1,n_2),\quad n_1=ga,\quad n_2=gb,\quad(a,b)=1.
\]

For fixed `g`, the close constraint is `0<|a-b|<=D/g`, with `a,b\asymp P/g`, so the number of pairs is

\[
O\!\left(\frac Pg\left(1+\frac Dg\right)\right).
\]

Summing over `g` yields

\[
O(P\log P+PD)=PD\,P^{o(1)}.
\]

Therefore no hidden internal cross-product gcd family overturns the close-product bound.

## 4. Internal factor gcd boundary

Now dyadically impose

\[
(l,m)\asymp H.
\]

Writing `l=hl'`, `m=hm'`, the number of balanced `(l,m)` pairs in a dyadic `h\asymp H` block is

\[
\ll P^{1+o(1)}H^{-1}.
\]

For the two sides of the opened second moment, blocks `H_1,H_2` therefore have at most

\[
P^{2+o(1)}(H_1H_2)^{-1}
\]

factor quadruples. Paying the `C\asymp P` family trivially gives

\[
\boxed{
\mathcal M(H_1,H_2)\ll P^{3+o(1)}(H_1H_2)^{-1}.
}
\]

Hence `H_1H_2>=P^{1/4+eta}` is already below `P^{11/4}` by a fixed power. The residual central wall `H_i<=P^{1/8+o(1)}` is exactly the elementary-counting boundary; it is not removed by G578.

## 5. Cross-product gcd boundary

Let

\[
g=(n_1,n_2)\asymp G.
\]

Elementary counting alone gives

\[
\#\{(n_1,n_2): (n_1,n_2)\asymp G\}
\ll P^{2+o(1)}G^{-1},
\]

and therefore

\[
\mathcal M_G\ll P^{3+o(1)}G^{-1}.
\]

At `G=P^{1/6}` this is

\[
P^{17/6+o(1)}=P^{11/4+1/12+o(1)},
\]

so pure counting still misses the target by `P^{1/12}`. This is why G578 does not infer the `1/6` cross-gcd restriction from the close-product lemma.

Only **after** the blind provisional was frozen, Route241 was read as context. It is hostile-certified and gives the stronger off-diagonal estimate

\[
\mathcal M_G^{off}\ll P^{3+o(1)}G^{-3/2},
\]

which deletes fixed-margin `G>=P^{1/6+epsilon}`. G578 does not use that theorem in the proof of the close-product deletion.

## 6. Exact lcm reciprocity

For the remaining off-diagonal set

\[
g=(n_1,n_2),\qquad n_1=ga,\quad n_2=gb,\quad(a,b)=1,
\]

put

\[
L=[n_1,n_2]=gab.
\]

On the inverse support `(C,n_1n_2)=1`, direct modular algebra gives

\[
\bar n_1-\bar n_2
\equiv (b-a)\bar L\pmod C.
\]

Indeed

\[
\bar n_1-\bar n_2
\equiv(n_2-n_1)\overline{n_1n_2}
=g(b-a)\overline{g^2ab}
=(b-a)\overline{gab}.
\]

The elementary additive-reciprocity congruence

\[
\frac{\bar L}{C}+\frac{\bar C}{L}
\equiv \frac1{CL}\pmod1
\]

then yields

\[
\boxed{
 e_C(A\overline{n_1})\overline{e_C(A\overline{n_2})}
 =e\!\left(\frac{A(b-a)}{CL}\right)
 e_L\!\left(A(a-b)\bar C\right).
}
\]

Only `(C,L)=1` is required. No condition `(A,L)=1` is imposed.

Also, since `(a,b)=1`,

\[
\boxed{(a-b,ab)=1.}
\]

Therefore any nonprimitive numerator in the completed Kloosterman sum comes from the inherited packet numerator `A`, not from the product difference itself.

## 7. Smooth completion and exact dual length

The reciprocity factor

\[
e\!\left(\frac{A(b-a)}{CL}\right)
\]

is retained inside the smooth transformed-modulus weight. Since `n_i\asymp P`,

\[
\frac{|b-a|}{L}\ll \frac1P.
\]

The Route214/G501 conductor ledger gives `|A|<=P^{2+o(1)}` on material frequencies. Thus on `C\asymp Q_*=P N^{o(1)}` the phase and every fixed derivative in normalized `C/Q_*` coordinates are `N^{o(1)}`. It does not change the power-scale Fourier support.

Poisson/discrete completion on unit residue classes modulo `L` gives, for a smooth weight `Psi`,

\[
\sum_{(C,L)=1}\Psi(C/Q_*)e_L(B\bar C)
=\frac{Q_*}{L}\sum_{k\in\mathbb Z}
\widehat\Psi(kQ_*/L)S(B,k;L),
\]

up to the harmless sign convention in `k` and the incorporated reciprocity phase. Therefore

\[
\boxed{|k|\ll (L/Q_*)N^{o(1)}=(L/P)N^{o(1)}.}
\]

For a dyadic cross gcd `G`, `L\asymp P^2/G`, so the dual length is `P/G` at power scale.

No analytic bound for the resulting Kloosterman family is used in the G578 component theorem.

## 8. Primitive cross-gcd face g=1 and exact double-Kloosterman factorization

Use the convention

\[
S(m,k;c)=\sum_{x\bmod c}^{*}e_c(m\bar x+kx).
\]

When `g=1`, `L=ab` with `(a,b)=1`. CRT decomposes `e_{ab}` into its `a` and `b` components. For

\[
m=A(a-b),
\]

one has modulo `a`

\[
m\bar b\equiv-A,
\]

and modulo `b`

\[
m\bar a\equiv A.
\]

Hence exactly

\[
\boxed{
S(A(a-b),k;ab)
=S(-A,k\bar b;a)S(A,k\bar a;b).
}
\]

This factorization is purely CRT algebra and remains valid when `A` is a nonunit modulo `a`, modulo `b`, or both. Any later square-root bound must retain the appropriate `(A,k,a)` and `(A,k,b)` gcd factors rather than silently invoking a primitive-numerator form.

For `g>1`, lcm completion remains exact with modulus `L=gab`, but G578 does not assert a two-factor CRT split because `g` need not be pairwise coprime to `a` and `b`.

## 9. Cross-gcd/product-representation bookkeeping

Grouping `(l,m)` by `n=lm` is only a coefficient compression for the close-pair count and lcm arithmetic. It costs divisor multiplicity and does not assume one-count factorization of `n`.

On the `g=1` face, `(n_1,n_2)=1` implies every divisor of any representation of `n_1` is coprime to every divisor of any representation of `n_2`; there is no hidden cross-representation gcd restoration in the CRT factorization.

On `g>1`, cross-gcd patterns among the original Type-II factors are absorbed into the explicit `g` sector and divisor-bounded product coefficients. No pairwise coprimality beyond `(a,b)=1` is claimed.

## 10. Exact diagnostics performed before unblinding

A dependency-free Python diagnostic checked:

- 2,136 random exact instances of
  `inv(n1,C)-inv(n2,C) == (b-a)inv(L,C) mod C` and additive reciprocity;
- 43,680 exact CRT Kloosterman factorizations for coprime `a,b`, including `A=0` and many nonunit `A` values;
- finite close-pair counts against the `2PD` bound.

All checks passed. These are diagnostics only; the proofs are the algebra/counting arguments above.

## 11. Provisional freeze and post-freeze comparison

Before reading G569, Route241, or Route246/247, `outputs/G578/PROVISIONAL.md` was written, marked read-only, and hashed:

`5f420274c6a1940865526d0c75620bf98eb70969ebba7742b49c5dd5a99d07d3`.

Blind verdict: **PASS**.

After the freeze I read:

- `outputs/G569/RESULT.md`, SHA-256 `14c5077898b937a5e4cbc6d6aeae97803836c35382ff5975b5a32f8c72886ad4`;
- `outputs/G569/TRACE.md`, SHA-256 `ed66a1bd7b64f77dbc954307dc592dddb885e9c3c7b2ab3c7e59ee5463195a38`;
- Route241, SHA-256 `c0d047075cf4aee4b0636087eeff1372b9d23a456d3ff62f4377d450e1799fa5`;
- Route246, SHA-256 `ea43c694a2ad827b64ecf9e072eb228870f9394e07b60bae9c93247ccb0526ba`;
- Route247, SHA-256 `cbc1e76c74621335d6f2c74d49bb5fd15135dd44d50e31714c45deca9aa6d422`.

G569 agrees point-for-point with the independently frozen result:

1. same grouped product coefficient and divisor-multiplicity ledger;
2. same exact diagonal `P^{2+o(1)}`;
3. same close-product bound `P^{11/4-eta+o(1)}`;
4. same `P^{1/8}` internal-gcd elementary boundary;
5. same failure of elementary cross-gcd counting at `P^{1/6}` by exactly `P^{1/12}`;
6. same exact lcm `L=gab` reciprocity;
7. same `L/P` completion dual length up to subpower localizers;
8. same `(a-b,ab)=1` observation;
9. same `g=1` double-Kloosterman CRT factorization;
10. same requirement to retain nonunit `A` gcds and smooth factors;
11. same component-only scope: far-product/small-cross-gcd central core remains open.

No repair to G569 is required.

## 12. Final classification

- Close-product off-diagonal deletion: **proved_lemma / PASS**.
- Exact product diagonal deletion: **proved_lemma / PASS**.
- Internal-gcd `1/8` boundary: **proved counting calibration**.
- Elementary cross-gcd `1/6` insufficiency: **proved negative calibration**.
- Route241 large-cross-gcd deletion: **hostile-certified literature/project input read only after provisional; contextual, not used to prove the close lemma**.
- lcm reciprocity and smooth completion coordinate: **proved algebraic transform**.
- primitive `g=1` CRT double-Kloosterman factorization: **proved algebraic transform**.
- Fixed-power far-product small-cross-gcd Kloosterman average: **open**.
- Whole balanced I30: **open**.
- Binary Goldbach: **OPEN**.

No Lean/lake. No push.
