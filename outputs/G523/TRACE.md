# G523 TRACE — primary-source hostile audit of G503 sparse fixed-cofactor Irving support norms

Date: 2026-08-31 local (+08:00)
Durable child: `goldbach-g523-260831`
Logical session: `s_ed47640c20abf466ef3c00ee`
Active run: `r_67fb28aced9c0a392c65349c`

## 0. Scope

Task packet: `tasks/G523.md`.

Requested audit:

- reread Irving Lemmas 2.1, 3.2, 3.4 and the proof of Theorem 1.3;
- identify exactly where printed dense interval lengths enter;
- decide whether the special fixed-`r` sparse arithmetic-progression support may avoid the G486 dense-support losses without hidden fixed powers of `r` in coefficient norms, completion, gcd sums, or Vaughan Type I;
- recompute the strongest source-legal `(beta,rho)` region;
- do not promote by analogy.

Project constraints obeyed:

- writes only under `outputs/G523`;
- no Lean/lake;
- no push;
- TRACE and RESULT preserved;
- final RESULT to be frozen read-only, hashed, scope-validated, and used for durable completion.

## 1. Durable session / binding

Started new Goal-mode Local Shell logical session:

` s_ed47640c20abf466ef3c00ee `

Durable registry lookup found:

`goldbach-g523-260831`

and it was bound successfully with

`python -m lws child-bind-session goldbach-g523-260831 --session-id s_ed47640c20abf466ef3c00ee`.

## 2. Process caveat

The packet explicitly requested that G503 be audited only after independently reading Irving. During the initial tool sequence, `outputs/G503/RESULT.md` and `TRACE.md` were opened before the Irving author TeX. This was an ordering error.

Consequences:

- this run is **not** a temporally blind/source-first duplicate;
- I do not claim independent-unblinded pedigree equivalent to G503's own pre-G486 freeze;
- every decisive statement in the final RESULT was subsequently rederived directly from Irving's source and not accepted merely because G503 stated it.

This caveat is preserved because the tool log makes it auditable and because hiding it would violate the project protocol.

## 3. Files and hashes

Task packet SHA-256:

`A582A84E2A559DAE979FD10824A6243996014D92B381245C624E3168278D5813`

Irving author TeX:

`outputs/G483/sources/irving-src/kloost_paper2.tex`

SHA-256:

`23B836B587BC53733BAA04A97F37615CF9C96AD5095E58E7E00642F9CA2F4C8E`

G503 RESULT SHA-256:

`3479B7C66A752A07998ECD230C3EB0A4BFD4543037EDD74DBA892E35EF33BE8C`

G486 RESULT SHA-256:

`77582A5A3C59C0F9AED77A16248FA06C7EC02D08E6D0ECF3037CF2B7A2792250`

Route205 synthesis SHA-256:

`3178364AEF9FD62DA2F2E5DBA5C7B01DCB081B6BBA441C4D52023B21C389A5D6`

Route213 synthesis SHA-256:

`27D258E8BEF74D3D51AEE927C6AE5D85C900B9E50425516DBE3EE24E19CD3E20`

## 4. Irving source ledger

Author TeX exact line ledger:

### Lemma 2.1 (`weil`), lines 121--129

The source states

`sum_{Y<n<=Z,(n,q)=1} e(a nbar/q) << ((a,q)((Z-Y)/q+1)+q^(1/2)) q^eps`.

Key audit fact: `Z-Y` is the literal length of a contiguous interval. There is no arbitrary sparse-support-cardinality replacement in the printed lemma.

### Lemma 3.2 (`typeiinomax`), lines 210--282

Key source steps:

- line 216: actual outer `l`-sum;
- lines 219--222: Cauchy and expansion over actual `m_1,m_2`;
- lines 223--233: additive reciprocity and summation by parts;
- lines 237--243: `b=a(m_1-m_2)`, `c=l m_1m_2`, Lemma-2.1 completion;
- lines 244--245: if `LM^2>=Q^2`, trivial estimate suffices;
- lines 253--260: gcd average via `sum_{h<=H}(h,n)<<H tau(n)`;
- lines 270--282: factorization removing non-coprimality of coefficients with numerator.

### Type I / Lemma 3.4, lines 287--305

Line 294 keeps an outer arbitrary `l` coefficient and applies Lemma 2.1 only to the inner **dense m interval**. Lemma 3.4 then sums the resulting bound over `q`.

Key audit fact: the Type-I long coefficient must remain literally `1`.

### Vaughan / Theorem 1.3 proof, lines 310--329 and 377--393

Source facts:

- `LM~x`;
- Type I initially `L<=U^2`, Type II `U<=L<=x/U`;
- `U<=L<=U^2` Type-I pieces may be treated as Type II;
- enough to handle Type I `L<=U`, Type II `U<=L<=x/U`;
- for Theorem 1.3 orient Type II with `sqrt(x)<=L<=x/U`;
- source cutoff `U=min(x^(1/3),Q^(-1/3)x^(2/3))`;
- source range `Q^(1/2)<=x<=Q^(4/3)`.

## 5. Type-II fixed-cofactor derivation

The theorem-facing block after fixing residual `r` is

`W = sum_{l~L,m~M,(r l m,q)=1} alpha_l beta_m e_q(A inverse(r l m))`.

I reran Irving 3.2 in the original `l,m` variables.

### Reciprocal difference

For `m_1,m_2`:

`inverse(r l m_1)-inverse(r l m_2)`

is congruent modulo `q` to

`(m_2-m_1) inverse(r l m_1 m_2)`.

Therefore after additive reciprocity the short Kloosterman modulus is

`c = r l m_1 m_2`.

This is the exact reason G503 improves G486.

If one instead sets `m_i'=r m_i`, the naive denominator is `r^2 l m_1m_2` but the numerator difference is also divisible by `r`; one `r` cancels exactly before completion. A dense black-box substitution which ignores this cancellation is unnecessarily lossy.

### Summation-by-parts derivative

The Archimedean factor becomes

`e(A(m_1-m_2)/(r l m_1m_2 t))`.

For `t~Q`, `l~L`, `m_i~M`, `|m_1-m_2|<<M`,

`f'(t) << A/(r L M Q^2)`.

Thus the conductor factor is

`1 + A/(r L M Q)`.

### Diagonal

Unchanged: fixed-`l` Cauchy square contribution `~Q^2 M`.

### Completion square root

Lemma 2.1 gives `c^(1/2)~r^(1/2)L^(1/2)M`.

After `M^2` pairs, outer Cauchy `Q`, square root and `L` outer sum:

`Q^(1/2) r^(1/4) L^(5/4) M^(3/2)`.

This is a genuine `r^(1/4)` loss.

### Gcd sum

After numerator-coprimality reduction:

`gcd(m_1-m_2, r l m_1m_2)=gcd(h,r l m_1^2)`.

Irving's source inequality gives

`sum_{m_1~M} sum_{0<h<<M} gcd(h,r l m_1^2) << M^2 (r L M^2)^eps`.

No fixed power of `r` occurs.

### Large completion modulus

If `r L M^2 >= Q^2`, trivial `Q L M` is bounded by the square-root branch because their ratio is

`(r L M^2/Q^2)^(1/4)>=1`.

### Small completion modulus

If `r L M^2<=Q^2`, all modulus/divisor epsilon factors are `Q^O(eps)`. The remaining gcd terms are of shape

`Q^2/(rL) + Q M^2`,

absorbed as in Irving.

### Result

The source proof gives

`sum_{q~Q}|W| << (1+A/(rXQ))^(1/2) [Q L M^(1/2) + Q^(1/2) r^(1/4) L^(5/4) M^(3/2)] (ArQ)^eps`.

No hidden coefficient-norm factor occurs because the original dense Vaughan variables are retained and the coefficients are bounded/divisor-bounded exactly as in Irving.

## 6. Non-coprime numerator audit

Let `g=(A,r)`, `A=gA0`, `r=gr0`.

For `(r,q)=1`:

`A inverse(r l m) == A0 inverse(r0 l m) (mod q)`.

So common factors cancel exactly.

Then apply Irving's own `A0=u v c`, `l=u k`, `m=v j` decomposition. The phase becomes

`c inverse(r0 k j)`.

The reduced lengths are `L/u`, `M/v` and the conductor ratio is invariant:

`c / [r0 (L/u)(M/v) Q] = A0/(r0 L M Q)`.

Factorization count is divisor-bounded. No fixed `r` penalty appears.

## 7. Exact dense-length interpretation

This was the central hostile question.

### What cannot be done

One may not take Lemma 2.1 and replace the dense interval length `Z-Y` by the number of nonzero coefficients in an arbitrary sparse AP.

Likewise, one may not feed a sparse `m'=rm` long variable into printed Type I while pretending its coefficient is still `1`.

### What can be done

For this special phase, the source proofs can be rerun before such a dense enlargement:

- Type II uses actual original `m_1,m_2` count and arithmetic modulus `r l m_1m_2`;
- Type I keeps the inner original `m` interval dense and lets the cofactor enter only the numerator residue after fixing `q,l`;
- the outer support count remains the actual number of `l` values.

Thus G503's gain is a **special proof-level fixed-cofactor extension**, not a generic sparse-support principle.

## 8. Type-I audit

Actual block:

`sum_{l~L,m~M,(r l m,q)=1} alpha_l e_q(A inverse(r l m))`, with long `m` coefficient `1`.

For fixed admissible `q,l`, put

`a_{q,l}=A inverse(r l) mod q`.

Then

`gcd(a_{q,l},q)=gcd(A,q)`.

The inner `m` sum is a dense Lemma-2.1 interval. Therefore

`inner << [(A,q)(M/q+1)+q^(1/2)]q^eps`.

The numerator representative depends on `q`, so printed Lemma 3.4 should not be cited as a literal fixed-`a` black box at this point. Its one-line proof is what is being reused.

Summing outer `l` and `q`, with

`sum_{q~Q}(A,q)<<Q A^eps`,

gives

`sum_{q~Q}|W_I| << (L M + Q^(3/2)L)(ArQ)^eps`.

No fixed positive power of `r` occurs.

## 9. Vaughan and cutoff

With `LM~X`, orient Type II `L>=sqrt(X)`, `M=X/L`.

Type II:

`Q X U^(-1/2) + Q^(1/2) r^(1/4) X^(11/8)`.

Type I:

`X + Q^(3/2) U`.

Balance the `U`-dependent terms:

`U = Q^(-1/3) X^(2/3)`.

Important wording correction:

- `U>=1` follows from `X>=Q^(1/2)`;
- `U<=X^(1/3)` is equivalent to `X<=Q`.

G503's sentence saying the whole admissibility follows merely from `X>=Q^(1/2)` is false in that generality. In the actual Route213 target, however,

`X=N^(1/2-rho) < N^beta=Q`

because `beta>9/16>1/2`, so no target cell is lost.

Fixed-r bound:

`Q^(7/6)X^(2/3) + Q^(1/2)r^(1/4)X^(11/8) + X`, times conductor/subpower factors.

This balance is minimax-optimal within the exact Irving-3.2/3.4 Vaughan architecture on `X<Q`; changing `U` cannot lower the first restored branch below the balanced value.

## 10. Source-range checks

Target scales:

`Q=N^beta`, `X=N^(1/2-rho)`.

Irving lower range `X>=Q^(1/2)` is

`rho <= (1-beta)/2`.

Candidate ceiling is

`rho < (4-7beta)/2`.

Their gap is

`(1-beta)/2 - (4-7beta)/2 = 3beta - 3/2`,

positive for `beta>9/16`.

Irving upper range `X<=Q^(4/3)` is automatic.

Route213 ambient ceiling `rho<=2beta-1` is weaker than the candidate ceiling throughout `beta>9/16`.

## 11. Restored exponent ledger

Restoring the residual shell absolutely costs `R=N^rho`.

With `r~N^rho`, `X=N^(1/2-rho)`, `Q=N^beta`:

- first branch exponent
  `F1=7beta/6+1/3+rho/3`;
- second branch
  `F2=beta/2+11/16-rho/8`;
- third branch
  `F3=1/2`.

`F2` decreases in `rho` and is worst at `(beta,rho)->(4/7,0)`, where `F2=109/112`.

`F1<1` iff

`7 beta + 2 rho < 4`.

Therefore the source-maximal strict target polygon is

`9/16 < beta < 4/7`,

`0 <= rho < (4-7 beta)/2`.

At the lower wall the ceiling tends to `1/32`.

At the right wall `(4/7,0)`, `F1=1`, so equality is not certified.

## 12. Prime powers and family restoration

For fixed `r`, prime powers contribute at most `Q X^(1/2) N^o(1)`.

After residual restoration the exponent is

`beta+1/4+rho/2`.

On the candidate boundary its lower-wall worst value is `53/64<1`.

Residual family count is exactly the physical shell size `R=N^(rho+o(1))`; no `mu(r)` cancellation is claimed. Unique giant prime implies no extra representation multiplicity.

## 13. Exact checker

Created:

- `outputs/G523/audit_check.py`
- `outputs/G523/audit_check.txt`

The first run failed because an integer `rho=0` passed through Python `/` and produced a float, breaking exact `Fraction` equality. The script was repaired to coerce every input to `Fraction` before division.

Final exact run:

`G523 exact checks: PASS`

and verifies:

- `F1(9/16,0)=95/96`;
- `F2(9/16,0)=31/32`;
- lower-wall `rho` ceiling `1/32`;
- `F1(4/7,0)=1`;
- worst `F2=109/112`;
- prime-power boundary `53/64`;
- separator `(113/200,1/100)`: G503 `239/240`, G486 `401/400`.

## 14. Final classification

Mathematical source gate:

**PASS.**

Generality/wording:

**REPAIR.**

Specifically:

- no generic sparse-support replacement for Lemma 2.1;
- Type II must rerun the proof and use exact cofactor cancellation before completion;
- Type I must use the Lemma-3.4 proof / inner Lemma 2.1, not a sparse long-variable black box;
- cutoff admissibility in the target uses both `X>=Q^(1/2)` and `X<=Q`.

These repairs do not alter the candidate polygon.

Not claimed:

- equality lines;
- shrinking zero-margin collars;
- residual cells outside the polygon;
- a whole-U1 theorem;
- Goldbach.

Goldbach remains OPEN.

## 15. Finalization

Final exact checker rerun: PASS.

`RESULT.md` was frozen read-only.

Final RESULT SHA-256:

`3b273608f3f78ec94f709f084e6bf9d7a31825f3f101666b23e6e878378c6ce7`

`RESULT.sha256` was written under `outputs/G523`.

Scope validation: all files created/modified by this child are confined to `outputs/G523`; `git status --short -- outputs/G523` reports only the new G523 directory. Secret scan of `outputs/G523` found no findings.

`python -m lws child-spawn-status goldbach-g523-260831 --json` returned an empty spawn history, so no unresolved browser spawn existed.

Durable completion succeeded with completion ref

`sha256:3b273608f3f78ec94f709f084e6bf9d7a31825f3f101666b23e6e878378c6ce7`.

LWS reported durable task status `completed`, protocol revision `1`, legacy state `COMPLETED`.
