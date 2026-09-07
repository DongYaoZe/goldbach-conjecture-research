# G1062 RESULT — q=1 as a one-residue fixed-target reflection-BDH problem before Gram lift

Date: 2026-09-01  
Task: `G1062`  
Durable logical session: `s_51802055e98ede043c1b6098`

## Executive verdict

\[
\boxed{\textbf{NEW EXACT ONE-RESIDUE/BDH NORMAL FORM + SHARPER NO-GO; NO FIXED-LOG DELETION PROVED.}}
\]

G1062 does **not** prove the required fixed negative logarithmic saving for the surviving `q=1` H4 channel, does not close H4, and does not prove Goldbach.

It does sharpen G1003's pre-Gram master-parity obstruction in a way that materially improves the theorem interface.  For a fixed `q=1` hard cell, with fixed adversarial target `c` and the exact physical equation

\[
kE+an=c,
\tag{1062.1}
\]

G1003 showed that the only inner arithmetic sign before positivity is `mu(E)mu(n)` and that, along a fixed-`k` fibre, it is one fixed-master reflection sequence.  G1062 changes coordinates from the master coordinate `x=2an` back to the physical `n` coordinate and obtains the exact **single reduced residue-class form**

\[
\boxed{
 n\equiv r_k:=c\bar a\pmod k,
 \qquad (r_k,k)=1,
}
\tag{1062.2}
\]

where `\bar a` is the inverse of `a mod k`.  Define, on the legal positive range `c-an>0`,

\[
\boxed{
F_{a,c}(n):=\lambda(n)\lambda(c-an).
}
\tag{1062.3}
\]

On the exact nonzero Möbius support, where `E=(c-an)/k` and `E,n` are squarefree,

\[
\boxed{
\mu(E)\mu(n)=\lambda(k)F_{a,c}(n).
}
\tag{1062.4}
\]

All squarefree/gcd/target masks, physical one-count, ratio/Fourier/localizer coefficient, kappa/root-number data, and sign chronology remain attached; (1062.4) is only a coordinate identity on that exact support.

Consequently, if `V_{k,n}(tau)` denotes the **actual inherited physical coefficient after transport by** `E=(c-an)/k`, then the fixed-`k` pre-positive packet is exactly

\[
\boxed{
A_k(\tau)=
\lambda(k)
\sum_{\substack{n\asymp Y\\ n\equiv r_k\ (\mathrm{mod}\ k)}}
F_{a,c}(n)V_{k,n}(\tau).
}
\tag{1062.5}
\]

The factor `lambda(k)` is the same gauge already diagnosed by G1003 and is **not** an unused third arithmetic sign.

The master-reflection and one-residue coordinates are exactly equivalent:

\[
\mathscr R_c(2an)
=\lambda(a)F_{a,c}(n),
\tag{1062.6}
\]

so (1062.4) gives G1003's

\[
\mu(E)\mu(n)=\lambda(ak)\mathscr R_c(2an).
\]

The advantage of (1062.5) is theorem-facing: the visible lattice modulus is now the physical `k`, not `2ak`; the subpower factor `a` has moved into the fixed target-dependent sequence `F_{a,c}`.

### Exact Gram/dispersion identity

Expanding the square of (1062.5) introduces two points in the same residue class.  Write

\[
n'=n+kr.
\]

Then automatically

\[
E'=\frac{c-an'}{k}=E-ar,
\tag{1062.7}
\]

and the two affine endpoints satisfy the exact determinant identity

\[
\boxed{
E'n-En'=-cr.
}
\tag{1062.8}
\]

Thus G647/G729's determinant/common-gcd geometry is literally the dispersion/Gram expansion of the one-residue packet (1062.5).  It does not create an additional parity source.  After the later target-gcd/common-gcd peelings, (1062.8) becomes the already certified reduced determinant geometry.

This gives the cleanest current description of the `q=1` obstruction:

> **q=1 one-residue reflection-BDH obstruction.**  Before the Gram lift, the surviving H4 arithmetic is one fixed-adversarial-target binary Liouville reflection sequence `F_{a,c}(n)=lambda(n)lambda(c-an)`, sampled in exactly one reduced residue class modulo each physical `k`, with the actual nonseparable H4 weight.  The later four-sign determinant packet is the dispersion expansion of this same object.

No current audited theorem gives the required fixed-log saving for this uncentered, fixed-target, growing-modulus family.

---

## 1. Frozen exact starting point

The positive project inputs used are frozen/hash-checked results, not sibling G106x work:

- G1003 RESULT SHA-256 `3d81fde729b1ec607333ef25d25f0489e01a879fe8e68a52189f9b7c9e325289`;
- G672 RESULT SHA-256 `60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966`;
- G647 RESULT SHA-256 `0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b`;
- G834 RESULT SHA-256 `48ab1c7801a7caa15163e9402d5e3c1a96621b7551fb22ac5c8e11459eff251b`;
- G729 RESULT SHA-256 `61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370`.

G672/G1003 give, on `q=de=1`,

\[
E=E_1,\quad k=k_2,\quad n=n_2,\quad c=c_2,
\]

and the exact core masks include

\[
(a,c)=(a,k)=(a,E)=1,
\qquad
(k,c)=(E,c)=(n,c)=1.
\tag{1.1}
\]

The two copies of `mu(d)` were already spent upstream and `mu(e)=1`; hence the only inner arithmetic sign is

\[
\mu(E)\mu(n).
\tag{1.2}
\]

The hard balanced scale is

\[
k\asymp K,\qquad E\asymp E_0,\qquad n\asymp Y,
\qquad KE_0\asymp aY\asymp c,
\tag{1.3}
\]

with `a=N^{o(1)}` but not available as a fixed logarithmic loss, and the surviving ratio condition includes

\[
E_0>Y^{1/2}(\log Y)^{-B}.
\tag{1.4}
\]

Thus

\[
K\ll aY^{1/2}(\log Y)^B=Y^{1/2+o(1)},
\qquad
T:=Y/K=Y^{1/2-o(1)}
\tag{1.5}
\]

on the strict hard bulk.  The fixed-`k` fibre is genuinely long.

**Classification:** frozen exact project input.

---

## 2. One-residue reflection lemma

Fix one physical `k`.  Reducing (1062.1) modulo `k` gives

\[
an\equiv c\pmod k.
\]

By `(a,k)=1`, there is exactly one residue

\[
r_k\equiv c\bar a\pmod k.
\]

Moreover `(c,k)=1`, so

\[
(r_k,k)=1.
\]

Conversely, every integer `n` in the transported physical support with `n congruent r_k (mod k)` and `c-an>0` gives the unique integer

\[
E=\frac{c-an}{k}.
\]

Nothing has been averaged, completed, or reassigned.

Now define `F_{a,c}` by (1062.3).  Since `c-an=kE`, complete multiplicativity gives

\[
F_{a,c}(n)
=\lambda(n)\lambda(kE)
=\lambda(k)\lambda(n)\lambda(E).
\]

On nonzero Möbius support `E,n` are squarefree, hence `lambda(E)=mu(E)` and `lambda(n)=mu(n)`.  Multiplying by `lambda(k)` proves (1062.4).

The fixed-target master relation is equally exact:

\[
\begin{aligned}
\mathscr R_c(2an)
&=\lambda(2an)\lambda(2c-2an)\\
&=\lambda(2an)\lambda(2(c-an))\\
&=\lambda(a)\lambda(n)\lambda(c-an)\\
&=\lambda(a)F_{a,c}(n),
\end{aligned}
\]

because `lambda(2)^2=1`.  This proves (1062.6).

**Classification:** `proved_lemma / new exact theorem-interface normal form`.

---

## 3. The exact physical BDH norm before Gram

Transport every inherited selector and smooth factor from `(k,E,n)` to `(k,n)` using `E=(c-an)/k`.  Call the resulting coefficient `V_{k,n}(tau)`; this notation includes the physical squarefree indicators, gcd/target masks, dyadic support, one-count, `log k`, `(k/E)^{i tau}`, the actual `m`-dependent Fourier/localizer factor, and all kappa/root-number/orientation information that survives at this chronology point.

Then the q=1 inner packet is (1062.5).  The natural fixed-`k` count is

\[
T_k\asymp Y/k\asymp Y/K.
\]

Therefore the bare unweighted square has natural aggregate scale

\[
\sum_{k\asymp K}T_k^2
\asymp
K(Y/K)^2
=\frac{Y^2}{K},
\tag{3.1}
\]

which is exactly the G647/G1003 mean-square scale.

This is a Barban--Davenport--Halberstam/dispersion-shaped norm, but crucially it is **uncentered** and the sequence being sampled is the target-dependent nonmultiplicative reflection `F_{a,c}`, not a classical multiplicative function.

Expanding the square proves the Gram identity.  Equality of residues is exactly `k | n'-n`; writing `n'=n+kr` yields (1062.7), and then

\[
\begin{aligned}
E'n-En'
&=(E-ar)n-E(n+kr)\\
&=-r(an+kE)\\
&=-cr,
\end{aligned}
\]

which is (1062.8).

So the determinant `r` is simply the dispersion difference variable of the one-residue BDH norm.

**Classification:** `proved_lemma / new exact pre-Gram-to-Gram bridge`.

---

## 4. Sharp generic large-sieve / positive-norm no-go

The one-residue form might suggest that a standard large sieve or generic BDH inequality should automatically produce a logarithmic gain.  It cannot do so without using arithmetic specific to `F_{a,c}`.

Indeed, replace `F_{a,c}` by the admissible comparison sequence `f(n) identically 1` and suppress smooth weights.  For every reduced selected residue,

\[
N_k:=\#\{Y<n\le 2Y:n\equiv r_k\pmod k\}
=\frac{Y}{k}+O(1).
\]

Hence

\[
\sum_{k\asymp K}N_k^2
=
Y^2\sum_{k\asymp K}\frac1{k^2}
+O\!\left(Y\sum_{k\asymp K}\frac1k+K\right).
\]

Using (1.5), the error is lower order and therefore

\[
\boxed{
\sum_{k\asymp K}N_k^2\asymp \frac{Y^2}{K}.
}
\tag{4.1}
\]

Thus any argument that only knows `|F|<=1`, orthogonality of residue classes, or a positive `ell^2`/large-sieve norm is saturated at exactly the natural H4 scale.  A negative logarithm must come from genuine arithmetic cancellation in the fixed-target reflection sequence or from a signed/centered feature of the true physical kernel before positivity.

This is a method no-go, **not** a statement that the actual Liouville sequence saturates (4.1).

**Classification:** `proved_lemma / exact comparison no-go`.

---

## 5. Why ordinary multiplicative BV/BDH does not attach

The new form removes one superficial difficulty but exposes the remaining one cleanly.

The sequence

\[
F_{a,c}(n)=\lambda(n)\lambda(c-an)
\]

is not multiplicative in `n`; it depends on the fixed adversarial target `c`.  Therefore classical Bombieri--Vinogradov/Barban--Davenport--Halberstam theorems for one multiplicative function in arithmetic progressions do not apply to (1062.5).

One may insert character orthogonality because `(r_k,k)=1` and the physical support has `(n,k)=1`.  This transforms the selected residue into twisted sums whose arithmetic core is of the shape

\[
\sum_n \lambda(n)\lambda(c-an)\chi(n)\,W(n).
\tag{5.1}
\]

Here `lambda(n)chi(n)` is multiplicative, but the second form has fixed macroscopic intercept `c\asymp aY`; moreover the character modulus itself is the physical `k`, which may reach `Y^{1/2+o(1)}`.  This is not a standard small-modulus/small-shift two-point theorem.

Centering the progression sum also does not solve the fixed-target problem for free.  Its mean term involves the dense binary reflection

\[
\sum_{n\asymp Y}\lambda(n)\lambda(c-an)W(n),
\tag{5.2}
\]

which is itself a fixed-adversarial-target two-Liouville correlation.  Consequently, a theorem controlling only **discrepancy around an uncontrolled mean** is insufficient; the clean successor should estimate the actual uncentered selected-residue packet, or control both the mean and discrepancy with the physical weights.

**Classification:** exact reduction plus theorem-interface obstruction.

---

## 6. Current primary-source audit: the two-Möbius advantage is real but still insufficient

No external theorem is used positively in G1062.  The following sources were checked only to test whether the sharper two-point interface already exists.

### 6.1 Tao--Teravainen 2026

Cached current source archive:

`outputs/G520/sources/tt_2512.01739v2.tar`  
SHA-256 `d626f155f9ba59f7db84ce44380270f8f4bba8437c5a355fe7cbb0e5906337f7`.

In the cached primary TeX, Theorem `thm:correlation` gives a natural-average two-point correlation estimate outside a logarithmically sparse exceptional set of scales, with progression modulus and additive shifts `O(L^c)`.  Its displayed affine Liouville consequence permits coefficients/intercepts only up to `(log N)^c` and retains the exceptional scale set.

G1062 has a fixed adversarial Goldbach scale/target, physical `k` as large as `Y^{1/2+o(1)}`, and an affine reflection intercept `c\asymp aY`.  There is no legal specialization that turns the theorem into (1062.5) with a fixed-log saving.

### 6.2 Guo v3, 2026-08-26

Cached current source archive:

`outputs/G520/sources/guo_2608.23500v3.tar`  
SHA-256 `9dbf542383507343814acda2b4dccb19d81cf6ea77f58c54a5767e807f843eb3`.

The current v3 substantially strengthens logarithmically weighted two-point Chowla control over growing **additive shift windows**, including strong exceptional-shift statements.  But the G1062 average is an ordinary physical selected-residue average with `k` acting as a growing modulus/dilation and with the macroscopic fixed reflection target `c`; pair-compressing it gives the nonmultiplicative sequence `F_{a,c}`.  The theorem therefore does not literally attach.

### 6.3 Teravainen, polynomial arguments

Cached primary source archive:

`outputs/G731/sources/2010.07924/source.tar`  
SHA-256 `e073a0a91d14a9f454fd72435dafb10dd566e8677f9f3311af3c5f68e1fbb9ec`.

The primary TeX's `99% Elliott conjecture` theorem gives only a strict non-extremality bound `<=1-delta`, with `delta` depending on the fixed affine coefficients/intercepts; the proof section explicitly treats those coefficients as fixed.  It supplies neither decay to zero nor a uniform fixed negative logarithm for the N-dependent H4 coefficients.

### 6.4 Binary Liouville Goldbach comparison

The frozen G834/G782 primary audit already records that current results on Liouville Goldbach convolutions do not provide the required pointwise estimate for one fixed adversarial binary target; dense target mean-square information cannot be restricted to the physical sparse/fixed target without an additional theorem.  The cached Krishnamoorthy primary PDF used by that audit has SHA-256

`44a4e41bfde51dfdf89c0e1976f5b6c4143266e9ed30da201d5813669d51ce69`.

**Literature verdict:** the pre-Gram two-Möbius formulation is genuinely narrower than the later four-sign formulation, but the remaining growing-modulus/fixed-target quantifiers are still outside the audited theorems.

---

## 7. Weakest clean sufficient successor theorem

G1003 proposed a master-reflection physical mean-square.  G1062 gives an equivalent but sharper theorem interface with the smallest visible lattice modulus.

### Conjectural successor G1062.BDH

For some fixed `delta>0`, uniformly for every fixed adversarial sufficiently large even target and every surviving physical `q=1` hard H4 cell, with all exact selectors and physical weights retained,

\[
\boxed{
\sum_{k\asymp K}
\int_{I_\tau}
\left|
\sum_{\substack{n\asymp Y\\ n\equiv c\bar a\ (\mathrm{mod}\ k)}}
\lambda(n)\lambda(c-an)V_{k,n}(\tau)
\right|^2d\tau
\ll
\frac{Y^2}{K}(\log N)^{-\delta}.
}
\tag{1062.9}
\]

Because the outside `lambda(k)` in (1062.5) has modulus one, (1062.9) is exactly sufficient for the G1003 q=1 mean-square target after the already certified fixed-log bookkeeping.

This theorem is weaker and more faithful than asking for generic four-point Chowla: it asks only for the actual one-residue family attached to one fixed target.  It is stronger than a centered BDH discrepancy estimate because it controls the physical uncentered packet directly.

An even weaker possible successor remains the one already identified by G1003: estimate the **final signed q=1 physical contribution before the outer Cauchy/positive norm**, with the actual punctured-`tau` kernel and all inherited outer signs.  Such a theorem could exploit a centering/covariance of the true kernel that the positive norm (1062.9) discards.

**Classification:** `conditional successor theorem / OPEN`.

---

## 8. What was gained and what remains

G1062 proves three exact structural facts not stated in this theorem-facing form in G1003:

1. the master progression is exactly one **reduced residue class modulo the physical k** of a single fixed-target binary reflection sequence;
2. the later determinant relation is the exact **dispersion identity** `E'n-En'=-cr` obtained by expanding that one-residue norm;
3. generic positive large-sieve/BDH technology is sharply saturated at the required `Y^2/K` scale, so any logarithmic gain must use arithmetic of `lambda(n)lambda(c-an)` or a pre-positive physical-kernel cancellation.

This narrows the remaining analytic target but does not prove its cancellation.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

## Claim classification summary

| Claim | Status |
|---|---|
| q=1 chronology and hard scales | frozen exact input |
| unique reduced residue `n=c a^{-1} mod k` | **proved_lemma / new interface** |
| `mu(E)mu(n)=lambda(k)F_{a,c}(n)` on exact support | **proved_lemma** |
| equivalence with G1003 master reflection | **proved_lemma** |
| Gram expansion gives `E'n-En'=-cr` | **proved_lemma / new bridge** |
| generic bounded-sequence/large-sieve saturation | **proved_lemma / method no-go** |
| current TT/Guo/Teravainen closes q=1 | **NO literal attachment** |
| successor estimate (1062.9) | **OPEN / sufficient** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |
