# G141 RESULT  --  whole-complement promotion coverage classification

Date: 2026-08-29  
Durable child: `goldbach-g141-260829`  
Logical session: `s_0ba566f5bda06203325c01a5`

**Status: exact partial transport confirmed and quantified; current theorem coverage is only a partial/root-scale phenomenon and does not reach the genuinely nontrivial near-linear complement sector. This is not a proof of Goldbach.**

No Lean/lake command was run. No push was performed. All G141-created files are under `outputs/G141`.

## 1. Executive verdict

G125's whole-complement escape is genuine.  If
\[
m=N-n,\qquad M<m\le 2M,
\]
then, up to harmless shell endpoints,
\[
\sum_{M<m\le2M}\lambda_m\Lambda(N-m)
=
\sum_{M<m\le2M}\lambda_m
\sum_{\substack{N-2M\le n<N-M\\ n\equiv N\pmod m}}\Lambda(n).
\tag{1}
\]
The modulus in (1) is the **entire complement** `m`, not a proper factor of it.  This removes the reflected quotient exactly.

For the actual G99 least-prime packet, grouping all factorizations with the same whole complement gives
\[
\lambda_\alpha(m)
=
{\bf 1}_{\substack{\mu^2(m)=1,\ \Omega(m)\ge2\\ P^-(m)\le\alpha}}
H_\alpha(m),
\qquad
H_\alpha(pr)=\sum_{u\mid r}\mu(u)B_p(u),
\tag{2}
\]
where `p=P^-(m)`, `m=pr`, and
\[
B_p(u)=
\begin{cases}
0,&u\le\alpha/p,\\
\log(pu),&\alpha/p<u\le\alpha,\\
\log p,&u>\alpha.
\end{cases}
\tag{3}
\]
Hence
\[
|\lambda_\alpha(m)|\le \tau(m)\log N.
\tag{4}
\]
This is the actual modulus weight to be tested; replacing it by `1`, by an arbitrary separable model weight, or by a weight on only a factor of `m` is not a valid G141 reduction.

The strong theorem-level coverage for the **exact prime AP discrepancy with growing Goldbach residue** is, after primitive/nonprimitive cleanup,
\[
\boxed{\mathcal C_{\rm strong}
=\mathcal C_{\rm BV}\ \cup\ \mathcal C_{\rm Poly,smooth}\ \cup\ \mathcal C_{\rm Maynard,AU}.}
\tag{5}
\]
Here `BV` is the classical all-factorization root-minus-log region; `Poly,smooth` is the strong smooth-squarefree uniform-residue baseline of D.H.J. Polymath quoted explicitly in Maynard III; and `Maynard,AU` is Maynard III's strong three-factor AlmostUniform region.  I include the Polymath baseline to avoid understating the current uniform-residue landscape even though it is not one of the four named new families in the task.  The other audited families do not enlarge (5) for the actual G141 packet:

- Maynard's completely uniform **two-factor** prime theorem has only the weak error `delta*pi(x)+x(loglog x)^2/log^2 x`; after passing back to `Lambda` it does not beat the live `N/log N` or conservative `N/log^2 N` margins.
- ABL PrimeAP accepts the growing residue `N`, but its outer modulus average is an unweighted/specially congruence-restricted **signed** average.  It does not accept (2), and ABL Type II places arbitrary coefficients in the multiplicative prime variable, not on the modulus.
- Runbo Li Theorems 1.1 and 5.5 accept divisor-bounded product weights on two/three modulus factors and have excellent logarithmic errors, but the prime theorems are for a **fixed nonzero integer residue**.  `a=N\asymp x` is not legal as `N` varies.  In addition, (2) is not automatically a product of factor weights when the modulus is genuinely split.
- Wright's unbalanced-convolution estimates have an absolute modulus average, but require `|a|<=X/12` (Cor. 1.1.5, cases (i),(ii)) or much smaller, while the dispersion theorem requires `|a|<=X/3`.  In the whole-complement AP the common representative is `a=N` and the prime-variable endpoint satisfies `X\lesssim N`, so the residue-size hypothesis fails.  Replacing `N` by `N-k_m m` makes the representative depend on the modulus and is not the theorem stated.  Wright also supplies convolution estimates, not a packaged full-prime theorem closing all Heath-Brown cells.

There are therefore two different meanings of "smallest residual", and they should not be conflated:

1. **Theorem-interface residual.**  It begins immediately above the BV logarithmic root boundary among moduli that do not possess a Maynard-legal three-factor split.  A concrete surviving subfamily is
   \[
   m=p\ell\asymp \frac{N^{1/2}}{(\log N)^B},
   \qquad p=N^{o(1)}\le\alpha,\quad \ell\ \text{prime},
   \tag{6}
   \]
   chosen primitive, just above the relevant BV cutoff.  On this family `lambda_alpha(m)=-log p`, so it is a genuine nonzero part of the actual packet.  It is not a fake "prime modulus" example outside the least-prime sector.

2. **Project-relevant residual after trivial size disposal.**  From (4), the elementary divisor mean gives for one shell
   \[
   \sum_{M<m\le2M}|\lambda_\alpha(m)\Lambda(N-m)|
   \ll (\log N)^2\sum_{m\asymp M}\tau(m)
   \ll M(\log N)^3.
   \tag{7}
   \]
   Thus every shell with, say,
   \[
   M\le \frac{N}{(\log N)^6}
   \tag{8}
   \]
   is already `O(N/log^3 N)`, safely below the conservative `N/log^2 N` cell margin, without any AP theorem.  All current Maynard/ABL/Runbo/Wright large-modulus ranges are polynomially sublinear (`N^{1/2+small}`, with Runbo's cited trilinear prime range reaching only `N^{17/32}` and Wright's relevant convolution exponents only slightly above `1/2`).  Hence their whole-complement ranges lie completely inside the trivially disposable region (8).

The genuinely nontrivial whole-complement shells are therefore near-linear,
\[
\boxed{M>N/(\log N)^6\quad\text{(up to an inessential choice of log power)}.}
\tag{9}
\]
On those shells the full modulus `m\asymp M=N^{1-o(1)}` is far outside every audited theorem family, independently of factorization.  This is the main G141 conclusion: **the whole-complement escape is exact but does not move the hard frontier.**

## 2. Exact shell transport, with endpoints kept literal

Put
\[
X_+(M)=N-M,\qquad X_-(M)=N-2M.
\tag{10}
\]
For the theorem-sized ranges relevant below, `M=N^{1-c}` for a fixed `c>0`, so `X_\pm=N(1+o(1))` and both are positive.  Equation (1) is then a difference of two ordinary cumulative AP sums at `X_+` and `X_-`.

For a primitive modulus `(m,N)=1`, write schematically
\[
E_X(m;N)=
\sum_{\substack{n\le X\\n\equiv N\pmod m}}\Lambda(n)
-\mathcal M_X(m),
\tag{11}
\]
where `mathcal M_X(m)` is the main term in the theorem being used.  The centered part of the shell is
\[
\sum_{m\asymp M}\lambda_\alpha(m)
\big(E_{X_+}(m;N)-E_{X_-}(m;N)\big).
\tag{12}
\]
Thus every candidate theorem must pass **both** endpoints.  A cumulative `x/log^A x` theorem yields `N/log^A N` at each endpoint, not an `M/log^A N` short-interval error.  That distinction is harmless for the live global/cell margins because `A` is arbitrary in the strong theorems, but it must not be advertised as a relative asymptotic for a root-length shell.

The uncentered physical sum also contains the corresponding weighted main term.  A prime-distribution theorem controls (12); it does not by itself prove cancellation of the deterministic weighted main term.  In the parent centered routes that term must be matched with the route's mean algebra.  G141 does not claim a new evaluation of it.

## 3. Primitive residue cleanup

All four theorem families impose a primitive residue condition in the relevant statements.  Since
\[
(m,N)=(N-n,N)=(n,N),
\]
if `Lambda(n) != 0` and `(m,N)>1`, then `n=p^k` for a prime `p|N`.  There are only
\[
\sum_{p\mid N}O(\log N/\log p)=O((\log N)^2)
\]
such prime powers below `N`.  Together with (4), these nonprimitive terms are `N^{o(1)}` in total and are negligible against `N/log^2 N`.  Hence the theorem audit may legitimately restrict to
\[
\mathcal S_M^*(N,\alpha)
=\{m\in(M,2M]:\mu^2(m)=1,\Omega(m)\ge2,P^-(m)\le\alpha,(m,N)=1\}.
\tag{13}
\]

## 4. Why the actual weight is admissible for absolute-discrepancy theorems

Maynard's strong theorem and BV sum **absolute** AP discrepancies over their modulus families.  Although (4) is not uniformly a fixed power of `log N`, it can be inserted without changing an arbitrary logarithmic saving.

Indeed, split moduli according to `tau(m)<=L^K` and `tau(m)>L^K`, `L=log N`.  On the first set, (4) costs at most `L^{K+1}` and is absorbed by choosing the theorem's `A` larger.  On the second set, use a fixed high divisor moment
\[
\sum_{m\asymp M}\tau(m)^s\ll_s M L^{C_s}
\]
and the trivial/Brun-Titchmarsh bound for a primitive AP discrepancy at `m\le X^{1-\varepsilon}`.  Markov/Holder gives an arbitrarily large logarithmic saving once `K` is chosen in terms of `s` and the requested final power.  Thus the divisor-bounded actual weight is legal for an **absolute** modulus average.

This argument is unavailable for ABL PrimeAP's signed unweighted outer average: an estimate for `sum_q E(q)` does not imply an estimate for `sum_q lambda(q)E(q)` even when `lambda` is bounded.

## 5. Strong coverage set 1: classical BV

Maynard III recalls the classical statement
\[
\sum_{q\le X^{1/2}/(\log X)^{B(A)}}
\sup_{(a,q)=1}
\left|\pi(X;q,a)-\frac{\pi(X)}{\phi(q)}\right|
\ll_A \frac{X}{(\log X)^A}.
\tag{14}
\]
After partial summation, prime-power cleanup, the divisor-weight truncation above, and applying (14) at both endpoints, this strongly controls every factorization type in
\[
\mathcal C_{\rm BV}(M)
=
\mathcal S_M^*(N,\alpha)
\cap\{m:m\le Q_{\rm BV}(X_-)\}
\cap\{m:m\le Q_{\rm BV}(X_+)\},
\tag{15}
\]
with `Q_BV(X)=X^{1/2}/(log X)^B` and `B` enlarged to absorb the fixed logarithmic losses.

No factorization of `m` is required here.

### 5a. Strong smooth-modulus baseline quoted by Maynard III

Maynard III lines 85?89 explicitly recalls the Polymath smooth-modulus estimate: for suitably small `delta>0`,
\[
\sup_{a\in\mathbb Z}
\sum_{\substack{q\le X^{1/2+\delta}\\(q,a)=1\\P^+(q)\le X^\delta}}
\left|\pi(X;q,a)-\frac{\pi(X)}{\phi(q)}\right|
\ll_A \frac{X}{(\log X)^A}.
\tag{15a}
\]
The cited primary paper is D.H.J. Polymath, *New equidistribution estimates of Zhang type*, Algebra & Number Theory 8 (2014), arXiv:1402.0811v3.  Its Theorem 1.1 gives exponent of distribution `1/2+7/300` for large smooth squarefree moduli with CRT-compatible invertible residue classes, with an implied constant independent of those residue classes.  Taking every local class to be the reduction of the same integer `N` gives the Goldbach class.  The weaker consequence (15a), exactly as quoted by Maynard, is enough here.

Because the G99 support is already squarefree, define
\[
\mathcal C_{\rm Poly,smooth}(M)
=\mathcal S_M^*(N,\alpha)
\cap\{m:P^+(m)\le X_-^{\delta},\ m\le X_-^{1/2+\delta}\}
\cap\{m:P^+(m)\le X_+^{\delta},\ m\le X_+^{1/2+\delta}\},
\tag{15b}
\]
for a sufficiently small fixed `delta` allowed by the theorem.  The outer discrepancy sum is absolute, so the actual weight (2) is inserted by the same divisor-moment truncation as for BV and Maynard AU.  This is a genuine additional strong factorization sector.

It does **not** affect the residual constructed below: a root-edge semiprime `m=p ell` with `ell=X^{1/2-o(1)}` has a prime factor far larger than `X^delta`, so it is not smooth.

## 6. Strong coverage set 2: Maynard III AlmostUniform

For `0<delta<1/1000`, Maynard's strong prime theorem uses parameters
\[
Q_1Q_2Q_3=X^{1/2+\delta},
\tag{16}
\]
with
\[
X^{40\delta}<Q_2<X^{1/20-7\delta},
\qquad
\frac{X^{1/10+12\delta}}{Q_2}
<Q_3<
\frac{X^{1/10-4\delta}}{Q_2^{3/5}},
\tag{17}
\]
and proves an `X/(log X)^A` absolute discrepancy sum.  The residue condition is
\[
a\equiv b\pmod{q_1q_2},
\]
with a supremum over `b` and then over compatible `a`.  For Goldbach choose
\[
b=N\pmod{q_1q_2},\qquad a=N\pmod{q_1q_2q_3}.
\tag{18}
\]
Thus the growing residue is **literally legal** on the primitive sector.

Define `A_X(delta)` to be the set of integers `m` for which there exist parameters satisfying (16)-(17) and a factorization
\[
m=q_1q_2q_3,\qquad 1\le q_i\le Q_i.
\tag{19}
\]
Then the exact strong Maynard whole-complement coverage is
\[
\mathcal C_{\rm Maynard,AU}(M)
=
\mathcal S_M^*(N,\alpha)
\cap\mathcal A_{X_-}(\delta)
\cap\mathcal A_{X_+}(\delta),
\tag{20}
\]
with a tiny amount of exponent slack if one wants a single fixed factor box to work at both endpoints.  Since all relevant `M` here are `o(N)`, `X_\pm=N(1+o(1))`, so that endpoint intersection costs no exponent away from theorem boundaries.

Crucially, the theorem sums absolute discrepancies.  One may choose one qualifying factorization (19) for each `m`; the theorem's full tuple sum dominates that selected subfamily.  The least-prime support and the internal divisor sum in (2) do **not** have to be factorized along `q_1,q_2,q_3` after the whole complement has been promoted.

## 7. Maynard's two-factor theorem is only weak coverage

The completely uniform two-factor theorem allows
\[
Q_1\le X^{1/10-3\delta}(\log X)^{-C},
\qquad
Q_2\le X^{4/10+4\delta}(\log X)^C,
\tag{21}
\]
for `q_i\asymp Q_i`, but gives
\[
\sum_{q_1,q_2}\sup_a|E_\pi(X;q_1q_2,a)|
\ll_C
\delta\,\pi(X)+\frac{X(\log\log X)^2}{(\log X)^2}.
\tag{22}
\]
Passing from `pi` to `Lambda` costs a logarithm, so even if `delta` is tiny the second term is of order
\[
\frac{X(\log\log X)^2}{\log X},
\tag{23}
\]
before the actual modulus weight.  This does not beat the live `N/log N` margin, much less the conservative `N/log^2 N` cell margin.  Therefore the factorization set defined by (21) is a **weak/geometric** coverage set only; it is not included in (5).

## 8. ABL: residue and endpoint pass, modulus weight fails

ABL Theorem `PrimeAp` permits
\[
Q\le X^{1/2+\delta_{ABL}},\qquad |a_1|\le X^{1+\delta_{ABL}},
\tag{24}
\]
with arbitrary logarithmic saving.  In the whole-complement range (24), `M=o(N)` and `X_\pm=N(1+o(1))`, so choosing
\[
a_1=N,\qquad a_2=1
\tag{25}
\]
passes the growing-residue and both-endpoint size tests.

But the theorem's outer `q`-sum is a **signed, unweighted** sum (apart from its prescribed congruence `q=c_0 mod c` with `(c_0,c)=1`).  There is no `lambda_q` slot.  The actual support in (2) selects squarefree composite moduli with a moving least-prime condition and gives an arithmetic weight `H_alpha(m)`.  That support cannot be obtained from ABL's allowed fixed small-conductor congruence condition, and signed cancellation over all `q` cannot be restricted to it by triangle inequality.

ABL Proposition `TypeII` does allow divisor-bounded `alpha_m,beta_n`, but those are coefficients of a multiplicative convolution in the **prime variable** `mn`; they are not arbitrary coefficients on the AP modulus `q`.  Therefore
\[
\boxed{\mathcal C_{ABL,actual}=\varnothing}
\tag{26}
\]
for the full actual G141 weighted packet, despite the genuine geometry/residue near-hit.

## 9. Runbo Li: good modulus weights, wrong residue quantifier

Runbo Li Theorem 1.1 has two separated divisor-bounded modulus weights and conditions
\[
Q_1^2Q_2<X^{1-\varepsilon},
\qquad
Q_1^7Q_2^{12}<X^{4-\varepsilon},
\tag{27}
\]
with arbitrary logarithmic saving.  Theorem 5.5 similarly has three divisor-bounded modulus weights in its region `W` and reaches trilinear modulus exponents up to `17/32` in the paper's summary.

However both prime statements say **for any fixed `a in Z\{0}`**.  The Goldbach class is the common integer `a=N\asymp X`, varying with the asymptotic parameter.  G127's audit is therefore decisive: the theorems do not establish the needed uniform family.

Even if one grants the residue issue as a stress test, the grouped weight (2) is only automatically legal by placing the entire `lambda_alpha(m)` into one modulus factor and setting the other factor(s) equal to `1`; that forfeits the beyond-root factorization gain.  A nontrivial split `m=q_1q_2` or `q_1q_2q_3` would require a separate bounded-rank factorization of (2), which is not supplied by the theorem.  Thus
\[
\boxed{\mathcal C_{Runbo,actual}=\varnothing}
\tag{28}
\]
for the growing-residue Goldbach packet.

## 10. Wright: absolute modulus average, but Goldbach residue is too large

Wright Corollary 1.1.5 proves an absolute average over moduli for unbalanced multiplicative convolutions, but cases (i),(ii) require
\[
1\le |a|\le X/12,
\tag{29}
\]
and case (iii) allows only a tiny power of `X`.  The underlying dispersion theorem allows
\[
|a|\le X/3.
\tag{30}
\]
For the whole-complement AP, the only common integer representative across all moduli is `a=N`; at either cumulative endpoint the prime-variable scale is at most `N`, and in the theorem-sized range it is `N(1+o(1))`.  Hence (29)-(30) fail.  Choosing a smaller representative separately modulo each `m` produces `a_m=N-k_m m`, which is a different theorem.

Moreover Wright's packaged results concern an unbalanced multiplicative convolution, not the full prime indicator with every Heath-Brown cell already closed.  Therefore
\[
\boxed{\mathcal C_{Wright,actual}=\varnothing.}
\tag{31}
\]

## 11. Set-theoretic coverage diagram

Let `S_M^*` be (13).  At the level of the exact centered AP discrepancy needed after (1), the audited picture is

```text
S_M^*(N,alpha)
|
|-- C_BV
|     all factorization types
|     m <= X^(1/2)/(log X)^B
|     growing residue N legal
|     strong log^{-A} error
|
|-- C_Polymath,smooth
|     squarefree m <= X^(1/2+delta) with P^+(m) <= X^delta
|     same arbitrary integer residue N legal (uniform CRT classes)
|     actual lambda_alpha(m) absorbable because discrepancy sum is absolute
|     strong log^{-A} error
|
|-- C_Maynard,AU
|     m=q1 q2 q3 with a factorization satisfying (16)-(19)
|     growing residue N legal via compatible suprema
|     actual lambda_alpha(m) absorbable because discrepancy sum is absolute
|     strong log^{-A} error
|
|-- C_Maynard,weak \ (above strong sets)
|     convenient two-factor geometry near 1/10 + 2/5
|     residue legal, actual weight absorbable
|     ERROR TOO WEAK for N/log N or N/log^2 N
|
|-- ABL geometric near-hit
|     q <= X^(1/2+delta_ABL), a1=N legal
|     FAIL: no arbitrary actual modulus weight; signed outer average
|
|-- Runbo geometric/weight near-hit
|     two/three separated modulus weights; strong error
|     FAIL: residue must be fixed as X varies
|     plus no automatic factorization of grouped lambda_alpha across factors
|
|-- Wright convolution near-hit
|     absolute modulus average, strong error on its convolution
|     FAIL: |a| <= X/12 or X/3, while a=N~X
|     plus not a full-prime packaged theorem
|
`-- R_theorem
      S_M^* \ (C_BV union C_Polymath,smooth union C_Maynard,AU)
```

Thus the exact strong coverage union, including the standard smooth-modulus baseline explicitly quoted by Maynard, is (5).

## 12. Smallest theorem-interface residual: root-edge factorization-poor semiprimes

The residual is not merely an abstract bad set.  It contains a very explicit actual least-prime family.

Choose a prime `p<=alpha`, `p=N^{o(1)}`, with `p\nmid N`, and a prime `ell>alpha` with `ell\nmid N`; take
\[
m=p\ell.
\tag{32}
\]
For the live cutoffs (`N^eta` or `exp((loglog N)^3)`), such a primitive `p` exists with `p=O(log N)` because `N` cannot be divisible by every prime much past `log N`.  There are then many eligible `ell` in a dyadic interval of root size.

From (2)-(3), since the only divisors of `r=ell` are `1,ell`,
\[
B_p(1)=0,
\qquad
B_p(\ell)=\log p,
\qquad
\boxed{\lambda_\alpha(p\ell)=-\log p.}
\tag{33}
\]
So this is a nonzero piece of the exact packet.

Now put `m\asymp X^{1/2}/(log X)^B`, just above the BV cutoff.  It is not in Maynard's strong three-factor set.  Indeed a semiprime factorization `m=q_1q_2q_3` has one `q_i=1`.  From (16)-(17),
\[
Q_1Q_3=\frac{X^{1/2+\delta}}{Q_2}
<X^{1/2-39\delta},
\tag{34}
\]
while the other two pair-products are still smaller in exponent (`Q_1Q_2<X^{0.45-O(\delta)}` and `Q_2Q_3<X^{0.12-O(\delta)}`).  Therefore any tuple with one factor `1` has product `<X^{1/2-39\delta}`, whereas
\[
\frac{X^{1/2}}{(\log X)^B}>X^{1/2-39\delta}
\]
for every fixed `delta>0` and all sufficiently large `X`.

The Polymath smooth-modulus baseline also misses this family because its large prime factor satisfies `ell=X^{1/2-o(1)}>>X^delta`.

For the weak Maynard two-factor theorem, the large prime cofactor is
\[
\ell=X^{1/2-o(1)},
\]
which exceeds the allowed `Q_2<=X^{0.4+4delta}(log X)^C` for fixed small `delta`; putting `ell` into `q_1` fails the `X^{0.1}` bound.  ABL, Runbo and Wright fail for the independent interfaces already listed.

Hence the theorem-interface residual begins at the **logarithmic root edge**, not only at `X^{1/2+epsilon}`.

## 13. But that root-edge residual is not the project-hard residual

The hostile normalization check changes the interpretation completely.  Equation (7) shows that root-size shells satisfy
\[
M\asymp N^{1/2+o(1)}
\quad\Longrightarrow\quad
\sum_{m\asymp M}|\lambda_\alpha(m)\Lambda(N-m)|
=N^{1/2+o(1)},
\]
which is vastly smaller than `N/log^2 N`.

More generally, (8) disposes of every complement shell up to `N/log^6 N` by absolute values.  Thus all of the sophisticated theorem-interface distinctions in Sections 5-12 occur in a range which is already harmless for the live route normalization.

Only the top `O(log log N)` dyadic shells with
\[
M>N/(\log N)^6
\]
can evade this crude disposal.  On those shells
\[
m\asymp N^{1-o(1)},
\]
so promoting the whole complement makes the AP modulus nearly as large as the prime scale.  None of Maynard III, ABL, Runbo Li, or Wright supplies a full-prime, growing-residue, actual-weight theorem remotely near this modulus size.

This is the smallest **project-relevant** residual sector.  Its obstruction is primarily complement size, before any delicate factorization issue is even reached.

## 14. Final verdict

The correct refinement of G125 is:

> Whole-complement promotion is an exact algebraic escape from the reflected quotient.  On primitive dyadic shells its strong current AP-discrepancy coverage is `BV union Polymath-smooth union Maynard-III-AlmostUniform`; ABL has the right growing-residue scale but the wrong outer-weight interface, Runbo has useful separated modulus weights but a fixed-residue theorem, and Wright has an absolute modulus average but an incompatible residue-size/product-convolution interface.  The first theorem-interface holes already occur at the BV root edge on factorization-poor semiprimes.  However every polynomially sublinear whole-complement shell, including all ranges reached by these theorems, is already negligible by the elementary bound `O(M log^3 N)` against the route's `N/log^2 N` margin.  The first quantitatively relevant residual is near-linear `m=N^{1-o(1)}`, where the whole modulus is far beyond all audited distribution levels.

So G125's partial escape should be preserved as a correct identity and local transport device, but it should **not** be counted as progress on the hard analytic closure unless a new near-linear-modulus theorem or a different reorganization avoids promoting the entire large complement.
