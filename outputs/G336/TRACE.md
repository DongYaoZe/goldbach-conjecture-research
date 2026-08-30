# G336 TRACE — fixed-factor and averaged-factor attack after opening `kappa=mu*mu`

Date: 2026-08-30  
Durable child: `goldbach-g336-260830`  
Logical session: `s_decf26b519a27646a3891e97`  
Active run: `r_20d9aefa56a97df40290c9cf`  
Goal plan: `5a697fb3968345dda6dbf07653b89f15`

## T00 — durable session, Goal mode, binding, isolation

Started a **new** Local Shell MCP durable logical session before substantive work:

```text
session=s_decf26b519a27646a3891e97
run=r_20d9aefa56a97df40290c9cf
```

Started a five-step Goal-mode plan: bind, read, analyze, write, verify.

From

`D:\Documents\tools\localshell-web-supervisor`

bound the requested durable child with the Windows-equivalent command

```text
set PYTHONPATH=src&& python -m lws child-bind-session goldbach-g336-260830 --session-id s_decf26b519a27646a3891e97
```

which returned

```text
goldbach-g336-260830 session=s_decf26b519a27646a3891e97
```

All persistent Goldbach-workspace writes are restricted to `outputs/G336/`.  No Lean/lake command is used.  No push or destructive workspace command is used.

## T01 — governing protocol and task

Read in full:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G336.md`

The task asks whether, after

`kappa(m)=sum_{rs=m} mu(r)mu(s)`,

one can fix one factor and apply Wright's partially-fixed denominator technology, then restore the **whole varying factor family with its signs** rather than summing absolute fixed-factor bounds.  Required: exact exponent/conductor/family-count ledger, fixed Goldbach target, gcd/mode/endpoints restored, Route125 zero mode not reopened unless a contradiction is found.

No independent-duplicate embargo is stated in `tasks/G336.md`.

## T02 — current parent state read independently

Read:

- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`
- `synthesis/PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md`
- `synthesis/PARENT_ROUTE_136_wave3_live_obstruction_map.md`
- `synthesis/PARENT_ROUTE_138_prePoisson_Maynard_loglift_factorable_H5_candidate.md`
- `synthesis/PARENT_ROUTE_132_withdrawn_DRZ_v1_guardrail.md`

Current state extracted:

1. Route125 nonzero BC exponents are hostile-certified:
   `E1=7/10(alpha+beta)+1/4 max(alpha,beta)+3/20`,
   `E2=7/8(alpha+beta)+1/8 max(alpha,beta)`.
2. At `alpha=1/2`, current H5 wall is `beta=10/19`.
3. Route125 zero mode is closed; Route135 gives a complete smooth-box theorem inside the strict BC polygon.
4. H5 priority in Route136 explicitly suggests exploiting `kappa=mu*mu` before arbitrary `L2` compression.
5. DRZ arXiv:2601.00292 v1 is withdrawn and forbidden.  G336 did not import it.

## T03 — predecessor comparison source

Read G299 task/result/trace because G336 explicitly asks about the family-count loss found there:

- `tasks/G299.md`
- `outputs/G299/RESULT.md`
- `outputs/G299/TRACE.md`

G299's abstract fixed-factor ledger found fixed-`R` gains

`(-3/8,-1/2,-1/2,-13/20,-7/8) rho`

but a separate full `R`-family restoration adds `+rho`, making all five net coefficients positive.  G336 does not assume that conclusion; it rederives the same phenomenon in the exact Route125 opened-`kappa` geometry and then investigates signed restoration instead of stopping at the triangle.

Also read:

- `outputs/G273/RESULT.md`
- `outputs/G301/RESULT.md`

for the exact Route125 Poisson geometry and hostile gcd guardrails.  In particular, G301 warns that one must **not** write `kappa(gm0)=kappa(g)kappa(m0)` without coprimality.  G336 never does so.

## T04 — primary Bettin--Chandee theorem

Inspected the cached primary source

`literature/bettin_chandee_1502.00769_source`

which is a gzip-compressed TeX source.  Directly read Theorem 1, label `thm:boundTri`, equation (1.2).

The theorem bounds

`sum alpha_m beta_n nu_a e(vartheta a bar(m)/n)` with `(m,n)=1`

for arbitrary dyadic complex coefficient sequences by their `L2` norms, with conductor factor

`(1+|vartheta|A/(MN))^(1/2)`

and the two terms

`(AMN)^(7/20+eps)(M+N)^(1/4)`

and

`(AMN)^(3/8+eps)(AN+AM)^(1/8)`.

No average over a Goldbach target is present.  The phase parameter is fixed and explicit.

Primary archive SHA-256:

`2755E3FDBF4F5E12E5EC1763FB3FCFFF2BFC5D5874657E8A105FCE8BC49CBB22`.

## T05 — primary Wright theorem

Inspected the cached primary source archive

`literature/wright_2604.25177_source`

and extracted `b-c_with_fixed_R_4.tex`.  Directly read Theorem 2.1 / label `BCimprovement`.

Wright defines

`B(M,N,A;R)=sum alpha_m beta_n nu_a e(vartheta a bar(m)/(nR))`, `(m,nR)=1`,

with `R` a **fixed integer parameter**, and assumes

`M << N^2`, `R << M^C` for a large fixed `C`.

The exact bound is

`M^eps ||alpha||||beta||||nu|| (AMN)^1/2 R^1/4 (1+|vartheta|A/(MN))^1/4`

times

`N^-1/8
 +R^1/8 N^1/8 M^-1/4
 +M^1/10/(R^3/20 A^1/20 N^3/20)
 +N^3/20/(A^3/20 M^1/5)
 +N^3/8/M^1/2`.

The theorem does not average `R`.

Primary archive SHA-256:

`DC6D5309D2A5CFC87E6F5FD02D1A39855683FB15E330928E46B39E053917A3E2`.

## T06 — exact opened-`kappa` gcd algebra

Started from

`ab+rsf=N` with coefficient `mu(a)mu(r)mu(s)`.

On nonzero Möbius support, set

`g=(a,r)`, `a=g a'`, `r=g r'`,

then

`c=(a',s)`, `a'=c a1`, `s=c s1`, and `d=gc`.

Derived exactly:

- `d=(a,rs)`;
- `d|N`;
- `a1 b+r' s1 f=N/d`;
- `(a1,r's1)=1`;
- `mu(a)mu(r)mu(s)=mu(a1)mu(r')mu(s1)`.

This sign cancellation is legal because the squarefree gcd factors `g,c` occur twice.  It is not a multiplicativity claim about `kappa` itself.

An independent finite checker later verifies these identities over 50,653 squarefree triples.

## T07 — b-Poisson geometry after the split

For

`a~A`, `rs~M`, `s~S`, `r~M/S`,

after fixed `g,c`:

`a1~A/(gc)`

`r'~M/(Sg)`

`s1~S/c`

`r's1~M/(gc)`.

With native `b` length `B~N/A`, material Poisson length is

`H~(r's1)/B~AM/(gcN)`.

Nonzero phase:

`e((N/(gc)) h bar(a1)/(r's1))`.

For one exact fixed `s1`, mapped to Wright by

`A_W=H`, `M_W=A/(gc)`, `N_W=M/(Sg)`, `R_W=s1`, `vartheta=N/(gc)`.

The inverse condition `(a1,r's1)=1` is precisely Wright's `(m,nR)=1`.

## T08 — hostile conductor calculation

Computed exactly at dyadic scale:

`(|vartheta| A_W)/(M_W N_W)=S/c=s1`.

Thus Wright's `R_W^(1/4)` and conductor factor together cost `s1^(1/2)`.  This factor was included before deriving any `S` gain.

The independent symbolic checker confirms the conductor identity exactly in monomial exponent arithmetic.

## T09 — complete fixed-factor Wright monomials

Restored Poisson prefactor `H^-1`, coefficient norms `H^1/2`, `(A/(gc))^1/2`, `(M/(Sg))^1/2`, the common Wright factor, the fixed `R`, the conductor, and each of Wright's five bracket terms.

Obtained:

1. `A M^(7/8) S^(-3/8) g^(-15/8)c^(-3/2)`
2. `A^(3/4) M^(9/8) S^(-1/2) g^(-15/8)c^(-11/8)`
3. `N^(1/20) A^(21/20) M^(4/5) S^(-1/2) g^(-19/10)c^(-7/5)`
4. `N^(3/20) A^(13/20) M S^(-13/20) g^(-9/5)c^(-23/20)`
5. `A^(1/2) M^(11/8) S^(-7/8) g^(-15/8)c^(-1)`

up to `N^o(1)`/fixed logarithmic factors.

Every gcd power is nonpositive with summable divisor aggregation; primitive `g=c=1` is power-worst.

In exponents `(alpha,beta,sigma)` these become:

`F1=alpha+7beta/8-3sigma/8`

`F2=3alpha/4+9beta/8-sigma/2`

`F3=1/20+21alpha/20+4beta/5-sigma/2`

`F4=3/20+13alpha/20+beta-13sigma/20`

`F5=alpha/2+11beta/8-7sigma/8`.

## T10 — exact wall arithmetic

At `alpha=1/2`, `beta=10/19`, `sigma=0`, computed exactly:

`F=(73/76,147/152,757/760,761/760,37/38)`.

Only term 4 fails, by `1/760`.

If one exact factor could be used for free, term 4 crosses when

`sigma>1/494`.

The fixed-cell Wright hypothesis `alpha<2(beta-sigma)` remains safely valid at this tiny `sigma`.

At `sigma=0`, the first wall of this Wright orientation is `beta=21/40`, still slightly below the certified BC wall `10/19`.

## T11 — blind full fixed-factor restoration

Applying Wright to each exact `s1` removes its Möbius sign.  There are `O(S/c)` such exact values in a dyadic factor interval.

Adding the family count changes the five `sigma` coefficients to

`(5/8,1/2,1/2,7/20,1/8)`.

Every coefficient is positive.  Therefore the growing factor hurts after separate fixed-factor theorem applications.

This reproduces G299's no-go, but is only the baseline because G336 is required to keep the full signs if possible.

## T12 — exact signed restoration before theorem

Instead of bounding each fixed `s1`, recombined `r',s1` into their product `q=r's1` while keeping signs:

`kappa_{g,c;R,S}(q)=sum_{r's1=q} mu(r')mu(s1) omega(r',s1)`.

All dyadic/factorization restrictions independent of `a1` are included in `omega`; the remaining inverse condition is `(a1,q)=1`.

The phase is now

`e((N/(gc))h bar(a1)/q)`.

Pointwise `|kappa_{...}(q)|<=tau(q)`, hence the ordinary divisor-square moment gives

`||kappa_{...}||_2 << (M/(gc))^1/2 log^C N`.

This is a legal arbitrary coefficient for Bettin--Chandee.

Crucial result: the exact `s1` fixed factor is now gone.  Wright can only be used with `R=1`; equivalently one applies the original BC theorem.  Thus exact signed restoration avoids the raw family cardinality but collapses back to Route125's current theorem interface and current polygon.

No published theorem checked here simultaneously keeps a varying `s` and the fixed-`R` gain.

## T13 — primary Deng source and direct signed-s test

To test whether one can use the `mu(s)` signs without recombining, independently checked Peiming Deng, *On Kloosterman Sums with Oscillating Coefficients*, Canadian Mathematical Bulletin 42 (1999), pp. 285--290, DOI `10.4153/CMB-1999-034-8`.

The primary Cambridge PDF theorem on p. 285 states, uniformly for positive `(u,q)=1` and `q<=X/log^(3/4)X`, the Möbius reciprocal bound

`sum_{n<=X,(n,q)=1} mu(n)e(u bar(n)/q)
 << X tau(q)(q^-1/2 log^(5/2)X + q^1/5 X^-1/5 log^(13/5)X)`.

The web primary PDF page was visually checked.  Cached PDF SHA-256:

`190E399B5F840B1E2E17BF7FA0FBFDAFFF5AE8EEA1034C56E8A02F0AD0C4026B`.

In primitive `d=1`, reciprocity gives

`e(Nh bar(a)/(rs))=e(-Nh overline(rs)/a)e(Nh/(ars))`.

For fixed `a,r,h`, `overline(rs)=bar(r)bar(s) mod a`, so the `s` sum is a Deng-type Möbius reciprocal sum in the primitive-numerator layer `(Nh,a)=1`.  The second reciprocity phase has `O(1)` material conductor and is handled by partial summation.

Restoring `a,r,h` and the Poisson normalization gives the optimistic primitive bounds

`D1 << M A^(1/2) N^o(1)`

`D2 << M A^(6/5) S^(-1/5) N^o(1)`.

At `alpha=1/2`, optimizing over `sigma<=beta` yields exponent

`3/5+4beta/5` for the second term.  At `beta=10/19`, this is exactly `97/95>1`.

Hence even the clean primitive Deng sector does not provide an H5 escape.  Balanced factor cells below the modulus-range threshold are even less accessible.  Nonprimitive layers would require extra gcd repairs and do not remove this primitive obstruction.

## T14 — sharp missing-theorem threshold

Modeled a genuinely new theorem which would average the varying denominator factor `s` **inside** the same Wright-type reciprocal estimate.

If the complete `S` family cost were only `S^(1/2)` relative to the fixed-`s` bounds, then at the BC wall term 4 becomes

`N^(761/760) S^(-3/20)`.

This is power-saving exactly once

`sigma>1/114`.

Other Wright terms retain positive margin at that threshold, and individual Wright length hypotheses remain valid.

Thus a concrete reusable target is a fixed-target four-linear reciprocal theorem

`sum_{h,a,r,s} eta_h alpha_a rho_r sigma_s e(Theta h bar(a)/(rs))`

which retains partially-fixed-denominator gains while charging no more than square-root size for the signed variable `s` family.

Published BC/Wright/Deng do not supply this interface.

## T15 — zero mode, endpoints, symmetry, target

- Route125 zero mode is not reopened.  Restoring all factor boxes exactly gives `sum_{rs=m}mu(r)mu(s)=kappa(m)`, so `h=0` returns to hostile-certified Route135.
- Smooth large-frequency tail remains already negligible.
- Opening costs only logarithmically many dyadic `(R,S)` boxes.
- Fixing `r` rather than `s` is symmetric.
- Constant/subpower factors are exponent-inert and cannot cross a fixed-power wall.
- All theorems are applied for the same fixed even Goldbach `N`; no target averaging occurs.

## T16 — independent checker

Created only under the owned directory:

- `outputs/G336/check.py`
- `outputs/G336/check.txt`

The checker independently verifies:

1. exact two-stage gcd/sign algebra;
2. conductor identity;
3. all five Wright monomials in rational exponent arithmetic;
4. full fixed-factor family `sigma` losses;
5. `21/40 < 10/19` wall comparison;
6. thresholds `1/494` and `1/114`;
7. optimistic Deng exponent `97/95` at the BC wall;
8. exact finite restricted-convolution recombination.

Final output:

```text
G336 exact gcd/sign decomposition: PASS (50653 squarefree triples)
Wright conductor identity theta*H/(X*Rr)=s1: PASS
Wright five-term fixed-s ledger: PASS
Full fixed-s family restoration adds sigma coefficients: [Fraction(5, 8), Fraction(1, 2), Fraction(1, 2), Fraction(7, 20), Fraction(1, 8)]
At alpha=1/2, fixed-s Wright R=1 wall = 21/40 < BC wall 10/19: PASS
At BC wall, free fixed-s repair threshold sigma=1/494; hypothetical L2-family threshold sigma=1/114: PASS
Optimistic direct Deng signed-s exponent at BC wall = 97/95 > 1: PASS
Restricted signed convolution recombination: PASS (1500 cells)
```

## T17 — source fingerprints

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
B7D17CAB61AADBEF4BDA1C17D7F9994FBB836D7A17ED7E4DE99D9F989E0480AF  tasks/G336.md
353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085  Route125
024CD34B8D0C0BFFA2161C9D5B1D18CC1AE04AE22444FE38C212A4CFDD38C153  Route135
0579F15EA07F8C6AF1BA8FA8795E763C97BAA0D95D02F37F04F6FFFAF19A501C  Route136
500F1C78AFE7E50B626CF43364F5996CAC2C0DA1D51BDCA1CAB81542D2D91842  Route138
C1A08A7865ADE239E7B3B8B8F1183B03B52867EC652E43E958BBED54A69303E0  tasks/G299.md
5C32F27AFC23626BF4967BF447927353F77FCFFB1B0796C5F771578F2735D6F7  outputs/G299/RESULT.md
897298A54D727CE3DE4B2448AC4F90A8EF05B98FFF77950B67088A05452B6626  outputs/G299/TRACE.md
6E47C34A14127C43A3F0D023108880EB133B7A29092229742CA9F9821A011E61  outputs/G273/RESULT.md
9D20F4E3550A07E80935E69CA3E9297D5682AF11F75D412013BAA5F0BE1210AF  outputs/G301/RESULT.md
DC6D5309D2A5CFC87E6F5FD02D1A39855683FB15E330928E46B39E053917A3E2  Wright primary source archive
2755E3FDBF4F5E12E5EC1763FB3FCFFF2BFC5D5874657E8A105FCE8BC49CBB22  Bettin--Chandee primary source archive
190E399B5F840B1E2E17BF7FA0FBFDAFFF5AE8EEA1034C56E8A02F0AD0C4026B  Deng primary PDF
```

## T18 — pre-freeze state

At this stage the only G336-owned persistent files are

- `outputs/G336/RESULT.md`
- `outputs/G336/TRACE.md`
- `outputs/G336/check.py`
- `outputs/G336/check.txt`

The final RESULT hash, UTF-8 validation, scope/status check, secret scan, durable child completion, and Goal/session closure are appended below after `RESULT.md` is frozen.

## T19 — frozen RESULT and local verification

`RESULT.md` was frozen before hashing.  Final SHA-256:

```text
1A8C01C99266F50037F2DEC9D3914B3AA082434E593637710AA53460353CCB82
```

Final checker rerun: PASS.

Owned-file inventory is exactly:

```text
RESULT.md
TRACE.md
check.py
check.txt
```

UTF-8 validation passed for all four files, with no U+FFFD replacement characters and no detected tab/trailing-space issues.  `secret_scan` on `outputs/G336/*` returned no findings.

Scoped Git status is only:

```text
?? outputs/G336/
```

`git diff --check -- outputs/G336` reported no tracked-file whitespace errors.  No shared project source/synthesis/predecessor file was modified by G336.

`RESULT.md` will not be modified after the hash above.

## T20 — durable child completion

The official LWS completion command accepted the frozen hash on the first attempt:

```text
child_task_id: goldbach-g336-260830
durable_task_status: completed
completion_ref: outputs/G336/RESULT.md#sha256=1A8C01C99266F50037F2DEC9D3914B3AA082434E593637710AA53460353CCB82
generation: 0
protocol_revision: 1
legacy_task_state: COMPLETED
```

No stale spawn reconciliation or prompt replay was needed.  No browser mutation was performed by G336 during completion.
