# G104 RESULT — no-match certificate for the complement-side short factor

## Verdict

**NO MATCH (unconditional, pointwise-in-`N`, exact Route006 package).**

For `alpha=N^(1/100)`, the fact that every surviving composite complement has a short least prime factor

\[
N-n=pr,\qquad p\le N^{1/100}<P^-(r),
\]

does **not** currently put the exact Route006 centered error inside any audited published/current unconditional theorem.

The important correction is that this is **not primarily a short-exponent problem** and **not primarily a Goldbach-sized-residue problem**. Current dispersion/Kloosterman machinery is already strong enough in those two numerical senses. The obstruction is the theorem interface: the short factor `p` lies on the *reflected complement* side, while the surviving sign is tied to

\[
\mu(r)=\mu\!\left(\frac{N-n}{p}\right),
\]

together with squarefree/rough/least-prime restrictions, the Route006 modulus weight, and the moving endpoint `Y_k=N-alpha*k`.

No audited theorem carries that entire packet while retaining the prime weight `Lambda(n)` and a fixed target `N`.

## Exact object that must be controlled

Route006 centers

\[
E_\triangle(N;\alpha)=\sum_{k<(N-1)/\alpha}\mu(k)D_k(N),
\]

where `D_k(N)` is the discrepancy of

\[
\Lambda(n)\mu(N-n)\log\frac{k}{N-n},\qquad
n<N-\alpha k,\quad n\equiv N\pmod k.
\]

After the `alpha=N^(1/100)` rough-composite reduction, the unique-short-prime sector contains a correlation of the schematic form

\[
\sum_{p\le N^{1/100}}\sum_r
c_p\,\mu(r)\,1_{P^-(r)>p}\,\Lambda(N-pr),
\]

with the squarefree selector and the original centered/moving-endpoint bookkeeping. A useful theorem must ultimately give enough cancellation to feed an `o(N/log N)` Route006 bound.

## Strongest legal near-match

### Wright 2026: exponent and residue both pass, variable side fails

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions* (`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`) is the strongest numerical near-match I found.

Its unbalanced-convolution machinery:

- handles residues on the `X` scale (the underlying dispersion theorem is uniform through `|a|<=X/3`);
- near `Q=X^(1/2+eps)` allows a short convolution variable through approximately `X^(1/56-eps')`.

Thus `N^0.01` is comfortably inside the short range:

\[
\frac1{56}-\frac1{100}=\frac{11}{1400}>0.
\]

But Wright estimates the distribution of a **product convolution `mn` in arithmetic progressions**. There are only two ways to try to identify the Route006 variables, and both fail:

1. set `mn=pr`; then the desired prime weight becomes `Lambda(N-pr)`, an additive shift of the product, which is not the theorem's AP problem;
2. retain the prime variable `n`; then `mu((N-n)/p)` is a quotient-dependent additive-reflection coefficient, not an allowed free coefficient on a multiplicative input variable.

So Wright proves that **shortness is sufficient numerically but attached to the wrong side**.

## Other audited routes

| theorem family | what it legally solves | exact G104 failure |
|---|---|---|
| Assing–Blomer–Li uniform Titchmarsh | large additive shifts; uniform prime/AP and Type-II product variables | divisor/Titchmarsh structure cannot be replaced by reflected `mu(r)` + least-prime selector |
| Bettin–Chandee / DFI Kloosterman fractions | arbitrary coefficients after conversion to Kloosterman variables; strong power saving | `p` is not legally one of those free short variables before dispersion |
| Fouvry–Radziwiłł unbalanced convolution + divisor switching | product convolution AP discrepancy; `|a|<=X/3`; very short factor ranges | divisor switching changes the modulus presentation but does not move `mu((N-n)/p)` off the additive-reflection side |
| Lichtman large-modulus Goldbach/AP | Goldbach-sized residue with triply well-factorable modulus weights; Goldbach upper-bound sieve | Route006 has arithmetic `mu(k)` and reflected `mu(r)`, not the permitted factorable/sieve weights |
| Runbo Li 2026 Harman-sieve refinements | bilinear/trilinear factored-modulus mean values; almost-all-`q` majorants/minorants | average-in-modulus sieve distribution, not fixed-`N` signed reflected Möbius cancellation |
| Blomer–Pascadi 2026 | strong bilinear Kloosterman bounds for fixed modulus `c` | fixed-modulus theorem is downstream of the missing moving-modulus arithmetic-weight step |

## Diagnostic exponent calculation: the short factor is not too long

The frozen-variable DFI/BC calculation is useful only diagnostically. If a factor of size `X^nu` with `nu=1/100` were **already** in the legitimate short Kloosterman slot, the relevant relative exponent gaps are

\[
-\frac1{96}+\frac{47}{48}\nu=-\frac1{1600},
\]

and for the two Bettin–Chandee contributions

\[
-\frac1{40}+\frac45\nu=-\frac{17}{1000},\qquad
-\frac1{16}+\frac78\nu=-\frac{43}{800}.
\]

All are genuine power savings. They are **not legal Route006 bounds**, because the required variable identification is false. Their value is to isolate the obstruction: reducing `alpha` further just to make `p` shorter does not solve the interface.

## Goldbach-sized residue is also not the decisive obstruction

Two source-level checks remove another false lead.

- Fouvry–Radziwiłł's general discrepancy theorem is uniform for `1<=|a|<=X/3` in its stated range.
- Lichtman's large-residue triply well-factorable theorem allows `|a|<x^(1+eps)` at level `(5-theta)/8-eps`; with `theta=7/32`, this is `153/256≈0.597656`, comfortably beyond `1/2`.

Therefore a blanket statement such as “existing dispersion fails because the residue is of Goldbach size” is too crude. Large residue can be handled **when the coefficient/modulus structure is the right one**. Route006's structure is not.

## Why the obvious transformations do not repair the mismatch

### Treat `p` as a modulus

Since `n=N-pr`, one has `n≡N (mod p)`. Prime-distribution theorems can exploit that congruence. But the inner coefficient is then

\[
\mu\!\left(\frac{N-n}{p}\right)
\]

with `P^-((N-n)/p)>p`; it depends additively on `n` through the reflected quotient. Existing AP theorems do not provide signed cancellation for this coefficient.

### Treat `p,r` as multiplicative variables

Then the multiplicative structure is excellent, but primality becomes `Lambda(N-pr)`. Current unbalanced-convolution theorems control `pr` in residue classes; they do not assert the required pointwise additive prime correlation.

### Divisor switching

Fouvry–Radziwiłł's source makes the mechanism explicit: `db=a+qr` is switched to a product congruence `qr≡-a (mod d)`. This can shorten a modulus/factor, but it does not detach the Möbius sign from the reflected quotient while preserving `Lambda(N-pr)`. The parity packet is moved, not destroyed.

### Use a well-factorable modulus theorem

Lichtman's theorem can carry special triply well-factorable `lambda_q`. Route006 needs the arithmetic `mu(k)` attached to the exact centered modulus sum, plus the reflected `mu(r)`. No identity was found that turns this pair into the required well-factorable sieve weight without losing the exact signed criterion.

### Freeze the modulus and use the newest Kloosterman estimates

The 2025–2026 fixed-modulus advances improve a later spectral/Kloosterman layer. Route006 first needs a bound after summing the **moving** modulus with arithmetic weight and a modulus-dependent cutoff. A fixed-`c` gain cannot simply be summed over `k` at no cost.

## Moving endpoint remains an independent interface requirement

The exact centered cutoff is

\[
Y_k=N-\alpha k.
\]

Most AP/convolution theorems use a common dyadic interval or a smooth cutoff independent of the modulus. One can often remove a *common* endpoint by partial summation, but Route006 couples the endpoint linearly to `k`. Because the outer weight is arithmetic (`mu(k)`) and the reflected coefficient also depends on `k` through the complement decomposition, I found no theorem giving the required uniform moving-endpoint discrepancy. It cannot be silently replaced by `N` in an exact proof.

## Hostile false-positive check: fixed-shift Möbius claims

A current search does surface N. A. Carella, arXiv:2206.12956, whose abstract sounds like an unconditional fixed-shift estimate for `sum_{p<=x} mu(p+a)`. The full text is decisive: **Theorem 1.1 assumes Hypothesis 2.1**, an unproved shifted-prime mean/equidistribution hypothesis. It is therefore not a legal unconditional input.

By contrast, Lichtman's established *Averages of the Möbius function on shifted primes* (arXiv:2009.08969) proves cancellation after averaging over the shift and explicitly frames fixed-shift cancellation as the conjectural problem. That average-over-shifts result does not satisfy G104's pointwise fixed-`N` requirement.

## Residual deficit

There is no honest small numerical “remaining exponent” to subtract from Wright/BC/DFI, because their power savings are attached to a different object. For the **exact signed Route006 short-complement sector**, the audited literature supplies **no legal `N^{-delta}` or `(log N)^{-A}` cancellation factor at all**.

So the residual deficit is structural:

> a theorem must carry the rough squarefree reflected Möbius quotient through the affine prime relation `N-pr`, while simultaneously respecting the moving modulus, arithmetic modulus weight, moving endpoint, and a fixed target `N`.

Until such an interface is proved, the short-factor reduction is a useful localization of the parity obstruction, not a closure of it.

## Reusable consequence for the parent search

Do **not** spend another branch merely decreasing `eta` below `1/100` in hope that classical BC/DFI/Wright exponents will suddenly apply. At `eta=1/100`, those exponents already have room. A productive next theorem-search target is instead one of:

- a pointwise affine Möbius–prime estimate for `mu(r)Lambda(N-pr)` uniform over short `p` and with roughness selectors;
- a large-shift Titchmarsh/dispersion theorem with an **arithmetic** moving-modulus weight and reflected squarefree coefficients;
- a transformation that genuinely moves the reflected Möbius packet into a legal multiplicative coefficient slot **without** replacing the prime condition by an untreated additive shift.

Anything weaker is another near-match rather than a Route006 estimate.

## Epistemic status

This is a **no-match certificate over the audited primary/current frontier**, not a theorem that no conceivable paper exists. The decisive negative statement is narrower and auditable: every identified candidate theorem fails at least one exact Route006 hypothesis, and the strongest numerical candidates fail specifically at the variable-side/reflected-Möbius interface rather than at the `1/100` exponent.
