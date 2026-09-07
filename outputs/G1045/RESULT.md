# G1045 RESULT — strict-blind duplicate of the M2 ultra-high-omega deletion

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g1045-260901`  
Logical session: `s_fcbf4c058ac704acd2949425`

## Verdict

\[
\boxed{
\textbf{PASS: ultra-high }\omega(d)\textbf{ is arbitrary-fixed-log negligible after full restoration,}
}
\]

with a necessary quantifier correction and an optimized exponent.

For every prescribed `A>0`, there is a fixed constant `a=a(A)>1` such that the full M2 large-divisor component supported on

\[
\omega(d)\ge a\log\log N
\]

is

\[
\boxed{
O_A\!\left(Q^2(\log N)^{-A}\right).
}
\tag{1045.1}
\]

More sharply, if the fixed remaining tensor/Mellin/endpoint/cell restoration budget is denoted `L^{C_rest}` after separating the macroscopic Route125 factor, then for every fixed `a>1`

\[
\boxed{
\mathcal B_{\omega(d)\ge a\log\log N}^{\rm full}
\ll_a
Q^2L^{C_{rest}-I(a)},
\qquad
I(a)=a\log a-a+1.
}
\tag{1045.2}
\]

Thus it suffices to choose

\[
I(a)>A+C_{rest}+2.
\tag{1045.3}
\]

The quantifier is essential: **one finite fixed `a` gives one fixed negative logarithmic exponent; it does not give all `A` simultaneously.**  “Arbitrary-log negligible” means that the cutoff constant `a` is chosen after the desired logarithmic accuracy is fixed.

This strict-blind result was frozen in `PROVISIONAL.md` before G997, Route429, Route433, or broad synthesis were read.

The central surviving M2 geometry is therefore a **large, moderate-factor-count coherent divisor shell**.  Using the exact G826 bridge, the coherent divisor is the true post-Poisson incidence modulus `D`, so after the already-frozen small-divisor deletion the unresolved hard collar may be restricted to

\[
\boxed{
D=d>C_*HP,\qquad
\omega(D)<a\log\log N,\qquad
D=xy,\ x>1,
}
\tag{1045.4}
\]

together with the corrected hard-collar inequalities

\[
\boxed{
\Gamma x>J L^{-B},\qquad
tcwy=\frac q{\Gamma x}\ll HL^B.
}
\tag{1045.5}
\]

Because `D` is squarefree,

\[
\tau(D)=2^{\omega(D)}<L^{a\log 2},
\tag{1045.6}
\]

so every surviving coherent shell has only a fixed-polylogarithmic number of active `x|D` faces.  That is a real complexity reduction but **not** a logarithmic saving: spending this fanout by positivity costs a positive power of `L`.

Combining `D>C_*HP`, `HP=Q^{3\beta-1}`, `\beta>4/7`, and (1045.4), every surviving large shell also contains a super-polylogarithmic prime factor:

\[
\boxed{
P^+(D)
\ge
\exp\!\left(\left(\frac{5}{14a}+o(1)\right)
\frac{\log N}{\log\log N}\right).
}
\tag{1045.7}
\]

This prime may still be `N^{o(1)}`; no fixed-positive-power designated-prime theorem follows.

The post-PROVISIONAL comparison with frozen G997 agrees with the deletion and shows that G997's elementary `\tau(d)` argument is exactly the special fixed-moment choice `z=2`; G1045 optimizes the moment at `z=a`, replacing the exponent `a\log2-1` by the sharper large-deviation rate `I(a)=a\log a-a+1`.  G997 independently also localizes the complementary divisor `v=r/d` to a polylogarithmic range.  Route429/433 therefore retain the same central factor-entropy band and the same two live analytic directions; G1045 does not close either one.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Strict-blind evidence gate

Before the provisional freeze, G1045 read only:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G1045.md` and `tasks/G1045_PROMPT.txt`;
- frozen/hash-valid G826;
- frozen/hash-valid G867;
- frozen/hash-valid G868;
- one primary published source for the reciprocal-prime upper bound described below.

The following were **not** read before the provisional freeze:

- G997;
- Route429;
- Route433;
- broad repository synthesis/search output.

The controlling frozen hashes checked before final promotion are:

```text
10841c303568df01ff63e554fedd0329c0716b80546b5341d7633cdac64ed8e1  outputs/G826/RESULT.md
352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0  outputs/G867/RESULT.md
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  outputs/G868/RESULT.md
```

All three RESULT files were read-only and their stored sidecar hashes matched.

The strict-blind provisional result was hashed as

```text
9fc15dc43e940696b8f485ecf8e9994fc5641290b1a8822a50dc259e4c99d747  PROVISIONAL.md
```

before comparison material was opened.

---

## 2. Frozen M2 packet used

Write

\[
L=\log N,
\qquad
Q=N^{1/2},
\qquad
P=Q^\beta,
\qquad
H=Q^{2\beta-1},
\qquad
\frac47<\beta<\frac7{12},
\tag{1045.8}
\]

so

\[
P^2=QH.
\tag{1045.9}
\]

G867/G868 give the legal one-Cauchy/complete-Parseval large-divisor estimate on each separated pre-`h`-Poisson cell:

\[
|S_d|
\ll
\frac{P\sqrt{Hd}}{\log P}
\tag{1045.10}
\]

for

\[
d>C_*HP.
\tag{1045.11}
\]

The exact coherent shell coefficient is

\[
\frac1{\phi(r/d)}.
\tag{1045.12}
\]

The small branch `d<=C_*HP` is fixed-power negligible, hence arbitrary-log negligible after every fixed legal restoration.

The full clean pre-Poisson restoration of any selected large-divisor family `\mathscr D` therefore has the safe form

\[
\boxed{
\mathcal B_{\mathscr D}^{\rm clean}
\ll
\frac{P}{\sqrt H\,\log P}
\sum_s\frac1{\phi(s)}
\sum_{r\asymp Q/s}
\sum_{\substack{d\mid r\\d\in\mathscr D}}
\frac{\sqrt d}{\phi(r/d)}.
}
\tag{1045.13}
\]

No target average occurs.  `N` is fixed and adversarial throughout.

---

## 3. Elementary optimized omega moment

The only positive external estimate newly used is the classical explicit reciprocal-prime upper bound in J. Barkley Rosser and Lowell Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois J. Math. 6 (1962), 64--94, Theorem 5 / Corollary (3.20):

\[
\sum_{p\le X}\frac1p
<
\log\log X+B+\frac1{\log^2X}
\qquad (X>1).
\tag{1045.14}
\]

The primary Project Euclid journal record was checked and no withdrawal/correction notice was present; the theorem statement was checked directly in the published-paper scan.

Now fix `z>1`.  For every positive integer `n`,

\[
z^{\omega(n)}
=
\prod_{p\mid n}\bigl(1+(z-1)\bigr)
=
\sum_{k\mid\operatorname{rad}(n)}(z-1)^{\omega(k)}.
\tag{1045.15}
\]

Hence

\[
\begin{aligned}
\sum_{n\le X}z^{\omega(n)}
&\le
X\sum_{\substack{k\le X\\k\text{ squarefree}}}
\frac{(z-1)^{\omega(k)}}k\\
&\le
X\prod_{p\le X}\left(1+\frac{z-1}{p}\right)\\
&\ll_z
X(\log X)^{z-1}.
\end{aligned}
\tag{1045.16}
\]

Let

\[
K=a\log L=a\log\log N.
\tag{1045.17}
\]

For `X<=N`, Markov's inequality gives

\[
\begin{aligned}
\#\{n\le X:\omega(n)\ge K\}
&\le
z^{-K}\sum_{n\le X}z^{\omega(n)}\\
&\ll_z
X L^{z-1-a\log z}.
\end{aligned}
\tag{1045.18}
\]

For `a>1`, the exponent is optimized at `z=a`, yielding

\[
z-1-a\log z\big|_{z=a}
=
-(a\log a-a+1)
=-I(a).
\tag{1045.19}
\]

Therefore

\[
\boxed{
\#\{n\le X:\omega(n)\ge a\log L\}
\ll_a X L^{-I(a)}.
}
\tag{1045.20}
\]

This is a deterministic counting bound; no probabilistic normal-order theorem, target average, Sathe--Selberg theorem, or PNT-level distribution theorem is required beyond the reciprocal-prime estimate used in (1045.16).

---

## 4. Weighted coherent-shell tail

Fix a lift `s` and put

\[
R\asymp Q/s.
\]

Write exactly

\[
r=de,
\qquad e=r/d.
\tag{1045.21}
\]

On the physical support `r` is squarefree and `(d,e)=1`, but for a nonnegative upper bound these restrictions may be discarded.

Using (1045.20), for every `e` the high-omega `d` sum satisfies

\[
\begin{aligned}
\sum_{\substack{d\le 2R/e\\\omega(d)\ge a\log L}}
\sqrt d
&\le
(2R/e)^{1/2}
\#\{d\le2R/e:\omega(d)\ge a\log L\}\\
&\ll_a
(R/e)^{3/2}L^{-I(a)}.
\end{aligned}
\tag{1045.22}
\]

For the finitely small values `2R/e<2`, the high-omega set is empty for sufficiently large `N`; they cause no issue.

Therefore

\[
\begin{aligned}
&\sum_{r\asymp R}
\sum_{\substack{d\mid r\\\omega(d)\ge a\log L}}
\frac{\sqrt d}{\phi(r/d)}\\
&\qquad\le
\sum_{e\le2R}\frac1{\phi(e)}
\sum_{\substack{d\le2R/e\\\omega(d)\ge a\log L}}
\sqrt d\\
&\qquad\ll_a
R^{3/2}L^{-I(a)}
\sum_{e\ge1}\frac1{e^{3/2}\phi(e)}\\
&\qquad\ll_a
R^{3/2}L^{-I(a)}.
\end{aligned}
\tag{1045.23}
\]

The last series is absolutely convergent, exactly the same harmless lift/complement series isolated by G868.

This is the key deletion estimate.

---

## 5. Full restoration

Insert (1045.23) into (1045.13).  Since `R\asymp Q/s`,

\[
\begin{aligned}
\mathcal B_{\omega\ge a\log L}^{\rm clean}
&\ll_a
\frac{P}{\sqrt H\log P}
L^{-I(a)}
\sum_s\frac1{\phi(s)}\left(\frac Qs\right)^{3/2}\\
&\ll_a
\frac{P}{\sqrt H}\frac{Q^{3/2}}{\log P}
L^{-I(a)}
\sum_s\frac1{s^{3/2}\phi(s)}.
\end{aligned}
\tag{1045.24}
\]

Now

\[
\frac P{\sqrt H}=\sqrt Q
\tag{1045.25}
\]

by `P^2=QH`, so

\[
\boxed{
\mathcal B_{\omega\ge a\log L}^{\rm clean}
\ll_a
\frac{Q^2}{\log P}L^{-I(a)}.
}
\tag{1045.26}
\]

G868 identifies the physical Route125 macroscopic weight as `\asymp L`; because

\[
\log P=\frac\beta2L,
\tag{1045.27}
\]

its restoration only multiplies (1045.26) by a bounded factor `L/\log P=2/\beta`.

Let `L^{C_rest}` denote the remaining fixed tensor/Fourier/Mellin/endpoint/cell budget certified by G868.  Then

\[
\boxed{
\mathcal B_{\omega\ge a\log L}^{\rm full}
\ll_a
Q^2L^{C_rest-I(a)}.
}
\tag{1045.28}
\]

This proves (1045.2), and (1045.1) follows by choosing `a` after `A`.

No physical Möbius, root-number, kappa, or localizer sign is reused.  The selected high-omega family is inserted linearly before the final positive shell bound; after absolute values are taken for deletion, those signs are spent and never invoked again.

---

## 6. Exact quantifier audit

The phrase “arbitrary-log negligible” is sometimes written too loosely.  The exact statement is

\[
\forall A>0\ \exists a(A)>1:
\quad
\omega(d)\ge a(A)\log\log N
\Longrightarrow
O_A(Q^2L^{-A}).
\tag{1045.29}
\]

It is **not**

\[
\exists a>1\ \forall A>0:
\quad
\omega(d)\ge a\log\log N
\Longrightarrow
O_A(Q^2L^{-A}).
\tag{1045.30}
\]

Indeed (1045.28) yields only the finite exponent `I(a)-C_rest` for fixed `a`.

This is the sharpest safe formulation supported by the proof.

---

## 7. Central survivor in coherent and post-Poisson coordinates

G867/G868 have already removed

\[
d\le C_*HP
\tag{1045.31}
\]

by a fixed power.  G1045 removes, to any prescribed fixed logarithmic order,

\[
\omega(d)\ge a\log L.
\tag{1045.32}
\]

Thus the critical coherent packet can be restricted to

\[
\boxed{
d>C_*HP,\qquad \omega(d)<a\log L.}
\tag{1045.33}
\]

G826 proves the exact bridge

\[
\boxed{d=D=xy,}
\tag{1045.34}
\]

where `D` is the true incidence modulus and `x` is only the later active divisor after centering.  Therefore (1045.33) becomes the post-Poisson restriction

\[
D>C_*HP,\qquad \omega(D)<a\log L,\qquad D=xy.
\tag{1045.35}
\]

The corrected hard-collar state is simultaneously

\[
\Gamma x>J L^{-B},
\qquad
tcwy=\frac q{\Gamma x}\ll HL^B.
\tag{1045.36}
\]

Since `D` is squarefree,

\[
\#\{x:x\mid D\}=2^{\omega(D)}<L^{a\log2}.
\tag{1045.37}
\]

This does not permit one to assign the coherent G867/G868 saving termwise to each active `x`; G826 already warns that doing so would spend the same coherence twice.  It only says that after the high-omega deletion, the remaining active fanout is polynomial in `log N`, not super-polylogarithmic.

### Largest prime forced in the survivor

On M2,

\[
HP=Q^{3\beta-1},
\qquad 3\beta-1>\frac57.
\tag{1045.38}
\]

Hence every large-shell survivor satisfies

\[
D\ge Q^{5/7-o(1)}.
\tag{1045.39}
\]

For squarefree `D`,

\[
P^+(D)^{\omega(D)}\ge D.
\tag{1045.40}
\]

Using `\omega(D)<a\log L` and `\log Q=L/2`,

\[
\log P^+(D)
\ge
\left(\frac{5}{14a}+o(1)\right)\frac{L}{\log L},
\tag{1045.41}
\]

which is (1045.7).

So the survivor lies in an intermediate factor-entropy regime: only `O(loglog N)` factors, with at least one super-polylogarithmic prime, but no forced `N^c` prime.

---

## 8. Post-provisional comparison with G997 / Route429 / Route433

Only after `PROVISIONAL.md` was written and hashed did G1045 inspect the forbidden comparison material.

Frozen G997 was verified read-only/hash-valid:

```text
7b3629fe37d7ad0a76563761ada3c984edf2a558e96ce7ddea845a529f34e6e7  outputs/G997/RESULT.md
```

G997 proves the same qualitative ultra-high-omega deletion by the elementary fixed moment

\[
2^{\omega(d)}=\tau(d),
\qquad
\sum_{n\le X}\tau(n)\ll X\log X.
\tag{1045.42}
\]

That gives the rate

\[
L^{1-a\log2}.
\tag{1045.43}
\]

G1045's blind argument is the optimized-moment extension: taking a general `z>1` gives

\[
L^{z-1-a\log z},
\tag{1045.44}
\]

and optimizing at `z=a` gives

\[
L^{-I(a)},
\qquad I(a)=a\log a-a+1.
\tag{1045.45}
\]

At `a=2`, the two arguments coincide exactly:

\[
I(2)=2\log2-1.
\tag{1045.46}
\]

Thus G1045 independently reproduces the G997 component and sharpens its cutoff/rate tradeoff.  No conclusion of G997 was needed for the blind proof.

G997 additionally proves a separate polylogarithmic localization of the complementary factor `v=r/d`.  Combining that frozen result with G1045 after the comparison gate yields the maintained parent-level central band, for any prescribed final log accuracy:

\[
\boxed{
 d>C_*HP,\qquad
 v\le L^{B_A},\qquad
 \omega(d)<a_A\log L.
}
\tag{1045.47}
\]

Therefore the full squarefree conductor `r=vd` also has

\[
\omega(r)=O_A(\log L).
\tag{1045.48}
\]

Route429/433 record exactly this central factor-entropy survivor and keep two nonredundant live analytic branches:

- signed cross-level centered covariance before positive level norming;
- restricted inverse-prime sampling / matrix cancellation before complete Parseval.

G1045 supplies no theorem closing either branch.

---

## 9. Diagnostic checker

`outputs/G1045/CHECKER.py` checks only arithmetic/rate-function bookkeeping.  It verifies:

- `I(a)=a log a-a+1` is nonnegative for `a>=1` and increasing for `a>1`;
- `I(2)=2log2-1`, matching the G997 `tau` moment;
- the optimized exponent is at least as strong as the fixed `z=2` exponent for sample `a>1`;
- sample cutoff constants exist for arbitrary requested log budgets;
- the M2 lower large-shell exponent is `3*(4/7)-1=5/7`.

Finite diagnostics are not proof.

---

## 10. Claim ledger

| Claim | G1045 status |
|---|---|
| G867/G868 large-shell Parseval bound | frozen/hash-valid input |
| G867/G868 small `d` branch arbitrary-log negligible | frozen fixed-power input |
| optimized moment `sum_{n<=X} z^omega(n) <<_z X(log X)^(z-1)` | **proved from divisor expansion + Rosser--Schoenfeld reciprocal-prime bound** |
| high-omega counting rate `L^-I(a)` | **NEW PROVED LEMMA** |
| weighted coherent-shell tail `R^(3/2)L^-I(a)` | **NEW PROVED LEMMA** |
| full high-omega component `Q^2 L^(C_rest-I(a))` | **NEW PROVED COMPONENT** |
| for every A choose a(A) giving `Q^2L^-A` | **PROVED** |
| one fixed finite a gives every A | **NO / explicitly rejected** |
| coherent divisor is true incidence `D=xy` | frozen exact G826 bridge |
| surviving active fanout is at most `L^(a log2)` | **PROVED deterministic consequence** |
| survivor contains `P^+(D)>=exp(c logN/loglogN)` | **PROVED deterministic consequence** |
| survivor contains a fixed-power prime `N^c` | **NO** |
| G997 qualitative high-omega deletion | post-provisional frozen comparison, independently reproduced |
| G997 fixed `z=2` exponent sharpened to `I(a)` | **YES** |
| full M2 top packet deleted | **NO** |
| binary Goldbach | **OPEN** |

---

## Parent-facing reusable statement

> **G1045 strict-blind duplicate and sharpening of the M2 ultra-high-omega deletion.**  Starting only from frozen G826/G867/G868, the legal large-shell packet has `|S_d| << P sqrt(Hd)/log P` and coefficient `1/phi(r/d)`.  For fixed `z>1`, the exact expansion `z^omega(n)=sum_{k|rad(n)}(z-1)^omega(k)` plus Rosser--Schoenfeld's explicit `sum_{p<=X}1/p <= loglog X+O(1)` gives `sum_{n<=X}z^omega(n)<<_z X(log X)^(z-1)`.  With `K=a loglog N`, Markov yields `#\{n<=X:omega(n)>=K\}<<_z X L^(z-1-a log z)`; optimizing at `z=a` gives rate `L^-I(a)`, `I(a)=a loga-a+1`.  Reorganizing the exact positive shell by `r=de` gives `sum_{r~R}sum_{d|r,omega(d)>=K} sqrt(d)/phi(r/d) <<_a R^(3/2)L^-I(a)` because `sum_e e^-3/2/phi(e)` converges.  The full clean restoration is therefore `Q^2 L^-I(a)/log P`; Route125's `+L` is exactly canceled by `logP~L`, leaving `Q^2L^(C_rest-I(a))`.  Thus for every requested `A` choose fixed `a` with `I(a)>A+C_rest+2`, and the ultra-high-omega component is `O_A(Q^2L^-A)`.  A single finite `a` does not give all A.  After the frozen small-d deletion, the coherent survivor is `d>C_*HP`, `omega(d)<a loglog N`; under G826 this is the true incidence `D=xy` inside the corrected hard collar, with at most `L^(a log2)` active faces and a forced prime `P^+(D)>=exp((5/(14a)+o(1))logN/loglogN)`, still potentially subpower.  After the blind freeze, G997 was checked and found to be the `z=2` special case (`I(2)=2log2-1`) plus an independent polylog-v localization; Route429/433 therefore retain the same central factor-entropy band.  M2 and binary Goldbach remain open.
