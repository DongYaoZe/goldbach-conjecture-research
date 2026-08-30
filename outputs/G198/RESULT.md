# G198 RESULT — exact nonreduced-layer reduction in the Maynard factorable corridor

## Classification

**Verdict:** `positive_exact_reduction / no_new_nonreduced_obstruction`, with one important qualification.

For every **fixed-margin** Route097 factorable box, the layers with `(a,N)>1` do **not** create a new post-Bettin–Chandee obstruction. After exact gcd extraction they reduce to the same product-progression discrepancy at target `N/g`, with reduced modulus `a/g` and reduced residue `N/g`. Maynard's Zhang-type proposition continues to apply to every reduced layer except one precisely identified configuration. When that one configuration makes Maynard's upper length condition fail, the offending gcd portion is necessarily a fixed power of `N`; the whole layer then has only `N/g=N^{1-\kappa}`-scale support and is power-negligible. Large-gcd layers also enter the ordinary square-root/Bombieri–Vinogradov regime.

Thus no divisor of the fixed target produces a genuine new analytic obstruction inside the certified factorable corridor.

However, the stronger black-box statement

> “every nonreduced layer is itself covered either by Maynard or by Route011/BV”

is **literally false**. There is an intermediate power-sized gcd range where the reduced modulus is still above the BV square-root threshold and Maynard's upper Siegel–Walfisz length inequality can fail. Those layers are nevertheless trivially fixed-power small, so this failure is harmless.

This result controls the **centered discrepancy/off-zero part only**. The exact reduced principal term has denominator `phi(a/g)`, not `phi(a)`, and must be retained and later recombined. Route093 still forbids arithmetic-subsector zero-mode deletion. No Goldbach closure is claimed.

---

## 1. Exact gcd extraction

Work in one fixed-share smooth `d>1` Route086/097 box

\[
a\asymp A,\quad b\asymp B,\quad c\asymp C,\quad d\asymp D,
\qquad AB\asymp N,\quad CD\asymp N,
\]

with Möbius support on `a,c`. Hence `a,c` are squarefree whenever their coefficients are nonzero.

Fix a nonreduced modulus and put

\[
g=(a,N)>1.
\]

Since `a` is squarefree, `g` is squarefree. From

\[
ab+cd=N
\]

we have `g|cd`. Put

\[
r=(c,g),\qquad s=g/r.
\]

Because `c` and `g` are squarefree, `r,s` are coprime, `r|c`, and every prime of `s` is absent from `c`; therefore `s|d`. Write

\[
a=gq,\qquad N=gN_0,\qquad c=rn,\qquad d=sm.
\]

Then the original equation divides **exactly** by `g`:

\[
\boxed{qb+nm=N_0.}
\tag{1.1}
\]

Consequently

\[
\boxed{nm\equiv N_0\pmod q,\qquad q=a/g.}
\tag{1.2}
\]

Moreover

\[
(q,N_0)=1,
\tag{1.3}
\]

because `g=(a,N)` contains every common prime of `a` and `N`. Thus the reduced residue is genuinely reduced, exactly as required by Maynard.

The scales are

\[
\boxed{
q\asymp A/g,\quad b\asymp B,\quad n\asymp C/r,\quad m\asymp D/s=Dr/g,
}
\tag{1.4}
\]

and hence

\[
(qB)\asymp AB/g,\qquad (nm)\asymp CD/g.
\tag{1.5}
\]

So the additive shares are unchanged after replacing the target by

\[
\boxed{N_0=N/g.}
\tag{1.6}
\]

The Möbius weight is also exact. Since `g=rs` is squarefree,

\[
\mu(a)\mu(c)
=\mu(g)\mu(q)\mu(r)\mu(n)
=\boxed{\mu(s)\mu(q)\mu(n)},
\tag{1.7}
\]

with

\[
(n,g)=1.
\tag{1.8}
\]

Finally

\[
\log d=\log(sm)=\log s+\log m,
\tag{1.9}
\]

so the dense `d` coefficient remains divisor-bounded after one harmless logarithmic normalization.

### Single-prime version

For `p|a,N` there are exactly two cases.

1. If `p|c`, then with `a=pa_1`, `N=pN_1`, `c=pc_1`,
   \[
   a_1b+c_1d=N_1.
   \]
   The `a` and `c` scales both divide by `p`.

2. If `p\nmid c`, then `p|d`; with `d=pd_1`,
   \[
   a_1b+cd_1=N_1.
   \]
   The `a` and `d` scales divide by `p`.

Iterating these prime steps is exactly the `g,r,s` decomposition above. A prime may divide both `c` and `d`; it is assigned to `r`, and the residual factor remains inside `m`.

**Claim status:** `proved_lemma` by exact divisibility and squarefree support.

---

## 2. The correct centered packet and principal term

After fixing `g`, the allocation `r|g`, and the inherited factorization data, the theorem-facing reduced discrepancy is schematically

\[
\begin{aligned}
\Delta_{g,r}(q)
={}&\sum_{n\asymp C/r}\mu(n)1_{(n,g)=1}
\sum_{m\asymp Dr/g}(\log(sm))W_{g,r}(q,n,m)\\
&\times\left(
1_{nm\equiv N_0\, (q)}
-\frac{1_{(nm,q)=1}}{\phi(q)}
\right).
\end{aligned}
\tag{2.1}
\]

The outer `log b` is separated exactly as in G183/Route097 at polylogarithmic cost. The constant sign `mu(s)` and the outer `mu(q)` are harmless because Maynard is an `L^1` discrepancy theorem.

The important bookkeeping point is that the principal term is

\[
\boxed{\frac{1_{(nm,q)=1}}{\phi(q)},\qquad q=a/g,}
\tag{2.2}
\]

not `1/phi(a)`. The original nonreduced congruence forces the divisibility `g|cd`; after this divisibility is extracted, equidistribution occurs modulo the reduced modulus.

Therefore G198 does **not** delete the corresponding arithmetic-sector main term. It is retained for later exact recombination under Route093.

---

## 3. Inherited Maynard factorization

Assume the original Route097 factorable modulus has a selected squarefree factorization

\[
a=q_1q_2,
\qquad q_1\asymp Q_1,\quad q_2\asymp Q_2,
\tag{3.1}
\]

with

\[
Q_1Q_2=N^{1/2+\delta}.
\tag{3.2}
\]

Maynard's primary Proposition `prpstn:Zhang` requires

\[
Q_1^7Q_2^{12}<N^{4-10\varepsilon},
\tag{3.3}
\]

and, using the Möbius `c` variable as the Siegel–Walfisz factor,

\[
N^{2\delta+\varepsilon}Q_1<C<\frac{N^{1-\varepsilon}}{Q_1}.
\tag{3.4}
\]

Partition the gcd according to the selected factorization:

\[
g_1=(g,q_1),\qquad g_2=(g,q_2),\qquad g=g_1g_2.
\tag{3.5}
\]

Then

\[
q=q_1'q_2',\qquad q_1'=q_1/g_1,\quad q_2'=q_2/g_2.
\tag{3.6}
\]

Set `X=N`, `X'=N/g`, and define `delta'` by

\[
Q_1'Q_2'=(X')^{1/2+\delta'}.
\]

There is an exact identity

\[
\boxed{(X')^{2\delta'}=X^{2\delta}/g.}
\tag{3.7}
\]

The reduced Siegel–Walfisz length is

\[
C'=C/r.
\tag{3.8}
\]

The three Maynard structural conditions transform as follows.

### 3.1 Determinant/factorability inequality always improves

Define the old normalized ratio

\[
R_{\rm det}=\frac{Q_1^7Q_2^{12}}{X^{4-10\varepsilon}}<1.
\]

Then

\[
\boxed{
\frac{(Q_1')^7(Q_2')^{12}}{(X')^{4-10\varepsilon}}
=
\frac{R_{\rm det}}
{g_1^{3+10\varepsilon}g_2^{8+10\varepsilon}}.
}
\tag{3.9}
\]

So gcd extraction can only strengthen this inequality.

### 3.2 Lower Siegel–Walfisz length always improves

Let

\[
R_{\rm low}=\frac{C}{X^{2\delta+\varepsilon}Q_1}>1.
\]

Then

\[
\boxed{
\frac{C'}{(X')^{2\delta'+\varepsilon}Q_1'}
=
R_{\rm low}\frac{g^{1+\varepsilon}g_1}{r}.
}
\tag{3.10}
\]

Since `r|g`, the multiplier is at least `1`. Thus the lower length condition also cannot be destroyed.

### 3.3 Only the upper length condition can deteriorate

Let

\[
R_{\rm up}=\frac{X^{1-\varepsilon}}{Q_1C}>1.
\]

The reduced upper slack is exactly

\[
\boxed{
R_{\rm up}'
=
\frac{(X')^{1-\varepsilon}}{Q_1'C'}
=
R_{\rm up}\frac{r g_1}{g^{1-\varepsilon}}
=
R_{\rm up}\frac{r g_1^{\varepsilon}}{g_2^{1-\varepsilon}}.
}
\tag{3.11}
\]

Therefore the **only** way Maynard can fail after gcd extraction is

\[
\boxed{
g_2^{1-\varepsilon}>R_{\rm up}\,r g_1^{\varepsilon}.}
\tag{3.12}
\]

This has a clear arithmetic interpretation: gcd mass must be removed from the **small Maynard factor `q_2`**, and enough of that mass must land in `d` rather than in `c`. If the same gcd primes divide `c`, they enter `r` and help the upper inequality.

**Claim status:** `proved_lemma` by exact algebra from Maynard's primary hypotheses.

---

## 4. Maynard still applies whenever (3.12) fails

If `R_up' >= 1`, all three primary inequalities hold at the reduced scale `X'=X/g`. The reduced residue is compatible with the exact suprema in `prpstn:Zhang`: for fixed `q_1'`, take

\[
b_0=N_0\pmod{q_1'},
\]

and for `q=q_1'q_2'` take

\[
a_0=N_0\pmod q.
\]

Because `(N_0,q)=1`, both are reduced and `a_0\equiv b_0 mod q_1'`.

The modified Möbius sequence

\[
\alpha_g(n)=\mu(n)1_{(n,g)=1}
\tag{4.1}
\]

remains Siegel–Walfisz with a controlled divisor loss. Indeed Maynard's definition already allows an auxiliary coprimality parameter `d`; applying the stated SW property of `mu` with `dg` instead of `d` gives the required estimate with an extra factor `tau(g)^{O(1)}`. Smooth localization/partial summation adds only logarithms.

Hence, for fixed `g,r,g_1` in a reduced-Maynard layer,

\[
\boxed{
\Delta_{g,r}
\ll_{A}
\frac{X/g}{(\log X)^A}\,	au(g)^{O(1)}(\log X)^{O(1)}.
}
\tag{4.2}
\]

Here `X/g` is the correct product scale because

\[
(C/r)(Dr/g)=CD/g\asymp X/g.
\]

No factor-family count is missing: Maynard sums the complete `q_1',q_2'` dyadic families in `L^1`. Restricting to the inherited canonical factorable subset only makes the theorem sum smaller.

---

## 5. Exact total divisor weight is harmless

For a fixed `g`, one may need to partition both

- `r=(c,g)`, and
- `g_1=(g,q_1)` (hence `g_2=g/g_1`).

This costs at most `tau(g)^2` sublayers. Together with the SW loss, all reduced-Maynard layers have total divisor weight of the shape

\[
\sum_{\substack{g|N\\ \mu^2(g)=1}}
\frac{\tau(g)^J}{g}
\tag{5.1}
\]

for some fixed `J`.

Since `g` is squarefree,

\[
\boxed{
\sum_{g|N}\frac{\tau(g)^J}{g}
=
\prod_{p|N}\left(1+\frac{2^J}{p}\right)
\ll_J (\log\log(3N))^{O_J(1)}.
}
\tag{5.2}
\]

Thus the fixed-target divisor sum loses only a polylogarithmic-in-`log N` factor. Because Maynard supplies arbitrary logarithmic saving, choosing its log-power parameter larger absorbs (5.2), the two logarithmic weights, smooth separation and dyadic bookkeeping. Therefore

\[
\boxed{
\sum_{\text{all reduced-Maynard nonreduced layers}}
\Delta_{g,r}
=O_A(N/\log^A N)
}
\tag{5.3}
\]

for every fixed `A`.

This `1/g` scaling is the decisive fixed-target summability fact. A naked `tau(N)` bound would be too weak; (5.2) is the correct ledger.

---

## 6. What happens when the reduced Maynard upper inequality fails

Now assume the original Route097 factor box has a fixed exponent margin. In particular, for some fixed `kappa>0`,

\[
R_{\rm up}=\frac{X^{1-\varepsilon}}{Q_1C}\ge X^\kappa.
\tag{6.1}
\]

If (3.12) holds, then

\[
g_2^{1-\varepsilon}>X^\kappa,
\]

hence

\[
\boxed{g\ge g_2>X^{\kappa/(1-\varepsilon)}.}
\tag{6.2}
\]

Such a layer is already power-sparse.

Indeed, after reduction the physical equation is `qb+nm=N_0`. For fixed `n,m`, the number of possible factor pairs `(q,b)` is at most

\[
\tau(N_0-nm)=X^{o(1)}.
\]

The number of `(n,m)` states is

\[
(C/r)(Dr/g)\asymp X/g.
\]

Thus the complete physical part of one layer, including logarithmic weights, is

\[
\ll \frac{X^{1+o(1)}}g.
\tag{6.3}
\]

The reduced principal part satisfies the same scale, since

\[
\sum_{q\asymp A/g}\frac1{\phi(q)}\ll \log\log X
\]

and there are `asymp X/g` product states. Therefore the entire centered packet is

\[
\ll X^{1-\kappa/(1-\varepsilon)+o(1)}.
\tag{6.4}
\]

After summing the `g,r,g_1` divisor patterns, the standard bound `tau(N)=N^{o(1)}` leaves a fixed power saving. Consequently, for every fixed `A`,

\[
\boxed{
\sum_{\text{Maynard-failing nonreduced layers}}
\Delta_{g,r}
=O_A(N/\log^A N).
}
\tag{6.5}
\]

So the only transformed-Mayard failure is not a new analytic obstruction.

This argument needs the same fixed-margin discipline already built into Route097: transition boxes whose exponent margin tends to zero are not silently promoted. They remain transition collars of the parent phase diagram, not a new gcd phenomenon.

---

## 7. Low-modulus/BV overlap and the Route011 caveat

The reduced modulus has the exact square-root ratio

\[
\boxed{
\frac{A/g}{\sqrt{X/g}}=rac{X^\delta}{\sqrt g}.
}
\tag{7.1}
\]

Hence, once

\[
g\ge X^{2\delta}(\log X)^{2B},
\tag{7.2}
\]

we have

\[
A/g\le \frac{\sqrt{X/g}}{(\log X)^B}.
\tag{7.3}
\]

This is the ordinary square-root-with-log-margin regime. Maynard's primary source explicitly notes after `prpstn:MainProp` that the corresponding negative-`delta` range follows from Bombieri–Vinogradov. Thus large gcd layers have an independent low-modulus route as well.

But **Route011 itself is not a legal black box for a factor-restricted nonreduced subpacket.** Its repaired proof uses whole-block mean and AP-main cancellations. G108 explicitly records that Route011 is not monotone under deleting arithmetic subfamilies. What transfers here is the underlying low-modulus/BV discrepancy machinery, not the whole centered Route011 theorem.

This distinction matters because G198 retains the reduced principal terms exactly.

---

## 8. Concrete witness showing Maynard-or-BV is not literally exhaustive

Use the G183 rational point

\[
t=\alpha=\gamma=\frac{21}{40},\qquad
\rho=\frac{37}{80},\qquad
Q_2=X^{1/16},
\]

and choose

\[
\varepsilon=\frac1{1600}.
\]

The original Maynard upper slack exponent is

\[
1-\varepsilon-\rho-t
=\frac{19}{1600}.
\tag{8.1}
\]

Let a prime divisor `p|N` satisfy

\[
p|q_2,\qquad p|d,\qquad p\nmid c,
\qquad p\asymp X^{1/50}.
\tag{8.2}
\]

Then `g=p`, `r=1`, `g_1=1`, `g_2=p`. The reduced Maynard upper inequality fails because

\[
\frac1{50}>\frac{19}{1599}.
\]

At the same time the reduced modulus is still above the square-root range:

\[
\frac{t-1/50}{1-1/50}
=\frac{101}{196}
=0.515306\ldots>\frac12,
\tag{8.3}
\]

while the BV threshold would require approximately

\[
\frac1{50}\ge 2\delta=\frac1{20},
\]

which is false.

So this is an explicit nonreduced layer covered by **neither** the inherited Maynard proposition **nor** the low-modulus square-root theorem.

Nevertheless its total physical scale is only

\[
\boxed{X/p=X^{49/50},}
\tag{8.4}
\]

which is a fixed power below `X/log^A X` for every fixed `A`. Thus it is not a genuine obstruction.

This exact example is why the final G198 statement is a three-way reduction rather than an incorrect two-way theorem dichotomy.

---

## 9. Final theorem-facing statement

Fix a compact/fixed-margin Route097 factorable box satisfying Maynard's `prpstn:Zhang` hypotheses before gcd extraction. Then every `(a,N)>1` contribution in that factorable arithmetic anatomy belongs to one of three classes:

1. **Reduced-Maynard class.** After `g=(a,N)`, `r=(c,g)`, the reduced factorization still satisfies all Maynard inequalities. Its centered discrepancy is `O_A((N/g)/log^A N)` up to divisor/polylog factors, and all fixed-target divisors sum harmlessly via (5.2).

2. **Low-modulus overlap.** If `g` is at least the square-root-shift threshold (7.2), the reduced modulus lies in the ordinary BV regime. This is an independent fallback, using the BV ingredient rather than the whole Route011 centered-block theorem.

3. **Intermediate Maynard-failure class.** The only possible failure is the transformed upper SW length inequality (3.12). In a fixed-margin box this forces `g` to be a fixed power of `N`; the complete layer, principal part included, is then `N^{1-\kappa+o(1)}` and hence arbitrary-log negligible.

Therefore

\[
\boxed{
\text{nonreduced gcd layers create no new obstruction inside the certified factorable Route097 corridor.}
}
\]

What remains outside this conclusion is exactly what G198 was told not to mix in:

- inconvenient/nonfactorable modulus anatomy;
- exponent-transition collars with vanishing theorem margin;
- the retained arithmetic principal/zero terms before complete-shell recombination.

Route093 continues to govern the last item. Goldbach remains open.
