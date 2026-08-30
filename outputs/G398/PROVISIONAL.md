# G398 PROVISIONAL — blind complementary-modulus collar derivation

**Frozen before reading any `outputs/G374/{RESULT,TRACE}`.**

Date: 2026-08-30
Durable child: `goldbach-g398-260830`
Logical session: `s_120d45dcb4b24b4f82e8e556`

Status of this provisional note: **proved structural normalization + provisional arbitrary-log collar lemma from a cited small-modulus Möbius-in-AP theorem.** Goldbach remains OPEN.

Throughout
\[
L=\log N,\qquad R=\exp((\log\log(3N))^3),
\]
and `N` is a fixed adversarial even integer.

## 1. Starting point

Route127 leaves the derivative Type-II survivor, and Route144/G344 supplies the exact pivotal representation
\[
\sum_{p\le R}(\log p)\sum_{e\ge1}
\sum_{R/p<v\le R\atop (v,p)=1}\mu(v)
\sum_{P^+(h)\le R\atop q=p^evh\le Q_\partial}
\sum_{dk+qm=N}^{\rm Route127\ survivor}
\mu(d)\mu(m)\log k.
\tag{P1}
\]
The physical derivative slope satisfies `q>R`, and `Q_partial=N^{o(1)}`.

The primary small-modulus input is Murty--Vatwani, *A remark on a conjecture of Chowla*, JRMS 33 (2018), printed p.114: for every fixed `K>0`, uniformly for `q<=(log x)^K` and **all** residue classes `a`,
\[
\sum_{n\le x\atop n\equiv a\ (q)}\mu(n)
\ll_K x\exp(-c_K\sqrt{\log x}).
\tag{P2}
\]
Their Proposition 3, printed p.115, is the all-residue maximal Möbius BV theorem already used by Route127.

## 2. Exact complementary normalization

Fix a nonzero tuple in (P1) and put
\[
A=p^e h,
\qquad g=(d,m),\qquad d=gD,\qquad m=gn,
\qquad (D,n)=1.
\]
Because `mu(d)mu(m)!=0`, `g,D,n` are squarefree and pairwise coprime, and
\[
\mu(d)\mu(m)=\mu(D)\mu(n).
\tag{P3}
\]
The equation becomes, necessarily with `g|N`,
\[
Dk+Anv=N_0,\qquad N_0=N/g.
\tag{P4}
\]

The naive claim that `v` lies in one class modulo `D` is **false in general**. Define
\[
c=(D,A),\qquad D=cD_0,\qquad A=cA_0.
\]
Since `(D,n)=1`, (P4) has a solution only if `c|N_0`. Put `N_1=N_0/c`. Then
\[
D_0k+A_0nv=N_1,\qquad (D_0,A_0n)=1.
\tag{P5}
\]
Now set
\[
r=(D_0,N_1),\qquad D_0=rE,\qquad N_1=rN_2.
\]
Equation (P5) forces `r|v`. Write `v=rw`. Then
\[
Ek+A_0nw=N_2,
\tag{P6}
\]
with
\[
(E,A_0nN_2)=1.
\]
Hence `w` lies in exactly one **reduced** residue class modulo
\[
\boxed{E=\frac{D/(D,A)}{\gcd(D/(D,A),\,N/(g(D,A)))}}.
\tag{P7}
\]
Explicitly
\[
w\equiv N_2(A_0n)^{-1}\pmod E.
\tag{P8}
\]
Thus `E`, not `D`, is the theorem-facing complementary modulus. In particular every `D<=(log X)^K` is admissible whenever the free length is `X`, but larger `D` can also be admissible if the forced factors `c,r` are large.

## 3. Exact interaction with the Route127 projector

The Type-II projector must not be discarded. Put
\[
a=(g,A_0),\qquad g=aG_0.
\]
Since `c|D` and `(g,D)=1`, one has `(g,c)=1`. Also `(G_0,A_0)=1`.

For a solution of (P6), define
\[
s=(G_0,w),\qquad w=su,\qquad G=G_0/s.
\]
Because `E` is coprime to `g` and (P8) is reduced, `(E,u)=1`. Exactness of `s=(G_0,w)`, squarefreeness of `v`, and `(v,p)=1` give
\[
(u,G_0rp)=1.
\tag{P9}
\]
Equation (P6) is
\[
Ek+A_0nsu=N_2,
\tag{P10}
\]
so `u` lies in one reduced class modulo `E`.

Moreover, with the physical slope
\[
q=Av=cA_0rsu,
\]
one checks exactly that
\[
\boxed{\frac d{(d,q)}=GE.}
\tag{P11}
\]
Thus after the `(c,r,s)` layers are frozen, Route127's survivor condition is
\[
GE>\sqrt{\frac{N}{cA_0rsu}}\,\bigl(\log(N/(cA_0rsu))\bigr)^{-B}.
\tag{P12}
\]
For `q<=Q_partial=N^{o(1)}`, the right side is decreasing in `u` for all sufficiently large `N`, since its logarithmic derivative in `u` is
\[
-\frac12+\frac{B}{\log(N/q)}<0.
\]
Therefore the Route127 projector contributes only another interval endpoint in `u`.

All other inherited restrictions are also interval cuts after the outer variables are fixed:

- `R/p<v<=R`;
- dyadic `v~V`;
- the physical conditions `R<q<=Q_partial`;
- positivity `k>=1` in (P10);
- the Type-II condition (P12).

The weight
\[
\log k=\log\frac{N_2-A_0nsu}{E}
\]
is monotone on the physical interval and has endpoint size plus total variation `O(L)`.

## 4. Coprime small-modulus Möbius lemma

For the normalized inner sum one needs
\[
\sum_{u\in I\atop u\equiv b\ (E),\ (u,H)=1}\mu(u),
\qquad H=G_0rp,\qquad (E,H)=1.
\tag{P13}
\]
Here every prime of `G_0r` divides the fixed target `N`, while there is at most the one extra pivotal prime `p<=R`.

Use the exact convolution
\[
\mu(n)1_{(n,H)=1}
=(\mu*\rho_H)(n),
\qquad
\rho_H(t)=1_{P^+(t)\mid \operatorname{rad}(H)}.
\tag{P14}
\]
Because `(E,H)=1`, every `t` in (P14) is invertible modulo `E`. For a prefix of length `X`, split the `t`-sum at `sqrt X`.

For `t<=sqrt X`, the inner ordinary Möbius sum has length at least `sqrt X`; (P2), with one spare fixed modulus exponent, gives
\[
\ll \frac Xt\exp(-c\sqrt{\log X}).
\]
The reciprocal semigroup mass is
\[
\sum_{P^+(t)\mid H}\frac1t
=\prod_{\ell\mid H}(1-1/\ell)^{-1}
\ll \log L,
\tag{P15}
\]
using the standard `n/phi(n)` bound for the `N`-part and one harmless extra factor for `p`.

For `t>sqrt X`, the trivial inner count is `<=2X/t`. Put
\[
\eta=1/\log(2L).
\]
Rankin gives
\[
\sum_{t>\sqrt X\atop P^+(t)\mid H}\frac1t
\le X^{-\eta/2}
\prod_{\ell\mid H}(1-\ell^{-1+\eta})^{-1}.
\tag{P16}
\]
Since the primes of `H/p` divide `N`, their total logarithmic budget is at most `L`; for this `eta`, the Euler product in (P16) is only a fixed power of `log L`. The single extra prime `p<=R` is harmless. Consequently, for every fixed `J,K`, there is `C=C(J,K)` such that whenever
\[
\boxed{X\ge \exp(C(\log L)^2),\qquad E\le(\log X)^K,}
\tag{P17}
\]
then uniformly in the residue class and in all interval endpoints,
\[
\boxed{
\sum_{u\in I\atop u\equiv b\ (E),\ (u,H)=1}\mu(u)
\ll_{J,K} X L^{-J}.}
\tag{P18}
\]
Abel summation with `log k` costs one factor `L`.

This uses only the all-residue small-modulus ordinary-Möbius estimate (P2), an exact finite-Euler-factor expansion, and Rankin; no Cauchy/BDH and no target average are used.

## 5. Restoring compressed gcd layers

On a dyadic original collar `v~V`, the free normalized length is
\[
X\asymp \frac{V}{rs}.
\tag{P19}
\]
Split at `rs<=sqrt V`.

### 5.1 Long normalized length
If `rs<=sqrt V`, then `X>=sqrt V`. For fixed `K`, the condition
\[
E\le(\log V)^K
\]
implies `E<=(log X)^{K+1}` for all large `V`. Therefore (P18) applies provided
\[
\log V\ge C_{J,K}(\log L)^2.
\tag{P20}
\]

For fixed `(p,e,h,g,c,r,E,s,V)`, positivity gives
\[
n\ll \frac{N}{gAV}.
\tag{P21}
\]
The weighted `u`-sum is `O(LXL^{-J})`; using `X=V/(rs)` and then summing `n` costs
\[
\ll \frac{N L^{1-J}}{gA rs}
\tag{P22}
\]
per outer cell.

### 5.2 Compressed normalized length
If `rs>sqrt V`, use the trivial `u`-bound. The same ledger gives `NL/(gA rs)`. The weighted tail over the `g,r,s` divisor states has Euler product
\[
\prod_{\ell\mid N}
\left(1+\ell^{-1+\eta}+\ell^{-1}+\ell^{-2+\eta}\right)
\ll (\log L)^{O(1)},
\]
so Rankin yields
\[
\sum_{g,r,s\atop rs>\sqrt V}\frac1{grs}
\ll V^{-1/(2\log(2L))}(\log L)^{O(1)}.
\tag{P23}
\]
Thus this whole compressed part is `O_A(NL^{-A})` once
\[
\log V\ge C_A(\log L)^2.
\tag{P24}
\]

## 6. Complete outer-family ledger

The forced divisor `c=(D,A)` costs at most `tau(A)`. The reduced modulus family with
\[
E\le(\log V)^K
\]
costs at most `(log V)^K`. The reciprocal `g,r,s` ledger is a fixed power of `log L` as above.

For the pivotal/smooth representation,
\[
\sum_{p\le R}(\log p)
\sum_{e\ge1}\sum_{P^+(h)\le R}
\frac{\tau(p^eh)}{p^eh}
\ll (\log R)^3,
\tag{P25}
\]
and there are `O(log R)` dyadic `V` blocks. Therefore all representation, divisor, smooth-completion, reduced-modulus and dyadic families cost only
\[
(\log V)^K(\log R)^{O(1)}(\log L)^{O(1)},
\tag{P26}
\]
a fixed power of `loglog N`. Requesting a sufficiently large `J` in (P18) absorbs (P26) and the `log k` factor.

## 7. Provisional collar theorem

Fix final `A>0` and a fixed reduced-modulus exponent `K>0`. There exists `C_{A,K}` such that the exact pivotal Route127 Type-II contribution from dyadic collar blocks satisfying
\[
\boxed{
V\ge V_{A,K}:=\exp\!\big(C_{A,K}(\log\log N)^2\big)
}
\tag{P27}
\]
and
\[
\boxed{
E=\frac{D/(D,p^eh)}{\gcd(D/(D,p^eh),\,N/(g(D,p^eh)))}
\le(\log V)^K
}
\tag{P28}
\]
is
\[
\boxed{O_{A,K}(N(\log N)^{-A}).}
\tag{P29}
\]
In particular, the simpler sufficient condition `D<=(log V)^K` is covered.

This extends **strictly below** G344's `V>=sqrt R` diagonal-Mertens sector. Since
\[
\log R=(\log\log N)^3,
\]
one has
\[
V_{A,K}=R^{C_{A,K}/\log\log N}=R^{o(1)}.
\tag{P30}
\]
Hence every fixed-power collar `V>=R^delta` (`delta>0` fixed) is eventually inside (P27), including `V<sqrt R`.

## 8. Lowest threshold and attempted falsification below sqrt R

The square-root threshold is **not** a real stopping point for the complementary-modulus mechanism. The source error in (P2) is
\[
\exp(-c\sqrt{\log X}).
\]
To dominate an arbitrary prescribed power `L^{-A}=exp(-A log L)` one necessarily needs, at this theorem interface,
\[
\sqrt{\log X}\gg_A\log L,
\quad\text{i.e.}\quad
\log X\gg_A(\log L)^2.
\tag{P31}
\]
After the `rs` compression split, this gives precisely the order of threshold (P27).

Thus the provisional negative guardrail is not `sqrt R`; it is the much lower source-facing scale
\[
\boxed{V\asymp \exp(C_A(\log\log N)^2).}
\]
The present argument **cannot** yield arbitrary-log-in-`N` saving uniformly for
\[
\log V=o((\log\log N)^2),
\]
for example `V=(log N)^C`, because the classical error `exp(-c sqrt(log V))` is then too weak to beat every fixed power of `log N`. This is a theorem-interface failure, not an arithmetic counterexample.

## 9. Finite algebra check

Before freezing this note, an independent stdlib Python enumeration checked 79,235 exact finite tuples (`20<=N<=120` even, small `p,e,h,v,d,m`) and verified simultaneously:

- `g=(d,m)`, `D=d/g`, `(D,n)=1`;
- the forced `c|N/g` condition;
- `r|v` and the reduced congruence modulo `E`;
- the `s=(G0,w)` normalization and all coprimalities;
- normalized equation (P10);
- the exact identity `d/(d,q)=GE`.

Output: `PASS normalized tuples 79235`.

## 10. Blind provisional verdict

1. `v` in one class mod raw `D`: **false without correction**.
2. Exact theorem-facing modulus: **`E` in (P7)**.
3. Route127 projector after full gcd normalization: **interval cut**, not a destructive arithmetic subselection.
4. `(v,p)=1` and all other forced gcd exclusions: **compatible with small-modulus Möbius cancellation** through the exact finite-Euler-factor lemma.
5. Complete family restoration: **poly(`loglog N`) cost only** for fixed `K`.
6. Arbitrary-log deletion threshold: **`V>=exp(C_{A,K}(loglog N)^2)`**.
7. Exact reduced-modulus range: **`E<=(log V)^K`**, hence in particular `D<=(log V)^K`.
8. Extension below `sqrt R`: **YES, by a large margin**; every fixed `R^delta` collar is covered.
9. Extension all the way to polylogarithmic `V`: **not certified by this source; the zero-free error is too weak for arbitrary powers of `log N`.**
10. Goldbach: **OPEN**.
