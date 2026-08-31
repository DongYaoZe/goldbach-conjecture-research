# G523 RESULT — primary-source hostile audit of G503 sparse fixed-cofactor Irving extension

Date: 2026-08-31
Durable child: `goldbach-g523-260831`
Logical session: `s_ed47640c20abf466ef3c00ee`

## Verdict

**TARGET PASS / GENERALITY REPAIR.**

The source-level candidate promoted by G503 survives the hostile audit. For the exact Route205/213 giant-prime/tiny-residual packet, Irving's printed Lemmas 2.1, 3.2, 3.4 and the proof of Theorem 1.3 do permit the fixed residual cofactor `r` to remain inside the reciprocal phase without the dense-support losses paid in G486.

The strongest strict fixed-power region supplied by this exact source architecture is therefore

\[
\boxed{
\frac9{16}<\beta<\frac47,
\qquad
0\le \rho<\frac{4-7\beta}{2}.
}
\tag{523.1}
\]

At the lower wall the residual ceiling tends to

\[
\boxed{\rho<1/32.}
\]

No hidden fixed positive power of `r` reappears from coefficient norms, completion length, gcd sums, Vaughan Type I, prime-power removal, or residual-family restoration. The genuine Type-II cofactor loss is exactly `r^{1/4}` in the final bilinear estimate, coming from the square-root term in Irving Lemma 2.1 after the completion modulus becomes `r l m_1m_2`.

Two wording repairs are required before parent promotion:

1. this is **not** a general theorem saying that Irving's printed dense interval lengths may be replaced by arbitrary sparse-support cardinalities;
2. the cutoff statement `U=Q^{-1/3}X^{2/3} <= X^{1/3}` uses the target fact `X<=Q` in addition to the lower source range `X>=Q^{1/2}`. Route213 has `X<Q` automatically, so the target polygon is unaffected.

Thus the G503 **polygon is source-legal**, while its reusable wording should be narrowed to the special fixed multiplicative-cofactor reciprocal phase treated below.

## Process caveat

The G523 packet asked that G503 be audited only after independently reading Irving. During tool orchestration this run opened G503 before the Irving source. I therefore do **not** claim a blind/source-first duplicate pedigree for this run. To prevent that ordering error from becoming a mathematical shortcut, every decisive bound below was then rederived line-by-line from Irving's author TeX, with exact source locations and a separate exact-rational checker. The mathematical verdict is source-derived, but the parent should not cite G523 as a temporally blind duplicate.

## Primary source and exact source locations

Primary source inspected:

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2 (2013), author TeX

`outputs/G483/sources/irving-src/kloost_paper2.tex`

SHA-256:

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Relevant source locations in that TeX:

- lines 121--129: Lemma 2.1 (`weil`), the short incomplete Kloosterman bound with the literal dense interval length `Z-Y`;
- lines 210--282: Lemma 3.2 (`typeiinomax`) and its complete Cauchy / additive-reciprocity / Lemma-2.1 / gcd proof;
- lines 287--305: the Type-I one-line proof and Lemma 3.4 (`typei`);
- lines 310--329: Vaughan decomposition and the exact Type-I/II ranges;
- lines 377--393: proof of Theorem 1.3 (`thm2`) and the source cutoff.

## 1. What Lemma 2.1 actually says

Irving Lemma 2.1 is

\[
\sum_{Y<n\le Z\atop(n,q)=1} e(a\bar n/q)
\ll_\epsilon
\left((a,q)\left(\frac{Z-Y}{q}+1\right)+q^{1/2}\right)q^\epsilon.
\tag{523.2}
\]

The quantity `Z-Y` is the length of a **contiguous interval**. Nothing in the printed statement authorizes replacing it by the cardinality of an arbitrary sparse arithmetic progression.

Therefore a black-box rule

> sparse support of size `M` inside an interval of length `rM` behaves as interval length `M`

is **not source-legal**.

The G503 improvement survives for a different reason: one does not need such a rule. One keeps the original Vaughan variables dense and reruns Irving's proofs with the fixed cofactor `r` kept explicitly in the inverse.

## 2. Exact fixed-cofactor Type II derivation

Fix one residual `r>=1`, one positive numerator `A`, and write `LM\asymp X`. Consider

\[
W_{r,A,q}
=
\sum_{l\sim L,m\sim M\atop(rlm,q)=1}
\alpha_l\beta_m
 e_q(A\overline{rlm}),
\qquad |α_l|,|β_m|\le1.
\tag{523.3}
\]

First suppose the relevant coefficient support is coprime to the reduced numerator; the non-coprime case is handled in Section 4.

Fix `l`, apply Cauchy exactly as Irving does, and expand in `m_1,m_2`. The reciprocal difference is

\[
\overline{rlm_1}-\overline{rlm_2}
\equiv
(m_2-m_1)\overline{r l m_1m_2}\pmod q.
\tag{523.4}
\]

This identity is the decisive arithmetic point. The completion modulus after additive reciprocity is

\[
\boxed{c=r l m_1m_2,}
\tag{523.5}
\]

not `r^2 l m_1m_2`.

If one first writes `m_i'=r m_i`, then both the numerator difference and the denominator acquire powers of `r`; one factor cancels exactly before reciprocity. Failing to make that cancellation reproduces an artificial dense-support loss.

The Archimedean factor differentiated in Irving's line-228--233 step is now

\[
f(t)=e\left(\frac{A(m_1-m_2)}{r l m_1m_2 t}\right),
\]

hence

\[
|f'(t)|\ll \frac{A}{rLMQ^2},
\]

and summation by parts costs

\[
1+\frac{A}{rLMQ}.
\tag{523.6}
\]

For `m_1\ne m_2`, Lemma 2.1 is applied to the **dense q interval** with

\[
b=A(m_1-m_2),\qquad c=r l m_1m_2.
\]

Its three contributions behave as follows.

### Diagonal

The diagonal `m_1=m_2` is unchanged and contributes

\[
\ll Q^2M
\]

inside the fixed-`l` Cauchy square, apart from (523.6) and subpower factors.

### Square-root completion branch

The `c^{1/2}` term is

\[
(rLM^2)^{1/2}=r^{1/2}L^{1/2}M.
\]

After summing the `M^2` pairs, multiplying by the outer Cauchy `Q`, taking the square root, and restoring the outer `L`-sum, this becomes

\[
\boxed{
Q^{1/2}r^{1/4}L^{5/4}M^{3/2}.
}
\tag{523.7}
\]

This `r^{1/4}` is a real source-level loss and cannot be discarded by support-count rhetoric.

### Gcd branch

After reducing the numerator-coprimality issue, Irving's gcd is

\[
(m_1-m_2,r l m_1m_2).
\]

Writing `h=m_1-m_2` and `m_2=m_1+h`,

\[
(h,r l m_1m_2)=(h,r l m_1^2).
\]

Irving's own line-259--260 estimate gives

\[
\sum_{0<h\ll M}(h,n)
\ll M\tau(n)
\ll M n^\epsilon.
\]

Therefore

\[
\sum_{m_1\sim M}\sum_{0<h\ll M}(h,r l m_1^2)
\ll M^2(rLM^2)^\epsilon.
\tag{523.8}
\]

There is no fixed positive power of `r` here.

When `rLM^2\le Q^2`, the epsilon factor is `Q^{O(\epsilon)}` and the remaining gcd terms are bounded by

\[
\frac{Q^2}{rL}+QM^2,
\]

which are absorbed by the diagonal/square-root terms exactly as in Irving.

When `rLM^2\ge Q^2`, the trivial bilinear estimate is already dominated by (523.7), because

\[
\frac{Q^{1/2}r^{1/4}L^{5/4}M^{3/2}}{QLM}
=
\left(\frac{rLM^2}{Q^2}\right)^{1/4}
\ge1.
\tag{523.9}
\]

Thus the source proof yields

\[
\boxed{
\sum_{q\sim Q}|W_{r,A,q}|
\ll_ε
\left(1+\frac{A}{rXQ}\right)^{1/2}
\left(
QLM^{1/2}
+Q^{1/2}r^{1/4}L^{5/4}M^{3/2}
\right)(ArQ)^ε.
}
\tag{523.10}
\]

This confirms G503's central Type-II claim.

## 3. Where the dense lengths really enter

The source proof distinguishes three notions that must not be conflated.

1. **Support count.** Irving line 216 sums the actual outer `l` values, and lines 220--222 expand the actual `m_1,m_2` support. A sparse coefficient can reduce these combinatorial counts if the proof is rerun.
2. **Arithmetic magnitude.** The completion modulus in lines 239--243 depends on the numerical sizes of the multiplicative variables, not merely the number of nonzero coefficients. The cofactor therefore genuinely enlarges `c` and creates (523.7).
3. **Dense completion length.** Lemma 2.1 still sums `q` over a contiguous interval of length `Q`. No sparse-support replacement is used there.

Accordingly, the correct reusable statement is not a generic sparse-support theorem. It is a special fixed-cofactor rerun in which the exact reciprocal difference (523.4) is used before completion.

## 4. Non-coprime numerator and cofactor

Let `g=(A,r)` and write

\[
A=gA_0,\qquad r=gr_0.
\]

For every theorem modulus with `(r,q)=1`,

\[
A\overline{rlm}
\equiv
A_0\overline{r_0lm}\pmod q.
\tag{523.11}
\]

Thus the common gcd cancels exactly.

Now apply Irving's lines 270--282 decomposition to `A_0`: write

\[
A_0=uvc,\qquad l=uk,\qquad m=vj.
\]

The phase becomes

\[
c\overline{r_0kj},
\]

and the reduced lengths are `L/u`, `M/v`. Crucially the conductor ratio is invariant:

\[
\frac{c}{r_0(L/u)(M/v)Q}
=
\frac{A_0}{r_0LMQ}.
\tag{523.12}
\]

The Type-II terms only decrease when `L,M` are shortened, while the number of factorizations is divisor-bounded. Hence the non-coprime stage costs only `(ArQ)^\epsilon`-type factors and no fixed power of `r`.

## 5. Type I: why there is no hidden `r`

Irving Lemma 3.4 requires the long-variable coefficient to be literally `1`. A black-box application to the sparse long variable `m'=rm` would therefore be illegal.

Instead keep the original prime factorization variable `m` dense. For fixed `q` with `(r,q)=1` and fixed `l` with `(l,q)=1`, define the residue

\[
a_{q,l}\equiv A\overline{rl}\pmod q.
\]

Then

\[
(a_{q,l},q)=(A,q),
\]

and the inner sum is exactly the dense interval sum

\[
\sum_{m\sim M\atop(m,q)=1}e_q(a_{q,l}\bar m).
\]

Lemma 2.1 therefore gives, separately for each `q,l`,

\[
\ll_ε
\left((A,q)\left(\frac{M}{q}+1\right)+q^{1/2}\right)q^ε.
\tag{523.13}
\]

The residue `a_{q,l}` depends on `q`; this means one should cite the **proof** of Lemma 3.4, not its printed fixed-`a` statement as a black box. But (523.13) is enough because only `(a_{q,l},q)` appears.

Using

\[
\sum_{q\sim Q}(A,q)\ll Q A^ε
\]

and summing the `L` outer values gives

\[
\boxed{
\sum_{q\sim Q}|W^I_{r,A,q}|
\ll_ε
(LM+Q^{3/2}L)(ArQ)^ε.
}
\tag{523.14}
\]

There is no fixed-power `r` loss.

Equivalently, one may formally set `l'=rl`; the outer coefficient is then supported only on multiples of `r`. Since Lemma 2.1 is applied to the inner dense `m` variable, the proof sums only the actual `~L` outer support values. What is *not* legal is replacing an inner dense-completion length by sparse support cardinality.

## 6. Vaughan recombination and optimal cutoff

Irving lines 312--329 decompose `Lambda` into Type I/II blocks with `LM\asymp X`; divisor-function coefficients are absorbed into epsilon losses. The fixed cofactor `r` is external to the prime variable and does not change `LM\asymp X` or the Vaughan coefficient norms.

Orient Type II with

\[
L\ge X^{1/2},\qquad M=X/L.
\]

From (523.10), uniformly for `L\le X/U`,

\[
T_{II}
\ll N^{o(1)}
\left(
QXU^{-1/2}
+Q^{1/2}r^{1/4}X^{11/8}
\right).
\tag{523.15}
\]

From (523.14), Type I with `L\le U` gives

\[
T_I\ll N^{o(1)}(X+Q^{3/2}U).
\tag{523.16}
\]

The minimax balance between the `U`-dependent terms is

\[
\boxed{U=Q^{-1/3}X^{2/3}.}
\tag{523.17}
\]

A small correction to G503's wording is needed here: `X\ge Q^{1/2}` proves `U\ge1`, but `U\le X^{1/3}` is equivalent to `X\le Q`. In Route213,

\[
X=N^{1/2-ρ},\qquad Q=N^β,\qquad β>9/16>1/2,
\]

so `X<Q` is automatic. Thus the target use of (523.17) is fully admissible.

The fixed-`r` prime bound is

\[
\boxed{
\sum_{q\sim Q}|S_{q,r}(A;X)|
\ll
\left(1+\frac{|A|}{rXQ}\right)^{1/2}
\left(
Q^{7/6}X^{2/3}
+Q^{1/2}r^{1/4}X^{11/8}
+X
\right)N^{o(1)}.
}
\tag{523.18}
\]

Within the Route213 target `X<Q`, the balance (523.17) minimizes the maximum of `QXU^{-1/2}` and `Q^{3/2}U`. Hence the first branch in (523.18) is the best available from this exact Vaughan/Irving 3.2/3.4 architecture; moving `U` cannot enlarge the final polygon.

## 7. Source ranges

Irving Theorem 1.3 requires

\[
Q^{1/2}\le X\le Q^{4/3}.
\]

The upper inequality is automatic here because `X\le N^{1/2}` and `β>9/16`.

The lower inequality is

\[
ρ\le\frac{1-β}{2}.
\]

On the candidate boundary

\[
\frac{1-β}{2}-\frac{4-7β}{2}
=3β-rac32>0
\]

throughout `β>9/16`, so (523.1) lies strictly inside the Irving lower source range.

The Route213 ambient residual ceiling

\[
ρ\le2β-1
\]

is also weaker than (523.1) throughout this beta strip.

## 8. Residual restoration and strongest source-legal polygon

Insert

\[
Q=N^β,\qquad r\asymp R=N^ρ,\qquad X=N^{1/2-ρ}.
\]

The giant-prime factorization is unique. G503 uses no cancellation in `μ(r)`, so restoring the residual family costs exactly `R=N^{ρ+o(1)}`.

The three restored exponents from (523.18) are

\[
\boxed{F_1=\frac76β+\frac13+\frac{ρ}{3},}
\tag{523.19}
\]

\[
\boxed{F_2=\frac12β+\frac{11}{16}-\frac{ρ}{8},}
\tag{523.20}
\]

\[
\boxed{F_3=\frac12.}
\tag{523.21}
\]

`F_2` is worst at `ρ=0`, `β\uparrow4/7`, where

\[
F_2=109/112<1.
\]

`F_3` is harmless. The first branch is binding:

\[
F_1<1
\iff
7β+2ρ<4.
\]

Therefore the strongest strict fixed-power polygon from this exact source proof is precisely (523.1).

At the lower corner

\[
F_1(9/16,0)=95/96,
\qquad
F_2(9/16,0)=31/32,
\]

and the limiting residual ceiling is `1/32`.

At `(β,ρ)=(4/7,0)`, `F_1=1`, so the right wall is genuinely strict.

The separating G503 cell

\[
(β,ρ)=(113/200,1/100)
\]

gives

\[
F_1=239/240<1,
\]

whereas G486's dense-support first exponent is

\[
J_1=401/400>1.
\]

## 9. Prime powers, weights, signs, family counts, zero/principal pieces

**Prime powers.** For fixed `r`, replacing the prime indicator by `Lambda` produces at most `QX^{1/2}N^{o(1)}`. After restoring `R`, the exponent is

\[
β+\frac14+\frac{ρ}{2}.
\]

On the candidate boundary its worst lower-wall value is `53/64<1`, so prime powers are uniformly power-small.

**Weights and physical interval.** For fixed `r`, the condition `pr\asymp N^{1/2}` gives a dense prime interval of scale `X_r\asymp N^{1/2}/r`. Partial summation/dyadic localization costs only subpower factors.

**Reciprocity smooth factor.** The inherited Route205 factor `e(A/(rpn))` must be separated before Irving is applied. On the material-frequency range `|A|\ll rXQ(\log N)^C`, its scaled derivatives are polylogarithmic. G523 does not reopen the already certified Route205 two-variable separation; no additional polynomial `r` loss is created by the Irving source step.

**Sign.** On the squarefree complement `μ(pr)=-μ(r)`. G503 preserves this sign until the final absolute residual restoration and claims no Möbius cancellation.

**Family count.** The giant prime is unique, so each physical modulus has one `p r` representation in this component. The residual shell costs `R^{1+o(1)}` and nothing larger.

**Zero/principal components.** The Irving attachment is an off-zero positive-numerator estimate. It does not consume or discard the inherited Route125/135 zero/principal bookkeeping.

## 10. Exact-rational reproducibility

`outputs/G523/audit_check.py` verifies with Python `Fraction` arithmetic:

- lower-corner exponents `95/96`, `31/32`;
- lower-wall residual ceiling `1/32`;
- right-wall equality `F_1(4/7,0)=1`;
- worst `F_2=109/112`;
- prime-power boundary value `53/64`;
- Route213 ambient/source-range margins;
- separating cell `239/240` versus G486 `401/400`.

Final run output is preserved in `outputs/G523/audit_check.txt` and reports `G523 exact checks: PASS`.

## Classification

- G503 target region (523.1): **PASS / source-legal proved component**.
- Claim that Irving Lemma 2.1 itself admits arbitrary sparse-support length substitution: **REJECTED**; not needed.
- Special fixed-cofactor rerun of Lemma 3.2 yielding `r^{1/4}` only: **PASS**.
- Type-I no-`r` bound: **PASS**, but cite the Lemma-3.4 proof / Lemma 2.1 directly rather than a black-box sparse Type-I theorem.
- G503 cutoff sentence based only on `X>=Q^{1/2}`: **minor wording repair**; target also has `X<Q`, so no polygon change.
- Equality lines / shrinking collars: **OPEN**.
- Larger Route213 residual complement: **OPEN**.
- Whole U1 / Goldbach: **OPEN**.

## Goldbach

This is a source gate for one tagged analytic component only.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
