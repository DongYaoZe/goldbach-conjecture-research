# G143 TRACE

Date: 2026-08-29  
Durable LWS child: `goldbach-g143-260829`  
Durable logical session: `s_85058f2b3c2c1a275fcb46b0`  
Active run during audit: `r_cdd09fe992b4f6427944df1e`

## Constraints followed

- Worked under `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`.
- Wrote only under `outputs/G143`.
- No Lean/lake invocation.
- No push.
- No reset/clean/destructive operation.
- Independent derivation performed before reading G135's eventual final result.

## Durable session / LWS binding

Started a new Goal-mode durable logical session and bound it from the LWS repository with:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g143-260829 --session-id s_85058f2b3c2c1a275fcb46b0
```

Binding returned:

```text
goldbach-g143-260829 session=s_85058f2b3c2c1a275fcb46b0
```

## Required inputs read

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G143.md`
- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`
- `synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`
- `synthesis/PARENT_ROUTE_073_semiprime_least_prime_Stieltjes_objective.md`
- `tasks/G135.md`
- `outputs/G135/stieltjes_check.py`
- `outputs/G135/constant_probe.py`
- `outputs/G128/RESULT.md`
- primary-source text/PDF copies already archived by G128:
  - `outputs/G128/wu_0709.3764.pdf/.txt`
  - `outputs/G128/runbo_li_chen_2026.pdf/.txt`

After the independent derivation was complete, `outputs/G135/RESULT.md` appeared and was read for cross-checking.

## SHA-256 provenance

```text
6715a00765161e566df6cf12a8155474e9bcb07a3b2f198395a8334e35a42392  outputs/G128/wu_0709.3764.pdf
1c0b3b34e42f55f6dde4612def89316bf11c9555eefeac1a27827e12d3292e15  outputs/G128/runbo_li_chen_2026.pdf
fd1e9952719cc89fb19bc0ee4a96eabdd0a4d03c1be894fa53aa74e762d8c980  synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md
95f3a9da15c4bc252ed20dd00c7364afdc3f61e48a181e17d3ee47a192de6106  synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md
f0a3540802f9c3358facb80a210b66dfaabb2644d76f886eb4adc0c343fdc070  synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md
4524a199aa64cb4427a1c147acbd1d42e993c85b2dea40e7a64a0ced539f96da  synthesis/PARENT_ROUTE_073_semiprime_least_prime_Stieltjes_objective.md
20875ceea238d864b30335f84b35adbea9dd9a4c33a81c35a057e433d820faa4  outputs/G135/RESULT.md
4c4d1525da4609ea07d130854d16568a3f2e0b655affe82b44d1e0fc168b10dc  outputs/G143/stieltjes_hostile_check.py
```

## Primary-source audit notes

### Chen 1973

Primary article located independently by title:

`陈景润, 大偶数表为一个素数及一个不超过二个素数的乘积之和, 中国科学 (1973), 111–128`.

An open primary scan was located at a Science China mirror with Chinese DOI metadata `10.1360/za1973-3-2-111`. A local `Invoke-WebRequest` archival attempt to `outputs/G143/chen_1973.pdf` timed out after 30 seconds, so no local hash is claimed. The G143 numerical argument does not depend on a page-level constant imported from this failed download; Chen is used only as the classical fixed-global `(1,2)` baseline.

### Wu 2008

Inspected the archived primary PDF/text directly. Relevant source structure:

- §2 defines `A={N-p:p<N, p prime}` and the nonnegative sieve function `S(A;P(N),z)`.
- Lemma 2.1 is a one-sided global `D_{1,2}` inequality with parameters.
- Lemma 2.2 gives a finite weighted one-sided combination of `Upsilon_1,...,Upsilon_11` with fixed extracted-prime ranges.
- The proof and final theorem specialize the parameters rather than state a freely moving least-prime cumulative theorem.
- The intro records the standard linear upper/lower sieve formula in terms of `F` and `f`.

### Runbo Li 2026

Inspected archived primary PDF/text directly. Relevant source structure:

- Theorem 1.1: `D_{1,2}(N) >= 1.9728 C(N) N/(log N)^2`.
- Distribution section records maximum structured level `19101/32000`.
- Lemma 3.1 fixes `kappa_1=1/11.49`, `kappa_2=1/6.18` in the Wu-weight system.
- §4 explicitly has `f(s)=0` for `0<s<=2` and `F(s)=2e^gamma/s` in its initial range.
- `S_11` is switched in equations (26)–(27) and then upper-bounded with distribution + Iwaniec linear sieve; further difficult terms are also handled one-sidedly.
- The final output is a global constant for `D_{1,2}`, not a source-stated continuum of cumulative least-prime estimates.

## Independent derivation chronology

1. Re-derived the endpoint semiprime coefficients from the full centered Route064 formula:
   - crossing `p<=alpha<q`: `S(N)-log p`;
   - rough `alpha<p<q`: `+S(N)`.
2. Audited Route073 literally and noticed that `p<=y<q` makes all-small atoms `p<q<=alpha` leave the count at `y=q`. Therefore the displayed `A_N(y)` has negative jumps and is not a cumulative positive measure.
3. Derived exact correction
   `D_short=sum_{p<q<=alpha} Lambda(N-pq) log(q/p)`
   and proved it is supported on `pq<=N^(2/3)`, hence power-negligible.
4. Repaired the definition by fixing `q>alpha` throughout the moving `y` interval and re-derived the Stieltjes endpoint signs atomwise.
5. Rechecked uniqueness and primitive/proper-prime-power exceptions.
6. Read literal Wu/Runbo source sections and verified that current main results are global/fixed-range one-sided inequalities, not the needed `A_N(y)` theorem.
7. Propagated the classical BV upper-sieve envelope through the tail integral. Obtained exact high-slice debit `(2/3)S(N)N`.
8. Repeated the arithmetic after counterfactually granting Runbo's `theta=19101/32000` as an ordinary uniform level. Obtained exact debit `25798/57303 S(N)N`.
9. Compared to Route010's `e^gamma N/log N`; the certificate misses by a full logarithmic scale.
10. Only after the independent result was formed, read the newly completed G135 RESULT. It independently agrees with the no-closure conclusion and already uses the corrected fixed-support cumulative definition.

## Finite hostile checker

Created only under this task:

- `outputs/G143/stieltjes_hostile_check.py`

It explicitly distinguishes:

- crossing atoms `p<=alpha<q`, which create only `+delta_p`;
- all-small atoms `p<q<=alpha`, which create `+delta_p-delta_q` in Route073's old definition.

Observed:

```text
N=5000 alpha=17.099759 crossing=118 internal=1 M=958.298246233 D_short=11.057640495 I_bad=947.240605738
N=10000 alpha=21.544347 crossing=212 internal=2 M=1872.925351276 D_short=27.929940828 I_bad=1844.995410448
N=20000 alpha=27.144176 crossing=331 internal=3 M=3209.765338711 D_short=40.083473522 I_bad=3169.681865189
N=50000 alpha=36.840315 crossing=687 internal=1 M=7323.587148721 D_short=19.969330100 I_bad=7303.617818621
cQ= 1233/1250 0.9864
theta= 19101/32000 0.59690625
best high-slice upper-tail coefficient 2/theta= 64000/19101 3.3506099157112192
cumulative lower constant cQ-2/theta= -56448467/23876250 -2.3642099157112195
integrated high-slice debit= 25798/57303 0.4502033052370731
PASS
```

The checker is a sanity check for the exact atom algebra and rational constants only. It is not computational evidence for Goldbach.

## Main hostile conclusions

- Route073's legal idea survives after a short-support correction.
- Route073's literal claim of exactness does not survive unchanged.
- Least-prime uniqueness survives.
- Primitive/squareful/proper-prime-power corrections remain negligible.
- Runbo's global positive `P2` mass can be used legally.
- Existing nonnegative source inequalities do not give the required moving-`y` cumulative law.
- The available upper-tail interface loses `S(N)N`, not `N/log N`, after Stieltjes integration.
- G135's final no-closure verdict is independently confirmed.
- Cross-sector signed Buchstab coupling remains necessary.
