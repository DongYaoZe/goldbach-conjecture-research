# G709 TRACE — synchronized H4 exceptional label and long/short pole ledger

Date: 2026-08-31
Durable child: `goldbach-g709-260831`
Logical session: `s_dc9283be30e970228195557c`

## 0. Task / protocol guardrails

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G709.md` before substantive work.

Task-specific constraints enforced:

- fixed adversarial even Goldbach target `N`; no target average;
- only write under `outputs/G709`;
- no Lean/lake and no push;
- use one explicit, source-legally synchronized global exceptional label `chi_N^*`;
- rebuild coherent `r_g=1/2` exceptional main with the same label;
- keep long-`V`, finite short-`v`, and auxiliary mask-twist contributions separate;
- do **not** apply Guo's growing-shift theorem to the macroscopic physical H4 target;
- classify exact algebra, source-dependent facts, residue templates, and open theorem targets separately.

No blind fence is specified in G709.

## 1. Project/source ancestry read

Project inputs read directly:

- hostile-certified Route127 physical modulus cutoff;
- G676 physical mask-conductor bound;
- G610/G630 repaired coherent `r_g in {1,2}` pole anatomy;
- G639 hostile mask/localizer guardrails;
- G660 exact auxiliary mask conductor ledger;
- G661 + hostile-certified Route332 finite short-`v` rule;
- G677 target-sharing compression and exact physical sign identity;
- G692 synchronization candidate and TRACE;
- G693 `z=un` short-main compression;
- Route349 candidate synchronization summary.

Primary sources read directly:

1. Guo v3 Sections 8--10 from the cached source archive.
2. KMT `mainthms.tex` and `linnik.tex`.
3. KMT `multiplicative.tex` directly from the preserved tarball; its Landau--Page invocation explicitly states that the exceptional zero, if present, is real and simple and belongs to at most one real nonprincipal primitive character in the cutoff family.
4. Ford--Maynard--Tao, Lemma 2.1, preserved text: for primitive conductor at most `Q`, every zero either lies a distance `>>1/log(Q(1+|t|))` from `1`, or is the unique real quadratic exceptional direction for that cutoff. Its conductor is squarefree apart from a factor at most `4`.

No withdrawn/corrected theorem is used positively.

## 2. Independent synchronization replay

Use Guo's legal fixed-parameter specialization `eta=1/2`:

\[
\beta=5,\qquad \rho=5/2,\qquad \gamma=15/4,\qquad a=1/2000,
\]
so
\[
\kappa:=\gamma-200a=73/20,\qquad \kappa-\rho=23/20>0.
\]

Set, as an explicit bookkeeping attachment only,

\[
R_N=(\log N)^{1/5},\qquad x=N,
\]
so `log x=R_N^5` exactly. Guo's own source-family primitive conductors are bounded by

\[
Q_N=e^{R_N^{\rho}}R_N^2.
\]

The physical H4 derivative cutoff is

\[
Q_\partial=\mathscr R_{\rm phys}
\exp\{C_A\log(2\mathscr R_{\rm phys})\log\log N\},
\qquad
\mathscr R_{\rm phys}=\exp((\log\log(3N))^3),
\]
so
\[
\log Q_\partial=O_A((\log\log N)^4).
\]
G676 gives, for the exact mask conductor,
\[
D_+\le g\le Bu\le q_{\rm orig}\le Q_\partial.
\]

For one exact mask expansion from a source-facing primitive real character `xi`, every real quadratic descendant has conductor

\[
\operatorname{cond}(\xi\psi_d)\le Q_NQ_\partial=:T_N.
\]

Now
\[
R_N^{-\kappa}\log T_N
\ll
R_N^{\rho-\kappa}
+R_N^{-\kappa}\log R_N
+R_N^{-\kappa}(\log\log N)^4.
\]
The first term is
\[
(\log N)^{-23/100},
\]
and the others also tend to zero. Thus the whole one-mask H4 character family fits a single Landau--Page uniqueness window containing Guo's bad-zero strip.

Define `chi_N^*` to be the unique primitive real character in this family with a zero in that strip, if it exists, and write its conductor and zero as

\[
q_*:=\operatorname{cond}(\chi_N^*),\qquad
L(\beta_*,\chi_N^*)=0.
\]
The primary Landau--Page formulation inspected in KMT gives real/simple uniqueness. If no such character exists, every exceptional-main item below is absent.

### Physical-target nonattachment checked again

The H4 target is
\[
C=N/(gFH),
\]
while `gFH<=FHB u=q_orig<=Q_partial`, hence
\[
C\ge N/Q_\partial=N\exp(-O_A((\log\log N)^4)).
\]
Guo's shift cap at the chosen bookkeeping scale is only
\[
H_R=e^{R_N^{\rho}}
=\exp((\log N)^{1/2}).
\]
Therefore `C >> H_R`. G709 never inserts physical `C` into Guo's growing-shift theorem. Guo/KMT are used only to certify the source character family / zero window.

**Synchronization verdict:** PASS. This independently supplies the scale bridge that G676 had isolated as missing and source-audits the numerical core of G692/Route349.

## 3. Crucial stage-order guardrail

A tempting but unsafe operation is:

1. find a global exceptional label among mask descendants;
2. rename that descendant as a fresh pre-mask character;
3. re-expand the mask from scratch.

That changes the stage order and can make it look as though the conductor cutoff must be enlarged recursively. G709 does **not** do this.

Instead each exact physical mask term keeps two labels:

- `xi`: the primitive real character on the projector side **before** the nonprincipal gcd-mask character is selected;
- `eta`: the primitive real character on the moving outer variables **after** that selection.

The Landau--Page synchronization is applied to the complete one-mask family containing both labels. This is enough for the physical derivation actually present and avoids manufactured second-generation terms.

## 4. Exact quadratic mask-twist algebra after target-sharing

On nonzero squarefree primitive support split

\[
u=hv,\qquad h=(u,\operatorname{rad}C),\qquad(v,C)=1.
\]
Put
\[
g_h=(Bh,C)=h t_h,
\qquad t_h=(B,C/h),
\qquad (h,t_h)=1,
\qquad a_h=B/t_h,
\qquad c_h=C/(h t_h).
\]
The physical signs satisfy exactly
\[
\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).
\]

Let `xi` be a primitive real quadratic base character on a coherent row. Its exact repaired affine eigenrelation is
\[
\xi(c_h-a_hvn)
=\sigma_\xi(r_h)\xi(-a_h)\xi(v)\xi(n),
\qquad
r_h=\frac{q_\xi}{(q_\xi,c_h)}\in\{1,2\},
\]
with `sigma(1)=1`, `sigma(2)=-1` on the repaired even-conductor collar.

Now take an odd dangerous mask prime
\[
p\mid g_h,\qquad p\nmid a_hvc_hq_\xi.
\]
The exact excluded-residue mask is
\[
1_{p\nmid(c_h-a_hvn)}
=1-\frac1{p-1}\sum_{\psi\bmod p}
\overline\psi(c_h(a_hv)^{-1})\psi(n).
\]
For the unique nonprincipal real quadratic character `psi_p mod p`, quadraticity gives
\[
\overline\psi_p(c_h(a_hv)^{-1})\psi_p(n)
=\psi_p(c_ha_h)\psi_p(v)\psi_p(n).
\]
Thus this local nonprincipal mask term changes **both** moving character labels:
\[
\xi(v)\xi(n)
\longmapsto
(\xi\psi_p)(v)(\xi\psi_p)(n),
\]
with fixed coefficient
\[
-\frac{\psi_p(c_ha_h)}{p-1}.
\]

For a squarefree product `d` of dangerous odd primes, the real exceptional descendant is therefore
\[
\eta_d=\xi\psi_d,
\qquad
\operatorname{cond}(\eta_d)=q_\xi d,
\]
and the nonprincipal character-selection coefficient is
\[
\boxed{
\lambda_{\xi,d}(h)
=\frac{\mu(d)}{\varphi(d)}\psi_d(c_ha_h)
}
\]
up to the label-preserving principal local factors at the other mask primes and the already displayed physical scalar. Since the conductors are coprime, the conductor product is exact.

This also proves that considering real quadratic `psi_d` is exhaustive for a Landau--Page descendant: because the mask conductor is coprime to the base conductor, a product can be real only if the base and every selected local component are real.

The task-local checker verified the local identity on 215,760 exact quadratic cases and the excluded-residue quadratic Fourier coefficient on 34 complete local cases.

## 5. New synchronized pole-label table

For one exact mask term write
\[
(\xi,\eta),\qquad \eta=\operatorname{prim}(\xi\psi_d).
\]
The relevant global Dirichlet-series directions are:

- projector:
  \[
  -\frac{L'(s-i\tau,\xi)}{L(s+i\tau,\xi)};
  \]
- moving `n`:
  \[
  1/L(s,\eta);
  \]
- moving target-coprime `v` on a completed long block:
  \[
  L(s,\eta)^{-1}\prod_{p\mid C}(1-\eta(p)p^{-s})^{-1}.
  \]

Since `chi_N^*` is the **only** near-one exceptional label in the synchronized family, the pole ledger is:

| projector label | moving label | short-v pole count | completed long-v pole count |
|---|---|---:|---:|
| `xi=chi_*` | `eta=chi_*` | 2 | 3 |
| `xi=chi_*` | `eta!=chi_*` | 1 | 1 |
| `xi!=chi_*` | `eta=chi_*` | 1 | 2 |
| neither | neither | 0 | 0 |

These are **Dirichlet-series pole counts / mandatory contour residues if the corresponding localized contour shifts are source-legally justified**, not complete physical H4 asymptotics.

### Exact deletion from the matched pole main

A genuinely nonprincipal dangerous-mask choice has `d>1` and exact conductor enlargement, hence `eta!=xi`. It therefore can never lie in the first row of the table.

So:

\[
\boxed{
\text{every nonprincipal auxiliary mask twist is deleted exactly from the matched projector+n double-pole main and from its long-v triple-pole continuation.}
}
\]

This closes the specific G639/G660 auxiliary-conductor ambiguity **for the matched pole ledger** once the global label is synchronized.

It does **not** delete auxiliary exceptional terms altogether. If `eta=chi_*` but `xi!=chi_*`, the mask creates an outer-exceptional branch: one pole on short `v`, and potentially the two outer `n,v` poles on a completed long block. Its coefficient has the explicit `1/phi(d)` attenuation above, which can be only a fixed constant and is not an arbitrary-log saving.

Likewise `xi=chi_*`, `eta!=chi_*` retains the projector pole but no exceptional outer pole.

## 6. Matched coherent r=1/2 main with one global label

Write
\[
q_*=2^\nu q_{*,\rm odd},\qquad \nu\in\{0,2,3\}.
\]
On a matched term `xi=eta=chi_*`, the sharp coherent condition is
\[
\boxed{
q_*/(q_*,2)\mid c_h
\iff
r_h^*:=q_*/(q_*,c_h)\in\{1,2\}.
}
\]
Then
\[
\chi_*(c_h-a_hvn)
=\sigma(r_h^*)\chi_*(-B/t_h)\chi_*(v)\chi_*(n).
\]
Combining with the physical sign identity gives moving coefficient
\[
\boxed{
\sigma(r_h^*)\mu(t_h)(h t_h)^{-i\tau}
\chi_*(-B/t_h)\,
\mu(v)\chi_*(v)\,
\mu(n)\chi_*(n).
}
\]
There is no surviving `mu(h)` sign.

The synchronized projector pole is
\[
\rho_{\rm proj}^*(\tau)
=-\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)},
\]
and the outer `n` residue is
\[
1/L'(\beta_*,\chi_*).
\]

The label-preserving part of the exact `(M,g_h)=1` mask contributes the same principal local factor used in G630. For odd `p|g_h`, `p\nmid q_*`,
\[
\gamma_p(s)=
\begin{cases}
1,&p\mid a_h,\\[1mm]
(1-\chi_*(p)p^{-s})^{-1},&p\mid c_h,\\[1mm]
1-\dfrac1{(p-1)(1-\chi_*(p)p^{-s})},&p\nmid a_hc_h.
\end{cases}
\]
The prime `2` is retained as its exact finite parity factor; it creates no new nonprincipal character conductor. Denote the full label-preserving product by `Gamma_{h,*}(s)`.

If the projector and `n` contour shifts are legally performed, the mandatory double-residue term for fixed `(h,v,tau)` is therefore
\[
\begin{aligned}
\mathfrak D_{h,v,\lambda}^*(\tau)
={}&-\frac{q_*}{\varphi(q_*)}
\sigma(r_h^*)\mu(t_h)(h t_h)^{-i\tau}
\chi_*(-B/t_h)\mu(v)\chi_*(v)\\
&\times
\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)^2}
\Gamma_{h,*}(\beta_*)\\
&\times\int
x^{\beta_*-1}(c_h-a_hvx)^{\beta_*-i\tau-1}
\mathscr W_{\lambda,\tau}(hv,x;h t_h)\,dx,
\end{aligned}
\]
with the integral understood on the literal physical positive/support interval only.

This is a mandatory residue formula, not a current-theorem asymptotic with arbitrary-log remainder.

## 7. Long V versus finite short v

### Long V

On the matched channel the remaining moving coefficient after the `n` residue is exactly
\[
\mu(v)\chi_*(v).
\]
The completed target-coprime series is
\[
\sum_{(v,C)=1}\frac{\mu(v)\chi_*(v)}{v^s}
=\frac1{L(s,\chi_*)}
\prod_{p\mid C}(1-\chi_*(p)p^{-s})^{-1},
\]
whose finite target Euler factor is nonzero at `beta_*`. Hence the bare arithmetic long-`V` direction still has a third exceptional pole.

But G639's guardrail remains binding: the actual physical `v` block carries a moving integral/localizer depending on `h,v,tau`; the global completed identity does not justify a localized third contour shift. No primary source audited in G709 gives the required H4 long-`V` theorem.

Thus the synchronized triple-pole expression is only a residue template/new theorem target, with scalar denominator `L'(beta_*,chi_*)^3`, the actual physical `h,v,n,tau` kernel, endpoints, and `Gamma_{h,*}` retained.

### Short v

For each fixed physical short block,
\[
D_{h,\lambda,\tau}^{\rm sh}(s)
=\sum_{v\in\mathcal V^{\rm sh}_{h,\lambda}}
\mu(v)\chi_*(v)W_{h,\lambda,\tau}(v)v^{-s}
\]
is a finite Dirichlet polynomial and is entire. Therefore the matched short branch can carry at most the projector+n double pole; it has **no third v pole**.

The exact G693 compression remains valid with the synchronized label. Put
\[
z=hvn=un,\qquad R(z)=C-Bz.
\]
Then
\[
M_h=\frac{R(z)}{h t_h},
\qquad
(h t_h)^{-i\tau}M_h^{\beta_*-i\tau-1}
=(h t_h)^{1-\beta_*}R(z)^{\beta_*-i\tau-1}.
\]
Hence there is no independent `g_h^{-i tau}` cancellation at fixed `z`.

For the matched, label-preserving mask block define the exact finite coefficient
\[
\begin{aligned}
\mathcal C_{\lambda,\tau}^{\rm sh,*}(z)
:=\sum_{\substack{h\mid z\\r_h^*\in\{1,2\}}}
&\sigma(r_h^*)\mu(t_h)(h t_h)^{1-\beta_*}
\chi_*(-B/t_h)\chi_*(z/h)\varepsilon(z/h)\\
&\times 1_{(R(z)/(h t_h),h t_h)=1}
\mathcal A_{h,\lambda,\tau}^{\rm sh,0}(z/h),
\end{aligned}
\]
where `A^{sh,0}` retains only the label-preserving principal mask block while keeping every original split-localizer, squarefree, endpoint, one-count and ratio constraint.

After a legal first projector residue the synchronized matched short main is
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
\]
If a future theorem additionally extracts the long-`n` pole, the remaining `v` sum is still finite and no third residue is permitted.

The finite divisor-switch Möbius signs still align exactly as in G693; the natural `h/t_h` complement move remains sign-preserving.

## 8. Auxiliary exceptional functional that remains after synchronization

The new matched-pole deletion does not make every auxiliary term error.

For a real quadratic mask descendant `eta_d=xi psi_d`, define
\[
Q_{\xi,\tau}(M):=\xi(M)\mathcal P_1^{(\tau)}(M).
\]
Up to the exact principal-mask factors at unselected primes, every auxiliary term has theorem-facing form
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
\]
with
\[
B_{\xi,d,h,\tau}
\supset
\mu(t_h)(h t_h)^{-i\tau}
\sigma_\xi(r_h)\xi(-B/t_h)
\frac{\mu(d)}{\varphi(d)}\psi_d(c_hB/t_h).
\]
All physical supports and endpoints remain inside `W`.

If `eta_d=chi_*` but `xi!=chi_*`, this is an **outer-only exceptional term**. It has one exceptional outer direction on short `v`, and two (`n` and long `v`) at the completed long-series pole ledger. Its `1/phi(d)` attenuation is not uniformly arbitrary-logarithmic.

If `xi=chi_*` but `eta_d!=chi_*`, it is **projector-only exceptional** and has no exceptional outer direction.

These functionals are strictly separated from the matched coherent double/triple main. G709 does not silently absorb them into the centered remainder.

## 9. Hostile cancellation audit

No new universal cancellation was found after synchronization.

- `mu(h)` is already spent: `mu(hv)mu(g_h)=mu(v)mu(t_h)`.
- The repaired `r=1/r=2` arithmetic local factor remains `1-2^{-s-i tau}` on the natural toggle and is nonzero at `s=beta_*`.
- In the short `z=un` representation, the explicit `g_h^{-i tau}` phase cancels algebraically against the affine density; it is not an oscillatory resource.
- Fixed-`w` squarefree divisor splits have the same `mu(v)mu(n)` sign.
- The natural `h/t_h` shared-prime complement move is sign-preserving.
- Auxiliary mask attenuation `1/phi(d)` can be constant, so it is not an arbitrary-log deletion.

The only genuinely new exact deletion is therefore the synchronized one: **nonprincipal auxiliary mask twists cannot enter the matched projector+n double pole or matched long-v triple pole.**

## 10. Minimal theorem wall after G709

A source-safe successor must control three disjoint objects:

1. **Matched long-V main:** prove a localized third-pole extraction/remainder theorem for the `xi=eta=chi_*`, `r_h^* in {1,2}` channel with the literal H4 kernel, or prove cancellation of its explicit triple-residue sum.
2. **Matched short-v finite main:** prove arbitrary-log control of the exact finite `z=un` coefficient above (or of its post-`n`-residue finite `v` form). No third-pole shortcut is legal.
3. **Unmatched auxiliary exceptional terms:** control the projector-only and outer-only functionals separately. Landau--Page synchronization reduces their pole order but does not itself bound them.

Controlling only a centered nonexceptional remainder is insufficient.

Goldbach remains OPEN.

## 11. Diagnostic

`outputs/G709/check_g709.py` checks:

- exact synchronization exponents `kappa=73/20`, `(rho-kappa)/beta=-23/100`, `rho/beta=1/2`;
- 215,760 local quadratic-mask identities showing the mask twist changes both `v` and `n` labels;
- 34 complete excluded-residue quadratic Fourier coefficients;
- the four synchronized long/short pole-count states.

Final output: `G709 CHECK PASS`.

Finite computation is diagnostic only.

## 12. Source hash ledger

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- G709 task: `a562dda57ea2943f7641d0743f5f320f5b4a4ff2fc4a9307fd9d4ef6b3fbdf73`
- Route127: `82f91b3cd33bb7124ffc5dd26d953fa45b71b61fce7af0d5e12d474db5c8ac0f`
- G676: `98775c672bf80c04a8bde8805c387c5357d3788cde61b69da88b71cc5b7fbb3b`
- G692 RESULT: `6c1f1c7106436a39e5135bb1895f57ceedf81bc9bd6110efc64ab0e52aa2f128`
- G692 TRACE: `40a49449f3a86bda97c6cc8ca4a63c4b51da500c7e789bd4305f14204a1bed66`
- Route349: `27aaa8f452d9a5ec1788a654eb2fdf05727b37dbbf0dd35799c84d6715ff47bf`
- G610: `bc52ebc223a2edcd82aa35c2a2e1fa352235fe2d37342b2ac566cae41a5c7fc8`
- G630: `375b0dcbbd120101ef8e1087c918167df4053895e7baa12a9070b4478a2ba21b`
- G639: `2d967f9c1525249f91a332a61623f86a2a1e130af9a3a6d101c5e69f82809012`
- G660: `d40a14fdc9e50ee7a18eaed5d1a9f85286b8dc67a0194860afc109f49fb0528d`
- G661: `f82c49e3fe55e15ce3ab6bb332e4997102592e65e63a5f470787ba448822e216`
- Route332: `50cc957265b65677ba1efeee0d0ed2b5a04063b9fb61006a059ff829f90cac4f`
- G677: `a344f8271477abfb95e24c90709f5a4f8665db312e4592f2ad017f2057cda871`
- G693: `7712f08df2e6529fd14aa52474a61fc610868db8fab99393171117d0c36a1b68`
- Guo Sec. 8: `f60c71c31635ec954921b32c535076bf0ad96a35fc2ef6a9a4475d18d3df43fa`
- Guo Sec. 9: `698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`
- Guo Sec. 10: `f3d38a68cd7c558af5a8a55f5ee4fdc615243643b3d0274c0b9c81d9d9eb0d0d`
- KMT mainthms: `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`
- KMT linnik: `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`
- KMT source tar: `fd7f866a7a9feb16a2341fbb62b66e1272cae6401a3b8aad963cfecc026cc7b6`
- Ford--Maynard--Tao Landau--Page text: `91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803`

## 13. Final freeze / durable completion reconciliation

- Final diagnostic rerun: `G709 CHECK PASS`.
- Final authored-text integrity: UTF-8 valid, zero trailing whitespace, zero unexpected control characters in `RESULT.md`, `TRACE.md`, and `check_g709.py`.
- One pre-freeze JSON-escape artifact in `RESULT.md` was repaired: a form-feed byte in an intended LaTeX `\frac` token. This changed the content hash but not the mathematics.
- Final frozen `RESULT.md` SHA-256: `4ed52b1972def3cc6352e48dd1de6a499f726752b1458be3874bcbdda1224152`.
- `RESULT.sha256` records that final hash; both `RESULT.md` and the sidecar are read-only.
- Scoped `git diff --check -- outputs/G709` passed; secret scan of `outputs/G709` was clean.
- The durable LWS child had already been closed just before the control-character repair with immutable completion ref `sha256:7086b9e2bc5c38fb68b00c8d40ae2f58b770992286651f97e664b2c2989465f6`. LWS intentionally rejects changing a completed task's completion ref. A subsequent idempotent `child-complete` with that recorded ref returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation 0, protocol revision 1. No direct registry mutation was attempted.
- Therefore the durable child state is verified COMPLETED; the final corrected artifact hash is the newer `4ed52b...4152`, while the immutable registry retains the immediately preceding pre-repair hash. This administrative provenance mismatch is explicit here rather than hidden.
- No Lean/lake and no push were run.