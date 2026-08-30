# G386 TRACE — very-small-prime collar after direct FS deletion

Date: 2026-08-30
Durable child: `goldbach-g386-260830`
Logical session: `s_422dbceafe59975426c8c208`

## 0. Scope / reading discipline

Task: assuming the direct Fouvry–Shparlinski component on its certified/candidate windows, study the residual primitive squarefree cores whose every peeled-prime tag remains in the very-small range, especially
\[
\tau\le 3\beta-\frac32
\]
in the first post-BC strip.

Read independently before drafting:
- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G386.md`;
- parent Routes143 and 146–152;
- G356 and the prior balanced-core theorem-interface audits G368–G370;
- primary Fouvry–Shparlinski 2011 Lemmas 2.3–2.4, Corollary 2.6 and §3.2 from the cached primary text/PDF;
- primary Wright 2026 fixed-factor Kloosterman-fraction theorem.

I did **not** read `outputs/G385/RESULT.md` or `TRACE.md`. No Lean/lake and no push. Deliberate project writes are confined to `outputs/G386`.

Goldbach remains OPEN.

## 1. Residual collar geometry

In the first post-BC strip
\[
\frac{10}{19}<\beta<\frac{15}{28},
\]
Route153/Route149 controls every tagged prime scale strictly above
\[
s:=3\beta-\frac32.
\]
Therefore an entire squarefree `u\asymp N^\beta` fiber can remain wholly in the very-small tagged collar only if every prime divisor obeys, at exponent level,
\[
P^+(u)\le N^{s+o(1)}.
\tag{1.1}
\]
All statements below are used with fixed positive margins, so the harmless `o(1)` boundary slack can be absorbed.

This is substantially smoother than the older G356 condition `P^+(u)<N^{1/4}`.

## 2. Forced number of prime factors

Let `u` be squarefree and satisfy (1.1). Since `u\asymp N^\beta`, if `n=\omega(u)` then
\[
N^{\beta-o(1)}\ll u\le N^{sn+o(1)},
\]
so
\[
\boxed{\omega(u)\ge \left\lceil \frac\beta s-o(1)\right\rceil.}
\tag{2.1}
\]
The exact threshold equations are
\[
\frac\beta{3\beta-3/2}=6\iff \beta=\frac9{17},
\]
\[
\frac\beta{3\beta-3/2}=5\iff \beta=\frac{15}{28}.
\]
Hence, with fixed margin,
\[
\boxed{\omega(u)\ge7\quad\left(\frac{10}{19}<\beta<\frac9{17}\right),}
\tag{2.2}
\]
while
\[
\boxed{\omega(u)\ge6\quad\left(\frac9{17}<\beta<\frac{15}{28}\right).}
\tag{2.3}
\]
At the transition equality the strict-margin formulation decides the endpoint; no equality-line theorem is claimed.

Thus the deep-small residual is obligatorily many-prime.

## 3. A stronger first-crossing factorization

Put
\[
\boxed{t:=\frac34-\beta.}
\tag{3.1}
\]
List the prime divisors of `u` in any fixed deterministic order and multiply them until the running product first exceeds `N^t`. Call the first-crossing product `d` and set `e=u/d`.

Because each selected prime is at most `N^s`, first crossing gives
\[
N^t<d\le N^{t+s+o(1)}.
\]
Since `u\asymp N^\beta`,
\[
N^{\beta-t-s-o(1)}\le e<N^{\beta-t+o(1)}.
\]
But the chosen `t` has the exact identities
\[
\beta-(t+s)=t,
\qquad
\beta-t=t+s.
\]
Therefore
\[
\boxed{N^{t-o(1)}<d,e\le N^{t+s+o(1)}.}
\tag{3.2}
\]
This is a symmetric balanced interval much tighter than G356's generic `[u^{1/3},u^{2/3}]` conclusion.

For every
\[
\frac{10}{19}<\beta<\frac{15}{28}
\]
one has
\[
t>s,
\qquad
t+s<\frac32-2\beta,
\tag{3.3}
\]
because both are equivalent to `\beta<9/16`, which holds throughout this strip. Hence **both composite factors land strictly inside the direct-FS good length interval**
\[
\boxed{s<\log_N d,\log_N e<\frac32-2\beta.}
\tag{3.4}
\]
Also
\[
t>2s\qquad(\beta<15/28),
\]
so neither `d` nor `e` can be made from only one or two primes satisfying (1.1). Thus, with fixed margin,
\[
\boxed{\omega(d),\omega(e)\ge3.}
\tag{3.5}
\]
Squarefreeness gives `(d,e)=1`, and exact multiplicativity gives
\[
\boxed{\kappa(u)=\kappa(d)\kappa(e).}
\tag{3.6}
\]

This is the main positive structural lemma of G386.

## 4. Why the favorable lengths do not automatically create an FS theorem call

The difficulty is no longer factor lengths. It is the **selector** defining which divisor pair `(d,e)` represents `u`.

For a concrete deterministic order, write `\Xi(d,e)` for the indicator that `de=u` and `d` is exactly the first prefix whose product crosses `N^t`. Then the exact coefficient is
\[
\kappa(d)\kappa(e)\Xi(d,e).
\tag{4.1}
\]
The selector is not an outer-only coefficient in any obvious ordering:

- with primes ordered increasingly, the condition includes that all primes placed in `d` precede all primes left in `e`, equivalently a cross-condition involving `P^+(d)` and `P^-(e)`;
- decreasing order gives the symmetric cross-condition;
- an arbitrary fixed order replaces prime-size comparison by a different cross-condition between the two prime sets.

Thus the first-crossing identity is deterministic but not one-variable separable.

Fouvry–Shparlinski Lemma 2.4 allows one fixed arithmetic coefficient sequence in the inner reciprocal variable and variable **magnitude cutoffs** `M_ell`. G381's bounded-variation repair legally absorbs analytic `(q,ell)`-dependent weights into such cutoffs, but it does not turn an outer-dependent roughness/prime-membership condition on the inner factor into one fixed sequence.

Therefore the statement

> “both selected factors have theorem-good lengths, so apply Lemma 2.4 to them”

is not currently legal.

## 5. Other exact decompositions and why they do not remove the selector problem

### 5.1 Full convolution

The exact identity
\[
\kappa(u)=\sum_{de=u}\mu(d)\mu(e)
\tag{5.1}
\]
has perfectly separated coefficients, but it includes every divisor split, including `d=1` and `e=1`. The deep-small geometry only guarantees that **some** balanced split exists; it does not force every term in (5.1) into the good interval. Localizing (5.1) positively therefore reintroduces the endpoint problem isolated in G356/G370.

### 5.2 Uniform weighting over all balanced divisors

One could average over all balanced divisors and divide by their count. The denominator is the number of qualifying divisors of the particular `u`, so the normalization depends on the joint product `de`. It is again a coupled selector.

### 5.3 Largest-prime / first-crossing rules

A largest-prime rule is exact but its complement is defined by an outer-dependent smoothness condition. The first-crossing rule improves the lengths dramatically, but the cross-order condition is the same type of coupling.

### 5.4 Randomized / weighted selections

Bernoulli divisor splitting gives the exact separated identity
\[
\kappa(u)=\sum_{de=u}\kappa(d)\kappa(e)z^{\omega(d)}(1-z)^{\omega(e)},
\tag{5.2}
\]
for squarefree `u` and any fixed `z`, because the weights sum to one over all prime assignments. This is useful algebraically, but its mass is spread over good and bad factor lengths. Restricting (5.2) to the good window again requires a `u`-dependent normalization or leaves an uncontrolled complementary mass.

A sequential randomized first-crossing process gives an exact partition of unity, but after grouping the selected primes into one factor its stopping probability depends on both selected and residual prime sets. It therefore does not produce the fixed-inner-coefficient FS interface for free.

So none of these identities proves whole-anatomy deletion with currently audited two-variable theorems.

## 6. Existing theorem-scale stress tests remain too weak

### 6.1 Coefficient-blind reciprocal Fourier bound

Even granting zero-cost removal of `\Xi`, the standard separated two-factor Fourier estimate from G356/G370 yields after complete modulus and Poisson restoration
\[
A^{3/2}M^{1/2}N^{o(1)}.
\]
At `A=N^{1/2}` this has exponent
\[
\boxed{\frac34+\frac\beta2>1}
\tag{6.1}
\]
throughout the post-BC strip. Thus favorable factor lengths alone do not rescue coefficient-blind orthogonality.

### 6.2 Wright fixed-factor theorem

G368's legal Wright orientation has first-term exponent
\[
W_1=\alpha+\frac78\beta+\frac58\delta,
\]
where `D=N^delta` is the smaller fixed factor. G386 strengthens the lower bound to `\delta\ge t=3/4-\beta`. At `\alpha=1/2`, therefore
\[
\boxed{W_1\ge \frac{31}{32}+\frac\beta4>1.}
\tag{6.2}
\]
So even the stronger very-small-core balance does not make the published fixed-factor theorem sufficient.

These are method-specific no-go calculations, not lower bounds for the arithmetic sum.

## 7. Weakest theorem-facing target isolated by G386

The deep-small collar no longer needs a theorem for arbitrary factor pairs. The weakest natural target is a theorem for **one exact selector-coupled aggregate**.

For fixed even `N`, let
\[
A=N^{1/2},\quad M=N^\beta,\quad H\asymp AM/N,
\]
with `10/19<beta<15/28` by fixed margin. Put `s=3beta-3/2`, `t=3/4-beta`, and let `Xi_{s,t}(d,e)` be one fixed canonical first-crossing selector on squarefree `u=de\asymp M` satisfying `P^+(u)\le N^s`.

A sufficient new estimate is
\[
\boxed{
\begin{aligned}
\frac1H\sum_{0<|j|\ll H(\log N)^C}
\sum_{q\asymp N^{1/2}}\mu(q)
\sum_{d,e}&\kappa(d)\kappa(e)\Xi_{s,t}(d,e)
W(q,d,e,j)\\
&\times e_q(Nj\overline{de})
=o(N/\log N),
\end{aligned}}
\tag{7.1}
\]
on the primitive reduced layer, uniformly for every fixed adversarial even `N`, with the inherited smooth weights and coprimalities.

The selector itself enforces
\[
N^t<d,e\le N^{t+s+o(1)},\qquad\omega(d),\omega(e)\ge3.
\]
No uniformity over arbitrary selector multipliers is required. In particular the theorem need not permit isolation of the `d=1` endpoint.

Combined with the certified tagged-prime deletion above `s`, such a theorem would remove the primitive squarefree very-small anatomy in the first post-BC strip. Other gcd/nonprimitive/squarepart layers remain separate obligations.

## 8. Exact checker

`outputs/G386/checker.py` verifies with exact rational arithmetic:
- the `omega>=7` / `omega>=6` transition values `9/17` and `15/28`;
- the symmetric first-crossing identities;
- `t>s`, `t+s<3/2-2beta`, and `t>2s` in the first post-BC strip;
- the Wright first-term lower bound `31/32+beta/4>1`;
- the generic Fourier exponent `3/4+beta/2>1`.

These are exact algebraic guardrails, not an asymptotic proof.

## 9. Provisional/final verdict

**Positive structural lemma, negative current-theorem completion.**

The very-small residual is forced to have at least six prime factors, and before `beta=9/17` at least seven. More strongly, it admits a canonical `3+3`-or-better factorization into two factors whose lengths both lie inside the direct-FS good window. This is a genuine strengthening of G356's generic balance.

However the exact first-crossing choice carries a joint selector that the audited Fouvry–Shparlinski interface does not absorb, while the currently available selector-free/fixed-factor reciprocal bounds remain polynomially too weak. Therefore G386 does **not** delete the collar.

The remaining target is the selector-aware aggregate (7.1), not a generic Bettin–Chandee retry.

Goldbach remains OPEN.
