# G603 TRACE — hostile source and restoration audit of G598 C0=9/2 / J=5

Date: 2026-08-31
Durable child: `goldbach-g603-260831`
Logical session: `s_62cf6e7b70ac4abbe70e8fcb`

## 0. Scope and protocol

G603 audits G598 and Routes266/271 at fixed adversarial even target `N`. Only the residual-free U1 transition packet and the prescribed-window residual component are under review. No target averaging is introduced. Physical Möbius/kappa signs are not reused after a positive norm. No whole-U1 or Goldbach closure is claimed.

Writes are restricted to `outputs/G603`. No Lean/lake and no push.

## 1. Files and primary sources read

Project inputs:

- `outputs/G598/RESULT.md`
- `outputs/G598/TRACE.md`
- `synthesis/PARENT_ROUTE_266_candidate_U1_cheaper_transition_C0_9over2.md`
- `synthesis/PARENT_ROUTE_271_hostile_certified_U1_transition_explicit_C0_8_J9.md`
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`
- `outputs/G589/RESULT.md` (full Route117 coverage repair)
- `outputs/G588/RESULT.md` (source replay for C0=8/J=9)
- `outputs/G506/RESULT.md`, `G527`, `G528` for grouping, numerator-gcd, and weighted Irving details.

Primary sources reread directly:

1. R. de la Bretèche, F. Dress, G. Tenenbaum, *Remarques sur une somme liée à la fonction de Möbius*, primary TeX `outputs/G598/sources/Sxz.tex`.
2. A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, primary TeX `outputs/G506/sources/irving_kloost_paper2.tex`, especially Lemmas `typeiimax` and `typeiinomax` and the proof of the latter.
3. É. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, primary text `outputs/G362/sources/fouvry_shparlinski_2011.txt`, Lemma 2.1.

Selected hashes at audit time:

- G603 task: `0e72c04534bbcdf9dc4a5e512f480a21f3f7c0374a0638fcbb9c15bc42a9e950`
- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- G598 RESULT: `6f5f967c7e185266d62c4d80923eef21f36dfa8112f15e8a988645b925a8b143`
- G598 TRACE: `90566a3c6c9213c32b257a299c792d69476c48de723d16f05db6045b4207c1fe`
- BDT primary TeX: `f64c5c1fc21ec9281dc7cdd38ab41e5b3cd40fb2bc33e2a119b311c77f0d4e3a`
- Irving primary TeX: `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`
- Fouvry–Shparlinski primary text: `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`
- G589 RESULT: `57bf5752a0b1d76087f2a1fe4587e4034bfff82dec450117bb70638be1566d78`
- Route117: `0327a2ba1c239a9c366b7a7ac6196fef4e1876c20faaa404df8a2d26930dd3ba`
- Route266: `68e3f23b26625b4e72adaace146dc0c7d3110407f1f19710b6ca41e03508bccd`
- Route271: `0a6d4a3e662e794945f9a3be61f56c306ff918d8b9e94ef5dffeb9f48c479f47`

## 2. BDT primary theorem: source PASS

BDT defines

\[
M(n,z)=\sum_{d\mid n,\ d\le z}\mu(d),\qquad
S(x,z)=\sum_{n\le x}M(n,z)^2.
\]

The primary TeX states, at the displayed equation labelled `maj`,

\[
\boxed{S(x,z)\ll x\qquad(x,z\ge1).}
\]

This is exactly the uniform form G598 needs; it is not being extrapolated from the stronger asymptotic, whose range is narrower.

Verdict on the quoted BDT input: **PASS**.

## 3. Exact grouped Vaughan identity and weighted Cauchy

For

\[
B(n)=\sum_{d\ell k=n\atop d\le U,\ \ell\le V}\mu(d)\Lambda(\ell),
\qquad
M(r,U)=\sum_{d\mid r,d\le U}\mu(d),
\]

fixing `ell|n` and grouping the remaining `d,k` gives the exact identity

\[
\boxed{
B(n)=\sum_{\ell\mid n,\ell\le V}\Lambda(\ell)M(n/\ell,U).
}
\]

Since `Lambda(ell)>=0`, weighted Cauchy gives

\[
|B(n)|^2
\le
\left(\sum_{\ell\mid n,\ell\le V}\Lambda(\ell)\right)
\left(\sum_{\ell\mid n,\ell\le V}\Lambda(\ell)M(n/\ell,U)^2\right).
\]

Using `sum_{ell|n} Lambda(ell)=log n`, on `n~P`,

\[
\sum_{n\sim P}|B(n)|^2
\ll
L\sum_{\ell\le V}\Lambda(\ell)S(2P/\ell,U)
\ll
PL\sum_{\ell\le V}\frac{\Lambda(\ell)}\ell.
\]

Chebyshev plus partial summation gives

\[
\sum_{\ell\le V}\frac{\Lambda(\ell)}\ell\ll\log V\ll L,
\]
so

\[
\boxed{\|B\|_2\ll P^{1/2}L.}
\]

This proof uses the exact signed truncated Möbius sum before a positive norm; it does not reuse the sign afterwards.

### Representation-blind external weights

If the theorem-facing coefficient is

\[
\eta_n=w_nB(n),\qquad |w_n|\le C,
\]

then trivially

\[
\|\eta\|_2\le C\|B\|_2.
\]

The important question is whether the actual project localizers can be made such a `w_n`, rather than a weight on an internal representation `d ell k=n`.

The answer is yes in the G598 implementation, with one proof-order clarification:

1. impose Vaughan on the original grouped `n` variable;
2. form the complete `B(n)` before any internal subdivision;
3. perform share/smooth/reciprocity Abel operations on external physical variables;
4. any resulting restriction on `n` is an indicator/bounded weight depending on `n` itself, not on a chosen `(d,ell,k)` representation;
5. deterministic one-count structural masks are likewise functions of the physical integer/fiber and are not duplicated over Vaughan representations.

Thus the BDT cancellation is not destroyed by the external weights used in the audited packet.

Verdict on the `P^(1/2)L` grouped norm: **PASS**.

## 4. Hostile audit of the two-dyad/additive-share reorganization

The exact lift is

\[
ab+mf=N.
\]

G598 dyadizes only `a~A` and `m~M`, and uses a two-term share partition. This eliminates the global `b,f` dyadic counts. The dangerous point is that after imposing a rectangle restriction in both `b` and `f`, the remaining interval of the Poisson variable can be much shorter than the full additive-share envelope. Therefore the sentence “the native interval is always of length `~N/A` or `~N/M`” is too strong if read literally after all Abel truncations.

This does **not** invalidate the estimate. The correct source-level implementation is:

### 4.1 Two-dimensional Abel before the theorem-facing interval estimate

After extracting the one Route125 logarithm, write the normalized lift weight schematically as

\[
G(b,f)=
\frac{\log b\log f}{L\log(mf)}\rho(ab/N)\times(\text{bounded fixed cutoffs}).
\]

On the Route117-covered central domain `mf>=N/L^8` (indeed the maintained cells satisfy the stronger transfer from `N/L^7`),

\[
\log(mf)=L+O(\log L)\asymp L.
\]

Use logarithmic coordinates `u=log b`, `v=log f`. Uniformly on the entire allowed `b,f` ranges,

- `|G|=O(1)`;
- `partial_u G`, `partial_v G` have integrable total variation `O(1)` after the extracted `L`;
- the mixed variation is also `O(1)`;
- the fixed share partition has `O(1)` logarithmic variation because `b partial_b rho(ab/N)=(ab/N)rho'(ab/N)`.

For the non-share part one may check explicitly

\[
\partial_v\frac{uv}{L(\log m+v)}
=
\frac{u\log m}{L(\log m+v)^2},
\]
which integrates to `O(1)` over the whole `v` range because `log m+v=log(mf)\asymp L`. Thus no `b`- or `f`-dyadic logarithm is hidden in the Stieltjes mass.

Two-dimensional Abel therefore expresses the weighted physical sum as an `O(1)`-mass integral of rectangle-restricted sums.

### 4.2 Rectangle restrictions become arbitrary one-dimensional intervals

For fixed `(a,m)`, the equation determines

\[
f=(N-ab)/m.
\]

A rectangle condition

\[
b\le B',\qquad f\le F'
\]

becomes an intersection of linear inequalities in `b`, hence one ordinary interval (possibly empty). There is no representation multiplicity.

### 4.3 Fouvry–Shparlinski interval hypothesis

Primary Lemma 2.1 is explicitly stated **for all integers `a,q`, `q>=1`, and every `Y<Z`**. It does not require an interval of a fixed dyadic length. Thus the post-Abel subintervals are legal; shorter intervals do not require a new dyadic family.

Irving's proof of Lemma 3.2 likewise treats interval endpoints by maxima/partial summation and is uniform under these truncations. Therefore the two-dyad organization is compatible with the source theorem.

### Local wording repair

The rigorous justification is not that every post-Abel interval has full native length. It is the `O(1)` two-variable Stieltjes decomposition plus source uniformity for arbitrary interval endpoints. This is a **proof-order/wording repair with zero exponent cost**.

Verdict on `B_dyad=2`: **PASS WITH LOCAL REPAIR**.

## 5. Irving hypotheses and weighted averaged-modulus coefficient

Irving Lemma 3.2 is printed for bounded coefficient arrays in

\[
W_{a,q}=\sum_{l\sim L}\sum_{m\sim M,(lm,q)=1}
\alpha_l\beta_m e(a\overline{lm}/q).
\]

The project uses a weight `eta_q` on the averaged modulus. G528 already identified the exact source modification: Irving's proof starts with Cauchy over the averaged modulus, and the factor

\[
P^{1/2}(\sum_q|S(q)|^2)^{1/2}
\]
may be replaced exactly by

\[
\|\eta\|_2(\sum_q|S(q)|^2)^{1/2}.
\]

Nothing else in the second factor changes. Replacing the previous divisor-moment norm by the stronger BDT norm is therefore legal.

The exact `eta` improvement is only a logarithmic normalization improvement; it does not alter Irving's power inequalities or any fixed-margin conditions.

## 6. Numerator, gcd, and `c` descents

### 6.1 Irving numerator gcd

The primary proof removes coefficient support coprime to the fixed numerator by writing

\[
a=uvc,
\]

and rescaling the reciprocal variables. On the critical Route205 branch the inherited exponents give reciprocal weights such as

\[
u^{-5/4}v^{-3/2},
\]

which are absolutely summable. The averaged modulus coefficient `eta_n` is not decomposed by this step, so the BDT `L^2` estimate is untouched.

Giant physical primes dividing the material numerator remain the separately fixed-power-small branch already identified by G527/G528.

### 6.2 Route125 outer gcd

The corrected Route125 estimates carry `g^{-9/5}` or `g^{-15/8}`. Restricting the `n` family to a gcd layer cannot increase

\[
\sum |B(n)|^2,
\]

and the outer `g` sum is absolutely convergent against these powers. Thus no new log is introduced by combining BDT with the gcd restoration.

### 6.3 Fouvry–Shparlinski `c` factors

The literal square-root branch contains

\[
\tau(c)\tau((a,c))\log(2c)c^{1/2}.
\]

The two-dyad change does not alter the transition factorization `c=r p_1p_2`. After Irving's final square root this contributes the previously certified `L^{1/2}` completion log and one residual `tau(r)`. For unrestricted squarefree `r`, its first moment costs `L^1`; for an exactly prescribed fixed-`J` prime residual, `tau(r)=2^J` is constant.

No sign is reused after these positive bounds.

Verdict on all binding descent/restoration layers: **PASS**.

## 7. Transition `Z` restoration

For each transition dyad,

\[
\mathcal T(Z)\ll NZ^{-1/4}\times(\text{log factors})+N^{1-c_\beta}.
\]

The transition scales are geometric, so

\[
\sum_{j\ge0}2^{-j/4}<\infty.
\]

Hence the `Z` family costs `L^0`. The local two-dyad repair above does not introduce any `Z`-dependent Stieltjes mass.

Verdict: **PASS**.

## 8. Full maintained Route117 coverage

Route117/G238 proves, for every fixed endpoint exponent `A_ep`, that the physical pre-lift residual may be restricted to

\[
x,y>N/L^{A_{ep}+4}
\]
with error `O(NL^{-A_ep})`.

Taking `A_ep=3` gives

\[
x,y>N/L^7,
\qquad O(N/L^3)=o(N/L).
\]

Under the exact Route125 lift, `x=ab`, `y=mf`. On factor-two `a,m` cells (and any rectangle restriction in `b,f`), the relevant arithmetic scale products satisfy

\[
AB>N/(4L^7),\qquad MF>N/(4L^7)>N/L^8
\]
for large `L`.

Therefore the G598 central convention covers every maintained additive-share cell of the residual-free U1 transition/equality packet after the certified endpoint deletion. It does not cover unrelated U1 survivor faces or beta endpoints.

Verdict: **PASS**.

## 9. Recomputed logarithmic ledgers

Unrestricted central transition:

\[
\frac12
+1
+1
+2
+1
-1
=\boxed{9/2}.
\]

The terms are respectively F–S completion log, unrestricted residual first moment, BDT-improved `eta` norm, two arithmetic dyads, Route125 lift, and giant-prime density.

For exactly `J` prescribed macroscopic prime windows, remove the unrestricted residual `+1` and insert `-J`:

\[
\frac12+1+2+1-1-J
=\boxed{7/2-J}.
\]

Thus

\[
J=4\mapsto -1/2,
\qquad
J=5\mapsto -3/2.
\]

At `Z=1`, `J=5` gives `NL^{-3/2}=o(N/L)`, while the displayed direct `J=4` estimate is insufficient.

The independent checker in `outputs/G603/checker.py` confirms the rational arithmetic and finitely tests the grouped Vaughan identity. The finite test is diagnostic only.

## 10. Final hostile verdict

### C0=9/2

**PASS WITH A LOCAL PROOF-ORDER/WORDING REPAIR.** The BDT source, exact grouping, weighted Cauchy, representation-blind coefficient implementation, two-dyad restoration, numerator/gcd/c descents, transition-Z summation, and Route117 coverage all survive. The only needed repair is to justify the removed `b,f` dyads through two-dimensional Abel plus arbitrary-interval source uniformity, rather than by claiming every post-Abel interval retains full long-share length.

### Prescribed-window J=5

**PASS WITH THE SAME LOCAL REPAIR.** The density `L^{-J}` remains valid only for the deterministic one-count component with exactly `J` primes in fixed prescribed positive-power windows. Under that scope, `J=5` gives exponent `-3/2` and is sufficient; `J=4` is not proved sufficient by this ledger.

### Scope

This does not prove the unrestricted transition nucleus is deleted, does not cover freely moving `J` prime scales, does not close whole U1, and does not prove Goldbach.

Goldbach remains **OPEN**.
