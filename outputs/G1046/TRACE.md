# G1046 TRACE — hostile audit of G997 central factor-count band

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g1046-260901`
Logical session: `s_84b1cc509231a4f17c6be04a`

## 0. Intake and protocol

Read directly:

- `tasks/G1046.md`, SHA-256 `2cfa371a3cac0da075e267a4a876ea123baa4f80cd2c0789df9585e17ac08e5e`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- authoritative LWS dispatch for `goldbach-g1046-260901`.

Started Local Shell Goal session `s_84b1cc509231a4f17c6be04a` and bound it to the Wave38 child.

No STRICT BLIND fence applies. No Lean/lake. No push. All writes confined to `outputs/G1046`.

## 1. Frozen evidence revalidated

Directly read and rehashed:

- G997 RESULT SHA `7b3629fe37d7ad0a76563761ada3c984edf2a558e96ce7ddea845a529f34e6e7`, read-only and sidecar-valid;
- G868 RESULT SHA `215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a`, read-only and sidecar-valid;
- G418 RESULT SHA `7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07`, read-only and sidecar-valid;
- G794 RESULT SHA `b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45`, read-only and sidecar-valid.

G997 is the target. G868 supplies the hostile-certified large-divisor shell normalization and restoration. G418 supplies the already-frozen Route125 `+L` physical logarithm and fixed tensor/localizer budget. G794 is a normalization/no-hidden-H cross-check.

No external theorem is newly used positively in G1046; the audit is elementary once frozen G868 is accepted.

## 2. First-pass hostile questions

I tested the following possible failure modes before accepting G997:

1. Did `r=vd` introduce a factorization multiplicity?
2. Is there an omitted dyadic `d`-shell count?
3. Does the `v>V` tail really have the claimed `V^-1/2` decay after exact shell scaling?
4. Does the divisor-moment Markov step lose another logarithm?
5. Is Route125 counted once or twice?
6. Is the residual `L^O(1)` restoration compatible with an arbitrary requested log saving?
7. Does the high-omega threshold survive the full pre-Poisson lift sum?
8. Does the central-band `omega(r)` conclusion require an unproved squarefree/coprime assertion?
9. Does the largest-prime lower bound actually exceed every fixed polylogarithm?
10. Is any physical sign reused after G868's positive Cauchy/Parseval norm?

No fatal defect was found.

## 3. Reconstructed master shell

From frozen G868, for each large divisor `d>C_*HP`,

`|S_d| << P sqrt(Hd)/log P`.

The exact physical divisor state has `r=vd`, `(v,d)=1`, coefficient `1/phi(v)`, and pre-Poisson lift factor

`H^-1 sum_s 1/phi(s)`, with `r~Q/s`.

Therefore after the fixed-`d` positive estimate, any shell subset `E` is bounded by

`P/(sqrt(H)logP) * sum_s 1/phi(s) * sum_v 1/phi(v) * sum_{svd~Q,d>C_*HP} sqrt(d) 1_E`.

This is the controlling inequality for the entire audit.

Since `P/sqrt(H)=sqrt(Q)`, the clean scale is immediate.

## 4. No extra d-shell multiplier

For fixed `(s,v)`, exact `r=vd~Q/s` forces

`d~Q/(sv)`.

Thus all permissible `d` lie in one bounded-ratio interval. G997 sums this interval directly. There is no extra independent dyadic `d` choice and therefore no omitted `log Q` shell count.

This was one of the main hostile checks because adding such a factor would change both restoration thresholds. It is not present.

## 5. Polylog v collar

For `v>V`, fixed `(s,v)` gives

`sum_{d~Q/(sv)} sqrt(d) << (Q/(sv))^(3/2)`.

Hence the clean tail is

`Q^2/logP * [sum_s s^(-3/2)/phi(s)] * [sum_{v>V}v^(-3/2)/phi(v)]`.

Using only `phi>=1`, the first series converges and the second is `O(V^-1/2)`.

So G997's

`B_{v>V}^clean << Q^2 V^-1/2/logP`

is correct.

After Route125 `+L`, `L/logP~1`. If the remaining fixed restoration is `L^C_R`,

`B_{v>V}^full << Q^2 L^C_R V^-1/2`.

Thus `V=L^B_R` with `B_R/2>C_R+R` gives `O_R(Q^2L^-R)`.

## 6. High-omega Markov step

On the physical support, `r` is squarefree, hence `d|r` is squarefree and

`tau(d)=2^omega(d)`.

The elementary identity

`sum_{n<=X} tau(n)=sum_{a<=X} floor(X/a) <= X(1+logX)`

is sufficient.

With threshold `omega(d)>=a log L`,

`2^omega(d) >= L^(a log2)`.

Therefore on `d~X<=Q`,

`#highomega << X L^(1-a log2)`

and

`sum_highomega sqrt(d) << X^(3/2)L^(1-a log2)`.

Inserting this into the master shell and summing `s,v` absolutely gives

`B_highomega^clean << Q^2/logP * L^(1-a log2)`.

The `+1` here comes from the divisor first moment. It is not a Route125 cost.

## 7. Route125/restoration exponent audit

Frozen G868/G418 give

`W_125~L`, `logP=(beta/2)L`, so `L/logP~1`.

Thus the clean `1/logP` is consumed exactly once.

After Route125 and remaining `L^C_R`, the high-omega exponent is

`C_R + 1 - a log2`.

Therefore the exact sufficient threshold is

`a_R log2 > C_R + R + 1`.

No additional `+1` or dyadic logarithm was found.

### Quantifier clarification

G997 writes `C_rest` as if it were a single named exponent. Frozen G868 only needs a fixed finite `L^O(1)` budget. If changing the tensor-tail accuracy for a requested final `R` changes the displayed seminorm exponent, the correct notation is `C_R`.

The theorem remains unchanged because the intended order is

`fix R -> fix legal finite restoration C_R -> choose B_R,a_R`.

No uniform-in-R threshold was claimed or needed.

## 8. Combined central band

Frozen G868 independently deletes `d<=C_*HP` by a fixed power.

After also deleting `v>L^B_R` and `omega(d)>=a_R logL`, every survivor satisfies

`v<=L^B_R`, `omega(d)<a_R logL`.

Since physical `r=vd` is squarefree and `(v,d)=1`,

`omega(r)=omega(v)+omega(d)`.

Also

`omega(v)<=logv/log2 <= (B_R/log2)logL`.

Thus

`omega(r)=O_R(logL)=O_R(loglogN)`.

The O-constant depends on the requested deletion order `R`, exactly as in G997.

## 9. Largest-prime consequence

On the surviving large shell,

`d>C_*HP`, `HP=Q^(3beta-1)`, `beta>4/7`, so

`log d >= (5/7-o(1))logQ`.

For squarefree `d`,

`d<=P^+(d)^omega(d)`.

Using `omega(d)<a_R logL` and `logQ=L/2`,

`logP^+(d) >= (5/(14a_R)+o(1)) L/logL`.

Hence for some fixed `c_R>0`,

`P^+(d)>=exp(c_R L/logL)`.

This dominates `(logN)^K=L^K` for every fixed `K` because `L/(logL)^2 -> infinity`, but it remains `N^o(1)`. G997 correctly does not claim a fixed-positive-power prime.

## 10. Sign/one-count chronology

- fixed adversarial N throughout;
- exact divisor state `(r,d)` maps to unique `v=r/d`;
- G868's fixed-d Cauchy/Parseval spends the inner linear phases;
- G997 only partitions the exact shell family by v and omega(d);
- absolute values are taken only for components being discarded;
- after that, `mu(r)` and any remaining linear kappa/root-number phase are never reused;
- squarefreeness is retained through `tau=2^omega` and may be dropped only later inside positive upper bounds;
- post-Poisson descendant coordinates are never multiplied on top of the pre-Poisson shell.

PASS.

## 11. Independent diagnostics

Created `outputs/G1046/audit_g997.py` and persisted `audit_g997.txt`.

The run reports:

```text
squarefree identity cases=18242
coprime omega-additivity cases=9143
shell relation cases=54768
v-tail ledger: C_rest-B/2
high-omega ledger: C_rest+1-a*log(2)
Route125: +1 log exponent cancels clean -1/logP, leaving the Markov +1
super-polylog consequence: exp(c logN/loglogN) dominates every fixed log power
G1046_G997_AUDIT_DIAGNOSTICS=PASS
```

Finite diagnostics are not the proof.

## 12. Final validation before freeze

Final pre-freeze checks completed:

- independent checker rerun: `G1046_G997_AUDIT_DIAGNOSTICS=PASS`;
- UTF-8 scan: clean;
- trailing-whitespace scan: clean;
- `git diff --check -- outputs/G1046`: clean;
- scoped Git status: only `?? outputs/G1046/` in this child scope.

Pre-freeze hashes:

- `RESULT.md`: `81ecfca974ca90cfee4177e648a3f9be59da43582c44ce0ca51bc2f76dcd422d`;
- `audit_g997.py`: `957bc9fa387ac31e3455e66e3df5abd6a082716540a52f0ade664470b22569fc`;
- `audit_g997.txt`: `f3ef2d2de30fb135565c9c39649f57238122b74f15ce296350580f827660877a`.

Final mathematical verdict remains `PASS`.

G997's arbitrary-fixed-log high-factor-count deletion survives. The safe quantified statement uses `C_R` if necessary, but there is no mathematical loss: for each prescribed fixed `R`, choose `B_R` and `a_R` after the finite restoration budget is fixed.

The result does not give the missing central-band covariance theorem. M2 and binary Goldbach remain open.
