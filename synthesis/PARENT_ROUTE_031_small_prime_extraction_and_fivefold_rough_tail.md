# Parent Route 031 — small-prime extraction and the fivefold rough tail

Date: 2026-08-29

Status: **[proved rough-tail lemma + corrected conditional small-factor interface]**. This route attacks only the hostile-audited fixed `j=5`, balanced-semiprime critical box from Route025. It does not yet close all Heath--Brown layers or Goldbach. The principal new observation is that the cell can be partitioned at a very small fixed power `z=x^eps`: the all-`z`-rough remainder is absolutely negligible because roughness occurs independently in five localized integer variables, while the complementary part contains an extracted short prime factor. The latter has the right geometry for arbitrary-modulus-weight Kloosterman-fraction estimates, but a full theorem-level proof is still pending.

## 1. Critical cell and target

Consider the pure `j=5` Heath--Brown block
\[
n_1,\ldots,n_5\asymp x^{1/5}
\]
with one logarithmic HB weight, and restrict the progression modulus to the balanced squarefree semiprime family
\[
q=pr\asymp Q,\qquad p,r\asymp Q^{1/2},\qquad Q=x^{1/2+o(1)}.
\]
Route025/G53 prove that this box is not covered by a direct invocation of Lichtman's MainProp under any regrouping made solely from products of the original five variables.

The Route006 high-divisor coefficient contributes one further factor `log q`. Thus an absolute contribution `o(x/log x)` is safely below the uniform Goldbach margin.

Fix a sufficiently small constant
\[
0<\varepsilon<1/76
\]
and set
\[
z=x^\varepsilon.
\]
Partition the fivefold integer tuples according to whether at least one `n_i` has a prime factor at most `z`.

## 2. All-five-rough remainder

Let
\[
\mathcal R_i=\{n\asymp x^{1/5}:P^-(n)>z\}.
\]
The standard upper-bound sieve gives, for fixed `eps>0`,
\[
|\mathcal R_i|\ll_\varepsilon \frac{x^{1/5}}{\log z}
\asymp_\varepsilon \frac{x^{1/5}}{\log x}.
\]
Hence the number of all-rough five-tuples is
\[
\boxed{
\#(\mathcal R_1\times\cdots\times\mathcal R_5)
\ll_\varepsilon \frac{x}{(\log x)^5}.
}
\tag{R5}
\]

### 2.1 Actual progression term

For a fixed tuple put `m=n_1...n_5`. The congruence `m == N (mod q)` is equivalent to
\[
q\mid N-m.
\]
In a fixed near-balanced box suppose each modulus prime is at least `x^(1/4-rho)` for some fixed `rho<1/4`. If `N-m != 0`, the integer `|N-m|=O(x)` contains at most
\[
J_\rho:=\left\lfloor\frac{1+o(1)}{1/4-\rho}\right\rfloor
\]
prime factors in that size range, counted with multiplicity. Therefore it has at most `C(J_rho,2)=O_rho(1)` balanced semiprime divisors `q=pr` in the prescribed dyadic box. Thus the actual progression part over the all-rough tuples is
\[
O_{\varepsilon,\rho}\!\left(\frac{x}{\log^5x}\right)
\]
before the two logarithmic weights.

If `N-m=0`, every modulus divides the difference. This diagonal is still negligible: the number of factor tuples with `n_1...n_5=N` is at most `tau_5(N)=N^{o(1)}`, while the number of balanced semiprime moduli is `O(Q)=x^{1/2+o(1)}` even without using prime-density savings. After logarithmic weights this is `x^(1/2+o(1))`.

### 2.2 Mean term

For the centered progression discrepancy, the mean term is weighted by `1/phi(q)`. In the balanced semiprime box,
\[
\sum_{q=pr\asymp Q}\frac1{\varphi(q)}\ll \sum_{p,r\asymp Q^{1/2}}\frac1{pr}\ll 1
\]
trivially, and in fact is `O(1/log^2 Q)` using the prime number theorem. The trivial `O(1)` suffices: combining with (R5), the mean contribution is also `O_eps(x/log^5 x)` before coefficient logs.

### 2.3 Log budget

There is one HB logarithm and one Route006 high-divisor logarithm. Thus the full all-five-rough critical-box contribution is
\[
\boxed{
O_{\varepsilon,\rho}\!\left(\frac{x}{(\log x)^3}\right)
+x^{1/2+o(1)}
=o\!\left(\frac{x}{\log x}\right).
}
\tag{ROUGH}
\]
This is an unconditional absolute bound for this localized remainder. It does not use cancellation between moduli.

## 3. Complement: extract a least small prime

If the tuple is not in the all-five-rough remainder, choose deterministically the first index `i` (under a fixed ordering) for which `P^-(n_i)<=z`, and write
\[
n_i=s t,\qquad s=P^-(n_i)\le z.
\]
A dyadic decomposition of `s` produces short-prime blocks
\[
s\asymp S=x^\nu,\qquad 0\le \nu\le\varepsilon<1/72,
\]
with the cofactor `t` carrying the condition `P^-(t)>=s`. The latter can be absorbed into the long coefficient after a standard Buchstab/least-prime partition; divisor bounds remain polynomial in a fixed divisor function.

This converts the original balanced fivefold cell into an extremely unbalanced Type-II geometry with a short prime variable `S` and a long residual variable of length about `x/S`.

The key advantage is that the arithmetic semiprime weight on the moving modulus copies can now be treated by arbitrary-coefficient Kloosterman-fraction technology after freezing only the variables allowed by that theorem. G51 had previously shown that this strategy fails at `nu=1/5`; the present extraction moves `nu` to an arbitrarily small fixed exponent.

## 4. Corrected normalization thresholds

G51 recorded intermediate thresholds by comparing the Kloosterman bound with direct counting in the moving modulus variables. Those thresholds are not yet the final ABL-block thresholds because the outer `n_1,n_2,h` variables and the Poisson prefactor must be restored.

Let `N=x^nu`, `M=x/N`, `Q=x^(1/2)` and `H~N` in the main exponent model.

### 4.1 Frozen `n_1,n_2,h`: DFI

DFI Theorem 2 gives a fixed-triple `q_1,q_2` exponent
\[
e_{DFI}=\frac{95}{96}+\frac{47}{48}\nu.
\]
There are `N^2 H=N^3` outer triples and the ABL Poisson prefactor is `M/Q^2=N^{-1}`. Hence the resulting nonzero-frequency exponent is
\[
e_{DFI}+2\nu.
\]
The required ABL error scale is `MN^2=xN`, exponent `1+nu`. Therefore DFI suffices only if
\[
\frac{95}{96}+\frac{47}{48}\nu+2\nu<1+\nu,
\]
i.e.
\[
\boxed{\nu<1/190.}
\tag{DFI-final}
\]
This corrects the intermediate `1/94` threshold when used as a final block criterion.

### 4.2 Keep `h`: Bettin--Chandee

G51's two BC exponents for the `q_1,q_2,h` sum are
\[
e_{BC,1}=\frac{39}{40}+\frac95\nu,
\qquad
e_{BC,2}=\frac{15}{16}+\frac{15}{8}\nu.
\]
Only `n_1,n_2` remain outside, and the Poisson prefactor again contributes `N^{-1}`. Thus the final block exponent is `e_BC+nu`; comparing with `1+nu` is equivalent to `e_BC<1`. This gives
\[
\boxed{\nu<1/72},\qquad \boxed{\nu<1/30}.
\]
Since both BC terms occur, the useful final threshold is
\[
\boxed{\nu<1/72.}
\tag{BC-final}
\]
Accordingly classical BC alone permits `eps<1/72`.  For the Wright partially-fixed-denominator route embedded back into the large-residue ABL geometry, restoring the remaining outer factors gives the slightly stricter safe cutoff `eps<1/76`, which is the default cutoff used below when comparing both interfaces.

These calculations are exponent bookkeeping only. Promotion to a proved small-factor lemma requires checking all BC hypotheses after the least-prime extraction, the diagonal `n_1=n_2`, tiny `S`, the exact sparse coefficient norms, auxiliary gcd/congruence conditions, and boundary smoothing.


### 4.3 Wright 2026 partially-fixed denominator theorem: final ABL threshold

G51 had mapped Thomas Wright's August-2026 raw trilinear Kloosterman-fraction theorem to the large-shift ABL phase, retaining `h` and freezing the two short copies.  Its five inner gaps relative to direct `q_1 q_2 h` counting are
\[
-\frac1{16}+\nu,
\quad -\frac1{16}+\frac78\nu,
\quad -\frac1{40}+\frac9{10}\nu,
\quad -\frac1{40}+\frac{13}{20}\nu,
\quad -\frac1{16}+\frac12\nu.
\]
Those are only inner thresholds.  Restoring the two outer copied short variables and the ABL Poisson prefactor means a gap `g(nu)` must satisfy
\[
g(\nu)<-\nu.
\]
Term by term this gives
\[
\nu<\frac1{32},\quad
\nu<\frac1{30},\quad
\nu<\frac1{76},\quad
\nu<\frac1{66},\quad
\nu<\frac1{24}.
\]
Therefore the natural Wright-to-ABL large-residue mapping has the final threshold
\[
\boxed{\nu<1/76.}
\tag{Wright-final}
\]
This is consistent with, but slightly narrower than, the classical BC final threshold `1/72`.

Wright's finished unbalanced-convolution/AP corollary cannot itself be used for the Goldbach residue: its displayed range is `|a|<=X/12` (and the underlying packaged dispersion theorem is stated for `|a|<=X/3`), whereas the reflected Goldbach residue is of order `X`.  The relevant possible input is therefore only Wright's **raw** partially-fixed-denominator Kloosterman theorem inserted into a large-residue ABL-style dispersion argument.

The raw Wright theorem is a current preprint, not a peer-reviewed theorem; it is used here as a technique/interface check, not as an established final Goldbach input.

## 5. Current proposition and open lemma

**Proved lemma (rough tail).** For every fixed sufficiently small `eps>0` and a fixed near-balanced semiprime modulus box, the portion of the pure `j=5` cell in which all five original integer variables are `x^eps`-rough is `O_eps,rho(x/log^3 x)+x^(1/2+o(1))` after the HB and Route006 logarithmic weights.

**Candidate small-factor lemma.** For `eps<1/76`, every complementary least-prime block `s~x^nu`, `nu<=eps`, satisfies a power-saving arithmetic-semiprime-modulus discrepancy via the Bettin--Chandee replacement in the ABL large-residue dispersion architecture.

The second statement is **not yet proved**. If it survives a full source-hypothesis audit, then the fixed `j=5` balanced-semiprime critical box from Route025 is removed by the partition `small factor + fivefold rough tail`.

## 6. Scope warnings

1. This route concerns the fixed `j=5` critical box, not all HB layers.
2. It does not use or require the incorrect claim that generic semiprime large sieve supplies an extra logarithm.
3. Same-`m` higher-divisor cancellation still leaves `-log m` (G54), so Route031 is genuinely using factorwise roughness plus a short-factor analytic estimate.
4. Cross-`j` cancellation and Chen/Wu ordered-factor cancellation are separate phenomena and must not be conflated with this partition.
5. Tiny short factors and the `n_1=n_2` dispersion diagonal require explicit treatment before promotion.
6. Goldbach remains open.
