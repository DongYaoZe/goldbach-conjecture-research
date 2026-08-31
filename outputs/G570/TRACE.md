# G570 TRACE — blind hostile duplicate of G564 simultaneous conductor/determinant top-face partition

Date: 2026-08-31
Durable child: `goldbach-g570-260831`
Logical session: `s_f2456e135094a2a5cbb044ac`

## T0. Blind fence and scope

`tasks/G570.md` imposes a strict blind fence. Before freezing `PROVISIONAL.md`, G570 did **not** read:

- `outputs/G564/*`;
- Route245;
- Route246;
- Route247;
- any synthesis derived from G564.

Blind-phase permitted inputs actually read:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G570.md` — `93114f20549c9a30f8df0ac6949d16ee9d0d0bcbd04b187ca51e5d1e2b2fcaea`;
- Route236 — `323a04585bef8bf9891e0c295c712b2242c2bdf425124d9e5831aa6ab2c3de65`;
- Route238 — `f3115e779eb6b582dbe49cf7d201c880fa4447b4c8beacc4a2e2d487d10c9fda`;
- Route244 — `02bccfc0d6d082e06c55a4e7ad0debe6159d787e2c27cc91bc4f44001c4fe6d1`;
- G545 RESULT — `a22376b081aae2756c8645cad946b909deb9a2564def6fa4586683de0c318197`;
- G560 RESULT — `0328c4ce3030c1b6d6717d94553ca39a7745d7c96142e6fef66da15bb93194e9`;
- G514 RESULT — `3aae7cb86f0c85bcd28249205529c1bdaa50a2babacdade41e0d89230d279bb6`;
- G533 RESULT — `e6f8c0c2ac49a9360ae519d1eb8dca4a7ee4589abb7d59a432299657d832a1c3`;
- Montgomery–Vaughan, *The large sieve* (1973) local PDF — `720058876b871e8d1fef22acb285550a227ae9e3b1bedaa042f6d62f3299e8b9`.

The Montgomery–Vaughan primary PDF p.132 was read directly. It groups characters induced by the same primitive character and states that, if the physical modulus is `q=q* r`, then the induced Gauss magnitude is `|tau(chi)|^2=q*` exactly when the inducing quotient `r` is squarefree and coprime to the primitive conductor. The exact phase identity used below is re-proved directly by CRT, so no secondary source is required for its orientation.

Pre-write baseline: `outputs/G570` did not exist.

## T1. Certified physical scales and the exact numerator gcd

On strict M1 the maintained physical reciprocal kernel has the shape

\[
\mu(q)e_q(Nh\bar u),
\qquad q\asymp Q=N^{1/2},
\qquad h\asymp H,
\qquad u=t_2pt_1\asymp QH,
\]

with the inherited inverse support `(u,q)=1` and maintained root `(N,q)=1`. Since `N` is even, the physical squarefree `q` is automatically odd.

Take the **exact**, one-count numerator gcd

\[
g=(h,q),\qquad q=gm,\qquad h=gh_0.
\]

Because q is squarefree,

\[
(g,m)=1,\qquad (h_0,m)=1.
\]

The phase descends exactly:

\[
\boxed{
 e_q(Nh\bar u)=e_m(Nh_0\bar u).
}
\tag{570.1}
\]

The physical sign is retained:

\[
\mu(q)=\mu(g)\mu(m).
\]

No cancellation in `mu(g)` or `mu(m)` is used below.

## T2. Periodic Poisson with the determinant coordinate retained

Let `W` be one separated smooth h-localizer and use the reflected Fourier convention of G514,

\[
\widehat W^\sharp(\xi)=\widehat W(-\xi).
\]

For fixed exact `(g,m)` the unit-restricted h0 sum is

\[
\Sigma_{g,m}(u)
:=
\sum_{(h_0,m)=1}
W\!\left(\frac{gh_0}{H}\right)e_m(Nh_0\bar u).
\]

Poisson on the periodic function modulo m gives the exact identity

\[
\boxed{
\Sigma_{g,m}(u)
=
\frac{H}{gm}
\sum_{\ell\in\mathbb Z}
\widehat W^\sharp\!\left(\frac{H\ell}{gm}\right)
 c_m(N-u\ell),
}
\tag{570.2}
\]

where `c_m` is the Ramanujan sum. The equality

\[
c_m(N\bar u-\ell)=c_m(N-u\ell)
\]

uses that `u` is a unit modulo m.

Two consequences are crucial.

1. The dual length is
   \[
   |\ell|\ll gm/H\asymp Q/H
   \]
   independently of the exact numerator gcd g.
2. The fixed determinant coordinate is never averaged away:
   \[
   v:=u\ell-N.
   \]

For squarefree m,

\[
\boxed{
 c_m(v)=\sum_{t\mid(m,v)}t\,\mu(m/t)
 =\mu\!\left(\frac{m}{(m,v)}\right)\phi((m,v)).
}
\tag{570.3}
\]

Thus exact-g Poisson contains a family of signed determinant-divisor faces. The **top face** is

\[
\boxed{m\mid u\ell-N,}
\tag{570.4}
\]

and has Ramanujan coefficient `c_m(0)=phi(m)`. Proper divisor faces remain and must not be silently identified with the top face.

## T3. Exact conductor/Poisson compatibility identity

For a unit A modulo m,

\[
e_m(A\bar u)
=
\frac1{\phi(m)}
\sum_{\chi\bmod m}
\tau_m(\chi)\overline{\chi(A)}\chi(u).
\tag{570.5}
\]

Apply this with `A=Nh0`, then Poisson the factor `overline{chi(h0)}`. For an arbitrary dual integer ell define the generalized Gauss coefficient

\[
G_m(\bar\chi;-\ell)
:=
\sum_{x\bmod m}\bar\chi(x)e_m(-\ell x).
\]

Comparison with the direct Poisson formula (570.2) yields the exact all-frequency identity

\[
\boxed{
 c_m(N-u\ell)
=
\frac1{\phi(m)}
\sum_{\chi\bmod m}
\tau_m(\chi)
G_m(\bar\chi;-\ell)
\overline{\chi(N)}\chi(u).
}
\tag{570.6}
\]

This is the safest simultaneous conductor/determinant statement: it is valid before assuming the dual frequency is a unit.

If `(ell,m)=1`, then

\[
G_m(\bar\chi;-\ell)=\chi(-\ell)\tau_m(\bar\chi),
\]

and

\[
\tau_m(\chi)\tau_m(\bar\chi)=\chi(-1)|\tau_m(\chi)|^2.
\]

The two `chi(-1)` factors cancel, giving

\[
\boxed{
 c_m(N-u\ell)
=
\frac1{\phi(m)}
\sum_{\chi\bmod m}
|\tau_m(\chi)|^2
\chi(u\ell)\overline{\chi(N)}.
}
\tag{570.7}
\]

Since the top face (570.4) has `(N,m)=1` and `(u,m)=1`, it automatically forces `(ell,m)=1`. Hence (570.7) is fully legal on the determinant top face. The simpler positive formula must **not** be extended to nonunit ell without the generalized Gauss factor in (570.6).

## T4. True primitive conductor decomposition

Let m be squarefree and write

\[
m=dS,\qquad(d,S)=1,
\]

where psi modulo d is primitive and chi modulo m is the character induced from psi:

\[
\chi(n)=\psi(n)1_{(n,S)=1}.
\]

Direct CRT gives the exact induced Gauss identity

\[
\boxed{
\tau_m(\chi)
=\mu(S)\psi(S)\tau_d(\psi).
}
\tag{570.8}
\]

Indeed the d-factor is

\[
\sum_{a\bmod d}\psi(a)e_d(a\bar S)=\psi(S)\tau_d(\psi),
\]

and the S-factor is the Ramanujan sum `c_S(1)=mu(S)`.

Therefore, exactly as supported at the magnitude level by Montgomery–Vaughan p.132,

\[
\boxed{|\tau_m(\chi)|^2=d.}
\tag{570.9}
\]

Let `phi*(d)` denote the number of primitive characters modulo d, with `phi*(1)=1`. For squarefree d,

\[
\phi^*(d)=\prod_{p\mid d}(p-2).
\tag{570.10}
\]

In particular `phi*(2)=0`, and every squarefree conductor divisible by 2 has zero primitive-character count.

Grouping (570.7) by true primitive conductor gives, on unit ell,

\[
\boxed{
 c_m(N-u\ell)
=
\frac1{\phi(m)}
\sum_{d\mid m}d
\sum_{\psi\bmod d}^{*}
\psi(u\ell\bar N).
}
\tag{570.11}
\]

This is the blind G570 compatibility identity.

## T5. Determinant top-face positive weights

On the top face `m | u ell-N`, every primitive character in (570.11) takes value 1. Hence

\[
\phi(m)
=
\frac1{\phi(m)}
\sum_{d\mid m}d\phi^*(d),
\]

or equivalently

\[
\boxed{
\sum_{d\mid m}d\phi^*(d)=\phi(m)^2.
}
\tag{570.12}
\]

Define

\[
\boxed{
 w_m(d):=\frac{d\phi^*(d)}{\phi(m)^2},
\qquad d\mid m.
}
\tag{570.13}
\]

Then

\[
\boxed{
 w_m(d)\ge0,
\qquad
\sum_{d\mid m}w_m(d)=1.
}
\tag{570.14}
\]

Thus the determinant top-face Ramanujan mass is an **exact positive primitive-conductor partition**. The outer physical `mu(q)` remains common to every term; no Möbius cancellation is claimed after passing to this positive partition.

A second proof of (570.12) is local and handles p=2 transparently:

\[
1+p(p-2)=(p-1)^2
\]

for odd p, while for p=2

\[
1+2\phi^*(2)=1=\phi(2)^2.
\]

### Conductor 1

The principal/conductor-one weight is exactly

\[
\boxed{w_m(1)=\phi(m)^{-2}.}
\tag{570.15}
\]

This is extremely small when m is large.

### Prime 2

Abstractly, conductor d divisible by 2 has zero weight because `phi*(2)=0`; the factor 2 must lie in the inducing cofactor S. On the maintained physical M1 root, however, q is odd because N is even and `(N,q)=1`, so physical g,m,d,S are all odd and this edge case is absent. The formula remains correct if one embeds it in a more general squarefree modulus family.

## T6. Exact S^-2 envelope and a hard full-conductor witness

Write m=dS. Multiplicativity gives

\[
 w_m(d)
=
\frac{d\phi^*(d)}{\phi(d)^2}\cdot\frac1{\phi(S)^2}.
\]

For squarefree d,

\[
\frac{d\phi^*(d)}{\phi(d)^2}
=
\prod_{p\mid d}\left(1-\frac1{(p-1)^2}\right)
\le1.
\]

Therefore

\[
\boxed{
 w_m(d)
\le\frac1{\phi(S)^2}
\le S^{-2}N^{o(1)}.
}
\tag{570.16}
\]

This is a genuine pointwise envelope, not an average over m.

For physical odd m the full primitive-conductor face `d=m`, `S=1`, has

\[
\boxed{
 w_m(m)
=
\prod_{p\mid m}\left(1-\frac1{(p-1)^2}\right).
}
\tag{570.17}
\]

The infinite product over odd primes converges to a positive constant because `sum_p (p-1)^(-2)<infinity`. Hence every finite physical product (570.17) is bounded below by a fixed positive constant. **The S=1 full-conductor top face is therefore an order-one spectral-mass witness.** The S^-2 partition cannot by itself close M1.

## T7. Exact determinant mapping and principal R,S ledger

On the top face set

\[
a:=\ell t_2,\qquad b:=pt_1,
\qquad u=t_2pt_1,
\qquad r:=\frac{u\ell-N}{m}.
\]

Then

\[
\boxed{ab-mr=N.}
\tag{570.18}
\]

The physical scales are

\[
a\asymp Q/K,
\qquad b\asymp QK.
\]

On the principal exact-g face `g=1`, `m=q\asymp Q` and `|r|\ll Q`. Route238/244 gives the dyadic determinant count

\[
\mathfrak D_R\ll HQRN^{o(1)}.
\]

Refining every physical determinant point by the positive conductor cofactor S and using (570.16), with only divisor-function many possible S, gives

\[
\boxed{
\mathfrak D_{R,S}^{top}
\ll
\frac{HQR}{S^2}N^{o(1)}.
}
\tag{570.19}
\]

Relative to the critical M1 scale `Q^2H`,

\[
\boxed{
\frac{\mathfrak D_{R,S}^{top}}{Q^2H}
\ll
\frac{R}{QS^2}N^{o(1)}.
}
\tag{570.20}
\]

Two equivalent exponent ledgers are useful.

If

\[
R=N^\rho,\qquad S=N^\sigma,
\]
then the relative N-exponent is

\[
\boxed{\rho-\frac12-2\sigma.}
\tag{570.21}
\]

On a fixed-power K cell write instead

\[
R=QK^{-\varrho},\qquad S=K^\varsigma.
\]

Then

\[
\boxed{
\frac{\mathfrak D_{R,S}^{top}}{Q^2H}
\ll K^{-(\varrho+2\varsigma)}N^{o(1)}.
}
\tag{570.22}
\]

Thus every fixed positive quotient deficit or fixed positive inducing-cofactor exponent is subcritical. The only principal top-face fixed-power-critical collar is

\[
R=QK^{-o(1)},
\qquad S=K^{o(1)}.
\]

The literal hard witness `R~Q,S=1` remains.

## T8. Intersecting with determinant gcd e=(a,r)

Route244/G560 hostile-certified the exact determinant gcd

\[
e=(a,r).
\]

On the determinant surface e divides N. Since `(N,m)=1`, automatically

\[
\boxed{(e,m)=1,}
\tag{570.23}
\]

so e is also coprime to d and S. No hidden local collision occurs between the determinant gcd partition and the primitive-conductor partition.

On the principal g=1 face, Route244 gives physical point mass `QR/e` on a fixed e-layer, hence weighted mass `HQR/e`. Because `w_m(d)` is nonnegative pointwise and the e partition is an exact disjoint gcd partition, the two refinements can be intersected **before** any additional Cauchy step:

\[
\boxed{
\mathfrak D_{R,S,e}^{top}
\ll
\frac{HQR}{eS^2}N^{o(1)}.
}
\tag{570.24}
\]

This multiplication is legal; it is not a product of two unrelated positive norms.

If on a fixed-power K cell

\[
e=K^\eta,
\]
then

\[
\boxed{
\frac{\mathfrak D_{R,S,e}^{top}}{Q^2H}
\ll
K^{-(\varrho+2\varsigma+\eta)}N^{o(1)}.
}
\tag{570.25}
\]

Hence the principal determinant top-face joint critical core has simultaneously

\[
R=QK^{-o(1)},\qquad S=K^{o(1)},\qquad e=K^{o(1)}.
\]

This is a structural compression, not an M1 closure.

## T9. Nonunit exact-g restoration

For `g>1`, the top-face determinant modulus is the **reduced modulus**

\[
m=q/g\asymp Q/G,
\]

not the original physical q. The quotient can therefore extend to

\[
|r|\ll QG.
\]

This is the main scope guardrail: one must not silently reuse the principal statement `R<=Q` on all exact numerator-gcd layers.

Nevertheless the positive S-partition survives exactly. A direct fixed-g/e lattice count gives a safe restoration.

Take `g~G`, `m~Q/G`, `a~A=Q/K`, `|r|~R`, and `e=(a,r)`. For fixed `(g,a,r)`, m lies in one residue class modulo `a/e`, so the number of m is

\[
\ll 1+\frac{Q/G}{A/e}
=1+\frac{Ke}{G}.
\]

There are `O(A/e)` possible a and `O(R/e)` possible r. The top-face Poisson coefficient is at most `H/G`, and there are `O(G)` possible g in a dyadic G-block. Thus

\[
\boxed{
\mathfrak D_{G,R,S,e}^{top}
\ll
HQR\left(\frac1{Ge}+\frac1{Ke^2}\right)S^{-2}N^{o(1)}.
}
\tag{570.26}
\]

In particular the weaker parent-shaped estimate

\[
\boxed{
\mathfrak D_{G,R,S,e}^{top}
\ll
\frac{HQR}{eS^2}N^{o(1)}
}
\tag{570.27}
\]

is safe on every exact-g block. What changes is the allowed R ceiling. For large g, (570.27) need not itself be subcritical because `R` can exceed Q.

The already-certified G514 divisor-switch gives an independent critical fallback `Q^2H N^{o(1)}` for the complete nonunit family. Hence no nonunit layer becomes supercritical merely because (570.27) is crude, but neither can the principal R-ledger be promoted unchanged to all g.

## T10. Lower Ramanujan faces are not deleted by top-face positivity

Equation (570.3) is an exact warning. Exact-g Poisson gives all divisor faces

\[
t\mid(m,u\ell-N),\qquad t\mid m,
\]

with signed coefficient `t mu(m/t)`. The top face `t=m` is only one face.

The positive weights (570.13) arise because on the top face every unit character ratio equals 1. On a proper face, the primitive-character phases in (570.11) are not all 1; the corresponding kernel is signed. Therefore the S^-2 top-face envelope cannot be advertised as a positive partition of the **whole** exact-g Poisson packet.

This is not a flaw in the top-face theorem. It is a scope boundary and one reason no M1 closure follows.

## T11. Exact finite diagnostics

A task-run Python diagnostic, written only to the Local Shell temporary control directory (not the Goldbach workspace), checked every squarefree `m<=300`:

- `sum_{d|m} d phi*(d)=phi(m)^2` exactly;
- positivity of all `w_m(d)`;
- `w_m(d)<=1/phi(S)^2` for `S=m/d`;
- `phi*(d)=0` for squarefree even `d>1`;
- the unit compatibility identity
  \[
  c_m(1-z)=\phi(m)^{-1}\sum_{d|m}d\sum_{\psi\bmod d}^{*}\psi(z)
  \]
  for every unit z modulo m.

Total unit compatibility samples checked: `19138`. All passed exactly with rational/integer arithmetic.

Representative weights:

- `m=3`: `(d,S,w)=(1,3,1/4),(3,1,3/4)`;
- `m=15`: `1/64,3/64,15/64,45/64` over `d=1,3,5,15`;
- `m=30`: only odd conductors survive; the weights are the same `1/64,3/64,15/64,45/64` over `d=1,3,5,15`, with 2 forced into S.

Finite checks validate algebra only; the proof above is exact and infinite.

## T12. Blind provisional classification

Before seeing G564/Route245–247, G570's independent classification is:

1. **Simultaneous conductor/determinant top-face compatibility: PASS.** Equations (570.6), (570.7), and (570.11) give the exact interface; the simple primitive-conductor kernel is restricted to unit ell, which is automatic on the top face.
2. **Positive weights and S^-2 envelope: PASS.** Equations (570.13)–(570.17) are exact, including conductor 1 and prime 2.
3. **Principal Route244 joint `(R,S,e)` corollary: PASS.** The exact bound is (570.24); in K-exponents the gain is `varrho+2 varsigma+eta`.
4. **Full nonunit extension of the numerical inequality `HQR/(eS^2)`: PASS as a safe upper bound, with a scope repair.** The determinant modulus is m=q/g and `R` may be as large as `Qg`; the principal `R<=Q` ledger must not be copied to all g. Equation (570.26) is the repaired exact-g count, with G514 as the critical fallback.
5. **Whole-packet or M1 closure from this partition: FAIL / not claimed by G570.** Proper Ramanujan faces remain, and even on the top face the physical odd full-conductor component `S=1,e=1,R~Q` has order-one spectral mass and remains critical.

Therefore the strongest blind conclusion is **PASS for the top-face core, PASS/REPAIR for the exact scope of the joint corollary, and M1/Goldbach OPEN**.

## T13. Post-provisional unblinding and hostile comparison

`PROVISIONAL.md` was frozen read-only at SHA-256 `a3ed27c713f0c39740720fa393d404386305b463204d6f0a44f02045c03226d8` before this phase. Only afterward were the forbidden duplicate/candidate materials read.

Post-unblind hashes:

- G564 RESULT — `8d28c64a94d0cac1706fcc5f007234a261d00749b9e266ed588964cafdccedab`;
- G564 TRACE — `b1ad9dad096e4ef93925c13d13f6801bd840ba6abef68e3cd74f250faddd06fd`;
- Route245 — `efa01759b660c2db5f58745af2fb721a1486f77f3077564822be535d707fc0ca`;
- Route246 — `ea43c694a2ad827b64ecf9e072eb228870f9394e07b60bae9c93247ccb0526ba`;
- Route247 — `cbc1e76c74621335d6f2c74d49bb5fd15135dd44d50e31714c45deca9aa6d422`.

### Agreement with the blind derivation

G564 and G570 independently agree on every theorem-facing point:

1. exact one-count numerator gcd `g=(h,q)`, `q=gm`, `h=gh0` before any conductor decomposition;
2. descended phase `e_m(N h0 \bar u)` and dual length `Q/H` independent of g;
3. true primitive conductor `m=dS` and the exact induced Gauss orientation;
4. determinant top face `m | u ell-N`;
5. positive weights `w_m(d)=d phi*(d)/phi(m)^2`;
6. positivity, exact total mass one, conductor-one and prime-2 behavior;
7. pointwise `S^-2 N^o(1)` envelope;
8. principal top-face bound `H Q R S^-2` and fixed-power gain `sigma+2 rho`;
9. preservation of nonunit numerator layers with reduced determinant modulus `m=q/g` and quotient ceiling `O(Qg)`;
10. off-top Ramanujan faces are signed and receive no positive `S^-2` promotion;
11. prime/full-conductor high-R packet remains a hard witness, so M1 stays open.

### G564's stronger all-residue identity also passes

G564 writes the conductor block Fourier coefficient in the stronger form

`Fhat_{g;m,d}(ell;u) = mu(g) mu(d) d c_S(ell) Pi_d(u ell N^{-1}) / phi(m)`

and the exact all-residue reconstruction

`sum_{d|m} mu(d) d c_{m/d}(C) Pi_d(C) = mu(m) phi(m) c_m(C-1)`.

This is consistent with G570's generalized-Gauss identity and strictly strengthens the unit-frequency specialization recorded before unblinding. G570 independently checked the all-residue identity on **48,232** `(m,C)` cases for squarefree `m<=400`, including nonunit C; every case passed exactly.

The local proof is also complete: at one prime p the two conductor states are `c_p(C)` and `-p Pi_p(C)`, whose sum is `-(p-1)c_p(C-1)` in all three cases `C=0`, `C=1`, and `C` a different unit.

### Route245 determinant-gcd corollary

The provisional scope concern is resolved in Route245 itself: the parent states the `R<=Q` joint `(R,S,e)` collar only on the **principal numerator-gcd layer g=1**. It does not copy that R-ceiling to nonunit layers.

On this principal top face the corollary is rigorous. Route244's exact gcd layer `e=(a,r)` has mass `HQR/e`; the conductor weights are nonnegative pointwise on the same physical tuple and sum to one. Also `e|N` while `(N,m)=1`, hence `(e,m)=1`; no hidden local collision with `d` or `S` occurs. Therefore

`D_top(R,S,e) << H Q R / (e S^2) * N^o(1)`

with no extra family power. This is an exact intersection of one disjoint gcd partition with one convex spectral partition, not multiplication of unrelated post-Cauchy norms.

### Final hostile classification after comparison

- **G564 core:** PASS.
- **Route245 top-face theorem:** PASS; eligible for hostile promotion.
- **Route245 parent joint `(R,S,e)` corollary:** PASS on its stated principal-g scope.
- **Nonunit exact-g extension:** G564 correctly records the changed modulus/quotient geometry; no repair needed.
- **M1 closure:** NOT PROVED. Proper Ramanujan faces and the near-full/full-conductor, high-R, small-e affine packet remain.

The only terminology clarification is that the conductor weights form an exact **convex spectral partition of mass**, not a disjoint choice of one conductor per physical tuple. Because the weights sum to one, this creates no multiplicity loss and does not change any theorem statement.

## T14. Finalization evidence

- Final hostile classification: **PASS** for G564 core and the Route245 principal-top-face (R,S,e) corollary; M1 and Goldbach remain open.
- Blind PROVISIONAL.md remains frozen/read-only at SHA-256 3ed27c713f0c39740720fa393d404386305b463204d6f0a44f02045c03226d8.
- Final RESULT.md frozen/read-only at SHA-256 $rh.
- RESULT.sha256 records that exact digest.
- outputs/G570 is the only Goldbach-workspace write target used by this child. Pre-write baseline was absent.
- No Lean/lake and no push were run.

## T15. Final verification correction

The earlier PowerShell attempt to create `RESULT.sha256` failed only because of a `Set-Content` argument-parsing/path error; it did **not** modify frozen `RESULT.md`. The required hash file was then created directly with Local Shell file-write and verified.

Final verification:

- `RESULT.md` SHA-256: `e42a358536874adc9b2a914c094aaa730666c665b0aef7231d2d3f2ba3e18e10`; read-only `True`.
- `PROVISIONAL.md` SHA-256: `a3ed27c713f0c39740720fa393d404386305b463204d6f0a44f02045c03226d8`; read-only `True`.
- `RESULT.sha256` contains exactly the frozen RESULT digest and matches it.
- Secret scan over `outputs/G570/*`: **clean, zero findings**.
- Final output file count: exactly four (`PROVISIONAL.md`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`).
- Scope-restricted Git status: only `?? outputs/G570/`.
- No Lean/lake and no push were run.
