# G123 TRACE — eta phase diagram around 1/4 and 1/3

Date: 2026-08-29
Durable child: `goldbach-g123-260829`
Logical session: `s_a7316f559ae76519bf1568a8`
Session run: `r_1c1300afa37050c1208f9cb2`

## Scope and constraints

Task: build the exact fixed-power phase diagram for `alpha=N^eta`, `0<eta<1/2`, around `eta=1/4` and `eta=1/3`; track rough-composite Omega/sign, Route062 boundary support, derivative and rough-density scales, Route011 coverage, and the actual scope of current Omega3/Omega4 tools; identify the best current cutoff and the smallest surviving sector.

Constraints observed: all writes are under `outputs/G123`; no Lean/lake; no push; no shared synthesis edits.

## Durable-session binding

Started a new Local Shell logical session in Goal mode and bound the requested LWS child:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g123-260829 --session-id s_a7316f559ae76519bf1568a8
```

The bind command exited 0 and reported:

```text
goldbach-g123-260829 session=s_a7316f559ae76519bf1568a8
```

## Inputs read

Primary protocol/task:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G123.md`, SHA-256 `85d2dbd6e896f92b76fbb6b7d4e564d2398c1fa899670b378efa3c5735409e5a`.

Core parent routes:

- Route059 fixed-power support localization.
- Route062 exact selected-small-prime boundary identity.
- Route064 full centered kernel / alpha-invariance.
- Route065 derivative-density tradeoff.
- Route068 eta>1/3 sign phase.
- Route011 repaired whole-block high-k BV wedge.

Required/cited hostile audits:

- G97, SHA-256 `702c28fd6cf949f4a3e43f1959d7786bf42537517e1899591ff9fd661df46fb1`.
- G98, SHA-256 `ff2b34d6aa17157cec5d2b98153820c1047a6860fe554fc87fac2fb3afabae8a`.
- G108, SHA-256 `44433daefa6f6ab6553936f6f08ed010e6f8be3592131d77541135d08127345e`.

Current audits used to avoid relying on stale parent wording:

- G119, SHA-256 `4c9be23eedba0c511898488800b5df27dc39de5d469768c14e367a1cd139d230`.
- G120, SHA-256 `ba66895da1727f9b314edcd06d33ac8ae58343278aafccd4702ccc6f5c209fcc`.

Additional exact/current interfaces checked:

- Route035 canonical Omega4 two-dimensional upper sieve.
- Route053 reciprocal high-divisor log difference.
- Route055 endpoint map.
- Route056 composite-sector excision.
- Route057 canonical Omega3 excision bound.
- Route058 low-k BV warning.
- Route060 small-factor dilation pairing.
- audited least-prime reduction note (second Route064 filename).
- G99 exact least-prime face decomposition, SHA-256 `d3ce7bc5c90b871090406c3f2c666be08b9a4c0234306924bd32c526f29a5eaa`.
- G100 theorem-interface audit, SHA-256 `06dcf76e4356e0dca8cdd11ca0698baa2bf183328d8a080571b778ef76ed5015`.
- G112 shifted-prime mapping audit, SHA-256 `73309377ddfbb437cd4580b3a75b003783e38bd5ab2aa30b927b83e27afdf835`.
- G114 alpha/theorem optimization, SHA-256 `b3dae17742b6926a5bdb10f522f47b916f25b3c8a2705d84e6a16b684511f228`.
- G117 Wright mapping audit, SHA-256 `8b4f553ecb0011627fbaf113cc92f8e5a45fa77f68cae323e6478059ce7e1522`.

## Derivation 1 — exact rough-Omega threshold

Let `m<N` be squarefree composite and `P^-(m)>alpha=N^eta`. If `r=Omega(m)`, then every prime factor is `>N^eta`, hence

```text
m > alpha^r = N^(eta r).
```

Since `m<N`, necessarily `eta r<1`. Thus the maximum possible rough order is exactly

```text
J(eta) = ceil(1/eta) - 1.
```

At the reciprocal endpoints `eta=1/j`, strictness matters: `J(1/j)=j-1`, not `j`.

Using the G119/G120-audited full centered bulk formula

```text
C_alpha,N(m) = W_high,alpha(m) + S(N) mu(m) + negligible,
```

and the exact rough physical identity `W_high=0`, the rough centered sign is `(-1)^r`. Therefore only odd rough `r>=3` can contribute negatively.

Consequences around the requested thresholds:

- `eta in [1/3,1/2)`: `J=2`; no negative rough layer.
- `eta in [1/4,1/3)`: `J=3`; only rough `Omega=3` is negative.
- `eta in [1/5,1/4)`: `J=4`; again only rough `Omega=3` is negative.
- `eta in [1/6,1/5)`: `J=5`; rough `Omega=3` and `Omega=5` are negative.

Thus `1/3` is the genuine rough-sign threshold. At `eta=1/4`, rough `Omega=4` disappears, but it had positive Möbius sign anyway; rough `Omega=3` remains.

## Derivation 2 — exact Route062 boundary threshold

For one selected prime `p<=alpha`, Route062/G108's transition incidence is

```text
alpha/p < e <= alpha,
d = pe,
k = r/e.
```

Hence exactly

```text
alpha < d=pe <= p alpha <= alpha^2.
```

Let the legal whole-block Route011 threshold be

```text
K_BV = sqrt(N) (log N)^R.
```

If the boundary complementary modulus is below it, `k<K_BV`, then

```text
m=dk < alpha^2 K_BV
      = N^(1/2+2 eta) (log N)^R.
```

Therefore support alone makes the complete low-k **physical transition packet** arbitrary-logarithmically negligible exactly when

```text
1/2 + 2 eta < 1,
```

i.e. strictly `eta<1/4`.

At `eta=1/4`, this only yields `m<N (log N)^R`, with no power saving. Thus the boundary-support threshold is strict: `eta<1/4`, not `eta<=1/4`.

For `k>=K_BV`, G108 permits only the whole unfiltered Route011 block to be used. A factor-restricted centered boundary block is not licensed.

## Derivation 3 — derivative and density bookkeeping

At fixed power `alpha=N^eta`:

- `log alpha = eta log N`.
- Least-prime/dilation pairing reduces a bulk derivative to `log p<=eta log N`; the transition coefficient is at most `log(pu)<=2 eta log N`.
- This is only a fixed constant-factor derivative reduction for fixed `eta`, not a growing logarithmic saving.
- The alpha-rough density scale is `~1/log alpha=1/(eta log N)`.
- The Route065 unit-weight least-prime envelope is `~N loglog(alpha)/log(alpha)`, hence the nominal signed saving needed to beat `N/log N` is `~eta^{-1} loglog N`.

G114 adds the essential hostile correction: if the actual paired `log p` weights are restored and the `p`-packets are summed by triangle inequality, then

```text
sum_{p<=alpha} log p/p ~ log alpha,
```

which cancels the `1/log alpha` rough density. The coefficient-weighted absolute envelope returns to order `N`. Therefore cutoff optimization has no first-order payoff unless a theorem preserves joint signed `p,r` structure before absolute recombination.

## Derivation 4 — Route011 has no 1/4 or 1/3 transition

G97/G98 prove for each fixed `0<eta<1/2` that every whole dyadic block

```text
H >= sqrt(N) (log N)^R(A,eta)
```

is `O_{A,eta}(N/log^A N)`. Thus neither `1/4` nor `1/3` is a Route011 threshold. The wedge does not control factor-restricted centered subpackets and does not turn small outer `k` into a BV problem (Route058).

## Derivation 5 — scope check for existing Omega3/Omega4 tools

Route035:

- controls only the canonical ordered root-adjacent `Omega=4` **physical** sector;
- proves absolute `o(N/log^2 N)` there;
- does not cover arbitrary fixed-power nonrough crossings or centered rough parity;
- rough `Omega=4` is positive in the full-centered sign anyway.

Route057:

- excises only the **polylog-balanced canonical** quarter-quarter-half `Omega=3` root core at `o(N/log N)` low-side price;
- explicitly does not cover the full fixed-exponent canonical strip, much less the complete alpha-rough `Omega=3` shifted Möbius-prime sector.

Route053 reciprocal pairing:

- reduces the derivative in odd-parity mutual-high physical pairs;
- transports, rather than deletes, the remaining `Omega=3` derivative to low-complement terms;
- supplies no pointwise centered involution.

G99/G100:

- after exact least-prime face pairing, the surviving physical target still contains a transition strip, an even-parity mutual-high bulk, and a low-complement boundary;
- no currently audited theorem closes the hard bulk or low-complement boundary.

Therefore current Omega3/Omega4 tools cannot be used to claim that the `eta<1/4` phase or the `eta>1/3` phase closes.

## Derivation 6 — a semiprime survivor for every fixed eta

For any fixed `0<eta<1/2`, put

```text
rho = eta/2.
```

Take a macroscopic semiprime factor box with

```text
p ~ P=N^rho,
q ~ Q=N^(1-rho),
PQ ~ cN
```

for fixed constants chosen so that `m=pq` ranges inside a fixed subinterval of `(0,N)`. Then

```text
0<rho<eta,
1-rho>eta,
```

so

```text
m=pq,
p=P^-(m),
p<=alpha<q,
(pq,N)=1
```

is a legal primitive unique-small-prime nonrough sector. Its low divisors are only `1,p`, hence exactly

```text
W_high,alpha(pq)=-log p,
mu(pq)=+1.
```

Since `m asymp N`,

```text
m/alpha asymp N^(1-eta),
```

so the fixed-power full mean-kernel asymptotic is deep in its admissible range. Hence the full centered bulk coefficient is

```text
C_alpha,N(pq)=S(N)-log p+o(1).
```

The standard singular-series growth is only iterated-logarithmic, whereas `log p~rho log N`; therefore this coefficient is negative for sufficiently large `N` whenever the reflected von Mangoldt weight is nonzero.

Unlike a sublinear product box, this macroscopic `PQ asymp N` family is not power-negligible by support. A standard dimension count/upper-sieve scale gives about `N/log^3 N` triples with `p,q,N-pq` prime before logarithmic weights; restoring `Lambda(N-pq)` and the coefficient `log p` places the natural weighted size at order `N/log N`, exactly the global margin scale. This is a scale diagnosis, not an asymptotic lower bound.

This sector is **not** the Route062 transition strip: in the selected-p identity its nontrivial remainder divisor is `e=q>alpha`. In G99 language it is the extreme low-complement reciprocal boundary (the reciprocal factor `1` is `<=alpha`). Thus the bound `m<=alpha^2 sqrt(N) polylog` does not apply.

It also lies outside the current Omega3/Omega4 tools because `Omega(m)=2`. The high physical divisors are `q,pq`, with complementary divisors `p,1`; no mutual-high reciprocal pair removes it, and both physical complementary moduli lie far below the Route011 high-k wedge. The whole switched mean runs out to `x_m asymp N^(1-eta)`, but Route011 cannot be applied to a semiprime-restricted mean packet.

This is the smallest non-negligible composite parity survivor: `Omega=1` is a prime complement, which on a Goldbach counterexample is tied to the already-audited proper-prime-power bookkeeping on the reflected side; `Omega=2` is therefore the first genuine composite layer.

## Phase conclusion

No fixed `eta` closes both sides with current results.

- `eta<1/4`: the Route062 low-k transition physical packet is support-negligible, but rough `Omega=3` remains (and for sufficiently smaller eta further negative odd rough layers appear). The nonrough semiprime low-complement survivor above also remains.
- `1/4<=eta<1/3`: rough `Omega=3` still remains, while transition support is no longer power-negligible. This phase is structurally dominated by taking eta just below `1/4`.
- `eta>=1/3`: the rough sector becomes sign-favorable, but the nonrough semiprime low-complement survivor persists and the Route062 low-k transition packet is no longer killed by support.

There is no scalar optimizer from the presently proved estimates because the two good properties lie on opposite sides of the gap. There are two exact Pareto corners:

1. **boundary-friendly corner:** any fixed `eta=1/4-epsilon`, with `0<epsilon<1/20` if one wants to stay in the `[1/5,1/4)` phase. Then the Route062 low-k transition packet is power-negligible and the only negative rough layer is `Omega=3`, but that rough layer is not covered by current Omega3 tools;
2. **sign-friendly corner:** the attained endpoint `eta=1/3`. Strict rough-factor counting already gives `J(1/3)=2`, so every rough composite is positive centered mass, and `eta=1/3` is the smallest cutoff in that sign-safe phase. The price is that Route062 low-k transition support is no longer small.

If one must choose a single current default, `eta=1/3` is the cleaner **sign-optimal cutoff** because it completely removes negative rough parity at the smallest possible fixed power; the first remaining obstruction is already the explicit nonrough `Omega=2` semiprime family above. If instead a future theorem specifically handles rough `Omega=3` but not general nonrough crossings, the boundary-friendly `1/4^-` corner is preferable.

This does not contradict G114's separate theorem-facing near-hit near `eta=1/10`: that optimization asks which currently mismatched modern distribution theorem has the closest size geometry, not which eta has the cleanest intrinsic parity/support phase. No audited theorem is actually insertable there.

## Finite/symbolic sanity check

A dependency-free Python calculation checked representative rational eta values against

```text
J(eta)=ceil(1/eta)-1,
boundary exponent=1/2+2eta,
rho=eta/2,
sigma=(1+eta)/2.
```

Representative output included:

```text
eta=1/3  J=2  boundary_exp=7/6
eta=3/10 J=3 boundary_exp=11/10
eta=1/4  J=3  boundary_exp=1
eta=6/25 J=4 boundary_exp=49/50
eta=1/5  J=4 boundary_exp=9/10
eta=1/6  J=5 boundary_exp=5/6
```

The computation is corroboration only; the phase inequalities above are exact symbolic arguments.

## Final status and RESULT hash

- Exact eta phase diagram: derived.
- `1/4` endpoint: strict boundary-support failure identified.
- `1/3` endpoint: exact rough-sign improvement identified.
- Existing Omega3/Omega4 coverage: scope-limited; no closure.
- Pareto corners: boundary-friendly `eta=1/4^-`; sign-friendly/default `eta=1/3`.
- Smallest current explicit survivor: macroscopic nonrough `Omega=2` unique-small-prime / low-complement semiprime geometry, present for every fixed `0<eta<1/2`.
- Final `RESULT.md` SHA-256: `7463a4cce295c1d5b3325a1be328cc64c02c7a8690b5db28278c82565e59521b`.
- LWS `child-complete` returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, completion ref `sha256:7463a4cce295c1d5b3325a1be328cc64c02c7a8690b5db28278c82565e59521b`.
- Goldbach: open.
