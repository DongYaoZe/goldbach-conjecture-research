# G597 TRACE

Date: 2026-08-31
Durable child: `goldbach-g597-260831`
Logical session: `s_0316cc0ef414113e6792354c`

## 0. Scope and protocol

Read:

- `tasks/G597.md`;
- `00_RESEARCH_PROTOCOL.md`;
- hostile-certified `synthesis/PARENT_ROUTE_253_hostile_certified_U1_equality_centered_incidence_interface.md`;
- candidate `synthesis/PARENT_ROUTE_258_candidate_U1_nonzero_shift_two_prime_sieve.md`;
- `outputs/G575/RESULT.md` for the strict hostile certification of Route253;
- `outputs/G584/RESULT.md` only after independently rebuilding the relevant gcd/sieve geometry;
- `outputs/G550/RESULT.md` to compare the old opening-triangle residual-prime component;
- Route259/260 parent maps for current certification scope.

No independent-duplicate blindness restriction was imposed by G597.

Fixed adversarial even `N` throughout. No target averaging. No Lean/lake. No push. Writes restricted to `outputs/G597`.

## 1. Durable binding correction

The generic historical template would have suggested `goldbach-g597-260830`, but the live registry showed the actual 2026-08-31 durable child as

`goldbach-g597-260831`.

The fresh logical session was bound to that exact task.

## 2. Independent Route258 structural replay

At equality,

\[
Q_0=N^{1/2},\quad P=N^\beta,\quad H=N^{\beta-1/2},
\]

\[
R=N^{2\beta-1}=H^2,
\qquad G=N^{3/2-2\beta},
\qquad RG=Q_0,
\qquad HRG=P.
\]

For the nonzero centered incidence

\[
h_2r_1p_1-h_1r_2p_2=kn,
\quad n\asymp P\text{ prime},\quad k\ne0,\quad |k|=O(1),
\]

set

\[
g=(h_2r_1,h_1r_2).
\]

Because

\[
h_i r_j\ll HR=P/G=o(P)\asymp o(n),
\]

one has `g<n`. Since `g|kn` and `n` is prime, `(g,n)=1` and therefore `g|k`.

This also implies `(r1,r2)|k` and `(h1,h2)|k`.

If `p1=p2=p`, then

\[
p(h_2r_1-h_1r_2)=kn.
\]

The scales give `p!=n` and `p>|k|`; hence `p|k`, impossible. Therefore `p1!=p2`.

After writing

\[
h_2r_1=ga,\qquad h_1r_2=gb,\qquad (a,b)=1,
\]

the prime pair lies on

\[
a p_1-bp_2=(k/g)n.
\]

All integer solutions are

\[
p_1=u+bt,\qquad p_2=v+at.
\]

The dyadic prime ranges give

\[
T\ll \frac{G}{\max(a,b)}
\ll \frac{Gg}{R\max(|h_1|,|h_2|)}.
\]

The hostile shortest scale is

\[
\frac{G}{HR}=N^{3-5\beta}\ge N^{1/12+o(1)}.
\]

Thus the sieve parameter is always fixed-power long on compact strict cells.

## 3. Direct primary-source check of Selberg sieve

Copied the already downloaded primary course source into G597 scope:

`outputs/G597/sources/vaughan_selberg_sieve.pdf`

SHA-256:

`8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

Extracted child-owned text:

`outputs/G597/sources/vaughan_selberg_sieve.txt`.

Read the prime-k-tuples section directly. It formulates the local root-count function `rho(d)`, gives `rho(p)<=k` and equality away from the determinant set, and identifies the `k`-dimensional Selberg sieve framework. For the two linear forms in G597, this specializes to dimension two.

For

\[
L_1(t)=u+bt,\qquad L_2(t)=v+at,
\]

the determinant is

\[
a u-bv=(k/g)n.
\]

For a prime `ell` not dividing the slopes or determinant, the two forbidden residues are distinct, so `rho(ell)=2`. Exceptional primes divide explicit `ab(k/g)n`; their local-factor product is at most iterated-logarithmic. If a linear form is identically zero modulo a small exceptional prime, the physical prime subfamily is empty except for a negligible endpoint, so it causes no hidden large factor.

Conclusion:

\[
\#\{t:L_1(t),L_2(t)\text{ prime}\}
\ll
T L^{-2}(\log\log N)^{O(1)}.
\]

Since

\[
\sum_{h_1,h_2\le H}\frac1{\max(h_1,h_2)}\ll H
\]

and `g|k=O(1)`, summing the `r_1,r_2~R` family gives

\[
\mathcal I_{n,k}^{\ne0}
\ll P L^{-2}(\log\log N)^{O(1)}.
\]

This independently confirms Route258's structural/support claim. Exact parent restoration logs remain a separate inherited normalization issue; no `L^{O(1)}` is silently erased.

## 4. Prime-residual subcomponent

Restricted the physical residual component to

\[
r\asymp R\text{ prime}.
\]

In the energy both `r1,r2` are prime. Since `(r1,r2)|k` and `r_i>|k|`, nonzero shift forces

\[
r_1\ne r_2,\qquad (r_1,r_2)=1.
\]

Also `r_i>H`, so neither residual prime divides either `h_j`. Therefore

\[
(h_2r_1,h_1r_2)=(h_1,h_2)=e\mid k.
\]

The h-ledger with exact gcd `e` gives

\[
\sum_{(h_1,h_2)=e}
\frac{e}{\max(h_1,h_2)}
\ll H/e.
\]

The prime residual count is

\[
\ll R/L.
\]

Hence

\[
\mathcal I_{n,k}^{r\text{-prime},\ne0}
\ll
L^{-2}(\log\log N)^{O(1)}
\frac GR
\left(\frac RL\right)^2 H
\ll
P L^{-4}(\log\log N)^{O(1)}.
\]

This is a real two-log energy gain beyond Route258.

## 5. Prime-residual zero shift

Route253's exact zero shift is

\[
p_1=p_2,
\quad h_1=ad,\ h_2=bd,
\quad r_1=as,\ r_2=bs,
\quad(a,b)=1.
\]

For prime `r_i~R` and `a,b<=H`, if `s=1` then `r_i=a,b<=H`, impossible because `R=H^2`. If `s>1`, primality forces `a=b=1`. Thus

\[
r_1=r_2=s,\qquad h_1=h_2,\qquad p_1=p_2.
\]

So on the prime-residual component the complete proportional Gram becomes the literal diagonal, which the required geometric centering removes.

## 6. Density-transfer abstraction

If one physical residual component has cardinality

\[
\#\mathcal R\ll R L^{-J+o(1)},
\]

then the centered energy has two copies of the component. Replacing `R^2` by `R^2L^{-2J+o(1)}` in the Route258 ledger gives

\[
\mathcal I_{n,k}^{\mathcal R,\ne0}
\ll
P L^{-2-2J+o(1)}.
\]

Prime residual corresponds to `J=1`.

## 7. Signed theorem attacks / negative ledger

### Möbius BV and one-variable Chowla

After freezing `h_i,p_i,n,k`, the residual equation has step size about `HG` and interval length `R`, so the parameter length is

\[
R/(HG)=R^2/P=N^{3\beta-2+o(1)}<1.
\]

Thus no long one-variable Möbius progression remains.

If residuals are frozen instead, the prime-pair parameter has fixed-power length `G/(HR)=N^{3-5 beta}`, but the Möbius sign is then a fixed coefficient. This is the sign/length complementarity barrier.

### Divisor switching

The useful common divisor has already collapsed to `g|k`; actual bounded `k` gives only finitely many sectors. No new long divisor average appears.

### Character/root-number

Normalized Gauss/root-number factors have modulus one in positive character energy. Multiplying each character coefficient by such a phase does not improve its `L2` norm. Retaining the phase linearly only reconstructs the original reciprocal/Kloosterman phase. No free log.

### Additive Fourier / Davenport

A complete residual Möbius sum at fixed outer variables has arbitrary-log Fourier decay, but summing all outer `h,p` variables before pairing with the second copy loses a power. Parseval is dominated by the zero/proportional energy. The Selberg support count is sharper, and no legal norm placement multiplies Davenport saving independently with the two-prime sieve without a new joint theorem.

### Current Chowla comparison

Checked current 2026 primary arXiv metadata for Jizhou Guo, *Quantitative Logarithmic Chowla Correlations Uniformly over Growing Shifts*, arXiv:2608.23500. The result is logarithmically weighted Liouville correlation for additive shifts, not an ordinary two-residual affine correlation inside two prime forms/root-number data. It is not used positively.

Tao--Teräväinen ordinary two-point results are almost-all-scale, not uniform at the fixed adversarial target required here.

### Spectral / Kloosterman

Existing fixed-modulus complete-Kloosterman bilinear theorems do not accept the moving linked `(h_i,r_i,p_i,n,k)` coefficient/modulus family without a completion/Cauchy operation that erases the residual sign. No positive attachment found.

## 8. Checker

Created `outputs/G597/CHECKER.py`.

It verifies exact equality exponent identities, 1,402 finite actual nonzero-shift incidences for `g|k` and `p1!=p2`, the prime-residual gcd simplification, zero-shift prime-residual diagonal collapse, and log-density algebra.

Output:

`CHECK=PASS; actual finite incidences=1402; prime-residual energy exponent=L^-4`

Finite checks are diagnostic only.

## 9. Final classification

- Route258 structural/support theorem: independent PASS at child level.
- Prime-residual centered nonzero support `P L^-4+o(1)`: proved component.
- Prime-residual proportional zero shift: literal diagonal, proved.
- General arbitrary-squarefree residual signed extra logarithm: OPEN.
- Whole U1 equality nucleus: OPEN.
- Goldbach: OPEN.
