# G311 TRACE — full signed selector aggregate under the circle method

Date: 2026-08-30
Durable child: `goldbach-g311-260830`
Logical session: `s_71e421abd267e23aa1054d48`
Role: research

## 0. Scope discipline

- Read `tasks/G311.md` and `00_RESEARCH_PROTOCOL.md` first.
- Read current parent synthesis Routes116–126 as requested.
- Read G267 because the task explicitly builds on its circle-method result.
- No G3xx sibling RESULT/TRACE was read.
- Independently audited the only external theorem used below: Murty–Vatwani Proposition 3, p.115, from `literature/murty_vatwani_chowla.pdf`.
- No Lean/lake and no push.
- All project writes are confined to `outputs/G311`.
- Fixed even `N` is kept fixed throughout.

## 1. Starting exact circle identity

Route116 leaves

\[
\mathcal P_R(N)=(\Lambda\oplus\nu_R)(N),
\qquad
\nu_R(n)=\mu(n)1_{s_R(n)\le R},
\]
with
\[
R=\exp((\log\log(3N))^3).
\]
Let
\[
A(\alpha)=\sum_{n<N}\Lambda(n)e(\alpha n),
\qquad
V_R(\alpha)=\sum_{y<N}\nu_R(y)e(\alpha y).
\]
Then exactly
\[
\mathcal P_R(N)=\int_0^1A(\alpha)V_R(\alpha)e(-N\alpha)\,d\alpha.
\tag{1.1}
\]
No averaging in `N` is introduced.

Route118 gives
\[
\nu_R=c_R*\mu,
\qquad
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\ s\le R}\mu(s),
\]
so equally
\[
V_R(\alpha)=\sum_{q<N}c_R(q)M_{N/q}(q\alpha),
\qquad
M_X(\theta)=\sum_{m<X}\mu(m)e(\theta m).
\tag{1.2}
\]
G311 keeps (1.2) signed and does not triangle-sum `q`.

## 2. Exact recombination: where q-cross cancellation actually goes

Group (1.2) by the product `y=qm`:
\[
V_R(\alpha)
=\sum_{y<N}
\left(\sum_{q\mid y}c_R(q)\mu(y/q)\right)e(\alpha y)
=\sum_{y<N}\nu_R(y)e(\alpha y).
\tag{2.1}
\]
Route121 gives the exact support-gap consequence:

- if `s_R(y)\le R`, then no nonzero `q>1` correction coefficient can divide `y`, hence
  \[
  \sum_{q\mid y}c_R(q)\mu(y/q)=\mu(y);
  \]
- if `s_R(y)>R`, the full `q>R` correction band cancels the `q=1` coefficient and the result is zero.

Therefore the full signed q-aggregate has a completely explicit spectral meaning:
\[
\boxed{
V_R(\alpha)=\sum_{y<N\atop s_R(y)\le R}\mu(y)e(\alpha y).
}
\tag{2.2}
\]
The q-cross cancellation is real, but it is already spent coefficientwise as the selector projector which deletes excluded fibers. On every retained Fourier coefficient, the only live selector-convolution term is `q=1`.

This is stronger than saying a q-localized theorem contains q=1: at the level of the *full exact integrand*, there is no remaining q-band on retained coefficients for a harmonic moment to cancel against.

## 3. General multiplier lemma and log-q moments

For any complex weight `w(q)`, define
\[
V_{R,w}(\alpha)
=\sum_q c_R(q)w(q)M_{N/q}(q\alpha)
=\sum_{y<N}K_w(y)e(\alpha y),
\]
where
\[
K_w(y)=\sum_{q\mid y}c_R(q)\mu(y/q)w(q).
\tag{3.1}
\]
If `s_R(y)\le R`, Route121's support gap implies
\[
\boxed{K_w(y)=w(1)\mu(y).}
\tag{3.2}
\]
Hence every multiplier with `w(1)=1` leaves every retained coefficient unchanged.

Take the analytic tilt
\[
w_t(q)=q^{-t}.
\]
Then for retained `y`,
\[
K_{w_t}(y)=\mu(y)\qquad\text{for every }t.
\tag{3.3}
\]
Consequently every positive-order log-q derivative vanishes on the retained support:
\[
\partial_t^jK_{w_t}(y)|_{t=0}=0
\qquad(j\ge1,\ s_R(y)\le R).
\tag{3.4}
\]
For `j=1`,
\[
-\partial_tK_{w_t}(y)|_{t=0}
=\sum_{q\mid y}c_R(q)\mu(y/q)\log q
=D_R(y),
\]
and Route123 proves the sharper support
\[
D_R(y)\ne0\implies R<s_R(y)\le R^2.
\tag{3.5}
\]

Interpretation: Route120's harmonic zero and Route123's first log-q boundaryization describe how the **exclusion projector** changes under q-weighting. They do not create a first-order cancellation of the live retained spectrum. In fact the live spectrum is infinitely flat under all q-log tilts because only `q=1` survives there.

Thus a Taylor/Mellin argument based only on selector moments cannot make (2.2) small. It must first produce a genuinely new arithmetic kernel in which retained fibers acquire nontrivial q-dependence; the exact circle factor does not have that property.

## 4. Why pointwise q-Taylor on the minor arcs is illegal

The unrecombined kernel is
\[
q\mapsto M_{N/q}(q\alpha).
\]
On the minor arcs it is not a smooth function of `\log q/L`:

1. the endpoint `N/q` jumps with `q`;
2. the additive phase is `e(\alpha qm)`, whose formal log-q derivative carries size `\asymp |\alpha|qm`, potentially of order `N`;
3. multiplying `\alpha` by `q` changes its reduced rational denominator through gcds.

Therefore Route120's smooth-test identity cannot legally be applied to this pointwise q-kernel. Route123 avoids this illegality by differentiating an exact divisor-localized q-weight after recombination; its derivative is (3.5), which lives on excluded boundary fibers rather than the retained hard support.

## 5. Major arcs

G267 proved the following project lemma. For fixed `K,A>0`, let
\[
Q_0=L^K,
\qquad
\mathfrak M_K=
\bigcup_{s\le Q_0,(a,s)=1}
\left\{\left|\alpha-a/s\right|\le Q_0/(sN)\right\}.
\]
Then
\[
\sup_{\alpha\in\mathfrak M_K}|V_R(\alpha)|
\ll_{A,K}NL^{-A}
\tag{5.1}
\]
and
\[
\int_{\mathfrak M_K}A(\alpha)V_R(\alpha)e(-N\alpha)d\alpha
\ll_{A,K}NL^{-A}.
\tag{5.2}
\]

G311 does not re-open q and triangle-sum it. I use (5.1)–(5.2) only as an already-established project input and independently re-audited its external theorem.

Primary source audit: Murty–Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), Proposition 3, p.115, attributed there to Siebert–Wolke Corollary 1. The proposition states that for every `A>0` there is `B(A)` such that
\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv a\,(q)}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\]
The maximum is over all residue classes, not only primitive ones, and over all endpoints. The averaging variable is the progression modulus, not the Goldbach target.

Thus
\[
\mathcal P_R(N)
=\int_{\mathfrak m_K}A(\alpha)V_R(\alpha)e(-N\alpha)d\alpha
+O_{A,K}(NL^{-A}),
\tag{5.3}
\]
where `\mathfrak m_K=[0,1]\setminus\mathfrak M_K`.

## 6. Exact q-cross L2 energy

Preserve every q-cross term before using Parseval. From (1.2),
\[
\begin{aligned}
\|V_R\|_2^2
&=\sum_{q_1,q_2}c_R(q_1)c_R(q_2)
\sum_{q_1m_1=q_2m_2<N}\mu(m_1)\mu(m_2)\\
&=\sum_{y<N}
\left(\sum_{q\mid y}c_R(q)\mu(y/q)\right)^2\\
&=\boxed{\sum_{y<N}\nu_R(y)^2}.
\end{aligned}
\tag{6.1}
\]
So exact q-cross cancellation **does survive** positive quadraticization if one expands it exactly; its entire effect is to remove selector-excluded fibers. The result is the positive squarefree energy of retained fibers, not an extra small factor.

Finite checks:

- `(R,N)=(5,120)`: q-cross energy = selector energy = `63`;
- `(7,180)`: both `95`;
- `(10,240)`: both `134`.

No q triangle inequality was used in (6.1).

## 7. A proved minor-arc L2 floor

Every prime `p>R` is retained:
\[
s_R(p)=1\le R,
\qquad
\nu_R(p)=\mu(p)=-1.
\]
Hence
\[
\|V_R\|_2^2
\ge \pi(N)-\pi(R).
\tag{7.1}
\]
An elementary binomial-coefficient argument gives `\pi(x)\gg x/\log x`: since
\[
\binom{2n}{n}\ge \frac{4^n}{2n+1}
\]
and every prime exponent in the central binomial coefficient is at most `\lfloor\log_p(2n)\rfloor`,
\[
\binom{2n}{n}\le(2n)^{\pi(2n)}.
\]
Therefore `\pi(2n)\gg n/\log n`. Since `R=N^{o(1)}`, trivially `\pi(R)\le R=o(N/L)`. Thus
\[
\boxed{\|V_R\|_2^2\gg N/L.}
\tag{7.2}
\]

Now use G267's major-arc sup bound (5.1) and
\[
\operatorname{meas}(\mathfrak M_K)\ll L^{2K}/N.
\]
For arbitrary fixed `C`,
\[
\int_{\mathfrak M_K}|V_R|^2
\ll N L^{2K-2C}.
\]
Choose `C>K+2`; this is `o(N/L)`. Combining with (7.2),
\[
\boxed{
\int_{\mathfrak m_K}|V_R(\alpha)|^2d\alpha
\gg N/L.
}
\tag{7.3}
\]
This is a genuine minor-arc lower bound for the **full signed selector factor**, after all q-cross cancellation has been retained exactly.

## 8. Minor-arc norm threshold

For the prime factor,
\[
\|A\|_2^2=\sum_{n<N}\Lambda(n)^2
\le L\sum_{n<N}\Lambda(n).
\]
The elementary Chebyshev bound `\sum_{n\le x}\Lambda(n)\ll x` follows from central-binomial bounds on `\psi(2x)-\psi(x)` and dyadic summation. Hence
\[
\|A\|_2\ll\sqrt{NL}.
\tag{8.1}
\]
A separate-factor `L^2\times L^2` closure using this standard/global prime norm would require
\[
\boxed{
\|V_R\|_{L^2(\mathfrak m_K)}
=o(\sqrt N/L^{3/2})
}
\tag{8.2}
\]
to force `o(N/L)`.

But (7.3) gives
\[
\boxed{
\|V_R\|_{L^2(\mathfrak m_K)}
\gg\sqrt N/L^{1/2},
}
\tag{8.3}
\]
which is larger than (8.2) by a full factor `L`.

Thus the hoped-for gain cannot come from making the full selector Fourier factor small in minor-arc L2. This remains true even though q-cross terms were preserved exactly, rather than triangle-summed.

This is not a lower bound for the actual mixed integral in (5.3). A joint signed bilinear theorem correlating `A` and `V_R`, or a theorem proving an exceptionally small *prime* minor-arc norm in precisely the relevant geometry, is not ruled out. What is ruled out is the natural separate-factor strategy whose selector-side norm is supposed to become small from c_R cancellation.

## 9. Fixed-N audit and first exact obstruction

The circle variable `alpha` is integrated only to extract the one prescribed coefficient `N`. Neither (2.2), (6.1), nor the minor-arc split averages `N`.

The first exact obstruction is therefore:

> The full signed `c_R` aggregate has no unspent q-cross cancellation on selector-retained Fourier coefficients. Exact recombination turns it into the restricted Möbius transform (2.2); exact q-cross L2 turns it into positive retained energy (6.1), and that energy has the minor-arc floor (7.3). Route120/123 moments act only on the exclusion projector and cannot suppress the live retained spectrum.

This is sharper than G267's localized q=1 no-go because it answers the full-aggregate question without isolating q and without using positive q-Cauchy as a hidden shortcut.

## 10. Status classification

- exact Fourier selector projector (2.2): `proved_lemma`;
- general multiplier/retained-fiber invariance (3.2)–(3.4): `proved_lemma`;
- exact q-cross energy identity (6.1): `proved_lemma`;
- finite algebra checks: `finite_verified`;
- logarithmic major-arc evacuation: `literature` + certified project lemma G267, with primary theorem independently audited;
- minor-arc L2 floor (7.3): `proved_lemma` from Parseval, elementary prime-count lower bound, and G267 major-arc sup estimate;
- closure of the mixed minor-arc integral: `open`;
- Goldbach: `open`.

## 11. Finalization ledger

- Final RESULT content hash before read-only freeze: `15b47f21cd172013f5c4b66c1b41b8af5f2f673960bb5699b56177c844e1d0d2`.
- Child-owned file set: exactly `outputs/G311/RESULT.md` and `outputs/G311/TRACE.md`.
- Required RESULT sections present; no trailing whitespace; `git diff --check -- outputs/G311` clean.
- Final secret scan and read-only freeze/hash recheck are performed after this ledger without modifying RESULT.md.
