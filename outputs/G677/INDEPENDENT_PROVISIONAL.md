# G677 INDEPENDENT PROVISIONAL — H4 short-v finite-main compression

Frozen-before-G669 comparison note. This is not the final result.

## Independent findings

1. On an exact squarefree target-sharing state `u=hv`, `h=(u,rad C)`, `(v,C)=1`, put
   `g_h=(Bhv,C)=(Bh,C)`. On every nonzero primitive row `g_h` is squarefree and `h|g_h`. Hence, with
   \[
   t_h:=g_h/h,
   \]
   one has exactly
   \[
   t_h=(B,C/h),\qquad (h,t_h)=1,\qquad a_h=Bh/g_h=B/t_h.
   \]
   Consequently the full primitive slope is `a=a_h v=(B/t_h)v`.

2. The physical outer Möbius signs recombine exactly as
   \[
   \mu(hv)\mu(g_h)=\mu(v)\mu(t_h).
   \]
   Thus there is **no residual Möbius sign in `h`** on a nonzero primitive row. Any hoped-for cancellation across target-sharing states must come from the actual `r_g` sign, the `g_h^{-i tau}` phase, endpoints/localizers, or another physical main—not from `mu(h)`.

3. On the coherent exceptional branch, using the hostile-certified character relation, the bare finite-row coefficient may therefore be written as a fixed scalar times
   \[
   \sigma(r_h)\mu(t_h)g_h^{-i\tau}\chi(-B/t_h)\;\mu(v)\chi(v),
   \qquad r_h\in\{1,2\}.
   \]
   This is an exact finite-state compression, not a third Mellin residue.

4. If `v<=V_*`, then `a=(B/t_h)v<=BV_*`. This small-slope fact does **not** by itself invoke ordinary Möbius BV on the coherent exceptional same-character main: after projector extraction the long variable is the exceptional sequence `mu(n)chi(n)`, whose global transform is `1/L(s,chi)`. The exceptional main must still be retained/separated.

5. In the unique natural `r_g=1/2` two-adic toggle (`v2(C)=nu`, `B` odd), the rows have `g_2=2g_1`, the same primitive slope and `c_1=2c_2`. Before any fictitious third Mellin variable, their bare coefficient ratio is `-2^{-i tau}`. The only elementary affine scaling making their residuals proportional is `n_1=2n_2`, for which
   \[
   c_1-a n_1=2(c_2-a n_2).
   \]
   But the coherent even-conductor same-character layer requires `n` odd. Hence this scaling sends the `r_g=2` unit row to an `r_g=1` **nonunit/lower-conductor** layer, not to the same-character exceptional main. It is not an involution cancelling the two finite exceptional mains.

6. For fixed `h`, the exact short-v main can be regrouped by `w=vn`, but physical `v` and `n` localizers must remain inside the divisor coefficient. The resulting finite coefficient is a truncated/localized divisor convolution of the two physical Möbius signs. If all split-localizers were artificially removed, the complete coefficient would be `(mu*mu)(w)chi(w)`, whose series is `1/L(s,chi)^2`; this comparison points toward reinforcement, not an automatic zero. No such completed replacement is asserted for the physical packet.

## Provisional verdict

No arbitrary-log deterministic deletion has been proved. The strongest independent advance is the exact `t_h` compression and loss of the `h` Möbius sign, plus the parity obstruction to the natural `r_g=1/2` affine scaling. The likely parent-safe output is a narrower explicit finite-main identity/no-free-lunch certificate unless a later comparison exposes an additional certified cancellation.

Goldbach remains OPEN.
