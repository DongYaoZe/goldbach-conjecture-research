# G240 TRACE — hostile zero-mode recombination for Baker-covered Route106 boundary

Date: 2026-08-30  
Durable child: `goldbach-g240-260830`  
Logical session: `s_f44348091458754dd60c1d54`  
Goal plan: `b64984ee93b64b6482c54c0029881212`

## 0. Scope and constraints followed

Task: study only the `h=0` Poisson term of the smooth largest-first Route106 central double-giant block
\[
\sum_{m_1,m_2}\mu(m_1)\mu(m_2)
\sum_{p_1,p_2}
\sum_{p_1m_1b+p_2m_2d=N}\log b\log d,
\]
with `m_i<=R`, `R=exp((loglog(3N))^3)`, and `p_i m_i~C_i`, while retaining gcd layers, prime harmonic weights, fixed-share cutoffs, mixed Taylor terms, endpoints, and the common-prime diagonal.

No Lean or `lake` command was run. No push was performed. All filesystem writes made by this child were confined to `outputs/G240`.

The durable session was created in Goal mode and bound by

`$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g240-260830 --session-id s_f44348091458754dd60c1d54`

which returned

`goldbach-g240-260830 session=s_f44348091458754dd60c1d54`.

## 1. Sources read independently

### Project protocol/task

- `00_RESEARCH_PROTOCOL.md`  
  SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G240.md`  
  SHA-256 `664ba7c6a696913028f3e7aad48469d0bb5d075f03f38773449befa58b1daa66`

### Parent routes

- Route100, `synthesis/PARENT_ROUTE_100_low_boundary_union_physical_parity_candidate.md`  
  SHA-256 `91c0448b3447aa8a3d3cb367a470a5a2f592809c5db8c93fb8fca1339dc6be87`
- Route103, `synthesis/PARENT_ROUTE_103_MR_first_moment_reduced_AP_candidate.md`  
  SHA-256 `0fadadf2b61a78ddf949ad5a77617b1b454209642858104a84362181ebcfa017`
- Route106, `synthesis/PARENT_ROUTE_106_two_toggle_cutoff_boundary.md`  
  SHA-256 `81c3a9c53f595003f64712d7792d07bfa390f88c3c745a328d43629e51a3c8b0`
- Route114, `synthesis/PARENT_ROUTE_114_Baker_prime_prime_strip.md`  
  SHA-256 `26ec8ece6bf4ed6dbdcf8ec0c6b0c1f919a67788b0a89aa6686344a4bd9eb3c5`

### Child results

- `outputs/G170/RESULT.md`  
  SHA-256 `34860e4f45c67f87c301e340034a9d559cdc0aaa72eb68273791d571bbef1cd5`
- `outputs/G171/RESULT.md`  
  SHA-256 `2c953714856a02f3ff146205d523694b1da01592b903d945f2e63a3ff183ebb4`
- `outputs/G206/RESULT.md`  
  SHA-256 `9c2613d868394a190e82182ed2b70b80a490f7c554fc838235a34c4403e6ef17`
- `outputs/G217/RESULT.md`  
  SHA-256 `e86f5eebc5a2b8d1d01d3edde63cc031bd7c9e57037c209bc92b87fab4b42539`
- `outputs/G227/RESULT.md`  
  SHA-256 `0fca9cc76547140dcffdf2b13c3feea0f2ba623dac5b511a3521ce7da7a50a98`
- `outputs/G230/RESULT.md`  
  SHA-256 `ece40a1396bc4555a037111da0b2354ad4a3c9cac9a20db926f49a22f34e864b`

I also read `tasks/G239.md`, the independent hostile sibling task specifically assigned to the Baker-to-Route106 off-zero transfer. At the time G240 was performed, `outputs/G239/RESULT.md` did not yet exist, so no G239 conclusion was imported.

### Primary Baker source

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012).

Cached PDF:
`outputs/G206/sources/baker_2012_prime_kloosterman.pdf`  
SHA-256 `2B1B0690E08489B077BB632FEF2D6EA777EBE6684DC02EFE5D6AF9E67127CBDA`

Cached text extraction:
`outputs/G206/sources/baker_2012.txt`  
SHA-256 `a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`

Theorem 2 was checked directly. It states, for `Q^(1/2)<=x<=2Q`,
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
\left(Q^{11/10}x^{4/5}+Qx^{11/12}\right)Q^\varepsilon.
\]
The proof's equation (3.1) was also checked directly: Baker works with the short relative interval sum `S_q(a;x,beta)` for fixed `0<beta<=1` and obtains the same bound. This is the needed primary-source support for smooth prime weights via partial summation.

## 2. Exact gcd and Poisson normalization

Set
\[
c_i=p_i m_i,
\qquad m_i\le R,
\]
and restrict first to `p_1!=p_2`. Because each giant prime exceeds `R`, neither `p_1` nor `p_2` can divide the opposite cofactor. Hence
\[
(c_1,c_2)=(m_1,m_2)=g.
\]
With nonzero Möbius weights, `m_i` are squarefree. Writing
\[
m_1=ga_0,\qquad m_2=gc_0
\]
gives pairwise coprime `g,a_0,c_0`.

The physical equation is
\[
p_1ga_0b+p_2gc_0d=N.
\]
Thus `g|N` is necessary and sufficient for the congruence layer to exist. Set `N=gN_0`; then
\[
p_1a_0b+p_2c_0d=N_0.
\]
Poisson in `d` is modulo
\[
q_0=p_1a_0=p_1m_1/g.
\]
The zero frequency density is exactly
\[
1/q_0=g/(p_1m_1)=g/c_1.
\]
With `y=c_2d`,
\[
(g/c_1)\,dd
=g/(c_1c_2)\,dy
=dy/[c_1,c_2].
\]
Since the giant primes are distinct,
\[
[c_1,c_2]=p_1p_2[m_1,m_2].
\]
This supplies the exact coupled coefficient
\[
\frac{\mu(m_1)\mu(m_2)1_{(m_1,m_2)|N}}
{p_1p_2[m_1,m_2]}.
\]
No primitive-only reduction is made and no phi-factor occurs.

## 3. Smooth fixed-share coordinates

Write
\[
y=Nv,
\qquad
u_i=\frac{p_im_i}{C_i}.
\]
I denoted the total normalized smooth localizer after this substitution by `Psi(u1,u2,v)`. It is supported on a fixed compact subset of `(0,infinity)^2 x (0,1)` with uniformly bounded fixed derivatives.

The exact dense logarithms are
\[
B_1=\log\frac{N(1-v)}{C_1u_1},
\qquad
B_2=\log\frac{Nv}{C_2u_2}.
\]
For fixed exponents `t_i<1`, both are `O(L)` and on an N-independent fixed scaled profile satisfy `B_i/L -> 1-t_i`.

The central fixed-share support keeps `b,d` polynomially large, so there are no `b=1` or `d=1` atoms in this task.

## 4. Prime harmonic PNT reduction

For each fixed `m<=R`, strong PNT plus smooth partial summation gives
\[
\sum_p\frac1p\Phi(pm/C)
=
\int \Phi(u)\frac{du}{u\log(Cu/m)}
+\text{arbitrary-log small error}.
\]
Uniformity is harmless because the smallest giant prime is still `N^{t-o(1)}` with fixed `t>1/2`, while the total number/weight of `m` packets is only subpower.

After applying this on both sides, define
\[
z_i=\log(R/m_i),
\qquad
\lambda_i=\log(C_i u_i/R).
\]
Then
\[
\log(C_i u_i/m_i)=\lambda_i+z_i,
\]
and the exact PNT-main arithmetic coefficient is
\[
\mathcal A_N(\lambda_1,\lambda_2)
=
\sum_{\substack{m_1,m_2\le R\\(m_1,m_2)|N}}
\frac{\mu(m_1)\mu(m_2)}{[m_1,m_2]}
\frac1{(\lambda_1+z_1)(\lambda_2+z_2)}.
\]
Thus the task's proposed reciprocal-lcm form is correct, but only after retaining a nonseparable smooth perturbation depending on both `m_i`.

## 5. Why the naive `K00` argument is false

A tempting approximation is
\[
1/\log(C_i u_i/m_i)\approx1/(t_iL).
\]
If inserted before summing `m_i`, this would leave only
\[
K_{00}
=
\sum\frac{\mu(m_1)\mu(m_2)1_{g|N}}{[m_1,m_2]},
\]
which Route100 shows is arbitrary-log small. That is insufficient because the omitted relative error is about `log R/L`, and the first-order errors on the two sides multiply to exactly the cumulative logarithmic kernel whose residue is `mathfrak S(N)`.

This was the main hostile point demanded by G240.

## 6. Kernel expansion and higher-weight no-residue checks

Define
\[
K_{ab}
=
\sum_{\substack{m_1,m_2\le R\\(m_1,m_2)|N}}
\frac{\mu(m_1)\mu(m_2)}{[m_1,m_2]}z_1^az_2^b.
\]
From Route100/G170/G171/G217:
\[
K_{11}=\mathfrak S(N)+O_A(L^{-A}),
\]
\[
K_{00},K_{10},K_{01}=O_A(L^{-A}).
\]

I separately checked the two pure quadratic kernels. `K20` has a two-variable Perron kernel proportional to
\[
\frac{F_N(s,t)R^{s+t}}{s^3t},
\]
and `K02` is symmetric. Because
\[
F_N(s,t)=\zeta(1+s)^{-1}\zeta(1+t)^{-1}H_N(s,t),
\]
the factor `zeta(1+t)^(-1)/t` is analytic at zero. Shifting the `t` contour first produces no residue. The same finite-Perron and actual-shrinking-contour bounds used in G217 then give arbitrary-log decay. Hence
\[
K_{20},K_{02}=O_A(L^{-A}).
\]

No fixed negative strip was assumed. The target-dependent `H_N` is controlled only on the actual shrinking contours satisfying the G170/G171 product constraint, and the sharp `1/t` kernel requires finite truncation.

For all other terms I used the absolute estimate
\[
\sum_{m_1,m_2\le R}\frac{(m_1,m_2)}{m_1m_2}
\ll(\log R)^3.
\]
It follows from
\[
(m_1,m_2)=\sum_{d|m_1,m_2}\phi(d)
\]
and harmonic summation. Therefore
\[
|K_{ab}|\ll(\log R)^{a+b+3}.
\]

Expanding
\[
(\lambda+z)^{-1}
=\lambda^{-1}-z\lambda^{-2}+z^2\lambda^{-3}
+O(z^3L^{-4})
\]
shows:

- constant term: `K00`, no residue;
- either single first derivative: `K10` or `K01`, no residue;
- pure quadratic terms: `K20,K02`, no residue;
- mixed first-first term: `+K11/(lambda1^2 lambda2^2)`, survives;
- every remaining mixed/higher term is bounded by `O((log R)^6/L^5)=o(L^-4)` or smaller.

Thus uniformly
\[
\mathcal A_N(\lambda_1,\lambda_2)
=
\frac{\mathfrak S(N)}{\lambda_1^2\lambda_2^2}
+o(L^{-4}).
\]

## 7. Archimedean integral and target scale

The zero mode is therefore
\[
Z_0^{\ne diag}
=
N\mathfrak S(N)
\iiint
\Psi
\frac{B_1B_2}{\lambda_1^2\lambda_2^2}
\frac{du_1}{u_1}\frac{du_2}{u_2}\,dv
+o(N/L^2).
\]
The integral is `O(L^-2)`, because `B_1B_2=O(L^2)` and the denominator is `asymp L^4`. Since `mathfrak S(N)<<loglog(3N)`, this is `o(N/L)`.

For a fixed scaled profile,
\[
L^2I_N
\to
\frac{(1-t_1)(1-t_2)}{t_1^2t_2^2}
\iiint\Psi\frac{du_1}{u_1}\frac{du_2}{u_2}\,dv.
\]
This identifies the mixed singular-series coefficient rather than merely bounding it.

## 8. Common-prime diagonal

If `p_1=p_2=p`, then
\[
p(m_1b+m_2d)=N,
\]
so `p|N`. On a fixed compact subset of the Route106 corridor, `p>N^{1/2+delta}` up to a subpower loss, hence at most one such prime exists. A crude count gives
\[
\ll R^{O(1)}(N/p)L^2
=N^{1-t_{min}+o(1)}L^2=o(N/L).
\]
Thus the diagonal is power-negligible and may be removed before the independent two-prime PNT calculation.

## 9. Baker off-zero restoration check

Although the task is zero-mode-only, I checked the factors needed before combining with Route114/G206.

For fixed `m_i`, with `t_+=max(t_1,t_2)` chosen as outer Poisson side, the primitive outer modulus is
\[
q_0=p_+(m_+/g)=N^{t_++o(1)}.
\]
The inner prime has `x=N^{t_-+o(1)}`. Since the opposite cofactor contains `g`, the inner prime is not polynomially larger than `q_0`; and `x>=q_0^{1/2+delta}` throughout the corridor.

The nonzero phase has the form `e_{q0}(A_h overline{p_-})`. Any gcd with the small multiplier `m_+/g` can be divided out, changing the modulus only by a subpower factor. The giant prime cannot divide `h`, because
\[
H\asymp q_0/D_-=N^{t_++t_--1+o(1)}/g\ll p_+.
\]
A giant prime dividing `N` is an `O(1)` exceptional family and is power-negligible.

For each fixed small packet, the varying moduli are a subset of Baker's complete `q~Q` family, so no missing outer cardinality factor is restored. Baker's maximum over the coprime phase handles each frequency separately. Its interval version (3.1), directly checked in the primary text, supplies smooth prime weights by partial summation.

The Fourier prefactor and frequency count cancel at power scale:
\[
(D_-/q_0)H=1.
\]
Restoring all small `m_i`, gcd/phase splits, and smooth partitions costs only `N^{o(1)}L^{O(1)}`.

The Baker powers are therefore
\[
N^{(11/10)t_+ +(4/5)t_-+o(1)},
\]
\[
N^{t_+ +(11/12)t_-+o(1)}.
\]
Both must be below `N` by a fixed power margin. In the Route106 corridor the second exponent is always larger because
\[
-\frac1{10}t_++\frac7{60}t_->0.
\]
So the effective two-dimensional region is
\[
t_++\frac{11}{12}t_-<1.
\]
The diagonal specialization is `t<12/23`.

Exact arithmetic sanity checks performed with a short local Python calculation:

- `17/33 = 0.515151...`;
- `9/17 = 0.529411...`;
- `12/23 = 0.521739...`;
- if `t_-=17/33`, the second Baker boundary gives `t_+<19/36=0.527777...`;
- on that boundary the first Baker exponent is about `0.9926768<1`;
- `7(17/33)/6 - 9/17 > 0`, confirming that the second Baker term dominates everywhere in the stated corridor.

The independent G239 hostile audit was not available at the time of this trace. Therefore G240's primary promotion claim is the zero-mode theorem; the parent should reconcile the auxiliary restoration calculation above with G239 before declaring the full off-zero transfer independently certified.

## 10. Failure modes explicitly checked

1. **Factor the double `m` sum:** not done. The gcd/lcm target kernel remains coupled throughout.
2. **Replace lattice density by `1/phi`:** rejected. Exact density is `g/c_1`, equivalently `1/[c_1,c_2]` after product change of variables.
3. **Drop `g>1`:** rejected. These layers are exactly the target-prime Euler factors responsible for `mathfrak S(N)`.
4. **Freeze prime harmonic logs:** rejected. This misses the leading mixed `K11` term.
5. **Use only K00/K10/K01:** insufficient. K20/K02 were checked separately so the mixed coefficient can be isolated sharply.
6. **Use a fixed negative contour strip:** rejected. Actual shrinking zero-free contours are required.
7. **Ignore sharp-Perron truncation for a `1/t` kernel:** rejected. The G217 finite-Perron repair is retained.
8. **Treat common giant prime as generic PNT mass:** rejected. It forces `p|N` and is power-negligible.
9. **Ignore `b=1,d=1`:** fixed-share support excludes them; no centered atom is part of this ordinary Route106 block.
10. **Claim zero mode is arbitrary-log small:** false. A real `N mathfrak S(N)/L^2` mixed term survives.
11. **Settle for `O(N/L)`:** not done. The proved estimate is `o(N/L)`.
12. **Add a second Goldbach `N mathfrak S(N)` major:** not done. The surviving term here is one logarithm below the target, not the Route100 cumulative main.

## 11. Final research classification

- exact zero-mode geometry: **proved lemma**;
- prime harmonic PNT reduction: **standard PNT consequence, uniform here**;
- smooth reciprocal-lcm perturbation: **proved**;
- mixed singular-series resurrection: **proved using Route100/G170/G171 kernels plus pure-quadratic no-residue extension**;
- zero mode `o(N/log N)`: **proved uniformly on fixed compact central exponent/share regions**;
- common-prime diagonal/endpoints: **proved negligible / absent as stated**;
- auxiliary Baker two-dimensional restoration region: **derived directly from primary theorem with all power-scale factors restored; independent G239 cross-check still appropriate**;
- Goldbach conjecture: **OPEN**.

## 12. Final artifact verification

Final `RESULT.md` SHA-256 after the exact solvability-indicator correction:

`eb303defd406a38d0f101bc80c86b13495f11e570359db004253338e6940a4ff`

The owned output directory contains only `RESULT.md` and `TRACE.md`.

The original LWS spawn fence had become unobservable after its Chrome HWND was recycled. Read-only reconciliation moved it to `RECONCILE_REQUIRED`; following the same completed-sibling G239 evidence convention, it was terminalized with `browser_replay_performed=false`, the exact bound logical session, the final RESULT hash, and `terminal_window_observable=false`. No prompt was replayed and no browser mutation was performed. The subsequent command

`python -m lws child-complete goldbach-g240-260830 --completion-ref sha256:eb303defd406a38d0f101bc80c86b13495f11e570359db004253338e6940a4ff --json`

returned durable task status `completed` and legacy task state `COMPLETED`.
