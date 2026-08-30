# G196 RESULT — exact Maynard-complement anatomy and a robust terminal survivor

**Classification:** `negative_certificate` for complete-shell closure by the current Maynard + anatomy-patching toolkit; with a new exact divisor-window lemma and an exact uncovered hard family.

## Verdict

On the first symmetric post-Bettin–Chandee corridor

\[
\boxed{\frac{17}{33}<t<\frac9{17}},\qquad A=C=X^t,
\]

Maynard's Zhang-style Type-II theorem has a particularly simple exact arithmetic interpretation:

> a reduced squarefree modulus `a~X^t` is in the Maynard-factorable class precisely when it has a divisor in the small-cofactor window
> \[
> \boxed{X^{2t-1}<r<X^{(4-7t)/5}}
> \tag{1}
> \]
> at the epsilon-free exponent level.

With Maynard's actual theorem parameter `epsilon`, a safe trimmed window is

\[
\boxed{X^{2t-1+\varepsilon}<r<X^{(4-7t)/5-2\varepsilon}},
\tag{2}
\]

nonempty exactly when `17t<9-15 epsilon`.

This makes the complementary anatomy completely explicit. However, after testing Deng/Korolev, SSW, Bettin–Chandee/Wright, Yang 2026, Buchstab recursion, and the `a<->c` symmetry, I do **not** obtain a complete-shell off-zero theorem on any nonempty subinterval of `(17/33,9/17)`.

A robust terminal uncovered anatomy is

\[
\boxed{
a=p_1p_2,\qquad c=r_1r_2,\qquad
p_1,p_2,r_1,r_2=X^{t/2+o(1)}\text{ distinct primes},
}
\tag{3}
\]

with all primes coprime to the Goldbach target. This doubly balanced-semiprime family lies in the **rough complement** of (1), has only logarithmic sparsity, has constant Möbius sign `mu(a)mu(c)=+1`, is unchanged by swapping `a,c`, and is terminal under largest/least-prime Buchstab decomposition.

For Wright fixed-factor slicing, even if one grants an **unavailable ideal square-root aggregation** over the varying exposed prime factor, the normalized binding exponent is

\[
\boxed{\frac{37t+1}{20}>1}
\tag{4}
\]

throughout the whole corridor. It is already `331/330` at `t=17/33` and tends to `35/34` at `t=9/17`. Thus the current fixed-factor theorem cannot close (3), even under a stronger aggregation hypothesis than it actually supplies.

So the complete-shell interval certified by the listed current inputs is

\[
\boxed{\varnothing.}
\]

This is **not** an impossibility theorem for future methods and **not** a Goldbach proof.

---

## 1. Exact Maynard small-cofactor window

Use the Maynard factorization

\[
a=q_1q_2,\qquad q_1\asymp X^\rho,\qquad q_2\asymp X^{t-\rho}.
\]

On the diagonal `alpha=gamma=t`, Proposition `prpstn:Zhang` from Maynard's primary TeX gives, after the Route097 substitution,

\[
\frac{12t-4}{5}<\rho<1-t
\tag{5}
\]

at the epsilon-free level. Put

\[
\beta=t-\rho=\log_X q_2.
\]

Then (5) is exactly

\[
\boxed{2t-1<\beta<\frac{4-7t}{5}}.
\tag{6}
\]

The width is

\[
\frac{4-7t}{5}-(2t-1)=\frac{9-17t}{5},
\]

which is positive precisely for `t<9/17`. At `t=17/33`, (6) is

\[
\frac1{33}<\beta<\frac{13}{165},
\]

of width `8/165`; at `t=9/17` it collapses to `beta=1/17`.

Including Maynard's `epsilon`, the two original strict inequalities give

\[
2t-1+\varepsilon<\beta<\frac{4-7t}{5}-2\varepsilon,
\]

and hence the condition `17t<9-15 epsilon`.

Because Maynard gives an `L^1` sum of **absolute** progression discrepancies over the full dyadic `q_1,q_2` families and is uniform over reduced compatible residue classes, a dyadic subdivision of (2) costs only logarithms. A canonical eligible divisor can be chosen for each modulus without losing the theorem.

**Claim status:** `proved_lemma` from the primary Maynard theorem plus algebraic elimination.

---

## 2. Exact squarefree complement anatomy

Define

\[
\ell(t)=2t-1,\qquad u(t)=\frac{4-7t}{5},
\qquad I_t=(X^{\ell(t)},X^{u(t)}).
\]

On the reduced squarefree support, let

\[
\mathcal F_t=
\{a\asymp X^t:\mu^2(a)=1,(a,N_G)=1,\ \exists r\mid a,\ r\in I_t\},
\]

and let `C_t` be its complement. Then exactly

\[
\boxed{
a\in\mathcal C_t
\iff
\text{every divisor }r\mid a\text{ satisfies }r\le X^{\ell(t)}
\text{ or }r\ge X^{u(t)}.
}
\tag{7}
\]

A disjoint prime-factor partition is:

1. **Prime class:** `Omega(a)=1`.
2. **Semiprime class:** `a=pq`, `p<q`; complementary exactly when
   \[
   p\le X^{\ell(t)}\quad\text{or}\quad p\ge X^{u(t)}.
   \]
3. **Rough composite class:** `Omega(a)>=3` and
   \[
   P^-(a)\ge X^{u(t)}.
   \]
4. **Inconvenient divisor-gap class:** `Omega(a)>=3`, `P^-(a)\le X^{\ell(t)}`, but every subset product of prime factors avoids the open interval `I_t`.

For a fixed-margin theorem, replace `I_t` by the trimmed interval (2); this adds boundary collars to the complement but does not affect the hard family below.

**Claim status:** `proved_lemma` (elementary divisor-set classification).

---

## 3. The terminal hard anatomy

Take narrow fixed multiplicative prime intervals around `P=X^(t/2)` and impose

\[
a=p_1p_2,\qquad c=r_1r_2,
\]

with four distinct primes and `(p_1p_2r_1r_2,N_G)=1`.

Then

\[
\mu(a)=\mu(c)=+1.
\]

There are `X^{t+o(1)}/(log X)^2` such moduli in each long coordinate, so the pair family has `X^{2t+o(1)}/(log X)^4` states: the restriction changes only logarithms, not the `X`-power normalization.

Moreover,

\[
\frac t2-u(t)=\frac{19t-8}{10}>0
\]

for every `t>8/19`; in particular throughout the G196 corridor. Hence the smallest nontrivial divisor of `a` or `c` is already above the Maynard window. Thus (3) lies in the rough complement on **both** coordinates.

The Route088 nonzero-frequency packet on this family still has

\[
H\asymp X^{2t-1}.
\]

No further Buchstab decomposition creates a smaller composite factor: after exposing one of `p_1,p_2` the other factor is prime. The Möbius sign has also disappeared on this cell.

**Claim status:** `proved_lemma` for the support/anatomy statements; `uncovered` for the required off-zero estimate.

---

## 4. Why the candidate tools do not complete the complement

### 4.1 Bettin–Chandee

The normalized first BC term is

\[
E_{BC,1}=\frac3{20}+\frac{33t}{20}.
\]

It equals `1` at `17/33` and is `>1` for every fixed `t>17/33`. Restricting both long coefficients to balanced semiprimes improves their `L^2` norms only by logarithms, so the `X`-exponent is unchanged.

### 4.2 Wright fixed-factor theorem

Wright's primary TeX explicitly treats a denominator with a **fixed factor** `R`; its trilinear theorem has no mean over a family of `R` values. Exposing one balanced prime factor gives `R=X^{t/2+o(1)}` but there are `X^{t/2+o(1)}` such possible factors.

For one fixed factor, the relevant normalized third Wright term is

\[
W_3=\frac{37t+1}{20}-\frac\rho2,
\qquad \rho=\frac t2.
\]

Even if one gifts square-root cancellation over the missing factor family, adding only `rho/2` rather than the legal triangle loss, the result is (4):

\[
W_3+\frac\rho2=\frac{37t+1}{20}>1.
\]

Therefore Wright does not cover the balanced-semiprime terminal cell.

### 4.3 SSW smooth / squarefree anatomy

The Shao–Shparlinski–Wijaya primary article works with trace functions modulo a **prime** and supplies strong bounds for selected smooth/squarefree argument sets. The inherited G176/G187 machinery gives genuine smooth-only off-zero gains, but a useful smoothness cutoff is far below the balanced prime scale `X^{t/2}`. Raising the cutoff enough to include (3) pays the explicit `y^{1/2}` power and destroys the post-BC gain.

Thus SSW covers a real partial anatomy, not the terminal rough cell.

### 4.4 Deng / Korolev direct reciprocal sums

Deng's primary theorem controls the complete Möbius-twisted reciprocal sum for arbitrary modulus under its size condition. It does **not** control the restriction `n=pr` with `p,r` balanced; on that cell `mu(n)=+1`. Applied before restriction, its fully restored high-high polygon from G178 does not enter the symmetric post-BC corridor.

The relevant general-modulus Korolev/Gong–Jia estimates have only logarithmic strength after Route normalization. Prime-modulus power theorems do not apply to the composite modulus in (3). Hence this family was deliberately chosen to be immune to a prime-modulus-only patch.

### 4.5 Yang 2026 well-factorable BV

The Yang primary source requires the modulus coefficient `lambda_q` to be well-factorable: for **every** level split `Q=Q_1Q_2` it must be a convolution of 1-bounded factors supported in the two boxes.

Balanced prime/semiprime selectors fail this definition by support alone.

- For a prime `q~Q`, take `Q_1=Q_2=sqrt(Q)`. The factor pairs `(1,q),(q,1)` do not fit.
- For a balanced semiprime `q=pr~Q`, `p,r~Q^(1/2)`, take `Q_1=Q^(1/3)`, `Q_2=Q^(2/3)`. None of `(1,pr),(p,r),(r,p),(pr,1)` fits.

Thus a Buchstab identity providing one convenient factorization is not well-factorability. A bounded sum of legal well-factorable sequences cannot repair a support cell on which every legal sequence vanishes for the same required split.

In the natural Yang mapping there are further mismatches:

- placing the entire Route modulus into Yang's unrestricted `d` gives `theta=t` while the natural long convolution factor has `nu=t`, violating Theorem 1.2's strict `theta<nu-epsilon`;
- splitting off one balanced prime leaves a prime residual modulus coefficient, which has the well-factorability obstruction above;
- the displayed Yang estimates have implied constants depending on the integer residue parameter, while the Goldbach residue representative grows with the target; the required uniformity is not stated;
- Yang's theorem is a signed well-factorable-weighted discrepancy sum, not an `L^1` theorem for an arbitrary anatomy. A sieve majorant does not majorize a signed centered discrepancy.

So Yang 2026 does not absorb (3).

### 4.6 Buchstab recursion and symmetry

Buchstab/largest-prime recursion can route many nonterminal complement cells into easier smooth or fixed-factor cases. It cannot remove the terminal leaf (3): each coordinate has exactly two power-sized prime factors. Swapping the Poisson orientation exchanges `a` and `c`, but both coordinates have the same hard anatomy.

---

## 5. Route093 zero-mode legality

No arithmetic subsector zero mode has been deleted here.

The only legal completion would be:

1. bound **every** `h!=0` anatomy cell;
2. keep all anatomy `h=0` pieces;
3. recombine the zero modes to the complete smooth two-Möbius shell;
4. apply Route093's arbitrary-log complete-shell zero-mode cancellation once.

The balanced-semiprime off-zero cell fails step 1 with the current inputs, so a complete-shell deletion is not reached.

---

## 6. Exact missing structural input

The hard family suggests two plausible shapes for a genuinely new theorem:

1. a Wright/BC-type trilinear reciprocal theorem that **averages the exposed power-sized factor family inside the theorem**, with more than square-root-effective restoration at the current normalization; or
2. a bilinear reciprocal theorem for two varying balanced semiprime moduli/arguments that retains enough cancellation after the full `a,c,h` families are restored.

Even under the unrealistically favorable square-root restoration of Wright, the remaining exponent deficit is

\[
\boxed{\frac{37t-19}{20}}.
\]

It is `1/330` at `t=17/33` and tends to `1/34` at `t=9/17`.

A future input must also be compatible with the complete-shell Route093 bookkeeping; a theorem for only a prime or fixed-factor slice is not enough.

---

## Primary-source / project provenance

Independently checked during G196:

- Maynard primary TeX: `outputs/G127/sources/maynard_III/Uniform.tex`, especially the Siegel–Walfisz definition and Proposition `prpstn:Zhang`.
- Zhiyuan Yang 2026 primary TeX: `outputs/G191/sources/yang_2608.13299.tar`, member `recent2.tex`, especially the definition of well-factorability and Theorems 1.1–1.2. `outputs/G191/RESULT.md` was still unavailable during this child, so no G191 verdict was imported.
- Shao–Shparlinski–Wijaya primary Cambridge article, DOI `10.1017/S0004972725100609`.
- Peiming Deng, *On Kloosterman Sums with Oscillating Coefficients*, primary cached PDF `outputs/G185/sources/deng_1999.pdf`.
- Thomas Wright primary TeX: `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`.

Project inputs read as required: Routes093/094/096/097 and G131/G176/G178/G183; G187/G188 were additionally used as adversarial cross-checks after the independent source reading.

---

## Final status

- Exact Maynard diagonal divisor window: **PROVED** — (1)/(2).
- Exact squarefree complement classification: **PROVED** — (7) and the four anatomy classes.
- Maynard-factorable subsector in `17/33<t<9/17`: **CERTIFIED PARTIAL COVERAGE**.
- Smooth SSW anatomy: **CERTIFIED PARTIAL OFF-ZERO COVERAGE**, not a shell.
- Complete complementary anatomy covered by current Deng/Korolev/SSW/Wright/Yang/Buchstab/symmetry patching: **NO**.
- Robust uncovered anatomy: **doubly balanced squarefree semiprimes**, equation (3).
- Complete-shell off-zero theorem on a nonempty subinterval of the G196 corridor: **NO CERTIFIED INTERVAL**.
- Partial-sector zero-mode deletion: **NOT USED / NOT LEGAL**.
- Goldbach closure: **NO**.
