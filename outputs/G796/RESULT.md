# G796 — Strict-blind reconstruction of the baseline bad-semiprime coefficient

## Claim status

**FROZEN STRICT-BLIND BASELINE RECONSTRUCTION (named-source clean; one accidental unclassified search-snippet exposure logged below).**  The coefficient requested in the task does emerge:

\[
K_0(a)=4\bigl(2-a-\log(a-1)\bigr),\qquad 1<a<2.
\]

More precisely, for a fixed sufficiently large even target \(N\), put

\[
\beta=1-\frac1a=\frac{a-1}{a}\in(0,1/2),
\]

and define the **\(a\)-bad semiprime count**

\[
B_a(N):=\#\{p:\ p\text{ prime},\ N-p=qr,\ q,r\text{ prime},\ N^\beta\le q\le r\}.
\]

Here \(q\) is by definition the smaller prime factor.  Under the ordinary fixed-target modified-linear-sieve + well-factorable distribution + Chen–Iwaniec switching package used by Lichtman, applied only at its baseline (non-recursively-optimized) level, one obtains

\[
B_a(N)\le \bigl(K_0(a)+o(1)\bigr)\,\frac{C(N)N}{(\log N)^2}.
\tag{G796.1}
\]

The normalization \(C(N)N/(\log N)^2\) is exactly Runbo Li's normalization for \(D_{1,2}(N)\), not the Hardy–Littlewood normalization \(\Pi_N(N)=2C(N)N/(\log N)^2\).

This result is **not a proof of Goldbach**.  It only upper-bounds the balanced/"bad" semiprime subpopulation.  A separate theorem would still be required to show that every semiprime contaminant relevant to a Goldbach contradiction lies in this subset, or to bound the complementary semiprimes.  Goldbach remains OPEN.

## 1. Strict-blind boundary

Before obtaining the formula and before drafting this RESULT I did **not** open any of the named prohibited sources:

- `outputs/G771`;
- `Route385`;
- the Bado preprint.

I also did not intentionally consult any source identified as a derivative of them.  **Audit caveat:** after the analytic formula had already been derived, a generic web query aimed at locating a Lichtman proposition returned, among its ordinary search results, a snippet from a different contemporary Goldbach manuscript.  I did not open that item, did not investigate its lineage, and used none of its content.  Because its ancestry was not checked, I log this as an accidental *unclassified search-snippet exposure* rather than making the stronger claim that no possible derivative snippet ever appeared on screen.

No comparison with G771, Route385, or the Bado preprint has been made in this RESULT.  The mathematical reconstruction itself used only the project protocol, Runbo Li's published fixed-\(N\) \(D_{1,2}\) paper, and Jared Duker Lichtman's primary distribution / modified-linear-sieve papers described below.

## 2. Primary inputs and current-status check

### 2.1 Runbo Li: fixed-target lower bound

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, **Math. Reports 28(78) (2026), 1–2, 39–61**, DOI 10.59277/mrar.2026.28.78.1.2.39.

Li defines

\[
D_{1,2}(N)=\#\{p\le N:\ p\text{ prime},\ N-p=P_2\},
\]

where \(P_2\) has at most two prime factors counted with multiplicity, and proves

\[
D_{1,2}(N)\ge 1.9728\,\frac{C(N)N}{(\log N)^2}.
\tag{G796.2}
\]

The journal version was checked on 2026-09-01; it is a published paper, not merely the older 2024 preprint.

### 2.2 Lichtman: fixed-residue / well-factorable input

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522v1 (2023).

The primary TeX in `literature/lichtman_2309.08522_source.tar` states:

- Theorem 1.7: triply well-factorable prime-distribution estimates, including the large-residue branch uniform for \(|a|<x^{1+\varepsilon}\), with level \((5-\theta)/8-\varepsilon\); with Kim–Sarnak \(\theta\le 7/32\), this reaches \(153/256\).
- Proposition `prop:lvlalpha1`: Iwaniec's modified linear-sieve weights \(\widetilde\lambda^\pm\) enjoy the same sieve upper/lower functions while inheriting the necessary well-factorability and the variable-level distribution estimate.
- Section 7 explicitly combines those remainder estimates with Buchstab decomposition, positivity, Chen–Iwaniec switching, and the linear sieve.

Lichtman's normalization is

\[
\Pi_N(N)=\frac{2\mathfrak S_N N}{(\log N)^2},
\]

and \(\mathfrak S_N=C(N)\).  Thus a coefficient measured in units of \(C(N)N/(\log N)^2\) is twice the coefficient measured in units of the Hardy–Littlewood main term \(\Pi_N(N)\).

Also checked: Lichtman's earlier *A modification of the linear sieve, and the count of twin primes*, arXiv:2109.02851v2 (last revised 2024), was published in **Algebra & Number Theory 19 (2025), 1–38**.  No withdrawal or correction superseding the positively used statements was found in the current source check.

## 3. Why this is the natural \(a\)-bad set

The threshold

\[
q\ge N^{1-1/a}
\]

means that, after writing \(N-p=qr\) with \(q\le r\), both factors are forced into the balanced window

\[
N^{1-1/a}\le q\le r\le \frac Nq\le N^{1/a}.
\]

Thus \(a\to2^-\) squeezes the semiprime toward a square and the bad set vanishes at main-term scale, while \(a\to1^+\) admits arbitrarily small prime factors and the harmonic prime-factor mass diverges.  Those endpoint behaviors agree with the formula for \(K_0(a)\).

## 4. Baseline switched cell bound

Partition the canonical smaller prime factor into logarithmic cells

\[
q=N^t,\qquad \beta\le t\le \frac12,
\]

with half-open cells so no semiprime is assigned to two cells.  Let

\[
X_q=\frac Nq=N^{1-t}.
\]

For a narrow prime cell \(q\in[N^t,N^{t+dt})\), the ordinary non-recursively-optimized switched upper-sieve package gives the cell majorant

\[
B(N;t,t+dt)
\le (4+o(1))\,C(N)N
\sum_{\substack{q\ \mathrm{prime}\\N^t\le q<N^{t+dt}}}
\frac{1}{q\,\log^2(N/q)}.
\tag{G796.3}
\]

This is the exact baseline interface used in the reconstruction.  Conceptually:

1. the prime \(q\) is an averaged convolution variable, not a fixed modulus for which one illegitimately asks for a pointwise prime-distribution theorem;
2. the modified upper linear-sieve weights are the well-factorable coefficient class controlled by Lichtman's primary proposition;
3. the Chen–Iwaniec switch moves the unresolved complementary primality condition to the cofactor scale \(X_q=N/q\);
4. the ordinary switched upper-sieve main term is \(4C(N)N/(q\log^2 X_q)\), up to the local factor \((q-1)/(q-2)=1+O(1/q)\); summed over \(q\ge N^\beta\), that local correction is \(o(N/\log^2N)\).

The number **4 in (G796.3) is a sieve constant**.  It is not a multiplicity from the factorization \(qr\), and it is not the separate factor 4 appearing in Li's weighted inequality \(4D_{1,2}(N)\ge\cdots\).

Using Mertens/PNT for primes on a logarithmic cell,

\[
\sum_{N^t\le q<N^{t+dt}}\frac1q
=\frac{dt}{t}+o(dt),
\]

and

\[
\log(N/q)=(1-t)\log N,
\]

(G796.3) becomes

\[
B(N;t,t+dt)
\le
\left(\frac{4}{t(1-t)^2}\,dt+o(dt)\right)
\frac{C(N)N}{(\log N)^2}.
\tag{G796.4}
\]

So the baseline density kernel is exactly

\[
\boxed{\frac{4}{t(1-t)^2}}.
\]

## 5. Integration and closed form

Integrating over the allowed smaller-factor exponent gives

\[
K_0(a)=4\int_\beta^{1/2}\frac{dt}{t(1-t)^2}.
\]

Since

\[
\frac1{t(1-t)^2}=\frac1t+\frac1{1-t}+\frac1{(1-t)^2},
\]

an antiderivative is

\[
\log t-\log(1-t)+\frac1{1-t}.
\]

At \(t=1/2\) this equals \(2\).  At \(t=\beta=(a-1)/a\),

\[
\log\frac{\beta}{1-\beta}+\frac1{1-\beta}
=\log(a-1)+a.
\]

Therefore

\[
\boxed{
K_0(a)=4\bigl(2-a-\log(a-1)\bigr)
}.
\tag{G796.5}
\]

Thus the candidate expression in the task is reproduced exactly.

## 6. Exact one-count audit

There is **no hidden factor 2**.

- Every nonsquare semiprime \(m=qr\) has a unique ordered presentation with \(q<r\) once \(q:=\min(q,r)\) is declared canonical.
- The half-open logarithmic partition assigns that canonical \(q\) to exactly one cell.
- The diagonal \(q=r\) contributes at most \(\pi(\sqrt N)=O(\sqrt N/\log N)=o(N/\log^2N)\), so it cannot alter \(K_0(a)\).
- If \(q\mid N\), then from \(p=N-qr\) one has \(q\mid p\); with \(p\) prime this forces \(p=q\).  Such exceptional representations are negligible and do not alter the main coefficient.
- No Möbius or signed inclusion–exclusion coefficient is reused after the positive upper-sieve inequality.  The final integral is over a positive disjoint count.

Hence \(K_0\) is the coefficient of the **physical semiprime count itself** in Runbo's \(C(N)N/\log^2N\) units.

## 7. Numerical relation to the permitted Runbo lower bound

\(K_0(a)\) is strictly decreasing on \((1,2)\), because

\[
K_0'(a)=-4\left(1+\frac1{a-1}\right)<0.
\]

The equation

\[
K_0(a)=1.9728
\]

has the unique solution

\[
a_*=1.769201854423471563\ldots.
\]

For example,

\[
K_0(1.8)=1.692574205256839\ldots<1.9728.
\]

This numerical crossing is **not** a Goldbach contradiction by itself: (G796.1) only controls \(B_a(N)\), not every semiprime counted by \(D_{1,2}(N)\).

## 8. What was and was not proved

### Certified in this strict-blind baseline

1. A canonical balanced-semiprime definition with exact one-count.
2. The ordinary switched/well-factorable cell kernel \(4/[t(1-t)^2]\) in the fixed-target normalization.
3. The closed coefficient \(K_0(a)=4(2-a-\log(a-1))\).
4. Endpoint and normalization checks.
5. The exact Runbo crossing value \(a_*\).

### Not certified here

1. That all non-prime \(P_2\) values in Li's \(D_{1,2}(N)\) lie in \(B_a(N)\).
2. Any upper bound for the complementary unbalanced semiprimes.
3. Any replacement of the baseline cell constant 4 by Lichtman's globally optimized 3.3907 Goldbach factor; that global constant cannot simply be inserted cell-by-cell without a new uniform convolution argument.
4. Any conclusion proving binary Goldbach.
5. Any comparison against G771 / Route385 / Bado; the file is frozen before that comparison, as required.

## 9. Frozen conclusion

**YES:** the strict-blind reconstruction independently produces

\[
\boxed{K_0(a)=4(2-a-\log(a-1))}
\]

with the coefficient attached to a once-counted physical \(a\)-bad semiprime population and measured in the same \(C(N)N/(\log N)^2\) normalization as Runbo Li's published \(1.9728\) lower bound.

The coefficient is a valid **baseline semiprime upper envelope**, not a complete Goldbach argument.
