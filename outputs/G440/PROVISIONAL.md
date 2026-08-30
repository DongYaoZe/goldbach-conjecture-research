# G440 BLIND PROVISIONAL

Date: 2026-08-30

This provisional was produced **before** reading `outputs/G436/*` or any parent synthesis derived from G436.

## Blind verdict

\[
\boxed{\textbf{PASS candidate: }11/20<\beta<9/16\text{ is power-saving.}}
\]

For the exact residual-free later-U1 atom
\[
r=1,\qquad \tau=\beta,\qquad Q=N^{1/2},\qquad P=N^\beta,
\]
reopening Irving's Vaughan proof and applying Lemma 3.1 with `k=2`, `U=P^{1/3}`, and the larger Type-II factor oriented as `L`, gives
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;P)|
\ll N^{o(1)}\left(
Q^{5/4}P^{2/3}+QP^{7/8}+P+Q^{3/2}P^{1/3}+QP^{1/2}
\right).
\]
The first term is binding and is `<N` exactly for
\[
\boxed{\beta<9/16}.
\]
All source lengths are legal because every Type-II factor is at most `P^{2/3}<Q` throughout the task range.

## Sharpness of the exact interface

The standard Vaughan constraint `U<=P^{1/3}` forces a Type-II cell at power scale
\[
(P^{2/3},P^{1/3}).
\]
At `beta=9/16` (`P=Q^{9/8}`), Irving Lemma 3.1 on this cell has no integer moment `k>=1` and no orientation for which both source terms are `<Q^2` with fixed margin:

- larger factor in `L`: `k=2` makes the first term exactly `Q^2`, `k=3` makes the second exactly `Q^2`, and the remaining moments are worse;
- swapped factors: `k=1` fails in the first term, every `k>=2` fails in the second.

Hence
\[
\boxed{\beta=9/16}
\]
is a sharp barrier for **Irving Lemma 3.1 + standard Vaughan**, not merely for one parameter choice. The equality endpoint itself is not promoted.

## Top deficit

At `beta=7/12` the mandatory Type-II cell is optimally handled by `k=2`, giving the binding exponent
\[
\boxed{N^{73/72+o(1)}}.
\]
Thus the exact remaining top gain needed after this attachment is
\[
\boxed{N^{-1/72-\varepsilon}=P^{-1/42-\varepsilon}}.
\]

## Restoration audit

Using the blind-permitted hostile-certified Route125/Route175 theorem-facing normalization:

- full material-frequency restoration costs no fixed power because the `H~P/Q` frequency count cancels the Poisson `H^{-1}` prefactor;
- Irving's max over primitive numerator keeps the fixed Goldbach target pointwise; no target average is used;
- divisor-bounded Vaughan coefficients, product cutoff removal, smooth/Abel transfer and prime-power removal are source/project legal;
- exact numerator descent is safe: source-good layers improve with `Q->Q/d`, while source-bad layers satisfy a trivial bound `(Q/d)P<N` because `beta<7/12<3/5`.

No additional power loss or hidden equality collar was found.

**Blind classification:** PASS on the strict range `11/20<beta<9/16`; `beta=9/16` sharp/no fixed margin for this exact interface; top residual theorem target `P^{-1/42-epsilon}`. Goldbach remains OPEN.
