# G134 RESULT — signed affine cutoff kernels

Date: 2026-08-29  
Durable child: `goldbach-g134-260829`  
Logical session: `s_c5d8bf72afb9e3bed574b2be`

## Verdict

**Status: proved no-go for every fixed-cardinality signed affine cutoff family; growing-step signed kernels remain algebraically viable but do not close the theorem interface. Goldbach remains open.**

The convexity hypothesis in Route071/G129 was genuinely restrictive. Once negative affine weights are allowed, the survival kernel need not be monotone and the old convex semiprime argument does **not** extend verbatim. Nevertheless three rigorous obstructions survive:

1. the full-centered parity term `mathfrak S(N) mu(m)` is exactly invariant under every affine combination with `sum theta_j=1`;
2. the exact plateau `F=1` below the smallest cutoff leaves an unavoidable subpower semiprime and an unavoidable pure-parity `Omega=3` cell;
3. if the number of distinct effective cutoffs is bounded independently of `N`, then there is also an unavoidable **macroscopic fixed-power `Omega=3` plateau cell** with physical coefficient exactly zero and centered coefficient `-mathfrak S(N)`.

Thus a fixed finite signed affine combination cannot do what G134 asks. To evade the fixed-cardinality theorem while keeping a positive fixed-power top cutoff, the number of effective breakpoints must grow at least on the order of `log log N`.

That escape is not ruled out by elementary coefficient algebra. In fact an exact-rational finite-grid probe finds a signed profile at `eta_max=1/3` for which all 259 squarefree exponent-grid cells of mesh `1/12` and total exponent at most `1` have nonnegative normalized centered coefficient. This is **computation only**, not a continuum theorem, and it deliberately misses the smaller plateau interval that the fixed-cardinality theorem detects. It proves that one must not promote the convex no-go to arbitrary growing signed step kernels without a new argument.

Even if such a growing oscillatory kernel were optimized, its theorem-facing coefficient still contains the same exposed Mobius/least-prime structure as Route070 and the same mandatory quotient prime. No audited Wright/Maynard/Assing--Blomer--Li/Bettin--Chandee/Chen switching theorem controls that joint pre-Cauchy object. Hence G134 produces no Goldbach closure.

---

## 1. Legal signed affine combinations and the allowed growth of the weights

Write

\[
L=\log N,\qquad \ell=\log\log N,
\]

and let

\[
\alpha_j=N^{\eta_j},\qquad
\sum_{j=1}^{J(N)}\theta_j=1,
\qquad
T_N:=\sum_j|\theta_j|.
\]

For a finite family the exact algebra is unconditional: one may form

\[
\mathcal E_\theta(N)
 :=\sum_j\theta_j\mathcal E_\triangle(N;\alpha_j).
\]

Suppose the individual cutoff errors are available uniformly as

\[
\mathcal E_\triangle(N;\alpha_j)
 =\mathcal E_*(N)+O_B(N/L^B)
\]

for every fixed `B`. Then

\[
\mathcal E_\theta(N)
 =\mathcal E_*(N)+O_B\!\left(T_N\frac{N}{L^B}\right).
\]

Therefore the currently audited arbitrary-log package safely permits

\[
\boxed{T_N\le L^C}
\]

for any one fixed constant `C`: to obtain a requested `O_A(N/L^A)` error, ask the individual estimates for `B>A+C+2`. This includes fixed weights, `L^{o(1)}` total variation, and `J(N)` growing provided the **total variation**, not merely the number of terms, is polynomial in `L`.

By contrast, a super-polylogarithmic total variation such as `T_N=L^{\ell}` is **not justified** by a black-box statement that only gives every fixed logarithmic saving. Some individual coefficient errors are exponentially small in `sqrt(log alpha_min)`, but the Bombieri--Vinogradov pieces are only used with arbitrarily large *fixed* logarithmic saving. One may not silently let that exponent grow with `N`.

### Uniformity for `N`-dependent cutoff locations

The relevant band is

\[
\alpha_-:=\exp(\ell^3)
\le \alpha_j\le N^{\eta_0},
\qquad \eta_0<1/2\text{ fixed}.
\]

The G106/G116 ingredients can be used uniformly on this band:

- the coefficient zero-free estimates are worst at the lower endpoint `alpha_-` and are uniform for every `R>=alpha_-`;
- the low-side Bombieri--Vinogradov modulus is worst at the upper endpoint and remains `<=N^{eta_0} polylog(N)<<N^{1/2}/L^D`;
- nonprimitive errors are worst at `alpha_-`;
- the small-`x_m` exceptional support is at worst `N^{eta_0+o(1)}`, hence power-negligible compared with `N/L^A`;
- G116's repaired `U_N,V_N` high-block estimates are uniform for cutoffs `R>=alpha_-`.

Thus an `N`-dependent ladder inside this fixed-slack band is analytically compatible with the existing infrastructure **provided** `T_N<=L^C`. This is an error-bookkeeping lemma, not a new distribution theorem.

---

## 2. Exact signed survival kernel

Combine duplicate cutoffs and sort them. Define

\[
\boxed{
F_N(t)=\sum_j\theta_j\,\mathbf 1_{t\le\eta_j}.
}
\]

No positivity is assumed. Hence `F_N` may oscillate and may take values outside `[0,1]`. The only universal endpoint facts are

\[
\boxed{F_N(t)=1\quad(t\le\eta_{\min})}
\]

because `sum theta_j=1`, and

\[
\boxed{F_N(t)=0\quad(t>\eta_{\max}).}
\]

For a primitive squarefree composite `m` in the bulk, with

\[
t_d:=\frac{\log d}{L},
\]

the exact physical divisor kernel is

\[
\boxed{
W_F(m)=\sum_{d\mid m}\mu(d)\log d\,F_N(t_d).
}
\]

The complete-centered coefficient is therefore

\[
\boxed{
C_F(m)=W_F(m)+\mathfrak S(N)\mu(m)+\rho_F(m),
}
\]

where the audited pointwise/bulk remainder is multiplied by at most `T_N`; the usual nonprimitive and very-small-`x_m` sectors must still be handled globally as in G119/G120/G116.

The key invariant is exact:

\[
\sum_j\theta_j\,\mathfrak S(N)\mu(m)
=\mathfrak S(N)\mu(m).
\]

A signed cutoff can only try to **physically compensate** this parity term cell by cell. It cannot remove it from the centered representation as an affine identity.

---

## 3. Exact semiprime, `Omega=3`, and smooth-core constraints

Assume all divisors containing the displayed rough factor lie above `eta_max`.

### 3.1 One-small-prime semiprime

For `m=pq`, put `x=log p/L`. If `q` and `pq` are above the top cutoff,

\[
W_F(pq)=-\log p\,F_N(x),
\]

hence

\[
\boxed{
C_F(pq)=\mathfrak S(N)-\log p\,F_N(x)+\rho_F(pq).
}
\]

Thus negative `F_N(x)` makes this semiprime sector favorable; this is exactly why the convex no-go does not survive unchanged.

### 3.2 Two-small-prime plus one rough prime

For `m=p_1p_2q`, write

\[
x=\frac{\log p_1}{L},\qquad y=\frac{\log p_2}{L}.
\]

Then

\[
\boxed{
W_F(m)
=-LxF_N(x)-LyF_N(y)+L(x+y)F_N(x+y).
}
\]

Since `mu(m)=-1`, nonnegativity at parity scale requires

\[
L\{(x+y)F_N(x+y)-xF_N(x)-yF_N(y)\}
\gtrsim \mathfrak S(N).
\]

Define the normalized parity-scale profile

\[
H_N(t):=\frac{L}{\mathfrak S(N)}tF_N(t).
\]

Then the formal target is

\[
H_N(x+y)-H_N(x)-H_N(y)\gtrsim1.
\]

This makes clear that a useful signed kernel must oscillate at amplitude only about `mathfrak S(N)/L` on fixed-power exponents; derivative-scale values of order `1` are unnecessary there.

### 3.3 General smooth core

Let `m=ar`, where every prime of `r` exceeds the top cutoff and `a` is the part built from cutoff-visible primes. Then

\[
\boxed{
W_F(ar)=\sum_{d\mid a}\mu(d)\log d\,F_N(t_d).
}
\]

If the entire smooth core lies below the minimum cutoff,

\[
a\le N^{\eta_{\min}},
\]

then `F_N(t_d)=1` for every divisor `d|a`, so the classical divisor identity gives

\[
\boxed{W_F(ar)=-\Lambda(a).}
\]

This conclusion is independent of every signed weight.

---

## 4. Endpoint no-go that survives every signed kernel

Take the smallest legal cutoff to be the certified subpower scale

\[
\eta_-:=\frac{\ell^3}{L},
\qquad
\alpha_-=e^{\ell^3}.
\]

### 4.1 Frozen subpower semiprime

Choose a prime `p` with

\[
\log p\asymp \tfrac12\ell^3,
\]

so `p<alpha_-`, and choose `q` so that `pq` is macroscopic and `q` is above every cutoff. Then

\[
F_N(\log p/L)=1,
\]

and

\[
C_F(pq)=\mathfrak S(N)-\log p+o(\log p)<0
\]

for large `N`, since `log p` is of order `ell^3` whereas the singular-series factor grows much more slowly.

Hence **no signed affine kernel can make all squarefree coefficients nonnegative**. At best the derivative obstruction is pushed into the certified subpower core.

### 4.2 Frozen pure-parity `Omega=3`

Choose primes `p_1,p_2` with `p_1p_2<=alpha_-` and one rough prime `q` above the top cutoff, with `p_1p_2q` macroscopic. Since the smooth core `a=p_1p_2` is composite,

\[
W_F(p_1p_2q)=-\Lambda(p_1p_2)=0,
\]

while

\[
\mu(p_1p_2q)=-1.
\]

Therefore

\[
\boxed{C_F(p_1p_2q)=-\mathfrak S(N)+\rho_F(m).}
\]

This is the signed analogue of G129's frozen pure-parity cell, now located at subpower scale.

---

## 5. New fixed-cardinality theorem: a fixed-power `Omega=3` survivor

This is the strongest new no-go proved in G134.

### Theorem

Fix `eta_0<1/2`. Let `F_N` be any signed survival step function coming from at most `J` distinct effective cutoffs, where `J` is independent of `N`, all cutoffs lie below `eta_0`, and the smallest cutoff tends to zero (in particular it may be `eta_-=ell^3/L`). Then along an infinite sequence of `N` there is a macroscopic squarefree `Omega=3` cell

\[
m=p_1p_2q\asymp N
\]

with all three relevant fixed exponents bounded away from zero, for which

\[
\boxed{W_F(m)=0}
\]

exactly and hence

\[
\boxed{C_F(m)=-\mathfrak S(N)+\rho_F(m).}
\]

Consequently a fixed-cardinality signed affine family cannot push every fixed-power hostile cell into the subpower core.

### Proof

Sort the distinct breakpoints

\[
0<\eta_1(N)<\cdots<\eta_J(N)\le\eta_0.
\]

Pass to a subsequence on which every breakpoint has a limit.

**Case 1: every breakpoint tends to zero.** Then for any fixed `t` near `1/3`, eventually

\[
F_N(t)=F_N(2t)=0.
\]

Choose three rough primes in fixed boxes whose logarithmic exponents sum to `1`; every nontrivial divisor lies above the top cutoff. Thus `W_F=0` and the odd parity gives `-mathfrak S(N)`.

**Case 2: some breakpoint has a positive limit.** Let `r` be the first index with

\[
\eta_r(N)\to a>0.
\]

Then `eta_{r-1}(N)->0` (with `eta_0:=0` if `r=1`). Let `T` be the limit of the top cutoff. Choose a fixed

\[
0<t<\min\{a/3,(1-T)/3\}.
\]

For all sufficiently large `N`, both `t` and `2t` lie strictly in the same breakpoint-free plateau

\[
\eta_{r-1}(N)<t<2t<\eta_r(N).
\]

Hence

\[
F_N(t)=F_N(2t)=c_N
\]

for some real `c_N`, with no sign restriction. Choose `p_1,p_2` in sufficiently narrow fixed-power boxes inside this plateau and choose `q` with exponent `1-t_{p_1}-t_{p_2}>T`, so `p_1p_2q\asymp N`. Every divisor containing `q` is invisible. Because the same constant `c_N` is used at `p_1`, `p_2`, and `p_1p_2`,

\[
\begin{aligned}
W_F(p_1p_2q)
&=-c_N\log p_1-c_N\log p_2+c_N\log(p_1p_2)\\
&=0
\end{aligned}
\]

**exactly**. This leaves the centered odd-parity coefficient `-mathfrak S(N)`.

No positivity, monotonicity, or bound on the values of `F_N` was used.

### Quantitative corollary

Suppose the top cutoff remains at least one fixed positive constant and all cutoffs are bounded by `eta_0<1/2`. To prevent the above plateau identity below a fixed safe constant `c>0`, every successive low breakpoint must have multiplicative ratio at most `2`. Hence the number of effective steps must satisfy

\[
J(N)\ge \log_2\!\frac{c}{\eta_-}+O(1)
 =\log_2 L-3\log_2\ell+O(1).
\]

Therefore

\[
\boxed{J(N)=\Omega(\log\log N)}
\]

is a necessary condition for any signed-kernel strategy that hopes to remove all fixed-power plateau `Omega=3` survivors.

This lower bound concerns the **number of breakpoints**, not their total variation. It does not by itself violate the error budget.

---

## 6. Growing signed meshes: not ruled out algebraically

The theorem above deliberately leaves open `J(N)->infinity`. A growing mesh can eliminate macroscopic plateaux while keeping `T_N` small, because after the initial jump from the mandatory value `F=1` below `eta_-`, all fixed-power values may be only `O(mathfrak S(N)/L)`.

This is not merely formal. The exact-rational script

`outputs/G134/signed_kernel_probe.py`

uses the exponent grid `1/12`, top cutoff `1/3`, and the normalized values

\[
H(1/12)=-8,\quad
H(1/6)=-2,\quad
H(1/4)=-2,\quad
H(1/3)=-1/2.
\]

It enumerates every nondecreasing squarefree exponent multiset on that grid whose total exponent is at most `1`, including repeated exponents as distinct primes in the same size box. There are `259` cells. For each cell it computes exactly with rational arithmetic

\[
\frac{C_F}{\mathfrak S(N)}
=\sum_{\emptyset\ne S}(-1)^{|S|}H\!\left(\sum_{i\in S}t_i\right)
+(-1)^k,
\]

with `H=0` above `1/3`.

Output:

```text
grid=1/12, eta_max=4/12, cells=259
h samples: {'1/12': '-8', '2/12': '-2', '3/12': '-2', '4/12': '-1/2'}
plateau Omega3 identity: PASS
negative centered grid cells: 0
worst centered cell: (Fraction(1, 2), (4, 4, 4), Fraction(3, 2))
finite-grid signed feasibility check: PASS
```

This is **computational evidence only**. It is not a proof for continuous exponent cells, prime existence in every infinitesimal box, or the global Goldbach sum.

The sample also explains why a finite predetermined LP cannot be used casually as a universal no-go. A signed step function can prescribe essentially arbitrary values at finitely many separated exponent samples. The hostile plateau found in Section 5 sits between `eta_-` and the first sampled fixed exponent and is therefore absent from this coarse grid. Filling that gap requires the growing `Omega(log log N)` mesh.

No proof was found that a legal growing mesh can make the continuum of fixed-power centered cells nonnegative. Conversely, no valid finite-cell contradiction was found once the number of signed breakpoints is allowed to grow. The correct status is therefore **open algebraic optimization**, not impossibility.

---

## 7. Comparison with the Route070 special coefficient

On the one-exposed-small-prime sector, the signed physical weight is of the form

\[
\omega_p\asymp \log p\,F_N(\log p/L).
\]

After the Route070 canonical least-prime grouping `q=pc`, squarefree support still gives

\[
\lambda_F(q)
 =\omega_{P^-(q)}\mu\!\left(\frac q{P^-(q)}\right)
 =-\mu(q)\,\omega_{P^-(q)}
\]

on the selected least-prime sector.

Thus oscillatory cutoff smoothing does not remove Mobius parity; it only multiplies the already-exposed least-prime Mobius coefficient by a size-dependent scalar. If fixed-power `F_N` is tuned at parity scale `O(mathfrak S/L)`, then `omega_p=O(mathfrak S)` there, so coefficient size is manageable. That is useful bookkeeping, but it does not change the missing theorem.

Direct source checks confirm the interface mismatch:

- Wright's primary theorem controls multiplicative convolutions `mn=a (mod q)` with divisor-bounded/Siegel--Walfisz coefficient sequences. It does not retain the mandatory quotient prime `Lambda((N-ab)/q)`.
- Assing--Blomer--Li give strong prime-in-AP/Titchmarsh and Kloosterman machinery, but not the simultaneous prime quotient together with the least-prime rough/Mobius selector.
- Bettin--Chandee is a downstream trilinear Kloosterman-fraction estimate; obtaining its phase requires transformations after which deleting the quotient-prime/rough selector would be exactly the illegal step identified in Route070.
- Wu/Runbo Chen inequalities and Matomaki--Zuniga weighted switching contain irreversible positivity steps (`S_4` dropped by nonnegativity; `W^+=max(W,0)` and `|mu|`), so they cannot estimate the signed affine packet without losing the intended cancellation.

Accordingly the theorem target remains a Route070-type **joint pre-Cauchy signed additive-product estimate with the prime quotient retained**. A signed cutoff kernel does not supply it.

---

## 8. Primary-source and endpoint audit notes

The source-level checks relevant to this child were repeated rather than inherited blindly.

- Huang--Li source `Huang-Li_CANT_2019_updated.tex`: Lemma `serieslemma` uses the actual Perron contour with `sigma_0=1/log R`, `sigma_1=-c_2/log T`, and `T=exp(sqrt(c_2 log R))`. In equation `e4.1` the pre-swap condition is the strict moving endpoint `k<(N-n)/alpha`; the final swapped display drops that moving support. The Route006/064 endpoint repair is therefore necessary.
- Wu 2008: Lemma 2.2 explicitly says the `S_4` term after (2.3) is dropped by non-negativity.
- Matomaki--Zuniga Alterman: the weighted switching setup explicitly replaces the bad part by `W^+=max(W,0)` and then by `|mu(n)|W^+(n)`.
- Runbo Li 2026: the improved Chen packet is still assembled from one-sided sieve/switching estimates.
- Wright cached source: the main object is an average over moduli of a multiplicative congruence `mn=a mod q` for divisor-bounded sequences, one satisfying Siegel--Walfisz.
- Assing--Blomer--Li: Theorem `PrimeAp` and the Titchmarsh results allow strong uniform shifts/residues, but the source does not impose primality of a second quotient generated after the additive-product regrouping.
- Bettin--Chandee: Theorem 1 is a trilinear Kloosterman-fraction bound for arbitrary coefficient sequences; it is a downstream exponential-sum engine, not a direct signed Goldbach quotient-prime theorem.

---

## 9. Classification of claims

| Claim | Status |
|---|---|
| Signed survival formula `F=sum theta 1_{t<=eta}` | `exact_identity` |
| Endpoint plateaux `F=1` below min, `F=0` above max | `exact_identity` |
| Full-centered `mathfrak S(N)mu(m)` invariance | `exact_identity` |
| Error summation safe for `T_N<=L^C` | `proved_error_bookkeeping` |
| Uniform cutoff band `alpha_- <= alpha <= N^{eta_0}`, `eta_0<1/2` | `proved_from_audited_G106/G116/BV_ingredients` |
| Frozen subpower semiprime | `proved_no_go` |
| Frozen subpower pure-parity `Omega=3` | `proved_no_go` |
| Fixed-cardinality signed family leaves fixed-power `Omega=3` plateau cell | `proved_no_go` |
| Necessary growing step count `J(N)=Omega(log log N)` | `proved_corollary` |
| 259-cell `1/12` signed grid is feasible | `computational_evidence` |
| A growing signed mesh solves every continuum fixed-power cell | **not proved** |
| Current Route070/Wright/ABL/Chen machinery estimates the resulting joint packet | **no** |
| Goldbach conjecture | **open** |

---

## 10. Recommendation to the parent route

The signed-affine direction should **not** be discarded, but its target must be narrowed.

A useful next child should no longer test fixed `J`: Section 5 settles that negatively. It should instead study a growing breakpoint mesh with

\[
J(N)\asymp \log\log N\quad\text{or larger},
\qquad
T_N\le L^C,
\]

and ask one of two precise questions:

1. **continuum coefficient problem:** prove or disprove existence of a parity-scale profile `H_N(t)=(L/mathfrak S)tF_N(t)` whose alternating subset-sum coefficients are nonnegative for every macroscopic squarefree exponent simplex outside the certified `alpha_-` core;
2. **theorem-interface problem:** for such an explicit mesh, derive the resulting weighted least-prime coefficient `lambda_F(q)=-mu(q)omega_{P^-(q)}` and test whether its additional oscillation yields any new cancellation *before* Cauchy while retaining `Lambda((N-ab)/q)`.

Until one of those succeeds, the strongest certified conclusion is the fixed-cardinality no-go plus the `Omega(log log N)` necessary mesh-growth condition above.
