# G207 TRACE — hostile audit of the prime–prime complement

Date: 2026-08-30
Durable child: `goldbach-g207-260830`
Logical session: `s_97ce58e3e02cd37a06075d47`
Run: `r_56a2a4162ff0d83e2a925795`

## Scope and protocol

Task: independently attack all current-theorem attempts for

\[
pb+qd=N,
\qquad p,q\asymp P=N^t\text{ primes},
\qquad b,d\asymp B=N^{1-t},
\qquad 17/33<t<9/17,
\]

with special calibration at `t=21/40`. The audit must restore both prime families, distinguish the physical arithmetic packet from its centered discrepancy, enforce Route093, and identify the weakest genuinely new theorem that would close the centered prime–prime packet near `21/40`.

Protocol read independently from `00_RESEARCH_PROTOCOL.md`. No Lean/lake was used. No push was performed. All Goldbach-workspace writes are confined to `outputs/G207`.

## Durable-session setup

Started a new Goal-mode logical session and bound it exactly as required:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g207-260830 --session-id s_97ce58e3e02cd37a06075d47
```

Binding returned `goldbach-g207-260830 session=s_97ce58e3e02cd37a06075d47`.

## Sources read

Read `tasks/G207.md`, `00_RESEARCH_PROTOCOL.md`, and Route093–099 synthesis notes. Read G167/G168/G178/G183/G187/G188/G196 and neighboring task packets only as project cross-checks, never as substitutes for primary sources.

Primary sources checked independently:

1. É. Fouvry, E. Kowalski, P. Michel, *Algebraic trace functions over the primes*, Duke Math. J. 163 (2014), arXiv:1211.6043, especially Theorem 1.5 and Remark 1.6.
2. S. Bettin, V. Chandee, *Trilinear forms with Kloosterman fractions*, Adv. Math. 328 (2018), cached primary TeX, Theorem `thm:boundTri`.
3. J. Maynard, arXiv:2006.08250, cached source `maynard_2006.08250_source.tar`, especially the Main/Second/Extended/Zhang-style Type-II statements.
4. Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177, cached primary TeX.
5. V. Blomer, A. Pascadi, arXiv:2607.24311, cached `main.tex`, all-moduli bilinear Kloosterman statements.
6. É. Fouvry, E. Kowalski, P. Michel, W. Sawin, *Bilinear forms with trace functions*, arXiv:2511.09459, especially the rank-one discussion in §9.10.

## Route093 invariant

Route093 allows zero-mode deletion only after recombining a **complete smooth arithmetic shell** so that the Möbius/Mellin reciprocal-zeta cancellation is actually present. It forbids deleting the zero mode of a partial arithmetic subsector.

For the prime–prime restriction,

\[
\mu(p)\mu(q)=+1.
\]

Hence its principal/zero term is not a cancellative Route093 shell zero mode. It is a physical main-bearing packet and remains in the ledger unless an exact one-sided physical decomposition has separately been certified.

## Prime–prime normalization

On a smooth fixed share let

\[
P=N^t,\qquad B=N^{1-t},\qquad p,q\asymp P\text{ prime},\qquad b,d\asymp B.
\]

For `(p,N)=1`, solve through

\[
qd\equiv N\pmod p.
\]

Since `t>1/2`, `B<P`. Poisson in `d` has nonzero frequency length

\[
H=P/B=N^{2t-1}
\]

and prefactor `B/P=H^{-1}`. Thus the off-zero packet is schematically

\[
\mathcal E_{pp}\sim \frac{B}{P}
\sum_{p\sim P\atop p\text{ prime}}
\sum_{0<|h|\lesssim H}
\sum_{q\sim P\atop q\text{ prime}}
\nu_{p,q,h}e_p(Nh\bar q),
\]

so `(B/P)H=1`. Any theorem applied for fixed `p,h` must restore the entire `p`-prime family afterwards.

States `p|N` are sparse and are retained as exceptional bookkeeping, not used to fake a power saving. In the reduced reciprocal sector `q=p` is absent; physically `p=q` also forces `p|N`.

## Prime density / Brun–Selberg audit

The principal unweighted representation scale is

\[
\frac{P}{\log P}\frac{P}{\log P}\frac{B}{P}
\asymp \frac{N}{(\log N)^2}.
\]

But the actual physical symmetric-coordinate weight is

\[
\log b\,\log d\asymp (\log N)^2
\]

on an interior fixed share. The prime-density logarithms are therefore cancelled by the physical logarithmic weights, leaving main scale `~N`, not `o(N/log N)`.

So “two prime selectors give `1/log^2`, hence negligible” is false for the actual weighted packet. Brun/Selberg upper-bound sieves improve only logarithms and cannot supply the fixed-power saving needed in the strict `t>1/2` range.

## FKM prime trace audit

For fixed reduced `p,h`, the phase `q -> e_p(Nh\bar q)` is a bounded-conductor reciprocal trace function. FKM Theorem 1.5 on a smooth dyadic interval with `X\asymp p\asymp P` gives, for every `eta<1/24`, optimistically

\[
\sum_{q\sim P\atop q\text{ prime}}e_p(Nh\bar q)
\ll P^{23/24+\varepsilon}.
\]

Restoring the outer `p`-prime family and using `(B/P)H=1` yields

\[
\mathcal E_{pp}^{FKM}\ll P^{47/24+\varepsilon}=N^{47t/24+\varepsilon}
\]

up to logs. Thus FKM controls only

\[
t<24/47\approx0.510638<17/33.
\]

At `t=21/40`, the exponent is

\[
47t/24=329/320=1+9/320.
\]

Swapping `p,q` gives the same obstruction. The theorem is fixed-modulus; it does not average the varying prime modulus family.

The 2025 Fouvry–Kowalski–Michel–Sawin bilinear-trace paper does not provide a hidden black-box closure: its general gallant theorem is rank `>=2`; §9.10 only sketches how some rank-one reciprocal cases could be analyzed separately, and the theorem interface is still fixed finite-field modulus rather than a varying-prime-modulus average.

## Bettin–Chandee audit

BC allows arbitrary coefficient sequences. Prime selectors improve `L^2` norms only by logarithmic factors, so the power boundary is unchanged. In the Route094 diagonal normalization,

\[
E_{BC,1}(t)=\frac3{20}+\frac{33}{20}t,
\qquad
E_{BC,2}(t)=\frac{15}{8}t.
\]

The first term is binding and gives exactly `t<17/33`.

At `t=21/40`,

\[
E_{BC,1}=813/800=1+13/800,
\qquad
E_{BC,2}=63/64<1.
\]

Thus direct BC is the nearest present theorem, missing the `N` scale by the fixed exponent `13/800`; prime density cannot remove this fixed power.

## Maynard audit

The Maynard mechanism that reaches past the BC boundary is a **factorable-modulus** theorem. If a large modulus of exponent `t` must be split with a factor of exponent `rho`, the favorable Zhang-style inequalities reduce (ignoring epsilon collars) to

\[
\frac{12t-4}{5}<\rho<1-t.
\]

At `t=21/40`,

\[
23/50<\rho<19/40,
\]

and Route097's `rho=37/80` witness lies inside. But a prime modulus has only polynomial-scale factor exponents `0` and `t`, neither legal. Putting the whole prime into the asymmetric factor also violates the corresponding length window. The Main/Second Type-II alternatives likewise require nontrivial factor anatomy and do not create a prime-modulus corridor.

Therefore Maynard's project-level `t<9/17` reach cannot be transferred to the prime–prime cell.

## Wright fixed-factor audit

Wright's theorem gains from a **fixed factor** `R` in the denominator and explicitly states that `R=1` recovers Bettin–Chandee (7.2).

A dyadic family of varying prime moduli has no nontrivial common fixed divisor, so the uniform prime-modulus mapping is `R=1`, giving no improvement beyond BC. If one fixes a particular prime as `R=p`, the theorem no longer contains the outer prime family; summing over `p` afterwards restores exactly the family factor the attempted argument omitted.

Hence Wright does not close the complete prime–prime cell.

## Post-Cauchy Kloosterman audit

To manufacture a complete Kloosterman-sum problem from the reciprocal phase while retaining an arbitrary long arithmetic coefficient, the legal standard move is Cauchy/dispersion. Off-diagonal prime-modulus pairs produce

\[
c=\operatorname{lcm}(p_1,p_2)=p_1p_2\asymp P^2,
\]

followed by the outer square root and restoration of about `P^2/(log P)^2` modulus pairs. The current Pascadi/Blomer–Pascadi theorems are fixed-modulus estimates; they do not themselves average this product-modulus family.

Prime support modifies only logarithmic norms, not this power-scale family/Cauchy cost. The favorable G167 normalization cross-check gives on the symmetric line

\[
E_{post}(t)=\frac38+\frac{17}{12}t.
\]

At `t=21/40`, this is

\[
179/160=1+19/160,
\]

far worse than direct BC. Structurally, the complete-Kloosterman machinery attaches too late: the destructive Cauchy step has already spent more power than current fixed-modulus Kloosterman savings can recover.

## Exact arithmetic at `t=21/40`

Checked with rational arithmetic:

- `BC1 = 813/800 = 1 + 13/800`.
- `BC2 = 63/64`.
- `FKM restored = 329/320 = 1 + 9/320`.
- `post-Cauchy benchmark = 179/160 = 1 + 19/160`.
- Raw trivial full-family saving needed: `2t-1=1/20`.
- Additional fixed-power saving needed **beyond BC**: `N^{-13/800-eps}`.
- In `P=N^t` units, this is `P^{-13/420-eps}`.

## Weakest genuinely new theorem near `t=21/40`

### Reciprocal formulation

Put `P=N^{21/40}`, `B=N^{19/40}`, `H=P/B=N^{1/20}`. A sufficient weak signed theorem is a full-family estimate

\[
\sum_{p\sim P\atop p\text{ prime},\ p\nmid N}
\sum_{q\sim P\atop q\text{ prime}}
\sum_{0<|h|\lesssim H}
\nu_{p,q,h}e_p(Nh\bar q)
\ll \frac{P^2}{(\log N)^C}
\]

for enough fixed `C`, uniformly for the smooth fixed-target weights generated by the Goldbach Poisson transform.

The trivial left side is about `H P^2/log^2 P`, so this asks for roughly one full factor `H=N^{1/20}` of cancellation plus logarithms across the **combined** `(p,q,h)` family. Both prime families must be inside the theorem; fixed-`p` bounds plus triangle summation do not suffice.

### Product-progression formulation

Equivalently, one may prove signed distribution for

\[
q\asymp N^{21/40}\text{ prime},\qquad d\asymp N^{19/40},\qquad qd\equiv N\pmod p,
\qquad p\asymp N^{21/40}\text{ prime},
\]

with the smooth weight also enforcing `b=(N-qd)/p\asymp N^{19/40}`, and with the principal term subtracted. The theorem must average prime moduli **above square root** and the `q`-prime family internally; it must not require a Maynard-style factorization of `p`.

A signed theorem is weaker than an L1 Elliott–Halberstam-type statement and is enough for this packet.

### Minimal BC-plus quantitative target

Since BC already reaches exponent `813/800`, the smallest robust fixed-power upgrade near `21/40` is

\[
\boxed{N^{-13/800-\varepsilon}}
\]

on the binding BC-normalized term, equivalently

\[
\boxed{P^{-13/420-\varepsilon}}.
\]

Exactly `N^{-13/800}` plus enough logarithmic saving would also cross the target, but the strict epsilon formulation is the clean theorem target.

## Physical versus centered conclusion

The missing centered-discrepancy theorem is not evidence that the physical prime–prime packet should be small. Its principal term is main-sized and Route093 forbids deleting it separately.

Route099 suggests a different possible escape: in a fully certified one-sided **physical** decomposition, the prime–prime packet has `mu(p)mu(q)=+1` and positive `log b G_N(d)` for `d>1`, so it could be discarded in a lower bound. But Route099 is currently a candidate architecture; until exact global main allocation is proved, G207 does not use positivity as a closure.

## Hostile verdict

**BLOCKED / NO CURRENT-THEOREM CLOSURE OF THE FULL PRIME–PRIME CELL.**

Prime density and Brun/Selberg sieve only change logarithms and miss the physical log weights. FKM fails after restoring the second prime family. Maynard's `9/17` corridor requires factorable moduli and misses prime moduli. BC remains closest but stops at `17/33`. Wright collapses to BC for the only uniform prime-modulus choice `R=1`. Post-Cauchy complete-Kloosterman machinery attaches after a destructive family/Cauchy normalization and is much weaker.

At `t=21/40`, the sharpest present-theorem deficit isolated here is the BC first-term excess `13/800`.
