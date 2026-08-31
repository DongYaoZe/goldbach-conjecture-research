# G612 RESULT — punctured H4 Type-II: target-gcd descent, BV re-entry, and tau-gauge no-go

Date: 2026-08-31
Durable child: `goldbach-g612-260831`
Logical session: `s_4ab0dc42425418bace968214`

## Verdict

**PARTIAL POSITIVE REDUCTION / NO H4 CLOSURE.**

G612 independently rederives the candidate Route272 punctured-frequency reduction and then obtains a new exact Type-II anatomy on the primitive centered q=1 H4 core.

The main positive result is a two-stage fixed-target gcd descent. From

\[
kE+an=c,\qquad (a,c)=1,
\]
on nonzero Möbius support, define

\[
\boxed{d=(E,c),\qquad e=(k,c/d).}
\]

Then d and e are squarefree, `(d,e)=1`, and after

\[
E=dE_1,\quad k=e k_2,\quad n=de n_2,\quad c=de c_2,
\]
one has the exact primitive equation

\[
\boxed{k_2E_1+an_2=c_2}
\]
with

\[
\boxed{(E_1,c_2)=(k_2,c_2)=(a,c_2)=(a,k_2)=1,}
\]

\[
(de,E_1n_2)=1,
\]
and exact sign/phase transport

\[
\boxed{
\mu(E)\mu(n)(k/E)^{i\tau}
=
\mu(e)\mu(E_1)\mu(n_2)
(e/d)^{i\tau}(k_2/E_1)^{i\tau}.
}
\]

This yields two unconditional component deletions:

1. for every fixed `eta>0`, all packets with
   \[
   \boxed{de\ge Y^\eta}
   \]
   are fixed-power negligible by absolute one-count sparsity;
2. the descended packet returns to the source-legal Möbius Type-I range whenever
   \[
   \boxed{
   \frac d e\ge \frac{E_0^2}{Y}(\log N)^{2B},
   }
   \]
   and is then arbitrary-log negligible by Murty--Vatwani/Siebert--Wolke.

Thus the true hard Type-II survivor may be restricted, for every fixed eta, to

\[
\boxed{
 de<Y^\eta,\qquad
 d/e<(E_0^2/Y)(\log N)^{2B},
}
\]
plus the displayed primitive target conditions.

G612 also proves a structural no-go: for `|tau|<=log^D N`, the phase `(k/E)^{i tau}` is a reversible smooth gauge. Hence a theorem uniform over arbitrary legal smooth weights at punctured tau is no easier than the corresponding `tau=0` Type-II theorem. Any genuine use of the puncture must retain the **actual tau integral/Fourier kernel**, rather than seek pointwise tau cancellation after forgetting that kernel.

No complete punctured-frequency deletion is obtained. The exact `h_tau(1)=1` face leaves the twisted reflected prime--Möbius core. **Goldbach remains OPEN.**

---

## 1. Independently rederived punctured-frequency reduction

For the primitive projector

\[
\mathcal P_1^{(\tau)}(m)
=\sum_{kE=m}\mu(E)(\log k)(k/E)^{i\tau},
\]
one ratio cell has an exact Fourier representation

\[
\boxed{
\mathcal P_{1,\mathrm{cell}}(m)
=
\int_{\mathbb R}
\widehat F_m(\tau)\mathcal P_1^{(\tau)}(m)\,d\tau.
}
\tag{1}
\]

There is no singular `1/tau` factor. Legal cell smoothness gives

\[
|\widehat F_m(\tau)|\ll (\log N)^{C_0},
\qquad
|\widehat F_m(\tau)|
\ll_R(\log N)^{C_R}(1+|\tau|)^{-R}.
\]

Also

\[
|\mathcal P_1^{(\tau)}(m)|\le\tau(m)\log m.
\]

For a primitive affine row `m=c-an`, `(a,c)=1`,

\[
\sum_{n\asymp Y}\tau(c-an)
\ll Y\log(2c)+\sqrt c.
\]

On the maintained heavy H4 bulk, `c\asymp aY`, `a=N^{o(1)}`, and Y is macroscopic. Therefore, after paying the deterministic outer u-family at natural size X,

- `|tau|<=L^{-J}` is `O_A(XYL^{-A})` once J is chosen sufficiently large;
- `|tau|>L^D` is `O_A(XYL^{-A})` after taking D and the Fourier integration-by-parts order sufficiently large.

Hence the candidate Route272 puncture is independently reproduced:

\[
\boxed{L^{-J}\le|\tau|\le L^D,\qquad L=\log N.}
\tag{2}
\]

This is a proved component reduction, not an H4 theorem.

---

## 2. Exact `Lambda_tau*h_tau` decomposition

For `Re s>1`,

\[
\sum_m\frac{\mathcal P_1^{(\tau)}(m)}{m^s}
=-\frac{\zeta'(s-i\tau)}{\zeta(s+i\tau)}.
\]

With

\[
\Lambda_\tau(n)=\Lambda(n)n^{i\tau},
\]
define h_tau by

\[
\sum_n h_\tau(n)n^{-s}
=\frac{\zeta(s-i\tau)}{\zeta(s+i\tau)}.
\]
Then

\[
\boxed{
\mathcal P_1^{(\tau)}=\Lambda_\tau*h_\tau,
}
\tag{3}
\]
where

\[
\boxed{
h_\tau(n)
=n^{i\tau}\sum_{d|n}\mu(d)d^{-2i\tau}
=n^{i\tau}\prod_{p|n}(1-p^{-2i\tau}).
}
\tag{4}
\]

In particular

\[
|h_\tau(n)|\le\tau(n),
\]
and for `n>1`,

\[
|h_\tau(n)|\ll |\tau|\log n\,\tau(n).
\tag{5}
\]

But

\[
\boxed{h_\tau(1)=1,}
\]
so every tau contains the exact face

\[
\boxed{\Lambda(m)m^{i\tau}.}
\tag{6}
\]

Thus opening h_tau cannot itself eliminate the reflected prime--Möbius obstruction.

---

## 3. Pointwise tau-gauge lemma

On one live Type-II tensor define

\[
T_\tau[W]
=\sum_{kE+an=c}
\mu(E)\mu(n)(\log k)(k/E)^{i\tau}W(k,E,n).
\]

Put

\[
W_\tau(k,E,n)=(k/E)^{i\tau}W(k,E,n).
\]
Then exactly

\[
\boxed{T_\tau[W]=T_0[W_\tau].}
\tag{7}
\]

For `|tau|<=L^D`, multiplication by `(k/E)^{+/-i tau}` changes every fixed normalized smooth seminorm by only a fixed power of L. Therefore it is a bijection, up to the permitted polylog seminorm budget, on the legal localizer class.

Consequently:

\[
\boxed{
\text{a coefficient-uniform pointwise punctured-tau theorem}
\Longleftrightarrow
\text{the corresponding tau=0 theorem},
}
\tag{8}
\]
up to fixed changes in log-loss constants.

The same applies to the h=1 face `(c-an)^{i tau}` on the physical support.

This is why G612's final theorem target keeps the actual Fourier kernel and tau integration. Treating tau as merely a pointwise extra oscillation loses the only feature that distinguishes the punctured representation from tau=0.

**Classification:** proved algebraic/smooth no-go.

---

## 4. A low-punctured component simplifies to the prime face

Directly,

\[
|\mathcal P_1^{(\tau)}(m)-\Lambda(m)|
\ll |\tau|(\log m)^2\tau(m).
\tag{9}
\]

More specifically, from (3)--(5),

\[
\boxed{
|\mathcal P_1^{(\tau)}(m)-\Lambda_\tau(m)|
\ll |\tau|(\log m)^2\tau_3(m).
}
\tag{10}
\]

An elementary divisor hyperbola on `(a,c)=1` gives

\[
\sum_{n\asymp Y}\tau_3(c-an)
\ll Y(\log c)^2+c^{2/3}(\log c)^{O(1)}.
\tag{11}
\]

Hence for `|tau|<=L^{-M}`,

\[
\sum_{n\asymp Y}
|\mathcal P_1^{(\tau)}(c-an)-\Lambda_\tau(c-an)|
\ll
L^{-M}\bigl(YL^4+c^{2/3}L^{O(1)}\bigr).
\tag{12}
\]

Since Y is macroscopic and `c\asymp aY` with subpower a, the second term is power-smaller. After choosing M with enough spare logs, the **nontrivial h_tau tail** is arbitrary-log negligible.

Thus, when J>M, the nonempty punctured subband

\[
L^{-J}\le|\tau|\le L^{-M}
\]
can be reduced to the twisted prime face (plus the already separated ordinary center). This is not a frequency deletion: the surviving prime face is precisely the hard object from (6), and its twist is gauge-removable by Section 3.

**Classification:** proved component simplification / hardness transfer.

---

## 5. New exact two-stage target-gcd descent

Work on a nonzero Möbius Type-II tuple

\[
kE+an=c,\qquad(a,c)=1.
\tag{13}
\]

### First forced gcd

Let

\[
d=(E,c).
\]
Then d divides n. Since E,n are squarefree, d is squarefree. Write

\[
E=dE_1,\qquad n=dn_1,\qquad c=dc_1.
\]
Then

\[
kE_1+an_1=c_1,
\]

\[
(d,E_1n_1)=1,\qquad(E_1,c_1)=1,
\]
and

\[
\boxed{
\mu(E)\mu(n)=\mu(E_1)\mu(n_1).
}
\tag{14}
\]

### Second forced gcd

Let

\[
e=(k,c_1).
\]
A populated tuple has `(a,k)=1`, so e divides n1. Hence e is squarefree. Moreover `(d,e)=1`; otherwise a common prime would divide d and n1, contradicting `(d,n1)=1`.

Write

\[
k=e k_2,\qquad n_1=e n_2,\qquad c_1=e c_2.
\]
Then

\[
\boxed{k_2E_1+an_2=c_2,}
\tag{15}
\]
with

\[
\boxed{
(E_1,c_2)=(k_2,c_2)=(a,c_2)=(a,k_2)=1,
}
\tag{16}
\]

\[
(de,E_1n_2)=1.
\tag{17}
\]

The complete sign and ratio phase become

\[
\boxed{
\mu(E)\mu(n)(k/E)^{i\tau}
=
\mu(e)\mu(E_1)\mu(n_2)
(e/d)^{i\tau}(k_2/E_1)^{i\tau}.
}
\tag{18}
\]

The first forced gcd d has disappeared from the Möbius sign because its two copies cancel; the second gcd e survives as exactly one Möbius sign. The divisor phase `(e/d)^{i tau}` has modulus one. This is a deterministic one-count partition, not a new family.

`CHECKER.py` validates (13)--(18) and every displayed gcd assertion on **18,739** populated finite tuples.

**Classification:** new proved exact structural lemma.

---

## 6. New unconditional fixed-power deletion: `de` large

On a balanced live block,

\[
K E_0\asymp aY\asymp c.
\tag{19}
\]

For a fixed `(d,e)` packet, the descended lengths are

\[
\boxed{
K'=K/e,\qquad
E'=E_0/d,\qquad
Y'=Y/(de),\qquad
c'=c/(de),
}
\tag{20}
\]
with

\[
K'E'\asymp aY'\asymp c'.
\]

For fixed k2, the final solutions form

\[
E_1=E_{1,*}+at,\qquad
n_2=n_{2,*}-k_2t
\]
with

\[
|I_{d,e}|
\asymp
\min(E_0/(ad),Y/(dK)).
\tag{21}
\]

There are `O(K/e)` possible k2. Therefore, even absolutely,

\[
\boxed{
|T_{\tau;d,e}|
\ll \frac{Y}{de}L^{O(1)}.
}
\tag{22}
\]

The possible `(d,e)` states come from the fixed target and number at most `tau(c)^2=N^{o(1)}`. Thus for every fixed `eta>0`,

\[
\boxed{
\sum_{de\ge Y^\eta}|T_{\tau;d,e}|
\ll Y^{1-\eta}N^{o(1)}.
}
\tag{23}
\]

After restoring the deterministic outer u-family at natural size X, the same fixed N-power saving remains. Hence

\[
\boxed{de\ge Y^\eta}
\]
is an unconditional Type-II component deletion, uniformly for the full material range `|tau|<=L^D`.

No Möbius cancellation is used in (23), so no sign budget is consumed.

**Classification:** new proved unconditional component deletion.

---

## 7. New arbitrary-log deletion: descended Type-I re-entry

The directly audited Murty--Vatwani Proposition 3 states that, for every A, there is B such that Möbius has maximal Bombieri--Vinogradov cancellation through

\[
q\le x^{1/2}(\log x)^{-B},
\]
with maxima over all residue classes and all endpoints.

After the fixed-power product deletion, fix for instance any `eta<1/2`, so `de<Y^eta` on the only packets still needing this step and hence `log(Y/(de))\asymp log N`. Apply the theorem to the descended equation (15), treating E1 as modulus and n2 as the Möbius progression variable. The relevant lengths are

\[
E_1\asymp E_0/d,\qquad
n_2\asymp Y/(de).
\]

The phase, logarithm and inherited tensor weight have only fixed-polylog variation for `|tau|<=L^D`. For each fixed `(d,e)` the primary maximal BV theorem therefore gives an error of natural size `Y/(de)` times an arbitrarily large negative power of `L`, whenever

\[
\boxed{
\frac{E_0}{d}
\le
\left(\frac{Y}{de}\right)^{1/2}L^{-B}.
}
\tag{24}
\]

Equivalently,

\[
\boxed{
\frac d e
\ge
\frac{E_0^2}{Y}L^{2B}.
}
\tag{25}
\]

Put

\[
\Theta:=E_0^2/Y.
\]
Then (25) says that sufficiently E-heavy target gcd pushes the descendant back below its **own** square-root Type-I boundary.

The restoration over all target-divisor states is still only polylogarithmic at the error scale. Indeed `d|c`, `e|c/d`, and, by the elementary harmonic bound,
\[
\sum_{d|c}\sum_{e|c/d}\frac1{de}
\le
\left(\sum_{r|c}\frac1r\right)^2
\le (1+\log c)^2.
\tag{25a}
\]
Hence the fixed-state `Y/(de)L^{-A'}` errors sum to `YL^{-A}` after reserving two plus the fixed localizer number of logarithms in `A'`. In particular no `N^{o(1)}` target-divisor multiplicity is charged against a logarithmic theorem.

This is stronger than the fixed-power sparsity deletion near the original root: if `Theta` is only polylogarithmic, a merely polylogarithmic imbalance `d/e` already triggers arbitrary-log Möbius BV even though `de` is below every fixed power.

Therefore, for every fixed eta, the genuine Type-II survivor may be restricted to

\[
\boxed{
 de<Y^\eta,\qquad
 d/e<\Theta L^{2B},
}
\tag{26}
\]
plus the primitive conditions (16)--(17).

Conceptually, after deleting `de>=Y^eta` for each fixed eta, only `de=Y^{o(1)}` target-gcd anatomy can remain hard.

**Classification:** new literature-dependent proved component deletion; the only positive external input is the directly audited Möbius BV theorem.

---

## 8. Why Vaughan/Heath--Brown and ordinary dispersion still stop at Type II

The Tao--Teräväinen primary source records the standard Vaughan interface: Lambda is a sum of Type-I pieces and a genuine divisor-bounded Type-II piece, and Mu has an analogous Type-I/Type-II decomposition.

For the H4 survivor:

- any newly exposed modulus below the *descended* square-root gate is already handled by Section 7;
- the Mellin powers only alter legal smooth weights;
- the `h_tau(1)=1` prime face remains exactly;
- after Type-I removal, a genuine fixed-target two-Möbius Type-II packet persists.

A positive Cauchy step does not solve it. If

\[
S_E=\sum_{n\asymp Y,\ E|c-an}\mu(n)F_E(n),
\]
then

\[
|T|^2\le E_0\sum_{E\asymp E_0}|S_E|^2,
\]
and the trivial progression count gives

\[
\sum_E|S_E|^2
\ll L^{O(1)}
\left(Y^2/E_0+Y+E_0\right).
\]
At `E_0\asymp sqrt Y`, this is exactly critical after Cauchy.

Likewise in the fixed-k affine form

\[
A_k=\sum_{t\in I_k}
\mu(E_*+at)\mu(n_*-kt)V(t),
\qquad |I_k|\asymp Y/K,
\]
the trivial second moment

\[
\sum_{k\asymp K}|A_k|^2
\ll Y^2K^{-1}L^{O(1)}
\]
returns only critical Y-scale after Cauchy.

Once either positive norm is taken, the corresponding Möbius sign cannot later be invoked again as a cancellation source.

**Classification:** exact decomposition/scale no-go; no lower bound on the true signed sum is asserted.

---

## 9. Sharpened exact survivor

For a hard target-gcd state, let

\[
K'=K/e,\qquad E'=E_0/d,\qquad Y'=Y/(de).
\]
Then the exact pointwise survivor is

\[
\boxed{
T_{\tau;d,e}
=
\mu(e)(e/d)^{i\tau}
\sum_{\substack{k_2\asymp K',E_1\asymp E',n_2\asymp Y'\\
k_2E_1+an_2=c_2}}
\mu(E_1)\mu(n_2)
\log(e k_2)(k_2/E_1)^{i\tau}
W_{d,e,\tau},
}
\tag{27}
\]
subject to

\[
(E_1,c_2)=(k_2,c_2)=(a,c_2)=(a,k_2)=1,
\]

\[
(de,E_1n_2)=1,\qquad
(d,e)=1,\qquad
 de<Y^\eta,\qquad d/e<\Theta L^{2B}.
\tag{28}
\]

Balance is still

\[
K'E'\asymp aY'\asymp c_2.
\]

This is strictly sharper than the original Route272 balanced Type-II statement: polynomial target-gcd states are gone, root-reentering gcd imbalance is gone, and both factor variables are primitive relative to the reduced fixed target.

---

## 10. Weakest natural successor theorem

Because of the gauge lemma, a uniform all-weight pointwise theorem in tau is not the right way to exploit the puncture. The most faithful target keeps the actual ratio-Fourier integral:

\[
\boxed{
\sum_{u\asymp X}\mu(u)\mu(g_u)
\int_{L^{-J}\le|\tau|\le L^D}
g_u^{-i\tau}\widehat F_{u,\bullet}(\tau)
\sum_{(d,e)\in\mathcal H_u}
T_{\tau;d,e}\,d\tau
\ll_A XYL^{-A},
}
\tag{29}
\]
where `H_u` consists only of the hard states (28), with every physical one-count selector retained.

Only this integrated formulation preserves information that cannot be gauged away pointwise.

A stronger but simpler rowwise sufficient target is a signed affine mean square. For

\[
A_{k_2}^{d,e}
=
\sum_{t\in I_{d,e}}
\mu(E_{1,*}+at)
\mu(n_{2,*}-k_2t)V(t),
\qquad
|I_{d,e}|\asymp Y/(dK),
\]
prove

\[
\boxed{
\sum_{k_2\asymp K/e}|A_{k_2}^{d,e}|^2
\ll_A
\frac{Y^2}{d^2eK}L^{-2A-C}
}
\tag{30}
\]
with enough fixed spare C to pay outer Cauchy and localizer losses.

The h=1 face implies that any successful theorem must also control the corresponding fixed-target reflected prime--Möbius component unless cancellation is kept jointly across h-faces before separation.

Equations (29)--(30) are **open theorem targets**, not established estimates.

---

## 11. Primary-source and finite validation ledger

Primary sources preserved in `outputs/G612/sources/`:

- Murty--Vatwani PDF SHA-256
  `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`;
- Tao--Teräväinen `orthogonality.tex` SHA-256
  `053E2EB33641DB6B8A6C115AF44413BC5A42ACF999F90C048E1A631562CB38EB`.

`outputs/G612/CHECKER.py` is stdlib-only and reports:

```text
PASS P1 convolution checks=720 maxerr=9.607e-15
PASS small-tau inequalities=716
PASS two-stage target-gcd descent tuples=18739
PASS gauge tuple contributions=152
```

Finite checks are diagnostic only; the displayed general identities have independent proofs in TRACE.md.

---

## 12. Parent-facing status

G612 should be integrated as a **new one-child proved H4 Type-II component reduction**, preferably assigned an independent hostile duplicate before being labeled hostile-certified.

The useful parent update is:

\[
\boxed{
\begin{array}{l}
\text{punctured Type II admits an exact two-stage target-gcd descent;}\\
\text{large }de\text{ packets are power-small;}\\
\text{large }d/e\text{ packets re-enter Möbius Type I;}\\
\text{the residual tau phase gives no pointwise advantage;}\\
\text{the remaining theorem should retain the actual tau Fourier integral.}
\end{array}}
\]

No whole H4 component, Goldbach representation theorem, or binary Goldbach proof follows.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]





