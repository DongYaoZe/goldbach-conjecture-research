# G982 RESULT — hostile reconciliation of G915/G916 and promotion-grade centered Stage-A A1 theorem

Date: 2026-09-01
Durable child: `goldbach-g982-260901`
Logical session: `s_83e443109064c51b04bd7553`

## Executive verdict

\[
\boxed{\textbf{PROMOTION PASS AFTER ONE TERMINOLOGY/COORDINATE REPAIR.}}
\]

G982 reconciles the now-frozen hostile repair G915 with the now-frozen strict-blind duplicate G916 in the exact divisor coordinates of the Stage-A material problem.

The two arguments agree on the real analytic mechanism:

1. the actual Route125 material coefficient is a sampled smooth Fourier transform on scale `H`;
2. its restriction to divisibility progressions has bounded-variation discrepancy `O(L^C)`;
3. opening the exact primitive projector and material Euler factors produces an explicit three-divisor density sum;
4. the **full finite-Euler divisor-density coefficient** factors prime by prime and reconstructs the already-defined constant projection `\mathfrak A_{E,z}(c)`;
5. physical primitive/local-divisor tails are power-small;
6. after the centered main is canceled before positivity, G819 restoration costs only fixed logarithms.

There is one literal mismatch which must be removed from any promotion statement. If one first imposes the integer-size truncation
\[
d_0,d_1,d_2\le D,
\qquad D=H^{1/10},
\]
the resulting scalar does **not** factor prime by prime and is not exactly `\mathfrak A_{E,z}(c)`. This is the G915 counterexample and it also applies to the wording in G916 Section 5.

The correct hierarchy is:

\[
\boxed{
\begin{array}{c}
\text{full divisor closure over a finite Euler prime set }p\le z\\
\Downarrow\ \text{exact}\\
\mathfrak A_{E,z}(c),
\end{array}}
\tag{982.1}
\]

whereas

\[
\boxed{
\text{integer-size }D\text{-truncated divisor main}
=
\mathfrak A_{E,z}(c)\times\text{truncated primitive baseline}
+O(D^{-1/2}L^{O(1)}).
}
\tag{982.2}
\]

Only after the high-Euler tail is restored does `\mathfrak A_{E,z}(c)` become the full `\mathfrak A_E(c)` to the desired fixed logarithmic precision.

The new independent ledger below confirms that this correction costs exactly the same binding scale as the physical local-divisor tail. With
\[
D=H^{1/10},
\]
all non-Euler-tail errors satisfy
\[
\boxed{
H^{-1/20}L^{O(1)}
}
\tag{982.3}
\]
relative to the natural Stage-A material mass, with every other displayed power strictly smaller.

Consequently the promotion-grade theorem is
\[
\boxed{
|\mathcal A_1|
\ll
Q_0P L^{-4}H^{-1/20+o(1)}
+Q_0P L^{-4-A}
}
\tag{982.4}
\]
for every prescribed fixed `A>0`, after the fixed smooth/projective/Euler margins are chosen, uniformly for one fixed adversarial sufficiently large even `N` on a fixed compact strict prime-residual U1 equality cell.

Since
\[
H=N^{\beta-1/2},
\qquad \frac9{16}<\beta<\frac7{12}
\]
with fixed positive distance from the endpoints, `H` is a fixed positive power of `N`. Thus (982.4) implies arbitrary prescribed fixed logarithmic saving on the same fixed cell. In particular there is a cell-fixed `\delta>0` such that
\[
\boxed{
|\mathcal A_1|\ll Q_0P L^{-4-\delta}.
}
\tag{982.5}
\]

Therefore:

\[
\boxed{
\textbf{G915 repair: PASS.}\quad
\textbf{G916 strict-blind mechanism: PASS after wording repair.}\quad
\textbf{A1: CLOSED / promotion-grade.}
}
\]

The constant Stage-A mode `A0/\mathcal X_0` is untouched. Whole U1 equality and binary Goldbach remain OPEN.

---

## 1. Evidence gate and chronology

Before positive use, G982 independently checked read-only status and SHA-256 sidecars for the relevant inputs. The principal final hashes are:

```text
G819  4d5c8df2df3c075d5d605baad0d9c049ef6354c077aebaa74fba211da971e3f9
G820  09978d9eea25ba27de7dc1d2341d5ee3bd897ef0753dadae709b69cfb25a57fc
G864  41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028
G865  c7542c09299bc1923147cb3fc7346fd463b79a35dbcc6b8ad796e68a19653cc8
G688  5b9cf7aaa42903e550531c00d2e99ef80ba033515e0f629f509cdc56a33287f0
G703  4a875f7ad34a827c2451436e2abb7c22d1a8d25c1ea1e0c0dc94b078bc5e92f8
G674  7fdffcf545444de2b2aa31e52cf7c79c10e3550d294dcd2ee216926caaeecdcd
G915  961f9c6d6e919a7e8e73e5b6007982a353bf27da354c66909faa77934abb3bb3
G916  d597b9a3e2638f5a46bf08ef5c869e7d6b9977cfe46a353c6dc309fcc0e6f68f
```

G916's strict-blind provisional was frozen before its post-fence comparison with G865:

```text
G916 PROVISIONAL
758e20a09cce414e0adbe9d2063be38ac0fd747bc1ec11323cceb803d29f9ee3
```

Thus G916 is genuine independent evidence for the Poisson/BV/divisor mechanism even though its final wording inherited the same cutoff ambiguity later exposed by G915.

No unfinished sibling is used positively. No new external analytic theorem is imported by G982. The promoted work below is exact divisor algebra, elementary bounded-variation/Abel summation and elementary coefficient-tail estimates on frozen project geometry. No target average is introduced.

---

## 2. Exact Stage-A object and physical coefficient

Fix one compact strict prime-residual U1 equality cell at one adversarial sufficiently large even target `N`. Write
\[
L=\log N,
\qquad
Q_0=N^{1/2},
\qquad
P=N^\beta,
\qquad
H=N^{\beta-1/2},
\qquad
R=H^2,
\tag{982.6}
\]
with fixed
\[
\frac9{16}<\beta<\frac7{12}.
\]

The centered Stage-A term is G820's exact quantity
\[
\boxed{
\mathcal A_1
=
\sum_c\sum_{\omega:c_\omega=c}
W_\omega
\bigl(\mathfrak S_{E,\omega}-\mathfrak A_E(c)\bigr)
\mathcal V_{E,\omega}.
}
\tag{982.7}
\]

For bounded nonzero shift quotient `c=k/e`, write
\[
h_i=e a_i,
\qquad (a_1,a_2)=1,
\]
and on the prime-residual shell
\[
A=a_2r_1,
\qquad B=a_1r_2,
\qquad C=cn.
\tag{982.8}
\]

G864 derives the actual Route125 material coefficient before positivity:
\[
\boxed{c_h=\widehat W(h/H_q),\qquad H_q\asymp H,}
\tag{982.9}
\]
up to the already-legal bounded smooth/Stieltjes superpositions. Combining this with G819's compact projective modes gives one-side material sequences `f(a)` satisfying
\[
\boxed{
\|f\|_{BV}
:=\|f\|_\infty+
\sum_a|f(a+1)-f(a)|
\ll L^C.
}
\tag{982.10}
\]

For every integer `m`, discrete Abel summation gives
\[
\boxed{
F_f(m):=\sum_{m\mid a}f(a)
=
\frac{F_f(1)}m+O(L^C),
}
\tag{982.11}
\]
with the corresponding fixed-local-state version after CRT. This comparison does not require `F_f(1)` itself to be small. That is why the argument closes centered `A1` without touching the coherent constant mode `A0`.

---

## 3. Exact divisor coordinates

For the unconditioned odd material primes use
\[
\lambda(d)
=
\mu^2(d)
\prod_{p\mid d}\frac1{p-2}.
\tag{982.12}
\]
The material local multiplier is
\[
F_z(a)
=
\sum_{\substack{d\mid a\\p\mid d\Rightarrow p\le z}}
\lambda(d),
\tag{982.13}
\]
where primes already conditioned in `E`, parity and primes dividing bounded `c` are handled as fixed local states rather than inserted inconsistently into (982.13).

Open the exact primitive material condition:
\[
1_{(a_1,a_2)=1}
=
\sum_{d_0\mid a_1,\ d_0\mid a_2}\mu(d_0).
\tag{982.14}
\]

For two slow material weights `f,g`, the finite-Euler material expression is therefore exactly
\[
\boxed{
S_z
=G_z
\sum_{d_0,d_1,d_2}
\mu(d_0)\lambda(d_1)\lambda(d_2)
F_f([d_0,d_1])F_g([d_0,d_2]),
}
\tag{982.15}
\]
and its primitive baseline is
\[
\boxed{
T=
\sum_{d_0}\mu(d_0)F_f(d_0)F_g(d_0).
}
\tag{982.16}
\]
Here `G_z` contains the fixed generic/c-conditioned finite local factors in the same normalization as `\mathfrak A_{E,z}(c)`.

These are the exact coordinates in which G915 and G916 must be compared.

---

## 4. The terminology reconciliation

Three objects must not be conflated.

### 4.1 Full finite-Euler density coefficient

Replace every divisibility sum in (982.15) by its density main:
\[
F_f(m)\mapsto F_f(1)/m,
\qquad
F_g(m)\mapsto F_g(1)/m,
\]
and sum over **all squarefree products generated by the chosen finite set of Euler primes**. Denote the resulting coefficient by `C_{z,\infty}` and the analogous primitive coefficient by `B_\infty`.

Then the sums are finite product sets in their prime coordinates and factor exactly:
\[
\boxed{
G_zC_{z,\infty}
=
\mathfrak A_{E,z}(c)B_\infty.
}
\tag{982.17}
\]

This is the exact statement G916's prime-by-prime local calculation genuinely proves.

### 4.2 Integer-size divisor truncation

Now instead restrict
\[
d_0,d_1,d_2\le D.
\]
Call the density coefficients `C_{z,D}` and `B_D`. The set
\[
\{d:d\le D\}
\]
is not a product set in prime coordinates: products of individually allowed low primes may exceed `D`. Hence no prime-by-prime factorization is exact.

The correct statement is
\[
\boxed{
G_zC_{z,D}
-
\mathfrak A_{E,z}(c)B_D
=O(D^{-1/2}L^C).
}
\tag{982.18}
\]

This is the G915 repair, rederived below.

### 4.3 Full constant projection

Finally, `\mathfrak A_E(c)` is the infinite/complete conditioned constant projection. The finite Euler product satisfies the inherited G674/G688 tail estimate; taking
\[
z=L^{1+\eta}
\]
with enough fixed margin makes
\[
\mathfrak A_{E,z}(c)-\mathfrak A_E(c)
\]
smaller than any required fixed logarithmic restoration error.

Thus the safe vocabulary is:

\[
\boxed{
\begin{array}{ll}
\text{full finite-Euler main} & =\mathfrak A_{E,z}(c)\quad\text{exactly};\\
D\text{-size-truncated main} & =\mathfrak A_{E,z}(c)\quad\text{only up to }O(D^{-1/2}L^C);\\
\mathfrak A_{E,z}(c) & =\mathfrak A_E(c)\quad\text{only after Euler-tail restoration}.
\end{array}}
\tag{982.19}
\]

This removes the entire G915/G916 language mismatch.

---

## 5. Exact one-prime divisor-coordinate verification

The reconciliation is visible already at one unconditioned odd prime `p\nmid c`. Put
\[
\lambda_p=\frac1{p-2}.
\]
The primitive density baseline is
\[
B_p=1-p^{-2}.
\tag{982.20}
\]
The full local divisor-density coefficient from the eight states
\[
d_0,d_1,d_2\in\{1,p\}
\]
is
\[
\begin{aligned}
C_p
&=\left(1+\frac{\lambda_p}{p}\right)^2
-rac{(1+\lambda_p)^2}{p^2}\\
&=\frac{(p-1)^2}{p(p-2)}.
\end{aligned}
\tag{982.21}
\]
The generic affine local factor is
\[
g_p=\frac{p(p-2)}{(p-1)^2}.
\tag{982.22}
\]
Therefore
\[
\boxed{
g_p\frac{C_p}{B_p}
=
\frac{p^2}{p^2-1},}
\tag{982.23}
\]
which is exactly the G688/G703 primitive local constant projection.

For `p|c`, physical support forces both material slopes to units and the local factor is already constant `p/(p-1)`. Parity and already-conditioned primes are fixed/deleted consistently. Thus (982.17) matches the literal `\mathfrak A_{E,z}(c)` and not an invented alternative mean.

---

## 6. Exact hostile counterexample to truncated equality

Take finite low-prime set
\[
\{3,5\}
\]
and integer cutoff
\[
D=5.
\]
The allowed size-truncated divisors are only
\[
1,3,5;
\]
the cross-prime divisor `15` is absent.

Exact rational arithmetic gives
\[
C_{D}=\frac{2783}{2025},
\qquad
B_D=\frac{191}{225},
\qquad
G=\frac{45}{64},
\qquad
\mathfrak A_{\{3,5\}}=\frac{75}{64}.
\tag{982.24}
\]
Hence
\[
\boxed{
GC_D-\mathfrak A_{\{3,5\}}B_D
=-\frac{41}{1440}\ne0.
}
\tag{982.25}
\]
Equivalently the normalized truncated scalar is
\[
\frac{GC_D}{B_D}
=
\frac{13915}{12224}
=1.138334424\ldots,
\tag{982.26}
\]
whereas
\[
\mathfrak A_{\{3,5\}}
=
\frac{75}{64}
=1.171875.
\tag{982.27}
\]

When `D` is enlarged to `15`, all divisors generated by the finite prime set return and exact factorization is restored.

Therefore the literal sentence in G916 that the `d_0,d_1,d_2\le D` finite small-state scalar is exactly `\mathfrak A_{E,z}(c)` is **REFUTED**, even though G916's full local Euler-ratio computation and overall A1 mechanism remain valid after (982.18) is inserted.

---

## 7. Independent proof of the deterministic cutoff mismatch

Let `C_{z,\infty},B_\infty` be the full finite-Euler density coefficients and `C_{z,D},B_D` their size-truncated versions. By (982.17),
\[
G_zC_{z,\infty}=\mathfrak A_{E,z}(c)B_\infty.
\]
Therefore
\[
\begin{aligned}
G_zC_{z,D}-\mathfrak A_{E,z}(c)B_D
&=-G_z(C_{z,\infty}-C_{z,D})\\
&\quad+\mathfrak A_{E,z}(c)(B_\infty-B_D).
\end{aligned}
\tag{982.28}
\]

The primitive tail is
\[
|B_\infty-B_D|
\ll\sum_{d_0>D}d_0^{-2}
\ll D^{-1}.
\tag{982.29}
\]

For a local-divisor tail use
\[
\lambda(d)\le\frac{\tau_3(d)}d,
\qquad
[d_0,d_1]\ge(d_0d_1)^{1/2},
\qquad
[d_0,d_2]\ge d_0.
\tag{982.30}
\]
Then the contribution with `d_1>D` is bounded by
\[
\left(\sum_{d_0}d_0^{-3/2}\right)
\left(\sum_{d_1>D}\frac{\lambda(d_1)}{d_1^{1/2}}\right)
\left(\sum_{d_2\mid P(z)}\lambda(d_2)\right).
\tag{982.31}
\]
For the finite Euler divisor set,
\[
\sum_{d\mid P(z)}\lambda(d)
=
\prod_{p\le z}\left(1+\frac1{p-2}\right)
\ll z^3
\ll L^C,
\tag{982.32}
\]
using only `1/(p-2)\le3/p` and the harmonic bound. Also
\[
\sum_{d_1>D}\frac{\lambda(d_1)}{d_1^{1/2}}
\le
D^{-1/2}\sum_{d_1\mid P(z)}\lambda(d_1)
\ll D^{-1/2}L^C.
\tag{982.33}
\]
The `d_2>D` tail is symmetric. The `d_0>D` portion inside `C` is `O(D^{-1}L^C)` because both lcm denominators are at least `d_0`.

Thus
\[
\boxed{
|G_zC_{z,D}-\mathfrak A_{E,z}(c)B_D|
\ll D^{-1/2}L^C.
}
\tag{982.34}
\]

No probabilistic or external analytic theorem enters this repair.

---

## 8. Independent `H^{-1/20}` ledger

Choose
\[
\boxed{D=H^{1/10}.}
\tag{982.35}
\]
We now list every error at the material stage before projective restoration.

### 8.1 Deterministic density-main mismatch

From (982.34), relative to the natural two-material mass,
\[
\boxed{D^{-1/2}L^C=H^{-1/20}L^C.}
\tag{982.36}
\]
This is binding.

### 8.2 Physical primitive-gcd tail

For `d_0>D`, after the centered main has been isolated one may bound positively:
\[
\sum_{d_0>D}\left(\frac H{d_0}+1\right)^2
\ll H^2D^{-1}+H\log H.
\tag{982.37}
\]
Relative error:
\[
\boxed{D^{-1}L^C+H^{-1}L^C
=H^{-1/10}L^C+H^{-1}L^C.}
\tag{982.38}
\]

### 8.3 Physical local-divisor tails

For either material side,
\[
\sum_a|f(a)|
\sum_{\substack{d>D\\d\mid a}}\lambda(d)
\ll
HL^CD^{-1/2}+L^C(1+\log H)^3.
\tag{982.39}
\]
After restoring the other material side, the relative cost is
\[
\boxed{D^{-1/2}L^C+H^{-1}L^C
=H^{-1/20}L^C+H^{-1}L^C.}
\tag{982.40}
\]
Again the binding exponent is `1/20`.

### 8.4 Small-state Abel errors

On `d_0,d_1,d_2\le D`, insert (982.11). The lcm denominator identity
\[
\sum_{d_0\le D}\frac1{[d_0,d]}
\ll\frac{\tau(d)\log D}{d}
\tag{982.41}
\]
and the elementary `\lambda` sums show:

- a one-Abel-error term is `O(HL^C)` against natural material mass `H^2`, hence relative
  \[
  \boxed{H^{-1}L^C;}
  \tag{982.42}
  \]
- the two-Abel-error term is `O(DL^C)`, hence relative
  \[
  \boxed{D/H^2\,L^C=H^{-19/10}L^C.}
  \tag{982.43}
  \]

Neither approaches the binding `H^{-1/20}`.

### 8.5 Residual and hard-prime local factors

G820's exact factorization also contains `F(r_1)F(r_2)F(n)`. On the prime-residual strict cell,
\[
F(r_i)=1+O(R^{-1}),
\qquad
F(n)=1+O(P^{-1}).
\tag{982.44}
\]
Thus their relative restoration is
\[
\boxed{O(R^{-1}+P^{-1})}
\tag{982.45}
\]
with `R=H^2`, again far below `H^{-1/20}`.

Combining (982.36), (982.38), (982.40), (982.42), (982.43) and (982.45) gives the finite-Euler estimate
\[
\boxed{
|\mathcal A_{1,z}|
\ll
Q_0P L^{-4+C}
\left(
H^{-1/20}+H^{-1/10}+H^{-1}+R^{-1}+P^{-1}
\right).
}
\tag{982.46}
\]

This independently checks the `H^{-1/20}` ledger requested by G982.

---

## 9. Projective restoration and high Euler tail

G819 supplies a fixed-polylogarithmic projective decomposition of the normalized continuous Stage-A shell. The estimates in Section 8 are uniform on every fixed residual/projective/local state:

- normalized smooth coordinates remain in fixed compact sets;
- the material BV norm is `L^{O(1)}`;
- exact primitive gcd and fixed local states are retained;
- one-count remains the physical residual/semiprime selector, not a fictitious material average;
- the residual diagonal is already fixed-power exceptional.

Hence the finite-Euler errors may be restored absolutely only **after** they carry the fixed `H^{-1/20}` power.

For the omitted high Euler factors, G674 gives uniformly on a fixed compact cell
\[
\left|
\log\frac{\mathfrak S_E}{\mathfrak S_{E,\le z}}
\right|
\le
\frac{2K\log N}{z\log z}+
\frac8{z-1}.
\tag{982.47}
\]
Taking
\[
z=L^{1+\eta}
\tag{982.48}
\]
gives relative error
\[
O\!\left(\frac{L^{-\eta}}{\log\log N}\right).
\tag{982.49}
\]
Choose `\eta` and the smooth/projective truncation order after the fixed restoration exponent and after the desired final logarithmic margin `A`. This yields
\[
\boxed{
|\mathcal A_1|
\ll
Q_0P L^{-4}H^{-1/20+o(1)}
+Q_0P L^{-4-A},
}
\tag{982.50}
\]
which is (982.4).

---

## 10. Fixed-cell uniformity

A promotion statement must not hide an `N`-dependent exponent. On a fixed compact strict cell there is a fixed `\kappa>0` with
\[
\beta\ge\frac9{16}+\kappa.
\]
Therefore
\[
H=N^{\beta-1/2}
\ge N^{1/16+\kappa}
\tag{982.51}
\]
and
\[
\boxed{
H^{-1/20}
\le
N^{-1/320-\kappa/20}.
}
\tag{982.52}
\]
This fixed power beats every prescribed fixed negative power of `L` for sufficiently large `N` within the same fixed cell.

Thus one may state either the structurally informative power estimate (982.50), or, after choosing any fixed `A`,
\[
\boxed{
|\mathcal A_1|
\ll_{A,\mathrm{cell}}
Q_0P L^{-4-A}.
}
\tag{982.53}
\]
In particular `A1` has the required fixed extra logarithm. The notation should use a cell-fixed `\delta`, never `\delta_N`.

---

## 11. Reconciliation verdict on G915 versus G916

### What G915 got right

- It found the exact integer-cutoff/product-cutoff mismatch.
- Its `{3,5},D=5` counterexample is exact.
- Its repair (982.34) is sufficient and has the binding `D^{-1/2}` scale.
- It restores the omitted residual/hard local factors explicitly.
- Its final `H^{-1/20}` theorem survives.

### What G916 independently got right

- Its strict-blind Poisson/BV mechanism is independent of G865/G915.
- Its exact one-prime Euler ratio is correct for the **full finite-Euler divisor closure**.
- It correctly identifies the same primitive material constant projection.
- Its conservative final target `H^{-1/20+o(1)}` is compatible with the repaired ledger.
- The stronger `H^{-1/2}` organization in its immutable blind provisional is useful evidence, but remains an unaudited candidate refinement and is not needed for promotion.

### What must be corrected in G916

The sentence

> the finite small-state scalar is precisely `\mathfrak A_{E,z}(c)`

is false if “small-state” means `d_0,d_1,d_2\le D`. It becomes correct only if “finite” means **all squarefree products generated by the selected finite Euler prime set**, with no integer-size cutoff. Under the actual `D` cutoff, insert (982.34).

After this wording/coordinate repair, G915 and G916 are mathematically consistent and jointly strong enough for promotion.

---

## 12. Sign, positivity and one-count chronology

The reconciled theorem respects the project sign ledger.

1. The actual complex material Poisson coefficients remain intact through Abel sampling and finite-Euler main cancellation.
2. The auxiliary primitive Möbius sign in (982.14) is used algebraically to construct the correct primitive density. It is discarded only in an already-isolated positive tail.
3. On the prime-residual covariance pair, residual Möbius signs multiply to `+1`; no residual Möbius cancellation is credited.
4. Root-number and kappa phases already used/reassembled in earlier certified steps are not reused.
5. Deterministic one-count membership remains on the physical residual/semiprime family. It is never converted into an extra material average.
6. Positivity is applied only after the centered main, including the deterministic truncation mismatch, has been isolated as a power-small error.
7. The target `N` remains fixed and adversarial throughout.

No erased sign is spent twice.

---

## 13. Promotion-grade theorem

> **Theorem G982.A1 — reconciled centered Stage-A covariance.** Fix one compact strict prime-residual U1 equality cell and one adversarial sufficiently large even target `N`. Put
> \[
> Q_0=N^{1/2},\qquad P=N^\beta,
> \qquad H=N^{\beta-1/2},
> \qquad \frac9{16}<\beta<\frac7{12},
> \]
> with fixed positive distance from the endpoints. Let
> \[
> \mathcal A_1
> =\sum_c\sum_{\omega:c}
> W_\omega
> (\mathfrak S_{E,\omega}-\mathfrak A_E(c))
> \mathcal V_{E,\omega}
> \]
> be the exact physical centered Stage-A covariance, retaining the actual Route125 Poisson coefficient, primitive material gcd, deterministic one-count/local normalization and all legal pre-positive signs.
>
> Choose `D=H^{1/10}` and a finite Euler cutoff `z=L^{1+\eta}` with `\eta` fixed sufficiently large in terms of the desired final logarithmic margin and the finite restoration budget. The full finite-Euler divisor-density main satisfies
> \[
> G_zC_{z,\infty}=\mathfrak A_{E,z}(c)B_\infty
> \]
> exactly. Its integer-size truncation satisfies
> \[
> G_zC_{z,D}-\mathfrak A_{E,z}(c)B_D
> \ll D^{-1/2}L^{O(1)}.
> \]
> Together with Abel progression errors, physical primitive/local-divisor tails, residual/hard local factors and the high-Euler tail, this gives
> \[
> \boxed{
> |\mathcal A_1|
> \ll
> Q_0P L^{-4}H^{-1/20+o(1)}
> +Q_0P L^{-4-A}
> }
> \]
> for every prescribed fixed `A>0`. Consequently `\mathcal A_1` is arbitrary-fixed-log small on the fixed strict cell, and in particular satisfies `|\mathcal A_1|\ll Q_0P L^{-4-\delta}` for a fixed cell-dependent `\delta>0`.

**Classification:** proved from frozen project inputs plus exact/elementary lemmas in G982. No new literature theorem.

---

## 14. What the theorem does not close

The theorem subtracts and controls only
\[
\mathfrak S_E-\mathfrak A_E(c).
\]
It gives no estimate for the constant channel
\[
\boxed{
\mathcal X_0
=
\sum_c(\mathfrak A_E(c)-1)X_c.
}
\tag{982.54}
\]
The actual one-sided Poisson Archimedean functional in this channel is not forced to vanish; G864/G918-style resonance precisely returns the constant projection rather than another centered factor.

Thus G982 promotes
\[
\boxed{\textbf{A1 CLOSED}}
\]
but does not promote
\[
\boxed{\textbf{A0 CLOSED}.}
\]
Whole U1 equality and Goldbach remain open.

---

## 15. Diagnostic checker

`outputs/G982/checker.py` verifies diagnostically with exact rational arithmetic:

1. the one-prime divisor-coordinate identity (982.23);
2. full finite-Euler divisor closure equals the Euler constant projection times the primitive baseline for several prime sets;
3. the exact `{3,5},D=5` counterexample, including mismatch `-41/1440`;
4. exact factorization returning when `D=15` restores every generated divisor;
5. finite bounded-variation progression discrepancy sanity checks;
6. the exponent hierarchy at `D=H^{1/10}`.

Finite computation is diagnostic only. The infinite theorem is the symbolic argument in Sections 2--13.

---

## 16. Claim ledger

| Claim | G982 status |
|---|---|
| actual physical material coefficient/BV interface | **frozen G864 + G819 input** |
| exact primitive/local divisor coordinates | **proved/inherited exact algebra** |
| full finite-Euler divisor-density main equals `A_{E,z}(c)` after primitive normalization | **PASS / exact** |
| integer-size `D`-truncated main equals `A_{E,z}(c)` exactly | **REFUTED** |
| exact `{3,5},D=5` mismatch | **PASS: `-41/1440`** |
| deterministic truncation mismatch | **PASS: `O(D^-1/2 L^C)`** |
| primitive physical tail | **PASS: `D^-1+H^-1` relative** |
| local-divisor physical tails | **PASS: `D^-1/2+H^-1` relative** |
| Abel small-state errors | **PASS: `H^-1` and `D/H^2` relative** |
| residual/hard local factors | **PASS: `R^-1+P^-1`** |
| `D=H^(1/10)` binding exponent | **PASS: `H^-1/20`** |
| high Euler tail arbitrary fixed-log | **PASS from frozen G674** |
| G915 repair theorem | **HOSTILE RECONCILIATION PASS** |
| G916 strict-blind mechanism | **PASS; wording repaired** |
| G916 blind `H^-1/2` refinement | **candidate refinement only; not promoted** |
| centered Stage-A A1 theorem | **CLOSED / PROMOTION-GRADE** |
| constant Stage-A A0/X0 | **OPEN** |
| whole U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

## Final conclusion

There is no remaining mathematical conflict between G915 and G916 once the word “finite” is typed correctly. The strict-blind duplicate independently found the right physical Poisson/BV/Euler mechanism. The hostile audit correctly noticed that an integer-size cutoff breaks Euler product factorization. The two statements reconcile exactly by inserting the deterministic cutoff error
\[
O(D^{-1/2}L^{O(1)}).
\]
At the conservative choice `D=H^{1/10}`, that error is `H^{-1/20}L^{O(1)}`, exactly the same scale as the already-present physical local-divisor tail. The proof therefore survives unchanged at theorem level.

\[
\boxed{\textbf{A1 is promotion-grade CLOSED after the G915 truncation repair and G916 strict-blind duplicate.}}
\]

\[
\boxed{\textbf{A0, whole U1 equality, and Goldbach remain OPEN.}}
\]
