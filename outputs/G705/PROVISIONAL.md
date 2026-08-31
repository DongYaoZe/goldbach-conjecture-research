# G705 STRICT-BLIND PROVISIONAL ? H4 short exceptional z=un finite-main compression

Date: 2026-08-31
Durable child: `goldbach-g705-260831`
Logical session: `s_3f5f325949a86a8a7adbb864`

## Blind status

**STRICT BLIND WITH RESPECT TO G693.** Before freezing this provisional I did not read `outputs/G693`, Route350, or any synthesis known to be derived from G693. The derivation below uses Route332, the certified `t_h` / sign compression from G677 as maintained in Route337, earlier short-v inputs G661/G669, and the cached KMT/Guo primary text only for the inherited exceptional-character facts.

## Provisional verdict

**EXACT POSITIVE COMPRESSION / NO CANCELLATION THEOREM.** The short-v finite exceptional main admits a second exact product compression

\[
\boxed{w=vn,\qquad z=hw=un,\qquad R_z=C-Bz.}
\]

After the affine exceptional density is restored, the geometric `h,t_h` material-frequency phase cancels **exactly**. At the same time the two remaining physical M?bius signs on the squarefree `v,n` split have **constant coefficientwise parity**, so the divisor splits do not provide M?bius cancellation. The resulting `z` coefficient is a finite target-divisor/localizer coefficient. Natural shared-prime and factor-2 transfers do not give a sign-reversing involution. No whole short branch is deleted.

Goldbach remains OPEN.

---

## 1. Starting certified finite main

On a nonzero coherent primitive row write

\[
u=hv,\qquad h=(u,\operatorname{rad}C),\qquad (v,C)=1,
\]
\[
t_h=(B,C/h),\qquad g_h=h t_h,\qquad (h,t_h)=1,
\qquad a_h=B/t_h,
\]
with `g_h` squarefree. The exact outer sign compression is

\[
\boxed{\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).}
\tag{P705.1}
\]

On the coherent exceptional same-character branch let

\[
r_h=q_0/(q_0,c_h)\in\{1,2\},\qquad c_h=C/g_h,
\]
\[
\sigma(1)=1,\qquad\sigma(2)=-1.
\]

After one source-legal projector exceptional extraction, the certified finite short main can be written, with all exact physical support absorbed by zero extension of the weight, as

\[
\begin{aligned}
\mathfrak S^{(1)}_{\lambda,\rm sh}
={}&\frac{q_0}{\varphi(q_0)}
\int \rho_{\rm proj}(\tau)
\sum_h \sigma(r_h)\mu(t_h)g_h^{-i\tau}
\chi(-B/t_h)\\
&\quad\times
\sum_w \chi(w)
1_{M_h(w)>0}1_{(M_h(w),g_h)=1}
M_h(w)^{\beta_0-i\tau-1}
\mathcal D_{h,\lambda,\tau}^{\rm sh}(w)
\frac{d\tau}{2\pi},
\end{aligned}
\tag{P705.2}
\]
where

\[
M_h(w)=\frac{C}{h t_h}-\frac{B}{t_h}w,
\]
\[
\mathcal D_{h,\lambda,\tau}^{\rm sh}(w)
=
\sum_{\substack{v\mid w\\v\in\mathcal V^{\rm sh}_{h,\lambda}}}
\mu(v)\mu(w/v)
\mathscr W_{\lambda,\tau}(hv,w/v;g_h).
\tag{P705.3}
\]

No third short-v pole is introduced.

---

## 2. Coefficientwise squarefree split sign

Every nonzero term in (P705.3) has `mu^2(v)=mu^2(n)=1`, with `n=w/v`. Hence

\[
\boxed{\mu(v)\mu(n)=\lambda(vn)=\lambda(w).}
\tag{P705.4}
\]

This remains true when `v` and `n` share primes: a shared prime occurs twice in `w` and contributes `(+1)` to both sides. Define

\[
\mathcal A_{h,\lambda,\tau}^{\rm sh}(w)
=
\sum_{\substack{v\mid w\\v\in\mathcal V^{\rm sh}_{h,\lambda}\\
\mu^2(v)=\mu^2(w/v)=1}}
\mathscr W_{\lambda,\tau}(hv,w/v;g_h),
\tag{P705.5}
\]
with the exact physical zero extension retained. Then coefficientwise

\[
\boxed{\mathcal D_{h,\lambda,\tau}^{\rm sh}(w)
=\lambda(w)\mathcal A_{h,\lambda,\tau}^{\rm sh}(w).}
\tag{P705.6}
\]

No positivity is claimed for `A`; it can retain complex/signed physical kernels. The exact statement is that **all M?bius signs of the `v,n` divisor splits are identical for fixed `w`**. Thus any cancellation among those splits cannot be credited to M?bius parity.

---

## 3. The z=un product coordinate

Set

\[
\boxed{z=h w=hvn=un.}
\tag{P705.7}
\]

Then

\[
\boxed{R_z:=C-Bz=g_h M_h(w),}
\tag{P705.8}
\]
so `M_h(w)=R_z/g_h`. The endpoint becomes

\[
\boxed{R_z>0\iff z<C/B,}
\tag{P705.9}
\]
independent of the divisor split. The primitive mask becomes

\[
\boxed{\left(\frac{R_z}{g_h},g_h\right)=1.}
\tag{P705.10}
\]

Divisibility `g_h|R_z` is automatic: `g_h|C` and

\[
\frac{Bz}{g_h}
=\frac{Bhw}{h t_h}=\frac{B}{t_h}w\in\mathbb Z.
\]

---

## 4. Exact cancellation of the geometric material-tau phase

Using (P705.8),

\[
\begin{aligned}
g_h^{-i\tau}M_h(w)^{\beta_0-i\tau-1}
&=g_h^{-i\tau}
\left(\frac{R_z}{g_h}\right)^{\beta_0-i\tau-1}\\
&=\boxed{g_h^{1-\beta_0}R_z^{\beta_0-i\tau-1}.}
\end{aligned}
\tag{P705.11}
\]

Thus the visible geometric phase `g_h^{-i tau}` is cancelled exactly by the scaling part of the affine exceptional density. There is **no surviving h-dependent phase from this source**. The common geometric material-frequency phase is `R_z^{-i tau}`.

This does not make the full integrand tau-independent: the projector scalar `rho_proj(tau)` and the exact physical ratio/Fourier localizer inside `A_{h,lambda,tau}` remain. What is ruled out is a cancellation argument based only on oscillation of `g_h^{-i tau}` across target-sharing rows.

---

## 5. Full exact z coefficient

For fixed `z`, sum only over physical coherent `h|z` and put `w=z/h`. Define

\[
\begin{aligned}
\mathcal Z_{\lambda,\tau}^{\rm sh}(z)
:={}&
\sum_{\substack{h\mid z\\ h\in\mathcal H_{\rm coh}}}
\sigma(r_h)\mu(t_h)\lambda(z/h)
\chi(-B/t_h)\chi(z/h)
 g_h^{1-\beta_0}\\
&\qquad\times
1_{((C-Bz)/g_h,g_h)=1}
\mathcal A_{h,\lambda,\tau}^{\rm sh}(z/h).
\end{aligned}
\tag{P705.12}
\]

Then exactly

\[
\boxed{
\mathfrak S^{(1)}_{\lambda,\rm sh}
=
\frac{q_0}{\varphi(q_0)}
\int \rho_{\rm proj}(\tau)
\sum_{z<C/B}
(C-Bz)^{\beta_0-i\tau-1}
\mathcal Z_{\lambda,\tau}^{\rm sh}(z)
\frac{d\tau}{2\pi}.}
\tag{P705.13}
\]

All original `(h,v,n)` terms are counted once inside (P705.12); there is no division by divisor multiplicity and no artificial completion.

Since `h` is squarefree and `g_h=h t_h` with `(h,t_h)=1`,

\[
\boxed{\mu(t_h)\lambda(z/h)=\lambda(z)\mu(g_h).}
\tag{P705.14}
\]

Hence

\[
\boxed{
\mathcal Z_{\lambda,\tau}^{\rm sh}(z)
=\lambda(z)
\sum_{h\mid z}^{\rm phys}
\sigma(r_h)\mu(g_h)g_h^{1-\beta_0}
\chi(-B/t_h)\chi(z/h)
\mathbf 1_{\rm prim}
\mathcal A_{h,\lambda,\tau}^{\rm sh}(z/h).}
\tag{P705.15}
\]

Thus the complete physical M?bius parity on a fixed product state is compressed to a common Liouville sign `lambda(z)` times the primitive-gcd sign `mu(g_h)`. There is no independent `mu(h)` left to spend.

---

## 6. Natural shared-prime toggle: no sign reversal

Let `p|B`, `p|C`, and `v_p(C)=1`. This is the natural local situation in which a primitive squarefree row can move `p` between `t_h` and `h` while keeping the same primitive gcd. Start with `p not|h`, so `p|t_h`, and transfer a physical factor `p` from `n` to the target-sharing side:

\[
(h,t_h,n)\longmapsto(ph,t_h/p,n/p).
\tag{P705.16}
\]

For fixed `v`, this preserves `z=hvn`, `g_h=h t_h`, `R_z`, and `r_h`. The physical M?bius product is preserved; equivalently (P705.14) gives the same `lambda(z)mu(g_h)`.

If `p` is a unit modulo `q_0`, the character product is also invariant:

\[
\chi(-B/(t_h/p))\chi(z/(ph))
=
\chi(-B/t_h)\chi(z/h).
\tag{P705.17}
\]

If `p|q_0`, the full-conductor same-character factor is zero on the relevant nonunit/slope side rather than producing a sign-reversed partner. Thus the shared-prime transfer is not a cancellation involution.

For `v_p(C)>=2`, putting `p` into `h` forces overlap/higher multiplicity in `g_h` on the shared-prime branch, violating squarefree primitive support; there is no corresponding two-way toggle.

---

## 7. Factor-2 toggle after affine-density restoration

Take

\[
q_0=2^\nu q_{\rm odd},\quad \nu\in\{2,3\},
\qquad v_2(C)=\nu,
\qquad B\text{ odd}.
\]

For odd `h`, compare `h` with `2h`, keeping `z` fixed by transferring the factor `2` from `n` to `u`:

\[
(h,n_1=2n_2)\longmapsto(2h,n_2).
\tag{P705.18}
\]

Then `g_{2h}=2g_h`, `t_{2h}=t_h`, and the coherent residual toggles `r=1<->2`. Both `sigma(r)` and `mu(g)` change sign, so their product in (P705.15) is unchanged. The common `lambda(z)` is unchanged. Therefore the M?bius/root-number sign is **preserved**, not reversed.

After (P705.11), the formal density magnitude ratio is

\[
\boxed{2^{1-\beta_0},}
\tag{P705.19}
\]
with no residual `2^{-i tau}` phase. More decisively, on the even-conductor same-character channel the odd-`h` row has `n_1` even, hence `chi(n_1)=0`; it leaves the full-conductor same-character channel. The factor-2 map cannot pair two nonzero terms of that channel.

---

## 8. Completed-series comparison only

If one illegally completed the finite `v` factorization and replaced the physical split coefficient by a fully multiplicative `lambda(w)chi(w)` sequence, then

\[
\sum_{m\ge1}\frac{\lambda(m)\chi(m)}{m^s}
=\frac{L(2s,\chi^2)}{L(s,\chi)}.
\tag{P705.20}
\]

This has the same exceptional denominator direction rather than a compensating zero. It is **comparison only**. The physical `A_h(m)` is a finite localized divisor coefficient and need not be multiplicative, so (P705.20) is not used to assign any pole to the physical short packet.

---

## 9. Weakest remaining theorem target

The exact compression replaces a three-index finite main by a fixed-target reflected `z`-sum with a finite divisor coefficient. The honest successor theorem is a bound for the exact expression (P705.13), or an exact physical recombination of that finite main with another retained component.

The compression itself proves neither. In particular:

- divisor splits do not cancel by M?bius parity;
- `h` rows do not acquire useful geometric tau-orthogonality from `g_h^{-i tau}`;
- shared-prime transfers preserve the arithmetic sign;
- the factor-2 transfer does not stay inside the same-character unit layer and is not sign-reversing.

So the blind verdict is **exact compression + sharpened no-go, not deletion**.

Goldbach remains OPEN.

---

## 10. Finite diagnostics

Exact integer diagnostics, used only as sanity checks, gave:

```text
generic z/sign/tau compression PASS 15866
shared-prime transfer sign PASS 46104
factor-2 z-toggle sign/density PASS 6252
```

They verified (P705.4), (P705.11), (P705.14), shared-prime sign preservation, and factor-2 preservation of `sigma(r)` times the physical M?bius sign with density ratio `2^(1-beta_0)`.

## Provisional classification

| Claim | blind provisional classification |
|---|---|
| `w=vn` finite grouping | certified input / exact recheck |
| `z=un=h w` compression | **proved exact algebra** |
| affine endpoint becomes `C-Bz>0` | **proved** |
| primitive mask becomes `((C-Bz)/g_h,g_h)=1` | **proved** |
| `g_h^{-i tau}` survives as h-oscillation after affine density | **FALSE** |
| geometric tau scaling identity (P705.11) | **proved** |
| squarefree `v,n` split signs vary with divisor assignment | **FALSE** |
| `mu(v)mu(n)=lambda(w)` coefficientwise | **proved** |
| full z-sign `mu(t_h)lambda(z/h)=lambda(z)mu(g_h)` | **proved** |
| shared-prime h/t toggle reverses sign | **FALSE; sign preserved** |
| factor-2 toggle supplies same-channel cancellation | **FALSE** |
| completed `lambda chi` comparison is the physical packet | **NO / comparison only** |
| exact z finite-main interface | **proved theorem-interface identity** |
| whole short exceptional branch deleted | **NO / OPEN** |
| Goldbach | **OPEN** |
