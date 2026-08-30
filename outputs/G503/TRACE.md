# G503 TRACE — hostile primary-source audit of G486 positive-cofactor Irving proof

Date: 2026-08-31 local (+08:00)
Durable child: `goldbach-g503-260830`
Logical session: `s_db6b587dc351d4184e559ebc`

## 0. Scope and independence fence

Task: independently reread Irving Theorem 1.3 proof and Lemmas 3.2/3.4 before relying on G486, then audit the fixed positive residual cofactor insertion in the Route205/213 giant-prime/tiny-residual packet. Required classification: PASS/REPAIR/FAIL plus the maximal source-legal explicit `(beta,rho)` region.

I obeyed the source-first fence. Before reading `outputs/G486/RESULT.md` or `TRACE.md`, I read the Irving primary source and derived the fixed-cofactor extension directly. That pre-G486 derivation was frozen read-only as

`outputs/G503/PROVISIONAL.md`

with SHA-256

`4b4d1d2cbac39214b077b378ca76b179bce638d397b59c8f9a09be6133c104bb`.

Only after this freeze were G486 RESULT/TRACE opened.

Project writes are confined to `outputs/G503`. No Lean/lake and no push.

## 1. Primary source ledger

Primary source independently inspected:

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2 (2013).

Local primary copies:

- PDF `outputs/G483/sources/irving1301.6372.pdf`, SHA-256 `e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`;
- author TeX `outputs/G483/sources/irving-src/kloost_paper2.tex`, SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

The exact source pieces read were:

1. Theorem 1.3, labelled `thm2` in the author TeX: for fixed integer `a>0`,
   \[
   \sum_{q\sim Q}|S_q(a;x)|
   \ll_\epsilon
   \left(1+\frac{a}{xQ}\right)^{1/2}
   \left(Q^{1/2}x^{11/8}+Q^{7/6}x^{2/3}\right)(aQ)^\epsilon,
   \]
   valid for `Q^(1/2) <= x <= Q^(4/3)`.
2. Lemma 3.2 (`typeiinomax`): fixed numerator, bilinear reciprocal sum, arbitrary bounded separated coefficients, no numerator-primitivity hypothesis.
3. Lemma 3.4 (`typei`): Type I requires literal `beta_m=1` on the long variable.
4. The proof of Theorem 1.3: Vaughan with `U=V<=x^(1/3)`, Type I for `L<=U`, Type II for `U<=L<=x/U`; after interchanging Type-II variables it is enough to take `sqrt(x)<=L<=x/U`.
5. The prime-power subtraction and partial-summation passage before the theorem proofs.

The source facts above, not G486, drive the audit below.

## 2. Route205/213 theorem-facing packet

The hostile-certified Route205 reciprocal orientation is

\[
e_{pr}(K\bar n)
=e_n(-K\overline{pr})e(K/(prn)),
\]

where the grouped Type-III product is the Irving averaged modulus

\[
n\asymp P=N^\beta,
\]

and the structural complement is

\[
q_{phys}=pr\asymp N^{1/2},
\qquad p\text{ prime},
\qquad r\asymp R=N^\rho,
\]

with

\[
9/16<\beta<7/12,
\qquad 0\le\rho\le\lambda:=2\beta-1,
\qquad p\asymp X=N^{1/2-\rho}.
\]

Fix one residual `r` and one nonzero material frequency `h`; put `A=|Nh|`. The theorem-facing prime sum has phase

\[
e_n(A\overline{rp}).
\]

At Route125 material frequencies,

\[
|A|\ll rXP(\log N)^C,
\]

so every conductor factor below is `N^{o(1)}`. The `H` material frequencies cancel the inherited `H^{-1}` Poisson factor exactly as in Route205. Zero frequency remains separate.

## 3. Independent proof-level fixed-cofactor Lemma 3.2

For a Vaughan Type-II block `LM~X`, define

\[
W_{r,A,q}
=\sum_{l\sim L,m\sim M\atop (rlm,q)=1}
\alpha_l\beta_m e_q(A\overline{rlm}),
\qquad |\alpha_l|,|\beta_m|\le1.
\]

Run Irving's Lemma 3.2 proof literally, but do **not** replace `rl` or `rm` by a dense variable.

Fix `l`, apply Cauchy, and expand in `m_1,m_2`. The reciprocal difference is

\[
\overline{rlm_1}-\overline{rlm_2}
\equiv (m_2-m_1)\overline{rlm_1m_2}\pmod q.
\]

After Irving's additive reciprocity the short Kloosterman modulus is

\[
c=rlm_1m_2.
\]

The smooth derivative factor is

\[
1+\frac{A}{rLMQ}=1+\frac{A}{rXQ}.
\]

In the coprime-to-numerator stage:

- the diagonal `m_1=m_2` contributes `QM` inside the post-Cauchy bracket, exactly as in Irving;
- the Weil square-root term contributes
  \[
  r^{1/2}L^{1/2}M^3;
  \]
- the gcd sum satisfies
  \[
  \sum_{m_1\sim M}\sum_{0<h\ll M}(h,rlm_1^2)
  \ll M^2(rlM)^\epsilon,
  \]
  so it costs no fixed power of `r`.

If `rLM^2>=Q^2`, the trivial bound already lies below the second term derived below because

\[
\frac{Q^{1/2}r^{1/4}L^{5/4}M^{3/2}}{QLM}
=\left(\frac{rLM^2}{Q^2}\right)^{1/4}\ge1.
\]

Thus the proof yields

\[
\boxed{
\sum_{q\sim Q}|W_{r,A,q}|
\ll_\epsilon
\left(1+\frac{A}{rXQ}\right)^{1/2}
\left(
QLM^{1/2}
+Q^{1/2}r^{1/4}L^{5/4}M^{3/2}
\right)(ArQ)^\epsilon.
}
\tag{503.1}
\]

The first Type-II branch has **no positive power of `r`**. The only fixed-power cofactor loss is `r^(1/4)` from the square-root Weil modulus.

### Non-coprime numerator

If `g=(A,r)`, then because every theorem modulus under consideration is coprime to `r`,

\[
A\overline{rlm}
\equiv
(A/g)\overline{(r/g)lm}\pmod q.
\]

Hence the common factor cancels exactly before the proof. Irving's own final decomposition then removes common factors of the reduced numerator with `l,m`, costing only a divisor factor `N^{o(1)}`. No fixed-power gcd penalty survives.

## 4. Independent proof-level Type I: the decisive sparse-support point

Irving Lemma 3.4 requires the long-variable coefficient to be literally `beta_m=1`. Therefore `r` must **not** be encoded as a sparse long-variable coefficient.

For a Type-I block simply keep the original short Vaughan variable `l` and phase

\[
e_q(A\overline{rlm}).
\]

For fixed `l`, the inner `m`-sum is Irving's same short Kloosterman sum with numerator `A\overline{rl}`. Since `(rl,q)=1`,

\[
(A\overline{rl},q)=(A,q).
\]

The proof of Lemma 3.4 therefore gives

\[
\boxed{
\sum_{q\sim Q}|W^I_{r,A,q}|
\ll_\epsilon
(LM+Q^{3/2}L)(ArQ)^\epsilon.
}
\tag{503.2}
\]

There is no fixed-power `r` loss.

Equivalent viewpoint: formally set `l'=rl`. The coefficient on `l'` is supported only on multiples of `r`. Irving's proof sums over nonzero coefficient support, so there are `~L` such values, not `~rL`. Replacing the sparse support by the whole interval `l'~rL` is legal but unnecessarily lossy.

This is the main point missed by G486's displayed Type-I bound.

## 5. Vaughan cutoff and fixed-r theorem

Orient Type II with `L>=sqrt(X)` and `M=X/L`. From (503.1), uniformly for `sqrt(X)<=L<=X/U`,

\[
T_{II}
\ll N^{o(1)}
\left(
QXU^{-1/2}
+Q^{1/2}r^{1/4}X^{11/8}
\right).
\]

From (503.2), Type I with `L<=U` is

\[
T_I\ll N^{o(1)}(X+Q^{3/2}U).
\]

In the Route213 geometry `X<Q`, the same source-optimal balance as Irving gives

\[
\boxed{U=Q^{-1/3}X^{2/3}.}
\tag{503.3}
\]

This satisfies `1<=U<=X^(1/3)` whenever `X>=Q^(1/2)`. Hence the fixed-r prime theorem is

\[
\boxed{
\sum_{q\sim Q}|S_{q,r}(A;X)|
\ll_\epsilon
\left(1+\frac{A}{rXQ}\right)^{1/2}
\left(
Q^{7/6}X^{2/3}
+Q^{1/2}r^{1/4}X^{11/8}
+X
\right)N^{o(1)}.
}
\tag{503.4}
\]

The source range `X>=Q^(1/2)` is automatic on the Route213 ambient strip because

\[
\rho\le2\beta-1<(1-\beta)/2
\]

for `beta<3/5`, and here `beta<7/12`.

## 6. Full residual-family restoration and maximal explicit polygon

Restore the unique residual family absolutely. There are `R=N^{rho+o(1)}` residuals in a dyadic shell; no Mobius cancellation is used.

With

\[
Q=N^\beta,
\qquad X=N^{1/2-\rho},
\qquad r\asymp N^\rho,
\]

the three fully restored exponents from (503.4) are

\[
\boxed{F_1=\frac76\beta+\frac13+\frac\rho3,}
\tag{503.5}
\]

\[
\boxed{F_2=\frac12\beta+\frac{11}{16}-\frac\rho8,}
\tag{503.6}
\]

and

\[
\boxed{F_3=\frac12.}
\tag{503.7}
\]

Throughout `beta<7/12`, `rho>=0`, the second and third branches are already fixed-power small. The first branch binds:

\[
F_1<1
\iff
7\beta+2\rho<4.
\]

Therefore the maximal strict fixed-power polygon supplied by this literal source proof is

\[
\boxed{
\frac9{16}<\beta<\frac47,
\qquad
0\le\rho<\frac{4-7\beta}{2}.
}
\tag{503.8}
\]

The ambient Route213 ceiling `rho<=2beta-1` is weaker throughout this beta interval. At the lower wall `beta=9/16`, the positive residual ceiling tends to

\[
\boxed{\rho<1/32,}
\]

three times the G486 ceiling `1/96`.

Exact-rational checks also show:

- at `(beta,rho)=(9/16,0)`, both G486 and (503.8) give the same corner exponents `95/96` and `31/32`;
- at `(beta,rho)=(113/200,1/100)`, G486's first exponent is `401/400>1`, while the sparse-support proof gives `239/240<1`;
- at `(beta,rho)=(4/7,0)`, the first exponent is exactly `1`, so the right boundary remains strict.

## 7. Prime powers, q/r weights, signs, and smooth factors

### Prime powers

Replacing the prime indicator by `Lambda` introduces prime powers. For fixed `r`, their modulus-averaged size is at most

\[
QX^{1/2}N^{o(1)}.
\]

After restoring `R`, the exponent is

\[
\beta+\frac14+\frac\rho2<1
\]

throughout (503.8), hence they are power-small.

### q/r dyadic localization

The physical condition `pr~N^(1/2)` means that, for each fixed `r`, the prime variable lies in a dyadic interval of scale `X_r~N^(1/2)/r`. The endpoint and smooth weights depend on `r`, but `r` is fixed during theorem use. Ordinary partial summation/dyadic subdivision gives only logarithmic/subpower cost.

### Reciprocity factor and coefficient independence

The factor

\[
e(A/(rpn))
\]

depends jointly on prime and theorem modulus. On the material-frequency range all scaled derivatives are `(log N)^O(1)` because `|A|/(rXP)=N^{o(1)}`. As in the already hostile-certified Route205 interface, two-variable Abel/Mellin separation removes this factor before theorem use at `N^{o(1)}` cost, so the Vaughan coefficient arrays remain independent of the theorem modulus `n`.

### Physical sign and family count

The squarefree complement has `mu(pr)=-mu(r)`, with unique giant prime `p`. The sign is preserved until the final absolute `r`-sum. No residual-sign cancellation is claimed. Unique `p*r` representation means no divisor-selector multiplicity.

### Principal and zero components

Irving's fixed-numerator proof permits nonprimitive numerator. If `n|A`, the number of such theorem moduli is divisor-bounded and can also be paid trivially. The local `h=0` frequency is outside this positive-numerator argument and remains in inherited Route125/135 zero/principal bookkeeping.

## 8. Hidden epsilon/divisor losses

Every source loss is of one of the following forms:

- `(AQ)^epsilon` in Irving;
- after fixed-cofactor insertion, harmless `(ArQ)^epsilon` / divisor-function factors;
- Vaughan divisor/log coefficients;
- gcd-factorization counts in Irving's non-coprime stage;
- smooth tensor/Abel separation;
- dyadic partitioning and prime-indicator partial summation.

All parameters are `N^O(1)`, so on every compact subcell of (503.8) these combine into `N^{C epsilon+o(1)}` and are absorbed by choosing epsilon smaller than the fixed exponent margin. No equality line, `1/log N` moving collar, or shrinking zero-margin neighborhood is certified.

## 9. Unblinding against G486

After freezing the independent provisional, G486 was read.

G486's positive theorem is **valid as stated**, but it uses two avoidable dense-support enlargements:

1. **Type II:** G486 sets `m'=rm` and applies printed Lemma 3.2 at dense length `rM`. Because the new coefficient is actually supported only on multiples of `r`, this pays the unnecessary factors
   \[
   r^{1/2},\qquad r^{3/2}
   \]
   in its two Type-II branches. The literal proof gives instead `1` and `r^(1/4)`.
2. **Type I:** G486 sets `l'=rl` and applies the printed Type-I statement at dense length `rL`, producing `rx+rQ^(3/2)U`. The proof itself sums only the sparse `r`-multiple support and gives `x+Q^(3/2)U`.

Consequently G486 chooses

\[
U=r^{-1/3}Q^{-1/3}X^{2/3}
\]

and obtains restored binding exponent

\[
J_1=\frac76\beta+\frac13+\rho,
\]

hence `rho<(4-7beta)/6`. That triangle is a genuine valid subset of (503.8), not a false theorem.

The source-maximal proof-level bound uses (503.3), gives (503.5), and enlarges the ceiling by a factor three at the lower wall.

## 10. Final audit classification

**REPAIR — correctness-preserving strengthening.**

- G486's positive cofactor mechanism: **PASS**.
- G486's displayed region `(4-7beta)/6`: **valid but non-maximal**.
- Required repair for parent promotion: retain the sparse `r`-multiple support inside Irving 3.2/3.4 instead of replacing it by a dense interval.
- Maximal source-legal explicit fixed-power region from this Irving/Vaughan proof:
  \[
  \boxed{9/16<\beta<4/7,\quad 0\le\rho<(4-7\beta)/2.}
  \]
- Equality/moving collars: **OPEN**.
- Remaining larger-residual Route213 complement and whole U1: **OPEN**.
- Goldbach: **OPEN**.
