# G985 TRACE

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g985-260901`
Logical session: `s_c0635d4fbf116f2ad31f6237`
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`

## Scope and protocol

Task: hostile audit of G926's bounded-`omega` M2 logarithm through every exact lift, Route125, tensor and descendant restoration layer, with an explicit decision about final-scale deletion.

Hard constraints observed:

- fixed adversarial sufficiently large even `N`;
- no target averaging;
- one-count physical conductors only;
- no reuse of Möbius/kappa/root-number signs after positivity;
- no Lean/lake;
- no push;
- writes only under `outputs/G985`;
- positive project dependencies freeze/hash checked;
- literature-dependent positive component rechecked against a current primary publisher source.

## Durable session setup

A new Local Shell logical session was started in Goal mode:

`session_id = s_c0635d4fbf116f2ad31f6237`

and bound to the durable child with

```powershell
$env:PYTHONPATH='src'
python -m lws child-bind-session goldbach-g985-260901 --session-id s_c0635d4fbf116f2ad31f6237
```

Binding returned:

```text
goldbach-g985-260901 session=s_c0635d4fbf116f2ad31f6237
```

Goal plan:

1. read task/protocol and all needed frozen/primary inputs;
2. independently reassemble the log ledger;
3. write self-contained RESULT/TRACE;
4. check, freeze, hash, scope/secret scan, durable-complete.

## Read gate

Read in full first:

- `tasks/G985.md`;
- `00_RESEARCH_PROTOCOL.md`;
- `outputs/G926/RESULT.md` and `TRACE.md`;
- `outputs/G868/RESULT.md` and `TRACE.md`.

Then audited the exact restoration interfaces needed by the objective:

- `outputs/G418/RESULT.md` - Route125 tensor/localizer normalization;
- `outputs/G491/RESULT.md` - hostile-certified lift compression, `1/phi(s)`, legal tensor budget;
- `outputs/G571/RESULT.md` - corrected target/numerator/coprimality descendants and harmonic restoration;
- `outputs/G718/RESULT.md` - exact inducing-lift mask and Ramanujan states;
- `outputs/G789/RESULT.md` - complete post-Poisson descendant restoration and `A,t,c,v,g,w` summability ledger;
- `outputs/G826/RESULT.md` - exact pre-/post-`h`-Poisson bridge;
- `outputs/G872/RESULT.md` - level-direct-sum sign blindness;
- `outputs/G679/RESULT.md` - literal `N/log N` boundary benchmark;
- `outputs/G700/RESULT.md` - prescribed-factor bounded-`omega` component deletion.

Neighbor task packets G980-G990 were read only for task-boundary orientation; no unfinished sibling RESULT was used positively.

## Freeze/hash gate

The positive project inputs listed below were read-only and had matching sidecar hashes at the dependency gate:

```text
G926  38a68e2fd3161a88b6a3f11a679bcd53ec6da307a6470744bd7badddf8fc397f
G868  215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a
G700  d5e881a5a9b7bcdbacc7f4acebbacf38e8ca0b5b113a4012215d5feb1c8eaecc
G679  db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3
G418  7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07
G491  9cbec6c9b849400b344666cbee62516d2bc7d70f36d5f816c28bc869e61a8a8e
G571  b559886fcb9b9b5b479f0961633e08ca2e9b5ab56bdc440225fb666b1ad69624
G718  56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485
G789  989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c
G826  10841c303568df01ff63e554fedd0329c0716b80546b5341d7633cdac64ed8e1
G872  b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876
```

Task/protocol hashes:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
71aba0db89e1c86dbcf5ba3d64b8ac3d27d91f879030bbb325a0eed46bcb2407  tasks/G985.md
```

## Primary-source audit

G700's strict prescribed-factor positive component depends on Henryk Iwaniec, *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022), no. 7, 2337-2354, DOI `10.4171/RMI/1381`.

The project cache was located by exact SHA-256 search:

`literature/iwaniec_2022_large_sieve_prime_moduli.pdf`

SHA-256:

`86c22dd08687effb6e458e45c33ef4220f3f02860575eb488d87be6db29a568b`.

The current EMS Press publisher record and primary PDF were rechecked on 2026-09-01. The publisher record still lists the ordinary published paper and no correction/withdrawal notice was located. The primary PDF's Theorem 2 was read directly: it gives the prime-modulus true-order large-sieve bound with denominator `log D`, subject to the printed short-length and rough-support conditions. G985 uses no stronger external statement than the already frozen G700 specialization.

## Mathematical audit

### A. Clean fixed-omega sector

For one lift `s`, set `X=Q/s`. G926 proves

```text
# {r~X squarefree : omega(r)=k}
  <<_k X/log X * (loglog X)^(k-1).
```

G868 gives

```text
|T_r| << P sqrt(Hr) / log P.
```

Multiplying the physical count, then restoring exactly `H^-1/phi(s)` and Route125's macroscopic `L`, gives

```text
N/L * (loglog N)^(k-1) / (s^(3/2) phi(s)).
```

The key exact conversion is

```text
log Q = L/2,
log P = beta L/2,
L/(log Q log P) = 4/(beta L).
```

Thus the prime-density `1/log P` is spent by Route125's `+L`, while G926's conductor-density `1/log Q` remains as the unique residual negative log.

### B. Lift restoration

The exact lift weight gives

```text
sum_s 1/(s^(3/2) phi(s)) < infinity.
```

Hence small lifts cost no log. G491's large-lift tail is arbitrary-log negligible after a fixed cutoff chosen against the legal tensor seminorm budget.

### C. Divisor restoration

G868's exact coherent divisor-shell Euler product is uniformly bounded; small divisor shells are power-small. No G926 log is lost here.

### D. Tensor and descendant restoration

G418/G491 certify only a fixed `L^C` Fourier-Mellin/tensor/endpoint budget, not a numerical exponent `<1`.

The pre-/post-Poisson representations are the same physical packet. G826 is the bridge. Therefore one may either:

- remain pre-Poisson and restore the original cell family once; or
- cross G826 and restore G571/G718/G789 descendants once.

They must not be multiplied together. In the post-Poisson ledger, `A,t,c` are at worst harmonic fixed-log families while `v,g,w` are absolutely summable in the corrected positive majorants.

Define the remaining once-only budget as `L^(C_rest)`. Then

```text
B_{omega<=K}^{full}
 <<_K N L^(C_rest-1) (log L)^(K-1).
```

This ledger gives a genuine negative log relative to `N` precisely when `C_rest<1`; the project does not numerically certify this.

### E. Final deletion scale

G679's frozen result explicitly identifies `N/L` as the physical boundary and says it is not `o(N/L)`, hence not deletion.

Even granting `C_rest=0`, G926 gives only:

```text
omega=1: O(N/L)
omega=k>=2: O(N/L * (loglog N)^(k-1)).
```

Therefore the G926 density mechanism does not certify `o(N/L)` for any unrestricted fixed-`omega` sector. This is a theorem-status/available-bound conclusion, not a lower bound on the true contribution.

### F. Genuine bounded-omega subfamily deletion

G700 supplies a strictly narrower exception. In its strict-blind `w=1` component, the conductor has exactly `K` prescribed positive-power prime-factor windows, hence exactly `omega(r)=K`, and after full declared restoration

```text
B_K <<_K N L^(-K+C_*) (loglog N)^(O_K(1)).
```

Thus `K-C_*>1` implies `o(N/L)`. Since `C_*` is fixed, sufficiently large fixed `K` genuinely deletes these prescribed-scale bounded-omega components. The extra logs come from factor-scale restrictions plus Iwaniec's source-legal prime-modulus gain; freeing the factor scales restores them. This does not cover G926's unrestricted fixed-omega sector.

## Sign chronology

- On squarefree `omega(r)=k`, `mu(r)=(-1)^k` is constant.
- G926 takes absolute values; no Möbius cancellation is credited.
- The sign is not reused after positivity.
- G872 independently shows positive level-direct-sum norms are invariant under such unit signs.
- The old inducing-lift Möbius sign and the later G718 Ramanujan-mask sign are not conflated.
- Post-Poisson descendant signs are used only after the exact G826 bridge and restored once.

## Diagnostic checker

Created only under the task directory:

`outputs/G985/checker.py`

It returned:

```text
G985 CHECK PASS
route125: L/(logQ logP) = 4/(beta L)
unrestricted fixed-omega: one residual conductor log only
required o(N/L): not certified by G926 density log, even at C_rest=0
prescribed factor windows: deleted for sufficiently large fixed K
```

This is finite/symbolic bookkeeping evidence only, not an analytic proof.

## Files written

Only:

- `outputs/G985/checker.py`
- `outputs/G985/RESULT.md`
- `outputs/G985/TRACE.md`
- final `outputs/G985/RESULT.sha256` after freeze

were intended to be created/modified by this child.

## Final conclusion

The hostile correction to G926 is two-sided:

1. the bounded-`omega` one-count `1/log Q` is a real arithmetic gain and it survives the exact lift + clean Route125 normalization;
2. it is still only one residual log, and the maintained final harmless scale requires more than that. Even at zero extra restoration cost the prime sector is only `O(N/L)`, not `o(N/L)`.

Thus no unrestricted bounded-`omega` top sector is currently deleted by G926 alone. Narrower prescribed-factor-scale exact-`omega=K` components are genuinely deleted for sufficiently large fixed `K` by G700, but those components do not cover the free factor-scale sector.

M2 remains OPEN. Binary Goldbach remains OPEN.
