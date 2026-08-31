# G629 TRACE — direct integrated-Fourier attack on punctured H4 Type II

Date: 2026-08-31
Durable child: `goldbach-g629-260831`
Logical session: `s_d578ee1fdba63c6168620d56`

## 0. Scope and protocol

Task: attack the hard primitive balanced H4 punctured-`tau` Type-II sector after the two-stage target-gcd descent, while retaining the **actual** ratio-Fourier integral and all physical Möbius signs. Fixed adversarial even target throughout. No target averaging is used as a positive step.

Inputs read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G629.md`;
- hostile-certified `synthesis/PARENT_ROUTE_278_hostile_certified_repaired_H4_punctured_tau.md`;
- candidate `synthesis/PARENT_ROUTE_284_candidate_H4_punctured_tau_target_gcd_descent.md`;
- `outputs/G612/RESULT.md` and the relevant parts of `outputs/G612/TRACE.md`;
- G609 hostile functional audit for the actual `m`-dependent ratio-Fourier kernel and mixed seminorms;
- cached primary Murty--Vatwani PDF, re-read directly at Proposition 3;
- cached Tao--Teräväinen source section used only as a decomposition/no-match comparison, not as a positive H4 theorem;
- Route096/G169 only as prior negative context for four-Möbius second moments.

No Lean/lake command was run. No push was performed. All writes are under `outputs/G629/`.

---

## 1. Independent recheck of the G612/Route284 target-gcd anatomy

Work on a nonzero Möbius tuple

\[
kE+an=c,\qquad (a,c)=1,\qquad \mu(E)\mu(n)\ne0.
\tag{1.1}
\]

Define

\[
d=(E,c).
\]

Because `d|c,E`, equation (1.1) gives `d|an`; since `(a,c)=1`, also `(a,d)=1`, so `d|n`. Since `E,n` are squarefree on nonzero Möbius support, `d` is squarefree and

\[
E=dE_1,\qquad n=dn_1,\qquad c=dc_1,
\]
with

\[
(d,E_1n_1)=1,\qquad kE_1+an_1=c_1.
\tag{1.2}
\]

Also `(E_1,c_1)=1`: a prime dividing both would divide `E` and `c`, hence would already divide `d`, contradicting squarefreeness of `E=dE_1`.

Any populated tuple has `(a,k)=1`, since a common prime divisor of `a,k` would divide `c` in (1.1), contradicting `(a,c)=1`.

Now define

\[
e=(k,c_1).
\]

Then `e|an_1`, `(e,a)=1`, so `e|n_1`. Hence `e` is squarefree. Since `(d,n_1)=1`, `(d,e)=1`. Write

\[
k=ek_2,\qquad n_1=en_2,\qquad c_1=ec_2.
\]

Then exactly

\[
\boxed{k_2E_1+an_2=c_2,}
\tag{1.3}
\]

and

\[
(E_1,c_2)=(k_2,c_2)=(a,c_2)=(a,k_2)=1,
\qquad (de,E_1n_2)=1.
\tag{1.4}
\]

The sign and phase transport exactly:

\[
\boxed{
\mu(E)\mu(n)(k/E)^{i\tau}
=\mu(e)\mu(E_1)\mu(n_2)(e/d)^{i\tau}(k_2/E_1)^{i\tau}.
}
\tag{1.5}
\]

This reproduces the algebra of G612/Route284 without relying on its finite checker. `CHECKER.py` independently checks 283,550 populated finite tuples.

### 1.1 Type-I re-entry gate

On a fixed `(d,e)` packet the descended lengths are

\[
E'\asymp E_0/d,\qquad Y'\asymp Y/(de).
\]

The source-legal Möbius BV gate is

\[
E'\le (Y')^{1/2}L^{-B},\qquad L=\log N.
\]

Squaring and rearranging gives exactly

\[
\boxed{\frac d e\ge \frac{E_0^2}{Y}L^{2B}.}
\tag{1.6}
\]

Murty--Vatwani, *A remark on a conjecture of Chowla*, Proposition 3 (citing Siebert--Wolke) was re-read directly from the cached primary PDF. It states that for every `A>0` there is `B(A)` such that

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{r\pmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv r\pmod q}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\tag{1.7}
\]

The maximum is over all residue classes and all endpoints. Thus the hard state may indeed be restricted, after the already-audited smooth partial-summation ledger, to

\[
de=Y^{o(1)},\qquad d/e< (E_0^2/Y)L^{2B}.
\tag{1.8}
\]

I use (1.8) only as the inherited/cross-checked anatomy. G629 does not claim a new proof of the entire Route284 outer restoration.

---

## 2. Exact integrated convolution projection

This is the main new structural calculation.

For one actual physical factor cell, write

\[
m=kE>0,\qquad z=\log(k/E),
\]

and let `F_m(z)` denote the actual smooth ratio-cell profile in `(m,z)` coordinates. Use the Route278/G609 Fourier normalization

\[
\widehat F_m(\tau)=\frac1{2\pi}\int_{\mathbb R}F_m(z)e^{-i\tau z}\,dz,
\qquad
F_m(z)=\int_{\mathbb R}\widehat F_m(\tau)e^{i\tau z}\,d\tau.
\tag{2.1}
\]

The primitive projector satisfies

\[
\mathcal P_1^{(\tau)}=\Lambda_\tau*h_\tau,
\qquad
\Lambda_\tau(a)=\Lambda(a)a^{i\tau},
\]

\[
h_\tau(b)=b^{i\tau}\sum_{r|b}\mu(r)r^{-2i\tau}.
\tag{2.2}
\]

Therefore, term by term,

\[
(\Lambda_\tau*h_\tau)(m)
=\sum_{ab=m}\Lambda(a)
\sum_{r|b}\mu(r)(m/r^2)^{i\tau}.
\tag{2.3}
\]

Integrating against the **actual** kernel and using Fourier inversion gives

\[
\begin{aligned}
\int_{\mathbb R}\widehat F_m(\tau)\mathcal P_1^{(\tau)}(m)\,d\tau
&=\sum_{ab=m}\Lambda(a)\sum_{r|b}\mu(r)
F_m\!\left(\log\frac{m}{r^2}\right)\\
&=\sum_{r|m}\mu(r)
F_m\!\left(\log\frac{m}{r^2}\right)
\sum_{a|m/r}\Lambda(a)\\
&=\boxed{
\sum_{r|m}\mu(r)\log\frac mr
F_m\!\left(\log\frac{m}{r^2}\right).
}
\end{aligned}
\tag{2.4}
\]

Here the last step is the elementary exact identity `sum_{a|q} Lambda(a)=log q`.

Putting `E=r`, `k=m/r`, the right side is exactly the original physical divisor factorization because

\[
\log(m/r)=\log k,\qquad
\log(m/r^2)=\log(k/E).
\]

So the integrated `Lambda_tau*h_tau` opening is not merely formally equivalent: the actual ratio-Fourier kernel **projects the convolution back onto the original divisor `E`**.

`CHECKER.py` verifies (2.4) on `m<=220` with maximum floating error `2.7e-15` for a nontrivial test profile. The proof above is exact; the finite check is diagnostic only.

**Classification:** new `proved_lemma`.

---

## 3. The pointwise `h_tau(1)=1` prime face disappears after actual Type-II integration

G612 correctly warns that pointwise in `tau`,

\[
h_\tau(1)=1,
\]
so (2.2) contains the exact term

\[
\Lambda(m)m^{i\tau}.
\tag{3.1}
\]

However, G629 is explicitly required to retain the actual Fourier integral. Integrating just this face over the full line gives

\[
\boxed{
\Lambda(m)\int_{\mathbb R}\widehat F_m(\tau)m^{i\tau}\,d\tau
=\Lambda(m)F_m(\log m).
}
\tag{3.2}
\]

In the physical coordinates

\[
k=\sqrt m\,e^{z/2},\qquad E=\sqrt m\,e^{-z/2}.
\tag{3.3}
\]

At `z=log m`, equation (3.3) gives

\[
\boxed{E=1,\qquad k=m.}
\tag{3.4}
\]

But the hard H4 Type-II cell has a compact smooth `E`-localizer supported on

\[
E\asymp E_0,\qquad E_0>Y^{1/2}L^{-B}\to\infty.
\tag{3.5}
\]

Thus, for every sufficiently large target on the hard Type-II cell,

\[
\boxed{F_m(\log m)=0.}
\tag{3.6}
\]

Hence the full integrated `h_tau(1)` face is **exactly zero** on the balanced hard cell. This is not Möbius cancellation and does not spend any sign. It is support geometry of the actual ratio localizer.

### 3.1 The actual punctured middle band is also negligible

Let

\[
\delta=L^{-J},\qquad T=L^D,
\]
with the Route278/G609 fixed-log seminorm ledger. Since the full integral in (3.2) vanishes, the middle-band prime face equals minus its central and far-tail pieces.

For the central piece, using only `Lambda(m)<=L` and

\[
|\widehat F_m(\tau)|\ll L^{C_0},
\]
we have per primitive row

\[
\sum_{n\asymp Y}
\left|\Lambda(c-an)
\int_{|\tau|\le\delta}\widehat F_{c-an}(\tau)(c-an)^{i\tau}d\tau\right|
\ll YL^{C_0+1-J}.
\tag{3.7}
\]

For any fixed Fourier integration-by-parts order `R>=2`,

\[
|\widehat F_m(\tau)|\ll_R L^{C_R}(1+|\tau|)^{-R}
\]
so

\[
\text{tail}_{h=1}\ll
YL^{C_R+1-D(R-1)}.
\tag{3.8}
\]

Restoring the physical outer one-count family costs only the already-certified fixed logarithmic budget. Thus after choosing `J,D` with spare logs,

\[
\boxed{
S_{h_\tau(1),\,L^{-J}\le|\tau|\le L^D}
=O_A(XY L^{-A})
}
\tag{3.9}
\]
for every requested `A`.

This is stronger than the pointwise G612 warning: the reflected prime--Möbius face is a real obstruction for a pointwise all-weight theorem, but **it is not an obligation of the actual integrated balanced Type-II cell**.

The caveat is essential: if one discards the actual `F_m` or works in an `E`-boundary cell that allows `E=1`, the face returns. G629 only deletes it on the hard balanced Type-II packet.

**Classification:** new `proved_lemma` / arbitrary-log component deletion.

---

## 4. What full tau-Plancherel actually does

Now keep a hard target-gcd state `(d,e)` satisfying (1.8), and fix `k_2`. On the descended equation

\[
k_2E_1+an_2=c_2,
\]
all solutions on one cell are

\[
E_1(t)=E_*+at,\qquad n_2(t)=n_*-k_2t,
\tag{4.1}
\]
with fiber length

\[
H\asymp \frac{Y}{dK}
=\frac{Y'}{K'},
\qquad K'=K/e,\quad Y'=Y/(de).
\tag{4.2}
\]

On the hard sector `de=Y^{o(1)}` and the original Type-II lower bound for `E_0`, this `H` is macroscopic (`Y^{1/2-o(1)}` on the root-scale core), so every fixed power of `L` is `o(H)`.

Ignoring only fixed unit phases and fixed-polylog smooth factors, the ratio-Fourier fiber has the form

\[
A_{k_2}(\tau)
=\sum_{t\in I_{k_2}}
\alpha_t\,\widehat F_{m_t}(\tau)e^{i\tau z_t},
\tag{4.3}
\]
where

\[
\alpha_t=\mu(E_1(t))\mu(n_2(t))\times(\text{smooth/log weight}),
\qquad
z_t=\log\frac{k_2}{E_1(t)}.
\tag{4.4}
\]

### 4.1 Exact full-line Plancherel identity

With normalization (2.1), define

\[
G_{k_2}(x)
:=\sum_t \alpha_t F_{m_t}(x+z_t).
\tag{4.5}
\]

Then `A_{k_2}` is the Fourier transform of `G_{k_2}`, and Parseval gives exactly

\[
\boxed{
\int_{\mathbb R}|A_{k_2}(\tau)|^2d\tau
=\frac1{2\pi}\int_{\mathbb R}|G_{k_2}(x)|^2dx.
}
\tag{4.6}
\]

Equivalently, the Gram kernel is

\[
\boxed{
\int_{\mathbb R}\widehat F_{m_t}(\tau)
\overline{\widehat F_{m_s}(\tau)}e^{i\tau(z_t-z_s)}d\tau
=\frac1{2\pi}\int F_{m_t}(x)
\overline{F_{m_s}(x-(z_t-z_s))}\,dx.
}
\tag{4.7}
\]

Thus full-line tau-Plancherel does **not** manufacture a mysterious arithmetic orthogonality. It becomes overlap of translated physical ratio localizers. Since the ratio cell has `O(1)` support width and all `z_t` lie in one such cell, a generic positive norm cannot obtain a logarithmic saving from support separation alone.

### 4.2 The puncture is negligible at the trivial mean-square scale

Using only `|alpha_t|<=L^C` and the G609 Fourier seminorms,

\[
\int_{|\tau|\le L^{-J}}|A_{k_2}(\tau)|^2d\tau
\ll H^2L^{C-J},
\tag{4.8}
\]

and, after choosing a fixed large Fourier decay order,

\[
\int_{|\tau|>L^D}|A_{k_2}(\tau)|^2d\tau
\ll H^2L^{-A}
\tag{4.9}
\]
with `J,D` enlarged according to the requested `A` and fixed log budget. Hence

\[
\boxed{
\int_{L^{-J}\le|\tau|\le L^D}|A_{k_2}(\tau)|^2d\tau
=\int_{\mathbb R}|A_{k_2}(\tau)|^2d\tau
+O_A(H^2L^{-A}).
}
\tag{4.10}
\]

So at the `H^2` trivial second-moment scale, puncturing does not itself create a saving. Any useful Plancherel gain must come from the Möbius signs inside (4.5)/(4.7).

**Classification:** `proved_lemma` for the ratio-Fourier coordinate; no H4 estimate follows.

---

## 5. Ratio-frequency spacing and the continuous-large-sieve criticality

For two points `t,t+r` on the same dyadic fiber,

\[
\begin{aligned}
|z_{t+r}-z_t|
&=\left|\log\frac{E_1(t+r)}{E_1(t)}\right|\\
&=\left|\log\left(1+\frac{ar}{E_1(t)}\right)\right|.
\end{aligned}
\tag{5.1}
\]

On `E_1(t)\asymp E'=E_0/d` and `H\asymp E'/a`, this gives the uniform dyadic relation

\[
\boxed{|z_{t+r}-z_t|\asymp |r|/H.}
\tag{5.2}
\]

`CHECKER.py` verifies the scale numerically on synthetic dyadic fibers.

Now consider the idealized continuous Fourier mean value for arbitrary coefficients `b_t` and `T_\tau\le L^D`:

\[
\int_{-T_\tau}^{T_\tau}
\left|\sum_{t\le H}b_t e^{i\tau z_t}\right|^2d\tau.
\tag{5.3}
\]

Expanding (5.3) gives the diagonal `2T_tau sum|b_t|^2`; for the off-diagonal use

\[
\left|\int_{-T_\tau}^{T_\tau}e^{i\tau(z_t-z_s)}d\tau\right|
\le \frac{2}{|z_t-z_s|}.
\]

By (5.2), for each fixed `t`,

\[
\sum_{s\ne t}\frac1{|z_t-z_s|}
\ll H\sum_{1\le r\le H}\frac1r
\ll H\log(2H).
\]

Using `2|b_tb_s|<=|b_t|^2+|b_s|^2`, one obtains the elementary large-sieve-type bound

\[
\boxed{
\int_{-T_\tau}^{T_\tau}
\left|\sum_t b_te^{i\tau z_t}\right|^2d\tau
\ll (T_\tau+H\log(2H))\sum_t|b_t|^2.
}
\tag{5.4}
\]

A sharp continuous large sieve removes the harmless `log H`, but cannot remove the `H` because the frequency spacing is `asymp 1/H`. Since the hard H4 fiber has `H>>L^D`, (5.4) is at the critical scale

\[
\sim H\sum_t|b_t|^2.
\]

For `H` coefficients of unit size this is `H^2` (up to logs), exactly the unsaved square scale. The actual `m`-dependent kernels only add the certified fixed-polylog mixed-seminorm budget; they do not increase the ratio-frequency spacing.

Thus the standard mixed/continuous large sieve does **not** supply the desired arbitrary-log saving. This is a method no-go, not a lower bound on the true signed Möbius sum.

**Classification:** `proved scale no-go` for the generic large-sieve mechanism.

---

## 6. Stationary phase / first derivative does not touch the arithmetic signs

Along one fiber,

\[
\phi_\tau(t)=\tau\log\frac{k_2}{E_*+at}
\]
obeys

\[
\phi_\tau'(t)=-\frac{\tau a}{E_*+at}\asymp -\frac{\tau}{H},
\qquad
\phi_\tau''(t)\asymp \frac{\tau}{H^2}.
\tag{6.1}
\]

There is no stationary point. For a genuinely smooth coefficient sequence one could try a first-derivative estimate. But the coefficient here contains

\[
\mu(E_*+at)\mu(n_*-k_2t).
\]

Partial summation would require nontrivial partial-sum information on precisely this two-Möbius affine correlation, which is the unresolved arithmetic problem.

Moreover the punctured interval includes a fixed `O(1)` frequency subband for all sufficiently large `N`. On `|tau|=O(1)`, the total phase variation across an `H`-length cell is only `O(1)`, so the phase geometry alone gives no logarithmic gain even for a smooth amplitude.

Therefore stationary phase is not an independent H4 cancellation mechanism here. It may be useful only after a new bound for partial sums of the Möbius pair is supplied.

**Classification:** `proved geometric/method no-go`; no lower bound on the signed sum is claimed.

---

## 7. Tau-Plancherel exposes the exact successor: a four-Möbius signed affine mean square

Expanding the `tau` mean square before any sign-destroying Cauchy gives

\[
\begin{aligned}
\int_I|A_{k_2}(\tau)|^2d\tau
=\sum_r\sum_t
&\mu(E_t)\mu(E_{t+r})\\
&\times\mu(n_t)\mu(n_t-k_2r)
\,\mathcal K_{k_2,t,r},
\end{aligned}
\tag{7.1}
\]
where

\[
E_t=E_*+at,\qquad n_t=n_*-k_2t,
\]

and `K` is the exact smooth Fourier/localizer overlap kernel with all gcd/squarefree/one-count selectors retained.

The `r=0` diagonal is only

\[
\ll K'H\,L^{O(1)}
\asymp \frac{Y}{de}L^{O(1)}.
\tag{7.2}
\]

This is far below the second-moment threshold needed after Cauchy over `k_2`. Indeed the sufficient rowwise target is, with fixed spare logs,

\[
\boxed{
\sum_{k_2\asymp K/e}
\int_I |A_{k_2}(\tau)|^2d\tau
\ll_A
\frac{Y^2}{d^2eK}L^{-2A-C}.
}
\tag{7.3}
\]

The ratio of the right side's natural scale to the diagonal (7.2) is exactly

\[
H\asymp Y/(dK),
\]
which is macroscopic. So the diagonal is not the obstruction.

The obstruction is the off-diagonal four-Möbius family

\[
\boxed{
\mu(E_*+at)\mu(E_*+a(t+r))
\mu(n_*-k_2t)\mu(n_*-k_2(t+r)).
}
\tag{7.4}
\]

This is the precise arithmetic content that tau-Plancherel reveals. It is a linked two-slope, fixed-target, growing-coefficient four-point Chowla/Elliott-type correlation, averaged over the physical `k_2,r,t` incidence rather than over a free rectangular shift box.

Route096/G169 already demonstrates in a closely analogous high-high setting that standard averaged Chowla technology gives only logarithmic relative savings from the full correlation volume, while diagonal-order control requires essentially one whole lattice-length factor. G629 therefore does not promote any current averaged-Chowla theorem as a positive input to (7.3).

The cached Tao--Teräväinen quantitative orthogonality source provides Vaughan-type decompositions/nilsequence orthogonality, but it does not turn the second Möbius affine form into a fixed-complexity nilsequence coefficient. A positive Cauchy step would erase the very sign needed in (7.4).

**Classification:** exact structural reduction + open theorem target.

---

## 8. Net effect on the G612/Route284 theorem interface

G629 changes one important warning and leaves the central Type-II wall intact.

### Promotable new point

The G612 statement

> `h_tau(1)=1`, so any successful theorem must control the reflected prime--Möbius face unless cancellation is kept jointly across h-faces

is correct **pointwise in tau** but too strong for the actual integrated balanced cell. The actual ratio-Fourier kernel gives an exact stronger fact:

\[
\boxed{
\text{on the hard }E\asymp E_0\gg1\text{ cell, the integrated }h_\tau(1)\text{ face is }O_A(XYL^{-A}).
}
\tag{8.1}
\]

In fact its full-line integral is exactly zero; (8.1) follows for the punctured band by bounding the removed central/tail pieces.

Therefore a successor theorem for the **integrated** hard H4 packet does **not** need to imply a standalone fixed-target reflected prime--Möbius theorem.

### What remains open

The remaining two-Möbius Type-II packet does not disappear. Tau-Plancherel repackages it into (7.4). The standard ratio phase, stationary-phase argument, and continuous/mixed large sieve all fail to produce a log saving without using the Möbius signs. The weakest natural successor is a signed affine mean square such as (7.3), with the actual Fourier overlap kernel and all physical selectors retained.

No arbitrary-log estimate for (7.3) is proved here.

---

## 9. Finite diagnostic ledger

`outputs/G629/CHECKER.py` is stdlib-only and reports:

```text
PASS integrated Lambda_tau*h_tau reindex cases=219 maxerr=2.665e-15
PASS balanced h_tau(1) localization exclusions=1996
PASS target-gcd descent tuples=283550
PASS affine ratio spacing checks=635 scaled_range=[0.798,1.000]
```

These checks are diagnostic only; the general identities are proved above.

---

## 10. Classification ledger

| Claim | G629 status |
|---|---|
| Route278 punctured central/tail reduction | inherited **hostile-certified** |
| two-stage `d,e` target-gcd algebra | **proved independently in G629** |
| Murty--Vatwani root-minus-log re-entry gate | **literature**, primary source re-read |
| hard sector `de=Y^o(1)`, low `d/e` | accepted after independent algebra/source recheck |
| integrated `Lambda_tau*h_tau` projection (2.4) | **new proved_lemma** |
| pointwise `h_tau(1)=1` exists | **proved exact**, inherited/rechecked |
| full integrated `h_tau(1)` hard-cell contribution | **exactly zero** |
| punctured-middle `h_tau(1)` contribution | **new arbitrary-log component deletion** |
| tau-Plancherel creates free orthogonality | **refuted as a generic mechanism** |
| continuous/mixed large sieve on ratio frequencies | **critical / no log saving** |
| stationary phase alone closes fiber | **no** |
| signed four-Möbius affine mean square (7.3) | **open** |
| whole H4 | **open** |
| binary Goldbach | **OPEN** |

---

## 11. Bottom line

G629 does **not** close H4. It does, however, remove a genuine theorem burden that survives in the pointwise formulation: once the actual ratio-Fourier integral and the balanced `E`-localizer are retained, the `h_tau(1)=1` reflected prime--Möbius face is projected to the forbidden factorization `E=1` and disappears (arbitrary-log on the punctured middle band).

The same integrated viewpoint then shows why the obvious next analytic moves do not finish the problem. Tau-Plancherel is essentially physical ratio-localizer overlap; ratio frequencies along an affine fiber have spacing `1/H`, so the continuous large sieve is exactly critical; stationary phase cannot exploit unsmoothed Möbius coefficients. The honest remaining object is the linked four-Möbius off-diagonal mean square (7.4)/(7.3).

Goldbach remains OPEN.
