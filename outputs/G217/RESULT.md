# G217 RESULT — independent hostile reconstruction of the one-sided raw high-high reduction

Date: 2026-08-30  
Durable child: `goldbach-g217-260830`  
Logical session: `s_c8c384c5fb86f3bd8935be63`  
Goal plan: `25f8b6118aa2437cb71c95b2e57d13e6`

## Verdict

**PASS WITH IMPORTANT STRATEGIC CORRECTIONS.** There is a rigorous way to stop before any centered arithmetic-shell decomposition and isolate the unique ordinary Goldbach main by a raw physical low-boundary union. At
\[
L=\log N,\qquad \ell=\log\log(3N),\qquad R=\exp(\ell^3),
\]
one obtains
\[
\boxed{
\mathcal U_R(N)
:=\sum_{\substack{ab+cd=N\\ a\le R\ \mathrm{or}\ c\le R}}
\mu(a)\mu(c)\log b\,G_N(d)
=\mathfrak S(N)N+O_A(NL^{-A})
}
\tag{G217.1}
\]
for every fixed \(A>0\), where
\[
G_N(1)=\mathfrak S(N),\qquad G_N(d)=\log d\quad(d>1).
\]
Consequently the exact strict-high-high physical remainder
\[
\boxed{
\mathcal H_R(N)
:=\sum_{\substack{ab+cd=N\\a>R,\ c>R}}
\mu(a)\mu(c)\log b\,G_N(d)
}
\tag{G217.2}
\]
satisfies
\[
\boxed{
\mathcal H_R(N)
=\mathcal R_{\rm cent,\mathfrak m}(N)+O_A(NL^{-A}).
}
\tag{G217.3}
\]
No sectorwise centering term or principal term remains attached to (G217.2). The unique \(\mathfrak S(N)N\) main has already been consumed by the cumulative low-boundary union.

This part of the Route099/100 idea survives hostile audit, with the same proof-level repairs independently found by G219: the growing-target two-variable Euler product must be controlled only on the actual shrinking zero-free contours, and the mixed sharp Perron kernels containing \(1/s\) or \(1/t\) require a finite-Perron truncation argument rather than an appeal to absolute convergence.

The **strategic interpretation in the early Route099 wording does not survive**. Although same-parity cells are termwise nonnegative, simply discarding all of them gives a lower bound far too weak for the Goldbach counterexample margin. Route101 already proves the total negative mass can be \(\gg N\). More strongly, I give below an explicit **total-\(\Omega=5\)** negative anatomy whose physical mass is also \(\gg N\). Therefore the claim that fixed total \(\Omega\ge5\) is automatically \(o(N/\log N)\) by known sieve bounds is false without strong extra restrictions on the factor geometry.

Goldbach remains open.

---

## 1. Reconstruction from the global counterexample inequality

I did not use Route099 as a premise. Start instead from the previously hostile-audited global identities.

At the promoted cutoff \(R=\exp(\ell^3)\), Route085/G116 gives the ordinary low-divisor main
\[
S_1(R)=\mathfrak S(N)N+O_A(NL^{-A}),
\tag{1.1}
\]
and comparison with the ordinary von Mangoldt Goldbach convolution gives the complete physical high packet
\[
\mathcal P(R)=r_{\mathfrak m}(N)+O_A(NL^{-A}).
\tag{1.2}
\]
The centered correction is
\[
\mathfrak S(N)C_\mu(N),\qquad
C_\mu(N)=\sum_{m<N}\Lambda(N-m)\mu(m).
\]
Davenport makes its standard circle-major contribution arbitrary-logarithmically small, hence Route085 gives
\[
\mathcal E_\triangle(N;R)
=\mathcal R_{\rm cent,\mathfrak m}(N)+O_A(NL^{-A}),
\tag{1.3}
\]
where
\[
\mathcal R_{\rm cent,\mathfrak m}
=r_{\mathfrak m}+\mathfrak S C_{\mu,\mathfrak m}.
\]

Now use only the exact coefficient identity
\[
\Lambda+\mathfrak S\mu=\mu*G_N,
\qquad
G_N(1)=\mathfrak S,\quad G_N(d)=\log d\ (d>1).
\tag{1.4}
\]
Together with \(\Lambda=\mu*\log\), this gives coefficientwise
\[
\boxed{
T_N:=r_\Lambda(N)+\mathfrak S(N)C_\mu(N)
=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d).
}
\tag{1.5}
\]
Therefore
\[
T_N=\mathfrak S(N)N+\mathcal R_{\rm cent,\mathfrak m}(N)+O_A(NL^{-A}).
\tag{1.6}
\]
This is Route086 reconstructed directly from the already-known global ledger. No localization has yet occurred.

Finally Route010, independently audited by G42/G43, proves that every sufficiently large Goldbach counterexample forces
\[
\mathcal E_\triangle(N;R)
\le -(e^\gamma-o(1))\frac N{L}.
\tag{1.7}
\]
By (1.3), the same is true of \(\mathcal R_{\rm cent,\mathfrak m}\) up to arbitrary-log error. The task is therefore to move the known \(\mathfrak S N\) out of (1.5) without creating local centered mains.

---

## 2. The raw low-boundary union carries exactly one main

Define
\[
\mathcal L_a(R)
=\sum_{\substack{ab+cd=N\\a\le R}}
\mu(a)\mu(c)\log b\,G_N(d),
\]
\[
\mathcal L_c(R)
=\sum_{\substack{ab+cd=N\\c\le R}}
\mu(a)\mu(c)\log b\,G_N(d),
\]
and their overlap \(\mathcal L_{ac}(R)\) with \(a,c\le R\). Then exactly
\[
\mathcal U_R=\mathcal L_a+\mathcal L_c-\mathcal L_{ac}.
\tag{2.1}
\]
The hostile issue is whether each term has the same main, so that inclusion-exclusion leaves one copy rather than zero, two, or three copies.

### 2.1 Low \(a\): ordinary prime main plus Möbius-BV error

Recombine the whole \(c,d\) convolution before estimating:
\[
\mathcal L_a=P_R+\mathfrak S M_R,
\tag{2.2}
\]
where
\[
P_R=\sum_{a\le R}\mu(a)
\sum_{b<N/a}\log b\,\Lambda(N-ab),
\tag{2.3}
\]
\[
M_R=\sum_{a\le R}\mu(a)
\sum_{b<N/a}\log b\,\mu(N-ab).
\tag{2.4}
\]

For \((a,N)=1\), maximal Bombieri--Vinogradov for \(\Lambda\), partial summation, and
\[
I_a=\int_0^{N-a}\log\frac{N-t}{a}\,dt
=N\log\frac Na-N+a
\tag{2.5}
\]
give the progression main \(I_a/\phi(a)\). The G106 coefficient lemmas at the subpower cutoff give
\[
\sum_{\substack{a\le R\\(a,N)=1}}\frac{\mu(a)}{\phi(a)}
=O_A(L^{-A}),
\tag{2.6}
\]
\[
\sum_{\substack{a\le R\\(a,N)=1}}\frac{\mu(a)}{\phi(a)}
\log\frac Ra
=\mathfrak S(N)+O_A(L^{-A}).
\tag{2.7}
\]
Hence
\[
P_R=\mathfrak S(N)N+O_A(NL^{-A}).
\tag{2.8}
\]
The nonprimitive \((a,N)>1\) terms cannot hide another main: on squarefree \(a\), a von-Mangoldt-supported residue \(N-ab\) can only be a power of the unique prime in \((a,N)\); if the gcd contains two primes there is no term. Their total is \(R L^{O(1)}=O_A(NL^{-A})\).

The centered piece is where a pointwise Davenport bound would fail after summing \(R\) moduli. The needed input is genuinely averaged. Murty--Vatwani, *A remark on a conjecture of Chowla* (2018), Proposition 3, states directly that for every fixed \(A\) there is \(B=B(A)\) with
\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{r\pmod q}\max_{y\le x}
\left|\sum_{\substack{n\le y\\n\equiv r\pmod q}}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{2.9}
\]
I read this proposition directly from the cached primary PDF. It includes all residue classes and the maximal \(y\)-uniformity; there is no coprimality condition.

For fixed \(a\), Abel summation gives
\[
\left|\sum_{b<N/a}\log b\,\mu(N-ab)\right|
\le \log\frac Na\,
\max_{y\le N}
\left|\sum_{\substack{m\le y\\m\equiv N\pmod a}}\mu(m)\right|.
\tag{2.10}
\]
There is no hidden factor \(a\) and no later multiplication by \(R\). Since
\[
R=\exp(\ell^3)\ll N^{1/2}L^{-B}
\]
for every fixed \(B\), (2.9) applies to the whole range after asking for spare logarithms. Thus
\[
M_R=O_A(NL^{-A}),
\tag{2.11}
\]
and the harmless \(\mathfrak S(N)\ll\log\log(3N)\) is absorbed by one more spare log. Therefore
\[
\boxed{\mathcal L_a(R)=\mathfrak S(N)N+O_A(NL^{-A}).}
\tag{2.12}
\]

### 2.2 Low \(c\): the same ordinary main

Recombine the \(a,b\) side first:
\[
\mathcal L_c(R)
=\sum_{c\le R}\mu(c)\sum_{d<N/c}G_N(d)\Lambda(N-cd).
\tag{2.13}
\]
The \(d>1\) part is the same prime-progression calculation and equals \(\mathfrak S N+O_A(NL^{-A})\). The exceptional \(d=1\) atom is
\[
\mathfrak S(N)\sum_{c\le R}\mu(c)\Lambda(N-c),
\]
whose absolute value is \(O(\mathfrak S R L)=O_A(NL^{-A})\). Hence
\[
\boxed{\mathcal L_c(R)=\mathfrak S(N)N+O_A(NL^{-A}).}
\tag{2.14}
\]

### 2.3 The low-low overlap: Route091 is cumulative, not shellwise

For the ordinary \(d>1\) overlap, fix \(a,c\le R\), set \(g=(a,c)\). Solvability requires \(g\mid N\), and the \(d\)-solutions occupy one progression of density \(g/a\). The weight
\[
f(d)=\log\frac{N-cd}{a}\log d
\]
is nonnegative, vanishes at the continuous endpoints, and is unimodal. Therefore replacing the progression sum by its density integral costs \(O(L^2)\) per pair. Summed over \(a,c\le R\), the lattice error is
\[
O(R^2L^2)=O_A(NL^{-A}).
\tag{2.15}
\]

With \(y=cd\),
\[
\frac ga\,dd=\frac g{ac}\,dy=\frac{dy}{[a,c]}.
\tag{2.16}
\]
On the central interval \(R\le y\le N-R\), write
\[
A_X=\log((N-y)/R),\qquad A_Y=\log(y/R).
\]
The arithmetic kernel becomes
\[
J_R=K_{11}+A_XK_{01}+A_YK_{10}+A_XA_YK_{00},
\tag{2.17}
\]
where the first index records whether the \(a\)-cutoff carries \(\log(R/a)\), and the second does the same for \(c\).

Route091/G170/G171 gives
\[
K_{11}=\mathfrak S(N)+O_A(L^{-A}).
\tag{2.18}
\]
The other three kernels have no final Perron residue:
\[
K_{10},K_{01},K_{00}=O_A(L^{-A}).
\tag{2.19}
\]
The reason is exact. With
\[
F_N(s,t)=\zeta(1+s)^{-1}\zeta(1+t)^{-1}H_N(s,t),
\]
the double-log kernel has \(1/(s^2t^2)\) and the two reciprocal-zeta zeros leave one simple pole in each variable. Removing one logarithmic cutoff replaces one factor by \(1/t\) or \(1/s\); after the first residue, \(\zeta(1+t)^{-1}/t\) is analytic at zero. Removing both logarithms leaves no residue in either variable.

Two hostile proof repairs matter here.

1. The \(N\)-dependent target-prime Euler factors are uniformly poly-\(\ell\) only on the **actual shrinking contours** with \((\delta_s+\delta_t)\ell=O(1)\), not on an arbitrary fixed negative strip. At \(R=\exp(\ell^3)\), the actual shifts satisfy this with large slack.
2. The sharp \(1/s\) and \(1/t\) Perron kernels are not absolutely integrable at infinite height. A finite-Perron boundary analysis is required. The boundary window and divisor-weight estimate give \(\operatorname{polylog}(R)/T+R^{-1/2+o(1)}\operatorname{polylog}(R)\), which is arbitrary-logarithmically small for the zero-free height \(T=\exp(c\sqrt{\log R})\).

Since \(|A_X|,|A_Y|\le L\), spare logarithms give
\[
J_R(N-y,y)=\mathfrak S(N)+O_A(L^{-A}).
\tag{2.20}
\]
The two additive endpoint collars have width \(O(R)\), while the absolute lcm kernel is \(O(L^5)\), so they cost \(O(RL^5)\). The low-low centered \(d=1\) atom is \(O(\mathfrak S R^2L)\). Both are arbitrary-log negligible. Therefore
\[
\boxed{\mathcal L_{ac}(R)=\mathfrak S(N)N+O_A(NL^{-A}).}
\tag{2.21}
\]

### 2.4 Inclusion-exclusion leaves one, not two, Goldbach mains

Equations (2.12), (2.14), (2.21) and exact set inclusion-exclusion give
\[
\mathcal U_R
=\mathfrak S N+\mathfrak S N-\mathfrak S N+O_A(NL^{-A})
=\boxed{\mathfrak S N+O_A(NL^{-A})}.
\tag{2.22}
\]
This is exactly the Route091 shell-vs-cumulative lesson: the singular-series residue belongs to cumulative low-boundary completion. It is the **same** ordinary Goldbach main already present in Route085, not a second independent main.

Subtracting (2.22) from (1.5)--(1.6) proves (G217.3). Thus the answer to the first question in G217 is **yes**: one may stop before centered shell decomposition, provided one uses the whole raw low-boundary union rather than deleting arithmetic sectors separately.

---

## 3. Exact counterexample target for the physical residual

Combining Route010 (1.7) with (G217.3), every sufficiently large Goldbach counterexample forces
\[
\boxed{
\mathcal H_R(N)
\le -(e^\gamma-o(1))\frac N{\log N}.
}
\tag{3.1}
\]
This is the correct physical witness scale.

Equivalently, a uniform theorem of the form
\[
\boxed{
\mathcal H_R(N)
\ge -(e^\gamma-\delta)\frac N{\log N}
}
\tag{3.2}
\]
for some fixed \(\delta>0\) and all sufficiently large even \(N\) would contradict the counterexample inequality and therefore be sufficient for Goldbach at large \(N\). The much stronger estimate \(\mathcal H_R=o(N/\log N)\) would also suffice, but is not currently available.

The direction matters: a counterexample forces a **large negative upper bound** (3.1); theorem design seeks a **lower bound** such as (3.2) preventing that much negativity.

---

## 4. Cell-by-cell sign is completely raw

In (G217.2),
\[
\log b\ge0,
\qquad
G_N(d)>0
\]
for all nonzero terms; \(b=1\) contributes zero. If \(\mu(a)\mu(c)\ne0\), then \(a,c\) are squarefree, so \(\Omega=\omega\) and
\[
\boxed{
\operatorname{sgn}(a,c)=\mu(a)\mu(c)
=(-1)^{\Omega(a)+\Omega(c)}.
}
\tag{4.1}
\]
There is no residual negative centering term attached to an individual cell.

Because \(a,c>R>1\), each nonzero side has at least one prime factor. Thus the first fixed-\(\Omega\) layers are:

| total \(\Omega(a)+\Omega(c)\) | anatomies | sign |
|---|---|---|
| 2 | \((1,1)\), prime--prime | positive |
| 3 | \((1,2),(2,1)\), prime--semiprime | **negative** |
| 4 | \((1,3),(2,2),(3,1)\) | positive |
| 5 | \((1,4),(2,3),(3,2),(4,1)\) | **negative** |

So the first negative anatomy is indeed prime--semiprime, or its reflection.

It is logically valid, when deriving a lower bound, to omit positive same-parity terms. But “favorable” must not be confused with “dispensable without quantitative loss”. A lower bound obtained by discarding all positive mass can be vastly weaker than the true signed sum.

---

## 5. Why wholesale same-parity deletion fails

Let
\[
\mathcal H_R=\mathcal H_R^+-\mathcal H_R^-,
\qquad \mathcal H_R^\pm\ge0.
\]
Then of course
\[
\mathcal H_R\ge-\mathcal H_R^-.
\tag{5.1}
\]
Route101 gives an explicit negative family with \(a,q\asymp N^{1/4}\) prime and \(c=2q\) for which
\[
\mathcal H_R^-\gg N.
\tag{5.2}
\]
Thus the trivial lower bound (5.1) is only \(-\Omega(N)\), far below the required \(-O(N/\log N)\) scale. Large positive and negative physical masses must cancel before absolute values are taken.

This already refutes the optimistic strategic reading of Route099. Same-parity cells do not require a discrepancy theorem to establish their sign, but they can be quantitatively essential positive compensators.

---

## 6. New hostile certificate: a total-\(\Omega=5\) negative cell has \(N\)-scale mass

The G217 task asks specifically whether fixed total \(\Omega\ge5\) might automatically fall below \(N/\log N\) by known sieve upper bounds. The answer is **no**, and no delicate sieve theorem is needed to refute it.

Let
\[
M=N/2,\qquad P=N^{1/4}.
\]
Choose distinct odd primes
\[
a,q\in[P,2P]
\]
excluding \(2,3,5\) and the finitely many prime divisors of \(N\), and set
\[
\boxed{c=30q.}
\tag{6.1}
\]
For sufficiently large \(N\), both \(a,c>R\). Moreover
\[
\Omega(a)=1,
\qquad
\Omega(c)=4,
\qquad
\mu(a)=-1,
\qquad
\mu(c)=+1.
\tag{6.2}
\]
Every tuple in this family therefore lies in a **negative total-\(\Omega=5\)** cell.

The physical equation is
\[
ab+30qd=N.
\]
Since \(N\) and \(30qd\) are even while \(a\) is odd, \(b\) is even. Write \(b=2e\). Then exactly
\[
\boxed{ae+15qd=M.}
\tag{6.3}
\]

For fixed \(a,q\), take
\[
I_q=\left[\frac{M}{60q},\frac{M}{30q}\right].
\tag{6.4}
\]
For \(d\in I_q\),
\[
\frac M4\le15qd\le\frac M2.
\]
The integrality condition for \(e\) is the single residue class
\[
15qd\equiv M\pmod a.
\tag{6.5}
\]
Because \((15q,a)=1\), this class exists uniquely modulo \(a\). Hence
\[
\#\{d\in I_q:(6.5)\}
=\frac{|I_q|}{a}+O(1)
=\frac{M}{60aq}+O(1).
\tag{6.6}
\]
Since \(a,q\le2P\), the main term is \(\gg N^{1/2}\), so the \(O(1)\) error is negligible uniformly.

For every such solution,
\[
e=\frac{M-15qd}{a}
\in\left[\frac{M}{2a},\frac{3M}{4a}\right],
\]
therefore
\[
b=2e\asymp N^{3/4},
\qquad
d\asymp N^{3/4}.
\tag{6.7}
\]
In particular, for an absolute \(c_0>0\),
\[
\log b\,G_N(d)=\log b\log d\ge c_0L^2.
\tag{6.8}
\]
No \(d=1\) atom is involved.

Sum (6.6)--(6.8) over the two prime families. PNT/Mertens on one dyadic interval gives
\[
\sum_{p\in[P,2P]}\frac1p\asymp\frac1{\log P}\asymp\frac1L.
\tag{6.9}
\]
Therefore the absolute mass of this **single total-\(\Omega=5\) negative anatomy** is
\[
\begin{aligned}
\mathcal M_{\Omega=5}^-
&\gg L^2\sum_{a,q\in[P,2P]\ \mathrm{prime}}
\frac{N}{aq}\\
&\gg NL^2
\left(\sum_{p\in[P,2P]}\frac1p\right)^2
\gg \boxed{N}.
\end{aligned}
\tag{6.10}
\]
This holds pointwise for every sufficiently large even \(N\), after excluding only the negligible set of dyadic primes dividing \(N\) or the fixed coefficient \(30\).

Thus no theorem of the form
\[
\text{“every fixed total-}\Omega\ge5\text{ physical cell is }o(N/\log N)\text{”}
\]
can be true as stated.

### 6.1 The obstruction is not special to five factors

The same construction works for every fixed odd total \(\Omega=2m+1\ge3\). Choose a fixed squarefree even integer \(K_0\) with
\[
\Omega(K_0)=2m-1,
\]
put \(c=K_0q\) with \(q\asymp N^{1/4}\) prime, and take \(a\asymp N^{1/4}\) prime. After dividing the forced factor \(2\) from \(b\), the equation has the same long one-residue-class lattice interval. Fixed prime factors change only constants, not prime-density logarithms. The resulting negative mass is again \(\gg_{K_0}N\).

This diagnoses exactly why a naive hierarchy by the **count** \(\Omega(a)+\Omega(c)\) fails. Fixed small prime factors increase \(\Omega\) without paying a \(1/\log N\) density factor. A hierarchy may become plausible only after imposing genuine macroscopic prime-factor boxes or other balancedness restrictions; it is not an unconditional consequence of fixed total \(\Omega\).

---

## 7. Answers to the G217 questions

1. **Can one stop before centered shell decomposition?**  
   **Yes, structurally.** The raw cutoff \(a\le R\) or \(c\le R\) extracts the complete \(\mathfrak S(N)N\) main, leaving the raw strict-high-high sum (G217.2) equal to the Route085 coupled minor up to arbitrary-log error.

2. **Does Route091 create an extra main?**  
   **No.** Its cumulative residue is the same ordinary Goldbach main already represented by Route085's low-divisor side. Inclusion-exclusion leaves exactly one copy.

3. **What is the high-high residual?**  
   Exactly (G217.2), with no cellwise centering term. On nonzero terms its sign is exactly \((-1)^{\Omega(a)+\Omega(c)}\).

4. **What must a counterexample force?**  
   \[
   \mathcal H_R(N)\le-(e^\gamma-o(1))N/\log N.
   \]
   A theorem lower-bounding it by \(-(e^\gamma-\delta)N/\log N\) for some fixed \(\delta>0\) would suffice to rule out sufficiently large counterexamples.

5. **Are same-parity cells favorable?**  
   **Termwise yes. Quantitatively not safely disposable.** Dropping them gives a valid lower bound but destroys the cancellation needed to reach the \(N/\log N\) scale, because negative mass itself can be \(N\)-scale.

6. **What is the first negative fixed-\(\Omega\) anatomy?**  
   Total \(\Omega=3\): prime--semiprime or its reflection.

7. **Are fixed total \(\Omega\ge5\) negative cells automatically negligible?**  
   **No. Refuted.** The explicit total-\(\Omega=5\) family \(a\) prime, \(c=30q\) has negative physical mass \(\gg N\). Analogous examples exist for every fixed odd total \(\Omega\ge3\).

---

## 8. What Route099 wording must not claim

The following statements are safe:

- the low-boundary union can carry the unique ordinary main;
- the strict high-high physical remainder has raw Möbius parity sign;
- even total \(\Omega\) cells are nonnegative termwise;
- total \(\Omega=3\) is the first negative layer.

The following stronger interpretations are false or unsupported:

- “discard all same-parity cells and it is enough to upper-bound the negative mass by \(N/\log N\)” — **false**, Route101 gives \(\mathcal H_R^-\gg N\);
- “higher odd-\(\Omega\) layers acquire one density logarithm per extra prime factor and are automatically negligible” — **false as a uniform statement**, by Section 6;
- “the remaining problem is only prime--semiprime” — **false** unless a new sign-preserving recombination first cancels the larger higher-anatomy masses;
- “Route091's \(\mathfrak S N\) may be added to Route085's \(\mathfrak S N\)” — **double counting**.

The correct next theorem-design target remains a **signed cross-parity recombination** inside the raw high-high packet, before absolute values. Factor-moving/Buchstab or truncated \(\mu*\log\) boundary compression may still be useful because fixed small factors are exactly what defeat a naive \(\Omega\)-sieve hierarchy.

---

## 9. Classification

- Route085/086 reconstruction from the global ledger: **proved structural algebra using previously audited inputs**.
- Murty--Vatwani Möbius-BV hypothesis needed for low \(a\): **verified directly from primary source**.
- Low-\(a\) packet \(=\mathfrak S N+O_A(NL^{-A})\): **proved from prime BV, Möbius-BV, and audited coefficient lemmas**.
- Low-\(c\) packet: **proved**.
- Low-low overlap: **proved from Route091 Euler product with finite-Perron / shrinking-contour repairs**.
- Low-boundary union has exactly one \(\mathfrak S N\): **proved_lemma from stated literature/audited inputs; independently consistent with G219**.
- Raw strict-high-high identity (G217.3): **proved structural consequence**.
- Cellwise sign rule: **exact**.
- Counterexample threshold \(e^\gamma N/\log N\): **imported proved lemma from hostile-audited Route010/G42/G43**.
- Total-\(\Omega=5\) negative family of mass \(\gg N\): **proved_lemma here**.
- Uniform automatic negligibility of every fixed total \(\Omega\ge5\): **refuted**.
- Wholesale same-parity deletion as a viable sharp lower-bound method: **refuted**.
- Goldbach conjecture: **open**.

## Bottom line

The useful part of the one-sided architecture is real: after a cumulative low-boundary completion one can work with a genuinely raw strict-high-high signed physical sum and no hidden sector mains. That is a cleaner coordinate than a fully centered shell decomposition.

But the hoped-for simplification by parity cells is much weaker than it first appears. The negative physical mass is not merely borderline \(N/\log N\); it can be \(N\)-scale already in total \(\Omega=3\), and remains \(N\)-scale in a concrete total \(\Omega=5\) cell. The extra fixed prime factors do not buy density logarithms. Therefore the surviving problem is still cancellation between large positive and negative high-high anatomies, not an absolute sieve disposal of all but prime--semiprime.
