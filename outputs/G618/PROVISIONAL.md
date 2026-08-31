# G618 BLIND PROVISIONAL — frozen before G612 / Route284 / Route286 comparison

**Blindness:** frozen before reading `outputs/G612`, Route284, Route286, or any synthesis derived from them.

## Verdict

The proposed two-stage target-gcd descent **survives algebraically but does not close H4**.

Starting from
\[
kE+a n=c,\qquad (a,c)=1,
\]
with physical coefficient
\[
\mu(E)\mu(n)(\log k)(k/E)^{i\tau},
\]
let
\[
d=(E,c),\quad E=dE_1,\ n=dn_1,\ c=dc_1,
\]
and then
\[
r=(k,c_1),\quad k=rk_1,\ n_1=rn_2,\ c_1=rc_2.
\]
Then exactly
\[
\boxed{k_1E_1+a n_2=c_2},
\]
\[
\boxed{dr=(kE,c)=(n,c)},
\]
and on nonzero Möbius support
\[
\boxed{\mu(E)\mu(n)=\mu(r)\mu(E_1)\mu(n_2)}.
\]
The first gcd sign cancels as `mu(d)^2=1`; the second gcd leaves exactly one physical `mu(r)` sign. Also
\[
(k/E)^{i\tau}=(r/d)^{i\tau}(k_1/E_1)^{i\tau},\qquad \log k=\log(rk_1).
\]
The reduced variables satisfy
\[
(a,c_2)=(E_1,c_2)=(k_1,c_2)=(n_2,c_2)=1,
\qquad (n_2,E_1k_1)=1.
\]

If `E~Z`, `n~Y`, the reduced lengths are
\[
E_1\asymp Z/d,\qquad n_2\asymp Y/(dr).
\]
The full target gcd `g=dr=(n,c)` is fixed-power sparse when `g>=N^eta` for any fixed `eta>0`.

For non-sparse states, primary Siebert--Wolke Möbius BV legally re-enters exactly when
\[
\boxed{E_1\le (Y/(dr))^{1/2}L^{-B}},
\]
equivalently
\[
\boxed{Z^2r\le YdL^{-2B}}.
\]
The statewise scale `Y/(dr)` restores over all squarefree coprime target-gcd partitions with only a fixed logarithmic loss because
\[
\sum_{dr\mid c,(d,r)=1}\frac1{dr}
=\prod_{p\mid c}(1+2/p)
\ll (\log c)^2.
\]
No cancellation from `mu(r)` is reused after the positive BV norm.

Thus the exact blind hard survivor is the punctured band
\[
L^{-J(A)}\le |\tau|\le L^{D(A)}
\]
on the reduced equation `k_1E_1+a n_2=c_2`, with `g=dr` not fixed-power large and
\[
\boxed{E_1>(Y/g)^{1/2}L^{-B}}.
\]
It remains a balanced fixed-target Type-II packet with physical sign `mu(r)mu(E_1)mu(n_2)`.

Finally, `(k/E)^{i tau}` is only a reversible **pointwise gauge** uniformly over legal smooth weights: multiplying the weight by `(k/E)^{-i tau}` preserves fixed-polylog seminorms for `|tau|<=L^D` and cancels the twist. Therefore puncturing alone gives no uniform pointwise gain.

The weakest honest new theorem target is an **integrated-tau** bound for the actual inherited H4 physical `m`-dependent Fourier/Mellin kernel, restricted to the non-sparse/BV-bad hard states, strong enough to give `O_A(XY L^{-A})` after the exact outer one-count restoration. A theorem uniform over arbitrary tau-dependent legal kernels would still be gauge-equivalent and is not the right target.

**Classification:** gcd identities/signs/lengths/gauge = `proved_lemma`; Siebert--Wolke attachment = `literature` + checked interface; H4 deletion = `open`.

**Goldbach remains OPEN.**
