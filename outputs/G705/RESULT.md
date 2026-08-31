# G705 RESULT ? strict-blind duplicate of the H4 short exceptional z=un finite-main compression

Date: 2026-08-31  
Durable child: `goldbach-g705-260831`  
Logical session: `s_3f5f325949a86a8a7adbb864`

## Verdict

\[
\boxed{\textbf{STRICT-BLIND DUPLICATE PASS FOR ROUTE350 STRUCTURAL CLAIMS; NO SHORT-BRANCH DELETION}}
\]

**G705 independently reproduces the one-dimensional `z=un` compression of the hostile-certified Route332 short exceptional finite main, including the three central no-go mechanisms.** The blind provisional was frozen read-only before `outputs/G693` or Route350 was read. Post-freeze comparison shows exact agreement with G693/Route350 on:

1. fixed-`w=vn` coefficientwise M?bius sign alignment;
2. the exact `z=hw=un` product compression;
3. algebraic disappearance of the apparent `g_h^{-i tau}` phase after restoring the affine exceptional density;
4. sign-preserving, not sign-reversing, natural shared-prime transfers;
5. absence of any new macroscopic arbitrary-log short-branch deletion.

G705 also gives two convenient sharpenings of the same exact structure:

\[
\boxed{\mu(t_h)\lambda(z/h)=\lambda(z)\mu(g_h),}
\tag{705.1}
\]

which compresses all physical M?bius parity on a fixed `z` state to one common Liouville sign times the primitive-gcd sign, and on the natural even-conductor factor-2 transfer the phase-restored geometric density ratio is

\[
\boxed{2^{1-\beta_0},}
\tag{705.2}
\]

with no residual `2^{-i tau}` phase. The same-character factor-2 map still leaves the unit channel, so this ratio is a no-go diagnostic rather than a cancellation identity.

No whole-H4 theorem follows. **Goldbach remains OPEN.**

---

## 1. Strict-blind protocol and frozen provisional

The task required strict blindness relative to G693. Before freezing the provisional, G705 did **not** read:

- `outputs/G693/RESULT.md` or TRACE;
- Route350;
- any synthesis known to be derived from G693.

The blind derivation used only:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G705.md`;
- hostile-certified Route332;
- the already certified `t_h` coordinate/sign compression in G677, as summarized in Route337;
- earlier short-v finite-entire inputs G661/G669;
- cached KMT/Guo primary text only for the inherited possible real exceptional-character facts.

The provisional was then frozen read-only:

`outputs/G705/PROVISIONAL.md`

SHA-256:

`D7293BD200E55BE0A13248AF898DDA5613EECACAC76BB4642F5B823BF535AB9E`.

Only after that freeze were G693 and Route350 opened.

**Blind comparison verdict:** PASS. No core conclusion changed after unblinding.

---

## 2. Certified short exceptional coordinate

On a nonzero coherent primitive H4 row, split the squarefree outer variable

\[
\boxed{u=hv,\qquad h=(u,\operatorname{rad}C),\qquad (v,C)=1.}
\tag{705.3}
\]

Put

\[
\boxed{
 t_h=(B,C/h),\qquad
 g_h=h t_h,\qquad
 (h,t_h)=1,
 \qquad a_h=B/t_h.}
\tag{705.4}
\]

Every nonzero primitive row has squarefree `g_h`. The exact outer M?bius-sign compression is

\[
\boxed{\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).}
\tag{705.5}
\]

Thus there is no surviving independent `mu(h)` sign.

On the repaired coherent exceptional branch let

\[
r_h=\frac{q_0}{(q_0,c_h)}\in\{1,2\},
\qquad c_h=\frac{C}{g_h},
\]
with

\[
\sigma(1)=1,\qquad \sigma(2)=-1.
\]

The same-character factor has the exact form

\[
\sigma(r_h)\chi(-B/t_h)\chi(v),
\]

up to the inherited fixed projector scalar and physical localizers.

Route332 requires the actual short-`v` block to remain finite; there is no third short-`v` pole.

---

## 3. Exact fixed-w divisor coefficient and M?bius alignment

After one source-legal projector exceptional extraction, group the still-physical `v,n` variables by

\[
\boxed{w=vn.}
\tag{705.6}
\]

With every original localizer extended by zero outside its exact physical support, define

\[
\mathcal D^{\rm sh}_{h,\lambda,\tau}(w)
=
\sum_{\substack{v\mid w\\v\in\mathcal V^{\rm sh}_{h,\lambda}}}
\mu(v)\mu(w/v)
\mathscr W_{\lambda,\tau}(hv,w/v;g_h).
\tag{705.7}
\]

Every nonzero summand has both `v` and `n=w/v` squarefree. Hence coefficientwise

\[
\boxed{\mu(v)\mu(n)=\lambda(vn)=\lambda(w).}
\tag{705.8}
\]

This remains true when `v,n` share a prime: the shared prime occurs twice in `w`, so it contributes `(+1)` to the product sign and to `lambda(w)`.

Define the M?bius-stripped, but otherwise fully physical, split coefficient

\[
\mathcal A^{\rm sh}_{h,\lambda,\tau}(w)
=
\sum_{\substack{v\mid w\\v\in\mathcal V^{\rm sh}_{h,\lambda}\\
\mu^2(v)=\mu^2(w/v)=1}}
\mathscr W_{\lambda,\tau}(hv,w/v;g_h).
\tag{705.9}
\]

Then exactly

\[
\boxed{
\mathcal D^{\rm sh}_{h,\lambda,\tau}(w)
=\lambda(w)\mathcal A^{\rm sh}_{h,\lambda,\tau}(w).}
\tag{705.10}
\]

No positivity is asserted for `A`; its physical tensor/Fourier kernel may be complex or signed. The exact conclusion is only that **M?bius parity is identical across all admissible divisor splits of a fixed `w`**. Divisor switching cannot extract cancellation from `mu(v)mu(n)`.

### Equivalence with G693 notation

G693 writes the common sign as

\[
\varepsilon(w)=\mu(m_1(w)),
\]
where exponent-two primes are removed from the cubefree `w`. On every `w` admitting a squarefree `v,n` split,

\[
\boxed{\varepsilon(w)=\lambda(w),}
\tag{705.11}
\]

because exponent-two primes contribute even Liouville parity. Thus the two blind derivations are literally the same sign identity in different notation.

---

## 4. Exact z=un compression

Now put

\[
\boxed{z=h w=hvn=u n.}
\tag{705.12}
\]

Define the fixed-target reflection coordinate

\[
\boxed{R(z)=C-Bz.}
\tag{705.13}
\]

Since `g_h=h t_h`, the affine residual satisfies

\[
\boxed{
M_h(w)
=\frac{C}{h t_h}-\frac{B}{t_h}w
=\frac{R(z)}{g_h}.}
\tag{705.14}
\]

Therefore:

\[
\boxed{M_h(w)>0\iff R(z)>0\iff z<C/B,}
\tag{705.15}
\]

and the primitive gcd mask becomes

\[
\boxed{
1_{(M_h(w),g_h)=1}
=1_{(R(z)/g_h,g_h)=1}.}
\tag{705.16}
\]

The divisibility `g_h|R(z)` is automatic on every admissible row because `g_h|C` and

\[
\frac{Bz}{g_h}
=
\frac{Bhw}{h t_h}
=
\frac{B}{t_h}w\in\mathbb Z.
\]

This is an exact many-to-one compression, not a quotient by multiplicity: all original `(h,v,n)` states remain counted exactly once inside the finite coefficient defined below.

---

## 5. The material tau phase collapses after restoring affine density

The central structural identity is

\[
\begin{aligned}
g_h^{-i\tau}M_h(w)^{\beta_0-i\tau-1}
&=g_h^{-i\tau}
\left(\frac{R(z)}{g_h}\right)^{\beta_0-i\tau-1}\\
&=\boxed{
 g_h^{1-\beta_0}R(z)^{\beta_0-i\tau-1}.}
\end{aligned}
\tag{705.17}
\]

Hence the apparent row-dependent phase

\[
g_h^{-i\tau}
\]

does **not** survive as a source of `h`-orthogonality. Its phase is consumed exactly by the scaling part of the affine exceptional density. At fixed `z`, all target-sharing states carry the same explicit geometric frequency phase

\[
R(z)^{-i\tau}.
\]

This does not make the entire integrand `tau`-independent. The projector residue

\[
\rho_{\rm proj}(\tau)
=-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}
\]

and the exact physical tensor/Mellin localizer remain coupled to `tau`. What is ruled out exactly is a theorem that tries to gain cancellation from `g_h^{-i tau}` alone after the density has been restored.

**Classification:** proved exact algebra.

---

## 6. Smallest exact z finite-main interface

For fixed `z`, sum over physical coherent divisors `h|z` and put `w=z/h`. Define

\[
\begin{aligned}
\mathcal C^{\rm sh}_{\lambda,\tau}(z)
:=\sum_{\substack{h\mid z\\h\in\mathcal H_{\rm coh}}}
&\sigma(r_h)\mu(t_h)\lambda(z/h)
 g_h^{1-\beta_0}
\chi(-B/t_h)\chi(z/h)\\
&\times
1_{(R(z)/g_h,g_h)=1}
\mathcal A^{\rm sh}_{h,\lambda,\tau}(z/h).
\end{aligned}
\tag{705.18}
\]

Every term is zero unless every original short-`v`, squarefree, factor/product/ratio, affine, gcd and one-count condition is satisfied.

Then the first-residue short exceptional main is exactly

\[
\boxed{
\mathfrak S^{(1)}_{\lambda,\rm sh}
=
\frac{q_0}{\varphi(q_0)}
\int_{\mathbb R}
\rho_{\rm proj}(\tau)
\sum_{\substack{z\ge1\\R(z)>0}}
R(z)^{\beta_0-i\tau-1}
\mathcal C^{\rm sh}_{\lambda,\tau}(z)
\frac{d\tau}{2\pi}.}
\tag{705.19}
\]

Equation (705.19) is the narrowest exact one-dimensional theorem interface justified by the current coordinate. All finite decomposition information has been trapped in one divisor coefficient; none has been erased.

### Further exact sign compression

Because `h` is squarefree and `g_h=h t_h` with `(h,t_h)=1`,

\[
\begin{aligned}
\mu(t_h)\lambda(z/h)
&=\mu(t_h)\lambda(z)\lambda(h)\\
&=\lambda(z)\mu(h)\mu(t_h)\\
&=\boxed{\lambda(z)\mu(g_h).}
\end{aligned}
\tag{705.20}
\]

Thus (705.18) can equivalently be written

\[
\boxed{
\begin{aligned}
\mathcal C^{\rm sh}_{\lambda,\tau}(z)
=\lambda(z)
\sum_{h\mid z}^{\rm phys}
&\sigma(r_h)\mu(g_h)g_h^{1-\beta_0}
\chi(-B/t_h)\chi(z/h)\\
&\times1_{(R(z)/g_h,g_h)=1}
\mathcal A^{\rm sh}_{h,\lambda,\tau}(z/h).
\end{aligned}}
\tag{705.21}
\]

This makes the M?bius ledger especially transparent: at fixed `z`, every physical factorization carries the common Liouville sign `lambda(z)`; the only remaining row-dependent M?bius sign is the primitive gcd sign `mu(g_h)`, coupled to the repaired character sign and physical weight.

---

## 7. Natural shared-prime h/t toggle is sign-preserving

Let `p|B`, `p|C`, `v_p(C)=1`, and suppose a primitive row admits the natural unit prime transfer. Start with `p not|h`, so `p|t_h`, and move the factor `p` from the long variable to the target-sharing part:

\[
\boxed{
(h,t_h,n)
\longmapsto
(ph,t_h/p,n/p).}
\tag{705.22}
\]

With `v` fixed, the transfer preserves

\[
z=hvn,\qquad g_h=h t_h,\qquad R(z),\qquad c_h,\qquad r_h.
\]

Therefore the explicit affine density and primitive mask are unchanged.

The M?bius sign is also unchanged. In the `z` formula this is immediate because both `lambda(z)` and `mu(g_h)` are fixed.

If `p` is a unit modulo `q_0`, the character product is invariant:

\[
\boxed{
\chi(-B/(t_h/p))\chi(z/(ph))
=
\chi(-B/t_h)\chi(z/h),}
\tag{705.23}
\]

since the two factors acquire reciprocal/equal quadratic `chi(p)` multipliers.

Thus the bare arithmetic coefficient is the **same**, not the negative, on the two unit-channel states. Their physical localizers need not match because `u` and `n` occupy different windows, so this is not an exact reinforcement identity either; it is a rigorous cancellation no-go.

If `p|q_0`, the transfer leaves the full-conductor same-character unit channel rather than producing a nonzero sign-reversed partner.

For `v_p(C)>=2`, the two-way `h/t_h` toggle is unavailable on nonzero primitive squarefree support: moving `p` into `h` forces overlap or higher multiplicity in `g_h`.

**Classification:** universal shared-prime complement cancellation refuted.

---

## 8. Factor-2 toggle: same sign, no tau oscillation, wrong channel

For the repaired even-conductor branch let

\[
q_0=2^\nu q_{\rm odd},
\qquad \nu\in\{2,3\},
\qquad v_2(C)=\nu,
\qquad B\text{ odd}.
\]

For odd `h`, keep the product `z` fixed by transferring a factor `2` from `n` to the target-sharing variable:

\[
\boxed{
(h,n_1=2n_2)
\longmapsto
(2h,n_2).}
\tag{705.24}
\]

Then

\[
g_{2h}=2g_h,\qquad t_{2h}=t_h,
\]

and the coherent residual toggles `r=1 <-> 2`. Hence:

- `sigma(r)` flips sign;
- `mu(g_h)` flips sign;
- their product `sigma(r_h)mu(g_h)` in (705.21) is unchanged;
- `lambda(z)` is unchanged.

So even before examining the character, the complete M?bius/repaired-branch sign is **preserved**, not reversed.

Using (705.17), the phase-restored geometric density scales only by

\[
\boxed{
\frac{(2g_h)^{1-\beta_0}}{g_h^{1-\beta_0}}
=2^{1-\beta_0}.}
\tag{705.25}
\]

There is no surviving `2^{-i tau}` ratio after the affine density is restored.

On the actual even-conductor same-character channel, however, the odd-`h` state in (705.24) has `n_1` even, hence its primitive character factor vanishes. The map leaves the full-conductor unit channel. Therefore the factor-2 transfer cannot pair two nonzero same-character exceptional terms at all.

This sharpens the no-go: the natural physical factor transfer is neither sign-reversing nor frequency-oscillatory after density restoration, and it does not remain in the target channel.

---

## 9. Finite complexity and completed no-free-lunch comparison

For fixed `z`,

\[
h\mid \gcd(z,\operatorname{rad}C),
\]

and after `h` is fixed the `v/n` split is indexed by divisors of `z/h`. Relaxing all physical selectors gives the crude deterministic complexity bound

\[
\boxed{\#\text{raw decompositions at fixed }z\ll \tau(z)^2.}
\tag{705.26}
\]

This is finite/subpower information only. It does not imply an arbitrary prescribed power of `log N` saving.

There is also a useful **comparison only**. If one removes the finite short-`v` localizer and all split-dependent weights and replaces the physical coefficient by the fully multiplicative sequence `lambda(m)chi(m)`, then in `Re(s)>1`

\[
\boxed{
\sum_{m\ge1}\frac{\lambda(m)\chi(m)}{m^s}
=\frac{L(2s,\chi^2)}{L(s,\chi)}.}
\tag{705.27}
\]

This completed sequence retains the exceptional `1/L(s,chi)` denominator; it does not create a compensating zero. Equation (705.27) is **not** applied to the finite physical packet and is not used to invent a pole. It is only a no-free-lunch diagnostic consistent with the exact sign compression.

---

## 10. Post-freeze comparison with G693 / Route350

After `PROVISIONAL.md` was frozen, G705 read:

- `outputs/G693/RESULT.md`, SHA-256 `7712F08DF2E6529FD14AA52474A61FC610868DB8FAB99393171117D0C36A1B68`;
- Route350, SHA-256 `72BC1DCEA657ABD0448C403B47D907DEF9577F0A5F6BAEC253A161EEDB716FB2`.

The comparison is exact on the requested structural claims.

| Structural item | G705 blind result | G693/Route350 | Comparison |
|---|---|---|---|
| fixed-`w` split sign | `lambda(w)` | `epsilon(w)=mu(m_1(w))` | identical by (705.11) |
| `z=un` compression | proved | proved | agree |
| endpoint `C-Bz` | proved | proved | agree |
| phase identity | (705.17) | G693 (3.3) | identical |
| free `g_h^{-i tau}` cancellation | refuted | refuted | agree |
| shared-prime toggle | sign-preserving | sign-preserving | agree |
| factor-2 cancellation | no-go | no-go | agree |
| macroscopic short deletion | not proved | not proved | agree |

The blind provisional therefore independently certifies the central Route350 structural candidate. The parent may promote Route350 on these exact structural statements, subject to its normal integration policy.

G705's formulas (705.20) and (705.25) are algebraic sharpenings, not a new deletion theorem.

---

## 11. Weakest honest successor theorem

After G705, the short exceptional target is no longer naturally a three-index `(h,v,n)` sum. The narrow exact target is the one-dimensional reflected product sum (705.19):

\[
\frac{q_0}{\varphi(q_0)}
\int \rho_{\rm proj}(\tau)
\sum_{R(z)>0}
R(z)^{\beta_0-i\tau-1}
\mathcal C^{\rm sh}_{\lambda,\tau}(z)
\frac{d\tau}{2\pi}.
\]

A genuine advance must do at least one of the following:

1. prove an arbitrary-log bound for this **exact finite coefficient** with all physical localizers retained;
2. prove an exact physical recombination with another retained exceptional main;
3. show that the existing G677 deterministic few-row criterion covers a new macroscopic portion of the short branch.

The following mechanisms are now exact no-gos on their own:

- M?bius cancellation among `v/n` divisor splits;
- an independent `mu(h)` sign;
- geometric `g_h^{-i tau}` orthogonality;
- the natural shared-prime `h/t_h` complement pairing;
- the natural factor-2 same-character pairing.

No current audited input supplies the required aggregate estimate for (705.19).

---

## 12. Primary-source audit

No new literature theorem is required for the new G705 identities; they are elementary algebra on the hostile-certified project coordinate.

G705 nevertheless read the cached primary text directly for the inherited exceptional-character facts:

### Klurman--Mangerel--Ter?v?inen

`outputs/G610/sources/kmt_linnik.tex`  
SHA-256 `39C229B951DBD2F4757EA78D6164E0685271BCE75AC703633F4633D89C52131A`.

The source states the relevant possible exceptional zero is real and simple and corresponds to a unique real character in its stated smooth-modulus setting.

`outputs/G610/sources/kmt_mainthms.tex`  
SHA-256 `48AE4146428EB2B6BCB2C9334FC1744DDE4EB3635893857683980BCB011DEBD6`.

The source retains a most-correlated character main; G705 does not declare that direction to be generic M?bius error.

### Guo

`outputs/G610/sources/guo_exceptional_modulus.tex`  
SHA-256 `698796585D87045F8316172C642CB84A9A64A307955113E28CFED85300CDEAD2`.

Used only for the inherited one-possible-real-conductor organization in Guo's specified KMT family. G705 does not transfer Guo's shift-average theorem to the fixed H4 target or use it to delete the finite `z` coefficient.

---

## 13. Exact diagnostics

In-memory finite diagnostics were run only as sanity checks. Output:

```text
generic z/sign/tau compression PASS 15866
shared-prime transfer sign PASS 46104
factor-2 z-toggle sign/density PASS 6252
```

They checked:

1. `t_h=(B,C/h)`, `g_h=h t_h`, and the exact target-sharing split on populated squarefree rows;
2. `mu(v)mu(n)=lambda(vn)` including shared-prime `v,n` cases;
3. `mu(u)mu(g_h)mu(n)=mu(t_h)mu(v)mu(n)=lambda(z)mu(g_h)`;
4. the complex nonzero-`tau` identity (705.17);
5. shared-prime fixed-`z` sign preservation;
6. the factor-2 preservation of `sigma(r)` times the physical M?bius sign and the geometric ratio `2^(1-beta_0)`.

The displayed proofs, not the finite checks, establish the exact statements.

---

## 14. Claim classification

| Claim | G705 classification |
|---|---|
| Route332 short packet has no fictitious third pole | hostile-certified input |
| `t_h=(B,C/h)`, `g_h=h t_h`, outer sign compression | hostile-certified input / rechecked |
| fixed-`w` `mu(v)mu(n)` signs vary with split | **FALSE** |
| `mu(v)mu(n)=lambda(w)` | **proved exact** |
| G693 `epsilon(w)` equals G705 `lambda(w)` | **proved exact** |
| `z=un=hvn` compression | **proved exact** |
| affine endpoint reduces to `C-Bz>0` | **proved exact** |
| primitive mask becomes `(R(z)/g_h,g_h)=1` | **proved exact** |
| independent `g_h^{-i tau}` h-oscillation survives | **FALSE** |
| phase identity (705.17) | **proved exact** |
| full z M?bius sign (705.20) | **proved exact** |
| shared-prime complement move reverses arithmetic sign | **FALSE; sign preserved** |
| factor-2 move reverses full repaired sign | **FALSE; `sigma*mu(g)` is preserved** |
| factor-2 retains a useful `2^{-i tau}` phase after density | **FALSE** |
| factor-2 stays inside full-conductor same-character unit channel | **NO** |
| completed `lambda chi` series is the physical finite packet | **NO; comparison only** |
| exact one-dimensional finite-main interface (705.19) | **proved theorem-interface identity** |
| Route350 structural candidate survives strict-blind duplicate | **PASS** |
| new macroscopic short exceptional deletion | **NOT PROVED / OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 15. Source ledger

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
B51A75168E81C64FD87DB860C1D42DF3A9A392EA3FA231BC07EADED3C92940E4  tasks/G705.md
50CC957265B65677BA1EFEEE0D0ED2B5A04063B9FB61006A059FF829F90CAC4F  Route332
343EDDB2BB3AE17D45630DE703C380BB3EE6CBB9D1BDE48DECB6CD435D414881  Route337
A344F8271477ABFB95E24C90709F5A4F8665DB312E4592F2AD017F2057CDA871  outputs/G677/RESULT.md
A677A78017743C07C16BBD397085483549C28B67A892D84366FCCC980A806C80  outputs/G669/RESULT.md
F82C49E3FE55E15CE3AB6BB332E4997102592E65E63A5F470787BA448822E216  outputs/G661/RESULT.md
D7293BD200E55BE0A13248AF898DDA5613EECACAC76BB4642F5B823BF535AB9E  outputs/G705/PROVISIONAL.md
7712F08DF2E6529FD14AA52474A61FC610868DB8FAB99393171117D0C36A1B68  outputs/G693/RESULT.md [read only after provisional freeze]
72BC1DCEA657ABD0448C403B47D907DEF9577F0A5F6BAEC253A161EEDB716FB2  Route350 [read only after provisional freeze]
39C229B951DBD2F4757EA78D6164E0685271BCE75AC703633F4633D89C52131A  KMT linnik source
48AE4146428EB2B6BCB2C9334FC1744DDE4EB3635893857683980BCB011DEBD6  KMT mainthms source
698796585D87045F8316172C642CB84A9A64A307955113E28CFED85300CDEAD2  Guo exceptional-modulus source
```

No Lean/lake command was used. No push was performed. All G705-owned writes are under `outputs/G705`.
