# G127 RESULT — Runbo Li fixed-residue dependency audit at the 1/10 near-hit

## Verdict: PARTIAL

The `pi<1/10` **modulus geometry itself is not intrinsically fixed-residue**.  The critical balanced Type-II inequality has a later Maynard-III replacement which is uniform enough for a common Goldbach residue `a=N~x`.  However, the **full two-factor prime theorem branch with arbitrary log-power error is not currently upgradeable over the whole `pi<1/10` region using only the cited uniform-residue inputs**.  Maynard I's old proof genuinely uses a fixed-`a` BFI/Kuznetsov branch, and Maynard III does not cover every convolution regime of that old theorem with the same two-factor modulus geometry and `x/(log x)^A` error.

So G114's statement “Runbo Theorem 1.1 itself only allows fixed `a`” is source-correct, but it was too coarse to conclude that the **1/10 exponent** is itself a fixed-residue artifact.  The sharp correction is:

- **upgrade succeeds locally:** the `Q_1^7 Q_2^12 < x^(4-epsilon)` / `pi<1/10` balanced Type-II step can use Maynard III, Proposition 5.3, with a growing common residue;
- **upgrade fails globally:** the prime-theorem closure still needs convolution pieces for which Maynard I uses its fixed-residue BFI machinery; the first explicit source-level failure is Maynard I, Proposition 8.3 (`TripleRough`) through Lemma `BFI0` -> Lemma `NewBFI`.

Goldbach remains open.  This audit addresses residue dependence only; it does not grant or resolve the reflected rough-Mobius quotient/coefficient interface from G114/G117.

---

## 1. First hostile correction: the Runbo extension is not what creates the root 1/10 boundary

Runbo Li, arXiv:2602.20917v6, globally declares near the start of the paper (cached primary text line 86):

> “we suppose that a ... is fixed.”

His Theorem 1.1 then assumes, in his orientation,

\[
Q_1^2Q_2<x^{1-\varepsilon},\qquad Q_1^7Q_2^{12}<x^{4-\varepsilon},
\]

and states the prime progression estimate for “any fixed” nonzero integer `a`.

Runbo's proof architecture is explicit: immediately before Theorem 4.12 he says that Theorem 4.12, **combined with Maynard [28], Theorem 1.1**, implies Runbo Theorem 1.1.  Runbo's [28] is Maynard, *Primes in arithmetic progressions to large moduli I: Fixed residue classes*.

But at the G114 root geometry

\[
p\asymp x^\pi,\qquad u\asymp x^\upsilon,\qquad \pi+\upsilon=\tfrac12,
\]

with Runbo orientation `Q_1=u`, `Q_2=p`, Maynard I's **third** old constraint is automatically far from binding.

Maynard I Theorem 1.1 is written with the opposite factor naming.  Put

\[
Q_{1,M}=p,\qquad Q_{2,M}=u.
\]

Its three conditions are

\[
Q_{1,M}Q_{2,M}^{2}<x^{1-100\epsilon},\quad
Q_{1,M}^{12}Q_{2,M}^{7}<x^{4-100\epsilon},\quad
Q_{1,M}^{20}Q_{2,M}^{19}<x^{10-100\epsilon}.
\]

At the root these exponents become

\[
1-\pi,\qquad \frac72+5\pi,\qquad \frac{19}{2}+\pi.
\]

Thus, after choosing the source epsilon smaller than the fixed root slack,

- the first condition only asks for positive lower slack in `pi`;
- the second gives the real cutoff
  \[
  \frac72+5\pi<4\iff \boxed{\pi<\frac1{10}};
  \]
- the third has exponent at most `9.6+o(1)` near the endpoint, so it is completely nonbinding.

Therefore the **minimal source chain at the root already goes through Maynard I Theorem 1.1**.  Runbo's new Theorem 4.12 is needed to remove the old third inequality elsewhere in parameter space, but that removal is irrelevant to this root calculation.

This is important: one cannot infer the residue dependence of the 1/10 exponent by inspecting only the new Runbo region.

---

## 2. Runbo's new branch: exact direct lemma chain and residue ledger

For completeness, Runbo Theorem 4.12 is the new region which combines with Maynard I to prove Runbo Theorem 1.1.  Its proof explicitly invokes the following direct inputs:

| Runbo input | role in Theorem 4.12 proof | residue quantifier in Runbo | source-level note |
|---|---|---|---|
| Lemma 2.12 | one main Buchstab/sieve piece | inherits global **one fixed nonzero integer `a`** | built from Section 2 sieve lemmas under the same convention |
| Lemma 2.11 | another sieve piece | fixed `a` | built from Lemmas 2.3–2.7 |
| Lemma 2.16 | Heath-Brown / rough-prime piece | fixed `a` | proof follows Maynard-I Section 8 lemmas |
| Lemma 3.5 | balanced Type-II estimate | fixed `a` as stated in Runbo context | explicitly identified as Maynard [28], Proposition 8.2 |
| Lemma 3.8 | auxiliary distribution input | fixed `a` in Runbo's theorem context | cited from Lichtman [25], Proposition 12.2 |
| Lemma 3.9 | products of >=4 primes | fixed `a` | explicitly Maynard [28], Proposition 7.3 |

Every one of these Runbo lemmas is downstream of the paper-wide fixed-`a` convention; none of them states a supremum over arbitrary residue classes.

For G127, however, this table is **not** the minimal root chain: at `pu=x^(1/2)` and `pi<1/10`, Maynard I already applies, as Section 1 showed.

Maynard II [29] is **not** part of this relevant Runbo chain.  In Runbo's primary text [29] appears only in a general literature sentence before the bibliography; no Theorem-4.12 lemma above imports it.  Its own Theorem 1.1 also has a fixed integer `a` and special triply-well-factorable modulus weights, so it supplies no hidden common-residue upgrade here.

---

## 3. Where the 1/10 inequality itself comes from, and why that step is upgradeable

The balanced estimate behind the second bilinear inequality is Maynard I, Proposition 8.2 (“Zhang-style estimate”), imported by Runbo as Lemma 3.5.  In Maynard I's source variables its decisive modulus condition is

\[
Q_{1,M}^{12}Q_{2,M}^{7}<x^{4-19\epsilon}.
\]

After `Q_{1,M}=p`, `Q_{2,M}=u`, this is exactly

\[
p^{12}u^7<x^{4-O(\epsilon)},
\]

hence the root boundary `pi<1/10`.

Maynard I itself is globally fixed-residue: its primary TeX line 736 says the residue is viewed as a fixed positive integer and implied constants may depend on it.

But Maynard III, Proposition 5.3 (“Type II estimate near x^(1/2)”), proves essentially the same balanced geometry with the modulus factors in Runbo orientation:

\[
Q_1Q_2=x^{1/2+\delta},\qquad Q_1^7Q_2^{12}<x^{4-10\epsilon},
\]

and has the residue family

\[
\sum_{q_1\sim Q_1}\sup_{(b,q_1)=1}
\sum_{q_2\sim Q_2}
\sup_{\substack{(a,q_1q_2)=1\\a\equiv b\pmod{q_1}}} |\Delta(a;q_1q_2)|
\ll_A \frac{x}{(\log x)^A}.
\]

This is enough for a **single common Goldbach integer** `A_0~x`: for each `q_1`, choose `b=A_0 mod q_1`; for each `q_2`, choose the residue `a=A_0 mod q_1q_2`.  The theorem takes a supremum over those residue classes, so the integer representative may grow like `x`; there is no `|A_0|=O(1)` hypothesis.

Runbo himself confirms the replacement at the exact location of Lemma 3.5: immediately after that lemma he notes that Maynard [30], Propositions 5.1 and 5.3, “can also be used here”, and says he does not use them only because they are restricted to `Q_1Q_2<x^0.501`.  The root product `Q_1Q_2=x^(1/2)` is inside that range.

**Conclusion for the exponent:** the `1/10` balanced-Type-II barrier survives a growing Goldbach-sized residue.  It is not the place where fixed `a` is genuinely essential.

---

## 4. First genuine fixed-`a` use in the old root theorem

The full Maynard I prime theorem does not consist only of the balanced Zhang-style estimate.  Its proof (Theorem 1.1, Section 7 in the published numbering/source decomposition) reduces prime equidistribution to four pieces:

1. Proposition 7.1 / the Type-II sieve estimate;
2. Proposition 7.2 / sieve asymptotics;
3. Proposition 7.3 / numbers with four or more prime factors;
4. Proposition 7.4 / numbers with three prime factors.

The Type-II machinery then splits into a near-balanced Zhang-style branch and an away-from-balanced BFI branch.  The latter uses Maynard I, Proposition 8.3, the “New estimate for triple convolutions” (`prpstn:TripleRough` in the primary TeX).

This is the first source-level point in the relevant old theorem architecture where the fixed integer is **analytically used rather than merely declared**.

Maynard I explicitly warns in the introduction that the Deshouillers–Iwaniec/Kuznetsov estimates used in this part

> “requires us to only consider ... a is fixed (or a small power of x).”

The proof shows the dependence concretely.  In Lemma `BFI0` (“First reduction of exponential sum”), after removing `(q,a)=1` by Mobius inversion over `d|a`, the reduction produces a supremum containing

\[
R\le \frac{10aN}{QE}
\]

(primary TeX line 3991).  In the later application inside Proposition 8.3 the same feature appears as

\[
R\le \frac{10aN}{Q}
\]

(primary TeX line 4568, with the relevant specialization).

The next analytic input, Lemma `NewBFI`, is proved only uniformly for

\[
R\ll \frac{KL}{EQ},
\]

with `N~KL` (primary TeX line 4457).  When `a` is a fixed integer, the extra factor `a` is absorbed into the implied constant.  When `a=A_0~x`, it is an extra factor of order `x`, and the stated `NewBFI` range no longer contains the `BFI0` supremum.

That is an explicit parameter failure, not a semantic complaint about notation.

The source only informally mentions that a sufficiently small power of `x` can be tolerated after rebalancing epsilons; it does **not** give a source theorem allowing `|a|~x`.  G117/Route067's caution therefore applies: one may not promote “small power” or a congruent representative into a Goldbach-sized uniform theorem without an explicit quantitative statement.

**First exact failure:**

\[
\boxed{\text{Maynard I Prop. 8.3 / Lemma BFI0 }\longrightarrow\text{ Lemma NewBFI}}
\]

at the residue-dependent auxiliary range `R <= 10 a N/(QE)`.

---

## 5. Why Maynard III does not remove that failure over the whole `pi<1/10` branch

Maynard III supplies three highly relevant uniform inputs:

### Proposition 5.1 — completely uniform Type II

For `QR=x^(1/2+delta)` it proves

\[
\sum_{q\sim Q}\sum_{r\sim R}\sup_{(a,qr)=1}|\Delta(a;qr)|
\ll_A x/(\log x)^A,
\]

under, among other conditions,

\[
x^{6\delta}(\log x)^C\le R\le x^{1/10-3\delta}/(\log x)^C,
\]

and a corresponding restricted convolution interval for `N`.

This is genuinely uniform and can replace many away-from-balanced cells, especially when the convenient factor is close to `x^(1/10)`.

### Proposition 5.3 — almost-uniform balanced Type II

As shown in Section 3, this exactly upgrades the `Q_1^7Q_2^12` / `1/10` balanced step for a common growing residue.

### Proposition 5.4 — uniform ternary/small-factor estimate

It has a full `sup_(a,qr)=1`, but requires its arbitrary small factor `M` to satisfy

\[
M<\min\left(\frac{R}{x^{4\delta}(\log x)^C},
\frac{Q^{1/2}}{x^{2\delta}(\log x)^C}\right).
\]

Maynard immediately comments that the estimate is “only just sufficient” when simultaneously `M~x^(1/10)` and `R~x^(1/10)`.

This is the obstruction to promoting the entire old two-factor theorem for every `pi<1/10`.  If the convenient modulus factor is `R=p=x^pi` with `pi` appreciably below `1/10`, the residual Heath-Brown/sieve factor can still have size up to about `x^(1/10)`, while Proposition 5.4 requires it to be smaller than `p` (up to logarithmic and delta losses).  The uniform theorem therefore does not cover that residual range.

Maynard III's own proof makes this limitation explicit.  In the completely-uniform two-factor prime theorem, the no-Type-II residual produces a factor `m<x^(1/10)`.  The proof can use Proposition 5.4 only after finding a sufficiently sized divisor in the modulus; the moduli without such a divisor are discarded with a **weak** error of order `delta*x/log x + x loglog x/(log x)^2`, rather than `x/(log x)^A` for arbitrary `A`.  To recover a strong error, Maynard's Theorem 1.2 imposes a three-factor modulus structure and a compatible residue family.

Hence the cited uniform technology gives no source-backed theorem of the form needed here:

\[
\sum_{u\sim x^{1/2-\pi}}\sum_{p\sim x^\pi}
\left|\pi(x;up,A_0)-\frac{\pi(x)}{\phi(up)}\right|
\ll_A \frac{x}{(\log x)^A}
\]

for one arbitrary `A_0~x`, **uniformly throughout every fixed `0<pi<1/10`**, with only the two displayed modulus factors and no extra factorization hypothesis.

The local balanced estimate exists; the full prime-theorem closure does not.

---

## 6. Residue-quantifier ledger for the decisive source inputs

| source result | residue statement | Goldbach-sized common `A_0~x` legal? | status for G127 |
|---|---|---:|---|
| Runbo Thm 1.1 | “for any fixed” nonzero integer `a`; global fixed-`a` convention | **No** as stated | parent theorem blocked |
| Runbo Lemma 3.5 = Maynard I Prop 8.2 | fixed `a` in old source | No as stated | but has uniform replacement |
| Maynard III Prop 5.3 | `sup_b`, then `sup_a` with `a=b mod q1` | **Yes** for one common `A_0` | upgrades 1/10 balanced step |
| Maynard III Prop 5.1 | full `sup_(a,qr)=1` | **Yes** | upgrades covered Type-II cells only |
| Maynard I Prop 8.3 (`TripleRough`) | old global fixed `a`; BFI proof has residue-dependent auxiliary range | **No** for `A_0~x` | first genuine fixed-a failure |
| Maynard I Prop 7.3 | fixed `a`; proof uses TypeII + `TripleRough` for 4/5-prime cases | No as stated | inherits failure |
| Maynard III Prop 5.4 | full residue supremum | Yes **if size hypotheses hold** | insufficient when residual `M` exceeds convenient factor `R=p` |
| Maynard III Thm 1.1 | fully uniform residues | Yes | only weak prime error, not arbitrary `log^-A` |
| Maynard III Thm 1.2 | compatible residue family, strong error | Yes for a common integer | needs three modulus factors, not the bare `u*p` interface |
| Maynard II Thm 1.1 | fixed integer `a`; triply well-factorable weights | No uniform growing-residue theorem | not used in relevant Runbo chain |

---

## 7. Exact status for G114

The G114 near-hit should be revised as follows.

1. **Keep the geometric target** `alpha=N^(1/10-epsilon)`.  The source-level residue audit does not refute the `1/10` exponent itself.
2. **Do not cite Runbo Theorem 1.1 directly for Goldbach `a=N~x`.**  Its theorem and old Maynard-I closure remain fixed-residue.
3. **A future reconstruction may use Maynard III Proposition 5.3** for the balanced cell producing the `1/10` boundary, because a common Goldbach residue is admitted by its compatible suprema.
4. **But a complete reconstruction still needs a uniform substitute for the fixed-BFI/TripleRough and residual ternary regimes across the full two-factor parameter range.**  Maynard III 5.1/5.4 do not presently supply that for every `pi<1/10`.
5. No claim here addresses the reflected rough-Mobius quotient coefficient problem.  Even if the residue gap were completely removed, G114/G117's separate coefficient-interface issue would remain.

Accordingly:

\[
\boxed{\textbf{PARTIAL: 1/10 geometry removable from fixed-a, full theorem closure not removable.}}
\]

---

## 8. Sources checked

Primary/local sources checked directly:

- `outputs/G38/runbo_li_2602.20917.txt` — arXiv:2602.20917v6 cached primary text.
- `outputs/G127/sources/maynard_I/Fixed.tex` — Maynard I primary arXiv source, fetched from arXiv:2006.06572 into the task-owned directory.
- `outputs/G38/maynard_2006.07088.txt` — Maynard II primary cached text.
- `outputs/G127/sources/maynard_III/Uniform.tex` — Maynard III primary source extracted from the repository's local source archive.
- `synthesis/PARENT_ROUTE_067_wright_large_residue_correction.md`.
- `outputs/G114/RESULT.md`.
- `outputs/G117/RESULT.md`.
- `00_RESEARCH_PROTOCOL.md`.

Runbo bibliography mapping was checked directly: [28] = Maynard I, [29] = Maynard II, [30] = Maynard III.

No Lean/lake command was used.  No push was performed.
