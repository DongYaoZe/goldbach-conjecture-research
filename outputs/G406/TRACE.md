# G406 TRACE — Route162 M2 two-middle-prime + very-short-residual audit

Date: 2026-08-30
Status: child research trace. Goldbach OPEN.

## 0. Task / independence / scope

Assigned packet: `tasks/G406.md`.

Work only on the certified primitive squarefree Route162 M2 survivor
\[
4/7<\beta<7/12,
\qquad
u=p_1p_2r,
\]
with
\[
\tau_i:=\log_N p_i\in[m_-,m_+],
\quad m_-=2-3\beta,
\quad m_+=4\beta-2,
\]
and
\[
\rho:=\log_Nr\le \rho_*=7\beta-4<3\beta-3/2.
\]
The product constraint is
\[
\tau_1+\tau_2+\rho=\beta.
\]
Fixed even target `N` is kept throughout. No target/shift averaging is introduced.

Read independently:
- `00_RESEARCH_PROTOCOL.md`;
- `synthesis/PARENT_ROUTE_162_certified_selector_compressed_H5_survivor_anatomy.md`;
- parent Routes 153, 158, 143, 139, 125, 149;
- primary-source text copies for Fouvry–Shparlinski 2011 §2/§3 and Baker 2012 Theorems 1–2;
- current Pascadi 2026 bilinear-Kloosterman theorem as a possible post-reciprocity attachment check.

No sibling `RESULT.md` or `TRACE.md` was read. Source text files cached below other children were used only as primary-source copies.

No Lean/lake. No push.

## 1. Exact M2 geometry

Throughout the open strip,
\[
\frac14<m_-<m_+<\frac13,
\qquad 0<\rho_*<\frac1{12}.
\]
The identities
\[
2m_-+\rho_*=\beta,
\qquad m_+-m_-=\rho_*=7\beta-4
\]
will repeatedly expose the theorem deficit.

A crucial interior subcell exists for every fixed
\(4/7<\beta<7/12\):
\[
\boxed{\rho=0,\qquad \tau_1=\tau_2=\beta/2.}
\]
Indeed
\[
m_-<\beta/2<m_+
\iff \beta>4/7.
\]
Thus the M2 survivor always contains a balanced squarefree semiprime anatomy
\[
\boxed{u=p_1p_2,\quad p_1,p_2\asymp N^{\beta/2},\quad p_1\ne p_2.}
\]
This is an interior obstruction, not an equality-line artifact, and it has no signed residual left to exploit.

At the opposite extreme,
\[
\tau_1=\tau_2=m_-,\qquad \rho=\rho_*
\]
is also exactly compatible with the product constraint and is the worst corner for the direct two-prime FS ledger below.

A rational 1000-point sweep over the open strip checked all displayed orderings and threshold comparisons; it is computational sanity evidence only, while the inequalities themselves are elementary linear identities.

## 2. Primary theorem ledger

### Fouvry–Shparlinski 2011
É. Fouvry and I. E. Shparlinski, *A ternary quadratic form over primes*, Acta Arith. 150.3 (2011).

Primary source:
- Lemma 2.3, printed p.294:
  \[
  \sum_{q\sim Q}J_K(q)\ll (K^2Q+K^4)K^\varepsilon.
  \]
- Lemma 2.4, printed p.295, for arbitrary complex inner sequence `beta_m`, `L,M<=q`:
  \[
  S\ll \|\beta\|_\infty q^\varepsilon\min\{
  q^{1/8}L^{1/2}M^{1/2}J_L(q)^{1/8}J_M(q)^{1/8},
  q^{1/4}L^{3/4}J_M(q)^{1/4},
  q^{1/4}M^{3/4}J_L(q)^{1/4}\}.
  \]
- Corollary 2.6, pp.295–296:
  \[
  \sum_{q\sim Q}\max_{(a,q)=1}|S|
  \ll \|\beta\|_\infty Q^\varepsilon
  (Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}).
  \]
  The symmetric second Lemma-2.4 branch follows by the identical Hölder step.
- Lemma 2.7, p.296:
  \[
  S\ll \|\beta\|_\infty q^\varepsilon
  (LM^{1/2}+q^{1/4}L^{1/2}M).
  \]
- Theorem 3.3, statement printed p.301:
  \[
  \sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
  \ll (Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6})Q^\varepsilon,
  \]
  uniformly for `1<=x<=Q^{3/2}`.

The theorem averaging variable is the modulus `q~Q`; the numerator is maximized over primitive residue classes, so the fixed target `N` and Poisson frequency may remain inside the numerator. There is no averaging over `N`.

### Baker 2012
Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), printed p.352.

Theorem 2:
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll (Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon,
\qquad Q^{1/2}\le x\le2Q.
\]

Theorem 1 gives an individual-modulus power saving for a squarefree/squarefull factorization of `q`, but its explicit exponent is only `delta^4/2000`; it is quantitatively far too small for the M2 family restoration.

### Pascadi 2026 current check
Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, Geom. Funct. Anal., published 21 Aug 2026. Theorem 1.1 gives arbitrary-coefficient bilinear Kloosterman-sum savings at lengths at most `c^{1/2+o(1)}`; Theorem 1.2 exploits a modulus factorization, with Example 1.3 giving `c^{-1/12}` for balanced semiprime moduli and the full theorem beating the trivial bound at balanced lengths roughly `c^{5/12+eps}` to `c^{5/8-eps}`.

This is checked only as a possible reciprocity follow-up. The G406 reciprocal phase is a Kloosterman *fraction* with the arithmetic `mu(q)` modulus coefficient; converting it into a bilinear form of complete Kloosterman sums would require a completion in `q` that is not available here. Hence this theorem is **not attached** to M2.

## 3. Route125 family normalization inherited by G406

On the primitive root `Q=A=N^{1/2}`. Route125 Poisson frequency length and its reciprocal prefactor cancel at the fixed-power level before the FS/Baker modulus-average estimate, exactly as in the certified Route153 interface. Therefore the ledgers below compare the theorem output, plus restored `p_i,r` families, directly against the target `N^{1-o(1)}`.

The modulus sum `q~Q` is already inside FS/Baker. The fixed target enters only the primitive numerator. Dyadic prime/residual/frequency cells cost polylogarithmically. There is no polynomial hidden family count.

When a theorem-facing manipulation freezes `r`, restoring all such `r` costs at most `N^{\rho+o(1)}`; for squarefree M2, `|kappa(r)|<=tau(r)=N^{o(1)}`. Prime restrictions may only be enlarged after an absolute value at the theorem interface; doing so can only make the negative audit more favorable.

## 4. Direct FS with both middle primes retained

Fix a residual `r` and apply Lemma 2.4 to
\[
L=P_1=N^{\tau_1},\qquad M=P_2=N^{\tau_2},\qquad Q=N^{1/2}.
\]
Since each `tau_i>1/4`, both `P_i>Q^{1/2}` by fixed margin on interior cells. Hence in Lemma 2.3 the `K^4` term dominates for both prime lengths.

### First Lemma-2.4 branch
Hölder over `q` gives
\[
Q^{7/8}P_1P_2
\]
before restoring `r`, hence
\[
\boxed{E_{FS,1}=\frac7{16}+\tau_1+\tau_2+\rho
=\frac7{16}+\beta.}
\]
This is `<1` only for `beta<9/16`, already below the M2 strip. At `beta=4/7`, it is `113/112>1`.

### Second/third branches
The favorable orientation puts the larger prime in the exponent `3/4`. The binding `K^4` contribution is
\[
Q P_{\max}^{3/4}P_{\min}\,R,
\]
so
\[
\boxed{E_{FS,23}^{best}=\frac12+\beta-\frac14\tau_{\max}.}
\]
Power saving would require
\[
\tau_{\max}>4\beta-2=m_+,
\]
which is precisely outside the M2 interval. Thus
\[
\boxed{E_{FS,23}^{best}-1=\frac{m_+-\tau_{\max}}4\ge0.}
\]
At the upper face `tau_max=m_+`, the source gives only `N^{1+o(1)}`; every strict interior M2 cell loses a power.

For the balanced semiprime core `rho=0`, `tau_1=tau_2=beta/2`,
\[
\boxed{E_{bal}=1+\frac{7\beta-4}{8}.}
\]
This equals `1` in the limiting `beta=4/7` collar and is strictly worse immediately above it.

At the lower-lower / maximal-residual corner
\[
(\tau_1,\tau_2,\rho)=(m_-,m_-,\rho_*),
\]
the deficit is twice as large:
\[
\boxed{E=1+\frac{7\beta-4}{4}.}
\]
It tends to `49/48` at `beta=7/12`.

### Lemma 2.7
After summing trivially over `q~Q`, the favorable orientation has binding exponent
\[
\boxed{E_{2.7}^{best}=\frac58+\beta-\frac12\tau_{\max}.}
\]
Saving requires
\[
\tau_{\max}>2\beta-\frac34.
\]
But throughout `beta<5/8`, in particular throughout M2,
\[
2\beta-\frac34>4\beta-2=m_+.
\]
So Lemma 2.7 gives no M2 cell.

## 5. FS with one prime + tiny residual, other prime restored outside

Fix `p_2`, or symmetrically `p_1`, and put
\[
L=P=N^\tau,\qquad M=R=N^\rho,
\]
inside Lemma 2.4. Here `P>Q^{1/2}` while `R<Q^{1/2}`. Thus `J_P` is governed by `P^4`, whereas `J_R` is governed by `R^2Q`.

The first/third branch gives after restoring the other prime
\[
\boxed{E=\frac12+\beta-\frac\rho4.}
\]
Saving would need `rho>m_+=4beta-2`, impossible since `rho<=rho_*=7beta-4<m_+`.

The remaining branch gives
\[
\boxed{E=\frac58+\beta-\frac\tau4-\frac\rho2.}
\]
Saving needs
\[
\tau+2\rho>4\beta-\frac32.
\]
But even the formal M2 maximum
\[
\tau+2\rho\le m_++2\rho_*=18\beta-10
\]
is below `4beta-3/2` throughout `beta<7/12` (indeed equality would require `beta=17/28`, outside the strip).

Lemma 2.7 similarly yields either
\[
E=\frac12+\beta-\frac\rho2
\quad\text{or}\quad
E=\frac58+\beta-\frac\tau2,
\]
which would require respectively `rho>2beta-1` or `tau>2beta-3/4`; both thresholds lie beyond the allowed M2 lengths.

Therefore making the short signed residual a literal FS variable does not rescue any M2 cell.

## 6. Prime-specific modulus averages

### Baker Theorem 2
For one chosen middle prime `P=N^tau`, restoring the other prime and tiny residual as a total family of exponent `beta-tau`, the two primitive powers are
\[
\boxed{E_{B,1}=\frac{11}{20}+\beta-\frac\tau5,}
\qquad
\boxed{E_{B,2}=\frac12+\beta-\frac\tau{12}.}
\]
Saving requires
\[
\tau>5\beta-\frac94,
\qquad
\tau>12\beta-6.
\]
Both thresholds are beyond `m_+`:
\[
(5\beta-9/4)-m_+=\beta-1/4>0,
\]
\[
(12\beta-6)-m_+=8\beta-4>0.
\]
Thus Baker Theorem 2 controls no M2 interior cell.

### Baker Theorem 1
On the primitive squarefree modulus, the squarefull factor is `1`, so Theorem 1 is structurally legal on prime lengths `tau>1/4` after choosing a fixed `delta>0`. But after restoring the `Q=N^{1/2}` modulus family and the other-prime/residual family, the trivial baseline is `N^{1/2+beta}`. The theorem saves only `P^{delta^4/2000}` with `delta<=1/24`. This is many orders of magnitude smaller than the required fixed power `N^{beta-1/2}` (`beta-1/2>1/14`). It is quantitatively unusable for M2.

### Fouvry–Shparlinski Theorem 3.3
With one prime `P=N^tau` in the prime inverse sum and total restored family `N^{beta-tau}`, the powers are
\[
\boxed{E_{F,1}=\frac{13}{20}+\beta-\frac{2\tau}{5},}
\qquad
\boxed{E_{F,2}=\frac{13}{24}+\beta-\frac\tau6.}
\]
Saving requires
\[
\tau>\frac52\beta-\frac78,
\qquad
\tau>6\beta-\frac{11}{4}.
\]
Again both exceed `m_+` throughout the M2 strip:
\[
\left(\frac52\beta-\frac78\right)-m_+=\frac98-\frac32\beta>0,
\]
\[
\left(6\beta-\frac{11}{4}\right)-m_+=2\beta-\frac34>0.
\]
No M2 cell is gained.

## 7. Bettin–Chandee / non-generic coefficient audit

If one keeps the entire semiprime-supported `u` as the inverse variable and merely observes that its coefficient is supported on products of two primes, the Route125 Bettin–Chandee powers at `alpha=1/2` remain
\[
E_{BC,1}=\frac12+\frac{19}{20}\beta,
\qquad
E_{BC,2}=\frac7{16}+\beta.
\]
Both exceed `1` in the M2 range. Prime/semiprime support changes the relevant coefficient norms only by logarithmic density factors, not by a fixed power of `N`, so the published BC exponent polygon does not move.

Trying to keep only one prime as a BC reciprocal variable is not a literal attachment: the multiplier containing the inverse of `p_2r` modulo `q` varies with the modulus and is not a fixed theorem phase parameter.

## 8. Additive reciprocity / bilinear Kloosterman audit

On the primitive root, reciprocity gives schematically
\[
e_q(Kh\bar u)
=e_u(-Kh\bar q)\,e(Kh/(qu)).
\]
The scale relations are
\[
Q=N^{1/2},\qquad U=N^\beta,\qquad H=N^{\beta-1/2},
\qquad QH=U.
\]
The inverse has moved onto `q`, but the modulus-side arithmetic coefficient `mu(q)` remains. There is no smooth complete `q`-interval whose Fourier completion would turn this directly into a standard Kloosterman sum. Thus current bilinear Kloosterman-sum theorems, including Pascadi 2026, do not attach literally.

Even under the unrealistically favorable assumption that such completion were available, the natural dual frequency length is `H=U/Q`, i.e.
\[
H=U^{1-1/(2\beta)},
\]
whose exponent relative to `U` lies only between `1/8` and `1/7` in the M2 strip. This is far below the balanced `U^{5/12+eps}` length where Pascadi Example 1.3 advertises its strongest semiprime-modulus regime. Hence this route presently supplies no M2 deletion.

## 9. Exact second selector

Because an M2 fiber contains exactly two middle primes, its unordered middle pair is unique. On squarefree support,
\[
\boxed{\kappa(p_1p_2r)=4\kappa(r).}
\]
Equivalently, summing over the two ordered pairs gives the exact pair selector
\[
\boxed{
\kappa(u)1_{M2}
=2\sum_{(p_1,p_2)\,\text{ordered middle pair of }u}\kappa(u/(p_1p_2)).
}
\]
There is no `omega(u)` multiplicity loss; the residual coefficient depends only on `r`, not on the ordered outer prime pair.

This is a useful algebraic interface, but applying FS after it is exactly the two-prime calculation of §4, whose best published exponent is `>=1`. Moreover the balanced semiprime subcell has `r=1`, so any *further* selector based on a prime divisor of `r` is empty there. The selector therefore clarifies the obstruction but does not delete it.

## 10. Repeated-prime / artificial diagonal and endpoints

Primitive M2 itself has `p_1!=p_2`. If an ordered theorem-facing double-prime sum is enlarged and artificially introduces `p_1=p_2=p`, subtract that diagonal before applying the squarefree M2 identity. Its physical relation is `2tau+rho=beta`, and a trivial restored count is
\[
N^{1/2+\tau+\rho+o(1)}
=N^{1/2+\beta-\tau+o(1)}.
\]
Since `tau>=m_-=2-3beta`,
\[
1/2+\beta-\tau\le4\beta-3/2<5/6
\]
for `beta<7/12`. Thus the artificial repeated-prime diagonal is uniformly power-small and is not the obstruction.

Endpoint ledger:
- `beta=4/7`: the middle interval collapses, `m_-=m_+=2/7`, `rho_*=0`; direct two-prime FS reaches exponent exactly `1`, not a fixed saving.
- `beta=7/12`: global Route162 transition endpoint; `m_-=1/4`, `m_+=1/3`, `rho_*=1/12`; it is excluded from the open M2 theorem.
- prime-cell equality `tau=m_+`: direct two-prime FS gives exactly `N^{1+o(1)}`.
- prime-cell equality `tau=m_-`: this is also an inherited Route153 transition line, not promoted by an endpoint estimate.

All equality lines remain collars unless another theorem supplies its own fixed margin.

## 11. Consolidated verdict / future theorem target

**Proved exponent-audit statement (relative to the cited published interfaces):** none of the direct FS Lemma 2.4/2.7 orientations, Baker Theorems 1/2, FS Theorem 3.3, unchanged Bettin–Chandee, additive-reciprocity-to-current-Kloosterman completion, or the exact pair selector yields a fixed-power deletion of an interior M2 cell that includes the balanced semiprime core.

Consequently no nonempty beta subinterval of `(4/7,7/12)` can have **all M2** deleted by the audited theorem union, because for every beta the explicit interior cell
\[
\boxed{r=1,\quad \tau_1=\tau_2=\beta/2}
\]
remains outside all those positive regions.

The direct two-prime FS theorem deficit on that unavoidable core is
\[
\boxed{\Delta_{semi}(\beta)=\frac{7\beta-4}{8},}
\]
which grows to `1/96` as `beta->7/12`.

For the whole M2 polytope, the worst direct-FS deficit is
\[
\boxed{\Delta_{M2}(\beta)=\frac{7\beta-4}{4},}
\]
at `(tau_1,tau_2,rho)=(m_-,m_-,rho_*)`, tending to `1/48` at the top endpoint. A future theorem exploiting the signed residual might improve this worst corner, but it cannot avoid the `r=1` semiprime target.

Thus the first robust new analytic target is a **fixed-target, modulus-averaged reciprocal semiprime bilinear estimate** that genuinely gains beyond the FS `Q P_{max}^{3/4}P_{min}` term. Any whole-M2 theorem must at minimum beat the balanced-semiprime deficit above, while preserving the fixed adversarial `N` and the full modulus/frequency families.

Goldbach remains OPEN.

## Freeze / integrity metadata

- Frozen RESULT SHA-256: `fc4b0a0966bc0104923121548bf13712eb06f45ea225c5c7a8115783620f4ccd`.
- Output tree at freeze: `RESULT.md`, `TRACE.md` only.
- Scoped write rule: G406 created/modified only `outputs/G406/*` in the research workspace.
- `RESULT.md` is frozen after this digest; only TRACE receives this integrity metadata.
- No Lean/lake; no push; no sibling RESULT/TRACE read.
