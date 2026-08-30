# G187 RESULT — no complete-shell extension of the G176 smooth gain

## Verdict

**No nonempty symmetric post-BC interval is certified for the complete shell by the audited SSW / Bettin–Chandee / Wright / direct reciprocal-trace toolkit.**

The G176 smooth-sector mechanism *does* generalize legally to a fixed-power smoothness cutoff, but the nonsmooth complement contains an unavoidable balanced-semiprime anatomy that remains beyond every checked theorem after the full factor family is restored.

The decisive uncovered exponent is

\[
\boxed{\frac{37t+1}{20}>1\qquad (t>17/33),}
\]

which is Wright's binding third term after even an **optimistically granted square-root aggregation** over the factor that Wright's theorem actually requires to be fixed. Since

\[
\frac{17}{33}>\frac{19}{37},
\]

this obstruction is already present at the first post-BC point. At `t=17/33` the exponent is `331/330=1+1/330`.

This is an off-zero obstruction. No partial-sector zero mode was deleted, and Route093 is respected throughout.

---

## 1. The fixed-power SSW smooth sector is legal, with a corrected exponent

Let

\[
A=C=N^t,\qquad \frac{17}{33}<t<\frac{8}{15},
\]

and at fixed gcd state put `C_0=C/g`. Choose

\[
y=C_0^{1/u},\qquad u>1\text{ fixed}.
\]

The formal Shao–Shparlinski–Wijaya Theorem 2.2 gives

\[
|R_K(X,y)|\le \Psi(X,y)y^{1/2}p^\beta X^{-\gamma+o(1)},
\]

with

\[
\beta=\frac1{4(1+\alpha_s)},\qquad
\gamma=\frac{\alpha_s^2}{2(1+\alpha_s)}.
\]

For fixed positive-power `y=X^{1/u}`, the saddle point still satisfies `alpha_s->1`; however the printed factor `y^(1/2)` is a genuine power and cannot be dropped. Repeating G176's signed-Möbius and special squarefree-composite reciprocal-trace extension therefore gives the inner scale

\[
C_0^{3/4+1/(2u)+o(1)}q^{1/8},
\]

not merely `C_0^(3/4)q^(1/8)`.

After restoring the Route088 prefactor, modulus family and nonzero-frequency family,

\[
E_{g,\mathrm{smooth}\ c}(u)
\ll
A^{9/8}C^{3/4+1/(2u)}
 g^{-15/8-1/(2u)}N^{o(1)}.
\]

Thus the symmetric exponent is

\[
F_{\mathrm{smooth}}(t,u)
=t\left(\frac{15}{8}+\frac1{2u}\right),
\]

and the smooth sector is power-small exactly when

\[
\boxed{t<\frac{8u}{15u+4}.}\tag{1}
\]

This exceeds the BC boundary iff

\[
u>\frac{68}{9}.
\]

Hence the first integer choice is `u=8`, which gives the genuine smooth-only collar

\[
\frac{17}{33}<t<\frac{16}{31};
\]

its width is `1/1023`. As `u->infinity`, the threshold in (1) tends to `8/15`. Equivalently, for every fixed `t<8/15`, one can choose

\[
u>\frac{4t}{8-15t}
\]

and control the smooth `c_0` sector off-zero.

So the smooth piece is **not** the obstruction.

---

## 2. Exact Buchstab / largest-prime-factor complement

On the squarefree nonsmooth support write uniquely

\[
c_0=p r,\qquad p=P(c_0)>y,\qquad P(r)<p,
\]

so that

\[
\mu(c_0)=-\mu(r).
\]

Dyadically let

\[
p\asymp N^\lambda,\qquad r\asymp N^{t-\lambda}.
\]

One may continue factoring `r` by its largest or least prime factor and attempt Type-I/II estimates. But this recursion has a terminal cell that cannot be avoided:

\[
\boxed{c_0=p r\text{ with }p,r\asymp N^{t/2}\text{ both prime}.}\tag{2}
\]

For the symmetric problem there is a still cleaner hard cell in which simultaneously

\[
\boxed{a_0=q s,\qquad c_0=p r,\qquad
p,r,q,s\asymp N^{t/2}\text{ primes}.}\tag{3}
\]

This is the exact uncovered arithmetic anatomy.

It has only logarithmic sparsity—balanced semiprimes occur at power-scale density `N^t/(log N)^2`—so no fixed power is gained from cardinality or coefficient `L^2` norms. Moreover

\[
\mu(pr)=\mu(qs)=+1,
\]

so the Möbius oscillation disappears completely on this terminal cell.

---

## 3. No choice of smooth cutoff absorbs the balanced-semiprime cell

Write `y=C_0^delta`. The fixed-power SSW condition is

\[
t\left(\frac{15}{8}+\frac\delta2\right)<1,
\]

so

\[
\delta<\frac2t-\frac{15}{4}.
\]

Already at `t=17/33`, this forces

\[
\delta<\frac9{68}<\frac12.
\]

Thus every useful SSW cutoff leaves the balanced primes `p,r~C_0^(1/2)` in the nonsmooth complement.

Conversely, if one takes `y>=C_0^(1/2)` so that (2) becomes smooth, the unavoidable `y^(1/2)` factor makes the symmetric exponent at least

\[
t\left(\frac{15}{8}+\frac14\right)=\frac{17t}{8}>1
\]

throughout the G187 interval.

Therefore there is **no legal cutoff** that both preserves the SSW fixed-power gain and absorbs the balanced-semiprime anatomy.

---

## 4. Direct Bettin–Chandee remains blocked at exactly `17/33`

On the full symmetric shell the exact Route088 normalization of Bettin–Chandee gives

\[
E_{BC,1}=\frac3{20}+\frac{33t}{20},\qquad
E_{BC,2}=\frac{15t}{8}.
\]

The balanced-semiprime restriction improves coefficient norms only logarithmically, so at the level of `N`-powers the first BC exponent is unchanged. Hence

\[
\frac3{20}+\frac{33t}{20}>1
\]

for every `t>17/33`.

The good second term cannot be kept while discarding the bad first term. Thus ordinary BC does not control (2) or (3).

---

## 5. Wright fixed-factor slices fail when the factor family is restored

Expose one factor of the nonsmooth product and use the Poisson orientation in which it becomes Wright's fixed factor `R=N^rho`, where

\[
\rho=\min(\lambda,t-\lambda).
\]

For one fixed factor, Wright's primary theorem maps to the five fully normalized exponents

\[
\begin{aligned}
W_1&=\frac{15t}{8}-\frac{3\rho}{8},\\
W_2&=\frac{15t}{8}-\frac{\rho}{2},\\
W_3&=\frac{37t+1}{20}-\frac{\rho}{2},\\
W_4&=\frac{33t+3-13\rho}{20},\\
W_5&=\frac{15t}{8}-\frac{7\rho}{8}.
\end{aligned}
\]

The attractive fixed-factor gain in the third term is `-rho/2`. But the theorem fixes `R`; a genuine dyadic factor block contains `N^{rho+o(1)}` such states. The stated theorem gives no mean value over them.

Triangle aggregation is immediately too large. More decisively, even if one grants a square-root aggregation loss `N^{rho/2}` that is **not supplied by the theorem**, the binding exponent becomes

\[
W_3+\frac\rho2=\frac{37t+1}{20}.\tag{4}
\]

Equation (4) is `<1` only for

\[
t<\frac{19}{37}=0.513513\ldots,
\]

strictly before the BC boundary `17/33=0.515151...`.

At the left endpoint,

\[
\frac{37(17/33)+1}{20}=\frac{331}{330};
\]

at `t=8/15`, it is `311/300`.

For the balanced-semiprime cell, `rho=t/2`. One fixed factor can indeed look excellent—the third exponent at `t=17/33` is `577/660`—but restoring the factor with even hypothetical square-root cancellation returns `331/330`. This is the exact normalization loss.

Because the hard cell (3) is balanced on both sides, exchanging `a` and `c` gives exactly the same failure. Symmetry therefore does not repair the shell.

---

## 6. Direct prime / reciprocal trace estimates do not cover the terminal cell

On (2), after fixing one prime factor, the remaining prime variable has length

\[
X\asymp N^{t/2},
\]

while the opposite Route modulus has size

\[
q\asymp N^t.
\]

So the prime variable is at the square-root scale `X~q^(1/2)`.

The primary-source interfaces checked in this child give:

- **Fouvry–Kowalski–Michel:** prime-modulus trace sums over primes / Möbius have genuine power saving, but the prime-variable theorem is nontrivial only at roughly `X>q^(3/4+epsilon)`; here `X=q^(1/2)`. The actual Route modulus is also squarefree composite, not prime.
- **Korolev–Shparlinski:** reaches prime-modulus Möbius trace sums for `X>=q^(1/2+epsilon)`, but only with logarithmic saving and not at the exact square-root endpoint; again the complete Route modulus is composite.
- **Deng:** genuinely allows arbitrary composite modulus, but requires `q<=X/log^(3/4)X`; after exposing a balanced prime, one has `X~q^(1/2)`, so the hypothesis fails strongly. Before factor exposure, G178's fully normalized Deng region does not enter the strict high-high post-BC cell.
- **SSW smooth/squarefree trace estimates:** the smooth theorem has already been used optimally on the smooth sector; the balanced prime-prime cell is not smooth for any useful cutoff and is not supplied as an arbitrary squarefree-composite-modulus theorem.

Thus no checked direct trace theorem closes (2) or (3).

---

## 7. Type-I/II recursion and Dickman sparsity do not remove the terminal cell

Factoring a general `r` further may produce favorable subcells, and some of those can in principle be returned to SSW or to a fixed-factor theorem. This is not enough for a complete shell: the recursion terminates when `r` itself is prime, exactly at the balanced-semiprime cell.

That cell has:

- no further factor to expose;
- no Möbius sign left to exploit;
- only logarithmic sparsity;
- prime length only the square root of the opposite modulus;
- the Wright restoration exponent (4) strictly above `1`.

So the complement cannot be completed by the audited Type-I/II / largest-least-prime-factor machinery.

---

## 8. Zero-mode legality

No arithmetic subsector zero mode is cancelled separately.

The only legal route would be to prove every `h!=0` smooth and nonsmooth anatomy power-small, then recombine the `h=0` pieces into the complete shell and apply Route093's arbitrary-log zero-mode bound. The balanced-semiprime anatomy fails already for `h!=0`, so this recombination never reaches the completion stage.

Hence the negative result does not depend on questionable zero-mode bookkeeping.

---

## 9. Exact missing input

Even under square-root aggregation of Wright's varying fixed factor, the remaining normalized excess is

\[
\frac{37t+1}{20}-1=\frac{37t-19}{20}.
\]

A new theorem would therefore need at least an additional

\[
N^{-(37t-19)/20-\varepsilon}
\]

saving beyond that idealized square-root restoration. The deficit is `1/330` in the `N`-exponent at `t=17/33` and rises to `11/300` at `t=8/15`.

A theorem averaging Wright's fixed factor simultaneously with the trilinear variables, or a genuine bilinear prime-prime reciprocal estimate over the squarefree-composite Route modulus at square-root length, would have the right structural shape. None of the audited primary sources supplies it.

---

## Final classification

- **G176 smooth-sector fixed-power extension:** `YES`, with exponent
  \[
  t\left(\frac{15}{8}+\frac1{2u}\right).
  \]
  First integer `u` giving a post-BC interval: `u=8`, namely `17/33<t<16/31`.
- **All arithmetic anatomies covered off-zero on any interval `17/33<t<8/15`:** `NO`.
- **Exact uncovered anatomy:** doubly balanced semiprimes `a_0=qs`, `c_0=pr`, all four primes of size `N^(t/2)`.
- **Exact binding exponent after factor exposure and ideal square-root restoration:**
  \[
  \boxed{(37t+1)/20>1.}
  \]
- **Complete-shell interval obtained:** **empty**.
- **Partial-sector zero-mode deletion used:** `NO`.
- **Goldbach closure:** `NO`.
