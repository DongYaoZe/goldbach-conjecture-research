# G210 RESULT — absolute Ω hierarchy for fixed-box Route086 anatomies

**Classification:** `proved_lemma` for the absolute upper bounds below; `heuristic` for the stated natural asymptotic scale.  This is a partial arithmetic-anatomy result only.  It does not delete a Route093 complete shell, does not control the remaining `r+s=4` anatomy at little-o strength in the strict high-high range, and does not prove Goldbach.

## Verdict

Let
\[
a=p_1\cdots p_r,\qquad c=q_1\cdots q_s,
\]
where the prime factors lie in fixed positive-power boxes
\[
p_i\asymp N^{\alpha_i},\qquad q_j\asymp N^{\gamma_j},
\]
with
\[
\alpha:=\sum_i\alpha_i<1,\qquad
\gamma:=\sum_j\gamma_j<1,
\]
and let
\[
b\asymp N^{1-\alpha},\qquad d\asymp N^{1-\gamma}
\]
in fixed compact additive-share boxes.  Consider the positive physical cell
\[
ab+cd=N
\]
with weight `log b log d`.  Put `k=r+s` and
\[
\sigma=(\alpha+\gamma-1)_+.
\]
For `sigma>0`, define
\[
m_c(\sigma)=\min\Bigl\{|J|:\ J\subseteq\{1,\dots,s\},\ \sum_{j\in J}\gamma_j\ge\sigma\Bigr\},
\]
\[
m_a(\sigma)=\min\Bigl\{|I|:\ I\subseteq\{1,\dots,r\},\ \sum_{i\in I}\alpha_i\ge\sigma\Bigr\},
\]
and
\[
 m=\min(m_a,m_c).
\]
When `sigma=0`, set `m=0`.

Then, uniformly for every fixed even `N` and every fixed system of boxes,
\[
\boxed{
\mathcal M_{r,s}(N)
\ll_{\mathrm{boxes},r,s}
\frac{N}{(\log N)^{r+s-m-2}}+N^{1-\eta+o(1)}
}
\tag{1}
\]
where `eta>0` is the smallest prime-box exponent and the power-small term covers all layers with `(a,c)>1`.  Smooth bounded cell weights only change the constant.  In particular, whenever
\[
\boxed{r+s-m\ge4,}
\tag{2}
\]
the whole fixed arithmetic anatomy is absolutely
\[
\boxed{\mathcal M_{r,s}(N)=o(N/\log N).}
\tag{3}
\]

There are two important specializations.

1. **Subroot product, `alpha+gamma<=1`.**  Here `m=0`, so the full natural logarithmic hierarchy is already rigorous as an upper bound:
   \[
   \boxed{\mathcal M_{r,s}(N)\ll N/\log^{r+s-2}N.}
   \tag{4}
   \]
   Hence every `r+s>=4` such cell is absolutely `o(N/log N)`.

2. **Symmetric Route097/098 first corridor,**
   \[
   \alpha=\gamma=t,\qquad 17/33<t<9/17.
   \]
   For all splits with `r,s<=3`, one has `m=1`; if one side has at least four factors, the one-sided divisor bound already gives little-o.  Consequently
   \[
   \boxed{r+s\ge5\quad\Longrightarrow\quad
   \mathcal M_{r,s}(N)=o(N/\log N)}
   \tag{5}
   \]
   uniformly throughout the corridor.  More explicitly, for `r+s=5` the bound is `O(N/log^2 N)`, and for the only new `r+s=6`, `r=s=3`, it is `O(N/log^3 N)`.

   The `r+s=4` cells, including the Route098 balanced-semiprime cell `(r,s)=(2,2)`, receive only
   \[
   \boxed{\mathcal M_{r,s}(N)\ll N/\log N}
   \tag{6}
   \]
   from this uniform absolute argument.  Their natural scale is one logarithm smaller, `N/log^2 N`, but that last logarithm is exactly the unresolved large-divisor correlation.  Thus G210 eliminates **all `r+s>=5` fixed-box anatomies in the first Maynard corridor, but not all `r+s>=4` anatomies**.

## 1. Natural mass

For a generic coprime pair `(a,c)=1`, the solutions of
\[
ab+cd=N
\]
form a one-dimensional lattice.  In a fixed-share cell the expected number of lattice points for one fixed `(a,c)` is
\[
\asymp_{\rm arch}\frac{N}{ac}.
\]
For a fixed multiplicative prime box `p in [uP,vP]`, with `P=N^theta`, the prime number theorem gives
\[
\sum_{uP<p\le vP}\frac1p
=\frac{\log(v/u)+o(1)}{\theta\log N}.
\]
Thus the formal fixed-box first moment is
\[
N\prod_{i=1}^r\left(\sum_{p_i\in I_i}\frac1{p_i}\right)
 \prod_{j=1}^s\left(\sum_{q_j\in J_j}\frac1{q_j}\right)
\asymp_{\rm boxes}
\frac{N}{\log^{r+s}N}.
\tag{7}
\]
Since
\[
\log b\asymp(1-\alpha)\log N,
\qquad
\log d\asymp(1-\gamma)\log N,
\]
the two dense logarithmic weights restore two logarithms.  Therefore the **natural physical scale** is
\[
\boxed{
\mathcal M_{r,s}^{\rm nat}(N)
\asymp_{\rm boxes,local}
\frac{N}{\log^{r+s-2}N}.
}
\tag{8}
\]
This is a heuristic scale in the strict high-high range, not an asserted asymptotic.  It predicts that `r+s=3` is the `N/log N` natural endpoint and every `r+s>=4` cell should be absolutely smaller.

The box constant contains the archimedean intersection length, factors such as
\[
\frac1{\alpha_i}\int W_i(u)\frac{du}{u},
\]
and finite assignment multiplicities.  There is no compulsory Goldbach singular-series factor in the generic coprime dense-`b,d` lattice: for each `(a,c)=1`, the congruence has one residue class.  Target-dependent divisibility can thin or annihilate a box.  Shared-prime layers are treated separately below and are power-negligible for positive-power boxes.

## 2. The buffer-subset upper-bound lemma

The decisive high-high observation is elementary and does not require cancellation.

Fix a subset `J` of the `c`-side prime slots.  Write
\[
Q_J=\prod_{j\in J}N^{\gamma_j},
\qquad
c=c_0 q_J,
\]
where `q_J` denotes the product of the selected prime variables and `c_0` the product of the remaining `s-|J|` prime variables.  First work on the generic layer `(a,c)=1`.

For a fixed outer tuple defining `c_0`, put
\[
x=ab,\qquad y=q_Jd.
\]
Then
\[
x+c_0y=N.
\tag{9}
\]
The allowed `y`-interval has length
\[
L\asymp Q_JD\asymp \frac{NQ_J}{C},
\tag{10}
\]
where `C=N^gamma` is the scale of `c`.

Define
\[
R_a(x)=\#\{(p_1,\dots,p_r):p_i\in I_i,\ p_1\cdots p_r\mid x,
\ x/(p_1\cdots p_r)\in B\},
\]
and analogously let `R_J(y)` count the selected `q`-factor representations of `y` with quotient in the `d`-box.

Because every selected prime is at least a fixed positive power `N^eta`, an integer `y=O(N)` has only `O_eta(1)` such prime divisors.  Hence, for fixed `r,s` and fixed boxes,
\[
R_J(y)\ll_{J,\eta}1.
\tag{11}
\]
Therefore
\[
\sum_{y\ \mathrm{in\ the\ cell}}R_a(N-c_0y)R_J(y)
\ll
\sum_yR_a(N-c_0y).
\tag{12}
\]
For every admissible `a=p_1\cdots p_r` with `(a,c_0)=1`, the congruence
\[
N-c_0y\equiv0\pmod a
\]
has exactly one residue class modulo `a`.  Consequently
\[
\#\{y\in\mathcal I:a\mid N-c_0y\}
\le \frac{L}{a}+1.
\tag{13}
\]
If
\[
Q_J\gg_{\rm boxes}\frac{AC}{N},
\tag{14}
\]
then (10) gives `L \gg A`, so (13) is `O(L/A)` for `a\asymp A`.  Summing over the `a`-prime tuples and using the elementary/PNT box count
\[
\#\{(p_1,\dots,p_r)\}\ll\frac{A}{\log^rN}
\]
gives
\[
\sum_yR_a(N-c_0y)R_J(y)
\ll\frac{L}{\log^rN}.
\tag{15}
\]
Finally, the number of outer `c_0` tuples is
\[
\ll\frac{C/Q_J}{\log^{s-|J|}N}.
\]
Since `L(C/Q_J)\asymp N`, (15) yields the unweighted bound
\[
\boxed{
\#\{ab+cd=N\}_{(a,c)=1}
\ll
\frac{N}{\log^{r+s-|J|}N}
}
\tag{16}
\]
whenever (14) holds.  Multiplying by `log b log d \ll (log N)^2` gives
\[
\boxed{
\mathcal M_{r,s}^{(a,c)=1}(N)
\ll
\frac{N}{\log^{r+s-|J|-2}N}.
}
\tag{17}
\]

At exponent level, (14) is exactly
\[
\sum_{j\in J}\gamma_j\ge \alpha+\gamma-1=\sigma.
\tag{18}
\]
Choosing `J` of least possible cardinality gives `m_c`.  Reversing the roles of `a,c` gives `m_a`, and taking the better orientation proves the coprime part of (1).

This lemma can be viewed as a deterministic upper-bound sieve by divisor switching.  The prime boxes outside the buffer contribute their full reciprocal/box density; the buffer factors are only bounded pointwise, so exactly `m` prime-density logarithms are lost.

## 3. Why the lost logarithm is real for this generic attachment

Suppose, for simplicity, `m=1`; take selected factors `p\asymp P` and `q\asymp Q` after the other factors have been fixed.  The one-parameter interval has length
\[
L\asymp \frac{NPQ}{AC}.
\]
Summing the `p`-divisibility condition is effective once `L\gtrsim P`, equivalently `Q\gtrsim AC/N`.  To recover the `q`-density by the same CRT/lattice mechanism one would need the joint modulus `pq` to fit inside the parameter interval:
\[
L\gtrsim PQ.
\]
But this condition is
\[
\frac{NPQ}{AC}\gtrsim PQ
\iff AC\lesssim N.
\tag{19}
\]
It fails by a fixed power throughout a strict high-high box `alpha+gamma>1`.

Equivalently, the naive joint expansion gives terms of size `L/(pq)+1`; the first term has the desired two prime-density logarithms, while the accumulated `+1` boundary cannot be bounded at that scale when `pq` is larger than the available progression length.  A standard small-prime Selberg sieve does not manufacture distribution of these **large divisor conditions**.

This is exactly the one-log obstruction for Route098's balanced semiprimes.  It does **not** prove that an `N/log^2 N` upper bound is false.  It identifies the missing input: a genuinely bilinear average for the simultaneous large-divisor conditions, or an equivalent product-progression/reciprocal theorem, beyond the deterministic absolute sieve used here.

As an independent primary-source check on the ordinary two-form sieve normalization, Robert C. Vaughan's *Math 571 Chapter 4: The Selberg Sieve* (13 Jan 2025), Example 5, models binary Goldbach by `m(N-m)` and records local root number `rho(p)=1` for `p|N`, `rho(p)=2` otherwise; its later application gives the familiar dimension-two `N/log^2N` upper bound with the Goldbach local factor.  That theorem concerns two actual linear forms on a sufficiently long one-parameter interval.  In G210, after exposing positive-power divisors in the strict high-high geometry, the joint modulus of the two selected large factors is larger than the available parameter interval by `AC/N`; this is the interface mismatch quantified in (19).

## 4. GCD layers are power-negligible

The Route086 Möbius support makes `a,c` squarefree.  If `(a,c)>1`, some prime `ell` occurs on both sides and therefore
\[
\ell\mid N.
\]
Every box prime satisfies `ell\gg N^eta` for a fixed `eta>0`.  Hence `N` has only `O_eta(1)` possible prime divisors in such a box.

Fix a shared slot pair and such an `ell`, and divide the equation by `ell`:
\[
(a/\ell)b+(c/\ell)d=N/\ell.
\]
Ignoring all prime-box restrictions only enlarges the count.  For each `m<N/ell`, the number of fixed-order factorizations of `m` and `N/ell-m` is `N^{o(1)}` by the standard fixed-order divisor bound.  Thus the number of tuples on this layer is
\[
\ll (N/\ell)N^{o(1)}
\ll N^{1-\eta+o(1)}.
\]
After the two logarithmic weights and the `O_{r,s,eta}(1)` slot/target-prime choices, the whole noncoprime sector is
\[
\boxed{N^{1-\eta+o(1)}},
\tag{20}
\]
with logarithms absorbed into `N^{o(1)}`.  It is therefore smaller than `N/log^A N` for every fixed `A`.

So no growing gcd singular factor spoils (1).  This argument depends essentially on the task's **fixed positive-power prime boxes**; a subpower-prime anatomy would need separate bookkeeping.

## 5. Ordering multiplicities and repeated factors

The proof above counts **labelled prime slots**.  This is the safest convention for upper bounds.  If an anatomy is defined by the unlabeled products `a,c`, then:

- disjoint factor boxes give multiplicity one;
- `u` identical same-side boxes give the usual fixed `u!` assignment multiplicity away from boundaries;
- partially overlapping boxes give a bounded multiplicity at most `r!s!`;
- repeated same-side primes are absent on the squarefree Möbius support;
- a prime repeated across the two sides belongs to `(a,c)>1` and is already in the power-negligible sector (20).

Thus ordering affects only fixed constants, never a power of `N` or `log N`.

## 6. One-sided fallback and the general negligibility criterion

There is also a useful bound that needs no high-high buffer condition.  Fix all `a`-prime factors and `b`.  Then
\[
M=N-ab=cd
\]
is fixed.  Because all `q_j` lie in positive-power boxes, the integer `M=O(N)` has only `O_{s,eta}(1)` admissible ordered `q`-tuples; `d` is then determined.  Hence the unweighted count is
\[
\ll \frac{A}{\log^rN}\frac{N}{A}
=\frac{N}{\log^rN},
\]
and therefore
\[
\mathcal M_{r,s}(N)\ll \frac{N}{\log^{r-2}N}.
\tag{21}
\]
The reflected orientation gives `N/log^{s-2}N`.  In particular
\[
\boxed{
\mathcal M_{r,s}(N)
\ll \frac{N}{\log^{\max(r,s)-2}N}
}
\tag{22}
\]
(up to the already negligible gcd layer).  Formula (1) is at least as strong because `m<=min(r,s)`.

The exact rigorous absolute criterion supplied by G210 is therefore
\[
\boxed{k-m\ge4.}
\]
This includes every cell with `max(r,s)>=4`, regardless of the detailed high-high factor exponents.

## 7. Symmetric Route097/098 corridor

Now set
\[
\alpha=\gamma=t,
\qquad \frac{17}{33}<t<\frac9{17}.
\]
Then
\[
\sigma=2t-1<\frac1{17}.
\tag{23}
\]
If a side has at most three prime factors, its largest factor exponent is at least `t/3`, and uniformly in the corridor
\[
\frac t3>\frac{17}{99}>\frac1{17}>\sigma.
\tag{24}
\]
Thus any side with at most three factors contains a **single** buffer factor satisfying (18), so `m=1` whenever both sides have at most three factors.  Exact rationally,
\[
\frac{17}{99}-\frac1{17}=\frac{190}{1683}>0.
\]

Therefore:

| `(r,s)` type | `k=r+s` | G210 absolute physical bound | Status vs `N/log N` |
|---|---:|---:|---|
| `(1,1)` | 2 | no useful small bound (`O(N log N)` from (1)) | large |
| `(1,2),(2,1)` | 3 | `O(N)` | not small |
| `(1,3),(2,2),(3,1)` | 4 | `O(N/log N)` | endpoint only |
| `(2,3),(3,2)` | 5 | `O(N/log^2 N)` | `o(N/log N)` |
| `(3,3)` | 6 | `O(N/log^3 N)` | `o(N/log N)` |
| `max(r,s)>=4` | `>=5` in the two-sided case | at least `O(N/log^2 N)` by (22) | `o(N/log N)` |

Hence every two-sided `r+s>=5` arithmetic anatomy in the first Maynard corridor is rigorously absolutely negligible at the target scale.  The entire unresolved absolute hierarchy collapses to the finite `r+s<=4` levels; among the high-Ω candidates, the first genuine barrier is exactly `r+s=4`.

For Route098 `(r,s)=(2,2)`, the theorem gives
\[
\mathcal M_{2,2}(N)\ll N/\log N,
\]
whereas (8) predicts `N/log^2 N`.  This is the exact single-log gap G204 was designed to test.

## 8. Late independent cross-check against G204/G205

After the general buffer-subset theorem above had already been derived and written, the concurrent children G204 and G205 became available and were read as independent checks.

- `outputs/G204/RESULT.md`, SHA-256 `451b1936b083cef0db5fdad68a61105831a9373fec65d54bcd892053894be5f6`, proves for the balanced `(2,2)` cell exactly the same one-switch endpoint: unweighted `O(N/log^3 N)`, hence physical `O(N/log N)`, and identifies the fourth-log obstruction as the short second progression / large joint modulus.
- `outputs/G205/RESULT.md`, SHA-256 `ce7e05d96550a803bbe15a6ce9e2a9841d70b2128bead81ef05e1ef6ae53ee81`, hostile-audits that conclusion, confirms formal local sieve dimension four but only three pointwise prime-density logarithms from routine absolute methods, and additionally proves a family-level lower example of physical size `Omega(N/log^2 N)` for some even targets.  That lower example supports the natural `r+s=4` scale but does not refute `o(N/log N)` pointwise.

These later results agree exactly with the `m=1`, `r+s=4` specialization of G210 and do not alter the general proof.

## 8. Route093 bookkeeping

All statements here concern the **positive physical mass of one arithmetic anatomy**.  If (3) holds, that anatomy may be ignored at an `N/log N` error budget without invoking Möbius cancellation.  This does not mean its Poisson zero mode is separately a Route093 deletable shell.

For an anatomy that is only bounded by `O(N/log N)`, especially `r+s=4`, no Route093 sectorwise zero-mode cancellation may be added to manufacture little-o.  Route093's reciprocal-zeta zero applies only after complete shell recombination.  Thus the surviving `r+s=4` endpoint remains genuinely on the parent ledger.

## 9. What is proved and what remains open

### Proved

- Natural fixed-box density count predicts `N/log^{r+s-2}N` after `log b log d`.
- For `alpha+gamma<=1`, the matching hierarchy is a uniform rigorous upper bound.
- For strict high-high cells, the buffer-subset theorem (1) gives the strongest deterministic large-divisor upper hierarchy obtained here, with an explicitly computable lost-log number `m` from the factor exponents.
- Noncoprime/shared-prime layers are power-negligible.
- In `17/33<t<9/17`, **all `r+s>=5` cells are absolutely `o(N/log N)`**.

### Not proved

- No uniform `o(N/log N)` bound is proved for the strict-high-high `r+s=4` level.
- In particular, G210 does not prove the conjectural `N/log^2N` upper bound for the balanced-semiprime Route098 cell.
- No lower bound of order `N/log N` is claimed; the endpoint in (6) is an upper-bound limitation, not evidence that the natural `N/log^2N` scale is false.
- No partial arithmetic-sector zero mode is deleted.

The exact remaining absolute-sieve target is one extra logarithm for `r+s=4`: a uniform bilinear estimate for the simultaneous large-divisor conditions in a one-parameter interval shorter than their joint modulus by the factor `AC/N`, or a different recombination that avoids that boundary loss.

**Goldbach remains open.**
