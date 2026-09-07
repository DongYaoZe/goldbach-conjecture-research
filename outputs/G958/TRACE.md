# G958 TRACE — hostile source/interface audit of G901

Date: 2026-09-01
Durable child: `goldbach-g958-260901`
Logical session: `s_2be1be89eabd7c288869b2d6`
Goal plan: `4c94c6c1409543c7b0f03d008ba73218`

## 0. Scope and durable state

Task: `tasks/G958.md`.

Objective: hostilely audit G901's candidate Proposition `(1+1.7510548)` against the literal two-prime source polytope, Lichtman `Q_1,Q_2,Q_3` assignments, no-medium fallback, endpoint/source shrink, physical one-count, nested Buchstab signs, old/new sieve-level transfer, and the finite numerical certificate. Fixed adversarial sufficiently large even `N`; no target averaging. Only `outputs/G958` may be written. No Lean/lake. No push.

The child was successfully bound by

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g958-260901 --session-id s_2be1be89eabd7c288869b2d6
```

which returned

```text
goldbach-g958-260901 session=s_2be1be89eabd7c288869b2d6
```

A following `lws inspect` refused to parse the newer local LSM session-state schema (`version 2`, while this LWS build expects `1`). No registry/schema mutation or downgrade was attempted; the successful bind is the durable exactly-once evidence.

## 1. Evidence gate

`G958` is not a STRICT BLIND task. The task explicitly requires reading G901.

At the G958 gate:

- `outputs/G901/RESULT.md` exists but is **not read-only and has no RESULT.sha256 sidecar**. Its current SHA-256 is `3226480e5412589ee2bb5623fed8d0f000991e19207ad97185e66d3dc5403264`. It is therefore the **unfinished/current candidate under audit**, not frozen evidence.
- Frozen/hash-valid project inputs used by G901 and re-hashed by G958:
  - G851 `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
  - G854 `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345`;
  - G855 `57156d42c5f68d70481eac6ead89021f2fedba90b2f261d4d090981b1d57be9a`;
  - G856 `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`;
  - G894 `17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f`.

The frozen chain supplies the repaired one-Buchstab transfer, fixed-target cleanup/normalization, the full-support coefficient `K_856`, and G894's endpoint-compactness repair. G958 does not re-promote any unfinished sibling.

## 2. Primary/current sources read directly

### 2.1 Lichtman

Primary local source archive:

`literature/lichtman_2309.08522_source.tar`

SHA-256:

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Main member `primesAPGold2.tex` was read directly. The load-bearing statement is the proposition labelled `proposition:MainProp` (compiled Proposition 5.2), TeX lines 1176--1194. For source-convolution short exponent `nu` and modulus exponents `(A,B,C)` it requires, after principal-exponent translation with `theta=7/32` and fixed source margins,

```text
A < nu,
2 nu + B + 2 C < 1,
kappa + nu + A + 5 B + 2 C < 2,
2 kappa (nu + C - B) + nu + A + 5 B + 2 C < 2,
```

where `kappa=7/32` for the fixed-target residue exponent `1`. The source statement itself is uniform over `0<|a|<x^(1+eps)`, so the fixed Goldbach target is literal when local `x=N^(1+o(1))`.

Lichtman's anatomy function (TeX lines 1355--1357) is

```text
vartheta_alpha(t)=min((1+t)/2,
                      [1-(3/2-2 theta)t]/(1+theta),
                      1-(alpha theta+3t)/2).
```

At `alpha=1`, `theta=7/32` this is exactly

```text
vartheta(t)=min((1+t)/2,(32-34t)/39,57/64-3t/2).
```

The modified Iwaniec upper/lower linear-sieve weights are stated at TeX lines 1627--1630 to have the same sieve bounds and to be well-factorable.

The current arXiv record for arXiv:2309.08522 was checked on 2026-09-01; no correction/withdrawal replacement affecting these statements surfaced.

### 2.2 Maynard

Primary preserved text:

`outputs/G38/maynard_2006.07088.txt`

SHA-256:

`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

The proof of Maynard Proposition 5.2 (text lines about 834--871) explicitly truncates divisor-bounded coefficients, separates both large variables into arbitrary intervals, and creates separate smooth factors `f_1,f_2`. It states that multiplication by `log n_1` merely adjusts a smooth factor; applying the same argument to both smooth factors gives the two-log corollary used in frozen G851. The current AMS record identifies the Memoirs AMS 306 (2025), no.1543 publication; no correction/withdrawal surfaced in the targeted check.

### 2.3 Matomäki--Zuniga Alterman

Primary preserved published text:

`outputs/G900/sources/matomaki_zuniga_2405.19063.txt`

SHA-256:

`17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`.

Lines 259--270 define the standard linear-sieve functions by

```text
s F(s)=2e^gamma (0<s<=3),       (sF(s))'=f(s-1) (s>3),
s f(s)=0 (0<s<=2),             (sf(s))'=F(s-1) (s>2),
f(s)=2e^gamma log(s-1)/s       (2<=s<=4).
```

Thus with `phi=f/(2e^gamma)`, `Phi=F/(2e^gamma)`, G901's DDE `(u phi(u))'=Phi(u-1)` is literal. For `3<u<=5` it gives

`Phi(u)=[1+int_2^(u-1) log(t-1)/t dt]/u`.

The current Cambridge record gives Math. Proc. Camb. Phil. Soc. 179 (2025), 351--372, first published online 28 May 2025; no correction/withdrawal surfaced.

### 2.4 Runbo Li

The current 2026 Mathematical Reports record again states the fixed-even-target theorem with coefficient `1.9728` in the normalization `C(N)N/(log N)^2`. G958 treats this as the published literature theorem already independently audited in frozen G855/G856; no correction/retraction surfaced in the targeted current-status check.

## 3. First hostile findings

Two source-interface defects were found in G901's current wording before any numerical issue.

1. **Second moving Buchstab cutoff omitted.** The second layer is literally `S(A_{ell p},p)`. Its upper linear-sieve weight is supported on residual sieve primes below the moving `p`, so before freezing the `p`-cutoff the residual modulus coefficient depends on the same `p` that G901 places into a Lichtman modulus factor. This is not literally Proposition 5.2's product of independent 1-bounded modulus arrays. It is repairable by nested short multiplicative `p`-packets: for `Y<p<=Y(1+eta)`, Buchstab gives `S(A_{ell p},p)<=S(A_{ell p},Y)`, which is the safe direction for the needed upper bound; freeze also the residual sieve level to the packet minimum. The resulting coefficient is independent of `p`, and all residual sieve primes are `<Y<p<ell`, restoring one-count/1-bounded source arrays. The packet mesh tends to zero and has only polylogarithmic entropy.

2. **The claimed 'complete exact' multi-Buchstab polytope is over-labelled.** G901's formula puts all residual well-factorable exponent only into `Q_1,Q_3`. This gives a valid and sufficient finite union for its actual assignments, but ordinary well-factorability can also be paired with exposed-prime factors under other source-label placements (for example a residual factor can occupy `Q_2` when an exposed-prime factor supplies another source slot). Unless these alternatives are proved redundant, the displayed union is not the *complete* legal union. This is a statement repair; it does not invalidate the actually used `Q_2=ell p` safe triangle.

Further source-shrink and no-medium bookkeeping are audited next.

## 4. Exact polytope counterexample to the word `complete`

The over-labelling in Section 3 of G901 is not merely unproved; there is a literal principal-exponent cell in the physical first-prime range that its restricted residual parametrization omits.

Take

```text
s = 14/125 = 0.112,
Theta = (1+s)/2 = 139/250 = 0.556,
nu = 1/50 = 0.02,
R = Theta-s = 111/250.
```

Well-factor the residual modified sieve modulus as `d=d_2 d_3` with exponents

```text
log_x d_2 = 1/20,
log_x d_3 = R-1/20 = 197/500.
```

Put the exposed prime together with `d_2` into Lichtman `Q_2`, and put `d_3` into `Q_3`. Then

```text
A=0,
B=s+1/20=81/500,
C=197/500.
```

All four principal Proposition-5.2 inequalities are strict. This is source-legal because the residual modified weight is well-factorable, and after the usual cutoff freeze the exposed prime is larger than every prime of `d_2`, so the combined `Q_2` coefficient is 1-bounded by unique recovery of the exposed prime.

G901's restricted union permits residual exponent only in `Q_1,Q_3`. For the same `(s,Theta,nu)`:

- exposed prime in `Q_1` gives `A>=s>nu`;
- exposed prime in `Q_2` gives `A=r<nu` from P1, while P2 forces `r>nu` exactly;
- exposed prime in `Q_3` gives `A=r<nu`, while P2 forces `r>19/250>nu`.

So no restricted cell exists. The sentence claiming an *exact complete legal set* is false. The repair is to call G901's union a **sufficient legal sub-union**. The actual strong core uses `Q_2=ell p` and residual factors in `Q_1,Q_3`, so this counterexample does not invalidate the core used for the coefficient improvement.

`checker.py` verifies this with exact rational arithmetic.

## 5. Strong two-prime source facets independently re-derived

For the actual strong assignment set `t=s+v`, put `Q_2=ell p` and use principal exponents

```text
A=nu,
B=t,
C=Theta-t-nu.
```

Substitution into the four Lichtman inequalities gives exactly

```text
Theta < (1+t)/2,
Theta < 57/64 - 3t/2,
Theta < (32-34t)/39,
```

plus `A<nu` supplied by the fixed source epsilon shift. Thus the G901 strong level `vartheta(t)` is the correct principal boundary. This part PASSes.

For the literal source theorem choose the G851 hierarchy with

```text
LEVEL_SHRINK = 10^(-8),
source epsilon e = LEVEL_SHRINK/20 = 5*10^(-10),
Theta^- = vartheta(t)-LEVEL_SHRINK.
```

Then the same computations as frozen G851 give fixed strict reserves: condition 2 gains `28e`, condition 3 gains `22e`, condition 4 gains `(23+36*7/32)e`, and the residual `Q_3` exponent remains positive by a large fixed power. The no-medium Proposition-3.2 branch only improves because the total modulus is below `153/256`; its raw reserve remains `53/768`.

## 6. Repair of the second moving Buchstab cutoff

The omitted dependence is literal:

```text
S(A_{ell p},p)
```

uses an upper linear-sieve weight whose residual prime support is `<p`. To repair the coefficient/source interface, partition each physical `p`-range into multiplicative packets

```text
Y < p <= Y(1+eta_B),    eta_B=(log x)^(-B).
```

For each packet,

```text
S(A_{ell p},p) <= S(A_{ell p},Y).
```

This is exactly the safe direction because the positive second layer is being upper-bounded before subtraction. Freeze the residual sieve *level* at the packet top as well. Then the residual coefficient is independent of the running `p`, every residual prime is `<Y<p<ell`, and the combined source coefficients have exact one-count.

The physical freezing loss is elementary. Buchstab gives

```text
S(A_{ell p},Y)-S(A_{ell p},p)
 = sum_{Y<=r<p} S(A_{ell p r},r) >= 0.
```

Drop the final sifting condition and use the same fixed-box counting as frozen G851,

```text
#A_{ell p r} << x/(ell p r)+1.
```

Inside one packet, the reciprocal part is `O(eta_B^2 x)` and the raw-count part is `O(eta_B^2 x^(s+2v))`. There are `O(eta_B^(-1))` packets in a dyadic `p` range. On the G958 core `s+2v<3s<0.35`, so after restoration

```text
E_second_freeze << eta_B*x*polylog(x) + x^(0.35+o(1)),
```

and taking `B` after the requested final log exponent makes this `O_A(x log^{-A}x)`. Hence this repair costs **no fixed main coefficient**.

The residual-level packet shrink is `O(eta_B/log x)` in exponent coordinates. On the strict compact core the sieve functions are uniformly continuous, so its main-term effect is `o(1)` and is absorbed before the fixed coefficient comparison.

## 7. Localized old-level coverage, not the overstrong global wording

G901 says the old level covers every second prime throughout the full useful first-Buchstab range. With a literal fixed source shrink that global wording is too strong near the open first-layer endpoint `s=19/96`, where the principal margin `vartheta(s)-3s` tends to zero.

The theorem does not need that statement. Apply the second Buchstab identity only to the compact first-prime cells used for the new gain and leave every other first-layer cell at frozen G856's one-stage estimate.

On the repaired core the worst all-`p` old-level margin is

```text
vartheta(s)-s-2v-LEVEL_SHRINK
> vartheta(s)-3s-LEVEL_SHRINK
>= 0.212891365...
```

(`checker.py`, exact value `42578273/200000000`). Thus every physical second prime `v<s` in every expanded first-layer core cell is old-level upper-transferable with enormous fixed room. Therefore the full second Buchstab identity is retained exactly **where it is used**, which is all that the sign-safe replacement argument requires.

## 8. Strict compact interval certificate after repairs

To avoid all source faces, set

```text
delta = 1/10^7,
s in [1/9+delta, 147/1280-3 delta],
(1-s)/11 + delta <= v <= 25/128-s-delta,
LEVEL_SHRINK=1/10^8.
```

This region is nonempty and has strict margins `v<s`, `s+v<25/128`, `u_0>4`, `u_1<5`, old-level all-`p` coverage, positive residual source factors, and the fixed outer `L<29/50` support.

`cert_compact.py` is self-contained with respect to the unfinished G901 code: it independently implements the elementary `Phi` interval evaluator, validates Simpson fourth-derivative errors, and certifies `Phi'<0` on `[4,5]`. It uses the frozen G856 upper endpoint only through the simpler exact rational cap `9.14e-6`, which is strictly larger than G856's certified `9.1399187670...e-6`. It changes the domain and literally subtracts `LEVEL_SHRINK/v` from both old/new upper-sieve arguments. With an `8 x 8` directed rectangle grid (discarding the final triangular tip when no full rectangle fits) it certifies

```text
frozen G856 conservative old-excess cap
  = 9.14e-6,

repaired compact saving
  >= 9.7896522434271348386e-6,

net repaired margin
  >= 6.4965224342713483862e-7 > 0.
```

The retained exact rectangle area is

```text
3733805404553/691200000000000000
= 5.401917541309317e-6,
```

using 56 nonempty rectangles. The original G901 certificate was also rerun independently and reproduced its claimed positive margin.

Thus endpoint shrink and literal source epsilon do not consume the improvement.

## 9. Sign, one-count, normalization and current source status

Nested chronology PASSes after the packet repair:

```text
S(A_ell,ell)=S(A_ell,z)-sum_{z<=p<ell}S(A_{ell p},p).
```

The first term is lower-sieved; every positive second term is upper-sieved. A stronger second-layer upper bound raises the first-layer lower bound; the first layer is globally subtracted in the bad-semiprime upper bound, so the final coefficient decreases. No sign erased by an absolute discrepancy norm is reused.

One-count PASSes: after packet freezing all residual sieve primes are `<Y<p<ell`; hence `ell,p` are the two largest physical prime factors of `ell p d`, and when `p` is combined with a residual source factor it is still uniquely recoverable as that factor's largest prime. The canonical semiprime orientation and frozen G854/G855 cleanup are unchanged.

The common normalization against Runbo Li's `1.9728 C(N)N/(log N)^2` is unchanged from frozen G855/G856.

Targeted current-status checks on 2026-09-01 found: Lichtman arXiv:2309.08522 still current; Maynard's Memoirs AMS 306 (2025), no.1543 record current; Matomaki--Zuniga Alterman in MPCPS 179 (2025), 351--372 current; and Runbo Li in Mathematical Reports 28(78) (2026), 39--61 current. No correction/withdrawal affecting the imported interfaces surfaced. This is a targeted status check, not a claim that unpublished private corrections cannot exist.

## 10. Final mathematical classification before freeze

G901 as currently hashed is **not PASS verbatim** because:

1. its `complete exact` polytope equality is false;
2. it omits the second moving-`p` cutoff/source-coefficient dependence;
3. its full-range old-level statement ignores the fixed source shrink near an open endpoint.

All three are local repairs. The actual `Q_2=ell p` strong facet survives, the second cutoff admits an arbitrary-log packet freeze, the old identity is needed only on a compact first-prime core where it has a `>0.21` exponent margin, and a strictly shrunken/source-shrunk interval certificate still beats `1.9728` by more than `6.49e-7`.

Therefore the theorem-facing verdict is

```text
REPAIR — G901 wording/proof is not accepted verbatim, but the repaired Proposition (1+1.7510548) survives the hostile audit from the stated frozen inputs and primary interfaces.
```

Binary Goldbach remains OPEN.
