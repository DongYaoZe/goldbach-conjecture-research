# G323 RESULT — independent hostile audit of the Route125 zero mode

## Verdict

**POSITIVE, blind hostile rederivation; stronger error than the provisional parent candidate.**

Let
\[
L:=\log N,\qquad \ell:=\log L,
\]
and let a smooth Route125 log-lifted dyadic box be
\[
\mathcal C_{A,B,M,F}(N)
=-\!\!\sum_{ab+mf=N}
\mu(a)\kappa(m)
\frac{\log b\,\log f}{\log(mf)}
W_A(a/A)W_B(b/B)W_M(m/M)W_F(f/F),
\tag{323.1}
\]
where
\[
\kappa:=\mu*\mu,
\]
`mf>1`, the weights are fixed smooth dyadic weights (or a finite separated family with derivative losses `L^{O(1)}`), and the box lies in the central/macroscopic post-Route111 geometry
\[
A\ge N^{1/2}L^{-B_0},
\qquad
AB,MF\ge NL^{-K},
\qquad
AB,MF\ll N
\tag{323.2}
\]
for fixed `B_0,K`. Exact integer endpoints or a fixed smooth partition change only `L^{O(1)}` factors.

Then for every fixed `J>0`, the **Poisson zero-frequency part in the Route125 `f`-Poisson transformation** satisfies, pointwise for every sufficiently large fixed even `N`,
\[
\boxed{
Z^{(0)}_{A,B,M,F}(N)\ll_{J,W,B_0,K} N L^{-J}.
}
\tag{323.3}
\]

Thus the zero mode is completely deletable at arbitrary logarithmic strength in the stated central/macroscopic boxes. The provisional power remainder `N^{31/32+o(1)}` is not necessary: a joint treatment of the gcd variable `g` and the coprimality divisor `d` makes their complementary range itself arbitrary-logarithmically small.

This is a statement only about the **zero Poisson mode**. Route125 still has the certified Bettin--Chandee off-zero boundary at `A\asymp N^{1/2}`, `M=N^{10/19+o(1)}`; the large-`M` / short-`f` nonzero-frequency region remains open. Goldbach therefore remains OPEN.

Classification of (323.3): **proved_lemma**, conditional only on the two explicitly cited classical primary-source estimates in the Primary-source ledger below.

---

## 1. Exact zero-mode formula

Put
\[
g=(a,m),\qquad a=ga_0,\qquad m=gm_0.
\]
Any solution of (323.1) requires `g|N`; write
\[
N=gN_0.
\]
Then
\[
(a_0,m_0)=1,
\qquad
a_0b+m_0f=N_0.
\tag{323.4}
\]
Because `\mu(a)\ne0` on every contributing term, `a` and hence `g` are squarefree. We do **not** factor `\kappa(gm_0)`.

For fixed `(g,a_0,m_0)`, the `f` variable lies in
\[
f\equiv N_0\overline{m_0}\pmod{a_0}.
\]
Poisson summation in this smooth progression has zero mode
\[
\frac1{a_0}\int_{\mathbb R}
\Phi_{g,a_0,m_0}(t)\,dt,
\tag{323.5}
\]
where, with
\[
b(t)=\frac{N_0-m_0t}{a_0},
\]
`Phi` is the product of the four dyadic weights and
\[
\frac{\log b(t)\log t}{\log(gm_0t)}.
\]
Therefore the complete zero mode is exactly
\[
\begin{aligned}
Z^{(0)}
=-\sum_{g\mid N}\sum_{(a_0,m_0)=1}
&\frac{\mu(ga_0)\kappa(gm_0)}{a_0}\\
&\times\int
\frac{\log((N_0-m_0t)/a_0)\log t}{\log(gm_0t)}
\,\mathcal W(g,a_0,m_0,t)\,dt.
\end{aligned}
\tag{323.6}
\]
No sign has been discarded.

---

## 2. The change `u=mf/N` separates the logarithmic denominator exactly

Set
\[
\boxed{u:=\frac{mf}{N}=\frac{m_0t}{N_0}.}
\tag{323.7}
\]
Then
\[
t=\frac{N_0u}{m_0},
\qquad
dt=\frac{N_0}{m_0}\,du,
\qquad
b=\frac{N_0(1-u)}{a_0},
\tag{323.8}
\]
and, crucially,
\[
\boxed{\log(gm_0t)=\log(Nu).}
\tag{323.9}
\]
Thus `1/log(mf)` is not merely approximately separable: it becomes a function of `(N,u)` alone.

For fixed `u`, the remaining factors split into an `a_0` factor and an `m_0` factor:
\[
\log b=\log\frac{N_0(1-u)}{a_0},
\qquad
\log f=\log\frac{N_0u}{m_0},
\tag{323.10}
\]
while
\[
W_B(b/B)=W_B\!\left(\frac{N_0(1-u)}{a_0B}\right),
\qquad
W_F(f/F)=W_F\!\left(\frac{N_0u}{m_0F}\right).
\]
Any additional smooth product-share weight becomes a function of `u` alone. Hence
\[
\begin{aligned}
Z^{(0)}
=-\sum_{g\mid N}\frac{N_0}{1}
\int \frac{du}{\log(Nu)}
\sum_{(a_0,m_0)=1}
&\frac{\mu(ga_0)\kappa(gm_0)}{a_0m_0}\\
&\times A_u(a_0)M_u(m_0),
\end{aligned}
\tag{323.11}
\]
where `A_u,M_u` are smooth dyadic weights with derivative losses at most `L^{O(1)}` and include the corresponding logarithm in (323.10).

From (323.2), on the support of the zero-mode integral,
\[
L^{-K-O(1)}\ll u,1-u\ll1.
\tag{323.12}
\]
Consequently
\[
\log(Nu)\asymp L,
\tag{323.13}
\]
and all `u`-derivative losses needed below are polynomial in `L`. There is no hidden singular endpoint. If `b=1` or `f=1`, the corresponding logarithm vanishes rather than producing a singularity.

---

## 3. Exact coprime expansion

Use
\[
1_{(a_0,m_0)=1}=\sum_{d\mid a_0,\ d\mid m_0}\mu(d).
\tag{323.14}
\]
Define
\[
\mathcal A_{g,d}(u)
:=\sum_{d\mid a_0}
\frac{\mu(ga_0)}{a_0}A_u(a_0),
\tag{323.15}
\]
and
\[
\mathcal K_{g,d}(u)
:=\sum_{d\mid m_0}
\frac{\kappa(gm_0)}{m_0}M_u(m_0).
\tag{323.16}
\]
Then
\[
Z^{(0)}
=-\sum_{g\mid N}N_0
\int\frac{du}{\log(Nu)}
\sum_{d\ge1}\mu(d)\mathcal A_{g,d}(u)\mathcal K_{g,d}(u).
\tag{323.17}
\]

Only squarefree `d` occur because of `mu(d)`. Moreover, if `(d,g)>1`, then `d|a_0` forces a repeated prime in `ga_0`, so
\[
\mathcal A_{g,d}(u)=0.
\tag{323.18}
\]
Thus every effective product
\[
q:=gd
\tag{323.19}
\]
is squarefree.

This is the correct place to exploit the long Möbius variable. Cutting `g` and `d` independently is unnecessarily wasteful: the Möbius length depends on their product `gd`.

---

## 4. Repeated prime powers in `kappa` are harmless, but `kappa(gm_0)` must stay intact

The local values are
\[
\kappa(p)=-2,
\qquad
\kappa(p^2)=1,
\qquad
\kappa(p^e)=0\quad(e\ge3).
\tag{323.20}
\]
Hence
\[
|\kappa(n)|\le\tau(n).
\tag{323.21}
\]
We never use a false factorization `kappa(gm_0)=kappa(g)kappa(m_0)`. Indeed the repeated-prime witness
\[
\kappa(4)=1
\quad\text{whereas}\quad
\kappa(2)\kappa(2)=4
\tag{323.22}
\]
shows why that would be illegal.

Using only (323.21), submultiplicativity of `tau`, and
\[
\sum_{n\le X}\frac{\tau(n)}n
=\sum_{rs\le X}\frac1{rs}
\le(1+\log X)^2,
\tag{323.23}
\]
we obtain uniformly in `g,d,u`
\[
\boxed{
|\mathcal K_{g,d}(u)|
\ll \frac{\tau(g)\tau(d)}d L^{C_W}
}
\tag{323.24}
\]
for a fixed exponent `C_W` depending only on the smooth box family. This includes all prime-square layers of `m`.

The corresponding absolute estimate for the `a_0` factor is
\[
|\mathcal A_{g,d}(u)|\ll \frac{L^{C_W}}d.
\tag{323.25}
\]

---

## 5. Uniform coprime Möbius harmonic lemma

The decisive input is the following reusable lemma.

### Lemma G323.A — squarefree-multiplier harmonic Möbius cancellation

Fix `J,C_W>0`. There exists `C=C(J,C_W)` such that, with
\[
E_J:=\exp(C\ell^2),
\tag{323.26}
\]
for every squarefree `q\le N`, every
\[
X\ge E_J,
\tag{323.27}
\]
and every smooth dyadic `V` whose normalized derivatives are `\ll L^{C_W}`, one has
\[
\boxed{
\sum_{r\ge1}\frac{\mu(qr)}r V(r/X)
\ll_{J,C_W,V} L^{-J}.
}
\tag{323.28}
\]
The bound is uniform in `q` and does not average `q` or `N`.

#### Proof

Since `q` is squarefree,
\[
\mu(qr)=\mu(q)\mu(r)1_{(r,q)=1}.
\tag{323.29}
\]
Let
\[
h_q(s):=1_{p\mid s\Rightarrow p\mid q}.
\]
Its Dirichlet series is
\[
\sum_s\frac{h_q(s)}{s^z}
=\prod_{p\mid q}(1-p^{-z})^{-1},
\]
and coefficientwise
\[
\mu(r)1_{(r,q)=1}=(\mu*h_q)(r).
\tag{323.30}
\]
Therefore the left side of (323.28) is, up to the unit sign `mu(q)`,
\[
\sum_{s\in\mathcal S(q)}\frac1s
\sum_t\frac{\mu(t)}t V(st/X),
\tag{323.31}
\]
where `S(q)` is the semigroup generated by the primes dividing `q`.

Split at `s\le\sqrt X`. Then the inner Möbius variable has scale
\[
X/s\ge\sqrt X\ge\exp((C/2)\ell^2).
\]
Lee--Leong Theorem 1.1 (Primary-source ledger) gives
\[
M(x):=\sum_{n\le x}\mu(n)
\ll x\exp(-c\sqrt{\log x})
\tag{323.32}
\]
for all sufficiently large `x`. Partial summation, including the allowed `L^{C_W}` smoothness loss, gives
\[
\sum_t\frac{\mu(t)}t V(st/X)
\ll L^{-J-C_W-10}
\tag{323.33}
\]
when `C(J,C_W)` is sufficiently large.

The reciprocal mass of all `q`-smooth `s` is
\[
\sum_{s\in\mathcal S(q)}\frac1s
=\prod_{p\mid q}(1-p^{-1})^{-1}
=\frac q{\varphi(q)}.
\tag{323.34}
\]
Rosser--Schoenfeld Theorem 15 gives
\[
\frac q{\varphi(q)}\ll\log\log(3q)\ll\ell+1.
\tag{323.35}
\]
Thus the `s\le sqrt X` part has the required saving.

For `s>sqrt X`, put
\[
\eta:=\frac1{4\ell}
\tag{323.36}
\]
for large `N`. Rankin gives
\[
\sum_{s>\sqrt X\atop s\in\mathcal S(q)}\frac1s
\le X^{-\eta/2}
\prod_{p\mid q}(1-p^{-1+\eta})^{-1}.
\tag{323.37}
\]
The Euler product in (323.37) is `\ell^{O(1)}` uniformly for `q\le N`. To see this without a hidden divisor-count loss, split primes dividing `q` at `p\le L^2`.

- For `p\le L^2`, `p^eta\le e^{1/2}`. A fixed power of `(1-1/p)^{-1}` majorizes `(1-p^{-1+eta})^{-1}`; (323.35) therefore gives a fixed power of `ell`.
- For `p>L^2`, each `p^{-1+eta}\ll L^{-2}` and there are at most `L/(2ell)` such prime divisors of `q`; their total logarithmic contribution is `O(1/(L ell))`.

Since `log X\ge C ell^2`, (323.37) is
\[
\ll L^{-C/8+O(1)}.
\tag{323.38}
\]
Choosing `C` large in terms of `J,C_W` proves (323.28). `square`

---

## 6. Main range `gd\le A/E_J`

Set
\[
T:=\frac{A}{E_J}.
\tag{323.39}
\]
If an effective pair `(g,d)` satisfies `gd\le T`, write `a_0=dr`. Then
\[
\mathcal A_{g,d}(u)
=\frac1d
\sum_r\frac{\mu(gdr)}r V_{g,d,u}\!\left(\frac r{A/(gd)}\right),
\tag{323.40}
\]
where the normalized derivatives of `V` are `L^{O(1)}` uniformly in the macroscopic `u` range. Because
\[
\frac A{gd}\ge E_J,
\]
Lemma G323.A applies with `q=gd`, giving, after requesting spare logarithms,
\[
\boxed{
|\mathcal A_{g,d}(u)|\ll \frac{L^{-J-C_W-10}}d.
}
\tag{323.41}
\]

Insert (323.24), (323.41) into (323.17). The denominator (323.13) only improves the logarithmic count. The complete outer arithmetic mass is genuinely polylogarithmic:
\[
\sum_{g\mid N\atop g\ \mathrm{sq.free}}\frac{\tau(g)}g
=\prod_{p\mid N}\left(1+\frac2p\right)
\le\left(\frac N{\varphi(N)}\right)^2
\ll(\ell+1)^2,
\tag{323.42}
\]
and
\[
\sum_{d\ge1}\frac{\tau(d)}{d^2}=\zeta(2)^2.
\tag{323.43}
\]
Hence
\[
\boxed{Z^{(0)}_{gd\le T}\ll_J NL^{-J}.}
\tag{323.44}
\]
There is no `tau(N)=N^{o(1)}` loss in the main range.

---

## 7. Complementary `gd>T` range is also arbitrary-log small

Do **not** estimate the number of `g|N` individually. From (323.24), (323.25), the complete absolute contribution is bounded by
\[
NL^{C_W}
\sum_{g\mid N\atop g\ \mathrm{sq.free}}
\sum_{d\ge1}
\frac{\tau(g)\tau(d)}{gd^2}
1_{gd>T}.
\tag{323.45}
\]
Use the same
\[
\eta=\frac1{4\ell}.
\]
Rankin gives
\[
\begin{aligned}
(323.45)
&\ll NL^{C_W}T^{-\eta}
\left(\sum_{g\mid N\atop g\ \mathrm{sq.free}}
\frac{\tau(g)}{g^{1-\eta}}\right)
\left(\sum_{d\ge1}\frac{\tau(d)}{d^{2-\eta}}\right)\\
&=NL^{C_W}T^{-\eta}
\prod_{p\mid N}(1+2p^{-1+\eta})
\,\zeta(2-\eta)^2.
\end{aligned}
\tag{323.46}
\]
The same small/large-prime split used in Lemma G323.A and Rosser--Schoenfeld Theorem 15 give
\[
\prod_{p\mid N}(1+2p^{-1+\eta})\ll \ell^{O(1)}.
\tag{323.47}
\]

By Route111,
\[
A\ge N^{1/2}L^{-B_0},
\]
while `E_J=exp(O_J(ell^2))=N^{o(1)}`. Therefore
\[
\log T\ge\frac12L-O_J(\ell^2),
\tag{323.48}
\]
and
\[
T^{-\eta}
\le\exp\!\left(-c\frac{L}{\ell}\right)
\ll_J L^{-J}.
\tag{323.49}
\]
Thus
\[
\boxed{Z^{(0)}_{gd>T}\ll_J NL^{-J}.}
\tag{323.50}
\]

This joint `gd` Rankin step is why no power-sized remainder is needed. A separate crude cutoff `g,d\le N^{1/32}` would produce a valid but weaker `N^{31/32+o(1)}` remainder; it throws away the reciprocal Euler-product structure in (323.46).

Combining (323.44) and (323.50) proves (323.3).

---

## 8. Fixed-N and endpoint audit

1. **Target.** `N` is fixed throughout. No theorem averages over `N`; Lee--Leong is invoked only on the auxiliary Möbius variable `r` created after `a_0=dr`.
2. **Long variable.** The only place cancellation is required is `gd\le A/E_J`, where the Möbius length is exactly `A/(gd)\ge E_J`. It is uniform even when `M` is very large and `F` is short.
3. **Large gcd / coprimality divisor.** These are not discarded one at a time. Their joint product `gd` is treated by (323.46), preserving reciprocal weights and avoiding `tau(N)`.
4. **Repeated prime powers in `m`.** They are retained through the intact coefficient `kappa(gm_0)`; only the always-valid majorant `|kappa|<=tau` is used.
5. **Macroscopic endpoints.** From (323.12), `1/log(Nu)` and all transformed box weights have only `L^{O(1)}` variation. The nonmacroscopic product collars are outside this lemma and remain governed by the previously certified endpoint reductions.
6. **Zero versus off-zero.** No Bettin--Chandee or spectral theorem is invoked in this proof. The result cannot be transferred automatically to `h!=0`.

---

## 9. Finite/exact checker

A transient exact Python checker (not retained as an extra output file) exhaustively tested all nonzero lifted solutions for even
\[
20\le N\le120.
\]
For every solution with `mu(a)kappa(m)!=0`, it verified exactly with rational arithmetic:

- `g=gcd(a,m)`, `N%g=0`, `(a_0,m_0)=1`;
- `u=m_0f/N_0=mf/N`;
- `b=N_0(1-u)/a_0` and `f=N_0u/m_0`;
- the coprime divisor identity (323.14).

It checked `53,066` lifted solutions and returned `PASS`. It also checked the repeated-prime guardrail
\[
\kappa(2)=-2,\quad \kappa(4)=1,\quad \kappa(8)=0,
\]
and explicitly confirmed
\[
\kappa(2)^2=4\ne1=\kappa(4).
\]

---

## 10. Primary-source ledger

### Ethan Simpson Lee and Nicol Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141v4 (26 July 2024)

Primary PDF SHA-256 used in this audit:

`5C4A5E5286EE01333824808C9829C535042C0EE3E01EB8EA663027AD3285C4E6`.

Exact result used: **Theorem 1.1, printed p.1**. For every chosen `x_0>=e^{363.11}`, it gives explicit positive constants `c_1(x_0),c_2(x_0)` such that for all `x>=x_0`,
\[
|M(x)|<c_1(x_0)x\exp(-c_2(x_0)\sqrt{\log x}).
\]

- coefficient hypothesis: none beyond the ordinary Möbius function;
- primitive/nonprimitive condition: none;
- averaging variable: the ordinary summatory variable `n<=x`;
- target uniformity: the theorem contains no Goldbach target; G323 applies it to an auxiliary interval length `X/s`, pointwise for fixed `N`;
- range: all sufficiently large real `x`; small values can be absorbed into constants and never arise after (323.26) for large `N`.

Partial summation from this theorem is the only cancellation input in Lemma G323.A.

### J. Barkley Rosser and Lowell Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois J. Math. 6 (1962), 64--94

Primary PDF SHA-256 used in this audit:

`8E37B06F82E09421BCEB2502578C47B61469141F0287E6ACEDB70E01765AB556`.

Exact result used: **Theorem 15, printed pp.71--72**, especially (3.41)--(3.42), giving the explicit classical upper bound
\[
\frac n{\varphi(n)}
<e^\gamma\log\log n+O(1/\log\log n)
\]
(with the printed exceptional integer handled by the adjacent explicit inequality). G323 only needs the consequence
\[
n/\varphi(n)\ll\log\log(3n).
\]

- coefficient hypothesis: positive integer `n`;
- primitive/nonprimitive condition: none;
- averaging variable: none;
- use here: controls finite Euler products over primes dividing the squarefree multiplier `q` and the squarefree gcd layers;
- uniformity: pointwise for each integer `q` or `N`, with no target average.

No other external analytic theorem is used in (323.3).

---

## 11. Reusable statement

### Proposition G323.B — Route125 central zero-mode deletion

Let `N` be a sufficiently large fixed even integer. Consider any finite family of smooth log-lifted Route125 boxes of the form (323.1), with fixed derivative complexity, satisfying
\[
A\ge N^{1/2}(\log N)^{-B_0},
\qquad
ab,mf\ge N(\log N)^{-K}
\]
on their supports. Preserve `kappa=mu*mu` intact through the exact gcd split and take the zero Fourier mode only after Poisson in `f`. Then, for every fixed `J`, the sum of all such zero modes is
\[
\boxed{O_J(N(\log N)^{-J})}
\]
(after the harmless `O((\log N)^C)` number/variation of standard dyadic boxes is absorbed by requesting spare powers).

The proof is pointwise in `N`. Its structural ingredients are:

1. exact `u=mf/N` separation of `1/log(mf)`;
2. coprime expansion in `d`;
3. long harmonic Möbius cancellation in `a_0=dr` when `gd\le A/E_J`;
4. a joint Rankin bound in `gd`, not separate crude `g` and `d` cutoffs.

This proposition removes the Route125 **zero-mode barrier** in the central/macroscopic post-Route111 geometry. It does not estimate the remaining large-`M` off-zero region.

---

## Goldbach

**OPEN.** G323 proves arbitrary-log deletion of the Route125 zero Poisson mode for every fixed even target in the stated central/macroscopic boxes. It does not improve the certified Bettin--Chandee exponent boundary for nonzero frequencies, so the large-`M` / short-`f` off-zero region remains unresolved.
