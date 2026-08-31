# G674 RESULT — explicit U1 affine singular-series arithmetic-main compensation

Date: 2026-08-31  
Durable child: `goldbach-g674-260831`  
Logical session: `s_acebc0e1574a62bbd85ac432`  
Status: **STAGE-A BOOKKEEPING PASS / EXACT ARITHMETIC-CENTERING FORMULA; NO STAGE-A SMALLNESS; STAGE-B EXTRA LOG OPEN.**  
Goldbach status: **OPEN.**

## 0. Executive verdict

Starting from hostile-certified Route316, G674 constructs an explicit legal compensation for the nonzero-`k` U1 affine singular-series arithmetic main **before positivity**, while retaining the physical signed/complex material coefficient.

For each legal affine cell `omega`, after the material gcd descent write

\[
A_\omega p_1-B_\omega p_2=C_\omega,
\qquad
(A_\omega,B_\omega)=1,
\qquad
(A_\omega B_\omega,C_\omega)=1,
\tag{0.1}
\]

with `C_omega=(k/e)n`, `k!=0`, and let `E_omega` be the finite set of odd primes whose local condition has **already** been incorporated elsewhere in the normalization (in particular the prime character modulus `n` may be placed in `E_omega`). Let `S_{E,omega}` denote the affine prime-pair singular series with precisely those Euler factors omitted, and let `V_{E,omega}` be the matching uniform/archimedean principal model in the same conditioned normalization. Keep the exact physical coefficient `W_omega`; if the weight does not tensor, interpret `W_omega V_{E,omega}` as one joint signed weighted volume.

Then the centered physical packet has the exact decomposition

\[
\boxed{
\sum_\omega W_\omega(\mathcal I_\omega-\mathcal V_{E,\omega})
=
\mathcal M_{\rm arith}^{E}
+
\mathcal R_{\rm SS}^{E},
}
\tag{0.2}
\]

where

\[
\boxed{
\mathcal M_{\rm arith}^{E}
:=
\sum_\omega W_\omega
\bigl(\mathfrak S_{E,\omega}-1\bigr)
\mathcal V_{E,\omega},
}
\tag{0.3}
\]

and

\[
\boxed{
\mathcal R_{\rm SS}^{E}
:=
\sum_\omega W_\omega
\bigl(\mathcal I_\omega-
\mathfrak S_{E,\omega}\mathcal V_{E,\omega}\bigr).
}
\tag{0.4}
\]

This is the desired **legal Stage-A compensation formula**: subtract the full arithmetic principal term before any positive norm, prove a theorem for the singular-series-centered fluctuation, and restore (0.3) separately. It neither deletes (0.3) nor assumes it is small.

G674 adds two useful exact implementations.

1. **Ordered Euler compensation ladder.** If the unconditioned primes are ordered `ell_1,ell_2,...`, put
   \[
   S_0=1,\qquad S_j=\prod_{i\le j}\sigma_{\ell_i}.
   \]
   Then, by absolute convergence,
   \[
   \boxed{
   \mathfrak S_E-1
   =\sum_{j\ge1}S_{j-1}(\sigma_{\ell_j}-1).
   }
   \tag{0.5}
   \]
   This telescoping form automatically contains every cross-product of local corrections. It is the correct no-double-counting local subtraction ledger. The naive sum `sum_ell (sigma_ell-1)` is **not** exact.
2. **Finite local projector plus quantitative Euler tail.** For a finite set of unconditioned primes `P`, `W_P=prod_{p in P}p`, the finite local factor is exactly
   \[
   \boxed{
   \prod_{p\in P}\sigma_p
   =\frac{W_P}{\phi(W_P)^2}
   \#\{t\bmod W_P:(L_1(t)L_2(t),W_P)=1\}.
   }
   \tag{0.6}
   \]
   Moreover, on a fixed normalized U1 cell with `|ABC|<=N^K`, truncating the Euler product at `z>=5` gives
   \[
   \boxed{
   \left|\log\frac{\mathfrak S_E}{\mathfrak S_{E,\le z}}\right|
   \le
   \frac{2K\log N}{z\log z}+\frac{8}{z-1}.
   }
   \tag{0.7}
   \]
   Thus `z=(log N)^(1+eta)` makes the omitted arithmetic-main tail relatively `O((log N)^(-eta)/log log N)`.

The finite projector (0.6) is an exact CRT identity. However, **forming the literal primorial modulus up to `z=(log N)^(1+eta)` is not a viable U1 analytic implementation**: that modulus is super-polynomial in `N`, while the affine parameter interval is only a fixed power of `N`. Therefore G674 recommends carrying the compensation as an Euler/divisor/Ramanujan principal term, or using small finite local projectors only where their modulus is analytically legal. The exact compensation does not require constructing one gigantic physical `W`.

What remains open is essential. No opposite already-retained physical component was found, and Route316/G657's certified sign chronology gives no free Möbius/root-number/symmetry cancellation. Hence (0.3) is still a genuine signed arithmetic main that must be evaluated or canceled by a new theorem.

After exact arithmetic centering, the strongest currently certified general estimate is still only the inherited raw scale

\[
\boxed{
\mathcal R_{\rm SS}^{E}
\ll Q_0P(\log N)^{-4}(\log\log N)^{O(1)}
}
\tag{0.8}
\]

with the same normalized-cell/restoration guardrails as Routes262/276/293. G674 does **not** prove the needed fixed extra logarithm

\[
\mathcal R_{\rm SS}^{E}
\ll Q_0P(\log N)^{-4-\delta}.
\tag{0.9}
\]

Accordingly G674 makes Stage B meaningful and normalization-safe, but does not close U1 equality or Goldbach.

---

## 1. Certified U1 affine geometry and physical coefficient

Work at a fixed adversarial even target `N` and on one fixed compact normalized prime-residual U1 equality cell. The inherited scales are

\[
Q_0=N^{1/2},\qquad P=N^\beta,\qquad H=N^{\beta-1/2},
\]

\[
R=H^2,\qquad G=N^{3/2-2\beta},\qquad RG=Q_0,\qquad HRG=P,
\tag{1.1}
\]

with strict `9/16<beta<7/12`. On the prime-residual component

\[
q_i=r_ip_i,\qquad r_i\asymp R\text{ prime},\qquad p_i\asymp G\text{ prime}.
\tag{1.2}
\]

For bounded nonzero shift write

\[
e=(h_1,h_2),\qquad h_i=e a_i,\qquad(a_1,a_2)=1,
\qquad c=k/e\ne0.
\tag{1.3}
\]

The exact affine relation is

\[
a_2q_1-a_1q_2=cn.
\tag{1.4}
\]

Freeze the residual/material data and put

\[
A=a_2r_1,\qquad B=a_1r_2,\qquad C=cn.
\tag{1.5}
\]

Then

\[
Ap_1-Bp_2=C,
\qquad(A,B)=1,\qquad(AB,C)=1,\qquad 2\mid ABC.
\tag{1.6}
\]

The inherited pre-triangle physical pair coefficient is kept jointly as

\[
\boxed{
W_{12}=c_{h_1}\overline{c_{h_2}}\,
\mu(r_1)\mu(r_2)\,
 w_n(h_1,r_1,p_1)
\overline{w_n(h_2,r_2,p_2)}.
}
\tag{1.7}
\]

All one-count, smooth, gcd, target-dependent and reciprocity factors remain inside this coefficient. On the prime-residual pair `mu(r_1)mu(r_2)=+1`, but G674 does not discard the rest of the signed/complex coefficient. No sign is reused after a positive estimate.

Classification: (1.1)--(1.7) are **inherited hostile-certified structure / exact coefficient bookkeeping** from Routes293/316 and the G657 sign audit.

---

## 2. Exact local factors and conditioned singular series

Given one integer solution, parameterize

\[
p_1=u_0+Bt,\qquad p_2=v_0+At.
\tag{2.1}
\]

For a prime `ell`, the number of forbidden classes is

\[
\nu(\ell)=
\begin{cases}
1,&\ell\mid ABC,\\
2,&\ell\nmid ABC.
\end{cases}
\tag{2.2}
\]

Hence the normalized two-prime local factor is

\[
\boxed{
\sigma_\ell(A,B,C)
:=\frac{1-\nu(\ell)/\ell}{(1-1/\ell)^2}
=
\begin{cases}
\ell/(\ell-1),&\ell\mid ABC,\\[1ex]
\ell(\ell-2)/(\ell-1)^2,&\ell\nmid ABC.
\end{cases}}
\tag{2.3}
\]

and `sigma_2=2` by admissibility.

Let `E` be a finite set of already-conditioned **odd** primes. The important example is the large prime character modulus `n`, whose unit-condition normalization must not be charged twice. Define

\[
\boxed{
\mathfrak S_E(A,B,C)
:=\prod_{\ell\notin E}\sigma_\ell(A,B,C).
}
\tag{2.4}
\]

Thus `S_empty` is the full Route316 singular series. Removing factors in `E` is a change of normalization, not a claim that they equal one.

The hostile G653 normalization audit proves that the fixed positive obstruction survives removal of any such finite odd set. G674 uses the stronger principle: **once a local factor is assigned to `E`, it is absent from every compensation formula below.**

---

## 3. Conditioned divisor/Ramanujan formula

Let

\[
m_E:=\prod_{\substack{\ell\mid AB\\\ell\notin E}}\ell,
\qquad P_E:=\prod_{\ell\in E}\ell.
\tag{3.1}
\]

For `ell` not dividing `AB`, the local factor is

\[
\sigma_\ell
=1+\frac{c_\ell(C)}{(\ell-1)^2},
\tag{3.2}
\]

where `c_ell` is the Ramanujan sum. For `ell|AB`, `sigma_ell=ell/(ell-1)`. Since `m_E` is squarefree, multiplicativity gives the exact conditioned expansion

\[
\boxed{
\mathfrak S_E(A,B,C)
=\frac{m_E}{\phi(m_E)}
\sum_{\substack{d\ge1\\(d,m_EP_E)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\tag{3.3}
\]

Equivalently,

\[
\boxed{
\mathfrak S_E(A,B,C)
=
\sum_{s\mid m_E}\frac{\mu^2(s)}{\phi(s)}
\sum_{\substack{d\ge1\\(d,m_EP_E)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\tag{3.4}
\]

The unique `(s,d)=(1,1)` term is exactly `1`. Therefore

\[
\boxed{
\mathfrak S_E-1
=
\sum_{\substack{s\mid m_E,\ d\ge1\\(d,m_EP_E)=1\\(s,d)\ne(1,1)}}
\frac{\mu^2(s)}{\phi(s)}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\tag{3.5}
\]

This is the requested nonzero-`k` affine arithmetic main in divisor/Ramanujan form **before positivity**, with already-conditioned primes literally deleted from the mode set.

When `n in E`, no divisor/Ramanujan mode divisible by `n` occurs in (3.3)--(3.5), so the character-modulus local factor cannot be counted twice.

### Parity remains explicit

If `2` is not separately preconditioned, admissibility and `(AB,C)=1` imply exactly one of:

- `2|AB`, giving the divisor mode `(s,d)=(2,1)` with coefficient `+1`;
- `2|C`, giving the Ramanujan mode `(s,d)=(1,2)` with coefficient `+1`.

Thus the first nonuniform arithmetic layer is same-scale. It must be compensated, not declared an error.

Classification: **proved exact identity**, conditional only on the certified local root count (2.2).

---

## 4. The exact Stage-A arithmetic compensation

Let `omega` index the legal physical nonzero-`k` cells after all inherited restrictions. Let `I_omega` be the exact weighted affine prime-pair incidence. Let `V_{E,omega}` be the matching conditioned uniform archimedean model.

If the physical weight tensorizes, retain the separated `W_omega`. If it does not, define the joint weighted volume directly and interpret the products below as that single joint signed integral. This avoids an artificial tensor/Cauchy loss.

Add and subtract the conditioned local-density main:

\[
\begin{aligned}
\sum_\omega W_\omega(\mathcal I_\omega-\mathcal V_{E,\omega})
&=
\sum_\omega W_\omega
(\mathcal I_\omega-
\mathfrak S_{E,\omega}\mathcal V_{E,\omega})\\
&\quad+
\sum_\omega W_\omega
(\mathfrak S_{E,\omega}-1)\mathcal V_{E,\omega}.
\end{aligned}
\tag{4.1}
\]

Define

\[
\boxed{
\mathcal R_{\rm SS}^{E}
:=\sum_\omega W_\omega
(\mathcal I_\omega-
\mathfrak S_{E,\omega}\mathcal V_{E,\omega})
}
\tag{4.2}
\]

and

\[
\boxed{
\mathcal M_{\rm arith}^{E}
:=\sum_\omega W_\omega
(\mathfrak S_{E,\omega}-1)\mathcal V_{E,\omega}.
}
\tag{4.3}
\]

Then (4.1) is exactly (0.2).

This solves the **normalization problem** of Route316:

- the uniform principal model is subtracted once;
- the nonzero-`k` arithmetic singular-series main is subtracted once before positivity;
- already-conditioned local factors are omitted via `E`;
- the `k=0` geometric compensation remains separate because it has disjoint shift support;
- the signed arithmetic main (4.3) is restored exactly and remains an explicit obligation.

The formula does **not** prove `M_arith^E=o(...)`. It merely prevents the covariance theorem from silently treating a same-order deterministic arithmetic main as fluctuation.

Classification: **proved exact algebraic compensation identity / Stage-A bookkeeping PASS**.

---

## 5. Ordered Euler compensation ladder: exact no-double-counting local subtraction

There is a useful local realization of (4.3). Order the primes outside `E` as

\[
\ell_1<\ell_2<\cdots
\]

and put

\[
S_0=1,
\qquad
S_j=\prod_{i=1}^{j}\sigma_{\ell_i}(A,B,C).
\tag{5.1}
\]

For each finite `J`, the elementary telescoping identity gives

\[
S_J-1
=\sum_{j=1}^{J}S_{j-1}
(\sigma_{\ell_j}-1).
\tag{5.2}
\]

The affine Euler product is absolutely convergent after the finitely many primes dividing `ABC`, so `S_J -> S_E`. Therefore

\[
\boxed{
\mathfrak S_E-1
=\sum_{j\ge1}S_{j-1}(\sigma_{\ell_j}-1).
}
\tag{5.3}
\]

Consequently

\[
\boxed{
\mathcal M_{\rm arith}^{E}
=
\lim_{J\to\infty}
\sum_\omega W_\omega\mathcal V_{E,\omega}
\sum_{j\le J}
S_{j-1,\omega}(\sigma_{\ell_j,\omega}-1).
}
\tag{5.4}
\]

### Why this matters

A tempting but incorrect local subtraction would use

\[
\sum_\ell(\sigma_\ell-1).
\]

That omits the cross-products

\[
(\sigma_{\ell_1}-1)(\sigma_{\ell_2}-1),\ldots
\]

present in the singular series. Formula (5.3) inserts each new local correction **after multiplying by all preceding local conditions**, so every cross-term is assigned exactly once.

If `2 notin E`, the first rung is

\[
S_0(\sigma_2-1)=1.
\]

Thus one may view parity as an explicit first compensating copy of the signed volume. But the later odd-prime rungs must also be restored; keeping only parity would overcompensate.

Classification: **proved exact telescoping identity / no-double-counting projector ledger**.

---

## 6. Exact finite CRT / W local projector

For a finite set `P` of primes outside `E`, let

\[
W_{\mathcal P}:=\prod_{p\in\mathcal P}p.
\tag{6.1}
\]

Use the affine parameterization

\[
L_1(t)=u_0+Bt,
\qquad
L_2(t)=v_0+At.
\]

At each `p`, exactly `nu(p)` residue classes are forbidden. By the Chinese remainder theorem,

\[
\#\{t\bmod W_{\mathcal P}:
(L_1(t)L_2(t),W_{\mathcal P})=1\}
=
\prod_{p\in\mathcal P}(p-\nu(p)).
\tag{6.2}
\]

Since

\[
\phi(W_{\mathcal P})^2
=\prod_{p\in\mathcal P}(p-1)^2,
\]

we get

\[
\boxed{
\frac{W_{\mathcal P}}{\phi(W_{\mathcal P})^2}
\#\{t\bmod W_{\mathcal P}:
(L_1L_2,W_{\mathcal P})=1\}
=
\prod_{p\in\mathcal P}\sigma_p.
}
\tag{6.3}
\]

This is an exact finite arithmetic projector, not a heuristic W-trick. Its associated finite arithmetic compensation is

\[
\boxed{
\mathcal M_{\mathcal P}^{E}
:=
\sum_\omega W_\omega
\left(
\prod_{p\in\mathcal P}\sigma_{p,\omega}-1
\right)\mathcal V_{E,\omega}.
}
\tag{6.4}
\]

Adding one new prime `q` changes the local multiplier by exactly

\[
\left(\prod_{p\in\mathcal P}\sigma_p\right)(\sigma_q-1),
\tag{6.5}
\]

which is the finite version of the Euler ladder (5.3).

Classification: **proved CRT identity**.

---

## 7. Quantitative truncation of the arithmetic main

The full Euler compensation can be approximated uniformly by finitely many local factors without making a Hardy--Littlewood assumption.

Fix one normalized U1 cell. All material slopes and determinant data are polynomially bounded, so for some fixed `K` depending only on the compact cell/localizer,

\[
|ABC|\le N^K.
\tag{7.1}
\]

Let `S_{E,<=z}` be the product of all unconditioned local factors with `ell<=z`, and take `z>=5`.

### Exceptional primes dividing `ABC`

For `ell|ABC`,

\[
\sigma_\ell=\frac\ell{\ell-1},
\qquad
0<\log\sigma_\ell
\le\frac{2}{\ell}.
\tag{7.2}
\]

If all such primes exceed `z`, their number is at most

\[
\frac{\log|ABC|}{\log z},
\]

so

\[
\sum_{\substack{\ell|ABC\\\ell>z}}
|\log\sigma_\ell|
\le
\frac{2\log|ABC|}{z\log z}.
\tag{7.3}
\]

### Generic primes

For `ell not| ABC`,

\[
\sigma_\ell=1-\frac1{(\ell-1)^2}.
\]

For `ell>=5`, elementary `-log(1-x)<=2x` and `(ell-1)^{-2}<=4 ell^{-2}` give

\[
|\log\sigma_\ell|
\le\frac8{\ell^2}.
\tag{7.4}
\]

Thus

\[
\sum_{\ell>z,\ \ell\nmid ABC}
|\log\sigma_\ell|
\le8\sum_{m>z}\frac1{m^2}
\le\frac8{z-1}.
\tag{7.5}
\]

Combining (7.1), (7.3), (7.5), and observing that deleting factors in `E` can only shorten this tail,

\[
\boxed{
\left|
\log\frac{\mathfrak S_E}{\mathfrak S_{E,\le z}}
\right|
\le
\frac{2K\log N}{z\log z}
+
\frac8{z-1}.
}
\tag{7.6}
\]

If the right side is at most `1`, exponentiation yields

\[
\boxed{
\frac{\mathfrak S_E}{\mathfrak S_{E,\le z}}
=1+O_K\left(
\frac{\log N}{z\log z}+\frac1z
\right).
}
\tag{7.7}
\]

Taking

\[
z=(\log N)^{1+\eta},\qquad\eta>0,
\tag{7.8}
\]

makes the relative tail

\[
O_K\left(
\frac{(\log N)^{-\eta}}{\log\log N}
\right).
\tag{7.9}
\]

Thus, at the arithmetic-main bookkeeping level, a finite local compensation through `(log N)^(1+eta)` approximates the full singular-series main to a fixed logarithmic relative precision.

Classification: **new proved elementary tail lemma**.

---

## 8. Why one gigantic literal W-trick is not the right implementation

Formula (6.3) might suggest forming

\[
W(z)=\prod_{p\le z}p
\]

with `z=(log N)^(1+eta)`. That is not a useful physical modulus in the U1 affine prime interval. Standard Chebyshev/PNT size heuristics give

\[
\log W(z)\asymp z,
\]

so this `W(z)` is far larger than every fixed power of `N` once `eta>0`, whereas the affine `t` interval has only fixed-power length `N^{3-5 beta+o(1)}`.

G674 does **not** use this size statement as a positive theorem. It is an implementation guardrail: (6.3) is exact for any finite legal `W`, but the recommended architecture for high-precision centering is to carry (3.3)/(5.3) analytically as an arithmetic principal term, rather than demand one physical congruence modulus containing all primes through (7.8).

The compensation identity (4.1) is independent of this implementation choice.

---

## 9. Strongest singular-series-centered covariance currently available

After subtracting the full `S_E V_E` main, what can actually be proved with current certified inputs?

The primary positive analytic input behind the inherited nonzero-shift support is Robert C. Vaughan's Selberg sieve. G674 directly read the project-cached primary source:

- Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve*, 13 January 2025;
- cached PDF SHA-256 `8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`;
- Theorem 1 on PDF p.101 gives the general Selberg upper-bound inequality;
- pp.145--151 give the two-root/twin-prime dimension-two denominator and remainder calculation;
- pp.46--47 and p.161 display the analogous binary-Goldbach local root rule and upper-bound singular factor.

Combined with the already hostile-certified arbitrary-slope local-root verification and the two residual-prime densities, this yields the raw normalized U1 prime-residual scale

\[
\mathcal E_{\rm raw}^{pr,cent}
\ll Q_0P(\log N)^{-4}(\log\log N)^{O(1)}.
\tag{9.1}
\]

Exact arithmetic centering cannot make a positive upper bound worse by more than the explicitly carried main-scale terms, but **no source-legal signed theorem was found that supplies an additional fixed logarithm after (4.2)**. Therefore the parent-safe strongest statement is

\[
\boxed{
\mathcal R_{\rm SS}^{E}
\ll Q_0P(\log N)^{-4}(\log\log N)^{O(1)},
}
\tag{9.2}
\]

on the same normalized bounded-shift packet, with the inherited Route125 restoration budget charged exactly as in Route276/G628.

Classification: **literature/project-dependent baseline, not a new extra-log theorem**.

### The still-missing Stage-B theorem

A sufficient successor is: for some fixed `delta>0`, uniformly for every fixed adversarial even `N` and every fixed compact normalized U1 prime-residual equality cell,

\[
\boxed{
\left|
\sum_\omega W_\omega
\bigl(
\mathcal I_\omega-
\mathfrak S_{E,\omega}\mathcal V_{E,\omega}
\bigr)
\right|
\ll
Q_0P(\log N)^{-4-\delta}.
}
\tag{9.3}
\]

The theorem must retain the exact material/one-count/root-number coefficient until the signed estimate is taken.

By (7.9), one may equivalently center by `S_{E,<=z}` with `z=(log N)^(1+eta)` for any `eta>delta`, provided the deterministic Euler-tail main is included in the error ledger. This is a theorem-interface simplification, not a proof of (9.3).

---

## 10. What remains of Stage A

G674 solves **Stage-A compensation bookkeeping**, not Stage-A cancellation.

The restored term

\[
\mathcal M_{\rm arith}^{E}
=
\sum_\omega W_\omega
(\mathfrak S_{E,\omega}-1)\mathcal V_{E,\omega}
\]

is still present. Hostile-certified sign chronology gives:

- residual Möbius pair `mu(r_1)mu(r_2)=+1` on the prime-residual component;
- normalized root-number phases reassemble against their conjugates rather than generating an opposite local projector;
- `1<->2` and `k<->-k` symmetries preserve the singular series and are Hermitian/even, not antisymmetric;
- the principal character has already been used to subtract the uniform `n`-unit model;
- the geometric zero-shift compensator is supported on `k=0`, whereas (4.3) is a nonzero-`k` main.

No new exact opposite physical component was discovered. Consequently one still needs one of:

1. a signed theorem proving
   \[
   |\mathcal M_{\rm arith}^{E}|
   \ll Q_0P(\log N)^{-4-\delta};
   \]
2. an exact opposite physical component with coefficient-level recombination;
3. a separate explicit evaluation/restoration of `M_arith^E` inside a larger identity where it cancels.

G674 proves none of these smallness/cancellation statements.

---

## 11. No double counting: parent integration rules

A future implementation should obey the following exact ledger.

1. **Choose the conditioned set `E` once.** Put every already-incorporated odd local prime there, especially the character modulus `n` if its local unit condition is already in the principal model.
2. **Use the same `E` in both `S_E` and `V_E`.** Do not remove a local factor from the Euler product while leaving its inverse density hidden in the archimedean/principal normalization.
3. **Uniform mode only once.** The `(s,d)=(1,1)` term in (3.4) is the unique uniform principal mode. It is not part of `M_arith^E`.
4. **Nonzero arithmetic modes only once.** Use either the full divisor/Ramanujan expansion (3.5), the Euler ladder (5.3), or an equivalent finite projector limit. Do not add these representations to one another.
5. **`k=0` remains separate.** Never reuse the zero-shift Gram/diagonal compensation as a nonzero-shift arithmetic-main subtraction.
6. **Restore before claiming deletion.** If `S_E V_E` is subtracted to make the covariance theorem meaningful, `M_arith^E` must reappear explicitly in the final physical identity unless a theorem or exact opposite term cancels it.
7. **Do not recover signs after positivity.** Any proof of Stage-A smallness or Stage-B extra-log saving must use the physical `W` before a positive norm erases it.

These rules are algebraic consequences of (4.1) and prevent the precise double-counting failure Route316 was designed to expose.

---

## 12. Diagnostic finite checks

`outputs/G674/checker.py` verifies, on exact finite examples:

- the local forbidden-root count and local factors;
- the finite CRT projector identity (6.3);
- exact Euler telescoping (5.2) with rational arithmetic;
- the parity first rung `sigma_2-1=1`;
- conditioned omission of selected odd local primes;
- finite versions of the divisor/Ramanujan Euler expansion;
- sample numerical instances of the elementary tail ledger.

These checks are diagnostic only. The promoted claims above have symbolic proofs.

---

## 13. Classification

| Item | G674 status |
|---|---|
| U1 affine local root count / full singular series | **inherited hostile-certified exact local identity** |
| physical signed coefficient chronology | **inherited hostile-certified / retained** |
| conditioned singular series excluding already-counted odd primes | **PROVED exact normalization** |
| conditioned divisor/Ramanujan formula (3.3)--(3.5) | **PROVED exact identity** |
| arithmetic-centered decomposition (4.1)--(4.3) | **PROVED exact compensation identity** |
| ordered Euler no-double-counting ladder (5.3) | **PROVED exact identity** |
| finite CRT/W projector (6.3) | **PROVED exact identity** |
| uniform Euler-tail bound (7.6) | **PROVED LEMMA** |
| finite local main through `z=L^(1+eta)` has fixed-log relative tail | **PROVED consequence of (7.6)** |
| one giant literal `W(z)` is a good U1 analytic modulus | **NO; implementation no-go/guardrail** |
| an already-retained physical term cancels `M_arith^E` | **NONE FOUND / OPEN** |
| Stage-A signed smallness of `M_arith^E` | **OPEN** |
| strongest currently available centered covariance | **baseline `Q0 P L^-4 (loglog N)^{O(1)}`** |
| Stage-B extra fixed log `L^-delta` | **OPEN** |
| U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 14. Parent-facing reusable statement

> **G674 Stage-A arithmetic-centering lemma.** On every hostile-certified nonzero-shift U1 prime-residual affine cell, fix once and for all the finite set `E` of already-conditioned odd local primes. The conditioned affine singular series admits the exact divisor/Ramanujan expansion (3.3)--(3.5), and the physical uniformly centered packet decomposes exactly as
> \[
> \sum W(I-V_E)
> =\sum W(S_E-1)V_E+\sum W(I-S_EV_E).
> \]
> The first term is an explicit signed arithmetic main that must be restored or canceled; the second is the correct singular-series-centered covariance. The local main can be subtracted without double counting via the ordered Euler telescoping ladder `S_E-1=sum_j S_{j-1}(sigma_j-1)`. Truncating this arithmetic main at primes `<=z` leaves relative Euler error `O_K(L/(z log z)+1/z)`, so `z=L^(1+eta)` gives fixed-log arithmetic-main precision. This is an exact normalization advance, not a proof that the restored main is small. The best presently certified Stage-B bound remains at the `L^-4` raw scale; an additional fixed logarithm is still open.

No whole U1 deletion follows. **Goldbach remains OPEN.**

No Lean/lake command was run. No push was performed.
