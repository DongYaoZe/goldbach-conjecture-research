# G338 RESULT — hostile duplicate of the post-Route135 prime lift

**Status: NEGATIVE CERTIFICATE WITH TWO EXACT STRUCTURAL LEMMAS.**  The identity
\[
\mu*\Lambda=-\mu\log
\]
is exact and admits a useful prime-only reformulation, but in the current post-Route135 geometry it does **not** yield a new complete Route125 box or a new full off-zero box beyond the certified Bettin--Chandee wall \(\beta=10/19\) at \(A\asymp N^{1/2}\).  Its main effect is to re-parenthesize the same triple Dirichlet convolution and to expose a prime-factor anatomy.  Ordinary prime-AP treatment of the exposed prime fails on the generic layer because the reduced modulus is longer than the entire prime interval; the gcd layers where it becomes long are already power-negligible.  A Maynard factorable-modulus attachment recovers a centered-discrepancy corridor across the wall, but it is the same partial arithmetic-anatomy mechanism already present in Routes097/138 and does not exploit the primality of \(\Lambda\) to improve the exponent polygon.  The principal term, nonfactorable modulus complement, and small-prime/nonprimitive layers remain.  **Goldbach remains OPEN.**

Throughout \(N\) is one fixed sufficiently large even integer.  All statements below are pointwise in that fixed target unless an explicitly cited theorem supplies an average over another variable.

## 1. Baseline that is not reopened

Route135 hostile-certifies the complete Route125 lifted smooth box
\[
\mathcal S_{A,B,M,F}(N)
=-\sum_{ab+mf=N}\mu(a)(\mu*\mu)(m)
\frac{\log b\,\log f}{\log(mf)}W
\]
inside the strict Bettin--Chandee polygon
\[
E_1=\frac7{10}(\alpha+\beta)+\frac14\max(\alpha,\beta)+\frac3{20}<1,
\qquad
E_2=\frac78(\alpha+\beta)+\frac18\max(\alpha,\beta)<1,
\]
where \(A=N^\alpha,M=N^\beta\).  Route128 closes the zero mode there with arbitrary logarithmic saving.  In particular, when \(\alpha=1/2\), every fixed-margin lifted box with
\[
\beta<\frac{10}{19}
\]
is completely deleted.  This audit therefore treats the zero mode as closed and asks only whether the prime lift changes the first live off-zero geometry.

## 2. Exact prime lift and an exact prime-only lemma

Let \(\ell(n)=\log n\) and \(\kappa=\mu*\mu\).  The standard identity \(\Lambda=\mu*\ell\) gives, purely algebraically,
\[
\boxed{
\mu*\Lambda=\mu*(\mu*\ell)=(\mu*\mu)*\ell=\kappa*\ell=-\mu\log.
}
\tag{2.1}
\]
Consequently, for every integer \(y>1\),
\[
\boxed{
\mu(y)=-\frac1{\log y}\sum_{rt=y}\mu(r)\Lambda(t).
}
\tag{2.2}
\]
This already shows that the prime lift and Route125 log lift are the **same triple Dirichlet convolution with different parentheses**.

There is also an exact form involving genuine primes only.

### Lemma 2.1 — exact prime-only Möbius lift
For every integer \(y>1\),
\[
\boxed{
\mu(y)=-\frac1{\log y}
\sum_{\substack{rp=y\\ p\ {
m prime}\\(r,p)=1}}
\mu(r)\log p.
}
\tag{2.3}
\]

**Proof.**  If \(y\) is squarefree, then for every \(p\mid y\),
\(\mu(y/p)=-\mu(y)\), and
\(\sum_{p\mid y}\log p=\log y\), giving (2.3).  If \(y\) is not squarefree, then a prime \(p\) with \(p^2\mid y\) is excluded by \((y/p,p)=1\); for any other prime divisor \(p\), the quotient \(y/p\) is still nonsquarefree and hence has Möbius value zero.  Thus both sides vanish. \(\square\)

This lemma legally removes prime powers.  One must either keep \(\Lambda\) exactly in (2.2), or use (2.3) with its coprimality condition; silently replacing \(\Lambda\) by a prime indicator is not exact.

### Corollary 2.2 — the prime bins form a positive anatomy partition
If \(y\) is squarefree, then the contribution of a prime divisor \(p\mid y\) to (2.3) is
\[
-\mu(y/p)\frac{\log p}{\log y}
=\mu(y)\frac{\log p}{\log y}.
\]
Hence every prime-factor contribution has the **same sign as the original coefficient \(\mu(y)\)**.  For any partition of the primes into bins \(I\),
\[
\mu(y)=\sum_I \mu(y)\theta_I(y),
\qquad
\theta_I(y):=rac{\sum_{p\mid y,\ p\in I}\log p}{\log y}\ge0,
\qquad
\sum_I\theta_I(y)=1.
\tag{2.4}
\]
Thus localization by the lifted prime factor does not manufacture cancellation: it is a positive partition of the original Möbius sign.

## 3. Factor-length mismatch: the prime cofactor is not Route125 \(M\)

Insert \(\Lambda(t)=\sum_{df=t}\mu(d)\log f\) into (2.2).  On a localized prime-lift cell
\[
r\asymp R,\qquad t\asymp T,\qquad RT\asymp N,
\]
and then a localized factorization
\[
d\asymp D,\qquad f\asymp F,\qquad DF\asymp T,
\]
the Route125 variable is
\[
\boxed{m=rd,\qquad M\asymp RD.}
\tag{3.1}
\]
If \(R=N^\rho,D=N^\delta\), then the Route125 exponent is
\[
\boxed{\beta=\rho+\delta,}
\tag{3.2}
\]
not \(\rho\).  Moreover one localized \((R,D)\)-cell has coefficient \(\mu(r)\mu(d)\); the complete \(\kappa(m)=(\mu*\mu)(m)\) appears only after all factorizations \(m=rd\) are recombined.

Therefore a statement that simply identifies the prime-cofactor length \(R\) with the Route125 \(M\)-length is false.  A prime-lift box can cut across many Route125 \(\beta\)-cells.  If such a whole prime-lift box were ever controlled beyond the BC wall, that would be a genuinely nonlocal cross-factorization theorem, not an automatic consequence of the coordinate change (2.2).

## 4. Exact gcd reduction and the prime progression

Apply the prime-only lift to a central smooth cell.  Its model form is
\[
\mathcal P
=-\sum_{ab+rp=N\atop p\ {
m prime},\ (r,p)=1}
\mu(a)\mu(r)
\frac{\log b\,\log p}{\log(rp)}W.
\tag{4.1}
\]
Only squarefree \(a,r\) contribute.  Put
\[
g=(a,r),\qquad a=ga_0,\qquad r=gr_0.
\]
A solution requires \(g\mid N\); writing \(N=gN_0\), squarefreeness gives \(g,a_0,r_0\) pairwise coprime and
\[
\mu(a)\mu(r)=\mu(a_0)\mu(r_0).
\tag{4.2}
\]
The equation becomes
\[
\boxed{a_0b+r_0p=N_0.}
\tag{4.3}
\]
For fixed \((a_0,r_0)\), the prime therefore lies in the single residue class
\[
\boxed{
p\equiv N_0\overline{r_0}\pmod{a_0},
\qquad q=a_0=\frac a{(a,r)}.
}
\tag{4.4}
\]
The residue is primitive exactly when \((N_0,a_0)=1\).

If \(h=(N_0,a_0)>1\), any prime satisfying (4.4) must divide \(h\), hence must divide the fixed integer \(N_0\).  Thus the nonprimitive layer is not a generic prime progression.  For long primes it is a sparse fixed-target exceptional set, but for small primes it can carry a full affine Möbius family; this point is essential below.

## 5. A geometric no-go for direct prime-AP treatment at the \(10/19\) wall

The following counting lemma does not invoke any distribution theorem for primes.

### Lemma 5.1 — all layers where the prime interval is at least one modulus are power-small
Assume a central cell
\[
A\asymp N^{1/2+o(1)},\qquad
R=N^{\rho+o(1)},\qquad
P=N^{1-\rho+o(1)},
\qquad RP\asymp N,
\]
with \(\rho>1/2\), where \(p\asymp P\).  If the reduced modulus in (4.4) satisfies
\(q=a_0\ll P\), then necessarily
\[
g\gg G:=A/P=N^{\rho-1/2+o(1)}.
\]
The total number of integer solutions in **all** such gcd layers, even after discarding primality and all signs, is
\[
\boxed{\ll N^{3/2-\rho+o(1)}.}
\tag{5.1}
\]

**Proof.**  For fixed \(g\), there are \(\asymp A/g\) choices for \(a_0\), \(\asymp R/g\) for \(r_0\), and (4.3) leaves at most \(O(P/a_0+1)\) possible integers \(p\).  Hence the fixed-\(g\) count is
\[
\ll \frac{RP}{g}+\frac{AR}{g^2}.
\]
Only divisors \(g\mid N\) occur.  Since \(\tau(N)=N^{o(1)}\), summing over \(g\ge G\) gives
\[
N^{o(1)}\left(\frac N G+\frac{AR}{G^2}\right)
=N^{3/2-\rho+o(1)}.
\]
\(\square\)

At the Route125 wall \(\rho=10/19\),
\[
P=N^{9/19+o(1)},\qquad
G=N^{1/38+o(1)},
\]
and Lemma 5.1 gives
\[
\boxed{\text{all }q\lesssim P\text{ layers}\ll N^{37/38+o(1)}.}
\tag{5.2}
\]
Logarithmic weights do not change the power saving.

Therefore the **dominant** prime-lift layer has
\[
q>P.
\tag{5.3}
\]
After fixing \((a,r)\), the whole prime interval is shorter than the modulus, so there is no long arithmetic progression in \(p\) to which an ordinary prime-AP asymptotic can be attached.  Classical level-\(1/2\) prime distribution is even farther from this generic layer.  Any successful theorem here must average a coupled \((q,r)\) incidence/bilinear family; it cannot be merely “apply Bombieri--Vinogradov to the exposed prime”.

This is a genuine negative certificate at the current wall: the prime coordinate becomes theorem-facing only on gcd layers that are already power-negligible.

## 6. Small primes and nonprimitive residues do not disappear

The exact prime-only anatomy includes, for example, the \(p=2\) cell
\[
-\log2\!\!\sum_{ab+2r=N\atop(r,2)=1}
\mu(a)\mu(r)\frac{\log b}{\log(2r)}W.
\tag{6.1}
\]
Because \(N\) is fixed and even, this is a full fixed-target affine two-Möbius family.  It is not a tiny additive-share endpoint: only one **multiplicative factor** is small, while the two additive shares may remain macroscopic.  Route117 endpoint deletion therefore does not remove it.

It also exhibits the nonprimitive-residue hazard concretely.  When the reduced modulus \(a_0\) is even and \(r_0\) is odd, the residue in (4.4) is nonprimitive and the exceptional prime is exactly \(p=2\).  Thus “nonprimitive residues contribute only primes dividing \(N\), hence are negligible” is not a valid complete argument: each fixed small exceptional prime may support a long signed outer family and needs its own theorem or exact recombination.

For a dyadic prime interval \(p\asymp P\ge N^\eta\) with fixed \(\eta>0\), the exceptional condition \(p\mid N/g\) is harmless by direct divisor counting, giving only \(N^{1-\eta+o(1)}\)-scale possibilities.  The live danger is the small-prime end, not the long-prime end.

## 7. Prime-AP main terms cannot be thrown away

On a primitive reduced layer, any prime-AP theorem controls a **centered discrepancy**, not the complete sum.  Schematically, fixing the outer variables replaces
\[
1_{p\equiv c\ (q)}
\]
by
\[
\left(1_{p\equiv c\ (q)}-\frac{1_{(p,q)=1}}{\phi(q)}\right)
+\frac{1_{(p,q)=1}}{\phi(q)}.
\tag{7.1}
\]
The second term is a genuine principal contribution and still carries the fixed-\(N\) outer Möbius coefficients and coupled smooth weights.  It is not zero termwise.  Consequently a proof that bounds only the AP error and discards the principal term does not control (4.1).

This does **not** reopen Route125's zero mode.  Rather, exact recombination of all factorization/anatomy pieces returns the principal material to the Route125 coordinate, where Route128/135 already certify the complete zero mode in the strict BC polygon.  Outside that complete setting, a sectorwise prime-AP main term must remain in the ledger until such a recombination is proved.

## 8. Source-checked Maynard attachment: real but not a new prime-lift box

There is one legitimate way to obtain a post-BC **partial centered discrepancy** before fixing the prime.  James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes* (arXiv:2006.08250), Section 5, Proposition 5.3 (source label `prpstn:Zhang`, “Type II estimate near \(x^{1/2}\)”), proves an \(L^1\) estimate over factorable moduli \(q_1\sim Q_1,q_2\sim Q_2\).  In the primary source the hypotheses include
\[
Q_1Q_2=x^{1/2+\delta},\qquad NM\asymp x,
\]
\[
Q_1^7Q_2^{12}<x^{4-10\varepsilon},
\qquad
x^{2\delta+\varepsilon}Q_1<N<\frac{x^{1-\varepsilon}}{Q_1},
\tag{8.1}
\]
with divisor-bounded coefficients and one factor satisfying a Siegel--Walfisz condition.  The conclusion is the full \(q_1,q_2\) average of the **centered product-progression discrepancy**, uniformly over the displayed primitive residue classes.

Apply it at the product level \(rt\equiv N\pmod a\), on a reduced factorable squarefree \(a\)-subsector.  Taking the Möbius cofactor \(r\) as the Siegel--Walfisz factor (the same source-facing role already audited in Route097) and \(\Lambda(t)/\log N\) as the other divisor-bounded coefficient, the theorem is **coefficient-blind** to the latter factor's primality.  Eliminating the selected factor exponent from (8.1) yields the same open limiting inequalities
\[
22\alpha-5\rho<9,
\qquad
12\alpha+5\rho<9.
\tag{8.2}
\]
Thus at \(\alpha=1/2\) one obtains
\[
\boxed{\frac25<\rho<\frac35}
\tag{8.3}
\]
for the reduced factorable **centered discrepancy**.  In particular this crosses \(10/19\).

However, this is not a new complete or full off-zero Route125 box:

1. (8.2) is the same factorable-modulus exponent polygon already represented by Route097 and the frozen Route138 candidate; the use of \(\Lambda\) does not improve it because Maynard's non-SW coefficient is arbitrary divisor-bounded data.
2. The theorem covers only moduli possessing the required factorization.  Route097 records that the complementary prime/giant-prime/inconvenient squarefree modulus anatomy is not sparse.
3. The theorem estimates only the centered discrepancy.  The principal term in Section 7 remains.
4. Nonreduced and small-prime exceptional layers require restoration before a complete fixed-\(N\) statement.

Hence (8.3) is a **redundant partial arithmetic-anatomy theorem**, not a prime-lift extension of the certified whole-box boundary.

## 9. Exact recombination certificate

Expanding the prime lift all the way back gives
\[
\sum_{rt=y}\mu(r)\Lambda(t)
=\sum_{rdf=y}\mu(r)\mu(d)\log f
=\sum_{mf=y}(\mu*\mu)(m)\log f.
\tag{9.1}
\]
Therefore after every prime/cofactor/factorization cell, gcd layer, principal term, and exceptional residue is restored, the prime lift recombines **exactly** to the Route125 coefficient.  No standalone prime main term survives algebraically as a new object.  This is analogous in spirit to Route113's warning that selected giant-prime completion cannot be promoted to a free \(\Lambda\)-object while its correction anatomies are omitted.

Equation (9.1), together with Lemmas 2.1 and 5.1, is the main hostile certificate: the coordinate change is legal and potentially useful for exposing specialized arithmetic subfamilies, but no present theorem facing that coordinate controls the whole exterior that Route135 leaves open.

## 10. Verdict

- \(\mu*\Lambda=-\mu\log\): **EXACT**.
- Prime-only formula (2.3): **PROVED LEMMA**; finite checker passed through \(y=5000\).
- Prime-power replacement by genuine primes without the coprimality correction: **INVALID**; (2.3) is the legal replacement.
- Prime-factor localization creates a new Möbius sign cancellation: **NO**; Corollary 2.2 shows it is a positive anatomy partition.
- Identifying the prime-cofactor length \(R\) with Route125 \(M\): **REFUTED**; the exact relation after expanding \(\Lambda\) is \(M=RD\).
- Ordinary prime-AP treatment of the dominant \(A\asymp N^{1/2}\), \(\rho\ge10/19\) layer: **NO**; at the wall all layers with even \(q\lesssim P\) cost only \(N^{37/38+o(1)}\), so the dominant layer has modulus longer than the prime interval.
- Nonprimitive residues automatically negligible: **NO**; long-prime exceptions are sparse, but fixed small primes such as \(p=2\) support full fixed-target affine two-Möbius families.
- Maynard factorable reduced centered discrepancy across \(10/19\): **VALID PARTIAL ATTACHMENT**, but exponent-redundant with Routes097/138 and not a complete/off-zero box.
- New complete Route125 power box beyond \(\beta=10/19\): **NONE CERTIFIED**.
- New full off-zero Route125 power box beyond \(\beta=10/19\): **NONE CERTIFIED**.
- Strategic classification: the prime lift is presently a **coordinate/anatomy reorganization**.  Progress would require a genuinely new fixed-target theorem for the coupled product/progression aggregate that simultaneously handles the principal term or its legal recombination, the nonfactorable modulus complement, and the small-prime/nonprimitive layers.
- **Goldbach conjecture: OPEN.**
