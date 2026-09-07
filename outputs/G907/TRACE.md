# G907 TRACE

- Read `tasks/G907.md` and `00_RESEARCH_PROTOCOL.md`; fixed adversarial even `N` and one-count/sign constraints retained.
- Located and hash-validated frozen G851, G852, G853, G854, G856. Correct live benchmark is G856: `1.7510558011<a_*<1.7510558012`; older G807 `1.751474...` is superseded.
- Primary/current web raid through 2026-09-01 covered direct `(1+a)` sources, Chen lower bounds, well-factorable/linear-sieve distribution, Harman-sieve large-modulus work, and 2026 Kloosterman improvements.
- Pascadi `arXiv:2505.00653v2` read directly. Theorem 1.3 has fixed residue with `<<_{eps,A,a}`. Theorem 5.4 handles both upper/lower well-factorable linear-sieve weights and defines `vartheta(t)=min((1+t)/2,(2-3t)/2)`, again fixed residue. Introduction explicitly says large-residue `a<<x^(1+eps)` analogues should be possible but require non-Archimedean technology; not a theorem.
- Runbo Li `arXiv:2602.20917` current PDF read directly. Theorem 1.1 says `for any fixed a`; current revision comments record corrections to earlier versions, so only current source is admissible.
- Blomer–Pascadi `arXiv:2607.24311v1`: complete-Kloosterman bilinear theorem, no direct physical bad-semiprime/AP interface.
- Direct source status: Li–Liu v2 gives `(1+1.9)`; Bado Aug-2026 ResearchGate preprint claims `1.768`, optimized `~1.7510558` only as numerical diagnostic; no current direct theorem below `1.751` found.
- Wrote standard-library finite diagnostic `pascadi_uniform_diagnostic.py`. Current repaired formula at `a=1.751` gives `K-1.9728=+0.000509448811`.
- Conditional technology experiment: transplant Pascadi `vartheta_P` into the same growing-residue prime-prime/lower-sieve interface and extend the natural `vartheta_P(s)>3s` corridor to `s<1/5`. Diagnostic gives `K_P(1.751)-1.9728=-0.000359944865` and sign bracket `1.75096` (positive) / `1.75097` (negative). This proves only that the stated successor theorem would be numerically sufficient; the theorem itself is open.
- No target averaging was used as evidence for one fixed `N`; no sign erased by an absolute norm was reused.
- Goldbach remains OPEN.
