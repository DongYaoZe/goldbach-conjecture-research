# G708 RESULT — primitive H4 factor-switch to a square-discriminant two-Liouville packet; no fixed-log closure

Date: 2026-08-31  
Durable child: `goldbach-g708-260831`  
Logical session: `s_12eb1f1f440619ef9de6b61a`

## Executive verdict

\[
\boxed{
\textbf{NEW EXACT STRUCTURAL ADVANCE / NO FIXED NEGATIVE LOG SAVING PROVED.}
}
\]

G708 directly attacks the hostile-certified Route345 primitive H4 packet. It does **not** prove the requested fixed negative power of `log N`, does not close H4, and does not prove Goldbach.

It does obtain a new exact factor-switch which removes one misleading aspect of the remaining theorem interface.

Route345 writes the primitive four-endpoint packet as

\[
E=gX,\quad E'=gX',\quad n=hY,\quad n'=hY',
\qquad r=ghs,
\]

with

\[
X'-X=ahs,\qquad Y'-Y=-kgs,
\]

\[
kgX+ahY=kgX'+ahY'=c_2,
\]

and

\[
XY'-X'Y=-c_2s.
\]

Its exact physical sign is

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2s),
\qquad M:=XY'=\frac{En'}{gh},
}
\tag{708.1}
\]

with coprime primitive Liouville arguments. Route345 samples `M` on the moving macroscopic progression of step `EE'/g`.

G708 proves that this large progression admits an equivalent **quadratic-root / square-discriminant** coordinate. Put

\[
\boxed{P:=akgh.}
\tag{708.2}
\]

Then, after fixing `(g,h,k,s,M)`, the primitive endpoint `X` satisfies

\[
\boxed{
kgX^2+(Ps-c_2)X+ahM=0.
}
\tag{708.3}
\]

Hence the physical factorization has multiplicity at most two, and its discriminant is necessarily a square:

\[
\boxed{
(c_2-Ps)^2-4PM=z^2,
\qquad z=kgX-ahY'.
}
\tag{708.4}
\]

Conversely, every admissible positive integer root of (708.3), with the inherited support/gcd selectors, reconstructs the primitive endpoints. Thus this is an exact one-count factor-switch, not a heuristic relaxation.

This already yields an important correction to a natural attack: the large modulus `EE'/g` does **not** force a divisor-function multiplicity when the packet is reorganized by `(k,s,M)`. The endpoint factor is recovered with `O(1)` multiplicity. But the price is the moving nonlinear selector (708.4), and that selector remains tied to the physical kernel and determinant shift.

A second new exact identity makes the residual obstruction even clearer. Define

\[
C_-:=c_2-Ps,
\qquad C_+:=c_2+Ps.
\tag{708.5}
\]

Then the same discriminant root satisfies

\[
C_- -z=2ahY',\qquad C_-+z=2kgX,
\]

\[
C_+ -z=2ahY,\qquad C_++z=2kgX',
\tag{708.6}
\]

and therefore

\[
4PM=C_-^2-z^2,
\qquad
4P(M+c_2s)=C_+^2-z^2.
\tag{708.7}
\]

Complete multiplicativity gives

\[
\boxed{
\lambda(M)\lambda(M+c_2s)
=
\lambda(C_--z)\lambda(C_-+z)
\lambda(C_+-z)\lambda(C_++z).
}
\tag{708.8}
\]

The four factors have two exact interpretations:

- same-slope pairs differ by the moving shift `2Ps`;
- cross-pairs satisfy the two fixed-target reflections
  \[
  (C_--z)+(C_++z)=2c_2,
  \]
  \[
  (C_-+z)+(C_+-z)=2c_2.
  \]

So the hard primitive H4 packet is equivalently a **common-discriminant product of two linked fixed-target Liouville reflections**, or a product of two linked dilated-shift pairs. This identifies a conserved fixed-target parity geometry rather than removing it.

G708 also proves an exact no-go for the most obvious bilinear Liouville decomposition. Although generally

\[
\lambda(n)=\sum_{d^2\mid n}\mu(n/d^2),
\tag{708.9}
\]

Route345's C4 anatomy has

\[
M=p^2AD,\qquad M+c_2s=q^2BC
\]

with the cross gcds `p,q` and the remaining factors squarefree in the certified primitive packet. In (708.9), **only** `d=p` survives for `M`, and only `d=q` survives for `M+c_2s`. Thus the square-divisor expansion introduces no new long bilinear variable; it exactly reassembles the already exposed endpoint Möbius signs.

The direct primary-source audit confirms that current correlation inputs still do not attach to the new coordinate:

- Menon's 2026 averaged Chowla theorem has enough numerical logarithmic strength for complete shift averages, but not an `s`-dependent square-discriminant selector with a moving physical kernel;
- Tao--Teräväinen's quantitative natural theorem requires small/polylogarithmic progression/affine data and excludes a small set of scales, whereas the physical coefficients are moving and the Goldbach scale is fixed adversarially;
- Klurman--Mangerel--Teräväinen give one-function AP variance for typical moduli, not this moving two-point covariance; a Cauchy step to force that interface spends one Liouville sign;
- Guo's progression-of-starts theorem has a subpower progression-step regime and common-frequency structure that does not include the G708 moving discriminant packet;
- Mangerel's fixed-target Liouville-Goldbach theorem proves strict non-extremality only, not the fixed log-power saving needed here, and has no moving-lattice selector.

Therefore the new shortest theorem target is no longer best stated as “Chowla on every macroscopic progression.” It can instead be stated as an **aggregate quadratic-discriminant two-Liouville theorem**:

\[
\boxed{
\sum_{(g,h,k,s,M)\in\Omega_{\rm quad}(d,e)}
\lambda(M)\lambda(M+c_2s)
\sum_{\substack{z^2=(c_2-akghs)^2-4akghM\\
\text{legal primitive root}}}
W_{\rm phys}(g,h,k,s,M,z)
\ll
\frac{Y^2}{d^2eK}(\log N)^{-\delta}
}
\tag{708.10}
\]

for some fixed `delta>0`, with the exact physical selectors and Fourier/localizer/root-number kernel retained. The inner root sum has cardinality at most two, and cancellation may be taken across the complete physical determinant family; no pointwise theorem for every individual progression is required.

No audited theorem proves (708.10).

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Certified primitive starting point

Work on one strict macroscopic H4 cell after the hostile-certified Route329 ratio deletion, Route331 same-side gcd/primitive-determinant cleanup, and Route345 cross-gcd/primitive two-Liouville reduction.

For one hard target-gcd state `(d,e)`, the natural unsaved scale is

\[
\boxed{
\mathfrak S_{d,e}
\asymp
\frac{Y^2}{d^2eK}.
}
\tag{708.11}
\]

The physical packet retains all squarefree, target-sieve, target-coprime, one-count, smooth/localizer and kappa/root-number selectors. No target averaging is introduced.

Route331 writes

\[
g=(E,E'),\qquad h=(n,n'),\qquad(g,h)=1,
\qquad r=ghs,
\tag{708.12}
\]

and

\[
E=gX,\quad E'=gX',\quad n=hY,\quad n'=hY'.
\tag{708.13}
\]

On the exact populated packet,

\[
(X,X')=(Y,Y')=(X,Y)=(X',Y')=1,
\tag{708.14}
\]

with

\[
X'-X=ahs,\qquad Y'-Y=-kgs,
\tag{708.15}
\]

and

\[
kgX+ahY=kgX'+ahY'=c_2.
\tag{708.16}
\]

The primitive determinant is

\[
\boxed{XY'-X'Y=-c_2s.}
\tag{708.17}
\]

Defining `M=XY'` proves (708.1), the hostile-certified Route345 coordinate.

---

## 2. Exact primitive divisor-pair selector

Before introducing the quadratic switch, one can recover the Route345 progression exactly from a divisor-pair condition.

Since

\[
M=XY',\qquad M+c_2s=X'Y,
\]

one has

\[
\boxed{
X\mid M,\qquad X'\mid M+c_2s,\qquad X'=X+ahs.
}
\tag{708.18}
\]

Reducing the shifted endpoint equation modulo `g` gives

\[
ahY'\equiv c_2\pmod g.
\]

The populated unit relations give `(ah,g)=1`, so

\[
\boxed{
M/X\equiv c_2(ah)^{-1}\pmod g.
}
\tag{708.19}
\]

The two divisibility conditions select one class modulo `XX'`. Because `X,X'` are each coprime to `g`, the quotient condition selects exactly one lift modulo `g`. Therefore (708.18)--(708.19) are equivalent to one class modulo

\[
\boxed{
gXX'=EE'/g,}
\tag{708.20}
\]

which is exactly the hostile-certified primitive sparse-progression step.

This gives a precise divisor-pair formulation but no saving: Fourier-detecting the two large divisors simply recreates a moving macroscopic-modulus problem.

---

## 3. New quadratic-root factor-switch

Now fix `(g,h,k,s,M)` and define `P=akgh` as in (708.2).

From

\[
X'=X+ahs,\qquad Y'=M/X
\]

and the shifted equation

\[
kgX'+ahY'=c_2,
\]

we obtain

\[
kgX+Ps+ah\frac{M}{X}=c_2.
\]

Multiplying by `X` proves (708.3):

\[
kgX^2+(Ps-c_2)X+ahM=0.
\]

Thus the apparent factorization sum has at most two roots.

The discriminant is (708.4):

\[
\Delta=(c_2-Ps)^2-4PM.
\]

Using

\[
kgX+ahY'=c_2-Ps
\]

shows immediately that

\[
\Delta=(kgX-ahY')^2.
\]

Conversely, if a positive integer root `X` satisfies the inherited support and divisibility selectors, define

\[
X'=X+ahs,
\qquad Y'=M/X,
\qquad Y=Y'+kgs.
\]

Equation (708.3) yields the shifted endpoint equation, and subtracting the exact increments yields the unshifted equation and determinant. Hence the reorganization is reversible on the legal physical support.

### Consequence

There is **no hidden divisor-function restoration** in switching from `(X,Y')` to `(M,s)` once `k,g,h` are retained. The multiplicity is at most two.

But one must retain the square-discriminant condition. Dropping it would enlarge to a different signed family, and treating it probabilistically as a “rare square” would be circular: it is an exact encoding of the physical determinant solutions.

---

## 4. Common discriminant and the two exact correlation pairings

Let `C_-,C_+` be (708.5) and set

\[
z=kgX-ahY'.
\]

Then the endpoint equations and increments give (708.6):

\[
C_- -z=2ahY',
\quad C_-+z=2kgX,
\]

\[
C_+-z=2ahY,
\quad C_++z=2kgX'.
\]

Multiplying the first pair and second pair proves (708.7). Applying Liouville and using `lambda(4P)^2=1` proves (708.8).

### Pairing A: two common dilated shifts

Both pairs

\[
(C_--z,\ C_+-z),
\qquad
(C_-+z,\ C_++z)
\]

have difference

\[
\boxed{2Ps.}
\tag{708.21}
\]

Thus Menon-type complete shift averaging would need to be stable under the moving dilation `P` and under the second linked pair/kernel. That is not part of the printed theorem.

### Pairing B: two fixed-target reflections

The cross-pairs obey

\[
\boxed{
(C_--z)+(C_++z)=2c_2,
}
\tag{708.22}
\]

\[
\boxed{
(C_-+z)+(C_+-z)=2c_2.
}
\tag{708.23}
\]

So G708 reveals a double reflection about one fixed adversarial target. This is consistent with G690/Route353's raw fixed-target reflection coordinate, but it is now expressed entirely on the **primitive** post-`g,h` packet and shares one discriminant root.

### The root itself is still sparse

On a fixed `(g,h,k,s)` layer the natural primitive parameter changes

\[
X\mapsto X+ah,\qquad Y'\mapsto Y'-kg,
\]

so

\[
\boxed{z\mapsto z+2P.}
\tag{708.24}
\]

Hence the common-discriminant coordinate does not create a dense reflection sum. It replaces the old `M` lattice by a `z` lattice of step `2P`.

---

## 5. The standard square-divisor bilinearization is exactly degenerate here

The identity

\[
\lambda(n)=\sum_{d^2\mid n}\mu(n/d^2)
\]

is multiplicative and exact.

Route345/G685's C4 anatomy has cross gcds

\[
p=(E,n'),\qquad q=(E',n)
\]

and squarefree factors with

\[
\boxed{M=p^2AD,}
\tag{708.25}
\]

\[
\boxed{M+c_2s=q^2BC.}
\tag{708.26}
\]

All primes in `AD` occur to exponent one, and all primes in `p` occur to exponent two in `M`. If

\[
\mu(M/d^2)\ne0,
\]

then every exponent-two prime must be removed once, while no exponent-one prime may be put into `d`. Therefore necessarily

\[
\boxed{d=p.}
\tag{708.27}
\]

Thus

\[
\lambda(M)=\mu(AD).
\tag{708.28}
\]

Likewise the unique surviving divisor for (708.26) is `d=q`.

So `lambda=mu*1_square` cannot create a useful new bilinear length on this support. The only square divisors that survive are already the exact small cross-gcd squares exposed by the C4 anatomy.

This is an exact architecture no-go, not merely a failed estimate.

---

## 6. Primary-source interface audit

No external theorem is promoted positively in G708. The following statements were checked directly from the primary source files.

### 6.1 Menon — complete averaged shifts

Menon's Theorem `thm:improved_avg_chowla` states, for `X>=H>=10`,

\[
\frac1{H^{k-1}}
\sum_{h_2,\ldots,h_k\le H}
\left|
\frac1X\sum_{n\le X}
\lambda(n)\lambda(n+h_2)\cdots\lambda(n+h_k)
\right|
\]

\[
\ll
k\left(
\frac{\log\log H}{\log H}
+
\frac{(\log\log X)^2}{\log X}
\right).
\tag{708.29}
\]

For two points and a polynomial shift range this has more than enough numerical logarithmic strength for H4.

But G708's legal inner family contains either:

- the `s`-dependent selector
  \[
  (c_2-Ps)^2-4PM=\square,
  \]
  with its root-dependent physical kernel; or
- the two linked shift pairs with shifts `2Ps` and the common root lattice (708.24).

Menon's Fourier deduction uses one common complete sequence and a complete shift box. Restricting it by positivity to the G708 moving discriminant/dilated-shift family incurs exactly the kind of density loss that the H4 problem cannot pay. No theorem attachment is legal.

### 6.2 Tao--Teräväinen — small affine data and exceptional scales

The directly checked quantitative correlation theorem allows a progression modulus `W` and shifts bounded by a small power of its logarithmic parameter, and gives natural correlation estimates outside a small exceptional set of dyadic scales. Its stated affine Liouville consequence also has coefficients/intercepts at most a small power of `log N`.

G708's physical endpoint coefficients and moving `P=akgh` are not uniformly within that regime, and the Goldbach scale is fixed adversarially. The theorem therefore does not imply a bound for (708.3), (708.8), or (708.10).

### 6.3 KMT — one-function AP variance

KMT's primary arithmetic-progression theorem controls the variance across residue classes of **one multiplicative function** for typical moduli, outside a nearly power-saving exceptional modulus set; the displayed theorem subtracts the contribution of one closest character.

The G708 coefficient is a moving two-point product with an `s`-dependent root selector and physical kernel. Making it fit a one-function AP theorem by Cauchy removes a Liouville sign and produces positive energy at the unsaved scale. Therefore no positive KMT insertion is available.

### 6.4 Guo — progression-of-starts range

The checked Guo progression-Fourier section assumes

\[
1\le h\le e^{R^\rho},
\qquad e^{R^{1-\varepsilon_b}}\le M\le e^R,
\qquad \log Z\ge R^\gamma-R,
\qquad \rho<\gamma,
\]

and a common Fourier frequency across starts.

The hard G708 moving step/dilation is not uniformly in this subpower local range, and the physical coefficient moves with `(k,s)`. No literal specialization gives the required H4 saving.

### 6.5 Mangerel — fixed-target reflection is only qualitatively non-extremal

Mangerel proves that for every sufficiently large integer `N`,

\[
\left|
\sum_{n<N}\lambda(n)\lambda(N-n)
\right|<N-1.
\tag{708.30}
\]

The paper itself notes the stronger quantitative problem of obtaining

\[
N-g(N)
\]

with a growing `g`. G708 needs a fixed negative power of `log N` and, by (708.24), the reflection variables lie on a moving sparse lattice. Thus (708.30) is conceptually relevant but quantitatively and geometrically insufficient.

---

## 7. Why the new discriminant selector is not already a counting deletion

At first sight the condition

\[
(c_2-Ps)^2-4PM=z^2
\]

might look sparse in `(s,M)`. But G708's converse shows that on the legal endpoint ranges it is precisely the factor-switched encoding of the original populated tuples, up to at most two roots.

Therefore an absolute count of its legal solutions reproduces the physical mean-square state count. Any claim that “squares have density zero” without exploiting the Liouville signs or additional arithmetic would compare against an artificially enlarged ambient box and would not establish a saving relative to `mathfrak S_{d,e}`.

The value of the coordinate is instead theorem-facing:

- it removes the macroscopic modulus from the statement;
- it makes exact one-count multiplicity visible;
- it isolates the missing arithmetic as Liouville cancellation on a moving square-discriminant family.

---

## 8. Exact successor theorem

Let `Omega_quad(d,e)` be the exact cleaned physical state family after all hostile-certified component deletions. It retains the outer target state, exact `g,h`, squarefree and coprimality selectors, the primitive determinant, cross-gcd bounds, physical support, one-count data and the actual Fourier/localizer/root-number coefficient.

For

\[
P=akgh,\qquad
\Delta=(c_2-Ps)^2-4PM,
\]

let `W_phys(g,h,k,s,M,z)` be the coefficient after reconstructing the legal primitive root from `z^2=Delta`.

A sufficient direct theorem is: for some fixed `delta>0`, uniformly in every hard state,

\[
\boxed{
\sum_{(g,h,k,s,M)\in\Omega_{\rm quad}(d,e)}
\lambda(M)\lambda(M+c_2s)
\sum_{\substack{z^2=\Delta\\
\text{legal primitive root}}}
W_{\rm phys}(g,h,k,s,M,z)
\ll
\mathfrak S_{d,e}L^{-\delta}.
}
\tag{708.31}
\]

Because the root sum contains at most two terms, no hidden divisor-family restoration is present.

The theorem may average over the entire physical determinant family. It is therefore strictly weaker than demanding a fixed-log Chowla theorem pointwise on each Route345 sparse progression.

Equivalent formulations may use:

- the primitive divisor-pair selector (708.18)--(708.19);
- the square-discriminant equation (708.4);
- the double-dilated-shift/common-reflection factorization (708.8).

No current audited theorem proves (708.31).

---

## 9. Exact diagnostics

G708 used only ephemeral Local Shell diagnostics; no finite test is used as proof.

They report:

```text
PASS primitive quadratic/common-discriminant identities 1347659
PASS primitive divisor-pair/quotient selector and quadratic root 498968
PASS lambda square-divisor identity and primitive-support collapse 1435
```

The first attempted square-divisor diagnostic imported unavailable `sympy` and exited immediately. It was rerun with an elementary implementation and passed; no project artifact was created by either run.

---

## 10. Claim classification

| Claim | G708 status |
|---|---|
| Route345 primitive two-Liouville packet | **hostile-certified input / independently algebra-checked** |
| primitive divisor-pair + small-`g` quotient selector | **proved_lemma** |
| selector reconstructs step `EE'/g` | **proved_lemma** |
| quadratic root equation (708.3) | **proved_lemma / new** |
| factor-switch multiplicity `<=2` | **proved_lemma / new** |
| square-discriminant characterization (708.4) | **proved_lemma / new** |
| common-discriminant factorization (708.6)--(708.8) | **proved_lemma / new** |
| common packet = two linked shifts `2Ps` | **proved_lemma / new coordinate** |
| common packet = two linked fixed-target reflections at `2c_2` | **proved_lemma / new coordinate** |
| discriminant root step `2P` on fixed primitive fibre | **proved_lemma** |
| square-divisor Liouville decomposition gives new long bilinear variable | **NO; exactly collapses to one term** |
| generic Fourier/pretentious large sieve gives fixed log | **NO legal attachment / critical positive energy** |
| Menon 2026 directly closes G708 | **NO; moving selector/dilation mismatch** |
| TT 2026 directly closes G708 | **NO; small-data + exceptional-scale mismatch** |
| KMT directly closes G708 | **NO; one-function AP variance mismatch** |
| Guo v3 directly closes G708 | **NO; progression/local-range mismatch** |
| Mangerel fixed-target theorem gives required log power | **NO; qualitative non-extremality only** |
| aggregate quadratic-discriminant estimate (708.31) | **OPEN / sharp new theorem interface** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 11. Provenance

Project inputs directly read include Route345 (`49c2f29...`), Route329 (`54c6534d...`), Route331 (`32e90abb...`), Route308 (`8ead1d88...`), G681 (`2403bf39...`), G685 (`b8e386ca...`), G668 (`b38c3d16...`), G647 (`0ebdfd06...`), and the independent same-wave G690/G691 results used only after the primitive packet had been reconstructed.

Primary theorem files directly inspected:

- Menon 2026 `MAIN.tex`: `8ad390a70b1c2a64a9363e46517538bfef56d4a95e179d4fa39a02c87ae6ae4b`;
- Tao--Teräväinen 2026 `main.tex`: `66eb00d6506974a42db872c26f6e4673eed0a4d5ab68b552c86a38d2f1bc3292`;
- KMT arithmetic-progression introduction/theorem: `b6372366f0822df876f3e749f6ee9990763873f2901977187b6b5945a0ddb5ce`;
- Guo v3 progression-Fourier section: `f60c71c31635ec954921b32c535076bf0ad96a35fc2ef6a9a4475d18d3df43fa`;
- Mangerel fixed-target Liouville-Goldbach source: `08663fe3ad83b624608c6dd49485baa17db67356114e3024ea5e9d9f242a5ef5`.

No withdrawn/corrected external result is used positively. No external theorem is promoted as proving a G708 saving.

No Lean/lake was used. No push was performed. All G708 writes are confined to `outputs/G708`.

## Parent-facing conclusion

Route345's macroscopic primitive progression can be reorganized exactly without paying a divisor-function multiplicity:

\[
\boxed{
kgX^2+(akghs-c_2)X+ahM=0,
}
\]

so each fixed `(g,h,k,s,M)` has at most two primitive endpoint roots and must satisfy

\[
\boxed{
(c_2-akghs)^2-4akghM=z^2.
}
\]

This is a useful new theorem coordinate. It turns the hard H4 object into a two-Liouville correlation on a moving square-discriminant family, equivalently into a common-discriminant product of two fixed-target reflection pairs.

It does **not** supply the missing cancellation. The obvious square-divisor bilinearization of Liouville collapses to a single term on the exact C4 support, while the currently audited averaged-Chowla/AP/reflection theorems do not accept the moving discriminant/root/kernel geometry.

The narrow successor is the aggregate fixed-log estimate (708.31), not pointwise Chowla on every progression.

\[
\boxed{\textbf{H4 remains OPEN. Goldbach remains OPEN.}}
\]
