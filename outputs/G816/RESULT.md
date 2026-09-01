# G816 RESULT — bounded-variation weighted Irving theorem for moving U1 arrays

Date: 2026-09-01
Logical Local Shell session: `s_d503cd2f7f2559f054b2c5ab`

## Verdict

\[
\boxed{\textbf{NEW PROVED ANALYTIC INTERFACE; EXACT PHYSICAL PACKET MEMBERSHIP REMAINS OPEN.}}
\]

G816 repairs the *source-level* defect identified by hostile audit G747 more strongly than a literal projective separation would.

Irving's fixed-numerator averaged-modulus Type-II estimate does **not** require the theorem-facing coefficient array to be independent of the running modulus. It extends to a completely nonseparable modulus-dependent array

\[
\Gamma_q(l,m)
\]
provided each row has controlled discrete bounded variation in `q`. The same Irving powers survive with only a **linear** loss in that variation norm. Likewise, Type I permits arbitrary running-modulus dependence provided the long-variable coefficient has controlled bounded variation.

Concretely, define

\[
\|z\|_{BV(I)}
:=\sup_{j\in I}|z_j|
 +\sum_{j,j+1\in I}|z_{j+1}-z_j|.
\tag{816.1}
\]

For

\[
W_q(\Gamma)
=
\sum_{l\sim L}\sum_{\substack{m\sim M\\(lm,q)=1}}
\Gamma_q(l,m)e_q(a\overline{lm}),
\tag{816.2}
\]
if

\[
V_Q:=
\sup_{l\sim L,m\sim M}
\|q\mapsto\Gamma_q(l,m)\|_{BV(q\sim Q)},
\tag{816.3}
\]
then, for fixed integer `a>0`, Irving's proof gives

\[
\boxed{
\sum_{q\sim Q}|W_q(\Gamma)|
\ll_\epsilon
V_Q
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(
QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}
\right)(aQ)^\epsilon.
}
\tag{816.4}
\]

For Type I, if instead

\[
V_M:=
\sup_{q\sim Q,l\sim L}
\|m\mapsto\Gamma_q(l,m)\|_{BV(m\sim M)},
\tag{816.5}
\]
then

\[
\boxed{
\sum_{q\sim Q}|W_q(\Gamma)|
\ll_\epsilon
V_M
\left(LM+Q^{3/2}L\right)(aQ)^\epsilon.
}
\tag{816.6}
\]

These are self-contained proof-level extensions of Irving's primary Lemmas 3.2/3.4 machinery, not an invented black box.

### Consequence for the candidate G721 geometry

On every compact

\[
K\Subset(9/16,4/7),
\]
any normalized coefficient variation

\[
V_Q,V_M=N^{o(1)}
\]
— in particular any fixed polylogarithmic smooth/projective BV cost — is harmless to G721's already-audited fixed-power exponent geometry. Thus G747's requirement of literal hard-modulus independence is stronger than necessary.

However, the hostile-certified equality packet currently gives only

\[
\alpha_n(h,r,p)=c_h\mu(r)w_n(h,r,p)
\]
with the full joint physical `w_n` deliberately retained and allowed to move with the hard prime `n`. No frozen equality-specific result located by G816 proves the needed rowwise bound

\[
\sup_{h,r,p}\|n\mapsto w_n(h,r,p)\|_{BV(n\asymp P)}=N^{o(1)}
\tag{816.7}
\]
or an equivalent projective estimate. Therefore **G816 does not by itself promote G721/Route370**.

At the exact endpoint `beta=4/7`, the distinction is sharper. Combining (816.4)–(816.6) with the candidate G772 ledger `N L^{-6/5+o(1)}` shows that a normalized cost `L^{C+o(1)}` remains sufficient for `o(N/L)` only if

\[
\boxed{C<1/5.}
\tag{816.8}
\]

So an unspecified `log^{O(1)}N` separation is not enough at the endpoint.

The new weakest next lemma is therefore not “make the physical weight independent of `n`.” It is:

\[
\boxed{
\text{prove the actual equality-cell coefficient has }N^{o(1)}
\text{ hard-modulus BV (and Type-I long-variable BV).}
}
\tag{816.9}
\]

No target averaging is used. No Möbius/root-number sign is reused after positivity.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 1. Starting point: the G747 defect

The candidate Vaughan–Irving architecture works at scales

\[
Q_0=N^{1/2},\qquad P=N^\beta,
\qquad H=N^{\beta-1/2},
\]

\[
R=H^2=N^\lambda,
\quad \lambda=2\beta-1,
\qquad
G=Q_0/R=N^\nu,
\quad \nu=\frac32-2\beta,
\tag{816.10}
\]
with

\[
\lambda+\nu=\frac12.
\]

G721 keeps the hard prime `n\asymp P` as Irving's averaged modulus and applies Vaughan's identity to the unique giant prime `p\asymp G`. Hostile G747 independently checked the resulting Type-I/II exponent geometry and found it source-valid **conditional on a legal coefficient interface**.

The missing interface is exact. The maintained equality chronology packages the physical one-copy coefficient as

\[
\boxed{
\alpha_n(h,r,p)=c_h\mu(r)w_n(h,r,p),
}
\tag{816.11}
\]
where `w_n` retains the exact deterministic one-count, support/localizer, gcd/numerator, fixed-target and other already-normalized physical couplings. It is not presently certified to be independent of the running hard prime `n`.

In Irving's printed Type-II proof, after Cauchy in the varying modulus, fixed coefficients can be pulled outside the inner reciprocal modulus sum. An arbitrary `Gamma_q(l,m)` cannot. G747 therefore correctly refused to invoke the printed lemma directly.

G816 reopens that exact proof step rather than assuming separation.

---

## 2. Primary source and status

Primary source read directly from the cached TeX:

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372; Funct. Approx. Comment. Math. 51 (2014), 221–235.

Cached source:

`outputs/G483/sources/irving-src/kloost_paper2.tex`

SHA-256:

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Current arXiv/publisher metadata was checked on 2026-09-01. No withdrawal or correction affecting the lemmas used here surfaced.

Irving's fixed-numerator Type-II estimate is

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(
QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}
\right)(aQ)^\epsilon.
\tag{816.12}
\]

His Type-I average is

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
(LM+Q^{3/2}L)(aQ)^\epsilon.
\tag{816.13}
\]

The extension below changes no Kloosterman estimate and no exponent calculation. It only changes the Abel weight carried through the proof.

---

## 3. Elementary bounded-variation lemma

Let `I=[A,B]\cap\mathbb Z`. For a complex sequence `z_j`, define (816.1).

### Lemma 816-A — discrete Abel

For arbitrary complex `a_j`,

\[
\boxed{
\left|\sum_{j=A}^B z_j a_j\right|
\le
\|z\|_{BV(I)}
\max_{A\le T\le B}
\left|\sum_{j=A}^{T}a_j\right|.
}
\tag{816.14}
\]

**Proof.** Let `A_T=sum_{j=A}^T a_j`. Discrete summation by parts gives

\[
\sum_{j=A}^{B}z_ja_j
=z_BA_B+
\sum_{j=A}^{B-1}(z_j-z_{j+1})A_j.
\]
Taking absolute values proves (816.14). `square`

### Lemma 816-B — products

With the norm (816.1),

\[
\boxed{
\|uv\|_{BV}
\le 2\|u\|_{BV}\|v\|_{BV}.
}
\tag{816.15}
\]

Indeed

\[
|u_{j+1}v_{j+1}-u_jv_j|
\le
|u_{j+1}||v_{j+1}-v_j|
+|v_j||u_{j+1}-u_j|,
\]
and summation gives the result.

These two elementary facts are the only new analytic ingredients.

---

## 4. Weighted Irving Type II

### Theorem 816-C

We state the theorem for `a>0` exactly as Irving does. For `a<0` the identical proof applies after replacing every size occurrence of `a` by `|a|`; no conjugation assumption on the coefficients is needed.

Let `a>0`, `L,M,Q>=1`, and let `Gamma_q(l,m)` be arbitrary complex coefficients on the dyadic box `q~Q,l~L,m~M`. No separability in `(l,m)` is assumed. Suppose

\[
\sup_{l,m}
\|q\mapsto\Gamma_q(l,m)\|_{BV(q\sim Q)}
\le V_Q.
\tag{816.16}
\]

Then (816.4) holds.

### Proof

First assume the active `l,m` are coprime to `a`, exactly as in Irving's first stage. By triangle in `l`, write

\[
\sum_{q\sim Q}|W_q(\Gamma)|
\le
\sum_{l\sim L}W_1(l),
\]
where

\[
W_1(l)=
\sum_{q\sim Q\atop(q,l)=1}
\left|
\sum_{m\sim M\atop(m,aq)=1}
\Gamma_q(l,m)e_q(a\overline{lm})
\right|.
\tag{816.17}
\]

Cauchy gives

\[
W_1(l)^2
\le Q
\sum_{q\sim Q\atop(q,l)=1}
\left|
\sum_m\Gamma_q(l,m)e_q(a\overline{lm})
\right|^2.
\tag{816.18}
\]

After expansion, a pair `(m_1,m_2)` contributes a `q`-sum weighted by

\[
\Gamma_q(l,m_1)
\overline{\Gamma_q(l,m_2)}.
\]

Irving's reciprocity identity is

\[
\overline{lm_1m_2}
=
\frac{1-q\overline q}{lm_1m_2},
\]
where now `bar q` is taken modulo `lm_1m_2`. Thus the phase is the product of the incomplete reciprocal phase

\[
e_{lm_1m_2}\!\left(
-a(m_1-m_2)\overline q
\right)
\tag{816.19}
\]
and the smooth scalar

\[
f(q)
=e\!\left(
\frac{a(m_1-m_2)}{q\,l m_1m_2}
\right).
\tag{816.20}
\]

For `q~Q,l~L,m_i~M`,

\[
|f'(q)|
\ll \frac{a}{LMQ^2},
\]
so over the whole `q` interval

\[
\operatorname{Var}(f)
\ll \frac{a}{LMQ}.
\tag{816.21}
\]

By Lemma 816-B,

\[
\left\|
\Gamma_\bullet(l,m_1)
\overline{\Gamma_\bullet(l,m_2)}
 f(\bullet)
\right\|_{BV}
\ll
V_Q^2
\left(1+\frac{a}{LMQ}\right).
\tag{816.22}
\]

Now apply Lemma 816-A. The remaining partial `q` sums are *exactly* the incomplete reciprocal sums in Irving's proof, with modulus `lm_1m_2`. Irving's Lemma 2.1 / Weil input therefore applies without alteration.

Consequently his diagonal term, the `sqrt(LM^2)` off-diagonal term, and the gcd sum

\[
\sum_{m_1\ne m_2}(m_1-m_2,lm_1m_2)
\]
all have exactly the same sizes as in the primary proof, multiplied only by

\[
V_Q^2\left(1+\frac{a}{LMQ}\right)
\]
inside `W_1(l)^2`. Taking the square root and then summing `l` yields

\[
\sum_{q\sim Q}|W_q(\Gamma)|
\ll_\epsilon
V_Q
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(
QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}
\right)Q^\epsilon.
\tag{816.23}
\]

Finally remove the coprimality with `a` exactly as Irving does: write `(l,a)=u`, `a=bu`, `l=uk`, then `(m,b)=v`, `m=vj`, `b=cv`. For each factorization `a=uvc`, restricting the coefficient array to the corresponding `(k,j)` subfamily does not increase its `q`-BV norm. Irving's divisor-count ledger therefore adds only the same `a^epsilon` factor.

This proves (816.4). `square`

### What has changed

The source required fixed coefficient sequences because that is the class Irving stated. The proof itself only requires that the coefficient product be removable before the Weil estimate. Bounded variation is a sufficient quantitative condition, and the square root from Cauchy makes its cost linear rather than quadratic.

---

## 5. Weighted Type I

### Theorem 816-D

Let `Gamma_q(l,m)` be arbitrary in `q` and `l`. Suppose

\[
\sup_{q,l}
\|m\mapsto\Gamma_q(l,m)\|_{BV(m\sim M)}
\le V_M.
\tag{816.24}
\]

Then (816.6) holds.

### Proof

For each fixed `(q,l)`, apply Lemma 816-A in the long variable `m`:

\[
\left|
\sum_{m\sim M\atop(m,q)=1}
\Gamma_q(l,m)e_q(a\overline{lm})
\right|
\le
V_M
\max_{M'}
\left|
\sum_{M\le m<M'\atop(m,q)=1}
 e_q(a\overline{lm})
\right|.
\tag{816.25}
\]

The partial sum on the right is exactly the incomplete reciprocal sum treated by Irving's Lemma 2.1. His single-modulus Type-I proof therefore acquires only the factor `V_M`:

\[
|W_q(\Gamma)|
\ll_\epsilon
V_M
\left(
(a,q)(LM/Q+L)+Q^{1/2}L
\right)Q^\epsilon.
\tag{816.26}
\]

Summing over `q~Q` and using Irving's identical fixed-`a` divisor/gcd ledger gives (816.6). `square`

The important distinction is that **no `q`-regularity is needed for Type I**. The Kloosterman estimate is applied separately for each hard modulus before the modulus sum.

---

## 6. Smooth/projective arrays are automatically admissible when their BV mass is small

The theorem quantifies exactly what kind of moving coefficient is safe.

### 6.1 Smooth hard-modulus dependence

Suppose

\[
\Gamma_q(l,m)=F(q/Q;l,m)
\]
and uniformly in `(l,m)`

\[
\sup_{1\le x\le2}|F(x;l,m)|
+
\int_1^2|\partial_xF(x;l,m)|dx
\le C.
\tag{816.27}
\]

Then the discrete variation telescopes against the derivative integral, giving

\[
V_Q\ll C.
\tag{816.28}
\]

Thus genuinely smooth dyadic/localizer dependence on the running hard modulus is legal without first separating it.

### 6.2 Projective arrays

Suppose

\[
\Gamma_q(l,m)
=
\sum_j u_j(q)v_j(l,m)
\tag{816.29}
\]
with absolute convergence and

\[
\sum_j
\|u_j\|_{BV(q\sim Q)}
\sup_{l,m}|v_j(l,m)|
\le \mathcal P.
\tag{816.30}
\]

Then directly

\[
V_Q\le\mathcal P.
\tag{816.31}
\]

So a finite/polylog projective decomposition is sufficient, but **low rank is not the invariant**. The theorem cares about the total projective BV mass.

This matters because it permits a future proof to control the exact physical family directly in `n`, without constructing a literal tensor separation term by term.

---

## 7. G721 compact-strip consequence

Assume only the source-valid exponent geometry hostile-audited in G747, not the missing interface.

### Type II

In a G721 Type-II cell, let the smaller synthetic Vaughan factor be

\[
s=N^\delta,
\qquad \eta\le\delta\le\nu/2,
\]
and group

\[
\ell=rs,
\qquad
\theta=\lambda+\delta.
\]

The two Irving exponents satisfy

\[
1-E_1=\frac{\nu-\theta}{2},
\qquad
1-E_2=\frac{\theta-\lambda}{4}
=\frac\delta4.
\tag{816.32}
\]

For compact `K\Subset(9/16,4/7)` the Type-II margin may be taken as

\[
\boxed{
c_{II}
=
\min\left\{
\frac12\min_{\beta\in K}
\left(\frac\nu2-\lambda\right),
\frac\eta4
\right\}>0.
}
\tag{816.33}
\]

Hence a variation cost

\[
V_Q\le N^{\kappa_{II}},
\qquad \kappa_{II}<c_{II},
\tag{816.34}
\]
still leaves a fixed power.

### Type I

For `d<=N^eta`, G721's dangerous source exponent is

\[
\frac{3\beta}{2}+\lambda+\eta
=
\frac{7\beta}{2}-1+\eta.
\]
So the margin below `N` is

\[
\boxed{
c_I
=
\min_{\beta\in K}
\left(2-\frac{7\beta}{2}-\eta\right)>0.
}
\tag{816.35}
\]

A Type-I variation cost `V_M<=N^{kappa_I}` is harmless whenever `kappa_I<c_I`.

### Compact-strip conclusion

Therefore

\[
\boxed{
V_Q,V_M=N^{o(1)}
\quad\Longrightarrow\quad
\text{no change to the conditional frontier }K\Subset(9/16,4/7).
}
\tag{816.36}
\]

This includes every fixed `log^C N` cost.

Thus the source-side repair target is materially weaker than G747 Repair A: **modulus independence is unnecessary on compact strict cells**.

---

## 8. Endpoint beta=4/7: the BV exponent must be numerical

G772 is candidate-only guidance because its parent G721 interface was not hostile-certified. Nevertheless its source-level endpoint ledger is useful for quantifying what a future legal interface must cost.

G772 obtains, conditional on legality,

\[
\text{Type I},\ \text{critical Type II}
\ll
N L^{-6/5+o(1)}.
\tag{816.37}
\]

If Theorems 816-C/816-D are attached with normalized

\[
V_Q,V_M\ll L^{C+o(1)},
\]
then the restored bound becomes

\[
N L^{-6/5+C+o(1)}.
\]
To beat `N/L`, one requires

\[
-\frac65+C<-1,
\]
hence exactly

\[
\boxed{C<\frac15.}
\tag{816.38}
\]

Consequences:

1. fixed-polylog variation is harmless in the strict compact interior;
2. an unspecified `L^{O(1)}` variation is **not** harmless at the endpoint;
3. G817 must compute the actual BV/projective exponent rather than merely establish polylogarithmic complexity.

---

## 9. Why the exact physical packet is not yet certified to satisfy the new theorem

The hostile-certified maintained object is deliberately conservative:

\[
\alpha_n(h,r,p)=c_h\mu(r)w_n(h,r,p).
\]

Route314 certifies exact algebra after retaining all physical weights jointly. It does **not** assert that `w_n` is smooth in `n`, nor that it has bounded projective rank, nor that it has `N^{o(1)}` BV in `n`.

G747's hostile audit explicitly identifies this as the missing equality-specific theorem-facing step. The earlier Route205/G482/G484 separation cannot simply be inherited because it belonged to a different packet and its bounded pair array still had to be independent of Irving's theorem modulus.

G816 searched the current frozen equality ancestry for a quantitative replacement of that assertion. No frozen result located here supplies

\[
\boxed{
\sup_{h,r,p}
\|n\mapsto w_n(h,r,p)\|_{BV(n\asymp P)}
=N^{o(1)}
}
\tag{816.39}
\]
or a projective estimate implying it. Pointwise boundedness alone is not enough: an arbitrary bounded sequence can have variation `asymp P` and can encode the reciprocal phase itself.

Therefore it would be circular to declare the exact packet admissible merely because its ingredients are informally called “smooth/projective.” Each discrete one-count/support/gcd/target-dependent layer that still moves with `n` must be shown either:

- independent of `n` on the actual cell;
- smooth/BV in `n` with the required norm;
- or decomposable into projective factors with controlled total BV mass.

Until that is done, G721/Route370 remains candidate/blocking-repair.

A Wave34 sibling file `outputs/G813/RESULT.md` was visible during G816, but at inspection time its directory contained no `RESULT.sha256`; it was therefore treated only as **provisional sibling evidence** and is not used as a premise of this theorem.

---

## 10. Minimal next theorem after G816

The weakest sufficient repair for a compact strict cell is now:

> **Equality-packet BV certification.** After exact Vaughan reassembly/grouping and preservation of deterministic one-count/gcd/target chronology, every theorem-facing Type-II cell satisfies
> \[
> \sup_{l,m}
> \|n\mapsto\Gamma_n(l,m)\|_{BV(n\asymp P)}
> =N^{o(1)},
> \tag{816.40}
> \]
> and every Type-I cell satisfies
> \[
> \sup_{n,l}
> \|m\mapsto\Gamma_n(l,m)\|_{BV(m\asymp M)}
> =N^{o(1)}.
> \tag{816.41}
> \]

This is enough, together with the already-audited G721 exponent geometry, for every compact

\[
K\Subset(9/16,4/7).
\]

No literal projective decomposition is necessary if (816.40)–(816.41) can be proved directly.

At `beta=4/7`, replace `N^{o(1)}` by the quantitative logarithmic requirement compatible with (816.38); the exact acceptable budget depends on how the Type-I and Type-II physical normalizations split, but a common worst-case bound `L^{C+o(1)}` requires `C<1/5` relative to G772's candidate ledger.

---

## 11. Scope and classification table

| Claim | G816 status |
|---|---|
| Irving primary Type-II/Type-I source formulas | **source-verified** |
| discrete Abel/BV inequality | **proved** |
| arbitrary joint `Gamma_q(l,m)` with rowwise `q`-BV in Type II | **proved** |
| weighted Type-II bound with linear `V_Q` cost | **proved** |
| arbitrary `q` dependence + long-variable BV in Type I | **proved** |
| weighted Type-I bound with linear `V_M` cost | **proved** |
| smooth hard-modulus family implies bounded BV | **proved** |
| projective BV-mass criterion | **proved** |
| compact G721 exponent geometry tolerates any `N^{o(1)}` BV cost | **proved conditional algebraic consequence** |
| beta=4/7 common log-cost threshold `C<1/5` | **proved conditional ledger from candidate G772** |
| exact hostile-certified equality `w_n` has `N^{o(1)}` BV | **OPEN / not certified** |
| G721/Route370 hostile promotion | **NO, still blocked by packet membership** |
| whole U1 deletion | **NO** |
| Goldbach conjecture | **OPEN** |

---

## 12. Final takeaway

G747 exposed a real theorem-interface defect, but it was slightly over-typed. The true Irving proof does not demand a static coefficient family. It demands that, after Cauchy, the moving coefficient product be removable before the short reciprocal Kloosterman estimate. Bounded variation is a clean sufficient condition, and its cost is only linear.

So the frontier is sharpened from

\[
\text{“separate every hard-modulus dependence”}
\]
to

\[
\boxed{
\text{“certify low hard-modulus BV for the exact physical equality arrays.”}
}
\]

That is a strictly weaker and more testable next task. It may be attacked by direct support anatomy, smooth localizer differentiation, or projective decomposition. Until one of those is proved for the full exact `w_n`, the conditional Vaughan–Irving deletion remains unpromoted.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
