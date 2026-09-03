# Static manuscript check report — 2026-09-03

Local TeX compilation was **not** run, by explicit project instruction. This checkpoint used only source-level consistency checks.

## Checks performed

For each `main.tex`:

- exactly one `\begin{document}` / `\end{document}` pair;
- all `\begin{...}` / `\end{...}` environment counts balanced;
- brace scan balanced after removing TeX comments and ignoring escaped characters;
- no duplicate `\label{...}` keys;
- every `\ref`, `\eqref`, `\cref`, `\Cref`, `\autoref`-family key resolves to a local label;
- every explicit `\cite{...}` key resolves to a local `\bibitem`;
- no duplicate bibliography keys;
- no unresolved `TODO`, `FIXME`, `TBD`, or `PLACEHOLDER` markers;
- no unexpected control characters.

All three manuscripts pass these static checks.

## File results

### Long exploration draft

`goldbach_exploration_2026/main.tex`

- lines: 703
- bytes: 47,079
- SHA-256: `00d68e82e82004b5a0a426eaeba5e604bb610cd661cc4965a9151e11ad672af6`
- labels: 18
- cross-references: 17, all resolved
- citations: 6 explicit citation uses; all keys resolved
- bibliography items: 12
- environment/brace/TODO/control-character checks: PASS

### Restricted-Goldbach theorem draft

`restricted_goldbach_2026/main.tex`

- lines: 608
- bytes: 24,730
- SHA-256: `6fd5fc7e446d233562b82cbf91bb496a7b6929789952b7f72ec5dce7899948a7`
- labels: 21
- cross-references: 25, all resolved
- citations: 5 explicit citation uses; all keys resolved
- bibliography items: 5
- environment/brace/TODO/control-character checks: PASS

### Structural reductions/barriers draft

`structural_goldbach_barriers_2026/main.tex`

- lines: 507
- bytes: 28,060
- SHA-256: `541f5d42c8e4b3a0eb500364761d272d0b8009baed1d990de63adf152969812c`
- labels: 25
- cross-references: 12, all resolved
- citations: 3 explicit citation uses; all keys resolved
- bibliography items: 9
- environment/brace/TODO/control-character checks: PASS

## Mathematical-status check

Static text review also preserves the project status firewall:

- Route434 / exponent `1.75105467531` is the maintained literature-dependent internal restricted theorem;
- `1.75103497` (G1026) and `1.75099` (G1032) remain explicitly labelled candidates pending independent hostile review;
- U1/M2/H4/M1/I30 successor covariance estimates are stated as open theorem targets, not proved claims;
- every manuscript explicitly states that binary Goldbach remains open.

## Limitation

This report is **not** a TeX-engine build certificate. It does not test font/package availability, page layout, overfull boxes, or engine-specific warnings. Those checks are intentionally deferred because this checkpoint forbids local compilation.
