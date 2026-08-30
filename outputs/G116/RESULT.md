# G116 RESULT — hostile audit of the full subpower infrastructure

Date: 2026-08-29
Durable child: `goldbach-g116-260829`
Logical session: `s_de97d1b0be0a5d77f93012dd`
Session run: `r_9634a2f7ba29f530ad4c8bc6`

## Verdict

**SURVIVES, after one proof-attribution repair.**

For
\[
L=\log N,\qquad \ell=\log\log(3N),\qquad
\alpha=\exp(\ell^3),\qquad K=(N-1)/\alpha,
\]
I could not find any place in the Route066 infrastructure that actually requires a fixed power `alpha=N^eta`.

The following statements can be proved unconditionally from classical maximal Bombieri--Vinogradov, the G106 strengthened Huang--Li/Goldston--Yildirim coefficient estimates, elementary divisor/totient bounds, and one additional zero-free-region coefficient lemma proved below:

1. for every fixed `A>0`,
   \[
   S_1(\alpha)=\mathfrak S(N)N+O_A(N/L^A);
   \]
2. for every fixed `A>0`,
   \[
   M_\triangle(N;\alpha)
   =-\mathfrak S(N)C_\mu(N)+O_A(N/L^A);
   \]
3. for every fixed `A>0`, there is a fixed `R(A)` such that every dyadic block
   \[
   H\ge \sqrt N L^{R(A)}
   \]
   satisfies
   \[
   \mathcal E_{\triangle,H}(N;\alpha)=O_A(N/L^A),
   \]
   uniformly all the way to the top blocks where `D=N/H` is only slightly larger than `alpha`;
4. the global `(k,N)>1` sector is `O_A(N/L^A)`;
5. summing the high-`k` estimate over all qualifying dyadic blocks loses only one logarithm, not a factor `K`;
6. all strict inequalities, floor/ceiling endpoints, singular-series constants, and `D/2` branch transitions are harmless at this cutoff.

The one correction is this:

> Route066 says, in effect, that G106 supplies the needed estimates for both `U_N` and `V_N` in the repaired Route011 main term. G106 directly proves the `V_N` estimate (via Huang--Li Lemma 2) and the `mu/phi` Lemma-1 estimates, but it does **not** directly prove the `U_N` estimate. The latter requires a separate Mertens-type zero-free-region argument. That argument works uniformly for every `R>=alpha` and gives the needed arbitrary logarithmic saving, so the Route066 conclusion survives.

Thus I found a documentation/proof-dependency gap, not a fatal mathematical obstruction.

This is **not** a proof of Goldbach. It only verifies the subpower low-side/mean/high-`k` infrastructure claimed in Route066. The centered surviving small-factor sector remains open.

---

## 1. Uniform asymptotic scales at the chosen alpha

The following four comparisons will be used repeatedly. For every fixed constants `A,C,c>0`,

\[
\alpha L^C
=\exp(\ell^3+C\ell)
=o(N/L^A),
\tag{1.1}
\]

\[
K L^C
=N\exp(-\ell^3+C\ell)
=o(N/L^A),
\tag{1.2}
\]

\[
\sqrt N L^C=o(N/L^A),
\tag{1.3}
\]

and

\[
\exp(-c\ell^{3/2}+C\ell)=o(L^{-A}).
\tag{1.4}
\]

Indeed `ell^3=o(L)` and `ell^(3/2)/ell -> infinity`. These elementary comparisons are the reason a subpower cutoff as large as `exp(ell^3)` still pays every fixed polylogarithmic loss while `K=N/alpha` still has arbitrary logarithmic saving over `N`.

G106 proves that, uniformly for `R>=alpha` (and here all relevant `R<=N`),

\[
\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)\log(1/d)g_N(d)}{\varphi(d)}
=\mathfrak S(N)+O_A(L^{-A}),
\tag{1.5}
\]

\[
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)}{\varphi(d)}\log(R/d)
=\mathfrak S(N)+O_A(L^{-A}),
\tag{1.6}
\]

\[
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)}{\varphi(d)}=O_A(L^{-A}).
\tag{1.7}
\]

The underlying error is
\[
(\log R)^C\ell^C e^{-c\sqrt{\log R}},
\]
whose worst value for `R>=alpha` is still bounded by (1.4), after absorbing the polynomial factors.

---

## 2. Low-divisor `S_1(alpha)`

Start from Huang--Li's exact squarefree expansion

\[
S_1(\alpha)
=\sum_{d\le\alpha}\mu(d)\log(1/d)
\sum_{\substack{b<\sqrt N\\[b^2,d]<N}}\mu(b)
\sum_{\substack{n<N\\n\equiv N\pmod{[b^2,d]}}}\Lambda(n).
\tag{2.1}
\]

Fix a requested final saving `A`, and choose
\[
B=L^u
\]
with a fixed `u=u(A)` large enough, say `u=A+10` plus any spare logarithms needed below.

### 2.1 Large b

Huang--Li's Section 3.1 bound is independent of the precise lower cutoff once `d<N`:

\[
S_{1,b>B}\ll \frac{NL^4}{B}.
\tag{2.2}
\]

Thus by increasing `u`, this is `O_A(N/L^A)`.

### 2.2 Nonprimitive pairs

For one pair `(b,d)`, put `q=[b^2,d]`. If `(q,N)>1`, `n\equiv N (mod q)`, and `Lambda(n) !=0`, then `n=p^j`; every prime dividing `(q,N)` must equal that same `p`. Hence if any term exists, its prime base is unique, and

\[
\sum_{j:p^j<N}\Lambda(p^j)\le L.
\]

The outside logarithm is at most `L`, and there are at most `alpha B` pairs. Therefore the very crude bound

\[
E_{\rm np,S1}\ll \alpha B L^2
\tag{2.3}
\]

is valid. By (1.1), this is `O_A(N/L^A)`. Even several extra logarithms would be harmless.

### 2.3 Dropping the intrinsic q<N condition

For the truncated family,

\[
q=[b^2,d]\le \alpha B^2
=\exp(\ell^3+O_A(\ell))<N
\tag{2.4}
\]

for all sufficiently large `N`, so `[b^2,d]<N` is automatic.

### 2.4 Bombieri--Vinogradov range and pair multiplicity

Group squarefree pairs `(b,d)` by `q=[b^2,d]`. Their multiplicity is at most `tau_3(q)`, exactly as in Huang--Li. Let `beta(P)` be a maximal-BV logarithmic loss exponent such that

\[
Q\le \frac{\sqrt N}{L^{\beta(P)}}
\Longrightarrow
\sum_{q\le Q}E^*(q)\ll_P N/L^P.
\]

Here

\[
Q=\alpha B^2=\exp(\ell^3+O_A(\ell)).
\]

Since `ell^3=o(L)`, for every fixed `P` and every fixed `beta(P)`,

\[
Q\le \sqrt N/L^{\beta(P)}
\tag{2.5}
\]

eventually. Huang--Li's `tau_3` Cauchy calculation therefore gives any requested fixed logarithmic saving in the AP discrepancy.

There is no hidden count of order `alpha B` after BV: the pairs are grouped by `q`, and the only multiplicity loss is `tau_3(q)`.

### 2.5 Endpoint N versus N-1

The original sum is `n<N`. If maximal BV is formulated with `psi(y;q,a)` and `y=N-1`, the main term is `(N-1)/phi(q)`, whereas Huang--Li write `N/phi(q)`. The difference is bounded crudely by

\[
\sum_{d\le\alpha}|\log d|\sum_{b\le B}\frac1{\varphi([b^2,d])}
\ll \alpha B L,
\tag{2.6}
\]

again `O_A(N/L^A)` by (1.1). Thus no floor or endpoint issue appears here.

### 2.6 Finite-b main coefficient

Huang--Li Lemma 3 extends the finite `b` sum to infinity with coefficient error bounded by

\[
\ll \frac{L^3\log L}{B}.
\tag{2.7}
\]

Its positive majorants only become smaller when the `d` range is reduced from a fixed power to `alpha`; the only part of their proof that originally needed `log N << log R` is the final coefficient completion. That completion is exactly replaced by G106 (1.5) at `R=alpha`.

Hence

\[
\sum_{d\le\alpha}\mu(d)\log(1/d)
\sum_{\substack{b\le B\\(bd,N)=1}}
\frac{\mu(b)}{\varphi([b^2,d])}
=\mathfrak S(N)+O_A(L^{-A}).
\tag{2.8}
\]

Multiplying by `N` and combining (2.2)--(2.8) proves

\[
\boxed{S_1(\alpha)=\mathfrak S(N)N+O_A(N/L^A).}
\tag{2.9}
\]

No fixed-power lower bound on `alpha` was used.

---

## 3. Exact triangular mean

After removing `(k,N)>1`, write `m=N-n` and

\[
x_m=\left\lceil\frac m\alpha\right\rceil-1.
\]

Then

\[
k<m/\alpha\iff k\le x_m
\tag{3.1}
\]

exactly, and

\[
M_\triangle
=\sum_{\alpha<m<N}\Lambda(N-m)\mu(m)J_N(m),
\]

\[
J_N(m)=\sum_{\substack{k\le x_m\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log(k/m).
\tag{3.2}
\]

Let
\[
R_0=\exp(C_A\ell^3)
\]
with any fixed positive `C_A` large enough for the chosen bookkeeping (indeed `C_A=1` already gives every fixed logarithmic order asymptotically).

### 3.1 Large x_m

For `x_m>=R_0`, decompose

\[
J_N(m)
=-\sum_{k\le x_m}\frac{\mu(k)}{\varphi(k)}\log(x_m/k)
-\log(m/x_m)
\sum_{k\le x_m}\frac{\mu(k)}{\varphi(k)},
\tag{3.3}
\]
with `(k,N)=1` in both sums.

Because
\[
x_m<m/\alpha\le x_m+1,
\]
when `x_m>=1`,
\[
\log(m/x_m)\le \log\alpha+O(1)=\ell^3+O(1).
\tag{3.4}
\]

Apply (1.6)--(1.7) with enough spare logarithmic saving. Uniformly for all `x_m>=R_0`,

\[
J_N(m)=-\mathfrak S(N)+O_A(L^{-A-3}).
\tag{3.5}
\]

Summing against `Lambda(N-m)` costs at most one trivial factor `L`, so the total large-range error is `O_A(N/L^A)` after asking for spare powers.

### 3.2 Small x_m

If `x_m<R_0`, then from (3.1)

\[
m<\alpha(R_0+1)
=\exp(O_A(\ell^3))=:M_0=N^{o(1)}.
\tag{3.6}
\]

Using
\[
\sum_{k\le x}\frac1{\varphi(k)}\ll\log(2x)
\]
and the trivial logarithm bound gives `J_N(m)<<L^2`. Therefore this entire range contributes at most

\[
M_0L^3=o(N/L^A).
\tag{3.7}
\]

To replace the truncated main term by the full
\[
C_\mu(N)=\sum_{n<N}\Lambda(n)\mu(N-n),
\]
one must also add the corresponding `-S(N)` mass from `m<=M_0`. Using the harmless uniform bound `S(N)<<L`, this is at most `M_0L^2`, again covered by (3.7).

Thus

\[
\boxed{
M_\triangle(N;\alpha)
=-\mathfrak S(N)C_\mu(N)+O_A(N/L^A).
}
\tag{3.8}
\]

The small-`x_m` mass is therefore genuinely subpower and does not require `alpha=N^eta`.

---

## 4. Global nonprimitive k sector

In the raw triangular high-divisor expression, for `(k,N)>1`, the congruence `n\equiv N (mod k)` forces every von-Mangoldt-supported `n=p^j` to have base `p` dividing `N`. If a term exists, `(k,N)` cannot contain two distinct primes. For each fixed `k`, the total `Lambda` mass of possible powers is `O(L)`, and the logarithmic weight is `O(L)`. Hence

\[
E_{\rm np,global}\ll K L^2
\tag{4.1}
\]

(up to harmless extra fixed powers if one uses a rougher count). By (1.2),

\[
\boxed{E_{\rm np,global}=O_A(N/L^A).}
\tag{4.2}
\]

This is one of the places where a fixed polylogarithmic `alpha` would fail to give every logarithmic order, but `exp(ell^3)` is already much larger than every fixed power of `L` and is therefore sufficient.

---

## 5. The missing U_N lemma

This is the only genuine proof-dependency gap I found in Route066.

For squarefree `(d,N)=1`, define

\[
h(d)=\prod_{p\mid d}
\left(1-\frac1{p(p-1)}\right)^{-1},
\]

\[
U_N(R)=\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\mu(d)h(d)\log d.
\tag{5.1}
\]

Route011/G44 uses
\[
U_N(R)\ll R e^{-c\sqrt{\log R}}
\]
in a fixed-power range. Route066 needs an `N`-uniform sharpened version down to `R=alpha`. G106 did not directly prove this exact sum, so I now do so.

### 5.1 Dirichlet series

Put
\[
\rho(p)=h(p)=\frac{p(p-1)}{p^2-p-1}
=1+\frac1{p^2-p-1}.
\]
For `sigma>1`,

\[
F_N(s)=\mathcal A(N)
\sum_{\substack{d\ge1\\(d,N)=1}}
\frac{\mu(d)h(d)}{d^s}
=\mathcal A(N)\prod_{p\nmid N}(1-\rho(p)p^{-s}).
\tag{5.2}
\]

Factor

\[
F_N(s)=\zeta(s)^{-1}H_N^U(s),
\tag{5.3}
\]

where
\[
H_N^U(s)=\mathcal A(N)
\prod_{p\mid N}(1-p^{-s})^{-1}
\prod_{p\nmid N}
\frac{1-\rho(p)p^{-s}}{1-p^{-s}}.
\tag{5.4}
\]

For a generic prime,

\[
\frac{1-\rho(p)p^{-s}}{1-p^{-s}}-1
=-\frac{p^{-s}}{(p^2-p-1)(1-p^{-s})}.
\tag{5.5}
\]

Thus on `Re(s)>=3/4` the generic product and its first derivative converge absolutely and uniformly.

The only `N`-dependent growth is
\[
\prod_{p\mid N}(1-p^{-s})^{-1}.
\]
On the shifted contour `sigma>=1-delta`, the G106 product-constraint argument applies verbatim:

\[
\sum_{p\mid N}p^{-1+\delta}\ll\log\ell,
\qquad
\sum_{p\mid N}(\log p)p^{-1+\delta}\ll\ell
\tag{5.6}
\]
provided `delta*ell=O(1)`. Hence

\[
|H_N^U(s)|+|(H_N^U)'(s)|\ll \ell^C.
\tag{5.7}
\]

### 5.2 Zero-free contour and Perron

Since
\[
F_N'(s)
=-\mathcal A(N)
\sum_{(d,N)=1}\frac{\mu(d)h(d)\log d}{d^s},
\]
Perron for `F_N'` at
\[
\sigma_0=1+1/\log R
\]
and height
\[
T=\exp(\sqrt{c_0\log R})
\]
recovers `U_N(R)` up to
\[
O\!\left(R(\log R)^C/T+\log R\right).
\tag{5.8}
\]
The coefficient bound is easy because `h(d)` is uniformly bounded: `h(p)=1+O(p^{-2})`, so `h(d)<=prod_p(1+O(p^{-2}))<<1`.

Shift to
\[
\sigma_1=1-\delta,
\qquad
\delta=c_0/\log T\asymp1/\sqrt{\log R}.
\]
No residue is crossed: `1/zeta(s)` has a zero, not a pole, at `s=1`, and `F_N'` is analytic there.

As in G106, use `Z(s)=1/zeta(s)` and `Z'(s)` on the zero-free rectangle, treating the bounded low-height region separately. Equations (5.7) give
\[
F_N'(s)\ll \ell^C(\log T)^C.
\]
Thus vertical and horizontal integrals are bounded by

\[
R(\log R)^C\ell^C e^{-c\sqrt{\log R}}.
\tag{5.9}
\]

For every `R>=alpha`, `delta*ell=O(ell^{-1/2})`, and (1.4) turns (5.8)--(5.9) into the uniform statement

\[
\boxed{
U_N(R)=O_A(R/L^A),\qquad \alpha\le R\le N.
}
\tag{5.10}
\]

This is exactly the missing estimate needed for the top Route011 blocks.

For comparison, the other Route011 coefficient is

\[
V_N(R)=\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)h(d)\log d}{d}.
\]
Since for squarefree `d`
\[
h(d)/d=g_N(d)/\varphi(d),
\]
G106 Lemma 2 gives directly

\[
\boxed{V_N(R)=-\mathfrak S(N)+O_A(L^{-A})}
\tag{5.11}
\]
uniformly for `R>=alpha`.

---

## 6. Route011 high-k blocks, including D near alpha

Let a dyadic block satisfy
\[
H\ge\sqrt N L^{R},\qquad D=N/H.
\]
The exact physical `d` range is
\[
\alpha<d<D.
\]
If it is empty there is nothing to prove.

### 6.1 Block mean

After swapping `m,k`, a nonempty block is a difference of two initial `mu/phi` sums whose cutoffs are both comparable with `H`. Since `H>=sqrt N L^R`, the original fixed-power Goldston--Yildirim range already applies, and the common `-S(N)` terms cancel. Partial top blocks cause no problem: the lower cutoff is `ceil(H)-1`, the upper is `min(x_m,ceil(2H)-1)`, and both are `asymp H` whenever the block is nonempty.

Hence
\[
M_H=O_A(N/L^A)
\tag{6.1}
\]
for every fixed `A` after taking spare logarithms.

### 6.2 Exact squarefree expansion and prime interval

On squarefree support,
\[
\mu(k)\mu(kd)=\mu^2(kd)\mu(d),
\qquad
\log(k/kd)=-\log d.
\]
Expanding
\[
\mu^2(dk)=\sum_{b^2\mid dk}\mu(b)
\]
and writing
\[
b=gc,\qquad g=(b,d),\qquad g\mid d,\qquad(c,d)=1
\]
gives exactly
\[
k=gc^2\ell_1,
\qquad
q=dgc^2=[d,b^2].
\tag{6.2}
\]
The prime interval is
\[
\max(0,N-2dH)<n\le N-dH,
\qquad n\equiv N\pmod q,
\tag{6.3}
\]
whose endpoints are independent of `g,c`.

### 6.3 g,c tails and classical BV

Truncate
\[
G=L^u,\qquad C=L^v.
\]
G44's direct one-block estimates give
\[
T_{g>G}\ll NL^3/G,
\qquad
T_{c>C}\ll NL^3/C,
\tag{6.4}
\]
and the same bounds extend the truncated AP main term back to the full Euler products.

The remaining moduli satisfy
\[
q\le DGC^2.
\]
Choose a maximal-BV saving exponent `P`, then choose
\[
R(A)\ge\beta(P)+u+2v
\]
with enough fixed slack. Since `D<=sqrt N/L^{R(A)}`, every truncated modulus is in classical maximal BV. Grouping triples by `q` costs at most `tau_3(q)`, and the G44 Cauchy argument yields `O_A(N/L^A)` per block.

Nothing here depends on `K` except whether the block exists.

### 6.4 Nonprimitive block terms

If `(dk,N)>1` and `Lambda(N-dk)!=0`, then `N-dk=p^j` for a prime `p|N`. A crude count by `d<D`, possible prime powers, and logarithmic weights gives
\[
E_{\rm np,H}\ll D L^C
\le \sqrt N L^C
=o(N/L^A)
\tag{6.5}
\]
for every fixed `A`. This remains true, and becomes much smaller, in top blocks where `D~alpha`.

### 6.5 Corrected AP main term and the top-block transition

After removing `(q,N)>1`, retain `(d,N)=1` and `(c,N)=1`. The corrected full main term is

\[
-\mathcal A(N)
\sum_{\substack{\alpha<d<D\\(d,N)=1}}
\mu(d)h(d)\log d\,\frac{W_H(d)}d,
\]
where
\[
W_H(d)=
\begin{cases}
dH,&d\le D/2,\\
N-dH,&D/2<d<D.
\end{cases}
\tag{6.6}
\]

If `D>=2alpha`, the coefficient is exactly

\[
H\{U_N(D/2)-U_N(\alpha)\}
+N\{V_N(D)-V_N(D/2)\}
-H\{U_N(D)-U_N(D/2)\}.
\tag{6.7}
\]

If
\[
\alpha<D<2\alpha,
\]
the top-block formula is exactly

\[
N\{V_N(D)-V_N(\alpha)\}
-H\{U_N(D)-U_N(\alpha)\}.
\tag{6.8}
\]

I independently stress-tested (6.7)--(6.8) with 5000 randomized strict-endpoint cases using arbitrary coefficients; all passed. This is only finite corroboration, while the algebra above is the proof.

In (6.7), every cutoff `alpha,D/2,D` is at least `alpha`. In (6.8), the only cutoffs are `alpha,D`, again at least `alpha`. Thus (5.10)--(5.11) apply uniformly even when `D/alpha ->1`.

The `-S(N)` constants in the two `V_N` values cancel **exactly**. The remaining errors are:

- `N*O_A(L^{-A})` from the `V_N` differences;
- `H*O_A(R/L^A)` from each `U_N(R)`.

For `R=D` or `D/2`, `HR<=N`. For the lower endpoint `R=alpha`:

- in (6.7), `D>=2alpha`, so `H alpha=N alpha/D<=N/2`;
- in (6.8), `D>alpha`, so `H alpha=N alpha/D<N`.

Therefore every `U_N` contribution is `O_A(N/L^A)`. There is no hidden `H alpha` blowup.

This proves

\[
\boxed{
H\ge\sqrt N L^{R(A)}
\Longrightarrow
\mathcal E_{\triangle,H}(N;\alpha)=O_A(N/L^A)
}
\tag{6.9}
\]
uniformly through the top blocks.

---

## 7. Dyadic aggregation and K

Although
\[
K=N/\alpha=N^{1-o(1)}
\]
is very large, the number of dyadic blocks below `K` is only
\[
O(\log K)=O(L).
\tag{7.1}
\]

Thus, to sum all high blocks, apply (6.9) with target exponent `A+2`. Then

\[
\sum_{\substack{H\text{ dyadic}\\H\ge\sqrt N L^{R(A+2)}}}
\mathcal E_{\triangle,H}
=O(N/L^{A+1}).
\tag{7.2}
\]

There is no multiplication by `K`. The only place a literal `K` count enters is the crude global nonprimitive sector, already handled by (4.2).

Hence the enlarged complementary-modulus range caused by subpower `alpha` does not destroy the high-`k` BV wedge.

---

## 8. Floors, strict inequalities, and singular-series factors

The requested endpoint audit found no surviving problem.

1. **Triangular cutoff:**
   \[
   k<m/\alpha\iff k\le\lceil m/\alpha\rceil-1
   \]
   exactly.
2. **Top cutoff `k<K`:** for a contributing von-Mangoldt term `n>=2`, `m=N-n<=N-2`, hence
   \[
   k<m/\alpha<(N-1)/\alpha=K.
   \]
   So the top cutoff is redundant after swapping whenever a term actually contributes.
3. **High-block upper endpoint `d=D`:** if `D` is an integer, the piecewise weight `N-dH` is zero at `d=D`; using `U_N(D),V_N(D)` therefore creates no boundary term.
4. **The `d=D/2` join:** both formulas give the same weight `dH=N/2`, so either side convention is exact.
5. **S1 endpoint `n<N`:** the possible `N` versus `N-1` main-length discrepancy is bounded by (2.6).
6. **Singular series:** in `V_N` the potentially large `-S(N)` constants cancel exactly before any estimate. In the triangular small-mass completion one only needs the crude bound `S(N)<<L`, absorbed by the subpower cardinality. No unaccounted multiplication by `S(N)` destroys an arbitrary-log error.

---

## 9. Hostile checklist requested by G116

| possible hidden fixed-power use | verdict |
|---|---|
| count of `(d,b)` pairs in `S1` | safe; nonprimitive count `alpha B polylog`, BV grouped by `q` with `tau_3(q)` multiplicity |
| coefficient lemma at `R=alpha` | safe by G106; error `exp(-c ell^(3/2)+O(ell))` |
| finite-b Euler-product extension | safe; source tail is polylog/B and positive majorants only improve |
| small-`x_m` mass | safe; support size `alpha R0=exp(O_A(ell^3))=N^o(1)` |
| `K=N/alpha` raw aggregation | safe only for nonprimitive sector because `K polylog=N exp(-ell^3+O(ell))`; high blocks are not summed one-by-one over k |
| dyadic block count | safe; only `O(log N)` blocks |
| high-k top blocks `D~alpha` | safe after proving the missing `U_N` lemma; `V_N` constants cancel exactly |
| `H U_N(alpha)` factor | safe; always `H alpha<N` in a nonempty top block |
| high-block nonprimitive sector | safe; `D polylog<=sqrtN polylog` |
| classical BV modulus range in `S1` | safe; `alpha B^2=exp(ell^3+O_A(ell))<<sqrtN/L^C` |
| classical BV modulus range in Route011 | safe; controlled by `DGC^2`, independent of how large `K` is |
| singular-series growth | safe; exact cancellation in `V_N`; only crude `S(N)<<L` elsewhere |
| floor/strict endpoints | safe; exact formulas above |
| need for EH | none in the infrastructure audited here |
| need for `alpha=N^eta` | none found |

---

## 10. Classification

- G106 strengthened Lemma 1 and Lemma 2 down to `R>=alpha`: **accepted from independent G106 audit and primary-source contour reconstruction**.
- `S_1(alpha)` with `alpha=exp(ell^3)`: **proved_lemma** from classical maximal BV + G106 + Huang--Li's elementary finite-b argument.
- triangular mean at this `alpha`: **proved_lemma**.
- global nonprimitive `k` sector: **proved_lemma / negligible**.
- Route066 attribution “G106 covers `U_N`”: **false as stated**.
- new uniform `U_N(R)=O_A(R/L^A)` for `R>=alpha`: **proved_lemma** by the zero-free-region Perron argument in Section 5.
- corrected Route011 high-`k` block through `D~alpha`: **proved_lemma**, conditional only on standard classical maximal BV and the coefficient lemmas now proved/audited.
- aggregation of all high blocks: **proved_lemma**, one logarithm loss.
- complete Route066 subpower infrastructure package: **survives hostile audit after the U_N dependency repair**.
- Goldbach conjecture: **open**.

## Bottom line

The feared fixed-power dependence does not reappear in `S1`, the triangular mean, `K`-aggregation, nonprimitive sectors, or Route011 top blocks. The choice

\[
\boxed{\alpha=\exp((\log\log N)^3)}
\]

is large enough to dominate every fixed power of `log N` in denominator-sensitive crude counts, while its coefficient zero-free-region scale

\[
\exp(-c\sqrt{\log\alpha})
=\exp(-c(\log\log N)^{3/2})
\]
beats every fixed `log^{-A}N`.

The only hidden gap was that the repaired high-`k` main term needs a third coefficient family `U_N` not literally contained in G106. Its Dirichlet series has the same benign `p|N` finite Euler factor and an even more strongly convergent generic factor, so the same actual-contour argument proves the required uniform bound. After adding that lemma, Route066's full subpower infrastructure is internally consistent and unconditional at the claimed `N/log^A N` accuracy.
