# G246 RESULT — reciprocal-zeta selector: a simple Mellin zero, an exact selector projection, and a sharp no-go for cancelling the surviving `q=1` face

Date: 2026-08-30  
Durable child: `goldbach-g246-260830`  
Logical session: `s_8d8bff341a96351737a44327`

## Verdict

**[proved_lemma + sharp no-go]** Route118's selector coefficient has substantially more signed structure than the absolute bounds in G243 reveal, but that structure does **not** by itself cancel the surviving fixed-target Type-II obstruction.

Let
\[
L:=\log(3N),\qquad \ell:=\log\log(3N),\qquad R:=\exp(\ell^3),
\]
\[
c_R=b_R*h_R,\qquad b_R(s)=\mu(s)1_{s\le R},\qquad
h_R(h)=1_{P^+(h)\le R}.
\]
Then
\[
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\ s\le R}\mu(s),
\]
and Route118/G243 already gives `c_R(q)=0` for `2<=q<=R`.

G246 proves four new facts.

1. The Dirichlet series
   \[
   C_R(z):=\sum_{q\ge1}\frac{c_R(q)}{q^z}
   =\left(\sum_{s\le R}\frac{\mu(s)}{s^z}\right)
    \prod_{p\le R}(1-p^{-z})^{-1}
   \tag{G246.1}
   \]
   has an **arbitrary-logarithmically small value at `z=1`**:
   \[
   \boxed{C_R(1)=O_A(L^{-A})\quad\text{for every fixed }A.}
   \tag{G246.2}
   \]
   Consequently the entire correction band has harmonic mass
   \[
   \boxed{\sum_{q>R}\frac{c_R(q)}q=-1+O_A(L^{-A}).}
   \tag{G246.3}
   \]
   So for an exactly `1/q`-shaped test, `q=1` really does cancel against `q>R`.

2. This Mellin zero is only **simple**. In fact
   \[
   \boxed{C_R'(1)=e^\gamma\log R\,(1+o(1)),}
   \tag{G246.4}
   \]
   and therefore
   \[
   \boxed{\sum_q\frac{c_R(q)\log q}{q}
   =-e^\gamma\log R\,(1+o(1)).}
   \tag{G246.5}
   \]
   More sharply, for every fixed complex `u` with `Re u>=0`,
   \[
   \boxed{
   C_R\!\left(1+\frac{u}{\log R}\right)
   \longrightarrow
   e^\gamma u\exp\!\left(\int_0^1\frac{e^{-uv}-1}{v}\,dv\right).
   }
   \tag{G246.6}
   \]
   Thus at Mellin distance `asymp 1/log R` from `1`, the transform is already order one. Reciprocal-zeta cancellation is concentrated at the exact zero mode.

3. There is an exact arithmetic identity that is more decisive than the Mellin calculation. Route118 has `nu_R=c_R*mu`, where
   \[
   \nu_R(y)=\mu(y)1_{s_R(y)\le R},\qquad
   s_R(y)=\prod_{p\mid y,\ p\le R}p.
   \]
   Hence for every integer `y`,
   \[
   \boxed{
   \sum_{q\mid y,\ q>1}c_R(q)\mu(y/q)
   =-\mu(y)1_{s_R(y)>R}.
   }
   \tag{G246.7}
   \]
   In particular, if `s_R(y)<=R`, then **every individual term with `q>1` is zero**: if `q|y` is `R`-smooth, then `rad(q)|s_R(y)<=R`, so the Route118 support rule forces `c_R(q)=0`. Therefore on the selector-admitted support, the divisor expansion contains literally only the `q=1` atom.

   The correction band cancels `q=1` exactly on the selector-**excluded** set `s_R(y)>R`; it supplies no same-`y` correction on the selector-**admitted** set. This is a sharp structural no-go for the proposed reciprocal-zeta cancellation mechanism.

4. A genuine class of smooth `q`-tests can nevertheless be controlled. For a fixed integer `J>=2`, choose
   \[
   Q=R\exp(C_{A,J}\log(2R)\log L)=\exp(O_{A,J}(\ell^4)).
   \]
   If `G` is `C^J` on `[0,log Q/L]`, its derivatives are bounded, and
   \[
   G^{(r)}(0)=0\qquad(1\le r<J),
   \]
   then for `J>A+1`,
   \[
   \boxed{
   \sum_{q\le Q}\frac{c_R(q)}q
   G\!\left(\frac{\log q}{L}\right)
   =O_{A,G}(L^{-A}).
   }
   \tag{G246.8}
   \]
   For a general `C^2` test one instead has the first-order response
   \[
   \boxed{
   \sum_{q\le Q}\frac{c_R(q)}q
   G\!\left(\frac{\log q}{L}\right)
   =-e^\gamma G'(0)\frac{\log R}{L}(1+o(1))
   +O_G(\ell^{14}/L^2)+O_A(L^{-A}).
   }
   \tag{G246.9}
   \]
   Thus even in the idealized smooth harmonic model, the first nonconstant `q`-variation already destroys arbitrary-log cancellation unless the test is flat at the origin.

The actual Route118 Type-II kernel is much rougher than (G246.8): after fixing `(d,k)` it contains the divisor spike
\[
1_{q\mid N-dk}\,\mu((N-dk)/q),
\]
and after the Type-I deletion it also contains the moving threshold
\[
1_{\,d/(d,q)>\sqrt{N/q}/(\log(N/q))^B}.
\]
Neither can be replaced by a constant or by a smooth `G(log q/L)` without a new estimate. The first `q`-oscillation defeating reciprocal-zeta cancellation is therefore already the **divisor localization `q|N-dk`**; the gcd-dependent Type-II cutoff is a second, additional discontinuity.

Goldbach remains **OPEN**.

---

## 1. Exact Dirichlet-series factorization

For `Re z>0`, the finite-prime Euler product for `h_R` is absolutely convergent, so convolution gives
\[
\begin{aligned}
C_R(z)
&=\sum_q\frac{(b_R*h_R)(q)}{q^z}\\
&=A_R(z)H_R(z),
\end{aligned}
\tag{1.1}
\]
where
\[
A_R(z):=\sum_{s\le R}\frac{\mu(s)}{s^z},
\qquad
H_R(z):=\prod_{p\le R}(1-p^{-z})^{-1}.
\tag{1.2}
\]
This proves (G246.1).

The support statement is equally exact. If `q>1` and `rad(q)<=R`, every squarefree divisor carrying nonzero Möbius weight lies below the cutoff, so
\[
c_R(q)=\sum_{s\mid q}\mu(s)=0.
\tag{1.3}
\]
Thus
\[
c_R(q)\ne0,\ q>1
\quad\Longrightarrow\quad
P^+(q)\le R,\ \operatorname{rad}(q)>R.
\tag{1.4}
\]

---

## 2. The zero at `z=1` and its first derivative

Let
\[
M(x):=\sum_{n\le x}\mu(n).
\]
The classical zeta zero-free region, in the same Perron/zero-free framework independently checked in the Huang--Li primary source and G106, gives a Mertens estimate of the form
\[
M(x)\ll x e^{-c\sqrt{\log x}}.
\tag{2.1}
\]
Partial summation therefore shows, for each fixed `j`,
\[
A_R^{(j)}(1)
=\left(\frac1\zeta\right)^{(j)}(1)
+O_j\!\left((\log R)^{O_j(1)}e^{-c\sqrt{\log R}}\right).
\tag{2.2}
\]
Since
\[
\frac1{\zeta(z)}=(z-1)+O((z-1)^2),
\]
we obtain
\[
A_R(1)=O((\log R)^{O(1)}e^{-c\sqrt{\log R}}),
\qquad
A_R'(1)=1+O((\log R)^{O(1)}e^{-c\sqrt{\log R}}).
\tag{2.3}
\]

Mertens' product theorem and the PNT give
\[
H_R(1)=\prod_{p\le R}(1-p^{-1})^{-1}
=e^\gamma\log R(1+o(1)),
\tag{2.4}
\]
and
\[
\frac{H_R'(1)}{H_R(1)}
=-\sum_{p\le R}\frac{\log p}{p-1}
=-\log R+O(1).
\tag{2.5}
\]
Consequently
\[
C_R(1)=A_R(1)H_R(1)
\ll (\log R)^{O(1)}e^{-c\sqrt{\log R}}.
\tag{2.6}
\]
At `log R=ell^3`,
\[
e^{-c\sqrt{\log R}}=e^{-c\ell^{3/2}}
\ll_A e^{-A\ell}=L^{-A},
\]
which proves (G246.2).

For the derivative,
\[
C_R'(1)=A_R'(1)H_R(1)+A_R(1)H_R'(1).
\tag{2.7}
\]
The second term is exponentially smaller than `log R`, while the first is (2.4), proving (G246.4).

Since
\[
C_R'(1)=-\sum_q\frac{c_R(q)\log q}{q},
\]
(G246.5) follows. Also `c_R(1)=1` and `c_R(q)=0` for `2<=q<=R`, so (G246.2) gives (G246.3).

This answers the first part of the task sharply: **the Mellin transform has the desired zero, but it is a simple zero with a logarithmically large derivative.**

---

## 3. The `1/log R` Mellin window is already non-small

Fix `u` in a compact subset of `Re u>=0` and put
\[
z_R=1+\frac{u}{\log R}.
\]
From (2.1) and partial summation,
\[
A_R(z_R)
=\frac1{\zeta(z_R)}+o(1/\log R)
=\frac{u}{\log R}+o(1/\log R),
\tag{3.1}
\]
uniformly on such compacta.

For the finite Euler product,
\[
\log\frac{H_R(z_R)}{H_R(1)}
=\sum_{p\le R}\frac{p^{-u/\log R}-1}{p}+o(1).
\tag{3.2}
\]
PNT partial summation, with `v=log p/log R`, gives
\[
\sum_{p\le R}\frac{p^{-u/\log R}-1}{p}
\longrightarrow
\int_0^1\frac{e^{-uv}-1}{v}\,dv.
\tag{3.3}
\]
Combining with (2.4) proves (G246.6).

The right side vanishes only at `u=0`; for fixed nonzero `u` it is generally order one. Hence any Mellin localization broad enough to see frequencies `|Im z|asymp1/log R` has already left the tiny-zero regime.

A finite numerical check was performed only as a sanity test: at `R=200000`, the exact finite products gave
\[
C_R'(1)/(e^\gamma\log R)=0.999605\ldots,
\]
and at `u=1`, the measured value of `C_R(1+1/log R)` agreed with the right side of (G246.6) to about `2e-4` relative error. This computation is **evidence only**, not part of the proof.

---

## 4. Smooth harmonic tests: what the zero really controls

G243 gives
\[
\sum_q\frac{|c_R(q)|}{q}\ll(\log R)^2.
\tag{4.1}
\]
The same smooth-number Rankin argument used there also gives, for fixed `J` and with a sufficiently large constant in
\[
Q=R\exp(C_{A,J}\log(2R)\log L),
\tag{4.2}
\]
that
\[
\sum_{q>Q}\frac{|c_R(q)|(1+\log q)^J}{q}
\ll_{A,J}L^{-A}.
\tag{4.3}
\]
Indeed ungrouping `q=sh` reduces this to the reciprocal tail of `R`-smooth `h`, and the fixed logarithmic moment is absorbed by increasing the Rankin parameter by a fixed amount.

Now let `G` be `C^J` on the short interval `[0,log Q/L]`. If
\[
G^{(r)}(0)=0\quad(1\le r<J),
\tag{4.4}
\]
then Taylor gives
\[
G(\log q/L)=G(0)+O_G((\log q/L)^J).
\]
Using the full moment `C_R(1)` and subtracting the tail (4.3),
\[
\begin{aligned}
\sum_{q\le Q}\frac{c_R(q)}qG(\log q/L)
&=G(0)C_R(1)\\
&\quad+O_G\!\left(
\frac{(\log Q)^J}{L^J}
\sum_q\frac{|c_R(q)|}{q}
\right)
+O_{A,G}(L^{-A})\\
&=G(0)C_R(1)
+O_G\!\left(\frac{(\log Q)^J(\log R)^2}{L^J}\right)
+O_{A,G}(L^{-A}).
\end{aligned}
\tag{4.5}
\]
Since `log Q=O_{A,J}(ell^4)` and `log R=ell^3`, choosing `J>A+1` proves (G246.8).

For a general `C^2` function,
\[
G(x)=G(0)+G'(0)x+O_G(x^2).
\]
The first two signed moments are `C_R(1)` and `-C_R'(1)`, so
\[
\begin{aligned}
\sum_{q\le Q}\frac{c_R(q)}qG(\log q/L)
&=G(0)C_R(1)-\frac{G'(0)}L C_R'(1)\\
&\quad+O_G\!\left(\frac{(\log Q)^2(\log R)^2}{L^2}\right)
+O_A(L^{-A}),
\end{aligned}
\tag{4.6}
\]
which is (G246.9).

So there is a clean theorem-facing dichotomy:

- **constant / high-order-flat harmonic tests:** reciprocal-zeta cancellation is arbitrary-log strong;
- **a test with a nonzero first derivative:** the response is already `asymp log R/L`;
- **the actual affine test:** it is not even in this smooth class.

---

## 5. Exact selector projection: why the actual `q`-sum is not a smooth Mellin test

The key identity is elementary but decisive. Route118 gives
\[
\nu_R=c_R*\mu.
\tag{5.1}
\]
Therefore for every `y`,
\[
\sum_{q\mid y}c_R(q)\mu(y/q)
=\nu_R(y)
=\mu(y)1_{s_R(y)\le R}.
\tag{5.2}
\]
Subtracting the `q=1` term proves (G246.7).

There is a stronger coefficientwise statement. Suppose `s_R(y)<=R`, and let `q>1` divide `y`.

- If `P^+(q)>R`, then `c_R(q)=0` by definition.
- If `P^+(q)<=R`, then every prime factor of `q` occurs among the small prime factors of `y`, so
  \[
  \operatorname{rad}(q)\mid s_R(y)\le R.
  \]
  Hence `c_R(q)=0` by (1.3).

Thus
\[
\boxed{
s_R(y)\le R\quad\Longrightarrow\quad
c_R(q)=0\ \text{for every }q>1\text{ dividing }y.
}
\tag{5.3}
\]
Conversely, if `c_R(q)ne0` and `q>1`, then `rad(q)>R`; any multiple `y` of `q` has `s_R(y)>R`.

This gives the exact interpretation of the correction band:

> `q>R` is not a diffuse cloud designed to average away the surviving selector values. It is the inclusion-exclusion correction supported precisely on integers whose complete small radical exceeds `R`.

If, before the Type-I/II split, we fix `d,k` and set `y=N-dk`, then
\[
\begin{aligned}
&\sum_qc_R(q)
\sum_{dk+qm=N}\mu(d)\mu(m)\log k\\
&\qquad=
\sum_{dk<N}\mu(d)\log k
\sum_{q\mid N-dk}c_R(q)\mu((N-dk)/q)\\
&\qquad=
\boxed{
\sum_{dk<N}\mu(d)\log k\,\nu_R(N-dk).
}
\end{aligned}
\tag{5.4}
\]
So retaining the complete signed `q`-sum and applying the strongest possible divisor recombination simply returns the Route116 prime-selector face in a different coordinate system. It does not become small by the Mellin zero.

This is the sharpest no-go found in G246.

---

## 6. What survives after Route118's Type-I deletion

Route118/G243 proves that the actual-modulus Type-I range
\[
\frac d{(d,q)}
\le \frac{(N/q)^{1/2}}{(\log(N/q))^B}
\tag{6.1}
\]
is arbitrary-log negligible in the selector-weighted aggregate, by the all-residue maximal Möbius Bombieri--Vinogradov theorem.

The residual therefore contains the complementary factor
\[
1_{\,d/(d,q)>(N/q)^{1/2}/(\log(N/q))^B}.
\tag{6.2}
\]
This is a second source of hard `q`-variation: both `(d,q)` and the threshold vary discontinuously with `q`. Mellin smoothing of `c_R(q)` cannot be applied through (6.2) without controlling those jumps.

But (5.3) shows that the first obstruction appears even earlier. The `q=1` Type-II terms with selector-admitted reflected variable form the literal component
\[
\boxed{
\mathcal T_{\rm adm}(N)
:=\sum_{\substack{dk+m=N\\
s_R(m)\le R\\
d>N^{1/2}/L^B}}
\mu(d)\mu(m)\log k.
}
\tag{6.3}
\]
For each individual `(d,k,m)` in (6.3), **there is no nonzero `q>1` correction term with the same reflected integer `m= N-dk`**. Equation (5.3) proves this coefficientwise.

G246 does **not** claim that (6.3) is large, nor that it cannot cancel globally with terms having different reflected integers. It proves the narrower and rigorous statement needed here: reciprocal-zeta cancellation between `q=1` and the Route118 correction band is unavailable on this component. Any estimate of (6.3), or cancellation between it and other arithmetic fibers, requires genuine fixed-target affine two-sign information.

This aligns with Route117/G238: once one-Möbius AP cancellation is exhausted, the surviving difficulty is an affine two-Möbius correlation, not a missing one-variable Mertens estimate.

---

## 7. Reciprocity, Poisson, and hyperbola splitting

The natural hyperbola relation in the Route118 expansion is
\[
qm=y=N-dk.
\tag{7.1}
\]
Keeping signs and swapping `q,m` does not create an independent `q` interval. For fixed `y`, `q` runs only over divisors of `y`, and the exact sum is already evaluated by (5.2):
\[
\sum_{qm=y}c_R(q)\mu(m)=\nu_R(y).
\tag{7.2}
\]
A Dirichlet-hyperbola split merely partitions (7.2). After reassembly it returns the same selector projection; on `s_R(y)<=R`, every nontrivial `q` piece is zero termwise.

For this fixed-target geometry, Poisson or additive reciprocity in `q` would therefore first have to replace the exact divisor constraint `q|y` by an averaged family. No such averaging variable exists in Route118 as stated. Opening a different variable may be useful in a future dispersion argument, but it also retains the second Möbius sign; current AP-dispersion theorems audited in G243/G238 do not supply the required fixed-target estimate.

Thus the hyperbola attempt gives a useful negative result: **the exact signed recombination is already known, and it is the original selector, not a small reciprocal-zeta remainder.**

---

## 8. Primary-source and dependency audit

Independently checked for this child:

1. Huang--Li v2 primary TeX, `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`, SHA-256
   `9b9a204484ea053eac27eca53ff515075fb6c48bf29f7550711cfb2983f8ee4f`.
   Its Lemma 2 explicitly factors the relevant coefficient Dirichlet series through `1/zeta(1+s)`, uses truncated Perron, a classical zero-free contour, and obtains `exp(-c sqrt(log R))` decay. G106's independent audit supplies the needed low-height repair by using `Z(s)=1/zeta(1+s)` directly.

2. Murty--Vatwani, *A remark on a conjecture of Chowla*, cached as `literature/murty_vatwani_chowla.pdf`, SHA-256
   `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.
   Proposition 3 (journal p.115 / PDF p.5), citing Siebert--Wolke, really has both
   `max_{a mod q}` over **all** residue classes and `max_{y<=x}` over endpoints, as required by Route118's Type-I deletion.

Project dependencies independently read: Routes100/109/116/117/118 and G227/G236/G238/G241/G243.

---

## 9. Final classification

| Statement | G246 classification |
|---|---|
| exact Dirichlet series (G246.1) | **PROVED** |
| `C_R(1)=O_A(L^-A)` at `R=e^{ell^3}` | **PROVED from standard zeta zero-free/Perron input** |
| harmonic correction band sums to `-1+O_A(L^-A)` | **PROVED** |
| `C_R'(1)~e^gamma log R` | **PROVED from Mertens product + PNT + Mertens zero-free bound** |
| scaling profile (G246.6) | **PROVED from PNT/Mertens partial summation** |
| high-order-flat smooth harmonic class (G246.8) | **PROVED** |
| first derivative response (G246.9) | **PROVED** |
| exact correction-band projection (G246.7) | **PROVED coefficientwise** |
| on `s_R(y)<=R`, every `q>1` divisor term vanishes individually | **PROVED** |
| full signed hyperbola recombination produces `nu_R`, not a small error | **PROVED exact** |
| reciprocal-zeta cancellation controls Route118 Type-II kernel | **NO; sharp structural no-go** |
| selector-admitted `q=1` Type-II component (6.3) estimated | **OPEN** |
| current Poisson/reciprocity/AP dispersion closes the fixed-target two-sign remainder | **NO theorem identified** |
| Goldbach conjecture | **OPEN** |

## Bottom line

G246 finds a real signed cancellation mechanism, but also locates its exact boundary.

The coefficient system `c_R` has an excellent reciprocal-zeta zero at the harmonic frequency: the entire `q>R` band cancels the `q=1` mass to arbitrary logarithmic accuracy for a constant `1/q` test. However the zero is simple, with derivative `asymp log R`, and the transform is already order one a Mellin distance `1/log R` away. High-order-flat smooth harmonic tests still inherit arbitrary-log cancellation; generic first-order variation does not.

More importantly, the actual Route118 kernel is arithmetically localized, not smoothly varying. The exact identity
\[
\sum_{q\mid y,q>1}c_R(q)\mu(y/q)
=-\mu(y)1_{s_R(y)>R}
\]
shows that the correction band exists precisely to delete selector-excluded integers. On the surviving selector support `s_R(y)<=R`, all `q>1` correction coefficients vanish termwise, leaving the `q=1` atom locally isolated. After Route118's already-certified Type-I deletion, this produces a selector-admitted fixed-target two-Möbius Type-II component for which reciprocal-zeta cancellation supplies no estimate.

So the next theorem cannot be merely a stronger one-variable bound on `C_R` near `1`. It must exploit **genuine affine two-sign cancellation across arithmetic fibers**, while preserving the selector structure. Goldbach remains open.
