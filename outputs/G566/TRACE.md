# G566 TRACE — M2 primitive and small-proper-quotient unified spectral/incidence attack

Date: 2026-08-31
Durable child: `goldbach-g566-260831`
Logical session: `s_eac837e048759e01615ba168`

## 0. Task / protocol setup

User assigned child `G566` under the established Goldbach durable-child protocol.

Task packet read first:

- `tasks/G566.md`
- `00_RESEARCH_PROTOCOL.md`

Task goal: unify the primitive `m=1` balanced-M2 face with the finitely/polylogarithmically many proper quotients left by Route237, preferably before separate positive moments, and test whether one common h-Poisson / Gauss-character theorem can include all `1<=m<=log^B N` without creating a primitive principal-term problem.

Hard constraints observed:

- fixed adversarial even `N`; no target average;
- preserve Mobius/kappa signs and exact physical family counts;
- retain principal/zero/nonunit/prime-power/descent layers;
- only project writes under `outputs/G566`;
- no Lean/lake;
- no push;
- final RESULT read-only + SHA-256 + scope/diff/secret checks + durable-complete.

A fresh logical Goal session was created and the durable child was bound:

```text
session = s_eac837e048759e01615ba168
child   = goldbach-g566-260831
```

Initial `git status -- outputs/G566` was empty. The workspace had one pre-existing dirty entry globally before G566 writes; no global-clean claim is made.

## 1. Source / project reading

Primary maintained frontier and certified M2 inputs were read independently:

- `PARENT_ROUTE_240_wave21_maintained_live_frontier.md` — current maintained M2 frontier;
- `PARENT_ROUTE_237_hostile_certified_repaired_M2_proper_projector_tail.md` — large proper quotients deleted, leaving `2<=m<=polylog`;
- `PARENT_ROUTE_239_wave21_direct_attack_frontier.md` — G551 fixed-small-quotient top-frequency reduction;
- `PARENT_ROUTE_201_certified_M2_primitive_divisor_projector.md` — exact divisor-projector formula with primitive `m=1` physical face;
- `PARENT_ROUTE_204_certified_M2_Gauss_rootnumber_reassembly_nogo.md` — primitive/root-number reassembly guardrail;
- `PARENT_ROUTE_218_M2_post_polylog_compression_obstruction_map.md` and Route211 — primitive incidence/spectral alternatives;
- `outputs/G551/RESULT.md` — fixed-m h-Poisson incidence;
- `outputs/G493/RESULT.md` — legal aggregate h-Poisson on primitive M2;
- `outputs/G547/RESULT.md` and `G546/RESULT.md` — repaired proper-projector tail and exact numerator-gcd descent;
- `outputs/G518/RESULT.md` — mixed same-character saturation;
- `outputs/G477/RESULT.md` — principal term versus positive-moment diagonal;
- `outputs/G537/RESULT.md` — current mixed spectral-avoidance coordinate.

Adjacent G560--G569 task packets were inspected to avoid duplicating sibling attacks. G566 is not blind and has no sibling-embargo fence.

The locally cached primary source for Vaughan's character large sieve was independently inspected:

- `outputs/G450/sources/vaughan_large_sieve.txt`, Theorem 4 around extracted lines 2354--2401.

The source explicitly says the starred character sum is over **primitive characters** and gives the standard `N+Q^2` large-sieve scale. Therefore G566 inherits Route237/G547's true-conductor repair and does not use an illegal primitive-sized all-character large sieve.

Recorded source hashes are included in RESULT.

## 2. Certified starting geometry

Balanced M2 scales:

\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad P=N^{\beta/2},
\qquad U=P^2=QH,
\qquad 4/7<\beta<7/12.
\]

Route201's exact squarefree divisor-projector face is

\[
\mathcal C_m=
\frac{\mu(m)}{\phi(m)}
\sum_{d\asymp Q/m}^{sf}\mu(d)
\sum_{h\asymp H}
\sum_{u=p_1p_2\asymp U}
W_{dm,h}(u)e_d(Nh\overline{mu}).
\]

Important sign distinction retained throughout:

- the displayed `m`-faces are faces of the primitive divisor projector;
- the aggregate of actual nonprimitive conductor lifts `s>1` equals **minus** the proper `m>1` correction (Route225/237);
- primitive plus nonprimitive conductor coordinates can reassemble the physical reciprocal kernel exactly.

No cancellation credit is taken from this invertible reassembly.

Route237 removes `m>log^B N` to arbitrary logarithmic accuracy. Therefore G566 only needs `1<=m<=log^B N`, with `m=1` included.

## 3. Re-derive fixed-m h-Poisson and expose the common frequency

For one fixed squarefree `m` on the primitive-numerator/unit layer, write

\[
d\asymp D_m=Q/m.
\]

G551's legal material-frequency Poisson gives dual variable

\[
k\asymp D_m/H=Q/(mH)
\]

and exact incidence

\[
d\mid N-mku,
\qquad u=p_1p_2.
\]

The key new observation was to define

\[
\boxed{j:=mk}.
\]

Then all quotients have the same top frequency scale

\[
\boxed{j\asymp J:=Q/H=N^{1-\beta}}
\]

and the incidence loses every occurrence of `m` inside the fixed-target polynomial:

\[
\boxed{d\mid N-ju}.
\]

Thus the apparent different top frequencies `Q/(mH)` are only different samplings of one physical/common frequency `j~Q/H`.

## 4. Exact gcd-stratum identity

Let the physical squarefree projector modulus be

\[
q=dm.
\]

On the primitive-numerator support `(N,d)=1`. If a prime `ell` divides `(d,j)`, the incidence `d|N-ju` gives `ell|N`, contradiction. Hence

\[
(d,j)=1.
\]

Because `m|j` and `(d,m)=1`,

\[
\boxed{(q,j)=m}.
\]

Conversely, if `m=(q,j)`, `d=q/m`, and `d|N-ju`, then `k=j/m` recovers the fixed-m incidence. Therefore this is an exact bijection on the primitive-numerator support, not only an exponent match.

Consequences:

- primitive face `m=1` = gcd-one stratum `(q,j)=1`;
- fixed/proper small `m` = higher small-gcd strata `(q,j)=m`;
- one common incidence is
  \[
  q/(q,j)\mid N-jp_1p_2.
  \]

This was one of the principal requested tests in G566.

## 5. Common product-difference equation and exact resonance

For nonresonant tuples define

\[
\ell=(N-ju)/d.
\]

Then all quotient faces become

\[
\boxed{jp_1p_2+d\ell=N}.
\]

Since

\[
J=N^{1-\beta},\qquad P^2=N^\beta,
\]

one has the exact power identity

\[
\boxed{JP^2=N}.
\]

For `m<=polylog`, `d~Q/m` and the complementary quotient remains `Q` up to polylog factors, so every small quotient has the same fixed-power complementary-product geometry.

G551's quotient-specific resonance

\[
N=mku
\]

becomes simply

\[
\boxed{N=ju},
\]

independent of `m`. It is already power-small by the inherited factorization ledger. Likewise `k=0` is the common `j=0` lower-dimensional mode.

## 6. Spectral check: fixed m is a bounded twist

On the exact unit layer,

\[
e_d(Nh\overline{mp_1p_2})
=\frac1{\phi(d)}\sum_{\chi\bmod d}
\tau_d(\chi)\overline{\chi(N)}\overline{\chi(h)}
\chi(m)\chi(p_1)\chi(p_2).
\]

Thus fixed `m` contributes exactly the unary twist

\[
\chi(m),\qquad |\chi(m)|=1,
\]

plus the modulus-scale change `d~Q/m`. For `m<=log^B N` the latter is subpower/polylogarithmic.

This proves the precise theorem-interface statement requested in the task:

> any character/spectral theorem uniform under bounded unary twists and moduli `Q/log^B N <= d <= Q` sees all small quotient faces at the same fixed-power geometry, with `m=1` literally the trivial twist.

It does **not** say an existing theorem supplies the required cancellation.

## 7. Principal character: m=1 causes no new main term

For squarefree `d` and primitive numerator, the principal Gauss/Ramanujan sum is exactly

\[
\tau_d(\chi_0;Nh)=\mu(d).
\]

The outer `mu(d)` cancels it. The principal contribution for one quotient is at most

\[
HU/\phi(m)\cdot (\log N)^C.
\]

After the exact Route125 `H^{-1}` prefactor this is

\[
QH/\phi(m)\cdot(\log N)^C=N^{\beta+o(1)},
\]

uniform for `1<=m<=log^B N`. Since `beta<7/12`, this is fixed-power below `N/log N`.

Hence `m=1` is safely included; there is no principal-term discontinuity at the primitive face. The positive-moment self diagonal from G477 is a different object and is not reclassified as a principal term here.

## 8. Nonprimitive numerator compatibility

G547's exact descent was replayed rather than assuming primitive numerator globally.

Let

\[
g=(Nh,d),\quad a=(g,N),\quad t=g/a,
\quad h=th_0,\quad d=atr.
\]

Then

\[
e_d(Nh\bar v)=e_r((N/a)h_0\bar v),
\quad ((N/a)h_0,r)=1.
\]

For `v=mp_1p_2`, h0-Poisson gives

\[
k\asymp J/(am)
\]

and reduced incidence

\[
r\mid N/a-mku.
\]

Defining

\[
\boxed{j:=amk}
\]

again gives `j~J`, and multiplication by `a` gives

\[
\boxed{ar\mid N-ju}.
\]

On exact support `(r,k)=1`; squarefreeness gives `(r,am)=1`. Since physical `q=matr`, one has

\[
\boxed{(q/t,j)=am}.
\]

Thus the target factor `a|N` is explicit inside the reduced gcd stratum, while `t` remains the inducing/descent layer. The common frequency survives exactly. No target average is used.

This is an algebraic compatibility theorem only; a future analytic theorem still must restore the `(a,t)` family with the G547 ledger.

## 9. Why small-m averaging alone cannot buy a fixed power

For fixed `m` define

\[
D_m=Q/m,\qquad K_m=D_m/H=J/m.
\]

Then

\[
K_mP^2=Q^2/m,
\qquad D_m^2=Q^2/m^2,
\]

so

\[
\frac{K_mP^2}{D_m^2}=m.
\]

For `m<=log^B N` this remains the conductor-square wall up to logs. Therefore:

- summing small `m` creates no fixed-power family catastrophe;
- but the exact `m=1` stratum gives no fixed-power saving either;
- generic multiplicative large sieve remains critical at fixed-power resolution;
- G518's fully-separated positive-moment saturation persists, since the only extra spectral factor is the unit twist `chi(m)`.

This gives a no-free-lunch guardrail for the unified approach: the benefit is dimensional/common-frequency compression, not an automatic analytic gain.

## 10. Unified successor theorem

Let

\[
M_0=(\log N)^B,
\qquad J=Q/H.
\]

The parent-facing primitive-main-layer incidence target is

\[
\begin{aligned}
\mathcal T_B(N)=
&\sum_{1\le m\le M_0}^{sf}\frac{\mu(m)}{\phi(m)}
\sum_{j\asymp J,\ m|j}
\sum_{p_1,p_2\asymp P}\alpha_{m,j,p_1,p_2}\\
&\qquad\times
\sum_{d\asymp Q/m}^{sf}
\mu(d)W\,
1_{(d,mjp_1p_2)=1}
1_{d|N-jp_1p_2}.
\end{aligned}
\]

Equivalent gcd-stratified form uses `m=(q,j)` and divisor `q/(q,j)`.

A robust sufficient theorem is

\[
\boxed{\mathcal T_B(N)\ll_A Q^2(\log N)^{-A}}
\]

uniformly in the legal Route125 localizer class and exact descended layers, with enough spare logarithms to pay the fixed localizer budget.

Why `Q^2` is the correct physical target: the h-Poisson transform contributes amplitude `H`, and the original Route125 normalization is `H^{-1}`. They cancel. Since `Q^2=N`, arbitrary-log saving beyond the localizer budget yields `o(N/log N)`.

A fixed-power `Q^2N^{-eta}` theorem would be stronger.

The theorem may equivalently be sought as:

- a signed fixed-target product-difference theorem for `jp_1p_2+d ell=N`;
- a common-frequency incidence theorem;
- a same-character covariance theorem retaining the common character before positive separation.

No audited current theorem supplies this estimate.

## 11. Current-theorem audit conclusion

G551 already audited direct Fouvry--Shparlinski/Baker, Bettin--Chandee/Wright, DRZ, and routine complete-Kloosterman routes for fixed `m`. A quotient `m<=polylog` does not alter any fixed-power exponent, and `m=1` is an exact subfamily of the unified target. Therefore G566 found no source-legal current black box that closes a nonempty whole unified family merely from this coordinate change.

The result is a theorem-interface reduction, not a new M2 cancellation theorem.

## 12. Exact computational guardrail

Created:

- `outputs/G566/check_g566.py`
- `outputs/G566/CHECK_OUTPUT.txt`

The checker verifies:

1. fixed-m incidence versus `j=mk`;
2. exact `m=(q,j)` primitive gcd-stratum bijection;
3. squarefree principal Gauss/Ramanujan identity;
4. exact nonprimitive-numerator descent phase identity;
5. scale identities `J=Q/H` and `JP^2=N`.

Final pre-freeze run:

```text
G566 EXACT CHECKS PASS
finite primitive gcd-stratum tuples checked = 36365670
common top dual frequency: J=Q/H=N^(1-beta)
common product scale: J*P^2=N
primitive face m=1 is gcd(q,j)=1
small proper quotient m is gcd(q,j)=m on the primitive-numerator main layer
principal squarefree Gauss term verified: tau_d(chi0;A)=mu(d)
exact numerator-gcd descent phase identity verified
```

Finite checking certifies algebra only, not the open infinite cancellation theorem.

## 13. Claim classification

- common-frequency transform `j=mk`: **proved_lemma**;
- exact gcd-stratum identity `m=(q,j)`: **proved_lemma + finite_verified**;
- primitive `m=1` is gcd-one stratum: **proved_lemma**;
- common product-difference / resonance: **proved_lemma**;
- fixed m spectral effect is unit twist + polylog conductor scaling: **proved_lemma**;
- primitive principal term is fixed-power small: **proved from exact Gauss identity + scale ledger**;
- numerator-gcd compatibility `j=amk`: **proved_lemma + finite_verified phase guardrail**;
- one coefficient-uniform theorem can cover all small m including 1: **proved interface/transfer statement**;
- required unified analytic estimate: **OPEN**;
- primitive M2 deletion: **NO**;
- all small proper quotient deletion: **NO**;
- Goldbach: **OPEN**.

## 14. Verification/freeze record

Final pre-freeze exact checker rerun:

```text
G566 EXACT CHECKS PASS
finite primitive gcd-stratum tuples checked = 36365670
```

`python -m py_compile outputs/G566/check_g566.py` also passed; the generated child-owned `__pycache__` was removed before final scope validation.

The task-required Git whitespace audit was run both against the worktree and, because the child files are untracked, with `git diff --no-index --check` on every editable artifact. Two draft Markdown hard-break spaces were found and removed before freeze. The final rerun reports all four editable files clean.

`secret_scan` on `outputs/G566/**` returned zero findings.

Final frozen RESULT SHA-256:

```text
96a92668e57437ada21224912e88eb0881f137922185a5b3412a485e15029129  RESULT.md
```

`RESULT.md` is `ReadOnly, Archive`, and `RESULT.sha256` declares the same digest. The final durable-completion command uses this exact completion reference.
