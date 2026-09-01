# G730 TRACE — primitive two-Liouville divisor-pair dispersion

Date: 2026-09-01  
Durable child: `goldbach-g730-260831`  
Logical session: `s_0b82dfa0505b95ae5974d32d`

## T00 — durable session, protocol, and child-number guardrail

Started a fresh Local Shell MCP logical session and bound

`goldbach-g730-260831 -> s_0b82dfa0505b95ae5974d32d`.

Read `tasks/G730.md` and `00_RESEARCH_PROTOCOL.md` before substantive research. G730 has no STRICT BLIND fence. It nevertheless requires fixed adversarial `N`, signs before positivity, primary-source checks for any positive theorem, writes only under `outputs/G730`, no Lean/lake, no push, final read-only RESULT + SHA-256 + scope/secret/durable completion.

A project-history hazard was found immediately: child numbers were reused across waves. Historical `outputs/G345` and `outputs/G362` do not correspond to the current Route345 and Route362. They were not used. Current provenance was followed through synthesis and the actual children G681/G685/G708.

## T01 — certified project packet

Read current:

- hostile-certified Route345;
- G681 hostile derivation;
- strict-blind independent G685;
- candidate Route362 and G708 exact factor-switch;
- Route287 target-gcd descent;
- Route308 linked four-Mobius mean-square scale;
- Route329 hostile-certified integrated ratio survivor;
- Route331 primitive determinant cleanup;
- Route208 actual H4 subpower outer range;
- Route219 H4 outer-convolution normalization;
- Route261 primitive slope `a=Bu/g` normalization.

The maintained clean primitive coordinates are

\[
E=gX,\ E'=gX',\ n=hY,\ n'=hY',\ (g,h)=1,\ r=ghs,
\]
\[
X'-X=ahs,\qquad Y'-Y=-kgs,
\]
\[
kgX+ahY=kgX'+ahY'=c_2.
\]

The physical four signs compress exactly to

\[
\lambda(M)\lambda(M+c_2s),\qquad M=XY',\quad M+c_2s=X'Y.
\]

Natural fixed-`(d,e)` mean-square scale is `Y^2/(d^2 e K)`.

## T02 — derive the divisor-pair selector before applying positivity

G708 states the selector as

`X|M`, `X'|M+c2s`, and `M/X = Y' == c2(ah)^(-1) mod g`.

Instead of treating these as two independent divisor conditions, use the shifted endpoint equation directly:

\[
kgX'+ahY'=c_2.
\]

On populated primitive support `(ah,gX')=1`, hence

\[
Y'\equiv c_2\overline{ah}\pmod{gX'}.
\]

Multiplying by `X` gives one AP for `M`:

\[
Q=gXX',\qquad R=Xc_2\overline{ah}\pmod Q,
\]
\[
M\equiv R\pmod Q.
\]

Using `X'=X+ahs` verifies that this AP automatically implies `X'|M+c2s`. Conversely the old two divisibilities plus the quotient selector recover this AP by CRT.

This is the first new G730 exact lemma.

## T03 — one-count reconstruction

Given legal `(g,h,a,X,X',s,M)` with `X'=X+ahs`, `X|M`, and the new AP, set

\[
Y'=M/X,
\quad
k=(c_2-ahY')/(gX'),
\quad
Y=Y'+kgs.
\]

The AP makes `k` integral. Direct substitution gives both endpoint equations and `M+c2s=X'Y`. Positivity/dyadic/gcd masks decide population; there is no hidden divisor multiplicity.

This matches the at-most-two root count in the separate quadratic-discriminant coordinate but is a different projection.

## T04 — the apparent long Kloosterman fraction collapses

Fourier detect the one AP:

\[
1_{M\equiv R(Q)}=Q^{-1}\sum_{\ell\bmod Q}e_Q(\ell(M-R)).
\]

Since `R=Xb`, `Q=X(gX')`, with `b=c2 overline{ah} mod gX'`,

\[
e_Q(-\ell R)=e_{gX'}(-\ell c_2\overline{ah}).
\]

This already has no `s` or `X` in its reciprocal numerator.

A second derivation checked the tempting phase `e_{X'}(c2 ell s bar X)`. From

\[
X\equiv-ahs\pmod{X'}
\]

and the primitive unit conditions,

\[
s\overline X\equiv-\overline{ah}\pmod{X'}.
\]

So the long `s` reciprocal is exactly the same short inverse.

With `A=ah`, `B=gX'`, additive reciprocity gives

\[
e_B(-\ell c_2\bar A)
=e_A(\ell c_2\bar B)e(-\ell c_2/(AB)).
\]

Actual H4 has `a=N^{o(1)}` and cleaned `h` polylogarithmic, so the reciprocal modulus exposed this way is subpower `ah`.

This is the second new G730 exact lemma and the principal no-go against a naive BC map using independent long `(s,X,X')`.

## T05 — primary Bettin--Chandee audit

Read directly `outputs/G663/sources/bc/bc.tex`, SHA-256

`6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.

Confirmed:

- Theorem `thm:boundTri` treats three arbitrary coefficient sequences in the reciprocal phase `e(theta a bar m/n)`.
- The proof contains the stronger asymmetric four-term estimate.
- Remark `ptrmk` permits controlled smooth phase perturbations.
- Corollary `c1` treats `m1 n2 - m2 n1 = Delta`, but has smooth weights in two variables and arbitrary coefficients in only two variables; its error proof uses the reciprocal phase expected from determinant dispersion.

The H4 determinant `XY'-X'Y=-c2s` is therefore geometrically close. But its physical coefficient is

\[
\lambda(X)\lambda(X')\lambda(Y)\lambda(Y')
=\lambda(XY')\lambda(X'Y).
\]

No assignment makes the two BC smooth slots genuinely smooth. The compressed two signs are crossed products rather than one-variable determinant coefficients. Moreover the extra physical relation `X'-X=ahs` is absent from the corollary and is precisely the relation collapsing the reciprocal phase.

No BC theorem is used positively to claim a G730 saving.

## T06 — square-divisor opening does not create smooth variables

Checked G708's exact C4 factorization. On primitive squarefree support, opening `lambda=mu*1_square` has only the already-exposed cross-gcd square divisor. The square-divisor expansion reassembles the same endpoint Mobius signs; it does not create a fresh long smooth variable for the BC determinant corollary.

Therefore this common workaround does not repair the two-smooth-slot mismatch.

## T07 — exact zero/nonzero mode decomposition

For a fixed physical outer state, write

\[
\mathcal C=\sum_{M\equiv R(Q)}\lambda(M)\lambda(M+c_2s)W(M).
\]

Finite Fourier gives exactly

\[
\mathcal C^{(0)}=Q^{-1}\sum_M\lambda(M)\lambda(M+c_2s)W(M)
\]

and

\[
\mathcal C^{(*)}=Q^{-1}\sum_{0<\ell<Q}e_{gX'}(-\ell c_2\overline{ah})
\sum_M\lambda(M)\lambda(M+c_2s)W(M)e_Q(\ell M).
\]

This isolates the real theorem wall:

- zero mode = dense two-Liouville with fixed-dilation shift `c2s`;
- nonzero modes = two-Liouville additive Fourier sums with only a subpower reciprocal factor outside.

Triangle restoration of all `ell` would lose the full modulus `Q`; it is forbidden as a harmless family restoration.

## T08 — primary Menon audit and fixed-dilation mismatch

Read directly `outputs/G690/sources/menon_src/MAIN.tex`, SHA-256

`8ad390a70b1c2a64a9363e46517538bfef56d4a95e179d4fa39a02c87ae6ae4b`.

The current project snapshot states

\[
H^{-1}\sum_{h\le H}\left|X^{-1}\sum_{n\le X}\lambda(n)\lambda(n+h)\right|
\ll \frac{\log\log H}{\log H}+\frac{(\log\log X)^2}{\log X}
\]

for `k=2`, and its proof contains an `L^2` sum over all shifts.

G730 zero modes use only shifts `h=c2s`. Selecting every `c2`-th shift from the complete window gives at best a factor `c2` by L1 domination or `sqrt(c2)` by the L2 route. The hard fixed adversarial reduced target `c2` is not uniformly polylogarithmic, so this does not supply a uniform fixed-log H4 saving.

No Menon theorem is used positively to claim a G730 saving.

## T09 — exact family-restoration discipline

- `(d,e)` states: Route329 already restores by reciprocal mass at fixed-log cost.
- large `g,h` and cross gcds: may be deleted with arbitrary-log strength before signs are spent, so a successor theorem may work with polylog layers and reserve restoration budget.
- primitive `s`: small band already deleted; remaining macroscopic `s` cannot be treated as an independent BC variable.
- `a=Bu/g`: actual H4 subpower. Do not triangle-sum its raw cardinality. The physical same-side fibre already has length `J~K/(aeh)`, and dyadic scale count is only `O(log a_max)=L^{o(1)}`.
- quadratic root switch: at most two roots.
- Fourier frequency `ell`: must stay inside the analytic theorem; cannot be restored by triangle inequality.

No target average is used.

## T10 — finite diagnostic

Created dependency-free `checker.py`.

The first shell execution used the default 10-second Local Shell command timeout and timed out before producing output. This was operational only. The identical script was rerun with a 60-second timeout and completed:

```text
PHYSICAL_SELECTOR_CASES 188498
FOURIER_RECIPROCITY_CASES 1696482
ONECOUNT_RECONSTRUCTIONS 188498
ALL_G730_DIAGNOSTICS_PASSED
```

Checks include squarefree populated toy configurations, endpoint equations, lambda compression, old and new selector equivalence, reciprocal collapse, additive reciprocity, and one-count reconstruction. Finite checks are diagnostic only.

## T11 — theorem target and verdict

No fixed logarithmic saving was proved.

The narrow successor theorem is an aggregate **linked AP-discrepancy two-Liouville theorem** for the exact physical packet:

\[
\sum_{\Omega_{link}(d,e)}
1_{M\equiv Xc_2\overline{ah}\,(gXX')}
\lambda(M)\lambda(M+c_2s)W_{phys}
\ll
\frac{Y^2}{d^2eK}L^{-\delta}
\]

for some fixed `delta>0` after honest restoration, with `X'-X=ahs` retained. Equivalently one may control the exact zero and nonzero Fourier mode aggregates separately.

The new structural content is that this target is not a generic macroscopic Kloosterman trilinear form: exact selector algebra moves the reciprocal modulus down to `ah=N^{o(1)}` and leaves a fixed-target two-Liouville Fourier problem.

Goldbach remains OPEN.

## T12 — provenance hashes

```text
6d631e09d6520b64c2b155667ca6128de726c0989e652cad9d71849820b49115  tasks/G730.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  protocol
49c2f29c4a63a59a6e6c536c019226a400730e0078c98f7e3a7eac686cda04ef  Route345
c1c87b4dc72786440e3db5f558420db233a733dc6aa95517c09864151ac69342  Route362 candidate
2403bf398d40d3713ae31e738cc6ab6f55ab36795d1a603735b65c7c58c44a4d  G681 RESULT
b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963  G685 RESULT
d76b1e6d9966d6664f689048d2e0ff0d8448c9305d2b0b7df06528b2c2419994  G708 RESULT
dccb9b6be0a7a388bc705dc5f7a994d015877acdf9842264e341b52304e6aab5  Route287
8ead1d883b3b8ddd7129231cf0c19282ce5e20d2ad7034127d469ce603852530  Route308
54c6534daf940c849172adc3a42b3b5d4203b1711e49b7832a56282bc640e37c  Route329
32e90abbd4508c430e4cb5ca6de556ed30f26d4e4e7fc44362c8bc4b5549e3ae  Route331
07d81b8b6acae6b7bf98a1b4b9cb21e40cddf41a811eda33de1a9bf500e4cf7b  Route208
f640327c683c9b85a89853abf052219502d5428abefae20218cffd189d6eea47  Route219
6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e  Bettin--Chandee primary TeX
8ad390a70b1c2a64a9363e46517538bfef56d4a95e179d4fa39a02c87ae6ae4b  Menon primary TeX
```

No Lean/lake. No push. All G730-owned writes are under `outputs/G730`.

## T13 — finalization / durable completion

Resumed the durable logical session on 2026-09-01 and revalidated the existing G730 artifacts before finalization.

- `checker.txt` still reports all diagnostics passed.
- Secret scan over `outputs/G730/**`: no findings.
- `RESULT.md` was frozen read-only.
- Final RESULT SHA-256:
  `c6ad037cb7b321cbddc8bcbb208f5529c79c45968c5cf3e3912564135be35f33`.
- `RESULT.sha256` records the same hash and a post-freeze live recheck matched exactly.
- `child-spawn-status goldbach-g730-260831`: empty list; no unresolved spawn.
- Durable completion succeeded with exact completion ref:
  `sha256:c6ad037cb7b321cbddc8bcbb208f5529c79c45968c5cf3e3912564135be35f33:outputs/G730/RESULT.md`.

No Lean/lake. No push. G730 writes remain confined to `outputs/G730`.
