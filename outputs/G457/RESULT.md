# G457 RESULT — G453 conductor-lift corridor survives after one source-level repair

Date: 2026-08-30
Status: **REPAIR / FIXED-POWER PASS. Goldbach OPEN.**

## Verdict

The G453/Route195 signed conductor-lift mechanism is structurally correct. The hostile audit finds **no induced-character multiplicity loss, no disappearance of the lift sign `mu(s)`, no missing primitive-large-sieve conductor weight, and no polynomial conductor/lift family restoration loss**.

The first proof line that does not survive literally is in `outputs/G453/TRACE.md` immediately after equation (8):

> “the primes dividing `M` contribute only a factor bounded by a fixed power of `M/phi(M)`, hence by `L^{O(1)}` for `M<=N^{O(1)}`.”

That bound is correct on `Re z=0`, but it is not uniform on the left-shifted contour used to justify G453's displayed Vinogradov–Korobov stretched-exponential estimate (9). For `p|M`, the actual factor is
\[
(1-p^{-1-z})^{-1},
\]
which on `Re z=-eta` is governed by `1-p^{-1+eta}`, not `1-p^{-1}`.

This is **repairable without shrinking the fixed-power corridor**. Shift only to
\[
\boxed{\Re z=-B/\log L}
\]
for a fixed `B` chosen from the desired logarithmic saving. Under `M<=N^{O(1)}` this gives a uniform polylogarithmic excluded-prime factor, while G453's already stated lift-length hypothesis
\[
S\ge \exp((\log L)^2)
\]
contributes
\[
S^{-B/\log L}\le L^{-B}.
\]
Thus the only consequence actually needed by G453,
\[
\boxed{
\sum_{\substack{s\sim S\\(s,M)=1}}
\frac{\mu(s)}{\varphi(s)}F(s/S)
\ll_A L^{-A},
}
\]
is recovered uniformly in every allowed excluded-prime product `M`.

Accordingly:

- **G453's normalized theorem with all its side conditions: PASS after repair.**
- **Route195's fixed-power corridor: PASS unchanged.**
- **The naked logarithmic corridor written without the side conditions: REPAIR; not literally certified.**

Goldbach remains **OPEN**.

---

## 1. Exact conductor/lift decomposition: PASS

Route183 gives the reduced H4 product congruence
\[
nu\equiv a\pmod E,
\qquad (a,E)=1,
\]
with retained exterior sign containing `mu(E)mu(n)` and, where the packet has it, `mu(u)`.

Character orthogonality gives
\[
1_{nu\equiv a\ (E)}
=
\frac1{\phi(E)}
\sum_{\chi\bmod E}\chi(nu\bar a).
\]
Since `mu(E)` forces squarefree E, every character modulo E has a unique primitive conductor `r|E`; write `E=rs`. Then
\[
(r,s)=1,
\quad
\phi(E)=\phi(r)\phi(s),
\quad
\mu(E)=\mu(r)\mu(s),
\]
and
\[
\chi(m)=\chi^*(m)1_{(m,s)=1}.
\]
Because a is reduced, `chi(bar a)` reduces to `chi*(bar a)` and has no s-dependence.

Hence the exact expansion is
\[
\boxed{
\sum_{rs\asymp R}
\frac{\mu(r)\mu(s)}{\phi(r)\phi(s)}
\sum_{\chi\bmod r}^{*}
\chi^*(\bar a)
U_{r,s}(\chi^*)N_{r,s}(\chi^*).
}
\]

There is **one** induced character modulo E for each primitive source character; there is no extra `phi(s)` multiplicity. The primary Friedlander–Iwaniec large-sieve paper explicitly states the uniqueness of the primitive inducing character/conductor. `CHECKER.py` verifies the finite identity
\[
\sum_{r|E}\phi^*(r)=\phi(E)
\]
for every squarefree `E<500`.

Therefore the H4 expansion truly retains `mu(s)`. **PASS.**

---

## 2. Primitive large-sieve normalization: PASS

Primary source checked:

John Friedlander and Henryk Iwaniec, *On the Bombieri–Davenport large sieve inequalities*, Rend. Lincei Mat. Appl. 36 (2025), 485–499, DOI `10.4171/RLM/1079`.

Child-owned PDF SHA-256:

`8c9436a7795e1fcb6a70c66c5c9fd2100a447dde757693152938629bffdff7f0`.

The paper records the modern primitive-character large sieve
\[
\sum_{q\le Q}\frac q{\phi(q)}
\sum_{\chi\bmod q}^{*}
\left|\sum a_n\chi(n)\right|^2
\ll (N+Q^2)\sum|a_n|^2.
\]

For fixed lift s and `r~Q`, the H4 conductor weight is `1/phi(r)`. Since `r~Q`, Cauchy with the large-sieve measure `r/phi(r)` produces exactly
\[
\boxed{
B(Q)
\ll L^{O(1)}
\frac{\sqrt{XY(Q^2+X)(Q^2+Y)}}{Q}.
}
\]
Thus
\[
\boxed{
\frac{B(Q)}{XY}
\ll L^{O(1)}
\left(
\frac1Q+\frac1{\sqrt X}+\frac1{\sqrt Y}+\frac{Q}{\sqrt{XY}}
\right).
}
\]

The `1/Q` is correct and no extra conductor weight is missing. **PASS.**

---

## 3. Lift and conductor family counts: PASS

For a dyadic conductor block `r~Q`, the physical condition `rs~R` forces one lift scale `s~R/Q` up to constant overlap. Furthermore
\[
\sum_{s\sim S}\frac1{\phi(s)}\ll1.
\]
Hence the lift family has no polynomial restoration cost.

There are only
\[
O(\log R)=O(L)
\]
dyadic conductor blocks. This is a single fixed logarithmic loss and is harmless once the internal bound is arbitrary-log.

Squarefree and coprimality restrictions on r,s only decrease the absolute large-sieve sums. **PASS.**

---

## 4. Small conductor: the exact repair

For fixed small conductor data the signed lift sum is
\[
H_M(S)=
\sum_{\substack{s\sim S\\(s,M)=1}}
\frac{\mu(s)}{\phi(s)}F(s/S),
\]
where the excluded-prime product can include factors from `r,A_0,J,C,u,n`, but satisfies `M<=N^{O(1)}`.

Its Dirichlet series factors exactly as
\[
\mathcal F_M(z)=\zeta(1+z)^{-1}G_M(z).
\]
For `p|M`, the local factor of `G_M` is
\[
(1-p^{-1-z})^{-1}.
\]
Therefore a full VK left shift cannot be justified merely by the real-axis estimate `M/phi(M)`.

### Shallow-contour lemma

Fix `A`; choose fixed `B=B(A)` and set
\[
\eta=B/\log L.
\]
For a polynomial Mellin height, this lies strictly inside the Vinogradov–Korobov zero-free region for sufficiently large N.

Uniformly for `M<=N^{K_0}`,
\[
\log|G_M(-\eta+it)|
\ll
\sum_{p|M}p^{-1+\eta}+O(1).
\]
Split at `p=L^2`:

- for `p<=L^2`, `p^eta<=e^{2B}` and the sum is `O_B(log log L)`;
- for `p>L^2`, there are `O(L)` possible distinct prime factors and each contributes `O_B(L^{-2})`.

Hence
\[
\boxed{|G_M(-\eta+it)|\ll_B(\log L)^{O_B(1)}}
\]
uniformly in M.

Because
\[
S\ge\exp((\log L)^2),
\]
the contour shift contributes
\[
S^{-\eta}\le L^{-B}.
\]
After the standard smooth Mellin truncation and zero-free-region bounds, choosing B large enough yields
\[
\boxed{H_M(S)\ll_A L^{-A}.}
\]

This proves precisely the arbitrary-log signed-lift estimate required by G453. The stronger stretched-exponential formula (9) should not be treated as certified uniformly in M without a separate proof.

**Small-conductor verdict: PASS after repair.**

---

## 5. Medium/high conductor: PASS

For `Q>=L^D`, signs may be discarded. If
\[
X,Y\ge L^{2D},
\qquad
R\le\sqrt{XY}L^{-D},
\]
then for every `Q<=R`,
\[
Q^{-1},\quad X^{-1/2},\quad Y^{-1/2},\quad Q/\sqrt{XY}
\ll L^{-D}.
\]
After the O(1) lift harmonic mass and O(L) conductor blocks are restored, one still has arbitrary logarithmic saving by taking D sufficiently large.

No hidden conductor/lift multiplicity appears. **PASS.**

---

## 6. Correct reusable theorem

### Lemma G457-A — repaired G453 signed conductor-lift theorem

For every desired final logarithmic saving A, choose D sufficiently large. On an exact normalized Route183 H4 packet, the conductor-lift core satisfies
\[
\boxed{
\mathcal C(R;X,Y)\ll_A XYL^{-A}
}
\]
provided
\[
\boxed{
X,Y\ge L^{2D},
\qquad
R\le\sqrt{XY}L^{-D},
\qquad
R/L^D\ge\exp((\log L)^2).
}
\]

This is a literature-dependent `proved_lemma` after replacing G453's full-VK excluded-prime claim by the shallow-contour argument above.

Intersecting with Route183's hostile-certified live set gives
\[
\boxed{
\max\{X,Y^{1/2}L^{-C_0}\}<E=R
\le\sqrt{XY}L^{-D}
}
\]
**subject to the three side conditions just displayed and all inherited H4 occupancy guards.**

---

## 7. Does the claimed corridor survive literally?

### Fixed-power answer: YES

Put
\[
X=N^x,\qquad Y=N^y,\qquad E=N^\rho.
\]
All logarithmic side conditions are then automatic, and the exact corridor is unchanged:
\[
\boxed{
\max\{x,y/2\}<\rho<(x+y)/2.
}
\]
It is nonempty iff
\[
\boxed{0<x<y.}
\]
So Route195's fixed-power geometry survives exactly.

### Literal logarithmic answer: NO, repair required

The displayed corridor alone does not imply
\[
E/L^D\ge\exp((\log L)^2).
\]
For instance,
\[
X=L^{4D},\qquad Y=L^{8D},\qquad E=L^{9D/2}
\]
lies strictly between the corridor boundaries for large L, but
\[
E/L^D=L^{7D/2}\ll\exp((\log L)^2).
\]
Thus that logarithmic-edge family is not covered by G453's signed-lift proof.

Therefore the Route195 corridor should be stated with its explicit lower-length guards rather than as an unconditional all-H4 strip.

---

## 8. H4 occupancy/restoration

The conductor split does not change Route183's normalized mass
\[
XY\asymp N/(gAHJ).
\]
Every new family costs only a fixed power of L:

- small conductors: at most `L^D` values after signed-lift cancellation;
- large conductors: O(L) dyadic blocks;
- lift quotient: O(1) harmonic mass per block.

Hence the arbitrary-log core saving restores through the already hostile-certified Route183 outer ledger with no new power loss.

All Route183 occupancy constraints, reduced-residue hypotheses, finite-prime exclusions, and packet-specific sign information remain mandatory. No global H4 polygon follows solely from G457.

---

## 9. Final classification

| Interface | Verdict |
|---|---|
| induced-character multiplicity | **PASS** |
| exact `1/(phi(r)phi(s))` weight | **PASS** |
| survival of `mu(s)` | **PASS** |
| target phase independent of lift s | **PASS** |
| primitive large-sieve `q/phi(q)` normalization | **PASS** |
| resulting `1/Q` conductor factor | **PASS** |
| `sum_{s~S}1/phi(s)<<1` | **PASS** |
| dyadic conductor/lift family restoration | **PASS** |
| excluded-prime uniformity on G453's written full VK shift | **REPAIR** |
| G453 displayed stretched-exponential (9), uniform M | **NOT CERTIFIED AS WRITTEN** |
| arbitrary-log signed-lift estimate under `S>=exp((log L)^2)` | **PASS AFTER REPAIR** |
| medium/high conductor corridor | **PASS** |
| normalized G453 theorem with side conditions | **PASS AFTER REPAIR** |
| naked logarithmic corridor without side conditions | **REPAIR** |
| fixed-power corridor | **PASS UNCHANGED** |
| beyond `E~sqrt(XY)` | **OPEN** |
| Goldbach | **OPEN** |

## Bottom line

G453 is not refuted. Its conductor-lift architecture and fixed-power gain are real. The proof needs one source-level correction at the excluded-prime Euler product, and Route195 must keep the logarithmic side conditions explicit. After that repair, the corridor
\[
\max\{x,y/2\}<\rho<(x+y)/2
\]
remains intact on fixed-power H4 cells.
