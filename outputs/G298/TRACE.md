# G298 TRACE — Route124 primary-source exponent audit

Date: 2026-08-30
Durable child: `goldbach-g298-260830`
Logical session: `s_ae1d6ce6f8dca6af65880e7c`
Active run: `r_47cd0e4006b1a3d9e9696528`

## Independence / scope

- Read `tasks/G298.md` first.
- Read `00_RESEARCH_PROTOCOL.md` and parent synthesis Routes116--126. I also read Route111 only to check what the literal residual block represents before making the final novelty classification.
- Read Route124 directly.
- Independently inspected the local primary-source archives for Bettin--Chandee and Wright.
- **Did not read `outputs/G297/RESULT.md` or `outputs/G297/TRACE.md`, nor any sibling RESULT/TRACE used as an independent duplicate.**
- No Lean/lake. No push. No destructive git operation.
- User-owned write scope is `outputs/G298` only. The project protocol also asks for shared `audit/ACTIVITY.jsonl`; that conflicts with this child's explicit ownership restriction, so I did not edit the shared audit file. This TRACE is the child-local activity record.

## Sources actually audited

1. `synthesis/PARENT_ROUTE_124_quotient_isolating_BC_endpoint_region_candidate.md`
   - SHA-256: `25ca3e517d1f468bf5cf06bcbcd96cddb27cc33144ee78189a5ab29bb0aacdc5`
2. Bettin--Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769v1 / Adv. Math. 328 (2018), 1234--1262.
   - local archive: `literature/bettin_chandee_1502.00769_source`
   - SHA-256: `2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`
   - current arXiv PDF checked at printed p.25: (7.1) is the four-term unperturbed estimate; (7.2) is the smooth-perturbation estimate used after reciprocity.
3. Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2 (2026).
   - local archive: `literature/wright_2604.25177_source`
   - SHA-256: `dc6d5309d2a5cfc87e6f5fd02d1a39855683fb15e330928e46b39e053917a3e2`
   - Theorem 2.1 checked on printed p.4; proof final display checked on printed p.7.

## Exact gcd layer

For a Route124 dyadic block

\[
S_{A,B,Y}(N)=\sum_{ab+y=N}\mu(a)\mu(y)(\log b)W_A(a)W_B(b)W_Y(y),\qquad AB\asymp N,
\]
put
\[
d=(a,y),\qquad a=dm,\quad y=dn,\quad K=N/d.
\]
Since `d | a,y` and `ab+y=N`, necessarily `d|N`. On nonzero Möbius support, `a` and `y` are squarefree; hence `d,m,n` are pairwise coprime, in particular `(m,n)=1`, and
\[
\mu(dm)\mu(dn)=\mu(m)\mu(n).
\]
The equation becomes
\[
mb+n=K.
\]
The ranges are
\[
m\asymp A/d,\qquad n\asymp Y/d,\qquad b\asymp B\asymp N/A.
\]
Also `d\ll Y` on a nonempty dyadic block.

## Exact quotient isolation and the reciprocity phase

Choose a fixed smooth function `V` with `V(1)=1` and support containing no other integer (for example support in `(3/4,5/4)`). Then, because `(m,n)=1`, the exact equality `mb+n=K` can be represented by summing over the progression
\[
b\equiv K\bar m\pmod n
\]
with the multiplier
\[
V\!\left(\frac{K-mb}{n}\right).
\]
Indeed the quotient `(K-mb)/n` is an integer on that progression and the support of `V` forces that integer to be exactly 1.

For fixed `m,n`, let the remaining smooth `b`-weight be `F(b)`. Poisson summation in this progression gives, with the standard convention `\widehat F(\xi)=\int F(x)e(-\xi x)dx`, terms
\[
\frac1n e\!\left(\frac{hK\bar m}{n}\right)
\int F(x)V\!\left(\frac{K-mx}{n}\right)e\!\left(-\frac{hx}{n}\right)dx.
\]
With `u=(K-mx)/n`, this is
\[
\frac1m e\!\left(\frac{hK\bar m}{n}-\frac{hK}{mn}\right)
\int \widetilde F_{m,n}(u)V(u)e\!\left(\frac{hu}{m}\right)du.
\]
For `(m,n)=1`, elementary reciprocity gives
\[
\frac{\bar m}{n}+\frac{\bar n}{m}\equiv\frac1{mn}\pmod1,
\]
so the exponential is **exactly**
\[
\boxed{e\!\left(-\frac{Kh\bar n}{m}\right)}.
\]
Thus the potentially dangerous smooth reciprocity correction cancels against the phase introduced by changing variables in the Poisson integral. It is not being silently discarded.

The Poisson prefactor is `1/m\asymp d/A`. Since the `u`-integral is over a fixed compact set and contains `e(hu/m)`, integration by parts truncates to
\[
|h|\ll (A/d)(\log N)^C.
\]
Dyadically the worst nonzero frequency block has
\[
H\asymp A/d.
\]
Negative and positive `h` are handled separately by changing the sign of `theta`.

The joint smooth amplitude left by the integral depends on normalized `h,m,n`, but on each dyadic box all normalized derivatives are polylogarithmically bounded. Standard smooth Fourier/Mellin separation therefore writes it as a rapidly convergent superposition of product weights, with only polylogarithmic loss. This is the necessary coefficient-separation step for an arbitrary-coefficient trilinear theorem; no power-sized family count appears.

## Wright variable map

For the largest dyadic nonzero `h` block, the phase is
\[
e\!\left(\vartheta\frac{a_{\rm th}\overline{m_{\rm th}}}{n_{\rm th}}\right)
=e\!\left(-\frac{(N/d)h\bar n}{m}\right).
\]
Hence
\[
\boxed{
A_{\rm th}=H\asymp A/d,\qquad
M_{\rm th}=Y/d,\qquad
N_{\rm th}=A/d,\qquad
R=1,\qquad
\vartheta=\pm N/d.}
\]
Here Wright's inverse variable `m_th` is original `n`, and Wright's denominator variable `n_th` is original `m`.

The conductor factor is therefore
\[
\boxed{
\left(1+\frac{|\vartheta|A_{\rm th}}{M_{\rm th}N_{\rm th}}\right)^{1/4}
=\left(1+\frac NY\right)^{1/4}}
\]
at the largest frequency block. It is independent of `d`.

## Hypotheses / primitive issues

- Wright Theorem 2.1 assumes `M_th \ll N_th^2`. Here this is
  \[
  Y/d\ll (A/d)^2\iff Yd\ll A^2.
  \]
  In Route124's polygon `alpha>=1/2` and `11 alpha+2 gamma<=6`, one has `gamma<=1/4<alpha`; since `d\ll Y`, `Yd\ll Y^2\ll A^2`. So the hypothesis holds with room.
- Wright also assumes `R\ll M_th^C` for a large fixed `C`; `R=1` makes this automatic whenever the block is nonempty.
- Wright's setup states `vartheta` is a nonzero integer. Since `d|N`, `vartheta=±N/d` is exactly such an integer. The theorem is pointwise in that parameter; no average over the fixed Goldbach target is required.
- The trilinear sum requires `(m_th,n_th R)=1`. At `R=1` this is exactly `(n,m)=1`, already supplied by the gcd extraction.
- There is **no theorem hypothesis** `(vartheta,n_th)=1`, `(a_th,n_th)=1`, or primitivity of the additive phase. Frequency `h` and the fixed integer `N/d` may share factors with the denominator. The only inverse that must exist is `\bar n (mod m)`, ensured by `(m,n)=1`.

## Norms, outer factor, and all five exponents

After smooth separation the three coefficient sequences are bounded by polylogs, so their L2 norms contribute
\[
(A_{\rm th}M_{\rm th}N_{\rm th})^{1/2}N^{o(1)}.
\]
Together with the identical square-root length factor in Wright Theorem 2.1, and the Poisson prefactor `d/A`, the common power before Wright's five parenthesized terms is
\[
\frac dA\,(A_{\rm th}M_{\rm th}N_{\rm th})
\left(\frac NY\right)^{1/4}
\asymp N^{1/4}A Y^{3/4}d^{-2}.
\]
Substitution into the five terms of Theorem 2.1 **as stated** yields
\[
\begin{array}{c|c}
1 & N^{1/4}A^{7/8}Y^{3/4}d^{-15/8}\\
2 & N^{1/4}A^{9/8}Y^{1/2}d^{-15/8}\\
3 & N^{1/4}A^{4/5}Y^{17/20}d^{-19/10}\\
4 & N^{1/4}A Y^{11/20}d^{-9/5}\\
5 & N^{1/4}A^{11/8}Y^{1/4}d^{-15/8}.
\end{array}
\]
All `d`-powers are `<-1`, so summing the `d|N` family has no power loss (indeed the corresponding unrestricted positive `d` sums converge).

Writing `A=N^alpha`, `Y=N^gamma`, the five `N` exponents are
\[
\begin{aligned}
E_1&=\tfrac14+\tfrac78\alpha+\tfrac34\gamma,\\
E_2&=\tfrac14+\tfrac98\alpha+\tfrac12\gamma,\\
E_3&=\tfrac14+\tfrac45\alpha+\tfrac{17}{20}\gamma,\\
E_4&=\tfrac14+\alpha+\tfrac{11}{20}\gamma,\\
E_5&=\tfrac14+\tfrac{11}{8}\alpha+\tfrac14\gamma.
\end{aligned}
\]
Inside `alpha>=1/2`, `gamma>=0`, `11 alpha+2 gamma<=6`, the fifth dominates the other four. Exact differences are
\[
\begin{aligned}
E_5-E_1&=(\alpha-\gamma)/2,\\
E_5-E_2&=(\alpha-\gamma)/4,\\
E_5-E_3&=(23\alpha-24\gamma)/40,\\
E_5-E_4&=3(5\alpha-4\gamma)/40,
\end{aligned}
\]
and all are strictly positive throughout that polygon.

Finally
\[
\boxed{E_5=\frac{2+11\alpha+2\gamma}{8}}.
\]
Therefore
\[
\boxed{E_5=1\iff 11\alpha+2\gamma=6},
\]
and
\[
11\alpha+2\gamma\le6-\delta\implies E_5\le1-\delta/8.
\]
The source-level boundary in Route124 is exactly correct.

The exact rational arithmetic above is independently checked by `outputs/G298/exponent_audit.py`; its run is saved as `CHECK_OUTPUT.txt`.

## Primary-source discrepancies found

### 1. Wright's `(7.2) of [BC]` sentence is not literally correct

Wright Theorem 2.1, p.4, says: when `R=1`, the five-term theorem is `(7.2) of [BC]`.

In Bettin--Chandee's primary arXiv PDF, printed p.25:

- **(7.1)** is the four-term unperturbed asymmetric estimate with conductor exponent `1/4`;
- **(7.2)** is the two-term **smooth-perturbation** estimate with conductor exponent `1/2`, used to swap `M,N` after reciprocity.

Thus Route124/Wright should not cite BC `(7.2)` as the five-term `R=1` estimate. The relevant BC source is `(7.1)` (with one otherwise absorbed term restored if one wants Wright's five-term presentation). This is a citation/numbering correction, not an endpoint-exponent obstruction.

### 2. Wright Theorem 2.1 has an internal term-3 exponent mismatch

On Wright p.4, term 3 in the theorem statement contains
\[
\frac{M^{1/10}}{R^{3/20}A^{1/20}N^{3/20}}.
\]
But the proof's final display on p.7 contains
\[
\frac{M^{1/10}}{R^{3/20}A^{3/10}N^{3/20}}.
\]
The p.7 form agrees with the preceding `C_{1;R}` algebra and, at `R=1`, expands to the corresponding Bettin--Chandee (7.1) third term. For `A>=1` it is **stronger** than the p.4 statement. Hence the weaker theorem statement used in the five-exponent audit remains supported by the proof, but the paper contains a typographical/inconsistency issue that should be recorded.

Using the proof-corrected term changes only
\[
E_3\quad\text{to}\quad E_{3,\rm proof}=\tfrac14+\tfrac{11}{20}\alpha+\tfrac{17}{20}\gamma,
\]
with `d^{-33/20}`; it is even smaller and does not alter the binding fifth term or the boundary.

## Zero mode and family count

For `h=0`, the Poisson factor `1/m\asymp d/A` and the `(A/d)(Y/d)` number of `(m,n)` pairs give the absolute estimate
\[
|S_{d,h=0}|\ll (Y/d)\log N
\]
(up to fixed smooth-weight constants). Summing `d|N` gives `\ll Y\log N\log\log N`, harmless in the Route124 polygon.

There is no `q`- or `b`-localization/BDH family hidden in this argument. The only outer arithmetic family created here is `d|N`, whose nonzero-mode contributions carry powers `<-1` as above.

## Separate structural redundancy check

For the **literal block written in Route124**, an even simpler bound exists before any gcd extraction:
for fixed `y`, `ab=N-y`, so the number of positive `(a,b)` pairs is at most `tau(N-y)`. Therefore
\[
|S_{A,B,Y}(N)|\ll (\log N)\sum_{y\asymp Y}\tau(N-y)
\ll YN^{o(1)}\log N.
\]
In the Route124 polygon `gamma<=1/4`, this is `N^{1/4+o(1)}`, far stronger than the displayed BC/Wright endpoint estimate. Route111's exact residual has no compensating `N/Y` outer family; its additional singular-series factor is only polylogarithmic.

So the BC/Wright **exponent calculation is correct**, but for the literal `S_{A,B,Y}` written in the parent route it does not furnish genuinely new coverage. If Route124 is intended to estimate a normalized or replicated family larger than this literal block, that missing outer factor must be restored explicitly before claiming novelty.

## Final audit classification

- exact quotient-isolating Poisson/reciprocity phase: **PASS**;
- theorem-variable map and conductor: **PASS**;
- `M_th \ll N_th^2` in the claimed polygon: **PASS**;
- fixed `vartheta=±N/d`: **LEGAL / pointwise**;
- hidden primitive/unit requirement: **NONE beyond `(m,n)=1)`**;
- all five Wright-statement exponents: **PASS**;
- exact binding boundary `11 alpha+2 gamma=6`: **PASS**;
- Wright citation to BC `(7.2)`: **SOURCE-CITATION ERROR; use BC (7.1)**;
- Wright p.4 vs p.7 term-3 `A` exponent: **SOURCE TYPO/INCONSISTENCY; p.7 is stronger and boundary unchanged**;
- Route124 as genuinely new coverage for the literal displayed block: **NO; trivial divisor bound is stronger in this polygon**;
- Goldbach conjecture: **OPEN**.
