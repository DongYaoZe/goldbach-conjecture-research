# G1041 TRACE — zero-mode-compensated Mellin endpoint theorem

Date: 2026-09-01
Task: `tasks/G1041.md`
Durable child: `goldbach-g1041-260901`
Logical session: `s_70f70d3fe6d2072af22171f3`

## T01 — durable setup and protocol

Read `tasks/G1041.md` and `00_RESEARCH_PROTOCOL.md`. Started a new durable logical session and Goal plan, then bound `goldbach-g1041-260901` to the session.

Guardrails retained:

- one fixed sufficiently large adversarial even target `N`;
- no target averaging;
- exact physical one-count and Mobius/kappa/root-number chronology;
- no sign reused after positivity;
- no Lean/lake;
- no push;
- writes only under `outputs/G1041`;
- Goldbach stays OPEN absent a complete independently audited proof.

## T02 — immediate ancestry

Read G979 task/result/trace directly. G979 supplies:

- exact radial Mellin shell compression;
- six relative residual-prime scale coordinates;
- unrestricted union = zero relative-scale frequency;
- exact centered reciprocal kernel = nonprincipal character projector;
- bare character Plancherel and present Type-I interface do not close the endpoint.

Read the relevant G911 endpoint packet/successor sections to retain the exact physical chronology and the fact that the scale partition acts on the unrestricted `r` family inside the terminal reciprocal packet.

Recorded input SHA-256 values in `RESULT.md` and `SOURCE_MANIFEST.txt`.

## T03 — separate two notions of centering

Identified a structural ambiguity that must be eliminated:

1. character centering removes `chi_0` from the reciprocal kernel;
2. scale centering removes the constant vector in the six-dimensional residual-scale partition.

They are different projections. A packet may have no principal character and still have a nonzero scale zero mode.

## T04 — exact scale-cell projection

For fixed outer physical parameters define the complete scale-cell amplitude

```text
S_k = sum_{r,p} c_{r,p} phi_k(r) K_n(rp)
```

with `sum_k phi_k(r)=1` on physical support. Therefore

```text
Z = sum_k S_k = sum_{r,p} c_{r,p} K_n(rp)
```

is exactly the unrestricted endpoint inner sum.

Embed the cells in a finite abelian group of size `J`, padding unused cells by zero. Then `Shat(0)=Z`.

## T05 — exact centered covariance

Define

```text
C_k = S_k - Z/J.
```

Then exactly

```text
sum_k C_k = 0,
Chat(0) = 0,
Chat(xi) = Shat(xi) for xi != 0.
```

Parseval and orthogonality to constants give

```text
sum |S_k|^2 = |Z|^2/J + sum |C_k|^2
            = |Z|^2/J + (1/J) sum_{xi!=0}|Shat(xi)|^2.
```

This is the requested centered Mellin/scale covariance identity.

## T06 — stronger no-go than G979 Parseval warning

The endpoint functional is `L(S)=sum_k S_k`. The centered subspace is `ker L`. Therefore the centered packet contributes exactly zero to the unrestricted scale sum.

A perfect centered covariance theorem cannot by itself estimate `Z`: for a constant packet `S_k=B`, every nonzero mode and the entire centered packet vanish while `Z=JB` is arbitrary.

This is an algebraic no-go for covariance-only mechanisms, not an impossibility theorem for arithmetic theorems coupling the constant mode to the rest.

## T07 — exact zero-mode compensation reconstructs a main

For any subtraction `R_k=S_k-M_k`, exact zero-mode removal requires `sum R_k=0`, hence necessarily

```text
sum M_k = sum S_k = Z.
```

The canonical constant subtraction `M_k=Z/J` is circular. Any other exact profile `M_k=Z q_k` with `sum q_k=1` still carries the unknown scalar `Z`. A predicted independent main leaves discrepancy `Z-sum M_pred`, which becomes a new endpoint theorem.

Thus the task's alternative resolves as: the zero mode necessarily reconstructs a new main unless it is separately estimated.

## T08 — nest G979 character compression

Insert

```text
K_n(x)=1/(n-1) sum_{chi!=chi0} tau(chi) conj(chi(A)) chi(x).
```

Then the scale zero mode is exactly

```text
Z = 1/(n-1) sum_{chi!=chi0} tau(chi) conj(chi(A))
        sum_{r,p} c_{r,p} chi(rp).
```

Hence the removed scale zero mode is not the principal correction. It consists entirely of nonprincipal-character arithmetic and is exactly the original endpoint inner sum in transformed form.

## T09 — spectral defect identity and successor direction

Rearranged the covariance identity as

```text
|Z|^2 = J sum_k |S_k|^2 - sum_{xi!=0}|Shat(xi)|^2.
```

Therefore a useful spectral theorem must control this defect. An upper square-function bound on nonzero modes is not enough; one needs a lower near-saturation statement showing nonzero modes capture almost all cell energy, or a direct bound for `Z`.

This identifies the G979/G911 residual-averaged reciprocal theorem as specifically a scale-zero-mode theorem.

## T10 — diagnostics

Ran a finite DFT test with `J=7` and arbitrary complex cell amplitudes. Verified:

```text
PASS finite zero-mode projection and centered covariance identity
energy decomposition: ||S||2^2 = |Z|^2/J + ||C||2^2
```

Ran a small-prime (`q=11`) nested character/scale test and verified numerically that the scale-zero mode of the centered reciprocal kernel equals the nonprincipal-character aggregate to about `1e-14`.

These are normalization diagnostics only.

## T11 — claim discipline

Promoted as exact/proved:

- distinction between character and scale centering;
- exact centered covariance/Pythagoras;
- endpoint functional annihilates centered scale subspace;
- exact zero-mode compensation reconstructs a main totaling `Z`;
- nonprincipal-character representation of the surviving scale-zero main;
- spectral defect identity.

Open:

- any nontrivial zero-mode estimate;
- any lower spectral-saturation theorem for the physical packet;
- unrestricted beta=4/7 endpoint;
- whole U1;
- binary Goldbach.

No external theorem is used positively by G1041.

## T12 — finalization

`RESULT.md`, `TRACE.md`, `checker.py`, and `SOURCE_MANIFEST.txt` are written only under `outputs/G1041`. Final scope validation, secret scan, RESULT SHA-256 sidecar, read-only freeze and durable completion are performed after content verification.

## T13 — frozen final state

Final diagnostic status:

```text
PASS zero-mode projection / centered covariance / defect identity
PASS scale-zero mode = nonprincipal-character aggregate
ALL_G1041_DIAGNOSTIC_CHECKS_PASSED
```

`RESULT.md` was frozen read-only after computing

```text
SHA-256 04e7d95641f0cd4c3a9b5fd027c65fec196e66e236a23893bc3d9f88b414dec8
```

Sidecar: `RESULT.sha256`.

`git diff --check -- outputs/G1041` passed. Local Shell `secret_scan` on `outputs/G1041/**` returned no findings. Durable child `goldbach-g1041-260901` was marked `completed` with the frozen RESULT hash reference.
