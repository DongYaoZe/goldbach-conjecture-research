# G978 RESULT — coherent unrestricted Ω(r)=7 endpoint: direct boundary Type II, smooth sparse replay, and the remaining >5/2-log zero-mode target

Date: 2026-09-01  
Durable child: `goldbach-g978-260901`  
Logical session: `s_67c1d956a9671c1e275d0195`

## Verdict

\[
\boxed{\textbf{NEW PROVED ENDPOINT CORE REDUCTION, BUT THE FULL UNRESTRICTED }\Omega(r)=7\textbf{ ENDPOINT REMAINS OPEN.}}
\]

At the exact U1 equality endpoint

\[
\beta=\frac47,
\qquad
P=N^{4/7},\quad H=N^{1/14},\quad R=N^{1/7},\quad G=N^{5/14},\quad RG=N^{1/2},
\]

G978 finds a source-legal theorem-facing route which is strictly stronger than the positive cellwise/Vaughan ledger used in G860/G911.

The key change is simple but important: **do not Vaughan-decompose the physical giant prime `p` on the terminal atom.**  After the frozen G815/G817 hard-modulus repair, feed the exact physical pair

\[
(r,p),\qquad r\asymp R,\quad \mu^2(r)=1,\quad\Omega(r)=7,
\qquad p\asymp G\text{ prime},
\]

directly into Irving's Type-II proof, with the hard prime `n\asymp P` as the averaged modulus.  G482-A already proves that the theorem tolerates an arbitrary bounded **joint** `(r,p)` coefficient independent of `n`; no illegal factorization of the physical one-count mask is needed.

This is a boundary Type-II configuration.  Its two Irving power exponents are

\[
\boxed{\frac{25}{28}\quad\text{and}\quad 1.}
\]

Thus the first branch is fixed-power small and the second is exactly power-critical.  The literal divisor gap proved in G911 remains true, but its consequence must be read narrowly: there is no physical divisor in the **strict interior** Type-II window.  It does **not** forbid the exact boundary Type-II call `(L_1,M_1)=(R,G)`.

G978 then replays the critical branch with the actual sparse supports and with a smooth hard-modulus completion.  The unrestricted residual support has

\[
\#\{r\asymp R:\mu^2(r)=1,\Omega(r)=7\}
\ll R(\log N)^{-1+o(1)},
\]

and the giant-prime support has

\[
\#\{p\asymp G:p\text{ prime}\}\ll G(\log N)^{-1}.
\]

The physical hard family is the genuine `Lambda(n)` family, so weighted Cauchy costs `+(1/2)` logarithm.  Unlike the interval completion used in the old log-critical replay, the normalized physical hard-`n` weight may be separated into smooth `n` profiles with `L^0` projective mass; smooth completion against the complete Kloosterman Weil bound then has **no fixed completion logarithm**.  On the off-diagonal `p_1!=p_2`, the completion modulus is

\[
c=r p_1p_2\asymp N^{6/7}.
\]

Because `r` is squarefree with seven prime factors and `p_1,p_2` are distinct giant primes larger than `r`, `c` has exactly nine prime factors on the generic layer, so `tau(c)=O(1)`.  After excluding the already lower-dimensional giant-prime divisors of the fixed target `N`, the completion gcd satisfies `(b,c)|r`; its non-Weil branch is fixed-power smaller.  Therefore the theorem-facing terminal core satisfies

\[
\boxed{
\mathcal T_{\rm term}^{\rm unres}
\ll
N(\log N)^{-3/2+o(1)}
+
N^{25/28}(\log N)^{O(1)}.
}
\tag{978.1}
\]

This is a **proved component theorem before the global equality restoration budget**.  It already beats `N/log N` at the raw reciprocal core.

However frozen G635 gives the conservative complete-central linear restoration budget

\[
B_{\rm lin,eq}\le3.
\]

Using that full budget, (978.1) only yields

\[
\boxed{
N(\log N)^{3/2+o(1)},
}
\tag{978.2}
\]

so it does not close the fully restored unrestricted endpoint.  On one already-fixed global arithmetic `(a,m)` cell, G635 gives only `B_{lin,cell}=1`, leading to

\[
N(\log N)^{-1/2+o(1)},
\]

which is still not `o(N/log N)`.

The sharp successor target is consequently much smaller than G911's earlier comparison benchmark.  If a genuine pre-triangle six-scale Mellin/square-function theorem supplies an additional factor

\[
(\log N)^{-\sigma}
\]

on the terminal core, then the complete-central endpoint closes whenever

\[
\boxed{\sigma>\frac52.}
\tag{978.3}
\]

On one fixed global arithmetic cell it is enough that `sigma>1/2`.  An ideal six-dimensional root-entropy gain `L^{-3}` would therefore be sufficient **after** the new smooth sparse boundary-Type-II reduction.  But G978 does not prove such a root-entropy theorem.  A partition of unity or Mellin Plancherel by itself cannot supply it: the unrestricted selector is the scale zero mode, `mu(r)=-1` is constant, and Irving/G482's present proof still triangles over the residual variable before its reciprocal estimate.

Thus

\[
\boxed{
\text{unrestricted squarefree }\Omega(r)=7,\ \beta=4/7\text{ remains OPEN}.}
\]

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 1. Scope, fixed target, and dependency gate

Work with one fixed adversarial sufficiently large even target `N`.  No target averaging is introduced.

The task is not STRICT BLIND.  Only frozen/hash-valid project results are used positively.  The main frozen inputs rechecked for G978 are:

- G482 RESULT: `282cf9c1ddd9a51c9baae911e9cb4a4c4ba21cc9c8f938a0956425f8d267cc34`;
- G583 RESULT: `6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b`;
- G603 RESULT: `be2f902e0fb0f679a983375b9b856cdf2f73c3e13c788ff52b1b60439ab43044`;
- G635 RESULT: `ce31e12307500c74de6a9a9efec3d9e9ff699711b186b336a9abebeb2673a621`;
- G721 RESULT: `921b216b9b0b68bca7a15799c535db3a338041b9f7cdac729deb9d73d75d80f4`;
- G775 RESULT: `4cccbb22bc7ab27fb5b7932af30e2865084793de836b971b8602ebba32d5c329`;
- G815 RESULT: `1f1eefde0135d60fc54cc808a6537a4d8d8335046310532979dcaa3cb2b80099`;
- G816 RESULT: `2d82c0ac2a75b93abf491e56df239f7e915c9fa065d7eaf02e0c32c2f91cfb06`;
- G817 RESULT: `ef6da458cb8833a00fd5019f82699d3804a4ad25bbf486cd67b390dda513883a`;
- G859 RESULT: `5b3aa09fd20b030e7bbe4c858fd45ceb2e562c91e8210393210e7bf5f847e5f6`;
- G860 RESULT: `48af6d383691d85477691d881a611e46bf0042875b7d05f9fb4b23851e5e32e0`;
- G911 RESULT: `e18ff922a54b989a5945c0d7b7a23128230bdb34071ba94603449026ad12f507`;
- G912 RESULT: `e9d589cd84454a9891bffae1348ddd5c8d7639d7e570fd9deaf48836293d3d31`;
- G923 RESULT: `d5b5ff1449fe52bb05923e7fad16c39d256efef2b47e15a462b9afdb758b6d69`.

No unfinished sibling result is used as a premise.

Protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task SHA-256:

`ed23633179871fb9a4570a5f13df0ecd57e53a6bb35584cc2e56f627c1f98344`.

---

## 2. Exact pre-triangle physical packet

Frozen G815 reconstructs the one-copy terminal equality packet before giant-prime Vaughan as

\[
\frac1H
\sum_{0<|h|}c_h
\sum_{n\asymp P}\eta_n
\sum_{r\asymp R}\mu(r)
\sum_{p\asymp G}^{p\ {\rm prime}}
\Gamma_{n,h}(r,p)
 e_n(-Nh\overline{rp})
 e\!\left(\frac{Nh}{rpn}\right).
\tag{978.4}
\]

The maintained chronology gives:

1. the physical residual/giant factorization `q=rp` is deterministic and one-count;
2. on squarefree `Omega(r)=7`, `mu(r)=-1` is constant and is not reused after positivity;
3. root numbers have already been exactly reassembled into the centered reciprocal kernel, with the principal correction handled separately;
4. every discrete hard-`n` selector outside the reciprocal phase is `n`-independent, except the target-forced layer `n|N`, which contains at most one hard prime;
5. the hard family reassembles to the genuine von-Mangoldt/prime family;
6. the remaining `n` dependence is smooth/local in normalized variables, with the G583 material moment
   \[
   H^{-1}\sum_h |c_h|(1+|h|/H)^3\ll1.
   \]

At `beta=4/7`,

\[
P=N^{4/7},\quad H=N^{1/14},\quad R=N^{1/7},\quad G=N^{5/14}.
\tag{978.5}
\]

The physical pair lengths satisfy

\[
R<P,\qquad G<P,
\]

so both variables lie in Irving's Type-II length range.

---

## 3. Boundary Type-II correction to the G911 interpretation

Use Irving's fixed-numerator Type-II lengths

\[
L_1=R=N^{1/7},
\qquad
M_1=G=N^{5/14},
\qquad
Q=P=N^{4/7}.
\tag{978.6}
\]

For the primary bound

\[
Q L_1 M_1^{1/2}
+
Q^{1/2}L_1^{5/4}M_1^{3/2},
\tag{978.7}
\]

the two target-`N` exponents are

\[
\frac47+\frac17+\frac{5}{28}=\frac{25}{28},
\tag{978.8}
\]

and

\[
\frac27+\frac5{28}+\frac{15}{28}=1.
\tag{978.9}
\]

Thus direct `(r,p)` is not a fixed-power Type-II point, but it is a legal **boundary Type-II** point.

G911's exact divisor-gap lemma remains valid:

\[
N^{1/7}<d<N^{5/14}
\]

contains no physical divisor of the terminal atom `rp`.  What must be repaired is only the inference that this precludes every useful Type-II endpoint treatment.  It precludes moving the terminal atom to a **strict interior** factorization with a fixed power margin.  It does not preclude evaluating the physical endpoints `r` and `p` themselves through the power-critical Type-II theorem and then auditing logarithms.

**Classification:** exact exponent/algebra repair; no contradiction to G911's divisor-gap lemma itself.

---

## 4. Joint physical coefficient is legal

Irving's printed Lemma 3.2 is written with separated coefficients `alpha_l beta_m`.  The physical `(r,p)` coefficient in (978.4) is genuinely joint and must not be factored artificially.

Frozen G482-A proves directly from Irving's primary proof that the same Type-II estimate holds for any bounded joint array

\[
\gamma_{l,m},\qquad |\gamma_{l,m}|\le1,
\]

provided it is independent of the running theorem modulus.  The proof triangles over `l`, applies Cauchy in the modulus for each `l`, and after expansion only uses

\[
\gamma_{l,m_1}\overline{\gamma_{l,m_2}},
\]

whose modulus is at most one.  No factorization of `gamma` is used.

G815-A proves precisely the needed arithmetic hard-modulus independence for the physical packet.  Fixed-depth divisor/log growth in the exact physical pair coefficient is harmless on the fixed-omega support.  The potentially more serious numerator gcd removal in Irving must not be hidden inside `(aP)^epsilon`: on the power-critical second branch, writing `(r,a)=u` and then `(p,a/u)=v` changes the critical length factor by `u^(-5/4)v^(-3/2)`.  Hence its complete restoration is bounded by

\[
\sum_{u\mid a}u^{-5/4}\sum_{v\mid a/u}v^{-3/2}
\le \zeta(5/4)\zeta(3/2)=O(1).
\tag{978.9a}
\]

The first Irving branch may have weaker divisor weights, but it has the fixed power margin `1-25/28=3/28`, so its standard `N^{o(1)}` divisor restoration remains fixed-power harmless.  This is the same critical-branch summability principle audited in G817, now applied directly to `(r,p)`.

Therefore the direct terminal pair can be sent to the proof-level Type-II interface without Vaughan, without an endpoint `N^epsilon` black box, and without changing physical one-count.

---

## 5. Smooth hard-modulus separation with zero fixed-log mass

G815 used Abel/Stieltjes separation because the available source theorem was uniform for arbitrary hard-modulus intervals.  At the endpoint, those sharp interval atoms carry the Fouvry--Shparlinski completion logarithm.  The physical packet is smoother than that interface requires, so G978 keeps the smoothness.

### Lemma G978.A — smooth one-variable projective separation

On one normalized compact cell, write the remaining nonarithmetic weight before Vaughan as

\[
F_h(n/P,r/R,p/G).
\]

After a fixed finite smooth partition of the `n/P` support, choose a common `C^\infty` cutoff `rho(x)` which equals one on the relevant support.  Expand

\[
F_h(x,y,z)=\rho(x)\sum_{k\in\mathbb Z} F_{h,k}(y,z)e(kx).
\tag{978.10}
\]

The G583/G815 normalized derivative bounds and two integrations by parts in `x` give

\[
\sum_k \|F_{h,k}\|_\infty
\ll (1+|h|/H)^2
\tag{978.11}
\]

up to the already-certified fixed normalized smooth constants.  The Fourier mode `e(kn/P)` is common to the complete inner `(r,p)` sum and has modulus one when the outer hard-modulus absolute value is taken.  Thus each mode leaves the same nonnegative smooth hard profile `rho(n/P)` for weighted Cauchy.

After the `H^{-1}` material normalization, (978.11) is summable by G583.  More generally, the explicit decay `|c_h| << (1+|h|/H)^(-12)` implies directly that every fixed weighted moment through order `10` is `O(1)` after division by `H`; this also pays the finitely many additional derivatives used in the smooth completion below.  Hence this separation has fixed-log cost

\[
\boxed{L^0.}
\tag{978.12}
\]

No approximation error is introduced; it is an absolutely convergent Fourier representation of the normalized smooth coordinate.

**Classification:** `proved_lemma` from the frozen `C^{12}` derivative budget and elementary Fourier integration by parts.

---

## 6. Smooth reciprocal completion: the critical log disappears

Fix `r` and an off-diagonal pair of distinct giant primes `p_1,p_2`.  After weighted Cauchy in the hard modulus and additive reciprocity, the hard-modulus sum has smooth weight and complete modulus

\[
c=r p_1p_2\asymp R G^2=N^{6/7}.
\tag{978.13}
\]

The numerator is a multiple of

\[
b=Nh(p_1-p_2).
\]

The primary Fouvry--Shparlinski Lemma 1 obtains its `log(2c)` for a sharp interval by Fourier-expanding the interval characteristic function and summing the harmonic Fourier tail.  Instead, for a fixed smooth profile `rho(n/P)`, Poisson completion modulo `c` gives a Fourier series weighted by the rapidly decaying transform of `rho`.  The complete Kloosterman sums are bounded by the same classical Weil estimate used in Fouvry--Shparlinski:

\[
|S(u,b;c)|\le \tau(c)(u,b,c)^{1/2}c^{1/2}.
\tag{978.14}
\]

Because the Fourier coefficients are Schwartz, their absolute sum after the completion normalization is `O(1)` rather than a harmonic `O(log c)` tail.  The resulting generic estimate has critical term

\[
\ll c^{1/2}
\tag{978.15}
\]

with constants depending only on finitely many normalized derivatives of the fixed smooth profile.

Here this is especially clean arithmetically.  On `p_1!=p_2`, the primes `p_i` are larger than the whole residual `r`, so `c` is squarefree with exactly nine prime factors and

\[
\tau(c)=2^9.
\tag{978.16}
\]

Also `p_i` cannot divide `p_1-p_2`.  Outside the target-forced cases `p_i|N`, which contain at most two giant primes in the whole box and are power-negligible after positive restoration, one has

\[
(b,c)\mid r.
\tag{978.17}
\]

Thus the smooth-completion gcd descendant is at most of power scale

\[
P c^{-1/2}R^{1/2}
=N^{3/14},
\tag{978.18}
\]

strictly below the critical Weil scale

\[
c^{1/2}=N^{3/7}.
\]

All zero-frequency/Ramanujan and gcd branches are therefore fixed-power smaller in the final G978 geometry.  The only power-critical completion branch is (978.15), and it has no fixed logarithm.

**Classification:** `proved_lemma` by smooth finite Fourier completion plus the primary complete Kloosterman Weil estimate.  No new external black box is invoked.

---

## 7. Support-sensitive Type-II replay

Put

\[
A_R=\#\{r\asymp R:\mu^2(r)=1,\Omega(r)=7\},
\qquad
B_G=\#\{p\asymp G:p\text{ prime}\}.
\]

Frozen G860 proves the elementary bound

\[
A_R\ll R L^{-1+o(1)},
\tag{978.19}
\]

and Chebyshev gives

\[
B_G\ll G L^{-1}.
\tag{978.20}
\]

For one smooth mode and one `h`, triangle only in `r` as in the primary proof.  For each fixed `r`, weighted Cauchy in the physical hard-prime family gives

\[
\left(\sum_{n\sim P\atop n\ {\rm prime}}
\Lambda(n)\rho(n/P)|W_r(n)|\right)^2
\ll
P L
\sum_{n\asymp P}\rho(n/P)|W_r(n)|^2.
\tag{978.21}
\]

Expanding the prime pair yields a diagonal `p_1=p_2` and an off-diagonal.

### Diagonal

The diagonal contributes

\[
\ll A_R\,P\,B_G^{1/2}L^{1/2}
\ll
N^{25/28}L^{-1+o(1)}.
\tag{978.22}
\]

It is fixed-power small.

### Off-diagonal

By Section 6, the critical reciprocal sum is `O(c^{1/2})`.  Hence

\[
\ll
A_R(P L)^{1/2}B_G c^{1/4}L^{o(1)}.
\tag{978.23}
\]

Its power is

\[
\frac17+\frac27+\frac5{14}+\frac3{14}=1,
\]

while its fixed-log exponent is

\[
-1\quad(A_R)
\; -1\quad(B_G)
\; +\frac12\quad(\text{hard }\Lambda\text{ Cauchy})
= -\frac32.
\tag{978.24}
\]

Thus

\[
\boxed{
\mathcal T_h
\ll
N L^{-3/2+o(1)}
+N^{25/28}L^{O(1)}.
}
\tag{978.25}
\]

The factor `(1+|Nh|/(RGP))^{1/2}=(1+O(|h|/H))^{1/2}`, the smooth-profile Fourier mass, and the finitely many smooth-completion derivatives are absorbed by the fixed weighted moments following from G583's explicit `(1+|h|/H)^(-12)` decay.  The critical numerator-gcd restoration is `O(1)` by (978.9a).  Summing `h` with the physical `H^{-1}c_h` therefore preserves (978.25).  This proves (978.1).

### Comparison with sharp-interval completion

If one deliberately returns to the G815 Stieltjes interval atoms, Fouvry--Shparlinski's explicit `log c` lies inside the squared hard-modulus moment and costs `+1/2` after Cauchy.  The raw exponent then becomes `-1` instead of `-3/2`, and full `+3` restoration gives `N L^{2+o(1)}`.  G978.A and Section 6 are therefore a genuine half-log repair, not a change of power geometry.

---

## 8. Restoration ledger and the exact remaining deficit

Frozen G635 gives two useful levels.

### Full complete-central packet

The conservative linear budget is

\[
B_{\rm lin,eq}\le3,
\]

consisting of the two global arithmetic dyad families and the safe Route125 `+1` linear upper charge.  Applying it to (978.1) gives

\[
\boxed{
\mathcal U_{\rm term}^{\rm full}
\ll N L^{3/2+o(1)}+N^{25/28}L^{O(1)}.
}
\tag{978.26}
\]

To obtain `o(N/L)` from a future coherent theorem which contributes an extra `L^{-sigma}`, one needs

\[
\frac32-\sigma<-1,
\]

i.e.

\[
\boxed{\sigma>\frac52.}
\tag{978.27}
\]

### One fixed global arithmetic cell

G635 gives

\[
B_{\rm lin,cell}=1.
\]

Then

\[
\boxed{
\mathcal U_{\rm term}^{\rm fixed\ cell}
\ll N L^{-1/2+o(1)}+N^{25/28}L^{O(1)},
}
\tag{978.28}
\]

so the minimal extra fixed-log gain is

\[
\boxed{\sigma>\frac12.}
\tag{978.29}
\]

These are **sufficient-theorem thresholds**, not impossibility lower bounds on all future architectures.  A proof which reduces the restoration budget itself would change them.

---

## 9. What six-scale Mellin/square-function coherence would have to do

The canonical unrestricted residual factorization has six free scale coordinates and `O(L^6)` nonempty dyadic scale cells, as proved in G775/G912.

The unrestricted physical sign is

\[
\mu(r)=-1.
\]

Thus a scale partition introduces no arithmetic alternating phase.  More importantly, after any such partition is recombined and sent through the present Irving/G482 proof, the proof still begins with the outer residual triangle.  The aggregate support size is simply (978.19); the same proof does not see cancellation between scale labels.

A Mellin transform does not change this zero-mode fact.  The unrestricted selector is exactly the zero frequency of the six scale variables.  Plancherel controls an `L^2` family of scale frequencies, but it does not imply cancellation of the zero-frequency scalar.

As a diagnostic benchmark, if `J\asymp L^6` scalar cell outputs had genuine operator-level orthogonality, a square-root entropy gain would be

\[
J^{-1/2}\asymp L^{-3}.
\tag{978.30}
\]

After (978.26), such a gain would give

\[
N L^{-3/2+o(1)},
\]

which is enough.  But the scalar inequality

\[
\left|\sum_{j=1}^J x_j\right|
\le \sqrt J\left(\sum_j|x_j|^2\right)^{1/2}
\]

is sharp when all `x_j` have the same phase.  Therefore the partition itself cannot be advertised as the missing `L^{-3}` theorem.

The required successor must establish orthogonality/cancellation in the **reciprocal operator outputs before the residual triangle**, not merely orthogonality of partition weights.

---

## 10. Minimal successor theorem

A clean target is the following.

Let `rho` range over the exact normalized smooth cells of the six-dimensional ordered residual-prime scale simplex.  Retain the complete physical coefficient, one-count, fixed target, hard `Lambda(n)` family, and giant-prime support.  Prove a pre-residual-triangle estimate strong enough that, relative to the smooth sparse bound (978.1), the aggregate zero mode gains

\[
\boxed{L^{-5/2-\delta}}
\tag{978.31}
\]

for some fixed `delta>0` at the complete-central level, or equivalently prove the fully restored terminal packet directly as

\[
\boxed{
\mathcal U_{\rm term}^{\rm full}
\ll N L^{-1-\delta}.
}
\tag{978.32}
\]

A stronger but aesthetically natural target is a genuine six-scale reciprocal square function supplying `L^{-3+o(1)}` relative to the positive zero mode; by (978.26) that would leave a strict half-log reserve.

Acceptable theorem mechanisms include:

1. a residual-averaged strengthening of Irving Type II which does not triangle over `r`;
2. a Mellin square function acting on the reciprocal phase and the full physical pair coefficient, not only on the partition labels;
3. a dispersion identity which keeps `(r,p_1,p_2)` coherent after hard-modulus Cauchy;
4. a varying-modulus complete-Kloosterman theorem for the post-smooth-completion family `c=r p_1p_2` with the exact one-count coefficients.

Merely reapplying the current Type-II proof cell by cell or after recombination will not produce (978.31).

---

## 11. Current primary literature audit

### Used positively

**A. J. Irving, _Average Bounds for Kloosterman Sums Over Primes_, arXiv:1301.6372.**  The cached primary TeX was read directly, SHA-256

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

G978 uses the proof structure of the fixed-numerator Type-II lemma, not a black-box `N^epsilon` endpoint statement.  The arXiv record was checked current on 2026-09-01; no withdrawal/correction affecting the used proof surfaced.

**E. Fouvry and I. E. Shparlinski, _On a ternary quadratic form over primes_, Acta Arith. 150 (2011), 285--314.**  The cached primary PDF hash is

`BF269DB43E53BC028382BED61D7295D4E0C4FC475D06B9A51B7250D443AFD89D`.

The cached text extraction used for the Lemma-1 proof has SHA-256

`e61fe5d62a0a1f3098055b07e1e1e909b0e7db0c3b420dc1b1db5e2ca0da6d72`.

The primary proof explicitly shows that its sharp-interval `log(2q)` is the harmonic Fourier cost of the interval characteristic function and invokes the complete Kloosterman Weil bound.  G978's smooth-completion lemma replaces that characteristic function by the actual smooth profile and redoes this elementary completion.  The Institute of Mathematics PAN record remains live; no erratum affecting Lemma 1 surfaced in the current check.

### Audited but not used positively

**Dong--Robles--Zeindler, arXiv:2601.00292.**  The current arXiv comments explicitly state that equation (2.53) missed a factor `L^2`, turning `L^5` into `L^7`; the remaining argument no longer gives the claimed improved bound.  It is therefore not used as an endpoint input.

**Pascadi, _Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums_.**  The paper was published in GAFA on 2026-08-21.  It concerns bilinear forms of complete Kloosterman sums for a fixed composite modulus.  After G978 smooth completion the relevant complete modulus is the varying physical product `c=r p_1p_2`; no printed theorem was found which keeps this entire varying-modulus one-count family coherent before positivity.

**Blomer--Pascadi, arXiv:2607.24311.**  The current v1 gives strong bilinear complete-Kloosterman bounds for all fixed moduli, including a `c^{-1/32}` saving in the critical square-root-length regime.  The same varying-modulus transfer obstruction remains.

**Wright I/II (arXiv:2604.25177v2 and arXiv:2608.27732v1).**  Their distribution theorems use outer absolute-value modulus averages and additional convolution/equidistribution hypotheses.  They do not state the fixed-target six-scale zero-mode estimate (978.31).

No modern theorem is silently imported to claim the missing `>5/2` logarithms.

---

## 12. Sign, one-count, and fixed-target chronology

- `N` is fixed and adversarial throughout.
- The squarefree seven-prime residual factorization is canonical and one-count.
- `mu(r)=-1` is retained in the exact coefficient until the positive residual triangle in the proved Type-II replay; it is never reused afterward.
- The giant prime is treated directly as a physical prime support.  No Vaughan decomposition and no synthetic physical copy are introduced in the new terminal theorem.
- Root-number data are already in the centered reciprocal kernel and are not reclaimed as signs.
- Target-forced hard primes `n|N` and giant primes `p|N` are separated as lower-dimensional exceptional layers; they are not used to manufacture cancellation.
- The smooth Fourier decomposition separates only the analytic hard-`n` profile; it does not duplicate the physical arithmetic state.
- No target average appears.

---

## 13. Diagnostics

`outputs/G978/CHECKER.py` uses exact rational arithmetic to verify:

- endpoint scales `H=1/14`, `lambda=1/7`, `nu=5/14`;
- direct physical Type-II powers `25/28` and `1`;
- off-diagonal completion modulus exponent `6/7`;
- generic smooth gcd descendant exponent `3/14<3/7`;
- interval-completion raw log exponent `-1`;
- smooth-completion raw log exponent `-3/2`;
- fully restored smooth exponent `+3/2`;
- fixed-global-cell smooth exponent `-1/2`;
- successor thresholds `>5/2` and `>1/2`;
- ideal six-scale root-entropy `3` would leave full exponent `-3/2`;
- old G859 comparison values `22/5` unrestricted-positive and `7/5` after an ideal root-entropy-only correction.

Current output ends with

`G978_CHECK_PASS`.

The checker is diagnostic only.  The analytic argument is Sections 3--7.

---

## 14. Claim table

| Item | G978 status |
|---|---|
| fixed target / no target averaging | **PASS** |
| exact unrestricted squarefree `Omega(r)=7` one-count | **frozen proved input** |
| physical residual sign supplies scale cancellation | **NO: `mu(r)=-1`** |
| G911 strict interior divisor gap | **PASS** |
| G911 gap forbids boundary `(r,p)` Type II | **NO; wording/inference repaired** |
| direct physical `(r,p)` Type-II powers at `beta=4/7` | **`25/28` and `1`, PROVED** |
| arbitrary joint `(r,p)` coefficient legal | **G482-A frozen proof-level extension** |
| smooth hard-`n` Fourier separation at fixed-log `L^0` | **PROVED G978.A from G583/G815 smoothness** |
| smooth completion removes sharp-interval `+1/2` log | **PROVED** |
| raw unrestricted terminal core | **`N L^{-3/2+o(1)} + N^{25/28}polylog`, PROVED COMPONENT THEOREM** |
| full `B_lin<=3` restored bound | **`N L^{3/2+o(1)}`, insufficient** |
| one fixed global arithmetic cell | **`N L^{-1/2+o(1)}`, insufficient** |
| minimal extra full coherent gain in this ledger | **strictly more than `5/2` logs** |
| ideal six-scale `L^{-3}` reciprocal square function would suffice | **YES, conditional benchmark** |
| partition/Mellin Plancherel alone proves `L^{-3}` | **NO** |
| current Irving/F-S/Wright/Pascadi/BP theorem supplies missing zero-mode gain | **NO audited direct attachment** |
| unrestricted `Omega(r)=7`, `beta=4/7` fully restored | **OPEN** |
| whole U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 15. Parent-facing statement

> **G978 coherent unrestricted endpoint.**  The terminal prime atom should not be treated as intrinsically Type I at `beta=4/7`.  After the certified equality hard-modulus repair, the exact physical pair `(r,p)` is a legal boundary Irving Type-II pair with powers `25/28` and `1`; G482-A permits its actual nonseparable one-count coefficient.  Replaying the critical branch with the true unrestricted `Omega(r)=7` support (`R L^{-1+o(1)}`), the true giant-prime support (`G/L`), physical hard `Lambda(n)` weighted Cauchy (`+1/2` log), and a new smooth hard-modulus Fourier separation plus smooth Kloosterman completion (no fixed completion log) gives the pre-restoration theorem `N L^{-3/2+o(1)}+N^{25/28}polylog`.  The conservative full equality restoration `L^3` raises this to `N L^{3/2+o(1)}`, so the endpoint is still open, but the sharp successor is now only a pre-residual-triangle coherent gain `L^{-5/2-delta}`.  An ideal six-scale root-entropy `L^{-3}` theorem acting on the reciprocal operator would suffice; a Mellin partition or Plancherel identity alone does not provide it because the unrestricted selector is the zero mode and the present proof triangles over `r`.  Goldbach remains open.

No Lean/lake command was used.  No push was performed.  All G978 writes are confined to `outputs/G978/`.
