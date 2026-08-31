# G711 RESULT — cross-factor-scale signed composite-conductor M2 attack

Date: 2026-08-31  
Durable child: `goldbach-g711-260831`  
Logical session: `s_db3d0bc47173a4e0aa0f054d`

## Verdict

\[
\boxed{\textbf{STRUCTURAL POSITIVE + CROSS-SCALE POSITIVE-NORM SATURATION; NO UNRESTRICTED }L^{-\delta}\textbf{ THEOREM}}
\]

G711 attacks the squarefree **composite** near-primitive M2 conductor family without first fixing prescribed conductor-prime windows. It does not obtain the requested extra logarithm for the unrestricted family. It does obtain two reusable facts that sharpen where such a logarithm would have to come from.

1. **Canonical giant-prime factors can be summed over all factor scales at once, but the natural vector-valued Iwaniec route loses exactly the prime-modulus logarithm to the complementary-factor harmonic range.**  If the primitive conductor has its unique prime factor
   \[
   p>Q^{\beta+\eta},\qquad \eta>0\text{ fixed},
   \]
   write canonically `r=ps`.  The Iwaniec prime-moduli theorem is uniformly legal for the physical semiprime polynomial, but after all `s`-scales are restored in one direct-sum Hilbert norm its clean bound is only
   \[
   \boxed{\mathfrak G_{\rm giant}\ll Q^2H/L}
   \tag{711.1}
   \]
   before the inherited positive Route125 logarithm.  That physical logarithm consumes the displayed `L^{-1}`.  Thus this genuinely cross-scale **positive** vector-large-sieve architecture does not give the required new `L^{-\delta}`.  The loss is not an artifact of crudely triangle-summing dyadic `p`-windows: the complementary primitive-character coordinate itself has a logarithmically long harmonic mass.

2. **The common-frequency composite conductor family admits an exact all-factor-scale Möbius divisor-shell reassembly before positivity.**  On the clean G696 common-frequency coordinate, for a fixed polylogarithmic lift `ell|j`, all primitive conductor factorizations `r=vd` may be summed exactly as
   \[
   \boxed{
   \frac1{\phi(\ell)}
   \sum_{\substack{v\mid j\\(v,\ell)=1}}^{sf}
   \frac{\mu(v)}{\phi(v)}
   \sum_{\substack{d\mid M\\(d,\ell j)=1}}^{sf}
   \mu(d)\,W\!\left(\frac{\ell vd}{Q}\right),
   \qquad M=N-ju.
   }
   \tag{711.2}
   \]
   The composite-only family is obtained by inserting `omega(vd)>=2`.  Thus all factor scales and all `Omega(r)` sectors are already present in one signed divisor shell; no prescribed factorization need be triangle-summed.

On the primitive gcd-one subface `ell=v=1`, Mellin transformation of the composite-only divisor shell gives the exact finite Euler polynomial
\[
\boxed{
D_{M,j}^{\rm comp}(t)
=
\prod_{\substack{p\mid M\\p\nmid j}}(1-p^{it})
-1+
\sum_{\substack{p\mid M\\p\nmid j}}p^{it}.
}
\tag{711.3}
\]
If `k` eligible primes divide `M`, then
\[
\boxed{D_{M,j}^{\rm comp}(0)=k-1.}
\tag{711.4}
\]
By contrast, including the unit and prime-conductor sectors gives the full Euler product, whose zero-frequency value is `0` whenever `k>=1`.  Hence the exact cross-`Omega` cancellation of the **full** squarefree divisor family is broken precisely when the already-separated prime conductor sector is removed: the composite-only zero factor-scale mode leaves a first-order prime-divisor statistic rather than vanishing.  This is an exact no-free-lunch statement for the most obvious `mu(r)`/factor-scale cancellation mechanism, not a lower bound for the physical signed sum.

The surviving problem is therefore a genuinely **non-positive covariance of the localized Möbius divisor shell** (or equivalently the centered common-frequency CRT projector) across `j,p_1,p_2` and the exact descendant variables.  Ordinary vector large sieves are positive direct sums and erase the required interference.  The root-number phase supplies no independent randomness after exact primitive Gauss reassembly; it is another coordinate for the same divisor/reciprocal kernel.

No current source audited in G711 proves the resulting unrestricted composite-conductor `L^{-\delta}` estimate.

\[
\boxed{\text{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Starting geometry and exact sign requirement

Let
\[
L=\log N,
\qquad Q=N^{1/2},
\qquad \frac47<\beta<\frac7{12},
\]
and in `Q`-scale notation put
\[
H=Q^{2\beta-1},
\qquad P=Q^\beta,
\qquad U=P^2=QH,
\qquad J=Q/H.
\tag{711.5}
\]
Then
\[
JU=Q^2=N.
\tag{711.6}
\]

The hostile-certified Route194 conductor decomposition leaves only primitive conductors
\[
r=Q^{1-o(1)}
\tag{711.7}
\]
with subpower inducing quotient.  On the primitive clean face the theorem-facing signed packet has shape
\[
\mathfrak G_{\rm near}
=
\sum_{r\asymp Q}^{sf}
\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi},
\tag{711.8}
\]
with the exact small-quotient/numerator/coprimality descendants retained in the full packet.

The generic conductor-aware estimate is fixed-power critical.  G679 sharpens the required improvement to logarithmic size; G695 supplies prescribed composite-factor cells but not unrestricted factor-scale coverage.  G711 deliberately does not obtain its conclusion by summing those prescribed cells.

Every statement below keeps `N` fixed and adversarial.  No target averaging is introduced.

**Classification:** maintained hostile-certified/project starting geometry; no new whole-M2 claim.

---

## 2. Canonical giant conductor prime — unique one-count factorization

Fix a sufficiently small constant `eta>0`.  Consider the **composite** subfamily in which
\[
P^+(r)>Q^{\beta+\eta}.
\tag{711.9}
\]
Because
\[
2(\beta+\eta)>1,
\tag{711.10}
\]
a squarefree `r\asymp Q` has **at most one** prime factor satisfying (711.9).  Therefore there is a canonical, multiplicity-free factorization
\[
\boxed{r=ps,
\qquad p=P^+(r)>Q^{\beta+\eta},
\qquad 2\le s\ll Q^{1-\beta-\eta}.}
\tag{711.11}
\]
The lower bound `s>=2` is the composite-conductor condition.

This deterministic choice is important.  If one instead labels the same conductor once for every prime divisor, those labels are not independent physical terms.  Any partition of unity over such labels must sum back to one conductor.  Cancellation between duplicate labels cannot be counted as a new arithmetic saving.

For squarefree `r=ps`, a primitive character factors uniquely as
\[
\chi=\chi_p\chi_s.
\tag{711.12}
\]
The CRT Gauss/root-number factor carries unit cross-phases between `p` and `s`; G711 retains them until the positive Cauchy step below.  Once that step is taken, those phases are spent and are never reused.

**Classification:** `proved_lemma`.

---

## 3. The only legal short Dirichlet polynomial remains the physical semiprime product

The material polynomial and prime polynomials have opposite character orientations, so the tempting product `H_chi P_chi` does not define a modulus-independent integer coefficient sequence.  The legal ordinary Dirichlet polynomial is
\[
P_{1,\chi}P_{2,\chi}
=
\sum_{u\asymp U}c_u\chi(u),
\qquad U=P^2.
\tag{711.13}
\]

The coefficient norm has the elementary bound
\[
\boxed{\sum_u|c_u|^2\ll U L^{-2+C_P}.}
\tag{711.14}
\]
Indeed, on separated prime boxes the ordered factorization multiplicity is bounded.  For one prime box, the elementary Chebyshev estimate
\[
\#\{p:P<p\le2P\}\ll P/\log P
\]
follows directly because the product of those primes divides `binom(2P,P)<=4^P`.  Thus no external prime-distribution theorem is needed for (711.14).

On the canonical giant-prime sector, `s<Q^{1-\beta-\eta}<P`, so the physical primes `p_1,p_2\asymp P` cannot divide `s`.  They also lie above every small-prime product used in Iwaniec's Theorem 2.  Hence for fixed primitive `chi_s`, the coefficient sequence
\[
c_u\chi_s(u)
\tag{711.15}
\]
is genuinely independent of the varying large prime modulus `p` and has the same `L^2` norm.

**Classification:** `proved_lemma` / elementary coefficient norm.

---

## 4. Direct primary-source audit: Iwaniec 2022

G711 directly inspected Henryk Iwaniec, *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022), 2337--2354.

Primary PDF:

`literature/iwaniec_2022_large_sieve_prime_moduli.pdf`

SHA-256:

`86C22DD08687EFFB6E458E45C33EF4220F3F02860575EB488D87BE6DB29A568B`.

Theorem 2 gives a true-order prime-modulus large-sieve estimate of size
\[
\frac{R^2}{\log D}\sum|a_n|^2,
\qquad D=R/\sqrt X,
\tag{711.16}
\]
for coefficient length `X` below the printed `R^2 z^{-2}` threshold and supported away from a prescribed product of small primes.  Theorem 4 is an endpoint statement with an essential crop and is not used here.

For fixed complementary `s` in (711.11), the varying prime modulus has
\[
R_s\asymp Q/s,
\qquad X=U=Q^{2\beta},
\]
so
\[
D_s\asymp \frac{Q^{1-\beta}}s
\ge Q^\eta.
\tag{711.17}
\]
Thus the theorem is uniformly inside its short-length range with fixed-power margin, and
\[
\log D_s\gg_\eta L.
\tag{711.18}
\]
The scalar inequality extends to Hilbert-valued coefficients by applying it coordinatewise and summing the resulting nonnegative inequalities.  This extension is a proof, not an additional literature claim.

A text extraction of the inspected theorem pages is preserved under

`outputs/G711/source_notes/iwaniec_2022_theorems_p1_p6.txt`.

**Classification:** `literature`, primary-source checked.

---

## 5. Cross-scale vector Iwaniec estimate with exact conductor weight

Write
\[
w_r:=\frac{\sqrt r}{\phi(r)}.
\tag{711.19}
\]
After discarding only unit phases at the explicit positive Cauchy step,
\[
|\mathfrak G_{\rm giant}|
\le
\left(\sum_{r,\chi}^{\rm giant}w_r|H_\chi|^2\right)^{1/2}
\left(\sum_{r,\chi}^{\rm giant}w_r|P_{1,\chi}P_{2,\chi}|^2\right)^{1/2}.
\tag{711.20}
\]
No `mu(r)` or root-number phase is used after (711.20).

### 5.1 Material moment

For each fixed `r`, full character orthogonality bounds the primitive subfamily by
\[
\sum_{\chi\bmod r}^{*}|H_\chi|^2
\le \phi(r)\sum_h|a_h|^2
\ll \phi(r)H L^{C_H}.
\]
Hence
\[
\boxed{
M_H^{>}:=
\sum_{r,\chi}^{\rm giant}w_r|H_\chi|^2
\ll Q^{3/2}H L^{C_H}.
}
\tag{711.21}
\]
Here only the trivial one-count `#\{r\asymp Q\}\ll Q` was used.

### 5.2 Semiprime moment, with all complementary scales present simultaneously

For fixed `(s,chi_s)`, Iwaniec Theorem 2 applied to (711.15) gives
\[
\sum_{p\asymp Q/s}^{prime}
\sum_{\chi_p\bmod p\atop\chi_p\ne1}
\left|
\sum_uc_u\chi_s(u)\chi_p(u)
\right|^2
\ll
\frac{(Q/s)^2}{\log(Q^{1-\beta}/s)}
\frac{U}{L^{2-C_P}}.
\tag{711.22}
\]

For `ps\asymp Q`,
\[
w_{ps}
\ll
\frac{s}{Q^{1/2}\phi(s)}.
\tag{711.23}
\]
Summing (711.22) over primitive complementary characters therefore yields
\[
\boxed{
M_U^{>}
\ll
\frac{Q^{3/2}U}{L^{2-C_P}}
\sum_{2\le s\ll Q^{1-\beta-\eta}}^{sf}
\frac{\phi^*(s)}{s\phi(s)\log(Q^{1-\beta}/s)}.
}
\tag{711.24}
\]
Since `phi*(s)<=phi(s)`, the sum is
\[
\ll
\sum_{s\le Q^{1-\beta-\eta}}
\frac1{s\,\eta\log Q}
\ll_{\beta,\eta}1.
\tag{711.25}
\]
Thus
\[
\boxed{M_U^{>}\ll Q^{3/2}U L^{-2+C_P}.}
\tag{711.26}
\]

Putting (711.21) and (711.26) into (711.20), and using `U=QH`, gives
\[
\boxed{
|\mathfrak G_{\rm giant}|
\ll
Q^2H\,L^{-1+(C_H+C_P)/2}.
}
\tag{711.27}
\]
This is a genuine unrestricted-factor-scale estimate for the canonical giant-prime composite sector.  It was obtained without prescribing a dyadic scale for `p` or for `s` and without triangle-summing G695 cells.

But the clean physical Route125 coefficient restores one positive macroscopic logarithm.  Therefore (711.27) supplies **no new negative logarithm after physical normalization**.  Fixed tensor/descendant budgets only make this conclusion weaker.

**Classification:** `literature-dependent proved bound for the canonical giant-prime sector`; it is a no-closure result, not the requested `L^{-delta}` theorem.

---

## 6. Why the lost Iwaniec logarithm is genuinely a cross-scale phenomenon

The disappearance of the prime-modulus logarithm in (711.24) is not just a loose upper-bound notation.  The complementary primitive-character coordinate itself has logarithmically long harmonic mass.

For odd squarefree `s`, let
\[
b(s):=\frac{\phi^*(s)}{\phi(s)}
=\prod_{p\mid s}\frac{p-2}{p-1}.
\tag{711.28}
\]
Its Dirichlet series is
\[
F(z)=\sum_{s\ge1}\frac{b(s)}{s^z}
=\prod_{p>2}\left(1+\frac{p-2}{p-1}p^{-z}\right).
\]
Factor `zeta(z)`:
\[
F(z)=\zeta(z)G(z),
\tag{711.29}
\]
where `G` has an absolutely convergent Euler product near `z=1`.  At every odd prime,
\[
\boxed{
(1-p^{-1})
\left(1+\frac{p-2}{p-1}\,p^{-1}\right)
=1-\frac2{p^2}.
}
\tag{711.30}
\]
Hence
\[
G(1)=\frac12\prod_{p>2}\left(1-\frac2{p^2}\right)>0.
\tag{711.31}
\]
Writing `b=1*g`, absolute convergence of `sum |g(d)|/d` gives elementarily
\[
\sum_{s\le x}b(s)=G(1)x+o(x),
\tag{711.32}
\]
and partial summation gives
\[
\sum_{s\le x}\frac{b(s)}s
=G(1)\log x+o(\log x).
\tag{711.33}
\]

Choose any fixed
\[
0<c<1-\beta-\eta.
\]
On `s<=Q^c`, the denominator in (711.24) is `asymp L`, while (711.33) contributes `asymp L`.  Therefore
\[
\boxed{
\sum_{\substack{s\le Q^c\\s\ odd,sf}}
\frac{\phi^*(s)}{s\phi(s)\log(Q^{1-\beta}/s)}
\asymp_{\beta,\eta,c}1.
}
\tag{711.34}
\]

Equation (711.34) is the exact logarithmic reason a coordinatewise/direct-sum Iwaniec theorem cannot simply retain its prime-modulus `1/log` after all complementary conductor scales are freed.  A stronger result would have to use **off-diagonal covariance between different `s` coordinates before the Hilbert norm**, rather than a better accounting of the same positive direct sum.

**Classification:** `proved mean-value/saturation lemma`; no external theorem is used beyond elementary absolutely convergent Euler products.

---

## 7. Fixed `Omega(r)` sectors do not expose the physical Möbius sign

For squarefree `r`,
\[
\mu(r)=(-1)^{\omega(r)}.
\tag{711.35}
\]
Thus on every fixed `omega(r)=k` sector the physical conductor sign is constant.  It cannot create cancellation **inside** that sector.

Alternation of `mu(r)` is available only if distinct `Omega` sectors are retained jointly before positivity.  This is exactly the operation which prescribed-factor proofs and direct-sum positive moments fail to preserve.

The observation does not say that cross-`Omega` cancellation is impossible.  Sections 8--9 identify its exact arithmetic form.

**Classification:** `proved exact sign guardrail`.

---

## 8. Exact all-factor-scale common-frequency divisor-shell reassembly

The G696 common-frequency algebra can be rederived directly from the exact primitive projector.  Let `ell` denote the small inducing lift to avoid confusing it with the complementary factor `s` above.  Fix a clean top-frequency state with
\[
ell\mid j,
\qquad q=\ell r,
\qquad (\ell,r)=1,
\qquad M=N-ju\ne0.
\tag{711.36}
\]
The exact physical conductor kernel is
\[
\sum_{r}^{sf}
\frac{\mu(r)}{\phi((\ell r,j))}
1_{\,\ell r/(\ell r,j)\mid M}\,
A_{\ell r,j,u},
\tag{711.37}
\]
where `A` contains only the inherited legal smooth/unit/tensor factors.

Put
\[
v=(r,j),
\qquad d=r/v.
\tag{711.38}
\]
Squarefreeness and exact unit support give
\[
(v,d)=1,
\qquad (d,\ell j)=1,
\qquad d\mid M,
\]
and
\[
(\ell r,j)=\ell v.
\]
Conversely these conditions recover `r=vd` uniquely.  Therefore (711.37) is exactly
\[
\boxed{
\frac1{\phi(\ell)}
\sum_{\substack{v\mid j\\(v,\ell)=1}}^{sf}
\frac{\mu(v)}{\phi(v)}
\sum_{\substack{d\mid M\\(d,\ell j)=1}}^{sf}
\mu(d)\,A_{\ell vd,j,u}.
}
\tag{711.39}
\]

For a separated conductor localizer
\[
A_{\ell vd,j,u}=A'_{\ell,j,u}\,W(\ell vd/Q),
\]
this is exactly (711.2).

No divisor/factorization is triangle-summed in (711.39).  The physical Möbius sign is still present inside the localized divisor sum.  A composite-only theorem inserts
\[
1_{\omega(vd)\ge2}
\tag{711.40}
\]
before any norm.

`checker.py` verifies (711.39) exactly in 31,506 finite states with nontrivial lifts, common frequencies, divisor targets and conductor shells.  The finite check is diagnostic; the bijection above is the proof.

**Classification:** `proved_lemma` on the clean common-frequency top layer.  Full Route249 `(a,m,t,c)` descendants require the already-certified exact masks and are not silently collapsed by this identity.

---

## 9. Mellin view: what cross-`Omega` Möbius interference actually is

Suppose the conductor dependence in (711.39) is one smooth compactly supported profile `W`.  Fourier inversion in `log x` gives
\[
W(x)=\frac1{2\pi}\int_{\mathbb R}\widehat W(t)x^{it}\,dt.
\tag{711.41}
\]
Without the composite restriction, the `d`-sum factorizes exactly:
\[
D_{M;\ell,j}(t)
:=
\sum_{\substack{d\mid M\\(d,\ell j)=1}}
\mu(d)d^{it}
=
\boxed{
\prod_{\substack{p\mid M\\p\nmid\ell j}}(1-p^{it}).}
\tag{711.42}
\]
Thus the all-scale conductor Möbius interference is a finite Euler product, not an independent random root-number source.

On the primitive gcd-one face `ell=1`, `v=1`, and after removing prime conductors as required by the G711 composite task, define
\[
D_{M,j}^{\rm comp}(t)
:=
\sum_{\substack{d\mid M\\(d,j)=1\\\omega(d)\ge2}}
\mu(d)d^{it}.
\tag{711.43}
\]
Opening subsets of the eligible prime divisors gives exactly (711.3):
\[
D_{M,j}^{\rm comp}(t)
=
\prod_{p\mid M,p\nmid j}(1-p^{it})
-1+
\sum_{p\mid M,p\nmid j}p^{it}.
\]
If there are `k` eligible primes, then (711.4) follows:
\[
D_{M,j}^{\rm comp}(0)=k-1.
\]

This has a sharp interpretation.

- If all squarefree `Omega` sectors, including the unit and prime sectors, are present, the factor-scale zero mode vanishes when `k>=1`.
- The **composite-only** family does not inherit that cancellation.  Its zero mode is the first-order eligible-prime count minus one.
- Therefore the physical `mu(r)` alternation cannot be advertised as an automatic composite-conductor logarithm merely by refusing to separate `Omega` sectors.

This is a zero-frequency identity, not a lower bound for the full Mellin integral.  Nonzero factor-scale frequencies may still cancel, and proving that cancellation would be new mathematics.

`checker.py` verifies (711.43) for several prime sets and frequencies and verifies `D_comp(0)=k-1` exactly.

**Classification:** `proved exact functional no-free-lunch lemma`.

---

## 10. Root-number phase and factorization labels do not create a second independent sign

For coprime primitive conductors, Gauss sums/root numbers factor by CRT with unit cross-phases.  If those phases are kept linearly and the primitive characters are summed exactly, G462/G476's projector identity reassembles the original reciprocal kernel with coefficient one.  After h-Poisson, the same information appears as (711.39).

Therefore there are only two legal possibilities:

1. **take a positive norm**, in which case the root-number and `mu(r)` unit phases are spent and the direct-sum saturation of Sections 5--6 applies; or
2. **keep the phases linearly**, in which case one is proving cancellation in the signed reciprocal/divisor-shell object itself.

Likewise, choosing different designated prime factors of one `r` does not create distinct physical summands.  A vector indexed by all such choices is a redundant representation until a one-count partition is supplied.  Its internal interference cannot be counted as arithmetic cancellation of the original packet.

This does not rule out a genuinely non-positive operator/covariance theorem coupling **distinct conductors**.  It identifies that theorem as the actual missing input.

**Classification:** exact structural guardrail, using hostile-certified primitive projector algebra.

---

## 11. What remains after G711

The canonical giant-prime sector shows that simply replacing G695's cellwise triangle by one vector-valued/direct-sum Iwaniec argument is insufficient.  The exact divisor-shell reassembly shows where a successful cross-scale theorem would have to act.

A clean sufficient theorem, stated on the common-frequency coordinate, is the following.  Let all exact Route249 descendant variables and unit/squarefree masks be retained.  For some fixed `delta>0`, prove an estimate of the schematic form
\[
\boxed{
\begin{aligned}
&\sum_{\ell\le L^B}
\sum_{j\asymp J\atop \ell\mid j}
\sum_{u=p_1p_2\asymp U}
A_{\ell,j,u}
\frac1{\phi(\ell)}
\sum_{v\mid j}^{sf}
\frac{\mu(v)}{\phi(v)}\\
&\qquad\times
\sum_{d\mid N-ju}^{sf}
\mu(d)\,
1_{(d,\ell j)=1}
1_{\omega(vd)\ge2}
W_{\ell,j,u}\!\left(\frac{\ell vd}{Q}\right)
\ll
Q^2L^{-2-\delta},
\end{aligned}}
\tag{711.44}
\]
with the exact centering/principal term included or separately deleted before positivity.

The natural two physical prime densities account for `L^{-2}`.  The extra `L^{-delta}` in (711.44) is precisely the missing logarithmic gain before the inherited positive physical logarithm is restored.  A full `L^{-1}` is cleaner but stronger than necessary.

Equivalent theorem formulations are:

- a non-positive cross-`s` covariance strengthening of the giant-prime CRT decomposition;
- a centered common-frequency composite-divisor theorem for (711.39);
- a Mellin-factor-scale covariance controlling the nonzero frequencies of (711.43) jointly with `j,p_1,p_2`;
- a direct signed near-primitive Gauss theorem which never passes through a positive direct-sum norm.

No such theorem is proved in G711.

**Classification:** `open successor theorem`.

---

## 12. Current-source / mechanism audit

The only external theorem used **positively** by G711 is Iwaniec 2022 Theorem 2, directly inspected as recorded in Section 4.

Other maintained interfaces were used as exact/project inputs or no-attachment comparisons:

- Route194: exact conductor decomposition and near-primitive criticality;
- Route249/G571: repaired common-frequency and descendant geometry;
- G462/G476: exact primitive Gauss/root-number reassembly;
- G518: positive same-character moments are saturated after full separation;
- G679: prime-conductor slice lies at the literal logarithmic boundary;
- G695/Route354: prescribed composite factor cells can save logs, but free factor scales were not covered;
- G696: exact common-frequency composite CRT projector and principal-centering coordinate.

G711 found no current audited theorem that supplies (711.44) for a fixed adversarial target.  In particular, prime-modulus large-sieve strength is already fully represented in Sections 4--6; generic positive vectorization cannot recover the lost signed cross-coordinate covariance.

No withdrawn/corrected result is used positively.

---

## 13. Claim ledger

| Item | G711 status |
|---|---|
| canonical prime `P^+(r)>Q^(beta+eta)` is unique | **PROVED** |
| canonical giant-prime decomposition has factorization multiplicity | **NO / one-count** |
| Iwaniec Theorem 2 is legal uniformly on giant-prime sector | **PRIMARY-SOURCE PASS** |
| `P1_chi P2_chi` is legal length-`U` coefficient | **PROVED** |
| `H_chi P_chi` ordinary integer grouping | **NOT USED / modulus-dependent inverse obstruction** |
| global giant-prime `H` weighted moment | **PROVED** |
| all-scale giant-prime semiprime moment via vector Iwaniec | **PROVED, literature-dependent** |
| clean giant-prime signed packet before physical log | **`Q^2 H/L` bound proved after positive Cauchy** |
| this gives an extra `L^-delta` after Route125 log | **NO** |
| complementary-coordinate harmonic factor is `asymp 1`, not `1/L` | **PROVED mean-value lemma** |
| fixed `Omega(r)` sector has varying `mu(r)` sign | **NO; sign constant** |
| exact all-factor-scale common-frequency reassembly (711.39) | **PROVED clean-layer identity** |
| composite gcd-one Mellin polynomial (711.43) | **PROVED** |
| composite zero factor-scale mode vanishes | **NO; equals `omega_eligible(M)-1`** |
| root-number phase is an independent free random sign | **NO; exact projector/reassembly guardrail** |
| positive Hilbert norm can exploit `mu/root-number` after norming | **NO** |
| unrestricted composite `L^-delta` covariance theorem | **OPEN** |
| whole M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 14. Provenance

Direct project inputs/hashes:

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
E3807C68BE5F50C34EBBC5CBEC6143F1ABB3711F5D68C3B7A213A7DEC443C4C6  tasks/G711.md
91605217D87D82B53BBD1D543CC397A994EA89F379EDD3EA703C061C8993768C  tasks/G711_PROMPT.txt
C819CA15BBC479E262175929BBB9FA6AE89559B4E22C57401A3F65BA853D250B  Wave31 manifest
E7565D430C0B32FFCAEC57A0212BA554D604C8E875AC080107AF9B6567B54A58  Route194
11564B68AA26E732550CB61DA477218D66D9DA610653BE02F657848AFC59E099  Route249
8E45694C560D88FC25146E122F0E2A5596952E086F192416886DC2F466BEBB07  Route338
83A075CBD350313028579C4A98B0B8280D8553B3D2512A62EB4AE31BDEC0958D  Route354
DB61C69482A754FBF5B57434BE75A56B50973A11F6D571D60D8AB848E7EF20D3  G679 RESULT
492530726645317A9817A6EF7A7A758E9F24279D5E1C50F581B3CDFCFDD0B76A  G695 RESULT
A5D822B476709932CDCC3124F8B50B38BED3B67ED347F8C34589A9C82D3FC814  G696 RESULT
0AEEBF8E1EE2B0447FA538D9DB5014A13D956ED43C46B71757E91A1325F45359  G476 RESULT
AFA23892A58A1F3564ABA62E181463FB923769EB2C41F0492B62183188D572CD  G518 RESULT
```

Positive primary source:

```text
86C22DD08687EFFB6E458E45C33EF4220F3F02860575EB488D87BE6DB29A568B  Iwaniec 2022 prime-moduli large sieve PDF
```

No target average.  No Lean/lake.  No push.

---

## Bottom line

G711 does not find the missing logarithm, but it removes two ambiguities about what “cross-factor-scale” must mean.

First, one can genuinely avoid prescribed dyadic conductor-prime cells on the canonical giant-prime sector.  Doing so does **not** rescue the Iwaniec logarithm: the direct-sum complementary conductor coordinate has exactly enough harmonic mass to consume it, and the remaining prime-density logarithm is spent by the inherited Route125 physical factor.  A positive vector large sieve therefore remains critical.

Second, before positivity the whole conductor family can be reassembled into one localized Möbius divisor shell on `N-jp_1p_2`.  This is the correct place for factor-scale and `Omega(r)` interference.  But after the prime conductor sector is removed, even its factor-scale zero mode does not cancel: on the gcd-one composite face it is exactly `omega_eligible(N-jp_1p_2)-1`.  The required gain must therefore be a genuine centered/nonzero-frequency covariance across the physical common-frequency and prime variables, not a bookkeeping benefit from CRT factorization or a positive Hilbert norm.

\[
\boxed{\textbf{No unrestricted composite-conductor M2 deletion is proved. Goldbach remains OPEN.}}
\]
