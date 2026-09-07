# G934 TRACE — Hybrid Bettin–Chandee plus Parseval on the M2 top shell

Date: 2026-09-01
Durable child: `goldbach-g934-260901`
Logical session: `s_b0422a5581a6015b6d2b3318`

## 0. Scope and protocol

Read before substantive work:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G934.md` and `tasks/G934_PROMPT.txt`.

G934 is not STRICT BLIND. Frozen sibling results may therefore be used with explicit provenance. No Lean/lake was run. No push was performed. Writes were restricted to `outputs/G934`.

The target is one fixed sufficiently large adversarial even integer `N_0`; no target average is used.

## 1. Durable binding

Started logical session `s_b0422a5581a6015b6d2b3318` and bound it to LWS child `goldbach-g934-260901` with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g934-260901 --session-id s_b0422a5581a6015b6d2b3318
```

A Goal-mode plan was created with steps for input recovery, exact top-shell reconstruction, hybrid testing, successor theorem identification, and artifact finalization.

## 2. Frozen inputs inspected

Read in full:

- `outputs/G824/RESULT.md`, SHA-256 `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`;
- `outputs/G867/RESULT.md`, SHA-256 `352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0`;
- `outputs/G868/RESULT.md`, SHA-256 `215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a`;
- `outputs/G869/RESULT.md`, SHA-256 `408b5db7dee69b4ce8052cda5b201d367076011b3cae30938877b66db47de57b`.

Task packets `G927`, `G932`, `G933` were read only to understand neighboring targets. G932/G933 did not have frozen local RESULT evidence at the time of the G934 run and were not used positively.

The relevant frozen facts are:

1. G824: the literal joint reciprocal phase is an exact Bettin--Chandee form before positivity, but at `E=1` it leaves fixed-power excess `Q^(4 eta/5-1/20)`.
2. G867/G868: one Cauchy in `p_2` followed by complete additive Parseval recovers the whole missing `H` factor and reaches critical power scale; prime density gives only one total `1/log P`.
3. G869: after retaining `v=r/d`, all non-top shells are arbitrary-log small and the missing log is localized to a polylog near-top collar; the precise open sampled-moment target is an `L^{-2 delta}` improvement over complete Parseval.

## 3. Primary Bettin--Chandee source audit

The cached source file

`literature/bettin_chandee_1502.00769_source`

is gzip-compressed primary TeX source. It was decompressed in memory only; no source file was modified or extracted to the workspace.

Directly read the completion-of-proof line for the `M>=N` case:

```tex
\mathcal{B}(M,N,A) \ll \|\alpha\|\|\beta\|\|\nu\|(MN)^\eps
(1+|\vartheta|A/(MN))^{1/4}
(A^{1/2}M^{1/2}N^{3/8}+A^{7/20}M^{3/5}N^{7/20}).
```

This matches the G824 primary-source interface.

Current-status check on 2026-09-01 also found the arXiv record `1502.00769` and the published *Advances in Mathematics* 328 (2018), 1234--1262 article available; no correction/retraction/withdrawal affecting the used theorem was found.

No Wright or other external theorem is used positively in G934.

## 4. Exact top-shell reconstruction

Use

```text
Q = N_0^(1/2)
H = Q^eta
P = Q^beta
beta = (1+eta)/2
1/7 < eta < 1/6
P^2 = QH
```

On the literal top shell `v=r/d=1`, the G824 phase becomes

```text
e_d(N_0 h inv(s p1 p2)).
```

This is exactly the same reciprocal phase underlying the G867 top-shell Parseval packet.

Write

```text
S_d = sum_{p2} b2(p2) A_d(inv(p2))
A_d(x) = sum_{h,p1} c(h,p1) e_d(N_0 h inv(s p1) x).
```

This representation preserves one-count: `p_1,p_2` are the two physical primes exactly once.

## 5. Parseval chronology

One-sided Cauchy gives

```text
|S_d|^2 <= ||b2||_2^2 M_d,
M_d = sum_{p2 prime} |A_d(inv(p2))|^2.
```

Only after this positive step may the prime inverse sample be enlarged to all residues. Complete additive Parseval then gives exact collisions

```text
h inv(p1) = h' inv(p1') mod d
<=> h p1' = h' p1 mod d.
```

On `d>8HP`, physical size makes the congruence an integer equality; because `P>>H`, it is diagonal. This consumes the reciprocal phase by orthogonality.

Sign guardrail: after this completion no old Möbius/root-number/kappa phase is reintroduced into the now-positive fixed-`d` energy.

## 6. The only live pre-completion hybrid object

Expanded the sampled second moment exactly:

```text
M_d = sum_{p2,h,p1,h',p1'}
      c(h,p1) conj(c(h',p1'))
      e_d(N_0 (h p1' - h' p1) inv(s p1 p1' p2)).
```

The modular identity follows by multiplying the difference of inverse fractions by the unit `s p1 p1' p2`.

This TT* kernel is the only place where both the Parseval architecture and reciprocal oscillation remain simultaneously visible.

## 7. Hybrid attempt A — BC before Cauchy

This is exactly G824's scalar trilinear insertion. It spends the original linear `(h,p1,p2,d)` oscillation and leaves top-shell excess

```text
Q^(4 eta/5 - 1/20),
```

which is positive throughout `1/7<eta<1/6`.

Conclusion: it cannot be multiplied by the later Parseval gain; after the scalar BC estimate the phase has already been spent in that estimate.

## 8. Hybrid attempt B — BC after complete Parseval

Rejected exactly: complete Parseval replaces the exponential phase by diagonal collision energy. There is no residual Kloosterman fraction. Applying G824 afterward would reuse oscillation no longer present in the expression.

## 9. Hybrid attempt C — fixed-d BC inside TT*

Freeze `(h',p1',d)` before completing `M_d`. Then the conjugate exponential is a 1-bounded function of `p2` alone and may be absorbed into the theorem-facing coefficient `alpha_m` with

```text
m = s p1 p2,
A = H,
M ~ P^2 = QH,
N ~ Q,
||alpha||_2 << P/log P,
||nu||_2 << H^(1/2),
||beta||_2 = 1.
```

Also

```text
|theta| A / (MN) ~ Q^2 H / ((QH)Q) ~ 1.
```

Substitution into the primary `M>=N` BC bound yields

```text
I << Q^(11/8 + 2 eta)/log P
   + Q^(29/20 + 39 eta/20)/log P.
```

The trivial prime-counting bound for the same inner sum is

```text
I << H P^2/(log P)^2 = Q^(1+2 eta)/(log P)^2.
```

Therefore the BC branches are worse by

```text
Q^(3/8) log P
```

and

```text
Q^(9/20 - eta/20) log P.
```

Exact rational endpoint check:

```text
eta=1/7: second excess = 31/70
eta=1/6: second excess = 53/120
```

Thus fixed-modulus BC is not merely insufficient by a logarithm; it is power-worse than trivial.

## 10. Hybrid attempt D — retain d variation after TT*

If `d` is kept variable to recover the true G824 modulus averaging, the fixed conjugate factor

```text
e_d(-N_0 h' inv(s p1' p2))
```

depends jointly on `(p2,d)`, so it is not absorbable into a pure `m` coefficient or a pure `d` coefficient.

Combining both phases gives theorem-looking variables

```text
a = h p1' - h' p1
m = s p1 p1' p2,
n = d,
```

but the coefficient is a joint graph coefficient `gamma_{a,m}`, not separated `nu_a alpha_m beta_n`.

Checked the potential bounded-multiplicity escape: for `p1 != p1'`, fixed `(a,p1,p1')` admits at most one physical `(h,h')` because distinct solutions differ by `(p1,p1')` and `H<P`. This gives low multiplicity, but low multiplicity does not imply rank-one or bounded nuclear norm. The published BC theorem has no general matrix-coefficient interface.

Conclusion: a varying-`d` TT* use would require a new matrix-valued BC theorem.

## 11. Hybrid attempt E — global Cauchy across d

Keeping the outer physical `mu(r)` and applying Cauchy before a final conductor triangle creates cross terms with different moduli `d,d'`. The fixed-modulus complete additive Parseval identity no longer exists on one common finite group.

Therefore this can be a valid future direction only as a new cross-level theorem. It is not the same G867 H-repair plus a free BC supplement.

## 12. Prime-density double-count audit

The Parseval route has

```text
||b1||_2 ||b2||_2 ~ P/log P.
```

The fixed-d BC pair coefficient also has

```text
||alpha||_2 ~ P/log P.
```

These are the same two physical prime densities after different grouping. They cannot be multiplied to manufacture `(log P)^(-2)`.

The TT* copy `p1'` is created by squaring; it is not a third physical prime family with a new density factor.

## 13. Successor theorem

The exact useful target remains

```text
M_d(C) <= d E_d L^(-2 delta),
E_d = sum_{h,p1} |c(h,p1)|^2,
```

uniformly on the physical polylog near-top collar. This is a prime-inverse restriction / TT* estimate.

A BC-inspired proof would need a matrix-coefficient Kloosterman-fraction theorem for the expanded TT* kernel, with no power-sized rank/nuclear-norm restoration.

Alternative legal target: retain outer `mu(r)` and prove a signed cross-level estimate before per-level positivity spends the level structure.

Neither theorem is currently available in the project.

## 14. Diagnostics

Exact rational arithmetic was run to verify the fixed-`d` excesses:

```text
eta 1/7: BC1-trivial = 3/8; BC2-trivial = 31/70
eta 1/6: BC1-trivial = 3/8; BC2-trivial = 53/120
```

The same diagnostic checked the G869 frequency-support density exponents:

```text
eta 1/7 => beta 4/7 => HP/Q exponent -2/7
eta 1/6 => beta 7/12 => HP/Q exponent -1/4
```

Finite arithmetic is diagnostic only; the promoted statements are symbolic substitutions and exact modular identities.

## 15. Final status

G934 proves a precise no-double-count/interface theorem for the literal current hybrid:

- BC before Cauchy is G824 and remains top-shell power-supercritical;
- BC after Parseval is illegal because the phase has been consumed;
- fixed-modulus BC inside TT* is power-worse than trivial;
- varying-modulus BC inside TT* leaves the separated coefficient class;
- global level Cauchy destroys the fixed-modulus Parseval identity;
- the prime-density logarithm cannot be counted twice.

The next target is a genuinely new TT*/matrix reciprocal restriction theorem or a signed cross-level substitute.

M2 remains OPEN. Binary Goldbach remains OPEN.
