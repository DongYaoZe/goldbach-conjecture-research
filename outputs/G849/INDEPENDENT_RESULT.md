# G849 INDEPENDENT RESULT — Selberg lambda-square reproduction before G805 comparison

**Status:** `proved_lemma` for the fixed-target classical upper-sieve envelope stated below, conditional only on the standard published Bombieri–Vinogradov theorem and the prime number theorem; **comparison with G805 deliberately not yet performed in this file**.  Goldbach remains OPEN.

## 0. Independence / chronology gate

This note is the pre-comparison deliverable required by `tasks/G849.md`.  It was written without opening `outputs/G805/RESULT.md` or `outputs/G805/TRACE.md`.  A broad repository keyword search performed earlier accidentally displayed the *target coefficient* `8(2-a-log(a-1))` in a parent-route summary; that coefficient was already printed in the G849 task packet, and no G805 proof/interface details were exposed or used.  I also inspected frozen G796 only as a contrast with the earlier baseline coefficient `4(2-a-log(a-1))`; the argument below is not its modified-linear-sieve/switching derivation.

At the dependency-status gate immediately before this write:

- `G805` existed, was read-only, and had hash `9b34fd26b5974cebfa2844b4dd8e41f0f75e23bddd23b3224680c4ccccad2355`, but its contents had not been opened;
- `G824` existed read-only/hash-valid, hash `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`, but was not read or used;
- `G830` had a RESULT file but no hash sidecar/read-only freeze at that gate, hence was not admissible and was not read or used.

The proof below uses a one-dimensional Selberg `lambda^2` upper sieve **on the already-prime q sequence**, plus ordinary Bombieri–Vinogradov to pay the Selberg remainder.  In particular it does not sieve `q` and `N-rq` simultaneously by a dimension-two sieve.

## 1. Physical count and the true bad region

Fix once and for all an adversarial sufficiently large even integer `N`, and fix

\[
1<a<2,\qquad \beta:=\frac{a-1}{a}.
\]

Use the physical bad-semiprime count

\[
B_a(N):=\#\{(p,r,q):N=p+rq,\ p,r,q\text{ prime},\ r\le q,\ r>q^{a-1}\}.
\tag{1.1}
\]

The smaller prime factor `r` is canonical, so every nonsquare semiprime complement is represented once.  For fixed `r`, the bad condition is

\[
q<r^{1/(a-1)},
\]

while positivity gives `q<N/r`.  Thus define

\[
Y_r:=\min\left(\frac Nr,\ r^{1/(a-1)}\right).
\tag{1.2}
\]

The two branches meet exactly at

\[
\frac Nr=r^{1/(a-1)}
\iff r=N^{(a-1)/a}=N^\beta.
\tag{1.3}
\]

Hence the physical bad count is bounded by two positive disjoint outer ranges:

\[
B_a(N)\le B_{<}+B_{\ge}+O(N^{o(1)}),
\tag{1.4}
\]

where

\[
B_<:=\sum_{\substack{r<N^\beta\\r\ {m prime}}}
\#\{q\le r^{1/(a-1)}:q,\ N-rq\ {m prime}\},
\tag{1.5}
\]

and

\[
B_\ge:=\sum_{\substack{N^\beta\le r\le N^{1/2}\\r\ {m prime}}}
\#\{q\le N/r:q,\ N-rq\ {m prime}\}.
\tag{1.6}
\]

Both are majorants because the physical lower restriction `q>=r` was dropped.  This loses no sign: after (1.4) all objects are nonnegative physical counts and no prior Möbius/kappa/root-number sign is recycled.

The exceptional cases `r|N`, `q|N`, `p=2`, and the diagonal `r=q` are treated in §6 and are lower order.  In the main sieve lemma below assume `(r,N)=1`, `r` odd.

## 2. A fixed-r Selberg upper-sieve lemma preserving q prime

### Lemma 2.1

Let `Y` tend to infinity through a range `Y>=N^eta` for some fixed `eta>0`, and let `r` be an odd prime with `(r,N)=1`.  Uniformly in the moving residue `N r^{-1}`, one has

\[
T_r(Y):=\#\{q\le Y:q\text{ prime},\ N-rq\text{ prime}\}
\le
\left(8+o(1)\right)
C(N)\frac{r-1}{r-2}\frac{Y}{\log^2Y},
\tag{2.1}
\]

where the project/Runbo-Li normalization is

\[
C(N)=
\prod_{\substack{\ell\mid N\\\ell>2}}\frac{\ell-1}{\ell-2}
\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right).
\tag{2.2}
\]

The `o(1)` is uniform for fixed `eta` and fixed `a`; it does not average over `N`.

### Proof

Let

\[
D:=Y^{1/2}(\log Y)^{-B},\qquad z:=D^{1/2}=Y^{1/4}(\log Y)^{-B/2},
\tag{2.3}
\]

with `B` chosen large after the desired logarithmic remainder saving.  Take as the base sequence **the primes q themselves**:

\[
\mathcal A_r(Y)=\{N-rq:q\le Y,\ q\text{ prime}\}.
\]

For squarefree odd `d` with `(d,Nr)=1`, the divisibility condition is one reduced residue class:

\[
d\mid N-rq\iff q\equiv N\bar r\pmod d,
\]

therefore

\[
|\mathcal A_{r,d}(Y)|
=\pi(Y;d,N\bar r)
=\frac{\operatorname{Li}(Y)}{\phi(d)}+R_r(Y;d).
\tag{2.4}
\]

Thus in Selberg's standard notation

\[
X=\operatorname{Li}(Y),\qquad \frac{\rho(d)}d=\frac1{\phi(d)},
\]

so for an admissible odd prime `ell`

\[
\rho(\ell)=\frac{\ell}{\ell-1},\qquad
h(\ell):=\frac{\rho(\ell)}{\ell-\rho(\ell)}=\frac1{\ell-2}.
\tag{2.5}
\]

Let `P=P_{N,r}(z)` be the product of odd primes `ell<z` with `ell\nmid Nr`, and set

\[
G_{N,r}(z):=\sum_{\substack{d<z\\d\mid P}}\mu(d)^2
\prod_{\ell\mid d}\frac1{\ell-2}.
\tag{2.6}
\]

The Selberg lambda-square inequality is elementary: for any real `lambda_d` with `lambda_1=1`, supported on squarefree `d|P`, `d<z`,

\[
1_{(m,P)=1}\le\left(\sum_{d\mid(m,P)}\lambda_d\right)^2.
\tag{2.7}
\]

Expanding (2.7), inserting (2.4), and minimizing the resulting positive quadratic main form gives Selberg's explicit optimal choice and

\[
S(\mathcal A_r,P,z)
\le \frac{X}{G_{N,r}(z)}
+
\sum_{k<z^2}3^{\omega(k)}\mu(k)^2|R_r(Y;k)|.
\tag{2.8}
\]

For completeness, the only properties of the optimizer needed for (2.8) are the standard exact diagonalization

\[
\min_{\lambda_1=1}
\sum_{d_1,d_2<z}\lambda_{d_1}\lambda_{d_2}
\frac{\rho([d_1,d_2])}{[d_1,d_2]}
=\frac1{G_{N,r}(z)},
\]

and `|lambda_d|<=1`; for a fixed squarefree `k`, at most `3^{omega(k)}` pairs `(d_1,d_2)` have `[d_1,d_2]=k`.  These statements follow directly from Selberg's Möbius inversion of the quadratic form; no lower-sieve sign is used.

#### 2.1 The main Selberg denominator and the singular factor

The Euler-factor identity

\[
\left(1+\frac1{\ell-2}\right)\left(1-\frac1\ell\right)
=\frac{(\ell-1)^2}{\ell(\ell-2)}
=\left(1-\frac1{(\ell-1)^2}\right)^{-1}
\tag{2.9}
\]

shows, by factoring one zeta pole (equivalently by an elementary absolutely-convergent convolution), that

\[
G_{N,r}(z)
\ge
\left(1-o(1)\right)
\frac{\log z}{2C(N)}\frac{r-2}{r-1}.
\tag{2.10}
\]

A few uniformity details matter.  Primes dividing `N` below `z` are omitted from `P` and are absorbed exactly by the factors `(ell-1)/(ell-2)` in `C(N)`.  Primes dividing `N` above `z` only enlarge the full `C(N)` relative to the truncated local product, so using the full `C(N)` in the upper bound is safe.  Likewise, if `r>=z`, inserting the harmless factor `(r-1)/(r-2)>1` only weakens the upper bound.  The error in the elementary convolution is `O(log log N/log z)=o(1)` whenever `z>=N^c` for fixed `c>0`, which is the only regime in which Lemma 2.1 is applied below.

Since `log z=(1/4+o(1))log Y`, (2.10) gives

\[
\frac{X}{G_{N,r}(z)}
\le
\left(8+o(1)\right)
C(N)\frac{r-1}{r-2}\frac{Y}{\log^2Y}.
\tag{2.11}
\]

This explains the constant `8`: one factor `2` is the reciprocal Selberg-density constant in `1/G`; another factor `4` is `log Y/log z` because the lambda-square remainder reaches moduli `z^2` and Bombieri--Vinogradov only supplies `D=Y^{1/2-o(1)}`.

#### 2.2 Remainder from ordinary Bombieri--Vinogradov

No weighted-Elliott--Halberstam or beyond-square-root theorem is needed.  Bombieri's published theorem gives, for every `A>0` and suitable `B=B(A)`, uniformly over reduced residue classes,

\[
\sum_{k\le Y^{1/2}/(\log Y)^B}
\max_{(b,k)=1}
\left|\pi(Y;k,b)-\frac{\operatorname{Li}(Y)}{\phi(k)}\right|
\ll_A \frac{Y}{(\log Y)^A}.
\tag{2.12}
\]

The theorem is commonly stated for `psi`; partial summation gives (2.12).  The divisor weight in (2.8) is paid without invoking a weighted BV theorem.  By Cauchy,

\[
\left(\sum_{k<D}3^{\omega(k)}\mu(k)^2|R_k|\right)^2
\le
\left(\sum_{k<D}\frac{9^{\omega(k)}\mu(k)^2}{k}\right)
\left(\sum_{k<D}k|R_k|^2\right).
\tag{2.13}
\]

The first factor is `<< (log D)^9` by its Euler product.  Trivially `k|R_k|<<Y log Y`, so the second factor is

\[
\ll Y\log Y\sum_{k<D}|R_k|.
\]

Using (2.12) with `A` arbitrarily large makes (2.13)

\[
\sum_{k<D}3^{\omega(k)}\mu(k)^2|R_k|
\ll_A \frac{Y}{(\log Y)^A}
\tag{2.14}
\]

after renaming `A`.  Thus it is `o(Y/log^2Y)`.

Finally, a prime `p=N-rq<z` is removed by the small-prime sieve rather than surviving it; there are at most `pi(z)=o(Y/log^2Y)` such `p` for fixed `r`.  Adding those back proves (2.1).  □

## 3. The below-threshold bad region is real but lower order

A frequent shortcut would incorrectly declare the bad region empty for `r<N^beta`.  It is not: there can be

\[
r\le q<r^{1/(a-1)}.
\]

We now show that its total contribution does not alter the main coefficient.

Put

\[
c:=\frac1{a-1}>1,\qquad R:=N^\beta.
\]

Choose any fixed `epsilon` with `0<epsilon<beta/2`.  For `r<=N^epsilon`, the completely trivial majorant gives

\[
\sum_{r\le N^\epsilon}\pi(r^c)
\ll N^{\epsilon(c+1)}
=o(N/\log^2N),
\tag{3.1}
\]

because `beta(c+1)=1` and `epsilon<beta`.

For `N^epsilon<r<R`, we may apply Lemma 2.1 with `Y=r^c`, since now `Y>=N^{epsilon c}`.  Therefore

\[
B_<
\ll_a
C(N)\sum_{\substack{r<R\\r\ {m prime}}}
\frac{r^c}{\log^2 r}.
\tag{3.2}
\]

The prime number theorem and partial summation give

\[
\sum_{\substack{r<R\\r\ {m prime}}}\frac{r^c}{\log^2r}
\ll_a \int_2^R\frac{x^c}{\log^3x}\,dx
\ll_a \frac{R^{c+1}}{\log^3R}.
\tag{3.3}
\]

But

\[
\beta(c+1)=\frac{a-1}{a}\left(1+\frac1{a-1}\right)=1,
\]

so `R^{c+1}=N`.  Hence

\[
\boxed{B_<\ll_a C(N)\frac{N}{\log^3N}}
=o\left(C(N)\frac N{\log^2N}\right).
\tag{3.4}
\]

This is the promised explicit repair of the true bad region below the nominal cutoff.

## 4. Main range and the coefficient integral

For `N^beta<=r<=N^{1/2}`, (1.3) implies

\[
N/r\le r^{1/(a-1)},
\]

so every `q<=N/r` satisfies the bad inequality after the harmless endpoint convention.  Apply Lemma 2.1 with `Y=N/r`:

\[
B_\ge
\le
(8+o(1))C(N)N
\sum_{\substack{N^\beta\le r\le N^{1/2}\\r\ {m prime}}}
\frac1{r\log^2(N/r)}
+o\left(C(N)\frac N{\log^2N}\right).
\tag{4.1}
\]

The local correction `(r-1)/(r-2)=1+O(1/r)` contributes only

\[
O\left(C(N)N\sum_{r\ge N^\beta}\frac1{r^2\log^2(N/r)}\right)
=o\left(C(N)\frac N{\log^2N}\right).
\tag{4.2}
\]

Using PNT/partial summation and writing `r=N^t`,

\[
\sum_{\substack{N^\beta\le r\le N^{1/2}\\r\ {m prime}}}
\frac1{r\log^2(N/r)}
=
\frac1{\log^2N}
\int_\beta^{1/2}\frac{dt}{t(1-t)^2}
+o\left(\frac1{\log^2N}\right).
\tag{4.3}
\]

Since

\[
\frac1{t(1-t)^2}=\frac1t+\frac1{1-t}+\frac1{(1-t)^2},
\]

an antiderivative is

\[
\log t-\log(1-t)+\frac1{1-t}.
\]

At `t=1/2` this is `2`.  At `beta=(a-1)/a`,

\[
\frac\beta{1-\beta}=a-1,\qquad \frac1{1-\beta}=a.
\]

Therefore

\[
\int_\beta^{1/2}\frac{dt}{t(1-t)^2}
=2-a-\log(a-1).
\tag{4.4}
\]

Combining (3.4), (4.1)--(4.4),

\[
\boxed{
B_a(N)
\le
\left(8\bigl(2-a-\log(a-1)\bigr)+o(1)\right)
C(N)\frac N{\log^2N}
}
\tag{4.5}
\]

for every fixed `1<a<2` and all sufficiently large fixed even `N`.

This coefficient was obtained before opening G805; comparison is intentionally deferred until this file is frozen and hashed.

## 5. Why a naive two-dimensional Selberg sieve is the wrong independent route

If one sieves both linear forms `q` and `N-rq` from an integer base sequence, the sieve has dimension two and pays the classical parity/sieve constant twice.  That gives a strictly weaker constant (the familiar dimension-two Goldbach/twin-prime upper envelope).  The present route instead **preserves q prime at the start**, so only `N-rq` is Selberg-sieved.  This is exactly why the coefficient in (4.5) is attainable with ordinary level `1/2` distribution.

No sign-changing physical coefficient is multiplied through the positive Selberg square.  The square is introduced only after the observable has already become the nonnegative physical bad count indexed by the canonical smaller prime `r`.

## 6. One-count and exceptional branches

1. **Canonical factor order.** `r=min(r,q)` is fixed in (1.1).  Dropping `q>=r` in (1.5)--(1.6) is a one-sided enlargement, not a second count of any physical representation.
2. **Square diagonal.** `r=q` yields at most `pi(sqrt N)=o(N/log^2N)` possible complements, hence no main coefficient.
3. **`r|N`.** Then `r|p=N-rq`; with `p` prime this forces `p=r`, hence `N=r(q+1)`.  There are at most divisor-many such exceptional states, `N^{o(1)}`.
4. **`q|N`.** Similarly `q|p`, so `p=q` and `N=q(r+1)`; again divisor-many.
5. **`p=2` or complement `1`.** These give at most divisor-many/O(1) states and are negligible.
6. **Prime `p<z`.** Already added back in Lemma 2.1 as `pi(z)=o(Y/log^2Y)` uniformly in the polynomial `Y` ranges used.
7. **Endpoint equality.** Replacing strict inequalities by half-open dyadic/logarithmic cells changes at most lower-dimensional endpoint sets and no main coefficient.
8. **Signs/chronology.** No Möbius/kappa/root-number sign from an earlier signed identity enters the argument.  Selberg's `lambda^2` positivity is used once on a physical nonnegative count and its sign is never reused afterward.

## 7. Primary-source audit used positively

### Bombieri--Vinogradov

Positive external input: Enrico Bombieri, *On the large sieve*, **Mathematika 12 (1965), 201--225**.  The primary paper's Theorem 5A gives the arbitrary-logarithmic-saving mean discrepancy up to `sqrt(x)/(log x)^B`, uniformly in reduced residue classes; partial summation converts its `psi` form to (2.12).  The publisher/MathNet bibliographic record was checked on 2026-09-01 and identifies the original 1965 Mathematika publication; no correction/withdrawal superseding this theorem was found.  A second primary research source checked locally is Yoichi Motohashi, *An induction principle for the generalization of Bombieri's prime number theorem* (1976), which explicitly takes Bombieri's theorem as the base distribution property and generalizes it.

Cached local primary-source hash:

- `sources/motohashi_1976_bombieri_generalization.pdf` — SHA-256 `c07db13f6ae4750e8fff4fb7122f2a44374669ca484cafd1151b4b3e370f096c`.

The direct Bombieri web PDF was also read from the MathNet full-text record; the local interrupted snapshot is not relied on for theorem text.

### Selberg lambda-square method

The lambda-square inequality, quadratic minimization, and Euler-factor calculation used in §2 were rederived explicitly above.  Historical primary provenance was checked directly against Atle Selberg, *The general sieve-method and its place in prime number theory*, Proc. ICM 1950, vol. 1, 286--292.  No later theorem is imported to obtain (2.8).

### Prime number theorem

Positive external input for (3.3) and (4.3): PNT.  Primary source checked directly: Atle Selberg, *An Elementary Proof of the Prime-Number Theorem*, **Annals of Mathematics 50 (1949), 305--313**, which states and proves `theta(x)/x -> 1`.  Ordinary partial summation gives the prime harmonic/Stieltjes formulas used here.  The Annals/JSTOR bibliographic record remains the 1949 article; no correction/withdrawal affecting PNT was identified.

### Current Li--Liu cross-check (not needed for the proof)

Jiamin Li--Jianya Liu, arXiv:2606.05224, is currently v2 dated 2026-08-08.  Its primary TeX was inspected only as a cross-check that the modern Goldbach literature states the standard linear sieve and weighted-BV level `1/2` in compatible normalization.  It is **not** needed as a positive theorem for (4.5).  Cached source hash:

- `sources/li_liu_2606.05224v2.tex` — SHA-256 `819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

## 8. Independent verdict before comparison

**PASS, at the pre-comparison level.**  A genuinely different classical route—one-dimensional Selberg `lambda^2` upper sieve on the prime-q base sequence plus ordinary Bombieri--Vinogradov—gives the fixed-target physical upper bound

\[
B_a(N)\le\left(8(2-a-\log(a-1))+o(1)\right)C(N)\frac N{\log^2N}.
\]

The below-threshold true-bad branch is not silently discarded; it is `O_a(C(N)N/log^3N)`.  The derivation is for every fixed sufficiently large even `N`, not almost all `N`.

This is an upper bound for a localized semiprime contaminant, not a proof of binary Goldbach.  **Goldbach remains OPEN.**
