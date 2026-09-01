# G745 RESULT — global gcd-descent divisor-incidence coordinate and a 2026 fixed-N `(1+1.9)` gate

Date: 2026-09-01
Durable child: `goldbach-g745-260831`
Logical session: `s_56564c11a4d05f1230fd70c7`

## Verdict

**POSITIVE NEW GLOBAL COORDINATE + PRIMARY-SOURCE-AUDITED 2026 FIXED-N LITERATURE GATE. NO GOLDBACH CLOSURE.**

G745 deliberately abandons the maintained U1/H4/M1/M2/I30 partition and starts again from the fixed adversarial even-`N` von-Mangoldt Goldbach convolution. It obtains a new exact global coordinate with three useful features:

1. both prime detectors are expanded before any positive norm, so the physical Möbius signs remain visible;
2. after descent by the common divisor `g=(d,e)`, the common Möbius sign cancels exactly and the continuous zero mode is supported only on **even** `g`;
3. summing those even common-gcd zero modes reproduces the Hardy–Littlewood Goldbach singular series **exactly**.

The remaining finite object is an explicit lattice-boundary plus truncation discrepancy whose nonzero modes carry a Kloosterman-fraction phase `e_b(-hM\bar a)` with the fixed target retained in the numerator. G745 does **not** prove the required cancellation in this remainder.

Separately, G745 directly audits the current primary source of Li–Liu's 2026 Theorem `(1+1.9)`. That theorem gives, for every sufficiently large fixed even `N`, a quantitative positive family of representations

`N=p+rq`, `r<=q^(9/10)`,

with `p,q` prime and `r=1` or prime. For the genuine semiprime branch `m=rq`, this is exactly the unbalanced corridor

`r<=m^(9/19)`, `q>=m^(10/19)`.

This is a new project-level theorem gate, but it counts the prime and semiprime branches together and therefore does not imply Goldbach. The project's older transformed `10/19` threshold is not silently identified with Li–Liu's prime-factor exponent.

Goldbach remains **OPEN**.

---

## 1. Exact global divisor-incidence coordinate

Let

\[
R_\Lambda(N):=\sum_{1\le n<N}\Lambda(n)\Lambda(N-n)
\]

for a fixed even integer `N`. Use the exact divisor identity

\[
\Lambda(m)=-\sum_{d\mid m}\mu(d)\log d.
\]

Expanding both factors before taking any absolute value gives

\[
\boxed{
R_\Lambda(N)
=
\sum_{d,e<N}
\mu(d)\mu(e)\log d\log e\,C_N(d,e),
}
\tag{1.1}
\]

where

\[
C_N(d,e)
:=
\#\{1\le n<N:d\mid n,\ e\mid N-n\}.
\tag{1.2}
\]

Equivalently, this is the exact four-variable equation

\[
\boxed{
R_\Lambda(N)
=
\sum_{\substack{d,r,e,s\ge1\\dr+es=N}}
\mu(d)\mu(e)\log d\log e.
}
\tag{1.3}
\]

No target average is introduced. The target is the same adversarial `N` throughout.

Proper prime powers do not change the eventual positivity scale: the contribution to `R_Lambda(N)` from pairs where at least one summand is a proper prime power is

\[
O(N^{1/2}(\log N)^2).
\tag{1.4}
\]

Thus an `N`-scale positive lower bound for `R_Lambda(N)` would force a genuine prime-prime representation for all sufficiently large even `N`.

---

## 2. Common-gcd descent preserves the physical signs exactly

Let

\[
g=(d,e).
\]

The simultaneous congruences in (1.2) have no solution unless `g|N`. When `g|N`, write

\[
d=ga,\qquad e=gb,\qquad N=gM,
\qquad (a,b)=1.
\]

On nonzero Möbius support, `d,e` are squarefree. Hence `g,a,b` are pairwise coprime and

\[
\boxed{
\mu(d)\mu(e)
=\mu(g)^2\mu(a)\mu(b)
=\mu(a)\mu(b).
}
\tag{2.1}
\]

This is a legitimate sign cancellation **before positivity**. No discarded sign is reused later.

The incidence count becomes

\[
C_M(a,b)
=\#\{x,y\ge1:ax+by=M\}.
\tag{2.2}
\]

Therefore (1.1) becomes the exact global gcd-descent formula

\[
\boxed{
R_\Lambda(N)
=
\sum_{\substack{g\mid N\\\mu^2(g)=1}}
\sum_{\substack{a,b<M\\(a,b)=1\\(ab,g)=1}}
\mu(a)\mu(b)
\log(ga)\log(gb)
C_M(a,b),
\qquad M=N/g.
}
\tag{2.3}
\]

This is independent of the U1/H4/M1/M2/I30 packet decomposition.

---

## 3. Exact finite Fourier formula for each incidence block

For `(a,b)=1`, put

\[
T=\left\lfloor\frac{M-1}{a}\right\rfloor.
\]

Then every positive solution is determined by

\[
1\le x\le T,
\qquad
x\equiv M\bar a\pmod b.
\]

Thus for `b>1`, additive-character orthogonality gives

\[
\boxed{
C_M(a,b)
=
\frac{T}{b}
+rac1b\sum_{1\le h<b}
 e_b(-hM\bar a)
 \sum_{1\le x\le T}e_b(hx).
}
\tag{3.1}
\]

For `b=1` the second sum is empty and `C_M(a,1)=T`.

Hence the nonzero finite-lattice modes are governed by the reciprocal phase

\[
\boxed{e_b(-hM\bar a).}
\tag{3.2}
\]

The fixed target survives as `M=N/g` in the numerator. The main structural obstruction is also explicit: the geometric coefficient has moving endpoint

\[
T=T(a),
\]

so the nonzero-frequency coefficient is coupled to the same reciprocal variable `a`. A direct black-box insertion into a theorem requiring separated fixed coefficients is therefore not justified.

---

## 4. Completed two-variable zero mode

For a fixed squarefree common gcd `g`, define for `Re s,Re t>1`

\[
F_g(s,t)
:=
\sum_{\substack{(a,b)=1\\(ab,g)=1}}
\frac{\mu(a)\mu(b)}{a^s b^t}
=
\prod_{p\nmid g}(1-p^{-s}-p^{-t}).
\tag{4.1}
\]

Factor

\[
F_g(s,t)=\zeta(s)^{-1}\zeta(t)^{-1}H_g(s,t),
\tag{4.2}
\]

where

\[
H_g(s,t)
=
\prod_{p\nmid g}
\frac{1-p^{-s}-p^{-t}}
{(1-p^{-s})(1-p^{-t})}
\prod_{p\mid g}
\frac1{(1-p^{-s})(1-p^{-t})}.
\tag{4.3}
\]

After the two zeta factors are removed, the first Euler product is absolutely convergent in a neighborhood of `(1,1)`.

Define the completed continuous zero-mode coefficient by

\[
\mathcal C(g)
:=
\left.
(\log g-\partial_s)(\log g-\partial_t)F_g(s,t)
\right|_{s=t=1}.
\tag{4.4}
\]

Since each `1/zeta` has a simple zero at `1`, `F_g` and its two first partial derivatives vanish at `(1,1)`. Therefore every explicit `log g` term in (4.4) disappears and

\[
\boxed{\mathcal C(g)=H_g(1,1).}
\tag{4.5}
\]

### Odd common gcd

If `2` does not divide `g`, the `p=2` local factor in the first product of (4.3) is

\[
\frac{1-1/2-1/2}{(1-1/2)^2}=0.
\]

Hence

\[
\boxed{\mathcal C(g)=0\qquad(g\text{ odd}).}
\tag{4.6}
\]

### Even common gcd

Let

\[
C_2:=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right).
\]

If `2|g`, then the `p=2` factor is `4`. For an odd `p` not dividing `g`, the local factor is

\[
1-\frac1{(p-1)^2};
\]

for an odd `p|g`, replacing that factor by `(1-1/p)^{-2}` multiplies it by `p/(p-2)`. Thus

\[
\boxed{
\mathcal C(g)
=4C_2
\prod_{\substack{p\mid g\\p>2}}
\frac{p}{p-2}
\qquad(2\mid g).
}
\tag{4.7}
\]

This is the exact parity exposure supplied by the new coordinate: the continuous zero mode is carried entirely by even common-gcd blocks.

---

## 5. The Hardy–Littlewood singular series is exactly the summed zero mode

Sum the completed zero modes with their natural lattice scale `M=N/g`:

\[
\mathcal M_0(N)
:=
\sum_{\substack{g\mid N\\\mu^2(g)=1}}
\frac Ng\,\mathcal C(g).
\tag{5.1}
\]

Only even `g` contribute. Write `g=2h`, where `h` is an odd squarefree divisor of `N`. From (4.7),

\[
\frac Ng\mathcal C(g)
=
2NC_2
\prod_{p\mid h}\frac1{p-2}.
\]

Summing over all squarefree `h` supported on the odd prime divisors of `N` gives

\[
\begin{aligned}
\mathcal M_0(N)
&=2NC_2
\prod_{\substack{p\mid N\\p>2}}
\left(1+\frac1{p-2}\right)\\
&=2NC_2
\prod_{\substack{p\mid N\\p>2}}
\frac{p-1}{p-2}.
\end{aligned}
\tag{5.2}
\]

Therefore

\[
\boxed{
\mathcal M_0(N)=\mathfrak S(N)N,
}
\tag{5.3}
\]

where

\[
\boxed{
\mathfrak S(N)
=2C_2
\prod_{\substack{p\mid N\\p>2}}
\frac{p-1}{p-2}
}
\tag{5.4}
\]

is the ordinary binary-Goldbach Hardy–Littlewood singular series.

This is a proved structural lemma, not a Goldbach estimate: it identifies the completed zero mode exactly but does not control the finite nonzero/truncation remainder.

---

## 6. Exact finite remainder and the new global theorem target

Define the finite continuous-density sum

\[
Z(N)
:=
\sum_{\substack{g\mid N\\\mu^2(g)=1}}
\frac Ng
\sum_{\substack{a,b<N/g\\(a,b)=1\\(ab,g)=1}}
\frac{\mu(a)\mu(b)\log(ga)\log(gb)}{ab}.
\tag{6.1}
\]

Define the exact lattice-boundary discrepancy

\[
D(N)
:=
\sum_{\substack{g\mid N\\\mu^2(g)=1}}
\sum_{\substack{a,b<M\\(a,b)=1\\(ab,g)=1}}
\mu(a)\mu(b)\log(ga)\log(gb)
\left(C_M(a,b)-\frac{M}{ab}\right),
\quad M=N/g.
\tag{6.2}
\]

Then by definition

\[
\boxed{R_\Lambda(N)=Z(N)+D(N).}
\tag{6.3}
\]

Set

\[
T_{\rm trunc}(N):=Z(N)-\mathfrak S(N)N.
\tag{6.4}
\]

Combining (5.3) and (6.3),

\[
\boxed{
R_\Lambda(N)-\mathfrak S(N)N
=D(N)+T_{\rm trunc}(N).
}
\tag{6.5}
\]

This is an exact decomposition of the original fixed-target weighted Goldbach problem into:

- a completed Euler zero mode already equal to the expected main term;
- a finite lattice-boundary reciprocal discrepancy;
- a finite-to-completed truncation correction.

G745 proves **no** sufficient bound for the last two terms. A clean strong theorem target is

\[
\boxed{
D(N)+T_{\rm trunc}(N)=o(N)
}
\tag{6.6}
\]

uniformly for every sufficiently large fixed even `N`. Together with (1.4), this would imply binary Goldbach for all sufficiently large even `N`. A one-sided estimate

\[
D(N)+T_{\rm trunc}(N)
\ge -(1-\delta)\mathfrak S(N)N
\]

for some fixed `delta>0` would also suffice.

The earlier exploratory target `o(N/log N)` is stronger than necessary; the natural raw weighted scale is `N`.

---

## 7. What is genuinely new, and what remains hard

The gcd-descent coordinate gives a global organization different from the maintained packet frontier:

- the prime variables disappear into two exact Möbius divisor directions;
- the common divisor of those directions is tied to `N` exactly;
- its Möbius sign cancels algebraically rather than statistically;
- the prime `2` becomes an exact selector for the main zero mode;
- the full singular series is reconstructed by summing the even common-gcd zero modes;
- the remaining oscillation is a fixed-target reciprocal phase rather than a generic local major-arc main.

However, this is **not** an automatic parity break. The complete finite incidence sum still equals Goldbach, and the Fourier family in (3.1) is long. In particular, restoring all nonzero `h` exactly merely reconstructs the original lattice count. Any successful theorem must exploit cancellation in the signed `mu(a)mu(b)` family before a positive norm destroys it.

The most concrete new analytic target exposed by G745 is therefore a fixed-`N`, coefficient-sensitive estimate for

\[
\sum_{g\mid N}
\sum_{a,b,h}
\mu(a)\mu(b)\log(ga)\log(gb)
\frac{e_b(-h(N/g)\bar a)}{b}
\sum_{x\le (N/g-1)/a}e_b(hx),
\]

plus the explicit finite completion correction, with the exact support conditions from (2.3). Ordinary separate absolute-value estimates are not enough.

This coordinate should be compared with Route085's coupled minor-only scalar as an **exact alternative representation**, not as a proof that the old obstruction disappeared.

---

## 8. Reproducible finite diagnostics

G745 preserves

- `finite_gcd_incidence_check.py`;
- `finite_gcd_incidence_check.txt`.

The script checks the exact congruence/incidence formula against brute force for every `d,e<N`, and checks the full double-divisor expansion against the original von-Mangoldt convolution for

`N=30,60,100,120`.

It returns

`GCD_INCIDENCE_DIAGNOSTIC=PASS`.

SHA-256:

- script: `5bcc96986884f4b060fc133525a45e4685998e67e085c305e4a68e962ea1afdf`;
- output: `ab1efdb81319969173594eceb1199ac9984918a05cbf6d53593189e2dfcde0b7`.

These finite checks are diagnostic only. Equations (1.1)–(5.3) are proved algebraically/analytically and do not depend on finite computation.

---

## 9. Primary-source-audited 2026 theorem gate

G745 located a current 2026 theorem that was not present in the maintained synthesis search:

Jiamin Li and Jianya Liu, *Theorem `(1+1.9)` on the Goldbach Conjecture*, arXiv:2606.05224v2 (2026).

The current arXiv source bundle was downloaded directly and preserved under `outputs/G745/sources`.

SHA-256:

- source tarball: `f183fd810dddb5fd1ac94040b769f1d906ab16b78d7f16a68e28b7e3acd03353`;
- primary TeX `1+1.9v2.tex`: `819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`;
- arXiv source metadata `00README.json`: `342b169fbd976760913c13048de410724e6436f7e4a0e16a11b5de54eb8204b2`.

Theorem 1.1 states unconditionally that Proposition `(1+1.9)` is true. More precisely, for every sufficiently large even fixed `N`,

\[
\boxed{
D_{1,1.9}(N)
>0.0004\,C(N)\frac{N}{\log^2 N},
}
\tag{9.1}
\]

where each counted representation has

\[
\boxed{
N=p+rq,
\qquad r\le q^{9/10},
}
\tag{9.2}
\]

with `p,q` prime and `r=1` or prime, and

\[
C(N)=C_2
\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}.
\tag{9.3}
\]

Thus the singular series in (5.4) satisfies

\[
\boxed{\mathfrak S(N)=2C(N).}
\tag{9.4}
\]

The unconditional proof specializes

\[
\alpha=\frac4{53},\qquad
\beta=\frac4{33},\qquad
\gamma=\frac3{11},\qquad
\tau=\frac9{19}-\varepsilon,
\tag{9.5}
\]

and its final numerical calculation is

\[
4D_{1,1.9}(N)
\ge0.00172\,C(N)\frac{N}{\log^2N},
\tag{9.6}
\]

which implies (9.1). The proof of Theorem 1.1 does not assume Elliott–Halberstam/WEH; those hypotheses belong to the separate conditional theorem `(1+1.4)`.

G745 also checked the live arXiv record on 2026-09-01: the paper remains listed/current and no withdrawal marker was present. The result is therefore imported as a **literature theorem**, not as an internally re-proved theorem.

---

## 10. Exact geometry of the Li–Liu semiprime branch

For a genuine semiprime complement

\[
m=rq,
\]

the condition `r<=q^(9/10)` is exactly equivalent to

\[
\boxed{
r\le m^{9/19},
\qquad
q\ge m^{10/19}.
}
\tag{10.1}
\]

Indeed,

\[
r\le q^{9/10}
\iff rq\le q^{19/10}
\iff m\le q^{19/10}
\iff q\ge m^{10/19},
\]

and then `r=m/q<=m^(9/19)`; the converse reverses the same inequalities.

Li–Liu's lower-bound proof works on

\[
\mathscr A=\{N-p:p<(1-\varepsilon)N\},
\]

so the positive certificate used in the proof has `m>epsilon N`. On exponent scale its semiprime branch therefore has

\[
q\ge N^{10/19+o(1)},
\qquad
r\le N^{9/19+o(1)}.
\tag{10.2}
\]

This is a genuine new fixed-target architecture gate: instead of beginning with an arbitrary `P_2` complement, one may begin from an unconditional theorem guaranteeing a prime complement **or** a strongly unbalanced semiprime complement.

---

## 11. The `10/19` coincidence is not a theorem identification

The maintained project contains many appearances of

\[
\beta=10/19
\]

as the Route125/Bettin–Chandee transformed smooth-box boundary. A synthesis-only search found no prior occurrence of Li–Liu's `(1+1.9)` theorem itself.

The equality of the rational number is strategically suggestive, especially because Li–Liu's proof certificate is macroscopic and places its larger semiprime prime at exponent at least `10/19`. But G745 has **not** established that Li–Liu's `q` is the same physical/transformed variable as Route125's `M=N^beta`, nor that any Route125 deletion controls the raw Li–Liu representation count.

Therefore the safe statement is:

\[
\boxed{
\text{numerical/geometric alignment only; no theorem transfer.}
}
\tag{11.1}
\]

---

## 12. Why Li–Liu `(1+1.9)` still does not imply Goldbach

The count `D_{1,1.9}(N)` contains both:

1. `r=1`, which is the desired prime-prime branch;
2. `r` prime, which is the allowed unbalanced semiprime branch.

The theorem gives a lower bound only for their union. G745 does not have a certified upper bound

\[
D_{\rm semiprime}(N)
<0.0004\,C(N)\frac{N}{\log^2N}
\]

for the semiprime corridor, and there is no right to subtract transformed signed component estimates from this raw positive count.

Thus the following shortcut is invalid:

> Li–Liu gives a positive `(1+1.9)` count; an existing project route deletes something beyond `10/19`; therefore a prime-prime representation remains.

The two statements live in different coordinates and have not been matched support-by-support or weight-by-weight.

The promising theorem target is more precise:

> Attach a sign-preserving refinement directly to the Li–Liu weighted-sieve certificate and separate the `r=1` mass from the unbalanced semiprime corridor `r<=m^(9/19), q>=m^(10/19)` before the final positive lower bound is taken.

If such a refinement produced any positive uniform lower bound for the `r=1` subcount, Goldbach would follow for sufficiently large even `N` (with the usual finite verification for the remaining range). No such refinement is proved here.

---

## 13. Status table

| Statement | Status |
|---|---|
| Double-divisor expansion (1.1)/(1.3) | **proved_lemma** |
| Common-gcd descent and exact common-sign cancellation | **proved_lemma** |
| Exact finite reciprocal Fourier formula (3.1) | **proved_lemma** |
| Completed zero-mode Euler product (4.5)–(4.7) | **proved_lemma** |
| Sum of zero modes equals `mathfrak S(N)N` | **proved_lemma** |
| `D(N)+T_trunc(N)=o(N)` | **open theorem target** |
| Li–Liu Theorem 1.1 `(1+1.9)` | **literature; primary-source audited** |
| Li–Liu semiprime corridor equals `9/19`–`10/19` split | **proved algebraic consequence** |
| Route125 `10/19` is the same theorem variable as Li–Liu `10/19` | **not claimed / unresolved** |
| Goldbach conjecture | **OPEN** |

## 14. Parent-facing reusable conclusions

Two items are worth promoting as new research interfaces.

### A. Global gcd-descent divisor-incidence interface

For every fixed even `N`, the full weighted Goldbach convolution has the exact representation (2.3). Its completed continuous zero mode is supported only on even common-gcd blocks and sums exactly to `mathfrak S(N)N`. The entire unresolved finite correction is (6.5), whose nonzero modes carry the fixed-target reciprocal phase (3.2). This supplies a new global theorem-design coordinate outside the maintained U1/H4/M1/M2/I30 partition.

### B. Li–Liu 2026 fixed-target `(1+1.9)` interface

For every sufficiently large fixed even `N`, an unconditional current preprint gives a positive quantitative family of `p+rq` representations with either `r=1` or an unbalanced semiprime satisfying (10.1). This can be used as a new starting certificate **only if** future work stays inside the actual Li–Liu sieve weights when attempting to separate the prime branch.

Neither interface currently resolves the parity obstruction.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
