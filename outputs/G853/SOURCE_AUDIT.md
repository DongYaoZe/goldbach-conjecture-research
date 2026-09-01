# G853 SOURCE AUDIT

Cutoff: 2026-09-01.

## 1. Positive external source

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522v1 (submitted 30 Aug 2023).

Primary source used locally: `literature/lichtman_2309.08522_source.tar`.

SHA-256:

`A9DDB5EB9B402AA9B934DFDF5CF8F347BEA64DBD2C82B6DD58299AC144A8425F`.

The archive contains the author TeX `primesAPGold2.tex`. The statements below were read directly from that TeX, not imported from a secondary summary. A current arXiv status check on 2026-09-01 still shows only submission v1 and the normal PDF/HTML/TeX links; no withdrawal notice was found.

## 2. Lichtman Proposition 5.2 interface

The author TeX block labelled `proposition:MainProp` states the convolution estimate used by the Bado Type-II branch. In the Bado/G800 numbering map this is Lichtman Proposition 5.2.

For `NM \asymp x`, it assumes

1. `Q1 < N x^{-epsilon}`;
2. `N^2 Q2 Q3^2 < x^{1-8epsilon}`;
3. `a^theta N Q1 Q2^5 Q3^2 < x^{2-15epsilon}`;
4. `(N Q3/Q2)^{2theta} N Q1 Q2^5 Q3^2 < x^{2-15epsilon}`.

It also requires both convolution coefficient sequences to be 1-bounded; the short one is Siegel-Walfisz and supported on integers all of whose prime factors exceed `z0=x^{1/(log log x)^3}`. The three modulus coefficient sequences are 1-bounded. The estimate is uniform for `0<|a|<x^{1+epsilon}` and gives arbitrary logarithmic saving.

The exact source lines inspected in `primesAPGold2.tex` were 1176--1194.

G853 uses only these stated range inequalities and residue uniformity. It does **not** claim to repair the separate two-log or divisor-bounded normalization interfaces.

## 3. Lichtman Proposition 3.2 interface

The author TeX block labelled `proposition:DoubleDivisor` is the complementary two-large-variable estimate, mapped by the Bado/G800/G809 audit to Lichtman Proposition 3.2.

It assumes

- `N1,N2 >= x^{3epsilon}`;
- `N1 N2 M \asymp x`;
- `Q <= (x/M)^{2/3-3epsilon}`.

The two long variables are `z0`-rough; the residual coefficient `alpha_m` may be divisor-bounded. The theorem is uniform over every nonzero residue `a` (with `(a,q)=1` inside the modulus sum), and explicitly allows one extra factor `log n1`.

The exact source lines inspected were 516--529.

Again, G853 uses only the range theorem. The existence of two Heath--Brown logarithms in the double expansion is a different interface defect and is outside this task.

## 4. Heath--Brown decomposition/source provenance

The exact double Heath--Brown variable geometry used by G853 was re-read directly from Bado's current author-uploaded preprint, Lemma 4.4 and Proposition 4.5: each of the two `k=3` expansions has at most six factor variables, and the no-medium alternative has one large variable from each expansion with at most ten residual factors. G800 was used as hostile guidance and as the pointer to the lower-endpoint defect, but G853 does not rely on G800 having frozen/hash-valid status. G853 changes only the scale classification threshold; it does not alter the Heath--Brown identity, its signs, or the one-count.

The Bado object under repair is Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, author-uploaded ResearchGate preprint dated 19 Aug 2026, DOI `10.13140/RG.2.2.17384.64003`. The current source page checked on 2026-09-01 still exposes the author full text and the same preprint date. Bado is not treated as an imported positive theorem here; it is the proof packet being repaired.

## 5. Dependency-gate chronology

The G853 task packet specifically forbids positive use of G824/G830 unless they later become freeze/hash-valid before the dependency gate.

At G853's dependency gate:

- `outputs/G824/RESULT.md` was read-only, but no `RESULT.sha256` sidecar was present. It was therefore not used positively.
- `outputs/G830/RESULT.md` was still writable and had no `RESULT.sha256` sidecar. It was therefore not used positively.

No conclusion in G853 depends on either result.

## 6. Internal guidance and corroboration

- `outputs/G800/RESULT.md`, SHA-256 observed at read time:
  `3b6bccab19a9b760ac8be755f33f4c6b63b65a90f7cbef859dd0751da2d81ac5`.
  It was read as prior hostile guidance and identifies the exact `nu in [epsilon,2epsilon)` defect. Because no `RESULT.sha256` sidecar was present at the G853 check, the load-bearing geometry and endpoint statements were independently rechecked against Bado's current author full text and Lichtman's primary TeX.
- `outputs/G809/RESULT.md` was used only to corroborate the proposition-number/source map. G853 independently read the primary Lichtman TeX and Bado source for the positive inequalities and mapping.

## 7. Source-audit verdict

The endpoint repair proved in G853 is attached directly to the literal hypotheses of Lichtman Propositions 5.2 and 3.2. The cited source theorem remains active as arXiv:2309.08522v1 at the cutoff. The repair is therefore source-legal **for the exponent/range interface only**. It does not by itself certify all of Bado Proposition 4.5, because the independent log-normalization and coefficient-truncation obligations remain separate modules.
