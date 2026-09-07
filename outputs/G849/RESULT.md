# G849 RESULT — independent Selberg reproduction of the classical bad-semiprime coefficient

Date: 2026-09-01  
Target: one fixed adversarial sufficiently large even integer `N` throughout.  
Status: **PASS after independent pre-comparison freeze; coefficient reproduced exactly. Goldbach remains OPEN.**

## 1. Executive result

For fixed `1<a<2`, define the physical one-count bad-semiprime population

\[
B_a(N):=\#\{N=p+rq:\ p,r,q\text{ prime},\ r\le q,\ r>q^{a-1}\}.
\]

G849 independently derives, by a Selberg `lambda^2` upper-sieve route,

\[
\boxed{
B_a(N)\le
\left(8\bigl(2-a-\log(a-1)\bigr)+o_a(1)\right)
C(N)\frac{N}{(\log N)^2}
}
\tag{1.1}
\]

with

\[
C(N)=
\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
\prod_{\substack{\ell\mid N\\\ell>2}}\frac{\ell-1}{\ell-2}.
\tag{1.2}
\]

The derivation was frozen **before** opening G805.  Its pre-comparison file

`outputs/G849/INDEPENDENT_RESULT.md`

is read-only with SHA-256

`20adb76f979c3ea7049d4047e7b3356357c3800ada2e7bbfa32c8cec9bbfc43c`.

After that freeze, G805 was opened.  Its coefficient, bad-region split, local factor and integral agree exactly with (1.1).  Frozen hostile audit G846 independently classifies G805 as `REPAIR — coefficient survives unchanged`; strict-blind duplicate G845, after correcting its own provisional arithmetic error, also arrives at the same coefficient.  Thus the requested coefficient has strong multi-route robustness evidence.

G849 is **not** a proof of binary Goldbach.  It proves only a localized semiprime upper bound.  **Goldbach remains OPEN.**

## 2. Independence and dependency chronology

The G849 task packet itself stated the target coefficient `8(2-a-log(a-1))`.  Before the independent freeze, a broad repository keyword search excluding `outputs/G805/` accidentally displayed that same formula in a parent Route397 summary.  No G805 proof, decomposition or interface argument was opened or used before the freeze.  This exposure is logged rather than hidden.

Frozen G796 was read pre-freeze only as an older contrast: it had produced the different baseline coefficient `4(2-a-log(a-1))` via a modified-linear-sieve/switching route.  G849 deliberately did **not** reuse that proof.

At the explicit dependency gate before the independent write:

- G805 existed read-only/hash-valid, hash `9b34fd26b5974cebfa2844b4dd8e41f0f75e23bddd23b3224680c4ccccad2355`, but remained unopened;
- G824, unfinished at dispatch, had become read-only/hash-valid with hash `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`; it was not read or used;
- G830, unfinished at dispatch, had a RESULT file but no hash sidecar/read-only freeze at that gate; it was therefore inadmissible and was not read or used.

No later state of G830 is imported into G849 because the dependency gate had already passed.

## 3. Exact geometry of the true bad set

Put

\[
b:=a-1\in(0,1),\qquad
\beta:=\frac{b}{1+b}=\frac{a-1}{a},\qquad
R_0:=N^\beta.
\tag{3.1}
\]

For a physical bad triple, the inequalities

\[
r>q^b,\qquad p=N-rq>0
\]

give

\[
q<r^{1/b},\qquad q<N/r.
\tag{3.2}
\]

The two upper bounds meet at

\[
r^{1/b}=N/r
\iff r=R_0=N^\beta,
\tag{3.3}
\]

since `R_0^(1+1/b)=N`.  Thus the actual bad set has two branches:

\[
\begin{aligned}
B_<&:=\sum_{\substack{r<R_0\\r\text{ prime}}}
\#\{q<r^{1/b}:q,\ N-rq\text{ prime}\},\\
B_\ge&:=\sum_{\substack{R_0\le r\le N^{1/2}\\r\text{ prime}}}
\#\{q<N/r:q,\ N-rq\text{ prime}\}.
\end{aligned}
\tag{3.4}
\]

The physical condition `q>=r` has been dropped only to enlarge a nonnegative set.  Importantly, the region `r<R_0` is **not empty by logic**; it must be estimated rather than deleted.

## 4. Analytically different fixed-r Selberg sieve

Fix an odd prime `r` with `(r,N)=1` and a polynomial scale `Y`.  Keep `q` as an actual prime and sieve only the complementary value:

\[
\mathcal A_r(Y)=\{N-rq:q\le Y,\ q\text{ prime}\}.
\tag{4.1}
\]

For squarefree odd `d` with `(d,Nr)=1`,

\[
d\mid N-rq
\iff q\equiv N\bar r\pmod d,
\]

hence

\[
|\mathcal A_{r,d}(Y)|
=\pi(Y;d,N\bar r)
=\frac{\pi(Y)}{\phi(d)}+R_r(Y;d).
\tag{4.2}
\]

Using `pi(Y)` rather than `Li(Y)` is the exact normalization matching the standard Bombieri--Vinogradov remainder; PNT is applied only later.

For an admissible odd prime `ell`, Selberg's density is

\[
\frac{\rho(\ell)}\ell=\frac1{\ell-1},
\qquad
\rho(\ell)=\frac\ell{\ell-1}.
\tag{4.3}
\]

After Selberg's quadratic diagonalization,

\[
h(\ell):=\frac{\rho(\ell)}{\ell-\rho(\ell)}=\frac1{\ell-2}.
\tag{4.4}
\]

Let `P=P_{N,r}(z)` be the product of odd primes `ell<z` not dividing `Nr`, and define

\[
G_{N,r}(z)=
\sum_{\substack{d<z\\d\mid P}}
\mu(d)^2\prod_{\ell\mid d}\frac1{\ell-2}.
\tag{4.5}
\]

For real Selberg weights `lambda_d`, `lambda_1=1`, supported on squarefree divisors of `P`,

\[
1_{(m,P)=1}\le
\left(\sum_{d\mid(m,P)}\lambda_d\right)^2.
\tag{4.6}
\]

Expanding and minimizing the positive quadratic form gives

\[
S(\mathcal A_r,P,z)
\le
\frac{\pi(Y)}{G_{N,r}(z)}
+
\sum_{k<z^2}3^{\omega(k)}\mu(k)^2|R_r(Y;k)|.
\tag{4.7}
\]

This is the analytic point where G849 differs from G805: G849 works directly with Selberg's `lambda^2` quadratic denominator rather than importing the Rosser--Iwaniec upper function `F(2)`.

### 4.1 Uniform denominator and the singular series

The key local identity is exact:

\[
\left(1+\frac1{\ell-2}\right)
\left(1-\frac1\ell\right)
=
\left(1-\frac1{(\ell-1)^2}\right)^{-1}.
\tag{4.8}
\]

To make the dependence on the factorization of the adversarial `N` explicit, factor the Dirichlet series of the summand in (4.5) as a zeta function with primes dividing `2Nr` deleted times an Euler product whose local deviations are `1+O(ell^{-2})`.  The latter converges absolutely and uniformly.  For the deleted-zeta factor, inclusion-exclusion gives

\[
\sum_{\substack{n\le x\\(n,2Nr)=1}}\frac1n
=
\frac{\phi(2Nr)}{2Nr}\log x
+O\!\left(
\frac{\phi(2Nr)}{2Nr}\log\log(3N)
+\frac{\tau(2Nr)}x
\right).
\tag{4.9}
\]

Since every application below has `z>=N^{c_a}` after the very-small-r range is removed, (4.9) makes the relative error `o_a(1)`.  Combining (4.8)--(4.9) yields the uniform lower asymptotic

\[
G_{N,r}(z)
\ge
(1-o_a(1))
\frac{\log z}{2C(N)}\frac{r-2}{r-1}.
\tag{4.10}
\]

If `r>=z`, inserting `(r-2)/(r-1)<1` only weakens this lower bound and is safe.  Prime divisors of `N` above `z` likewise only enlarge the full `C(N)` used on the upper-bound side.

### 4.2 Paying the Selberg remainder with ordinary BV

Set

\[
D:=Y^{1/2}(\log Y)^{-B},
\qquad
z:=D^{1/2}=Y^{1/4}(\log Y)^{-B/2},
\tag{4.11}
\]

so `z^2=D` lies within Bombieri--Vinogradov level.  Classical Bombieri--Vinogradov supplies, for arbitrarily large fixed `A`,

\[
\sum_{k<D}
\max_{(c,k)=1}
\left|\pi(Y;k,c)-\frac{\pi(Y)}{\phi(k)}\right|
\ll_A\frac{Y}{(\log Y)^A}.
\tag{4.12}
\]

The moving residue `N r^{-1} mod k` is harmless because it lies inside the maximum over reduced residue classes.

The weight `3^{omega(k)}` in (4.7) does **not** require a weighted BV theorem.  By Cauchy,

\[
\left(
\sum_{k<D}3^{\omega(k)}\mu(k)^2|R_k|
\right)^2
\le
\left(
\sum_{k<D}\frac{9^{\omega(k)}\mu(k)^2}{k}
\right)
\left(
\sum_{k<D}k|R_k|^2
\right).
\tag{4.13}
\]

The first factor is `<< (log D)^9`; using the trivial bound `k|R_k|<<Y log Y` in the second and then (4.12), the whole remainder is `O_A(Y/log^A Y)` after renaming `A`.

From (4.10), `pi(Y)~Y/log Y`, and `log z=(1/4+o(1))log Y`, one obtains

\[
\boxed{
\#\{q\le Y:q,\ N-rq\text{ prime}\}
\le
(8+o_a(1))
C(N)\frac{r-1}{r-2}\frac{Y}{\log^2Y}.
}
\tag{4.14}
\]

The factor `8` is transparent in this Selberg formulation: reciprocal density contributes `2C(N)/log z`, while the level-`1/2` quadratic constraint forces `log z~(1/4)log Y`.

## 5. The true below-threshold bad branch is lower order

Write `c=1/b=1/(a-1)`.  Choose fixed `epsilon` with `0<epsilon<beta/2`.

For `r<=N^epsilon`, even dropping primality of `N-rq`,

\[
\sum_{r\le N^\epsilon}\pi(r^c)
\ll N^{\epsilon(c+1)+o(1)}
=o(N/\log^2N).
\tag{5.1}
\]

For `N^epsilon<r<R_0`, apply (4.14) with `Y=r^c`.  PNT and partial summation give

\[
\sum_{r<R_0\atop r\text{ prime}}
\frac{r^c}{\log^2r}
\ll_a
\int_2^{R_0}\frac{x^c}{\log^3x}\,dx
\ll_a
\frac{R_0^{c+1}}{\log^3R_0}.
\tag{5.2}
\]

But

\[
\beta(c+1)=1,
\tag{5.3}
\]

so `R_0^(c+1)=N`.  Hence

\[
\boxed{
B_<\ll_a C(N)\frac{N}{\log^3N}
=o_a\left(C(N)\frac N{\log^2N}\right).
}
\tag{5.4}
\]

This explicitly closes the gap between the true bad inequality and the nominal cutoff `r>=N^beta`.

## 6. Main range and exact coefficient

For `R_0<=r<=sqrt(N)`, positivity is the active upper restriction, so take `Y=N/r` in (4.14).  The correction `(r-1)/(r-2)=1+O(1/r)` is lower order after summation.  Thus

\[
B_\ge
\le
(8+o_a(1))C(N)N
\sum_{R_0\le r\le\sqrt N\atop r\text{ prime}}
\frac1{r\log^2(N/r)}
+o_a\left(C(N)\frac N{\log^2N}\right).
\tag{6.1}
\]

PNT/partial summation with `r=N^t` gives

\[
\sum_{R_0\le r\le\sqrt N\atop r\text{ prime}}
\frac1{r\log^2(N/r)}
=
\frac{1+o_a(1)}{\log^2N}
\int_\beta^{1/2}\frac{dt}{t(1-t)^2}.
\tag{6.2}
\]

Since

\[
\int\frac{dt}{t(1-t)^2}
=
\log\frac{t}{1-t}+\frac1{1-t},
\]

and `beta/(1-beta)=a-1`, `1/(1-beta)=a`,

\[
\int_\beta^{1/2}\frac{dt}{t(1-t)^2}
=2-a-\log(a-1).
\tag{6.3}
\]

Combining (5.4) and (6.1)--(6.3) proves (1.1).

## 7. Exceptional branches and one-count/sign chronology

- `r=min(r,q)` is canonical in the target definition, so every nonsquare semiprime complement is counted once.
- The enlargement dropping `q>=r` is made only after entering a nonnegative count; it cannot invalidate an upper bound.
- The diagonal `r=q` contributes at most `pi(sqrt N)=o(N/log^2N)` possible complements.
- If `r|N`, then `r|p=N-rq`; prime `p` forces `p=r`, so this gives at most divisor-many states.
- If `q|N`, similarly `p=q`; again divisor-many.
- Small prime values `p<z` omitted by the sieve are restored globally.  A fixed `p` fixes `N-p`, which has at most one canonical semiprime factorization; the total is `o(N/log^2N)`.
- `p=2`, the complement `1`, and exact zero/endpoints contribute only lower-order/O(1) states.
- No Möbius, kappa, root-number or lower-sieve sign is reused after a positive norm.  Selberg's square is introduced only after the target has become a physical nonnegative count.

## 8. Primary-source audit

The positive imported analytic theorem is the classical Bombieri--Vinogradov theorem, traced to E. Bombieri, *On the large sieve*, Mathematika **12** (1965), 201--225.  The primary MathNet/publisher record and full text were checked on 2026-09-01; the needed theorem is the square-root-level arbitrary-log-saving mean discrepancy with maximum over reduced residues.  No correction/withdrawal superseding this standard theorem was found.

A local primary research source, Y. Motohashi, *An induction principle for the generalization of Bombieri's prime number theorem* (1976), was also inspected as an independent historical source-chain check; cached SHA-256:

`c07db13f6ae4750e8fff4fb7122f2a44374669ca484cafd1151b4b3e370f096c`.

The Selberg `lambda^2` inequality and quadratic denominator used in §4 were rederived in G849.  Historical provenance was checked against A. Selberg, *The general sieve-method and its place in prime number theory*, Proc. ICM 1950, vol. 1, 286--292.

PNT is used in §§4--6; primary provenance was checked against A. Selberg, *An Elementary Proof of the Prime-Number Theorem*, Ann. of Math. **50** (1949), 305--313.

Jiamin Li--Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224v2 (2026-08-08), was inspected only as a current compatibility restatement of standard linear-sieve/BV conventions, not as a theorem needed for the independent proof.  Cached primary TeX SHA-256:

`819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

An attempted local download named `bombieri_1965_on_large_sieve.pdf` was interrupted and failed PDF integrity checks; it is **not evidence** and is removed from the final source packet.  The direct primary web copy, not that truncated local file, was the source actually read.

## 9. Post-freeze comparison

Only after `INDEPENDENT_RESULT.md` was frozen and hashed were G805 and later frozen hostile/duplicate results used for comparison.

### G805

G805 proves the same physical theorem with

\[
K_{\rm BV}(a)=8(2-a-\log(a-1)).
\]

Its route uses the standard one-dimensional upper linear sieve with `F(2)=e^gamma`; G849 instead obtains the identical constant from Selberg's explicit quadratic denominator.  Both independently find:

- the true split at `R_0=N^((a-1)/a)`;
- a lower-order below-threshold branch;
- the same local factor `C(N)(r-1)/(r-2)`;
- the kernel `1/[t(1-t)^2]`;
- the same final coefficient.

### G846 hostile audit

Frozen G846 returns

`REPAIR — THE G805 COEFFICIENT SURVIVES UNCHANGED`.

Its substantive repair is source-facing: G805's convenient linear-sieve citation should invoke Iwaniec's original `Omega_1` product condition rather than a stronger density-equality formulation whose uniformity in the deleted prime divisors of `N` is not immediate.  That repair does not alter the coefficient.

G849 does not depend on that convenient linear-sieve formulation: its Selberg denominator explicitly factors the deleted-prime dependence and obtains (4.10).  Thus the hostile repair strengthens rather than undermines the independent agreement.

### G845 strict-blind duplicate

Frozen G845 independently reconstructs the same classical prime-preserving BV architecture.  Its initial frozen provisional coefficient was wrong because of a lost `log X_r` factor; after post-freeze correction from first principles, it obtains exactly

\[
8(2-a-\log(a-1)).
\]

That independent error-and-repair history is useful robustness evidence because the corrected calculation converges to the same kernel rather than merely copying a target formula.

## 10. Numerical diagnostic

`CHECKER.py` verifies symbolically/numerically, as diagnostics only:

- `beta=(a-1)/a` and `beta(1+1/(a-1))=1`;
- `h(p)=1/(p-2)`;
- the Euler-factor identity (4.8);
- `int_beta^(1/2) dt/[t(1-t)^2]=2-a-log(a-1)`.

At the known crossing scale it reports

\[
8(2-a-\log(a-1))\approx1.9728
\]

near `a=1.880577423557...`.  The finite computation is not used as proof of the asymptotic theorem.

## 11. Claim ledger

- `proved_lemma`: the fixed-target physical bad-semiprime upper bound (1.1), using classical BV/PNT as literature inputs.
- `proved_lemma`: the true bad branch below `N^beta` is `O_a(C(N)N/log^3N)`.
- `proved_lemma`: direct Selberg local-density algebra and the coefficient integral.
- `literature`: Bombieri--Vinogradov and PNT.
- `finite_verified` diagnostic: checker identities and numerical sample.
- `comparison evidence`: exact agreement with G805; hostile G846 repair leaves the coefficient unchanged; G845 corrected strict-blind duplicate also agrees.
- `unused`: G824 and G830 are not positive inputs to G849.
- `open`: improvements beyond this classical coefficient toward `a=1`; binary Goldbach.

## 12. Final verdict

\[
\boxed{
\textbf{G849 PASS: independent Selberg reproduction confirms }
8(2-a-\log(a-1)).
}
\]

The agreement is nontrivial: G849 derives the constant through the Selberg `lambda^2` quadratic denominator, while G805 derives it through the standard linear upper-sieve function.  Both preserve fixed adversarial `N`, the physical canonical semiprime one-count, and the true below-threshold bad region.

**Goldbach remains OPEN.**
