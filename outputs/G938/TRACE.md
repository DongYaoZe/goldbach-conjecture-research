# G938 TRACE — Möbius covariance / active-mode diagonalization

Date: 2026-09-01 (+08:00)
Durable logical session: `s_06d7ff4753638a49e57cb9ce`
LWS child: `goldbach-g938-260901`

## T00 — task and protocol

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G938.md`;
- `tasks/G938_PROMPT.txt`.

Task interpretation: target exactly one negative logarithm on the full remaining M2 top collar, while preserving fixed adversarial `N`, one-count, physical Möbius/kappa/root-number chronology, and evidence status. If no theorem closes the log, return the sharpest rigorous obstruction and successor target.

No Lean/lake. No push. Task-owned writes restricted to `outputs/G938`.

## T01 — durable session binding

Started logical session `s_06d7ff4753638a49e57cb9ce` with label `G938` and bound it to the pre-existing LWS child using

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g938-260901 --session-id s_06d7ff4753638a49e57cb9ce
```

A five-step Goal plan was created: recover frontier, derive signed kernel, stress-test covariance, write outputs, validate/freeze/complete.

## T02 — evidence recovery

Read the Wave35/M2 frontier and the main nearby results.  The decisive load-bearing inputs were later restricted to the following frozen/read-only/hash-valid finals:

```text
cec7c6ae13eb112132b0c478a5d8257e8e3d39a4704c77d885cc73cecf1d3a72  G740
989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c  G789
6de4852db7daf0ea3e2519cde09753e83959f19c4136c2d9d0b5ddf862c7a45c  G876
a7f89ea04ec8343071527ff3a21eb520eaaf3837d3d4e6e2b6a75d53ee2704e3  G927
efc76d90d4301907bad10ee35f80566e27b5dfaa0d4f641d985dbb7c45fde74f  G937
```

A direct gate check found:

```text
G740 match=True readonly=True
G789 match=True readonly=True
G876 match=True readonly=True
G927 match=True readonly=True
G937 match=True readonly=True
```

The contemporaneous G925, G929 and G931 files were readable but remained writable and had no matching final sidecar at the gate.  They were therefore comparison/planning material only and are not cited as positive proof in RESULT.

No new external analytic theorem is imported positively by G938.  Exploratory web/literature searches around Möbius BDH, level-aspect covariance and divisor-shell cancellation did not produce a black-box theorem attached to the exact G938 physical packet; none of those searches is used as evidence.

## T03 — maintained exact state

Frozen G789 gives the hostile-certified descendant state

```text
q = A t c v g w D
Gamma = A v g
s = g w
j = Gamma ell
```

and centered factor

```text
mu(A)mu(t)mu(v)mu(w)/(tc s phi(v)phi(w))
  * mu(D) * (1_{D|M} - 1/phi(D)),
M = N_A - v g ell p1 p2.
```

The exact active split is

```text
mu(D) C_D(M)
 = sum_{xy=D,x>1} mu(x) Delta_x(M) mu(y)/phi(y),
Delta_x(M)=prod_{p|x}(1_{p|M}-1/(p-1)).
```

Frozen G937 keeps `mu(d)` linear in the literal top post-h-Poisson state.  Frozen G876 says an orthogonal level direct sum makes `mu(d)` a unitary gauge.  Frozen G927 says the positive per-level fourth-moment route is exhausted at the restored diagonal floor.

This leaves one meaningful question for G938: does coupling the levels in a common physical/residue space expose an ordinary covariance/equidistribution gain before positivity?

## T04 — local active covariance computation

For an odd prime `p` and units `N,C mod p`, set

```text
delta_p(N-Cr)=1_{p|N-Cr}-1/(p-1),   r in U_p.
```

Exactly one unit residue has value `(p-2)/(p-1)` and the other `p-2` residues have value `-1/(p-1)`. Hence

```text
E_{U_p} delta_p = 0,
E_{U_p} delta_p^2 = (p-2)/(p-1)^2.
```

CRT therefore gives for squarefree odd `x,y`

```text
E^* Delta_x Delta_y = 0            if x != y,
E^* Delta_x^2       = kappa(x)      if x = y,
kappa(x)=prod_{p|x}(p-2)/(p-1)^2.
```

This is exact.  It was not imported from a sibling.

## T05 — aggregate diagonalization

For a finite family with coefficients `a_D`, use the exact active identity without `mu(D)`:

```text
C_D = sum_{xy=D,x>1} Delta_x/phi(y).
```

Then

```text
S = sum_D mu(D)a_D C_D
  = sum_x mu(x) Delta_x * B_x,
B_x = sum_y mu(y)a_{xy}/phi(y).
```

Complete-unit averaging and T04 give

```text
E^* |S|^2 = sum_x kappa(x)|B_x|^2.
```

This is the key G938 exact diagonalization.

On the literal full-active face `y=1`, `B_x=a_x`, so

```text
E^* |sum_d mu(d)a_d Delta_d|^2
 = sum_d kappa(d)|a_d|^2.
```

The active `mu(d)` signs are completely invisible to the uniform quadratic energy.

Interpretation guardrail: this does not prove the physical linear form is large. It says the architecture “couple levels, replace samples by uniform reduced residues, take a positive quadratic norm” lands exactly at the diagonal and cannot be the missing logarithm.

## T06 — whole centered pair kernel

For

```text
C_d(M)=1_{d|M}-1/phi(d)
```

and squarefree odd `d,e`, complete-unit averaging gives

```text
E^* C_d C_e
 = 1/phi([d,e]) - 1/(phi(d)phi(e))
 = (phi(gcd(d,e))-1)/(phi(d)phi(e)).
```

The simultaneous incidence is simply the one reduced residue class modulo `[d,e]`.

If

```text
d=g a, e=g b, (a,b)=1, (g,ab)=1,
```

then

```text
mu(d)mu(e)=mu(g)^2 mu(a)mu(b)=mu(a)mu(b).
```

So the common gcd coordinate itself has no Möbius sign.  A gcd-overlap/shared-old covariance can use Möbius cancellation only in the coprime tails or in the special arithmetic dependence of the physical vectors.

## T07 — anti-equidistribution barrier

For a finite full-active family on a common unit model, write a physical/sampling measure as

```text
nu = uniform main + nu_circ,
sum nu_circ = 0.
```

Let

```text
S(r)=sum_d mu(d)a_d Delta_d(N-Cr).
```

T05 gives the uniform contribution

```text
D0 = M0 * sum_d kappa(d)|a_d|^2,
```

where `M0=sum nu`.

The physical quadratic energy is

```text
D0 + E,
E=sum_r nu_circ(r)|S(r)|^2.
```

To obtain an `L^{-2 delta}` gain relative to `D0`, one must have

```text
E <= -(1-L^{-2 delta}) D0.
```

Therefore a standard small-discrepancy theorem

```text
|E| <= L^{-delta} D0
```

is not only insufficient; it certifies that the physical energy remains asymptotic to the critical diagonal model.

This produces the G938 architecture-level no-go:

> ordinary equidistribution is not the missing quadratic theorem; one would need near-diagonal-size negative anti-correlation.

The common lcm may be enormous relative to a physical interval; it is used only as a finite exact comparison model. No claim is made that the physical sample completes such a period.

## T08 — pointwise central-divisor stress test

A possible escape was to avoid quadratic norms and use pointwise cancellation in

```text
sum_{d~Q,d|M}^{sf,comp} mu(d).
```

This fails as a uniform algebraic statement.  For any odd two-prime squarefree `d=pq`, put `M=d^2`.  The squarefree divisors are `1,p,q,pq`; the dyadic shell `[d,2d)` contains exactly the one squarefree composite divisor `d`, hence the shell sum is `mu(d)=+1`.

Guardrail: this is not claimed to be an actual Goldbach physical value `N-jp1p2`.  It only rules out a pointwise-in-arbitrary-M divisor identity as the source of a uniform negative logarithm.

This is consistent with the older frozen/project warning that central divisor complement can reinforce rather than cancel, but G938's explicit example is proved independently.

## T09 — abandoned candidate mechanisms

Several directions were tested and not promoted:

1. **Mertens in `d` with the hard selector.**  Frozen G740 already separates smooth conductor-only cancellation from the target-dependent incidence.  The hard selector is not a fixed smooth coefficient of `d`.
2. **Positive gcd covariance.**  T06 exposes the exact gcd kernel, but the shared gcd has no Möbius sign and positivity still leaves the diagonal.
3. **Uniform-residue dispersion.**  T05/T07 show that good equidistribution returns the critical diagonal instead of a saving.
4. **Pointwise central-divisor pairing.**  T08 refutes any uniform algebraic cancellation claim.
5. **Another per-level spectral/fourth-moment estimate.**  Frozen G927 already proves this architecture is exhausted.

No candidate yielded a valid one-log theorem.

## T10 — sharp successor theorem

The preferred remaining route is the frozen G937 linear top packet before any level square:

```text
sum_{d~Q}^{sf} mu(d) rho_d
    sum_{k~d/H} W_d(k) F_d^circ(N * k^{-1} mod d).
```

A successful theorem must give `Q^2 L^{-delta}` after the declared fixed restoration budget, uniformly for fixed adversarial `N`, while retaining all exact masks, one-count and live signs until after the saving.

A quadratic theorem remains logically possible only if it proves an off-diagonal term negative at essentially diagonal magnitude. A small covariance/discrepancy theorem is insufficient by T07.

## T11 — exact finite diagnostics

A `Fraction`-arithmetic checker was written to `outputs/G938/CHECKER.py`.

First direct diagnostic run:

```text
active_orthogonality_cases 1024 PASS
whole_centered_gcd_covariance_cases 625 PASS
active_aggregate_diagonalization PASS energy= 30043/288000
gcd_sign_collapse PASS
central_composite_parity_lock PASS
G938_EXACT_DIAGNOSTICS_PASS
```

The checker verifies finite algebra only. The promoted identities are proved symbolically in RESULT.

## T12 — mathematical verdict before final validation

Promoted new G938 results:

- exact complete-unit active-mode orthogonality;
- exact active-expansion covariance diagonalization;
- full-active uniform quadratic sign-blindness;
- exact whole-centered gcd covariance;
- exact disappearance of the shared-gcd Möbius sign;
- exact anti-equidistribution requirement for any uniform-main quadratic route;
- explicit pointwise central-shell parity-lock counterexample.

Not proved:

- a linear signed cross-level `L^{-delta}` theorem;
- near-diagonal-size negative physical off-diagonal covariance;
- full M2 deletion;
- binary Goldbach.

Goldbach remains OPEN.

## T13 — validation/completion pending

Next operations are local diagnostics, text/scope audit, secret scan, RESULT freeze, SHA-256 sidecar, hash recheck, LWS child completion, durable session completion.  No writes outside `outputs/G938` are authorized except LWS's own registry state managed by its command interface.
