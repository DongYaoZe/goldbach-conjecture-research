# G903 RESULT — hybrid classical-BV and repaired-switching sieve

Date: 2026-09-01
Target: one adversarial sufficiently large fixed even integer `N` throughout.
Durable child: `goldbach-g903-260901`
Goldbach status: **OPEN**.

## Verdict

The requested cellwise hybrid does **not** improve the repaired threshold.

Let the canonically smaller prime in a bad semiprime complement be

\[
r=N^{\rho+o(1)},\qquad 0<\rho\le \frac12.
\]

On the classical Bombieri--Vinogradov/upper-linear-sieve route, frozen hostile-certified G845/G847 give the leading local density

\[
\boxed{
f_{\rm BV}(\rho)=\frac{8}{\rho(1-\rho)^2}.
}
\tag{0.1}
\]

On the repaired switching/anatomy route, frozen G851/G856 give, on the legal support

\[
\frac{21}{50}<\rho<\frac12,
\tag{0.2}
\]

the local density

\[
\boxed{
f_{\rm rep}(\rho)
=\frac{4/(1-\rho)-\Delta(1-\rho)}{\rho(1-\rho)},
}
\tag{0.3}
\]

where G856 proves

\[
\Delta(L)\ge0,
\qquad
\frac4L-\Delta(L)>0
\quad (1/2\le L<29/50).
\tag{0.4}
\]

Therefore, on every cell where both methods are legal,

\[
\begin{aligned}
f_{\rm BV}(\rho)-f_{\rm rep}(\rho)
&=\frac{8}{\rho(1-\rho)^2}
 -\frac{4/(1-\rho)-\Delta(1-\rho)}{\rho(1-\rho)}\\
&=\boxed{
\frac{4}{\rho(1-\rho)^2}
+\frac{\Delta(1-\rho)}{\rho(1-\rho)}
}>0.
\end{aligned}
\tag{0.5}
\]

Thus there is **no internal crossover** to optimize. The pointwise minimum is always the repaired bound on its support. The optimal hybrid partition is simply

\[
\boxed{
\rho\le\frac{21}{50}:\ \text{classical BV only},
\qquad
\rho>\frac{21}{50}:\ \text{repaired switching/anatomy}.
}
\tag{0.6}
\]

Let

\[
\tau(a)=\frac{a-1}{a}.
\tag{0.7}
\]

The bad-semiprime main branch integrates from `rho=tau(a)` to `rho=1/2`. The repaired support covers the entire interval exactly when

\[
\tau(a)>\frac{21}{50}
\iff
\boxed{a>\frac{50}{29}=1.724137931\ldots.}
\tag{0.8}
\]

Frozen G856 interval-certifies

\[
\boxed{1.7510558011<a_*<1.7510558012.}
\tag{0.9}
\]

This root lies strictly inside the full-repaired region. In fact, at the two rational root-bracket endpoints G903 checks exactly

\[
\tau(1.7510558011)-\frac{21}{50}
=0.008915972082781389\ldots>0,
\tag{0.10}
\]

and

\[
\tau(1.7510558012)-\frac{21}{50}
=0.008915972115395085\ldots>0.
\tag{0.11}
\]

Equivalently the same positive numbers equal

\[
\frac{29}{50}-\frac1a,
\tag{0.12}
\]

so the root is separated from the repaired support wall by a genuine fixed exponent margin.

Consequently, in a whole neighborhood containing the certified crossing,

\[
\boxed{K_{\rm hyb}(a)=K_{\rm rep}(a).}
\tag{0.13}
\]

Hence

\[
\boxed{
1.7510558011<a_{\rm hyb}=a_*<1.7510558012.
}
\tag{0.14}
\]

The proposed hybrid therefore gives **zero threshold improvement** over G856.

---

## 1. Fixed-target physical setup and one-count

For a genuine semiprime complement write

\[
N-p=rq,
\qquad r\le q,
\tag{1.1}
\]

with `p,r,q` prime. The canonical ordering counts each physical semiprime once, including `r=q`.

For Proposition `(1+a)`, `1<a<2`, a representation is bad when

\[
r>q^{a-1}.
\tag{1.2}
\]

As hostile-certified in G845/G847,

\[
r>q^{a-1}
\iff
r>(rq)^{(a-1)/a}.
\tag{1.3}
\]

The branch below `N^{tau(a)}` is lower order at the natural `C(N)N/log^2 N` scale. Thus the leading bad-semiprime coefficient is assembled cellwise over

\[
\tau(a)<\rho\le\frac12.
\tag{1.4}
\]

No target averaging is introduced: `N` remains fixed throughout. G903 does not alter the physical Möbius/kappa/root-number chronology of either parent estimate; it only takes the smaller of two already-certified **positive upper bounds on the same canonically oriented physical cells**. Therefore no erased sign is resurrected.

---

## 2. Frozen inputs and evidence status

G903 uses the following frozen project results positively.

### 2.1 Classical-BV route

`outputs/G845/RESULT.md`

SHA-256:

`9367ba689fa1f3b40bdb8e33b3e14ad5902e25522c0779d9d844f6d0e4572e81`

G845 hostilely derives

\[
B_a(N)\le
\left(8\int_{\tau(a)}^{1/2}
\frac{d\rho}{\rho(1-\rho)^2}+o(1)\right)
C(N)\frac{N}{\log^2N},
\tag{2.1}
\]

with the true sub-threshold physical branch separately proved lower order.

`outputs/G847/RESULT.md`

SHA-256:

`102c4a8576438b8c22cb8392cab66d80d3d07ff91fa6b2ff19939b0acb7a0099`

G847 independently hostilely certifies the same fixed-target theorem and its endpoint/one-count bookkeeping.

### 2.2 Repaired switching/anatomy route

`outputs/G851/RESULT.md`

SHA-256:

`3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`

G851 hostilely certifies the repaired Proposition 4.5 transfer on

\[
21/50<\rho<1/2
\tag{2.2}
\]

with the source-legal anatomy exponent and all sign/coprimality/deweighting repairs required by that transfer.

`outputs/G856/RESULT.md`

SHA-256:

`a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`

G856 proves the full-support coefficient

\[
K_{\rm rep}(a)
=\int_{\tau(a)}^{1/2}
\frac{4/(1-\rho)-\Delta(1-\rho)}{\rho(1-\rho)}\,d\rho,
\tag{2.3}
\]

whenever the integration interval lies inside the repaired transfer support, and interval-certifies the crossing (0.9).

All four files were independently re-hashed by G903 and were read-only/hash-valid at the dependency gate.

No unfinished sibling is promoted. No external theorem is newly invoked by G903 as a theorem-facing input: the mathematical comparison is between the two frozen project theorems above. Their own primary-source audits remain part of their frozen certification chains.

---

## 3. Exact local comparison

The classical local density is read directly from G845 equation (G845.10):

\[
f_{\rm BV}(\rho)=\frac8{\rho(1-\rho)^2}.
\tag{3.1}
\]

G856 equations (3.1)--(3.2) give

\[
f_{\rm rep}(\rho)
=\frac{4/(1-\rho)-\Delta(1-\rho)}{\rho(1-\rho)}.
\tag{3.2}
\]

For `L=1-rho`, G856 proves `Delta(L)>=0`. Hence even if one discards the entire anatomy saving,

\[
f_{\rm rep}(\rho)
\le
\frac{4}{\rho(1-\rho)^2}
=\frac12 f_{\rm BV}(\rho).
\tag{3.3}
\]

With the actual correction retained the inequality is stronger. Formula (0.5) is exact and strictly positive. This gives a cellwise theorem, not merely a comparison of integrated constants.

This also shows why an interior hybrid switch cannot exist: solving

\[
f_{\rm BV}(\rho)=f_{\rm rep}(\rho)
\tag{3.4}
\]

would require

\[
\Delta(1-\rho)=-\frac4{1-\rho}<0,
\tag{3.5}
\]

contradicting `Delta>=0`.

---

## 4. Optimal partition and support wall

The repaired theorem is available for

\[
\rho>\rho_0:=\frac{21}{50},
\tag{4.1}
\]

on compact subranges, while classical BV covers the relevant prime shells without that lower support restriction. Because repaired strictly wins throughout the overlap, the optimizer is forced to be (0.6).

For a fixed `a`, the leading physical integration interval begins at

\[
\rho=\tau(a)=\frac{a-1}{a}.
\tag{4.2}
\]

The condition that no BV-only cell occurs is

\[
\tau(a)>\rho_0.
\tag{4.3}
\]

Exact algebra gives

\[
\frac{a-1}{a}>\frac{21}{50}
\iff
50a-50>21a
\iff
29a>50
\iff
a>\frac{50}{29}.
\tag{4.4}
\]

Thus define

\[
a_0:=\frac{50}{29}.
\tag{4.5}
\]

For every fixed `a>a0`, the hybrid coefficient is **identically** the repaired coefficient:

\[
K_{\rm hyb}(a)=K_{\rm rep}(a).
\tag{4.6}
\]

At `a=a0` one touches the strict transfer endpoint. This endpoint is not promoted. It is irrelevant to the current crossing because (0.10)--(0.11) show a fixed positive margin.

---

## 5. What happens below `a0`

For completeness, if `tau(a)<rho0`, the legal hybrid coefficient is

\[
\boxed{
K_{\rm hyb}(a)
=
\int_{\tau(a)}^{\rho_0}
\frac8{\rho(1-\rho)^2}\,d\rho
+
\int_{\rho_0}^{1/2}
f_{\rm rep}(\rho)\,d\rho,
}
\tag{5.1}
\]

with the endpoint interpreted using fixed compact margins. The first integral is nonnegative and strictly positive whenever `tau(a)<rho0`.

Therefore crossing the support wall downward cannot secretly create a second, smaller threshold: the coefficient acquires an additional positive BV-only debit. This observation is not needed to identify the current root, but it rules out the only conceivable way a support-limited hybrid could have beaten G856.

One may write the BV-only piece explicitly using

\[
\int\frac{d\rho}{\rho(1-\rho)^2}
=\log\frac{\rho}{1-\rho}+\frac1{1-\rho}.
\tag{5.2}
\]

No numerical optimization of (5.1) is load-bearing because the G856 crossing already lies strictly in `a>a0`.

---

## 6. Sign chronology and one-count audit

The hybridization is legal for a simple reason: it occurs **after** each route has produced a positive upper bound for the same physical cell.

1. Physical semiprimes are first oriented by `r<=q`; this supplies one-count.
2. G845/G847's classical route is a positive upper-sieve estimate and has no reusable internal cancellation after positivity.
3. G851/G856's repaired route derives its positive Buchstab/anatomy saving before the terminal positive upper bound; its frozen audit explicitly forbids resurrection of Heath--Brown/Möbius signs after discrepancy norms.
4. G903 never adds the two estimates for the same cell and never subtracts one from the other inside a signed physical identity. It simply chooses the smaller certified positive upper bound on each disjoint `rho` cell.
5. Thus the hybrid partition neither duplicates a representation nor creates a new sign channel.

The square case `r=q` remains counted once. Endpoint, prime-power, complement-`1`, and fixed-target deweighting issues are inherited from the frozen certified inputs and are not reopened by taking a cellwise minimum.

---

## 7. Finite diagnostics

`outputs/G903/CHECKER.py` is dependency-free. It verifies:

- `tau(50/29)=21/50` exactly;
- both endpoints of the G856 root bracket lie strictly above `50/29`;
- exact positive rational support margins at both root-bracket endpoints;
- the algebraic local dominance identity on exact rational sample cells;
- the zero-correction ratio `f_rep/f_BV=1/2`;
- the derivative of the classical antiderivative in (5.2).

The successful output is preserved in `outputs/G903/CHECKER.txt` and ends with

`ALL_G903_DIAGNOSTICS_PASSED`.

An earlier attempt invoked the system Python and failed because `sympy` was unavailable. The checker was then rewritten to use only the Python standard library. This failure is preserved in `TRACE.md`; it has no mathematical consequence.

---

## 8. Claim-status ledger

- **proved_lemma from frozen proved inputs:** exact local dominance (0.5).
- **proved_lemma:** no internal hybrid crossover exists.
- **proved_lemma:** optimal method partition is classical BV below `rho=21/50` and repaired switching/anatomy above it.
- **proved_lemma:** full repaired coverage occurs exactly for fixed `a>50/29`.
- **finite_verified exact arithmetic:** the G856 root bracket lies a fixed exponent distance about `0.008916` inside the repaired support.
- **project_verified consequence:** in a neighborhood of the certified crossing, `K_hyb(a)=K_rep(a)` identically.
- **project_verified consequence:** `a_hyb=a_*` with the same certified bracket `1.7510558011<a_hyb<1.7510558012`.
- **no improvement:** G903 does not lower the restricted-Goldbach exponent.
- **open:** the exact endpoint at a coefficient crossing without a strict margin; binary Goldbach.

## Final conclusion

Cellwise hybridization is mathematically legal but numerically vacuous at the current frontier. The repaired switching/anatomy density is already strictly smaller than the classical-BV density at every shared smaller-prime exponent. Since the current root is separated from the repaired support wall, the optimized hybrid coefficient agrees identically with G856 near the crossing.

\[
\boxed{
1.7510558011<a_{\rm hybrid}=a_*<1.7510558012.
}
\]

**Goldbach remains OPEN.**
