# G643 TRACE — hostile source/interface audit of G633 split relative-trace target

Date: 2026-08-31
Durable child: `goldbach-g643-260831`
Logical session: `s_ec7b7eb86acb9c93241cc455`
Owned write scope: `outputs/G643` only.

## T00 — task / protocol / durable binding

G643 is a hostile source/interface audit of G633. It does not attempt to promote the I30 route to a proof. Fixed adversarial even `N` is retained throughout; no target averaging is introduced. The Route252 positive second moment has already spent the physical Möbius/kappa signs, so no later spectral argument is credited with reusing them.

A new Local Shell logical session was started in Goal mode and bound successfully:

```text
goldbach-g643-260831 session=s_ec7b7eb86acb9c93241cc455
```

No Lean/lake and no push.

## T01 — project inputs read

Read independently and in full where relevant:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G643.md`;
- `outputs/G633/RESULT.md`, SHA-256 `5664463e0cfd3cfb3974ded90fa65c85b8e71fc92897ac4f6273f17bece745ff`;
- `outputs/G633/TRACE.md`, SHA-256 `c600475c51d65ec97f8e71af808c19df7a1f9c567df9b055d83c8e4f92c82eb9`;
- Route297, SHA-256 `991b29d8471e7f69ef8f21e5c35ad3d2e9f2eb24727ac2a9075a3f00146d6b4a`;
- Route283, SHA-256 `379c9475e7e2c60026920b02433803327505479b5e8280db6501fc6acd0dee66`;
- G616 RESULT, SHA-256 `ce2e96c314aeb988fa6e7c3e33dd68741bff8b1bf165fa6bfc8940db3714f78a`.

The Route283/G616 ancestry was read specifically to recompute the energy normalization rather than inheriting G633's exponents by assertion.

## T02 — primary-source audit

### A. Assing–Blomer–Li, *Uniform Titchmarsh divisor problems*

Primary TeX: `outputs/G616/sources/assing_blomer_li_2005.13915.tex`, SHA-256
`d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be`.
ArXiv: `2005.13915`.

Direct source checks:

1. Lemma `lem4` is the Duke–Friedlander–Iwaniec delta symbol. It states that for scale `T`, the auxiliary modulus is supported on
   \[
   q\ll T^{1/2},
   \]
   with the displayed smoothness bounds for the delta weight.
2. Therefore with
   \[
   F=s_1c_1-s_2c_2-d=O(P),\qquad T\asymp P,
   \]
   G633's conductor ledger
   \[
   \boxed{q\ll P^{1/2+o(1)}}
   \]
   is correct.
3. The additive detector inserts
   \[
   e_q(rF)
   =e_q(rs_1c_1)e_q(-rs_2c_2)e_q(-rd),
   \]
   so the claimed common `(q,r,d)` coupling and opposite one-side twists are exact.
4. ABL `thm-dr` does allow an arbitrary sequence `b_{n,r,s}`, but its modulus cofactor `c` occurs inside a smooth compactly supported weight `g(c,d,n,r,s)` with derivative hypotheses. It does **not** supply an arbitrary unit-scale balanced coefficient on that cofactor.
5. The printed theorem has an explicit outside `q^(3/2)` factor. At `q~P^(1/2)` this is `P^(3/4)`. This is a real numerical tax, but it is **not by itself an impossibility proof** because the rest of the theorem's spectral factor depends on the exact parameter map. The first decisive obstruction is theorem shape: one spectrum plus the coefficient in the wrong slot, not the mere size of `q^(3/2)`.

Classification: **G633 PASS on conductor/twist; structural mismatch is primary; displayed q-cost is secondary numerical weakness.**

Guardrail: G633's phrase “routine Fourier separation” of the DFI weight is acceptable only schematically. Any positive proof must carry the transform norms and the small-`F`/dyadic pieces. No zero-cost separation theorem is certified here. This caveat does not affect the exact `q`-range/twist ledger and does not affect the direct energy theorem target.

### B. Blomer–Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*

Primary TeX: `outputs/G616/sources/blomer_pascadi_2607.24311_main.tex`, SHA-256
`77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.
ArXiv: `2607.24311`.

Direct source checks:

- `thm:bilinear-forms-general` fixes one modulus `c` and bounds
  \[
  \sum_{m,n}\alpha_m\beta_n S(am,n;c).
  \]
- The paper's quadratic character is generated internally from the non-abelian matrix-word character. For odd squarefree `c`, Lemma `lem:conn-to-quadratic` gives a Jacobi symbol of
  \[
  \operatorname{Tr}(g)^2-4.
  \]
  This is an internal discriminant at **fixed c**.
- It does not encode the external sparse moving-modulus selector
  \[
  x^2-d^2=4c,
  \qquad c=b(b+d).
  \]

Thus the attempted “quadratic character = square selector” identification fails structurally.

There is a second, purely numerical calibration if one freezes the lcm modulus anyway. In the actual extreme unequal fixed-modulus geometry
\[
c\asymp P^2,\quad (M,N)=(P,1),
\]
direct substitution in the all-moduli BP theorem gives exponent
\[
P^{39/16+o(1)},
\]
whereas direct Weil costs only
\[
P^{2+o(1)}.
\]
Likewise the older/factorable Pascadi branch with the favorable model `d=f=P` gives `P^(7/3+o(1))`, still worse than Weil.

Classification: **external-selector use fails structurally; ordinary frozen-c use is legal in shape but numerically weaker than direct Weil in the actual `(P,1)` geometry.**

### C. Knightly–Li, *Kuznetsov's trace formula and the Hecke eigenvalues of Maass forms*

Primary arXiv PDF: `1202.0189`, Theorem 7.14 and abstract inspected directly.

The source is an adelic relative trace formula on **one `GL(2)/Q`**. The spectral side has one automorphic basis, one Hecke eigenvalue insertion `lambda_n`, and two Fourier coefficients. The geometric Kloosterman sum runs through a single modulus family `c in N Z_+` for fixed level/test data.

This is strong conceptual evidence that ordinary Kuznetsov can be built as an RTF. It is not a printed two-spectrum/product-`GL2` theorem coupling simultaneously moving levels `b` and `b+d` with a common DFI `(q,r,d,k)` family and two independent balanced factor arrays.

Classification: **structural theorem-shape mismatch / no located black-box theorem, not a numerical failure claim.**

### D. Ngo, *On roots of quadratic congruences*

Primary arXiv PDF `2107.13301` inspected directly, including Theorem 1.1.

The paper starts with an **irreducible** integral quadratic polynomial and Theorem 1.1 assumes an irreducible quadratic with **positive discriminant**. G633's selector has
\[
x^2-d^2=4c,
\]
so for fixed `d` the relevant quadratic polynomial is split/reducible and has square discriminant.

Classification: **structural hypothesis failure.** The positive-discriminant exponent is irrelevant because the irreducibility/orbit hypothesis already fails.

### E. Bruggeman–Miatello–Pacharoni, *Sums of Kloosterman sums for real quadratic number fields*

Primary JNT PDF, DOI `10.1016/S0022-314X(02)00060-4`, inspected directly.

The source works over a genuine real quadratic number field `F`; `c` lies in its ring of integers, the Kloosterman phase uses `Tr_{F/Q}`, and the proof uses the Kloosterman-spectral formula for the corresponding Hilbert modular group. The two real embeddings are genuine conjugate embeddings of a field.

G633's algebra is instead the split algebra
\[
\mathbf Q\times\mathbf Q,
\]
with the pair `(b,b+d)`, trace `2b+d`, norm `b(b+d)`, and square discriminant `d^2`. A genuine real-quadratic Hilbert formula cannot be imported merely by calling this product a norm. The split degeneration would be a product-group problem and the additive relation between the two factors remains to be enforced.

Classification: **structural nonsplit-vs-split orbit mismatch, not numerical weakness.**

### F. Shao–Shparlinski–Wijaya, *Sums of Kloosterman sums over square-free and smooth integers*

Primary Cambridge article inspected directly, especially Theorem 2.1.

Their square-free theorem fixes a **prime modulus `p`** and averages the **argument `n`** of a normalized Kloosterman trace function over square-free integers. It does not average a moving Kloosterman modulus `c=b(b+d)`, does not preserve two shifted levels, and does not carry the two balanced product arrays.

Classification: **structural variable-role/modulus mismatch.**

No cited theorem used positively in G643 is withdrawn or corrected. The external sources are used only to audit interfaces; the positive statements of G643 are exact algebra/exponent bookkeeping from project-certified inputs and source theorem statements.

## T03 — split-selector identity hostile check

Let
\[
a=b+d,\qquad c=ab=b(b+d),\qquad x=a+b=2b+d.
\]
Then exactly
\[
\boxed{x^2-d^2=(a+b)^2-(a-b)^2=4ab=4c.}
\]
Conversely, on the parity-compatible branch,
\[
b=(x-d)/2,\qquad a=(x+d)/2.
\]
Thus the selector is exactly the norm/trace relation for the split quadratic algebra `Q x Q`, not a heuristic analogy.

On `(a,b)=1`, one has `(d,ab)=1`, and CRT gives the certified common-reciprocal identity
\[
\boxed{
S(A\bar d,k;a)S(A\bar d,k;b)=S(Ad,k;ab).
}
\]
The local checker reverified this in 16,024 finite coprime cases with maximum floating discrepancy below `4e-13`.

Classification: **PASS / proved exact algebra.**

## T04 — DFI ledger hostile recomputation

Each balanced factor has size
\[
s_i,c_i\asymp P^{1/2},
\]
so each product `s_i c_i` and the shift equation have scale `P`. Apply the DFI detector to
\[
F=s_1c_1-s_2c_2-d.
\]
Taking `T~P` gives the source-supported conductor
\[
q\ll P^{1/2+o(1)}.
\]
The exact additive character is
\[
e_q(rF)=e_q(rs_1c_1)e_q(-rs_2c_2)e_q(-rd).
\]
Hence any separated two-side transform must keep the same `q,r,d` on both sides; `k` is already common from the completed I30 kernel. The schematic one-side objects therefore correctly retain
\[
(q,r,d,k;\alpha_s,\beta_c).
\]

Finite diagnostic phase checks: 1,436 cases, maximum error `<2.5e-14`.

Classification: **PASS on exact conductor/twist geometry.**

## T05 — independent energy ledger

This was recomputed from Route283/G616 normalization.

### Natural amplitude

The normalized complete primitive far family has

- `P^(2+o(1))` balanced product-pair representations `(a,b)`;
- `P^(1+o(1))` material frequencies `k`;
- product Weil scale `P^(1+o(1))`;
- completion factor `P/(ab)=P^(-1+o(1))`.

Thus natural normalized size is
\[
P^2\cdot P\cdot P\cdot P^{-1}=P^{3+o(1)}.
\]
The target is
\[
P^{11/4-\delta+o(1)},
\]
so amplitude needs `P^(1/4+delta)` saving.

### Energy target

Define
\[
\mathcal C_{d,k}
=\sum_b \Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b).
\]
Before the exterior completion factor, the `L1` target is
\[
\sum_{d,k}|\mathcal C_{d,k}|
\ll P^{15/4-\delta+o(1)}.
\]
There are `P^(2+o(1))` `(d,k)` cells. Cauchy therefore gives
\[
\sum_{d,k}|\mathcal C_{d,k}|
\le P^{1+o(1)}
\left(\sum_{d,k}|\mathcal C_{d,k}|^2\right)^{1/2}.
\]
Hence a sufficient energy theorem is exactly
\[
\boxed{
\mathcal E:=\sum_{d,k}|\mathcal C_{d,k}|^2
\ll P^{11/2-2\delta+o(1)}.
}
\]

### Raw energy

Natural unnormalized `L1` size is `P^(4+o(1))`. Across `P^2` cells this corresponds to typical cell size `P^2`, hence raw coefficient-blind energy
\[
P^2\cdot(P^2)^2=P^{6+o(1)}.
\]
Thus the missing two-spectrum theorem must save
\[
\boxed{P^{1/2+2\delta}}
\]
in energy over the raw `P^6` scale.

### Same-b diagonal

After opening the square, the literal `b_1=b_2` diagonal has `P^3` choices for `(d,k,b)` and the four-Kloosterman square scale is `P^2`, with balanced representation/gcd multiplicities only `P^{o(1)}` on the trimmed core. Therefore
\[
\boxed{\mathcal E_{b_1=b_2}\ll P^{5+o(1)}.}
\]
For any fixed `delta<1/4`,
\[
5<11/2-2\delta.
\]
So the same-b diagonal is genuinely below the target and cannot be the obstruction.

Classification: **G633's `P^6`, `P^(11/2-2delta)`, `P^5`, and required `P^(1/2+2delta)` energy gain all PASS.**

## T06 — structural vs numerical classification

| Source/interface | Hostile classification |
|---|---|
| DFI delta lemma | **shape PASS**: `q<=P^(1/2+o(1))`, exact paired twist |
| ABL `thm-dr` | **STRUCTURAL failure first**: one spectrum / arbitrary coefficient not on modulus cofactor; **secondary numerical q^(3/2) tax** |
| Knightly–Li KTF/RTF | **STRUCTURAL**: one `GL2`, one spectral family, fixed level/test data |
| Bruggeman–Miatello–Pacharoni | **STRUCTURAL**: genuine real quadratic field/Hilbert group, not split `Q x Q` |
| Ngo positive-discriminant roots | **STRUCTURAL**: irreducible quadratic required; selector is split/reducible |
| Blomer–Pascadi quadratic-character mechanism | **STRUCTURAL for selector use**: internal `Tr(g)^2-4` at fixed modulus, not external square selector |
| Blomer–Pascadi as ordinary fixed-c bilinear bound | **NUMERICAL weakness** after freezing `c`: `P^(39/16)` vs Weil `P^2` in `(P,1)` geometry |
| Pascadi factorable fixed-c branch | **NUMERICAL weakness**: favorable `P^(7/3)` vs Weil `P^2` |
| Shao–Shparlinski–Wijaya | **STRUCTURAL**: fixed prime modulus, special set is argument variable |
| bespoke product-GL2/two-spectrum RTF | **OPEN theorem**, not ruled out by audited sources |

## T07 — exact shortest sufficient theorem signature

No DFI implementation detail is needed in the shortest statement. It suffices to prove, on the hostile-certified trimmed I30 packet and for some fixed `epsilon>0`,
\[
\boxed{
\sum_{d,k}
\left|
\sum_b \Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b)
\right|^2
\ll P^{11/2-\epsilon+o(1)}.
}
\]
Here:

- both balanced factorizations inside `Gamma` remain explicit/one-count;
- `|d|,|k|>P^(3/4-eta)` after the certified sparse deletions;
- `(A,b)(A,b+d)` and `(A,k)` obey the certified small-gcd collars;
- fixed adversarial `A`/`N` is retained;
- no target average and no resurrected Möbius/kappa sign are permitted.

Taking `epsilon=2delta` gives G633's energy target. Equivalently the theorem must provide a fixed saving strictly larger than `P^(1/2)` over raw `P^6` energy. A DFI/two-Kuznetsov proof of this theorem would need a **joint two-spectrum large sieve/relative trace formula** uniform in the common `q,r,d,k`, not two independent applications of existing one-spectrum bounds.

## T08 — finite checker

`outputs/G643/checker.py` / `checker.txt` report:

```text
G643 CHECK PASS
split-selector checks: 5579
common-reciprocal CRT checks: 16024 max error 3.980e-13
DFI phase-separation checks: 1436 max error 2.493e-14
energy exponents: raw=6 target=11/2-2delta same-b=5; required raw-energy gain=1/2+2delta
Cauchy: #cells^(1/2)=P, so L1 target 15/4-delta <=> energy target 11/2-2delta
fixed-c calibration: Blomer-Pascadi=39/16, Pascadi factorable=7/3, direct Weil=2
```

These are diagnostic finite/algebraic checks, not a proof of an infinite analytic estimate.

## T09 — verdict before freeze

**PASS with two wording guardrails, no mathematical repair to the core theorem target.**

1. ABL's `q^(3/2)` factor is a real secondary numerical cost but must not be advertised alone as an impossibility theorem; the coefficient/spectral-family mismatch is already structural and decisive for the literal black-box attachment.
2. DFI-weight Fourier separation is schematic unless transform norms and small/dyadic `F` pieces are charged. The direct energy theorem remains exact and avoids relying on a zero-cost separation.

The split-selector identity, DFI conductor/twist ledger, source-interface no-go classifications, raw/target/diagonal energy exponents, and shortest missing theorem signature survive hostile audit.

I30 remains OPEN. Goldbach remains OPEN.

## T10 — freeze record

- `RESULT.md` frozen read-only.
- Frozen SHA-256: `9d2e353e6b3cd7a56977dd086d843ae7a0b4f24ffbec0980afcd8b872ec80fc2`.
- `RESULT.sha256` written from the frozen bytes.
- Frozen RESULT was not modified after hashing.
- Final scope/diff/UTF-8/secret validation and durable completion are performed after this record.

## T11 — durable completion

LWS `child-complete` succeeded for `goldbach-g643-260831`:

- durable task status: `completed`;
- legacy task state: `COMPLETED`;
- completion ref uses frozen RESULT SHA-256 `9d2e353e6b3cd7a56977dd086d843ae7a0b4f24ffbec0980afcd8b872ec80fc2`.

No Lean/lake command was run. No push was performed. Goldbach remains OPEN.
