# G709 RESULT — H4 exceptional main after explicit global exceptional-label synchronization

Date: 2026-08-31
Durable child: `goldbach-g709-260831`
Logical session: `s_dc9283be30e970228195557c`

## Verdict

**POSITIVE SYNCHRONIZATION + EXACT MATCHED-POLE MASK DELETION + SHARP LONG/SHORT EXCEPTIONAL FRONTIER. H4 and Goldbach remain OPEN.**

G709 source-audits and strengthens the candidate G692/Route349 synchronization, then rebuilds the H4 exceptional pole ledger using one explicit global label.

The key new point is that a physical mask term has **two character labels**, not one:

- `xi`: the primitive real character on the ratio-projector side before a nonprincipal gcd-mask character is selected;
- `eta`: the character on the moving outer variables after that mask selection.

After the exact target-sharing split `u=hv`, a real quadratic dangerous-mask character changes **both** moving labels `v` and `n` from `xi` to `eta=xi psi_d`. Once this is synchronized with one Landau--Page label `chi_N^*`, the pole bookkeeping becomes rigid:

| projector | moving `n,v` | short-`v` pole ledger | completed long-`V` pole ledger |
|---|---|---:|---:|
| `xi=chi_N^*` | `eta=chi_N^*` | 2 | 3 |
| `xi=chi_N^*` | `eta!=chi_N^*` | 1 | 1 |
| `xi!=chi_N^*` | `eta=chi_N^*` | 1 | 2 |
| neither | neither | 0 | 0 |

Therefore a genuinely nonprincipal mask twist can **never** belong to the matched projector+`n` double pole, nor to its long-`V` triple-pole continuation. This is an exact deletion from the strongest exceptional-main ledger and closes the specific auxiliary-conductor ambiguity left by G639/G660 for that matched channel.

It does **not** delete all auxiliary exceptional terms. An auxiliary mask can itself produce the unique moving label `chi_N^*`; such a term has no matching projector pole but may still have one exceptional outer direction on a finite short-`v` block and two outer directions (`n` and `v`) on a completed long block. Its exact mask coefficient contains `1/phi(d)`, which need not be an arbitrary-log saving.

On the genuine matched channel, the repaired coherent branch remains exactly

\[
\boxed{
q_*/(q_*,2)\mid c_h
\iff
r_h^*:=\frac{q_*}{(q_*,c_h)}\in\{1,2\},
}
\]
where `q_*` is the conductor of `chi_N^*`. The physical target-sharing signs reduce to `mu(v)mu(t_h)`; there is no surviving `mu(h)` sign. Long `V` still has the bare third exceptional `1/L(s,chi_N^*)` direction, but no audited theorem performs the needed localized third contour shift with the full H4 kernel. Short `v` remains a finite entire Dirichlet polynomial and has no third pole; its synchronized exact finite main is the one-dimensional `z=un` object displayed below.

Thus G709 repairs the character bookkeeping and deletes a real class of false matched poles, but the matched long main, matched short finite main, and unmatched auxiliary exceptional functionals remain theorem walls.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]

---

## 1. Source-legal global exceptional label

Use Guo's legal fixed specialization `eta=1/2`:

\[
\beta=5,\qquad \rho=\frac52,\qquad
\gamma=\frac{15}{4},\qquad a=\frac1{2000},
\]
so
\[
\boxed{
\kappa:=\gamma-200a=\frac{73}{20},
\qquad
\kappa-\rho=\frac{23}{20}>0.
}
\tag{709.1}
\]

Set, only to synchronize the source character family,

\[
\boxed{R_N=(\log N)^{1/5},\qquad x=N.}
\tag{709.2}
\]
Then `log x=R_N^5` exactly, and Guo's own KMT-family primitive conductors lie below

\[
\boxed{Q_N=e^{R_N^{5/2}}R_N^2.}
\tag{709.3}
\]

The hostile-certified physical H4 cutoff satisfies

\[
q_{\rm orig}\le Q_\partial,
\qquad
\log Q_\partial=O_A((\log\log N)^4),
\tag{709.4}
\]
and G676 gives the exact mask-conductor bound

\[
D_+\le g\le Bu\le q_{\rm orig}\le Q_\partial.
\tag{709.5}
\]

For one exact H4 mask expansion from a source-facing primitive character `xi`, every real quadratic descendant therefore has conductor at most

\[
\boxed{T_N:=Q_NQ_\partial.}
\tag{709.6}
\]

Now

\[
R_N^{-\kappa}\log T_N
\ll
R_N^{\rho-\kappa}
+R_N^{-\kappa}\log R_N
+R_N^{-\kappa}(\log\log N)^4
\longrightarrow0.
\tag{709.7}
\]
In particular the main exponent in `log N` is

\[
\frac{\rho-\kappa}{\beta}=-\frac{23}{100}.
\tag{709.8}
\]

Ford--Maynard--Tao's Landau--Page lemma then places Guo's bad-zero strip inside one uniqueness window for **all primitive characters occurring in this one-mask H4 family**. The KMT primary Landau--Page formulation directly states that the exceptional zero, if present, is real and simple.

Define

\[
\boxed{
\chi_N^*=\text{the unique primitive real near-one exceptional character in this synchronized family},
}
\tag{709.9}
\]
if it exists. Write

\[
q_*:=\operatorname{cond}(\chi_N^*),
\qquad L(\beta_*,\chi_N^*)=0.
\tag{709.10}
\]
If no such label exists, all exceptional-main sectors discussed below are absent.

**Classification:** `proved_lemma`, using Guo/KMT/Ford--Maynard--Tao primary sources plus the hostile-certified physical cutoff.

### Guo is not applied to the physical target

The H4 normalization has

\[
C=N/(gFH),
\]
and `gFH<=FHB u=q_orig<=Q_partial`, hence

\[
\boxed{
C\ge N/Q_\partial
=N\exp(-O_A((\log\log N)^4)).
}
\tag{709.11}
\]

At the bookkeeping scale (709.2), Guo's shift cap is only

\[
H_R=e^{R_N^{5/2}}
=\exp((\log N)^{1/2}).
\tag{709.12}
\]
Thus

\[
C\gg H_R.
\]
G709 uses Guo only to synchronize the internal character/zero family. It never applies Guo's growing-shift theorem to the macroscopic physical `C`.

---

## 2. Exact two-label mask algebra

On nonzero squarefree primitive support split

\[
u=hv,
\qquad h=(u,\operatorname{rad}C),
\qquad(v,C)=1.
\tag{709.13}
\]
Put

\[
\boxed{
 g_h=(Bh,C)=h t_h,
\quad t_h=(B,C/h),
\quad (h,t_h)=1,
\quad a_h=B/t_h,
\quad c_h=C/(h t_h).
}
\tag{709.14}
\]
The physical outer Möbius signs satisfy the exact identity

\[
\boxed{
\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).
}
\tag{709.15}
\]
So `mu(h)` is already spent algebraically.

Let `xi` be a primitive real quadratic base character on a coherent row. The repaired affine eigenrelation is

\[
\boxed{
\xi(c_h-a_hvn)
=\sigma_\xi(r_h)\xi(-a_h)\xi(v)\xi(n),
\qquad
r_h=\frac{q_\xi}{(q_\xi,c_h)}\in\{1,2\},
}
\tag{709.16}
\]
with `sigma(1)=1`, `sigma(2)=-1` on the even-conductor half-aligned collar.

Now take an odd dangerous mask prime

\[
p\mid g_h,\qquad p\nmid a_hvc_hq_\xi.
\]
The exact excluded-residue identity is

\[
1_{p\nmid(c_h-a_hvn)}
=1-rac1{p-1}
\sum_{\psi\bmod p}
\overline\psi(c_h(a_hv)^{-1})\psi(n).
\tag{709.17}
\]
For the nonprincipal real quadratic `psi_p`, quadraticity gives

\[
\overline\psi_p(c_h(a_hv)^{-1})\psi_p(n)
=\psi_p(c_ha_h)\psi_p(v)\psi_p(n).
\tag{709.18}
\]
Therefore the mask changes **both** moving labels:

\[
\boxed{
\xi(v)\xi(n)
\longmapsto
(\xi\psi_p)(v)(\xi\psi_p)(n),
}
\tag{709.19}
\]
with fixed coefficient

\[
-\frac{\psi_p(c_ha_h)}{p-1}.
\]

For a squarefree product `d` of dangerous odd primes, the real descendant is

\[
\boxed{
\eta_d=\xi\psi_d,
\qquad
\operatorname{cond}(\eta_d)=q_\xi d,
}
\tag{709.20}
\]
and its nonprincipal mask-selection coefficient is

\[
\boxed{
\lambda_{\xi,d}(h)
=\frac{\mu(d)}{\varphi(d)}\psi_d(c_ha_h),
}
\tag{709.21}
\]
up to the label-preserving principal factors at the unselected mask primes.

Because `d` is coprime to the base conductor, a descendant can be real only when the base and every selected local component are real. Thus the quadratic descendants above exhaust the Landau--Page-relevant auxiliary mask terms.

**Classification:** `proved exact algebra`.

---

## 3. Synchronized pole table and the new exact deletion

For one exact physical mask term keep the ordered pair

\[
(\xi,\eta),
\qquad \eta=\operatorname{prim}(\xi\psi_d).
\]
The three global Dirichlet-series directions are:

\[
\boxed{
\text{projector: }
-\frac{L'(s-i\tau,\xi)}{L(s+i\tau,\xi)},
}
\tag{709.22}
\]

\[
\boxed{
\text{moving }n:\quad \frac1{L(s,\eta)},
}
\tag{709.23}
\]

and, for the completed target-coprime long-`v` coefficient,

\[
\boxed{
\sum_{(v,C)=1}\frac{\mu(v)\eta(v)}{v^s}
=\frac1{L(s,\eta)}
\prod_{p\mid C}(1-\eta(p)p^{-s})^{-1}.
}
\tag{709.24}
\]

By (709.9), only `chi_N^*` can have a zero in the synchronized near-one window. Hence the exact pole-order ledger is:

\[
\boxed{
\begin{array}{c|c|c|c}
\xi & \eta & \text{finite short-}v & \text{completed long-}V\\ \hline
\chi_* & \chi_* & 2 & 3\\
\chi_* & \ne\chi_* & 1 & 1\\
\ne\chi_* & \chi_* & 1 & 2\\
\ne\chi_* & \ne\chi_* & 0 & 0
\end{array}}
\tag{709.25}
\]

Here “pole order” means the global Dirichlet-series pole ledger / mandatory residues **if** the corresponding localized contour shifts are source-legally available. It is not a claim that present literature already gives the full physical H4 asymptotic.

### Proposition G709.A — exact matched-pole mask deletion

A genuinely nonprincipal mask twist has `d>1`, so by (709.20)

\[
\eta\ne\xi.
\]
Therefore it cannot satisfy simultaneously

\[
\xi=\eta=\chi_N^*.
\]
Consequently

\[
\boxed{
\text{all nonprincipal auxiliary mask twists are absent from the matched projector+n double-pole main and from its matched long-V triple-pole continuation.}
}
\tag{709.26}
\]

This is the main positive structural deletion of G709.

It is deliberately narrower than “all auxiliary terms are negligible.” If `eta=chi_*` but `xi!=chi_*`, the auxiliary term is **outer-exceptional**: it has one exceptional direction on short `v` and two outer exceptional directions on a completed long block. The factor `1/phi(d)` in (709.21) may be only a constant, so synchronization alone does not give arbitrary-log deletion.

If `xi=chi_*` but `eta!=chi_*`, the term is **projector-exceptional only**.

**Classification:** `proved exact pole bookkeeping` + `new component deletion`; quantitative control of unmatched rows remains open.

---

## 4. Rebuilt coherent r=1/2 matched main

Write

\[
q_*=2^\nu q_{*,\rm odd},
\qquad \nu\in\{0,2,3\}.
\]
On a matched physical term `xi=eta=chi_*`, G610's repaired local computation gives the sharp coherent condition

\[
\boxed{
\frac{q_*}{(q_*,2)}\mid c_h
\iff
r_h^*:=\frac{q_*}{(q_*,c_h)}\in\{1,2\}.
}
\tag{709.27}
\]
Then

\[
\boxed{
\chi_*(c_h-a_hvn)
=\sigma(r_h^*)\chi_*(-B/t_h)\chi_*(v)\chi_*(n).
}
\tag{709.28}
\]
Combining (709.15) and (709.28), the moving physical coefficient is exactly

\[
\boxed{
\sigma(r_h^*)\mu(t_h)(h t_h)^{-i\tau}
\chi_*(-B/t_h)
\,\mu(v)\chi_*(v)
\,\mu(n)\chi_*(n).
}
\tag{709.29}
\]

The projector pole is

\[
\boxed{
\rho_{\rm proj}^*(\tau)
=-\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)},
}
\tag{709.30}
\]
and the outer `n` pole has residue

\[
\boxed{1/L'(\beta_*,\chi_*).}
\tag{709.31}
\]

The label-preserving principal part of the exact gcd mask contributes a finite local multiplier `Gamma_{h,*}`. At every odd `p|g_h`, `p\nmid q_*`,

\[
\gamma_p(s)=
\begin{cases}
1,&p\mid a_h,\\[1mm]
(1-\chi_*(p)p^{-s})^{-1},&p\mid c_h,\\[1mm]
1-\dfrac1{(p-1)(1-\chi_*(p)p^{-s})},&p\nmid a_hc_h.
\end{cases}
\tag{709.32}
\]
The prime `2` is retained as its exact finite parity factor and creates no new nonprincipal conductor. Denote the complete label-preserving product by

\[
\Gamma_{h,*}(s).
\]

If the projector and `n` contours are shifted through the synchronized pole, the mandatory matched double-residue functional for fixed `(h,v,tau)` is

\[
\boxed{
\begin{aligned}
\mathfrak D_{h,v,\lambda}^*(\tau)
={}&-\frac{q_*}{\varphi(q_*)}
\sigma(r_h^*)\mu(t_h)(h t_h)^{-i\tau}
\chi_*(-B/t_h)\mu(v)\chi_*(v)\\
&\times
\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)^2}
\Gamma_{h,*}(\beta_*)\\
&\times
\int_{I_{h,v}}
 x^{\beta_*-1}(c_h-a_hvx)^{\beta_*-i\tau-1}
\mathscr W_{\lambda,\tau}(hv,x;h t_h)\,dx.
\end{aligned}}
\tag{709.33}
\]

`I_{h,v}` is the literal positive/physical support interval; all dyadic, factor, ratio, endpoint and one-count localizers remain inside `mathscr W`.

Equation (709.33) is an exact mandatory residue formula **conditional on performing the two contour shifts**. G709 does not assert that current literature supplies the full localized remainder theorem.

---

## 5. Long-V main: synchronized third pole still open

After the matched `n` residue, the remaining moving coefficient is exactly

\[
\mu(v)\chi_*(v).
\]
The completed target-coprime series (709.24) has a pole at `beta_*`, and the finite target Euler factor is nonzero there. Thus the bare arithmetic matched branch still contains a genuine third exceptional direction.

A source-legal long-`V` contour theorem would produce a triple-residue template of the form

\[
\boxed{
\begin{aligned}
\mathfrak T_{\lambda}^*
\sim{}&-\frac{q_*}{\varphi(q_*)}
\int
\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)^3}\\
&\times\sum_{h:r_h^*\in\{1,2\}}
\sigma(r_h^*)\mu(t_h)(h t_h)^{-i\tau}
\chi_*(-B/t_h)\Gamma_{h,*}(\beta_*)\\
&\times\iint
v^{\beta_*-1}x^{\beta_*-1}
(c_h-a_hvx)^{\beta_*-i\tau-1}
\mathscr W_{\lambda,\tau}(hv,x;h t_h)\,dx\,dv
\frac{d\tau}{2\pi}.
\end{aligned}}
\tag{709.34}
\]

This is a **residue template/new theorem target**, not a proved asymptotic. G639's hostile guardrail remains decisive: the global identity `E(s)/L(s,chi_*)` cannot be assigned to one physical long block without a theorem controlling the moving `h,v,tau` localizer and endpoints.

No primary theorem audited in G709 supplies (709.34) with arbitrary-log remainder.

**Classification:** exact bare pole + open localized extraction theorem.

---

## 6. Short-v main: finite, synchronized, no third pole

For one physical short block,

\[
D_{h,\lambda,\tau}^{\rm sh}(s)
=\sum_{v\in\mathcal V_{h,\lambda}^{\rm sh}}
\mu(v)\chi_*(v)W_{h,\lambda,\tau}(v)v^{-s}
\]
is a finite Dirichlet polynomial and hence entire. Therefore the matched short branch has **no third `v` pole**.

The exact G693 product compression survives synchronization. Put

\[
\boxed{z=hvn=un,\qquad R(z)=C-Bz.}
\tag{709.35}
\]
Then

\[
M_h=\frac{R(z)}{h t_h}
\]
and

\[
\boxed{
(h t_h)^{-i\tau}M_h^{\beta_*-i\tau-1}
=(h t_h)^{1-\beta_*}R(z)^{\beta_*-i\tau-1}.
}
\tag{709.36}
\]
So the apparent `g_h^{-i tau}` phase is not an independent cancellation resource.

For the matched label-preserving mask block define

\[
\boxed{
\begin{aligned}
\mathcal C_{\lambda,\tau}^{\rm sh,*}(z)
:=\sum_{\substack{h\mid z\\r_h^*\in\{1,2\}}}
&\sigma(r_h^*)\mu(t_h)(h t_h)^{1-\beta_*}
\chi_*(-B/t_h)\chi_*(z/h)\varepsilon(z/h)\\
&\times 1_{(R(z)/(h t_h),h t_h)=1}
\mathcal A_{h,\lambda,\tau}^{\rm sh,0}(z/h),
\end{aligned}}
\tag{709.37}
\]
where `A^{sh,0}` retains the label-preserving principal-mask block and every original split-dependent localizer, squarefree condition, ratio selector, endpoint and one-count factor.

After a legal first projector residue, the synchronized matched short main is

\[
\boxed{
\mathcal S_{\rm sh,match}^{(1)}
=\frac{q_*}{\varphi(q_*)}
\int \rho_{\rm proj}^*(\tau)
\sum_{z:R(z)>0}
R(z)^{\beta_*-i\tau-1}
\mathcal C_{\lambda,\tau}^{\rm sh,*}(z)
\frac{d\tau}{2\pi}.
}
\tag{709.38}
\]

If a future theorem also extracts the long-`n` pole, the remaining `v` family is still finite; no third continuous residue may be inserted.

The finite divisor-switch signs remain aligned, and the natural shared-prime `h/t_h` complement move remains sign-preserving. G709 finds no new macroscopic arbitrary-log deletion of (709.38).

**Classification:** exact finite-main/theorem-interface formula; arbitrary-log estimate open.

---

## 7. Auxiliary exceptional terms that must still be retained

Synchronization prevents auxiliary twists from entering the **matched** double/triple pole, but it does not make every auxiliary branch nonexceptional.

Let

\[
Q_{\xi,\tau}(M):=\xi(M)\mathcal P_1^{(\tau)}(M).
\]
For a real quadratic mask descendant `eta_d=xi psi_d`, an exact theorem-facing auxiliary term has the form

\[
\boxed{
\mathcal A_{\xi,d}
=\int\sum_h B_{\xi,d,h,\tau}
\sum_{v,n}
\mu(v)\eta_d(v)\mu(n)\eta_d(n)
Q_{\xi,\tau}(c_h-a_hvn)
W_{\xi,d,h,\tau}(v,n)
\frac{d\tau}{2\pi},
}
\tag{709.39}
\]
with

\[
B_{\xi,d,h,\tau}
\supset
\mu(t_h)(h t_h)^{-i\tau}
\sigma_\xi(r_h)\xi(-B/t_h)
\frac{\mu(d)}{\varphi(d)}\psi_d(c_hB/t_h),
\tag{709.40}
\]
and all literal physical supports in `W`.

There are two exceptional unmatched cases:

1. **Projector-only:** `xi=chi_*`, `eta_d!=chi_*`. The projector has the near-one pole; the moving `n,v` labels do not.
2. **Outer-only:** `xi!=chi_*`, `eta_d=chi_*`. On short `v` this has one exceptional outer direction (`n`); on a completed long block both moving variables `n,v` point in the exceptional `mu chi_*` direction.

The attenuation `1/phi(d)` in (709.40) can be `1/2`, `1/4`, etc.; it is not a uniform arbitrary-log saving. These terms therefore cannot be silently moved into a centered nonexceptional error.

**Classification:** exact character/pole decomposition; quantitative control open.

---

## 8. Cancellation audit after synchronization

The global label fixes bookkeeping but does not reveal a universal cancellation.

- `mu(h)` is unavailable: it cancels exactly against the `h`-part of `mu(g_h)` in (709.15).
- The natural repaired `r=1/r=2` toggle has bare local factor
  \[
  1-2^{-s-i\tau},
  \]
  which is nonzero at `s=beta_*`.
- At fixed `z=un`, the explicit `g_h^{-i tau}` phase disappears by (709.36), so it cannot be spent as independent oscillation.
- For fixed product `w=vn`, squarefree divisor splits have the same `mu(v)mu(n)` sign.
- Natural `h/t_h` shared-prime toggles preserve the arithmetic sign rather than reverse it.
- Auxiliary `1/phi(d)` attenuation is not generically strong enough.

Thus the new progress is a **pole-structure deletion**, not a whole exceptional-component estimate.

---

## 9. Exact successor theorem frontier

After G709, a source-safe H4 exceptional theorem must control three disjoint pieces.

### A. Matched long-V theorem

For the `xi=eta=chi_*`, `r_h^* in {1,2}` channel, prove a localized third-pole extraction with arbitrary-log remainder for the literal H4 kernel, or prove cancellation of the explicit triple-residue functional (709.34).

### B. Matched finite short-v theorem

Prove arbitrary-log control of the exact synchronized finite main (709.38), or of its post-`n`-residue finite-`v` version. No third-pole shortcut is legal.

### C. Unmatched auxiliary exceptional theorem

Control separately the projector-only and outer-only functionals (709.39). Landau--Page synchronization lowers their possible pole order but does not estimate them.

A theorem controlling only the nonexceptional centered remainder is still insufficient.

---

## 10. Diagnostic

`outputs/G709/check_g709.py` independently verifies:

- `kappa=73/20`, `(rho-kappa)/beta=-23/100`, and the Guo shift exponent `rho/beta=1/2`;
- 215,760 exact local quadratic-mask identities showing that the real mask twist changes both `v` and `n` labels;
- 34 complete excluded-residue quadratic Fourier coefficients;
- the synchronized long/short pole-count table (709.25).

Final output:

`G709 CHECK PASS`

Finite computation is diagnostic only.

---

## 11. Claim classification

| Claim | G709 status |
|---|---|
| explicit `R_N=(log N)^(1/5)` Guo bookkeeping scale | **proved legal source attachment** |
| `log Q_partial=O_A((loglog N)^4)` | **hostile-certified project input / independently checked ledger** |
| `R_N^{-kappa} log T_N ->0` | **proved** |
| one global primitive real near-one label `chi_N^*` for the one-mask H4 family | **proved via Landau--Page primary source** |
| exceptional zero real/simple | **primary Landau--Page/KMT fact** |
| physical `C` lies in Guo shift range | **NO; explicitly false at the chosen scale** |
| apply Guo growing-shift theorem to physical `C` | **FORBIDDEN / not done** |
| quadratic mask twist changes both moving `v,n` labels | **proved exact** |
| exact descendant coefficient `mu(d) psi_d(c_h a_h)/phi(d)` | **proved exact** |
| nonprincipal mask twist can enter matched double/triple pole | **NO; exact deletion** |
| unmatched auxiliary exceptional terms vanish | **NO** |
| matched coherent condition | **`r_h^* in {1,2}` proved/inherited repaired algebra** |
| physical `mu(h)` survives | **NO** |
| synchronized double-residue functional (709.33) | **mandatory residue formula; full remainder theorem open** |
| long-V third exceptional direction | **bare pole proved; localized extraction open** |
| short-v third pole | **NO; finite entire transform** |
| synchronized `z=un` short finite main | **exact theorem-interface formula** |
| new macroscopic arbitrary-log short deletion | **not proved** |
| auxiliary outer-only long branch | **survives as lower-pole-order theorem target** |
| whole H4 exceptional branch | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 12. Primary/project source ledger

Primary sources read directly:

- Guo v3 Section 8 SHA-256 `f60c71c31635ec954921b32c535076bf0ad96a35fc2ef6a9a4475d18d3df43fa`.
- Guo v3 Section 9 SHA-256 `698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`.
- Guo v3 Section 10 SHA-256 `f3d38a68cd7c558af5a8a55f5ee4fdc615243643b3d0274c0b9c81d9d9eb0d0d`.
- KMT `mainthms.tex` SHA-256 `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.
- KMT `linnik.tex` SHA-256 `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`.
- KMT primary source tar, including directly inspected `multiplicative.tex`, SHA-256 `fd7f866a7a9feb16a2341fbb62b66e1272cae6401a3b8aad963cfecc026cc7b6`.
- Ford--Maynard--Tao Landau--Page text SHA-256 `91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803`.

Key project inputs:

- protocol `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- G709 task `a562dda57ea2943f7641d0743f5f320f5b4a4ff2fc4a9307fd9d4ef6b3fbdf73`;
- Route127 `82f91b3cd33bb7124ffc5dd26d953fa45b71b61fce7af0d5e12d474db5c8ac0f`;
- G676 `98775c672bf80c04a8bde8805c387c5357d3788cde61b69da88b71cc5b7fbb3b`;
- G692 RESULT `6c1f1c7106436a39e5135bb1895f57ceedf81bc9bd6110efc64ab0e52aa2f128`;
- G610 `bc52ebc223a2edcd82aa35c2a2e1fa352235fe2d37342b2ac566cae41a5c7fc8`;
- G630 `375b0dcbbd120101ef8e1087c918167df4053895e7baa12a9070b4478a2ba21b`;
- G639 `2d967f9c1525249f91a332a61623f86a2a1e130af9a3a6d101c5e69f82809012`;
- G660 `d40a14fdc9e50ee7a18eaed5d1a9f85286b8dc67a0194860afc109f49fb0528d`;
- G661 `f82c49e3fe55e15ce3ab6bb332e4997102592e65e63a5f470787ba448822e216`;
- Route332 `50cc957265b65677ba1efeee0d0ed2b5a04063b9fb61006a059ff829f90cac4f`;
- G677 `a344f8271477abfb95e24c90709f5a4f8665db312e4592f2ad017f2057cda871`;
- G693 `7712f08df2e6529fd14aa52474a61fc610868db8fab99393171117d0c36a1b68`.

No external result is used to assert cancellation of the unresolved long/short/auxiliary H4 functionals.

---

## Bottom line

G709 makes the exceptional bookkeeping genuinely global and source-safe without ever averaging or reinterpreting the physical target. The strongest new exact fact is

\[
\boxed{
\text{nonprincipal H4 mask twists cannot contribute to the matched }\chi_N^*\text{ double pole or its long-V triple-pole continuation.}
}
\]

The matched pole survives only in the label-preserving `r_g in {1,2}` channel. Short `v` is an exact finite-main problem; long `V` remains a localized third-pole problem. Auxiliary terms in which only the projector or only the moving outer label equals `chi_N^*` remain separate lower-pole-order theorem targets and cannot yet be discarded.

No whole H4 estimate and no Goldbach proof follows.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
