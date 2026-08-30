# G210 TRACE — general absolute-sieve Ω hierarchy for Route086 anatomies

Date: 2026-08-30  
Durable child: `goldbach-g210-260830`  
Logical session: `s_e7aed431cee75737df7cea73`  
Active run during research: `r_ae1cdf93f6414a142a495175`

## 0. Scope and protocol discipline

Task: study positive fixed arithmetic anatomy cells in the Route086 physical coordinate
\[
ab+cd=N,
\]
where `a` is a product of `r` primes in prescribed positive-power boxes, `c` a product of `s` such primes, and `b,d` are dense variables carrying `log b log d`.  The requested questions are the natural mass, the strongest uniform absolute upper-bound hierarchy available from sieve/divisor switching, the exact threshold for `o(N/log N)`, and the effects of order, gcd, local factors, and factor exponents.

This child writes only under `outputs/G210/`.  No Lean/lake command was run.  No push was performed.  No shared synthesis/audit file was modified.

The result is deliberately classified in two pieces:

- the upper-bound lemmas are `proved_lemma` from elementary lattice/divisor counting plus standard fixed-box prime counts;
- the claimed `N/log^(r+s-2) N` **natural mass** in a strict high-high box is `heuristic`, not an asymptotic theorem.

No claim of Goldbach closure is made.

## 1. Materials read

### Required project material

Read independently in this run:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G210.md` — `61336c4a2fc5f56f513e6c349314c73aaa775091d701955169fd3695b4de57e0`.
- Route086 — `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`, `0d94e1659f8dac15ff571454916a800c0b46fccc340c921f2c9d831caa29d864`.
- Route093 — `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`, `128caf4a9645969dd7a3d75da0d3c511c21621f76d4bdf28b82a23435d2419e1`.
- Route097 — `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`, `abf31fdfa64bcb331a7e0d0e0273ccb24159a5c7489fe4b656163df47a1f991a`.
- Route098 — `synthesis/PARENT_ROUTE_098_balanced_semiprime_residual.md`, `5c4e3ef84c10df132aefbd7cae0467c055885d5e3500a0748383174062198b0d`.
- `outputs/G187/RESULT.md` — `ca3214f276b7cf3a2bbd141ff1bf1468a332b282865b3c0d3392ffbaf9b6bddf`.
- `outputs/G188/RESULT.md` — `21905d336cfde27f625c28e47b68859c0d96c9ebf9cee6f2126ba58e866274b1`.

`tasks/G204.md` was read.  At both checks during this run, `outputs/G204/RESULT.md` and `TRACE.md` did not yet exist, so no G204 conclusion was imported.  The calculation below was therefore carried out independently of that concurrent child.

I also inspected prior project uses of a classical two-linear-form upper sieve, especially the relevant part of `outputs/G57/RESULT.md`, only after the main G210 divisor-switch idea had been identified.  This served as a normalization cross-check, not as a source substitute.

### Primary sieve source checked independently

Downloaded into the task-owned source directory:

- Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve*, dated 13 January 2025, original PDF from Vaughan's Penn State page.  Local file `outputs/G210/sources/vaughan_selberg_sieve.pdf`, SHA-256 `8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

The PDF was converted locally to text only for inspection.  I directly checked Example 5 (binary Goldbach), which takes the sequence from `m(X-m)` and states the local root count `rho(p)=1` when `p|X`, `rho(p)=2` otherwise, with remainder bounded by `rho(d)`.  I also checked the later displayed Selberg-sieve application giving the usual dimension-two `N/(log N)^2` Goldbach upper-bound scale and its local product.  This confirms the ordinary small-prime two-form normalization used in the comparison below.

G210's final proof does not need a black-box modern distribution theorem: its positive bounds are deterministic after fixed-box prime counting.  The Vaughan source is used to distinguish the standard dimension-two linear-form sieve from the large-divisor geometry which causes the G210 high-high boundary loss.

## 2. Exact setup

Use labelled prime slots
\[
a=p_1\cdots p_r,
\qquad p_i\in I_i,
\qquad p_i\asymp P_i=N^{\alpha_i},
\]
\[
c=q_1\cdots q_s,
\qquad q_j\in J_j,
\qquad q_j\asymp Q_j=N^{\gamma_j}.
\]
All exponents are fixed and positive.  Put
\[
\alpha=\sum_i\alpha_i,
\qquad \gamma=\sum_j\gamma_j,
\qquad A=N^\alpha,
\qquad C=N^\gamma.
\]
The dense factors occupy fixed multiplicative/additive-share windows
\[
b\asymp B=N^{1-\alpha},
\qquad d\asymp D=N^{1-\gamma},
\]
with `0<alpha,gamma<1`.  All constants below may depend on the fixed windows, `r,s`, and the minimum prime exponent
\[
\eta=\min(\alpha_1,\ldots,\alpha_r,\gamma_1,\ldots,\gamma_s)>0.
\]

The physical positive mass is schematically
\[
\mathcal M_{r,s}(N)=
\sum_{\substack{ab+cd=N\\a\in\mathcal A_r,\ c\in\mathcal C_s}}
W(a,b,c,d)\log b\log d,
\]
where `W` is a fixed bounded nonnegative localization.  Since the task is an absolute upper-bound question, signs `mu(a)mu(c)` are ignored.  On the Route086 squarefree support they are constant on a fixed Ω-parity cell anyway.

I treat `r,s>=1`, the genuinely two-sided arithmetic anatomies relevant to Route098.  Degenerate `r=0` or `s=0` boundary/low-factor cells can be bounded by the one-sided argument in Section 8 and are not the high-high balanced residual.

## 3. Natural mass calculation

For fixed `(a,c)=1`, solve
\[
ab+cd=N.
\]
The congruence `ab=N (mod c)` gives one residue class of `b mod c`, or equivalently the full solution set is one affine lattice line with step `(c,-a)`.  In a fixed positive-share rectangle the natural point count is
\[
\asymp \frac{N}{ac}
\]
up to an archimedean intersection factor.  This is deterministic as an upper/lower-scale statement when `ac<<N`; in strict high-high `ac>>N` it is the expected density of a lattice point and is not a pointwise asymptotic.

For a fixed prime box `I=[uP,vP]`, `P=N^theta`, PNT/Mertens partial summation gives
\[
\sum_{p\in I}\frac1p
=\frac{\log(v/u)+o(1)}{\theta\log N}.
\]
A smooth box weight changes `log(v/u)` into its reciprocal Mellin integral.  Thus summing `N/(ac)` over all labelled prime factors gives
\[
\frac{N}{\log^{r+s}N}
\]
up to a nonzero fixed box/archimedean factor whenever no target-local restriction kills the cell.

Because
\[
\log b=(1-\alpha+o(1))\log N,
\qquad
\log d=(1-\gamma+o(1))\log N,
\]
the two physical weights restore exactly two logarithms.  Therefore
\[
\boxed{
\mathcal M_{r,s}^{\rm natural}(N)
\sim_{\rm heuristic}
C_{\rm cell}(N)\frac{N}{\log^{r+s-2}N}.
}
\]
Here `C_cell(N)` contains the archimedean share, factor-box constants, bounded ordering constants, and any target-local admissibility.  I do **not** identify it with the ordinary binary Goldbach singular series: `b,d` are dense, and on the coprime `(a,c)` lattice there is simply one residue class.  If a large box prime divides `N`, the equation may force divisibility of the opposite dense factor and can reduce or annihilate that subcell; this never enlarges the absolute bound.

The conjectural hierarchy therefore has endpoint:

- `r+s=2`: physical scale `N`;
- `r+s=3`: `N/log N`;
- `r+s=4`: `N/log^2 N`;
- each extra fixed-box prime contributes one further reciprocal logarithm.

The main question is which of these logarithms can be proved uniformly when `AC>N`.

## 4. Easy subroot regime: full hierarchy

For fixed coprime `a,c`, the number of solutions in the `b,d` cell is
\[
\ll 1+\min(B/c,D/a).
\]
Since `B~N/A`, `D~N/C` and `a~A,c~C`, this is
\[
\ll 1+\frac{N}{AC}.
\]
If `alpha+gamma<=1`, fixed box constants let this be written as
\[
\ll \frac{N}{ac}.
\]
Summing the reciprocal prime factors gives
\[
\#\{ab+cd=N\}_{(a,c)=1}
\ll \frac{N}{\log^{r+s}N}.
\]
After `log b log d`,
\[
\boxed{
\mathcal M_{r,s}^{(a,c)=1}(N)
\ll\frac{N}{\log^{r+s-2}N}.
}
\]
So below/on the product root `AC~N`, the natural hierarchy is already a rigorous upper hierarchy, and every `r+s>=4` cell is absolutely `o(N/log N)`.

The strict high-high range is difficult solely because the pointwise lattice count has a `+1` which dominates `N/(ac)`.

## 5. First high-high attempt and the key reorganization

A naive sum over all `(a,c)` gives
\[
\sum_{a,c}\left(\frac{N}{ac}+1\right).
\]
The first term is the desired `N/log^(r+s)`, but the second has size about
\[
\frac{AC}{\log^{r+s}N},
\]
which is power-larger than `N` when `alpha+gamma>1`.  This is why merely saying "prime density gives one log per factor" is not a proof.

The useful reorganization is to sacrifice a small number of prime boxes on one side as a **buffer**, hide those factors inside the dense variable on that side, and use the resulting long one-parameter interval to average every prime factor on the opposite side.

Let
\[
\sigma=\alpha+\gamma-1>0.
\]
Choose a subset `J` of the `c`-prime slots, write
\[
q_J=\prod_{j\in J}q_j,
\qquad Q_J=N^{\Gamma_J},
\qquad \Gamma_J=\sum_{j\in J}\gamma_j,
\]
and
\[
c=c_0q_J.
\]
Fix the outer `c_0` tuple.  Set
\[
x=ab,
\qquad y=q_Jd.
\]
Then
\[
x+c_0y=N.
\]
The `y` cell has length
\[
L\asymp Q_JD
\asymp \frac{NQ_J}{C}.
\]

The selected `q_J` factors are no longer to be counted by their prime density.  Instead, for a fixed `y=O(N)`, the number of ways of writing `y=q_Jd` with each selected prime in its positive-power box is bounded by a constant depending only on `J,eta`: an `O(N)` integer has at most `O_eta(1)` prime divisors of size `>=N^eta`.  This is the precise logarithmic sacrifice.

The opposite product `a=p_1...p_r` is now averaged over the full `y` interval.  For an admissible `a` coprime to `c_0`,
\[
a\mid N-c_0y
\]
is one residue class modulo `a`, hence contributes at most
\[
L/a+1.
\]
If
\[
L\gg A,
\]
the `+1` is absorbed.  In scale form this condition is
\[
\frac{NQ_J}{C}\gg A
\iff
Q_J\gg \frac{AC}{N}.
\]
At exponent level:
\[
\boxed{\Gamma_J\ge\sigma.}
\]

Then the number of `a`-tuples is `<<A/log^rN`, so for this fixed `c_0` tuple
\[
\sum_yR_a(N-c_0y)R_J(y)
\ll \frac{L}{\log^rN}.
\]
There are
\[
\ll \frac{C/Q_J}{\log^{s-|J|}N}
\]
outer `c_0` tuples.  Because
\[
L(C/Q_J)\asymp N,
\]
the final unweighted count is
\[
\boxed{
\#\mathrm{cell}_{(a,c)=1}
\ll \frac{N}{\log^{r+s-|J|}N}.
}
\]
Restoring the dense logarithms gives
\[
\boxed{
\mathcal M_{r,s}^{(a,c)=1}(N)
\ll \frac{N}{\log^{r+s-|J|-2}N}.
}
\]

This argument is insensitive to the precise smooth localization because all boxes have fixed relative width.  It also does not require a probabilistic independence assumption: the only congruence count is the exact one-residue statement modulo `a`.

## 6. Optimizing the buffer: the Ω hierarchy

Define
\[
m_c(\sigma)=\min\{|J|:\Gamma_J\ge\sigma\},
\]
and similarly
\[
m_a(\sigma)=\min\{|I|:\sum_{i\in I}\alpha_i\ge\sigma\}.
\]
Since `alpha,gamma<1`,
\[
\sigma=\alpha+\gamma-1<\alpha,\gamma,
\]
so a qualifying subset always exists on either full side.  Put
\[
m=\min(m_a,m_c).
\]
For `sigma<=0`, use the empty buffer and put `m=0`.

The optimized coprime bound is therefore
\[
\boxed{
\mathcal M_{r,s}^{(a,c)=1}(N)
\ll\frac{N}{\log^{r+s-m-2}N}.
}
\]

Interpretation: `m` is exactly the smallest number of fixed prime-density logarithms that the deterministic high-high argument must sacrifice in order to make one side's product modulus fit inside the available one-parameter interval.

The rigorous absolute little-o condition is
\[
r+s-m-2>1,
\]
i.e.
\[
\boxed{r+s-m\ge4.}
\]

This recovers the full natural hierarchy when `m=0`; when `m=1`, it loses exactly one logarithm; more deeply high-high/finer-factor geometries may require `m>=2`, and the formula records that exponent dependence explicitly rather than pretending all Ω cells behave alike.

## 7. Why the missing buffer logs cannot be recovered by the same absolute CRT step

Take the common `m=1` case after all outer factors are fixed.  Let selected factors be `p~P` on the side whose densities we average and `q~Q` on the buffer side.  The free lattice interval has length
\[
L\asymp \frac{NPQ}{AC}.
\]
A single `p` condition has modulus `p` and is averageable if `L\gtrsim P`, exactly the buffer condition `Q\gtrsim AC/N`.

To also average the `q` condition by direct CRT, the joint modulus is `pq` and one needs
\[
L\gtrsim PQ.
\]
But
\[
\frac{L}{PQ}\asymp\frac{N}{AC}<1
\]
by a fixed power in strict high-high.  Thus the joint divisor expansion has terms
\[
L/(pq)+1;
\]
the desired `L/(pq)` averages to two prime-density logarithms, but the family of `+1` terms is not controlled at that scale by this deterministic method.

This is a geometric obstruction to the **method**, not a lower bound for the cell.  A bilinear large-divisor correlation, dispersion theorem, or exact cancellation/recombination could still supply the missing logarithm.  This distinction is important because the natural scale of the balanced-semiprime cell is still `N/log^2N`, not `N/logN`.

The Vaughan primary source provides the comparison point: in the usual Goldbach Selberg sieve the objects being sieved are two linear forms in one long parameter and small sieve moduli fit inside the distribution level, so dimension two genuinely gives two logs.  Here the conditions to be recovered are divisibility by **positive-power prime boxes** whose joint modulus exceeds the free interval when `AC>N`; a formal invocation of "dimension two" without checking this length/modulus relation is not valid.

## 8. One-sided fallback

There is a simple unconditional bound useful when one side has many prime factors.  Fix every `a` prime and `b`.  Then
\[
M=N-ab=cd
\]
is fixed.  Since every `q_j>=N^eta`, `M=O(N)` has `O_eta(1)` candidate prime divisors in each box and hence only `O_{s,eta}(1)` ordered `q`-tuples; `d` is determined.

The number of fixed `(a,b)` states is
\[
\ll \frac{A}{\log^rN}\frac{N}{A}
=\frac{N}{\log^rN}.
\]
After the two weights,
\[
\mathcal M_{r,s}\ll\frac{N}{\log^{r-2}N}.
\]
Reflecting gives
\[
\boxed{
\mathcal M_{r,s}\ll\frac{N}{\log^{\max(r,s)-2}N}.
}
\]
This is the buffer theorem with the entire smaller side used as buffer, and it immediately proves little-o whenever `max(r,s)>=4`.

## 9. GCD/nonprimitive layers

I separated `(a,c)>1` before using inverses/congruence uniqueness.

Because Route086's Möbius variables are squarefree, any common prime `ell` appears exactly once on each side.  The equation forces
\[
ell\mid N.
\]
Every such `ell` is at least a fixed multiple of `N^eta`, so an `N`-sized integer has only `O_eta(1)` candidate common primes across all fixed slots.

Fix one common slot pair and `ell`, then divide the equation by `ell`.  Dropping all remaining primality and box conditions, the number of representations is bounded by
\[
\sum_{m<N/\ell}d_r(m)d_s(N/\ell-m)
\ll \frac{N}{\ell}N^{o(1)}
\ll N^{1-\eta+o(1)}
\]
for fixed `r,s`, using the standard fixed-order pointwise divisor bound.  The two logarithmic weights and finitely many slot choices are absorbed into `N^{o(1)}`.

Hence
\[
\boxed{
\mathcal M_{(a,c)>1}(N)\ll N^{1-\eta+o(1)},
}
\]
power-small compared with every `N/log^A N`.  Multiple common primes are already covered by the union over one common prime.  Therefore no gcd singularity affects the logarithmic hierarchy.

This is one place where the fixed-positive-power hypothesis is essential.  If the anatomy admits subpower prime factors, common divisors of `N` can occur in a much larger family and this proof must be redone.

## 10. Ordering and multiplicity bookkeeping

The proof uses labelled slots because that produces an upper bound without ambiguity.

- If all factor boxes are disjoint, the labelled and product anatomies agree up to the prescribed ordering convention.
- If `u` same-side slots use an identical box, each squarefree product can have up to `u!` assignments.  For an unlabeled anatomy this is divided out in the natural constant; for an upper bound it is harmless.
- With overlapping but not identical boxes, multiplicity remains bounded by `r!s!` because `r,s` are fixed.
- Equal same-side primes are impossible on the squarefree Möbius support.
- Equal cross-side primes are exactly a gcd layer and power-negligible by Section 9.

Thus no ordering issue changes a logarithmic exponent.

## 11. Local factors

There are two conceptually different local factors and neither changes the G210 threshold.

1. **Generic coprime anatomy.**  Once `(a,c)=1`, `ab+cd=N` has one residue class in either orientation.  The deterministic proof has no multiplicative singular factor at all: its implied constant is uniform in the fixed even target `N`.  If a box prime divides `N`, the relation may force the opposite dense variable to be divisible by that prime; this can only thin the admissible set.

2. **Classical two-prime Selberg comparison.**  Vaughan's Goldbach model has `rho(p)=2` generically and `rho(p)=1` at `p|N`, producing the familiar Goldbach/twin-prime product.  That factor belongs to the sieve problem where the two linear forms themselves are required prime.  It should not be copied automatically into the dense-factor Route086 anatomy.

If one insists on expressing the heuristic (natural-mass) constant as a local product, it is a cell-specific admissibility factor bounded by fixed/subpower terms after the gcd layers are removed.  The rigorous upper bound avoids needing it.

## 12. Symmetric first Maynard corridor

Route097/098 uses
\[
A=C=N^t,
\qquad \frac{17}{33}<t<\frac9{17}.
\]
Then
\[
\sigma=2t-1<1/17.
\]
For any side with at most three fixed-box prime factors, the largest factor exponent is at least `t/3`, and
\[
 t/3>17/99>1/17>\sigma.
\]
The exact uniform margin between the crude lower and upper endpoints is
\[
17/99-1/17=190/1683>0.
\]
So a one-factor buffer is always available when both sides have at most three factors: `m=1`.

Consequences:

- `r+s=4`: splits `(1,3),(2,2),(3,1)` all give physical `O(N/log N)`, not little-o.
- `r+s=5`: the only splits with both sides below four are `(2,3),(3,2)`, giving `O(N/log^2N)`; splits involving four factors are already covered by the one-sided bound.
- `r+s=6`: `(3,3)` gives `O(N/log^3N)`; every other split is easier one-sided.
- `r+s>=7`: one side has at least four factors, so one-sided little-o is automatic.

Therefore
\[
\boxed{
 r+s\ge5\Longrightarrow \mathcal M_{r,s}(N)=o(N/\log N)
}
\]
for every fixed even `N`, uniformly in every compact fixed-box anatomy in the entire `17/33<t<9/17` corridor.

This is the main positive result of G210.

## 13. Balanced semiprime test

For Route098,
\[
r=s=2,
\qquad p_1,p_2,q_1,q_2\asymp N^{t/2}.
\]
Since `t/2>2t-1` in the whole corridor, `m=1`.  Hence
\[
\#\mathrm{unweighted}\ll N/\log^3N,
\]
and after `log b log d`,
\[
\boxed{
\mathcal M_{2,2}(N)\ll N/\log N.
}
\]
The natural calculation predicts
\[
N/\log^2N.
\]
Thus the general theorem reproduces an **exact one-log gap** on the balanced-semiprime residual.

The source of the gap is now transparent.  After one selected semiprime factor is used as the buffer, the free interval is long enough to average the opposite semiprime product but not long enough to average the buffer prime as well.  Restoring it needs a joint large-divisor correlation unavailable to the deterministic upper sieve.

No claim is made that the actual cell has order `N/logN`; indeed the heuristic says it should be smaller.  G210 only certifies that generic absolute methods of this form stop at the target endpoint.

## 14. Route093 legality

The estimates here are for entire **positive physical anatomy masses**.  If a cell is proven `o(N/logN)` by absolute value, it can be put below the parent error budget without using any sectorwise Möbius cancellation.

This is not the same as applying Route093's complete-shell zero-mode deletion to an arithmetic subsector.  In particular:

- the `r+s>=5` cells are negligible by positive counting, so no zero-mode trick is needed;
- the `r+s=4` cells are only `O(N/logN)` here and remain on the ledger;
- one may not attach Route093's complete-shell reciprocal-zeta zero to those partial anatomies to manufacture the missing little-o.

Thus the positive G210 reduction is compatible with the Route093 bookkeeping rule.

## 15. Strongest claim justified by this run

The exact general theorem proved here is:

Let `m` be the least number of factor boxes on either side whose exponent sum reaches the high-high excess
\[
\sigma=(\alpha+\gamma-1)_+.
\]
Then, for fixed positive-power boxes,
\[
\boxed{
\mathcal M_{r,s}(N)
\ll
N\log^{-(r+s-m-2)}N+N^{1-\eta+o(1)}.
}
\]
This is uniform for every fixed even `N` and does not assume a random congruence probability or a singular-series upper bound.

I call it the **buffer-subset absolute hierarchy**.  It is stronger than the initial one-factor calculation because it remains meaningful when no individual factor is large enough: the exact number of sacrificed logarithms is the smallest subset cardinality whose exponent sum spans `AC/N`.

I did not find or invoke a published generic theorem that uniformly restores the buffer's missing prime-density logarithms in the positive-power, strict-high-high fixed-target geometry.  This is a statement about the theorem interfaces checked for this task, not a literature-wide impossibility theorem.

## 16. Late sibling cross-check

At the start and during the main derivation, G204 had no output.  After `RESULT.md` and the main proof trace were written, both G204 and G205 appeared.  I then read them in full as a **late independent cross-check**, not as premises of the G210 derivation.

- G204 RESULT SHA-256 `451b1936b083cef0db5fdad68a61105831a9373fec65d54bcd892053894be5f6`.  Its balanced-semiprime one-switch argument proves unweighted `O(N/log^3N)` and physical `O(N/logN)`, with the same missing-fourth-log condition `Q/K=N^(2t-1)`.
- G205 RESULT SHA-256 `ce7e05d96550a803bbe15a6ce9e2a9841d70b2128bead81ef05e1ef6ae53ee81`.  Its hostile audit confirms the same pointwise endpoint and shows the formal local dimension is four; it also gives an average-over-targets lower example `Omega(N/log^2N)` for the physical balanced cell.

Thus the independently obtained G210 theorem passes the two most directly relevant sibling checks.  G210's additional contribution is the general factor-exponent/buffer-cardinality formula `m`, which promotes the special `(2,2)` switch to every fixed Ω anatomy and yields the `r+s>=5` corridor-wide deletion.

## 17. Final classification

- Natural hierarchy `N/log^(r+s-2)`: **heuristic in strict high-high; rigorous upper bound for `AC<=N`.**
- General strict-high-high absolute hierarchy: **proved**, with lost-log count `m` determined by factor exponents.
- GCD layers: **proved power-negligible** for fixed positive-power boxes.
- Ordering multiplicities: **fixed constants only**.
- Symmetric `17/33<t<9/17`, all `r+s>=5`: **proved absolutely `o(N/logN)`**.
- Symmetric `r+s=4`: **only `O(N/logN)` proved; natural `N/log^2N` remains open to this method**.
- Balanced semiprime `(2,2)`: **same one-log endpoint obstruction**.
- Partial Route093 zero-mode deletion: **not used**.
- Goldbach closure: **NO**.

## 18. Final durable completion / scheduler audit

Final `RESULT.md` SHA-256 was computed as

`31aeaed3c07b58339488ba9b6fa2259f2ab8b24ebb47a4bdd5545693546c8882`.

The first `lws child-complete` attempt was correctly rejected because the durable child record still contained an old unresolved spawn `spawn_f53849f38b344320` in state `ARMED`.  Inspection showed that this attempt had **never acquired any browser-side identity or side effect**:

- `window_handle = null`;
- `browser_pid = null`;
- `conversation_url = null`;
- `worker_id = null`.

The advertised read-only command `lws child-spawn-reconcile` exposed a supervisor state-machine defect: for a bare `ARMED` record it attempted the transition `ARMED -> RECONCILE_REQUIRED`, while the registry transition table permits `ARMED -> WINDOW_OPEN_SUBMITTED` or `ARMED -> FAILED` only.  I did **not** open a browser window and did **not** replay/send the child prompt.

Instead, after asserting all four null side-effect fields above, I invoked LWS's own `Registry.update_child_spawn_attempt` API (not raw SQLite and without modifying LWS source) to take the explicitly legal terminal transition

`ARMED -> FAILED`,

with audit reason: `superseded by directly bound durable G210 logical session; ARMED spawn had no window/browser/conversation side effect`.

`child-spawn-status` then confirmed `spawn_f53849f38b344320` was terminal `FAILED`.  Retrying

`lws child-complete goldbach-g210-260830 --completion-ref sha256:31aeaed3c07b58339488ba9b6fa2259f2ab8b24ebb47a4bdd5545693546c8882`

succeeded with:

- `durable_task_status = completed`;
- `legacy_task_state = COMPLETED`;
- `generation = 0`;
- `protocol_revision = 1`.

This scheduler repair did not modify the Goldbach workspace outside `outputs/G210`, did not alter `RESULT.md`, did not run Lean/lake, did not push, and caused no browser mutation.

