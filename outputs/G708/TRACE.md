# G708 TRACE — direct primitive H4 sparse-progression two-Liouville covariance attack

Date: 2026-08-31  
Durable child: `goldbach-g708-260831`  
Logical session: `s_12eb1f1f440619ef9de6b61a`

## 0. Scope and protocol

G708 attacks only the hostile-certified ordinary-H4 primitive survivor of Route345. The goal is any fixed negative power of `L=log N` relative to the physical H4 mean-square scale; no whole-H4 or Goldbach closure is presumed.

Constraints retained:

- fixed adversarial even target `N`; no target averaging;
- physical Möbius/kappa/root-number signs and one-count structure retained;
- no sign reused after a positive norm;
- every positive external theorem would require a direct primary-source check;
- no Lean/lake; no push;
- task-owned writes only in `outputs/G708`.

A new durable Goal session `s_12eb1f1f440619ef9de6b61a` was started and bound by

```text
goldbach-g708-260831 session=s_12eb1f1f440619ef9de6b61a
```

## 1. Sources read directly

Project sources:

```text
00_RESEARCH_PROTOCOL.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3

tasks/G708.md
63a281b87110f1806035c3e990f12740baddfd45505b0cd4e2e3d2f8374b9228

Route345
49c2f29c4a63a59a6e6c536c019226a400730e0078c98f7e3a7eac686cda04ef

Route329
54c6534daf940c849172adc3a42b3b5d4203b1711e49b7832a56282bc640e37c

Route331
32e90abbd4508c430e4cb5ca6de556ed30f26d4e4e7fc44362c8bc4b5549e3ae

Route308
8ead1d883b3b8ddd7129231cf0c19282ce5e20d2ad7034127d469ce603852530

G681 RESULT
2403bf398d40d3713ae31e738cc6ab6f55ab36795d1a603735b65c7c58c44a4d

G685 RESULT
b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963

G668 RESULT
b38c3d166c3a15a32529c789dda56621f4bb6dbcd64ead4bb66d91db984e2318

G647 RESULT
0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b

G690 RESULT
56132a67301e6f586ceece83b4a0de26ae44a3b2c9b621f2b4a7c574e8f69464

G691 RESULT
219274b08d1a2a885afcdb5449705448826858020dce00c10e9e9bc87c1cba0c

Route348
c1fad068dd9999909e20e70c5e767d81cfbb4eea19b54fac38d272926b99aaf3

Route353
5024f7f4301e715ae0d81d58a4e6ae45f8f770025cf2d1e3a1b8b4ced1839ee3
```

Primary source statements were independently read from the local source archives already preserved by G690:

```text
Menon, arXiv:2607.15574v1, MAIN.tex
8ad390a70b1c2a64a9363e46517538bfef56d4a95e179d4fa39a02c87ae6ae4b

Tao--Teräväinen, arXiv:2512.01739v2, main.tex
66eb00d6506974a42db872c26f6e4673eed0a4d5ab68b552c86a38d2f1bc3292

Klurman--Mangerel--Teräväinen, arXiv:1909.12280, intro.tex
b6372366f0822df876f3e749f6ee9990763873f2901977187b6b5945a0ddb5ce

Guo, arXiv:2608.23500v3, progression-Fourier section
f60c71c31635ec954921b32c535076bf0ad96a35fc2ef6a9a4475d18d3df43fa

Mangerel, arXiv:2404.12117, LGConjV5.tex
08663fe3ad83b624608c6dd49485baa17db67356114e3024ea5e9d9f242a5ef5
```

No external theorem is used positively to prove a new cancellation estimate in G708. The new positive statements below are exact algebraic identities.

## 2. Exact primitive H4 packet

On one hard target-gcd state `(d,e)`, Route345/331 gives

\[
g=(E,E'),\qquad h=(n,n'),\qquad (g,h)=1,
\qquad r=ghs,
\]

and after peeling

\[
E=gX,\qquad E'=gX',\qquad n=hY,\qquad n'=hY'.
\]

The reduced endpoint equations are

\[
kgX+ahY=c_2,
\qquad
kgX'+ahY'=c_2,
\]

while

\[
X'-X=ahs,\qquad Y'-Y=-kgs,
\]

and the primitive determinant is

\[
XY'-X'Y=-c_2s.
\]

The populated support retains squarefreeness and all inherited unit/target selectors. In particular

\[
(X,X')=(Y,Y')=(X,Y)=(X',Y')=1.
\]

Define

\[
M:=XY'=\frac{En'}{gh}.
\]

Then

\[
M+c_2s=X'Y=\frac{E'n}{gh}
\]

and exactly

\[
\mu(E)\mu(E')\mu(n)\mu(n')
=
\lambda(M)\lambda(M+c_2s).
\]

The two Liouville arguments are coprime. On an exact `h` layer Route345 gives the physical sparse progression

\[
M_\ell=M_0-\frac{EE'}g\ell.
\]

The unsaved state scale remains

\[
\mathfrak S_{d,e}
\asymp
\frac{Y^2}{d^2eK}.
\]

## 3. Primitive divisor-pair selector

The macroscopic progression has an exact divisor-pair description which is slightly sharper than the raw `E,E'` version.

Because

\[
M=XY',\qquad M+c_2s=X'Y,
\]

one has

\[
X\mid M,\qquad X'\mid M+c_2s,\qquad X'=X+ahs.
\]

The shifted endpoint equation gives modulo `g`

\[
ahY'\equiv c_2\pmod g.
\]

On populated support `(ah,g)=1`, so

\[
\boxed{
\frac{M}{X}=Y'\equiv c_2(ah)^{-1}\pmod g.
}
\]

Since `(X,X')=1` and both are coprime to `g`, the first two divisibility conditions pick one class modulo `XX'`; the quotient congruence picks one of its `g` lifts. Hence the complete selector is exactly one class modulo

\[
gXX'=\frac{EE'}g,
\]

matching Route345's physical step.

An independent finite diagnostic checked this primitive divisor-pair selector, its unique small-`g` quotient lift, and the quadratic coordinate below in `498,968` populated algebraic cases.

## 4. New exact factor-switch: quadratic root instead of divisor multiplicity

Set

\[
\boxed{P:=akgh.}
\]

Fix `(g,h,k,s,M)`. Since `X'=X+ahs`, `Y'=M/X`, and

\[
kgX'+ahY'=c_2,
\]

multiplication by `X` gives

\[
\boxed{
kgX^2+(Ps-c_2)X+ahM=0.
}
\tag{G708-Q}
\]

Therefore the primitive endpoint `X` is not an arbitrary divisor of `M`: after `(g,h,k,s,M)` are fixed it is one of at most two integer roots of a quadratic.

The discriminant is

\[
\boxed{
\Delta=(c_2-Ps)^2-4PM.
}
\]

Every physical tuple forces

\[
\boxed{\Delta=z^2}
\]

with

\[
\boxed{z:=kgX-ahY'.}
\]

Conversely, an admissible positive integer root `X` of (G708-Q), together with the inherited support/gcd conditions, recovers

\[
X'=X+ahs,\qquad Y'=M/X,\qquad Y=Y'+kgs,
\]

and both endpoint equations and the primitive determinant. Thus this is a genuine one-count coordinate change up to root multiplicity at most two.

This is useful because it removes a potentially misleading divisor-function cost. It does **not** by itself give a logarithmic saving: the square-discriminant selector has exactly the physical cardinality after the coordinate change.

## 5. New common-discriminant / double-reflection coordinate

Put

\[
C_-:=c_2-Ps,
\qquad
C_+:=c_2+Ps.
\]

The same `z` satisfies four exact factor identities:

\[
C_- -z=2ahY',
\qquad
C_-+z=2kgX,
\]

\[
C_+-z=2ahY,
\qquad
C_++z=2kgX'.
\]

Consequently

\[
\boxed{
4PM=C_-^2-z^2,
}
\]

and

\[
\boxed{
4P(M+c_2s)=C_+^2-z^2.
}
\]

An independent finite diagnostic checked these identities in `1,347,659` exact small cases.

Complete multiplicativity now gives the exact re-expression

\[
\boxed{
\lambda(M)\lambda(M+c_2s)
=
\lambda(C_--z)\lambda(C_-+z)
\lambda(C_+-z)\lambda(C_++z).
}
\tag{G708-R}
\]

The factor `lambda(4P)` occurs twice and squares to one.

This four-linear-factor form has two exact pairings.

### Same-slope pairing

\[
(C_+-z)-(C_--z)=2Ps,
\]

and likewise for the `+z` pair. Thus (G708-R) is two linked standard-shift Liouville pairs with common moving shift `2Ps`.

### Fixed-target reflection pairing

\[
(C_--z)+(C_++z)=2c_2,
\]

\[
(C_-+z)+(C_+-z)=2c_2.
\]

Thus the same packet is also a product of two linked **fixed-target reflections** about the adversarial target `2c_2`.

On a fixed `(g,h,k,s)` primitive fibre, the natural primitive parameter changes `X` by `ah` and `Y'` by `-kg`, hence

\[
z\mapsto z+2P.
\]

So the square-discriminant coordinate trades the original macroscopic `M` progression for a macroscopic arithmetic progression in the discriminant root `z`. The large-lattice difficulty has changed form, not vanished.

## 6. Divisor-square decomposition of Liouville collapses exactly

One natural G708 suggestion is to bilinearize Liouville through

\[
\boxed{
\lambda(n)=\sum_{d^2\mid n}\mu(n/d^2).
}
\]

This identity was independently checked on all `n<5000` in an ephemeral diagnostic.

However Route345's exact C4 anatomy makes this decomposition degenerate. Let

\[
p=(E,n'),\qquad q=(E',n)
\]

be the cross gcds. On the cleaned squarefree packet G685 gives

\[
M=p^2AD,
\qquad
M+c_2s=q^2BC,
\]

where `p,q,A,B,C,D` are squarefree with the corresponding coprimalities.

For `M=p^2AD`, a term

\[
\mu(M/d^2)
\]

is nonzero only if `d` contains every prime of `p` exactly once and no prime of the squarefree factor `AD`. Thus the **only** surviving square divisor is

\[
\boxed{d=p,}
\]

and

\[
\lambda(M)=\mu(AD).
\]

Similarly the only square-divisor term for `M+c_2s` is `d=q`, giving `mu(BC)`.

A finite diagnostic verified the uniqueness on `1,435` squarefree `(p,U)` examples after independently checking the general Liouville square-divisor identity.

Therefore the standard `mu * 1_square` decomposition creates no new long bilinear variable on the certified primitive support. It merely reassembles the already exposed C4 endpoint signs.

## 7. Audit of the requested analytic mechanisms

### 7.1 Divisor-pair detection

The exact primitive divisor-pair selector is useful bookkeeping, but detecting

\[
X\mid M,\qquad X'\mid M+c_2s
\]

by additive or multiplicative characters introduces the same moving macroscopic endpoint moduli. Exact factor switching instead gives the square-discriminant selector (G708-Q). Neither representation supplies cancellation by itself.

G691's exact Parseval audit shows that coefficient-blind Fourier Cauchy is merely positive residue-class energy. G708 does not reuse the Liouville signs after such a norm.

### 7.2 Pretentious/AP large sieve

The KMT primary theorem directly checked in `intro.tex` is a **one multiplicative function** variance theorem in residue classes for typical moduli outside an exceptional set (or all typical moduli under GRH), after subtracting one pretentious character. It is not a two-point theorem for

\[
\lambda(M)\lambda(M+c_2s)
\]

with an `s`-dependent square-discriminant/root selector and physical kernel. Applying Cauchy to force a one-sequence interface spends one Liouville sign and returns a positive critical-scale energy.

Thus no positive KMT attachment is made.

### 7.3 Tao--Teräväinen 2026

The directly checked quantitative theorem requires progression modulus `W` and shifts `b,h_1,h_2` bounded by a small power of its logarithmic parameter and gives natural averages outside a small exceptional set of scales. Its explicit affine Liouville corollary likewise assumes polylogarithmic affine coefficients.

The G708 moving factor `P=akgh`, the physical endpoint moduli, and the fixed target are not uniformly in that small-coefficient regime, and the Goldbach scale is adversarially fixed. No literal specialization controls (G708-Q) or (G708-R).

### 7.4 Menon 2026 averaged Chowla

The primary Theorem `thm:improved_avg_chowla` gives

\[
\frac1{H^{k-1}}
\sum_{h_2,\ldots,h_k\le H}
\left|\frac1X\sum_{n\le X}
\lambda(n)\lambda(n+h_2)\cdots\lambda(n+h_k)\right|
\]

with relative size

\[
\ll k\left(
\frac{\log\log H}{\log H}
+
\frac{(\log\log X)^2}{\log X}
\right).
\]

G708 has enough numerical log strength in an imaginary complete-shift match. But its inner `M` domain is the moving square-discriminant selector

\[
(c_2-Ps)^2-4PM=\square,
\]

and its physical kernel depends on the same determinant state. Equivalently, the common-discriminant form uses the dilated shifts `2Ps`, not the complete shift interval of one common sequence. Positivity cannot restrict Menon's full average to this moving selector without paying a macroscopic density/dilation cost.

No positive attachment results.

### 7.5 Guo 2026 progression-of-starts theorem

The primary progression-Fourier section permits

\[
h\le \exp(R^\rho),
\qquad \log Z\ge R^\gamma-R,
\qquad \rho<\gamma,
\]

and requires a common Fourier frequency across the progression starts. The H4 lattice is not uniformly in this subpower-step regime; after common-discriminant conversion the coefficient and physical kernel also move with `(k,s)`.

No legal specialization was found.

### 7.6 Fixed-target reflection

Mangerel's primary theorem proves only the strict non-extremality

\[
\left|\sum_{m<N}\lambda(m)\lambda(N-m)\right|<N-1
\]

for sufficiently large `N`. Its own discussion explicitly distinguishes this from a quantitative saving `N-g(N)` with growing `g`.

G708's reflection coordinate (G708-R) needs a fixed negative power of `log N` and is additionally sampled on a moving physical lattice. The printed theorem is therefore quantitatively and geometrically insufficient.

## 8. Exact meaning of the new quadratic coordinate

The quadratic-root reorganization is a genuine improvement in theorem formulation:

- the giant progression modulus `EE'/g` no longer has to be inserted as a primitive black-box modulus;
- there is no hidden `tau(M)` family: for fixed `(g,h,k,s,M)` there are at most two primitive endpoint roots;
- every physical tuple can instead be recorded by the square discriminant
  \[
  z^2=(c_2-akghs)^2-4akghM.
  \]

But the selector is **not independent of the shift** `s`, and the exact kernel is also tied to the recovered endpoint root. Therefore current complete-shift Chowla or one-point AP variance theorems still do not accept the physical family.

Counting the discriminant-square solutions absolutely gives the physical state count, not a new logarithmic gain. Treating the square condition as if it were a random rarity would be circular because it is precisely an equivalent encoding of the populated determinant family.

## 9. Sharp successor theorem exposed by G708

Let `Omega_quad(d,e)` denote the exact cleaned Route345 family after the hostile-certified ratio, same-side gcd, cross-gcd and primitive-determinant deletions, retaining every squarefree, target-sieve, one-count, smooth, root-number/kappa and Fourier-overlap selector.

For each tuple set

\[
P=akgh,
\qquad
\Delta=(c_2-Ps)^2-4PM.
\]

A sufficient new theorem is any fixed `delta>0` estimate

\[
\boxed{
\sum_{(g,h,k,s,M)\in\Omega_{\rm quad}(d,e)}
\lambda(M)\lambda(M+c_2s)
\sum_{\substack{z^2=\Delta\\\text{legal primitive root}}}
W_{\rm phys}(g,h,k,s,M,z)
\ll
\mathfrak S_{d,e}L^{-\delta},
}
\]

with fixed spare logarithms if required by the maintained restoration ledger.

The inner root sum has cardinality at most two. The theorem is allowed to exploit the complete physical determinant family and is therefore weaker than a pointwise theorem on each sparse progression.

Equivalent successor forms are:

1. primitive divisor-pair covariance with the small-`g` quotient selector;
2. square-discriminant two-Liouville covariance;
3. the common-discriminant four-linear-factor form (G708-R), viewed as two linked dilated-shift pairs or two linked fixed-target reflection pairs.

No audited theorem proves any of these exact physical estimates.

## 10. Diagnostics

No diagnostic file was written to the project; all checks were ephemeral Local Shell Python runs.

Preserved console results:

```text
PASS primitive quadratic/common-discriminant identities 1347659
PASS primitive divisor-pair/quotient selector and quadratic root 498968
PASS lambda square-divisor identity and primitive-support collapse 1435
```

A first square-divisor diagnostic accidentally imported unavailable `sympy` and failed before executing the check. It was immediately rerun with an elementary implementation; no project file was affected.

Finite checks are diagnostic only. All promoted identities have direct algebraic proofs above.

## 11. Status

New exact/proved G708 lemmas:

- primitive divisor-pair plus small-`g` quotient selector;
- O(1)-multiplicity quadratic factor-switch (G708-Q);
- square-discriminant characterization;
- common-discriminant factorization and double-reflection identity (G708-R);
- exact collapse of the standard Liouville square-divisor decomposition on the C4 primitive support.

Literature comparisons:

- Menon: strong complete-shift near-match, moving selector mismatch;
- Tao--Teräväinen: small affine/progression data + exceptional scales mismatch;
- KMT: one-point AP variance, not moving two-point covariance;
- Guo: subpower progression-step/common-frequency interface mismatch;
- Mangerel: fixed-target qualitative non-extremality only.

Open:

- any fixed negative log saving for the exact G708 quadratic/discriminant aggregate;
- whole H4;
- binary Goldbach.

No Lean/lake was run. No push was performed.
