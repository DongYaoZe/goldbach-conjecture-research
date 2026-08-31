# G688 TRACE — signed smallness attack on the U1 affine singular-series arithmetic main

Date: 2026-08-31  
Durable child: `goldbach-g688-260831`  
Logical session: `s_444c7495dd367e58f79ca203`

## 0. Protocol and task

Read first:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G688.md`, SHA-256 `57cab21659c8708a4f00e98ab0f8fdb235b457666771ec2dd16889957c88a983`.

The task asks for a direct attack on the signed Stage-A arithmetic main

\[
\mathcal M_{\rm arith}
=\sum_\omega W_\omega
\bigl(\mathfrak S_\omega-1\bigr)\mathcal V_\omega
\]

before positivity, with fixed adversarial even target `N`, exact physical material/root-number/one-count signs retained, and no confusion between exact subtraction and an actual smallness theorem.

No blindness fence is stated for G688.

Hard constraints obeyed:

- fixed adversarial `N`; no target average;
- no Lean/lake;
- no push;
- Goldbach-workspace writes only under `outputs/G688`;
- no sign is reused after a positive norm;
- exact finite computation is used only diagnostically.

The exact registered durable child is `goldbach-g688-260831`, which was bound successfully.

## 1. Hostile-certified starting inputs

Read and used:

- Route315, SHA-256 `73d4847ae3a323cfbe8817df592141ecb0aaa50471918bb4343cd3adf4ba9141`;
- Route316, SHA-256 `fc0a299bf9b65fe507226d72f6446e5e131c2f8ed27d7bd5a531ef3db5cbbbcc`;
- Route330, SHA-256 `494588ae253a1fd519e081591c6c14250407f151e056d2be2d3efcdeb52c9ee2`;
- Route335, SHA-256 `23fbb678664406a11e56480769496c16910031e36268b59924e23c53cff0ae25`;
- G583 RESULT, SHA-256 `6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b`;
- G628 RESULT, SHA-256 `ce135378d3e58026e3fbc154896fce87ae906166b6c1cf237b00bfdfb19b2773`;
- G646 RESULT, SHA-256 `993a90f3961877ec06df354cf6101cd951ffa5d8e6d4b3d13cff2f48ce1ecfc0`;
- G650 RESULT, SHA-256 `0eaa71e271cb0baa856c67413408f8bb2cb3202f77c0777036f4c6db41095f27`;
- G657 RESULT, SHA-256 `7b5ad5210b4d9c8cc8e47c76fdf445d574d9cd75e7e39a1ac26e2c2071ed2892`;
- G658 RESULT, SHA-256 `7d04d9e1b0cb1ccc6042cdb63691427e1b94f5f3939d9e4df8212000ae683744`;
- G671 RESULT, SHA-256 `d5b99e33021fb619e1bd0d9c734793fbccf8ee471cc3afb2e74d548ed3600aaa`;
- G674 RESULT, SHA-256 `7fdffcf545444de2b2aa31e52cf7c79c10e3550d294dcd2ee216926caaeecdcd`.

No new external theorem is imported positively in G688. The new result below is elementary local arithmetic plus exact algebra on the already hostile-certified packet. Thus there is no new primary-theorem interface to audit.

## 2. Re-derivation of the arithmetic main

On one legal nonzero-shift affine cell, after material gcd descent,

\[
e=(h_1,h_2)\mid k,
\qquad h_i=e a_i,
\qquad(a_1,a_2)=1,
\qquad c=k/e\ne0.
\]

On the prime-residual version write

\[
A=a_2r_1,
\qquad B=a_1r_2,
\qquad C=cn,
\]

so

\[
Ap_1-Bp_2=C,
\qquad(A,B)=1,
\qquad(AB,C)=1,
\qquad 2\mid ABC.
\]

The same low-prime algebra applies on prescribed-window residual cells for primes below all macroscopic residual/hard-prime windows.

The two-linear-form local factor is obtained directly from the number of forbidden residue classes:

\[
\sigma_\ell(A,B,C)
=\frac{1-\nu(\ell)/\ell}{(1-1/\ell)^2},
\]

where `nu(ell)=1` if `ell|ABC` and `nu(ell)=2` otherwise. Hence

\[
\sigma_\ell=
\begin{cases}
\ell/(\ell-1),&\ell\mid ABC,\\
\ell(\ell-2)/(\ell-1)^2,&\ell\nmid ABC.
\end{cases}
\]

and admissibility gives `sigma_2=2`.

Multiplying the local factors reproduces the hostile-certified Route316 singular series. Equivalently, expanding the generic local factor with Ramanujan sums reproduces

\[
\mathfrak S
=\sum_{s\mid \operatorname{rad}|AB|}\frac{\mu^2(s)}{\phi(s)}
\sum_{\substack{d\ge1\\(d,AB)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
\]

The unique `(s,d)=(1,1)` term is `1`, exactly the uniform principal mode. Therefore the arithmetic main after uniform principal centering is exactly

\[
\mathcal M_{\rm arith}
=\sum_\omega W_\omega
(\mathfrak S_\omega-1)\mathcal V_\omega.
\]

This is a re-derivation, not an assumption that the fixed-target affine prime-pair incidence has a Hardy--Littlewood asymptotic.

## 3. First attempted mechanism: low-mode equidistribution

The natural Stage-A hope is that the nontrivial small-prime modes of `S-1` oscillate as the material slopes `a_1,a_2` and hard prime `n` move.

The hard-prime part fails immediately for low modes: with `C=cn` and low `d<n`, `(d,n)=1`, so `c_d(cn)=c_d(c)`. Thus the low Ramanujan factor is coherent across `n`.

The material-residue average is subtler. I therefore computed the exact local projection on the **physical primitive material residue domain** rather than treating `a_1,a_2` as two unrestricted random residues.

## 4. New exact local-projection lemma

Fix an odd prime `ell` below all macroscopic residual and hard-prime windows and outside any already-conditioned set `E`.

### 4.1 `ell` does not divide `c`

Since `(a_1,a_2)=1`, the legal residue domain modulo `ell` is

\[
\mathcal D_\ell
=\{(a_1,a_2)\bmod\ell:(a_1,a_2)\ne(0,0)\}.
\]

There are `ell^2-1` residue pairs. Exactly `2(ell-1)` have one zero coordinate and `(ell-1)^2` have neither zero.

On one-zero pairs, `ell|AB`, so

\[
\sigma_\ell=\frac\ell{\ell-1}.
\]

On nonzero/nonzero pairs, `ell\nmid ABC`, so

\[
\sigma_\ell=\frac{\ell(\ell-2)}{(\ell-1)^2}.
\]

Therefore the exact uniform mean on the physical primitive residue domain is

\[
\boxed{
\overline\sigma_\ell
=\frac{\ell^2}{\ell^2-1}>1.
}
\tag{G688.1}
\]

Let

\[
X_i=1_{\ell\mid a_i}.
\]

On `D_ell`, `X_1X_2=0`, and the exact centered formula is

\[
\boxed{
\sigma_\ell
=\frac{\ell^2}{\ell^2-1}
+\frac\ell{(\ell-1)^2}
\left(X_1+X_2-\frac2{\ell+1}\right).
}
\tag{G688.2}
\]

The second term has zero mean on `D_ell`.

Its exact variance is

\[
\boxed{
\operatorname{Var}_{\mathcal D_\ell}(\sigma_\ell)
=\frac{2\ell^2}{(\ell-1)^3(\ell+1)^2}
\asymp \frac2{\ell^3}.
}
\tag{G688.3}
\]

Thus the centered odd-prime fluctuations have summable local variance. Merely adding more low primes does not produce a divergent logarithmic variance budget.

### 4.2 `ell` divides `c`

Now `ell|C`. Since `(AB,C)=1`, both `a_1,a_2` are units modulo `ell`. Hence

\[
\boxed{
\sigma_\ell=\frac\ell{\ell-1}
}
\tag{G688.4}
\]

on the entire legal residue domain. There is no residue fluctuation at all.

### 4.3 Parity

The parity factor is likewise constant on each admissible nonzero-shift cell:

\[
\boxed{\sigma_2=2.}
\tag{G688.5}
\]

If `2|c`, `(AB,C)=1` forces both material slopes odd. If `c` is odd, admissibility forces `2|AB`, and primitive material residues give the complementary parity branch. In either case parity belongs to the constant projection, not to a centered residue discrepancy.

## 5. Finite CRT constant projection

Let `P` be any finite set of unconditioned odd primes below the macroscopic variables. On the product primitive material residue domain, CRT makes the local coordinates independent. Therefore the exact mean of the finite singular-product kernel is

\[
\boxed{
\mathfrak A_{\mathcal P}(c)
=2
\prod_{\substack{\ell\in\mathcal P\\\ell\mid c}}
\frac\ell{\ell-1}
\prod_{\substack{\ell\in\mathcal P\\\ell\nmid c}}
\frac{\ell^2}{\ell^2-1}.
}
\tag{G688.6}
\]

If a finite odd set `E` was already conditioned elsewhere, simply omit those primes from (G688.6). If parity has separately been conditioned in a different normalization, omit the leading `2`; in the Route316 flat normalization parity is present.

For the unconditioned full odd-prime product, the classical Euler product at `s=2` gives the calibration

\[
\boxed{
\mathfrak A(c)
=\frac{\pi^2}{4}
\prod_{\substack{\ell\mid c\\\ell>2}}
\left(1+\frac1\ell\right).
}
\tag{G688.7}
\]

This closed form is only a calibration of the local-residue constant projection; G688 does not need it as an analytic theorem for the physical packet.

## 6. Exact constant-plus-centered decomposition of Stage A

Fix a finite low-prime set `P` and let

\[
\mathfrak S_{\mathcal P,\omega}
=\prod_{\ell\in\mathcal P\cup\{2\}}\sigma_{\ell,\omega}
\]

with any already-conditioned primes omitted consistently. Define

\[
F_{\mathcal P,\omega}^{\circ}
:=\mathfrak S_{\mathcal P,\omega}
-\mathfrak A_{\mathcal P}(c_\omega).
\]

Then, as an identity on each physical cell,

\[
\boxed{
\mathfrak S_{\mathcal P,\omega}-1
=
\bigl(\mathfrak A_{\mathcal P}(c_\omega)-1\bigr)
+F_{\mathcal P,\omega}^{\circ}.
}
\tag{G688.8}
\]

`F_P^circ` has zero mean only with respect to the **uniform CRT primitive material residue measure**. No claim is made that the actual physical coefficient `W` is uniform under that measure.

Let

\[
X_c
:=\sum_{\omega:\,c_\omega=c}W_\omega\mathcal V_\omega.
\tag{G688.9}
\]

Since `c=k/e` and `k` is bounded on the equality packet, only `O(1)` nonzero integers `c` occur. Summing (G688.8) gives

\[
\boxed{
\mathcal M_{\rm arith}^{\mathcal P}
=
\sum_c
\bigl(\mathfrak A_{\mathcal P}(c)-1\bigr)X_c
+
\sum_\omega W_\omega
F_{\mathcal P,\omega}^{\circ}\mathcal V_\omega.
}
\tag{G688.10}
\]

This is the main new structural output.

A signed large sieve or dispersion argument which only kills the zero-mean nonconstant residue modes in the second term of (G688.10) **does not control Stage A**. It leaves the first term, whose coefficients are fixed `O(1)` arithmetic constants and, in the flat normalization, are bounded away from zero already by parity.

## 7. Why the obvious physical signs do not kill the constant projection

### Residual Möbius sign

On the prime-residual Route316 component, `mu(r_1)mu(r_2)=+1` exactly. On a squarefree prescribed-window residual with exactly `J` primes, each copy has `mu(r_i)=(-1)^J`, so again the covariance pair has product `+1`. Deterministic one-count supplies no alternating sign.

Thus residual Möbius arithmetic does not kill `X_c`.

### Hard-prime average

The constant projection (G688.6) is independent of the hard prime `n`; the low Ramanujan coherence `c_d(cn)=c_d(c)` is the same obstruction in the divisor basis. A hard-prime average cannot cancel the local constant by arithmetic sign alone.

### Root numbers

The hostile-certified root-number calculation reassembles the reciprocal kernel. In the same-character energy the normalized root number meets its conjugate. No independent root-number sign survives to cancel the constant arithmetic projection.

### Swap and shift sign

The physical swap sends

\[
(A,B,C,c)\mapsto(B,A,-C,-c)
\]

and conjugates the physical coefficient. The arithmetic constant satisfies

\[
\mathfrak A_{\mathcal P}(-c)=\mathfrak A_{\mathcal P}(c).
\]

Hence the `c,-c` orbit contributes a real part, not an odd cancellation. The `k=0` geometric compensation has disjoint support and cannot be reused.

### Material coefficient

This leaves the genuinely signed/complex material/smooth coefficient. The project certifies decay and weighted `L1` bounds for `c_h`, but no zero-mean identity or multiplicative orthogonality against these local modes. Reverse material Poisson reconstructs the original fixed-target equation, so it is not a free source of cancellation.

Therefore `X_c` is a genuine new signed covariance target, not an already-zero coefficient.

## 8. Relation to the exact full Euler main

G674 proves an elementary Euler-tail estimate. On a fixed compact normalized cell, truncating at

\[
z=L^{1+\eta}
\]

makes the relative omitted singular-series tail

\[
O\left(\frac{L^{-\eta}}{\log L}\right).
\]

Thus the full Stage-A problem may be reduced, at arithmetic-bookkeeping precision, to a finite low-mode problem plus a fixed-log-small Euler tail. However the corresponding primorial is too large to use as one physical congruence modulus. The reduction must remain in Euler/Ramanujan mode language.

The new point from G688 is that even an ideal treatment of every **centered** low mode leaves the constant projection in (G688.10). Hence Euler truncation plus an ordinary nonprincipal large sieve is insufficient by itself.

## 9. Sharpened successor theorem

A sufficient Stage-A route can now be split into two genuinely different signed estimates.

### A0. Constant material-residue projection

For each bounded nonzero `c` occurring physically, prove for some fixed `delta>0`

\[
\boxed{
|X_c|
=\left|
\sum_{\omega:c_\omega=c}
W_\omega\mathcal V_\omega
\right|
\ll
Q_0P L^{-4-\delta}.
}
\tag{G688.11}
\]

The finite number of `c` values costs no logarithm. This theorem must retain the original signed linear cross-slope/cross-hard-prime packet; it is of the same qualitative type as the Route335/G687 J=7 successor target.

### A1. Centered local arithmetic modes

After subtracting the exact constants `A_P(c)`, prove the same fixed-log gain for

\[
\sum_\omega W_\omega
F_{\mathcal P,\omega}^{\circ}\mathcal V_\omega,
\]

uniformly through a low-prime truncation whose Euler tail is already fixed-log small.

The first-order odd-prime mode at `ell\nmid c` is explicitly

\[
\frac\ell{(\ell-1)^2}
\left(
1_{\ell\mid a_1}+1_{\ell\mid a_2}-\frac2{\ell+1}
\right),
\]

so A1 can be phrased as a signed material-divisibility discrepancy theorem rather than a vague singular-series estimate.

G688 proves neither A0 nor A1 at the required logarithmic strength. It proves that A0 cannot be skipped.

## 10. Exact diagnostics

`outputs/G688/checker.py` and `checker.txt` preserve dependency-free exact checks of:

1. local mean formula (G688.1);
2. centered formula (G688.2);
3. variance (G688.3);
4. constant local factor for `ell|c`;
5. finite CRT product mean (G688.6);
6. numerical convergence toward (G688.7).

The successful output ends:

`ALL G688 CHECKS PASS`.

An earlier transient diagnostic attempted to import `sympy` and failed because that module is absent in the Local Shell Python environment. The dependency-free rerun passed; no mathematical conclusion depended on the failed attempt.

## 11. Final classification

- exact re-derivation of the arithmetic-centering functional: **proved algebra / inherited hostile geometry**;
- local material-residue mean (G688.1): **proved_lemma**;
- centered odd-prime formula and variance (G688.2)--(G688.3): **proved_lemma**;
- `ell|c` constant mode and parity constant mode: **proved_lemma**;
- finite CRT constant projection (G688.6): **proved_lemma**;
- infinite-product calibration (G688.7): **exact classical Euler-product calibration; not needed as a packet theorem**;
- constant-plus-centered Stage-A decomposition (G688.10): **proved algebraic reduction**;
- automatic cancellation of Stage A by low-mode equidistribution: **refuted as a mechanism**;
- automatic cancellation by residual Möbius, hard-prime averaging, root numbers, swap, or `k=0`: **NO, by exact hostile-certified sign/support ledger**;
- A0 constant-projection fixed-log estimate: **open**;
- A1 centered-mode fixed-log estimate: **open**;
- Stage-A signed smallness of full `M_arith`: **OPEN**;
- U1 J=7 closure: **OPEN**;
- Goldbach conjecture: **OPEN**.
