# Parent Route194 — hostile-certified repaired M2 conductor critical compression

Date: 2026-08-30
Status: **HOSTILE-CERTIFIED STRUCTURAL REDUCTION / NO WHOLE-M2 DELETION. Goldbach OPEN.**

Inputs: G418 positive construction; blind hostile G446 (REPAIR); independent conductor analysis G448; no-free-lunch G450.

For the balanced residual-free M2 block
\[
4/7<\beta<7/12,\quad Q=N^{1/2},\quad H=N^{\beta-1/2},\quad P^2=QH=N^\beta,
\]
exact character completion is legal, but the primitive-character large sieve may **not** be applied directly to all characters after replacing every Gauss sum by \(\sqrt q\). G446 gives an explicit principal-character counterexample to that literal step.

The correct chain is
\[
\boxed{\text{character completion}\to\text{exact conductor decomposition}\to\text{primitive large sieve by conductor}.}
\]
If \(\chi\pmod q\) is induced from primitive \(\chi^*\pmod r\), \(q=rs\) squarefree, then on primitive numerator support
\[
\tau_q(\chi;A)=\mu(s)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*),
\]
and therefore
\[
\boxed{\mu(q)\tau_q(\chi;A)=\mu(r)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).}
\]
Thus the hoped-for lift sign \(\mu(s)\) cancels exactly.

Writing \(r=N^\rho\), G446 proves the standard-method exponent
\[
f_\beta(\rho)=
\begin{cases}
1/4+3\rho/2,&\rho\ge\beta/2,\\
1/4+\rho/2+\beta/2,&(\beta-1/2)/2\le\rho\le\beta/2,\\
\beta-\rho/2,&0\le\rho\le(\beta-1/2)/2,
\end{cases}
\]
so \(f_\beta(1/2)=1\) and \(f_\beta(\rho)<1\) for every fixed-power conductor drop \(\rho\le1/2-\eta\).

Equivalently, G448 independently proves that every polynomial lift quotient
\[
\boxed{s=q/r\ge Q^\delta}
\]
is fixed-power negligible; the principal character is also power-small. Hence the only fixed-power critical family is
\[
\boxed{r=QN^{-o(1)},\quad s=N^{o(1)},}
\]
including the primitive slice \(s=1\).

The corrected theorem target is therefore a **near-primitive joint Gauss-character theorem**: for some fixed \(\eta>0\), uniformly on compact M2 strips,
\[
\boxed{\mathfrak G_{\rm near}\ll Q^2H\,N^{-\eta}},
\]
with the exact Gauss factors, fixed adversarial \(N\), full \(h\)-family and Route125 smooth localizers. Any fixed positive power gain deletes M2 after the \(H^{-1}\) Poisson prefactor.

Separate positive second/fourth moments remain diagonal-saturated. No M2 deletion is claimed.
