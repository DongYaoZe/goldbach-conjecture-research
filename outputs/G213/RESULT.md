# G213 RESULT — prime–semiprime is a genuine first-corridor critical layer

Date: 2026-08-30  
Durable child: `goldbach-g213-260830`  
Logical session: `s_ab0cca7c1484462df07e4bba`

**Classification:** `proved_lemmas / negative_certificate` for claims that every prime–semiprime Route086 cell is negligible or Maynard-covered. This is not a Goldbach proof and not an impossibility theorem for future estimates.

## Verdict

On the symmetric first Maynard corridor

\[
\boxed{\frac{17}{33}<t<\frac9{17}},\qquad
p\asymp X^t,\quad c=qr\asymp X^t,\quad b,d\asymp X^{1-t},
\]

the raw Route086 prime–semiprime cell

\[
\mu(p)\mu(qr)\log b\log d=-\log b\log d
\]

is **not** uniformly negligible under the current audited toolkit.

The precise picture is:

1. **Maynard does cover a real subfamily, but only as a centered discrepancy theorem.** If the semiprime side is used as modulus and has a divisor in the small window
   \[
   \boxed{X^{2t-1+\varepsilon}<r_M<X^{(4-7t)/5-2\varepsilon}},
   \tag{1}
   \]
   then Maynard's Zhang-style Type-II proposition gives arbitrary-log saving for the centered progression discrepancy. The prime sequence sits in the Siegel–Walfisz slot, which the primary source explicitly permits.

2. **Large relative-open semiprime families miss the Maynard window.** Balanced semiprimes `q,r\asymp X^{t/2}`, moderately unbalanced semiprimes with one factor `X^{1/10}`, and very unbalanced semiprimes with one factor `X^{1/100}` all miss (1) throughout the whole open corridor.

3. **Switching to the prime side does not rescue Maynard.** A prime modulus has only the two factor assignments `q_1=p,q_2=1` and `q_1=1,q_2=p`; the first forces `t<1/2`, the second forces `t<1/3`. Both are impossible here.

4. **The raw physical pointwise bound available from elementary counting is only**
   \[
   \boxed{\mathcal P_{p,P_2}(N)\ll X.}
   \tag{2}
   \]
   No `o(X/log X)` estimate follows merely from the three prime-density logs, because the two physical logarithmic weights restore two of them and the short congruence has no free long sieve variable after the factor scales are fixed.

5. **There is a rigorous `X/log X` lower-scale witness.** For every fixed `t` in the corridor, one can choose a compact balanced prime–semiprime factor box such that, for every sufficiently large scale `X`, some even target `N\asymp X` satisfies
   \[
   \boxed{\mathcal P_{p,P_2}(N)\gg \frac{X}{\log X}.}
   \tag{3}
   \]
   This follows by summing the cell over all targets: there are `\asymp X^2/log^3 X` admissible `(p,q,r,b,d)` tuples, their `log b log d` weights contribute `\asymp log^2X`, and only `O(X)` even target values occur. Thus a uniform `o(N/log N)` raw bound for this cell is false.

6. **The centered principal term is itself `\asymp X/log X`.** Hence “Maynard-centered” must never be conflated with “raw cell negligible.” Maynard removes the discrepancy from the principal progression density; it does not remove the prime–semiprime main scale.

7. **The robust balanced survivor is not repaired by the other audited current interfaces.** Bettin–Chandee's first Route088 exponent is already `>1` past `17/33`; Wright's published full progression corollaries require a drastically shorter convolution variable and his improved Kloosterman theorem has a fixed denominator factor; Yang's 2026 theorem requires well-factorable modulus weights, and the balanced semiprime support fails that definition for an explicit level split even if one prime factor is moved to Yang's unrestricted modulus slot.

Therefore there is a **robust raw `N/log N`-scale prime–semiprime critical cell throughout the first Maynard corridor**, while its **centered discrepancy remains unresolved** on the balanced nonfactorable subfamily by the current theorems audited here.

The relevance of the raw negative sign to a one-sided Route099 lower bound still depends on the separate Route099 main/zero-mode architecture audit (G216). I do not assume that pending architecture here.

---

## 1. Exact prime–semiprime cell and sign

Work in a compact smooth fixed-share interior box of Route086 with

\[
a=p\asymp X^t,\qquad c=qr\asymp X^t,
\qquad b,d\asymp X^{1-t},
\qquad pb+qrd=N\asymp X,
\tag{4}
\]

where `p,q,r` are distinct odd primes and `d>1`. Then

\[
\mu(p)=-1,\qquad \mu(qr)=+1,
\]

so the physical Route086 coefficient is exactly

\[
\boxed{-\log b\log d.}
\tag{5}
\]

This is the first opposite-parity (`Omega=1` versus `Omega=2`) high-high anatomy. It is therefore a genuinely adverse raw cell if one is legally allowed to use raw physical signs after the global main has been allocated. That last architectural premise belongs to G216, not to G213.

For the theorem-facing centered problem, reflect the progression so that the **semiprime** `c=qr` is the modulus:

\[
pb\equiv N\pmod{c}.
\tag{6}
\]

This is the favorable Maynard orientation because the sequence variable `p` is prime. Maynard's primary source explicitly notes that the prime indicator satisfies his Siegel–Walfisz condition.

---

## 2. Exact Maynard divisor window on the semiprime side

Maynard's Proposition `prpstn:Zhang` states, in the notation of the primary source,

\[
Q_1Q_2=X^{1/2+\delta},\qquad NM\asymp X,
\]

with

\[
Q_1^7Q_2^{12}<X^{4-10\varepsilon},
\qquad
X^{2\delta+\varepsilon}Q_1<N<\frac{X^{1-\varepsilon}}{Q_1},
\tag{7}
\]

and gives an `L^1` sum of absolute centered discrepancies over the complete dyadic `q_1,q_2` families, uniformly over compatible reduced residue classes.

In the reflected symmetric prime–semiprime cell, the total modulus exponent is `t=1/2+delta` and the prime sequence length is also `X^t`. Write the Maynard factorization

\[
c=q_1q_2,\qquad q_1\asymp X^\rho,\qquad q_2\asymp X^s,\qquad s=t-\rho.
\]

At the epsilon-free exponent level, (7) becomes

\[
12t-5\rho<4,\qquad \rho+2t-1<t,\qquad t<1-\rho.
\]

Equivalently,

\[
\frac{12t-4}{5}<\rho<1-t,
\]

and hence

\[
\boxed{2t-1<s<\frac{4-7t}{5}.}
\tag{8}
\]

With the printed epsilon losses one may safely use

\[
\boxed{2t-1+\varepsilon<s<\frac{4-7t}{5}-2\varepsilon.}
\tag{9}
\]

The epsilon-free width is

\[
\frac{9-17t}{5},
\]

so it is positive exactly for `t<9/17` and collapses at the top of the corridor.

At the BC endpoint

\[
t=\frac{17}{33}:\qquad
\frac1{33}<s<\frac{13}{165},
\]

while at

\[
t=\frac9{17}:\qquad s=\frac1{17}
\]

is the collapsed limiting point.

For every fixed interior `t`, the midpoint

\[
\boxed{s_M=\frac{3t-1}{10}}
\tag{10}
\]

lies in (8). It lies in the trimmed window (9) whenever, for example,

\[
\varepsilon<\frac{9-17t}{20}.
\]

Thus Maynard coverage is real: choose one prime factor of the semiprime modulus near `X^{s_M}` and the complementary prime near `X^{t-s_M}`. Because the Maynard conclusion is already an absolute `L^1` sum over the full modulus-factor families, restricting those factor families to primes does not create a missing restoration factor.

After normalizing the `log b` factor and separating smooth fixed-share weights at a fixed logarithmic cost, the centered discrepancy on such a Maynard-factorable prime–semiprime box is

\[
\boxed{O_A(X/\log^A X)}
\tag{11}
\]

for arbitrary prescribed `A` after increasing the source theorem's log parameter.

**Important:** (11) is a discrepancy estimate, not an estimate for the raw physical sum.

---

## 3. Balanced and unbalanced semiprime configurations that evade Maynard

Let

\[
L(t)=2t-1,\qquad U(t)=\frac{4-7t}{5}.
\]

A semiprime `c=qr` is Maynard-factorable in this two-prime anatomy only if one of the nontrivial divisors has exponent in `(L(t),U(t))` (with epsilon trimming for an actual application).

### 3.1 Balanced semiprimes

Take

\[
q,r\asymp X^{t/2}.
\]

Then

\[
\frac t2-U(t)=\frac{19t-8}{10}>0
\]

throughout the corridor. Hence both nontrivial proper divisors already lie **above** the Maynard window:

\[
\boxed{q,r>X^{U(t)}}.
\tag{12}
\]

This is a relative-open hard cell, not an endpoint construction.

### 3.2 Moderately unbalanced semiprimes

Take

\[
q\asymp X^{1/10},\qquad r\asymp X^{t-1/10}.
\]

Throughout the whole corridor,

\[
U(t)\le U(17/33)=\frac{13}{165}<\frac1{10}.
\]

Thus even the **smaller** prime factor lies above the window. Again no Maynard divisor exists.

### 3.3 Very unbalanced semiprimes

Take

\[
q\asymp X^{1/100},\qquad r\asymp X^{t-1/100}.
\]

Throughout the corridor,

\[
L(t)\ge L(17/33)=\frac1{33}>\frac1{100}.
\]

Now the small factor lies **below** the window while the large factor lies far above it. This gives the opposite failure mode.

Therefore the non-Maynnard prime–semiprime complement contains both balanced and strongly unbalanced relative-open factor configurations.

---

## 4. Switching to the prime modulus cannot satisfy Maynard

Suppose instead one uses the original orientation with the prime `p\asymp X^t` as the Maynard modulus. A prime has only the two factor assignments at exponent level.

### 4.1 `q_1=p`, `q_2=1`

Here `rho=t`. The sequence length is `X^t`, while Maynard requires

\[
X^{2t-1}X^t<X^t.
\]

Equivalently,

\[
3t-1<t\iff t<\frac12,
\]

which fails throughout the corridor.

### 4.2 `q_1=1`, `q_2=p`

The modulus condition becomes

\[
X^{12t}<X^4,
\]

that is

\[
t<\frac13,
\]

again impossible.

Hence

\[
\boxed{\text{prime orientation is not Maynard-covered for any }t>1/2.}
\tag{13}
\]

This failure is quantitative, not merely the slogan that “a prime is not factorable.”

---

## 5. Best raw pointwise bound obtained in this audit: `O(X)`

Fix a prime-factor box for `q,r` (balanced or unbalanced as above) and fixed-share boxes for `b,d`. For a fixed target `N\asymp X`, consider the positive magnitude

\[
\mathcal P(N)=
\sum_{\substack{pb+qrd=N\\ p,q,r\ \mathrm{prime}\ \text{in the chosen boxes}}}
\log b\log d.
\tag{14}
\]

Fix `(q,r,d)`. Then

\[
M:=N-qrd=pb.
\]

Any admissible prime `p` is at least a fixed constant times `X^t`. Since `t>1/2`, for sufficiently large `X` the integer `M=O(X)` cannot have two distinct prime divisors in that box: their product would be `\gg X^{2t}>X`.

Thus each `(q,r,d)` produces at most one admissible `(p,b)`. By the prime number theorem (or elementary prime upper bounds at this precision),

\[
\#q\ll \frac{X^\sigma}{\log X},\qquad
\#r\ll\frac{X^{t-\sigma}}{\log X},\qquad
\#d\ll X^{1-t}.
\]

Therefore

\[
\#\{(p,q,r,b,d)\}\ll\frac{X}{\log^2X}.
\]

Since `log b log d\ll log^2X`, this gives

\[
\boxed{\mathcal P(N)\ll X.}
\tag{15}
\]

This bound is uniform for compact fixed-share boxes.

The key point is that the two explicit prime-density logs from `q,r` are exactly repaid by the two physical logarithmic weights. The primality of the large factor `p` does not automatically contribute a third pointwise density log after the short linear equation is imposed: for each `(q,r,d)`, `p` is a possible large divisor of one fixed integer rather than a freely sampled long prime variable.

I did not find a current theorem among the audited inputs that improves the robust balanced nonfactorable cell from (15) to `o(X/log X)` pointwise.

---

## 6. A rigorous `X/log X` raw lower-scale witness

The natural `X/log X` scale is not merely heuristic. It can be forced on **some target at every large scale** by a target-averaging argument.

Fix any `t` strictly inside `(17/33,9/17)`. Choose compact relative prime intervals for

\[
p\asymp X^t,\qquad
q,r\asymp X^{t/2}
\]

with the `q` and `r` intervals disjoint but of the same power size, and compact integer intervals for

\[
b,d\asymp X^{1-t}.
\]

Choose their constant factors so that both `pb` and `qrd` occupy fixed positive shares of `X`. Restrict `b,d` to be even, so every generated target is even. Also exclude the negligible choices with `q|b` or `r|b`; then all generated targets are primitive with respect to `pqr`.

The prime number theorem in fixed relative intervals gives

\[
\#p\asymp\frac{X^t}{\log X},\qquad
\#q\asymp\frac{X^{t/2}}{\log X},\qquad
\#r\asymp\frac{X^{t/2}}{\log X},
\]

while

\[
\#b\asymp X^{1-t},\qquad \#d\asymp X^{1-t}.
\]

Hence the number of admissible ordered tuples is

\[
\asymp
\frac{X^{t+t/2+t/2+1-t+1-t}}{\log^3X}
=
\boxed{\frac{X^2}{\log^3X}}.
\tag{16}
\]

On the chosen compact boxes,

\[
\log b\log d\asymp \log^2X.
\]

Every tuple determines exactly one even target

\[
N=pb+qrd
\]

in a fixed interval of length `O(X)`. Therefore

\[
\sum_{\substack{N\ \mathrm{even}\\N\asymp X}}\mathcal P(N)
\gg
\frac{X^2}{\log X}.
\tag{17}
\]

There are only `O(X)` even targets in that interval. By pigeonhole, for every sufficiently large `X` there is an even `N\asymp X` with

\[
\boxed{\mathcal P(N)\gg\frac{X}{\log X}.}
\tag{18}
\]

The balanced semiprime factor box used here satisfies (12), so it is non-Maynard throughout the entire first corridor. Its Möbius sign is fixed, so the corresponding raw Route086 contribution is `-\mathcal P(N)`.

Consequently:

\[
\boxed{\text{No uniform }o(N/\log N)\text{ bound can hold for the raw balanced prime–semiprime cell.}}
\tag{19}
\]

This is a rigorous lower-scale example, not an asymptotic formula for every target.

---

## 7. The progression principal term is also `X/log X` scale

Reflect to the semiprime modulus `c=qr`. Schematically, the centered progression is

\[
\sum_{c=qr}\sum_{p,b}
W(p,b,c)\log b\log d
\left(
\mathbf 1_{pb\equiv N\ (c)}
-
\frac{\mathbf1_{(pb,c)=1}}{\phi(c)}
\right).
\tag{20}
\]

On a compact primitive fixed-share box, the principal part has the scale

\[
\left(\sum_{q,r}\frac1{\phi(qr)}\right)
\left(\sum_p1\right)
\left(\sum_b1\right)
\log^2X.
\]

For fixed power-sized prime-factor intervals,

\[
\sum_{q,r}\frac1{\phi(qr)}\asymp\frac1{\log^2X},
\]

while

\[
\#p\asymp\frac{X^t}{\log X},
\qquad
\#b\asymp X^{1-t}.
\]

Therefore

\[
\boxed{\text{principal prime–semiprime term}\asymp\frac{X}{\log X}.}
\tag{21}
\]

This calculation explains exactly why Maynard's centered theorem does not prove raw negligibility. On a Maynard-factorable semiprime cell, current theory can give

\[
\text{actual}=	ext{principal}+O_A(X/\log^A X),
\]

but the principal itself remains on the critical parent margin.

Thus any Route099 architecture that wants to discard same-sign/main pieces and retain only raw adverse cells must first prove where this `X/log X` principal contribution went in the global main bookkeeping. G213 does not assume that step.

---

## 8. Centered discrepancy on the robust nonfactorable cell

### 8.1 Maynard

Not applicable on balanced `q,r\asymp X^{t/2}` because no divisor lies in (8)/(9). The prime orientation fails by (13).

### 8.2 Bettin–Chandee

The primary Bettin–Chandee trilinear theorem gives, after the Route088 Poisson normalization on the symmetric line, the two exponent terms

\[
E_1(t)=\frac3{20}+\frac{33t}{20},
\qquad
E_2(t)=\frac{15t}{8}.
\tag{22}
\]

Restricting the long coefficient supports to prime and semiprime sets changes `L^2` norms only by powers of `log X`, not by a power of `X`. Thus the power exponents in (22) remain the decisive ones.

At

\[
t=\frac{17}{33},\qquad E_1=1,
\]

and for every fixed `t>17/33`,

\[
E_1(t)>1.
\]

For example,

\[
t=\frac{21}{40}:\quad E_1=\frac{813}{800},
\]

and at the Maynard endpoint

\[
t=\frac9{17}:\quad E_1=\frac{87}{85}.
\]

The second term remains below one (`135/136` at `9/17`), but the first term dominates. Hence direct BC gives no fixed-power saving on the open first corridor; the elementary `O(X)` raw bound is better than the resulting `X^{1+\kappa(t)+o(1)}` estimate there.

### 8.3 Wright

Thomas Wright's primary theorem improves Bettin–Chandee when the denominator contains a **fixed** factor `R`; the theorem is explicitly formulated as `B(M,N,A;R)` for one fixed `R`. Exposing a prime factor of the semiprime therefore does not by itself average the full prime-factor family.

His full convolution progression corollary also does not fit the present balanced geometry. With modulus size `Q=X^t` and the shorter convolution variable `X^{1-t}`, condition (i) would require

\[
1-t\le \frac{17}{28}-\frac{33t}{28},
\]

which is impossible for positive `t`; conditions (ii) and (iii) demand an even shorter variable (`\le X^{7/90-\varepsilon}` or `\le X^{101/630-\varepsilon}`), whereas here `1-t\approx0.47-0.485`.

Thus the printed Wright progression theorem does not supply the missing balanced-cell discrepancy estimate, and using the fixed-`R` Kloosterman theorem separately would still require restoration of the varying factor family.

### 8.4 Yang 2026

Yang's primary source defines a level-`Q` well-factorable weight by requiring a convolution factorization for **every** split `Q=Q_1Q_2`. His convolution theorem has an arbitrary divisor-bounded modulus factor `d\sim X^\theta` and a well-factorable second modulus weight, with the strict condition

\[
\theta<\nu-\varepsilon.
\]

For the reflected balanced prime–semiprime cell, take Yang's prime variable to be Route086's `p` and `\ell=b`, so

\[
\nu=1-t\in(3/8,1/2).
\]

Theorem 1.1 then has level exponent

\[
\mathcal L(\nu)=\frac14+\nu=\frac54-t.
\]

There are two natural modulus placements, and both fail support-factorability for every `t>1/2`.

**Whole semiprime in the well-factorable slot.** Let `lambda=5/4-t`. Take the required split with level exponents `lambda/3` and `2lambda/3`. For `c=qr` with `q,r\asymp X^{t/2}`, when `t>1/2` one has simultaneously

\[
\frac t2>\frac\lambda3,
\qquad
 t>\frac{2\lambda}{3}.
\]

Thus neither `(q,r)` can put a factor into the small side, while neither `(1,c)` nor `(c,1)` fits the large side. Every level-`X^\lambda` well-factorable sequence must therefore vanish on this balanced semiprime support for that split.

**One prime moved to Yang's arbitrary `d` slot.** Put `theta=t/2`. The remaining well-factorable level exponent is

\[
\lambda'=\frac54-\frac{3t}{2}.
\]

The remaining prime has exponent `t/2`, but for `t>1/2`

\[
\frac t2>\frac{\lambda'}2.
\]

So the balanced split of the remaining level again forces every legal well-factorable sequence to vanish on that prime support.

Putting the whole semiprime into Yang's arbitrary `d` slot would require `theta=t<nu=1-t`, which is impossible.

Hence the balanced survivor is a **structural Yang no-match even before** invoking the additional fact that Yang's displayed estimate has an implied constant depending on the fixed residue parameter, whereas the Goldbach residue is the growing target `N`.

---

## 9. Robust first-corridor survivor certificate

Fix any

\[
t\in\left(\frac{17}{33},\frac9{17}\right).
\]

Choose a compact balanced factor cell

\[
p\asymp X^t,\qquad
q,r\asymp X^{t/2},\qquad
b,d\asymp X^{1-t},
\]

with `q,r` in disjoint relative prime intervals and all variables in a primitive macroscopic share box.

Then simultaneously:

1. `mu(p)mu(qr)=-1`, so the raw physical sign is adverse;
2. the semiprime modulus has no divisor in the Maynard window because `t/2>U(t)`;
3. the prime modulus orientation fails both Maynard factorizations;
4. the raw pointwise bound furnished by elementary counting is only `O(X)`;
5. for every sufficiently large scale, some even target in the box has raw mass `\gg X/log X` by (18);
6. the centered principal term is itself `\asymp X/log X`;
7. direct Bettin–Chandee is beyond its power-saving endpoint because `E_1(t)>1`;
8. Wright's full progression theorem has the wrong convolution-length regime, while its denominator-factor improvement is fixed-`R`;
9. Yang's well-factorability requirement excludes the balanced semiprime support by an explicit level split.

Therefore

\[
\boxed{
\text{balanced prime–semiprime is a robust critical cell throughout the first Maynard corridor.}
}
\tag{23}
\]

What survives is the **raw `N/log N` scale plus an unresolved centered discrepancy interface**. I do **not** prove that the centered discrepancy itself is `\gg N/log N`; actual and principal terms may cancel. The negative certificate is instead that current theorem interfaces do not provide the required `o(N/log N)` centered bound on this robust cell, while the raw cell provably cannot be uniformly smaller than that scale.

---

## 10. Implication for Route099 and the next needed input

Route099's proposed one-sided architecture says same-parity high-high cells may be favorable and identifies prime–semiprime as the first adverse physical layer. G213 confirms the **scale diagnosis** but not the architecture:

- the prime–semiprime raw cell really can be `N/log N` scale;
- it cannot be discarded by a generic `Omega/log` sparsity slogan;
- Maynard only deletes the centered discrepancy on factorable semiprime moduli;
- the progression principal term remains `N/log N` scale and must be placed somewhere exactly.

Thus a complete use of Route099 needs one of two genuinely new ingredients:

1. an exact global main/zero-mode allocation proving that the prime–semiprime principal pieces have already been absorbed into the unique Route086 main, after which one would still need an `o(N/log N)` discrepancy theorem for the balanced nonfactorable cell; or
2. a one-sided recombination with adjacent arithmetic layers that exploits signed Möbius cancellation before absolute values and before the `N/log N` prime–semiprime mass is isolated.

G216 is the correct independent audit of item 1. G214/G215 investigate a possible signed recombination mechanism for another nonfactorable family. Nothing in G213 closes Goldbach.

---

## Primary-source and project provenance

Primary sources independently inspected in this child:

- James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, local source archive `literature/maynard_2006.08250_source.tar`, SHA-256 `c7ad67993081a9901ae8c7a6c2d6641afab3b3e645bb1dbf2cdfcb73f0550af0`. Checked the Siegel–Walfisz definition and Proposition `prpstn:Zhang` directly in `Uniform.tex`.
- Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, local gzipped TeX source `literature/bettin_chandee_1502.00769_source`, SHA-256 `2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`. Checked Theorem `thm:boundTri` and Corollary `c1` directly.
- Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, local source archive `literature/wright_2604.25177_source`, SHA-256 `dc6d5309d2a5cfc87e6f5fd02d1a39855683fb15e330928e46b39e053917a3e2`. Checked the fixed-`R` theorem and convolution progression corollary directly.
- Zhiyuan Yang, *Convolution-type Bombieri-Vinogradov theorem with well-factorable Weights, and its applications*, cached primary source archive `outputs/G191/sources/yang_2608.13299.tar`, SHA-256 `89ca9cf5a72933b1f5d48fd42eae39284fdd86fdf0c9992af592c64923fb83c6`. Checked the definition of well-factorability and Theorems 1.1–1.2 directly in `recent2.tex`.

Project sources independently read before using peer results as cross-checks:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G213.md`, SHA-256 `a2e146668b985e6676f20206486e9a232bf366c76ec0d00720bc54ddb1b3580e`.
- Route086, SHA-256 `0d94e1659f8dac15ff571454916a800c0b46fccc340c921f2c9d831caa29d864`.
- Route097, SHA-256 `a5ee7904585a68e0ed23e218ef095a754c11f65c991b3f99cab04c56d359347d`.
- Route098, SHA-256 `5c4e3ef84c10df132aefbd7cae0467c055885d5e3500a0748383174062198b0d`.
- Route099, SHA-256 `b705308d293ec06f5c304e512433e8539a4736878b376c0a5336efe24645724c`.

Peer-output cross-checks used only after the independent source/theorem reconstruction: G188, G191, G196, G197.

No Lean/lake command was used. No push was performed.
