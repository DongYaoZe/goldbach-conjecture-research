# G531 TRACE — exceptional-character projection inside the full M1 covariance

Date: 2026-08-31  
Durable child: `goldbach-g531-260831`  
Logical session: `s_51ca87ec49abc2f908f7c704`  
Active run during work: `r_13586159bba3727c30feb344`

## T00 — session, task decoding, and isolation

Started a new Local Shell MCP durable logical session in Goal mode and bound it to

`goldbach-g531-260831`.

The task packet `tasks/G531.md` is UTF-16/BOM encoded in the current workspace. It was decoded read-only; no source file was modified.

Task goal, in condensed form:

- keep a possible Landau–Page/Siegel primitive quadratic character inside the **full q-dependent nonresonant covariance** rather than detaching its positive energy;
- start from repaired Route207 and G514's signed/determinant coordinates;
- test induced lifts, fixed target arithmetic, and determinant geometry;
- give the best honest nonexceptional mesoscopic conductor range from zero-free regions;
- do not infer smallness merely from uniqueness of an exceptional character.

Write discipline was restricted to `outputs/G531`. No Lean/lake command was used. No push was performed.

## T01 — project inputs read independently

Read the current versions of:

- `00_RESEARCH_PROTOCOL.md`;
- `synthesis/PARENT_ROUTE_207_M1_centered_covariance_critical_reduction.md`;
- G496 hostile repair;
- G497 signed/Gauss audit;
- G511 low-conductor structured-prime audit;
- G512 source audit of the conductor repair;
- G513 real/exceptional low-conductor audit;
- G514 primitive full-conductor signed Gauss/determinant attack;
- the relevant character-expansion sections of G461.

The inherited exact M1 scale is

\[
Q=N^{1/2},\quad M=PT_1T_2=N^\beta,\quad H=M/Q,
\]
\[
X=PT_1=QK,\quad K=H/T_2,\quad Y=HT_2,
\quad XY=QH^2,
\quad 4/7<\beta<7/12.
\]

The live Route207 covariance is

\[
\mathcal D_{nr}=\sum_{q\sim Q}\mu(q)\sum_{a(q)}^*\Delta_q(a)B_q(a).
\]

G496/G512 show that a **separate product variance** contains the low primitive-conductor positive energy

\[
\mathcal E_{<K}
\asymp\sum_{d<K}\frac{N^{o(1)}}d
\sum_{\psi\bmod d}^{*}|P_\psi T_{1,\psi}|^2,
\]

and that ordinary primitive large sieve only certifies the target product variance automatically for `d>=K`.

G497 proves the exact induced Gauss identity; G514 shows that a different aggregate h-Poisson treatment reaches the raw critical `Q^2H` and then the determinant equation `ab-qr=N` but no `K^-eta`.

## T02 — primary-source retrieval and inspection

Task-owned primary/author sources were downloaded only under `outputs/G531/sources`.

### Vaughan author notes

Robert C. Vaughan, *Math 571 Chapter 6: The Bombieri–Vinogradov Theorem*, 13 Jan 2025.

Directly checked:

- Theorem 1, ordinary Siegel–Walfisz;
- Theorem 2, character form `psi(x,chi)-delta(chi)x << x exp(-c sqrt(log x))` for `q<=log^A x`;
- Theorem 4, Basic Mean Value theorem, for comparison with G513/G511.

### Ford–Maynard–Tao

Kevin Ford, James Maynard, Terence Tao, *Chains of large gaps between primes*, arXiv:1511.04468.

Directly checked Lemma 2.1:

- at most one character violates the ordinary Landau–Page zero-free alternative at a chosen scale;
- if it exists it is quadratic;
- its conductor is squarefree apart from a factor at most 4.

This source is used only for the uniqueness/type statement, never as a smallness theorem for the projected physical component.

### Khale

Tanmay Khale, *An explicit Vinogradov–Korobov zero-free region for Dirichlet L-functions*, arXiv:2210.06457 / QJM 75 (2024).

Directly checked Theorem 1.1 and the classical low-height comparison in Section 2. The high-height denominator has the form

\[
10.5\log q+61.5(\log|t|)^{2/3}(\log\log|t|)^{1/3}.
\]

This is used with the low-height nonexceptional zero-free alternative and a standard truncated explicit formula to derive the range diagnostic in T08.

## T03 — reconstruct the exact induced character component before Cauchy

For one primitive nonprincipal `psi mod d`, write a squarefree physical modulus

\[
q=ds,\qquad(d,s)=1,
\]

and let `chi_{psi,s}` be the induced character modulo q:

\[
\chi_{\psi,s}(n)=\psi(n)1_{(n,s)=1}.
\]

The reciprocal-phase character expansion has one factor `1/phi(q)` and one Gauss sum. Retain the exact q-dependent nonresonant `(h,t2)` packet instead of squaring it.

The `p,t1` coefficient is

\[
P_\psi^{(s)}T_{1,\psi}^{(s)},
\]

with the exact prime exclusions `p,t1 \nmid s`. The remaining packet is denoted

\[
\mathcal C_{ds,\psi}^{nr},
\]

and contains all h/t2 nonresonance, local coprimality, smooth and moving-endpoint dependence. It is not replaced by a fixed coefficient of s.

## T04 — exact induced Gauss normalization

For squarefree q=ds, CRT gives

\[
\tau_{ds}(\chi_{\psi,s})
=\mu(s)\psi(s)\tau_d(\psi).
\]

Since `mu(ds)=mu(d)mu(s)`, the physical outer sign gives

\[
\boxed{
\mu(ds)\tau_{ds}(\chi_{\psi,s})
=\mu(d)\psi(s)\tau_d(\psi).
}
\]

Thus an induced character of primitive conductor d carries Gauss magnitude `sqrt(d)`, not `sqrt(q)`.

Substitution gives the exact projected component

\[
\mathcal D_{d,\psi}^{nr}
=\mu(d)\tau_d(\psi)\overline{\psi(N)}
\sum_{s:ds\sim Q}^{sf}
\frac{\psi(s)}{\phi(ds)}
P_\psi^{(s)}T_{1,\psi}^{(s)}
\mathcal C_{ds,\psi}^{nr}.
\]

No cancellation in `psi(s)` is assumed below.

## T05 — one-character bound and exceptional projection

Use only the physical trivial envelopes

\[
|P_\psi^{(s)}T_{1,\psi}^{(s)}|\ll XN^{o(1)},
\qquad
|\mathcal C_{ds,\psi}^{nr}|\ll YN^{o(1)}.
\]

The weighted lift count is

\[
\sum_{s:ds\sim Q}^{sf}\frac1{\phi(ds)}
\ll \frac{N^{o(1)}}d.
\]

Hence

\[
\boxed{|\mathcal D_{d,\psi}^{nr}|\ll XYd^{-1/2}N^{o(1)}.}
\]

This estimate is independent of whether psi is real, complex, exceptional, or ordinary.

For the unique possible Landau–Page exceptional character `psi_0 mod d_0`, if it actually occurs in the squarefree-q unit packet,

\[
\frac{|\mathcal D_{exc}^{nr}|}{Q^2H}
\ll \frac{H}{Q\sqrt{d_0}}N^{o(1)}
\le N^{-5/12+o(1)}.
\]

This proves the exceptional component negligible **without using any prime-character cancellation**.

Hostile checks:

1. If `d0` does not divide any squarefree physical q, the component is absent.
2. If `(d0,N)>1`, the primitive/unit character packet is absent or `psi_0(N)=0`.
3. If `(d0,N)=1`, `|psi_0(N)|=1`; the fixed target supplies no saving. The projection bound still closes.
4. Uniqueness alone was never used as a quantitative estimate. It only says there is at most one exceptional projection.

## T06 — all low conductors, not only the exceptional one

There are at most d primitive characters of conductor d. Therefore

\[
\sum_{2\le d<K}\sum_{\psi\bmod d}^{*}
|\mathcal D_{d,\psi}^{nr}|
\ll
XY\sum_{d<K}\sqrt d\,N^{o(1)}
\ll XYK^{3/2}N^{o(1)}.
\]

Relative to `Q^2H`,

\[
\frac{XYK^{3/2}}{Q^2H}
=\frac{HK^{3/2}}Q
\le\frac{H^{5/2}}Q.
\]

At the hostile top beta->7/12 the exponent is

\[
\frac52\cdot\frac1{12}-\frac12=-\frac7{24}.
\]

Therefore the whole G496 `d<K` low spectrum is fixed-power small in the **linear full covariance**, even though its detached positive energy need not be small.

This was the main new G531 structural finding.

## T07 — wider linear conductor frontier and recovery of criticality

On one dyadic primitive-conductor block `d~D`, the same triangle bound gives

\[
\mathcal D_D^{nr}\ll XYD^{3/2}N^{o(1)}.
\]

This is subcritical to `Q^2H` whenever

\[
\frac{HD^{3/2}}Q=N^{-\eta}
\]

with fixed eta>0. The natural frontier is

\[
D_{lin}=(Q/H)^{2/3}=N^{\frac23(1-\beta)}.
\]

Across strict M1,

\[
\log_ND_{lin}>5/18,
\]

whereas `log_NK<1/12`. Thus `d<K` lies far inside the linear range.

For `d>=D_lin`, one may use the already-certified G496 primitive large-sieve block because `D_lin>>K`: the product variance is `O(QX N^{o(1)})`. Cauchy with the certified frequency energy `O(Q^2Y N^{o(1)})` gives `Q^2H N^{o(1)}`.

Together with the separately small principal packet this recovers

\[
\boxed{\mathcal D_{nr}\ll Q^2H N^{o(1)}}
\]

without requiring standalone `E_<K<<QX`.

This is only a **critical** bound. It does not pay the Route125 logarithmic lift and does not prove the requested `K^-eta` high-conductor theorem.

## T08 — nonexceptional zero-free range

For a primitive nonexceptional character of conductor d, combine:

- low-height classical/Landau–Page zero-free gap;
- Khale's Vinogradov–Korobov high-height region;
- truncated explicit formula at height `T=e^z`.

Choosing z so that both the truncation `e^{-z}` and the zero term are balanced gives the safe scale

\[
\mathcal R(L,d)
=\min\left(
\frac{L}{\log(2d)},
\frac{L^{3/5}}{(\log L)^{1/5}}
\right),
\qquad L=\log N.
\]

Both physical prime factors have fixed-power length on a strict M1 cell, so after partial summation

\[
|P_\psi|/P,\ |T_{1,\psi}|/T_1
\ll L^C e^{-c\mathcal R(L,d)}.
\]

For the detached positive energy on `d~D`, crude primitive-character counting then yields

\[
\frac{\mathcal E_D^{ne}}{QX}
\ll KD L^C e^{-c\mathcal R(L,D)}.
\]

Thus the exact direct zero-free sufficient condition for arbitrary fixed logarithmic saving is

\[
\log(KD)+(A+C)\log L
\le c_1\mathcal R(L,D),\qquad c_1<c.
\]

Consequences checked:

- `log K=o(sqrt L)` closes every D<=K by zero-free input alone;
- if `sqrt L` is exceeded but `log K=o(L^(3/5)(log L)^(-1/5))`, sufficiently smaller D satisfying `log D=o(L/log K)` are still closed;
- fixed-power K=N^kappa cannot be paid by this zero-free factor uniformly, even for polylogarithmic D.

This last item repairs G513's overstrong implication from Siegel–Walfisz to the fixed-power `QX` **positive-energy** target. Siegel–Walfisz gives arbitrary logarithmic savings in the prime sums, but no fixed logarithmic power can pay `K=N^kappa`.

The repair does not weaken the physical conclusion because G531 has already deleted those characters before positive-energy Cauchy.

## T09 — determinant geometry check

G514's h-Poisson coordinate is

\[
ab-qr=N.
\]

Projecting primitive conductor d and writing q=ds forces

\[
d\mid ab-N.
\]

For `(d,N)=1`, this condition is not exceptionally sparse: every unit b mod d determines one unit a=N b^{-1} mod d, giving phi(d) unit pairs. Therefore determinant geometry alone cannot be cited as the reason the exceptional character is small.

After solving q=ds the residual character factor `psi(s)` lives on a divisor set depending on `(a,b)`; no standalone Polya–Vinogradov or divisor-character cancellation was used.

## T10 — G513 comparison

G513 correctly identified:

- the single-character positive-energy danger factor K/d;
- Landau–Page uniqueness;
- the inability of its mean-value attachment to close the whole mesoscopic band.

G531 changes two points.

First, it shows that the dangerous positive energy is not a whole-covariance obstruction once the induced Gauss factor is retained.

Second, G513's statement that every fixed/polylog conductor is `QX log^{-A}`-small in `E_<K` by Siegel–Walfisz is too strong when K is a fixed power of N. The correct detached-energy criterion contains the K factor explicitly, as in T08.

No previous result file was modified.

## T11 — finite checker

Created `outputs/G531/checker.py` using only the Python standard library.

It checks:

1. the induced quadratic Gauss identity on eight squarefree CRT examples;
2. worst exceptional normalized exponent `-5/12`;
3. worst all-`d<K` normalized exponent `-7/24`;
4. `D_lin` exponent at least `5/18`, strictly above the M1 K ceiling `1/12`;
5. representative asymptotic zero-free range inequalities.

The checker completed with `ALL G531 CHECKS PASSED`.

It is a guardrail, not evidence for an infinite theorem.

## T12 — final classification before hash

- exact induced-character projection: **proved**;
- exceptional physical component: **fixed-power negligible**;
- uniqueness alone implies smallness: **false inference**;
- all d<K induced spectrum: **fixed-power negligible in full covariance**;
- wider linear block D<(Q/H)^(2/3): **proved with fixed margin**;
- Route207 critical covariance scale: **recovered**;
- determinant gives extra exceptional scarcity: **no**;
- nonexceptional zero-free range: **proved consequence with explicit criterion**;
- fixed-power-K positive-energy closure from SW logs: **not valid**;
- high-conductor K^-eta theorem: **open**;
- M1 / Goldbach: **open**.

## T13 — final validation, freeze, hash, and durable completion

The checker was rerun after the final RESULT draft and passed. Task-scoped secret scan found no findings. `git status --short -- outputs/G531` shows only the new task-owned output directory; no shared route/source file was modified by G531.

`RESULT.md` was set read-only before the final hash. Final SHA-256:

`9BD24833172934F394E5147C90F504B86B517BAEC71332EA3088E487EEE21497`

The same value is stored in `outputs/G531/RESULT.sha256`. `RESULT.md` was not modified after this hash.

LWS durable completion returned:

- child task: `goldbach-g531-260831`;
- durable status: `completed`;
- completion ref: `outputs/G531/RESULT.md#sha256=9BD24833172934F394E5147C90F504B86B517BAEC71332EA3088E487EEE21497`;
- legacy state: `COMPLETED`.

No Lean/lake command was run. No push was performed.
