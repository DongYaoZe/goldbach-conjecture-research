# G677 RESULT — H4 exceptional short-v finite-main compression and deterministic few-state collar

Date: 2026-08-31
Durable child: `goldbach-g677-260831`
Logical session: `s_8482986602d0465e19f98838`

## Verdict

**STRUCTURAL ADVANCE + LIMITED DETERMINISTIC DELETION; NO UNIFORM SHORT-v CLOSURE. H4 and Goldbach remain OPEN.**

G677 keeps the physical short-`v` branch finite and does not manufacture a third exceptional residue. The main new result is an exact target-sharing compression that removes an apparent source of cancellation rather than creating one.

On the hostile-certified coherent exceptional H4 branch write the squarefree outer variable as
\[
 u=hv,\qquad h=(u,\operatorname{rad}C),\qquad (v,C)=1,
\]
and put
\[
 g_h=(Bhv,C)=(Bh,C),\qquad a_h=Bh/g_h,\qquad c_h=C/g_h.
\]
Every nonzero primitive row has `g_h` squarefree. Since `h|C` and `h|g_h`, define
\[
\boxed{t_h:=g_h/h.}
\]
Then coefficientwise
\[
\boxed{
 t_h=(B,C/h),\qquad (h,t_h)=1,
 \qquad g_h=h t_h,
 \qquad a_h=B/t_h.
}
\tag{G677.1}
\]
In particular `t_h|B`. More importantly, the two physical outer Möbius signs recombine as
\[
\boxed{
 \mu(hv)\mu(g_h)=\mu(v)\mu(t_h).
}
\tag{G677.2}
\]
Thus **the target-sharing variable `h` carries no surviving Möbius sign at all** on a nonzero primitive row. Any cancellation across `h` must come from the repaired `r_g=1/2` sign, the material `tau` phase, exact endpoints/localizers, or another physical component. It cannot come from `mu(h)`.

The full primitive slope becomes
\[
\boxed{a=a_hv=(B/t_h)v.}
\tag{G677.3}
\]
Hence a short block `v<=V_*` does force `a<=BV_*`. This is a genuine simplification, but on the coherent exceptional channel the long variable is the same-character sequence `mu(n)chi(n)`, whose global transform is `1/L(s,chi)`. Therefore the small slope is **not** a license to apply ordinary Möbius BV and discard the exceptional main.

G677 also obtains a direct deterministic bound for truly few physical rows. Uniformly in real `tau`,
\[
|\mathcal P_1^{(\tau)}(M)|\le \tau(M)\log M.
\]
For an affine row `M=c-an>0`, elementary divisor switching gives
\[
\boxed{
\sum_{1\le n\le Y\atop c-an>0}\tau(c-an)
\le 2Y\tau(a)(1+\log c)+2\sqrt c.
}
\tag{G677.4}
\]
Consequently, after charging the inherited fixed logarithmic tensor/`tau`-kernel budget, a family of `S` short physical rows is arbitrary-log negligible whenever its explicit divisor-complexity ledger satisfies a condition of the form
\[
\boxed{
 \sum_{	ext{rows}}\tau(a)
 \ll X L^{-A-C_0}
}
\tag{G677.5}
\]
for the required fixed `A` and the fixed inherited budget `C_0`. This is a real **few-state deterministic collar**. The hostile-certified H4 anatomy does not imply (G677.5) for the whole short branch: `X`, `B`, the number of target-sharing divisors, and `tau(a)` are only controlled at subpower/structural level. Thus state counting alone does not close G677.

Finally, G677 gives a narrower exact finite-main interface by grouping the two still-physical Möbius variables through `w=vn`; see Section 5. The result is a localized divisor coefficient rather than a third pole. No exact `h`, `r_g`, or `tau` recombination was found that annihilates that finite main.

**Goldbach remains OPEN.**

---

## 1. Certified exceptional coordinate and the short-v rule

The hostile-certified primitive collapse is
\[
q=Bu=ga,\qquad C=gc,\qquad M=c-an,\qquad(a,c)=1,
\]
\[
\mathcal P_{Bu}^{(\tau)}(gM)
=1_{\mu^2(g)=1}1_{(M,g)=1}
\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M).
\tag{1.1}
\]
The possible primitive real exceptional character `chi`, conductor `q0`, has a simple real zero `beta0` in the inherited exceptional alternative. Its projector transform is exactly
\[
\sum_M\frac{\chi(M)\mathcal P_1^{(\tau)}(M)}{M^s}
=-\frac{L'(s-i\tau,\chi)}{L(s+i\tau,\chi)}.
\tag{1.2}
\]
The repaired maximally coherent affine branch is
\[
\boxed{r_g=q_0/(q_0,c)\in\{1,2\}.}
\tag{1.3}
\]
Writing `sigma(1)=1`, `sigma(2)=-1`, the same-character coefficient on that branch has the exact form
\[
\kappa(a_hv,c_h;q_0)
=\sigma(r_h)\chi(-a_h)\chi(v).
\tag{1.4}
\]

The physical short-`v` transform for a fixed `h`, physical cell `lambda` and material `tau` is a finite sum
\[
D^{\rm sh}_{h,\lambda,\tau}(s)
=\sum_{v\in\mathcal V^{\rm sh}_{h,\lambda}}
\mu(v)\chi(v)W_{h,\lambda,\tau}(v)v^{-s}.
\tag{1.5}
\]
Because the set is finite, this is an entire Dirichlet polynomial. Therefore
\[
\boxed{D^{\rm sh}_{h,\lambda,\tau}(s)
\text{ has no pole at }s=\beta_0.}
\tag{1.6}
\]
This is an elementary rederivation of the short-length guardrail. The infinite completed identity `E(s)/L(s,chi)` is a global statement and cannot be assigned as a third residue to one finite physical short block.

G677 had already read the earlier candidate G661 before freezing its own provisional, so it does **not** claim blindness relative to G661. It did, however, freeze its independent `t_h`/sign derivation before opening the Wave29 blind duplicate G669. G669 subsequently agreed with the finite-entire rule and found no short-packet third pole.

---

## 2. Exact target-sharing compression

Let nonzero `mu(u)` support give
\[
u=hv,
\qquad h=(u,\operatorname{rad}C),
\qquad(v,C)=1.
\tag{2.1}
\]
Then `h` is squarefree, `h|C`, `(h,v)=1`, and
\[
g_h=(Bhv,C)=(Bh,C).
\tag{2.2}
\]
Because `h|Bh` and `h|C`, one has `h|g_h`. A nonzero primitive row in (1.1) has `mu^2(g_h)=1`, so `g_h` is squarefree. Write
\[
g_h=h t_h.
\tag{2.3}
\]
Then automatically `(h,t_h)=1`. Dividing the exact gcd by `h` gives
\[
\begin{aligned}
t_h
&=\frac{(Bh,C)}h
=(B,C/h).
\end{aligned}
\tag{2.4}
\]
This proves the first part of (G677.1). Since `t_h|B`,
\[
a_h=\frac{Bh}{g_h}=\frac B{t_h},
\tag{2.5}
\]
which proves the rest.

For the signs,
\[
\begin{aligned}
\mu(hv)\mu(g_h)
&=\mu(h)\mu(v)\mu(h)\mu(t_h)\\
&=\mu(v)\mu(t_h),
\end{aligned}
\tag{2.6}
\]
because `h,v,t_h` are pairwise coprime where required and squarefree on a nonzero row. This proves (G677.2).

Substituting (1.4), the complete moving bare coefficient can therefore be normalized as
\[
\boxed{
\Omega_{h,\tau}(v)
=
\sigma(r_h)\mu(t_h)(h t_h)^{-i\tau}
\chi(-B/t_h)\,\mu(v)\chi(v),
}
\tag{2.7}
\]
up to the fixed exceptional projector scalar and the exact physical masks/localizers.

This is the first main G677 conclusion: the apparent `mu(h)` cancellation is fictitious. It is consumed exactly by the primitive-collapse sign `mu(g_h)`.

### Local prime interpretation

The formula also explains the support prime by prime. If a prime divides both `h` and `t_h`, then it divides `g_h` twice, contradicting squarefree primitive support. Thus target primes already placed in `h` cannot simultaneously survive in the residual gcd factor `t_h`. This is exactly the local content of `(h,t_h)=1`.

---

## 3. Short-v gives a small primitive slope, but not ordinary exceptional cancellation

From (G677.3),
\[
a=(B/t_h)v.
\]
Therefore
\[
v\le V_*\quad\Longrightarrow\quad a\le BV_*.
\tag{3.1}
\]
This is a genuine deterministic simplification of the affine geometry.

However, after the first exceptional projector direction is isolated, full coherence turns the reflected character into the same character of the long variable:
\[
\chi(c_h-a_hvn)=\sigma(r_h)\chi(-a_h)\chi(v)\chi(n).
\tag{3.2}
\]
The physical long sign is therefore
\[
\mu(n)\chi(n).
\tag{3.3}
\]
Its completed transform is
\[
\sum_n\frac{\mu(n)\chi(n)}{n^s}=\frac1{L(s,\chi)},
\tag{3.4}
\]
with the same possible exceptional zero in the denominator. This is precisely why the KMT/Guo exceptional branch must be retained.

Accordingly, (3.1) cannot be combined with ordinary target-sieved Möbius BV as though (3.3) were generic `mu(n)`. Route326 remains a valid hostile-certified component theorem for its target-sieved Möbius descendant, but it does not erase the coherent same-character exceptional finite main merely because `a` is small.

---

## 4. A deterministic few-state bound before exceptional decomposition

There is nevertheless a direct bound for genuinely sparse short physical rows which avoids exceptional contour algebra entirely.

For real `tau`,
\[
\mathcal P_1^{(\tau)}(M)
=\sum_{kE=M}\mu(E)\log k\,(k/E)^{i\tau},
\]
so
\[
\boxed{
|\mathcal P_1^{(\tau)}(M)|
\le\tau(M)\log M.
}
\tag{4.1}
\]

Let `M=c-an>0` on an interval containing at most `Y` integers `n`. Since
\[
\tau(m)\le2\sum_{d\le\sqrt m}1_{d|m},
\]
we have
\[
\sum_n\tau(c-an)
\le
2\sum_{d\le\sqrt c}
\#\{n\le Y:an\equiv c\pmod d\}.
\tag{4.2}
\]
The congruence has at most
\[
Y(a,d)/d+1
\]
solutions. Also
\[
(a,d)=\sum_{e|a,e|d}\varphi(e),
\]
so
\[
\sum_{d\le D}\frac{(a,d)}d
\le (1+\log D)\sum_{e|a}\frac{\varphi(e)}e
\le(1+\log D)\tau(a).
\tag{4.3}
\]
Equations (4.2)--(4.3) prove (G677.4).

Combining with (4.1), one physical row is bounded by
\[
\boxed{
\sum_n|\mathcal P_1^{(\tau)}(c-an)|
\ll
L\{Y\tau(a)(1+\log c)+\sqrt c\}.
}
\tag{4.4}
\]
This remains valid with a bounded physical cutoff, and fixed smooth/tensor variation costs only the inherited fixed logarithmic budget.

Thus, for one exact H4 cell, if a subset `R_sh` of short rows obeys
\[
\sum_{(h,v)\in R_{\rm sh}}\tau((B/t_h)v)
\ll X L^{-A-C_0-2},
\tag{4.5}
\]
and the square-root endpoint total is correspondingly below `XYL^{-A}`, then its complete contribution is `O_A(XYL^{-A})`.

This gives an explicit deterministic deletion criterion for singleton/few-state sectors. It is stronger than merely saying “the `v` sum is finite.”

### Why it does not close all short-v

A crude state count is only
\[
\#\{(h,v):hv\asymp X,\ h|\operatorname{rad}C,\ v\le V_*\}
\ll V_*\tau(\operatorname{rad}C).
\tag{4.6}
\]
Neither `tau(rad C)` nor `tau((B/t_h)v)` is hostile-certified to be small enough, relative to every possible subpower `X`, to imply (4.5) with arbitrary requested logarithmic strength. The project protocol forbids spending a generic `N^{o(1)}` factor against a fixed logarithmic saving. Therefore G677 stops at the explicit criterion (4.5).

---

## 5. Narrowest exact finite exceptional main: group v and n by their physical product

G677 can compress the retained finite exceptional main one step further without taking a norm or inventing a contour.

Assume only that the first projector exceptional residue has been legally isolated. Put
\[
\rho_{\rm proj}(\tau)
=-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}.
\tag{5.1}
\]
For fixed `h`, let
\[
t=t_h,\qquad g=ht,\qquad a_0=B/t,\qquad c_h=C/(ht).
\tag{5.2}
\]
Then the affine residual is
\[
M_h(v,n)=c_h-a_0vn.
\tag{5.3}
\]
It depends on `v,n` only through
\[
w=vn.
\]
The exact gcd mask also depends on the same product:
\[
1_{(M_h(v,n),g)=1}=1_{(c_h-a_0w,ht)=1}.
\tag{5.4}
\]
And, for a Dirichlet character,
\[
\chi(v)\chi(n)=\chi(w)
\tag{5.5}
\]
including the zero convention on nonunits.

Let the exact physical transformed weight be extended by zero outside all original `u`, `n`, factor/product/ratio and endpoint supports. Define the localized finite divisor coefficient
\[
\boxed{
\mathcal D^{\rm sh}_{h,\lambda,\tau}(w)
:=
\sum_{v|w\atop v\in\mathcal V^{\rm sh}_{h,\lambda}}
\mu(v)\mu(w/v)
\mathscr W_{\lambda,\tau}(hv,w/v;ht).
}
\tag{5.6}
\]
Because the weight is extended by zero, (5.6) preserves the exact split-dependent physical support rather than completing it artificially.

The mandatory short same-character first-residue functional therefore becomes
\[
\boxed{
\begin{aligned}
\mathfrak S^{(1)}_{\lambda,\rm sh}
={}&\frac{q_0}{\varphi(q_0)}
\int_{\mathbb R}\rho_{\rm proj}(\tau)
\sum_{h\in\mathcal H_{\rm coh}}
\sigma(r_h)\mu(t_h)(h t_h)^{-i\tau}
\chi(-B/t_h)\\
&\quad\times
\sum_{w\ge1}
\chi(w)
1_{M_h(w)>0}
1_{(M_h(w),h t_h)=1}
M_h(w)^{\beta_0-i\tau-1}
\mathcal D^{\rm sh}_{h,\lambda,\tau}(w)
\frac{d\tau}{2\pi},
\end{aligned}
}
\tag{5.7}
\]
where
\[
M_h(w)=C/(h t_h)-(B/t_h)w.
\tag{5.8}
\]

Equation (5.7) is G677's **narrowest exact residual finite-main interface**. It retains:

- the finite short-`v` information inside `D_sh`;
- both physical Möbius signs in the localized divisor coefficient;
- the exact target-sharing state `h`;
- the compressed gcd state `t_h`;
- the repaired `r_g=1/2` sign;
- the material `tau` kernel and `g^{-i tau}` phase;
- the exact positive affine endpoint;
- the exact primitive gcd mask;
- all original split-dependent localizers through the zero extension of `mathscr W`.

No sign has been spent by a positive norm.

### Completed comparison only

If one **artificially** removed all split-dependent `v,n` localizers and summed over all factorizations `w=vn`, then the inner coefficient in (5.6) would become
\[
(\mu*\mu)(w),
\]
whose `chi`-twisted Dirichlet series is
\[
1/L(s,\chi)^2.
\]
This is not a replacement for the physical packet. It is only a useful no-free-lunch comparison: completing the finite divisor split does not reveal a hidden Möbius zero; it strengthens the same exceptional direction.

---

## 6. The natural r_g=1/r_g=2 transfer does not give a physical cancellation

The only natural mixed two-adic toggle occurs for an even exceptional conductor
\[
q_0=2^\nu q_{\rm odd},\qquad\nu\in\{2,3\},
\]
with
\[
v_2(C)=\nu,\qquad B\text{ odd}.
\tag{6.1}
\]
Take an odd target-sharing state `h` and compare it with `2h`, keeping odd target-coprime `v` fixed. Then
\[
\boxed{
g_{2h}=2g_h,\qquad a_{2h}=a_h,\qquad c_h=2c_{2h}.}
\tag{6.2}
\]
The compressed `t_h` is unchanged. Since `sigma(2)=-sigma(1)`, the fixed arithmetic scalar ratio before any fictitious third Mellin variable is
\[
\boxed{-2^{-i\tau}.}
\tag{6.3}
\]
Thus the scalar coefficients alone may cancel only at discrete frequencies satisfying `2^{-i tau}=1`; this is not a physical identity because the affine targets, gcds, endpoints and factor windows differ.

There is a unique obvious affine scaling that makes the residuals proportional. Pair
\[
n_1=2n_2.
\]
Then
\[
\boxed{
c_h-a_hv n_1=2(c_{2h}-a_{2h}v n_2).}
\tag{6.4}
\]
But on the coherent even-conductor same-character layer, `n_2` is odd. Hence `n_1=2n_2` is nonunit modulo the conductor and
\[
\chi(n_1)=0.
\]
The map leaves the same-character exceptional channel. It pairs, at best, with a nonunit/lower-conductor physical layer rather than the `r_g=1` same-character exceptional main.

Moreover the original physical Möbius product is preserved, not reversed:
\[
\mu(hv)\mu(2n_2)
=\mu(2hv)\mu(n_2).
\tag{6.5}
\]
With the common `mu(E)` factor restored, the full three-Möbius physical sign is likewise the same. Therefore the product-preserving factor-2 transfer supplies **no sign-reversing involution** that could cancel the short exceptional main.

This is stronger than the bare global `1-2^{-s-i tau}` no-go for the present task: it is a direct statement about the only natural physical factor transfer, without introducing a third Mellin parameter.

---

## 7. Material tau and why no phase-only theorem is claimed

Route278 already removes the complete central and far material-frequency sectors, leaving only a punctured band
\[
L^{-J(A)}\le|\tau|\le L^{D(A)}.
\]
Its proof is an aggregate theorem with the actual `m`-dependent kernel; it cannot be applied to individual exceptional residue pieces after arbitrary rearrangement.

Equation (5.7) therefore keeps `tau` literal. G677 does not claim cancellation from `g^{-i tau}` alone. In particular, the surviving band reaches frequencies much smaller than the reciprocal logarithmic spacing of many subpower target-sharing states, so there is no uniform orthogonality statement merely from the existence of distinct `h` values. A future `tau` cancellation theorem must use the actual inverse ratio kernel and the coupled finite main (5.7).

---

## 8. Primary-source and comparison audit

G677 directly read the cached primary KMT and Guo source text used for the inherited exceptional-character facts.

### KMT

`outputs/G610/sources/kmt_linnik.tex`, SHA-256
`39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`.

The primary text states a zero-free alternative with at most one exceptional zero, real and simple, corresponding to a unique real character in the relevant smooth-modulus setting. G677 uses this only as support for the inherited possible simple exceptional character; it does not infer a new short-`v` transform theorem from KMT.

`outputs/G610/sources/kmt_mainthms.tex`, SHA-256
`48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.

The source explicitly retains the most-correlated character direction in the progression variance architecture. This is consistent with keeping `mu(n)chi(n)` rather than declaring it generic Möbius cancellation.

### Guo

`outputs/G610/sources/guo_exceptional_modulus.tex`, SHA-256
`698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`.

The source gives one possible global primitive real exceptional conductor for its specified KMT family, with
\[
q_0\le e^{R^\rho}R^2,
\]
and an ineffective `q0 >>_A R^A` lower bound. G677 does **not** transfer Guo's exceptional-shift counting theorem to the H4 target-sharing variable `h`: the geometries are different, and coherence of `C/g_h` does not create Guo's shift average.

### Post-derivation comparison

`outputs/G669/RESULT.md`, SHA-256
`a677a78017743c07c16bbd397085483549c28b67a892d84366fccc980a806c80`, was opened only after G677 froze `INDEPENDENT_PROVISIONAL.md` with SHA-256
`5e11a3e09cafc2227399f18e601f791164889ce1968b5ea7a2ad50da979992da`.

G669 independently confirms the finite-entire short-`v` rule and the lack of a generic finite-Euler or `r_g=1/2` deletion. G677's new `t_h` compression, sign cancellation (G677.2), product-residual formula (5.7), and physical factor-2 parity no-go are additional to that comparison.

For transparency, G677 had read candidate `outputs/G661/RESULT.md` before its own provisional, so no blind claim is made relative to G661.

---

## 9. Exact diagnostics

`outputs/G677/check_g677.py` uses only elementary integer arithmetic. Current output is

```text
compression PASS 126258
2-adic transfer PASS 3618
divisor bound diagnostics PASS 5491
```

It checks:

1. the exact identities `t_h=(B,C/h)`, `a_h=B/t_h`, `(h,t_h)=1`, and `mu(hv)mu(g_h)=mu(v)mu(t_h)` on more than 100,000 populated small rows;
2. the natural even-conductor factor-transfer identities `g_2=2g_1`, equal primitive slopes and halved primitive target;
3. finite instances of the elementary affine divisor bound (G677.4).

These computations are diagnostics only; the displayed proofs establish the exact lemmas.

---

## 10. Claim classification

| Claim | G677 classification |
|---|---|
| physical short-`v` transform is a finite entire Dirichlet polynomial | **PROVED elementary / independently rederived; G669 confirms** |
| short block has an inherited third pole at `beta0` | **REFUTED** |
| `h|g_h` on target-sharing states | **PROVED exact** |
| `t_h=g_h/h=(B,C/h)` | **PROVED exact** |
| `a_h=B/t_h`, hence short `v` gives `a<=BV_*` | **PROVED exact** |
| `mu(hv)mu(g_h)=mu(v)mu(t_h)` | **PROVED exact** |
| target-sharing `mu(h)` supplies cancellation | **REFUTED: it cancels identically with the `h` part of `mu(g_h)`** |
| generic small-slope ordinary Möbius BV deletes coherent exceptional main | **NO; wrong coefficient direction `mu chi`** |
| affine divisor bound (G677.4) | **PROVED elementary** |
| explicit few-state criterion (G677.5) | **PROVED sufficient condition** |
| hostile H4 anatomy forces that criterion for all short states | **NO / OPEN** |
| exact `w=vn` compression (5.7) with physical localizers retained | **PROVED algebraic theorem-interface identity** |
| completed `(mu*mu)chi` comparison is the physical packet | **NO; comparison only** |
| natural `r_g=1/2` factor-2 map stays in same-character unit layer | **REFUTED by parity** |
| that factor transfer reverses the physical Möbius sign | **REFUTED; sign is preserved** |
| universal cancellation across `h`, `r_g`, or `tau` | **NO theorem found** |
| whole short exceptional branch `O_A(XYL^{-A})` | **OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 11. Parent-safe successor statement

A safe successor theorem/interface is:

> **H4 short-exceptional finite-main rule with target-sharing compression.** On every hostile-certified coherent primitive H4 state, split squarefree `u=hv` with `h=(u,rad C)` and `(v,C)=1`. Put `t_h=(B,C/h)`. Every nonzero primitive row satisfies `g_h=h t_h`, `(h,t_h)=1`, `a_h=B/t_h`, and the physical outer signs satisfy `mu(hv)mu(g_h)=mu(v)mu(t_h)`. Hence the short `v` transform is a finite entire Dirichlet polynomial and carries no third exceptional pole; moreover there is no surviving Möbius sign in `h`. Genuinely few physical rows can be deleted by the elementary affine divisor bound (G677.4) whenever the explicit row-count/divisor-complexity criterion (G677.5) holds. In general it is not known to hold. After one legal projector exceptional extraction, the exact residual short main may be written in the `w=vn` form (5.7), preserving the finite `v` divisor coefficient, `h,t_h`, `r_g=1/2`, `tau`, endpoints, gcd masks and physical localizers. The natural factor-2 transfer between `r_g=1` and `r_g=2` leaves the same-character unit layer and preserves rather than reverses the physical Möbius sign, so it is not a cancellation involution. Arbitrary-log control of the remaining finite main is open.

This narrows the theorem target and certifies a limited deterministic collar, but it does not close H4.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
