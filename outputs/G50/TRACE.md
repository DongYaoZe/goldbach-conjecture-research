# G50 TRACE — hostile audit of Route020

Task: `goldbach-g50-260828`  
Session: `s_dae5869a1bcda20c3e59d44f`  
Scope: write only under `outputs/G50/`; no Lean/lake; no push.

## 1. Session and source setup

1. Started a fresh Local Shell MCP durable logical session in Goal mode and bound it to `goldbach-g50-260828` with the required LWS command.
2. Inspected repository state. The workspace already contained many modifications/untracked files belonging to other parallel Goldbach children. No shared file was modified by G50.
3. Read:
   - `00_RESEARCH_PROTOCOL.md`;
   - `tasks/G50.md`;
   - `synthesis/PARENT_ROUTE_020_universal_semiprime_nu_one_fifth_mismatch.md`;
   - `synthesis/PARENT_ROUTE_019_FI_neutralization_and_trilinear_core.md`.
4. Read Lichtman's recovered primary TeX directly from `literature/lichtman_2309.08522_source.tar`, member `primesAPGold2.tex`, without extracting into the shared tree.

## 2. Primary-source recovery

The exact proposition labelled `proposition:MainProp` is the “Well-factorable estimate for convolutions”. To avoid collision with the Goldbach target convention in this workspace, in this trace I rename Lichtman's convolution length `N` to `L`. The source has `LM \asymp x` and the four displayed hypotheses

\[
Q_1<\frac{L}{x^\epsilon},
\]
\[
L^2Q_2Q_3^2<x^{1-8\epsilon},
\]
\[
|a|^\theta LQ_1Q_2^5Q_3^2<x^{2-15\epsilon},
\]
\[
(LQ_3/Q_2)^{2\theta}LQ_1Q_2^5Q_3^2<x^{2-15\epsilon}.
\]

The TeX prints `a^\theta`; because the residue may be negative and all surrounding uses are size estimates, the mathematical meaning is `|a|^\theta`.

Important correction made during the audit: an initial scratch interpretation of the fourth condition was wrong. Direct recovery of `proposition:MainProp` fixed it to the exact fourth line above. All subsequent calculations use the corrected source formula.

The same source defines Lichtman's normalization of the exceptional-spectrum exponent and records the Kim–Sarnak bound `theta <= 7/32` (with a footnote explaining the common factor-of-two convention difference).

The source proposition `proposition:WellFactorable` uses

\[
x^\epsilon\le L\le x^{1/3+\epsilon}
\]

and a residue-size exponent `alpha` via `|a|<x^alpha`. The exposition explicitly identifies fixed small residue with `alpha=0` and the Goldbach application with a residue of size `x`, i.e. `alpha=1`. Thus `nu=1/5` is an interior convolution length for the WellFactorable architecture, but the residue exponent is a logically separate parameter.

There is a typesetting/quantifier awkwardness worth recording: `MainProp` has an `a`-dependent hypothesis and then writes a supremum over `0<|a|<x^{1+eps}`; later the WellFactorable proof writes a large-residue-looking supremum while bounding `a^theta` by `x^{alpha theta}`. The surrounding theorem, outline, and algebra make the intended restricted-residue/pointwise semantics clear, but a literal reading of those two displayed suprema is inconsistent for `alpha<1`. I therefore distinguish (i) the worst-case Goldbach use, where one enforces the hypothesis at residue exponent 1, from (ii) the restricted-residue geometry used by the paper's `alpha=0` discussion.

## 3. Exponent translation

Set

\[
L=x^\nu,\quad Q_1=x^{u_1},\quad Q_2=x^{u_2},\quad Q_3=x^{u_3},
\]

and parameterize the residue by `|a|=x^{rho+o(1)}`. Ignoring only the fixed positive epsilon losses, MainProp gives

\[
 u_1<\nu, \tag{A}
\]
\[
 2\nu+u_2+2u_3<1, \tag{B}
\]
\[
 \rho\theta+\nu+u_1+5u_2+2u_3<2, \tag{C}
\]
\[
 2\theta(\nu+u_3-u_2)+\nu+u_1+5u_2+2u_3<2. \tag{D}
\]

The fourth line expands as

\[
u_1+(5-2\theta)u_2+(2+2\theta)u_3<2-\nu-2\theta\nu.
\]

At `nu=1/5`, `theta=7/32`, this becomes

\[
 u_1<1/5,
\]
\[
 u_2+2u_3<3/5,
\]
\[
 u_1+5u_2+2u_3<9/5-7\rho/32,
\]
\[
 u_1+\frac{73}{16}u_2+\frac{39}{16}u_3<\frac{137}{80}.
\]

For Goldbach-sized residue `rho=1`, (C) is exactly

\[
 u_1+5u_2+2u_3<253/160,
\]

so Route020's first three displayed exponent inequalities are correctly transcribed after dropping epsilon slack. The parent did not transcribe (D), but omission is safe for a necessary-condition obstruction because (D) can only further shrink the admissible region.

## 4. Re-derivation of Route020's three separated-slot cases

Let `T` denote the exponent of a direct semiprime modulus `q=pr`.

### 4.1 Q2 trivial: support Q1,Q3

With `u_2=0`, (A) gives `u_1<1/5`, while (B) gives `u_3<3/10`. Hence

\[
T=u_1+u_3<1/2.
\]

This is correct and does not depend on the residue size. With exact source epsilon losses and `nu=1/5`, one in fact gets `u_1<1/5-eps` and `u_3<3/10-4eps`, hence `T<1/2-5eps`.

### 4.2 Q3 trivial: support Q1,Q2

With `rho=1`, (A) and (C) give

\[
 u_1<1/5,\qquad u_1+5u_2<253/160.
\]

Thus

\[
T=u_1+u_2<\frac{253}{800}+\frac45u_1
<\frac{253}{800}+\frac4{25}
=\frac{381}{800}<\frac12.
\]

Route020's `381/800` is correct.

### 4.3 Q1 trivial: support Q2,Q3

Assume `T=u_2+u_3>=1/2`. From (B),

\[
u_2+2u_3=T+u_3<3/5,
\]

so `u_3<1/10` and hence `u_2=T-u_3>2/5`. Therefore `5u_2+2u_3>2`, while the Goldbach (C) requires it to be `<253/160<2`. Contradiction. The parent conclusion is correct. Exact LP optimization, using all four source inequalities, gives the stronger zero-slack supremum `T=541/1280` for this support.

## 5. Missing slot assignments: whole semiprime in one slot

Route020 says a two-prime modulus “has only two nontrivial modulus factors, so one slot must be trivial”. The correct statement is **at most** two slots can be nontrivial. For `q=pr`, the whole product can occupy a single slot, leaving two trivial slots. These are three additional support patterns:

- `(pr,1,1)` in Q1: (A) forces `T<1/5`;
- `(1,pr,1)` in Q2: Goldbach (C) forces `5T<253/160`, so `T<253/800`;
- `(1,1,pr)` in Q3: (B) forces `2T<3/5`, so `T<3/10`.

Thus the parent enumeration is incomplete, but the omitted cases do not rescue any `T>1/2` Goldbach box.

For a squarefree semiprime with labelled primes, all literal integer placements are therefore the 3 bundled cases plus the 6 ordered separated placements. Optimizing over a two-slot support automatically covers both prime orientations.

A “trivial slot” means a coefficient sequence concentrated at the integer 1, treated as a constant-scale dyadic piece. Whether one's dyadic convention writes its nominal level as 1, 1/2, or handles it separately changes only `x^{o(1)}`/constant bookkeeping, not its exponent 0.

## 6. Exact rational polytope check

Created and ran `outputs/G50/check_exponents.py`, using only Python's standard-library `fractions.Fraction` and vertex enumeration. No floating-point quantity is used for assertions.

Zero-epsilon closure maxima for `rho=1`:

| nontrivial slots | sup T |
|---|---:|
| Q1 | 1/5 |
| Q2 | 253/800 |
| Q3 | 3/10 |
| Q1,Q2 | 381/800 |
| Q1,Q3 | 1/2 |
| Q2,Q3 | 541/1280 |

Hence every literal semiprime slot support has closure `T<=1/2`; the source's strict inequalities and positive epsilon losses remove the only equality boundary.

For `rho=0` the same exact checker gives

| nontrivial slots | sup T |
|---|---:|
| Q1 | 1/5 |
| Q2 | 9/25 |
| Q3 | 3/10 |
| Q1,Q2 | **13/25** |
| Q1,Q3 | 1/2 |
| Q2,Q3 | 239/535 |

The bold entry immediately exposes the residue-size dependence suppressed by the unqualified boxed “USP” wording.

## 7. Residue threshold and strict counterexample to the unqualified universal wording

For support Q1,Q2 (`u_3=0`), in the relevant range the active zero-slack constraints are (A) and (C). Thus

\[
T=u_1+u_2
<\frac{9/5-\rho\theta}{5}+\frac45u_1
<\frac{13}{25}-\frac{7\rho}{160}.
\]

The boundary equals `1/2` precisely when

\[
\rho=\frac{16}{35}\approx0.457142857.
\]

Therefore the MainProp factor-size geometry at `nu=1/5` universally excludes beyond-square-root direct semiprime supports once `rho>=16/35` (in particular for Goldbach `rho=1`), but **not** for all residue sizes.

A strict finite-epsilon witness was checked exactly with

\[
\epsilon=1/1000,\quad \rho=0,\quad
u=1/5,\quad u_1=19/100,\quad u_2=63/200,\quad u_3=0.
\]

Then

\[
T=101/200=0.505>1/2,
\]

and all four exact source hypotheses hold:

- (A): `19/100 < 199/1000`;
- (B): `143/200 < 124/125`;
- (C): `393/200 < 397/200`;
- (D): `6127/3200 < 397/200`.

Thus, under the restricted-residue/pointwise interpretation used by Lichtman's `alpha=0` discussion, the factor-size geometry really does admit a direct Q1-Q2 semiprime box beyond the square-root scale. For a separated prime-box tensor weight, choose primes in the two power/dyadic boxes and 1-bounded prime indicators in the two coefficient slots; the third sequence is concentrated at 1. PNT guarantees nonempty prime boxes for sufficiently large scale. This is not merely a formal fractional-factor construction.

Caveat: the printed MainProp has the quantifier awkwardness noted in §2. Read absolutely literally, its displayed conclusion takes a supremum through the large-residue range, so the relaxed `rho=0` condition is not a literal black-box invocation of that malformed single display. The paper's WellFactorable proposition, theorem statement, outline, and proof algebra nonetheless make the intended `alpha=0` restricted-residue regime explicit. The counterexample therefore refutes the **unqualified exponent-geometry statement**, not the Goldbach-large-residue use.

## 8. Loophole attacks

### 8.1 Artificially split a prime among coefficient sequences?

No, not within a direct MainProp insertion. The summand is `Delta(q1 q2 q3)` with positive integer `q_i`. If `q=pr` is squarefree semiprime and `q1q2q3=q`, then each `q_i` is a divisor of `pr`; the only possibilities are `1,p,r,pr`. A prime cannot be split into two nontrivial positive integer factors. A linear/combinatorial identity introducing extra variables is a different proof decomposition, not a literal extra factorization of the modulus inside MainProp.

If `q=p^2`, the only nontrivial divisor is `p`; the placement `(p,p,1)` is already a two-slot case and creates no new exponent geometry.

### 8.2 Use a nontrivial integer factor different from p or r?

For squarefree `pr`, impossible by unique factorization. The only overlooked nontrivial choice is the whole factor `pr`, which is exactly the bundled one-slot case audited in §5.

### 8.3 Choose slot levels much larger than the actual factors?

This does not evade the obstruction. MainProp itself sums `q_i\sim Q_i`, so after dyadic localization `Q_i` is the actual scale of `q_i` up to constants. In the WellFactorable proof the initial support bounds are indeed allowed to be larger, but the proof then dyadically decomposes to `Q_i'<=Q_i` and invokes MainProp at the localized `Q_i'`.

Moreover every MainProp left side is monotone nondecreasing in each positive slot scale. In the fourth condition,

\[
(LQ_3/Q_2)^{2\theta}LQ_1Q_2^5Q_3^2
=L^{1+2\theta}Q_1Q_2^{5-2\theta}Q_3^{2+2\theta},
\]

and `5-2theta>0`, `2+2theta>0`. Genuine oversizing only makes the inequalities harder.

### 8.4 Is nu=1/5 genuinely mandatory?

Two different claims must be separated.

1. **For Lichtman's stated WellFactorable Type-II proposition / its black-box architecture:** yes. Its quantified range is `x^eps<=L<=x^(1/3+eps)`, so `L=x^(1/5)` is an interior case for small fixed epsilon. A replacement modulus class claiming the same proposition by direct MainProp insertion must survive that component.
2. **For every conceivable proof of the Goldbach Route019 semiprime layer:** no. MainProp is only one convolution theorem. A different Heath-Brown/Vaughan decomposition, a treatment that moves a modulus prime into a summation variable, a joint estimate across adjacent Mobius-parity layers, or a genuinely new two-factor dispersion estimate could avoid the exact `nu=1/5` black-box geometry.

Therefore `nu=1/5` certifies failure of the direct transfer into the existing architecture; it is not an impossibility theorem.

### 8.5 Tensor/coefficient issue

MainProp's three modulus coefficients appear as a rank-one tensor on each dyadic block. A generic semiprime weight need not possess that factorization. This can only make a direct application harder. Conversely, the simple separated prime-box weights used in the `rho=0` counterexample are genuine tensors, so the counterexample is not relying on an unavailable coefficient factorization. A logarithmic semiprime factor `log(pr)=log p+log r` can also be split into a sum of two rank-one prime-box pieces.

### 8.6 Coprimality

MainProp requires coefficient support `(q_i,a)=1`. In the Goldbach application this means the direct theorem only addresses modulus boxes coprime to the target residue. Moduli sharing a prime with the target are outside this theorem's hypotheses; they do not provide a loophole *into* MainProp. The G50 obstruction is therefore a mismatch statement on the admissible coprime boxes, not a claim that every semiprime modulus in the original arithmetic sum has been estimated.

## 9. Relation to Route019

Route019's dangerous semiprime layer comes from the exact `(Lambda*mu)` rewrite and has a Goldbach reflected residue of the target's scale. Thus the relevant Lichtman residue exponent is `rho=1`, not `rho=0`. In that intended setting the repaired G50 calculation leaves the central Route020 message intact: the naive strategy “expand to an explicit `p*r` modulus weight and drop it directly into Lichtman's existing MainProp/WellFactorable machinery” fails at the `nu=1/5` component once `T>1/2`.

What remains open is exactly what Route019 already identifies: cancellation retaining the remaining Mobius sign, cancellation between parity layers, or a new distribution theorem with different factor geometry.

## 10. Verdict reached

- The exact primary-source inequalities have been recovered; Route020's first three limiting inequalities are correct for Goldbach-size residue.
- The three separated-slot derivations requested by G50 are correct.
- Route020's slot enumeration is incomplete: it omitted the three “whole semiprime in one slot” possibilities. They all fail more strongly and do not overturn the Goldbach conclusion.
- The unqualified boxed sentence “MainProp admits no direct two-prime modulus box ... T>1/2” is too broad if read independently of the earlier Goldbach-sized-residue premise. The exact residue threshold is `rho>=16/35` in the zero-slack geometry; `rho=0` has a strict `T=.505` counterexample to the four source size conditions.
- Consequently the strongest safe classification is **repaired theorem-hypothesis mismatch for the Goldbach/large-residue direct transfer**, not a universal statement about all residues and not an impossibility theorem for other proofs.

Reproducibility: `check_exponents.py` exits 0 with all exact rational assertions; output is stored in `CHECK_OUTPUT.txt`.

## 11. Final validation and completion reference

Re-ran `check_exponents.py` after writing the final documents: exit code 0, all exact rational assertions passed. Scoped `git status --short -- outputs/G50` shows only the new G50 output directory; no shared project file was changed by this child.

Final `RESULT.md` SHA-256:

`8910CA52C7BB457CB28A69EF92F24961BA5E20D867AA663D5EC2F098B2829F22`

Durable LWS completion reference to be registered: `sha256:8910CA52C7BB457CB28A69EF92F24961BA5E20D867AA663D5EC2F098B2829F22`.
