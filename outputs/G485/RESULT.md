# G485 — near-boundary residual-Möbius attack on the Route213 complement

Date: 2026-08-30
Status: **proved negative theorem-interface certificate / exact minimal signed target, conditional on the Route205 complement interface. Goldbach OPEN.**

## Verdict

G485 does **not** find a published theorem that deletes a nonempty fixed-power whole residual cell in the Route213 near-boundary region

\[
q=pr\asymp N^{1/2},\qquad r\asymp R=N^\rho,\qquad
0\le \rho\le\lambda:=2\beta-1,
\]

with

\[
\frac18<\lambda<\frac16.
\]

The exact Route213 deficit remains

\[
\boxed{E_2-1=\frac{\lambda-\rho}{4}.}
\tag{485.1}
\]

The tested mechanisms — classical Mertens/zero-free input, generic Irving high-moment dispersion, exploiting the giant prime as Irving's prime variable, Möbius × trace-function theorems, current fixed-prime bilinear trace-function results, divisor switching, and ordinary signed/Cauchy modulus averaging — do not beat (485.1) on any fixed-power whole cell while preserving fixed adversarial `N` and the inherited family ledger.

The strongest useful output is therefore an exact theorem target:

> If the actual signed `mu(r)` × prime-`p` residual aggregate admits an additional factor `R^{-eta}` on **only Irving's second branch**, for any fixed `eta>0`, then it deletes the fixed collar
> \[
> \boxed{\rho>\frac{\lambda}{1+4\eta}.}
> \tag{485.2}
> \]

Thus arbitrarily weak **fixed-power** residual cancellation would already create a genuine near-boundary deletion. For example:

\[
\eta=\frac1{100}\Longrightarrow \rho>\frac{25}{26}\lambda,
\qquad
\eta=\frac1{48}\Longrightarrow \rho>\frac{12}{13}\lambda.
\tag{485.3}
\]

No audited source currently supplies such a theorem for the exact varying-modulus kernel.

---

## 1. Starting point and trust boundary

Route205/G471 gives the factorable-modulus candidate and complement anatomy. G485 uses its exact theorem-facing kernel but does **not** promote Route205; the relevant synthesis file still labels it a positive parent-audited candidate.

On the complement,

\[
q=pr,\qquad p\asymp N^{1/2-\rho},\qquad r\asymp N^\rho,
\tag{485.4}
\]

with `p` the unique giant prime and `r` squarefree. Since `(p,r)=1`,

\[
\mu(q)=-\mu(r).
\tag{485.5}
\]

After the Route205 additive-reciprocity orientation, the grouped balanced Type-III variable

\[
n=d\ell k\asymp N^\beta
\tag{485.6}
\]

becomes the reciprocal modulus, and the material off-zero phase is

\[
e_n(-K\overline{pr})
\tag{485.7}
\]

up to a smooth bounded-variation factor. The grouped coefficient of `n` is divisor/log bounded, hence `N^{o(1)}`.

The Route125 Poisson prefactor and number of material frequencies cancel at fixed-power scale. Zero/principal terms are not reopened by G485; this is an off-zero Route200/205 component question.

---

## 2. Route213 is already the best audited Irving orientation

Use Irving Lemma 3.2 with

\[
L=R=N^\rho,\qquad
M=N^{1/2-\rho},\qquad
Q_I=N^\beta.
\tag{485.8}
\]

Its restored branches are

\[
E_1=\beta+\frac14+\frac\rho2,
\qquad
E_2=\frac\beta2+\frac34-\frac\rho4.
\tag{485.9}
\]

Throughout `0<=rho<=lambda`, the first branch is already power-saving. The second branch satisfies

\[
\boxed{E_2-1=\frac{\lambda-\rho}{4}.}
\tag{485.10}
\]

This is the only live exponent.

### Generic Irving high moments are worse

Irving Lemma 3.1, with any integer `k>=1`, has second branch

\[
Q_I L^{(2k-1)/(2k)}M.
\]

Its restored exponent is

\[
1+\frac{k\lambda-\rho}{2k}.
\tag{485.11}
\]

Hence it is never below the target. At `k=1` the excess is

\[
\frac{\lambda-\rho}{2},
\]

twice the Route213 deficit; for every `k>1` the term remains strictly supercritical even at `rho=lambda`.

Therefore max-numerator/high-moment Irving dispersion supplies no near-boundary improvement.

---

## 3. Keeping the giant prime does not rescue the cell

Fix `r`. Then (485.7) is a Kloosterman fraction in the prime variable `p`:

\[
e_n(a_{n,r}\overline p),
\qquad
a_{n,r}=-K\overline r\pmod n.
\tag{485.12}
\]

Irving Theorem 1.1 permits the numerator to be maximized separately for each modulus, so this dependence is legal.

Set

\[
Q=N^\beta,\qquad x=N^{1/2-\rho}.
\]

The theorem's first term is `Q^(5/4)x^(5/8)`. After restoring the `R=N^rho` residual family absolutely, its exponent is

\[
\rho+\frac54\beta+\frac58\left(\frac12-\rho\right)
=
\boxed{\frac{15}{16}+\frac{5\lambda}{8}+\frac{3\rho}{8}.}
\tag{485.13}
\]

Since `lambda>1/8`, this is already `>1` even at `rho=0`; the strict excess is at least `1/64` at the lower limit. Thus this prime-specific reordering deletes no cell.

Moreover Irving Theorem 1.1 is displayed only for `x>=Q^(2/3)`, which fails near the Route213 boundary. The paper notes that higher moments can in principle approach `Q^(1/2+delta)`, but the exact Lemma 3.1 calculation (485.11) shows that this cannot improve the whole-cell Route213 exponent.

Irving Theorem 1.3 is not legal here: it requires one fixed integer numerator across the modulus average, whereas `a_{n,r}` in (485.12) varies with `n`.

---

## 4. Möbius trace-function results miss by a sharp length threshold

Fouvry--Kowalski--Michel, *Algebraic trace functions over the primes*, Duke Math. J. 163 (2014), Theorem 1.7, gives power-saving Möbius correlation with a nonexceptional fixed-prime-modulus trace function only in a long range. Their Remark 1.9 records the stronger qualitative statement

\[
\sum_{m\le X}\mu(m)K(m)=o(X)
\]

for `X>=p^(1/2+epsilon)` for an isotypic trace weight.

Even under the most favorable hypothetical CRT isolation, G485 would have

\[
X=R=N^\rho,\qquad p=N^{1/2-\rho}.
\]

The square-root trace threshold would require

\[
\rho>\frac12\left(\frac12-\rho\right),
\]

i.e.

\[
\boxed{\rho>\frac16.}
\tag{485.14}
\]

But every strict Route213 cell has

\[
\rho\le\lambda<\frac16.
\tag{485.15}
\]

So even the strongest audited fixed-prime Möbius-trace threshold lies strictly outside the complement.

There is also a structural problem before this threshold is reached: CRT splitting of the actual phase leaves a second factor with modulus `r` varying with the residual variable. The exact Route213 kernel is therefore not a single fixed-prime trace weight in `r`.

---

## 5. Current bilinear trace-function theorems do not attach

The 2025/26 Fouvry--Kowalski--Michel--Sawin preprint *Bilinear forms with trace functions* proves strong bilinear estimates for a trace function modulo one fixed prime `q`, with nontrivial type-II regions such as `MN>=q^(3/4+delta)` under its geometric hypotheses.

The Route213 reciprocal modulus is instead

\[
n=d\ell k\asymp N^\beta,
\]

which varies and is generally composite. The balanced Type-III factors are all nontrivial, so there is no guaranteed prime modulus to which the theorem may be applied uniformly. CRT isolation of one factor reintroduces a complementary varying-modulus phase.

Hence the modern fixed-prime bilinear trace theory does not currently furnish a whole-cell Route213 attachment.

---

## 6. Classical Mertens/zero-free input is only subpower on the N-scale

Classical unconditional zero-free-region bounds give subexponential cancellation in an unphased Mertens sum:

\[
M(R)=R\exp(-o(\log R)).
\tag{485.16}
\]

At a fixed exponent cell `R=N^rho`, this is only a relative

\[
N^{-o(1)}
\]

gain. For any fixed `rho<lambda`, Route213 needs

\[
N^{-(\lambda-\rho)/4},
\tag{485.17}
\]

a genuine fixed power of `N`.

Therefore even if the reciprocal phase were absent, classical Mertens cancellation would not delete a fixed-power collar of positive width. In the actual problem the reciprocal phase is present, making direct Mertens attachment still less justified.

---

## 7. Divisor switching cannot delete a whole rho-cell

A fixed residual-size cell contains residuals `r` that are prime. Therefore any argument requiring a nontrivial factorization

\[
r=r_1r_2
\]

can at best delete a subfamily, not the whole cell.

The exact identity

\[
\mu(r)\log r=-(\mu*\Lambda)(r)
\tag{485.18}
\]

introduces a prime factor only after summing all divisors. That prime may be arbitrarily small, and the resulting prime-variable Kloosterman lengths remain below the relevant modulus thresholds in the audited literature. No uniform whole-cell gain follows.

---

## 8. Why ordinary signed modulus averaging stalls

The useful sign is exact:

\[
\mu(q)=-\mu(r).
\]

But Irving Lemma 3.2 fixes the short variable and then applies Cauchy to the long reciprocal variable; the subsequent estimate is insensitive to cross-`r` signs. Reversing Cauchy first in `r` produces positive `mu(r)^2` diagonals.

Thus a real improvement must occur **before** the residual sign is squared or replaced by absolute values. No audited published theorem supplies this signed varying-modulus estimate.

---

## 9. Exact minimal theorem needed

Let

\[
P_0=N^{1/2-\rho},\qquad Q_I=N^\beta,\qquad R=N^\rho.
\]

The live Irving branch is

\[
Q_I^{1/2}R^{5/4}P_0^{3/2}.
\tag{485.19}
\]

Suppose a new theorem, on the **actual** signed residual family, improves this branch by

\[
R^{-\eta}
\]

while leaving the already-good first branch unchanged. The exponent becomes

\[
1+\frac{\lambda-\rho}{4}-\eta\rho.
\]

Therefore the cell is deleted exactly when

\[
\boxed{
\eta>\frac{\lambda-\rho}{4\rho}
}
\qquad(\rho>0).
\tag{485.20}
\]

Equivalently, for a fixed theorem exponent `eta>0`, the covered collar is

\[
\boxed{
\rho>\frac{\lambda}{1+4\eta}.
}
\tag{485.21}
\]

This is the sharp near-boundary conversion.

Concrete examples:

\[
\begin{array}{c|c}
\eta & \text{deleted collar}\\ \hline
1/100 & \rho>25\lambda/26\\
1/48 & \rho>12\lambda/13\\
1/24 & \rho>6\lambda/7\\
1/2 & \rho>\lambda/3.
\end{array}
\tag{485.22}
\]

Hence **any fixed positive residual exponent gain**, however weak, gives the fixed-power near-boundary collar requested in the task.

### Weakest useful theorem interface

A theorem need not be coefficient-uniform in `r`. The useful object is the actual signed family

\[
\sum_{n\sim N^\beta}
\left|
\sum_{r\sim R}\mu(r)
\sum_{\substack{p\sim P_0\\p\ \mathrm{prime}}}
\Gamma_{n,h}(r,p)
 e_n(-Nh\overline{rp})
\right|,
\tag{485.23}
\]

with the inherited smooth/coprimality mask `Gamma` from the Route200/205 packet. A sufficient bound is

\[
\ll N^{o(1)}
\left(
Q_I R P_0^{1/2}
+
R^{-\eta}Q_I^{1/2}R^{5/4}P_0^{3/2}
\right),
\tag{485.24}
\]

uniformly over material frequencies and the exact allowed smooth masks.

The first term is already subcritical. Only the second requires the signed gain. Requiring arbitrary bounded multipliers in `r` would be unnecessarily strong and would destroy the Möbius structure one is trying to exploit.

---

## 10. Exact checker

`outputs/G485/CHECKER.py` uses exact rational arithmetic and verifies:

- `lambda in (1/8,1/6)`;
- the strongest fixed-prime trace threshold `rho>1/6` lies outside the complement;
- Irving Lemma 3.1 `k=1` has excess `(lambda-rho)/2`, worse than Route213;
- all tested higher `k` remain non-saving;
- Irving Theorem 1.1 plus absolute residual restoration has its first term strictly above exponent 1 throughout the strict strip;
- the exact collar equation `rho=lambda/(1+4 eta)`.

Final output:

```text
checks=PASS
```

---

## Reusable statement

### Lemma G485.A — no audited whole-cell improvement from current residual-Möbius interfaces

Assume the Route205/213 reciprocity/complement interface. On every fixed strict cell

\[
\frac18<\lambda<\frac16,\qquad 0\le\rho<\lambda,
\]

none of the following audited attachments yields a complete fixed-power deletion beyond Route213:

- Irving Lemma 3.1 at any fixed moment `k`;
- Irving Theorem 1.1 after freezing `r` and using the giant prime as prime variable;
- fixed-prime Möbius × trace-function estimates at the current square-root or three-quarter length thresholds;
- current fixed-prime bilinear trace-function theorems;
- classical Mertens/zero-free estimates;
- divisor switching requiring nontrivial residual factorization;
- ordinary Cauchy/positive signed-modulus dispersion.

**Status:** proved_lemma as an exact theorem-interface/scale audit, conditional on the stated Route205/213 kernel.

### Lemma G485.B — exact near-boundary improvement target

Any valid theorem giving an `R^{-eta}` improvement on Irving's second branch of the actual signed residual aggregate deletes exactly the fixed cells

\[
\rho>\lambda/(1+4\eta).
\]

**Status:** proved_lemma by exact exponent algebra.

---

## Goldbach

**OPEN.** G485 supplies a negative literature certificate and a sharp minimal theorem target. It does not promote Route205 and does not prove a new fixed-power residual deletion from existing literature.
