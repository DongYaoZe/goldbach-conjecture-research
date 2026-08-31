# G630 RESULT — direct H4 exceptional `r_g=2` matched-pole attack

Date: 2026-08-31
Durable child: `goldbach-g630-260831`

## Verdict

**STRUCTURAL ADVANCE + STRONG ALGEBRAIC NO-GO; THE PHYSICAL EXCEPTIONAL MAIN REMAINS OPEN. Goldbach remains OPEN.**

G630 attacks the repaired Route279 exceptional branch that was not covered by the fully aligned `q0|c` analysis of Route282/G613. The main conclusions are:

1. The repaired `r_g=2` branch has a **sharp exact 2-adic support classification**. If the exceptional conductor is
   \[
   q_0=2^\nu q_{\rm odd},\qquad \nu\in\{2,3\},
   \]
   then a primitive H4 `r_g=2` row can exist only when
   \[
   \boxed{v_2(C)\in\{\nu-1,\nu\}.}
   \]
   All other target 2-adic states are deleted identically before analysis.
2. On every surviving `r_g=2` unit row the primitive 2-adic character factor is not small and does not vanish. It is exactly
   \[
   \boxed{\kappa(a,c;q_0)=-\chi(-a).}
   \]
   Thus the half-aligned conductor contributes a **unit sign**, not a density loss.
3. The same unit row is completely compatible with the primitive H4 support: `n` is odd, `M=c-an` is automatically odd, and the `2`-part of `(M,g)=1` is automatic. Hence no hidden 2-adic incompatibility kills the surviving core.
4. After splitting the physical outer squarefree variable as `u=hv`, with `h` supported on target primes and `(v,C)=1`, the entire **bare** `r_g=2` outer arithmetic coefficient factors exactly as
   \[
   A_{2,\tau}(h)\,\mu(v)\chi(v).
   \]
   Consequently its Dirichlet series is
   \[
   \boxed{F_{2,\tau}(s)=\frac{E_{2,\tau}(s)}{L(s,\chi)},}
   \]
   where `E_{2,tau}` is a finite target Euler factor and
   \[
   \boxed{E_{2,\tau}(\beta_0)\ne0}
   \]
   on every nonempty `r_g=2` branch. Thus the physical `mu(u)mu(g)` signs do **not** algebraically erase the exceptional pole.
5. In the only natural state where `r_g=1` and `r_g=2` can be paired by toggling the factor `2`, namely `v_2(C)=nu` and `B` odd, the exact local outer factor is
   \[
   \boxed{1-2^{-s-i\tau}.}
   \]
   At `s=beta_0` this is nonzero for every real `tau`, since `2^{-beta_0}<1`. Therefore even **combining the repaired `r_g=2` collar with the previously studied fully aligned face does not produce an exact pole cancellation at the bare arithmetic level**.
6. G630 writes the mandatory fully localized projector/outer-`n` matched-residue functional, including the physical `mu(u)mu(g)g^{-i tau}` sign, exact 2-adic sign, `(M,g)=1` mask, actual `tau` kernel, and endpoint support. The periodic `(M,g)=1` mask itself has an explicit nonzero same-pole local factor and therefore also does not give a hidden deletion.
7. What remains is a genuinely weighted **third exceptional-pole problem** in the target-coprime `v` variable. The physical factor/ratio kernel and endpoints make its residue density depend on `h,v,tau`; G630 does not have a source-legal theorem giving the complete third-pole asymptotic with arbitrary-log remainder, nor an exact identity forcing the resulting finite-`h` / `tau` integral to cancel.

So G630 substantially narrows the exceptional branch but does **not** delete it. A theorem controlling only the nonexceptional centered H4 remainder remains insufficient.

---

## 1. Certified starting coordinate

Work on one fixed adversarial H4 state. Put

\[
q=Bu=ga,\qquad C=gc,\qquad M=c-an,
\qquad g=(Bu,C),\qquad (a,c)=1.
\tag{630.1}
\]

Route261 gives the exact all-`tau` primitive collapse

\[
\boxed{
\mathcal P_{Bu}^{(\tau)}(gM)
=
1_{\mu^2(g)=1}1_{(M,g)=1}
\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M).
}
\tag{630.2}
\]

The physical outer coefficient therefore contains

\[
\boxed{\mu(u)\mu(g)g^{-i\tau}\mu(n)}
\tag{630.3}
\]

before any positive norm is taken. G630 never reuses one of these signs after it has been spent.

For the possible primitive real exceptional character `chi` of conductor `q0`, with simple real zero `beta0`, the exact character transform of the primitive ratio projector is

\[
\boxed{
\sum_{M\ge1}
\frac{\chi(M)\mathcal P_1^{(\tau)}(M)}{M^s}
=-\frac{L'(s-i\tau,\chi)}{L(s+i\tau,\chi)}.
}
\tag{630.4}
\]

Hence the projector exceptional pole is at

\[
s=\beta_0-i\tau
\]

with residue

\[
\boxed{
\rho_{\rm proj}(\tau)
=-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}.
}
\tag{630.5}
\]

The outer Möbius-character sequence has

\[
\boxed{
\sum_{n\ge1}\frac{\mu(n)\chi(n)}{n^s}
=\frac1{L(s,\chi)},
}
\tag{630.6}
\]

so the same exceptional zero gives residue

\[
\boxed{\rho_n=\frac1{L'(\beta_0,\chi)}.}
\tag{630.7}
\]

These identities are coefficientwise/Dirichlet-series algebra. The existence and simplicity of the possible real zero in the inherited exceptional window are supported directly by the KMT primary source; Guo's primary source gives one globally consistent possible conductor over the relevant KMT family.

---

## 2. Exact repaired coherent condition

Write

\[
q_0=2^\nu q_{\rm odd},
\qquad \nu\in\{0,2,3\},
\qquad q_{\rm odd}\ \text{odd squarefree}.
\tag{630.8}
\]

The hostile Route279 repair, independently checked in G610/G611, says that the same-character Fourier coefficient can survive exactly on

\[
\boxed{
q_0/(q_0,2)\mid c,
}
\tag{630.9}
\]

or equivalently

\[
\boxed{
r_g:=\frac{q_0}{(q_0,c)}\in\{1,2\}.}
\tag{630.10}
\]

G630 studies the second value.

If `r_g=2`, then `q0` must be even; hence

\[
\boxed{\nu\in\{2,3\}.}
\tag{630.11}
\]

All odd conductor primes divide `c`; the only missing conductor factor is one factor of `2`.

---

## 3. New sharp 2-adic classification of `r_g=2`

Set

\[
t=v_2(Bu),\qquad C_2=v_2(C).
\tag{630.12}
\]

Since

\[
g=(Bu,C),
\]

we have

\[
v_2(g)=\min(t,C_2),
\qquad
v_2(c)=C_2-v_2(g).
\tag{630.13}
\]

The condition `r_g=2` is exactly

\[
\boxed{v_2(c)=\nu-1.}
\tag{630.14}
\]

Because `nu-1>=1`, `c` is even. Since `(a,c)=1`, `a=Bu/g` must be odd. Therefore `t<C_2`, so

\[
v_2(g)=t.
\]

Combining with (630.14),

\[
\boxed{t=C_2-(\nu-1).}
\tag{630.15}
\]

Primitive collapse (630.2) requires `g` squarefree, so

\[
t=v_2(g)\le1.
\tag{630.16}
\]

Thus:

\[
\boxed{
\text{a primitive }r_g=2\text{ row can exist only if }
C_2\in\{\nu-1,\nu\}.
}
\tag{630.17}
\]

More precisely:

### Case A: `v2(C)=nu-1`

Then (630.15) gives

\[
v_2(Bu)=0.
\]

Hence

\[
\boxed{B\text{ odd},\quad u\text{ odd}.}
\tag{630.18}
\]

There is no fully aligned `r_g=1` partner obtained merely by toggling `u`: the target itself has only `nu-1` powers of `2` after any odd gcd extraction.

### Case B: `v2(C)=nu`

Then

\[
v_2(Bu)=1.
\]

On nonzero `mu(u)` support this means exactly one physical factor `2` occurs in `Bu`:

\[
\boxed{
(B\text{ odd},\ u\text{ even})
\quad\text{or}\quad
(v_2(B)=1,\ u\text{ odd}).
}
\tag{630.19}
\]

If `v2(B)>=2`, the branch is empty.

### Outside these two cases

If `C_2<nu-1`, the target cannot supply the required half-conductor. If `C_2>=nu+1`, equation (630.15) forces `v2(g)>=2`, contradicting the squarefree support in (630.2). Therefore the branch is identically zero.

This is a **proved exact component deletion**.

---

## 4. No hidden 2-adic incompatibility on the survivors

On the full-conductor exceptional mode, `chi(n)` forces

\[
(n,q_0)=1,
\]

so in particular `n` is odd. On `r_g=2`, `c` is even and `a` is odd. Hence

\[
M=c-an\equiv1\pmod2.
\tag{630.20}
\]

Therefore, even when `2|g`, the condition

\[
(M,g)=1
\]

is automatically satisfied at the prime `2`.

The original factor equation after primitive collapse is

\[
kE'=M.
\tag{630.21}
\]

Thus `k,E'` are also odd on this exceptional unit layer. If `2|g`, the original Möbius factor is `E=gE'`, containing exactly one factor `2`, which is compatible with squarefree `E`; `(k,Bu)=1` is also compatible because `k` is odd.

So the surviving `r_g=2` core is not an artifact that disappears when the original `k,E,n` parity is restored.

**Classification:** exact proved support statement.

---

## 5. Exact 2-adic character factor on `r_g=2`

On the repaired coherent branch one has pointwise

\[
\chi(c-an)=\varepsilon_\chi(a,c)\chi(n).
\tag{630.22}
\]

For conductor `4`, the primary repaired local table gives

\[
\varepsilon_\chi(a,c)
=\chi(-a)(-1)^{c/2}.
\tag{630.23}
\]

For conductor `8`,

\[
\varepsilon_\chi(a,c)
=\chi(-a)(-1)^{c/4}.
\tag{630.24}
\]

On `r_g=2`, `v2(c)=nu-1`, so `c/2` in the conductor-4 case or `c/4` in the conductor-8 case is odd. Hence both formulas reduce to

\[
\boxed{
\varepsilon_\chi(a,c)=-\chi(-a).
}
\tag{630.25}
\]

The same-character multiplicative Fourier coefficient is therefore

\[
\boxed{
\kappa(a,c;q_0)=-\chi(-a),
\qquad |\kappa|=1.
}
\tag{630.26}
\]

All odd local conductor factors are fully aligned and are already contained in `chi(-a)`.

The progression density is still

\[
\frac{q_0}{\phi(q_0)}\kappa(a,c;q_0).
\tag{630.27}
\]

In particular the 2-adic conductor contributes no extra small factor: for either conductor `4` or `8`, the 2-primary contribution to `q0/phi(q0)` is `2`, while the local `kappa` factor is a unit sign.

---

## 6. The physical projector/outer-`n` exceptional functional

The task requires that the actual component localization and endpoints remain visible. To avoid silently replacing one physical factor cell by the completed projector, define

\[
\mathscr W_{\lambda,\tau}(u,x;g)
\tag{630.28}
\]

to be the exact transformed weight of one inherited H4 tensor/cell `lambda` after the legal change `E=gE'` and ratio-Mellin inversion. It includes, without deletion:

- the physical dyadic `u` and `n` windows;
- the `k` and `E` factor-cell windows, with the `E` window rescaled by `g`;
- the actual `m=g(c-ax)`-dependent Fourier/Mellin kernel required by Route278;
- all fixed tensor/logarithmic coefficients;
- the exact one-count orientation coefficient inherited by the H4 component.

Extend this kernel by zero outside the physical interval

\[
\boxed{
I_u=\{x>0:\ c-ax>0\}
\cap\{\text{original }n\text{-window}\}
\cap\{\text{physical factor/product support}\}.
}
\tag{630.29}
\]

Thus the open endpoint `M=c-ax>0` is retained rather than replaced by an infinite affine line.

At `tau=0`, if one invokes the completed-projector formula, its exact endpoint atom is the G552 atom. On the inherited macroscopic heavy bulk G552 proved `m>Bu`, so that atom is absent there. G630 does **not** delete it outside that already-certified size regime.

Now extract only the same-character exceptional projector pole (630.5), retaining the physical `(M,g)=1` condition. Before taking the outer `n` pole, the exceptional direction has the form

\[
\begin{aligned}
\mathcal X_{2,\lambda}^{(\tau)}
={}&\frac{q_0}{\phi(q_0)}\rho_{\rm proj}(\tau)
\sum_{u:\,r_g=2}
\mu(u)\mu(g)g^{-i\tau}\kappa(a,c;q_0)\\
&\times
\sum_n
\mu(n)\chi(n)
1_{(c-an,g)=1}
(c-an)^{\beta_0-i\tau-1}
\mathscr W_{\lambda,\tau}(u,n;g).
\end{aligned}
\tag{630.30}
\]

This formula displays the outer exceptional `mu(n)chi(n)` term explicitly; nonunits of `q0` vanish through `chi(n)` rather than being silently included.

If the `n`-contour is shifted through the same `beta0` pole, the mandatory matched-residue contribution for fixed `u,tau` is

\[
\begin{aligned}
\mathfrak D_{u,\lambda}(\tau)
={}&-\frac{q_0}{\phi(q_0)}
\mu(u)\mu(g)g^{-i\tau}\kappa(a,c;q_0)
\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)^2}\\
&\times \Gamma_{g,a,c}(\beta_0)
\int_{I_u}
 x^{\beta_0-1}(c-ax)^{\beta_0-i\tau-1}
\mathscr W_{\lambda,\tau}(u,x;g)\,dx.
\end{aligned}
\tag{630.31}
\]

Here `Gamma` is the same-pole local factor imposed by the exact `(M,g)=1` mask; it is computed in Section 7 below.

Substituting the repaired `r_g=2` sign (630.26) turns (630.31) into

\[
\boxed{
\begin{aligned}
\mathfrak D_{u,\lambda}^{(r=2)}(\tau)
={}&+\frac{q_0}{\phi(q_0)}
\mu(u)\mu(g)g^{-i\tau}\chi(-a)
\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)^2}\\
&\times\Gamma_{g,a,c}(\beta_0)
\int_{I_u}x^{\beta_0-1}(c-ax)^{\beta_0-i\tau-1}
\mathscr W_{\lambda,\tau}(u,x;g)\,dx.
\end{aligned}
}
\tag{630.32}
\]

The complete pole functional for the physical cell is the actual inverse ratio transform

\[
\boxed{
\mathfrak M_{2,\lambda}
=
\int_{\mathbb R}
\sum_{u:\,r_g=2}
\mathfrak D_{u,\lambda}^{(r=2)}(\tau)
\,\frac{d\tau}{2\pi},
}
\tag{630.33}
\]

with the physical Fourier kernel already inside `mathscr W`.

Route278 permits central/far `tau` deletions only in its certified complete aggregate with the actual kernel and mixed seminorm ledger. G630 therefore does **not** erase an exceptional residue sectorwise merely because `|tau|` is small or large. Any use of the punctured-band theorem must be made after matching its exact scope to the complete aggregate.

Most importantly, (630.31)--(630.33) are the **mandatory residue functionals** if the two exceptional contour shifts are carried out. G630 does not claim that present literature already proves

`physical exceptional contribution = (630.33) + arbitrary-log error`

uniformly over every H4 cell. That remainder theorem is part of the unresolved interface.

---

## 7. The `(M,g)=1` mask does not secretly kill the same pole

This periodic mask was left explicit in G613. On `r_g=2` it can be audited prime by prime at the pole.

For primes `p|g` that also divide `q0`, the mask is automatic on the full-conductor unit layer:

- for odd `p|q0`, `p|c` and `p\nmid an`, so `p\nmid(c-an)`;
- for `p=2`, Section 4 already proved `M` odd.

Thus such primes contribute local factor `1`.

Now let `p|g` but `p\nmid q0`. Necessarily `p>=3`.

### If `p|a`

Then `(a,c)=1` implies `p\nmid c`, so `c-an` is never `0 mod p`. The mask is automatic:

\[
\gamma_p=1.
\tag{630.34}
\]

### If `p\nmid a` and `p|c`

Then `p\nmid(c-an)` is exactly `p\nmid n`. Since the Euler factor of `1/L(s,chi)` at `p` is `1-chi(p)p^{-s}`, the residue multiplier is

\[
\boxed{
\gamma_p(\beta_0)
=\frac1{1-\chi(p)p^{-\beta_0}}.
}
\tag{630.35}
\]

### If `p\nmid ac`

There is one excluded nonzero residue

\[
n\equiv c\bar a\pmod p.
\]

Expanding that residue class in characters modulo `p`, only the principal character modulo `p` can retain the same `chi` exceptional pole. Every nonprincipal twist gives a different primitive character direction and is analytic at `beta0` in the inherited Landau--Page uniqueness window. The principal part yields

\[
\boxed{
\gamma_p(\beta_0)
=1-\frac1{(p-1)(1-\chi(p)p^{-\beta_0})}.
}
\tag{630.36}
\]

Hence

\[
\boxed{
\Gamma_{g,a,c}(\beta_0)
=\prod_{p\mid g,\ p\nmid q_0}\gamma_p(\beta_0).
}
\tag{630.37}
\]

The Guo/KMT exceptional zero lies in a window tending to `1`; in particular for sufficiently large project parameters `beta0>3/4`. Then every factor above is nonzero. For the only delicate sign `chi(p)=+1` in (630.36),

\[
(p-1)(1-p^{-\beta_0})
>(p-1)(1-p^{-3/4})>1
\]

for every `p>=3` (already `3^{3/4}>2`). The other sign is easier.

Therefore

\[
\boxed{\Gamma_{g,a,c}(\beta_0)\ne0.}
\tag{630.38}
\]

So the exact primitive gcd mask changes the exceptional residue by a finite nonzero factor; it does not provide the hoped-for component deletion.

**Classification:** pole-level exact algebra, conditional only on being in the inherited unique near-1 exceptional-zero window; no global H4 remainder estimate is inferred.

---

## 8. Exact `u=hv` factorization on the `r_g=2` branch

Assume the branch is populated. Since `r_g=2`, every prime dividing `q0` divides `C` (at `2` the target contains at least `2^{nu-1}`).

For nonzero `mu(u)`, split uniquely

\[
\boxed{
u=h v,
\qquad h=(u,\operatorname{rad}C),
\qquad h\mid\operatorname{rad}C,
\qquad (v,C)=1.
}
\tag{630.39}
\]

Then

\[
\mu(u)=\mu(h)\mu(v),
\tag{630.40}
\]

and, crucially,

\[
\boxed{
g=(Bhv,C)=(Bh,C)=:g_h,
}
\tag{630.41}
\]

because `(v,C)=1`. Put

\[
a_h=Bh/g_h,
\qquad c_h=C/g_h.
\tag{630.42}
\]

Thus

\[
a=a_hv,\qquad c=c_h.
\]

All conductor primes divide `C`, so `(v,q0)=1`. On the `r_g=2` branch, (630.26) gives

\[
\begin{aligned}
\kappa(a_hv,c_h;q_0)
&=-\chi(-a_hv)\\
&=\boxed{-\chi(-a_h)\chi(v)}.
\end{aligned}
\tag{630.43}
\]

Define the **bare** outer coefficient

\[
\omega_{2,\tau}(u)
:=1_{\mu^2(g)=1}1_{r_g=2}
\mu(u)\mu(g)g^{-i\tau}\kappa(a,c;q_0).
\tag{630.44}
\]

Then (630.40)--(630.43) give exactly

\[
\boxed{
\omega_{2,\tau}(hv)
=A_{2,\tau}(h)\mu(v)\chi(v),
}
\tag{630.45}
\]

where

\[
A_{2,\tau}(h)
=-\mu(h)\mu(g_h)g_h^{-i\tau}\chi(-a_h),
\tag{630.46}
\]

and `h` is restricted only by the finite target-prime support conditions `mu^2(g_h)=1` and `r_{g_h}=2`.

This is the desired independent extension of the G613 outer factorization from the fully aligned face to the repaired half-aligned face.

---

## 9. Bare outer Dirichlet series has a nonzero exceptional pole

For `Re(s)>1`, sum (630.45). The target-coprime moving part is

\[
\sum_{(v,C)=1}\frac{\mu(v)\chi(v)}{v^s}
=
\frac1{L(s,\chi)}
\prod_{p\mid C}(1-\chi(p)p^{-s})^{-1}.
\tag{630.47}
\]

Therefore

\[
\boxed{
F_{2,\tau}(s)
:=\sum_{u\ge1}\frac{\omega_{2,\tau}(u)}{u^s}
=\frac{E_{2,\tau}(s)}{L(s,\chi)},
}
\tag{630.48}
\]

with finite factor

\[
E_{2,\tau}(s)
=
\left(
\sum_{h\in\mathcal H_2}A_{2,\tau}(h)h^{-s}
\right)
\prod_{p\mid C}(1-\chi(p)p^{-s})^{-1}.
\tag{630.49}
\]

Here `H_2` is the finite set of squarefree target-prime divisors giving a populated `r_g=2` state.

### Nonvanishing of the finite factor

The `h`-condition is primewise: `g_h=(Bh,C)` and `r_{g_h}=2` are determined independently by the valuation at each target prime. Thus the finite `h`-sum factors into local polynomials. At each `p|C`, the allowed exponent of `p` in squarefree `h` is a nonempty subset of `{0,1}`.

Every nonzero local coefficient has modulus `1`: the only factors are Möbius signs, quadratic-character signs, and `g_h^{-i tau}`. Therefore each local factor is either

- a single nonzero monomial, or
- a two-term polynomial `zeta_0 + zeta_1 p^{-s}` with `|zeta_0|=|zeta_1|=1`.

At the real point `s=beta0>0`, the two-term case satisfies

\[
|\zeta_0+\zeta_1p^{-\beta_0}|
\ge1-p^{-\beta_0}>0.
\tag{630.50}
\]

The target Euler corrections in (630.49) are also nonzero because `|chi(p)p^{-beta0}|<1` whenever `\chi(p)\ne0`.

Hence

\[
\boxed{E_{2,\tau}(\beta_0)\ne0}
\tag{630.51}
\]

for every real `tau` on every nonempty `r_g=2` branch.

Since the exceptional zero is simple,

\[
F_{2,\tau}(s)
\sim
\frac{E_{2,\tau}(\beta_0)}{L'(\beta_0,\chi)}
\frac1{s-\beta_0}.
\tag{630.52}
\]

Thus:

\[
\boxed{
\text{the surviving physical }\mu(u)\mu(g)\text{ signs do not algebraically cancel the }r_g=2\text{ exceptional direction.}
}
\tag{630.53}
\]

This is an exact structural theorem for the **bare arithmetic outer coefficient**. It is deliberately not promoted to a complete physical H4 asymptotic because the localized density in (630.32) depends on `h,v,tau`.

---

## 10. Exact `r_g=1` / `r_g=2` toggle does not cancel either

There is one especially tempting recombination. Suppose

\[
v_2(C)=\nu,
\qquad B\text{ odd}.
\tag{630.54}
\]

Fix an odd target-coprime squarefree `v`. Compare

\[
u_1=v,
\qquad u_2=2v.
\]

Then the first row is fully aligned (`r_g=1`) and the second is half aligned (`r_g=2`). Their gcds satisfy

\[
g_2=2g_1,
\tag{630.55}
\]

while the primitive slopes are identical:

\[
a_2=a_1.
\tag{630.56}
\]

The two Möbius signs both flip:

\[
\mu(u_2)=-\mu(u_1),
\qquad
\mu(g_2)=-\mu(g_1),
\]

so

\[
\mu(u_2)\mu(g_2)=\mu(u_1)\mu(g_1).
\tag{630.57}
\]

But the repaired local character factor flips once:

\[
\kappa_2=-\kappa_1.
\tag{630.58}
\]

Therefore the bare arithmetic coefficient ratio is

\[
\boxed{
\frac{\omega_2}{\omega_1}=-2^{-i\tau}.
}
\tag{630.59}
\]

After the outer Mellin factor `u^{-s}` is included, the complete local 2-factor is

\[
\boxed{1-2^{-s-i\tau}.}
\tag{630.60}
\]

At the exceptional pole,

\[
|2^{-\beta_0-i\tau}|=2^{-\beta_0}<1,
\]

hence

\[
\boxed{1-2^{-\beta_0-i\tau}\ne0\qquad\text{for every real }\tau.}
\tag{630.61}
\]

This is a stronger no-go than checking `tau=0`: the repaired half-aligned and fully aligned bare outer poles fail to cancel **pointwise throughout the material ratio frequency range**.

Physical localized integrals on the two rows have different primitive target `c` (`c` versus `c/2`) and different rescaled `E` windows, so they are not negatives of one another either. Equation (630.61) rules out an exact arithmetic pole cancellation; it does not rule out a future analytic cancellation after summing the actual weighted `h,v,tau` family.

---

## 11. What a third-pole extraction would have to produce

Insert `u=hv` in the matched-residue formula. For fixed `h`, the primitive data are

\[
g=g_h,
\qquad a=a_hv,
\qquad c=c_h.
\]

After Sections 7--9, the physical double-residue sum has theorem-facing shape

\[
\boxed{
\mathcal E_{2,h}^{(\tau)}
=
B_{h,\tau}
\sum_{\substack{v\asymp X/h\\(v,C)=1}}
\mu(v)\chi(v)\,
\mathcal J_{h,\tau}(v;C),
}
\tag{630.62}
\]

where `B_{h,tau}` is explicit and includes

- `q0/phi(q0)`;
- `mu(h)mu(g_h)g_h^{-i tau}`;
- the repaired `r_g=2` sign `chi(-a_h)`;
- `L'(beta0-2i tau,chi)/L'(beta0,chi)^2`;
- the nonzero periodic gcd factor `Gamma`;

and

\[
\mathcal J_{h,\tau}(v;C)
=
\int_{I_{h,v}}
 x^{\beta_0-1}
(c_h-a_hvx)^{\beta_0-i\tau-1}
\mathscr W_{\lambda,\tau}(hv,x;g_h)\,dx.
\tag{630.63}
\]

The moving coefficient in (630.62) is again exactly the exceptional sequence `mu(v)chi(v)`.

If one had a source-legal Mellin/explicit-formula theorem strong enough to shift this **third** outer transform through `beta0` with arbitrary-log remainder, its pole would contribute another factor

\[
\frac1{L'(\beta_0,\chi)}
\tag{630.64}
\]

and a continuous `v^{beta0-1}` density. Schematically the explicit triple-pole functional is therefore

\[
\boxed{
\begin{aligned}
\mathfrak T_{2,\lambda}
\sim{}&
\frac{q_0}{\phi(q_0)}
\int
\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)^3}\\
&\times
\sum_{h\in\mathcal H_2}
\mathfrak A_{h,\tau}(\beta_0)
\int\!\!\int
v^{\beta_0-1}x^{\beta_0-1}
(c_h-a_hvx)^{\beta_0-i\tau-1}\\
&\hspace{38mm}\times
\mathscr W_{\lambda,\tau}(hv,x;g_h)\,dx\,dv
\,\frac{d\tau}{2\pi},
\end{aligned}
}
\tag{630.65}
\]

where `mathfrak A` contains the exact finite target/gcd factors just listed.

Equation (630.65) is a **residue template**, not a proved current-theorem asymptotic. The missing theorem must justify the third contour shift uniformly in the actual subpower outer range and control every nonexceptional remainder while preserving the physical kernel. The denominator `L'(beta0)^3` also makes clear why simply saying “another Möbius sum cancels” is logically backwards: that outer Möbius direction is itself the next exceptional pole.

---

## 12. Why the three attempted closures fail

### Attempt (i): exact matched-pole recombination

Fails at the arithmetic level.

- `r_g=2` has `kappa=-chi(-a)`, a unit rather than zero.
- The target/gcd masks contribute nonzero local factors.
- The bare outer `u/g` series is `E_2/L` with `E_2(beta0) != 0`.
- When `r_g=1` and `r_g=2` are both present, the exact 2-local factor `1-2^{-beta0-i tau}` never vanishes.

So there is no exact identity annihilating the exceptional pole before physical localization.

### Attempt (ii): explicit main then cancellation across `g/u/tau`

G630 derives the explicit two-pole functional (630.32)--(630.33) and the required third-pole template (630.65). But the finite `h` states carry different

- primitive targets `c_h`;
- slopes `a_h`;
- gcd factors;
- rescaled factor windows;
- endpoint intervals;
- physical ratio-Fourier kernels.

No exact sign involution pairs these densities. The bare `E/L` theorem rules out cancellation that depends only on `mu(u)mu(g)` and conductor arithmetic. A remaining cancellation would have to exploit the **actual analytic weights**, not just the signs.

No such theorem is supplied by the audited Guo/KMT inputs: those sources identify/control the exceptional character in their progression-variance architecture; they do not evaluate the fixed-target triple-pole H4 functional (630.65).

### Attempt (iii): 2-adic incompatibility deletion

Partially succeeds, but only as a classifier.

- All targets outside `v2(C) in {nu-1,nu}` are deleted identically.
- On surviving targets, however, the full-conductor unit layer has `n,M,k,E'` odd and is perfectly compatible with every primitive support condition.
- The exact 2-adic Fourier factor is a nonzero unit.

Thus 2-adic analysis removes a large portion of the state space but **does not remove the live `r_g=2` nucleus**.

---

## 13. Independent finite diagnostic

G630 wrote

`outputs/G630/checker.py`

from scratch. It does not call the Route279/G610 checker.

It uses exact integer/Fraction arithmetic and independently checks:

1. the valuation classification (630.17)--(630.19) over 112 2-adic states;
2. the exact primitive quadratic identity
   \[
   \kappa(a,c;q_0)=-\chi(-a)
   \]
   and the pointwise relation `chi(c-an)=-chi(-a)chi(n)` on 462 conductor/row tests, including conductor `4`, both primitive conductor-`8` characters, and tensor products with odd quadratic characters;
3. the `u=hv` coefficient factorization (630.45) on 3,866 populated physical arithmetic states;
4. the `r_g=1` / `r_g=2` parity-toggle relation (630.55)--(630.59) on 719 states.

Final output:

`G630 EXACT DIAGNOSTICS PASS`

These checks are diagnostic only; the proofs above are the basis of the exact claims.

---

## 14. Primary-source ledger

The following cached primary texts were read directly.

### Guo — exceptional modulus section

`outputs/G610/sources/guo_exceptional_modulus.tex`

SHA-256:

`698796585D87045F8316172C642CB84A9A64A307955113E28CFED85300CDEAD2`.

Used positively only for the inherited organization of one possible global exceptional primitive real conductor across the relevant KMT calls and its induced exceptional-modulus/shift structure. In particular the source explicitly defines the bad set through a condition equivalent to a small residual conductor factor.

### Klurman–Mangerel–Teräväinen — main theorem source

`outputs/G610/sources/kmt_mainthms.tex`

SHA-256:

`48AE4146428EB2B6BCB2C9334FC1744DDE4EB3635893857683980BCB011DEBD6`.

Used positively for the real-character main-term structure and the Möbius statement that moduli induced by one possible exceptional conductor must be retained rather than principal-centered away.

### Klurman–Mangerel–Teräväinen — primary exceptional-zero text

`outputs/G610/sources/kmt_1909.12280.tar`, file `multiplicative.tex`, was read directly with `tar -xOf`. It states the Landau--Page alternative used in the KMT proof: apart from at most one zero in the relevant near-1 window, such a zero must be real and simple and belongs to at most one real nonprincipal primitive character.

`outputs/G610/sources/kmt_linnik.tex` was also read directly; SHA-256

`39C229B951DBD2F4757EA78D6164E0685271BCE75AC703633F4633D89C52131A`.

No external theorem is used to assert the unresolved third-pole cancellation.

---

## 15. Claim classification

| Claim | G630 classification |
|---|---|
| `r_g=2` forces `nu in {2,3}` | **proved exact** |
| primitive `r_g=2` support only for `v2(C) in {nu-1,nu}` | **proved exact** |
| exact parity states (630.18)--(630.19) | **proved exact** |
| surviving unit row has `n,M,k,E'` odd | **proved exact** |
| 2-part of `(M,g)=1` automatic | **proved exact** |
| `kappa(a,c;q0)=-chi(-a)` on `r_g=2` | **proved exact** |
| repaired 2-adic local factor is nonzero unit | **proved exact** |
| `(M,g)=1` same-pole local factor `Gamma` | **proved pole algebra** |
| `Gamma(beta0) != 0` in inherited near-1 exceptional window | **proved / primary-source-dependent window** |
| `u=hv` gives exact bare `A(h) mu(v)chi(v)` | **proved exact** |
| `F_{2,tau}=E_{2,tau}/L(s,chi)` | **proved exact** |
| `E_{2,tau}(beta0) != 0` | **proved exact** |
| bare outer `u/g` signs cancel exceptional pole | **refuted** |
| natural `r=1/r=2` local factor equals `1-2^{-s-i tau}` | **proved exact** in the stated `v2(C)=nu`, `B` odd toggle state |
| exact `r=1/r=2` pole cancellation | **refuted** at bare arithmetic level |
| complete localized two-pole residue functional (630.31)--(630.33) | **exact mandatory residue formula; full remainder theorem open** |
| third-pole template (630.65) | **candidate residue extraction / theorem interface** |
| arbitrary-log control of complete physical exceptional main | **OPEN** |
| whole H4 deletion | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## Bottom line

The repaired Route279 `r_g=2` branch is now much more rigid than before:

\[
\boxed{
\text{most 2-adic target states vanish exactly, but every surviving state carries a genuine unit exceptional character mode.}
}
\]

On that survivor, neither the physical `mu(u)mu(g)` signs, the `(M,g)=1` mask, nor the natural recombination with `r_g=1` removes the exceptional pole. The moving target-coprime outer variable is again `mu(v)chi(v)`, so the exceptional direction **reappears one level farther out**.

The next honest theorem is therefore not a nonexceptional centered H4 estimate. It must extract and control the complete explicit third-pole functional with the actual `h,v,tau` physical kernel and endpoints, or prove a new analytic cancellation among those explicit mains.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
