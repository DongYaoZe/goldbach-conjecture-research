# G657 TRACE — physical-sign audit of the U1 affine-E2 singular-series main

Date: 2026-08-31  
Durable child: `goldbach-g657-260831`  
Logical session: `s_8c9a58b0dd82ca282a7a66d2`

## 0. Protocol / durable state

- Started a fresh Local Shell durable logical session in Goal mode.
- Resolved the current Wave28 durable registry entry `goldbach-g657-260831` and bound it to `s_8c9a58b0dd82ca282a7a66d2`.
- Only project writes are under `outputs/G657/`.
- No Lean/lake command was run.
- No push was performed.
- Fixed adversarial even Goldbach target `N` throughout; no target averaging.
- G657 is not a blind duplicate. Nevertheless the singular-series/local-factor derivation was reconstructed independently before reading the later G646/Route307 obstruction notes.

## 1. Task and certified starting point

Read first:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G657.md`, SHA-256 `951ee64d91b60eeff014b402ada9b6dcd6912db2a139dcbf43cfd0e46a31ea6c`;
- Wave28 manifest, SHA-256 `f6c67be01de73fed110627b30556ecdf03a060830bb95fa42aa9e666a0978322`;
- hostile-certified Route293, SHA-256 `43be62e1af798930a3ab19378b0a35e15b107200dd4c4afe74285ea9fc4345a4`.

Task objective: determine whether the affine-E2 singular-series main left by uniform/principal centering can be canceled or compensated by the **actual physical** Möbius/material/root-number signs, and if not, state the exact arithmetic main and a singular-series-centered covariance theorem sufficient for the missing fixed logarithm.

## 2. Physical coefficient provenance

To unpack Route293's already-certified coefficient normalization, read its ancestry only for exact identities:

- Route253, SHA-256 `43e2a30fb44228aff8979aff6e4cc87e8f4a06928d5aa394546b524bb478c089`;
- Route262, SHA-256 `2d568a8bd77426111b0bed8f6080c09d0d3f02fdf7bed5784b129677f67f723e`;
- G550 RESULT, SHA-256 `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`;
- G562 RESULT, SHA-256 `eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`;
- G575 RESULT, SHA-256 `9b6fdc073149784138ba6c4bd7b173e239b06dba3daa07d27285d1ddbc524b43`;
- G584 RESULT, SHA-256 `90593ea070cb4295c16f359d6e54232490a39136c8a8d76b98a634c5203c3a44`;
- G628 RESULT, SHA-256 `ce135378d3e58026e3fbc154896fce87ae906166b6c1cf237b00bfdfb19b2773`.

The certified pre-triangle coefficient is retained jointly as

`a_n(h,r,p)=c_h mu(r) w_n(h,r,p)`.

A covariance pair therefore carries

`c_{h1} conjugate(c_{h2}) mu(r1)mu(r2) w_1 conjugate(w_2)`.

On Route293's **prime-residual** component, each residual `r_i` is prime, so `mu(r_i)=-1` and the pair sign is exactly `+1`. This immediately rules out a free residual-Möbius cancellation mechanism on this component.

## 3. Independent affine local-density derivation

For bounded nonzero shift, after material gcd extraction the certified relation is

`a2 q1 - a1 q2 = c n`,

with `(a1,a2)=1`, `c=k/e != 0`, prime `n~P`, and `q_i=r_i p_i` with residual primes `r_i~R` and giant primes `p_i~G`.

Freeze the residual/material data and set

`A=a2 r1`, `B=a1 r2`, `C=c n`.

Then giant primes lie on

`A p1 - B p2 = C`.

Using the strict U1 scale separation and `(q1,q2)=1`, derived directly:

- `(A,B)=1`;
- on nonempty support `(AB,C)=1`;
- `2|ABC`.

Parameterizing integer solutions by

`p1=u0+Bt`, `p2=v0+At`,

the local forbidden-root count at a prime `ell` is

- `nu(ell)=1` if `ell|ABC`;
- `nu(ell)=2` otherwise.

Hence the normalized local factor is

- `ell/(ell-1)` if `ell|ABC`;
- `ell(ell-2)/(ell-1)^2` otherwise.

Since `2|ABC`, the parity factor is exactly `2`, and the exact local-density Euler product is

`S(A,B,C)=2 C2 product_{ell|ABC,ell>2} (ell-1)/(ell-2)`.

This is a local-density identity only; no Hardy--Littlewood asymptotic for the physical growing-coefficient prime pair is claimed.

## 4. Uniform fixed gap

Proved without numerical twin-prime-constant input:

`C2=(3/4) product_{ell>=5 prime}(1-1/(ell-1)^2)`.

Using `prod(1-x_j)>=1-sum x_j` and

`sum_{m>=4} 1/m^2 < 5/16`,

obtain

`C2 > 33/64`, hence

`S(A,B,C)>33/32>1`

on every admissible cell.

## 5. Exact divisor/Ramanujan decomposition

Let `m=rad(|AB|)`. Derived

`S(A,B,C)=m/phi(m) * sum_{d>=1,(d,m)=1} mu^2(d)c_d(C)/phi(d)^2`.

Since `m` is squarefree,

`m/phi(m)=sum_{s|m} mu^2(s)/phi(s)`.

Thus the unique `(s,d)=(1,1)` term is exactly the uniform principal mode `1`; all other `(s,d)` are the arithmetic covariance left by principal centering.

### Parity mode

Because `2|ABC` and `(AB,C)=1`, exactly one occurs:

- `2|AB`, giving `(s,d)=(2,1)` with coefficient `+1`;
- or `2|C`, giving `(s,d)=(1,2)` with `c_2(C)=+1`, again coefficient `+1`.

Therefore after the uniform mode is removed there is an exact same-scale **positive parity arithmetic mode** on every admissible cell. This is the sharpest elementary obstruction found in G657.

## 6. Physical-sign mechanism audit

### Möbius

Fails as a free mechanism: on the prime-residual pair `mu(r1)mu(r2)=+1` identically.

### Gauss/root number

For nonprincipal primitive `chi mod n` with prime `n`, elementary Gauss-sum algebra gives `|tau(chi)|^2=n`. Thus normalized `epsilon_n(chi)=tau(chi)/sqrt(n)` satisfies

`epsilon_n(chi) conjugate(epsilon_n(chi))=1`.

In the same-character energy the root-number phase disappears/reassembles; it does not supply an opposite singular-series projector.

No external theorem is used here.

### Swap/material symmetry

Under exchange `1<->2`, `(A,B,C)->(B,A,-C)`. The singular series is unchanged because it depends on prime divisors of `ABC`, while the physical covariance coefficient is conjugated. Paired terms therefore produce `2 Re(W)` times the same arithmetic factor, not an antisymmetric cancellation.

Similarly `k->-k` sends `C->-C`, but Ramanujan sums satisfy `c_d(-C)=c_d(C)`, so the singular series is even in the shift.

The certified material coefficient has decay/variation bounds but no zero-mean identity against these arithmetic modes.

### Prime n averaging

For fixed/small `d<n`, `C=cn` gives `(cn,d)=(c,d)` and therefore `c_d(cn)=c_d(c)`. Dominant low Ramanujan modes are coherent as `n` varies; no free prime-n cancellation appears.

### Principal recombination

Principal centering already subtracts the unique uniform `(1,1)` mode. There is no second retained copy available to cancel the parity/odd arithmetic modes.

### Zero shift

The proportional/diagonal compensation is supported on `k=0`; the affine arithmetic main audited here is supported on bounded `k!=0`. No exact support/recombination identity with opposite sign was found.

## 7. Post-derivation comparison with G646 / Route307

Only after the independent derivation above, read:

- G646 RESULT, SHA-256 `993a90f3961877ec06df354cf6101cd951ffa5d8e6d4b3d13cff2f48ce1ecfc0`;
- candidate Route307, SHA-256 `f1f27ff04150b85f0ca10e94a391d6a108da3bcd37f780f8e3e1d57ac9ed7661`.

Their singular-series formula and fixed-gap obstruction agree with G657. G657's extra task-specific contribution is the explicit audit of **which physical signs survive** and whether any already-retained mode has the correct support to compensate the arithmetic main. The answer is negative for all listed automatic mechanisms.

## 8. Exact arithmetic main to carry

For exact legal nonzero-shift cells `omega`, define

`A_omega=a2 r1`, `B_omega=a1 r2`, `C_omega=(k/e)n`.

Let `W_omega V_omega` denote the exact joint physical archimedean weighted volume (or a separated outer coefficient times volume when legal). The arithmetic main after uniform centering is

`M_arith = sum_omega W_omega (S(A_omega,B_omega,C_omega)-1) V_omega`.

Equivalently expand `S-1` by the complete nontrivial divisor/Ramanujan spectrum.

This term may be handled only by:

1. a proved signed cancellation theorem;
2. an exact opposite physical component with coefficient-by-coefficient recombination;
3. explicit arithmetic-projector subtraction before positivity, followed by a separate restoration/evaluation.

G657 finds neither (1) nor (2), so the term must remain explicit under architecture (3).

## 9. Minimal successor theorem

Stage A: prove or compensate

`|M_arith| << Q0 P L^{-4-delta}`

for some fixed `delta>0`.

Stage B: after subtracting the full singular-series main, prove

`|sum W_omega (I_omega - S_omega V_omega)| << Q0 P L^{-4-delta}`.

Together these recover the Route293 missing fixed logarithm after the already-certified restoration ledger. Neither statement is proved in G657.

## 10. Exact checker

Created `outputs/G657/checker.py`; output preserved in `checker.txt`.

Current output:

```
local root-factor checks: 120
finite singular-series Euler identities and swap symmetry: PASS
uniform 33/32 lower-gap ledger: PASS
exact parity residual mode +1 after uniform centering: PASS
Ramanujan C->-C symmetry and prime-n coherence: PASS
prime-residual Mobius pair is constant +1: PASS
normalized Gauss/root-number phase cancels in same-character energy: PASS
```

Finite checks are diagnostic only. Every promoted claim in RESULT.md has an elementary exact argument independent of those samples.

## 11. Final classification

- local root counts / Euler product: **proved lemma / exact local-density identity**;
- `S>33/32`: **proved lemma**;
- actual prime-pair asymptotic `I~S V`: **open, not imported**;
- residual Möbius cancellation: **refuted as automatic mechanism** (`+1` constant);
- normalized root-number cancellation: **refuted as automatic mechanism** (phase reassembly);
- material/swap/shift automatic cancellation: **no exact identity**;
- principal or zero-shift compensation: **no exact matching retained term**;
- explicit arithmetic main: **proved correct main bookkeeping target**;
- Stage-A signed cancellation: **OPEN**;
- singular-series-centered fixed-log covariance: **OPEN**;
- U1 equality: **OPEN**;
- Goldbach: **OPEN**.

## 12. Freeze / completion record

- Final checker: PASS.
- Scoped `git diff --check -- outputs/G657`: PASS.
- Strict UTF-8 / no NUL / no U+FFFD: PASS.
- Secret scan: 0 findings.
- Frozen `RESULT.md` SHA-256: `7b5ad5210b4d9c8cc8e47c76fdf445d574d9cd75e7e39a1ac26e2c2071ed2892`.
- Exact owned file set at freeze: `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `checker.py`, `checker.txt`.
- `RESULT.md` set read-only after hash.
- No Lean/lake. No push.
