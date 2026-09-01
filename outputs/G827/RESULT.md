# G827 RESULT — averaging Korolev–Changa over the physical short h-interval does not pay H

## Status

**Classification: NO-GO for the tested architecture; proved exponent obstruction from published mean-value inputs.**

G827 tests whether the valid pointwise Korolev–Changa reciprocal-prime saving from G790/G794 can be amplified by averaging over the still-material multiplier `h` before positive restoration. The answer is negative for all of the standard mechanisms explicitly requested in the task:

1. complete orthogonality / Parseval in `h`;
2. the additive large sieve on the physical short interval;
3. the fourth reciprocal-energy moment quoted in the Korolev–Changa paper from Heath-Brown;
4. the higher reciprocal-energy moments quoted there from Bourgain–Garaev;
5. interpolation of any of these moments with the Korolev–Changa pointwise `L^infty` bound.

On the dangerous top divisor `d=r\asymp Q`, the **best of these bounds is still the original pointwise Korolev–Changa estimate summed over the `H` physical values of `h`**. None of the available mean values recovers even an additional positive power beyond that pointwise estimate, let alone the full factor

\[
H=Q^{2\beta-1},\qquad \frac47<\beta<\frac7{12}.
\]

This is an architecture-level no-go only. It does **not** rule out a genuinely new short-interval joint theorem for

\[
\sum_{h\asymp H}\sum_{p\asymp P} a_h b_p e_d(C h\bar p),
\]

a joint `h x p_1 x p_2` theorem, cancellation across the signed divisor shells, or exact mask-aware `h`-Poisson. M2 remains open and binary Goldbach remains open.

---

## 1. Frozen inputs and physical normalization

The immediate inputs were independently hash-checked before use:

- G742 `RESULT.md`: `3ff988ffa98bf1aad33df3ae9681fd67f508c527c6bfdc4e32dcaac5d4b3461e`;
- G790 `RESULT.md`: `4ee11afaf8e32be75be4e90ef379b7c6d5e5e794e209e9534aae6189651ca252`;
- G794 `RESULT.md`: `b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45`.

The balanced M2 strip is

\[
Q=N^{1/2},\qquad
P=Q^\beta,\qquad
H=Q^{2\beta-1},\qquad
P^2=QH,
\qquad \frac47<\beta<\frac7{12}.
\tag{1.1}
\]

Hence

\[
\frac17<2\beta-1<\frac16.
\tag{1.2}
\]

After the exact coherent G790 contraction, one divisor term has the theorem-facing form

\[
F_d(h)
=
\sum_{p\asymp P} b(p)
 e_d(C_d h\bar p),
\qquad (C_d h,d)=1,
\tag{1.3}
\]

where `d|r`, `r=Q^{1-o(1)}`, and all omitted tensor/localizer factors cost only fixed powers of `log N`. The exact G790 divisor coefficient is

\[
\frac1{\phi(r/d)}.
\tag{1.4}
\]

In particular the top divisor `d=r` occurs with coefficient `1`. Therefore any termwise `h`-averaging mechanism intended to replace G794's positive restoration has to control the literal top shell

\[
d=r=Q^{1-o(1)}.
\tag{1.5}
\]

The physical `h` support is a dyadic interval of length `H`, with the inherited masks

\[
(h,s)=1,
\qquad
(h,r)=1
\tag{1.6}
\]

on nonzero character support. These masks are retained below; when a nonnegative moment is upper-bounded, extending from the masked set to all residues is legitimate and can only increase the moment.

---

## 2. Primary-source audit: Korolev–Changa 2020

G827 independently rechecked the official MathNet full text of

> M. A. Korolev and M. E. Changa, *New Estimate for Kloosterman Sums with Primes*, Mat. Zametki 108:1 (2020), 94–101; Mathematical Notes 108:1 (2020), 87–93, DOI 10.4213/mzm12693 / 10.1134/S0001434620070081.

Theorem 1 considers

\[
T_q(X)=\sum_{n\le X\atop(n,q)=1}\Lambda(n)e_q(a\bar n),
\qquad (a,q)=1,
\tag{2.1}
\]

for an **arbitrary integer modulus** `q`, with

\[
q^{1/2+\varepsilon}\le X\le q^{3/2},
\tag{2.2}
\]

and gives the printed five-branch power-saving bound

\[
T_q(X)\ll Xq^\delta\Delta.
\tag{2.3}
\]

Its first-branch exponent is

\[
\alpha_K=\frac{29-5\sqrt{33}}8
=0.0346483459\ldots .
\tag{2.4}
\]

With the already audited choice

\[
\varepsilon=\frac1{30},\qquad
\delta=\frac{\alpha_K}{60},
\tag{2.5}
\]

one obtains, uniformly for

\[
d^{17/30}\le P\le d^{3/2},
\]

\[
F_d(h)\ll P d^{-\kappa}L^C,
\qquad
\kappa=\frac{\alpha_K}{20}
=0.001732417295\ldots .
\tag{2.6}
\]

The current MathNet record remains live in 2026 and G827 found no correction, erratum, or withdrawal notice for this article. A separate Changa–Korolev arXiv paper carries a note about corrected typos/small errors, but that is a different work and is not used here.

The physical smooth prime weights are legal by the same Abel-summation interface already hostile-certified in G794. Nothing in the negative conclusion below depends on prime-density logarithms, so powers of `log N` are suppressed.

---

## 3. What “pay H” means

For the top shell, summing (2.6) pointwise over the `H` physical multipliers gives

\[
\sum_{h\asymp H}|F_r(h)|
\ll H P Q^{-\kappa+o(1)}.
\tag{3.1}
\]

The Route125 block has an outer factor `H^{-1}`. G794 showed that a pointwise treatment leaves an extra fixed-power restoration cost `H` compared with the critical joint benchmark.

Thus an `h`-average that genuinely repairs this specific defect must reach, at least at the power level,

\[
\boxed{
\left|\sum_{h\asymp H\atop(h,sr)=1} a_h F_r(h)\right|
\ll P Q^{o(1)}.
}
\tag{3.2}
\]

Equivalently, relative to (3.1), it must recover essentially the whole remaining factor

\[
H Q^{-\kappa}
=
Q^{2\beta-1-\kappa}.
\tag{3.3}
\]

At the two M2 edges this missing exponent is

\[
\begin{array}{c|c}
\beta & 2\beta-1-\kappa\\ \hline
4/7 & 0.1411247255\ldots\\
7/12 & 0.1649342493\ldots
\end{array}
\tag{3.4}
\]

so the required amplification is enormous compared with the `0.0017...` pointwise Korolev–Changa power.

---

## 4. Complete orthogonality / L2: worse than trivial on the top shell

Write, for fixed top-shell data,

\[
F(u)=\sum_{p\asymp P} b_p e_r(Cu\bar p).
\tag{4.1}
\]

Because `r\asymp Q` and `P=Q^\beta` with `\beta<1`, for sufficiently large `Q` we have `2P<r`. Hence distinct primes in the dyadic box give distinct residues `\bar p mod r`.

Complete additive orthogonality is therefore exact:

\[
\sum_{u\bmod r}|F(u)|^2
=
r\sum_{p\asymp P}|b_p|^2.
\tag{4.2}
\]

Let

\[
c_h=a_h 1_{(h,sr)=1}1_{h\asymp H}.
\]

The physical mask is exact inside `c_h`, and `\|c\|_2\ll H^{1/2}L^C`. Cauchy and extension to the complete residue system give

\[
\begin{aligned}
\left|\sum_h c_hF(h)\right|
&\le \|c\|_2
\left(\sum_{h\asymp H\atop(h,sr)=1}|F(h)|^2\right)^{1/2}\\
&\le
H^{1/2}
\left(r\sum_p|b_p|^2\right)^{1/2}L^C.
\end{aligned}
\tag{4.3}
\]

At power level `\sum|b_p|^2\ll P L^C`, so using `r\asymp Q` and `H=P^2/Q`,

\[
(4.3)\ll (H Q P)^{1/2}L^C
=P^{3/2}L^C
=Q^{3\beta/2+o(1)}.
\tag{4.4}
\]

Compare this with the trivial `h` restoration

\[
HP=Q^{3\beta-1}.
\tag{4.5}
\]

The L2 bound is **worse than trivial** by

\[
Q^{1-3\beta/2},
\tag{4.6}
\]

whose exponent runs from `1/7` down to `1/8` across the M2 strip. Relative to the full-`H` target (3.2), it loses

\[
Q^{\beta/2},
\tag{4.7}
\]

namely about `Q^{0.286}`–`Q^{0.292}`.

The additive large sieve gives the same obstruction. For the distinct frequencies `C\bar p/r`,

\[
\sum_{h\in I}|F(h)|^2
\ll (r+H)\sum_p|b_p|^2,
\tag{4.8}
\]

and since `H\ll r`, the conductor term `r` dominates. Thus ordinary large-sieve averaging over the **short** physical interval cannot even match the trivial `h` count.

This is the first decisive no-go.

---

## 5. The fourth reciprocal-energy moment: a close-looking but still negative bound

The Korolev–Changa paper defines `I_2(q;X,X_1)` as the number of solutions of the reciprocal congruence

\[
\bar x_1+\bar x_2\equiv\bar x_3+\bar x_4\pmod q
\tag{5.1}
\]

with `X<x_j\le X_1`, and quotes the Heath-Brown estimate

\[
I_2(q;X,X_1)
\ll
X^2 q^\delta
\left(\frac{X^{3/2}}{\sqrt q}+1\right),
\qquad X_1\le q.
\tag{5.2}
\]

This is a genuine primary-source-visible mean-value input and is stronger than the generic higher-moment lemma when `k=2`.

For the prime subset and bounded smooth prime weights, the weighted additive energy is at most (5.2) up to fixed logarithms. Therefore

\[
\sum_{u\bmod r}|F(u)|^4
\ll
r\,P^2r^\delta
\left(\frac{P^{3/2}}{\sqrt r}+1\right)L^C.
\tag{5.3}
\]

In M2,

\[
\frac{P^{3/2}}{\sqrt r}
=Q^{3\beta/2-1/2+o(1)}\to\infty,
\tag{5.4}
\]

so

\[
\sum_{u\bmod r}|F(u)|^4
\ll
P^{7/2}r^{1/2+\delta}L^C.
\tag{5.5}
\]

Hölder on the fixed physical interval gives

\[
\left|\sum_h c_hF(h)\right|
\ll
H^{3/4}P^{7/8}r^{1/8+\delta/4}L^C.
\tag{5.6}
\]

Substituting `r\asymp Q`, `P=Q^\beta`, `H=Q^{2\beta-1}` gives

\[
(5.6)
\ll
Q^{19\beta/8-5/8+o(1)}.
\tag{5.7}
\]

Against the trivial `HP=Q^{3\beta-1}` this is worse by

\[
\boxed{
Q^{(3-5\beta)/8+o(1)}.
}
\tag{5.8}
\]

Because the entire M2 strip lies below `\beta=3/5`, the exponent is positive throughout:

\[
\frac1{96}
\le
\frac{3-5\beta}{8}
\le
\frac1{56}.
\tag{5.9}
\]

So the fourth moment is a genuine near-miss numerically, but it still does not even beat trivial `h` restoration.

More importantly, relative to the **full-`H` repair target** `P`, (5.6) loses

\[
\boxed{
Q^{(11\beta-5)/8+o(1)},
}
\tag{5.10}
\]

whose exponent ranges from

\[
\frac9{56}=0.160714\ldots
\quad\text{to}\quad
\frac{17}{96}=0.177083\ldots .
\tag{5.11}
\]

Full payment of `H` from this fourth-moment mechanism would require formally

\[
\beta\le\frac5{11},
\tag{5.12}
\]

far outside the M2 range.

---

## 6. Higher reciprocal-energy moments are much worse

Korolev–Changa also quotes the Bourgain–Garaev estimate, for fixed integer `k\ge2`,

\[
I_k(q;X,X_1)
\ll_k
(\log X)^{k^2}X^k
\left(\frac{X^{2k-1}}q+1\right),
\tag{6.1}
\]

where `I_k` counts

\[
\bar x_1+\cdots+\bar x_k
\equiv
\bar x_{k+1}+\cdots+\bar x_{2k}\pmod q.
\tag{6.2}
\]

For `k\ge3` and the top shell `r\asymp Q`,

\[
\frac{P^{2k-1}}r\gg1.
\tag{6.3}
\]

Hence complete orthogonality plus (6.1) yields

\[
\sum_{u\bmod r}|F(u)|^{2k}
\ll_k
P^{3k-1}L^{C_k}.
\tag{6.4}
\]

Hölder on the physical interval then gives

\[
\left|\sum_h c_hF(h)\right|
\ll_k
H^{1-1/(2k)}
P^{(3k-1)/(2k)}L^{C_k}.
\tag{6.5}
\]

Relative to the trivial `HP`, the ratio is

\[
\boxed{
\left(\frac{P^{k-1}}H\right)^{1/(2k)}.
}
\tag{6.6}
\]

For `k=3`, the physical identity `P^2=QH` makes this exactly

\[
Q^{1/6},
\tag{6.7}
\]

already much worse than trivial. For `k\ge4` the power loss is larger. Thus the available higher reciprocal-energy estimates move in the wrong direction.

The special Heath-Brown `k=2` estimate in §5 is the strongest available complete mean-value candidate, and it already fails.

---

## 7. Combining moments with Korolev–Changa L-infinity gives no hidden interpolation gain

One might hope to combine the pointwise saving

\[
\|F\|_\infty\ll P Q^{-\kappa+o(1)}
\tag{7.1}
\]

with a complete `L^2`, `L^4`, or `L^{2k}` moment to control the largest `H` values more efficiently.

For any available `p`-moment, Hölder gives

\[
\sum_{h\in I}|F(h)|
\le
H^{1-1/p}\|F\|_{\ell^p(\mathbf Z/r\mathbf Z)},
\tag{7.2}
\]

while the pointwise theorem gives

\[
\sum_{h\in I}|F(h)|
\le H\|F\|_\infty.
\tag{7.3}
\]

Interpolating between a finite `p` endpoint and `L^\infty` produces a logarithmic exponent that is affine in the interpolation parameter. Therefore it cannot beat the smaller of the two endpoint bounds.

But §§4–6 show that every available finite moment is already worse than the trivial `HP`, whereas (7.3) is `HP Q^{-\kappa}`. Consequently

\[
\boxed{
\text{among the tested bounds, the pointwise Korolev–Changa estimate is already the best one.}
}
\tag{7.4}
\]

There is no hidden moment amplification of the `Q^{-\kappa}` saving.

---

## 8. Why the short physical interval is the structural obstruction

Complete mean values average over all `r\asymp Q` multipliers. The physical interval contains only

\[
H=Q^{2\beta-1}
\]

of them, a fraction

\[
\frac Hr
=
Q^{2\beta-2+o(1)}
=
Q^{-0.857\ldots\text{ to }-0.833\ldots+o(1)}.
\tag{8.1}
\]

A complete average does not certify that this particular fixed short interval is typical. The additive large-sieve conductor term `r` in (4.8) is exactly the quantitative price of that localization.

The physical mask `(h,s)=1` does not change this power ledger:

- keeping it inside `c_h` only decreases every nonnegative complete moment;
- if one expands it exactly as
  \[
  1_{(h,s)=1}=\sum_{c\mid(h,s)}\mu(c),
  \]
  then `s\le L^B` and the divisor expansion costs only `L^{O(1)}` / `Q^{o(1)}`;
- the inherited `(h,r)=1` support can likewise be retained exactly and then enlarged only at the moment-inequality stage.

So the no-go is **not** an artifact of dropping the mask. The missing quantity is a new theorem genuinely local in the short `h` interval.

---

## 9. A tempting source lemma that does not attach

The Korolev–Changa proof also contains bilinear estimates for phases of the form

\[
e_q(a\,\overline{mn}),
\tag{9.1}
\]

with both bilinear variables entering through an inverse product. The physical G827 phase is instead

\[
e_d(C h\bar p).
\tag{9.2}
\]

Putting the physical `h` into the source's `m` variable would invert `h`, producing the wrong phase. Reparameterizing by `m=\bar h (\bmod d)` destroys the short dyadic interval structure that the source lemma assumes for `m`.

Therefore that printed bilinear lemma is **not** a source-legal substitute for a new short-`h` joint theorem.

---

## 10. Exact verdict

For the termwise post-G790 divisor architecture, on the literal top shell `d=r\asymp Q`:

| mechanism over `h` | bound at power level | comparison with `HP` | pays full `H`? |
|---|---:|---:|---:|
| Korolev–Changa pointwise then sum `h` | `HP Q^{-\kappa}` | saves only `Q^{-0.001732...}` | **NO** |
| Parseval / `L^2` | `(HQP)^{1/2}=P^{3/2}` | worse by `Q^{1-3\beta/2}` | **NO** |
| additive large sieve | same conductor-scale obstruction | worse than trivial | **NO** |
| Heath-Brown reciprocal `L^4` | `H^{3/4}P^{7/8}Q^{1/8+o(1)}` | worse by `Q^{(3-5\beta)/8}` | **NO** |
| Bourgain–Garaev `L^{2k}`, `k\ge3` | `H^{1-1/(2k)}P^{(3k-1)/(2k)}` | worse by `(P^{k-1}/H)^{1/(2k)}` | **NO** |
| interpolation with KC `L^infty` | no better than best endpoint | best endpoint is pointwise KC | **NO** |

Therefore

\[
\boxed{
\text{Existing orthogonality / large-sieve / Korolev–Changa mean-value technology over material }h
\text{ does not pay }H.
}
\tag{10.1}
\]

The fourth moment is the only numerically close candidate, but it crosses even the **trivial** threshold only at `\beta=3/5`, outside M2; paying the whole `H` would require `\beta\le5/11`, even farther away.

### What remains genuinely live

This no-go leaves three qualitatively different possibilities:

1. a new **short-interval** theorem exploiting the special reciprocal-prime frequency set beyond complete moments;
2. a genuinely joint `h x p_1 x p_2` / conductor theorem before any positive restoration;
3. exact mask-aware `h`-Poisson or another exact transform that converts the `H` cardinality into arithmetic structure instead of estimating it by a norm.

Cancellation across the signed divisor shells is also not excluded because G827 tested termwise mean-value amplification after the G790 divisor decomposition.

No target averaging over `N` was used. The target remains fixed adversarial even `N` throughout.

\[
\boxed{\textbf{M2 OPEN. Binary Goldbach OPEN.}}
\]

---

## Primary source

M. A. Korolev and M. E. Changa, *New Estimate for Kloosterman Sums with Primes*, Mat. Zametki 108:1 (2020), 94–101; Mathematical Notes 108:1 (2020), 87–93. DOI `10.4213/mzm12693`, English DOI `10.1134/S0001434620070081`. Official MathNet full text inspected 2026-09-01.
