# G1030 TRACE — exact remaining deficit at `a=1.7509`

Date: 2026-09-02

## Durable session

- logical session: `s_f92e24557b9e8f04ecd49ac7`
- Goal plan: `c6fdb81dd9c5497b96f3a2ba0cf26e4e`
- durable child intended id: `goldbach-g1030-260901`
- task: `tasks/G1030.md`
- task SHA-256: `5eb0fb4e2baf350b57fe1a8a79cfee1dcc26a6ace2cd0b418bb2069abc8d62f4`
- protocol SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

## Chronology

1. Read the task packet and protocol.  G1030 is not STRICT BLIND, so direct dependency inspection and targeted repository search were permitted.
2. Initial dependency gate found G1021--G1027 absent, G1028 frozen/hash-valid, and G1029 absent.  The same gate was repeated after resuming on 2026-09-02; G1021--G1027 were still absent.
3. Established the promotion boundary: Route426/G960 is the maintained promotion-grade two-Buchstab reference at `a_ref=1.7510548`.  G1028 explicitly declines end-to-end promotion of the tighter scalar two-core point `1.751054728631`.  G962's third-Buchstab candidate is not used because its independent validation tasks G1021--G1024 had no RESULT.
4. Read frozen G856, frozen G898, promotion-grade G960, frozen G965 and frozen G1028.  Relevant SHA-256 values recorded in RESULT.md.
5. Inspected unfinished G963 only as hostile guidance.  It identified a missing global-consistency lemma in G898: the complete second-Buchstab family must first be transferable at the old level before a favorable rectangle is replaced by a stronger upper bound.
6. Reconstructed that repair independently.  On G898's first-prime box,
   `vartheta(s)-3s >= 3/1600 > 0`; because every physical second exponent satisfies `t<s`, this proves `vartheta(s)>s+2t` for the complete old-level family.  Also `s+2t<3s<=237/400<1`, so the moving-cutoff elementary loss remains power-saving.  This closes the reassembly step without a new distribution theorem.
7. Verified physical disjointness of the two positive corrections: G960 has `s<=147/1280`, whereas G898 has `s>=393/2000`, and `147/1280<393/2000` exactly.  Hence their savings can be added before positivity without double-subtracting a first Buchstab packet.
8. Replaced G965's provisional G901 numerical core by G960's source-shrunk promotion-grade interval.  Used directed endpoint subtraction from:
   - G856 deficit `[0.0014225160327861355, 0.0014225160329366398]`;
   - G898 saving `[8.040743954197207e-7, 8.040743954197209e-7]`;
   - G960 saving `[1.0247342540627665e-5, 1.0247486709284282e-5]`.
   Result:
   `[0.0014114644716814314971, 0.0014114646160005924143]`.
9. Derived the exact new exponent collar from the promoted reference `a_ref=4377637/2500000` down to `a=17509/10000`:
   `7509/10000 < eta <= 1877637/2500000`, i.e. `q^0.7509 < r <= q^0.7510548`.
10. Converted to `L=1/(1+eta)`:
    `2500000/4377637 < L <= 10000/17509`.
    Exact exponent width: `387/2500000`.  Exact L-width: `3870000/76648046233`.
11. Verified G960 saturation before the collar: its outer ceiling is `1427/2560=0.557421875`, below the collar start `2500000/4377637≈0.5710843544`.  Therefore the G960 saving cancels when comparing `a_ref` and `a=1.7509`.
12. Imported G965's repaired collar increment after G898: `[0.0014133755361576153, 0.0014133755364602073]`.  Combined with the new total deficit to infer the old `a_ref` surplus:
    `[1.9109201570228857e-6, 1.9110647787758029e-6]`.
13. Therefore isolated the weakest collar-only theorem: make the entire residual collar contribution strictly smaller than `1.9109201570228857e-6 * C(N)N/log^2 N`.  Equivalent incremental saving target: `>0.001411464616000593`.
14. Quantified the collar severity: required removal fraction lies in `[0.9986478718999466..., 0.9986479742233138...]`, about 99.8648%.
15. Directly re-read Lichtman's primary TeX Proposition `proposition:MainProp` and Runbo Li's current arXiv-v4 primary TeX theorem.  Targeted current web status checks on 2026-09-02 found arXiv:2309.08522 active and Li's 2026 *Mathematical Reports* article indexed under DOI `10.59277/mrar.2026.28.78.1.2.39`; no correction/withdrawal affecting the used statements surfaced.
16. Wrote task-owned diagnostic `check_g1030.py`; it uses exact Fraction arithmetic where possible and Decimal arithmetic for inherited certified interval endpoints.
17. Ran the checker successfully.  Terminal marker: `ALL_G1030_CHECKS_PASSED`.
18. Wrote self-contained `RESULT.md` with the evidence firewall, exact repaired ledger, collar theorem, chronology and claim-status ledger.

## Diagnostic output

```text
PASS exact eta collar: 7509/10000 < eta <= 1877637/2500000
PASS exact L collar: 2500000/4377637 < L <= 10000/17509
PASS eta width: 387/2500000 0.0001548
PASS L width: 3870000/76648046233 5.049052376672078e-05
PASS G960 saturation ceiling: 1427/2560 0.557421875
PASS disjoint first-prime supports: 147/1280 < 393/2000
PASS G898 complete-old-family margin: 3/1600 0.001875
REMAINING_DEFICIT_LO 0.0014114644716814314971
REMAINING_DEFICIT_HI 0.0014114646160005924143
CLEAN_GLOBAL_SAVING_TARGET_GT 0.001411464616000593
COLLAR_INCREMENT_LO 0.0014133755361576153
COLLAR_INCREMENT_HI 0.0014133755364602073
A_REF_SURPLUS_LO 0.0000019109201570228857
A_REF_SURPLUS_HI 0.0000019110647787758029
COLLAR_DELETE_FRACTION_LO 0.9986478718999466652167804856193446509607851104137794263167950343094086
COLLAR_DELETE_FRACTION_HI 0.9986479742233137210947169959050004755957050741953978931889267555892232
UNIFORM_LOCAL_DELTA_SUFFICIENT_GT 0.004926873990428201670236030686927041402071543761708344452570842690910279
COLLAR_LOCAL_DELTA_SUFFICIENT_GT 6.847403254282333623397308222358531860092182256440253889534254368225121
ALL_G1030_CHECKS_PASSED
```

## Claim status

- Exact rational geometry and endpoint arithmetic: proved / finite-verified as appropriate.
- G898 complete-old-family repair: proved lemma in G1030.
- G960 source-shrunk two-Buchstab gain: promotion-grade frozen project input.
- G962 third-Buchstab gain: excluded/unvalidated at the G1030 gate.
- Successor theorem `E_new>0.001411464616000593`: open.
- Collar-only theorem reducing the full residual collar below the guaranteed old surplus: open.
- Binary Goldbach: OPEN.

## Closeout record

- `python outputs/G1030/check_g1030.py`: PASS; terminal marker `ALL_G1030_CHECKS_PASSED`.
- `git diff --check -- outputs/G1030`: PASS.
- `git status --short -- outputs/G1030`: only task-owned untracked directory `?? outputs/G1030/` at the pre-freeze audit.
- secret scan on `outputs/G1030/*`: no findings.
- final `RESULT.md` SHA-256: `adb1a8953d1ac9e04fe569c3229de6f49b4b3c6d3b9eaeb06c271115344dfc18`.
- `RESULT.sha256` written as `adb1a8953d1ac9e04fe569c3229de6f49b4b3c6d3b9eaeb06c271115344dfc18  RESULT.md`.
- `RESULT.md` marked read-only; recomputed SHA matched the sidecar exactly.
- durable child `goldbach-g1030-260901` bound to logical session `s_f92e24557b9e8f04ecd49ac7`.
- LWS `child-complete` returned `durable_task_status=completed`, completion ref `sha256:adb1a8953d1ac9e04fe569c3229de6f49b4b3c6d3b9eaeb06c271115344dfc18`.
- no push performed; no Lean/lake invoked; no file outside `outputs/G1030` was modified by the child.
