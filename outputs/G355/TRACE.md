# G355 TRACE — giant-prime complement of Route139

Date: 2026-08-30
Durable child: `goldbach-g355-260830`
Logical session: `s_e0e730296105b30329f46cd6`
Status at freeze: see `RESULT.md`. Goldbach remains OPEN.

## 0. Scope / isolation

Read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G355.md`;
- current parent Routes 125, 135, 136, 137, 138 and both Route139 notes;
- the primary sources listed below.

No sibling `RESULT.md` or `TRACE.md` was used. Existing files under other children were used only when they were cached copies of primary papers; the relevant primary files were copied/downloaded into `outputs/G355/sources/` so this child is self-contained. No Lean/lake command and no push was used.

The task is the Route125 H5 exterior after the zero mode has already been closed. The object is the nonzero-Poisson prime-peel anatomy of `kappa=mu*mu`, especially peeled primes larger than the reduced modulus `A/g`.

## 1. Primary-source audit

### Fouvry–Shparlinski 2011 — decisive input

Cached as `sources/fouvry_shparlinski_2011.pdf`, SHA-256
`DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150 (2011), 285–314, DOI 10.4064/aa150-3-5.

Printed p.296 defines

`S_q(a;x) = sum_{x<p<=2x,(p,q)=1} e_q(a p^{-1})`

for arbitrary integer `q>=2` (not necessarily prime), and explicitly notes that the prime interval may be replaced by an initial interval with the same type of bounds up to constants.

**Theorem 3.3, printed p.301 (proof pp.301–304):** for every `eps>0`,

`sum_{q~Q} max_{(a,q)=1} |S_q(a;x)|`

is

`<< (Q^(13/10) x^(3/5) + Q^(13/12) x^(5/6)) Q^eps`,

uniformly for `1<=x<=Q^(3/2)`.

This is the crucial observation missed by a Baker-only giant-tail reading: the Fouvry–Shparlinski *average* theorem already allows the prime length to be larger than the modulus, up to `Q^(3/2)`.

For comparison, their Theorem 3.1, printed p.297, is the pointwise bound

`S_q(a;x) << (x^(15/16)+q^(1/4)x^(2/3))q^eps`

under `x^(3/4)<=q<=x^(4/3)`. It gives only the narrower root threshold `beta<17/32` if one sums the modulus family trivially, so Theorem 3.3 is essential for reaching `13/24` in the giant tail.

### Baker 2012 — comparison / Route139 interface

Cached as `sources/baker_2012.txt`, SHA-256
`A5A1B4B338A9645DC2B15BD02B1C9B914F7657FA737376D13BA3B0FB5FCBF8F6`.

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351–372, Theorem 2, printed p.352:

`sum_{q~Q} max_{(a,q)=1}|S_q(a;x)|`

`<< (Q^(11/10)x^(4/5)+Q x^(11/12))Q^eps`

for `Q^(1/2)<=x<=2Q`.

At `x~Q`, Baker and Fouvry–Shparlinski Theorem 3.3 have the same two total powers `Q^(19/10)` and `Q^(23/12)`. Fouvry–Shparlinski is the theorem that continues beyond this comparable-scale cell.

### Deng 1999 — reciprocity screen

Cached as `sources/deng_1999.pdf`, SHA-256
`190E399B5F840B1E2E17BF7FA0FBFDAFFF5AE8EEA1034C56E8A02F0AD0C4026B`.

Peiming Deng, *On Kloosterman sums with oscillating coefficients*, Canad. Math. Bull. 42 (1999), 285–290. The theorem on printed p.285 bounds

`sum_{n<=N,(n,q)=1} mu(n)e_q(a n^{-1})`

when `q <= N/(log N)^(3/4)` by

`N d(q)[(log N)^(5/2)q^(-1/2) + q^(1/5)(log N)^(13/5)N^(-1/5)]`.

After reciprocal interchange in G355 the Möbius length is `Q=A/g` but the natural full modulus is `m0=h r p v^2`; giant `p>Q` forces `m0>Q`. Deng's hypothesis is therefore impossible on the full giant anatomy.

### Gong–Jia 2014/2016 — reciprocity screen

Cached arXiv v4 as `sources/gong_jia_1401.4556.pdf`, SHA-256
`68C427FE6088CA33AB79CC2ED306E5FA3F1285A5FB0F5170FAF58FC04FFD6945`.

Ke Gong and Chaohua Jia, *Kloosterman Sums with Multiplicative Coefficients*, Science China Math. 59 (2016), 653–660; arXiv:1401.4556v4. Their unnumbered main Theorem on arXiv p.3 applies to every multiplicative `|f|<=1` and `q<=N^2`, but its bound contains the unavoidable term

`N/sqrt(log log(6N))`.

After reciprocity this becomes only a log-log saving in the `a0` family. Restoring the prime/residual families leaves primitive power size `N^(alpha+beta+o(1))`, while H5 has `alpha+beta>1`; the theorem therefore cannot give the required `o(N/log N)` on the full giant family.

### Korolev 2016/2018 — reciprocity screen

Cached source as `sources/korolev_1610.09171.tex`, SHA-256
`7FEC569881822E0EFC731E2875301E2553E3BF1D7E426C04BEB841D78F17A9E5`.

M. A. Korolev, *On Kloosterman sums with multiplicative coefficients*, arXiv:1610.09171 (published Izv. Math. 82 (2018), 647–661). Theorem 1 gives a general-composite-modulus estimate in `q^(1/2+eps)<<x<=q`, but only a logarithmic saving. Theorem 5 gives a power saving for the Möbius weight, but requires the modulus to be prime. The full reciprocal modulus `m0=h r p v^2` is composite except in special thin slices, so Theorem 5 does not control the full family; Theorem 1 has the same fixed-power family-count mismatch as Gong–Jia.

### Fouvry–Kowalski–Michel 2014 — prime-modulus screen

Cached as `sources/fouvry_kowalski_michel_2014.pdf`, SHA-256
`DD20E1B9ADD1CBABBD724D63979FEA4C498A6F9D783A809E1210D31CFBE6357E`.

Étienne Fouvry, Emmanuel Kowalski and Philippe Michel, *Algebraic trace functions over the primes*, Duke Math. J. 163 (2014), 1683–1736. Theorem 1.7, preprint p.3, gives power-saving correlation of Möbius with nonexceptional trace weights modulo a **prime** `p`, with nontriviality once the length exceeds roughly `p^(3/4+eps)`. Reciprocal interchange here has composite modulus `h r p v^2`; CRT splitting would leave an additional small-modulus reciprocal factor and an affine/restricted Möbius weight, outside Theorem 1.7. Hence FKM is not a full-family substitute.

No DRZ input was used.

## 2. Exact Route125/139 anatomy rederived

Let one Route125 smooth H5 box have

`A=N^alpha`, `M=N^beta`.

On nonzero `mu(a) kappa(m)` support, `a` is squarefree and `m` is cube-free. Put

`g=(a,m)`, `a=g a0`, `m=g m0`, `(a0,m0)=1`.

The additive equation after dividing by `g` shows **`g|N`**. Hence the number of possible `g` is `tau(N)=N^o(1)`, not a polynomial family.

As in Route139, uniquely write

`g=h g1`, `m0=h m1`, `m=h^2 g1 m1`,

and then

`m1=u v^2`, with `u,v` squarefree and coprime. The `h,g1` choices are divisor choices inside `g`, hence also `N^o(1)` in number. On support,

`kappa(m)=kappa(g1)kappa(u)`.

For squarefree `u>1`, the exact Route139 prime peel is

`kappa(u)=-(2/log u) sum_{p|u} kappa(u/p) log p`.

Write `u=r p`. In a dyadic cell

`g=N^delta`, `h=N^eta`, `v=N^nu`, `r=N^rho`, `p=N^tau`,

the physical relation is

`tau = beta-delta-eta-2nu-rho`.

The reduced modulus has scale

`Q=A/g=N^(alpha-delta)`.

The Route125 nonzero Poisson phase is

`e_{a0}((N/g) j overline{h r p v^2})`.

For fixed `g,h,g1,r,v,j`, put `c=h r v^2`. Since `(c,a0)=1`, this is a reciprocal-prime phase

`e_q(A_q p^{-1})`, `q=a0`,

where `A_q == (N/g)j c^{-1} (mod q)`.

Poisson contributes physical prefactor `gN/(AM)` and frequency length `H~AM/(gN)`. For the nonzero modes with `H>=1`, trivial summation in `j` cancels that prefactor exactly at power scale. If `H<1`, the nonzero modes are rapidly negligible by the inherited smooth Poisson analysis. Thus there is no hidden polynomial `j` family.

The actual polynomial outer families remaining after the reciprocal-prime theorem are:

- `v`: `O(V)=N^nu`;
- `r`: using `|kappa(r)|=2^omega(r)` on squarefree `r`,
  `sum_{r~R}|kappa(r)| <= sum_{n<=2R}2^omega(n) << R log R`, so power `N^rho`.

All `g,h,g1` multiplicities and dyadic/Mellin factors are `N^o(1)`.

## 3. Primitive Fouvry–Shparlinski ledger

Apply Theorem 3.3 to the complete `a0` family before taking an absolute value in the outer prime variable. The theorem itself permits losing `mu(a0)` because it bounds the full modulus sum of maxima.

For the primitive numerator sector, after restoring `R` and `V`, the two powers are

`E1 = (13/10)(alpha-delta) + (3/5)tau + nu + rho`

and

`E2 = (13/12)(alpha-delta) + (5/6)tau + nu + rho`.

Substitution of `tau` gives exactly

`E1 = 13alpha/10 + 3beta/5 -19delta/10 -3eta/5 -nu/5 +2rho/5`,

`E2 = 13alpha/12 +5beta/6 -23delta/12 -5eta/6 -2nu/3 +rho/6`.

For an upper/giant peeled-prime cell `P>=Q` at power scale,

`tau >= alpha-delta`,

so

`rho <= beta-alpha-eta-2nu`.

Both exponents increase with `rho`; the worst cell is the comparable boundary `P~Q`. Therefore

`E1 <= beta +9alpha/10 -19delta/10 -eta-nu`,

`E2 <= beta +11alpha/12 -23delta/12 -eta-nu`.

All positive gcd-overlap/square-part exponents improve the bound. The primitive squarefree layer `delta=eta=nu=0` is worst.

## 4. Nonprimitive numerator is not a loophole

Let

`K0=(N/g)j`.

Because `c` is invertible modulo `q`,

`D=(A_q,q)=(K0,q)`.

Thus `D|K0`. Since `K0` is polynomial in `N`, the possible `D` have total divisor multiplicity `N^o(1)`. For fixed `D`, write `q=Dq'`. Then

`e_q(A_q p^{-1}) = e_{q'}((A_q/D)p^{-1})`,

and the new numerator is primitive modulo `q'`. The modulus family has length `Q'=Q/D`.

If

`P <= (Q')^(3/2)`,

Theorem 3.3 applies at `Q'`. Its two powers gain factors `D^(-13/10)` and `D^(-13/12)`, so `D=1` is the worst case already recorded above.

If

`P > (Q')^(3/2)`,

then `Q'<P^(2/3)`. Trivially summing the `q'` family and the primes costs at most `P^(5/3+o(1))`. Restoring `R,V` gives

`Ebad = (5/3)tau +nu+rho`

`= 5beta/3 -5delta/3 -5eta/3 -7nu/3 -2rho/3`.

Hence `Ebad<=5beta/3`. This branch has a very large fixed margin in the target root strip.

This also handles genuinely huge primes beyond the formal `P<=Q^(3/2)` range of Fouvry–Shparlinski: if the theorem range fails, the modulus family is too short to be dangerous.

## 5. Square-root conclusion

Set `alpha=1/2`. For every fixed `sigma>0`, throughout

`beta <= 13/24 - sigma`,

the good Fouvry–Shparlinski branch satisfies

`E2 <= beta+11/24 <= 1-sigma`,

while

`E1 <= beta+9/20 <= 119/120-sigma`.

The bad reduced-modulus / too-giant branch satisfies

`Ebad <= (5/3)(13/24-sigma) = 65/72 -5sigma/3`.

Therefore every dyadic upper/giant prime-peel block has a fixed power saving after all outer families are restored. Polylogarithmic weights, the prime-peel factor `log p/log(rp)`, Mellin partitions and source `Q^eps` losses are absorbed by choosing source eps smaller than the fixed margin.

The Route135 full Bettin–Chandee box already covers `beta<10/19`. Thus the new giant-tail component overlaps the H5 exterior on the nonempty interval

`10/19 < beta < 13/24`,

whose exact width is

`13/24 - 10/19 = 7/456`.

Important scope: this controls the Route139 **upper/giant peeled-prime component** (`P` at least the reduced-modulus scale, with the comparable cell assigned wholesale to the reciprocal-prime block). It does not control the lower peeled-prime cells, especially the all-small complement. It is not a complete H5 box theorem and not a Goldbach proof.

## 6. Reciprocity no-go ledger

Direct reciprocity on the whole inverse factor is

`e_q(K overline{m0}) = e_{m0}(-K overline q) e(K/(q m0))`,

with `m0=h r p v^2` and Möbius variable `q=a0~Q`.

- Deng: requires `m0 <= Q/log^(3/4)Q`, contradicted by giant `p>Q`.
- Gong–Jia: accommodates composite `m0` but includes only a `1/sqrt(loglog Q)` generic saving. Primitive family size is `QP RV=N^(alpha+beta+o(1))`, so H5's fixed power excess survives.
- Korolev: general composite theorems give logarithmic savings; its power Möbius theorem is prime-modulus and misses `h r v^2>1`.
- FKM Theorem 1.7 is also prime-modulus. CRT splitting of `m0` leaves an extra reciprocal factor and an affine/restricted Möbius variable, not the theorem's `mu(n)K(n)` interface.

Thus reciprocity does not improve the full-family giant result presently. The direct prime-variable Fouvry–Shparlinski average is the clean legal route.

## 7. Exact checker

`check_giant_fs.py`, SHA-256
`62741C945CD1A1210C5EABA0E0D05CBCEDDB73A4675CD24AD5EFA7F7E1D69BFD`.

It checks:

- `kappa=mu*mu` local values and cube-free support for every `n<1000`;
- the exact local coefficient `kappa(u)=-2 kappa(u/p)` for every prime divisor `p|u`, which verifies the logarithmic prime peel term-by-term;
- the exact Fouvry–Shparlinski exponent expansions;
- the giant-boundary substitutions;
- the nonprimitive bad-branch exponent;
- exact fractions `13/24-10/19=7/456`, `E1=119/120`, `E2=1`, and `Ebad=65/72` at the limiting root point.

Run output ended with `all exact checks passed`.

## 8. Classification

New result: **literature-dependent proved-lemma candidate**, requiring hostile duplication before parent promotion. It is a genuine positive component region, not a heuristic: the only deep input is the explicitly sourced Fouvry–Shparlinski Theorem 3.3, and the fixed-target outer-family / nonprimitive ledgers are given above.

Goldbach remains OPEN.
