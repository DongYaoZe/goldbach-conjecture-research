# G614 RESULT — direct M2 reciprocal-prime theorem attack after Route268

Date: 2026-08-31  
Durable child: `goldbach-g614-260831`

## Verdict

\[
\boxed{\textbf{SHARP NEGATIVE / NEW RECIPROCAL-PRIME THEOREM TARGET; NO NEW M2 DELETION}}
\]

G614 attacks the exact prime-aware transference gap left by hostile-certified Route249/268.  The question is whether one can bypass the impossible coefficient-uniform short Fourier completion and instead use a theorem that knows the surviving variables are primes: Bourgain's reciprocal-prime cancellation, its prime/composite-modulus descendants, or a large-prime-factor CRT reduction of the squarefree M2 modulus.

The answer from the audited literature is negative at the required normalization.

The main conclusions are:

1. **The composite-squarefree modulus itself is not the fundamental theorem-range obstruction.**  Baker 2012 already covers squarefree moduli pointwise for prime reciprocal sums in the `q^(1/2+delta)` regime, and Korolev--Changa 2020 gives a prime Kloosterman estimate for arbitrary integer modulus down to `q^(1/2+epsilon)`.  These theorems legally see the M2 prime length.

2. **Their power savings are much too small after the second prime, material-frequency family, and physical modulus family are restored.**  The M2 packet requires one full factor
   \[
   \boxed{H=Q^{2\beta-1}}
   \]
   of relative saving.  Korolev--Changa's strongest square-root-range one-prime theorem supplies only
   \[
   H^{-\vartheta_0/2+o(1)},
   \qquad
   \vartheta_0=\frac{29-5\sqrt{33}}8=0.0346483459\ldots,
   \]
   hence only `H^(-0.01732417...)`.  Baker's explicit squarefree pointwise saving is smaller still.

3. **The strongest clean direct two-prime theorem found is Bourgain--Garaev for arbitrary modulus.**  Their prime-restricted reciprocal-energy theorem and double-prime inverse-product corollary allow arbitrary bounded separated prime coefficients.  Exact moment optimization on the M2 balanced box has unique power-saving choice `k1=k2=1`; it recovers exactly
   \[
   \boxed{H^{1/2}}
   \]
   and therefore leaves the fixed-power excess
   \[
   \boxed{H^{1/2}}.
   \]
   Thus even the theorem that directly keeps **both** M2 prime variables is still quantitatively critical by a square root of the missing frequency factor.

4. **Singling out a large prime factor of the squarefree modulus does not make Bourgain's prime-modulus theorem legally attach.**  If `d=rs` is squarefree, exact CRT gives
   \[
   e_{rs}(A\bar x)
   =e_r(A\bar s\,\bar x)e_s(A\bar r\,\bar x).
   \]
   Fixing the second M2 prime and trying to apply a reciprocal-prime theorem only modulo a large prime factor `r` leaves the prime-dependent complementary weight
   \[
   w_s(p)=e_s(C\bar p).
   \]
   Bourgain A.9 is not a theorem with arbitrary such reciprocal weights.  Splitting by residues modulo `s` produces a prime-in-AP reciprocal theorem problem, not the printed A.9 interface.  Hence the complementary CRT phase cannot be silently discarded or absorbed.

5. The exact successor target is therefore not merely "Bourgain for composite moduli."  A useful new theorem must either be a **squarefree-modulus two-prime reciprocal theorem strong enough to recover one full `H`**, or a **CRT-stable weighted one-prime theorem** on a large prime factor.  If
   \[
   r=Q^{1-\sigma},\qquad s=Q^\sigma,
   \]
   and the latter theorem saves `r^{-Delta}`, it must satisfy
   \[
   \boxed{(1-\sigma)\Delta>2\beta-1.}
   \]
   Equivalently, a bound `P^(1-delta_p)` needs
   \[
   \boxed{\delta_p>2-1/\beta,}
   \]
   whose required exponent ranges from `1/4` at `beta=4/7` to `2/7` at `beta=7/12`.

No nonempty fixed-power M2 component is deleted by the audited reciprocal-prime theorems.  No whole M2/U1/H5 theorem is proved.  Goldbach remains **OPEN**.

---

## 1. Exact inherited M2 packet and normalization

Use the hostile-certified Route249 scales relative to
\[
Q=N^{1/2}:
\]
\[
\boxed{
P=Q^\beta,
\qquad
H=Q^{2\beta-1},
\qquad
\frac47<\beta<\frac7{12}.
}
\tag{1.1}
\]
Then
\[
\boxed{P^2=QH.}
\tag{1.2}
\]

For a literal small squarefree projector quotient `m=N^{o(1)}`, the pre-Poisson reciprocal packet is schematically
\[
\mathcal C_m
=
\frac{\mu(m)}{\phi(m)}
\sum_{d\asymp Q/m}^{\rm sf}\mu(d)
\sum_{h\asymp H}
\sum_{p_1,p_2\asymp P}
W\,
 e_d\!\left(Nh\overline{mp_1p_2}\right),
\tag{1.3}
\]
with the exact inherited unit/squarefree/smooth/localizer restrictions.

The complete hostile-certified descendant from Route249/G571 must retain
\[
\boxed{
q=amtcr,
\qquad
j=amk,
\qquad
ar\mid N-jp_1p_2,
}
\tag{1.4}
\]
and
\[
\boxed{
(q/(tc),j)=am.
}
\tag{1.5}
\]
The physical signed coefficient is represented by
\[
\boxed{
\frac{\mu(t)\mu(q/(tc))}{\phi(m)}
}
\tag{1.6}
\]
with Poisson amplitude `H/(tc)`.  G614 never erases the `c`-family or reuses a Möbius sign after a positive norm has destroyed it.

### The exact missing saving

The trivial pre-Route125 scale of (1.3) is
\[
Q\cdot H\cdot P^2
=Q^2H^2.
\tag{1.7}
\]
The physical target before the exact Route125 `H^{-1}` normalization is
\[
Q^2H(\log N)^{-A}.
\tag{1.8}
\]
Therefore every direct reciprocal-prime theorem must recover
\[
\boxed{H=Q^{2\beta-1}}
\tag{1.9}
\]
(up to the fixed logarithmic/subpower localizer budget).

This one-line normalization is the decisive ledger.  A theorem can be nontrivial as a fixed-modulus prime exponential-sum estimate and still be far below the M2 requirement.

---

## 2. Bourgain 2005: exact source status and legal interface

The original cited article is

J. Bourgain, *More on the sum-product phenomenon in prime fields and its applications*, International Journal of Number Theory **1** (2005), 1--32, DOI `10.1142/S1793042105000108`.

G614 located the original publisher page and directly inspected the publisher preview.  This verifies the article identity and that the Appendix contains the Kloosterman machinery used in later prime applications.  The publisher full PDF/Appendix was blocked by access controls, so G614 **does not claim that Theorem A.9 was reread line-by-line from the 2005 full PDF**.

The A.9 interface was independently cross-checked in two later primary papers:

- Qixiang Shen, *A problem of D. H. Lehmer in short intervals. I*, arXiv:2607.07710v1, which explicitly recalls Bourgain A.9;
- Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), whose introduction independently records the same Bourgain range before proving stronger explicit variants.

The recalled Bourgain statement is: for prime modulus `r`, primitive numerator, fixed `eta>0`, and
\[
r^{1/2+\eta}<P<r,
\]
one has some power saving
\[
\sum_{p\le P}e_r(B\bar p)
\ll P^{1-\delta(\eta)}.
\tag{2.1}
\]

Because the original A.9 full text was not accessible, (2.1) is **not** promoted here as a direct positive G614 theorem attachment.  More importantly, the no-go below uses stronger extensions whose primary theorem text was directly available; the source-access caveat cannot create a positive M2 deletion.

---

## 3. Baker 2012: squarefree moduli already lie in the pointwise theorem

Baker 2012 defines
\[
S_q(a;x)=\sum_{x<p\le2x\atop(p,q)=1}e_q(a\bar p).
\]
Write
\[
q=uv,
\qquad (u,v)=1,
\]
with `u` squarefree and `v` squarefull.

Baker Theorem 1 states, for `v<=x^(1/4)` and `0<delta<=1/24`, that
\[
S_q(a;x)
\ll_\delta x^{1-\delta^4/2000}
\tag{3.1}
\]
when
\[
vq^{1/2+\delta}\le x\le q^{3/4+\delta},
\qquad (a,q)=1.
\tag{3.2}
\]

For the primitive squarefree M2 modulus, `v=1`.  Thus a composite squarefree `d` is not excluded from Baker's theorem.  Since
\[
\beta-\frac12\ge\frac1{14}>\frac1{24},
\]
one may take the theorem parameter `delta=1/24` uniformly away from endpoints.

But the relative `Q`-saving is only
\[
Q^{-\beta/(2000\cdot24^4)},
\tag{3.3}
\]
whereas G614 needs
\[
Q^{-(2\beta-1)}.
\tag{3.4}
\]
The exponent in (3.3) is below `10^{-8}` throughout M2, while the required exponent in (3.4) is at least `1/7`.

Hence:

\[
\boxed{
\text{Baker Theorem 1 legally reaches the squarefree M2 prime length, but its power is far too small.}
}
\tag{3.5}
\]

### Baker modulus average

Baker Theorem 2 gives
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;P)|
\ll
\left(Q^{11/10}P^{4/5}+QP^{11/12}\right)Q^\varepsilon
\tag{3.6}
\]
for `Q^(1/2)<=P<=2Q`.

Fixing the second prime and material frequency before applying (3.6), then restoring both, gives the two scales
\[
Q^{11/10}P^{9/5},
\qquad
QP^{23/12}
\tag{3.7}
\]
against the required `Q^2` normalization after the common factors are removed.  Both are already supercritical at `beta=4/7`.  The modulus average therefore does not close a nonempty M2 cell either.

---

## 4. Bourgain--Garaev: arbitrary-modulus two-prime theorem and exact H^(1/2) deficit

G614 directly read the primary TeX of Bourgain--Garaev, *Kloosterman sums in residue rings*.

For arbitrary integer modulus `m`, their prime-restricted reciprocal-energy theorem bounds the number `J_{2k}` of prime solutions of
\[
p_1^{-1}+\cdots+p_k^{-1}
\equiv
p_{k+1}^{-1}+\cdots+p_{2k}^{-1}\pmod m
\]
by
\[
J_{2k}
<
(2k)^k
\left(\frac{P^{2k-1}}m+1\right)P^k.
\tag{4.1}
\]

The corresponding double-prime Kloosterman corollary permits arbitrary bounded separated prime coefficients and gives, for moment parameters `k1,k2`,
\[
\begin{aligned}
\left|\sum_{p\le P_1}\sum_{q\le P_2}
\alpha(p)\beta(q)e_m(A\bar p\bar q)\right|
\ll {}& P_1P_2
B_{k_1}(P_1,m)^{1/(2k_1k_2)}\\
&\times
B_{k_2}(P_2,m)^{1/(2k_1k_2)}
\end{aligned}
\tag{4.2}
\]
up to the explicit printed moment constants, where
\[
B_k(P,m)=P^{k-1}m^{-1/2}+m^{1/2}P^{-k}.
\tag{4.3}
\]

Set
\[
P_1=P_2=P=Q^\beta,
\qquad m\asymp Q.
\]
G614's exact rational checker optimizes (4.2) over all positive moments `k1,k2<=12` on a dense rational grid of the whole strict M2 strip.  The unique power-saving optimum is
\[
\boxed{k_1=k_2=1.}
\tag{4.4}
\]
It yields
\[
\boxed{
|\text{two-prime block}|
\ll
P^2Q^{1/2-\beta+o(1)}
=P^2H^{-1/2+o(1)}.
}
\tag{4.5}
\]

Restoring the material-frequency family and the physical modulus family gives
\[
QH\cdot P^2H^{-1/2}
=Q^2H^{3/2+o(1)}.
\tag{4.6}
\]
The target is `Q^2H`, so the exact residual excess is
\[
\boxed{H^{1/2+o(1)}}.
\tag{4.7}
\]

This is the cleanest direct diagnosis in G614:

> **The best audited arbitrary-modulus theorem that genuinely keeps both physical M2 primes already inside its theorem interface recovers only half of the missing frequency power.**

The Bourgain general-modulus multilinear lemma in the same architecture requires a theorem-prescribed number `k=k(gamma)` of independent large anti-concentrated sets.  The hard M2 fiber has only the two physical prime factors.  Creating additional independent factors by decomposition changes the one-count structure and is not a literal application of that theorem to the M2 survivor.

---

## 5. Korolev--Changa 2020: arbitrary modulus down to the square-root range, but quantitatively far short

Korolev--Changa, *New Estimate for Kloosterman Sums with Primes*, Mat. Zametki 108:1 (2020), 94--101 / Mathematical Notes 108:1 (2020), 87--93, proves an estimate for a Kloosterman sum with primes for **arbitrary integer modulus `q`** throughout
\[
q^{1/2+\varepsilon}\le X\ll q^{3/2}.
\tag{5.1}
\]

On the first branch containing the whole M2 interval, the theorem gives a relative factor
\[
\Delta=(Xq^{-1/2})^{-\vartheta_0},
\qquad
\boxed{
\vartheta_0=\frac{29-5\sqrt{33}}8
=0.034648345914\ldots
}
\tag{5.2}
\]
up to an arbitrarily small fixed `q^zeta` loss.

Insert
\[
X=P=Q^\beta.
\]
Then
\[
\Delta
=Q^{-\vartheta_0(\beta-1/2)}
=H^{-\vartheta_0/2}.
\tag{5.3}
\]
Numerically
\[
\boxed{
\frac{\vartheta_0}{2}=0.017324172957\ldots
}
\tag{5.4}
\]
so the theorem recovers only `H^0.017324...` of the required full factor `H`.

After restoring the second physical prime, all material frequencies, and physical moduli, the remaining excess is
\[
\boxed{
H^{1-\vartheta_0/2+o(1)}
=H^{0.982675827\ldots+o(1)}.
}
\tag{5.5}
\]

This closes an important conceptual loophole:

\[
\boxed{
\text{A direct arbitrary-composite-modulus reciprocal-prime theorem exists in the right length range; it is simply much too weak for M2.}
}
\tag{5.6}
\]

Therefore the Route268 gap should no longer be described merely as "we need Bourgain for squarefree moduli."  The missing theorem must incorporate more of the two-prime/frequency covariance or deliver dramatically stronger quantitative cancellation.

---

## 6. Exact CRT large-prime-factor attack

Let a squarefree reduced modulus factor as
\[
d=rs,
\qquad (r,s)=1.
\]
For every unit `x mod d`, CRT gives the exact identity
\[
\boxed{
 e_{rs}(A\bar x)
 =
 e_r(A\bar s\,\bar x)
 e_s(A\bar r\,\bar x).
}
\tag{6.1}
\]
The finite checker verifies (6.1) in 1,156,624 cases; this is diagnostic support for an elementary identity, not the proof.

Now set `x=p_1p_2` and fix `h,p_2,r,s`.  The first CRT factor becomes a reciprocal-prime phase modulo `r`, but the second remains
\[
\boxed{
 w_s(p_1)=e_s(C\overline{p_1}).
}
\tag{6.2}
\]
Therefore the desired theorem is not Bourgain's unweighted prime-modulus sum
\[
\sum_p e_r(B\bar p),
\]
but a twisted sum
\[
\sum_p w_s(p)e_r(B\bar p).
\tag{6.3}
\]

No audited form of Bourgain A.9 permits the arbitrary complementary reciprocal weight (6.2).  Three natural attempts do not repair this:

1. **Residue split modulo `s`.**  This replaces (6.3) by prime reciprocal sums modulo `r` restricted to arithmetic progressions modulo `s`; that is a new prime-in-AP theorem interface.
2. **Character expansion of `w_s`.**  This asks for reciprocal-prime estimates twisted by the complete character family of the complementary modulus; A.9 is not such a hybrid theorem.
3. **Absolute-value removal of `w_s`.**  Since `|w_s|=1`, discarding it destroys precisely the cancellation one hoped to get from the prime variable; the triangle inequality cannot transfer the A.9 saving to the weighted sum.

Thus:

\[
\boxed{
\text{A large prime factor of }d\text{ cannot be singled out while silently retaining the complementary CRT reciprocal phase.}
}
\tag{6.4}
\]

This is a theorem-interface obstruction, not a divisor-counting issue.

The direct arbitrary-modulus theorems of Sections 4--5 avoid the CRT-weight problem because they work modulo the full `d`; their failure is instead quantitative.

---

## 7. Exact successor theorem thresholds

Suppose
\[
r=Q^{1-\sigma},
\qquad
s=Q^\sigma,
\qquad
0\le\sigma<1-\beta,
\tag{7.1}
\]
so the physical prime interval still lies below `r`.

A future CRT-stable theorem of the schematic form
\[
\boxed{
\sum_{p\asymp P}\Lambda(p)
 w_s(p)
 e_r(B\bar p)
\ll
P\,r^{-\Delta}
}
\tag{7.2}
\]
would save the `Q`-power
\[
Q^{-(1-\sigma)\Delta}.
\]
To recover the missing M2 factor `H=Q^(2beta-1)`, it must satisfy
\[
\boxed{
(1-\sigma)\Delta>2\beta-1.
}
\tag{7.3}
\]
The theorem must be uniform over the actual complementary reciprocal weight, second-prime unit twist, common-frequency numerator, and the legal small quotient/descent masks; it may not average the fixed target `N`.

If instead the theorem is phrased as a prime-length power saving
\[
\ll P^{1-\delta_p},
\]
then
\[
\boxed{
\delta_p>2-\frac1\beta.
}
\tag{7.4}
\]
At the two M2 endpoints this is
\[
\boxed{
\delta_p>\frac14
\quad\text{at }\beta=\frac47,
\qquad
\delta_p>\frac27
\quad\text{at }\beta=\frac7{12}.
}
\tag{7.5}
\]

An equivalent two-prime target avoids factorization of `d` entirely:

> For squarefree `d~Q`, `h~H`, and the exact legal M2 coefficient/localizer class, prove a joint reciprocal-prime estimate whose aggregate saving over the `d,h,p1,p2` family is at least `H(log N)^A`, while retaining the physical Möbius sign and the fixed adversarial numerator.

The Bourgain--Garaev result (4.5) proves only the square root of this target.

---

## 8. Fixed-N, sign, numerator and descendant audit

### Fixed target

`N` is fixed and adversarial throughout.  None of the positive theorem interfaces above is converted into an average over target integers.

### Primitive numerator

On `(Nh,d)=1`, fixing the second prime leaves a primitive numerator for a one-prime reciprocal theorem because multiplication by `p_2^{-1}` preserves invertibility.  Therefore the negative power ledgers above already hold on the exact primitive face; improved nonprimitive descendants cannot delete that hostile subfamily.

### Numerator descent

The exact complete family still has (1.4)--(1.6).  A reduced modulus can make some deep descendants easier, but the primitive face remains, so descendant gains alone do not produce a whole M2 result.

### Small quotient and `t,c` families

For literal `m<=log^B N` and the already-audited harmonic `t,c` restoration, all costs are logarithmic/subpower.  They cannot repair fixed excesses `H^(1/2)` or `H^(0.9826...)`.  Conversely they may not be omitted from a future theorem statement.

### Common frequency

The Route249 common variable `j~Q/H` is not a free averaging family supplied by Bourgain/Baker/Korolev--Changa.  In the direct pre-Poisson attack it is represented by the physical material-frequency family of length `H`, which must be fully restored.  Forgetting this family is exactly how a superficially nontrivial individual reciprocal-prime theorem can be mistaken for an M2 deletion.

### Signs

No Möbius sign is used after an absolute-value estimate has erased it.  Bourgain--Garaev's double-prime theorem permits bounded separated prime coefficients, so inherited separated prime weights are legal, but its absolute bound still leaves (4.7).  No free cancellation over `mu(d)` is inserted afterward.

---

## 9. Current-theorem cross-check

The direct reciprocal-prime conclusion is not altered by the strongest recent complete-Kloosterman advances checked during G614.

- Pascadi's 2026 bilinear complete-Kloosterman technology accepts variables **after** complete-Kloosterman formation.  Route268 proves that an arbitrary prime-supported physical sequence cannot be exactly compressed into only `d/P` additive modes, so this theorem does not manufacture the missing prime-aware transference.
- Current finite-field box estimates concern Cartesian boxes in finite fields, not prime-supported subsets of a squarefree composite residue ring with the Route249 fixed-target numerator and descendant masks.

Hence these are downstream or geometrically different interfaces.  They do not turn Sections 4--7 into a positive M2 deletion.

---

## 10. Exact diagnostic checker

`outputs/G614/check_g614.py` verifies with exact rational arithmetic / finite modular identities:

1. 1,156,624 CRT phase cases for (6.1);
2. the M2 scale identities `P=Q^beta`, `H=Q^(2beta-1)` and the required full saving `H`;
3. Bourgain--Garaev moment optimization on a rational M2 grid, with `k1=k2=1` the unique power-saving optimum and exact saving `H^(1/2)`;
4. the required one-prime exponents `1/4` and `2/7` at the M2 endpoints;
5. the constant `theta0=(29-5sqrt(33))/8` and `theta0/2`;
6. Baker Theorem 1's explicit squarefree saving is orders of magnitude below the M2 requirement;
7. the conditional prime-factor threshold `(1-sigma)Delta>2beta-1`.

The final checker output ends

`G614 CHECK PASS`.

These checks certify algebra/exponent bookkeeping only.  They do not replace any infinite analytic theorem.

---

## 11. Claim classification

| Claim | G614 status |
|---|---|
| Route249/268 exact common-frequency/descendant geometry | **hostile-certified input** |
| M2 direct reciprocal theorem must save one full `H` | **proved scale ledger** |
| Bourgain A.9 original article located | **YES** |
| Bourgain 2005 Appendix A.9 directly reread from full original PDF | **NO; publisher access blocked, explicitly not claimed** |
| Bourgain A.9 prime-modulus interface cross-checked in Shen/Baker primary papers | **literature, source-audited** |
| Baker 2012 Theorem 1 covers squarefree M2 moduli/length | **literature, direct primary audit** |
| Baker pointwise saving closes M2 | **NO; fixed-power deficit** |
| Baker averaged Theorem 2 closes M2 | **NO; fixed-power deficit** |
| Bourgain--Garaev arbitrary-modulus prime reciprocal energy | **literature, direct primary audit** |
| Bourgain--Garaev direct two-prime optimum saves `H^(1/2)` | **proved exponent calculation + diagnostic checker** |
| Bourgain--Garaev closes M2 | **NO; residual `H^(1/2)`** |
| Korolev--Changa arbitrary-modulus theorem reaches `q^(1/2+eps)` | **literature, direct primary audit** |
| Korolev--Changa closes M2 | **NO; residual `H^(1-theta0/2)`** |
| exact CRT identity (6.1) | **proved elementary identity + finite_verified diagnostic** |
| Bourgain A.9 absorbs complementary reciprocal CRT weight | **NOT ESTABLISHED / theorem-shape mismatch** |
| large-prime-factor split gives current M2 deletion | **NO** |
| threshold (7.3)/(7.4) for a future weighted theorem | **proved necessary scale condition for this architecture** |
| new nonempty fixed-power M2 deletion | **NONE** |
| whole M2/U1/H5 theorem | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 12. Parent-facing reusable statement

> **G614 reciprocal-prime M2 certificate.**  On hostile-certified Route249/268, write `P=Q^beta`, `H=Q^(2beta-1)`, `4/7<beta<7/12`.  The pre-Route125 reciprocal packet has trivial size `Q^2 H^2` and target `Q^2 H log^{-A}N`, so a direct prime theorem must recover one full factor `H`.  This is not blocked merely by the modulus being squarefree composite: Baker 2012 pointwise already covers squarefree moduli in the square-root-plus range, and Korolev--Changa 2020 gives an arbitrary-modulus prime Kloosterman theorem down to `q^(1/2+eps)`.  Their explicit powers are nevertheless far too small.  The strongest clean direct two-prime theorem audited is Bourgain--Garaev's arbitrary-modulus prime reciprocal-energy/double-prime bound; exact moment optimization gives only `P^2 H^{-1/2+o(1)}`, so after physical restoration it leaves a precise `H^(1/2)` excess.  Trying instead to factor `d=rs` and apply Bourgain only to a large prime factor `r` is not theorem-legal: CRT leaves the same prime carrying a complementary reciprocal weight `e_s(C/p)`, not covered by A.9.  A future CRT-stable weighted theorem saving `r^{-Delta}` must satisfy `(1-sigma)Delta>2beta-1` for `r=Q^(1-sigma)`, equivalently a `P^(1-delta_p)` theorem needs `delta_p>2-1/beta` (from `1/4` to `2/7` across M2).  No present reciprocal-prime theorem yields a nonempty fixed-power M2 deletion.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]

---

## 13. Source ledger

Project inputs:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
0f9ffa0fc7f7222551aa0efd4dc39fe8d9e390e9a9a0c2a83c9ec6c2eee9ab81  tasks/G614.md
11564b68aa26e732550cb61da477218d66d9da610653be02f657848afc59e099  PARENT_ROUTE_249_hostile_certified_repaired_M2_common_frequency_small_quotients.md
d04908bc6aed23ce5c6a2db2bada2c0feca48a84d58572094d3dec6185552dea  PARENT_ROUTE_268_parent_certified_M2_prime_preserving_short_completion_nogo.md
bb6d64815ad6c8e86156b22d5132357baec264bb4abc390a2fdaa721716ac20a  outputs/G600/RESULT.md
96a92668e57437ada21224912e88eb0881f137922185a5b3412a485e15029129  outputs/G566/RESULT.md
b559886fcb9b9b5b479f0961633e08ca2e9b5ab56bdc440225fb666b1ad69624  outputs/G571/RESULT.md
4761e3d790ed46a29bf830daa9e9836c3939d384458e86516a39fe7b5b940505  outputs/G580/RESULT.md
```

Primary/source copies directly used or cross-checked:

```text
47e6937d6b75d7ed5a0652929af65a87d37d9f667b67939a097c58cc95d76b82  Bourgain--Garaev prime-field primary TeX
f357df07ff019761adbbe971a72851c8c6059eccf3f8b2967fb0bfa0273e0eac  Bourgain--Garaev residue-ring primary TeX
a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6  Baker 2012 primary extracted text
303a0f02bf77bab5aa6384884108aaedeb138865e39afdd2daa2d2b731a12acd  Shen arXiv:2607.07710 primary TeX
2a68259b4f641c23b236d3afa52f344869cb3771ab7ed5179d1d6810df2bbfc2  Korolev arXiv:1911.09981 extracted primary TeX
fa6c065c94055f25986640923e979545513602c6a54142a08e2d8b64ec0b6cfd  Changa--Korolev arXiv:1911.12589v2 primary PDF
```

No withdrawn result is used positively.  No Lean/lake was run.  No push was performed.
