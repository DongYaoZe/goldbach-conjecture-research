# G218 RESULT — hostile full proof audit of Route100 low-boundary union / one-sided parity reduction

Date: 2026-08-30  
Durable child: `goldbach-g218-260830`  
Logical session: `s_09214acb78c0775f12b88941`  
Session run: `r_efc0d5b5bc8eebc279ac4867`

## Executive verdict

**SURVIVES HOSTILE AUDIT, with two proof-level presentation repairs and no fatal term.**

Let
\[
L=\log N,\qquad \ell=\log\log(3N),\qquad R=\exp(\ell^3),
\]
for a sufficiently large even target `N`, and let `S=\mathfrak S(N)`. Starting from the exact Route086 physical identity
\[
T_N:=r_\Lambda(N)+S C_\mu(N)
=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d),
\]
with
\[
G_N(1)=S,\qquad G_N(d)=\log d\quad(d>1),
\]
I independently rederived the three low-boundary packets. For every fixed `A>0`,
\[
\boxed{\mathcal L_a(R)=SN+O_A(NL^{-A}),}
\]
\[
\boxed{\mathcal L_c(R)=SN+O_A(NL^{-A}),}
\]
\[
\boxed{\mathcal L_{ac}(R)=SN+O_A(NL^{-A}).}
\]
No missing `N/log N`-scale term was found.

The two repairs are:

1. Route100's sentence that G170/G171 “already” give the mixed sharp kernels `K10,K01,K00` is too compressed. G170/G171 directly certify the double-log cumulative kernel. The one-log and zero-log sharp kernels need a separate, short Perron lemma. That lemma is valid: the reciprocal-zeta zeros cancel the missing simple Perron poles, and the same shrinking target-dependent contour gives arbitrary logarithmic saving.
2. In the additive endpoint collars, the object should be written as the **actual truncated kernel** with `a<=min(R,X)` and `c<=min(R,Y)`, rather than extending the central notation `J_R(X,Y)` literally outside its range. The same absolute lcm-kernel estimate bounds it by `L^{O(1)}`, so the collars remain `O_A(NL^{-A})`.

Consequently inclusion-exclusion is legitimate and gives
\[
\boxed{
\mathcal U_R(N)
:=\sum_{\substack{ab+cd=N\\a\le R\ \mathrm{or}\ c\le R}}
\mu(a)\mu(c)\log b\,G_N(d)
=SN+O_A(NL^{-A}).
}
\]
Hence the raw strict-high-high physical sum satisfies
\[
\boxed{
\mathcal H_R(N)
:=\sum_{\substack{ab+cd=N\\a>R,\ c>R}}
\mu(a)\mu(c)\log b\,G_N(d)
=\mathcal R_{\rm cent,\mathfrak m}(N)+O_A(NL^{-A}).
}
\]
This is a genuine raw physical identity modulo an arbitrary-log error; no arithmetic-sector main is subtracted inside `H_R`.

The sign statement also survives, but only in its exact one-sided form. On nonzero Möbius support,
\[
\operatorname{sgn}\bigl(\mu(a)\mu(c)\log b\,G_N(d)\bigr)
=\mu(a)\mu(c)
=(-1)^{\Omega(a)+\Omega(c)},
\]
except `b=1`, whose term is exactly zero. Thus same-parity cells are nonnegative and may be discarded **only when proving a lower bound for `H_R`**. They may not be deleted from an equality, an asymptotic formula, or an upper bound. Route100's own Route101 correction remains essential: the opposite-parity absolute mass can be `\gg N`, so the crude inequality `H_R\ge-H_R^-` is far too lossy to close Goldbach.

Goldbach remains open.

---

## 1. Exact starting identity and partition

The arithmetic identity
\[
\Lambda=\mu*\log
\]
is coefficientwise exact. Defining `G_N` by the centered atom above gives
\[
\mu*G_N=\Lambda+S\mu,
\]
so
\[
T_N
=\sum_{m<N}\Lambda(N-m)(\Lambda(m)+S\mu(m))
=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d).
\tag{1.1}
\]
All variables are positive integers. The `b=1` terms vanish exactly. The `d=1` term is not zero in the centered coordinate and equals `S C_mu(N)` after recombining the `a,b` side.

Define
\[
\mathcal L_a=\sum_{a\le R}(\cdots),\quad
\mathcal L_c=\sum_{c\le R}(\cdots),\quad
\mathcal L_{ac}=\sum_{a,c\le R}(\cdots).
\]
Set inclusion-exclusion is exact:
\[
\mathcal U_R=\mathcal L_a+\mathcal L_c-\mathcal L_{ac},
\tag{1.2}
\]
and
\[
T_N=\mathcal U_R+\mathcal H_R.
\tag{1.3}
\]
A direct finite enumeration for `N=20,30,42,60,84` and several small cutoffs reproduced (1.2)-(1.3) to floating roundoff (`<3e-13`). This is corroboration only; the set identity itself is the proof.

---

## 2. Low-a packet

Grouping the complete `c,d` convolution first gives exactly
\[
\mathcal L_a(R)=P_R+S M_R,
\tag{2.1}
\]
where
\[
P_R=\sum_{a\le R}\mu(a)
\sum_{b<N/a}\log b\,\Lambda(N-ab),
\tag{2.2}
\]
and
\[
M_R=\sum_{a\le R}\mu(a)
\sum_{b<N/a}\log b\,\mu(N-ab).
\tag{2.3}
\]

### 2.1 Primitive prime-progressions: partial summation and endpoints

Fix `(a,N)=1`. Reparameterize `n=N-ab`. Then
\[
1\le n\le N-a,\qquad n\equiv N\pmod a,
\]
and the weight is
\[
w_a(n)=\log\frac{N-n}{a}.
\]
Let
\[
\Psi_a(y)=\sum_{\substack{n\le y\\n\equiv N\pmod a}}\Lambda(n),
\quad
E_a^*=\max_{y\le N}\left|\Psi_a(y)-\frac y{\phi(a)}\right|.
\]
Stieltjes/Abel summation is especially clean because `w_a(N-a)=0` and
\[
|w_a'(t)|=\frac1{N-t}.
\]
Therefore
\[
\sum_{b<N/a}\log b\,\Lambda(N-ab)
=\frac{I_a}{\phi(a)}+O(E_a^*L+L^2),
\tag{2.4}
\]
with
\[
I_a=\int_0^{N-a}\log\frac{N-t}{a}\,dt
=N\log\frac Na-N+a.
\tag{2.5}
\]
The displayed `L^2` is a safe envelope for integer/lower-end conventions; no endpoint produces a main term.

Classical maximal Bombieri-Vinogradov applies because the residue `N mod a` is primitive here and
\[
R=\exp(\ell^3)\ll \frac{N^{1/2}}{L^B}
\]
for every fixed `B`. Asking for spare logarithms gives
\[
\sum_{\substack{a\le R\\(a,N)=1}}E_a^*L
=O_A(NL^{-A}).
\tag{2.6}
\]
The summed `L^2` endpoint envelope is `O(RL^2)`, also arbitrary-log negligible.

G106/G116's independently audited coefficient lemmas at this exact subpower scale give
\[
S_0(R):=\sum_{\substack{a\le R\\(a,N)=1}}\frac{\mu(a)}{\phi(a)}
=O_A(L^{-A}),
\tag{2.7}
\]
\[
S_1(R):=\sum_{\substack{a\le R\\(a,N)=1}}
\frac{\mu(a)}{\phi(a)}\log\frac Ra
=S+O_A(L^{-A}).
\tag{2.8}
\]
Hence
\[
\sum_{\substack{a\le R\\(a,N)=1}}
\frac{\mu(a)}{\phi(a)}I_a
=N\left(S_1(R)+(\log(N/R)-1)S_0(R)\right)
+\sum_{\substack{a\le R\\(a,N)=1}}\mu(a)\frac a{\phi(a)}.
\tag{2.9}
\]
The final finite sum is at most `R L^{O(1)}=N^{o(1)}`, so
\[
\sum_{\substack{a\le R\\(a,N)=1}}
\mu(a)\sum_b\log b\,\Lambda(N-ab)
=SN+O_A(NL^{-A}).
\tag{2.10}
\]

### 2.2 Nonprimitive `(a,N)>1`: exact prime-power anatomy

Because `mu(a) != 0` forces `a` squarefree, let `g=(a,N)>1`. If
\[
n\equiv N\pmod a,\qquad \Lambda(n)\ne0,
\]
then `n=p^j`. Every prime dividing `g` divides `n`, so every such prime must equal `p`. Thus:

- if `g` contains at least two distinct primes, there is no von-Mangoldt-supported term;
- if `g=p`, only powers of that one prime can occur.

For fixed `a`, the total `Lambda` mass of the possible powers is `O(L)`, and `log b<=L`, giving `O(L^2)` per `a` (Route100's `O(L^3)` is safely weaker). Therefore
\[
P_R^{\rm nonprim}=O(RL^2)=O_A(NL^{-A}).
\tag{2.11}
\]
No hidden positive-density prime-power layer exists.

Combining (2.10)-(2.11),
\[
\boxed{P_R=SN+O_A(NL^{-A}).}
\tag{2.12}
\]

### 2.3 Centered Möbius progression: exact theorem quantifiers

For fixed `a`, put
\[
B_a(y)=\sum_{\substack{m\le y\\m\equiv N\pmod a}}\mu(m).
\]
Abel summation for the same monotone logarithmic weight gives
\[
\left|\sum_{b<N/a}\log b\,\mu(N-ab)\right|
\le \log(N/a)\max_{y\le N}|B_a(y)|
\tag{2.13}
\]
(up to an inessential endpoint convention).

This is precisely where a pointwise Davenport estimate would be insufficient, because summing over `R=exp(ell^3)` moduli would lose a subpower factor. The required averaged theorem is genuinely available.

I read physical page 5 of the cached Murty--Vatwani paper directly. Proposition 3, explicitly attributed to Corollary 1 of Siebert--Wolke, states: for every fixed `A>0` there is `B=B(A)` such that
\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{r\ (\mathrm{mod}\ q)}\max_{y\le x}
\left|\sum_{\substack{n\le y\\n\equiv r\ (\mathrm{mod}\ q)}}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\tag{2.14}
\]
The key hostile point is that the maximum is over **all** residue classes `r mod q`; there is no `(r,q)=1` hypothesis. Thus (2.14) covers `r=N mod a` even when `(a,N)>1`. It also contains the needed `max_{y<=x}`, so no extra endpoint theorem is being assumed.

Since `R` lies inside its level for every fixed requested logarithmic saving, (2.13)-(2.14), with one spare factor of `L`, give
\[
M_R=O_A(NL^{-A}).
\tag{2.15}
\]
The factor `S(N)` is at most polylogarithmic (`S(N)\ll\log\log(3N)` suffices), so another spare log yields
\[
\boxed{\mathcal L_a(R)=SN+O_A(NL^{-A}).}
\tag{2.16}
\]

The original Siebert--Wolke paper was not cached locally. I located the bibliographic record (Hartmut Siebert and Dieter Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), 327--341, DOI `10.1007/BF01110168`), but the EUDML full-text endpoint returned HTTP 403 during this audit. I therefore do **not** claim to have independently read Corollary 1 of the 1971 original; the exact theorem text used here is verified from Murty--Vatwani Proposition 3.

---

## 3. Low-c packet and the centered `d=1` atom

Recombine the `a,b` side first:
\[
\mathcal L_c(R)
=\sum_{c\le R}\mu(c)
\sum_{d<N/c}G_N(d)\Lambda(N-cd).
\tag{3.1}
\]
For `d>1`, `G_N(d)=log d`. If one temporarily inserts the `d=1` term with ordinary logarithmic weight, it is exactly zero because `log 1=0`. Thus the `d>1` part is the same prime-progression calculation as `P_R`, with `c` replacing `a`, including the primitive BV part and the nonprimitive prime-power analysis. Hence
\[
\sum_{c\le R}\mu(c)\sum_{d>1}\log d\,\Lambda(N-cd)
=SN+O_A(NL^{-A}).
\tag{3.2}
\]
The centered coordinate changes only `d=1`, contributing exactly
\[
S\sum_{c\le R}\mu(c)\Lambda(N-c).
\tag{3.3}
\]
Absolutely,
\[
\left|S\sum_{c\le R}\mu(c)\Lambda(N-c)\right|
\ll S R L
=O_A(NL^{-A}).
\tag{3.4}
\]
Therefore
\[
\boxed{\mathcal L_c(R)=SN+O_A(NL^{-A}).}
\tag{3.5}
\]
No unaccounted centered atom remains.

---

## 4. Low-low overlap: discrete lattice versus continuous density

Write
\[
\mathcal L_{ac}(R)
=\sum_{\substack{ab+cd=N\\a,c\le R}}
\mu(a)\mu(c)\log b\,G_N(d).
\tag{4.1}
\]

### 4.1 The discrete centered `d=1` atom

For each pair `(a,c)` there is at most one positive integer `b` satisfying `ab+c=N`. Thus its absolute contribution is
\[
\ll S R^2L
=O_A(NL^{-A}).
\tag{4.2}
\]
So it is legitimate to treat `d>1` with the ordinary logarithmic weight and restore the atom as a negligible error.

### 4.2 Exact congruence and density

Fix squarefree `a,c` (otherwise the Möbius coefficient vanishes), and put
\[
g=(a,c),\qquad a=ga_0,\qquad c=gc_0.
\]
A solution exists only when `g|N`. Then `g,a_0,c_0` are pairwise coprime and
\[
a_0b+c_0d=N/g.
\]
Thus `d` lies in exactly one residue class modulo `a_0=a/g`. The exact lattice density is therefore
\[
\boxed{1/a_0=g/a,}
\tag{4.3}
\]
not `1/phi(a_0)`.

For
\[
f_{a,c}(d)=\log\frac{N-cd}{a}\log d
\]
on
\[
1\le d\le \frac{N-a}{c},
\]
set `y=cd`. Since `dd=dy/c`,
\[
\frac ga\,dd=\frac g{ac}\,dy=\frac{dy}{[a,c]}.
\tag{4.4}
\]
This independently reproduces the G170/G171 lcm kernel.

### 4.3 Unimodality is genuine

The weight is nonnegative and vanishes at both logarithmic endpoints. Up to the positive denominator coming from differentiation, the derivative has numerator
\[
Q(d)=(N-cd)\log\frac{N-cd}{a}-cd\log d.
\tag{4.5}
\]
Its derivative is exactly
\[
Q'(d)=-c\left(\log\frac{N-cd}{a}+\log d+2\right)<0
\tag{4.6}
\]
in the open interval. At the left endpoint `Q>=0`; at the right endpoint `Q<=0`. Hence there is at most one critical point and `f_{a,c}` is unimodal (with the obvious degenerate possibilities).

For a nonnegative unimodal function vanishing at both ends, the discrepancy between a single arithmetic-progression lattice sum of spacing `q=a/g` and `(1/q)` times the integral is bounded by a constant multiple of its total variation, hence by `O(sup f)`. Here
\[
\sup f\ll L^2.
\]
Therefore, uniformly in `(a,c)`,
\[
\sum_{\substack{d\equiv r\ (a/g)}}f_{a,c}(d)
=\frac ga\int f_{a,c}(u)du+O(L^2).
\tag{4.7}
\]
Summing the discretization errors over `a,c<=R` costs
\[
O(R^2L^2)=O_A(NL^{-A}).
\tag{4.8}
\]
A finite stress test for `N=200,500` and squarefree `a,c<=15` found worst observed discrepancy only `0.079 L^2`; this was used only as a sign/normalization diagnostic.

---

## 5. Low-low continuous main and the mixed Perron repair

After (4.4)-(4.8), the continuous main is the `y`-integral of the actual truncated coefficient kernel. On the central interval
\[
R\le y\le N-R,
\]
all `a,c<=R` satisfy the positivity cutoffs, so put
\[
J_R(X,Y)
=\sum_{\substack{a,c\le R\\(a,c)|N}}
\frac{\mu(a)\mu(c)}{[a,c]}
\log\frac Xa\log\frac Yc,
\quad X=N-y,\ Y=y.
\tag{5.1}
\]
Write
\[
A_X=\log(X/R),\qquad A_Y=\log(Y/R),
\]
and define, for `i,j in {0,1}`,
\[
K_{ij}(R)=
\sum_{\substack{a,c\le R\\(a,c)|N}}
\frac{\mu(a)\mu(c)}{[a,c]}
\left(\log\frac Ra\right)^i
\left(\log\frac Rc\right)^j.
\tag{5.2}
\]
Then exactly
\[
J_R(X,Y)
=K_{11}+A_XK_{01}+A_YK_{10}+A_XA_YK_{00}.
\tag{5.3}
\]
G170/G171 directly prove
\[
K_{11}(R)=S+O_A(L^{-A}).
\tag{5.4}
\]
The remaining three estimates are correct, but deserve their own proof rather than the shorthand “same contour”.

### 5.1 Mixed sharp-kernel lemma

Use
\[
F_N(s,t)
=\sum_{(a,c)|N}
\frac{\mu(a)\mu(c)}{[a,c]a^sc^t}
=Z(s)Z(t)H_N(s,t),
\quad Z(s)=\zeta(1+s)^{-1}.
\tag{5.5}
\]
The local factors are exactly those audited in G170/G171:

- `p not|N`: `1-p^{-1-s}-p^{-1-t}`;
- `p|N`: `1-p^{-1-s}-p^{-1-t}+p^{-1-s-t}`.

On the actual zero-free contours
\[
\Re s=-\delta_s,\qquad \Re t=-\delta_t,
\quad \delta_s,\delta_t\asymp(\log R)^{-1/2},
\]
the target-prime product and any fixed mixed derivative are `ell^{O(1)}` provided
\[
(\delta_s+\delta_t)\ell=O(1).
\tag{5.6}
\]
At `R=exp(ell^3)`, the left side is `O(ell^{-1/2})`, so the uniformity has large slack. One must not replace this by an arbitrary fixed negative strip; G171 already identified that quantifier error.

The Perron kernels for `K11,K10,K01,K00` are respectively
\[
\frac1{s^2t^2},\qquad
\frac1{s^2t},\qquad
\frac1{st^2},\qquad
\frac1{st}.
\tag{5.7}
\]
Use standard sequential truncated Perron on right lines `Re s=Re t=1/log R`, then shift through the same zero-free rectangles.

- `K11`: `Z(s)/s^2` has one simple pole at `s=0`; after taking its residue, `Z(t)/t^2` has one simple pole at `t=0`. The double residue is `H_N(0,0)=S`.
- `K10`: shifting `s` crosses the simple residue from `Z(s)/s^2`. The remaining factor is `Z(t)H_N(0,t)/t`, which is analytic at `t=0` because `Z(t)=t+O(t^2)`. The `t` shift crosses no residue.
- `K01`: symmetric.
- `K00`: both `Z(s)/s` and `Z(t)/t` are analytic at zero, so neither shift crosses a residue.

The left/horizontal/truncation pieces are powers of `log R` and `ell` times
\[
\exp(-c\sqrt{\log R}).
\tag{5.8}
\]
The sharp `1/s` endpoint convention can be handled by the usual half-weight Perron formula. If `R` happens to be an integer, replacing half-weight by the actual `<=R` convention changes only the endpoint lines `a=R` and/or `c=R`. For example
\[
\frac1R\sum_{c\le R}\frac{(R,c)}c
\ll \frac{\tau(R)\log(2R)}R
=R^{-1+o(1)},
\tag{5.9}
\]
and logarithmic factors add only powers of `log R`. Thus the endpoint correction is itself smaller than every `L^{-A}` at the chosen subpower scale.

Consequently, for every fixed `A`,
\[
\boxed{K_{10}(R),K_{01}(R),K_{00}(R)=O_A(L^{-A}).}
\tag{5.10}
\]
This is the missing explicit lemma behind Route100 (100.33). It uses no theorem beyond the G170/G171 Euler product, the G106-style target-prime contour control, and standard Perron truncation.

Since `|A_X|,|A_Y|<=L`, (5.3)-(5.4)-(5.10), with spare logarithmic powers, give uniformly on the central interval
\[
J_R(N-y,y)=S+O_A(L^{-A}).
\tag{5.11}
\]

### 5.2 Additive endpoint collars

For `0<y<R` or `0<N-y<R`, one must use the actual positivity-truncated kernel
\[
\sum_{\substack{a\le\min(R,N-y)\\c\le\min(R,y)\\(a,c)|N}}
\frac{\mu(a)\mu(c)}{[a,c]}
\log\frac{N-y}{a}\log\frac yc,
\tag{5.12}
\]
not literally the central `J_R` notation with all `a,c<=R`.

Ignoring signs and solvability,
\[
\sum_{a\le X,c\le Y}\frac{(a,c)}{ac}\ll L^3,
\]
so the two logarithms give the uniform bound `O(L^5)`. Each collar has length at most `R`; hence both together cost
\[
O(RL^5)=O_A(NL^{-A}).
\tag{5.13}
\]
Integrating (5.11) over the central interval and restoring the collars changes the singular-series length by only `O(SR)`, also negligible. Together with the lattice and `d=1` errors,
\[
\boxed{\mathcal L_{ac}(R)=SN+O_A(NL^{-A}).}
\tag{5.14}
\]

---

## 6. Inclusion-exclusion and raw strict-high-high identity

The three independently audited estimates are now
\[
\mathcal L_a=SN+O_A(NL^{-A}),\quad
\mathcal L_c=SN+O_A(NL^{-A}),\quad
\mathcal L_{ac}=SN+O_A(NL^{-A}).
\]
Therefore exact inclusion-exclusion gives one, not two, singular-series mains:
\[
\boxed{\mathcal U_R=SN+O_A(NL^{-A}).}
\tag{6.1}
\]
Route085/G151 gives
\[
T_N=SN+\mathcal R_{\rm cent,\mathfrak m}(N)+O_A(NL^{-A}).
\tag{6.2}
\]
Subtracting (6.1) from (6.2) and using the exact partition (1.3) yields
\[
\boxed{
\mathcal H_R(N)
=\mathcal R_{\rm cent,\mathfrak m}(N)+O_A(NL^{-A}).
}
\tag{6.3}
\]
There is no hidden centered or sectorwise principal term inside the strict-high-high side.

---

## 7. Proper prime powers and Route010 sign transfer

The exact Route086 identity is a von-Mangoldt identity, so proper prime powers are already included in `T_N`; they are not an omitted error in (1.1). The only place a prime-power correction enters is when Route085/G151 compares the squarefree-selected physical convolution with the ordinary von-Mangoldt Goldbach convolution. G151 audits this globally as
\[
O(N^{1/2}L^2),
\tag{7.1}
\]
which is `O_A(NL^{-A})` for every fixed `A`. It is inserted once and must not be subtracted again inside the Route100 packets.

Route010, independently hostile-certified before G218, proves that a sufficiently large Goldbach counterexample forces
\[
\mathcal E_\triangle(N;R)
\le -(e^\gamma-o(1))\frac N L.
\tag{7.2}
\]
Route085/G151 identifies
\[
\mathcal E_\triangle(N;R)
=\mathcal R_{\rm cent,\mathfrak m}(N)+O_A(NL^{-A}).
\tag{7.3}
\]
Choosing a spare fixed `A>2`, the error in (7.3) is `o(N/L)`. Hence there is no sign reversal or comparable error:
\[
\mathcal R_{\rm cent,\mathfrak m}(N)
\le -(e^\gamma-o(1))\frac N L.
\tag{7.4}
\]
Finally (6.3) transfers the same witness to the raw strict-high-high physical sum:
\[
\boxed{
\mathcal H_R(N)
\le -(e^\gamma-o(1))\frac N L
}
\tag{7.5}
\]
for a sufficiently large counterexample.

---

## 8. Exact scope of the one-sided parity deletion

For every nonzero strict-high-high term,
\[
\log b>0\quad(b>1),\qquad G_N(d)>0,
\]
and `mu(a),mu(c)` are each `+-1`. Therefore the sign is exactly `mu(a)mu(c)`. Write
\[
\mathcal H_R=\mathcal H_R^+-\mathcal H_R^-,
\qquad \mathcal H_R^\pm\ge0,
\]
where `H_R^+` is the same-parity mass and `H_R^-` the opposite-parity mass. Then
\[
\boxed{\mathcal H_R\ge-\mathcal H_R^-}.
\tag{8.1}
\]
This justifies ignoring same-parity cells only in a proof whose goal is a **lower bound** for `H_R`. It does not justify:

- deleting those cells from (6.3);
- claiming the remaining opposite-parity sum approximates `H_R`;
- using the deletion for an upper bound such as the counterexample witness (7.5);
- bounding each parity sector separately and expecting the necessary cancellation to survive.

Indeed Route100 records the later Route101 construction showing
\[
\mathcal H_R^-\gg N.
\]
So (8.1), although exact, loses an entire logarithmic factor relative to the required `N/L` scale and cannot by itself contradict (7.5). Any further attack must retain cancellation between parity layers before absolute values are taken.

---

## 9. Hostile checklist

| Requested failure mode | G218 verdict |
|---|---|
| prime BV partial summation | **passes**; exact weight derivative integrates to `O(L)`, primitive residue only |
| prime BV endpoints | **passes**; endpoint envelopes sum to `R L^{O(1)}` |
| `(a,N)>1` prime-power layers | **passes**; squarefree gcd with two primes gives no term; one-prime gcd gives `O(L^2)` per modulus |
| Möbius-BV level | **passes**; `R` is far below `x^{1/2}/log^B x` |
| Möbius-BV noncoprime residues | **passes explicitly**; Murty--Vatwani Prop. 3 has `max_{r (mod q)}`, no coprimality condition |
| Möbius-BV `max_y` | **passes explicitly**; theorem contains `max_{y<=x}` |
| Abel logarithmic weight | **passes**; total variation `<=log(N/a)` |
| centered `d=1` in low-c | **passes**; `O(SRL)` |
| centered `d=1` in low-low | **passes**; `O(SR^2L)` |
| low-low solvability | **exactly** `(a,c)|N` |
| low-low density | **exactly** `g/a`, hence `1/[a,c]` after `y=cd` |
| claimed unimodality | **passes**; derivative numerator has strictly negative derivative |
| lattice discrepancy | **passes**; `O(L^2)` per `(a,c)` by bounded variation of a unimodal weight |
| aggregate lattice error | **passes**; `R^2L^2=o_A(N/L^A)` |
| `K11` residue | **exactly** `S(N)` by G170/G171 Euler factors |
| `K10/K01` | **passes after explicit repair**; one residue then no residue |
| `K00` | **passes after explicit repair**; no residue in either variable |
| target-prime Euler factors | **passes only on shrinking contour**, not a fixed negative strip |
| sharp Perron half weights | **passes**; endpoint-line correction `R^{-1+o(1)}log^{O(1)}R` |
| additive endpoint collars | **passes with actual truncated kernel**; `O(RL^5)` |
| inclusion-exclusion | **exact** |
| proper prime powers | **one global `O(sqrt N L^2)` correction; no double count** |
| Route010 sign transfer | **passes**; arbitrary-log errors are `o(N/L)` |
| same-parity deletion | **legal only for one-sided lower bounds** |
| resulting absolute negative-mass strategy | **too weak**; Route101 has `H_R^-\gg N` |
| Goldbach | **open** |

---

## 10. Literature and source disposition

Directly read project sources:

- `00_RESEARCH_PROTOCOL.md`;
- Routes 010, 085, 086, 091, 093, 094, 100;
- G106, G116, G151, G170, G171 `RESULT.md` and `TRACE.md`;
- cached Murty--Vatwani PDF, physical page 5, Proposition 3.

The Murty--Vatwani PDF hash was independently recomputed as

`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`,

matching Route100's ledger.

Original reference identified but not directly read:

- H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Mathematische Zeitschrift 122 (1971), 327--341, DOI `10.1007/BF01110168`. Murty--Vatwani cite its Corollary 1 for Proposition 3. No local cached copy was present; EUDML full-text retrieval returned 403 during this audit.

No Lean/lake command was used. No push was performed.

## Final classification

- `L_a(R)=S(N)N+small`: **proved_lemma / literature-dependent only on classical prime BV and Murty--Vatwani/Siebert--Wolke Möbius-BV**.
- `L_c(R)=S(N)N+small`: **proved_lemma** from the same prime-BV calculation plus a negligible explicit centered atom.
- `L_ac(R)=S(N)N+small`: **proved_lemma after explicit mixed-kernel Perron repair**.
- low-boundary union contains exactly one Goldbach singular-series main: **hostile-certified**.
- raw strict-high-high identity (6.3): **hostile-certified structural consequence**.
- counterexample sign transfer to raw high-high: **hostile-certified**.
- dropping same-parity cells in a lower bound: **elementary and legal, but quantitatively useless by itself**.
- any claim that Route100 closes Goldbach: **false; Goldbach remains open**.
