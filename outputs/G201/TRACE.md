# G201 TRACE — hostile balanced-semiprime theorem audit

Date: 2026-08-30 (+08:00)
Durable child: `goldbach-g201-260830`
Logical session: `s_8f84ae454b80b2ef6ecc7347`
Run: `r_27603954e99b9d72d9d81e33`
Scope rule: only `outputs/G201` was written.  No Lean/lake.  No push.

## 1. Task and protocol read

Read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G201.md`;
- surrounding parent routes 090, 091, 093, 094, 096, 097, 098, 099, 100;
- child results G183, G187, G188, G196, G197 used by Route098.

Task restated: start from
\[
q_1q_2b+p_1p_2d=N
\]
in the first Maynard corridor; attack every current-theorem claim for the **complete** balanced-semiprime arithmetic cell, tracking prime-family multiplicities, Cauchy losses, composite-modulus interfaces, fixed target, principal/zero modes, and strict endpoints; quantify the weakest new theorem at \(t=21/40\) and near \(17/33\); do not hide behind fixed-factor slices or partial zero-mode deletion.

## 2. Primary-source checks

### 2.1 Bettin--Chandee

Primary cached source:
`literature/bettin_chandee_1502.00769_source`
SHA-256 `2755E3FDBF4F5E12E5EC1763FB3FCFFF2BFC5D5874657E8A105FCE8BC49CBB22`.

Read theorem `thm:boundTri` directly from the gzipped TeX.  It bounds
\[
\mathcal B(M,N,A)=\sum_{a,m,n}\alpha_m\beta_n\nu_a e(\theta a\bar m/n)
\]
by the separated coefficient \(L^2\) norms times
\[
\left(1+\frac{|\theta|A}{MN}\right)^{1/2}
\left[(AMN)^{7/20+\varepsilon}(M+N)^{1/4}
+(AMN)^{3/8+\varepsilon}(AN+AM)^{1/8}\right].
\]
The source allows arbitrary coefficient sequences; the proof explicitly uses Cauchy--Schwarz to produce the printed \(L^2\)-norm interface.

Goldbach mapping on the primitive symmetric cell:
\[
A_{BC}=H=N^{2t-1},\quad M=C=N^t,\quad N_{BC}=A=N^t,\quad \theta=N.
\]
Therefore
\[
\theta H/(AC)\asymp1.
\]
The growing target is harmless in BC.

Independent exponent recomputation:

- coefficient norms contribute \(N^{2t-1/2}\) at power accuracy;
- first theorem factor contributes \(N^{(33t-7)/20}\);
- Poisson prefactor contributes \(N^{1-2t}\).

Hence
\[
E_{BC,1}=\frac{3+33t}{20}.
\]
The second term similarly gives \(E_{BC,2}=15t/8\).

At \(t=21/40\): \(E_{BC,1}=813/800\), \(E_{BC,2}=63/64\).

### 2.2 Maynard uniform residue theorem

Primary TeX:
`outputs/G127/sources/maynard_III/Uniform.tex`
SHA-256 `E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`.

Read Proposition `prpstn:Zhang` directly.  Its relevant hypotheses are:

- full sums over \(q_1\sim Q_1\) and \(q_2\sim Q_2\);
- \(Q_1Q_2=x^{1/2+\delta}\);
- \(Q_1^7Q_2^{12}<x^{4-10\varepsilon}\);
- \(x^{2\delta+\varepsilon}Q_1<N<x^{1-\varepsilon}/Q_1\);
- reduced residue classes;
- arbitrary divisor-bounded coefficients with the stated Siegel--Walfisz input.

Thus there is no missing \(q_1/q_2\) family count **when** the factor sizes are legal.

Using the already-derived diagonal translation and checking algebra gives the small-divisor window
\[
N^{2t-1+\varepsilon}<r<N^{(4-7t)/5-2\varepsilon}.
\]
Balanced semiprime divisors have exponent \(t/2\).  Since
\[
t/2>(4-7t)/5\iff t>8/19,
\]
all present \(t>1/2\) balanced cells are excluded by factor size.

### 2.3 Wright fixed factor

Primary TeX:
`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`
SHA-256 `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`.

Read theorem `BCimprovement` directly.  It estimates
\[
\sum_{a,m,n}\alpha_m\beta_n\nu_a e(\theta a\bar m/(nR))
\]
for one fixed external integer \(R\), with printed prefactor
\[
(AMN)^{1/2}R^{1/4}
\left(1+\frac{|\theta|A}{MN}\right)^{1/4}
\]
and five bracketed terms.  There is no mean over \(R\).

Map \(R=q_1=N^\rho\), remaining denominator variable \(q_2\), argument product \(c=p_1p_2\), frequency \(h\).  Then
\[
A_w=H,\quad M_w=C,\quad N_w=A/R,\quad \theta=N,
\]
so
\[
\theta A_w/(M_wN_w)\asymp R.
\]
Hence the target multiplier costs an additional \(R^{1/4}\).  Recomputing the third bracket term gives exactly
\[
W_3=\frac{37t+1}{20}-\frac\rho2.
\]
This confirms that the prior Wright normalization already contained the target penalty.

For a balanced semiprime, \(\rho=t/2\).  The external \(R\)-family has \(N^\rho/\log N\) members.  Triangle restoration costs \(N^\rho\); hypothetical square-root aggregation costs \(N^{\rho/2}\).  Even granting the latter leaves
\[
W_{3,\sqrt R}=\frac{37t+1}{20}.
\]
Exact values:

- \(t=17/33\): \(331/330\);
- \(t=21/40\): \(817/800\);
- legal triangle at \(21/40\): \(461/400\).

Thus a fixed factor slice is not a theorem for the complete cell.

### 2.4 Shao--Shparlinski--Wijaya

Current published Cambridge source checked:
Xuancheng Shao, Igor E. Shparlinski, Laurence P. Wijaya,
*Sums of Kloosterman sums over square-free and smooth integers*, Bull. Aust. Math. Soc. 113 (2026), 404--416, DOI `10.1017/S0004972725100609`, published online 20 Nov 2025.

Published Theorem 2.2 fixes a prime modulus \(p\), assumes \(N\ge p^{1/2}\), \(y\ge\log N\), and gives
\[
|R_{\mathsf K}(N,y)|
\ll \Psi(N,y)y^{1/2}p^\beta N^{-\gamma+o(1)}.
\]
In the subpower-smooth regime the \(y^{1/2}\) can be dropped, but a balanced semiprime has largest prime factor of square-root size.  Power-sized \(y\) is therefore unavoidable if one tries to include the cell, destroying the relevant smooth gain.  The printed theorem also fixes prime modulus.  Neither interface supplies the desired complete semiprime-modulus theorem.

### 2.5 Deng

Primary PDF:
`outputs/G185/sources/deng_1999.pdf`
SHA-256 `190E399B5F840B1E2E17BF7FA0FBFDAFFF5AE8EEA1034C56E8A02F0AD0C4026B`.

Text extracted directly from p. 285 (no OCR).  For positive integers \((a,q)=1\) and
\[
q\le X/\log^{3/4}X,
\]
Deng proves
\[
S(X,a,q)\ll Xd(q)
\left(q^{-1/2}\log^{5/2}X+q^{1/5}X^{-1/5}\log^{13/5}X\right).
\]
It is arbitrary-modulus, so composite modulus is not the obstruction.  The prior direct substitution was rechecked: its favorable polygon never enters strict symmetric high-high \(t>1/2\).  In addition, its coefficient is the Möbius function, not an arbitrary isolated \(\Omega=2\) selector.

### 2.6 Blomer--Pascadi

Primary TeX:
`literature/blomer_pascadi_2607.24311/main.tex`
SHA-256 `77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`.

Read Theorem `thm:bilinear-forms-general` directly.  It is valid for arbitrary modulus \(c\) and contains
\[
H(M,N,c)\supset \frac{M^{1/15}+N^{1/15}}{c^{1/15}}.
\]
The exact fixed-modulus finite-Fourier bridge from the reciprocal phase has full Parseval energy.  Rechecking the G188 algebra with \(H=q^r\) shows this displayed term has theorem/trivial ratio bounded below by \(q^{-r/2}\), while complete-shell normalization requires strictly better than \(q^{-r}\).  Hence the theorem cannot close a symmetric \(t>1/2\) shell through that bridge.  Again arbitrary compositeness itself is allowed.

### 2.7 Korolev

Checked arXiv:1610.09171 / published theorem interface.  Theorems for general modulus and arbitrary bounded multiplicative coefficients are logarithmic-saving statements.  The Möbius power-saving theorem assumes prime modulus and states \(q^{-c\varepsilon^4}\) with an unspecified absolute \(c>0\).  This does not cover the balanced semiprime modulus cell.

## 3. Prime-family and gcd bookkeeping

Let \(P=N^{t/2}\).  By PNT in fixed multiplicative intervals,
\[
\#\{p\asymp P\}\asymp P/\log N.
\]
Therefore
\[
\#\{q_1q_2\asymp N^t\}\asymp N^t/\log^2N
\]
and similarly for \(p_1p_2\).  The complete four-prime family has only logarithmic codensity.

Nonprimitive layers:

1. If \((a,N)>1\), one large \(q_i\asymp P\) divides fixed \(N\).  There are \(O_t(1)\) choices because the product of too many such primes would exceed \(N\).  With the other three prime families and the fact \(D<A\), a crude at-most-one-\(d\) count is \(N^{3t/2}\) up to logs, hence power-small for \(t<2/3\).
2. If \((a,c)>1\), the common prime divides \(N\).  Fixing that prime leaves two prime families, giving \(N^t\) up to logs, again power-small.
3. Squares do not contribute to Möbius because \(\mu(p^2)=0\).

Thus the hard residual may be reduced to four distinct primes with \((ac,N)=1\).  This also legitimizes the inverse of the target in fixed-modulus Fourier formulas when that orientation is used.

## 4. Principal mode audit

For the macroscopic cell, the Poisson zero frequency per \((a,c)\) has lattice factor \(D/A\).  Summing semiprime supports and restoring physical \(\log b\log d\) gives
\[
\frac{A}{L^2}\frac{C}{L^2}\frac{D}{A}L^2
=\frac{CD}{L^2}
\asymp\frac{N}{L^2},\qquad L=\log N.
\]
So the semiprime principal term is absolutely negligible at the \(N/L\) target.  This does **not** invoke Route093.  Route093's arbitrary-log zero-mode cancellation remains unavailable on a partial arithmetic subsector; the present estimate is simply a positive counting bound specific to the semiprime density.

This resolves a bookkeeping ambiguity in the parent discussion: the balanced-semiprime obstruction is genuinely off-zero.

## 5. Exact theorem-strength thresholds

### 5.1 Current BC deficit

\[
\Delta_{BC}(t)=E_{BC,1}(t)-1=\frac{33t-17}{20}.
\]

- \(t=17/33\): \(0\) (but the theorem has \(N^\varepsilon\), so equality is not a usable endpoint).
- \(t=21/40\): \(13/800\).
- \(t=9/17\): \(2/85\).

If a new complete semiprime theorem gains \(N^{-\eta}\) relative to this BC term and still has \(N^\varepsilon\) loss, require \(\eta>\Delta_{BC}(t)\).

If the gain is \(P^{-\sigma}\), \(P=N^{t/2}\), require
\[
\sigma>\frac{2\Delta_{BC}}t=\frac{33t-17}{10t}.
\]
At \(21/40\), \(\sigma>13/210\).

Near \(t_0=17/33\), putting \(t=t_0+\delta\):
\[
\Delta_{BC}=33\delta/20,
\qquad
\sigma>\frac{33\delta}{10(t_0+\delta)}.
\]

### 5.2 Optimistic Wright-after-sqrt deficit

\[
\Delta_W(t)=\frac{37t-19}{20}.
\]

- \(t=17/33\): \(1/330\).
- \(t=21/40\): \(17/800\).

Thus an actual mean theorem over the fixed factor \(R\) would have to beat square-root aggregation by more than this amount.  In \(P\)-units:
\[
\sigma>\frac{37t-19}{10t}.
\]
This is \(1/85\) at \(17/33\) and \(17/210\) at \(21/40\).  Therefore a Wright-repair theorem is strictly stronger than a direct complete-cell BC improvement.

### 5.3 Raw critical theorem

After suppressing fixed polylogarithmic physical amplitudes, the off-zero raw four-prime reciprocal sum has critical Goldbach scale \(N^{2t}\), because the Poisson prefactor is \(N^{1-2t}\).  Hence any theorem of the form
\[
\mathcal B_{BS}(t)\ll N^{2t-\eta}\log^{O(1)}N
\]
with fixed \(\eta>0\) suffices.

At exact exponent \(2t\), an explicit logarithmic saving is required.  The semiprime \(L^2\) norms contribute roughly \(L^{-2}\), but the physical \(\log b\log d\) restores \(L^2\), so the current BC endpoint does not become \(o(N/L)\) merely from support density.  A standard \(N^\varepsilon\) theorem therefore needs strict power room.

## 6. Hostile conclusions by proposed shortcut

- **“Balanced semiprime is rare.”** Refuted: only logarithmic codensity.
- **“Maynard covers any two-prime modulus.”** Refuted: it covers factorable moduli with a divisor in a tiny size window; balanced factors are far too large.
- **“BC loses because the modulus is composite.”** Refuted: BC accepts arbitrary denominator support.  Its failure is the exponent \(13/800\) at \(21/40\).
- **“Wright fixed \(R\) closes after summing \(R\).”** Refuted: legal triangle loses the full family; even gifted square-root aggregation leaves positive exponent deficit.
- **“The fixed Goldbach target is harmless everywhere.”** Refuted in Wright: the conductor ratio is \(\asymp R\) and costs \(R^{1/4}\).  Confirmed harmless in BC: ratio \(\asymp1\).
- **“SSW smoothness absorbs balanced semiprimes.”** Refuted: square-root-sized prime factors force power-sized smoothness cutoff and the published theorem pays for it; printed modulus is prime.
- **“Deng handles composite moduli, so it handles this cell.”** Refuted: arbitrary modulus yes, but its useful geometry excludes symmetric strict high-high and its coefficient interface does not isolate \(\Omega=2\).
- **“Fixed-modulus Kloosterman bounds exploit semiprime modulus enough.”** Refuted for the audited current Blomer--Pascadi bridge: exact Fourier/Parseval normalization needs twice the available exponent in the decisive term.
- **“Delete the semiprime h=0 term by Route093.”** Illegal.  Instead the semiprime principal term is bounded directly by \(O(N/L^2)\).

## 7. Final decision

No audited current theorem closes the complete balanced-semiprime arithmetic cell at \(t=21/40\), nor a relative-open interval immediately to the right of \(17/33\).

The weakest clean new fixed-power target found is a theorem averaging all four prime families in the reciprocal phase and improving the current BC first term by
\[
N^{-\eta},\qquad \eta>\frac{33t-17}{20}.
\]
At \(21/40\): \(\eta>13/800\), equivalently \(P^{-\sigma}\) with \(\sigma>13/210\).  At \(17/33+\delta\): \(\eta>33\delta/20\).  A fixed-factor Wright mean is not the weakest target.

Goldbach remains open.
