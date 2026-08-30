# G396 TRACE — one-medium-prime plus short residual H5 attack

Date: 2026-08-30  
Durable child: `goldbach-g396-260830`  
Logical session: `s_b87b6eee3f4ac7faf181e604`

## Protocol / scope

- Read `tasks/G396.md` and `00_RESEARCH_PROTOCOL.md` first.
- Bound fresh Goal session to `goldbach-g396-260830`.
- Writes restricted to `outputs/G396`.
- No Lean/lake. No push.
- G396 packet did not impose a sibling-blind duplicate fence.
- Fixed even `N` retained throughout; no target averaging substituted.

## Source reconstruction

Read current parent geometry:

- Route150 exact peeled-prime map;
- Route152 integrated Route148 partition;
- Route153 certified direct FS Lemma-2.4 component;
- Route154 theorem-good selector candidate;
- Route155 wave-7 live obstruction map.

Primary sources independently inspected:

1. Fouvry–Shparlinski 2011 cached primary text:
   - Lemma 2.3 p.294;
   - Lemma 2.4 p.295;
   - Corollary 2.6 pp.295–296;
   - Lemma 2.7 p.296;
   - Theorem 3.3 p.301 and proof pp.302–303.
2. Baker 2012 primary text, Theorem 2 p.352.
3. Maynard primary `Uniform.tex`, exact Siegel–Walfisz definition and `prpstn:Zhang` factorable physical-modulus proposition.
4. Bettin–Chandee primary Theorem 1 `thm:boundTri`.

Relevant project evidence read only after reconstructing the theorem interfaces:

- G381 exact bounded-variation/Abel Route153 weight interface;
- G385 exact good-prime selector algebra;
- G364/G365 generic joint-character, reciprocity and large-sieve no-go ledgers;
- G366/G379 prior FS/Vaughan uses of Lemma 2.7 (neither used the direct unbalanced G396 orientation);
- G386/G387 selector/factorization obstruction context.

## Geometry reconstruction

For `15/28<beta<13/24` set

- `a=3beta-3/2`,
- `b=3/2-2beta`,
- `c=12beta-6`.

One-medium survivor: `u=pr`, `p=N^tau`, `b<=tau<=c`, `r=N^(beta-tau)<=N^a`.

Immediate structural audit: `P+(r)<=N^a` is automatic from `r<=N^a`; it does not force `r` composite or highly factorable.

## New attachment found

FS Lemma 2.7 permits arbitrary bounded inner coefficients and gives pointwise

`S_q << L M^(1/2) + q^(1/4)L^(1/2)M` up to `q^eps`.

Take outer `L=P` and inner `M=R`, keep complete signed `kappa(r)`/selector support in the inner coefficient. Sum `q~Q`, `Q=N^1/2`:

`Q P R^(1/2) + Q^(5/4) P^(1/2) R`.

After the standard Route125 material-frequency / Poisson-prefactor cancellation, exponents are

- `E1=1/2+beta/2+tau/2`,
- `E2=5/8+beta-tau/2`.

Hence window:

`2beta-3/4 < tau < 1-beta`.

Exact comparison:

- medium lower `b` exceeds `2beta-3/4` because `9/4-4beta>0` in this range;
- medium upper `c` is below `1-beta` iff `beta<7/13`.

This produces the new breakpoint `7/13`.

## Selector reconstruction

Reran the G385 algebra with a new deterministic good set consisting of the Lemma-2.7-good medium cells. The exact partition

`lambda_p(u)=1_G(p)/Omega_G(u)` on the good branch, fallback `1/omega(u)` otherwise,

satisfies `sum lambda=1` and `kappa(u)=-2 sum lambda_p(u) kappa(u/p)` on squarefree support.

In the one-medium anatomy there is at most one medium prime. If that prime is in the new good set, its residual has no good medium factor, so `Omega_G(r)=0` and `lambda_p(pr)=1`. All tiny bad tags get zero weight. Thus the new tagged bound transfers to the whole one-medium fiber in the covered region.

## Nonprimitive descent audit

Let `D=(Kj,q)=N^lambda`, `q'=q/D`.

- If `lambda<=1/2-tau`, both `P,R<=q'`; direct Lemma 2.7 applies to q' and gives exponent changes `-lambda`, `-5lambda/4`.
- If `lambda>1/2-tau`, trivial descended family is `(Q/D)PR` with exponent `1/2-lambda+beta`. Since the new window has `tau<1-beta`, `lambda>1/2-tau>beta-1/2`, hence exponent `<1`.
- Divisor family `D|Kj` costs `N^o(1)` after material-j averaging.

Conclusion: no descent gap in the new G396 window.

## Alternative mechanism audit

- Baker Theorem 2 after absolute residual restoration: second term saves iff `tau>c`; no medium interior.
- FS Theorem 3.3 prime-only black box is weaker.
- Reverse Lemma-2.7 orientation requires `tau<3/4-beta`, incompatible with medium `tau>=b`.
- Maynard factorization is of the physical progression modulus; factors of residual r do not satisfy that interface. Reciprocity does not create a Maynard product progression modulo pr.
- Reciprocity-to-Deng has signed q length `N^1/2` but reciprocal modulus `pr=N^beta>N^1/2`, wrong length direction.
- Generic character/Cauchy/large-sieve remains exponent `3/4+beta/2>1`.
- Second residual factor selector has no forced factor to select: r may be prime.

## Remaining theorem target

For `7/13<beta<13/24`, remaining:

`1-beta <= tau <= c`, `rho=beta-tau` in `[6-11beta, 2beta-1]`.

Baker first term is already saving there; only Baker second term is critical. If it gains `R^{-sigma}`, need

`sigma > (c-tau)/(12(beta-tau))`.

Worst at `tau=1-beta`:

`sigma_*(beta)=(13beta-7)/(12(2beta-1))`, increasing from 0 to limiting `1/24`.

Thus `R^{-1/24-epsilon}` on Baker's second term suffices uniformly.

## Reproducibility

`checker.py` is written to verify:

- all rational endpoint/crossover identities;
- Lemma-2.7 exponent equivalences;
- full-medium condition `beta<7/13`;
- remaining residual interval;
- reverse-orientation failure;
- Baker second-term threshold `c` and first-term saving on the new residual collar;
- `sigma_*` formula and `1/24` endpoint;
- descent inequalities;
- finite exact selector identity samples.

Freeze/hash/scope checkpoints are appended below after validation.

## Pre-freeze checker checkpoint

`python outputs/G396/checker.py` passed after correcting a test-only sample-point label around `beta=7/13`. The correction changed only checker sample points; RESULT formulas were unchanged. Final checker output:

- `G396 checker: PASS`
- full-medium breakpoint `beta=7/13`;
- direct Lemma-2.7 window `2beta-3/4 < tau < 1-beta`;
- remaining collar `1-beta <= tau <= 12beta-6`;
- uniform residual target `R^(-1/24-eps)`.

Pre-freeze text scan found all expected sections and no encoding replacement characters.

## Freeze checkpoint

- `RESULT.md` finalized and set read-only.
- SHA-256: `06db11e147fcc3e209399543280a0e1e680f93b0dac29d09723da25abffcd8e8`.
- Sidecar: `RESULT.sha256`.
- RESULT was not modified after this checkpoint.

## Final scope-validation checkpoint

Scope validation PASS:

- exact owned files: `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `checker.py`;
- no subdirectories;
- recomputed RESULT SHA-256 matches sidecar: `06db11e147fcc3e209399543280a0e1e680f93b0dac29d09723da25abffcd8e8`;
- RESULT read-only attribute verified;
- exact checker rerun PASS;
- scoped git status contains only `?? outputs/G396/`.
