# G435 TRACE — blind hostile replay of reopened Baker later-U1 upper candidate

Date: 2026-08-30
Durable child: `goldbach-g435-260830`
Logical session: `s_704a228a5e6877650a972d08`
Run: `r_85317cd3c310efde6c6624e0`

## 0. Protocol / write discipline

Task: blind hostile duplicate of G428 / Route180.

Hard rule observed: before freezing `PROVISIONAL.md`, do not read `outputs/G428/*` or Route180.

All project writes are confined to `outputs/G435`.

No Lean/lake. No push. No destructive workspace operation. Fixed even Goldbach target remains adversarial; no target averaging is introduced.

Durable session was started in Goal mode and bound successfully:

`goldbach-g435-260830 session=s_704a228a5e6877650a972d08`.

## 1. Blind-phase sources

Read before provisional freeze:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G435.md`, SHA-256 `ede82a3953325ce70509184c9523f6790886e8ce9ef1b881f1f9471abf3398af`;
- Route173, SHA-256 `efc84aee443c92f96350235221ea61a8975b6a7d2118f3ad29577d3a72c669e4`;
- Route175, SHA-256 `e4ed9acf6b2355444889157f7f4c0232aa3b16080db046014926afd7b5c58303`;
- Route125, SHA-256 `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`;
- G381 RESULT, SHA-256 `c763b78f0b62417a76e487c764120defce6be0f4d2174adeb76d75fb55ed0af9`;
- G404 RESULT, SHA-256 `e98baa3c356c1f12d04ddee55d85791d1093c6ad2d0dcae4e1ed76daa24364e0`;
- G405 RESULT, SHA-256 `6d97e59f48637a6479c250d27efaa7d4f1a3fcb05c8d910081a03321ccd3877f`;
- Baker primary extracted text, SHA-256 `a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`;
- Fouvry--Shparlinski primary extracted text, SHA-256 `4f95dcf7284f77c7a7b933b9520500f1d08e3d661b300b6f1ed8dd03eea6d578`.

No G428/Route180 content was read in this phase.

## 2. Primary Baker source audit

Baker 2012 Section 3 explicitly assumes `Q^(1/2)<=x<=2Q` for Theorem 2, so black-box extrapolation is disallowed.

Source facts rechecked:

- equations (2.24)--(2.25), pp.361--362: HB Type I / Type II;
- Lemma 9 p.363: bilinear reciprocal estimate requiring the two theorem lengths at most q;
- Lemma 10 p.363: averaged reciprocal fourth energy;
- proof pp.363--364: Type-I Case 1 threshold `N>Q^(2/5)x^(1/5)` and Case 2 below it.

From Baker Lemmas 9--10 + Hölder, independently rederived the four-term two-variable estimate

`Q^(9/8)(UV)^(3/4) + Q U^(3/4)V + Q U V^(3/4) + Q^(7/8)UV`.

## 3. Blind Type-II derivation

Set `Q=N^(1/2)`, `P=N^tau`, `R=N^(beta-tau)`.

For HB Type II, with `p=mn`, set `N0=N^eta`, `tau/2<=eta<=2tau/3`, and absorb the complete signed residual into the shorter factor:

`u=rm`, `U=R M0=N^(beta-eta)`, `V=N0=N^eta`, `UV=N^beta`.

The merged coefficient remains divisor-bounded because `|kappa(r)|<=tau(r)` and the HB coefficients are divisor-bounded after certified smooth separation.

Exact exponents recovered:

- `E_A=9/16+3beta/4`;
- `E_B=1/2+3beta/4+eta/4`;
- `E_C=1/2+beta-eta/4`;
- `E_D=7/16+beta`.

Worst HB endpoints yield:

- upper line `tau<3-9beta/2`;
- companion lower line `tau>8beta-4`;
- beta ceilings `7/12` and `9/16` from A/D.

Literal theorem lengths:

- `V<=N^(2tau/3)<Q`;
- `U<=N^(beta-tau/2)<Q` once the final Type-I lower line is imposed.

Thus `P>Q` is not itself a Lemma-9 problem.

## 4. Blind Type-I hostile audit

Primary FS 2011 Lemma 2.1 was located at printed p.292. Its incomplete reciprocal bound contains both complete-period and square-root-remainder pieces.

The final claimed cells have Type-I long factor at least `P^(2/3)`. Case 2 could be nonempty only if

`P^(2/3)<=Q^(2/5)P^(1/5)`, equivalently `tau<=3/7`.

The candidate lower line starts above `11/24>3/7`. Therefore every claimed cell is Type-I Case 1. This is the strongest literal Case-1/Case-2 conclusion.

Case 1 gives the critical term `Q^(11/10)P^(4/5)` after the threshold substitution. Restoring residual absolutely gives exponent

`11/20+beta-tau/5`, hence

`tau>5beta-9/4`.

Hidden `P<=2Q` point: Baker suppresses the complete-period part into `q^(1/2)`. On G435 cells, `P<=N^(21/38)=Q^(21/19)<<Q^(3/2)`, so even a Type-I interval as long as P has `P/Q<<Q^(1/2)`; the same `q^(1/2+o(1))` simplification remains valid locally. Carrying it explicitly would add only `PR=N^beta`.

## 5. Blind exact window / geometry

Critical lines:

`L_B=5beta-9/4`, `U_B=3-9beta/2`.

The Type-I line dominates the Type-II companion lower line on beta<7/12.

Nonempty interval condition `L_B<U_B` gives exactly

`beta<21/38`.

At beta=21/38 both meet at tau=39/76.

Route175 upper collar lower edge `h=1-beta` satisfies `L_B=h` exactly at beta=13/24.

First-band physical top `d=6beta-11/4` satisfies `U_B=d` exactly at beta=23/42.

Thus the blind deletion map derived was:

- `13/24<beta<23/42`: `L_B<tau<=d`;
- at `beta=23/42`: `L_B<tau<d` only;
- `23/42<beta<11/20`: `L_B<tau<U_B`;
- `11/20<beta<21/38`: `L_B<tau<U_B` inside `[h,beta]`.

Equality collars remain open.

## 6. Blind restoration checks

Selector: Route175/G405 unique-U1-upper-prime selector is weight one on the genuine selected prime, so no tag multiplicity is restored before HB extension.

Smooth weights: certified Route125/G381 tensor/bounded-variation interface leaves the residual/HB merged coefficient divisor-bounded.

Frequency: Route125 material length `H=N^(beta-1/2+o(1))`; Poisson prefactor `H^-1`; restoring material frequencies through `HN^eta` costs only `N^eta`; tail arbitrary-power small.

Prime powers: trivial error `Q R P^(1/2)` has exponent `1/2+beta-tau/2<=3beta/2<1`.

Numerator descent: on source-good `q'` layers Baker powers improve; when `q'<max(U,V)`, the forced descent exceeds `beta-1/2` and trivial `(Q/D)PR` is `o(N)`.

Fixed N remains pointwise.

## 7. Blind provisional freeze

`PROVISIONAL.md` was created and frozen before any G428/Route180 read.

Frozen SHA-256:

`f45062eab3430908e0a68100417f3b5e0ffc56b3184e3a17d3eeaa2bd4d3a236`.

This file is not modified after the blind freeze.

## 8. Post-freeze comparison

Only after the above freeze, read:

- G428 RESULT SHA-256 `bca6c8fc7ea84cc7dfd562dcf7e2ae41721b45124919e2ec4b6c235724e01502`;
- G428 TRACE SHA-256 `5dc8d70eadfdd4ab8b27e23e08e126c3bf924f4b66fdebb6bcb6d1a9a8aaceec`;
- Route180 SHA-256 `c24df704db236f26efd523b677c5f3b4eb99edd20cb2d34f211f98c63fe4028c`.

Agreement:

- exact raw Baker window identical;
- beta ceiling `21/38` identical;
- Route175 crossover `23/42` identical;
- Type-II four-term exponents identical;
- selector/frequency/prime-power/descent map agrees;
- residual-free `r=1` remains outside the new window.

Source-interface strengthening from G435:

G428/Route180 says Type-I Case 1 does not require the global `P<=2Q` theorem range. G435 makes the exact local reason explicit: the primary FS Lemma-2.1 complete-period term remains below the square-root remainder because `P<<Q^(3/2)` on the claimed cells. The statement is valid locally, but should not be read as an unrestricted extension to arbitrary `P/Q`.

Also, G435 proves every claimed cell is Case 1 using `tau>11/24>3/7`; it is unnecessary to discuss Case 2 further inside the final deletion.

Neither clarification changes a boundary.

## 9. Algebraic guardrail

An ephemeral exact-rational checker (not written into the project) verified:

- `L_B(13/24)=h(13/24)=11/24`;
- `U_B(23/42)=d(23/42)=15/28`;
- `L_B(11/20)=1/2`;
- `L_B(21/38)=U_B(21/38)=39/76`;
- lower-line dominance over Type-I Case-2 / Type-II companion / length conditions on representative exact rational points.

The checker is algebra only; theorem validity comes from the cited primary-source interfaces.

## 10. Final classification

**PASS.**

Route180's candidate component extension is independently hostile-certified with the local Case-1 source clarification above.

Goldbach remains OPEN.

## 11. Finalization record

Final artifact set contains exactly:

- `PROVISIONAL.md`;
- `RESULT.md`;
- `TRACE.md`.

Frozen hashes before durable completion:

- `PROVISIONAL.md`: `f45062eab3430908e0a68100417f3b5e0ffc56b3184e3a17d3eeaa2bd4d3a236`;
- `RESULT.md`: `5428a860cdfefbf1c007c4a02f3022468d5134ebea9620fc38b74fe12dcb17b0`.

`PROVISIONAL.md` remained byte-identical after the post-freeze G428/Route180 comparison.

`child-spawn-status goldbach-g435-260830 --json` returned an empty spawn list, so no unresolved browser transaction blocked completion.

Durable completion succeeded with exact completion ref:

`sha256:5428a860cdfefbf1c007c4a02f3022468d5134ebea9620fc38b74fe12dcb17b0`.

LWS returned:

- durable task status: `completed`;
- legacy state: `COMPLETED`;
- generation: `0`;
- protocol revision: `1`.

`RESULT.md` was not edited after hashing. No Lean/lake. No push.
