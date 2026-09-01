# G716 TRACE

Date: 2026-08-31
Durable child: `goldbach-g716-260831`
Session: `s_d6d9e23496087bb0d35719dc`

## 0. Protocol / scope

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G716.md` before substantive source use. G716 has no strict blind fence. Only `outputs/G716` is writable. No Lean/lake and no push.

Task focus: hostile audit G709/Route363 matched-pole mask deletion, especially primitive/imprimitive descent and possible label recombination.

## 1. Sources read

Certified/project sources read directly:

- Route357 global exceptional-scale synchronization;
- candidate Route363;
- current G709 RESULT, TRACE, checker, and sidecar;
- Route303 bare-third-direction no-cancellation;
- G610 repaired coherent pole algebra;
- G639 hostile mask/localizer audit;
- G660 exact auxiliary mask-conductor ledger;
- Route332 / Route361 short-`v` finite rule;
- G677/G705 target-sharing and short-`z` algebra;
- G698/G699 synchronization hostile audits.

Primary text read directly:

- Ford--Maynard--Tao preserved Landau--Page Lemma 2.1;
- KMT `linnik.tex` exceptional real/simple uniqueness statement;
- KMT `mainthms.tex` primitive inducing-character usage / exceptional-character bookkeeping.

No withdrawn/corrected theorem is used positively.

## 2. Independent hostile reconstruction

Starting with primitive projector label `xi` and target-sharing `u=hv`, re-derived

`mu(hv)mu(g_h)=mu(v)mu(t_h)`.

At each dangerous odd mask prime, exact Fourier expansion of the excluded residue gives a nonprincipal quadratic component. For quadratic `psi_p`, inversion of `a_h v` contributes a second `psi_p(v)`, so both moving variables acquire the same twist:

`xi(v)xi(n) -> (xi psi_p)(v)(xi psi_p)(n)`.

For squarefree selected product `d`, exact coefficient is `mu(d)psi_d(c_h a_h)/phi(d)` up to label-preserving factors.

G660's ledger gives `(d,q_xi)=1`; therefore the product character is primitive of exact conductor `q_xi d`. This immediately prevents a nonprincipal selection `d>1` from preserving the primitive label.

## 3. Imprimitive descent audit

Derived directly from Euler products:

`L(s,tilde chi)=L(s,chi) product_{p|Q,p∤q}(1-chi(p)p^{-s})`.

For `Re(s)>0`, every added factor is nonzero by modulus `<1`. Hence induced/imprimitive presentations preserve the near-one zero/pole set of the unique primitive inducing character. The logarithmic derivative differs only by an analytic finite Euler correction in this half-plane.

Therefore:

- primitive label mismatch cannot disappear after common-modulus lifting;
- descending again returns the same unique primitive labels;
- no auxiliary term with `xi!=eta` becomes a matched pole through induction.

Also checked the additive nature of mask restoration: pole orders from distinct Fourier summands do not multiply across the sum.

## 4. Surviving functional audit

The matched label-preserving branch remains only for `xi=eta=chi_*` and repaired coherence `r_h^* in {1,2}`.

Long: the honest current theorem wall is the localized projector+n double-residue with the long `mu(v)chi_*(v)` sum explicit. The completed bare `v` series has the third pole, but localized extraction is still open.

Short: finite `v` is entire. After target-sharing compression the exact wall is the one-dimensional `z=un` finite main; no third pole is legal.

Unmatched: retain projector-only and outer-only `A_{xi,d}` functionals. Outer-only has one moving exceptional direction in short `v`, two on completed long `v`; projector-only has only the projector direction.

## 5. G709 provenance anomaly

Direct byte scan of current `outputs/G709/RESULT.md` found exactly one unexpected control byte:

- byte offset 6342: `0x0c` form-feed;
- surrounding text decodes as `1-\x0crac1{p-1}`, clearly intended `1-\\frac1{p-1}`.

Current actual RESULT hash and `RESULT.sha256`:

`7086B9E2BC5C38FB68B00C8D40AE2F58B770992286651F97E664B2C2989465F6`.

But G709 TRACE lines 521--526 claim that this form-feed was repaired and the final frozen hash became:

`4ED52B1972DEF3CC6352E48DD1DE6A499F726752B1458BE3874BCBDDA1224152`.

The current workspace contradicts that TRACE claim. G716 treats this as an artifact/provenance REPAIR and does not mutate G709.

## 6. Verdict logic

Potential hostile failure modes checked:

1. nonprincipal mask preserves label after primitive reduction — refuted by exact conductor product;
2. distinct primitive labels become same on a common imprimitive modulus — refuted by unique primitive induction + Euler factors;
3. finite Euler factors create exceptional poles — refuted for Re(s)>0;
4. projector-only and outer-only summands recombine into triple pole — refuted by linearity;
5. short finite `v` secretly restores third pole — refuted by Route332/Route361 entire finite transform;
6. complex local characters combine to real exceptional character — on coprime CRT components a globally real character forces every local component real; quadratic sector is exhaustive.

No mathematical counterexample to Route363's central deletion was found.

Overall classification chosen: **REPAIR**, because the primitive/imprimitive invariance lemma should be explicit in the promoted statement and G709's frozen provenance is internally inconsistent. The mathematical core itself is PASS.

## 7. Source hashes

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
5214E301BD6C8BD36253AD65187E327DBD1C9FF05B36D85F47806F4C2C2F2516  tasks/G716.md
830CFB331F0B9A01C9CDC85348E4B4928364E5B431C805BC9CBCBAF15EFA27E0  Route357
C6B1709711C29BE6C4BC48BD6EF9BF5753EAAB7FA9058C7EB5EED09CB779BA94  Route363 candidate
7086B9E2BC5C38FB68B00C8D40AE2F58B770992286651F97E664B2C2989465F6  outputs/G709/RESULT.md current disk
53E27BB8A832AC4986526C2E5979F1DECBC8D7CDCA09718782ECEA99E2F022FB  outputs/G709/TRACE.md
10796C83044E52DFA91F70E966692242E80F1BD3A3306E3F4C3C44257BED0EC5  Route303
BC52EBC223A2EDCD82AA35C2A2E1FA352235FE2D37342B2AC566CAE41A5C7FC8  outputs/G610/RESULT.md
2D967F9C1525249F91A332A61623F86A2A1E130AF9A3A6D101C5E69F82809012  outputs/G639/RESULT.md
D40A14FDC9E50EE7A18EAED5D1A9F85286B8DC67A0194860AFC109F49FB0528D  outputs/G660/RESULT.md
50CC957265B65677BA1EFEEE0D0ED2B5A04063B9FB61006A059FF829F90CAC4F  Route332
A213EEBB51C3F8F21AB97B31351D894AB70F2DDA245B73B07402D3908334B4B9  Route361
336DE54B4D7E5FA60B36A7977096A34E2740C675100290698F8E9FBD1A1149A0  outputs/G705/RESULT.md
A344F8271477ABFB95E24C90709F5A4F8665DB312E4592F2AD017F2057CDA871  outputs/G677/RESULT.md
F82C49E3FE55E15CE3AB6BB332E4997102592E65E63A5F470787BA448822E216  outputs/G661/RESULT.md
1F849F643F06A749B3C7E8348F337D3C4DB9A2AA2BE568397E33D793B4AC7565  outputs/G698/RESULT.md
86FE3AB5B52CB510F388FC2C84B0B0319A7723B863751E06F97DCCF4AA9CAE3A  outputs/G699/RESULT.md
91CB1390B7C85026C973D27BF1CA890029E0C9D3B94EA05565F6295069398803  Ford–Maynard–Tao Landau–Page text
39C229B951DBD2F4757EA78D6164E0685271BCE75AC703633F4633D89C52131A  KMT linnik source
48AE4146428EB2B6BCB2C9334FC1744DDE4EB3635893857683980BCB011DEBD6  KMT mainthms source
```

## 8. Diagnostic

`g716_checker.py` independently checks:

- local quadratic mask twist on thousands of finite cases;
- strict conductor growth under coprime nonprincipal mask products;
- nonvanishing of finite imprimitive Euler factors in sample Re(s)>0 points;
- synchronized long/short primitive-label pole table;
- Route357 scale exponents.

Finite computation is diagnostic only; the displayed conductor/Euler-product arguments are the proofs.

## 9. Freeze metadata

- `RESULT.md` frozen read-only.
- Frozen RESULT SHA-256: `C6F9858CD531ADFE7C9A28BB8800CA581E83F5E3CE00A88F0DBCFEF98E265371`.
- `RESULT.sha256` written and frozen read-only.
- Pre-freeze checker, strict UTF-8/control-byte scan, trailing-whitespace scan, scoped `git diff --check`, and secret scan passed.
- G709 was not modified.

## 10. Durable completion

- `child-complete goldbach-g716-260831` succeeded.
- durable task status: `completed`; legacy task state: `COMPLETED`; generation 0; protocol revision 1.
- completion ref: `sha256:C6F9858CD531ADFE7C9A28BB8800CA581E83F5E3CE00A88F0DBCFEF98E265371`.
- No Lean/lake and no push were run.
