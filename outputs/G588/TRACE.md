# G588 TRACE — blind hostile duplicate of G583 explicit U1 logarithmic normalization

Date: 2026-08-31
Durable child: `goldbach-g588-260831`
Logical session: `s_1085d7c498a4d8fcb9baaa5c`

## 0. Protocol and durable-session note

The user-issued short request was `G588`; project protocol was inherited from the active Goldbach program. The task packet `tasks/G588.md` was read after starting a fresh Local Shell Goal session.

The first inferred durable id `goldbach-g588-260830` did not exist. The live LWS registry was queried non-destructively and showed that the current dispatch is

`goldbach-g588-260831`

under parent `goldbach-wave24-260831`. That id was then bound successfully to the fresh logical session.

Hard constraints observed:
- only `outputs/G588` written in the Goldbach workspace;
- no Lean/lake;
- no push;
- fixed adversarial target `N` throughout;
- no target average;
- no favorable Mobius/kappa sign credited after a positive norm removes it;
- `TRACE.md` + `RESULT.md` preserved;
- final RESULT to be frozen/read-only, SHA-256 checked, scope checked, secret scanned, then durable child completed.

## 1. Strict blindness fence

G588 is explicitly a blind hostile duplicate. Before freezing `PROVISIONAL.md`, I did **not** read:

- `outputs/G583`;
- Route257;
- Route259;
- Route260;
- any synthesis derived from those items.

The pre-freeze inputs were instead:

- `00_RESEARCH_PROTOCOL.md`;
- task G588;
- Route125, Route135, Route200, Route205, Route213, Route216, Route239, Route242;
- G301, G484, G506, G527, G528, G550, G557;
- primary Irving and Fouvry--Shparlinski sources.

This source set is sufficient to independently reconstruct the transition packet, the binding `NZ^{-1/4}` branch, the source logarithms, the grouped Vaughan coefficient, the gcd aggregation, and the previously symbolic normalization budgets.

## 2. Primary sources independently archived/read

### Irving

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2.

Fresh source archive under G588:
- `sources/irving_1301.6372.tar`
- SHA-256 `4D845EB908844A157488A02B610521381B1CE4B3638F2C26CFA861AA4B2775B5`
- extracted TeX `sources/irving-src/kloost_paper2.tex`
- SHA-256 `23B836B587BC53733BAA04A97F37615CF9C96AD5095E58E7E00642F9CA2F4C8E`

Directly read Lemma 3.2 and its proof. The printed bound is

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\varepsilon
\left(1+\frac a{LMQ}\right)^{1/2}
\left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\varepsilon.
\]

Relevant proof facts:
1. opening triangle over Irving's `l` variable occurs before Cauchy and destroys the physical residual Mobius sign in the Route205 orientation;
2. the critical second branch is the `Q^{1/2}L^{5/4}M^{3/2}` branch;
3. the final numerator-support decomposition has reciprocal length weights `u^{-5/4}v^{-3/2}` on that critical branch, so these gcd states are absolutely summable.

### Fouvry--Shparlinski

E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011).

Archived under G588:
- `sources/fouvry_shparlinski_2011.pdf`, SHA-256 `DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`;
- `sources/fouvry_shparlinski_2011.txt`, SHA-256 `EE518550A217E35647E0A74E8B1DCC57ACA96C1B70573013E2D4626E420F9BF6`.

Directly read Lemma 2.1. Its exact square-root term is

\[
\tau(q)\tau((a,q))\log(2q)q^{1/2}.
\]

This verifies that Irving's printed epsilon shorthand hides a real completion logarithm plus fixed divisor factors; one cannot choose `epsilon=epsilon(N)` in a shrinking logarithmic collar.

## 3. Blind transition reconstruction

On a compact strict beta strip put

\[
Q=N^{1/2},\quad P=N^\beta,
\quad 9/16<\beta<7/12,
\]

\[
\lambda=2\beta-1,
\qquad \nu=3/2-2\beta,
\qquad \lambda+\nu=1/2.
\]

The lower transition anatomy is

\[
q=pr,
\qquad R=N^\lambda Z\asymp r,
\qquad G=N^\nu Z^{-1}\asymp p,
\]

with `p` the unique giant prime and `r` arbitrary squarefree. Under Route205 additive reciprocity Irving receives

\[
L_I=R,\quad M_I=G,\quad Q_I=P.
\]

Writing `rho=lambda+delta` gives the exact binding exponent

\[
E_2=\frac\beta2+\frac34-\frac\rho4
=1-\frac\delta4,
\]

so the transition power is

\[
\boxed{NZ^{-1/4}}.
\]

All other branches retain a fixed positive power margin on a compact beta strip and therefore do not determine the equality logarithmic exponent.

## 4. Blind concrete normalization

Before reading G583 I deliberately chose a conservative, fully numerical normalization.

### Additive-share cut

I froze the strict central share

\[
1/3\le AB/N\le2/3,
\qquad
1/3\le MF/N\le2/3.
\]

This makes every log-lift derivative constant-scale after extracting one macroscopic `L=log N`.

### Dyadic regularity/count

I fixed one `C^infinity` compact dyadic bump and allowed at most eight independent polynomial-range scale indices. This charges

\[
B_{dyad}=8.
\]

### Grouped Vaughan coefficient

Using the exact grouped B coefficient

\[
B(n)=\sum_{dmk=n\atop d\le U,m\le V}\mu(d)\Lambda(m),
\]

one has

\[
|B(n)|\le\tau(n)\log n,
\]

and hence

\[
\|B\|_2\ll P^{1/2}L^{5/2}.
\]

This fixes the averaged-modulus coefficient cost at `+5/2` without any symbolic `B_eta`.

### Primary-source cost

For unrestricted residuals the F-S completion half-log plus the residual divisor first moment costs

\[
L^{3/2}.
\]

For a prescribed product of J macroscopic primes, `tau(r)=2^J` is fixed and this becomes only

\[
L^{1/2}.
\]

### Gcd restoration

Route125's outer gcd has geometric powers `g^{-9/5}` / `g^{-15/8}`, hence absolute convergence. Irving's critical numerator-gcd states have `u^{-5/4}v^{-3/2}`, also absolutely convergent. Thus I charged

\[
B_{gcd}=0.
\]

### Frequency and Abel mass

For the blind provisional I intentionally used a crude material core

\[
|h|\le HL^8
\]

and charged its cardinality after the `H^{-1}` factor as `L^8`. I then charged four sequential Abel removals, each pessimistically at `L^8`, for `L^{32}`. Thus

\[
B_{freq}=8,
\qquad B_{sep}=32.
\]

These were safe envelopes, not claimed optimal.

### Prime density versus lift

The unique giant-prime pair count gives `L^{-1}` after Irving's square root. The Route125 log-lift contributes `L^{+1}`. I charged net exponent zero.

### Blind explicit result

The unrestricted central-share exponent was therefore

\[
\boxed{C_{0,blind}=3/2+5/2+8+8+32=52.}
\]

For prescribed J-prime residuals the unrestricted residual `+1` is removed and density `L^{-J}` inserted:

\[
\boxed{C_{J,blind}=51-J.}
\]

Hence J=52 only reaches `O(N/L)`, while J=53 gives `O(N/L^2)`.

The exact checker verified this arithmetic and transition identities before unblinding.

## 5. Blind coverage finding

The most important independent structural finding was not the conservative number 52 but the scope guardrail.

The maintained Route125 smooth-box language permits polylog-macroscopic additive shares, schematically

\[
AB/N,MF/N\ge L^{-C}
\]

for fixed C. My fixed `[1/3,2/3]` central share therefore covers only a strict subset. A numerical constant proved on that cut cannot be silently promoted to every maintained endpoint-share cell.

Likewise a prescribed J-prime residual family is a strict structural subset of arbitrary squarefree `r~R`.

This finding was written to `PROVISIONAL.md`, then that file was made read-only and hashed before any forbidden source was opened.

Blind provisional SHA-256:

`FD4492E8BD1654DE374E72A67A0A125191A499BB28B403432948E0C8A16B46BC`.

## 6. Post-freeze comparison with G583

After the freeze, G583 RESULT/TRACE were read.

G583 uses a substantially sharper but concrete implementation:

- explicit polynomial `C^12` dyadic partition;
- four lifted dyadic variables only, so `B_dyad=4`;
- central convention `AB,MF>=N/L^8`;
- direct Abel with absolute variation mass, so `B_sep=0`;
- Poisson decay `(1+|h|/H)^-12` and a weighted material moment, so `B_freq=0`;
- same sharp grouped coefficient norm `P^{1/2}L^{5/2}`;
- same absolute gcd aggregation, `B_gcd=0`;
- same source `L^{3/2}` unrestricted / `L^{1/2}` prescribed-J;
- same lift/giant-prime cancellation.

Its numerical ledger is

\[
\boxed{C_{0,G583}=1/2+1+5/2+4+1-1=8.}
\]

For prescribed J-prime residuals:

\[
\boxed{C_{J,G583}=1/2+5/2+4+1-1-J=7-J.}
\]

Thus J=8 gives exponent `-1`, while J=9 gives `-2` and hence `o(N/L)`.

## 7. Hostile audit of G583's two optimizations

### 7.1 `B_sep=0` — PASS

G583 extracts the one lift factor L and keeps the normalized log quotient inside a fixed factor-two box. Because `log(mf)>=L/2` on its chosen share convention, first normalized derivatives of

\[
\frac{\log b\log f}{L\log(mf)}
\]

are bounded absolutely. Rectangle-restricted theorem sums are legal because Irving accepts arbitrary bounded coefficients/support inside the dyadic ranges, and the proof-level pair-mask extension accepts the one-count physical mask.

Therefore repeated Stieltjes/Abel transfer has absolute coefficient mass; no separate `L^{O(1)}` Mellin tensor is needed.

### 7.2 `B_freq=0` — PASS

G583's `C^12` Poisson coefficient satisfies

\[
|c_h|\ll(1+|h|/H)^{-12}.
\]

Three-variable normalized derivatives of the reciprocity correction cost at most

\[
(1+|h|/H)^3.
\]

Hence

\[
H^{-1}\sum_h |c_h|(1+|h|/H)^3\ll1.
\]

For the tail `|h|>HL^4`, the discrete summation loses one exponent, so

\[
12-3-1=8,
\]

and

\[
(L^4)^{-8}=L^{-32}.
\]

Thus the weighted frequency family is genuinely O(1), rather than the crude `L^8` cardinality cost in my blind envelope.

### 7.3 Exact `C^12` partition — PASS

The polynomial smoothstep used by G583 has derivatives through order 12 matching continuously at the endpoints. The difference

\[
w(x)=\chi(x)-\chi(2x)
\]

is nonnegative, supported in `[1/2,2]`, and the multiplicative dyadic sum telescopes to one. For `1<=x<=N`, the number of possible dyadic indices is at most `ceil(log_2 N)+3<=2L` for large L, so four lifted variables cost at most `16L^4`.

The G588 checker also finite-tested the telescoping identity numerically and verified the exact exponent arithmetic.

## 8. Comparison classification

### G583 numerical theorem on its stated concrete share

\[
\boxed{\textbf{PASS}.}
\]

The difference between blind `C0=52` and G583 `C0=8` is not a contradiction. My provisional deliberately paid cardinality and worst-case Abel envelopes. G583 uses the actual decaying Poisson coefficients and normalized Stieltjes variation, and those two optimizations survive hostile audit.

Thus the tighter claims

\[
\mathcal T_{trans}(Z)\ll NZ^{-1/4}L^8+N^{1-c_\beta}
\]

and

\[
\mathcal T_J(Z)\ll_J NZ^{-1/4}L^{7-J}+N^{1-c_\beta}
\]

are accepted **within the G583 concrete central-share convention**.

### Whole maintained Route242 numerical threshold

\[
\boxed{\textbf{NOT PROVED / SCOPE-LIMITED}.}
\]

G583 itself explicitly says `AB,MF>=N/L^8` is one legal concrete specialization and does not reassign boundary/noncentral packets. My blind coverage audit independently reached the same conclusion.

Consequently `C0=8` and `J_min=9` must not replace Route242's symbolic whole-component threshold without a separate full-coverage theorem.

## 9. Comparison with Route257 / Route259 / Route260

After unblinding:

- Route257 states exactly that G583 is a **one-child concrete central-share candidate**, not a whole-Route242 threshold, and explicitly identifies the unspecified share-coverage issue. This scope statement is **PASS**.
- Route259 continues to label Route257 scope-limited. **PASS**.
- Route260 again records `C0=8`, `J=9` only inside the concrete share and keeps the whole maintained packet symbolic pending coverage audit. **PASS**.

Thus the parent chain did not make the overpromotion that G588 was tasked to detect.

## 10. Checker

`outputs/G588/checker.py` verifies:

- rational transition identities;
- blind ledger `C0=52`, `C_J=51-J`;
- G583 ledger `C0=8`, `C_8=-1`, `C_9=-2`;
- weighted frequency-tail exponent `-32`;
- central-share strict-subset diagnostic;
- finite numerical telescoping sanity check for G583's dyadic partition.

Latest output:

```
TRANSITION_RATIONAL_IDENTITIES=PASS
BLIND_EXPLICIT_C0= 52
BLIND_PRESCRIBED_EXP_J53= -2
G583_C0_CHECK= 8
G583_J8_EXP= -1
G583_J9_EXP= -2
G583_FREQ_TAIL_EXP=-32
CENTRAL_SHARE_SCOPE_DIAGNOSTIC=PASS
ALL_ASSERTIONS_PASSED
```

Finite computation is only a guardrail; the analytic statements above are proved/source-dependent as classified.

## 11. Final status before freeze

- G583 explicit numerical normalization: **PASS within stated concrete share**.
- G583 whole maintained U1 transition normalization: **not claimed and not proved**.
- Route257/259/260 scope handling: **PASS**.
- unrestricted equality residual family: still OPEN.
- prescribed J=9 component: numerical deletion accepted only on G583 concrete share.
- Goldbach: **OPEN**.

## 12. Final freeze / validation / durable completion

- `RESULT.md` frozen read-only.
- Final RESULT SHA-256: `8b2f26ec003b03bdb38561369cba24eb00015f38398ada5d184f696627e3ba11`.
- `RESULT.sha256` matches the frozen bytes exactly.
- Blind `PROVISIONAL.md` remains read-only at SHA-256 `fd4492e8bd1654de374e72a67a0a125191a499bb28b403432948e0c8a16b46bc`.
- `python outputs/G588/checker.py`: PASS.
- `git diff --check -- outputs/G588`: PASS.
- Scope validation: no G588-labelled change outside `outputs/G588`.
- Final secret-pattern scan over owned text artifacts: PASS.
- Durable child `goldbach-g588-260831`: COMPLETED.
- Completion ref: `sha256:8b2f26ec003b03bdb38561369cba24eb00015f38398ada5d184f696627e3ba11`.
- No Lean/lake. No push.

Goldbach remains OPEN.
