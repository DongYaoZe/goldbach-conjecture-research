# G591 TRACE — source/sieve hostile audit of G584 two-prime support bound

Date: 2026-08-31
Durable child: `goldbach-g591-260831`
Logical session: `s_73dc1dcb8c12f007e5ca87da`

## 0. Setup and fence

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G591.md` first. The task is a source/sieve hostile audit of G584's `P/L^2` support bound, not a new whole-route proof attempt.

Hard constraints obeyed:

- fixed adversarial even target `N` throughout;
- no target average;
- physical Möbius/root-number signs are retained until an explicitly positive support count is taken;
- no cancellation is claimed after positivity;
- no Lean/lake;
- no push;
- only `outputs/G591` is written.

The durable child `goldbach-g591-260831` was bound to logical session `s_73dc1dcb8c12f007e5ca87da`.

## 1. Inputs read

Project inputs read directly:

- G584 RESULT/TRACE;
- G562 RESULT;
- G550 RESULT;
- G557 RESULT;
- Route242 hostile-certified macroscopic-J transition component.

Primary source read directly:

Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve*, 13 January 2025, cached at

`outputs/G584/sources/vaughan_selberg_sieve.pdf`.

The primary PDF was rendered and visually inspected at the relevant pages:

- p.47: Example 5, binary Goldbach local root count;
- p.101: Theorem 1 (general Selberg upper-bound sieve);
- p.151: twin-prime dimension-two upper bound with explicit remainder choice;
- p.161: final binary-Goldbach upper-bound/singular-factor display.

Transient renders were placed under `outputs/G591/source_renders/` during the audit and are intended to be removed before final scope freeze.

## 2. Source repair: Example 5 is not the whole theorem needed

G584 cited Vaughan Example 5 for the standard dimension-two scale. Hostile source audit shows that this citation is directionally correct but not logically sufficient for the actual arbitrary-slope pair

\[
L_1(t)=u+bt,\qquad L_2(t)=v+at.
\]

Example 5 is the unit-slope binary-Goldbach model. The correct positive source chain is:

1. Vaughan Theorem 1 (Selberg), which is formulated for a general nonnegative sieve sequence with local density `f(d)` and remainder `R_d`;
2. Vaughan's twin-prime calculation, which proves the dimension-two denominator and controls the Selberg remainder;
3. an independent local root-count audit for the actual two linear forms.

Thus the sieve application survives with a source-interface repair.

## 3. Equality geometry and bounded-shift gcd collapse

At equality write

\[
P=N^\beta,\quad H=N^{\beta-1/2},\quad
R=N^{2\beta-1}=H^2,\quad
G=N^{3/2-2\beta},\quad HRG=P.
\]

The centered incidence is

\[
h_2r_1p_1-h_1r_2p_2=kn,
\]
with prime `n~P` and giant primes `p_i~G`.

Let

\[
A=h_2r_1,\quad B=h_1r_2,\quad g=(A,B).
\]
Since `g<n` on the full fixed-polylog material enlargement, `g|kn` and `(g,n)=1`, hence `g|k`.

The audit also makes explicit that `h_1,h_2` cannot vanish on a nonzero physical shift. If `h_1=0`, then `h_2r_1p_1=kn`; the prime `n` is too large to divide any left factor, contradiction. Likewise for `h_2=0`.

Divide by `g`:

\[
a p_1-b p_2=cn,\qquad (a,b)=1,\quad c=k/g.
\]

## 4. Local-degeneracy repair: `(ab,c)=1`

A potentially dangerous sieve state is a prime dividing both a slope and the determinant factor `c`. It is actually empty on physical giant-prime support.

If `ell|a` and `ell|c`, reducing

\[
a p_1-bp_2=cn
\]
modulo `ell` forces `ell|p_2`, since `(a,b)=1`. But `ell|c|k` is bounded/polylogarithmic while `p_2~G` is a fixed power of `N`, impossible. Symmetrically no prime can divide both `b` and `c`.

Therefore every nonempty packet has

\[
(ab,c)=1.
\]

At `ell=2`, if the two linear forms cover both residue classes then every `t` makes one form even. Since the physical giant primes are eventually >2, such a packet is empty. Hence local admissibility causes no hidden exceptional family.

## 5. Exact local root count

For one integer solution `(u,v)`, all solutions are

\[
p_1=u+bt,\qquad p_2=v+at,
\]
with determinant

\[
au-bv=cn.
\]

For a sieve prime `ell` below `n`, direct congruence analysis gives:

- `rho(ell)=2` if `ell` divides none of `abcn`;
- `rho(ell)=1` if `ell|cn` but `ell` divides neither slope;
- `rho(ell)=1` if `ell` divides one slope (the other slope is invertible and `(ab,c)=1`).

Thus, for small sieve primes,

\[
rho(ell)=2\text{ generically},\qquad rho(ell)=1\text{ only at }ell|abc.
\]

The determinant prime `n` itself has one root, but the Selberg level is chosen much smaller than `n`, so it never enters the small-prime singular product.

## 6. Tiny t-interval audit

The true intersection of the two prime dyadic intervals can be very short or empty. This does not invalidate the upper-bound sieve.

Choose whichever prime coordinate has slope

\[
M=\max(|a|,|b|).
\]
The preimage of that one physical prime interval has length

\[
T_0\asymp G/M
\asymp \frac{Gg}{R\max(|h_1|,|h_2|)}.
\]

Dropping the other prime interval only enlarges the solution family. Therefore sieve on this one-coordinate containing interval.

For `|h_i|\ll H`,

\[
T_0\gg G/(RH)=N^{3-5\beta},
\]
and at the hostile top the exponent tends to `1/12`. On `|h_i|\le HL^{B_h}` one still has

\[
T_0\gg N^{3-5\beta}L^{-B_h}=N^{1/12+o(1)}.
\]

So no physical cell forces a genuinely short sieve interval.

## 7. Selberg theorem application

For

\[
F(t)=L_1(t)L_2(t),
\]
and squarefree `d`, CRT gives

\[
A_d=\frac{\rho(d)}dT_0+R_d,\qquad |R_d|\le\rho(d).
\]

Vaughan Theorem 1 therefore applies. Choose a Selberg level `D` a fixed positive power below `T_0^{1/2}`. The source's twin-prime argument gives ample room for the double remainder term, so it is smaller than the main `T_0/(log T_0)^2` scale.

The only variable exceptional primes are those dividing

\[
2abc.
\]
Their singular correction is bounded by

\[
\prod_{ell|abc,ell>2}\frac{ell-1}{ell-2}
\ll (\log\log N)^{O(1)}.
\]

Since `log T_0~log N` on a fixed beta substrip, the per-form support bound is

\[
\#\{t:L_1(t),L_2(t)\text{ prime}\}
\ll \frac{T_0}{L^2}(\log\log N)^{O(1)}.
\]

No sign or oscillatory cancellation is used.

## 8. h/r/g restoration

For fixed `g`, a positive majorant is enough. For fixed `h`,

\[
\#\{r\asymp R:g|hr\}\ll R(g,h)/g.
\]

The harmonic gcd sum obeys

\[
\sum_{h_1,h_2\le H}
\frac{(g,h_1)(g,h_2)}{\max(h_1,h_2)}
\ll H\tau(g)^2.
\]

This follows by ordering the pair and using

\[
\sum_{h\le x}(g,h)\le x\tau(g).
\]

Hence the contribution of one `g|k` state is

\[
\ll \frac{GHR}{L^2}\frac{\tau(g)^2}{g}
(\log\log N)^{O(1)}.
\]

Since `GHR=P`, summing `g|k` yields

\[
\mathcal I_{n,k}^{\ne0}
\ll
\frac{P}{L^2}(\log\log N)^{O(1)}
\sum_{g|k}\frac{\tau(g)^2}{g}.
\]

For bounded `k` this proves G584's displayed local support bound.

## 9. Polylogarithmic k audit

For one `|k|\le L^{B_k}`,

\[
\sum_{g|k}\frac{\tau(g)^2}{g}
\ll
\prod_{ell|k}(1+C/ell)
\ll (\log\log(3|k|))^{O(1)}.
\]

Thus uniformity in an individual polylogarithmic shift is harmless.

But an absolute union over a whole family of `K` shifts costs a factor `K`. The upper-bound sieve gives no cancellation across `k`, and none is claimed.

## 10. Route125 fixed-log restoration: the main scope correction

G584's `P/L^2` statement is a normalized bounded-shift/per-cell raw support bound.

If the material support is enlarged to

\[
|h|\le HU,\qquad U\le L^{B_h},
\]
then the same coefficient-blind positive count gives, per fixed shift,

\[
\mathcal I_{n,k}(U)
\ll \frac{PU}{L^2}L^{o(1)}.
\]

If a whole shift family of size `K` is also unioned absolutely, the support bound is only

\[
\ll PU K/L^2\cdot L^{o(1)}.
\]

This is not a statement about the best weighted Route125 restoration: smooth Poisson coefficients can decay and Abel summation can save support cardinality. It is a guardrail saying that bare support counting alone does not preserve a naked `L^{-2}` after a polylogarithmic enlargement.

G557 already proves that the complete project restoration exponents `B_eta`, `B_sep`, `B_dyad`, `B_freq`, `B_gcd` are finite but not numerically frozen. Therefore the source-safe parent interpretation is:

- **certified:** the local two-prime support contributes a dimension-two `L^{-2}` ledger factor, up to iterated logs;
- **not certified:** the complete physical packet is literally bounded by `P/L^2` after all Route125 restorations without charging the same fixed-log budget.

## 11. Fixed target and prime n

The fixed adversarial even target `N` is never averaged.

For each fixed prime `n~P`, the determinant is `cn`. The chosen sieve level is much smaller than `n`; also the slopes and `c` are much smaller than `n`. Hence the prime `n` does not create a variable small-prime singular loss.

G591 audits exactly the prime-`n` packet stated by G584. Any upstream prime-power subtraction remains a separate inherited restoration item.

## 12. Sign discipline

The residual Möbius sign survives algebraically on the nonzero-shift family, but the Selberg sieve is a positive support estimate. After invoking it, G591 does not claim cancellation from

- `mu(r_1)mu(r_2)`;
- root-number/Gauss phases;
- the sign of `k`;
- summing different shifts;
- summing exceptional local states.

A future `L^{-delta}` beyond the sieve scale must be proved before positivity or by a theorem that genuinely retains these signs/phases.

## 13. Diagnostic checker

`outputs/G591/checker.py` was used only diagnostically.

The first execution attempted to import `sympy`, which is unavailable in the local workbuddy Python environment. The checker was immediately repaired to use a small built-in prime generator; this infrastructure hiccup produced no mathematical conclusion.

Final output:

`CHECK=PASS local_root_checks=74196 harmonic_gcd_majorants=120`

It checks the local root-count formula on exact finite configurations and verifies finite harmonic-gcd majorants. The proof of the lemmas is symbolic above.

## 14. Source hashes

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- task G591: `c5ed722784ee52e8ce40431f179f77334e6cb92f99abee06f2b6b2821e539a3b`;
- G584 RESULT: `90593ea070cb4295c16f359d6e54232490a39136c8a8d76b98a634c5203c3a44`;
- G584 TRACE: `a9e334b398a6c1ff2bf84078d6609e9a80b23579e0a7e1b132dd145e8175a4db`;
- G562 RESULT: `eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`;
- G550 RESULT: `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`;
- G557 RESULT: `609b082f485500efec97a84043afe0b09bbcb31d14c401f9174e3be84ba889c0`;
- Route242: `c2063d5eed69fd6595eead5ac313016dd6c14d42186bf8ca9682569e00f220dd`;
- Vaughan Selberg-sieve PDF: `8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

## 15. Freeze and validation

**PASS WITH SOURCE REPAIR + SCOPE RESTRICTION.**

The G584 `P/L^2` dimension-two support scale is mathematically legitimate on each normalized nonzero-shift equality cell. Determinant/local primes, tiny physical intersections, bounded/polylogarithmic `k`, fixed prime `n`, and the h/r/g restoration do not destroy it. The correction is that the complete Route125 packet must still charge its fixed-log restoration budget; the naked `P/L^2` cannot be promoted globally from support counting alone.

Transient PDF page renders used for visual primary-source checking were removed before final scope freeze.

Final frozen `RESULT.md` SHA-256:

`5442ffed8ca0111cd1e8699f32968a9f980e473e4dbaf05897c0886bb8a381d0`

Validation before durable completion:

- `RESULT.sha256` written;
- `RESULT.md` marked read-only;
- UTF-8 decode PASS, zero U+FFFD and zero NUL bytes;
- zero trailing-whitespace lines in RESULT/TRACE;
- checker PASS;
- `git diff --check -- outputs/G591` PASS;
- targeted secret scan on `outputs/G591` returned no findings;
- child-owned final working files are `RESULT.md`, `TRACE.md`, `RESULT.sha256`, and the diagnostic `checker.py`.

Durable completion succeeded:

- child: `goldbach-g591-260831`;
- durable status: `completed`;
- completion ref: `sha256:5442ffed8ca0111cd1e8699f32968a9f980e473e4dbaf05897c0886bb8a381d0`;
- unresolved child spawn fences before completion: none.

Goldbach remains OPEN.
