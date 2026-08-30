# G221 RESULT — exact factor-moving telescoping to cutoff-crossing boundary

Date: 2026-08-30  
Durable child: `goldbach-g221-260830`  
Logical session: `s_34ef05a22ea8cd9b3ce3ed9d`

## Verdict

**`proved_lemma / structural_positive`, with a centered-atom obstruction and no Goldbach closure.**

Let
\[
R=\exp((\log\log(3N))^3)
\]
and
\[
Q_R(y):=\sum_{cd=y\atop c>R}\mu(c)\log d
      =\sum_{c\mid y\atop c>R}\mu(c)\log\frac yc.
\]
Because `mu(c)` vanishes unless `c` is squarefree, all divisor combinatorics below take place on the Boolean divisor lattice of `rad(y)`.

The requested factor-moving cancellation exists exactly. A **single** toggle of a fixed prime `p|rad(y)` does not quite telescope: every internal pair leaves the constant `mu(m) log p`. But a **second** fixed-prime toggle cancels that residual completely. For any two distinct primes `p,q|rad(y)`, one has the exact identity
\[
\boxed{
\begin{aligned}
Q_R(y)
={}&-\sum_{\substack{m\mid \operatorname{rad}(y)/p\\m\le R<pm}}
       \mu(m)\log\frac{y}{pm}\\
&-(\log p)
  \sum_{\substack{n\mid \operatorname{rad}(y)/(pq)\\n\le R<qn}}
       \mu(n).
\end{aligned}}
\tag{G221.1}
\]
Every term on the right is a genuine cutoff crossing: `pm>R` but `m<=R`, or `qn>R` but `n<=R`. No absolute values occur.

Thus the positive-density internal high-divisor anatomy from Route097/G197 is **not an invariant obstruction of the fully recombined one-side coefficient**: after summing all divisor representations of a fixed total product `y`, it is converted exactly into cutoff-crossing boundary incidences. This is the local combinatorial refinement of Route102's global identity `Q_R=Lambda-M_R*Lambda` that G221 asked for.

However, the boundary is not sparse. Macroscopic boundary divisors are uniquely a giant prime times a subpower cofactor, and `R`-rough composite total products already have `Q_R(y)=-log y`. Current Maynard/Yang/Möbius-BV/Route082 inputs do not bound the resulting full additive boundary convolution at the required scale.

For the Route086 coefficient
\[
G_N(1)=\mathfrak S(N),\qquad G_N(d)=\log d\ (d>1),
\]
one has exactly
\[
Q_R^G(y)=Q_R(y)+\mathfrak S(N)\mu(y)1_{y>R}.
\tag{G221.2}
\]
The log part is fully boundaryized by (G221.1). The `d=1` atom is different: a canonical Buchstab stopping rule puts it on a unique cutoff-crossing boundary, but its remaining rough cofactor still carries Möbius parity. Thus the **whole centered coefficient is boundary-supported but not parity-free**.

Goldbach remains open.

---

## 1. One-toggle identity and why one involution is insufficient

Put
\[
D=\operatorname{rad}(y).
\]
Fix a prime `p|D`. Every squarefree divisor `c|D` belongs to exactly one pair
\[
m,\quad pm,
\qquad m\mid D/p,\quad p\nmid m.
\]
If `m>R`, then both members are in the high-divisor range, and their contribution is
\[
\begin{aligned}
&\mu(m)\log\frac ym+\mu(pm)\log\frac{y}{pm}\\
&=\mu(m)\left(\log\frac ym-\log\frac{y}{pm}\right)
=\mu(m)\log p.
\end{aligned}
\tag{G221.3}
\]
If `m<=R<pm`, only the `pm` member survives and contributes
\[
-\mu(m)\log\frac{y}{pm}.
\]
Therefore
\[
\boxed{
Q_R(y)=
-\sum_{\substack{m\mid D/p\\m\le R<pm}}
 \mu(m)\log\frac{y}{pm}
+(\log p)\sum_{\substack{m\mid D/p\\m>R}}\mu(m).
}
\tag{G221.4}
\]

This already answers one hostile point in the task: **the naive one-prime involution does not cancel the internal high-high lattice.** The logarithm has nonzero first discrete derivative `log p`, so each internal edge leaves a constant Möbius tail.

The good news is that this tail has lost its logarithmic dependence, so its next discrete derivative is zero.

---

## 2. Second toggle: exact depth-two telescoping

Assume `omega(y)>=2` and fix a second prime `q|D/p`. In the residual sum in (G221.4), pair `n` with `qn` on the `p`-free face. If `n>R`, then both are high and
\[
\mu(n)+\mu(qn)=0.
\]
If `n<=R<qn`, only `qn` survives and contributes `-mu(n)`. Hence
\[
\boxed{
\sum_{\substack{m\mid D/p\\m>R}}\mu(m)
=-\sum_{\substack{n\mid D/(pq)\\n\le R<qn}}\mu(n).
}
\tag{G221.5}
\]
Substituting this into (G221.4) proves (G221.1).

Conceptually, `log(y/c)` is a degree-one function on the prime-subset cube: toggling `p` gives the constant `log p`, and a second independent toggle kills that constant. This is why two fixed toggles, rather than one, are the exact combinatorial depth.

### The `omega(y)=1` case

If `y=p^e`, then the only possible nontrivial squarefree divisor is `p`. Directly,
\[
\boxed{
Q_R(p^e)=
\begin{cases}
0,&p\le R,\\
-(e-1)\log p,&p>R.
\end{cases}}
\tag{G221.6}
\]
So prime powers are an explicit exceptional collar, not an ambiguity in the telescoping.

---

## 3. Canonical disjoint choices and no double counting

Formula (G221.1) is exact for **every fixed ordered pair** of distinct prime divisors `(p,q)` of `y`. Therefore one can make it canonical without any partition weights:

- largest-prime version: `p=P^+(y)`, `q=` second-largest distinct prime;
- least-prime version: `p=P^-(y)`, `q=` second-smallest distinct prime.

With either choice, the first stage is a true involution on the full Boolean divisor lattice and the second stage is a true involution on the residual `p`-free face. No divisor is assigned to two edges at the same stage. This is cleaner than a dynamic rule “remove `P^+(c)` from each current `c`”, which creates a branching parent graph and then requires explicit multiplicity compensation.

The two canonical orientations expose different analytic anatomy:

- largest-first isolates the giant-prime/subpower-cofactor boundary directly;
- least-first gives a useful exact trichotomy in Section 6 below.

---

## 4. Exact multiplicity formula when all movable primes are retained

For a squarefree high divisor `c|D`, define its cutoff-crossing multiplicity
\[
\kappa_R(c):=
\#\{r\mid c:\ r\text{ prime and }c/r\le R\},
\tag{G221.7}
\]
and the boundary
\[
\partial_R(y):=
\{c\mid D:c>R,\ \kappa_R(c)>0\}.
\]

Averaging (G221.1) over all ordered pairs of distinct primes of `D` gives a symmetric exact formula. If `k=omega(y)>=2`, then
\[
\boxed{
Q_R(y)=\frac1k
\sum_{c\in\partial_R(y)}
\mu(c)\kappa_R(c)
\left(
\log\frac yc+
\frac1{k-1}\log\frac{D}{c}
\right).
}
\tag{G221.8}
\]
If `y` is squarefree, `D=y`, so this simplifies to
\[
\boxed{
Q_R(y)=\frac1{k-1}
\sum_{c\in\partial_R(y)}
\mu(c)\kappa_R(c)\log\frac yc.
}
\tag{G221.9}
\]

Thus there is no hidden double-counting problem: either use a fixed two-stage involution, or keep every crossing and divide by the exact multiplicity in (G221.8).

### Proof of the averaged coefficient

The first sum of (G221.1), averaged over ordered `(p,q)`, contributes
\[
\frac1k\sum_{c\in\partial_R(y)}
\mu(c)\kappa_R(c)\log(y/c).
\]
For the second sum, a boundary `c=qn` is counted once for each crossing prime `q|c` and once for each first prime `p|D/c`; summing `log p` over those choices gives `log(D/c)`. The factor `1/(k(k-1))` from the ordered average gives exactly the second term of (G221.8).

---

## 5. Boundary anatomy: giant prime times subpower cofactor

Every boundary incidence is exactly
\[
c=rm,\qquad m\le R<rm,\qquad r\text{ prime},
\tag{G221.10}
\]
with `c` squarefree. Thus the high Möbius divisor itself has no prime powers: prime powers can occur only in the total product `y` or its dense complementary factor.

There is a sharp multiplicity lemma.

### Lemma
If `kappa_R(c)>=2`, then
\[
\boxed{c\le R^2.}
\tag{G221.11}
\]

### Proof
Take two distinct crossing primes `r_1,r_2|c`. From `c/r_i<=R`,
\[
r_i\ge c/R.
\]
Since `r_1r_2|c`,
\[
c\ge r_1r_2\ge c^2/R^2,
\]
so `c<=R^2`.

Consequently, whenever `c>R^2`, the crossing prime is unique. It must be `P^+(c)`: if a larger prime divisor existed, removing that larger prime would produce an even smaller quotient and would give a second crossing. Hence
\[
\boxed{
c>R^2,\ c\in\partial_R(y)
\Longrightarrow
c=P^+(c)m,\quad m\le R,
}
\tag{G221.12}
\]
with no multiplicity at all.

In any fixed-power shell `c=N^{t+o(1)}`, `t>0`, one has `R=N^{o(1)}`, so (G221.12) says
\[
P^+(c)=N^{t-o(1)},\qquad m=N^{o(1)}.
\]
Thus every macroscopic cutoff crossing is exactly a **giant prime times subpower cofactor**. Multiple movable primes are confined to the subpower collar
\[
R<c\le R^2.
\]

This is the exact boundary classification requested in G221.

---

## 6. Exact least-prime trichotomy and explicit collars

The least-prime orientation makes the remaining coefficient very concrete.

Assume `omega(y)>=2`, and let `p_1<p_2` be the two smallest distinct prime factors.

### 6.1 No small prime: `p_1>R`

Then the only squarefree divisor `<=R` is `1`. Since `mu*log=Lambda` and `Lambda(y)=0` for an integer with at least two distinct prime factors,
\[
\boxed{Q_R(y)=-\log y.}
\tag{G221.13}
\]
Thus the fully `R`-rough composite branch is **not small** after parity cancellation; it becomes a deterministic logarithmic coefficient.

### 6.2 Exactly one distinct small prime: `p_1<=R<p_2`

The only squarefree divisors `<=R` are `1,p_1`, so
\[
\boxed{Q_R(y)=-\log p_1.}
\tag{G221.14}
\]
Again the Möbius oscillation has disappeared rather than produced a small coefficient.

### 6.3 At least two distinct small primes: `p_2<=R`

Apply (G221.1) with `p=p_1,q=p_2`. Every first-stage boundary divisor is `p_1m<=R^2`; every second-stage boundary divisor is `p_2n<=R^2`. Hence
\[
\boxed{
Q_R(y)\text{ is represented entirely by crossing divisors }c\le R^2.
}
\tag{G221.15}
\]
This does not by itself say the contribution is negligible, but it moves this whole branch into the subpower-modulus regime.

### 6.4 Giant prime with a complete low radical

A useful strengthening of Route102's simple collar is the following. Suppose
\[
y=p^e s,\qquad p>R,\quad (p,s)=1,\quad \operatorname{rad}(s)\le R.
\]
Then every high squarefree divisor must contain `p`, and direct summation gives
\[
\boxed{
Q_R(p^e s)=
\begin{cases}
-(e-1)\log p,&s=1,\\
-\Lambda(s),&s>1.
\end{cases}}
\tag{G221.16}
\]
Therefore a giant prime times a low-radical cofactor with at least two distinct prime factors is annihilated exactly; only a prime-power low cofactor survives, with weight `-log ell`.

This formulation uses `rad(s)<=R`, which can be strictly more general than `s<=R`.

---

## 7. Consequence for the Route100 ordinary strict high-high packet

Route102 already gives
\[
\mathcal H_R^{(0)}(N)
=\sum_{x+y=N}Q_R(x)Q_R(y).
\tag{G221.17}
\]
Substituting (G221.1) on each side yields an exact **double cutoff-crossing boundary convolution**. Thus every internal high-divisor parity cell, including the positive-density non-Maynard anatomy of G197, cancels before the final analytic estimate.

This is real structural progress: a modulus such as
\[
a=p m,\qquad m=N^{s+o(1)},\quad s>0,
\]
which was a positive-density obstruction when treated as an isolated high-modulus anatomy, does not survive as an independent coefficient after the complete divisor representations of the fixed product `x=ab` are recombined. Its signed contribution is redistributed to the boundary (G221.10).

But (G221.13) shows the important no-free-lunch fact: boundaryization is not sparsification. The boundary includes giant prime incidences for every `R`-rough composite total product, and those coefficients can be of size `asymp log N`.

---

## 8. Route086 centered atom: exact boundary support, residual parity obstruction

Define
\[
Q_R^G(y):=
\sum_{cd=y\atop c>R}\mu(c)G_N(d).
\]
Because the only difference between `G_N` and `log` is at `d=1`,
\[
\boxed{
Q_R^G(y)=Q_R(y)+\mathfrak S(N)\mu(y)1_{y>R}.
}
\tag{G221.18}
\]
The first term is completely boundaryized by Sections 1–6. The second is supported only on squarefree `y` and is a top-corner atom of the divisor cube. It does not have the degree-one two-toggle property of `log(y/c)`.

There is nevertheless a canonical **disjoint Buchstab stopping representation**. For squarefree `y>R`, write its distinct primes increasingly
\[
p_1<p_2<\cdots<p_k
\]
and choose the unique minimal `j` such that
\[
c_*:=p_1\cdots p_j>R,\qquad c_*/p_j\le R.
\tag{G221.19}
\]
Put
\[
h:=y/c_*.
\]
Then
\[
\boxed{
\mu(y)=\mu(c_*)\mu(h)=(-1)^j\mu(h),
\qquad P^-(h)>p_j.
}
\tag{G221.20}
\]
Thus every centered atom is assigned exactly once to a cutoff crossing `c_*`, with no double counting.

There are two exact stopping anatomies:

1. If `p_j<=R`, then `c_*<=R^2` and the residual factor `h` is `p_j`-rough with a cutoff no larger than `R`.
2. If `p_j>R`, then necessarily `j=1`; the original `y` is already `R`-rough and the crossing is the giant prime `c_*=p_1>R`.

The crucial distinction from the ordinary logarithmic part is that (G221.20) still contains `mu(h)`. A Buchstab ordering localizes the centered parity to a unique boundary but **does not annihilate it**. Hence there is no honest claim that the whole `Q_R^G` becomes a nonoscillating boundary weight.

In Route102 notation this is exactly the surviving centered term
\[
\mathfrak S(N)\mathcal E_R(N)
=\mathfrak S(N)\sum_{x+y=N}Q_R(x)\mu(y)1_{y>R}.
\]
G221 sharpens its combinatorial support but does not estimate it.

---

## 9. Test against Maynard

Maynard's primary `prpstn:Zhang` in
`outputs/G127/sources/maynard_III/Uniform.tex`
(SHA-256 `E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`)
requires, in Route097's symmetric mapping, a factor divisor in the fixed-power window
\[
N^{2t-1+\varepsilon}<r<
N^{(4-7t)/5-2\varepsilon}
\tag{G221.21}
\]
for `17/33<t<9/17`.

A macroscopic G221 boundary modulus is
\[
c=p m\asymp N^t,\qquad m\le R=N^{o(1)},\qquad p=N^{t-o(1)}.
\]
Every divisor not containing `p` has exponent `o(1)`, below the lower endpoint `2t-1>0`; every divisor containing `p` has exponent `t-o(1)`, above the upper endpoint. Therefore
\[
\boxed{
\text{the macroscopic G221 boundary is precisely non-Maynard-factorable in the first corridor.}
}
\tag{G221.22}
\]
This is not a contradiction with Route097. G221 has removed the positive-density **internal** complement, but it has compressed it to a terminal giant-prime boundary class that Maynard still does not cover as a modulus family.

Exposing the giant prime as a prime variable can help only if the opposite modulus retains a legal factorization. Boundaryizing both sides leaves prime-times-subpower moduli on both sides, so the current Maynard theorem does not cover the complete double-boundary packet.

---

## 10. Test against Yang 2026

Yang's primary source
`outputs/G191/sources/recent2.tex`
(SHA-256 `9BB792063F09F3537455C657E1D8BBDF909D3B1DAC479ECD71BE6ACD09B5C86A`)
defines a level-`Q` weight to be well-factorable only if it factors for **every** split `Q=Q_1Q_2`. Theorem 1.2 also requires
\[
0<\theta<\nu-\varepsilon
\]
and is stated with an implied constant depending on the fixed residue parameter.

For a macroscopic boundary modulus `c=pm`, `m=N^{o(1)}`:

- putting the giant prime `p` into Yang's unrestricted divisor-bounded modulus slot recreates G191's length obstruction `theta=t>nu=1-t` in the symmetric strict-high-high region `t>1/2`;
- putting only the subpower `m` there leaves the prime shell `p~N^t` in the well-factorable slot. In the natural `nu=1-t` range, the level has exponent `1/4+nu=5/4-t`, and a balanced split has factor size exponent `(5/4-t)/2`. Since `t>5/12`, every such prime is larger than the balanced factor support and every legal well-factorable sequence vanishes on it;
- the growing Goldbach residue issue recorded by G191 remains in the natural congruence mapping.

Therefore
\[
\boxed{\text{Yang 2026 does not absorb the giant-prime G221 boundary packet.}}
\tag{G221.23}
\]
The exact factor-moving identity changes the arithmetic support but does not manufacture Yang well-factorability.

---

## 11. Test against Möbius Bombieri–Vinogradov

Murty–Vatwani, Proposition 3, quoting Siebert–Wolke, states directly that for every fixed `A` there is `B=B(A)` with
\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{z\le x}
\left|
\sum_{n\le z\atop n\equiv a\pmod q}\mu(n)
\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{G221.24}
\]
Primary cached PDF:
`literature/murty_vatwani_chowla.pdf`, SHA-256
`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

All multiple-crossing G221 boundary moduli satisfy
\[
c\le R^2=N^{o(1)}
\]
and therefore lie far inside the Möbius-BV modulus range. More generally, the least-prime branch with two small distinct primes is represented entirely by moduli `<=R^2`.

So Möbius-BV is a **genuine theorem interface for the subpower boundary collar at the progression-discrepancy level**. It does not by itself prove that collar negligible: principal terms still have to be recombined legally as in Routes083/100, and the full strict-high-high object has a simultaneous opposite `Q_R`/prime structure. Nor does Möbius-BV address the macroscopic giant-prime boundary in (G221.12).

Thus the classification is partial-positive, not closure.

---

## 12. Test against Route082 rough-Möbius Davenport

Route082 proves arbitrary fixed logarithmic linear-phase saving for
\[
a_z(n)=\mu(n)1_{P^-(n)>z}
\]
uniformly for `z<=R` on macroscopic `n`-ranges.

G221 gives two different interactions with it.

### Ordinary `Q_R`: mostly no direct gain

On the fully `R`-rough composite branch,
\[
Q_R(y)=-\log y,
\]
and on the exactly-one-small-prime branch,
\[
Q_R(y)=-\log p_1.
\]
The Möbius sign has already cancelled. Route082 therefore has nothing left to exploit in these ordinary coefficients.

### Centered atom: a real but incomplete match

In the Buchstab stopping representation (G221.20), if the crossing prime `p_j<=R`, then the residual `h` is `p_j`-rough and its coefficient is `mu(h)`. For each fixed stopping datum, this is precisely the type of one-variable rough-Möbius coefficient Route082 controls on macroscopic `h`-ranges. If the whole `y` is `R`-rough, the unpartitioned centered coefficient `mu(y)1_{P^-(y)>R}` is directly the Route082 sequence.

But there are two unresolved aggregation issues:

1. the small stopping boundary `c_*` ranges through a subpower family up to `R^2`; one cannot sum `R^2` separate Davenport bounds by triangle and absorb that by a fixed logarithmic saving;
2. Route082 itself already warns that one-variable linear-phase cancellation does not control the simultaneous reflected prime/`Q_R` correlation in the Goldbach convolution.

Therefore Route082 is a valid local input for the centered boundary parity, not an estimate of the complete centered strict-high-high packet.

---

## 13. Relation to Routes083, 101, 102 and G214/G215

### Route083
The telescoping is legal precisely because it is performed **after fixing the total product `y=cd` and restoring the complete divisor hyperbola**. It does not estimate an isolated dyadic `c` anatomy. This is exactly Route083's required order of operations.

### Route101
The `>>N` absolute negative-parity family is not contradicted. Its positive and negative divisor representations cancel inside `Q_R` before (G221.17) is formed. G221 gives the explicit local combinatorial mechanism behind that cancellation.

### Route102
Route102 proved globally
\[
Q_R=\Lambda-M_R*\Lambda,
\qquad
M_R(m)=\sum_{d\mid m,d\le R}\mu(d).
\]
G221 is a sharper local description of the same truncation phenomenon: the two-toggle identity writes `Q_R(y)` itself as a sum over exact threshold-crossing edges. Route102 is better for prime-convolution algebra; G221 is better for support anatomy and multiplicity.

### G214/G215 scope warning
A giant prime factor of the original Möbius modulus `a` cannot be moved to the dense `b` slot **cellwise** while preserving a fixed dyadic box; that was the central danger in G215. G221 avoids it by first passing to `y=ab` (or `y=cd`) and summing every divisor representation of that fixed product. Therefore (G221.1) is not permission to replace `mu(a)log b` by a prime coefficient inside an arbitrarily localized modulus cell.

---

## 14. Finite adversarial checks

Two independent finite diagnostics were run.

1. Direct floating evaluation of `Q_R(y)` versus the canonical largest/second-largest two-toggle boundary formula for every
\[
2\le y\le400,\qquad1\le R<40
\]
(15,561 pairs) found **0 mismatches**.

2. To remove floating-point ambiguity, both sides were expanded in the formal basis of prime logarithms and the integer coefficient of every `log p` was compared for every
\[
2\le y<1200,\qquad1\le R<80.
\]
This checked **94,642** `(y,R)` pairs and found **0 mismatches**.

A separate symmetric-multiplicity check of (G221.8) for `y<800`, `R<60` checked 47,082 pairs with **0 mismatches**.

These computations are diagnostic only; the proofs are the exact divisor-pairing arguments above.

---

## 15. Final classification

- One-prime internal pairing leaves `log p` Möbius tail: **PROVED**.
- Two fixed-prime toggles reduce `Q_R(y)` exactly to cutoff crossings: **PROVED**, equation (G221.1).
- Canonical largest/second-largest or least/second-least ordering avoids double counting: **PROVED**.
- Symmetric all-crossings formula with exact multiplicity `kappa_R(c)`: **PROVED**, (G221.8).
- Two or more crossing primes imply `c<=R^2`: **PROVED**.
- Every macroscopic crossing is uniquely giant-prime times subpower cofactor: **PROVED**.
- Prime-power and giant-prime/low-radical collars: **PROVED**, (G221.6)/(G221.16).
- Fully `R`-rough composite coefficient `Q_R(y)=-log y`: **PROVED**, showing boundaryization is not sparsification.
- Ordinary Route100 strict high-high log-log packet reduces to a double cutoff-crossing boundary convolution: **EXACT / PROVED**.
- Route086 `d=1` centered atom can be assigned uniquely to a Buchstab cutoff crossing: **PROVED**.
- Centered atom loses all Möbius parity after that assignment: **FALSE**; residual `mu(h)` remains.
- Maynard covers the macroscopic giant-prime boundary in the first post-BC corridor: **NO** under the current factorability theorem.
- Yang 2026 covers that boundary: **NO** under the printed well-factorability/length/fixed-residue interfaces.
- Möbius-BV covers the `<=R^2` boundary modulus range at discrepancy level: **YES**, but not the complete double convolution.
- Route082 applies to rough Möbius residuals in centered stopping branches: **PARTIAL YES**, aggregation/simultaneous-correlation gap remains.
- Full `H_R` bound of the strength needed for Goldbach: **OPEN**.
- Goldbach conjecture: **OPEN**.

## Bottom line

G221 obtains the requested exact combinatorial telescoping for the ordinary truncated coefficient. The correct mechanism is not a one-edge involution but a **two-toggle cubical telescoping**. It removes all internal high-divisor parity oscillation and leaves only cutoff-crossing terms; multiplicities are explicit, and macroscopic crossings are canonically unique giant-prime/subpower objects.

This materially changes the anatomy of the Route100 tail: the positive-density nonfactorable **internal modulus family is algebraically compressed away before absolute values**. The surviving boundary, however, remains analytically hard and can carry large deterministic coefficients. The Route086 centered `d=1` atom adds a separate rough-Möbius boundary term whose parity is not killed by the logarithmic telescoping. Current Maynard, Yang, Möbius-BV and Route082 inputs give partial interfaces but no complete estimate of the resulting boundary convolution.
