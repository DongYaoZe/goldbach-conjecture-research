# G798 RESULT — Hostile audit of Bado's distribution-transfer proposition

Date: 2026-09-01  
Target: one adversarial sufficiently large fixed even integer `N` throughout.  
Verdict: **REPAIR**.  
Goldbach status: **OPEN**.

## 1. Executive verdict

I independently checked the distribution-transfer mechanism in Idriss Olivier Bado's August-2026 preprint *Restricted almost-prime representations in the binary Goldbach problem* against the primary source of Jared Duker Lichtman's large-modulus estimates and the underlying James Maynard divisor-function proposition.

The central analytic interface is substantially sound:

1. Bado's fixed Goldbach residue `a=N` is legal in the two Lichtman inputs actually needed. Lichtman's Proposition 5.2 is uniform for `0<|a|<x^{1+epsilon}`, and the divisor-function Proposition 3.2 has a supremum over nonzero residues. Since Bado works after discarding `rq<N/(log N)^K`, the local analytic scale `x~rq` satisfies `N<x^{1+epsilon}` for every fixed theorem epsilon once `N` is large.
2. The exponent algebra in the ordinary transfer and in the anatomy-dependent one-Buchstab transfer checks out exactly. Substituting `theta=7/32` into Lichtman's four factor-range inequalities gives Bado's
   \[
   \vartheta(s)=\min\left\{\frac{1+s}{2},\frac{32-34s}{39},\frac{57}{64}-\frac{3s}{2}\right\}.
   \]
   There is no hidden fixed-`N` loss here.
3. The double Heath-Brown decomposition has the right purpose and, on Bado's stated compact ranges, supplies either a legal Type-II short factor or exactly one large factor from each prime expansion, after which Lichtman's Proposition 3.2 applies with a large power margin.
4. Physical Möbius signs remain inside the exact Heath-Brown identities until the corresponding discrepancy box is estimated. I found no instance in this transfer where a sign is erased by positivity or absolute values and then later reused as if it were still available.

However, the transfer is **not PASS as written**. I found three real proof-writing gaps plus one source-citation mismatch:

- the moving-cutoff freezing lemma invokes an upper-sieve estimate without establishing the required distribution for the newly conditioned sequence;
- the proof says moduli sharing a factor with `N` may simply be discarded because the congruence has no solutions, which is false for the full discrepancy expression because its expected term need not vanish;
- Appendix A's generic removal of prime powers suppresses the outer modulus sum and is false for a merely bounded abstract kernel;
- the truncation of the long divisor-bounded Heath-Brown coefficient is attributed to Lichtman's Lemma 4.3, whereas that lemma only preserves Siegel-Walfisz after truncating the short coefficient. The actual tail argument occurs at the start of Lichtman's proof of his well-factorable Type-II proposition and uses his divisor-function lemma.

All four defects admit local repairs with **no exponent loss**. In particular, moving-cutoff freezing can be repaired by a completely elementary counting argument, so there is no circular dependence on the very enhanced distribution statement being proved.

Therefore the distribution-transfer proposition deserves the project status **REPAIR**, not FAIL. After the repairs below, Bado's stated transfer range
\[
\frac{21}{50}<\rho<\frac12,
\qquad
\max\{1/9,\,1-2\rho\}+\eta<s<\frac{19}{96}-\eta
\]
for fixed positive margin `eta` is rigorously supportable, with remaining lower-sieve level
\[
D_\ell\le N^{\vartheta(s)-s-\eta}
\]
and total modulus level
\[
\ell D_\ell\le N^{\vartheta(s)-\eta}.
\]
This fully contains the distribution ranges used by the advertised rational exponent `a=221/125=1.768`.

This audit is only of the distribution transfer. It does **not** independently certify Bado's singular-series normalization, Buchstab coefficient integration, or the exact numerical inequality producing `1.768`; those are separate Wave34 tasks. Thus G798 alone does not promote the Bado theorem from candidate status.

---

## 2. Primary sources and current status

### 2.1 Bado preprint

Primary source read in full:

- Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, author-uploaded preprint, ResearchGate, August 2026, DOI `10.13140/RG.2.2.17384.64003`.
- ResearchGate publication page: `https://www.researchgate.net/publication/412685441_Restricted_almost-prime_representations_in_the_binary_Goldbach_problem`.

As of 2026-09-01 the discoverable source still labels this an August-2026 preprint / early-stage work; I found no journal publication, correction, or withdrawal replacing it. It must therefore remain an unrefereed candidate source.

### 2.2 Lichtman

Primary source read directly from the author TeX archived in this workspace:

- Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.
- Local archive: `literature/lichtman_2309.08522_source.tar`.
- SHA-256: `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.
- Main TeX in archive: `primesAPGold2.tex`.

The arXiv record remains the active primary record found in the status check. No correction or withdrawal affecting the statements used here was found.

The exact primary interfaces audited were:

- definition of the Siegel-Walfisz condition, TeX lines about 447--454;
- Proposition 3.2, “Divisor function in progressions,” about lines 516--529;
- Heath-Brown identity and its use in the prime decomposition, about lines 552--613;
- Lemma 4.3 preserving Siegel-Walfisz under divisor-value truncation, about lines 693--702;
- Proposition 5.2, “Well-factorable estimate for convolutions,” about lines 1176--1194;
- the divisor-tail reduction to 1-bounded sequences in the proof, about lines 1273--1279;
- the factorization function `vartheta_alpha(t)` and linear-sieve support factorization, about lines 1346--1394 and 1627--1630.

### 2.3 Maynard input behind Lichtman Proposition 3.2

Primary accepted/published source checked:

- James Maynard, *Primes in Arithmetic Progressions to Large Moduli II: Well-Factorable Estimates*, *Memoirs of the American Mathematical Society* 306 (2025), no. 1543, DOI `10.1090/memo/1543`.

A primary text copy already cached in the project is

`outputs/G38/maynard_2006.07088.txt`, SHA-256
`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

Its Proposition 5.2 is the divisor-function-in-progressions estimate quoted by Lichtman: if `N1,N2>=x^(3 epsilon)`, `N1 N2 M~x`, then one has the required average discrepancy for
\[
Q\le (x/M)^{2/3-3\epsilon},
\]
including the version with a `log n1` factor. Maynard's work is now published; there is no status problem at this layer.

### 2.4 Runbo Li benchmark

The transfer ultimately feeds Bado's comparison with
\[
D_{1,2}(N)\ge 1.9728\,C(N)\frac{N}{(\log N)^2}.
\]
The source status has improved relative to Bado's bibliography:

- Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, *Mathematical Reports* 28(78) (2026), nos. 1--2, 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

The journal/author copies state the same fixed-`N` lower bound, and current bibliographic indexing labels the article peer reviewed. G798 uses only the theorem statement as the downstream benchmark; it does not re-audit Li's entire sieve proof.

---

## 3. Exact Lichtman interfaces

Let the local scale be `x~rq`, so after Bado's preliminary deletion
\[
x\ge \frac{N}{(\log N)^K},\qquad x\le N.
\]
For every fixed `epsilon>0`, this implies
\[
N<x^{1+\epsilon}
\]
for all sufficiently large `N`. This elementary scale comparison is the key fixed-target fact.

### 3.1 Lichtman Proposition 5.2

In the primary TeX, if `UV~x`, the short coefficient `alpha_u` is 1-bounded, Siegel-Walfisz, and supported on `P^-(u)>=z0`, and if the three modulus blocks have sizes `Q1,Q2,Q3`, then the signed outer convolution discrepancy is negligible provided
\[
Q_1<Ux^{-\epsilon},
\tag{L1}
\]
\[
U^2Q_2Q_3^2<x^{1-8\epsilon},
\tag{L2}
\]
\[
|a|^\theta UQ_1Q_2^5Q_3^2<x^{2-15\epsilon},
\tag{L3}
\]
\[
(UQ_3/Q_2)^{2\theta}UQ_1Q_2^5Q_3^2<x^{2-15\epsilon}.
\tag{L4}
\]
The statement contains
\[
\sup_{0<|a|<x^{1+\epsilon}},
\]
so setting `a=N` is legitimate after the preceding scale comparison. This is stronger than a theorem with an implied constant depending on a residue fixed independently of `x`.

The modulus coefficients are required to be supported on `(q_i,a)=1`. That support condition must be respected; Section 7 below repairs Bado's wording at this point.

### 3.2 Lichtman Proposition 3.2

For `U1,U2>=x^(3 epsilon)`, `U1 U2 M~x`, and
\[
Q\le (x/M)^{2/3-3\epsilon},
\tag{L5}
\]
Lichtman bounds the sum over `q~Q,(q,a)=1` of the **absolute value** of the corresponding divisor-function discrepancy, uniformly over `a!=0`. The same holds with a `log u1` factor.

Two features are decisive for Bado:

- no `|a|<=x^c` obstruction appears here; the residue is uniformly nonzero;
- the absolute value around each modulus discrepancy allows the signed lower-sieve coefficients to be dominated at this fallback stage without reusing their sign.

### 3.3 Modified linear-sieve weights

Lichtman's primary source explicitly says that Iwaniec's modified upper/lower linear-sieve weights have the same sieve bounds as the standard weights and are well-factorable. The paper then shows that their support is contained in the well-factorable support to which its modulus-factorization machinery applies. Thus Bado is entitled to factor a fixed modified lower-sieve weight after the Buchstab cutoff has been frozen.

---

## 4. Ordinary prime-prime transfer: independent exponent check

Bado's ordinary transfer treats a dyadic prime-pair box
\[
r\asymp x^\rho,\qquad q\asymp x^{1-\rho},
\qquad \rho<1/2,
\]
and seeks distribution of `rq` in the fixed residue `N (mod d)`.

The short variable is `U=x^rho`. Bado factors a well-factorable modulus at total level essentially `x^(1-rho)` by taking, up to explicit small epsilon losses,
\[
Q_1=x^{\rho-2\eta},\qquad
Q_2=x^{1-2\rho-10\eta},\qquad
Q_3=1.
\]
Substitution into Lichtman Proposition 5.2 gives:

- `(L1)` by construction;
- `(L2)` with exponent `2rho+(1-2rho)=1`, and the inserted eta margin gives the required strict inequality;
- `(L3)` has principal exponent
  \[
  \theta+\rho+(\rho)+(5-10\rho)
  =\theta+5-8\rho,
  \]
  hence requires
  \[
  \rho>\frac{3+\theta}{8}.
  \]
  With `theta=7/32`, this is
  \[
  \rho>\frac{103}{256}=0.40234375;
  \]
- `(L4)` gives the weaker threshold
  \[
  \rho>\frac{3-2\theta}{8-6\theta}=\frac{41}{107}\approx0.38318.
  \]

Therefore the primary source supports the ordinary transfer uniformly for every compact subinterval
\[
\boxed{\frac{103}{256}<\rho<\frac12}
\]
with total modulus level `x^(1-rho-eta)` for an arbitrarily small fixed positive margin `eta`.

For Bado's theorem exponent `a=221/125`, the bad interval begins at
\[
\tau(a)=\frac{a-1}{a}=\frac{96}{221}=0.434389\ldots,
\]
which is above `103/256` by the exact margin
\[
\frac{1813}{56576}=0.032045\ldots.
\]
So there is no endpoint squeeze in the ordinary transfer.

---

## 5. Anatomy-dependent transfer: exact derivation of `vartheta(s)`

In the favorable Buchstab layer, let the exposed largest sieve prime satisfy
\[
\ell\asymp x^s.
\]
After freezing the moving cutoff, Bado retains a fixed modified lower linear-sieve weight on `d` and seeks total modulus `ell*d` up to `x^vartheta`.

In a Type-II Heath-Brown box, isolate a short factor
\[
u\asymp x^\nu,\qquad \epsilon\le \nu\le 1/3-\epsilon.
\]
Factor the remaining well-factorable lower-sieve level into two blocks and map Lichtman's Proposition 5.2 as
\[
Q_1\asymp x^{\nu-2\epsilon},
\qquad
Q_2\asymp \ell\asymp x^s,
\qquad
Q_3\asymp x^{\vartheta-s-\nu+2\epsilon}.
\]
Ignoring only the deliberately reserved epsilon slack, the four conditions become:

### Condition `(L1)`

`Q1<Ux^-epsilon` holds by the chosen `-2 epsilon` reserve.

### Condition `(L2)`

The exponent of `U^2 Q2 Q3^2` is
\[
2\nu+s+2(\vartheta-s-\nu)=2\vartheta-s.
\]
Thus
\[
2\vartheta-s<1,
\qquad\text{i.e.}\qquad
\vartheta<\frac{1+s}{2}.
\tag{T1}
\]

### Condition `(L3)`

Because the residue is the Goldbach target and `N=x^{1+o(1)}`, the worst legal large-residue contribution is `|a|^theta=x^{theta+o(1)}`. The remaining exponent is
\[
\nu+(\nu)+5s+2(\vartheta-s-\nu)=2\vartheta+3s.
\]
Hence
\[
\theta+2\vartheta+3s<2,
\]
so
\[
\vartheta<1-\frac{\theta}{2}-\frac{3s}{2}.
\]
With `theta=7/32`,
\[
\vartheta<\frac{57}{64}-\frac{3s}{2}.
\tag{T2}
\]

### Condition `(L4)`

The ratio in the spectral factor has exponent
\[
\nu+(\vartheta-s-\nu)-s=\vartheta-2s.
\]
Therefore the total principal exponent is
\[
2\theta(\vartheta-2s)+2\vartheta+3s.
\]
The condition that this be `<2` rearranges to
\[
(1+\theta)\vartheta
<1-\left(\frac32-2\theta\right)s.
\]
For `theta=7/32`,
\[
\vartheta<\frac{32-34s}{39}.
\tag{T3}
\]

Combining `(T1)`--`(T3)` gives exactly
\[
\boxed{
\vartheta(s)=
\min\left\{
\frac{1+s}{2},
\frac{32-34s}{39},
\frac{57}{64}-\frac{3s}{2}
\right\}.}
\]

This is not merely numerically compatible with Lichtman: it is the literal specialization of Lichtman's primary factorization function `vartheta_alpha(t)` at `alpha=1`, `theta=7/32`.

Hence the main exponent formula in Bado's transfer **passes** hostile re-derivation.

---

## 6. Double Heath-Brown fallback and Proposition 3.2

Bado expands both `Lambda(r)` and `Lambda(q)` with the `k=3` Heath-Brown identity and dyadically boxes all factors.

On his stated range
\[
\rho>21/50,\qquad 1-\rho<29/50,
\]
choose the Heath-Brown separation margin much smaller than the distance to the relevant endpoints. If no factor lies in the Type-II window `[x^epsilon,x^(1/3-epsilon)]`, then each of the two prime expansions must contain a factor larger than `x^(1/3-epsilon)`. Since each of `r` and `q` has exponent strictly below `2/3` by a fixed margin, neither expansion can contain two such large factors. Thus there are exactly two large variables overall, one from the `r` expansion and one from the `q` expansion; all remaining variables have total product
\[
M\le x^{O(\epsilon)}.
\]

Apply Lichtman Proposition 3.2 to those two large variables. The available modulus range is
\[
Q\le (x/M)^{2/3-3\epsilon}=x^{2/3-O(\epsilon)}.
\]
Bado only asks for total modulus up to `x^(vartheta(s)-c epsilon)`, and
\[
\vartheta(s)\le \frac{153}{256}.
\]
The raw exponent gap is
\[
\frac23-\frac{153}{256}
=\frac{53}{768}
=0.0690104\ldots,
\]
so there is abundant room for all finite Heath-Brown/dyadic logarithmic losses and the `M=x^{O(epsilon)}` factor.

The proposition already permits a `log` on one of the two large variables. Other logarithmic factors are absorbed by partial summation or the fixed number of dyadic pieces.

This fallback is therefore source-compatible and fixed-`N` compatible.

---

## 7. Repair 1: preserve `(ell d,N)=1` from the sieve support

### Defect

At one point Bado says, in effect, that if `(ell d,N)>1` then the congruence `rq=N (mod ell d)` has no solutions and such moduli may be discarded before invoking Lichtman.

That sentence is not a valid argument for a discrepancy
\[
\mathbf 1_{rq\equiv N\pmod m}
-\frac{\mathbf 1_{(rq,m)=1}}{\varphi(m)}.
\]
Even if the congruence term vanishes, the expected term need not vanish. One cannot delete it merely by inspecting the first indicator.

### Repair

The actual Goldbach sieve is defined with
\[
P_N(z)=\prod_{p<z,\ p\nmid N}p.
\]
Therefore every linear-sieve modulus `d|P_N(z)` satisfies `(d,N)=1`. The Buchstab primes must likewise be carried with `ell\nmid N`; this is also the natural form of Buchstab applied to `P_N`.

So the proof should never generate the offending moduli. State the support as
\[
(d,N)=1,\qquad (\ell,N)=1
\]
from the moment the lower-sieve weight is introduced, and preserve it through well-factorable convolution.

Then each `Q_i` coefficient in Lichtman Proposition 5.2 is supported on `(q_i,N)=1`, exactly as the theorem requires. In Proposition 3.2 the modulus sum likewise lies in `(m,N)=1`.

**Cost:** none. This is a support-bookkeeping repair, not an exponent change.

---

## 8. Repair 2: moving-cutoff freezing without circular distribution input

### Defect

For `ell` in a short multiplicative interval
\[
Y<\ell\le Y(1+\eta),
\qquad \eta=(\log N)^{-B},
\]
Bado freezes the inner Buchstab cutoff from `ell` to `Y`. Buchstab gives the nonnegative difference
\[
S(\mathcal A_\ell,Y)-S(\mathcal A_\ell,\ell)
=
\sum_{Y\le p<\ell}S(\mathcal A_{\ell p},p).
\tag{F1}
\]
The preprint then invokes an upper linear-sieve estimate for `S(A_{ell p},p)` without separately establishing the distribution hypotheses for this doubly conditioned sequence. As written, this leaves a circular-looking gap immediately before the enhanced distribution theorem is proved.

### Elementary repair

No linear-sieve theorem is needed.

Drop the remaining sifting condition in `(F1)` by positivity:
\[
S(\mathcal A_{\ell p},p)\le \#\mathcal A_{\ell p}.
\]
The underlying objects in a fixed dyadic prime-pair box have product `n=rq` in an interval of length `O(N)` and satisfy
\[
n\equiv N\pmod{\ell p}.
\]
For a fixed product `n` and a fixed ordered dyadic range for `r<=q`, there is at most one relevant prime factorization. Consequently the number of possible products in one residue class gives the elementary bound
\[
\#\mathcal A_{\ell p}
\ll \frac{N}{\ell p}+1.
\tag{F2}
\]
No equidistribution is being assumed in `(F2)`.

Because `ell,p~Y`, and because there are at most `O(eta Y)` integers (hence primes) in the short interval, one packet contributes
\[
\sum_{\ell}\sum_{Y\le p<\ell}
\left(\frac{N}{\ell p}+1\right)
\ll \eta^2N+\eta^2Y^2.
\tag{F3}
\]
A fixed dyadic `ell` range is covered by `O(eta^{-1})` such packets, so the total freezing error is
\[
\ll \eta N+\eta Y^2.
\tag{F4}
\]
In Bado's useful range
\[
Y\le N^{19/96+o(1)},
\]
we have
\[
Y^2\le N^{19/48+o(1)}=o\left(\frac{N}{(\log N)^A}\right)
\]
for every fixed `A`. Taking `B` sufficiently large in `eta=(log N)^(-B)` gives
\[
\eta N
\ll \frac{N}{(\log N)^{A}}
\]
for any prescribed fixed `A` after adjusting `B`.

Thus the cutoff can be frozen with arbitrary logarithmic saving, **using only positivity and counting integers in one residue class**.

**Cost:** none in `rho`, `s`, or the distribution exponent.  
**Logical benefit:** the repair removes the only circular-looking step in the cutoff-freezing argument.

---

## 9. Repair 3: divisor-bounded long Heath-Brown coefficient

### Defect

Lichtman's Proposition 5.2 is stated for 1-bounded `alpha` and `beta`, whereas after grouping Heath-Brown variables Bado's long coefficient is only divisor-bounded. The preprint cites Lichtman's Lemma 4.3 for the truncation.

The citation is inaccurate. Lichtman's Lemma 4.3 says that if a rough coefficient `alpha_n` already satisfies Siegel-Walfisz, then restricting it to `tau(n)<=log^C x` preserves Siegel-Walfisz. It does not by itself prove that the large values of the other coefficient `beta_m` are negligible.

### Repair

Lichtman's own primary proof supplies exactly the missing step. At the start of the proof of the well-factorable Type-II proposition, he uses his divisor-function bound to discard the set where
\[
\max(|\alpha_n|,|\beta_m|)>(\log x)^C,
\]
with an arbitrary logarithmic saving when `C` is chosen large. He then divides by the resulting `log` powers and invokes Lemma 4.3 only to ensure the truncated short `alpha` remains Siegel-Walfisz.

The same two-line reduction applies to each Bado dyadic Heath-Brown box. The short coefficient is either `1` or `mu` multiplied by the inherited rough-support indicator; it is divisor-bounded and has the required Siegel-Walfisz property. The long grouped coefficient is divisor-bounded. After tail deletion and normalization both are 1-bounded.

So the correct citation chain is:

1. Lichtman divisor-function lemma / the tail argument at the beginning of the proof of his well-factorable Type-II proposition;
2. Lichtman Lemma 4.3 only for preservation of Siegel-Walfisz on the truncated short coefficient;
3. Lichtman Proposition 5.2 for the normalized 1-bounded box.

**Cost:** only arbitrarily large fixed powers of `log x`, already absorbed in the theorem's `A` parameter; no exponent loss.

---

## 10. Repair 4: prime powers in Appendix A

### Defect

Bado converts the von-Mangoldt bilinear estimates obtained after two Heath-Brown expansions back to prime-prime estimates. The generic Appendix-A wording treats a bounded discrepancy kernel and says prime powers cost roughly
\[
O(R^{1/2}Q+RQ^{1/2})
\]
up to logarithms. For a genuinely arbitrary bounded kernel this omits the outer modulus sum and is not correct as stated.

### Repair for the actual arithmetic discrepancy

The kernel used in the proof is not arbitrary. For a fixed pair `(u,v)` the modulus contribution is bounded by
\[
\sum_{d\le D}|\lambda_d|
\left(
\mathbf 1_{d\mid uv-N}
+\frac{1}{\varphi(d)}
\right).
\tag{P1}
\]
Here `|lambda_d|<=1`. The first sum is at most the divisor function of `|uv-N|`, hence `N^{o(1)}`. For the second, the elementary lower bound `phi(d) \gg d/loglog(3d)` gives
\[
\sum_{d\le D}\frac1{\varphi(d)}
\ll (\log D)(\log\log D)=N^{o(1)}.
\tag{P2}
\]
Thus the entire outer-modulus sum for a fixed prime-power pair is `N^{o(1)}`.

The number of prime powers of exponent at least two in a dyadic interval of length `R` is
\[
O(R^{1/2}\log R),
\]
and similarly for `Q`. Consequently the total prime-power error is
\[
\ll
(R^{1/2}Q+RQ^{1/2})N^{o(1)}.
\tag{P3}
\]
On every compact `rho` interval used in Bado, both `R` and `Q` are positive powers of `N`, so `(P3)` is power-saving relative to `RQ/(log N)^A` for every fixed `A`.

The generic Appendix-A lemma should therefore be narrowed to this arithmetic discrepancy (or augmented with a hypothesis controlling the modulus sum). The actual application is repaired.

**Cost:** none in the admissible exponent range.

---

## 11. Rough support and Siegel-Walfisz after Heath-Brown

Lichtman Proposition 5.2 requires the isolated short coefficient to be supported on integers with all prime factors `>z0` and to satisfy Siegel-Walfisz.

This condition is not optional. It is nevertheless compatible with Bado's decomposition for the same reason it is compatible with Lichtman's own proof for primes:

- before expanding `Lambda`, retain the rough condition inherited from the sieve/fundamental-lemma stage;
- after the `k=3` Heath-Brown identity, every factor in the relevant product is likewise restricted to the rough support;
- if the isolated short factor carries coefficient `mu`, the base `mu` sequence satisfies Lichtman's stated Siegel-Walfisz condition, and the rough restriction is handled by the same fundamental-lemma inclusion-exclusion used in Lichtman's prime decomposition;
- divisor-value truncation preserves the condition by Lichtman's Lemma 4.3.

Bado should state this inheritance explicitly in the transfer lemma instead of merely naming the short coefficient `1` or `mu`. With that clarification the hypothesis matches the primary theorem.

This is a documentation repair, not a new analytic assumption.

---

## 12. Epsilon and scale hierarchy

The proof uses several small parameters for different purposes. A safe hierarchy is:

1. first fix compact target ranges in `rho` and `s`, leaving a positive distance from all displayed endpoints;
2. choose the Heath-Brown medium-variable margin `epsilon_HB` much smaller than those distances;
3. choose the Lichtman theorem parameter `epsilon_L` still smaller, after accounting for the finite factorization losses;
4. define `vartheta_* = vartheta(s)-C epsilon_L` with `C` larger than every finite constant appearing in `(L1)`--`(L4)`;
5. choose the moving-cutoff exponent `B` after the desired final logarithmic saving `A` is fixed.

The fixed residue condition is then automatic because
\[
\log_x N=1+O\left(\frac{\log\log N}{\log N}\right)<1+\epsilon_L.
\]

No step requires sending an epsilon to zero after `N`; all constants may be chosen in the conventional fixed order before taking `N` sufficiently large.

For the Proposition 3.2 fallback, the power gap `53/768` between `2/3` and `153/256` is much larger than the accumulated `O(epsilon)` losses. Thus this branch is especially robust.

---

## 13. Sign and one-count chronology

G798 tracked the transfer before any later numerical subtraction.

1. The upper bad-semiprime count is the object being bounded. There is no attempt here to prove a lower bound after replacing it by an absolute value.
2. The favorable Buchstab contribution enters the upper bound with a minus sign because a nonnegative layer is subtracted. The modified lower-sieve weight is used physically to lower-bound that positive Buchstab layer before subtraction.
3. After the cutoff is frozen, the lower-sieve coefficient remains a fixed signed well-factorable coefficient. In Type-II boxes Lichtman Proposition 5.2 accepts signed outer modulus coefficients directly.
4. In the two-large fallback, Proposition 3.2 bounds each modulus discrepancy in absolute value. At that point only an error term is being controlled; the lower-sieve sign is not subsequently resurrected to create a main-term saving.
5. The `mu` signs from the exact Heath-Brown identities remain algebraic coefficients of the individual boxes. Taking absolute values to bound a discrepancy box terminates their role in that error bound.

I found no “erase sign, later reuse sign” cycle in the distribution-transfer component.

---

## 14. Maximal rigorously supported parameter ranges

There are three useful notions of “maximal range,” and they should not be conflated.

### 14.1 Ordinary transfer

The independent source-fit computation proves, with arbitrary fixed margin,
\[
\boxed{
\frac{103}{256}<\rho<\frac12,
\qquad
D\le x^{1-\rho-\eta}.}
\]
This is the maximal threshold obtained from Bado's chosen direct substitution into Lichtman Proposition 5.2: the large-residue condition `(L3)` is the active wall.

### 14.2 Bado's stated one-Buchstab transfer, after repair

Every step needed in the paper is valid on compact subsets of
\[
\boxed{
\frac{21}{50}<\rho<\frac12,
\quad
\max\{1/9,1-2\rho\}<s<\frac{19}{96},
\quad
D_\ell\le x^{\vartheta(s)-s-\eta}.}
\]
Equivalently the combined modulus `ell*d` reaches
\[
\boxed{\ell D_\ell\le x^{\vartheta(s)-\eta}.}
\]
All four repairs above preserve this exact range.

### 14.3 Transfer-only algebraic envelope

If one asks only how far the **same Heath-Brown + Lichtman discrepancy-transfer mechanism** can be pushed, without claiming that Bado's subsequent Buchstab integral remains useful there, the range is larger.

For a compact interval `rho>1/3`, choose the Heath-Brown margin smaller than `rho-1/3`. Then each of the `r` and `q` expansions still has at most one factor above `x^(1/3-epsilon)`, so the same Type-II/two-large dichotomy remains valid.

The Type-II splitting requires the third modulus block to have nonnegative exponent for the worst short factor `nu=1/3`; thus
\[
\vartheta(s)-s>\frac13.
\]
For Bado's `vartheta(s)`, this holds up to
\[
\boxed{s<\frac{107}{480}=0.2229166\ldots.}
\]
Hence the **distribution transfer alone**, after the stated repairs, is supportable on compact subsets of
\[
\boxed{
\frac13<\rho<\frac12,
\qquad
0<s<\frac{107}{480},
\qquad
D_\ell\le x^{\vartheta(s)-s-\eta}.}
\]
This extension is a G798 observation, not a theorem claimed by Bado, and should not be fed into the numerical sieve calculation without separately rechecking all Buchstab geometry.

For the lower linear-sieve contribution to be in the useful nontrivial regime used by Bado, one additionally needs approximately `vartheta(s)>3s`; on the active branch this returns the familiar wall
\[
\boxed{s<19/96.}
\]
If one also retains Bado's lower geometric condition `s>1-2rho`, a nonempty interval below `19/96` begins only at
\[
\rho>\frac{77}{192}=0.4010416\ldots.
\]
Again, this last observation concerns geometric nonemptiness, not a recertification of all downstream coefficient integrals.

---

## 15. Consequences for the claimed exponent `a=221/125`

For
\[
a=\frac{221}{125}=1.768,
\]
the lower bad-semiprime exponent is
\[
\rho_{\min}=\tau(a)=\frac{96}{221}=0.434389\ldots.
\]
Relative to Bado's stated enhanced-transfer wall,
\[
\frac{96}{221}-\frac{21}{50}
=\frac{159}{11050}
=0.014389\ldots>0.
\]
The corresponding largest-prime exponent is
\[
L_{\max}=1-\rho_{\min}=\frac{125}{221}=0.565610\ldots.
\]
Thus the theorem's fixed rational endpoint lies a genuine fixed distance inside the analytic transfer range; no `o(1)` endpoint convention is being used to sneak across `rho=21/50`.

The lower condition in the correction rectangles and the chosen hand-checkable `s` intervals are also separated from `19/96`. Therefore G798 finds **no distribution-transfer obstruction to the paper's advertised `1.768` exponent**.

This is not the same as certifying the numerical inequality `K(221/125)<1.9728`. That calculation, singular-series normalization, and the exact Buchstab main-term coefficient must be accepted only after their dedicated independent audits.

The preprint also records an optimized numerical threshold near `1.7510558`. G798 does not certify that number. It depends on a different downstream numerical optimization and endpoint truncation, whereas the hand theorem at `221/125` is the range audited here.

---

## 16. PASS / REPAIR / FAIL ledger

| Component | Verdict | Reason |
|---|---|---|
| Fixed growing residue `N` in Lichtman Prop. 5.2 | **PASS** | Primary theorem has `sup_{0<|a|<x^(1+eps)}` and `N=x^(1+o(1))`. |
| Fixed residue in Lichtman Prop. 3.2 | **PASS** | Primary theorem has uniform `sup_{a!=0}` with `(q,a)=1`. |
| Ordinary threshold `rho>103/256` | **PASS** | Direct re-substitution reproduces the threshold exactly. |
| Formula for `vartheta(s)` | **PASS** | All three active inequalities reproduce Bado's formula exactly. |
| Two-large fallback / Prop. 3.2 | **PASS** | Structural dichotomy valid on stated compact range; power slack `53/768`. |
| Modified lower-sieve weight factorization | **PASS** | Explicitly supplied by Lichtman's primary source for Iwaniec modified weights. |
| Moving cutoff freezing | **REPAIR** | Preprint's invoked upper sieve is unproved there; elementary `(N/(ell p)+1)` counting repairs it with no loss. |
| Coprimality with fixed target | **REPAIR** | Cannot delete non-coprime discrepancy moduli after the fact; carry `d,ell|P_N` support from outset. |
| Divisor-bounded `beta` truncation | **REPAIR** | Wrong pinpoint citation; actual Lichtman proof contains the required tail reduction. |
| Prime-power removal | **REPAIR** | Generic bounded-kernel statement omits modulus sum; arithmetic discrepancy gives divisor/polylog bound and repairs application. |
| Sign chronology in transfer | **PASS** | No sign is reused after an absolute-value step. |
| Whole Bado `(1+1.768)` theorem | **NOT DECIDED BY G798** | Distribution survives repair, but other independent audits remain required. |

---

## 17. Final conclusion

**G798 verdict: REPAIR.**

The hostile audit did **not** find a fatal mismatch between Bado's fixed-target prime-prime problem and Lichtman's large-modulus theorems. The two decisive source interfaces are genuinely uniform enough for a growing Goldbach residue, and Bado's exponent calculations reproduce Lichtman's hypotheses exactly. The double Heath-Brown mechanism and the Proposition-3.2 fallback also have ample room.

The manuscript nevertheless contains several places where the written proof is too compressed to be accepted verbatim. The most serious is moving-cutoff freezing, but it has a simpler elementary proof than the manuscript gives. The coprimality, coefficient-truncation, and prime-power issues are likewise local and repairable. None requires shrinking the stated `rho,s` range or changing `vartheta(s)`.

Accordingly, after inserting the repairs in Sections 7--10, the maximal **paper-used** rigorously supported range remains
\[
\frac{21}{50}<\rho<\frac12,
\qquad
\max\{1/9,1-2\rho\}<s<\frac{19}{96},
\qquad
\ell D_\ell\le N^{\vartheta(s)-\eta},
\]
with
\[
\vartheta(s)=\min\left\{\frac{1+s}{2},\frac{32-34s}{39},\frac{57}{64}-\frac{3s}{2}\right\}.
\]
The transfer-only machinery admits the larger algebraic envelope `rho>1/3`, `s<107/480` on compact subsets, but that extension is not asserted for Bado's later sieve integral.

For `a=221/125`, the bad interval begins at `rho=96/221>21/50` with a fixed margin, so **G798 finds no transfer obstruction to `(1+1.768)`**. The candidate must still pass the independent normalization, sign, numerical, and end-to-end audits before the project may treat the claimed theorem as verified.

**Binary Goldbach remains OPEN.**
