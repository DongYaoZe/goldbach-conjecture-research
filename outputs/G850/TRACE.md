# G850 TRACE

Date: 2026-09-01 (+08 project chronology)
Task: `tasks/G850.md` 鈥?fully repaired Bado Proposition 4.5.
Durable label: `goldbach-g850-260901`
Logical session: `s_a8af22f50bbc2aaef3b9f43e`
Goal plan: `0d12437256c14319ad0baf899ba87649`

## 1. Protocol and write boundary

Read `00_RESEARCH_PROTOCOL.md` before construction. Hard constraints followed:

- one adversarial fixed even `N` throughout;
- no averaging in the Goldbach target;
- no Lean/lake;
- no push;
- no write outside `outputs/G850` for project artifacts;
- physical signs/one-count chronology preserved;
- finite computation used only as a diagnostic checker;
- RESULT intended to be frozen read-only and SHA-256 recorded before durable completion.

The LWS child label was explicitly bound to the active logical session with

`python -m lws child-bind-session goldbach-g850-260901 --session-id s_a8af22f50bbc2aaef3b9f43e`.

## 2. Dependency gate and chronology

At G850's dependency gate the following requested repair-ledger results were frozen, read-only, and hash-valid:

| child | RESULT SHA-256 |
|---|---|
| G798 | `e4cba68cab215c864cf55637cce992abc1ff921121762d80f58bf4ed299442fd` |
| G799 | `008309f922ac73f2e2647e9f5f3be5e824c7e72f182e231238e28ec71a458b03` |
| G800 | `3b6bccab19a9b760ac8be755f33f4c6b63b65a90f7cbef859dd0751da2d81ac5` |
| G801 | `38352019420c6c5837286a8692ed228de181c33de5bbaf64e1865f80e622b289` |
| G802 | `e6535774dd57ab973894e5416cbdd3306cd30704e1e1c1e45c8aafb47220d7c1` |
| G803 | `1888019c85b1d582687239af7a9aaf6effe1367ab404ffbdcf9739a5d76511f8` |
| G804 | `59bfff1075c1686ff2ffa1ea9428495abe86aa7fe8f1d47cdd7428d43e90b446` |
| G808 | `50badacfbd3087acf7d1dfa2c612b591abfee07ca4ad923e6d5c920f2236e5a1` |
| G809 | `a37edfbcaaa8c73b6dece1c38d9db98e714a126bafef46a3943c9c241d271b98` |

Special task-packet chronology:

- `G824` had become frozen/hash-valid by G850's gate (`728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`) but is unrelated to the Bado repair and was **not used positively**.
- `G830` had a RESULT but still had **no `RESULT.sha256`** at the gate. Its current file hash was `87d373a9e6f0b0fd41c665ac8bf44d2e88bc888521c60a3f88e4368ff5b195aa`; because the required freeze/hash gate was absent, G830 was **not used positively**.

No unfinished sibling result was needed to close G850.

## 3. Repair ledger extracted

The frozen ledger supplied the following obligations, all inserted explicitly into `RESULT.md` rather than merely cited as future work:

1. lower Type-II endpoint `D1<1` under the single-epsilon hierarchy;
2. generic double Heath--Brown expansion carries two log factors;
3. long Type-II coefficient is divisor-bounded, and Bado cites the wrong Lichtman lemma for tail deletion;
4. coupled parent-prime product/range inequalities must be separated before regrouping;
5. coprimality with `N` must come from physical `P_N` support, not from deleting non-coprime discrepancies after formation;
6. moving Buchstab cutoff must be frozen without circular distribution input and with its positive final upper-bound error retained;
7. proper-prime-power de-weighting must use the actual AP discrepancy rather than the false arbitrary-bounded-kernel abstraction;
8. no post-norm reuse of M枚bius/root-number/kappa signs;
9. two-large branch must preserve modulus one-count `(ell,d)->ell d` and the fixed `53/768` exponent reserve.

## 4. Primary sources read directly

### 4.1 Lichtman

Primary source: Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522v1.

Local cached primary text:

`outputs/G38/lichtman_2309.08522.txt`

SHA-256 reported by Local Shell read:

`9025dacb9140a6af714dedd6bb58491f9aae47255d9aef634d682487584381db`

The author source archive referenced by the frozen ledger is

`literature/lichtman_2309.08522_source.tar`, frozen-ledger SHA-256 `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Exact interfaces read directly:

- Proposition 3.2: two rough large variables, divisor-bounded grouped coefficient, modulus ceiling `(x/M)^(2/3-3eps)`, uniform `sup_{a!=0}`, and explicit one-`log n1` variant;
- Lemma 4.1: divisor-function progression bound;
- Lemma 4.2: separation of finitely many monomial inequalities into independent intervals, explicitly uniform in residue;
- Lemma 4.3: preservation of Siegel--Walfisz under divisor-value truncation;
- Proposition 5.2: 1-bounded Type-II coefficients, short rough/SW condition, four `Q1,Q2,Q3` inequalities, and `sup_{0<|a|<x^(1+eps)}` residue range;
- Section 6 factorability/anatomy interfaces.

Current-status search on 2026-09-01 found the arXiv record still at v1 (submitted 2023-08-30) and no later correction/withdrawal affecting these interfaces.

### 4.2 Maynard

Primary text:

`outputs/G38/maynard_2006.07088.txt`

SHA-256:

`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`

James Maynard, *Primes in Arithmetic Progressions to Large Moduli II: Well-Factorable Estimates* is published in Memoirs of the AMS 306 (2025), no. 1543, DOI `10.1090/memo/1543`; AMS/Oxford records checked on 2026-09-01 list publication in 2025.

Relevant primary facts read directly:

- separation lemma reducing coupled inequalities to independent factor intervals;
- proof of the double-divisor proposition explicitly reduces to arbitrary independent factor intervals before applying the estimate;
- large divisor-coefficient tail is removed by the divisor-function bound and global logarithmic normalization.

This primary interval form is used to make the G850 two-log partial-summation reduction source-legal.

### 4.3 Bado status boundary

Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, author-uploaded ResearchGate preprint, 19 Aug 2026, DOI `10.13140/RG.2.2.17384.64003`.

Targeted current search on 2026-09-01 still surfaced it as an August-2026 preprint; no replacement journal version, correction, withdrawal or retraction was found. G850 therefore treats Bado as the object being repaired, not as an imported verified theorem.

## 5. Construction chronology

### 5.1 Repaired margin hierarchy

Fixed compact endpoint distance and final level reserve first. Introduced independent parameters

`epsilon_L << eta_HB`

with explicit constraints

- `4 epsilon_L <= eta_HB`;
- `(1-10 eta_HB)(2/3-3 epsilon_L) > 153/256`;
- `18 epsilon_L < 1/32`.

Used `eta_HB` for medium-factor classification and `epsilon_L` only in source theorem inequalities. This makes

`D1=x^(nu-2 epsilon_L) >= x^(2 epsilon_L)`

for every medium `nu>=eta_HB`.

### 5.2 Type-II substitution

Set `vartheta_*=vartheta(s)-20 epsilon_L`,

`Q1=x^(nu-2 epsilon_L)`, `Q2~x^s`, `Q3=x^(vartheta_*-s-nu+2 epsilon_L)`.

Derived the exact source facets and explicit reserve coefficients. No new facet occurred.

### 5.3 Coupled-range separation and two logs

Applied Lichtman Lemma 4.2 before regrouping. Then proved a placement-by-placement two-log reduction:

- Type II: if the isolated medium factor carries a distinguished HB log, remove that log by one-dimensional Abel summation on the separated interval; all other logs are absorbed in the long divisor-bounded coefficient before truncation/normalization.
- Two-large: retain at most one large log, exactly the source-permitted `log n1`; remove a second large log by Abel summation; logs inside the small grouped coefficient are normalized globally.

No sign is reused in this reduction.

### 5.4 Divisor tail

Used the actual Lichtman Lemma-4.1 architecture. The long interval has exponent at least `2/3+eta_HB`, while the total modulus is at most `153/256-o(1)`, leaving the fixed `53/768` zero-order gap. Large coefficient values are discarded with arbitrary log saving, then the retained coefficient is normalized to 1-bounded. Lemma 4.3 is reserved only for SW preservation when a short coefficient cutoff is applied.

### 5.5 Two-large branch

No-medium geometry gives exactly one large `n`-type factor from each parent and at most ten small remaining factors, hence `M<=x^(10 eta_HB)`. The explicit hierarchy makes Maynard/Lichtman Prop. 3.2's modulus ceiling larger than `x^(153/256)`. The physical support `P^+(d)<Y<ell` makes `(ell,d)->ell d` injective.

### 5.6 Physical coprimality

Carried `d|P_N(Y)` and `ell not|N` from the exact Goldbach sieve before forming discrepancies. No non-coprime expected term is deleted afterward.

### 5.7 Moving cutoff

Used exact Buchstab identity

`S(A_ell,Y)-S(A_ell,ell)=sum_{Y<=p<ell}S(A_{ell p},p)>=0`.

Dropped residual sifting by positivity and used elementary congruence counting `#A_{ell p} << x/(ell p)+1`. Summed packet error and retained the exact final sign

`-S(A_ell,ell)=-S(A_ell,Y)+E_freeze`, `E_freeze>=0`.

### 5.8 Prime powers

Narrowed Appendix-A removal to the actual AP discrepancy. For fixed `(u,v)`, the congruence modulus must divide `uv-N`; the expected modulus sum is reciprocal-phi/polylogarithmic. Proper-prime-power pairs are therefore power-saving. Exact `uv=N` is excluded at sequence definition.

## 6. Diagnostic checker

Created `outputs/G850/CHECKER.py` using the Python standard library only.

Observed output:

```text
piecewise breakpoints: 1/9, 25/224, 25/128, 19/96
min theta(s)-s-1/3 = 1/16 at s = 19/96
max theta(s) = 153/256 at s = 25/128
two-large raw gap = 53/768
Type-II epsilon reserves L2/L3/L4 = 36 38 367/8
explicit hierarchy witness eps_L= 1/10000 eta_HB= 1/2000
a=221/125 rho margin = 159/11050
checks=PASS
```

The checker is diagnostic only; the corresponding identities and inequalities are proved algebraically in RESULT.

## 7. Claim classification at construction close

- `proved from stated inputs`: repaired Proposition 4.5 transfer, including explicit local repairs and exponent hierarchy;
- `literature`: exact Lichtman/Maynard distribution and separation inputs;
- `candidate_breakthrough`: using this repaired proposition as part of Bado's larger `(1+1.768)` theorem chain until the newly assembled proof receives fresh hostile review;
- `open`: binary Goldbach.

## 8. Final validation / freeze

Pre-freeze and post-construction checks:

- `CHECKER.py`: PASS;
- conflict markers: 0 in RESULT/TRACE/CHECKER;
- trailing whitespace: 0 in RESULT/TRACE/CHECKER after normalization;
- NUL bytes: 0;
- placeholder scan on RESULT: none;
- scoped Git status: only `?? outputs/G850/` for this child;
- `git diff --check -- outputs/G850`: clean for tracked scope;
- Local Shell native secret scan on `outputs/G850/**`: zero findings;
- no Lean/lake command run;
- no push run;
- project writes made by G850 are confined to `outputs/G850`.

Frozen `RESULT.md` SHA-256:

`ba9606f246a6fddb3dcbb7c2294fcf26db0c0c611f80196c2697caac76fae97c`

`RESULT.sha256` contains exactly:

`ba9606f246a6fddb3dcbb7c2294fcf26db0c0c611f80196c2697caac76fae97c  RESULT.md`

Post-freeze verification recomputed the same hash and reported `RESULT.md` attributes `ReadOnly, Archive`.

Durable child completion command succeeded with:

- child task: `goldbach-g850-260901`;
- durable status: `completed`;
- legacy task state: `COMPLETED`;
- generation: `0`;
- protocol revision: `1`;
- completion ref: `sha256:ba9606f246a6fddb3dcbb7c2294fcf26db0c0c611f80196c2697caac76fae97c:outputs/G850/RESULT.md`.
