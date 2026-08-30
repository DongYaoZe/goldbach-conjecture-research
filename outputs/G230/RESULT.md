# G230 RESULT — giant-prime exposure gives a sharp theorem-interface no-go

Date: 2026-08-30
Task: `G230 — constructive theorem search for the ordinary giant-prime cutoff boundary`
Status: **completed research child; outcome (b)**
Goldbach: **OPEN**

## Executive conclusion

Granting Route106, exposing the unique giant crossing primes **before** Cauchy does materially sharpen the analytic object, but it does not put the natural ordinary double-boundary sector into any presently cited theorem.

The main new result is an exact coordinate plus an exact exponent no-go.

For every macroscopic Route106 crossing `c>R^2`,

\[
c=pm,\qquad p=P^+(c)>R,\qquad m\le R,
\]

uniquely.  In the first post-Bettin–Chandee corridor

\[
\boxed{\frac{17}{33}<t<\frac9{17}},
\]

the crossing prime has size `p=N^{t+o(1)}` and is larger than `sqrt(N)`.  Hence, for an `N`-scale additive summand, `p` is automatically the unique largest prime factor of the **total summand**, so the largest-first Route106 identity gives a clean, multiplicity-free first-toggle form.  On both sides the central ordinary block is

\[
\boxed{
\begin{aligned}
\mathcal A
={}&\sum_{m_1,m_2\le R}\mu(m_1)\mu(m_2)
\sum_{\substack{p_i\ {
m prime}\\p_im_i\sim N^{t_i}}}
\sum_{\substack{b,d\\p_1m_1b+p_2m_2d=N}}
\log b\log d,
\end{aligned}}
\tag{1}
\]

with

\[
p_i=N^{t_i+o(1)},\qquad
b,d=N^{1-t_i+o(1)},
\qquad
\frac{8}{17}<1-t_i<\frac{16}{33}.
\tag{2}
\]

The second-toggle residual on such a summand has crossing-prime exponent at most `1-t<16/33+o(1)`, so it lies strictly below the Route097 central boundary corridor.  Thus (1) is the correct canonical theorem-facing form for the central double-giant first-toggle block; it is not the old pre-Route106 `M_R` anatomy.

No current cited theorem covers (1) on a positive-density central sector.

## Exact general macroscopic boundary form

For completeness, the symmetric Route106 identity retains all boundary multiplicities.  If `y=cb`, `c=pm>R^2`, `k=omega(y)>=2`, then `kappa_R(c)=1` and the exact crossing weight is

\[
W_R(c,b)=
\frac1{\omega(cb)}
\left(
\log b+
\frac1{\omega(cb)-1}
\log\frac{\operatorname{rad}(b)}{(\operatorname{rad}(b),c)}
\right).
\tag{3}
\]

Because `mu(pm)=-mu(m)`, the macroscopic/macroscopic ordinary boundary contribution is exactly

\[
\boxed{
\sum_{m_1,m_2\le R}\mu(m_1)\mu(m_2)
\sum_{p_1,p_2\ {
m prime}}
\sum_{\substack{b,d\\p_1m_1b+p_2m_2d=N}}
W_R(p_1m_1,b)W_R(p_2m_2,d),
}
\tag{4}
\]

with the conditions `p_i m_i>R^2`, squarefree `m_i`, and `omega(p_i m_i b_i)>=2` on each displayed side; the omitted `omega=1` cases are exactly the prime-power collar treated next.  If desired the prime unit weight is exactly `Lambda(p_i)/log p_i`, so all prime-log denominators are explicit before any distribution theorem is invoked.

The `omega(y)=1` prime-power collar is negligible: Route106 gives `Q_R(p^e)=-(e-1)log p`, there are only `N^{1/2+o(1)}` proper prime powers, and `|Q_R(n)|<=tau(n)log N=N^{o(1)}log N`, giving `o(N/log N)` for every additive pair involving such a collar.

## Sharp theorem-interface check

Let `t_1,t_2` lie in the central corridor.  The following failures are exact exponent failures, not heuristic objections.

### 1. Classical prime Bombieri–Vinogradov

Fixing the second boundary modulus `q=p_2m_2`, and then fixing the first dense factor, exposes `p_1` in an arithmetic progression modulo `q` (up to a subpower gcd split).  Prime BV would require

\[
t_2<\frac{t_1}{2}.
\]

But

\[
t_2>\frac{17}{33},\qquad
\frac{t_1}{2}<\frac9{34}.
\]

Impossible.  Applying square-root distribution to the whole convolution `p_1 b` also stops at modulus exponent `1/2`, below the boundary corridor.

### 2. Maynard III

For Maynard's Zhang-type proposition, write the outer modulus as `Q_1Q_2=X^{1/2+delta}` with `X=p_1b=N^{1+o(1)}`.  The exact hypotheses include

\[
Q_1^7Q_2^{12}<X^{4-10\varepsilon},
\qquad
X^{2\delta+\varepsilon}Q_1<N_M<X^{1-\varepsilon}/Q_1.
\]

The boundary modulus is `p_2m_2`, giant prime times subpower.

- If `Q_1` is subpower and `Q_2` is the giant prime, the first inequality forces `12t_2<4`, i.e. `t_2<1/3`.
- If `Q_1` is the giant prime and `Q_2` is subpower, the modulus inequality is compatible, but taking the dense factor `b` as the SW variable forces
  \[
  t_1+3t_2<2.
  \]
  Yet throughout the corridor
  \[
  t_1+3t_2>4\cdot\frac{17}{33}=\frac{68}{33}=2+\frac2{33}.
  \]
  Taking the giant `p_1` as the SW factor instead forces `t_1<1-t_2`, also impossible.

Maynard's other factorable-modulus interfaces still need a genuine polynomial-scale intermediate divisor; `pm` with `m=N^{o(1)}` has none.

### 3. Yang 2026

The natural mapping is

\[
\text{prime slot}=p_1,\qquad
l=b,\quad \nu=1-t_1,\qquad
\text{unrestricted modulus }d=p_2m_2,\quad\theta=t_2.
\]

Yang Theorem 1.2 requires `theta<nu-epsilon`, but

\[
t_2-(1-t_1)=t_1+t_2-1>\frac1{33}.
\]

Putting the giant boundary into Yang's well-factorable slot fails structurally: at a balanced factorization of the level, a sequence supported on `q=pm`, `m=N^{o(1)}`, cannot be well-factorable because every divisor is either subpower or giant.  Yang's displayed constant is also for fixed residue `a`, while the Goldbach coordinate has a growing target residue; the exponent failure already suffices.

### 4. Fouvry–Radziwill and Wright

Here the convolution is `p_1*b` of total size `X=N^{1+o(1)}` and the actual short-factor exponent is

\[
1-t_1\in\left(\frac8{17},\frac{16}{33}\right).
\]

Wright's improved condition (i) is

\[
N_{\rm short}\le Q^{-33/28}X^{17/28-\varepsilon}.
\]

At the **lower boundary endpoint** `t_2=17/33`, its allowed short exponent is exactly

\[
\frac{17}{28}-\frac{33}{28}\frac{17}{33}=0.
\]

Inside the corridor it is negative.  Wright's alternatives require `Q<=X^{45/89-epsilon}`, where

\[
\frac{45}{89}=0.505617\ldots<\frac{17}{33}.
\]

FR has the same exact seam:

\[
N_{\rm short}\le Q^{-11/12}X^{17/36-\varepsilon},
\]

and at `t_2=17/33`

\[
\frac{17}{36}-\frac{11}{12}\frac{17}{33}=0.
\]

Its alternatives require `Q<=X^{53/105-epsilon}`, with `53/105=0.504761...<17/33`.

Thus `17/33` is simultaneously the lower post-BC boundary exponent and the FR/Wright super-square-root endpoint reached only when the short convolution factor has collapsed to subpower size.  G230 instead has a dense factor of exponent about `0.47--0.485`.

## Why circle-method Cauchy is not enough

For the canonical block define

\[
F_i(\alpha)=\sum_{m\le R}\mu(m)
\sum_p\sum_b\log b\,e(\alpha pmb).
\]

Then the fixed-`N` block is `int F_1(alpha)F_2(alpha)e(-N alpha)dalpha`.

Already on the legal `m=1` subpiece, with `P=N^t`, `B=N^{1-t}`, `t>1/2`, the giant prime is unique in each product `pb<=N`, so Parseval gives

\[
\int_0^1|F_{m=1}(\alpha)|^2d\alpha
\asymp
\frac P{\log P}\,B(\log B)^2
\asymp N\log N.
\]

Raw Cauchy therefore lives at scale `N log N`, not `o(N/log N)`.  A successful circle method would require a genuine signed bilinear prime×dense minor-arc theorem, not an early L2 absolute value.

This is consistent with G226: the reason to expose `p` first is precisely to avoid collapsing back to the large second moment of a generic boundary coefficient.

## Multiple crossings

Route106 gives

\[
\kappa_R(c)\ge2\Longrightarrow c\le R^2=N^{o(1)}.
\]

This branch lies very safely inside ordinary prime/Möbius BV modulus ranges at the **one-variable discrepancy** level.  That is a real partial interface.  It does not by itself estimate the simultaneous reflected fixed-`N` boundary correlation, because the opposite-side Route106 weight remains on the complementary quotient.  I therefore do not count it as a certified positive-density `o(N/log N)` sector.

## The exact gap between existing theorem families

The central G230 block has the combination

\[
\boxed{
\text{near-balanced prime×dense convolution}
\quad + \quad
\text{prime×subpower nonfactorable outer modulus}.
}
\]

Current sources split around this intersection:

- Maynard can treat near-balanced convolutions beyond `1/2`, but needs polynomial-scale modulus factorability.
- FR/Wright can treat general outer moduli beyond `1/2`, but need an extremely short SW convolution factor.
- Yang allows one unrestricted modulus factor, but requires it shorter than the nonprime convolution factor and retains well-factorability on the other modulus slot.
- Classical BV remains at square-root level.

No cited theorem supplies both freedoms simultaneously.

## Minimal new theorem that would suffice

The literal missing theorem is an estimate for the exact Route106 boundary correlation (4).  For example, uniformly for a compact central corridor

\[
17/33+\eta\le t_i\le9/17-\eta,
\]

a theorem of the form

\[
\boxed{
\mathcal B_R(C_1,C_2;N)\ll_{A,\eta}N(\log N)^{-A},
}
\tag{5}
\]

where `mathcal B_R` is (4) with the exact weight (3), would directly close the corresponding ordinary macroscopic/macroscopic boundary block.  Merely `o(N/log N)` would already suffice at the target scale.

A more reusable standard-form input would be a maximal dispersion theorem for the convolution

\[
a_{P,B}(n)=\sum_{\substack{pb=n\\p\sim P\ {
m prime}\\b\sim B}}\log b
\]

to the special modulus family

\[
\mathcal Q_R(Q)=\{q\sim Q:q=pm,\ p=P^+(q),\ m\le R,\q>R^2\},
\]

in the near-balanced range

\[
P=X^{t+o(1)},\quad B=X^{1-t+o(1)},\quad Q=X^{s+o(1)},
\qquad
17/33+\eta\le t,s\le9/17-\eta.
\]

The desired theorem is

\[
\boxed{
\sum_{q\in\mathcal Q_R(Q)}
\max_{Y\le X}
\left|
\sum_{\substack{n\le Y\\n\equiv a\ (q)}}a_{P,B}(n)
-\frac1{\phi(q)}
\sum_{\substack{n\le Y\\(n,q)=1}}a_{P,B}(n)
\right|
\ll_{A,\eta}\frac{X}{(\log X)^A},
}
\tag{6}
\]

uniformly for the growing Goldbach residue and subpower gcd multipliers.

The maximal form permits the canonical quotient `log d` weight in (1) by Abel summation.  The associated principal terms must remain signed until the `mu(m)/phi(m)` boundary recombination; I did not certify every gcd/dyadic detail of that final principal-term bookkeeping in G230.  Therefore (5) is the literal sufficient statement, while (6) is the cleanest standard dispersion theorem that attacks the newly isolated analytic gap.

## Final classification

- Exact giant-prime boundary coordinate after Route106: **DERIVED**.
- Exact general multiplicity/log weights: **DERIVED**.
- Clean central largest-first double-giant form: **DERIVED**.
- Proper prime-power collar: **NEGLIGIBLE**.
- Positive-density ordinary boundary sector proved `o(N/log N)` from current sources: **NONE CERTIFIED**.
- Central post-BC theorem-interface no-go: **CERTIFIED at the level of exact stated theorem hypotheses**.
- Missing analytic input: **near-balanced prime×dense dispersion to prime×subpower moduli beyond `1/2`, preserving signed boundary structure before Cauchy**.
- Goldbach conjecture: **OPEN**.

Full derivations, source hashes, and rational endpoint checks are in `outputs/G230/TRACE.md`.
