# G1062 TRACE

Date: 2026-09-01
Durable logical session: `s_51802055e98ede043c1b6098`

## Task and protocol

Read `tasks/G1062.md` and `00_RESEARCH_PROTOCOL.md` before research.

Task packet SHA-256:
`c84221b8fe1dddc607c3ca16f7950932abe0e3c0fa14c2a5b5931f8665f209b1`.

Protocol SHA-256:
`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

The task requested a direct attack on the exact q=1 master reflection/parity sequence from G1003 before Gram lift, fixed adversarial target, with exact chronology preserved.  No sibling G106x RESULT/TRACE was used.

## Frozen inputs inspected

- G1003 RESULT: `3d81fde729b1ec607333ef25d25f0489e01a879fe8e68a52189f9b7c9e325289`.
- G672 RESULT: `60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966`.
- G647 RESULT: `0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b`.
- G834 RESULT: `48ab1c7801a7caa15163e9402d5e3c1a96621b7551fb22ac5c8e11459eff251b`.
- G729 RESULT: `61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370`.

Neighbor G1050--G1062 **task packets** were inspected only to avoid duplicating assigned directions; sibling outputs were not used.

## Step 1 — lock the exact pre-Gram q=1 packet

From G1003/G672:

`kE+a n=c`, with `(a,k)=(a,c)=(k,c)=1`, plus the exact squarefree/gcd/target masks.

The only inner arithmetic sign is `mu(E)mu(n)`; target-gcd Walsh has disappeared at q=1 and the two mu(d) signs were already spent.

Fixed-k fibre length is `T~Y/K`, and the balance `KE0~aY~c` plus the surviving ratio condition gives `K=Y^(1/2+o(1))` at worst and hence a macroscopic fibre.

## Step 2 — search for a theorem-facing coordinate earlier than the master x-coordinate

G1003 uses `x=2an`, on which the fixed-master sequence advances by `2ak`.

Instead reduce `kE+an=c` modulo k.  Because `(a,k)=1`, there is one residue

`n = r_k (mod k)`, `r_k=c a^{-1} (mod k)`.

Because `(c,k)=1`, this residue is reduced.

Define

`F_{a,c}(n)=lambda(n)lambda(c-a n)`.

Since `c-an=kE`, on exact nonzero Mobius support

`F=lambda(k)mu(n)mu(E)`,

so

`mu(E)mu(n)=lambda(k)F`.

This is the main new exact normal form.  It is not an extra sign: lambda(k) is the same G1003 gauge.

Cross-check against master sequence:

`R_c(2an)=lambda(a)F_{a,c}(n)`, hence exactly G1003's `mu(E)mu(n)=lambda(ak)R_c(2an)`.

## Step 3 — expand the new one-residue norm and recover determinant geometry

Two points in the same selected residue satisfy

`n'=n+k r`.

Then

`E'=(c-a n')/k=E-a r`.

Direct determinant calculation:

`E'n-En'=(E-ar)n-E(n+kr)=-r(an+kE)=-cr`.

Thus the determinant/common-gcd geometry is not an independent post-Gram phenomenon: it is exactly the dispersion variable of the selected progression norm.  This validates the interpretation that G647/G729 are a lossless Gram/dispersion reorganization of the pre-positive one-residue sequence.

## Step 4 — test generic BDH/large-sieve as a possible free gain

For the comparison sequence f=1 on an interval of length Y, each selected residue modulo k contains

`N_k=Y/k+O(1)`

points.  Summing squares over k~K gives

`sum N_k^2 = Y^2 sum 1/k^2 + O(Y sum 1/k + K)`.

On the hard scale `K<=Y^(1/2+o(1))`, this is `asymp Y^2/K`.

Therefore generic positive norm / residue orthogonality / 1-bounded large-sieve information is saturated at exactly the H4 natural scale.  Any fixed logarithm must use arithmetic of F or a signed physical-kernel feature.

This is a method no-go only; it does not assert that actual F behaves like the constant sequence.

## Step 5 — test character orthogonality

Because the selected residue is reduced and the physical q=1 support has `(n,k)=1`, character expansion is legal.  It leads to twisted fixed-target correlations of the form

`sum lambda(n) lambda(c-a n) chi(n) W(n)`.

This does not solve the problem: the second affine form has macroscopic fixed intercept c~aY and the character modulus is the physical k, potentially root-scale.  Centering would additionally expose the uncontrolled dense fixed-target binary reflection mean.

Conclusion: the correct clean target is an **uncentered** fixed-target reflection-BDH theorem, not ordinary multiplicative BV or centered discrepancy alone.

## Step 6 — current primary-source audit

No external theorem is used positively.  Current sources were inspected only for attachment/no-attachment.

### Tao--Teravainen 2512.01739v2

Cached archive SHA-256:
`d626f155f9ba59f7db84ce44380270f8f4bba8437c5a355fe7cbb0e5906337f7`.

Primary TeX theorem `thm:correlation` was read directly.  It gives natural two-point correlation outside a sparse exceptional set of scales, with progression modulus/additive shifts O(L^c).  The explicit affine Liouville corollary restricts coefficients/intercepts to `(log N)^c`.

Mismatch: G1062 has fixed adversarial scale, k up to root scale, and target/intercept c macroscopic.

### Guo 2608.23500v3

Cached archive SHA-256:
`9dbf542383507343814acda2b4dccb19d81cf6ea77f58c54a5767e807f843eb3`.

The hash-checked v3 archive was inspected directly, including its introduction/theorem statements (`Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges`, August 26, 2026): it supplies logarithmically weighted all-fixed-polylog shift control, structured exceptional sets in stretched-logarithmic ranges, and shift-window moment/average theorems at polynomial ranges.  Those theorems average/control additive shifts; they do not directly estimate the ordinary selected-residue fixed-target packet with k as a growing modulus.

### Teravainen 2010.07924v4 / published version

Cached source SHA-256:
`e073a0a91d14a9f454fd72435dafb10dd566e8677f9f3311af3c5f68e1fbb9ec`.

Primary TeX Theorem `theo_multiplicative-nonpret` was read directly.  It yields strict 99% non-extremality with delta depending on fixed affine coefficients/intercepts.  The proof section explicitly fixes those coefficients.  This supplies neither decay to zero nor uniformity for the N-dependent H4 coefficients.

### Krishnamoorthy comparison

Cached primary PDF SHA-256:
`44a4e41bfde51dfdf89c0e1976f5b6c4143266e9ed30da201d5813669d51ce69`.

Used only through the frozen G834/G782 audit: current binary-target mean-square information does not provide a pointwise fixed-adversarial-target theorem for the physical q=1 family.

## Step 7 — successor theorem design

The sharp clean sufficient theorem is the physical uncentered one-residue norm

`sum_{k~K} int |sum_{n~Y, n=c a^-1 mod k} lambda(n)lambda(c-an)V_{k,n}(tau)|^2 dtau
 << Y^2/K L^-delta`

with all exact physical selectors in V.

It is equivalent to the G1003 master mean-square under the exact coordinate change but exposes the smallest visible modulus and the true fixed-target binary reflection sequence.

An even weaker route is still available in principle: estimate the final physical q=1 contribution before outer positivity, preserving all outer signs and punctured-tau covariance.

## Step 8 — finite diagnostic

`outputs/G1062/CHECKER.py` checks small exact legal states for:

- unique reduced residue class;
- one-residue Liouville/Mobius identity;
- equivalence with the G1003 master reflection;
- same-residue Gram difference and determinant `-cr`;
- an explicit nonmultiplicativity witness for the fixed-target reflection sequence;
- finite constant-sequence saturation ratios.

The checker is diagnostic only; the infinite statements in RESULT.md have direct proofs.

## Final conclusion

No fixed-log q=1 deletion was proved.  The useful new result is an exact theorem-interface compression: q=1 is an uncentered one-residue BDH problem for the fixed-target binary reflection `lambda(n)lambda(c-an)`, and the determinant geometry is precisely its dispersion expansion.  Generic positive large-sieve technology is provably saturated at the natural scale.

H4 remains OPEN.  Binary Goldbach remains OPEN.

