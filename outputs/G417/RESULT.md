# G417 RESULT — blind hostile duplicate confirms the later-U1 Fouvry--Shparlinski Lemma-2.7 map

Date: 2026-08-30
Durable child: `goldbach-g417-260830`

## Verdict

**POSITIVE HOSTILE DUPLICATE / PROMOTION CERTIFICATE WITH STRICT SCOPE. Goldbach remains OPEN.**

G417 independently derived the complete later-U1 Lemma-2.7 attachment **before reading G405 or Route172**. The blind derivation was frozen read-only as `PROVISIONAL.md` with SHA-256

`142d3a250cd935b4398e166c4022b1ec263000eb93855e307cf8d88f3990dddc`

before the independence fence was lifted. After unblinding, G405 agrees on every theorem-facing exponent, crossover, collar, selector/frequency interface, numerator descent, and squarepart analytic exponent. No hostile counterexample or omitted family was found.

At the primitive squarefree Route125 root

\[
Q=N^{1/2},\qquad u=pr\asymp N^\beta,
\qquad P=N^\tau,\qquad R=N^{\beta-\tau},
\]

Fouvry--Shparlinski Lemma 2.7 gives, after restoring the exact Route125 smooth weights, the complete material nonzero-frequency family, the whole-u selector, and arbitrary numerator-gcd descent,

\[
\boxed{
\mathcal T_{U1}
\ll N^{o(1)}
\left(QPR^{1/2}+Q^{5/4}P^{1/2}R\right).
}
\tag{417.1}
\]

Hence the exact raw fixed-power window is

\[
\boxed{
2\beta-\frac34<\tau<1-\beta,
}
\tag{417.2}
\]

which is nonempty exactly for

\[
\boxed{\beta<\frac7{12}.}
\]

Intersecting (417.2) with the certified Route162 one-large/U1-type anatomy yields:

\[
\boxed{
\frac{13}{24}<\beta<\frac{11}{20}:
\quad b\le\tau<1-\beta
\text{ deleted, leaving }
1-\beta\le\tau\le d,
}
\tag{417.3}
\]

\[
\boxed{
\frac{11}{20}<\beta<\frac9{16}:
\quad b\le\tau<1-\beta
\text{ deleted, leaving }
1-\beta\le\tau\le\beta,
}
\tag{417.4}
\]

and

\[
\boxed{
\frac9{16}<\beta<\frac7{12}:
\quad
2\beta-\frac34<\tau<1-\beta
\text{ deleted, leaving }
[b,2\beta-3/4]\cup[1-\beta,\beta].
}
\tag{417.5}
\]

Here

\[
b=\frac32-2\beta,
\qquad d=6\beta-\frac{11}{4}.
\]

The formula (417.5) applies to the U1 shape on both sides of `beta=4/7`; it makes no M1/M2 claim.

The remaining two U1 collars are genuinely different theorem deficits:

- the **lower collar** is only a failure of the second FS term; its limiting worst N-exponent deficit is `1/24`, and a uniform residual target `R^{-1/6-\varepsilon}` is sufficient;
- the **upper collar** is only a failure of the first FS term; its limiting worst N-exponent deficit is `1/12`, and a uniform prime-side target `P^{-1/7-\varepsilon}` is sufficient.

A residual-only gain cannot uniformly close the upper collar, because for every `beta>11/20` Route162 allows the genuine atom

\[
\boxed{r=1,\qquad \tau=\beta.}
\]

At that atom `R=1`, while the first FS term still exceeds the target by exponent `beta-1/2`.

G417 also independently confirms the analytic squarepart attachment. If

\[
m=s^2v,\qquad v=pr,
\qquad S=N^\nu,
\qquad R=N^{\beta-2\nu-\tau},
\]

then

\[
\boxed{
\mathcal T_{\nu}
\ll N^{o(1)}
\left(SQPR^{1/2}+SQ^{5/4}P^{1/2}R\right),
}
\tag{417.6}
\]

with exact analytic window

\[
\boxed{
2\beta-2\nu-\frac34<\tau<1-\beta,
}
\tag{417.7}
\]

intersected with the physical condition `0<tau<beta-2nu`. This is **not** a squarepart survivor classification; the primitive Route162 U1 anatomy may not be transplanted to squarepart layers without a separate proof.

Thus G417 supplies the independent hostile gate Route172 requested for G405's later-U1 candidate. Parent promotion may treat the later-U1 Lemma-2.7 attachment as independently confirmed, while retaining the lower/upper collars, the M1/M2/T0 obstructions, and the statement **Goldbach OPEN**.

---

## 1. Independence and primary-source audit

The blind reading set was restricted exactly as required by `tasks/G417.md`:

- `00_RESEARCH_PROTOCOL.md`;
- certified Routes153, 156, 158, 162, 170;
- G381;
- the primary Fouvry--Shparlinski 2011 paper.

Before `PROVISIONAL.md` was frozen, G417 did **not** read `outputs/G405/*`, Route172, or any G405-derived synthesis.

The primary paper was visually inspected at printed pp.294--296. G417 preserved child-owned page renders:

- `fs2011_p294.png`;
- `fs2011_p295.png`;
- `fs2011_p296.png`.

Primary source:

Étienne Fouvry and Igor E. Shparlinski, **“On a ternary quadratic form over primes,”** *Acta Arithmetica* 150.3 (2011), 285--314, DOI `10.4064/aa150-3-5`.

Printed pp.294--295 define

\[
\mathfrak S(a,q,\boldsymbol\gamma,L,M,(M_\ell))
=\sum_{1\le\ell\le L\atop(\ell,q)=1}
\left|
\sum_{1\le m\le M_\ell\atop(m,q)=1}
\gamma_m e_q(a\overline{\ell m})
\right|,
\tag{417.8}
\]

where

- `(a,q)=1`;
- `L,M` are positive integers;
- `1<=M_l<=M` may vary with the outer row;
- `gamma_m` is one arbitrary fixed finite complex sequence.

Lemma 2.7, printed p.296, assumes

\[
L,M\le q
\]

and gives

\[
\boxed{
\mathfrak S
\ll_\varepsilon
\|\boldsymbol\gamma\|_\infty q^\varepsilon
\left(LM^{1/2}+q^{1/4}L^{1/2}M\right).
}
\tag{417.9}
\]

It is pointwise in an arbitrary integer modulus `q`; it does not average the Goldbach target.

---

## 2. Exact whole-u selector form

Let

\[
\kappa:=\mu*\mu.
\]

The squarefree Route125 lifted box before selecting a prime divisor has exact coefficient form

\[
-\sum_{qb+uf=N}
\mu(q)\kappa(u)
\frac{\log b\log f}{\log(uf)}W(q,b,u,f).
\tag{417.10}
\]

Let `G` be a deterministic union of prime dyadic cells on which Lemma 2.7 is power-saving with a fixed margin. For squarefree `u`, Route158's exact equal-weight selector is

\[
\kappa(u)1_{\Omega_G(u)>0}
=-2\sum_{p\mid u,\ p\in G}
\frac{\kappa(u/p)}{\Omega_G(u)}.
\tag{417.11}
\]

Writing `u=pr`, the theorem-facing residual sequence is

\[
\boxed{
\gamma_r
=\mu^2(r)
\frac{\kappa(r)}{1+\Omega_G(r)}1_{r\asymp R},
}
\tag{417.12}
\]

with

\[
\|\gamma\|_\infty\le N^{o(1)}.
\]

It is independent of `p,q,j,N`.

On the actual Route162 U1-type survivors, the upper prime is unique and all residual prime factors lie below the U1 lower edge. Therefore if `G` consists only of covered upper-prime cells,

\[
\Omega_G(r)=0
\]

and the selected upper prime has selector weight exactly `1`. Thus the new estimate deletes the **whole U1 fiber**, not merely one favorable tag, and there is no `omega(u)` multiplicity loss.

The exact squarefree reindexing has `p\nmid r`. Removing this moving condition before the FS theorem introduces an artificial diagonal bounded by

\[
\boxed{
Q R N^{o(1)}
=N^{1/2+\beta-\tau+o(1)}.
}
\tag{417.13}
\]

The raw Lemma-2.7 lower inequality is stronger than the diagonal-saving condition, so the diagonal is harmless on every covered cell.

---

## 3. Exact Route125 smooth weights and full frequency family

For fixed `(q,p,r)`, the congruence is

\[
f\equiv N\overline{pr}\pmod q.
\]

After substituting

\[
b=(N-prf)/q,
\]

let `Phi_{q,p,r}(f)` denote the complete smooth Route125 amplitude, including all cutoffs and the exact factor

\[
\frac{\log b\log f}{\log(prf)}.
\]

Poisson summation gives

\[
\frac1q\sum_{j\in\mathbb Z}
\widehat\Phi_{q,p,r}(j/q)
 e_q(Nj\overline{pr}).
\tag{417.14}
\]

The dangerous issue is that the Fourier weight depends on `q,p,r,j,N`. G381's certified bounded-variation argument applies literally to Lemma 2.7 because (417.9) uses the same double sum and the same source-permitted variable cutoffs `M_l`.

For fixed `(q,p,j)`, the normalized Fourier weight is a bounded-variation function of `r` with polylogarithmic norm. Abel summation converts it to a maximal partial sum in `r`; the maximizing endpoint is encoded by the source's `M_l`. The fixed arithmetic sequence remains (417.12).

Only after the inner signed absolute value is formed may the outer prime set be enlarged to all integers in the dyadic cell. This is an inequality and introduces no prime-power arithmetic identity.

On the central/macroscopic Route125 share,

\[
F=N^{1-\beta+o(1)},
\qquad
H=Q/F=N^{\beta-1/2+o(1)}.
\tag{417.15}
\]

The Poisson prefactor is `F/Q=H^{-1}`. Restoring

\[
1\le|j|\le HN^\eta
\]

therefore costs only `N^eta`, while the farther Fourier tail is arbitrary-power small by repeated integration by parts. Positive and negative `j` cost only a constant factor.

The zero mode is not a Lemma-2.7 input and is outside this theorem attachment.

---

## 4. Exact raw power window

Put

\[
P=N^\tau,
\qquad R=N^{\beta-\tau},
\qquad Q=N^{1/2}.
\]

Apply Lemma 2.7 with `L=P`, `M=R`. Summing the pointwise estimate over `q\asymp Q`, then restoring the full material-frequency family and Poisson prefactor, gives (417.1).

The two N-exponents are

\[
\boxed{
E_1=\frac12+\frac\beta2+\frac\tau2,
}
\tag{417.16}
\]

\[
\boxed{
E_2=\frac58+\beta-\frac\tau2.
}
\tag{417.17}
\]

Hence

\[
E_1<1
\iff
\tau<1-\beta,
\]

and

\[
E_2<1
\iff
\tau>2\beta-\frac34.
\]

This proves the raw window (417.2).

The exact interior power margins are

\[
\boxed{
\Delta_1=\frac{1-\beta-\tau}{2},
\qquad
\Delta_2=\frac{\tau-(2\beta-3/4)}2.
}
\tag{417.18}
\]

The window is nonempty iff

\[
2\beta-\frac34<1-\beta,
\]

i.e.

\[
\beta<\frac7{12}.
\]

### Literal source lengths

Lemma 2.7 requires `P,R<=q`. In the raw window,

\[
\tau<1-\beta<\frac12,
\]

so `P<Q`; and

\[
\beta-\tau<\frac34-\beta<\frac12,
\]

so `R<Q`. Thus the source lengths introduce no extra primitive-root boundary.

---

## 5. Complete U1 intersection and collar geometry

Define

\[
\ell:=2\beta-\frac34,
\qquad h:=1-\beta,
\]

with Route162

\[
b:=\frac32-2\beta,
\qquad d:=6\beta-\frac{11}{4}.
\]

The exact comparison identities are

\[
\ell-b=4\beta-\frac94,
\tag{417.19}
\]

\[
d-h=7\beta-\frac{15}{4},
\tag{417.20}
\]

\[
d=\beta
\iff
\beta=\frac{11}{20},
\tag{417.21}
\]

and

\[
\ell=h
\iff
\beta=\frac7{12}.
\tag{417.22}
\]

### A. `13/24<beta<11/20`

Route162's one-non-tiny/U1-type interval is

\[
b\le\tau\le d.
\]

The ordering is

\[
\ell<b<h<d.
\]

Therefore the surviving upper collar is

\[
\boxed{h\le\tau\le d}
\tag{417.23}
\]

with width

\[
\boxed{7\beta-\frac{15}{4}.}
\tag{417.24}
\]

In residual exponent

\[
\rho=\beta-\tau,
\]

this collar is

\[
\boxed{
\frac{11}{4}-5\beta
\le\rho\le
2\beta-1.
}
\tag{417.25}
\]

There is no lower open collar.

### B. `11/20<beta<9/16`

The U1-type interval is

\[
b\le\tau\le\beta,
\]

with

\[
\ell<b<h<\beta.
\]

The sole surviving collar is

\[
\boxed{h\le\tau\le\beta}
\tag{417.26}
\]

with width

\[
\boxed{2\beta-1}
\tag{417.27}
\]

and residual range

\[
\boxed{0\le\rho\le2\beta-1.}
\tag{417.28}
\]

The endpoint `rho=0` is the genuine fiber `r=1`.

### C. `9/16<beta<4/7`

Now

\[
b<\ell<h<\beta.
\]

The lower and upper survivors are

\[
\boxed{b\le\tau\le\ell}
\tag{417.29L}
\]

and

\[
\boxed{h\le\tau\le\beta.}
\tag{417.29U}
\]

Their widths are

\[
\boxed{4\beta-\frac94}
\tag{417.30L}
\]

and

\[
\boxed{2\beta-1.}
\tag{417.30U}
\]

The lower collar has residual range

\[
\boxed{
\frac34-\beta
\le\rho\le
3\beta-\frac32.
}
\tag{417.31}
\]

### D. `4/7<beta<7/12`

Route162's literal U1 interval remains `b<=tau<=beta`; the same two collar formulas (417.29)--(417.31) apply. The `4/7` breakpoint changes the coexistence of M1/M2 but does not change the U1-vs-FS27 algebra.

At `beta=7/12`,

\[
\ell=h=\frac5{12},
\]

so the strict Lemma-2.7 window collapses.

---

## 6. Exact missing gains on the two collars

### Lower collar

Only the second FS term fails. Its exact excess is

\[
\boxed{
E_2-1
=\frac{\ell-\tau}{2}.
}
\tag{417.32}
\]

Therefore the weakest pointwise extra fixed-power factor is

\[
N^{-(\ell-\tau)/2-\varepsilon}.
\]

The worst point on the lower collar is `tau=b`, where

\[
\boxed{
\Delta_{L,\max}
=2\beta-\frac98.
}
\tag{417.33}
\]

This tends to

\[
\boxed{\frac1{24}}
\]

as `beta->7/12-`.

If the gain is specifically residual-powered,

\[
R^{-\sigma},
\]

the exact condition is

\[
\sigma>
\frac{\ell-\tau}{2(\beta-\tau)}.
\tag{417.34}
\]

The supremum of the right side over the lower collars is `1/6`, attained in the limiting geometry `beta->7/12`, `tau=b`. Hence

\[
\boxed{R^{-1/6-\varepsilon}}
\]

is a clean uniform sufficient lower-collar target.

### Upper collar

Only the first FS term fails. Its exact excess is

\[
\boxed{
E_1-1
=\frac{\tau-h}{2}.
}
\tag{417.35}
\]

The weakest pointwise extra fixed-power factor is therefore

\[
N^{-(\tau-h)/2-\varepsilon}.
\]

For `13/24<beta<11/20`, the worst upper point is `tau=d`, requiring

\[
\boxed{
\frac12\left(7\beta-\frac{15}{4}\right).
}
\tag{417.36}
\]

For `11/20<beta<7/12`, the worst point is `tau=beta`, requiring

\[
\boxed{\beta-\frac12,}
\tag{417.37}
\]

which tends to

\[
\boxed{\frac1{12}}
\]

at the top endpoint.

If the gain is prime-powered,

\[
P^{-\sigma},
\]

then the local condition is

\[
\sigma>
\frac{\tau-h}{2\tau}.
\tag{417.38}
\]

The supremum is `1/7` in the limiting geometry `beta=tau=7/12`. Hence

\[
\boxed{P^{-1/7-\varepsilon}}
\]

is a uniform sufficient upper-collar target.

At a raw theorem equality line the fixed-power excess is zero, but bare Lemma 2.7 still gives only `N^{1+o(1)}`. A separate logarithmic or stronger saving is required to reach `o(N/log N)` exactly on such a transition line.

---

## 7. Residual-only upper-collar obstruction

Suppose one tries to improve the first FS term solely by

\[
R^{-\sigma}=N^{-\sigma(\beta-\tau)}.
\]

The local upper-collar requirement is

\[
\boxed{
\sigma>
\frac{\tau-(1-\beta)}{2(\beta-\tau)}.
}
\tag{417.39}
\]

For `13/24<beta<11/20`, the worst required sigma is

\[
\boxed{
\frac{7\beta-15/4}{2(11/4-5\beta)},
}
\tag{417.40}
\]

which diverges as `beta->11/20-`.

For every `beta>11/20`, the upper collar contains

\[
\tau=\beta,
\qquad r=1,
\qquad R=1.
\]

At this atom every residual-size factor is exactly `1`, whereas

\[
E_1(\beta,\beta)=\frac12+\beta>1.
\]

Thus residual-only cancellation cannot uniformly solve the later U1 upper collar. A successful uniform theorem must gain on the prime/modulus/phase structure or isolate the residual-free atom separately.

This is a genuine structural obstruction, not merely a weakness of a particular residual estimate.

---

## 8. Arbitrary numerator descent

For a nonzero material frequency let

\[
K_j=Nj
\]

(up to sign), and set

\[
d=(K_j,q),
\qquad q=dq',
\qquad K_j=dK'_j.
\]

Since `(pr,q)=1`,

\[
\boxed{
e_q(K_j\overline{pr})
=e_{q'}(K'_j\overline{pr}),
\qquad (K'_j,q')=1.}
\tag{417.41}
\]

For fixed `j`, every exact d is a divisor of `K_j`, so only `N^{o(1)}` d-layers occur.

### Good descended layers

If

\[
P,R\le q',
\]

apply Lemma 2.7 at modulus scale `Q/d`. Summing the restricted descended-modulus family yields

\[
\boxed{
\frac1d QPR^{1/2}
+rac1{d^{5/4}}Q^{5/4}P^{1/2}R.
}
\tag{417.42}
\]

Thus positive descent improves both theorem terms. The original Route125 Fourier prefactor and frequency family remain those of the original `q=dq'` Poisson formula; they are not illegally rescaled to q'.

### Source-bad descended layers

If

\[
q'<X:=\max(P,R),
\]

do not force the source theorem. On an exact d-layer the number of q' values is at most `X`; direct absolute summation gives

\[
\boxed{
T_{\rm bad}\ll PR\max(P,R)N^{o(1)}.
}
\tag{417.43}
\]

Its two possible exponents are

\[
\beta+\tau
\]

and

\[
2\beta-\tau.
\]

The raw upper inequality gives `beta+tau<1`, while the raw lower inequality gives

\[
2\beta-\tau<\frac34.
\]

Hence every source-bad descended layer is already power-saving. Arbitrary numerator-gcd descent does not shrink the Lemma-2.7 window.

This independently confirms the G405/Route156 descent ledger.

---

## 9. Independent squarepart attachment

The squarepart result is an analytic theorem attachment, not an anatomy transplant.

The local coefficients of

\[
\kappa=\mu*\mu
\]

are

\[
\kappa(p)=-2,
\qquad
\kappa(p^2)=1,
\qquad
\kappa(p^e)=0\quad(e\ge3).
\]

Therefore every nonzero physical coefficient has a unique decomposition

\[
\boxed{
m=s^2v,\qquad s,v\text{ squarefree},\quad(s,v)=1,}
\tag{417.44}
\]

and

\[
\boxed{\kappa(m)=\kappa(v).}
\tag{417.45}
\]

Put

\[
S=N^\nu,
\qquad v=pr,
\qquad P=N^\tau,
\qquad R=N^\rho,
\]

with

\[
\rho=\beta-2\nu-\tau,
\qquad 0\le\nu\le\frac\beta2.
\]

Work on a reciprocal-invertible squarepart cell `(s^2pr,q)=1`. For fixed s,

\[
e_q(K_j\overline{s^2pr})
=e_q(K_j\overline{s^2}\,\overline{pr}).
\tag{417.46}
\]

Multiplication of the numerator by the unit `overline{s^2}` does not change its gcd with q. Thus the numerator descent in Section 8 applies without alteration.

For each fixed s, the residual coefficient may include the fixed coprimality condition `(r,s)=1`; it remains one legal arbitrary FS sequence. The exact Route125 Fourier amplitude remains bounded-variation in r. Summing the squarepart family trivially costs `S=N^{nu+o(1)}`.

The complete FS terms are therefore (417.6). Their exponents simplify to

\[
\boxed{
E_{1,\nu}
=\frac12+\frac\beta2+\frac\tau2,
}
\tag{417.47}
\]

and

\[
\boxed{
E_{2,\nu}
=\frac58+\beta-\nu-\frac\tau2.
}
\tag{417.48}
\]

Thus the analytic squarepart window is (417.7), with physical feasibility

\[
0<\tau<\beta-2\nu.
\]

Equivalently the positive-power tagged cells satisfy

\[
\boxed{
\max\left(0,2\beta-2\nu-\frac34\right)
<\tau<
\min\left(\beta-2\nu,1-\beta\right).
}
\tag{417.49}
\]

Squareparts are neutral on the first FS term and improve the second term by exactly `nu` in its exponent, or equivalently shift its lower tau-line downward by `2nu`.

### Literal source lengths

The upper line gives `P<Q`. The lower line gives

\[
\rho<\frac34-\beta<\frac12,
\]

so `R<Q`. No additional source boundary is hidden.

### Artificial p|r diagonal

Removing the moving squarefree condition `p\nmid r` costs

\[
\boxed{
SQR=N^{1/2+\beta-\nu-\tau+o(1)}.
}
\tag{417.50}
\]

The raw lower line is stronger than the diagonal-saving threshold because

\[
\left(2\beta-2\nu-\frac34\right)
-\left(\beta-\nu-\frac12\right)
=\beta-\nu-\frac14>0
\]

for `nu<=beta/2`, `beta>1/2`.

### Source-bad descended squarepart layers

A direct bound gives

\[
\boxed{
S PR\max(P,R)N^{o(1)}.
}
\tag{417.51}
\]

The P-side exponent is `<1-nu` by the upper raw line; the R-side exponent is `<3/4-nu` by the lower raw line. Hence descent again causes no power gap.

### Squarepart selector guardrail

The theorem-good selector is applied to prime divisors of the **squarefree kernel v**, not to squared primes in s. For fixed s, a legal residual coefficient is

\[
\boxed{
\mu^2(r)1_{(r,s)=1}
\frac{\kappa(r)}{1+\Omega_G(r)}.
}
\tag{417.52}
\]

Thus the analytic theorem deletes squarepart cells whose squarefree kernel contains a theorem-good prime.

It does **not** prove that squarepart survivors obey the primitive Route162 U1 interval, nor that primitive T0/U1/M1/M2 labels transfer unchanged. Squared primes consume `2nu` of the physical exponent and are outside the same squarefree selector. A separate `(beta,nu)` anatomy theorem is necessary.

---

## 10. Post-unblinding comparison with G405 and Route172

Only after the blind `PROVISIONAL.md` was frozen did G417 read G405 and Route172.

### G405

G405 agrees exactly with G417 on:

- the primary Lemma-2.7 interface;
- raw window (417.2);
- all later-U1 intersections and the `9/16`, `7/12` crossings;
- upper/lower collar widths and residual ranges;
- whole-U1 selector promotion;
- G381 bounded-variation restoration of the exact Route125 amplitude;
- complete material-frequency restoration;
- arbitrary numerator descent;
- squarepart exponents/window and the no-anatomy-transplant guardrail;
- residual-only failure on the upper collar.

G405 additionally records the normalized sufficient targets `R^{-1/6-epsilon}` on the lower FS term and `P^{-1/7-epsilon}` on the upper FS term. G417 independently added exact rational checks after unblinding and confirmed both constants.

There is no substantive disagreement.

### Route172

Route172 lists G405 as a candidate whole-U1 attachment awaiting a blind hostile duplicate. G417 is that duplicate. Within the exact stated scope, the candidate survives.

This supports parent promotion of the later-U1 Lemma-2.7 theorem map. It does **not** close:

- the U1 lower collar after `9/16`;
- the U1 upper collar;
- T0 outside already-certified ranges;
- M1 or M2;
- nonreduced original physical-modulus anatomy outside the attached interface;
- complete H5;
- Goldbach.

---

## 11. Exact checker

`outputs/G417/CHECKER.py` is a dependency-free exact/rational guardrail. It verifies:

- `kappa=mu*mu` squarepart decomposition through finite ranges;
- the raw Lemma-2.7 exponent window;
- exact breakpoints `11/20`, `9/16`, `4/7`, `7/12` and all stated interval orderings;
- collar widths and pointwise exponent deficits;
- limiting deficits `1/24` and `1/12`;
- normalized sufficient gains `R^{-1/6}` and `P^{-1/7}`;
- the U1 uniqueness inequality `2b>beta`;
- exact modular numerator descent on finite moduli;
- squarepart exponents, source-length implications, artificial diagonal saving, and source-bad descent bounds.

The final rerun reports:

`PASS: G417 FS27 raw/U1 collars, gain formulas, numerator descent, and squarepart attachment`

This checker is an algebraic guardrail, not evidence for the infinite analytic theorem beyond the cited primary source.

---

## 12. Classification and bottom line

| Claim | G417 status |
|---|---|
| Fouvry--Shparlinski Lemma 2.7 | **literature, primary visually checked** |
| raw window `2beta-3/4<tau<1-beta` | **proved_lemma** |
| later-U1 intersection through `beta<7/12` | **hostile-confirmed** |
| whole-U1 selector promotion | **hostile-confirmed** |
| exact Route125 smooth-weight/frequency restoration | **hostile-confirmed via certified G381 interface** |
| arbitrary numerator-gcd descent | **proved_lemma / hostile-confirmed** |
| lower/upper collar deficits | **proved_lemma** |
| uniform lower target `R^-1/6` | **exactly checked sufficient target** |
| uniform upper target `P^-1/7` | **exactly checked sufficient target** |
| residual-only upper closure | **refuted uniformly by `r=1`** |
| squarepart analytic attachment | **proved_lemma / hostile-confirmed** |
| primitive U1 anatomy transplanted to squareparts | **NOT CLAIMED** |
| complete H5 | **OPEN** |
| Goldbach conjecture | **OPEN** |

**Bottom line:** G405's later-U1 Lemma-2.7 candidate survives an independently frozen hostile duplicate. The theorem deletes the central portion of every later U1 band up to `beta<7/12`, but it leaves sharply quantified lower and upper collars. The upper collar contains a residual-free atom and therefore demands genuine prime/modulus-side cancellation. The squarepart theorem attachment is also valid analytically, but its survivor anatomy remains a separate problem.

**Goldbach remains OPEN.**
