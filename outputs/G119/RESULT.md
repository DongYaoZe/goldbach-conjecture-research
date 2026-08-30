# G119 RESULT — full centered mean kernel and admissible-alpha invariance survive, with one primitive-sector qualification

Date: 2026-08-29  
Durable child: `goldbach-g119-260829`  
Logical session: `s_2904bc64b7bd976733143101`  
Session run: `r_a4074c3fa26c4ce5b06bf8fb`

## Verdict

**SURVIVES.** Starting independently from the exact Route006 triangular discrepancy, the complete switched mean kernel is

\[
J_N(m)=\sum_{\substack{k\le x_m\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m},
\qquad
x_m=\left\lceil\frac m\alpha\right\rceil-1.
\]

It contains **every** `k<=x_m` coprime to `N`; it is not restricted to `k|m`. For

\[
\alpha=\exp((\log\log(3N))^3),
\]

the G106-verified strengthened Goldston--Yildirim/Huang--Li coefficient estimates give, uniformly for

\[
m\ge2\alpha^2,
\]

\[
\boxed{J_N(m)=-\mathfrak S(N)+O_A((\log N)^{-A})}
\]

for every fixed `A>0`. The entire range `m<2alpha^2` contributes only `N^{o(1)}` times polylogarithms and is therefore `O_A(N/log^A N)` globally.

On squarefree support, after restoring the globally negligible nonprimitive physical packet (or pointwise whenever `(m,N)=1`), the complete centered coefficient is

\[
\boxed{
W_{\rm high,\alpha}(m)-\mu(m)J_N(m)
=W_{\rm high,\alpha}(m)+\mathfrak S(N)\mu(m)
+O_A((\log N)^{-A}).
}
\]

Thus an `alpha`-rough squarefree composite has centered coefficient

\[
\mathfrak S(N)\mu(m)+O_A((\log N)^{-A}),
\]

not zero. If

\[
m=pr,\qquad p\le\alpha<P^-(r),
\]

is squarefree composite, then

\[
W_{\rm high,\alpha}(m)=-\log p,
\qquad \mu(m)=-\mu(r),
\]

so the complete centered coefficient is

\[
\boxed{-\log p-\mathfrak S(N)\mu(r)+O_A((\log N)^{-A}).}
\]

There is **no unsuppressed `log r`**. Route063's `log r` is a real intermediate term in a divisor-supported centered subpacket, but it is canceled once the off-divisor terms of the original whole Route006 mean are restored.

Finally, if two cutoffs `alpha_1,alpha_2` have the stated arbitrary-logarithmic `S_1` and triangular-mean asymptotics, then

\[
\boxed{
\mathcal E_\triangle(N;\alpha_1)-
\mathcal E_\triangle(N;\alpha_2)
=O_A(N/\log^A N).
}
\]

The only precision correction to Route064 is that its unrestricted `W_high,alpha(m)` is not literally the pointwise physical coefficient of the already-primitive Route006 `E_triangle` for every `(m,N)>1`: the latter retains `(k,N)=1`. The difference is a cutoff-uniform nonprimitive physical packet of size `N^{o(1)} polylog(N)`, hence arbitrary-logarithmically negligible globally.

Goldbach remains open.

## 1. Exact switch from Route006

Route006 has

\[
Y_k=N-\alpha k,
\qquad K=\frac{N-1}{\alpha},
\]

and, after separating `(k,N)>1`,

\[
\mathcal E_\triangle(N;\alpha)
=\sum_{\substack{k<K\\(k,N)=1}}\mu(k)D_k(N),
\]

with

\[
D_k(N)=
\sum_{\substack{n<Y_k\\n\equiv N\pmod k}}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}
-
\frac1{\varphi(k)}
\sum_{n<Y_k}\Lambda(n)\mu(N-n)\log\frac{k}{N-n}.
\]

Put `m=N-n`. Then

\[
n<N-\alpha k
\iff m>\alpha k
\iff k<m/\alpha.
\]

For integer `k`, this is exactly

\[
\boxed{k\le x_m:=\left\lceil m/\alpha\right\rceil-1.}
\]

If `m/alpha` is integral, `x_m=m/alpha-1`; otherwise `x_m=floor(m/alpha)`. There is no hidden equality endpoint.

The physical congruence is

\[
n\equiv N\pmod k\iff k\mid m.
\]

Hence for squarefree `m` the exact switched **primitive** coefficient is

\[
C^{\rm prim}_{\alpha,N}(m)=
\mu(m)\sum_{\substack{k\mid m\\k\le x_m\\(k,N)=1}}
\mu(k)\log\frac{k}{m}
-\mu(m)J_N(m),
\]

where the complete mean is

\[
\boxed{
J_N(m)=\sum_{\substack{k\le x_m\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m}.
}
\]

The physical term is divisor-supported; the mean is not. Replacing this mean by a factor-restricted version changes the object.

## 2. Exact mean-kernel identity and sign

Define

\[
A_N(R)=\sum_{\substack{k\le R\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)},
\]

\[
L_N(R)=\sum_{\substack{k\le R\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac Rk.
\]

For `x=x_m>=1`,

\[
\log\frac{k}{m}=-\log\frac{x}{k}+\log\frac{x}{m}.
\]

Therefore identically

\[
\boxed{
J_N(m)=-L_N(x_m)+\log\frac{x_m}{m}\,A_N(x_m).
}
\]

The `A_N` term has a **plus** sign in this form; equivalently it is `-log(m/x_m)A_N(x_m)`. This sign and the strict endpoint were independently finite-checked.

## 3. Uniform use of G106

Write

\[
\ell=\log\log(3N),\qquad \alpha=e^{\ell^3}.
\]

G106 proves the strengthened coefficient estimates

\[
L_N(R)=\mathfrak S(N)+
O\!\left((\log R)^C\ell^C e^{-c\sqrt{\log R}}\right),
\]

\[
A_N(R)=
O\!\left((\log R)^C\ell^C e^{-c\sqrt{\log R}}\right)
\]

under the verified zero-free-region slack. For every `R>=alpha`,

\[
\frac{\sqrt{\log R}}{\ell}
\ge\ell^{1/2}\to\infty.
\]

Moreover `y^C e^{-c\sqrt y}` decreases for sufficiently large `y`, so the error is uniformly

\[
O_B((\log N)^{-B})
\]

for every fixed `B`, throughout all moving cutoffs `R>=alpha`.

## 4. Floors and the `log(x_m/m)` factor

If

\[
m\ge2\alpha^2,
\]

put `t=m/alpha`. Then `t>=2alpha` and

\[
t-1\le x_m<t.
\]

Hence, for large `N`,

\[
x_m\ge2\alpha-1\ge\alpha.
\]

Also

\[
\frac m{x_m}
=\alpha\frac t{x_m}
\le\alpha\frac t{t-1}
\le2\alpha,
\]

while `x_m<t` gives `m/x_m>alpha`. Thus

\[
\left|\log\frac{x_m}{m}\right|
=\log\frac m{x_m}
\le\log(2\alpha)
=\ell^3+O(1).
\]

Taking the G106 coefficient error with a few extra logarithmic powers therefore gives uniformly

\[
\boxed{J_N(m)=-\mathfrak S(N)+O_A((\log N)^{-A})}
\]

for `2alpha^2<=m<N`.

## 5. Small `m` and singular-series growth

For `alpha<m<2alpha^2`, one has `x_m<2alpha`. The standard elementary bound

\[
\sum_{k\le x}\frac1{\varphi(k)}\ll\log(2x)
\]

and `|log(k/m)|<=log m` give

\[
|J_N(m)|\ll(\log\alpha)^2\ll\ell^6.
\]

Hence the whole small range contributes at most

\[
\ll \alpha^2(\log N)\ell^6=N^{o(1)}.
\]

When extending the main term to the full

\[
C_\mu(N)=\sum_{n<N}\Lambda(n)\mu(N-n),
\]

the omitted singular-series multiple is bounded using the safe standard growth

\[
\mathfrak S(N)\ll\log N,
\]

so it is at most

\[
\alpha^2(\log N)^2=N^{o(1)}.
\]

Thus both losses are `O_A(N/log^A N)` for every fixed `A`, and

\[
\boxed{
M_\triangle(N;\alpha)
=-\mathfrak S(N)C_\mu(N)+O_A(N/\log^A N).
}
\]

## 6. `W_high` and the primitive-sector qualification

For squarefree `m`, define

\[
W_{\rm high,\alpha}(m)
=-\sum_{\substack{d\mid m\\d>\alpha}}\mu(d)\log d.
\]

Putting `d=m/k` and using squarefreeness,

\[
\mu(m/k)=\mu(m)\mu(k),
\]

gives exactly

\[
W_{\rm high,\alpha}(m)
=\mu(m)\sum_{\substack{k\mid m\\k<m/\alpha}}
\mu(k)\log\frac{k}{m}.
\]

But Route006's displayed `E_triangle` has already removed `(k,N)>1`, so its literal pointwise physical coefficient is

\[
W^{\rm prim}_{\rm high,\alpha,N}(m)
=\mu(m)\sum_{\substack{k\mid m\\k\le x_m\\(k,N)=1}}
\mu(k)\log\frac{k}{m}.
\]

These are pointwise equal if `(m,N)=1`, but need not be equal for one individual `(m,N)>1`.

### Uniform nonprimitive bound

Let `P_np(alpha)` be the removed physical `(k,N)>1` packet. If one term is nonzero, then

\[
k\mid m=N-n,\qquad (k,N)>1,\qquad \Lambda(n)\ne0.
\]

Choose `p|(k,N)`. Then `p|N` and `p|m`, hence `p|n`. Since `\Lambda(n)\ne0`, necessarily `n=p^a`. For each such `n`, eligible `k` are divisors of `m=N-p^a`, at most `tau(m)` of them, and each weighted term is `O((log N)^2)`. The number of prime powers `p^a<N` with `p|N` is `O((log N)^2)`. Consequently, uniformly in `alpha`,

\[
|P_{np}(\alpha)|
\ll \left(\max_{u<N}\tau(u)\right)(\log N)^4
=N^{o(1)}.
\]

Therefore

\[
\boxed{P_{np}(\alpha)=O_A(N/\log^A N)}
\]

for every fixed `A`, uniformly in the cutoff.

After this packet is restored globally, or pointwise for `(m,N)=1`, the complete squarefree centered coefficient is

\[
\boxed{
W_{\rm high,\alpha}(m)-\mu(m)J_N(m)
=W_{\rm high,\alpha}(m)+\mathfrak S(N)\mu(m)
+O_A((\log N)^{-A}).
}
\]

Proper prime powers are not covered by this pointwise squarefree formula; they belong to the already-audited `mu^2`/prime-power bookkeeping.

## 7. Stress tests

### 7.1 `alpha`-rough squarefree composite

If `P^-(m)>alpha`, the only low divisor is `1`, whose logarithm is zero. Thus `W_low=0`. For a squarefree composite,

\[
W_{\rm low}+W_{\rm high}=\Lambda(m)=0,
\]

hence

\[
W_{\rm high}=0.
\]

The complete centered coefficient is therefore

\[
\boxed{\mathfrak S(N)\mu(m)+O_A((\log N)^{-A}),}
\]

not zero. Physical rough-composite annihilation is not centered annihilation.

### 7.2 `m=pr` with one small prime

Let

\[
m=pr,\qquad p\le\alpha<P^-(r),
\]

with `m` squarefree composite. The only low divisors are `1,p`, so

\[
W_{\rm low}(m)=\log p,
\qquad
W_{\rm high}(m)=-\log p.
\]

Because `mu(m)=-mu(r)`, the complete centered coefficient is

\[
\boxed{-\log p-\mathfrak S(N)\mu(r)+O_A((\log N)^{-A}).}
\]

No `log r` survives. The `log r` in Route063 results from retaining only the divisor-supported part of the mean; the complete kernel includes all off-divisor `k<=x_m` and cancels that derivative-sized term.

## 8. Alpha-invariance

Use the exact squarefree weighted Goldbach sum

\[
R_{sq}(N)=\sum_{n<N}\Lambda(n)\mu^2(N-n)\Lambda(N-n),
\]

which is independent of `alpha`. Exactly,

\[
R_{sq}(N)=S_1(\alpha)+S_2(\alpha).
\]

Split the high physical sum into primitive and nonprimitive pieces. By definition of the Route006 primitive centering,

\[
\boxed{
R_{sq}(N)=S_1(\alpha)+M_\triangle(\alpha)
+\mathcal E_\triangle(\alpha)+P_{np}(\alpha).
}
\]

Let `alpha_1,alpha_2` satisfy, for every fixed requested `A`,

\[
S_1(\alpha_i)=\mathfrak S(N)N+O_A(N/\log^A N),
\]

\[
M_\triangle(\alpha_i)
=-\mathfrak S(N)C_\mu(N)+O_A(N/\log^A N).
\]

Subtracting the two exact decompositions gives

\[
\begin{aligned}
\mathcal E_\triangle(\alpha_1)-\mathcal E_\triangle(\alpha_2)
={}&-[S_1(\alpha_1)-S_1(\alpha_2)]\\
&-[M_\triangle(\alpha_1)-M_\triangle(\alpha_2)]\\
&-[P_{np}(\alpha_1)-P_{np}(\alpha_2)].
\end{aligned}
\]

The two asymptotics and the uniform nonprimitive estimate therefore imply

\[
\boxed{
\mathcal E_\triangle(N;\alpha_1)-
\mathcal E_\triangle(N;\alpha_2)
=O_A(N/\log^A N).
}
\]

If one works with the original weighted Goldbach convolution rather than `R_sq`, the proper-prime-power correction is cutoff-independent and cancels as well.

This proves the requested admissible-alpha invariance without introducing any factor-restricted mean.

## 9. Independent finite corroboration

Two dependency-free Local Shell checks were run as corroboration only.

The first verified the direct primitive Route006 discrepancy against the switched formula, the exact ceiling endpoint, the sign in `J=-L+log(x/m)A`, and the rough/unique-small-prime physical coefficients. Output:

`PASS primitive direct-vs-switched E for 12 cases`  
`PASS J=-L+log(x/m)A endpoint/sign identity`  
`PASS rough W_high=0 and unique-small-prime W_high=-log p`

The second verified the exact finite identity

\[
R_{sq}=S_1+M_\triangle+\mathcal E_\triangle+P_{np}
\]

and its cutoff-difference consequence. Output:

`PASS exact squarefree decomposition Rsq=S1+M+E+NP and cutoff-difference identity`

## 10. Classification

| Claim | G119 verdict |
|---|---|
| `x_m=ceil(m/alpha)-1` strict endpoint | **proved exact** |
| full mean contains every `k<=x_m,(k,N)=1` | **proved exact** |
| `J_N=-L_N+log(x_m/m)A_N` sign | **proved exact** |
| G106 applies uniformly for all moving `x_m>=alpha` | **proved** |
| `J_N=-S(N)+O_A(log^-A N)` for `m>=2alpha^2` | **proved from G106** |
| small `m<2alpha^2` negligible including `S(N)` growth | **proved bound** |
| unrestricted `W_high` equals primitive physical coefficient pointwise for every `m` | **false without gcd qualification** |
| difference from unrestricted `W_high` globally negligible | **proved, uniformly in alpha** |
| alpha-rough centered sector vanishes | **refuted** |
| alpha-rough centered coefficient is `S(N)mu(m)+small` | **proved** |
| unique-small-prime complete coefficient has an unsuppressed `log r` | **refuted** |
| unique-small-prime coefficient is `-log p-S(N)mu(r)+small` | **proved** |
| Route063 divisor-supported `log r` is the full mean | **refuted** |
| admissible-cutoff alpha-invariance | **proved including nonprimitive bookkeeping** |
| factor-restricted mean is legitimate here | **refuted; it changes the object** |
| Goldbach conjecture | **open** |

## Bottom line

Route064's central centered-kernel conclusion survives independent hostile derivation. At `alpha=exp((loglog N)^3)`, the G106 coefficient estimates are uniform over every moving `x_m>=alpha`; the full mean is `-S(N)` to arbitrary logarithmic accuracy for `m>=2alpha^2`, and the remaining small range is negligible. The apparent Route063 `log r` survivor disappears once the complete off-divisor mean is restored.

Changing between admissible cutoffs does not reduce the global centered parity obstruction: the exact squarefree decomposition forces `E_triangle(alpha)` to be invariant up to arbitrary logarithmic order. The parent should retain one qualification: Route006's primitive `(k,N)=1` restriction prevents unrestricted `W_high` from being a literal pointwise identity on every noncoprime complement, although the difference is globally arbitrary-logarithmically negligible.
