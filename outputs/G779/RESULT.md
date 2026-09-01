# G779 RESULT — exact U1 denominator dualization manufactures a complete Kloosterman kernel, but full Fourier restoration spends the Blomer–Pascadi gain

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g779-260901`  
Logical session: `s_9318d82fcab0311bd7b584aa`

## Verdict

\[
\boxed{
\textbf{NEW EXACT COMPLETE-KLOOSTERMAN MANUFACTURE;}
\quad
\textbf{NO CURRENT BP ATTACHMENT CLOSES }J=7\textbf{ OR STAGE A/B.}
}
\]

G779 repairs the specific algebraic gap left by frozen G726. G726 proved that pairing already-reassembled hard-prime root-number packets by CRT produces only linear additive/Ramanujan kernels. G779 changes the chronology: it additively dualizes the **physical slope denominator** before the hard-prime character sum. The resulting ratio of two Gauss sums is a squared root number, whose exact character projector is a complete Kloosterman sum.

For the original nonprincipal one-hard-prime packet one obtains exactly

\[
\boxed{
\mathcal L_n
=
\frac1n
\sum_h\sum_{a\in\mathbb F_n^\times}
B_{n,h}(a)
\left(
S(Na,h;n)-\frac1{n-1}
\right),
}
\tag{0.1}
\]

where

\[
\boxed{B_{n,h}(a)=\sum_q\alpha_n(h,q)e_n(aq)}
\tag{0.2}
\]

is the exact additive Fourier transform of the full physical denominator coefficient, with the fixed target, semiprime/one-count, Möbius/`kappa`, gcd and localizer information kept inside `alpha_n(h,q)`.

Thus the missing inverse variable is genuinely manufactured: `S(Na,h;n)` is literally a fixed-modulus complete Kloosterman kernel of the type treated by Blomer–Pascadi 2026. This is a real structural advance beyond G726.

But the transform exposes a new exact wall. The Fourier variable `a` occupies the whole hard-prime conductor. Since `q<n`, Parseval is

\[
\boxed{
\sum_{a\bmod n}|B_{n,h}(a)|^2
=
 n\sum_q|\alpha_n(h,q)|^2.
}
\tag{0.3}
\]

No norm compression is created. Moreover `B_{n,h}(a)` is generally a joint `(a,h)` coefficient, whereas the printed Blomer–Pascadi bilinear theorems take separated coefficient sequences.

Even granting perfect rank-one separation for free, the source's strongest relevant unbalanced bound is at best **restoration-critical**. If the full `a mod n` range is split into blocks of length `n^theta`, the theorem's best power saving `s(theta)` satisfies

\[
\boxed{s(\theta)\le \frac{1-\theta}{2},}
\tag{0.4}
\]

which is exactly the square-root block-count cost of restoring all Fourier blocks by positive Cauchy. Equality occurs for a whole range of `theta`. The source's prime fourth-moment theorem and uniform general theorem cannot do better; direct terms in their printed formulas force savings no larger than the same restoration cost.

Therefore the new kernel does **not** yet give the fixed negative logarithm required to delete prescribed `J=7`. The subtraction `1/(n-1)` in (0.1) is only principal hard-prime centering; it does not remove Stage A's low-prime affine singular-series main, and it does not solve G723's same-arc Stage-B endpoint.

The frontier has moved from “manufacture the inverse variable” to:

> control a **full-conductor, generally joint Fourier/Kloosterman vector** coherently, without paying the blockwise restoration cost.

A successful successor should be a full-vector/operator-valued Kloosterman theorem, a coefficient-specific semiprime Fourier compression, or a joint main-plus-fluctuation trace formula.

\[
\boxed{J=7\text{ OPEN; Stage A OPEN; Stage B OPEN; U1 OPEN; Goldbach OPEN.}}
\]

---

## 1. Inherited equality geometry

Fix an adversarial even target `N`. On the maintained U1 equality strip,

\[
Q_0=N^{1/2},\qquad
P=N^\beta,\qquad
H=N^{\beta-1/2},\qquad
\frac9{16}<\beta<\frac7{12},
\tag{1.1}
\]

with

\[
HQ_0=P.
\tag{1.2}
\]

The hard prime satisfies `n~P`, while the slope denominator satisfies `q~Q0<n`. Frozen G673/Route335 gives the fully restored prescribed-`J` scale

\[
|\mathcal U_J^{\rm eq}|
\ll
N(\log N)^{(5-J)/2+o(1)}.
\tag{1.3}
\]

Hence `J=7` lies exactly at `N/log N`; any fixed additional factor `L^{-sigma}`, `sigma>0`, in the fully restored signed linear packet would suffice.

Frozen G722 identifies the Stage-A determinant/projective coordinate

\[
h_2q_1-h_1q_2=ec\,n,
\qquad
h_1\bar q_1\equiv h_2\bar q_2\pmod n,
\tag{1.4}
\]

and the conductor-critical rectangle `HQ0=P~n`. Frozen G723 proves that Stage-B cross-arc/nonzero-determinant modes do have genuine Kloosterman geometry, while its binding sector is zero determinant/same arc. Frozen G726 proves that simply pairing hard-prime character packets by CRT does not create an inverse-bearing kernel.

G779 acts one step earlier, before slope covariance or positivity.

**Classification:** frozen/project input.

---

## 2. Exact starting packet

Package every physical weight except the hard-prime character into `alpha_n(h,q)`. No tensor factorization is assumed. The nonprincipal hard-prime/root-number packet is

\[
\boxed{
\mathcal L_n
=
\frac1{n-1}
\sum_{\chi\ne\chi_0\ (\bmod n)}
\tau_n(\bar\chi)\chi(-N)
\sum_{h,q}\alpha_n(h,q)\chi(h)\bar\chi(q).
}
\tag{2.1}
\]

For legal hard primes `n\nmid N`, all displayed slope variables are units modulo `n`. If the single possible hard prime `n|N` occurs, frozen G673 already places its nonprincipal reciprocal component in the exceptional principal/local bucket; it is not used below.

Directly summing the characters in (2.1) gives G673's centered reciprocal phase and no new saving. The new step is to dualize `q` **before** that sum.

---

## 3. Exact denominator-side additive dualization

For fixed `n,h`, define

\[
B_{n,h}(a)=\sum_q\alpha_n(h,q)e_n(aq),
\qquad a\bmod n.
\tag{3.1}
\]

For a nonprincipal character modulo the prime `n`,

\[
\sum_{a\bmod n}\chi(a)e_n(aq)
=
\bar\chi(q)\tau_n(\chi).
\tag{3.2}
\]

Therefore

\[
\boxed{
\sum_q\alpha_n(h,q)\bar\chi(q)
=
\frac1{\tau_n(\chi)}
\sum_{a\bmod n}\chi(a)B_{n,h}(a).
}
\tag{3.3}
\]

The additive zero frequency is not discarded: its contribution is identically zero because `chi(0)=0`.

For nonprincipal `chi`,

\[
\tau_n(\chi)\tau_n(\bar\chi)=\chi(-1)n.
\tag{3.4}
\]

With

\[
\varepsilon_{\bar\chi}=\tau_n(\bar\chi)/\sqrt n,
\]

this gives

\[
\boxed{
\frac{\tau_n(\bar\chi)}{\tau_n(\chi)}
=
\chi(-1)\varepsilon_{\bar\chi}^{\,2}.
}
\tag{3.5}
\]

Substituting (3.3) into (2.1), the sign is exact:

\[
\chi(-1)\chi(-N)\chi(h)\chi(a)=\chi(Nha).
\tag{3.6}
\]

Hence

\[
\mathcal L_n
=
\frac1{n-1}
\sum_h\sum_{a\in\mathbb F_n^\times}
B_{n,h}(a)
\sum_{\chi\ne\chi_0}
\varepsilon_{\bar\chi}^{\,2}\chi(Nha).
\tag{3.7}
\]

**Classification:** new proved exact transform.

---

## 4. Squared root-number projector

### Lemma
For prime `n` and `t in F_n^*`,

\[
\boxed{
\sum_{\chi\ne\chi_0}
\varepsilon_{\bar\chi}^{\,2}\chi(t)
=
\frac{n-1}{n}S(1,t;n)-\frac1n.
}
\tag{4.1}
\]

### Proof
Including the principal character and opening both Gauss sums,

\[
\begin{aligned}
\sum_{\chi\bmod n}\varepsilon_{\bar\chi}^{\,2}\chi(t)
&=
\frac1n
\sum_{x,y\in\mathbb F_n^\times}e_n(x+y)
\sum_\chi\chi(t)\bar\chi(xy)\\
&=
\frac{n-1}{n}
\sum_{x\in\mathbb F_n^\times}e_n(x+t\bar x)\\
&=
\frac{n-1}{n}S(1,t;n).
\end{aligned}
\tag{4.2}
\]

For `chi_0`, `tau(chi_0)=-1`, so its normalized square contributes `1/n`. Subtracting it proves (4.1). ∎

Combining (3.7) and (4.1) proves (0.1), since for unit `Na`,

\[
S(1,Nha;n)=S(Na,h;n).
\tag{4.3}
\]

The centering is exact. Indeed

\[
\sum_{t\in\mathbb F_n^\times}S(1,t;n)=1,
\]

so

\[
\boxed{
\sum_{t\in\mathbb F_n^\times}
\left(S(1,t;n)-\frac1{n-1}\right)=0.
}
\tag{4.4}
\]

`CHECKER.py` verifies (4.1), (4.4), and the entire transform (2.1) -> (0.1) for small primes and random complex coefficients. The full transform was checked in 84 random cases with maximum numerical discrepancy below `4e-14`. These checks are diagnostic only.

**Classification:** new proved exact lemma/theorem.

---

## 5. Why this escapes G726's CRT no-go

G726 first reassembles each hard-prime root-number packet to a centered reciprocal additive phase. CRT then has only linear additive variables available, so complete summation gives Ramanujan sums.

G779 instead retains one Gauss factor and uses the physical denominator to create a second Gauss transform. The quotient

\[
\tau(\bar\chi)/\tau(\chi)
\]

becomes `epsilon_bar^2`. Opening the square creates two Gauss variables constrained by multiplicative orthogonality `xy=t`; eliminating one gives `x+t bar x`. That is precisely the Kloosterman inverse variable which CRT tensorization could not produce.

Thus G726 remains correct for its chronology, while G779 supplies a distinct exact lift.

---

## 6. Full Fourier width and coefficient mismatch

Because `q~Q0<n`, the legal `q` are distinct modulo `n`. Orthogonality gives the exact Parseval identity (0.3). The transform is therefore a change of basis, not an `ell^2` saving.

A smooth interval of length `Q0` would suggest reciprocal scale `n/Q0~H`, but the physical coefficient is sparse semiprime/one-count data. G779 does **not** claim that its exact Fourier transform is supported on only `H` frequencies. The safe statement is the full-width identity (0.3).

The physical transform is also generally a joint matrix `B_{n,h}(a)`. Blomer–Pascadi's printed fixed-modulus bilinear forms take separated external sequences. To make the no-go below maximally favorable, G779 grants rank-one separation for free. The conclusion still fails to improve `J=7`.

---

## 7. Literal Blomer–Pascadi local interface

The primary source read directly was Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, local TeX SHA-256

`77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`.

The source treats fixed-modulus forms

\[
\sum_{m,r}\alpha_m\beta_r S(A m,r;c).
\tag{7.1}
\]

Equation (0.1) has exactly `S(Na,h;n)`, with fixed modulus `n` and unit multiplier `N mod n`. Therefore **the kernel mismatch of G726 is repaired literally**.

The most useful unbalanced printed theorem is `polyaV`:

\[
\sum_{m,r}\alpha_m\beta_r S(A m,r;n)
\ll
\|\alpha\|\|\beta\|n^{1+o(1)}
\left(
\frac{(MR)^{1/2}}{n^{3/4}}
+rac{R^{1/2}}{n^{1/2}}
+rac{M^{1/2}}{n^{1/4}}
\right).
\tag{7.2}
\]

The balanced theorem, prime/square-free fourth-moment theorem, uniform general theorem, trivial bound and large-size remark were also audited directly; see `SOURCE_AUDIT.md`.

---

## 8. Sharp restoration ledger

Write

\[
H=n^\eta,
\qquad
\eta=1-\frac1{2\beta}.
\tag{8.1}
\]

Across the U1 strip,

\[
\boxed{\frac19<\eta<\frac17.}
\tag{8.2}
\]

Split the full Fourier variable `a mod n` into blocks of length

\[
A=n^\theta,\qquad 0\le\theta\le1.
\]

The number of blocks is `n^{1-theta+o(1)}`. Even under ideal orthogonality, positive Cauchy restoration costs

\[
\boxed{n^{(1-\theta)/2+o(1)}.}
\tag{8.3}
\]

Apply (7.2) with `M=H=n^eta`, `R=A=n^theta`. The three source factors have exponents

\[
E_1=\frac{\eta+\theta}{2}-\frac34,
\quad
E_2=\frac\theta2-\frac12,
\quad
E_3=\frac\eta2-\frac14.
\tag{8.4}
\]

Because `eta<1/2`, `E1<E2`. The crossover `E2=E3` occurs at

\[
\theta=\eta+\frac12.
\]

Thus the best per-block saving is

\[
s(\theta)=
\begin{cases}
\frac14-\frac\eta2,&\theta\le\eta+\frac12,\\[4pt]
\frac{1-\theta}{2},&\theta\ge\eta+\frac12.
\end{cases}
\tag{8.5}
\]

For the first range,

\[
s(\theta)-\frac{1-\theta}{2}
=
\frac{\theta-\eta-1/2}{2}\le0,
\tag{8.6}
\]

and for the second,

\[
\boxed{s(\theta)-\frac{1-\theta}{2}=0.}
\tag{8.7}
\]

So **no power block length leaves a net fixed power** after full Fourier restoration.

A physical checkpoint is block length `A=Q0=P/H=n^{1-eta}`. There are `H=n^eta` blocks. The theorem saves exactly `n^{-eta/2}` and Cauchy costs exactly `n^{eta/2}`: perfect cancellation.

Square-root blocks are worse: the headline `n^{-1/32}` gain is overwhelmed by the `n^{1/4}` square-root block count.

**Classification:** proved theorem-interface exponent ledger from the primary-source inequality.

---

## 9. Stronger/specialized BP formulas do not evade restoration

Because `n` is prime, G779 also tested the source's prime/square-free fourth-moment theorem.

If the Fourier block `n^theta` is the theorem's second variable, the explicit `R^2/n^2` term inside its `F` already implies

\[
F^{1/4}\ge n^{-(1-\theta)/8},
\]

so the saving is at most `(1-theta)/8`, below restoration `(1-theta)/2`.

If the variables are swapped, the source's square-free term

\[
\frac{(M+R)MR}{n^2}
\]

with Fourier length `M=n^theta` and physical length `R=n^eta` also loses. For `theta>=eta` it forces, whenever nontrivial,

\[
\text{saving}
\le
\frac{2-2\theta-\eta}{4}
=
\frac{1-\theta}{2}-\frac\eta4
<
\frac{1-\theta}{2}.
\tag{9.1}
\]

For `theta<eta`, the same term has exponent `theta+2eta-2`, hence

\[
\text{saving}
\le
\frac{2-\theta-2\eta}{4},
\]

and subtracting restoration `(1-theta)/2` gives `(theta-2eta)/4<0`. Thus both orientations and all block exponents are covered.

The uniform general theorem contains

\[
\frac{M^{1/15}+R^{1/15}}{n^{1/15}},
\]

so its saving is at most

\[
\frac{1-\max(\eta,\theta)}{15},
\]

again below full restoration. The balanced and trivial complements do not improve this geometry.

`CHECKER.py` samples the complete beta strip and all power block lengths using the exact printed formulas. The maximum net power after restoration is `0.000e+00` for `polyaV`, the prime fourth-moment theorem and the uniform general theorem.

Hence

\[
\boxed{
\text{no audited printed BP 2026 fixed-modulus bound leaves a net fixed power in this blockwise architecture.}
}
\tag{9.2}
\]

The source losses are `n^{o(1)}`. At an exact power frontier they cannot be promoted to a certified fixed `L^{-sigma}`. So `J=7` remains open.

---

## 10. Zero and local-main frequencies

### Additive zero frequency
`a=0` is absent exactly in (3.3) because `chi(0)=0`. The manufactured Kloosterman argument is therefore nonzero on the entire nonprincipal packet.

### Principal hard-prime mode
The `-1/(n-1)` in (0.1) is the exact principal-character mean subtraction, and the centered kernel has zero mean by (4.4).

### Stage-A affine main
This hard-prime centering does not remove the low-prime arithmetic main. Frozen G726 proves, for fixed low `d<n`,

\[
c_d(c_0n)=c_d(c_0),
\tag{10.1}
\]

so the affine singular-series correction is coherent in the hard-prime variable. The Stage-A obligation

\[
\sum_{c_0}(\mathfrak A_{\mathcal P}(c_0)-1)X_{c_0}
\tag{10.2}
\]

survives G779. No bound for `X_c` is proved here.

### Stage-B same arc
G723's binding same-arc sector is a singular-series-centered endpoint variance. G779 shows that before the later positive norm the one-copy fluctuation has a Kloosterman representation, but the whole-Fourier restoration consumes the present fixed-modulus gain. Thus the same-arc endpoint is not deleted.

---

## 11. New successor theorem

The shortest useful target is no longer “find a Kloosterman inverse.” It is now:

> **Full-vector U1 Kloosterman covariance theorem.** With fixed adversarial target and the exact prescribed-window physical coefficient, bound coherently
> \[
> \sum_{n\asymp P}^{\rm prime}\frac1n
> \sum_{h}\sum_{a\in\mathbb F_n^\times}
> B_{n,h}(a)
> \left(S(Na,h;n)-\frac1{n-1}\right)
> \]
> while preserving cross-`a`, cross-`h` and preferably cross-`n` cancellation, and after all restoration save `L^{-sigma}` for some fixed `sigma>0` over the Route335 `J=7` scale.

Equivalent stronger possibilities include:

- prove the physical matrices `B_{n,h}(a)` have only `L^{O(1)}` effective rank and use a theorem acting on the whole `a` range without polynomial block restoration;
- exploit semiprime structure to compress the additive Fourier vector by a second exact transform;
- prove a joint Stage-A main-plus-fluctuation trace formula so the affine arithmetic main and complete-Kloosterman fluctuation cancel before positivity.

Generic coefficient-blind completion is unlikely to suffice because G722's `HQ0=P` geometry is exactly conductor-critical.

---

## 12. Claim ledger

| Claim | Status |
|---|---|
| G726 CRT tensor gives only additive/Ramanujan kernels | **frozen input** |
| denominator additive dualization (3.3) | **NEW PROVED exact** |
| Gauss ratio becomes `chi(-1) epsilon_bar^2` | **PROVED exact** |
| epsilon-squared projector (4.1) | **NEW PROVED lemma** |
| exact centered complete-Kloosterman representation (0.1) | **NEW PROVED theorem** |
| Kloosterman arguments are nonzero | **PROVED** |
| centered kernel has zero unit mean | **PROVED** |
| local kernel literally matches BP fixed-modulus form | **PRIMARY-SOURCE PASS** |
| physical `(a,h)` coefficient is already rank one | **NO / not proved** |
| Fourier transform is supported on only `H` frequencies | **NO / not claimed** |
| full-width Parseval (0.3) | **PROVED** |
| BP `polyaV` leaves a strict power after block restoration | **NO; sharp net <=0** |
| BP prime fourth-moment theorem evades wall | **NO** |
| BP uniform general theorem evades wall | **NO** |
| principal hard-prime centering removes affine singular series | **NO** |
| Stage-A `X_c` bound | **OPEN** |
| Stage-B same-arc deletion | **OPEN** |
| prescribed `J=7` deletion | **OPEN** |
| U1 equality | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 13. Provenance

```text
FAF74F75A923219FAF7F1260F129C839594FDE7690D31E37FE98DBA6C46B0CAA  tasks/G779.md
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
D6D3512DB4B8EEE38A91C421B6BA19D92FBE327687A1EDAF0E4A7BFEFAAC376E  outputs/G673/RESULT.md
DD974FD7DD98B652CE62769D7A4B104FEBECECCB9EE7AC1EA096161FA2BE0AC7  outputs/G722/RESULT.md
A23DBAEFD5950B696369FDA18EB0B5249877D0A4EED8A3D7369C4027FB44E111  outputs/G723/RESULT.md
D6E580979688C8519B58C885D506831DDEF7360000A442F7ED4EE6C46C1E1E83  outputs/G726/RESULT.md
3FF988FFA98BF1AAD33DF3AE9681FD67F508C527C6BFDC4E32DCAAC5D4B3461E  outputs/G742/RESULT.md
77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400  literature/blomer_pascadi_2607.24311/main.tex
A51045E4D096EE7CD0F1962EB257A3A414AD48756FD6515A920EA41C5A619BC5  outputs/G779/CHECKER.py
```

No target averaging. No Lean/lake. No push. The exact transform remains linear until the explicit negative block-restoration audit; no physical sign is credited twice.

---

## Bottom line

G779 answers the algebraic part of the task positively:

\[
\boxed{
\mathcal L_n
=
\frac1n
\sum_{h,a\ne0}B_{n,h}(a)
\left(S(Na,h;n)-\frac1{n-1}\right).
}
\]

The inverse-bearing complete Kloosterman kernel is now exact, not a near-match.

The remaining wall is equally explicit: the new coefficient is a whole conductor-width, generally joint Fourier vector, and the audited scalar fixed-modulus Blomer–Pascadi bounds spend all their power gain when that vector is restored. Stage A's affine local main also survives.

\[
\boxed{
\textbf{New exact kernel: YES. Current closure: NO. Goldbach remains OPEN.}
}
\]
