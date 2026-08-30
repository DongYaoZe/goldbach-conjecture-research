# G190 RESULT — fixed odd d: Vaughan deletes Type I, but Type II exposes a fixed-target two-Möbius affine barrier

Date: 2026-08-30  
Durable child: `goldbach-g190-260830`  
Logical session: `s_6da352df95ae137df8fb2f02`

## Executive verdict

**No uniform `o(N/log N)` estimate was proved for the first genuine odd packet `d=3`.** The direct attack nevertheless gives a sharper reduction than the previous statement “fixed d=3 is a Möbius–prime correlation.”

For
\[
S_{d,w}(N)=\sum_c\mu(c)\Lambda(N-dc)w(c/N),
\]
with fixed odd `d` and a smooth interior weight, take Vaughan parameters
\[
U=V=(\log N)^B.
\]
Then the boundary and both Type-I pieces can be estimated **pointwise in the prescribed target `N`** using only Davenport cancellation for Möbius in additive characters/progressions:
\[
\boxed{A_1+A_2+A_3=O_A\!\left(\frac{N}{(\log N)^A}\right)
\quad\text{for every fixed }A.}
\tag{G190.1}
\]
Thus the first genuine obstruction is an explicit Vaughan Type-II family
\[
\boxed{
T^{(d)}_{M,K}(N)=
\sum_{m\asymp M}\Lambda(m)
\sum_{k\asymp K}c_V(k)
\mu\!\left(\frac{N-mk}{d}\right)
1_{mk\equiv N\,(d)}W(m,k),
\qquad MK\asymp N,
}
\tag{G190.2}
\]
with `M,K>(log N)^B`.

The first Cauchy step in (G190.2) produces the off-diagonal fixed-target correlations
\[
\boxed{
C^{(d)}_{k_1,k_2}(N;M)
=
\sum_{m\asymp M}
\mu\!\left(\frac{N-k_1m}{d}\right)
\mu\!\left(\frac{N-k_2m}{d}\right)
\mathcal W(m;k_1,k_2),
\quad k_1\ne k_2.
}
\tag{G190.3}
\]
This is the first unavoidable object found by the direct Vaughan/HB attack. It keeps the macroscopic intercept `N` fixed and averages only over internal slopes. Current large-sieve, Fouvry–Radziwiłł/Wright dispersion, trace-function, and 2026 Möbius-Fourier results audited here do **not** give the needed uniform logarithmic saving for every prescribed `N`.

The useful quantitative refinement is that the missing theorem need not prove square-root cancellation or full diagonal order. After Cauchy, **a sufficiently large fixed power of logarithmic saving over the trivial Type-II second moment is already enough** to force one block below `N/log N`.

So the outcome is:

> **Constructive reduction, no closure. Fixed odd `d=3` survives. The first hard theorem is a fixed-target averaged affine two-Möbius correlation/second-moment estimate, not a generic prime exponential-sum bound.**

Goldbach remains open.

---

## 1. Setup and relation to Routes085/086/094

Route086/G162 identified the first robust small-factor packet after legal one-side recombination as
\[
(\log 3)\sum_c\mu(c)\Lambda(N-3c)w(c/N).
\]
Take more generally a fixed odd `d>=3` and
\[
S_{d,w}(N)=\sum_c\mu(c)\Lambda(N-dc)w(c/N),
\tag{1.1}
\]
where `w` is smooth and supported in a compact subinterval of `(0,1/d)` so that both `c` and `N-dc` stay macroscopic. For `d=3`, the G162 interior model `1/12<=c/N<=1/6` is sufficient.

Route085 says the global centered problem is already minor/pre-Cauchy after the known major cancellations. Route094 says fixed/small `d` packets are outside the complete-shell deletion rule. G190 therefore tests whether the special *fixed coefficient `d`* itself can unlock a direct theorem.

---

## 2. A small positive result: every even d collapses by parity

If `N` and `d` are even, then every `N-dc` is even. The von Mangoldt function is nonzero at an even integer only when that integer is a power of `2`. There are `O(log N)` such values and at most one `c` for each. Therefore
\[
\boxed{S_{d,w}(N)\ll (\log N)^2\qquad(d\text{ even}).}
\tag{2.1}
\]

This recovers and slightly generalizes the G162 `d=2` collapse. It also confirms that **oddness is essential**: `d=3` is the first genuine fixed-small-factor case.

Status: `proved_lemma`.

---

## 3. Direct circle method does not use fixed d effectively

Write
\[
M_w(\alpha)=\sum_c\mu(c)w(c/N)e(\alpha c),
\qquad
L_W(\alpha)=\sum_n\Lambda(n)W(n/N)e(\alpha n).
\]
Then
\[
S_{d,w}(N)=\int_0^1L_W(\alpha)M_w(-d\alpha)e(-N\alpha)\,d\alpha.
\tag{3.1}
\]
For fixed integer `d`, `alpha -> d alpha` preserves Haar measure, so the fixed coefficient does not improve global Fourier norms.

Parseval/Cauchy gives
\[
\|M_w\|_2\ll N^{1/2},
\qquad
\|L_W\|_2\asymp (N\log N)^{1/2},
\]
and hence
\[
|S_{d,w}(N)|\ll N\sqrt{\log N},
\tag{3.2}
\]
which misses `N/log N` by `log^{3/2}N`.

Davenport gives for every fixed `A`
\[
\|M_w\|_\infty\ll_A N(\log N)^{-A},
\]
but pairing it with `||L_W||_1<=||L_W||_2` yields
\[
|S_{d,w}(N)|
\ll_A N^{3/2}(\log N)^{-A+1/2},
\tag{3.3}
\]
which loses an entire `N^{1/2}` power. Conversely, a classical Vaughan minor-arc prime supremum of generic size `N^{4/5+o(1)}` paired with `||M_w||_1<=N^{1/2}` gives `N^{13/10+o(1)}`.

Thus no standard `L^p` pairing turns fixed `d` into the required binary fixed-coefficient saving.

Status: `proved_lemma` for the norm losses; literature-dependent only for the quoted classical prime exponential-sum scale.

---

## 4. The useful direct move: expand Lambda before Cauchy

Let `L=log N`, choose fixed `B>0`, and set
\[
U=V=L^B,
\qquad
c_V(k)=\sum_{r\mid k,\ r\le V}\mu(r).
\]
Use Vaughan's exact identity
\[
\Lambda=a_1+a_2+a_3+a_4
\]
with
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
For `1<k<=V`, `c_V(k)=0`.

Substituting `n=N-dc` gives
\[
S_{d,w}=A_1+A_2+A_3+A_4.
\]

The key finding is that fixed `d` really does simplify the first three pieces.

---

## 5. Type I is uniformly negligible for polylogarithmic cutoffs

Because the weight is interior, `N-dc\asymp N`, hence `A1=0` for all sufficiently large `N`.

For `A2`, one gets exactly
\[
A_2=-\sum_{m\le U}\Lambda(m)
\sum_{r\le V}\mu(r)
\sum_{mr\mid N-dc}\mu(c)w(c/N).
\tag{5.1}
\]
For `q=mr`, the condition is the linear congruence
\[
dc\equiv N\pmod q.
\]
If `(d,q)\nmid N` it is empty; otherwise it is one residue class modulo `q/(d,q)`. Additive-character detection plus Davenport's uniform bound for Möbius exponential sums gives, after smooth partial summation,
\[
\sum_{c\equiv a\,(Q)}\mu(c)w(c/N)
\ll_{A,w}N L^{-A}
\tag{5.2}
\]
for every fixed `A`. Since there are only polylogarithmically many `(m,r)` and their coefficient norms cost only fixed powers of `L`, one may ask for spare powers in (5.2) and obtain
\[
A_2\ll_{A,B,d,w}NL^{-A}.
\tag{5.3}
\]

Similarly
\[
A_3=
\sum_{r\le V}\mu(r)
\sum_{r\mid N-dc}\mu(c)
\log\!\left(\frac{N-dc}{r}\right)w(c/N),
\tag{5.4}
\]
and the inner sum is again a single Möbius progression with a smooth logarithmic weight. Therefore
\[
A_3\ll_{A,B,d,w}NL^{-A}.
\tag{5.5}
\]

Combining,
\[
\boxed{
A_1+A_2+A_3=O_{A,B,d,w}(NL^{-A})
\quad\text{for every fixed }A.
}
\tag{5.6}
\]

This estimate is completely pointwise in `N`; no average over Goldbach targets has been used.

Status: `proved_lemma`, conditional only on the standard Davenport Möbius exponential-sum theorem and the exact Vaughan identity.

---

## 6. Why a power-sized Vaughan cutoff merely moves the problem

One might try to enlarge `V` to `N^theta` to shrink Type II. The direct progression estimate (5.2), however, is an absolute `NL^{-A}` bound for each progression; summing over `N^theta` divisors loses a polynomial factor that no fixed logarithmic saving absorbs.

If one instead tries to preserve cancellation in the outer Möbius coefficient `mu(r)`, then the `A3` geometry is already
\[
rh+dc=N,
\]
a fixed-target two-Möbius/product correlation after expanding or reorganizing the dense logarithmic factor. This is precisely the Route086/G164 class of obstruction.

Hence choosing a power-sized Vaughan/HB cutoff does not eliminate the hard correlation; it transfers it into what was formerly a Type-I side.

Status: `proved structural observation`.

---

## 7. Exact first surviving Type-II packet

The fourth Vaughan piece is
\[
A_4=-\sum_{m>U}\Lambda(m)
\sum_{k>V\atop mk<N}c_V(k)
\mu\!\left(\frac{N-mk}{d}\right)
1_{mk\equiv N\,(d)}
 w\!\left(\frac{N-mk}{dN}\right).
\tag{7.1}
\]
After smooth dyadic decomposition, the hard blocks have `MK\asymp N` and are exactly (G190.2).

This is the first theorem-facing object left after a direct fixed-d Vaughan reduction. In particular, G190 improves the earlier diagnosis “one needs cancellation in `mu(c)Lambda(N-3c)`” to the more structured statement:

> one needs cancellation in a **prime-weighted internal-slope average of Möbius evaluated on the affine forms `(N-mk)/d`**, with both Vaughan variables beyond a polylogarithmic cutoff.

A finite sanity check at `d=3`, `U=V=5`, support `1/12<=c/N<=1/6`, and `N=1000,2000,5000` verified the specialized four-piece identity numerically to `<3e-14` floating error. This is bookkeeping only, not asymptotic evidence.

Status: `proved_lemma` for the exact reduction; `finite_verified` for the numerical identity check.

---

## 8. First Cauchy exposes the actual missing correlation

For a block (G190.2), Cauchy in `m` gives
\[
|T^{(d)}_{M,K}(N)|^2
\le
\left(\sum_{m\asymp M}\Lambda(m)^2\right)
\Sigma^{(d)}_{M,K}(N)
\ll ML\,\Sigma^{(d)}_{M,K}(N),
\tag{8.1}
\]
where
\[
\Sigma^{(d)}_{M,K}(N)=
\sum_{m\asymp M}
\left|
\sum_{k\asymp K}\beta_k
\mu\!\left(\frac{N-mk}{d}\right)
1_{mk\equiv N\,(d)}W(m,k)
\right|^2.
\tag{8.2}
\]
The trivial bound is
\[
\Sigma^{(d)}_{M,K}(N)\ll MK^2L^{O(1)}.
\tag{8.3}
\]

To make one block `o(N/L)`, using `MK\asymp N`, it suffices to improve (8.3) by a sufficiently large fixed power of `L`; schematically
\[
\Sigma^{(d)}_{M,K}(N)
=o\!\left(\frac{MK^2}{L^{3+C}}
\right),
\tag{8.4}
\]
with `C` covering the fixed divisor-coefficient and dyadic losses. **Diagonal-order control is not required for this weak target.**

On expanding (8.2), the off-diagonal terms are the correlations (G190.3):
\[
\sum_{m\asymp M}
\mu\!\left(\frac{N-k_1m}{d}\right)
\mu\!\left(\frac{N-k_2m}{d}\right)
\mathcal W(m;k_1,k_2).
\]
They have three decisive features:

1. the intercept `N` is macroscopic and prescribed;
2. the two slopes `k1,k2` vary and are generally unequal;
3. the useful averaging is over internal slope pairs, **not over `N`**.

This is the first unavoidable fixed-target correlation in the direct attack.

Status: `proved_lemma` for the Cauchy reduction and quantitative requirement; `open` for the required saving.

---

## 9. Why the basic large sieve does not provide (8.4)

The Montgomery–Vaughan large sieve is a quadratic-energy theorem for additive Fourier samples. Applied to the Möbius coefficients here, it controls their `L2` mass; it does not create cancellation in the fixed affine product
\[
\mu((N-k_1m)/d)\mu((N-k_2m)/d).
\]

If one Fourier-detects the congruences and then invokes Cauchy/large sieve, the Möbius signs have already become the second moment (8.2). The diagonal/trivial `MK^2` scale remains, and the missing off-diagonal information is exactly (G190.3).

Thus the large sieve does not fail because `d` is too small; it fails because its averaging/energy variable is not the prescribed fixed affine target.

Status: `audited negative theorem-interface conclusion`.

---

## 10. Wright's fixed denominator factor is a false analogy

Wright's 2026 primary theorem improves Bettin–Chandee when a reciprocal denominator has a fixed factor `R`. This is the closest-looking modern theorem to “fixed d”. But its role is inside a Linnik-dispersion proof of an arithmetic-progression theorem of the form
\[
\sum_{q\asymp Q}|E(\alpha,\beta,M,N,q,a)|,
\]
with an **outer modulus average**.

Likewise Fouvry–Radziwiłł's unbalanced-convolution theorem has its saving after averaging over moduli `q` and assuming a Siegel–Walfisz condition on one sequence.

In G190 there is no free outer `q` family: the object is a specified additive equality `mk+dc=N`. The internal `k`-average in (G190.2) is not the same as the FR/Wright modulus average, and the first dispersion/Cauchy operation creates (G190.3) before the Kloosterman theorem can be used.

Therefore Wright's fixed denominator does **not** furnish a fixed-additive-target Möbius theorem.

Status: `literature-dependent negative interface check`.

---

## 11. Trace functions fail in the exact pre-Cauchy order needed

The direct Fourier representation (3.1) puts the Möbius sequence against additive characters. In the Fouvry–Kowalski–Michel trace-function framework, the generic power-saving theorem against Möbius excludes the exceptional trace weights, including additive/multiplicative character type. Therefore the exact direct Fourier modes of `S_{d,w}` are **not** in the nonexceptional class where that theorem supplies a new power saving.

Kloosterman and reciprocal trace weights *are* nonexceptional and are powerful in DFI/BC/FR/Wright-style estimates. But those phases emerge only after Poisson/complementary-divisor/dispersion manipulations, normally following a Cauchy step. In the fixed-d packet, that is already too late: the Cauchy step has converted the original signed problem into the fixed-target second moment (8.2) and its two-Möbius correlations (G190.3).

So the trace-function route has a precise order-of-operations barrier:

- before Cauchy: only exceptional additive trace modes are visible;
- after Cauchy: useful reciprocal trace modes appear, but the missing fixed-target correlation has already been created.

Status: `literature-dependent negative interface check`.

---

## 12. Current Möbius-Fourier/Chowla input still has the wrong quantifier

Lichtman's primary result proves Möbius cancellation on shifted primes after averaging the shift and explicitly presents the fixed-shift statement as conjectural.

G164 audits the stronger 2026 Möbius-Fourier machinery. Its useful reflection encoding produces arbitrary-logarithmic cancellation for almost all targets in a target window, but the one prescribed target can remain exceptional.

The same issue persists for (G190.3): a theorem that is strong for almost every affine intercept does not certify the particular Goldbach intercept `N`.

No almost-all-`N` conclusion has been used as a substitute in this result.

Status: `literature-dependent negative quantifier check`.

---

## 13. Heath-Brown does not remove the first correlation

Heath-Brown's generalized Vaughan identity gives more short Möbius factors and therefore more grouping choices.

If the combined short-factor modulus is kept polylogarithmic, the fixed-d `c`-sum again reduces to a polylogarithmic Möbius progression and is deleted by Davenport, just as in Section 5.

If one lets the combined factor become power-sized in order to exploit a balanced Type-II/III range, then cancellation must be extracted across that factor family. The first Cauchy/dispersion step again produces a fixed-`N` multi-/two-Möbius affine correlation, or a product equation whose legal one-side recombination returns the same Type-II geometry.

Published Heath-Brown Type-I/II/III progression theorems average moduli. They cannot be imported merely because the factor lengths match a “Type III” range.

Hence HB gives no identified route past (G190.3).

Status: `structural negative conclusion`; no impossibility theorem against future HB refinements is claimed.

---

## 14. Bounded/polylogarithmic d

The deletion (G190.1) is uniform over any fixed bounded family of odd `d`, after taking uniform smooth weights. For a fixed polylogarithmic family `|d|<=(log N)^J`, the same progression argument tolerates the additional fixed logarithmic losses if the weights/supports are controlled uniformly.

But this does not prove a family estimate because the family already contains the unresolved member `d=3`. An average over `d` might introduce a new useful resource, but G190 asks for a uniform fixed/bounded-family result, not an average that may discard exceptional `d`.

---

## 15. Weakest new theorem that would kill the first survivor

A convenient sufficient theorem is the following fixed-target internal-slope second moment.

For one fixed odd `d` (already `d=3`), every fixed `B`, `V=(log N)^B`, and all dyadic `M,K>(log N)^B` with `MK\asymp N`, prove uniformly for every sufficiently large even `N`
\[
\boxed{
\sum_{m\asymp M}
\left|
\sum_{k\asymp K}c_V(k)
\mu\!\left(\frac{N-mk}{d}\right)
1_{mk\equiv N\,(d)}W(m,k)
\right|^2
\ll
\frac{MK^2}{(\log N)^A}
}
\tag{15.1}
\]
for every fixed `A`, or merely for one sufficiently large `A` after all fixed divisor and dyadic losses are budgeted.

This is much weaker than demanding diagonal order. It asks only for strong logarithmic decorrelation in the off-diagonal family (G190.3), averaged over the internal slopes while the target `N` remains fixed.

If (15.1) were available, (G190.2) would be `o(N/log N)` after Cauchy and dyadic summation, and therefore the first fixed-odd-`d` Route086 packet would be removed.

This would still **not** prove Goldbach: Route085 also contains the `d=1` centered atom and the rest of the globally coupled minor that must be controlled with correct main-term recombination.

---

## 16. Claim ledger

| Claim | Status |
|---|---|
| `d` even gives `S_d(N)<<log^2 N` | **proved_lemma** |
| direct Fourier fixed-d dilation improves global norms | **refuted** |
| Cauchy gives only `N sqrt(log N)` | **proved_lemma** |
| Davenport × prime `L1` loses `N^{1/2}` | **proved_lemma** |
| polylog Vaughan `A1+A2+A3=O_A(N/log^A N)` | **proved_lemma / Davenport-dependent** |
| power-sized `V` is free because each AP is small | **refuted** |
| fixed odd d reduces to Type-II blocks (G190.2) | **proved_lemma** |
| first Cauchy gives two-Möbius affine correlations (G190.3) | **proved_lemma** |
| only logarithmic second-moment saving is needed for `N/log N` | **proved_lemma** |
| basic large sieve supplies that fixed-target saving | **not found / interface mismatch** |
| Wright fixed denominator `R` solves fixed additive `d` | **refuted as theorem match** |
| generic FKM trace saving applies to direct additive Fourier modes | **refuted as theorem match** |
| 2026 almost-all Möbius Fourier theorem controls every fixed N | **false** |
| Heath-Brown Type III label alone closes d=3 | **not supported** |
| uniform `S_{3,w}=o(N/log N)` | **open** |
| Goldbach conjecture | **open** |

---

## 17. Parent-safe promotion

The safe new statement to promote is:

> **For a fixed odd small factor `d`, especially `d=3`, choosing a polylogarithmic Vaughan cutoff makes every boundary/Type-I packet arbitrary-logarithmically small pointwise in the prescribed target `N`, by reducing each to a polylogarithmic family of Möbius progressions and applying Davenport. The first surviving packet is an explicit Vaughan Type-II sum (G190.2). Its first Cauchy step produces fixed-target two-Möbius affine correlations (G190.3), with macroscopic intercept `N` and varying internal slopes. To reach the weak `o(N/log N)` goal, one needs only a sufficiently strong fixed logarithmic saving over the trivial Type-II second moment, not full square-root or diagonal-order cancellation. Current large-sieve and FR/Wright theorems average the wrong variable; direct trace-function power saving excludes the additive-character modes visible before Cauchy, while useful Kloosterman trace phases appear only after Cauchy has created the fixed-target Möbius correlation; current Möbius-Fourier results give almost-all-target rather than every-target control. Thus `d=3` remains open, but the missing theorem is now sharply localized to fixed-target internal-slope Möbius decorrelation.**

Primary-source provenance and the full derivation are recorded in `TRACE.md`. No Lean/lake command was run. No push was performed. All G190-owned writes are under `outputs/G190/`.
