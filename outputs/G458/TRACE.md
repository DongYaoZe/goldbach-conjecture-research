# G458 TRACE — blind hostile duplicate of G455 Irving fixed-positive-power first-high extension

Date: 2026-08-30
Durable child: `goldbach-g458-260830`
Logical session: `s_2109bb4b39e5aca938dca83b`
Run: `r_e59a4e55d56b1e447b131742`
Status: independent blind hostile duplicate. Goldbach remains OPEN.

## 0. Protocol, task decoding, and isolation

Read `00_RESEARCH_PROTOCOL.md`. `tasks/G458.md` contains an embedded NUL and was classified as binary by the generic file reader; it was decoded independently as UTF-8-SIG without modification.

The task requires a blind duplicate of G455. Before freezing `PROVISIONAL.md`, I did **not** read:

- `outputs/G455/RESULT.md` or `TRACE.md`;
- any `synthesis/PARENT_ROUTE_196*` file.

Blind inputs read independently:

- Route166: `synthesis/PARENT_ROUTE_166_certified_postroot_QR_reflected_prime_endpoint_import.md`;
- Route179: `synthesis/PARENT_ROUTE_179_hostile_certified_size_biased_first_high_collapse.md`;
- imported Route166 proof base in the independent workspace: `outputs/I28B/RESULT.md`, `outputs/I29B/{RESULT,TRACE}.md`, and the relevant CRT/Poisson section of `outputs/I29D/RESULT.md`;
- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, primary PDF at `outputs/G419/sources/irving_1301.6372.pdf`.

Primary Irving PDF SHA-256:

`e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.

`outputs/G458` was absent and scoped Git status empty before the first write.

The blind derivation was written to `PROVISIONAL.md`, then SHA-256 hashed and set read-only **before** any G455/Route196 read.

Frozen provisional SHA-256:

`b261811307464f732d531373f88d95cf9b94d3b9d11e30aa2ee4d0434b9869b8`.

Only after that freeze did I read G455 and Route196. Their theorem, normalization, nonprimitive audit, and polygon agree with the blind derivation; no mathematical correction was required.

No Lean/lake and no push.

## 1. Starting Route179/166 packet

Route179 exactly sums the low-prefix recursion and gives the first-high decomposition with theorem-facing long coefficient

\[
b_u(n)=\mu(n)H_R(n)^{-u},
\]

uniformly in `u>=0`, with only `O(1)` prime-weighted dyadic mass in `u`. Its weighted-Möbius all-residue BV theorem keeps the principal packet arbitrary-logarithmically small on the required macroscopic blocks.

For fixed positive-power scales write

\[
P=N^\alpha,\qquad S=N^\nu,
\qquad \alpha>1/2,\quad \nu>0.
\]

After the original Route166 low-divisor/target-gcd normalization, the physical equation is

\[
d_1pb+\ell_1s=N',
\]

with `d_1=N^{o(1)}`. Cauchy in `ell_1`, whose length is

\[
L\asymp N/S,
\]

forces

\[
s_1\equiv s_2\pmod{d_1}.
\]

The natural second-moment target is

\[
T_0\asymp N^2/L=NS.
\]

## 2. Exact CRT / Poisson theorem-facing coordinate

For `s_1!=s_2`, `p_1!=p_2`, the certified Route166 CRT phase is

\[
\frac{\rho}{d_1p_1p_2}\equiv
\frac{N'}{d_1p_1p_2s_1}
+N'\frac{s_1-s_2}{d_1}
 \frac{\overline{p_1s_2}}{s_1p_2}
\pmod1
\]

up to the already-certified trivial integral term.

Poisson modulus/prefactor/frequency are

\[
d_1p_1p_2,
\qquad
\frac{L}{d_1P^2},
\qquad
\boxed{H\asymp d_1P^2/L=d_1P^2S/N}.
\]

Fix `(d_1,s_2,h)` and set

\[
\boxed{q=s_1p_2}.
\]

The nonflat reciprocal term becomes exactly

\[
e_q(a(q)\overline{p_1}),
\]

with

\[
a(q)\equiv
hN'\frac{s_1-s_2}{d_1}\overline{s_2}\pmod q.
\]

The numerator is allowed to vary with `q` because Irving Theorem 1.1 places `max_{(a,q)=1}` inside the modulus average.

The separate flat phase has total variation `O(1)` on `p_1~P` even at the top material frequency. Irving's primary proof itself removes `log p` by partial summation and handles dyadic product restrictions by Fourier analysis after Vaughan's identity. Thus the inherited fixed-share smooth weight can be attached with only `N^{o(1)}` / polylogarithmic loss.

## 3. `q=s_1p_2` uniqueness and subset legality

Inside the final polygon, `S` and `P` are separated by a fixed positive power, so `s_1~S` and `p_2~P` are disjoint prime scales. Consequently every product `q=s_1p_2` has a unique such factorization.

The products occupy `[SP,4SP]`, which is split into `O(1)` standard dyadic `q` blocks. The desired semiprime family is a subset of Irving's full nonnegative modulus sum. Therefore it is legal to bound the subset by

\[
\sum_{q\sim SP}\max_{(a,q)=1}|S_q(a;P)|.
\]

On the unequal-giant main sector `(p_1,q)=1` automatically.

## 4. Irving primary theorem and exact restoration

Irving Theorem 1.1 states, for

\[
Q^{3/2}\ge x\ge Q^{2/3},
\]

that

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
\left(Q^{5/4}x^{5/8}+Qx^{9/10}+Q^{7/6}x^{13/18}\right)Q^\varepsilon.
\]

Use

\[
Q=SP=N^{\alpha+\nu},\qquad x=P=N^\alpha.
\]

For each fixed `(d_1,s_2,h)`, Irving already sums the `s_1,p_2` modulus family and the prime variable `p_1`. Restoring the remaining polynomial families gives

\[
\frac{L}{d_1P^2}\cdot S\cdot H
\asymp S,
\]

with the low-divisor factor only subpower. Hence

\[
T_{\rm off}^{\rm prim}
\ll N^{o(1)}S B_I(SP,P),
\]

where

\[
B_I(Q,P)=Q^{5/4}P^{5/8}+QP^{9/10}+Q^{7/6}P^{13/18}.
\]

Comparing with `T_0=NS`, it suffices that every term in `B_I` be `N^{1-c}`.

The exact exponents are

\[
E_1=\frac{15\alpha+10\nu}{8},
\qquad
E_2=\frac{19\alpha+10\nu}{10},
\qquad
E_3=\frac{34\alpha+21\nu}{18}.
\]

Thus the literal Irving region is

\[
15\alpha+10\nu<8,
\quad
19\alpha+10\nu<10,
\quad
34\alpha+21\nu<18.
\]

For `alpha>1/2`, the first inequality is redundant. The effective region is therefore

\[
\boxed{19\alpha+10\nu<10,
\qquad
34\alpha+21\nu<18.}
\]

The two boundaries meet at

\[
\boxed{(\alpha,\nu)=(30/59,2/59)}.
\]

Equivalently,

\[
0<\nu<
\begin{cases}
(18-34\alpha)/21,&1/2<\alpha\le30/59,\\
(10-19\alpha)/10,&30/59\le\alpha<10/19.
\end{cases}
\]

The new zero-height endpoint is `alpha<10/19`.

Irving's lower theorem-range condition is

\[
\alpha\ge2\nu.
\]

The effective polygon itself forces `nu<1/21` and hence `2nu<alpha` for `alpha>1/2`; no extra range wall is introduced. The upper theorem range is automatic.

## 5. Nonprimitive numerator layers

The primitive numerator can fail only through

\[
hN'\frac{s_1-s_2}{d_1}.
\]

### `p_2` layer

Throughout the polygon, `S<P` and `H<P` by fixed powers. Hence `p_2` divides neither `h` nor `(s_1-s_2)/d_1`. The only bad case is `p_2|N'`. Since `p_2>sqrt N`, there is at most one such giant prime. Fixing it and bounding the `p_1` family trivially yields second moment

\[
\ll N^{o(1)}S^2P,
\]

whose ratio to `NS` is `SP/N=N^{\alpha+\nu-1}`, power-small in the Irving polygon.

### `s_1` layer

For distinct primes and `d_1<s_1`, one has `s_1` not dividing `(s_1-s_2)/d_1`. Thus only `s_1|h` or `s_1|N'` remain.

If `s_1|h`, write `h=s_1h_1`; the phase descends to modulus `p_2`, and the frequency family loses exactly a factor `S`. Irving at `Q=P,x=P` has worst source exponent `P^{19/10+o(1)}`, requiring only `19alpha<10`, already implied by the main polygon.

If `s_1|N'`, the fixed target has at most `log N/log S=O(1/nu)` primes from that dyadic block. The same modulus-`p_2` Irving estimate applies.

Thus no nonprimitive layer shrinks the main polygon and no target average is introduced.

## 6. Principal and inherited easy sectors

The principal term remains under Route179's weighted-Möbius BV and is not reopened by Irving.

The other Route166 families remain easier on every compact strict Irving cell:

- `h=0`: centered hard/mean zero density cancels pointwise;
- `s_1=s_2`: diagonal `N S^{-1/2+o(1)}` is fixed-power small;
- `p_1=p_2`, `s_1!=s_2`: primitive hard-hard vanishes, mean pieces have `1/P` gain;
- hard-mean/floor families have ratio `N^{alpha+nu-1+o(1)}`;
- squarefree `s|ell` correction gains a fixed `S^{-1}` shortening;
- a giant prime dividing `N'` is a singleton family;
- fixed-share endpoint and quotient errors remain power-small;
- low-divisor, Mellin/tensor and `u` families cost only `N^{o(1)}` after the fixed Irving reserve.

No old Route166 inequality reappears beyond `17/33`.

## 7. Exact gain over Route166

Old Route166 fixed-power polygon:

\[
33\alpha+36\nu<17,
\qquad
\alpha+\nu<8/15.
\]

New Irving envelope strictly contains it in the relevant post-root sector.

Useful exact values:

- at `alpha=1/2`: old `nu<1/72`, new `nu<1/21`;
- at old wall `alpha=17/33`: new `nu<7/330`;
- old/new zero-height wall difference:
  \[
  10/19-17/33=7/627.
  \]

A clean external witness is

\[
(\alpha,\nu)=(13/25,1/100).
\]

It lies outside Route166, while Irving exponents are

\[
79/80,
\quad499/500,
\quad1789/1800.
\]

## 8. Independent checker and one repaired diagnostic

`CHECKER.py` verifies exact rational exponent algebra and the theorem-facing main reciprocal-phase orientation.

Final output:

```text
OK: rational Irving polygon checks on 610 strict grid cells
OK: corner=30/59,2/59; right endpoint=10/19; old/new width=7/627
OK: witness (13/25,1/100) exponents=79/80,499/500,1789/1800
OK: exact Route166 main reciprocal phase -> q=s1*p2 Irving orientation on 5000 finite cases
```

An initial checker version tried to test the **entire** Route166 CRT formula and mistakenly interpreted the notation of the separate flat term as a modular inverse. That diagnostic failed. The analytic derivation did not use that interpretation. I corrected the checker to test precisely the theorem-facing main reciprocal identity actually used by G458; the corrected test passed 5000 exact cases. This tooling/debug event is retained here rather than hidden.

Finite checks are evidence only; the infinite theorem uses the displayed exact algebra plus Irving Theorem 1.1.

## 9. Post-freeze hostile comparison

Only after the provisional freeze did I read:

- `outputs/G455/RESULT.md`, SHA-256 `01ef069247d9be8b2588e5cf4e269a46b707f631f5716ae0f17375199a8b7811`;
- `outputs/G455/TRACE.md`, SHA-256 `9c919629ab847c277b4da8d8800b3108cdba5b5f207129cf90a2cec332760285`;
- `synthesis/PARENT_ROUTE_196_I30_Irving_positive_power_extension_candidate.md`, SHA-256 `4e412a1596bda63dbb96982b76e800ecf485d85cada4ae0272c7559d9b829f0c`.

G455 independently has the same q-orientation, material-frequency cancellation, three Irving inequalities, effective envelope, corner, endpoint, nonprimitive descent, and easy-sector audit. No discrepancy was found.

Therefore G458 supplies the blind hostile duplication requested by Route196.

## 10. Classification before final freeze

- exact `q=s_1p_2` theorem-facing reorientation: `proved_lemma` from certified Route166 CRT algebra;
- uniqueness/subset legality: `proved_lemma`;
- material-frequency restoration: `proved_lemma`;
- Irving theorem input: `literature`;
- effective polygon and active boundaries: `proved_lemma` conditional only on the literature theorem + inherited hostile-certified Route166/179 setup;
- nonprimitive layers: `proved_lemma` / inherited singleton counting;
- principal/easy sectors: inherited hostile-certified inputs, rechecked against the enlarged polygon;
- G455 agreement: independent hostile duplicate certification;
- Goldbach: `open`.

Goldbach remains **OPEN**.

## 11. Final freeze and scope record

After full RESULT readback and corrected checker rerun:

- Blind `PROVISIONAL.md` remained read-only and unchanged at SHA-256 `b261811307464f732d531373f88d95cf9b94d3b9d11e30aa2ee4d0434b9869b8` before and after G455/Route196 comparison.
- `RESULT.md` was frozen read-only and was not modified afterward.
- Frozen RESULT SHA-256: `4641fc342185220192a9b95ed510967e666921627a18e47c84946e61c82bf3b0`.
- `RESULT.sha256` stores the same digest.
- Pre-write scoped status for `outputs/G458` was empty and the directory was absent.
- Pre-freeze checker, RESULT structural audit, provisional invariant check and `git diff --check -- outputs/G458` all passed.
- Intended final child-owned file set: `CHECKER.py`, `CHECKER.txt`, `PROVISIONAL.md`, `PROVISIONAL.sha256`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`.
- All Goldbach-workspace writes by this child targeted `outputs/G458`; required LWS bookkeeping occurs in the separate LWS repository/state.
- No Lean/lake and no push were used.

The frozen RESULT is ready for durable completion reference `sha256:4641fc342185220192a9b95ed510967e666921627a18e47c84946e61c82bf3b0`.
