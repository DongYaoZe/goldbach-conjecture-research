# G979 RESULT — Mellin scale coupling exposes a zero-mode barrier at the unrestricted U1 endpoint

Date: 2026-09-01
Task: `G979`
Durable child: `goldbach-g979-260901`
Logical session: `s_de0895a4150cc7deaccece28`

## Executive verdict

\[
\boxed{\textbf{EXACT LOW-DIMENSIONAL MELLIN/CHARACTER COMPRESSION; SCALE ORTHOGONALITY ALONE DOES NOT CLOSE }\beta=4/7.}
\]

G979 attacks the exact unrestricted squarefree seven-prime residual family at the U1 endpoint

\[
\beta=\frac47,
\qquad
P=N^{4/7},\quad H=N^{1/14},\quad R=N^{1/7},\quad G=N^{5/14},
\qquad RG=N^{1/2},
\]

for one fixed sufficiently large adversarial even target `N`.

The requested low-dimensional transform **does exist**. There are two useful exact versions.

First, after the seven internal prime scales have been recombined into the physical residual integer `r`, the dyadic shell `r\asymp R` can be represented by a **single Mellin variable**. For a smooth compact shell weight `W`,

\[
W(r/R)
=\frac1{2\pi}\int_{\mathbb R}\widetilde W(t)(r/R)^{it}\,dt,
\]

so every exact physical residual sum becomes

\[
\boxed{
\sum_r a_r W(r/R)\mathcal F(r)
=\frac1{2\pi}\int_{\mathbb R}
\widetilde W(t)R^{-it}
\sum_r a_r r^{it}\mathcal F(r)\,dt.
}
\tag{979.1}
\]

Thus the explicit `O((log N)^6)` canonical-cell enumeration is **not intrinsically necessary** merely to impose the product shell.

Second, for a prime hard modulus `n`, the exact centered reciprocal kernel is already a nonprincipal multiplicative-character projector. If `(A,n)=1`, `(x,n)=1`, and

\[
\tau(\chi):=\sum_{y\bmod n}^{*}\chi(y)e_n(y),
\]

then

\[
\boxed{
e_n(A\bar x)+\frac1{n-1}
=\frac1{n-1}
\sum_{\substack{\chi\bmod n\\\chi\ne\chi_0}}
\tau(\chi)\overline{\chi(A)}\chi(x).
}
\tag{979.2}
\]

The principal character disappears exactly because `tau(chi_0)=-1`. Hence project centering is literally **principal multiplicative-character removal**.

Combining (979.1) and (979.2) gives an exact low-dimensional Mellin/character representation of the terminal reciprocal packet. This is genuine new structural compression.

It does **not**, however, recover the six logarithms lost when the prescribed seven prime windows are replaced by the unrestricted family. The sharp obstruction has three layers.

1. The unrestricted physical sum is the **zero mode** in the six relative scale coordinates. Fourier/Mellin Plancherel controls the average energy of all scale frequencies; it does not force the zero frequency to be small. A transform of the scale labels is therefore not itself a cancellation theorem.
2. Irving's primary Type-I proof takes an outer triangle in the grouped short variable before applying the incomplete reciprocal/Weil estimate. Mellin twists have modulus one, so any Mellin decomposition that is ultimately fed back into that same Type-I interface loses the scale interference before the source oscillation is exploited.
3. Even an idealized perfect square-root treatment of all six independent scale directions is quantitatively insufficient in the best hostile-promoted endpoint ledger. The G909/G911 comparison starts from the unrestricted positive exponent `22/5`; a perfect `d`-dimensional root-entropy gain gives
   \[
   E_d=\frac{22}{5}-\frac d2,
   \qquad 0\le d\le6.
   \]
   At the maximum `d=6`,
   \[
   \boxed{E_6=\frac75,}
   \]
   whereas `o(N/log N)` requires an exponent strictly below `-1`. Thus even full six-dimensional root entropy remains short by
   \[
   \boxed{\frac{12}{5}}
   \]
   logarithmic powers, before asking for any strict margin.

There is a second hostile warning from the exact character representation. On the endpoint product support `(r,p)`, the map `(r,p)\mapsto rp` is injective and `rp<n` for sufficiently large `N`. Character Plancherel then gives only

\[
\left|
\sum_{r,p}c_{r,p}
\left(e_n(A\overline{rp})+\frac1{n-1}\right)
\right|
\ll
\left(n\sum_{r,p}|c_{r,p}|^2\right)^{1/2}.
\tag{979.3}
\]

For unit-size coefficients on `K` pairs this is `sqrt(nK)`, while the trivial estimate is `K`. Since even the maximal physical support has

\[
K\ll RG=N^{1/2}<n\asymp N^{4/7},
\]

bare character orthogonality is actually worse than trivial; at maximal support the loss ratio is

\[
\boxed{
\sqrt{\frac n{RG}}=N^{1/28}=H^{1/2}.
}
\tag{979.4}
\]

Therefore the missing theorem is not “use Mellin instead of dyadic cells” and not “apply character Plancherel.” It must be a **pre-triangle residual-averaged reciprocal theorem** which couples the physical unrestricted `r` coefficient to the reciprocal phase before absolute values erase the interference. Equivalently, one may seek a weighted nonprincipal-character/Mellin theorem that beats raw Plancherel by a genuine arithmetic amount while retaining all exact one-count, localizer and sign data.

In the best current G909/G911 comparison normalization, even after granting the fantasy full six-scale root-entropy gain, a successor still needs strictly more than `L^{-12/5}` additional reciprocal cancellation. Relative to the fully positive unrestricted benchmark, the total required new gain remains strictly more than `L^{-27/5}`.

No such theorem is proved here.

\[
\boxed{\beta=4/7\text{ unrestricted }\Omega(r)=7\text{ remains OPEN.}}
\]

Whole U1 equality remains OPEN. Binary Goldbach remains OPEN.

---

## 1. Frozen starting point and chronology

G979 uses the following frozen/hash-valid project results with their stated status labels:

- G818: exact unrestricted squarefree seven-prime canonical partition and the `O(L^6)` entropy;
- G860: unrestricted strict-interior exponent integration and the endpoint whole-shell sparsity `R L^{-1+o(1)}`;
- G909: hostile promotion of the deterministic prescribed-seven-window endpoint, with best endpoint exponent `-8/5`;
- G911: coherent-scale audit, including the residual-sign constancy, Type-I outer-triangle obstruction, terminal divisor gap, and unrestricted comparison exponent `22/5`;
- G912: hostile integration of the unrestricted strict interior and maintained endpoint exclusion.

Here and below

\[
L:=\log N.
\]

The target `N` is fixed throughout. No average over Goldbach targets is introduced.

The physical residual family is

\[
\mathcal R_7(R)
=
\{r\asymp R:\mu^2(r)=1,\ \Omega(r)=7\}.
\tag{1.1}
\]

Every such residual has one unique ordered factorization

\[
r=\pi_1\cdots\pi_7,
\qquad
\pi_1<\cdots<\pi_7,
\tag{1.2}
\]

and

\[
\mu(r)=-1.
\tag{1.3}
\]

The exact one-count is preserved. No cancellation is credited from (1.3) after any positive norm.

---

## 2. Exact one-variable Mellin compression of the aggregate residual shell

Let `W in C_c^infty((0,infty))` be a fixed smooth shell weight and define its Mellin transform on the unitary axis by

\[
\widetilde W(t)
:=\int_0^\infty W(x)x^{-it}\,\frac{dx}{x}.
\tag{2.1}
\]

Mellin inversion gives

\[
W(y)
=\frac1{2\pi}\int_{\mathbb R}\widetilde W(t)y^{it}\,dt.
\tag{2.2}
\]

Hence for every finitely supported physical coefficient `a_r` and every remaining factor `F(r)`, absolutely summable on the physical support,

\[
\sum_r a_r W(r/R)F(r)
=
\frac1{2\pi}
\int_{\mathbb R}
\widetilde W(t)R^{-it}
\sum_r a_r r^{it}F(r)\,dt.
\tag{2.3}
\]

Because `W` is fixed smooth, `widetilde W(t)` decays faster than every fixed power. Any desired polylogarithmic truncation of the Mellin integral can therefore be made with arbitrary fixed logarithmic accuracy.

This proves an exact useful fact:

\[
\boxed{
\text{the aggregate product shell itself requires only one Mellin coordinate.}
}
\tag{2.4}
\]

It does not prove any saving. The twist `r^{it}` has modulus one.

**Classification:** `proved_lemma / exact transform`.

---

## 3. Why the internal scale shape really has dimension six

Put

\[
y_j:=\log\pi_j,
\qquad
s:=y_1+\cdots+y_7=\log r.
\tag{3.1}
\]

For `1<=j<=6`, define the relative coordinates

\[
u_j:=y_j-\frac{s}{7}.
\tag{3.2}
\]

Then

\[
y_j=\frac{s}{7}+u_j\quad(1\le j\le6),
\]

while

\[
y_7
=\frac{s}{7}-\sum_{j=1}^6u_j.
\tag{3.3}
\]

Thus, after the total product scale `s` is fixed, the seven prime scales have exactly six independent linear shape coordinates. This is the continuous counterpart of the `O(L^6)` canonical dyadic entropy.

Consequently:

- one Mellin coordinate is enough if the internal shape has already been completely recombined and only `r\asymp R` remains;
- a transform intended to resolve arbitrary internal scale localizers needs rank six in the relative coordinates;
- a lower-dimensional internal transform leaves positive-dimensional shape fibers unless a separate theorem handles those fibers.

**Classification:** `proved_lemma`.

---

## 4. The unrestricted union is the zero scale-frequency mode

The point is easiest to state in an exact finite model matching the canonical cells.

Let `S_k` be the physical contribution of a canonical six-coordinate scale cell, embedded in a finite six-dimensional box `(Z/MZ)^6`. Define

\[
\widehat S(\xi)
:=
\sum_k S_k e(-k\cdot\xi/M).
\tag{4.1}
\]

Then the complete unrestricted physical union is exactly

\[
\boxed{
\sum_k S_k=\widehat S(0).
}
\tag{4.2}
\]

Parseval gives

\[
\sum_{\xi}|\widehat S(\xi)|^2
=M^6\sum_k|S_k|^2.
\tag{4.3}
\]

But (4.3) does not imply that the special value `widehat S(0)` is small. Indeed Cauchy only gives

\[
|\widehat S(0)|
\le M^3\left(\sum_k|S_k|^2\right)^{1/2}.
\tag{4.4}
\]

If all one knows is the uniform per-cell bound `|S_k|<=B`, then (4.4) is

\[
|\widehat S(0)|\le M^6B,
\tag{4.5}
\]

exactly the positive cell-count bound.

So a Fourier transform of the scale labels merely diagonalizes the bookkeeping. It does not manufacture cancellation at the physical zero mode.

The continuous six-dimensional Mellin/Fourier transform has the identical logical feature: the unrestricted union corresponds to the zero relative-scale frequency. Plancherel controls frequency energy but gives no special zero-mode deficit without an additional analytic theorem.

**Classification:** `proved_lemma / zero-mode barrier`.

---

## 5. Recombining the cells removes explicit entropy but not the positive first moment

Write the exact residual coefficient as the disjoint canonical-cell sum

\[
a_r=\sum_k a_r^{(k)}.
\tag{5.1}
\]

Because the canonical cells are disjoint in the integer `r`,

\[
\boxed{
\sum_r|a_r|
=\sum_k\sum_r|a_r^{(k)}|.
}
\tag{5.2}
\]

Thus one may certainly avoid the phrase “sum `O(L^6)` cell bounds” by recombining first. But any later argument that sees only the `ell^1` norm of the aggregate residual coefficient obtains the same positive mass.

At the endpoint, the prescribed-window packet has the crucial seven-window density

\[
R L^{-7+o(1)},
\tag{5.3}
\]

whereas the unrestricted whole shell has only

\[
R L^{-1+o(1)}
\tag{5.4}
\]

in the present positive ledger. The six missing logarithms are therefore not merely an artifact of writing six nested dyadic sums: after recombination they are visible as the actual difference between (5.3) and (5.4).

**Classification:** `proved structural observation from exact disjoint support + frozen shell bounds`.

---

## 6. Mellin twists do not survive the current Type-I triangle as cancellation

This is the decisive interface test.

After a Type-I Vaughan grouping, schematically put

\[
\ell=rd.
\tag{6.1}
\]

A one-variable Mellin twist produces a grouped coefficient of the form

\[
\alpha_\ell(t)
=
\sum_{rd=\ell}c(r,d)r^{it}.
\tag{6.2}
\]

A six-relative-scale transform gives analogous unit-modulus phases on the individual residual factors. In every case,

\[
|\alpha_\ell(t)|
\le
\sum_{rd=\ell}|c(r,d)|.
\tag{6.3}
\]

Irving's primary Type-I sum has

\[
W_{A,q}
=
\sum_{\ell\sim L_1}\alpha_\ell
\sum_{m\sim M_1}
 e_q(A\overline{\ell m}),
\tag{6.4}
\]

with the long coefficient equal to `1`. The primary proof begins with

\[
\boxed{
|W_{A,q}|
\le
\sum_{\ell\sim L_1}|\alpha_\ell|
\left|
\sum_{m\sim M_1}e_q(A\overline{\ell m})
\right|.
}
\tag{6.5}
\]

Only after (6.5) is the incomplete reciprocal/Weil estimate applied.

Consequently, applying the existing Type-I lemma pointwise in the Mellin frequency and integrating against `|widetilde W(t)|` can see at most the majorant (6.3). The transform phase is gone before the source oscillatory estimate acts.

Alternatively, if the Mellin frequencies are recombined **before** invoking Irving, one simply returns to the original unrestricted aggregate coefficient and again faces (6.5).

Therefore

\[
\boxed{
\text{Mellin repartition + the existing Irving Type-I lemma gives no cross-scale orthogonality gain.}
}
\tag{6.6}
\]

This does not prove that a stronger pre-triangle reciprocal theorem is impossible. It proves that a transform whose final analytic step is still (6.5) cannot solve G979.

**Classification:** `primary-source theorem-interface no-go`.

---

## 7. Quantitative limit of pure scale square-root orthogonality

Use the strongest hostile-promoted prescribed-window endpoint normalization available in the frozen ancestry: G909 gives exponent

\[
-\frac85.
\tag{7.1}
\]

Replacing prescribed residual density `L^{-7}` by the unrestricted positive density `L^{-1}` shifts this by `+6`, producing the G911 comparison benchmark

\[
E_0=\frac{22}{5}.
\tag{7.2}
\]

Now grant an idealized theorem which gives a perfect square-root gain in `d` genuinely independent scale directions and no other arithmetic gain. Since there are at most six independent relative scale directions, `0<=d<=6`. The best possible exponent in this fantasy is

\[
\boxed{
E_d=\frac{22}{5}-\frac d2.
}
\tag{7.3}
\]

The sequence is

\[
\frac{22}{5},\ \frac{39}{10},\ \frac{17}{5},\ \frac{29}{10},\ \frac{12}{5},\ \frac{19}{10},\ \frac75.
\tag{7.4}
\]

At full six-dimensional root entropy,

\[
E_6=\frac75.
\tag{7.5}
\]

The target `o(N/L)` requires an exponent strictly smaller than `-1`. Hence full root entropy still misses by

\[
\boxed{
\frac75+1=\frac{12}{5}
}
\tag{7.6}
\]

logs before a strict margin is requested.

Equivalently, pure root-entropy closure would require

\[
\frac d2>\frac{27}{5},
\qquad
 d>\frac{54}{5}=10.8,
\tag{7.7}
\]

but the exact scale geometry has only six dimensions.

This is a **comparison diagnostic conditional on the G909/G911 endpoint ledger**, not a lower bound for every conceivable pre-triangle theorem. A theorem can beat (7.3) only by exploiting arithmetic reciprocal cancellation beyond scale-label orthogonality.

**Classification:** `conditional quantitative diagnostic`.

---

## 8. Exact centered multiplicative-character representation

There is nevertheless a useful exact way to expose the reciprocal oscillation before the destructive Type-I triangle.

Let `n` be prime and `(A x,n)=1`. On the multiplicative group `(Z/nZ)^*`, let

\[
\tau(\chi)
=\sum_{y\bmod n}^{*}\chi(y)e_n(y).
\tag{8.1}
\]

Multiplicative Fourier inversion gives

\[
e_n(A\bar x)
=\frac1{n-1}
\sum_{\chi\bmod n}
\tau(\chi)\overline{\chi(A)}\chi(x).
\tag{8.2}
\]

For the principal character,

\[
\tau(\chi_0)
=\sum_{y=1}^{n-1}e_n(y)=-1.
\tag{8.3}
\]

Therefore

\[
\boxed{
K_n(x)
:=e_n(A\bar x)+\frac1{n-1}
=
\frac1{n-1}
\sum_{\chi\ne\chi_0}
\tau(\chi)\overline{\chi(A)}\chi(x).
}
\tag{8.4}
\]

This identity matches the project centered reciprocal kernel exactly: the principal multiplicative character has been removed and nothing else has been approximated.

Combining (8.4) with (2.3) yields, schematically,

\[
\sum_r a_r W(r/R)K_n(rp)
=
\frac1{2\pi(n-1)}
\int_{\mathbb R}\widetilde W(t)R^{-it}
\sum_{\chi\ne\chi_0}
\tau(\chi)\overline{\chi(A)}\chi(p)
\left(\sum_r a_r\chi(r)r^{it}\right)dt.
\tag{8.5}
\]

This is the cleanest low-dimensional transformed theorem interface found by G979.

### Factorization guardrail

Although `chi(r)r^{it}` is completely multiplicative and `r=pi_1...pi_7`, the **full physical coefficient `a_r` is not certified to factor into seven independent one-prime coefficients**. It contains the exact one-count, support, gcd, localizer and target-conditioned data. G979 therefore does not replace

\[
\sum_r a_r\chi(r)r^{it}
\]

by an unjustified product of seven prime sums.

**Classification:** `proved exact transform + one-count guardrail`.

---

## 9. Bare character Plancherel is polynomially too weak

The exact character transform also gives a hostile normalization check.

At `beta=4/7`, take a hard prime modulus

\[
n\asymp P=N^{4/7}.
\]

The terminal physical product satisfies

\[
r\asymp R=N^{1/7},
\qquad
p\asymp G=N^{5/14},
\qquad
rp\asymp N^{1/2}.
\tag{9.1}
\]

For sufficiently large `N`, the giant prime is larger than every possible residual `r` in the fixed shells. Hence if

\[
r p=r'p'
\]

with both `p,p'` in the giant-prime box, unique factorization forces `p=p'` and `r=r'`. Thus `(r,p)->rp` is injective as an integer map.

Also

\[
r p\ll N^{1/2}<N^{4/7}\asymp n,
\tag{9.2}
\]

so after shrinking the fixed dyadic constants in the usual legal way, the products are distinct modulo `n` as well. The same argument applies cellwise and after a bounded fixed subdivision if needed.

For arbitrary coefficients `c_{r,p}`, put

\[
C_\chi:=\sum_{r,p}c_{r,p}\chi(rp).
\tag{9.3}
\]

Character orthogonality then gives

\[
\sum_{\chi\bmod n}|C_\chi|^2
=(n-1)\sum_{r,p}|c_{r,p}|^2.
\tag{9.4}
\]

For prime `n`, every nonprincipal Gauss sum has

\[
|\tau(\chi)|^2=n,
\]

while `|tau(chi_0)|^2=1`. Hence

\[
\sum_{\chi\ne\chi_0}|\tau(\chi)|^2=n(n-2).
\tag{9.5}
\]

Cauchy in (8.4) therefore yields

\[
\left|
\sum_{r,p}c_{r,p}K_n(rp)
\right|
\le
\left(\frac{n(n-2)}{(n-1)^2}\right)^{1/2}
\left((n-1)\sum_{r,p}|c_{r,p}|^2\right)^{1/2},
\]

so

\[
\boxed{
\left|
\sum_{r,p}c_{r,p}K_n(rp)
\right|
\ll
\left(n\sum_{r,p}|c_{r,p}|^2\right)^{1/2}.
}
\tag{9.6}
\]

If `K` pairs carry coefficients of size at most one, (9.6) is `O(sqrt(nK))`, whereas the trivial bound is `O(K)`.

The physical number of distinct products is at most

\[
K\ll RG=N^{1/2}.
\tag{9.7}
\]

Since `n\asymp N^{4/7}`, even at maximal support

\[
\sqrt{nK}/K
\gtrsim
\sqrt{\frac{N^{4/7}}{N^{1/2}}}
=N^{1/28}
=H^{1/2}.
\tag{9.8}
\]

Thus raw multiplicative-character Plancherel is not merely logarithmically insufficient; on this sparse product support it pays a fixed positive power relative to the trivial count.

A successful character implementation must exploit more than orthogonality: it needs arithmetic cancellation in the weighted nonprincipal character family coupled to the actual physical coefficients.

**Classification:** `proved normalization no-go for bare character Plancherel`.

---

## 10. What scale coupling can and cannot do

The results can now be separated cleanly.

### Exact positive structural outputs

G979 proves:

1. the aggregate residual product shell can be represented with one Mellin coordinate;
2. the full internal scale shape has exactly six relative coordinates;
3. the unrestricted union is the zero relative-scale Fourier mode;
4. the centered reciprocal kernel is exactly the nonprincipal multiplicative-character projection (8.4);
5. Mellin and character transforms can therefore be combined exactly before Irving.

### What these transforms do not prove

They do not produce:

- a negative logarithm from a partition of unity;
- cancellation from the constant residual sign `mu(r)=-1`;
- a zero-mode deficit from Parseval alone;
- cross-scale cancellation after returning to Irving's Type-I outer triangle;
- a sufficient endpoint estimate from pure six-dimensional square-root entropy;
- a sufficient endpoint estimate from bare character Plancherel.

Therefore the answer to the task's closing question is

\[
\boxed{
\textbf{NO: scale orthogonality by itself cannot replace the }O(L^6)\textbf{ positive entropy and close the endpoint.}
}
\tag{10.1}
\]

This is a no-go for the specified **orthogonality-only / existing-Type-I mechanism**, not an impossibility theorem for a stronger joint reciprocal operator.

---

## 11. Minimal successor theorem

The correct successor should act before (6.5), keeping the unrestricted residual sum inside the reciprocal oscillation.

A direct theorem target is: for the exact fixed-target terminal packet at

\[
\beta=4/7,
\quad n\asymp N^{4/7},
\quad r\asymp N^{1/7},
\quad p\asymp N^{5/14},
\]

prove, after the already-certified physical restorations and for some fixed `delta>0`, a bound of the form

\[
\boxed{
\sum_{n\asymp P}^{\rm physical}
\left|
\sum_{r\in\mathcal R_7(R)}a_r
\sum_{p\asymp G}^{p\ {m prime}}
 b_p\,
K_n(rp)\,
\Psi_n(r,p)
\right|
\ll
N L^{-1-\delta}.
}
\tag{11.1}
\]

Here:

- `a_r` is the exact unrestricted seven-prime one-count/residual coefficient;
- `b_p` is the physical giant-prime/Von-Mangoldt coefficient;
- `Psi_n` retains the certified smooth/localizer and target-conditioned data;
- all gcd, centering, exceptional-prime and support descendants are retained;
- the `r`-sum stays **inside** the oscillatory norm until the new theorem has used it;
- no average over Goldbach targets is allowed.

An equivalent transformed theorem may start from (8.5) and prove a weighted estimate for

\[
\sum_{\chi\ne\chi_0}
\tau(\chi)\overline{\chi(A)}\chi(p)
\sum_r a_r\chi(r)r^{it}
\tag{11.2}
\]

uniformly over the material Mellin range and the exact physical coefficient class, with substantially more saving than raw Plancherel.

In the best G909/G911 comparison ledger:

- total gain needed relative to the unrestricted positive benchmark is strictly more than `L^{-27/5}`;
- if one gifts the theorem the entire fantasy six-scale root-entropy gain `L^{-3}`, it still needs strictly more than
  \[
  \boxed{L^{-12/5}}
  \]
  additional reciprocal cancellation.

That additional gain must come from the reciprocal arithmetic/operator structure, not from scale-label orthogonality alone.

**Status:** OPEN theorem target.

---

## 12. Primary-source audit

The only external theorem interface used materially in the no-go is Irving's Type-I estimate.

Primary source read directly:

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372, cached project TeX

`outputs/G483/sources/irving-src/kloost_paper2.tex`.

The source was checked at the exact Type-I definition and proof. It assumes the long coefficient `beta_m=1` and writes the outer triangle (6.5) before applying the incomplete reciprocal/Weil estimate. The resulting averaged Type-I lemma is

\[
\sum_{q\asymp Q}|W_{A,q}|
\ll_\varepsilon
(L_1M_1+Q^{3/2}L_1)(AQ)^\varepsilon.
\tag{12.1}
\]

A fresh current arXiv check on 2026-09-01 found the record live; no withdrawal/correction marker affecting this theorem interface surfaced.

No external theorem is used positively to assert a new endpoint saving. The Mellin, Fourier, character and orthogonality identities promoted in G979 are proved directly.

---

## 13. Diagnostics

`outputs/G979/checker.py` is dependency-free and diagnostic only. It verifies:

- exact centered multiplicative-character expansion for several small prime moduli;
- total Gauss-sum energy and principal-character removal;
- multiplicative Plancherel on an injective product set;
- finite multidimensional DFT zero-mode identity and Parseval;
- the ideal scale-dimension ledger `E_d=22/5-d/2` for `0<=d<=6`.

Current output:

```text
PASS centered multiplicative-character expansion maxerr= 1.0925547913453373e-14
PASS multiplicative Plancherel on injective product set relerr= 9.09131049353187e-15
PASS DFT zero-mode identity and Parseval
PASS ideal d-dimensional root-entropy ledger
d_to_exponent= [(0, '22/5'), (1, '39/10'), (2, '17/5'), (3, '29/10'), (4, '12/5'), (5, '19/10'), (6, '7/5')]
full_6d_exponent=7/5; extra_logs_needed_beyond_full_root_entropy=12/5+delta
ALL_G979_DIAGNOSTIC_CHECKS_PASSED
```

Finite computations are evidence only; the promoted mathematical statements above have direct arguments.

---

## 14. Claim classification

| G979 item | status |
|---|---|
| fixed adversarial even target | **PASS** |
| unrestricted `Omega(r)=7` one-count / six scale coordinates | **frozen input + proved coordinate lemma** |
| one-variable Mellin compression of aggregate `r` shell | **proved_lemma** |
| unrestricted scale union is zero relative-frequency mode | **proved_lemma** |
| Parseval alone makes zero mode small | **NO** |
| recombination lowers aggregate positive first moment | **NO** |
| Mellin twists survive existing Irving Type-I triangle as cancellation | **NO / primary-source interface obstruction** |
| ideal `d`-dimensional root-entropy exponent `22/5-d/2` | **conditional comparison diagnostic** |
| full six-dimensional root entropy closes endpoint | **NO in current endpoint normalization; leaves `7/5`** |
| centered reciprocal kernel = nonprincipal multiplicative-character projection | **proved_lemma** |
| bare character Plancherel closes endpoint | **NO; polynomially worse than trivial on sparse product support** |
| exact low-dimensional Mellin/character transform exists | **YES / proved** |
| new pre-triangle reciprocal theorem (11.1)/(11.2) | **OPEN** |
| unrestricted squarefree `Omega(r)=7`, `beta=4/7` | **OPEN** |
| whole U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

> **G979 Mellin-scale endpoint audit.** The `O((log N)^6)` canonical residual-scale enumeration can be removed algebraically: after recombination the physical shell `r~R` has an exact one-variable Mellin representation, while the seven-prime relative scale shape has exactly six independent coordinates. However the unrestricted physical sum is the zero relative-scale Fourier mode, so Plancherel alone supplies no zero-mode deficit. More decisively, Irving's primary Type-I proof triangles the grouped `ell` coefficient before its reciprocal/Weil estimate, and Mellin twists are unit-modulus; any scale transform that ultimately returns to that interface loses its cross-scale interference. Quantitatively, in the hostile-promoted G909/G911 endpoint normalization, even perfect square-root orthogonality in all six scale directions moves the unrestricted benchmark only from `22/5` to `7/5`, still `12/5` logarithmic powers above the `N/log N` threshold. There is nevertheless a useful exact new transform: the centered reciprocal kernel is precisely the nonprincipal multiplicative-character projection, so a Mellin/character pre-triangle theorem can be formulated without the six explicit cell sums. Bare character Plancherel is itself too weak, losing about `N^(1/28)=H^(1/2)` at maximal endpoint support. The minimal successor is therefore a physical residual-averaged reciprocal operator theorem, or its weighted nonprincipal-character/Mellin form, which keeps the unrestricted `r`-sum coherent before positivity and supplies genuine arithmetic cancellation beyond scale orthogonality. The unrestricted `beta=4/7` endpoint, whole U1, and binary Goldbach remain OPEN.

No Lean/lake. No push. All G979 writes are confined to `outputs/G979`.
