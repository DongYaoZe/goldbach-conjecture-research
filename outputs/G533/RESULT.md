# G533 RESULT — M1 signed fixed-determinant attack

Date: 2026-08-31  
Durable child: `goldbach-g533-260831`

## Verdict

**PARTIAL POSITIVE REDUCTION / NO M1 CLOSURE.**

G533 obtains two useful new facts from the G514 determinant surface

\[
ab-qr=N,
\qquad
a\asymp Q/K,\ b\asymp QK,\ q\asymp Q,\ |r|\ll Q,
\]

with the exact prime-convolution weights and `mu(q)` retained.

1. The whole low-quotient region
   \[
   \boxed{|r|\le Q/K}
   \]
   is unconditionally `K^{-1}`-subcritical:
   \[
   \boxed{
   \mathfrak D_{|r|\le Q/K}(N)
   \ll Q^2H K^{-1}N^{o(1)}.
   }
   \]
2. Undoing the `a=ell t2` compression reveals a **literal Bettin–Chandee determinant coordinate**
   \[
   \boxed{\ell u-qr=N,\qquad
   \ell\asymp Q/H,\quad u=t_2pt_1\asymp QH,}
   \]
   where `ell,r` are smooth, `mu(q)` is one arbitrary coefficient slot, and the exact three-prime convolution `gamma_u` is the second arbitrary slot. BC Corollary c1 applies, but its printed error misses the critical scale by a fixed positive Q-power everywhere in strict M1.

No full fixed-power K cell is closed. The explicit survivor is

\[
\boxed{Q/K<|r|\ll Q.}
\]

**M1 remains open. Binary Goldbach remains OPEN.**

---

## 1. Exact low-quotient deletion

On a dyadic block `|r|~R`, put `e=(a,r)`. From

\[
ab-qr=N
\]

we have `e|N`. Write `a=e a_0`, `r=e r_0`, `(a_0,r_0)=1`. Then

\[
q r_0\equiv -N/e\pmod{a_0}.
\]

Since `a~Q/K`, the q-family contains at most

\[
O(Q/a_0+1)=O(Ke)
\]

points for fixed `(a,r)`. Summing over the `O((Q/K)/e)` choices of a and `O(R/e)` choices of r gives

\[
\#\{ab-qr=N,\ |r|\sim R\}
\ll
\sum_{e|N}\frac{Q/K}{e}\frac Re Ke
\ll QRN^{o(1)}.
\]

Therefore, with the exact divisor-bounded coefficients and the physical H prefactor,

\[
\boxed{
\mathfrak D_R(N)\ll HQRN^{o(1)}.
}
\tag{1}
\]

The `r=0` face is only `HQ N^{o(1)}` because it forces `ab=N`.

Consequently

\[
R\le Q/K
\quad\Longrightarrow\quad
\mathfrak D_R(N)\ll Q^2H K^{-1}N^{o(1)}.
\tag{2}
\]

More generally, `R<=Q K^{-rho}` gives `K^{-rho}` for any fixed `rho>0` on fixed-power K cells.

At the hostile `K=Q^{1/6}` edge, (2) deletes everything through `R=Q^{5/6}`.

---

## 2. The hard tail is a length-K affine correlation

On `(a,r)=1`, the determinant congruence gives one residue `q_0 mod a`, hence

\[
q=q_0+ja,
\qquad
b=b_0+jr.
\]

Since `q~Q` and `a~Q/K`, the j-family has length `~K`. The surviving `R~Q` block therefore contains

\[
\boxed{
\sum_{j\sim K}
\mu(q_0+ja)\beta(b_0+jr).
}
\tag{3}
\]

A random-scale mean square for (3) would immediately give a `K^{-1/2}` gain. After opening the square, the off-diagonal pairs satisfy

\[
\boxed{q_1b_2-q_2b_1=N(j_1-j_2).}
\tag{4}
\]

Thus dispersion simply produces a short family of signed nearby determinant equations; current positive large-sieve bounds are critical.

---

## 3. Exact Bettin–Chandee map

Before compressing a, write

\[
a=\ell t_2,\qquad b=pt_1,\qquad u=t_2pt_1.
\]

The M1 scale identities give

\[
\ell\asymp Q/H,\qquad
u\asymp QH.
\]

Hence

\[
\boxed{\ell u-qr=N.}
\tag{5}
\]

After the already-certified smooth tensor/Mellin separation:

- `ell` and r occupy the two smooth BC slots;
- q carries `mu(q)`;
- u carries the exact three-prime coefficient `gamma_u`, with
  \[
  \|\gamma\|_2\ll(QH)^{1/2}N^{o(1)}.
  \]

The crucial point is that **K has vanished from the four determinant lengths**. It remains only in the factorization

\[
t_2\sim H/K,\qquad pt_1\sim QK
\]

inside `gamma_u`.

For BC Corollary c1 use

\[
M_1=Q/H,\quad M_2=R,\quad N_1=Q,\quad N_2=QH.
\]

Its aspect parameter is

\[
\mathcal R=Q/R+R/Q,
\]

and the error before the physical H prefactor is

\[
E_{BC}(R)
\ll
\left(Q/R+R/Q\right)^{3/2}
Q^{39/20}H^{11/10}N^{o(1)}.
\tag{6}
\]

Thus

\[
\frac{H E_{BC}(R)}{Q^2H}
\ll
\left(Q/R+R/Q\right)^{3/2}
Q^{-1/20}H^{11/10}N^{o(1)}.
\tag{7}
\]

The R-factor is minimized at `R~Q`. Put `H=Q^upsilon`, where strict M1 has

\[
\frac17<\upsilon<\frac16.
\]

Then the best BC exponent excess is

\[
\Delta_{BC}(\upsilon)
=\frac{22\upsilon-1}{20},
\]

so exactly

\[
\boxed{
\frac3{28}<\Delta_{BC}<\frac2{15}.
}
\tag{8}
\]

Therefore **even the literal, source-legal BC determinant theorem is polynomially too weak everywhere in strict M1**. Smaller R is worse. This negative conclusion uses only the error term, so no BC principal term is discarded.

The absence of K in (7) is structural: BC treats `gamma_u` as an arbitrary L2 coefficient and hence loses its internal factorization, which is the sole remaining source of a possible K-gain.

---

## 4. Other determinant/spectral theorems

- **Guria 2410.10856v2:** exact determinant surface and one arbitrary coefficient plus one prime entry, but there are not enough coefficient slots to retain both `mu(q)` and the remaining exact prime convolution. Fix-and-restore loses a polynomial family. No legal K-range.
- **Ganguly–Guria 2508.14793v3:** very strong smooth unweighted determinant/Kuznetsov error, but no arbitrary Möbius or three-prime coefficient slots; wrong theorem class.
- **Dhanda–Haynes–Prasala 2026:** unweighted isotropic determinant count. Their square-root theorem exhibits a different arithmetic main for prime/prime-square targets, so critical determinant geometry cannot be assumed generically mixed.
- **Blomer–Risager–Shparlinski / current complete-Kloosterman results:** completing the exact signed determinant packet creates the full modulus-dependent Möbius/dual array already diagnosed in G497/G423. Cauchy/Parseval restores critical energy. No literal current theorem accepts the whole array.
- **direct Möbius sign:** prime q has constant `mu(q)=-1`; sign randomness alone cannot be the mechanism. In the affine survivor, the Möbius progression has only K points with `K<=Q^{1/6+o(1)}`, outside standard pointwise short-AP cancellation technology.

---

## 5. Sharpened surviving theorem target

The residual high-quotient theorem should exploit the **factorization** of the u-coefficient:

\[
\boxed{
H\sum_{\substack{\ell u-qr=N\\Q/K<|r|\ll Q}}
 f(\ell)g(r)\mu(q)\gamma_u^{(K)}
\ll Q^2H K^{-\eta}N^{o(1)},
}
\tag{9}
\]

where

\[
\ell\sim Q/H,\quad u\sim QH,\quad q\sim Q,
\]

and `gamma_u^(K)` is the actual three-prime convolution with the factor split

\[
t_2\sim H/K,\qquad pt_1\sim QK.
\]

Equivalently, it is enough to prove a near-random mean square for the affine packet (3). A bound

\[
\sum_{a\sim Q/K}\sum_{r\sim R}
\left|\sum_j\mu(q_0+ja)\beta(b_0+jr)\right|^2
\ll (Q/K)R K^{1-2\eta}N^{o(1)}
\]

would yield the desired `K^{-eta}` after Cauchy.

This is strictly sharper than G514's generic determinant target: G533 has removed the entire low-R region and identified exactly where the K-information resides.

## Bottom line

G533 does **not** delete M1, but it materially narrows the obstruction:

\[
\boxed{
\text{only }Q/K<|r|\ll Q\text{ remains from the determinant quotient.}
}
\]

The remaining theorem must exploit short internal prime factorization / affine K-mixing. Any determinant theorem that sees only an arbitrary `gamma_u` L2 norm loses K and is quantitatively insufficient.

**Goldbach remains OPEN.**


