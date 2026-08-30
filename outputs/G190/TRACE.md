# G190 TRACE — constructive direct attack on fixed d=3 and bounded d

Date: 2026-08-30  
Durable child: `goldbach-g190-260830`  
Logical session: `s_6da352df95ae137df8fb2f02`  
Goal plan: `9a80c18fe9b94af8bcfd02c7919bc08d`

## 0. Scope and status discipline

Task: starting from
\[
S_{d,w}(N):=\sum_c \mu(c)\Lambda(N-dc)w(c/N)
\]
for fixed odd `d` (especially `d=3`), try a direct Vaughan/Heath-Brown expansion of the von Mangoldt factor *before* Cauchy, and test circle-method, progression, large-sieve, dispersion, trace-function, and Möbius-Fourier routes. The requested target is any uniform
\[
S_{d,w}(N)=o(N/\log N)
\]
for one fixed odd `d` or a bounded/polylogarithmic family. If that cannot be proved, identify the first unavoidable fixed-target correlation and quantify the loss.

All claims below are tagged mentally according to the project protocol. No Goldbach proof is claimed. No almost-all-target theorem is substituted for a fixed-`N` theorem.

No Lean/lake command was used. No push was performed. All writes made by this child are under `outputs/G190/`.

---

## 1. Inputs read

### Project sources

1. `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
2. `tasks/G190.md`, SHA-256 `1f7f92746e462cdc0fa1d0b3a72458a5faee9a3febc20d3cdad74ccfa6906fe9`.
3. `synthesis/PARENT_ROUTE_085_full_centered_minor_only_reduction.md`.
4. `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`.
5. `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`.
6. `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`.
7. `outputs/G162/RESULT.md` and its d=3 survivor classification.
8. `outputs/G164/RESULT.md` and its fixed-target versus target-average audit.
9. `outputs/G11/RESULT.md` for the exact Vaughan and Heath-Brown identities already checked in the Goldbach workspace.

### Primary literature independently inspected

1. R. C. Vaughan, classical Vaughan-identity / prime exponential-sum sources, as bibliographically recorded in G11; the exact four-piece identity used here matches the standard form used in the project and in Helfgott's modern exposition.
2. D. R. Heath-Brown, *Prime Numbers in Short Intervals and a Generalized Vaughan Identity*, Canadian J. Math. 34 (1982), 1365–1377. The point relevant here is the generalized convolution identity, not a fixed-Goldbach-target theorem.
3. H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134. The basic large-sieve interface is quadratic energy of additive Fourier samples.
4. Étienne Fouvry and Maksym Radziwiłł, `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`, *Level of distribution of unbalanced convolutions*. The theorem is an average over an outer modulus family of arithmetic-progression discrepancies.
5. Thomas Wright, `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*. Wright improves the post-dispersion Kloosterman interface when a denominator contains a fixed factor; the main application remains a modulus-averaged progression theorem.
6. Jared Duker Lichtman, `outputs/G112/sources/lichtman/Lichtman_Mobius_shifted_QJM3.tex`, *Averages of the Möbius function on shifted primes*. The introduction explicitly identifies fixed-shift cancellation of Möbius on shifted primes as conjectural and proves an averaged-shift theorem.
7. É. Fouvry, E. Kowalski, P. Michel, *Algebraic trace functions over the primes*. The trace-weight versus Möbius theorem was checked at the primary-source theorem statement. Its power saving excludes the exceptional trace weights; pure additive characters are in the exceptional additive/multiplicative character class. This matters because the direct Fourier representation of `S_{d,w}` only produces additive characters on the Möbius side.
8. 2026 Matomäki–Radziwiłł–Shao–Tao–Teräväinen almost-all short-interval Fourier-uniformity input, as used in G164. Its useful quantifier is almost all interval starts / targets, not the prescribed Goldbach target.

The Fouvry–Radziwiłł and Wright sources were read directly from their TeX sources in the workspace. The trace-function and 2026 Möbius-Fourier theorem statements were checked in their primary online texts during this child audit.

---

## 2. Normalized fixed-d object

Fix a smooth `w` supported in a compact subinterval
\[
\operatorname{supp}w\subset [\eta,(1-\eta)/d]
\]
for some fixed `eta>0`. Thus both
\[
c\asymp N,\qquad n=N-dc\asymp N
\]
on the support. For the first robust Route086 survivor one may take `d=3` and, for example,
\[
\operatorname{supp}w\subset[1/12,1/6].
\]
Then
\[
S_{3,w}(N)=\sum_c\mu(c)\Lambda(N-3c)w(c/N)
\]
is exactly the fixed-small-factor packet isolated by G162/Route094, up to the harmless external factor `log 3` in Route086.

The target `o(N/log N)` is deliberately much weaker than square-root cancellation. The question is whether fixed `d` creates enough exploitable structure to obtain even this logarithmic improvement uniformly for every even `N`.

---

## 3. First control: even d is elementary, odd d is the genuine case

If `N` and `d` are even, then `N-dc` is even. Since `Lambda(n)` is nonzero at an even integer only when `n=2^j`, there are only `O(log N)` possible values of `N-dc` with nonzero von Mangoldt weight, and for each such value there is at most one integer `c`. Therefore
\[
\boxed{S_{d,w}(N)\ll (\log N)^2\qquad(d\ \text{even})}
\]
uniformly in `d` (subject only to the support making the terms meaningful).

This is a genuine positive fixed-`d` estimate but does not address G190's odd `d`, especially `d=3`. For odd `d`, parity allows `N-dc` to run through odd prime values and no analogous collapse occurs.

---

## 4. Direct Fourier/circle representation and its quantitative loss

Put, schematically,
\[
M_w(\alpha)=\sum_c\mu(c)w(c/N)e(\alpha c),
\qquad
L_W(\alpha)=\sum_n\Lambda(n)W(n/N)e(\alpha n),
\]
with `W` chosen to match the reflected support. Fourier inversion gives
\[
S_{d,w}(N)
=\int_0^1 L_W(\alpha)M_w(-d\alpha)e(-N\alpha)\,d\alpha.
\]
Because `d` is fixed, the map `alpha -> d alpha` is measure preserving on the circle. Thus fixed `d` does not improve any global `L^p` norm of `M_w`.

### 4.1 Raw Cauchy

Parseval gives
\[
\|M_w\|_2\ll N^{1/2},
\qquad
\|L_W\|_2\asymp (N\log N)^{1/2}
\]
(up to support constants). Hence
\[
|S_{d,w}(N)|\le \|M_w\|_2\|L_W\|_2
\ll N\sqrt{\log N}.
\]
The desired scale is `N/log N`; raw Cauchy is short by about `log^{3/2} N`.

This is only a logarithmic gap, but the issue is that standard tools furnishing that logarithmic cancellation are not aligned with the *fixed Fourier coefficient*.

### 4.2 Davenport on Möbius plus L1 on primes loses a power

Davenport's uniform Möbius exponential-sum bound gives for every fixed `A`
\[
\sup_\alpha |M_w(\alpha)|\ll_{A,w} N(\log N)^{-A}.
\]
But
\[
\|L_W\|_1\le \|L_W\|_2\ll (N\log N)^{1/2},
\]
so this pairing yields only
\[
|S_{d,w}(N)|
\ll_A N^{3/2}(\log N)^{-A+1/2}.
\]
A fixed logarithmic saving cannot repair the lost factor `N^{1/2}`.

### 4.3 Prime minor-arc supremum plus Möbius L1 also loses a power

A classical Vaughan/Vinogradov minor-arc estimate for the prime exponential sum has a generic term of order `N^{4/5+o(1)}` in the relevant uniform statement. Pairing this with
\[
\|M_w\|_1\le \|M_w\|_2\ll N^{1/2}
\]
gives a scale `N^{13/10+o(1)}`, again much larger than `N/log N`.

Enlarging the prime major arcs until the prime minor supremum approaches a square-root scale does not solve the problem: the Möbius factor then has to be controlled on a much larger structured set, and the simple Davenport-major estimate no longer produces a useful binary fixed-coefficient asymptotic. This is the same binary norm mismatch already visible in Routes085/G11.

Conclusion: fixed `d` does not by itself repair the circle-method norm pairing.

---

## 5. Direct Vaughan expansion before Cauchy

Let `L=log N`. Choose
\[
U=V=L^B
\]
for a fixed large `B`. Define
\[
c_V(k)=\sum_{r\mid k,\ r\le V}\mu(r).
\]
Use the standard four-piece Vaughan identity
\[
\Lambda(n)=a_1(n)+a_2(n)+a_3(n)+a_4(n),
\]
where
\[
a_1(n)=\Lambda(n)1_{n\le U},
\]
\[
a_2(n)=-\sum_{mrs=n\atop m\le U,r\le V}\Lambda(m)\mu(r),
\]
\[
a_3(n)=\sum_{hr=n\atop r\le V}\mu(r)\log h,
\]
\[
a_4(n)=-\sum_{mk=n\atop m>U,k>1}\Lambda(m)c_V(k).
\]
For `1<k<=V`, `c_V(k)=0`, so the fourth piece is effectively supported on `m>U,k>V`.

Substitute `n=N-dc` and write
\[
S_{d,w}=A_1+A_2+A_3+A_4.
\]

### 5.1 A1 vanishes on an interior packet

Because `N-dc\asymp N` on the chosen interior support while `U=L^B=o(N)`, one has
\[
A_1=0
\]
for all sufficiently large `N`. Without the interior support, the crude endpoint estimate is `O(U log N)`.

### 5.2 A2 is a finite polylog family of Möbius progressions

Exactly,
\[
A_2=-\sum_{m\le U}\Lambda(m)\sum_{r\le V}\mu(r)
\sum_{mr\mid N-dc}\mu(c)w(c/N).
\]
For `q=mr`, the congruence
\[
dc\equiv N\pmod q
\]
has no solution if `(d,q)` does not divide `N`; otherwise it is one residue class modulo `q/(d,q)`.

Detecting that residue by additive characters and applying Davenport uniformly gives, after smooth partial summation,
\[
\sum_{c\equiv a\ (Q)}\mu(c)w(c/N)
\ll_{A,w} N L^{-A}
\]
for every fixed `A`, uniformly for the polylogarithmic `Q` occurring here. There are only `UV=L^{2B}` pairs and the outer `Lambda(m)` costs one logarithm. By asking Davenport for `2B+O(1)` spare powers,
\[
\boxed{A_2\ll_{A,B,d,w} NL^{-A}}
\]
for every fixed `A`.

This is a genuine fixed-`N` gain: the averaging is over no Goldbach target at all. The fixed `d` congruence structure is enough because the Vaughan divisors have deliberately been kept polylogarithmic.

### 5.3 A3 is handled the same way at polylog V

We have
\[
A_3=\sum_{r\le V}\mu(r)
\sum_{r\mid N-dc}\mu(c)
\log\!\left(\frac{N-dc}{r}\right)w(c/N).
\]
The inner sum is again a single Möbius progression (or empty). The extra logarithm is a smooth slowly varying weight on the interior support. Davenport plus partial summation, with `B+O(1)` spare logarithms, gives
\[
\boxed{A_3\ll_{A,B,d,w} NL^{-A}}
\]
for every fixed `A`.

### 5.4 Why taking V to be a power of N does not improve this argument

The preceding argument gives `NL^{-A}` for each progression, not a `1/V`-relative saving. If `V=N^theta`, summing these bounds over `r` loses `N^theta`, which no fixed logarithmic power can absorb.

Trying instead to preserve the `r`-sum and use its Möbius signs changes the object to a fixed-target two-Möbius product/reflection correlation through
\[
rh+dc=N.
\]
That is precisely the kind of fixed-target correlation audited in G164/Route086. Thus a power-sized Vaughan cutoff does not eliminate the obstruction; it moves it from Type II into the nominal Type-I/III side.

---

## 6. The resulting hard Type-II packet

With polylogarithmic `U,V`, all of `A1,A2,A3` are arbitrary-log small. The exact surviving piece is
\[
A_4=-\sum_{m>U}\Lambda(m)
\sum_{k>V\atop mk<N}c_V(k)
\mu\!\left(\frac{N-mk}{d}\right)
1_{mk\equiv N\ (d)}
 w\!\left(\frac{N-mk}{dN}\right).
\]

After smooth dyadic decomposition, the first genuinely hard blocks have `M K \asymp N` and take the form
\[
\boxed{
T^{(d)}_{M,K}(N)=
\sum_{m\asymp M}\Lambda(m)
\sum_{k\asymp K}\beta_k
\mu\!\left(\frac{N-mk}{d}\right)
1_{mk\equiv N\ (d)}W_{N,d}(m,k),
}
\tag{6.1}
\]
where `beta_k=c_V(k)` times a smooth cutoff and `M,K>L^B`.

This is the constructive payoff of the direct Vaughan attack: for fixed odd `d`, the first three pieces can actually be deleted uniformly at arbitrary logarithmic precision. The entire fixed-d question is concentrated into explicit Type-II blocks (6.1).

A finite numerical sanity check was run for `d=3`, `U=V=5`, hard support `1/12<=c/N<=1/6`, and `N=1000,2000,5000`. The direct sum and the four specialized Vaughan pieces agreed to floating error below `3e-14` in all three cases. This verifies only algebra/sign bookkeeping, not asymptotics.

---

## 7. What the first Cauchy step really asks for

Cauchy in `m` gives
\[
|T^{(d)}_{M,K}(N)|^2
\le
\left(\sum_{m\asymp M}\Lambda(m)^2\right)
\Sigma^{(d)}_{M,K}(N)
\ll M L\,\Sigma^{(d)}_{M,K}(N),
\]
where
\[
\Sigma^{(d)}_{M,K}(N)=
\sum_{m\asymp M}
\left|
\sum_{k\asymp K}\beta_k
\mu\!\left(\frac{N-mk}{d}\right)
1_{mk\equiv N\ (d)}W_{N,d}(m,k)
\right|^2.
\tag{7.1}
\]

Trivially, using divisor bounds for `beta_k`,
\[
\Sigma^{(d)}_{M,K}(N)
\ll M K^2 L^{O(1)}.
\]
Since `MK\asymp N`, this reproduces essentially the `N`-scale Cauchy barrier.

To force a single block below `N/L`, it is enough to have
\[
\boxed{
\Sigma^{(d)}_{M,K}(N)
=o\!\left(\frac{M K^2}{L^{3+C}}
\right)
}
\tag{7.2}
\]
where `C` absorbs the fixed divisor-moment and dyadic-partition logarithms. Thus **only a sufficiently strong logarithmic saving over the trivial Type-II second moment is required** for the weak G190 target; diagonal-order second moment would be far stronger than necessary.

Expanding (7.1) exposes the exact missing correlation. The off-diagonal terms are weighted sums of
\[
\boxed{
C^{(d)}_{k_1,k_2}(N;M)
=
\sum_{m\asymp M}
\mu\!\left(\frac{N-k_1m}{d}\right)
\mu\!\left(\frac{N-k_2m}{d}\right)
\mathcal W(m;k_1,k_2),
}
\tag{7.3}
\]
for `k_1\ne k_2`, with the natural congruence restrictions that make the two Möbius arguments integral.

This is the first unavoidable fixed-target correlation found by the direct Vaughan attack. It is a pair of anti-/nonparallel affine Möbius forms whose intercept is the prescribed macroscopic target `N` and whose slopes vary with `k_1,k_2`.

The G190 problem therefore becomes sharply quantitative:

> Can one save an arbitrarily chosen fixed power of `log N`, on average over the internal slope pair `(k1,k2)`, in (7.3), **while keeping N fixed**?

No audited theorem supplies this.

---

## 8. Why the large sieve alone stops here

The Montgomery–Vaughan large sieve controls quadratic energy of additive Fourier samples. If applied directly to the Möbius sequence, it sees
\[
\sum |\mu(n)|^2\asymp N
\]
and therefore gives an energy inequality, not sign cancellation in the specified affine pair (7.3).

If one Fourier-detects the congruence and then Cauchy/large-sieves the resulting frequencies, the Möbius sign has already been converted into an `L^2` norm. The diagonal size in (7.1) remains, and the off-diagonal information is exactly (7.3). Thus the basic large sieve does not supply the logarithmic saving (7.2).

This is distinct from saying “large sieve is weak”: in modulus-averaged prime distribution it is decisive. The mismatch here is the variable in which averaging occurs. G190 fixes the Goldbach target and has no free outer family that automatically averages the affine intercept.

---

## 9. Fouvry–Radziwiłł and Wright: fixed denominator is not fixed additive target

The Wright primary source is especially relevant because its Kloosterman theorem contains a **fixed denominator factor `R`**. This superficially resembles fixed `d`.

However the theorem is reached after Linnik dispersion and Cauchy and is then used to estimate
\[
\sum_{q\asymp Q}|E(\alpha,\beta,M,N,q,a)|,
\]
an average over an outer modulus family. Wright's fixed `R` improves a denominator inside the reciprocal phase; it does not eliminate the outer modulus average and does not preserve a raw Möbius sign attached to `(N-mk)/d` before Cauchy.

Likewise Fouvry–Radziwiłł prove distribution of unbalanced multiplicative convolutions in arithmetic progressions averaged over moduli. Their fixed residue `a` does not mean a fixed additive Goldbach target: the theorem's statistical resource is the `q`-average.

Therefore neither theorem can be inserted directly into (6.1) or (7.3) with `N` prescribed and no additional outer modulus family.

---

## 10. Trace-function route: a more precise obstruction

A natural hope is to use the modern Möbius-versus-trace-function bounds *before* Cauchy.

Direct Fourier inversion of the fixed-d equation produces weights
\[
e(\alpha c)
\]
on the Möbius variable. Modulo a prime, these are pure additive-character trace weights. In the Fouvry–Kowalski–Michel trace-function theorem, additive/multiplicative character-type trace functions are exactly the exceptional class excluded from the generic power-saving conclusion. Consequently the trace theorem does **not** strengthen Davenport for the direct additive modes appearing in `S_{d,w}`.

Non-exceptional Kloosterman/reciprocal trace weights do arise in FR/Wright/DFI/BC-style arguments, but only after complementary-divisor/Poisson/dispersion transformations. For the fixed-d packet, reaching that reciprocal phase requires the same squaring or Cauchy step that turns the original Möbius sign into the energy/correlation (7.1)–(7.3).

Hence there is a genuine order-of-operations obstruction:

1. **Before Cauchy:** Möbius sees only additive characters, which are exceptional for the desired trace-function theorem.
2. **After Cauchy/dispersion:** nonexceptional reciprocal phases become available, but the fixed-target two-Möbius correlation/energy has already appeared.

This is a sharper reason why “use trace functions” does not presently close fixed `d=3`.

---

## 11. Möbius Fourier inputs and the target-average trap

Lichtman's primary paper proves cancellation of Möbius on shifted primes only after averaging the shift. Its introduction explicitly presents fixed-shift cancellation as conjectural.

The stronger 2026 Möbius Fourier input audited in G164 gives powerful almost-all-local-start estimates. G164 shows that, after encoding a reflection, the useful translation average becomes an average over reflection targets. Thus it cannot certify the prescribed `N` in G190.

Applying that machinery to the off-diagonal form (7.3) has the same quantifier problem. An exceptional set of `N`, however sparse, is not disposable in a proof for every even Goldbach target.

No result from this family was used as a fixed-`N` bound here.

---

## 12. Heath-Brown expansion: more factors, same first correlation

Heath-Brown's generalized identity decomposes `Lambda` into finite sums of convolutions with several short Möbius factors and dense `1`/`log` factors. This gives freedom to group variables.

There are two regimes.

1. If the product `q` of the short factors is kept `q<=L^B`, the `c`-sum is again a single Möbius progression modulo a polylogarithmic `q`, and Davenport deletes the packet with arbitrary logarithmic precision. This is no better or worse than Sections 5.2–5.3.
2. If the product `q` is allowed to become power-sized so that the expansion might expose a useful balanced structure, one must exploit cancellation across the new factor family. A first Cauchy/dispersion step produces either the same kind of two-Möbius affine correlations as (7.3), or a four-/multi-factor fixed additive equation whose one-side recombination returns (7.3)/(6.1).

Published Type-I/II/III progression theorems for Heath-Brown packets average arithmetic-progression moduli. The label “Type III” does not itself provide a theorem for a specified coefficient of the fixed equation `product + d c = N`.

Thus the HB identity can move the location of the obstruction but did not remove it in this audit.

---

## 13. Bounded and polylogarithmic d families

The polylog-Vaughan deletion of `A1,A2,A3` is uniform for any **fixed finite set of odd `d`**, with constants depending on that set and the uniformly regular family of smooth weights.

For `|d|<=L^J`, the congruence modulus changes by factors `(d,q)` and smooth-support bookkeeping may introduce extra fixed powers of `L`; these are absorbable by asking Davenport for spare logarithms as long as `J` is fixed and the weights are uniform. Thus the Type-I reduction itself extends naturally to a fixed polylogarithmic `d` family.

This does not yield a family theorem, because the unresolved Type-II block already occurs at the single member `d=3`. Summing a family of already-unproved fixed-d estimates cannot help unless one is allowed to average in `d`; G190 asked for a uniform estimate, not merely an average over `d`.

---

## 14. Strongest positive and negative conclusions

### Proved here from standard inputs

1. For even `d`, `S_{d,w}(N)\ll log^2 N` by parity/prime-power support.
2. For fixed odd `d` and polylogarithmic Vaughan parameters `U=V=L^B`, the boundary/Type-I pieces satisfy
   \[
   A_1+A_2+A_3=O_A(NL^{-A})
   \]
   for every fixed `A`, by direct reduction to polylogarithmically many Möbius progressions and Davenport.
3. Hence the fixed odd `d` problem reduces, with arbitrary logarithmic precision, to explicit Type-II blocks (6.1).
4. After the first Cauchy step, the exact off-diagonal object is the fixed-target two-Möbius affine correlation (7.3).
5. For the weak target `N/L`, an arbitrary sufficiently large **logarithmic** saving in the second moment (7.1) over its trivial `MK^2 L^{O(1)}` size would suffice; full diagonal-order cancellation is not necessary.
6. Direct circle/Cauchy and direct Davenport×`L1` norm pairings miss the target by the quantified losses above.

### Literature-interface findings

1. Standard large sieve supplies energy, not the fixed affine Möbius decorrelation (7.3).
2. FR/Wright exploit an outer modulus average after dispersion; Wright's “fixed denominator factor” is not a fixed additive Goldbach target theorem.
3. Direct additive characters are exceptional trace weights in the FKM theorem, so the trace-function power saving does not apply before Cauchy to the exact Fourier modes of this problem.
4. Strong current Möbius-Fourier/Chowla inputs become almost-all-target statements when used on the reflected geometry; this cannot replace a uniform fixed-`N` estimate.
5. Heath-Brown's identity changes factorization but not the quantifier/geometry of the first hard correlation.

### Open

No uniform
\[
S_{3,w}(N)=o(N/\log N)
\]
was proved. No such estimate was proved for any fixed odd `d>=3`, nor for a bounded/polylogarithmic odd family.

---

## 15. Minimal new theorem exposed by G190

A theorem substantially weaker than square-root cancellation would already suffice.

One convenient formulation is: for fixed odd `d` (already `d=3`), fixed `B`, every hard dyadic `M,K` with `MK\asymp N` and `M,K>(\log N)^B`, and `beta_k=c_V(k)` with `V=(\log N)^B`, prove uniformly for every sufficiently large even `N`
\[
\sum_{m\asymp M}
\left|
\sum_{k\asymp K}\beta_k
\mu\!\left(\frac{N-mk}{d}\right)
1_{mk\equiv N\ (d)}W(m,k)
\right|^2
\ll
\frac{M K^2}{(\log N)^A}
\]
for every fixed `A` (or merely for one sufficiently large `A`, with all divisor/dyadic losses included).

Equivalently, one needs enough averaged logarithmic cancellation in the off-diagonal family (7.3) with the intercept `N` held fixed.

This theorem would be genuinely new in exactly the missing direction: **internal slope averaging at a prescribed affine target**, before any averaging over Goldbach targets.

It would kill the first fixed-d Vaughan Type-II survivor. It would not by itself prove Goldbach, because Route085 still requires all remaining coupled packets and the d=1 centered atom to recombine correctly.

---

## 16. Final trace verdict

The direct fixed-`d` attack makes real structural progress but no analytic breakthrough:

- fixed `d` is strong enough to make the polylogarithmic Vaughan Type-I pieces uniformly negligible;
- it is not strong enough, with current tools, to control the surviving Type-II packet;
- the first unavoidable hard correlation is now explicit and quantitatively weaker than a full Chowla theorem: only a sufficiently strong log-saving second moment over internal slopes is needed, but it must hold for every prescribed target `N`;
- current large-sieve, FR/Wright dispersion, trace-function, and almost-all Möbius-Fourier results miss that exact quantifier/geometry.

Goldbach remains open.
