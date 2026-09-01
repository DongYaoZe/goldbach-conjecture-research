# G847 RESULT — end-to-end certification of the classical-BV `(1+a)` threshold

Date: 2026-09-01
Durable child: `goldbach-g847-260901`
Logical session: `s_6ea04cb8137bc6887874ea6b`

## Verdict

\[
\boxed{\textbf{PASS — THE PROJECT MAY PROMOTE A NEW LITERATURE-DEPENDENT COROLLARY}}
\]

Let

\[
K_{\rm BV}(a):=8\bigl(2-a-\log(a-1)\bigr),\qquad 1<a<2,
\tag{0.1}
\]

and let `a_BV` be the unique solution of

\[
K_{\rm BV}(a_{\rm BV})=\frac{1233}{625}=1.9728.
\tag{0.2}
\]

G847 independently hostilely rechecked the frozen G805 fixed-target bad-semiprime theorem, read Runbo Li's published primary source directly, rechecked the count/singular-series normalization, repaired the possible complement `1`, checked semiprime squares and ordering, restored every asymptotic error, and independently certified the root numerically. The result is

\[
\boxed{1.88057742355<a_{\rm BV}<1.88057742356.}
\tag{0.3}
\]

Consequently:

> **Certified Proposition `(1+a)` corollary.** For every fixed real
> \[
> a_{\rm BV}<a\le2,
> \]
> every sufficiently large even integer `N` can be written
> \[
> N=p+rq,
> \qquad r\le q^{a-1},
> \]
> where `p,q` are primes and `r` is either `1` or prime.

Mathematically this is an unconditional corollary of standard published theorems: Bombieri--Vinogradov, the dimension-one Rosser--Iwaniec upper sieve, and Runbo Li's published 2026 Theorem 1.1. Under the project vocabulary it is **literature-dependent**, because G847 does not re-prove those external theorems and G806 leaves Li's last decimal at published-literature rather than internally interval-certified status.

A naming correction is essential. The literal six-decimal number

\[
1.880577
\]

lies **below** the crossing. G847 rigorously checks

\[
K_{\rm BV}(1.880577)>1.9728,
\qquad
K_{\rm BV}(1.880578)<1.9728.
\tag{0.4}
\]

Thus the project may use phrases such as “threshold `a_BV=1.880577423557...`” or state the explicit theorem `(1+1.880578)`, but it must **not** state the literal proposition `(1+1.880577)` on the strength of this argument.

At the exact endpoint `a=a_BV`, the two certified coefficients merely meet. The present `o(1)` upper error gives no strict positive margin, so the endpoint itself is **not certified**.

This is a restricted almost-prime Goldbach theorem, not binary Goldbach. Binary Goldbach remains **OPEN**.

---

## 1. Exact proposition being certified

The primary Li--Liu v2 source defines Proposition `(1+a)`, for `1<=a<=2`, as follows: every sufficiently large even `N` has

\[
N=p+rq,\qquad r\le q^{a-1},
\tag{1.1}
\]

where `p,q` are prime and `r` is either `1` or prime.

For a genuine semiprime complement, orient its two prime factors canonically as

\[
r\le q.
\tag{1.2}
\]

For `1<a<2`, call such a semiprime representation `a`-bad when

\[
r>q^{a-1}.
\tag{1.3}
\]

Define the physical once-counted bad population

\[
\boxed{
B_a(N)=\#\{N=p+rq:\ p,r,q\text{ prime},\ r\le q,\ r>q^{a-1}\}.
}
\tag{1.4}
\]

The proof strategy is purely positive-count subtraction: upper-bound `B_a(N)` and compare it with a lower bound for all prime-plus-`P_2` representations. No Möbius/root-number sign is invoked or recycled.

---

## 2. Dependency gate and chronology

The G847 dispatch explicitly warned that G824 and G830 were unfinished at dispatch time.

At G847's dependency gate I recomputed result hashes and read-only state:

- G805: frozen/hash-valid, SHA-256
  `9b34fd26b5974cebfa2844b4dd8e41f0f75e23bddd23b3224680c4ccccad2355`;
- G802: frozen/hash-valid, SHA-256
  `e6535774dd57ab973894e5416cbdd3306cd30704e1e1c1e45c8aafb47220d7c1`;
- G804: frozen/hash-valid, SHA-256
  `59bfff1075c1686ff2ffa1ea9428495abe86aa7fe8f1d47cdd7428d43e90b446`;
- G807: frozen/hash-valid, SHA-256
  `961494ec8a3c6c659faea692997337030ea95862ea06f08e11f0b8a5b8085dfd`;
- G824: now frozen/hash-valid, SHA-256
  `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`, but mathematically unrelated to this theorem and not used;
- G830: still had no `RESULT.sha256` at the gate and was therefore **provisional only**; it was not used positively.

The dedicated Wave35 siblings G845/G846/G848/G849 had no output directories at this gate, so G847 did not assume their conclusions. In particular, G847 itself performs the hostile certification of the G805 theorem needed for the present end-to-end promotion.

Frozen G802/G804/G807 are used as corroborating hostile evidence for normalization/endgame/root arithmetic, but the load-bearing G805 source interface was independently re-derived below rather than accepted merely because G805 was frozen.

Two additional hostile audits became relevant during G847's execution chronology:

- G806 was already frozen/hash-valid when inspected during finalization, SHA-256 `0d6ed2dfd8fe9c4889eb60778fdb1ea609b0f417217f789bbe5a2a9da00d23cf`. It accepts Runbo Li's `1.9728` theorem at **published literature** status after source/sign/fixed-target audit, while explicitly noting that the ancillary Mathematica quadrature was not independently interval-certified. G847 therefore uses `1.9728` exactly at that literature status and does not relabel it as an internally proved numerical lemma.
- G846 froze only after G847 had already completed its independent G805 reconstruction. Its SHA-256 is `674fa1557e8942e4e9e336c21c20c10034ca37a4f609790750faeaca910868dd`. G846's verdict is **REPAIR AND ACCEPT**: replace the overly strong convenient local-density equality by Iwaniec's original dimension-one `Omega_1` product interface; use exact mass `pi(X)` rather than `Li(X)` at the sieve interface; keep `o_a(1)`. These repairs leave the coefficient `8` and root bracket unchanged. G847 adopts those repairs below as post-gate corroboration, not as an unstated prerequisite used to discover the result.

---

## 3. Runbo Li lower bound: primary-source audit

Primary source read directly:

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, **Mathematical Reports** 28(78) (2026), nos. 1--2, 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

The official journal PDF states that `P_r` denotes an integer with at most `r` prime factors counted with multiplicity and defines

\[
D_{1,2}(N)=\#\{p\le N:\ p\text{ prime},\ N-p=P_2\}.
\tag{3.1}
\]

It uses

\[
\boxed{
C(N)=
\prod_{\substack{\ell\mid N\\\ell>2}}
\frac{\ell-1}{\ell-2}
\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right).
}
\tag{3.2}
\]

Theorem 1.1 gives, for every sufficiently large even `N`,

\[
\boxed{
D_{1,2}(N)\ge
1.9728\,C(N)\frac{N}{(\log N)^2}.
}
\tag{3.3}
\]

The final proof was also checked rather than only the introduction: it obtains

\[
4D_{1,2}(N)\ge
7.8912\,C(N)\frac{N}{(\log N)^2}
\]

and divides by four.

Current-status check on 2026-09-01: the official Romanian Academy journal issue and official PDF remain live; targeted searches found no correction, retraction, or withdrawal notice affecting Theorem 1.1.

Local extracted primary text used for cross-check:

`outputs/G128/runbo_li_chen_2026.txt`, SHA-256
`0fc4123421bae6cad440e731054b9877a9b8617def50c36f820f90efef18f45f`.

Status of (3.3): **literature theorem / primary-source audited**.

---

## 4. Independent hostile reconstruction of the G805 bad-count bound

Fix throughout one adversarial sufficiently large even integer `N` and one fixed `a` in the threshold regime. Put

\[
b=a-1\in(0,1),\qquad
\beta=\frac{b}{1+b}=\frac{a-1}{a},
\qquad R_0=N^\beta.
\tag{4.1}
\]

If `N=p+rq` is `a`-bad, then

\[
r>q^b\quad\Longrightarrow\quad q<r^{1/b},
\tag{4.2}
\]

whereas positivity gives

\[
q<N/r.
\tag{4.3}
\]

The two bounds cross exactly at `r=R_0`. Also canonical ordering `r<=q` implies `r<=sqrt N`. Hence every physical bad triple lies in one of

\[
r\le R_0,\quad q<r^{1/b},
\tag{4.4}
\]

or

\[
R_0<r\le\sqrt N,\quad q<N/r.
\tag{4.5}
\]

This is crucial: the true bad condition does have a branch below the nominal exponent `N^beta`; G847 does not silently discard it.

### 4.1 Fixed-`r` prime-preserving sieve

Fix a prime `r` not dividing `N`, and let `X` be a fixed positive power of `N`. Consider

\[
\mathcal A_r(X)=\{N-rq:q\le X,\ q\text{ prime}\}.
\tag{4.6}
\]

For squarefree `d` formed from odd primes not dividing `Nr`,

\[
|\mathcal A_{r,d}(X)|
=
\pi(X;d,N\bar r).
\tag{4.7}
\]

The residue `N\bar r mod d` is reduced. This is the exact place where a fixed-target/moving-residue error could have invalidated the route.

Bombieri's original large-sieve paper was inspected directly. Its Theorem 5A gives the Bombieri--Vinogradov form with a maximum over reduced residue classes and modulus range

\[
q\ll \sqrt X(\log X)^{-B_A}
\]

(up to notation and the standard `psi`-to-`pi` partial summation). Therefore the estimate is uniform in the residue selected by the fixed `N` and current `r`; no averaging over Goldbach targets is introduced.

Take

\[
D=X^{1/2}(\log X)^{-B},
\qquad
z=D^{1/2}.
\tag{4.8}
\]

Then the dimension-one sieve parameter is exactly

\[
s=\frac{\log D}{\log z}=2.
\tag{4.9}
\]

Use Iwaniec's original dimension-one `Omega_1` product theorem here. This is the source-interface repair later independently recorded by frozen G846: because primes dividing the adversarial target `N` are deleted from the sieve-prime set, one should not demand a stronger target-uniform density equality. Deleting local primes only decreases the relevant product ratio, so `Omega_1` holds with the full odd-prime product as an upper majorant. In this interface the standard sieve function has

\[
F(2)=e^\gamma.
\tag{4.10}
\]

The local density is

\[
\frac{\omega(\ell)}\ell=\frac1{\ell-1}
\qquad(\ell\nmid Nr,\ \ell>2),
\]

so

\[
V_{N,r}(z)=
\prod_{\substack{2<\ell<z\\\ell\nmid Nr}}
\left(1-\frac1{\ell-1}\right).
\tag{4.11}
\]

Using

\[
\frac{\ell-2}{\ell-1}
=\left(1-\frac1\ell\right)
\left(1-\frac1{(\ell-1)^2}\right)
\tag{4.12}
\]

and Mertens' product gives the safe uniform upper asymptotic

\[
V_{N,r}(z)
\le
\frac{2e^{-\gamma}}{\log z}
C(N)\frac{r-1}{r-2}(1+o(1)).
\tag{4.13}
\]

If `r>=z`, the extra displayed `r`-factor is unnecessary but is greater than one and hence remains a safe upper bound. Primes dividing `N` above the current sieve cutoff likewise only enlarge the full `C(N)` in (3.2).

Since `Li(X)~X/log X` and

\[
\log z=(1/4+o(1))\log X,
\]

the upper-sieve main is

\[
\boxed{
\#\{q\le X:q\text{ prime},\ N-rq\text{ prime}\}
\le
(8+o(1))C(N)\frac{r-1}{r-2}
\frac{X}{(\log X)^2}+E_r(X),
}
\tag{4.14}
\]

where for every prescribed fixed `A`, after choosing the BV logarithmic level sufficiently deep,

\[
E_r(X)\ll_A\frac{X}{(\log X)^A}
\tag{4.15}
\]

uniformly in the present `r`-range.

The factor `8` has been independently reconstructed:

- `2e^{-gamma}` from the odd-prime Mertens/local-density product;
- `1/log z ~ 4/log X`;
- `F(2)=e^gamma`;
- one prime density `Li(X)~X/log X`.

There is no semiprime-order multiplicity hidden in this `8`.

### 4.2 Sifted small-prime endpoint

The sieve removes a desired prime value `p=N-rq` if `p<z`, because then `p` divides the sifting product. Restore all such target triples globally.

Across the canonical physical set, a fixed prime `p` fixes the integer `N-p`, which has at most one factorization into two primes with `r<=q`. In all relevant branches,

\[
z\le N^{1/(4a)+o(1)}.
\]

Hence the omitted target representations are at most

\[
\pi(N^{1/(4a)+o(1)})=o(N/\log^2N).
\tag{4.16}
\]

### 4.3 Prime `r` dividing the target

If `r|N`, then `p=N-rq` is divisible by `r`. If `p` is prime, it must be `p=r`, leaving at most one `q` for that `r`. Thus this branch contributes

\[
O(\omega(N))=o(N/\log^2N).
\tag{4.17}
\]

### 4.4 The true sub-threshold bad branch

For `r<=R_0` use `X_r=r^{1/b}`. Put `eta=beta/2`.

For `r<=N^eta`, even discarding primality of `p`,

\[
\sum_{r\le N^\eta\atop r\text{ prime}}
\pi(r^{1/b})
\ll N^{\eta(1+1/b)+o(1)}
=N^{1/2+o(1)}.
\tag{4.18}
\]

For `N^eta<r<=R_0`, (4.14), a standard prime-counting upper estimate, and partial summation give

\[
\sum_{N^\eta<r\le R_0\atop r\text{ prime}}
\frac{r^{1/b}}{(\log r^{1/b})^2}
\ll_a
\frac{R_0^{1+1/b}}{(\log N)^3}
=rac{N}{(\log N)^3}.
\tag{4.19}
\]

The summed BV remainders are also arbitrary-log small after choosing `A` larger. Therefore

\[
\boxed{
B_a^{(<R_0)}(N)
=o\left(C(N)\frac{N}{(\log N)^2}\right).
}
\tag{4.20}
\]

This repairs the potentially dangerous shortcut `r>=N^beta`: the shortcut is false pointwise but correct at main-coefficient scale.

### 4.5 Main branch and exact coefficient

For `R_0<r<=sqrt N`, put `X_r=N/r` and drop `q>=r`; this enlarges a positive count and is therefore legal.

Summing (4.14),

\[
B_a^{(\ge R_0)}(N)
\le
(8+o(1))C(N)N
\sum_{R_0<r\le\sqrt N\atop r\text{ prime}}
\frac1{r(\log(N/r))^2}
+o\left(C(N)\frac{N}{\log^2N}\right).
\tag{4.21}
\]

Uniform PNT/partial summation on the fixed power interval `N^beta<r<=N^{1/2}` gives

\[
\sum_{R_0<r\le\sqrt N\atop r\text{ prime}}
\frac1{r(\log(N/r))^2}
=
\frac{1+o(1)}{(\log N)^2}
\int_\beta^{1/2}\frac{dt}{t(1-t)^2}.
\tag{4.22}
\]

Now

\[
\int\frac{dt}{t(1-t)^2}
=\log\frac{t}{1-t}+\frac1{1-t}.
\]

Using

\[
\frac\beta{1-\beta}=a-1,
\qquad
\frac1{1-\beta}=a,
\]

gives

\[
\int_\beta^{1/2}\frac{dt}{t(1-t)^2}
=2-a-\log(a-1).
\tag{4.23}
\]

Combining (4.20)--(4.23),

\[
\boxed{
B_a(N)
\le
\left(8(2-a-\log(a-1))+o(1)\right)
C(N)\frac{N}{(\log N)^2}.
}
\tag{4.24}
\]

This is the G805 theorem, now independently hostilely re-derived by G847 in the regime needed for the crossing.

Status: **proved application of published BV + linear-sieve inputs**.

---

## 5. Uniform error ledger

The end-to-end theorem needs more than the formal main coefficient. G847 checked each family of errors at fixed `a>a_BV`.

### 5.1 Bombieri--Vinogradov remainders

On the main branch `X_r=N/r` is between fixed powers `N^{1/2}` and `N^{1/a}`. Hence

\[
\sum_r\frac{X_r}{(\log X_r)^A}
\ll_a
\frac{N}{(\log N)^A}
\sum_{N^\beta<r\le\sqrt N\atop r\text{ prime}}rac1r
\ll_a\frac{N}{(\log N)^A}.
\tag{5.1}
\]

Even an elementary integer harmonic bound would lose at most one spare logarithm, so there is no fragile dependence here.

On the lower branch `X_r=r^{1/b}`, prime partial summation gives

\[
\sum_{N^\eta<r\le R_0\atop r\text{ prime}}
\frac{r^{1/b}}{(\log r^{1/b})^A}
\ll_a\frac{N}{(\log N)^{A+1}}.
\tag{5.2}
\]

Thus the required post-`r` restoration remains arbitrary-log small.

### 5.2 Linear-sieve intrinsic error

The Rosser--Iwaniec sieve contributes a relative

\[
O((\log D)^{-1/3})=o(1)
\]

uniformly because every `X_r` in the analytic ranges is a fixed positive power of `N`. After summation it changes only the `o(1)` in (4.24).

### 5.3 Mertens/PNT/local-factor errors

All variables range over compact fixed exponent intervals once `a` is fixed. The Mertens and PNT asymptotics are therefore uniform on the relevant power scales. The excess

\[
\frac{r-1}{r-2}-1=O(1/r)
\]

is power-negligible in the main branch.

### 5.4 Physical exceptional families

The small sifted-prime correction (4.16), `r|N` correction (4.17), and very-small-`r` branch (4.18) are each power smaller than `N/log^2N`.

Finally,

\[
C(N)\ge C_0:=
\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)>0,
\tag{5.3}
\]

because every target-dependent factor `(ell-1)/(ell-2)` is greater than one. Hence every displayed `o(N/log^2N)` term is also negligible on the natural `C(N)N/log^2N` scale.

No target averaging is used anywhere in this ledger.

---

## 6. Count normalization and the complement `1`

The frozen G802/G804 normalization audits were rechecked against Runbo Li's primary definition.

Because the phrase “at most two prime factors” can create a convention question at the integer `1`, define the repaired count

\[
D^*_{1,2}(N)
:=
\#\{p<N:\ p\text{ prime},\ 2\le N-p,\ \Omega(N-p)\le2\}.
\tag{6.1}
\]

Whatever convention one adopts for `P_2` at `1`, there is at most one problematic value, namely `p=N-1`. Therefore

\[
\boxed{D^*_{1,2}(N)\ge D_{1,2}(N)-1.}
\tag{6.2}
\]

Every element of `D^*_{1,2}` is of one of the following types.

### Prime complement

If `N-p=q` is prime, choose `r=1`. Then

\[
1\le q^{a-1},
\]

so the representation is automatically good.

### Product of two distinct primes

Write the complement uniquely in nondecreasing order

\[
N-p=rq,\qquad r<q.
\]

It contributes once to Li's count and once to the canonical bad count if and only if (1.3) holds. There is no factor two from swapping the factors.

### Prime square

If `N-p=r^2`, the canonical factorization is still unique and is counted once. For `1<a<2` and `r>1`,

\[
r>r^{a-1},
\]

so every square semiprime belongs to `B_a`, exactly as required by the subtraction. There is no half-weight or doubled diagonal.

Thus

\[
B_a(N)<D^*_{1,2}(N)
\tag{6.3}
\]

forces at least one representation that is either a prime complement or a non-bad canonical semiprime. In both cases Proposition `(1+a)` holds.

Both (3.3) and (4.24) are **raw unweighted representation counts**, and both use exactly the same `C(N)` from (3.2). The conventional Hardy--Littlewood binary Goldbach series is `2C(N)`, but no conversion to that convention occurs in either side of the present comparison. There is no missing factor `2`.

---

## 7. Rigorous crossing root

Set

\[
K_{\rm BV}(a)=8(2-a-\log(a-1)).
\]

For `1<a<2`,

\[
K'_{\rm BV}(a)
=-8\left(1+\frac1{a-1}\right)<0.
\tag{7.1}
\]

Moreover `K_BV(a)->infinity` as `a->1+` and `K_BV(2)=0`, so (0.2) has exactly one root.

G847 created an independent interval-arithmetic checker `root_check.py`, using exact rational endpoints and 80-digit `mpmath.iv` intervals. It proves

\[
K_{\rm BV}(1.88057742355)-1.9728>0,
\]

\[
K_{\rm BV}(1.88057742356)-1.9728<0.
\]

More explicitly, the certified interval signs are approximately

\[
+1.2627331954\times10^{-10}
\]

and

\[
-4.4576159287\times10^{-11}.
\]

Therefore

\[
\boxed{1.88057742355<a_{\rm BV}<1.88057742356.}
\tag{7.2}
\]

The same checker proves the rounding warning

\[
K_{\rm BV}(1.880577)-1.9728
>7.2364\times10^{-6}>0,
\tag{7.3}
\]

whereas

\[
K_{\rm BV}(1.880578)-1.9728
<-9.8484\times10^{-6}<0.
\tag{7.4}
\]

Hashes:

- `root_check.py`: `40da00c5bdd4b2bd6cbe670b7c5442ab5944f531d92fd997f91c183fd5f12dd2`;
- `root_check.txt`: `8a8dfb3cd543c2dbe570bf6cfcab526368c082e0dc90e3faa19a16204b289f1c`.

The interval computation only certifies an explicit elementary transcendental inequality; it is not finite evidence for the infinite theorem.

---

## 8. End-to-end subtraction theorem

Fix once and for all

\[
a_{\rm BV}<a<2.
\]

Define the positive coefficient gap

\[
\delta(a)
:=
\frac{1233}{625}-K_{\rm BV}(a)>0.
\tag{8.1}
\]

The proved bad-count estimate (4.24) may be written

\[
B_a(N)
\le
\left(K_{\rm BV}(a)+\varepsilon_a(N)\right)
C(N)\frac{N}{(\log N)^2},
\qquad
\varepsilon_a(N)\to0.
\tag{8.2}
\]

For sufficiently large `N`, choose the threshold so that

\[
|\varepsilon_a(N)|<\delta(a)/2.
\]

Runbo Li (3.3) and the endpoint repair (6.2) then give

\[
\begin{aligned}
D^*_{1,2}(N)-B_a(N)
&\ge
\left(\frac{1233}{625}-K_{\rm BV}(a)-\varepsilon_a(N)\right)
C(N)\frac{N}{(\log N)^2}-1\\
&\ge
\frac{\delta(a)}2
C(N)\frac{N}{(\log N)^2}-1.
\end{aligned}
\tag{8.3}
\]

By (5.3), the last quantity tends to `+infinity`. Hence

\[
D^*_{1,2}(N)>B_a(N)
\]

for every sufficiently large even `N`. Section 6 then supplies a good representation (1.1).

For `a=2`, the conclusion is immediate from the same positive `D^*_{1,2}` count: every canonical semiprime has `r<=q=q^{a-1}`, and every prime complement is represented with `r=1`.

Thus G847 certifies

\[
\boxed{
\forall\,a\in(a_{\rm BV},2]\text{ fixed},\quad
\text{Proposition }(1+a)\text{ is true.}
}
\tag{8.4}
\]

This quantifier is “for each fixed `a`”: the sufficiently-large threshold for `N` may depend on `a`, as usual. G847 does not claim a single `N_0` uniform as `a\downarrow a_BV`.

---

## 9. Endpoint and wording discipline

### Exact crossing

At `a=a_BV`, the certified main coefficients are equal. From

\[
B_a(N)\le(1.9728+o(1))C(N)N/\log^2N
\]

and

\[
D_{1,2}(N)\ge1.9728C(N)N/\log^2N
\]

one cannot infer strict inequality. Therefore

\[
\boxed{a=a_{\rm BV}\text{ is not certified by this argument}.}
\tag{9.1}
\]

### Six-decimal label

Because `1.880577<a_BV`, the shorthand “the `(1+1.880577)` theorem” is mathematically false if read literally. Safe project wording is one of:

- “the classical-BV `(1+a)` theorem for every fixed `a>a_BV`, `a_BV=1.880577423557...`”;
- “the threshold near `1.880577424`”;
- the explicit Proposition `(1+1.880578)`.

The title of G847 is therefore interpreted as a threshold label, not as certification of the truncated six-decimal exponent.

---

## 10. Primary-source ledger

### Runbo Li — used positively

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

Directly checked: definition of `P_r`, definition of `D_{1,2}`, equation for `C(N)`, Theorem 1.1, and final `7.8912/4=1.9728` proof line. Current official journal status checked 2026-09-01.

### Bombieri--Vinogradov — used positively

E. Bombieri, *On the large sieve*, Mathematika 12 (1965), 201--225. The primary full text was opened from the MathNet archive. Theorem 5A gives the needed square-root-level modulus sum with the maximum over reduced residues. The standard passage from `psi` to `pi` is by partial summation.

This exact maximum is what makes the moving residue `N\bar r mod d` legal for every fixed target `N`.

### Linear sieve — used positively

H. Iwaniec, *Rosser's sieve*, Acta Arithmetica 36 (1980), 171--202, DOI `10.4064/aa-36-2-171-202`. The original full-text primary paper was opened directly from the ICM/Acta archive. Its Theorem 1 gives the upper/lower linear-sieve bounds in terms of `F(s),f(s)`, and its dimension-one table gives `beta=2`, `A=2e^gamma`; hence for `2<=s<=3`, `F(s)=2e^gamma/s` and in particular `F(2)=e^gamma`.

The companion H. Iwaniec paper *A new form of the error term in the linear sieve*, Acta Arithmetica 37 (1980), 307--320, DOI `10.4064/aa-37-1-307-320`, was also checked at the current official IMPAN record; no correction affecting the standard sieve interface was found.

For modern theorem-facing notation G847 additionally read the current Li--Liu primary TeX `1+1.9v2.tex`, which states the standard upper linear sieve

\[
S(\mathscr A,\mathscr P,z)
\le XV(z)(F(s)+O((\log D)^{-1/3}))+R_D
\]

and `F(s)=2e^gamma/s` for `1<=s<=3`.

Local TeX SHA-256:
`819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

### Proposition `(1+a)` definition

Jiamin Li and Jianya Liu, *Theorem `(1+1.9)` on the Goldbach Conjecture*, arXiv:2606.05224v2. The current primary TeX was read directly for the exact parametrized proposition (1.1). No theorem from this preprint is needed to prove (8.4); only its terminology is adopted.

No withdrawn/corrected result was used positively.

---

## 11. Hostile checklist

| Possible failure | G847 finding |
|---|---|
| G805 frozen but not independently checked | **RECHECKED / PASS** |
| moving residue `N r^{-1}` incompatible with BV | **PASS: Bombieri max over reduced residues** |
| BV applied separately for each `r` then illegal family restoration | **PASS: uniform bound sums to arbitrary-log error** |
| true bad range below `N^beta` omitted | **PASS: independently restored as lower-order branch** |
| sieve survivor count loses prime `p<z` | **PASS: globally restored, power-negligible** |
| `r|N` destroys reduced residue | **PASS: separate `O(omega(N))` branch** |
| dimension/local product wrong | **PASS: `1/(ell-1)` and exact `C(N)` reconstruction** |
| factor `8` is a hidden double count | **NO: analytic sieve constant, not multiplicity** |
| Li and bad bound use different `C(N)` | **NO: identical convention** |
| Li count logarithmically weighted | **NO: raw prime count** |
| semiprime `r<q` counted twice | **NO: canonical `r<=q`** |
| square `r=q` needs half/double weight | **NO: counted once, and bad for `a<2`** |
| prime complements mistakenly subtracted | **NO: automatically good, outside `B_a`** |
| complement `1` | **REPAIRED by `D^*>=D-1`** |
| endpoint `a=a_BV` follows from equality | **NO / not certified** |
| literal `a=1.880577` is above threshold | **FALSE: it is below threshold** |
| `a=1.880578` | **PASS** |
| target averaging used | **NO** |
| binary Goldbach follows | **NO** |

---

## 12. Claim classification

- **proved_lemma / literature-dependent:** the physical fixed-target bad-semiprime estimate (4.24), after an independent G847 hostile reconstruction from standard BV and the corrected Rosser--Iwaniec `Omega_1` interface;
- **literature:** Runbo Li's published Theorem 1.1 (3.3), structurally hostile-audited by G806; its decimal is not relabeled as internally interval-certified;
- **proved_lemma:** same-count bridge, unique semiprime ordering, square handling, and `D^*>=D-1` repair;
- **finite_verified exact analytic diagnostic:** interval root bracket (7.2), and signs at `1.880577` and `1.880578`;
- **proved_corollary:** Proposition `(1+a)` for every fixed `a_BV<a<=2`;
- **not proved:** the endpoint `a=a_BV`;
- **refuted as wording:** literal promotion of `a=1.880577` from this coefficient comparison;
- **open:** binary Goldbach.

## Final conclusion

The G805 classical Bombieri--Vinogradov route survives the end-to-end hostile gate. Combined with Runbo Li's current published `1.9728` theorem it gives a genuine unconditional restricted-almost-prime result:

\[
\boxed{
1.88057742355<a_{\rm BV}<1.88057742356,
\qquad
\forall a>a_{\rm BV}\text{ fixed},\quad (1+a)\text{ holds}
}
\]

(with `a<=2` in the Li--Liu parametrization).

The nearest simple six-decimal explicit exponent certified by rounding upward is

\[
\boxed{a=1.880578.}
\]

This is a meaningful strengthening of the previously published `(1+1.9)`-type benchmark, but it remains on the almost-prime side of the parity barrier.

\[
\boxed{\textbf{Binary Goldbach remains OPEN.}}
\]


