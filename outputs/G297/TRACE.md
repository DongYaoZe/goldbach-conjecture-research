# G297 TRACE — Route124 hostile duplicate from zero

## Session / independence lock
- Durable child: `goldbach-g297-260830`
- Logical session: `s_5eaea53d2dd204c96a94bcc7`
- Active run: `r_48d37fa7357696faf960fcf1`
- Independence rule in force: **outputs/G279/RESULT.md and outputs/G279/TRACE.md have NOT been read.** Unblinding is forbidden until the quotient transform and complete exponent ledger are written below.
- Goldbach status throughout: OPEN.

## Sources read before derivation
1. `00_RESEARCH_PROTOCOL.md`.
2. `tasks/G297.md`.
3. Parent synthesis Routes 116–126, plus `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md` to recover the exact affine two-Möbius starting point.
4. Primary Bettin–Chandee source: `literature/bettin_chandee_1502.00769_source` (gzip-compressed TeX, decoded in memory only). Relevant primary statements:
   - introduction definition of `B(M,N,A)` on dyadic supports and arbitrary coefficients;
   - Theorem 1 (`thm:boundTri` in source);
   - Section 7 (`rsq`) pre-simplified `C_1` bound and the completion in Section 8.
5. Wright 2026 local primary source: `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, Theorem 2.1 (`BCimprovement`), specialized below to `R=1`.

### Source audit note: Wright Theorem 2.1 typo in term 3
The displayed theorem statement has the third bracket term with `A^{-1/20}`, but the proof's penultimate/final normalization gives `A^{-3/10}`. Bettin–Chandee's Section-7 pre-simplified bound settles this: after square root, the relevant term is indeed `A^{-3/10}`. This discrepancy does not touch the fifth term that will control the endpoint polygon, but the ledger below uses the proof/BC-consistent exponent `-3/10`.

## Exact starting block and gcd layer
Route111 leaves dyadic pieces of

`S_{A,B,Y}(N) = sum_{ab+y=N} mu(a) mu(y) (log b) W_A(a/A) W_B(b/B) W_Y(y/Y)`,

with `AB asymp N`, `A=N^alpha`, and `Y=N^gamma`; the endpoint problem has `alpha >= 1/2`.

On nonzero Möbius support put

`d=(a,y)`, `a=dm`, `y=dn`, `K=N/d`.

Then necessarily:
- `d | N`;
- `d,m,n` are squarefree and `(d,mn)=1`;
- `(m,n)=1`;
- `mu(dm)mu(dn)=mu(m)mu(n)` (the `mu(d)^2` sign is +1);
- the affine equation becomes exactly `m b + n = K`.

For a fixed `d`, the dyadic sizes are

`M0 := A/d` for `m`, `C := Y/d` for `n`, and `b asymp B`.

No averaging in the target `K=N/d` is introduced.

## Quotient-isolating selector — exact identity
Choose once and for all `rho in C_c^infty((1/2,3/2))` with `rho(1)=1`. For fixed coprime positive `m,n`, define

`F_{m,n}(x) := W_B(x/B) (log x) rho((K-mx)/n)`.

If `b` is restricted by the congruence `m b == K (mod n)`, then `q=(K-mb)/n` is an integer. Because the only integer in `(1/2,3/2)` is `1`,

`rho((K-mb)/n) != 0  <=>  (K-mb)/n=1  <=>  mb+n=K`,

and at that point the selector equals one. Hence the equality condition is represented *exactly* by

`sum_{b: mb+n=K} W_B(b/B) log b = sum_{b == K m^{-1} (mod n)} F_{m,n}(b)`.

This is not ordinary localization in the quotient; it is an exact integer-quotient selector.

## Poisson transform and Jacobian
Use Fourier convention `hat F(xi)=int_R F(x)e(-xi x) dx`. For `r == K m^{-1} (mod n)`, Poisson in the progression modulo `n` gives

`sum_{b == r (mod n)} F(b) = (1/n) sum_{h in Z} e(h r/n) hat F(h/n)`.

Set `t=(K-mx)/n`, so `x=(K-nt)/m` and `|dx|=(n/m)dt`. Therefore

`hat F(h/n) = (n/m)e(-hK/(mn)) I_{m,n}(h)`,

where

`I_{m,n}(h) := int rho(t) W_B((K-nt)/(mB)) log((K-nt)/m) e(ht/m) dt`.

The `1/n` from progression Poisson cancels the `n` in `dx`, leaving the exact outside factor **`1/m`**. This is the Poisson Jacobian that must not be replaced by `1/n`, `n/m`, or `1`.

The phase is

`e(hK m^{-1}/n - hK/(mn))`.

For `(m,n)=1`, elementary reciprocity says

`m^{-1}/n + n^{-1}/m == 1/(mn) (mod 1)`,

so the phase is exactly

`e(-K h n^{-1}/m)`.

Thus the transformed fixed-`d` contribution is a signed trilinear reciprocal-fraction sum with `h` created **before** any Cauchy step:

`sum_{m~M0,n~C,(m,n)=1} mu(m)mu(n) W_A W_Y (1/m) sum_h I_{m,n}(h) e(-K h n^{-1}/m)`

(with the inherited `(d,mn)=1` restriction).

## Frequency range and separation
On the selected dyadic block, `mB asymp K` and `n/K << Y/N`. Repeated integration by parts in `t` shows rapid decay once `|h| >> M0 N^eps`; all normalized derivatives of the remaining smooth factors are `N^{O(eps)}`. Hence the nonzero frequencies may be split into dyadic `H` with

`1 <= H <= M0 N^eps`.

On each `(m/M0,n/C,h/H)` box, `I_{m,n}(h)` is a smooth compactly supported three-variable weight. A standard Fourier expansion on the normalized compact box separates it into an absolutely summable superposition of products of one-variable coefficients, with total `N^eps` loss. This preserves the signs `mu(m)mu(n)` until the reciprocal-fraction theorem is applied.

The log weight contributes only `O(log N)` and is absorbed in `N^eps` for the power ledger.

## Theorem mapping (Wright 2026 Theorem 2.1, R=1)
Wright's form is

`B(M,N,A;R) = sum_{a~A,m~M,n~N,(m,nR)=1} alpha_m beta_n nu_a e(theta a m^{-1}/(nR))`,

with arbitrary complex dyadic coefficients, `theta != 0`, and at `R=1` the hypothesis `M << N^2` for the version used here. Map one separated dyadic frequency block by

- Wright frequency `a`  <- `h`, length `A_W=H`;
- Wright inverse variable `m` <- our `n`, length `M_W=C`;
- Wright denominator `n` <- our `m`, length `N_W=M0`;
- `theta=-K=-N/d`;
- `R=1`.

The theorem coprimality `(m,n)=1` is exactly our `(n,m)=1`. The target remains fixed; uniformity is via the theorem's explicit factor in `|theta|`.

The theorem condition `M_W << N_W^2` becomes `C << M0^2`, i.e. `Y d << A^2`. In the candidate endpoint region (`alpha>=1/2`, `gamma<=1/4`, and `d<=Y`) this follows from `Y<=A` and in fact `Y^2<=A^2`.

For a separated block the coefficient norms are

- inverse-variable (`n`) norm: `<< C^{1/2}`;
- denominator-variable (`m`) coefficient contains the Poisson factor `1/m`, hence norm `<< M0^{-1/2}`;
- frequency (`h`) norm: `<< H^{1/2}`.

Their product is `<< C^{1/2} H^{1/2} M0^{-1/2}`.

Multiplying by Wright's `(A_W M_W N_W)^{1/2}` gives the clean pre-bracket factor

`H C`.

The conductor factor is

`Qfac = (1 + K H/(C M0))^{1/4}`.

In the candidate region `A Y/N < 1`; for every integer `H>=1`, `K H/(C M0) = (N/Y)(H/M0) >= N/(A Y)`, so the nonzero range is in the large-conductor regime. Thus

`Qfac asymp (K H/(C M0))^{1/4}`

up to constants/powers absorbed in `N^eps`.

**Independence lock remains active here; G279 still unread.**

## Complete independent five-term exponent ledger
Let `X` denote the global Goldbach target scale (`X=N` in the project notation). For one nonzero dyadic frequency block, after including the norm product, Wright prefactor, and the large conductor, the common factor before the five bracket monomials is

`K^(1/4) H^(5/4) C^(3/4) M0^(-1/4)`.

Using the BC/proof-consistent five bracket terms at `R=1`, the five contributions before taking the worst `H` endpoint are:

1. `T1: K^(1/4) H^(5/4) C^(3/4) M0^(-3/8)`;
2. `T2: K^(1/4) H^(5/4) C^(1/2) M0^(-1/8)`;
3. `T3: K^(1/4) H^(19/20) C^(17/20) M0^(-2/5)`;
4. `T4: K^(1/4) H^(11/10) C^(11/20) M0^(-1/10)`;
5. `T5: K^(1/4) H^(5/4) C^(1/4) M0^(1/8)`.

Every displayed `H` exponent is positive. Therefore the worst dyadic frequency block is `H asymp M0` (up to `X^eps`), not a small-frequency block. Substituting `H=M0`, `K=X/d`, `M0=A/d`, `C=Y/d` gives

| term | fixed-d bound (up to `X^eps`) | d power | saving condition |
|---|---|---:|---|
| T1 | `X^(1/4) A^(7/8) Y^(3/4) d^(-15/8)` | `15/8` | `7 alpha + 6 gamma < 6` |
| T2 | `X^(1/4) A^(9/8) Y^(1/2) d^(-15/8)` | `15/8` | `9 alpha + 4 gamma < 6` |
| T3 | `X^(1/4) A^(11/20) Y^(17/20) d^(-33/20)` | `33/20` | `11 alpha + 17 gamma < 15` |
| T4 | `X^(1/4) A Y^(11/20) d^(-9/5)` | `9/5` | `20 alpha + 11 gamma < 15` |
| T5 | `X^(1/4) A^(11/8) Y^(1/4) d^(-15/8)` | `15/8` | `11 alpha + 2 gamma < 6` |

All `d` exponents exceed 1, so summing the fixed-gcd layers over `d|N` is bounded by the corresponding convergent zeta sums; no divisor-family power is lost.

On the closed candidate triangle

`alpha >= 1/2`, `gamma >= 0`, `11 alpha + 2 gamma <= 6`,

the vertices are `(1/2,0)`, `(6/11,0)`, `(1/2,1/4)`. Exact rational maximization gives:

- T1 condition LHS max `5 < 6`, global exponent max `7/8`;
- T2 condition LHS max `11/2 < 6`, global exponent max `15/16`;
- T3 condition LHS max `39/4 < 15`, global exponent max `59/80`;
- T4 condition LHS max `51/4 < 15`, global exponent max `71/80`;
- T5 condition LHS max `6`, global exponent max `1`.

Hence **T5 is the unique binding face**. If

`11 alpha + 2 gamma <= 6-delta`,

then

`p5 = 1/4 + (11 alpha + 2 gamma)/8 <= 1-delta/8`,

while the other four terms have a fixed extra margin on this triangle. This independently reproduces the candidate region

`11 alpha + 2 gamma < 6`.

The exact arithmetic is checked by `outputs/G297/checker.py`; it also verifies positivity of all five `H` powers and summability of every `d` power.

## Zero Fourier mode
For `h=0`, the transformed fixed-`d` term has no reciprocal oscillation. The integral `I_{m,n}(0)` is `O(log X)`. Taking absolute values *only for this zero mode* gives

`|S_d^(0)| << (log X) sum_{m~M0} 1/m sum_{n~C} 1 << (Y/d) log X`.

The inherited coprimality and squarefree restrictions only reduce this. Summing `d|N` yields

`sum_{d|N}|S_d^(0)| << Y log X * sum_{d|N}1/d << Y log X loglog(3N)`.

In the certified triangle `gamma<=1/4`; hence this is `o(N/log N)` with an enormous power margin. Thus the zero mode cannot be the endpoint obstruction.

## Dyadic / outer-family aggregation
- nonzero `h` contributes `O(log X)` dyadic `H` blocks, and all are bounded by the top `H` endpoint above;
- the smooth separation of the three-variable Poisson amplitude costs at most `X^eps` after truncating its Fourier series;
- the original `(A,B,Y)` smooth dyadic decomposition and harmless endpoint partitions contribute only polylogarithmically many families;
- the gcd layers have absolutely summable `d^{-s}` with `s>1` termwise.

Therefore no outer-family power erases the `delta/8` saving. For any fixed `delta>0` and sufficiently small theorem/separation `eps`, the aggregate endpoint block is

`O_delta(X^(1-delta/8+eps)) = o(X/log X)`.

## Independent verdict before unblinding
**CERTIFY (independent):** the quotient selector, gcd extraction, Poisson Jacobian `1/m`, reciprocity phase, coefficient norms, all five Wright/BC terms, zero mode, frequency endpoint, divisor layers, and dyadic aggregation are consistent, and they give precisely the open polygon face

`11 alpha + 2 gamma < 6` for `alpha>=1/2`.

The fifth theorem term yields the boundary monomial

`X^(1/4) A^(11/8) Y^(1/4) X^eps`,

matching `11 alpha+2 gamma=6`. On the equality face the method supplies only `X^(1+eps/o(1))` at this level, not a logarithmic saving; the boundary itself is therefore **not certified**.

**OWN EXPONENT LEDGER COMPLETE. Independence lock may now be lifted.**

## Unblinding checkpoint
- G279 unblinded at local workspace time: 2026-08-30T13:34:42+08:00
- This occurred only after the complete independent exponent ledger, zero-mode audit, dyadic aggregation audit, and checker had been written above.


## Post-unblinding comparison with G279
G279 and the independent G297 derivation agree on all structural points that determine the polygon:
- exact integer quotient selector on the congruence `mb == K (mod n)`;
- gcd layer `d|N`, `(m,n)=1`;
- Poisson `1/n` times Jacobian `n/m` = `1/m`;
- reciprocal phase `e(-K h \bar n/m)`;
- `h` is created before any Cauchy loss and has top scale `H~A/d`;
- theorem map `(A_W,M_W,N_W)=(H,Y/d,A/d)`, `theta=-N/d`, `R=1`;
- zero mode `<<(Y/d)log N`;
- fifth term `X^(1/4)A^(11/8)Y^(1/4)` and boundary `11 alpha+2 gamma=6`;
- polylogarithmic dyadic aggregation is harmless with a fixed margin.

### Important term-3 source discrepancy (nonbinding)
The first comparison discrepancy is only in T3:
- G279 follows **Wright Theorem 2.1 as displayed on arXiv v2 p.4**, whose third bracket term is `M^(1/10)/(R^(3/20) A^(1/20) N^(3/20))`. Under our map this gives
  `E3 = 1/4 + (4/5)alpha + (17/20)gamma`, and fixed-d power `d^(-19/10)`.
- Wright's own proof, on arXiv v2 p.7, ends instead with `A^(-3/10)` in that term. That stronger normalization gives
  `E3 = 1/4 + (11/20)alpha + (17/20)gamma`, fixed-d power `d^(-33/20)`.
- Bettin–Chandee's current arXiv PDF, Section 6 p.24, has the pre-simplified `C1` term whose square root is consistent with the stronger `A^(-3/10)` normalization.

Therefore it is too strong to call G279's T3 a false normalization: it uses the **weaker published theorem statement exactly as printed**, which is a valid conservative input. `checker.py` was revised to certify the polygon twice, first from the displayed theorem itself and then from the stronger proof normalization. Both have the same unique binding T5 face.

There is a second bibliographic anomaly worth preserving: Wright p.4 says that `R=1` “is (7.2) of [BC]”, but the current Bettin–Chandee arXiv PDF has equation (7.2) on p.25 as a different two-term, smooth-phase-perturbation bound. The five-term material used by Wright is visible instead in the Bettin–Chandee Section-6 pre-simplified `C1` calculation (p.24) before their later absorptions/symmetrization. This is a **source-numbering/reference mismatch**, not an obstruction to using Wright Theorem 2.1 itself.

### Conservative displayed-theorem ledger
For final certification G297 uses Wright's theorem **as displayed**, avoiding any need to resolve the T3 discrepancy. The five saving conditions are then

1. `7 alpha + 6 gamma < 6`;
2. `9 alpha + 4 gamma < 6`;
3. `16 alpha + 17 gamma < 15`;
4. `20 alpha + 11 gamma < 15`;
5. `11 alpha + 2 gamma < 6`.

On the closed triangle cut out by `alpha>=1/2`, `gamma>=0`, `11 alpha+2 gamma<=6`, the maxima of the left sides are respectively

`5, 11/2, 49/4, 51/4, 6`.

Thus the **displayed theorem alone** certifies the same strict polygon, and only T5 reaches its boundary.

## Primary-source page/number audit
- Bettin–Chandee, arXiv:1502.00769, current PDF:
  - Theorem 1, p.2: arbitrary dyadic coefficients, `(m,n)=1`, fixed nonzero phase parameter;
  - Section 6, p.24: pre-simplified `C1` bound carrying the asymmetric terms relevant to Wright's proof;
  - equation (7.2), p.25: current-PDF numbering does **not** match Wright's “R=1 is (7.2)” sentence.
- Thomas Wright, arXiv:2604.25177v2 (7 Aug 2026):
  - Theorem 2.1, p.4: `M<<N^2`, polynomially bounded `R`, five displayed terms, arbitrary coefficient norms inherited in the definition of `B`;
  - proof of Theorem 2.1, p.7: stronger T3 `A^(-3/10)` normalization.

Local source SHA-256 values used:
- Bettin–Chandee gzip TeX: `2755E3FDBF4F5E12E5EC1763FB3FCFFF2BFC5D5874657E8A105FCE8BC49CBB22`;
- Wright local TeX: `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`;
- G297 task: `1FA308063CBCA74D489A3A9A8F2DEBC0D9412FF37A5ECA36E89C145042E77259`;
- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.

## Final research classification before RESULT
- Quotient-isolating Poisson transform: **CERTIFIED**.
- Exact Poisson Jacobian `1/m`: **CERTIFIED**.
- All five theorem terms from the conservative displayed Wright theorem: **CERTIFIED**.
- Positive endpoint polygon `alpha>=1/2`, `11 alpha+2 gamma<6`: **CERTIFIED with fixed power margin**.
- Equality boundary `11 alpha+2 gamma=6`: **NOT CLOSED** by this theorem; T5 is `X^(1+o(1))`.
- Rest of fixed-target affine two-Möbius core: **OPEN**.
- Goldbach conjecture: **OPEN**.

## Freeze / integrity
- `RESULT.md` frozen at SHA-256 `7a603b5a1d17351d8d3a758d54ba5c9ad3d8fed7d273f9a6f03eb2c04dcba0b5`.
- Sidecar: `outputs/G297/RESULT.sha256`.
- Freeze rule now active: **RESULT.md must not be modified after this point.**

## Final write-scope / validation audit
- Frozen `RESULT.md` SHA-256 was recomputed after freeze and matched exactly: `7a603b5a1d17351d8d3a758d54ba5c9ad3d8fed7d273f9a6f03eb2c04dcba0b5`.
- `outputs/G297/checker.py` was rerun after freeze and passed both the conservative DISPLAYED-THEOREM ledger and the stronger proof-normalization cross-check.
- Final G297 project tree contains exactly four deliberate files: `checker.py`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`.
- Scoped git status reports `?? outputs/G297/`; scoped `git diff --check -- outputs/G297` produced no whitespace-error diagnostics.
- Global workspace status is non-clean with many modified/untracked project files from pre-existing/concurrent activity. Those are outside this child's write set and are not attributed to G297.
- Audit of this child's project-workspace mutation commands: every deliberate project write was under `outputs/G297`. The only mutation outside the Goldbach workspace was the explicitly required LWS durable-session bind/metadata operation in the LWS repository.
- No Lean/lake; no push.

All project artifacts are now final; no further project-workspace writes should occur before durable-child completion.
