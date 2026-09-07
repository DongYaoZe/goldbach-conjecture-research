# G954 RESULT — 2026 literature raid for the exact I30 quadratic-trace target

Date: 2026-09-01
Logical session: `s_dd3dc780a935bacd48ab8c5c`

## Verdict

\[
\boxed{\textbf{NO CURRENT PRIMARY THEOREM FOUND THAT DIRECTLY CLOSES THE G887/G888 TOP TRACE; TWO SHARP SUCCESSOR TARGETS IDENTIFIED}}
\]

G954 audited current primary sources against the exact frozen G887/G888 endpoint. The audit does **not** produce a proof of the missing fixed power. It does sharpen the literature frontier substantially.

After the frozen G837/G887 weighted-`q` step has recovered the full top `Q^{-1}` resource, the genuinely new analytic target remains the one-count common-`k` quadratic trace

\[
T_{C,\Delta}(W)
 := \sum_h W(h/H)\,\chi_C(h^2-\Delta),
\qquad H\asymp C^{1/2},
\tag{954.1}
\]

on the actual moving repaired composite conductor family, with fixed adversarial Goldbach target `N`. The inherited power ledger asks for a uniform

\[
T_{C,\Delta}(W) \ll H\,C^{-\eta+o(1)}
\qquad\text{for some fixed }\eta>\delta.
\tag{954.2}
\]

On the equal-slope clean subfamily this is exactly the short shifted quadratic-character autocorrelation

\[
\chi_C(h^2-4U^2)=\chi_C(h-2U)\chi_C(h+2U).
\tag{954.3}
\]

The strongest 2025--2026 papers found in the raid have enough *numerical* saving in nearby bilinear problems, but none has the exact input category (fixed `C`, one common `k`, composite/moving conductor, square-root length, pointwise fixed `N`). The obstruction is therefore an operator/interface mismatch, not merely an exponent shortage.

No target averaging is used. No erased physical Möbius/`kappa`/root-number sign is recreated. G954 works downstream of the inherited positive I30 second moment and only audits the still-live common-`k` trace.

## 1. Frozen project input and exact target

The following frozen/hash-valid results were checked at the G954 dependency gate and used positively:

- G837: Hilbert-valued weighted-`q` product-character Bessel theorem;
- G838: clean common-`k` quadratic-discriminant transform and proper-conductor reduction;
- G886: repaired discriminant is fixed on a repaired cell and does not move with the DFI residues `r,r'`;
- G887: exact legal composition of the `Q^{-1}` channel with the downstream common-`k` vector, leaving (954.1) as the top full-conductor wall;
- G888: complete-discriminant Bessel resource theorem and warning that arbitrary moving `h`-weights/fibers prevent automatic transfer.

Their verified RESULT hashes are recorded in Section 8.

The top hostile-certified normalization is

\[
Q=P^{1/2+o(1)},\qquad C=P^{2+o(1)},\qquad H\asymp C^{1/2}=P^{1+o(1)}.
\tag{954.4}
\]

G887 has already restored the full `Q^{-1}=P^{-1/2+o(1)}` resource. The remaining required top gain is exactly

\[
C^{-\delta}=P^{-2\delta+o(1)}.
\tag{954.5}
\]

Thus any direct theorem with fixed `\eta>\delta` in (954.2) closes the residual top trace, while any use of the `q,r` channel a second time would double-count a spent resource.

## 2. Closest current theorem: Blomer--Pascadi 2026

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, submitted 27 July 2026, is the closest current result found.

Its Theorem 1.1 is genuinely strong and genuinely general in the modulus. For arbitrary positive integer `c`, intervals of length at most `N`, arbitrary coefficient sequences `alpha_m,beta_n`, and a unit `a mod c`, it bounds

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\]

by an explicit combination whose critical square-root range `N=c^{1/2}` saves `c^{-1/32}` over the trivial norm scale. The paper explicitly states that the theorem is valid for all moduli and that the new route passes through quadratic character sums.

This is numerically more than the I30 trace needs if one could attach it without structural loss. But the input is a **two-variable bilinear form**. The G887 endpoint is the one-count diagonal/common-`k` object. A black-box embedding of a diagonal coefficient matrix `D=diag(d_k)` into a theorem that only sees rank-one tensors `alpha_m beta_n` costs the project exactly the wrong norm: decomposing `D` into rank-one pieces pays its nuclear norm

\[
\|D\|_{S_1}=\sum_k|d_k|,
\]

instead of the Hilbert/Schatten-2 norm

\[
\|D\|_{S_2}=(\sum_k|d_k|^2)^{1/2}.
\]

For `K\asymp C^{1/2}` common-`k` states, the generic conversion tax is `K^{1/2}\asymp C^{1/4}`. This overwhelms the available `C^{-1/32}` saving. Frozen G838 already identified this rank/nuclear-norm obstruction; the 2026 paper improves the saving but does not change the input category.

**Interface verdict:** extremely relevant technology, but **NO direct attachment** to (954.1).

Current-status audit: arXiv lists the paper as current arXiv:2607.24311; no withdrawal/correction flag was present in the record checked on 2026-09-01.

## 3. Pascadi's non-abelian composite-modulus amplification

Alexandru Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445v2, revised 21 June 2026, is even stronger on favorable composite factorizations. Its current abstract states that in the square-root range the method is nontrivial for all moduli except near-primes and saves

\[
c^{-1/12}
\]

when `c` is a product of two primes of comparable size. The v2 record explicitly says it contains revisions and minor corrections following referees' comments; it is not withdrawn.

This is especially close to G888's balanced semiprime model `C=p_1p_2`, `p_i\asymp P`. Nevertheless the same categorical obstruction remains. The theorem is a dense Type-II/bilinear Kloosterman estimate with two independent coefficient sequences. The physical I30 transform has one common `k` counted once. Passing through a generic rank-one decomposition pays `C^{1/4}` at the balanced top scale, still much larger than the `C^{-1/12}` gain.

**Interface verdict:** the exponent is ample in a neighboring model; **the one-count diagonal-preserving operator theorem is missing**.

## 4. Salié sums and modular square roots: Shparlinski--Xiao 2026

Igor E. Shparlinski and Yixiu Xiao, *Shifted bilinear sums of Salié sums and the distribution of modular square roots of shifted primes*, arXiv:2601.10113v1, submitted 15 January 2026, was read from the current primary HTML.

Their exact starting identity writes a Salié sum modulo a **large prime** `q` in terms of the two square roots of a quadratic congruence. Their Theorem 2.2 proves a nontrivial Type-I estimate for

\[
V_{a,b,\lambda}(\alpha;M,\mathcal N)
\]

under explicit constraints including `M\le q`, `MN\le q^{3/2}`, `M\le N^2`, and the paper develops corresponding Type-II shifted bilinear estimates. Thus this paper confirms that quadratic-root structure can support substantial cancellation at relevant lengths.

It still does not give (954.2):

1. the modulus in the theorem is prime, whereas the hostile I30 conductor is a moving squarefree/composite `C\asymp P^2`;
2. the saving is extracted from genuine Type-I/Type-II variation in `m,n`, not from a single common-`k` diagonal;
3. CRT factorization of `chi_C(h^2-Delta)` into prime factors produces a correlated product of local traces, not two independent bilinear variables to which the theorem may be applied separately.

**Interface verdict:** strong structural evidence for a square-root/Salié route, but **NO composite one-dimensional pointwise theorem** matching G887.

The arXiv record showed only v1 and no withdrawal/correction notice as of 2026-09-01.

## 5. Quadratic large sieve and polynomial-character routes

### 5.1 Zihao Liu: explicit quadratic large sieve

Zihao Liu, *Explicit quadratic large sieve inequality*, arXiv:2505.09637, gives an explicit version of Heath-Brown's quadratic large sieve. This is relevant because G888 proves that a sufficiently transverse **family** of discriminants/characters has ample Bessel resource.

But a quadratic large sieve is intrinsically an average over a family of quadratic characters/discriminants. G887's hostile top obstruction is one fixed physical repaired cell after all earlier averaging/positivity chronology has been respected. There is no legal implication

\[
\text{mean square over many }\chi_d
\quad\Longrightarrow\quad
\text{uniform fixed-}(C,\Delta)\text{ bound (954.2)}.
\]

G888 explains exactly what extra theorem would make such an average useful: bounded fibers/transversality of the *actual* repaired discriminant map together with a common or low-rank `h`-coefficient vector. Those hypotheses are not supplied by the general quadratic large sieve.

**Interface verdict:** useful only after an additional physical transversality theorem; **NO pointwise closure**.

### 5.2 Rena Chu: short characters at homogeneous polynomials

Rena Chu, *Estimates for short character sums evaluated at homogeneous polynomials*, arXiv:2501.12325, proves prime-modulus Burgess-type cancellation for a class of homogeneous polynomial character sums over multidimensional boxes, nontrivial with side lengths as short as `p^{1/4+kappa}`.

This is close in spirit to `chi_C(h^2-Delta)` but not a black-box match:

- the source modulus is prime;
- the theorem exploits a genuine multidimensional box;
- homogenizing `h^2-Delta` to `x^2-Delta y^2` and then restricting `y=1` is a thin slice, not the box controlled by the theorem;
- the I30 conductor is a moving composite/squarefree `C`.

**Interface verdict:** supports a Burgess-polynomial successor program, but **NO theorem presently covering the physical composite one-variable trace**.

## 6. Half-integral weight / spectral route audit

The raid specifically checked whether Salié sums, half-integral-weight Kuznetsov technology or spectral reciprocity has already packaged the required cancellation.

The most informative current negative datum is András Biró, *Local square mean in the hyperbolic circle problem and sums of Salié sums*, arXiv:2604.11205v1, submitted 13 April 2026. Its abstract states that the improved local `L^2` exponent is obtained **conditionally on a twisted Linnik--Selberg-type conjecture for sums of Salié sums**.

This does not prove that the I30 trace is impossible by half-integral-weight methods. It does show that even a closely neighboring 2026 Salié-sum problem still exposes a conjectural twisted-sum input rather than an unconditional universal trace black box.

Older/current half-integral-weight Kloosterman-sum estimates control sums over moduli or spectral families with their own weight/level geometry. G954 found no current theorem that takes the exact fixed repaired composite `C`, fixed-on-cell `Delta`, one common `k`, and square-root interval in (954.1) and returns a uniform fixed power.

**Interface verdict:** no audited half-integral/spectral reciprocity theorem presently closes the G887 endpoint.

Biró's arXiv record was current v1 with no withdrawal notice on 2026-09-01.

## 7. Sharp successor theorem targets

The literature audit leaves two mathematically clean successor targets.

### Successor A — direct composite quadratic-polynomial Burgess theorem

Prove uniformly for the actual odd squarefree/composite repaired I30 conductors `C`, for all physical locally admissible discriminants `Delta`, all smooth `W` of the inherited class, and `H\asymp C^{1/2}`,

\[
\boxed{
\sum_h W((h-h_0)/H)\chi_C(h^2-\Delta)
\ll H C^{-\eta+o(1)}
}
\tag{954.6}
\]

for some fixed `eta>delta`.

On the equal-slope subfamily this becomes the especially concrete short autocorrelation theorem

\[
\boxed{
\sum_h W((h-h_0)/H)
\chi_C(h-2U)\chi_C(h+2U)
\ll H C^{-\eta+o(1)}.
}
\tag{954.7}
\]

No averaging over Goldbach targets is allowed. Averaging over the *physical repaired orbital family* is allowed only if a theorem proves a transfer back to the needed pointwise fixed-`N` energy.

### Successor B — diagonal-preserving Blomer--Pascadi operator theorem

Let `K\asymp C^{1/2}` and let `D=diag(d_k)` encode the physical one-count common-`k` state. Prove a variant of the 2026 bilinear Kloosterman estimate whose norm is controlled at the Hilbert/Schatten-2 scale of `D`, rather than by a rank-one/nuclear decomposition, and which yields

\[
\boxed{
\|\mathcal K_C(D)\|
\ll C^{-\eta+o(1)}\|D\|_{S_2}
}
\tag{954.8}
\]

for a fixed `eta>delta` on the actual repaired packet, or an equivalent one-estimate theorem retaining both repaired spectra and the common `k` until the cancellation is taken.

The significance of Blomer--Pascadi/Pascadi is that the nearby dense bilinear exponents `1/32` and `1/12` demonstrate that a fixed power is analytically available. The missing piece is precisely the **diagonal-preserving norm transfer**.

## 8. Provenance and current-status record

Frozen project inputs checked locally:

```text
ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1  outputs/G837/RESULT.md
8031405dbbefa700a07f460d5320c2698e28ef0d7dfd8dfe114365a7205e09f1  outputs/G838/RESULT.md
b871ee884723054d42eee77839d03057051dd39e31b5e76154f3a50246b629c6  outputs/G886/RESULT.md
09d93ed8515933cb9826eae8d1a12c4f946a781b5318b032c121e8d9f888f181  outputs/G887/RESULT.md
350ee22211aebc0590471b10d0017291595dc75cb6720d8b7c1a17a94066401a  outputs/G888/RESULT.md
```

Primary/current sources read for the audit:

1. Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, Theorem 1.1 and introduction; current record submitted 2026-07-27.
2. Alexandru Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445v2; current revision 2026-06-21, with minor corrections after referees' comments.
3. Igor E. Shparlinski and Yixiu Xiao, *Shifted bilinear sums of Salié sums and the distribution of modular square roots of shifted primes*, arXiv:2601.10113v1, especially identity (1.1), the Type-I/II setup, and Theorem 2.2.
4. Zihao Liu, *Explicit quadratic large sieve inequality*, arXiv:2505.09637.
5. Rena Chu, *Estimates for short character sums evaluated at homogeneous polynomials*, arXiv:2501.12325.
6. András Biró, *Local square mean in the hyperbolic circle problem and sums of Salié sums*, arXiv:2604.11205v1.

No withdrawn source is used positively. The external results above are used only to delimit theorem interfaces and identify successor targets; none is silently imported as a proof of (954.2).

## 9. Claim classification

| Claim | Status |
|---|---|
| G837/G887 legally restore the top `Q^{-1}` channel while retaining the downstream common-`k` vector | frozen proved project input |
| residual hostile top target is a fixed `C^{-delta}` gain on (954.1) | frozen proved exponent ledger |
| Blomer--Pascadi 2026 gives all-modulus square-root-length bilinear Kloosterman saving `c^{-1/32}` | literature / primary source |
| Pascadi v2 gives `c^{-1/12}` saving for balanced semiprime composite moduli in the bilinear model | literature / current primary record |
| these bilinear theorems directly apply to the physical common-`k` diagonal | **NO** |
| generic rank-one conversion loses about `C^{1/4}` at top scale | exact linear-algebra consequence / inherited G838 obstruction |
| Shparlinski--Xiao 2026 directly covers moving composite `C` | **NO; prime-modulus Type-I/II theorem** |
| quadratic large sieve directly implies fixed `(C,Delta)` pointwise cancellation | **NO** |
| Chu's homogeneous prime-modulus box theorem directly implies (954.2) | **NO** |
| current half-integral/spectral theorem closes the exact trace | **NOT FOUND** |
| direct composite polynomial-character theorem (954.6) would close residual top trace if `eta>delta` | exact conditional implication |
| diagonal-preserving Schatten-2 bilinear Kloosterman theorem (954.8) would provide an alternative closure | sharp successor target |
| I30 | **OPEN** |
| binary Goldbach | **OPEN** |

## Bottom line

The 2026 literature has moved very close to the I30 wall. In nearby dense bilinear Kloosterman problems there is now unconditional fixed-power cancellation for arbitrary moduli, including `c^{-1/32}` uniformly and `c^{-1/12}` on balanced semiprimes. But the physical G887 endpoint is not a generic dense bilinear form. It is a one-count common-`k` diagonal that must survive the repaired character/cusp and sign chronology.

Therefore the correct conclusion of the raid is not “the known exponents are too weak.” They are not. It is:

\[
\boxed{
\text{the missing theorem is a composite quadratic-trace / diagonal-preserving operator theorem.}
}
\]

No current audited primary source supplies that exact theorem. Hence

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
