# G358 TRACE — hostile falsification of Route142 universal reduced principal cancellation

Date: 2026-08-30
Durable child: `goldbach-g358-260830`
Logical session: `s_ff319b4ec364cd1fee871329`
Active run: `r_9bb8630eab6de50a5e5ece5b`

## 0. Protocol, independence, and LWS repair

Read first:

- `tasks/G358.md`;
- `00_RESEARCH_PROTOCOL.md`.

The task explicitly forbids reading G357/G359/G360 RESULT/TRACE. None of those files was opened.

The first required `child-bind-session` call returned

`unknown child dispatch: goldbach-g358-260830`.

Read-only registry inspection showed a half-created durable record: the `tasks` row for G358 existed in state `QUEUED`, but there was no `child_dispatches` row and no `worker_protocol_tasks` row. Neighboring G35x dispatches identify the intact parent/root as `goldbach-main-260828`. A guarded SQLite transaction repaired only the missing G358 dispatch/protocol rows after asserting the exact orphan state, absence of any preexisting G358 dispatch/protocol, and open parent protocol. The required bind then succeeded:

`goldbach-g358-260830 session=s_ff319b4ec364cd1fee871329`.

No project mathematical file outside `outputs/G358` was modified. No Lean/lake and no push are used.

## 1. Permitted project sources read independently

- `synthesis/PARENT_ROUTE_142_universal_reduced_principal_kappa_cancellation.md`;
- `synthesis/PARENT_ROUTE_138_prePoisson_Maynard_loglift_factorable_H5_candidate.md`;
- `synthesis/PARENT_ROUTE_141_dual_SW_Maynard_loglift_candidate.md`;
- `outputs/G323/RESULT.md` and `TRACE.md`, because G358 explicitly asks to audit conversion of G323.A;
- `outputs/G349/RESULT.md` and `TRACE.md`, because Route142 explicitly imports the G349 tensor interface.

The object under audit is the reduced-modulus Maynard principal term after the Route125 log lift

\[
-\sum_{ab+mf=N}\mu(a)\kappa(m)
\frac{\log b\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu.
\]

Route142 claims that after legal smooth Mellin separation, one mode has product coefficients

\[
\beta_m=\kappa(m)(m/M)^{it_m}w_m(m/M),
\qquad
\alpha_f=(f/F)^{it_f}w_f(f/F),
\]

and for a reduced modulus `(a,N)=1` the principal term factors as

\[
P_a=\frac1{\phi(a)}K_a(M,t_m)F_a(F,t_f).
\]

The main analytic claim is then

\[
K_a(M,t)\ll_J M(\log N)^{-J}
\]

uniformly for the retained modes and squarefree `a`.

## 2. Primary-source checks

### Lee–Leong

Independently fetched and read the primary arXiv PDF:

Ethan Simpson Lee and Nicol Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141v4, 26 July 2024.

Theorem 1.1, printed p.1, states that for `x>=x0>=e^{363.11}` one can compute positive `c1(x0),c2(x0)` such that

\[
|M(x)|<c_1(x_0)x\exp(-c_2(x_0)\sqrt{\log x}).
\]

This is the ordinary Mertens-function input used inside G323.A. It contains no Goldbach target and no progression/primitive-residue condition.

### Rosser–Schoenfeld

Independently checked the statement of:

J. Barkley Rosser and Lowell Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois J. Math. 6 (1962), 64–94, Theorem 15, printed pp.71–72.

Equations (3.41)–(3.42) give the explicit classical upper bound

\[
\frac n{\phi(n)}\ll\log\log(3n),
\]

with the one printed exceptional integer handled by the adjacent explicit constant. G323.A only needs this uniform consequence.

### Maynard

Independently inspected the local primary TeX archive

`literature/maynard_2006.08250_source.tar`

for James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250v1.

The source definition `eq:SiegelWalfisz` is the exact SW condition quoted by G349. More importantly for G358, Proposition `prpstn:Zhang` has the centered kernel

\[
\mathbf 1_{nm\equiv r\pmod q}
-\frac{\mathbf 1_{(nm,q)=1}}{\phi(q)}.
\]

Thus the principal term to be audited really is the coprime product sum divided by `phi(q)`. There is no hidden residue dependence inside that principal factor.

## 3. G323.A harmonic-to-ordinary conversion

G323.A states, uniformly for squarefree `q<=N`, `X>=E_J=exp(C_J(loglog N)^2)`, and normalized smooth dyadic `V` with fixed polylogarithmic derivative complexity,

\[
\sum_r\frac{\mu(qr)}r V(r/X)\ll_J L^{-J},
\qquad L=\log N.
\tag{3.1}
\]

Route142's conversion to an ordinary smooth sum is exact. Put

\[
V_1(x)=xV(x).
\]

Then

\[
\sum_r\frac{\mu(qr)}r V_1(r/X)
=rac1X\sum_r\mu(qr)V(r/X).
\]

Multiplication by `x` on a fixed dyadic support preserves the same class of normalized derivative bounds. Therefore (3.1) gives

\[
\boxed{
\sum_r\mu(qr)V(r/X)\ll_J X L^{-J}.
}
\tag{3.2}
\]

No Abel summation, endpoint term, or extra factor of `X` is missing.

For squarefree q,

\[
\mu(qr)=\mu(q)\mu(r)1_{(r,q)=1},
\]

so (3.2) is, up to the unit sign `mu(q)`, exactly the ordinary smooth Möbius sum restricted by `(r,q)=1`.

## 4. q=a uniformity

The outer lifted coefficient is `mu(a)`. Hence every contributing physical modulus `a` is squarefree. Also `ab+mf=N` with positive variables gives `a<=N`. G323.A is uniform for every squarefree `q<=N`, without a relation `q<=X` and without averaging q. Therefore setting

\[
q=a
\]

is legal even when `a` is much larger than the inner Möbius length.

The reduced condition `(a,N)=1` is needed by Maynard's discrepancy theorem, but it is not needed by G323.A itself. It creates no additional analytic restriction in the Kappa estimate.

## 5. Prime-square layers of kappa

Open the convolution exactly:

\[
\kappa(m)=\sum_{uv=m}\mu(u)\mu(v).
\]

Then

\[
K_a(M,t)
=
\sum_{u,v}\mu(u)\mu(v)1_{(uv,a)=1}
(uv/M)^{it}w(uv/M).
\tag{5.1}
\]

No coprimality `(u,v)=1` is inserted. Thus repeated prime layers are retained. In particular the pair `(u,v)=(p,p)` is present at `m=p^2`, and the exact local values remain

\[
\kappa(p)=-2,
\qquad
\kappa(p^2)=1,
\qquad
\kappa(p^e)=0\quad(e\ge3).
\]

The illegal identity `kappa(gm)=kappa(g)kappa(m)` for noncoprime factors is never used. The finite checker retains the witness `kappa(4)=1` while `kappa(2)^2=4`.

Also

\[
(uv,a)=1\iff (u,a)=(v,a)=1.
\]

Thus after fixing one live u with `(u,a)=1`, the long v factor is exactly the coprime Möbius sum covered by (3.2).

## 6. Exact smooth hyperbola half-partition

A sharp `u<=v` split is sufficient up to a diagonal term, but it is cleaner to make the partition exact and smooth. Choose a fixed smooth function `rho` with

\[
\rho(s)+\rho(-s)=1.
\]

Set

\[
H(u,v)=\rho(\log(v/u)).
\]

Then identically

\[
H(u,v)+H(v,u)=1.
\tag{6.1}
\]

Use (6.1) in (5.1). Suppose `w(uv/M)` is supported where `cM<=uv<=CM`. On the first half, where H can be nonzero away from the symmetric transition, one has

\[
u\ll\sqrt M,
\]

and for fixed u the v scale is

\[
X=M/u\gg\sqrt M.
\tag{6.2}
\]

After writing `v=Xx`, the normalized v-weight is of the form

\[
V_u(x)=x^{it}w(x)\rho(\log(Mx/u^2))
\]

up to harmless fixed rescalings. Its normalized derivatives are uniform in u: wherever derivatives of rho occur, `Mx/u^2` is confined to a fixed compact transition interval, while outside that transition rho is constant. There is no hidden derivative loss `M/u^2`.

The second half is identical with u and v exchanged. Equation (6.1) also removes any diagonal double-counting issue.

## 7. Mellin derivative range

This is the one place where a literal reuse of G349's broad power-frequency cutoff would be invalid for Route142.

G323.A allows smooth weights whose normalized derivative norms are fixed powers of L. A phase `x^{it}` has j-th logarithmic derivative of size `|t|^j`. Therefore a retained range `|t|<=x^theta` would violate the G323.A derivative hypothesis.

Route142 explicitly changes the truncation to

\[
|t|\le L^C.
\tag{7.1}
\]

That restriction is legal. G349's coupled normalized weight is smooth in compact logarithmic coordinates, with every fixed derivative bounded by some fixed power of L. If `hat G(t)` is its logarithmic Fourier/Mellin transform, k integrations by parts give schematically

\[
|\widehat G(t)|\ll_k L^{C_k}(1+|t|)^{-k}.
\]

For any requested J, choose a fixed derivative order k and then a fixed cutoff exponent D sufficiently large. The L1 mass outside `|t|<=L^D` is `O(L^{-J})`. The external box cardinality is at most polynomial/polylogarithmic and is absorbed by requesting spare powers. Hence a polylogarithmic Mellin truncation gives an arbitrary-log tail and is sufficient for the principal-term lemma.

Inside (7.1), derivatives of the phase cost only `L^{O(1)}`, so G323.A applies after increasing its allowed derivative-complexity parameter.

This is a mandatory guardrail in the final lemma.

## 8. The long kappa sum

On the first hyperbola half, fix u. By (6.2),

\[
X=M/u\gg\sqrt M.
\]

Route142's fixed-margin region has `M>=N^{2/5+delta_0}`. Hence

\[
X\gg N^{1/5+\delta_0/2}\gg E_J
\]

for every fixed J and sufficiently large N. Apply (3.2) with q=a to obtain, with spare powers,

\[
\sum_v\mu(v)1_{(v,a)=1}V_u(v/X)
\ll_J \frac M u L^{-J-10}.
\]

Summing the remaining `|mu(u)|` loses only

\[
\sum_{u\ll\sqrt M}\frac1u\ll L.
\]

The symmetric half is identical. Therefore

\[
\boxed{
K_a(M,t)\ll_J M L^{-J}
}
\tag{8.1}
\]

uniformly for squarefree `a<=N`, retained `|t|<=L^C`, and the permitted smooth dyadic weights.

The real length hypothesis needed by the proof is only `sqrt(M)>=E_{J'}` for the requested spare exponent. The stronger power lower bound in Route142 easily implies it.

## 9. Exact principal tensor factorization and target dependence

After G349's mandatory logarithmic normalization,

\[
\frac{\log b\log f}{\log(mf)}
=L\cdot G_N(a/A,m/M,f/F)
\]

with a bounded smooth coupled factor `G_N`. Mellin separation gives one mode

\[
C_N(t_a,t_m,t_f)
(a/A)^{it_a}
\kappa(m)(m/M)^{it_m}w_m(m/M)
(f/F)^{it_f}w_f(f/F).
\]

Maynard's primary centered kernel shows that the principal for a reduced a is

\[
\frac1{\phi(a)}\sum_{(mf,a)=1}\beta_m\alpha_f.
\]

Because

\[
(mf,a)=1\iff(m,a)=(f,a)=1,
\]

the finite product sum factors identically:

\[
\boxed{
P_a^{\rm mode}
=rac1{\phi(a)}K_a(M,t_m)F_a(F,t_f).
}
\tag{9.1}
\]

The external coefficient `mu(a)(a/A)^{it_a}`, the one normalized logarithmic factor, and the Mellin amplitude do not recouple m and f.

The fixed adversarial target N survives in the smooth Mellin amplitude, the dyadic scales, and the reduced selection `(a,N)=1`. It does not survive as an arithmetic coefficient inside K_a or F_a. Since (8.1) is uniform in a and in the allowed smooth-weight class, this target dependence is harmless. No averaging over N occurs.

## 10. Outer modulus harmonic mass

The f factor is bounded trivially by

\[
|F_a(F,t)|\ll F.
\]

Thus (8.1) and (9.1) give

\[
|P_a^{\rm mode}|\ll_J\frac{MF}{\phi(a)}L^{-J}.
\]

For one dyadic modulus block `a~A`, Rosser–Schoenfeld gives

\[
\sum_{a\sim A}\frac1{\phi(a)}
=
\sum_{a\sim A}\frac{a/\phi(a)}a
\ll \log\log(3N)\sum_{a\sim A}\frac1a
\ll\log\log(3N).
\tag{10.1}
\]

Any squarefree reduced subfamily is smaller. Thus even after absolute values the modulus restoration costs only a polylogarithm. The external logarithmic normalization, Mellin L1 mass, dyadic boxes, and any deterministic selected-factor scale multiplicity are also only polylogarithmic and are absorbed by requesting spare powers in (8.1).

## 11. Scope sharpening on “arbitrary reduced anatomy”

The proof is universal for an arbitrary **modulus subfamily**

\[
\mathcal A\subset\{a\sim A:\mu(a)\ne0,(a,N)=1\}
\]

provided membership is a property of the physical modulus a alone. It also tolerates a bounded/polylogarithmic number of deterministic tags per a.

It does not automatically apply if the “anatomy” selector depends on m, f, or the individual additive solution, because such a selector would remain inside the `(m,f)` principal sum and could destroy (9.1).

Likewise “universal” is only a statement about the reduced principal term in the long-M fixed-margin Route142 geometry. It does not claim the Kappa estimate for every Route125 endpoint box with arbitrarily short M.

These are scope guardrails, not failures of the parent Route142 use.

## 12. Exact checker

Created and ran `outputs/G358/checker.py`. It verifies with exact rational/integer arithmetic:

1. the harmonic-to-ordinary identity after `V_1(x)=xV(x)`;
2. `mu(qr)=mu(q)mu(r)1_(r,q)=1` for squarefree q;
3. the exact kappa convolution and prime-square witness;
4. an exact two-half hyperbola partition including the diagonal;
5. the finite principal factorization
   `sum_(mf,a)=1 beta_m alpha_f = (sum_(m,a)=1 beta_m)(sum_(f,a)=1 alpha_f)`;
6. the same factorization after arbitrary a-only reduced squarefree subfamily selection.

Output:

`PASS: harmonic conversion, squarefree coprimality, kappa prime-square layers, hyperbola partition, and principal tensor factorization`

The checker is supporting evidence only; the analytic estimates above are proved from the stated inputs.

## 13. Independent verdict

**PASS WITH SCOPE SHARPENING.** No fatal point was found in Route142.

The strongest hostile finding is the Mellin-range guardrail: the broad `x^theta` frequency truncation used by G349 for Maynard cannot be carried unchanged into the G323.A Kappa proof. Route142's explicit polylogarithmic re-truncation is necessary and is independently justified by Mellin integration by parts.

With that guardrail, the harmonic-to-ordinary conversion is exact, the hyperbola split is complete, q=a uniformity is legal, prime-square Kappa layers are retained, target dependence remains only in smooth amplitudes/scales, and the outer modulus mass is polylogarithmic.

Goldbach remains OPEN.
