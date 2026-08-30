# G483 TRACE — hostile source and weight audit of Route205 pair-mask Irving attachment

Date: 2026-08-30
Durable child: `goldbach-g483-260830`
Logical session: `s_ff720e796a6768f5b1814dab`
Status: hostile source/weight audit. Goldbach OPEN.

## 0. Scope and independence

Assigned packet: `tasks/G483.md`.

Goal: audit G471 / Parent Route205 at proof level, especially the claimed extension of Irving Lemma 3.2 from separable coefficients `alpha_l beta_m` to an arbitrary bounded pair array `gamma_{l,m}`, and then audit every theorem-facing weight/family interface in the Route205 application.

Protocol observed:
- read `00_RESEARCH_PROTOCOL.md`;
- fixed adversarial even target `N` throughout;
- only project writes under `outputs/G483`;
- no Lean/lake;
- no push.

Independence fence: the primary Irving source was fetched and reread **before** opening G471. Only after the primary proof had been inspected were `outputs/G471/RESULT.md`, `outputs/G471/TRACE.md`, Route205 and its certified ancestry read. No G482/G484 sibling result was read.

Primary source independently fetched under G483:
- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2 (29 Jan 2013), PDF SHA-256
  `E33CE581863D13081BDE2F7DA03B3E798C237DCA9C553C7710B917C96F8EB810`;
- exact arXiv TeX source cached as `sources/irving-src/kloost_paper2.tex`.

The relevant source statement is Lemma 3.2, printed pp.6--9.

---

## 1. Irving Lemma 3.2: literal source statement

Irving defines, for bounded sequences `|alpha_l|,|beta_m|<=1`,

\[
W_{a,q}=\sum_{l\sim L}\sum_{m\sim M\atop(lm,q)=1}
\alpha_l\beta_m\,e_q(a\overline{lm}).
\]

Lemma 3.2 states, for every integer `a>0`, every `L,M,Q>=1`,

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\varepsilon
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\varepsilon.
\tag{1.1}
\]

Important source facts for Route205:
1. unlike Lemma 3.1, Lemma 3.2 has **no hypothesis `L,M<=Q`**;
2. it does **not** require `(a,q)=1`;
3. the numerator `a` is fixed while the source modulus `q` varies;
4. arbitrary dyadic coefficient support is allowed, with only pointwise coefficient bounds used in the proof.

---

## 2. Hostile audit of the nonseparable pair-mask extension

### 2.1 Coprime-to-numerator part

Let an arbitrary pair array satisfy

\[
|\gamma_{l,m}|\le1
\]

and define

\[
W^\gamma_{a,q}=
\sum_{l\sim L}\sum_{m\sim M\atop(lm,q)=1}
\gamma_{l,m}e_q(a\overline{lm}).
\]

Assume first that `gamma_{l,m}` is supported on `(lm,a)=1`.

The first source step survives literally:

\[
\sum_{q\sim Q}|W^\gamma_{a,q}|
\le \sum_{l\sim L\atop(l,a)=1}W_1(l),
\]

where

\[
W_1(l)=\sum_{q\sim Q\atop(q,l)=1}
\left|\sum_{m\sim M\atop(m,aq)=1}
\gamma_{l,m}e_q(a\overline{lm})\right|.
\]

For each fixed `l`, Cauchy gives

\[
W_1(l)^2\le Q\sum_{q\sim Q\atop(q,l)=1}
\left|\sum_m\gamma_{l,m}e_q(a\overline{lm})\right|^2.
\]

After expansion the coefficient is

\[
\gamma_{l,m_1}\overline{\gamma_{l,m_2}},
\]

and at the next triangle inequality its modulus is simply bounded by `1`. From that point onward Irving's proof contains no further use of separability: it performs additive reciprocity in the source modulus, partial summation, Lemma 2.1, and the gcd sum over `m_1-m_2`.

Therefore every line through the conclusion

\[
W_1(l)^2
\ll_\varepsilon
Q\left(1+\frac{a}{LMQ}\right)
\left(QM+L^{1/2}M^3\right)Q^\varepsilon
\]

is unchanged for arbitrary bounded `gamma_{l,m}`.

### 2.2 Removal of `(lm,a)=1`

This is the place where a hidden separability dependence could have survived. It does not.

Irving writes

\[
(l,a)=u,\qquad a=bu,\qquad l=ku,
\]
then

\[
(m,b)=v,\qquad m=vj,\qquad b=cv,
\]
so `a=uvc`. For a pair array, the transformed coefficient is simply

\[
\gamma_{uk,vj}.
\]

For each fixed factorization `a=uvc` this remains bounded by `1`. The support conditions in the source give `(k,c)=1` and `(j,c)=1`, so the already-proved coprime pair-array version applies with

\[
L'=L/u,\qquad M'=M/v,\qquad a'=c=a/(uv).
\]

The conductor ratio is exactly invariant:

\[
\frac{a'}{L'M'Q}
=\frac{a/(uv)}{(L/u)(M/v)Q}
=\frac{a}{LMQ}.
\]

The two main terms only improve:

\[
QL'(M')^{1/2}\le QLM^{1/2},
\]

\[
Q^{1/2}(L')^{5/4}(M')^{3/2}
\le Q^{1/2}L^{5/4}M^{3/2}.
\]

Summing the `a=uvc` factorizations costs `tau_3(a)=a^{o(1)}` exactly as in the source.

### 2.3 Pair-mask lemma certified by G483

Hence Irving's proof proves the following extension:

> For arbitrary `|gamma_{l,m}|<=1`, the bound (1.1) remains valid with `alpha_l beta_m` replaced by `gamma_{l,m}`.

Classification: **proved_lemma from the literal source proof**. The extension is not a printed Irving statement, but no new analytic estimate is inserted.

This source gate **PASSES**.

---

## 3. Exact Route205 theorem-variable map

On the Route200 balanced residual-free Type-III packet,

\[
Q=N^{1/2},\qquad P=N^\beta,
\qquad 9/16<\beta<7/12,
\]
with physical squarefree modulus `q~Q` and grouped inverse variable

\[
n=d\ell k\asymp P.
\]

For a selected physical factorization

\[
q=ab,\qquad A=N^\theta,\qquad B=N^{1/2-\theta},
\]
additive reciprocity gives

\[
\boxed{
 e_{ab}(K\overline n)
 =e_n(-K\overline{ab})
 e\!\left(\frac{K}{abn}\right).
}
\tag{3.1}
\]

The Irving map is therefore

\[
L=A,\qquad M=B,\qquad Q_{\rm Irving}=P,
\qquad a_{\rm Irving}=|K|.
\tag{3.2}
\]

The source modulus is now the Type-III product `n`, while the old physical modulus factors `a,b` occupy the two reciprocal coefficient variables.

This is source-legal because Lemma 3.2 allows all positive `L,M,Q`; in particular it does not require `A,B<=P`.

The proof's internal nontrivial branch `LM^2<=Q^2` is also automatically satisfied in the Route205 window. Here

\[
\log_N(AB^2)=1-\theta,
\qquad \log_N(P^2)=2\beta.
\]

Since `theta>2beta-1` and `beta>1/2`,

\[
1-\theta<2-2\beta<2\beta.
\]

Thus no hidden source-range collar is introduced.

---

## 4. Grouping the Type-III coefficient `eta_n`

The certified Route200/G451 cell has

\[
d,\ell,k\asymp P^{1/3}
\]

and arithmetic weight of the form

\[
\mu(d)\Lambda(\ell)c(k)
\]

with the inherited smooth/dyadic factors bounded in the certified Abel/Mellin class.

At fixed `n=d\ell k`, define

\[
\eta_n=\sum_{d\ell k=n}\mu(d)\Lambda(\ell)c(k)W(d,\ell,k).
\]

Pointwise,

\[
|\eta_n|
\ll \tau_3(n)(\log n)^C
=N^{o(1)}.
\tag{4.1}
\]

No polynomial number of Type-III representations is restored after grouping. The arithmetic coefficient is independent of the physical pair selector `(a,b)`; any remaining smooth dependence on the dyadic variables is handled by the same bounded-variation separation already certified in the Route200 ancestry.

Even if the harmless grouped coefficient varies with the material frequency `h`, this does not damage the application: after taking absolute values in the new modulus `n`, only the pointwise `N^{o(1)}` bound is used.

This gate **PASSES**.

---

## 5. Deterministic one-count selector and the physical `mu(q)` sign

At the primitive Route125 root the physical modulus variable is the old `a`-variable carrying the exact coefficient `mu(a)`. Renaming it `q`, the support of `mu(q)` is squarefree.

For a squarefree `q~Q` possessing a divisor in a fixed strict factor window, choose one such divisor deterministically, e.g. the least numerical one:

\[
a=a(q),\qquad b=q/a.
\]

On a fixed dyadic selected-divisor cell define

\[
\Gamma(a,b)
=\mu(ab)1_{ab\sim Q}1_{a=a(ab)}.
\tag{5.1}
\]

Then:
- `|Gamma(a,b)|<=1`;
- every physical good `q` occurs exactly once;
- `(a,b)=1` automatically on squarefree support;
- the original physical `mu(q)` sign is preserved exactly;
- no divisor-count or `omega(q)` multiplicity is introduced.

The condition `ab~Q` and any further dyadic subcell restriction are simply part of the arbitrary bounded pair mask. No factorization of `Gamma` is required by the G483 pair-mask lemma.

The number of selected-divisor dyadic cells is `O(log N)` and is subpower.

This gate **PASSES**.

---

## 6. Coprimality and numerator gcds

The original phase requires

\[
(n,ab)=1.
\]

After reciprocity this is exactly the condition needed to define `overline{ab} (mod n)`. Under the Irving map (3.2) it is literally the source condition

\[
(lm,q_{\rm Irving})=1.
\]

No extra coprimality is being silently dropped.

Irving Lemma 3.2 does **not** require the fixed numerator to be primitive. Therefore `K=Nh` may share factors with the new modulus `n`; the source proof's final gcd-removal is precisely what makes the bound uniform in this situation, at only `(KP)^{o(1)}` cost.

As an independent sanity check, the extreme principal sublayer `n|K` contains at most `tau(K)=N^{o(1)}` possible `n` in the dyadic block. Paying the entire one-count physical pair family trivially gives only

\[
Q N^{o(1)}=N^{1/2+o(1)}
\]

per material frequency, far below the target scale. Thus no hidden principal-phase obstruction is being concealed by the source theorem.

This gate **PASSES**.

---

## 7. Archimedean reciprocity factor

For fixed `n~P` and material numerator `K`, put

\[
F_n(a,b)=e\!\left(\frac{K}{abn}\right).
\]

On `a~A,b~B`, let

\[
\kappa=\frac{|K|}{ABP}.
\]

The Route125 material frequency length is

\[
H\asymp\frac{QP}{N},
\qquad K=Nh,
\]
so at power scale

\[
\kappa\asymp\frac{|h|}{H}.
\tag{7.1}
\]

For `|h|\ll H` this is `O(1)`; allowing the standard polylogarithmic material enlargement gives only `N^{o(1)}`.

On the dyadic rectangle,

\[
A\,|\partial_a F_n|+B\,|\partial_b F_n|\ll 1+\kappa,
\]

and the integrated mixed variation is `O(1+\kappa+\kappa^2)`. Two-dimensional Abel summation therefore removes `F_n` with only `N^{o(1)}` cost. Rectangular truncations of `(a,b)` are legal because they can be encoded into the arbitrary pair mask, while the Irving bound already sums absolute values over `n`.

Thus the Archimedean factor does not create a new polynomial family or destroy the pair-mask interface.

This gate **PASSES**.

---

## 8. Material-frequency restoration

At the primitive Route125 residual-free root,

\[
H\asymp QP/N=N^{\beta-1/2}.
\]

Poisson contributes the reciprocal prefactor

\[
H^{-1}
\]

at fixed-power scale. For each fixed nonzero material frequency `h`, `K=Nh` is fixed across the whole new-modulus `n~P` family, exactly as Irving Lemma 3.2 requires.

The conductor factor is

\[
\left(1+\frac{|K|}{ABP}\right)^{1/2}
\ll N^{o(1)}
\]

uniformly on the full material range. Applying the theorem separately to the `O(H N^{o(1)})` material frequencies and then restoring the Poisson prefactor gives

\[
H^{-1}\cdot H\cdot N^{o(1)}=N^{o(1)}.
\]

Hence the per-frequency fixed-power exponents are also the fully restored packet exponents. The large-frequency Fourier tail remains arbitrary-power small by the already-certified smooth Poisson decay.

This gate **PASSES**.

---

## 9. Exponent ledger and strict theorem window

With

\[
L=A=N^\theta,
\qquad M=B=N^{1/2-\theta},
\qquad Q_{\rm Irving}=P=N^\beta,
\]
Irving's two terms become

\[
PAB^{1/2}=N^{E_1},
\qquad
P^{1/2}A^{5/4}B^{3/2}=N^{E_2},
\]
where

\[
\boxed{E_1=\beta+\frac14+\frac\theta2,}
\]

\[
\boxed{E_2=\frac\beta2+\frac34-\frac\theta4.}
\]

Therefore

\[
E_1<1\iff \theta<\frac32-2\beta,
\]

\[
E_2<1\iff \theta>2\beta-1.
\]

So the exact source-legal fixed-power window is

\[
\boxed{
2\beta-1<\theta<\frac32-2\beta.
}
\tag{9.1}
\]

The equality lines are genuinely critical:

\[
E_2(\theta=2\beta-1)=1,
\qquad
E_1(\theta=3/2-2\beta)=1.
\]

They must remain transition collars.

The optimal interior scale is

\[
\theta_*=\frac{2(1-\beta)}3,
\]
with

\[
E_1=E_2=1-\delta_*(\beta),
\qquad
\boxed{\delta_*(\beta)=\frac{5-8\beta}{12}.}
\]

Exact values:
- `beta=9/16`: `theta*=7/24`, exponent `23/24`;
- `beta=23/40`: `theta*=17/60`, exponent `29/30`;
- `beta=7/12` limiting value: `theta*=5/18`, exponent `35/36`.

The last point shows that Irving itself still has a fixed `N^{-1/36}` margin at the hostile top. Nevertheless `beta=7/12` is retained as an inherited Route200 endpoint collar; G483 does not enlarge the parent packet beyond its certified ancestry.

The lower line `beta=9/16` is likewise kept as the Route200/Route188 transition boundary even though the Route205 formula has interior divisor room there.

All exact identities above were independently checked in `checker.py`; 870 small coprime reciprocity pairs were also brute sanity-checked (`PASS`).

---

## 10. Zero/principal bookkeeping

Route205 is strictly an **off-zero** attachment.

- `h=0` is not sent through Irving. It belongs to the already hostile-certified Route125/135 zero mode and remains under that global bookkeeping.
- nonzero `h` for which the reciprocal phase becomes principal modulo some `n` are included in Irving Lemma 3.2, which permits nonprimitive numerator; the separate divisor-count sanity bound in Section 6 is already power-saving.
- no new character principal term or diagonal main term is created by additive reciprocity.
- the Fourier tail beyond the material range remains in the inherited rapidly decaying Poisson tail.

No zero/principal term is silently reclassified as part of the new fixed-power deletion.

This gate **PASSES**.

---

## 11. One-count complement anatomy spot check

Put

\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta=\frac12-\lambda.
\]

For `9/16<beta<7/12`,

\[
2\lambda<\nu,
\qquad 2\nu>1/2.
\]

If a squarefree `q~N^{1/2}` has no divisor exponent in `(lambda,nu)`, then it must contain a unique prime factor `p` with exponent at least `nu`; otherwise multiplying the all-`<=lambda` prime factors until first crossing `lambda` produces a divisor in `(lambda,2lambda] subset (lambda,nu)`. Its complement has exponent at most `lambda`.

Conversely any

\[
q=pr,
\qquad \log_Np\ge\nu,
\qquad \log_Nr\le\lambda
\]

has no divisor in the open theorem window.

Thus the Route205 complement anatomy is correct modulo fixed-margin transition collars.

---

## 12. Hostile verdict

### Source-level verdict

**PASS.** Irving Lemma 3.2 really does extend, proof-for-proof, to an arbitrary bounded pair coefficient `gamma_{l,m}`. The only apparent separability-sensitive place, the final gcd-removal, remains valid and costs only a divisor factor.

### Route205 theorem-facing weight/family verdict

**PASS on the exact Route200 off-zero component scope.** The following all survive hostile checking:
- grouped Type-III coefficient `eta_n` is pointwise `N^{o(1)}`;
- deterministic `q=ab` selector is exactly one-count;
- physical `mu(q)` sign is preserved;
- all inverse coprimalities match the source condition;
- additive reciprocity is exact;
- the Archimedean factor has subpower bounded variation;
- the Irving `q/n` scale map is legal and has no hidden length restriction;
- material frequency count cancels the Route125 `H^{-1}` prefactor;
- zero/principal terms remain correctly separated;
- divisor-window equalities are strict collars.

G483 therefore finds **no source or weight obstruction** to the Route205/G471 candidate.

This result does not by itself promote the entire parent route beyond whatever independent blind/end-to-end gates the parent requires. It certifies the assigned hostile source/weight gate only.

---

## 13. Freeze / validation record

Pre-freeze `RESULT.md` SHA-256:

`FDF00A0271651266C30E57DD1AC7BF3401D7BCD8DDAF6E94C134FE3F94787212`.

Validation before durable completion:
- all G483 project artifacts are under `outputs/G483`;
- `git diff --check -- outputs/G483` clean;
- scoped status is only `?? outputs/G483/`;
- secret scan returned no findings;
- no Lean/lake;
- no push.

Goldbach remains OPEN.
