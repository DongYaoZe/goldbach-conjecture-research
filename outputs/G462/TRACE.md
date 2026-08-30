# G462 TRACE — near-primitive M2 joint Gauss moment attack

Date: 2026-08-30  
Durable child: `goldbach-g462-260830`  
Logical session: `s_f39d3df9066aaad1dff4dcc2`  
Run: `r_4a74ea0a4cfeb0d6e849d581`

Write boundary: only `outputs/G462/` inside the Goldbach workspace. No Lean/lake. No push.

## T00 — session / Goal / binding

Started a fresh Local Shell logical session, then a six-step Goal plan. Bound successfully with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g462-260830 --session-id s_f39d3df9066aaad1dff4dcc2
```

No browser replay was used.

## T01 — task/protocol read

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G462.md` before substantive work.

The task packet contains a stray NUL before `00_RESEARCH_PROTOCOL.md`, which caused the generic file reader to classify it as binary; it was decoded directly as UTF-8-with-BOM using Python. Exact task goal recovered:

- start from certified Route194;
- work only on near-primitive conductor family `r=Q N^{-o(1)}`, especially `s=1`;
- seek any fixed positive power in the exact joint Gauss moment before separate Cauchy;
- test root-number orthogonality, squarefree-r average, dual character orthogonality, spectral/Kuznetsov after Gauss expansion, and prime polynomial correlations;
- do not invent a `mu(s)` lift sign;
- otherwise isolate the first exact diagonal obstruction.

G462 has no blind sibling-result restriction.

Hashes:

- `tasks/G462.md`: `988576B8C75E68C40A1C3A4427F9F0ECA02B7E15593350C2AE4C1935EA8AF7CE`
- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`

## T02 — certified M2 starting sources

Read independently:

- Route190 `PARENT_ROUTE_190_M2_joint_Gauss_character_critical_target.md`, SHA-256 `92BC30A96972EC5575F51A46C63479C87DCF5A3E2738A8C2659B30981AA28707`;
- Route194 `PARENT_ROUTE_194_hostile_certified_repaired_M2_conductor_critical.md`, SHA-256 `E7565D430C0B32FFCAEC57A0212BA554D604C8E875AC080107AF9B6567B54A58`;
- G418 RESULT, SHA-256 `7005A9EF592FDc99CE9FDF66388498F87F67A97E8681432FA82E60AB6B1F6B07` (case-insensitive hash; verified by `Get-FileHash` as `7005A9EF592FDc99CE9FDF66388498F87F67A97E8681432FA82E60AB6B1F6B07`);
- G446 RESULT, SHA-256 `1DCD32763ACB578102130560F25877883C01E732D75287D6F0878B678EDB0AD9`;
- G448 RESULT, SHA-256 `339B6DB84BCFA3E115449BE68B82DEA7755DF177019DE0573C0016B218339D0C`;
- G450 RESULT, SHA-256 `84A0760370FDABE80361F65775894B81FE0A09B94597C1F298C842CAFEA6E548`;
- G423 RESULT, SHA-256 `099F6F12308C336C95DB228A759ABC4CFEA50F972912959D115297BECE32925C`.

Certified geometry retained:

```text
4/7 < beta < 7/12
Q=N^(1/2)
H=N^(beta-1/2)
U=P1 P2=N^beta=QH
```

Route194 already deletes every fixed-power conductor drop. Exact induced Gauss factorization consumes the conductor-lift Möbius sign, so the critical family is `r=Q N^{-o(1)}`, `s=N^{o(1)}`, especially primitive `s=1`.

## T03 — exact primitive Gauss orthogonality derivation

For squarefree `r` and units `a,b`, defined

```text
K_r(a,b) = sum_{chi mod r primitive} tau_r(chi) chi(a) overline{chi(b)}.
```

Derived from primitive-character orthogonality

```text
sum_{chi primitive mod r} chi(y)
 = sum_{d|r, y=1 mod d} mu(r/d) phi(d)
```

and CRT that

```text
K_r(a,b)
 = sum_{d|r} phi(d) e_d(b a^{-1} (r/d)^{-1}).
```

Normalized:

```text
K_r(a,b)/phi(r)
 = e_r(b a^{-1})
   + sum_{t|r,t>1} phi(t)^(-1) e_{r/t}(b a^{-1} t^{-1}).
```

For prime `p` this collapses to

```text
1/(p-1) sum_{chi != chi0} tau_p(chi) chi(a) overline{chi(b)}
 = e_p(b a^{-1}) + 1/(p-1).
```

This is the key G462 structural observation: the linear root-number average is exactly the reciprocal additive kernel plus primitive-projector corrections.

## T04 — finite exact checks

A temporary pure-Python checker first verified:

```text
prime primitive Gauss orthogonality PASS
squarefree primitive Gauss divisor formula PASS
```

Then a second toy calculation used arbitrary coefficient arrays in `h` and `u` and verified the full prime-conductor joint-moment reassembly for `p=11,13,17,19` to numerical error below `3e-14`.

Persistent `outputs/G462/CHECKER.py` was then created. Its first run failed due only to a checker implementation bug: the helper used to factor `p-1` incorrectly returned `None` when `p-1` was not squarefree. This did not touch the mathematical identity. The primitive-root helper was repaired to use ordinary distinct-prime factorization.

Corrected persistent output:

```text
PASS primitive Gauss divisor formula 444
PASS prime joint-moment reassembly 5
PASS Bettin-Chandee joint-h exponent no-go
PASS reciprocity critical scale Q*H=U
```

The checker verifies finite algebra/exponent ledgers, not infinite analytic estimates.

## T05 — first exact obstruction

Substitute `a=u=p1p2` and `b=Nh`. The top divisor `d=r` in the exact primitive Gauss formula is

```text
e_r(Nh * inverse(u)).
```

This is literally the original physical Route190/194 reciprocal phase. Thus exact dual-character orthogonality reverses the character compression instead of producing a new averaging direction.

For prime conductors the only correction is `1/(r-1)`. Its full contribution is power-small after the Route125 Poisson normalization: pre-Poisson `O(QH^2 N^{o(1)})`, post-Poisson `O(QH N^{o(1)})=N^{beta+o(1)}`.

Hence the first exact obstruction is the `d=r` / `t=1` primitive-projector term itself.

## T06 — squarefree-r Möbius sign audit

On prime conductors `r~Q`, `mu(r)=-1` identically. The prime family is only logarithmically thinner and G450's standard separate moment diagonals remain fixed-power critical there.

Conclusion recorded carefully: this is not a lower bound for the prime-modulus signed reciprocal sum; it only rules out an argument whose proposed cancellation source is *solely* random oscillation of `mu(r)`.

## T07 — additive reciprocity and new coordinate

Used

```text
e_r(Nh inverse(u))
 = e(Nh/(r u)) * e_u(-Nh inverse(r)).
```

with `u=p1p2~U`, `r~Q`, `h~H`, `QH=U`. Since `N~Q^2`, the real phase `Nh/(ru)` is smooth and order one.

The hard object becomes a semiprime-modulus family

```text
sum_{u=p1p2~U} c_u
 sum_{h~H} a_h
 sum_{r~Q} mu(r)b_r e_u(-Nh inverse(r)),
QH=U.
```

This exposes the arithmetic missing theorem more sharply than the character notation.

## T08 — Korolev primary-source audit

Read the locally cached primary TeX

`outputs/G355/sources/korolev_1610.09171.tex`

SHA-256:

`7FEC569881822E0EFC731E2875301E2553E3BF1D7E426C04BEB841D78F17A9E5`.

The source is CP1251 text and had to be decoded explicitly.

Exact relevant statements:

- Theorem 3: arbitrary modulus, `sqrt(q)(log q)^(1+2gamma)<=x<=q`, divisor-function condition, but only
  `281 x logloglog(q)/(gamma loglog(q))`;
- Theorem 5: for **prime q**, `q^(1/2+epsilon)<=x<=q`,
  `sum mu(n)e_q(a n*+bn) << x q^(-c epsilon^4)`.

At the G462 reciprocity scale `q=u=N^beta`, `x=Q=N^(1/2)`, Theorem 3 is legal on the generic coprime layer but only log-saves. Theorem 5 has the desired fixed-power form but its prime-modulus hypothesis fails because `u=p1p2` is balanced semiprime.

Coprimality check: Korolev requires `(a,q)=1`. In G462 `a=-Nh`, `q=u`. Since `p_i~P>H`, a prime `p_i` cannot divide `h`; exceptions are `p_i|N`. A fixed target has only `O(1)` such primes in the dyadic `P` interval. Freezing such a prime reduces the prime-product family to length `P`, giving after `H^{-1}` the trivial scale `QP=N^(1/2+beta/2)<N^(19/24)`, so these layers are power-small. The generic layer is therefore source-legal.

Also checked Gong--Jia arXiv:1401.4556: their arbitrary-modulus theorem includes an `x/sqrt(loglog x)` term and cannot give a fixed power here.

## T09 — Bettin--Chandee complete-h audit

Read primary transcription

`outputs/G423/sources/bc2015.txt`, SHA-256
`62F31CDB3D1B0F7585CD5A63CFCE7ABBAD8C0F6542F78D9DD55121F26B02557E`.

Used Theorem 1 literally on the reciprocity variables:

```text
A=H, M=Q, N_BC=U=QH, theta=-N_Goldbach.
```

The large-numerator factor is `O(1)` because `N_Goldbach*H/(Q*U)~1`.

Coefficient norm product is `~U` at N-power level. The two BC terms give physical exponents

```text
E1=39 beta/20
E2=2 beta - 1/16.
```

Critical pre-Poisson exponent is `beta+1/2`, so excesses are

```text
(19 beta-10)/20 > 0
beta-9/16 > 0
```

throughout `4/7<beta<7/12`. Thus even the full joint `h` BC theorem is power-worse than Route194.

## T10 — root-number powers / spectral audit

Observed that one linear Gauss factor is exactly the reciprocal Fourier kernel. Higher powers of Gauss sums can generate complete hyper-Kloosterman sums, but manufacturing `tau(chi)^2` by squaring/Cauchy simultaneously creates positive `|H_chi P1_chi P2_chi|^2` energy, whose diagonal fixed-power saturation is already certified by G450.

Fresh source-facing check included:

- Kwan--Leung, *Character sum, reciprocity, and Voronoi formula*, BLMS 57 (2025), DOI `10.1112/blms.70218`: a four-variable character-sum reciprocity used inside a Petersson/Poisson/Voronoi automorphic architecture. It is not a black-box estimate for the varying-modulus raw `epsilon_chi H_chi P1_chi P2_chi` family.
- G423's current 2025--26 complete-Kloosterman audit (Pascadi, Milićević--Qin--Wu, Blomer--Pascadi, Kerr--Shparlinski--Wu--Xi, Wright, etc.): strong bounds concern complete kernels and do not accept the incomplete reciprocal coefficient without a completion/dual-frequency family. Existing Cauchy/Parseval at that interface returns the critical wall.

No source-legal Kuznetsov attachment was found.

## T11 — final mathematical verdict before freeze

No fixed positive power was obtained.

New proved structural lemma:

```text
primitive linear Gauss/root-number orthogonality
= original reciprocal M2 kernel
+ explicit lower-modulus primitive-projector corrections.
```

Minimal stronger theorem is either:

1. Route194 near-primitive joint Gauss theorem with `Q^2 H N^-eta`; or
2. reciprocity-equivalent semiprime-modulus Möbius inverse bilinear/trilinear theorem retaining `u=p1p2`, `r`, and `h` jointly at `QH=U`.

The fixed-power prime-modulus Korolev theorem demonstrates that the desired phenomenon exists in a neighboring arithmetic geometry, but the semiprime modulus is the unresolved interface.

Goldbach remains OPEN.

Final freeze/hash/write-scope/durable-completion evidence is appended below after `RESULT.md` is frozen.


## T12 — frozen RESULT / write-scope validation

`RESULT.md` was frozen read-only at SHA-256:

`5CF953E51D31926570B17B32AECC861BD22E8548F89B6667C71885613E301392`

Pre-completion validation:

- `python outputs/G462/CHECKER.py` passed:
  - 444 primitive Gauss divisor-formula checks;
  - 5 prime full joint-moment reassembly checks;
  - Bettin--Chandee joint-h exponent identities;
  - reciprocity scale identity `QH=U`.
- `outputs/G462/` contains exactly `CHECKER.py`, `RESULT.md`, `TRACE.md`.
- `git status --short -- outputs/G462` reports only `?? outputs/G462/`.
- `git diff --check -- outputs/G462` is clean.
- `RESULT.md` is read-only.
- No Lean/lake command was used. No push was performed.

The frozen RESULT will not be edited after this point.


## T13 — durable completion

Pre-completion `child-spawn-status` returned an empty list (`[]`), so no spawn reconciliation or browser replay was required.

`child-complete` succeeded with:

- child task: `goldbach-g462-260830`;
- durable status: `completed`;
- completion ref: `sha256:5CF953E51D31926570B17B32AECC861BD22E8548F89B6667C71885613E301392`;
- generation: `0`;
- protocol revision: `1`;
- legacy state: `COMPLETED`.

`RESULT.md` remains frozen and is not edited by this completion append.
