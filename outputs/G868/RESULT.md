# G868 RESULT — hostile audit of G825 full descendant and logarithmic ledger

Date: 2026-09-01 (+08:00)

## Verdict

\[
\boxed{\textbf{PASS on G825's full-}H\textbf{ power repair; NO certified spare logarithm for the full M2 packet.}}
\]

The hostile audit confirms G825's main structural theorem: on every legal separated pre-`h`-Poisson M2 tensor cell, one Cauchy in one physical prime followed by complete additive Parseval recovers the entire material factor `H`.  The small-divisor complement is fixed-power negligible.  The lift family does not re-create an `H` loss.

The logarithmic conclusion can now be made sharper than G825 stated it.

1. For bounded normalized prime-indicator localizers, the two prime `L^2` norms supply exactly one net prime-density factor
   \[
   \frac1{\log P}.
   \]
   They do **not** supply `1/(log P)^2`, because both prime norms are square-rooted in the one-sided Cauchy/Parseval estimate.

2. The original macroscopic Route125 physical weight contributes
   \[
   \frac{\log b\,\log f}{\log(mf)}\asymp \log N=L.
   \]
   Since `P=Q^beta`, `Q=N^(1/2)` on M2,
   \[
   \log P=\frac\beta2 L,
   \qquad
   \frac{L}{\log P}=\frac2\beta\asymp1
   \]
   uniformly on `4/7<beta<7/12`.  Thus the **clean arithmetic core lands exactly at `Q^2`, with log exponent zero**.

3. There is no hidden logarithmic loss in the large-divisor coefficient restoration.  G825 bounded it by `sqrt(r) r/phi(r)`.  For squarefree `r` one has the sharper exact identity
   \[
   \sum_{d\mid r}\frac{\sqrt d}{\phi(r/d)}
   =\sqrt r\prod_{p\mid r}\left(1+\frac1{\sqrt p(p-1)}\right)
   \ll \sqrt r,
   \tag{868.1}
   \]
   because the infinite Euler product converges absolutely.  Hence even the possible `log log r` nuisance disappears.

4. The inducing-lift family is also absolutely summable after retaining the `r=Q/s` scale.  The clean large-shell global bound before the Route125 macroscopic logarithm is
   \[
   \ll \frac{Q^2}{\log P}
   \sum_{s\ge1}\frac1{s^{3/2}\phi(s)}
   \ll \frac{Q^2}{\log P}.
   \tag{868.2}
   \]
   Therefore lifts do not consume the prime-density logarithm.

5. The remaining tensor/Fourier/Mellin localization, dyadic endpoint/Abel restoration and exact target/numerator/coprimality cell bookkeeping are certified only with a **fixed positive polylogarithmic budget**.  They provide no negative logarithm.  Consequently the rigorous whole-packet statement presently remains
   \[
   \boxed{\mathcal B_{M2}^{(825)}\ll Q^2L^{O(1)},}
   \tag{868.3}
   \]
   not `Q^2 L^{-delta}`.

So there are two levels of conclusion:

\[
\boxed{\text{unit-normalized clean arithmetic ledger: }Q^2\quad\text{exactly at the M2 wall},}
\]

while

\[
\boxed{\text{fully restored theorem currently certified: }Q^2L^{O(1)}.}
\]

There is therefore **no spare full-packet logarithm already hidden in G825**.  Any `L^{-delta}` must come from a genuinely new source: sparsity/cancellation across the conductor family, nontrivial sampling of the `p_2` inverse residues instead of enlargement to all residues, centered reduced-frequency cancellation, or another signed structure retained before positivity.

A genuine spare logarithm does occur on certain sparse subfamilies, most notably the prime-conductor slice already frozen in G679.  That does not solve the full packet because G825's near-primitive family ranges over all squarefree primitive conductors and its full restoration has no global `1/log Q` sparsity factor.

G824 became frozen/hash-valid before the G868 dependency gate and is admissible; its direct Bettin--Chandee/Wright branch still leaves a fixed-power top-shell deficit and supplies no missing global logarithm.  G830 is still unfinished at this gate and was not used positively.

M2 remains OPEN.  Binary Goldbach remains OPEN.

---

## 1. Dependency gate and chronology

The G868 task explicitly singled out G824 and G830 because both were unfinished at dispatch.

At the G868 dependency gate:

- `outputs/G824/RESULT.md` is read-only and its SHA-256 matches `outputs/G824/RESULT.sha256`:
  `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`.
  G824 is therefore admissible frozen evidence.
- `outputs/G830/RESULT.md` exists, but `RESULT.sha256` and `TRACE.md` do not, and the result is writable.  G830 remains provisional and is excluded from every positive inference in G868.

Frozen/hash-valid inputs actually used in the audit are G418, G571, G679, G718, G742, G789, G790, G794, G825 and G826.  G824 is used only as an admissible cross-check that a separate direct joint BC/Wright route does not add the missing logarithm.  No external theorem is newly imported positively in G868; all new positive statements below are elementary consequences of the frozen packet plus exact summation identities.

---

## 2. Frozen G825 local theorem

On one fixed legal separated tensor, fixed `(r,s,d)` and inherited unit/mask state, G825 has

\[
S_d
=
\sum_{p_2}b_2(p_2)
\sum_{h,p_1}a_hb_1(p_1)
 e_d(C_dh\overline{p_1p_2}),
\]

with

\[
P=Q^\beta,
\qquad H=Q^{2\beta-1},
\qquad P^2=QH,
\qquad \frac47<\beta<\frac7{12}.
\tag{868.4}
\]

For `d>C_*HP`, the maps

\[
(h,p_1)\mapsto h\overline{p_1}\pmod d,
\qquad
p_2\mapsto C_d\overline{p_2}\pmod d
\]

are injective on the physical boxes.  One Cauchy in `p_2`, enlargement of the sampled nonnegative second moment to all `a mod d`, and complete additive Parseval give

\[
|S_d|\le \sqrt d\,\|a\|_2\|b_1\|_2\|b_2\|_2.
\tag{868.5}
\]

This part is exact and uses no external analytic theorem.

For bounded smooth prime-indicator localizers,

\[
\|a\|_2\ll H^{1/2},
\qquad
\|b_i\|_2^2\ll \frac P{\log P}
\tag{868.6}
\]

before the fixed tensor/localizer seminorm budget is restored.  Hence

\[
\boxed{
|S_d|\ll \frac{P\sqrt{Hd}}{\log P}.
}
\tag{868.7}
\]

This is the correct clean prime-density ledger.  The two prime variables together yield one, not two, negative logarithms.

---

## 3. New hostile sharpening: divisor-shell restoration costs no logarithm

G825 used

\[
\sum_{d\mid r}\frac1{\phi(r/d)}=\frac r{\phi(r)}
\]

together with `sqrt(d)<=sqrt(r)`.  That is sufficient for the power theorem but unnecessarily pays an `r/phi(r)` nuisance.

Because the physical `mu(r)` restricts to squarefree `r`, put `e=r/d`.  Then

\[
\begin{aligned}
\sum_{d\mid r}\frac{\sqrt d}{\phi(r/d)}
&=\sqrt r\sum_{e\mid r}\frac1{\sqrt e\,\phi(e)}\\
&=\sqrt r\prod_{p\mid r}
\left(1+\frac1{\sqrt p(p-1)}\right).
\end{aligned}
\tag{868.8}
\]

Moreover

\[
\sum_p \frac1{\sqrt p(p-1)}<\infty,
\]

by comparison with `sum_n n^(-3/2)`.  Therefore

\[
\prod_p\left(1+\frac1{\sqrt p(p-1)}\right)<\infty
\]

and (868.1) follows uniformly in `r`.

Combining (868.7) and (868.8), the entire large-divisor shell for one fixed `(r,s)` satisfies the sharper clean estimate

\[
E_{r,s}^{\rm large}
\ll
\frac{P\sqrt{Hr}}{\log P}.
\tag{868.9}
\]

Since the exact lift decomposition has

\[
r\asymp Q/s,
\]

we obtain

\[
\boxed{
E_{r,s}^{\rm large}
\ll
\frac{P^2}{\sqrt s\,\log P}.
}
\tag{868.10}
\]

Thus neither proper divisor shells nor the near-primitive `r/phi(r)` factor consume any fixed power of `log N` in the clean G825 estimate.

---

## 4. Lift/conductor family: absolute constant, not a log wall

The physical pre-Poisson restoration has the form

\[
H^{-1}
\sum_{s\le L^B}\frac1{\phi(s)}
\sum_{r\asymp Q/s}\mu(r)E_{r,s}.
\tag{868.11}
\]

For an upper bound there are at most `O(Q/s)` possible `r` in the dyadic range.  Using (868.10),

\[
\begin{aligned}
|\mathcal B_{\rm large}^{\rm clean}|
&\ll
H^{-1}
\sum_{s\le L^B}
\frac1{\phi(s)}\frac Qs
\frac{P^2}{\sqrt s\log P}\\
&=
\frac{Q^2}{\log P}
\sum_{s\le L^B}\frac1{s^{3/2}\phi(s)}.
\end{aligned}
\tag{868.12}
\]

The last series is absolutely convergent even without the polylogarithmic cutoff, since `phi(s)>=1` gives

\[
\sum_{s\ge1}\frac1{s^{3/2}\phi(s)}
\le
\sum_{s\ge1}s^{-3/2}<\infty.
\tag{868.13}
\]

Hence (868.2) follows.  The exact mask `(h,s)=1` and inherited unit masks only remove terms from the relevant `L^2` norms and therefore cannot worsen this upper bound.

This eliminates the lift family as a candidate source of a hidden positive logarithm at the clean arithmetic level.

---

## 5. Small divisors remain arbitrary-log negligible

G825's complementary shell `d<=C_*HP` has

\[
E_{r,s}^{\rm small}
\ll
P^2Q^{5\beta-3+o(1)}
\tag{868.14}
\]

up to the fixed polylogarithmic lift/localizer factors.  On M2,

\[
5\beta-3\le-\frac1{12}
\]

at the upper endpoint and equals `-1/7` at the lower endpoint.  Restoring the `r,s` family and the Route125 macroscopic logarithm cannot consume a fixed power `Q^{-1/12+o(1)}`.  Therefore the small-divisor side is `O_A(Q^2L^{-A})` for any prescribed fixed `A` after increasing `N` sufficiently.

So the logarithmic wall is entirely a large-divisor phenomenon.

---

## 6. Exact prime-density versus Route125 log ledger

G418 already isolated the key physical logarithm.  The Route125 coefficient on the macroscopic M2 support contains

\[
W_{125}
=\frac{\log b\,\log f}{\log(mf)}
\asymp L.
\tag{868.15}
\]

The clean G825 large-divisor theorem supplies only

\[
\frac1{\log P}.
\]

Since

\[
Q=N^{1/2},\qquad P=Q^\beta,
\]

we have

\[
\log P=\frac\beta2L.
\tag{868.16}
\]

Therefore

\[
\frac{W_{125}}{\log P}
\asymp
\frac L{(\beta/2)L}
=\frac2\beta,
\tag{868.17}
\]

a bounded positive constant on every compact M2 beta-strip and indeed uniformly over the endpoint interval in question.

Combining (868.2) and (868.17), the unit-normalized clean arithmetic packet is

\[
\boxed{
\mathcal B_{\rm large}^{\rm clean+physical\ weight}
\ll Q^2.
}
\tag{868.18}
\]

This is an **exact logarithmic boundary statement**: there is no `L^{-1}` left after the known physical weight is restored.

The conclusion is consistent with the independent frozen G679 prime-density audit, which had already identified the generic near-primitive packet as requiring one new negative logarithm.

---

## 7. Tensor/Mellin cells and fixed endpoint logs

The G825 proof needs separation because the complete Parseval function `T_d(a)` must be independent of the sampled outer prime `p_2`.  G418 certifies the required transformed Route125 weight as a

`L^C`-controlled tensor Fourier/Mellin superposition

of products of one-variable weights in `(q,h,p_1,p_2)`, with arbitrary-power tail.  Sharp prime/frequency endpoints are handled by Abel summation.  The normalized derivative/seminorm bounds are only certified polylogarithmically.

Therefore the current proof must restore a fixed tensor/localizer/endpoint norm budget

\[
L^{C_{TM}}
\tag{868.19}
\]

for some fixed project-dependent `C_TM>=0`.  Nothing in the frozen interface proves `C_TM<0`, and no second prime-density logarithm is available to pay it.

This yields the rigorous full separated-weight statement

\[
\mathcal B_{\rm large}
\ll Q^2L^{C_{TM}+O(1)},
\tag{868.20}
\]

which is exactly G825's safe `Q^2L^{O(1)}` formulation.

It would be incorrect to reinterpret the `L^C` tensor nuclear norm as a negative saving.  A future direct vector-valued Parseval theorem for the genuinely nonseparable physical weight could possibly reduce this bookkeeping cost, but that theorem is not already contained in G825.

---

## 8. Full descendant audit and the no-double-count rule

The word “descendant” has two coordinate meanings in the maintained M2 route, and they must not be multiplied together.

### 8.1 Pre-`h`-Poisson G825 coordinates

G742/G794 place G825 on a fixed legal lift/target/numerator/coprimality/tensor cell before `h`-Poisson.  The corresponding exact cell coefficients and masks are external linear data.  Summing the pre-Poisson cell partition carries only its already-declared fixed polylogarithmic budget.

### 8.2 Post-`h`-Poisson G571/G718/G789 coordinates

After exact mask-aware Poisson, the same physical packet is reparameterized by variables such as `(A,t,c,v,g,w,D)` and then by active divisors `D=xy`.  G794 explicitly warns that these post-Poisson descendants must **not** be multiplied on top of the pre-Poisson packet as an independent cardinality family.  G826 proves the exact bridge: G790/G825's coherent divisor `d` is the true incidence modulus `D`, its complement is the projector factor `v`, and one coherent composite `D` shell fans into the `x|D` active states only after Poisson/centering.

Thus a “full descendant restoration” of G825 means one of two legal things:

- stay pre-Poisson and sum the exact original cell coefficients once; or
- transport the entire coherent shell through G826's exact Poisson identity and then use the post-Poisson weights once.

Doing both is double counting.

If one nevertheless asks for the absolute post-Poisson state budgets, G789 proves that the `v,g,w` factors are absolutely summable while `A,t,c` are at worst fixed harmonic logarithms.  Those are nonnegative bookkeeping costs, not spare negative logarithms.  They therefore cannot change the G868 conclusion.

---

## 9. Endpoint masks and one-count chronology

The hostile sign/mask audit passes.

1. `N` remains fixed and adversarial throughout.
2. The inherited `(h,s)=1` mask is retained in `a_h`; it only reduces `||a||_2`.
3. Unit/coprimality masks on the physical primes only reduce prime support; no lost state is reinserted later.
4. Cauchy is used once, in one physical prime.
5. The `(h,p_1)` coefficient phases/signs are spent in the Parseval `L^2` norm and are never reused.
6. The outer `mu(r)` sign is not used to produce the H gain.  If `r` is restored by absolute values, that sign is spent at that point and not reused.
7. Divisor shells are restored after each large shell has the Parseval gain.  Formula (868.8) restores them once.
8. The post-Poisson Ramanujan sign `mu(w)` from G718 is not an old inducing-lift Möbius sign and is not inserted into the pre-Poisson G825 ledger.
9. Prime factors are counted once; `p_1,p_2` symmetry does not authorize adding the two symmetric Cauchy proofs.

No endpoint mask creates a fixed `1/log N` gain.  Sharp support endpoints are part of the fixed Abel/localizer budget.

---

## 10. Sparse subfamilies versus the full conductor family

There **is** a real spare logarithm on some restricted conductor subfamilies.  Frozen G679 already proves the prime-conductor benchmark: prime-conductor sparsity contributes an additional `1/log Q`, while the two-prime coefficient contributes `1/log P`; the physical Route125 logarithm consumes one of these, leaving a literal negative log on that slice.

This does not globalize to G825.  The G825 restored near-primitive family is not restricted to prime `r`; it contains the full squarefree conductor family.  The full G825 upper bound therefore has no available global prime-conductor counting factor `1/log Q`.  The surviving physical `mu(r)` could in principle create cancellation across that full family, but G825 deliberately does not use it.  Such cancellation would be a new theorem, not an already-present ledger saving.

Hence the correct global statement is:

\[
\boxed{\text{spare log on special sparse slices: YES; spare log in the full G825 packet: NO.}}
\]

---

## 11. G824 and G830 gate

G824 is now admissible and was checked after its freeze.  Its direct joint Bettin--Chandee/Wright analysis confirms that keeping `h` coherent is structurally correct, but its literal top shell still lies above critical by a fixed power.  It therefore cannot be appended to G825 as a missing logarithmic correction.

G830 is not frozen/hash-valid at the G868 dependency gate and is excluded.  No statement in G868 depends on it.

---

## 12. What G868 proves

### Proved / hostile-certified

- G825's one-sided Cauchy + complete Parseval full-`H` recovery survives the full physical power ledger.
- the two prime `L^2` norms give exactly one clean `1/log P` factor;
- the large-divisor shell restoration sharpens to `O(sqrt(r))` with **no** `r/phi(r)` logarithmic nuisance;
- retaining `r~Q/s` makes the lift restoration absolutely convergent and costs no logarithm;
- the small-divisor shell is fixed-power negligible and hence arbitrary-log negligible;
- the Route125 macroscopic `+L` factor exactly consumes the clean `1/log P` because `log P~L`;
- G571/G718/G789 descendants are a post-Poisson reparameterization, not an additional family to multiply on top of G825;
- exact masks only shrink the positive norm bounds;
- no global `L^{-delta}` is already present in the G825 theorem.

### Not proved

- a negative logarithm for the unrestricted squarefree-conductor family;
- cancellation from the surviving `mu(r)` family;
- a direct nonseparable tensor theorem removing the current `L^{O(1)}` localizer budget;
- a sampling theorem recovering density from the sparse inverse-prime sample instead of enlarging to all residues;
- full deletion of the corrected G789/G791 hard collar;
- M2 deletion or Goldbach.

---

## 13. Diagnostic checks

`outputs/G868/CHECKER.py` verifies only finite sanity checks:

- `5 beta-3<=-1/12` at the M2 upper edge;
- `(log N)/(log P)=2/beta` is a bounded constant across the M2 interval;
- the partial divisor Euler product through `200000` primes is about `3.07075`, consistent with the proved absolute convergence;
- the partial lift series through `100000` is about `1.63951`, consistent with absolute convergence.

These computations are diagnostic only.  The convergence and ledger statements above are proved analytically.

---

## Parent-facing conclusion

G825 is a real structural advance and survives hostile full-family power restoration.  The audit does **not** find a hidden extra logarithm that would finish M2.

The clean large-divisor Parseval packet has one prime-density factor `1/log P`.  Proper divisor shells can actually be restored with an absolute constant by (868.8), and the exact lift family is absolutely summable by (868.12), so neither is the logarithmic wall.  But the physical Route125 coefficient is `~log N`, and `log P=(beta/2)log N`; it consumes that one negative log exactly.  The clean arithmetic core therefore lands at `Q^2`, not `Q^2/log N`.  The fully legal tensor/Mellin/localizer and cell restoration is only certified with a fixed `L^{O(1)}` budget, so the present theorem remains `Q^2L^{O(1)}`.

A spare logarithm exists on sparse pieces such as prime conductors, as already seen in G679, but the unrestricted squarefree-conductor packet has no such global sparsity factor.  The next successful step must create a genuinely new negative logarithm before the final positive restoration; it cannot be recovered by merely re-accounting G825's existing factors.

**M2 remains OPEN.  Binary Goldbach remains OPEN.**
