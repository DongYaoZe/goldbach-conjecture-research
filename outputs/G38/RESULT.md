# G38 RESULT — high-divisor parity tail in Route 006

Date: 2026-08-28

Status: **open**. I found unconditional subrange progress and a sharper localization of the obstruction, but no proof of `(TSC-1S)` and hence no proof of binary Goldbach.

## Executive verdict

Starting from

\[
S_2(\alpha)
=-\sum_{d>\alpha}\mu(d)\log d
 \sum_{k<N/d}\mu^2(dk)\Lambda(N-dk),
\qquad
\alpha=N^{1/2}(\log N)^{-L},
\tag{HD}
\]

I obtained four robust conclusions.

1. **A genuine part of the nominal “high-divisor tail” is already unconditional.** After expanding `mu^2`, a dyadic block has exact prime moduli
   \[
   q=dgc^2=[d,b^2].
   \]
   The auxiliary factors `g,c` can be truncated at arbitrary polylogarithmic size with arbitrary logarithmic saving. Consequently, for every requested saving `A`, there is an explicit fixed exponent `M=M(A)` such that ordinary Bombieri–Vinogradov controls all
   \[
   N^{1/2}(\log N)^{-L}<d\le N^{1/2}(\log N)^{-M}
   \]
   whenever the parent chooses one fixed `L>M`.

2. **The strongest beyond-square-root distribution theorems do not cover the remaining raw coefficient.** The failure is exact, not rhetorical. BFI/Maynard/Lichtman/Pascadi require well- or triply-well-factorable weights (or specific linear-sieve weights). The G38 coefficient has nonzero support on moduli which those definitions force to vanish, including prime moduli for the two-sided problem and rough balanced semiprimes in the dangerous one-sided parity class. Lichtman fixes the large-residue `a=N` issue but not the factorability issue. Maynard's uniform-residue paper handles some conveniently factorable subfamilies, not the rough remainder.

3. **Cauchy/dispersion identifies an explicit fixed-target off-diagonal barrier.** Squaring a dyadic block produces correlations
   \[
   \sum_k\Lambda(N-d_1k)\Lambda(N-d_2k),
   \]
   averaged with the crucial sign `mu(d1)mu(d2)`. Individual prime-pair upper bounds lead only to `O(N polylog N)` at the critical scale, whereas Route 006 needs control at `N/log^2N`. The missing object is a signed average of these fixed-`N` prime-pair correlations, not ordinary distribution of primes by itself.

4. **At the extreme high end the progression variable disappears completely.** Exactly for `d>N/2`,
   \[
   S_{2,>N/2}
   =-\sum_{N/2<d<N}\mu(d)\log d\,\Lambda(N-d),
   \tag{1}
   \]
   a fixed-target reflected Möbius-prime convolution. No Bombieri–Vinogradov, well-factorable modulus theorem, Vaughan identity, or Type-II argument automatically restores a long averaging variable here.

The upshot is that Route 006 has a useful **unconditional BV wedge plus structured-modulus subranges**, but the remaining rough/even-parity tail still asks for genuinely new parity-sensitive pointwise information.

---

## 1. Exact dyadic expansion

**[`proved_lemma`]** Since `mu(d)` forces `d` squarefree, expand

\[
\mu^2(dk)=\sum_{b^2\mid dk}\mu(b).
\]

For squarefree `b`, put `g=(b,d)` and `b=gc`. Then

\[
g\mid d,\qquad(c,d)=1,
\]

and, because `d` is squarefree,

\[
b^2\mid dk\iff gc^2\mid k.
\]

Writing `k=gc^2\ell` gives the exact identity on any dyadic `D<d<=2D`:

\[
\boxed{
S_{2,D}
=-\sum_{D<d\le2D}\mu(d)\log d
 \sum_{g\mid d}\mu(g)
 \sum_{\substack{c\ge1\\(c,d)=1}}\mu(c)
 \sum_{\ell<N/(dgc^2)}\Lambda(N-dgc^2\ell).
}
\tag{2}
\]

The progression modulus is

\[
\boxed{q=dgc^2=[d,b^2].}
\tag{3}
\]

The script `check_expansion.py` independently tested 888 `(N,d)` instances up to `N=420`; `check_expansion.txt` reports no failures and maximum floating discrepancy `7.11e-15`.

---

## 2. Polylogarithmic auxiliary factors may be discarded

**[`proved_lemma`]** The trivial bound

\[
\sum_{\ell<N/q}\Lambda(N-q\ell)\le \frac{N\log N}{q}
\]

and the elementary dyadic divisor estimates

\[
\sum_{D<d\le2D}\frac1d\sum_{g\mid d}\frac1g\ll1,
\]

\[
\sum_{D<d\le2D}\frac1d
 \sum_{\substack{g\mid d\\g>G}}\frac1g\ll G^{-1}
\]

give

\[
S_{2,D}(c>C)\ll \frac{N(\log N)^2}{C},
\qquad
S_{2,D}(g>G)\ll \frac{N(\log N)^2}{G}.
\tag{4}
\]

After summing `O(log N)` dyadic blocks, take for example

\[
C=G=(\log N)^{A+20}.
\tag{5}
\]

Both tails are then `O_A(N/log^A N)` with large slack.

---

## 3. Precise unconditional BV range

**[`literature` + `proved_lemma`]** Let `B_BV(A')` be an exponent for the standard arbitrary-log-saving Bombieri–Vinogradov theorem: moduli

\[
q\le N^{1/2}(\log N)^{-B_{BV}(A')}
\]

have total prime-progression discrepancy `O(N/log^{A'}N)` in a standard `L^1` formulation strong enough to absorb maxima over reduced residues/endpoints.

Set

\[
R=A+20,
\qquad
A'=2A+50,
\]

and

\[
\boxed{
M=B_{BV}(2A+50)+3R+10.
}
\tag{6}
\]

For `g<=log^R N`, `c<=log^R N` and

\[
D\le N^{1/2}(\log N)^{-M},
\]

(3) gives

\[
q\le2DG C^2
\le N^{1/2}(\log N)^{-B_{BV}(2A+50)}
\]

for sufficiently large `N`. Grouping equal `q` introduces only divisor-power multiplicities, absorbed by the deliberately oversized BV saving exactly as in the Huang–Li squarefree-expansion bookkeeping.

Therefore, if Route 006 takes one fixed

\[
L>M,
\]
then

\[
\boxed{
N^{1/2}(\log N)^{-L}<d
\le N^{1/2}(\log N)^{-M}
}
\tag{7}
\]

is an **unconditionally controlled portion of the high-divisor tail**.

This is the main positive result of G38.

---

## 4. Exact endpoint obstruction

**[`proved_lemma`]** If `N/2<d<N`, then the strict condition `k<N/d` allows only `k=1`. Hence

\[
\boxed{
S_{2,>N/2}
=-\sum_{N/2<d<N}\mu(d)\log d\,\Lambda(N-d)
=-\sum_{n<N/2}\Lambda(n)\mu(N-n)\log(N-n).
}
\tag{8}
\]

This is target-dependent and pointwise in the even integer `N`. It is not an average over Goldbach targets and cannot be replaced by an averaged Chowla-type statement.

Equation (8) explains why increasing the exponent of distribution for primes is not, by itself, enough: once `d` is this large there is no modulus average left.

---

## 5. One-sided sign analysis

Define

\[
A_d(N)=\sum_{k<N/d}\mu^2(dk)\Lambda(N-dk)\ge0.
\]

Then

\[
S_2=-\sum_{d>\alpha}\mu(d)\log d\,A_d(N).
\tag{9}
\]

Thus odd squarefree factorization parity (`mu(d)=-1`) is favorable for a lower bound, while even parity (`mu(d)=+1`) is dangerous. In particular prime `d` is positive and may be discarded in a lower-bound argument. This nuance matters: prime support alone refutes application of well-factorability to a **two-sided** estimate, but it is not by itself a one-sided obstruction.

The dangerous class begins with squarefree semiprimes.

### Attempt to simplify `(TSC-1S)` to an `S2`-only statement

From Route 006,

\[
\mathcal E_\triangle
=S_2+\mathfrak S(N)C_\mu(N)+o(N/\log^2N).
\tag{10}
\]

With only

\[
|C_\mu(N)|\le \mathcal A(N)N+o(N/\log^2N),
\]

the worst lower value is `C_mu=-A(N)N`. Therefore a raw `S2` lower bound that would uniformly imply the parent's `(TSC-1S)` must at least be as strong as

\[
S_2\ge
\mathfrak S(N)
\{\mathcal A(N)-(1-\delta)(1-\mathcal A(N))\}N
+o(N/\log^2N).
\tag{11}
\]

This is an order-`N` requirement and is not a useful simplification. So the attempted elimination of `C_mu` fails algebraically before any sieve theorem is used.

A separate direct positivity criterion is weaker than an asymptotic and bypasses `(TSC-1S)`: since `S1=\mathfrak S(N)N+o(N/log^2N)`, it would suffice to show

\[
S_2\ge-\mathfrak S(N)N+\eta N/\log^2N
\tag{12}
\]

for a fixed positive `eta` large enough to dominate the remaining errors. No checked theorem proves (12) either.

---

## 6. Why the record beyond-square-root theorems do not close the tail

### BFI and Maynard II

**[`literature`]** Maynard, *Primes in Arithmetic Progressions to Large Moduli II: Well-Factorable Estimates*, arXiv:2006.07088, records BFI at level `x^(4/7-eps)` for well-factorable weights, and proves level `x^(3/5-eps)` for triply-well-factorable weights. These theorems use fixed residue `a`.

**[`proved_lemma`: exact support mismatch]** If `lambda_q` is well-factorable of level `Q`, choose the required factorization `Q=sqrt(Q)*sqrt(Q)`. A prime `q` with `sqrt(Q)<q<=Q` has no admissible factorization, so `lambda_q=0`. Triply-well-factorable weights similarly vanish on large primes for the split `Q^(1/3)^3`.

The G38 coefficient is nonzero at `q=d` prime (`g=c=1`), hence is not in these classes.

More importantly for the **one-sided** problem, a dangerous rough semiprime

\[
q=p_1p_2\asymp Q,
\qquad p_1,p_2\asymp Q^{1/2},
\]

also fails well-factorability: choose `Q1=Q^(1/3)`, `Q2=Q^(2/3)`. No divisor of such `q` can simultaneously supply an admissible small factor and cofactor.

### Lichtman 2023

**[`literature`]** Jared Duker Lichtman, arXiv:2309.08522, obtains triply-well-factorable distribution to `66/107`, and a large-residue-uniform version of Theorem 1.7. With Kim–Sarnak `theta=7/32`, the latter permits

\[
|a|<x^{1+\varepsilon}
\]

at level

\[
153/256-\varepsilon\approx0.59766-\varepsilon.
\]

This is highly relevant because it allows `a=N~x`. The exact remaining failure is **triply well-factorability of the G38 coefficient**, not residue uniformity.

### Pascadi 2025

**[`literature`]** Alexandru Pascadi, arXiv:2505.00653, Theorem 1.3 reaches `x^(5/8-eps)` for triply-well-factorable weights and `x^(3/5-eps)` for a specific upper-bound well-factorable linear-sieve weight. Its prime theorem is stated for fixed nonzero `a`.

G38 fails both the weight hypothesis and the fixed-residue hypothesis.

### Maynard III: uniform residue classes

**[`literature`]** Maynard, arXiv:2006.08250, proves genuinely uniform-residue results beyond `1/2`, but requires convenient factorization of the modulus.

- Theorem 1.1 is completely uniform but has a weak error containing `delta*pi(x)`. After conversion to von Mangoldt scale this leaves `O(delta x)`, far larger than `x/log^2x` for fixed `delta`.
- Theorem 1.2 has arbitrary log saving, but only for moduli with a tightly prescribed three-factor size pattern.

Thus some structured `dgc^2` blocks can be treated, but rough balanced semiprime blocks remain.

### Runbo Li 2026

**[`literature`]** Runbo Li, *Primes in Arithmetic Progressions to Large Moduli and Refinements of Harman's Sieve*, arXiv:2602.20917v6 (27 May 2026), obtains bilinear/trilinear structured-modulus advances. His Theorem 1.1 assumes divisor-bounded product weights and

\[
Q_1^2Q_2<x^{1-\varepsilon},
\qquad
Q_1^7Q_2^{12}<x^{4-\varepsilon},
\]

for a fixed nonzero residue `a`.

The balanced dangerous semiprime case `Q1~Q2~x^(1/4)` fails the second condition explicitly:

\[
Q_1^7Q_2^{12}\asymp x^{19/4}>x^4.
\]

So even this 2026 bilinear range leaves a canonical rough block at the square-root boundary.

---

## 7. Friedlander–Iwaniec asymptotic sieve: the missing hypothesis is exactly parity-sensitive

**[`literature`]** I checked the primary PDF of Friedlander–Iwaniec, *Asymptotic sieve for primes*, arXiv:math/9811186. Their hypotheses include a remainder level

\[
x^{2/3}<D(x)<x
\]

and, crucially, the bilinear axiom

\[
\sum_m
\left|\sum_{N_0<n\le2N_0,\ mn\le x}
\gamma(n)\mu(mn)a_{mn}\right|
\le A(x)(\log x)^{-2^{22}},
\tag{13}
\]

with

\[
\gamma(n)=\sum_{d\mid n,d\le C}\mu(d)
\]

in their stated range of `N0,C`.

For the reflected Goldbach sequence `a_m=Lambda(N-m)`, (13) contains the correlation

\[
\mu(mn)\Lambda(N-mn).
\]

That is precisely the sort of parity-sensitive bilinear cancellation G38 lacks. FI therefore gives a very clean **interface for a breakthrough**, but it does not prove that interface for this sequence.

---

## 8. Dispersion/Cauchy: exact off-diagonal object and size gap

**[`proved reduction`; `open` estimate]** Localize a model block at `d~D`, `k~K`, `DK~N`:

\[
T=\sum_{d\sim D}a_d\sum_{k\sim K}\Lambda(N-dk).
\]

Cauchy gives

\[
|T|^2
\le K\sum_{d_1,d_2\sim D}
 a_{d_1}\overline{a_{d_2}}
 \sum_{k\sim K}
 \Lambda(N-d_1k)\Lambda(N-d_2k).
\tag{14}
\]

The off-diagonal inner sum is a fixed-target two-linear-form prime correlation. If one inserts only standard upper-bound sieve estimates for each `(d1,d2)`, the result is at natural scale

\[
|T|\ll DK(\log N)^{O(1)}\asymp N(\log N)^{O(1)}.
\tag{15}
\]

The needed Route-006 scale is `N/log^2N`. Thus unsigned dispersion has erased the essential `mu(d1)mu(d2)` cancellation and misses by at least a logarithmic-square factor.

Likewise, a BDH/large-sieve second moment of rough size `NQ log N`, combined with a coefficient `L^2` norm of order `Q^(1/2)`, yields `Q sqrt(N)` up to logarithms. At `Q~sqrt(N)` this is already order `N`.

The first genuinely new analytic target exposed by dispersion is therefore:

> obtain cancellation in a fixed-`N`, Möbius-signed average of the off-diagonal prime-pair correlations in (14).

No primary theorem checked in this task supplies it uniformly for every even `N`.

---

## 9. Vaughan/Heath–Brown and Chen switching

Vaughan or Heath–Brown identities turn `Lambda(N-dk)` into multiplicative Type-I/II pieces of the additive equation

\[
uv+dk=N.
\]

This is useful in the structured subranges covered by modern dispersion estimates. It does not remove (8): for `d>N/2`, `k=1` exactly, so the Type-II geometry degenerates back to a target-dependent additive convolution.

The identity

\[
\mu(d)\log d=-(\Lambda*\mu)(d)
\]

similarly rewrites the problem into a FI-like bilinear/trilinear parity form but supplies no estimate by itself.

Modern switching/weighted-sieve progress also remains on the almost-prime side of parity. In particular, I checked the current preprint Jiamin Li–Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224v2 (8 Aug 2026). It proves representations

\[
N=p+rq,
\]

with `p,q` prime, `r=1` or prime and `r<=q^0.9`. If `r` is prime, the squarefree complement `rq` has `mu(rq)=+1`, exactly the **negative** parity class in (9). Hence this substantial 2026 advance does not provide the signed cancellation needed here.

---

## 10. Finite evidence against sign deletion

**[`finite_verified`]** `probe_tail.py` and `probe_large_d_parity.py` were run on even targets up to `500000`.

For `alpha=sqrt(N)/log N`, the full raw high-divisor sum exhibits strong cancellation: the separate negative `mu=+1` mass is commonly around `-10N` to `-13N`, while the surviving signed sum is much smaller.

More sharply, in the exact endpoint slice `d>N/2`, the dangerous negative parity mass alone was:

| N | negative `mu=+1` mass / N | size relative to `N/log^2N` | whole signed slice / N |
|---:|---:|---:|---:|
|100000|-2.216|294|-0.0158|
|131072|-2.158|300|-0.0321|
|200000|-2.352|351|-0.0159|
|262144|-2.297|358|-0.0428|
|300000|-2.949|469|-0.0819|
|500000|-2.492|429|+0.0553|

For `N=300000`, the `Omega(d)` layers divided by `N` were approximately

\[
+1.7405\;(\Omega=1),
\quad -2.8410\;(\Omega=2),
\quad +1.1265\;(\Omega=3),
\quad -0.1080\;(\Omega=4).
\]

Thus the required small signed remainder is produced by cancellation **between parity layers**. Simply keeping the negative even-parity class and applying an upper bound loses hundreds of times the `N/log^2N` target on these finite examples.

This does not prove an asymptotic lower bound or obstruction; it falsifies the proposed crude one-sided mechanism on the tested range.

---

## 11. Exact list of surviving blockers

The first failed hypothesis or quantitative gap in each attempted route is:

- **BV:** modulus `q=dgc^2` leaves the square-root range once `d` exceeds (7).
- **BFI/Maynard II:** weight is not well-/triply-well-factorable; fixed-residue statements also do not allow `a=N`.
- **Lichtman:** residue uniformity is adequate, but triply-well-factorability fails.
- **Pascadi:** triply-well-factorability and fixed-residue hypotheses fail.
- **Maynard III:** either the error is too weak for an `N/log^2N` margin or the required convenient factorization is absent.
- **Runbo Li 2026:** fixed-residue hypothesis and explicit bilinear size inequalities leave balanced rough semiprimes uncovered.
- **FI asymptotic sieve:** parity-breaking hypothesis `(B)` is itself the missing reflected Möbius-prime bilinear estimate.
- **Cauchy/dispersion:** off-diagonal prime-pair upper bounds stop at `O(N polylog)`, not `N/log^2N`.
- **Vaughan/Heath–Brown:** the `d>N/2` block has no long complementary variable.
- **Chen/Harman/upper-bound sieve:** almost-prime control does not estimate the alternating squarefree factorization parity, and crude sign deletion is order `N`, not `N/log^2N`.

## Final assessment

**No proof or counterexample to Goldbach was obtained.** The best rigorous contribution of G38 is the exact `(d,g,c)` expansion and the resulting unconditional BV wedge, together with a theorem-by-theorem localization of what remains.

A plausible next target is no longer “improve the exponent of distribution” in the abstract. It is one of the following genuinely parity-sensitive statements:

1. a signed Type-II estimate of Friedlander–Iwaniec `(B)` flavor for the reflected sequence `Lambda(N-m)` uniformly in every even target `N`;
2. a dispersion theorem retaining the `mu(d1)mu(d2)` sign in the fixed-target off-diagonal correlations (14);
3. a direct pointwise bound for the reflected endpoint convolution (8), together with compatible control of the adjoining dyadic ranges.

Without one of these inputs, the modern beyond-square-root prime-distribution machinery clears structured pieces but does not deliver `(TSC-1S)`.
