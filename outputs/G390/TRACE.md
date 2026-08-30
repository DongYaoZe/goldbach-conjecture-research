# G390 TRACE — blind hostile duplicate of theorem-good-prime selector

Date: 2026-08-30
Durable child: `goldbach-g390-260830`
Logical session: `s_87a1ff6f5558c49b96bcda9f`

## BLIND PROVISIONAL DERIVATION — written before reading G385 RESULT/TRACE

I have **not** read `outputs/G385/RESULT.md` or `TRACE.md` before this section was durably written.

Read independently before the provisional verdict:
- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G390.md`;
- parent Route153;
- G380/G381/G382 as explicitly permitted by the task;
- primary Fouvry–Shparlinski 2011 Lemmas 2.3–2.4 / Corollary 2.6 from the cached primary text (printed pp.294–296).

No Lean/lake. No push. Project writes are confined to `outputs/G390`.

Goldbach remains OPEN.

## 1. Problem formulation

Route153 proves fixed-power bounds for **tagged peeled-prime components** in certified dyadic prime ranges. The exact squarefree coefficient, however, is a function of the whole modulus `u`. A whole-anatomy upgrade needs an exact identity supported only on theorem-good prime divisors, without creating an outer-prime-dependent inner coefficient that violates Fouvry–Shparlinski Lemma 2.4.

Fix one dyadic `u\asymp M=N^\beta` cell and a fixed positive margin `eta` from all Route153 theorem boundaries. Let `G=G_{beta,eta,N}` be the deterministic set of genuine primes lying in the union of those dyadic prime blocks which are entirely inside the hostile-certified Route153 direct-FS region with margin `eta`.

For squarefree `n`, define
\[
\omega_G(n):=\#\{p\mid n:p\in G\}.
\]
The anatomy of interest is
\[
\boxed{u\text{ squarefree},\qquad \omega_G(u)\ge1.}
\tag{1.1}
\]
Boundary-collar primes not in `G` remain outside the promoted statement.

## 2. Uniform-good-divisor partition: exact identity

On squarefree support,
\[
\kappa(u)=(-2)^{\omega(u)}
\]
and, for every prime divisor `p|u`,
\[
\kappa(u/p)=(-2)^{\omega(u)-1}=-\frac12\kappa(u).
\]
Hence if
\[
k:=\omega_G(u)\ge1,
\]
then
\[
\sum_{\substack{p\mid u\\p\in G}}\kappa(u/p)
=k\left(-\frac12\kappa(u)\right).
\]
Therefore the following identity is exact:
\[
\boxed{
\kappa(u)
=-\frac2{\omega_G(u)}
\sum_{\substack{p\mid u\\p\in G}}\kappa(u/p),
\qquad \omega_G(u)\ge1.
}
\tag{2.1}
\]
This is an exact partition of unity over **all theorem-good prime divisors**, with equal weight `1/k`. No unique prime selector is chosen.

This already refutes the naive objection that a modulus appearing under several good prime tags must necessarily be overcounted: the multiplicity is normalized exactly.

## 3. The denominator separates exactly by a beta integral

Write
\[
u=pr,\qquad p\in G,\qquad p\nmid r.
\]
Then
\[
\omega_G(u)=1+\omega_G(r).
\]
Use the exact identity
\[
\boxed{
\frac1{1+m}=\int_0^1 x^m\,dx\qquad(m\ge0).
}
\tag{3.1}
\]
Substituting (3.1) into (2.1) gives the exact squarefree identity
\[
\boxed{
\kappa(u)1_{\omega_G(u)\ge1}
=-2\int_0^1
\sum_{\substack{pr=u\\p\in G\\p\nmid r}}
\kappa(r)x^{\omega_G(r)}\,dx.
}
\tag{3.2}
\]
For every fixed `x\in[0,1]`, the residual arithmetic sequence is
\[
\boxed{
\beta_r^{(x)}
=\mu^2(r)\kappa(r)x^{\omega_G(r)}1_{r\asymp R}.
}
\tag{3.3}
\]
Crucially, (3.3) depends on `r`, `x`, `N`, and the fixed global good-prime set `G`, but **not on the outer prime `p`, not on the modulus `q`, and not on the Poisson frequency**.

Moreover
\[
|\beta_r^{(x)}|\le|\kappa(r)|\le\tau(r)=N^{o(1)}
\]
uniformly in `x`.

This is exactly the coefficient architecture required by the Fouvry–Shparlinski Lemma-2.4 route.

## 4. Physical transformed sum and legal FS attachment

Insert (3.2) directly into the primitive squarefree Route125/Route153 transformed component before choosing any tagged prime. On one outer prime dyadic block `p\asymp P=N^\tau` wholly contained in `G`, and one residual block `r\asymp R=N^{\beta-\tau}`, the nonzero Poisson phase is
\[
e_q(Nj\overline{pr}),
\qquad q\asymp Q=N^{1/2}.
\]
For fixed `x`, the exact arithmetic inner coefficient is (3.3).

The exact post-Poisson smooth amplitude still depends on `(q,p,r,j,N)`. G381's bounded-variation/Abel lemma applies unchanged: analytic `r`-dependence is converted into the source's allowed variable cutoffs `M_ell`, while the arithmetic sequence (3.3) stays fixed.

After the inner signed absolute value is formed, the outer restriction `p prime`, `p\in G`, `p\asymp P` may be enlarged to the complete integer outer interval required by Lemma 2.4. The new partition has no extra `log p` coefficient; outer smooth/logarithmic factors inherited from Route125 are only polylogarithmic and are discarded at this stage exactly as in Route153/G381.

For each `x`, the Lemma-2.4 bound is identical in power to Route153 because `||beta^(x)||_infty<=N^{o(1)}`. Integrating the resulting nonnegative upper bound over `0<=x<=1` costs exactly a factor at most one. Thus **there is no selector family loss at all**.

## 5. p|r diagonal

Identity (3.2) has the exact squarefree condition `p\nmid r`. To fit the fixed inner coefficient architecture, remove that restriction, apply FS to the unrestricted family, and subtract the added `p|r` diagonal exactly as in G380/G381.

Since
\[
0\le x^{\omega_G(r)}\le1,
\]
the diagonal is no larger than the already-certified Route153 diagonal. On a `P=N^tau` block its physical size is
\[
\ll N^{1/2+\beta-\tau+o(1)}.
\]
Every fixed-margin Route153 block has
\[
\tau>\beta-\frac12,
\]
so this remains power-saving. The `x` integral costs at most one.

## 6. Dyadic margins, logs, fixed N, and restoration

### Good-set boundaries

`G` is defined only from prime dyadic blocks a fixed positive exponent distance from all Route153 boundaries. Hence the tagged FS saving has one uniform fixed power `delta(beta,eta)>0` over every block in `G`. Equality lines and shrinking boundary collars are not promoted.

### Number of prime blocks

The good region uses `O(log N)` ordinary dyadic prime blocks. Summing their fixed-power bounds costs only a logarithm.

### Inner residual blocks / product support

For fixed outer `P`, the condition `pr\asymp M` is handled by the same dyadic support and variable-cutoff/Abel mechanism already hostile-certified in G381. No new selector dependence enters the inner arithmetic sequence.

### Poisson frequencies

The material frequency/prefactor restoration is exactly Route153/G381. The auxiliary `x` integration does not alter Fourier decay or frequency length.

### Fixed adversarial N

The phase numerator remains `Nj`. On the primitive component `(Nj,q)=1`, FS maximizes over primitive numerators. `N` is fixed throughout; the selector `G` may depend deterministically on the fixed scales `(N,beta,eta)` without creating any target average.

### q-family and signs

The squarefree `q` support and `mu(q)` sign are discarded only after the q-level absolute value, as in Route153. The integral representation does not alter this order.

## 7. Other selectors tested

### 7.1 Largest-good-prime selector — exact but theorem-hostile

Choosing the largest theorem-good prime divisor gives a unique exact tag, but then the residual `r` must contain no good prime larger than the outer `p`. The inner coefficient acquires an outer-`p`-dependent prime-factor cutoff. That is not a fixed sequence of the Lemma-2.4 type and is not repaired by the source's magnitude cutoff `M_ell`.

### 7.2 Deterministic first-crossing selector — exact but theorem-hostile

A first-crossing product or first-crossing prime rule similarly introduces a cross-condition between selected and unselected prime sets. It is useful for anatomy (cf. G386) but does not preserve the exact FS fixed-inner-sequence interface.

### 7.3 Log-weighted good-prime partition — also works

Define
\[
L_G(u)=\sum_{p\mid u,p\in G}\log p.
\]
For `L_G(u)>0`, squarefreeness gives the exact identity
\[
\kappa(u)
=-\frac2{L_G(u)}
\sum_{p\mid u,p\in G}\kappa(u/p)\log p.
\]
Since for `u=pr`
\[
\frac1{\log p+L_G(r)}
=\int_0^\infty p^{-t}e^{-tL_G(r)}dt,
\]
the inner coefficient again separates as `kappa(r)e^{-tL_G(r)}`. This is legal, but the uniform-count identity (2.1)–(3.2) is simpler and has a compact unit-length integral.

### 7.4 Randomized / weighted selectors

More generally, any positive additive good-prime weight can be normalized and separated by a Laplace transform. Bernoulli divisor partitions are also exactly separable before imposing a good-length restriction. These formulations are unnecessary once the equal-weight beta-integral selector is available.

## 8. Exact anatomy promotion theorem

### Lemma G390.A — uniform-good-prime selector promotion

Fix a primitive squarefree Route153 dyadic `u\asymp N^beta` cell and a set `G` of prime dyadic blocks on which the Route153 tagged-prime estimate holds with one uniform fixed-power margin. Then the entire sub-anatomy
\[
\boxed{\omega_G(u)\ge1}
\]
obeys the same fixed-power deletion, up to `N^{o(1)}` dyadic/smooth losses.

More precisely, replacing `kappa(u)1_{omega_G(u)>=1}` by the exact integral identity (3.2), applying G381's weighted FS reduction for each `x`, using Route153 on every good `P` block, subtracting the `p|r` diagonal, restoring all material frequencies, then integrating `x` and summing good dyadic blocks gives
\[
\boxed{\mathcal C_G(N)\ll N^{1-\delta'}}
\]
for some `delta'>0` depending only on the fixed exponent margins, uniformly for every fixed adversarial even `N` on the primitive numerator/reduced squarefree component.

This is an **anatomy theorem**, not merely a tagged-component theorem.

## 9. What remains outside this promotion

G390.A does not delete:
- squarefree `u` with **no** theorem-good prime divisor;
- prime tags in transition/boundary collars excluded from `G`;
- nonprimitive numerator frequencies;
- nonreduced gcd layers;
- squarepart / `u=1` layers.

Those are separate obligations. In particular, the G386 deep-small anatomy has `omega_G(u)=0` by construction and is untouched by this selector promotion.

## 10. Finite checker

`outputs/G390/checker.py` verifies the exact equal-weight identity for every pattern with up to nine squarefree prime factors and every nonempty choice of good-prime subset. It also checks the beta-integral exponent `omega_G(r)=k-1` after fixing one good outer prime.

Checker status will be rerun before freeze.

## 11. BLIND PROVISIONAL VERDICT

**POSITIVE.** A deterministic unique-prime selector is unnecessary. The equal-weight partition over all theorem-good prime divisors, combined with the exact beta-integral
\[
1/k=\int_0^1x^{k-1}dx,
\]
turns the apparent multiplicity denominator into a one-variable residual coefficient and preserves the exact Fouvry–Shparlinski arbitrary-inner-coefficient interface.

Therefore fixed-power Route153 tagged estimates **do upgrade to deletion of the entire primitive squarefree anatomy containing at least one theorem-good prime divisor**, with fixed margins and the already-known `p|r`/frequency/smooth restorations.

This provisional conclusion was written before opening G385.


## 12. Post-blind comparison with G385

Only after Sections 1–11 above had been durably written did I read `outputs/G385/RESULT.md` and `TRACE.md`.

G385 independently reaches the same positive selector theorem. Its frozen RESULT SHA-256 is

`6b1eac92b741be068e9671e20cd185f000cf1358a10d09bbe1e972546f43bb4c`.

The comparison reveals one simplification of the blind proof, not a change of verdict. From
\[
\lambda_p(u)=\frac{1_G(p)}{\Omega_G(u)}
\]
and `u=pr` with good `p`, one immediately has
\[
\boxed{\lambda_p(pr)=\frac1{1+\Omega_G(r)}.}
\]
Therefore the residual coefficient may be taken directly as
\[
\boxed{\beta_r^{(G)}=\mu^2(r)\frac{\kappa(r)}{1+\Omega_G(r)},}
\]
which is already independent of outer `p`, `q`, and the Poisson frequency. The beta-integral representation in the blind derivation is valid but unnecessary; it supplies an alternate continuous tensorization.

The post-blind comparison also agrees on all hostile checks:

- raw largest-prime and first-crossing selectors create moving outer-dependent prime-factor thresholds and are not literal Lemma-2.4 coefficients;
- equal weighting over all theorem-good divisors is an exact partition of unity;
- positive additive/log weights admit a Laplace tensorization;
- the `p|r` diagonal is no larger than the Route153 diagonal and is fixed-power small on every good cell;
- fixed `N`, dyadic boundary margins, material frequencies, and the complete q-family restore exactly as in G381/Route153;
- the theorem upgrades only the primitive squarefree sub-anatomy with at least one good prime, leaving the no-good small core and other gcd/squarepart/nonprimitive layers open.

Thus the independent G390 provisional positive verdict is confirmed and strengthened to the direct coefficient formula above. No mathematical contradiction with G385 was found.
