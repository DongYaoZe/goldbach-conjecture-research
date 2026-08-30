# G390 RESULT — theorem-good tagged prime components do promote to whole primitive squarefree anatomy by an exact equal-weight selector

Date: 2026-08-30
Durable child: `goldbach-g390-260830`

## Verdict

**POSITIVE HOSTILE DUPLICATE. The component-to-anatomy selector obstruction is solved on the primitive squarefree peel. Goldbach remains OPEN.**

Let `G` be any deterministic union of prime dyadic cells on which the hostile-certified Route153 direct Fouvry–Shparlinski component holds with one fixed positive power margin. For squarefree `u`, define
\[
\Omega_G(u)=\#\{p\mid u:p\in G\}.
\]
Then every squarefree fiber with at least one theorem-good prime divisor admits the exact identity
\[
\boxed{
\kappa(u)1_{\Omega_G(u)>0}
=-2\sum_{\substack{p\mid u\\p\in G}}
\frac{\kappa(u/p)}{\Omega_G(u)}.
}
\tag{1}
\]
Indeed on squarefree support `\kappa(u)=-2\kappa(u/p)` for every `p|u`, so the right-hand side is just the equal-weight average of the same exact identity over all good divisors.

Now write `u=pr` with `p\in G` and `p\nmid r`. Then
\[
\Omega_G(pr)=1+\Omega_G(r),
\]
so the residual coefficient becomes
\[
\boxed{
\beta_r^{(G)}
=\mu^2(r)\frac{\kappa(r)}{1+\Omega_G(r)}.
}
\tag{2}
\]
This is the decisive point: (2) is **completely independent of the outer prime `p`**, the modulus `q`, and the Poisson frequency. Moreover
\[
|\beta_r^{(G)}|\le|\kappa(r)|\le\tau(r)=N^{o(1)}.
\]
Therefore it fits the literal arbitrary-inner-coefficient slot of Fouvry–Shparlinski Lemma 2.4.

G381's bounded-variation/Abel reduction of the exact Route125 post-Poisson amplitude applies unchanged: all analytic `(q,p,r,j,N)` dependence is absorbed into the source's variable cutoffs, while the arithmetic sequence (2) remains fixed. Hence each theorem-good tagged `P` block has the same fixed-power bound as Route153 after replacing `\kappa(r)` by (2).

Summing the `O(\log N)` good prime blocks therefore deletes the **entire primitive squarefree sub-anatomy**
\[
\boxed{\Omega_G(u)>0.}
\tag{3}
\]
Hard small tags of the same `u` receive selector weight zero; they no longer survive merely because the original all-prime logarithmic peel also contained them.

## Exact selector theorem

### Lemma G390.A — equal-weight good-prime promotion

Fix a primitive squarefree `u\asymp N^\beta` cell and a deterministic union `G` of prime dyadic blocks. Assume that every block in `G` has a fixed-power tagged-prime estimate uniform for all residual sequences `c_r` with `|c_r|\le N^{o(1)}`, with the inherited Route125 smooth weights and fixed adversarial target `N`.

Then the complete contribution from squarefree `u` satisfying `\Omega_G(u)>0` has a fixed-power saving.

**Proof.** Use (1), group by the outer good prime `p`, and use (2) as the residual coefficient. It is one fixed inner sequence and has subpower sup norm. Apply the tagged theorem blockwise, then sum the logarithmically many good blocks. The exact squarefree condition `p\nmid r` is restored by subtracting the diagonal. ∎

For Route153, the coefficient-uniformity required by the lemma is exactly the primary Fouvry–Shparlinski Lemma-2.4 interface certified by G381.

## `p|r` diagonal

The exact reindexing has `p\nmid r`. Remove this condition before the FS call and subtract the added diagonal. Since the selector factor in (2) has absolute value at most `|\kappa(r)|`, the diagonal is no larger than the already-audited Route153 diagonal. On a cell `P=N^\tau`, `R=N^{\beta-\tau}` its physical scale is
\[
\boxed{N^{1/2+\beta-\tau+o(1)}.}
\]
Every Route153-good cell satisfies `\tau>\beta-1/2` with fixed margin, so this is power-saving.

## Boundary, log, frequency, q-family, and fixed-N audit

- `G` is defined only from dyadic prime blocks lying a fixed positive distance inside the certified Route153 windows. Equality lines and theorem-boundary collars are not promoted.
- The number of good prime dyadic blocks is `O(\log N)`.
- Product support `pr\asymp M`, exact logarithmic weights, and post-Poisson smooth dependence are handled by the already-certified G381 bounded-variation / variable-cutoff mechanism.
- Material Poisson frequencies and their prefactor restore exactly as in Route153; the selector introduces no new frequency family.
- On the primitive component the phase numerator remains `Nj`, and Fouvry–Shparlinski maximizes over primitive numerators. The even Goldbach target `N` stays fixed; no target average is introduced.
- The squarefree `q` support and `\mu(q)` sign are discarded only after q-level absolute values, exactly as in Route153.

## Requested selector stress tests

### Uniform-good-divisor selector — succeeds

This is (1). It is exact and, after `u=pr`, immediately gives the p-independent coefficient (2). No tensor approximation is needed.

An alternative exact representation is
\[
\frac1{1+\Omega_G(r)}=\int_0^1x^{\Omega_G(r)}dx,
\]
so the same proof may be written as a continuous tensorization with inner coefficient `\kappa(r)x^{\Omega_G(r)}`. This was the independent blind G390 derivation before G385 was opened.

### Largest-good-prime selector — raw form fails the literal interface

Choosing the unique largest good prime gives inner condition
\[
1_{P^+(r)<p},
\]
which depends on the outer prime. It is not one fixed Lemma-2.4 coefficient. Interlacing prime sets give triangular incidence matrices of arbitrarily growing rank, so there is no cheap exact finite discrete tensorization of this raw selector.

### First-crossing selector — raw form fails for the same reason

A deterministic first-crossing rule produces a moving prime-factor threshold on the residual. This is useful for the deep-small anatomy of G386 but not a literal fixed-inner-sequence FS coefficient.

### Log-weighted selector — succeeds after exact Laplace separation

For
\[
L_G(u)=\sum_{p\mid u,p\in G}\log p,
\]
one has the exact identity
\[
\kappa(u)
=-\frac2{L_G(u)}
\sum_{p\mid u,p\in G}\kappa(u/p)\log p.
\]
For `u=pr`,
\[
\frac1{\log p+L_G(r)}
=\int_0^\infty p^{-t}e^{-tL_G(r)}dt,
\]
so outer and inner dependence tensorize exactly. This is legal but less economical than the equal-weight selector.

### Randomized/weighted selectors — exact expectation, no probabilistic error

Uniform random choice among the good divisors has selection probability `1/\Omega_G(u)`, exactly reproducing (1). More general positive additive weights admit the Laplace identity
\[
\frac{w(p)}{w(p)+W_G(r)}
=\int_0^\infty w(p)e^{-tw(p)}e^{-tW_G(r)}dt.
\]
Thus the useful randomized viewpoint has an exact deterministic integral representation.

## Anatomy consequences

Because Route153 is now hostile-certified, G390 upgrades its tagged component theorem to the following **proved primitive-squarefree anatomy statement**:

> Any primitive squarefree `u\asymp N^\beta` containing at least one prime divisor whose dyadic scale lies a fixed distance inside a Route153 good window is deleted as a whole `u`-fiber.

For `1/2<\beta<4/7`, the direct-FS good union is
\[
3\beta-\frac32<\tau<\frac32-2\beta.
\]
Hence a surviving primitive squarefree fiber has no prime factor in that interval, apart from reserved theorem-boundary collars.

When combined with the already-certified Baker/Route143 tagged cells, the same equal-weight selector applies because their residual restoration is absolute and the factor `1/(1+\Omega_G(r))\le1` can only help. In particular, in the first integrated post-BC strip
\[
\boxed{\frac{10}{19}<\beta<\frac{15}{28}},
\]
where the current tagged map controls every scale
\[
\tau>3\beta-\frac32,
\]
the surviving primitive squarefree anatomy is forced into
\[
\boxed{P^+(u)\le N^{3\beta-3/2+\varepsilon}}
\]
for any fixed reserved theorem margin `\varepsilon>0`. This is exactly the very-small smooth core attacked by G386.

Thus the G386 residual is now the **true no-good anatomy**, not merely a bookkeeping artifact of the all-prime peel.

## Blind duplicate status

G390 wrote its full provisional positive derivation into `TRACE.md` before reading G385, as required. Only afterward were G385 RESULT/TRACE opened.

Post-blind comparison found exact agreement on the equal-weight selector, outer-prime independence, `p|r` correction, weighted/Laplace variants, and component-to-anatomy conclusion. The only sharpening from G385 is that the direct formula (2) makes the beta-integral used in the blind derivation unnecessary.

G385 frozen RESULT SHA-256:
`6b1eac92b741be068e9671e20cd185f000cf1358a10d09bbe1e972546f43bb4c`.

## Classification

- Fouvry–Shparlinski Lemmas 2.3–2.4: **literature, primary checked**.
- Route153 tagged prime component: **hostile-certified imported theorem**.
- equal-weight partition identity (1): **proved lemma**.
- direct p-independent residual coefficient (2): **proved lemma**.
- component-to-anatomy Lemma G390.A: **proved from Route153's coefficient-uniform interface**.
- largest-prime / first-crossing raw insertion: **refuted as a literal fixed-inner-coefficient attachment**.
- weighted/log Laplace selector: **proved exact tensorization identity**.
- all primitive squarefree anatomy containing at least one good prime: **DELETED with fixed power**.
- no-good very-small smooth core: **OPEN; localized to G386-type target**.
- nonprimitive, nonreduced, squarepart, `u=1`: **outside scope / still separate**.
- Goldbach conjecture: **OPEN**.

## Reproducibility

`outputs/G390/checker.py` verifies the equal-weight kappa identity for every nonempty good-subset pattern through nine squarefree prime factors, the direct `1+\Omega_G(r)` outer-prime independence, and a full-rank moving-threshold witness for the raw unique-prime selector family.
