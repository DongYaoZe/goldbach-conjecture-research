# G603 RESULT — hostile audit of G598 C0=9/2 / prescribed-window J=5

Date: 2026-08-31  
Durable child: `goldbach-g603-260831`  
Logical session: `s_62cf6e7b70ac4abbe70e8fcb`

## Verdict

**PASS WITH ONE LOCAL PROOF-ORDER / WORDING REPAIR.**

The numerical conclusions of G598 survive hostile source and restoration audit:

\[
\boxed{
\mathcal T_{\rm trans}^{\rm central}(Z)
\ll
NZ^{-1/4}(\log N)^{9/2}+N^{1-c_\beta}
}
\]

on the maintained residual-free U1 transition packet, and for the deterministic one-count component with exactly `J` primes in fixed prescribed positive-power windows,

\[
\boxed{
\mathcal T_J^{\rm central}(Z)
\ll_J
NZ^{-1/4}(\log N)^{7/2-J}+N^{1-c_\beta}.
}
\]

Hence

\[
\boxed{C_0=9/2}
\]

and

\[
\boxed{J=5\text{ is sufficient, while the displayed }J=4\text{ bound is not}.}
\]

The repair is not numerical. G598 should not justify the two-dyad implementation by saying that every post-Abel Poisson interval still has full length `~N/A` or `~N/M`. After rectangle truncation an interval can be shorter. The legal argument is instead:

1. perform the coupled `b,f` weights by two-dimensional Abel/Stieltjes summation with `O(1)` total variation after extracting the single Route125 logarithm;
2. each rectangle restriction becomes one ordinary interval of the Poisson variable under `ab+mf=N`;
3. Fouvry–Shparlinski Lemma 2.1 is explicitly uniform for **every** interval `Y<Z`, and Irving's proof is uniform under the same endpoint truncations.

This repairs the proof without restoring any `b`- or `f`-dyadic logarithmic family.

Goldbach remains **OPEN**.

---

## 1. BDT source and grouped Vaughan coefficient: PASS

The primary de la Bretèche–Dress–Tenenbaum TeX defines

\[
M(n,z)=\sum_{d\mid n,d\le z}\mu(d),
\qquad
S(x,z)=\sum_{n\le x}M(n,z)^2,
\]

and states the uniform estimate

\[
\boxed{S(x,z)\ll x\qquad(x,z\ge1).}
\]

This is exactly the source statement used by G598.

For

\[
B(n)=\sum_{d\ell k=n\atop d\le U,\ell\le V}
\mu(d)\Lambda(\ell),
\]

grouping at fixed `n` gives the exact identity

\[
\boxed{
B(n)=\sum_{\ell\mid n,\ell\le V}
\Lambda(\ell)M(n/\ell,U).
}
\]

Because `Lambda>=0`, weighted Cauchy yields

\[
|B(n)|^2
\le
(\log n)
\sum_{\ell\mid n,\ell\le V}
\Lambda(\ell)M(n/\ell,U)^2.
\]

Summing over `n~P`, applying BDT, and using

\[
\sum_{\ell\le V}\frac{\Lambda(\ell)}\ell\ll\log V\ll L
\]

gives

\[
\boxed{
\|B\|_2\ll P^{1/2}L.
}
\]

No sign is used again after this positive norm.

---

## 2. Representation-blind weights: PASS

The BDT theorem does **not** permit arbitrary weights inside

\[
M(n/\ell,U)=\sum_{d\mid n/\ell,d\le U}\mu(d).
\]

G598 is legal because it does not insert any such internal weight. Vaughan is grouped first at the physical product `n`; all share, smooth, reciprocity, gcd and structural localizers are then treated as bounded external weights/restrictions depending on `n` and other physical variables, not on a chosen representation `d ell k=n`.

Thus the theorem-facing coefficient has the form

\[
\eta_n=w_nB(n),
\qquad |w_n|\le C,
\]

or a restriction thereof, and therefore

\[
\boxed{\|\eta\|_2\ll P^{1/2}L.}
\]

The deterministic one-count selector is also representation-blind; it is not summed once for each Vaughan representation.

---

## 3. Two-dyad/additive-share reorganization: PASS after local repair

G598 keeps dyadic localization only in

\[
a\asymp A,\qquad m\asymp M,
\]

and uses

\[
ab+mf=N.
\]

The point requiring hostile repair is the treatment of `b,f` without global dyads.

After extracting one Route125 logarithm, the relevant normalized weight is schematically

\[
G(b,f)=
\frac{\log b\log f}{L\log(mf)}
\times\text{fixed share/smooth factors}.
\]

Route117 coverage gives `mf>N/L^8` on every maintained cell, so

\[
\log(mf)\asymp L.
\]

In logarithmic coordinates the total one- and two-variable variation of `G` over the entire allowed `b,f` ranges is `O(1)`. For example

\[
\partial_{\log f}
\frac{(\log b)(\log f)}{L\log(mf)}
=
\frac{(\log b)(\log m)}{L\log(mf)^2},
\]

whose integral is uniformly bounded. The fixed share partition likewise has `O(1)` logarithmic variation.

Two-dimensional Abel therefore reduces the weighted packet to an `O(1)`-mass family of rectangle-restricted sums. For fixed `(a,m)`, a rectangle in `(b,f)` becomes one interval in `b` (or symmetrically `f`) because `f=(N-ab)/m`.

Fouvry–Shparlinski's primary Lemma 2.1 is stated for arbitrary `Y<Z`; no factor-two or prescribed interval length is required. Irving's source proof also accommodates endpoint truncation through the same maximal/partial-summation mechanism.

Therefore no `b` or `f` dyadic count must be restored:

\[
\boxed{B_{\rm dyad}=2.}
\]

The local repair is simply to use this exact Abel-plus-arbitrary-interval justification instead of the stronger but unnecessary claim that every post-Abel interval itself remains of full long-share length.

---

## 4. Irving/Fouvry–Shparlinski source hypotheses: PASS

Irving Lemma 3.2 is used with a fixed material numerator and an averaged modulus. The project places the grouped coefficient on that averaged modulus. The source proof begins with Cauchy over the modulus family, so the unweighted factor `P^{1/2}` is legally replaced by

\[
\|\eta\|_2.
\]

The remaining second-moment argument is unchanged.

Fouvry–Shparlinski Lemma 2.1 contributes the literal critical term

\[
\tau(c)\tau((a,c))\log(2c)c^{1/2}.
\]

After Irving's final square root this supplies the certified `L^{1/2}` completion factor. For unrestricted squarefree residual `r`, its first divisor moment contributes another `L`; for prescribed fixed-`J` prime residual, `tau(r)=2^J` is constant.

No printed `Q^epsilon` is converted into an invented fixed log exponent.

---

## 5. Gcd, numerator and descent restoration: PASS

The BDT improvement does not alter the already-certified descents.

- Route125 outer gcd layers retain powers such as `g^{-9/5}` and `g^{-15/8}`, giving absolutely convergent restoration.
- Restricting the `n` family to a gcd/divisibility layer cannot increase `sum |B(n)|^2`.
- Irving's arbitrary-numerator support removal writes the numerator as `a=uvc`; on the critical branch the resulting reciprocal powers such as `u^{-5/4}v^{-3/2}` are absolutely summable.
- The averaged-modulus coefficient `eta_n` is untouched by that numerator decomposition.
- Giant physical primes dividing the material numerator remain a separately fixed-power-small branch.

Thus the binding gcd/numerator budget remains

\[
\boxed{L^0.}
\]

---

## 6. Transition-Z restoration and Route117 full coverage: PASS

Every transition dyad carries `Z^{-1/4}`, hence

\[
\sum_{j\ge0}2^{-j/4}=O(1),
\]

so the `Z` restoration costs no logarithm.

For additive shares, Route117/G238 gives, with endpoint parameter `A_ep=3`,

\[
x,y>N/L^7
\]

with error `O(N/L^3)=o(N/L)`. Under the exact Route125 lift

\[
x=ab,\qquad y=mf.
\]

On factor-two arithmetic cells this implies

\[
AB,MF>N/(4L^7)>N/L^8
\]

for large `N`. Hence G598's concrete central convention covers every maintained additive-share cell of the residual-free U1 transition/equality packet after the already-certified endpoint deletion.

This is not coverage of unrelated U1 survivor faces or beta endpoints.

---

## 7. Recomputed ledgers

For the unrestricted central transition packet:

\[
\frac12
+1
+1
+2
+1
-1
=\boxed{9/2}.
\]

These are respectively:

- Fouvry–Shparlinski completion log after Irving root: `+1/2`;
- unrestricted residual divisor first moment: `+1`;
- BDT-improved grouped coefficient norm: `+1`;
- two arithmetic dyadic families: `+2`;
- Route125 logarithmic lift: `+1`;
- giant-prime density after the same root: `-1`.

For exactly `J` prescribed macroscopic prime windows, remove the unrestricted residual `+1` and insert `-J`:

\[
\boxed{7/2-J}.
\]

Therefore

\[
J=4:\ -1/2,
\qquad
J=5:\ -3/2.
\]

At `Z=1`, `NL^{-3/2}=o(N/L)`, so `J=5` is sufficient. The direct `J=4` estimate remains too weak.

---

## 8. Classification

| Claim | G603 verdict |
|---|---|
| BDT `S(x,z)<<x` quoted source | **PASS / literature** |
| exact grouped Vaughan identity | **PASS / proved lemma** |
| `||B||_2 << P^(1/2)L` | **PASS / proved from BDT** |
| representation-blind external weight implementation | **PASS** |
| two global arithmetic dyads only | **PASS WITH LOCAL PROOF-ORDER REPAIR** |
| F–S arbitrary interval legality | **PASS / primary source** |
| Irving weighted-modulus Cauchy extension | **PASS** |
| c/g/numerator restorations cost `L^0` on binding branch | **PASS** |
| transition `Z` sum costs `L^0` | **PASS** |
| Route117 covers all maintained additive-share cells | **PASS** |
| `C0=9/2` | **PASS WITH LOCAL REPAIR** |
| prescribed-window `J=5` | **PASS WITH LOCAL REPAIR** |
| unrestricted transition nucleus deleted | **NO / not claimed** |
| whole U1 or Goldbach closure | **NO** |

The repair changes exposition/order, not the numerical exponent.

`outputs/G603/checker.py` independently verifies the exact ledger arithmetic and finitely checks the grouped identity as a diagnostic.

Goldbach remains **OPEN**.
