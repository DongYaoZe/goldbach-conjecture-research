# G693 RESULT — one-dimensional z=uvn compression of the H4 short exceptional main

Date: 2026-08-31
Durable child: `goldbach-g693-260831`

## Verdict

\[
\boxed{\textbf{STRUCTURAL STRENGTHENING + THREE EXACT CANCELLATION NO-GOS; NO MACROSCOPIC SHORT-BRANCH DELETION}}
\]

G693 directly attacks the hostile-certified Route332 finite H4 short exceptional main after the `t_h` compression. No new arbitrary-log deletion of a macroscopic part of the short branch is proved. Instead, the surviving finite main is compressed one dimension further and three tempting cancellation mechanisms are eliminated exactly.

The main new statements are:

1. **Divisor-switch Möbius alignment.** For a fixed product `w=vn`, every admissible split with both `v,n` on squarefree Möbius support has the same sign `mu(v)mu(n)`. Thus the `w=vn` divisor switching has no internal Möbius cancellation.
2. **Full product compression.** With
   \[
   z=hw=hvn=un,
   \qquad R(z)=C-Bz,
   \]
   the affine residual is
   \[
   M_h(w)=R(z)/(h t_h),
   \]
   and the explicit exceptional material factor satisfies
   \[
   \boxed{
   (h t_h)^{-i\tau}M_h(w)^{\beta_0-i\tau-1}
   =(h t_h)^{1-\beta_0}R(z)^{\beta_0-i\tau-1}.}
   \]
   Hence the apparent `g_h^{-i tau}` phase is consumed algebraically by the affine density. At fixed `z`, all target-sharing states have the same explicit tau phase.
3. **Shared-prime h/t toggle no-go.** On the unit coherent channel, the natural prime transfer which moves a shared prime between `t_h` and `h` while keeping `z` fixed is sign-preserving, not sign-reversing. On conductor primes it leaves the same-character unit channel. The known factor-2 obstruction is the even-conductor instance.

The exact short main can therefore be written as a **one-dimensional finite sum in `z=un`** with all remaining `h`, `v/n` split information, `t_h`, `r_g in {1,2}`, gcd masks, affine endpoints and physical localizers trapped in one finite divisor coefficient. This is the smallest exact surviving main isolated by G693.

H4 remains OPEN. Goldbach remains OPEN.

---

## 1. Exact inherited coordinate and t_h/sign rederivation

On the coherent primitive H4 branch split the squarefree outer variable as

\[
u=hv,\qquad h=(u,\operatorname{rad}C),\qquad (v,C)=1.
\]

Set

\[
g_h=(Bhv,C)=(Bh,C),\qquad t_h=g_h/h.
\]

Every nonzero primitive row has squarefree `g_h`, hence

\[
\boxed{
 t_h=(B,C/h),\qquad (h,t_h)=1,
 \qquad g_h=h t_h,
 \qquad a_h=B/t_h.}
\tag{1.1}
\]

The full slope is

\[
a=(B/t_h)v.
\]

The two physical outer Möbius signs recombine exactly as

\[
\boxed{\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).}
\tag{1.2}
\]

Thus `mu(h)` does not survive. The repaired coherent branch remains

\[
r_h=q_0/(q_0,c_h)\in\{1,2\},
\qquad c_h=C/(h t_h),
\]

with `sigma(1)=1`, `sigma(2)=-1` and same-character factor

\[
\sigma(r_h)\chi(-B/t_h)\chi(v).
\]

These identities were independently rederived and finite-checked on 68,951 populated states.

---

## 2. Fixed-w divisor switching has no Möbius cancellation

After one legal projector exceptional extraction, group the two moving physical variables by

\[
w=vn.
\]

The exact finite divisor coefficient is

\[
\mathcal D^{\rm sh}_{h,\lambda,\tau}(w)
=
\sum_{v|w\atop v\in\mathcal V^{\rm sh}_{h,\lambda}}
\mu(v)\mu(w/v)
\mathscr W_{\lambda,\tau}(hv,w/v;h t_h),
\tag{2.1}
\]

with the weight extended by zero outside every original split-dependent localizer.

If one term is nonzero, both `v` and `n=w/v` are squarefree, so `w` is cubefree. Define

\[
d_2(w)=\prod_{p^2|w}p,
\qquad m_1(w)=w/d_2(w)^2.
\]

Then for **every** admissible squarefree split `w=vn`,

\[
\boxed{\mu(v)\mu(n)=\mu(m_1(w)).}
\tag{2.2}
\]

Indeed the primes with exponent two in `w` occur in both `v,n`, contributing sign `+1`, while every exponent-one prime occurs on exactly one side and contributes one minus sign independent of which side receives it.

Therefore

\[
\boxed{
\mathcal D^{\rm sh}_{h,\lambda,\tau}(w)
=\varepsilon(w)\mathcal A^{\rm sh}_{h,\lambda,\tau}(w),
\quad
\varepsilon(w)=\mu(m_1(w)),}
\tag{2.3}
\]

where `mathcal A` is the same finite divisor sum with the two Möbius factors removed but every physical localizer retained.

**Consequence:** `w=vn` divisor switching cannot extract cancellation from `mu(v)mu(n)`. The signs align coefficientwise.

Classification: **proved_lemma**.

---

## 3. New z=hw=un compression and exact tau-phase collapse

For fixed `h`, put

\[
g_h=h t_h,\qquad a_0=B/t_h,\qquad c_h=C/(h t_h).
\]

The affine residual in the `w` coordinate is

\[
M_h(w)=c_h-a_0w.
\]

Now set

\[
\boxed{z=h w=hvn=u n.}
\tag{3.1}
\]

Then exactly

\[
\boxed{
M_h(w)=\frac{C-Bz}{h t_h}.}
\tag{3.2}
\]

Write

\[
R(z)=C-Bz.
\]

The affine endpoint is `R(z)>0`, and the exact primitive mask is

\[
1_{(R(z)/(h t_h),h t_h)=1}.
\]

The explicit material/exceptional factor simplifies to

\[
\begin{aligned}
(h t_h)^{-i\tau}
M_h(w)^{\beta_0-i\tau-1}
&=(h t_h)^{-i\tau}
\left(\frac{R(z)}{h t_h}\right)^{\beta_0-i\tau-1}\\
&=\boxed{(h t_h)^{1-\beta_0}R(z)^{\beta_0-i\tau-1}.}
\end{aligned}
\tag{3.3}
\]

This removes a tempting source of false cancellation: there is **no independent `g_h^{-i tau}` oscillation** after the affine density is restored. For fixed `z`, every admissible `h` state has the same explicit phase `R(z)^{-i tau}`.

The inherited projector scalar and exact physical Mellin/tensor kernel still depend on `tau` and remain literal. G693 does not replace that coupled kernel by a free Fourier average.

Classification: **proved_lemma**.

---

## 4. Smallest exact surviving finite main

Let

\[
\rho_{\rm proj}(\tau)
=-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}.
\]

Define the finite coefficient

\[
\begin{aligned}
\mathcal C^{\rm sh}_{\lambda,\tau}(z)
:=\sum_{h\in\mathcal H_{\rm coh}\atop h|z}
&\sigma(r_h)\mu(t_h)(h t_h)^{1-\beta_0}
\chi(-B/t_h)\chi(z/h)\varepsilon(z/h)\\
&\times 1_{(R(z)/(h t_h),h t_h)=1}
\mathcal A^{\rm sh}_{h,\lambda,\tau}(z/h),
\end{aligned}
\tag{4.1}
\]

where every term is zero unless all original finite short-`v`, squarefree, factor/product/ratio, affine and one-count restrictions are satisfied.

Then the exact first-exceptional-residue short main is

\[
\boxed{
\mathfrak S^{(1)}_{\lambda,\rm sh}
=
\frac{q_0}{\varphi(q_0)}
\int_{\mathbb R}\rho_{\rm proj}(\tau)
\sum_{z\ge1\atop R(z)>0}
R(z)^{\beta_0-i\tau-1}
\mathcal C^{\rm sh}_{\lambda,\tau}(z)
\frac{d\tau}{2\pi}.}
\tag{4.2}
\]

Equation (4.2) is the smallest exact finite-main interface G693 can justify without erasing physical structure.

It retains literally:

- the finite short-`v` support inside `mathcal A`;
- the compressed target state `t_h=(B,C/h)`;
- `r_g=1/2` and its sign `sigma(r_h)`;
- the exact primitive gcd mask;
- the affine positivity endpoint;
- the material `tau` kernel and projector scalar;
- all original split-dependent `u`, `n`, factor and ratio localizers;
- the fixed adversarial target.

The remaining coefficient is not a standard multiplicative function of `z`: `t_h`, `r_h`, the gcd mask and the split localizers still depend on the divisor `h`.

Classification: **proved_lemma / exact theorem-interface identity**.

---

## 5. mu(t_h) complement pairing does not cancel

Consider a prime `p` which is cleanly toggleable between `t_h` and `h` on two coherent unit rows, with `p|B,C` and `p` a unit for `chi`. At fixed `z`, the natural complement move is

\[
h'=ph,\qquad t_{h'}=t_h/p,\qquad w'=w/p.
\tag{5.1}
\]

Then

\[
h't_{h'}=h t_h,
\]

so the primitive gcd, `c_h`, `r_h` and the explicit exceptional amplitude are unchanged. The two real signs flip simultaneously:

\[
\mu(t_{h'})=-\mu(t_h),
\qquad
\varepsilon(w')=-\varepsilon(w).
\tag{5.2}
\]

The two character factors also acquire the same unit factor:

\[
\chi(-B/t_{h'})=\chi(p)\chi(-B/t_h),
\qquad
\chi(w')=\chi(p)\chi(w).
\tag{5.3}
\]

Since `chi(p)^2=1`,

\[
\boxed{
\mu(t_{h'})\varepsilon(w')
\chi(-B/t_{h'})\chi(w')
=
\mu(t_h)\varepsilon(w)
\chi(-B/t_h)\chi(w).}
\tag{5.4}
\]

Thus the natural affine-product-preserving `h/t_h` pairing is sign-preserving. If the physical split weights matched, the two states would reinforce; generally they do not match because `u` and `n` move between separate windows, so there is not even an exact involution.

If `p` belongs to the conductor, the attempted transfer leaves the same-character unit channel. The repaired factor-2 branch is precisely this phenomenon at the 2-adic conductor and remains noncancelling.

Classification: **universal complement cancellation refuted**.

---

## 6. Material tau cannot separate h states at fixed z

Equation (3.3) shows that all target-sharing decompositions over one `z` carry the same explicit factor

\[
R(z)^{-i\tau}.
\]

Hence the material integral cannot use `g_h^{-i tau}` to orthogonalize the `h` family: that phase has disappeared exactly. Any future tau cancellation theorem must act on the full coupled physical coefficient `mathcal C_{lambda,tau}^{sh}(z)`, including its real localizers and projector kernel.

The surviving material band also reaches very small nonzero `|tau|`, so phase spacing alone does not imply a uniform logarithmic gain.

Classification: **free g_h-phase cancellation refuted algebraically**.

---

## 7. Deterministic row complexity and surviving singleton states

For fixed `z`, every target-sharing state satisfies

\[
h|\gcd(z,\operatorname{rad}C),
\]

and after `h` is fixed the `v/n` split count is bounded by a divisor count. Thus the raw decomposition complexity is

\[
\ll \tau(z)^2.
\tag{7.1}
\]

This is finite but gives only subpower/divisor control, not arbitrary requested powers of `log N`.

The existing G677 elementary few-state criterion remains valid and deletes any explicitly sparse row family whose total divisor-complexity ledger is strong enough. G693 does not prove that criterion on a new macroscopic part of the entire short branch.

Singleton `v=1` states are still structurally possible. After any future legal long-`n` exceptional extraction, such states carry no moving `mu(v)` sign at all. Therefore no universal short-main cancellation can follow from `mu(v)mu(t_h)` alone.

---

## 8. Status of the requested attack mechanisms

| Mechanism | G693 verdict |
|---|---|
| `mu(v)` via `w=vn` divisor switching | **NO-GO / proved exact sign alignment** |
| `mu(t_h)` via natural complement toggle | **NO-GO / sign-preserving on unit channel** |
| material `g_h^{-i tau}` oscillation | **NO-GO / cancels algebraically in exact density** |
| repaired `r_g=1/2` factor-2 pairing | **NO universal cancellation; inherited parity/nonzero-factor obstruction retained** |
| deterministic row complexity | **limited existing few-state deletion only; no new macroscopic arbitrary-log region** |
| one-dimensional `z=un` finite-main compression | **PROVED exact structural strengthening** |
| arbitrary-log control of a nontrivial new macroscopic short component | **NOT PROVED** |
| whole H4 exceptional branch | **OPEN** |
| Goldbach | **OPEN** |

---

## 9. Exact diagnostics

`outputs/G693/checker.py` verifies:

- `t_h=(B,C/h)`, `(h,t_h)=1`, `a_h=B/t_h` and `mu(hv)mu(g_h)=mu(v)mu(t_h)` on 68,951 populated states;
- fixed-`w` Möbius sign alignment for all `w<=4999` with admissible squarefree splits;
- the phase identity (3.3) on randomized exact rows;
- shared-prime fixed-z toggle arithmetic alignment for both real values `chi(p)=+-1`;
- nonvanishing of the bare factor-2 local factor at `beta0>0`.

Finite checks are diagnostics only; the displayed arguments prove the exact lemmas.

---

## 10. Parent-facing promotion statement

> **G693 H4 short-main product compression.** On the hostile-certified Route332 coherent short branch, use `t_h=(B,C/h)` and `mu(hv)mu(g_h)=mu(v)mu(t_h)`. After the legal first exceptional extraction, group `v,n` by `w=vn`. For fixed `w`, all squarefree divisor splits have the same product Möbius sign. Then group by `z=h w=u n`. The affine residual is `R(z)/(h t_h)` with `R(z)=C-Bz`, and the explicit factor `g_h^{-i tau}M^{beta0-i tau-1}` equals `g_h^{1-beta0}R(z)^{beta0-i tau-1}`. Thus there is no independent `g_h` material oscillation. The exact finite short main is the one-dimensional `z` sum (4.2), with all target-sharing, `t_h`, `r_g=1/2`, gcd and split-localizer information retained in the coefficient (4.1). Natural shared-prime `h/t_h` complement moves preserve the arithmetic sign rather than reverse it. No arbitrary-log macroscopic short-branch deletion follows from current inputs; a new aggregate theorem for (4.1)/(4.2), or a proof that the existing few-state criterion covers a macroscopic component, remains necessary.

**Goldbach remains OPEN.**
