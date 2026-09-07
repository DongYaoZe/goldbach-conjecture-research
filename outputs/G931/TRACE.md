# G931 TRACE

## 2026-09-01 — intake and dependency gate
- Read `tasks/G931.md` and `00_RESEARCH_PROTOCOL.md`; writes confined to `outputs/G931`.
- Started durable logical session `s_cae3d411b3719907f8d1652b` and a five-step Goal plan.
- Verified G872 and G828 are frozen/read-only and SHA-256-valid. No unfinished sibling result was promoted.
- Recovered the fixed-adversarial-N G872 pretrace, including the physical `mu(v)mu(d)/phi(v)` chronology, centered G828 semiprime vector, and top `v=1` mandatory test.

## 2026-09-01 — primary-source audit
- Cached and read current primary TeX for Hu--Petrow--Young 2026, Humphries--Yang arXiv:2606.11451v1, Pascadi arXiv:2511.08445, and Blomer--Pascadi arXiv:2607.24311v1.
- HPY final source states that `nu(p^c)1_{ZK_0(p^c)}` is the orthogonal projection onto `V^{K_0(p^c)}` and that the unramified local test projects onto `V^{K_p}`.
- Current arXiv status check confirms Blomer--Pascadi 2607.24311 remains v1 (submitted 2026-07-27). HPY is the final published Forum of Mathematics, Sigma article.

## 2026-09-01 — concrete cross-level kernel
- Proved prime-by-prime that for squarefree levels the classical projectors satisfy `P_d1 P_d2=P_gcd(d1,d2)`, using `V^{K_p} subset V^{K_0(p)}` and the algebra of nested orthogonal projections.
- Derived the exact signed common-ambient quadratic identity `||sum mu(d)c_d P_d X_d||^2 = sum mu(d1)mu(d2)c_d1 conj(c_d2)<X_d1,P_gcd X_d2>`.
- Identified its spectral support: only representations of conductor dividing `gcd(d1,d2)` survive. Thus distinct exact-conductor new spectra do not cross-couple; all off-diagonal interaction is shared-old spectrum.
- Recorded the aligned common-unramified-vector counterexample showing that projector geometry alone cannot force a log gain for arbitrary d-dependent vectors.

## 2026-09-01 — current Kloosterman/reciprocity obstruction
- Audited Blomer--Pascadi Theorem 5.5 at the unavoidable top additive cell `A~d`, with `M=H=d^eta`, `N=d`, `1/7<eta<1/6`. One theorem component is `(1+d^eta)^(1/16)`, so the arbitrary-vector theorem is non-saving there.
- Checked their Theorem 5.7: the term `N^(1/2)/d^(1/2)=1` is neutral on the same cell.
- The favorable first Theorem-5.5 component has exponent `3 eta/16 - 1/32`, ranging from `-1/224` to `0`; it cannot overcome the separate positive-loss component.
- Audited Humphries--Yang: its regularized spectral reciprocity concerns fixed conductor data and fixed automorphic inputs with Hecke amplification, not moving squarefree levels carrying a different centered semiprime vector for every modulus.

## 2026-09-01 — diagnostics and disposition
- Added `CHECKER.py` and `checker.txt`. Diagnostics verify the nested-projector/gcd identity in a tensor model, the signed quadratic expansion, and the exact Blomer--Pascadi endpoint exponent arithmetic.
- Main mathematical disposition: G931 constructs the requested non-diagonal kernel but proves no fixed log gain. The sharp successor is a Mobius covariance theorem for the actual semiprime-generated vectors inside the gcd/shared-old kernel, especially the `A~d` cell.
- M2 and binary Goldbach remain OPEN.
