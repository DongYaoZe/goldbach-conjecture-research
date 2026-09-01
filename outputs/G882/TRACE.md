# G882 TRACE

Date: 2026-09-01  
Task: conductor-1 principal source-projector H4 branch  
Durable session: `s_3a8e0a908838a163c559b468`

## 0. Scope and protocol

Read before finalization:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G882.md`, SHA-256 `b72e89615defa8568171d6c4aecce9a1fe9f774d3421071c7183a1980fbc7865`.

Constraints followed: fixed adversarial even target; no target averaging; no Lean/lake; no push; writes only under `outputs/G882`; preserve physical sign chronology; finite computation diagnostic only.

## 1. Dispatch dependency gate

The task explicitly prohibited positive use of unfinished G824/G830 unless they became frozen/hash-valid before the dependency gate.

Gate check during G882:

- G824 RESULT SHA `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`; matching sidecar present. It had become frozen, but G882 did not need it positively.
- G830 RESULT SHA `87d373a9e6f0b0fd41c665ac8bf44d2e88bc888521c60a3f88e4368ff5b195aa`; `outputs/G830/RESULT.sha256` absent. G830 remained non-frozen and was not used positively.

Hash-validated positive project inputs:

- G785 `008a687a9c4c9d6738e55b424af99f3e1b477f1308346d8a416f3f882390b98f`;
- G831 `5a3353b3ef6439ab003c7d1352b603e3dcc017136778fa63d89154051e8df517`;
- G734 `e07837449a555f658af52bf5c13e7da4e476cff5a7404c1828f899d0b94eb8cf`;
- G735 `706aa72ea527bb782d3df9e5c417a4d11bd38ad5561bba56612d608ec4499832`;
- G716 `c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371`;
- G567 `bc59b4a21412000c7696251a7da7852369ef588a53c647623d5ac639f806bf66`;
- G572 `cac2ce76dbd141fe9f58ba4b7da6e13c27613034860ce773607fd25db1458ceb`.

## 2. Starting issue from G785/G831

G785 and hostile G831 prove the unmatched exceptional pole-centering reductions for every nonprincipal source projector `q_xi>1`, but deliberately retain a possible `xi=1` subtype because the inherited phrase “primitive real quadratic” did not explicitly fix whether conductor 1 was excluded by convention.

If `xi=1` is allowed, the source projector is

`P_1^(tau)` with Dirichlet series `-zeta'(s-i tau)/zeta(s+i tau)`, so ordinary zeta/prime poles cannot be removed by Deuring--Heilbronn.

Task question: is this a real separate H4 branch, an exact cancellation, or lower-dimensional/negligible?

## 3. Exact ordinary-pole derivation

Re-derived directly from

`P_1^(tau)(m)=sum_{ab=m} mu(b) log(a) (a/b)^(i tau)`:

`sum_m P_1^(tau)(m)m^-s = -zeta'(s-i tau)/zeta(s+i tau)`.

For `tau != 0`, at `s_tau=1+i tau`, put

`a_tau=1/zeta(1+2 i tau)`,
`b_tau=(1/zeta)'(1+2 i tau)`.

The Laurent principal part is

`a_tau/(s-s_tau)^2 + b_tau/(s-s_tau)`.

The exact coefficient model with this principal part is

`p_tau(m)=m^(i tau)(a_tau log m+b_tau)`.

Its Dirichlet series is

`-a_tau zeta'(s-i tau)+b_tau zeta(s-i tau)`.

At `tau=0`, the removable limit is `p_0=1`, while `P_1^(0)=Lambda`. Therefore the ordinary centered central coefficient is `Lambda-1`.

This agrees with hostile-certified G567/G572/Route250, but G882 does not spend their aggregate outer-Mobius deletion again.

## 4. Exact conductor support closes the convention

Frozen G734/G716 exact real-mask algebra:

`eta_d=xi psi_d`, `(d,q_xi)=1`, `cond(eta_d)=q_xi d`, with `d` odd squarefree dangerous-mask product.

Outer-only means `eta_d=chi_*`, hence `q_*=q_xi d`.

Set `xi=1`, so `q_xi=1`. Exact conclusion:

`d=q_*`.

Consequences:

- any `q_*` with nontrivial 2-primary conductor makes the branch exactly empty, because `d` is odd;
- otherwise `q_*` is odd squarefree;
- the exact selected quadratic mask coefficient is `mu(q_*) chi_*(c_h a_h)/phi(q_*)`, up to label-preserving local factors.

No physical Mobius sign was used.

## 5. Primary-source exceptional-conductor lower bound

Primary source re-read directly:

`outputs/G610/sources/kmt_mainthms.tex`, SHA-256
`48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.

Relevant passage: proof of KMT Corollary `cor_mobius`. For fixed epsilon, among `m<=X^(epsilon^200)` with a real character zero deeper than `1-c0/log(X^(epsilon^200))`, all such moduli are multiples of one `q0`, and Landau--Page plus Siegel gives `q0 >> (log X)^B` for arbitrary fixed B.

Current-status check on 2026-09-01:

- Wiley/Proceedings of the London Mathematical Society page for DOI `10.1112/plms.12546` still lists *Multiplicative functions in short arithmetic progressions* as a published research article (127 (2023), 366--446), with no withdrawal/correction notice found affecting the used result.
- arXiv record `1909.12280` remains available.

Scale attachment:

Frozen G735 gives

`log q_* <= O_A(sqrt(log N))`,
`delta_*=1-beta_* <<_A (log N)^(-73/100)`.

Let `L=log N` and choose auxiliary

`X_dagger=exp(K_A sqrt(L))`

with `K_A` large enough that `q_*<=X_dagger^(epsilon^200)`. Then

`delta_* log(X_dagger^(epsilon^200)) << L^(-23/100) -> 0`,

so the synchronized zero is eventually deep enough for the KMT exceptional-modulus criterion. Thus the KMT `q0` divides `q_*`, and

`q_* >= q0 >>_B (log X_dagger)^B ~ L^(B/2)`.

Since B is arbitrary, `q_* >>_C L^C` for every fixed C. Ineffective constants are acceptable for the fixed-log classification.

## 6. Arithmetic coefficient deletion

For odd squarefree `q_*`, each `p-1>=sqrt(p)`, hence

`phi(q_*)>=sqrt(q_*)`.

Thus the forced mask coefficient `1/phi(q_*)` beats any fixed power of `1/log N`.

Frozen G734 exact full quadratic mask l1 identity:

`sum_{e|D_+} 1/phi(e)=D_+/phi(D_+)`.

Elementary collar bound used to avoid a new external theorem:

`log(D/phi(D)) <= 2 sum_{p|D}1/p` for odd squarefree D.
If the prime divisors are ordered increasingly, the j-th is >=j+1, so the reciprocal sum is at most a harmonic number. Hence

`D/phi(D) << (1+omega(D))^2 << (1+log D)^2`.

Frozen H4 support has `log D_+=O_A((log log N)^4)`, therefore the complete label-preserving mask collar is only `L^o(1)`.

After requesting spare logarithms in the Siegel lower bound:

`(1/phi(q_*)) (D_+/phi(D_+)) <<_{A,C} L^-C`

for every fixed C.

This coefficient appears before any positive norm and before any use of physical `mu(v),mu(n),mu(t_h)` or other signs. Therefore the whole conductor-1 descendant is arbitrary-log negligible relative to the same unsigned physical one-count envelope already used by the mask/cell ledger.

## 7. Classification reached

- ordinary principal zeta pole: genuine and explicitly identified;
- exact cancellation with another physical term: not found and not required;
- separate live H4 branch: NO;
- reason: exact outer-only conductor law forces `d=q_*`, and the resulting mask coefficient is arbitrary-log small at the synchronized exceptional scale.

Therefore the maintained unmatched frontier may impose `q_xi>1` after G882 without depending on a naming convention for the conductor-1 principal character.

No conclusion changes for:

- nonprincipal outer-only short centered remainder;
- nonprincipal outer-only long `v` residue and fully centered remainder;
- matched short exceptional main;
- matched long exceptional residue.

H4 remains OPEN. Goldbach remains OPEN.

## 8. Diagnostic

Created `outputs/G882/CHECKER.py`, standard library only.

Recorded run:

```text
G882 EXACT/FINITE DIAGNOSTICS PASS
projector_zero_twist_checks 1199
odd_squarefree_phi_checks 2026
mask_l1_identity_checks 900
conductor_support_checks 9702
collar_bound_checks 1200
finite checks are diagnostic only
```

Checker SHA-256 before final freeze:
`fd0cce20cc251a208cc863967fd0989386c708a8cdd7496c17a7ef538a028a99`.

## 9. Finalization

Final checker and syntax compile both passed. Generated `__pycache__` was removed.

Task-owned file set before completion:

- `CHECKER.py` — 3296 bytes;
- `RESULT.md` — 22174 bytes;
- `RESULT.sha256` — 77 bytes;
- `TRACE.md` — trace/provenance record.

`git status --short -- outputs/G882` reported only the task-owned untracked directory `?? outputs/G882/`; every write issued by this child targeted `outputs/G882`.

Secret scan over `outputs/G882/**/*`: zero findings.

Final frozen RESULT SHA-256:

`d853d388c7b24617ea2ae92995e5858fa9037b1ec8ebc72c584e5a8ea9107311`.

`RESULT.sha256` contains the matching hash, and `RESULT.md` was marked read-only. A post-freeze re-hash matched exactly.

Durable session report/finish is the final administrative action after this trace update.
