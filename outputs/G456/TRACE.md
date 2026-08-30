# G456 TRACE — blind hostile duplicate of the H4 signed conductor-lift corridor

Date: 2026-08-30
Durable child: `goldbach-g456-260830`
Logical session: `s_e3904a30a2f12131c2a244ab`
Status: hostile audit complete; Goldbach OPEN.

## 0. Blindness and source fence

The task required a blind provisional derivation before reading:
- `outputs/G443`;
- `outputs/G453`;
- `synthesis/PARENT_ROUTE_192*`;
- `synthesis/PARENT_ROUTE_195*`.

That fence was obeyed. The blind derivation was written to `PROVISIONAL.md`, then frozen read-only and hashed before any forbidden source was opened.

Frozen provisional SHA-256:

`920af12b0522f139a43696a9f0984834a85f6a65442f1d35085e14b2a76cc88f`

Blind inputs used:
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- Route171, SHA-256 `2bf22971fe80ed61bdd31caecd7dc89fb80f4ec83327c1be651b8c1bc1eaaaef`;
- Route183, SHA-256 `c0529e5cd7ef25c8665ed83a5c8578dd957f0c3cdb22083e50dea7a714c3b679`;
- Montgomery–Vaughan, *The Large Sieve*, archived under `outputs/G456/sources/montgomery_vaughan_large_sieve.pdf`, SHA-256 `720058876b871e8d1fef22acb285550a227ae9e3b1bedaa042f6d62f3299e8b9`;
- Kevin Ford, *Zero-free regions for the Riemann zeta function*, arXiv:1910.08205, archived under `outputs/G456/sources/ford_zero_free_1910.08205.pdf`, SHA-256 `df92c2e7fd3aa54634258c4e803c63c4eaea210c5b3faab1abcb7128700194f4`.

The archived Ford source states a Vinogradov–Korobov zero-free region of the form
\[
1-\beta\gg (\log |t|)^{-2/3}(\log\log |t|)^{-1/3},
\]
and also a classical de-la-Vallee-Poussin type region. Only the existence and strength of such a zero-free strip are used below.

## 1. Route171/183 normalized packet

Route183 gives
\[
Ek+A_0nJu=C,
\]
with exact signs
\[
\mu(F)\mu(E)\mu(J)\mu(n)\mu(u),
\]
and scales
\[
X\asymp\frac{V}{HJ},
\qquad
Y\asymp\frac{N}{gAV},
\qquad
XY\asymp\frac{N}{gAHJ}.
\]
For fixed normalized outer data the reduced congruence is
\[
nu\equiv a\pmod E,
\qquad (a,E)=1,
\]
after absorbing the fixed unit `A_0J` into the residue. The remaining finite-prime exclusion can be represented by a fixed outer integer `B=N^{O(1)}`.

Route183 already deletes
\[
E\le X
\quad\text{or}\quad
E\le Y^{1/2}L^{-C_0},
\qquad L=\log N.
\]
Therefore any genuinely new conductor-lift corridor must lie in
\[
\boxed{E>\max\{X,Y^{1/2}L^{-C_0}\}.}
\tag{1}
\]

This `E>X` barrier was omitted in my blind provisional corridor statement; it is a real statement-level repair, not an analytic failure.

## 2. Exact conductor decomposition

Because `mu(E)` is present, only squarefree `E` contributes. Expand the reduced product congruence:
\[
1_{nu\equiv a\ (E)}
=
\frac1{\phi(E)}\sum_{\chi\bmod E}\overline\chi(a)\chi(n)\chi(u).
\]
Let `r` be the primitive conductor of `chi` and write
\[
E=rs.
\]
For squarefree `E`, `(r,s)=1`, and there is a unique primitive character `chi* (mod r)` inducing `chi`, with
\[
\chi(m)=\chi^*(m)1_{(m,s)=1}.
\]
The reduced target phase satisfies
\[
\overline\chi(a)=\overline{\chi^*}(a\bmod r),
\]
so it is independent of the lift quotient `s`.

The modulus sign and orthogonality weight split exactly:
\[
\boxed{
\frac{\mu(E)}{\phi(E)}
=
\frac{\mu(r)}{\phi(r)}
\frac{\mu(s)}{\phi(s)}.
}
\tag{2}
\]

A finite exact checker verified (2) on 2,825 squarefree conductor/lift divisor pairs with `E<1000`.

The theorem-facing conductor-lift family is therefore
\[
\sum_{rs\asymp R}
\frac{\mu(r)\mu(s)}{\phi(r)\phi(s)}
\sum_{\chi\bmod r}^{*}\overline{\chi}(a)
U_{\chi,s}(X)N_{\chi,s}(Y),
\tag{3}
\]
where the `s`-coprimality restrictions occur inside the coefficient sequences.

## 3. Primitive large-sieve normalization

The primitive multiplicative large sieve has the standard source normalization
\[
\sum_{r\le Q}\frac r{\phi(r)}
\sum_{\chi\bmod r}^{*}
\left|\sum_m a_m\chi(m)\right|^2
\ll (L_0+Q^2)\sum_m|a_m|^2
\]
for a sequence on an interval of length `L_0`.

On a dyadic primitive-conductor block `r~Q`, the H4 character weight is `1/phi(r)`, not `r/phi(r)`. Since
\[
\frac1{\phi(r)}\asymp \frac1Q\frac r{\phi(r)},
\]
Cauchy plus the primitive large sieve gives, for each fixed lift `s`,
\[
\boxed{
B(Q)
\ll
L^{O(1)}
\frac{\sqrt{XY(Q^2+X)(Q^2+Y)}}{Q}.
}
\tag{4}
\]

This `1/Q` is the critical normalization. Forgetting it gives the wrong frontier.

The coprimality restrictions `(u,s)=(n,s)=1` only reduce the `L^2` norms. Also
\[
\sum_{s\asymp S}\frac1{\phi(s)}\ll1,
\tag{5}
\]
so medium/large conductor lift families may be restored absolutely without a power loss. The checker numerically gives dyadic sums approaching about `1.3472`, consistent with (5).

Relative to the local mass `XY`, (4) implies
\[
\frac{B(Q)}{XY}
\ll L^{O(1)}
\left(
\frac1Q+rac1{\sqrt X}+rac1{\sqrt Y}+rac Q{\sqrt{XY}}
\right).
\tag{6}
\]
The algebraic inequality behind (6) was independently checked on a broad numerical grid.

Thus, once
\[
Q\ge L^D,
\qquad X,Y\ge L^{2D},
\qquad R\le\sqrt{XY}L^{-D},
\tag{7}
\]
every dyadic primitive-conductor block `Q<=R` is arbitrary-logarithmically small after choosing `D=D(A)` large enough.

The final term in (6) shows the architecture stops sharply at the joint root `sqrt(XY)`: the primitive `s=1` block already loses `R/sqrt(XY)` beyond it.

## 4. Small primitive conductors and the signed lift

For `r<=L^D`, absolute lift restoration would leave the `1/Q` term of (6) unsaved. Instead interchange the lift sum first.

For fixed `r,chi*,u,n` and the inherited finite-prime conditions, the lift is a smooth dyadic sum
\[
H_K(S)
=
\sum_{s\asymp S\atop(s,K)=1}
\frac{\mu(s)}{\phi(s)}F(s/S),
\qquad
K=runB=N^{O(1)}.
\tag{8}
\]
Its exact Dirichlet series is
\[
\mathcal F_K(z)
=
\sum_{(s,K)=1}\frac{\mu(s)}{\phi(s)s^z}
=
\prod_{p\nmid K}
\left(1-\frac{p^{-z}}{p-1}\right).
\tag{9}
\]
Factor
\[
\boxed{
\mathcal F_K(z)=\zeta(1+z)^{-1}G_K(z),
}
\tag{10}
\]
where
\[
G_K(z)
=
\prod_{p\nmid K}
\frac{1-p^{-z}/(p-1)}{1-p^{-1-z}}
\prod_{p\mid K}(1-p^{-1-z})^{-1}.
\tag{11}
\]
The first quotient has no uncancelled `1/p` term; the primes dividing `K` cost only polylogarithmic Euler mass for `K<=N^{O(1)}`. The prime `2` creates no pole: it either contributes an additional zero or a finite removed Euler factor.

Using a smooth Mellin inversion and a zero-free contour for `zeta(1+z)`, one gets the standard weighted Mertens estimate
\[
H_K(S)
\ll L^{O(1)}
\exp\{-c(\log S)^{3/5}(\log\log S)^{-1/5}\},
\tag{12}
\]
uniformly for the present `K`.

A clean sufficient gate, used by G453, is
\[
\boxed{
S\ge T_0:=\exp((\log L)^2),
}
\tag{13}
\]
which implies `H_K(S)<<_A L^{-A}` for every fixed `A`.

The Vinogradov–Korobov exponent in (12) permits a somewhat smaller optimized `T_0`, roughly
\[
\log T_0\gg_A
(\log L)^{5/3}(\log\log L)^{1/3},
\]
but this optimization is not needed to certify the corridor. G456 retains the simpler hostile-safe gate (13).

For all `r<=L^D`, the smallest lift is `S~R/r`, so the exact sufficient small-conductor condition is
\[
\boxed{
R/L^D\ge T_0.
}
\tag{14}
\]
This is more precise than my blind provisional's stronger condition forcing `Y>=exp(C(loglog N)^2)`.

## 5. Exact normalized corridor

Combining the small and medium/large conductor pieces gives:

For every desired saving `A>0`, choose `D=D(A)` sufficiently large. Then the complete normalized conductor family is
\[
\boxed{
\mathcal C(R;X,Y)\ll_A XYL^{-A}
}
\tag{15}
\]
provided
\[
\boxed{
X,Y\ge L^{2D},
\qquad
R/L^D\ge T_0,
\qquad
R\le\sqrt{XY}L^{-D}.
}
\tag{16}
\]

Intersecting with the actual Route183 live side (1), the exact hostile-safe new corridor is
\[
\boxed{
\max\left\{
X,
Y^{1/2}L^{-C_0},
L^D T_0
\right\}
< E\asymp R
\le
\sqrt{XY}L^{-D},
}
\tag{17}
\]
subject to `X,Y>=L^{2D}` and fixed positive logarithmic margins.

G453/Route195 box the cleaner expression
\[
\max\{X,Y^{1/2}L^{-C_0}\}<E\le\sqrt{XY}L^{-D}
\]
while explicitly stating the lower-size conditions separately. This is valid, but (17) is the exact single-line version required by the hostile audit.

The corridor is nonempty exactly when the upper endpoint clears all lower gates. In particular one needs
\[
Y>X L^{2D},
\tag{18}
\]
from the `E>X` barrier, and enough total product mass to clear the small-lift gate:
\[
\sqrt{XY}>L^{2D}T_0.
\tag{19}
\]
There is also the comparison with the residual-root logarithmic margin. These conditions explain why a subpower `X` can make the corridor disappear even though the formal joint root exceeds `sqrt Y`.

At fixed powers
\[
X=N^x,
\quad Y=N^y,
\quad E=N^\rho,
\]
all logarithmic gates vanish asymptotically and (17) reduces to
\[
\boxed{
\max\{x,y/2\}<\rho<(x+y)/2.
}
\tag{20}
\]
The checker verified on 10,411 rational `(x,y)` pairs that this interval is nonempty exactly when
\[
\boxed{0<x<y.}
\tag{21}
\]

## 6. Full H4 outer restoration

The normalized theorem already sums the entire `E` family:
- in the small-conductor sector the `s` lift is summed with its signed `mu(s)/phi(s)` weight;
- in medium/large conductors the primitive `r` family is summed by the large sieve and the lift family by (5).

Therefore no later `#E`, `#r`, or `#s` factor is legal or necessary.

The local mass is precisely
\[
XY\asymp\frac{N}{gAHJ}.
\]
This is the same normalized mass used in hostile-certified Route183. The remaining outer `g,A,H,J` and semigroup/gcd ledger is therefore inherited unchanged: choose the local exponent `A` with spare logarithmic room and Route183's reciprocal Euler/harmonic restoration yields
\[
\boxed{
\mathcal T_{H4}^{\rm conductor\ corridor}(N)
\ll_S N L^{-S}
}
\tag{22}
\]
for every prescribed `S`, on packets satisfying (16)--(17).

The target `N` is fixed throughout. Character orthogonality and all large-sieve/zero-free inputs average only over moduli/conductors, never over Goldbach targets.

## 7. Post-freeze comparison

After the blind provisional was frozen, I read:
- G443 RESULT, SHA-256 `deff0eb25e79db750c4d0ed190b81e74dc0fe62c03f99702e011662ba5aa3d2e`;
- G453 RESULT, SHA-256 `7cd84ec47a2dcafc0fff09390628e5dad87bad036384634dc990dd1956089c33`;
- G453 TRACE, SHA-256 `bd1ae8c9cbe2d77ab101f59ae9ef885f7673dc269cf4bd4e4c2d05929f68390a`;
- Route192, SHA-256 `dd90cca620247615716036c3e2ff572704e76c3590b77b9cc31a9800192705d0`;
- Route195, SHA-256 `578746372bb1831d5071922513284427225204cb985a78b34a95c982e8e8f5f2`.

G443's negative certificate is not contradicted: it correctly identified imprimitive conductor repetition as the missing issue but did not exploit the low-conductor/high-conductor split. G453 supplies exactly that split. Medium/high conductors may pay lifts absolutely because of (5), while only `r<=L^D` needs the retained lift sign.

My blind derivation independently recovered the same key identities and large-sieve normalization. Two corrections were made after comparison:
1. restore the inherited live barrier `E>X` in the corridor lower endpoint;
2. replace my unnecessarily strong `Y` subpower lower bound by the exact lift gate `E/L^D>=T_0`, together with `X,Y>=L^{2D}`.

Neither repair shrinks the fixed-power corridor (20).

## 8. Classification

- exact conductor decomposition and sign `mu(r)mu(s)`: **proved_lemma**;
- primitive large-sieve normalization and joint-root upper barrier: **literature-dependent proved_lemma**;
- exact coprime `mu(s)/phi(s)` Dirichlet series: **proved_lemma**;
- small-conductor arbitrary-log lift cancellation: **literature-dependent proved_lemma** using a zeta zero-free region;
- full normalized corridor (16)--(17): **PASS**;
- full H4 outer restoration on that corridor: **PASS**, inherited from Route183 after verifying no second modulus-family factor remains;
- Route195/G453 substantive claim: **PASS**, with the exact lower gates kept explicit;
- extension beyond `E~sqrt(XY)`: **OPEN**; the primitive `s=1` family already saturates ordinary large-sieve energy;
- Goldbach conjecture: **OPEN**.

No Lean/lake. No push.
