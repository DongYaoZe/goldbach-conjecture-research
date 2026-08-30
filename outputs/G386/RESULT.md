# G386 RESULT — the direct-FS very-small collar is highly multifactorable, but the exact first-crossing selector remains the theorem obstruction

Date: 2026-08-30
Durable child: `goldbach-g386-260830`

## Verdict

**Positive structural theorem; negative completion with current audited reciprocal tools. Goldbach remains OPEN.**

Assume the certified direct Fouvry–Shparlinski tagged-prime component of Route153. In the first post-Bettin–Chandee strip
\[
\boxed{\frac{10}{19}<\beta<\frac{15}{28}},
\]
the only primitive squarefree `u\asymp N^\beta` fibers for which **every** prime tag can remain below the direct-FS lower frontier satisfy
\[
\boxed{P^+(u)\le N^{s+o(1)},\qquad s:=3\beta-\frac32.}
\]
This forces much stronger anatomy than the old G356 all-small condition.

First,
\[
\boxed{\omega(u)\ge7\quad\left(\frac{10}{19}<\beta<\frac9{17}\right),}
\]
and
\[
\boxed{\omega(u)\ge6\quad\left(\frac9{17}<\beta<\frac{15}{28}\right),}
\]
with equality lines treated as transition collars.

Second, put
\[
\boxed{t:=\frac34-\beta.}
\]
Multiply prime factors in any fixed deterministic order until the running product first exceeds `N^t`; call the selected product `d` and put `e=u/d`. Then
\[
\boxed{N^{t-o(1)}<d,e\le N^{t+s+o(1)},}
\]
and throughout the strip
\[
\boxed{s<t\le\log_N d,\log_N e\le t+s<\frac32-2\beta.}
\]
Thus **both composite factors lie strictly inside the direct-FS theorem-good length interval**. Moreover `t>2s` in the open strip, hence
\[
\boxed{\omega(d),\omega(e)\ge3,}
\]
and, because `u` is squarefree,
\[
\boxed{(d,e)=1,\qquad\kappa(u)=\kappa(d)\kappa(e).}
\]

So the surviving collar is not merely “smooth”: it is obligatorily a `3+3`-or-better multilinear core with two theorem-good-sized composite factors.

The remaining obstruction is **not exponent geometry but exact coefficient architecture**. A deterministic first-crossing rule introduces a joint selector
\[
\Xi(d,e)
\]
recording which divisor pair is the canonical split of `u=de`. In increasing-prime order, for example, the selector contains a cross-condition between the largest selected and smallest unselected prime. Fouvry–Shparlinski Lemma 2.4 allows a fixed inner arithmetic sequence and outer-dependent magnitude cutoffs, but it does not provide a theorem for this outer-dependent prime-anatomy selector.

The obvious selector-free alternatives do not close the collar:

- opening `\kappa=\mu*\mu` gives separated coefficients but restores all divisor splits, including endpoint cells;
- uniformly averaging over balanced divisors requires division by a `u`-dependent count;
- Bernoulli/randomized divisor partitions are exactly separable before a length restriction, but restricting to the theorem-good factor window again leaves a coupled normalization or an uncontrolled complement;
- coefficient-blind two-factor Fourier orthogonality still has physical exponent
  \[
  \boxed{\frac34+\frac\beta2>1};
  \]
- the strongest audited Wright fixed-factor orientation, even using the new lower bound `D\ge N^t`, has first-term exponent
  \[
  \boxed{W_1\ge\frac{31}{32}+\frac\beta4>1.}
  \]

Hence no currently audited theorem converts the new balance into `o(N/log N)`.

## Reusable structural lemma

### Lemma G386.A — first-crossing `3+3` factorization of the Route153 deep-small core

Let fixed-margin
\[
\frac{10}{19}<\beta<\frac{15}{28},\qquad
s=3\beta-\frac32,\qquad t=\frac34-\beta.
\]
Let `u\asymp N^\beta` be squarefree with `P^+(u)\le N^{s+o(1)}`. Then there is a deterministic factorization `u=de` such that
\[
N^{t-o(1)}<d,e\le N^{t+s+o(1)},
\]
\[
\omega(d),\omega(e)\ge3,
\]
and
\[
(d,e)=1,\qquad\kappa(u)=\kappa(d)\kappa(e).
\]
Furthermore both factor exponents lie strictly in the continuous direct-FS window
\[
3\beta-\frac32<\tau<\frac32-2\beta.
\]

**Proof.** Multiply prime factors in any fixed order until the product first exceeds `N^t`. Each prime is at most `N^s`, so `N^t<d\le N^{t+s+o(1)}`. From `u\asymp N^\beta` and the exact identities `\beta-(t+s)=t`, `\beta-t=t+s`, the same bounds hold for `e`. The inequalities `t>s`, `t+s<3/2-2\beta`, and `t>2s` all follow from `\beta<15/28<9/16`. Thus both factors are theorem-good-sized and contain at least three prime factors. Squarefreeness gives coprimality and multiplicativity. ∎

## Weakest theorem target that would finish this collar

A whole class of arbitrary four-linear coefficients is unnecessary. It would suffice to prove the one exact selector-coupled fixed-target aggregate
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
\]
uniformly for every fixed adversarial even `N`, on the primitive reduced layer, where
\[
H\asymp N^{\beta-1/2}
\]
and `Xi_{s,t}` is one fixed canonical first-crossing selector. The theorem need not be stable under arbitrary selector multipliers and need not permit isolation of convolution endpoints.

Combined with Route153's tagged-prime deletion above `s`, this would finish the **primitive squarefree very-small collar** in `10/19<beta<15/28`. It would not by itself settle nonprimitive, nonreduced, or squarepart layers.

## Source / status classification

- Route153 direct FS tagged-prime component: **imported hostile-certified literature-dependent component theorem**.
- `omega(u)` lower bounds: **proved lemma**.
- first-crossing factorization Lemma G386.A: **proved lemma**.
- exact `kappa` multiplicativity on the split: **proved lemma**.
- selector-free Fourier and Wright failures: **proved method-specific no-go calculations from audited interfaces**.
- selector-aware aggregate above: **open theorem target**.
- primitive squarefree very-small collar completely deleted: **NO**.
- Goldbach conjecture: **OPEN**.

## Reproducibility

`outputs/G386/checker.py` verifies all rational threshold identities, the symmetric first-crossing interval, the `3+3` condition, and the two theorem-scale no-go exponents.
