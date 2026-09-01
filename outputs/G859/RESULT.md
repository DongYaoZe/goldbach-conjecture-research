# G859 RESULT — strict-blind beta=4/7 endpoint duplicate with asymmetric Vaughan optimization

Date: 2026-09-01  
Durable child: `goldbach-g859-260901`  
Logical session: `s_83e28ffecd04d778155c7996`

## Verdict

\[
\boxed{\textbf{POSITIVE ENDPOINT DUPLICATE / CONDITIONAL COMPONENT THEOREM}}
\]

Assume the hard-modulus coefficient has first been put into an **independently legal Irving interface**: after the reciprocal kernel is retained, every remaining theorem-facing bilinear coefficient is independent of the running hard modulus, or is transferred by an already-certified Abel/Stieltjes bounded-variation separation with no uncharged fixed logarithm. G859 does not re-prove that interface; it audits the endpoint ledger conditional on it, exactly as assigned.

At
\[
\beta=\frac47,
\qquad L:=\log N,
\]
the prescribed-seven-window equality component survives every visible logarithmic loss. Moreover, optimizing the two Vaughan cutoffs **asymmetrically** gives a slightly stronger ledger than the symmetric comparison result G817:
\[
\boxed{U=L^{12/5},\qquad V=L^{4/5}.}
\tag{859.1}
\]
With these cutoffs,
\[
\boxed{
|\mathcal U^{\rm eq}_{J=7,\beta=4/7}(N)|
\ll N L^{-8/5+o(1)}+N^{1-c}
=o(N/L).
}
\tag{859.2}
\]
Thus the strict margin beyond the physical `N/L` target is `L^{-3/5+o(1)}`.

This is only the deterministic prescribed-window `J=7` endpoint component, conditional on the legal Irving interface. It does not cover `beta>4/7`, unrestricted `Omega(r)=7`, the whole U1 equality problem, or binary Goldbach.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 1. Strict-blind fence and chronology

Before reading any G817 output, G859 independently read the primary Irving and Fouvry–Shparlinski proofs and the frozen pre-endpoint project ledgers, then wrote

`outputs/G859/PROVISIONAL.md`

with SHA-256

`1cbc150eb97d760615328d82b7a4cc2771f0ecf6e289e1e27290c67492d35aec`.

That provisional note correctly identified two points which any endpoint repair had to address:

1. the hard modulus carries the physical von-Mangoldt weight `Lambda(n)`, so the hard-prime density cannot be spent a second time as a free negative logarithm;
2. a black-box Irving `N^epsilon` is unusable at the power-critical line.

The provisional note was deliberately conservative about the weighted Type-II modulus average and therefore stopped at `FAIL-to-certify`, while identifying the actual Vaughan coefficient structure as the only plausible escape. Only after that file existed and was hashed was frozen/hash-valid G817 read for comparison.

The final positive result below is obtained by closing that escape directly from the source proof and then optimizing `U,V`; the asymmetric optimization is not inherited from G817.

---

## 2. Endpoint geometry and fixed inherited logarithms

At `beta=4/7`,
\[
P=N^{4/7},\qquad Q_0=N^{1/2},\qquad H=N^{1/14},
\]
\[
R=H^2=N^{1/7},\qquad G=Q_0/R=N^{5/14},\qquad RG=Q_0.
\tag{859.3}
\]
The critical Type-I power identity is
\[
\boxed{P^{3/2}R=N.}
\tag{859.4}
\]
The deterministic seven-prescribed-window residual has hostile-certified one-count mass
\[
\sum_{r\in\mathcal R_7}|a_r|
\ll R L^{-7+o(1)},
\tag{859.5}
\]
and the complete linear restoration budget is
\[
\boxed{B_{\rm lin,eq}\le3.}
\tag{859.6}
\]
The giant-prime projector is replaced by `Lambda(p)/log p`; the external factor `1/log G` must stay visible through Vaughan's identity.

Proper giant-prime powers and the principal `1/(n-1)` centering mode remain fixed-power smaller and never enter the binding logarithmic optimization.

---

## 3. Primary-source normalization: hard `Lambda(n)`

### 3.1 Type I costs one hard-modulus logarithm

For a prime hard modulus `n~P`, the explicit incomplete reciprocal completion has oscillatory remainder `n^{1/2} log n`. Restoring the physical hard weight gives
\[
\sum_{n\sim P\atop n\ {m prime}}
\Lambda(n)n^{1/2}\log n
\ll P^{3/2}L.
\tag{859.7}
\]
So the Type-I source ledger has a genuine `+1` fixed logarithm relative to `P^{3/2}`. The prime-count `P/L` is already consumed by `Lambda(n)=log n`; it cannot cancel the completion logarithm again.

### 3.2 Type II costs only a half-logarithm, not a full log

Irving's fixed-numerator Type-II proof begins with Cauchy in the running modulus. With the physical prime/von-Mangoldt family, the first Cauchy factor is
\[
\left(\sum_{p\sim P}(\log p)^2\right)^{1/2}
\ll P^{1/2}L^{1/2}.
\tag{859.8}
\]
The second factor is the same unweighted modulus second moment used in Irving's proof. Hence the correct hard-`Lambda(n)` surcharge on the log-critical Type-II branch is
\[
\boxed{+\tfrac12,}
\tag{859.9}
\]
not the provisional `+1`.

This is the decisive source-level correction to the strict-blind provisional ledger.

---

## 4. Two-parameter Vaughan decomposition

Fouvry–Shparlinski's source proof writes Vaughan's identity with two parameters `U,V`; their own averaged theorem uses an unequal pair, so no source condition forces `U=V`. Put
\[
U=L^u,\qquad V=L^v,
\qquad u,v>0.
\tag{859.10}
\]
Since both are polylogarithmic, `UV\ll G^\epsilon` and all source range conditions are automatic for large `N`.

On the physical giant-prime dyadic box, the very short `W1` term is absent. The remaining pieces have the standard source structure:

- `W2`: short factor up to `UV`, coefficient `log s`, long coefficient constant;
- `W3`: short factor up to `V`, long coefficient `log m`;
- `W4`: `Lambda(s)` on the factor above `U`, and a divisor-bounded coefficient on the complementary factor above `V`.

For `W2`, every cell with short factor `s>U` has complementary factor `G/s\gg V` and may be promoted to the Type-II treatment. Thus only `s\le U` is retained as Type I. This is the unequal-parameter analogue of Irving's standard overlap promotion.

---

## 5. Type-I logarithmic exponents

### 5.1 `W2`

The physical projector makes the short coefficient
\[
\frac{\log s}{\log G}=L^{-1+o(1)}
\]
on a polylogarithmic short range. Therefore
\[
\sum_{s\le U}\frac{\log s}{\log G}
\ll U L^{-1+o(1)}.
\]
Using residual `-7`, restoration `+3`, hard Type-I completion `+1`, projector gain `-1`, and the length `U=L^u`, the restored exponent is
\[
\boxed{e_{I,2}(u)=u-4.}
\tag{859.11}
\]

### 5.2 `W3`

Here `s\le V` and the long `log m` is a positive-power logarithm. It cancels the external `1/log G` only to size `L^{0+o(1)}`; there is no extra negative log. Hence
\[
\boxed{e_{I,3}(v)=v-3.}
\tag{859.12}
\]

---

## 6. Type-II logarithmic exponents

Only the lower polylogarithmic collar is critical. If the smaller synthetic factor has size `S`, Irving's second branch contributes the exact power-to-log gain
\[
S^{-1/4}.
\tag{859.13}
\]
The first Irving branch has a fixed positive power margin at `beta=4/7`.

### 6.1 Worst `W4`: the short factor carries `Lambda(s)`

Replay the source proof instead of using `(aP)^epsilon`. For the long divisor-bounded coefficient `|beta_m|\le\tau(m)`, the off-diagonal reciprocal completion contributes, inside the squared Cauchy moment,

- `L^6` from the two fixed second moments `sum tau(m)^2 \ll M L^3`;
- one explicit reciprocal-completion logarithm `L`;
- only `L^{o(1)}` from the prescribed seven-prime residual and polylogarithmic short factor;
- no fixed extra exponent from the numerator gcd factorization on the critical branch, because the resulting divisor weights are absolutely summable.

Thus the source amplitude cost is safely
\[
\boxed{L^{7/2+o(1)}}.
\tag{859.14}
\]
The physical giant-prime projector is still present. On a short dyadic interval `s\asymp S`,
\[
\frac1{\log G}\sum_{s\asymp S}\Lambda(s)
\ll S L^{-1}.
\tag{859.15}
\]
Therefore the restored lower-edge exponent, with `S\ge U=L^u`, is
\[
\boxed{
 e_{II,\Lambda}(u)
 =-7+3+\frac72+\frac12-1-\frac u4
 =-1-\frac u4.
}
\tag{859.16}
\]

### 6.2 Opposite `W4`: the short factor carries the divisor coefficient

Allocate `1/log G` to the long `Lambda` factor, so `Lambda(m)/log G` is bounded on the prime support; proper powers are fixed-power sparse. The constant-long-variable source replay costs at most `L^{3/2+o(1)}` before the hard-modulus half-log. With `S\ge V=L^v`,
\[
\boxed{
 e_{II,\beta}(v)
 \le -7+3+\frac32+\frac12-\frac v4
 =-2-\frac v4.
}
\tag{859.17}
\]
Promoted `W2/W3` Type-II cells are no worse than this branch. Dyadic summation adds only `L^{o(1)}` because the critical branch decreases geometrically as `S^{-1/4}` and the genuine polylog collar has only `O(log log N)` cells.

---

## 7. Exact `U,V` optimization

The four potentially binding fixed-log exponents are
\[
F(u,v)=\max\left\{
 u-4,
 v-3,
 -1-\frac u4,
 -2-\frac v4
\right\}.
\tag{859.18}
\]
The `u` pair optimizes at
\[
u-4=-1-u/4,
\qquad \boxed{u=12/5},
\]
with value
\[
-8/5.
\tag{859.19}
\]
The `v` pair separately optimizes at
\[
v-3=-2-v/4,
\qquad \boxed{v=4/5},
\]
with value
\[
-11/5.
\tag{859.20}
\]
Hence the global optimum of this source-certified four-branch ledger is governed by the `u` pair:
\[
\boxed{
F(12/5,4/5)=-8/5.
}
\tag{859.21}
\]
This proves (859.2).

The symmetric restriction `u=v` instead balances `u-3` against `-1-u/4`, giving `u=8/5` and exponent `-7/5`; that is exactly the later G817 comparison ledger. G859's two-parameter source optimization therefore confirms G817's positive endpoint and improves its logarithmic exponent by `1/5`.

---

## 8. Comparison after the blind fence

After `PROVISIONAL.md` was frozen, G817 was read and independently hash-verified:

`ef6da458cb8833a00fd5019f82699d3804a4ad25bbf486cd67b390dda513883a`.

Agreement:

- hard Type I must charge `+1` for the physical `Lambda(n)` modulus family;
- hard Type II charges `+1/2` through weighted modulus Cauchy;
- the worst `W4` source replay costs `+7/2`;
- the short `Lambda(s)` orientation retains a genuine `-1` from the physical giant-prime projector;
- the exact endpoint is positive, while every fixed `beta>4/7` still has a genuine power excess not repairable by logarithms.

Difference:

- G817 imposed `U=V` and found `U=V=L^{8/5}`, final exponent `-7/5`;
- G859 reopens the primary two-parameter Vaughan identity and finds the stronger legal choice (859.1), final exponent `-8/5`.

Thus the strict-blind duplicate is not merely a copy of G817; it independently reconstructs the repair and sharpens the cutoff optimization.

---

## 9. Evidence / claim status

| Item | G859 status |
|---|---|
| fixed adversarial target `N` | **PASS** |
| strict blind before G817 comparison | **PASS; PROVISIONAL hash frozen** |
| legal hard-modulus Irving interface | **ASSUMED / separate certified-input obligation** |
| primary Irving Type-I/II proof normalization | **read directly** |
| primary Fouvry–Shparlinski incomplete reciprocal/Vaughan normalization | **read directly** |
| hard `Lambda(n)` Type-I cost | **`+1`, proved ledger** |
| hard `Lambda(n)` Type-II weighted Cauchy | **`+1/2`, proved ledger** |
| worst `W4` source cost | **`+7/2+o(1)`, source replay** |
| short `Lambda(s)/log G` first moment | **`-1+o(1)`, proved** |
| asymmetric Vaughan cutoffs | **`U=L^{12/5}`, `V=L^{4/5}`** |
| final endpoint exponent | **`-8/5+o(1)`** |
| prescribed `J=7`, `beta=4/7` component | **conditional `o(N/log N)`** |
| any fixed `beta>4/7` | **not repaired here** |
| unrestricted `Omega(r)=7` | **not covered** |
| whole U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

Primary cached source hashes used in the audit:

- Irving TeX: `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`;
- Fouvry–Shparlinski text: `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Frozen project evidence checked during the task included Route291/Route301 and frozen G603/G635/G673/G747/G815/G816. G824/G830 were not used positively. G817 was read only after the strict-blind provisional freeze.

No Lean/lake command was used. No push was performed. All G859 writes are confined to `outputs/G859/`.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
