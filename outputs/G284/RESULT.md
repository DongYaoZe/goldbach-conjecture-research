# G284 — Prime blocks and residue/modulus dispersion

## Verdict

**Negative certificate, with a positive reusable block-`L^2` interface and two primary-source theorem near-misses.**

Partitioning the prime variable into blocks does **not by itself** create a genuine Barban--Davenport--Halberstam (BDH) outer average over residue classes or moduli. In the exact selector expansion, for every inherited modulus `q` the prime variable always lies in the single global residue class
\[
p\equiv N\pmod q.
\]
Re-centering each block makes the displayed residue vary, but at exactly the same time translates the coefficient sequence. Thus it is not a residue second moment of one fixed sequence, which is what ordinary BDH/large-sieve orthogonality would require.

There is nevertheless a precise potentially sufficient theorem interface: an averaged **signed short-block second moment** for the fixed-target prime--Möbius sequence. At `q=1`, a near-diagonal second moment would close the atom once the block length is larger than about `(log N)^3`. No audited BDH/spectral theorem checked here supplies that Möbius-weighted block second moment.

This is a no-go only for the claim that *prime blocking itself manufactures the missing AP family*. It does not rule out a future delta/Kuznetsov/Poisson transformation which introduces genuinely new moduli after additional arithmetic decomposition.

Goldbach is not proved.

---

## Averaging source

Write
\[
L=\log N,
\qquad
\mathcal P_R(N)=\sum_q c_R(q)S_q(N),
\qquad
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]
with the Route118 support
\[
q=1
\quad\text{or}\quad
R<q\le Q_A,
\qquad
Q_A=\exp\!\big(O_A((\log\log N)^4)\big)=N^{o(1)}.
\]
Ignoring proper prime powers, whose total weight is `o(N/L)`, write the prime form
\[
S_q^{\rm pr}(N)
=
\sum_{\substack{p<N\\p\equiv N\ (q)}}
(\log p)\mu\!\left(\frac{N-p}{q}\right).
\tag{G284.1}
\]

Take an integer block length `H`, `2\le H\le N/2`, and partition `[2,N)` into consecutive half-open intervals `I_j=[P_j,P_j+H)` (last interval truncated). Put
\[
S_{q,j}(N)
=
\sum_{\substack{p\in I_j\\p\equiv N\ (q)}}
(\log p)\mu\!\left(\frac{N-p}{q}\right).
\tag{G284.2}
\]

The exact families are:

- **block locations:**
  \[
  J=\left\lceil\frac{N-2}{H}\right\rceil\asymp \frac NH;
  \]
- **inherited selector moduli:** at most `1+Q_A=N^{o(1)}` values, independent of `H`;
- **global residues for each fixed `q`: exactly one**, namely `N mod q`;
- **off-diagonal quotient shifts in one block second moment:**
  \[
  1\le |r|\le \left\lfloor\frac{H-1}{q}\right\rfloor.
  \]

If `p=P_j+u`, the congruence in (G284.2) becomes
\[
u\equiv a_j:=N-P_j\pmod q.
\]
For consecutive blocks `P_j=P_0+jH`, the number of distinct displayed local residues is
\[
\min\!\left(J,\frac{q}{(q,H)}\right).
\tag{G284.3}
\]
But the accompanying local sequence is
\[
u\longmapsto
1_{P_j+u\ {m prime}}\log(P_j+u)
\mu\!\left(\frac{N-P_j-u}{q}\right),
\tag{G284.4}
\]
which also depends on `j`. Hence (G284.3) is a **coordinate artifact**, not a BDH residue family for a fixed coefficient sequence. Returning to the global coordinate restores the singleton residue `N mod q`.

So the block partition supplies an interval-location average `j`, and after squaring it supplies a shift average `r`; it supplies **no new modulus average and no genuine global residue average**. The only modulus family remains the Route118 selector `q`-family itself, and Route121 shows that its `q=1` atom is isolated by ordinary `q` localization.

---

## Fixed-N audit

Fix the even target `N` throughout. For one fixed `q`, expand the block second moment
\[
M_{q,H}(N):=\sum_j |S_{q,j}(N)|^2.
\tag{G284.5}
\]
Because two primes in the same `q`-progression differ by a multiple of `q`, one gets the exact identity
\[
\boxed{
\begin{aligned}
M_{q,H}(N)
&=D_{q,H}(N)\\
&\quad+2\sum_{1\le r\le \lfloor(H-1)/q\rfloor}
\sum_j
\sum_{\substack{p,p+qr\in I_j\\
p,p+qr\ {m prime}\\
p\equiv N\ (q)}}
(\log p)(\log(p+qr))\\
&\qquad\qquad\qquad\times
\mu\!\left(\frac{N-p}{q}\right)
\mu\!\left(\frac{N-p}{q}-r\right),
\end{aligned}}
\tag{G284.6}
\]
where
\[
D_{q,H}(N)
=
\sum_{\substack{p<N\\p\equiv N\ (q)}}
(\log p)^2
\mu\!\left(\frac{N-p}{q}\right)^2.
\tag{G284.7}
\]

Thus fixed `N` has not disappeared. It remains in both Möbius factors and in the reflected prime pair. For `q=1`, after `m=N-p`, the off-diagonal is a block-edge-weighted autocorrelation of the **single fixed-target sequence**
\[
f_N(m)=\mu(m)\log(N-m)1_{N-m\ {m prime}}.
\tag{G284.8}
\]
The shift `r` varies, but this is not an independent target average: it is the autocorrelation energy of `f_N` itself.

This pinpoints what would make fixed `N` nonfatal: one needs a theorem controlling the signed average in (G284.6), uniformly for this one fixed `N`. Prime blocking alone does not provide such a theorem.

A useful counterpoint is supplied by Assing--Blomer--Li: spectral/Kuznetsov methods **can** survive a fixed long reflection for special structured coefficients such as `tau(N-p)` or a cusp-form Hecke sequence. Therefore the obstruction is not merely the word “fixed”; it is the Möbius/two-sign coefficient architecture left by Routes111/117/121.

---

## Quantitative ledger

### 1. Target scale

The required error scale is
\[
o(N/L).
\tag{G284.9}
\]
Proper prime powers in replacing `Lambda` by the prime sum cost at most
\[
\sum_{e\ge2}\sum_{p^e<N}\log p
\ll N^{1/2}L^2
=o(N/L),
\tag{G284.10}
\]
so they are harmless here.

### 2. `q=1` block-`L^2` threshold

Let
\[
T_j(N)=S_{1,j}(N),
\qquad
T(N)=\sum_jT_j(N).
\]
Cauchy only across the `J` blocks gives
\[
|T(N)|^2\le J M_{1,H}(N).
\tag{G284.11}
\]
Hence a sufficient and essentially exact block-second-moment target is
\[
\boxed{
M_{1,H}(N)=o\!\left(\frac{NH}{L^2}\right)
}
\tag{G284.12}
\]
(for `J\asymp N/H`).

The diagonal satisfies
\[
D_{1,H}(N)
\le L\sum_{p<N}\log p
\ll NL.
\tag{G284.13}
\]
The last estimate is elementary: the Chebyshev bound `theta(x)\ll x` follows from the central-binomial-coefficient bound on `theta(x)-theta(x/2)` and dyadic summation.

Therefore the diagonal is already below (G284.12) whenever
\[
\boxed{
\frac{H}{L^3}\to\infty.
}
\tag{G284.14}
\]
In particular, a genuinely near-diagonal estimate
\[
M_{1,H}(N)\ll NL^{1+o(1)}
\tag{G284.15}
\]
for any `H\gg L^{3+\varepsilon}` would imply `T(N)=o(N/L)` (indeed with room if the `o(1)` is controlled).

So the diagonal is **not** the decisive barrier. The missing ingredient is signed off-diagonal control in (G284.6).

### 3. Exact loss from taking absolute values/Cauchy too early

If one discards Möbius cancellation inside every block, then
\[
|T_j(N)|^2
\le H\sum_{p\in I_j}(\log p)^2\mu(N-p)^2.
\]
Summing in `j` and using (G284.13),
\[
M_{1,H}(N)\ll HNL.
\tag{G284.16}
\]
Then (G284.11) gives only
\[
\boxed{|T(N)|\ll N\sqrt L,}
\tag{G284.17}
\]
which misses `o(N/L)` by a factor of order `L^{3/2}`. Notice that `H` cancels: **blocking gives no gain after termwise Cauchy**.

This quantifies the mandatory no-absolute-values guardrail. Any successful block method must preserve and estimate the signed off-diagonal correlation, not just count primes or use AP second moments after deleting the Möbius signs.

### 4. Family-size balance for general `q`

For fixed inherited modulus `q`:

- number of blocks: `J\asymp N/H`;
- global residue classes sampled: `1`;
- positive off-diagonal quotient shifts: `floor((H-1)/q)`;
- corresponding prime differences: `q,2q,...,q floor((H-1)/q)`.

Thus dispersion in the block index trades the original sum for a family of short fixed-target shifted correlations. It does **not** trade it for a family of AP residues.

For the selector as a whole, the available modulus family is still only
\[
\{1\}\cup\{R<q\le Q_A:P^+(q)\le R,\ \operatorname{rad}(q)>R\},
\tag{G284.18}
\]
of cardinality at most `1+Q_A=N^{o(1)}`. The block partition does not enlarge (G284.18), and the isolated atom `q=1` has neither a modulus nor residue average to exploit.

---

## Primary-source ledger

### A. Fouvry--Radziwiłł, *Level of distribution of unbalanced convolutions*

- Primary source checked: arXiv:1811.08672; project source `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`, SHA-256 `6206814742ed079d75742556d0a214f3e8db97419aa813d4c0cb4e6acb052cb7`.
- Exact result checked: **Corollary 1.1, PDF p.3** (and its underlying general theorem in the source).
- Averaging variable: moduli `q\sim Q`; the residue parameter `a` is fixed during the `q`-sum.
- Congruence architecture: multiplicative convolution `mn\equiv a (mod q)` with discrepancy from the coprime average.
- Residues: **reduced only**, because `(q,a)=1` is imposed.
- Coefficients: fixed sequences `alpha_m`, `beta_n` with `|alpha_m|,|beta_n|\le tau_k`; `beta` must satisfy a Siegel--Walfisz condition.
- Uniformity: `a` may grow with `x` inside the stated ranges (for example `1\le|a|\le x/12` in branches (i),(ii)); the paper gives explicit support and `Q` ranges, including a level slightly above `x^{1/2}` for a sufficiently short Siegel--Walfisz factor.
- Why it is a near-miss here: G284 has the additive equality
  \[
  p+qm=N,
  \]
  with the Möbius coefficient tied to the quotient `(N-p)/q`. Re-centering a prime block changes the coefficient sequence with the block. There is no fixed pair `(alpha,beta)` whose multiplicative-congruence discrepancy is being averaged over the apparent block residues. At `q=1` there is no modulus family at all.

**Conclusion:** this is a genuine dispersion theorem, but the averaging source and algebraic interface do not match G284.

### B. Assing--Blomer--Li, *Uniform Titchmarsh divisor problems*

- Primary source checked: arXiv:2005.13915; project source `literature/assing_blomer_li_2005.13915.tex`, SHA-256 `5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`.
- Exact result checked: **Theorem 1.1, PDF p.2** and **Theorem 1.3, PDF p.3**.
- Theorem 1.1: for `sigma in {+1,-1}`, long shift `f`, `X+f\asymp X`, and for `sigma=-1` additionally `f>X`, gives an explicit asymptotic for
  \[
  \sum_{Y<n\le X}\Lambda(n)\tau(\sigma n+f)
  \]
  with error `O_A(X(log X)^{-A})`.
- Theorem 1.3: under the same long-shift geometry, for the Hecke eigenvalues `lambda(n)` of a fixed cuspidal newform,
  \[
  \sum_{Y<n\le X}\Lambda(n)\lambda(\sigma n+f)\ll_\phi X^{1-\delta}.
  \]
  Dependence on the conductor is polynomial.
- Fixed vs averaged target: the shift `f` is a fixed parameter in the sum and may be long; the theorem is uniform in the stated range. Thus a fixed reflected target is **not intrinsically incompatible** with spectral methods.
- Coefficient mismatch: the theorem covers `tau`, character-convolution variants, and fixed cusp-form coefficients, not `mu(f-n)` and not a product of two Möbius signs. No step in the stated theorem permits replacing the structured automorphic/divisor coefficient by the G284 Möbius coefficient.

**Conclusion:** this is a useful spectral fixed-target positive example, but not a theorem for the present hard sequence.

No external theorem is used to prove the block identities (G284.3)--(G284.17); those are elementary expansions and inequalities. The two papers above are used only to certify the theorem-interface near-misses.

---

## Reusable statement

### Lemma (prime-block recentering no-go and exact `L^2` interface)

Let `N` be fixed, let `q\ge1`, and partition `[2,N)` into consecutive blocks `I_j` of length `H`. Define `S_{q,j}` by (G284.2). Then:

1. **No new global residue family.** For every block, the global prime congruence is the same class `p\equiv N (mod q)`. Re-centering block `j` produces at most
   \[
   \min(J,q/(q,H))
   \]
   apparent local residues, but the translated coefficient sequence also depends on `j`. Hence these residues cannot be inserted into an ordinary BDH residue second moment for one fixed sequence without an additional theorem controlling that translated family.

2. **Exact second moment.** `M_{q,H}` is given by (G284.6): diagonal plus `floor((H-1)/q)` signed quotient-shift correlations. This is proved by expanding the square and writing `p'-p=qr`.

3. **`q=1` sufficient condition.** For
   \[
   T(N)=\sum_{p<N}(\log p)\mu(N-p),
   \]
   the estimate
   \[
   M_{1,H}(N)=o(NH/L^2)
   \]
   implies `T(N)=o(N/L)`.

4. **Diagonal scale.** `D_{1,H}\ll NL`, so the diagonal alone is harmless for `H/L^3\to\infty`.

5. **Early Cauchy is insufficient.** Replacing the signed block sums by their Cauchy bounds yields only `T(N)\ll N\sqrt L`, independently of `H`, and therefore cannot reach the target.

### No-go corollary

A proposed G284 argument of the form

> “split the prime variable into blocks; the block origins make the residue vary; now apply BDH/spectral averaging over those residues”

is invalid unless it supplies a theorem whose hypotheses explicitly allow the coefficient sequence to translate with the block as in (G284.4). In global coordinates the residue family has cardinality one.

A genuine advance from blocks would instead be either:

- a direct proof of the signed block second moment (G284.12), or
- an additional dispersion/spectral transformation that introduces a real independent modulus/residue family and is proved to handle the Möbius-weighted fixed-target coefficients.

The block partition itself supplies neither.

---

## Goldbach

**OPEN.**

G284 does not close the reflected prime-selector face or the `q=1` two-Möbius obstruction. It gives a reusable quantitative block-`L^2` target and certifies that naive residue variation obtained solely by re-centering prime blocks is not a legitimate BDH averaging source.
