# G216 RESULT — hostile sign/main audit of Route099

Date: 2026-08-30  
Durable child: `goldbach-g216-260830`  
Logical session: `s_113079323dc2305cdb107fb1`

## Executive verdict

**SURVIVES, with a mandatory low-boundary inclusion–exclusion lemma and strict sign-stage discipline. No Goldbach closure.**

Starting from the exact Route086 identity
\[
T_N=r_\Lambda(N)+\mathfrak S(N)C_\mu(N)
 =\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d),
\qquad
G_N(1)=\mathfrak S(N),\quad G_N(d)=\log d\ (d>1),
\tag{G216.1}
\]
I find an exact partition in which the unique ordinary Goldbach main is assigned to a cumulative low boundary and the complement is literally the raw physical high–high sum.  Put
\[
L=\log N,\qquad \ell=\log\log(3N),\qquad
R=\alpha_0=\exp(\ell^3).
\]
Define, with the same raw coefficient as in (G216.1),
\[
\begin{aligned}
L_a(R)&:=\sum_{\substack{ab+cd=N\\a\le R}}
 \mu(a)\mu(c)\log b\,G_N(d),\\
L_c(R)&:=\sum_{\substack{ab+cd=N\\c\le R}}
 \mu(a)\mu(c)\log b\,G_N(d),\\
L_{ac}(R)&:=\sum_{\substack{ab+cd=N\\a\le R,\ c\le R}}
 \mu(a)\mu(c)\log b\,G_N(d),\\
H(R)&:=\sum_{\substack{ab+cd=N\\a>R,\ c>R}}
 \mu(a)\mu(c)\log b\,G_N(d).
\end{aligned}
\tag{G216.2}
\]
Then, **exactly**, before any circle method, Poisson summation, Cauchy, centering, or absolute value,
\[
\boxed{T_N=L_a(R)+L_c(R)-L_{ac}(R)+H(R).}
\tag{G216.3}
\]
The decisive cumulative estimates are
\[
\boxed{
L_a(R)=\mathfrak S(N)N+O_A(NL^{-A}),\quad
L_c(R)=\mathfrak S(N)N+O_A(NL^{-A}),\quad
L_{ac}(R)=\mathfrak S(N)N+O_A(NL^{-A})
}
\tag{G216.4}
\]
for every fixed `A`, from the standard prime Bombieri–Vinogradov theorem, the Siebert–Wolke/Murty–Vatwani Möbius Bombieri–Vinogradov theorem, and the already audited G170/G171 reciprocal-zeta coefficient contours. Hence
\[
\boxed{
L_a+L_c-L_{ac}=\mathfrak S(N)N+O_A(NL^{-A})
}
\tag{G216.5}
\]
and therefore, by Route085/G151,
\[
\boxed{
H(R)=\mathcal R_{\rm cent,\mathfrak m}(N)+O_A(NL^{-A}).
}
\tag{G216.6}
\]
There is **no leftover subtraction, principal term, centered atom, or Poisson zero-mode main attached to `H(R)`**.  This is the point on which Route099's sign proposal stands or falls.

Consequently the one-sided parity reduction is valid at the raw physical stage.  Since
\[
\log b\ge0,
\qquad
G_N(d)>0\quad(d\ge1\text{ whenever the term is nonzero}),
\]
every term with `mu(a)mu(c)=+1` is nonnegative.  Writing
\[
H(R)=H_+(R)+H_-(R),
\]
where `H_+` and `H_-` are the same- and opposite-Möbius-parity packets, respectively,
\[
\boxed{H_+(R)\ge0,\qquad H_-(R)\le0,\qquad H(R)\ge H_-(R).}
\tag{G216.7}
\]
Thus same-parity high–high cells may be dropped **only in a lower bound**.  Prime–prime and semiprime–semiprime squarefree cells are favorable; prime–semiprime and its reflection are the first negative parity anatomies.

The qualification is essential: if one first subtracts a local main, centers an arithmetic sector, performs a signed Mellin/tensor decomposition, or deletes a Poisson zero mode, the resulting summands need not retain the physical sign.  The deletion in (G216.7) is legal precisely because it is performed on (G216.2), before such transformations.

---

## 1. Exact partition: no hidden centering is needed

For each solution `ab+cd=N`, the indicators satisfy
\[
1=\mathbf 1_{a\le R}+\mathbf 1_{c\le R}
 -\mathbf 1_{a\le R,c\le R}
 +\mathbf 1_{a>R,c>R}.
\tag{1.1}
\]
Multiplying by the exact physical coefficient
\[
w(a,b,c,d)=\mu(a)\mu(c)\log b\,G_N(d)
\tag{1.2}
\]
and summing proves (G216.3) term by term.  This already includes:

- the exceptional centered `d=1` atom;
- all product endpoints;
- every squarefree nonprimitive pair `(a,c)` with `(a,c)|N`;
- all proper-prime-power terms implicit in the exact von Mangoldt convolution;
- all overlaps of the low boundaries, exactly once by inclusion–exclusion.

No primitive reduction is made and no local principal term is inserted.  Thus the only possible way Route099 could fail is if the cumulative low union in (G216.5) did **not** carry exactly one copy of `mathfrak S(N)N`.  Sections 2–4 audit that point.

---

## 2. Low-`a` packet, including the dangerous `d=1` centered slice

Use the exact coefficient identity
\[
\sum_{cd=y}\mu(c)G_N(d)=\Lambda(y)+\mathfrak S(N)\mu(y).
\tag{2.1}
\]
Then
\[
L_a=P_a+\mathfrak S(N)M_a,
\tag{2.2}
\]
where
\[
P_a=\sum_{a\le R}\mu(a)\sum_b\log b\,\Lambda(N-ab),
\qquad
M_a=\sum_{a\le R}\mu(a)\sum_b\log b\,\mu(N-ab).
\tag{2.3}
\]

### 2.1 Prime part

For `(a,N)=1`, set `n=N-ab`.  Prime Bombieri–Vinogradov, followed by Abel summation against
\[
w_a(n)=\log\frac{N-n}{a},
\]
gives the progression main
\[
\frac1{\varphi(a)}\int_0^{N-a}\log\frac{N-t}{a}\,dt
=\frac{N\log(N/a)-N+a}{\varphi(a)}.
\tag{2.4}
\]
The averaged progression errors cost only an extra fixed power of `L` under Abel summation.  The standard subpower reciprocal-zeta coefficient estimates used in G106/G116/G151 give
\[
\sum_{\substack{a\le R\\(a,N)=1}}\frac{\mu(a)}{\varphi(a)}
=O_A(L^{-A}),
\tag{2.5}
\]
and
\[
\sum_{\substack{a\le R\\(a,N)=1}}
\frac{\mu(a)}{\varphi(a)}\log\frac Ra
=\mathfrak S(N)+O_A(L^{-A}).
\tag{2.6}
\]
Since `R=N^{o(1)}`, the `+a` endpoint in (2.4) is negligible after summation.  Equations (2.4)–(2.6) give
\[
P_a=\mathfrak S(N)N+O_A(NL^{-A}).
\tag{2.7}
\]
If `(a,N)>1`, the congruence `n≡N (mod a)` forces any nonzero `Lambda(n)` onto prime-power degeneracies associated with a common prime divisor.  Summed over squarefree `a≤R`, this is only `R L^{O(1)}=O_A(NL^{-A})`; no missing target-prime main is hidden there.

### 2.2 Centered Möbius part

This is the hostile point that cannot be dismissed by the trivial bound: the full `d=1` centered atom is unresolved globally.  But the **low-`a` portion** is an average over small moduli.  Murty–Vatwani, *A remark on a conjecture of Chowla* (2018), Proposition 3, quoting Siebert–Wolke Corollary 1, states that for every fixed `A` there is `B=B(A)` such that
\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{r\bmod q}\max_{y\le x}
\left|\sum_{\substack{n\le y\\n\equiv r\pmod q}}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{2.8}
\]
The maximum is over **all** residue classes; no `(r,q)=1` hypothesis is present.  Since `R=exp(ell^3)` is far below this level, Abel summation against `w_a` and one use of the already averaged modulus sum give
\[
M_a=O_A(NL^{-A}).
\tag{2.9}
\]
There is no factor `R`: multiplying a per-modulus estimate by the number of moduli would be the wrong use of (2.8).

Therefore
\[
\boxed{L_a=\mathfrak S(N)N+O_A(NL^{-A}).}
\tag{2.10}
\]
In particular the dangerous centered `d=1` contribution on the low-`a` side is absorbed into an arbitrary-log-small Type-I packet; it is not left as a centering term on the high–high side.

---

## 3. Low-`c` packet

Now recombine the `a,b` variables first:
\[
\sum_{ab=x}\mu(a)\log b=\Lambda(x).
\tag{3.1}
\]
Hence
\[
L_c=\sum_{c\le R}\mu(c)\sum_dG_N(d)\Lambda(N-cd).
\tag{3.2}
\]
For `d>1`, `G_N(d)=log d`, and the same prime Bombieri–Vinogradov plus Abel argument as in Section 2.1 gives
\[
\sum_{c\le R}\mu(c)\sum_{d>1}\log d\,\Lambda(N-cd)
=\mathfrak S(N)N+O_A(NL^{-A}).
\tag{3.3}
\]
The exceptional `d=1` piece is now short in `c`:
\[
\mathfrak S(N)\sum_{c\le R}\mu(c)\Lambda(N-c)
\ll R L^{O(1)}=O_A(NL^{-A}).
\tag{3.4}
\]
Thus
\[
\boxed{L_c=\mathfrak S(N)N+O_A(NL^{-A}).}
\tag{3.5}
\]
No Möbius-prime fixed-shift theorem is being assumed here: the only centered slice is supported on `c≤R` and is removed absolutely.

---

## 4. Low–low overlap and the single-main inclusion–exclusion

Consider first `d>1`.  Fix squarefree `a,c≤R`, put `g=(a,c)`, and suppose `g|N`; otherwise the lattice is empty.  The reduced equation gives one residue class for `d` modulo `a/g`, so elementary Euler/Abel summation gives
\[
\sum_{\substack{ab+cd=N\\d>1}}\log b\log d
=\frac ga\int\log\frac{N-cu}{a}\log u\,du+O(L^2),
\tag{4.1}
\]
with the integral over the positive solution interval.  The total-variation bound is `O(L^2)`.  Summing the lattice error over `a,c≤R` costs
\[
O(R^2L^2)=O_A(NL^{-A}).
\tag{4.2}
\]
After `y=cu`,
\[
\frac ga\,du=\frac{g}{ac}\,dy=\frac{dy}{[a,c]}.
\tag{4.3}
\]
The nonprimitive layers are therefore not errors: they produce exactly the lcm density required by G170/G171.

For the central range `R≤y≤N-R`, all `a,c≤R` are available and the coefficient is
\[
J_R(N-y,y)=
\sum_{\substack{a,c\le R\\(a,c)|N}}
\frac{\mu(a)\mu(c)}{[a,c]}
\log\frac{N-y}{a}\log\frac yc.
\tag{4.4}
\]
Expand each logarithm around `R`.  The term with
`log(R/a)log(R/c)` is exactly the G170/G171 cumulative kernel `K_N(R,R)`, hence
\[
K_N(R,R)=\mathfrak S(N)+O_A(L^{-A}).
\tag{4.5}
\]
The three mixed/sharp terms have Mellin kernels respectively
\[
\frac1{s^2t},\qquad \frac1{st^2},\qquad \frac1{st}
\tag{4.6}
\]
against
\[
F_N(s,t)=\zeta(1+s)^{-1}\zeta(1+t)^{-1}H_N(s,t).
\tag{4.7}
\]
Unlike the double-log term, they have **no residue**: each `1/s` or `1/t` sharp-cutoff factor is cancelled by the corresponding reciprocal-zeta zero.  The same shrinking zero-free contours and target-prime product bounds audited in G171 therefore make all three mixed terms `O_A(L^{-A})`, after taking spare powers for the outer logarithms.  Thus
\[
J_R(N-y,y)=\mathfrak S(N)+O_A(L^{-A})
\tag{4.8}
\]
uniformly on the central range.

The two `y` endpoint intervals have total length `O(R)`; the crude lcm-kernel bound from G170/G171 is only polylogarithmic there, so they contribute `R L^{O(1)}=O_A(NL^{-A})`.  The discrete centered `d=1` part of `L_ac` has at most `R^2` possible `(a,c)` pairs and is also `O(R^2L^{O(1)})`.

Integrating (4.8) and restoring these negligible pieces gives
\[
\boxed{L_{ac}=\mathfrak S(N)N+O_A(NL^{-A}).}
\tag{4.9}
\]
Therefore the low-boundary union has exactly
\[
(+1)+(+1)-(+1)=1
\]
copy of the Goldbach main.  This is the proof-level bookkeeping statement missing from the short Route099 candidate.

---

## 5. `d=1`: where the centered atom actually goes

Globally, the `d=1` contribution of (G216.1) is exactly
\[
\mathfrak S(N)C_\mu(N),
\tag{5.1}
\]
and Route085/G151 correctly says its minor part is unresolved.  G216 does **not** claim it is globally small.

The sharp partition instead divides (5.1) physically:

- `a≤R`: included in `L_a` and small after the Möbius Bombieri–Vinogradov average (2.9);
- `c≤R`: absolutely short, as in (3.4);
- the low–low overlap: absolutely `R^2 polylog`;
- `a>R,c>R`: remains literally in `H(R)` with coefficient
  \[
  \mathfrak S(N)\mu(a)\mu(c)\log b.
  \]

Thus the macroscopic centered atom has **not** disappeared; its strict-high–high portion has simply remained inside the raw signed residual where it belongs.  This is exactly what preserves sign.  Subtracting `mathfrak S C_mu`, or even subtracting a purported local `d=1` principal term, from `H` would destroy (G216.7) and is forbidden.

---

## 6. Product collars

Route092 proves that the complete physical collars
\[
ab\le N/L^K\quad\text{or}\quad cd\le N/L^K
\tag{6.1}
\]
are `O_A(NL^{-A})` for fixed sufficiently large `K`, including their centered portions.  This is compatible with (G216.3) in either of two safe ways:

1. leave those terms inside the exact sharp partition; then the high–high residual is fully raw and its sign is untouched; or
2. after the exact full-side recombination, remove the complete collars into an explicit `O_A(NL^{-A})` error.

What is **not** legal is to remove only a signed arithmetic subsector of a collar or to attach a local centering term to the remaining cells.  Also, fixed `d=1` or `d=3` with macroscopic `cd` is not a product endpoint.

---

## 7. gcd/nonprimitive layers

For `g=(a,c)`, solvability requires `g|N`.  No `(a,c)=1` restriction is present in (G216.2).  In the low–low main calculation the zero/lattice density is
\[
\frac ga,
\qquad
\frac ga\,du=\frac{dy}{[a,c]},
\tag{7.1}
\]
and the double-divisible target-prime states are precisely what change the Euler product to the Goldbach singular series.  Deleting nonprimitive pairs would therefore alter the main and invalidate the architecture.

On the raw sign side, squarefree Möbius support gives
\[
\mu(a)\mu(c)=(-1)^{\Omega(a)+\Omega(c)}.
\tag{7.2}
\]
A common prime contributes twice to the total parity, so nonprimitive layers introduce no extra sign.  Nonsquarefree `a` or `c` have Möbius coefficient zero and contribute nothing.

---

## 8. Smooth dyadic partitions and zero modes

The sharp partition (G216.3) is already exact.  It can be refined by a nonnegative smooth dyadic partition of unity on `a,c>R`; such a refinement preserves the sign of every physical term because all partition weights are nonnegative.  Transition weights near `R` can be assigned explicitly to the cumulative side or to complete shells; no term need be duplicated.

G171 proves that a **complete smooth high–high `a,c` shell** above the promoted subpower boundary has zero mode `O_A(NL^{-A})`: shell Mellin transforms are entire and the reciprocal-zeta factors cross no cumulative poles.  This is consistent with (G216.5): the `mathfrak S(N)N` residue is created only by cumulative completion down to the low boundary.

Two warnings are mandatory:

- G171's shell-zero cancellation does not automatically survive a least-prime, fixed-`Omega`, or parity subsector restriction.  G216 does not use such a sectorwise zero-mode claim.
- A tensor/Mellin decomposition used analytically may have signed coefficients.  Same-parity deletion must be done on the raw physical sum, or on a **nonnegative** partition of it, before such a decomposition.

If a later Poisson or dispersion argument writes a box as `M_0+E`, neither `M_0` nor `E` inherits the raw sign separately.  The sign statement concerns their recombined physical box.

---

## 9. Route085/Route010 transfer and the exact lower-bound target

Route085/G151 gives
\[
T_N=\mathfrak S(N)N+\mathcal R_{\rm cent,\mathfrak m}(N)
+O_A(NL^{-A}).
\tag{9.1}
\]
Combining with (G216.5) proves (G216.6).  Hence the one-sided sufficient criterion becomes, for some fixed `delta>0`,
\[
\boxed{
H(R)\ge
-(1-\delta)\mathfrak S(N)(1-\mathcal A(N))N
+o(N/\log N).
}
\tag{9.2}
\]
By (G216.7), it is enough to prove (9.2) with `H(R)` replaced by the opposite-parity packet `H_-(R)`.

Conversely, Route010's sharp extremizer shows that if a sufficiently large Goldbach counterexample exists, then the same raw high–high residual must satisfy
\[
\boxed{
H(R)\le -(e^\gamma-o(1))\frac{N}{\log N}
}
\tag{9.3}
\]
up to the arbitrary-log errors already absorbed above.  Thus the proposed parity reduction has not made the parity barrier disappear: it has localized the only dangerous sign to the opposite-parity high–high packet.

---

## 10. Hostile failure modes checked

1. **Hidden second `mathfrak S N` main:** not found. `L_a+L_c-L_ac` carries one copy, not two.
2. **Unremoved `d=1` centering term on `H`:** not found. Its low slices are small; its high–high slice remains raw.
3. **Treating the whole `C_mu` atom as small:** rejected. Only the low-boundary pieces are controlled here.
4. **Dropping nonprimitive `(a,c)`:** rejected; they are essential to the singular series.
5. **Product-collar subtraction changing sign:** avoidable; remove complete collars only as a global absolute error, or leave them raw.
6. **Sectorwise Poisson-main deletion:** rejected. Sign is asserted before zero/nonzero splitting.
7. **Signed smooth/Mellin partition used for parity deletion:** rejected. Use sharp or nonnegative physical partitions.
8. **Multiplying a Möbius-BV per-modulus bound by `R`:** rejected. Proposition 3 is already averaged over moduli.
9. **Möbius-BV coprimality gap:** absent; the primary theorem maximizes over all residue classes.
10. **Proper prime powers creating a new main:** absent; the exact `T_N` identity already includes them, and the Route085 squarefree comparison has only the previously audited global `O(sqrt(N)L^2)` correction.
11. **Same-parity deletion as an identity:** false. It is only the inequality `H>=H_-`.
12. **Goldbach closure:** not obtained; the negative packet remains at exactly the critical `N/log N` scale.

---

## 11. Claim classification

| Claim | G216 verdict |
|---|---|
| Exact sharp partition `T_N=L_a+L_c-L_ac+H` | **proved exact** |
| `L_a=S(N)N+O_A(N/L^A)` | **proved from stated literature inputs + audited coefficient lemmas** |
| low-`a` centered/d=1 slice | **arbitrary-log small by Murty–Vatwani/Siebert–Wolke Möbius BV + Abel** |
| `L_c=S(N)N+O_A(N/L^A)` | **proved from prime BV; d=1 boundary is absolutely subpower** |
| `L_ac=S(N)N+O_A(N/L^A)` | **proved from lcm density + G170/G171 two-variable contour; mixed kernels have no residue** |
| low union carries exactly one Goldbach main | **proved structural lemma** |
| strict high–high residual is raw physical sum | **proved exact** |
| high–high `d=1` is absent | **false; it remains raw inside `H`, which is necessary** |
| complete smooth high–high shell zero mode | **inherited G171: arbitrary-log small** |
| same-parity high–high deletion | **legal for one-sided lower bounds before signed transforms** |
| same-parity deletion after local centering/Poisson-main subtraction | **not justified / generally sign-destroying** |
| Goldbach conjecture | **open** |

## Bottom line

Route099's central sign idea is sound after one missing piece is made explicit: the low boundary must be the **physical inclusion–exclusion union** `L_a+L_c-L_ac`, and that union must be evaluated as a whole.  With that correction, it contains the unique `mathfrak S(N)N` main and no part of that main remains attached to the strict high–high raw sum.

Therefore the strict-high–high residual has exactly the coefficient displayed in Route099, including the centered `d=1` terms, and same-Möbius-parity cells are genuinely favorable in the required one-sided lower bound.  This is a structural reduction, not a solution: the opposite-parity high–high packet still contains the full unresolved fixed-target parity obstruction at `N/log N` scale.