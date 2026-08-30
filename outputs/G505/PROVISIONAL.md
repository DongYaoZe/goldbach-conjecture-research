# G505 BLIND PROVISIONAL — tensor-CRT residual splitting on the Route205/213 Type-III core

Date: 2026-08-31
Status: **BLIND PROVISIONAL, frozen before opening G489 / Route217 / Route220.**

## Blindness declaration

This provisional was derived without reading `outputs/G489`, Route217, or Route220. Inputs were the research protocol, `tasks/G505.md`, hostile-certified Routes200/205/213, the already-certified G451 balanced-Type-III anatomy, elementary CRT, and the primary Bourgain--Garaev arXiv source for Theorem 13 (`thm:Kloost 1/2`).

Primary-source provenance checked independently in memory from arXiv:1211.4184. The downloaded gzip had SHA-256 `DABDF86E005B532BAB1DECE7663D577AD61545C824952C42C75D69EE0BFAA4D9`; decompressed TeX SHA-256 `47E6937D6B75D7ED5A0652929AF65A87D37D9F667B67939A097C58CC95D76B82`.

## 1. Exact cell and notation

On the hostile-certified Route200/205 balanced Type-III off-zero component,
\[
q=pr\asymp N^{1/2},\qquad P=N^\beta,\qquad
T=P^{1/3}=N^{\beta/3},
\]
with
\[
\frac{9}{16}<\beta<\frac{7}{12},\qquad
r\asymp N^\rho,\qquad 0\le \rho\le\lambda:=2\beta-1,
\]
and therefore
\[
p\asymp N^{1/2-\rho}.
\]
The literal Type-III sum on a fixed material-frequency/gcd layer is
\[
\mathcal T_{pr}(K)=
\sum_{d,\ell,k\asymp T}
\mu(d)\Lambda(\ell)c(k)
 e_{pr}\!\left(K\overline{d\ell k}\right),
\]
with the physical unit restrictions implicit and `c(k)` bounded after smooth localization. Logarithmic normalization of `Lambda` costs only `log N`.

Throughout this provisional, “no positive power of `r` restoration cost” means **no new polynomial `r^c` loss created by the CRT residue decomposition itself**. It does not erase the already-existing physical `r`-family restoration in Route213.

## 2. CRT identity

For `(x,pr)=1`, `(p,r)=1`,
\[
 e_{pr}(K\bar x)
 =e_p(K\bar r\,\bar x_p)\,
  e_r(K\bar p\,\bar x_r).
\]
This was checked independently by exact modular arithmetic and 2000 randomized unit tests.

## 3. Full three-variable residual split

Write
\[
d=a_1+rm_1,\qquad \ell=a_2+rm_2,\qquad k=a_3+rm_3,
\]
with each `a_i` a unit modulo `r`. Put, in `F_p`,
\[
y_i=m_i+a_i r^{-1}.
\]
Then the `r`-part is constant on the residue block and
\[
\boxed{
 e_{pr}(K\overline{d\ell k})
 =e_r(K\bar p\,\bar a_1\bar a_2\bar a_3)
  e_p(Kr^{-4}\bar y_1\bar y_2\bar y_3).}
\]
Each `y_i` runs through a translated interval of length
\[
M_i(a_i)=T/r+O(1)\asymp T/r.
\]
The fixed-power uniformity needed here is automatic because
\[
\frac{\beta}{3}-\rho\ge \frac\beta3-(2\beta-1)
=1-\frac{5\beta}{3}>0,
\]
whose hostile-top margin tends to `1/36`. Wrap-around modulo `p` causes at most an absolute number of interval pieces.

Bourgain--Garaev Theorem 13 is legal blockwise: it is a **prime-modulus** theorem, but now the active modulus is the giant prime `p`; it permits arbitrary separate coefficients `|alpha_i|<=1` and arbitrary unequal intervals. Thus `mu(d)`, normalized `Lambda(ell)`, `c(k)`, and separate smooth weights are theorem-compatible after reindexing.

### Exact block-volume ledger

If
\[
M_i(a)=\#\{x\in I_i:x\equiv a\pmod r,(x,r)=1\},
\]
then
\[
\sum_{a_1,a_2,a_3\in(\mathbb Z/r\mathbb Z)^\times}
M_1(a_1)M_2(a_2)M_3(a_3)
=
\prod_{i=1}^3\#\{x\in I_i:(x,r)=1\}
\le T^3.
\]
Consequently a relative `p^{-delta}` bound on every admissible block sums to
\[
\ll T^3p^{-\delta},
\]
**without any positive power of `r`**. The superficial `r^3` count of residue triples is exactly paired with the actual block volumes.

The full-split Bourgain--Garaev entropy condition is
\[
(T/r)^3=P/r^3>p^{1/2+\varepsilon}.
\]
Ignoring the required strict `epsilon` margin, the boundary is
\[
\boxed{\rho<\rho_3(\beta):=\frac{4\beta-1}{10}.}
\]
At `beta=9/16`, `rho_3=lambda=1/8`; at `beta=7/12`, `rho_3=2/15<lambda=1/6`. Thus a literal full three-way split loses entropy before the top residual edge.

## 4. Stronger partial split: two variables are enough and are better

Split only `d` and `ell` modulo `r`:
\[
d=a+rm,\qquad \ell=b+rn,
\]
and leave `k` unsplit. With
\[
y_1=m+a r^{-1},\qquad y_2=n+b r^{-1},
\]
one gets
\[
\boxed{
 e_{pr}(K\overline{d\ell k})
 =e_r(K\bar p\,\bar a\bar b\,\bar k)
  e_p(Kr^{-3}\bar y_1\bar y_2\bar k).}
\]
Now the residual `r`-phase depends only on the **single** unsplit variable `k`, so it is absorbed legally into the individual coefficient
\[
\alpha_3(k)=c(k)1_{(k,r)=1}
 e_r(K\bar p\,\bar a\bar b\,\bar k),
\qquad |\alpha_3(k)|\le1.
\]
Hence the same prime-field theorem applies with no character expansion and no `r` loss.

The exact two-residue volume identity again restores at most `T^3`, while the block product length is now
\[
(T/r)^2T=P/r^2=N^{\beta-2\rho}.
\]
Therefore the entropy condition is
\[
P/r^2>p^{1/2+\varepsilon},
\]
with zero-margin line
\[
\boxed{\rho<\rho_2(\beta):=\frac{4\beta-1}{6}.}
\]
Since
\[
\rho_2(\beta)-\lambda=\frac{5-8\beta}{6}>0
\qquad(\beta<7/12),
\]
**every Route213 residual cell `0<=rho<=lambda` lies strictly inside the two-split entropy region.**

More quantitatively,
\[
\frac{\beta-2\rho}{1/2-\rho}
\ge \frac34
\]
throughout the whole target strip; the worst limit is `beta -> 7/12`, `rho -> lambda=1/6`. Thus one may fix, for example,
\[
\varepsilon_0=\frac15,
\]
so `1/2+epsilon_0=7/10<3/4`, uniformly. The primary theorem therefore supplies some fixed
\[
\delta_0=\delta_{BG}(1/5,3)>0
\]
independent of the residual cell.

After paying logarithmic and divisor-bounded factors, choose any fixed
\[
0<\delta_*<\delta_0
\]
with enough slack. Then on every nonexceptional fixed off-zero Route213 cell,
\[
\boxed{\mathcal T_{pr}(K)\ll P(\log N)^{O(1)}p^{-\delta_*}.}
\]
This is a theorem-level prime-specific gain, but the published `delta_0` is existential rather than numerically explicit.

## 5. Prime-saving threshold and the unconditional collar

Route213 already computes that a prime-specific gain `p^{-sigma}` deletes the cell if
\[
\boxed{
\sigma>
\frac{2\beta-1-\rho}{4(1/2-\rho)}.}
\]
Thus the two-split Bourgain--Garaev gain yields an **unconditional nonempty fixed-power collar** near the residual transition `rho=lambda` for every fixed `beta` in the target strip. Explicitly, put
\[
d=\lambda-\rho,\qquad a=\frac12-\lambda=\frac32-2\beta.
\]
For `delta_*<1/4`, the sufficient and exact inequality is
\[
\boxed{
d<\frac{4\delta_*a}{1-4\delta_*}.}
\]
Because `delta_*>0`, this collar is nonempty. No numerical polygon farther from `rho=lambda` is claimed because Bourgain--Garaev do not expose a numerical lower bound for `delta_0`.

## 6. Why splitting only one variable is not free

If only `d=a+rm` is split, then the residual phase is
\[
e_r(C\bar\ell\bar k),
\]
which is a **joint coefficient of `(ell,k)`**, not a product of individual coefficients. Theorem 13 does not permit such a joint mask.

A multiplicative-character expansion can separate it, but a blind Cauchy/Parseval conversion has `l^1` cost up to `phi(r)^{1/2}` (and Gauss-type examples make square-root Fourier mass natural). Hence the one-split entropy line cannot be advertised as a zero-cost theorem without a new joint-coefficient or signed-character input.

Therefore the minimal source-legal no-positive-power split is **two variables**, not one.

## 7. Hostile scope audit

1. **Arbitrary squarefree residual `r`:** the algebra only uses `(p,r)=1`; no prime factorization of `r` is invoked. Squarefreeness is inherited from the physical `mu(q)` support.
2. **Signed structure:** `mu(q)=mu(p)mu(r)=-mu(r)` on `q=pr`. The outer `mu(r)` remains untouched. The tensor estimate is coefficient-uniform; it does not spend the sign by replacing the physical family with a different object.
3. **Nonunit classes:** the reciprocal off-zero component already has `(d ell k,q)=1`; only unit residue classes modulo `r` are split. Nonunits are not silently assigned inverses.
4. **Smooth weights:** separate smooth weights are absorbed into the individual bounded coefficients. At interval boundaries, a bounded partition/refinement costs no power.
5. **`Lambda` / prime powers:** normalize `Lambda(ell)` by `log(2T)` and pay a logarithm. The primary theorem allows that bounded coefficient, so prime-power terms in `Lambda` need not be removed.
6. **Modulus prime powers:** the Route205 core is primitive squarefree and `mu(q)` kills nonsquarefree `q`; the giant factor `p` is prime by anatomy.
7. **Fixed adversarial `N` and material frequencies:** for nonzero material `h`, `K=Nh`. Since `H=N^{beta-1/2}` and `p=N^{1/2-rho}`, throughout the residual strip `H<p` by at least exponent `1/4`; hence `p` cannot divide nonzero `h`. If `p` does not divide fixed `N`, the Bourgain--Garaev numerator is a unit modulo `p`. Giant primes `p|N` form only `O_beta(1)` exceptional choices and are isolated rather than fed into the theorem.
8. **Zero frequency:** `h=0` is outside the prime-field theorem. Route205 is explicitly an off-zero component; this provisional does not claim to control the zero/principal component or whole U1.
9. **Family restoration:** the “no `r^c`” statement concerns the CRT residue blocks. Existing `r`, `p`, frequency, and physical family restoration must still be inherited exactly from Route213.
10. **Transition/equality collars:** the entropy inequalities are used with fixed positive margins. The two-split theorem has uniform entropy surplus on the Route213 strip, but older Route205 factorization equality collars not included in the Route213 core are not silently absorbed.

## Blind provisional verdict

**PROVISIONAL PASS WITH STRENGTHENING.**

- The literal full three-variable tensor split has zero positive-power `r` restoration and entropy line
  \[
  \rho<(4\beta-1)/10.
  \]
- A stronger source-legal **two-variable partial split** also has zero positive-power `r` restoration and has entropy line
  \[
  \rho<(4\beta-1)/6,
  \]
  which contains the entire Route213 residual strip.
- Bourgain--Garaev then gives a uniform existential prime saving `p^{-delta_*}` on this component.
- Combining with the exact Route213 deficit proves a **nonempty fixed-power residual collar** next to `rho=2beta-1` for every target `beta`.
- The theorem does **not** currently quantify `delta_*`, so it does not certify the entire residual strip or a numerical global polygon.
- One-variable splitting is not free because the residual `r`-phase becomes a joint two-variable coefficient.

Goldbach remains open; this is a component theorem/candidate integration only.
