# G572 SOURCE_PROVISIONAL — source-first derivation before opening G567

Date: 2026-08-31
Durable child: `goldbach-g572-260830`
Logical session: `s_60da6e6619222a4a0c74ddf3`

**BLINDNESS FENCE.** Everything in this file was derived before reading `outputs/G567/RESULT.md` or `outputs/G567/TRACE.md`. Those files remained unopened while this provisional was written. This note is frozen before the comparison stage.

## 0. Inputs read before the fence

- `00_RESEARCH_PROTOCOL.md`.
- `outputs/G552/RESULT.md`.
- `synthesis/PARENT_ROUTE_232_H4_I30_wave20_frontier.md`.
- `synthesis/PARENT_ROUTE_240_wave21_maintained_live_frontier.md`.
- Primary zero-free/Perron source: `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`, especially the proof around lines 231--365. Its SHA-256 is `9b9a204484ea053eac27eca53ff515075fb6c48bf29f7550711cfb2983f8ee4f`. The source factors a Dirichlet series through `1/zeta(1+s)`, applies finite Perron, shifts into the classical de la Vallée Poussin zero-free region, and chooses height `T=exp(c sqrt(log R))`, giving exponential-in-`sqrt(log R)` decay. This is sufficient to recover the standard Mertens bound used below.

No formula from G567 was used.

---

## 1. Exact coprime ratio-Mellin projector Dirichlet series

For real `tau`, define exactly as in the assigned H4 localization interface

\[
\mathcal P_q^{(\tau)}(m)
:=\sum_{kE=m\atop (k,q)=1}
\mu(E)\log k\left(\frac{k}{E}\right)^{i\tau}.
\tag{P1}
\]

For `Re s>1`, absolute convergence allows separation of `k` and `E`:

\[
D_q(s,\tau)
:=\sum_{m\ge1}\frac{\mathcal P_q^{(\tau)}(m)}{m^s}
=\left(\sum_{(k,q)=1}\frac{\log k}{k^{s-i\tau}}\right)
\left(\sum_E\frac{\mu(E)}{E^{s+i\tau}}\right).
\]

Put

\[
F_q(z):=\prod_{p\mid q}(1-p^{-z}),
\qquad
A_q(z):=\sum_{(k,q)=1}k^{-z}=\zeta(z)F_q(z).
\]

Then

\[
\boxed{
D_q(s,\tau)
=-\frac{A_q'(s-i\tau)}{\zeta(s+i\tau)}
=-\frac{\zeta'(s-i\tau)F_q(s-i\tau)+\zeta(s-i\tau)F_q'(s-i\tau)}{\zeta(s+i\tau)}.
}
\tag{P2}
\]

This is the exact local-`q` Dirichlet series. It is stronger than the `q=1` formula in G552 and keeps every prime dividing `q=Bu` explicitly.

The local density at the principal point is

\[
\boxed{F_q(1)=\prod_{p\mid q}(1-1/p)=\phi(q)/q.}
\tag{P3}
\]

No squarefreeness of `q` is needed for (P3), since only its prime support enters.

---

## 2. Coefficientwise local-`q` correction, including the `tau=0` endpoint

The coprimality projector may also be expanded coefficientwise. Let

\[
K_\tau(M):=\sum_{ab=M}\mu(b)(a/b)^{i\tau},
\qquad
\mathcal P_1^{(\tau)}(M):=\sum_{ab=M}\mu(b)\log a\,(a/b)^{i\tau}.
\]

Using `1_(k,q)=sum_{r|(k,q)} mu(r)` and writing `k=ra` gives the exact identity

\[
\boxed{
\mathcal P_q^{(\tau)}(m)
=\sum_{r\mid(q,m)}\mu(r)r^{i\tau}
\left[
\mathcal P_1^{(\tau)}(m/r)+\log r\,K_\tau(m/r)
\right].
}
\tag{P4}
\]

At `tau=0`,

\[
K_0(M)=\sum_{b\mid M}\mu(b)=1_{M=1},
\qquad
\mathcal P_1^{(0)}(M)=\Lambda(M).
\]

Therefore

\[
\boxed{
\mathcal P_q^{(0)}(m)
=\sum_{r\mid(q,m)}\mu(r)\Lambda(m/r)
+1_{m\mid q}\mu(m)\log m,
}
\tag{P5}
\]

including the genuine endpoint atom. This independently recovers G552's untwisted completed-projector identity and also gives its exact nonzero-twist extension.

A finite diagnostic over `q<=15`, `m<80` and `tau in {0,0.1,0.7,1.3}` checked (P4) to maximum floating error `1.2e-14`; the `tau=0` endpoint identity (P5) was checked to `7e-16`. This is diagnostic only, not the proof.

---

## 3. Nonzero-`tau` ordinary principal pole and exact Laurent coefficients

Fix real `tau!=0`. The ordinary zeta pole in the numerator of (P2) occurs at

\[
s_\tau:=1+i\tau,
\]
so write `w=s-s_tau`. Then `s-i tau=1+w` and `s+i tau=1+2i tau+w`.

Near `z=1`,

\[
A_q(z)=\zeta(z)F_q(z)
=\frac{F_q(1)}{z-1}+C_q+O(z-1),
\]
so differentiation gives the key cancellation

\[
-A_q'(1+w)=\frac{F_q(1)}{w^2}+O(1),
\tag{P6}
\]
with **no `1/w` term**. Multiplying by `1/zeta(1+2i tau+w)` yields

\[
\boxed{
D_q(s,\tau)
=\frac{a_{q,\tau}}{(s-s_\tau)^2}
+\frac{b_{q,\tau}}{s-s_\tau}
+O_{q,\tau}(1),
}
\tag{P7}
\]
where

\[
\boxed{
a_{q,\tau}
=\frac{F_q(1)}{\zeta(1+2i\tau)},}
\tag{P8}
\]

\[
\boxed{
b_{q,\tau}
=F_q(1)\left(\frac1\zeta\right)'(1+2i\tau)
=-F_q(1)\frac{\zeta'(1+2i\tau)}{\zeta(1+2i\tau)^2}.}
\tag{P9}
\]

Thus the principal coefficients depend on `q` only through the bounded Euler factor `F_q(1)=phi(q)/q`; derivatives of `F_q` cancel out of the negative Laurent orders.

The nonzero-`tau` principal singularity is genuinely double. Any centering formula that keeps only a simple pole for `tau!=0` is incorrect.

---

## 4. The `tau=0` endpoint and the continuous `tau -> 0` collision

At `tau=0`, (P2) becomes

\[
D_q(s,0)=-A_q'(s)/\zeta(s).
\]
Since `1/zeta(1+w)=w-gamma w^2+O(w^3)`, (P6) gives

\[
\boxed{
D_q(s,0)=\frac{F_q(1)}{s-1}+O(1).
}
\tag{P10}
\]

So the endpoint has a **simple** pole of residue `F_q(1)=phi(q)/q`, in agreement with the coefficientwise prime-projector formula (P5).

For the nonzero-twist Laurent coefficients, use

\[
\frac1{\zeta(1+z)}=z-\gamma z^2+O(z^3).
\]
Then, as real `tau->0`,

\[
\boxed{
a_{q,\tau}=2i\tau F_q(1)+O(\tau^2),}
\tag{P11}
\]

\[
\boxed{
b_{q,\tau}=F_q(1)+O(\tau).}
\tag{P12}
\]

Hence

\[
(a_{q,\tau},b_{q,\tau})\to(0,F_q(1)).
\]

The double pole degenerates continuously to the simple endpoint pole: its second-order coefficient vanishes linearly while its first-order coefficient tends to the untwisted residue.

For any analytic Mellin kernel `H(s)`, the principal residue for `tau!=0` is

\[
a_{q,\tau}H'(1+i\tau)+b_{q,\tau}H(1+i\tau),
\tag{P13}
\]
which tends to `F_q(1)H(1)` as `tau->0`. This is the clean invariant statement of continuity. It avoids a false claim of uniform pointwise closeness on the mesoscopic scale `|tau| log N ~ 1`, where the `a_tau log N` piece can be order one even though `a_tau->0`.

---

## 5. Uniform ordinary-principal-density cancellation against the surviving outer Möbius sign

The macroscopic heavy H4 bulk has `q=Bu`, `m=C-Bun`, and a surviving outer factor `mu(n)`. For fixed `u`, the ordinary principal contribution generated by (P7)--(P10) is a linear combination of smooth functions of `m=C-Bun` of the schematic form

\[
F_{Bu}(1)m^{i\tau}
\left(a_{Bu,\tau}\log m+b_{Bu,\tau}\right)
\times W_{u,\tau}(n),
\tag{P14}
\]
with the endpoint interpreted by (P10). The exact Mellin test function can change the displayed linear combination but not the following variation ledger.

For `|tau|<=(log N)^D`, the classical zero-free-region bounds on `Re s=1` imply at worst fixed polylogarithmic growth in `a_tau,b_tau`; in the very small range `|tau|<=1/log N`, (P11)--(P12) are stronger. Each `n` derivative of (P14) costs `Y^{-1}` times a fixed polylogarithm, because on the macroscopic bulk

\[
\frac{Bu}{C-Bun}\asymp Y^{-1}
\]
under the inherited smooth support, and differentiating `m^{i tau}` costs `|tau|Bu/m`.

The same primary de la Vallée Poussin/Perron input gives the standard Mertens estimate

\[
M(x):=\sum_{n\le x}\mu(n)
\ll x\exp(-c\sqrt{\log x}).
\tag{P15}
\]

Therefore, for every fixed `A,D` and every macroscopic `Y>=N^eta` with fixed `eta>0`, partial summation gives uniformly

\[
\boxed{
\sum_{n\asymp Y}\mu(n)\,G_{u,\tau}(n)
\ll_{A,D,\eta}Y(\log N)^{-A},
\qquad |\tau|\le(\log N)^D,
}
\tag{P16}
\]
for the ordinary principal-density kernels `G` described above, including a fixed number of required derivatives/variation norms.

Summing `u` absolutely costs only `X`, because `0<F_{Bu}(1)<=1` and all remaining local divisor factors are `N^{o(1)}`. Crucially, **no derivative in the discrete variable `u` is needed**: Mertens cancellation is applied fiberwise in `n`. Thus the dependence `q=Bu` does not obstruct the ordinary-principal deletion.

Provisional conclusion:

\[
\boxed{
\text{On the macroscopic H4 bulk, the ordinary ratio-twisted principal density is arbitrary-log negligible after the surviving outer }\mu(n)\text{ sum.}
}
\tag{P17}
\]

This is a component of a future theorem, not a whole-H4 deletion: it treats the explicitly extracted ordinary principal density only, not the full centered error.

---

## 6. Exceptional-character poles are a different singularity and are not erased by ordinary centering

The ordinary principal pole above comes from the zeta pole at `s-i tau=1`. In a character decomposition, a possible Landau--Page exceptional real character contributes through an `L`-factor with a real zero `beta_0<1`. The reciprocal `L`-factor then produces an exceptional pole at a location shifted from `beta_0` (with the opposite ratio-Mellin shift in the denominator), not at the ordinary zeta principal location `1+i tau`.

Therefore subtracting/centering the ordinary Laurent principal part (P7) cannot algebraically remove an exceptional-character main. The poles have different arithmetic origin and different location. On the aligned H4 branch already isolated in G552/Route232, the exceptional character can be coherent along an affine fiber, so no generic oscillation may be assumed.

Provisional rule:

\[
\boxed{
\text{ordinary principal centering must retain an explicit }M_{exc}^{(\tau)}(C)\text{ term; it cannot be silently centered away.}
}
\tag{P18}
\]

This section intentionally does **not** claim a new exceptional-character asymptotic; it only establishes the no-cancellation/structural separation needed for the audit.

---

## 7. Provisional classification before G567 comparison

1. Exact series (P2), local factor (P3), and coefficient correction (P4): **proved_lemma**.
2. `tau=0` endpoint identity including the atom (P5): **proved_lemma**.
3. Nonzero-twist double pole and exact coefficients (P7)--(P9): **proved_lemma**.
4. Continuous pole collision (P11)--(P13): **proved_lemma**, pointwise/Mellin-kernel continuous; not falsely claimed uniform in the mesoscopic variable `tau log N`.
5. Ordinary-principal density summed against outer `mu(n)` on fixed-positive-power macroscopic `Y`: **literature-dependent proved attachment**, from the classical zero-free/Mertens estimate plus partial summation.
6. `q=Bu` local dependence obstructs that ordinary-principal deletion: **NO**, because the cancellation can be taken fiberwise in `n` and the local factor is bounded.
7. Ordinary centering erases an exceptional-character main: **NO / structurally false**.
8. Full centered ratio-twisted H4 theorem: **OPEN**.
9. Whole H4 / Goldbach: **OPEN**.

The next stage may open G567 only after this file is hashed and made read-only.
