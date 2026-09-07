# G1011 TRACE — quarter-conductor composite quadratic trace theorem

Date: 2026-09-01  
Durable session: `s_77fe759c8ee985f469c7863e`  
Durable child: `goldbach-g1011-260901`

## T00 — task/session gate

Read `tasks/G1011.md` and `00_RESEARCH_PROTOCOL.md` before substantive work.

Started a new Local Shell durable logical session in Goal mode and bound it with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g1011-260901 --session-id s_77fe759c8ee985f469c7863e
```

No Lean/lake command was run.  No push was attempted.  All writes are under `outputs/G1011`.

The Local Shell MCP session API returned the durable `session_id` but did not expose an `active_run.run_id`; all available Local Shell operations nevertheless remained functional with `session_run_id=null`.  This is recorded as tooling provenance only and has no mathematical role.

## T01 — dependency map

Read the current frontier and located the direct I30 ancestry.

Completed/hash-stable results used positively:

```text
8031405dbbefa700a07f460d5320c2698e28ef0d7dfd8dfe114365a7205e09f1  outputs/G838/RESULT.md
9bd48bee632b1ad35bacb2fc77de6b00a7dde1f70c4ca0aa31d72db88d27d305  outputs/G950/RESULT.md
c2506e6645501819f123bfe910927d5d2716b08f3862b28d4e40b87daec26439  outputs/G951/RESULT.md
d6f2e8e389c44fce7c34c8ecefe12257b873ad09a920b16510b710493d65d7f5  outputs/G952/RESULT.md
213240ebf4f9665805cbc98f717f073b3c60f90f5c626841c249b09fe74fd89b  outputs/G953/RESULT.md
367f272b42bf3c5498f6f4b0507a71bbc8e9d7785109c97deb485486ee2b4c56  outputs/G954/RESULT.md
```

The hashes G950--G954 were recomputed locally.  G838 was independently opened at the exact common-`k` transform section and its file hash matched the frozen value above.

Coordination-only task packets read:

- `tasks/G1007.md` — q-channel ledger repair;
- `tasks/G1008.md` — physical q-Hilbert calibration;
- `tasks/G1009.md` — common integer discriminant extraction;
- `tasks/G1010.md` — two-spectrum effective support.

At the dependency gate none had a finished `RESULT.md`; no mathematical statement from those tasks was imported.

## T02 — inherited exact geometry

Directly confirmed from G838 that after transverse Parseval the physical energy is diagonal in one common material `k`, and that the exact second transform is a one-dimensional quadratic-discriminant trace.  This forbids silently replacing the physical object by a dense bilinear Kloosterman matrix with two independent material variables.

G950 then certifies that the physical second-transform `h` vector is not arbitrary: it is a compact smooth convolution profile with fixed-order derivative bounds `P^{o(1)}` and admits `P^epsilon`-rank approximation.  Therefore standard smooth Fourier decay in the *single physical h coordinate* is legal.

G951 supplies the exact coprime cross-conductor CRT identity.  For top conductors `C_1,C_2~P^2`, their product has `L~P^4`, while the physical `h` interval remains `H~P=L^(1/4)`.

G952 supplies the exact complete Fourier identity

```text
chi_C(h^2-D)  <Fourier>  S(-D,-bar(4)m^2;C).
```

The question for G1011 was whether keeping both local spectra before the CRT collapse reveals a usable bilinear square-root structure.

## T03 — exact two-spectrum expansion

Defined

```text
f_i(h) = chi_{C_i}(h^2-D_i)
K_i(m) = sum_{x mod C_i} f_i(x) e_{C_i}(mx)
Theta(theta) = sum_h B((h-h0)/H) e(-h theta).
```

Finite Fourier inversion gives exactly

```text
T12 = 1/(C1*C2) sum_{m1 mod C1,m2 mod C2}
      K1(m1) K2(m2) Theta(m1/C1 + m2/C2).
```

No Cauchy or positivity is used here.

Set

```text
M = m1*C2 + m2*C1 mod L,   L=C1*C2.
```

Because `(C1,C2)=1`, this map is bijective.  Also `M/L = m1/C1+m2/C2 mod 1`.  Combining this with the CRT character product proves

```text
K_L(M) = K1(m1) K2(m2)
       = S(-Dtilde,-bar(4)M^2;L).
```

This is the exact local-to-global spectral factorization recorded in RESULT.

## T04 — the new ridge obstruction

The key attempted positive route was: since each local conductor is `C_i~P^2` and the physical length is `H~P=sqrt(C_i)`, perhaps each local Fourier spectrum could be truncated to `C_i/H~P`, creating a `P x P` bilinear box to which recent square-root-length Kloosterman estimates might attach.

The exact formula refutes that geometry.

For the G950 smooth profile,

```text
Theta(theta) <<_A P^o H (1+H||theta||)^(-A).
```

Therefore the physical window imposes only

```text
||m1/C1 + m2/C2|| <= P^epsilon/H.
```

This is one condition on two full local spectra.  Via the CRT bijection it leaves

```text
#ridge ~ L/H ~ P^3,
```

not `P^2` points.  For each fixed `m1`, there are on average `C2/H~P` compatible `m2`, while `m1` itself ranges through `C1~P^2` residues.

This is a source-level reason that the two local square-root thresholds do not become a rectangular two-spectrum saving.  The one-count gives one localization constraint, not two.

## T05 — global dual scale and completion check

After CRT the same identity is

```text
T12 = 1/L sum_{M mod L} S(-Dtilde,-bar(4)M^2;L) Theta(M/L).
```

At `H=L^(1/4)`, the dual width is `L/H=L^(3/4)=P^3`.

Termwise Weil has size `L^(1/2+o)=P^(2+o)` for each square-argument Kloosterman sum.  The prefactor and Fourier weight give the total coefficient-blind completion estimate

```text
1/L * (L/H) * L^(1/2) * H = L^(1/2)=P^2,
```

which is worse than direct counting `H=P` by a full factor `P`.

Thus G1011 does not merely fail to extract a saving from completion; it identifies an exact power loss if one insists on termwise Weil after global CRT.

## T06 — local self-duality and positivity chronology

Each local coordinate separately has `H~sqrt(C_i)`, exactly G952's self-dual Fourier threshold.  The cross-row object, however, has only one physical `h`.  Keeping both Fourier spectra creates the diagonal ridge; separating the two factors first gives by Cauchy only the trivial `H` scale.

Finite Fourier transform satisfies `F^2 f(x)=C f(-x)` and Parseval is equality.  Therefore a sequence of completion/Parseval steps does not itself create a power; a gain would have to enter through a new arithmetic estimate for the coupled ridge before positivity.

No old physical Möbius, `kappa`, root-number, orientation, or spent DFI sign is reintroduced anywhere in this argument.

## T07 — balanced four-prime A-process diagnostic

Specialized to

```text
C1=p1*p2, C2=p3*p4, p_j~P, H~P.
```

A standard factor-cancelling van-der-Corput shift must be a multiple of a local prime `p_j~P`.  The number of usable multiples inside an interval of length `H~P` is only `H/p_j=O(1)`.  Hence there is no growing shift reservoir on this uniform subfamily.

This is the cross-conductor analogue of G952's balanced-semiprime obstruction and rules out crediting a fixed power merely to the four-prime factorization.

## T08 — current primary literature audit

Primary/current records were reopened independently on 2026-09-01.

### Blomer--Pascadi 2026

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311.

Current arXiv record: v1, submitted 2026-07-27, no later revision shown.  Theorem 1.1 takes one modulus `c`, two independent interval variables and arbitrary sequences, and at `N=sqrt(c)` saves `c^(-1/32)` over the trivial scale.

Interface audit: G1011's exact object is not this rectangular input.  In local coordinates it is the oblique ridge in two different moduli; in global coordinates it is one square-argument Kloosterman trace of width `L^(3/4)`.

### Pascadi 2025/2026

Alexandru Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445v2.

Current arXiv record: revised 2026-06-21; comments explicitly state that v2 contains revisions and minor corrections following referees' comments.  The current abstract states a `c^(-1/12)` saving in the square-root range when `c` is a product of two comparable primes.

Interface audit: again a Type-II two-variable theorem, not the single-window diagonal ridge.

### Chu 2025

Rena Chu, *Estimates for short character sums evaluated at homogeneous polynomials*, arXiv:2501.12325v2, J. Lond. Math. Soc. (2) 112 (2025), no. 5, e70351.

Current record: v2 dated 2025-12-22 and explicitly aligned with the published version.  The theorem is prime-modulus and multidimensional-box; its advertised nontrivial range reaches side lengths `p^(1/4+kappa)` for every `kappa>0`, not the exact `1/4` endpoint in the present one-dimensional composite packet.

No external result is used positively in the new proof.  These sources are used only to delimit existing theorem interfaces and correction status.

## T09 — Burgess endpoint benchmark

As a comparison, classical Burgess for a linear character gives

```text
H^(1-1/r) L^((r+1)/(4r^2)+o(1)).
```

At `H=L^(1/4)`, division by `H` leaves `L^(1/(4r^2)+o(1))`, positive for every fixed `r`.  So even the stronger linear-character benchmark does not provide a fixed negative power at the exact quarter endpoint.

This is comparison evidence only; it is not imported as a theorem for the polynomial trace.

## T10 — finite checker

Created `outputs/G1011/CHECKER.py` using only the Python standard library.

The checker verified:

```text
local Fourier/Kloosterman PASS C=15 D=2 maxerr=1.320e-12
local Fourier/Kloosterman PASS C=35 D=3 maxerr=2.215e-11
local Fourier/Kloosterman PASS C=77 D=5 maxerr=1.085e-09
CRT character collapse PASS L=1155 Dtilde=467
two-spectrum/global Fourier factorization PASS maxerr=2.297e-11
two-spectrum weighted inversion PASS H=8 maxerr=1.733e-14
ridge geometry PASS C1=143 C2=323 L=46189 H=13 ridge=3553 L/H=3553.000 separate-box~273.308 avg-compatible-m2=24.846 ~ C2/H=24.846
balanced factor-cancelling shift depth PASS {11: 1, 13: 1, 17: 0, 19: 0}
Burgess quarter-endpoint relative exponents PASS [(2, 0.0625), (3, 0.027777777777777776), (4, 0.015625), (8, 0.00390625), (16, 0.0009765625)]
G1011 CHECKER PASS
```

Finite computation is diagnostic only.

## T11 — conclusion and successor

No fixed-power pointwise theorem was obtained.

The sharp successor is a ridge-preserving theorem for

```text
1/L sum_{m1,m2} K1(m1)K2(m2)
    Theta(m1/C1+m2/C2),
```

or the equivalent global square-argument Kloosterman trace, which gains a fixed power **before** the local spectra are separated by positive norms.  A physical-family version may instead exploit weighted cross-conductor/two-spectrum transversality, but it must keep the G950 one-count/common-`h` structure.

The exact physical exponent needed for full I30 closure is deliberately not asserted here because G1007--G1010 were unfinished at the dependency gate and are precisely auditing the q-baseline/discriminant-support normalization.

I30 remains OPEN.  Binary Goldbach remains OPEN.
