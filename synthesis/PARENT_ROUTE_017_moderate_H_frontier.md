# Parent Route 017 — current moderate-H frontier after G48

Date: 2026-08-28

Status: **[literature_frontier / proved theorem-mismatch synthesis]**. This note integrates G48 with the correction in Route016. It does not prove Goldbach.

Put
\[
H=N^\eta,\qquad D=N/H=N^{1-\eta}.
\]

## 1. Whole-block frontier

For the exact Route006/011 dyadic block, no checked post-Bombieri--Vinogradov theorem yields an unconditional whole-block estimate on any nonempty fixed-power interval
\[
\eta<1/2.
\]
The repaired Route011 theorem remains the unconditional whole-block result:
\[
H\ge \sqrt N(\log N)^R
\Longrightarrow
\mathcal E_{\triangle,H}(N)=O_A(N/\log^A N).
\]

## 2. Genuine structured excision just below the boundary

Maynard III Theorem 1.2 has both the required growing-residue structure and arbitrary logarithmic saving. With total modulus exponent
\[
1-\eta=1/2+\delta,\qquad0<\delta<1/1000,
\]
it can control structured modulus subfamilies satisfying its exact three-box conditions. Hence the genuine fixed-power strip is
\[
\boxed{0.499<\eta<0.5.}
\]
Inside any compact substrip, keeping fixed exponent slack allows the moving physical interval to be reduced to prefix estimates after a power-negligible terminal-edge truncation.

This controls only the corresponding AP **discrepancy subfamily**. It does not control the whole block.

## 3. Surviving rough-semiprime family

For every fixed \(\eta<1/2\), the top modulus range contains squarefree semiprimes
\[
d=pr\asymp N^{1-\eta},
\qquad
p,r\asymp N^{(1-\eta)/2},
\qquad
\mu(d)=+1.
\]
These are dangerous negative-parity terms.

They defeat all checked black-box shortcuts:

- Maynard III Theorem 1.2: top balanced semiprime does not fit the three box capacities;
- Lichtman large-residue theorem: formal level is \(153/256\) for the Goldbach diagonal, but the raw semiprime coefficient is not triply well-factorable;
- Lichtman anatomy Proposition 6.1: its \(\mathcal D^{\rm well}\) support excludes top-level balanced semiprimes (Route016); therefore Route015's former `57/112`/`55/112` formal interface is withdrawn;
- Pascadi 2025: fixed-residue/TWF mismatch in the proved prime theorem;
- Runbo Li 2026: fixed-residue mismatch and balanced bilinear geometry fails beyond square root.

## 4. Quantitative theorem mismatches

Maynard III Theorem 1.1 is fully uniform in the residue but, after conversion to von Mangoldt weights, has an error on the scale
\[
\delta x+x(\log\log x)^2/\log x,
\]
far above the Route007/010 negative-witness scale.

Lichtman's large-residue TWF level for \(\alpha=1\), \(\theta=7/32\) is
\[
\min\left\{\frac{66}{107},\frac{153}{256}\right\}
=\frac{153}{256}.
\]
The raw Route006 semiprime weight fails TWF by the equal three-way support split.

Route016 further checks Lichtman's underlying Main Proposition directly. For balanced two-prime modulus exponent \(\vartheta>1/2\), its published inequalities leave a convolution-length gap
\[
\frac12-\frac34\vartheta
\lesssim \nu\lesssim\frac\vartheta2,
\]
and the canonical \(\nu=1/5\) Heath--Brown component is uncovered for every \(\vartheta>1/2\).

## 5. Parity conclusion

The identity
\[
-\mu(d)\log d=(\Lambda*\mu)(d)
\]
does not break parity. It converts the semiprime class into the three-variable fixed-target geometry
\[
(k,p,r)\sim
\left(N^\eta,N^\rho,N^{1-\eta-\rho}\right),
\]
with the familiar \((1/2,1/4,1/4)\) point only the symmetric endpoint.

Dropping favorable odd-parity layers gives a valid but quantitatively natural-order lower bound and destroys the large cancellation seen in G38. Existing prime minorants also have the wrong inequality direction under dangerous negative coefficients.

## 6. Current target

A genuinely new theorem must supply at least one of:

1. a large-residue product-weight estimate covering the full rough-semiprime continuum, including balanced moduli;
2. a signed fixed-target Type-II/Friedlander--Iwaniec bilinear estimate retaining Möbius parity;
3. a new one-sided comparison that preserves, rather than discards, cancellation between parity layers.

The present state is therefore a localization of the parity barrier, not a resolution.
