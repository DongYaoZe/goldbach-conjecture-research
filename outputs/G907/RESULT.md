# G907 RESULT — 2026 literature raid below the repaired `(1+a)` threshold

Date: 2026-09-01.  Target: one fixed adversarial sufficiently large even integer `N`.  Goldbach status: **OPEN**.

## Verdict

No primary/current theorem located through 2026-09-01 legally proves Proposition `(1+a)` for any fixed `a<1.751` on the physical once-counted Goldbach branch.

The correct repaired project benchmark is the frozen G856 threshold

`1.7510558011 < a_* < 1.7510558012`,

not the older support-capped `1.751474...` value.  At `a=1.751`, the repaired coefficient is numerically

`K(1.751)=1.9733094488...`,

so it still exceeds Runbo Li's published fixed-`N` lower coefficient `1.9728` by about

`0.0005094488`.

The most relevant external theorem is Alexandru Pascadi's 2025/2026-current preprint `arXiv:2505.00653v2`, but its theorem is **fixed-residue**, not uniform for the growing Goldbach residue `a=N`.  Pascadi explicitly remarks that analogous results for `a << x^(1+eps)` should be possible, and that the large-residue problem requires non-Archimedean input; this is a future direction, not a proved theorem in that paper.

A useful quantitative successor target emerges: if Pascadi's lower/upper linear-sieve Theorem 5.4, with

`vartheta_P(s)=min((1+s)/2,(2-3s)/2)`,

were proved in the **same growing-residue, prime-prime, lower-sieve interface** used by the repaired Bado/Lichtman transfer, then the favorable Buchstab corridor would extend from `s<19/96` to `s<1/5`.  A reproducible finite diagnostic gives

`K_P(1.751)=1.9724400551... < 1.9728`

and brackets the corresponding hypothetical crossing by

`1.75096 < a_P < 1.75097`.

Thus this precise large-residue Pascadi transfer would genuinely beat `1.751`.  It is **not currently available**.

## 1. Physical branch and comparison constant

For `1<a<2`, the once-counted bad semiprime branch is the set of representations

`N=p+rq`, with `p,r,q` prime, `r<=q`, and `r>q^(a-1)`.

Prime complements (`r=1`) are automatically good.  The legal strategy is therefore to upper-bound this bad semiprime subset once and compare it with the total fixed-target Chen count.

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), 39–61, Theorem 1.1, proves for every sufficiently large even `N`

`D_{1,2}(N) >= 1.9728 C(N) N/(log N)^2`.

This is a published fixed-target input and matches the physical normalization.  It does not by itself separate prime from balanced-semiprime complements.

## 2. Direct restricted-Goldbach sources

### Li–Liu 2026

Jiamin Li and Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, `arXiv:2606.05224v2`.

Primary theorem: Proposition `(1+1.9)` for every sufficiently large even `N`; the source remarks that more intricate parameters plus Wu's double sieve improve `1.9` to `1.894`.  Neither reaches the repaired `1.7510558...` threshold.

Status at cutoff: current arXiv v2; no withdrawal/correction defeating the theorem located.

### Bado 2026

Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, author-uploaded ResearchGate preprint, 19 Aug 2026, DOI `10.13140/RG.2.2.17384.64003`.

The manuscript claims Proposition `(1+1.768)` and records the optimized coefficient crossing `~1.7510558`, explicitly saying the numerical optimum is not used for its theorem.  No arXiv or journal version, correction, or withdrawal was located at the cutoff.  It therefore remains an unrefereed candidate source.  The project's repaired reconstruction G851–G856 reaches the optimized coefficient internally, but G907 does not promote that reconstruction to external published literature.

No direct primary `(1+a)` source below `1.751` was found.

## 3. Pascadi: strongest near-hit, but wrong residue quantifier

Alexandru Pascadi, *On the exponents of distribution of primes and smooth numbers*, `arXiv:2505.00653v2`, 29 Jun 2025.

Theorem 1.3 gives exponent `5/8-eps` for triply-well-factorable weights and `3/5-eps` for upper well-factorable linear-sieve weights, but states

`<<_{eps,A,a} x/(log x)^A`

for `a in Z\{0}`: the residue is fixed.

More directly relevant, Theorem 5.4 treats **both signs** of the well-factorable linear-sieve weights and uses

`vartheta_P(t)=min((1+t)/2,(2-3t)/2) in [1/2,5/8]`,

again with error `<<_{a,A,eps}`.  This is exactly the improved anatomy function one would like to insert into the bad-semiprime correction.

However Pascadi's own introduction explicitly distinguishes the proved fixed/small-residue results from the large-residue Goldbach range `a << x^(1+eps)`.  It says similar results should be possible there, explains the Ramanujan–Petersson-at-primes-dividing-`a` issue, and says suitable non-Archimedean analogues should recover `5/8-eps`; this is a research target, not a theorem.

Therefore substituting the physical Goldbach residue `a=N~x` into Theorem 5.4 is illegal.

## 4. Runbo Li 2026 Harman-sieve preprint

Runbo Li, *Primes in arithmetic progressions to large moduli and refinements of Harman's sieve*, `arXiv:2602.20917` (current 2026 revision).

The current source states Theorem 1.1 for **any fixed** nonzero residue `a`; it supplies bilinear/trilinear mean-value ranges, with headline exponents `9/17` and `17/32`.  The arXiv revision history/comments record corrections, including a correction to Section 2.5.2; G907 therefore uses only the current revised source, not earlier versions.

This does not supply a growing-residue fixed-Goldbach transfer and does not beat G856.

## 5. Blomer–Pascadi 2026

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, `arXiv:2607.24311v1`, submitted 27 Jul 2026.

The paper proves new bilinear bounds for complete Kloosterman sums for all moduli, with a `c^(-1/32)` saving in the critical square-root-length range.  This is genuine new spectral technology, but its theorem is not a fixed-`N` Goldbach AP theorem, not a positive bad-semiprime upper theorem, and not the lower-linear-sieve prime-prime transfer required here.  No legal direct attachment to the physical branch was found.

Status at cutoff: v1 preprint; no correction/withdrawal located.

## 6. Other Chen-type hits

Runbo Li's short-interval `p+P_r` work and recent roughness-explicit Chen-type preprints constrain where the `P_2` complement or its factors lie, but do not imply the ratio condition `r<=q^(a-1)` with `a<1.751`.  They therefore do not match the physical bad-balanced-semiprime branch and are not imported positively.

Target-averaged / exceptional-set Goldbach theorems were also rejected: G907 works at one adversarial fixed `N`, and no transfer from an average over targets was proved.

## 7. Quantitative successor theorem

Let the repaired Bado coefficient be

`K(a)=4(2-a-log(a-1)) - E(a)`.

At `a=1.751`, the reproducible G907 diagnostic gives

`K(1.751)-1.9728 = +0.0005094488...`.

Now make the **conditional technology substitution only**:

1. replace the repaired Lichtman anatomy level by Pascadi's `vartheta_P(s)`;
2. require the theorem to be uniform for the growing residue `|N|<x^(1+eps)`;
3. require it for the actual lower modified linear-sieve weight after the fixed cutoff;
4. transfer it to the same prime-prime convolution cell without changing one-count or sign chronology;
5. use `vartheta_P(s)>3s`, which on the relevant first branch is equivalent to `s<1/5`, rather than the old `s<19/96` wall.

With exactly these changes and no sign reuse, the diagnostic coefficient becomes

`K_P(1.751)=1.9724400551...`,

leaving margin about `0.0003599449`.  The sign change occurs between `1.75096` and `1.75097`.

This produces the sharpest successor target found in the raid:

> **Large-residue Pascadi/Bado transfer target.** Prove the Theorem-5.4 linear-sieve anatomy level `vartheta_P` with arbitrary logarithmic error uniformly for the growing Goldbach residue `N`, on the repaired prime-prime/lower-sieve convolution cells, preserving the fixed-cutoff coefficient arrays and all physical signs.

Such a theorem would beat `1.751`; current literature does not state it.

The diagnostic is in `pascadi_uniform_diagnostic.py` / `.txt`.  It is finite numerical evidence only, not proof of the required analytic theorem.

## Claim-status ledger

- Runbo Li `1.9728`: **literature / published / fixed-N compatible**.
- Li–Liu `(1+1.9)`: **literature / fixed-N compatible**.
- Bado `(1+1.768)`: **candidate preprint**, not promoted here.
- G856 repaired threshold `1.7510558011<a_*<1.7510558012`: **frozen project input**.
- Pascadi Theorems 1.3 and 5.4 for fixed residue: **literature/preprint theorem statements read directly**.
- Applying Pascadi Theorem 5.4 with residue `a=N~x`: **NOT LEGAL from the stated theorem**.
- Hypothetical large-residue Pascadi transfer and root `1.75096..1.75097`: **conditional candidate calculation**.
- Existing primary theorem with fixed `N` and `a<1.751`: **not found**.
- Binary Goldbach: **OPEN**.
