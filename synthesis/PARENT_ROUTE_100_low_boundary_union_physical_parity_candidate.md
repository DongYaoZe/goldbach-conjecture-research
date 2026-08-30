# Parent Route 100 — low-boundary union extracts the unique major; strict high-high becomes a raw one-sided parity problem

Date: 2026-08-30
Status: **HOSTILE-CERTIFIED proved lemma.** Independent audits G217, G218, and G219 certify the low-boundary union and raw strict-high-high identity, with the proof-level repairs recorded below. The decisive input beyond Routes085/086/091 is maximal Möbius Bombieri-Vinogradov. No Goldbach closure is claimed.

Let
\[
L=\log N,\qquad \ell=\log\log(3N),\qquad
R=\alpha_0:=\exp(\ell^3),
\]
and write \(\mathfrak S=\mathfrak S(N)\). Recall Route086's exact physical identity
\[
T_N:=r_\Lambda(N)+\mathfrak S C_\mu(N)
=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d),
\tag{100.1}
\]
where
\[
G_N(1)=\mathfrak S,\qquad G_N(d)=\log d\quad(d>1).
\]
Route085 gives
\[
T_N=\mathfrak S N+\mathcal R_{\rm cent,\mathfrak m}(N)+O_A(NL^{-A}).
\tag{100.2}
\]

The new point is that the unique \(\mathfrak S N\) main can be extracted by the **raw physical low-boundary union**
\[
\mathcal U_R(N)
:=\sum_{\substack{ab+cd=N\\ a\le R\ \text{or}\ c\le R}}
\mu(a)\mu(c)\log b\,G_N(d),
\tag{100.3}
\]
without introducing an arithmetic-sector centered main.

The claim is
\[
\boxed{\mathcal U_R(N)=\mathfrak S(N)N+O_A(NL^{-A})}
\tag{100.4}
\]
for every fixed \(A>0\). Consequently the exact strict-high-high physical remainder
\[
\boxed{
\mathcal H_R(N)
:=\sum_{\substack{ab+cd=N\\a>R,\ c>R}}
\mu(a)\mu(c)\log b\,G_N(d)
}
\tag{100.5}
\]
satisfies
\[
\boxed{
\mathcal H_R(N)=\mathcal R_{\rm cent,\mathfrak m}(N)+O_A(NL^{-A}).
}
\tag{100.6}
\]
This is the key one-sided coordinate change.

---

## 1. Low-a packet

Define
\[
\mathcal L_a(R)
:=\sum_{\substack{ab+cd=N\\a\le R}}
\mu(a)\mu(c)\log b\,G_N(d).
\]
Using \(\mu*G_N=\Lambda+\mathfrak S\mu\), group the \(c,d\) convolution first:
\[
\mathcal L_a(R)
= P_R+\mathfrak S M_R,
\tag{100.7}
\]
where
\[
P_R:=\sum_{a\le R}\mu(a)
\sum_{b<N/a}\log b\,\Lambda(N-ab),
\tag{100.8}
\]
and
\[
M_R:=\sum_{a\le R}\mu(a)
\sum_{b<N/a}\log b\,\mu(N-ab).
\tag{100.9}
\]

### 1.1 Prime progression part

For \((a,N)=1\), put
\[
\Psi_a(y)=\sum_{\substack{n\le y\\n\equiv N\pmod a}}\Lambda(n),
\qquad
E_a^*=\max_{y\le N}\left|\Psi_a(y)-\frac y{\phi(a)}\right|.
\]
Partial summation with
\[
w_a(t)=\log\frac{N-t}{a},\qquad t\le N-a,
\]
gives
\[
\sum_{b<N/a}\log b\,\Lambda(N-ab)
=\frac{I_a}{\phi(a)}+O(E_a^*L+L^2),
\tag{100.10}
\]
where one may take
\[
I_a=\int_0^{N-a}\log\frac{N-t}{a}\,dt
=N\log\frac Na-N+a.
\tag{100.11}
\]
Changing the lower integration endpoint from \(0\) to the first integer changes only \(O(L)\).

Because
\[
R=\exp(\ell^3)\ll N^{1/2}L^{-B}
\]
for every fixed \(B\), classical maximal Bombieri–Vinogradov gives, after asking for spare logarithms,
\[
\sum_{\substack{a\le R\\(a,N)=1}}E_a^*L=O_A(NL^{-A}).
\tag{100.12}
\]

G106/G116 prove uniformly at this \(R\)
\[
S_0(R):=
\sum_{\substack{a\le R\\(a,N)=1}}
\frac{\mu(a)}{\phi(a)}=O_A(L^{-A}),
\tag{100.13}
\]
\[
S_1(R):=
\sum_{\substack{a\le R\\(a,N)=1}}
\frac{\mu(a)}{\phi(a)}\log\frac Ra
=\mathfrak S(N)+O_A(L^{-A}).
\tag{100.14}
\]
Hence
\[
\begin{aligned}
\sum_{\substack{a\le R\\(a,N)=1}}
\frac{\mu(a)}{\phi(a)}I_a
&=N\left\{S_1(R)+\left(\log\frac NR-1\right)S_0(R)\right\}
 +\sum_{a\le R}\mu(a)\frac a{\phi(a)}\\
&=\mathfrak S(N)N+O_A(NL^{-A}),
\end{aligned}
\tag{100.15}
\]
since the final finite sum is \(R L^{O(1)}=N^{o(1)}\).

For \((a,N)>1\), the progression \(n\equiv N\pmod a\) can contain a von-Mangoldt-supported integer only as a prime power of a prime dividing \((a,N)\). On squarefree \(a\) there is no term if the gcd contains two distinct primes; otherwise the total is \(O(L^3)\) per \(a\). Thus the whole nonprimitive part is
\[
O(RL^3)=O_A(NL^{-A}).
\tag{100.16}
\]
Combining,
\[
\boxed{P_R=\mathfrak S(N)N+O_A(NL^{-A}).}
\tag{100.17}
\]

### 1.2 Centered Möbius progression part: the Davenport trap and its repair

A pointwise Davenport bound for each modulus is **not enough** here: \(R=\exp(\ell^3)\) exceeds every fixed power of \(L\), so summing \(R\) individual \(O_B(NL^{-B})\) estimates would be illegal.

The correct input is the classical Bombieri–Vinogradov theorem for the Möbius function. Murty--Vatwani, *A remark on a conjecture of Chowla*, Proposition 3 (citing Siebert--Wolke), states that for every fixed \(A>0\) there is \(B=B(A)\) such that
\[
\boxed{
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{r\ (q)}\max_{y\le x}
\left|\sum_{\substack{n\le y\\n\equiv r\ (q)}}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
}
\tag{100.18}
\]
This is also the standard Möbius analogue recorded in Iwaniec--Kowalski, Chapter 17, equation (17.10).

For fixed \(a\), write
\[
B_a(y)=\sum_{\substack{m\le y\\m\equiv N\pmod a}}\mu(m).
\]
Abel summation gives
\[
\left|
\sum_{b<N/a}\log b\,\mu(N-ab)
\right|
\le
\log\frac Na\,\max_{y\le N}|B_a(y)|.
\tag{100.19}
\]
Summing (100.19) over \(a\le R\), using (100.18) with spare logarithms, yields
\[
M_R=O_A(NL^{-A}).
\tag{100.20}
\]
Since \(\mathfrak S(N)\ll\log\log(3N)\), one more spare log absorbs the singular-series factor. Therefore
\[
\boxed{\mathcal L_a(R)=\mathfrak S(N)N+O_A(NL^{-A}).}
\tag{100.21}
\]

---

## 2. Low-c packet

Define
\[
\mathcal L_c(R)
:=\sum_{\substack{ab+cd=N\\c\le R}}
\mu(a)\mu(c)\log b\,G_N(d).
\]
Now recombine the \(a,b\) side to \(\Lambda(N-cd)\):
\[
\mathcal L_c(R)
=\sum_{c\le R}\mu(c)
\sum_{d<N/c}G_N(d)\Lambda(N-cd).
\tag{100.22}
\]
The \(d>1\) part is exactly the same low-modulus prime-progression calculation as Section 1.1, with \(c\) replacing \(a\), and gives
\[
\mathfrak S(N)N+O_A(NL^{-A}).
\]
The exceptional \(d=1\) atom is
\[
\mathfrak S(N)\sum_{c\le R}\mu(c)\Lambda(N-c),
\]
whose absolute value is \(\ll \mathfrak S R L=O_A(NL^{-A})\). Hence
\[
\boxed{\mathcal L_c(R)=\mathfrak S(N)N+O_A(NL^{-A}).}
\tag{100.23}
\]

---

## 3. Low-low overlap

Let
\[
\mathcal L_{ac}(R)
:=\sum_{\substack{ab+cd=N\\a,c\le R}}
\mu(a)\mu(c)\log b\,G_N(d).
\tag{100.24}
\]
The centered \(d=1\) contribution has at most \(R^2\) pairs \((a,c)\), so absolutely
\[
\ll \mathfrak S R^2L=O_A(NL^{-A}).
\tag{100.25}
\]
It remains to treat \(d>1\), where \(G_N(d)=\log d\).

### 3.1 Exact lattice density and discretization error

Fix \(a,c\le R\), let \(g=(a,c)\). There are no solutions unless \(g\mid N\). If \(g\mid N\), the \(d\)-variable lies in one residue class modulo \(a/g\). The weight
\[
f_{a,c}(d)=\log\frac{N-cd}{a}\log d
\]
on its positive interval is nonnegative, vanishes at the two logarithmic endpoints, and is unimodal: the numerator of its derivative is
\[
(N-cd)\log\frac{N-cd}{a}-cd\log d,
\]
whose derivative is
\[
-c\left(\log\frac{N-cd}{a}+\log d+2\right)<0.
\]
Thus the discrepancy between one residue-class sum and its density integral is \(O(L^2)\) for each pair. Summing all \(a,c\le R\) costs
\[
O(R^2L^2)=O_A(NL^{-A}).
\tag{100.26}
\]
The density is \(g/a\); after \(y=cd\),
\[
\frac ga\,dd=\frac g{ac}\,dy=\frac{dy}{[a,c]}.
\tag{100.27}
\]
Therefore the continuous main is
\[
\int_0^N J_R(N-y,y)\,dy+O_A(NL^{-A}),
\tag{100.28}
\]
where on the central interval \(R\le y\le N-R\)
\[
J_R(X,Y)
:=\sum_{\substack{a,c\le R\\(a,c)\mid N}}
\frac{\mu(a)\mu(c)}{[a,c]}
\log\frac Xa\log\frac Yc.
\tag{100.29}
\]

### 3.2 Mixed two-variable coefficient kernels

Write
\[
A_X=\log(X/R),\qquad A_Y=\log(Y/R).
\]
Then
\[
J_R(X,Y)
=K_{11}(R)+A_XK_{01}(R)+A_YK_{10}(R)+A_XA_YK_{00}(R),
\tag{100.30}
\]
where
\[
K_{11}(R)=
\sum_{a,c\le R}\frac{\mu(a)\mu(c)1_{(a,c)\mid N}}{[a,c]}
\log\frac Ra\log\frac Rc,
\]
while \(K_{10},K_{01}\) have one logarithm and \(K_{00}\) none.

G170/G171 already prove
\[
K_{11}(R)=\mathfrak S(N)+O_A(L^{-A})
\tag{100.31}
\]
from the double Dirichlet series
\[
F_N(s,t)=\zeta(1+s)^{-1}\zeta(1+t)^{-1}H_N(s,t).
\tag{100.32}
\]
The same sequential zero-free contour gives
\[
\boxed{K_{10}(R),K_{01}(R),K_{00}(R)=O_A(L^{-A}).}
\tag{100.33}
\]
Indeed their Perron kernels are respectively \(1/(s^2t),1/(st^2),1/(st)\). The reciprocal-zeta zeros cancel the missing Perron poles: in the one-log case, after the first simple residue the remaining variable still carries \(\zeta(1+t)^{-1}/t\), analytic at \(t=0\); in the zero-log case there is no pole in either variable. Endpoint half-weight choices cost \(O(NR^{-1}L^{O(1)})=O_A(NL^{-A})\).

Because \(|A_X|,|A_Y|\le L\), spare powers in (100.33) imply uniformly on the central interval
\[
J_R(N-y,y)=\mathfrak S(N)+O_A(L^{-A}).
\tag{100.34}
\]
The two additive endpoint collars have total length \(O(R)\). G170/G171's absolute lcm-kernel estimate gives \(|J_R|\ll L^5\), so the collars cost \(O(RL^5)=O_A(NL^{-A})\). Consequently
\[
\boxed{\mathcal L_{ac}(R)=\mathfrak S(N)N+O_A(NL^{-A}).}
\tag{100.35}
\]

---

## 4. Inclusion-exclusion: the raw strict-high-high remainder

By exact set inclusion-exclusion,
\[
\mathcal U_R
=\mathcal L_a(R)+\mathcal L_c(R)-\mathcal L_{ac}(R).
\tag{100.36}
\]
Using (100.21), (100.23), (100.35),
\[
\boxed{\mathcal U_R=\mathfrak S(N)N+O_A(NL^{-A}).}
\tag{100.37}
\]
Subtracting from (100.1)--(100.2) proves (100.6):
\[
\boxed{
\mathcal H_R(N)
=\sum_{\substack{ab+cd=N\\a>R,c>R}}
\mu(a)\mu(c)\log b\,G_N(d)
=\mathcal R_{\rm cent,\mathfrak m}(N)+O_A(NL^{-A}).
}
\tag{100.38}
\]
No arithmetic-sector principal term has been subtracted inside \(\mathcal H_R\). It is a raw physical sum.

---

## 5. One-sided parity reduction

For every physical tuple,
\[
\log b\ge0,\qquad G_N(d)>0
\]
except \(b=1\), where the term is zero. Hence on nonzero Möbius support the sign of a strict-high-high term is exactly
\[
\operatorname{sgn}=\mu(a)\mu(c)=(-1)^{\Omega(a)+\Omega(c)}.
\tag{100.39}
\]
Write
\[
\mathcal H_R=\mathcal H_R^+-\mathcal H_R^-,
\qquad \mathcal H_R^\pm\ge0,
\tag{100.40}
\]
where \(\mathcal H_R^-\) is the absolute mass of the opposite-parity cells \(\mu(a)\mu(c)=-1\). Then trivially
\[
\boxed{\mathcal H_R\ge-\mathcal H_R^-.}
\tag{100.41}
\]
Thus **same-parity arithmetic cells need no discrepancy theorem at all in a one-sided lower-bound proof** once (100.38) is used.

Route010 plus Route085 imply that every sufficiently large Goldbach counterexample forces
\[
\mathcal R_{\rm cent,\mathfrak m}(N)
\le-(e^\gamma-o(1))\frac N{\log N}.
\tag{100.42}
\]
Therefore (100.38) gives the raw physical witness
\[
\boxed{
\mathcal H_R(N)
\le-(e^\gamma-o(1))\frac N{\log N}.
}
\tag{100.43}
\]
The first parent draft proposed the sufficient condition
\[
\mathcal H_R^-(N)\le(e^\gamma-\delta)\frac N{\log N}.
\]
**Route101 refutes this strategy:** an explicit family with `a` prime and `c=2q` already gives
\[
\mathcal H_R^-(N)\gg N.
\]
Thus (100.41) is algebraically valid but far too lossy. Positive and negative parity cells must remain coupled through further factor-moving/Möbius recombination before any absolute value is taken.

---

## 6. Anatomy consequence after G211/G217/G218

The sign statement is exact: same-parity cells are nonnegative and may be omitted from a **formal lower bound**. But G217/G218 certify that doing so is quantitatively useless at the required `N/log N` scale, because opposite-parity absolute mass can already be `gg N`.

The first negative fixed-`Omega` anatomy is prime--semiprime (or reflection), but it is **not** the only serious layer. G217 gives a pointwise total-`Omega=5` negative family `a` prime, `c=30q` with mass `gg N`, and the construction extends to every fixed odd total `Omega>=3` by inserting fixed small primes. G211 independently refutes the proposed uniform hierarchy `N/log^{r+s-2}N` over all factor boxes.

The correct density ledger counts reciprocal-prime mass of the actual factor intervals:
\[
\sum_{p\in I(P)}\frac1p\asymp\frac1{\log P}.
\]
A macroscopic box `P=N^{theta+o(1)}` pays `1/log N`; a subpower box such as `P=(log N)^K` pays only `1/loglog N`; a fixed prime pays no asymptotic prime-density logarithm. Thus formal `Omega` is not sieve dimension.

Consequently the next operation must preserve **cross-parity cancellation** before absolute values, exactly as Routes102/106 attempt. No fixed-`Omega` truncation or blanket multidimensional-sieve argument is a valid replacement.

---
## 7. Source / dependency ledger

Used directly:

- Route086 exact identity \(T_N=\sum\mu(a)\mu(c)\log b\,G_N(d)\).
- Route085/G151: \(T_N=\mathfrak S N+\mathcal R_{\rm cent,\mathfrak m}+O_A(NL^{-A})\).
- Route010/G42/G43: a counterexample forces \(\mathcal R_{\rm cent,\mathfrak m}\le-(e^\gamma-o(1))N/L\).
- G106/G116: the two \(\mu/\phi\) coefficient lemmas down to \(R=\exp(\ell^3)\), with arbitrary logarithmic accuracy.
- G170/G171: the two-variable Euler product \(F_N(s,t)=\zeta(1+s)^{-1}\zeta(1+t)^{-1}H_N(s,t)\), shrinking-contour uniformity in the growing target, the double-log residue \(H_N(0,0)=\mathfrak S(N)\), and the no-residue mechanism when one cumulative logarithmic pole is removed.
- Classical maximal Bombieri--Vinogradov for \(\Lambda\).
- Murty--Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), Proposition 3, citing Siebert--Wolke Corollary 1, for Möbius Bombieri--Vinogradov (100.18). Cached project copy: `literature/murty_vatwani_chowla.pdf`, SHA-256 `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

Important correction to the first parent sketch: bare Davenport per modulus is insufficient at the subpower cutoff. The averaged Möbius-BV theorem is essential.

---

## 8. Current classification

- Low-a packet = \(\mathfrak S N+O_A(NL^{-A})\): **parent derivation complete**, contingent only on standard prime BV, G106/G116, and Möbius-BV.
- Low-c packet = \(\mathfrak S N+O_A(NL^{-A})\): **parent derivation complete**.
- Low-low overlap = \(\mathfrak S N+O_A(NL^{-A})\): **parent derivation complete using G170/G171 mixed no-residue contour**.
- Low-boundary union carries exactly one singular-series main: **parent proved-lemma candidate**.
- Strict high-high raw physical identity (100.38): **exact consequence if the previous three estimates survive hostile audit**.
- Same-parity deletion in a one-sided lower bound: **elementary exact sign consequence**.
- Prime--prime / semiprime--semiprime as mandatory blockers: **removed conditionally on Route100 certification**.
- Prime--semiprime critical layer: **new first fixed-\(\Omega\) target**.
- Goldbach conjecture: **open**.

## Route101 correction to the one-sided strategic interpretation
After this file was written, Route101 constructed a pointwise negative family with `a,q~N^(1/4)` prime, `c=2q`, and `b=2e`, reducing the equation to `ae+qd=N/2`. It proves
\[
\mathcal H_R^-\gg N,
\]
so wholesale deletion of all positive parity cells cannot possibly yield the needed `N/log N` lower bound. The exact Route100 identity and sign decomposition remain useful if certified, but the next operation must preserve cross-parity cancellation (for example by moving prime factors between the Möbius and dense-log slots), not take the absolute negative mass.

## Hostile-audit repairs G217/G218/G219

The three independent audits certify (100.21), (100.23), (100.35), hence (100.37)-(100.38). Two presentation repairs are now part of the theorem statement:

1. `K_{10},K_{01},K_{00}` are not merely inherited by slogan from G170/G171. Their sharp Perron kernels must be shifted explicitly: the reciprocal-zeta zero cancels the missing simple Perron pole, leaving no residue after one or both cutoff logarithms are removed. The target-dependent Euler product is controlled only on the actual shrinking zero-free contour.
2. On additive endpoint collars one must use the actual positivity-truncated kernel `a<=min(R,N-y)`, `c<=min(R,y)`, not literally extend the central `J_R(X,Y)` notation outside its support. The absolute lcm kernel still gives `O(R log^{O(1)}N)=O_A(N log^{-A}N)`.

G218 also rechecked that Murty--Vatwani Proposition 3 maximizes over **all** residue classes modulo `q` and over all cutoffs `y<=x`; no coprimality condition is hidden in the Möbius-BV step. Proper prime powers are retained in the exact von-Mangoldt packets and incur only the one previously audited global correction where squarefree physical support is compared with `Lambda`.

