# G650 TRACE — strict-blind hostile duplicate of exact proportional Gram / PSD no-go

Date: 2026-08-31  
Durable child: `goldbach-g650-260831`  
Logical session: `s_4887ce058c21d3b5e49f4098`

## Protocol / scope

Task packet SHA-256:
`67b8fb29593481dbe9bddb4d07c5d9ac114533a7db829ae1847a83a408113029`.

Protocol SHA-256:
`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Only `outputs/G650` was written. No Lean/lake command was run. No push was performed. Fixed adversarial even `N` throughout; no target averaging.

## Strict blind fence

Before freezing the blind provisional, G650 did not read:

- `outputs/G645`;
- Route306;
- Route310;
- syntheses derived from them.

Blind project inputs:

- Route253 SHA-256 `43e2a30fb44228aff8979aff6e4cc87e8f4a06928d5aa394546b524bb478c089`;
- Route291 SHA-256 `d6eba859159655b9aef5df38c9c175a18a751f3367aa1fc9422dc906f17a18e2`;
- Route301 SHA-256 `a4ab7bbfc7d9932fccb6975177ac4d176247ec023b1a7c6227792cc0123ebf38`;
- G562 RESULT `eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`;
- G575 RESULT `9b6fdc073149784138ba6c4bd7b173e239b06dba3daa07d27285d1ddbc524b43`;
- G617 RESULT `a061116e23e39b0c2f503a5c8eac560945c699330886778cfb87ba484731d2d8`;
- G626 RESULT `6fcc9c12bb7ef734405e40097e0abb3f3edaef0efd7b4b7f7819c96f89bfc1a8`;
- G627 RESULT `278742a69084f84e9f34b7de24b989984e7a37dcf126bb11a13e4b1643060471`;
- G634 RESULT `93c4fe24055739db75b254408ad1fe5e211bcce4e622b7e1463d3649c718e2ba`;
- G635 RESULT `ce31e12307500c74de6a9a9efec3d9e9ff699711b186b336a9abebeb2673a621`.

Blind provisional was written and then frozen read-only before comparison.

Frozen provisional SHA-256:
`72f0a8e7d3280179e9f1e69d5601fc1342c721bf4d7b784d8475ac6ae7aa01d1`.

Only after that freeze were the comparison sources opened:

- G645 RESULT `4801a3a8012214ab959b5f4b016ceaac49e4a4db9dd71fe2dd814e4017047395`;
- Route306 `97905144b02f2aaa42454b9abd92c74e5adcd4a49bb4473eab9d4d80c323b9c7`;
- Route310 `cef0c0c1295b84faada2adf6d21911d565c580ea11d3a414e75eea91280c221c`.

## Blind mathematical reconstruction

### 1. Rational slope

Hostile-certified Route253 gives the full equality incidence

`h1 r2 p2 - h2 r1 p1 = k n`.

At `k=0`, this is exactly

`h1/(r1 p1) = h2/(r2 p2)`

as rational numbers.

Define one physical tuple `x` to include all representation labels and let

`rho(x)=h/(rp)`.

Let `alpha_n(x)` denote the complete physical coefficient, with material weight, residual sign, one-count selector, prescribed-window constraints, smooth/gcd weights, normalized physical phases and target dependence retained.

Define

`A_n(rho)=sum_{rho(x)=rho} alpha_n(x)`.

Then the complete zero-shift pair sum is exactly

`sum_rho |A_n(rho)|^2`.

This is an identity, not an estimate; it incurs no ratio-family triangle or dyadic enumeration loss.

### 2. Reduced-ratio coordinates

On legal zero shift, the equality size margin forces `p1=p2=p`.

Writing

`h1=sigma a d`, `h2=sigma b d`, `(a,b)=1`

forces

`r1=a s`, `r2=b s`.

The common rational slope is

`rho=sigma d/(s p)`.

The pair coordinates are unique if `d=gcd(|h1|,|h2|)`. Prescribed-window membership remains on actual `as`, `bs`; no unrestricted `Omega` replacement is made.

Squarefree sign audit:

`mu(as) mu(bs)=mu(a) mu(b) mu(s)^2=mu(a)mu(b)`.

No common-cofactor Möbius sign remains after Gram positivity.

### 3. Principal-centered decomposition

The nonprincipal character energy equals

`(1-1/(n-1)) * G_n + D_n`,

where `G_n=sum_rho |A_n(rho)|^2` and `D_n` is the exact off-rational-diagonal dispersion form.

This is an exact algebraic subtraction with zero fixed-log enumeration cost, but `D_n` is indefinite and cannot replace the positive energy under Cauchy without a separate theorem/identity.

### 4. PSD kernel no-go

If a PSD Hermitian kernel `K` on ratio coordinates deletes every ratio diagonal, then

`K_rr=0` for every `r`.

PSD Cauchy--Schwarz / every 2x2 principal minor gives

`|K_rs|^2 <= K_rr K_ss =0`.

Hence `K=0`.

Thus no nontrivial positive pair kernel can erase every proportional face and preserve off-ratio information.

### 5. Physical projector no-go

Let `C` be the exact slope-aggregation map. The physical character packet factors through `C`:

`T_alpha(chi)=sum_rho (C alpha)_rho chi(rho)`.

If a physical linear projector `P` removes the proportional Gram for every input, then

`||C P alpha||^2=0` for every `alpha`, hence `CP=0`.

Then the transformed character packet is identically zero for every character. So fibre-zero-sum orthogonal centering does not preserve live nonzero-shift character information.

### 6. No finite positive-projector loss

If a PSD kernel has diagonal at most `epsilon`, all off-diagonal entries are at most `epsilon`. Therefore fixed-log suppression of every proportional diagonal suppresses off-ratio covariance at the same scale. Rescaling restores both. The exact positive-projector obstruction is structural rather than a finite `L^b` norm cost.

### 7. All-positive no-compensation threshold

Route291 prescribed-window zero-shift `D`-face raw energy is

`Q0 P L^(-1-J-|D|+o(1))`.

With no compensation the literal diagonal `D=empty` dominates:

`Q0 P L^(-J-1+o(1))`.

Hostile-certified Route301 gives `B_eq=6`, so after restoration the energy is

`Q0 P L^(5-J+o(1))`.

After square root, the physical linear size is

`N L^((5-J)/2+o(1))`.

`J=7` is exactly `N/L`; `J=8` is strictly `o(N/L)`.

Therefore

`J_min(no zero compensation)=8`.

Comparison thresholds retained for orientation:

- full exact proportional compensation, zero extra log: conditional `J_min=4`, boundary `J=3`;
- literal diagonal compensation only: conditional generic `J_min=7`, boundary `J=6`;
- no zero compensation: `J_min=8`, boundary `J=7`.

## Post-freeze comparison

G645/Route306 independently contain the same:

- exact slope `h/(rp)`;
- exact fibre Gram;
- one-count/smooth/prescribed-window preservation;
- reduced-ratio expansion;
- common `mu(s)` sign loss;
- exact principal-centered Gram-plus-indefinite-dispersion decomposition;
- PSD zero-diagonal no-go;
- physical aggregation-map/projector no-go;
- no finite positive-projector logarithmic repair;
- no-compensation `J=8`, `J=7` boundary under `B_eq=6`.

The only strengthening relative to the blind provisional is explicit use of the aggregation map `C` to show that an abstract fibre-zero-sum physical projection annihilates the complete character packet. This is fully consistent with the provisional scope caveat and is incorporated into the final RESULT.

Final duplicate classification: **PASS**.

## Diagnostic

`outputs/G650/check_g650.py` gives:

```text
G650 exact toy slope-fibre Gram: PASS
G650 PSD zero-diagonal finite model: PASS
B_eq=6 thresholds: full=4, literal=7, no-comp=8; boundaries=3,6,7
```

Finite checks are diagnostic only.

## Final status

- strict blind protocol: PASS;
- mathematical duplicate of G645/Route306: PASS;
- exact positive full proportional projector: impossible in current positive-character architecture;
- indefinite/linear compensation route: OPEN;
- all-positive prescribed-window fallback under `B_eq=6`: `J>=8`;
- whole U1 equality: OPEN;
- Goldbach: OPEN.
