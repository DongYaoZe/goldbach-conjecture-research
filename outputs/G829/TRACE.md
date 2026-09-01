# G829 TRACE — corrected cross-Omega active collar with coherent prime Fourier inversion

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g829-260901`  
Logical session: `s_531fe91de786f5e71f11574d`

## T1 — task/protocol fence

Read `tasks/G829.md` and `00_RESEARCH_PROTOCOL.md` before substantive work. Applied throughout:

- fixed adversarial even `N`; no target average;
- preserve physical Möbius/Ramanujan/`kappa`/root-number signs until explicitly spent;
- do not reuse a sign after a positive norm;
- no Lean/lake;
- no push;
- writes confined to `outputs/G829`;
- finite computations are diagnostic only;
- Goldbach remains OPEN absent a complete independently audited proof.

Started Local Shell logical session `s_531fe91de786f5e71f11574d`, started a Goal plan, and bound durable child `goldbach-g829-260901` to that session.

## T2 — frozen controlling inputs

Read and hash-identified:

- Route390 corrected active hard collar;
- G789 mask-aware active-subset deletion/result;
- G790 coherent full-prime-Fourier contraction;
- G791 corrected cross-Omega hard-divisor covariance;
- G794 hostile audit of G790;
- Route395 maintained frontier.

Did not treat unfinished sibling outputs as positive evidence. Neighbor task packets G824--G828 were inspected only to avoid duplicating adjacent assignments.

Maintained exact G789 state:

```text
q = A t c v g w D,   D=xy,
Gamma = A v g,
j = Gamma ell,
(ell,wxy)=1,
D | N_A - v g ell p1 p2,
Gamma x > J L^-B0,
t c w y << H L^B0.
```

The active-subset coefficient retains the physical outer `mu(x)` and the passive `mu(y)`, with all other exact descendant/lift signs linear.

## T3 — identify the intended insertion point

G791 shows Ramaré and divisor switching give no free logarithm after positivity. G790/G794, however, certify a different local fact: if a complete primitive-character/Gauss packet is contracted before Fourier blocks are normed, it becomes a reciprocal-prime divisor shell to which a published arbitrary-modulus prime estimate applies.

The G829 question was therefore interpreted literally: apply that coherent contraction to the Route390 active modulus `x` while `ell` is still a linear reduced-frequency variable, before Ramaré or positive character moments.

## T4 — exact primitive Gauss inversion in reduced frequency

G789 gives, for odd squarefree `x`,

```text
Delta_x(N_A-vg ell p1 p2)
 = 1/phi(x) sum_{chi mod x}^* chi(vg ell p1 p2 N_A^{-1}).
```

For primitive `chi mod x`, used the exact Gauss inversion

```text
chi(ell) = tau_x(chi)/x * sum_{a mod x}^* conjugate(chi)(-a) e_x(a ell).
```

Because `conjugate(chi)(-a)=chi(-a^{-1})` on units, the full primitive-character sum is exactly the frozen G790 kernel. This yields

```text
Delta_x(...)
 = 1/[x mu(x)] sum_{a mod x}^* e_x(a ell)
   K_x(-vg p1 p2 N_A^{-1} a^{-1}).
```

No positive norm has occurred.

## T5 — insert G790's complete coherent kernel

Used the frozen exact identity

```text
K_x(u)=mu(x) sum_{d|x} 1/phi(x/d) e_d(overline(x/d) u^{-1}).
```

After inversion of

```text
u=-vg p1 p2 N_A^{-1} a^{-1},
```

obtained the new exact theorem-facing form

```text
Delta_x(N_A-vg ell p1 p2)
 = 1/x sum_{d|x} 1/phi(x/d)
   sum_{a mod x}^* e_x(a ell)
   e_d(-overline(x/d) N_A overline(vg p2) a overline(p1)).
```

The full divisor coefficient mass remains exactly

```text
sum_{d|x} 1/phi(x/d)=x/phi(x).
```

`CHECKER.py` independently verifies this exact identity on 1808 legal unit cases over odd squarefree prime and composite moduli. Maximum numerical discrepancy: `4.071e-16`. The calculation is diagnostic; the proof is the displayed Gauss inversion plus frozen G790 algebra.

## T6 — current primary-source re-audit

Re-opened the current MathNet record and primary full-text PDF of:

```text
M. A. Korolev, M. E. Changa,
New Estimate for Kloosterman Sums with Primes,
Mathematical Notes 108 (2020), 87--93.
```

The MathNet record inspected on 2026-09-01 displayed no withdrawal or erratum notice.

Theorem 1 is for arbitrary integer modulus `q` and the homogeneous sum

```text
T_q(X)=sum_{n<=X,(n,q)=1} Lambda(n) e_q(a n^{-1}).
```

For fixed `epsilon=1/30`, `delta=alpha_K/60`, the printed five branches imply the frozen G790/G794 specialization

```text
T_q(X) << X q^-kappa,
kappa=alpha_K/20,
alpha_K=(29-5 sqrt(33))/8,
```

for

```text
q^(17/30) <= X <= q^(3/2).
```

The exact audit is recorded in `SOURCE_AUDIT.md`.

## T7 — source range on the active divisor shell

M2 has

```text
P=Q^beta, beta>4/7,
x<=Q.
```

Thus `P>=d^(17/30)` uniformly for every `d|x`, since `4/7-17/30=1/210>0`.

For the upper theorem range, only apply the source estimate to divisors

```text
d >= D >= (2P)^(2/3).
```

To optimize the divisor shell set

```text
D=x^(1/(1+kappa)).
```

Hence the new component theorem is restricted to

```text
x >= X_KC := (2P)^[(2/3)(1+kappa)].
```

This is a genuine source-range condition and is retained in RESULT.

## T8 — balanced divisor shell gives an x-power

For `d>=D`, the prime reciprocal theorem and the exact shell mass give

```text
(P/log P) D^-kappa * x/phi(x) * L^O(1).
```

For `d<D`, use the trivial prime bound and put `e=x/d`. Since `e>x/D` and `e|x`,

```text
sum_{d|x,d<D} 1/phi(x/d)
 << (D/x) [x/phi(x)] tau(x).
```

Balance `D^-kappa=D/x`, giving

```text
D=x^(1/(1+kappa)),
raw saving x^[-kappa/(1+kappa)+o(1)].
```

Fixed conservative exponent chosen for restoration:

```text
eta=kappa/4=(29-5 sqrt(33))/640
   =0.000433104324...
```

The diagnostic checker verifies the balanced exponent and that the raw optimized exponent is `0.001729421216... > eta`.

## T9 — reduced-frequency mean zero as Fourier l1 control

The primitive Gauss inversion has only unit additive frequencies `a mod x`, so there is no additive zero mode.

Retain the exact passive mask `(ell,wy)=1` by Möbius opening. Since `(wy,x)=1`, every opened divisor acts by a permutation on additive frequencies. For a fixed-complexity smooth `ell` cell, the standard geometric-series Fourier estimate gives

```text
sum_{a mod x}^* |sum_{ell,(ell,wy)=1} W(ell)e_x(a ell)|
 << tau(wy) x log(2x) ||W||_BV.
```

The outer `1/x` from the exact Fourier identity cancels this `x`. Therefore no positive factor equal to the physical reduced-frequency interval length is restored.

This is the key place where the G789 reduced-frequency zero mean and G790 reciprocal-prime power can coexist coherently.

## T10 — local state theorem

For fixed legal `p2`, lift/descendant labels and tensor cell, combining T5--T9 gives

```text
sum_{ell,(ell,wy)=1} W(ell)
 sum_{p1~P} b1(p1) Delta_x(N_A-vg ell p1 p2)
 << (P/log P) x^-eta tau(wy) L^O(1),
```

uniformly for `x>=X_KC`.

This estimate is joint in the reduced frequency and the first physical prime. It is pointwise in the active modulus `x`, the second prime `p2`, and retained descendant/lift labels.

The physical `mu(x)` is not the source of this cancellation. It remains linear until after the local saving has been obtained, then may be spent in positive restoration and is never reused.

## T11 — descendant restoration and new thin collar

On a dyadic `x~X` shell, trivial restoration of `p2` and summation over `x` changes G789's old endpoint factor

```text
X
```

to

```text
X^(1-eta).
```

The `y`, target-gcd, numerator/coprimality and lift restoration is otherwise exactly the G789 ledger. To retain the essential reciprocal `1/Gamma=1/(A v g)`, impose

```text
Gamma X^(1-eta) <= J L^-B.
```

Then, for every fixed requested `R`, choosing `B` large enough gives

```text
O_R(Q^2 L^-R)
```

for the complete source-legal dyadic shell.

This strictly enlarges G789's cutoff. A genuinely new overlap is

```text
J L^-B < Gamma X
but
Gamma X^(1-eta) <= J L^-B,
```

with `X>=X_KC`.

Thus the answer to "does it get the missing extra log on any new collar?" is YES: on this thin collar it actually gives a small fixed power.

## T12 — hostile full-active check

At `X~Q`, even on the clean `Gamma=1` face, the new cutoff would require

```text
Q^(1-eta) <= J=Q/H,
```

or

```text
H <= Q^eta.
```

But maintained M2 has `H>Q^(1/7)`, while

```text
eta=0.000433104324... < 1/7.
```

The fixed-power deficit is at least

```text
Q^(1/7-eta)=Q^(0.1424240385...).
```

Even the almost optimal raw exponent `kappa/(1+kappa)=0.001729421216...` is far below `1/7`.

Therefore this architecture does not close the full near-active face and does not supersede G791's signed covariance obstruction. Ramaré/positive character moments still cannot be used as a free final step on the survivor.

## T13 — mathematical classification before closeout

New proved content:

- exact Route390 active-projector / reduced-frequency Fourier / G790 coherent-kernel identity;
- reduced-frequency Fourier `l1` lemma retaining the passive mask;
- balanced divisor-shell extraction of a fixed active-modulus power on the source-legal range;
- descendant-uniform new deletion `Gamma X^(1-eta)<=J L^-B`;
- strict thin-collar extension beyond G789.

Still open:

- full `x~Q` active face;
- unrestricted Route390/G791 extra-log covariance theorem;
- M2;
- binary Goldbach.

## T14 — diagnostics before freeze

Task-owned files created:

- `RESULT.md`;
- `TRACE.md`;
- `SOURCE_AUDIT.md`;
- `CHECKER.py`.

Current checker output:

```text
PASS exact active-projector/full-prime-Fourier identity cases=1808 maxerr=4.071e-16
PASS exact divisor-shell l1 mass = x/phi(x)
PASS KC exponent ledger alpha=0.034648345914 kappa=0.001732417296 eta=0.000433104324
PASS optimized raw x-saving exponent=0.001729421216 > eta
PASS full-active M2 deficit exponent >= 0.142424038533
PASS balanced divisor split exponent=0.001729421216
ALL G829 EXACT/EXPONENT DIAGNOSTICS PASS
```

Finite checks are diagnostic only.

## T15 — provenance hashes before closeout

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
8050efdc33af394d4f01ac77e875642d3ab727974931f73afa5613648fb0cbbe  tasks/G829.md
b5b7f2ba94c528b0484af501b92557553967b121f3ee88126997bcc76b33514a  Route390 synthesis
989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c  G789 RESULT
4ee11afaf8e32be75be4e90ef379b7c6d5e5e794e209e9534aae6189651ca252  G790 RESULT
f122fe5ec4fa21cbfa57915a46a20974c6ef50e68126e166c63e656264c3e453  G791 RESULT
b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45  G794 RESULT
aa23ff2121b5b4793708136f5fcab185a8b4b075f94c34c9027ca05172e9adee  Route395 maintained frontier
```

Closeout validation, RESULT freeze/hash, scope check, secret scan and durable-complete evidence are appended below before completion.

## T16 — completion verification

Closeout timestamp: 2026-09-01 11:07:31 +08:00

Completed after the mathematical note was written:

- CHECKER.py: PASS;
- git diff --check -- outputs/G829: PASS;
- template-token scan: PASS;
- strict UTF-8 decode / U+FFFD scan: PASS;
- scope check from repository root reports only ?? outputs/G829/ for this task scope;
- Local Shell secret scan over outputs/G829: zero findings;
- RESULT.md set read-only;
- frozen RESULT SHA-256: ce1541a2dfbce4e910de0403c08c0db7ee8b090e0d41c125b1708e9c1af67dc7;
- RESULT.sha256 written with that exact digest.

A final post-freeze checker/hash/read-only/scope/secret verification is run after this TRACE append and before durable child completion.

No task-owned file was written outside outputs/G829. No Lean/lake. No push. Goldbach remains OPEN.
## T17 — durable completion evidence

Official LWS completion command succeeded:

`	ext
python -m lws child-complete goldbach-g829-260901 --completion-ref sha256:ce1541a2dfbce4e910de0403c08c0db7ee8b090e0d41c125b1708e9c1af67dc7 --json
`

Returned:

`	ext
durable_task_status = completed
completion_ref = sha256:ce1541a2dfbce4e910de0403c08c0db7ee8b090e0d41c125b1708e9c1af67dc7
generation = 0
protocol_revision = 1
legacy_task_state = COMPLETED
`

The frozen RESULT.md was not modified after hashing.