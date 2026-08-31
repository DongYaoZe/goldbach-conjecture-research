# G595 RESULT - direct H4 attack after the all-tau primitive collapse

Date: 2026-08-31  
Durable child: `goldbach-g595-260831`

## Verdict

**PROVED COMPONENT REDUCTIONS + SHARPER OPEN THEOREM. NO WHOLE-H4 CLOSURE.**

G595 independently rederived the algebraic all-`tau` primitive collapse used by candidate Route256, without reading the wave24 sibling outputs G586--G601. It then attacked the surviving primitive `q=1` ratio projector before Cauchy while retaining the physical `mu(u)mu(n)` signs.

Two unconditional components can be removed:

1. the primitive divisor Type-I range
   \[
   e\le Q_{\rm BV}(Y):=Y^{1/2}(\log N)^{-B},
   \]
   uniformly for the full material range `|tau|<=log^D N`, by the all-residue maximal Mobius Bombieri--Vinogradov theorem; and
2. **new in G595:** in the exact ratio-Mellin inversion of one physical factor cell, an arbitrarily narrow central frequency window
   \[
   \boxed{|\tau|\le (\log N)^{-J}}
   \]
   is itself arbitrarily logarithmically negligible by measure times a divisor bound. The far Fourier tail `|tau|>log^D N` is also negligible by smooth Fourier decay.

Consequently, after the Type-I deletion, a future component theorem does **not** need to hold at `tau=0` or even in a full neighborhood of zero. It only needs to treat a punctured intermediate range
\[
\boxed{(\log N)^{-J}\le |\tau|\le (\log N)^D}
\tag{595.1}
\]
for fixed sufficiently large `J,D` determined by the desired logarithmic saving and the legal smooth-localizer norms.

The surviving arithmetic core is still a fixed-target two-Mobius affine correlation at the residual square-root barrier (outside the root-minus-log BV range). No audited current theorem closes it.

**H4 remains OPEN. Binary Goldbach remains OPEN.**

---

## 1. Independent all-tau primitive-collapse identity

Start with
\[
\mathcal P_q^{(\tau)}(m)
:=\sum_{kE=m\atop (k,q)=1}
\mu(E)\log k\,(k/E)^{i\tau}.
\tag{595.2}
\]
On a reflected H4 row write
\[
q=ga,\qquad C=gc,\qquad g=(q,C),\qquad (a,c)=1,
\]
and
\[
m=C-qn=gM,\qquad M=c-an.
\tag{595.3}
\]

### Lemma 595-A

For every real `tau`,
\[
\boxed{
\mathcal P_q^{(\tau)}(gM)
=
1_{\mu^2(g)=1}\,1_{(M,g)=1}\,\mu(g)g^{-i\tau}
\mathcal P_1^{(\tau)}(M).
}
\tag{595.4}
\]

### Proof

Take a nonzero summand `kE=gM` on the left. Because `(k,q)=1` and `g|q`, every prime power dividing `g` must lie in `E`. Since `mu(E) != 0`, this forces `g` squarefree. Write `E=gE'`.

If a prime `p|g` also divides `M`, then either `p|E'`, which makes `E` nonsquarefree, or `p|M/E'=k`, contradicting `(k,g)=1`. Hence `(M,g)=1` is necessary.

Conversely, if `g` is squarefree and `(M,g)=1`, then `(M,a)=1` because `M=c-an` and `(a,c)=1`. Thus
\[
E=gE',\qquad k=M/E'
\]
is a bijection between the nonzero left-hand summands and the divisor pairs in `P_1^(tau)(M)`. Moreover
\[
\mu(gE')=\mu(g)\mu(E'),
\qquad
(k/(gE'))^{i\tau}=g^{-i\tau}(k/E')^{i\tau},
\]
which proves (595.4).

For a localized physical cell the same substitution sends its factor weight `W(k,E)` exactly to `W(k,gE')`; Fourier localization in `log(k/E)` picks up the same harmless unit-modulus factor `g^{-i tau}`. Thus no localizer is silently discarded.

This proves the algebra used by Route256 inside G595, but Route256 should still remain under the project's independent-duplication gate until its assigned hostile duplicate is accepted.

`checker.py` verifies (595.4) in 50,264 finite `(q,C,n,tau)` cases, including 7,836 forced-zero cases; maximum floating error is below `2.7e-15`.

---

## 2. Exact primitive projector factorizations

For `Re(s)>1`,
\[
\sum_{m\ge1}\frac{\mathcal P_1^{(\tau)}(m)}{m^s}
=-\frac{\zeta'(s-i\tau)}{\zeta(s+i\tau)}.
\tag{595.5}
\]
Define
\[
\Lambda_\tau(n):=\Lambda(n)n^{i\tau}
\]
and the multiplicative coefficient `h_tau` by
\[
\sum_{n\ge1}\frac{h_\tau(n)}{n^s}
=\frac{\zeta(s-i\tau)}{\zeta(s+i\tau)}.
\tag{595.6}
\]
Then exactly
\[
\boxed{\mathcal P_1^{(\tau)}=\Lambda_\tau*h_\tau.}
\tag{595.7}
\]
An explicit coefficient formula is
\[
\boxed{
h_\tau(n)
=n^{i\tau}\sum_{d|n}\mu(d)d^{-2i\tau}
=n^{i\tau}\prod_{p|n}(1-p^{-2i\tau}).
}
\tag{595.8}
\]
Hence
\[
|h_\tau(n)|\le \tau(n),
\tag{595.9}
\]
uniformly in real `tau`, and for `n>1`
\[
|h_\tau(n)|\ll |\tau|\log n\,\tau(n).
\tag{595.10}
\]

The crucial hostile guardrail is that the `h=1` face of (595.7) has coefficient exactly one:
\[
\boxed{\Lambda_\tau(m)=\Lambda(m)m^{i\tau}.}
\tag{595.11}
\]
Therefore opening `P_1^(tau)` as `Lambda_tau*h_tau` does not make the fixed-target Mobius-prime obstruction disappear. Any argument estimating the `h`-faces separately must already control the `h=1` reflected Mobius-prime face.

The checker verifies (595.7) for 595 `(m,tau)` pairs up to `m=120`; maximum error is below `9e-15`.

---

## 3. New unconditional deletion: the central ratio-Mellin window

This section uses only smooth Fourier inversion and divisor counting; no prime-distribution theorem is used.

For one legal smooth factor cell in the primitive variables, put
\[
m=kE,\qquad z=\log(k/E).
\]
For each relevant `m`, let `F_m(z)` be the smooth cell weight written in `(m,z)` coordinates. Use the normalization
\[
\widehat F_m(\tau)
:=\frac1{2\pi}\int_{\mathbb R}F_m(z)e^{-i\tau z}\,dz,
\qquad
F_m(z)=\int_{\mathbb R}\widehat F_m(\tau)e^{i\tau z}\,d\tau.
\tag{595.12}
\]
Then the localized projector is exactly
\[
\boxed{
\mathcal P_{1,\mathrm{cell}}(m)
=\int_{\mathbb R}\widehat F_m(\tau)
\mathcal P_1^{(\tau)}(m)\,d\tau.
}
\tag{595.13}
\]
This is the exact ratio-Mellin interface identified structurally in G552, now used at the integrated rather than pointwise level.

For a dyadic smooth cell the `z`-support has `O(1)` length. More generally write
\[
\mathcal N_R
:=\sup_m\sum_{j\le R}\|\partial_z^jF_m\|_{L^1(\mathbb R)}.
\tag{595.14}
\]
The legal tensor/Mellin preprocessing has `N_R <= (log N)^{C_R}` for fixed `R`. Fourier inversion gives
\[
|\widehat F_m(\tau)|\ll \mathcal N_0,
\qquad
|\widehat F_m(\tau)|\ll_R \mathcal N_R(1+|\tau|)^{-R}.
\tag{595.15}
\]
There is **no singular factor at `tau=0`**.

Also, uniformly in real `tau`,
\[
|\mathcal P_1^{(\tau)}(m)|
\le \sum_{E|m}|\mu(E)|\log(m/E)
\le \tau(m)\log m.
\tag{595.16}
\]

Now take one primitive reflected row
\[
m_n=c-an>0,\qquad (a,c)=1,
\]
with `n` in an interval of length `Y`. The elementary hyperbola bound gives
\[
\begin{aligned}
\sum_{n\sim Y}\tau(c-an)
&\le
2\sum_{d\le\sqrt c}
\#\{n\sim Y: an\equiv c\pmod d\}\\
&\ll Y\log(2c)+\sqrt c.
\end{aligned}
\tag{595.17}
\]
Indeed a divisor `d` with `(d,a)>1` contributes no solutions because `(a,c)=1`; otherwise the congruence has one residue class modulo `d`.

Therefore the part of (595.13) with `|tau|<=delta` contributes at most
\[
\boxed{
\ll \delta\,\mathcal N_0
\bigl(Y(\log N)^2+\sqrt c\log N\bigr)
}
\tag{595.18}
\]
per primitive row, before using any Mobius cancellation.

In the maintained macroscopic H4 bulk, `B,X=N^{o(1)}` and `BXY\asymp C`; the short-residual / large-target-gcd tails are already power-small. Thus the `sqrt(c)` term in (595.18) is fixed-power smaller than the physical `Y` mass on the live bulk. Restoring the outer `u` family uses the existing one-count ledger `sum_u Y_u << XY N^{o(1)}`.

If `N_0 <= L^{C_0}` and we choose
\[
\boxed{\delta=L^{-J},\qquad J>A+C_0+4,}
\tag{595.19}
\]
then the complete central-frequency contribution is
\[
\boxed{O_A(XY L^{-A}).}
\tag{595.20}
\]

Similarly, (595.15) and (595.16) imply for any fixed `R>=2`
\[
\int_{|\tau|>L^D}\cdots d\tau
\ll
XY\,L^{C_R+2-D(R-1)+o(1)},
\tag{595.21}
\]
so choosing fixed `R,D` large enough makes the far Fourier tail `O_A(XY L^{-A})`.

### Consequence

The physical cell no longer requires a **pointwise all-tau theorem**. The difficult zero twist is a measure-zero point inside (595.13), and an arbitrarily small logarithmic neighborhood of it is cheaply removable. After (595.20)--(595.21), only the punctured range (595.1) remains.

This is an unconditional component deletion, not a whole H4 deletion. Because it is new to G595, an independent hostile duplicate is recommended before promotion to a maintained parent route.

---

## 4. Certified Type-I attachment with Mobius Bombieri-Vinogradov

After the primitive collapse, fix one row `(a,c)=1` and expand (595.2) directly:
\[
\mathcal T_\tau(a,c)
=
\sum_E \mu(E)E^{-i\tau}
\sum_{\substack{n\sim Y\\E|c-an}}
\mu(n)\log k\,k^{i\tau}W_\tau,
\qquad
k=\frac{c-an}{E}.
\tag{595.22}
\]
Whenever a solution exists, `(E,a)=1`, so
\[
\boxed{n\equiv ca^{-1}\pmod E.}
\tag{595.23}
\]

Murty--Vatwani, *A remark on a conjecture of Chowla*, Proposition 3 (citing Siebert--Wolke, Corollary 1), states that for every fixed `A'>0` there is `B(A')` with
\[
\sum_{q\le x^{1/2}(\log x)^{-B}}
\max_{r\bmod q}\max_{y\le x}
\left|
\sum_{\substack{n\le y\\n\equiv r\;(q)}}\mu(n)
\right|
\ll_{A'} x(\log x)^{-A'}.
\tag{595.24}
\]
The theorem is maximal over **all** residue classes and all endpoints; no reduced-residue condition is hidden.

For fixed `E`, the remaining `n`-weight in (595.22) is smooth on the tensor cell. Uniformly for
\[
|\tau|\le L^D,
\]
partial summation costs only a fixed power of `L` from `log k`, `k^{i tau}`, and the legal localizer derivatives. Taking `A'` with sufficient spare logarithms gives, for
\[
\boxed{E\le Y^{1/2}L^{-B(A,D)},}
\tag{595.25}
\]
\[
\boxed{
\mathcal T_{\tau,\mathrm{I}}(a,c)
\ll_A YL^{-A}
}
\tag{595.26}
\]
uniformly on the full material tau range. The outer `mu(u)` sign is retained through the inner estimate and may then be restored absolutely at its physical one-count cost.

Thus the original primitive divisor split gives a completely legal Type-I deletion without Cauchy and without spending the second Mobius sign prematurely.

Primary source preserved under `outputs/G595/sources/`:

- `murty_vatwani_chowla.pdf`, SHA-256  
  `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`;
- the Proposition 3 page was independently rendered and its text extracted for audit.

---

## 5. Vaughan/Heath-Brown opening does not remove the root-scale wall

The primary Tao--Teravainen source `arXiv:2107.02158`, Proposition 7.2, records a standard Vaughan-type decomposition of `Lambda` into divisor-bounded Type-I pieces and a Type-II piece with two factors larger than `N^(1/3)`. Its source tarball was read directly and is preserved under `outputs/G595/sources/`.

For G595 the relevant point is structural, not a new use of their Gowers theorem:

- multiplying `Lambda` by `m^{i tau}` only adds a unit-modulus smooth Mellin phase;
- convolving with `h_tau` preserves divisor-bounded coefficient classes by (595.9);
- every Vaughan term whose induced total divisor modulus is `<=Q_BV(Y)` falls back under the same Mobius-BV mechanism as Section 4;
- after those terms are removed, the surviving Type-II terms have induced modulus beyond the residual square root and still retain a Mobius sign in the factor side together with the outer `mu(n)`.

Most importantly, the exact `h=1` face (595.11) survives before any Vaughan decomposition. Therefore no Vaughan/Heath-Brown bookkeeping can be advertised as a free solution of the fixed-target Mobius-prime face. The decomposition only makes the root barrier more explicit.

No positive Gowers/nilsequence theorem is invoked here; Proposition 7.2 is used only as a source-checked exact decomposition interface.

---

## 6. Exact balanced Type-II core

After (595.25), dyadically isolate a live primitive block
\[
E\asymp E_0>Y^{1/2}L^{-B},
\qquad k\asymp K,
\]
and retain all signs:
\[
\boxed{
T_\tau(a,c;K,E_0,Y)
=
\sum_{\substack{k\asymp K,\ E\asymp E_0,\ n\asymp Y\\
kE+an=c}}
\mu(E)\mu(n)(\log k)
(k/E)^{i\tau}W_\tau(k,E,n).
}
\tag{595.27}
\]
Here `(a,c)=1`, `c` is fixed adversarially, and on the actual H4 ancestry `a=N^{o(1)}` after the target-gcd reductions.

### Fixed-k affine form

If a `(k,E,n)` solution exists then
\[
(a,k)=1,
\tag{595.28}
\]
because any common divisor of `a,k` divides `c`, while `(a,c)=1`. Pick one solution `(E_*,n_*)`. Every other solution is exactly
\[
\boxed{
E=E_*+at,\qquad n=n_*-kt,
}
\tag{595.29}
\]
with
\[
\boxed{a n_*+kE_*=c.}
\tag{595.30}
\]
Thus the determinant of the two affine forms is the fixed target `c`, not an averaged shift. The parameter length is
\[
\boxed{
|I_t|\asymp \min(E_0/a,\ Y/k)
}
\tag{595.31}
\]
up to the fixed smooth-cell constants. On a genuinely balanced central block `kE\asymp an\asymp c`, the two quantities in (595.31) are comparable.

The checker verifies this affine parameterization in 28,465 finite solution instances.

### Reflected Liouville form

On the nonzero Mobius support put `x=kE`, so `c-x=an`. Since `mu(r)=mu^2(r)lambda(r)`, complete multiplicativity of Liouville gives exactly
\[
\mu(E)\mu(n)
=
\lambda(a)\lambda(k)\lambda(x)\lambda(c-x)
\mu^2(x/k)\mu^2((c-x)/a).
\tag{595.32}
\]
Moreover
\[
(k/E)^{i\tau}=k^{2i\tau}x^{-i\tau}.
\tag{595.33}
\]
Hence each fixed-`k` block is a **selected fixed-target reflected Liouville correlation**, with the indispensable divisibility and squarefree component selectors retained. `checker.py` verifies (595.32) in 12,609 finite nonzero-Mobius instances.

This is precisely why a theorem for the whole unselected reflection cannot be assigned to the H4 component.

---

## 7. Current-literature interface audit

### Guo 2026

Jizhou Guo, `arXiv:2608.23500`, proves an all-scale **logarithmically weighted** two-point Liouville estimate uniformly for additive shifts `h <= (log x)^kappa`, `kappa<1/700`. The paper explicitly notes that it does not prove ordinary Cesaro two-point Chowla. G595 is unweighted, fixed-target, carries a growing affine coefficient `k`, and imposes squarefree/divisibility component selectors. **No direct attachment.**

### Tao--Teravainen almost-all-scales Chowla

`arXiv:1809.02518` proves unweighted two-point Chowla at almost all scales, not every adversarial fixed scale. G595 cannot discard the fixed Goldbach target because an adversarial fixed scale may lie in the exceptional set left by an almost-all-scales theorem. **Wrong quantifier.**

### Mangerel fixed reflection

Mangerel, `arXiv:2404.12117`, proves for all sufficiently large `N`
\[
\left|\sum_{n<N}\lambda(n)\lambda(N-n)\right|<N-1.
\]
This is strict non-extremality, not `o(N)`, and it concerns the whole reflection rather than the selected component (595.32). **Correct geometry, insufficient saving/component control.**

### Lichtman shifted primes

Lichtman, `arXiv:2009.08969`, describes fixed-shift Mobius cancellation on primes as conjectural and proves cancellation after averaging shifts. G595 has a fixed adversarial reflection and no free shift average. **No direct attachment.**

### Quantitative Gowers uniformity

Tao--Teravainen `arXiv:2107.02158` supplies quantitative Gowers uniformity and the Vaughan decomposition source used above, but the second Mobius affine form in (595.29) is not a fixed-complexity nilsequence coefficient to which their theorem can simply be applied. Early Cauchy would erase the sign whose correlation must be controlled. **Decomposition interface yes; Type-II theorem no.**

No source-legal published theorem found in this audit gives arbitrary-log cancellation for (595.27) uniformly at every fixed adversarial target.

---

## 8. Sharpened successor theorem

Let `L=log N`. After G595, a pointwise theorem at `tau=0` is unnecessarily strong.

A sufficient pointwise successor, stronger than strictly necessary but clean, is:

> For every `A>0` and fixed legal localizer complexity, choose fixed `J,D,B`. Uniformly for every maintained primitive H4 row `(a,c)=1`, every live dyadic block with
> \[
> E_0>Y^{1/2}L^{-B},
> \qquad
> L^{-J}\le|\tau|\le L^D,
> \]
> prove
> \[
> \boxed{
> T_\tau(a,c;K,E_0,Y)\ll_A YL^{-A}
> }
> \tag{595.34}
> \]
> with all physical squarefree/gcd/localizer selectors retained.

A weaker and more natural theorem may keep the outer `u`-sum signed and prove only the restored aggregate
\[
\boxed{
\sum_{u\asymp X}
\mu(u)\mu(g_u)g_u^{-i\tau}
T_\tau(a_u,c_u;K_u,E_u,Y_u)
\ll_A XYL^{-A}
}
\tag{595.35}
\]
uniformly on the punctured tau range. This avoids demanding cancellation row-by-row when the physical problem only needs the signed outer family.

Even weaker, because the physical cell is an integral, one could seek an integrated estimate against the actual `\widehat F_{u,n}(tau)` rather than the pointwise supremum in (595.35).

Equations (595.34)--(595.35) are sharper than the old “all-tau ratio-projector theorem” in two ways:

1. the zero and ultra-small tau window has already been removed unconditionally; and
2. the entire residual Type-I modulus range has already been removed by a primary-source-certified theorem.

The unresolved theorem is therefore genuinely the **punctured-frequency, root-scale, fixed-determinant two-Mobius Type-II core**.

---

## 9. Classification ledger

| Claim | G595 status |
|---|---|
| all-tau algebraic primitive collapse (595.4) | **PROVED independently in G595** |
| Route256 globally hostile-certified | **NO; keep candidate pending assigned duplicate** |
| `P_1^(tau)=Lambda_tau*h_tau` and explicit `h_tau` | **PROVED exact** |
| `h=1` prime face survives for every tau | **PROVED exact** |
| central `|tau|<=L^-J` physical Mellin slice | **PROVED arbitrary-log negligible** |
| far `|tau|>L^D` Fourier tail | **PROVED arbitrary-log negligible** |
| primitive divisor `E<=sqrt(Y)L^-B` | **PROVED using primary Mobius-BV** |
| Vaughan Type-I below induced root modulus | **covered by same BV mechanism** |
| balanced Type-II affine parameterization | **PROVED exact** |
| selected reflected-Liouville representation | **PROVED exact** |
| present theorem closes balanced Type II | **NO** |
| whole H4 deletion | **NO** |
| binary Goldbach | **OPEN** |

## Bottom line

G595 does not close H4. Its main new contribution is to remove an unnecessary theorem burden: **physical factor localization does not require control of the hard zero-twist projector pointwise.** Smooth Mellin inversion lets one discard an arbitrary logarithmic neighborhood of `tau=0` by measure alone, while classical Mobius BV deletes the residual Type-I modulus range. What remains is a much narrower theorem interface: (595.27) on the punctured frequency range (595.1), outside the root-minus-log BV range, at one fixed determinant `c`.

**Goldbach remains OPEN.**

