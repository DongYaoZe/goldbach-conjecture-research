# G255 RESULT — complementary-k attack on the selector-retained q=1 core

Date: 2026-08-30  
Durable child: `goldbach-g255-260830`  
Logical session: `s_7d5b2d9dfa1af1b903dc33d7`

## Verdict

**No new fixed-power `k` deletion was obtained. A precise no-free-lunch barrier was obtained instead. Goldbach remains OPEN.**

Let
\[
L=\log(3N),\qquad R=\exp((\log\log(3N))^3),
\qquad D_0=N^{1/2}L^{-B_0}.
\]
On the exact common additive-share coordinate, the selector-retained part of the `q=1` survivor is
\[
\boxed{
T_{\rm ret}(N)=
\sum_{\substack{dk+y=N\\d>D_0\\s_R(y)\le R}}
\mu(d)\mu(y)\log k.
}
\tag{G255.1}
\]
Since `log 1=0`,
\[
2\le k<N/D_0<N^{1/2}L^{B_0}.
\tag{G255.2}
\]

The main conclusion is somewhat paradoxical but sharp:

> **For every fixed `theta<1/2`, the range `k<=N^theta` is already geometrically inside the classical Möbius-BV modulus range after the selector is factorized exactly. The reason it cannot be deleted by the audited Möbius-BV machinery is not modulus size; it is the surviving second Möbius sign in the quotient.**

Neither beta-sieving the selector, nor Fouvry--Radziwiłł/Wright unbalanced-convolution theorems, nor the checked averaged-Chowla results remove that quotient sign.  The exact retained slice `k=2`, `s_R(y)=2` reduces to an R-rough fixed-target additive two-Möbius correlation and supplies a hostile diagnostic.

---

## 1. Exact dyadic selector decomposition

Write `k~K` for a dyadic block.  Every nonzero term in (G255.1) has squarefree `y`, hence there is a unique factorization
\[
y=s u,\qquad
s=s_R(y)\le R,\qquad P^-(u)>R,\qquad(s,u)=1,
\]
with
\[
\mu(y)=\mu(s)\mu(u).
\]
Therefore
\[
\boxed{
T_K=
\sum_{s\le R}\mu(s)
\sum_{k\sim K}(\log k)
\sum_{\substack{d>D_0,\ u\ge1\\kd+su=N\\P^-(u)>R}}
\mu(d)\mu(u).
}
\tag{G255.3}
\]
This keeps the selector before Cauchy or any divisor switch.

Fix `(s,k)` and put `g=(s,k)`.  If `g\nmid N` the cell is empty.  If `g|N`, then
\[
\frac{s}{g}u\equiv \frac Ng\pmod{k/g},
\]
so the **actual progression modulus** for `u` is
\[
\boxed{A_{s,k}=\frac{k}{(k,s)}.}
\tag{G255.4}
\]
The natural ambient length is at most `X_s=N/s`.

Now let
\[
K=N^\kappa,\qquad \kappa<\frac12
\]
be fixed away from `1/2`.  Since `s<=R=N^{o(1)}`,
\[
A_{s,k}\le N^\kappa
\ll \frac{(N/s)^{1/2}}{L^C}
\tag{G255.5}
\]
for every fixed `C`, once `N` is sufficiently large.  Thus **every fixed-power short-`k` block below square root passes the raw modulus-size gate for Murty--Vatwani/Siebert--Wolke**.

This is the positive structural observation of G255.

---

## 2. Why Möbius BV still cannot delete it

Solving the same equation for `d` gives
\[
d=\frac{N-su}{k}.
\]
Hence the progression sum in (G255.3) is not
\[
\sum_{u\equiv a\, (A_{s,k})}\mu(u),
\]
but rather
\[
\boxed{
\sum_{u\equiv a\, (A_{s,k})}
\mu(u)
\mu\!\left(\frac{N-su}{k}\right)
1_{P^-(u)>R},
}
\tag{G255.6}
\]
with the inherited interval constraints.

Murty--Vatwani Proposition 3, citing Siebert--Wolke, is maximal in the endpoint and over all residue classes, but it controls **one Möbius sequence in an arithmetic progression**.  The second factor in (G255.6) is an oscillatory quotient depending on `u`; it is not a bounded-variation weight to which Abel summation applies.

Taking `|mu((N-su)/k)|<=1` destroys precisely the two-sign cancellation and leaves a squarefree/rough count.  Therefore the fact that (G255.5) lies below the BV threshold does not yield a bound for (G255.6).

This identifies the obstruction more sharply than “`k` is too large”: **the short `k` geometry is already good; the coefficient class is wrong for one-sign BV.**

---

## 3. Expanding the selector does not supply a hidden retained-share cancellation

Route118 gives
\[
\nu_R=c_R*\mu,
\qquad
c_R(q)=1_{P^+(q)\le R}
\sum_{\substack{s\mid q\\s\le R}}\mu(s).
\]
Route121 proves that on every retained share
\[
s_R(y)\le R,
\]
no nonzero `q>1` in the correction support can divide `y`.  Therefore, coefficientwise on the common share,
\[
\boxed{
\sum_{q\mid y}c_R(q)\mu(y/q)=\mu(y),
\qquad s_R(y)\le R,
}
\tag{G255.7}
\]
and the contribution is literally the isolated `q=1` atom.

Consequently the selector's `q>R` band cannot be invoked as a same-share gcd reservoir to remove (G255.6).  Its role is to cancel selector-excluded shares globally.  A successful theorem may still exploit a single nonlocal global aggregate, but a selector expansion followed by ordinary localization does not create a new retained-share cancellation variable.

---

## 4. Proper-divisor switching only moves the two-sign boundary

For `d>1`, exactly
\[
\mu(d)=-\sum_{rt=d,\ t\ge2}\mu(r).
\]
Substituting in (G255.3) gives
\[
\boxed{
T_K=-\sum_{s\le R}\mu(s)
\sum_{k\sim K}(\log k)
\sum_r\mu(r)
\sum_{\substack{t\ge2,u\\krt+su=N\\rt>D_0\\P^-(u)>R}}
\mu(u).
}
\tag{G255.8}
\]
For fixed `(s,k,r)`, varying `t` makes `u` lie in one residue class modulo
\[
\boxed{
A_{s,k,r}=\frac{kr}{(kr,s)}.
}
\tag{G255.9}
\]
Since `(kr,s)<=s<=R=N^{o(1)}`, the selector gcd can improve the naked modulus `kr` only by a **subpower** factor on this exact retained coordinate.  Thus this switch cannot by itself create a new fixed exponent below the already familiar square-root Type-I boundary.

One may further use the exact rough-Möbius identity from G236,
\[
\mu(u)1_{P^-(u)>R}=(h_R*\mu)(u),
\qquad h_R(h)=1_{P^+(h)\le R}.
\]
After fixing `h`, the actual modulus becomes `kr/(kr,sh)`.  This is useful for legal global completion arguments, but it does not remove the same-share `h=1` atom.  A theorem uniform under ordinary smooth-`h` localization would still have to control that atom.

Hence the divisor switch reproduces the known one-sided Type-I philosophy of Route117; with the selector kept exactly, G255 finds no new fixed-power deletion arising solely from `k` being short.

---

## 5. Beta sieve preserves the hard sign

G236 established that, because
\[
\frac{\log D}{\log R}\to\infty,
\]
a fixed-beta sieve can approximate the **unsigned** rough indicator `1_{P^-(u)>R}` with an exponentially small absolute error.  This use is legitimate even next to signed coefficients.

Applying that mechanism to (G255.6) replaces the rough indicator by divisor weights in the main term, but leaves
\[
\mu(u)
\mu\!\left(\frac{N-su}{k}\right)
\tag{G255.10}
\]
untouched.  The sieve therefore solves the support bookkeeping, not the affine Chowla correlation.

Trying instead to sieve away the Möbius parity information runs into the usual linear-sieve endpoint: the lower sieve function satisfies `f(s)=0` for `s<=2`.  No audited beta/linear-sieve theorem gives a two-sided approximation to the Möbius **sign** which could be inserted into (G255.10).

So beta sieve gives **no `k<=N^theta` deletion** here.

---

## 6. Exact hostile diagnostic: k=2 and s_R(y)=2

Let `N=2M`.  Restrict (G255.1) to
\[
k=2,\qquad s_R(y)=2.
\]
Then uniquely
\[
y=2u,\qquad P^-(u)>R,
\]
and, since `u` is odd,
\[
\mu(2u)=-\mu(u).
\]
The equation `2d+2u=2M` is `d+u=M`.  Hence this exact retained-selector cell is
\[
\boxed{
T_{2,s=2}(2M)
=-(\log2)
\sum_{\substack{D_0<d<M\\P^-(M-d)>R}}
\mu(d)\mu(M-d).
}
\tag{G255.11}
\]
This is a fixed-target additive two-Möbius correlation, with an R-rough restriction on one variable.

The restriction is not a loophole: beta-sieving it still leaves the two signs.  No audited theorem gives the every-target power-log saving required for (G255.11).

This is a **no-free-lunch diagnostic, not a lower bound**.  It does not rule out cancellation between different `k` values in the one full aggregate.  It does rule out any claimed solution that is robust under localization to fixed `k` and retained selector classes without supplying a new theorem of affine-Chowla strength.

---

## 7. Modern unbalanced-convolution results average the wrong object

For a dyadic `K`, define the truncated divisor coefficient
\[
F_K(x)=\sum_{\substack{kd=x\\k\sim K}}
\mu(d)\log k
\tag{G255.12}
\]
(with the inherited `d>D_0` cutoff understood).  Ignoring that harmless truncation for the theorem-interface discussion, `F_K` is an unbalanced multiplicative convolution of a long Möbius sequence with a short logarithmic sequence.

This makes Fouvry--Radziwiłł and Wright look promising.  Their theorems, however, control outer-modulus averages of discrepancies of the form
\[
\sum_{mn\equiv a\pmod q}\alpha_m\beta_n
-	ext{expected AP main term},
\tag{G255.13}
\]
with one factor satisfying a Siegel--Walfisz condition.  Wright's 2026 refinement improves the permitted short-factor ranges and some modulus exponents, but retains this AP-discrepancy geometry.

G255 instead needs
\[
\sum_xF_K(x)\nu_R(N-x).
\tag{G255.14}
\]
Expanding the selector exactly gives
\[
\boxed{
\sum_q c_R(q)
\sum_m\mu(m)F_K(N-qm).
}
\tag{G255.15}
\]
The quotient sign `mu(m)` remains coupled to the fixed target.  At `q=1` there is no outer AP modulus at all.  Thus a strong level of distribution for the multiplicative convolution `F_K` does **not** imply cancellation in (G255.14)--(G255.15).

Accordingly, neither the Fouvry--Radziwiłł ranges nor Wright's improved `2026` ranges delete any fixed-power `k` corridor in the present problem.

---

## 8. Known averaged Chowla theorems do not average the slope k

Matomäki--Radziwiłł--Tao prove cancellation after averaging **additive shifts**, schematically
\[
\sum_{h\le H}
\left|\sum_{n\le X}\mu(n)\mu(n+h)\right|=o(HX).
\tag{G255.16}
\]
Their Elliott-on-average theorem likewise keeps the linear coefficients fixed while averaging additive translations.

Frantzikinakis' polynomial extension averages polynomial **shifts of a base variable**.  It does not turn
\[
\mu(d)\mu(N-kd)
\tag{G255.17}
\]
into an averaged shift correlation: varying `k` changes the slope, the expression is bilinear in `(d,k)`, and the intercept is the every-target parameter `N`.

Therefore no checked current theorem supplies an estimate of the needed form
\[
\sum_{k\sim K}(\log k)
\sum_d\mu(d)\nu_R(N-kd)
=o(N/L)
\tag{G255.18}
\]
for a growing `K` range while preserving every fixed even target `N`.

A future result could in principle be genuinely nonlocal in `k` and prove (G255.18) without controlling any single `k`.  G255 does **not** prove such cancellation impossible.  It only records that the standard localization-stable and currently audited theorem interfaces do not provide it.

---

## 9. Exact remaining exponent/length region

For a dyadic block
\[
K=N^\kappa,
\]
the inherited large-`d` geometry is
\[
\boxed{
0\le\kappa\le\frac12+o(1),
\qquad
N^{1/2-o(1)}<d\le N/K=N^{1-\kappa+o(1)}.
}
\tag{G255.19}
\]
In particular, for every fixed `epsilon>0`, the whole fixed-power corridor
\[
\boxed{2\le k\le N^{1/2-\epsilon}}
\tag{G255.20}
\]
remains unresolved by the methods audited here.

Inside (G255.20), the exact selector-factorized modulus `k/(k,s)` is already safely below the Möbius-BV square-root threshold.  Thus **there is no smaller critical exponent `theta<1/2` at which the short-`k` idea suddenly starts working by one-sign BV**.  The missing input is two-sign cancellation, not a better exponent pair in the existing modulus inequality.

The remaining transition strip
\[
N^{1/2-\epsilon}<k<N^{1/2}L^{B_0}
\tag{G255.21}
\]
is likewise open and approaches the original square-root boundary.

---

## 10. Minimal future theorem interface

The genuinely weaker direction left open by G255 is a **single nonlocal average over `k`**, not a family of pointwise or localization-uniform bounds.  A model target is
\[
\boxed{
\sum_{2\le k<N^{1/2}L^{B_0}}
(\log k)
\sum_{\substack{d>D_0\\s_R(N-kd)\le R}}
\mu(d)\mu(N-kd)
=o(N/L),
}
\tag{G255.22}
\]
or a decomposition of (G255.22) into a small number of broad `k` aggregates which cannot isolate fixed `k` atoms.

Any theorem that is uniform under arbitrary dyadic refinement down to bounded `k`, or which first takes absolute values in `k`, forfeits this logical weakening and encounters (G255.11).

This is the most precise theorem-facing formulation found in G255.

---

## Classification

- Exact retained-share representation (G255.1): **PROVED / exact coordinate restriction**.
- Unique `y=su` selector factorization and (G255.3): **PROVED**.
- Actual modulus `k/(k,s)` in (G255.4): **PROVED**.
- For every fixed `theta<1/2`, that modulus lies inside the classical Möbius-BV range uniformly for `k<=N^theta`, `s<=R`: **PROVED asymptotically**.
- Möbius BV therefore bounds the full two-sign sum: **NO**; the quotient factor (G255.6) is outside the theorem interface.
- Selector `q>R` correction cancels the retained `q=1` term at the same share: **NO**, exactly ruled out by Route121.
- Proper-divisor switch removes the second sign outright: **NO**; it moves it to the transformed affine equation (G255.8).
- Selector gcds give a new fixed exponent beyond Route117: **NO**; on the exact retained coordinate they are at most `R=N^{o(1)}`.
- Beta sieve removes the roughness restriction with tiny absolute error: **YES, literature/project-dependent as in G236**.
- Beta sieve thereby controls the remaining two-Möbius sign product: **NO**.
- Fixed `k=2`, `s_R(y)=2` reduction (G255.11): **PROVED / exact**.
- Fouvry--Radziwiłł or Wright unbalanced-convolution theorem directly estimates (G255.14): **NO**; AP-discrepancy versus fixed-target quotient mismatch.
- MRT/Frantzikinakis averaged-Chowla theorem supplies an average over the slope `k`: **NO**; their averaging is over additive/polynomial shifts.
- Some future genuinely nonlocal `k` aggregate may still cancel: **OPEN / not ruled out**.
- Any positive fixed exponent `theta<1/2` deleted by the audited complementary-`k` methods: **NO**.
- Goldbach conjecture: **OPEN**.

## Bottom line

The complementary variable is short, but that fact is already stronger than the modulus-size requirement: for `k<=N^{1/2-epsilon}`, the selector-preserving progression modulus is safely within the Möbius-BV range.  The method stops because the same change of variables exposes a second Möbius sign in the quotient.  The selector cannot cancel that sign on retained shares, beta sieve can only enforce roughness, and current unbalanced-convolution or averaged-Chowla theorems average different variables.

So G255 yields a clean negative certificate: **the short-`k` corridor is not blocked by distribution exponent; it is blocked by fixed-target two-sign structure.**  Any real improvement must introduce a theorem that exploits the full nonlocal average over `k` (and possibly over the selector completion) without being localization-uniform enough to expose the fixed `k=2`, `s=2` atom.  No such audited theorem was found.  Goldbach remains open.
