# G751 — Independent primary-source audit of Li–Liu 2026 Theorem (1+1.9)

## Verdict

**PASS as a primary-source theorem audit; no Goldbach implication.**

As of 2026-09-01, the current arXiv version is **Jiamin Li and Jianya Liu, “Theorem $(1+1.9)$ on the Goldbach Conjecture,” arXiv:2606.05224v2 [math.NT]**, submitted as v2 on 2026-08-08. The work is an arXiv preprint; the arXiv record shows no withdrawal and no journal-reference/peer-review status. The v2 source was independently fetched and preserved for this task.

The unconditional Theorem 1.1 states, for **every sufficiently large even integer** $N$,
\[
D_{1,1.9}(N)>0.0004\,C(N)\frac{N}{\log^2N},
\]
where $D_{1,a}(N)$ is an **unweighted one-count over the prime $p$** in representations
\[
N=p+rq,\qquad r\le q^{a-1},
\]
with $r$ either $1$ or a prime and $p,q$ prime. For $a=1.9$, the condition is exactly
\[
r\le q^{9/10}.
\]
There is no target averaging in this theorem and no unproved hypothesis in Theorem 1.1.

The theorem does **not** prove binary Goldbach. It does not give a positive lower bound for the subcount with $r=1$; logically, the lower bound may be carried entirely by the semiprime branch $r,q$ both prime.

## 1. Primary-source provenance and current version

Primary source audited directly:

- Jiamin Li and Jianya Liu, *Theorem $(1+1.9)$ on the Goldbach Conjecture*, arXiv:2606.05224.
- arXiv history: v1 submitted 2026-06-01; current v2 submitted 2026-08-08.
- Current arXiv entry: 66 pages, 1 figure, math.NT.
- The PDF/source header uses `\date{\today}`, so a compiled manuscript date is not reliable version metadata; arXiv submission history is the version authority.

Independently preserved source bundles:

- `primary/2606.05224v1.tar`
  - SHA-256 `6007234D9881C65338C4AB703985C05ECD2A2CD79DD200E56A1BAF8CE71020DF`
- `primary/2606.05224v2.tar`
  - SHA-256 `F183FD810DDDB5FD1AC94040B769F1D906AB16B78D7F16A68E28B7E3ACD03353`

The v2 TeX is preserved at `primary/v2/1+1.9v2.tex`.

### v1 → v2 adversarial comparison

A source-level diff shows that v2 contains substantive corrections elsewhere in the paper, including lower numerical constants in Theorem 1.2 and the conditional Theorems 1.3/1.4, and a rewritten part of the conditional $1+1.4$ proof. The v2 acknowledgements explicitly thank Sergey Zheleznov for checking the first version.

However, the following **unconditional $1+1.9$ core items are unchanged between v1 and v2**:

1. Proposition $(1+a)$ definition.
2. Theorem 1.1 lower bound `0.0004`.
3. The definition of $D_{1,a}(N)$ relevant to Theorem 1.1.
4. The Theorem 1.1 proof parameters $\alpha=4/53$, $\beta=4/33$, $\gamma=3/11$, $\tau=9/19-\varepsilon$.
5. The final displayed numerical inequality with coefficient `0.00172` before division by 4.

Thus G751 must cite/use **v2**, but the audited unconditional theorem itself was not weakened in the v2 correction.

## 2. Exact theorem-level definitions

The paper defines, for fixed $1\le a\le2$:

> Proposition $(1+a)$: every sufficiently large even integer $N$ can be written as $N=p+rq$ with $r\le q^{a-1}$, where $r$ is either $1$ or a prime, and $p,q$ are primes.

The exact counting function used in the unconditional Goldbach section is
\[
D_{1,a}(N)
=
\bigl|\{\,p\le N:\ N-p=rq,\ r\le q^{a-1}\,\}\bigr|,
\]
where $r$ is either a prime or $1$, and $p,q$ are primes.

This is important for the project protocol:

- **one-count structure:** $D_{1,a}(N)$ counts admissible prime values $p$, not ordered triples $(p,r,q)$ with multiplicity;
- **unweighted theorem count:** there is no $\Lambda(p)$, $\log p$, $\log q$, Möbius weight, or other arithmetic weight in $D_{1,a}(N)$;
- **no theorem-level $p$ window:** apart from $p\le N$, the definition does not impose $p<(1-\varepsilon)N$ or a dyadic interval;
- **no theorem-level $q$ window:** $q$ is prime and constrained through $N-p=rq$ and $r\le q^{a-1}$, but no separate interval is part of the definition;
- **fixed target:** $N$ is fixed inside the count.

The singular factor is
\[
C(N)=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
\prod_{\substack{\ell>2\\ \ell\mid N}}\frac{\ell-1}{\ell-2}.
\]
It is positive. The second product is at least 1, so the theorem's right-hand side is genuinely positive for every sufficiently large even $N$.

## 3. Exact Theorem 1.1

The current v2 theorem is:

\[
\boxed{
D_{1,1.9}(N)>0.0004\,C(N)\frac{N}{\log^2N}
}
\]
for **every sufficiently large even $N$**.

The support is therefore
\[
N=p+rq,\qquad p,q\ \text{prime},\qquad r\in\{1\}\cup\mathbb P,\qquad r\le q^{9/10}.
\]

The statement is **unconditional**. The weighted Elliott–Halberstam conjecture appears only in later conditional theorems such as the $1+1.4$ result; it is not a hypothesis of Theorem 1.1.

The paper remarks that $1.9$ can be improved to $1.894$ with more intricate parameters and Wu's double sieve, but Theorem 1.1 itself is the proved, displayed $1.9$ theorem audited here.

## 4. Exact semiprime corridor

Let
\[
m=N-p=rq.
\]
On the proper semiprime branch, $r$ and $q$ are both prime and
\[
r\le q^{9/10}.
\]
This condition is exactly equivalent to the requested corridor.

Starting from $r\le q^{9/10}$,
\[
r^{10}\le q^9.
\]
Multiplying by $r^9$ gives
\[
r^{19}\le (rq)^9=m^9,
\]
so
\[
\boxed{r\le m^{9/19}}.
\]
Since $q=m/r$,
\[
q\ge \frac{m}{m^{9/19}}=m^{10/19},
\]
so
\[
\boxed{q\ge m^{10/19}}.
\]
Conversely, for $m=rq$, either one of these corridor inequalities implies the other and recovers $r\le q^{9/10}$. Thus for the proper semiprime branch:
\[
\boxed{
 r\le q^{9/10}
 \iff
 r\le m^{9/19}
 \iff
 q\ge m^{10/19}.
}
\]
Because $9/10<1$, a proper semiprime solution automatically has $r<q$. The separate $r=1$ branch is simply $m=q$ prime; it also satisfies the displayed corridor trivially but is not semiprime.

## 5. Proof-only weights and cutoffs — do not confuse with the theorem count

The theorem-level count is unweighted. The proof constructs a weighted **subset lower bound**. These internal devices must not be imported as if they were part of $D_{1,1.9}(N)$.

The paper globally takes
\[
0<\varepsilon<10^{-10}.
\]
For the unconditional Goldbach sieve it defines
\[
\mathscr A=\{N-p:p<(1-\varepsilon)N\},
\]
with $p$ prime, hence every $n\in\mathscr A$ satisfies $n>N\varepsilon$.

For general $a$ it sets
\[
\tau=\frac{a-1}{a}-\varepsilon
\]
and uses the exact basic weight
\[
\begin{aligned}
w(n)=&\;\mathbf 1_{P^-(n)\ge N^\alpha}
-\mathbf 1_{\Omega(n)=2}\mathbf 1_{P^-(n)\ge N^\tau}\\
&+\mathbf 1_{\Omega(n)\ge3}\mathbf 1_{P^-(n)\ge N^\tau}
-\mathbf 1_{\Omega(n)\ge3}\mathbf 1_{P^-(n)\ge N^\alpha}.
\end{aligned}
\]
For $1+3\varepsilon<a<2$, $0<\alpha<\tau<1/2$, and
\[
N>\varepsilon^{(1-a)/(a\varepsilon)},
\]
the proof shows this weight is 1 only on prime $n$ or on $n=rq$ with primes $r,q$ satisfying the desired $r\le q^{a-1}$ condition; otherwise it is 0. This is the bridge from the sieve weight back to the unweighted count.

For Theorem 1.1, $a=1.9$ and the proof fixes
\[
\boxed{
\alpha=\frac4{53},\qquad
\beta=\frac4{33},\qquad
\gamma=\frac3{11},\qquad
\tau=\frac9{19}-\varepsilon.
}
\]
It also displays the proof-side size requirement
\[
N>\exp(\exp(10\varepsilon^{-3})).
\]
This is an internal sufficient condition, not a fully audited explicit least threshold for the theorem; other asymptotic estimates still carry their usual “sufficiently large” requirements.

Proposition 4.3 then gives the exact coefficient pattern
\[
4D_{1,a}(N)\ge
3G_1+G_2-4G_3-G_4-G_5+G_6+G_7
-2G_8-G_9-G_{10}-G_{11}-G_{12}
+O(N^{1-\alpha}).
\]
At the above parameter values the error exponent is $1-\alpha=49/53$.

The principal cutoff ranges in $G_1,\ldots,G_{12}$ are, schematically but exactly in exponent endpoints:

- $G_1$: sift at $N^{4/53}$;
- $G_2$: sift at $N^{4/33}$;
- $G_3$: prime variable from $N^{9/19-\varepsilon}$ to $N^{1/2}$;
- $G_4$: prime variable from $N^{4/53}$ to $N^{1/3}$;
- $G_5$: prime variable from $N^{4/53}$ to $N^{3/11}$;
- $G_6$: two ordered prime factors between $N^{4/53}$ and $N^{4/33}$;
- $G_7$: first factor in $[N^{4/53},N^{4/33}]$, second in $[N^{4/33},N^{3/11}]$;
- $G_8$: first two ordered factors begin at $N^{3/11}$;
- $G_9$: first factor in $[N^{4/53},N^{1/3}]$, second begins at $N^{1/3}$;
- $G_{10}$: first factor in $[N^{4/33},N^{3/11}]$, second begins at $N^{3/11}$;
- $G_{11}$: four ordered factors all between $N^{4/53}$ and $N^{4/33}$;
- $G_{12}$: first three ordered factors up to $N^{4/33}$ and fourth in $[N^{4/33},N^{3/11}]$.

The full sieve-function arguments and coprimality conditions are in Proposition 4.3 of the preserved v2 source (`primary/v2/1+1.9v2.tex`, around lines 1026–1068). The above list records all exponent cutoffs relevant to distinguishing the proof support from the theorem support.

Finally, the proof combines the numerical estimates to obtain
\[
4D_{1,1.9}(N)\ge 0.00172\,C(N)\frac{N}{\log^2N}.
\]
Dividing by 4 gives $0.00043$ at the displayed numerical level, which leaves room for the stated theorem constant $0.0004$.

## 6. Fixed-$N$ quantifiers and what is / is not averaged

The quantifier is genuinely pointwise in the target:

- fix an even $N$;
- for every sufficiently large such $N$, the lower bound holds;
- the count is over representations of that same $N$.

There is **no average over $N$** in Theorem 1.1. Mean-value theorems over moduli and auxiliary variables occur inside the proof, but they do not weaken the final quantifier to “almost all $N$”.

The proof's set $\mathscr A=\{N-p:p<(1-\varepsilon)N\}$ is also constructed for the same fixed $N$. Hence the proof actually manufactures enough admissible representations from a subset with $m=N-p>\varepsilon N$; this support restriction is proof-internal and is not a restriction in the definition of $D_{1,1.9}(N)$.

## 7. Adversarial points / non-implications

1. **No Goldbach extraction.** Writing
   \[
   D_{1,1.9}(N)=D_{r=1}(N)+D_{r\in\mathbb P}(N)
   \]
   is conceptually valid, but the theorem supplies only a lower bound for the sum. It gives no positive lower bound for $D_{r=1}(N)$ alone.

2. **The semiprime branch is structurally large enough to carry the theorem.** Nothing in Theorem 1.1 prevents all guaranteed solutions from having $r>1$ prime.

3. **Do not import proof weights after positivity.** The final theorem is an unweighted count. Any later argument that needs Möbius signs, root-number signs, or cancellation must establish those separately; this theorem provides positivity/counting information only.

4. **Do not replace the exact corridor by a symmetric semiprime condition.** The orientation matters: the smaller factor is the prime $r$, and the theorem forces the larger prime $q$ to satisfy $q\ge m^{10/19}$.

5. **Preprint status matters.** v2 corrected nontrivial numerical/analytic parts of other results. The unconditional $1+1.9$ core survived unchanged, but future use should pin the source to v2 (or a later version after re-audit), not cite “Li–Liu 2026” generically.

6. **Minor source typo.** In the proof of Proposition 4.1 the TeX has `D_{1,a}(n)` in one displayed inequality where the fixed target is clearly $N$ and surrounding formulas use $D_{1,a}(N)$. This is a local notation typo, not a change to the theorem or counting definition.

## 8. Bottom line for the Goldbach project

A safe imported lemma is:

> For every sufficiently large even $N$, there are more than
> \[
> 0.0004\,C(N)\frac{N}{\log^2N}
> \]
> primes $p$ for which $m=N-p$ is either prime, or is a product $m=rq$ of two primes with
> \[
> r\le m^{9/19},\qquad q\ge m^{10/19}.
> \]
> This statement is unconditional and pointwise in $N$.

What is **not** safe to import is any assertion that a positive proportion of these representations have $r=1$. That missing separation is exactly why this theorem, despite being substantially stronger than Chen's classical $1+2$ formulation, does not prove binary Goldbach.

**Claim status:** `literature` for the imported Li–Liu theorem; `proved_lemma` for the elementary corridor equivalence; `open` for extracting an $r=1$ representation. **Goldbach remains OPEN.**
