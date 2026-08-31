# G589 TRACE

## Pre-G583 independent scope reconstruction

Timestamp: 2026-08-31. This checkpoint was written before opening `outputs/G583/RESULT.md` or `TRACE.md`.

Sources read independently: `00_RESEARCH_PROTOCOL.md`; Route125 parent synthesis; Route216 parent synthesis; G527 task/result; G528 task/result.

Independent inherited-scope conclusions:

1. Route125 starts from smooth dyadic lifted blocks `ab+mf=N` and has a hostile-certified off-zero central/macroscopic mechanism, but the parent statement does not give a universal numerical logarithmic floor `AB,MF >= N/L^8` for every later transition packet.
2. Route216 is an end-to-end residual-free U1 factorable-modulus integration on fixed compact beta substrips, with zero mode globally removed before the physical-q partition. It leaves the structural giant-prime core plus factorization transition/equality collars. It does not state a numerical `L^-8` lower bound on both additive shares.
3. G527/G528 certify only the selected transition-collar nonzero component. The canonical transition is `q=pr`, `r=N^lambda Z`, with critical gain `N Z^-1/4`; exact equality and a bounded-polylog inner collar survive.
4. G528 explicitly certifies only existence of a fixed finite logarithmic exponent `C0` in `N Z^-1/4 L^C0 + N^(1-c_beta)`. It explicitly says no numerical minimal `C0` is presently certified because inherited grouped Vaughan/smooth/divisor weights are specified only as fixed-order `L^O(1)` objects.
5. G528's restoration ledger treats smooth/Abel/material-frequency enlargement and fixed dyadic/Vaughan families as some fixed polylog absorbed into `C0`; it does not numerically freeze those exponents. Thus `C0=8` cannot be inherited from G528 alone.
6. G528's standard material-frequency enlargement permits a fixed logarithmic enlargement and an arbitrary-power smooth tail, but the numerical exponent needed for a specific tail such as `L^-32` must be re-audited once the derivative/localizer order and all family counts are frozen.
7. No inherited source read so far proves that logarithmically noncentral additive shares excluded by a proposed `AB,MF >= N/L^8` cut are already deleted by a separate theorem. Route216 says zero mode is global; it does not authorize silently dropping physical nonzero transition packets based only on additive-share size.

Pre-G583 verdict/fence: any claim `C0=8`, `J=9`, or universal `AB,MF>=N/L^8` must be new content of G583 (or another explicit source), not an automatic consequence of Route125/216/G527/G528.

Goldbach remains OPEN.


## Post-unblinding audit

After the pre-G583 checkpoint was durably written, G583 was opened. Its numerical implementation was then audited against G557/G550/G484/G506, Route117/135, and the primary Irving/Fouvry--Shparlinski texts.

### Correction to the pre-G583 coverage concern

The pre-G583 checkpoint correctly observed that Route125/216/G527/G528 did not themselves state `AB,MF>=N/L^8`. The missing explicit bridge is Route117/G238, which was then reopened. Route117 proves, for every fixed `A_ep`, an endpoint restriction `x,y>N/L^(A_ep+4)` with error `O(N/L^A_ep)`. Choosing `A_ep=3` gives `x,y>N/L^7` with `O(N/L^3)` error. On G583's factor-two cell, `x=ab<=4AB` and after exact log lift `y=mf<=4MF`; hence `AB,MF>N/(4L^7)>N/L^8` for large N. Route135 explicitly places the separately certified Route117 endpoint deletion before its central/macroscopic Route125 theorem. Thus the initial coverage concern is repaired by ancestry, not ignored.

### Numerical audit

- source log after Irving root: `+1/2`;
- unrestricted `tau(r)` first moment: `+1`;
- grouped eta `L2`: `+5/2`;
- four dyadic scales: `+4`;
- lift `+1` and giant-prime density `-1` cancel;
- Abel/frequency/gcd/Z-dyads: 0.

Total: `8`.

For fixed prescribed positive-power J-prime windows, `tau(r)=2^J` removes the unrestricted `+1` and `#R_J << R/L^J` contributes `-J`, giving `7-J`. Hence J=8 is only `L^-1`; J=9 gives `L^-2` and is little-oh relative to `L^-1`.

G550's definition was checked carefully: the J prime windows are fixed/prescribed and one-count. The result must not be promoted to arbitrary squarefree residuals or to all free-scale `Omega(r)=J` residuals.

### Primary-source audit

Irving Lemma 3.2 and proof were read directly from the cached primary text. Its nonprimitive support removal writes `(l,a)=u`, then `(m,b)=v`, so the fixed numerator factors as `a=uvc`.

Fouvry--Shparlinski Lemma 2.1 was read directly. Its square-root term is `tau(q) tau((a,q)) log(2q) q^(1/2)`, confirming the literal completion logarithm used in the critical source ledger.

### Final classification before freeze

PASS WITH COVERAGE REPAIR:
- `C0_explicit=8` is source-safe for the maintained residual-free U1 transition/equality packet after inserting Route117 endpoint deletion before the lift;
- direct `J_min=9` is source-safe only for fixed prescribed positive-power J-prime residual-window components;
- unrestricted exact-equality transition nucleus remains open;
- Goldbach remains open.


## Pre-freeze validation checkpoint

- `checker.py`: PASS.
- exact ledger: C0=8; prescribed J=8 -> L^-1 boundary; J=9 -> L^-2.
- material tail: L^-32, still L^-24 after charging full L^8 restoration.
- Route117 coverage repair: A_ep=3 -> exact share cutoff N/L^7 and O(N/L^3) endpoint error; factor-two cell implies AB,MF>N/L^8 for L>4.
- `git diff --no-index --check` semantics passed for RESULT.md, TRACE.md, checker.py after removing two pre-freeze Markdown trailing spaces.
- Local Shell secret scan on `outputs/G589/*`: no findings.


## Freeze checkpoint

- RESULT.md finalized and set read-only.
- SHA-256: `57bf5752a0b1d76087f2a1fe4587e4034bfff82dec450117bb70638be1566d78`.
- Sidecar: `RESULT.sha256`.
- Frozen RESULT will not be modified after this checkpoint.


## Final scope/integrity checkpoint

- Owned files exactly: `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `checker.py`; no subdirectories.
- Frozen RESULT SHA-256 recomputed and matches sidecar: `57bf5752a0b1d76087f2a1fe4587e4034bfff82dec450117bb70638be1566d78`.
- Windows read-only attribute verified on RESULT.md.
- `checker.py`: PASS after freeze.
- scoped git status: only `?? outputs/G589/`.
- final `git diff --no-index --check` semantics: PASS for all four files.
- final Local Shell secret scan: no findings.
