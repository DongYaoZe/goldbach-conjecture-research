# G760 TRACE

Date: 2026-09-01
Task: `tasks/G760.md`
Durable session: `s_6f02a57ef83dfabaf486d188`
Goal: reconstruct Li–Liu `(1+1.9)` sieve weights and branch labels in project notation.

## 1. Protocol and task read

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G760.md`.

Constraints observed:

- one fixed adversarial even `N` throughout;
- no target averaging;
- no Lean/lake;
- no push;
- writes restricted to `outputs/G760`;
- no reuse/invention of physical Möbius/kappa/root-number signs after positivity;
- Goldbach not to be claimed.

A durable logical session was started and a Goal plan created with six stages: primary-source verification, exact branch reconstruction, `G_i`/switching reconstruction, numerical audit, output writing, and freeze/hash/scope completion.

## 2. Evidence classification

### Frozen/hash-validated planning evidence

Read-only use was made of completed `outputs/G745/RESULT.md` after confirming its `RESULT.sha256` matched. G745 had already preserved a current Li–Liu source bundle. Its conclusions were used only to locate the source and to cross-check high-level context.

### Unfinished sibling evidence

`outputs/G751` was inspected only for existence; it had no completed `RESULT.md` at this time. No G751 mathematical conclusion was imported.

No unfinished G759 conclusion was used.

### Primary evidence used positively

The actual proof reconstruction was performed directly from:

`outputs/G745/sources/li_liu_src/1+1.9v2.tex`

which is the preserved arXiv v2 TeX source.

Hashes recomputed independently in this run:

- TeX: `819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`;
- source tarball: `f183fd810dddb5fd1ac94040b769f1d906ab16b78d7f16a68e28b7e3acd03353`.

The live arXiv record was also checked on 2026-09-01. It lists arXiv:2606.05224v2 as current, v1 submitted 2026-06-01 and v2 revised 2026-08-08, with no withdrawal marker.

## 3. Primary-source locations read

Key TeX regions inspected directly:

- linear-sieve setup and well-factorable upper/lower weights: approximately lines 580–680;
- Goldbach `D_{1,a}`, `A`, Proposition 4.1 and pointwise `w(n)`: approximately lines 840–900;
- Proposition 4.3 and exact `G_1,...,G_12` definitions: approximately lines 1020–1075;
- Theorem 1.1 parameter specialization and `G_1,G_2`: approximately lines 1750–1900;
- `G_4,G_5,G_6,G_7`: approximately lines 1900–2070;
- switching analysis and `G_3,G_8,G_9,G_10`: approximately lines 2070–2215;
- `G_11,G_12` and completion/numerical ledger: approximately lines 2215–2330.

## 4. Exact branch reconstruction

The source defines

`D_{1,a}(N)=|{p<=N: N-p=rq, r<=q^(a-1)}|`

with `r=1` or prime and `p,q` prime.

For `1<a<2`, reconstructed the exact disjoint one-count decomposition

`D_{1,a}=D_prime+D_semi^(a)`.

Reason: `r=1` gives a prime complement; `r` prime gives a composite semiprime complement. The ordered allowed factorization is unique because `r<=q^(a-1)<q`.

For `a=1.9`, independently rederived

`r<=q^(9/10)` iff `r<=m^(9/19)` and `q>=m^(10/19)` for `m=rq`.

## 5. Earliest merge audit

Two distinct merge points were recorded.

1. Semantic: the definition of `D_{1,a}` already combines `r=1` and `r` prime in one count.
2. Algebraic certificate: Proposition 4.1 defines one scalar weight

`w=1_{P->=N^alpha} - 1_{Omega=2,P->=N^tau} + 1_{Omega>=3,P->=N^tau} - 1_{Omega>=3,P->=N^alpha}`.

The primary proof's case analysis shows `w=1` exactly for a prime complement or a semiprime complement with smaller factor in `[N^alpha,N^tau)`. Thus the prime and admitted semiprime branches receive the identical `+1` coefficient at this point.

This yielded the exact branch-labelled truncated identity

`sum_{m in A} w(m) = D_prime^A + D_semi^{A,[alpha,tau)}`.

The source only has `D_{1,a} >= sum_A w`; it is not an exact representation of the full D count.

For `a=1.9`, the raw `Omega>=3, P->=N^tau` positive term vanishes, as stated by Proposition 4.1 for `a>1.5+3eps`.

## 6. Sign-preserving sieve audit

Read the source's well-factorable linear sieve:

- upper weights `lambda_l^+` multiply the remainder terms in the upper inequality with `F(s)`;
- lower weights `lambda_l^-` multiply the remainder terms in the lower inequality with `f(s)`;
- `L=exp(8 eta^-3)` and `E << eta + eta^-8 e^K (log Q)^(-1/3)`.

No project Möbius/root-number sign occurs in this Li–Liu certificate, so none was imported or reintroduced.

The final coefficient directions were checked:

- positive terms `G1,G2,G6,G7`: lower bounds;
- negative terms `G3,G4,G5,G8,G9,G10,G11,G12`: upper bounds.

## 7. `G_i` reconstruction

Read Proposition 4.3 directly and transcribed all `G_1,...,G_12` supports and sieve cutoffs into `RESULT.md`.

For Theorem 1.1 checked the exact specialization:

- `a=1.9`;
- `alpha=4/53`;
- `beta=4/33`;
- `gamma=3/11`;
- `tau=9/19-eps`;
- `N>exp(exp(10 eps^-3))`;
- final combinatorial error `O(N^(49/53))`.

Important logical classification: Proposition 4.3 is a lower-bound inequality after nested Buchstab manipulations and discarded nonnegative terms. It is not an exact branch decomposition.

## 8. Switching reconstruction

Read the `G8` switching construction directly.

Original configuration:

`N-p0 = p1 p2 p3`.

Source sets switched product `m_sw=p1 p2`, sums the old residual `p3` as the new prime variable, and creates

`b=N-m_sw p3=p0`.

Then an upper sieve is placed on `b` through a switched set `B` and cutoff `N^(1/2)`.

This explains the correct project interpretation: switching changes which primality condition is summed and which is sifted; it does not recover the prime/semiprime target branch label. The source explicitly notes that the switching principle yields upper bounds, not lower bounds.

The analogous upper-bound treatment of `G3,G9,G10` was checked, including the `p1<N^(1/10)` sharper input for `G9` and the residual cutoff `(N/p1p2)^(1/2)` for `G10`.

### Source-internal hypothesis mismatch found

The stated well-factorable linear sieve lemma `Sieve-WF` assumes `2<=z<=Q^(1/2)`. In the `G8` switching paragraph the source explicitly says it applies `Sieve-WF` with `S(B;P(N),N^(1/2))` and `Q=sqrt(N)/log^B N`. Hence the displayed application has `z=N^(1/2)>Q^(1/2)` and is outside the lemma's written hypotheses.

The same source also states a standard upper linear sieve with `F(s)` valid for `1<=s<=3`, and the switched argument supplies absolute `R1+R2` error sums of the kind standard upper sieve requires. This makes a local repair plausible, but G760 did not complete a theorem-by-theorem repair audit. The issue is therefore preserved as a source caveat and delegated to the independent source-audit line rather than silently normalized.

## 9. Numerical audit

Primary-source constants transcribed:

- `g1 >= 14.87710`;
- `g2 >= 9.11587`;
- `g3 <= 0.84289`;
- `g4 <= 23.60636`;
- `g5 <= 19.51976`;
- `g6 >= 1.63357`;
- `g7 >= 3.79029`;
- `g8 <= 0.60962`;
- `g9 <= 5.27231`;
- `g10 <= 5.40996`;
- `g11 <= 0.10191`;
- `g12 <= 0.66821`.

Created diagnostic-only exact-decimal checker:

- `numerical_ledger.py`, SHA-256 `1dd69768bdd37baa16e09e1a8cad9750dd429ec80a234d30e4f3c9b926ff9530`;
- `numerical_ledger.txt`, SHA-256 `11eb1d8a2cab3c1b156e5204558aab87b14d39c73cbfe1967ea7a82abaa6348d`.

Output:

`positive=59.17103`

`negative=59.16931`

`net_4D=0.00172`

`net_D=0.00043`

`LEDGER_CHECK=PASS`

This check is diagnostic only; the analytic inequalities remain literature-dependent.

## 10. Main finding for parent integration

The exact branch-sensitive interface is Proposition 4.1 **before** the common `w=1` scalar is allowed to erase the label.

The later negative `G_i` terms cannot be re-labelled as “semiprime mass”. Therefore a future bridge must propagate a two-component or otherwise branch-sensitive weight through Buchstab/switching itself; it cannot subtract existing final `G_i` upper bounds from the Li–Liu `0.0004` theorem and claim a prime-prime residue.

Goldbach remains OPEN.

## 11. Files written by G760

Only under `outputs/G760`:

- `RESULT.md`;
- `TRACE.md`;
- `numerical_ledger.py`;
- `numerical_ledger.txt`;
- `RESULT.sha256` to be written after final review/freeze.

## 12. Final validation before freeze

- Secret scan over `outputs/G760/**/*`: **PASS**, zero findings.
- Scoped Git status shows only the untracked task directory `outputs/G760/` for this child; no write outside the assigned directory was performed by G760 tooling.
- `git diff --check -- outputs/G760`: no tracked whitespace error reported (files are currently untracked).
- Output inventory before freeze: `RESULT.md`, `TRACE.md`, `numerical_ledger.py`, `numerical_ledger.txt`.
- Text-integrity scan: no non-newline control characters in `RESULT.md` or `TRACE.md`.

`RESULT.md` freeze/hash result:

- attributes: `ReadOnly, Archive`;
- SHA-256: `9409bef52354959837eba230e4fb11cd50312c89afe8650c4526eaca2b612647`;
- `RESULT.sha256` stored value re-read and matched the live file hash: **PASS**.

Durable Goal/session completion follows this verified immutable result.
