# G773 TRACE — audit of the G721 giant-prime Type-I wall

Date: 2026-09-01
Task: extend G721 beyond beta=4/7 using a stronger Type-I theorem, if an admissible 2025–2026 theorem actually attaches.
Write fence: outputs/G773 only.

## 0. Protocol and frozen input

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G773.md` before substantive work.
Recovered the exact frozen G721 bridge from `outputs/G721/RESULT.md` and `TRACE.md`.
The G721 survivor is

    4/7 <= beta < 7/12,

inside the deterministic prescribed-window J=7 equality strip.  Its Type-II pieces have fixed power throughout strict beta<7/12.  Its only new wall is the Irving Type-I term.

Notation retained from G721:

    Q0 = N^(1/2),
    P  = N^beta,
    H  = P/Q0 = N^(beta-1/2),
    R  = H^2 = N^lambda,          lambda = 2 beta - 1,
    G  = Q0/R = N^nu,             nu = 3/2 - 2 beta,
    lambda + nu = 1/2.

For one Vaughan Type-I cell, ell=r d has length L=N^theta with theta<=lambda+eta and the long smooth/log variable m has length M=Q0/L.  The hard prime modulus is q~P and a material Fourier packet has phase

    e_q(a overline{ell m}),  a=N h, 0<|h|<=H (up to fixed log truncation).

Irving gives

    sum_{q~P} | sum_{ell~L} A_ell sum_{m~M} b_m e_q(a overline{ell m}) |
      << L M + P^(3/2) L

(up to N^epsilon/fixed logarithms).  Restoring the worst theta=lambda+eta gives

    E_I = 3 beta/2 + lambda + eta = 7 beta/2 - 1 + eta.

Thus beta=4/7 is exactly critical and every beta>4/7 incurs a fixed positive power.

## 1. Primary-source sweep

All positive theorem-interface claims below were checked directly in primary source text.  Exact local copies used are bundled in `outputs/G773/sources/` and hashed in `SOURCES.sha256`.

### 1.1 Irving baseline

Read the cached primary TeX `irving_1301.6372_kloost_paper2.tex` (SHA-256 23b836b5...).  This confirms the Type-I modulus average used by G721 and the dangerous Q^(3/2)L term.

### 1.2 Wright I — arXiv:2604.25177

Read the exact source archive `wright1_2604.25177.tar.gz` (SHA-256 dc6d5309...).  The relevant theorem estimates

    B(M,N,A;R)

with phase e(theta a overline{m}/(nR)), fixed denominator factor R, and bracket

    N^(-1/8)
    + R^(1/8) N^(1/8) M^(-1/4)
    + M^(1/10)/(R^(3/20) A^(1/20) N^(3/20))
    + N^(3/20)/(A^(3/20) M^(1/5))
    + N^(3/8) M^(-1/2),

preceded by `(AMN)^(1/2) R^(1/4) (1+|theta|A/(MN))^(1/4)` and l2 norms.  Hypothesis M << N^2 is compatible with the G721 strip after the reciprocity orientation described below, but the exponent is not.

### 1.3 Wright II — arXiv:2608.27732

Read exact source archive `wright2_2608.27732.tar.gz` (SHA-256 493e1e72...).  The new saving is tied to genuinely subdyadic/congruence-class supports in BOTH reciprocal variables.  G721's q~P and long m~M supports are full dyadic independent supports.  No theorem in this source supplies a free fixed-R family average that would let the Wright-I fixed factor ell vary.

Artificially cutting two full dyadic variables into X^eta blocks in both coordinates incurs X^(2 eta) boxes; the advertised one-box gain cannot simply be restored as a net gain by triangle summation.  Therefore no literal positive attachment was promoted.

### 1.4 Pascadi 2025 and Blomer–Pascadi 2026

Read primary TeX for:

- Pascadi, arXiv:2511.08445, `pascadi_2511.08445_main.tex` (SHA-256 89bbb2e6...);
- Blomer–Pascadi, arXiv:2607.24311, `blomer_pascadi_2607.24311_main.tex` (SHA-256 77e8455f...).

These are bounds for bilinear forms with COMPLETE Kloosterman sums S(am,n;c), including unequal-length and modulus-average variants.  They are not printed bounds for the original incomplete reciprocal fraction packet.  A completion test is carried out in T3 below, including an intentionally over-optimistic version that ignores the main support mismatch.

### 1.5 Bettin–Chandee

Bundled primary archive `bettin_chandee_1502.00769.tar.gz` (SHA-256 2755e3fd...).  Tested as the natural product-collapse benchmark in T2.

### 1.6 Withdrawn 2026 candidate

Checked the current arXiv record for Dong–Robles–Zeindler, arXiv:2601.00292, *Bilinear forms with Kloosterman fractions and applications*.  The record is explicitly WITHDRAWN.  The authors state that a missed L^2 factor changes an L^5 term to L^7 and the argument no longer improves the existing bound.  Under the G773 protocol this source is inadmissible for positive use.  It is recorded only as source-hygiene evidence.

### 1.7 Short incomplete Kloosterman 2026 comparison

Checked Qixiang Shen, arXiv:2607.07710, *A problem of D. H. Lehmer in short intervals. I*.  Its strong arbitrary-integer incomplete reciprocal estimates require highly factorable squarefree moduli; the paper explicitly notes that the corresponding result fails for prime q, and for general q the arithmetic-exponent-pair route returns to the Pólya–Vinogradov threshold.  Its prime-modulus improvement uses Bourgain only when the SUMMATION VARIABLE is prime.  G721 Type-I has a smooth/log integer long variable m, not a prime-variable sum.  Hence this does not replace Irving here.

Newest cached August/July 2026 Kloosterman/spectral sources were also screened; none supplied a printed prime-modulus average for this incomplete reciprocal Type-I packet.

## 2. T2 — direct Bettin–Chandee collapse is already supercritical

Collapse k=ell m, so k~Q0=N^(1/2), and linearize the outer q-absolute value by coefficients c_q of modulus <=1.  Ignoring divisor-log losses, Bettin–Chandee with A=1 has l2 norm exponent

    1/4 + beta/2.

Since P=N^beta dominates Q0 in this strip, its two displayed terms give total N-exponents

    E_BC,1 = 17/40 + 11 beta/10,
    E_BC,2 =  7/16 + beta.

Their thresholds are respectively

    beta < 23/44,
    beta < 9/16.

Both are below 4/7.  In particular E_BC,1(4/7)>1 and E_BC,2(4/7)>1.  Thus the most direct trilinear-fraction substitute does not extend G721.

## 3. T3 — complete-Kloosterman completion, tested optimistically

For fixed prime q~P, smooth completion of the long m interval gives schematically

    T_q = (1/q) sum_b hat{w}_q(b)
                 sum_{ell~L} A_ell S(b, a overline{ell}; q).

The effective Fourier length is

    B = P/M.

There is an immediate source-interface obstruction: the second Kloosterman argument is indexed by `overline{ell} mod q`.  The image of a short interval ell~L is a sparse, q-dependent set spread through the full residue interval, whereas the Pascadi / Blomer–Pascadi theorems are parameterized by ordinary intervals (with arbitrary coefficients on those intervals).  Encoding the inverse image in its honest ambient interval costs length P rather than L.

To make the no-go stronger, ignore that obstruction and PRETEND that `overline{ell}` were an ordinary interval of length L.  On the worst G721 shell theta=lambda,

    L     = N^(2 beta-1),
    M     = N^(3/2-2 beta),
    B=P/M= N^(3 beta-3/2).

For the unequal-length Blomer–Pascadi 2026 theorem, direct substitution into its H(M,N,c) shows that throughout 4/7<=beta<=7/12 the dominant displayed H-term is

    (B^(1/15)+L^(1/15))/P^(1/15)
      = N^(-nu/15).

The exact rational inequalities showing this dominates the other H-terms are checked in `CHECKER.py`.

Parseval/smooth truncation gives optimistically

    ||hat w||_2 << (P M)^(1/2),
    ||A||_2 << L^(1/2) N^epsilon.

After the 1/P completion factor, one prime modulus therefore costs at best

    (P M L)^(1/2) N^(-nu/15)
      = P^(1/2) N^(1/4) N^(-nu/15).

Summing the P-sized prime-modulus family gives exponent

    E_BP,opt
      = 3 beta/2 + 1/4 - nu/15
      = 49 beta/30 + 3/20.

Thus even this fictitious lossless attachment requires

    beta < 51/98 = 0.520408...,

and at beta=4/7 it gives

    E_BP,opt = 13/12 > 1.

Therefore the completion-to-current-complete-Kloosterman route fails by a fixed power even BEFORE paying its real inverse-support mismatch.  Pascadi 2025 and earlier complete-Kloosterman bounds cannot improve this conclusion in the needed packet by merely replacing the Blomer–Pascadi step.

## 4. T4 — Wright I through additive reciprocity: closest legal modern attachment

This is the closest literal 2026 theorem interface found.

For k=ell m and (k,q)=1, additive reciprocity gives

    e_q(a overline{k})
      = e(a/(qk)) e_k(-a overline{q}).

Fix ell and put R=ell.  For an intentionally optimistic no-go test, grant a lossless treatment (or simply discard) the archimedean factor e(a/(q ell m)).  This can only make the hypothetical bound smaller.  Wright I can then be oriented with

    Wright M-variable  ~ q ~ P,
    Wright N-variable  ~ m ~ M,
    fixed R            = ell,
    theta              = -a,
    A                  = 1.

Its M << N^2 hypothesis becomes P << M^2.  At the hostile shell theta=lambda, M=N^nu and beta<7/12<3/5, so beta<2nu is satisfied throughout the target strip.

However the theorem is for fixed R.  With no printed R-average, restoring the physical ell-family requires at least the source-legal triangle restoration used here.  To bias the calculation IN FAVOR of Wright I, completely DELETE the conductor factor

    (1+|a|/(PM))^(1/4) >= 1.

This makes the hypothetical RHS smaller than the actual theorem's RHS.

At theta=lambda, the five bracket exponents (in powers of the Goldbach N) are

    t1 = beta/4 - 3/16,
    t2 = 1/16 - beta/4,
    t3 = beta/10 - 3/40,
    t4 = 9/40 - beta/2,
    t5 = 9/16 - 5 beta/4.

Exact endpoint/linear checks show t3 is the largest throughout [4/7,7/12].  Multiplying the norms, `(PM)^(1/2)`, R^(1/4), and restoring the L=N^lambda fixed-R family gives the optimistic total exponent

    E_W,opt = 8 beta/5 + 7/40.

So Wright I would require

    beta < 33/64 = 0.515625...,

and already at beta=4/7

    E_W,opt = 61/56 > 1.

The REAL theorem is weaker here because its deleted conductor factor is generally >1.  Hence Wright I cannot extend the G721 Type-I bridge.

## 5. T5 — Wright II support audit

Wright II's gain is genuine but comes from native short support.  G721's Type-I q and m variables are not natively subdyadic in the sense required by the theorem.  The deterministic J=7 one-count fixes the residual factorization but does not correlate q and m into short boxes.  Nor does Wright II print a family theorem for the fixed factor R=ell needed after reciprocity.

Therefore Wright II is classified as NO LITERAL ATTACHMENT, not as an impossibility theorem.  A new dispersion argument exploiting a genuinely short q/m correlation could change this classification, but such a correlation is not present in G721.

## 6. T6 — sign, target, and one-count hostile audit

- Fixed adversarial even N is retained throughout.  No average over N is introduced.
- The prescribed deterministic J=7 residual representation r=t1...t7 is untouched.  No second representation of the same residual is introduced, so the one-count remains exactly the G721 one-count.
- Linearizing the outer absolute value introduces one modulus coefficient c_q with |c_q|<=1.  It is a theorem-test device, not a physical Möbius/root-number sign.
- The physical A_ell coefficient is never reused after a positive norm.  Every route either keeps it linearly or erases it by triangle/l2 once.
- Completion converts the phase exactly before any positive norm.  The inverse-ell support mismatch is therefore real and cannot be repaired by pretending that the old physical sign survives completion.
- The Wright fixed-R test restores ell only after applying a fixed-R theorem; it does not claim unprinted cancellation in R.
- q|N exceptional hard primes are O(1) at scale P for fixed N and were already harmless in G721.  Since 0<|h|<P on the material range, q cannot divide h.
- No target average, no sibling unfinished conclusion, and no finite computation is used to prove cancellation.

## 7. T7 — exact diagnostic checker

`CHECKER.py` uses exact `fractions.Fraction` arithmetic and verifies:

- Irving reaches E=1 exactly at beta=4/7;
- Bettin–Chandee thresholds 23/44 and 9/16;
- Wright-I bracket dominance and optimistic threshold 33/64, with E(4/7)=61/56;
- Blomer–Pascadi H-term dominance and optimistic threshold 51/98, with E(4/7)=13/12.

`CHECKER.txt` records `G773 exponent audit: PASS`.

The checker is diagnostic.  The mathematical classification comes from the source-level theorem interfaces and symbolic substitutions above.

## 8. Final classification

No admissible 2025–2026 theorem audited in G773 gives a fixed-power extension of G721 beyond beta=4/7.

The maximal CERTIFIED G721 Type-I deletion region remains: for every compact

    K compactly contained in (9/16, 4/7),

the G721 bridge supplies fixed power (with eta chosen from the compact margin).

The maximal certified NEW interval strictly beyond 4/7 produced by G773 is therefore

    EMPTY.

The survivor map remains

    4/7 <= beta < 7/12,

with beta=4/7 still an unpromoted log-level boundary and 4/7<beta<7/12 still open in this component.

This is a theorem-audit/no-go result for the tested source interfaces, NOT an impossibility theorem for all future Type-I methods.

Goldbach remains OPEN.

