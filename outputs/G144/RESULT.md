# G144 RESULT — prime-only `c` fixed box has an unbounded minor-arc saving

Date: 2026-08-29  
Durable child: `goldbach-g144-260829`  
Logical session: `s_6aac6c0688c3d9d6f5b0aace`

## Executive verdict

**Positive local result; no Goldbach closure.** In the G132 dyadic box

\[
p\asymp N^{1/10},\qquad c\asymp N^{3/20},\qquad d\asymp N^{3/4},\qquad pcd\asymp N,
\]

the exact selector `P^-(c)>p` forces `c` to be prime, hence `\mu(c)=-1`. After recombining the reflected Vaughan pieces back to `\Lambda(N-pcd)`, the outer minus sign from the G126 Möbius peel therefore makes the whole physical block nonnegative.

Fixing `Q=pc\asymp N^{1/4}` leaves the two linear forms

\[
d,\qquad N-Qd.
\]

The standard two-linear-form Selberg/Brun upper sieve gives, uniformly for primitive `Q`,

\[
\#\{d\asymp N^{3/4}:d,\ N-Qd\in\mathbb P\}
\ll \mathfrak S(N)\frac{N^{3/4}}{(\log N)^2}.
\]

The extra local factors from the two large primes dividing `Q` are

\[
\prod_{\ell\mid Q}\frac{\ell-1}{\ell-2}=1+o(1).
\]

Consequently, with `L=\log N`, the complete fixed box satisfies

\[
\boxed{T_{\mathcal B}^{\rm full}(N)\ll \mathfrak S(N)N/L^3}
\qquad(\omega_p=1),
\]

and the harder derivative stress packet satisfies

\[
\boxed{T_{\mathcal B,\log p}^{\rm full}(N)\ll \mathfrak S(N)N/L^2}.
\]

Reflected proper prime powers contribute only `N^{3/4}L^{O(1)}`.

The major arcs of the same block have the explicit G132 main

\[
\boxed{
M_{\mathcal B}(N)=
\mathfrak S(N)J_{\mathcal B}(N)
\frac{PCD}{\rho\kappa(\kappa+\delta)L^3}
+O_A(N/L^A),
}
\]

where

\[
(\rho,\kappa,\delta)=\left(\frac1{10},\frac3{20},\frac34\right),
\]

and `J_B` is the normalized archimedean box volume. Its rational kernel is exactly

\[
\sum_{r\ge1}\frac{\mu(r)^2c_r(N)}{\varphi(r)^2}=\mathfrak S(N),
\]

the ordinary binary Goldbach singular series. For `\omega_p=\log p`, the major main is multiplied by `(\rho+o(1))L`.

Since `T_minor=T_full-T_major`,

\[
\boxed{|T_{\mathcal B,\mathfrak m}|\ll \mathfrak S(N)N/L^3+O_A(N/L^A)}
\]

and

\[
\boxed{|T_{\mathcal B,\log p,\mathfrak m}|\ll \mathfrak S(N)N/L^2+O_A(N/L^A)}.
\]

Using `\mathfrak S(N)\ll\log\log N`, these beat `N/L` by the unbounded factors

\[
L^2/\log\log N
\quad\text{and}\quad
L/\log\log N,
\]

respectively. Thus the G132 `L^2\times L^2` endpoint was a **methodological norm obstruction**, not a true fixed-box minor-arc obstruction.

This does **not** close Route070 globally: adjacent composite-`c` bands restore Möbius signs, broad factor regions contain many dyadic cells, and every local major main must still be recombined with the full Route064 centering.

---

## 1. Exact block and sign freezing

Write

\[
P=N^\rho,\quad C=N^\kappa,\quad D=N^\delta,
\quad (\rho,\kappa,\delta)=(1/10,3/20,3/4).
\]

Work in a fixed dyadic/smooth subbox for which both `pcd` and `n=N-pcd` are fixed positive fractions of `N`; retain all inherited least-prime, squarefree, gcd and endpoint selectors. Before the reflected Vaughan expansion, G126 gives

\[
T_{\mathcal B}
=-\sum_{n+pcd=N}
\omega_p\mu(c)\frac{\Lambda(d)}{\log(cd)}\Lambda(n)\Xi_{\mathcal B}(p,c,d,n).
\tag{1}
\]

Here `P^-(c)>p` and `C<P^2` force `c` prime. Hence `\mu(c)=-1`, and

\[
\boxed{
T_{\mathcal B}
=\sum_{n+pcd=N}
\omega_p\frac{\Lambda(d)}{\log(cd)}\Lambda(n)\Xi_{\mathcal B}\ge0.
}
\tag{2}
\]

This exact recombination is essential. Individual Vaughan classes are not positive, but their sum is exactly (2). G144 therefore localizes in `p,c,d,n`, not in separate `a,b` factor boxes that would obstruct recombination.

A first useful sanity bound already follows without using reflected primality. The three prime intervals contain `\ll P/L`, `\ll C/L`, `\ll D/L` points, while `\Lambda(n)\le L` and `\Lambda(d)/\log(cd)\le1`. Thus

\[
T_{\mathcal B}\ll L\frac{PCD}{L^3}\ll N/L^2=o(N/L).
\tag{3}
\]

So the actual unit packet already beats the endpoint. The two-linear-form sieve below both sharpens (3) and saves an extra logarithm for the hostile `\log p` packet.

---

## 2. Fix `Q=pc`: exact two-linear-form sieve data

For fixed primes `p\asymp P`, `c\asymp C`, put `Q=pc`. The proper-prime constraints are

\[
d\in\mathbb P,\qquad N-Qd\in\mathbb P.
\tag{4}
\]

For a prime `\ell`, define

\[
\nu_Q(\ell)=\#\{x\pmod\ell:x(N-Qx)\equiv0\pmod\ell\}.
\]

If `(Q,N)=1`, then

\[
\nu_Q(\ell)=
\begin{cases}
2,&\ell\nmid QN,\\
1,&\ell\mid QN.
\end{cases}
\tag{5}
\]

For squarefree `r`, CRT gives uniformly in `Q,N`

\[
\#\{d\in I:r\mid d(N-Qd)\}
=\frac{\nu_Q(r)}r|I|+O(\nu_Q(r)).
\tag{6}
\]

This is the standard exact remainder input for the Selberg upper sieve. The singular factor is

\[
\mathfrak S_Q(N)
=2C_2\prod_{\substack{\ell\mid NQ\\\ell>2}}
\frac{\ell-1}{\ell-2}.
\tag{7}
\]

Therefore for primitive `Q=pc`,

\[
\mathfrak S_Q(N)
=\mathfrak S(N)
\frac{p-1}{p-2}\frac{c-1}{c-2}
=(1+o(1))\mathfrak S(N),
\tag{8}
\]

uniformly on this box. If `(Q,N)>1`, then `N-Qd` is divisible by the common large prime for every `d`, so no macroscopic proper-prime solution exists.

Applying the classical dimension-two Selberg/Brun upper sieve to (6) gives

\[
\boxed{
R_Q:=\#\{d\asymp D:d,N-Qd\in\mathbb P\}
\ll \mathfrak S(N)D/L^2.
}
\tag{9}
\]

No prime-distribution theorem in a moving modulus is used here: the relevant sieve remainder is an exact residue-class count in an interval. This is the same interface independently checked in G57/G94.

For proper primes `d,n`, the exact G144 weights satisfy `\Lambda(d)/\log(cd)\le1` and `\Lambda(n)\le L`. Hence fixed `p,c` contribute

\[
\ll \mathfrak S(N)D/L.
\]

Summing `p,c` gives

\[
\boxed{T_{\mathcal B}^{\rm proper}\ll\mathfrak S(N)PCD/L^3
\asymp\mathfrak S(N)N/L^3.}
\tag{10}
\]

An outer factor `\log p\ll L` gives

\[
\boxed{T_{\mathcal B,\log p}^{\rm proper}\ll\mathfrak S(N)N/L^2.}
\tag{11}
\]

---

## 3. Reflected prime powers are negligible

If `\Lambda(n)\ne0` but `n` is not prime, then `n=\ell^k`, `k\ge2`. There are `O(N^{1/2})` such values. For fixed `p,c,n`, the relation

\[
d=(N-n)/(pc)
\]

determines at most one integer `d`. Thus

\[
T_{\mathcal B}^{\rm pp}
\ll (PC/L^2)N^{1/2}L
\ll N^{3/4}L^{O(1)},
\tag{12}
\]

and the `\log p` packet is still `N^{3/4}L^{O(1)}`. These are `O_A(N/L^A)` for every fixed `A` after increasing `N_0(A)`.

---

## 4. Major-arc coefficient: exact Goldbach kernel

Take conventional polylogarithmic major arcs `r\le L^B`. All three fixed-power prime variables are eventually units modulo `r`.

For reduced `a/r`, every unit `u mod r` has exactly `\varphi(r)^2` representations `u=xyz` by unit triples. Hence

\[
\sum_{x,y,z\in(\mathbb Z/r\mathbb Z)^\times}e(axyz/r)
=\varphi(r)^2c_r(a).
\tag{13}
\]

After the three prime-progression density factors, the `pcd` polynomial has rational coefficient

\[
\frac{c_r(a)}{\varphi(r)}=\frac{\mu(r)}{\varphi(r)}
\qquad((a,r)=1),
\tag{14}
\]

exactly the coefficient of one prime exponential sum. The reflected `\Lambda(n)` contributes the same factor. Summing reduced numerators against `e(-aN/r)` gives

\[
\sum_{r\ge1}\frac{\mu(r)^2c_r(N)}{\varphi(r)^2}=\mathfrak S(N).
\tag{15}
\]

Siegel--Walfisz/PNT in progressions and partial summation on the fixed windows then give

\[
\boxed{
M_{\mathcal B}(N)
=\mathfrak S(N)J_{\mathcal B}(N)
\frac{PCD}{\rho\kappa(\kappa+\delta)L^3}
+O_A(N/L^A).
}
\tag{16}
\]

The denominator `\kappa+\delta` is the normalization from `\Lambda(d)/\log(cd)`. Equation (16) is exactly compatible with the G132/Route064 major kernel. It is a real local main and must be retained in parent recombination.

For `\omega_p=\log p`, fixed dyadic localization gives

\[
M_{\mathcal B,\log p}(N)=(\rho+o(1))L M_{\mathcal B}(N).
\tag{17}
\]

---

## 5. Minor arcs: unbounded saving

Writing full circle as major plus minor,

\[
T_{\mathcal B}=T_{\mathcal B,\mathfrak M}+T_{\mathcal B,\mathfrak m},
\]

(10), (12), and (16) imply

\[
\boxed{
|T_{\mathcal B,\mathfrak m}|
\ll \mathfrak S(N)N/L^3+O_A(N/L^A).
}
\tag{18}
\]

Likewise,

\[
\boxed{
|T_{\mathcal B,\log p,\mathfrak m}|
\ll \mathfrak S(N)N/L^2+O_A(N/L^A).
}
\tag{19}
\]

Since the Goldbach singular series satisfies the standard uniform bound

\[
\mathfrak S(N)\ll\log\log N,
\tag{20}
\]

we obtain

\[
T_{\mathcal B,\mathfrak m}
=O\!\left(N\log\log N/L^3\right)=o(N/L)
\tag{21}
\]

and even

\[
T_{\mathcal B,\log p,\mathfrak m}
=O\!\left(N\log\log N/L^2\right)=o(N/L).
\tag{22}
\]

This is the requested unbounded saving.

---

## 6. Audit of the named exponential-sum routes

The local success comes from exact recombination plus role reversal, not from a new Kloosterman exponent.

### Vinogradov/Vaughan

A pointwise minor-arc estimate for the inner `d`-prime sum is not uniform after dilation by `pc`. For example, at

\[
\theta=1/(pc),
\]

the denominator `pc\asymp N^{1/4}` lies outside polylogarithmic major arcs, but for that outer pair

\[
e(\theta pcd)=e(d)=1.
\]

Thus an ambient minor can be an inner major. Recombining Vaughan first and bounding the physical equation avoids this resonance.

### Maynard Type II / Type III-style estimates

Maynard III Proposition 5.3 was checked directly. It controls a multiplicative congruence discrepancy `nm\equiv a (mod q_1q_2)` with factorized moduli and a Siegel--Walfisz coefficient. It does not retain the compulsory quotient-prime condition in the G126 additive equation. It is therefore not the direct G144 black box.

### Dispersion / large sieve

Cauchy/dispersion in the outer `pc` family produces a positive diagonal and does not encode the simultaneous primality in (4). In the present box the Möbius sign is already frozen, so there is no hidden sign cancellation to recover. The elementary two-form sieve is stronger for this local target.

### Bettin--Chandee / spectral Kloosterman

The Bettin--Chandee primary theorem begins with an inverse phase `e(\vartheta a\bar m/n)`. Such a phase only appears after a dispersion/completion transformation; it is absent from `n+pcd=N` itself. The stronger post-dispersion Kloosterman inputs audited in G71/G126 have the same ordering issue.

### ABL PrimeAP and Wright

ABL PrimeAP estimates one prime in arithmetic progressions, while Wright estimates separated multiplicative convolutions in APs. Neither directly keeps the quotient prime `(N-ab)/q`. Their interface mismatch from G126/G131 remains. G144 bypasses it because the prime-only box can be upper-sieved after fixing `pc`.

### Chen switching perspective

Matomäki--Zuniga-Alterman's primary text explicitly recalls that Chen removed a three-prime-product contribution by reversing roles and applying an upper-bound sieve to the switched prime sequence. The G144 step `Q=pc` followed by sieving `d` and `N-Qd` is the same elementary structural idea in this localized setting.

---

## 7. Why this does not contradict G132

G132's calculation

\[
\|S_\Lambda\|_2\,\|G_{P,C,D}\|_2\asymp N/L
\]

is correct. It proves only that separate phase-blind `L^2` information cannot certify a saving. It is not a lower bound for the actual Fourier coefficient.

The fixed box contains information invisible to the two norms: one physical sign after recombination, three pre-existing prime-density logarithms, and a two-linear-form sieve for the reflected prime. Hence the true block is far smaller than the phase-blind Cauchy envelope.

---

## 8. Limitation and parent-safe promotion

This result is intentionally local.

1. It uses `\mu(c)=-1` on the prime-only `c` box. Composite-`c` bands do not inherit positivity.
2. Recombining all `c,d` bands reverses the G126 peel and reconstructs the original rough Möbius parity coefficient.
3. A broad region can contain `O(L^2)` dyadic cells in two independent factor coordinates. Naively summing fixed-box bounds can spend the logarithmic gain.
4. The major term (16) is genuine and must be recombined with the full Route064 centered scalar; it cannot be thrown away as an error.
5. Therefore G146's adjacent-`c`-band recombination question remains live.

The safe promotion is only

\[
\boxed{\text{G132 prime-only fixed box: minor arcs controlled with unbounded saving.}}
\]

The full Route070 theorem target remains open.

---

## 9. Classification

- `c` is prime and `\mu(c)=-1` in the G132 box: **proved**.
- Exact Vaughan recombination to the nonnegative physical block: **proved from the exact G126 identity**.
- Elementary `O(N/L^2)` unit full-box bound: **proved**.
- Root count (5)--(6): **proved by CRT**.
- Selberg/Brun estimate (9): **standard literature input; hypotheses explicitly verified; independently audited in G57/G94**.
- Reflected prime-power negligibility: **proved**.
- Rational major coefficient (13)--(15): **proved finite residue calculation**.
- Analytic major formula (16): **standard Siegel--Walfisz/PNT-in-AP major-arc input**.
- Fixed-box unit minor bound (21): **proved from stated inputs**.
- Fixed-box derivative minor bound (22): **proved from stated inputs**.
- Direct current Type II/III/Kloosterman theorem closing full G126: **no; interface mismatch survives**.
- Global Route070 closure: **open**.
- Goldbach conjecture: **open**.

---

## 10. Provenance checked

Primary/reference material checked directly or through the project's already-preserved primary source:

- Robert C. Vaughan, *Math 571, Chapter 4: The Selberg Sieve* (2025 lecture notes), Goldbach/twin-prime examples; the G57/G94 audit records the standard exact root-count model and two-linear-form upper sieve.
- Kaisa Matomäki and Sebastian Zuniga-Alterman, *Weighted sieves with switching*, arXiv:2405.19063; primary text checked locally, including its account of Chen's role reversal and upper sieve for a three-prime-product contribution.
- James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250; primary `Uniform.tex`, especially Proposition 5.3.
- E. Assing, V. Blomer, J. Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915; primary TeX, especially `PrimeAP`/Type-II interface.
- Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*; primary TeX, Theorem 1 inverse-phase form.
- Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2; primary TeX convolution/Siegel--Walfisz interface.
- Structural workspace sources: G126, G127, G131, G132, G137; Routes064 and 070; G57/G94 two-linear-form sieve audits.

No Lean/lake command was used. No push was performed.

## Bottom line

The G132 prime-only `c` survivor is a **false positive as a fixed-box minor-arc obstruction**. The separate `L^2` norms land at `N/log N`, but exact recombination freezes the physical sign and a classical two-linear-form upper sieve gives the complete block at `\mathfrak S(N)N/log^3N` (unit packet) and `\mathfrak S(N)N/log^2N` (`log p` stress packet). The standard major main has the same Goldbach singular-series kernel and no larger scale, so subtraction yields the requested unbounded minor-arc saving.

The global parity barrier is not removed; it has moved back to recombination across the neighboring composite-`c` bands and their Route064-compatible mains.
