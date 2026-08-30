# G137 RESULT — quotient-prime semiprime survivor theorem audit

**Status:** `[audited_no_closure / exact_interface_failure]`  
**Date:** 2026-08-29  
**Durable task:** `goldbach-g137-260829`  
**Fresh Goal session:** `s_294ff0ce44e46ee0a8e3bb8b`

## Executive verdict

The specialization to a genuine semiprime

\[
N=n+pq,
\qquad n,p,q\ \text{prime},
\qquad p\asymp N^\rho,
\qquad q\asymp N^{1-\rho},
\qquad 0<\rho\le\frac13,
\]

does simplify the broader rough-Möbius obstruction: the quotient is now just one prime. It still does **not** fit any of the audited fixed-target Titchmarsh, prime-in-arithmetic-progressions, dispersion, Chen/Wu/Runbo, or current prime-product theorem interfaces strongly enough to control the required signed `p`-average.

The first exact failure is not an exponent shortage. It is the extra **prime-quotient selector**. Writing `n=N-pq`, the needed dyadic shell is

\[
\boxed{
A_N(P;W)=
\sum_{\substack{p\sim P\\p\in\mathbb P}}
\sum_{\substack{n<N\\ n\equiv N\ (p)}}
\Lambda(n)
\mathbf 1_{\mathbb P}\!\left(\frac{N-n}{p}\right)
W\!\left(\frac{N-n}{N}\right),
}
\tag{1}
\]

with `P=N^rho`. Existing AP/Titchmarsh theorems can average `Lambda(n)` in `n≡N (mod p)`; Assing–Blomer–Li can even handle the fixed-target divisor average `Lambda(n)tau(N-n)` with arbitrary logarithmic saving. But none of those statements retains the modulus `p` **and simultaneously tests that its quotient `(N-n)/p` is prime**. Dropping the boxed prime indicator changes the mathematical object.

This exact dependency failure persists in all three requested bands. The Wu/Runbo semiprime certificate has exact main-scale weights

\[
\boxed{
w(\rho)=0,1,2,3,4
}
\]

on the consecutive intervals

\[
(0,1/11.49),\quad
[1/11.49,1/6.18),\quad
[1/6.18,g),\quad
[g,1/3),\quad
[1/3,1/2],
\qquad g=\frac12-\frac3{11.49}.
\]

Consequently:

| `rho` band | exact Wu/Runbo semiprime weight | G137 verdict |
|---|---:|---|
| `0<rho<1/11.49` | `0` | certificate is literally blind; quotient-prime shell remains uncontrolled |
| `rho≈1/10` | `1` | Maynard's `x^(1/10)` is a modulus-factor scale, not this prime quotient interface |
| `rho=1/6` | `2` | clean `p~N^(1/6), q~N^(5/6)` survivor remains; AP level is not the bottleneck |

No legal fixed-`N` signed closure was found.

---

## 1. Exact signed observable

For the semiprime cell selected in the parent reduction, the centered point coefficient is

\[
E_N(pq)=\mathfrak S(N)-\log p+o(1).
\tag{2}
\]

Since uniformly `S(N)=O(log log N)`, for any fixed `rho>0` and `p\asymp N^rho`,

\[
E_N(pq)=-(\rho+o(1))\log N<0.
\tag{3}
\]

With a smooth main-scale localization `W`, define `(1)` and

\[
T_N(P;W)
:=\sum_{\substack{p\sim P,\ q\in\mathbb P}}
\Lambda(N-pq)W(pq/N)
\bigl(\mathfrak S(N)-\log p+o(1)\bigr).
\tag{4}
\]

On a multiplicative dyadic shell, `log p=log P+O(1)`, hence

\[
\boxed{
T_N(P;W)
=(\mathfrak S(N)-\log P)A_N(P;W)
+O(A_N(P;W))+o(\log N\,A_N(P;W)).
}
\tag{5}
\]

Thus the desired “signed `p`-average” is not secretly oscillatory inside one shell. A genuine asymptotic for `A_N(P;W)` would determine a genuinely negative main contribution there. The challenge is obtaining that fixed-target prime-product shell theorem and then coupling it to compensating sectors before taking one-sided absolute bounds.

---

## 2. Why Assing–Blomer–Li is the strongest Titchmarsh near-hit

Assing–Blomer–Li, *Uniform Titchmarsh divisor problems* (arXiv:2005.13915), prove a completely uniform formula for

\[
\sum_{Y<n\le X}\Lambda(n)\tau(\sigma n+f)
\]

with error `O_A(X(log X)^(-A))`. In the dual case `sigma=-1`, `f=N`, this directly covers the fixed-adversarial-target geometry `tau(N-n)`.

This kills one tempting but wrong diagnosis: **the fixed target `N` is not itself beyond current Titchmarsh technology.**

Opening the divisor function gives

\[
\tau(N-n)=\sum_{d\mid N-n}1,
\]

so the theorem averages the prime `n` over congruences `n≡N (mod d)`. G137 instead requires a prime divisor `d=p` in a specified dyadic interval **and**

\[
\frac{N-n}{p}\in\mathbb P.
\]

That last indicator depends jointly on `n` and `p` and is absent from the ABL theorem, its prime-AP theorem, and its separated Type-II propositions. Therefore ABL proves an extremely strong theorem for the wrong observable; it does not prove `(1)`.

---

## 3. The square-root barrier is a red herring for this child

Every G137 small factor satisfies `p<=N^(1/3)`. Even classical Bombieri–Vinogradov already averages the *first* prime `n` in AP to such moduli. Therefore the main modern beyond-square-root advances—Bombieri–Friedlander–Iwaniec, Maynard, Lichtman, Runbo Li, and related factorable-modulus theorems—cannot be the first missing step here.

What they control schematically is

\[
\sum_d \lambda_d
\left(
\sum_{n\equiv a\ (d)}\Lambda(n)-\text{main term}
\right)
\tag{6}
\]

under various fixed-residue, factorability, bilinear/trilinear, or Siegel–Walfisz hypotheses. G137 needs

\[
\sum_{p\sim P}
\sum_{n\equiv N\ (p)}\Lambda(n)
\underbrace{\mathbf1_{\mathbb P}((N-n)/p)}_{\text{not a coefficient of }p\text{ alone or }n\text{ alone}}.
\tag{7}
\]

Even granting perfect equidistribution for the progression part of `(7)` does not estimate the second prime condition. This is the first exact theorem-interface failure.

---

## 4. The three requested exponent bands

Let

\[
a=\frac1{11.49}=0.0870322019\ldots,
\qquad
b=\frac1{6.18}=0.1618122977\ldots,
\qquad
g=\frac12-3a=0.2389033943\ldots.
\]

The source-level reconstruction of Wu's Lemma 2.2, used by Runbo Li's current Chen certificate, gives for a main-scale semiprime with smaller factor exponent `rho`:

\[
w(\rho)=
\begin{cases}
0,&0<\rho<a,\\
1,&a\le\rho<b,\\
2,&b\le\rho<g,\\
3,&g\le\rho<1/3,\\
4,&1/3\le\rho\le1/2.
\end{cases}
\tag{8}
\]

### 4.1 `0<rho<1/11.49`

This is the sharpest negative result. The Wu/Runbo semiprime certificate assigns **exact weight zero**. Hence the modern Chen lower certificate contains no point mass from this entire power-sized small-factor band. ABL or ordinary AP distribution still sees divisors/congruences if the quotient is unrestricted, but no audited theorem restores the condition that the quotient itself is prime.

Wright's 2026 unbalanced-convolution result has one favorable short-factor range up to `X^(7/90-epsilon)=X^(0.07777...-epsilon)`, so even as a counterfactual it touches only a strict subband. More importantly, its coefficients are separated; it still does not accept `1_P((N-n)/p)`.

### 4.2 `rho` near `1/10`

Here the exact Wu/Runbo semiprime weight is `1`.

Maynard's prominent `x^(1/10)` scale does **not** close this shell. In *Primes in arithmetic progressions to large moduli III*, that `1/10` is a conveniently sized factor of a modulus near `x^(1/2+delta)` used to obtain uniform residue-class distribution. In G137, `p=N^(1/10)` is a selected prime factor of the complement `N-n=pq`, with `q` required to remain prime. The equal exponent is a numerical coincidence, not a theorem-interface identification.

Runbo Li's 2026 Harman-sieve refinements likewise construct prime majorants/minorants enjoying AP mean-value theorems for structured bilinear/trilinear moduli; they do not produce the fixed-`N` dyadic count `(1)`.

### 4.3 `rho=1/6`

Here `b<1/6<g`, so the exact Wu/Runbo weight is `2`. This is the explicit parent survivor

\[
p\asymp N^{1/6},\qquad q\asymp N^{5/6},
\qquad E_N(pq)=\mathfrak S(N)-\log p<0.
\]

The modulus `p=N^(1/6)` is comfortably below the square-root barrier, so more AP level does not address the first failure. Wright's representative direct short-factor thresholds `7/90≈0.07778` and `101/630≈0.16032` are below `1/6` in the corresponding regimes anyway. No audited theorem gives the required prime-quotient dyadic moment.

---

## 5. Current direct prime-plus-prime-product theorem does not remove the survivor

Jiamin Li and Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture* (arXiv:2606.05224, 2026), prove unconditionally that every sufficiently large even `N` can be written

\[
N=p+rq,
\qquad r=1\ \text{or prime},
\qquad r\le q^{0.9},
\]

with `p,q` prime.

This is a genuine fixed-target, genuine prime-plus-prime-product advance. It is still an existence/weighted-sieve statement rather than a dyadic distribution theorem in `r`. In the G137 main-scale relation `r=N^rho`, `q=N^{1-rho+o(1)}` its constraint is simply

\[
\rho\le\frac9{19}\approx0.47368.
\]

Therefore **all** requested G137 bands—including `rho<1/11.49`, `rho≈1/10`, and `rho=1/6`—remain admissible. The theorem neither suppresses them nor provides a first logarithmic moment in `r`; it cannot be multiplied by `S(N)-log r` to give `(4)`.

---

## 6. Other audited theorem families

| family/source | strongest relevant feature | exact G137 mismatch |
|---|---|---|
| BFI/FI 1986 | beyond-root prime AP mean values with structured/factorable weights | progression only; quotient primality absent; overkill since `p<=N^(1/3)` |
| Mikawa 2001 | least prime for almost all moduli; source of Harman-style prime minorants | almost-all-moduli / fixed-small-residue result, not fixed-`N` `n+pq` shell |
| Maynard 2020 | uniform residue classes beyond root for conveniently factorable moduli, including `x^(1/10)` geometry | `1/10` belongs to modulus factorization, not selected prime quotient |
| Lichtman 2023/24 | level `66/107` with triply well-factorable weights; improved Goldbach upper bound | upper/count/AP observable, no selected `p` prime quotient moment |
| Runbo Li 2026 AP/Harman | prime majorants/minorants; bilinear moduli to `9/17`, trilinear to `17/32` | structured AP mean value, not `(1)` |
| Wright 2026 | unbalanced product convolution dispersion with separated coefficients | `1_P((N-n)/p)` is modulus-dependent, not a separated sequence |
| Wu / Runbo Chen | strong fixed-target `P2` lower certificate; current constant `1.9728` | aggregate one-sided certificate, not signed dyadic small-factor moment; weight `0` in first band |
| Li–Liu 2026 | every fixed large even `N` has `p+rq`, `r<=q^.9` | existence only; all bad G137 exponents remain allowed |
| ternary-prime theorems | strong fixed-target results for `p1+p2+p3` | additive third prime is not the multiplicative product `pq` |

The table's point is structural: none fails merely because a numerical exponent is slightly too small. The first non-removable mismatch is the quotient-prime selector `(7)`.

---

## 7. Logarithmic main-term / budget audit

For fixed odd `p` not dividing `N`, the two prime forms in the residual variable are `q` and `N-pq`. Their standard local singular factor is

\[
\mathfrak S_p(N)
=\mathfrak S(N)\frac{p-1}{p-2}
=(1+o(1))\mathfrak S(N).
\tag{9}
\]

A standard positive two-linear-form upper sieve on one multiplicative shell has natural scale

\[
A_N(P;W)\ll_{\rho,W}
\frac{\mathfrak S(N)N}{\log P\,\log(N/P)}
\tag{10}
\]

(up to the usual fixed sieve constant/local normalization). Multiplying by the derivative weight `log p\asymp rho logN` yields only

\[
|T_N(P;W)|\ \text{via termwise positivity}\ \ll_{\rho,W}
\frac{\mathfrak S(N)N}{\log N}.
\tag{11}
\]

This is precisely the wrong uniform scale for the parent reserve. Along the primorial extremizers from Route010,

\[
\mathfrak S(N)\sim e^\gamma\log\log N,
\]

whereas the available reserve is only

\[
(e^\gamma+o(1))\frac{N}{\log N}.
\]

So even one termwise positive shell can lose a `log log N` factor. Across a fixed `rho` interval there are `Theta(log N)` multiplicative dyadic shells, so a shell-by-shell positive majorant loses still more. The necessary gain must come from a genuine signed/nonlocal coupling, not from improving the numerical AP level while keeping the same positive decomposition.

Equation `(10)` is used here as the standard upper-sieve scale, not as an asserted asymptotic for the actual prime-pair shell.

---

## 8. Strongest legal result obtained by this audit

The audit does **not** produce a new closure constant for the signed G137 packet. Its strongest legal positive conclusions are instead:

1. **Fixed target is not the obstruction.** ABL gives a completely uniform dual Titchmarsh divisor asymptotic for `Lambda(n)tau(N-n)` with arbitrary logarithmic saving.
2. **The first AP prime is not the obstruction in the requested bands.** The selected modulus `p<=N^(1/3)` is already below the classical BV square-root range.
3. **The quotient being prime is the first exact missing interface.** Existing AP/Titchmarsh theorems do not estimate `(1)` while retaining the dyadic selected factor.
4. **Modern direct prime-product existence is not enough.** `(1+1.9)` is compatible with every requested bad exponent and gives no dyadic/logarithmic moment.
5. **Positive termwise upper sieve has the wrong global normalization.** It retains the full `S(N)` local factor and cannot fit the sharp Route010 reserve uniformly on primorial targets.

---

## 9. Minimal new theorem that would materially advance this branch

A natural missing input is a fixed-target dyadic prime-product Goldbach theorem, uniformly in every sufficiently large even `N`, of the schematic form

\[
\boxed{
A_N(N^\rho;W)
=\mathcal M_N(\rho;W)
+O_A\!\left(\frac{N}{(\log N)^A}\right)
}
\tag{12}
\]

for the required `rho` bands, with an explicit singular main term and enough uniformity in `rho` to Stieltjes-sum against `log p`.

But `(12)` alone would reveal the negative shell rather than close Goldbach: by `(5)`, its main term is multiplied by `-(rho+o(1))log N`. A full parent-route closure would still require a **signed cross-sector identity/estimate** that couples this negative semiprime mass to positive `Omega`/Buchstab cells before one-sided absolute values destroy cancellation, with constants small enough to fit the Route010 reserve.

An even more directly useful new statement would therefore bound the exact combined signed packet rather than each prime-product cell separately.

---

## 10. Primary-source provenance checked

1. Jie Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. **131** (2008), 367–387; arXiv:0709.3764. Relevant: Lemma 2.2 and the underlying weighted certificate.
2. Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, *Mathematical Reports* **28** (2026), 39–61; DOI 10.59277/mrar.2026.28.78.1.2.39. Current `D_{1,2}` lower constant `1.9728` and thresholds `1/11.49`, `1/6.18`.
3. E. Bombieri, J. B. Friedlander, H. Iwaniec, *Primes in arithmetic progressions to large moduli*, *Acta Mathematica* **156** (1986), 203–251; DOI 10.1007/BF02399204.
4. Hiroshi Mikawa, *On primes in arithmetic progressions*, *Tsukuba Journal of Mathematics* **25** (2001), 121–153; DOI 10.21099/tkbjm/1496164216.
5. James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250.
6. E. Assing, V. Blomer, J. Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915. Relevant: Theorem `thm-a`, `PrimeAp`, Type-II propositions.
7. Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.
8. Runbo Li, *Primes in arithmetic progressions to large moduli and refinements of Harman's sieve*, arXiv:2602.20917 (2026).
9. Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177 (2026).
10. Jiamin Li, Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224 (2026).

Primary material was checked locally where cached source/TeX/PDF existed, and current 2026 arXiv/source records were cross-checked on 2026-08-29. Almost-all statements were not promoted to fixed-`N` conclusions.

---

## Final classification

- Exact semiprime coefficient `S(N)-log p`: **survives / negative in every fixed `rho>0` shell**.
- `rho<1/11.49`: **Wu/Runbo weight 0**.
- `rho≈1/10`: **Wu/Runbo weight 1; Maynard `1/10` match is interface-invalid**.
- `rho=1/6`: **Wu/Runbo weight 2; survivor remains**.
- ABL dual Titchmarsh theorem: **fixed-target yes, prime-quotient selector no**.
- BFI/FI/Maynard/Lichtman/Runbo/Wright AP technology: **does not supply the coupled quotient-prime dyadic moment**.
- Li–Liu `(1+1.9)`: **fixed-target prime-product existence, but no dyadic/logarithmic moment and no exclusion of the bad bands**.
- Standard positive upper sieve: **wrong `S(N)`-weighted reserve scale for uniform closure**.
- First exact interface failure: **`1_P((N-n)/p)` depends jointly on the reflected prime variable and the selected modulus/factor**.
- G137 requested closure with existing audited theorems: **NO**.
- Goldbach conjecture: **OPEN**.
