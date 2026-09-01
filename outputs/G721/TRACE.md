# G721 TRACE — independent Vaughan–Irving–FS hybrid attack on prescribed J=7 U1 equality

Date: 2026-09-01
Durable child: `goldbach-g721-260831`
Logical session: `s_da091e45c1c25449de1ce173`

## T00 — protocol / task / independence

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G721.md`, SHA-256 `749290316762c90d99f7a53a6b696f0a973d11a4461c2ff245b0746b89f659f1`.

The task is not STRICT BLIND. Unfinished sibling material may be used only as provisional planning evidence and cannot support a promoted claim. At the time of the first audit, `outputs/G687/` contained only a checker and a cached Fouvry–Shparlinski text, no frozen `RESULT.md`/`TRACE.md`; its mathematical conclusions were therefore not used as certified evidence. The final G721 proof below is independent of any unfinished sibling result.

Write fence: only `outputs/G721/`. No Lean/lake. No push.

A fresh durable logical session was created and bound to `goldbach-g721-260831`.

## T01 — hostile-certified project geometry reconstructed

Read frozen project inputs including Routes253/291/301/314/315/330/335 and frozen G673/G706/G707. The exact equality scales used by G721 are

\[
Q_0=N^{1/2},\qquad P=N^\beta,\qquad H=P/Q_0=N^{\beta-1/2},
\]

\[
R=H^2=N^\lambda,\qquad \lambda=2\beta-1,
\]

\[
G=Q_0/R=N^\nu,\qquad \nu=\frac32-2\beta,
\qquad \lambda+\nu=\frac12,
\]

with

\[
\frac9{16}<\beta<\frac7{12}.
\]

For prescribed J=7, the residual is deterministically represented once as

\[
r=t_1\cdots t_7,
\]

with `t_j` prime in fixed prescribed positive-power windows and product scale `R`. The unique giant prime has scale `G` and the physical modulus is `q=rp~Q_0`.

Route335/G673 gives the exact one-copy principal-centered hard-prime reciprocal kernel

\[
K_n(x)=e_n(-Nx)+\frac1{n-1},
\qquad n\asymp P\text{ prime}.
\]

The J=7 positivity-only bound is only `N L^{-1+o(1)}`. Any fixed extra logarithm in the fully restored original signed linear packet would suffice.

## T02 — primary Irving source audited directly

Primary cached source:

`outputs/G483/sources/irving-src/kloost_paper2.tex`

SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Directly checked:

1. fixed-numerator bilinear lemma (`typeiinomax`): for `LM` on a dyadic product and averaged modulus `q~Q`,
   \[
   \sum_{q\sim Q}|W_{a,q}|
   \ll_\epsilon
   \left(1+\frac{a}{LMQ}\right)^{1/2}
   \left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\epsilon;
   \]
2. averaged Type-I lemma (`typei`), when the long variable has constant coefficient (smooth/log weights removable by partial summation):
   \[
   \sum_{q\sim Q}|W_{a,q}|
   \ll_\epsilon (LM+Q^{3/2}L)(aQ)^\epsilon;
   \]
3. the higher-moment max-numerator lemma `typeiimax`;
4. the source's own Vaughan reduction: with `U=V<=x^{1/3}`, all prime-weight pieces reduce to Type I or Type II dyadic blocks, and the overlap Type-I range may be treated as Type II.

The G721 positive theorem uses only the fixed-numerator Type-I/II lemmas above, with a fixed positive `epsilon` chosen below a fixed power margin. It never chooses `epsilon=epsilon(N)`.

## T03 — primary Fouvry–Shparlinski source audited directly

Cached primary text:

`outputs/G687/fs2011.txt`

SHA-256 `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Directly checked Theorems 3.1–3.3 and the proof decomposition W1–W4. In particular Theorem 3.3 gives the modulus-average reciprocal-prime estimate

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_ε
\left(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6}\right)Q^\epsilon.
\]

This source is used in G721 only for comparison/no-match exponent ledgers, not for the new positive bridge theorem.

## T04 — current 2026 complete-Kloosterman interfaces checked

Directly inspected cached current sources:

- Pascadi, `outputs/G550/sources/pascadi2026.txt`, SHA-256 `499affddc118c99ebea779a86ebf8ea09ec9996ed881d0898c183a48972bcf02`;
- Blomer–Pascadi, `outputs/G550/sources/blomer_pascadi_2026_main.tex`, SHA-256 `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

The audited statements are complete-Kloosterman / fixed-modulus bilinear or exceptional-spectrum interfaces. They do not directly estimate the G721 linked varying reciprocal denominator/hard-prime family after the J=7 physical weights are retained. No positive exponent from them is imported.

## T05 — first false start: simply changing the factorization endpoint

If one keeps the physical factorization `q=rp` and applies Irving fixed-a bilinear directly with reciprocal exponent `theta=lambda`, the two restored power exponents are

\[
E_1=\beta+\frac14+\frac\theta2,
\qquad
E_2=\frac\beta2+\frac34-\frac\theta4.
\]

At `theta=lambda`,

\[
E_2=1,
\]

exactly. Splitting the prescribed residual itself into a smaller factor moves `theta<lambda` and worsens `E_2` by a fixed power. Adding any positive residual mass to the giant-prime side moves beyond `nu` and worsens `E_1`. Thus ordinary physical refactorization cannot create the missing logarithm.

Higher Irving moments at the same endpoint were checked algebraically; the relevant endpoint terms stay fixed-power supercritical. The exact diagnostics are preserved in `CHECKER.py`/`CHECKER.txt`.

## T06 — key reorganization: Vaughan the unique giant prime, not the hard modulus

Keep the hard prime `n~P` as Irving's averaged modulus and keep fixed target `N` throughout. Replace the giant-prime indicator by `Lambda/log` on its dyadic `G` interval; proper prime powers are handled separately.

Apply Vaughan's identity to the giant-prime variable with a small parameter

\[
U=N^\eta,
\qquad U\le G^{1/3},
\]

where `eta>0` will be chosen from the compact beta margin.

Before applying Vaughan, extend the non-primality part of the giant-prime coefficient from prime `p` to all integers in the same dyadic `G` box using the same deterministic residual/product/smooth formula. The `Lambda`-weighted expression then differs from the original prime sum only by proper prime powers, treated separately below; in particular no hidden primality mask remains inside a synthetic Vaughan block.

By the standard source reduction, every dyadic piece is of one of two forms:

- Type I: one synthetic factor `d<=U`, the complementary factor is long and has constant/log/smooth coefficient;
- Type II: both synthetic factors are `>=U`; rename the smaller one `s`, so
  \[
  U\le s\le G^{1/2}.
  \]

The crucial G721 move is to group the physical residual `r` with the synthetic smaller factor:

\[
\ell=rs.
\]

Then the reciprocal denominator is still exactly the product

\[
\ell m=rsm=rp,
\]

inside each Vaughan identity term, and the fixed numerator remains `a=Nh`. No target average and no hard-modulus change occurs.

## T07 — source-legality audit of one-count and Type I

A generic arbitrary pair mask would be legal for the Type-II proof-level extension, but **not** automatically for Irving's Type-I lemma, whose inner long variable must have constant/smooth coefficient. This was treated as a serious possible failure.

The prescribed-J=7 component has additional structure that repairs the interface:

1. the residual representation `r=t_1...t_7` is deterministic one-count;
2. the giant prime is the unique factor on the `G` scale, so the physical factorization `q=rp` is canonical on this component;
3. the physical modulus/localizer and Archimedean reciprocity weights are smooth in product variables and can be separated on a fixed compact cell by the already-audited Mellin/Fourier/Abel machinery;
4. the inherited Route205/G482/G484 audit makes the theorem-facing Vaughan arrays independent of the running Irving modulus `n` before theorem use; after modulus-level absolute values the physical prime `n` family is safely enlarged to the full dyadic integer family `n~P`;
5. exact numerator-gcd layers are handled by Irving's own `a=uvc` decomposition and fixed divisor layers;
6. after this separation, grouping `r` with the synthetic Vaughan factor produces a coefficient of the form
   \[
   A_\ell=\sum_{rs=\ell} a_r c_s,
   \]
   with fixed-depth divisor/log growth; the complementary Type-I variable has only a smooth/log weight removable by partial summation.

Hence Type I is a genuine source-legal Irving Type-I block on this prescribed component. The grouped coefficients are fixed-order divisor bounded; on a compact fixed-power region they may be absorbed using a **fixed** small `N^epsilon` (or fixed divisor moments), chosen below the final power margin. No shrinking-collar epsilon is used.

This is the decisive restriction on the promoted theorem: G721 does **not** claim a Type-I theorem for an arbitrary nonseparable pair mask.

## T08 — Type-II bridge exponent

Write the smaller synthetic factor as

\[
s=N^\delta,
\qquad \eta\le\delta\le\frac\nu2.
\]

After grouping `r*s`,

\[
L=N^\theta,\qquad \theta=\lambda+\delta,
\qquad M=N^{1/2-\theta},
\qquad LM=Q_0.
\]

With Irving modulus `Q=P=N^beta` and material numerator `a=Nh`,

\[
\frac{a}{LMQ}\asymp 1
\]

on the material range (polylog on the enlarged smooth tail), so the conductor factor is harmless.

The two fixed-a terms have exponents

\[
E_1(\theta)=\beta+\frac14+\frac\theta2,
\]

\[
E_2(\theta)=\frac\beta2+\frac34-\frac\theta4.
\]

Exactly,

\[
1-E_1=\frac{\nu-\theta}{2},
\qquad
1-E_2=\frac{\theta-\lambda}{4}.
\]

For every compact `K subset (9/16,7/12)`,

\[
\mu_K:=\min_{\beta\in K}\left(\frac\nu2-\lambda\right)>0.
\]

Thus every genuine Type-II piece with `delta>=eta` satisfies

\[
1-E_1\ge\frac{\mu_K}{2},
\qquad
1-E_2\ge\frac\eta4.
\]

So every such block is `N^{-c_II}` below the N scale, where

\[
c_{II}=\min(\mu_K/2,\eta/4)>0.
\]

This is a genuine fixed-power deletion, much stronger than the requested fixed logarithm.

## T09 — Type-I frontier

For Type I, `d<=U=N^eta` and group

\[
\ell=rd,
\qquad \theta\le\lambda+\eta.
\]

Irving Type I gives, at power scale after the material `H^{-1}` normalization,

\[
Q_0+P^{3/2}N^\theta.
\]

The dangerous exponent is therefore

\[
E_I\le\frac{3\beta}{2}+\lambda+\eta
=\frac{7\beta}{2}-1+\eta.
\]

Hence a fixed margin exists exactly when

\[
\beta<\frac47.
\]

For a compact

\[
K\Subset(9/16,4/7),
\]

let

\[
\Delta_K=\min_{\beta\in K}\left(2-\frac{7\beta}{2}\right)>0.
\]

Choose once and for all

\[
0<\eta<\min\left(\nu_{\min}/3,\Delta_K/2\right).
\]

Then

\[
E_I\le1-\Delta_K/2.
\]

All fixed source/divisor/smooth/dyadic losses are swallowed by reducing the fixed power margin.

At the exact boundary `beta=4/7`, the limiting Type-I exponent is exactly one. G721 does not promote a log-level endpoint theorem there because that would require a numerical fixed-log audit of every new Vaughan/Irving restoration. For every fixed `beta>4/7`, the Type-I loss is a genuine positive power `N^{(7beta-4)/2}` and cannot be repaired by the finite J=7 logarithmic density.

## T10 — prime powers and centering correction

Replacing the giant prime by `Lambda/log` introduces proper prime powers. Bounding them absolutely gives power exponent

\[
\beta+\lambda+\frac\nu2=2\beta-\frac14.
\]

At the hostile top `beta=7/12` this is `11/12<1`, so prime powers are fixed-power negligible throughout the whole strict strip.

The principal-centering correction `1/(n-1)` in

\[
K_n(x)=e_n(-Nx)+\frac1{n-1}
\]

loses one full hard-modulus factor `P` relative to the unit reciprocal phase. Its coefficient-blind absolute scale is at most `Q_0` times fixed logs after summing the hard-prime family, hence fixed-power below `N/L`. It does not obstruct the bridge theorem.

If `n|N`, the nonprincipal reciprocal component is already exactly zero by the G673 identity; in any case only O(1) hard primes of scale `P` can divide fixed `N`.

## T11 — whole component conclusion

For every compact

\[
K\Subset(9/16,4/7),
\]

choose `eta` as in T09. Vaughan decomposes the unique giant-prime projector into finitely/logarithmically many Type-I/II cells. T08 gives a fixed-power gain on every Type-II cell; T09 gives a fixed-power gain on every Type-I cell. T10 removes proper prime powers and the centering correction.

Therefore for some fixed `c_K>0` and fixed `C_K`,

\[
|\mathcal U^{eq}_{J=7,K}(N)|
\ll N^{1-c_K}(\log N)^{C_K}
=o(N/\log N).
\]

No residual Möbius/root-number sign is reused after a positive norm: in fact the proof stays at the original one-copy centered reciprocal packet and applies absolute Irving averages to already-centered Vaughan pieces. No target average is introduced.

This gives an explicit survivor map:

\[
\boxed{4/7\le\beta<7/12}
\]

inside the prior strict J=7 equality strip. The exact `beta=4/7` line is left open by G721.

## T12 — comparison routes / no-match checks

Exact rational diagnostics also rechecked several tempting substitutes:

- physical endpoint `theta=lambda`: `E_2=1` exactly;
- proper residual split below `lambda`: fixed-power regression;
- block containing the giant prime plus positive residual mass beyond `nu`: fixed-power regression;
- higher-moment max-numerator Irving at `theta=lambda`: still supercritical;
- whole-prime Fouvry–Shparlinski swapped orientation: supercritical by fixed powers (e.g. `1/96` at beta=9/16, `1/56` at beta=4/7, `1/36` at beta=7/12);
- swapped Irving whole-prime orientation: also fixed-power supercritical;
- Cauchy then global FS completion family: fixed-power supercritical;
- current complete-Kloosterman fixed-modulus theorems: no literal linked-family attachment found.

These comparisons are not impossibility theorems. They show why the new positive result specifically comes from the synthetic Vaughan factor being grouped with the prescribed residual while the hard prime stays the Irving modulus.

## T13 — diagnostics

`outputs/G721/CHECKER.py` uses exact rational arithmetic and verifies:

- `lambda+nu=1/2`;
- endpoint `E_2(lambda)=1`, `E_1(nu)=1`;
- fixed-power deficits for residual splitting / giant-side overgrouping;
- higher-moment endpoint deficits;
- FS/Irving comparison deficits;
- the Type-II bridge margins;
- the Type-I frontier `beta=4/7` exactly;
- prime-power top exponent `11/12`;
- centering correction power margin.

Current checker terminates with

`ALL_G721_DIAGNOSTICS_PASSED`.

Finite/exact arithmetic checks are diagnostic only; the promoted theorem is the symbolic source-level argument in T06–T11.

## T14 — final classification

Promoted result: **proved component deletion / literature-dependent source attachment** on every compact `K subset (9/16,4/7)` for deterministic prescribed-window J=7 equality cells.

Not promoted:

- `beta=4/7` endpoint;
- `4/7<beta<7/12` survivor;
- arbitrary nonseparable one-count pair masks in Type I;
- unrestricted `Omega(r)=7`;
- whole U1 equality;
- Goldbach.

Goldbach remains OPEN.
