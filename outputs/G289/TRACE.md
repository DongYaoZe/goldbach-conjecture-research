# G289 TRACE — BV/BDH/dispersion interfaces for convolution coefficients

## Scope and protocol

- Durable child: `goldbach-g289-260830`.
- New Goal-mode logical session: `s_7c04966a26012cab3ed78ecf` (run `r_222b935c2698ed5a29712ca2`).
- Bound with `python -m lws child-bind-session goldbach-g289-260830 --session-id s_7c04966a26012cab3ed78ecf` from the LWS repo.
- Task packet: `tasks/G289.md`.
- Write scope: only `outputs/G289` in the Goldbach workspace. The mandatory LWS registry/session mutation occurs in the separate LWS repo.
- No Lean/lake. No push. No sibling RESULT/TRACE was named as an independent duplicate by G289.
- Fixed even Goldbach target is denoted below by `N0` to avoid collision with theorem variables usually called `N`.

## Source fingerprints

All source files below were read independently from the workspace, not inferred from sibling conclusions.

- `00_RESEARCH_PROTOCOL.md`: SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G289.md`: SHA-256 `cb8987e803e3bfde1470f5f07d20576d8cac3ce95bee4f654d05d8c771e455cf`.
- Motohashi 1976 PDF, `literature/motohashi_1976_induction_BV.pdf`: SHA-256 `c07db13f6ae4750e8fff4fb7122f2a44374669ca484cafd1151b4b3e370f096c`.
- Fouvry–Radziwiłł 2018 TeX, `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`: SHA-256 `6206814742ed079d75742556d0a214f3e8db97419aa813d4c0cb4e6acb052cb7`.
- Maynard 2020 source archive, `literature/maynard_2006.08250_source.tar`: SHA-256 `c7ad67993081a9901ae8c7a6c2d6641afab3b3e645bb1dbf2cdfcb73f0550af0`.
- Lichtman 2023 source archive, `literature/lichtman_2309.08522_source.tar`: SHA-256 `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.
- Wright 2026 TeX, `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`: SHA-256 `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`.

Web copies of the primary arXiv papers were also checked for theorem numbering/page placement. In particular: Fouvry–Radziwiłł Corollary 1.1 is on printed p. 3; Maynard Proposition 5.1 is on printed p. 8, Proposition 5.2/5.3 on p. 9, and Lemma 10.7 on p. 27; Lichtman Theorem 1.7 is on printed p. 4 and Proposition 3.1 on p. 9.

## Parent target retained

G289 does not need another combinatorial decomposition. The parent state has already isolated the issue. At the schematic level the surviving centered Route111/117/121 obstruction is

\[
\mathcal H(N_0)
 = \sum_{a,b} w(a,b;N_0)\,\mu(a)\mu(N_0-ab)\log b,
\]

with the already-certified square-root Möbius-BV collar and Type-I pieces removed. The precise support/selector may vary by branch, but the diagnostic facts required by the task are stable:

1. `N0` is one fixed even target, not averaged.
2. One Möbius sign is on `a`; the other is on the reflected affine form `N0-ab`.
3. Surviving pieces can be highly unbalanced, so a purely balanced-Type-II model is not adequate.
4. A localization-stable argument must survive the `q=1` atom; on selector-retained shares the `q>R` correction coefficients disappear termwise.
5. The desired aggregate error scale is `o(N0/log N0)`.

The research question is therefore not “is there a BV theorem with a large enough modulus exponent?” but “does an exact primary theorem accept the coefficient geometry after all legal changes of variables?”

## T1 — Motohashi 1976: convolution closure at classical BV level

Primary source: Y. Motohashi, *An Induction Principle for the Generalization of Bombieri's Prime Number Theorem*, Proc. Japan Acad. 52 (1976), pp. 273–275.

On p. 273 Motohashi defines three properties for an arithmetic function `f`:

- divisor-type pointwise growth `(A)`;
- small-conductor nonprincipal character cancellation `(B)`;
- the Bombieri-type maximal discrepancy property `(C)`
  \[
  \sum_{q<x^{1/2}(\log x)^{-B}}
  \max_{y<x}\max_{(q,l)=1}|E(y;q,l;f)|
  =O_A(x(\log x)^{-A}),
  \]
  where
  \[
  E(y;q,l;f)
   =\sum_{n\le y\atop n\equiv l\ (q)}f(n)
   -\frac1{\varphi(q)}\sum_{n\le y\atop(n,q)=1}f(n).
  \]

Theorem 1 (p. 273): if `f` and `g` have `(A),(B),(C)`, then their multiplicative convolution `f*g` also has them. On p. 274 the proof discussion explicitly says the obstacle from imprimitive characters seen in Chen's argument does not appear in their procedure.

### Interface audit

This is a genuine reusable positive theorem for HB/Vaughan pieces that have become honest Dirichlet convolutions of *fixed* arithmetic functions. It also shows why merely saying “convolutions are OK under BV” is too coarse for G289. The theorem input is `f(n),g(n)` independent of the residue and target. The reflected coefficient `mu(N0-ab)` is not a function of the product `ab` which can be separated as `f*g`, and after the substitution `m=N0-ab` the other sign becomes `mu((N0-m)/b)`, which depends on both the modulus/slope `b` and the fixed target.

Thus Motohashi closes ordinary convolution algebra, but does not close the fixed-target affine two-Möbius object.

Nonprimitive residues: property `(C)` itself is stated only for `(q,l)=1`. The paper's imprimitive-character remark concerns character induction inside the proof, not an extension of the final discrepancy to arbitrary non-coprime residue classes.

## T2 — Fouvry–Radziwiłł 2018: unbalanced convolution dispersion

Primary source: É. Fouvry and M. Radziwiłł, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672, Corollary 1.1, printed p. 3.

Their Definition 1 says a sequence `beta_n` is Siegel–Walfisz if, for some integer `k` and every `A`, uniformly in `x>=2`, `q>|a|>=1`, `r>=1`, `(a,q)=1`,

\[
\sum_{x<n\le2x\atop n\equiv a(q),(n,r)=1}\beta_n
=\frac1{\varphi(q)}\sum_{x<n\le2x\atop(n,qr)=1}\beta_n
+O_A(\tau_k(r)x(\log x)^{-A}).
\]

Corollary 1.1: for divisor-bounded `alpha_m,beta_n` on dyadic ranges `m~M,n~Ns`, with `beta` Siegel–Walfisz and `MN_s/2 <= x <= 4MN_s`, the dyadic modulus discrepancy

\[
\sum_{Q\le q\le2Q\atop(q,a)=1}
\left|\sum_{x<mn\le2x\atop mn\equiv a(q)}\alpha_m\beta_n
-\frac1{\varphi(q)}\sum_{x<mn\le2x\atop(mn,q)=1}\alpha_m\beta_n\right|
\ll_A x(\log x)^{-A}
\]

holds under any of:

1. `exp((log x)^eps) <= Ns <= Q^(-11/12) x^(17/36-eps)` and `1<=|a|<=x/12`;
2. `exp((log x)^eps) <= Ns <= x^(7/90-eps)`, `Q<=x^(53/105-eps)`, `1<=|a|<=x/12`;
3. `exp((log x)^eps) <= Ns <= x^(101/630-eps)`, `Q<=x^(53/105-eps)`, `1<=|a|<=(x/4)^(eps/1000)`.

Case (i) reaches `Q <= x^(1/2+1/66-O(eps))` when the SW factor is tiny.

### Interface audit

Positive: this accepts highly unbalanced *multiplicative* HB/Vaughan blocks, so unbalancedness by itself is not fatal.

Negative 1 — coefficient geometry: the coefficient product is `alpha_m beta_n`, with both sequences chosen before the modulus sum. It does not allow `beta` to be replaced by `mu(N0-mn)` or by a quotient-dependent sequence varying with `q`/slope.

Negative 2 — large fixed residue: if one tries to encode the Goldbach target as the residue `a=N0` at a product scale `x~N0`, then `|a|<=x/12` fails. Thus this theorem cannot simply be applied with the natural Goldbach-sized residue even before the reflected-sign problem is addressed.

Negative 3 — primitive only: every displayed modulus is restricted by `(q,a)=1`.

No exceptional modulus set and no smooth-modulus restriction occur in Corollary 1.1; the restriction is on coefficient SW quality, support lengths, and residue size.

## T3 — Wright 2026: improved Fouvry–Radziwiłł range, same structural interface

Primary source: Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, local arXiv:2604.25177 source.

Wright explicitly quotes Fouvry–Radziwiłł Corollary 1.1, then proves a partially-fixed-denominator Kloosterman improvement and records an improved unbalanced-convolution corollary. With `X~M Ns`, divisor-bounded `alpha,beta`, and `beta` Siegel–Walfisz, the same multiplicative progression discrepancy is `O_A(X log^{-A}X)` provided, e.g.,

1. `exp((log X)^eps) <= Ns <= Q^(-33/28) X^(17/28-eps)` and `1<=|a|<=X/12`;
2. `Ns <= X^(7/90-eps)`, `Q<=X^(45/89-eps)`, `1<=|a|<=X/12`;
3. `Ns <= X^(101/630-eps)`, `Q<=X^(45/89-eps)` with the much smaller residue range in case (iii).

Wright's dispersion theorem later in the source is still a theorem for
`Delta(alpha,beta,M,Ns,Q,a)` and assumes `1<=|a|<=X/3`, `M>Q(MNs)^eps`, `M>Ns>D^10`; it improves the quantitative Kloosterman terms but not the coefficient geometry.

### Interface audit

This strengthens the length/modulus ledger and is relevant to genuinely unbalanced Vaughan/HB pieces. It does not permit the large natural residue `a=N0~X`, and more importantly does not permit the reflected coefficient `mu(N0-ab)`. Hence it does not change the G289 obstruction.

## T4 — Maynard 2020: uniform residues, Type II convolutions, and BDH

Primary source: James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250.

### Definition 1 / equation (4.1), printed p. 8

Maynard's Siegel–Walfisz condition is uniform over every `d,q,(a,q)=1` and allows divisor-type `d` loss. The paper explicitly notes that `alpha_n=mu(n)` satisfies this condition.

### Proposition 5.1, printed p. 8

Let `QR=x^(1/2+delta)`, `NM~x`, and

\[
x^{6\delta}(\log x)^C\le R\le x^{1/10-3\delta}(\log x)^{-C},
\]
\[
Qx^{2\delta}(\log x)^C\le N\le x^{1/2-3\delta}(\log x)^{-C}.
\]

For divisor-bounded `alpha_n,beta_m`, with `alpha` SW,

\[
\sum_{q\sim Q}\sum_{r\sim R}\sup_{(a,qr)=1}
\left|\sum_{n\sim N,m\sim M}\alpha_n\beta_m
\left(1_{nm\equiv a(qr)}-\frac{1_{(nm,qr)=1}}{\phi(qr)}\right)\right|
\ll_A x(\log x)^{-A}.
\]

The theorem is genuinely uniform over reduced residue classes. Proposition 5.2 (printed p. 9) gives a three-factor modulus variant near `N~x^(2/5)`. Proposition 5.3 (p. 9) handles a more balanced window but constrains the residue modulo part of the factorized modulus. The paper itself notes that Propositions 5.1 and 5.2 do not handle fully balanced `N,M~x^(1/2)`.

### Lemma 10.7, printed p. 27: BDH-type estimate

If `alpha_n` is SW and `|alpha_n|<=tau(n)^B`, then for any `A` there is `C(A,B)` such that, for `Q<N/(log N)^C`,

\[
\sum_{q\le Q}\tau(q)^B
\sum_{b\bmod q\atop(b,q)=1}
\left|\sum_{n\sim N}\alpha_n
\left(1_{n\equiv b(q)}-\frac{1_{(n,q)=1}}{\phi(q)}\right)\right|^2
\ll_{A,B}N^2(\log N)^{-A}.
\]

### Interface audit

This source proves two important points.

First, *fixing `N0` is not automatically fatal*: Proposition 5.1 takes a supremum over all reduced residue classes. If the target is merely used as a residue `a=N0 mod qr`, no average over `N0` is required.

Second, even a strong BDH second moment does not solve the parent core. For a fixed slope `b`,

\[
\sum_a \mu(a)\mu(N_0-ab)
\]

can be rewritten with `m=N0-ab` as a progression `m≡N0 (mod b)`, but the coefficient becomes

\[
\mu(m)\,\mu((N_0-m)/b),
\]

so it depends on both the modulus `b` and the quotient. Lemma 10.7 requires one fixed SW sequence `alpha_m` before summing over moduli and residues. There is no legal identification.

If instead Cauchy is applied before this substitution, the square creates off-diagonal correlations such as

\[
\mu(N_0-a_1b)\mu(N_0-a_2b),
\]

coupled to `mu(a1)mu(a2)`. That is precisely another two-Möbius correlation, not the one-sequence AP discrepancy in Lemma 10.7. The arbitrary `A` in BDH would be quantitatively sufficient *if* the interface matched, but it does not.

Maynard's displayed estimates are primitive-residue estimates. The quoted propositions/lemma do not provide a nonprimitive residue extension. Their modulus restrictions are convenient factor sizes, not a smooth-modulus hypothesis, and there is no exceptional-modulus deletion in the propositions used here.

## T5 — Lichtman 2023: triply well-factorable weights and large residues

Primary source: Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.

### Definitions 1.3 and 1.4, printed p. 3

A sequence `lambda_q` is well-factorable of level `Q` if for every `Q=Q1 Q2` it can be written `lambda=gamma1*gamma2` with 1-bounded `gamma_i` supported on `q_i<=Q_i`. Triply well-factorable means the analogous statement for *every* factorization `Q=Q1 Q2 Q3`.

This is a condition on the **modulus weight** `lambda_q`, not on an arbitrary coefficient inside the progression sum.

### Theorem 1.7, printed p. 4

For triply well-factorable `lambda_q`, fixed `a!=0`, and the spectral exponent `theta`, Lichtman proves level

\[
\vartheta=\frac{5-4\theta}{8-6\theta}-\varepsilon
\]

uniformly for `|a|<x^eps`. More importantly for Goldbach-sized residues, with

\[
\vartheta_1=\frac{5-\theta}{8}-\varepsilon
\]

he proves

\[
\sup_{0<|a|<x^{1+\varepsilon}}
\sum_{q\le x^{\vartheta_1}\atop(a,q)=1}\lambda_q
\left(\pi(x;q,a)-\frac{\pi(x)}{\phi(q)}\right)
\ll_{A,\varepsilon}x(\log x)^{-A}.
\]

With Kim–Sarnak `theta<=7/32`, `vartheta_1=153/256-eps≈0.597-eps`.

Thus a fixed Goldbach target `a=N0` is permitted when the prime/product scale is `x~N0`; there is no need to average `N0`.

### Proposition 3.1, printed p. 9

Let `NM~x`, `x^eps<=N<=x^(1/3+eps)`, `|a|<x^alpha`, and let `lambda_q` be triply well-factorable with

\[
Q\le x^\vartheta,\quad
\vartheta=\min\left(\frac{5-4\theta}{8-6\theta},\frac{5-\alpha\theta}{8}\right)-50\varepsilon.
\]

For divisor-bounded `alpha_n,beta_m`, with `alpha` SW and supported on `P^-(n)>=z0`, the signed `lambda_q`-weighted multiplicative convolution discrepancy over any interval `I⊂[x,2x]` is `O_{A,B0}(x log^{-A}x)` uniformly in the stated residue range.

### Interface audit

This is the strongest positive fixed-target message in the ledger. Fixed `N0` can be carried as a residue, and even a residue of the same size as the summation scale can be legal. Therefore any no-go statement blaming “lack of target averaging” alone would be false.

But the theorem still needs:

1. a multiplicative product congruence `nm≡a mod q`;
2. coefficient sequences `alpha_n,beta_m` independent of `q` and of the residue after they are chosen;
3. a triply well-factorable *modulus weight* `lambda_q`;
4. a SW/rough-supported factor in Proposition 3.1;
5. reduced residues `(a,q)=1`.

The Route111/121 hard `q=1` atom receives no averaging benefit from factorability. If one tries to reinterpret the slope `b` as the modulus, the quotient coefficient `mu((N0-m)/b)` changes with that modulus. No `lambda_b` factorization can turn that quotient-dependent Möbius sign into an admissible fixed coefficient sequence.

Lichtman's Goldbach application is an upper-bound sieve application; it does not prove the binary Goldbach conjecture and does not provide cancellation for the fixed-target two-Möbius correlation.

## Fixed-N audit in one line per theorem

- Motohashi Theorem 1: fixed target may be used as a reduced residue, but inputs must be fixed multiplicative arithmetic functions; reflected sign fails this.
- Fouvry–Radziwiłł Cor. 1.1: fixed residue is allowed only with `|a|<=x/12` (or much smaller), so `a=N0~x` is not legal; reflected sign also fails coefficient separation.
- Wright 2026: improved ranges, but still `|a|<=X/12` in the main corollary and `|a|<=X/3` in its dispersion theorem; reflected sign still fails.
- Maynard Prop. 5.1: full supremum over reduced residue classes, so `a=N0` is legal as a residue. Fixed target is not the obstruction; modulus-dependent quotient coefficient is.
- Lichtman Thm. 1.7/Prop. 3.1: explicitly permits `|a|` up to `x^(1+eps)` at level `153/256-eps` (current spectral input), so `N0` can be fixed and Goldbach-sized. Again the reflected coefficient is the obstruction.

## Quantitative ledger toward `o(N0/log N0)`

Write `L=log N0`. Consider any legal dyadic HB/Vaughan multiplicative block with product scale `X~N0`. All the theorems above that supply an `O_A(X(log X)^(-A))` discrepancy are **quantitatively more than strong enough** after finitely/polylogarithmically many decompositions.

A conservative bookkeeping template is:

- `O(L^2)` dyadic boxes;
- an extra `O(L)` from a `log b` coefficient or partial summation;
- `O(L^C0)` from bounded combinatorial/HB divisor coefficients.

Then a theorem with arbitrary `A` contributes

\[
O\!\left(N_0 L^{-A+C_0+3}\right).
\]

Choosing `A>C0+4` gives `o(N0/L)`. Therefore the missing issue is **not** the size of the log saving.

The same applies to Maynard Lemma 10.7 after a legitimate Cauchy step: its `N^2 L^{-A}` second moment becomes `N L^{-A/2}` after square root, and arbitrary `A` easily absorbs fixed/polylog losses. But the Cauchy-expanded G289 coefficient is not the lemma's one-sequence discrepancy, so the saving cannot legally be imported.

For unbalanced blocks, Fouvry–Radziwiłł and Wright show that a short SW factor as small as `exp((log X)^eps)` can still support beyond-square-root modulus dispersion. Thus the presence of highly unbalanced surviving sectors is not by itself a quantitative barrier. The barrier is whether one Möbius factor can be placed into a theorem slot independently of the affine complement. It cannot.

## Failed rewrites / no-free-lunch checks

### A. Treat `b` as a modulus

For fixed `b`, put `m=N0-ab`. Then `m≡N0 (mod b)` and

\[
\sum_a \mu(a)\mu(N_0-ab)
 = \sum_{m\equiv N_0\ (b)}
   \mu(m)\mu((N_0-m)/b)
\]

(up to the transformed interval). The first factor `mu(m)` is SW, but the second is a quotient coefficient depending on the modulus `b`. This is not a Fouvry–Radziwiłł/Maynard/Lichtman coefficient system.

### B. Treat `ab` as a product variable

Let `n=ab`. Then the reflected sign is `mu(N0-n)`, but the coefficient attached to `n` from the divisor representations contains sums of `mu(a)log b`. The resulting sequence depends on the additive reflection `N0-n`; it is not the multiplicative convolution discrepancy `alpha*beta` in the cited theorems. If one recombines completely, one returns to the prime-selector / prime–Möbius face rather than obtaining a new BV input.

### C. Apply Cauchy and BDH

Cauchy removes the sign only by creating off-diagonal products of two reflected Möbius values. The theorem target becomes a family of two-Möbius affine correlations, not a square of a fixed SW AP discrepancy. The loss is structural, not merely quantitative.

### D. Use well-factorability of a modulus weight

Well-factorability permits one to split a prescribed `lambda_q` for every factorization of its level. It does not assert that an arbitrary function of a quotient `(N0-m)/q` is factorable, nor does it create an average when `q=1`. The selector's isolated `q=1` atom is therefore a decisive test: any theorem used after ordinary q-localization must already control the fixed-target two-Möbius slice there.

### E. Ignore nonprimitive residues

All selected statements are formulated for reduced residue classes. One may separately split by `d=(q,N0)` in applications when the rest of the coefficient system permits it, but this is not a theorem supplied by these statements. More importantly, `q=1` is primitive and already contains the hard core, so better nonprimitive bookkeeping cannot solve G289.

## Reusable positive interface distilled

A future child may safely use the following rule.

> **Multiplicative-convolution BV/dispersion rule.** Suppose after exact identities a dyadic term is literally
> \[
> D(a;q)=\sum_{m\sim M,n\sim N_s}\alpha_m\beta_n
> \left(1_{mn\equiv a(q)}-\frac{1_{(mn,q)=1}}{\phi(q)}\right),
> \]
> where `alpha,beta` are chosen independently of `q,a`, divisor-bounded, and one has the required SW property. Then Motohashi supplies classical BV convolution stability; Maynard supplies uniform structured-modulus Type-II estimates in his stated factor ranges; Fouvry–Radziwiłł/Wright supply unbalanced beyond-square-root estimates in their stated short-factor/residue ranges; Lichtman supplies triply-well-factorable signed modulus-weight estimates, including a large-residue regime. Arbitrary logarithmic savings from these theorems survive any fixed/polylog HB/Vaughan bookkeeping.
>
> The rule may **not** be invoked when a coefficient has the form `mu(N0-mn)` or `mu((N0-m)/q)`, because then the coefficient sequence depends on the fixed affine complement and/or on the modulus. Nor may a theorem whose only averaging source is the modulus sum be used to estimate an isolated `q=1` atom.

## First frozen obstruction

The first unsupported object remains the fixed-target affine two-Möbius correlation represented schematically by

\[
\sum_{a,b}w(a,b;N_0)\mu(a)\mu(N_0-ab)\log b,
\]

or any equivalent `q=1`/selector-localized slice that keeps both Möbius signs coupled. Current BV/BDH/dispersion results audited here estimate multiplicative AP discrepancies for fixed coefficient sequences; they do not supply an every-fixed-`N0` affine two-Möbius theorem.

Therefore G289 yields a **no-go certificate for direct application**, together with a reusable positive theorem interface for the ordinary convolution pieces. It does not prove Goldbach.

## Goldbach status

**OPEN.**

## Finalization evidence

- `RESULT.md` frozen after substantive review; no edits after the digest below.
- Frozen RESULT SHA-256: `04f179c17be9ecccdc30d69b6d0132589f319f8b5f03a908cf0996cf2fe0a8c6`.
- Required RESULT headings verified: Verdict; Averaging source; Fixed-N audit; Quantitative ledger; Primary-source ledger; Reusable statement; Goldbach OPEN.
- Workspace-scope check restricted to `outputs/G289`: Git reports only `?? outputs/G289/`; recursive file count is exactly 2 (`TRACE.md`, `RESULT.md`).
- Session tool history contains no workspace write outside `outputs/G289`; all other workspace operations were reads/searches/hash/status commands. The separately required LWS bind/completion operations mutate only the LWS durable registry in its own repo.
- No Lean/lake and no push were run.
