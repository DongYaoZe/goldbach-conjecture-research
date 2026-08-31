# G564 RESULT — exact simultaneous conductor / determinant compatibility transform

Date: 2026-08-31

## Verdict

\[
\boxed{\textbf{POSITIVE STRUCTURAL REDUCTION / NO M1 CLOSURE}}
\]

Route236's primitive-conductor coordinate and Route238/G549's determinant-quotient coordinate are **not intrinsically incompatible**. There is an exact transform which retains both, provided one first partitions the physical packet by the **exact numerator gcd** and only then performs the primitive-conductor decomposition followed by periodic Poisson.

The decisive new fact is that on the determinant top face, the primitive-conductor pieces form an **exact positive partition of unity**. If the descended physical modulus is
\[
m=q/g,
\]
its primitive conductor is `d`, and the inducing cofactor is
\[
S=m/d,
\]
then the conductor weight on the determinant top face is
\[
\boxed{
w_m(d)=\frac{d\phi^*(d)}{\phi(m)^2},
\qquad
w_m(d)\ge0,
\qquad
\sum_{d\mid m}w_m(d)=1.
}
\tag{564.1}
\]
Moreover
\[
\boxed{
w_m(d)\ll S^{-2}N^{o(1)}.}
\tag{564.2}
\]

Consequently on the principal determinant block `g=1`, with `|r|~R`,
\[
\boxed{
\mathfrak D^{top}_{R,S}
\ll
HQR\,S^{-2}N^{o(1)}.
}
\tag{564.3}
\]
Thus if
\[
R=QK^{-\sigma},
\qquad S=K^{\rho},
\]
then
\[
\boxed{
\frac{\mathfrak D^{top}_{R,S}}{Q^2H}
\ll
K^{-(\sigma+2\rho)}N^{o(1)}.
}
\tag{564.4}
\]
Every fixed-power sector with `sigma+2rho>0` is therefore automatically subcritical.

The fixed-power-critical determinant survivor is sharpened to
\[
\boxed{
R=QK^{-o(1)},
\qquad
(q/d)=K^{o(1)},
}
\tag{564.5}
\]
so the remaining hard determinant packet is simultaneously **high quotient and near-full primitive conductor**.

This does not close M1. The prime-modulus/full-conductor family has weight `1+o(1)` and survives, so G549's short affine/determinant cancellation problem remains genuinely live. Binary Goldbach remains OPEN.

---

## 1. Exact transform

Let the physical squarefree modulus be `q`. Preserve the nonunit numerator layers by taking the exact gcd
\[
g=(h,q),
\qquad q=gm,
\qquad h=gh_0.
\]
Then
\[
(g,m)=1,
\qquad
(h_0,m)=1,
\]
and the reciprocal phase descends exactly to
\[
 e_m(Nh_0\bar u),
\qquad u=pt_1t_2.
\]

Now write
\[
m=ds,
\]
where `d` is a primitive conductor and `s=m/d` the inducing cofactor. For a primitive character `psi mod d`, let `chi_{psi,s}` be the character induced to `m`.

Define the conductor-`d` component
\[
F_{g;m,d}(x;u)
=
\frac{\mu(q)}{\phi(m)}
\sum_{\psi\bmod d}^{*}
\tau_m(\chi_{\psi,s})
\overline{\chi_{\psi,s}(Nx)}\chi_{\psi,s}(u).
\]
Using the G545-audited induced Gauss identity
\[
\tau_m(\chi_{\psi,s})
=
\mu(s)\psi(s)\tau_d(\psi),
\]
one obtains the periodic Fourier transform
\[
\boxed{
\widehat F_{g;m,d}(\ell;u)
=
\mu(g)\mu(d)
\frac{d\,c_s(\ell)}{\phi(m)}
\Pi_d(u\ell\bar N),
}
\tag{564.6}
\]
where
\[
\Pi_d(C):=
\sum_{\psi\bmod d}^{*}\psi(C)
\]
and `c_s` is the Ramanujan sum.

Smooth periodic Poisson gives
\[
\sum_{h_0}F_{g;m,d}(h_0;u)W(gh_0/H)
=
\frac{H}{gm}
\sum_{\ell}
\widehat W^{\sharp}\!\left(\frac{H\ell}{gm}\right)
\widehat F_{g;m,d}(\ell;u).
\tag{564.7}
\]
Since `gm=q~Q`, the dual length remains
\[
|\ell|\asymp Q/H
\]
uniformly across numerator-gcd layers.

This already retains, without duplication,
\[
(g,m,d,s,\ell).
\]

---

## 2. Exact conductor/Ramanujan compatibility identity

For squarefree `m`, put
\[
C\equiv u\ell\bar N\pmod m.
\]
Then
\[
\boxed{
\sum_{d\mid m}
\mu(d)d\,c_{m/d}(C)\Pi_d(C)
=
\mu(m)\phi(m)c_m(C-1).
}
\tag{564.8}
\]

This identity is multiplicative. At one prime `p|m`, the two conductor states are:

- `p` lies in the inducing cofactor: local term `c_p(C)`;
- `p` lies in the primitive conductor: local term `-p Pi_p(C)`.

Their sum is exactly
\[
-(p-1)c_p(C-1).
\]
Hence (564.8) follows prime by prime.

Equation (564.8) proves that (564.6) is not an unrelated transform: summing the primitive-conductor coordinate reconstructs exactly the Ramanujan/Fourier side of the physical exact-gcd packet.

`checker.py` verifies this identity exactly on all residue classes, including nonunits, over many squarefree moduli.

---

## 3. Determinant top face

The determinant top face is
\[
\boxed{m\mid u\ell-N.}
\tag{564.9}
\]
Then `C=1 mod m`, and because `(N,m)=1`, both `u` and `ell` are units modulo `m`. Thus all inducing-cofactor inverse/coprimality masks are automatically satisfied on this face.

On (564.9),
\[
c_s(\ell)=\mu(s),
\qquad
\Pi_d(1)=\phi^*(d).
\]
Hence one conductor contributes
\[
\widehat F^{top}_{g;m,d}
=
\mu(q)\frac{d\phi^*(d)}{\phi(m)}.
\tag{564.10}
\]

The identity
\[
\boxed{
\sum_{d\mid m}d\phi^*(d)=\phi(m)^2
}
\tag{564.11}
\]
is multiplicative, since locally
\[
1+p(p-2)=(p-1)^2.
\]
Dividing (564.10) by the full top-face coefficient therefore gives exactly (564.1).

This is the crucial legality point: **selecting a primitive conductor on the determinant top face is not an illegal post-hoc intersection.** It is an exact positive one-count refinement of that top face.

The positivity is special to the top face. Away from `C=1`, different conductor states have opposite signs and their cancellation is essential. No whole-packet `S^{-2}` claim is made.

---

## 4. Recover `r`

From (564.9), set
\[
a=\ell t_2,
\qquad
b=pt_1,
\qquad
r=\frac{ab-N}{m}.
\]
Then
\[
\boxed{ab-mr=N.}
\tag{564.12}
\]
with
\[
a\asymp Q/K,
\qquad
b\asymp QK.
\]

For `g=1`, `m=q~Q`, so (564.12) is exactly the Route238/G549 determinant quotient.

For a nonunit numerator layer `g>1`,
\[
m=q/g\asymp Q/g,
\]
and the same transform gives the descended determinant rectangle
\[
ab-mr=N,
\qquad |r|\ll Qg,
\]
matching the G514 gcd-descended geometry. Thus nonunit numerator layers are preserved rather than discarded.

The dual zero `ell=0` cannot occur on (564.9) for `m>1`, since `(N,m)=1`. The `r=0` face again forces `ab=N` and is the already-small fixed-target divisor face.

---

## 5. Inducing-cofactor suppression

Let
\[
S=m/d.
\]
Since `m= dS` is squarefree and coprime across factors,
\[
\phi(m)=\phi(d)\phi(S).
\]
Therefore
\[
\begin{aligned}
w_m(d)
&=
\frac{d\phi^*(d)}{\phi(d)^2}
\frac1{\phi(S)^2}\\
&\le
\frac1{\phi(S)^2}
\ll S^{-2}N^{o(1)}.
\end{aligned}
\tag{564.13}
\]
The number of divisor choices is only `N^{o(1)}`, so a dyadic inducing-cofactor family `S~S_0` has total weight
\[
\boxed{
\sum_{m/d\asymp S_0}w_m(d)
\ll S_0^{-2}N^{o(1)}.
}
\tag{564.14}
\]

This suppression uses no cancellation in `mu(q)`, no target average, and no determinant theorem.

---

## 6. Combine with Route238 quotient counting

On the principal `g=1` determinant top face, Route238 gives at power scale
\[
\mathfrak D_R(N)
\ll HQRN^{o(1)}.
\]
The exact-gcd Fourier normalization contributes an extra factor `phi(q)/q<=1`, and the conductor weight (564.1) is scalar and nonnegative. Hence
\[
\boxed{
\mathfrak D^{top}_{R,S}(N)
\ll
HQR\,S^{-2}N^{o(1)}.
}
\tag{564.15}
\]

Writing
\[
R=QK^{-\sigma},
\qquad
S=K^{\rho},
\]
produces
\[
\boxed{
\mathfrak D^{top}_{R,S}(N)
\ll
Q^2H K^{-(\sigma+2\rho)}N^{o(1)}.
}
\tag{564.16}
\]

Therefore every fixed-power cell with
\[
\boxed{\sigma+2\rho>0}
\]
is subcritical.

The only fixed-power-critical top determinant collar is (564.5):
\[
R=QK^{-o(1)},
\qquad
S=K^{o(1)}.
\]

In words: the determinant survivor must be simultaneously **high-quotient** and **almost primitively full-conductor**.

---

## 7. Relation to Route236

Route236's conductor frontier is
\[
D_{lin}=(Q/H)^{2/3}.
\]
On an exact numerator-gcd layer, material support gives `g<=H N^{o(1)}`, hence
\[
m=q/g\gg Q/H\,N^{-o(1)}.
\]
For the determinant survivor `d=m/S` with `S=K^{o(1)}`,
\[
\frac d{D_{lin}}
\gg
\frac{(Q/H)^{1/3}}{K^{o(1)}}.
\]
Thus on every compact fixed-power M1 cell the compatible hard determinant survivor lies a fixed positive power **above** the old Route236 frontier.

So the old low-primitive-conductor obstruction and the new high-quotient obstruction do not overlap in the genuinely hard joint coordinate. The simultaneous transform explains this rather than merely asserting that the two routes occur at different stages.

---

## 8. Guardrails and layers

- **Physical sign:** `mu(q)` remains common to all conductor weights on the determinant top face. The partition weights are nonnegative.
- **Inducing masks:** `(u,S)=1` and corresponding inverse conditions are automatic from `m|u ell-N` and `(N,m)=1`.
- **Nonunit numerator:** exact `g=(h,q)` is retained before conductor decomposition; the transform applies to descended `m=q/g`.
- **Principal conductor:** `d=1` has weight `1/phi(m)^2`, so it is tiny on the determinant top face.
- **Prime powers / conductor 4:** absent because the physical and descended moduli are squarefree; primitive conductors divide the squarefree descended modulus.
- **Prime 2:** `phi^*(d)=0` if `2|d`; the partition automatically places the factor `2` in the inducing cofactor.
- **Dual zero:** absent on the determinant top face.
- **`r=0`:** fixed-target divisor face, already negligible.
- **Off-top Ramanujan faces:** retained in the exact transform but do not enjoy the positive partition or the `S^{-2}` gain. They remain under the existing Route236/G514 bookkeeping.
- **Family count:** conductor divisors and gcd divisor families are divisor-function sized, `N^{o(1)}`; no polynomial restoration is hidden.
- **Target:** fixed adversarial `N` throughout; no target averaging.

---

## 9. Hostile prime-modulus check

For a prime descended modulus `m=p`,
\[
w_p(1)=\frac1{(p-1)^2},
\qquad
w_p(p)=\frac{p(p-2)}{(p-1)^2}=1+O(p^{-2}).
\]
Thus the full primitive conductor carries essentially the entire determinant top mass.

This is the expected hard case. The new transform therefore does not create an artificial global saving. The prime-modulus, full-conductor, high-quotient G549 affine packet remains.

---

## 10. Exact checker

`outputs/G564/checker.py` currently reports:

```text
G564 joint Fourier identity unit cases: PASS
G564 determinant conductor-weight cases: PASS
positive partition of unity and S^-2 envelope: PASS
joint R/S exponent ledger and D_lin separation: PASS
```

The checker verifies tens of thousands of exact integer identities; an additional hostile run verified (564.8) on nonunit dual residue classes as well.

---

## 11. Parent-facing conclusion

G564 provides the compatibility theorem requested by Route236/238:

\[
\boxed{
\text{exact gcd descent}
\to
\text{primitive conductor }d
\to
\text{periodic Fourier/Poisson}
\to
\text{determinant top face }r
}
\]

with an exact positive conductor partition (564.1).

The new automatic deletion is
\[
\boxed{
\mathfrak D^{top}_{R,S}
\ll
HQR S^{-2}N^{o(1)},
}
\]
so every fixed-power proper inducing cofactor is harmless on the determinant face. The live determinant obstruction is narrowed from merely
\[
R=QK^{-o(1)}
\]
to
\[
\boxed{
R=QK^{-o(1)},
\qquad
(q/d)=K^{o(1)}.
}
\]

This is a genuine structural advance but not an M1 closure. The near-full/full-conductor high-quotient affine correlation still requires new cancellation, exactly as exposed by G549.

\[
\boxed{\text{M1 OPEN. Binary Goldbach OPEN.}}
\]
