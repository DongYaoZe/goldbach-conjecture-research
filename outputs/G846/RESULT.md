# G846 RESULT — hostile source/interface audit of G805

Date: 2026-09-01  
Target: one fixed adversarial sufficiently large even integer `N` throughout.  

## Executive verdict

\[
\boxed{\textbf{REPAIR — THE G805 COEFFICIENT SURVIVES UNCHANGED}}
\]

G805's main bad-semiprime upper bound is mathematically sound after one genuine source/interface repair and several minor precision repairs. The repaired theorem is:

> For every fixed `a in (1,2)`, with
> \[
> B_a(N)=\#\{N=p+rq:\ p,r,q\text{ prime},\ r\le q,\ r>q^{a-1}\},
> \]
> one has, for every sufficiently large fixed even `N`,
> \[
> \boxed{
> B_a(N)\le
> \left(8\bigl(2-a-\log(a-1)\bigr)+o_a(1)\right)
> C(N)\frac{N}{(\log N)^2},
> }
> \tag{G846.1}
> \]
> where
> \[
> C(N)=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
> \prod_{\substack{\ell\mid N\\\ell>2}}\frac{\ell-1}{\ell-2}.
> \]

The coefficient `8` is not altered by the audit. At `a=1.9`, the exact-rational interval checker proves

\[
1.64288412526261040982000784671450\ldots
<K_{\rm BV}(1.9)<1.642885<1.9728.
\tag{G846.2}
\]

The unique crossing with `1.9728=1233/625` is independently bracketed by

\[
\boxed{
1.88057742355<a_{\rm BV}<1.88057742356.
}
\tag{G846.3}
\]

Thus G805 remains a valid independent restricted-Goldbach coefficient theorem after repair. Goldbach remains OPEN.

---

## 1. Dependency and chronology gate

Read before the audit:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G846.md`, SHA-256 `ddbe01e7849be51737ec9bc2b662cdfea148a16fc78f7277aae43cd54ea5241f`;
- `tasks/G805.md`, SHA-256 `34cae0014709481f88d8edec2d435335e0d55f59263e4e2848a60ad84f95228b`;
- frozen `outputs/G805/RESULT.md`, SHA-256 `9b34fd26b5974cebfa2844b4dd8e41f0f75e23bddd23b3224680c4ccccad2355`;
- frozen `outputs/G805/TRACE.md`, SHA-256 `682afd6fa851d03e95be6c4a08ed2bf69a454f49c6724affc441cf24bf1f63cb`;
- current maintained frontier `synthesis/PARENT_ROUTE_405_wave34_partial_46of48_maintained_frontier.md`.

At the G846 dependency gate, G824 and G830 were still explicitly active in `CURRENT_FRONTIER.md`. They were not read and are not used positively or negatively here.

Frozen G806/G807 were read only as already-completed contextual audits after the G805 object was identified; no unfinished sibling is used as evidence.

---

## 2. The substantive repair: use Iwaniec's actual Omega_1 interface

G805 says that the fixed-`r` upper sieve is a standard dimension-one linear sieve and cites the Li--Liu current manuscript as a convenient source-facing statement. The mathematical idea is right, but the displayed Li--Liu standard-sieve lemma is not the clean theorem to invoke for this exact prime set.

For fixed prime `r` with `r not dividing N`, the sieve-prime set is

\[
\mathscr P_{N,r}=\{\ell>2:\ \ell\nmid Nr\}.
\]

For `ell in P_{N,r}` the local density is

\[
\frac{\omega(\ell)}{\ell}=\frac1{\ell-1},
\qquad
\omega(\ell)=\frac{\ell}{\ell-1}.
\tag{2.1}
\]

Li--Liu's displayed convenient version assumes the stronger-looking relation

\[
\sum_{z_1\le\ell<z_2\atop \ell\in\mathscr P}
\frac{\omega(\ell)}\ell
=
\log\frac{\log z_2}{\log z_1}+O(1/\log z_1).
\tag{2.2}
\]

If all primes dividing the adversarial `N` are deleted from `P`, (2.2) should not simply be asserted with an absolute uniform constant: the omitted reciprocal-prime mass depends on the factorization of `N`.

This does **not** break the sieve. Iwaniec's original Rosser--Iwaniec theorem in *A new form of the error term in the linear sieve*, Acta Arith. 37 (1980), uses the standard dimension-one product hypothesis `Omega_1`:

\[
\frac{V(z_1)}{V(z_2)}
\le
\frac{\log z_2}{\log z_1}
\left(1+\frac{K}{\log z_1}\right).
\tag{2.3}
\]

For the G805 set,

\[
\frac{V_{N,r}(z_1)}{V_{N,r}(z_2)}
=
\prod_{z_1\le\ell<z_2\atop \ell\nmid 2Nr}
\left(1-\frac1{\ell-1}\right)^{-1}.
\tag{2.4}
\]

Every reciprocal factor in (2.4) is greater than `1`. Deleting primes dividing `Nr` therefore only **decreases** this ratio. Hence (2.4) is bounded above by the corresponding full odd-prime product, for which the ordinary dimension-one Mertens estimate gives (2.3) with an absolute `K`.

So the correct source-facing repair is:

\[
\boxed{
\text{invoke Iwaniec's }\Omega_1\text{ product theorem, not the stronger displayed equality (2.2).}
}
\]

No coefficient changes. This is the reason the G846 verdict is `REPAIR` rather than unconditional `PASS`.

**Classification:** source/interface repair, non-blocking.

---

## 3. Exact fixed-`r` prime-preserving sieve

Fix a prime `r` with `r not dividing N`. For a real `X` in the relevant power ranges, define

\[
\mathcal A_r(X)=\{N-rq:\ q\le X,\ q\text{ prime}\},
\]

with the harmless convention that an endpoint `q=N/r` producing `0` is omitted. There is at most one such endpoint for a fixed `r`, and globally it is negligible.

For squarefree `d` supported on `P_{N,r}`,

\[
d\mid N-rq
\iff
q\equiv N\bar r\pmod d.
\]

Since `(N r,d)=1`, the residue `N bar r mod d` is reduced. Therefore

\[
|\mathcal A_{r,d}(X)|
=
\pi(X;d,N\bar r).
\tag{3.1}
\]

The cleanest exact sieve normalization is

\[
\mathfrak X=\pi(X),
\qquad
\frac{\omega(d)}d=\frac1{\varphi(d)},
\tag{3.2}
\]

so the remainder is exactly

\[
E_r(X;d)
=
\pi(X;d,N\bar r)-\frac{\pi(X)}{\varphi(d)}.
\tag{3.3}
\]

G805 wrote the main term using `Li(X)`. That gives the same asymptotic after the PNT, but (3.2)--(3.3) is the exact interface matching the Bombieri--Vinogradov form displayed in Li--Liu and avoids an unnecessary normalization conversion.

**Classification:** minor precision repair; no coefficient change.

---

## 4. Exact Bombieri--Vinogradov requirement and moving residue

The needed theorem is the classical level-`1/2` statement: for every `A>0`, there is `B=B(A)` such that

\[
\sum_{d\le X^{1/2}(\log X)^{-B}}
\max_{y\le X}
\max_{(c,d)=1}
\left|
\pi(y;d,c)-\frac{\pi(y)}{\varphi(d)}
\right|
\ll_A \frac{X}{(\log X)^A}.
\tag{4.1}
\]

Bombieri's 1965 large-sieve paper is the primary historical source; the current Li--Liu v2 manuscript reproduces the same fixed-residue-maximal interface in its introduction. Publisher records for Bombieri 1965 and Iwaniec 1980 remain current; no correction/withdrawal affecting these standard interfaces was found in the targeted status check.

The moving residue creates no problem because

\[
N\bar r\pmod d
\]

is one of the reduced residues already inside the **maximum over `c`** in (4.1). No constant depends on this residue or on `r`.

Take

\[
D=X^{1/2}(\log X)^{-B},
\qquad
z=D^{1/2},
\qquad
s=\frac{\log D}{\log z}=2.
\tag{4.2}
\]

The Rosser--Iwaniec remainder satisfies

\[
R_D
=\sum_{d<D\atop d\mid P(z)}|E_r(X;d)|
\le
\sum_{d<D}
\max_{(c,d)=1}|E(X;d,c)|
\ll_A\frac{X}{(\log X)^A}.
\tag{4.3}
\]

This is uniform over every admissible fixed `r`.

**Verdict:** PASS after the normalization repair in section 3.

---

## 5. Sieve dimension, local factors, and the coefficient 8

The local product is

\[
V_{N,r}(z)
=
\prod_{2<\ell<z\atop \ell\nmid Nr}
\left(1-\frac1{\ell-1}\right).
\tag{5.1}
\]

Using

\[
\frac{\ell-2}{\ell-1}
=\left(1-\frac1\ell\right)
\left(1-\frac1{(\ell-1)^2}\right)
\tag{5.2}
\]

and Mertens,

\[
V_{N,r}(z)
\le
\left(2e^{-\gamma}+o(1)\right)
\frac{C(N)}{\log z}
\frac{r-1}{r-2}.
\tag{5.3}
\]

If `r>=z`, the last factor is not actually incurred, so retaining it is a safe upper bound. Primes dividing `N` above `z` are likewise harmless because the full `C(N)` only enlarges the right side.

For the one-dimensional linear sieve,

\[
F(2)=e^\gamma.
\tag{5.4}
\]

Also

\[
\pi(X)\sim\frac{X}{\log X},
\qquad
\log z=\left(\frac14+o(1)\right)\log X.
\tag{5.5}
\]

Therefore

\[
\begin{aligned}
S(\mathcal A_r,\mathscr P_{N,r},z)
&\le
\pi(X)V_{N,r}(z)(F(2)+o(1))+R_D\\
&\le
\boxed{
(8+o(1))C(N)\frac{r-1}{r-2}
\frac{X}{(\log X)^2}
}+R_D.
\end{aligned}
\tag{5.6}
\]

The factor `8` is therefore source-legally re-derived:

- factor `2` from the odd-prime Mertens/singular-series product;
- factor `e^gamma` from `F(2)` cancels `e^-gamma`;
- factor `4` from `1/log z ~ 4/log X`.

There is no hidden factor of two from semiprime ordering.

**Verdict:** PASS.

---

## 6. Small-prime survivors and exceptional local branches

### 6.1 Small `p`

A target prime `p=N-rq` with `p>=z` lies in the sifted upper set. Values `p<z` can be stripped before applying the sieve and restored globally.

Across the physical target set, a fixed `p` fixes `N-p`. If `N-p=rq` is a semiprime, unique factorization gives at most one canonical pair `r<=q`. On both geometric branches,

\[
X\le N^{1/a+o(1)},
\qquad
z\le N^{1/(4a)+o(1)}.
\]

Hence the entire stripped population is at most

\[
\pi(N^{1/(4a)+o(1)})
=o(N/\log^2N).
\tag{6.1}
\]

G805's sentence that every `p<z` is automatically removed by the sieve is slightly too broad because primes deliberately omitted from `P_{N,r}` need not be removed. The global strip-and-restore argument above is the correct formulation and is even safer.

### 6.2 `r|N`

If prime `r|N`, then

\[
p=N-rq\equiv0\pmod r.
\]

For prime `p`, necessarily `p=r`; then `q` is fixed if it exists. Thus this branch contributes at most

\[
O(\omega(N))=o(N/\log^2N).
\tag{6.2}
\]

This also covers `r=2` because `N` is even.

### 6.3 Zero endpoint

If the enlarged condition `q<=N/r` includes the exact endpoint `rq=N`, then `p=0`, which is not a target representation. Removing this endpoint costs at most `O(1)` on a fixed factorization and does not affect the coefficient.

**Verdict:** PASS with minor wording repairs.

---

## 7. The true bad region below the nominal cutoff

Put

\[
b=a-1,
\qquad
\beta=\frac{b}{1+b}=\frac{a-1}{a},
\qquad
R_0=N^\beta.
\tag{7.1}
\]

The bad inequality and positivity give

\[
q<r^{1/b},
\qquad
q<N/r.
\tag{7.2}
\]

The two bounds cross exactly at `r=R0` because

\[
R_0^{1+1/b}=N.
\tag{7.3}
\]

Thus the true target is split into

1. `r<=R0`, where `q<r^(1/b)`;
2. `R0<r<=sqrt(N)`, where `q<N/r`.

This is a genuine strength of G805: the simplified condition `r>=N^beta` is not literally equivalent to the original bad inequality, and the omitted lower branch must be proved negligible.

Choose `eta=beta/2`.

For `r<=N^eta`, even dropping primality of `p`,

\[
\sum_{r\le N^\eta\atop r\text{ prime}}\pi(r^{1/b})
\le N^{\eta(1+1/b)+o(1)}
=N^{1/2+o(1)}.
\tag{7.4}
\]

For `N^eta<r<=R0`, apply (5.6) with `X_r=r^(1/b)`. PNT/partial summation yields

\[
\sum_{N^\eta<r\le R_0\atop r\text{ prime}}
\frac{r^{1/b}}{(\log r^{1/b})^2}
\ll_a \frac{N}{(\log N)^3}.
\tag{7.5}
\]

The summed BV remainder is

\[
\sum_r \frac{r^{1/b}}{\log^A(r^{1/b})}
\ll_a \frac{N}{\log^{A+1}N}.
\tag{7.6}
\]

Consequently

\[
\boxed{
B_a^{(<R_0)}(N)
=o_a\left(C(N)\frac{N}{\log^2N}\right).
}
\tag{7.7}
\]

**Verdict:** PASS.

---

## 8. Main branch, summation over `r`, and the exact coefficient integral

For `R_0<r<=sqrt N`, put

\[
X_r=N/r.
\]

Dropping `q>=r` only enlarges a nonnegative count. Summing (5.6) gives

\[
B_a^{(\ge R_0)}(N)
\le
(8+o_a(1))C(N)N
\sum_{R_0<r\le\sqrt N\atop r\text{ prime}}
\frac1{r(\log(N/r))^2}
+o_a\left(C(N)\frac{N}{\log^2N}\right).
\tag{8.1}
\]

The correction `(r-1)/(r-2)-1` is lower order because `r>=N^beta`.

For the BV errors, the important point is that applying the uniform theorem separately for each `r` does **not** create a factor `pi(sqrt N)`: the error carries `X_r=N/r`, so

\[
\sum_{N^\beta<r\le N^{1/2}\atop r\text{ prime}}
\frac{X_r}{\log^A X_r}
\ll_a
\frac{N}{\log^A N}
\sum_{N^\beta<r\le N^{1/2}\atop r\text{ prime}}\frac1r
\ll_a \frac{N}{\log^A N}.
\tag{8.2}
\]

The prime harmonic sum over two fixed powers of `N` is `O_a(1)`.

Now write `r=N^t`. PNT/partial summation gives

\[
\sum_{R_0<r\le\sqrt N\atop r\text{ prime}}
\frac1{r(\log(N/r))^2}
=
\frac{1+o_a(1)}{(\log N)^2}
\int_\beta^{1/2}\frac{dt}{t(1-t)^2}.
\tag{8.3}
\]

Since

\[
\int\frac{dt}{t(1-t)^2}
=
\log\frac{t}{1-t}+\frac1{1-t},
\]

and

\[
\frac\beta{1-\beta}=a-1,
\qquad
\frac1{1-\beta}=a,
\]

we get

\[
\boxed{
\int_\beta^{1/2}\frac{dt}{t(1-t)^2}
=2-a-\log(a-1).
}
\tag{8.4}
\]

Combining (7.7) and (8.1)--(8.4) proves (G846.1).

**Verdict:** PASS.

---

## 9. One-count, signs, and positivity chronology

- The physical bad set is oriented canonically by `r<=q`; each semiprime complement has one unordered prime factorization.
- Dropping `q>=r` occurs only after embedding the target into a larger **positive** count. It cannot create an invalid upper bound.
- The square case `r=q` is counted once.
- `r|N`, small `p`, and the zero endpoint are separately negligible.
- No Möbius, kappa, root-number, Buchstab, or other negative sign is used in this route after positivity. G805 is a direct upper-sieve count, not a signed surrogate.
- The BV absolute-value remainder is used exactly once and no phase/sign is recycled afterward.

**Verdict:** PASS.

---

## 10. Uniformity of all `o(1)` terms

G805 writes plain `o(1)`. The precise statement is:

\[
\boxed{o_a(1)\text{ for each fixed }a\in(1,2),}
\]

uniformly over the summation variables `r`, sieve moduli `d`, and the fixed adversarial residue induced by `N`.

Indeed, on the power-sized part of the lower branch,

\[
X_r=r^{1/b}\ge N^{1/(2a)},
\]

while on the main branch

\[
N^{1/2}\le X_r\le N^{1/a}.
\]

Thus every Mertens, PNT, linear-sieve, and BV logarithmic error is uniform in `r` with constants depending only on the fixed `a` and chosen error exponent. The very-small-`r` region was removed before these asymptotics are invoked.

Uniformity can also be made simultaneous for `a` in any compact subinterval of `(1,2)`. No claim of uniformity as `a->1+` is needed for G805 or the `a=1.9` corollary.

**Classification:** notation repair, non-blocking.

---

## 11. Rigorous coefficient certificate

`outputs/G846/checker.py` uses exact rational arithmetic and the identity

\[
-\log x
=2\sum_{n\ge0}\frac{y^{2n+1}}{2n+1},
\qquad
y=\frac{1-x}{1+x},
\tag{11.1}
\]

with an explicit positive geometric tail bound. No floating-point sign is used for the decisive inequalities.

At `a=19/10` it certifies (G846.2). It also independently proves

\[
K_{\rm BV}(1.88057742355)-1.9728>1.2627331954\times10^{-10},
\]

and

\[
K_{\rm BV}(1.88057742356)-1.9728<-4.4576159286\times10^{-11}.
\]

Since

\[
K'_{\rm BV}(a)
=-8\left(1+\frac1{a-1}\right)<0,
\]

this proves the unique bracket (G846.3).

The checker also verifies on 8192 finite omission patterns the elementary monotonicity behind the `Omega_1` repair. That finite check is diagnostic; the proof is the factorwise inequality in section 2.

**Classification:** exact coefficient algebra is `proved_lemma`; finite script is diagnostic/certificate support.

---

## 12. Source/status disposition

Positive source-facing facts used in G846:

1. **H. Iwaniec**, *A new form of the error term in the linear sieve*, Acta Arithmetica 37 (1980), 307--320, DOI `10.4064/aa-37-1-307-320`. The primary theorem uses the `Omega_1` product condition needed in section 2. The current IMPAN record remains live.
2. **E. Bombieri**, *On the large sieve*, Mathematika 12 (1965), 201--225, DOI `10.1112/S0025579300005313`. This is the primary Bombieri source underlying the classical level-`1/2` theorem. Current publisher records remain live.
3. **Jiamin Li--Jianya Liu**, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224v2. Local source `outputs/G763/sources/1+1.9v2.tex`, SHA-256 `819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`, was read directly for its displayed BV and linear-sieve formulations. It is used as a current comparison/restatement, not as the primary historical source for Iwaniec/Bombieri.
4. **Runbo Li**, published Theorem 1.1 (`1.9728`) is needed only for the post-G805 restricted-Goldbach corollary, not for proving (G846.1). G806 already hostile-audits that published theorem and records a numerical-certification caveat; G846 does not silently upgrade its decimal constant beyond `literature` status.

No targeted correction, erratum, or withdrawal affecting items 1--3 was found as of the audit date.

---

## 13. Line-by-line disposition of the G805 claims

| G805 component | G846 disposition |
|---|---|
| true bad-set split at `R0=N^((a-1)/a)` | **PASS** |
| fixed-`r` congruence `q=N r^{-1} mod d` | **PASS** |
| moving residue uniformity | **PASS** via BV max over reduced residues |
| standard linear sieve as cited through Li--Liu equality hypothesis | **REPAIR**: use Iwaniec `Omega_1` product theorem |
| sieve mass written with `Li(X)` | **REPAIR, cosmetic**: take exact mass `pi(X)`; coefficient unchanged |
| `F(2)=e^gamma` | **PASS** |
| singular-series/local factor `C(N)(r-1)/(r-2)` | **PASS** |
| coefficient `8` | **PASS, re-derived** |
| small-prime correction | **PASS after global strip wording repair** |
| `r|N` branch | **PASS** |
| exact `q=N/r` zero endpoint | **minor omitted endpoint; negligible** |
| lower branch `r<R0` is coefficient-negligible | **PASS** |
| summing separate BV errors over `r` | **PASS**; `X_r` weight prevents a cardinality loss |
| main coefficient integral | **PASS** |
| one-count / square case | **PASS** |
| sign chronology | **PASS** |
| plain `o(1)` | **REPAIR notation to `o_a(1)`** |
| threshold `a_BV` | **PASS, independently interval-certified** |

---

## 14. Final status

G805 is **not** rejected. Its central theorem survives hostile replay with exactly the same coefficient:

\[
\boxed{
K_{\rm BV}(a)=8\bigl(2-a-\log(a-1)\bigr).
}
\]

The important repair is conceptual and source-facing: because the sieve prime set depends on the factorization of the fixed adversarial target `N`, one should invoke the original Rosser--Iwaniec `Omega_1` product formulation rather than a stronger convenient density-equality formulation. Once that is done, deleted local primes only help the required upper product bound, and all remaining G805 steps close with uniform fixed-`a` errors.

Therefore the maintained restricted-Goldbach axis may continue to treat

\[
\boxed{1.88057742355<a_{\rm BV}<1.88057742356}
\]

as the hostilely re-audited threshold of the independent BV/linear-sieve bad-count architecture, while retaining Runbo Li's `1.9728` theorem at `literature` status per G806.

\[
\boxed{\textbf{G805: REPAIR AND ACCEPT. Goldbach remains OPEN.}}
\]
