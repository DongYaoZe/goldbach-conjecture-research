# G457 TRACE — hostile source and ledger audit of G453 conductor-lift proof

Date: 2026-08-30
Durable child: `goldbach-g457-260830`
Logical session: `s_2b02606b43603b6ebba749fb`

## 0. Scope / verdict target

Read independently:

- `tasks/G457.md`;
- `00_RESEARCH_PROTOCOL.md`;
- `outputs/G453/RESULT.md` and `TRACE.md`;
- `synthesis/PARENT_ROUTE_195_H4_signed_conductor_lift_corridor_candidate.md`;
- hostile-certified `PARENT_ROUTE_183_hostile_certified_H4_residual_n_full_pre_sqrt_map.md`;
- primary large-sieve source: Friedlander--Iwaniec, *On the Bombieri–Davenport large sieve inequalities*, Rend. Lincei Mat. Appl. 36 (2025), 485--499, DOI 10.4171/RLM/1079, downloaded child-owned as `friedlander_iwaniec_2025_large_sieve.pdf`, SHA-256 `8c9436a7795e1fcb6a70c66c5c9fd2100a447dde757693152938629bffdff7f0`.

No Lean/lake. No push. All writes only under `outputs/G457`.

Hostile final classification reached below: **REPAIR, with no fixed-power shrink of the G453 corridor.** The exact conductor decomposition and primitive large-sieve ledger pass. The first proof line that needs repair is G453 TRACE immediately after (8): the assertion that excluded primes contribute only `(M/phi(M))^{O(1)}=L^{O(1)}` is not uniform on the left-shifted contour used to justify the displayed VK stretched-exponential estimate (9). A shallower contour `Re z=-B/log L` repairs the only needed arbitrary-log consequence (10) under the already stated `S>=exp((log L)^2)` condition. The displayed corridor without that side condition is not literally certified.

Goldbach remains OPEN.

## 1. Exact H4 character expansion and induced-character multiplicity

Route183 gives, for fixed outer data, the normalized reduced congruence

\[
nu\equiv a\pmod E,
\qquad (a,E)=1,
\]
with the exact exterior sign containing `mu(E)mu(n)` and, in packets where present, `mu(u)`.

For every E, Dirichlet character orthogonality is exactly
\[
1_{nu\equiv a\ (E)}
=
\frac1{\phi(E)}\sum_{\chi\bmod E}\chi(nu\bar a).
\]
If `nu` is not a unit modulo E, both sides vanish because a is a unit, so no hidden coprimality exception is needed.

Since `mu(E)` restricts to squarefree E, every character modulo E has a unique primitive conductor `r|E`; write
\[
E=rs.
\]
Then `(r,s)=1`,
\[
\phi(E)=\phi(r)\phi(s),\qquad \mu(E)=\mu(r)\mu(s),
\]
and the induced character is
\[
\chi(m)=\chi^*(m)1_{(m,s)=1}.
\]
Because a is a unit modulo E, `chi(bar a)=chi*(bar a)` after reduction modulo r; this phase is independent of s.

There is **one** induced character modulo E for each primitive `chi* mod r`, not `phi(s)` copies. The child-owned primary source explicitly states that every character modulo q is induced by a unique primitive character of a unique conductor. A finite exact guardrail checks
\[
\sum_{r|E}\phi^*(r)=\phi(E)
\]
for every squarefree `E<500`, including the `2`-factor edge where there are no primitive characters of conductor 2.

Hence G453's exact decomposition
\[
\sum_{rs\asymp R}
\frac{\mu(r)\mu(s)}{\phi(r)\phi(s)}
\sum_{\chi\bmod r}^*\chi^*(\bar a)
U_{r,s}(\chi^*)N_{r,s}(\chi^*)
\]
is correct. The lift sign `mu(s)` genuinely survives. **PASS.**

## 2. Primitive large-sieve conductor weight

The primary source records the modern multiplicative large sieve in the normalization
\[
\sum_{q\le Q}\frac{q}{\phi(q)}
\sum_{\chi\bmod q}^{*}
\left|\sum a_n\chi(n)\right|^2
\ll (N+Q^2)\sum|a_n|^2.
\]
This is exactly the input G453 needs.

For fixed lift s and a dyadic conductor block `r~Q`, the H4 character contribution has weight `1/phi(r)`. Since `r~Q`,
\[
\frac1{\phi(r)}\asymp \frac1Q\frac r{\phi(r)}.
\]
Thus Cauchy with the large-sieve measure `r/phi(r)` gives
\[
B(Q)
\ll
\frac1Q
\sqrt{X(Q^2+X)}
\sqrt{Y(Q^2+Y)}L^{O(1)},
\]
which is G453 (3). Dividing by XY gives exactly
\[
\frac{B(Q)}{XY}
\ll L^{O(1)}
\left(
\frac1Q+\frac1{\sqrt X}+\frac1{\sqrt Y}+\frac{Q}{\sqrt{XY}}
\right),
\]
because the square of the left radical expands into the four corresponding squares.

No factor Q, phi(s), or number of primitive characters is missing. Restricting r to squarefree values and `(r,s)=1` only removes nonnegative terms after Cauchy. **PASS.**

## 3. Lift family count

For one conductor block `Q`, the condition `rs~R` forces one dyadic lift scale `S~R/Q` up to constant overlap. There is not an independent polynomial-size S-family.

Moreover
\[
\sum_{s\sim S}\frac1{\phi(s)}\ll 1.
\]
Indeed `1/phi(s)=(s/phi(s))/s`, and the standard elementary mean bound
\[
\sum_{n\le x}\frac n{\phi(n)}\ll x
\]
gives the dyadic estimate immediately. Squarefree/coprime restrictions only reduce the absolute sum.

There are `O(log R)=O(L)` dyadic conductor blocks. This is a single logarithmic loss, absorbable by arbitrary-log savings. **PASS.**

## 4. The first failing line: excluded-prime uniformity on the VK contour

For small primitive conductor, G453 interchanges the lift sum and obtains
\[
H_M(S)=
\sum_{\substack{s\sim S\\(s,M)=1}}
\frac{\mu(s)}{\phi(s)}F(s/S).
\]
Its Dirichlet series is exactly
\[
\mathcal F_M(z)
=
\prod_{p\nmid M}
\left(1-\frac{p^{-z}}{p-1}\right)
=
\zeta(1+z)^{-1}G_M(z).
\]
The base local quotient for `p\nmid M` differs from 1 by `O(p^{-2-Re z})`, so it is harmless in any narrow strip around zero.

However, for `p|M`, the factor in `G_M` is
\[
(1-p^{-1-z})^{-1}.
\]
At `Re z=0` its product is `<=M/phi(M)` and hence polylogarithmic. On a left shift `Re z=-eta`, however, it is controlled by
\[
\prod_{p|M}(1-p^{-1+\eta})^{-1},
\]
not by `M/phi(M)`. Therefore the sentence in G453 TRACE immediately after equation (8)

> the primes dividing M contribute only a factor bounded by a fixed power of M/phi(M), hence by L^{O(1)}

is not literally valid uniformly on the full left-shifted VK contour. Consequently the displayed uniform stretched-exponential estimate (9) is not established by the written argument.

This is the **first line requiring repair**. The factorization itself is correct; the problem is only the uniform continuation estimate in M.

## 5. Repair: shallow zero-free shift proves exactly the log saving actually needed

The failure above does not shrink the stated normalized theorem, because G453 only needs arbitrary powers of `L^{-1}`, and it assumes
\[
S\ge \exp((\log L)^2).
\]

Fix the desired final saving A. Choose a fixed `B=B(A)` and shift only to
\[
\boxed{\Re z=-\eta,\qquad \eta=B/\log L.}
\]
For a Mellin-height truncation `|Im z|<=L^K`, the Vinogradov--Korobov zero-free width is much larger than `B/log L` for every fixed B and sufficiently large N, so this shift is legal; the standard zero-free-region bounds give only polylogarithmic zeta losses.

Uniform excluded-prime bound: if `M<=N^{K_0}`, then
\[
\log\prod_{p|M}(1-p^{-1+\eta})^{-1}
\ll\sum_{p|M}p^{-1+\eta}.
\]
Split at `p<=L^2`.

For `p<=L^2`, `p^eta<=e^{2B}`, hence
\[
\sum_{p|M,p\le L^2}p^{-1+\eta}
\ll_B\log\log L.
\]
For `p>L^2`, there are at most `O(L)` distinct prime factors of M and every term is at most `e^{2B}L^{-2}`, so their total is `O_B(L^{-1})`. Therefore
\[
\boxed{
G_M(-\eta+it)\ll_B (\log L)^{O_B(1)}
}
\]
uniformly for all `M<=N^{K_0}` and the required bounded height.

The scale factor after shifting is
\[
S^{-\eta}
\le
\exp\left(-\frac{B}{\log L}(\log L)^2\right)
=L^{-B}.
\]
Smooth Mellin tails are made `L^{-A}` by taking a sufficiently large fixed height power and enough integrations by parts. Choosing B larger than A plus all fixed H4/dyadic/conductor losses yields
\[
\boxed{H_M(S)\ll_A L^{-A}}
\]
uniformly in all excluded-prime products `M<=N^{O(1)}`.

Thus G453 Lemma 1 survives after this proof repair. What is repaired is the route to (10), not the theorem range. The stronger displayed stretched-exponential estimate (9) should be deleted or left unclaimed unless separately proved uniformly in M.

## 6. Small conductor restoration

For `r<=L^D`, `S~R/r`, so G453's side condition
\[
R/L^D\ge\exp((\log L)^2)
\]
ensures the repaired signed-lift lemma applies uniformly to every such r.

After the s-sum is bounded pointwise, sum absolutely over u,n and primitive characters. The factor `1/phi(r)` cancels the trivial number `<=phi(r)` of primitive characters, and the remaining `r<=L^D` family costs only `L^D`. All other H4 weights are `L^{O(1)}`. By choosing B/A sufficiently large, the normalized small-conductor family is `XYL^{-A}`. **PASS after repair.**

The variable exclusion product may contain factors from `r,A0,J,C,u,n`; the shallow-contour lemma is uniform for any such `M<=N^{O(1)}`, so no `tau(M)` or `N^{o(1)}` loss is introduced.

## 7. Medium/large conductors

For `Q>=L^D`, discard `mu(r),mu(s)` and apply the primitive large sieve. If
\[
X,Y\ge L^{2D},
\qquad Q\le R\le\sqrt{XY}L^{-D},
\]
then every term in the relative large-sieve parenthesis is `<=L^{-D}`:
\[
Q^{-1},\ X^{-1/2},\ Y^{-1/2},\ Q/\sqrt{XY}.
\]
Summing the lift harmonically costs O(1), and summing O(L) dyadic Q-blocks is logarithmic. Hence the G453 medium/large conductor estimate is correct. **PASS.**

## 8. Literal corridor versus theorem with side conditions

The proved normalized statement after repair is:
\[
\mathcal C(R;X,Y)\ll_A XYL^{-A}
\]
provided, for suitably large D,
\[
\boxed{
X,Y\ge L^{2D},
\quad R\le\sqrt{XY}L^{-D},
\quad R/L^D\ge\exp((\log L)^2).
}
\]
Intersecting with Route183's live set gives
\[
\max\{X,Y^{1/2}L^{-C_0}\}<E=R\le\sqrt{XY}L^{-D},
\]
**with those side conditions retained**.

The corridor shorthand alone does not imply the lift-length condition. For example, formally take
\[
X=L^{4D},\qquad Y=L^{8D},\qquad E=L^{9D/2}.
\]
Then, for fixed positive C0 and large L,
\[
\max\{X,Y^{1/2}L^{-C_0}\}<E<\sqrt{XY}L^{-D}=L^{5D},
\]
but
\[
E/L^D=L^{7D/2}\ll\exp((\log L)^2).
\]
So the naked corridor contains a logarithmic-edge family not proved by G453.

Therefore the answer to “does the corridor survive literally?” is:

- **fixed-power corridor:** YES, unchanged;
- **literal all-logarithmic H4 corridor without side conditions:** NO; it needs the explicit lift-length and lower-length guards.

This is a statement-level REPAIR, not an exponent-region failure.

## 9. Fixed-power geometry

If
\[
X=N^x,\quad Y=N^y,\quad E=N^\rho,
\]
with fixed positive exponents, all logarithmic side conditions are automatic. The repaired corridor is exactly
\[
\boxed{
\max\{x,y/2\}<\rho<(x+y)/2.
}
\]
It is nonempty iff `0<x<y`. Its width is `x/2` for `x<=y/2`, and `(y-x)/2` for `y/2<x<y`. `CHECKER.py` verifies these identities exactly.

Thus Route195's fixed-power picture survives with no shrink.

## 10. H4 occupancy and outer restoration

No new physical power family is created by conductor decomposition:

- the E family is partitioned, not duplicated;
- for each E-character there is one primitive conductor/lift pair;
- large conductors have O(L) dyadic Q blocks;
- the lift `1/phi(s)` family has O(1) dyadic mass;
- small conductors cost only `L^D` after signed s cancellation.

The normalized mass remains
\[
XY\asymp N/(gAHJ),
\]
exactly the Route183 restoration scale. Consequently an arbitrary-log normalized saving transfers through the already-certified Route183 outer-family bookkeeping after increasing the internal saving exponent.

All inherited Route183 occupancy conditions, reduced-residue conditions, finite-prime exclusions, and packet-specific presence/absence of `mu(u)` must still be imposed. G453/Route195 does not create a global H4 polygon by itself.

## 11. Final hostile classification

- exact squarefree conductor/lift decomposition: **PASS**;
- induced-character multiplicity: **PASS**, no hidden `phi(s)`;
- survival of `mu(s)`: **PASS**;
- target phase independence of s: **PASS** on Route183 reduced residue;
- primitive large-sieve conductor weight and 1/Q factor: **PASS**;
- dyadic conductor/lift family count: **PASS**;
- `sum_{s~S}1/phi(s)<<1`: **PASS**;
- written uniform `G_M` bound on the full VK left contour: **REPAIR REQUIRED**;
- displayed uniform stretched-exponential estimate G453 (9): **not certified as written**;
- arbitrary-log small-conductor deletion under `S>=exp((log L)^2)`: **PASS after shallow-contour repair**;
- medium/large conductor deletion: **PASS**;
- normalized theorem with all side conditions: **PASS after repair**;
- naked corridor without side conditions: **REPAIR**;
- fixed-power corridor: **PASS unchanged**;
- continuation past `E~sqrt(XY)`: **OPEN**, primitive `s=1` large-sieve barrier unchanged;
- Goldbach: **OPEN**.

`CHECKER.py` verifies the finite conductor multiplicity count, exact large-sieve radical decomposition, fixed-power corridor geometry, existence of a logarithmic corridor point not implying the lift-length side condition, and the shallow-shift scale identity.

## Freeze / validation record

Final `RESULT.md` SHA-256:
`a696996abfb0cc482c2f9c3066c414c42cfdeb506c57831c641d7238ba9e4834`

Validation before freeze:
- `CHECKER.py`: PASS (`OK: G457 conductor multiplicity, LS algebra, corridor geometry, side-condition gap, and shallow-shift repair verified`).
- UTF-8/control-character audit: PASS after repairing only accidental form-feed escapes in G457 math text and cleaning `pdftotext` controls in the child-owned primary-source extraction.
- secret scan under `outputs/G457`: no findings.
- scoped git status before hash: only child-owned files under `outputs/G457`.
- no Lean/lake; no push.

`RESULT.md` is frozen at the hash above.
