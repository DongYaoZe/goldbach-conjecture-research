# G693 TRACE — direct cancellation attack on the finite H4 short exceptional main

Date: 2026-08-31
Durable child: `goldbach-g693-260831`
Logical session: `s_7a621536f416fb8c03c80c4d`

## 1. Scope and protocol

Task: start from hostile-certified Route332 and attack the finite H4 short exceptional main after the target-sharing compression. Keep the finite short-`v` support, `t_h`, repaired `r_g in {1,2}` sign, material `tau` kernel, affine endpoint, gcd mask, and all one-count/factor localizers literal. Fixed adversarial even `N` throughout. No target averaging was introduced. No positive norm was used to recycle a spent sign. No Lean/lake and no push.

Writes are confined to `outputs/G693`.

No new external analytic theorem is used positively. The new conclusions are exact algebraic/combinatorial consequences of the hostile-certified project coordinate. Therefore no fresh external primary-source theorem import is needed in this child.

## 2. Source ledger

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- `tasks/G693.md` — SHA-256 `77F560A1130746BC380782477257A9B0F8FFAF6957B8B9F756B09C65A693A03F`.
- Route332 — SHA-256 `50CC957265B65677BA1EFEEE0D0ED2B5A04063B9FB61006A059FF829F90CAC4F`.
- Route337 — SHA-256 `343EDDB2BB3AE17D45630DE703C380BB3EE6CBB9D1BDE48DECB6CD435D414881`.
- G669 RESULT — SHA-256 `A677A78017743C07C16BBD397085483549C28B67A892D84366FCCC980A806C80`.
- G677 RESULT — SHA-256 `A344F8271477ABFB95E24C90709F5A4F8665DB312E4592F2AD017F2057CDA871`.
- G677 TRACE — SHA-256 `87C2BF083B00AB23BD0901CB626D1A2BD5D8F1A28330F59B8D817397E98CF9DB`.

Route332 is the maintained hostile-certified short-finite-main rule. G677 is used as a theorem-interface ancestor, but all algebra below was rederived and independently finite-checked.

## 3. Exact starting coordinate and rederived target-sharing compression

On a coherent primitive H4 row,

\[
q=Bu=ga,\qquad C=gc,\qquad M=c-an,\qquad (a,c)=1,
\]

and the primitive-collapse coefficient contains

\[
1_{\mu^2(g)=1}1_{(M,g)=1}\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M).
\]

Split the squarefree target-sharing outer variable as

\[
u=hv,\qquad h=(u,\operatorname{rad}C),\qquad (v,C)=1.
\]

Then

\[
g_h=(Bhv,C)=(Bh,C).
\]

Because `h|g_h` and a nonzero primitive row requires `g_h` squarefree, define

\[
t_h=g_h/h.
\]

Coefficientwise,

\[
\boxed{t_h=(B,C/h),\qquad (h,t_h)=1,\qquad g_h=h t_h,\qquad a_h=B/t_h.}
\tag{T3.1}
\]

The full moving slope is

\[
a=a_hv=(B/t_h)v.
\]

The outer physical Möbius signs satisfy

\[
\boxed{\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).}
\tag{T3.2}
\]

Thus no `mu(h)` survives. The repaired coherent branch remains

\[
r_h=q_0/(q_0,c_h)\in\{1,2\},\qquad c_h=C/(h t_h),
\]

with `sigma(1)=1`, `sigma(2)=-1` and same-character factor

\[
\kappa(a_hv,c_h;q_0)=\sigma(r_h)\chi(-B/t_h)\chi(v).
\]

Independent integer diagnostics checked (T3.1)–(T3.2) on 68,951 populated small states.

## 4. Start from the exact G677 first-residue finite main

After one source-legal projector exceptional extraction, put

\[
\rho_{\rm proj}(\tau)=-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}.
\]

For fixed `h`, set

\[
t=t_h,\quad g=h t,\quad a_0=B/t,\quad c_h=C/(h t).
\]

After the exact product grouping

\[
w=vn,
\]

the affine residual is

\[
M_h(w)=\frac{C}{h t}-\frac{B}{t}w.
\tag{T4.1}
\]

The finite divisor coefficient is

\[
\mathcal D^{\rm sh}_{h,\lambda,\tau}(w)
=
\sum_{v|w\atop v\in\mathcal V^{\rm sh}_{h,\lambda}}
\mu(v)\mu(w/v)\,
\mathscr W_{\lambda,\tau}(hv,w/v;h t),
\tag{T4.2}
\]

where `mathscr W` is extended by zero outside all original `u`, `n`, factor/product/ratio, endpoint and one-count supports. The exact same-character functional is therefore

\[
\begin{aligned}
\mathfrak S^{(1)}_{\lambda,\rm sh}
={}&\frac{q_0}{\varphi(q_0)}
\int \rho_{\rm proj}(\tau)
\sum_h \sigma(r_h)\mu(t_h)(h t_h)^{-i\tau}\chi(-B/t_h)\\
&\qquad\times\sum_w \chi(w)
1_{M_h(w)>0}1_{(M_h(w),h t_h)=1}
M_h(w)^{\beta_0-i\tau-1}
\mathcal D^{\rm sh}_{h,\lambda,\tau}(w)
\frac{d\tau}{2\pi}.
\end{aligned}
\tag{T4.3}
\]

No sign has been spent.

## 5. New exact lemma: the two Möbius signs do not cancel inside a fixed w

Suppose a term of (T4.2) is nonzero. Then `v` and `n=w/v` are both squarefree. Hence every prime exponent in `w` is `0,1,2`; in particular `w` is cubefree.

Let

\[
d_2(w)=\prod_{p^2|w}p,
\qquad
m_1(w)=w/d_2(w)^2.
\]

Then `m_1(w)` is squarefree and for every admissible squarefree factorization `w=vn`, writing

\[
v=d_2 v_1,\qquad n=d_2 n_1
\]

prime-by-prime on the exponent-2 part gives

\[
\boxed{\mu(v)\mu(n)=\mu(m_1(w)).}
\tag{T5.1}
\]

The right side depends only on `w`, not on the divisor split.

Therefore define the Möbius-free split coefficient

\[
\mathcal A^{\rm sh}_{h,\lambda,\tau}(w)
:=
\sum_{v|w\atop v\in\mathcal V^{\rm sh}_{h,\lambda}\atop \mu^2(v)=\mu^2(w/v)=1}
\mathscr W_{\lambda,\tau}(hv,w/v;h t_h).
\tag{T5.2}
\]

Then exactly

\[
\boxed{
\mathcal D^{\rm sh}_{h,\lambda,\tau}(w)
=
\varepsilon(w)\mathcal A^{\rm sh}_{h,\lambda,\tau}(w),
\qquad
\varepsilon(w):=\mu(m_1(w)),
}
\tag{T5.3}
\]

with both sides zero when no squarefree-squarefree split exists.

This kills one tempting attack mechanism: divisor switching in `w=vn` does not expose cancellation between the two physical Möbius signs. On a fixed `w` they are perfectly aligned. A diagnostic checked all `w<=4999`; 4,160 values with admissible splits passed exactly.

The completed unlocalized comparison `(mu*mu)(w)` is consistent with this: its twisted Dirichlet series is `1/L(s,chi)^2`, which strengthens rather than cancels the exceptional direction. The physical coefficient remains (T5.2), not the completed convolution.

## 6. New exact lemma: one more compression z=h w=u n

Equation (T4.1) has more structure than the `w` form displays. Put

\[
\boxed{z=h w=hvn=u n.}
\tag{T6.1}
\]

Then

\[
\boxed{
M_h(w)=\frac{C-Bz}{h t_h}.
}
\tag{T6.2}
\]

Let

\[
R(z):=C-Bz.
\]

The affine positivity endpoint is simply `R(z)>0`. The gcd mask remains literally

\[
1_{(R(z)/(h t_h),h t_h)=1}.
\]

Most importantly, the explicit material phase and exceptional density collapse exactly:

\[
\begin{aligned}
(h t_h)^{-i\tau}M_h(w)^{\beta_0-i\tau-1}
&=(h t_h)^{-i\tau}
\left(\frac{R(z)}{h t_h}\right)^{\beta_0-i\tau-1}\\
&=\boxed{(h t_h)^{1-\beta_0}R(z)^{\beta_0-i\tau-1}}.
\end{aligned}
\tag{T6.3}
\]

Thus the apparent `g_h^{-i tau}` oscillation is not an independent cancellation source after the affine density is restored. It cancels algebraically. At fixed `z`, all `h` states share the same explicit `R(z)^{-i tau}` phase. The remaining `tau` dependence is only the inherited projector scalar and the exact physical kernel inside `mathcal A`; it is not a free `g_h` Fourier average.

A 5,000-state randomized exact numerical diagnostic verified (T6.3).

## 7. Smallest exact one-dimensional finite main

Substitute (T5.3) and group (T4.3) by `z=hw`. Define

\[
\begin{aligned}
\mathcal C^{\rm sh}_{\lambda,\tau}(z)
:=\sum_{h\in\mathcal H_{\rm coh}\atop h|z}
&\sigma(r_h)\mu(t_h)(h t_h)^{1-\beta_0}
\chi(-B/t_h)\chi(z/h)\varepsilon(z/h)\\
&\times
1_{(R(z)/(h t_h),h t_h)=1}
\mathcal A^{\rm sh}_{h,\lambda,\tau}(z/h),
\end{aligned}
\tag{T7.1}
\]

where every term is understood to be zero unless all original squarefree, finite-short-`v`, affine, factor/ratio and one-count localizers are satisfied. Since `h t_h|C-Bz` automatically on every admissible original row, the quotient in the gcd mask is integral.

Then

\[
\boxed{
\mathfrak S^{(1)}_{\lambda,\rm sh}
=
\frac{q_0}{\varphi(q_0)}
\int_{\mathbb R}\rho_{\rm proj}(\tau)
\sum_{z\ge1\atop R(z)>0}
R(z)^{\beta_0-i\tau-1}
\mathcal C^{\rm sh}_{\lambda,\tau}(z)
\frac{d\tau}{2\pi}.
}
\tag{T7.2}
\]

This is G693's smallest exact finite-main interface. The physical short branch has become a one-dimensional finite residual progression in `z=u n`; every remaining decomposition issue is trapped in the finite divisor coefficient (T7.1).

One cannot collapse (T7.1) further without losing real structure:

- `t_h=(B,C/h)` and `r_h` depend on `h`;
- the gcd mask depends on `g_h=h t_h`;
- the zero-extended physical split coefficient remembers the separate `u=hv` and `n` windows even when `z=un` is fixed;
- the repaired `r_g=1/2` sign and conductor-unit conditions are h-dependent.

Thus a standard multiplicative coefficient in `z` has not been manufactured.

## 8. Shared-prime toggle: the natural h/t pairing reinforces rather than cancels

Consider a clean complement-togglable prime `p` satisfying:

- `p|B` and `p|C`, with the squarefree local state allowing the two complementary placements;
- `p` is a unit for the primitive real character;
- both rows are coherent and physically present.

Suppose one row has `p` in `t_h` and not in `h`. At fixed `z`, the complementary row has

\[
h'=ph,\qquad t_{h'}=t_h/p,\qquad w'=w/p.
\tag{T8.1}
\]

Then

\[
g_{h'}=h't_{h'}=h t_h=g_h,
\]

so `c_h`, `r_h`, the gcd modulus and the explicit exceptional amplitude are unchanged. Since `p` occurs to exponent one in the admissible `w` state,

\[
\mu(t_{h'})=-\mu(t_h),\qquad
\varepsilon(w')=-\varepsilon(w).
\tag{T8.2}
\]

For a real character on a unit prime,

\[
\chi(-B/t_{h'})=\chi(p)\chi(-B/t_h),
\qquad
\chi(w')=\chi(p)\chi(w),
\tag{T8.3}
\]

because `chi(p)^{-1}=chi(p)`. Therefore the complete explicit arithmetic sign in (T7.1) is invariant:

\[
\boxed{
\mu(t_{h'})\varepsilon(w')
\chi(-B/t_{h'})\chi(w')
=
\mu(t_h)\varepsilon(w)
\chi(-B/t_h)\chi(w).
}
\tag{T8.4}
\]

So the only natural affine-product-preserving complement pairing is sign-preserving. If the split-dependent physical weights happened to match, the two terms would add rather than cancel. In reality the separate `u` and `n` localizers generally differ, so there is not even an exact weight-preserving involution.

If `p` is a conductor prime, the attempted transfer leaves the unit same-character channel instead of producing a cancelling partner. The even-conductor `p=2` instance is exactly the already-certified factor-2 parity obstruction. A finite diagnostic checked the unit arithmetic identity for both possible real values `chi(p)=+-1`.

This refutes `mu(t_h)` complement pairing as a universal cancellation mechanism.

## 9. Material tau integral: what remains and what does not

Because of (T6.3), the explicit tau phase at fixed `z` is

\[
R(z)^{-i\tau}.
\]

There is no independent `h^{-i tau}`, `t_h^{-i tau}` or `g_h^{-i tau}` phase left to separate divisor states in (T7.1). All `h` states over the same `z` sit on the same explicit oscillation.

The physical Mellin/tensor kernel inside `mathcal A` still depends on `tau`; it must remain literal. It is precisely the inverse-transform localizer that reconstructs the original physical cell, not a free orthogonality parameter. Therefore G693 claims no cancellation by integration by parts in `tau` without a new theorem controlling the complete coupled kernel.

This also agrees with the maintained punctured material band: arbitrarily small nonzero `|tau|` remain after the central deletion, so phase spacing alone cannot give a uniform logarithmic gain.

## 10. Deterministic row complexity after z compression

For fixed `z`, every contributing target-sharing state satisfies

\[
h|\gcd(z,\operatorname{rad}C).
\]

After fixing `h`, the short split count is at most a divisor count of `z/h`. Thus the raw number of decomposition states is bounded by

\[
\ll \tau(z)^2.
\tag{T10.1}
\]

This is useful bookkeeping but not arbitrary-log cancellation. The project protocol does not allow spending a generic `N^{o(1)}` divisor factor against a requested `L^{-A}` saving.

The only presently rigorous deterministic deletion remains the G677 few-state criterion based on

\[
\sum_{\rm rows}\tau((B/t_h)v)
\]

plus the exact square-root endpoint ledger. G693 does not derive that criterion uniformly on a macroscopic fraction of the complete short branch.

## 11. Why no macroscopic arbitrary-log deletion is claimed

The five requested cancellation mechanisms now have the following status.

1. `mu(v)` / divisor switching: after `w=vn`, the two physical Möbius signs align exactly by (T5.1). No cancellation is available inside one `w`.
2. `mu(t_h)`: the natural complement pairing at fixed affine product `z` is sign-preserving by (T8.4), or leaves the unit character channel.
3. material `tau`: the explicit `g_h` phase cancels algebraically by (T6.3); fixed-z states share one residual phase.
4. repaired factor-2 branch: the known bare factor is nonzero, and the physical transfer leaves the same-character unit layer / preserves the physical sign rather than reversing it.
5. deterministic row complexity: finite and often small, but only `N^{o(1)}`/divisor-count control is uniform; no arbitrary requested logarithmic gain follows.

Moreover singleton `v=1` states remain structurally possible. After any future legal long-`n` exceptional extraction, such a row removes `mu(v)` entirely, leaving a finite `h,t_h,r_g,tau` exceptional coefficient. Hence pure sign algebra cannot prove a universal short-main cancellation.

No nontrivial macroscopic part of the full short branch has been newly shown `O_A(XYL^{-A})` for every `A`.

## 12. Exact diagnostics

Task-owned exact diagnostics passed:

- `t_h` / sign compression: 68,951 populated states;
- fixed-`w` divisor-split Möbius sign alignment: 4,160 `w` values up to 4,999;
- affine/tau phase collapse: 5,000 randomized exact states;
- shared-prime fixed-z toggle arithmetic alignment: PASS;
- factor-2 bare nonvanishing inequality: PASS.

These are finite diagnostics only; the proofs above establish the exact algebraic statements.

## 13. Classification

- Route332 short finite-entire rule: hostile-certified project input.
- `t_h` and outer-sign compression: `proved_lemma` (independently rederived).
- fixed-w Möbius sign alignment (T5.1): `proved_lemma`.
- `z=uvn` residual compression and phase collapse (T6.2)–(T6.3): `proved_lemma`.
- one-dimensional finite main (T7.2): `proved_lemma` theorem-interface identity.
- shared-prime complement toggle cancellation: `refuted as a universal mechanism`; unit pairing is sign-preserving.
- free `g_h` tau orthogonality: `refuted algebraically` for the explicit exceptional factor.
- deterministic row-count deletion of whole short branch: `open`.
- arbitrary-log control of a new macroscopic short component: `not proved`.
- full H4 exceptional branch: `open`.
- Goldbach conjecture: `open`.

## 14. Parent-facing conclusion

The finite short exceptional main can be compressed one step beyond G677. Group first by `w=vn`; the two physical Möbius signs are constant across every admissible split of a fixed `w`. Then group by the physical product `z=h w=u n`. The affine residual becomes `R(z)=C-Bz`, and the explicit factor `g_h^{-i tau}M_h(w)^{beta0-i tau-1}` becomes `g_h^{1-beta0}R(z)^{beta0-i tau-1}`. Hence all h-decompositions over one z share the same explicit tau phase. The surviving object is the one-dimensional finite sum (T7.2) with an exact finite h/divisor coefficient retaining `t_h`, `r_g`, gcd masks, endpoints and all split-dependent physical localizers. Neither divisor switching, the natural h/t complement pairing, nor the material g-phase supplies a hidden cancellation. A new aggregate theorem for the coefficient (T7.1), or the existing explicit few-state criterion on a provably large component, is still required.

Goldbach remains OPEN.
