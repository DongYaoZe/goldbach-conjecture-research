# G604 PROVISIONAL — independent prime-residual equality audit before deliberate unblinding

Date: 2026-08-31
Durable child: `goldbach-g604-260831`
Logical session: `s_c8206d8d1e723520c84c21c1`

## Blindness status

The task requested strict blindness from `outputs/G597`, Route265, Route274 and derived syntheses before this provisional. I did not deliberately open any of those sources. However, an over-broad pre-provisional synthesis search accidentally printed one one-line Route270 status summary mentioning G597's headline (`raw centered support P L^-4` and a normalization caveat). No derivation, formula ledger, or G597 artifact was opened. Because that single line is contaminating information, this file is **not claimed as a perfect strict-blind certificate**. The mathematics below was nevertheless rederived from the permitted Routes253/262 and their hostile-certified ancestry, and the leaked status line is not used as evidence.

## Verdict before deliberate unblinding

**RAW PRIME-RESIDUAL INCIDENCE: PASS. PHYSICAL COMPONENT DELETION FROM ROUTES253/262 ALONE: NOT YET NUMERICALLY CERTIFIED.**

Work on a compact strict equality cell
\[
\frac9{16}<\beta<\frac7{12},\qquad
Q_0=N^{1/2},\quad P=N^\beta,\quad H=N^{\beta-1/2},
\]
\[
R=N^{2\beta-1}=H^2,\qquad G=N^{3/2-2\beta},
\qquad RG=Q_0,\qquad HRG=P.
\]
Restrict both physical residual copies to primes
\[
r_1,r_2\asymp R.
\]
The centered character incidence is
\[
h_2r_1p_1-h_1r_2p_2=kn,
\qquad n\asymp P\text{ prime},\quad p_i\asymp G\text{ prime}.
\]

### 1. Zero shift collapses to the literal diagonal

Route253's general zero shift is proportional. Under prime residual support it becomes much more rigid.

If `k=0`, the hostile-certified size separation `G>HR` first forces `p_1=p_2`. Hence
\[
h_2r_1=h_1r_2.
\]
Because `r_i` are primes with
\[
r_i\asymp R=H^2>H\ge |h_j|,
\]
if `r_1\ne r_2`, the prime `r_1` would divide the smaller nonzero integer `h_1`, impossible. Therefore
\[
\boxed{r_1=r_2,\qquad h_1=h_2,\qquad p_1=p_2.}
\]
Thus the entire proportional `k=0` Gram is exactly the literal diagonal on the prime-residual component. There is no off-diagonal common-cofactor floor to center.

### 2. Nonzero shifts: exact gcd simplification

For `k\ne0`, put
\[
g=(h_2r_1,h_1r_2).
\]
Route262 gives `g|k`. Since `r_i\gg R` while `k` is bounded on the actual compact packet (or only polylogarithmic under an explicitly enlarged support), one cannot have `r_1=r_2`, because then `r_1|g|k`. Hence
\[
\boxed{r_1\ne r_2.}
\]
Since the distinct prime residuals exceed the material frequencies, neither residual prime can divide the opposite `h`. Therefore
\[
\boxed{g=(h_1,h_2)\mid k.}
\]
After division by `g`, the two giant primes satisfy
\[
A p_1-Bp_2=C,
\qquad
A=\frac{h_2r_1}{g},\quad B=\frac{h_1r_2}{g},\quad C=\frac{k}{g}n,
\]
with `(A,B)=1`, and on nonempty support `(AB,C)=1`. As in Route262, `p_1\ne p_2`.

### 3. Dimension-two Selberg support and singular factor

Writing all solutions as
\[
p_1=u+Bt,\qquad p_2=v+At,
\]
the containing parameter interval has length
\[
T\ll \frac{Gg}{R\max(|h_1|,|h_2|)}.
\]
The primary source used positively was read directly:

Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve* (13 Jan 2025), especially Theorem 1 (Selberg, source PDF p.101), the twin-prime dimension-two calculation (pp.128--151), and the prime-count upper-sieve discussion / prime-in-AP upper bound (notably p.121, whose `q=1` case gives a dyadic prime upper bound of order `X/log X`).

For the actual two linear forms the local root count is exactly two generically and one at primes dividing `ABC`; hence
\[
\mathfrak S(A,B,C)
=2C_2\prod_{\ell\mid ABC,\ell>2}\frac{\ell-1}{\ell-2}
\ll \log\log N.
\]
The large residual primes `r_1,r_2` contribute factors `1+O(1/R)` and do not consume a logarithmic density saving.

Thus, for fixed `h_i,r_i,n,k`,
\[
\#\{(p_1,p_2)\}\ll
\frac{Gg}{R\max(|h_1|,|h_2|)}
\frac{\log\log N}{L^2},
\qquad L=\log N.
\]

### 4. Both residual prime-density factors survive

The residual restriction is an exact one-count prime support, not a weighted von-Mangoldt replacement. For each copy,
\[
\#\{r\asymp R:r\text{ prime}\}\ll \frac{R}{\log R}\asymp \frac RL
\]
uniformly on compact beta cells because `log R=(2\beta-1)L` and `2\beta-1` has fixed positive margins.

There is no factorization multiplicity for a prime residual. Also `\mu(r)=-1` on each prime copy, so after the positive second moment the product sign is `+1`; no Möbius cancellation is claimed or reused.

Summing the Selberg bound over the two prime residuals and material frequencies gives
\[
\sum_{h_1,h_2}\frac1{\max(|h_1|,|h_2|)}\ll H,
\]
and therefore
\[
\mathcal I^{\ne0}_{n,k;\,r\text{ prime}}
\ll
\frac GR\,H\left(\frac RL\right)^2\frac{\log\log N}{L^2}
=
\boxed{
\frac{P\log\log N}{L^4}
}.
\]
Hence the **raw centered incidence genuinely gains four prime-density logarithms**: two from the giant-prime Selberg pair and two from the two residual-prime copies.

### 5. Physical normalization threshold

The inherited equality energy-to-linear conversion has the critical shape
\[
|\mathcal U|\ll \frac{Q_0}{\sqrt H}\,\mathcal E^{1/2},
\qquad
\mathcal E_{\rm diag}\asymp Q_0P,
\]
so the critical energy gives `N`.

If the fully restored prime-residual centered energy were literally
\[
\mathcal E_{\rm prime}^{cent}
\ll Q_0P\,L^{-4+o(1)},
\]
then
\[
|\mathcal U_{\rm prime}|
\ll N L^{-2+o(1)}=o(N/L),
\]
and the physical prime-residual equality component would be deleted.

However Route262/G591 explicitly classifies the sieve factor as a **raw/per-cell support gain** and warns that the complete Route125 equality restoration carries fixed logarithmic costs not numerically frozen in the promoted normalization. Parameterize the total energy-level restoration overhead by `L^{B_rest}`. Then the strongest conclusion available from the raw count is
\[
\mathcal E_{\rm prime}^{cent}
\ll Q_0P\,L^{-4+B_{rest}+o(1)},
\]
which yields
\[
|\mathcal U_{\rm prime}|
\ll N L^{-2+B_{rest}/2+o(1)}.
\]
Therefore the exact logarithmic threshold for physical little-oh is
\[
\boxed{B_{rest}<2.}
\]
Equivalently, to fit Route253's target `Q_0P L^{-2-2\eta}`, one needs `B_rest\le2-2\eta` for some fixed `\eta>0`.

The permitted Routes253/262 do not numerically certify `B_rest<2`; indeed Route262's guardrail says precisely that the raw two-log sieve gain is not by itself a fully restored theorem. Therefore this provisional does **not** promote the raw `L^{-4}` to an unconditional physical component deletion.

## Provisional classification

- equality prime-residual `k=0` is literal diagonal: **proved lemma**;
- `k\ne0` gives `r_1\ne r_2` and `g=(h_1,h_2)|k`: **proved lemma**;
- two giant-prime Selberg factor `L^{-2}`: **literature-dependent, primary source checked directly**;
- two residual prime-density factors `L^{-2}`: **literature-dependent/standard upper sieve, primary source checked directly**;
- singular factor uniformity: **proved, at most `O(loglog N)`**;
- raw centered prime-residual incidence `P L^{-4+o(1)}`: **proved local/component support bound**;
- fully restored physical deletion from Routes253/262 alone: **not certified without `B_rest<2`**;
- exact weakest normalization condition: **`B_rest<2`**;
- Goldbach: **OPEN**.

Finite diagnostics in `CHECKER.py` passed 181,344 zero-shift toy tuples and 66,120 prime-residual gcd identities; they are diagnostic only.
