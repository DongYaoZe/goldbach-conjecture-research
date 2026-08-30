# G186 TRACE — independent hostile determinant-family audit

Date: 2026-08-30  
Durable child task: `goldbach-g186-260830`  
Logical session: `s_dabc85c82a8af6f0f947362e`  
Active run: `r_e646d12b699fd1700a7c5a73`

## 0. Isolation, Goal mode, and binding

Started a **new** Local Shell MCP durable logical session and a Goal plan before substantive work.

Binding command, run from
`D:\Documents\tools\localshell-web-supervisor`:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g186-260830 --session-id s_dabc85c82a8af6f0f947362e
```

Binding succeeded with:

```text
goldbach-g186-260830 session=s_dabc85c82a8af6f0f947362e
```

Goal steps were: bind; read protocol/task/primary source; hostile audit; write `TRACE.md`/`RESULT.md`; hash and complete.

Hard constraints observed:

- no Lean/lake command;
- no git push/reset/rebase/clean;
- no writes to shared synthesis or other children;
- all writes confined to `outputs/G186/`;
- no sector/zero-mode main was discarded;
- Goldbach is not claimed proved.

The project protocol asks substantive work to be traceable. The child packet's stricter `outputs/G186`-only rule takes precedence over writing a shared activity log, so this file is the child-owned trace.

## 1. Project files read before the primary-source verdict

Protocol/task:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G186.md`, SHA-256 `c8a0ed4029ec94d067f864ae70b865ce4aec17ad705fab9a70bc5929ec7b6b6f`.

Required parent routes:

- Route086, `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`, SHA-256 `0d94e1659f8dac15ff571454916a800c0b46fccc340c921f2c9d831caa29d864`.
- Route088, `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`, SHA-256 `1aad200d0eb6cd86139c06f3ca44b0bb3731e89cdb2b69de58c492b7bd4ee9f6`.
- Route089, `synthesis/PARENT_ROUTE_089_BV_BC_root_bridge_to_high_high_parity.md`, SHA-256 `2362b63ac798318b0e6d64761c437e41111e69d5d93c9619b9f44b3e8bb05a9e`.
- Route090, `synthesis/PARENT_ROUTE_090_high_high_short_factor_second_moment_target.md`, SHA-256 `7a01b322984d3dd808ff9b10e51e7f050031274813b412c5ed9716b9a79f0f2b`.
- Route093, `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`, SHA-256 `128caf4a9645969dd7a3d75da0d3c511c21621f76d4bdf28b82a23435d2419e1`.
- Route094, `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`, SHA-256 `c32aa431ffd82800b717d2da38cdb952567312c65ae9a05930904ecf9c703327`.

Required earlier audits:

- G167 RESULT, SHA-256 `08b85fdca345df4623a34fb1f8c5277822b6f23ce23b4a92d480b608c5e6bf74`.
- G167 TRACE, SHA-256 `3334483c934bcedcfe2efa064bd62730ca7fe18e8e91c053dc41f90842924a61`.
- G168 RESULT, SHA-256 `1e9c7cd4af179a5a2685fa75aafed42f52fee3ac536ad3b349f38fabe040ec77`.
- G168 TRACE, SHA-256 `7c4e77d36eef9288ba017dee74b4c610682625f370a0da7c4dc5d4d9fef59e7f`.
- G169 RESULT, SHA-256 `609be6eff28b0e6ba3056bf9b2b75dba28d99ea7a5101ab34607059db59ab92a`.
- G169 TRACE, SHA-256 `e17e8ff9f99a31a2c880a308f3d1ce962773d63357f947f725a165f6b3681992`.

G180 was deliberately **not used** as a mathematical input. Its directory was only observed to exist while searching the workspace; its RESULT/TRACE were not read before or during the derivation.

## 2. Independent Chapman–Mudgal primary-source retrieval

No cached path matching `*2605.15434*` or `*Chapman*` was found in the Goldbach workspace. I therefore created `outputs/G186/` and retrieved the arXiv e-print directly into the child-owned directory:

```powershell
curl.exe -L 'https://export.arxiv.org/e-print/2605.15434' -o 'outputs\G186\chapman_mudgal_2605.15434.tar'
```

The archive contained only:

```text
00README.json
QuadraticDeterminantPaper_arXiv.tex
```

The primary TeX was extracted and read directly. Its SHA-256 was

```text
df78cfb34af096bc1a12df36918e0be4db4d901fd76668bf151b790c1af38691
```

Title/authors in source:

- Jonathan Chapman and Akshat Mudgal,
- *Counting solutions to the quadratic determinant equation*.

Primary statements checked directly:

- Theorem 1.1: unsigned full-cube determinant count, main of order `X^2`, general error `O_eps(X^(3/2+eps))`.
- Corollary 1.2: fixed-`lambda` formulation with `O(X^(3/2+eps)+X^eps|Delta|)`.
- Theorem 1.3: special target `H=X^2+Delta`, error `O_eps(X^(1+eps)+X^eps|Delta|)`.
- Corollary 1.4: `H=X^2+O(X)` gives square-root-size error.
- Proposition 1.5: explicit singular series `zeta(2)^(-1) sum_{d|H}1/d` and bounded real density.
- Lemmas 6.2–6.3: general sawtooth error treated by incomplete Kloosterman sums.
- Section 8 / Lemma 8.1: in the special `H=X^2+Delta` geometry, intervals have length `u+O(|Delta|/(dX))`, permitting completion modulo `u` and Ramanujan sums.

The paper's internal Möbius inversion was separately checked: it removes a gcd condition in the unsigned counting problem. It is not an arbitrary four-coefficient Möbius-weight theorem.

## 3. Independent Route090 lattice derivation

Fix `b,d>0`, put

```text
g=(b,d), b=g b0, d=g d0, (b0,d0)=1.
```

Necessary: `g|N`. Set `q=N/g`. Then

```text
b0 a + d0 c = q.
```

One solution `(a_*,c_*)` gives all solutions

```text
a(t)=a_*+d0 t,
c(t)=c_*-b0 t.
```

For the dyadic box `a~A,c~C,b~B,d~D`, with `AB~CD~N`, the active parameter interval has length

```text
T_g ~ min(A/d0,C/b0)
    ~ Ng/(BD)
    ~ AC*g/N.
```

For `g=1`, `T~AC/N=N^(alpha+gamma-1)`.

This reproduces G169's lattice length independently.

## 4. Determinant and Cramer derivation

Orient two distinct points by `t>s`:

```text
(a1,c1)=(a(t),c(t)),
(a2,c2)=(a(s),c(s)).
```

Then

```text
u:=a1-a2=d0(t-s)>0,
v:=c2-c1=b0(t-s)>0.
```

Define

```text
Delta=a1*c2-a2*c1.
```

Direct expansion gives

```text
Delta=(t-s)(d0*c_*+b0*a_*)
     =q(t-s)
     =(N/g)(t-s).
```

This is the exact determinant relation requested by the packet.

Solving

```text
[a1 c1] [b] = [N]
[a2 c2] [d]   [N]
```

by Cramer gives

```text
b=N(c2-c1)/Delta=Nv/Delta,
d=N(a1-a2)/Delta=Nu/Delta.
```

Thus positivity is not automatic for an arbitrary determinant solution: after orienting `Delta>0`, both `u,v` must be positive. The Route090 squared family selects precisely this anti-monotone ordering in `(a,c)`.

## 5. Exact divisibility characterization

Let

```text
k=gcd(u,v).
```

Since

```text
Delta=a1*v+c1*u,
```

one has `k|Delta`. Put

```text
q=Delta/k.
```

For an actual Route090 pair,

```text
k=t-s,
q=N/g,
```

so the decisive condition is

```text
q | N.
```

Conversely, given an oriented integer determinant quadruple with `Delta>0`, define `u,v,k,q` as above. If `q|N`, put

```text
g=N/q,
b=g(v/k),
d=g(u/k).
```

Then `b,d` are positive integers, `gcd(b,d)=g`, and the two equations with right side `N` follow exactly by Cramer. Thus, adding the dyadic requirements `b~B,d~D`, this is a necessary-and-sufficient Cramer filter for the squared Route family.

An unrestricted Chapman–Mudgal determinant surface therefore contains many points not belonging to Route090: wrong difference signs, `Delta/k` not dividing `N`, or reconstructed `b,d` outside the short-factor boxes.

For `Delta=0`, proportional rows satisfying the same positive equation with right side `N` must have proportionality factor `1`; hence they coincide. The actual `Delta=0` set is exactly the second-moment diagonal.

## 6. Multiplicity audit

Inside the actual Route090 family, an off-diagonal quadruple uniquely determines `(b,d)` by Cramer. Hence `g=(b,d)`, `k=(u,v)` and `q=N/g` are unique.

If one forgets the Cramer filter and merely sums unrestricted determinant counts over possible `q`, a quadruple can be admitted for several `q|gcd(N,Delta)`. The multiplicity is at most `tau(N)=N^o(1)`. This does not change exponent conclusions and cannot create cancellation.

## 7. Diagonal and unsigned second-moment normalization

For one gcd layer `g|N`:

- number of `(b,d)` pairs is `O(BD/g^2)`;
- lattice length is `T_g~Ng/(BD)`.

Diagonal size:

```text
(BD/g^2)*T_g ~ N/g.
```

After `g|N` summation this is `N log^O(1) N`.

Unsigned all-pairs size:

```text
(BD/g^2)*T_g^2 ~ N^2/(BD).
```

At `BD=N^(1-delta)` this is

```text
N^(1+delta+o(1)).
```

Thus diagonal order requires a relative gain of `N^delta`, equivalently essentially a full primitive lattice-length factor `T=N^delta`.

The expanded Route090 summand is

```text
mu(a1)mu(c1)mu(a2)mu(c2).
```

This four-sign structure is therefore quantitatively essential. Replacing it by absolute value returns the `N^(1+delta)` scale.

## 8. Direct Chapman–Mudgal theorem substitution

Use `H` for their determinant target and `X` for their cube radius. For Route exponents

```text
A=N^alpha, C=N^gamma,
m=max(alpha,gamma), n=min(alpha,gamma), s=m+n.
```

In the primitive `g=1` layer:

```text
# determinant displacements ~ T=N^(s-1),
X~max(A,C)=N^m.
```

Theorem 1.1's unsigned one-determinant count is `O(X^(2+eps))` after including its main. Summing determinant values gives exponent

```text
2m+s-1 = 3m+n-1.
```

To be at most `N^(1+o(1))` would require

```text
3m+n <= 2.
```

Strict high-high has `m,n>1/2`, hence `3m+n>2`. Therefore the stated unsigned theorem has **no strict-high-high box** at the Route090 target.

On the symmetric line `alpha=gamma=t`, this aggregate is `N^(4t-1)`, while the direct unsigned Route line count is already `N^(2t)`. Both exceed `N` for `t>1/2`.

## 9. Special square-boundary regime audit

For a fixed positive dyadic shell

```text
A <= a1,a2 <= 2A,
C <= c1,c2 <= 2C,
```

we have

```text
|Delta| <= 3AC.
```

The smallest common Chapman–Mudgal cube enclosing all four coordinates has radius

```text
X=2 max(A,C).
```

Therefore

```text
|Delta|/X^2 <= (3/4) min(A,C)/max(A,C) <= 3/4,
```

and hence

```text
|Delta-X^2| >= X^2/4.
```

Thus the Theorem 1.3 hypothesis window `H=X^2+O(X)` is absent on every genuine fixed positive dyadic Route090 shell. Its stated error term degenerates to `O(X^(2+eps))` here.

The proof mechanism explains the geometry: `H=X^2+Delta` makes the progression interval essentially a complete residue interval. A dyadic annulus has a positive lower cutoff and removes that full-box boundary symmetry. Translating the annulus to the origin is illegal because determinant translations introduce linear/cross terms.

## 10. Four-Möbius sign audit of the proof

Chapman–Mudgal's general error mechanism:

1. count unweighted points in an arithmetic progression;
2. separate a continuous length/main term and sawtooth errors;
3. bound the sawtooth errors by incomplete Kloosterman estimates.

Their special mechanism:

1. exploit near-square-boundary geometry;
2. complete the unweighted interval modulo the progression modulus;
3. use Ramanujan sums.

Neither is a theorem for arbitrary bounded sequences in the four determinant variables. In particular, inserting

```text
mu(a1)mu(c1)mu(a2)mu(c2)
```

does not preserve the unsigned `X^2` main/error decomposition. A Möbius-weighted complete interval is not the same Ramanujan sum appearing in Section 8.

Therefore the small error in their unsigned asymptotic cannot be used as a bound on the Route090 signed subsum. Doing so would be the exact invalid step the task packet warned against.

## 11. Counterfactual exponent calculation: what theorem would suffice

This was computed only to quantify the missing theorem, not claimed from Chapman–Mudgal.

If a new **four-Möbius-weighted Cramer-constrained** determinant theorem supplied a per-determinant bound `O(X^(3/2+eps))`, then after `T=N^(s-1)` determinant values the exponent would be

```text
(3/2)m+s-1 = (5/2)m+n-1.
```

Diagonal order would hold if

```text
(5/2)m+n < 2.
```

On the symmetric line this is `t<4/7`. Since current Route088 direct BC covers `t<17/33`, a genuinely new weighted analogue would open

```text
17/33 < t < 4/7.
```

Exact rational arithmetic was checked with Local Shell Python:

```text
BC endpoint = 17/33 = 0.515151...
hypothetical general weighted endpoint = 4/7 = 0.571428...
hypothetical special weighted endpoint = 2/3.
```

Calibration `t=13/25`:

```text
raw unsigned Route second moment exponent = 26/25,
actual CM unsigned aggregate exponent = 27/25,
hypothetical weighted CM-general-error aggregate exponent = 41/50.
```

At this point Route088's first BC exponent is

```text
3/20 + (33/20)(13/25) = 126/125 > 1,
```

so this is a genuine post-BC ghost box showing exactly what weighted theorem strength would matter.

The special `X^(1+eps)` error would formally yield symmetric `t<2/3` if an analogous weighted annular theorem existed. It does not: the actual special square-boundary regime is excluded by Section 9.

## 12. Hostile conclusion

No Chapman–Mudgal statement or directly reusable proof ingredient reaches Route090's diagonal-order second moment in a strict-high-high box.

The exact reasons are cumulative:

1. the determinant surface is a superset of the Cramer/divisibility/dyadic Route family;
2. the actual second moment has four Möbius signs and needs a full lattice-length cancellation;
3. the paper's theorems are unsigned and carry an `X^2` main;
4. the general `X^(3/2)` error cannot be detached from that unsigned main and assigned to a signed subsum;
5. the special `X` error relies on a square-boundary full-box completion unavailable on positive dyadic annuli;
6. divisor multiplicities are only `N^o(1)` bookkeeping and do not repair the missing power.

The parent-safe theorem target is therefore a sign-preserving weighted determinant/dispersion theorem, not a stronger unsigned determinant count.

Goldbach remains open.

## 13. Output/finalization ledger

`RESULT.md` was written only under `outputs/G186/`. The downloaded primary-source archive/TeX/README were temporary child-owned audit files; after their hashes and theorem statements were recorded above, all three were removed. Final directory validation therefore leaves only `TRACE.md` and `RESULT.md`.

Frozen `RESULT.md` SHA-256:

```text
4a754ec5a7e0ea12d0f011a7101da61a61b85dd1f9e708ca0240de724a1f41a0
```

Durable completion reference:

```text
sha256:4a754ec5a7e0ea12d0f011a7101da61a61b85dd1f9e708ca0240de724a1f41a0
```

`lws child-complete` returned `durable_task_status=completed`, `generation=1`, `protocol_revision=4`, and `legacy_task_state=COMPLETED`.
