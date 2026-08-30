# G469 RESULT — Vaughan–Heath-Brown cross-term conservation theorem

Date: 2026-08-30  
Durable child: `goldbach-g469-260830`  
Logical session: `s_8e83646dba5a07d1686c30fb`

## Verdict

**NEGATIVE at the decomposition-only level, with a stronger exact conservation theorem than Route202.**

Keeping the algebraic signs across Vaughan/Heath–Brown pieces does produce genuine cancellations. In particular, the balanced `P^(1/3) x P^(1/3) x P^(1/3)` cell isolated in G451 is **not** an invariant of the full signed Vaughan decomposition: it cancels exactly against the matching low-`Lambda` part hidden inside the neighboring Type-I term.

However, the cancellation does **not** leave a new globally simpler prime coefficient. It obeys an exact conservation law:

- for Vaughan, cancelling the low-prime cross-terms leaves the explicit high-high complement; if that complement is killed by the cutoffs, the recombined packet is exactly the original `Lambda` projector;
- for arbitrary order `K` Heath–Brown, the entire signed family is exactly
  \[
  \boxed{
  \Lambda-\Lambda*R_y^{*K},
  \qquad
  R_y:=\mu_{>y}*1.
  }
  \]
  Standard support choices kill the `K`-fold high-tail remainder and return `Lambda`; shorter cutoffs retain that high-tail remainder.

Thus cross-term signs can **relocate** the balanced obstruction, and can make some grouped packets easier, but cannot make *every* surviving packet high-tail-forced/easier without either leaving a complementary hard packet or reconstructing `Lambda`.

No post-`9/16` analytic interval is proved. **Goldbach remains OPEN.**

---

## 1. Exact Vaughan cross-term chain

For cutoffs `U,V`, write

\[
A=\mu_{\le U}*\log,
\qquad
B=\mu_{\le U}*\Lambda_{\le V}*1,
\]
\[
C=\mu_{>U}*\Lambda_{>V}*1,
\qquad
D=\Lambda_{\le V}.
\]

The literal Vaughan identity is

\[
\Lambda=A-B+C+D.
\tag{1}
\]

Since `log=Lambda*1`, preserving the signs gives

\[
\boxed{
A-B=\mu_{\le U}*\Lambda_{>V}*1.
}
\tag{2}
\]

Adding the high-high term gives

\[
\boxed{
(A-B)+C=\Lambda_{>V},
}
\tag{3}
\]

because `mu*1=epsilon`, and then

\[
\boxed{(A-B)+C+D=\Lambda.}
\tag{4}
\]

These are exact coefficientwise identities for **all** `U,V`. Route202's `UV>2P` hypothesis is required only to make `C` empty on the dyadic block.

### Consequence for a block `n~P`

If `V<P`, then `D` has no support on `(P,2P]`, so

\[
\boxed{A-B+C=\Lambda\qquad(n\asymp P).}
\tag{5}
\]

Therefore:

1. if `C` survives, cancelling low-prime Vaughan pieces merely transfers the unresolved structure to
   \[
   \mu_{>U}*\Lambda_{>V}*1;
   \]
2. if `UV>2P`, then `C=0`, so
   \[
   A-B=\Lambda
   \]
   pointwise on the block.

This is the stronger Vaughan conservation law.

---

## 2. The G451 balanced Type-III cell cancels exactly

G451 uses

\[
U=P^{2/5},
\qquad
V=P^{5/8},
\]

and finds in `B` a balanced cell

\[
d\asymp\ell\asymp k\asymp P^{1/3}.
\]

The signed `-B` coefficient on a tuple `(d,ell,k)` is

\[
-\mu(d)\Lambda(\ell).
\]

But expanding

\[
A=\mu_{\le U}*(\Lambda*1)
\]

produces the **same tuple** with coefficient

\[
+\mu(d)\Lambda(\ell),
\]

because `ell~P^(1/3)<V`. Hence the entire balanced low-`ell` cell cancels termwise in `A-B`, including prime powers carried by the full von Mangoldt weight.

What remains is only

\[
\mu_{\le U}*\Lambda_{>V}*1.
\]

For G451,

\[
UV=P^{41/40}>2P
\]

eventually, so `C` is empty. A surviving term has `n=ell r`, `ell>V`, hence

\[
r<2P/V<U.
\]

Therefore the truncated divisor projector is complete:

\[
\sum_{d|r,d\le U}\mu(d)
=\sum_{d|r}\mu(d)
=1_{r=1},
\]

and the recombined object is exactly `Lambda(n)`.

So the answer to the first G469 question is:

\[
\boxed{
\text{YES, the balanced G451 Type-III cell cancels;
NO, the cancellation does not leave a simpler global object.}
}
\]

It reconstructs the primality projector once the complementary high-high packet is absent.

---

## 3. Arbitrary-order Heath–Brown conservation law

Let

\[
\mu_y(n)=\mu(n)1_{n\le y},
\qquad
M_y:=\mu_y*1,
\]

and let `epsilon` be the convolution identity. Define

\[
\boxed{
R_y:=\epsilon-M_y
=\mu_{>y}*1.
}
\tag{6}
\]

The canonical order-`K`, level-`j` Heath–Brown term is

\[
H_{K,j}
:=\log*1^{*(j-1)}*\mu_y^{*j}.
\tag{7}
\]

It has the exact reassembly

\[
\boxed{
H_{K,j}=\Lambda*M_y^{*j}.
}
\tag{8}
\]

Indeed

\[
(\mu*\log)*(\mu_y*1)^{*j}
=\log*\mu_y^{*j}*1^{*(j-1)}.
\]

Therefore the full signed order-`K` family is

\[
\begin{aligned}
\mathcal H_{K,y}
&=\sum_{j=1}^K(-1)^{j+1}\binom KjH_{K,j}\\
&=\Lambda*\sum_{j=1}^K(-1)^{j+1}\binom KjM_y^{*j}\\
&=\boxed{\Lambda-\Lambda*R_y^{*K}.}
\end{aligned}
\tag{9}
\]

This is an exact all-`n` identity, not merely an asymptotic decomposition.

### Primary-source provenance

This is the convolution-algebra form of Heath–Brown's generalized Vaughan identity; see D. R. Heath-Brown, *Prime Numbers in Short Intervals and a Generalized Vaughan Identity*, Canadian J. Math. **34** (1982), 1365–1377, DOI `10.4153/CJM-1982-095-9`. The project also contains the standard signed binomial formulation in the cached Maynard/MRT source files used for this audit.

---

## 4. Exact high-tail remainder dichotomy

Since `R_y(n)=0` for `n<=y`,

\[
R_y^{*K}(m)\ne0
\Longrightarrow m>y^K.
\]

Also `Lambda(a)!=0` forces `a>=2`, hence

\[
(\Lambda*R_y^{*K})(n)\ne0
\Longrightarrow n>2y^K.
\tag{10}
\]

Thus on `n<=2P`, if

\[
\boxed{y^K\ge P,}
\tag{11}
\]

then

\[
\boxed{\mathcal H_{K,y}(n)=\Lambda(n).}
\tag{12}
\]

If one chooses the short Möbius cutoff lower so that `y^K<P`, the exact remainder is

\[
\boxed{
\Lambda*R_y^{*K}
=\Lambda*\mu_{>y}^{*K}*1^{*K}.
}
\tag{13}
\]

Every nonzero term now contains `K` Möbius divisors greater than `y`.

Hence higher-order Heath–Brown has the same exact no-free-lunch dichotomy as Vaughan:

\[
\boxed{
\begin{array}{c}
\text{kill the high-tail remainder by support}
\Longrightarrow\text{reconstruct }\Lambda,\\[2mm]
\text{keep a nontrivial shorter-factor decomposition}
\Longrightarrow\text{retain a }K\text{-fold high-tail remainder.}
\end{array}}
\tag{14}
\]

---

## 5. Why some local cross-term groupings really can simplify

The conservation theorem does **not** say that every individual dyadic cell survives.

The low projector is

\[
M_y(r)=\sum_{d|r,d\le y}\mu(d).
\tag{15}
\]

If `r<=y`, then the cutoff is complete and

\[
\boxed{M_y(r)=1_{r=1}.}
\tag{16}
\]

So unbalanced cells can disappear or atomize under signed recombination.

Likewise for `K=3`,

\[
3\Lambda M-3\Lambda M^2+\Lambda M^3
=\Lambda-\Lambda R^3,
\]

and the first two orders alone satisfy

\[
\boxed{3\Lambda M-3\Lambda M^2=3\Lambda M R.}
\tag{17}
\]

That group genuinely gains one high-tail factor. But the complementary `Lambda M^3` packet remains with no forced high-tail factor. Adding it completes the identity and returns `Lambda` when the remainder is support-empty.

So **local simplification is real; global obstruction conservation is also real.**

---

## 6. Proper-subcollection uniqueness

Let

\[
c_j=(-1)^{j+1}\binom Kj,
\qquad
Q_S(z)=\sum_{j\in S}c_jz^j
\]

for a subset `S` of complete canonical Heath–Brown orders.

On a block where the support relation

\[
\Lambda*(1-M_y)^K=0
\]

is valid, ask whether a proper subcollection can collapse to a scalar multiple of `Lambda` using only that relation. Formally this requires

\[
Q_S(z)\equiv c\pmod{(1-z)^K}.
\]

Because `deg Q_S<=K`, comparison of coefficients gives

\[
\boxed{
Q_S\equiv c\pmod{(1-z)^K}
\Longrightarrow
(S,c)=(\varnothing,0)
\text{ or }
(S,c)=(\{1,\dots,K\},1).
}
\tag{18}
\]

Thus the only nonzero scalar collapse supplied by the same support mechanism is the **full** Heath–Brown identity.

This is a decomposition-level statement; it does not rule out future analytic estimates for a proper signed combination.

---

## 7. Partition conservation theorem

Partition the canonical Heath–Brown orders into grouped packets with polynomials `Q_a(M)`. Put `M=1-R`. Since

\[
\sum_aQ_a(1-R)=1-R^K,
\]

setting `R=0` gives

\[
\sum_aQ_a(1)=1.
\]

Hence at least one group satisfies

\[
\boxed{Q_a(1)\ne0.}
\tag{19}
\]

So not every group can be divisible by `R_y`. Equivalently, cross-term grouping cannot turn **all** surviving packets into packets carrying at least one forced divisor `>y`.

Therefore every decomposition-level regrouping has one of two outcomes:

1. a proper packet remains with `R`-adic order zero — an all-low/truncated-projector component survives and balanced geometry has only been relocated; or
2. the scalar primality projector is isolated, which by (18) is the full `Lambda` recombination in the canonical identity.

This is the higher-order conservation/no-go theorem requested by G469.

---

## 8. Fixed-target and mode bookkeeping

All identities above are coefficientwise in the physical prime-variable integer. They may be inserted before any Route125/U1 outer summation.

Therefore the cancellation preserves:

- one fixed adversarial even `N`;
- the physical `mu(q)` sign;
- the material frequency `h` and its sign/weight;
- primitive/nonprimitive gcd layers;
- principal and nonzero Poisson modes;
- all prime-power contributions of the full von Mangoldt coefficient;
- exact family multiplicities.

No Cauchy, Hölder, positive moment, target averaging, or modulus averaging is used by G469.

---

## 9. Finite exact verification

`outputs/G469/CHECKER.py` uses formal prime-log symbols and verifies:

- the exact Vaughan chain (2)–(4) for several cutoffs through `n<=360`;
- the generalized identity (9) for `K=2,3,4,5` and several cutoffs;
- high-tail support vanishing;
- the proper-subcollection uniqueness theorem exhaustively for every subset through `K=9`.

Output:

```text
PASS Vaughan chain; HB conservation; support; subset uniqueness through K=9
```

---

## 10. Parent-facing conclusion

G469 strengthens Route202 as follows.

### New exact statement

> **Vaughan–Heath–Brown cross-term conservation theorem.**  Signed recombination can cancel individual balanced Type-I/II/III cells and can force high-tail factors in selected grouped packets. But the full decomposition conserves the primality obstruction: if the complementary high-tail packet is killed by support, complete recombination returns `Lambda`; if one keeps a genuinely factorized representation, then a corresponding high-tail remainder or an `R`-adic-zero packet necessarily survives.

### Consequences for the current U1 obstruction

- Route200/G451's balanced `P^(1/3)^3` cell is **not** an invariant of the full signed Vaughan aggregate.
- This does **not** open a post-`9/16` interval: the cancellation either transfers the burden to the high-high packet or reconstructs `Lambda`.
- The near-critical `UV~P` regime is therefore correctly isolated as an analytic high-high problem, not a further formal-cancellation problem.
- Higher-order Heath–Brown identities cannot evade the same conservation law merely by increasing factor count.

No new Goldbach region is certified.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
