# G697 RESULT — two-moving Rankin–Selberg PSD Gram interface found; product-family covariance still open

Date: 2026-08-31
Durable child: `goldbach-g697-260831`

## Verdict

**PARTIAL POSITIVE STRUCTURAL ADVANCE / NO I30 CLOSURE.**

G697 found and primary-source verified a genuinely **two-moving** theorem closer to the Route319 Hadamard target than the fixed-partner comparison recorded in G680: Pascadi–Thorner's positive-semidefinite Rankin–Selberg cover applies simultaneously to two finite moving automorphic families and gives an exact pointwise Gram domination for their weighted Rankin–Selberg sum.

This corrects the overly narrow statement that Pascadi–Thorner is relevant only after freezing one spectrum. But it is **not** the missing I30 large sieve. The PSD theorem bounds the square of the pair sum by a **product of two positive self-correlation Gram kernels**. No audited theorem gives the required common-`k` covariance saving for that product while retaining the common `q,r,d,k`, the two moving levels/cusps, and the Route339 Fourier-index dilations.

The hostile-certified ledger is unchanged:

\[
\boxed{\mathcal E_{\rm raw}=P^{6+o(1)}},\qquad
\boxed{\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)}},
\]

so the missing off-diagonal saving is still

\[
\boxed{P^{1/2+2\delta}}.
\]

The literal same-`b` diagonal is `P^(5+o(1))`, hence subcritical for fixed `delta<1/4`.

**I30 remains OPEN. Goldbach remains OPEN.**

---

## 1. Route319/339 local interface audit

Route319 supplies two balanced DFI sides sharing

\[
\boxed{q,r,d,k}
\]

with independently moving spectral families. On ABL-coprime cells the reduced phase conductor is `q/(q,rs)` and the one-side level is `s q_s`, of size `P^(1+o(1))` on the top sector.

For overlapping prime powers, Route339/G680 writes

\[
v=\frac{q}{(q,sc)},\quad c=hc_0,\quad S=sh,\quad (c_0,v)=1,
\]

\[
L=Sv,\qquad g=(S,v),\qquad w=\frac{v}{g}.
\]

G697 independently checked the source-facing cusp geometry against Drappeau. For the cusp `u/S` at level `L=Sv`,

\[
\frac{L}{(S^2,L)}=\frac{v}{(S,v)}=w,
\]

so Drappeau's standard scaling factor `sqrt([L,S^2])` is `S sqrt(w)`, exactly matching the G680 width/dilation normalization. His singular-cusp criterion requires the character conductor to divide

\[
\frac{L}{(S,L/S)}=\frac{Sv}{(S,v)}=Sw,
\]

which holds for character conductor dividing `v` because `v|Sw`.

Thus `L=Sv`, cusp denominator `S`, and Fourier dilation `k -> wk` are source-compatible. This is a lossless local parametrization, not a power saving.

**Classification:** local width/singularity interface **PROVED / primary-source audited**; the full packet identity is retained as audited G680 input.

---

## 2. Pascadi–Thorner has a genuinely two-moving PSD theorem

Pascadi–Thorner Proposition `prop:inequality-RS-covers(ii)` states, for finite moving sets `S1,S2`, that if `lambda+` is a positive-semidefinite cover of `lambda^circ`, then

\[
\begin{aligned}
\left|\sum_{\pi_1\in S_1}\sum_{\pi_2\in S_2}
 v(\pi_1)w(\pi_2)
 \lambda^\circ_{\pi_1\times\pi_2}(n)\right|^2
\le {}&
\left(\sum_{\pi_1,\pi_1'\in S_1}
 v(\pi_1)\overline{v(\pi_1')}
 \lambda^+_{\pi_1\times\widetilde\pi_1'}(n)\right)
\\
&\times
\left(\sum_{\pi_2,\pi_2'\in S_2}
 w(\pi_2)\overline{w(\pi_2')}
 \lambda^+_{\widetilde\pi_2'\times\pi_2}(n)\right).
\end{aligned}
\tag{2.1}
\]

For `lambda^circ=lambda+=lambda`, the Rankin–Selberg coefficients themselves supply the cover. Neither family is frozen in (2.1).

Therefore

\[
\boxed{\text{two-moving PSD Rankin--Selberg Gram domination already exists.}}
\]

This is a genuine positive finding of G697 and repairs the too-narrow fixed-partner description in G680.

**Classification:** **LITERATURE / primary-source verified**.

---

## 3. Exact remaining obstruction after the PSD step

The Route339 spectral image has common-`k` factor

\[
\rho_{f_+,u_+/S_+}(w_+k)
\overline{\rho_{f_-,u_-/S_-}(w_-k)}.
\tag{3.1}
\]

Even in an optimistic subcase where (3.1) is converted to standard Rankin–Selberg coefficients, (2.1) gives schematically

\[
|\text{pair sum at }k|^2\le G_+(k)G_-(k),
\tag{3.2}
\]

where both `G_+` and `G_-` are positive Rankin–Selberg self-Gram kernels. The I30 energy then asks for a power-saving estimate on

\[
\boxed{\sum_k G_+(k)G_-(k)}
\tag{3.3}
\]

with the common `q,r,d` weights and both original balanced coefficient arrays still attached.

Ordinary one-family spectral/Rankin–Selberg large sieves estimate one positive quadratic family norm. Applying Cauchy/Hölder to separate the two factors in (3.3) is exactly the positive separation forbidden by the Route319 design: it discards the common-`k` covariance and returns to the coefficient-blind architecture.

Hence the missing theorem is now sharper:

\[
\boxed{\text{a large sieve for the product of two moving PSD RS Gram kernels,}}
\]

or an equivalent product-GL2 relative trace / two-moving product-family theorem.

---

## 4. Standard Hecke coefficients versus the moving cusp packet

For standard newvectors at a prime unramified for both representations,

\[
\lambda_{\pi_+\times\widetilde\pi_-}(p)
=\lambda_{\pi_+}(p)\overline{\lambda_{\pi_-}(p)}.
\]

Thus on clean unramified squarefree indices the Rankin–Selberg interpretation is exact, not merely heuristic. But the equality already fails at prime squares: with trivial central characters and `a=lambda_{pi+}(p)`, `b=lambda_{pi-}(p)`,

\[
\lambda_{\pi_+}(p^2)\overline{\lambda_{\pi_-}(p^2)}=(a^2-1)(b^2-1),
\]

whereas the standard GL4 tensor coefficient is

\[
a^2b^2-a^2-b^2+2,
\]

so the latter exceeds the pointwise product by exactly `1`. Hence a blanket identification for arbitrary `k` is false even before moving-cusp ramification enters.

The full Route339 packet is harder: its coefficients live at moving generalized cusps and at indices `w_+k,w_-k`, with ramified local data varying with the DFI cell. ABL/Drappeau make special coprime cusp configurations source-legal, but G697 located no theorem that converts **all** Route339 packets `(u_±,S_±,w_±)` into one standard GL4 coefficient family with uniform conductor/norm control.

Two distinct interfaces remain:

1. **local-vector interface:** generalized moving-cusp Fourier coefficients -> controlled product/Rankin–Selberg coefficients;
2. **global covariance interface:** estimate (3.3) with the required power before separating the two Gram factors.

The second remains even if the first is granted for free.

---

## 5. GL2 x GL2 -> GL4 comparison and a quantitative PT guardrail

Ramakrishnan's automorphic tensor-product theorem supplies the classical GL2 x GL2 -> GL4 packaging for pairs of cuspidal representations, with the standard exceptional noncuspidal cases treated separately.

This permits an idealized comparison. Suppose, favorably, that the full I30 packet had already been converted losslessly into standard GL4 coefficients for a finite pair family with

\[
|S_{pair}|=P^{\mu+o(1)},\qquad
Q_{pair}=P^{\kappa+o(1)},\qquad
N_k=P^{1+o(1)}.
\]

Pascadi–Thorner's short-sum corollary for a GL4 family gives, for integer Hölder parameter `h>=1`,

\[
N_k|S_{pair}|^{(h-1)/h}
+Q_{pair}^{4/h}|S_{pair}|.
\tag{5.1}
\]

Relative to the trivial `N_k|S_pair|`, the two gains are

\[
\frac{\mu}{h},\qquad 1-\frac{4\kappa}{h}.
\]

Balancing them at `h=4kappa+mu` gives the continuous gain envelope

\[
\boxed{g_{PT}(\mu,\kappa)=\frac{\mu}{4\kappa+\mu}}.
\tag{5.2}
\]

For this black box alone to cover the I30 deficit one would need

\[
\frac{\mu}{4\kappa+\mu}>\frac12+2\delta,
\]

or equivalently

\[
\boxed{
\mu>4\kappa\frac{1+4\delta}{1-4\delta}.
}
\tag{5.3}
\]

Already for `delta=0` this demands

\[
\boxed{\mu>4\kappa}.
\]

This is a useful necessary guardrail for a direct “package all pairs as GL4 and apply PT” strategy. It is **not** a theorem assigning concrete `mu,kappa` to the actual Route339 family; those must be derived from the exact local conductor and transform support before any positive use.

A representative squarefree/newform model `mu=2,kappa=3` yields only `g_PT=1/7`; this is diagnostic only.

**Classification:** (5.2)-(5.3) **PROVED algebraic consequence of the printed PT corollary under the stated idealized family model**.

---

## 6. Why current PT large sieves still do not close G697

Pascadi–Thorner's main power-saving large sieve is a quadratic norm over one moving family `S subset F_n`; its Rankin–Selberg version permits one fixed partner. Their Proposition (2.1) is genuinely two-moving but is an algebraic PSD domination, not a power-saving pair-family norm.

There are only two obvious ways to continue with current black boxes:

* apply separate one-family estimates to the two Gram factors produced by (2.1), which loses the required covariance;
* package `(pi_+,pi_-)` as one GL4 pair lift, which runs into the local-vector/conductor/family-weight interfaces and the quantitative guardrail (5.3).

Neither yields

\[
\sum_{d,k}|\mathscr B_{off}(d,k)|^2
\ll P^{11/2-2\delta+o(1)}.
\]

One-PGL2 PBK/relative trace, separate amplification, and exceptional-spectrum improvements likewise do not estimate the product Gram (3.3) at the required scale.

---

## 7. Exact successor theorem

A theorem closing the present wall must retain all of:

1. both independent balanced coefficient arrays;
2. common DFI `q,r` and physical `d,k`;
3. exact Route339 `v_±,L_±,g_±,w_±`;
4. coherent cusp labels `u_±`;
5. the common base index `k` before any positive separation;
6. Maaß, holomorphic and Eisenstein spectra;
7. all hostile-certified gcd/localizer restrictions;
8. fixed adversarial target, with no target averaging and no reuse of spent physical signs.

It must save

\[
\boxed{P^{1/2+2\delta}}
\]

relative to the raw positive energy.

No current audited theorem supplies this interface.

---

## 8. Classification table

| Claim | G697 status |
|---|---|
| Route319 energy ledger `P^6 -> P^(11/2-2delta)` | **HOSTILE-CERTIFIED INPUT** |
| same-`b` diagonal `P^5` | **SUBCRITICAL** |
| Route339 `L=Sv`, width `w=v/(S,v)` source geometry | **INDEPENDENTLY CHECKED / PRIMARY-SOURCE COMPATIBLE** |
| local normalization itself gives a saving | **NO** |
| PT has a genuinely two-moving PSD RS inequality | **YES / PRIMARY-SOURCE VERIFIED** |
| “PT is only fixed-partner” | **REFUTED AS TOO NARROW** |
| PT PSD inequality itself proves I30 | **NO** |
| product `sum_k G_+(k)G_-(k)` controlled at target scale | **OPEN** |
| clean unramified squarefree Hecke product = RS coefficient | **EXACT STANDARD LOCAL FACT** |
| blanket Hecke-product = GL4 coefficient for arbitrary `k` | **FALSE; already fails at `p^2`** |
| full Route339 cusp packet = standard GL4 family uniformly | **OPEN LOCAL-VECTOR INTERFACE** |
| Ramakrishnan gives GL4 tensor-product packaging | **LITERATURE / PRIMARY SOURCE AUDITED** |
| idealized PT gain envelope `mu/(4kappa+mu)` | **PROVED CONDITIONAL CALIBRATION** |
| current theorem closes I30 covariance | **NO** |
| I30 | **OPEN** |
| Goldbach | **OPEN** |

---

## 9. Source ledger

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
2710240D42CC496CD515A07F8DD6F3BFEFD693CDBAE5AF013BD5CF1CF54BF241  tasks/G697.md
4693EA31B7AFC84BC9D223139B4E6FB984A00C969221BD011067C44A30454B42  synthesis/PARENT_ROUTE_305_hostile_certified_I30_split_two_spectrum_interface.md
1D292D84EFE357DDAA6F7C65AFA79B6887C26B9E17F2E7256FF02B160436629F  synthesis/PARENT_ROUTE_319_hostile_certified_I30_moving_level_Hadamard_interface.md
53CA00426978BF581138244DBC822264A7C14C66F448CD8F345B9BD586779B3F  synthesis/PARENT_ROUTE_339_candidate_I30_padic_product_spectrum_interface.md
01AC68604D66A586A18C5D0D99F553868E6923794412924848A25B0625B22493  outputs/G649/RESULT.md
59E8E40138B90C1B9A774B758C19A41DAFEDBE6D0CA2FDA1B02A86BC6B37FB34  outputs/G665/RESULT.md
6D0344836F9804EE795E68D6E0A5B0EB2838B7719C4C67DB9F109D13FEE58721  outputs/G680/RESULT.md
871F1F293D2A72D940E8660804FF000B2A64DE87D0098BA2AAFCB5ECCF69B763  outputs/G56/drappeau_src/divtm-siegel.tex
5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F  literature/assing_blomer_li_2005.13915.tex
056DDE7CD691379B0ABA31266E71FA5DF2CE746EECFDAEDCA6491697EFEC065F  outputs/G697/sources/pt_2508.14888.tar.gz
4998504F027DF388CB17E132CAEAEE0B86D6F5B534306EDD7B2F23FA1F35BAEB  outputs/G697/sources/V4_PascadiThorner_LargeSieve.tex
5EB24DC4F43248652D3C04A2829B931F9DD58630BFA2D6FD80942CB50E722368  outputs/G697/sources/ramakrishnan_2000.pdf
```

Pascadi–Thorner statements directly checked: Proposition `prop:inequality-RS-covers`, Theorem `thm:large_sieve2`, Corollary `cor:large_sieve2`, and the general covered-coefficient large sieve. Ramakrishnan is used only for tensor-product packaging, not for a numerical I30 estimate.

No withdrawn/corrected theorem is used positively. No Lean/lake. No push.

## Bottom line

G697 shows that the literature already contains the **algebraic two-moving positive-semidefinite Rankin–Selberg Gram mechanism**. The missing ingredient is more specific: exploit the **common physical index before the two positive Gram kernels separate**, with the exact moving cusp vectors and DFI correlations still attached.

That is a sharper theorem target, but it remains new at the required `P^(1/2+2delta)` scale.

**I30 remains OPEN. Goldbach remains OPEN.**
