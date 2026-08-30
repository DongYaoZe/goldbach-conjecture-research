# G250 RESULT — complementary-divisor / tiny-m attack on the Route117 post-BV survivor

**Status:** `proved_lemma` + `open barrier`  
**Goldbach status:** OPEN. This note does **not** prove binary Goldbach.

## 1. Executive conclusion

The large-`bd`, tiny-`m` sector left by Route117/G242 admits an exact complementary-divisor reassembly that was not used in the parent route.

For fixed `m`, aggregate `q=bd`. The large-`d` coefficient is

\[
H_m(q):=\sum_{\substack{d\mid q\\dm>Q}}\mu(d)\log(q/d).
\]

Using the exact identity

\[
\sum_{d\mid q}\mu(d)\log(q/d)=\Lambda(q),
\]

one gets

\[
\boxed{
H_m(q)=\Lambda(q)-
\sum_{\substack{d\mid q\\dm\le Q}}\mu(d)\log(q/d).
}
\tag{1}
\]

The complementary piece `dm<=Q` can be regrouped with modulus `r=md<=Q` and is then controlled, with its divisor multiplicity, by the **same maximal Möbius Bombieri--Vinogradov theorem** used in Routes111/117. After choosing the Route111 collar exponent strong enough for the desired final log saving, that whole complementary term is `O_A(N(log N)^(-A))`.

Consequently, every tiny-`m` block is, up to arbitrary logarithmic saving,

\[
\boxed{
-\sum_{m\sim M}\sum_q \Lambda(q)\mu(N-mq)
}
\tag{2}
\]

with the inherited central and post-BV restrictions. In the target range `M<=sqrt(N)/polylog(N)`, the `q=p^k`, `k>=2`, terms are power-saving, so (2) further reduces to

\[
\boxed{
-\sum_{m\sim M}\sum_p (\log p)\mu(N-mp).
}
\tag{3}
\]

This is a genuine structural gain, but **it does not delete any whole nonempty dyadic tiny-`m` range with currently audited tools**. Instead it identifies the obstruction more sharply: the residual is a fixed-target prime--Möbius correlation.

For `m=2` and the infinite subsequence `N\equiv0\pmod4`, writing `H=N/2`, the obstruction becomes

\[
\boxed{
\sum_p (\log p)\mu(H-p)
}
\tag{4}
\]

(up to the inherited central range and `O_A(N(log N)^(-A))`). Thus aggregating `b,d` does not remove the parity obstruction; it converts the explicit two-Möbius affine slice into a prime--Möbius additive correlation.

---

## 2. Input normal form

Let

\[
L=\log N,\qquad X_0=N/L^C,\qquad C=A+4,
\]

and let

\[
Q=N^{1/2}L^{-B_0},\qquad Q_*=N^{1/2}L^{-B_*}
\]

be respectively the Route111 Möbius threshold and the G242 post-BV `bd` threshold. The endpoint work of G238/G242 allows us to work in

\[
X_0<bdm<N-X_0
\]

at arbitrary-log cost.

The Route117/G242 survivor is

\[
S=-\!\sum_{\substack{b,d,m\\m\ge2,\ b\ge2\\dm>Q,\ bd>Q_*\\X_0<bdm<N-X_0}}
(\log b)\mu(d)\mu(N-bdm).
\tag{5}
\]

The task is the highly unbalanced sector `m=M` or `m\asymp M` with `M` below `N^{1/2}` by polylogarithmic factors.

---

## 3. Exact complementary-divisor identity

Fix a dyadic interval

\[
I_M=(M,2M]\cap[2,\infty)
\]

and put `q=bd`. Define

\[
\mathcal Q_m:=\{q:q>Q_*,\ X_0<mq<N-X_0\}.
\]

Then the `M`-block of (5) is exactly

\[
S_M=-\sum_{m\in I_M}\sum_{q\in\mathcal Q_m}
H_m(q)\mu(N-mq),
\tag{6}
\]

where `H_m` is as in (1). Therefore

\[
S_M=-P_M+E_M,
\tag{7}
\]

with

\[
P_M:=\sum_{m\in I_M}\sum_{q\in\mathcal Q_m}
\Lambda(q)\mu(N-mq),
\tag{8}
\]

and

\[
E_M:=\sum_{m\in I_M}\sum_{\substack{d\\md\le Q}}\mu(d)
\sum_{\substack{b\\db\in\mathcal Q_m}}
(\log b)\mu(N-mdb).
\tag{9}
\]

This is an **exact identity**. No absolute values, Cauchy--Schwarz, or heuristic factorisation have been used.

A useful parity diagnostic is that if `q` is prime and `q>Q/m`, then `H_m(q)=0` pointwise: the only large divisor is `d=q`, whose weight is `log(q/q)=0`. In (1), the nonzero `Lambda(q)` is exactly cancelled by the complementary `d=1` term. The prime signal only appears after the complementary part is shown to be small *after correlation* with `mu(N-mq)`.

---

## 4. Rigorous deletion of the complementary piece

Let

\[
\mathcal E_N(r):=\max_{a\bmod r}\max_{Y\le N}
\left|\sum_{\substack{n\le Y\\n\equiv a\pmod r}}\mu(n)\right|.
\]

In (9) set `r=md`. Then `r<=Q`. For each fixed factorisation `r=md`, the allowed `b` values form one interval, and `n=N-rb` lies in one residue class modulo `r`. Abel summation for the monotone weight `log b` gives

\[
\left|\sum_{b\in I}(\log b)\mu(N-rb)\right|
\ll L\,\mathcal E_N(r).
\tag{10}
\]

For each `r`, there are at most `tau(r)` relevant factorizations `r=md`. Hence

\[
|E_M|\ll L\sum_{r\le Q}\tau(r)\mathcal E_N(r).
\tag{11}
\]

Murty--Vatwani Proposition 3 states that for every `K>0` there exists `B_MV(K)` such that

\[
\sum_{r\le N^{1/2}L^{-B_{MV}(K)}}\mathcal E_N(r)
\ll_K NL^{-K}.
\tag{12}
\]

Route111 allows the collar exponent to be chosen afresh for every requested final saving. Choose

\[
K=2A+12,\qquad J=A+8,
\]

and take `B_0>=B_MV(K)`. Split (11) according to `tau(r)<=L^J` and `tau(r)>L^J`.

For the low-divisor part, (12) yields

\[
L^{J+1}\sum_{r\le Q}\mathcal E_N(r)
\ll NL^{J+1-K}=NL^{-A-3}.
\tag{13}
\]

For the high-divisor part, use

\[
\mathcal E_N(r)\le N/r+1,
\quad
\tau(r)\mathbf1_{\tau(r)>L^J}\le \tau(r)^2L^{-J},
\]

and the standard moments

\[
\sum_{r\le X}\frac{\tau(r)^2}{r}\ll L^4,
\qquad
\sum_{r\le X}\tau(r)^2\ll XL^3.
\]

Then

\[
\begin{aligned}
L\sum_{\substack{r\le Q\\\tau(r)>L^J}}
\tau(r)\mathcal E_N(r)
&\ll L^{1-J}\left(NL^4+QL^3\right)\\
&\ll NL^{-A-3}.
\end{aligned}
\tag{14}
\]

Therefore

\[
\boxed{E_M\ll_A NL^{-A-3}}
\tag{15}
\]

uniformly in the dyadic block `M`. An additional dyadic sum still leaves arbitrary logarithmic saving.

**Constructive gain:** the entire complementary-divisor term in (1) is deleted. The unresolved object is exactly `P_M`.

---

## 5. Prime-power cleanup

Write `P_M=P_M^{(p)}+P_M^{(pp)}`, where `P_M^{(pp)}` contains `q=p^k`, `k>=2`. Dropping all interval restrictions,

\[
|P_M^{(pp)}|
\le\sum_{m\sim M}\sum_{\substack{p^k\le N/m\\k\ge2}}\log p.
\]

Elementary Chebyshev bounds imply

\[
\sum_{\substack{p^k\le X\\k\ge2}}\log p\ll X^{1/2}L^2,
\]

so

\[
|P_M^{(pp)}|\ll (NM)^{1/2}L^2.
\tag{16}
\]

For `M<=N^{1/2}L^{O(1)}`, in particular throughout the task's `M<=N^{1/2}/polylog(N)` regime,

\[
(NM)^{1/2}L^2\le N^{3/4}L^{O(1)}=O_A(NL^{-A})
\]

for every fixed `A`. Hence

\[
\boxed{
S_M=-\sum_{m\sim M}\sum_{\substack{p\in\mathcal Q_m\\p\text{ prime}}}
(\log p)\mu(N-mp)+O_A(NL^{-A}).
}
\tag{17}
\]

This is the clean tiny-`m` normal form.

---

## 6. Exact logarithmic geometry of the tiny-m range

From centrality, for `m<=2M`,

\[
q>X_0/m\ge X_0/(2M).
\]

Thus the post-BV condition `q>Q_*` is automatic whenever

\[
M<\frac{X_0}{2Q_*}
=\frac12 N^{1/2}L^{B_*-C}.
\tag{18}
\]

Equivalently, any fixed

\[
D>\max(C-B_*,0)
\]

ensures that all `M<=N^{1/2}L^{-D}` lie wholly in the genuinely large-`q` survivor for sufficiently large `N`.

So there is no hidden overlap that would let G242's `bd<=Q_*` estimate remove the genuinely tiny-`m` range.

---

## 7. How much of the M-range is actually deleted?

There are two distinct answers.

### 7.1 Substructure deleted

For **every** dyadic `M`, the small-complement term in (1) is deleted by (15). In the requested tiny-`m` range, proper prime powers are also deleted by (16).

### 7.2 Whole dyadic M-blocks deleted

Using the audited unconditional inputs, **no nonempty asymptotic dyadic range**

\[
2\le M\le N^{1/2}/\operatorname{polylog}N
\]

can currently be shown to contribute `O_A(NL^{-A})` (or even the required `o(N/L)`) as a whole.

Thus the largest certified whole-`M` deletion range is **empty**. The advance is a normal-form theorem: every such block is reduced to (17).

---

## 8. Why the natural existing tools stop at (17)

### 8.1 Maximal Möbius BV

If `p` is fixed in (17), the `m`-sum is a Möbius progression modulo `p`; but (18) puts `p` beyond the square-root/polylog BV range. If `m` is fixed, the variable is prime-weighted and the object is a prime--Möbius correlation, not the unweighted progression in Proposition 3. A second application of the same BV theorem is therefore illegal.

### 8.2 Davenport

For fixed `m`, Fourier inversion pairs a Möbius exponential sum with a von-Mangoldt exponential sum. Davenport gives arbitrary logarithmic saving in the `L^infty` norm of the Möbius factor, but Parseval gives only square-root scale for the `L^1` norm of the von-Mangoldt factor. The direct estimate has the shape

\[
NL^{-K}(N/m\cdot L)^{1/2},
\]

which loses a polynomial `N^{1/2}` for fixed/tiny `m`. Arbitrarily many **fixed** logarithms cannot overcome this.

### 8.3 Reciprocal-zeta cancellation

Equation (1) exhausts the obvious `mu*log` identity. Once the complementary term is proved BV-small, what remains is `Lambda`, not another reciprocal-zeta factor. Trying to preserve the `mu(d)` cancellation instead leaves the second sign `mu(N-mbd)` tied to the same product and returns to the two-sign problem.

### 8.4 Fouvry--Radziwiłł / Wright

Their unbalanced-convolution theorems estimate arithmetic-progression discrepancies of multiplicative convolutions

\[
\sum_{q\sim Q_{mod}}
\left|\sum_{mn\equiv a\ (q)}\alpha_m\beta_n-\text{expected}\right|,
\]

with one short factor satisfying a Siegel--Walfisz/equidistribution condition and explicit support inequalities. G250 instead has the fixed-target additive/reflected correlation

\[
\sum_{m\sim M}\sum_p (\log p)\mu(N-mp).
\]

There is no independent AP modulus to which those theorems apply while retaining control of the Möbius reflection. This is a theorem-interface mismatch, not merely an omitted parameter optimization.

### 8.5 Iwaniec's prime-modulus large sieve

Iwaniec's 2022 theorem is a second-moment large sieve for exponential/character sums over prime moduli; its strongest log-improved versions impose rough-support/small-prime-mass conditions. Treating `p` in (17) as the modulus gives one selected residue `N mod p` of Möbius over a short interval. The theorem does not supply the needed selected-residue Möbius cancellation, and a generic large-sieve conversion is too weak in the `p>sqrt(N)/polylog` regime.

### 8.6 Shift-averaged results

Lichtman's `Averages of the Möbius function on shifted primes` explicitly calls the fixed-shift cancellation

\[
\sum_{p\le X}\mu(p+h)=o(\pi(X))
\]

a folklore conjecture and proves it only after averaging over a growing set of shifts. G250 is pointwise in the fixed target `N`, so this does not close (17).

---

## 9. Explicit fixed-M affine two-sign obstruction

Before aggregation, a single fixed `m` contributes

\[
\boxed{
S_m=-\sum_{\substack{b,d\\dm>Q,\ bd>Q_*\\X_0<bdm<N-X_0}}
(\log b)\mu(d)\mu(N-bdm).
}
\tag{19}
\]

This is the requested explicit affine two-sign obstruction. The complementary-divisor calculation proves that exact aggregation of `b,d` does **not** bound it; it yields

\[
\boxed{
S_m=-\sum_{\substack{p>Q_*\\X_0<mp<N-X_0}}
(\log p)\mu(N-mp)+O_A(NL^{-A}).
}
\tag{20}
\]

For `m=2` and `N\equiv0\pmod4`, write `H=N/2`. For odd `p`, `H-p` is odd, hence

\[
\mu(N-2p)=\mu(2(H-p))=-\mu(H-p).
\]

Therefore

\[
\boxed{
S_2=\sum_{\substack{p>Q_*\\X_0<2p<N-X_0}}
(\log p)\mu(H-p)+O_A(NL^{-A}).
}
\tag{21}
\]

This is a fixed-target additive Möbius--von-Mangoldt correlation. The infinite subsequence `N\equiv0 mod 4` already prevents any claimed uniform deletion of the `m=2` layer from serving as a proof for all even `N`.

A parity-free alternative is `m=3`, where (20) is directly the affine prime--Möbius correlation

\[
-\sum_p(\log p)\mu(N-3p).
\]

---

## 10. Final assessment

1. **New rigorous reduction:** the large-`bd`, tiny-`m` Route117 sector admits an exact complementary-divisor identity. After weighted maximal Möbius BV, it collapses to a prime--Möbius fixed-target correlation.
2. **Exact log ledger:** with `K=2A+12`, `J=A+8`, and a Route111 cutoff exponent at least `B_MV(K)`, the complementary term is `O_A(NL^{-A-3})` per dyadic block.
3. **Tiny-m geometry:** if `M < (1/2)N^{1/2}L^{B_*-C}`, the post-BV condition `bd>Q_*` is automatic from centrality.
4. **Prime powers:** contribute `O((NM)^{1/2}L^2)`, hence arbitrary-log negligibly for `M<=N^{1/2}/polylog`.
5. **No whole-M deletion:** no nonempty tiny-`m` dyadic range is currently bounded away using Murty--Vatwani BV, Davenport, reciprocal-zeta cancellation, Iwaniec's prime-modulus large sieve, or the current Fouvry--Radziwiłł/Wright unbalanced-convolution theorems.
6. **Sharp obstruction:** fixed `m=2` on `N\equiv0 mod4` is equivalent, up to arbitrary-log error, to the additive prime--Möbius correlation (21).

So G250 does **not** close Route117, but it improves its diagnosis: the highly unbalanced survivor is not merely a messy three-variable tail. After an exact legal reassembly, its hard core is a fixed-target prime--Möbius parity correlation.
