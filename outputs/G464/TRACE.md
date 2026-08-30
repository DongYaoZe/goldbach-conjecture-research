# G464 TRACE

- Started fresh durable logical session `s_1c5fa0b78a7c24e8a7bbf7c6` and bound `goldbach-g464-260830`.
- Read `tasks/G464.md` and `00_RESEARCH_PROTOCOL.md`. No sibling-blindness requirement is stated in this task.
- Read parent Routes188, 185, 196, 198, 199 and G452's Route198 source result to recover the exact fixed-N signed q×h Type-II target and exponent normalization.
- Primary Irving source independently inspected from cached `outputs/G451/sources/irving2013.txt`: Lemma 2.3, Lemma 3.1 proof, Lemma 3.4, Theorem 1.1/Vaughan architecture.
- Primary FKM source independently inspected from cached `outputs/G442/sources/fouvry_kowalski_michel_1211.6043.pdf`: Theorem 1.7, Remark 4.2 (Möbius proof uses the same architecture), Section 3 / Theorem 1.17 correlation proof, and Section 4 decomposition.
- Primary-source proof finding: Irving obtains Cayley energy only after a fixed-q even absolute moment; this eliminates the physical q-sign before q-averaging. A global moment preserving mu(q) mixes q_1,...,q_{2k} and has no single-modulus orthogonality.
- Primary-source proof finding: FKM preserves Möbius only with the trace modulus fixed prime p. Prime-side Vaughan factorization changes p to a varying composite lm, so the finite-field trace Type-II theorem no longer attaches. Applying FKM first forces later trivial restoration of p.
- Derived h-Parseval ledger: U <= Q E^(1/2)/sqrt(H). Ideal diagonal E=QP gives exactly Q^2=N; any H^-theta requires E <= QP H^(-2theta).
- Tested direct insertion of h into Irving's Cayley proof. This requires congruences sum h_i/m_i. Irving's square-full denominator argument fails because a prime unique to one denominator can divide its numerator h_i. Recorded weighted-Cayley target rather than claiming an unsupported energy bound.
- Rewrote the full Type-II packet by reciprocity to a Möbius reciprocal sum modulo the varying factorable composite modulus lm. This is the clean missing theorem interface.
- Current literature scan: Pascadi 2026 composite complete Kloosterman bilinear theorem is not the incomplete Möbius reciprocal family; Banks–Shparlinski 2026 does not provide the needed binary reciprocal theorem.
- Verdict fixed before artifact freeze: no legal positive theta from current proof-level fusion; theta=0. No new U1 deletion. Goldbach remains open.
- Freeze checkpoint: RESULT.md set read-only; SHA-256 `e7686c0080fb87e4320e8a694daf777c740ed6daee7a6202b441277ed3ddfc6b` written to RESULT.sha256.
- Final scope validation PASS: exactly RESULT.md/RESULT.sha256/TRACE.md/checker.py, no subdirectories; RESULT SHA matches sidecar, Windows read-only attribute verified, checker PASS, scoped git status only `?? outputs/G464/`.
