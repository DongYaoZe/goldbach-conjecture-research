# G138 RESULT — direct fixed-target analysis of the minimal `n+pq=N` semiprime packet

Date: 2026-08-29  
Durable child: `goldbach-g138-260829`  
Logical session: `s_0095ad3d08330f99783838b0`

## Verdict

**No direct shell-only treatment of the minimal Route069 semiprime survivor can close the Route010 `N/log N` margin. The first obstruction occurs before Cauchy and before any delicate Kloosterman estimate: the isolated semiprime shell has a genuine negative main term at exactly the parent scale (with the target singular factor), and averaging over the small prime `p` does not supply an extra logarithm.**

At the sign-optimal cutoff

\[
\alpha=N^{1/3},
\]

consider the macroscopic semiprime cell

\[
m=pq,\qquad p\asymp N^u,\quad q\asymp N^{1-u},\qquad 0<u<1/3,
\]

with `m` in a fixed positive proportion of `N`. On primitive squarefree support the exact Route006 centered coefficient is

\[
C_N(pq)=-\log p-J_N(pq),
\]

and the audited full mean gives, uniformly in this bulk,

\[
J_N(pq)=-\mathfrak S(N)+O_A((\log N)^{-A}).
\]

Hence

\[
\boxed{C_N(pq)=\mathfrak S(N)-\log p+o(1)=-(u+o(1))\log N<0.}
\tag{0.1}
\]

The whole multiplicative `p`-shell therefore has one sign. There is no Möbius cancellation inside this minimal `P2` cell to be uncovered by averaging `p`.

For fixed `p\nmid N`, the exact two-linear-form local factor for

\[
q,\qquad N-pq
\]

is

\[
\boxed{
\mathfrak S_{p}(N)
=\mathfrak S(N)\frac{p-1}{p-2}.
}
\tag{0.2}
\]

Thus the `p`-average does not average away the singular series; its local correction is positive and tends to `1`.

A Hardy--Littlewood/circle-method main-term calculation predicts, for one multiplicative shell `P<p\le2P`, `P=N^u`,

\[
\boxed{
T_P(N)
\sim
-c_{\rho,u}\,\mathfrak S(N)\frac{N}{\log N}
}
\tag{0.3}
\]

for the derivative-dominated centered shell, where `c_{\rho,u}>0` depends only on the macroscopic `pq/N` window. This is a **heuristic/asymptotic prediction**, not used as proof below. A fixed exponent interval contains `\Theta(\log N)` such multiplicative shells, so the corresponding predicted signed mass is of order `\mathfrak S(N)N`.

More importantly, there is an unconditional obstruction that does not assume Hardy--Littlewood:

> **Target-average obstruction.** There is a fixed G138 box around the minimal geometry `p\asymp N^{1/6}`, `q\asymp N^{5/6}` and a constant `c>0` such that, for every sufficiently large scale `X`, some even `N\asymp X` satisfies
> \[
> T_{\rm box}(N)\le -c\frac{N}{\log N}.
> \]
> If one restricts the averaging to targets divisible by
> \[
> W_X=\prod_{\ell\le \log\log X}\ell,
> \]
> then some such `N` satisfies the stronger bound
> \[
> \boxed{
> T_{\rm box}(N)
> \le
> -c\frac{W_X}{\varphi(W_X)}\frac{N}{\log N}
> \asymp
> -c e^\gamma\log\log\log N\,\frac{N}{\log N}.
> }
> \tag{0.4}
> \]

The proof uses only the prime number theorem, the classical Siegel--Walfisz theorem for the polylogarithmic modulus `W_X`, and the already-audited exact coefficient (0.1). Therefore a uniform shell-only estimate

\[
T_{\rm box}(N)=o(N/\log N)
\]

is **false**, and even a uniform fixed-constant lower bound `T_box(N)\ge-CN/log N` is false for this isolated negative box.

This does **not** contradict Route010: the `N` produced by the averaging argument is not asserted to be a Goldbach counterexample, and its complete Route006 packet contains other sectors. It proves a theorem-design obstruction: any successful argument must keep positive sectors coupled to this negative semiprime main before absolute values/Cauchy. A perfect dispersion theorem for the shell error alone would merely reveal the wrong-sign main more accurately.

The current Chen/Wu/Runbo theory is consistent with this normalization. Runbo Li's record lower bound

\[
D_{1,2}(N)\ge1.9728\,C(N)\frac{N}{(\log N)^2},
\qquad \mathfrak S(N)=2C(N),
\]

lives on the **unweighted** Goldbach-with-`P2` scale `\mathfrak S(N)N/log^2N`. Restoring the Route006 factors `\Lambda(n)\asymp\log N` and `\log p\asymp u\log N` raises a fixed exponent band by two logarithms to the `\mathfrak S(N)N` scale. Moreover Wu/Runbo use one-sided nonnegative switching inequalities, so their certificates cannot be multiplied by the sign-changing Route006 centered coefficient.

**Goldbach remains open.**

---

## 1. Exact packet and dyadic geometry

Fix constants

\[
0<\rho_1<\rho_2<1,
\qquad
0<u<1/3,
\]

and let

\[
P=N^u,\qquad P<p\le2P,\qquad \rho_1N<pq\le\rho_2N.
\tag{1.1}
\]

Then

\[
q\asymp Q:=N/P=N^{1-u}.
\]

For fixed `u<1/3` and large `N`,

\[
p<N^{1/3}<q.
\]

Thus `p` is the unique factor of `pq` below the Route069 cutoff `alpha=N^(1/3)`. If `(pq,N)=1`, the exact primitive centered coefficient from the full Route006 kernel is

\[
\boxed{
C_N(pq)=-\log p-J_N(pq).
}
\tag{1.2}
\]

No general Möbius quotient is being assumed here. This is the literal `P2` branch of the endpoint smooth-core decomposition.

Because `pq\asymp N`, the fixed-power full-mean estimate applies:

\[
J_N(pq)=-\mathfrak S(N)+O_A((\log N)^{-A}).
\tag{1.3}
\]

Therefore

\[
C_N(pq)=\mathfrak S(N)-\log p+O_A((\log N)^{-A}).
\tag{1.4}
\]

Uniformly in `N`,

\[
\mathfrak S(N)\ll\log\log N.
\tag{1.5}
\]

Consequently, for any fixed `u>0`,

\[
C_N(pq)=-(u+o(1))\log N,
\tag{1.6}
\]

uniformly on (1.1). The sign is eventually negative throughout the whole shell.

Define the exact shell scalar

\[
T_P(N;\rho_1,\rho_2)
:=
\sum_{\substack{P<p\le2P\\p\ {m prime}}}
\sum_{\substack{q\ {m prime}\\\rho_1N<pq\le\rho_2N}}
\Lambda(N-pq)\,C_N(pq),
\tag{1.7}
\]

with the usual convention that `N-pq` lies in the positive range. On the primitive cell every summand is nonpositive for sufficiently large `N`; if `N-pq` is prime it is strictly negative.

This point is strategically decisive. Any gain must come from cancellation **with a different Route006 sector**, not from sign oscillation among the terms of (1.7).

---

## 2. Exact local factor for the fixed-`p` prime pair

For fixed odd prime `p\nmid N`, consider the two affine forms in `q`

\[
L_1(q)=q,
\qquad
L_2(q)=N-pq.
\tag{2.1}
\]

Let `nu_l` be the number of residue classes modulo a prime `l` on which

\[
L_1(q)L_2(q)\equiv0\pmod l.
\]

Then:

- `nu_2=1`, since `N` is even and the two roots coincide modulo `2`;
- if `l|N`, `l>2`, then `nu_l=1`;
- if `l=p`, then `nu_l=1`, since `p\nmid N`;
- otherwise `nu_l=2`.

Hence the Hardy--Littlewood two-form singular product is

\[
\begin{aligned}
\mathfrak S_p(N)
&=
\prod_l\frac{1-\nu_l/l}{(1-1/l)^2}\\
&=
2C_2
\prod_{\substack{l|N\\l>2}}
\frac{l-1}{l-2}
\cdot\frac{p-1}{p-2}\\
&=
\boxed{\mathfrak S(N)\frac{p-1}{p-2}}.
\end{aligned}
\tag{2.2}
\]

Thus the additional average over `p` has no local sign oscillation. The local multiplier `(p-1)/(p-2)` is positive and equals `1+O(1/p)`.

This is an exact algebraic local-factor computation. The use of the product as an asymptotic constant in the next section is heuristic unless a suitable prime-pair theorem is assumed.

---

## 3. Full normalization: where the logarithms actually go

### 3.1 One multiplicative `p`-shell

Heuristically, or under the corresponding uniform two-linear-form prime-pair asymptotic, for fixed `p` one has

\[
\sum_{\substack{q\ {m prime}\\\rho_1N<pq\le\rho_2N}}
\Lambda(N-pq)
\sim
\mathfrak S_p(N)
\frac{(\rho_2-\rho_1)N/p}{\log(N/p)}.
\tag{3.1}
\]

The reflected `Lambda` has already supplied the `log N` prime weight, so only the `q`-prime density `1/log(N/p)` remains.

Using

\[
\sum_{P<p\le2P}\frac{\log p}{p}
=\log2+o(1)
\tag{3.2}
\]

and (1.6), the derivative piece of (1.7) has predicted main

\[
-\frac{(\rho_2-\rho_1)\log2}{1-u}
\mathfrak S(N)\frac{N}{\log N}.
\tag{3.3}
\]

The `+mathfrak S(N)` part of the centered coefficient is smaller by one logarithm:

\[
\asymp
\frac{(\rho_2-\rho_1)\log2}{u(1-u)}
\mathfrak S(N)^2\frac{N}{(\log N)^2}.
\tag{3.4}
\]

Since `mathfrak S(N)=O(loglog N)`, (3.4) is lower order compared with (3.3). Thus the predicted shell main is negative at scale

\[
\boxed{\mathfrak S(N)N/\log N.}
\tag{3.5}
\]

For the literal minimal exponent `u=1/6` and, for example, a window of width `rho_2-rho_1=1/3`, the leading coefficient in (3.3) is

\[
\frac{2}{5}\log2=0.277258\ldots .
\tag{3.6}
\]

This numerical constant is only a Hardy--Littlewood calibration, not an unconditional asymptotic claim.

### 3.2 Fixed exponent interval

A fixed exponent interval

\[
u_0\le\frac{\log p}{\log N}\le u_1<1/3
\]

contains `Theta(log N)` multiplicative dyadic shells. Summing the shell mains from (3.3) formally gives

\[
-(\rho_2-\rho_1)\mathfrak S(N)N
\log\frac{1-u_0}{1-u_1},
\tag{3.7}
\]

up to lower-order terms. Thus the natural signed size of a macroscopic exponent band is `mathfrak S(N)N`, not `N/log N`.

### 3.3 Why this agrees with the Chen `P2` scale

Discard the Route006 weights and count triples `n+p q=N` with all three variables prime. In one multiplicative `p`-shell the natural unweighted size is

\[
\asymp
\mathfrak S(N)
\frac{N}{\log P\,\log Q\,\log N}
\asymp
\mathfrak S(N)\frac{N}{(\log N)^3}.
\tag{3.8}
\]

There are `Theta(log N)` such shells in a fixed `p`-exponent interval, producing the familiar

\[
\mathfrak S(N)N/(\log N)^2
\tag{3.9}
\]

Goldbach-with-`P2` scale.

The Route006 semiprime packet then restores two logarithmic weights:

- `Lambda(n)\asymp log N` on a prime reflected complement;
- `log p\asymp u log N` in the negative centered coefficient.

Accordingly the fixed exponent band is promoted from (3.9) to order

\[
\boxed{\mathfrak S(N)N.}
\tag{3.10}
\]

This is the normalization reason that an apparently strong Chen theorem does not automatically fit the parent `N/log N` budget.

---

## 4. Method-by-method hostile audit before Cauchy

## 4.1 Circle method

Replace the prime indicator of `q` by `Lambda(q)/log q`, with prime powers separated in the usual negligible way, and smooth the fixed dyadic/macroscopic windows. Schematically the derivative shell is

\[
\int_0^1
F(\theta)G_P(\theta)e(-N\theta)\,d\theta,
\tag{4.1}
\]

where

\[
F(\theta)=\sum_{n\asymp N}\Lambda(n)e(n\theta)
\]

and

\[
G_P(\theta)
=
\sum_{p\sim P}\log p
\sum_{q\sim Q}\frac{\Lambda(q)}{\log q}e(pq\theta).
\tag{4.2}
\]

On the major arcs, the principal characters reproduce the local product (2.2). The `p`-sum contributes

\[
\sum_{p\sim P}\frac{\log p}{p}\sim\log2,
\]

not an extra `1/log N`. Thus the major arcs themselves give the scale (3.3). A better minor-arc estimate cannot make the isolated shell `o(N/log N)` unless it cancels the major-arc main, which would contradict the expected sign and, in the averaged sense of Section 5, the unconditional lower obstruction.

A naive global Cauchy estimate is much worse. By Parseval,

\[
\|F\|_2^2\asymp N\log N.
\tag{4.3}
\]

Because `P\ll Q`, the factorization `m=pq` is unique inside the dyadic box, and the coefficients of `G_P` have square mass

\[
\|G_P\|_2^2\asymp N
\tag{4.4}
\]

at the normalization of (4.2). Hence Cauchy gives only

\[
O(N\sqrt{\log N}),
\tag{4.5}
\]

far above the parent reserve. The problem is already visible in the diagonal.

## 4.2 Dispersion / large sieve

For fixed `p`, write

\[
A_p(N)=
\sum_{\substack{q\ {m prime}\\\rho_1N<pq\le\rho_2N}}
\Lambda(N-pq)
=M_p(N)+E_p(N),
\tag{4.6}
\]

where `M_p` is the natural local main suggested by (3.1).

Even granting a very strong dispersion theorem

\[
\sum_{p\sim P}(\log p)E_p(N)=o(N/\log N),
\tag{4.7}
\]

does not solve the isolated packet. The explicit main satisfies

\[
\sum_{p\sim P}(\log p)M_p(N)
\asymp
\mathfrak S(N)N/\log N.
\tag{4.8}
\]

Thus dispersion can at most separate the obstacle into `main + small error`. It does not remove the main.

If instead one performs Cauchy in `p` before identifying the main, the diagonal is positive and the already one-signed coefficient is squared. This loses exactly the information needed for cross-sector cancellation.

## 4.3 Prime-pair upper sieve

For fixed `p`, a standard dimension-two Brun/Selberg upper sieve for the pair

\[
q,\quad N-pq
\]

gives the correct nonnegative order of magnitude

\[
\#\{q\asymp Q:q,N-pq\text{ prime}\}
\ll
\mathfrak S_p(N)\frac{Q}{(\log Q)(\log N)}.
\tag{4.9}
\]

After restoring `Lambda(N-pq)`, this becomes

\[
A_p(N)\ll
\mathfrak S_p(N)\frac{Q}{\log Q}.
\tag{4.10}
\]

Multiplying by `log p` and summing `p\sim P`,

\[
\boxed{
|T_P(N)|
\ll_{u,\rho}
\mathfrak S(N)\frac{N}{\log N}
}
\tag{4.11}
\]

up to harmless local factors and lower-order centered terms.

This is the correct shell scale but is still too weak for Route010 uniformly: on primorial-type targets

\[
\mathfrak S(N)\sim e^\gamma\log\log N,
\]

whereas the parent counterexample reserve is only

\[
(e^\gamma-o(1))N/\log N.
\]

Termwise upper sieving over a fixed exponent interval loses another logarithm and gives an `O(mathfrak S(N)N)` envelope.

Therefore the direct positive prime-pair sieve reaches the **wrong normalization**, not merely a weak numerical constant.

## 4.4 Divisor switching

The derivative part can be rewritten exactly as

\[
\sum_n\Lambda(n)
\sum_{\substack{p\sim P\\p\mid N-n\\(N-n)/p\ {m prime}}}
\log p.
\tag{4.12}
\]

If the quotient-prime requirement is dropped, one obtains

\[
\sum_n\Lambda(n)
\sum_{\substack{p\sim P\\p\mid N-n}}
\log p.
\tag{4.13}
\]

Averaged prime progression theory is entirely comfortable with the moduli `p\asymp N^{1/6}` and gives the natural main

\[
N\sum_{p\sim P}\frac{\log p}{p-1}\asymp N.
\tag{4.14}
\]

The quotient-prime condition in (4.12) is precisely what supplies the remaining factor `1/log Q`, bringing the size down to `N/log N`. Keeping that condition returns the original two-linear-form parity problem. Dropping it changes the problem by a full logarithm.

Thus divisor switching exposes the normalization cleanly but supplies no extra cancellation.

## 4.5 Bilinear forms / Vaughan / asymptotic sieve

Expanding the `q`-prime weight by Vaughan or Heath--Brown produces Type-I and Type-II pieces. The principal/Type-I portions reconstruct the same local main (3.3); Type-II information is needed to control the parity-sensitive remainder.

Friedlander--Iwaniec's primary 1998 paper *Asymptotic sieve for primes* makes this distinction explicit. Their classical sieve hypotheses do not detect primes because of parity; they add the bilinear axiom `(B)`, whose Möbius sign changes supply the new parity-breaking input, and then obtain the expected prime asymptotic.

For G138 this observation cuts both ways. An FI-strength bilinear theorem adapted to the sequence could conceivably justify the `q`-prime asymptotic after averaging `p`. But if it succeeds, it returns the nonzero main (3.3); it does **not** prove that the isolated Route006 shell is small. The first missing ingredient for Goldbach closure is therefore a **cross-sector main-term cancellation theorem**, not merely a stronger Type-II error term for this `P2` family.

---

## 5. Unconditional target-average obstruction

This section proves that the isolated negative shell cannot satisfy a uniform `o(N/log N)` estimate. It is independent of Hardy--Littlewood.

### 5.1 A fixed box around `p=N^(1/6)`, `q=N^(5/6)`

For large `N`, define

\[
\mathcal B(N)=
\left\{(p,q):
\begin{array}{l}
p,q\text{ prime},\\
\frac12N^{1/6}<p<2N^{1/6},\\
\frac{3}{16}N<pq<\frac13N
\end{array}
\right\}.
\tag{5.1}
\]

Put

\[
T_{\mathcal B}(N)
=
\sum_{(p,q)\in\mathcal B(N)}
\Lambda(N-pq)C_N(pq).
\tag{5.2}
\]

For every pair in this box, `p<N^(1/3)<q` for large `N`, and `pq\asymp N`. Moreover if `N-pq` is prime, then neither `p` nor `q` can divide `N` unless it equals `N-pq`, which is impossible by the size ranges. Thus the support is primitive, and (1.4) applies.

Since

\[
\log p=\frac16\log N+O(1)
\]

and `mathfrak S(N)<<loglog N`, there exists `c_0>0` such that uniformly on this box

\[
\boxed{C_N(pq)\le-c_0\log N}
\tag{5.3}
\]

for all sufficiently large `N`.

### 5.2 Average over targets

Fix a large `X` and put

\[
P=X^{1/6}.
\]

Choose primes

\[
P<p<2P,
\qquad
\frac{X}{4p}<q<\frac{X}{3p},
\qquad
\frac{3X}{4}<n<X,
\tag{5.4}
\]

and set

\[
N=n+pq.
\tag{5.5}
\]

Then

\[
X<N<\frac{4X}{3},
\]

`N` is even, and every pair `(p,q)` in (5.4) lies inside the fixed `N`-box (5.1). Hence, by positivity of `Lambda` and the negative coefficient (5.3),

\[
\sum_{X<N<4X/3\atop 2|N}T_{\mathcal B}(N)
\le
-c_0\log X
\sum_{P<p<2P}
\#\left\{q:\frac{X}{4p}<q<\frac{X}{3p}\right\}
\sum_{3X/4<n<X}\Lambda(n).
\tag{5.6}
\]

The prime number theorem gives

\[
\sum_{3X/4<n<X}\Lambda(n)\sim X/4,
\tag{5.7}
\]

and uniformly for `p\asymp X^(1/6)`,

\[
\#\left\{q:\frac{X}{4p}<q<\frac{X}{3p}\right\}
\asymp
\frac{X}{p\log X}.
\tag{5.8}
\]

Mertens/PNT on the prime shell gives

\[
\sum_{P<p<2P}\frac1p\asymp\frac1{\log P}\asymp\frac1{\log X}.
\tag{5.9}
\]

Therefore

\[
\boxed{
\sum_{X<N<4X/3\atop2|N}T_{\mathcal B}(N)
\le
-c_1\frac{X^2}{\log X}
}
\tag{5.10}
\]

for some absolute `c_1>0` and all sufficiently large `X`.

There are `O(X)` even targets in the interval. Hence at least one even `N\asymp X` satisfies

\[
\boxed{
T_{\mathcal B}(N)
\le
-c_2\frac{N}{\log N}.
}
\tag{5.11}
\]

This proves that no uniform estimate `T_B(N)=o(N/log N)` can hold.

### 5.3 Small-primorial amplification

Now let

\[
y=\log\log X,
\qquad
W=W_X:=\prod_{\ell\le y}\ell.
\tag{5.12}
\]

Then

\[
W=(\log X)^{1+o(1)},
\qquad
\frac{W}{\varphi(W)}\sim e^\gamma\log y
=e^\gamma\log\log\log X.
\tag{5.13}
\]

Restrict (5.5) to targets

\[
N\equiv0\pmod W.
\]

Since `p,q>y`, the residue

\[
n\equiv-pq\pmod W
\]

is reduced. The classical Siegel--Walfisz theorem, uniformly for the polylogarithmic modulus `W`, gives

\[
\sum_{3X/4<n<X\atop n\equiv-pq\ (W)}\Lambda(n)
=
\frac{X}{4\varphi(W)}
+O_A\!\left(\frac{X}{(\log X)^A}\right).
\tag{5.14}
\]

Choosing `A` large makes the main uniformly dominant for all pairs in (5.4). Repeating (5.6)--(5.10) over targets divisible by `W` yields

\[
\sum_{X<N<4X/3\atop W|N}T_{\mathcal B}(N)
\le
-c_3\frac{X^2}{\varphi(W)\log X}.
\tag{5.15}
\]

There are `O(X/W)` such targets. Therefore some even `N\asymp X`, `W|N`, satisfies

\[
\boxed{
T_{\mathcal B}(N)
\le
-c_4\frac{W}{\varphi(W)}\frac{N}{\log N}
\asymp
-c_4e^\gamma\log\log\log N\frac{N}{\log N}.
}
\tag{5.16}
\]

This proves more than failure of `o(N/logN)`: the isolated box admits no uniform fixed-constant lower bound of the form

\[
T_{\mathcal B}(N)\ge-CN/\log N.
\tag{5.17}
\]

### Qualification

The targets in (5.11) or (5.16) are **not asserted to be Goldbach counterexamples**. Therefore (5.16) is not a contradiction with the global Route010 inequality. It shows that a theorem attempting to control the negative semiprime box in isolation cannot possibly be the missing Goldbach input. The required cancellation is genuinely cross-sector.

---

## 6. Explicit comparison with Chen, Wu, and Runbo Li

### 6.1 The observable is different

Wu and Runbo Li study the nonnegative almost-prime count

\[
D_{1,2}(N)
=|\{n\text{ prime}:N-n=P_2\}|,
\tag{6.1}
\]

where `P2` denotes an integer with at most two prime factors in the cited formulation.

Runbo Li's 2026 Theorem 1.1 states

\[
\boxed{
D_{1,2}(N)
\ge
1.9728\,C(N)\frac{N}{(\log N)^2}
}
\tag{6.2}
\]

with

\[
C(N)=
\prod_{p|N,p>2}\frac{p-1}{p-2}
\prod_{p>2}\left(1-\frac1{(p-1)^2}\right).
\tag{6.3}
\]

Thus, in the workspace normalization,

\[
\boxed{\mathfrak S(N)=2C(N).}
\tag{6.4}
\]

Equation (6.2) is therefore

\[
D_{1,2}(N)
\ge
0.9864\,\mathfrak S(N)\frac{N}{(\log N)^2}.
\tag{6.5}
\]

This is an impressive positive lower bound, but it is not a bound for the signed Route006 coefficient `mathfrak S(N)-log p`.

### 6.2 Why the scale does not close G138

The global `P2` count (6.5) is on `N/log^2N`. In the G138 packet:

1. `Lambda(N-pq)` restores one factor `log N`;
2. the negative derivative `log p` restores another fixed positive fraction of `log N` on a fixed exponent band.

Thus a Chen-sized `P2` family is naturally an **`N`-scale Route006 weighted family**, in agreement with Section 3.

### 6.3 Why the certificate cannot simply be reweighted

Wu's 2008 Lemma 2.2 gives a one-sided inequality of the form

\[
4D_{1,2}(N)
\ge
3\Upsilon_1+\Upsilon_2-\cdots+O(N^{1-\varepsilon}).
\tag{6.6}
\]

In the proof, after equation (2.3), Wu explicitly drops an `S_4` term by non-negativity. The resulting coefficient pattern is therefore not an identity of arithmetic functions.

Runbo Li's 2026 Lemma 3.1 explicitly substitutes the parameters

\[
1/11.49,\qquad 1/6.18
\]

into Wu's lemma, and the later switching/Harman steps likewise make one-sided upper/lower estimates. For example the difficult `S_11` term is bounded above by

\[
1.30656\,C(N)N/(\log N)^2.
\]

Accordingly one cannot multiply (6.6), or Runbo's descendant inequality, by the sign-changing factor

\[
\mathfrak S(N)-\log p.
\]

The source-level sign illegality found in G128 remains present in the direct G138 formulation.

### 6.4 The ordinary lower-sieve endpoint is still closed

At the endpoint `z=N^(1/3)`, even a distribution exponent

\[
\theta=19101/32000=0.59690625\ldots
\]

would give the ordinary linear-sieve parameter

\[
s=3\theta=1.79071875<2,
\]

where the classical lower-sieve function is exactly zero. Thus a straightforward beta-sieve lower bound does not turn the direct `n+pq=N` family into a positive replacement for the missing signed estimate.

---

## 7. What the various methods actually buy

The following table separates genuine analytic gains from the first remaining obstruction.

| Method | What it can plausibly control | First G138 obstruction |
|---|---|---|
| Circle method | minor arcs / error after major-arc extraction | major arc itself is a negative `S(N)N/log N` shell main |
| Dispersion | average of `E_p=A_p-M_p` | `sum_p log p M_p` remains at parent scale |
| Large sieve | second moments after Cauchy | diagonal positive; Cauchy loses the only possible cross-sector sign |
| Prime-pair upper sieve | correct shell upper order | gives `S(N)N/log N`, too large uniformly by local-factor growth |
| Divisor switching | removes explicit `q` at cost of quotient primality | dropping quotient prime changes size from `N/log N` to `N` |
| Vaughan/HB bilinear forms | can attack prime detection/parity remainder | a successful asymptotic still returns the nonzero negative main |
| Chen/Wu/Runbo | nonnegative global `P2` lower bounds | one-sided certificate cannot be reweighted by `S(N)-log p` |

The first barrier is therefore not accurately described as “we lack enough distribution in `p`.” The sharper statement is:

\[
\boxed{
\text{the isolated }p\text{-average has the wrong main term before any error estimate is considered.}
}
\tag{7.1}
\]

---

## 8. Weakest corrected theorem target

A future theorem should **not** aim to prove

\[
T_{\mathcal B}(N)=o(N/\log N),
\]

because Section 5 shows that such a uniform statement is false.

The first logically viable target is a coupled statement. Write a selected collection of Route069 endpoint sectors as

\[
\mathcal C(N)=T_{\rm semi}(N)+T_{\rm positive}(N)+T_{\rm higher\,\Omega}(N),
\tag{8.1}
\]

where `T_semi` contains the negative `p q` main and the other terms include, at minimum, the positive alpha-rough `P2` parent and whatever neighboring Buchstab cells are needed to cancel its explicit local main.

A dispersion/circle-method theorem may then take the form

\[
\mathcal C(N)=M_{\mathcal C}(N)+o(N/\log N),
\tag{8.2}
\]

**provided the main term `M_C` is computed before Cauchy and its cross-sector cancellation is proved.** A sufficient endpoint statement remains the parent-style signed lower bound

\[
\boxed{
\mathcal P_{1/3}(N)
\ge
-(e^\gamma-\delta)\frac{N}{\log N}
}
\tag{8.3}
\]

for some fixed `delta>0`, where `P_{1/3}` is the complete coupled endpoint packet, not the semiprime shell alone.

G138 sharpens the theorem design further: an error theorem for `n+pq=N` is not enough. The theorem must expose and cancel the **semiprime main term itself** against positive Route006 sectors while their signs are still visible.

---

## 9. Classification

- exact minimal semiprime coefficient `C_N(pq)=-log p-J_N(pq)`: **proved from audited Route006 formula**;
- bulk form `C_N(pq)=S(N)-log p+o(1)`: **proved from audited full mean estimate**;
- uniform negative sign on every fixed `p=N^{u+o(1)}`, `u>0`: **proved**;
- fixed-`p` local factor `S_p(N)=S(N)(p-1)/(p-2)`: **proved algebraically**;
- one-shell Hardy--Littlewood main (3.3): **heuristic / conditional on a uniform prime-pair asymptotic**;
- fixed-exponent-band `S(N)N` natural scale: **normalization consequence / heuristic main-term calibration**;
- direct positive prime-pair sieve shell envelope `O(S(N)N/logN)`: **standard literature-dependent upper-sieve scale**;
- target-average existence bound (5.11): **proved from PNT + exact coefficient**;
- small-primorial amplified existence bound (5.16): **proved from Siegel--Walfisz + exact coefficient**;
- uniform shell-only `o(N/logN)` theorem: **refuted by (5.11)**;
- uniform fixed-constant shell lower bound `T_B>=-C N/logN`: **refuted by (5.16)**;
- implication that the targets from Section 5 are Goldbach counterexamples: **not claimed**;
- direct circle/dispersion/bilinear closure of the isolated shell: **not possible without recombining its main with other sectors**;
- direct reuse of Wu/Runbo nonnegative certificate with Route006 sign: **illegal**;
- Goldbach conjecture: **open**.

---

## 10. Primary-source provenance

Primary sources inspected directly from the local workspace:

1. **J. Wu**, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arithmetica 131 (2008), 367--387, arXiv:0709.3764, DOI `10.4064/aa131-4-5`.  
   Local PDF: `outputs/G128/wu_0709.3764.pdf`  
   SHA-256: `6715A00765161E566DF6CF12A8155474E9BCB07A3B2F198395A8334E35A42392`.

2. **Runbo Li**, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), no. 1--2, 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`.  
   Local PDF: `outputs/G128/runbo_li_chen_2026.pdf`  
   SHA-256: `1C0B3B34E42F55F6DDE4612DEF89316BF11C9555EEFEAC1A27827E12D3292E15`.

3. **John Friedlander and Henryk Iwaniec**, *Asymptotic sieve for primes*, Annals of Mathematics 148 (1998), 1041--1065, arXiv:math/9811186.  
   Local PDF: `outputs/G38/fi_asymptotic_sieve.pdf`  
   SHA-256: `D39F5249D9003A8A7CE121C93E785DCFFA2DFB5CCC9E728820A705826D953D1F`.

Classical imported inputs used in Section 5 are the prime number theorem, Mertens' prime estimates, the Siegel--Walfisz theorem for moduli bounded by fixed powers of `log X`, and Mertens' product theorem. These are used only in their standard ranges.

Workspace structural inputs inspected independently for this task:

- `00_RESEARCH_PROTOCOL.md`;
- `PARENT_ROUTE_010_exact_joint_margin_extremizer.md`;
- `PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`;
- `PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`;
- `PARENT_ROUTE_070_preCauchy_additive_product_interface.md`;
- hostile audits `G128`, `G130`, `G131`.

No Lean/lake command was run. No git push was performed. No file outside `outputs/G138/` was modified by G138.
