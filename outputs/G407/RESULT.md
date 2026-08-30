# G407 RESULT — M1 first-crossing remains separable, but every cell contains a two-tiny-prime FS obstruction

Date: 2026-08-30
Durable child: `goldbach-g407-260830`

## Verdict

**Negative whole-M1 result with a positive exact interface lemma and a sharper structural obstruction. Goldbach remains OPEN.**

Work on the certified Route162 M1 survivor
\[
\frac47<\beta<\frac7{12},
\qquad
u=pr,
\qquad
m_-:=2-3\beta\le\tau:=\log_Np\le m_+:=4\beta-2,
\]
\[
\rho:=\log_Nr=\beta-\tau\in[m_-,m_+],
\qquad
P^+(r)\le N^{a+o(1)},
\qquad
a:=3\beta-\frac32,
\]
with `r` squarefree, tiny-supported, and containing at least two tiny primes.

The main conclusions are:

1. **The G395 random-permutation first-crossing selector can be applied exactly inside `r`, and the outer middle prime `p` does not recouple it.** After fixing `s=omega(d)`, one may group `p` with the complementary residual factor and obtain a literal two-variable FS coefficient with `N^{o(1)}` norm.
2. The exact FS Corollary-2.6 two-block saving geometry is
   \[
   \boxed{(a,m_-)\cup(m_+,b)},
   \qquad b:=\frac32-2\beta,
   \]
   while Lemma 2.7 requires a small residual divisor in
   \[
   \boxed{(2\beta-1,\frac34-\beta)}.
   \]
3. **No nonempty `(beta,tau)` subregion of the full Route162 M1 anatomy is uniformly deleted by this first-crossing + current FS 2.4/2.7 architecture.** For every M1 cell there is an admissible residual with exactly two tiny primes whose three possible two-block partitions all miss the strict FS windows.
4. A genuine positive subfamily remains: if the residual is much more ultra-smooth than Route162 forces,
   \[
   \boxed{P^+(r)\le N^{\gamma},\qquad
   \gamma<\frac72-6\beta,}
   \]
   with fixed margin, then a fixed first-crossing threshold forces the selected divisor into `(a,m_-)`, and FS Corollary 2.6 gives fixed-power deletion.
5. Direct two-residual Cayley energy, fixed-q FS Corollary 2.5, or applying FS to only two of the three factors while restoring the third absolutely are all quantitatively supercritical. A genuinely new three-factor reciprocal theorem or sub-diagonal signed joint energy is still required for the full M1 shape.

Thus the live M1 obstruction is **not selector coupling after the outer prime is present**. It is the existence of legal two-tiny-prime residual fibers whose factor geometry has no theorem-good two-block split.

---

## 1. Exact M1 geometry

Put
\[
a=3\beta-\frac32,
\qquad
m_-=2-3\beta,
\qquad
m_+=4\beta-2,
\qquad
b=\frac32-2\beta.
\]
For `4/7<beta<7/12`,
\[
\boxed{0<a<m_-<m_+<b<\beta.}
\]
Also
\[
\beta-a=b,
\qquad
\beta-m_-=m_+,
\qquad
\beta-m_+=m_-,
\]
\[
\boxed{m_--a=\frac72-6\beta,}
\qquad
m_+-a=\beta-\frac12,
\qquad
\boxed{m_+<2a.}
\]
The last inequality is important: **two tiny primes can already have total exponent anywhere in the M1 residual range.** M1 therefore does not force a high-multiplicity residual.

---

## 2. Exact first-crossing inside r stays separated after adjoining p

G395 gives, for squarefree `r`, a fixed-threshold exact identity
\[
\kappa(r)
=\sum_s\sum_{de=r\atop(d,e)=1}A_{Y,s}(d)B_s(e),
\]
where
\[
A_{Y,s}(d)=\kappa(d)1_{\omega(d)=s}\frac{c_Y(d)}s,
\]
\[
B_s(e)=\kappa(e)\binom{s+\omega(e)}s^{-1},
\]
and both coefficients have size `N^{o(1)}`.

On M1 the distinguished `p` is the unique prime factor of `u` in `[m_-,m_+]`, while every prime factor of `d,e` has exponent at most `a<m_-`.

Hence, after fixing `s`, define a one-variable grouped coefficient on `n=pe` by
\[
C_s(n)
=\sum_{pe=n\atop p\in M,\ e\text{ tiny-supported}}B_s(e)w_p(p).
\]
The middle prime factor is unique, so the relevant representation is unique up to harmless dyadic boundary multiplicity, and
\[
\boxed{|C_s(n)|\le N^{o(1)}.}
\]
Thus the theorem-facing family has the literal form
\[
\sum_d A_{Y,s}(d)
\left|\sum_n C_s(n)e_q(K\bar d\bar n)\right|.
\]
After the inner signed absolute value, the outer `A` coefficient can be paid by its `N^{o(1)}` norm and the support enlarged as in G381/G395.

Therefore:
\[
\boxed{\text{outer }p\text{ does not recouple the exact first-crossing selector.}}
\]
The obstruction found below is exponent/support geometry, not coefficient architecture.

The threshold must be fixed on the physical `(beta,tau)` cell before theorem use. Choosing it as a function of the exact outer prime would unnecessarily reintroduce moving coefficients.

---

## 3. Primary Fouvry--Shparlinski interface

Primary source independently checked:

É. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), printed pp.294--296. Cached PDF SHA-256:

`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

Lemma 2.4 allows an arbitrary fixed one-variable inner coefficient and moving terminal cutoffs, with both reciprocal lengths at most the modulus. Lemma 2.3 supplies averaged Cayley energy.

Published Corollary 2.6 gives
\[
Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4},
\]
and the symmetric second-branch derivation gives
\[
Q^{5/4}L^{3/4}M^{1/2}+QL^{3/4}M.
\]

Lemma 2.7 gives pointwise
\[
LM^{1/2}+q^{1/4}L^{1/2}M.
\]

All applications below use the root modulus
\[
Q=N^{1/2}.
\]

---

## 4. Exact Corollary-2.6 split polygon

Suppose the first grouped reciprocal factor has exponent `x` and the second has exponent `beta-x`.

The published Corollary-2.6 orientation has physical exponents
\[
E_1=\frac58+\frac34\beta-\frac14x,
\qquad
E_2=\frac12+\frac34\beta+\frac14x.
\]
Both are `<1` exactly when
\[
\boxed{a<x<m_-.}
\tag{407.1}
\]

The symmetric orientation is saving exactly when
\[
\boxed{m_+<x<b.}
\tag{407.2}
\]
These two intervals are complementary under `x -> beta-x`.

Therefore the complete two-block Corollary-2.6 saving set is
\[
\boxed{
C_{26}=(a,m_-)\cup(m_+,b).
}
\tag{407.3}
\]

For a divisor `d|r`, the useful form is the lower interval `(a,m_-)`; then the grouped complement `p(r/d)` lies automatically in `(m_+,b)`. Both source lengths are strictly below `Q` because `b<1/2`.

---

## 5. Exact Lemma-2.7 split polygon

After summing Lemma 2.7 over `q~Q`, the two powers for factor exponent `x` are
\[
E_{7,1}=\frac12+\frac12\beta+\frac12x,
\]
\[
E_{7,2}=\frac58+\beta-\frac12x.
\]
Thus the larger grouped factor must satisfy
\[
\boxed{2\beta-\frac34<x<1-\beta.}
\tag{407.4}
\]
Equivalently, the complementary small residual divisor must have exponent
\[
\boxed{
2\beta-1<x<\frac34-\beta.
}
\tag{407.5}
\]
Its width is
\[
\frac74-3\beta,
\]
exactly half the Corollary-2.6 lower-window width
\[
m_--a=\frac72-6\beta.
\]
So Corollary 2.6 is the stronger first-crossing target.

---

## 6. Optimize a fixed first-crossing threshold

Under the actual Route162 cap
\[
P^+(r)\le N^{a+o(1)},
\]
a first crossing at `Y=N^T` satisfies
\[
T<\lambda:=\log_Nd\le T+a+o(1).
\]
To put the entire selected interval into `(a,m_-)`, one needs
\[
T>a,
\qquad
T+a<m_-.
\]
This is possible iff
\[
2a<m_-
\iff
\boxed{\beta<\frac59.}
\]
But
\[
\frac47>\frac59.
\]
Therefore:
\[
\boxed{
\text{no fixed G395-style threshold forces all M1 residuals into Cor.2.6.}
}
\tag{407.6}
\]

Lemma 2.7 has an even narrower admissible residual interval and cannot improve this conclusion.

### Positive stronger-cap subfamily

If, beyond Route162, one has
\[
P^+(r)\le N^\gamma
\]
with
\[
\boxed{\gamma<\frac72-6\beta}
\tag{407.7}
\]
by fixed margin, choose
\[
a<T<m_--\gamma.
\]
Then every first-crossing divisor lies in `(a,m_-)`, and the exact selector/compression plus Corollary 2.6 yields a fixed-power estimate for this primitive M1 subfamily.

For Lemma 2.7 alone the corresponding sufficient cap is the stricter
\[
\gamma<\frac74-3\beta.
\]

So G407 does find a real theorem-facing subfamily, but it is not characterized by `(beta,tau)` alone and does not contain all Route162 M1 residuals.

---

## 7. Decisive no-go: every M1 cell contains a two-tiny-prime obstruction

The failure is stronger than the simple threshold-width calculation.

Fix any fixed-margin M1 `(beta,tau)` cell and put
\[
\rho=\beta-\tau.
\]
Choose a sufficiently small fixed `epsilon>0` and two tiny-prime exponents
\[
\boxed{
\sigma_1=a-\varepsilon,
\qquad
\sigma_2=\rho-a+\varepsilon=b-\tau+\varepsilon.
}
\tag{407.8}
\]
Since
\[
0<b-\tau\le b-m_- =\beta-\frac12<a,
\]
both exponents lie strictly inside `(0,a)` when `epsilon` is small.

Thus the Route162 M1 support allows a squarefree residual
\[
r=t_1t_2
\]
with exactly two tiny prime factors at these scales.

There are only three nontrivial two-block partitions of
\[
u=p t_1t_2.
\]

### (i) `p | t1 t2`
The exponents are
\[
(\tau,\rho)\in[m_-,m_+]^2,
\]
exactly the middle gap.

### (ii) `t1 | p t2`
At `epsilon=0` this is the exact boundary pair
\[
(a,b).
\]
With the strict perturbation it is
\[
(a-\varepsilon,b+\varepsilon),
\]
which is outside both open Corollary-2.6 intervals.

### (iii) `t2 | p t1`
The small side obeys, for sufficiently small `epsilon`,
\[
\sigma_2<2\beta-1,
\]
so it lies below the Lemma-2.7 small window and below the Corollary-2.6 lower window. The complementary side lies above the corresponding legal intervals. At the unperturbed endpoint,
\[
\tau+a\ge m_-+a=\frac12,
\]
showing directly why this partition hits the FS source-length boundary.

Hence none of the three possible two-block splits is strict-FS-good.

Because `r` has only two prime factors, **there is no fourth divisor choice for a more clever first-crossing rule to select**.

Therefore:
\[
\boxed{
\begin{gathered}
\text{For every fixed-margin M1 }(\beta,\tau)\text{ cell, the Route162 support contains}\\
\text{legal two-tiny-prime residual fibers with no Cor.2.6/Lemma2.7-good two-block split.}
\end{gathered}}
\tag{407.9}
\]

Consequently the exact beta/tau whole-cell deletion region for this architecture is
\[
\boxed{\varnothing.}
\tag{407.10}
\]

This does **not** say an M1 sum is large. It says the present selector + two-variable FS architecture cannot prove a uniform deletion from Route162 support alone.

---

## 8. Direct Cayley/energy alternatives also fail

### First Lemma-2.4 branch + both Cayley energies

The averaged bound contains the split-independent term
\[
Q^{7/8}LM.
\]
Since `LM=N^beta`, at `Q=N^{1/2}` its physical exponent is
\[
\boxed{\frac7{16}+\beta>1}
\]
throughout M1. At `beta=4/7` the excess is already `1/112`.

### Corollary 2.5(a)

After restoring q, the exponent is
\[
\boxed{\frac12+\frac{15}{16}\beta>1}
\]
throughout M1; at `beta=4/7` it equals `29/28`.

### Use FS only on d,e and restore p absolutely

One Corollary-2.6 orientation would require
\[
\tau+\lambda<m_-,
\]
impossible since `tau>=m_-` and `lambda>0`. The other requires a tiny factor exponent `>m_+`, also impossible.

### Use FS only on p,d and restore e absolutely

An unavoidable Corollary-2.6 term has exponent
\[
\frac12+\beta-\frac14\tau,
\]
so saving would require
\[
\tau>4\beta-2=m_+,
\]
again outside M1. Swapping orientations requires the residual divisor itself to exceed `m_+`.

Lemma 2.7 produces analogous impossible scale requirements.

Thus paying any one of the three families absolutely destroys the needed gain. Both tiny residual factors and the middle prime must be exploited in the same arithmetic theorem.

---

## 9. Generic product-residue energy remains critical

The G365 reduction gives
\[
|\mathcal T|
\ll \frac{Q}{\sqrt H}\mathcal E^{1/2},
\qquad
H=M/Q.
\]
Even granting ideal diagonal-scale energy
\[
\mathcal E\ll QM N^{o(1)}
\]
produces only
\[
Q^2N^{o(1)}=N^{1+o(1)}.
\]
So generic Cauchy, character orthogonality, complete-frequency Parseval, or ordinary q-dispersion cannot cross the theorem boundary. A successful energy theorem must be genuinely **sub-diagonal and signed**.

This also explains why opening the residual into more factors is not enough by itself: without a theorem monetizing their joint arithmetic, their diagonal masses multiply back to `M`.

---

## 10. Full Route125 weight/frequency/descent ledger

The grouped two-factor form does not alter the physical total scale
\[
M=N^\beta.
\]
Hence
\[
H\asymp M/Q=N^{\beta-1/2}
\]
and the Route125 Poisson prefactor is `H^{-1}`. Material frequencies cost no positive power after theorem use; high frequencies are killed by smooth Fourier decay.

G381's exact bounded-variation/Abel argument remains applicable: the arithmetic grouped coefficient is fixed, while the exact post-Poisson analytic amplitude is converted into the variable terminal cutoffs explicitly allowed by FS Lemma 2.4. Fixed adversarial `N` is retained in the primitive numerator; no target average is introduced.

For exact numerator descent `D=(Nj,q)`, the primitive obstruction (407.9) is already decisive, so descent cannot rescue a whole-cell theorem. On already-good positive subfamilies, the Route156 descent mechanism is compatible with the grouped two-factor form when the selector threshold is frozen before descent. Good descent layers gain negative powers of `D`; large source-overlength sectors are absolutely small because the larger Corollary-2.6 grouped exponent is `<b` and
\[
\beta+b=\frac32-\beta<1.
\]
For Lemma-2.7-good splits the larger grouped exponent is `<1-beta`, again making the large-descent sector power-saving.

This does not silently resolve unrelated original physical-modulus overlap layers outside the Route153/156 reciprocal root.

---

## 11. Search for another reciprocal theorem

A current literature search included Bettin--Chandee's trilinear Kloosterman-fraction theorem and Shparlinski's *On short products of primes in arithmetic progressions* (arXiv:1705.06087), whose Section 5 treats reciprocal exponential sums involving products of several primes.

No literal published theorem was found that simultaneously supplies:
- the highly unequal M1 middle/tiny length geometry;
- the exact signed first-crossing coefficient class;
- the Route125 modulus average and moving smooth weight;
- the fixed-target nonzero-frequency family;
- a sub-diagonal gain beyond the existing FS/BC energy scales.

The generic bilinear grouping in those results returns the same coefficient-blind/product-energy barrier rather than a new M1 deletion. This is a search result, not a theorem of impossibility about all possible future methods.

No withdrawn DRZ result is used.

---

## 12. Reproducibility

`outputs/G407/checker.py` uses exact rational arithmetic and verifies 35,779 rational M1 cells. It checks:
- all M1 ordering identities;
- legality of the two-tiny-prime obstruction;
- failure of all three two-block partitions in both Corollary 2.6 and Lemma 2.7 windows;
- first-crossing threshold widths;
- supercritical first-Cayley and Corollary-2.5 powers.

Output:

```text
exact rational M1 cells checked: 35779
ALL ASSERTIONS PASSED
```

---

## Final classification

| Statement | G407 verdict |
|---|---|
| G395 first-crossing selector applies exactly inside `r` | **PROVED/IMPORTED EXACT LEMMA** |
| outer middle prime `p` necessarily recouples selector coefficients | **REFUTED** |
| grouped `p*e` coefficient is a legal fixed one-variable FS coefficient | **PROVED INTERFACE LEMMA on fixed physical cells** |
| exact Cor.2.6 split set `(a,m_-)∪(m_+,b)` | **PROVED FROM PRIMARY FS** |
| exact Lemma-2.7 residual-divisor window `(2beta-1,3/4-beta)` | **PROVED FROM PRIMARY FS** |
| Route162 tiny cap `a` permits a universal first-crossing threshold in M1 | **NO** |
| stronger cap `gamma<7/2-6beta` gives a first-crossing deletion | **PROVED SUBFAMILY COMPONENT** |
| some nonempty `(beta,tau)` M1 cell is uniformly deleted from Route162 support by current two-block FS | **NO; region is empty** |
| explicit two-tiny-prime obstruction exists in every M1 cell | **PROVED STRUCTURAL NO-GO** |
| direct two-Cayley / Cor.2.5 / one-family-absolute routes save M1 | **NO, EXPLICIT POWER NO-GOS** |
| ordinary diagonal product-residue energy suffices | **NO; critical `N^{1+o(1)}` barrier** |
| current audited literature supplies the required unequal three-factor theorem | **NO THEOREM IDENTIFIED** |
| complete Route162 M1 deletion | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The G395 selector solves the coefficient-separation problem even **inside** the M1 residual. The remaining obstruction is more rigid: Route162 allows two-tiny-prime residuals for which every possible grouping of the middle prime and two tiny primes lies either in the direct-FS middle gap, exactly beyond a strict FS boundary, or outside the source-length/saving window.

So the next useful theorem should not be “a better selector”. It must exploit all three arithmetic factors at once — for example a genuine unequal three-factor reciprocal estimate or a sub-diagonal signed joint middle-prime × tiny-factor × tiny-factor energy estimate with the Route125 fixed-target modulus/frequency ledger.

**Goldbach remains OPEN.**
