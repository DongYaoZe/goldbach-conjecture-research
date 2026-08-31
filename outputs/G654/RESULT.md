# G654 RESULT — independent target-sieved Möbius BV construction and hostile confirmation of the Route287 ratio gate

Date: 2026-08-31  
Durable child: `goldbach-g654-260831`  
Logical session: `s_2c3d761420d0e5afd3ad544b`

## Verdict

\[
\boxed{\textbf{POSITIVE COMPONENT THEOREM / INDEPENDENT CONFIRMATION}}
\]

G654 obeyed the strict blindness fence against active G644. Before reading G644 it independently found both:

1. the exact older Siebert--Wolke target-sieved theorem and its real limitation; and
2. the precise mesoscopic target-divisor obstruction preventing a naive inclusion--exclusion proof at arbitrary-log precision.

The blind provisional was frozen read-only first:

`PROVISIONAL.md` SHA-256

`63561dd366880d798a23e0dc7a058e63564f7d6cc8e11af1023343899d5026da`.

Only afterwards was finalized G644 read. G654 then independently checked the positive Granville--Shao route from the primary 2018 paper and rederived the full theorem chain. No hidden target average, `tau(c)`, or generic `N^{o(1)}` is spent against a logarithmic saving.

The resulting theorem is:

### Theorem G654.A — target-uniform maximal Möbius BV with a polynomial adversarial sieve target

Fix `A,K>0`. Then there exists a fixed `B=B(A,K)>0` such that, uniformly for all sufficiently large `x` and all nonzero integers `c` with

\[
|c|\le x^K,
\]

one has

\[
\boxed{
\sum_{\substack{q\le x^{1/2}(\log x)^{-B}\\(q,c)=1}}
\max_{\substack{r\pmod q\\(r,q)=1}}
\max_{z\le x}
\left|
\sum_{\substack{n\le z\\n\equiv r\pmod q\\(n,c)=1}}
\mu(n)
\right|
\ll_{A,K}
\frac{x}{(\log x)^A}.
}
\tag{1}
\]

If a family of weights `W_q` satisfies

\[
\|W_q\|_\infty+\operatorname{Var}(W_q)
\le (\log x)^C
\]

uniformly, then after increasing the internal requested logarithmic exponent by a fixed amount depending on `C`, the same estimate holds with `W_q(n)` inserted.

This theorem is source-legal through Granville--Shao Theorem 2.1, plus the classical prime Bombieri--Vinogradov theorem and Murty--Vatwani Proposition 3 for bare Möbius.

Therefore the Route287 descended state

\[
k_2E_1+an_2=c_2
\]

with G619's exact selectors

\[
(E_1,c)=1,
\qquad
(a,E_1)=1,
\qquad
(n_2,c)=1
\]

is arbitrary-log negligible whenever

\[
\boxed{
\frac{E_0}{d}
\le
\left(\frac{Y}{de}\right)^{1/2}
\left(\log\frac{Y}{de}\right)^{-B}.
}
\tag{2}
\]

Equivalently,

\[
\boxed{
\frac d e
\ge
\frac{E_0^2}{Y}
\left(\log\frac{Y}{de}\right)^{2B}.
}
\tag{3}
\]

Thus Route287's ratio gate is no longer merely conditional. The complementary H4 survivor remains open, and **Goldbach remains OPEN**.

---

## 1. Blind result before G644: Siebert--Wolke already target-sieves, but only sparse targets

The first independent source discovery is that Siebert--Wolke (1971) contains a stronger intermediate statement than the previously cited bare-Möbius corollary.

On printed p.329 their `Satz 1a` defines

\[
f_m(n)=
\begin{cases}
f(n),&(n,m)=1,\\
0,&(n,m)>1,
\end{cases}
\]

and proves its Bombieri-type maximal progression estimate **uniformly in `m`**, subject to

\[
\boxed{\omega(m)\le A_1\log\log x.}
\tag{4}
\]

For `f=mu`, the theorem's exponent is `beta=1/2`, so this already gives the desired target-sieved Möbius root-minus-logarithms theorem for targets with only `O(log log x)` distinct prime factors.

This is a genuine positive literature attachment, but it does not cover arbitrary polynomial adversarial targets. For example,

\[
c=\prod_{p\le \log x}p
\]

has `log c asymp log x` yet

\[
\omega(c)\asymp\frac{\log x}{\log\log x}.
\]

### Where the restriction enters

For the target-sieved Möbius sequence,

\[
F_c(s,\chi)
=
\sum_n\frac{\mu(n)1_{(n,c)=1}\chi(n)}{n^s}
=
L(s,\chi)^{-1}
\prod_{p|c}(1-\chi(p)p^{-s})^{-1}.
\tag{5}
\]

Siebert--Wolke Lemma 1 / pp.329--330 bound the finite target Euler factor pointwise and spend this fixed logarithmic bound before the large-sieve part of pp.334--336.

At `sigma=1/2+o(1)`, a primorial-size target permits

\[
\prod_{p|c}(1-p^{-\sigma})^{-1}
=
\exp\!\left(
O\!\left(\frac{\sqrt{\log x}}{\log\log x}\right)
\right),
\tag{6}
\]

which is only `x^{o(1)}`, not `(log x)^{O(1)}`. Since G654 requires arbitrary-log uniformity, this loss cannot be charged.

**Classification:** printed SW sparse-target theorem `literature/PASS`; naive uniform extension `FAIL`.

---

## 2. Exact convolution and the blind mesoscopic obstruction

Define

\[
h_c(d)=1_{\{p|d\Rightarrow p|c\}}.
\]

Then exactly

\[
\boxed{f_c:=\mu(n)1_{(n,c)=1}=\mu*h_c.}
\tag{7}
\]

For `(q,c)=1`, every `d` with `h_c(d)=1` is invertible modulo `q`, hence

\[
\sum_{\substack{n\le y\\n\equiv a\pmod q}}f_c(n)
=
\sum_{d\le y}h_c(d)
\sum_{\substack{m\le y/d\\m\equiv a\bar d\pmod q}}
\mu(m).
\tag{8}
\]

The reciprocal target mass is only logarithmic:

\[
\sum_{d\ge1}\frac{h_c(d)}d
=
\prod_{p|c}(1-p^{-1})^{-1}
\le (\log x)^{O_K(1)}.
\tag{9}
\]

Consequently, if `d<=L^C`, bare Möbius BV at the shorter scale `x/d` still reaches the global modulus `x^{1/2}L^{-B}` after increasing `B` by `C/2+O(1)`, and the whole such divisor range is arbitrary-log harmless.

However, the naive architecture then meets the exact blind obstruction

\[
L^C<d<x^\eta,
\qquad p|d\Rightarrow p|c.
\tag{10}
\]

At these `d`, the Möbius length is `x/d`, so its own BV root is smaller by `d^{-1/2}`. There is no fixed-power sparsity yet, while summing the target-divisor family absolutely is not permitted at arbitrary-log precision.

This is not merely a pessimistic bookkeeping comment. For adversarial targets made from many primes around `log x`, fixed-level divisor truncation leaves only iterated-log decay. Thus a fixed polylog inclusion--exclusion depth does not prove (1).

**Classification:** exact convolution `proved_lemma`; naive fixed-depth transfer `NO-GO`.

---

## 3. Post-fence source discovery: Granville--Shao is the correct uniform theorem

After `PROVISIONAL.md` was frozen, G644 was read. Its decisive input is Andrew Granville and Xuancheng Shao, *When Does the Bombieri--Vinogradov Theorem Hold for a Given Multiplicative Function?*, Forum Math. Sigma 6 (2018), e15.

G654 independently checked the primary PDF.

The paper explicitly explains that its earlier Theorem 1.1 is inconvenient when the multiplicative function depends on the current scale `x`, and then states uniform versions. Their Theorem 2.1 fixes

\[
A\ge0,
\qquad B>A+5,
\qquad \gamma>2A+6,
\]

with

\[
Q=x^{1/2}(\log x)^{-B},
\qquad
y=x(\log x)^{-\gamma},
\]

and says, for the given `f in C` at the given `x`, that:

- prime-supported BV for `f 1_P` on `y<=X<=x`, and
- a strong Siegel--Walfisz criterion for `f` on `x^(1/2)<=X<=x`

imply

\[
\sum_{q\le Q}
\max_{(a,q)=1}|\Delta(f,x;q,a)|
\ll x(\log x)^{-A+1}.
\tag{11}
\]

All requested exponents can be shifted by fixed amounts, so the output `-A+1` is harmless.

The important point is that the theorem is **uniform over the current-scale member of the class `C`**; it does not attach a hidden constant to one fixed function across all scales.

**Classification:** `literature / primary-source PASS`.

---

## 4. `f_c` belongs to the Granville--Shao class `C`

At a prime `p`:

- if `p` does not divide `c`, the local Euler factor of `f_c` is `1-p^{-s}`;
- if `p|c`, it is `1`.

Hence the generalized von Mangoldt coefficients satisfy

\[
\Lambda_{f_c}(p^j)=
\begin{cases}
-\log p,&p\nmid c,\\
0,&p|c,
\end{cases}
\]

for every `j>=1`. Thus

\[
\boxed{|\Lambda_{f_c}(n)|\le\Lambda(n),}
\tag{12}
\]

so `f_c in C` uniformly in `c`.

**Classification:** `proved_lemma`.

---

## 5. Uniform target-Mertens bound

The convolution (7) is now used differently from the failed polylog truncation.

Let `X` be the current scale, `|c|<=X^K`, and put

\[
\delta=\frac1{\log\log X}.
\]

### 5.1 Complete reciprocal mass

If the target primes are `p_1<...<p_r`, then `p_j>=j+1` and `r<<_K log X`. Therefore

\[
\prod_{p|c}(1-p^{-1})^{-1}
\le (\log X)^{O_K(1)}.
\tag{13}
\]

No prime number theorem is needed for this crude bound.

### 5.2 The large-`d` tail is super-logarithmically small

Rankin gives

\[
\sum_{d>X^{1/2}}\frac{h_c(d)}d
\le
X^{-\delta/2}
\prod_{p|c}(1-p^{-1+\delta})^{-1}.
\tag{14}
\]

Split target primes at

\[
P_0=(\log X)^2.
\]

For `p<=P_0`, `p^delta<=e^2`. After finitely many tiny primes are absorbed, the logarithm of that Euler product is

\[
\ll\sum_{p\le P_0}\frac1p
\le\sum_{n\le P_0}\frac1n
\ll\log\log X,
\]

so this factor is at most a fixed power of `log X`.

For `p>P_0`, each

\[
p^{-1+\delta}\le e^2(\log X)^{-2},
\]

while polynomiality gives only

\[
O_K\!\left(\frac{\log X}{\log\log X}\right)
\]

such target primes. Their product is therefore `exp(o_K(1))`.

Hence

\[
\boxed{
\sum_{d>X^{1/2}}\frac{h_c(d)}d
\ll_K
\exp\!\left(-\frac{\log X}{2\log\log X}\right)
(\log X)^{O(1)},
}
\tag{15}
\]

which beats every fixed negative power of `log X`.

### 5.3 Mertens

By Murty--Vatwani Proposition 3 at modulus `1`, bare Möbius has arbitrary-log maximal partial-sum cancellation. Thus

\[
\sum_{n\le X}f_c(n)
=
\sum_{d\le X}h_c(d)
\sum_{m\le X/d}\mu(m).
\]

For `d<=X^(1/2)`, use bare Mertens at length `X/d>=X^(1/2)` and sum with (13). For `d>X^(1/2)`, use the trivial inner bound `X/d` and (15). Therefore, for every `R`,

\[
\boxed{
\sum_{n\le X}\mu(n)1_{(n,c)=1}
\ll_{K,R}X(\log X)^{-R}.
}
\tag{16}
\]

uniformly for `|c|<=X^K`.

**Classification:** `proved_lemma`, literature-dependent only through bare Möbius BV/Mertens.

---

## 6. Full target-uniform Siegel--Walfisz criterion

Let

\[
\Delta(f,X;q,a)
=
\sum_{\substack{n\le X\\n\equiv a(q)}}f(n)
-
\frac1{\varphi(q)}
\sum_{\substack{n\le X\\(n,q)=1}}f(n),
\qquad(a,q)=1.
\]

### 6.1 First suppose `(q,c)=1`

Then convolution gives the exact centered identity

\[
\boxed{
\Delta(f_c,X;q,a)
=
\sum_{d\le X}h_c(d)
\Delta(\mu,X/d;q,a\bar d).
}
\tag{17}
\]

Fix a large logarithmic cutoff exponent `D`.

For

\[
q\le(\log X)^D,
\]

and `d<=X^(1/2)`, the shorter length `Y=X/d` still satisfies `Y>=X^(1/2)`, while every such polylogarithmic `q` is far inside the Murty--Vatwani root-minus-logarithm range at scale `Y`. Proposition 3 bounds every raw residue sum, hence also its reduced-residue average and therefore `Delta(mu,Y;q,b)`, by any prescribed negative power of `log X`.

Summing over `d` costs only (13). The tail `d>X^(1/2)` is bounded by `O(X/d)` and (15).

Thus the required Siegel--Walfisz estimate holds uniformly for all `q<=L^D` coprime to `c`.

### 6.2 Remove `(q,c)=1` for the criterion

For a general `q`, delete from `c` every prime dividing `q`, producing `c^(q)`. On both the reduced progression `n congruent a mod q` and the principal reduced-residue sum, all `n` are already coprime to `q`, so target primes shared with `q` are irrelevant. Therefore

\[
\boxed{
\Delta(f_c,X;q,a)
=
\Delta(f_{c^{(q)}},X;q,a).
}
\tag{18}
\]

Now `(q,c^(q))=1`, and the preceding proof applies.

### 6.3 Large `q`

If `q>L^D`, use only `|f_c|<=1`:

\[
|\Delta(f_c,X;q,a)|
\ll \frac Xq+1+\frac X{\varphi(q)}.
\tag{19}
\]

The elementary inequality

\[
\varphi(q)\ge\sqrt{q/2}
\tag{20}
\]

implies that choosing `D` larger than twice the requested Siegel--Walfisz exponent makes (19) `O(XL^{-R})`.

Therefore, uniformly for polynomial adversarial `c`, all reduced residues, and all moduli,

\[
\boxed{
|\Delta(f_c,X;q,a)|
\ll_{K,R}X(\log X)^{-R}.
}
\tag{21}
\]

**Classification:** `proved_lemma`.

---

## 7. Prime-supported BV for `f_c`

On primes,

\[
f_c(p)=-1+1_{p|c}.
\]

Write

\[
e_c(p)=1_{p|c}.
\]

Then

\[
f_c1_{\mathbb P}=-1_{\mathbb P}+e_c.
\tag{22}
\]

Granville--Shao themselves identify the classical Bombieri--Vinogradov theorem with their BV hypothesis for `1_P`.

For the target spike,

\[
\sum_{q\le Q}
\max_{(a,q)=1}|\Delta(e_c,X;q,a)|
\ll
Q\omega(c)
+\omega(c)\sum_{q\le Q}\frac1{\varphi(q)}.
\tag{23}
\]

Since `omega(c)<<_K log x` and `Q<=x^(1/2)`, this is

\[
x^{1/2}(\log x)^{O_K(1)},
\]

which is fixed-power smaller than `X(log x)^(-M)` throughout the Granville--Shao range

\[
X\ge x(\log x)^{-\gamma}.
\]

The one scale mismatch is purely logarithmic: choose the final `B` large enough that the global

\[
Q=x^{1/2}L^{-B}
\]

lies within the ordinary prime-BV range at the shortest `X=xL^{-gamma}`. This costs only the fixed shift `gamma/2+O(1)`.

Thus Granville--Shao hypothesis (2.1) holds uniformly in `c`.

**Classification:** `proved reduction + classical literature input`.

---

## 8. Granville--Shao gives centered target-sieved BV

Sections 4, 6, and 7 verify every hypothesis of Granville--Shao Theorem 2.1 for the current-scale function `f_c`.

Hence, after requesting enough spare logarithms internally,

\[
\boxed{
\sum_{q\le x^{1/2}L^{-B}}
\max_{(a,q)=1}
|\Delta(f_c,x;q,a)|
\ll_{A,K}xL^{-A}.
}
\tag{24}
\]

This is uniform for every `|c|<=x^K`.

No target averaging has appeared.

---

## 9. Centered-to-raw conversion on `(q,c)=1`

The H4 descendant needs the raw progression sum, not only `Delta`.

For `(q,c)=1`,

\[
\sum_{\substack{n\le x\\(n,q)=1}}f_c(n)
=
\sum_{n\le x}\mu(n)1_{(n,cq)=1}.
\tag{25}
\]

Since

\[
|cq|\le x^{K+1/2},
\]

(16) applies to the enlarged target `cq` with a changed fixed polynomiality exponent. Thus

\[
\left|
\sum_{\substack{n\le x\\(n,q)=1}}f_c(n)
\right|
\ll xL^{-R}
\]

uniformly over the whole modulus family. Therefore

\[
\sum_{\substack{q\le Q\\(q,c)=1}}
\frac1{\varphi(q)}
\left|
\sum_{\substack{n\le x\\(n,q)=1}}f_c(n)
\right|
\ll xL^{-R+O(1)}.
\]

Choosing `R` larger by a fixed amount converts (24) into the corresponding raw fixed-endpoint theorem.

**Classification:** `proved_lemma`.

---

## 10. Endpoint maximum and smooth weights

Granville--Shao is a fixed-endpoint theorem, but the H4 application needs endpoint maxima.

Fix `M>A+6` and grid `[xL^{-M},x]` with spacing

\[
H=xL^{-M}.
\]

There are only `L^M` gridpoints. Apply the raw fixed-endpoint theorem at every gridpoint with enough spare logarithms. Since each gridpoint `t>=xL^{-M}`,

- `|c|<=x^K<=t^{2K}` for large `x`;
- the global `Q` fits the root-minus-log range at scale `t` after a fixed `M/2+O(1)` shift in `B`.

Between neighboring gridpoints, an interval of length at most `H` contributes absolutely

\[
\sum_{q\le Q}\left(\frac Hq+1\right)
\ll xL^{-M+1}+x^{1/2},
\]

which is negligible. The same bound handles `z<xL^{-M}`.

This proves the endpoint maximum in (1).

For a weight `W_q`, Abel summation gives

\[
\left|
\sum_{n\equiv r(q)}f_c(n)W_q(n)
\right|
\le
\max_z|S_{q,r}(z)|
\left(2\|W_q\|_\infty+\operatorname{Var}(W_q)\right).
\tag{26}
\]

Any fixed-polylog H4 smooth-weight budget is therefore absorbed by requesting finitely many additional logarithms.

**Classification:** `proved_lemma`.

---

## 11. Exact Route287 attachment

G619's hostile-certified descent supplies

\[
k_2E_1+an_2=c_2,
\]

with

\[
(E_1,c)=1,
\qquad
(a,E_1)=1,
\qquad
(n_2,c)=1.
\tag{27}
\]

Hence

\[
n_2\equiv c_2\bar a\pmod{E_1}
\]

is a reduced residue, since `c_2|c` and `(E_1,c)=1`.

The theorem variables are

\[
q\asymp E_0/d,
\qquad
x_{d,e}\asymp Y/(de).
\tag{28}
\]

Thus (1) applies exactly when (2) holds, equivalently (3).

For one fixed state the natural theorem error is

\[
\frac{Y}{de}L^{-R}.
\]

The complete deterministic state restoration costs

\[
\sum_{d|c}\sum_{e|c/d}\frac1{de}
\le
\left(\sum_{r|c}\frac1r\right)^2
\le(1+\log|c|)^2,
\tag{29}
\]

so two crude fixed logarithms suffice; there is no `tau(c)` charge.

Finally, on the already certified survivor `de<Y^eta`, strict macroscopic H4 balance gives `c asymp aY` with subpower slope `a=N^{o(1)}` and `Y=N^{delta+o(1)}` for fixed `delta>0`. For every fixed small `epsilon`, eventually

\[
|c|\ll Y^{1+\epsilon},
\qquad
x_{d,e}=Y/(de)>Y^{1-\eta},
\]

hence

\[
|c|\ll x_{d,e}^{(1+\epsilon)/(1-\eta)}.
\tag{30}
\]

So one fixed polynomiality exponent `K` works at every retained state. The inherited subpower slope is used only to establish a fixed polynomial relation; it is never multiplied into the logarithmic error.

**Classification:** Route287 ratio deletion `candidate positive component theorem / independently confirmed`.

---

## 12. Comparison with the blind provisional

The post-fence comparison is unusually clean.

The blind G654 provisional independently found:

- SW Satz 1a's exact target-sieved formulation;
- the `omega(c)<=A_1 loglog x` restriction;
- the root-contour finite Euler-product obstruction for arbitrary polynomial targets;
- the exact convolution `f_c=mu*h_c`;
- the failure of fixed-polylog divisor truncation;
- the fact that an averaged/multiplicative-function theorem was the natural next interface.

G644 independently found the same first four structural facts and then supplied the missing modern theorem: Granville--Shao Theorem 2.1.

G654's post-fence source audit found no contradiction in that route and independently rederived its auxiliary target-Mertens, Siegel--Walfisz, prime-supported BV, endpoint, and H4 attachment lemmas.

Accordingly the positive theorem should be treated as having an **independent duplicate confirmation**, not merely a sibling citation.

---

## 13. Primary-source ledger

Primary files preserved under `outputs/G654/sources/` include:

- Granville--Shao 2018 published PDF, SHA-256
  `c4a8ee0b92dd8e8071148369c4cd2b7223b0a43770dccb951e03007cf0d57f58`;
- extracted Granville--Shao text, SHA-256
  `b319961ea350339cff5f9cb95c353011b9c1a242ed500dfac1c5a0afe0fbbfe0`;
- Murty--Vatwani PDF, SHA-256
  `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`;
- full GDZ Siebert--Wolke 1971 manifest plus primary XML/image pages 327--341, including direct visual checks of pp.329--336.

No withdrawn/corrected source was used positively.

---

## Final parent-facing statement

The repaired H4 parent may promote the following **component theorem**, subject to the usual parent-level integration/audit discipline:

> For every fixed macroscopic H4 cell and fixed `eta>0`, after deleting `de>=Y^eta`, every descended target-gcd state satisfying
> \[
> E_0/d\le(Y/(de))^{1/2}(\log(Y/(de)))^{-B}
> \]
> is arbitrary-log negligible, with the exact selector `(n_2,c)=1`, reduced progression residue, endpoint maximum, and inherited fixed-polylog smooth weight retained. The proof is uniform for polynomial-size fixed adversarial targets and uses no target averaging, `tau(c)`, or generic `N^{o(1)}` loss at logarithmic precision.

States failing this ratio condition remain open. Whole punctured H4 remains open.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
