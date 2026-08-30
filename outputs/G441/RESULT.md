# G441 RESULT — hostile source audit of Irving Lemma 3.1 + Vaughan 9/16 barrier

Date: 2026-08-30  
Durable child: `goldbach-g441-260830`  
Logical session: `s_52e2beefe86a13b4d4ba6ba7`

## Verdict

**PASS, with two scope/wording guardrails.** The narrow theorem interface behind G436's residual-free later-U1 extension survives an independent source-level reconstruction.

For

\[
Q=N^{1/2},\qquad P=N^\beta,\qquad r=1,\qquad \tau=\beta,
\]

Irving's Vaughan machinery gives, on the primitive reciprocal-prime packet and up to the already-certified Route125 subpower restoration factors,

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;P)|
\ll N^{o(1)}
\left(
Q^{5/4}P^{2/3}
+QP^{7/8}
+Q^{3/2}P^{1/3}
+P
+QP^{1/2}
\right).
}
\tag{1}
\]

The first term is binding and is power-saving relative to the physical `N=Q^2` scale exactly when

\[
\boxed{\beta<9/16.}
\]

Therefore the inherited residual-free later-U1 strip

\[
\boxed{11/20<\beta<9/16,\qquad r=1,\quad\tau=\beta}
\]

is source-legal with a fixed power margin. The boundary `beta=9/16` is not included.

The two guardrails are:

1. the smooth-weight claim should be understood only for the already-certified Route125 separated/Mellin/partial-summation class, not arbitrary nonseparable two-variable weights;
2. the sharpness statement is for the precise interface **Irving Lemma 3.1 + Irving's standard symmetric Vaughan architecture `U=V<=P^{1/3}`**. It is not a theorem that every possible asymmetric Vaughan/Heath--Brown decomposition must fail past `9/16`.

Within that precise interface, however, `9/16` is genuinely sharp.

Goldbach remains **OPEN**.

---

## 1. Independence fence and comparison order

The task explicitly required that `outputs/G436/*` not be read before an independent provisional verdict was frozen.

That fence was respected. `outputs/G441/PROVISIONAL.md` was written from the Irving primary source and parent-certified project context only, then made read-only before any G436 artifact was opened.

Frozen provisional SHA-256:

`f6121a78bca96637575888ad701e6e829d947764ed53133ce4b95535891ed10c`

The provisional verdict was already **PASS** with the same `9/16` boundary and the same smooth-weight guardrail. Only afterward were `outputs/G436/RESULT.md` and `TRACE.md` read.

G436 frozen RESULT SHA-256 read after the fence:

`f401eaf330db4bdbf32fd2b52b934515ea53a4b425801b35dcde7c3094c63ca1`.

---

## 2. Primary source ledger

Primary source audited:

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, 29 Jan 2013.

Local primary PDF SHA-256:

`e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.

### Lemma 3.1

Irving Section 3 defines

\[
W_{a,q}=\sum_{l\sim L,m\sim M\atop(lm,q)=1}
\alpha_l\beta_m e_q(a\overline{lm}),
\]

with arbitrary complex coefficients bounded by `1`. For fixed integer `k>=1`, Lemma 3.1 literally assumes

\[
1\le L,M\le Q
\]

and gives

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll_{\varepsilon,k}
Q\left(
Q^{1/(2k)}L^{(2k-1)/(2k)}M^{1/2}
+L^{(2k-1)/(2k)}M
\right)Q^\varepsilon.
}
\tag{2}
\]

The proof visibly uses the shortness of the `l`-variable to extend it to all residues modulo `q`. On the claimed G441/G436 range the length inequalities hold with fixed power margin, so the source condition is literal, not formal extrapolation.

### Lemma 3.4

For Type I, `beta_m=1`, Irving Lemma 3.4 gives

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll_\varepsilon (LM+Q^{3/2}L)Q^\varepsilon.
}
\tag{3}
\]

There is no `L,M<=Q` hypothesis in Lemma 3.4.

### Vaughan section

Irving Section 4 explicitly states:

- replace primes by `Lambda`;
- proper prime powers contribute `O_\varepsilon(P^{1/2+\varepsilon})` per modulus;
- remove the logarithmic prime weight by partial summation at subpower cost;
- use Vaughan with `U=V<=P^{1/3}`;
- the raw decomposition has Type I `L<=U^2` and Type II `U<=L<=P/U`;
- because `U^2<=P/U`, Type-I pieces with `U<=L<=U^2` may be treated as Type II;
- hence it suffices to handle Type I `L<=U` and Type II `U<=L<=P/U`;
- the Vaughan coefficients are divisor-bounded and are absorbed into `Q^varepsilon`;
- the condition `lm~P` may be handled by Fourier/partial summation at harmless cost.

These are exactly the interfaces needed here.

---

## 3. Exact Vaughan geometry for the residual-free atom

Choose the maximal legal symmetric Vaughan cutoff

\[
U=V=P^{1/3}.
\]

Then the source reduces to

\[
\boxed{\text{Type I: } L\le P^{1/3},\quad LM\asymp P,}
\tag{4}
\]

and

\[
\boxed{\text{Type II: } P^{1/3}\le L\le P^{2/3},\quad LM\asymp P.}
\tag{5}
\]

In Type II, both coefficient slots are arbitrary divisor-bounded sequences after the standard normalization, while the phase depends symmetrically on `lm`. Thus exchanging the names of the two variables is legal. Orient the larger factor as `L`. It is enough to cover

\[
\boxed{
P^{1/2}\le L\le P^{2/3},
\qquad
P^{1/3}\le M\le P^{1/2},
\qquad LM\asymp P.
}
\tag{6}
\]

This orientation is not an extra theorem: it is simply the symmetry of Irving's Type-II bilinear form.

---

## 4. Literal `L,M<=Q` source condition

From (6), the largest theorem-facing length is `P^{2/3}`. Irving Lemma 3.1 therefore requires

\[
P^{2/3}\le Q,
\]

equivalently

\[
\boxed{P\le Q^{3/2}.}
\tag{7}
\]

With `Q=N^{1/2}` and `P=N^beta`, this is

\[
\beta\le 3/4.
\]

The entire later-U1 regime under discussion is below `7/12`, so (7) has a large fixed power margin. No hidden source-range failure occurs near `9/16`.

---

## 5. The k=2 specialization

Insert `k=2` in Lemma 3.1:

\[
Q^{5/4}L^{3/4}M^{1/2}
+QL^{3/4}M.
\]

Using `M\asymp P/L`, this is

\[
Q^{5/4}P^{1/2}L^{1/4}
+QP L^{-1/4}.
\]

On the oriented interval (6), the first term increases with `L` and the second decreases. Therefore

\[
\boxed{
T_{II}
\ll N^{o(1)}\left(
Q^{5/4}P^{2/3}
+QP^{7/8}
\right).
}
\tag{8}
\]

Lemma 3.4 gives, from `L<=P^{1/3}`,

\[
\boxed{
T_I\ll N^{o(1)}\left(P+Q^{3/2}P^{1/3}\right).
}
\tag{9}
\]

Prime powers contribute after summing `q~Q`

\[
\boxed{QP^{1/2+o(1)}.}
\tag{10}
\]

Combining (8)--(10) gives (1).

---

## 6. Quantitative exponent ledger

With `Q=N^{1/2}`, `P=N^beta`, the five power exponents in (1) are

\[
E_1=\frac58+\frac{2\beta}{3},
\qquad
E_2=\frac12+\frac{7\beta}{8},
\]

\[
E_3=\frac34+\frac\beta3,
\qquad
E_4=\beta,
\qquad
E_5=\frac12+\frac\beta2.
\]

Their strict saving ranges are

\[
E_1<1\iff \beta<9/16,
\]

\[
E_2<1\iff \beta<4/7,
\]

while `E_3,E_4,E_5<1` throughout the whole later-U1 range `beta<7/12`.

Hence

\[
\boxed{E_1\text{ is uniquely binding at }\beta=9/16.}
\]

At equality, `E_1=1`; Irving supplies `Q^varepsilon`/subpower losses rather than a logarithmic saving. Therefore no `o(N/log N)` conclusion is available on the equality collar.

---

## 7. General-k audit and sharpness

For any fixed integer `k>=1`, substituting `M=P/L` into Lemma 3.1 gives

\[
T_{1,k}=Q^{1+1/(2k)}P^{1/2}L^{1/2-1/(2k)},
\]

\[
T_{2,k}=QP L^{-1/(2k)}.
\]

At the unavoidable worst-imbalance endpoint permitted by the maximal Vaughan choice,

\[
L=P^{2/3},\qquad M=P^{1/3},
\]

these become

\[
\boxed{
T_{1,k}^{\rm end}
=Q^{1+1/(2k)}P^{5/6-1/(3k)},
}
\tag{11}
\]

\[
\boxed{
T_{2,k}^{\rm end}
=QP^{1-1/(3k)}.
}
\tag{12}
\]

The first-term endpoint threshold is

\[
\boxed{
B_1(k)=\frac{3(2k-1)}{2(5k-2)}.
}
\tag{13}
\]

The second-term endpoint threshold is

\[
\boxed{
B_{2,\rm end}(k)=\frac{3k}{2(3k-1)}.
}
\tag{14}
\]

Now:

| k | first-term threshold | second endpoint threshold | conclusion |
|---:|---:|---:|---|
| 1 | `1/2` | `3/4` | worse |
| 2 | `9/16` | `3/5` | **best wall = 9/16** |
| 3 | `15/26` | `9/16` | cannot cross 9/16 |
| 4 | `7/12` | `6/11` | worse |
| >=5 | first improves slowly | second falls below `6/11` | worse |

Thus even at the mandatory endpoint, `k=3` merely reaches the same strict wall through the **other** source term, and every `k>=4` is already worse.

On the full oriented Type-II interval the second term is maximal at `L=P^{1/2}`, not at `P^{2/3}`. Its global threshold is

\[
\boxed{
B_{2,\rm global}(k)=\frac{2k}{4k-1}.
}
\tag{15}
\]

For `k=3`, this is only `6/11`. Therefore the full-block optimization is even more decisive:

\[
\boxed{\text{the globally optimal fixed integer is }k=2.}
\]

The source does not license taking `k=k(N)`: Lemmas 2.3/3.1 fix `k`, and the implied constants depend on `k`.

This proves the requested no-go:

> Within Irving Lemma 3.1 combined with Irving's standard symmetric Vaughan decomposition `U=V<=P^{1/3}`, no integer moment parameter can move the source-legal boundary past `beta=9/16`.

---

## 8. Divisor weights, smooth weights, prime powers, fixed numerator

### Divisor-bounded Vaughan coefficients

**PASS.** Irving explicitly states that the Vaughan coefficients are bounded by divisor functions and that this is absorbed into the `Q^varepsilon` term.

### Smooth weights

**PASS with wording guardrail.** Irving explicitly handles the hyperbolic/dyadic restriction using Fourier/partial summation. The project application needs only the already hostile-certified Route125 separated/Mellin smooth class, for which repeated partial summation/Mellin separation costs `N^{o(1)}`.

This does **not** justify a blanket theorem for arbitrary unspecified nonseparable weights. G436's actual application uses the controlled Route125 class, so no mathematical shrinkage is needed.

### Prime powers

**PASS.** Irving removes proper prime powers with `O(P^{1/2+eps})` per modulus, hence `QP^{1/2+o(1)}` after the q-family restoration. This is far below the target scale throughout the claimed strip.

### Fixed numerator / max over residue

**PASS.** Both Lemma 3.1 and Lemma 3.4 take

\[
\max_{(a,q)=1},
\]

so a literal fixed primitive numerator is more than sufficient, and q-dependent primitive residues after exact numerator descent are also legal.

No averaging over the Goldbach target `N` is introduced. The only theorem average is over `q`.

---

## 9. Exact numerator-descent check after reading G436

G436 additionally proves the nonprimitive material-numerator restoration explicitly. Its argument is correct.

For

\[
d=(K_j,q),\qquad q=dq',\qquad K_j=dK'_j,
\]

one has exactly

\[
e_q(K_j\bar p)=e_{q'}(K'_j\bar p),
\qquad (K'_j,q')=1.
\]

For fixed `d`, `q->q'` is injective. Irving remains source-legal while

\[
P^{2/3}\le Q/d.
\]

When this fails, the trivial descended family bound is

\[
\ll (Q/d)P.
\]

It is already saving relative to `Q^2=N` once

\[
d>P/Q.
\]

The source-good and trivial-good ranges overlap if

\[
\frac{Q}{P^{2/3}}\ge\frac{P}{Q},
\]

i.e.

\[
P^{5/3}\le Q^2,
\]

which is `beta<=3/5`. Since `7/12<3/5`, the whole later-U1 range is covered. Exact divisor-layer multiplicity is only subpower.

So G436's numerator-descent restoration introduces no hidden gap.

---

## 10. Comparison with G436

After the independent provisional was frozen, G436 was read and compared line by line.

| Item | independent G441 | G436 | verdict |
|---|---|---|---|
| Vaughan `U=P^{1/3}` | same | same | PASS |
| Type I `L<=P^{1/3}` | same | same | PASS |
| Type II oriented `P^{1/2}<=L<=P^{2/3}` | same | same | PASS |
| literal `L,M<=Q` | same | same | PASS |
| induced `P<=Q^{3/2}` | same | same | PASS |
| `k=2` term `Q^{5/4}P^{2/3}` | same | same | PASS |
| `k=2` term `QP^{7/8}` | same | same | PASS |
| Type I `P+Q^{3/2}P^{1/3}` | same | same | PASS |
| prime powers `QP^{1/2}` | same | same | PASS |
| binding boundary | `beta<9/16` | `beta<9/16` | PASS |
| equality `beta=9/16` | not closed | not closed | PASS |
| general-k no-go | independently same | same | PASS |
| exact numerator descent | provisional referenced certified descent; post-freeze algebra rechecked | explicit | PASS |
| smooth weights | controlled Route125 class only | applied to controlled smooth dyadic class | PASS / wording guardrail |
| Goldbach | OPEN | OPEN | PASS |

No mathematical contradiction with G436 was found.

---

## 11. Final classification

### PASS

The claimed residual-free later-U1 extension

\[
\boxed{11/20<\beta<9/16,\quad r=1,\quad\tau=\beta}
\]

survives the independent Irving/Vaughan source audit.

### REPAIR — wording only

Two parent-safe phrasings should be retained:

1. say **Route125 separated/Mellin smooth weights**, not arbitrary smooth weights;
2. say **sharp for Irving Lemma 3.1 + Irving's symmetric standard Vaughan architecture**, not sharp for every conceivable prime decomposition.

These repairs do not alter the exponent interval.

### FAIL

No substantive failure was found.

---

## Goldbach

**OPEN.** G441 certifies only this narrow residual-free theorem interface. It does not close `9/16<beta<7/12`, other later-U1 fibers, the whole H5 sector, or the Goldbach conjecture.
