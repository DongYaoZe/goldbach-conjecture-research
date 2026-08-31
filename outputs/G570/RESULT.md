# G570 RESULT — blind hostile audit of simultaneous conductor/determinant top-face partition

Date: 2026-08-31
Durable child: `goldbach-g570-260831`
Logical session: `s_f2456e135094a2a5cbb044ac`

## Verdict

\[
\boxed{\textbf{PASS}}
\]

G570 independently reconstructs the G564/Route245 simultaneous primitive-conductor / determinant-top-face transform under the required strict blind fence and finds the core algebra, normalization, masks, exponent ledger, and parent `(R,S,e)` corollary correct.

The hostile-certified statement is:

> After the exact numerator-gcd descent
> \[
> g=(h,q),\qquad q=gm,\qquad h=gh_0,
> \]
> the descended squarefree modulus `m` can be decomposed by its true primitive conductor `d` and inducing cofactor
> \[
> S=m/d
> \]
> **before** periodic Poisson in `h0`. The conductor coordinate and the determinant coordinate then coexist exactly. On the determinant top face
> \[
> \boxed{m\mid u\ell-N,}
> \]
> the primitive-conductor pieces form a positive partition of mass
> \[
> \boxed{
> w_m(d)=\frac{d\phi^*(d)}{\phi(m)^2},
> \qquad
> w_m(d)\ge0,
> \qquad
> \sum_{d\mid m}w_m(d)=1,
> }
> \]
> and
> \[
> \boxed{w_m(d)\ll S^{-2}N^{o(1)}.}
> \]

Consequently, on the principal numerator-gcd determinant face `g=1`, Route244's quotient and determinant-gcd decomposition may be intersected with this conductor partition without an illegal post-hoc product of norms:

\[
\boxed{
\mathfrak D^{\rm top}_{R,S,e}(N)
\ll
\frac{HQR}{eS^2}N^{o(1)}.
}
\tag{570.1}
\]

If

\[
R=QK^{-\sigma},\qquad S=K^\rho,\qquad e=K^\eta,
\]
then relative to the critical M1 scale `Q^2H`,

\[
\boxed{
\frac{\mathfrak D^{\rm top}_{R,S,e}}{Q^2H}
\ll
K^{-(\sigma+2\rho+\eta)}N^{o(1)}.
}
\tag{570.2}
\]

Thus the fixed-power-critical **principal top face** is confined to

\[
\boxed{
R=QK^{-o(1)},
\qquad
S=K^{o(1)},
\qquad
e=K^{o(1)}.
}
\tag{570.3}
\]

This is a genuine structural improvement, but it does **not** close M1. Proper Ramanujan faces remain signed, and the physical odd full-conductor face `S=1` carries order-one spectral mass. The high-R, near-full/full-conductor, small-e affine covariance remains open.

\[
\boxed{\text{M1 OPEN. Binary Goldbach OPEN.}}
\]

---

## 1. Blind protocol and source audit

Before freezing `PROVISIONAL.md`, G570 did not read:

- `outputs/G564/*`;
- Route245;
- Route246;
- Route247;
- any synthesis derived from G564.

The blind provisional was frozen read-only at SHA-256

`a3ed27c713f0c39740720fa393d404386305b463204d6f0a44f02045c03226d8`.

Blind-phase required/earlier-certified inputs included Route236, Route244, G545, G560, and the determinant ancestry G514/G533/Route238. G570 also read the primary Montgomery–Vaughan 1973 *The large sieve* PDF directly, SHA-256

`720058876b871e8d1fef22acb285550a227ae9e3b1bedaa042f6d62f3299e8b9`.

On p.132 Montgomery–Vaughan group characters induced by the same primitive character and record the exact induced-Gauss magnitude condition: if the physical modulus is the primitive conductor times a squarefree coprime quotient, then the Gauss magnitude squared equals the primitive conductor. The phase/orientation used below is proved directly by CRT, independently of G564.

Only after the provisional freeze were G564 and Routes245–247 read.

---

## 2. Exact numerator-gcd descent

On strict M1 the reciprocal kernel has

\[
\mu(q)e_q(Nh\bar u),
\qquad
q\asymp Q=N^{1/2},
\qquad
h\asymp H,
\qquad
u:=u=t_2pt_1\asymp QH,
\]

with `(u,q)=1` and the maintained root `(N,q)=1`.

Take the exact one-count gcd

\[
\boxed{g=(h,q),\qquad q=gm,\qquad h=gh_0.}
\tag{570.4}
\]

Because q is squarefree,

\[
(g,m)=1,\qquad(h_0,m)=1,
\]

and the phase descends exactly:

\[
\boxed{
 e_q(Nh\bar u)=e_m(Nh_0\bar u).
}
\tag{570.5}
\]

The physical Möbius sign remains

\[
\mu(q)=\mu(g)\mu(m).
\]

No cancellation in that sign is used in the new top-face saving.

---

## 3. Periodic Poisson keeps the determinant coordinate

For a separated smooth h-localizer `W`, with the reflected Fourier convention of G514,

\[
\widehat W^\sharp(\xi)=\widehat W(-\xi),
\]

one has the exact unit-restricted periodic Poisson formula

\[
\boxed{
\sum_{(h_0,m)=1}
W\!\left(\frac{gh_0}{H}\right)
 e_m(Nh_0\bar u)
=
\frac{H}{gm}
\sum_{\ell\in\mathbb Z}
\widehat W^\sharp\!\left(\frac{H\ell}{gm}\right)
 c_m(N-u\ell).
}
\tag{570.6}
\]

Since `gm=q~Q`, the dual length is

\[
|\ell|\ll Q/H
\]

uniformly in g.

For squarefree m,

\[
\boxed{
 c_m(v)=\sum_{t\mid(m,v)}t\mu(m/t)
 =\mu\!\left(\frac{m}{(m,v)}\right)\phi((m,v)).
}
\tag{570.7}
\]

Thus the determinant variable

\[
v=u\ell-N
\]

is retained exactly. The top Ramanujan face is

\[
\boxed{m\mid u\ell-N.}
\tag{570.8}
\]

Proper divisor faces remain and are important later.

---

## 4. Exact simultaneous conductor/Fourier transform

Write the descended squarefree modulus as

\[
m=dS,
\qquad(d,S)=1,
\]

where `psi mod d` is primitive and `chi_{psi,S}` is the character induced to m:

\[
\chi_{\psi,S}(n)=\psi(n)1_{(n,S)=1}.
\]

Direct CRT gives

\[
\boxed{
\tau_m(\chi_{\psi,S})
=\mu(S)\psi(S)\tau_d(\psi).
}
\tag{570.9}
\]

Hence, for squarefree m,

\[
\boxed{|\tau_m(\chi_{\psi,S})|^2=d.}
\tag{570.10}
\]

Let

\[
\Pi_d(C):=\sum_{\psi\bmod d}^{*}\psi(C),
\]

with the ordinary Dirichlet-character zero convention on nonunits. Carrying the conductor block through periodic Fourier gives the exact formula

\[
\boxed{
\widehat F_{g;m,d}(\ell;u)
=
\mu(g)\mu(d)
\frac{d\,c_S(\ell)}{\phi(m)}
\Pi_d(u\ell\bar N).
}
\tag{570.11}
\]

Summing the conductor blocks reconstructs the exact physical Ramanujan packet through

\[
\boxed{
\sum_{d\mid m}
\mu(d)d\,c_{m/d}(C)\Pi_d(C)
=
\mu(m)\phi(m)c_m(C-1),
}
\tag{570.12}
\]

where

\[
C\equiv u\ell\bar N\pmod m.
\]

This is valid on **all** residue classes, including nonunits.

A local proof suffices. For one prime `p|m`, the two conductor states contribute

\[
c_p(C)
\quad\text{and}\quad
-p\Pi_p(C).
\]

Their sum is exactly

\[
-(p-1)c_p(C-1)
\]

in each of the three cases `C=0`, `C=1`, and `C` a different unit. Multiplicativity gives (570.12).

Post-unblind, G570 independently checked (570.12) on **48,232** exact `(m,C)` cases with squarefree `m<=400`, including nonunit C. Every case passed.

---

## 5. Positive determinant-top-face conductor weights

On the top face (570.8),

\[
C=1\pmod m.
\]

Because `(N,m)=1` and `(u,m)=1`, the congruence also forces `(ell,m)=1`. Thus every unit/inverse and inducing-cofactor mask is automatic on this face.

Then

\[
c_S(\ell)=\mu(S),
\qquad
\Pi_d(1)=\phi^*(d),
\]

where `phi*(d)` is the number of primitive characters modulo d and `phi*(1)=1`. A conductor-d top-face slice has common physical sign `mu(q)` and positive magnitude proportional to

\[
\frac{d\phi^*(d)}{\phi(m)}.
\]

The exact normalization is

\[
\boxed{
\sum_{d\mid m}d\phi^*(d)=\phi(m)^2.
}
\tag{570.13}
\]

Therefore

\[
\boxed{
 w_m(d)=\frac{d\phi^*(d)}{\phi(m)^2}
}
\tag{570.14}
\]

satisfies

\[
\boxed{
 w_m(d)\ge0,
\qquad
\sum_{d\mid m}w_m(d)=1.
}
\tag{570.15}
\]

This is best described as an exact **convex spectral partition of the top-face mass**. It is not a claim that one physical tuple is assigned to one and only one conductor; rather, the conductor weights sum exactly to its original mass, so no multiplicity loss is introduced.

The physical `mu(q)` sign remains common to all slices. No Möbius cancellation is claimed after this positive decomposition.

---

## 6. Conductor 1, prime 2, and S^-2

For squarefree d,

\[
\phi^*(d)=\prod_{p\mid d}(p-2).
\tag{570.16}
\]

Hence:

- `phi*(1)=1`;
- `phi*(2)=0`;
- every squarefree conductor containing 2 has zero primitive-character count.

The conductor-one top-face weight is exactly

\[
\boxed{w_m(1)=\phi(m)^{-2}.}
\tag{570.17}
\]

Writing `m=dS`,

\[
 w_m(d)
=
\frac{d\phi^*(d)}{\phi(d)^2}\frac1{\phi(S)^2}.
\]

Since

\[
\frac{d\phi^*(d)}{\phi(d)^2}
=
\prod_{p\mid d}
\left(1-\frac1{(p-1)^2}\right)
\le1,
\]

one obtains the pointwise envelope

\[
\boxed{
 w_m(d)
\le\frac1{\phi(S)^2}
\ll S^{-2}N^{o(1)}.
}
\tag{570.18}
\]

On the actual M1 root, N is even and `(N,q)=1`, so physical q and all descended m are odd. The prime-2 edge is therefore absent physically, but the abstract squarefree identity handles it correctly.

---

## 7. Full-conductor hard witness

For physical odd m, the full primitive conductor `d=m`, `S=1` has

\[
\boxed{
 w_m(m)=
\prod_{p\mid m}
\left(1-\frac1{(p-1)^2}\right).
}
\tag{570.19}
\]

The infinite product over odd primes converges to a positive constant because

\[
\sum_p(p-1)^{-2}<\infty.
\]

Hence the finite products (570.19) have a uniform positive lower bound. In particular the full-conductor top face carries an order-one fraction of the top-face spectral mass.

For prime `m=p`,

\[
w_p(1)=\frac1{(p-1)^2},
\qquad
w_p(p)=\frac{p(p-2)}{(p-1)^2}=1+O(p^{-2}).
\]

So the hostile prime/full-conductor high-R packet survives almost unchanged. This is a concrete reason the new partition does not close M1.

---

## 8. Determinant mapping and R,S ledger

On the top face define

\[
a=\ell t_2,
\qquad
b=pt_1,
\qquad
r=\frac{u\ell-N}{m}.
\]

Then

\[
\boxed{ab-mr=N.}
\tag{570.20}
\]

The first-row scales are

\[
a\asymp Q/K,
\qquad
b\asymp QK.
\]

On the principal exact-g layer `g=1`, `m=q~Q`, `|r|<<Q`, so this is exactly the Route238/244 determinant coordinate. Route238 gives

\[
\mathfrak D_R\ll HQRN^{o(1)}.
\]

Using (570.18) pointwise and paying only divisor-function many conductor cofactors,

\[
\boxed{
\mathfrak D^{top}_{R,S}
\ll
HQR S^{-2}N^{o(1)}.
}
\tag{570.21}
\]

If

\[
R=N^\varrho,
\qquad
S=N^\sigma,
\]
then the relative N-exponent against `Q^2H` is

\[
\boxed{\varrho-\frac12-2\sigma.}
\tag{570.22}
\]

Equivalently, on a fixed-power K cell put

\[
R=QK^{-\alpha},
\qquad
S=K^\beta.
\]

Then

\[
\boxed{
\mathfrak D^{top}_{R,S}/(Q^2H)
\ll
K^{-(\alpha+2\beta)}N^{o(1)}.
}
\tag{570.23}
\]

Thus every fixed positive quotient deficit or fixed positive inducing-cofactor exponent is automatically subcritical.

---

## 9. Hostile certification of the parent `(R,S,e)` corollary

Route244/G560 gives the exact determinant gcd

\[
e=(a,r).
\]

Solvability forces

\[
e\mid N.
\]

On the top face `(N,m)=1`, so additionally

\[
\boxed{(e,m)=1.}
\tag{570.24}
\]

Thus no hidden prime can simultaneously sit in the determinant gcd and in `d` or `S`.

On a fixed e-layer Route244 gives physical mass

\[
\ll HQR/e.
\]

The e-layer is an exact disjoint gcd partition, while the conductor weights (570.14) are nonnegative scalar weights on the **same** physical top-face tuples. Therefore their intersection is legal before any new Cauchy step and gives

\[
\boxed{
\mathfrak D^{top}_{R,S,e}
\ll
\frac{HQR}{eS^2}N^{o(1)}.
}
\tag{570.25}
\]

No extra family power is restored.

Writing

\[
R=QK^{-\alpha},
\qquad
S=K^\beta,
\qquad
e=K^\gamma,
\]

gives

\[
\boxed{
\mathfrak D^{top}_{R,S,e}/(Q^2H)
\ll
K^{-(\alpha+2\beta+\gamma)}N^{o(1)}.
}
\tag{570.26}
\]

Hence Route245's parent candidate corollary is **PASS** on its stated principal-g scope.

---

## 10. Nonunit numerator restoration

For `g>1`, the determinant modulus after exact descent is

\[
\boxed{m=q/g\asymp Q/g,}
\tag{570.27}
\]

not the original q. Consequently

\[
|r|\ll Qg.
\]

This scope change is real and must be retained. G564 explicitly records it, and Route245 restricts its `R<=Q` joint critical-collar statement to `g=1`; therefore no repair is needed to the candidate as written.

For completeness, a direct dyadic exact-g restoration is safe. If `g~G`, `|r|~R`, and `e=(a,r)`, then for fixed `(g,a,r)` the reduced modulus m lies in one residue class modulo `a/e`. Since

\[
m\asymp Q/G,
\qquad
a\asymp Q/K,
\]

there are at most

\[
1+Ke/G
\]

possible m. Summing the exact a,r,g families and the top-face Poisson normalization gives

\[
\boxed{
\mathfrak D^{top}_{G,R,S,e}
\ll
HQR
\left(
\frac1{Ge}+\frac1{Ke^2}
\right)
S^{-2}N^{o(1)}.
}
\tag{570.28}
\]

In particular the weaker parent-shaped envelope

\[
\mathfrak D^{top}_{G,R,S,e}
\ll
HQR(eS^2)^{-1}N^{o(1)}
\]

is safe, although its R-range is larger on nonunit layers. G514 supplies the already-certified critical fallback for the complete nonunit family.

No nonunit layer is discarded and the fixed adversarial target N is never averaged.

---

## 11. Off-top Ramanujan faces

The positivity above is special to

\[
m\mid u\ell-N.
\]

Exact-g Poisson contains all proper divisor faces from (570.7). Away from the top face, the primitive-character projectors in (570.12) carry signs and their cancellation is essential. Therefore

\[
\boxed{
\text{the }S^{-2}\text{ positive partition is a top-face theorem only.}
}
\]

It must not be promoted to the whole exact-g Poisson packet.

G564 and Route245 state this guardrail correctly. These off-top faces remain under the existing Route236/G514 bookkeeping and are another reason no M1 closure follows.

---

## 12. Relation to Route236

Route236's linear low-conductor frontier is

\[
D_{lin}=(Q/H)^{2/3}.
\]

On an exact numerator-gcd layer material support gives

\[
g\le HN^{o(1)},
\qquad
m=q/g\gg Q/H\,N^{-o(1)}.
\]

On the hard top-face survivor `S=K^{o(1)}`,

\[
d=m/S,
\]

so

\[
\frac d{D_{lin}}
\gg
\frac{(Q/H)^{1/3}}{K^{o(1)}}.
\]

On every compact fixed-power M1 cell this is a fixed positive power. Thus the genuinely hard determinant-top-face survivor is automatically far above Route236's old low-conductor region. The two coordinates are not incompatible; the exact transform explains their separation.

---

## 13. Independent finite checks

Before unblinding, G570 checked every squarefree `m<=300` and every unit residue z:

- `sum_{d|m}d phi*(d)=phi(m)^2`;
- positivity of every `w_m(d)`;
- `w_m(d)<=1/phi(S)^2`;
- prime-2 zero conductor weight;
- the unit conductor/Ramanujan compatibility identity.

Unit compatibility samples: **19,138**, all exact PASS.

After unblinding, G570 independently checked the stronger all-residue G564 identity (570.12) on **48,232** exact cases with squarefree `m<=400`, including nonunits. All passed.

These finite checks are diagnostic; the proofs above are exact.

---

## 14. Post-unblind comparison and promotion consequence

Post-unblind source hashes:

- G564 RESULT — `8d28c64a94d0cac1706fcc5f007234a261d00749b9e266ed588964cafdccedab`;
- G564 TRACE — `b1ad9dad096e4ef93925c13d13f6801bd840ba6abef68e3cd74f250faddd06fd`;
- Route245 — `efa01759b660c2db5f58745af2fb721a1486f77f3077564822be535d707fc0ca`;
- Route246 — `ea43c694a2ad827b64ecf9e072eb228870f9394e07b60bae9c93247ccb0526ba`;
- Route247 — `cbc1e76c74621335d6f2c74d49bb5fd15135dd44d50e31714c45deca9aa6d422`.

The blind G570 derivation and G564 agree on all theorem-facing claims. G564's all-residue reconstruction (570.12) is a correct strengthening of the unit-frequency compatibility formula reached independently before unblinding.

The one provisional concern — that the principal `R<=Q` ledger might be overextended to nonunit `g>1` — is already handled correctly in G564/Route245. G564 records `m=q/g` and `r<<Qg`; Route245 states the joint `(R,S,e)` critical collar only on the principal numerator-gcd layer.

Therefore the final hostile classification is:

| item | G570 verdict |
|---|---|
| exact numerator-gcd descent | **PASS** |
| induced Gauss orientation/magnitude | **PASS** |
| all-residue conductor/Ramanujan compatibility | **PASS** |
| determinant top-face unit masks | **PASS** |
| positive weights `d phi*(d)/phi(m)^2` | **PASS** |
| `sum_d w=1` | **PASS** |
| conductor 1 | **PASS** |
| prime 2 | **PASS / physically absent on M1 root** |
| `S^-2` envelope | **PASS** |
| full-conductor hard witness | **PASS** |
| principal `R,S` exponent ledger | **PASS** |
| Route245 joint `(R,S,e)` corollary | **PASS** |
| nonunit-g scope | **PASS; changed R ceiling correctly retained** |
| off-top extension of positivity | **NO; correctly not claimed** |
| M1 closure | **NOT PROVED** |
| Goldbach | **OPEN** |

**Promotion recommendation:** Route245/G564 may be promoted from parent-checked candidate to **hostile-certified structural reduction**, including the stated principal-top-face `(R,S,e)` corollary.

The promoted result still leaves the near-full/full-conductor, high-R, small-e affine covariance and off-top signed faces open.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
