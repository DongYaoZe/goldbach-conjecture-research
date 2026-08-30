# G223 RESULT — Li 2026 almost-all general moduli do not control the Route097 complement

Date: 2026-08-30  
Durable child: `goldbach-g223-260830`  
Logical session: `s_920ec63305a3caa15419ac24`

## Verdict

**`route_negative / fixed-residue-only partial touch`.**

Runbo Li's 2026 v6 general-moduli machinery does **not** supply a theorem strong enough to control the signed `mu(q)`-weighted Route086/097 nonfactorable complement as currently stated.

The decisive points are:

1. The actual-prime Theorem `t22` is only stated for **almost all** moduli. Li v6 gives no explicit exceptional-set cardinality/rate and no weighted exceptional bound such as `sum_{q in E}1/phi(q)`.
2. Consequently an exceptional set of size `Q/log x=o(Q)` is compatible with the theorem. This is large enough to contain the entire G197 prime residual (`asymp Q/log Q`, fixed `mu=-1`) or any fixed-open semiprime residual (`asymp Q/log x`, fixed `mu=+1`). After restoring `Lambda` and the remaining Route086 logarithmic weight, such uncontrolled exceptions can support `N/log N` and then `N` scale respectively. Li's theorem does not say that this happens; it simply does not exclude it.
3. The strong full-modulus L1 theorem `t21` has arbitrary logarithmic saving, but it is for constructed minorants/majorants `rho_j`. Section 2.5 explicitly says that for `theta>=1/2` Li **cannot obtain any nontrivial lower bound for the full-mean constant `C_0(theta)`**. Thus `t21` cannot be transferred to a quantitative actual-prime exceptional theorem in the post-root range from the printed source.
4. `C_0^*(theta)>0` is genuinely available for almost all moduli below `17/32` (for example the source gives `C_0^*(0.529)>=0.3579`), but this is only a constant-factor one-sided prime lower bound. It is not a centered asymptotic and does not produce cancellation against the signed `mu(q)` weight or justify sectorwise principal deletion.
5. Most decisively, Li explicitly assumes from the introduction onward that the residue `a` is a **fixed nonzero integer**. Route086/097 requires the residue `a=N`, growing with `x~N`. No uniformity in a growing residue is stated. Hence the published theorem interface cannot be invoked directly for Goldbach even on a favorable modulus anatomy.

Goldbach remains open.

## 1. Exact general-modulus interface

For `q~Q=x^theta`, Theorem `t21` gives for the constructed `rho_0,rho_1`

\[
\sum_{q\sim Q,(q,a)=1}|\Delta_{\rho_j}(q)|
\ll_A \frac{x}{(\log x)^A}.
\]

Therefore the **approximants themselves** have quantitative exceptional control: Markov gives, for threshold `x/(Q log^B x)`,

\[
\#E_{\rho_j}\ll \frac{Q}{(\log x)^{A-B}}.
\]

But the detailed lower-bound section then states:

> `Hence we cannot get any nontrivial lower bound for C_0(theta) for theta >= 1/2.`

So there is no source-supported route from this excellent `rho_0` L1 estimate to a comparably strong prime theorem beyond the square-root barrier.

The actual-prime Theorem `t22` instead states only

\[
\frac{C_0^*(\theta)x}{\phi(q)\log x}
\le \pi(x;q,a)\le
\frac{C_1^*(\theta)x}{\phi(q)\log x}
\]

for **almost all** `q<=Q`. The v6 source gives no explicit `#E`, no rate for the density-one exceptional set, and no exceptional `1/phi(q)` or Möbius-weight estimate. The high-dimensional Harman-sieve lemmas used specifically for `C_0^*,C_1^*` are themselves stated only as holding for "almost all" moduli.

Hence the strong arbitrary-`A` exceptional estimate for `rho_j` must not be silently assigned to the actual primes in `t22`.

## 2. Quantitative obstruction from G197

G197 proved that the Route097 nonfactorable complement contains:

- a positive-density squarefree giant-prime/cofactor family `q=pm`;
- prime moduli of order `Q/log Q`, fixed `mu=-1`;
- fixed-open semiprime cells of order `Q/log x`, fixed `mu=+1`;
- positive-density subfamilies of each Möbius sign.

Since `Q/log x=o(Q)`, Li's qualitative "almost all" statement may discard an entire prime/semiprime residual cell.

Granting the most favorable reduction to a prime AP packet, each `q~Q` contributes at natural prime-count scale `x/(Q log x)`. On `Q/log x` uncontrolled moduli, replacing the prime indicator by `Lambda` restores a factor `log x`, permitting total scale

\[
\asymp \frac{x}{\log x}.
\]

The remaining Route086 fixed-share factor `log b~log N` can then lift this to raw `N` scale. Thus a merely density-zero exceptional set is quantitatively insufficient for the required `o(N/log N)` target.

## 3. Why positive `C_0^*` is not enough

Li's Mikawa/Harman constructions give positive almost-all constants throughout much of the first post-root collar; for example the v6 table records

\[
C_0^*(0.517)\ge0.6033,
\quad
C_0^*(0.525)\ge0.4499,
\quad
C_0^*(0.529)\ge0.3579.
\]

This can prove many progressions contain primes. It cannot by itself estimate a signed centered Route086 sum. On a good modulus the uncertainty from the lower bound alone can still be

\[
(1-C_0^*(\theta))\frac{x}{\phi(q)\log x},
\]

a main-scale quantity. Multiplication by `mu(q)` changes its sign but gives no theorem asserting cancellation. Route093 bookkeeping also forbids dropping a partial arithmetic principal before all anatomies are recombined.

## 4. Sections 3--4: a narrow formal contact, not a usable Goldbach theorem

Section 3's full-mean lower bound for two-factored moduli still requires the Maynard-type conditions

\[
2\theta_1+\theta_2\le1-2\varepsilon,
\qquad
7\theta_1+12\theta_2\le4-\varepsilon,
\]

and explicitly says there is no nontrivial `C_0(theta_1,theta_2)` if either fails. This does not repair the G197 no-factor interval.

Section 4 is more interesting. Theorem `t41` allows arbitrary divisor-bounded bilinear modulus weights, so after selecting `q=pm` its coefficient class can encode the squarefree/Möbius cofactor. Theorems `t47` and `t413` repeatedly print the branch

\[
C_1'(\theta_1,\theta_2)=C_0'(\theta_1,\theta_2)=1
\]

when

\[
\theta_1+3\theta_2<1,
\quad
\theta_1+\theta_2<\frac{29}{56},
\quad
\theta_2<\max\left(\frac{1-2\theta_1}{2},\frac{2-2\theta_1}{5}\right).
\]

For the G197 giant-prime map

\[
\theta_1=t-s,\qquad \theta_2=s,\qquad 0<s<2t-1,
\]

these printed inequalities hold throughout

\[
\boxed{\frac{17}{33}<t<\frac{29}{56}},
\qquad
\frac{29}{56}-\frac{17}{33}=\frac5{1848}\approx0.00270563.
\]

So Li Section 4 **formally touches** the positive-exponent giant-prime/cofactor complement in a narrow fixed-residue sliver.

This is not promoted to a Route086 cell for four reasons:

- the residue remains fixed, not `a=N`;
- prime moduli have no two-growing-factor decomposition and remain uncovered;
- `C'_0=C'_1=1` supplies at most a qualitative `o(x/log x)` sandwich transfer to primes, not the log-power saving needed after Route logarithmic weights are restored;
- the introduction's explicit Fouvry actual-prime bilinear condition does **not** algebraically cover the same giant-factor orientation, although the Section 4 branch is printed repeatedly. The proof only attributes branches (2)--(6) collectively to several prior theorems, so this surprising branch needs a separate hostile provenance audit before any promotion.

Thus this is a useful theorem-interface lead, not a certified new complete residual theorem.

## 5. Growing-residue no-match

Li's primary TeX explicitly says:

> `From here, we suppose that a in Z \ {0} is fixed.`

Main Theorem `t11` likewise says "for any fixed `a`", and the paper describes its results as distributions in fixed residue classes. No range `|a|<=x^C`, no `max_a`, and no implied-constant uniformity in a growing residue is stated.

Route086/097 requires

\[
cd\equiv N\pmod q,
\]

so `a=N`. This is an independent no-match. Restricting to `(q,N)=1` does not solve it.

## Final classification

| Interface | G223 classification |
|---|---|
| `t21` full L1 for `rho_j` | strong, but approximants only |
| nontrivial `C_0(theta)` for `theta>=1/2` | explicitly unavailable |
| `t22` actual-prime lower/upper bounds | positive constant-factor bounds for almost all q |
| quantitative `t22` exceptional cardinality | not stated in Li v6 |
| exceptional `1/phi(q)` / Möbius weight | not stated |
| prime/semiprime G197 cells may be wholly exceptional | yes |
| `C_0^*>0` yields signed centered cancellation | no |
| Section 3 first factored case | still Maynard-factor restricted |
| Section 4 bilinear `C'_0=C'_1=1` | formal fixed-residue contact for `17/33<t<29/56` |
| prime-modulus residual | still uncovered by two-factor package |
| growing Goldbach residue `a=N` | published source no-match |
| complete Route097 complement | not covered |

The weakest useful extension would need a growing-residue-uniform theorem and either an actual-prime signed/factored discrepancy with enough logarithmic saving after all Route086 weights are restored, or an almost-all theorem with an explicit **weighted** exceptional mass that is `o(N/log N)` after those weights.

## Provenance

Primary archive: `literature/runbo_li_2602.20917v6.tar`  
SHA-256: `B0FC912E5FA29B6D14A6D17DE487E67C703A9CAD87888AB39E9464A3D97AE392`

Cached exact primary TeX: `outputs/G223/sources/main.tex`  
SHA-256: `B4199A6AD96DB87E18DC8A055A14132DC99DA6532FCB2074723F0F06B3E51FD4`

No Lean/lake. No push.
