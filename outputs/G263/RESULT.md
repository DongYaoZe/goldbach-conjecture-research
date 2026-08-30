# G263 RESULT — Linnik/Fouvry–Iwaniec dispersion reaches a two-Möbius off-diagonal and an unbalanced q=1 atom

Date: 2026-08-30  
Durable child: `goldbach-g263-260830`  
Logical session: `s_67051a09eab4161083be4ca8`  
Session run: `r_0f9ee687718a6a2eca33fdc0`

## Verdict

**NEGATIVE CERTIFICATE, with a partial balanced-region observation.**

I do not obtain a fixed power or fixed logarithmic saving for every fixed even target `N` by a standard Linnik/Fouvry–Iwaniec dispersion attack on

\[
S_q(N):=\sum_{m<N/q}\mu(m)\Lambda(N-qm)
\]

or on the exact selector aggregate

\[
\mathcal P_R(N)=\sum_q c_R(q)S_q(N),
\qquad
R=\exp((\log\log(3N))^3).
\]

There are two exact obstructions, one inside a fixed `q` dispersion square and one in the available `q` averaging.

1. After expanding `Lambda=mu*log`, the hard fixed-`q` boxes are
   \[
   \sum_{dk+qm=N}\mu(d)\mu(m)\log k.
   \]
   The Route118 all-residue Möbius-BV step removes the genuine Type-I range in the actual modulus `d/(d,q)`. If one now Cauchy-squares a remaining dyadic `d,k` box, the diagonal can be power-small in balanced boxes, but the off-diagonal is a two-Möbius affine correlation. No Kloosterman phase has replaced the Möbius pair.

2. The selector contains the exact atom `c_R(1)=1`, while `c_R(q)=0` for every `2<=q<=R`. The hard `q=1` term has an admissible unbalanced slice `k=2`, namely
   \[
   \boxed{
   T_{1,2}(N)
   = (\log2)
   \sum_{Q<d<N/2}\mu(d)\mu(N-2d),
   \qquad Q=N^{1/2}(\log N)^{-B},
   }
   \]
   up to the harmless endpoint convention inherited from Route118. For even `N=2M`, this is
   \[
   \boxed{
   T_{1,2}(N)
   =-(\log2)
   \sum_{Q<d<M}\mu(d)\mu(M-d)
   1_{M-d\ \mathrm{odd}}.
   }
   \]
   This is a fixed-target additive two-Möbius correlation. There is no `q` family and no `k` family left inside this slice on which classical dispersion can average.

Thus a standard FI/Linnik route does not turn the parent obstruction into a Weil/Kloosterman problem uniformly over all surviving sectors. In balanced boxes, dispersion has a useful small diagonal, but the off-diagonal requires a new two-Möbius theorem. In the unbalanced `k=2,q=1` box, even that balanced-family gain disappears.

This is a no-go certificate for the **standard positive-square/localization-stable FI architecture**, not a theorem that every possible signed cross-`q` method must fail. A bespoke theorem for the one fixed signed selector aggregate could in principle exploit global cancellation between different additive shares, but no such theorem is supplied by the audited Fouvry–Iwaniec source.

Goldbach remains open.

---

## Averaging source

### 1. Exact variables before dispersion

Route118 gives, exactly,

\[
S_q(N)
=\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\tag{1}
\]

Fix `q,d` and put

\[
g=(d,q),\qquad d=gd_0,\qquad q=gq_0.
\]

A solution of (1) requires `g|N`. Writing `N=gN_0`, one has

\[
d_0k+q_0m=N_0,
\qquad (d_0,q_0)=1.
\tag{2}
\]

Hence the two equivalent congruence descriptions are

\[
\boxed{
k\equiv N_0\overline{d_0}\pmod{q_0}}
\tag{3}
\]

and

\[
\boxed{
m\equiv N_0\overline{q_0}\pmod{d_0}.}
\tag{4}
\]

The actual progression modulus for the Möbius variable is therefore

\[
\boxed{d_0=\frac d{(d,q)}.}
\tag{5}
\]

This is precisely why the parent Route118 Type-I deletion is legal: maximal all-residue Möbius BV controls the aggregate range

\[
\frac d{(d,q)}
\le (N/q)^{1/2}(\log(N/q))^{-B}.
\tag{6}
\]

G263 starts its dispersion attempt only after this already-certified range is removed.

### 2. Divisor averaging in a residual dyadic box

Fix `q`, fix a gcd cell `g|(q,N)`, and localize

\[
d_0\asymp D_0,
\qquad k\asymp K.
\]

Suppressing smooth cutoffs of bounded variation, the residual box is

\[
T_{q,g}(D_0,K)
=
\sum_{d_0\asymp D_0}
\mu(gd_0)
\sum_{\substack{k\asymp K\\
k\equiv N_0\bar d_0\ (q_0)}}
(\log k)
\mu\!\left(\frac{N_0-d_0k}{q_0}\right).
\tag{7}
\]

The first available dispersion family is the `d_0` family. Cauchy gives

\[
|T_{q,g}|^2
\le D_0
\sum_{d_0\asymp D_0}
\left|
\sum_{k\in\mathcal K(d_0)}
(\log k)\mu(m_{d_0,k})
\right|^2,
\tag{8}
\]

where

\[
m_{d_0,k}=\frac{N_0-d_0k}{q_0}.
\]

Expanding the square gives

\[
D_0
\sum_{d_0\asymp D_0}
\sum_{k_1,k_2\in\mathcal K(d_0)}
(\log k_1)(\log k_2)
\mu(m_1)\mu(m_2).
\tag{9}
\]

This is the exact dispersion square relevant to the residual.

### 3. Diagonal

For `k_1=k_2`, use only `mu^2<=1`. The number of admissible `k` in one residue class modulo `q_0` is

\[
\ll K/q_0+1.
\]

Therefore

\[
\boxed{
\mathrm{Diag}(8)
\ll D_0^2(K/q_0+1)(\log N)^2,
}
\tag{10}
\]

and its contribution after the square root is

\[
\boxed{
|T_{q,g}|_{\rm diag}
\ll D_0\sqrt{K/q_0+1}\,\log N.
}
\tag{11}
\]

In a macroscopic cell with

\[
gD_0K\asymp N,
\]

the part with `K/q_0>=1` is

\[
D_0\sqrt{K/q_0}\log N
\asymp
\sqrt{\frac{D_0N}{q}}\,\log N.
\tag{12}
\]

Thus, for the balanced `q=1` cell

\[
D_0\asymp K\asymp N^{1/2},
\]

the diagonal is only

\[
\boxed{N^{3/4+o(1)},}
\tag{13}
\]

a genuine fixed-power saving relative to `N/log N`.

This is the useful partial region: **the balanced diagonal is not the obstruction**.

But for an allowed unbalanced box `q=1`, `K=2`, `D_0\asymp N`, formula (11) is

\[
\boxed{N^{1+o(1)},}
\tag{14}
\]
so the dispersion diagonal itself gives no saving. Route117 already warns that such highly unbalanced sectors survive the one-sided Type-I deletion.

### 4. Off-diagonal

For `k_1\ne k_2`, the common residue condition (3) gives

\[
k_2-k_1=q_0h,
\qquad h\ne0.
\tag{15}
\]

Consequently

\[
\boxed{m_1-m_2=d_0h}
\tag{16}
\]

(up to the sign convention for `h`). The off-diagonal in (9) therefore contains the raw product

\[
\boxed{
\mu\!\left(\frac{N_0-d_0k_1}{q_0}\right)
\mu\!\left(\frac{N_0-d_0k_2}{q_0}\right).
}
\tag{17}
\]

Equivalently, after using (15), it is a two-Möbius correlation between values separated by `d_0h` along the same fixed-target affine family.

The key point is what **does not** happen: expanding the square has not produced a complete/incomplete Kloosterman sum with smooth arbitrary coefficients. It has produced another Möbius correlation. Treating (17) by absolute values gives essentially the trivial family-size bound and loses the signed cancellation that the parent problem requires.

A Poisson step in `k` does not repair this directly: the coefficient

\[
\mu((N_0-d_0k)/q_0)
\]

is an arithmetic reflected-quotient weight, not a smooth amplitude. Opening it by a divisor identity merely returns a Type-I/large-modulus split of the kind already represented by Routes117/118; the surviving large-modulus piece is again a two-sign fixed-target affine correlation.

So the off-diagonal asks for new Möbius cancellation **before** any Weil/spectral estimate can be legally inserted.

### 5. Exact unbalanced atom

Set `q=1`. Then `g=q_0=1`, and (1) becomes

\[
S_1(N)=\sum_{dk+m=N}\mu(d)\mu(m)\log k.
\tag{18}
\]

After the square-root Möbius-BV collar, the hard part has `d>Q` with

\[
Q=N^{1/2}(\log N)^{-B}.
\]

The `k=1` slice vanishes because `log1=0`. The next slice is exactly

\[
T_{1,2}(N)
=(\log2)\sum_{Q<d<N/2}\mu(d)\mu(N-2d).
\tag{19}
\]

For `N=2M`, write `N-2d=2(M-d)`. The exact identity

\[
\mu(2r)=-\mu(r)1_{r\ \mathrm{odd}}
\]

gives

\[
\boxed{
T_{1,2}(N)
=-(\log2)
\sum_{Q<d<M}
\mu(d)\mu(M-d)1_{M-d\ \mathrm{odd}}.
}
\tag{20}
\]

This is the first exact obstruction I freeze. It preserves the fixed target. There is no residual `k` averaging in this slice and no `q` averaging because `q=1` is a singleton. A uniform estimate

\[
T_{1,2}(N)=o(N/\log N)
\tag{21}
\]

would already be a nontrivial every-target additive two-Möbius theorem of the type the parent has repeatedly isolated; it is not a consequence of the FI prime-AP theorem audited below.

### 6. Selector-q averaging

The exact selector support from Route118 is

\[
q=1
\quad\text{or}\quad
R<q\le Q_A=N^{o(1)},
\tag{22}
\]

with

\[
c_R(1)=1,
\qquad
c_R(q)=0\quad(2\le q\le R),
\]

and

\[
\sum_q\frac{|c_R(q)|}{q}\ll(\log R)^2.
\tag{23}
\]

A standard positive `q`-dispersion/Cauchy step gives

\[
\boxed{
\left|\sum_q c_R(q)S_q(N)\right|^2
\le
\left(\sum_q\frac{|c_R(q)|}{q}\right)
\left(\sum_q |c_R(q)|q|S_q(N)|^2\right).
}
\tag{24}
\]

The second factor contains the nonnegative term

\[
|S_1(N)|^2.
\]

Hence any proof of the target via an upper bound for the positive second moment in (24) strong enough to yield

\[
\mathcal P_R(N)=o(N/\log N)
\]

would, with only the polylogarithmic slack from (23), already have to prove a comparable individual estimate for the hard `q=1` atom. The `q` family does not average that atom away after the square.

This does **not** rule out cancellation in the one fixed signed sum `sum c_R(q)S_q(N)` before positive squaring. Route121 explicitly leaves open global cross-share cancellation between the `q=1` retained shares and `q>R` excluded shares. It does prove, however, that on a selector-retained additive share the correction band has no nonzero `q>1` divisor at all. Thus the hoped-for `q` cancellation is neither a same-share local mechanism nor something standard positive dispersion preserves.

---

## Fixed-N audit

The target `N` is fixed throughout equations (1)–(24). No step averages `N` over an interval.

The actual averaging sources tested are:

1. **the divisor variable `d_0`** in the fixed-`q` square (8);
2. **the quotient/log variable `k`** inside a dyadic box;
3. **the selector modulus `q`** in (24).

The first two help only when both lengths are sufficiently large. In a balanced `q=1` box the diagonal is `N^{3/4+o(1)}`, but the off-diagonal is (17), a fixed-target two-Möbius correlation. In an unbalanced `k=2` box there is no inner family left and the diagonal bound is `N^{1+o(1)}`.

The third averaging source does not uniformly repair this. The selector has a literal isolated `q=1` atom. Positive second-moment dispersion retains `|S_1|^2`, and ordinary smooth/dyadic localization in `q` can isolate that atom because there is a support gap `2<=q<=R`.

Therefore **fixing `N` remains fatal for the standard FI route at the first surviving unbalanced `q=1` slice**. A theorem that instead averaged `N` or an additive shift could be much easier, but such an average cannot be specialized to every fixed Goldbach target without an additional uniformity principle.

---

## Quantitative ledger

Write `L=log N` and

\[
R=\exp((\log\log(3N))^3).
\]

The parent-certified selector and BV geometry used here is:

| quantity | size / condition | status in G263 |
|---|---:|---|
| selector correction support | `q=1` or `R<q<=Q_A`, `Q_A=exp(O_A((loglog N)^4))=N^{o(1)}` | inherited exact Route118 |
| low selector coefficients | `c_R(q)=0` for `2<=q<=R` | inherited exact Route118 |
| reciprocal selector norm | `sum |c_R(q)|/q << (log R)^2` | inherited Route118 |
| actual Möbius AP modulus | `d/(d,q)` | exact from (2)–(5) |
| deleted Type-I range | `d/(d,q) <= (N/q)^{1/2} log^{-B}(N/q)` | inherited certified Route118 |
| hard `q=1` divisor scale | `d>Q=N^{1/2}L^{-B}` | exact residual |
| residual log-factor length | `k<N/d`; can be as small as `2` | exact; unbalanced sectors survive |
| balanced local lengths | `D~K~N^{1/2}` | diagnostic box |
| balanced Cauchy diagonal | `N^{3/4+o(1)}` | proved by (10)–(13) |
| unbalanced `q=1,k=2` Cauchy scale | `N^{1+o(1)}` | proved by (11)/(14) |
| required global target | `o(N/L)` | not reached |

For a general residual gcd cell with `gD_0K\asymp N` and `K/q_0>=1`, the square diagonal after Cauchy is

\[
\ll \sqrt{D_0N/q}\,L.
\tag{25}
\]

Thus there is a nonempty balanced region with a fixed power saving. But the exact off-diagonal (17) has no proved fixed power/log saving in G263, and the admissible endpoint `K=2,q=1` has no family-size gain at all.

The high selector `q` band is subpower, so **modulus size is not the bottleneck** for an FI-style theorem. Even the 1983 Fouvry–Iwaniec level `x^{9/17-epsilon}` is vastly larger than `Q_A` for large `N`. The bottlenecks are instead coefficient architecture, fixed-residue uniformity, and the isolated `q=1` hard slice.

No signed aggregate has been replaced by termwise absolute values to assert smallness. Absolute values/Cauchy are used only to quantify what the standard dispersion route itself would cost, and those computations are explicitly classified as insufficient where they are insufficient.

---

## Primary-source ledger

### Fouvry–Iwaniec 1983

Primary source independently cached and visually checked:

- É. Fouvry and H. Iwaniec, **“Primes in arithmetic progressions”**, *Acta Arithmetica* **42** (1983), 197–218.
- Local copy: `outputs/G263/sources/fouvry_iwaniec_1983_primes_in_AP.pdf`.
- SHA-256: `0c6d409366e531638112a7cba82c1120dcf4ec6d9531c65b9fc3e67d6dd2ad22`.
- Visually checked printed pp. 197–199, with theorem on p. 199.

The introduction on printed p. 198 states that the earlier beyond-root work uses the **Linnik dispersion method and Weil estimates for Kloosterman sums** in bilinear prime forms, and explains that the balanced limiting configuration is not handled by that earlier simple form of the method.

The theorem on printed p. 199, equation (1.1), has the following interface. For a fixed nonzero integer residue `a`, `epsilon>0`, `A>0`, and a **well-factorable** arithmetic function `lambda` of finite order and level

\[
\boxed{Q=x^{9/17-\varepsilon},}
\]

it proves

\[
\sum_{(q,a)=1}\lambda(q)
\left(\pi(x;q,a)-\frac{\operatorname{li}x}{\varphi(q)}\right)
\ll x(\log x)^{-A},
\tag{26}
\]

with the implied constant depending at most on `epsilon,a,A` and the finite order. The source immediately emphasizes that arbitrary `lambda(q)`—for example the absolute-value Bombieri–Vinogradov weight—is not obtained; well-factorability is essential.

#### Exact interface audit against G263

The direct prime-side form of the G263 cell is

\[
\boxed{
S_q(N)
=
\sum_{\substack{n<N\\n\equiv N\pmod q}}
\Lambda(n)
\mu\!\left(\frac{N-n}{q}\right).
}
\tag{27}
\]

This is not the prime progression discrepancy in (26). The coefficient

\[
\mu((N-n)/q)
\]

depends jointly on the prime variable `n` and on the outer modulus `q`. If one decomposes the prime variable multiplicatively, `n=uv`, it becomes

\[
\mu((N-uv)/q),
\]

which is not a pair of separated, `q`-independent bilinear coefficient sequences of the type used in the FI dispersion setup. Deleting this quotient weight is the first illegal step: it changes the exact Goldbach object.

There is a second uniformity mismatch. In a direct application the common residue integer would be `a=N`, which grows with the theorem scale. The printed theorem fixes `a` and permits its implied constant to depend on `a`. Thus (26), as stated, is not an every-growing-target uniform theorem for `a=N`. Reducing `N` to a different representative modulo each `q` would destroy the single common integer `a` occurring in the theorem.

The modulus range itself is ample: `q<=Q_A=N^{o(1)}` lies far below `N^{9/17-epsilon}`. Hence claiming that G263 fails because the FI modulus exponent is too short would be incorrect. The theorem fails at the **coefficient and fixed-target interfaces before its Kloosterman machinery is available**.

No external Kloosterman or spectral bound is invoked after (27), because no legal reduction to its hypotheses is obtained. Consequently there is no hidden theorem citation whose parameter range is being assumed.

---

## Reusable statement

### G263 standard-dispersion no-go lemma

Let `N` be a fixed even integer and suppose a residual selector/FI argument has reached the exact Route118 form

\[
\mathcal H(N)
=
\sum_{q}c_R(q)
\sum_{dk+qm=N}^{\rm hard}
\mu(d)\mu(m)\log k,
\]

where `c_R(1)=1`, `c_R(q)=0` for `2<=q<=R`, the `q>Q_A` tail and the actual-modulus Type-I range have already been removed with arbitrary logarithmic saving.

Then:

1. **Fixed-`q` square.** In a residual gcd/dyadic cell, Cauchy in the divisor variable has diagonal
   \[
   \ll D_0^2(K/q_0+1)L^2,
   \]
   and off-diagonal Möbius factors satisfying
   \[
   k_2-k_1=q_0h,
   \qquad
   m_1-m_2=d_0h.
   \]
   Thus the off-diagonal is a two-Möbius affine correlation, not a Kloosterman sum. The balanced diagonal is power-small, but this alone does not estimate the box.

2. **Unbalanced atom.** The hard `q=1,k=2` slice is exactly (20), a parity-restricted fixed-target additive two-Möbius correlation. Standard divisor/modulus dispersion has no remaining family inside this slice, and its Cauchy diagonal is `N^{1+o(1)}`.

3. **Positive q-dispersion.** Any method that controls the selector aggregate through a positive second moment of the form
   \[
   \sum_q |c_R(q)|w(q)|S_q(N)|^2,
   \qquad w(1)>0,
   \]
   necessarily contains a positive multiple of `|S_1(N)|^2`; hence such a step cannot use the `q>R` band to eliminate the `q=1` difficulty.

4. **Published FI insertion.** Fouvry–Iwaniec 1983 theorem (1.1) does not estimate these cells: the reflected quotient coefficient `mu((N-n)/q)` is outside its prime-AP coefficient interface, and its fixed residue parameter is not uniform in the growing choice `a=N`.

Therefore the standard Linnik/Fouvry–Iwaniec architecture—prime-AP dispersion followed by Cauchy/positive second moments and Weil/Kloosterman estimates—does **not** presently yield

\[
\mathcal H(N)=o(N/\log N)
\]

uniformly for every fixed even `N`. A successful continuation needs at least one genuinely new ingredient: a fixed-target two-Möbius affine theorem covering the unbalanced slices, or a bespoke signed selector-aggregate theorem that exploits cross-share `q` cancellation **before** localization/positive squaring and is not stable under isolating `q=1`.

This statement does not assert that such a theorem is impossible; it identifies the first exact theorem interface at which standard FI dispersion stops.

---

## Goldbach

**OPEN.** No Goldbach closure is claimed. The G263 attack gives a negative theorem-interface certificate and a balanced-diagonal partial saving only; the fixed-target two-Möbius off-diagonal/unbalanced atom remains unresolved.
