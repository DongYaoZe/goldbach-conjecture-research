# G620 blind PROVISIONAL — fully aligned H4 outer exceptional pole

Blind freeze time: 2026-08-31, before reading `outputs/G613`, Route282, Route286, or any synthesis derived from them.

Status: **proved structural lemma from hostile-certified Route261/279 inputs + elementary local character algebra; bare Dirichlet-pole statement only. H4 and Goldbach remain OPEN.**

## 1. Starting point and notation

Fix one physical heavy-H4 outer row as in hostile-certified Route261:

\[
q=Bu=ga,\qquad C=gc,\qquad g=(Bu,C),\qquad (a,c)=1,
\]

and write the primitive-collapse factor as

\[
1_{\mu^2(g)=1}1_{(M,g)=1}\mu(g)g^{-i\tau},\qquad M=c-an.
\]

The physical outer coefficient also contains `mu(u)`. Route279 supplies the possible primitive real exceptional character `chi` of conductor

\[
q_0=2^\nu q_{\rm odd},\qquad \nu\in\{0,2,3\},
\]

with simple real zero `beta_0`, and the hostile-certified full-alignment condition

\[
Q_*:=\frac{q_0}{(q_0,2)}\mid c
\qquad\Longleftrightarrow\qquad
q_0/(q_0,c)\in\{1,2\}.
\]

The conductor classification used below is also elementary from the local classification of primitive real characters: `q_odd` is odd squarefree; the primitive 2-parts are none, `chi_4`, or one of the two primitive real characters modulo 8. For the exceptional-zero simplicity input, Bordignon, *Explicit bounds on exceptional zeroes of Dirichlet L-functions*, arXiv:1809.05226v2, Introduction/Theorem 1.1, records the standard zero-free-region statement that the possible exceptional zero is real and simple and belongs to a nonprincipal real character. Route279 already takes this as a certified input.

## 2. Exact exceptional phase on the fully aligned branch

Because `Q_*|c` and `(a,c)=1`, one has `(a,q_0)=1`. For every `n` with `chi(n) != 0`, the same-character phase satisfies

\[
\boxed{\chi(c-an)=\eta_\chi(c)\,\chi(a)\chi(n)},
\]

where `eta_chi(c)` is a nonzero sign depending only on the finite target-sharing 2-adic data and on `chi`.

For the odd conductor part this is immediate because `q_odd|c`:

\[
\chi_{\rm odd}(c-an)=\chi_{\rm odd}(-1)\chi_{\rm odd}(a)\chi_{\rm odd}(n).
\]

The primitive 2-adic table is exact. With odd `a,n`:

- `nu=0`: no 2-adic factor;
- `nu=2`, local character `chi_4`, and `v_2(c)>=1`:
  \[
  \chi_4(c-an)=
  \begin{cases}
  -\chi_4(a)\chi_4(n),&c\equiv0\pmod4,\\
  +\chi_4(a)\chi_4(n),&c\equiv2\pmod4;
  \end{cases}
  \]
- `nu=3`, `v_2(c)>=2`:
  for `chi_8=(2/\cdot)`, the sign is `+` for `c=0 mod 8` and `-` for `c=4 mod 8`; for `chi_{-8}=(-2/\cdot)`, the signs are respectively `-` and `+`.

A finite exhaustive residue check modulo 4 and 8 was run independently and returned exactly these singleton sign tables.

Thus the only moving dependence of the exceptional phase on the physical outer variable `u` is through `chi(a)=chi(Bu/g)`.

## 3. Finite target-sharing split of the physical coefficient

Set

\[
S=\operatorname{rad}(BCq_0).
\]

On the physical `mu(u)` support, `u` is squarefree. Freeze

\[
t=(u,S),\qquad u=t v,\qquad (v,S)=1.
\]

Since `v` is coprime to `C`,

\[
g=(Btv,C)=g_t:=(Bt,C),
\]

so all `g`, squarefree-g, full-alignment, 2-adic, and target-sharing information is finite and frozen in `t`. Put

\[
a_t=\frac{Bt}{g_t},\qquad c_t=\frac C{g_t}.
\]

Then

\[
a=a_t v,
\]

and on an admissible fully aligned `t`-row one has `(a_t,q_0)=1`. Therefore

\[
\chi(a)=\chi(a_t)\chi(v),\qquad \mu(u)=\mu(t)\mu(v).
\]

Including the physical primitive-collapse sign and the exact exceptional phase gives

\[
\boxed{
\mu(u)\mu(g)g^{-i\tau}\,\frac{\chi(c-an)}{\chi(n)}
=K_t(\tau)\,\mu(v)\chi(v),
}
\]

with

\[
\boxed{
K_t(\tau)=\eta_\chi(c_t)\,\mu(t)\mu(g_t)g_t^{-i\tau}\chi(a_t).
}
\]

For every admissible row, `K_t(tau)` is nonzero and has modulus 1. This is the requested exact finite-target-sharing/moving-direction factorization. No positive norm or Cauchy step is used; the physical Möbius signs remain present exactly once.

## 4. Bare Dirichlet series and the exceptional pole

For each frozen admissible `t`, the moving bare coefficient has Dirichlet series, initially for `Re(s)>1`,

\[
\begin{aligned}
F_t(s)
&=K_t(\tau)\sum_{(v,S)=1}\frac{\mu(v)\chi(v)}{v^s}\\
&=K_t(\tau)\prod_{p\nmid S}(1-\chi(p)p^{-s})\\
&=\boxed{
\frac{K_t(\tau)E_S(s)}{L(s,\chi)},
}
\end{aligned}
\]

where

\[
E_S(s)=\prod_{p\mid S}(1-\chi(p)p^{-s})^{-1}.
\]

At the simple exceptional zero `beta_0`, every local denominator in `E_S(beta_0)` is nonzero because `beta_0>0` and `|chi(p)p^{-beta_0}|<1` whenever `chi(p)=+-1`, while conductor primes have `chi(p)=0`. Hence

\[
\boxed{E_S(\beta_0)\ne0.}
\]

Since also `K_t(tau) != 0` and `L'(beta_0,chi) != 0`, the meromorphic continuation has a genuine simple pole

\[
\boxed{
\operatorname*{Res}_{s=\beta_0}F_t(s)
=\frac{K_t(\tau)E_S(\beta_0)}{L'(\beta_0,\chi)}\ne0.
}
\]

So the physical outer Möbius sign does **not** generically erase the exceptional mode: after the exact finite split, its moving direction is precisely `mu(v)chi(v)`, whose bare series carries the reciprocal exceptional pole.

## 5. Exact local empty-row classification

Fix a prime `p` and write

\[
b=v_p(B),\qquad d=v_p(C),\qquad e=v_p(u)\in\{0,1\}
\]

on `mu(u)` support. Then

\[
h:=v_p(g)=\min(b+e,d),\quad
\alpha:=v_p(a)=b+e-h,\quad
\gamma:=v_p(c)=d-h.
\]

### 5.1 Physical `mu(u)` and squarefree-`g` zeros

- If `v_p(u)>=2` for any `p`, the physical `mu(u)` coefficient is zero.
- Route261's `mu^2(g)` condition is exactly
  \[
  \boxed{h\le1\ \text{for every }p.}
  \]
  Equivalently a row is squarefree-g empty at `p` iff
  \[
  \boxed{d\ge2\ \text{and}\ b+e\ge2.}
  \]
  Thus for `d>=2`: `b>=2` is always empty; `b=1,e=1` is empty; `b=1,e=0` and `b=0` are allowed at this gate. If `d<=1`, this gate never creates a local zero.

### 5.2 Exact `(M,g)=1` zero when `h=1`

For `M=c-an`, a prime `p|g` kills the primitive-collapse term exactly when `p|M`. Under `h=1` the possibilities are:

1. `d>=2`. Squarefree-g then forces `b+e=1`, hence `alpha=0`, `gamma=d-1>=1`, and
   \[
   M\equiv-a n\pmod p.
   \]
   Therefore
   \[
   \boxed{p|M\iff p|n.}
   \]
2. `d=1` and `b+e>=2`. Then `gamma=0`, `alpha>=1`, so
   \[
   M\equiv c\not\equiv0\pmod p;
   \]
   there is no `(M,g)` zero at this prime.
3. `d=1` and `b+e=1`. Then `alpha=gamma=0`, so `a,c` are units mod `p` and
   \[
   \boxed{p|M\iff n\equiv c\bar a\pmod p.}
   \]

A finite diagnostic check for `p=2,3,5,7` and all valuation patterns above returned no mismatch.

These `(M,g)` conditions are finite local constraints but can still couple the moving `v` residue to the inner `n`; they are one reason the bare pole lemma below cannot be promoted directly to a localized H4 asymptotic.

### 5.3 Fully aligned exceptional-mode emptiness

Let

\[
\lambda_p=v_p(Q_*),\qquad Q_*=q_0/(q_0,2).
\]

The fully aligned same-character mode exists locally only if

\[
\boxed{d-h\ge\lambda_p\quad\text{for every }p|Q_*.}
\]

If this fails for one conductor prime, the fully aligned exceptional mode is exactly absent.

For odd `p|q_0`, `lambda_p=1`. Hence:

- if `v_p(C)=1`, full alignment forces `h=0`, so `p` divides neither `B` nor `u`;
- if `v_p(C)>=2`, `h=1` is allowed only with the squarefree condition `b+e=1`;
- `b>=2` is impossible on the fully aligned branch.

At `p=2` when `nu=2` or `3`, `lambda_2=nu-1`. Thus:

- `h=0` requires `v_2(C)>=nu-1` and forces `v_2(B)+v_2(u)=0`;
- `h=1` requires `v_2(C)>=nu` and forces `v_2(B)+v_2(u)=1`;
- larger `h` is squarefree-g empty.

Because `c` then contains every prime dividing `q_0` and `(a,c)=1`, the aligned row automatically has `(a,q_0)=1`, so `chi(a)` is never zero there. The exceptional phase itself vanishes on inner terms with `(n,q_0)>1` because `chi(n)=0`.

## 6. What is *not* proved

This provisional result is deliberately limited.

The identity

\[
F_t(s)=K_t(\tau)E_S(s)/L(s,\chi)
\]

is a **bare coefficient Dirichlet-series pole lemma**. It does not provide a Perron contour shift or an asymptotic for the actual localized H4 outer sum. The physical H4 packet still contains, among other things:

- the `(M,g)=1` finite congruence constraints, which can couple `v` and the inner `n`;
- smooth dyadic/factor/ratio localizers and the actual `m=C-Bun` support;
- the inner exceptional projector residue at its own shifted pole;
- finite `t`-row recombination, where one may not silently discard target-sharing pieces;
- the fixed adversarial target and no target averaging.

Therefore **no whole-H4 cancellation theorem or asymptotic is claimed**. The result shows only that the outer physical Möbius coefficient contains a genuine reciprocal-`L` exceptional pole direction and hence cannot be dismissed by generic Möbius cancellation.

Goldbach remains OPEN.
