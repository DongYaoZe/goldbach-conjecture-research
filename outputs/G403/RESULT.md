# G403 RESULT — blind hostile certification of the FS Lemma-2.7 one-medium deletion

Date: 2026-08-30  
Durable child: `goldbach-g403-260830`  
Logical session: `s_84655151ef2ac88868e26d4c`

## Verdict

**PASS. INDEPENDENT BLIND DUPLICATE CONFIRMS G396'S FS LEMMA-2.7 ATTACHMENT, WITH TWO SMALL SHARPENINGS. Goldbach remains OPEN.**

Before reading G396, G403 independently located Fouvry–Shparlinski 2011 Lemma 2.7, reconstructed its exact hypotheses, mapped it to the Route162 one-medium survivor, restored the complete modulus and Route125 frequency families, audited exact smooth weights, selector promotion, source lengths and nonprimitive descent, and froze the conclusion in `PROVISIONAL.md`.

Frozen blind provisional SHA-256:

`745d88f418f8e491441105128b7c2a9cc0a7d2503f0b101a331367fc7c52e717`.

Only after that freeze did G403 read G396. The independent conclusions agree on every central formula:

\[
\boxed{
\mathcal T_{p,r}
\ll N^{o(1)}
\left(QPR^{1/2}+Q^{5/4}P^{1/2}R\right),
\qquad Q=N^{1/2},
}
\]

with

\[
P=N^\tau,
\qquad
R=N^{\beta-\tau},
\]

and exact fixed-power window

\[
\boxed{2\beta-\frac34<\tau<1-\beta.}
\]

Intersecting this with the Route162 one-medium survivor

\[
\frac{15}{28}<\beta<\frac{13}{24},
\qquad
b:=\frac32-2\beta\le\tau\le c:=12\beta-6,
\]

gives the exact new breakpoint

\[
\boxed{\beta=\frac7{13}}.
\]

Therefore, with fixed theorem margins:

\[
\boxed{
\frac{15}{28}<\beta<\frac7{13}
\quad\Longrightarrow\quad
\text{the entire primitive-squarefree one-medium anatomy is deleted.}
}
\]

For

\[
\boxed{
\frac7{13}<\beta<\frac{13}{24},
}
\]

the theorem deletes

\[
b\lesssim\tau<1-\beta
\]

and leaves only

\[
\boxed{
1-\beta\lesssim\tau\lesssim12\beta-6.
}
\]

The remaining collar has width

\[
\boxed{13\beta-7}
\]

and residual exponent

\[
\boxed{
6-11\beta\lesssim\rho:=\beta-\tau\lesssim2\beta-1.
}
\]

At the upper limiting beta `13/24`, these approach width `1/24` and residual interval `[1/24,1/12]`.

This is a whole-`u` theorem only on the **primitive squarefree Route162 one-medium anatomy** after the Route158 equal-weight selector. It does not delete the all-tiny core, squarepart anatomy, or the surviving upper collar. Goldbach remains open.

---

## 1. Blind-freeze discipline

G403's task required a blind hostile duplicate.

Before `PROVISIONAL.md` was frozen, G403 read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G403.md`;
- Routes 153, 156, 158 and 162;
- G381;
- the primary Fouvry–Shparlinski 2011 paper.

It did **not** read before freeze:

- `outputs/G396/RESULT.md`;
- `outputs/G396/TRACE.md`;
- `synthesis/PARENT_ROUTE_165_wave9_live_obstruction_map.md`;
- any synthesis derived from G396.

The blind provisional was then frozen and its SHA-256 independently rechecked. Only afterward was G396 opened for comparison.

---

## 2. Primary source — exact Lemma 2.7

Primary source:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arithmetica **150** (2011), 285–314, DOI `10.4064/aa150-3-5`.

The source defines

\[
S(a,q,\gamma,L,M,(M_\ell))
=
\sum_{\substack{1\le\ell\le L\\(\ell,q)=1}}
\left|
\sum_{\substack{1\le m\le M_\ell\\(m,q)=1}}
\gamma_m e_q(a\overline{\ell m})
\right|,
\]

where:

1. `(a,q)=1` and `q>=1`;
2. `L,M` are positive integers;
3. the row cutoff may vary: `1<=M_ell<=M`;
4. `gamma=(gamma_m)_{m<=M}` is one arbitrary finite complex sequence.

**Lemma 2.7, printed p.296**, assumes additionally

\[
\boxed{L,M\le q}
\]

and gives, for every fixed `epsilon>0`,

\[
\boxed{
S(a,q,\gamma,L,M,(M_\ell))
\ll
\|\gamma\|_\infty q^\varepsilon
\left(LM^{1/2}+q^{1/4}L^{1/2}M\right).
}
\]

Important interface fact: this is an **individual-modulus theorem**. There is no hidden average over the Goldbach target, and the complete `q` family must be restored explicitly afterward.

---

## 3. Exact Route162 theorem map

Put

\[
Q=N^{1/2},
\qquad
P=N^\tau,
\qquad
R=N^{\rho},
\qquad
\rho=\beta-\tau,
\qquad
PR=N^{\beta+o(1)}.
\]

Take the medium prime in the outer reciprocal variable,

\[
L=P,
\]

and retain the **complete signed residual** as the arbitrary inner sequence,

\[
\boxed{
\gamma_r=\mu^2(r)\kappa(r)1_{r\asymp R},
\qquad
\kappa=\mu*\mu.
}
\]

On squarefree support,

\[
|\kappa(r)|=2^{\omega(r)}\le\tau(r)=N^{o(1)}.
\]

No opening of `kappa` and no termwise absolute value in `r` is needed.

For a primitive material frequency, the phase has the form

\[
e_q(K_j\overline{pr}),
\qquad
(K_j,q)=1,
\]

and Lemma 2.7 is uniform in the primitive numerator `K_j`; fixed adversarial `N` may be contained in it without target averaging.

---

## 4. Exact bounded-variation Route125 weight

The post-Poisson analytic amplitude depends on `(q,p,r,j,N)`, but this does not make the arithmetic residual coefficient depend on the outer prime.

G381's source-facing argument applies to Lemma 2.7 because it uses the same double-sum definition and the same variable row cutoffs `M_ell`.

For fixed `(q,p,j)`, normalize the exact smooth inner weight as `w_{q,p,j}(r)`. On a central/macroscopic Route125 cell,

\[
\|w_{q,p,j}\|_\infty+\operatorname{Var}_{r\asymp R}w_{q,p,j}
\ll(\log N)^C.
\]

Abel summation gives

\[
\left|
\sum_r\gamma_r w_{q,p,j}(r)e_q(K_j\overline{pr})
\right|
\ll
(\log N)^C
\max_T
\left|
\sum_{r\le T}\gamma_r e_q(K_j\overline{pr})
\right|.
\]

The maximizing `T` becomes exactly the source-permitted row cutoff `M_p`. Thus one fixed arithmetic sequence `gamma_r` remains inside Lemma 2.7.

After the inner signed absolute value is formed, the outer prime set may be enlarged to all integers `ell~P`; this is a one-sided inequality and does not introduce prime powers.

---

## 5. Restoring the complete q family

For one modulus and one material frequency, Lemma 2.7 gives

\[
PR^{1/2}+Q^{1/4}P^{1/2}R.
\]

The theorem itself does not average over `q`, so summing all `q~Q` gives

\[
\boxed{
QPR^{1/2}+Q^{5/4}P^{1/2}R.
}
\]

Substitute the power scales. The two physical exponents are

\[
\boxed{
E_1=\frac12+\frac\beta2+\frac\tau2,
}
\]

and

\[
\boxed{
E_2=\frac58+\beta-\frac\tau2.
}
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

This reproduces the exact G396 window blindly:

\[
\boxed{2\beta-\frac34<\tau<1-\beta.}
\]

A convenient raw fixed-power margin is

\[
\boxed{
\Delta_{2.7}(\beta,\tau)
=
\frac12
\min\left\{
\tau-\left(2\beta-\frac34\right),
(1-\beta)-\tau
\right\}.
}
\]

---

## 6. Route125 frequency restoration

Since the complementary lifted factor satisfies

\[
F=N^{1-\beta+o(1)},
\]

the natural material frequency length is

\[
H=Q/F=N^{\beta-1/2+o(1)}.
\]

The Poisson prefactor is `F/Q=H^{-1}` at power scale. Therefore the entire material family is power-neutral:

\[
H\frac FQ=1.
\]

For a fixed interior point, truncate at `HN^eta`; this costs only `N^eta`, chosen below the theorem margin. The remaining frequencies are absolutely summable by arbitrary-order smooth Fourier decay after restoring the complete family

\[
QPR=N^{1/2+\beta+o(1)}.
\]

Thus the entire nonzero-frequency family keeps fixed power saving.

---

## 7. Literal source-length conditions

Lemma 2.7 requires

\[
P,R\le q.
\]

Inside its open window:

\[
\tau<1-\beta<\frac12,
\]

hence `P<Q`.

Also

\[
\rho=\beta-\tau
<\frac34-\beta<\frac14,
\]

hence `R<Q` with much stronger margin.

Inside the actual one-medium anatomy,

\[
\rho\le a:=3\beta-\frac32\le\frac18
\]

throughout the strip. No root source-length obstruction exists.

---

## 8. Exact intersection and the 7/13 breakpoint

The Route162 one-medium band is

\[
b\le\tau\le c,
\qquad
b=\frac32-2\beta,
\qquad
c=12\beta-6.
\]

The lower Lemma-2.7 line lies strictly below the whole medium interval because

\[
b-\left(2\beta-\frac34\right)
=rac94-4\beta>0
\]

for every `beta<13/24`.

The upper line crosses `c` when

\[
1-\beta=c
\iff
7-13\beta=0
\iff
\boxed{\beta=\frac7{13}}.
\]

Thus:

### `15/28 < beta < 7/13`

Every one-medium dyadic cell can be placed a fixed distance inside Lemma 2.7, so the whole one-medium anatomy is deleted after selector promotion.

### `7/13 < beta < 13/24`

The theorem deletes

\[
b\lesssim\tau<1-\beta
\]

and leaves

\[
\boxed{1-\beta\lesssim\tau\lesssim c.}
\]

### `beta=7/13`

The point

\[
\tau=c=1-\beta=\frac6{13}
\]

is a genuine zero-margin endpoint. No fixed-power assertion includes it.

---

## 9. Sharper p|r audit

The blind provisional used the safe Route153 strategy of removing `p\mid r` and bounding an artificial diagonal. After comparison with G396, one can sharpen this.

In the one-medium anatomy,

\[
\tau\ge b=\frac32-2\beta,
\]

while

\[
\rho=\beta-\tau\le a=3\beta-\frac32.
\]

But

\[
b-a=3-5\beta>0
\]

throughout `beta<13/24<3/5`. Thus `P/R` is a fixed positive power of `N`; eventually every `p~P` is larger than every `r~R` in the cell.

Therefore

\[
\boxed{p\mid r\text{ is impossible in the one-medium geometry}.}
\]

No artificial diagonal restoration is actually needed here. The blind provisional's diagonal estimate was valid but unnecessarily weak.

The reciprocal source conditions `(p,q)=(r,q)=1` coincide with the primitive invertibility conditions of the Route125 phase.

---

## 10. Exact nonprimitive numerator descent

For a material frequency write

\[
D=(K_j,q),
\qquad
q=Dq',
\qquad
K_j=DK'_j,
\qquad
(K'_j,q')=1.
\]

Then exactly

\[
\boxed{
e_q(K_j\overline{pr})
=e_{q'}(K'_j\overline{pr}).
}
\]

For fixed `j`, the exact divisor family `D|K_j` has size `N^{o(1)}`.

### Source-legal descended layers

If

\[
D\le N^{1/2-\tau+o(1)},
\]

then `P<=q'`; because `R<P`, also `R<=q'`. Summing Lemma 2.7 over `q'~Q/D` gives

\[
\frac QDPR^{1/2}
+\left(\frac QD\right)^{5/4}P^{1/2}R.
\]

Thus descent improves the two root powers by `D^{-1}` and `D^{-5/4}`.

### Deep descent

If

\[
D>N^{1/2-\tau+o(1)},
\]

use the complete descended-family bound

\[
\ll (Q/D)PRN^{o(1)}.
\]

Writing `D=N^{\lambda+o(1)}`, its exponent is

\[
E_{\rm triv}=\frac12-\lambda+\beta.
\]

Since

\[
\lambda>\frac12-\tau
\]

and the Lemma-2.7 window requires

\[
\tau<1-\beta,
\]

one gets

\[
\lambda>\beta-\frac12
\quad\Longrightarrow\quad
E_{\rm triv}<1.
\]

Therefore **every exact numerator-gcd layer is power-saving on the same open Lemma-2.7 window.** No descent gap remains.

Crucially, the Poisson prefactor and material frequency family remain those of the original modulus `Q`; descent is performed after Poisson and does not redefine them.

---

## 11. Whole-u selector promotion

Lemma 2.7 is uniform for any one fixed inner complex sequence through only its supremum norm. Hence the Route158 equal-weight theorem-good-prime selector applies literally.

Let `G_7` be a deterministic union of prime dyadic cells lying a fixed distance inside the new Lemma-2.7 window. For squarefree `u`, define

\[
\Omega_{G_7}(u)=\#\{p\mid u:p\in G_7\}.
\]

On a selected decomposition `u=pr`, the theorem-facing residual coefficient is

\[
\boxed{
\gamma_r^{(G_7)}
=\mu^2(r)
\frac{\kappa(r)}{1+\Omega_{G_7}(r)}.
}
\]

It is independent of the outer prime, modulus, material frequency and fixed numerator, and

\[
|\gamma_r^{(G_7)}|\le|\kappa(r)|\le\tau(r)=N^{o(1)}.
\]

Thus every primitive squarefree `u` containing a new Lemma-2.7-good medium prime is deleted as a **whole fiber**, not merely as one favorable tag.

In the one-medium anatomy there is at most one medium prime, so this selector is especially clean: all tiny bad tags of the same fiber receive zero good-branch weight.

---

## 12. Remaining collar and structural warning

For

\[
\frac7{13}<\beta<\frac{13}{24},
\]

the surviving one-medium tail is

\[
1-\beta\lesssim\tau\lesssim12\beta-6.
\]

Its exact width is

\[
\boxed{13\beta-7}.
\]

Since `rho=beta-tau`, the residual range is

\[
\boxed{
6-11\beta\lesssim\rho\lesssim2\beta-1.
}
\]

At the limiting top beta, this is `[1/24,1/12]`.

A crucial no-free-lunch observation from the post-freeze comparison is elementary and independently valid:

\[
r\le N^a
\quad\Longrightarrow\quad
P^+(r)\le r\le N^a.
\]

Thus calling the residual “tiny-prime supported” does **not** force it to possess any useful second factor. It may be prime. Any future argument requiring a balanced or medium divisor inside `r` needs a separate theorem/anatomy hypothesis.

---

## 13. Optional next theorem target

The post-freeze G396 comparison also isolates a quantitatively useful target for the remaining collar.

Baker's prime-only second term, after restoring the residual absolutely, is critical exactly at

\[
\tau=c=12\beta-6.
\]

If a future theorem retained Baker's first term but improved the second by a factor `R^{-sigma}`, then it would suffice that

\[
\sigma>
\frac{c-\tau}{12(\beta-\tau)}.
\]

The worst point on the surviving collar is `tau=1-beta`, giving

\[
\sigma_*(\beta)
=
\frac{13\beta-7}{12(2\beta-1)}.
\]

This increases to `1/24` as `beta->(13/24)^-`. Therefore a uniform signed-residual gain

\[
\boxed{R^{-1/24-\varepsilon}}
\]

on that critical Baker term would be enough to close the entire one-medium tail up to fixed margins. No audited current theorem is being claimed to supply this.

---

## 14. Comparison with G396

After the blind freeze, G403 read G396 and found:

### Exact agreement

- same primary theorem and printed page;
- same orientation `L=P`, `M=R`;
- same complete q-family bound;
- same two exponents;
- same window `2beta-3/4<tau<1-beta`;
- same breakpoint `7/13`;
- same full one-medium deletion below `7/13`;
- same surviving upper collar above `7/13`;
- same bounded-variation weight legality;
- same whole-u selector conclusion;
- same pointwise fixed-N interpretation;
- same conclusion that nonprimitive descent creates no gap.

### G403 blind provisional was weaker in two places

1. It bounded an artificial `p|r` diagonal, while the one-medium geometry actually has `p>r`, making the diagonal empty.
2. It invoked Route156's coarser large-gcd bound for deep descent; the direct `(Q/D)PR` family bound is sharper and gives the same upper condition immediately.

Neither difference changes the deletion region or breakpoint.

Thus G396 survives an independent blind hostile duplicate.

---

## 15. Claim classification

| Claim | G403 verdict |
|---|---|
| FS 2011 Lemma 2.7 statement/hypotheses | **literature, primary checked** |
| exact q-family restoration | **proved** |
| Route125 frequency restoration | **proved / inherited smooth Poisson interface** |
| exact window `2beta-3/4<tau<1-beta` | **proved** |
| breakpoint `beta=7/13` | **proved** |
| full one-medium deletion below `7/13` | **proved on primitive squarefree selector-compressed anatomy** |
| surviving collar above `7/13` | **proved anatomy statement** |
| bounded-variation analytic weight interface | **certified via G381 + source M_l architecture** |
| p|r correction | **unnecessary: p>r in this anatomy** |
| all numerator-gcd descent layers | **proved power-saving in the same open window** |
| Route158 whole-u promotion | **legal** |
| second useful factor inside r | **not guaranteed; r may be prime** |
| complete H5 | **OPEN** |
| Goldbach | **OPEN** |

## Bottom line

The proposed Fouvry–Shparlinski Lemma-2.7 attachment is not another normalization overclaim. G403 independently reproduces the theorem interface and exponent ledger before seeing G396, then confirms G396 after comparison.

The parent may safely promote the result as a **hostile-certified primitive-squarefree whole-one-medium deletion**:

\[
\boxed{
15/28<\beta<7/13
\quad\Rightarrow\quad
\text{no one-medium survivor, up to fixed theorem collars.}
}
\]

Above `7/13`, only the sharply localized tail

\[
\boxed{1-\beta\lesssim\tau\lesssim12\beta-6}
\]

remains from this anatomy.

**Goldbach remains OPEN.**
