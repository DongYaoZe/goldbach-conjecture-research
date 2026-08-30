# G458 RESULT — hostile-certified Irving extension of the Route179 first-high fixed-positive-power polygon

## Verdict

**G455 is independently certified.** G458 rederived the result blind from Route166/179, the exact imported CRT/Poisson normalization, and Irving's primary Theorem 1.1. `PROVISIONAL.md` was frozen before G455 or Route196 was read; the later hostile comparison found no discrepancy.

Let

\[
P=N^{\alpha+o(1)},\qquad S=N^{\nu+o(1)},
\qquad \alpha>\frac12,\quad \nu>0,
\]

on a fixed smooth additive-share Route179 first-high cell. Then the nonzero hard-hard packet is power-saving on every compact strict cell satisfying

\[
\boxed{19\alpha+10\nu<10,
\qquad
34\alpha+21\nu<18.}
\tag{V.1}
\]

The literal three inequalities supplied by Irving are

\[
15\alpha+10\nu<8,
\qquad
19\alpha+10\nu<10,
\qquad
34\alpha+21\nu<18,
\tag{V.2}
\]

but the first is redundant for `alpha>1/2`.

Equivalently, the exact binding envelope is

\[
\boxed{
0<\nu<
\begin{cases}
\dfrac{18-34\alpha}{21},&\dfrac12<\alpha\le\dfrac{30}{59},\\[6pt]
\dfrac{10-19\alpha}{10},&\dfrac{30}{59}\le\alpha<\dfrac{10}{19}.
\end{cases}}
\tag{V.3}
\]

with corner

\[
\boxed{(\alpha,\nu)=\left(\frac{30}{59},\frac2{59}\right)}
\tag{V.4}
\]

and zero-height right endpoint

\[
\boxed{\alpha<\frac{10}{19}}.
\tag{V.5}
\]

This strictly enlarges the old Route166 fixed-positive-power region and supplies the blind hostile duplication required by Route196.

It is a local first-high theorem only. It does not cover every positive-power cell, the subpower endpoint through a new Irving argument, Route119, or full Goldbach completion. **Goldbach remains OPEN.**

## 1. Blind duplicate record

G458 obeyed the task's isolation requirement literally. Before reading G455 or Route196 it independently read Route166/179, the imported Route166 proof base, and Irving's primary PDF, derived the complete theorem below, and froze

`outputs/G458/PROVISIONAL.md`

read-only with SHA-256

`b261811307464f732d531373f88d95cf9b94d3b9d11e30aa2ee4d0434b9869b8`.

Only afterward were G455 and Route196 opened. Their conclusion and theorem interface agree exactly with the frozen provisional derivation.

## 2. Irving source interface

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, Theorem 1.1, states for

\[
Q^{3/2}\ge x\ge Q^{2/3}
\]

that

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
\left(
Q^{5/4}x^{5/8}
+Qx^{9/10}
+Q^{7/6}x^{13/18}
\right)Q^\varepsilon,
}
\tag{2.1}
\]

where

\[
S_q(a;x)=\sum_{p\sim x,(p,q)=1}e_q(a\bar p).
\]

Primary PDF SHA-256:

`e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.

The maximum over primitive numerators is **inside** the modulus average. This is essential: the Goldbach/CRT numerator in G458 varies with the modulus.

Irving's proof also explicitly removes the prime `log p` weight by partial summation and handles dyadic product restrictions through Fourier analysis in the Vaughan decomposition. Hence the inherited Route166 smooth fixed-share weights and the flat phase can be inserted at only polylogarithmic / `N^{o(1)}` cost.

## 3. Exact Route166-to-Irving orientation

After Route179's first-high collapse and Route166's target-gcd normalization, the off-zero packet has equation

\[
d_1pb+\ell_1s=N',
\]

with `d_1=N^{o(1)}`. Cauchy in the long variable `ell_1` gives the compatibility

\[
s_1\equiv s_2\pmod{d_1}.
\]

For unequal short/giant primes the exact Route166 CRT phase contains the main reciprocal term

\[
N'\frac{s_1-s_2}{d_1}
\frac{\overline{p_1s_2}}{s_1p_2}.
\tag{3.1}
\]

Fix `(d_1,s_2,h)` after Poisson and set

\[
\boxed{q=s_1p_2.}
\tag{3.2}
\]

Then (3.1), multiplied by the nonzero frequency `h`, is exactly

\[
e_q\!\left(a(q)\overline{p_1}\right),
\tag{3.3}
\]

where

\[
a(q)\equiv
hN'\frac{s_1-s_2}{d_1}\overline{s_2}\pmod q.
\tag{3.4}
\]

Thus Irving's prime variable is the giant prime `p_1~P` and the averaged modulus is the composite semiprime `s_1p_2~SP`.

## 4. Modulus uniqueness and subset legality

Within (V.1), `S<P` by a fixed power. Consequently the prime scales are disjoint and every product

\[
q=s_1p_2
\]

has a unique representation with `s_1~S` and `p_2~P`.

The products lie in `[SP,4SP]`; split this into `O(1)` ordinary dyadic modulus intervals. Irving sums a nonnegative maximum over **all** `q` in each interval, so restricting to this semiprime subset is legal. No representation multiplicity is restored afterward.

On the main unequal-giant sector `(p_1,q)=1`.

## 5. Poisson and material-frequency restoration

The Route166 long length, Poisson prefactor, and material frequency length are

\[
L\asymp N/S,
\qquad
\frac{L}{d_1P^2},
\qquad
\boxed{H\asymp d_1P^2S/N=d_1P^2/L}.
\tag{5.1}
\]

The second-moment target after outer Cauchy is

\[
T_0\asymp NS.
\tag{5.2}
\]

For fixed `(d_1,s_2,h)`, Irving already sums `s_1,p_2,p_1`. Restoring only `s_2`, all material frequencies, and the Poisson prefactor gives

\[
\frac{L}{d_1P^2}\cdot S\cdot H
=\boxed{S}
\tag{5.3}
\]

up to inherited subpower factors. Therefore

\[
T_{\rm off}^{\rm prim}
\ll N^{o(1)}S B_I(SP,P),
\tag{5.4}
\]

where the Irving polynomial is

\[
B_I(Q,P)=Q^{5/4}P^{5/8}+QP^{9/10}+Q^{7/6}P^{13/18}.
\]

There is no missing `S`, `P`, modulus count, or frequency factor. Comparing (5.4) with `NS`, it is enough that `B_I(SP,P)<N^{1-c}`.

## 6. Exact exponent polygon

With

\[
Q=SP=N^{\alpha+\nu},\qquad P=N^\alpha,
\]

Irving's three terms have exponents

\[
E_1=\frac54(\alpha+\nu)+\frac58\alpha
=\frac{15\alpha+10\nu}{8},
\tag{6.1}
\]

\[
E_2=(\alpha+\nu)+\frac9{10}\alpha
=\frac{19\alpha+10\nu}{10},
\tag{6.2}
\]

\[
E_3=\frac76(\alpha+\nu)+\frac{13}{18}\alpha
=\frac{34\alpha+21\nu}{18}.
\tag{6.3}
\]

Thus `E_i<1` yields (V.2). If `alpha>1/2`, the second inequality implies

\[
15\alpha+10\nu<10-4\alpha<8,
\]

so the first term never binds post-root.

The remaining two boundaries meet at `(30/59,2/59)`, giving (V.3). The active theorem barrier is therefore:

- `Q^(7/6)P^(13/18)` for `1/2<alpha<30/59`;
- `QP^(9/10)` for `30/59<alpha<10/19`.

Improving Irving's first term alone would not enlarge the post-root envelope.

## 7. Irving theorem range

The lower range `P>=(SP)^(2/3)` is

\[
\alpha\ge2\nu.
\tag{7.1}
\]

But (V.1) with `alpha>1/2` forces `nu<1/21`; hence `2nu<alpha`. The lower range is automatically interior to the certified polygon. The upper range `P<=(SP)^(3/2)` is automatic.

Thus no extra theorem-range face must be intersected with (V.3).

## 8. Nonprimitive residue audit

Irving requires `(a,q)=1`. After removing the unit `s_2`, the possible common factors of the numerator are those of

\[
hN'\frac{s_1-s_2}{d_1}.
\]

### Giant factor `p_2`

The certified polygon has both `S<P` and `H<P`. Hence `p_2` cannot divide `h` or `(s_1-s_2)/d_1`. The only bad case is `p_2|N'`. There is at most one such giant prime because `p_2>sqrt N`. Its entire second-moment contribution is bounded directly by

\[
N^{o(1)}S^2P,
\]

whose ratio to `NS` is `N^{\alpha+\nu-1}`, a fixed power saving.

### Short factor `s_1`

For `s_1!=s_2`, the quotient `(s_1-s_2)/d_1` is not divisible by `s_1`. Hence bad layers are only `s_1|h` and `s_1|N'`.

If `s_1|h`, the phase descends exactly to modulus `p_2` and the frequency count loses a factor `S`. Irving with `Q=P,x=P` has worst exponent `P^{19/10+o(1)}`. The needed `19alpha<10` is already implied by (V.1).

If `s_1|N'`, the fixed target contains only `O(1/nu)` short primes from the dyadic block, and the same descended modulus-`p_2` Irving bound applies.

Thus every nonprimitive layer is power-small or remains Irving-controlled. Fixed adversarial `N` is preserved throughout.

## 9. Principal term and all easy sectors

The principal term is unchanged from Route179 and remains arbitrary-log negligible by the certified weighted-Möbius all-residue BV theorem for

\[
b_u(n)=\mu(n)H_R(n)^{-u}.
\]

No positive-power extrapolation of the Route179 subpower theorem is used.

All remaining Route166 families were rechecked rather than assumed to stop at the old `17/33` wall:

- `s_1=s_2`: `N S^{-1/2+o(1)}`;
- `p_1=p_2`, `s_1!=s_2`: primitive hard-hard vanishes; mean terms gain `1/P`;
- zero frequency cancels pointwise after centering;
- hard-mean/floor ratio `N^{\alpha+\nu-1+o(1)}` is power-small;
- squarefree `s|ell` correction has a fixed `S^{-1}` gain;
- giant target-divisor exceptions are singleton families;
- fixed-share endpoint/quotient errors are power-small;
- the original low-divisor, Mellin/tensor and first-high `u` families are only `N^{o(1)}`.

None imposes an extra wall inside (V.3).

## 10. Strict extension of Route166

Route166 had

\[
33\alpha+36\nu<17,
\qquad
\alpha+\nu<8/15.
\]

G458 certifies the larger Irving envelope (V.3). Exact comparisons include

\[
\left.\nu_{\rm old}\right|_{\alpha=1/2}<\frac1{72},
\qquad
\left.\nu_{\rm Irving}\right|_{\alpha=1/2}<\frac1{21},
\]

and at the old right wall

\[
\alpha=17/33
\quad\Longrightarrow\quad
0<\nu<7/330
\]

is still available. The zero-height wall moves by

\[
\frac{10}{19}-\frac{17}{33}=\frac7{627}.
\]

A clean witness outside Route166 is

\[
(\alpha,\nu)=\left(\frac{13}{25},\frac1{100}\right).
\]

For Irving its three exponents are

\[
79/80,\qquad499/500,\qquad1789/1800.
\]

## 11. Independent checker and hostile comparison

G458's own `CHECKER.py` returned

```text
OK: rational Irving polygon checks on 610 strict grid cells
OK: corner=30/59,2/59; right endpoint=10/19; old/new width=7/627
OK: witness (13/25,1/100) exponents=79/80,499/500,1789/1800
OK: exact Route166 main reciprocal phase -> q=s1*p2 Irving orientation on 5000 finite cases
```

The finite checker is evidence only. An initial diagnostic mistakenly interpreted the separate Route166 flat CRT term and was repaired before RESULT was frozen; the theorem-facing main reciprocal identity was then checked exactly.

After the blind provisional freeze, G455 was read. G455 independently obtains the same normalization, polygon, corner, nonprimitive descent, principal/easy-sector ledger, and theorem-range audit. No discrepancy was found.

Therefore:

\[
\boxed{\text{Route196 / G455 Irving positive-power extension is hostile-certified by G458.}}
\]

## Reusable statement G458-A

**Irving first-high fixed-positive-power deletion.** In the hostile-certified Route179 first-high reduction of the Route166 post-root packet, fix a positive-power reflected-prime scale `S=N^{nu+o(1)}` and giant-prime scale `P=N^{alpha+o(1)}` on a smooth fixed-share cell. If

\[
\alpha>1/2,\quad \nu>0,\quad
19\alpha+10\nu<10,\quad
34\alpha+21\nu<18,
\]

then the complete localized first-high component is

\[
O(N^{1-c})+O_A(N(\log N)^{-A})
\]

for some fixed `c>0` on every compact strict subcell, using Route179 weighted-Möbius BV for the principal part and Irving Theorem 1.1 for the primitive off-zero packet, with the nonprimitive layers treated as in Section 8.

**Status:** `proved_lemma` + `literature`, independently hostile-certified by the blind G458 derivation.

Goldbach remains **OPEN**.
