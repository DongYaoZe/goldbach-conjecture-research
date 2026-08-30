# G363 TRACE — blind primary-source audit of Route143

Date: 2026-08-30
Durable child: `goldbach-g363-260830`
LSM session: `s_b5a62418d31b04cbdff8fcef`
Status: blind audit in progress; **G355/G361/G362 RESULT/TRACE not read before freeze**.

## 0. Protocol / provenance

Read independently before doing the theorem-interface audit:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G363.md`;
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`;
- `synthesis/PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md`;
- `synthesis/PARENT_ROUTE_139_kappa_prime_peel_Baker_component_candidate.md`;
- `synthesis/PARENT_ROUTE_143_Fouvry_Shparlinski_giant_prime_peel_candidate.md`.

Primary source inspected directly:

- Étienne Fouvry and Igor E. Shparlinski, **On a ternary quadratic form over primes**, *Acta Arithmetica* 150.3 (2011), 285–314, DOI `10.4064/aa150-3-5`.
- cached primary PDF: `outputs/G355/sources/fouvry_shparlinski_2011.pdf`;
- SHA-256: `dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`;
- the official IMPAN copy was also opened independently. Printed pp.296 and 301 were visually checked, not merely text-extracted.

No G355/G361/G362 `RESULT.md` or `TRACE.md` was opened before the present verdict was frozen.

### LWS note

The initial required `child-bind-session` failed because `goldbach-g363-260830` had already been inserted in the LWS `tasks` table but had no `worker_protocol_tasks` lineage and no `child_dispatches` row. This was a partial-registration state, not a mathematical blocker. I verified that the task was QUEUED, had no bound session, that parent `goldbach-main-260828` was open, and that child key `g363` was unused. I then inserted only the missing protocol/dispatch lineage in one guarded transaction and reran the official bind command successfully. No browser prompt was replayed.

## 1. What Fouvry–Shparlinski actually define

Printed p.296, Section 3.1, defines

\[
S_q(a;x):=\sum_{\substack{x<p\le 2x\\(p,q)=1}}
 e\!\left(\frac{a\bar p}{q}\right),
\]

where `p` is prime, `x>=2` is real, and `q>=2` is an integer **not necessarily prime**. Thus the phase is exactly a reciprocal-prime phase, not `e(ap/q)` and not a Kloosterman sum with a second free variable.

The paper explicitly says at this definition that one may instead use a cumulative prime range `2<=p<=x` with the same kind of upper bounds up to a constant factor. This can also be recovered directly by dyadic decomposition, so no hidden short-interval theorem is being imported.

## 2. Exact Theorem 3.3

Printed p.301, Section 3.5, Theorem 3.3 states: for every `epsilon>0`,

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
\left(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6}\right)Q^\epsilon
}
\tag{T3.3}
\]

uniformly for

\[
\boxed{1\le x\le Q^{3/2}.}
\]

The proof begins by observing that one may assume `x>=Q^(3/4)`, because below that point the displayed bound is trivial. This is **not an extra hypothesis** in the theorem statement.

The theorem therefore supplies precisely the two features Route143 needs:

1. an **L1 average over the modulus family** `q~Q`, rather than an L2 average or an average over numerators;
2. a **maximum over every primitive numerator** `(a,q)=1`, so the numerator may depend adversarially on `q`.

The theorem has no target variable `N`; hence using it with a numerator produced from a fixed even target `N` does not average the Goldbach target. Fixed-`N` uniformity is inherited from the maximum over `a` once the numerator is primitive.

## 3. Smooth and logarithmic prime weights are legal

Route139/143 do not literally leave the characteristic function of the prime interval. The peeled-prime factor carries smooth dyadic weights and logarithmic factors such as `log p/log u`.

A clean transfer from (T3.3) is available.

Let

\[
T_q(a;t):=\sum_{\substack{2\le p\le t\\(p,q)=1}}e_q(a\bar p).
\]

For `t<=2P`, decompose `[2,t]` into dyadic prime intervals. The largest lower endpoint is at most `t/2<=P`. Therefore, provided `P<=Q^(3/2)`, every dyadic use of Theorem 3.3 is legal. Triangle inequality over `O(log P)` dyadic pieces gives

\[
\sum_{q\sim Q}\max_{(a,q)=1}|T_q(a;t)|
\ll_\epsilon
\left(Q^{13/10}P^{3/5}+Q^{13/12}P^{5/6}\right)Q^\epsilon
\]

uniformly for `t<=2P`, after absorbing logarithms into `Q^epsilon`/`N^epsilon` in a fixed-power cell.

Hence Abel/partial summation gives the same bound for

\[
\sum_{p\sim P}w_q(p)e_q(a\bar p)
\]

whenever the (possibly `q`-dependent) weight has uniformly bounded dyadic variation, e.g.

\[
\|w_q\|_\infty+P\|w_q'\|_\infty\ll (\log N)^C.
\]

The Route139 smooth factors satisfy this. The factor `log p/log(rp)` is bounded by 1 and has harmless dyadic derivative. A raw `log p` costs only one further logarithm. Thus the absence of logarithmic or smooth weights in the printed definition of `S_q` is **not** a theorem-interface obstruction.

Status: `proved_lemma` from Theorem 3.3 plus dyadic decomposition/partial summation.

## 4. Exact Route139 arithmetic mapping

The Route125 lifted equation is

\[
ab+mf=N.
\]

Set

\[
g=(a,m),\qquad a=ga_0,\qquad m=gm_0,\qquad (a_0,m_0)=1.
\]

Because `g|a` and `g|m`, the additive equation gives `g|N`. Consequently the total `g` family is divisor-supported on the fixed target and costs only `N^{o(1)}` in absolute-value bookkeeping.

The cube-free `kappa=mu*mu` support is decomposed as in Route139:

\[
g=h g_1,\qquad m_0=h m_1,\qquad m_1=u v^2,
\]

with the appropriate squarefree/coprimality conditions. Thus

\[
m=h^2g_1uv^2.
\]

For squarefree `u>1`, independently checking the prime-divisor identity gives

\[
\kappa(u)
=-\frac{2}{\log u}\sum_{p|u}\kappa(u/p)\log p.
\]

Put `u=rp`. For fixed `g,h,g_1,r,v` and fixed nonzero Poisson frequency `j`, all factors `hrv^2` are invertible modulo `a_0`. The Route125 phase

\[
e_{a_0}\!\left((N/g)j\,\overline{h r p v^2}\right)
\]

therefore becomes

\[
\boxed{e_q(K_q\bar p),\qquad q=a_0,}
\]

where multiplication by the inverse of `hrv^2` may make the chosen integer representative `K_q` depend on `q`. The maximum over primitive numerators in Theorem 3.3 is exactly strong enough for this dependence after primitive descent.

Power scales:

\[
A=N^\alpha,\quad M=N^\beta,\quad
 g=N^\delta,\ h=N^\eta,\ v=N^\nu,\ r=N^\rho,\ p=N^\tau,
\]

with

\[
\boxed{\tau=\beta-\delta-\eta-2\nu-\rho,}
\qquad
\boxed{Q=A/g=N^{\alpha-\delta}.}
\]

The Route125 Poisson prefactor `gN/(AM)` and material-frequency length `AM/(gN)` cancel before applying the prime/modulus theorem. Summing over `g|N`, `h|g` and the determined `g_1` costs only `N^{o(1)}`. Restoring the residual squarefree `r` family costs `N^{rho+o(1)}` because `sum_{r~R}|kappa(r)| << R log R`; restoring `v` costs `N^{nu+o(1)}`. Dyadic and frequency-sign families are logarithmic/subpower.

Therefore Theorem 3.3 gives the two exact primitive-layer powers

\[
\boxed{
E_1=\frac{13}{10}(\alpha-\delta)+\frac35\tau+\nu+\rho,
}
\tag{4.1}
\]

\[
\boxed{
E_2=\frac{13}{12}(\alpha-\delta)+\frac56\tau+\nu+\rho.
}
\tag{4.2}
\]

Expanding `tau`,

\[
E_1=
\frac{13}{10}\alpha+\frac35\beta
-\frac{19}{10}\delta-\frac35\eta-\frac15\nu+\frac25\rho,
\tag{4.3}
\]

\[
E_2=
\frac{13}{12}\alpha+\frac56\beta
-\frac{23}{12}\delta-\frac56\eta-\frac23\nu+\frac16\rho.
\tag{4.4}
\]

These are the strongest local dyadic inequalities before imposing the giant-prime condition.

## 5. Giant peel `P>=Q`: exact optimization

The giant/upper peel means

\[
\tau\ge\alpha-\delta.
\]

Using the physical relation, this is equivalent to

\[
\rho\le \beta-\alpha-\eta-2\nu.
\tag{5.1}
\]

In particular a nonempty giant block forces `beta>=alpha`.

Both (4.3) and (4.4) increase with `rho`, so use the largest value allowed by (5.1). This gives

\[
E_1\le
\boxed{\beta+\frac9{10}\alpha
-\frac{19}{10}\delta-\eta-\nu},
\tag{5.2}
\]

\[
E_2\le
\boxed{\beta+\frac{11}{12}\alpha
-\frac{23}{12}\delta-\eta-\nu}.
\tag{5.3}
\]

All gcd-overlap and squarepart powers improve the bound. The worst theorem-range layer is therefore

\[
\delta=\eta=\nu=0,
\]

and since `11/12>9/10`, the binding primitive inequality is

\[
\boxed{\beta+\frac{11}{12}\alpha<1.}
\tag{5.4}
\]

This independently reproduces the Route143 `13/24` endpoint at `alpha=1/2`:

\[
\beta<1-\frac{11}{24}=\boxed{\frac{13}{24}}.
\]

The endpoint itself is not obtained: the route needs a fixed positive power margin.

## 6. Nonprimitive numerator descent: one missing coprimality correction, but repairable

Write

\[
c=(N/g)j.
\]

The factor `hrv^2` is a unit modulo `q`, so

\[
(K_q,q)=(c,q).
\]

Let

\[
D=(c,q),\qquad q=Dq'.
\]

Then `D|c`, hence for fixed nonzero `j` there are only `tau(c)=N^{o(1)}` possible values of `D`. After division the phase becomes a primitive phase modulo `q'`, and the `q'` family is contained in a dyadic interval of length `Q'=Q/D`. The numerator after division may still depend on `q'`, but Theorem 3.3 has a maximum over primitive numerators.

There is, however, a bookkeeping point omitted by the terse parent statement. The original prime sum has `(p,q)=1`. The Theorem-3.3 sum at modulus `q'` only enforces `(p,q')=1`, so primes dividing `D` but not `q'` have been reintroduced. They must be subtracted.

For fixed `D`, at most `omega(D)=N^{o(1)}` prime values are affected. Summing the correction over `q'~Q'` costs at most `Q'N^{o(1)}` before the already-audited outer `R,V` counts. On the giant component this is at most

\[
N^{\alpha-\delta-d+\rho+\nu+o(1)},
\]

which is power-saving throughout the Route143 polygon (indeed the primitive worst case is at most `N^{beta+o(1)}`). Thus this is a **real normalization repair but not a failure**.

Positive `D` otherwise only shortens the modulus in the two Theorem-3.3 powers, so the `D=1` exponents (5.2)–(5.3) are the theorem-range worst case.

## 7. Descended modulus too small: `P>(Q')^(3/2)`

Theorem 3.3 cannot be applied when

\[
P>(Q')^{3/2}.
\]

Then

\[
Q'<P^{2/3}.
\]

For fixed `D` and outer variables, direct absolute summation over the `q'` family and prime family costs

\[
Q'P\,N^{o(1)}\le P^{5/3+o(1)}.
\]

Restoring `r,v` yields

\[
E_{\rm bad}=\frac53\tau+\nu+\rho.
\]

Using the physical relation,

\[
E_{\rm bad}
=\frac53\beta-rac53\delta-rac53\eta-rac73\nu-rac23\rho
\le \boxed{\frac53\beta}.
\tag{7.1}
\]

This worst case is not improvable merely from the present divisor-count information on `D`; adversarial fixed `N,j` can force substantial nonprimitive descent. Hence a uniform theorem for **all descended giant blocks** needs

\[
\boxed{\beta<\frac35}
\tag{7.2}
\]

in addition to (5.4), unless extra arithmetic on the common divisor is supplied.

## 8. Strongest legal collapsed polygon

For the whole `P>=Q` peeled-prime component, including both the Theorem-3.3 branch and every too-giant descended-modulus branch, the blind audit therefore gives

\[
\boxed{
\alpha\le\beta,
\qquad
\beta<\min\left(\frac35,\,1-\frac{11}{12}\alpha\right),
}
\tag{8.1}
\]

with fixed positive margin and the inherited Route125 central/smooth conditions.

Equivalently, without imposing the Route125 lower bound on `alpha`,

- for `0<=alpha<24/55`, the direct branch binds and one has `alpha<=beta<3/5`;
- for `24/55<=alpha<12/23`, the Fouvry–Shparlinski second term binds and one has
  `alpha<=beta<1-11alpha/12`;
- for `alpha>=12/23` the collapsed giant-component polygon is empty because `beta>=alpha` conflicts with the second inequality.

In the actual Route125 geometry `alpha>=1/2+o(1)`. Hence `beta<3/5` is automatic from (5.4), and the relevant polygon simplifies to

\[
\boxed{
\frac12\le\alpha<\frac{12}{23},
\qquad
\alpha\le\beta<1-\frac{11}{12}\alpha.
}
\tag{8.2}
\]

At `alpha=1/2`, Route135 has already deleted the complete box for `beta<10/19` with fixed margin. Thus the genuinely new Route143 component strip is

\[
\boxed{
\frac{10}{19}<\beta<\frac{13}{24}
}
\]

for `A~N^(1/2)`, again only for the exact `P>=Q` peeled-prime component.

## 9. Blind verdict before sibling comparison

**Positive, with two explicit interface repairs.** The primary theorem is quoted correctly and is genuinely strong enough for composite modulus, L1 modulus averaging, a `q`-dependent primitive numerator, and prime length up to `Q^(3/2)`. Smooth/log weights are legally transferred by dyadic cumulative bounds and partial summation. The Route139 normalization gives exactly the claimed Fouvry–Shparlinski exponents after the `r,v` families are restored, while `g,h` are divisor-supported on fixed `N` and cost only `N^{o(1)}`.

The two details that should be written explicitly in any promoted parent note are:

1. the smooth/log weighted transfer from the unweighted `S_q` theorem;
2. after `q=Dq'` descent, the finite set of primes dividing `D` must remain excluded; its correction is negligible and does not change the exponent polygon.

The strongest uniform giant-component polygon is (8.1), reducing in the Route125 range to (8.2). In particular Route143's `alpha=1/2`, `beta<13/24` endpoint is correct with fixed margin.

This remains a **component theorem only**. It does not delete the lower peeled-prime side, all-small-prime anatomy, `u=1` squarepart-only material, or the complete H5 box. Route135's zero mode stays closed and DRZ arXiv:2601.00292 v1 is not used. **Goldbach remains OPEN.**

## 10. Freeze / scope audit

`RESULT.md` was frozen after the blind verdict and not edited afterward.

Final frozen RESULT SHA-256:

`591314681222201587ceb32995c955b07f16a1afc03970818fd4bef4bbd93188`

Child-owned directory contains exactly:

- `outputs/G363/RESULT.md`
- `outputs/G363/TRACE.md`

`git status --short -- outputs/G363` shows only the new child-owned directory. No project file outside `outputs/G363` was written by this research child. LWS registry repair/bind state lives in the supervisor registry outside the Goldbach project workspace.
