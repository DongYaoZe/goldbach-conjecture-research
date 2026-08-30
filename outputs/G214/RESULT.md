# G214 RESULT — giant-prime/cofactor Möbius recombination

## Verdict

**`proved_lemma / structured_reduction / route_negative`**.

For the positive-density G197 family

\[
a=pm\asymp X^t,\qquad \frac{17}{33}<t<\frac9{17},
\qquad m\asymp X^s,\quad 0<s<2t-1,
\]

with `p=P^+(a)` prime and `m` squarefree, preserving the Möbius sign and recombining `m` with the dense `b` variable gives a useful exact structure, but **not** the hoped-for unconditional `p\!-​\Lambda` packet.

The decisive facts are:

1. A localized `m` shell is a difference of two cumulative `\mu*\log` cutoffs. The two `\Lambda` terms cancel **exactly**. A literal `\Lambda` appears only after an artificial cumulative completion.
2. The completion tail has complementary divisor length `\asymp b`; it is therefore the same power scale as the original packet, not a negligible boundary error.
3. The exact shell coefficient
   \[
   \beta_{M,B}(n)=\sum_{mb=n\atop m\asymp M,\,b\asymp B}\mu(m)\log b
   \]
   is nevertheless divisor-bounded (after division by `\log X`) and satisfies Maynard's full Siegel–Walfisz condition, thanks to the long dense `b` variable.
4. Applying Maynard's Zhang Type-II theorem to `p\,\beta(n)` still requires a factorization of the *other* modulus `c`. The new admissible factorization intervals are strict subsets of the old Route097 factorization interval. Hence the positive-density **double-nonfactorable** core is untouched.
5. The Fouvry–Radziwiłł, Wright, Yang, Assing–Blomer–Li, and fixed-target circle-method/Goldbach statements checked independently do not cover the remaining complete signed packet.

So G214 gives an exact signed reduction and a clean theorem target, but **does not produce a complete provable saving for the whole G197 positive-density residual**.

Goldbach remains open.

---

## 1. Geometry of the giant-prime family

Put

\[
r:=2t-1>0.
\]

Take a dyadic cofactor slice

\[
m\asymp M=X^s,\qquad 0<s<r,
\]

and write

\[
p\asymp P=X^{t-s},\qquad b\asymp B=X^{1-t}.
\]

Since `t<9/17<2/3`, we have `r<t/2`; therefore `s<r<t/2` and

\[
t-s>s.
\]

Thus `p\gg m` by a fixed power on every fixed exponent slice. Consequently `p=P^+(pm)` and `p\nmid m` are automatic, and on the squarefree cofactor support

\[
\boxed{\mu(pm)=-\mu(m).}
\]

This is precisely the sign that must be preserved rather than replaced by an absolute value.

Set

\[
n:=mb,\qquad n\asymp H:=MB=X^{1-t+s}.
\]

Then the Route086 product equation becomes

\[
\boxed{pn+cd=N.}
\]

The two factors of the recombined sequence have exponents

\[
\log_X P=t-s,
\qquad
\log_X H=1-t+s,
\]

which range between `1-t` and `t`; they are near-balanced around `X^{1/2}`.

---

## 2. Exact truncated `\mu*\log` identity

For `R\ge1`, define

\[
T_R(n):=\sum_{\substack{m\mid n\\m\le R}}\mu(m)\log\frac{n}{m},
\qquad
E_R(n):=\sum_{\substack{m\mid n\\m>R}}\mu(m)\log\frac{n}{m}.
\]

The full divisor identity `\mu*\log=\Lambda` gives coefficientwise

\[
\boxed{T_R(n)=\Lambda(n)-E_R(n).}
\tag{2.1}
\]

Hence for every hard shell `U<m\le V`, exactly

\[
\begin{aligned}
\sum_{\substack{m\mid n\\U<m\le V}}
\mu(m)\log\frac{n}{m}
&=T_V(n)-T_U(n)\\
&=\boxed{E_U(n)-E_V(n)}.
\end{aligned}
\tag{2.2}
\]

The `\Lambda(n)` terms in the two cumulative endpoints cancel identically.

This is the central G214 obstruction:

\[
\boxed{
\text{a genuine localized cofactor shell contains no surviving }\Lambda\text{ term after exact recombination.}
}
\]

It is exactly the shell-vs-cumulative phenomenon emphasized by Route093.

The tail has the complementary-divisor form

\[
\boxed{
E_R(n)=\sum_{\substack{b\mid n\\ b<n/R}}
\mu(n/b)\log b.
}
\tag{2.3}
\]

For the natural shell cutoff `R\asymp M` and `n\asymp MB`, the complementary length is

\[
\frac{n}{R}\asymp B=X^{1-t}.
\]

Thus the object introduced by completing the shell to a full `\Lambda` convolution lives on **exactly the original dense `b` scale**.

It is not a lower-dimensional or power-sparse endpoint.

### Smooth shells

The same conclusion is not an artifact of hard cutoffs. If `w(m)` is a smooth compactly supported cofactor-shell weight, discrete Stieltjes summation gives

\[
\sum_{m\mid n}\mu(m)\log(n/m)w(m)
=-\int T_y(n)\,dw(y)
\]

(with the usual endpoint convention). Substituting (2.1), the constant `\Lambda(n)` integrates against the total jump of `w`, which is zero for a compact shell. Therefore the smooth shell is again entirely a weighted superposition of the tails `E_y`.

So no choice of ordinary smooth dyadic localization restores a `\Lambda` main coefficient.

---

## 3. Exact giant-prime packet

After localizing `p\asymp P`, `m\asymp M`, and `b\asymp B`, define

\[
\boxed{
\beta_{M,B}(n)
:=
\sum_{\substack{mb=n\\m\asymp M\\b\asymp B}}
\mu(m)\log b,
}
\tag{3.1}
\]

with the inherited smooth weights when the parent shell is smoothed.

Then the giant-prime slice is exactly the signed packet

\[
\boxed{
-\sum_{\substack{pn+cd=N}}
1_{p\asymp P}\,eta_{M,B}(n)\,\mu(c)\log d
}
\tag{3.2}
\]

up to the already-existing parent smooth/local weights and the `G_N(d)` atom bookkeeping from Route086.

No absolute value has been taken in `m`.

For hard product shells, fixing `p,n` merely intersects the legal divisor `m` with the intervals forced by

- `pm\asymp X^t`,
- `n/m\asymp X^{1-t}`,
- `m<X^r`.

The resulting interval is still a difference of two cumulative `T` cutoffs, so (2.2) applies and the two `\Lambda` terms cancel.

A standard Mellin separation of the smooth `W_A(pm)` factor (or a sufficiently fine multiplicative partition) separates the `p` and `m` weights at polylogarithmic cost. The resulting twists preserve all divisor and Siegel–Walfisz bounds below. Thus the dependence of the parent product shell does not create a hidden `\Lambda` term.

---

## 4. Boundary size: completion does not save anything by itself

For the slice `M=X^s`, the recombined length is

\[
H=MB=X^{1-t+s}.
\]

Completing `m\asymp M` to `m\le M` yields `T_M=\Lambda-E_M`, but (2.3) shows that `E_M` contains complementary divisors up to

\[
H/M\asymp B=X^{1-t}.
\]

This is a fixed positive power, approximately `X^{0.47}` throughout the first corridor.

A trivial absolute-mass bound already has the original scale:

\[
\sum_{n\asymp H}|\beta_{M,B}(n)|
\ll MB(\log B)^{O(1)}
=H(\log X)^{O(1)}.
\]

There is no power or logarithmic saving coming merely from the completion.

If one instead uses the artificial global cutoff `R=X^r`, then for a slice of exponent `s`

\[
\log_X(H/R)=2-3t+s,
\]

again a macroscopic positive exponent. Moreover that completion imports cofactor ranges not belonging to the fixed `p`/`a` shell.

Therefore

\[
\boxed{
\text{“p--}\Lambda\text{ + boundary” is exact only cumulatively, and the boundary is original-scale.}
}
\]

---

## 5. Positive structural result: `\beta_{M,B}` is Siegel–Walfisz

Although it is not `\Lambda`, the signed shell coefficient is substantially more structured than an arbitrary sequence.

Normalize

\[
\alpha_H(n):=\frac{\beta_{M,B}(n)}{\log X}.
\]

Then

\[
|\alpha_H(n)|\ll \tau(n),
\]

so it is divisor-bounded in the sense required by Maynard.

### Lemma

`\alpha_H` satisfies Maynard's exact Siegel–Walfisz condition:
for every `A>0`, every `d,q\ge1`, and `(a,q)=1`,

\[
\left|
\sum_{\substack{n\asymp H\\n\equiv a\pmod q\\(n,d)=1}}\alpha_H(n)
-
\frac1{\varphi(q)}
\sum_{\substack{n\asymp H\\(n,dq)=1}}\alpha_H(n)
\right|
\ll_A
\frac{H\tau(d)^{O(1)}}{(\log H)^A}.
\tag{5.1}
\]

### Proof

Open `n=mb`. For each `m\asymp M` with `(m,dq)=1`, the first sum requires

\[
b\equiv a\bar m\pmod q,
\qquad (b,d)=1.
\]

By inclusion-exclusion over divisors of `d`, elementary summation of `\log b` in a single arithmetic progression gives the expected reduced-residue average with error

\[
O\!\left(\tau(d)(\log B)^{O(1)}\right)
\]

uniformly in `q`. Averaging the same formula over the reduced residue classes modulo `q` produces exactly the second term in (5.1), without introducing any `\tau(q)` loss.

Summing the error over `m` gives

\[
O\!\left(M\tau(d)^{O(1)}(\log B)^{O(1)}\right).
\]

Since `H=MB` and `B=X^{1-t}` is a fixed positive power, this is smaller than

\[
H\tau(d)^{O(1)}(\log H)^{-A}
\]

for every fixed `A`. This proves (5.1).

Notably, the proof does **not** use cancellation of `\mu(m)`; the long dense factor `b` supplies the local equidistribution.

The same argument survives polylogarithmic Mellin twists needed to separate smooth product localizations.

So G214 does produce a clean theorem-facing sequence:

\[
\boxed{
\text{prime indicator }p\quad *\quad
\text{divisor-bounded SW shell coefficient }\beta_{M,B}.
}
\]

---

## 6. Maynard test: only factorable *other* moduli, with no new anatomy

Use `c\asymp X^t` as the modulus in

\[
pn\equiv N\pmod c.
\]

Write a candidate Maynard factorization

\[
c=q_1q_2,
\qquad q_1\asymp X^\rho,
\qquad q_2\asymp X^{t-\rho}.
\]

Maynard's Proposition `prpstn:Zhang` gives

\[
\rho>rac{12t-4}{5}+2\varepsilon.
\tag{6.1}
\]

There are two possible SW orientations.

### A. Put the prime `p` in Maynard's SW slot

Its exponent is `t-s`. The length hypotheses give

\[
\rho<1-t-s-\varepsilon,
\]

and therefore a legal interval can exist only if

\[
\boxed{
17t+5s<9-15\varepsilon.
}
\tag{6.2}
\]

Ignoring the epsilon margin:

\[
s<\frac{9-17t}{5}.
\]

### B. Put the recombined `\beta(n)` in Maynard's SW slot

Its length exponent is `1-t+s`. The two upper restrictions are

\[
\rho<2-3t+s-\varepsilon,
\qquad
\rho<t-s-\varepsilon.
\]

Thus

\[
\boxed{
s>\frac{27t-14}{5}+3\varepsilon}
\tag{6.3}
\]

and

\[
\boxed{
s<\frac{4-7t}{5}-3\varepsilon.}
\tag{6.4}
\]

For `s<2t-1` and a fixed margin from `t=9/17`, (6.4) is not the binding new condition.

Before epsilon trimming, the two possible `s` ranges meet at

\[
\frac{9-17t}{5}=\frac{27t-14}{5}
\iff
\boxed{t=\frac{23}{44}}.
\]

For example, at `t=21/40`, `r=1/20`, the two ranges are

\[
s<0.015,
\qquad
s>0.035,
\]

leaving a middle exponent interval `(0.015,0.035)`.

### But this is not new modulus coverage

The original Route097 symmetric Zhang window for a factorized modulus `c` has

\[
\frac{12t-4}{5}+O(\varepsilon)
<\rho<1-t-O(\varepsilon).
\tag{6.5}
\]

Both new upper bounds are **strictly smaller** than `1-t` for `0<s<r`:

\[
1-t-s<1-t,
\]

and

\[
2-3t+s
=(1-t)-(r-s)<1-t.
\]

Therefore every Maynard factorization usable after the G214 recombination already lies inside the old Route097 factorization anatomy.

In particular, if `c` belongs to the G197 nonfactorable family and has no divisor in the old legal Route097 interval, it certainly has no divisor in either of the narrower G214 intervals.

Hence

\[
\boxed{
\text{Maynard gives a valid centered-discrepancy bound on some recombined slices, but no new coverage of the double-nonfactorable residual.}
}
\]

Standard smooth/product/quotient localizations can be separated by Mellin/partial summation with polylogarithmic loss; the statement here concerns the same main-subtracted progression discrepancy architecture as Routes097/G183. Local principal terms still have to be globally recombined and are not being deleted sectorwise.

Maynard's `MainProp` and `SecondProp` do not repair this: their sequence-length ranges are away from the near-balanced interval `[1-t,t]`, and they too require nontrivial modulus factorization in the beyond-half regime.

---

## 7. Fouvry–Radziwiłł and Wright do not match the residual

For the product sequence `p\,\beta(n)`, the factor exponents are

\[
t-s,\qquad 1-t+s,
\]

and the modulus exponent is `t`.

For every `0<s<r`, both sequence factors are at most `X^t`; in the interior both are strictly shorter than the modulus.

### Fouvry–Radziwiłł

Their general dispersion theorem requires a genuinely unbalanced configuration, in particular a long factor satisfying a condition of the shape

\[
M>Q(MN)^\varepsilon.
\]

Here the larger factor has exponent at most `t`, equal to the modulus exponent, so this fails.

Their stated corollary branches require the short factor to have exponent at most `7/90`, `101/630`, or the still smaller `Q^{-11/12}X^{17/36}` range. In G214 the shorter factor is at least

\[
X^{1-t}>X^{8/17},
\]

far outside those ranges.

### Wright

Wright improves the same unbalanced-convolution interface. His Corollary `cor1.1.5` still requires the short factor to satisfy ranges such as

\[
N\le Q^{-33/28}X^{17/28-\varepsilon}
\]

or the `7/90`, `101/630` branches, and the latter improvements only allow `Q\le X^{45/89-\varepsilon}`. None matches the near-balanced factors with `Q=X^t`, `t>17/33`.

The fixed-factor Bettin–Chandee theorem is an ingredient for those unbalanced results, not a complete arbitrary-`c` theorem for (3.2).

So neither FR nor Wright gives the missing complete-shell estimate.

---

## 8. Yang's convolution theorem is close in shape but fails two hypotheses

Yang's 2026 Theorem 1.1 treats an `l\,p` convolution to levels at least `4/7`, which superficially resembles `n\,p` here.

However:

1. The beyond-half theorem is stated for the unweighted `l` variable (and its structured decompositions), not for an arbitrary signed shell coefficient `\beta_{M,B}(l)`. The bounded `f(l)` theorem quoted in Yang's introduction is only a half-level Bombieri–Vinogradov statement.
2. More decisively, Yang requires the modulus weight `\lambda_q` to be **well-factorable for every split of its level**. The actual coefficient on the other Route086 variable is `\mu(c)` on a dyadic shell. No theorem identifies that shell weight with a well-factorable sieve weight; G197's prime/semiprime/giant-prime support is precisely incompatible with silently assuming such factorability.

Thus Yang does not apply to the actual G214 modulus sum.

---

## 9. Assing–Blomer–Li and generic circle method do not close it

Assing–Blomer–Li's Theorem `thm-a` is a uniform Titchmarsh formula for

\[
\sum\Lambda(n)\tau(\sigma n+f),
\]

and `PrimeAp` is a theorem for a single prime sequence in arithmetic progressions with restricted multiplicative residue parameters. The packet (3.2) is a near-balanced prime times a signed SW convolution, with a second Möbius-weighted product side. It is not one of the stated ABL forms.

If one fixes `n` in `pn\equiv N\pmod c`, the residue denominator is of size

\[
n\asymp X^{1-t+s},
\]

which is not the tiny denominator parameter permitted in the ABL `PrimeAp` theorem relative to the prime variable.

For the circle method, Huang–Li's fixed-target binary Goldbach theorem is itself conditional on Elliott–Halberstam plus a Möbius-twisted Elliott–Halberstam hypothesis, and explicitly isolates a fixed-target `\Lambda`–`\mu` correlation as the parity obstruction. Moreover (3.2) is a product-sequence additive convolution rather than the ordinary binary `\Lambda(k)\Lambda(N-k)` sum.

Therefore “apply the circle method” is not an unconditional theorem interface for the remaining G214 packet.

---

## 10. What the recombination actually buys

The constructive output of G214 is the exact replacement

\[
\boxed{
\mu(pm)\log b
\quad\rightsquigarrow\quad
-\beta_{M,B}(n),\qquad n=mb,
}
\]

where `\beta_{M,B}` is

- signed,
- divisor-bounded after normalization,
- Siegel–Walfisz to arbitrary log power,
- near-square-root in length when paired with `p`,
- but **truncated**, not `\Lambda`.

This is a cleaner theorem-facing object than the raw positive-density anatomy, and it proves that the obstacle is no longer local equidistribution of the recombined coefficient.

The remaining obstruction is the modulus side.

Because G197 gives a positive-density family of `c\asymp X^t` with no Maynard divisor, the genuinely new theorem needed is a **signed-modulus beyond-half distribution estimate** of the following type (schematically):

\[
\boxed{
\sum_{c\asymp X^t}\mu(c)
\left[
\sum_{pn\equiv N\,(c)}
1_{p\asymp X^{t-s}}\beta_{M,B}(n)
-
\frac1{\varphi(c)}
\sum_{(pn,c)=1}
1_p\beta_{M,B}(n)
\right]
\ll_A \frac{X}{(\log X)^A},
}
\tag{10.1}
\]

uniformly for

\[
\frac{17}{33}<t<\frac9{17},
\qquad
0<s<2t-1,
\]

with the inherited smooth quotient/additive-share weights.

Crucially, (10.1) is a **signed** average in the nonfactorable modulus and is weaker in spirit than a full `L^1` Elliott–Halberstam statement. It is exactly the kind of estimate that could exploit the `\mu(c)` cancellation that Route097/G197 were forced to lose under absolute values.

No checked Maynard/FR/Yang/Wright/ABL theorem supplies (10.1).

That is the cleanest post-G214 target.

---

## 11. Claim status

### Proved lemmas in this child

1. `p=P^+(pm)` and `\mu(pm)=-\mu(m)` are automatic on fixed exponent slices `0<s<2t-1` in the first corridor.
2. Exact truncated identity (2.2): a dyadic/smooth cofactor shell is a difference of cumulative `\mu*\log` cutoffs, and its `\Lambda` terms cancel.
3. The completion boundary has complementary length on the original `b` scale and is not a small endpoint by support/size alone.
4. The normalized shell coefficient `\beta_{M,B}/\log X` satisfies Maynard's full Siegel–Walfisz condition.
5. The Maynard Zhang inequalities after recombination are (6.2)–(6.4), and their admissible `\rho` intervals are strict subsets of the old Route097 interval.

### Literature-interface conclusions

- Maynard: valid only on already-factorable other-modulus subsectors; no new coverage of the G197 double-bad anatomy.
- Fouvry–Radziwiłł: no match because the product is near-balanced and no factor exceeds the modulus by a power.
- Wright: same unbalanced mismatch; quoted improved branches do not reach this geometry.
- Yang: actual `\mu(c)` shell is not a stated well-factorable modulus weight, and the `l` coefficient mismatch remains.
- Assing–Blomer–Li: stated Titchmarsh/PrimeAP theorems do not have the required product-sequence shape.
- Circle method/Huang–Li: no unconditional fixed-target theorem matching this signed residual.

### Overall

**No complete saving for the whole positive-density residual was proved.**

The naive `p\!-​\Lambda` hope is refuted at shell level, but the task does yield a precise signed SW packet and a sharper statement of the missing theorem.

---

## 12. Primary-source provenance

Primary files checked independently:

- James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, local `outputs/G127/sources/maynard_III/Uniform.tex`, SHA-256 `E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`.
- Étienne Fouvry and Maksym Radziwiłł, local `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`, SHA-256 `6206814742ED079D75742556D0A214F3E8DB97419AA813D4C0CB4E6ACB052CB7`.
- Zhiyuan Yang, *Convolution-type Bombieri-Vinogradov theorem with well-factorable Weights, and its applications*, local `outputs/G191/sources/recent2.tex`, SHA-256 `9BB792063F09F3537455C657E1D8BBDF909D3B1DAC479ECD71BE6ACD09B5C86A`.
- Wright 2026 fixed-factor Bettin–Chandee / unbalanced-convolution source, local `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, SHA-256 `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`.
- Jing-Jing Huang and Huixi Li, *On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture*, local `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`, SHA-256 `9B9A204484EA053EAC27ECA53FF515075FB6C48BF29F7550711CFB2983F8EE4F`.
- Edgar Assing, Valentin Blomer, and Xiaoqing Li, local `literature/assing_blomer_li_2005.13915.tex`, SHA-256 `5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`.

Project route/result provenance and the full research trace, including finite identity audits, are preserved in `outputs/G214/TRACE.md`.
