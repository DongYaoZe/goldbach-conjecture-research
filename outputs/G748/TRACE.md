# G748 TRACE

Date: 2026-09-01  
Durable child: `goldbach-g748-260901`  
Logical session: `s_40b434d296b1ccda9a59f13a`

## 1. Task and protocol

Task: strict-blind duplicate of G743's I30 normalization closure.

Required decision: after propagating Route344's coherent character packets, generalized cusp labels, widths, exact `sqrt(w_chi)` source normalization, Fourier dilations, common DFI residue, and physical `d/q` cell densities through both sides, determine whether the exact repaired paired spectral interface has worst raw energy `P^(6+o(1))` or incurs a new fixed power.

Constraints obeyed:

- fixed adversarial even target throughout;
- no target averaging;
- no reuse of physical M枚bius/kappa/root-number signs after positive norms;
- strict blind before provisional: no `outputs/G743` or Route377 read;
- primary sources read directly for positive theorem facts;
- no Lean/lake;
- no push;
- writes only under `outputs/G748`.

Read first:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
267741a080782e66aa2735778362c2fdbce68d304e422f53aaa5ce58e23e36fd  tasks/G748.md
```

## 2. Durable Goal session / binding

Started Goal-mode logical session:

```text
s_40b434d296b1ccda9a59f13a
```

Initial attempt to run `python -m lws child-bind-session` from the Goldbach workspace failed because that workspace does not expose the `lws` Python module.

No research file was changed by the failed command.

The binding was then correctly executed from

```text
D:\Documents\tools\localshell-web-supervisor
```

with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g748-260901 --session-id s_40b434d296b1ccda9a59f13a
```

and succeeded.

Goal-plan steps:

1. inspect task/protocol/allowed sources;
2. carry out strict-blind analysis;
3. freeze provisional before comparison;
4. hostile replay after comparison;
5. write final RESULT/TRACE;
6. validate/hash/freeze/complete.

## 3. Strict-blind project inputs

Before the provisional freeze, directly read:

```text
21fcd83f9a03b0f0bced2ee8bb893504014feb43a276eda10521c2ac6e997941  synthesis/PARENT_ROUTE_344_repaired_candidate_I30_padic_spectral_interface.md
7455f96ad4031eb6bc51883c4ece70b828a16895a93219a585969c245d489063  outputs/G717/RESULT.md
c4a669e680c4f5c2a0c391a7adfe65b69a70259a4f7d2805d2925d3f85a3050a  outputs/G684/RESULT.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
59e8e40138b90c1b9a774b758c19a41dafedbe6d0ca2fda1b02a86bc6b37fb34  outputs/G665/RESULT.md
4693ea31b7afc84bc9d223139b4e6fb984a00c969221bd011067c44a30454b42  synthesis/PARENT_ROUTE_305_hostile_certified_I30_split_two_spectrum_interface.md
1d292d84efe357ddaa6f7c65afa79b6887c26b9e17f2e7256ff02b160436629f  synthesis/PARENT_ROUTE_319_hostile_certified_I30_moving_level_Hadamard_interface.md
```

Key inherited physical ledger reconstructed:

```text
raw physical energy:       P^(6+o(1))
target energy:             P^(11/2-2delta+o(1))
same-b diagonal:           P^(5+o(1))
missing covariance gain:   P^(1/2+2delta)
```

Key repaired one-side data reconstructed:

```text
v=q/(q,sc)
c=h c0
S=sh
(c0,v)=1
A_v(chi;alpha)=conj(chi(alpha))*tau_v(chi)/phi(v)
L_chi=S cond(chi)
g_chi=(S,cond(chi))
w_chi=cond(chi)/g_chi
source kernel carries sqrt(w_chi)
k -> w_chi k
```

G717 normalization guardrail retained:

```text
M(v,S) ~ v/(S,v)
J(v,S)=v^(1+o(1)) after blind positive chi+cusp separation
```

## 4. Direct primary-source checks before positive use

### Drappeau

Primary TeX:

```text
871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763  outputs/G56/drappeau_src/divtm-siegel.tex
```

Directly inspected source portions including:

- singular cusp criterion and scaling matrix around the source's cusp setup;
- generalized-cusp Kuznetsov formula around `lemme-Kuz`;
- spectral normalization `sqrt(mn) rho_a(m)rho_b(n)`;
- regular spectral large sieve `prop:grand-crible` with
  `T^2 + q0^(1/2) mu(a) N^(1+eps)` and `mu(a)=(w,q/w)/q`.

These checks independently confirm that `sqrt(w_chi)`, the dilated Fourier index, cusp normalization, and the `mu(a)` factor cannot be dropped.

### Assing--Blomer--Li / DFI

Primary TeX:

```text
d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be  outputs/G616/sources/assing_blomer_li_2005.13915.tex
```

Directly inspected Lemma `lem4`, which prints the DFI delta symbol with:

```text
c << T^(1/2)
1/c weight
primitive a mod c sum
```

Thus the common DFI modulus/r-residue normalization used in the final ledger is primary-source grounded.

## 5. Independent pre-comparison analysis

The strict-blind analysis first established the qualitative point:

- for fixed physical `(q,r,d,k)` and valuation cells, Route344/G684 plus Drappeau Kuznetsov is a linear identity;
- cusp numerators are a one-count partition of the ordinary Kloosterman terms;
- Gauss characters are Fourier coordinates of one residual additive phase;
- the two dilated source frequencies `w_+k` and `w_-k` arise from the same physical base `k`;
- therefore an exact coherent spectral reparametrization cannot create new physical copies or a fixed positive power by itself;
- a conductor-size loss appears only after replacing the coherent packet with a larger positive separated family norm.

The independent verdict before comparison was:

```text
exact coherent repaired raw energy: P^(6+o(1))
crude separated positive envelope: can be as bad as P^(7+o(1))
normalization closure: positive
analytic pair covariance: still open
```

## 6. Strict-blind freeze

Wrote:

- `PROVISIONAL.md`
- `PROVISIONAL.sha256`

Hash:

```text
72bc95e801839f3a4d14ba1f8eb0cde9e94f729414ddaecad0fb3caf46265280  outputs/G748/PROVISIONAL.md
```

Then made `PROVISIONAL.md` read-only.

Only after this step was the strict-blind fence lifted.

## 7. Post-freeze comparison

Opened only after the provisional freeze:

```text
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
56ff952dc891e37e071c7e2c010d565942900427557531d497b496d8feff76c0  synthesis/PARENT_ROUTE_377_candidate_I30_normalization_closed_pair_Gram.md
```

G743 agreed with the independent verdict and supplied a sharper local accounting target:

```text
pair repaired positive mass: p^(r_+ + r_-)
common r + physical d:        p^(-e) at fixed-power scale
q-cell density:               p^(-e)
net exponent:                 r_+ + r_- - 2e
                              = -min(e,M_+) - min(e,M_-)
```

Rather than adopting it automatically, G748 replayed each ingredient.

## 8. Hostile replay of common-r transform

For product character `psi` with primitive p-conductor `p^t`, studied independently

\[
R_{p^e}(d;psi)
=p^{-e}\sum_{r mod p^e}^{*}\overline{psi(r)}e_{p^e}(-dr).
\]

For `t>0`:

```text
support: v_p(d)=e-t exactly
|R|^2:  p^(-t) on support
```

The support has `phi(p^t)` residues in one `d mod p^e` period, hence the exact mean is

```text
(1/p^e) sum_d |R|^2 = (1-1/p) p^(-e).
```

For the principal product character, direct Ramanujan layers give the same exact mean.

This produced an exact-constant refinement to G743:

```text
G743 power scale: p^(-e+o(1))        PASS
G748 exact period mean: (1-1/p)p^-e
```

No fixed `P` exponent changes.

## 9. q-cell replay

For exact valuation `p^e || q` in a dyadic `q~Q` block:

```text
#cell <= Q/p^e + O(1)
```

so the positive counting density is `p^-e` at power scale.

This is a disjoint cardinality fact, not cancellation, so it is legal after positive majorization.

Combining the repaired pair mass and the two densities gives

```text
p^(r_+ + r_- - 2e + o(1))
 = p^(-min(e,M_+) - min(e,M_-) + o(1))
 <= 1.
```

Equality occurs exactly at `M_+=M_-=0`.

## 10. Independent diagnostics

Created under `outputs/G748` only:

- `CHECKER.py`
- `CHECKER.txt`

The first checker run deliberately failed one assertion because it had encoded G743's `p^-e` shorthand as an **exact** mean. The observed counterexample was:

```text
p=2, e=2, t=2: mean=1/8, not 1/4.
```

This exposed the missing Euler factor. The checker was corrected to the exact identity

```text
mean=(1-1/p)/p^e.
```

The corrected run passes:

```text
G748 CHECKER PASS
nonprincipal common-r Gauss cases= 2182 max error= 2.0816681711721685e-15
principal Ramanujan cases= 655 max error= 2.220446049250313e-16
d-density Parseval cases= 42 max q*mean= 0.8571428571428572
normalization ledger cases= 2700 equality cells= 12
q-cell counting cases= 100 worst additive excess= 0.3999999999999999
Bessel invariance cases= 324 max error= 7.105427357601002e-15
```

Hashes after correction:

```text
786e29a095dac368bd9c8616a1f6a19efbda99c0af245b45db5d08e6507e44df  outputs/G748/CHECKER.py
9a68a9a34e21131f8676a66666878887f8227865e5783a06c7a092e7027d00ec  outputs/G748/CHECKER.txt
```

The diagnostics are finite evidence only; RESULT contains the algebraic proof.

## 11. Final mathematical classification

```text
strict blind before provisional:               PASS
independent pre-comparison verdict:             P^6, no new fixed raw power
G743 comparison after freeze:                   AGREES
common-r Gauss support/magnitude:               PASS
principal Ramanujan layer:                      PASS
exact d-period Parseval constant:               (1-1/p)p^-e
G743 p^-e power-scale statement:                PASS
q exact-valuation cell density:                 PASS
net local exponent:                             -min(e,M_+)-min(e,M_-)
worst normalization cell:                       locally coprime
repaired exact worst raw energy:                P^(6+o(1))
crude separated positive majorant:              can reach P^(7+o(1))
remaining pair covariance gain:                 P^(1/2+2delta)
I30:                                             OPEN
Goldbach:                                        OPEN
```

## 12. Final files written by G748

Only under `outputs/G748`:

```text
PROVISIONAL.md
PROVISIONAL.sha256
CHECKER.py
CHECKER.txt
RESULT.md
TRACE.md
```

Final validation/freeze/hash/completion is recorded after this section by the supervisor workflow. No Lean/lake and no push were performed.

## 13. Validation / freeze

Final pre-freeze checks:

```text
git status --short -- outputs/G748: only outputs/G748 is untracked/scoped
git diff --check -- outputs/G748: PASS
scope path validation: PASS
secret scan: PASS
CHECKER.py: PASS
```

Frozen RESULT:

```text
86d98e99cc8f8620eb24fc1501af0fcd9c21a8b9b408f8788747c6621ea2d35c  outputs/G748/RESULT.md
```

`RESULT.md` was marked read-only and `RESULT.sha256` was written before durable completion.

## 14. Durable completion

Durable completion published successfully:

```json
{
  "child_task_id": "goldbach-g748-260901",
  "durable_task_status": "completed",
  "completion_ref": "sha256:86D98E99CC8F8620EB24FC1501AF0FCD9C21A8B9B408F8788747C6621EA2D35C",
  "generation": 0,
  "protocol_revision": 1,
  "legacy_task_state": "COMPLETED"
}
```

Final validation had already passed immediately before completion. `RESULT.md` remained read-only and hash-stable. No Lean/lake. No push.
