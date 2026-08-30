# G237 RESULT — adversarial verdict on G230 theorem-interface no-go

## Verdict

**G230's actual theorem-interface no-go survives.** After independently reconstructing the Route106 boundary and auditing the cached primary statements with all legal modulus/variable orientations, I found no existing theorem among classical Bombieri–Vinogradov, Maynard III, Yang 2026, Fouvry–Radziwill, Wright 2026, or Runbo Li v6 that controls a relative-open central double-giant ordinary boundary box.

Goldbach remains **OPEN**.

## Independently reconstructed central block

For

\[
R=\exp((\log\log N)^3),
\qquad
I=(17/33,9/17),
\]

Route106 gives every macroscopic crossing `c>R^2` uniquely as

\[
c=P^+(c)m=p\,m,
\qquad m\le R=N^{o(1)}.
\]

On the clean central double boundary, with `t_i in I`,

\[
p_i=N^{t_i+o(1)},
\qquad
b_i=N^{1-t_i+o(1)},
\qquad
1-t_i\in(8/17,16/33),
\]

and the ordinary structural equation is

\[
p_1m_1b+p_2m_2d=N.
\]

Each outer shell `p_im_i` therefore has exactly one polynomial giant factor and otherwise only subpower factors.

## Decisive no-go checks

1. **Classical BV.** If `p_1` is the prime variable, its scale is `N^{t_1}` while the opposite modulus is `N^{t_2}`. BV would need `t_2<t_1/2`, but
   \[
   t_2-t_1/2>17/33-9/34=281/1122>0.
   \]
   Swapping sides is identical. At global composite scale BV only reaches `N^{1/2}`, while `t_i>17/33`.

2. **Maynard III.** `MainProp` requires a middle modulus factor with exponent between `6delta` and `1/10-3delta`; here `delta=t_2-1/2>1/66>1/90`, so that interval is already empty. `SecondProp`, `Triple`, and `ExtendedTypeII` likewise require genuine polynomial middle factors absent from `p_2m_2`. For `Zhang`, giant in `Q_2` forces `12t_2<4`; giant in `Q_1` gives, depending on the inner factor assignment, either `t_1+t_2<1` or `t_1+3t_2<2`, while the central minima are `34/33>1` and `68/33>2`. Ultra-short and whole-product assignments also fail. `DoubleDivisor` loses the giant-prime condition; Maynard's prime corollary instead needs a modulus divisor around `x^{2/5+delta}` to `x^{3/7}`, which `p*m` does not have.

3. **Runbo Li v6.** Direct prime theorems must be normalized by the **prime length**. If the theorem prime is `p_1~N^{t_1}`, then `x=N^{t_1}` and the opposite giant modulus has relative exponent
   \[
   t_2/t_1>(17/33)/(9/17)=289/297.
   \]
   This rules out `t11` and the Section-4 exact prime regions (`t47/t413/case4`). A tempting `29/56` strip appears only after the illegal substitution `x=N`; at that scale `p_1m_1b` is composite, not the theorem prime. For the genuine composite inner product at global scale `x=N`, an exhaustive scan of `l33,l34,l35,l42,l43,l44,l45,l52`, with the giant in every modulus slot and inner factor exponents `0,t_1,1-t_1,1`, found no central candidate.

4. **Yang 2026.** With theorem prime `p_1` and `l=m_1b`, the arbitrary-`d` slot would require `t_2<1-t_1`, impossible since `t_1+t_2>34/33`. Putting the giant in the well-factorable slot is structurally impossible: a prime-times-subpower shell cannot satisfy the required factorization for every split of the level. All mixed assignments reduce to these two failures.

5. **Fouvry–Radziwill / Wright.** There is a legal regrouping that G230 should explicitly add: aggregate `p_1b` into the long arbitrary coefficient and use `m_1` as the ultra-short convolution factor. It does not itself reintroduce a quotient-prime condition. Nevertheless FR requires
   \[
   N_{short}\le Q^{-11/12}X^{17/36-\varepsilon},
   \]
   and Wright requires
   \[
   N_{short}\le Q^{-33/28}X^{17/28-\varepsilon}.
   \]
   Both upper exponents are exactly zero at `Q=X^{17/33}` and negative for every strict central `Q>X^{17/33}`. Their alternative levels `53/105` and `45/89` are also below `17/33`. FR's prime-modulus variant has the same endpoint. Wright's internal fixed `R` is mapped in the proof to the short convolution length, not to Route106's outer cutoff multiplier.

## Residue uniformity, separately

- Classical BV and the relevant Maynard formulations use max/sup over residue classes, so the growing/moving Goldbach residue is not their obstruction.
- Runbo Li v6 globally assumes a fixed nonzero `a`; Yang likewise has fixed-`a` dependence. These are additional independent applicability gaps.
- FR/Wright permit some growing `a` but impose explicit size windows such as `|a|<=X/12` or `X/3`; the common Goldbach target is `a=N_target~X`, so the literal statement does not automatically fit. Their exponent geometry already fails first.

## Corrections to G230

The negative conclusion should be retained, but the argument should explicitly record:

1. the legal FR/Wright regrouping `long=p_1b`, `short=m_1`, which fails only because their endpoint is exactly `17/33`; and
2. the Li v6 scale trap: its attractive two-factor prime regions are measured relative to the **prime's own length**, giving central outer modulus exponent at least `289/297`, not about `17/33`.

These are genuine adversarial additions, not changes to the final verdict.

## Weakest missing theorem

It would suffice to prove, on some relative-open rectangle `J_1 x J_2 subset I^2`, a dispersion estimate at the **global Goldbach scale** for the structured coefficient

\[
a_{t_1}(n)=
\sum_{\substack{m_1\le R,\ p_1m_1b=n\\p_1m_1\asymp X^{t_1},\ b\asymp X^{1-t_1}}}
\mu(m_1)\log b,
\]

averaged over the exact outer moduli

\[
q=p_2m_2\asymp X^{t_2},
\qquad p_2\text{ prime},\quad m_2\le R,
\]

uniformly in the growing Goldbach target and with a smooth quotient weight selecting `d=(N-n)/q~X^{1-t_2}`.

An arbitrary-log saving is sufficient only if the theorem **aggregates the `m_1,m_2` sums internally**. A bound for each fixed pair `(m_1,m_2)` would require a fixed power saving, because

\[
R=\exp((\log\log X)^3)>(\log X)^A
\]

for every fixed `A` eventually. This structured beyond-square-root dispersion theorem, not a direct prime AP theorem, is the precise missing analytic input exposed by the hostile audit.

See `TRACE.md` for the complete source ledger, theorem-by-theorem inequalities, orientation scan, and residue analysis.
