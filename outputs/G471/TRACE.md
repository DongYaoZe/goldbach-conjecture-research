# G471 TRACE — factorable squarefree modulus attack on post-9/16 U1 Type III

Date: 2026-08-30
Status: independent child trace. Goldbach OPEN.

## 0. Scope / independence

Assigned packet: `tasks/G471.md`.

Target only the primitive squarefree physical modulus family on the Route200 residual-free U1 Type-III obstruction:
\[
Q=N^{1/2},\qquad P=N^\beta,\qquad 9/16<\beta<7/12,
\]
with balanced theorem-facing Type-III cell
\[
d,\ell,k\asymp T=P^{1/3},\qquad n=d\ell k\asymp P,
\]
and reciprocal phase
\[
e_q(K\overline n).
\]
The fixed even target `N` is adversarial and never averaged.

Read independently:
- `00_RESEARCH_PROTOCOL.md`;
- parent Routes 125, 188, 198, 200, 202, 203;
- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2 (29 Jan 2013), especially Lemmas 3.1, 3.2, 3.4 and the proof of Lemma 3.2; local primary copy `outputs/G423/sources/irving2013.txt`, SHA-256 `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`;
- Polymath, arXiv:1402.0811 primary TeX, Type-III definition/theorem, local SHA-256 `fdffe1dfb7b820d8a45ecc0e07e2f7e17404e6e10b63db110c2d44afe42013ea`.

No sibling `RESULT.md` / `TRACE.md` was read. Neighboring task packets were inspected only to avoid duplicating assigned attacks.

No Lean/lake. No push.

## 1. Inherited Route125 normalization

On the primitive root `g=1`, Route125 gives nonzero Poisson phase
\[
e_q(Nh\,\overline m),
\]
with physical modulus `q~Q`, inverse-variable scale `m~P`, and material frequency length
\[
H\asymp \frac{QP}{N}=N^{\beta-1/2}.
\]
Thus for one frequency `h`, put
\[
K=Nh,
\]
so throughout the material range
\[
|K|\ll NH\asymp QP.
\tag{1.1}
\]
The Route125 Poisson prefactor is reciprocal to `H` at power scale, so restoring the full material-frequency family after a uniform per-frequency bound does not change the fixed-power exponent.

Route200's balanced Vaughan/Type-III cell replaces the inverse variable by
\[
n=d\ell k\asymp P,
\]
with coefficient
\[
\eta_n=\sum_{d\ell k=n}\alpha_d\beta_\ell\gamma_k W(d,\ell,k),
\]
where the exact arithmetic weights are divisor/log bounded. Therefore on every fixed smooth dyadic cell
\[
|\eta_n|\le N^{o(1)}.
\tag{1.2}
\]
This grouping does not average the fixed target.

## 2. First failed route: literal CRT does not decouple

For a squarefree factorization
\[
q=ab,\qquad (a,b)=1,
\]
CRT gives
\[
e_{ab}(K\overline n)
=e_a(K\overline{bn})e_b(K\overline{an}).
\tag{2.1}
\]
Each smaller-modulus factor still contains the other modulus factor in its inverse. Treating one factor as a bounded coefficient makes that coefficient depend on the other varying modulus, so the literal Irving/FS one-modulus interfaces do not attach.

Thus bare CRT splitting is not the gain.

## 3. Exact reciprocity turn

For `(n,ab)=1`, elementary reciprocity gives
\[
\boxed{
 e_{ab}(K\overline n)
 =e_n(-K\overline{ab})\,e\!\left(\frac{K}{abn}\right).
}
\tag{3.1}
\]
This was computationally sanity-checked on many small coprime triples `(a,b,n)` and several `K`.

The second factor is smooth on one dyadic box. By (1.1), if
\[
A\asymp a,\qquad B\asymp b,\qquad AB\asymp Q,
\]
then
\[
\frac{|K|}{ABP}\ll1.
\tag{3.2}
\]
Hence multidimensional partial summation removes this smooth phase with only an absolute/polylogarithmic loss.

The crucial change is that the old physical modulus `q=ab` is now the two-variable reciprocal argument, while the Type-III product `n=d\ell k~P` is the modulus. This is exactly the orientation in which Irving Lemma 3.2 is strongest and its numerator-size factor is harmless.

## 4. New proved pair-mask extension of Irving Lemma 3.2

Irving Lemma 3.2 is stated for a separable coefficient `alpha_l beta_m`, with both sequences bounded by 1. Its proof in fact proves the following stronger form.

### Pair-mask lemma
Let `C!=0`, `L,M,R>=1`, and let arbitrary complex coefficients `gamma_{l,m}` satisfy
\[
|\gamma_{l,m}|\le1.
\]
For
\[
W_C(r)=
\sum_{l\asymp L}\sum_{m\asymp M\atop(lm,r)=1}
\gamma_{l,m}e_r(C\overline{lm}),
\]
one has, for every `epsilon>0`,
\[
\boxed{
\sum_{r\asymp R}|W_C(r)|
\ll_\varepsilon
\left(1+\frac{|C|}{LMR}\right)^{1/2}
\left(
RLM^{1/2}+R^{1/2}L^{5/4}M^{3/2}
\right)(|C|R)^\varepsilon.
}
\tag{4.1}
\]
The same statement holds with `L,M` exchanged.

### Why the source proof extends
For fixed `l`, Irving first takes the triangle inequality in the `l`-variable, then Cauchy in the modulus/`m` sum. After expansion, the coefficient appears only as
\[
\gamma_{l,m_1}\overline{\gamma_{l,m_2}},
\]
and the subsequent proof uses only its modulus `<=1`. The reciprocal-modulus transformation, Lemma 2.1 estimate, the gcd sum over `m_1-m_2`, and the final summation over `l` do not use independence of `gamma` from `l`. The final removal of coprimality with the fixed numerator partitions by gcds and preserves the bound `|gamma|<=1`. Thus the printed proof carries over verbatim after replacing `beta_m` by `gamma_{l,m}` at each fixed `l`.

This extension is an internally proved lemma, not a quoted statement of Irving.

This point is decisive: a deterministic one-count divisor selector can now be an arbitrary bounded two-dimensional mask. No separable selector denominator is required.

## 5. Deterministic one-count factor selector preserving mu(q)

Fix a strict good divisor window and let `F` be the squarefree `q~Q` for which at least one divisor lies in it. For each `q in F`, choose one divisor deterministically, e.g. the least numerical divisor in the window:
\[
a=a(q),\qquad b=q/a.
\]
Then define the pair mask
\[
\Gamma(a,b)=\mu(ab)\,1_{ab\sim Q}\,1_{a=a(ab)}.
\tag{5.1}
\]
Because `q` is squarefree, `(a,b)=1`; and
\[
|\Gamma(a,b)|\le1.
\]
Every physical `q` is counted exactly once, and the original sign `mu(q)` is retained exactly. Partitioning the selected `a` by dyadic scale costs only `O(log N)` cells.

The pair-mask lemma (4.1) therefore applies directly to this one-count selector.

## 6. Exponent ledger

Write
\[
A=N^\theta,\qquad B=N^{1/2-\theta},\qquad R=P=N^\beta.
\]
By (3.2), the conductor factor in (4.1) is `N^{o(1)}` uniformly for every material frequency.

After grouping the three Type-III variables into `eta_n` and using (1.2), the two Irving terms are
\[
PAB^{1/2}
=N^{E_1},
\qquad
P^{1/2}A^{5/4}B^{3/2}
=N^{E_2},
\]
where
\[
\boxed{E_1=\beta+\frac14+\frac\theta2,}
\qquad
\boxed{E_2=\frac\beta2+\frac34-\frac\theta4.}
\tag{6.1}
\]
The target scale is `N`. Therefore both are power-saving exactly when
\[
\boxed{
2\beta-1<\theta<\frac32-2\beta.
}
\tag{6.2}
\]
The two boundary deficits are exactly
\[
1-E_1=\frac{(3/2-2\beta)-\theta}{2},
\qquad
1-E_2=\frac{\theta-(2\beta-1)}{4}.
\tag{6.3}
\]
Thus any fixed distance from both boundaries yields fixed power saving.

The optimal divisor exponent is
\[
\boxed{\theta_*=\frac{2(1-\beta)}3,}
\tag{6.4}
\]
where the two savings agree and equal
\[
\boxed{
\delta_*(\beta)=\frac{5-8\beta}{12}.
}
\tag{6.5}
\]
Representative exact points:
- `beta=9/16`: `theta_*=7/24`, exponent `23/24`, saving `N^{-1/24}`;
- `beta=23/40`: `theta_*=17/60`, exponent `29/30`, saving `N^{-1/30}`;
- `beta=7/12` limiting top: `theta_*=5/18`, exponent `35/36`, saving `N^{-1/36}=T^{-1/7}`.

The hostile-top Route200 need was only `T^{-1/14-epsilon}`, so the numerical margin of this factorable attachment is more than sufficient.

A rational-arithmetic sweep over the full open beta range verified (6.2)--(6.5).

## 7. Failed comparison interfaces

### 7.1 Direct Polymath Type III
Relative to the prime scale `P`, the physical modulus is
\[
Q=P^{1/(2\beta)},
\]
with exponent ranging from `8/9` at `beta=9/16` to `6/7` at `beta=7/12`. The Polymath direct Type-III theorem is in the much smaller-modulus regime (at most roughly `P^{2/3}` in the relevant parameterization). So direct attachment is illegal. The reciprocity orientation above bypasses, rather than repairs, that mismatch.

### 7.2 Fouvry--Shparlinski after the same reciprocity
Using only the coefficient-uniform FS Lemma 2.4 / Corollary 2.6 on the factor variables leads to a nonempty factor window only for `beta<5/9`. Since `5/9<9/16`, that route does not cross Route200's wall. Irving Lemma 3.2 is the essential stronger input.

## 8. Exact complementary divisor anatomy

Set
\[
\lambda=2\beta-1,
\qquad
u=\frac32-2\beta=\frac12-\lambda.
\tag{8.1}
\]
For `9/16<beta<7/12`,
\[
\frac18<\lambda<\frac16,
\qquad
\frac13<\nu<\frac38,
\qquad
2\lambda<\nu.
\tag{8.2}
\]

Consider a squarefree `q~N^{1/2}` with **no divisor** of exponent in `(lambda,nu)`. Then every prime divisor exponent is either `<=lambda` or `>=nu`. Because `2nu>1/2`, there is at most one `>=nu` prime.

If there were no such large prime, all prime factors would have exponent `<=lambda`. Multiply prime factors in any order until the partial product first exceeds exponent `lambda`. The preceding partial product has exponent `<=lambda`, and the new prime has exponent `<=lambda`, so the new divisor has exponent
\[
\lambda<\theta\le2\lambda<\nu,
\]
a contradiction.

Hence the no-good-divisor family is **exactly**
\[
\boxed{
q=pr,
\qquad p\text{ prime},
\qquad \log_Np\ge\nu,
\qquad \log_Nr\le\lambda,
}
\tag{8.3}
\]
with `p` unique. Conversely every such `pr` has no divisor in `(lambda,nu)`.

Thus the numerical factorability complement is a giant-prime / tiny-residual modulus anatomy, not an all-small composite family.

For a theorem with fixed margin `eta`, G471 deletes divisors in
\[
\lambda+\eta\le\theta\le\nu-\eta;
\]
the complement is (8.3) plus the two `O(eta)` transition collars. Equality lines are never silently deleted.

At the hostile top this becomes the limiting anatomy
\[
p\gtrsim N^{1/3},\qquad r\lesssim N^{1/6}.
\]
At the lower wall it is
\[
p\gtrsim N^{3/8},\qquad r\lesssim N^{1/8}.
\]

## 9. Family / sign / zero-mode ledger

- Deterministic divisor selector: exactly one selected pair `(a,b)` per good `q`; no divisor-count multiplicity.
- Physical `mu(q)` sign is kept in the bounded pair mask `Gamma(a,b)` until after reciprocity and the new modulus-average estimate.
- Selected-divisor dyadic cells: `O(log N)`.
- Type-III dyadic/Mellin/Abel cells: polylogarithmic, inherited from Route200/Route125.
- Grouped Type-III coefficient: pointwise `N^{o(1)}` only; no polynomial family restoration.
- Material frequencies: length `H=QP/N`; the Route125 prefactor cancels this length at power scale.
- Numerator: `K=Nh`, so `|K|/(ABP)=O(1)` uniformly on material frequencies.
- Coprimality `(ab,n)=1` is exactly the source inverse condition; squarefree `(a,b)=1` is retained by the pair mask.
- The Route200 obstruction is an off-zero packet. G471 makes no new sectorwise principal/zero deletion; the already-certified global zero-mode bookkeeping is not reopened.
- Fixed target `N` is never averaged.

## 10. Status

The pair-mask extension (4.1), reciprocity identity (3.1), exponent region (6.2), and complement anatomy (8.3) are proved from the stated inputs. The full Route200 attachment is a **positive candidate factorable-modulus deletion** pending independent hostile audit of the inherited smooth-amplitude/frequency normalization and the pair-mask proof transcription.

Goldbach remains OPEN.

## 11. Freeze / integrity

- Frozen `RESULT.md` SHA-256: `f67830dc522b3d3fbe577ca1b7564736d69650920cb0d5f1a821ee81117725bc`.
- Frozen after final content edits; no subsequent RESULT mutation permitted.
- Output tree validated to contain exactly `RESULT.md` and `TRACE.md`.
- Scoped Git status before completion: `?? outputs/G471/`.
- No Lean/lake; no push; no sibling RESULT/TRACE read.
