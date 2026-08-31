# G691 TRACE — Fourier/dispersion attack on H4 sparse progression

Date: 2026-08-31
Durable child: `goldbach-g691-260831`
Logical session: `s_d5610f1720c19e066a48aca5`

## 0. Task fence

Task: attack the exact H4 two-Liouville standard-shift packet through Fourier detection of its macroscopic progression selector, determinant averaging, reciprocity or dual large sieve; either obtain a fixed-log saving or produce a sharper no-go/minimal new theorem.

Constraints obeyed:

- one fixed adversarial even Goldbach target throughout;
- no target averaging used positively;
- no Chowla conjecture assumed;
- every physical Möbius/Liouville/root-number/kappa sign is retained until an explicitly positive norm; no spent sign is reused;
- no Lean/lake;
- no push;
- writes only under `outputs/G691`;
- G690 sibling RESULT/TRACE deliberately not read.

Fresh Goal-mode logical session was started and bound successfully to `goldbach-g691-260831`.

## 1. Sources and provenance

Project sources read directly:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
c6dbd9d99d267aa0a641cb36366633443649cb239bc5151951342892d9547eab  tasks/G691.md
d6a0f1992a75998bed0c6fee2df9d61a6ba739a79b79e7f1b1a49942deb17ee8  tasks/G691_PROMPT.txt
32e90abbd4508c430e4cb5ca6de556ed30f26d4e4e7fc44362c8bc4b5549e3ae  Route331
2bcca8b5f1ba00a3b042d2589a4b6724efca8defb9ec08156c220c709a9a21d6  Route340
2403bf398d40d3713ae31e738cc6ab6f55ab36795d1a603735b65c7c58c44a4d  outputs/G681/RESULT.md
0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b  outputs/G647/RESULT.md
b38c3d166c3a15a32529c789dda56621f4bb6dbcd64ead4bb66d91db984e2318  outputs/G668/RESULT.md
```

The following context was also inspected in G647/G681 traces to verify the physical kernel and scale bookkeeping, but no sibling future result was imported.

Primary literature read directly:

```text
ba99bc4457271d44286d4455e83b4a3a770efd7039a6e0a7f0bec08379ccbfcb
literature/baier_sparse_large_sieve_0508417/sparse1.tex
```

Baier's paper states the classical `(N+Q^2)Z` large sieve, records Elliott's optimistic `(N+QS)Z` sparse-moduli conjectural scale, and proves its own more conditional general sparse-moduli estimates. G691 uses `(N+QS)Z` only as an intentionally over-optimistic no-go benchmark, never as a theorem.

No external theorem is used positively to prove a new cancellation estimate.

## 2. Certified starting packet

One hard H4 state has

\[
K_0=K/e,
\qquad
T\asymp Y/(dK),
\qquad
\mathfrak S_{d,e}=K_0T^2.
\]

Endpoints satisfy

\[
E'=E+ar,
\qquad
n'=n-kr,
\]

\[
kE+an=kE'+an'=c_2,
\]

and

\[
En'-E'n=-c_2r.
\]

Route331 gives

\[
g=(E,E'),\quad h=(n,n'),\quad (g,h)=1,\quad r=ghs,
\]

with large `g,h` and logarithmically thin primitive `s` already deleted before signs are spent.

G681 gives the exact cross-Liouville identity

\[
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2r),
\qquad M=En'.
\]

For fixed `E,r`,

\[
k=\kappa+aj,
\qquad
\kappa\equiv c_2\bar E\pmod a,
\]

\[
q_{E'}=(c_2-\kappa E')/a,
\qquad
n'=q_{E'}-E'j,
\]

\[
M=Eq_{E'}-EE'j.
\]

The physical kernel is carried as `V_{E,r}(j)`; no free replacement sign is introduced.

## 3. New exact reduction: the true selector is modulo `E'`

Compute

\[
a q_{E'}=c_2-\kappa E'\equiv c_2\pmod{E'}.
\]

Since `(a,E')=1`,

\[
q_{E'}\equiv c_2\bar a\pmod{E'}.
\]

Thus, with `x=n'`,

\[
\boxed{x\equiv b_{E'}:=c_2\bar a\pmod{E'}.}
\]

This is equivalent to the original `M mod EE'` class once `M=Ex` and the physical `k/j` interval are retained.

Unit support is automatic: if a prime divided `x` and `E'`, then the endpoint equation `kE'+ax=c_2` would force it to divide `c_2`, contradicting the inherited target-coprime mask. Hence `(x,E')=1`.

This opens both additive and multiplicative character detection at the endpoint modulus.

## 4. Exact coordinate trade / no-free-lunch

The same substitution gives

\[
\lambda(M)\lambda(M+c_2r)
=\lambda(E)\lambda(x)\lambda(Ex+c_2r).
\]

Thus one can have:

- standard additive shift `M -> M+c_2r` with progression step `EE'`; or
- smaller selector modulus `E'` with growing affine second factor `Ex+c_2r`.

One cannot obtain both the standard shift and the reduced modulus merely by a change of variables.

Grouping by fixed `E'` confirms the cycle. On a selected `x`,

\[
k=(c_2-ax)/E'
\]

is fixed, while `E=E'-ar` varies. The second endpoint becomes

\[
n=(c_2-kE)/a,
\]

so the inner `E/r` family is exactly the old growing-affine Liouville pair

\[
\lambda(E)\lambda((c_2-kE)/a).
\]

Hence common-modulus grouping reconstructs Route308/G647 rather than deleting it.

## 5. Exact Fourier expansion

Transport the physical kernel to `W_{E,r}(x)` and put

\[
F_{E,r}(x)=\lambda(E)\lambda(x)\lambda(Ex+c_2r)W_{E,r}(x).
\]

For `q=E'` and `b_q=c_2\bar a mod q`, the packet is

\[
P_{E,r}=\sum_{x\equiv b_q(q)}F_{E,r}(x).
\]

Exact additive orthogonality gives

\[
P_{E,r}
=\frac1q\sum_{h\bmod q}e_q(-hb_q)
\sum_xF_{E,r}(x)e_q(hx).
\]

The `h=0` piece is

\[
P^{(0)}_{E,r}=q^{-1}\sum_xF_{E,r}(x),
\]

which is a dense growing-affine two-Liouville average and is not automatically small.

The nonzero-frequency sparse discrepancy is

\[
D_{E,r}
=\frac1q\sum_{h\ne0}e_q(-hb_q)
\sum_xF_{E,r}(x)e_q(hx).
\]

This separates the H4 problem into dense arithmetic cancellation plus sparse-selector discrepancy.

## 6. New exact reciprocity cleanup

Use

\[
\bar a/q+\bar q/a\equiv1/(aq)\pmod1.
\]

Then

\[
e_q(-hc_2\bar a)
=e_a(hc_2\bar q)e(-hc_2/(aq)).
\]

Since `q=E+ar≡E mod a`, `\bar q≡\bar E mod a`. Hence

\[
\boxed{
 e_q(h(x-b_q))
 =e_a(hc_2\bar E)
  e\left(\frac{h(ax-c_2)}{a(E+ar)}\right).
}
\]

The target residue phase is therefore independent of `r`; all live `r` dependence remains in the reciprocal denominator, the Liouville affine factor and the physical kernel.

This is a genuine simplification but not a saving.

## 7. Exact Parseval no-go

For `S_h=\sum_xA_xe_q(hx)`, finite Fourier orthogonality gives

\[
q^{-1}\sum_h|S_h|^2
=\sum_{u\bmod q}\left|\sum_{x\equiv u(q)}A_x\right|^2.
\]

Thus Cauchy/Parseval in `h` merely replaces the prescribed residue by total positive residue-class energy. Any Liouville sign erased there cannot be reused later.

## 8. Optimistic sparse-large-sieve scale test

Fix `E` and one unsaved dyadic `r` block. Split the sign/orient endpoints so the detected modulus `q=E'` is comparable to at least the endpoint displacement; in particular on a block of `S` actual `r` values the physical denominator scale `Q` is not smaller than the modulus-family size except for any separately proved support sparsity.

Let `J` be the selected progression length. The ambient `x` length is `N_x~QJ`.

Grant the favorable fiction that every `r` uses one common 1-bounded sequence, and grant the ideal Elliott/Baier energy `(N_x+QS)Z` with `Z~N_x`. Fourier Cauchy has coefficient-square mass `S/Q`. The resulting bound is

\[
\sqrt{SQJ(J+S)}.
\]

The trivial selected-point scale is `SJ`, and the squared ratio is

\[
\frac{Q(J+S)}{SJ}.
\]

On the actual macroscopic dyadic geometry this has no forced negative power of `log N`; in the natural unsaved blocks it is critical or worse. The real G691 sequence is `r`-dependent, so this optimistic common-sequence test understates the difficulty.

The original `M` coordinate has the larger modulus `EE'` and is strictly worse for coefficient-blind dual large sieve.

Diagnostic numerical ratios for the balanced toy scales were all >=1 in the reduced coordinate and macroscopically worse in the full standard-shift coordinate; these were algebra checks only.

## 9. Primitive determinant grouping

Exact gcd identities sharpen the obstruction:

\[
g=(E,E')=(E,r)
\]

because `(a,E)=1`, and

\[
h=(n,n')=(n,r)
\]

because `(k,n)=1`.

The second identity means `h` depends on the inner `n/j` coordinate. Therefore

\[
s=r/(gh)
\]

is not a pure outer `(E,r)` variable after reversing to the sparse-progression coordinate. Exact grouping by `s` requires retaining an additional inner gcd selector.

Since the hard cleanup already makes `g,h` polylogarithmic while `s` is macroscopic, this exact split changes the denominator only by polylog factors and does not create a generic fixed-log cancellation mechanism.

## 10. Direct-r cancellation attempt after reciprocity

After (6), fixed `(E,x,h)` would expose a factor of the form

\[
\lambda(Ex+c_2r)
 e\left(\frac{h(ax-c_2)}{a(E+ar)}\right).
\]

It is tempting to sum in `r` first. This is not presently a source-legal simplification:

- the Liouville argument moves in an arithmetic progression with step `c_2`, which is a fixed-target descendant and is not assumed small;
- the physical kernel and support also depend on `r`;
- treating the Liouville coefficient as arbitrary 1-bounded destroys any oscillatory cancellation one hoped to extract from the reciprocal phase;
- Cauchy in `r` spends the relevant endpoint sign and creates a new two-`r` Liouville correlation.

No positive theorem is asserted here.

## 11. Minimum theorem exposed

Define

\[
\Delta_{E,r}
=
\sum_{x\equiv b_q(q)}F_{E,r}(x)
-q^{-1}\sum_xF_{E,r}(x).
\]

The exact selector-specific successor theorem is any fixed-log estimate

\[
\sum_{(E,r)\in\Omega_{d,e}}\Delta_{E,r}
\ll
\mathfrak S_{d,e}L^{-\eta}
\]

for some fixed `eta>0`, with the true physical kernel/masks retained.

Equivalently one may target the reciprocity-twisted nonzero-frequency form

\[
\sum_{E,r}\frac1{E'}\sum_{h\ne0}
 e_a(hc_2\bar E)
 \sum_xF_{E,r}(x)
 e\left(\frac{h(ax-c_2)}{aE'}\right).
\]

A BDH-type second-moment theorem for these exact discrepancies would be stronger and reusable.

The full H4 aggregate additionally requires a compatible fixed-log estimate for the dense zero-frequency sum

\[
\sum_{E,r}\frac{\lambda(E)}{E'}
\sum_x\lambda(x)\lambda(Ex+c_2r)W_{E,r}(x).
\]

G691 therefore separates the missing arithmetic into a dense affine term and a true sparse-selector discrepancy.

## 12. Finite diagnostics

An exact finite checker generated 94,787 coprime affine configurations and verified:

- endpoint integrality;
- determinant `En'-E'n=-c_2r`;
- standard shift `M+c_2r=E'n`;
- full `M mod EE'` class;
- reduced `n' mod E'` class;
- the reciprocity phase identity for every sampled Fourier frequency.

189,574 selected/off-class Fourier delta tests passed.

The finite calculations are diagnostic only; the identities have direct algebraic proofs.

## 13. Final classification

- exact modulus drop `EE' -> E'`: `proved_lemma`;
- unit residue: `proved_lemma`;
- standard-shift/small-modulus trade: `proved_lemma`;
- Fourier principal/discrepancy split: `proved_lemma`;
- reciprocity target-phase cleanup: `proved_lemma`;
- Parseval residue-energy identity: `proved_lemma`;
- coefficient-blind generic large sieve supplies H4 log saving: `NO`;
- primitive determinant is a free outer averaging coordinate after reversal: `NO`;
- signed sparse discrepancy theorem: `open`;
- dense affine two-Liouville term: `open`;
- H4: `open`;
- Goldbach: `open`.
