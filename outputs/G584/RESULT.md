# G584 RESULT — centered U1 equality bounded-shift incidence

Date: 2026-08-31
Durable child: `goldbach-g584-260831`
Logical session: `s_40f7dc6a96883e85844404b3`

## Verdict

\[
\boxed{\textbf{POSITIVE STRUCTURAL REDUCTION / SHARPER CENTERED INTERFACE}}
\]

G584 does **not** close the whole U1 equality nucleus. It does prove a new exact structural reduction for the centered nonzero bounded shifts and converts their coefficient-blind arithmetic incidence to the natural **dimension-two sieve scale**.

At exact transition equality,
\[
Q_0=N^{1/2},\quad P=N^\beta,\quad H=N^{\beta-1/2},
\]
\[
R=N^{2\beta-1}=H^2,\qquad G=N^{3/2-2\beta},
\qquad RG=Q_0,\qquad HRG=P,
\]
with fixed adversarial even `N` and `9/16<beta<7/12`.

G562's exact character incidence is
\[
\boxed{h_2r_1p_1-h_1r_2p_2=kn},
\qquad n\asymp P\text{ prime},\quad |k|=O(1)
\tag{0.1}
\]
on one normalized compact material cell.

The new facts are:

1. For every nonzero shift, if
   \[
   g=(h_2r_1,h_1r_2),
   \]
   then
   \[
   \boxed{g\mid k}.
   \tag{0.2}
   \]
   Hence `(r1,r2)|k` and `(h1,h2)|k`. The large proportional common factor present at `k=0` is impossible at `k!=0`.
2. A nonzero bounded shift also forces
   \[
   \boxed{p_1\ne p_2}.
   \tag{0.3}
   \]
3. On squarefree residual support, writing `d=(r1,r2)|k`, `r_i=d u_i`, gives
   \[
   \boxed{\mu(r_1)\mu(r_2)=\mu(u_1u_2)}
   \tag{0.4}
   \]
   with `(u1,u2)=1`. Thus only the bounded divisor `d|k` loses its sign; the complete macroscopic residual Möbius sign survives on the nonzero-shift family.
4. After dividing (0.1) by `g`, the two giant primes lie on the coprime two-linear-form family
   \[
   \boxed{a p_1-b p_2=(k/g)n},\qquad (a,b)=1.
   \tag{0.5}
   \]
   The solution parameter has a containing interval of length
   \[
   T\ll \frac{Gg}{R\max(|h_1|,|h_2|)},
   \tag{0.6}
   \]
   while the shortest relevant sieve scale is still a fixed power:
   \[
   \boxed{\frac{G}{HR}=N^{3-5\beta}\ge N^{1/12+o(1)}}
   \tag{0.7}
   \]
   at the hostile top endpoint.
5. Applying the classical dimension-two Selberg upper-bound sieve to (0.5), and then summing (0.6), gives for every fixed nonzero bounded `k` and fixed prime `n~P`
   \[
   \boxed{
   \mathcal I_{n,k}^{\ne0}
   \ll
   \frac{P}{(\log N)^2}(\log\log N)^{O(1)}.
   }
   \tag{0.8}
   \]
   This bound uses no Möbius cancellation and is therefore compatible with the sign discipline.

By contrast, the exact `k=0` proportional family has the absolute natural upper-bound scale `P` rather than `P/L^2`: it has only one giant prime and a harmonic family of proportional `(h,r)` representations. Consequently exact zero-shift centering removes **two logarithmic sources** from the arithmetic incidence before any Kloosterman square-root estimate.

Thus the G562 target
\[
\mathcal E_h^{\rm cent}\ll Q_0P L^{-2-2\eta}
\tag{0.9}
\]
can be sharpened conceptually:

> the `L^{-2}` part is already the classical two-prime sieve scale of the exact nonzero-shift incidence; the genuinely new theorem only has to gain an additional fixed `L^{-\delta}` (`delta=2 eta` in the inherited normalization) over that sieve scale while preserving the residual Möbius and root-number phases before positivity.

This is a theorem-interface improvement, not a proof of (0.9). In particular, merely subtracting a quadratic zero-shift diagonal is not by itself a legal bound for the original linear packet; a physical dispersion implementation must identify the corresponding compensating main/diagonal term.

Goldbach remains **OPEN**.

---

## 1. Exact nonzero-shift gcd collapse

Set
\[
A=h_2r_1,\qquad B=h_1r_2.
\]
The equality geometry gives
\[
|A|,|B|\ll HR=P/G<n
\]
by a fixed power on every compact strict cell.

If `k!=0` in
\[
A p_1-B p_2=kn,
\]
then `g=(A,B)` divides `kn`. Since `g<n` and `n` is prime, `(g,n)=1`; hence `g|k`. This proves (0.2) and its residual/frequency gcd corollaries.

If `p_1=p_2=p`, then
\[
p(A-B)=kn.
\]
Here `p!=n` and `p>|k|` for large `N`; therefore `p|k`, impossible. Hence (0.3).

**Classification:** `proved_lemma`.

### Möbius consequence

For squarefree `r_i`, put
\[
d=(r_1,r_2)\mid k,
\quad r_1=d u_1,\quad r_2=d u_2,
\quad (u_1,u_2)=1.
\]
The squarefree support implies `(d,u_1u_2)=1`, so
\[
\mu(r_1)\mu(r_2)
=\mu(d)^2\mu(u_1)\mu(u_2)
=\mu(u_1u_2).
\]
For `k=+/-1`, `r_1,r_2` are coprime and the entire product sign is `mu(r_1r_2)`.

This is the exact opposite of the `k=0` common cofactor `s`, where `mu(s)^2` destroys the macroscopic sign.

**Classification:** `proved_lemma`.

---

## 2. Linearization of the prime pair

Write
\[
A=ga,\qquad B=gb,\qquad (a,b)=1,
\qquad c=k/g.
\]
Then
\[
a p_1-b p_2=cn.
\]
For any one integer solution `(u,v)`, all solutions are
\[
\boxed{p_1=u+bt,\qquad p_2=v+at.}
\tag{2.1}
\]

Choose the physical prime coordinate whose slope is `max(a,b)` and retain its dyadic `~G` interval; dropping the other dyadic interval only enlarges the family. The resulting containing `t` interval has length
\[
T\ll \frac{G}{\max(a,b)}
\ll \frac{Gg}{R\max(|h_1|,|h_2|)}.
\tag{2.2}
\]

The worst coefficient is at most `O(HR/g)`, while
\[
\frac G{HR}=N^{3-5\beta}.
\]
The exact endpoint values are
\[
\beta=9/16:\quad 3-5\beta=3/16,
\qquad
\beta=7/12:\quad 3-5\beta=1/12.
\]
Hence the prime-pair parameter remains a genuinely long fixed-power interval even at the hostile top.

**Classification:** `proved_lemma`.

---

## 3. Dimension-two sieve bound

The positive imported input was read directly from the primary source:

Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve*, 13 January 2025. In Example 5 the binary Goldbach sequence has local root count `rho(l)=2` away from exceptional primes, and the Selberg upper-bound sieve yields the standard two-linear-form `N/(log N)^2` scale.

Task-owned cached PDF SHA-256:

`8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

For (2.1), the determinant of the two forms is
\[
a u-b v=cn.
\]
At the small sieve primes `ell<n`, the two roots are distinct unless `ell|abc`; primes dividing slopes are also confined to this explicit local exceptional set. Therefore the singular factor is bounded by
\[
\prod_{\ell\mid abc}(1+O(1/\ell))
\ll (\log\log N)^{O(1)}.
\tag{3.1}
\]
The classical upper-bound sieve gives
\[
\#\{t:\ p_1(t),p_2(t)\text{ prime on the physical subfamily}\}
\ll
\frac{T}{L^2}(\log\log N)^{O(1)}.
\tag{3.2}
\]

Now
\[
\sum_{h_1,h_2\le H}\frac1{\max(h_1,h_2)}
=2H-H_H\ll H.
\tag{3.3}
\]
Using `r_i~R`, `g|k`, and `GHR=P`, summing (3.2) gives
\[
\begin{aligned}
\mathcal I_{n,k}^{\ne0}
&\ll
\frac{(\log\log N)^{O(1)}}{L^2}
\sum_{h_1,h_2,r_1,r_2}
\frac{Gg}{R\max(|h_1|,|h_2|)}\\
&\ll
\frac{GHR}{L^2}(\log\log N)^{O(1)}\\
&=
\boxed{
\frac{P}{L^2}(\log\log N)^{O(1)}.
}
\end{aligned}
\tag{3.4}
\]
For a nonconstant bounded shift range, the explicit extra factor is at most a fixed divisor/count factor; no cancellation in `k` is used.

**Classification:** `literature-dependent` dimension-two sieve lemma combined with `proved_lemma` exact geometry.

---

## 4. Zero-shift versus centered nonzero shifts

For `k=0`, G562 proved
\[
p_1=p_2=p,
\qquad h_1=da,\ h_2=db,
\qquad r_1=as,\ r_2=bs,
\qquad (a,b)=1.
\]
Dropping squarefree restrictions for an upper count, the proportional `(h,r)` family has size
\[
\ll HR
\sum_{a,b\ll H}\frac1{\max(a,b)^2}
\ll HR\log H.
\tag{4.1}
\]
The one giant prime contributes `G/L`, so
\[
\mathcal I_{n,0}^{\rm prop}
\ll
\frac{G}{L}HR\log H
\ll P.
\tag{4.2}
\]

The comparison
\[
P\quad\text{versus}\quad P/L^2
\]
is therefore structurally transparent:

- zero shift collapses the two primes to **one** prime, losing one density logarithm;
- zero shift permits the full proportional ratio family, whose harmonic summation restores another logarithm;
- nonzero shift forbids both mechanisms through `g|k` and `p_1!=p_2`.

No lower bound for (4.2) is claimed, and no Möbius cancellation is claimed in the zero-shift common cofactor.

**Classification:** `proved_lemma` upper-scale comparison.

---

## 5. Sharpened successor theorem

G584 suggests replacing the broad G562 phrase “centered `(h,r,p)` incidence” by the following narrower object.

For fixed prime `n~P` and bounded nonzero `k`, let
\[
\mathcal C_{n,k}
=
\sum_{\substack{h_i,r_i,p_i\\
h_2r_1p_1-h_1r_2p_2=kn}}
\mu(r_1)\mu(r_2)\,
\Omega_{n,k}(h_1,h_2,r_1,r_2,p_1,p_2),
\tag{5.1}
\]
where `Omega` retains the exact one-count/smooth/gcd selector and the Gauss/root-number phase before positivity, and the `k=0` proportional projector is treated separately.

The coefficient-blind support bound is now
\[
\sum |1_{(5.1)}|
\ll P L^{-2}(\log\log N)^{O(1)}.
\tag{5.2}
\]
A sufficient genuinely new input is only
\[
\boxed{
|\mathcal C_{n,k}|
\ll
P L^{-2-\delta}
}
\tag{5.3}
\]
for some fixed `delta>0`, uniformly through the exact physical cells after the inherited fixed-log normalization. In the G562 notation, choose `delta=2 eta` to match the pre-root `L^{-2-2 eta}` requirement.

### Fixed-log ledger guardrail

The bound (5.2) is the **raw arithmetic-incidence** gain. G584 does not assign a numerical value to the inherited Route125/216 localization exponent. All fixed costs from the grouped `eta_n` norm, smooth/tensor separation, material-frequency truncation, gcd families and dyadic restoration remain the same explicit/symbolic fixed-log budget audited in G550/Route242. They must be charged before (5.3) is promoted to a physical `N/L^{1+eta}` statement. No `L^{O(1)}` or `N^{o(1)}` is silently declared harmless. In the parent normalization where those costs are already charged, (5.2) supplies the natural `L^{-2}` incidence factor and (5.3) asks only for the additional `L^{-delta}`.

This formulation retains all the useful facts:

- no averaging of the Goldbach target `N`;
- all macroscopic residual Möbius sign survives for `k!=0`;
- the only squared common residual divisor divides bounded `k`;
- the two prime densities are already charged by the classical sieve;
- the unknown theorem needs only an arbitrarily small fixed logarithmic cancellation over the sieve scale.

**Status of (5.3): `open`.**

---

## 6. Why current natural attachments do not prove (5.3)

### Ordinary character large sieve

After character expansion, normalized Gauss/root-number factors have absolute value one. Positive Cauchy/large-sieve norms are unchanged by multiplying character modes by unit phases, so those estimates cannot exploit the root-number phase. G550's separate character moments are also fixed-power supercritical. A successful character theorem must preserve cross-mode interference before positivity.

### Divisor switching

The exact `g|k` lemma already performs the useful common-divisor collapse. Switching `g` produces only divisors of bounded `k`, not a new long averaging variable. It is a structural simplification, not the missing logarithm.

### Averaging over k

The normalized equality cell has only boundedly many `k`. Summing them costs a constant and supplies no logarithmic cancellation. A restored polylogarithmic material tail belongs to the fixed frequency-log budget and cannot be counted as a saving.

### Möbius/shifted-prime technology

Recent Möbius/Chowla results with growing additive shifts are either logarithmically weighted or average a standard additive shift family. The G584 sign occurs in an ordinary two-residual affine kernel with growing coefficients, two simultaneous giant-prime constraints, and a prime-modulus root-number phase. No direct theorem attachment was found.

### 2026 complete-Kloosterman theorems

Direct primary-source recheck:

- Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*;
- Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311.

These are powerful complete-Kloosterman bilinear results for a fixed modulus with ordinary coefficient arrays. The G584 family has linked moving coefficients/modulus data generated by the same tuple `(h_i,r_i,p_i,n,k)`. Completing first and then applying positive Cauchy recreates the G561 mismatch. No positive current theorem is imported from these papers into (5.3).

---

## 7. Exact checker / source ledger

`checker.py` output is `CHECK=PASS` and verifies exact exponent identities, 2928 finite nonzero-shift instances of the gcd lemma, equal-prime impossibility in the bounded-shift toy range, the coprime linear parameterization, and the harmonic-pair identity. Finite tests are diagnostic only.

Source hashes:

- Route242: `c2063d5eed69fd6595eead5ac313016dd6c14d42186bf8ca9682569e00f220dd`.
- G550 RESULT: `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`.
- G561 RESULT: `1a553d9e2753199268c446579b03a46b9e06e8105215ef9b730ecb86871fc0c2`.
- G562 RESULT: `eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`.
- Vaughan Selberg-sieve PDF: `8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.
- Irving source TeX: `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.
- Pascadi source TeX: `89bbb2e677d13d8f1f8a0b6e5f3c95bbaaf9152bb67bb6f628a3d5927330425b`.
- Blomer--Pascadi source TeX: `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

No Lean/lake was run. No push was performed.

## Goldbach status

\[
\boxed{\textbf{OPEN}.}
\]
