# G87 TRACE

Date: 2026-08-29

Task: `goldbach-g87-260829`

Logical session: `s_7558d41510b3402ac0aab0b2`

Active run: `r_f56ebb6e5bbb1682bd5d63a5`

Plan id: `f75e47af69aa480d8510b48c12830e9c` (Goal mode)

Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`

Write scope: **only** `outputs/G87`.

Forbidden operations respected: no Lean, no `lake`, no push, no reset/rebase/clean, no shared synthesis/audit writes.

## 1. Durable-session setup

1. Started a **new** Local Shell MCP durable logical session in Goal mode.
2. Bound the durable child task exactly as requested:

   ```powershell
   $env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g87-260829 --session-id s_7558d41510b3402ac0aab0b2
   ```

   Result: exit code 0; task bound to the new session.
3. Goal plan steps: bind; read; analyze; write; verify.

## 2. Required project material read

Read the full G87 packet and research protocol, then the requested predecessor audits and route documents:

- `tasks/G87.md`
- `00_RESEARCH_PROTOCOL.md`
- `outputs/G71/RESULT.md`, `outputs/G71/TRACE.md`
- `outputs/G78/RESULT.md`, `outputs/G78/TRACE.md`
- `outputs/G79/RESULT.md`, `outputs/G79/TRACE.md`
- `outputs/G80/RESULT.md`, `outputs/G80/TRACE.md`
- `outputs/G81/RESULT.md`, `outputs/G81/TRACE.md`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`
- `synthesis/PARENT_ROUTE_014_budgeted_one_hole_extremizer.md`
- `synthesis/PARENT_ROUTE_053_reciprocal_high_divisor_log_difference.md`

The key inherited object was independently reconstructed rather than accepted from summaries: for \(A=p_1p_2\asymp N^{1/2}\), \(p_1,p_2\asymp N^{1/4}\), the low sector asks for simultaneous primality of \(t=p_3\asymp N^{1/2}\) and \(N-At\), with the physical derivative coefficient \(\log p_3=\Lambda(p_3)\).

## 3. Adversarial predecessor check

A material conflict exists between G80 and G81.

- G80 gives a positive-box PNT averaging construction proving that the **raw** low-cell quantity is of critical order \(N/\log^2N\) for infinitely many even targets; hence a uniform raw `o(N/log^2 N)` claim is false.
- G81 says that this little-o target had not been mathematically refuted and emphasizes the parity barrier.

I re-read the decisive G80 segment and checked its exponent bookkeeping. The product of the four PNT-scale factors is

\[
(X^{1/4}/\log X)(X^{1/4}/\log X)(X^{1/2})(X)=X^2/\log^2X,
\]

while only \(O(X)\) target \(N\)'s occur. Therefore some target has size \(\gg X/\log^2X\). The interval constants in G80 are chosen to retain the canonical low-cell inequalities for large \(X\). I found no defect that would rescue the uniform raw little-o claim.

Decision: **G80 overrides G81 on this narrow point.** G81 remains useful for its structural warning that AP distribution does not by itself impose primality on the quotient.

## 4. Primary-source checks

### 4.1 Fouvry–Radziwiłł

Local primary TeX:
`literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`.

Checked the unbalanced convolution range and fixed-residue wording. At \(Q=x^{1/2}\), the classical branch gives a short variable of exponent \(1/72\), not \(1/4\). The coefficient is a convolution/AP coefficient, not the two-prime reflected correlation.

### 4.2 Thomas Wright, arXiv:2604.25177

Local primary TeX:
`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`.

Checked the current local theorem/corollary source, not only the arXiv abstract. The improved branch has

\[
N_{short}\le Q^{-33/28}X^{17/28-\varepsilon}.
\]

At \(Q=X^{1/2}\), exponent = \(17/28-33/56=1/56\). This improves FR's \(1/72\) but is still far below \(1/4\). Another branch permits only \(X^{7/90-o(1)}\). Common residue restrictions and the one-prime/convolution nature remain fatal.

Fresh arXiv record was checked on 2026-08-29 to ensure the paper/title/current record had not been superseded.

### 4.3 Assing–Blomer–Li

Local primary TeX:
`literature/assing_blomer_li_2005.13915.tex`.

Checked both the uniform Titchmarsh theorem and the prime-AP corollary. This is the closest baseline on **large residue size**: the relevant prime-AP statement permits a numerator/residue parameter as large as about \(x^{1+\delta}\) and \(Q\le x^{1/2+\delta}\) under its hypotheses. But:

- the Titchmarsh theorem's second arithmetic coefficient is \(\tau\), not primality;
- the prime-AP statement does not enforce primality of the quotient \((N-q)/A\);
- the modulus average does not directly select only the exact rough balanced semiprimes \(p_1p_2\).

### 4.4 Maynard III

Cached primary text:
`outputs/G58/_maynard_uniform.txt`.

Checked the weak-equidistribution and almost-uniform factorization ranges. The paper genuinely removes fixed-residue dependence, but the relevant factorization patterns require conveniently sized factors (including a factor around at most \(x^{1/10-o(1)}\) in one regime), incompatible with an exact \(x^{1/4}\times x^{1/4}\) semiprime. The result still concerns prime AP distribution, not a prime quotient as a second condition.

Fresh arXiv record for `2006.08250` was checked.

### 4.5 Runbo Li, arXiv:2602.20917

Cached primary text:
`outputs/G38/runbo_li_2602.20917.txt`, plus fresh current arXiv record.

Checked the bilinear-modulus theorem inequalities:

\[
Q_1^2Q_2<x^{1-\varepsilon},\qquad Q_1^7Q_2^{12}<x^{4-\varepsilon}.
\]

At the G87 balanced split \(Q_1=Q_2=x^{1/4}\):

- first exponent = \(3/4<1\), passes;
- second exponent = \(19/4>4\), fails.

Thus the headline total level \(9/17\) does **not** cover the exact balanced split. The theorem also uses fixed nonzero residue \(a\) and controls one prime in AP rather than two simultaneous prime values.

### 4.6 Milićević–Qin–Wu, arXiv:2511.07550

Fresh primary arXiv record checked; the theorem is a bilinear Kloosterman-sum estimate for arbitrary admissible modulus. Combined with G71's exact application bookkeeping, its saving is too small at the specific bridge and, more fundamentally, it does not itself output a Goldbach prime-pair main term.

### 4.7 Grimmelt–Merikoski, arXiv:2508.17979

Fresh primary arXiv record checked. It proves strong divisor-function equidistribution, including almost-all moduli of exponent \(2/3\) and special two-small-factor geometry. Fatal mismatch: arithmetic coefficient is \(d_2\), not a second prime.

### 4.8 Pascadi, arXiv:2505.00653

Fresh current arXiv record checked. Important correction to stale secondary summaries: the current abstract states primes with triply-well-factorable weights up to \(x^{5/8-o(1)}\), not merely the older smaller numerical exponent. This stronger level still does not fix G87: the exact rough balanced semiprime selector and the prime quotient are absent.

### 4.9 Banks–Shparlinski, arXiv:2506.08787

Fresh primary abstract checked. Their multiple Möbius sums include ternary-Goldbach-type analogues; the abstract explicitly says corresponding binary versions remain out of reach. Used only as structural corroboration, **not** as a theorem proving impossibility of G87.

### 4.10 Zongkun Zheng, arXiv:2512.22798 — new near-hit found in search

Fresh primary HTML/theorem statement checked. Theorem 1.1 counts a single prime satisfying two simultaneous congruences. It allows

- one residue \(|a_1|\le\log^B x\),
- the other \(|a_2|\le x\),
- an arbitrary divisor-bounded weight for one modulus family,
- a well-factorable weight for the other,
- one modulus exponent \(\theta\le7/36\).

G87's quarter-scale factor requires \(1/4\), exceeding \(7/36\) by \(1/18\). More fundamentally, simultaneous congruences on one prime still do not impose primality on the quotient.

### 4.11 Zhiyuan Yang, arXiv:2608.13299 — newest clearly relevant item found

Fresh primary arXiv HTML checked on 2026-08-29. Paper date: 2026-08-13. It gives convolution-type Bombieri–Vinogradov theorems with well-factorable weights and strong levels. It does not provide an asymptotic for the two-von-Mangoldt reflected pair

\[
\Lambda(t)\Lambda(N-p_1p_2t)
\]

averaged over the exact rough balanced semiprime coefficient, and the relevant theorem retains fixed-residue dependence. Therefore it is a near-hit in distribution technology only.

## 5. Fresh-search scope

Searched current arXiv/web records for the requested named families and adjacent 2024–2026 work on:

- prime APs beyond the square-root barrier;
- convolution-type BV estimates;
- uniform/large residue classes;
- factorable, smooth, bilinear and trilinear moduli;
- simultaneous arithmetic progressions;
- bilinear Kloosterman estimates;
- divisor shifted correlations;
- Möbius analogues of Goldbach correlations.

No current theorem found during this search matched all of:

1. \(p_1,p_2\asymp N^{1/4}\) rough balanced coefficient;
2. varying Goldbach target \(N\);
3. simultaneous primality of \(t\) and \(N-p_1p_2t\);
4. derivative/log weight and Route006 endpoint uniformity;
5. explicit main term with a remainder small after outer normalization.

This is a literature-audit conclusion, not a universal nonexistence claim.

## 6. Derived normalization checks

For \(A=p_1p_2\), \(A\) odd, \((A,N)=1\), directly computed the local two-linear-form singular factor:

\[
\mathfrak S_A(N)=\mathfrak S(N)\prod_{p\mid A}\frac{p-1}{p-2}.
\]

For quarter-scale \(p_1,p_2\), the extra product is \(1+o(1)\).

Hardy–Littlewood main-term size was recorded in RESULT only as **HEURISTIC**. It predicts critical \(N/\log^2N\) scale after the outer \(p_1,p_2\) prime densities. No heuristic was promoted to a proof.

Also checked the normalization warning from Routes010/053: Route010's \(2e^\gamma\log2\) threshold belongs to the **centered signed** aggregate and must not be multiplied by, or directly compared to, a raw singular-series main term from one physical cell.

## 7. Provenance hashes of main local inputs

SHA-256 values recorded before writing outputs:

- `tasks/G87.md`: `435239E7E4D2830C2DFFF4F82D4A447DB8542C8B3C79DB6ACDCA6C4B33B752C3`
- `00_RESEARCH_PROTOCOL.md`: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- Wright local TeX: `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`
- ABL local TeX: `5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`
- Fouvry–Radziwiłł local TeX: `6206814742ED079D75742556D0A214F3E8DB97419AA813D4C0CB4E6ACB052CB7`
- Maynard cached primary text: `A2BA8DEC1816BE8B4A3D9C732EE1FEA31A8FB6DB09AE2E2C9B9BC80E0C26346B`
- Runbo Li cached primary text: `3BE6CD6BD35CE83582C2336C16E03FE88FA930350202ED0FD5F7963EBA61565B`
- G80 result: `3291E7D19129BE1D128EA64C7088FB0824C2B08095251289BB1C5351AE3FDC82`

## 8. Output stage

Created only:

- `outputs/G87/RESULT.md`
- `outputs/G87/TRACE.md`

No files outside `outputs/G87` were modified by this child.

## 9. Final verification and RESULT hash

Final byte-level SHA-256 of `outputs/G87/RESULT.md`:

`E1D85ABABB4F74CDBB6D6F03FAF92FC7D9F0BE0F7909167AD7651E711B37B0A0`

Independent arithmetic recheck immediately before completion:

- Wright exponent: `17/28 - 33/56 = 1/56 = 0.017857142857...`.
- Fouvry–Radziwiłł exponent: `17/36 - 11/24 = 1/72 = 0.013888888888...`.
- Zheng quarter-scale gap: `1/4 - 7/36 = 1/18 = 0.055555555555...`.
- Runbo Li balanced second constraint exponent: `(7+12)/4 = 19/4 = 4.75 > 4`.

Directory-scope check immediately before completion found exactly `RESULT.md` and `TRACE.md` under `outputs/G87`; Git reported only `?? outputs/G87/` for this task scope.

Durable completion reference to be used:

`sha256:E1D85ABABB4F74CDBB6D6F03FAF92FC7D9F0BE0F7909167AD7651E711B37B0A0`

## 10. Durable completion

The first completion attempt included an obsolete/unsupported `--session-id` option and was rejected by argparse before any state transition. I then read the current CLI help and retried with the supported schema:

```powershell
$env:PYTHONPATH='src'; python -m lws child-complete goldbach-g87-260829 --completion-ref 'sha256:E1D85ABABB4F74CDBB6D6F03FAF92FC7D9F0BE0F7909167AD7651E711B37B0A0' --json
```

Verified LWS response:

- `child_task_id`: `goldbach-g87-260829`
- `durable_task_status`: `completed`
- `legacy_task_state`: `COMPLETED`
- `generation`: `1`
- `protocol_revision`: `4`
- `completion_ref`: `sha256:E1D85ABABB4F74CDBB6D6F03FAF92FC7D9F0BE0F7909167AD7651E711B37B0A0`

A subsequent `lws status --json` lookup confirmed that the completed task remains bound to logical session `s_7558d41510b3402ac0aab0b2`.
