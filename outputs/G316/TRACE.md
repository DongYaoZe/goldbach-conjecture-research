# G316 TRACE — delta method / geometry-of-numbers legal-average audit

Date: 2026-08-30
Durable child: `goldbach-g316-260830`
Logical session: `s_43e15e20daaca797f31c3df1`
Goal plan: `3a5930fb5ee44147bd233bf7dffef6da`

## 1. Protocol and task initialization

1. Started a **new** Local Shell durable logical session in Goal mode.
2. Bound it to the durable child with
   ```powershell
   $env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g316-260830 --session-id s_43e15e20daaca797f31c3df1
   ```
3. Read `00_RESEARCH_PROTOCOL.md` and `tasks/G316.md`.
4. Honored the constraints: no Lean/lake, no push, no shared synthesis edits, all child writes confined to `outputs/G316`.

No sibling RESULT/TRACE files were used. The task did not name an independent duplicate whose output could be read; project context was taken from parent synthesis files only.

## 2. Parent sources read

Task-required current synthesis:

- `PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md`
- `PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`
- `PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`
- `PARENT_ROUTE_119_Baker_exterior_exact_gap.md`
- `PARENT_ROUTE_120_selector_zero_moment_but_first_log_moment_revives.md`
- `PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`
- `PARENT_ROUTE_122_quantitative_polynomial_uniformity_near_miss.md`
- `PARENT_ROUTE_123_actual_selector_first_log_moment_boundaryization_candidate.md`
- `PARENT_ROUTE_124_quotient_isolating_BC_endpoint_region_candidate.md`
- `PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`
- `PARENT_ROUTE_126_wave1_live_obstruction_map.md`

Relevant earlier comparison routes:

- `PARENT_ROUTE_107_completion_faces_return_original_obstruction.md`
- `PARENT_ROUTE_113_giant_prime_cofactor_completion_no_go.md`
- `PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`
- `PARENT_ROUTE_090_high_high_short_factor_second_moment_target.md`

The operative parent constraints extracted were:

- ordinary selector/slope localization exposes the `q=1` / `b=2` hard atom;
- positive Cauchy/BDH before using both signs is not permitted as a hidden step;
- coordinate changes count as progress only if they create a new theorem-facing averaging family or a new saving region;
- Route124 has a complete BC endpoint polygon, while Route125 has a central off-zero BC bridge but leaves zero mode and unbalanced regions;
- the hard interface remains a fixed-target two-Möbius affine family.

## 3. Primary source audit

### 3.1 Heath-Brown delta method

Fetched and read the primary Oxford Research Archive PDF of:

D. R. Heath-Brown, *A New Form of the Circle Method, and its Application to Quadratic Forms*, J. reine angew. Math. 481 (1996), 149–206.

Temporary local PDF SHA-256:

`1183e4e349e80e8e3c7e0a99dc13d4c234ab609c9fcf1b85a00f4da8519d6814`

Exact items checked:

- Theorem 1, printed p. 3: delta-symbol formula, `c_Q=1+O_N(Q^{-N})`, support and size properties of `h`.
- Theorem 2, printed p. 4: full polynomial zero-counting transform; second formula uses full Poisson only for infinitely differentiable `w`.
- Section 2, printed p. 13 onward: definition of smooth weight and `C(S)` derivative controls.
- Lemma 4, printed pp. 20–21: for small second argument `h(x,y)` is constant in `y`, size `O(x^{-1})`, with exact derivative bounds.
- Lemma 5, printed p. 21: rapid cancellation when `x` is small relative to the second argument.

Important task consequence: Theorem 1 can be inserted coefficientwise while retaining Möbius signs. Theorem 2 cannot be used as a black box with `mu(a)mu(y)` placed inside its smooth weight.

### 3.2 Bettin–Chandee

Fetched and read primary arXiv PDF:

S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769v1 (2015), later Adv. Math. 328 (2018), 1234–1262.

Temporary local PDF SHA-256:

`439665281e775e8369e222c959f2cad0221aa57dc7d1338efdae1c99029d7f20`

Exact items checked:

- Theorem 1, printed p. 2: arbitrary three coefficient sequences, `(m,n)=1`, nonzero real phase parameter, two explicit terms and conductor factor.
- Remark 1, printed p. 3: controlled smooth perturbation of the reciprocal phase.
- Corollary 1, printed p. 4: determinant equation, two smooth-variable weights, two arbitrary coefficient sequences, ratio parameter `R`, and error with `(eta R)^{3/2}`.

The introduction explicitly says Theorem 1 improves the DFI arbitrary-coefficient Kloosterman-fraction bound. Thus a BC exponent failure suffices for the DFI comparison actually made in RESULT.md.

### 3.3 Limited recent-source search

Queried the arXiv API with combinations of `delta method`, `Kloosterman`, `Möbius`, `bilinear`, and `Kuznetsov`. This was a targeted check rather than an exhaustive literature review. It did not surface a newer fixed-target theorem matching the exact G316 two-Möbius delta family. No claim of exhaustive nonexistence is based on this search.

## 4. Exact transformation derived

Start from the smooth dyadic block
\[
S_{A,B,Y}(N)=\sum_{ab+y=N}\mu(a)\mu(y)(\log b)W_AW_BW_Y,
\qquad AB\asymp N,
\]
and set `Q=sqrt(N)`.

Insert Heath-Brown Theorem 1 with `n=ab+y-N`. Then, for fixed `(a,y,q)`, Poisson only in `b`. With
\[
F_{a,y,q}(t)=(\log t)W_B(t/B)h(q/Q,(at+y-N)/Q^2),
\]
Poisson gives the exact congruence `ell == -r a (mod q)`.

The resulting exact arithmetic factor was checked algebraically:

- if `(a,q)=1`, `r=-ell*inverse(a) (mod q)` and the nonzero phase is
  `e_q(-ell inverse(a)(y-N))`;
- at `ell=0`, the congruence is possible iff `q|a`, and summing over primitive `r` gives the Ramanujan sum `c_q(y-N)`.

This is the central reusable identity in RESULT.md.

## 5. Why the average is genuinely new

The modulus just created is the **delta modulus**, not Route118's selector modulus. No `N` average was introduced. Therefore it passes the first task test: the averaging family is intrinsic to an exact identity at one fixed target.

It is also not just full divisor completion from Routes107/113, because only the smooth `b` variable is Poissoned and the Möbius coefficients remain outside.

## 6. The first exact obstruction

The `ell=0` component is exactly
\[
1_{q|a}c_q(y-N),
\]
so the reciprocal phase disappears. In particular `q=1,ell=0` is present for every `a`.

This is not asserted to equal Route121's selector atom; the coordinates are different. The point is narrower and exact: an off-zero Kloosterman theorem cannot by itself estimate the complete delta identity.

The small delta moduli must also be restored. Heath-Brown Lemma 4 allows `h(q/Q,.)` to be of size `O(Q/q)` near the zero set, so the top modulus normalization cannot simply be extended uniformly to `q << Q`.

## 7. Top-delta Bettin–Chandee exponent ledger

At the square-root block
\[
A\asymp B\asymp q\asymp Q=N^{1/2},
\]
with `|N-y|~N`, `q/Q~1` makes the delta weight uniformly smooth.

The derivative scale in `b` is `B^{-1}`, hence significant nonzero dual frequencies satisfy `|ell|=N^{o(1)}` after rapid Fourier truncation.

For one fixed `y`, the normalized Fourier integral depends smoothly on `(a/A,q/Q)` on a fixed compact box. Using Heath-Brown Lemma 4 for derivative control, a fixed-box Fourier expansion separates this amplitude into products of `a`- and `q`-coefficients with only `N^epsilon` total loss. This closes the coefficient-hypothesis gap before BC is invoked.

In the clean `(a,q)=1` sector, for one fixed `y`, BC Theorem 1 has:

- denominator-variable length `N^{1/2}`;
- inverse-variable length `N^{1/2}`;
- frequency length `N^{o(1)}`;
- coefficient norms `N^{1/4}`, `N^{1/4+o(1)}`, `N^{o(1)}`;
- conductor factor `N^{o(1)}` because `|N-y|/(Aq)~1`;
- delta/Fourier prefactor `B/Q^2=N^{-1/2}`.

Exact rational exponent calculation:

- first BC term: `19/40`;
- second BC term: `7/16`.

After absolute summation over `Y=N^gamma` only **after** the BC theorem, the clean sector is
`N^(19/40 + gamma + eps)` and is power-saving for `gamma<21/40`.

At `gamma=1`, this becomes `N^(59/40+o(1))`, so the hard macroscopic family is not approached.

### Attempt to retain the y sign in the BC frequency

Set `x=ell(N-y)`. The coefficient norm can be at most about `(H Y)^{1/2}N^{o(1)}`, but the support magnitude is `H N`, not `H Y`.

At the root the optimistic exponents become

- `E1=33/40+gamma/2`;
- `E2=15/16+gamma/2`.

At `gamma=1`, these are `53/40` and `23/16`. This is worse than the fixed-`y` treatment.

## 8. Direct determinant test

Formal determinant representation:
\[
\det\begin{pmatrix}b&-1\\y&a\end{pmatrix}=N.
\]

BC Corollary 1 is printed for positive dyadic variables, so for a negative result I granted the reflection needed to allow the `-1` coordinate. If the extension were invalid, the route fails even earlier.

Assignment:

- `M1=B`, `N2=A`;
- `M2=1`, `N1=Y`;
- `AB~N`.

Then
\[
R\asymp N/Y+Y/N.
\]
For `A=N^alpha`, `Y=N^gamma`, the restored BC determinant error exponent is
\[
E_det=17(\alpha+\gamma)/20+\max(\alpha,\gamma)/4+3(1-\gamma)/2.
\]

A short exact-rational Python check and a piecewise analytic minimization both give
\[
\min_{\alpha\in[1/2,1],\gamma\in[0,1]}E_det=61/40
\]
at `(alpha,gamma)=(1/2,1)`.

The Python check was run through Local Shell `run_python`; no file was created in the project. It also confirmed:

- top-delta fixed-y exponents `19/40`, `7/16`;
- threshold `gamma<21/40`;
- collapsed-y root constants `33/40`, `15/16`.

## 9. Kuznetsov / large sieve classification

No Kuznetsov theorem was invoked. The exact post-Poisson object is an incomplete reciprocal-fraction sum, not a complete Kloosterman sum. Completing a Möbius variable would create modulus-dependent transformed coefficients/full dual length, matching the Route125 completion warning.

No positive Cauchy/BDH/large-sieve step was used to obtain a claimed saving. This avoids the Route126 positive-quadraticization trap.

## 10. Mathematical classification

- Exact Heath-Brown delta insertion: `literature` + exact substitution.
- One-variable Poisson identity: `proved_lemma`.
- Coprime reciprocal phase and zero Ramanujan layer: `proved_lemma`.
- Clean top-delta coprime off-zero BC sector for `gamma<21/40`: `literature-dependent proved local lemma`.
- Full delta-method closure: `open` / negative with current audited theorem interface.
- Direct determinant BC route: `proved_lemma` no-go, exponent `>=61/40` even after granting the sign extension.
- Goldbach: `open`.

## 11. Temporary files and final cleanup

Primary PDFs/text extracts were temporarily stored under `outputs/G316/sources` solely for source audit. Their SHA-256 values are recorded above. This temporary directory is to be removed before final write-scope validation, leaving only:

- `outputs/G316/RESULT.md`
- `outputs/G316/TRACE.md`

No push was performed.

Final frozen `RESULT.md` SHA-256: `d895e874d9cf693af68fc680a1b1f722a1a8ed58d9530d71c9d3faf3f718ab5d`.
Final file-set validation found exactly `outputs/G316/RESULT.md` and `outputs/G316/TRACE.md`; RESULT was marked read-only.
