# G352 TRACE

## Independence fence

- Fresh LWS logical session: `s_ee0aba00ceb9361a9ee7a704`.
- Durable child: `goldbach-g352-260830`.
- Read `tasks/G352.md` and `00_RESEARCH_PROTOCOL.md` first.
- Read current parent Routes135–139 and the certified Route125 source `outputs/G273/RESULT.md`.
- Independently inspected Roger C. Baker's 2012 primary paper before reading the parent-cited non-sibling G206 audit.
- **Never read `outputs/G351/RESULT.md` or `outputs/G351/TRACE.md`.** This fence is permanent for G352.
- No Lean/lake. No push.
- All project writes are confined to `outputs/G352`.

## Primary-source audit

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351–372, DOI 10.4064/aa156-4-4.

Primary publisher PDF independently inspected.

### Theorem 2, p.352

With

`S_q(a;x)=sum_{x<p<=2x,(p,q)=1} e_q(a \bar p)`,

Baker proves

`sum_{q~Q} max_(a,q)=1 |S_q(a;x)| << (Q^(11/10)x^(4/5)+Q x^(11/12)) Q^eps`

for `Q^(1/2)<=x<=2Q`.

Audit fields:
- averaging variable: complete integer modulus family `q~Q`;
- prime variable: unweighted primes in a dyadic interval;
- inverse condition: `(p,q)=1`;
- numerator: explicitly primitive `(a,q)=1`, with maximum over primitive `a`;
- target uniformity: no target variable occurs; fixed Goldbach `N` may enter only through an admissible primitive numerator;
- modulus/prime range: the quoted `Q^(1/2)<=x<=2Q` is mandatory.

### Section 3 interval form, p.362, equation (3.1)

Baker works with `S_q(a;x,beta)` on `x<p<=(1+beta)x` and proves the same average. This supports ordinary partial summation for the fixed smooth dyadic prime weight used after Route125 amplitude separation. No power loss arises from the smooth weight.

## Project-source audit

### Route125 / G273

Recovered independently:
- `g=(a,m)`, `a=g a0`, `m=g m0`, `g|N`, `(a0,m0)=1`;
- nonzero phase `e_{a0}((N/g) j \bar m0)`;
- frequency length `H~AM/(gN)`;
- Poisson prefactor `~gN/(AM)=H^{-1}` at macroscopic scale;
- fixed `N` is not averaged.

### Parent Route139

Claimed algebra:
- cube-free `m=u v^2` and `kappa(m)=kappa(u)`;
- prime-only log identity for squarefree `u`;
- gcd overlap `g=h g1`, `m0=h m1`;
- Baker exponents in `(delta,eta,nu,rho)`;
- top-prime `P~Q` yields `beta<13/24` at `alpha=1/2`.

G352 independently recomputed all of these before judging the optimization.

## Exact algebra reconstruction

`kappa(p)=-2`, `kappa(p^2)=1`, `kappa(p^e)=0` for `e>=3`.
Thus `kappa` support is cube-free. Unique `m=u v^2`, `u,v` squarefree coprime. `kappa(m)=(-2)^omega(u)`.

For squarefree `u>1`:
`kappa(u)=-(2/log u) sum_{p|u} kappa(u/p) log p`.

For Route125 overlap, let `h` be the subset of primes in `g` that occur squared in `m`; then `g=h g1`, `m0=h m1`, and `m=h^2 g1 m1`. Decompose `m1=u v^2`. Then `kappa(m)=kappa(g1)kappa(u)` and after `u=rp` the phase is a literal prime inverse phase modulo `a0`.

## Family/exponent reconstruction

Scales:
- `A=N^alpha`, `M=N^beta`;
- `g=N^delta`, `h=N^eta`, `v=N^nu`, `r=N^rho`, `p=N^tau`;
- `rho=beta-delta-eta-2nu-tau`;
- `Q=A/g=N^(alpha-delta)`.

After the Poisson prefactor/frequency cancellation, fixed `r,v` Baker gives
`Q^(11/10)P^(4/5)+Q P^(11/12)`.

Restore `v` with cost `N^nu` and `r` using `sum |kappa(r)| << R log^O N`.
This yields the parent formulas

`E1=11alpha/10+4beta/5-19delta/10-4eta/5-3nu/5+rho/5`,

`E2=alpha+11beta/12-23delta/12-11eta/12-5nu/6+rho/12`.

Substitute physical `rho`:

`E1(tau)=11alpha/10+beta-21delta/10-eta-nu-tau/5`,

`E2(tau)=alpha+beta-2delta-eta-nu-tau/12`.

Both decrease with `tau`.

Baker window in exponents:
`(alpha-delta)/2 <= tau <= alpha-delta`.

Hence whole-window worst block is lower endpoint, not upper endpoint.
At lower endpoint:

`E1_low=alpha+beta-2delta-eta-nu`,

`E2_low=23alpha/24+beta-47delta/24-eta-nu`,

and `E1_low-E2_low=(alpha-delta)/24`.

Primitive hostile layer gives `Ewindow=alpha+beta`.
Since live Route125 nonzero cells have `alpha+beta>=1`, there is no fixed power saving for the complete Baker prime interval.

## Exact rational witness

Take `alpha=1/2`, `beta=8/15`.
This satisfies `10/19 < 8/15 < 13/24`.

Top prime `tau=1/2`:
- E1 = 59/60;
- E2 = 119/120;
- top-prime component is power-saving.

Lower Baker prime `tau=1/4`:
- E1 = 31/30;
- E2 = 81/80;
- no power saving.

Saving thresholds for this witness:
- first term requires `tau>5/12`;
- second requires `tau>2/5`;
- binding threshold `tau>5/12`, i.e. `P>Q^(5/6)` at power level.

This is the first exact fatal optimization mismatch.

## Nonprimitive numerator audit

After absorbing unit `\overline{hrv^2}`, primitivity is controlled by
`d0=gcd((N/g)j,a0)`.
If `d0>1`, the phase descends to modulus `q'=a0/d0`. Baker's required range must be checked with `q'`, not the original `a0` scale. Route139 does not presently restore this `d0` family or prove all descended prime/modulus ratios lie in Theorem 2. Marked unresolved.

This does not affect the fatal primitive-layer exponent mismatch.

## Smooth/sign/family audit

- kappa sign kept through exact peel.
- triangle over `r,v` only after a Baker theorem is attached to fixed outer variables.
- `r` family cost is polynomial length R and is exactly the source of positive rho coefficient; it cannot be discarded.
- `v` family is explicitly restored.
- g/h divisors cost N^o(1).
- full material frequency count cancels Poisson prefactor at power scale.
- smooth prime weight is compatible with Baker Section 3 interval form/partial summation.
- fixed even N is retained; no averaged-target substitution.

## Scope conclusion

Correct surviving statement: a sufficiently upper prime dyadic subwindow may cross the BC wall, reaching an existence boundary beta<13/24 at alpha=1/2 in the primitive top-prime layer.

Refuted statement: all peeled-prime terms in Baker's nominal interval `[Q^(1/2),Q]` are power-saving up to beta<13/24. The lower legal Baker blocks are not.

No whole-m or whole-box conclusion: `u=1`, lower peeled primes, all-small/giant primes, and nonprimitive descended layers remain.

Goldbach OPEN.

## Checker checkpoint

The first checker execution passed all exact assertions but its final printed witness reused loop-shadowed variables. This was a reporting-only bug in `checker.py`, fixed before freeze. The corrected rerun prints exactly `59/60, 119/120` for the top block and `31/30, 81/80` for the lower block, and PASSes all algebra/exponent assertions.

## Freeze checkpoint

`RESULT.md` frozen read-only after all mathematical edits. SHA-256: `d5185ef4b7aaf964f03e4d986929555dc3b9c45737ba116a6e00718e9c7e976e`. Sidecar: `RESULT.sha256`. No further RESULT edits permitted.

## Final scope validation

PASS. Owned files are exactly `RESULT.md`, `TRACE.md`, `checker.py`, `RESULT.sha256`; no subdirectories. Frozen RESULT hash matches the sidecar; Windows readonly attribute is set; exact checker PASS; scoped git status is only `?? outputs/G352/`. G351 remained unread.
