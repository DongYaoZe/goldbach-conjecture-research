# G183 RESULT — hostile exponent-LP audit of double-Möbius factorization beyond Bettin–Chandee

## Classification

**Verdict:** `partial_positive / complete-shell_negative`.

The proposed universal statement “every legal Möbius Type-I/II splitting still has exponent at least 1 outside the current Bettin–Chandee polygon” is **false**. There is a rigorous theorem-facing loophole if one works **before Poisson** and uses Maynard's Zhang-type Type-II proposition on a factorable modulus. It gives an arithmetic subsector strictly beyond the Route088 Bettin–Chandee (BC) region.

For the orientation in which `a` is the modulus, write

\[
A=X^\alpha,\qquad C=X^\gamma,\qquad D=X^{1-\gamma},\qquad a=q_1q_2,
\]

where `X\asymp N_G` is the local product scale (`N_G` is the Goldbach integer),

\[
Q_1=X^\rho,\qquad Q_2=X^{\alpha-\rho}.
\]

On the primitive/reduced sector `(a,N_G)=1`, Maynard's Zhang-type proposition yields a complete fixed-share **progression discrepancy** bound `O_A(X/(\log X)^A)` whenever, after allowing a fixed positive theorem margin,

\[
\boxed{22\alpha-5\gamma<9,\qquad 12\alpha+5\gamma<9.}
\tag{MZ-a}
\]

The reciprocal orientation gives

\[
\boxed{22\gamma-5\alpha<9,\qquad 12\gamma+5\alpha<9.}
\tag{MZ-c}
\]

provided the corresponding modulus (`a` in (MZ-a), or `c` in (MZ-c)) actually has a divisor in the required dyadic `Q_1` range. The Maynard theorem itself sums the whole `q_1,q_2` family, so there is **no missing factor-family multiplicity** to restore.

On the symmetric line `\alpha=\gamma=t`, this gives

\[
\boxed{t<\frac9{17}=0.529411\ldots,}
\]

whereas direct Route088 BC has its first boundary at

\[
\boxed{t<\frac{17}{33}=0.515151\ldots.}
\]

Thus the factorable primitive arithmetic subsector has a genuine symmetric post-BC corridor

\[
\boxed{\frac{17}{33}<t<\frac9{17}},
\]

of width

\[
\frac9{17}-\frac{17}{33}=\frac8{561}=0.0142602\ldots.
\]

This does **not** extend the complete Route089/094 shell: prime or inconveniently factorized moduli, nonreduced residue layers, and boxes in which neither long Möbius divisor has the required factorization remain. Route093 therefore forbids deleting the whole shell or its whole zero mode on the strength of this result.

This is not a proof of Goldbach.

---

## 1. Baseline object and BC polygon

On a smooth fixed-additive-share `d>1` box, Route088 gives after `g=(a,c)` extraction, for the primitive component `g=1`,

\[
E_{\rm off}
=\frac DA\sum_{h\asymp H}\nu_h
\sum_{a\asymp A}\mu(a)
\sum_{c\asymp C}\mu(c)
 e\!\left(\frac{N_Gh\bar c}{a}\right),
\qquad H\asymp\frac{AC}{N_G}.
\tag{1}
\]

The certified BC exponent region, writing

\[
m=\max(\alpha,\gamma),\qquad n=\min(\alpha,\gamma),
\]

is

\[
19m+14n<17,\qquad 8m+7n<8.
\tag{BC}
\]

On the diagonal its first boundary is `t=17/33`.

A hostile split must not compare only an inner theorem with (1): it must restore the Poisson prefactor `D/A`, the frequency count `H`, the number of every newly introduced factor, coefficient norms, gcd layers and smoothing. The positive route below avoids this trap by applying a distribution theorem **before Poisson**, so the theorem already controls the complete progression discrepancy whose Fourier expansion would contain all of those nonzero modes.

---

## 2. The legal Maynard pre-Poisson attachment

Before Poisson, for fixed `a`, the equation `ab+cd=N_G` is

\[
cd\equiv N_G\pmod a,
\qquad
b=\frac{N_G-cd}{a}.
\tag{2}
\]

Restrict first to

\[
(a,N_G)=1.
\tag{3}
\]

Then the residue in (2) is reduced, and any solution automatically has `(cd,a)=1`; hence this is also a primitive `g=(a,c)=1` sector.

For a fixed-share box define the centered product-progression discrepancy schematically by

\[
\Delta(a)=
\sum_{c\asymp C}\mu(c)
\sum_{d\asymp D}(\log d)W(c,d,a)
\left(
1_{cd\equiv N_G\, (a)}-
\frac{1_{(cd,a)=1}}{\phi(a)}
\right).
\tag{4}
\]

The factor `\log b` causes no hidden power loss. Since

\[
\log b=\log(N_G-cd)-\log a,
\]

and the fixed additive share keeps `N_G-cd` bounded away from `0`, the smooth product-dependent factor can be separated by standard Mellin/partial-summation decomposition at polylogarithmic cost. The `\log a` factor is an outer modulus weight of size `O(\log X)`. The `\log d` factor is divisor-bounded after normalization. Maynard explicitly records that `\mu(n)` satisfies his Siegel–Walfisz condition, and smooth/slow twists are preserved by partial summation.

Now restrict the modulus family to squarefree `a` possessing a selected factorization

\[
a=q_1q_2,\qquad q_1\asymp Q_1=X^\rho,\qquad
q_2\asymp Q_2=X^{\alpha-\rho}.
\tag{5}
\]

A canonical choice of one such pair per eligible `a` is enough. Since Maynard's estimate is an `L^1` sum of absolute discrepancies over **all** `q_1,q_2` in the dyadic boxes,

\[
\left|\sum_{a\,\mathrm{eligible}}\mu(a)\Delta(a)\right|
\le
\sum_{q_1\asymp Q_1}\sum_{q_2\asymp Q_2}|\Delta(q_1q_2)|,
\tag{6}
\]

and the right side is exactly theorem-facing. Multiple factorizations only cause harmless overcounting on the right. In particular, there is no later `Q_1`, `Q_2`, `X^{\rho/2}` or `X^\rho` restoration factor.

This is the key difference from the fixed-factor Wright/BC experiments audited in G168.

---

## 3. Exact Maynard Zhang exponent LP

Maynard's primary Zhang-type Type-II proposition has

\[
Q_1Q_2=X^{1/2+\delta},\qquad MN\asymp X,
\]

and, for the Siegel–Walfisz factor of length `M_1` (called `N` in Maynard's statement), requires

\[
Q_1^7Q_2^{12}<X^{4-10\varepsilon},
\tag{7}
\]

and

\[
X^{2\delta+\varepsilon}Q_1<M_1<\frac{X^{1-\varepsilon}}{Q_1}.
\tag{8}
\]

Take the modulus exponent

\[
\alpha=\frac12+\delta,
\]

and use the Möbius variable `c` as the Siegel–Walfisz factor, so `M_1=C=X^\gamma`. With `Q_1=X^\rho`, `Q_2=X^{\alpha-\rho}`, the strict exponent conditions (temporarily suppressing the arbitrarily small fixed `\varepsilon`) are

\[
12\alpha-5\rho<4,
\tag{9}
\]

\[
\rho+2\alpha-1<\gamma<1-\rho.
\tag{10}
\]

Equivalently,

\[
\rho>\frac{12\alpha-4}{5},
\qquad
\rho<\min(\gamma-2\alpha+1,1-\gamma).
\tag{11}
\]

Eliminating `\rho` gives exactly

\[
22\alpha-5\gamma<9,
\qquad
12\alpha+5\gamma<9.
\tag{12}
\]

Because these are strict inequalities, any compact subbox has a positive margin and one can choose `\varepsilon>0` small enough to satisfy the primary theorem with its `10\varepsilon` and `\varepsilon` losses.

Interchanging the two long Möbius coordinates gives (MZ-c).

### Symmetric endpoint

At `\alpha=\gamma=t`, both inequalities in (12) collapse to

\[
17t<9.
\]

Thus Maynard reaches every fixed

\[
t<9/17.
\]

With the theorem's explicit `\varepsilon`, the diagonal condition becomes

\[
t<\frac9{17}-\frac{15}{17}\varepsilon,
\]

so every compact interval below `9/17` is genuinely covered.

---

## 4. Exact rational witness outside BC

Take

\[
\alpha=\gamma=t=\frac{21}{40}=0.525,
\qquad
\rho=\frac{37}{80}=0.4625.
\]

Then

\[
\delta=t-\frac12=\frac1{40},
\qquad
\alpha-\rho=\frac1{16}.
\]

The Maynard determinant/factorability inequality is

\[
7\rho+12(\alpha-\rho)
=\frac{319}{80}
=4-\frac1{80}.
\]

The lower and upper Siegel–Walfisz length bounds are

\[
\rho+2\delta=\frac{41}{80}
<\gamma=\frac{42}{80}
<\frac{43}{80}=1-\rho.
\]

Thus every structural inequality has margin `1/80`; the determinant condition remains valid, for example, for any theorem parameter

\[
0<\varepsilon<\frac1{800}.
\]

At the same point direct BC has

\[
E_{BC,1}=\frac3{20}+\frac{33t}{20}=\frac{813}{800}=1+\frac{13}{800}>1,
\]

while

\[
E_{BC,2}=\frac{15t}{8}=\frac{63}{64}<1.
\]

So this is a clean rational point **strictly outside the certified BC polygon** with a strict Maynard theorem margin.

Maynard gives arbitrary logarithmic saving in the discrepancy. Choosing the theorem's log-power parameter large enough absorbs the two logarithmic weights, smooth separation, and dyadic bookkeeping, leaving `o(X/\log X)` on this factorable primitive subsector.

---

## 5. Why `D/A`, `H`, and the factor counts are genuinely restored

There is no hidden comparison of an inner sum with the final Goldbach scale here.

- The Route088 Poisson factor `D/A` and frequency range `H\asymp AC/N_G` arise only after Fourier-expanding (4).
- Maynard estimates (4) **before** that expansion, i.e. the complete centered arithmetic-progression discrepancy.
- Therefore all nonzero Fourier frequencies, their Poisson normalization, and their aggregate multiplicity are already included in the single bound `O_A(X/(\log X)^A)`.
- The `q_1,q_2` factor families are also already inside Maynard's `L^1` theorem sum.
- The outer Möbius sign `\mu(a)` is simply dominated by `1`; there is no uncounted `#a` factor after (6).

So the positive corridor does not commit the normalization error that killed the fixed-factor Wright slices in G168 or the pointwise reciprocal estimates in G178.

The price is arithmetic, not an exponent bookkeeping loss: Maynard only controls the selected **factorable reduced-modulus subsector**.

---

## 6. Why this does not give a complete-shell post-BC extension

Three obstructions remain.

### 6.1 Factorability is not automatic

At the symmetric witness `t=21/40`, the clean choice has

\[
q_1\asymp X^{37/80},\qquad q_2\asymp X^{1/16}.
\]

A prime modulus `a` has no such factorization. Neither do many squarefree composite moduli with the wrong factor anatomy. Reversing the orientation helps when `c` is favorably factorable, but the full high-high shell contains boxes where **both** long Möbius divisors lie in inconvenient anatomies.

### 6.2 Reduced residue is a genuine hypothesis

The clean attachment uses `(a,N_G)=1`. Maynard's proposition is stated for reduced residue classes. Nonreduced layers can sometimes be reorganized after gcd extraction, but doing so changes the modulus and factorization geometry; G183 does not silently promote the clean primitive argument to those layers.

### 6.3 Route093 forbids partial-shell zero-mode deletion

Maynard controls the centered discrepancy, not the full local progression sum. The principal term in (4) is retained. Since only an arithmetic subsector is controlled, Route093 does not allow one to delete the whole smooth shell or replace its whole zero mode by this partial result.

Hence the complete-shell high-high problem survives.

---

## 7. Hostile audit of other Möbius splitting patterns

### 7.1 No split: BC remains the best direct complete-shell theorem in this geometry

BC accepts arbitrary `L^2` coefficient sequences. The Möbius coefficients already satisfy the theorem with square-root-size norms. Merely relabeling a Möbius coefficient as a convolution does not improve those norms.

### 7.2 Exact convolution identities do not let one keep only favorable Type-II pieces

The identity

\[
\mu=\mu*1*\mu
\]

is exact, but a dyadic decomposition contains extreme as well as balanced factor configurations. Regrouping all pieces recovers the original Möbius sequence. Selecting only favorable factor lengths is not an identity; compensating pieces must also be bounded. If a partition-of-unity weight is introduced to select a divisor, that weight generally depends on the product and destroys the clean separated-coefficient structure unless one freezes a factor, which leads to the next loss.

### 7.3 Fixed-factor split of `a`: thin improvements lose their gain on restoration

For `a=Rn`, G168 already derived the exact Wright fixed-factor exponents. A fixed `R=X^\rho` can improve a thin slice, but `R` itself ranges over `X^\rho` integers in a genuine anatomy box. Wright's theorem does not average that family. Even an optimistically favorable square-root restoration adds `\rho/2`, turning the binding term into

\[
\frac{37t+1}{20},
\]

which is `>1` throughout the first post-BC collar. This is exactly the factor-family loss that Maynard's `q_1,q_2`-average avoids.

### 7.4 Split of `c`

Writing `c=uv` gives

\[
e\!\left(\frac{N_Gh\overline{uv}}a\right)
=e_a(N_Gh\bar u\bar v).
\]

The two new factor variables are multiplicatively coupled inside the reciprocal phase. Existing BC/DFI theorems see the product as one coefficient variable; fixing one factor can change the apparent length but puts its entire dyadic family outside the theorem. Summing that family by triangle or Cauchy restores the missing power. No primary theorem checked here averages this extra varying factor while also averaging the Route088 modulus family.

### 7.5 Split both `a=rs` and `c=uv`

On squarefree support the Möbius values factor only after imposing the corresponding coprimality conditions. The phase becomes

\[
e\!\left(\frac{N_Gh\overline{uv}}{rs}\right).
\]

CRT/reciprocity can move pieces between numerator and denominator, but it does not produce four independent BC slots: the factors remain coupled through reciprocal residues and gcd constraints. Fixing any subset of polynomial-size factors again creates an external family. No checked BC/DFI/trace theorem has the simultaneous two-varying-factor mean value needed to avoid those restoration losses.

### 7.6 Subpower factors

If the introduced factor is only `X^{o(1)}`, divisor counts and smoothing may be absorbed into the Route082 subpower budget, but then it cannot shift a fixed exponent boundary such as `17/33`. Polynomial factor sizes are required for a genuine new exponent box, and those are precisely where family restoration matters.

---

## 8. Maynard propositions other than the Zhang-type estimate

Maynard's primary Main Type-II proposition has a factor `R` satisfying, at exponent level,

\[
X^{6\delta}\lesssim R\lesssim X^{1/10-3\delta}.
\]

A necessary condition for a nonempty range is

\[
6\delta<\frac1{10}-3\delta,
\qquad
\delta<\frac1{90}.
\]

Thus its modulus exponent is at most

\[
\frac12+\frac1{90}=\frac{23}{45}=0.51111\ldots,
\]

which is already below the symmetric BC boundary `17/33`.

The near-`X^{2/5}` second Type-II proposition has the same necessary `\delta<1/90` obstruction from its lower/upper small-factor inequalities (even before the additional `Q_2` restrictions are imposed). Hence these two propositions do **not** explain the post-BC extension.

The Zhang-type balanced proposition is the unique Maynard interface among the checked ones that reaches the new corridor.

---

## 9. DFI and trace-function inputs

### DFI

The primary Duke–Friedlander–Iwaniec Kloosterman-fraction theorem is weaker than BC in the balanced Route088 geometry. Its proof explicitly begins by Cauchy-squaring one arbitrary coefficient family. Decomposing Möbius before feeding the result to the same `L^2` interface therefore supplies no free parity gain. The previously normalized DFI symmetric endpoint `48/95` lies inside BC.

### Direct Möbius trace-function theorems

G178's fully restored normalization remains decisive for direct reciprocal Möbius sums. The prime-modulus Fouvry–Michel and Fouvry–Kowalski–Michel regions are contained in BC after the missing outer modulus factor is restored; general-composite results are only logarithmic in the relevant high-high range; Korolev's power-saving result is prime-only and does not cover a complete squarefree shell.

### Current 2025 Fouvry–Kowalski–Michel–Sawin bilinear trace theorem

The current primary arXiv v2 was also checked. Its displayed Type-I/II Theorem 1.3 is stated for `gallant and light` sheaves; by definition the gallant class has rank at least `2`. The Route088 rank-one rational additive trace `x\mapsto e_q(K/x)` is therefore **not** a direct instance of that theorem. Section 9.10 says rank-one kernels require a separate case-by-case analysis of when the resulting sheaves become geometrically trivial. It is not legitimate to quote Theorem 1.3 as a black-box improvement for the split reciprocal phase.

Even a stronger fixed-prime theorem would still leave the varying squarefree-composite modulus family required for a complete Route088 shell.

---

## 10. Covered/no-covered phase picture after G183

Let `R_MZ` be the union of the two oriented regions

\[
R_{MZ}^{(a)}:\quad
22\alpha-5\gamma<9,\quad 12\alpha+5\gamma<9,
\]

and

\[
R_{MZ}^{(c)}:\quad
22\gamma-5\alpha<9,\quad 12\gamma+5\alpha<9.
\]

Then:

1. **Complete smooth shell:** the certified theorem-facing fixed-power region remains the Route094 BC polygon. G183 does not enlarge it.
2. **Factorable primitive arithmetic subsector:** `R_MZ` is a genuine new theorem range for the centered progression discrepancy, provided the chosen modulus has the required dyadic factorization and is coprime to `N_G`.
3. **Symmetric factorable primitive subsector:** the range extends from BC's `t<17/33` to Maynard's `t<9/17`.
4. **Residual:** moduli without the required factorization, nonreduced layers, and the retained principal/zero modes remain. Direct trace-function and fixed-factor BC/Wright inputs checked here do not fill that residual.

The exact LP/grid audit found many relative-open exponent points in `R_MZ\setminus BC`; the rational point `(\alpha,\gamma)=(21/40,21/40)` with `\rho=37/80` is a clean certified witness.

---

## 11. What the next theorem/route should target

The new Maynard corridor changes the research target. A useful successor should not re-prove factorable-modulus Type II. It should attack the **complementary modulus anatomy**.

A genuinely shell-extending input would need one of:

1. a Maynard/Zhang-strength product-progression discrepancy theorem for the relevant high-high convolution with no polynomial factorability hypothesis on the modulus;
2. a decomposition theorem showing that the moduli missing the Maynard factor corridor are themselves negligible or reducible to a separately controlled prime/near-prime family at the `N_G/\log N_G` scale;
3. a varying-modulus rank-one reciprocal/trace theorem strong enough for the prime and inconvenient-composite residual, with the outer modulus family included in the theorem rather than restored afterward; or
4. a global recombination that uses the Möbius sign of the residual modulus family together with the retained zero/principal term before any absolute-value barrier.

The strongest concrete output of G183 is therefore **not** a complete-shell proof, but it is also not a no-go: Maynard's balanced Zhang-type Type II estimate supplies a previously uncatalogued post-BC factorable arithmetic corridor, with exact symmetric endpoint `9/17`.
