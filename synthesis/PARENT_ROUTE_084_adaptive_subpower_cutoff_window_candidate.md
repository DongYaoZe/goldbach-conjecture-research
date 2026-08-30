# Parent Route 084 — adaptive subpower cutoff window balancing infrastructure and Davenport parity cancellation

Date: 2026-08-29

Status: **promoted adaptive-cutoff design lemma after hostile G154 audit, with a corrected wider frontier.** G154 re-audits the full G106/G116/G108 infrastructure, Route082 Davenport selector, G150 rough-harmonic Perron step, and G148 mixed transport. The original Route084 window is safe but not near-optimal. Writing `L=log N`, `ell=loglog(3N)`, `A_N=log alpha`, `u=L/A_N`, a clean all-orders sufficient window is
\[
\boxed{A_N/\ell^2\to\infty,\qquad (u\log u)/\ell\to\infty.}
\]
A near-frontier family for the audited elementary Rankin/Perron method is `u=(ell/log ell)h(ell)` with `h->infinity`, hence `A_N=L log ell/(ell h)` and parity-tax scale `~ell^2 h/log ell`. The old formulas remain valid for the narrower family originally displayed below, but its near-optimality claims are superseded by G154. This is theorem-interface preconditioning only; no Goldbach closure.

## 1. Scales

Write
\[
L=\log N,\qquad \ell=\log\log(3N).
\]
Let
\[
\alpha=e^{A_N},
\qquad A_N=\log\alpha.
\]
The fixed promoted choice used through Route083 was `A_N=ell^3`. The source audits suggest that this is safe but far from maximal.

There are two opposite asymptotic requirements.

### Infrastructure lower bound

G106 proves coefficient errors of shape
\[
\operatorname{poly}(\log R,\ell)e^{-c\sqrt{\log R}}
\]
and explicitly states that one fixed cutoff function supplies every fixed logarithmic order if
\[
\boxed{
\frac{\sqrt{A_N}}{\ell}\to\infty.
}
\tag{1.1}
\]
Equivalently `A_N/ell^2 -> infinity` is a clean sufficient condition.

The other G116 crude errors require at most:

- `alpha=N^{o(1)}`;
- `alpha` dominates every fixed power of `L`, so `A_N/ell -> infinity`;
- `alpha L^C=o(N/L^A)` and `(N/alpha)L^C=o(N/L^A)` for each fixed `A,C`;
- `alpha B^2 << sqrt(N)/L^C` in the low-divisor BV step;
- boundary support `sqrt(N) alpha^2 L^C=o(N/L^A)`.

All are compatible with a wide subpower window.

### Davenport rough-selector upper bound

Route082 writes
\[
a_\alpha=h_\alpha*\mu
\]
and splits the smooth divisor at `X^(1/2)`. The large-smooth-divisor tail is bounded by
\[
X\,\operatorname{poly}(A_N)
\exp\left(-c\frac{\log X}{A_N}\right).
\]
For `log X asy L`, this beats every fixed `L^{-A}` provided
\[
\boxed{
\frac{L/A_N}{\ell}\to\infty,
}
\tag{1.2}
\]
i.e.
\[
A_N=o(L/\ell).
\]

Thus the candidate joint window is
\[
\boxed{
\ell^2\,\omega(1)\ \ll\ A_N\ \ll\ \frac{L}{\ell\,\omega(1)},
}
\tag{1.3}
\]
with the two slowly growing factors allowed to be chosen independently.

## 2. A convenient one-parameter family

Let `h=h(ell)` satisfy
\[
h(\ell)\to\infty,
\qquad
\log h=o(\ell),
\qquad
h\ll \frac{L}{\ell^3}\quad\text{with enormous slack}.
\]
Set
\[
\boxed{
A_N=\frac{L}{\ell h(\ell)},
\qquad
\alpha=N^{1/(\ell h(\ell))}.
}
\tag{2.1}
\]
Then
\[
\frac{L/A_N}{\ell}=h(\ell)\to\infty,
\]
so Route082's large-smooth-divisor tail is
\[
\exp(-c\ell h(\ell))=L^{-c h(\ell)},
\]
which beats every fixed logarithmic power.

Also
\[
\frac{\sqrt{A_N}}\ell
=
\frac{\sqrt L}{\ell^{3/2}\sqrt h}
\to\infty
\]
for every ordinary slowly growing `h`, so the G106 coefficient lemmas become much stronger, not weaker, than at `A_N=ell^3`.

A concrete safe example is
\[
\boxed{
h(\ell)=\log(3\ell),\qquad
\alpha=N^{1/(\ell\log(3\ell))}.}
\tag{2.2}
\]
Another simpler but less optimized example is `A_N=L/ell^2`, i.e. `alpha=N^{1/ell^2}`.

## 3. Rechecking the G116 scale ledger

For (2.1):

1. `alpha=N^{o(1)}` because `1/(ell h)->0`.
2. `alpha L^C=o(N/L^A)` trivially since `log alpha=o(L)`.
3. The global nonprimitive count obeys
   \[
   \frac N\alpha L^C
   =N\exp\{-A_N+O(\ell)\}
   =O_A(N/L^A)
   \]
   because `A_N/ell=L/(ell^2 h)->infinity`.
4. The low-divisor BV modulus obeys
   \[
   \alpha B^2=N^{1/(ell h)}L^{O_A(1)}
   \ll \sqrt N/L^{C_A}.
   \]
5. The low-`k` small-prime boundary support is
   \[
   \sqrt N\,\alpha^2L^C
   =N^{1/2+2/(ell h)}L^C
   =O_A(N/L^A).
   \]
6. The tiny-`x_m` mean exception may use a coefficient threshold `R_0=e^{C_A ell^{2+epsilon}}` or the earlier `e^{C_A ell^3}` independently of alpha; then
   \[
   \alpha R_0=N^{o(1)}
   \]
   and remains arbitrary-log negligible.
7. The factor `log(m/x_m)<=log alpha+O(1)=A_N+O(1)<=L` costs at most one additional fixed power of `L`, absorbable by requesting spare coefficient saving.
8. High-`k` Route011 uses AP moduli `q<=DGC^2` with `D=N/H<=sqrt N/L^R`; this bound is independent of the size of alpha except for whether the physical `d` interval is nonempty. The top-block coefficient cutoffs are at least alpha, where G106/G116 zero-free estimates are stronger.

These checks strongly suggest the full infrastructure extends throughout (1.3), but G116 only hostile-audited the specific `e^{ell^3}` choice. G154 is required before promotion.

## 4. Parity-tax optimization

Route065's absolute rough-parity tax is
\[
\mathcal P(\alpha)
\asymp
\frac{L\,\log\log\alpha}{\log\alpha}.
\]
For (2.1),
\[
\frac L{\log\alpha}=\ell h(\ell)
\]
and, if `log h=o(ell)`,
\[
\log\log\alpha
=
\ell-\log\ell-\log h+o(1)
\sim\ell.
\]
Hence
\[
\boxed{
\mathcal P(\alpha)
\asymp \ell^2 h(\ell).
}
\tag{4.1}
\]
This can be made `(loglog N)^2` times an arbitrarily slowly growing factor while preserving the Davenport inheritance condition.

For comparison:

- fixed power `alpha=N^eta`: parity tax `asymp ell/eta`, but Route082's rough-selector argument fails because `log alpha` is too large;
- old `alpha=e^{ell^3}`: parity tax `asymp L log ell/ell^3`, enormously larger;
- adaptive `alpha=N^{1/(ell h)}`: parity tax `asymp ell^2 h`.

Thus (2.1) appears near-optimal inside the *Davenport-compatible subpower* class.

## 5. Derivative scale

The exposed least-prime derivative is bounded by
\[
\log p\le\log\alpha=\frac{L}{\ell h}.
\]
So the derivative-saving factor relative to `log N` is
\[
\boxed{\frac{L}{\log\alpha}=\ell h.}
\]
The coefficient is no longer polylogarithmically short, but is still `N^{o(1)}` and the rough selector remains Fourier-pseudorandom by Route082.

This regime therefore trades some derivative shortening for a dramatic reduction in rough-parity density.

## 6. Fixed-accuracy versus all-orders quantifiers

There are two distinct optimization problems.

If one insists that **one fixed cutoff function** make Route082 valid with every requested logarithmic exponent `A`, then (1.2) requires
\[
\frac{L/\log\alpha}{\ell}\to\infty,
\]
and the family (2.1) gives parity tax `ell^2 h(ell)` with `h->infinity` arbitrarily slowly.

For an actual Goldbach proof architecture, however, all bookkeeping can be designed in advance and only a **single sufficiently large fixed logarithmic saving** `B_*` is needed. Then one may take
\[
\boxed{
\log\alpha=\frac{L}{C\ell},
\qquad
\alpha=N^{1/(C\ell)},
}
\tag{6.1}
\]
with a sufficiently large fixed `C=C(B_*)`. Route082's large-smooth-divisor tail is then
\[
\exp\left(-c\frac{L}{\log\alpha}\right)
=\exp(-cC\ell)
=L^{-cC},
\]
so choosing `C` once pays the required fixed saving. G106's coefficient errors are vastly stronger at this scale because
\[
\frac{\sqrt{L/(C\ell)}}\ell\to\infty.
\]
The Route065 tax becomes
\[
\boxed{
\mathcal P(\alpha)\asymp C\ell^2.
}
\tag{6.2}
\]
Thus `O((loglog N)^2)` up to a fixed theorem-dependent constant is the candidate optimum for a pre-budgeted finite-accuracy proof, whereas `ell^2 omega(1)` is the optimum if one insists on all logarithmic orders from one cutoff.

This quantifier distinction must be part of G154's hostile audit.

## 7. Strategic consequence if G154 passes

The promoted cutoff should no longer be hard-coded as `e^{ell^3}`. Instead use a tunable function in the joint infrastructure/Davenport window, choosing either an all-orders default such as
\[
\alpha=N^{1/(\ell\log(3\ell))}
\]
or a pre-budgeted fixed-accuracy cutoff `N^{1/(C ell)}`. Then:

- Route006 low side / mean / high-`k` infrastructure should retain arbitrary-log accuracy;
- Route080-style physical transport to `N^(1/3)` should remain available by the same low-`k` incidence plus whole-block argument;
- Route082 gives uniform linear-phase cancellation for the alpha-rough Möbius selector on macroscopic ranges;
- the absolute parity tax is only `ell^2 log ell` for the concrete default;
- the remaining fixed-N simultaneous-prime/pre-Cauchy theorem has a substantially less dense rough packet than at `e^{ell^3}`.

This would be a genuine architecture improvement, though still not a Goldbach proof. The simultaneous-prime correlation and whole-centered cross-sector cancellation remain the hard analytic input.

Goldbach remains open.
