# G547 SOURCE AUDIT — proper-projector M^{-2} tail

Date: 2026-08-31

## Primary large-sieve interface

Primary source inspected locally:

Robert C. Vaughan, *Math 571 Chapter 5: The Large Sieve* (20 Feb 2025), cached extraction
`outputs/G450/sources/vaughan_large_sieve.txt`, SHA-256
`35d4afb3260b4b1ea8134b62c3d45f8cf137d419d1908288cc47d5f3ce9ff91d`.

Theorem 4 states the multiplicative large sieve in the form

\[
\sum_{q\le Q}\frac q{\phi(q)}
\sum_{\chi\bmod q}^{*}
\left|\sum_n a_n\chi(n)\right|^2
\ll (N+Q^2)\sum_n|a_n|^2,
\]

where the star is explicitly a sum over **primitive characters**. The source also recalls the primitive Gauss identity and
\(|\tau(\chi)|=\sqrt q\) for primitive \(\chi\).

Therefore the source does **not** justify a direct all-character moment with the same \(Q^2\) conductor term after merely replacing each Gauss sum by \(\sqrt q\).

## Exact induced-Gauss interface

Project source G448 proves directly, for squarefree \(q=rs\), with \(\chi\pmod q\) induced by primitive \(\chi^*\pmod r\),

\[
\tau_q(\chi;A)
=c_s(A)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
\]

On primitive numerator support \((A,q)=1\), \(c_s(A)=\mu(s)\), hence

\[
\tau_q(\chi;A)
=\mu(s)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
\]

G446 hostile-audited the same interface and gave an explicit counterexample to the literal all-character large-sieve shortcut used in the earlier G418 draft. It showed that exact conductor decomposition is required before invoking Vaughan's primitive theorem.

Relevant frozen project sources:

- G446 RESULT SHA-256 `1dcd32763acb578102130560f25877883c01e732d75287d6f0878b678edb0ad9`;
- G448 RESULT SHA-256 `339b6db84bcfa3e115449be68b82dea7755df177019de0573c0016b218339d0c`;
- G491 RESULT SHA-256 `9cbec6c9b849400b344666cbee62516d2bc7d70f36d5f816c28bc869e61a8a8e`.

## Proper-projector algebra

G535 and G517 independently certify the exact finite algebra:

\[
\text{all nonprimitive conductor lifts }s>1
=-\text{proper primitive-projector correction}.
\]

In particular the nonprimitive target contains no \(m=1\) physical face. Complete all-lift reassembly, by contrast, returns the physical face. Fixed small proper quotients are not perturbative; on \(q=3p,s=3\) the exact lift kernel contains the leading term

\[
-\frac12 e_p(B\overline{3A}),
\]

up to \(O(p^{-1})\).

Frozen project sources:

- G535 RESULT SHA-256 `2f10f721935c34274b86dc8959599b6ece4854da56f048fc72caf29bdc05eff8`;
- G517 RESULT SHA-256 `7bd1deff406d08178a7c05e2ca2e05e0e2c15a023b3a2aa07bc14636200dc331`.

## Inverse-totient square mass

The estimate

\[
\sum_{m\asymp M}\frac1{\phi(m)^2}\ll M^{-1}
\]

is valid before any project restrictions. G491 records a self-contained proof: if
\(g(n)=(n/\phi(n))^2\), then \(g=1*a\) with multiplicative \(a\),
\(a(p)=O(p^{-1})\), and \(\sum_d |a(d)|/d<\infty\). Thus
\(\sum_{n\le X}g(n)\ll X\), and dyadically
\(\phi(n)^{-2}=g(n)n^{-2}\) gives the displayed bound. Squarefree and coprimality restrictions only decrease this positive mass.

## Source-level audit conclusion

G536's written sentence that the needed **all-character** dyadic form follows from the standard large sieve is not a source citation for the step actually used. Vaughan's cited theorem is primitive-character only, and G446 already proved that the corresponding naive all-character shortcut can fail by a fixed power.

The G536 theorem can nevertheless be repaired: decompose every character by exact primitive conductor, retain the induced Gauss factor, and apply Vaughan Theorem 4 conductor-by-conductor. G547 carries out that repaired ledger in RESULT.md.
