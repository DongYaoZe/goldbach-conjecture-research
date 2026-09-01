# G804 RESULT — end-to-end hostile reproduction of the claimed `(1+1.768)` implication

Date: 2026-09-01  
Target: one adversarial sufficiently large fixed even integer `N` throughout.  
Requested exponent: `a=221/125=1.768`.  
Final verdict: **NOT PROMOTED / REPAIR GATE.**  
Goldbach status: **OPEN**.

## 1. Executive conclusion

G804 rebuilt the complete scalar implication that the Bado route is trying to prove,

\[
D_{1,2}(N)-B_a(N)>0,
\]

at

\[
a=\frac{221}{125},
\qquad \tau(a)=\frac{a-1}{a}=\frac{96}{221}.
\]

The endgame constants, normalization, fixed-target residue quantifiers, physical one-count architecture, and sign direction are mutually compatible. Conditional on a repaired source-legal proof of the bad-semiprime transfer, the coefficient gap is not marginal but explicitly positive:

\[
D_{1,2}(N)-B_a(N)
\ge
\left(\frac{1365209}{463633125}+o(1)\right)
C(N)\frac{N}{(\log N)^2}-O(1),
\tag{804.1}
\]

where

\[
\frac{1365209}{463633125}=0.00294458900019\ldots.
\]

Thus, **if** the repaired transfer theorem is established with the same main term and `o(C(N)N/log^2 N)` error, the claimed `(1+1.768)` conclusion follows for every sufficiently large fixed even `N`.

However G804 is explicitly forbidden to promote the claim unless every dependency passes. That gate is not met. The current dependency ledger contains multiple frozen **REPAIR / blocking-as-written** results (G799–G802) and, at the time of this final audit, G798 is itself **REPAIR** and is not yet frozen/hash-complete. In particular the double Heath–Brown transfer still needs a fully written and independently re-audited repair for its lower Type-II endpoint and two-log interface. Therefore the claimed `(1+1.768)` theorem is **not verified by this project**.

The correct project conclusion is:

> The Bado architecture survives hostile end-to-end reconstruction at the level of constants, signs, supports, and principal exponent geometry, and the known defects look locally repairable without consuming the coefficient gap. But the repaired analytic proof has not itself passed the required independent hostile audit, so `(1+1.768)` remains a candidate breakthrough, not a certified theorem.

**Goldbach remains OPEN.**

---

## 2. Dependency gate

G804 may read G796–G803 as frozen/provisional evidence but may promote only if every dependency passes. The final on-disk ledger inspected by G804 was:

| Child | On-disk state at G804 close | Mathematical verdict relevant to promotion |
|---|---|---|
| G796 | frozen, SHA-256 valid | baseline coefficient reconstructed; PASS for its scoped baseline |
| G797 | frozen, SHA-256 valid | provenance/status only; Bado remains an unpublished candidate source |
| G798 | RESULT present, not yet TRACE/hash-frozen | **REPAIR** for transfer as written; gives explicit local repairs |
| G799 | frozen, SHA-256 valid | interface audit: fixed residue PASS, but Proposition 4.5 not literally closed |
| G800 | frozen, SHA-256 valid | **NOT CERTIFIED AS WRITTEN**; three concrete HB/source-interface gaps |
| G801 | frozen, SHA-256 valid | **REPAIR / BLOCKING AS WRITTEN** for count/sign bookkeeping |
| G802 | frozen, SHA-256 valid | **REPAIR**; normalization passes, prime-power removal needs repair |
| G803 | frozen, SHA-256 valid | numerical inequality PASS; one measure-zero endpoint notation repair |

Because the promotion rule is conjunctive, this ledger alone forces

\[
\boxed{\text{G804 cannot certify the claimed theorem.}}
\]

This is a dependency-gate failure, not a numerical failure.

---

## 3. Physical count and the elementary implication

Use the repaired Chen count

\[
D^*_{1,2}(N)
=
\#\{p\in\mathbb P:p<N,\ 2\le N-p,\ \Omega(N-p)\le2\}.
\]

It differs from the literal `Omega(N-p)<=2` rewrite by at most the isolated value `N-p=1`, so

\[
D^*_{1,2}(N)\ge D_{1,2}(N)-1.
\tag{804.2}
\]

For `1<a<2`, define the physical bad semiprime count

\[
B_a(N)
=
\#\{N=p+rq:
 p,r,q\in\mathbb P,\ r\le q,\ r>q^{a-1}\}.
\tag{804.3}
\]

The order `r<=q` gives one physical representation for every semiprime complement, including `r=q`; there is no factor two. Prime complements in `D^*_{1,2}` are outside `B_a` and are automatically good by taking the auxiliary factor `r=1` in Proposition `(1+a)`.

Hence

\[
B_a(N)<D^*_{1,2}(N)
\quad\Longrightarrow\quad
\text{there is a good `(1+a)` representation.}
\tag{804.4}
\]

Since the difference between `D^*_{1,2}` and Li's count is `O(1)`, a fixed positive coefficient gap on the scale `C(N)N/log^2 N` dominates that endpoint correction for sufficiently large `N`.

G801 additionally found that the terminal Goldbach sieve must excise false composite survivors with `r|N` or `q|N`; their total is `o(N/log^2 N)`. After this excision the physical terminal sieve really represents the intended prime-complement count, up to the already isolated `N-rq=1` endpoint.

---

## 4. Lower bound side: Runbo Li

The published input is Runbo Li,
*On Chen's theorem, Goldbach's conjecture and almost prime twins II*,
*Mathematical Reports* 28(78) (2026), 39–61.

For every sufficiently large even `N`,

\[
D_{1,2}(N)
\ge
\frac{1233}{625}
C(N)\frac{N}{(\log N)^2},
\qquad
\frac{1233}{625}=1.9728.
\tag{804.5}
\]

G802 independently checked that Li and Bado use the same

\[
C(N)=
\prod_{\substack{\ell\mid N\\\ell>2}}
\frac{\ell-1}{\ell-2}
\prod_{\ell>2}
\left(1-\frac1{(\ell-1)^2}\right)
\tag{804.6}
\]

normalization. The ordinary Hardy–Littlewood Goldbach singular series is often written `2C(N)`, but that convention does not create a factor-two mismatch here: both scalar inequalities being compared are written in the units `C(N)N/log^2 N`.

---

## 5. Upper bound side: exact coefficient reconstruction

### 5.1 Baseline

With the canonical smaller semiprime factor exponent `rho`, the badness condition puts the retained main range at

\[
\rho\ge\tau(a)-o(1),
\qquad
\tau(a)=\frac{a-1}{a}.
\]

The ordinary switched/well-factorable local upper coefficient is

\[
\frac{4}{1-\rho},
\]

against prime-pair mass

\[
\frac{N}{\log N}\frac{d\rho}{\rho(1-\rho)}.
\]

Therefore

\[
K_0(a)
=4\int_{\tau(a)}^{1/2}
\frac{d\rho}{\rho(1-\rho)^2}
=4\bigl(2-a-\log(a-1)\bigr).
\tag{804.7}
\]

G796 reconstructed this formula strictly blind, and G802 independently obtained the same formula from Bado's normalization. Thus the baseline coefficient is not dependent on trusting the candidate manuscript.

At `a=221/125`, the baseline alone is slightly too large; the Buchstab/anatomy correction is genuinely needed.

### 5.2 Anatomy correction and exact rational envelope

G803 independently audited the paper's two hand-checkable correction rectangles. Their rigorous contributions are

\[
E_1>\frac4{615},
\qquad
E_2>\frac{1152}{150775}.
\tag{804.8}
\]

Also

\[
\log\frac{125}{96}<\frac{33}{125},
\]

so

\[
4\left(2-a-\log(a-1)\right)
<\frac{248}{125}.
\tag{804.9}
\]

Consequently, conditional on the analytic formula for the correction,

\[
K\left(\frac{221}{125}\right)
<
\frac{248}{125}
-rac4{615}
-rac{1152}{150775}
=
\frac{182658044}{92726625}
=:U.
\tag{804.10}
\]

The exact coefficient gap is

\[
\frac{1233}{625}-U
=
\boxed{\frac{1365209}{463633125}}>0.
\tag{804.11}
\]

No floating-point quadrature is load-bearing. G803's only numerical-source repair is that the displayed closed rectangles touch the excluded line `L=1/2`; replacing them by half-open rectangles or taking an epsilon limit leaves the integral unchanged.

---

## 6. Distribution transfer and fixed-target audit

The principal theorem-facing analytic geometry survives hostile checking.

Let the exposed Buchstab prime have exponent `s`. The level function is

\[
\vartheta(s)=
\min\left\{
\frac{1+s}{2},
\frac{32-34s}{39},
\frac{57}{64}-\frac{3s}{2}
\right\}.
\tag{804.12}
\]

G798–G800 independently re-derived these three facets from Lichtman's Proposition 5.2 with Kim–Sarnak `theta=7/32`.

The two fixed-target residue interfaces needed by the proof are compatible with an adversarial growing Goldbach target:

- Lichtman Proposition 5.2 takes a supremum over `0<|a|<x^(1+epsilon)`;
- Lichtman Proposition 3.2 takes a supremum over all nonzero residues.

Since the local product scale satisfies

\[
x\ge N/(\log N)^K,
\]
we have `N<x^(1+epsilon)` for every fixed theorem epsilon when `N` is sufficiently large. No averaging over Goldbach targets is used.

In the no-medium-factor fallback, the two-large-variable modulus ceiling has fixed exponent room

\[
\frac23-\frac{153}{256}
=
\frac{53}{768}>0.
\tag{804.13}
\]

For the advertised rational exponent,

\[
\tau(221/125)-\frac{21}{50}
=
\frac{159}{11050}>0,
\tag{804.14}
\]

so the bad interval begins a fixed distance inside Bado's stated enhanced-transfer range.

Thus G804 finds **no fixed-target quantifier failure and no principal exponent-polytope failure** at `a=221/125`.

---

## 7. Sign chronology

The physical sign architecture is also compatible after the explicit G801 repairs.

For each prime-pair block the one-step Buchstab identity has the form

\[
S_{\rm terminal}=S_{\rm initial}-\sum_\ell S_\ell.
\tag{804.15}
\]

The initial term is upper-sieved. Each positive Buchstab layer is lower-sieved before being subtracted. Thus

\[
S_{\rm initial}\le UB,
\qquad
S_\ell\ge LB_\ell
\quad\Longrightarrow\quad
S_{\rm terminal}\le UB-\sum_\ell LB_\ell.
\tag{804.16}
\]

The improved anatomy-dependent distribution level enlarges `LB_ell`, so it subtracts a positive amount from the bad-count upper coefficient. This is the correct sign for the correction `-Delta(L)`.

The moving-cutoff identity must be written with its actual sign. For `Y<ell`,

\[
S(A_\ell,Y)-S(A_\ell,\ell)=E_{\ell,Y}\ge0,
\]

hence

\[
-S(A_\ell,\ell)
=-S(A_\ell,Y)+E_{\ell,Y}.
\tag{804.17}
\]

The repaired proof must retain the positive freezing error and bound it by `o(main)`; it may not silently drop it.

Heath–Brown/Mobius signs are allowed to disappear only when an error discrepancy is put inside an absolute-value norm. G801 found no later use that resurrects those destroyed signs to create the main-term saving. There is no independent Bado switching sign; Runbo Li's switching remains internal to the imported lower-bound theorem.

---

## 8. Repairs still blocking promotion

The following are the material reasons G804 stops at `NOT PROMOTED`.

### R1. Lower Type-II endpoint

Bado allows a medium factor exponent

\[
\epsilon\le\nu\le\frac13-\epsilon
\]

but sets

\[
D_1=x^{\nu-2\epsilon}.
\]

For `epsilon<=nu<2epsilon`, this gives `D1<1`, so the displayed factorization is not a literal application of Lichtman Proposition 5.2. A separate hierarchy such as `eta_HB>=4 epsilon_L`, or an explicit small-`nu` case split, appears to repair the geometry. G800 checked that the complementary branch still has exponent room under such a hierarchy, but the repaired proof has not been written and independently hostilely re-audited as one theorem.

### R2. Two Heath–Brown logarithms

Applying the `k=3` Heath–Brown identity separately to both `Lambda(r)` and `Lambda(q)` generically produces **two** logarithmic factors. Bado's text says there is at most one, while Lichtman Proposition 3.2 explicitly states only a one-log extension and Proposition 5.2 is stated for 1-bounded coefficients.

A two-log partial-summation/normalization lemma is very plausible and costs only fixed logarithmic powers, but G804 does not promote a missing lemma merely because it is plausible. It must be stated and re-audited.

### R3. Divisor-bounded coefficient truncation

Bado cites Lichtman Lemma 4.3 for deleting the large values of the long divisor-bounded coefficient. That citation is wrong. Lichtman's own proof first uses his divisor-function/Shiu-type estimate (Lemma 4.1 in the cited source) to discard large divisor values, and only then uses Lemma 4.3 to preserve the Siegel–Walfisz property of the truncated short sequence.

G798 gives this as a direct repair with only logarithmic cost. The repair is source-supported, but the manuscript as written does not contain it.

### R4. Coupled HB interval constraints

After the double HB decomposition the products assigned to the original `r` and `q` variables must remain in their separate short intervals. Regrouping alone does not automatically separate these coupled inequalities. Lichtman Lemma 4.2 is designed for precisely this kind of finite inequality separation and appears to repair the issue at polylogarithmic cost, but the actual local reduction needs to be written.

### R5. Moving-cutoff freezing

The preprint invokes an upper-sieve step for a newly conditioned sequence before establishing the needed distribution. G798 supplies a non-circular repair by the elementary estimate

\[
\#A_{\ell p}\ll \frac{N}{\ell p}+1.
\]

For packets of relative width `eta=(log N)^(-B)` this gives total freezing error

\[
\ll \eta N+\eta Y^2,
\]

and `Y<=N^{19/96+o(1)}` makes `Y^2` power-negligible. Hence this repair can achieve arbitrary logarithmic saving. It also must be carried with the positive sign in (804.17).

### R6. Coprimality with `N`

Noncoprime moduli cannot be deleted merely because the congruence term has no solution: the expected part of the discrepancy need not vanish. The repair is to carry the physical support

\[
d\mid P_N(z),\qquad \ell\nmid N
\]

from the outset, hence `(d\ell,N)=1` before invoking Lichtman. This costs no exponent.

### R7. Prime-power de-weighting

Bado Appendix A removes `Lambda` weights using a generic bounded-kernel argument that drops the outer modulus sum. That generic statement is false as written. For the actual arithmetic discrepancy, however, the modulus sum for fixed `(u,v)` is bounded by

\[
\sum_d|\lambda_d|
\left(1_{d\mid uv-N}+\frac1{\phi(d)}\right)
=N^{o(1)},
\]

using divisor support for the congruence part and reciprocal-phi summability for the expected part. Thus proper prime powers remain power-negligible on the compact ranges. This is a concrete application-specific repair, not a valid generic lemma as currently written.

### R8. Terminal count exceptions

The proof must explicitly remove:

1. the isolated `N-p=1` possibility caused by `Omega(1)=0`;
2. terminal composite survivors whose least prime divisor divides `N`, equivalently in this setting the exceptional pairs `r|N` or `q|N`.

Both are negligible and do not change the coefficient, but they are required for literal one-count correctness.

### R9. Numerical rectangle endpoint

The correction region has strict `L>1/2`, while the paper draws closed rectangles beginning at `L=1/2`. Use half-open rectangles or an epsilon limit. This is measure-zero and not a substantive obstruction.

---

## 9. Conditional end-to-end inequality

Assume R1–R9 are supplied in a source-legal repaired transfer and independently audited, with the resulting bad-count theorem

\[
B_a(N)
\le
\left(U+o(1)\right)
C(N)\frac{N}{(\log N)^2},
\qquad
U=\frac{182658044}{92726625}.
\tag{804.18}
\]

Runbo Li gives

\[
D_{1,2}(N)
\ge
\frac{1233}{625}
C(N)\frac{N}{(\log N)^2}.
\tag{804.19}
\]

Combining (804.2), (804.18), and (804.19),

\[
D^*_{1,2}(N)-B_a(N)
\ge
\left(
\frac{1233}{625}-U+o(1)
\right)
C(N)\frac{N}{(\log N)^2}-1.
\tag{804.20}
\]

Using (804.11), the fixed main coefficient is positive. Since `C(N)` is bounded below by the positive base Euler product, the main term tends to infinity. Hence for all sufficiently large even `N`,

\[
D^*_{1,2}(N)-B_a(N)>0.
\]

By (804.4), this yields Proposition `(1+221/125)`, i.e. `(1+1.768)`.

This implication is mathematically clean. What is currently missing is not the final subtraction but a fully certified hypothesis (804.18).

---

## 10. Final claim ledger

### Independently supported / frozen enough for G804

- Runbo Li's published fixed-target lower bound and its coefficient `1.9728`.
- Baseline bad-semiprime coefficient
  \[
  K_0(a)=4(2-a-\log(a-1)).
  \]
- Same `C(N)` normalization and absence of an ordered/unordered factor two.
- Fixed-target residue legality of Lichtman Propositions 5.2 and 3.2.
- Principal anatomy exponent function (804.12).
- Two-large fallback raw gap `53/768`.
- One-count/sign architecture after the explicit local count/sign repairs.
- Exact rational numerical envelope and positive gap (804.11).

### Repairable but not yet promotion-grade

- complete lower-Type-II endpoint split/hierarchy;
- two-log HB reduction;
- local coupled-inequality separation;
- corrected long-coefficient truncation citation/argument;
- elementary moving-cutoff freezing inserted with the correct sign;
- physical coprimality support carried from the outset;
- application-specific prime-power de-weighting;
- terminal survivor and `Omega(1)` cleanup.

### Not established

- a fully repaired, self-contained, independently audited version of Bado Proposition 4.5;
- the claimed `(1+1.768)` theorem as verified project mathematics;
- binary Goldbach.

## Final verdict

\[
\boxed{\textbf{G804: NOT PROMOTED / REPAIR GATE}}
\]

The coefficient arithmetic is strong enough: conditional on the repaired bad-count transfer, the exact gap is

\[
\boxed{\frac{1365209}{463633125}>0}.
\]

But the project protocol correctly requires more than a plausible repair. At least one decisive dependency remains unfinished and several frozen siblings explicitly classify the manuscript as `REPAIR` / `NOT CERTIFIED AS WRITTEN`. Therefore G804 does **not** certify `(1+1.768)`.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
