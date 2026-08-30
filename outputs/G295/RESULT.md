# G295 RESULT — pivotal-prime factorization and the exact derivative Type-II survivor

**Status:** partial positive result + sharp negative frontier. The one-toggle coefficient admits an exact pivotal-prime/R-rough factorization, and the complete actual-modulus Type-I range of its first derivative correlation is negligible. This genuinely deletes a gcd-heavy region above the Route111 square-root collar. It does **not** delete the full correlation: a signed fixed-target Type-II aggregate survives. Goldbach remains **OPEN**.

Throughout,

\[
R=\exp((\log\log(3N))^3),\qquad L=\log N,
\]

and the even target `N` is fixed and adversarial.

## 1. Definitions and exact boundary factorization

Use Route118 notation

\[
b_R(s)=\mu(s)1_{s\le R},\qquad
h_R(h)=1_{P^+(h)\le R},\qquad
c_R=b_R*h_R.
\]

Let

\[
r_R(z):=(h_R*\mu)(z)=\mu(z)1_{P^-(z)>R},
\tag{295.1}
\]

with `P^-(1)=+infinity`, and let

\[
\Lambda_{\le R}(n)=
\begin{cases}
\Lambda(n),&n=p^j\text{ with }p\le R,\\
0,&\text{otherwise}.
\end{cases}
\]

Coefficientwise,

\[
h_R\log=h_R*\Lambda_{\le R}.
\tag{295.2}
\]

Since

\[
(f*g)\log=(f\log)*g+f*(g\log),
\]

Route123's coefficient

\[
D_R=((c_R\log)*\mu)
\]

has the exact factorization

\[
\boxed{
D_R=\beta_R*r_R,
\qquad
\beta_R:=(b_R\log)+b_R*\Lambda_{\le R}.
}
\tag{295.3}
\]

This already separates a short `R`-smooth boundary coefficient from an `R`-rough Möbius cofactor.

### Lemma 1 — exact pivotal-prime decomposition

For a prime `p<=R`, define

\[
P_p(n):=1_{n=p^e,\ e\ge1},
\qquad
\eta_{p,R}(v):=\mu(v)1_{R/p<v\le R}1_{(v,p)=1}.
\tag{295.4}
\]

Then

\[
\boxed{
\beta_R
=\sum_{p\le R}(\log p)(P_p*\eta_{p,R}),
}
\tag{295.5}
\]

and therefore

\[
\boxed{
D_R
=\sum_{p\le R}(\log p)(P_p*\eta_{p,R}*r_R).
}
\tag{295.6}
\]

Equivalently, for every positive integer `y`,

\[
\boxed{
D_R(y)=
\sum_{p^e v z=y\atop
p\le R,\ e\ge1,\ R/p<v\le R,\ (v,p)=1,\ P^-(z)>R}
(\log p)\mu(v)\mu(z).
}
\tag{295.7}
\]

**Proof.** If `p^e || u` and `v=u/p^e`, the `log p` coefficient of

\[
\beta_R(u)=b_R(u)\log u+(b_R*\Lambda_{\le R})(u)
\]

is exactly

\[
b_R(v)+b_R(pv)
=\mu(v)(1_{v\le R}-1_{pv\le R}).
\tag{295.8}
\]

For `e=1`, the second term `b_R(pv)` comes from `b_R(u)log u`; for `e>=2`, it comes from the `p^{e-1}` prime-power divisor in `b_R*Lambda_{<=R}`. All other possible prime-power contributions vanish because the remaining argument of `b_R` is not squarefree. Since `p` is removed to its full valuation, `(p,v)=1`. Thus (295.8) is nonzero exactly for `R/p<v<=R`, which is (295.5). Convolution with (295.1) gives (295.6)–(295.7). ∎

### Corollary 1 — support and repeated-prime refinement

Every nonzero term in (295.7) has `mu(v)!=0`, hence `v` is squarefree, and all primes of `v` are at most `R`. The `R`-small radical of `y=p^e v z` is therefore

\[
s_R(y)=pv.
\]

Consequently

\[
\boxed{D_R(y)\ne0\Longrightarrow R<s_R(y)\le R^2.}
\tag{295.9}
\]

More precisely:

- if the full `R`-smooth part of `y` has at least two distinct primes occurring to exponent `>=2`, then `D_R(y)=0`;
- if exactly one small prime `p` is repeated, only that `p` can contribute, and only when the product of the other distinct small primes lies in `(R/p,R]`;
- if the small part is squarefree, the contributing `p` are exactly the threshold-crossing primes with `s_R(y)/p<=R<s_R(y)`.

Thus (295.7) is a literal “one small pivotal prime + short Möbius collar + `R`-rough Möbius cofactor” formula, with all small prime powers retained.

## 2. Reassembly: the derivative has no q=1 atom

Because `r_R=h_R*mu`, equations (295.3) and the definition of `D_R` imply

\[
\boxed{c_R\log=\beta_R*h_R.}
\tag{295.10}
\]

Hence the first derivative correlation from Route123 can be written exactly as

\[
\begin{aligned}
\mathcal B_1(N)
&:=\sum_{dk<N}\mu(d)\log k\,D_R(N-dk)\\
&=\sum_{q<N}c_R(q)\log q
\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\end{aligned}
\tag{295.11}
\]

Write

\[
S_q^{\mu\mu}(N):=
\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\tag{295.12}
\]

Then

\[
\mathcal B_1(N)=\sum_{q<N}c_R(q)\log q\,S_q^{\mu\mu}(N).
\tag{295.13}
\]

Route118 gives

\[
c_R(q)=0\qquad(2\le q\le R),
\]

and `log 1=0`. Therefore every nonzero derivative slope satisfies

\[
\boxed{
q>R,\qquad P^+(q)\le R,\qquad \operatorname{rad}(q)>R.
}
\tag{295.14}
\]

This is a real structural difference from Routes111/121: the derivative correlation has **no `q=1` atom at all**. Thus Route126's `q=1` localization obstruction is not itself the first obstruction for `B_1`.

The pivotal formula remains present inside (295.13) through (295.10): explicitly,

\[
c_R(q)\log q
=
\sum_{p^e v h=q\atop
p\le R,\ R/p<v\le R,\ (p,v)=1,\ P^+(h)\le R}
(\log p)\mu(v).
\tag{295.15}
\]

The representation in (295.15) is not unique because the smooth factor `h` may overlap primes already appearing in `p^e v`; it is therefore important to regroup to the physical slope `q` before applying an absolute averaged theorem.

## 3. Reusable positive lemma: derivative actual-modulus Type-I deletion

### External theorem used, with exact hypotheses

The only external analytic theorem used here is:

M. Ram Murty and Akshaa Vatwani, **“A remark on a conjecture of Chowla”**, *J. Ramanujan Math. Soc.* **33** (2018), 111–123, **Proposition 3**, journal p.115 (PDF p.5), citing Siebert–Wolke Corollary 1.

For every fixed `C>0` there exists `B_MV(C)>0` such that

\[
\boxed{
\sum_{a\le X^{1/2}/(\log X)^{B_{MV}(C)}}
\max_{r\pmod a}\max_{Y\le X}
\left|\sum_{n\le Y\atop n\equiv r\pmod a}\mu(n)\right|
\ll_C \frac{X}{(\log X)^C}.
}
\tag{295.16}
\]

The primary statement is directly over **all** residue classes, so no reduced-residue condition is hidden. It is already maximal in the endpoint `Y`. There is no primitive/nonprimitive character issue because no character decomposition is assumed in the theorem statement. The coefficient is exactly ordinary `mu(n)`. The averaging variable is the modulus `a`.

Route118 supplies the project-internal coefficient ledger

\[
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4
\tag{295.17}
\]

and its absolute Rankin tail for the `R`-smooth `q` support.

### Statement of the Type-I lemma

Fix `A>0`. Choose `C_\partial=C_\partial(A)` large enough that the absolute Route118 Rankin tail, with spare logarithms, is valid beyond

\[
\boxed{
Q_\partial
:=R\exp\!\bigl(C_\partial\log(2R)\log L\bigr)
=\exp(O_A((\log\log N)^4))=N^{o(1)}.
}
\tag{295.18}
\]

Choose a fixed BV saving exponent `C=A+6` and put

\[
B_\partial:=B_{MV}(A+6).
\tag{295.19}
\]

For `q<=Q_partial` define

\[
X_q:=N/q,
\qquad
M_q:=\frac{X_q^{1/2}}{(\log X_q)^{B_\partial}}.
\tag{295.20}
\]

Then, uniformly for every sufficiently large fixed even `N`,

\[
\boxed{
\sum_{q\le Q_\partial}c_R(q)\log q
\sum_{dk+qm=N\atop d/(d,q)\le M_q}
\mu(d)\mu(m)\log k
\ll_A \frac{N}{L^A}.
}
\tag{295.21}
\]

Also, after increasing `C_partial` by a fixed amount if necessary,

\[
\boxed{
\sum_{Q_\partial<q<N}c_R(q)\log q\,S_q^{\mu\mu}(N)
\ll_A \frac{N}{L^A}.
}
\tag{295.22}
\]

### Proof and full family-count ledger

Fix `q,d` and write

\[
g=(d,q),\qquad a=d/g,\qquad q=gc.
\tag{295.23}
\]

If `g` does not divide `N`, there is no solution to `dk+qm=N`. If `g|N`, then `(a,c)=1` and

\[
a k+c m=N/g.
\tag{295.24}
\]

Thus `m` lies in one residue class modulo the **actual modulus**

\[
\boxed{a=d/(d,q).}
\tag{295.25}
\]

For fixed `(q,d)`, the admissible `m` form an initial segment of that residue class, with `m<=X_q`. The archimedean weight is

\[
w_{q,d}(m)=\log\frac{N-qm}{d}.
\]

It is monotone on the physical range, its endpoint at `k=1` is `0`, and its total variation plus endpoint size is `O(L)`. Abel summation and (295.16) are therefore legal with one factor `L`.

For fixed `q`, regroup the `d`-sum by `(a,g)`. The gcd layer `g` must divide `q` (and in fact `N` for a nonempty progression). Different `g` may have different endpoints and residues, so they may not be collapsed; however there are at most `tau(q)` of them, and the max over residues/endpoints in (295.16) handles each one. Hence the Type-I contribution for one `q` is

\[
\ll
L\tau(q)\frac{X_q}{(\log X_q)^{A+6}}.
\tag{295.26}
\]

Now sum with `|c_R(q)|log q`. Since `q<=Q_partial=N^{o(1)}`,

\[
\log X_q\asymp L,
\qquad
\log q\le\log Q_\partial=O_A((\log\log N)^4).
\]

Using `X_q=N/q` and (295.17), the whole family is

\[
\ll
\frac{NL}{L^{A+6}}
\bigl(\log Q_\partial\bigr)
\sum_q\frac{|c_R(q)|\tau(q)}q
\ll_A
\frac{N}{L^A},
\tag{295.27}
\]

because the remaining factor is only a fixed power of `loglog N`. This proves (295.21). Signs are discarded only **after** the fixed `(q,d)` progression has been reduced to the legally averaged Möbius-BV quantity.

For (295.22), Route118's high-`q` proof is an absolute Rankin-tail argument using

\[
|S_q^{\mu\mu}(N)|\le \frac{NL}{q}.
\]

The extra derivative factor satisfies `log q<=L`; requesting two additional powers of `L` in that same absolute tail proves (295.22). No cancellation between different `q` is used in the tail deletion.

There are no omitted zero modes: this is an arithmetic-progression/Abel argument, not a Poisson decomposition. The endpoint `k=1` contributes zero because `log 1=0`. Nonprimitive residue classes are included by (295.16).

## 4. Exact Type-II survivor

Combining (295.13), (295.21) and (295.22) yields the strongest result of this child:

\[
\boxed{
\mathcal B_1(N)
=\mathcal T_\partial(N)+O_A(NL^{-A}),
}
\tag{295.28}
\]

where

\[
\boxed{
\mathcal T_\partial(N):=
\sum_{q\in\mathcal Q_\partial}c_R(q)\log q
\sum_{dk+qm=N\atop
d/(d,q)>\sqrt{N/q}\,(\log(N/q))^{-B_\partial}}
\mu(d)\mu(m)\log k,
}
\tag{295.29}
\]

and

\[
\boxed{
\mathcal Q_\partial=
\{q:R<q\le Q_\partial,\ P^+(q)\le R,\ \operatorname{rad}(q)>R\}.
}
\tag{295.30}
\]

Equation (295.29) is the **sharp first survivor** for the maximal Möbius-BV Type-I route. It preserves every sign and the complete signed derivative slope aggregate.

## 5. What is genuinely beyond Route111

Route111's naked `q=1` collar removes

\[
d\le N^{1/2}L^{-B_0}
\]

in the corresponding two-Möbius coordinate. For a derivative slope `q>R`, (295.21) removes instead

\[
\boxed{
d\le (d,q)\sqrt{N/q}\,(\log(N/q))^{-B_\partial}.}
\tag{295.31}
\]

Therefore it genuinely reaches above the Route111 square-root collar on gcd-heavy terms. If `g=(d,q)`, an above-Route111 interval is present whenever

\[
g\sqrt{1/q}\,(\log(N/q))^{-B_\partial}
>L^{-B_0}.
\tag{295.32}
\]

For example, on a squarefree slope with `g=q`, the new upper edge is

\[
\sqrt{Nq}\,(\log(N/q))^{-B_\partial},
\]

a factor `sqrt(q)` above the bare square-root scale before logarithmic losses. Since the derivative slopes are subpower but exceed `R`, this is a real, reusable extension, not merely a restatement of Route111.

## 6. Why full Type-I deletion fails

The same formula shows the obstruction immediately. In the coprime sector

\[
(d,q)=1,
\]

the Type-I condition is only

\[
\boxed{
d\le\sqrt{N/q}\,(\log(N/q))^{-B_\partial},}
\tag{295.33}
\]

which is **below** the Route111 square-root scale. Nothing in the pivotal identity forces `d` to share a large factor with `q`. Hence maximal Möbius-BV cannot cover all of (295.29).

This is the exact point at which the attempted full Type-I deletion stops; no positive Cauchy/BDH step is inserted afterward.

### Route126 atom guardrail

The `q=1` atom no-go is genuinely bypassed here because the derivative coefficient contains `log q` and kills it exactly. However the analogous small-`k` issue remains. If, only as a **diagnostic**, one localizes the survivor to `k=2`, then `d=(N-qm)/2` and one sees a pointwise fixed-target affine two-Möbius correlation in `(d,m)` (with the parity condition required for integrality). Therefore any proposed theorem that is uniform under ordinary `k`/slope localization would still contain a Route126 `b=2`-type hard slice.

This diagnostic is **not** a proof that (295.29) is large. The full object may still exploit cancellation across different derivative slopes `q`, pivotal primes, smooth completions and `k` values. The logical opening H3 from Route126 therefore remains: a theorem for this one exact non-localization-stable signed aggregate is not ruled out.

## 7. Exact finite verification

`outputs/G295/CHECKER.py` compares formal `log p` coefficients exactly (integer dictionaries, no floating logarithms). For each

\[
R\in\{3,5,7,10,17\},\qquad 1\le n\le2000,
\]

it checks:

1. the direct coefficient definition of `beta_R` against (295.5);
2. `c_R log=beta_R*h_R` from (295.10);
3. `D_R=((c_R log)*mu)` against the pivotal/rough formula (295.7).

All tests passed.

## 8. Classification for parent integration

- **PROVED LEMMA:** exact pivotal-prime factorization (295.5)–(295.7), including all prime powers.
- **PROVED LEMMA:** support `R<s_R(y)<=R^2`, independently rederived; additionally, at least two repeated small primes force `D_R(y)=0`.
- **PROVED LEMMA:** exact derivative reassembly (295.10)–(295.13); the `q=1` atom is absent.
- **PROVED FROM PRIMARY MÖBIUS-BV + ROUTE118 LEDGERS:** actual-modulus Type-I deletion (295.21) with exact range (295.20)/(295.25).
- **NEW POSITIVE REGION:** gcd-heavy terms above the Route111 collar, quantified by (295.31)–(295.32).
- **NEGATIVE FRONTIER:** no full Type-I deletion; the first exact obstruction is the signed Type-II survivor (295.29).
- **NOT CLAIMED:** any pointwise estimate for a fixed `q`, fixed pivotal prime, or `k=2` slice.
- **NOT USED:** Cauchy-first, positive BDH, ordinary `q` localization, or almost-all-`N` inputs.
- **GOLDBACH:** OPEN.