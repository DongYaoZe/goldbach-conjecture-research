# G191 RESULT — Yang 2026 does not fit the strict-high-high Route094 Möbius shell

Date: 2026-08-30  
Durable child: `goldbach-g191-260830`  
Logical session: `s_2f1d82c6d1cfeaa7f82dc210`

## Verdict

**No new complete strict-high-high Route094 anatomy or exponent box is certified by Zhiyuan Yang's 2026 convolution-type Bombieri–Vinogradov theorem.**

The source is genuinely relevant: Yang proves strong convolution-form distribution for

\[
\ell p\equiv a\pmod{qd}
\]

with an arbitrary divisor-bounded `d`-coefficient and a well-factorable `q`-coefficient. That is much closer to the Route094 equation than the ordinary one-prime AP theorems audited earlier.

Nevertheless, an exact mapping exposes several independent mismatches. The cleanest is a **prime-prime arithmetic witness** contained in every symmetric post-BC shell

\[
A=C=N^t,\qquad \frac{17}{33}<t<\frac{8}{15}.
\]

Take both Möbius variables `a,c` prime, with `(a,N)=1`. Factoring `c` by its largest prime is then trivial: `p=c`, `r=1`, and Yang's convolution variable is `\ell=d`. The exact equation gives

\[
\ell p=cd\equiv N\pmod a,\qquad
\ell\asymp N^{1-t},\quad p\asymp N^t,\quad a\asymp N^t.
\]

There are only two exact ways to split the prime modulus `a` into Yang's `qd` variables:

1. put `a` into Yang's arbitrary divisor-bounded `d` slot. Then `\theta=t` and `\nu=1-t`, while Yang Theorem 1.2 requires `\theta<\nu-\varepsilon`. This is impossible because `t>1/2`;
2. put `a` into Yang's well-factorable `q` slot. Here `\nu=1-t\in(3/8,1/2)`, so Yang's level is
   \[
   Q=N^{\mathcal L(\nu)-\varepsilon}
    =N^{5/4-t-\varepsilon}.
   \]
   The modulus size `a~N^t` is below `Q`, but the needed coefficient is nonzero on primes `q~N^t`. Under the mandatory balanced factorization `Q_1=Q_2=Q^{1/2}`, every well-factorable sequence vanishes on such primes because
   \[
   t>\frac{5/4-t}{2}\iff t>\frac5{12}.
   \]
   Hence no legal well-factorable weight can equal the prime-shell Möbius coefficient. Any bounded finite sum of legal well-factorable weights also vanishes there.

Since a prime has no third factorization, this is an **exact Yang no-match anatomy** throughout the entire first post-BC collar. The obstruction is already present before Route093 zero-mode bookkeeping.

There are two further independent problems in the full largest-prime anatomy:

- the exact residue is the growing Goldbach target `N`, whereas Yang's theorem and the Pascadi lemma it imports are stated with an implied constant depending on a fixed residue `a`;
- away from the prime `c` witness, preserving a fixed residue forces the Möbius cofactor into a signed, `p`-dependent coefficient on `\ell`, while Yang's main theorem has an unweighted `\ell`-sum.

The natural least-prime/Möbius modulus coefficient also remains **Type-I/II decomposable but not well-factorable**, exactly as in G131. Yang's use of triply-well-factorable technology inside the proof does not weaken the main hypothesis to “admits one convenient factorization.”

Therefore Yang 2026 is a useful nearby theorem, but it does not cross the Route094 parity/anatomy barrier as currently stated. Goldbach remains open.

---

## 1. What Yang actually proves

Primary source used:

Zhiyuan Yang, *Convolution-type Bombieri-Vinogradov theorem with well-factorable Weights, and its applications*, arXiv:2608.13299 (2026).

The primary TeX was cached at

`outputs/G191/sources/recent2.tex`

with SHA-256

`9bb792063f09f3537455c657e1d8bbdf909d3b1dac479ecd71be6acd09b5c86a`.

Yang defines a level-`Q` weight `lambda_q` to be well-factorable in the standard BFI sense: **for every** split `Q=Q_1Q_2`, one must have

\[
\lambda_q=\sum_{q_1q_2=q}\alpha_{q_1}\beta_{q_2},
\]

with 1-bounded factors supported on `q_i<=Q_i`.

His main convolution estimate has the form

\[
\sum_d\sum_q\gamma_d\lambda_q
\left(
\sum_{\ell\sim L}\sum_{\substack{p<x/\ell\\ \ell p\equiv a\; (qd)}}1
-\frac1{\varphi(dq)}
\sum_{\ell\sim L}\sum_{\substack{p<x/\ell\\(\ell p,dq)=1}}1
\right)
\ll_{\varepsilon,A,a}\frac{x}{(\log x)^A},
\tag{1}
\]

where

\[
L=x^\nu,\qquad d\sim x^\theta,\qquad
0<\theta<\nu-\varepsilon,
\]

`gamma_d` is divisor-bounded and `lambda_q` is well-factorable of the stated level.

For `3/8<=nu<=1/2`, Theorem 1.1 gives

\[
\mathcal L(\nu)=\frac14+\nu.
\tag{2}
\]

For `nu>=3/8`, Theorem 1.2 uses

\[
\mathcal L(\theta,\nu)=\mathcal L(\nu)-\theta.
\tag{3}
\]

The proof uses Pascadi's triply-well-factorable convolution estimate internally, but the hypothesis on the outer `lambda_q` in Yang's theorem is still the ordinary two-way, every-split well-factorability above.

---

## 2. Exact Route094-to-Yang map

Start from a `d>1` fixed-share Route094 shell

\[
a\asymp N^\alpha,\quad b\asymp N^{1-\alpha},\quad
c\asymp N^\gamma,\quad d\asymp N^{1-\gamma},
\qquad ab+cd=N,
\tag{4}
\]

with coefficient

\[
\mu(a)\mu(c)\log b\log d.
\tag{5}
\]

Factor `c` uniquely on its squarefree support by its largest prime:

\[
c=pr,\qquad p=P^+(c),\qquad \mu(c)=-\mu(r).
\tag{6}
\]

If `p=N^{\kappa+o(1)}`, then

\[
r=N^{\gamma-\kappa+o(1)}.
\]

To preserve a residue independent of `r`, define

\[
\ell=rd.
\tag{7}
\]

Then the original equality implies the exact congruence

\[
\boxed{\ell p=cd\equiv N\pmod a.}
\tag{8}
\]

Thus the most favorable direct map is

\[
\begin{array}{c|c}
\text{Yang variable} & \text{Route094 variable}\\ \hline
x & N\\
p & P^+(c)\\
\ell & r d\\
a_{\rm residue} & N\\
qd & a
\end{array}
\tag{9}
\]

and

\[
\nu=1-\kappa.
\tag{10}
\]

This uses only the single opposite Möbius variable `a` as modulus. Using the whole product `ab` or `cd` as modulus is possible but strictly less favorable, because it makes the modulus product-macroscopic. The negative audit therefore grants the best minimal-modulus formulation (9).

The opposite orientation, factoring `a` and taking the modulus to be `c`, is identical by symmetry.

---

## 3. The prime-prime witness: an exact failure with no Möbius-cofactor complication

Set

\[
\alpha=\gamma=t,\qquad \frac{17}{33}<t<\frac{8}{15}.
\tag{11}
\]

Inside this shell restrict to

\[
a\ \text{prime},\qquad c\ \text{prime},\qquad (a,N)=1.
\tag{12}
\]

This arithmetic sector is only logarithmically sparse. More importantly for theorem matching, it makes the largest-prime decomposition trivial:

\[
p=c,\qquad r=1,\qquad \ell=d.
\tag{13}
\]

Therefore

\[
\ell\asymp N^{1-t},\qquad p\asymp N^t,\qquad
\ell p\equiv N\pmod a,\qquad a\asymp N^t.
\tag{14}
\]

The Möbius sign of `c` is now the constant `-1`; there is no signed cofactor hidden in `\ell`. Consequently any failure below is a pure Yang modulus-hypothesis failure, not an artifact of a complicated Buchstab coefficient.

### 3.1 Putting `a` in the arbitrary `gamma_d` slot fails the length condition

Take

\[
d_Y=a,\qquad q_Y=1.
\]

Then

\[
\theta=t,\qquad \nu=1-t.
\tag{15}
\]

But Yang Theorem 1.2 requires

\[
\theta<\nu-\varepsilon.
\]

For every strict-high-high `t>1/2`,

\[
t>1-t.
\]

Hence the arbitrary divisor-bounded slot cannot carry the whole prime modulus.

### 3.2 Putting `a` in the well-factorable `lambda_q` slot fails exactly

The only other factorization of the prime modulus is

\[
d_Y=1,\qquad q_Y=a.
\tag{16}
\]

Now

\[
\nu=1-t\in(3/8,1/2),
\]

so by (2)

\[
Q=N^{5/4-t-\varepsilon}.
\tag{17}
\]

The prime modulus itself is small enough for the level, because `t<5/8`. But the **coefficient is illegal**.

Take the balanced split

\[
Q_1=Q_2=Q^{1/2}.
\tag{18}
\]

For every prime `q~N^t` in the shell,

\[
q>Q^{1/2}
\]

since

\[
t>\frac{5/4-t}{2}
\iff
 t>\frac5{12}.
\tag{19}
\]

A prime has no factorization `q=q_1q_2` with both `q_i<=Q^{1/2}`. Therefore every level-`Q` well-factorable sequence satisfies

\[
\lambda_q=0
\tag{20}
\]

on this prime shell. The Route coefficient is `mu(q)=-1`, so equality is impossible.

The support argument is linear: every bounded finite sum of level-`Q` well-factorable sequences also vanishes on the same primes. Thus no bounded-sum repair exists.

At the two relevant endpoints the margin is explicit:

\[
\begin{array}{c|c|c|c}
t&\nu&\mathcal L(\nu)/2&t-\mathcal L(\nu)/2\\ \hline
17/33&16/33&97/264&13/88\\
8/15&7/15&43/120&7/40
\end{array}
\tag{21}
\]

so this is not a boundary-rounding issue.

### 3.3 There is no intermediate modulus split

Because the Route modulus `a` is prime, its only factorizations into Yang's two modulus variables are precisely (15) and (16). Both fail. Hence the prime-prime sector is an **exact no-match certificate** for Yang on every symmetric post-BC shell in (11).

---

## 4. Why Yang's triply-well-factorable technology does not rescue the Möbius coefficient

A tempting response is that Yang's proof uses Pascadi's triply-well-factorable estimates, so perhaps the Route Möbius coefficient needs only one convenient three-factor decomposition.

That is not what the theorem states. Yang explicitly defines and assumes ordinary well-factorability of `lambda_q`: it must factor for **every** two-way level split.

This distinction is exactly the one isolated in G131. The natural least-prime coefficient there is squarefree, Siegel–Walfisz, and Buchstab/Type-I/II decomposable, but not classically well-factorable. The obstruction is support-theoretic, not a failure to find a clever decomposition.

The same obstruction applies to a Yang modulus partition. If an attempted `lambda_q` is nonzero on a prime larger than `Q^{1/2}`, or on a semiprime whose large prime factor exceeds `Q^{1/2}` so that no balanced factorization exists, then the required balanced convolution vanishes there. A bounded finite sum cannot fix this.

Yang's special Iwaniec upper-bound sieve weights are legal because they were designed to have the required factorization structure. Replacing the exact Möbius shell by such a sieve weight is not an identity and loses the signed Route094 object.

Therefore

\[
\boxed{\text{Type-I/II decomposable} \not\Rightarrow \text{Yang-well-factorable}.}
\tag{22}
\]

---

## 5. Growing residue is a second independent theorem gap

Under the exact map (9), Yang's residue is

\[
a_{\rm Yang}=N.
\tag{23}
\]

The source states the estimate with

\[
\ll_{\varepsilon,A,a},
\]

and the decisive Pascadi convolution lemma quoted in Yang's proof is likewise stated for fixed nonzero `a` with an implied constant depending on `a`.

For a pointwise Goldbach theorem, `N` is the asymptotic variable. A constant allowed to depend arbitrarily on `N` gives no uniform estimate. Thus the printed theorem cannot simply be invoked with `a=N`.

The coprimality condition can be satisfied on the witness by restricting to prime moduli `a\nmid N`; this does **not** solve the growth problem.

Nor can one replace the residue by `1` uniformly using `N^{-1}` modulo each modulus: that inverse changes with the varying modulus and does not preserve a single dyadic product variable `\ell p` to which Yang's theorem applies.

Yang's introduction quotes an older theorem with a maximum over reduced residues, but that result is confined to the classical square-root modulus scale. It is not the new beyond-root convolution theorem.

Hence a **uniform growing-residue Yang theorem** would itself be new input.

---

## 6. General largest-prime anatomy creates an additional signed `ell` coefficient

For completeness, return to

\[
c=pr,\qquad p=P^+(c),\qquad r>1.
\]

The fixed-residue choice `\ell=rd` produces a coefficient of the schematic form

\[
F_p(\ell)=
\sum_{rd=\ell\atop P^+(r)<p}
\mu(r)\log d\,W_{p,r,d},
\tag{24}
\]

plus the smooth quotient weight

\[
\log\frac{N-p\ell}{a}
\]

on solutions.

The ordinary logarithmic and smooth fixed-share weights can be separated or partially summed with only logarithmic losses; the negative certificate grants that bookkeeping.

The important point is that Yang (1) has no arbitrary signed `F_p(\ell)` coefficient. `F_p` is also `p`-dependent because of the largest-prime constraint.

If one tries to keep `r` separate and use `\ell=d`, the congruence becomes

\[
dp\equiv N\overline r\pmod a,
\]

whose residue depends on `r` and, through the modular inverse, on the varying modulus. Thus relabelling cannot simultaneously produce Yang's fixed residue and remove the Möbius cofactor from `\ell`.

This is not needed for the prime-prime no-match, but it blocks the naive extension to the full largest-prime partition even if the modulus weight were repaired.

---

## 7. Factor-family and modulus-size bookkeeping

No hidden favorable family count is omitted in the decisive witness:

- `r=1`, so there is no largest-prime cofactor family to restore;
- `c` itself is Yang's prime variable;
- `a` itself is the modulus family;
- the only extra localizations are smooth/dyadic share partitions, costing logarithms rather than powers.

For a general `c=pr`, applying a theorem separately for fixed `r` does not solve the interface: removing `r` from `\ell` makes the residue modulus-dependent, while retaining it produces (24). Any attempt to freeze more factors must restore their full family afterward.

The favorable minimal modulus in (9) is `a~N^\alpha`, not the full product `ab`. Therefore the no-match is **not** being caused artificially by choosing an unnecessarily large modulus. On the prime-prime witness the numeric modulus lies below Yang's formal distribution level; the obstruction is exactly the split/order hypothesis.

---

## 8. Route093 zero-mode requirement remains binding

Yang's estimate is a progression **discrepancy**: it subtracts an explicit `1/phi(dq)` main term. It does not say that the main term of a prime, smooth, semiprime, or other arithmetic subsector is small.

Route093 allows a high-high zero mode to be deleted only after all arithmetic subsectors have been recombined into the complete smooth two-Möbius shell. Therefore even a successful Yang estimate on one specially factorable anatomy could not by itself delete that anatomy from the centered minor.

G191 makes no such deletion. The prime-prime sector already fails the Yang theorem hypotheses, so the required complete-shell off-zero coverage is absent before the zero-mode recombination stage.

This is consistent with G176/G187: restricted arithmetic gains are useful local information, but they do not become a complete Route094 deletion without exhaustive anatomy coverage.

---

## 9. What a genuinely useful Yang-style extension would have to add

A future theorem in Yang's direction could become relevant if it supplied, simultaneously:

1. **uniformity in a growing Goldbach residue** `a=N` for `|a|` on the natural `x` scale;
2. an **arbitrary or structured signed convolution coefficient on `ell`** capable of retaining (24), rather than only the unweighted `ell` sum;
3. a modulus-weight class strictly larger than classical well-factorability, containing the exact least-prime/Möbius coefficients from G131 or an exact finite arithmetic partition covering them;
4. enough flexibility that when the arbitrary `gamma_d` factor is too long (`theta>=nu`), the remaining prime/semiprime modulus states are still legal;
5. explicit main-term control compatible with Route093 after all arithmetic anatomies are recombined.

The prime-prime witness shows that points 3–4 are necessary even when the signed `ell`-cofactor problem disappears entirely.

---

## Classification

- Yang primary source: **read directly and cached**.
- Exact Route094 largest-prime to `ell p ≡ a (mod qd)` map: **derived**.
- Best minimal modulus map: **used**; the negative result is not an oversized-modulus artifact.
- Modulus size on the prime-prime witness: **numerically within Yang's level** if put in `q`.
- Whole prime modulus in arbitrary `gamma_d`: **illegal**, because `theta=t>nu=1-t`.
- Prime-shell Möbius coefficient in `lambda_q`: **not well-factorable**.
- Bounded finite sum of legal well-factorable coefficients: **impossible on the same support**.
- Natural G131 least-prime/Möbius coefficient: **not repaired by Yang's factorability hypothesis**.
- General largest-prime Möbius cofactor as Yang's unweighted `ell`: **no exact theorem slot**.
- Fixed residue versus Goldbach target `N`: **published theorem is not uniform in the required growing residue**.
- Route093 partial-sector zero-mode deletion: **not legal and not used**.
- New symmetric post-BC complete shell from Yang 2026: **none**.
- Goldbach conjecture: **open**.

## Bottom line

Yang 2026 is close enough to Route094 that it deserved a direct source audit, but its strongest useful feature—the combination of an arbitrary divisor-bounded modulus factor with a well-factorable second modulus factor—still misses the exact Möbius shell.

The decisive failure can be seen without any complicated parity coefficient: on the prime-prime subanatomy, the arbitrary modulus slot is too long and the alternative prime modulus coefficient is forbidden by the very definition of well-factorability. The full shell then has the additional growing-residue and signed-`ell` problems.

So the result is a **no-match certificate, not a new covered box**.

---

## Provenance used

- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G191.md`.
- Routes 088, 089, 093, 094, 096.
- G131, G176, G178, G187 `RESULT.md` and `TRACE.md`.
- Zhiyuan Yang primary TeX: `outputs/G191/sources/recent2.tex`, SHA-256 `9bb792063f09f3537455c657e1d8bbdf909d3b1dac479ecd71be6acd09b5c86a`.
- Raw arXiv source archive: `outputs/G191/sources/yang_2608.13299.tar`, SHA-256 `89ca9cf5a72933b1f5d48fd42eae39284fdd86fdf0c9992af592c64923fb83c6`.

No Lean/lake command was used. No push was performed.
