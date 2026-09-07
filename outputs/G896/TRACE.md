# G896 TRACE — independent interval certification of the repaired coefficient

Date: 2026-09-01
Durable child: `goldbach-g896-260901`
Logical session: `s_95bf7f1e564b9228852c0a25`
Target: one fixed adversarial sufficiently large even integer `N` in the surrounding sieve theorem.

## 1. Intake and protocol

- Read `tasks/G896.md` and `00_RESEARCH_PROTOCOL.md`.
- Started a new durable Local Shell logical session in Goal mode.
- The first LWS bind attempt occurred before the Wave36 dispatch had propagated into the default durable registry and returned `unknown child dispatch`; the durable database was then inspected read-only, the authoritative G896 dispatch appeared, and binding succeeded without browser replay.
- G896 is not STRICT BLIND.
- Enforced fixed-target reasoning, no target averaging, no Lean/lake, no push, and write scope `outputs/G896` only.
- Numerical goal: independently certify the repaired scalar coefficient root and `a=1.752` margin without reusing G856's Simpson calculation.

## 2. Evidence gate

Initial search located the earlier G856 coefficient result. To preserve numerical independence, G856's verifier was treated only as a comparator, not as a proof input.

Frozen/hash-valid project inputs later used for support/legal-interface facts:

- G851 RESULT: `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`, read-only;
- G894 RESULT: `17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f`, read-only.

G894's hostile verdict is `REPAIR`, not `FAIL`: the legal support remains `1/2<=L<29/50`, but the inherited condition `sigma(L)<L/3` must be written explicitly and source parameters must be reselected on compact subranges below the open endpoint.

G893 still lacked a frozen `RESULT.sha256` at the G896 gate and was excluded from positive evidence.

G856 was re-hashed as frozen (`a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`) but its numerical routines/values were not used load-bearing.

## 3. Primary/current source check

The current Romanian Academy / Mathematical Reports primary record and PDF for Runbo Li were rechecked on 2026-09-01.

Primary theorem:

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), 1--2, 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`, Theorem 1.1:

`D_{1,2}(N) >= 1.9728 C(N) N/(log N)^2`

for sufficiently large even fixed `N`.

The current publication remains live; no correction/retraction affecting that theorem was found.

The current indexed record for Idriss Olivier Bado's August-2026 *Restricted almost-prime representations in the binary Goldbach problem* was also checked. It remains a preprint/audit target. G896 does not import it as an established theorem.

## 4. Explicit scalar functional and legal support

The repaired coefficient is

`K(a)=4(2-a-log(a-1))-E(a)`

with

`E(a)=integral_{1/2}^{1/a} Delta(L)/(L(1-L)) dL`.

The repaired support wall from G851/G894 is strict:

`L < 29/50`.

At every evaluation point used in the certificate, exact rational arithmetic verifies `1/a<29/50`. In particular at the lower root endpoint

`29/50 - 1/(1.7510558011) = 7806182319/875527900550 > 0`.

Thus no coefficient evaluation touches the open endpoint.

## 5. Independent exact reversal

Instead of integrating the nested `(L,s)` formula numerically, the order of integration was reversed algebraically.

Set

`U=1/a`, `b=2U-1`, `d=2-a`, `C=-log(a-1)`.

In the entire root neighborhood and at `a=1.752`, exact rational comparisons give

`1/9 < b < 25/128` and `2/9 < d < 1/3`.

This splits `E_+` and `E_-` into six smooth one-dimensional integrals. The exact formulas are written in RESULT.md and encoded literally in `interval_taylor_certificate.py`.

This algebra was re-derived for G896; G856's numerical values were not substituted.

## 6. Independent interval method

A new verifier was written:

`outputs/G896/interval_taylor_certificate.py`.

The method is deliberately different from G856.

For each rational panel `[m-h,m+h]`, Taylor's theorem yields

`integral f = 2h f(m) + h^3 f''(m)/3 + h^5 f''''(m)/60 + R`

with

`|R| <= sup |f^(6)| h^7 / 2520`.

Implementation:

- exact `Fraction` panel endpoints/midpoints;
- exact SymPy symbolic derivatives of orders 0,2,4,6;
- 80-digit `mpmath.iv` directed interval evaluation;
- `f^(6)` evaluated on the whole rational panel hull;
- signed remainder interval explicitly added;
- no floating quadrature promoted to a bound.

The required Anaconda interpreter was used because the default workbuddy Python does not have SymPy/mpmath installed.

## 7. Main 96-panel certificate

Command:

`D:\Program Files\anaconda\python.exe outputs/G896/interval_taylor_certificate.py 96`

Persisted output:

`interval_taylor_certificate.txt`.

Certified endpoint signs:

At `a=1.7510558011`:

`K(a)-1.9728` lies in

`[3.9582945105146375e-10, 3.9582947877705494e-10] > 0`.

At `a=1.7510558012`:

`K(a)-1.9728` lies in

`[-5.1711797582915033e-10, -5.1711794810355888e-10] < 0`.

At `a=219/125=1.752`:

`K(a)` lies in

`[1.9641848641429710500491, 1.9641848641429710805059]`,

and therefore

`1.9728-K(a)` lies in

`[0.0086151358570289194941, 0.0086151358570289499509]`.

The run ended with

`G896_INTERVAL_TAYLOR_CERTIFICATE=PASS`.

## 8. Different-panel cross-check

The same verifier was rerun with 48 panels per integral and persisted as

`interval_taylor_crosscheck_48.txt`.

The interval widths increase, as expected from the sixth-order remainder, but every load-bearing sign remains strict.

At `a=1.752` this coarser run still certifies

`1.9728-K(a) > 0.0086151358570274707791`.

This is not needed for rigor of the 96-panel certificate; it is a diagnostic implementation cross-check using a distinct rational subdivision.

## 9. Monotonicity / uniqueness

To convert the endpoint sign change into a unique root bracket, no numerical derivative is used.

On the legal support, `Delta(L)>=0`. Also

`h(u)<=log(3)/4`

gives the crude upper bound

`Delta(L) <= 75 log(3)/19 < 200/29 < 4/L`

for `1/2<=L<29/50`.

Hence the integrand defining `K(a)` is strictly positive. Since `tau(a)=(a-1)/a` increases strictly with `a`, `K(a)` decreases strictly.

Therefore the certified signs imply the unique crossing

`1.7510558011 < a_* < 1.7510558012`.

## 10. Artifact hashes before RESULT freeze

Independent certificate artifacts:

- `interval_taylor_certificate.py`
  `2fb132827631458b7111cd091107bc1509188279200c58d9e221a1b0d73d3454`
- `interval_taylor_certificate.txt`
  `7cdcfa674c77d11881d1cc2d0b69e6ae94a0945948a24e9a9599c05b9a6cbabf`
- `interval_taylor_crosscheck_48.txt`
  `7c24f8290f1e860227125c2bfd19e7d3b6e0d707bad4700dea6fbcd4c9f99388`

## 11. Claim boundary

G896 proves/certifies only the explicit scalar coefficient facts on the repaired legal support.

It does not independently redo the entire repaired analytic transfer or the final Proposition `(1+a)` count bridge; those are separate project modules/tasks. It also does not claim Bado's preprint is correct verbatim.

No Mobius/kappa/Heath--Brown/root-number sign is reused here after an absolute norm: those signs have already been consumed upstream before the explicit scalar functional reaches G896. No new physical count is introduced.

Goldbach remains OPEN.

## 12. Final validation before freeze

Completed before RESULT freeze:

- reran the 96-panel main certificate and recovered `G896_INTERVAL_TAYLOR_CERTIFICATE=PASS`;
- validated UTF-8 and found no trailing whitespace in owned text files;
- `git diff --check -- outputs/G896` passed;
- scoped Git status showed only `?? outputs/G896/` for this child;
- Local Shell secret scan on `outputs/G896` returned no findings;
- refreshed the persisted certificate hash after the final UTF-8 rewrite.

The remaining terminal operations are to hash/freeze `RESULT.md`, write `RESULT.sha256`, durable-complete the Wave36 child, and finish the logical session. No edit to frozen RESULT will be made afterward.
