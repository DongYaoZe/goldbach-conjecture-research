# G83 RESULT — G80's PNT averaging obstruction is valid; G81's global little-o verdict is false

Date: 2026-08-29  
Durable child: `goldbach-g83-260829`  
Logical session: `s_43172645acb7760c7b1a7000`

**Status: proved obstruction / conflict resolved.** The Route053 canonical low-complement physical remainder is **not** uniformly `o(N/log^2 N)` over even `N`. In fact its negative part has a positive normalized limsup along infinitely many even targets. This validates the substantive G80 conclusion and refutes the final global-status sentence in G81. It does **not** prove Goldbach, does not produce Goldbach counterexamples, and does not supply a counterexample-specific constant large enough to close Routes010/014.

No Lean/lake command was run. No push was performed. This child wrote only under `outputs/G83/`.

---

## 1. The two children are talking about the same arithmetic function

The first issue is to eliminate a possible object mismatch.

Fix the parent Route006 cutoff

\[
\alpha_L(N)=\frac{\sqrt N}{(\log N)^L}
\]

for the fixed positive `L` used by the parent route. On squarefree physical support, write

\[
m=N-n=kd.
\]

The ordered Route006 physical coefficient is exactly

\[
\mu(k)\mu(m)\log(k/m)=-\mu(d)\log d,
\tag{1}
\]

and the exact triangular support is `d>alpha_L(N)`.

In the canonical residual-prime branch let

\[
m=p_1p_2p_3,\qquad p_1<p_2<p_3,
\]

where `p1,p2` are the canonical two-smallest factors and `p3` is the residual prime. Route053 pairs the two mutual-high terms

\[
(k,d)=(p_3,p_1p_2),\qquad (p_1p_2,p_3),
\]

whose total coefficient is

\[
-\log(p_1p_2)+\log p_3
=\log\frac{p_3}{p_1p_2}.
\tag{2}
\]

The remaining physical terms have complementary moduli `k=1,p1,p2`. Their coefficients are

\[
+\log(p_1p_2p_3),\quad -\log(p_2p_3),\quad -\log(p_1p_3),
\]

so they combine exactly to

\[
\boxed{-\log p_3.}
\tag{3}
\]

Therefore both G80's `L_low(N)` and G81's `R_low(N)` are the same raw physical arithmetic function, which I denote

\[
\boxed{
L_{\rm low}(N)
=-\sum_{(p_1,p_2,p_3)\in\mathcal C_L(N)}
(\log p_3)\,\Lambda(N-p_1p_2p_3).
}
\tag{4}
\]

Here `C_L(N)` is **exactly the canonical Route053/G80 support**, not an invented enlargement: ordered distinct primes, squarefree complement, the Wu/U7 two-smallest-factor semantics for the canonical residual-`P1` branch, primitive/coprime sector, mutual-high conditions `p1p2>alpha_L(N)` and `p3>alpha_L(N)`, and the inherited exact triangular/moving-endpoint restrictions. The PNT construction below is used only as an explicit subset of this support.

There is no singular-series normalization, `1/phi(k)` term, or centered mean in (4). Route053 first disposes of the whole relevant mean globally and then reorganizes the **physical** terms. Every proper-prime term in `-L_low(N)` is nonnegative. This is the same sign and the same two logarithmic weights used in G80 and G81: `log p3` from the transferred derivative and `Lambda(q)=log q` when the reflected value is a prime `q`.

This removes the main possible reconciliation of G80 and G81: they are not proving statements about different normalizations.

---

## 2. Clean theorem

### Theorem G83 — explicit infinite-target obstruction

Fix the Route006 exponent `L>0`. For the exact canonical Route053 low-complement physical remainder (4),

\[
\boxed{
\limsup_{\substack{N\to\infty\\2\mid N}}
\frac{-L_{\rm low}(N)(\log N)^2}{N}
\ge c_*,
}
\tag{5}
\]

where the explicit box below gives

\[
\boxed{
c_*
=\frac{1.6\times10^{-7}}
{0.010113\times1.209226}
=1.3083757884\ldots\times10^{-5}.
}
\tag{6}
\]

In particular, there are infinitely many distinct even `N` for which, for example,

\[
\boxed{
L_{\rm low}(N)\le -10^{-5}\frac{N}{(\log N)^2}.
}
\tag{7}
\]

Consequently the all-even uniform assertion

\[
L_{\rm low}(N)=o(N/\log^2N)
\]

is false.

### Scope of the theorem

Equation (5) is a theorem about the isolated physical remainder (4). It does **not** assert:

- that the selected `N` are Goldbach counterexamples;
- that hypothetical Goldbach counterexamples contain this lower-bound mass;
- that the constant in (6) beats the Route010 dyadic counterexample witness `2e^gamma log 2 = 2.46909...`;
- that other signed physical sectors cannot cancel this mass after a larger legal reorganization.

It rules out exactly one strategy: deleting the isolated canonical low-complement remainder by a uniform all-even `o(N/log^2N)` theorem.

---

## 3. Proof by varying the target

Let `X` tend to infinity. Choose independent primes in the four fixed intervals

\[
\begin{aligned}
I_1&=[0.60X^{1/4},0.61X^{1/4}],\\
I_2&=[0.70X^{1/4},0.71X^{1/4}],\\
I_3&=[0.45X^{1/2},0.46X^{1/2}],\\
I_q&=[1.00X,1.01X].
\end{aligned}
\tag{8}
\]

For each prime quadruple `(p1,p2,p3,q)` in these intervals define

\[
m=p_1p_2p_3,\qquad N=m+q.
\tag{9}
\]

The proof has two parts: verify that each selected triple really belongs to the same support in (4), then average its positive contribution over the resulting targets.

### 3.1 Exact target and support bounds

The complement lies in

\[
0.60\cdot0.70\cdot0.45X
\le m\le
0.61\cdot0.71\cdot0.46X,
\]

hence

\[
\boxed{0.189X\le m\le0.199226X.}
\tag{10}
\]

Since `q in [X,1.01X]`,

\[
\boxed{1.189X\le N\le1.209226X.}
\tag{11}
\]

For sufficiently large `X` all four primes are odd, so `m` and `q` are odd and `N=m+q` is even.

The factor intervals are disjoint and have different powers, so

\[
p_1<p_2<p_3,
\]

and the complement is squarefree. Also `q>X>m`, so `q` cannot divide `m`; therefore

\[
(m,N)=(m,q)=1.
\tag{12}
\]

Thus the selected terms are in the primitive proper-prime sector, with no prime-power or noncoprime contamination.

The mutual-high factors satisfy

\[
0.42\sqrt X\le p_1p_2\le0.4331\sqrt X,
\qquad
0.45\sqrt X\le p_3\le0.46\sqrt X.
\tag{13}
\]

By (11), both are fixed positive multiples of `sqrt(N)`. Since

\[
\frac{\alpha_L(N)}{\sqrt N}=(\log N)^{-L}\to0,
\]

for every fixed `L>0` we eventually have

\[
p_1p_2>\alpha_L(N),\qquad p_3>\alpha_L(N).
\tag{14}
\]

So the reciprocal Route053 pair is genuinely present.

The three low-complement high divisors are

\[
m\asymp X,\qquad p_2p_3\asymp X^{3/4},\qquad p_1p_3\asymp X^{3/4},
\]

all of which exceed `alpha_L(N)~X^{1/2}/log^L X` by a power. Hence the exact triangular moving endpoint includes all three `k=1,p1,p2` terms. No rectangularization is being used.

For the Wu/U7 canonical semantics recalled in G54, the lower exponent is

\[
g=\frac12-\frac3{11.49}=0.238903394\ldots<\frac14.
\]

Since `p1` is a fixed positive multiple of `N^{1/4}`, eventually `p1>N^g`; `p2=O(N^{1/4})` is far below `(N/p1)^{1/2}=N^{3/8+o(1)}`; and the residual prime `p3` is larger than `p2`. Thus the chosen triple is the canonical two-smallest-factor residual-prime branch, not a noncanonical semiprime divisor masquerading as it.

Finally,

\[
1.039\ldots<\frac{p_3}{p_1p_2}<1.096\ldots,
\tag{15}
\]

so the mutual-high coefficient (2) is uniformly `O(1)` on this family, while the low coefficient (3) is `(1/2+o(1))log X` in magnitude. This is a concrete realization of Route053's derivative transport.

Every selected quadruple therefore contributes exactly

\[
(\log p_3)(\log q)
\tag{16}
\]

to `-L_low(N)` for the even target generated by (9).

### 3.2 PNT average with explicit constants

Let `theta(x)=sum_{p<=x} log p`. The prime number theorem in fixed-ratio intervals gives

\[
\#(I_1\cap\mathbb P)
=(0.04+o(1))\frac{X^{1/4}}{\log X},
\tag{17}
\]

because the interval width is `0.01X^{1/4}` while `log(X^{1/4})=(1/4)log X`. Similarly,

\[
\#(I_2\cap\mathbb P)
=(0.04+o(1))\frac{X^{1/4}}{\log X}.
\tag{18}
\]

The weighted PNT gives

\[
\sum_{p_3\in I_3}\log p_3=(0.01+o(1))X^{1/2},
\tag{19}
\]

and

\[
\sum_{q\in I_q}\log q=(0.01+o(1))X.
\tag{20}
\]

Summing (16) over all selected quadruples therefore gives

\[
\begin{aligned}
\sum_{\substack{1.189X\le N\le1.209226X\\2\mid N}}
(-L_{\rm low}(N))
&\ge
\#I_1\,\#I_2
\left(\sum_{p_3\in I_3}\log p_3\right)
\left(\sum_{q\in I_q}\log q\right)\\
&=\boxed{(1.6\times10^{-7}+o(1))\frac{X^2}{\log^2X}.}
\end{aligned}
\tag{21}
\]

Collisions cause no problem. If several selected prime quadruples generate the same `N`, the corresponding distinct canonical triples are all positive summands in `-L_low(N)`; the left side counts them all.

The interval in (11) contains at most

\[
\left(\frac{1.209226-1.189}{2}+o(1)\right)X
=\boxed{(0.010113+o(1))X}
\tag{22}
\]

even integers. By pigeonhole, for each sufficiently large `X` there is an even `N` in that interval with

\[
-L_{\rm low}(N)
\ge
\left(\frac{1.6\times10^{-7}}{0.010113}+o(1)\right)
\frac{X}{\log^2X}
\tag{23}
\]

or

\[
-L_{\rm low}(N)
\ge(1.5821220211\ldots\times10^{-5}+o(1))
\frac{X}{\log^2X}.
\tag{24}
\]

Using `N<=1.209226X` and `log N/log X -> 1` uniformly in the fixed target interval gives

\[
\frac{-L_{\rm low}(N)\log^2N}{N}
\ge
1.3083757884\ldots\times10^{-5}+o(1).
\tag{25}
\]

Choose, for example, `X_j=2^j`. The target intervals `[1.189X_j,1.209226X_j]` are disjoint for successive `j`, so the resulting even targets are distinct. Taking `j->infinity` proves (5), and therefore (7) as well.

No prime-pair lower-bound theorem is used. Only ordinary one-variable PNT asymptotics in four independent fixed-ratio prime intervals are needed.

---

## 4. The precise invalid step in G81

Most of G81's theorem-interface audit is compatible with the theorem above. In particular, it is reasonable that the checked fixed-target tools do not prove a pointwise asymptotic for the simultaneous prime conditions

\[
p_3\in\mathbb P,\qquad N-p_1p_2p_3\in\mathbb P
\]

uniformly for an arbitrary prescribed `N`.

The logical error is the transition from that observation to the sentence that the mathematical statement

\[
L_{\rm low}(N)=o(N/\log^2N)
\quad\text{uniformly over even }N
\]

“is not refuted.”

A uniform all-target little-o is falsified by **one infinite subsequence**. One does not need a lower bound for every fixed target, nor even for a positive density of targets. The PNT construction varies the target by setting

\[
N=p_1p_2p_3+q,
\]

counts many independent prime quadruples, and then pigeonholes one target carrying large mass. That is enough.

So the precise correction is:

> G81 correctly shows that its surveyed off-the-shelf fixed-target theorems do not prove the desired little-o. It incorrectly upgrades “I cannot prove a fixed-target lower bound with these tools” into “the all-even uniform little-o has not been mathematically refuted.” G80's varying-target average is a separate unconditional refutation.

There is no conflict with the parity barrier: the construction never lower-sieves a pair of linear forms at a prescribed `N`. It chooses all four primes first and lets their sum/product determine `N`.

---

## 5. Why the primary-source theorem hunt does not rescue G81's conclusion

I directly rechecked the relevant primary theorem text used by G81.

- Assing--Blomer--Li, *Uniform Titchmarsh divisor problems*, Theorem `thm-a`, gives a divisor-weight shifted-prime asymptotic with an explicit nonzero main term and arbitrary logarithmic saving in the error. Their `PrimeAp` theorem allows a numerator as large as about `x`, but its displayed modulus average is not an arbitrary balanced-semiprime selector and does not impose that the complementary quotient itself be prime.
- Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, explicitly obtains complete residue uniformity only for moduli having conveniently sized factors; its weak theorem uses a factor near `x^(1/10)`, while the stronger error theorem uses a three-factor geometry. A rough product of two quarter-scale primes does not fit those stated interfaces.
- Wu's double-sieve canonical `U7` semantics, as reconstructed from the primary-source definitions in G54, select the two smallest factors and admit the quarter-quarter-half residual-prime box used above.

These checks support the limited part of G81: no surveyed black box trivially proves the fixed-target deletion. They do not touch the elementary PNT average (21), which uses none of those difficult distribution theorems.

---

## 6. Finite computational sanity checks

`outputs/G83/sanity_check.py` is dependency-free and checks:

1. explicit prime quadruples in the four construction intervals at `X=10^8,10^12,10^16`;
2. target parity and `(m,N)=1`;
3. the exact target interval (11);
4. all mutual-high and low-term high-divisor inequalities for `L=1,2,10`;
5. the exact coefficient identities
   `C_low=-log p3`,
   `C_mutual=log(p3/(p1p2))`, and
   `C_full=-log(p1p2)`;
6. the constants in (21)--(25).

For example at `X=10^12` it finds

\[
(p_1,p_2,p_3,q)=(601,701,450001,1000000000039),
\]

with

\[
N=1189585871340,\qquad (m,N)=1,\qquad
p_3/(p_1p_2)=1.068122\ldots,
\]

and all coefficient/support assertions pass. The captured output is `outputs/G83/sanity_check.txt`.

These computations are sanity checks only; the infinite theorem is the PNT argument above.

---

## 7. Reconciliation with Routes010/014 and the parent objective

The constant in (6) is tiny compared with Route010's sharp universal counterexample-block magnitude

\[
2e^\gamma\log2=2.4690906498\ldots .
\]

That comparison does **not** weaken the theorem: any fixed positive `c_*` refutes little-o. But it explains why G83 does not close Goldbach.

Routes010/014 ask what a hypothetical Goldbach counterexample forces on a particular centered signed block, with support-dependent one-sided budget information. G83 proves only that arbitrary even targets can carry a main-scale negative **physical low-complement submass**. The PNT targets are generally expected to have ordinary Goldbach representations and are not counterexamples.

Therefore the remaining viable parent strategies are exactly those already suggested after G80:

- retain cancellation between this low-complement mass and other physical sectors before absolute values;
- exploit structure specific to hypothetical counterexamples;
- or obtain a counterexample-specific one-sided constant for a larger signed organization.

What is now decisively closed is the proposed unconditional isolated-error route

\[
L_{\rm low}(N)=o(N/\log^2N)\quad\text{for every even }N.
\]

---

## 8. Final classification

| Claim | G83 verdict |
|---|---|
| G80 `L_low` and G81 `R_low` are the same physical arithmetic function | **yes, after identical sign/log normalization** |
| low `k=1,p1,p2` coefficient is `-log p3` | **proved exact** |
| selected PNT tuples satisfy the exact moving endpoint | **proved for every fixed `L` eventually** |
| selected tuples are ordered, squarefree and primitive | **proved** |
| selected tuples lie in the canonical two-smallest residual-prime branch | **proved asymptotically from the Wu/U7 exponent inequalities** |
| averaging requires a twin-prime / fixed-target prime-pair lower bound | **no** |
| tuple collisions invalidate pigeonhole | **no; all contributions are nonnegative in `-L_low`** |
| aggregate PNT lower bound | **`(1.6e-7+o(1)) X^2/log^2 X`** |
| even-target count in the construction interval | **`(0.010113+o(1))X`** |
| resulting `X`-normalized pointwise constant | **`1.5821220211...e-5`** |
| resulting `N`-normalized limsup constant | **at least `1.3083757884...e-5`** |
| uniform all-even `L_low=o(N/log^2N)` | **refuted** |
| G80 substantive obstruction theorem | **verified independently** |
| G81 fixed-target/off-the-shelf theorem-interface audit | **largely compatible / retained** |
| G81 statement that mathematical little-o remains unrefuted | **refuted; logical overreach** |
| counterexample-restricted little-o or sharp signed constant | **open** |
| Goldbach conjecture | **open** |

## Bottom line

**The G80/G81 conflict resolves in favor of G80 on the actual disputed mathematical statement.** After forcing both children onto the same raw Route053 physical function, the four-prime PNT construction survives every support and normalization check. It gives an explicit positive normalized limsup and therefore rigorously falsifies a uniform all-even `o(N/log^2N)` estimate for the isolated canonical low-complement remainder.

G81 remains useful as a warning that current fixed-target AP/Titchmarsh/dispersion black boxes do not close the canonical endpoint. Its mistake is only the final logical status: failure to prove a fixed-target lower bound is not evidence that a uniform little-o has survived an independent varying-target average.
