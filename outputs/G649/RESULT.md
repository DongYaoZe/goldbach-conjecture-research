# G649 RESULT — split selector survives independently; exact DFI two-block geometry and moving-level two-spectrum bottleneck; August-2026 fixed-modulus advances still miss

Date: 2026-08-31
Durable child: `goldbach-g649-260831`

## Verdict

**INDEPENDENT STRUCTURAL PASS + SHARPENED TWO-SPECTRUM THEOREM INTERFACE + CURRENT-LITERATURE NO-ATTACHMENT. No I30 closure. Goldbach remains OPEN.**

G649 obeyed the requested independence fence. Starting only from hostile-certified Route290 and its certified ancestry, it independently reconstructed the sparse shifted-level selector, CRT collapse, raw-energy ledger, same-level diagonal, and a product/split relative-trace target. This independent derivation was frozen read-only in `PROVISIONAL.md` before Route297, G633, G642, or G643 were used.

Frozen pre-Route297 SHA-256:

```text
d519306a9f4a600ae44e14ea0dc2c8a11de913239996901ff647f0308f951620
```

Post-freeze comparison agrees with G633/Route297 and the later blind/source-hostile audits G642/G643 on the central geometry. G649 then sharpens the theorem interface in two ways.

1. The coefficient-preserving DFI route forces two factorable-modulus Kloosterman blocks with common auxiliary `(q,r)`, common physical `(d,k)`, independently moving balanced factors, and—after any one-sided Kuznetsov implementation—two moving automorphic levels of size morally `q s_+` and `q s_-`. At the top DFI scale, these levels are `P^(1+o(1))`, while the common material frequency `k` itself has length `P`. Thus the missing object is not an ordinary one-spectrum large sieve: it is a **Hadamard-product / two-spectrum moving-level large sieve** retaining the common `d,k` before any positive separation.
2. A literature update through 2026-08-31 found Pascadi's newly published (21 August 2026) *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*. Its strongest illustrative balanced-composite fixed-modulus saving is of order `C^(-1/12)`. This is genuinely new technology, but the split selector makes the fixed-`C` `d`-support divisor-sparse. In the actual G649 geometry, a fixed-modulus operator saving must reach at least
   \[
   \boxed{C^{-1/4}}
   \]
   merely to beat direct Weil on the selector support. Hence the new `C^(-1/12)` technology is still quantitatively below even the local sparse-selector benchmark, before the moving-modulus/two-spectrum restoration is addressed.

The exact shortest sufficient theorem remains

\[
\boxed{
\mathfrak E_{\rm off}
\ll P^{11/2-2\delta+o(1)}
}
\tag{0.1}
\]

for some fixed `delta>0`, with both balanced coefficient arrays and all hostile-certified trims retained. This asks for a gain

\[
\boxed{P^{1/2+2\delta}}
\tag{0.2}
\]

over the raw `P^(6+o(1))` energy. The literal same-`b` diagonal is only `P^(5+o(1))` and is not the obstruction for `delta<1/4`.

No current audited theorem proves (0.1).

---

## 1. Hostile-certified starting packet

On the Route290 primitive far I30 core write

\[
a=l_1m_1,
\qquad
b=l_2m_2,
\qquad
d=a-b,
\]

with

\[
a,b\asymp P,
\qquad
l_i,m_i\asymp P^{1/2},
\qquad
(a,b)=1.
\]

The hostile-certified hard region keeps the far variables

\[
|d|,|k|>P^{3/4-\eta}
\]

and the certified small numerator/frequency gcd collars. The two balanced factor arrays remain explicit. Write their compressed but physically recoverable coefficient as

\[
\Gamma_{a,b}
=
\sum_{l_1m_1=a}
\sum_{l_2m_2=b}
\alpha_{l_1}\beta_{m_1}
\overline{\alpha'_{l_2}\beta'_{m_2}},
\]

with the inherited localizers and internal-gcd masks included.

Route269/290 gives the exact common-reciprocal shifted-level packet

\[
\boxed{
\mathcal C_{d,k}
=
\sum_b
\Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)
S(A\bar d,k;b).
}
\tag{1.1}
\]

The exterior physical factor `P/[b(b+d)]` belongs to the already-certified normalization and is restored only after the raw correlation.

No physical Mobius/kappa sign is available here: the I30 object has already passed through the inherited positive second moment.

The raw energy is

\[
\mathfrak E=
\sum_{d,k}|\mathcal C_{d,k}|^2.
\tag{1.2}
\]

Route290 certifies:

\[
\boxed{\mathfrak E_{\rm raw}\ll P^{6+o(1)}}
\tag{1.3}
\]

as the coefficient-blind scale, while the sufficient target is (0.1).

---

## 2. Independent split-selector lemma

Set

\[
c:=ab=b(b+d),
\qquad
x:=a+b=2b+d.
\]

Then identically

\[
\boxed{x^2-d^2=4c.}
\tag{2.1}
\]

Conversely, for fixed nonzero `d`, if

\[
x=\sqrt{d^2+4c}\in\mathbb Z,
\qquad x>|d|,
\qquad x\equiv d\pmod2,
\]

then

\[
\boxed{
b=(x-d)/2,
\qquad
a=(x+d)/2.
}
\tag{2.2}
\]

Thus `(d,c)` together with the positive root recovers both shifted levels uniquely. The selector is the one-count split orbit

\[
\boxed{
\mathscr S_d(c)
=1_{d^2+4c=\square}
 1_{\sqrt{d^2+4c}\equiv d\;(2)}
}
\tag{2.3}
\]

with the original dyadic/factorization masks imposed on (2.2).

Since `a=b+d`, on the physical primitive support

\[
(a,b)=1
\iff (b,d)=1
\iff(d,c)=1.
\tag{2.4}
\]

The algebra is therefore split:

\[
\boxed{\mathbf Q\times\mathbf Q,}
\]

with split trace `x=a+b`, norm `c=ab`, and discriminant

\[
x^2-4c=(a-b)^2=d^2.
\]

It is not an irreducible real-quadratic norm family.

### Independent finite guardrail

Before Route297 was opened, `check_selector.py` verified:

- 2,802 forward selector tuples;
- 1,232 converse selector tuples;
- 10,584 direct CRT Kloosterman identities;
- maximum floating CRT discrepancy `<5.1e-14`;
- the primitive gcd equivalence;
- the raw/target/diagonal exponent ledger.

Final diagnostic line:

```text
G649 SELECTOR CHECKS PASS
```

These finite checks are diagnostic only; (2.1)--(2.4) are exact algebraic identities.

---

## 3. CRT collapse and why it must not erase the selector

Since `(a,b)=1` and `(d,ab)=1`, the common reciprocal CRT identity is

\[
\boxed{
S(A\bar d,k;a)S(A\bar d,k;b)
=S(Ad,k;ab).
}
\tag{3.1}
\]

Hence

\[
\mathcal C_{d,k}
=
\sum_x
B_d(x,k)
S\!\left(Ad,k;\frac{x^2-d^2}{4}\right),
\tag{3.2}
\]

where

\[
B_d(x,k)
=
\Gamma_{(x+d)/2,(x-d)/2}
W_{(x+d)/2,(x-d)/2}(k)
\]

and the sum keeps the parity, positivity, balanced-product, internal-gcd, and far-support restrictions.

Equation (3.2) is not an arbitrary sparse-modulus Kloosterman sum. The coefficient still knows the two independently factorized levels

\[
(x+d)/2,\qquad(x-d)/2,
\]

and the modulus lies on the split hyperbola

\[
(x-d)(x+d)=4c.
\]

Replacing this by all `c~P^2` loses a full `P` of selector sparsity and destroys the two balanced arrays.

---

## 4. Energy diagonal and exact deficit

Open (1.2). With `b_1=b_2`, the hostile-certified same-level diagonal has

\[
\boxed{
\mathfrak E_{\rm diag}\ll P^{5+o(1)}.
}
\tag{4.1}
\]

Indeed there are `P^(3+o(1))` choices of `(d,k,b)`, and the square of the two-Kloosterman product has the central Weil scale `P^(2+o(1))`.

For every fixed

\[
0<\delta<1/4,
\]

\[
5<\frac{11}{2}-2\delta.
\]

Thus the diagonal is strictly below the sufficient target.

The live object is the off-diagonal

\[
\begin{aligned}
\mathfrak E_{\rm off}
={}&
\sum_{d,k}
\sum_{b_1\ne b_2}
\Gamma_{b_1+d,b_1}
\overline{\Gamma_{b_2+d,b_2}}
W_1\overline W_2\\
&\times
S(A\bar d,k;b_1+d)S(A\bar d,k;b_1)
\overline{S(A\bar d,k;b_2+d)S(A\bar d,k;b_2)}.
\end{aligned}
\tag{4.2}
\]

The raw-to-target deficit is exactly

\[
6-\left(\frac{11}{2}-2\delta\right)
=
\boxed{\frac12+2\delta}.
\tag{4.3}
\]

So the new analytic theorem must recover slightly more than a square-root-of-`P` energy gain.

---

## 5. Correct coefficient-preserving DFI separation

The direct square-selector equation

\[
x^2-d^2-4c=0
\]

has scale `P^2` and would lead to DFI modulus of size `P`. This is algebraically valid and was recorded in the independent provisional, but it is not the shortest coefficient-preserving route.

Keep the balanced factors before CRT:

\[
a=s_+c_+,
\qquad
b=s_-c_-,
\qquad
s_\pm,c_\pm\asymp P^{1/2}.
\]

Then the exact shift equation is

\[
\boxed{
F=s_+c_+-s_-c_--d=0.
}
\tag{5.1}
\]

### Primary-source delta symbol

G649 directly inspected Assing--Blomer--Li, *Uniform Titchmarsh divisor problems*, primary TeX

```text
outputs/G616/sources/assing_blomer_li_2005.13915.tex
SHA-256 d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be
```

Their Lemma `lem4` recalls the Duke--Friedlander--Iwaniec delta symbol: for `|n|<<T`,

\[
\delta_{n=0}
=
\sum_{q\ll T^{1/2}}\frac1q
\sum_{r\bmod q}^{*}
 e_q(rn)\Delta_q(n),
\tag{5.2}
\]

with

\[
\Delta_q^{(j)}(n)\ll_j T^{-1/2}|n|^{-j}.
\]

Since (5.1) has scale `T~P`, the coefficient-preserving auxiliary conductor is

\[
\boxed{q\ll P^{1/2+o(1)}}.
\tag{5.3}
\]

The additive character factors exactly:

\[
\boxed{
 e_q(rF)
=e_q(-rd)
 e_q(rs_+c_+)
 e_q(-rs_-c_-).
}
\tag{5.4}
\]

After a Fourier/Mellin separation of the smooth delta weight—with its transform norm explicitly required to be charged, not silently declared free—the two geometric sides are

\[
\boxed{
\mathcal K^{\pm}_{q,r}(d,k;\xi)
=
\sum_{s,c\asymp P^{1/2}}
\alpha_s^{\pm}\beta_c^{\pm}
V^{\pm}_{d,k,q,\xi}(s,c)
 e_q(\pm rsc)
 S(A\bar d,k;sc).
}
\tag{5.5}
\]

Both balanced arrays remain visible. The plus and minus blocks share the same

\[
\boxed{q,r,d,k.}
\tag{5.6}
\]

This is the exact pretrace object a successful product-GL2 construction must accept.

---

## 6. What a genuine one-side Kuznetsov would have to produce

The ABL primary proof makes the relevant single-spectrum geometry concrete. Its spectral quantities involve Fourier coefficients

\[
\rho_{f,\mathfrak a}(n)
\]

at cusps `\mathfrak a\in\{\infty,1/s\}`, and the proof of `thm-dr` produces spectra at levels of the shape

\[
Q_{\rm spec}=qrs,
\]

with `1/s` as a moving cusp. In the G649 one-side analogue, after residue decomposition of the DFI twist and freezing one balanced factor `s`, the natural level is morally

\[
\boxed{Q_\pm\asymp q s_\pm}
\tag{6.1}
\]

(up to exact gcd/nebentypus descendants that a future theorem must state explicitly).

Since

\[
q\le P^{1/2+o(1)},
\qquad
s_\pm\asymp P^{1/2},
\]

the top levels satisfy

\[
\boxed{Q_\pm\asymp P^{1+o(1)}}.
\tag{6.2}
\]

The common material frequency has length

\[
\boxed{k\asymp P,}
\tag{6.3}
\]

so at top conductor the shared `k`-sequence is itself level-length.

A formal one-side transform would therefore have the shape

\[
\mathcal K^+_{q,r}(d,k)
\rightsquig
\sum_{s_+}
\sum_{f_+\in\mathcal B(qs_+)}
\mathcal A^+_{f_+,s_+}(q,r,d)
\rho_{f_+,1/s_+}(k),
\tag{6.4}
\]

and similarly for `-`. The coefficient `\mathcal A^+` must still contain the arbitrary second balanced array `\beta_{c_+}`, the delta twist, all local masks, and the relevant Bessel transform.

Current ordinary Kuznetsov does **not** give (6.4) as a ready-made identity with arbitrary arithmetic weights simultaneously on both factors `s_+,c_+`; this is the first theorem-interface gap.

If one nevertheless grants a source-legal factorable-modulus transform of this form, substituting both sides into the delta-separated packet forces the common-`k` product

\[
\boxed{
\rho_{f_+,1/s_+}(k)
\overline{\rho_{f_-,1/s_-}(k)}.
}
\tag{6.5}
\]

The spectral object is therefore a Hadamard product of two GL2 Fourier sequences on two independently moving but common-`q`-correlated levels.

This is the second, deeper gap: applying ordinary spectral large sieves separately to `f_+` and `f_-` destroys the common `(q,r,d,k)` covariance and returns the coefficient-blind critical scale.

---

## 7. Exact missing two-spectrum bilinear form

Suppress only standard Bessel/delta transform variables. The spectral image forced by (5.5), if a factorable-modulus Kuznetsov is constructed, has the structural form

\[
\boxed{
\begin{aligned}
\mathscr B(d,k)
={}&
\sum_{q\ll P^{1/2}}\frac1q
\sum_{r\bmod q}^{*}e_q(-rd)
\sum_{s_+,s_-\asymp P^{1/2}}
\sum_{\substack{f_+\in\mathcal B(qs_+)\\f_-\in\mathcal B(qs_-)}}
\Omega_{q,r,d}(f_+,s_+;f_-,s_-)\\
&\qquad\qquad\times
\rho_{f_+,1/s_+}(k)
\overline{\rho_{f_-,1/s_-}(k)}.
\end{aligned}
}
\tag{7.1}
\]

Here `Omega` is not an arbitrary coefficient: it is the transform of the two original independent balanced arrays and must retain all inherited gcd/localizer data. Continuous and holomorphic spectra must be included alongside Maass forms.

The **shortest spectral theorem** is a moving-level product-spectrum large sieve strong enough to imply

\[
\boxed{
\sum_{d,k}|\mathscr B_{\rm off}(d,k)|^2
\ll P^{11/2-2\delta+o(1)}.
}
\tag{7.2}
\]

Equivalently, compared with separate coefficient-blind spectral energies, it must produce

\[
\boxed{P^{-1/2-2\delta}}
\tag{7.3}
\]

of extra covariance gain.

This formulation is sharper than the phrase “two Kuznetsovs”: it identifies the missing estimate as a **common-`d,k` Hadamard-product spectral large sieve across two moving cusp/level families**.

No audited current theorem has this interface.

---

## 8. Assing--Blomer--Li: exact source-level mismatch

G649 directly inspected ABL Theorem `thm-dr`. It treats a one-spectrum Kloosterman-fraction family with:

- one arbitrary coefficient `b_{n,r,s}`;
- a smooth compactly supported function `g(c,d,n,r,s)` with derivative bounds in both modulus coordinates;
- arithmetic progressions modulo `q`;
- an explicit outside factor
  \[
  q^{3/2}.
  \]

The theorem's proof uses one Kuznetsov spectrum and Fourier coefficients at cusp `1/s`.

For G649, three mismatches occur simultaneously.

1. `\beta_c` in (5.5) is an arbitrary arithmetic balanced-factor coefficient on a variable that the ABL theorem expects to lie in the smooth modulus weight.
2. `e_q(rsc)` is an arithmetic product twist. Decomposing it into residue classes activates the progression modulus; at `q~P^(1/2)` the printed outside factor alone is
   \[
   \boxed{q^{3/2}=P^{3/4}}.
   \]
   This is a genuine tax, though not by itself an impossibility theorem because the remaining `K` factor also changes.
3. Treating `+` and `-` blocks separately erases the common `(q,r,d,k)` correlation which (7.3) must exploit.

Thus current ABL does not prove (7.2). This is a source-level black-box mismatch, not a claim that a new refinement of its machinery cannot work.

---

## 9. August 2026 Pascadi non-abelian amplification: close scale, wrong selector density

A current-literature search located:

> Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, Geometric and Functional Analysis, published 21 August 2026; arXiv:2511.08445.

The publisher's current primary article states Theorem 1.1 for a fixed modulus `C` and arbitrary sequences in argument intervals `M,N<=C^(1/2+o(1))`, giving generally

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;C)
\ll
\|\alpha\|\|\beta\|C^{1-1/700+o(1)},
\tag{9.1}
\]

with stronger forms under additional hypotheses. Theorem 7.1 exploits a factorization of `C`; the paper highlights a saving as strong as

\[
\boxed{C^{-1/12}}
\tag{9.2}
\]

for products of two primes of comparable size in the balanced `sqrt(C)` argument range.

This is relevant enough to require a fresh audit, but it still does not attach to the split selector.

### 9.1 Exact fixed-modulus sparsity calculation

Use the CRT modulus from (3.1):

\[
C=ab\asymp P^2.
\]

For fixed `C`, the selector condition `ab=C`, `a-b=d` leaves at most divisor-many allowed `d`:

\[
R_C:=\#\{d:\mathscr S_d(C)=1\}
\le\tau(C)=P^{o(1)}.
\tag{9.3}
\]

The `k` interval still has length `P=\sqrt C`. Therefore

\[
\|\alpha\|\ll P^{o(1)},
\qquad
\|\beta\|\asymp P^{1/2+o(1)}.
\]

A hypothetical fixed-modulus operator saving `C^{-\eta}` gives exponent

\[
P^{1/2}\,(P^2)^{1-\eta}
=
\boxed{P^{5/2-2\eta}}.
\tag{9.4}
\]

But direct Weil on the actual selector rows is only

\[
R_C\cdot P\cdot \sqrt C
=
\boxed{P^{2+o(1)}}.
\tag{9.5}
\]

Thus a fixed-`C` operator theorem begins to improve the actual sparse-selector bound only when

\[
5/2-2\eta<2,
\]

i.e.

\[
\boxed{\eta>1/4.}
\tag{9.6}
\]

The favorable current `eta=1/12` gives

\[
\boxed{P^{7/3+o(1)}},
\tag{9.7}
\]

still worse than (9.5). The generic `eta=1/700` is weaker still.

Therefore the newest composite-modulus bilinear breakthrough does not even beat fixed-modulus Weil after the G649 selector is imposed; it cannot supply the global moving-modulus energy gain (0.2).

This is a quantitative interface failure, not a criticism of the theorem: its strength is designed for dense argument boxes, while the G649 fixed-modulus selector is extremely sparse.

---

## 10. Other current spectral/relative-trace comparisons

### 10.1 Hu--Petrow--Young 2026 generalized PGL2 PBK

Hu, Petrow and Young, *A generalized PGL(2) Petersson/Bruggeman-Kuznetsov formula for analytic applications*, Forum of Mathematics, Sigma 14 (2026), e27, develops a highly flexible **one-PGL2** relative-trace/PBK formula with specified nonarchimedean local components and proves an optimal large sieve for the resulting automorphic families.

This is important modern evidence that much richer local test functions can be built into a Kuznetsov formula. But the published theorem is still a one-spectrum PGL2 formula with fixed pure-tensor local test data. G649 requires two independently moving balanced global modulus arrays tied by (5.1), a common DFI pair `(q,r)`, and the product-spectrum covariance (6.5). No theorem in the audited statement supplies that product-GL2 coupling.

### 10.2 Knightly--Li

Knightly--Li, arXiv:1202.0189, gives an adelic realization of Kuznetsov as a relative trace formula on one `GL(2)/Q`, with an additional Hecke-eigenvalue insertion. This validates the relative-trace language, but it does not by itself provide two moving shifted levels and the common-parameter product spectrum required by (7.1).

### 10.3 Blomer--Risager--Shparlinski 2025

Their 2025 triple-Kloosterman theorem gives strong averages of

\[
\sum_{m\sim M}\sum_{n\sim N}
\left|\sum_{c\le X}S(m,n;c)\right|
\]

and a corresponding second moment. The modulus sum is unweighted/smooth in the sense of their theorem and does not accept the G649 arbitrary split-selector coefficient carrying both balanced factorizations. Enlarging to the full modulus interval destroys the selector. Hence it is a useful benchmark, not a legal attachment.

### 10.4 Pascadi 2026 exceptional spectral large sieves

Recent composite-level spectral-large-sieve improvements, including Pascadi's 2026 exceptional-Maass work and the applications of the non-abelian amplification paper, can improve exceptional-spectrum losses for suitably composite levels. They do not furnish the base full-spectrum pair covariance (7.3). Even eliminating all exceptional forms would leave the ordinary two-spectrum correlation at its coefficient-blind scale.

---

## 11. Why a one-spectrum or separate-two-spectrum proof saturates

The DFI blocks (5.5) are not independent: their useful arithmetic information is precisely that they share

\[
q,r,d,k.
\]

If one applies Cauchy before exploiting this common data, one obtains a product of positive one-side norms. That is the spectral analogue of replacing the split off-diagonal by coefficient-blind energy, and it restores the raw `P^(6+o(1))` scale.

In the moving-level language, separate spectral large sieves control

\[
\sum_{f_+}
\left|\sum_k a_k\rho_{f_+,1/s_+}(k)\right|^2
\]

and the analogous minus spectrum independently. What is missing is control of the *same* `k` under the product weight

\[
\rho_{f_+,1/s_+}(k)
\overline{\rho_{f_-,1/s_-}(k)}
\]

while simultaneously keeping the common `d`/DFI phase. The desired extra gain is (7.3).

This is a genuine Rankin--Selberg-flavored covariance problem, but invoking ordinary Rankin--Selberg bounds form-by-form does not sum the two moving spectral families with the required power saving.

---

## 12. Shortest future theorem statement

The safest successor does not assume a particular trace-formula implementation.

### Direct geometric form

For some fixed `epsilon>0`, uniformly over every hostile-certified Route290 trimmed tensor and fixed adversarial numerator,

\[
\boxed{
\sum_{d,k}
\left|
\sum_b
\Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b)
\right|^2
\ll P^{11/2-\epsilon+o(1)}.
}
\tag{12.1}
\]

Taking `epsilon=2delta` is exactly sufficient.

### Spectral form

A product-GL2 proof may instead establish a factorable-modulus Kuznetsov transform for (5.5) and then a moving-level two-spectrum large sieve of the form (7.2), producing an extra

\[
P^{-1/2-\epsilon}
\]

relative to separate positive spectral energies.

The theorem must remain uniform in:

- common DFI `q,r`;
- common far `d,k`;
- both independent balanced coefficient arrays;
- moving cusps/levels attached to `s_+,s_-`;
- internal product-gcd masks and the hostile-certified numerator/frequency gcd collars;
- fixed adversarial target/numerator;
- all continuous/holomorphic/Maass pieces.

No target averaging and no post-positive-moment Mobius sign may be introduced.

---

## 13. Post-freeze comparison with Route297 / G633 / G642 / G643

G649's independent provisional agrees with the later sources on:

- `c=b(b+d)` as a split square-discriminant selector;
- exact one-count recovery of `a,b`;
- common-reciprocal CRT collapse;
- raw energy `P^6`;
- sufficient energy `P^(11/2-2delta)`;
- same-`b` diagonal `P^5`;
- need for a joint split/two-spectrum theorem.

The provisional used the algebraically valid product-level delta `x^2-d^2-4c=0`, whose natural conductor is `P`. Post-freeze source comparison sharpened this to the coefficient-preserving product-shift delta (5.1), with conductor `P^(1/2+o(1))`. This matches G633/G642/G643 and is the route retained in the final theorem interface.

G642 independently blind-reconstructed the same selector and DFI geometry and returned PASS. G643 then source-audited ABL, Knightly--Li, real-quadratic, modular-root and contemporary Kloosterman interfaces and also returned PASS with wording guardrails. G649's new contribution beyond those audits is mainly the moving-level Hadamard-product large-sieve formulation (7.1)--(7.3) and the August-2026 Pascadi sparsity threshold (9.6).

---

## 14. Classification

| Item | G649 status |
|---|---|
| split selector `x^2-d^2=4c` | **proved_lemma independently before Route297** |
| one-count recovery of shifted levels | **proved_lemma** |
| selector is irreducible real quadratic | **REFUTED** |
| primitive gcd `(d,c)=1` | **proved_lemma** |
| common-reciprocal CRT collapse | **hostile-certified input + independent finite diagnostic** |
| raw energy `P^6` | **hostile-certified input / independently checked ledger** |
| sufficient energy `P^(11/2-2delta)` | **proved inherited ledger** |
| same-`b` diagonal `P^5` | **subcritical for `delta<1/4`** |
| coefficient-preserving DFI conductor `q<<P^(1/2+o(1))` | **primary-source-supported** |
| paired blocks (5.5) | **proved structural reduction, transform-norm guardrail retained** |
| ordinary ABL black box accepts both balanced arrays + product twist | **NO / source mismatch** |
| separate one-spectrum large sieves preserve common `d,k` covariance | **NO** |
| exact future spectral geometry = two common-q moving levels + common-k Fourier-coefficient product | **structural theorem target** |
| Pascadi 21-Aug-2026 fixed-modulus theorem closes selector | **NO; `eta>=1/4` needed locally, best highlighted `eta=1/12`** |
| Hu--Petrow--Young generalized PBK supplies product-GL2 coupling | **NO located theorem; still one PGL2 spectrum** |
| Blomer--Risager--Shparlinski triple sum accepts arbitrary selector weights | **NO** |
| current theorem proves (12.1) | **OPEN** |
| I30 deleted | **NO** |
| Goldbach conjecture | **OPEN** |

---

## 15. Provenance

Primary/project inputs and hashes:

```text
ad63e4fe354b2570dd2427d426a256a87ea291212d63d6f87d9ab3b139e66c1b  tasks/G649.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
51097e840397c40c4f50649c5c87acd0b969a647a5521c716c8c52544ce12ca3  synthesis/PARENT_ROUTE_290_hostile_certified_I30_trimmed_shifted_level_core.md
ce2e96c314aeb988fa6e7c3e33dd68741bff8b1bf165fa6bfc8940db3714f78a  outputs/G616/RESULT.md
a59965281746b5a68728cf99ae2b7fb56403fea673ad270b859aa93d76fe0569  outputs/G624/RESULT.md
0b5e4d98d1a2ad383c7dbc535e3c403f179374aa4c80b2ae780227bd15226075  outputs/G625/RESULT.md
d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be  outputs/G616/sources/assing_blomer_li_2005.13915.tex
```

Frozen independent provisional:

```text
d519306a9f4a600ae44e14ea0dc2c8a11de913239996901ff647f0308f951620  outputs/G649/PROVISIONAL.md
```

Post-freeze comparison only:

```text
991b29d8471e7f69ef8f21e5c35ad3d2e9f2eb24727ac2a9075a3f00146d6b4a  synthesis/PARENT_ROUTE_297_candidate_I30_split_selector_relative_trace_geometry.md
00bfaee41534993391a987de2e337f9eddceab4a7f924d3075cd263d8ae3b2f0  synthesis/PARENT_ROUTE_298_wave26_partial_maintained_frontier.md
5664463e0cfd3cfb3974ded90fa65c85b8e71fc92897ac4f6273f17bece745ff  outputs/G633/RESULT.md
86c231c559c5db249a98c0cac8e719c33200d375ee14f19d6f45ab9bd0599e1f  outputs/G642/RESULT.md
9d2e353e6b3cd7a56977dd086d843ae7a0b4f24ffbec0980afcd8b872ec80fc2  outputs/G643/RESULT.md
```

Fresh current primary webpages audited on 2026-08-31:

- Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, GAFA, published 2026-08-21; arXiv:2511.08445. Publisher Theorems 1.1, 1.2/7.1 and 9.4 inspected.
- Yueke Hu, Ian Petrow, Matthew P. Young, *A generalized PGL(2) Petersson/Bruggeman-Kuznetsov formula for analytic applications*, Forum Math. Sigma 14 (2026), e27; arXiv:2411.05672. Publisher abstract/theorem architecture inspected.
- Valentin Blomer, Morten S. Risager, Igor E. Shparlinski, *Triple sums of Kloosterman sums and the discrepancy of modular inverses*, J. London Math. Soc. 112 (2025), e70291. Theorems 1.1 and 1.3 inspected.
- Charles Li / Andrew Knightly, arXiv:1202.0189, used only for conceptual one-GL2 relative-trace comparison.

No withdrawn/corrected theorem is used positively. No target averaging. No Lean/lake. No push.

## Bottom line

G649 independently confirms that the final I30 core really is a **split two-level** rather than a nonsplit quadratic problem. The right DFI separation keeps the two balanced factorizations and produces two arithmetic Kloosterman blocks sharing `q,r,d,k`. A source-legal spectral implementation would place them on two independently moving, common-`q`-correlated GL2 levels and leave a common-`k` product of cusp Fourier coefficients. The genuinely missing theorem is therefore a product-spectrum/Hadamard large sieve with an extra `P^(1/2+)` covariance gain.

The newest August-2026 composite-modulus Kloosterman technology is materially relevant but still cannot exploit the G649 selector: at fixed CRT modulus the selector leaves only divisor-many `d` rows, and a fixed-modulus power saving must reach `C^(-1/4)` merely to outperform sparse-row Weil; the strongest highlighted current balanced-composite saving is `C^(-1/12)`.

Thus the split geometry is now well certified and the spectral target is sharper, but the analytic estimate (12.1) remains open.

**I30 remains OPEN. Goldbach remains OPEN.**
