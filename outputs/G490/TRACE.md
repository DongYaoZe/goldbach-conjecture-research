# G490 TRACE — blind hostile duplicate of G478 M2 lift compression

Date: 2026-08-30
Durable child: `goldbach-g490-260830`
Logical session: `s_5b7b123a837dd4526720e630`

## Blindness fence

Task requires a blind rederivation before reading G478 or Route206. Up to and including the freeze of `PROVISIONAL.md`, I did **not** read `outputs/G478/*` or any Route206 synthesis file. Starting inputs were only:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G490.md`;
- hostile-certified `PARENT_ROUTE_194_hostile_certified_repaired_M2_conductor_critical.md`;
- `outputs/G448/RESULT.md` (independent conductor coordinates); and
- Route190/Route125 only to reconstruct the exact theorem-facing joint moment and its `H^{-1}` normalization.

Relevant primary theorem interface independently checked from the project copy of Montgomery--Vaughan, *The Large Sieve*, Mathematika 20 (1973): the classical multiplicative-character large sieve used for the prime-pair polynomial after exact conductor compression.

No Lean/lake. No push.

## 1. Starting exact conductor coordinates

Balanced residual-free M2:

\[
4/7<\beta<7/12,
\qquad Q=N^{1/2},
\qquad H=N^{\beta-1/2+o(1)},
\qquad U=P_1P_2=QH.
\]

For squarefree `q=rs`, with primitive `chi* mod r`, G448 certifies on the primitive numerator layer

\[
\mu(q)\tau_q(\chi;A)
=\mu(r)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
\]

Thus the lift `mu(s)` cancels exactly. On a dyadic lift block `s~S`, write

\[
R_c:=Q/S
\]

for the conductor scale (notation chosen to avoid confusing it with the project's smooth cutoff). The exact block is schematically

\[
\mathfrak G(S)
=\sum_{r\asymp R_c}^{sf}
\frac{\mu(r)}{\phi(r)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\overline{\chi^*(N)}
P_{1,\chi^*}P_{2,\chi^*}L_{r,\chi^*},
\]

where, in the range relevant below,

\[
L_{r,\chi}
=\sum_{s\asymp S\atop (s,r)=1}
\frac{W_r(s)\chi(s)}{\phi(s)}
\sum_{h\asymp H\atop (h,s)=1}w_H(h)\overline{\chi(h)}.
\]

The `q=rs~Q` smooth localizer is absorbed into `W_r(s)`, bounded with polylogarithmic derivative/separation cost.

The prime exclusions `(p_i,s)=1` disappear automatically in the compression range: `S^2 H<Q` implies

\[
S<\sqrt{Q/H}=N^{(1-\beta)/2}<N^{\beta/2}\asymp P_i
\]

because `beta>1/2`. Hence no prime in the `p_i~P_i` support can divide `s`.

## 2. Exact lift-h orthogonality and the claimed diagonal

Expand for fixed `r` and sum over all characters modulo `r` (primitive characters are a subset, so this is an upper bound). Orthogonality imposes

\[
s_1h_2\equiv s_2h_1\pmod r.
\]

Every surviving term is already a unit modulo `r`. The exact conductor formula also gives

\[
(s_i,h_i)=1.
\]

Because dyadic supports have fixed constants, a literal proof requires a fixed margin such as

\[
C_0S^2H\le Q
\]

with sufficiently large absolute `C_0`; in exponent language this is the task's strict `S^2H<Q`. Since `r\asymp Q/S`, this guarantees both cross-products `s_i h_j` are strictly below `r`. The congruence is therefore an integer equality

\[
s_1h_2=s_2h_1.
\]

But `s_i/h_i` are reduced fractions. Uniqueness of reduced representation gives

\[
\boxed{s_1=s_2,\qquad h_1=h_2.}
\]

This is exact; no random-sign heuristic is involved.

Finite checker `outputs/G490/CHECKER.py` confirmed this on several toy dyadic boxes. It also exhibited both necessary guardrails:

- without `(s,h)=1`, `(2,2)` and `(3,3)` collide by exact equality;
- without the size barrier, reduced pairs `(2,3)` and `(3,2)` collide modulo `5` since `4=9 (mod 5)`.

Thus both coprimality and strict size margin are structural, not cosmetic.

## 3. Complete second moment of the lift-material polynomial

For fixed `r`, character orthogonality plus the exact diagonal gives

\[
\sum_{\chi\bmod r}|L_{r,\chi}|^2
\ll \phi(r)
\sum_{s\asymp S}\frac{|W_r(s)|^2}{\phi(s)^2}
\sum_{h\asymp H}|w_H(h)|^2.
\]

Use only elementary totient bounds:

\[
\sum_{s\asymp S}\phi(s)^{-2}
\ll \frac{(\log\log(3S))^{O(1)}}{S},
\qquad
\sum_{h\asymp H}|w_H(h)|^2\ll H(\log N)^{O(1)}.
\]

Summing `r~R_c` gives

\[
\boxed{
\sum_{r\asymp R_c}\sum_{\chi^*\bmod r}^{*}|L_{r,\chi^*}|^2
\ll \frac{R_c^2H}{S}(\log N)^{C_1}.
}
\]

The key new factor is `1/S`. A triangle over lifts before Cauchy would miss its square-root gain.

## 4. Prime-pair moment and equivalence of the size threshold

The semiprime Dirichlet polynomial has length

\[
U=P_1P_2=QH
\]

and bounded ordered representation multiplicity. Thus the multiplicative large sieve gives

\[
\sum_{r\asymp R_c}\sum_{\chi^*\bmod r}^{*}
|P_{1,\chi^*}P_{2,\chi^*}|^2
\ll (R_c^2+U)U(\log N)^{C_2}.
\]

Now

\[
R_c^2\ge U
\iff \frac{Q^2}{S^2}\ge QH
\iff S^2H\le Q.
\]

So the **same** condition which makes the lift-h orthogonality diagonal also puts the prime-pair large sieve in its conductor-dominated range. Therefore

\[
\boxed{
\sum_{r,\chi^*}|P_{1,\chi^*}P_{2,\chi^*}|^2
\ll R_c^2U(\log N)^{C_2}.
}
\]

## 5. Full dyadic moment bound

On `r~R_c`,

\[
\frac{|\tau_r(\chi^*)|}{\phi(r)}
=\frac{\sqrt r}{\phi(r)}
\ll R_c^{-1/2}(\log N)^{C_3}.
\]

Cauchy only after `s` has been absorbed into `L_{r,chi}` gives

\[
\begin{aligned}
|\mathfrak G(S)|
&\ll R_c^{-1/2}(\log N)^{C_3}
\left(\frac{R_c^2H}{S}(\log N)^{C_1}\right)^{1/2}
\left(R_c^2U(\log N)^{C_2}\right)^{1/2}\\
&\ll R_c^{3/2}\sqrt{HU/S}(\log N)^C.
\end{aligned}
\]

Since `U=QH=R_cSH`,

\[
\sqrt{HU/S}=H\sqrt{R_c},
\]
so

\[
\boxed{
\mathfrak G(S)
\ll R_c^2H(\log N)^C
=Q^2H\,S^{-2}(\log N)^C.
}
\]

Restoring Route125's exact `H^{-1}` prefactor,

\[
\boxed{
\mathcal B(S)\ll N\,S^{-2}(\log N)^C.
}
\]

All family costs used here are fixed powers of `log N`: separated smooth localizers, totient ratios, dyadic blocks, prime weights, and bounded ordered semiprime multiplicity. No uncontrolled `N^{o(1)}` is needed in this near-primitive estimate.

## 6. Consequence for all growing lifts

Fix a desired final saving exponent `A`. Choose

\[
B>(A+C+2)/2.
\]

Then every dyadic block in the strict compression range with

\[
S\ge (\log N)^B
\]
contributes `O_A(N log^{-A}N)`, even after the `O(log N)` dyadic summation.

Near the exact transition `S~sqrt(Q/H)=Q^{1-beta}` the integer-size diagonal may lose its constant margin, but this is already a polynomial lift. G448's hostile-certified conductor estimate gives fixed-power saving there and throughout larger lifts. On compact M2 beta-strips, the transition itself is at least `Q^{5/12+epsilon_beta}`; hence all constant/logarithmic transition collars are power-negligible.

Therefore the combination proves:

\[
\boxed{
\text{for every }A>0\text{ there is }B=B(A)\text{ such that all }s>(\log N)^B
\text{ are }O_A(N\log^{-A}N)
}
\]

inside the balanced residual-free M2 Gauss-character component.

The remaining fixed-power critical conductor family may consequently be restricted from `s=N^{o(1)}` to the genuinely polylogarithmic lifts

\[
\boxed{s\le (\log N)^B,}
\]
including the primitive slice `s=1`.

## 7. Component and theorem guardrails

- This is a deletion inside the hostile-certified balanced residual-free M2 conductor component, not a whole-Goldbach or whole-M2 theorem.
- The primitive slice `s=1` remains at the critical `Q^2H` moment scale under this argument.
- No lift Möbius sign is used; G448 proved that sign cancels exactly.
- Principal/imprimitive far-conductor pieces remain handled by Route194/G448 and are not newly re-proved here.
- The strict size margin matters. At the transition `S^2H~Q`, modular off-diagonals can occur and must be covered by the already power-saving conductor estimate rather than by claiming exact diagonalization.
- Fixed adversarial `N` is preserved throughout.

## Blind provisional verdict

**PASS, with one precision repair:** the lift-compression mechanism is valid, and it does localize the critical family to polylogarithmic lifts. The phrase `S^2H<Q` must be interpreted with the fixed dyadic-support margin needed to make all cross-products `<r`; the exact transition collar is not part of the literal diagonal theorem, but is harmless by G448's existing polynomial conductor saving.

This verdict is frozen before reading G478 or Route206.

## 8. Unblind comparison with G478 / Route206

After `PROVISIONAL.md` was frozen read-only with SHA-256 `865986f6f1c3768d9f428a4a11bfda09fc0a6d65bc50ebae809ab5905a852635`, I read `outputs/G478/RESULT.md` and `PARENT_ROUTE_206_M2_polylog_lift_compression.md`.

The independent derivation matches the blinded result on every substantive point:

- exact lift coefficient is `chi*(s)/phi(s)`, not a surviving `mu(s)`;
- summing `s` before character Cauchy is legal in the strict first regime;
- orthogonality yields `s1 h2 == s2 h1 (mod r)`;
- fixed-margin `S^2 H < Q` makes this a literal integer equality;
- `(s_i,h_i)=1` forces the pure diagonal `s1=s2,h1=h2`;
- the lift-material energy has an `H/S` coefficient mass;
- the semiprime large-sieve moment is conductor dominated under the same threshold;
- the final block estimate is `Q^2 H S^{-2} log^C N`;
- restoring `H^{-1}` gives `N S^{-2} log^C N`;
- all `s>log^B N` are arbitrary-log negligible, leaving `s<=log^B N` including `s=1`.

G478 itself already states the required **fixed margin** at the boundary, so the provisional phrase "PASS with a strict-margin repair" is not a repair to G478; it is a hostile confirmation that its margin qualification is necessary. Final verdict is therefore **PASS**.

One small independent strengthening of the bookkeeping is available: the estimate
`sum_{s~S} 1/phi(s)^2 << 1/S` can be obtained with no `loglog` loss. Indeed

`n/phi(n)=sum_{d|n} mu(d)^2/phi(d)`.

Squaring and counting multiples of `[d,e]` gives an Euler product with local increment `O(p^-2)`, hence absolute convergence. This confirms that no hidden slowly growing totient factor interferes with arbitrary logarithmic savings.

G490 therefore supplies the pending blind hostile duplicate for Route206 at the mathematical level. Parent integration may promote Route206 from "hostile duplicate pending" to hostile-certified component reduction. Goldbach remains OPEN.
