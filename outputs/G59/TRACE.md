# G59 TRACE — bilinear Kloosterman audit of the surviving j=2 cell

Task: `goldbach-g59-260829`
Durable logical session: `s_2c81a3a9908cccce560df2b9`
Active run: `r_243b916a9de19a28119700c1`

## 2026-08-29 — setup and scope

- Started a NEW durable Local Shell logical session in Goal mode and bound it with
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g59-260829 --session-id s_2c81a3a9908cccce560df2b9`.
- Read `00_RESEARCH_PROTOCOL.md`, `tasks/G59.md`, Routes 006/019/020/021/022/025/032/033/036/037, and G51/G52/G55/G56 results plus the available G58 audit material.
- Isolation obeyed: substantive writes are confined to `outputs/G59`.
- No Lean/lake. No push.

## Parent state reconstructed

The surviving four-effective-factor / j=2 model is

\[
 m_1,m_2\asymp x^{1/5},\qquad n_1,n_2\asymp x^{3/10},\qquad q=pr,\quad p,r\asymp x^{1/4}.
\]

G58's all-gap counting gives, after restoring the two logarithmic losses relevant to Route006,
\[
 O\bigl(x(\log x)^{-8/5+o(1)}\bigr),
\]
where the signed scalar target requires `o(x/log^2 x)`: a missing `log^(2/5)` remains. Medium-prime extraction is already handled by Route033; G59 concerns the all-gap residue.

## Exact Lichtman MainProp audit

From the primary source `literature/lichtman_2309.08522_source.tar`, member `primesAPGold2.tex`, Proposition `proposition:MainProp` (source lines ~1176–1193), with `N=x^nu`, `Q_i=x^{u_i}`, Goldbach residue `a\asymp x`, and Lichtman's `theta=7/32`, the zero-slack exponent conditions are

- A: `u1 < nu` (source has `Q1 < N/x^eps`),
- B: `2 nu + u2 + 2 u3 < 1`,
- C: `theta + nu + u1 + 5 u2 + 2 u3 < 2`,
- D: `2 theta (nu+u3-u2) + nu+u1+5u2+2u3 < 2`.

For `p,r~x^(1/4)`:

1. `(u1,u2,u3)=(1/4,1/4,0)`:
   - A gives `nu>1/4`;
   - B gives `nu<3/8`;
   - C gives `nu<1/2-theta=9/32`;
   - D gives `nu<39/92`, hence is not limiting.
   Therefore the zero-slack closure is `[1/4,9/32]`, and with source epsilon it is an open shrunken interval. The lower endpoint is **Q1<N**, while the upper endpoint is **finite-place `a^theta`**, not the exceptional spectrum.

2. `(1/4,0,1/4)`:
   - A gives `nu>1/4`;
   - B gives `nu<1/4`.
   Zero slack meets only at `nu=1/4`; source epsilon makes the slot assignment impossible. This failure is entirely non-spectral.

3. `(0,1/4,1/4)`:
   - A only requires `nu>0` (source epsilon: `nu>eps`);
   - B gives `nu<1/8`;
   - C gives `nu<1/4-theta=1/32`;
   - D gives the looser `nu<4/23`.
   Thus the zero-slack closure is `[0,1/32]`, with upper endpoint again imposed by finite-place `a^theta`.

Consequences for the j=2 factor sizes:

- `nu=1/5`: every slot assignment fails before any useful new theorem can make it legal. In the only slot assignment whose C-bound would otherwise be interesting `(Q1,Q2)`, A fails because `x^(1/4) > x^(1/5)`. `(Q2,Q3)` already fails B.
- `nu=3/10`: `(Q1,Q2)` passes A and B, and D is also slack, but fails C by `3/10-9/32=3/160`; this is the clean candidate where bypassing the finite-place loss would matter. The other assignments fail B.

## Finite-place `a^theta` versus exceptional-spectrum theta: source-level separation

Lichtman's primary TeX explicitly separates the two mechanisms.

- Around source lines 367–376, Kuznetsov produces sums `sum_n a_n rho_{j,1/s}(a n)`. Lichtman says the approximate factorization of this Fourier coefficient leads to `rho(...a) << a^theta`; the footnote explicitly states that this `a^theta` comes from bounding **Hecke eigenvalues at the finite places**.
- Lemma `lem:ABLfactor` (~2354–2368) contains the factor `(a n'')^(theta/2)` and says this is the only place the Ramanujan–Petersson exponent is needed in that factorization step (ABL uses the doubled normalization).
- Separately, the exceptional-spectrum large sieve is discussed around ~376–383, and Theorems DI10/DI11/DI12 have a distinct exceptional contribution containing `(CS sqrt(R))^(2 theta)` (or its general-level analogue).
- In the DI11 proof the ABL factorization is applied **before** the Maass regular/exceptional split. Thus the finite-place `(a n'')^(theta/2)` is not an exceptional-spectrum artifact.
- In the well-factorable lemma, after all norms are restored, source line ~1143 gives schematically
  `J^2 << x^eps [ a^theta xY + C B Z (C/Z)^(2theta) ] Z(HS)^2 F`.
  The first bracket term is the finite-place residue loss; the second is the exceptional-spectrum loss. They become MainProp conditions C and D respectively.

Therefore replacing only the exceptional-spectrum large sieve (including by Blomer–Pascadi 2026) can improve/remove D but leaves A, B and C unchanged. Hence it does **not** admit `nu=1/5` or `nu=3/10` for balanced semiprime moduli.

## New primary sources checked

### Pascadi, arXiv:2511.08445v2 (21 Jun 2026)

Read the v2 arXiv HTML primary source.

- Theorem 1.2 / Theorem 7.1: fixed modulus `c`, bilinear sum `sum_m sum_n alpha_m beta_n S(a m,n;c)` with `a` a unit modulo `c`; for `c=dd'e`, `d'|d`, `(d,e)=1`, largest `f` with `f^2|cd`, the factor-sensitive bound is
  `||alpha||||beta|| c^(1+o(1)) ( d M^3 N/c^3 + f M^2/c^2 + f/d^2 )^(1/6)` (after ordering `N<=M`).
- If `c/d` is squarefree and `d~sqrt(c)`, the advertised same-size saving is `c^(-1/12)`; in particular for `c=pq`, `p~q`.
- Corollary 7.9 is an average over moduli `c~C` **divisible by one fixed q**. It is not an arbitrary average over a moving family of original semiprime moduli.

### Blomer–Pascadi, arXiv:2607.24311v1 (27 Jul 2026)

Read the arXiv HTML primary source.

- Theorem 1.1 is again a fixed-modulus bilinear Kloosterman theorem. At equal length `N=sqrt(c)` it gives a `c^(-1/32+o(1))` saving.
- Theorem 5.5 gives the general unequal-length fixed-modulus function `H(M,N,c)`; Theorem 5.7 supplies another unbalanced estimate.
- Theorem 1.6 is an exceptional-Maass large-sieve improvement. By the source-level separation above, that result addresses the exceptional-spectrum side and does not delete the finite-place ABL `a^theta` factor.

## Exact pre-`a^theta` insertion point in Lichtman

In Lemma `lemma:Factorable`, after dispersion/reciprocity and Cauchy:

- source ~967 has `e(a h f overline(r1 s1 n2)/(n1 r2 s2))`;
- after combining variables, `B~NR`, `C~NRS`;
- source ~1011 defines
  `W4 = sum_b sum_c g(b,c) sum_f |sum_{s~S} sum_h lambda_s' e(a h f overline(b s)/c)|^2`;
- after expanding and setting `k=h1 s1-h2 s2`, source ~1020 has phase
  `e(a f k overline(b s1 s2)/c)`;
- for `k!=0`, set `z=s1s2`, `y=fk`; source ~1047–1051 gives
  `sum_{z~Z} sum_{y~Y} b_{z,y} |sum_b sum_c g(b,c)e(a y overline(zb)/c)|`,
  with
  `Z~S^2`, `Y << x^o N R^2 S^3/M`.

Lichtman then invokes DI12 with `(C,D,N,R,S,q0)->(C,B,Y,Z,1,1)`. This is the point just before the ABL finite-place factor appears.

If, instead, one Poisson-completes the `b`-sum modulo each fixed `c`, then

`sum_b g(b,c)e(A overline b/c) = (1/c) sum_m ghat_c(m/c) S(m,A;c)`

(up to harmless conventions), with dual length

`M_K ~ c/B ~ C/B ~ S`.

For `(a z,c)=1`, the scaling symmetry converts `S(m,a y overline z;c)` to a theorem-shaped `S((a overline z)m,y;c)`. The other bilinear length is `N_K~Y`. This is a genuine formal candidate *before* the `a^theta` step; it must nevertheless survive all outer `c,z` summations and gcd/unit issues.

## Hostile test at the only relevant endpoint `nu=3/10`

Use the viable `(Q1,Q2)` slot assignment, so under Lichtman's corrected mapping

- `Q=Q1=x^(1/4)`,
- `R=Q3=1`,
- `S=Q2=x^(1/4)`,
- `N=x^(3/10)`, `M=x^(7/10)`.

Then

- `B=NR=x^(3/10)`,
- `C=NRS=x^(11/20)`,
- `Z=S^2=x^(1/2)`,
- `F=N/Q=x^(1/20)`,
- `H~QR^2S^2/M=x^(1/20)`,
- `Y=NR^2S^3/M=x^(7/20)`,
- Poisson-dual Kloosterman length `M_K=C/B=S=x^(1/4)`.

So the fixed-modulus bilinear Kloosterman problem has lengths `x^(1/4)` and `x^(7/20)` modulo `c~x^(11/20)`, not two square-root lengths (`sqrt(c)=x^(11/40)`).

Keeping the known factorization of the pre-combination modulus, in this orientation `c=n_1 s_0` with `s_0~x^(1/4)`. After discarding the rough squarefull exceptional subset at an arbitrary logarithmic cost (a possible but nonessential optimization), one may optimistically regard `c` as squarefree and take Pascadi's divisor `d=s_0`, `f=d`. Theorem 7.1 then gives a per-fixed-`c` saving factor of only

`x^(-1/60+o(1))`.

Blomer–Pascadi Theorem 5.2 for squarefree `c` gives only `x^(-3/320+o(1))` in the better orientation; Theorem 5.7 gives at best `x^(-1/80+o(1))`; the general-modulus Theorem 5.5 gives no saving at these exact unequal lengths. Thus Pascadi `x^-1/60` is the strongest of these direct fixed-modulus candidates in this geometry.

But a fixed-modulus theorem is not enough. Let `B_{z,y}` denote the signed coefficient retained before Lichtman's triangle inequality. The source norm calculation gives

`sum_{z,y}|B_{z,y}|^2 << x^o (H S)^2 F`,

so here `||B||_2 << x^(13/40+o(1))`, and

`sum_z ||B_z||_2 <= Z^(1/2)||B||_2 << x^(23/40+o(1))`.

The Poisson coefficient has `l2` norm `~(B/C)^(1/2)`, hence a fixed-`c` bilinear theorem of relative saving `x^-delta` contributes at scale

`(BC)^(1/2) ||B_z||_2 x^-delta`.

Summing the fixed-modulus estimate over the still-moving `c~C` gives

`W_off << x^[ C + (B+C)/2 + 23/40 - delta + o(1) ]`
`       = x^[ 31/20 - delta + o(1) ]`.

The W4 target is

`N^2 R^2 S^3 = x^(27/20)`

(up to the required epsilon margin). Therefore a purely fixed-modulus insertion needs `delta>1/5` in x-exponent. Pascadi supplies only `delta=1/60`; even the advertised hypothetical square-root `c^-1/12` would give only `delta=(11/20)/12=11/240<1/5`, and the BP `c^-1/32` saving is smaller still. With the actual best candidate `delta=1/60`, the restored bound is `x^(23/15+o(1))`, missing the target by `x^(11/60+o(1))`.

This calculation is deliberately optimistic: it grants the best factorization, suppresses gcd/unit nuisances, and retains the signed y-coefficient so the bilinear theorem can even be applied. Hence failure here is robust.

## Average-modulus loophole checked

Pascadi Corollary 7.9 cannot be treated as a free average over the moving `c`. It sums `c~C` with one **fixed divisor q**. In the optimistic factorized model one can fix `s_0=q~x^(1/4)` and then average over `c=n_1 q`; however, after summing over the `q`-choices, its first branch reproduces the same `x^-1/60` saving and the same outer scale as the fixed-modulus calculation. Its second branch is worse at `(C,q,M_K,N_K)=(x^(11/20),x^(1/4),x^(1/4),x^(7/20))`. It therefore does not supply the missing `x^(1/5)` outer-modulus cancellation.

The original semiprime `pr` is not the fixed Kloosterman modulus after this Poisson step: the Kloosterman modulus is `c~n_1 r_2 s_0` (here `n_1 s_0`). Thus the fact that the *original* sieve modulus is a balanced semiprime does not entitle one to insert the special `c=pq` square-root theorem with `c=pr`.

## Provisional verdict

- Replacing only the exceptional-spectrum large sieve: **refuted as a cure**. Finite-place `a^theta` remains and continues to impose C.
- Direct fixed-modulus insertion before `a^theta`: there is a formal Poisson/Kloosterman insertion point, but after restoring the outer moving-modulus factors the published 2025–26 savings are far too small. The strongest optimistic published fixed-modulus saving at `nu=3/10` is `x^-1/60`, whereas this route needs `x^-1/5` before epsilon margins.
- `nu=1/5` is already blocked by non-spectral MainProp/dispersion geometry.
- No theorem-supported fixed power, and therefore no missing `log^(2/5)` Route006 gain, has yet been obtained for the surviving all-gap j=2 cell.

Next: re-check the gcd/unit reduction and arithmetic exponents, compare with any finished G58 RESULT if it appears, then write a self-contained `RESULT.md`, hash it, and mark the child complete.

## Finalization

- Re-read the now-completed G58 RESULT/TRACE and confirmed the G59 starting boundary: surviving all-gap j=2 cell remains `O(x log^(-8/5+o(1)))`, short of the Route006 local target by `log^(2/5)`.
- Exact rational exponent calculations are preserved in `kloosterman_exponent_audit.py` and `.txt`; the script was executed successfully.
- `git diff --check -- outputs/G59`: clean.
- `git status --short -- outputs/G59`: only the new task-local `outputs/G59/` tree is untracked; no G59 write occurred outside it.
- Local secret scan of `outputs/G59`: no findings.
- Final `RESULT.md` SHA-256: `16E591F9A3DE47768A0B6751A48DBE8FE44A87FB7791B7CB2884FD0C9EE30C56`.
- Durable child `goldbach-g59-260829` marked `completed` with completion ref `outputs/G59/RESULT.md#sha256=16E591F9A3DE47768A0B6751A48DBE8FE44A87FB7791B7CB2884FD0C9EE30C56`.
- No Lean/lake. No push.
